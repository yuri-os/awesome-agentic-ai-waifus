#!/usr/bin/env python3
"""Refresh GitHub star counts in README.md and flag entries that need a human.

    GITHUB_TOKEN=$(gh auth token) python3 scripts/refresh.py            # report only
    GITHUB_TOKEN=$(gh auth token) python3 scripts/refresh.py --write    # also update README.md

The link checker only notices dead links. This notices links that still work but
point at the wrong thing: renamed, archived or forked repos, projects whose own
README says they moved, and star counts that look bought. Standard library only.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
LINK = re.compile(r"\]\(https://github\.com/([\w.-]+/[\w.-]+)\)")
# A repo link, then its star count, then the tags that follow it.
STARRED = re.compile(
    r"(\]\(https://github\.com/(?P<repo>[\w.-]+/[\w.-]+)\)(?:\*\*)?(?: \([^()\n]*(?:\([^()\n]*\))?[^()\n]*\))? )"
    r"★(?P<stars>[\d.]+k?)(?P<tags>(?: `[^`\n]+`)*)"
)
MOVED = re.compile(
    r"(?:has|have|is|was) (?:been )?(?:moved|renamed|relocated|superseded|deprecated)\b"
    r"|no longer (?:actively )?(?:maintained|developed)|current source code lives in"
    r"|this (?:repo|repository|project) (?:is|has been) (?:archived|deprecated|unmaintained)",
    re.I,
)
DORMANT_DAYS = 365

# Checked by hand and either explained in the README or harmless, so not worth reporting every week.
KNOWN = {
    "fork": {"Vinay-Umrethe/heretic", "idiap/coqui-ai-TTS", "RVC-Boss/GPT-SoVITS",
             "Panchovix/stable-diffusion-webui-reForge", "wuwangzhang1216/abliterix",
             "LostRuins/koboldcpp", "Ikaros-521/AI-Vtuber"},
    "archived": {"p-e-w/heretic", "microsoft/autogen"},
    "moved": {"letta-ai/letta", "p-e-w/heretic", "microsoft/autogen", "resemble-ai/chatterbox",
              "argilla-io/distilabel", "argilla-io/synthetic-data-generator"},
}


def get(path, raw=False):
    req = urllib.request.Request(
        "https://api.github.com/" + path,
        headers={"Accept": "application/vnd.github" + (".raw" if raw else "+json"),
                 "User-Agent": "awesome-list-refresh",
                 "Authorization": "Bearer " + os.environ["GITHUB_TOKEN"]},
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        body = r.read().decode("utf-8", "replace")
    return body if raw else json.loads(body)


def fetch(repo):
    try:
        info = get("repos/" + repo)
    except urllib.error.HTTPError as e:
        return repo, None, f"HTTP {e.code}"
    except OSError as e:
        return repo, None, str(e)
    try:
        intro = get(f"repos/{repo}/readme", raw=True)[:3000]
    except OSError:
        intro = ""
    return repo, info, intro


def show(n):
    """Star format from CONTRIBUTING.md: 609, 4.6k, 51k."""
    if n < 1000:
        return str(n)
    return f"{n / 1000:.1f}k" if n < 9950 else f"{round(n / 1000)}k"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true", help="update README.md in place")
    ap.add_argument("--report", type=Path, help="write the findings to this file")
    args = ap.parse_args()
    if not os.environ.get("GITHUB_TOKEN"):
        sys.exit("Set GITHUB_TOKEN first, e.g. GITHUB_TOKEN=$(gh auth token)")

    text = README.read_text(encoding="utf-8")
    repos = sorted(set(LINK.findall(text)), key=str.lower)
    with ThreadPoolExecutor(8) as pool:
        results = {repo: (info, note) for repo, info, note in pool.map(fetch, repos)}

    now = dt.datetime.now(dt.timezone.utc)
    dormant, findings = set(), []
    for repo, (info, note) in results.items():
        def flag(kind, message):
            if repo not in KNOWN.get(kind, ()):
                findings.append(f"- **[{repo}](https://github.com/{repo})** {message}")

        if info is None:
            flag("error", f"couldn't be read ({note}). It may be deleted or private.")
            continue
        if info["full_name"].lower() != repo.lower():
            flag("renamed", f"is now `{info['full_name']}`. Update the link.")
        if info["fork"]:
            parent = info["parent"]
            flag("fork", f"is a fork of `{parent['full_name']}` (★{show(parent['stargazers_count'])}). Check which one to link.")
        if info["archived"]:
            flag("archived", "is archived.")
        if hit := MOVED.search(re.sub(r"<[^>]+>", "", note)):
            flag("moved", f"may have moved or stopped. Its README says “{hit.group(0)}”.")
        stars, forks = info["stargazers_count"], info["forks_count"]
        if stars > 1000 and forks < stars / 100:
            flag("stars", f"has {stars} stars but only {forks} forks. The stars may be bought.")
        pushed = dt.datetime.fromisoformat(info["pushed_at"].replace("Z", "+00:00"))
        if (now - pushed).days > DORMANT_DAYS:
            dormant.add(repo)

    changes = 0

    def update(m):
        nonlocal changes
        info = results[m["repo"]][0]
        if info is None:
            return m[0]
        tags = m["tags"]
        if tags:  # only tagged entries carry `dormant`
            tags = tags.replace(" `dormant`", "") + (" `dormant`" if m["repo"] in dormant else "")
        new = f"{m[1]}★{show(info['stargazers_count'])}{tags}"
        changes += new != m[0]
        return new

    updated = STARRED.sub(update, text)
    if changes:
        today = f"{now:%B} {now.day}, {now.year}"
        updated = re.sub(r"(★ counts are GitHub snapshots from )[A-Z][a-z]+ \d+, \d{4}", rf"\g<1>{today}", updated)
    if args.write:
        README.write_text(updated, encoding="utf-8")

    print(f"{len(repos)} repos checked, {changes} counts or tags {'updated' if args.write else 'out of date'}.")
    body = "\n".join(findings)
    print(body or "Nothing needs attention.")
    if args.report:
        args.report.write_text(
            "The weekly refresh found entries that need a human decision. If one is expected, explain it in the "
            "README and add it to `KNOWN` in `scripts/refresh.py`.\n\n" + body + "\n" if body else "", encoding="utf-8")


if __name__ == "__main__":
    main()

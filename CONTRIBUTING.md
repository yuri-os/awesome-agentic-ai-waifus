# Contributing

Thanks for helping keep this list accurate. Corrections are as welcome as additions — a list like this decays fast.

## What belongs here

- **Open source or freely available** projects, models, datasets, papers, and guides that are useful for building AI companions.
- Closed/proprietary products only when they've published something genuinely educational (research, specs, engineering write-ups) — those go in **Adjacent Reading**, linked to the educational material, not the product.
- Active, working projects. Something unmaintained can stay if it's still widely used or historically important, but say so in its description (e.g. "not updated since 2024").

## How to suggest a change

- **Quick fix or addition:** open a pull request editing `README.md`.
- **Not sure if it fits, or want to discuss placement:** [open an issue](https://github.com/yuri-os/awesome-agentic-ai-waifus/issues/new/choose) using one of the templates.
- **You maintain a listed project** and think its description or placement is wrong: open an issue — this is explicitly welcome.

## Entry format

```markdown
- **[Project Name](https://link)** ★12k `MIT` — One-sentence description of what it is. One sentence on why it matters for companions specifically, or when you'd pick it over the alternatives.
```

- **Link every entry.** Prefer the source repo; use the project site or Hugging Face page when there's no repo.
- **Stars (★)** for GitHub repos, using the current count:
  - under 1,000: exact (`★609`)
  - 1,000–9,999: one decimal (`★4.6k`)
  - 10,000 and up: whole thousands (`★51k`)
- **License tag** straight after the star count: the repo's SPDX name (`MIT`, `AGPL-3.0`), or `custom`, `mixed` or `no license` as defined at the top of the README. If a model's weights carry a different license from the code, say so in the description, especially if it bans commercial use or excludes whole countries. The `dormant` tag is added automatically.
- **One entry per project.** If a project fits two sections, put it in the best one and refer to it from the other in prose rather than listing it twice.
- **Describe it honestly.** Note big caveats (license restrictions, maintenance status, hardware needs). No marketing copy.

## Ordering

Within a section, entries are ordered roughly by **importance/maturity**, not alphabetically: how much other projects depend on it, how actively it's maintained, and how useful it is for building a companion.

Stars are a hint, not a tiebreaker, because they can be bought. Be suspicious of a repo with thousands of stars but almost no forks, issues or contributors. If you suggest a popular project, check that people actually use it.

## Laws & Regulations

That section goes out of date fastest and does the most harm when it's wrong.

- Link the official text or a government page. Use a law firm or tracker only when there's no readable official source.
- Say whether a rule is **in force**, **passed but not yet in force**, or only **proposed**, and give the dates.
- Describe what it does and who it might affect. Don't give advice on whether someone complies.
- Update the "Last checked" date only if you rechecked the whole section.

## Links

A [link checker](.github/workflows/links.yml) runs on every PR that touches Markdown and weekly on `master`; the weekly run opens an issue when it finds dead links. If your PR fails the check, fix or replace the link. If the site just blocks bots, add it to `exclude` in [`lychee.toml`](lychee.toml).

A working link can still point at the wrong thing. [`scripts/refresh.py`](scripts/refresh.py) runs weekly to update star counts and `dormant` tags in a pull request, and opens an issue for repos that were renamed, archived or forked, or that say they've moved. To run it yourself:

```bash
GITHUB_TOKEN=$(gh auth token) python3 scripts/refresh.py
```

## License

By contributing, you agree to release your contribution under [CC0 1.0](LICENSE), the same as the rest of the list.

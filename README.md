# Awesome Agentic AI Waifus & Companions

> A one-stop, opinionated map of the open-source AI companion / "agentic waifu" ecosystem — frameworks, full-stack projects, models, embodiment tech, communities, people, and the media that inspired all of it.

This list focuses on **open source** and **freely available** projects, papers, and guides for building agentic AI companions — local-first chatbots-with-a-body that remember you, look like something, sound like something, and (increasingly) act on their own initiative. It deliberately avoids listing closed, proprietary companion apps (Character.AI, Replika, Kindroid, etc.) except where they've published genuinely useful research, specs, or educational material. See [Adjacent Reading](#adjacent-reading-not-strictly-open-source) for the few exceptions.

Within each section, entries are roughly ordered by **importance/maturity**: how much other projects depend on something, how actively it's maintained, and how useful it is for building a companion. ★ counts are GitHub snapshots from December 31, 2026. They give a rough sense of community size, but they can be bought, so they don't decide the order.

**Tags** after a star count describe the repository, not any model weights, which often carry a different license:

- `MIT`, `Apache-2.0`, `AGPL-3.0` and so on: the repo's license.
- `custom`: a non-standard license, usually with commercial or regional limits. Read it before you build on it.
- `mixed`: different parts carry different licenses, often an open core plus commercial modules.
- `no license`: no license file, so by default you have no right to reuse the code.
- `dormant`: no commits in the past year.

**Disclosure of bias:** I am the author of [**YuriOS**](#yurios--my-project) and the accompanying book [**The Agentic Waifu Codex**](#yurios--my-project), which are included below in their own clearly-marked section. I've tried to be honest about where they sit relative to the rest of the field rather than overselling them — judge for yourself.

Contributions/corrections welcome — this is a living document. See [CONTRIBUTING.md](CONTRIBUTING.md).

*Last reviewed in December 2026.*

---

## Table of Contents

- [Start Here](#start-here)
- [Prior Art (the lists this one stands on)](#prior-art-the-lists-this-one-stands-on)
- [YuriOS — My Project](#yurios--my-project)
- [Full-Stack AI Companion / AI VTuber Projects](#full-stack-ai-companion--ai-vtuber-projects)
- [Agentic AI Frameworks](#agentic-ai-frameworks)
- [Autonomy & Proactivity](#autonomy--proactivity)
- [Agent Security](#agent-security)
- [Memory & Long-Term Context](#memory--long-term-context)
- [Local LLM Inference & Serving](#local-llm-inference--serving)
- [Open / Roleplay-Tuned Language Models](#open--roleplay-tuned-language-models)
- [Abliteration & Refusal Reduction](#abliteration--refusal-reduction)
- [Voice: Text-to-Speech](#voice-text-to-speech)
- [Voice: Speech-to-Text & Turn-Taking](#voice-speech-to-text--turn-taking)
- [Embodiment: Avatars, VTubing & Motion](#embodiment-avatars-vtubing--motion)
- [Physical Devices & Robots](#physical-devices--robots)
- [Image & Video Generation](#image--video-generation)
- [Character Formats & Persona Standards](#character-formats--persona-standards)
- [Character Card Explorers & Repositories](#character-card-explorers--repositories)
- [Frontends & Chat Clients](#frontends--chat-clients)
- [Fine-Tuning, Datasets & Synthetic Data](#fine-tuning-datasets--synthetic-data)
- [Evaluating Companions](#evaluating-companions)
- [Laws & Regulations](#laws--regulations)
- [Papers, Guides & Reading](#papers-guides--reading)
- [Communities & Websites](#communities--websites)
- [Creators & Showcases](#creators--showcases)
- [Adjacent Reading (not strictly open source)](#adjacent-reading-not-strictly-open-source)
- [AI-Waifu-Adjacent Media: Anime, TV, Film & Books](#ai-waifu-adjacent-media-anime-tv-film--books)

---

## Start Here

New to this? Pick the row closest to what you want. A hosted model API works on almost any computer; running the language model yourself needs a GPU or an Apple Silicon Mac.

| You want to… | Start with | What you need |
|---|---|---|
| Talk to a companion with a face and voice | [AIRI](#full-stack-ai-companion--ai-vtuber-projects) or [Open-LLM-VTuber](#full-stack-ai-companion--ai-vtuber-projects) | Any PC with a hosted API, or a GPU to run it all locally |
| Roleplay in text with ready-made characters | [SillyTavern](#frontends--chat-clients) + [KoboldCpp](#local-llm-inference--serving) + a [character card](#character-card-explorers--repositories) | A GPU, or a hosted API in place of KoboldCpp |
| Have a companion that acts on its own | [Autonomy & Proactivity](#autonomy--proactivity), then [Agent Security](#agent-security) | A machine that stays on |
| Build your own voice loop | [Pipecat](#agentic-ai-frameworks) + [faster-whisper](#voice-speech-to-text--turn-taking) + [Kokoro](#voice-text-to-speech) | Kokoro runs on a CPU; a GPU helps the rest |
| Give her a body | [VRoid Studio](#embodiment-avatars-vtubing--motion) + [three-vrm](#embodiment-avatars-vtubing--motion) for 3D, or [Live2D](#embodiment-avatars-vtubing--motion) for 2D | Any PC |
| Put her in a physical device | [Stack-chan](#physical-devices--robots) or [XiaoZhi](#physical-devices--robots) | An ESP32 board |
| Teach a model her voice or look | [Unsloth](#fine-tuning-datasets--synthetic-data) for text, [ai-toolkit](#image--video-generation) for images | An NVIDIA GPU |
| Offer a companion to other people | [Laws & Regulations](#laws--regulations) and [Agent Security](#agent-security), before you launch | Legal advice |

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Prior Art (the lists this one stands on)

This list exists in a small genre. Read these too — they overlap with this one but each has a different center of gravity.

- **[proj-airi/awesome-ai-vtubers](https://github.com/proj-airi/awesome-ai-vtubers)** ★548 — the densest single catalog of AI VTuber codebases (streaming-first: Bilibili/Twitch/YouTube integration, Live2D). Maintained by the team behind AIRI.
- **[DasterProkio/awesome-ai-companion](https://github.com/DasterProkio/awesome-ai-companion)** ★1.5k — the broadest catalog of companion projects, in English and Chinese, with a readiness and platform tag on every entry. Go there for the long tail of small projects; this list is deliberately more selective.
- **[parallelarc/Awesome-AI-Waifu](https://github.com/parallelarc/Awesome-AI-Waifu)** ★23 — companion-first rather than streaming-first; good frameworks/infrastructure split.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## YuriOS — My Project

*(Flagged up front per the disclosure above — take the framing with a grain of salt, but the code and book are real and free.)*

- **[YuriOS](https://github.com/yuri-os/YuriOS)** ([yurios.org](https://yurios.org)) ★66 `Apache-2.0` — An always-on, local-first, Apache-2.0 AI companion runtime. Its focus is the **mind**: a continuously running cognitive loop (sense → appraise → decide → act → reflect → regulate) that gives the companion its own goals, consolidates memory overnight ("dreaming"), tracks promises it's made to you, edits its own persona over time, and uses a conservative two-gate salience model to decide when it may message you unprompted. Its "hands" are tools served over a real, in-repo MCP server — timers, web search/page reading/background research, and a camera for selfies (a hosted route, or an SDXL, Krea 2 or Anima checkpoint on your own GPU) — behind an allowlist, rate limits and a JSONL audit of every call; she can also reach you over a Telegram bot. VRM or Live2D body; faster-whisper + Kokoro-82M/GPT-SoVITS + Silero VAD voice loop; everything it knows is stored as plain markdown in a git-backed "Vault" on your own disk. No account, no telemetry, any LLM backend via LiteLLM — a local GPU is optional if you point it at a hosted API.
- **[The Agentic Waifu Codex](https://yurios.org/book/)** (aka *Building Agentic Waifus*) — a free, 465-page, 45-chapter practitioner's book (text CC BY 4.0; code and the Yuri persona MIT): character design and lore, memory/RAG/agentic architecture, voice and avatar embodiment, five runnable reference implementations that build up to YuriOS itself, and the creator-economy/monetization side most technical guides skip. [PDF releases](https://github.com/yuri-os/AgenticWaifuCodex/releases/latest) · [source](https://github.com/yuri-os/AgenticWaifuCodex). Its appendices (tools/stacks, reading list, communities) fed directly into this list — if you want the long-form version of this document's reasoning, that's where it lives.

Where YuriOS sits relative to its nearest neighbors, honestly: **[AIRI](https://github.com/moeru-ai/airi)** has a much bigger community, ships further along the streaming/gaming axis (Minecraft, Factorio), and is the more mature *product*. **[z-waif](https://github.com/SugarcaneDefender/z-waif)** and **[Soul of Waifu](https://github.com/jofizcd/Soul-of-Waifu)** are more turnkey if you just want a working local waifu today. YuriOS's bet is narrower and specifically about the always-on autonomy/mind loop — if that's not what you're after, one of those three is probably the better starting point.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Full-Stack AI Companion / AI VTuber Projects

Complete, runnable companion/VTuber applications — pick one of these if you want something working end-to-end rather than assembling a stack yourself. (Looking for SillyTavern? It's under [Frontends](#frontends--chat-clients); ElizaOS is under [Agentic AI Frameworks](#agentic-ai-frameworks).)

- **[AIRI](https://github.com/moeru-ai/airi)** ★53k `MIT` — "A container of souls of AI waifu." Self-hosted, cross-platform (Web/macOS/Windows) companion with realtime voice chat and the ability to actually play games (Minecraft, Factorio). The most complete and actively developed project in this space; explicitly aimed at "Neuro-sama's altitude." Best single reference implementation to study.
- **[Open-LLM-VTuber](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber)** ★16k `MIT` — "Talk to any LLM with hands-free voice interaction." Runs fully offline, Live2D face, voice interruption support, cross-platform. Still a good pick for a working local voice+face companion with minimal setup, but v1 is winding down: its last release was in August 2025, and the team is planning a full v2 rewrite and isn't taking v1 feature requests.
- **[Ikaros-521/AI-Vtuber](https://github.com/Ikaros-521/AI-Vtuber)** ★4.7k `GPL-3.0` — Chinese-ecosystem-first virtual broadcaster; huge backend matrix (ChatGPT/Claude/Qwen/local models × Bilibili/Douyin/Kuaishou/YouTube/Twitch/TikTok × edge-tts/VITS/Bert-VITS2/so-vits-svc).
- **[N.E.K.O](https://github.com/Project-N-E-K-O/N.E.K.O)** ★3.4k `Apache-2.0` (formerly Xiao8) — open-source companion agents with realtime voice and vision, long-term memory, Live2D/3D avatars, game-companion modes, and a plugin market; Chinese/English.
- **[super-agent-party](https://github.com/heshengtao/super-agent-party)** ★2.9k `AGPL-3.0` — desktop companion with VRM models, VTube Studio control for Live2D, Tavern card support and multi-character group chat. It also connects to messaging apps and livestreams, and can control the computer it runs on (see [Agent Security](#agent-security)).
- **[LingChat](https://github.com/SlimeBoyOwO/LingChat)** ★2.5k `AGPL-3.0` — immersive galgame-style AI chat with emotional expressions, a desktop pet, scheduling, and interactive story modules.
- **[kimjammer/Neuro](https://github.com/kimjammer/Neuro)** ★2.1k `MIT` `dormant` — An open-source Neuro-sama recreation, built in seven days as a proof of concept and no longer actively developed; still a good minimal reference for the "AI VTuber that plays games and talks to chat" pattern.
- **[amica](https://github.com/semperai/amica)** ★1.6k `MIT` — Open-source interface for interactive 3D-character communication with voice synthesis/recognition; simpler and more embeddable than the above.
- **[Soul of Waifu](https://github.com/jofizcd/Soul-of-Waifu)** ★1.6k `custom` — Windows desktop app, Live2D/VRM avatars, voice chat, local GGUF model support, plus a full tabletop-RPG mode. Its own license describes it as source-available, not open source.
- **[my-neuro](https://github.com/morettt/my-neuro)** ★1.5k `MIT` — Another personal Neuro-sama-style recreation, actively iterated.
- **[ChatdollKit](https://github.com/uezo/ChatdollKit)** ★1.3k `Apache-2.0` — Unity SDK for turning a 3D model into a conversational avatar with speech, facial expressions, and animations.
- **[aituber-kit](https://github.com/tegnike/aituber-kit)** ★1.2k `custom` — Next.js/TypeScript toolkit for VRM + Live2D + Motion-PNG AI characters with YouTube Live chat ingestion built in; a good "closest stack match" if you're already in the JS/web ecosystem, and usable as a standalone web chat frontend. Free for non-commercial use; commercial use needs a separate license.
- **[ardha27/AI-Waifu-Vtuber](https://github.com/ardha27/AI-Waifu-Vtuber)** ★1.1k `no license` — AI streamer stack targeting YouTube/Twitch specifically.
- **[OpenAmika](https://github.com/zeekk0/OpenAmika)** ★947 `MIT` — MekaHime's self-hosted companion with a Live2D avatar, real-time voice chat, long-term memory, and a choice of hosted models via OpenRouter or local models via Ollama. The documented Windows setup uses an NVIDIA GPU, and Amika's avatar and voice are separate downloads with their own license terms.
- **[z-waif](https://github.com/SugarcaneDefender/z-waif)** ★620 `custom` — "Fully local program to make your own AI waifu." Ties together Oobabooga + RVC + Whisper + VTube Studio + Discord + Minecraft + a custom RAG memory. Explicitly framed as giving you the tools rather than a polished package — see [SugarcaneDefender](#creators--showcases) below for the accompanying tutorials.
- **[AIwaifu (HRNPH)](https://github.com/HRNPH/AIwaifu)** ★520 `GPL-2.0` — Fine-tunable, open-source AI waifu platform explicitly inspired by Neuro-sama.
- **[CapriCore](https://github.com/CapriChooms/CapriCore)** ★516 `GPL-3.0` — Desktop companion with local or hosted language models, optional voice, long-term memory, and permission controls for desktop tools. It documents Windows, Linux x86-64, and Apple Silicon builds, with some integrations specific to Windows. The code is GPL-3.0-only, and character artwork and optional packs have separate terms.
- **[XiaokeAI](https://github.com/liupig/xiaokeai)** ★626 `Apache-2.0` — Transparent 3D desktop companion for Windows with VRM, MMD, and GLB avatars, speech and lip-sync, and local memory. The source is Apache-2.0, and bundled third-party assets have their own licenses.
- Smaller or less active entries in the same genre, worth a look depending on your preferred LLM backend or platform: **[riko_project](https://github.com/rayenfeng/riko_project)** ★1.4k `MIT`, **[nekro-agent](https://github.com/KroMiose/nekro-agent)** ★1.2k `custom`, **[vixevia](https://github.com/IRedDragonICY/vixevia)** ★64 `MIT` `dormant`, **[Paraworks/BangDreamAi](https://github.com/Paraworks/BangDreamAi)** ★58 `no license` `dormant`, **[projectBEA](https://github.com/emqnuele/projectBEA)** ★38 `AGPL-3.0`

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Agentic AI Frameworks

General-purpose agent frameworks that aren't companion-specific but are commonly adapted for one — orchestration, tool use, multi-agent coordination.

- **[Model Context Protocol (MCP)](https://modelcontextprotocol.io)** / **[modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)** ★93k `mixed` — the open standard for connecting agents to tools and data sources, created by Anthropic and donated in December 2025 to the Linux Foundation's [Agentic AI Foundation](https://aaif.io). Increasingly the default way companion projects expose "hands" (file access, APIs, game controls) to an LLM. See also the [VTube Studio MCP server](https://github.com/hkopenai/vtube-studio-plugin-mcp-server) for a companion-specific example.
- **[OpenClaw](https://github.com/openclaw/openclaw)** ★397k `MIT` — "Your own personal AI assistant. Any OS. Any Platform." Not companion-specific out of the box, but its scale, cross-platform reach, and general-purpose assistant architecture make it a strong base to reskin into a persistent companion if you'd rather start from a massive, actively-maintained general agent than a waifu-specific project. It runs commands on your machine and installs third-party skills, so read [Agent Security](#agent-security) first.
- **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** ★278k `MIT` — "The agent that grows with you," from Nous Research. A self-improving, cross-platform-messaging agent framework; the "grows with you" framing and autonomous skill-creation loop overlap directly with what most companion projects in this list are trying to build from scratch, making it a viable companion foundation on its own. The same [security precautions](#agent-security) apply.
- **[CrewAI](https://github.com/crewAIInc/crewAI)** ★62k `MIT` — Role-based multi-agent orchestration; useful if your companion's "mind" is decomposed into cooperating sub-agents (a planner, a memory-writer, a persona-guard, etc.).
- **[LangGraph](https://github.com/langchain-ai/langgraph)** ★47k `MIT` — Graph-based agent orchestration from the LangChain team; the most common choice for building stateful, branching agent behavior (goal pursuit, multi-step planning) on top of an LLM.
- **[ElizaOS](https://github.com/elizaOS/eliza)** ★20k `MIT` — "Open source agentic operating system." TypeScript agent framework with a character-JSON persona spec and out-of-box connectors for Discord/Telegram/X/Farcaster/Bluesky/Slack. More general-purpose than waifu-specific, but its character file spec and multi-agent runtime are widely reused (see the [ElizaOS paper](https://arxiv.org/abs/2501.06781)).
- **[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/)** — Microsoft's successor to **[AutoGen](https://github.com/microsoft/autogen)** ★62k `MIT`, which went into maintenance mode in late 2025 and is now archived. AutoGen's multi-agent conversation patterns are still worth studying, but start new work on Agent Framework (Python and .NET; [PyPI](https://pypi.org/project/agent-framework/)).
- **[OpenAI Agents SDK](https://github.com/openai/openai-agents-python)** ★32k `MIT` and **[Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python)** ★8.9k `MIT` — first-party agent-building SDKs from the two largest hosted-model providers; good defaults if you're fine depending on a hosted API rather than local inference.
- **[Pipecat](https://github.com/pipecat-ai/pipecat)** ★18k `BSD-2-Clause` and **[LiveKit Agents](https://github.com/livekit/agents)** ★16k `Apache-2.0` — real-time voice-agent pipeline frameworks (STT → LLM → TTS orchestration with interruption handling); directly relevant to the voice-loop half of any companion.
- **[Mastra](https://github.com/mastra-ai/mastra)** ★30k `mixed`, **[Pydantic AI](https://github.com/pydantic/pydantic-ai)** ★22k `MIT`, **[Strands Agents](https://github.com/strands-agents/harness-sdk)** ★9.6k `Apache-2.0` (AWS) — newer, more typed/structured alternatives to the above; worth watching if you want strong schema guarantees around tool calls.
- **[AIAvatarKit](https://github.com/uezo/aiavatarkit)** ★719 `Apache-2.0` — Python framework for conversational avatars that combines real-time speech, LLM responses, and controls for expressions and animations. Includes a browser client and a WebSocket API for custom frontends.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Autonomy & Proactivity

What makes a companion *agentic*: running while you're away, keeping its own goals, and deciding when to message you first. Few open projects do all of this. [YuriOS](#yurios--my-project) (mine) is built around it, and [Hermes Agent](#agentic-ai-frameworks) and [OpenClaw](#agentic-ai-frameworks) cover parts of it as general-purpose agents.

- **[AstrBot](https://github.com/AstrBotDevs/AstrBot)** ★49k `AGPL-3.0` — agent framework that puts one persona into QQ, WeChat, Telegram, Discord and other messaging apps, with plugins and a web dashboard. A solid way for a companion to reach you where you already are; proactive messaging comes from community plugins.
- **[Headlong](https://github.com/laude-institute/headlong)** ★1.3k `Apache-2.0` — small agent harness that keeps a continuous stream of thought going between messages. Worth studying for the always-on loop itself. The authors call it alpha research software and say to run it in a sandbox.
- **[A Life of Its Own](https://arxiv.org/abs/2611.12076)** — study of twelve open-source repositories and ten people who built or modified their own agentic companions. It covers what companions record while you're away and whether a "no" actually limits later contact. Read it before you design a proactive loop.
- **[Generative Agents](https://arxiv.org/abs/2304.03442)** — Park et al. use memory retrieval, reflection and planning to give agents continuity and initiative; most of the loops above descend from it.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Agent Security

A companion with tools, long-term memory and an open inbox is a bigger target than a chatbot. Anything it reads can carry instructions: a web page, an email, a message from a stranger, or a skill you installed. If those instructions reach its memory or persona file, they outlast the conversation.

**The basics, before you give a companion hands:**

- Run it as a separate low-privilege user or in a container, not as you.
- Allowlist its tools, and require your approval for anything that spends money, deletes files or messages other people.
- Install few skills or plugins, read them first, and pin their versions.
- Keep the persona and memory files in git and review what changes. If your companion isn't meant to edit its own persona, make that file read-only.
- Don't expose its web interface to the internet without authentication.

**References:**

- **[OpenClaw security docs](https://docs.openclaw.ai/gateway/security)** — the project's own threat model and hardening steps, including the `openclaw security audit` command. The key point: one gateway is one trust boundary, so don't share it with people you don't trust.
- **[OpenClaw Security Hardening Guide](https://labs.cloudsecurityalliance.org/agentic/agentic-openclaw-hardening-guide-v1/)** (Cloud Security Alliance, March 2026 draft) — covers malicious skills and treats the `SOUL.md` persona file as security-critical configuration. Most of it applies to any agent built this way.
- **[OWASP: Memory & Context Poisoning](https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/)** — the entry most relevant to companions in OWASP's Top 10 for Agentic Applications.
- **[Don't Let the Claw Grip Your Hand](https://arxiv.org/abs/2603.10387)** — academic security analysis of OpenClaw, with a proposed defense layer.
- **[Not What You've Signed Up For](https://arxiv.org/abs/2302.12173)** — the 2023 paper that introduced indirect prompt injection, the attack behind most of the above.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Memory & Long-Term Context

The hardest unsolved problem in this space — giving a companion continuity across sessions without an ever-growing, ever-more-expensive context window.

- **[Letta](https://github.com/letta-ai/letta-code)** ★4.1k `Apache-2.0` (née **MemGPT**) — the foundational paper/system for OS-style paged memory management in LLM agents ([Packer et al., arXiv:2310.08560](https://arxiv.org/abs/2310.08560)); still the reference architecture most memory systems in this space cite. Development moved to the `letta-code` repo linked here; the [original repo](https://github.com/letta-ai/letta) ★26k `Apache-2.0` now holds only the retired V1 server and its history.
- **[Mem0](https://github.com/mem0ai/mem0)** ★71k `Apache-2.0` — "Universal memory layer for AI agents." A widely adopted drop-in memory layer; simple API, good defaults.
- **[Hindsight](https://github.com/hindsightai/hindsight)** ★77k `MIT` — memory system built around three operations (retain, recall and reflect), aimed at agents that learn over time rather than just look up old messages. Runs as a local server or embedded in Python. [Paper](https://arxiv.org/abs/2512.12818).
- **[Honcho](https://github.com/plastic-labs/honcho)** ★8.7k `AGPL-3.0` — builds an evolving model of each person the agent talks to, reasoning over messages in the background. A close fit for a companion that should come to know *you*, not just your facts. Self-hosted or managed.
- **[Graphiti / Zep](https://github.com/getzep/graphiti)** ★34k `Apache-2.0` — temporally-aware knowledge graphs for agent memory; the state of the art if you need memory that understands *when* a fact was true, not just that it was.
- **[Microsoft GraphRAG](https://github.com/microsoft/graphrag)** ★38k `MIT` — graph-structured retrieval-augmented generation; a heavier-weight alternative to flat vector RAG for companions with large amounts of lore/history to draw on.
- **Vector stores:** [Qdrant](https://github.com/qdrant/qdrant) ★36k `Apache-2.0`, [Chroma](https://github.com/chroma-core/chroma) ★30k `Apache-2.0`, [pgvector](https://github.com/pgvector/pgvector) ★24k `PostgreSQL`, [Weaviate](https://github.com/weaviate/weaviate) ★17k `mixed` — the underlying retrieval layer most of the above (or a DIY memory system) sits on top of.
- Related benchmarks worth knowing about when evaluating any of these: **[LongMemEval](https://github.com/xiaowu0162/LongMemEval)** ★1.3k `MIT` ([arXiv:2410.10813](https://arxiv.org/abs/2410.10813)), **[LoCoMo](https://github.com/snap-research/locomo)** ★1.3k `CC BY-NC 4.0` `dormant`. Treat vendors' published scores as marketing: test setups differ, and [Ground Truth First](https://arxiv.org/abs/2607.21962) describes label errors and contamination in benchmarks of this kind.
- **[PersonaMem](https://github.com/bowen-upenn/PersonaMem)** ★213 `MIT` — benchmark for tracking changes in a user's preferences across sessions and applying their current preferences to new requests. [Paper](https://arxiv.org/abs/2504.14225).

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Local LLM Inference & Serving

- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** ★141k `MIT` — C/C++ inference engine for running GGUF models on hardware from phones to servers. It provides a local API server and forms the basis of tools such as KoboldCpp.
- **[Ollama](https://github.com/ollama/ollama)** ★192k `MIT` — the easiest on-ramp to running local models; most companion projects' "point it at a local model" instructions assume this.
- **[vLLM](https://github.com/vllm-project/vllm)** ★100k `Apache-2.0` and **[SGLang](https://github.com/sgl-project/sglang)** ★40k `Apache-2.0` — high-throughput serving engines, relevant once you're running a companion for more than one user or need low-latency batched inference.
- **[LiteLLM](https://github.com/BerriAI/litellm)** ★66k `mixed` — a unified API/router across local and hosted LLM providers; the layer that lets a companion swap backends (LM Studio ↔ Ollama ↔ OpenRouter ↔ a hosted API) without touching application code.
- **[oobabooga/textgen](https://github.com/oobabooga/textgen)** ★48k `AGPL-3.0` (formerly text-generation-webui) — the long-standing general-purpose local LLM web UI; still the backend of choice for several projects above (z-waif included).
- **[LM Studio](https://lmstudio.ai)** — the most popular local-model GUI/OpenAI-compatible server for non-CLI users.
- **[KoboldCpp](https://github.com/LostRuins/koboldcpp)** ★13k `AGPL-3.0` — Portable GGUF inference server with the bundled KoboldAI Lite interface. It imports Tavern cards and supports world info and persistent story saves, so you can run and use a roleplay model from the same package.
- **[MLX](https://github.com/ml-explore/mlx)** ★30k `MIT` / **[mlx-lm](https://github.com/ml-explore/mlx-lm)** (Apple Silicon) and **[TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)** ★15k `mixed` (NVIDIA) — hardware-specific inference runtimes worth knowing if you're optimizing for a specific machine.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Open / Roleplay-Tuned Language Models

Base models with strong open weights, plus the community fine-tunes that specifically target character consistency and roleplay over raw benchmark performance. This category turns over faster than any other here — treat named models as starting search terms, not permanent recommendations.

- **Base model families actively used as companion foundations (as of late 2026):** [Qwen 3.x and 4](https://huggingface.co/Qwen) (Alibaba), [Gemma 4](https://huggingface.co/google) (Google), [DeepSeek V4](https://huggingface.co/deepseek-ai), [GLM-5.x](https://huggingface.co/zai-org) (Z.ai), [Kimi K3](https://huggingface.co/moonshotai) (Moonshot AI), [Mistral Small 4 / Large 4](https://huggingface.co/mistralai), and [Llama 4](https://huggingface.co/meta-llama) (Meta; no newer Llama since April 2025). For a single consumer GPU, start with [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) (December 2026), [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) or Gemma 4. The full DeepSeek, GLM and Kimi models are far too large for home hardware, so most people use them through an API. Pick based on your VRAM budget and licensing needs — and check the license per model, not per family: e.g. Gemma 4, Qwen3.8-27B and Qwen4-35B-A3B are Apache-2.0, and DeepSeek V4.1 and [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) are MIT, while Llama 4, Mistral Large 4, Kimi K3 and GLM-5.4 ship under their own custom licenses.
- **Active roleplay/creative-writing fine-tuners:** **[TheDrummer](https://huggingface.co/TheDrummer)** — the most prolific current RP fine-tuner (Behemoth, Artemis, Orion, etc., on recent bases); **[Gryphe](https://huggingface.co/Gryphe)** — the MythoMax author, now publishing Pantheon and StyleTune fine-tunes of Gemma 4 and Qwen; **[LatitudeGames](https://huggingface.co/LatitudeGames)** — Apache-2.0 storytelling models from the makers of AI Dungeon. Earlier-generation but still widely referenced: **[Sao10K](https://huggingface.co/Sao10K)** (Euryale, Fimbulvetr) and **[anthracite-org](https://huggingface.co/anthracite-org)** (Magnum).
- **[NousResearch Hermes](https://huggingface.co/NousResearch)** line — strong general instruction-following fine-tunes frequently reused as a roleplay base. Their latest release is [Arete-27B](https://huggingface.co/NousResearch/Arete-27B) (November 2026, Apache-2.0).
- **Quantized (GGUF) builds** of almost all of the above are published by **[bartowski](https://huggingface.co/bartowski)** and **[mradermacher](https://huggingface.co/mradermacher)** — usually the fastest way to run a new release in llama.cpp/Ollama/LM Studio.
- **Historical favorites** you'll still see in older guides: [MythoMax-L2-13B](https://huggingface.co/Gryphe/MythoMax-L2-13b), [Fimbulvetr-11B-v2](https://huggingface.co/Sao10K/Fimbulvetr-11B-v2), [Psyfighter2 (GGUF)](https://huggingface.co/KoboldAI/LLaMA2-13B-Psyfighter2-GGUF), [Chronos-Hermes-13B](https://huggingface.co/Austism/chronos-hermes-13b-v2) — 2023–24-era Llama-2/Solar fine-tunes, now outclassed by the families above.
- For what's good *this month*, check the current roleplay-model megathread on [r/LocalLLaMA](https://reddit.com/r/LocalLLaMA) or [r/SillyTavernAI](https://reddit.com/r/SillyTavernAI).

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Abliteration & Refusal Reduction

Abliteration modifies an existing model to reduce learned refusal behavior. Model cards sometimes describe the resulting checkpoints as “uncensored.”

- **[Heretic](https://github.com/Vinay-Umrethe/heretic)** ★1.4k `AGPL-3.0` — tool that automates refusal reduction while measuring how far the modified model's outputs drift from the original. This is the community-maintained fork led by Vinay Umrethe. Creator Philipp Emanuel Weidmann [archived the original repository](https://github.com/p-e-w/heretic/issues/601) on November 28, 2026. The [original repository](https://github.com/p-e-w/heretic) ★50k `AGPL-3.0` remains available as a read-only archive.
- **[OBLITERATUS](https://github.com/elder-plinius/OBLITERATUS)** ★11k `AGPL-3.0` — Toolkit with a web UI and benchmarks for comparing refusal-reduction methods across models. Its benchmarks report refusal rates and measures of output quality and drift.
- **[remove-refusals-with-transformers](https://github.com/Sumandora/remove-refusals-with-transformers)** ★2.5k `Apache-2.0` `dormant` — Sumandora's implementation using Hugging Face Transformers, referenced in model cards from huihui-ai.
- **[abliterator](https://github.com/FailSpy/abliterator)** ★879 `MIT` `dormant` — Early Python library for experimenting with feature ablation on models supported by TransformerLens. The repository's last update was in June 2024.
- **[Abliterix](https://github.com/wuwangzhang1216/abliterix)** ★342 `AGPL-3.0` — Heretic-derived toolkit that adds LoRA-based steering and edits targeting individual mixture-of-experts components.
- **[Refusal in Language Models Is Mediated by a Single Direction](https://arxiv.org/abs/2406.11717)** — Arditi et al.'s foundational NeurIPS 2024 paper and [reference implementation](https://github.com/andyrdt/refusal_direction) ★517 `Apache-2.0` `dormant` The later study [There Is More to Refusal in Large Language Models than a Single Direction](https://arxiv.org/abs/2602.02132) examines the limits of that finding.
- **[huihui-ai](https://huggingface.co/huihui-ai/collections)** — Publishes abliterated checkpoints across several model families, including many GGUF builds.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Voice: Text-to-Speech

- **[GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS)** ★66k `MIT` — few-shot voice cloning with strong quality-per-sample-of-reference-audio; a popular choice specifically for cloning an anime/VTuber-style voice. The repo moved to the bilibili organization in November 2026. The original author also keeps a [fork](https://github.com/RVC-Boss/GPT-SoVITS) ★400 `MIT` where new issues are being filed, so check both.
- **[VoxCPM](https://github.com/OpenBMB/VoxCPM)** ★47k `Apache-2.0` — multilingual TTS with voice cloning and voice design from a text description. The [VoxCPM2 weights](https://huggingface.co/openbmb/VoxCPM2) are Apache-2.0 too.
- **[Coqui TTS / XTTS-v2](https://github.com/coqui-ai/TTS)** ★46k `MPL-2.0` `dormant` — TTS toolkit with short-sample voice cloning via XTTS-v2. Use the maintained **[idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS)** ★2.4k `MPL-2.0` fork for current Python and PyTorch support. The toolkit uses MPL-2.0. The [XTTS-v2 model license](https://huggingface.co/coqui/XTTS-v2/blob/main/LICENSE.txt) limits the weights and their outputs to noncommercial use.
- **[Fish Speech](https://github.com/fishaudio/fish-speech)** ★34k `custom` — Multilingual zero-shot TTS and voice cloning. The repository uses the [Fish Audio Community License](https://github.com/fishaudio/fish-speech/blob/main/LICENSE). The newer [Drama 3](https://huggingface.co/fishaudio/drama-3) weights, built for multi-character scenes, use the same license: free for research, non-commercial use and small businesses, but offering it as a hosted service needs a separate one. The older [S2 Pro weights](https://huggingface.co/fishaudio/s2-pro) use the stricter Fish Audio Research License.
- **[Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)** ([repo](https://github.com/hexgrad/kokoro) ★11k `Apache-2.0` `dormant`) — small (82M param), fast, Apache-2.0 TTS model; a common default for local-first, CPU-friendly companion voices (used by YuriOS, among others).
- **[Resemble Chatterbox](https://github.com/resemble-ai/chatterbox)** ★29k `MIT` — open TTS with zero-shot cloning and an emotion-exaggeration control, useful for giving a character a recognizable emotional range. Resemble AI [retired it in August 2026](https://github.com/resemble-ai/chatterbox#readme): the code still works, but it gets no more updates or support.
- **[IndexTTS](https://github.com/index-tts/index-tts)** ★26k `custom` — controllable zero-shot TTS with fine-grained duration and emotion control.
- **[CosyVoice](https://github.com/QwenAudio/CosyVoice)** ★25k `Apache-2.0` — multilingual voice generation with full inference/training/deployment tooling.
- **[F5-TTS](https://github.com/SWivid/F5-TTS)** ★16k `MIT` — Flow-matching zero-shot TTS that clones a voice from a short reference clip. The code is MIT-licensed and the pretrained weights are CC BY-NC.
- **[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)** ★16k `Apache-2.0` — Streaming multilingual TTS with voice design and cloning. The [1.7B Base checkpoint](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) is Apache-2.0.
- **[OmniVoice](https://github.com/k2-fsa/OmniVoice)** ★19k `Apache-2.0` — voice cloning across 600+ languages. The code is Apache-2.0, but the pretrained weights are non-commercial (CC BY-NC).
- **[Pocket TTS](https://github.com/kyutai-labs/pocket-tts)** ★11k `MIT` — Kyutai's small TTS, designed to run on a CPU, so the GPU stays free for the language model. The [weights](https://huggingface.co/kyutai/pocket-tts) are CC BY 4.0 and need a Hugging Face login.
- **[Sesame CSM](https://github.com/SesameAILabs/csm)** ★15k `Apache-2.0` `dormant` ([weights](https://huggingface.co/sesame/csm-1b)) — a conversational speech model that conditions on dialogue context, so prosody follows the flow of the conversation rather than each line in isolation.
- **[RVC (Retrieval-based Voice Conversion)](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI)** ★40k `MIT` — real-time-capable voice conversion; "train a good VC model with ≤10 min of data." Frequently paired with a separate TTS engine as a voice-conversion pass.
- **Older but still used:** [Bark](https://github.com/suno-ai/bark) ★39k `MIT` `dormant` (expressive — laughs, sighs, tone — but heavy and hard to control), [OpenVoice](https://github.com/myshell-ai/OpenVoice) ★39k `MIT` `dormant`, [MeloTTS](https://github.com/myshell-ai/MeloTTS) ★7.8k `MIT` `dormant`, [StyleTTS2](https://github.com/yl4579/StyleTTS2) ★6.4k `MIT` `dormant`, [Orpheus](https://huggingface.co/canopylabs/orpheus-3b-0.1-ft). Bark, MeloTTS and StyleTTS2 haven't been updated since 2024.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Voice: Speech-to-Text & Turn-Taking

- **[Whisper](https://github.com/openai/whisper)** ★117k `MIT` / **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** ★28k `MIT` — the default open STT stack; faster-whisper (CTranslate2-backed) is what most real-time companion projects actually deploy for latency reasons.
- **[whisper.cpp](https://github.com/ggml-org/whisper.cpp)** ★57k `MIT` — C/C++ Whisper implementation with quantized models for local transcription on CPUs and edge devices.
- **[Silero VAD](https://github.com/snakers4/silero-vad)** ★11k `MIT` — lightweight speech activity detector for identifying speech and pauses in microphone audio. A turn detector can use that signal to help decide when to reply.
- **[RealtimeSTT](https://github.com/KoljaB/RealtimeSTT)** ★10k `Apache-2.0` / **[RealtimeTTS](https://github.com/KoljaB/RealtimeTTS)** ★4.1k `Apache-2.0` (same author) — streaming wrappers with built-in VAD and wake-word support that specifically target low first-byte latency for conversational use.
- **[Moshi](https://github.com/kyutai-labs/moshi)** ★12k `Apache-2.0` (Kyutai) — a full-duplex speech-text model that listens and speaks at the same time, so it can handle interruptions and backchannels without a separate turn-taking layer. Kyutai's **[Unmute](https://github.com/kyutai-labs/unmute)** ★1.6k `MIT` applies their streaming STT/TTS around any text LLM instead.
- **[PersonaPlex](https://github.com/NVIDIA/personaplex)** ★13k `MIT` (NVIDIA) — full-duplex model based on Moshi that adds what a companion needs: a text prompt sets the persona and a clip sets the voice. It only remembers about the last 2.5 minutes of conversation. The [weights](https://huggingface.co/nvidia/personaplex-7b-v1) use NVIDIA's open model license.
- **[Haru](https://github.com/higurashi-ai/Haru)** ★1.5k `Apache-2.0` — full-duplex model with a text character card and a reference voice clip, in nine languages including Japanese. The [4B weights](https://huggingface.co/higurashi-ai/Haru-4B) are Apache-2.0 and need about 12 GB of GPU memory. It's a pretrained base model released for research, so expect rough edges.
- NVIDIA **[Parakeet](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)** / **[Canary](https://huggingface.co/nvidia/canary-1b-flash)** — very fast open STT models worth benchmarking against faster-whisper if latency is your bottleneck.
- **[Qwen3-ASR](https://github.com/QwenLM/Qwen3-ASR)** ★4.1k `Apache-2.0` — multilingual speech recognition in 0.6B and 1.7B sizes; worth testing against Whisper, especially for Chinese.
- **[Smart Turn](https://github.com/pipecat-ai/smart-turn)** ★1.8k `BSD-2-Clause` — Audio-based turn detection from the Pipecat team. It estimates whether the speaker has finished, including when a pause occurs mid-sentence.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Embodiment: Avatars, VTubing & Motion

- **[VTube Studio](https://store.steampowered.com/app/1325860/VTube_Studio/)** + its **[public API](https://github.com/DenchiSoft/VTubeStudio)** ★1.4k `MIT` — Live2D tracking and animation app used by projects such as z-waif. [VTubeStudioJS](https://github.com/Hawkbat/VTubeStudioJS) and the [VTube Studio MCP server](https://github.com/hkopenai/vtube-studio-plugin-mcp-server) provide programmatic control. AIRI, Open-LLM-VTuber, and OpenAmika render Live2D in their own frontends.
- **[VMC Protocol](https://protocol.vmc.info/)** ([sh-akira/VirtualMotionCapture](https://github.com/sh-akira/VirtualMotionCapture) ★831 `MIT`) — MIT-licensed OSC-over-UDP protocol for streaming avatar motion between apps; the closest thing this space has to a universal wire format. Senders include VSeeFace/Waidayo/MocapForAll; receivers include Warudo/VNyan/EVMC4U/three-vrm.
- **[three-vrm](https://github.com/pixiv/three-vrm)** ★2.5k `MIT` + **[VRM specification](https://github.com/vrm-c/vrm-specification)** — the standard 3D humanoid avatar format for web/three.js-based companions, plus its Unity counterpart **[UniVRM](https://github.com/vrm-c/UniVRM)** ★3.5k `MIT`.
- **[VRoid Studio](https://vroid.com/en/studio)** / **[VRoid Hub](https://hub.vroid.com)** — the easiest free tool for making (and sharing) your own VRM avatar without 3D modeling skills.
- **[Live2D Cubism](https://www.live2d.com/en/)** (Editor + SDK) — widely used proprietary tooling for rigging and animating 2D avatars. The Editor has free and Pro tiers, and the SDK is free to download for development. Publication follows [Live2D's release terms](https://www.live2d.com/en/sdk/license/), which list specific AI/chatbot plans and exclude expandable applications from the individual and small-business exemption.
- **[Inochi2D](https://github.com/Inochi2D/inochi2d)** ★2.0k `BSD-2-Clause` — Open-source 2D puppet rigging and rendering SDK with a companion editor, [Inochi Creator](https://github.com/Inochi2D/inochi-creator).
- **[See-through](https://github.com/shitagaki-lab/see-through)** ★6.5k `Apache-2.0` — splits a single anime illustration into up to 23 clean layers (hair, face, eyes, clothing), with hidden parts filled in. That automates much of the slow cutting work before rigging. SIGGRAPH 2026.
- **[TalkingHead](https://github.com/met4citizen/TalkingHead)** ★1.8k `MIT` — JavaScript library for driving real-time lip-sync and animation on full-body rigged 3D avatars in the browser.
- **[Kimodo](https://github.com/nv-tlabs/kimodo)** ★5.0k `Apache-2.0` (NVIDIA) — generates 3D body motion from a text prompt plus pose and path constraints. Useful for idle and gesture animations, though you'll need to retarget the output to your avatar's skeleton.
- **[Warudo](https://warudo.app)**, **[VNyan](https://suvidriel.itch.io/vnyan)**, **[VSeeFace](https://www.vseeface.icu)** — VRM/3D avatar rigs and streaming tools, each supporting VMC-protocol input from a companion backend.
- **[CharacterStudio](https://github.com/M3-org/CharacterStudio)** ★422 `MIT` — open-source VRM avatar creation/customization tool.
- **[vrm-samples](https://github.com/madjin/vrm-samples)** ★108 `no license` `dormant` — a collection of openly-licensed VRM avatar models to start from instead of commissioning one (not updated since 2022, but the models still work).
- **[ARKit blendshapes](https://developer.apple.com/documentation/arkit/arfaceanchor/blendshapelocation)** (52-shape standard) — the de facto facial-expression interchange format if you're doing camera-based face tracking (iPhone or otherwise) to drive an avatar.
- **Lip-sync & face animation** (for photo/illustration-based characters rather than rigged avatars):
  - **[LivePortrait](https://github.com/KlingAIResearch/LivePortrait)** ★20k `MIT` — animates a single portrait image from a driving video or expression parameters; a cheap way to give a static character illustration a moving face.
  - **[MuseTalk](https://github.com/TMElyralab/MuseTalk)** ★7.4k `MIT` — real-time, high-quality lip-sync for driving a face from your companion's TTS audio.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Physical Devices & Robots

Bodies you can put on a desk. All three have open firmware or SDKs.

- **[XiaoZhi](https://github.com/78/xiaozhi-esp32)** ★35k `MIT` — voice companion firmware for cheap ESP32 boards, with offline wake word, on-screen expressions and MCP device control. The device side is open, but by default the language model, voice and memory run on the vendor's cloud.
- **[Stack-chan](https://github.com/stack-chan/stack-chan)** ★2.0k `Apache-2.0` — small, expressive desktop robot built on the M5Stack CoreS3, with open firmware, cases and schematics. The most approachable build here.
- **[Reachy Mini](https://github.com/pollen-robotics/reachy_mini)** ★1.8k `Apache-2.0` — expressive desktop robot from Pollen Robotics and Hugging Face. The SDK is open and includes a simulator, so you can develop before buying the hardware.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Image & Video Generation

Useful for character art, expression sheets, promotional material, or dynamically generated scenes.

- **[ComfyUI](https://github.com/Comfy-Org/ComfyUI)** ★154k `GPL-3.0` — node-based workflow tool; the most flexible and now the de facto standard for anyone doing non-trivial image/video-gen pipelines (LoRA stacking, ControlNet, batch expression generation).
- **[AUTOMATIC1111 / stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui)** ★166k `AGPL-3.0` — the original simple web UI for Stable Diffusion and still the most-documented, but its main branch hasn't had a commit since 2024. New users wanting the same interface should use **[Forge](https://github.com/lllyasviel/stable-diffusion-webui-forge)** ★13k `AGPL-3.0` `dormant` (faster, lower VRAM; its own development slowed in 2025) or the actively maintained **[reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge)** ★1.1k `AGPL-3.0`.
- **[InvokeAI](https://github.com/invoke-ai/InvokeAI)** ★30k `Apache-2.0` — polished, canvas-centric creative UI; a good middle ground between A1111-style simplicity and ComfyUI's power.
- **[SwarmUI](https://github.com/mcmonkeyprojects/SwarmUI)** ★4.9k `MIT` — a friendlier front end that runs ComfyUI as its backend, so you can drop into the node graph when you need to.
- **[Fooocus](https://github.com/lllyasviel/Fooocus)** ★54k `GPL-3.0` `dormant` — "focus on prompting," a much simpler SDXL UI; now in limited long-term support (bug fixes only), so fine to use but don't expect new model support.
- **Image checkpoints** — [SDXL 1.0](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0), [FLUX.1 Schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell), and [Stable Diffusion 3 Medium](https://huggingface.co/stabilityai/stable-diffusion-3-medium). ComfyUI supports all three, including a [FLUX.1 workflow](https://docs.comfy.org/tutorials/flux/flux-1-text-to-image). Fooocus focuses on SDXL. Check the selected UI's backend support and the checkpoint's license before building around it.
- **Anime-style checkpoints:** **[Illustrious XL](https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0)**, **[NoobAI-XL](https://huggingface.co/Laxhar/noobai-XL-1.1)**, **[Pony Diffusion V6 XL](https://civitai.com/models/257749/pony-diffusion-v6-xl)**, and **[Animagine XL 4.0](https://huggingface.co/cagliostrolab/animagine-xl-4.0)** — the SDXL-based anime lineages that most current character LoRAs target. **[Anima](https://huggingface.co/circlestone-labs/Anima)** is the main newer alternative: a 2B anime model with its own architecture, made with Comfy Org and supported natively in ComfyUI. Its license is non-commercial. The older SD1.5-era anime models largely descend from the leaked NovelAI checkpoint (see [Adjacent Reading](#adjacent-reading-not-strictly-open-source)).
- **[Civitai](https://civitai.com)** — the primary source and community hub for downloading all of the above: base models, character/style LoRAs, embeddings, and ControlNet/VAE add-ons. Since [April 2026](https://civitai.com/articles/28369/two-front-doors-civitaicom-civitaired-and-whats-next) civitai.com shows only safe-for-work content; the full catalog is on civitai.red under the same account.
- **Training a character LoRA**, so she looks like the same person in every picture: **[ai-toolkit](https://github.com/ostris/ai-toolkit)** ★13k `MIT` is the easier start and covers recent image and video models; **[sd-scripts](https://github.com/kohya-ss/sd-scripts)** ★7.3k `Apache-2.0` is the long-standing choice for SDXL and the anime checkpoints above.
- **Video generation:** **[Wan 2.2](https://github.com/Wan-Video/Wan2.2)** ★22k `Apache-2.0` (Alibaba) and **[LTX-2](https://github.com/Lightricks/LTX-2)** ★11k `Apache-2.0` (Lightricks; generates synchronized audio and video) — open-weight text/image-to-video models for animated character clips, mostly run through ComfyUI. The newest LTX weights are [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5), under Lightricks' own community license. The older [LTX-Video](https://github.com/Lightricks/LTX-Video) ★12k `Apache-2.0` is still available.
- **Video models with regional limits:** the licenses for **[MiniMax-H3](https://github.com/MiniMax-AI/MiniMax-H3)** ★13k `custom` (excludes the US, EU, UK and South Korea) and **[HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo)** ★13k `custom` (excludes the EU, UK and South Korea) grant no rights in those places, even for personal use.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Character Formats & Persona Standards

- **[Character Card Spec V3](https://github.com/kwaroran/character-card-spec-v3)** ★124 `MIT` `dormant` — the current character-card interchange standard; supersedes V2.
- **[Character Card Spec V2](https://github.com/malfoyslastname/character-card-spec-v2)** ★209 `no license` `dormant` — still widely supported for backward compatibility across frontends.
- **[SillyTavern World Info docs](https://docs.sillytavern.app/usage/core-concepts/worldinfo/)** — the reference explanation of lorebook/world-info mechanics (keyword-triggered context injection), which most companion memory systems reinvent in some form.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Character Card Explorers & Repositories

Sites for browsing and downloading ready-made character cards (PNG/JSON, V2/V3 spec) that drop straight into SillyTavern or any compatible frontend.

- **[Chub.ai / CharacterHub](https://chub.ai)** — the largest and most actively moderated card repository, with V2/V3 filtering and an active creator community.
- **[AICharacterCards.com](https://aicharactercards.com)** — a large curated V2/V3 card library.
- **[CharaVault](https://charavault.net)** — a 195k+ card preservation archive with direct PNG/JSON downloads, moderated uploads, and a public API.
- **[RisuRealm](https://realm.risuai.net)** — the card-sharing hub for RisuAI; supports V2, V3, and CHARX card downloads alongside lorebooks and presets.
- **[Pygmalion.chat](https://pygmalion.chat)** — PygmalionAI's own card library; cards are explicitly designed to import/export without lock-in.
- **[Datacat](https://datacat.run/characters/recent)** — a tag-browsable index of public character cards.
- **[JanitorAI](https://janitorai.com)** — closed roleplay platform with a large character catalog. The third-party [jai-card-extractor](https://github.com/erpocalypse/jai-card-extractor) exports SillyTavern-compatible character JSON and can export the lorebook as a separate JSON file.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Frontends & Chat Clients

- **[SillyTavern](https://github.com/SillyTavern/SillyTavern)** ★37k `AGPL-3.0` — the dominant self-hosted LLM roleplay frontend. Not a "waifu app" per se, but most character-card/lorebook-based companions in this list are built on top of it or compatible with it (see [Character Formats](#character-formats--persona-standards)). Large extension ecosystem — see [SillyTavern-CharacterLibrary](https://github.com/Sillyanonymous/SillyTavern-CharacterLibrary) as one example.
- **[Open WebUI](https://github.com/open-webui/open-webui)** ★163k `custom` — General-purpose self-hosted LLM chat UI that can serve as a base for custom applications. Its [license guide](https://docs.openwebui.com/license/) generally requires preserving Open WebUI branding above 50 users per rolling 30-day period unless a separate license applies.
- **[RisuAI](https://github.com/kwaroran/Risuai)** ★1.9k `GPL-3.0` — Cross-platform roleplay client with character cards, lorebooks, and multiple LLM backends. It supports the V3 character-card format and its CHARX archives for carrying assets with a card.
- **[TauriTavern](https://github.com/Darkatse/TauriTavern)** ★2.8k `AGPL-3.0` — SillyTavern rebuilt with Tauri and Rust as a native desktop and mobile app. A good way to get the SillyTavern experience on a phone.
- **[Marinara Engine](https://github.com/Pasta-Devs/Marinara-Engine)** ★857 `AGPL-3.0` — newer local chat, roleplay and game frontend designed around multiple AI agents working at once. Still in beta.
- **[Agnai](https://github.com/agnaistic/agnai)** ★801 `AGPL-3.0` — Self-hostable roleplay frontend with multi-user and multi-character chats, memory books, and support for multiple model backends.
- Several [Full-Stack projects](#full-stack-ai-companion--ai-vtuber-projects) — notably aituber-kit and amica — also work as standalone web chat frontends.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Fine-Tuning, Datasets & Synthetic Data

If prompting and RAG aren't getting your companion's voice consistent enough, this is the next rung up. One caveat for agentic companions: a fine-tune on roleplay data alone tends to cost the model its tool calling (it starts narrating actions instead of calling the tool), so mix tool-use data in alongside the character data.

- **[Unsloth](https://github.com/unslothai/unsloth)** ★86k `Apache-2.0` — the most popular open fine-tuning library, and the one to start with on a single consumer GPU: LoRA/QLoRA/full fine-tunes with much lower VRAM use and faster training than stock Hugging Face, and it usually supports new open-model releases within days. A LoRA on a 4B model at 16k-token context fits on a 16 GB card.
- **[LlamaFactory](https://github.com/hiyouga/LlamaFactory)** ★77k `Apache-2.0` and **[Axolotl](https://github.com/axolotl-ai-cloud/axolotl)** ★13k `Apache-2.0` — config-driven fine-tuning frameworks (LoRA/QLoRA/full fine-tune, multi-GPU) for adapting a base model to a specific character voice; LlamaFactory adds a web UI.
- **[TRL](https://github.com/huggingface/trl)** ★20k `Apache-2.0` and **[PEFT](https://github.com/huggingface/peft)** ★22k `Apache-2.0` (Hugging Face) — the SFT/DPO trainers and LoRA adapters that the frameworks above are built on; use them directly if you want full control of the training loop.
- **[distilabel](https://github.com/argilla-io/distilabel)** ★3.5k `Apache-2.0` and **[synthetic-data-generator](https://github.com/argilla-io/synthetic-data-generator)** ★593 `Apache-2.0` `dormant` (Argilla) — pipelines for generating synthetic training/preference data, relevant if you're building an SFT/DPO dataset from your companion's own conversation logs. The original authors have moved on from both; community members now maintain distilabel, while synthetic-data-generator is unmaintained.
- **[Magpie](https://github.com/magpie-align/magpie)** ★908 `MIT` `dormant` — a method for generating high-quality instruction data directly from an aligned model, no seed prompts needed.
- **Roleplay datasets on Hugging Face:**
  - **[CoSER](https://huggingface.co/datasets/Neph0s/CoSER)** (MIT; [paper](https://arxiv.org/abs/2502.09082), [code](https://github.com/Neph0s/CoSER)) — in-character dialogue from 771 novels, with each character's inner thoughts alongside what they say; the strongest open corpus for teaching a model to stay in character, and it also ships a role-play evaluation.
  - **[PygmalionAI/PIPPA](https://huggingface.co/datasets/PygmalionAI/PIPPA)** — Partially synthetic, community-contributed conversation and roleplay data. The public release includes logs whose submitters consented to redistribution, and the maintainers made efforts to redact personal information. [Dataset documentation](https://huggingface.co/datasets/PygmalionAI/PIPPA/blob/main/README.md?code=true).
  - **[lemonilia/LimaRP](https://huggingface.co/datasets/lemonilia/LimaRP)** — a small, hand-curated set of human-written roleplay; not updated since 2024.
- **Tool-use datasets** (for keeping a companion's "hands" working through a fine-tune):
  - **[ToolACE](https://huggingface.co/datasets/Team-ACE/ToolACE)** (Apache-2.0; [paper](https://arxiv.org/abs/2409.00920)) — synthetic function-calling dialogues across thousands of APIs.
  - **[When2Call](https://huggingface.co/datasets/nvidia/When2Call)** (NVIDIA, CC-BY-4.0) — teaches when *not* to call a tool: asking a follow-up question for a missing argument, or saying no available tool can do it.
  - **[hermes-function-calling-v1](https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1)** (Nous Research, Apache-2.0) — the function-calling and structured-output data Hermes 2 Pro was trained on.
- **Evaluating roleplay** (for whole companions, see [Evaluating Companions](#evaluating-companions)) — **[MiniMax role-play-bench](https://huggingface.co/datasets/MiniMaxAI/role-play-bench)** (Apache-2.0) provides multi-turn roleplay dialogues for comparing fine-tunes. **[InCharacter](https://arxiv.org/abs/2310.17976)** uses structured interviews to test how faithfully a roleplaying agent portrays a character's personality. CoSER also includes its own roleplay evaluation.
- **[mlabonne/llm-datasets](https://github.com/mlabonne/llm-datasets)** ★4.9k and **[awesome-instruction-datasets](https://github.com/jianzhnie/awesome-instruction-datasets)** ★757 — curated indexes of instruction/fine-tuning datasets more broadly.
- **[Lorebooks as active scenario/character guidance](https://huggingface.co/sphiratrioth666/Lorebooks_as_ACTIVE_scenario_and_character_guidance_tool)** — a widely-referenced practical guide to using SillyTavern-style lorebooks as a cheaper alternative to fine-tuning.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Evaluating Companions

Roleplay benchmarks test whether a model stays in character. These test the harder part: whether it's good company over time, and good *for* the person.

- **[CompanionBench](https://arxiv.org/abs/2608.02046)** — interactive benchmark in two languages for emotional companionship, with scenarios and a simulated user grounded in de-identified real data.
- **[True-Companion](https://arxiv.org/abs/2610.01780)** — tests whether a companion knows when the past matters, using ten real relationships: 27,218 messages over up to 120 days.
- **[LifeSide](https://arxiv.org/abs/2606.04660)** — tests memory, emotion and changing privacy boundaries together across many sessions.
- **[INTIMA](https://huggingface.co/datasets/AI-companionship/INTIMA)** (CC BY 4.0) — 368 prompts drawn from real Reddit posts that show whether a model encourages, resists or stays neutral toward emotional attachment.
- **[Spiral-Bench](https://github.com/sam-paech/spiral-bench)** ★55 `no license` `dormant` — measures sycophancy and reinforcement of delusions over long conversations.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Laws & Regulations

Governments began regulating AI companions directly in 2025, and most of the rules arrive in 2026 and 2027. This section is a reference for keeping up, **not legal advice**. *Last checked December 31, 2026.*

**Does any of this apply to you?** It depends on who can use what you build:

- **Running a companion only for yourself:** these rules are aimed at people who offer a companion to others, not at private use.
- **Hosting one for other people, paid or free:** assume the rules apply wherever your users live.
- **Publishing code or an app that others run themselves:** unsettled. Several laws define an "operator" more broadly than a host. Washington's covers anyone who "[makes available or controls access to](https://lawfilesext.leg.wa.gov/biennium/2025-26/Htm/Bills/Session%20Laws/House/2225-S.SL.htm)" a companion chatbot, while Iowa's covers whoever "[develops and makes](https://www.legis.iowa.gov/docs/publications/iactc/91.2/CH1068.pdf)" one available to the public. None of the sources here say how that treats open-source projects.

Most of the laws ask for the same few things: tell users they're talking to an AI, have a plan for when someone mentions suicide or self-harm, and add extra protection for minors.

### United States

There is no federal companion law yet. Twelve states have one: three are in force, five start on January 1, 2027, and four on July 1, 2027.

| Where | Rule | Key dates | What it does | Who enforces it |
|---|---|---|---|---|
| New York | [General Business Law art. 47](https://www.nysenate.gov/legislation/laws/GBS/A47) | In force since Nov 5, 2025 | AI notice at the start and every three hours; protocol for suicide and self-harm | Attorney General, up to $15,000 a day |
| New York | [Art. 48 (S9051-B)](https://www.nysenate.gov/legislation/laws/GBS/A48) | Jan 1, 2027; may slip by five months | Bars listed "unsafe" features, such as claiming a personal relationship or remembering past chats, unless the user's age has been established | Attorney General, up to $25,000 per violation |
| California | [SB 243](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB243) | In force since Jan 1, 2026; annual reports from Jul 1, 2027 | AI notice, published crisis protocol, protections for known minors | Users can sue, for at least $1,000 per violation |
| California | [SB 1119](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB1119) | Starts Jan 1, 2027; most child-safety duties from Jul 1, 2027 | Determine users' ages or apply child-level protections; parental controls; audits | Public prosecutors, plus limited private lawsuits |
| California | [SB 867](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB867) | Jan 1, 2027 to Jan 1, 2031 | Bans toys that contain a companion chatbot | See the bill |
| Hawaii | [SB 3001](https://www.capitol.hawaii.gov/session/measure_indiv.aspx?billtype=SB&billnumber=3001&year=2026) | In force since Jul 14, 2026; annual reports from 2028 | AI notice, crisis protocol, break reminders for minors | State only |
| Washington | [HB 2225](https://lawfilesext.leg.wa.gov/biennium/2025-26/Htm/Bills/Session%20Laws/House/2225-S.SL.htm) | Jan 1, 2027 | AI notice every three hours (hourly for minors), crisis protocol, limits on manipulative engagement | Consumer Protection Act |
| Oregon | [SB 1546](https://olis.oregonlegislature.gov/liz/2026R1/Downloads/MeasureDocument/SB1546/Enrolled) | Jan 1, 2027 | AI notice, crisis referral, annual public report, break reminders for minors | Users can sue, for at least $1,000 per violation |
| Colorado | [HB 26-1263](https://leg.colorado.gov/bills/hb26-1263) | Most duties from Jan 1, 2027; the Attorney General's detailed rules (4 CCR 904-6) from Jan 14, 2027 | AI notice, crisis protocol, age estimation, protections for minors | Attorney General |
| Connecticut | [Public Act 26-15](https://www.cga.ct.gov/2026/act/pa/pdf/2026PA-00015-R00SB-00005-PA.pdf), §§ 4–6 | Jan 1, 2027 | AI notice every three hours (hourly for minors), published crisis protocol | Attorney General |
| Rhode Island | [S 2195](https://webserver.rilegislature.gov/PublicLaws/law26/law26376.htm) | Jan 1, 2027 | AI notice every three hours; crisis protocol that also covers harm to others | Attorney General, up to $15,000 a day |
| Georgia | [SB 540](https://www.legis.ga.gov/legislation/73235) | Jul 1, 2027 | AI notice, crisis protocol, age checks before sexual content | Attorney General, up to $10,000 per knowing violation |
| Idaho, Iowa, Nebraska | [S 1297](https://legislature.idaho.gov/sessioninfo/2026/legislation/S1297/), [SF 2417](https://www.legis.iowa.gov/docs/publications/iactc/91.2/CH1068.pdf), [LB 525](https://nebraskalegislature.gov/FloorDocs/109/PDF/Slip/LB525.pdf) | Jul 1, 2027 | Similar laws covering any public service that mainly simulates conversation | Attorney General, up to $500,000 per operator |
| Federal | [GUARD Act (S. 3062)](https://www.congress.gov/bill/119th-congress/senate-bill/3062) | **Not law.** Cleared committee on Apr 30, 2026; no full Senate vote found | Would ban AI companions for minors and require age verification | Would allow fines up to $250,000 |

Illinois, Nevada and Utah also restrict AI in mental health care, so be careful about describing a companion as therapy.

### Rest of the world

| Where | Rule | Key dates | What it does | Who it might affect |
|---|---|---|---|---|
| China | [Interim Measures on anthropomorphic AI interaction services](https://www.cac.gov.cn/2026-04/10/c_1777558395078289.htm) (Chinese; [English summary](https://datacompliancechina.com/laws/ai-anthropomorphic-interaction-measures/)) | In force since Jul 15, 2026 | Bans virtual partners and relatives for minors, and designs that foster dependence; requires a reminder after every two hours of use; providers must file a safety assessment at launch and again at scale | Anyone offering ongoing emotional interaction to the public in mainland China |
| EU | [AI Act, Article 50](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) | In force since Aug 2, 2026 | People must be told they're talking to an AI | Chatbot providers of any kind |
| EU | [KIDS Act proposal](https://commission.europa.eu/news-and-media/news/eu-kids-act-helping-children-navigate-safer-online-world-2026-09-17_en) | **Proposed** Sep 17, 2026 | Companions off by default for minors, no lasting memory of chats with them, and no designs that foster dependence | Companions and chatbots that minors can reach |
| EU | [Digital Fairness Act proposal](https://www.paulweiss.com/insights/client-memos/european-commission-proposes-the-digital-fairness-act) | **Proposed** Nov 11, 2026 | Consumer rules on addictive design, reported to include letting adults switch off relationship-simulating features | Consumer services in the EU |
| Italy | [Replika decision](https://www.edpb.europa.eu/news/ai-the-italian-supervisory-authority-fines-company-behind-chatbot-replika) | Decided Apr 10, 2025 | €5 million privacy fine over legal basis, transparency and missing age checks | A precedent for any companion that handles EU users' data |
| UK | [Online Safety Act extension](https://www.gov.uk/government/consultations/ai-chatbots-closing-gaps-and-updating-the-online-safety-acts-illegal-content-duties) | **Consultation open** until Jan 26, 2027 | Would bring companion and roleplay chatbots under the illegal-content duties | User-facing services; the government says it doesn't intend to cover developers who offer no chatbot interface |
| Australia | [eSafety industry codes](https://www.esafety.gov.au/industry/codes) | In force since Mar 9, 2026 | Confirm users are 18 or older before giving access to sexual, violent or self-harm material | Companion services available in Australia |
| South Korea | [AI Basic Act](https://www.trade.gov/market-intelligence/south-korea-ai-basic-act) (US government summary) | In force since Jan 22, 2026, with a grace period on most fines for at least a year | Tell users when a service runs on generative AI | AI services offered in South Korea |
| Brazil | [Digital ECA (Law 15.211/2025)](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm) | In force since Mar 2026 | Child-safety duties for online products | Services children are likely to use, chatbots included |
| Canada | [Bill C-34](https://www.parl.ca/legisinfo/en/bill/45-1/c-34) | **Not law.** In House committee since Oct 29, 2026 | Would add a duty to protect children, covering AI chatbots | Chatbots above a size threshold still to be set |

### Keeping up

- **[Astraea: companion chatbot laws by state](https://astraea.law/insights/ai-companion-chatbot-laws-by-state)** and **[Recording Law's state guide](https://www.recordinglaw.com/us-laws/ai-laws/ai-companion-chatbot-laws/)** — detailed US trackers. Both keep a change log, and the second links to official texts.
- **[CSA SecID registry issue](https://github.com/CloudSecurityAlliance/SecID/issues/208)** — a working inventory of chatbot laws and bills worldwide.
- Spotted a change? [Open an issue](https://github.com/yuri-os/awesome-agentic-ai-waifus/issues/new/choose) with a link to the official source.

*How this was checked: the Washington, Georgia, Colorado, Iowa, Connecticut, New York (art. 47), China, UK and Canada entries were checked against official texts or government pages, at least in part. The rest rely on trackers, law-firm summaries or regulators' announcements.*

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Papers, Guides & Reading

- **[Anthropic — "Building Effective Agents"](https://www.anthropic.com/research/building-effective-agents)** and **["Introducing MCP"](https://www.anthropic.com/news/model-context-protocol)** — the most-cited practical framing for agent architecture generally.
- **MemGPT** — Packer et al., [arXiv:2310.08560](https://arxiv.org/abs/2310.08560) — foundational memory-management paper (became Letta).
- **[How AI and Human Behaviors Shape Psychosocial Effects of Extended Chatbot Use](https://arxiv.org/abs/2503.17473)** — Longitudinal randomized study of how voice and conversation style relate to loneliness, emotional dependence, problematic use, and social interaction.
- **[From Reliance to Overreliance](https://arxiv.org/abs/2611.25734)** — separates heavy reliance on a companion from actual harm, using real Character.AI and Replika conversations from 110 adults. Signs of emotional overreliance were common; observable harm was much rarer.
- **"Lost in the Middle"** — Liu et al., 2023, [arXiv:2307.03172](https://arxiv.org/abs/2307.03172) — why naively stuffing context windows degrades recall; motivates most memory-retrieval design in this space.
- **ReAct** — Yao et al., 2023, [arXiv:2210.03629](https://arxiv.org/abs/2210.03629) — the reasoning+acting pattern nearly all tool-using agents implement in some form.
- **"Eliza: A Web3-friendly AI Agent Operating System"** — [arXiv:2501.06781](https://arxiv.org/abs/2501.06781) — the ElizaOS paper.
- **Foundational ML papers worth knowing if you're going past prompting into fine-tuning:** [Attention Is All You Need](https://arxiv.org/abs/1706.03762), [Chinchilla](https://arxiv.org/abs/2203.15556) (compute-optimal scaling), [LoRA](https://arxiv.org/abs/2106.09685), [QLoRA](https://arxiv.org/abs/2305.14314), [DPO](https://arxiv.org/abs/2305.18290), [KTO](https://arxiv.org/abs/2402.01306), [ORPO](https://arxiv.org/abs/2403.07691), [InstructGPT/RLHF](https://arxiv.org/abs/2203.02155).
- **[PayDevs/awesome-oss-monetization](https://github.com/PayDevs/awesome-oss-monetization)** ★931 — not companion-specific, but relevant if you intend to ship any of this as a product.
- **[The Agentic Waifu Codex](#yurios--my-project)** — see above; its Appendix C reading list and Appendix B tools/stacks table are the direct source for a large share of this document.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Communities & Websites

- **[r/LocalLLaMA](https://reddit.com/r/LocalLLaMA)** — the center of gravity for local-model discussion generally; essential even though not companion-specific.
- **[SillyTavern Discord](https://discord.gg/sillytavern)** and **[r/SillyTavernAI](https://reddit.com/r/SillyTavernAI)** — the largest roleplay-frontend community; most practical "how do I actually get good outputs" knowledge lives here.
- **[r/MyBoyfriendIsAI](https://reddit.com/r/MyBoyfriendIsAI)**, r/AICompanions, r/AIRomance — user-side (not developer-side) communities discussing the companion-relationship experience itself; valuable if you want to understand what people actually want from these products, as distinct from what's technically interesting to build.
- **[r/VirtualYoutubers](https://reddit.com/r/VirtualYoutubers)**, r/AIVtuber — VTuber-culture-side communities, useful for the embodiment/streaming half of this space.
- **[VRoid Hub](https://hub.vroid.com)** / Pixiv VRM communities and the **[VRChat](https://hello.vrchat.com)** community — avatar-asset and 3D-embodiment communities.
- **[Hugging Face forums](https://discuss.huggingface.co)** — model- and dataset-specific discussion.
- Model and card hubs with active communities of their own — [Civitai](#image--video-generation), [Chub.ai](#character-card-explorers--repositories) and the other card sites — are covered in their respective sections above.
- *(Deliberately not linked as chat platforms: Character.AI, Replika, Kindroid, and similar closed products — mentioned only where relevant as points of comparison, since this list's focus is open, self-hostable tooling. JanitorAI is the exception, linked above solely as a card source.)*

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Creators & Showcases

Not open source, but essential context — this is the "why" behind most of the projects above, plus the people documenting how to build them.

- **[Neuro-sama](https://www.youtube.com/@Neurosama)** (created and operated by **Vedal**, [@vedal987](https://www.youtube.com/user/Vedal987)) — the AI VTuber that essentially created this genre: an LLM-driven virtual streamer that plays games (osu!, Minecraft, Pokémon), sings, and banters live with chat, live since December 2022. Fully closed/proprietary, but the reference point nearly every project above (AIRI, kimjammer/Neuro, my-neuro, AIwaifu) explicitly cites as what they're trying to recreate in the open. Essential viewing for what the finished product looks like at the top of the field.
- **[VedalAI Neuro SDK](https://github.com/VedalAI/neuro-sdk)** ★946 `MIT` — game integration API with Unity and Godot examples and a test bot named Randy. The API lets games expose their current state and available actions to a companion.
- **[SugarcaneDefender](https://www.youtube.com/@SugarcaneDefender)** — creator of [z-waif](https://github.com/SugarcaneDefender/z-waif); build/install/tutorial videos for assembling a fully local AI waifu (Oobabooga + RVC + Whisper + VTube Studio). One of the few channels documenting the DIY local-companion build process end to end rather than reviewing closed apps.
- **[AIRI project DevLogs](https://airi.moeru.ai/docs/en/blog/)** — the closest thing to a running build-log for the most important open project in this space.
- *For current build-along videos, search YouTube for "AI VTuber tutorial," "Open-LLM-VTuber setup," or "local AI waifu Live2D" — this corner of YouTube turns over quickly, so a live search usually beats a static link list.*

<sub>[↑ back to top](#table-of-contents)</sub>

---

## Adjacent Reading (not strictly open source)

Proprietary products/platforms mentioned only because they've published something genuinely educational or field-defining. (Replika, the most-studied case of long-term AI relationships, has published no developer material worth linking.)

- **[Character.AI — "Optimizing AI Inference at Character.AI"](https://blog.character.ai/optimizing-ai-inference-at-character-ai-2/)** (2024) — how the largest closed companion platform serves very long chat histories cheaply (multi-query attention, cross-layer KV-cache sharing, int8 training). Directly relevant if you're running a companion whose conversations never end.
- **NovelAI** — proprietary, but its anime-style Stable Diffusion checkpoints are the historical ancestor of most SD1.5-era open anime models, and it open-sourced the **[aspect-ratio bucketing](https://github.com/NovelAI/novelai-aspect-ratio-bucketing)** training technique now used across the fine-tuning ecosystem.

<sub>[↑ back to top](#table-of-contents)</sub>

---

## AI-Waifu-Adjacent Media: Anime, TV, Film & Books

The cultural DNA this whole field is downstream of, for when you want to think about the *idea* of an AI companion rather than the implementation.

**Anime & Manga**
- *Chobits* (CLAMP) — the foundational "persocom" text for this entire genre; still the most direct fictional analogue to a physically-embodied personal AI companion.
- *My Wife Has No Emotion* (Jiro Sugiura) — A man buys a housekeeping robot and comes to see her as his partner. The manga and its 2024 anime adaptation explore what affection looks like in a relationship that begins with a practical purpose. [Anime](https://www.crunchyroll.com/series/G79H23ZWX/my-wife-has-no-emotion).
- *Time of Eve* (Yasuhiro Yoshiura) — android companions and the ethics of treating them as people; probably the single best short work to watch before designing a companion's personality.
- *Ghost in the Shell* (Masamune Shirow / Mamoru Oshii) — foundational for thinking about mind/memory/identity as software, directly upstream of how this list's "memory" section frames things.
- *Plastic Memories* — mortality and memory in android companions; emotionally brutal, relevant to anyone building "the companion remembers you" features.
- *Vivy: Fluorite Eye's Song* — an AI singer drawn into a century-long mission to stop a war between AIs and humans; close in theme to the "agentic" framing of this list.
- *Beatless* (Satoshi Hase) — humanoid "hIE" androids and a boy who chooses to trust one; centrally about whether an AI companion's apparent heart matters if you can't verify it.
- *ATRI -My Dear Moments-* — a robot girl salvaged from the sea and the boy she decides to serve; a gentle, direct take on the companion-who-learns-to-be-human story.
- *Sword Art Online: Alicization* arc — AI/digital-consciousness companion tropes, more pulp than the above but influential on the community's imagination.

**Film & TV**
- *Her* (2013) — the reference point everyone in this space eventually gets compared to; a genuinely good design document disguised as a movie.
- *I'm Your Man* (2021, dir. Maria Schrader) — A researcher spends three weeks living with a humanoid robot designed to be her ideal partner. The film explores how a companion optimized around someone's preferences can still misunderstand what they want. [Film](https://www.palacefilms.com.au/im-your-man).
- *Ex Machina* (2014) — the counterpoint to *Her*; agency, deception, and what it means for a companion to have its own goals.
- *Klara and the Sun* (2026, dir. Taika Waititi; based on the Kazuo Ishiguro novel below) — an android companion story about devotion and the limits of care.
- *Westworld* (HBO) — long-run exploration of embodied AI, memory-editing, and autonomy at a much larger scale.
- *Black Mirror* — several standalone episodes ("Be Right Back," "San Junipero," "Rachel, Jack and Ashley Too") are directly about AI/digital companionship and consequence.

**Books**
- *Klara and the Sun* — Kazuo Ishiguro. A solar-powered android companion narrates her own purchase and purpose; the best-written recent treatment of devotion-as-design in an artificial mind.
- *Do Androids Dream of Electric Sheep?* — Philip K. Dick. The foundational text for "how do you tell a person from a companion," underlying nearly everything downstream including *Blade Runner*.
- *Machines Like Me* — Ian McEwan. A domestic android-companion story explicitly about the ethics of building something that can suffer.
- *I Have No Mouth, and I Must Scream* — Harlan Ellison (1967 short story). Not about companions, but the essential "what if the mind you built resents you" text.

---

*Corrections, additions, and disagreements welcome. If you maintain a project listed here and think its placement or description is wrong, [open an issue](https://github.com/yuri-os/awesome-agentic-ai-waifus/issues/new/choose) — see [CONTRIBUTING.md](CONTRIBUTING.md).*

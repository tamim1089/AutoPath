# AutoPath

**52 Weeks — AI/ML Systems + Offensive & Defensive Cyber**

Built by [Abdulrahman Tamim](https://www.linkedin.com/in/abdulrahman-tamim/) — [GitHub](https://github.com/tamim1089)

A provider-based knowledge operating system: it collects from every source you use (Telegram, GitHub, arXiv, RSS, web pages, papers, Reddit, Hacker News, YouTube, Stack Overflow, local files, OWASP docs, and more), normalizes everything into one canonical schema, and feeds it into an LLM-powered writer that produces educational notes that teach understanding — not just transfer information.

The output is a living curriculum at `site/` (Docusaurus) that grows deeper over time as more sources are ingested. The writer is guided by `skills/teaching-pedagogy.md` — a 674-line pedagogical playbook adapted from the same principles used by 3Blue1Brown, Bret Victor, Richard Feynman, and the best technical teachers in the world.

---

## Table of Contents

- [Why AutoPath exists](#why-autopath-exists)
- [Architecture](#architecture)
- [Project structure](#project-structure)
- [Curriculum](#curriculum)
- [Quick start](#quick-start)
- [Configuration](#configuration)
- [How the writer works](#how-the-writer-works)
- [The pedagogical skill in depth](#the-pedagogical-skill-in-depth)
- [Writer prompts — what they actually tell the LLM](#writer-prompts--what-they-actually-tell-the-llm)
- [Example: what a generated note looks like](#example-what-a-generated-note-looks-like)
- [Ollama / local model setup](#ollama--local-model-setup)
- [Developing a provider](#developing-a-provider)
- [Writing tests for a provider](#writing-tests-for-a-provider)
- [Testing](#testing)
- [Deployment to Netlify](#deployment-to-netlify)
- [Roadmap](#roadmap)
- [Cost estimates for full curriculum](#cost-estimates-for-full-curriculum)
- [FAQ](#faq)
- [Contributing](#contributing)
- [Acknowledgments](#acknowledgments)
- [License](#license)

---

## Why AutoPath exists

Most self-study paths fail for the same reasons, regardless of the field:

| Problem | What it looks like in practice | How AutoPath solves it |
|---|---|---|
| **Information firehose** | You read 20 articles, bookmark 50 tabs, star 15 repos, save 30 Telegram messages. Nothing coheres. You feel busy but don't understand. | One canonical schema (`KnowledgeObject`). Everything becomes a structured, comparable unit. The writer synthesizes multiple sources into one coherent note. |
| **Islands of knowledge** | Your Telegram bookmarks, GitHub stars, arXiv papers, and browser tabs all live in separate universes. You can't search across them. You forget what you saved. | Every provider normalizes into the same format. The graph layer connects related concepts. The curriculum gives everything a home. |
| **Passive consumption** | You read, you scroll, you nod along. Nothing makes you stop and think. Two days later you remember nothing. | Every note ends with 3-5 exercises that require doing, not just reading. The discovery arc forces the reader to predict, fail, and understand. |
| **No pedagogical layer** | A blog post assumes you already know what it teaches. A paper is written for experts. A README shows the API, not the concepts. The learner fills the gaps alone. | The writer follows a 674-line teaching playbook. It starts from what you know, builds intuition first, formalizes last. It applies the same teaching techniques used by 3Blue1Brown, Feynman, and Bret Victor. |
| **No coherence** | You bounce between topics based on vibes. You learn bits of everything and mastery of nothing. | 60 topics across 12 phases, 55 weeks. Each topic builds on the previous. The curriculum is designed so that Phase 1 is non-negotiable before Phase 2, and so on. |
| **Raw sources don't teach** | The PyTorch docs are reference material, not a lesson. The CVE description tells you what broke, not why. The arXiv paper assumes you already read 30 prior papers. | The writer is told: "You are not summarizing. You are reconstructing the discovery of an idea inside the learner's mind." Every note starts from zero, builds up, and leaves the reader able to *do* something new. |

---

## Architecture

```
┌──────────────────────────────────────────────────────────────────────┐
│                        PROVIDERS                                       │
│  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────────┐         │
│  │Tele‑ │ │Git‑  │ │arXiv │ │RSS   │ │Web   │ │Reddit    │         │
│  │gram  │ │Hub   │ │      │ │      │ │(Jina)│ │          │         │
│  └──┬───┘ └──┬───┘ └──┬───┘ └──┬───┘ └──┬───┘ └────┬─────┘         │
│  ┌──┴───┐ ┌──┴───┐ ┌──┴───┐ ┌──┴───┐ ┌──┴───┐ ┌────┴─────┐         │
│  │HN    │ │ You‑ │ │Stack │ │SCi‑  │ │OWASP │ │Local     │         │
│  │      │ │Tube  │ │OFlow │ │tation│ │      │ │files     │         │
│  └──┬───┘ └──┬───┘ └──┬───┘ └──┬───┘ └──┬───┘ └────┬─────┘         │
│     │        │        │        │        │        │               │
│     └────────┴────────┴────────┴────────┴────────┴─              │
│                              │                                      │
│                        discover(), fetch(), normalize()              │
│                              │                                      │
│                              ▼                                      │
│                  ┌──────────────────────┐                           │
│                  │   KnowledgeObject[]   │  ← canonical schema      │
│                  │   (core/schemas.py)   │    (16 fields, typed)    │
│                  └──────────┬───────────┘                           │
│                             │                                       │
│                             ▼                                       │
│                  ┌──────────────────────┐                           │
│                  │      GraphStore       │  ← abstract interface    │
│                  │   (core/graph/)       │                            │
│                  │                       │                            │
│                  │  NetworkX (now)       │  <100K nodes: fine       │
│                  │  Neo4j      (later)   │  >100K nodes: switch     │
│                  │  Memgraph   (later)   │                            │
│                  │  Dgraph     (later)   │                            │
│                  └──────────┬───────────┘                           │
│                             │                                       │
│                             ▼                                       │
│                  ┌──────────────────────┐                           │
│                  │       Writer          │  ← LLM-powered           │
│                  │   (pipeline/writer.py) │                            │
│                  │                       │                            │
│                  │  Skills loaded as     │                            │
│                  │  system prompts:      │                            │
│                  │                       │                            │
│                  │  ┌────────────────┐   │                            │
│                  │  │ teaching-      │   │  674 lines               │
│                  │  │ pedagogy.md    │   │  §0-§14 of the           │
│                  │  │                │   │  pedagogical playbook    │
│                  │  ├────────────────┤   │                            │
│                  │  │ writing-       │   │  writer's operating      │
│                  │  │ protocol.md    │   │  manual + quality gates  │
│                  │  └────────────────┘   │                            │
│                  │                       │                            │
│                  │  Also injected into   │                            │
│                  │  user prompt:         │                            │
│                  │  • 9-stage cognitive  │                            │
│                  │    arc (explicit)     │                            │
│                  │  • 10 named           │                            │
│                  │    techniques (must   │                            │
│                  │    use ≥4)            │                            │
│                  │  • 12 sentence-level  │                            │
│                  │    style rules        │                            │
│                  │  • subject-specific   │                            │
│                  │    patterns (detected │                            │
│                  │    by keyword match)  │                            │
│                  │  • 7 anti-patterns    │                            │
│                  │  • 16-point           │                            │
│                  │    readiness check    │                            │
│                  └──────────┬───────────┘                           │
│                             │                                       │
│                             ▼                                       │
│                  ┌──────────────────────┐                           │
│                  │     site/docs/        │  ← Docusaurus 3.10       │
│                  │                       │                            │
│                  │  12 phase directories │  Auto-generated sidebar  │
│                  │  60 topic files       │  Dark mode by default    │
│                  │  Auto-index           │  Netlify-deployable       │
│                  └──────────────────────┘                           │
└──────────────────────────────────────────────────────────────────────┘
```

### Data flow, step by step

1. A **provider** (e.g., `TelegramProvider`) calls `discover()` to find new items, then `fetch()` to retrieve each one, then `normalize()` to convert it into a `KnowledgeObject`.
2. The `KnowledgeObject` is stored in the **graph** (`GraphStore` interface — NetworkX currently, swappable to Neo4j/Dgraph/Memgraph later). Entities are extracted and relationships are mined.
3. The **curriculum** (`curriculum.json`) defines 60 topics. Each topic groups related `KnowledgeObject`s.
4. The **writer** (`pipeline/writer.py`) takes a topic + its `KnowledgeObject`s and calls an LLM with:
   - `skills/teaching-pedagogy.md` as system context
   - `skills/writing-protocol.md` as additional system context
   - A detailed user prompt with the topic info, subtopics, and explicit pedagogical instructions
5. The LLM returns a markdown educational note, which is saved to `site/docs/<phase>/<topic>.md`.
6. **Docusaurus** picks up the new file automatically — the sidebar is auto-generated from the filesystem.

### Key design decisions

| Decision | What it means in practice | Why it matters |
|---|---|---|
| **Provider-based** | Every external source is a class with `discover()`, `fetch()`, `normalize()`. Adding a new source = writing one class. | No coupling between ingestion and consumption. A new source doesn't touch any other code. You can add a Bluesky provider in a weekend. |
| **Canonical schema** | Everything becomes a `KnowledgeObject` with 16 typed fields. The pipeline never knows or cares where data came from. | The deduplication, ranking, graph, and writer all speak one language. Adding a new provider doesn't change a single line outside that provider. |
| **Graph-first** | `GraphStore` abstract interface. NetworkX now, Neo4j/Dgraph/Memgraph when the graph grows. | Concepts aren't isolated — they relate to each other. "Buffer overflow" connects to "C memory model" connects to "shellcode." The graph IS the understanding. |
| **Skills-driven writer** | The writer loads `teaching-pedagogy.md` + `writing-protocol.md` as system prompts. The skills are plain markdown files in `skills/`. | The pedagogical framework is version-controlled, editable in any editor, and model-agnostic. Want to change how notes are written? Edit one markdown file. No code changes. |
| **LLM-agnostic** | OpenAI, Anthropic, or dry-run mode. Dry run writes the full prompt to `pipeline/queue/` for review. | No vendor lock-in. You can preview exactly what the LLM will see before spending money. You can swap between Claude, GPT, Gemini, or a local Ollama model with one config change. |
| **Curriculum-driven** | 60 topics in `curriculum.json`. Each has difficulty, prerequisites, subtopics, resources, and status. | The writer knows what to teach, in what order, and at what level. The curriculum is the source of truth — not a list of bookmarks. |

---

## Project structure

```
AutoPath/
│
├── core/                          # Core abstractions — the backbone
│   ├── __init__.py
│   ├── py.typed                   # PEP 561 marker
│   ├── schemas.py                 # KnowledgeObject (16 fields), Entity, Relationship,
│   │                              #   CodeBlock, Image, Reference, etc.
│   ├── provider.py                # BaseProvider ABC — 3 abstract methods
│   ├── registry.py                # ProviderRegistry — register, get, list
│   ├── config.py                  # Pydantic-settings (reads .env)
│   ├── errors.py                  # Typed exceptions (ProviderError, ConfigError, etc.)
│   ├── graph/
│   │   ├── interface.py           # GraphStore ABC — add_node, add_edge, query, etc.
│   │   └── networkx_store.py      # NetworkX implementation (in-memory, serializable)
│   └── observability/
│       ├── logger.py              # Structlog config (structured JSON logs)
│       └── metrics.py             # Prometheus counters + histograms (port 9090)
│
├── providers/                     # 16 providers — each in its own directory
│   ├── __init__.py                # Registry bootstrapping
│   ├── telegram/                  # MTProto via Telethon
│   │   ├── provider.py            # discover (dialog list), fetch (message history),
│   │   │                          #   watch (new messages polling), normalize
│   │   ├── storage.py             # JSONL + SQLite dual storage
│   │   ├── media_handler.py       # Download photos, docs, voice messages
│   │   └── utils.py               # URL extraction (entities + regex), formatting
│   ├── github/                    # REST API v3
│   │   └── provider.py            # fetch (repo metadata, README, releases),
│   │                              #   normalize (repo → KnowledgeObject)
│   ├── web/                       # Jina Reader API
│   │   └── provider.py            # Convert any URL to markdown via Jina
│   ├── arxiv/                     # arXiv API (free, no key)
│   │   └── provider.py
│   ├── rss/                       # feedparser
│   │   └── provider.py
│   ├── reddit/                    # PRAW
│   │   └── provider.py
│   ├── hacker_news/               # Firebase API (free)
│   │   └── provider.py
│   ├── youtube/                   # YouTube Data API v3
│   │   └── provider.py
│   ├── stack_overflow/            # Stack Exchange API
│   │   └── provider.py
│   ├── papers_with_code/          # Papers with Code API
│   │   └── provider.py
│   ├── semantic_scholar/          # Semantic Scholar API
│   │   └── provider.py
│   ├── openalex/                  # OpenAlex API
│   │   └── provider.py
│   ├── alphaxiv/                  # Alphaxiv summaries
│   │   └── provider.py
│   ├── owasp/                     # OWASP documentation
│   │   └── provider.py
│   ├── local_books/               # Local ebook/markdown directory scanning
│   │   └── provider.py
│   ├── local_folders/             # Local directory watching
│   │   └── provider.py
│   └── docs/                      # Documentation scraping (generic)
│       └── provider.py
│
├── skills/                        # Writer agent skills (plain markdown)
│   ├── __init__.py
│   ├── teaching-pedagogy.md       # 674 lines — the pedagogical playbook
│   └── writing-protocol.md        # Writer's operating manual
│
├── pipeline/                      # Pipeline modules
│   ├── __init__.py
│   ├── writer.py                  # Educational note generator (310 lines)
│   │                              #   - loads curriculum.json + skills
│   │                              #   - formats detailed prompts
│   │                              #   - calls LLM (OpenAI/Anthropic/dry-run)
│   │                              #   - saves to site/docs/
│   └── queue/                     # Dry-run prompt output directory
│
├── site/                          # Docusaurus 3.10 documentation site
│   ├── docs/                      # Generated educational notes (one per topic)
│   │   ├── index.md               # Curriculum home page
│   │   ├── phase-week-0-the-onramp/        # 6 topic files
│   │   ├── phase-substrate-the-machine-compressed-but-real/  # 9 topic files
│   │   ├── phase-gpu-compute-ml-foundations/                 # 4 topic files
│   │   ├── phase-transformer-deep-mechanistic-interpretability/ # 5 topic files
│   │   ├── phase-production-ai-systems/     # 5 topic files
│   │   ├── phase-ai-engineering-layer/      # 4 topic files
│   │   ├── phase-offensive-security-i-foundations/   # 4 topic files
│   │   ├── phase-offensive-security-ii-advanced/     # 4 topic files
│   │   ├── phase-ai-security-the-intersection/       # 4 topic files
│   │   ├── phase-defensive-security-ml-for-security/ # 4 topic files
│   │   ├── phase-production-integration/    # 4 topic files
│   │   └── phase-capstone-ship-something-serious/    # 7 topic files
│   ├── src/                       # React source (theme, pages, components)
│   ├── static/                    # Images, favicon, logo
│   ├── docusaurus.config.ts       # Site config: dark mode, navbar, footer, sidebar
│   ├── sidebars.ts                # Auto-generated sidebar from filesystem
│   ├── netlify.toml               # Netlify deploy config
│   └── package.json
│
├── curriculum.json                # 60 topics across 12 phases, 55 weeks
│                                  #   Extracted from cyberandai.html
│                                  #   Each topic: title, subs, diff, resources, status
├── scripts/
│   └── setup_telegram.py          # One-time MTProto authentication
│
├── tests/                         # 41 tests (unit + integration)
│   ├── test_core/                 # schemas, provider, registry, config
│   ├── test_providers/            # telegram (urls, normalize, storage), github
│   └── test_pipeline/             # (placeholder for writer tests)
│
├── autonomous-learning-pipeline.md   # Original architecture doc
├── cyberandai.html                # Raw curriculum source (52-week path)
├── extract_curriculum.py          # Parser: cyberandai.html → curriculum.json
├── pyproject.toml                 # Python project config (hatchling build)
├── .env.example                   # Credentials template with all 20+ variables
├── .gitignore                     # Python + Node + secrets
├── uv.lock                        # Locked Python dependencies
├── LICENSE                        # MIT
└── README.md                      # This file
```

---

## Curriculum

The curriculum is defined in `curriculum.json` (3084 lines). It was extracted from `cyberandai.html` via `extract_curriculum.py`. It spans **60 topics across 12 phases** — 55 weeks of material.

### Phase-by-phase breakdown

| Phase | Topics | Difficulty | Focus | Prerequisites |
|---|---|---|---|---|
| **0 — The Onramp** | 6 | ★☆☆☆☆ | Linux, Git, Python, math prep, CS concepts | None (skip if you have programming experience) |
| **1 — Substrate: The Machine** | 9 | ★★☆☆☆ | C, assembly, memory, concurrency, networking, storage, databases | Phase 0 or equivalent |
| **2 — GPU Compute + ML Foundations** | 4 | ★★★☆☆ | GPU architecture, neural nets from scratch, math for ML (autograd) | Phase 1 (non-negotiable) |
| **3 — Transformer Deep + Mech Interp** | 5 | ★★★★☆ | Attention, transformers from scratch, RoPE, MoE, pretraining, fine-tuning, sparse autoencoders | Phase 2 |
| **4 — Production AI Systems** | 5 | ★★★★☆ | Inference serving, KV cache, quantization, speculative decoding, distributed training, multimodal | Phase 3 |
| **5 — AI Engineering Layer** | 4 | ★★★☆☆ | Embeddings deep, RAG done seriously, agents as state machines, evals | Phase 4 |
| **6 — Offensive Security I: Foundations** | 4 | ★★★★☆ | Web exploitation (OWASP top 10), binary exploitation (stack/heap), RE, fuzzing | Phase 1 |
| **7 — Offensive Security II: Advanced** | 4 | ★★★★★ | Kernel exploitation, network/protocol attacks, malware analysis/dev, red team operations | Phase 6 |
| **8 — AI Security: The Intersection** | 4 | ★★★★☆ | Prompt injection, jailbreaks, adversarial ML (extraction/poisoning/evasion), AI red team, AI infra security (TEEs, model signing) | Phases 4 + 6 |
| **9 — Defensive Security + ML for Security** | 4 | ★★★★☆ | Detection engineering, threat hunting, DFIR, ML for malware/anomaly detection, LLM-assisted SOC | Phase 8 |
| **10 — Production Integration** | 4 | ★★★★☆ | Distributed systems (Raft, consensus), GPU clouds/containers, performance engineering, production debugging | Phases 4 + 6 |
| **11 — Capstone** | 7 | ★★★★★ | Design doc, build spine, harden, ship, document, after-path guide | All previous phases |

### How topics map to files

Each topic in `curriculum.json` with `status: "todo"` corresponds to an educational note file in `site/docs/`. The placeholder files exist already — they contain the raw subtopics from the curriculum. Running the writer replaces them with real pedagogical content.

Example: `curriculum.json` topic `"Computer Literacy + Unix Shell"` maps to:
- `site/docs/phase-week-0-the-onramp/computer-literacy-unix-shell.md` (placeholder → gets replaced by writer)
- `site/docs/phase-week-0-the-onramp/computer-literacy-unix-shell.manifest.json` (generated by writer)

---

## Quick start

### Prerequisites

| Tool | Version | Why you need it | Install |
|---|---|---|---|
| Python | ≥ 3.12 | The entire pipeline | `python3 --version` |
| Node.js | ≥ 20 | Docusaurus site | `node --version` |
| `uv` | latest | Python package management | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| LLM API key | varies | Writing notes (or use dry-run) | See [Configuration](#configuration) |

### Step-by-step setup

```bash
# 1. Clone
git clone https://github.com/tamim1089/AutoPath
cd AutoPath

# 2. Create Python environment with all dependencies
uv sync

# 3. Install dev tools (ruff for lint, mypy for types, pytest for tests)
uv pip install ruff mypy pytest pytest-asyncio pytest-vcr

# 4. Copy environment template and fill in your credentials
cp .env.example .env
nano .env   # At minimum: set ANTHROPIC_API_KEY or OPENAI_API_KEY

# 5. Verify everything works
uv run pytest -q    # Should show 41 passed
uv run ruff check .  # Should show "All checks passed"
uv run mypy core/ providers/ pipeline/  # Should show "Success"
```

### Generate your first educational note

```bash
# Option A: Dry run (no API key needed)
#   Writes the full prompt to pipeline/queue/ so you can inspect it
uv run python -m pipeline.writer --topic "computer-literacy" --dry-run
cat pipeline/queue/prompt_*.md  # See exactly what the LLM will receive

# Option B: Real run (requires ANTHROPIC_API_KEY or OPENAI_API_KEY)
uv run python -m pipeline.writer --topic "computer-literacy"

# Generate all topics in a phase
uv run python -m pipeline.writer --phase 0

# Generate the entire curriculum (60 topics, will cost ~$5-15)
uv run python -m pipeline.writer
```

### Preview the Docusaurus site

```bash
cd site
npm install
npm run build
npm run serve
# Open http://localhost:3000
# You'll see the curriculum index → click into any phase → read the note
```

---

## Configuration

Copy `.env.example` to `.env` and fill in the variables you need. Only the LLM key is required for the writer to work. Everything else is provider-specific.

### Environment variables

| Variable | Required for | Where to get it | Notes |
|---|---|---|---|
| `JINA_API_KEY` | Web provider (Jina Reader) | [jina.ai/reader](https://jina.ai/reader) | Free tier: 1K requests/month. Converts any URL to clean markdown. |
| `APP_API_ID` | Telegram provider | [my.telegram.org](https://my.telegram.org) → API Development Tools | Required for MTProto access. Both ID and hash needed. |
| `APP_API_HASH` | Telegram provider | Same as above | Keep secret — this is your app's credential. |
| `TELEGRAM_PHONE` | Telegram provider (auth) | Your own phone number | Used by `setup_telegram.py` for first-time auth. Format: `+1234567890`. |
| `GITHUB_TOKEN` | GitHub provider | [GitHub Settings → Tokens](https://github.com/settings/tokens) | Scopes: `repo` (public repos only) + `contents`. No write access needed. |
| `ANTHROPIC_API_KEY` | Writer / enrichment | [Anthropic Console](https://console.anthropic.com) | For Claude models. Start with Haiku 3.5 ($0.25/M tokens) for cheap notes. |
| `OPENAI_API_KEY` | Writer / enrichment (alt) | [OpenAI API keys](https://platform.openai.com/api-keys) | For GPT models. Alternative to Anthropic. |
| `REDDIT_CLIENT_ID` | Reddit provider | [Reddit apps](https://www.reddit.com/prefs/apps) | Create a "script" type app. |
| `REDDIT_CLIENT_SECRET` | Reddit provider | Same as above | The secret key from the app page. |
| `SEMANTIC_SCHOLAR_API_KEY` | Semantic Scholar provider | [Semantic Scholar API](https://www.semanticscholar.org/product/api) | Adds citation counts and influence signals to papers. |
| `YOUTUBE_API_KEY` | YouTube provider | Google Cloud Console → YouTube Data API v3 | For fetching transcripts and metadata. |
| `STACK_APP_KEY` | Stack Overflow provider | [Stack Apps](https://stackapps.com/apps/oauth/register) | For Stack Exchange API access. |
| `DEEPL_API_KEY` | Translation fallback | [DeepL API](https://www.deepl.com/pro-api) | Optional — translates non-English content before processing. |
| `DEFAULT_LLM_MODEL` | Writer / enrichment | — | Model name string. Default: `claude-sonnet-4-20250514`. Change to `gpt-4o` or a local model name. |
| `LOG_LEVEL` | All | — | `DEBUG`, `INFO`, `WARNING`, `ERROR`. Default: `INFO`. |
| `METRICS_PORT` | Prometheus metrics | — | Port for the Prometheus HTTP server. Default: `9090`. |
| `CACHE_DIR` | All providers | — | Directory for caching. Default: `cache`. |

### Model configuration

The writer uses whichever LLM key is present. If both are set, it prefers OpenAI (based on the check order in `writer.py`). Set `DEFAULT_LLM_MODEL` to choose the specific model:

```
# In .env
DEFAULT_LLM_MODEL=claude-sonnet-4-20250514   # Best quality
DEFAULT_LLM_MODEL=claude-haiku-3-5-20241022  # Best value
DEFAULT_LLM_MODEL=gpt-4o                     # Best latency
DEFAULT_LLM_MODEL=gpt-4o-mini                # Cheapest API option
```

For local models, see [Ollama / local model setup](#ollama--local-model-setup).

---

## How the writer works

The educational note writer (`pipeline/writer.py`, 310 lines) is the heart of AutoPath. Understanding it is understanding how to get good notes out of the system.

### What it receives

The writer is called with a topic identifier. It then:

1. **Loads `curriculum.json`** — finds the topic, its phase, its subtopics, difficulty, prerequisites, and resource URLs.
2. **Loads `skills/teaching-pedagogy.md`** (674 lines) — the full pedagogical playbook, loaded as the system prompt.
3. **Loads `skills/writing-protocol.md`** — the writer's operating manual, loaded as additional system context.
4. **Constructs a user prompt** with:
   - The topic's raw data
   - An explicit 9-stage cognitive arc (see below)
   - 10 named pedagogical techniques with instructions to use ≥4
   - Subject-specific guidance detected by keyword matching on the topic content
   - 12 sentence-level style rules (no em-dashes, no filler words, no hedged authority)
   - The Juice Rule (depth before breadth — teach the essential 20%)
   - An anti-patterns table (7 rows, each with symptom and correction)
   - A 16-point readiness checklist the output must pass
5. **Calls the LLM** — OpenAI, Anthropic, or dry-run (writes to `pipeline/queue/`).
6. **Saves the result** to `site/docs/<phase-slug>/<topic-slug>.md`.

### The 9-stage cognitive arc (injected into every prompt)

This is the internal schema that every note must follow. The prompt tells the model exactly what to do at each stage:

```
Stage 1:  Cold open        Hook with a question, paradox, or real artifact.
                            NEVER start with a definition or learning objective.

Stage 2:  Human stakes     Why this matters. What the reader will be able to do.
                            Connect to a real task they will face.

Stage 3:  Naive attempt    Show the obvious wrong approach. Let the reader feel
           → failure        why it fails. Use "but wait" technique.

Stage 4:  Core mechanism   Minimum viable concept first. The smallest version
                            that still teaches. Then generalize.

Stage 5:  Worked example   One specific instance with real numbers, real code
                            that runs, or a real trace. Two-views technique.

Stage 6:  Formalization    Equation or code arrives only after the reader wants it.
                            Every symbol anchored to plain language.

Stage 7:  Edge cases       Where the mental model breaks. Common mistakes.
                            Show bugs, bypasses, failure modes.

Stage 8:  Loop closure     Return to the opening question. Answer it explicitly.
                            The reader should feel "of course — now I see."

Stage 9:  Exercises        3-5 practical tasks with self-check answers.
                            Not multiple choice. Require doing, not recalling.
```

### The 10 named techniques (the model must use ≥4)

Each is described with a concrete example in the prompt:

1. **But wait (§10.1):** Set up an expectation, defeat it, use the defeat as motivation.
2. **Before/after (§10.2):** Show world without concept, then with. The difference IS what the concept teaches.
3. **Two-views (§10.3):** Present in two complementary frames (algebraic/geometric, attacker/defender, code/output).
4. **Progressive zoom (§10.4):** Start big picture, zoom into one part, zoom deeper, then back out.
5. **Metaphor-then-mechanism (§10.5):** Introduce via metaphor, drop it, explain the actual computation.
6. **Historical detour (§10.6):** Use history ONLY when it answers "why does this exist?"
7. **Predict then reveal (§10.7):** Ask the reader to predict before showing the answer.
8. **This looks like that (§10.8):** Name the resemblance to a concept the reader already knows.
9. **Honest dead end (§10.9):** Mention wrong approaches first, explain why they fail, then give the right one.
10. **Deferred payoff (§10.10):** Plant a question early, answer it later when the answer is dramatic.

### Subject-specific guidance (auto-detected by keyword match)

The prompt scans the topic title and subtopics for keywords and injects the relevant pedagogical pattern:

- **Cybersecurity keywords detected** → injected pattern: Start from trust, adversaries, asymmetry, deception, real incidents. For every defense, narrate the attack first. Every concept ties to a real CVE or breach.
- **ML/AI keywords detected** → injected pattern: Start from prediction, data first, simplest model first. Show failure modes as teaching. Be honest about uncertainty. Distinguish observation from explanation.
- **Mathematics keywords detected** → injected pattern: Start from motion, geometry, physical intuition. Two-views: algebraic AND geometric. Build from concrete numbers first. Generalize last.
- **Systems/keywords detected** → injected pattern: Start from what physically happens. Build from primitives. Trace execution step by step. Show registers, memory, stack.
- **Programming keywords detected** → injected pattern: Start from human limitations, repetition. Show manual version first. Every example is paste-and-run. Show bugs as teaching.

### Style rules enforced in every prompt

These are non-negotiable. The model gets a list of 12 sentence-level rules and must pass a 16-point checklist before outputting:

- **NO em-dashes (—) in prose.** Use commas, periods, parentheses, or colons.
- **NO filler intensifiers:** genuinely, remarkably, striking, truly, fascinating, honestly, interestingly.
- **NO significance inflation:** "the entire trick," "the whole game," "testament to," "pivotal moment."
- **NO promotional adjectives:** seamless, powerful, intuitive, robust, elegant.
- **NO negative parallelism:** "It is not just X, it is Y." Pick one half.
- **NO rule-of-three synonyms:** "fast, efficient, performant" → pick one.
- **NO hedged authority:** "researchers say," "experts believe," "many would argue."
- **NO participle tails:** "...underscoring its importance," "...highlighting the trend."
- **NO "In a real sense," "In essence," "Ultimately," "Notably," "Importantly," "It is worth noting that."**
- **NO generic conclusions:** "the future looks bright," "exciting times."
- **NO formulaic framing:** "Despite challenges, X continues to thrive."
- **NO orphaned definitions.** Every term introduced must be used again later in the note.

### Output format

The prompt specifies the exact output schema:

```yaml
---
id: computer-literacy-unix-shell
title: Computer Literacy + Unix Shell
description: Learn to navigate, control, and automate a Unix system from the terminal
phase: 0
phase_name: Week 0 — The Onramp
difficulty: 1
prerequisites:
  - None (this is the starting point)
sources:
  - https://missing.csail.mit.edu/
  - https://linuxcommand.org/
---
```

Then the note body follows the section table:

| Section | Required | Content |
|---|---|---|
| Cold open | YES | Hook, question, or real artifact |
| Why this matters | YES | What reader will be able to do |
| Naive approach | YES | Show the wrong way, let it fail |
| The mechanism | YES | Core idea, minimum viable version |
| Worked example | YES | Concrete numbers, real code |
| Deeper dive | IF NEEDED | Generalization, variations |
| Edge cases | YES | Where it breaks, common mistakes |
| Wrap-up | YES | Loop closure — answer the opening |
| Exercises | YES | 3-5 with self-check answers |
| References | YES | Every source URL actually used |

---

## The pedagogical skill in depth

`skills/teaching-pedagogy.md` (674 lines) is adapted from a 1085-line teaching methodology originally developed for Slidev presentations. It was generalized for written notes and extended with:

- **§0.5 — The Juice Rule:** Teach the essential 20% that gives 80% of understanding. Every paragraph must earn its place.
- **§8 — Compositional rules for notes:** One concept per section, minimum viable concept, density rules, section-earns-its-place.
- **§11 — Key differences between slides and notes:** How to translate visual hierarchy, click-by-click reveals, and rhythm into markdown.
- **§12 — The pre-flight checklist:** 30+ checks across narrative, cognitive, content, compositional, depth, and prose quality dimensions.

### What the skill synthesizes

| Source | What it contributes |
|---|---|
| **3Blue1Brown** (Grant Sanderson) | The cinematic discovery arc. Semantic color. Visual intuition before formalization. The "ohhh" pause. |
| **Bret Victor** | Inventing on Principle. Up and Down the Ladder of Abstraction. Interactive understanding. |
| **Edward Tufte** | Data-ink ratio. Small multiples. Chartjunk elimination. Visual density. |
| **Richard Feynman** | "If you can't explain it simply, you don't understand it well enough." Ground every abstraction in physical intuition. |
| **Donald Knuth** | Literate programming. Code as explanation, not just implementation. |
| **John Sweller** | Cognitive Load Theory: intrinsic, extraneous, germane load. Working memory is 4±1 chunks. |
| **Richard Mayer** | CTML: multimedia learning principles (modality, redundancy, signaling, spatial contiguity). |
| **Lakoff & Johnson** | *Metaphors We Live By*: abstract thought is built on physical metaphors. Use the body to teach the mind. |
| **Lawrence Barsalou** | Grounded cognition: concepts are understood through simulated sensorimotor experience. |

### The 12-step discovery arc

```
 1. Wonder           — open with a question, mystery, or fact
 2. Human stakes     — why anyone should care
 3. Concrete example — one specific instance, not abstract
 4. Naive attempt    — try the obvious thing
 5. Failure          — show why naive thinking breaks
 6. Tension          — "so how could it possibly work?"
 7. Visual intuition — diagram, picture, mental model
 8. Mechanism reveal — the actual idea, gradually
 9. Formalization    — equations/code as compression of intuition
10. Generalization   — same idea in other domains
11. Edge cases       — where the mental model breaks
12. Loop closure     — return to the opening mystery
```

### The 7 dimensions of teaching

| Dimension | What it covers | In the skill |
|---|---|---|
| **Cognitive** | Working memory, CLT, one-leap rule, semantic anchoring, earned formalism, inner monologue, expertise reversal | §3 |
| **Visual** | Independent argument, color semantics, hierarchy, negative space, annotation, scale/zoom, diagrams in markdown | §4 |
| **Physical / embodied** | Physical metaphors, tactile language, kinesthetic intuition, scale anchoring, construction-as-understanding | §5 |
| **Temporal** | The "ohhh" pause, tension/release, speed control, handoff, section density | §6 |
| **Emotional** | Curiosity → tension → surprise → satisfaction, enthusiasm, anthropomorphism, honest uncertainty | §7 |
| **Compositional** | One job per section, minimum viable concept, the Juice Rule, density rules, section-earns-its-place | §8 + §0.5 |
| **Subject-specific** | Math, programming, cybersecurity, ML/AI, systems — each with start-from, avoid, and techniques | §9 |

### The 16 failure modes

| Failure mode | Symptom | Correction |
|---|---|---|
| Corporate creep (§11.1) | "By the end of this lesson, learners will be able to..." | Cold open with a question or mystery. |
| Textbook regression (§11.2) | "We will now consider..." Passive voice. | Read aloud. Use first/second person. |
| Premature formalism (§11.3) | Equation before intuition. | Move it later. Add intuitive content first. |
| Orphaned definition (§11.4) | Term defined once, never used again. | Either use the term or remove it. |
| Metaphor that breaks (§11.5) | Metaphor misleads on edge cases. | Acknowledge it explicitly when it breaks. |
| Disconnected example (§11.7) | Contrived case with no real stakes. | Tie to real CVEs, datasets, bugs, papers. |
| "More content = more taught" fallacy (§11.8) | Note length = depth. | Cut 30%. Test if understanding survives. |
| Wrong reading level (§11.9) | Some parts 1+1, others graduate-level. | Pick one profile. State prerequisites. Stay consistent. |
| Unmotivated proof (§11.10) | Steps make sense, idea doesn't. | Give the *idea* in one paragraph first. |
| "Obvious" trap (§11.11) | "Obviously..." "Clearly..." | Either drop the word or actually explain. |
| Dead recap (§11.13) | Summary repeats bullet points. | Use loop closure — return to opening question. |
| AI-prose tells (§11.12) | Em-dashes, filler intensifiers, generic claims. | Short declarative sentences. Specific claims. |
| Encyclopedia mode (§0.5) | Covering every sub-topic superficially. | Teach the essential 20% that gives 80%. |

---

## Writer prompts — what they actually tell the LLM

The prompt sent to the LLM is massive (~10K-20K tokens depending on topic). Here is what it contains:

### System prompt (permanent context)

- The full `teaching-pedagogy.md` (674 lines)
- The full `writing-protocol.md`

### User prompt (constructed per topic)

1. **Topic metadata:** title, phase, difficulty, time allocation, prerequisites
2. **Raw curriculum items:** the exact subtopics from `curriculum.json`, numbered (these are the "source material" to teach from)
3. **Reference materials:** resource URLs from the curriculum
4. **Internal pedagogical schema:** the 9-stage cognitive arc, each stage with 2-4 sentences of instruction
5. **External output schema:** frontmatter spec (exact YAML fields) + body section table (10 rows, each with required/optional + content description)
6. **10 named techniques:** each with name, § reference, and 1-sentence description — instruction to use ≥4
7. **Subject-specific guidance:** auto-detected and injected based on topic keywords
8. **12 sentence-level style rules:** absolute prohibitions
9. **The Juice Rule:** "Identify the 1-2 core ideas that unlock understanding of the rest. Teach those deeply. Do NOT mechanically enumerate every sub-topic."
10. **Anti-patterns table:** 7 rows with symptom + correction
11. **16-point readiness checklist:** the model must pass this before returning the output

---

## Example: what a generated note looks like

(Cannot show a real generated note without an API key, but this is the structure:

```markdown
---
id: buffer-overflow-fundamentals
title: Buffer Overflow — The Fundamental Exploit Primitive
description: Understand stack buffer overflows from first principles — how they work, why they exist, and how to exploit and defend against them
phase: 6
phase_name: Offensive Security I: Foundations
difficulty: 4
prerequisites:
  - C programming (pointers, memory layout)
  - x86/x64 assembly basics
  - Linux process memory model
sources:
  - https://github.com/RPISEC/MBE
  - https://github.com/shellphish/how2heap
---

## You wrote a program. It has a bug. That bug just gave someone your shell.

Here is a C program that copies user input into a 64-byte buffer...

[... the note then walks through: naive assumption → the crash → why it crashes →
  the mechanism (stack layout, return address overwrite) → a minimal exploit →
  edge cases (canaries, ASLR, NX) → defenses → loop closure: "now you
  understand how that bug gave someone your shell" → 4 exercises with answers → references]
```

Real notes are 1500-3000 words with code blocks, diagrams (ASCII/Mermaid), exercises, and references.)

---

## Ollama / local model setup

If you don't want to pay for API calls, you can run a local model via Ollama. You need a model that follows instructions well — 70B+ parameters recommended.

### Setup

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull a capable model (70B+ recommended — 8B models produce shallow notes)
ollama pull llama3:70b        # Meta Llama 3 70B — good, needs ~40GB VRAM
ollama pull qwen2.5:72b       # Qwen 2.5 72B — good, needs ~40GB VRAM
ollama pull qwen2.5:7b        # Qwen 2.5 7B — okay, needs ~8GB VRAM (lower quality)
ollama pull llama3.1:8b       # Llama 3.1 8B — poor results, not recommended
```

### Run the writer with a local model

```bash
# Set the OpenAI-compatible endpoint in .env
# Ollama exposes an OpenAI-compatible API at http://localhost:11434/v1

# Add to .env:
# OPENAI_API_KEY=ollama (any non-empty string — Ollama doesn't check it)
# DEFAULT_LLM_MODEL=llama3:70b

# Run the writer
uv run python -m pipeline.writer --topic "computer-literacy"
```

### Local model quality guide

| Model | Size | VRAM | Note quality | Speed |
|---|---|---|---|---|
| Llama 3 70B | 70B | ~40GB | Good (comparable to GPT-4o-mini) | ~5-10 tok/s |
| Qwen 2.5 72B | 72B | ~40GB | Good | ~5-10 tok/s |
| DeepSeek V2 67B | 67B | ~35GB | Good | ~5-10 tok/s |
| Mistral 7B | 7B | ~8GB | Poor — ignores most instructions | ~30-50 tok/s |
| Llama 3.1 8B | 8B | ~8GB | Poor — shallow, generic | ~30-50 tok/s |
| Phi-3 Medium | 14B | ~16GB | Fair — follows basic instructions | ~20-30 tok/s |

**The 8B problem:** Small models consistently fail to follow the 16-point checklist, produce shallow explanations without real examples, use the prohibited AI-prose patterns, and cannot apply the pedagogical techniques correctly because they lack the instruction-following capacity for a ~15K-token system prompt with 20+ constraints. You get encyclopedia entries, not teaching. Do not use an 8B model unless you are okay with significantly worse notes.

---

## Developing a provider

Providers turn external sources into `KnowledgeObject`s. Each provider is an independent module in `providers/<name>/`.

### The BaseProvider interface

```python
from core.provider import BaseProvider
from core.schemas import KnowledgeObject


class MyProvider(BaseProvider):
    @property
    def name(self) -> str:
        """Unique identifier for this provider (kebab-case)."""
        return "my-provider"

    async def discover(self, config: dict) -> list[str]:
        """Return identifiers of available items.
        
        Called on every pipeline run. Returns URLs, IDs, file paths, etc.
        The orchestrator then calls fetch() for each new identifier.
        """
        return ["item-1", "item-2"]

    async def fetch(self, identifier: str) -> KnowledgeObject:
        """Fetch a single item and normalize it into a KnowledgeObject.
        
        This is where the actual API call or file read happens.
        Must return a fully populated KnowledgeObject.
        """
        # ... API call, parsing, normalization ...
        return KnowledgeObject(
            id=f"my-provider/{identifier}",
            provider=self.name,
            source_url=f"https://example.com/{identifier}",
            title="Example Item",
            content_markdown="# Content here",
            summary="Brief summary",
            topics=["relevant-topic"],
            difficulty="intermediate",
        )

    async def watch(self, config: dict) -> list[str]:
        """Optional: return newly discovered items since last check.
        
        If not implemented, the orchestrator calls discover() every time.
        Implement this for sources that support incremental polling.
        """
        return []
```

### What `KnowledgeObject` contains

```python
class KnowledgeObject(BaseModel):
    id: str                                    # Unique ID: "telegram/12345"
    provider: str                              # Provider name
    source_url: str                            # Original URL
    title: str                                 # Human-readable title
    content_markdown: str                      # Main content as markdown
    summary: str = ""                          # 1-2 sentence summary

    entities: list[Entity] = []                # Extracted entities
    concepts: list[str] = []                   # Key concepts covered
    algorithms: list[str] = []                 # Algorithms mentioned
    frameworks: list[str] = []                 # Frameworks/tools mentioned
    tools: list[str] = []                      # Tools mentioned

    code_blocks: list[CodeBlock] = []          # Extracted code examples
    images: list[Image] = []                   # Images/screenshots
    diagrams: list[str] = []                   # ASCII/Mermaid diagrams

    references: list[Reference] = []           # Source references
    relationships: list[Relationship] = []     # Entity relationships

    difficulty: str = "intermediate"           # beginner/intermediate/advanced
    topics: list[str] = []                     # Curriculum topics this relates to
    prerequisites: list[str] = []              # Prerequisite topics

    language: str = "en"                       # Content language
    original_language: str = "en"              # Before translation
    translated: bool = False                   # Whether translation was applied
    raw_metadata: dict[str, Any] = {}          # Provider-specific data
```

### Registering a provider

In `providers/__init__.py`:

```python
from providers.my_provider import MyProvider

registry.register(MyProvider())
```

### Provider conventions

- **`discover()` should be cheap** — it's called frequently. Return identifiers, not full data.
- **`fetch()` should handle errors gracefully** — network timeouts, rate limits, 404s, malformed responses. Log and return a `ProviderError` instead of crashing.
- **`normalize()` is called as part of fetch** — there's no separate normalize step in the interface, but you can factor one out internally.
- **Cache aggressively** — use `settings.cache_path / self.name` for file-based caching. Don't re-fetch unchanged content.

---

## Writing tests for a provider

Tests live in `tests/test_providers/`. Use `pytest-asyncio` for async tests and `pytest-vcr` for recording HTTP interactions.

### Test structure

```python
import pytest
from core.schemas import KnowledgeObject
from providers.my_provider import MyProvider


@pytest.fixture
def provider():
    return MyProvider()


@pytest.mark.asyncio
async def test_discover(provider):
    ids = await provider.discover({})
    assert len(ids) > 0
    assert all(isinstance(i, str) for i in ids)


@pytest.mark.asyncio
async def test_fetch(provider):
    ko = await provider.fetch("test-item")
    assert isinstance(ko, KnowledgeObject)
    assert ko.provider == "my-provider"
    assert ko.title
    assert ko.content_markdown


@pytest.mark.asyncio
async def test_normalize_invalid_data(provider):
    with pytest.raises(ValueError):
        await provider.fetch("")
```

### Using VCR for HTTP tests

```python
@pytest.mark.vcr()
@pytest.mark.asyncio
async def test_fetch_real_item(provider):
    ko = await provider.fetch("https://example.com/real-item")
    assert ko.title
```

The first run records HTTP responses to `tests/cassettes/`. Subsequent runs replay them — no network calls, fast tests, deterministic results.

---

## Testing

```bash
# Run all tests
uv run pytest

# Run with verbose output
uv run pytest -v

# Run with coverage report
uv run pytest --cov=core --cov=providers --cov=pipeline --cov-report=term-missing

# Run a specific test file
uv run pytest tests/test_core/test_schemas.py -v

# Run lint check
uv run ruff check core/ providers/ pipeline/ scripts/ tests/

# Run type check
uv run mypy core/ providers/ pipeline/

# Run all checks (what CI would do)
uv run ruff check . && uv run mypy core/ providers/ pipeline/ && uv run pytest -q

# Current status (as of July 2026)
# - 41 tests, all passing (< 1 second)
# - Ruff: all checks passed (35 source files)
# - Mypy: success, no issues (39 files)
# - Docusaurus build: clean, zero warnings
```

---

## Deployment to Netlify

### One-time setup

1. Go to [app.netlify.com](https://app.netlify.com)
2. Click "Add new site" → "Import an existing project"
3. Connect your GitHub account and select `tamim1089/AutoPath`
4. Configure:
   - **Base directory:** `site/`
   - **Build command:** `npm run build`
   - **Publish directory:** `build/`
5. Click "Deploy site"

The `netlify.toml` at `site/netlify.toml` is already configured. After setup, every push to `main` triggers an automatic deploy:

```
git add -A
git commit -m "Update educational notes"
git push
# → Netlify builds and deploys automatically
# → https://autopath.netlify.app updates within 2 minutes
```

---

## Roadmap

### Completed

- [x] Phase 0 project scaffolding — `pyproject.toml`, `uv.lock`, `.gitignore`, `.env.example`
- [x] Core modules — `schemas.py`, `provider.py`, `registry.py`, `config.py`, `errors.py`
- [x] Graph layer — `GraphStore` abstract interface + NetworkX implementation
- [x] Observability — structured logging (structlog) + Prometheus metrics
- [x] Curriculum extraction — `cyberandai.html` → `curriculum.json` (60 topics, 12 phases)
- [x] Web provider — Jina Reader integration
- [x] Telegram provider — `discover()`/`fetch()`/`watch()`/`normalize()` + dual storage (JSONL + SQLite) + media handling
- [x] GitHub provider — repo metadata, README, releases
- [x] Teaching pedagogy skill — adapted from Teaching.md (674 lines, §0-§14)
- [x] Writing protocol skill — writer's operating manual
- [x] Educational note writer — OpenAI, Anthropic, and dry-run backends
- [x] Docusaurus site — 12 phases, auto-generated sidebar, dark mode, Netlify-ready
- [x] Tests — 41 passing across core + telegram + github providers
- [x] Lint + type check — ruff clean, mypy clean (35 source files)
- [x] License — MIT
- [x] README — this file

### In progress

- [ ] arXiv provider — paper metadata + abstract fetching
- [ ] RSS provider — feed parsing + content extraction

### Planned

- [ ] Reddit, Hacker News, YouTube, Stack Overflow providers
- [ ] Graph enrichment pipeline — entity extraction, relationship mining, topic clustering
- [ ] Deduplication + ranking — across KnowledgeObjects from different providers
- [ ] Full curriculum note generation — 60 topics via automated pipeline
- [ ] Daily discovery + watch automation — cron job that runs providers and triggers writer
- [ ] Full-text search — across all educational notes + source content
- [ ] Knowledge graph visualization — interactive graph of concepts, entities, and relationships
- [ ] Spaced repetition integration — exercise answers feed into Anki/FSRS
- [ ] Multi-language support — auto-translate sources, generate notes in target language

---

## Cost estimates for full curriculum

### API-based models

| Model | Per note | 60 notes | Quality |
|---|---|---|---|
| Claude Haiku 3.5 | ~$0.03 | ~$1.80 | Good — recommended for first pass |
| GPT-4o-mini | ~$0.01 | ~$0.60 | Okay — best for budget |
| Claude Sonnet 4 | ~$0.12 | ~$7.20 | Excellent — best quality |
| GPT-4o | ~$0.10 | ~$6.00 | Very good |
| Claude Sonnet 4 + Haiku mix | ~$0.05 avg | ~$3.00 | Sweet spot: Sonnet for hard topics, Haiku for easy ones |

### Local models

| Model | Cost | Note quality | Notes |
|---|---|---|---|
| Llama 3 70B (Ollama) | Electricity only (~$0.50) | Good | Needs 40GB VRAM (2x RTX 3090 or 1x A100) |
| Qwen 2.5 72B (Ollama) | Electricity only (~$0.50) | Good | Same hardware requirements |
| Llama 3.1 8B (Ollama) | Electricity only (~$0.05) | Poor | Shallow, ignores instructions, bloat |

### Strategy for optimal results

```bash
# Phase 1: Generate all notes with cheapest acceptable model
uv run python -m pipeline.writer --phase 0  # Easy topics with Haiku

# Phase 2: Regenerate hard topics with best model
uv run python -m pipeline.writer --topic "buffer-overflow"  # Hard topic with Sonnet

# Phase 3: Review and edit manually
# Each note is ~1500-3000 words. Reviewing takes 5-10 minutes per note.
# For 60 notes: 5-10 hours of review.
```

Each note is ~1500-3000 words with 3-5 code examples, exercises, and 5-15 references.

---

## FAQ

### Do I need to run all providers to use the writer?

No. The writer only needs a topic from `curriculum.json`. Providers are optional — they feed source material into the writer. Without providers, the writer generates notes from the curriculum data alone (which includes subtopics and resources). With providers, the writer has real source content to synthesize.

### Can I edit the generated notes?

Yes. They are plain markdown files in `site/docs/`. Edit them directly. The Docusaurus site rebuilds automatically on next `npm run build`.

### Can I regenerate a single note?

```bash
uv run python -m pipeline.writer --topic "computer-literacy"
```

This overwrites the existing file. If you made manual edits you want to keep, move the file first.

### How do I add a new topic to the curriculum?

1. Add it to `curriculum.json` in the appropriate phase
2. Create a placeholder file in `site/docs/<phase>/<topic-slug>.md`
3. Run the writer

### How do I customize the teaching style?

Edit `skills/teaching-pedagogy.md` — it's loaded as the system prompt. Change the tone, the rules, the techniques, anything. The next generated note will reflect your edits.

### What if the LLM produces bad output?

- Check the dry-run prompt in `pipeline/queue/` — is the topic data correct?
- Check the style rules in `teaching-pedagogy.md` — are they clear enough?
- Try a different model (Haiku is cheaper, Sonnet is better)
- Edit the note manually — it's just markdown

### Why not just use ChatGPT directly?

AutoPath is not a chatbot wrapper. It provides:
1. A structured curriculum that ensures breadth and depth
2. A pedagogical framework that ensures every note teaches (not just summarizes)
3. A source ingestion system that feeds real content into the writer
4. A deployment pipeline that publishes the result as a beautiful docs site
5. A feedback loop — you can edit, regenerate, and improve over time

ChatGPT gives you one answer. AutoPath gives you a 52-week course.

---

## Contributing

### What needs help

- **Providers** — arXiv, RSS, Reddit, YouTube, Stack Overflow, Papers with Code, Semantic Scholar, OWASP docs, local files. Each is a straightforward API integration.
- **Tests** — more provider tests, writer unit tests, integration tests
- **Writer quality** — better prompts, better subject-specific patterns, better style enforcement
- **Curriculum** — review topics for correctness, depth, and ordering
- **Site** — improve Docusaurus theme, add search, add interactive diagrams

### How to contribute

1. Fork the repo
2. Create a branch: `git checkout -b feature/your-thing`
3. Make your changes
4. Run checks: `uv run ruff check . && uv run mypy core/ providers/ pipeline/ && uv run pytest -q`
5. Commit: `git commit -m "Add: what you did"`
6. Push: `git push origin feature/your-thing`
7. Open a pull request

### Code standards

- Python ≥ 3.12 with type annotations everywhere
- `ruff` for linting (line length 100, standard ruleset)
- `mypy` with `--strict` for type checking
- `pytest-asyncio` for async tests
- No secrets in code — use `.env` and `Settings` from `core/config.py`
- Each provider is independent — no cross-provider imports

---

## Acknowledgments

**The pedagogical framework** in `skills/teaching-pedagogy.md` is adapted from a 1085-line teaching methodology originally developed by Abdulrahman Tamim for Slidev presentations. It represents hundreds of hours of teaching experience synthesized into a reusable playbook. It was generalized from slides to written notes and extended with the Juice Rule, subject-specific patterns, and a pre-flight checklist.

**The curriculum** at `curriculum.json` is extracted from [`cyberandai.html`](cyberandai.html), a 52-week AI/ML + cybersecurity path designed to take a learner from zero to job-ready across both fields.

**The architecture** draws inspiration from:
- The [LangGraph](https://langchain-ai.github.io/langgraph/) framework for orchestration patterns
- [structlog](https://www.structlog.org/) for structured logging
- The [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) pattern for configuration
- The provider pattern used by [Unstructured](https://unstructured.io/), [LlamaIndex](https://www.llamaindex.ai/), and [LangChain](https://www.langchain.com/)

**The giants whose teaching principles are encoded in the pedagogy skill:**
- Grant Sanderson (3Blue1Brown) — cinematic discovery arc
- Bret Victor — inventing on principle
- Edward Tufte — visual information design
- Richard Feynman — physics-level clarity of explanation
- Donald Knuth — literate programming
- John Sweller — Cognitive Load Theory
- Richard Mayer — Cognitive Theory of Multimedia Learning
- George Lakoff & Mark Johnson — embodied cognition
- Lawrence Barsalou — grounded cognition
- Noam Nisan & Shimon Schocken — Nand2Tetris constructive teaching

---

## License

MIT License

Copyright (c) 2026 [Abdulrahman Tamim](https://www.linkedin.com/in/abdulrahman-tamim/)

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

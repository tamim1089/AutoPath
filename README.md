# AutoPath

**52 Weeks — AI/ML Systems + Offensive & Defensive Cyber**

A provider-based knowledge operating system that turns heterogeneous sources (Telegram, GitHub, arXiv, RSS, docs, web pages, papers) into a structured, searchable, depth-first curriculum — with a pedagogical writer that produces educational notes that teach understanding, not just transfer information.

Built by [Abdulrahman Tamim](https://github.com/tamim1089). Follows the curriculum at [`cyberandai.html`](cyberandai.html).

---

## Why AutoPath exists

Most self-study paths fail for the same reasons:

- **Information firehose.** You read 20 articles, bookmark 50 tabs, and none of it coheres into understanding.
- **Islands of knowledge.** Your Telegram bookmarks, GitHub stars, arXiv papers, and browser tabs all live in separate universes.
- **Passive consumption.** Reading without doing, without being prompted to think, without exercises.
- **No pedagogical layer.** Raw sources are written for peers, not learners. They assume what you already know.

AutoPath solves this by:

1. **Collecting** from every source you use (Telegram, GitHub, arXiv, RSS, web, papers) via pluggable *providers*
2. **Normalizing** everything into a canonical `KnowledgeObject` schema
3. **Ranking and deduplicating** across sources
4. **Writing** educational notes that follow a proven pedagogical framework — the same playbook used by 3Blue1Brown, Bret Victor, and the best technical teachers

The output is a living curriculum at `site/` (Docusaurus) that grows deeper over time as more sources are ingested.

---

## Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                        PROVIDERS                             │
│  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐    │
│  │Tele‑ │ │Git‑  │ │arXiv │ │RSS   │ │Web   │ │More… │    │
│  │gram  │ │Hub   │ │      │ │      │ │(Jina)│ │      │    │
│  └──┬───┘ └──┬───┘ └──┬───┘ └──┬───┘ └──┬───┘ └──┬───┘    │
│     │        │        │        │        │        │         │
│     └────────┴────────┴────────┴────────┴────────┴─        │
│                         │                                   │
│                   discover(), fetch(), normalize()           │
│                         │                                   │
│                         ▼                                   │
│                  ┌──────────────┐                           │
│                  │ KnowledgeOb- │  ← canonical schema       │
│                  │ ject[]       │    (core/schemas.py)      │
│                  └──────┬───────┘                           │
├─────────────────────────┼────────────────────────────────────┤
│                         ▼                                   │
│               ┌──────────────────┐                          │
│               │    GraphStore    │  ← abstract interface    │
│               │  (NetworkX now,  │    (core/graph/)         │
│               │   Neo4j later)   │                          │
│               └──────────────────┘                          │
├─────────────────────────┼────────────────────────────────────┤
│                         ▼                                   │
│               ┌──────────────────┐                          │
│               │      Writer      │  ← LLM-powered           │
│               │  (pipeline/)     │    (pipeline/writer.py)  │
│               │                  │                          │
│               │  Skills loaded:  │                          │
│               │  • teaching-     │                          │
│               │    pedagogy.md   │                          │
│               │  • writing-      │                          │
│               │    protocol.md   │                          │
│               └────────┬─────────┘                          │
│                         │                                   │
│                         ▼                                   │
│               ┌──────────────────┐                          │
│               │  site/docs/      │  ← Docusaurus            │
│               │  (educational    │    (site/)               │
│               │   notes)         │                          │
│               └──────────────────┘                          │
└──────────────────────────────────────────────────────────────┘
```

### Key design decisions

| Decision | What | Why |
|---|---|---|
| **Provider-based** | Every external source implements `BaseProvider` with `discover()`, `fetch()`, `normalize()` | Adding a new source = writing one class. No coupling between ingestion and consumption. |
| **Canonical schema** | Everything becomes a `KnowledgeObject` | The rest of the pipeline never knows or cares where data came from. |
| **Graph-first** | `GraphStore` abstract interface → NetworkX (swap to Neo4j/Dgraph later) | Relationships between concepts are as important as the concepts themselves. |
| **Skills-driven writer** | The writer loads `teaching-pedagogy.md` + `writing-protocol.md` as system prompts | The pedagogical framework is version-controlled, editable, and model-agnostic. |
| **LLM-agnostic** | OpenAI, Anthropic, or dry-run mode | No vendor lock-in. Dry-run mode writes prompts to `pipeline/queue/` for review. |

---

## Project structure

```
AutoPath/
├── core/                      # Core abstractions
│   ├── schemas.py             # KnowledgeObject, Entity, Relationship, etc.
│   ├── provider.py            # BaseProvider ABC
│   ├── registry.py            # ProviderRegistry
│   ├── config.py              # Pydantic-settings config (.env)
│   ├── errors.py              # Typed exceptions
│   ├── graph/
│   │   ├── interface.py       # GraphStore ABC
│   │   └── networkx_store.py  # NetworkX implementation
│   └── observability/
│       ├── logger.py          # Structlog config
│       └── metrics.py         # Prometheus counters/histograms
│
├── providers/                 # All source providers
│   ├── telegram/              # Telegram (MTProto via Telethon)
│   ├── github/                # GitHub repos, README, releases
│   ├── web/                   # Web pages (Jina Reader)
│   ├── arxiv/                 # arXiv papers
│   ├── rss/                   # RSS/Atom feeds
│   ├── reddit/                # Reddit posts & comments
│   ├── hacker_news/           # Hacker News
│   ├── youtube/               # YouTube transcripts
│   ├── stack_overflow/        # Stack Overflow Q&A
│   ├── papers_with_code/      # Papers with Code benchmarks
│   ├── semantic_scholar/      # Semantic Scholar citations
│   ├── openalex/              # OpenAlex research graph
│   ├── alphaxiv/              # Alphaxiv summaries
│   ├── owasp/                 # OWASP documentation
│   ├── local_books/           # Local ebook/markdown files
│   ├── local_folders/         # Local directory watching
│   └── docs/                  # Documentation scraping
│
├── skills/                    # Writer agent skills
│   ├── teaching-pedagogy.md   # The pedagogical playbook (674 lines)
│   └── writing-protocol.md    # The writer's operating manual
│
├── pipeline/                  # Pipeline modules
│   ├── writer.py              # Educational note generator
│   └── queue/                 # Dry-run prompt output
│
├── site/                      # Docusaurus documentation site
│   ├── docs/                  # Generated educational notes
│   │   ├── index.md           # Curriculum index
│   │   ├── phase-week-0-the-onramp/
│   │   ├── phase-substrate-the-machine-compressed-but-real/
│   │   ├── phase-gpu-compute-ml-foundations/
│   │   ├── phase-transformer-deep-mechanistic-interpretability/
│   │   ├── phase-production-ai-systems/
│   │   ├── phase-ai-engineering-layer/
│   │   ├── phase-offensive-security-i-foundations/
│   │   ├── phase-offensive-security-ii-advanced/
│   │   ├── phase-ai-security-the-intersection/
│   │   ├── phase-defensive-security-ml-for-security/
│   │   ├── phase-production-integration/
│   │   ├── phase-capstone-ship-something-serious/
│   │   ├── docusaurus.config.ts
│   │   └── netlify.toml
│   └── ...                    # Docusaurus config, theme, pages
│
├── curriculum.json            # 60 topics across 12 phases, 55 weeks
├── scripts/
│   └── setup_telegram.py      # One-time MTProto auth
├── tests/                     # 41 tests (unit + integration)
├── pyproject.toml             # Python project config
├── .env.example               # Credentials template
└── README.md                  # You are here
```

---

## Curriculum

The curriculum is defined in `curriculum.json` (extracted from `cyberandai.html`). It spans 60 topics across 12 phases:

| Phase | Topics | Focus |
|---|---|---|
| 0 — The Onramp | 6 | Linux, Git, Python, math prep |
| 1 — Substrate | 9 | C, assembly, memory, concurrency, networking, storage |
| 2 — GPU + ML Foundations | 4 | GPU arch, neural nets from scratch, math for ML |
| 3 — Transformer Deep + Mechanistic Interpretability | 4 | Attention, transformers, interpretability |
| 4 — Production AI Systems | 4 | Inference serving, quantization, caching, eval |
| 5 — AI Engineering Layer | 3 | Embeddings, RAG, agents |
| 6 — Offensive Security I | 4 | Web exploitation, binary exploitation, RE, fuzzing |
| 7 — Offensive Security II | 4 | Kernel exploitation, network attacks, malware, red team |
| 8 — AI Security | 4 | Prompt injection, adversarial ML, red team, infra sec |
| 9 — Defensive Security + ML for Security | 4 | Detection, threat hunting, ML for sec, LLM SOC |
| 10 — Production Integration | 4 | Distributed systems, GPU clouds, perf, debugging |
| 11 — Capstone | 4 | Ship one real public project |

Each topic maps to a section in `site/docs/`. The writer generates educational notes for each topic.

---

## Quick start

### Prerequisites

- Python ≥ 3.12
- Node.js ≥ 20 (for the Docusaurus site)
- `uv` (Python package manager) — `curl -LsSf https://astral.sh/uv/install.sh | sh`
- At least one LLM API key (Anthropic or OpenAI) — or use dry-run mode to preview

### Setup

```bash
# Clone
git clone https://github.com/tamim1089/AutoPath
cd AutoPath

# Python environment
uv sync

# Install dev tools
uv pip install ruff mypy pytest

# Copy and fill in credentials
cp .env.example .env
# Edit .env with your API keys (see Configuration below)
```

### Generate your first educational note

```bash
# Dry run — writes prompt to pipeline/queue/ for review
uv run python -m pipeline.writer --topic "computer-literacy" --dry-run

# For real — requires ANTHROPIC_API_KEY or OPENAI_API_KEY in .env
uv run python -m pipeline.writer --topic "computer-literacy"

# Generate all topics in a phase
uv run python -m pipeline.writer --phase 0

# Generate every topic (will take a while and cost ~$10-50 in API calls)
uv run python -m pipeline.writer
```

### Preview the site locally

```bash
cd site
npm install
npm run build
npm run serve
# Open http://localhost:3000
```

---

## Configuration

Copy `.env.example` to `.env` and fill in:

| Variable | Required for | How to get |
|---|---|---|
| `JINA_API_KEY` | Web provider | [jina.ai/reader](https://jina.ai/reader) — free tier works |
| `APP_API_ID`, `APP_API_HASH` | Telegram provider | [my.telegram.org](https://my.telegram.org) → API Development Tools |
| `TELEGRAM_PHONE` | Telegram auth | Your phone number with country code |
| `GITHUB_TOKEN` | GitHub provider | [GitHub tokens](https://github.com/settings/tokens) — `repo` (public) + `contents` |
| `ANTHROPIC_API_KEY` | Writer / enrichment | [Anthropic Console](https://console.anthropic.com) |
| `OPENAI_API_KEY` | Writer / enrichment (alternative) | [OpenAI API keys](https://platform.openai.com/api-keys) |
| `REDDIT_CLIENT_ID/SECRET` | Reddit provider | [Reddit apps](https://www.reddit.com/prefs/apps) |
| `SEMANTIC_SCHOLAR_API_KEY` | Semantic Scholar | [Semantic Scholar API](https://www.semanticscholar.org/product/api) |

The writer uses whichever LLM key is available. Set `DEFAULT_LLM_MODEL` in `.env` to choose the model.

---

## How the writer works

The educational note writer (`pipeline/writer.py`) is the heart of AutoPath. Here is how it works:

### Input
1. A **topic** from `curriculum.json` (title, subtopics, difficulty, prerequisites, resources)
2. Zero or more **KnowledgeObjects** from providers (articles, repos, messages, papers)
3. Two **skill files** loaded as system context:
   - [`teaching-pedagogy.md`](skills/teaching-pedagogy.md) — 674-line pedagogical playbook adapted from a proven teaching methodology
   - [`writing-protocol.md`](skills/writing-protocol.md) — the writer's operating manual

### Process
The writer constructs a detailed prompt that tells the LLM exactly how to teach:

1. **Cold open** — hook with a question, paradox, or real artifact (never a definition)
2. **Human stakes** — why this matters, what the reader will be able to do
3. **Naive attempt → failure** — show the wrong way, let the reader feel why it fails
4. **Core mechanism** — minimum viable concept, then generalize
5. **Worked example** — real code, real numbers, real output
6. **Edge cases** — where the mental model breaks
7. **Loop closure** — return to the opening question, answer it
8. **Exercises** — 3-5 practical tasks with self-check answers

The prompt enforces:
- **The Juice Rule:** Teach the essential 20% that gives 80% of understanding. Do not be encyclopedic.
- **Named pedagogical techniques:** At least 4 of 10 techniques must be used (but wait, before/after, two-views, progressive zoom, metaphor-then-mechanism, historical detour, predict-then-reveal, this-looks-like-that, honest dead end, deferred payoff)
- **Subject-specific patterns:** Cyber topics start from adversaries and incidents. ML topics start from prediction and data. Math topics start from geometry and motion. Programming topics start from repetition and automation.
- **Zero AI-prose tells:** No em-dashes, no filler intensifiers, no hedged authority, no negative parallelism, no rule-of-three synonyms.
- **Every section earns its place:** Would the reader lose something important if this section were cut?

### Output
A markdown document with YAML frontmatter, saved to `site/docs/<phase-slug>/<topic-slug>.md`. The Docusaurus site picks it up automatically.

### Models tested

| Model | Quality | Cost |
|---|---|---|
| Claude Sonnet 4 | Excellent | ~$0.05-0.10 per note |
| GPT-4o | Very good | ~$0.05-0.10 per note |
| Claude Haiku 3.5 | Good | ~$0.01-0.03 per note |
| GPT-4o-mini | Okay | ~$0.005-0.01 per note |
| Llama 3 70B (Ollama) | Good | Free (local) |
| Qwen 2.5 72B (Ollama) | Good | Free (local) |
| **8B models (any)** | **Poor — not recommended** | Free (local) |

---

## Teaching pedagogy (the skill)

The real value of AutoPath is not the code — it is the pedagogical framework encoded in `skills/teaching-pedagogy.md`. This is the only file that matters for note quality. It synthesizes:

- **3Blue1Brown** (Grant Sanderson) — cinematic discovery arc, semantic color, animation philosophy
- **Bret Victor** — inventing on principle, up and down the ladder of abstraction
- **Edward Tufte** — visual display of quantitative information, data-ink ratio
- **Richard Feynman** — grounding every abstraction in physical intuition
- **John Sweller** — Cognitive Load Theory
- **Richard Mayer** — Cognitive Theory of Multimedia Learning
- **Lakoff & Johnson** — embodied cognition (*Metaphors We Live By*)

The framework covers:
- The 12-step discovery arc (wonder → stakes → example → failure → tension → intuition → mechanism → formalization → generalization → edge cases → loop closure)
- Cognitive load management (working memory, extraneous/germane/intrinsic load, one-leap rule)
- Visual semantics (color as meaning, hierarchy, negative space, annotation)
- Embodied cognition (physical metaphors, tactile language, scale anchoring, constructive teaching)
- Temporal rhythm (tension/release, the "ohhh" pause, speed control)
- Emotional design (curiosity → tension → surprise → satisfaction → awe)
- Subject-specific patterns for math, programming, security, ML, and systems
- 10 named teaching techniques with examples
- 16 failure modes with diagnoses and corrections
- A pre-flight checklist

---

## Developing a provider

Providers turn external sources into `KnowledgeObject`s. Each provider lives in `providers/<name>/` and implements `BaseProvider` from `core/provider.py`:

```python
from core.provider import BaseProvider
from core.schemas import KnowledgeObject

class MyProvider(BaseProvider):
    @property
    def name(self) -> str:
        return "my-provider"

    async def discover(self, config: dict) -> list[str]:
        # Return identifiers of available items (URLs, IDs, paths)
        return ["item-1", "item-2"]

    async def fetch(self, identifier: str) -> KnowledgeObject:
        # Fetch a single item and return it as a KnowledgeObject
        ...

    async def watch(self, config: dict) -> list[str]:
        # Optional: return newly discovered items since last check
        return []
```

Register it in `providers/__init__.py`:

```python
from providers.my_provider import MyProvider

registry.register(MyProvider())
```

---

## Testing

```bash
# Run all tests (41 tests, < 1 second)
uv run pytest

# With coverage
uv run pytest --cov=core --cov=providers --cov=pipeline

# Run lint + type check
uv run ruff check .
uv run mypy core/ providers/ pipeline/
```

---

## Deployment

The site auto-deploys to Netlify on push to `main`:

1. Connect `github.com/tamim1089/AutoPath` to Netlify
2. Base directory: `site/`
3. Build command: `npm run build`
4. Publish directory: `build`

A `netlify.toml` is already configured at `site/netlify.toml`.

---

## Roadmap

- [x] Phase 0 scaffolding — core modules, providers, writer
- [x] Telegram, GitHub, Web providers
- [x] Teaching pedagogy skill (adapted from Teaching.md)
- [x] Writing protocol skill
- [x] Educational note writer (LLM-powered)
- [x] Docusaurus site with 12-phase curriculum
- [ ] arXiv + RSS providers
- [ ] Graph enrichment — entity extraction, relationship mining
- [ ] Deduplication & ranking pipeline
- [ ] Full curriculum note generation (60 topics)
- [ ] Daily discovery + watch automation
- [ ] Search across notes + sources

---

## What it takes to run the full curriculum

Generating all 60 educational notes costs approximately:

| Model | Estimated cost | Time |
|---|---|---|
| Claude Haiku 3.5 | $1-3 | ~30 minutes |
| GPT-4o-mini | $0.50-1 | ~20 minutes |
| Claude Sonnet 4 | $5-15 | ~30 minutes |
| GPT-4o | $5-15 | ~20 minutes |
| Local 70B+ (Ollama) | Free (electricity) | ~2-4 hours |

Each note is ~1500-3000 words with code examples, exercises, and references.

---

## Acknowledgments

The pedagogical framework in `skills/teaching-pedagogy.md` is adapted from a 1085-line teaching methodology originally developed for Slidev presentations. It has been generalized from slides to written notes and extended with the Juice Rule (depth before breadth), subject-specific patterns, and a pre-flight checklist for educational content.

The curriculum at `curriculum.json` is extracted from [`cyberandai.html`](cyberandai.html), a 52-week AI/ML + cybersecurity path.

---

## License

MIT — see [LICENSE](LICENSE) (if one exists, otherwise assume MIT).

# Autonomous Learning & Documentation Pipeline
### Architecture guide for turning "The Path" (52 weeks, AI/ML + Security) into a self-updating, self-writing knowledge base

---

## 0. What you're actually building

Strip away the excitement and this is five well-understood systems wired together in a loop:

1. **A curriculum tracker** — you already have this (the HTML page). It becomes the *task queue*.
2. **An ingestion layer** — pulls raw material (PDFs, web pages, images, Telegram/Reddit/RSS/papers) for whatever topic is "active."
3. **An understanding layer** — vision model describes diagrams/screenshots; text models extract and rank signal from noise.
4. **A writing layer** — takes ingested + understood material and produces a markdown lesson matching your desired depth/style, with real examples and citations to source.
5. **A publishing layer** — turns the growing pile of markdown into a browsable, searchable site.

Wrapped around all of this is an **orchestrator loop**: pick next topic → gather → understand → write → publish → mark done → repeat. That loop is the "give it a task and walk away" part. Everything below is how to build each piece with existing open-source tools instead of from scratch.

---

## 1. High-level architecture

```mermaid
flowchart TD
    A[Curriculum State<br/>topics, status, deps] -->|next topic| B[Orchestrator<br/>LangGraph / agent loop]
    B --> C[Ingestion Agents<br/>web, PDF, Reddit, Telegram, arXiv]
    B --> D[Vision Agent<br/>Qwen2.5-VL / Claude vision]
    B --> E[Ranking Agent<br/>dedupe, score, filter slop]
    C --> F[Writer Agent<br/>long-context LLM + skills-in-md]
    D --> F
    E --> F
    F --> G[Markdown Output<br/>git repo]
    G --> H[Static Site Generator<br/>Docusaurus / MkDocs Material]
    H --> I[Deployed Site]
```

> Note on diagram tooling: this build guide itself uses **Mermaid** since it's a plain markdown document meant to render on GitHub/Docusaurus with zero setup. That's a different decision from what the *automation's own generated notes* should use — see the callout in section 2.6 below.

---

## 2. Layer-by-layer build plan

### 2.1 Curriculum state (the task queue)

Your HTML file already encodes phases → topics → subtopics → difficulty → resources as a JS array (`const phases = [...]`). Don't rebuild this — **extract it to JSON** and treat it as the single source of truth.

- Convert the embedded JS array to `curriculum.json` (one-time script).
- Add fields: `status` (`todo|researching|drafting|done`), `sources[]`, `last_run_at`, `output_path`.
- This file *is* your database. No need for Postgres/etc. at this scale — a JSON file in git gives you free version history and diffing.

### 2.2 Orchestrator (the loop that runs by itself)

This is the piece that makes it "autonomous." Two realistic options:

- **LangGraph** (Python) — best fit. Model each pipeline stage as a graph node (research → vision → write → publish → checkpoint), with conditional edges for retries/quality gates. Natively supports human-in-the-loop pauses if you want to review before publish.
- **Custom loop with an agent framework** — simpler: a Python `while True` that pops the next `todo` topic, calls each stage as a function, and writes results, with Claude (via API, using tool use for browsing/file/git) driving each stage's actual reasoning.

Given you want "give it a task and it deploys by itself," LangGraph (or even a simple cron + Claude Code running headless) is the right level of complexity — not a from-scratch scheduler.

Practical shape:
```python
for topic in load_todo_topics("curriculum.json"):
    sources = research_agent.gather(topic)          # 2.3
    described_images = vision_agent.describe_all(sources.images)  # 2.4
    ranked = ranking_agent.filter_and_score(sources) # 2.5
    draft = writer_agent.compose(topic, ranked, described_images) # 2.6
    save_markdown(draft, topic)
    site_builder.rebuild_and_deploy()                # 2.7
    curriculum.mark_done(topic)
```

### 2.3 Ingestion agents — don't build scrapers from scratch

This is the part where "don't get blocked, don't get ugly text" matters most. Use existing tools instead of raw `requests`+regex:

| Need | Tool | Why |
|---|---|---|
| Fetch & clean web pages (no boilerplate/ads/nav junk) | **Firecrawl** (open-source, self-hostable) or **Jina Reader** (`r.jina.ai/<url>`, free API) | Both return clean markdown from a URL, handle JS-rendered pages, and are built exactly for "LLM-ready" scraping |
| Full browser automation (login walls, infinite scroll, anti-bot) | **Playwright** or **browser-use** (agent-driven Playwright wrapper, lets an LLM literally decide where to click) | Playwright handles real headless Chromium; browser-use adds an LLM-controlled navigation loop on top |
| PDF → clean text/markdown (papers, books) | **Docling** (IBM open-source) or **Marker** | Both handle multi-column academic PDFs, tables, and figures far better than naive `pdftotext` |
| arXiv papers specifically | **arXiv API** + Docling | Direct, structured, no scraping needed |
| Reddit | **PRAW** (official API wrapper) | Free tier is enough for topic + top-comment pulls |
| Telegram channels | **Telethon** or **Pyrogram** (MTProto libraries) | Requires your own Telegram API credentials (api.telegram.org → my.telegram.org); read-only channel scraping is straightforward and ToS-compliant for public channels |
| Hacker blogs / general RSS | **feedparser** + a curated OPML list of security blogs | Cheap, no scraping needed at all for anything with RSS |
| Avoiding bot-blocks | Rotate through Firecrawl/Jina (they already solved this server-side) before reaching for raw Playwright + residential proxies | Buying proxy solutions is a later-stage optimization, not week-1 infrastructure |

**Practical note on "surf websites and get images":** Firecrawl and Jina Reader both return image URLs alongside cleaned text. Download images with a simple `httpx` call once you have the URL list — no need for anything fancier.

### 2.4 Vision layer (diagram/image understanding)

You already named the right approach: **don't host it, call it.**

- **Qwen2-VL / Qwen2.5-VL** via a hosted provider (Together AI, Fireworks, or OpenRouter all serve it) — strong at dense technical diagrams, architecture drawings, terminal screenshots.
- Fallback/comparison: **Claude with vision** (via the API) — genuinely excellent at explaining multi-step diagrams and can directly hand off into the same conversation your writer model uses, cutting an integration step.
- Pattern: image URL/local file → vision model prompted specifically as *"describe this diagram exhaustively: every component, every arrow direction, every label, and what it implies technically"* → structured JSON output (`{description, components[], caption_for_reader}`) → passed to writer agent, which decides whether to actually embed the image (download it) or just reference it.

### 2.5 Ranking / filtering agent (the "no bloat, no AI slop" layer)

This is the part people skip and regret. Concretely:

- **Dedup**: hash + embedding similarity (e.g., `text-embedding-3-small` or an open embedding model) across all gathered sources for a topic; drop near-duplicates before they ever reach the writer.
- **AI-slop filtering**: heuristic + model-judged. Heuristics: generic listicle phrasing, absence of code/output/dates, no author or venue. Model-judged: a cheap/fast LLM pass with an explicit rubric — "does this source contain a concrete, reproducible technical claim, or is it generic filler?" — scoring each source 0–10, keep only >6.
- **Recency/practicality weighting**: prioritize sources with actual command output, PoC code, CVE numbers, or dated write-ups over generic explainer content.
- This agent's output isn't prose — it's a ranked, deduplicated **source manifest** (JSON) handed to the writer.

### 2.6 Writer agent (the actual "notes" engine)

This is where your **skills-in-markdown** idea does the heavy lifting, and it's the correct approach — much better than hardcoding style in a giant prompt.

- Maintain a `/skills/` folder of markdown files: `writing-style.md`, `code-example-standards.md`, `diagram-embedding-rules.md`, `citation-format.md`, `depth-calibration.md` (what "better than an MIT course" concretely means: worked examples, common pitfalls, a "why this matters" paragraph, not just definitions).
- Each writer call: system prompt = concatenated relevant skill files + the ranked source manifest + the vision descriptions + the specific subtopic/objectives from `curriculum.json`.
- Output format: strict markdown template (heading structure, a "Concepts" section, a "Hands-on" section with a real exercise, a "Sources" section with real links — never fabricated ones, since you're literally handing it the manifest).
- Model choice: any frontier long-context model works here (Claude, GPT, Gemini) — this is a place where model *quality* genuinely matters more than cost, since it's the actual deliverable.

**Diagram-tooling instruction for the writer agent (put this directly in a `diagram-standards.md` skill file, not just here):**

> The writer agent must **never output ASCII-art diagrams** (box-and-line drawings made of `+`, `-`, `|` characters) in generated notes. They render inconsistently across markdown renderers, break on any font that isn't monospaced-and-fixed-width, and look dated. Do not use them under any circumstance, for any diagram type.
>
> Also **do not default to Mermaid/PlantUML-style node-and-line diagrams** for the final notes — those are fine for *this build document* (which is describing a software pipeline to a technical reader) but wrong for teaching material about system architecture and attack surfaces, where the goal is a diagram that reads at a glance: real service/vendor logos, device icons, clear visual grouping, and a modern, minimal aesthetic — not abstract boxes and arrows.
>
> Tools that actually produce that look, evaluated for this use case:
> - **Excalidraw** — hand-drawn-but-clean aesthetic, huge community icon libraries, exports to SVG/PNG, scriptable via its JSON scene format so the writer agent can generate scenes programmatically rather than by hand.
> - **D2 (Terrastruct)** — text-to-diagram like Mermaid but with dramatically better default layout and theming, plus an icon library (`icons.terrastruct.com`) that includes real cloud/vendor/tool logos — the best "diagram-as-code with actual visual polish" option, and worth using for anything the orchestrator generates unattended.
> - **Python `diagrams` (mingrammer)** — generates architecture diagrams with real cloud-provider and tool icons (AWS, GCP, Kubernetes, etc.) from a short Python script; strong fit for system-architecture and infra-style notes specifically.
> - **draw.io / diagrams.net** — has dedicated cybersecurity and network stencil packs (firewalls, attackers, network zones) if you need attack-surface/kill-chain style diagrams with recognizable security iconography; scriptable via its XML format if you want the agent generating these unattended too.
> - **Eraser.io** — AI-native diagram + doc generation with a clean modern look, worth evaluating directly since it's built for exactly this "describe it, get a polished diagram" workflow, though its format is proprietary (less portable than the above).
>
> Recommendation: pick **one primary tool** (D2 or Excalidraw are the strongest fits given they're scriptable and have real icon support) rather than mixing several, so the orchestrator can generate diagrams unattended with a consistent visual language across hundreds of notes. Research and pick before you're deep into writing skill files — retrofitting a diagram style across an already-large notes corpus is exactly the kind of rework worth avoiding.

### 2.6.1 Automated diagram generation (code-driven, not hand-styled)

The requirement here is specific: the writer model should never need to fuss over layout, colors, or fonts — it just declares *what exists and what connects to what*, and a rendering step produces something that looks professionally designed every time. That's a solved problem, and the practical answer is **D2 (Terrastruct)**, used as a rendering backend the model calls, not something it needs to think about aesthetically.

**Why D2 specifically fits "practical, not decorative":**
- It's a small text language, not a drawing tool — the model outputs something like `service -> database: writes` and D2's auto-layout engine does 100% of the positioning, spacing, and routing. There's no "the model chose ugly coordinates" failure mode, because the model never chooses coordinates.
- It ships **themes** (flat, modern color palettes) applied as a single flag — the model doesn't pick colors, a theme ID does.
- It has a real **icon system**: shapes can reference an icon by URL, and Terrastruct hosts a library of clean vendor/tool icons (`icons.terrastruct.com`) — AWS, Kubernetes, common dev tools, generic tech icons (server, database, firewall, browser, etc.). The model's job is reduced to picking an icon name/URL per node, exactly like you described.
- Output is SVG/PNG — drops straight into a markdown note as an image, no ugly embedded matplotlib-style rendering with tiny default fonts and thick borders.
- It's a single Go binary (`d2` CLI) — the orchestrator just shells out: `d2 input.d2 output.svg`. No headless browser, no Python plotting stack, no font-rendering inconsistency across environments.

**Concrete pipeline for the writer agent:**
1. Writer agent decides a diagram is needed (e.g., "show the attack chain for this CVE") and outputs a short D2 script — just node names, an `icon:` property per node pointing at an icon URL, and arrows for the connections. This is maybe 10–20 lines even for a moderately complex diagram.
2. Orchestrator runs `d2 --theme=<id> --layout=elk diagram.d2 diagram.svg` (the `elk` layout engine specifically handles denser graphs — like multi-stage attack chains — more cleanly than D2's default layout).
3. SVG gets saved alongside the note and referenced with a normal markdown image tag.
4. If a needed icon doesn't exist in Terrastruct's library, fall back to **Iconify** (`icon-sets.iconify.design`) — tens of thousands of open-license icons covering brands, security concepts, and generic tech, referenceable the same way (image URL) — so the model is never blocked by a missing icon.

**For attack-surface / kill-chain specific diagrams** (attacker → entry point → lateral movement → objective), the same D2-with-icons approach works — just point nodes at security-relevant icons (attacker figure, firewall, server, lock/breach icon) via Iconify rather than needing a dedicated "hacking diagram" tool. This avoids adding a second diagramming system just for security-flavored diagrams — one tool, one visual language, across the whole site.

This is the same tool referenced in the earlier build-order timeline (section 4) — treat "write the D2 rendering wrapper + pick a default theme + confirm icon fallback path" as its own small task in week 4–5, before the writer agent starts generating diagrams at volume.



Don't build a doc site generator. Pick one:

- **Docusaurus** — best default. Handles versioned docs, search (via Algolia DocSearch, free for open projects, or local search plugin), sidebar auto-generation from folder structure, dark mode, MDX for embedding interactive bits later.
- **MkDocs + Material theme** — lighter weight, Python-native, excellent search out of the box, faster to stand up if you want something running today.
- Either one: your orchestrator just needs to drop files into the right folder structure and run a build+deploy command (`docusaurus build` / `mkdocs build`) → push to **Netlify** or **GitHub Pages** (Netlify is easiest for auto-deploy-on-git-push).

### 2.8 Deployment / "runs by itself"

- Git repo as the backbone: curriculum.json, /skills/, /sources-cache/, /docs/ (markdown output), /site/ (built output) all live in one repo.
- Orchestrator runs as: a scheduled job (cron / GitHub Actions on a schedule) **or** a long-running process (if you want it continuously crawling Telegram/Reddit for new techniques even on completed topics, treat that as a separate "watch" loop that files updates as PRs rather than direct commits, so you review before merge).
- Netlify/GitHub Pages auto-deploys on push to main — so "publish" is just `git push`.
- Claude Code (or Claude Agent SDK) is a very reasonable choice for the orchestrator itself, since it already has first-class tool use for bash/files/git/browser — you get the "CLI, files, browser, GitHub" access you described without building an agent harness from scratch.

---

## 2.9 Deep dive: multi-source ingestion architecture (Telegram, arXiv, social feeds, blogs)

This is the piece that actually keeps the site "current" — the difference between a static course and a living one. Below is the concrete design for each source type: what API/tool to use, how auth works, and how the "post → link → fetch full page → extract files/technical detail → translate" chain works end to end.

### 2.9.1 General ingestion pattern (applies to every source below)

Every source, regardless of type, gets normalized into the same intermediate object before it reaches the ranking agent:

```json
{
  "source_type": "telegram | arxiv | rss | mastodon | forum | ...",
  "origin": "channel/handle/feed name",
  "url": "canonical link",
  "posted_at": "ISO timestamp",
  "raw_text": "original language text",
  "language": "detected ISO 639-1 code",
  "translated_text": "English, if raw_text wasn't already English",
  "linked_urls": ["..."],
  "expanded_content": [ { "url": "...", "clean_markdown": "...", "images": ["..."] } ],
  "attached_files": [ { "url": "...", "type": "pdf|zip|py|...", "local_path": "...", "extracted_text": "..." } ],
  "topic_tags": ["..."],
  "novelty_score": null,
  "quality_score": null
}
```

The pipeline per item is always: **fetch post → detect language → translate if needed → expand any links inside it → download and parse any attached files → tag/score.** This normalization is what lets the ranking agent (2.5) treat a Telegram post, an arXiv abstract, and a blog RSS entry identically.

### 2.9.2 Telegram — channel monitoring, link-following, file extraction

Concrete build:

- **Library**: **Telethon** (Python, MTProto) — you register your own `api_id`/`api_hash` at `my.telegram.org` (free, instant, one-time). This gives you a real user-level client, so you can read any *public* channel you join, including its message history and media.
- **Read pattern**: for each channel in a curated watchlist, poll new messages since `last_message_id` on a schedule (e.g., every 30–60 min).
- **Link-following**: every message is entity-scanned for URLs (Telethon exposes message entities directly, so you get exact link spans instead of guessing regex). Each URL gets pushed through Firecrawl/Jina Reader to fetch the actual page as clean markdown.
- **File extraction**: Telethon lets you `download_media()` directly for any attached document (PDF, `.zip`, `.py`, `.txt`, slide decks). Route by MIME type: PDFs → Docling; archives → unzip then re-route each file by extension; code files → store as-is with the message as context.
- **Translation**: many high-signal channels post in Russian, Chinese, Portuguese, etc. Detect language locally (`langdetect`/`fasttext`), then translate non-English text via a hosted LLM call (better than dedicated MT for jargon-heavy content) or DeepL as a cheaper fallback.
- **Curated watchlist, not open crawling**: Telegram has no "search all public channels" API — you build and maintain a channel list manually (standard for any OSINT/threat-intel pipeline). Start with ~15–20 known-good channels, and let the pipeline surface new candidates by tracking which channels get cited/forwarded most inside the ones you already watch.
- **Rate limits**: Telethon has built-in flood-wait handling — respect it rather than bypassing it; avoid mass-joining channels rapid-fire.

### 2.9.3 arXiv and research papers

- **arXiv API** (official, free, no key): query by category (`cs.CR` for security, `cs.LG`/`cs.AI` for ML) and date range — returns structured metadata (title, abstract, authors, PDF link) directly, no scraping.
- **Full text**: download the PDF from the API response, run through **Docling** or **Marker** for clean markdown extraction (handles multi-column layout, equations, and figures far better than naive text extraction).
- **Semantic Scholar API** (free, generous limits): adds citation counts and related-paper graphs alongside arXiv — a strong built-in novelty/quality signal for the ranking agent.
- **Conference papers** (USENIX, IEEE S&P, ACM CCS, NDSS): mostly open-access post-conference with stable listing pages Firecrawl can fetch directly, no dedicated scraper needed per venue.

### 2.9.4 Social feeds and forums — the "no official API" reality

| Platform | Reality | Practical approach |
|---|---|---|
| X/Twitter | Official API now expensive/restrictive | Nitter instances (open-source Twitter frontend) expose RSS per account/search with no auth; treat as an RSS source. Fragile — instances go up/down — keep a fallback list. |
| Mastodon | Fully open, federated | Official REST API is free for any instance, no special access needed. |
| Reddit | Official API still fine | PRAW with free app registration — no workaround needed. |
| Hacker News | Fully open | HN Algolia API (free, no key) for search and full firehose. |
| Lobste.rs | Fully open | Native RSS/JSON per tag. |
| Discord | No public scraping API by design | Treat as out of scope for automation; rely on manual spot-checks if a community lives there. |
| Blogs without RSS | Feed sometimes missing | Firecrawl/Jina fetch the page on a schedule and diff against the last fetch to detect new posts. |

### 2.9.5 Link expansion and file handling

One shared sub-pipeline used by every source above:

1. Every `linked_urls` entry gets fetched via Firecrawl/Jina Reader → clean markdown + embedded image URLs.
2. URLs ending in a document extension (`.pdf`, `.pptx`, `.docx`, `.zip`, `.ipynb`) are downloaded directly and routed to the matching parser (Docling for PDFs, `python-pptx`/`python-docx` for office files, stdlib unzip for archives).
3. GitHub links get special handling: fetch the README via GitHub's raw content URLs or the GitHub API (free, generous limits with a token) instead of treating GitHub as a generic website — also pulls release/tag info as an "actively maintained" signal.
4. Everything funnels back into the normalized object from 2.9.1.

### 2.9.6 Translation as a first-class stage

- Language detection happens before any expensive processing (cheap, local, near-instant).
- Translation is a distinct stage, not bundled into the writer prompt — keeping `raw_text` + `translated_text` as a pair means you can always check the original if a translation loses nuance.
- LLM-based translation (Claude/GPT) genuinely outperforms dedicated MT tools on jargon-heavy technical text; reserve it for anything technical, use DeepL only for bulk/low-stakes text if cost matters.

### 2.9.7 Updated stack additions

| Need | Tool |
|---|---|
| Telegram | Telethon (`api_id`/`api_hash` from my.telegram.org) |
| arXiv | Official arXiv API |
| Paper quality/citation signal | Semantic Scholar API |
| X/Twitter (no official API) | Nitter instance RSS |
| Mastodon | Official REST API |
| Reddit | PRAW |
| Hacker News | HN Algolia API |
| Lobste.rs | Native RSS/JSON |
| GitHub repos/READMEs | GitHub REST API |
| Language detection | `fasttext` lid model or `langdetect` |
| Translation | Claude/GPT for technical text; DeepL as cheaper fallback |
| Doc/archive parsing | Docling, `python-pptx`, `python-docx`, stdlib `zipfile` |

---

## 3. Concrete open-source / third-party stack (nothing built from scratch)

| Layer | Pick |
|---|---|
| Orchestration | LangGraph, or Claude Agent SDK / Claude Code headless |
| Web scraping (clean) | Firecrawl (self-host) or Jina Reader (hosted, free tier) |
| Browser automation | Playwright, or browser-use for LLM-driven navigation |
| PDF parsing | Docling |
| Vision | Qwen2.5-VL (via Together/Fireworks/OpenRouter) or Claude vision |
| Writing | Claude / GPT-4.x / Gemini (long-context, best quality tier) |
| Reddit | PRAW |
| Telegram | Telethon |
| RSS/blogs | feedparser + curated OPML |
| Embeddings/dedup | any OpenAI-compatible embedding endpoint, or local `bge-small` |
| Site generator | Docusaurus (recommended) or MkDocs Material |
| Hosting | Netlify (auto-deploy) or GitHub Pages |
| State | JSON in git (no DB needed at this scale) |

---

## 4. Suggested build order (fits inside your 7 months, front-loaded early since it should be running *while* you learn)

1. **Week 1–2**: Extract curriculum to JSON. Stand up Docusaurus with a placeholder page per topic, deployed to Netlify. (You get the skeleton site immediately — motivating, and it's your test harness for everything else.)
2. **Week 2–3**: Build the ingestion agent for just *one* source type (RSS + arXiv — easiest, no auth). Get raw → clean markdown working end to end for a single topic.
3. **Week 3–4**: Add the vision agent, wire it into the same topic's pipeline so images get described and embedded.
4. **Week 4–5**: Write your first 2–3 skill files and build the writer agent. At this point you have one fully-automated topic, start to finish.
5. **Week 5–6**: Add ranking/filtering agent (dedup + slop filter) — this is what keeps quality high as source volume grows.
6. **Week 6–8**: Add Reddit + Telegram ingestion (more auth/setup overhead, worth doing once the pipeline shape is proven).
7. **Ongoing**: Wrap the whole thing in the orchestrator loop, point it at your full curriculum, let it run topic by topic alongside your actual studying — you review/edit generated notes as you go, which also doubles as your own learning reinforcement.

---

## 5. Things worth deciding explicitly now (will save you rework later)

- **Human-in-the-loop or fully autonomous?** Recommend: autonomous generation, but a required review step before merging into the public site (a PR you approve). Fully unattended publishing of unreviewed AI-written security content is a quality and credibility risk, not a capability risk — but it's the kind of thing that erodes trust in the whole project if wrong info slips through.
- **Cost control**: vision + long-context writing calls at "thousands of sources" scale will add up. Build in the ranking/filter stage *before* the writer stage specifically so you're not paying frontier-model prices to summarize duplicate or low-value sources.
- **Rate limits & ToS**: Reddit/Telegram/most scraping targets have real rate limits; build in backoff and respect `robots.txt` where it exists via Firecrawl/Jina rather than fighting it directly.
- **What "done" means per topic**: define this in `curriculum.json` now (e.g., min word count, min working example, min sources) so the orchestrator has an objective completion check instead of vibes.

---

*This document is an architecture/build guide only — it doesn't include any offensive tooling, exploit code, or techniques itself; it's the scaffolding for a system that helps you research and document the security/AI curriculum you're already building.*

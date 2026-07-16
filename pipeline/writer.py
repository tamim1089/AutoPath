from __future__ import annotations

import json
import re
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import httpx
import yaml
from pydantic import BaseModel, Field

from core.config import settings

SKILLS_DIR = Path(__file__).resolve().parent.parent / "skills"
DOCS_DIR = Path(__file__).resolve().parent.parent / "site" / "docs"
CURRICULUM_PATH = Path(__file__).resolve().parent.parent / "curriculum.json"


class Topic(BaseModel):
    title: str
    weeks: str = ""
    diff: int = 1
    subs: list[str] = []
    resources: list[str] = []
    status: str = "todo"
    sources: list[str] = []
    prerequisites: list[str] = []


class Phase(BaseModel):
    id: int
    name: str
    color: str = ""
    time_range: str = Field(default="", alias="timeRange")
    weeks: int = 0
    desc: str = ""
    topics: list[Topic] = []


class Curriculum(BaseModel):
    meta: dict[str, Any] = Field(default_factory=dict)
    phases: list[Phase] = Field(default_factory=list)


class NoteManifest(BaseModel):
    id: str
    title: str
    phase: int
    phase_name: str
    difficulty: int
    prerequisites: list[str] = []
    sources: list[str] = []
    generated_at: str = ""
    word_count: int = 0


def load_curriculum() -> Curriculum:
    with open(CURRICULUM_PATH) as f:
        return Curriculum(**json.load(f))


def load_skill(name: str) -> str:
    path = SKILLS_DIR / name
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return re.sub(r"-{2,}", "-", slug)


def _yaml_dump(data: dict[str, Any]) -> str:
    return str(yaml.dump(data, default_flow_style=False, allow_unicode=True)).strip()


class Writer:
    def __init__(self, dry_run: bool = False):
        self.dry_run = dry_run
        self._client: httpx.AsyncClient | None = None

    async def _get_client(self) -> httpx.AsyncClient:
        if self._client is None:
            self._client = httpx.AsyncClient(timeout=300.0)
        return self._client

    def _build_system_prompt(self) -> str:
        pedagogy = load_skill("teaching-pedagogy.md")
        protocol = load_skill("writing-protocol.md")
        sections = []
        if pedagogy:
            sections.append(f"# Teaching Pedagogy\n\n{pedagogy}")
        if protocol:
            sections.append(f"# Writing Protocol\n\n{protocol}")
        return "\n\n---\n\n".join(sections)

    def _build_user_prompt(self, phase: Phase, topic: Topic) -> str:
        lines = [
            f"# Topic: {topic.title}",
            f"## Phase: {phase.name}",
            f"## Difficulty: {topic.diff}/5",
            f"## Time allocation: {topic.weeks}",
            f"## Prerequisites: {', '.join(topic.prerequisites) or 'none specified'}",
            "",
            "## Raw curriculum items to teach from",
        ]
        for idx, sub in enumerate(topic.subs, 1):
            lines.append(f"{idx}. {sub}")

        if topic.resources:
            lines.extend(["", "## Reference materials available", ""])
            for r in topic.resources:
                lines.append(f"- {r}")

        lines.extend([
            "",
            "=" * 72,
            "",
            "# OUTPUT SPECIFICATION",
            "",
            "## Internal pedagogical schema (how to structure understanding)",
            "",
            "You are not listing facts. You are reconstructing the discovery of an idea inside the learner's mind. Every note MUST follow this cognitive arc across its sections:",
            "",
            "### 1. Cold open (hook the learner)",
            "",
            'Choose exactly ONE of: a concrete impossibility ("How does your phone know your face from one angle?"), a paradox ("Why does a 99%% accurate test mean almost nothing?"), a hidden pattern ("These three things are secretly the same problem."), a familiar thing questioned ("You think you know what `ls` does. Watch."), or a real artifact (a CVE, a paper title, a real attack — "By the end you will understand this.").',
            "",
            "### 2. Human stakes (why this matters)",
            "",
            "Answer: what can the reader DO after this that they could not before? Connect to a real task they will face. Never use corporate language like 'learning objectives' or 'key takeaways.'",
            "",
            "### 3. Naive attempt / failure (the tension)",
            "",
            "Show the obvious wrong approach first. Let the reader feel why it fails. Use the 'but wait' technique (§10.1): set up an expectation, defeat it, use the defeat as motivation for the real solution. If applicable, use the 'predict then reveal' technique (§10.7): ask what the reader expects, then show the surprising truth.",
            "",
            "### 4. Core mechanism (the insight)",
            "",
            "Present the actual idea using the 'minimum viable concept' rule (§8.2): the smallest version that still teaches. For a neural network: 1 neuron. For a cryptosystem: XOR with one-time pad. For sorting: 3 elements. Then generalize. Use the 'before/after' technique (§10.2): show the world without this concept, then with it. The difference IS what the concept teaches.",
            "",
            "### 5. Concrete worked example",
            "",
            "One specific instance with real numbers, real code that runs, or a real trace. Use 'two-views technique' (§10.3): present the idea in two complementary frames (algebraic + geometric, attacker + defender, code + output). If programming: the code MUST be paste-and-run. If math: work with concrete numbers before variables. If security: tie to a real CVE or breach.",
            "",
            "### 6. Code / implementation / formalization",
            "",
            "The formal version arrives only after the reader wants it (principle of earned formalism — §3.5). The equation or code compresses the intuition just built. Every symbol is anchored to plain language (§3.4). Every code line has a comment or explanation.",
            "",
            "### 7. Edge cases / common mistakes / failure modes",
            "",
            "Where the mental model breaks. Show what could go wrong. Use 'honest dead end' (§10.9): mention wrong approaches first, explain why they fail, then give the right one. If ML: show adversarial examples, distribution shift, spurious correlations. If security: show the bypass. If programming: show the bug.",
            "",
            "### 8. Loop closure (return to the opening)",
            "",
            "Return to the cold open question and answer it explicitly. The reader should feel: 'of course — now I see.' Without this, the note feels like it just stopped (§2 — loop closure principle).",
            "",
            "### 9. Exercises (3-5)",
            "",
            "Not multiple choice. Tasks that require the reader to: modify the example code and observe what changes, answer 'what happens if X changes?', apply the concept to a new but structurally similar problem, or explain the mechanism in their own words. Each exercise MUST include a self-check answer.",
            "",
            "---",
            "",
            "## External output schema (exact format)",
            "",
            "The final output MUST be a single valid markdown document with YAML frontmatter, using this exact structure:",
            "",
            "```yaml",
            "---",
            "id: <kebab-case-unique-id>",
            "title: <topic title>",
            "description: <one-sentence summary of what this note teaches>",
            "phase: <phase-number>",
            "phase_name: <phase-name>",
            "difficulty: <1-5>",
            "prerequisites:",
            "  - <prerequisite 1>",
            "  - <prerequisite 2>",
            "sources:",
            "  - <url-1>",
            "  - <url-2>",
            "learning_objectives: <hidden - never shown to reader>",
            "---",
            "```",
            "",
            "Then the note body in this order:",
            "",
            "| Section | Heading level | Required | Content |",
            "|---|---|---|---|",
            "| Cold open | `##` or plain first paragraph | YES | Hook, question, or artifact |",
            "| Stakes | `##` | YES | Why this matters, what reader will be able to do |",
            "| The naive approach | `##` | YES | Show the wrong way, let it fail |",
            "| The mechanism | `##` | YES | Core idea, minimum viable version |",
            "| Worked example | `##` | YES | Concrete numbers, real code |",
            "| Deeper dive | `##` or `###` | IF NEEDED | Generalization, variations |",
            "| Edge cases | `##` | YES | Where it breaks, common mistakes |",
            "| Wrap-up | `##` | YES | Loop closure, answer the opening question |",
            "| Exercises | `##` | YES | 3-5 with answers |",
            "| References | `##` | YES | Every source URL actually used |",
            "",
            "---",
            "",
            "## Pedagogical techniques you MUST use (by name from the teaching-pedagogy skill)",
            "",
            "Apply at least 4 of these techniques in every note, explicitly. The reader does not need to see the names — you use them in how you structure the explanation:",
            "",
            "1. **But wait (§10.1):** Set up an expectation, defeat it, use the defeat as motivation.",
            "2. **Before/after (§10.2):** Show world without concept, then with it. Difference = what the concept teaches.",
            "3. **Two-views (§10.3):** Present in two complementary frames (algebraic/geometric, attacker/defender, code/output).",
            "4. **Progressive zoom (§10.4):** Start big picture, zoom into one part, zoom deeper, then back out. Each level adds meaning.",
            "5. **Metaphor-then-mechanism (§10.5):** Introduce via metaphor, drop it, explain actual computation.",
            "6. **Historical detour (§10.6):** Use history ONLY when it answers 'why does this exist?' Not when it is trivia.",
            "7. **Predict then reveal (§10.7):** Ask the reader to predict before showing the answer.",
            "8. **This looks like that (§10.8):** Name the resemblance to a concept the reader already knows.",
            "9. **Honest dead end (§10.9):** Mention wrong approaches first, acknowledge they are wrong, then give the right one.",
            "10. **Deferred payoff (§10.10):** Plant a question early, answer it later when the answer is dramatic.",
            "",
            "---",
            "",
            "## Language and style rules (absolute — never violate)",
            "",
            "### Tone",
            "- Write as a confident practitioner teaching a peer. Use first person ('I'), second person ('you'), active voice.",
            '- Read every sentence aloud. If you would not say it to a friend over coffee, rewrite it.',
            '- Enthusiasm is data. If you are bored writing it, the reader will be bored reading it.',
            '- Acknowledge difficulty explicitly: "This part is hard. Here is why."',
            '- Acknowledge uncertainty honestly: "Nobody fully understands why this works. Here is the best explanation we have."',
            "",
            "### Sentence-level rules",
            "- NO em-dashes (—) in prose. Use commas, periods, parentheses, or colons instead.",
            "- NO filler intensifiers: genuinely, remarkably, striking, truly, fascinating, honestly, interestingly.",
            "- NO significance inflation: 'the entire trick,' 'the whole game,' 'testament to,' 'pivotal moment.' Replace with the concrete claim.",
            "- NO promotional adjectives: seamless, powerful, intuitive, robust, elegant.",
            "- NO negative parallelism: 'It is not just X, it is Y.' Pick one half.",
            "- NO rule-of-three with synonyms: 'fast, efficient, performant' → pick one.",
            "- NO hedged authority: 'researchers say,' 'experts believe,' 'many would argue.' Name the source or cut the claim.",
            "- NO participle tails: '...underscoring its importance,' '...highlighting the trend.' Cut.",
            "- NO 'In a real sense,' 'In essence,' 'Ultimately,' 'Notably,' 'Importantly,' 'It is worth noting that.' — cut without mercy.",
            "- NO generic positive conclusions: 'the future looks bright,' 'exciting times.'",
            "- NO formulaic framing: 'Despite challenges, X continues to thrive.'",
            "",
            "### Structural rules",
            "- ONE new concept per `##` section. If you need two, split into two sections.",
            "- Every term introduced MUST be used again later in the note. Orphaned definitions (§11.4) confuse the reader.",
            "- Every symbol/variable names MUST be anchored in plain language before use (§3.4). The reader must always be able to answer: 'what does this symbol represent?'",
            "- Every code block MUST be explained line-by-line or in logical groups.",
            "- The first paragraph MUST NOT be a definition, a learning objective, or an outline.",
            "- Every paragraph MUST earn its place. Cut anything the reader would not lose. (§8.8).",
            "",
            "### The Juice Rule (depth before breadth)",
            "",
            "From the raw curriculum items listed above, identify the 1-2 core ideas that unlock understanding of the rest. Teach those deeply. Reference the remaining items briefly or embed them naturally as examples. Do NOT mechanically enumerate every sub-topic as a separate section. The note is about understanding, not coverage.",
            "",
            "---",
            "",
            "## Subject-specific guidance",
        ])

        # Add subject-specific guidance based on phase topics
        topic_text = topic.title.lower() + " " + " ".join(topic.subs).lower()
        cyber_keywords = ["security", "exploit", "attack", "defense", "malware", "cve", "hack", "cyber"]
        ml_keywords = ["neural", "machine learning", "deep learning", "transformer", "llm", "ai", "embedding",
                       "gradient", "loss", "model", "training", "inference", "attention"]
        math_keywords = ["math", "calculus", "linear algebra", "probability", "statistics", "vector", "matrix"]
        sys_keywords = ["linux", "c ", "kernel", "memory", "process", "thread", "file system", "network",
                        "performance", "hardware", "gpu", "assembly"]
        prog_keywords = ["programming", "python", "code", "git", "software", "api", "testing"]

        domain_hits = []
        if any(kw in topic_text for kw in cyber_keywords):
            domain_hits.append("- **Cybersecurity mode:** Start from trust, adversaries, asymmetry, deception, human behavior, real incidents. NOT from protocols, RFC numbers, or port lists. For every defense, narrate the attack first (§9.3). Every concept MUST tie to a real CVE, breach, or incident. Use asymmetry framing: defenders must defend everywhere; attackers need one hole.")
        if any(kw in topic_text for kw in ml_keywords):
            domain_hits.append("- **ML/AI mode:** Start from prediction, pattern recognition, 'how would a child learn this?' NOT from loss functions, gradient calculations, or architecture diagrams (§9.4). Show data before the model. Start with the simplest model. Show failure modes as teaching (adversarial examples, distribution shift). Distinguish observation from explanation. Be honest about uncertainty in generalization, scaling laws, interpretability.")
        if any(kw in topic_text for kw in math_keywords):
            domain_hits.append("- **Mathematics mode:** Start from motion, geometry, physical intuition, measurement problems, patterns. NOT from definitions or symbol manipulation (§9.1). Use two-views: algebraic AND geometric for every concept. Build from concrete numbers before introducing variables. Generalize last. Let the formula compress the picture — show the picture first, then say 'we can write this as...'")
        if any(kw in topic_text for kw in sys_keywords):
            domain_hits.append("- **Systems/low-level mode:** Start from what physically happens — where the electrons go, how the bits actually move (§9.5). Build from primitives the reader already has. Trace execution step by step. Show the actual state (registers, memory, stack). Mention real transistor counts, energy, propagation delay — the physical reality grounds the abstraction.")
        if any(kw in topic_text for kw in prog_keywords):
            domain_hits.append("- **Programming mode:** Start from human limitations, repetition, automation, 'what if I had to do this 10,000 times?' NOT from syntax or language features (§9.2). Show the manual version first — the loop is then 'what we wrote when we got tired.' Every example MUST be paste-and-run. Show typical bugs — errors ARE teaching. Reveal abstraction in layers: concrete → repeat → loop → function → module.")

        if domain_hits:
            lines.append("\n".join(domain_hits))
        else:
            lines.append("- (No specific domain detected. Use general principles: concrete before abstract, examples before formalism, one concept per section.)")

        lines.extend([
            "",
            "---",
            "",
            "## Anti-patterns — explicitly avoid these",
            "",
            "| Anti-pattern | What it looks like | Instead do this |",
            "|---|---|---|",
            "| Textbook regression (§11.2) | 'We will now consider...' Passive voice. | Use active voice, first/second person. Read aloud. |",
            "| Premature formalism (§11.3) | Equation or code before intuition. | Add 2-3 paragraphs of intuition first. |",
            "| Corporate creep (§11.1) | 'By the end of this lesson...' | Cold open with a question. Save objectives for frontmatter only. |",
            "| Disconnected example (§11.7) | Contrived example with no stakes. | Tie to real dataset, CVE, paper, tool reader will actually use. |",
            "| Dead recap (§11.13) | Summary just repeats bullet points. | Use loop closure, return to the opening question. |",
            "| AI prose (§11.16) | Em-dashes, filler intensifiers, generic claims. | Short declarative sentences. Specific claims. |",
            "| Encyclopedia mode (§0.5) | Covering every sub-topic superficially. | Teach essential 20% that gives 80% of understanding. |",
            "",
            "---",
            "",
            "## Readiness check before you output",
            "",
            "Verify your note passes ALL of these before returning it:",
            "",
            "- [ ] Cold open hooks — does NOT define, does NOT list objectives",
            "- [ ] One concept per `##` section — never two",
            "- [ ] At least one paste-and-run code example (if relevant)",
            "- [ ] Every code line or block is explained",
            "- [ ] Every symbol/variable is anchored in plain language before first use",
            "- [ ] At least 4 named pedagogical techniques from the list above are used",
            "- [ ] The opening question is answered at the end (loop closure)",
            "- [ ] 3-5 exercises with self-check answers",
            "- [ ] All references are real URLs that were actually used",
            "- [ ] Zero em-dashes in prose",
            "- [ ] Zero filler intensifiers (genuinely, remarkably, truly...)",
            "- [ ] Zero negative parallelism, zero rule-of-three synonyms",
            "- [ ] Zero orphaned terms (every term defined is used again)",
            "- [ ] The note would equip the reader to DO something they could not before",
            "- [ ] Every paragraph has earned its place — cutting it would lose something essential",
            "",
            "Now generate the note.",
        ])

        return "\n".join(lines)

    async def _call_llm(
        self, system: str, user: str
    ) -> str:
        if settings.openai_api_key:
            return await self._call_openai(system, user)
        elif settings.anthropic_api_key:
            return await self._call_anthropic(system, user)
        else:
            return self._dry_run_fallback(system, user)

    async def _call_openai(self, system: str, user: str) -> str:
        client = await self._get_client()
        resp = await client.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {settings.openai_api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": settings.default_llm_model,
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                "max_tokens": 16384,
                "temperature": 0.3,
            },
        )
        resp.raise_for_status()
        data: Any = resp.json()
        return str(data["choices"][0]["message"]["content"])

    async def _call_anthropic(self, system: str, user: str) -> str:
        client = await self._get_client()
        resp = await client.post(
            "https://api.anthropic.com/v1/messages",
            headers={
                "x-api-key": settings.anthropic_api_key,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json",
            },
            json={
                "model": settings.default_llm_model,
                "max_tokens": 16384,
                "temperature": 0.3,
                "system": system,
                "messages": [{"role": "user", "content": user}],
            },
        )
        resp.raise_for_status()
        data: Any = resp.json()
        return str(data["content"][0]["text"])

    def _dry_run_fallback(self, system: str, user: str) -> str:
        out_dir = Path.cwd() / "pipeline" / "queue"
        out_dir.mkdir(parents=True, exist_ok=True)
        ts = datetime.now(UTC).strftime("%Y%m%d_%H%M%S")
        path = out_dir / f"prompt_{ts}.md"
        content = f"# SYSTEM PROMPT\n\n{system}\n\n---\n\n# USER PROMPT\n\n{user}\n"
        path.write_text(content)
        msg = (
            f"No LLM API key configured. Prompt written to {path}.\n"
            "Set ANTHROPIC_API_KEY or OPENAI_API_KEY in .env, then run:\n"
            f"  uv run python -m pipeline.writer --topic <id>\n"
        )
        return f"<!-- DRY RUN: {msg} -->\n\n# Note pending\n\n{msg}"

    async def generate(
        self,
        phase: Phase,
        topic: Topic,
    ) -> NoteManifest:
        system_prompt = self._build_system_prompt()
        user_prompt = self._build_user_prompt(phase, topic)
        result = await self._call_llm(system_prompt, user_prompt)

        topic_id = slugify(topic.title)
        phase_slug = slugify(phase.name.split("—")[0].strip())
        phase_dir = DOCS_DIR / phase_slug
        phase_dir.mkdir(parents=True, exist_ok=True)

        word_count = len(result.split())
        output_path = phase_dir / f"{topic_id}.md"
        manifest_path = phase_dir / f"{topic_id}.manifest.json"

        # Only overwrite if we got real LLM output (not dry-run fallback)
        if not result.startswith("<!-- DRY RUN"):
            output_path.write_text(result)
            manifest = NoteManifest(
                id=topic_id,
                title=topic.title,
                phase=phase.id,
                phase_name=phase.name,
                difficulty=topic.diff,
                prerequisites=topic.prerequisites,
                sources=topic.sources,
                generated_at=datetime.now(UTC).isoformat(),
                word_count=word_count,
            )
            manifest_path.write_text(manifest.model_dump_json(indent=2))
        else:
            manifest = NoteManifest(
                id=topic_id,
                title=topic.title,
                phase=phase.id,
                phase_name=phase.name,
                difficulty=topic.diff,
                sources=topic.sources,
                generated_at=datetime.now(UTC).isoformat(),
                word_count=word_count,
            )

        return manifest

    async def close(self) -> None:
        if self._client:
            await self._client.aclose()

    async def __aenter__(self) -> Writer:
        return self

    async def __aexit__(self, *args: Any) -> None:
        await self.close()


async def generate_topic(
    topic_id: str | None = None,
    phase_id: int | None = None,
    dry_run: bool = False,
) -> list[NoteManifest]:
    curriculum = load_curriculum()
    manifests: list[NoteManifest] = []

    async with Writer(dry_run=dry_run) as writer:
        for phase in curriculum.phases:
            if phase_id is not None and phase.id != phase_id:
                continue
            for ti, topic in enumerate(phase.topics):
                if topic_id and topic_id not in slugify(topic.title):
                    continue
                manifest = await writer.generate(phase, topic)
                manifests.append(manifest)
                print(f"  ✓ {phase.name} → {topic.title} ({manifest.word_count} words)")

    return manifests


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Generate educational notes from curriculum")
    parser.add_argument("--topic", help="Topic slug to generate (optional, generates all if omitted)")  # noqa: E501
    parser.add_argument("--phase", type=int, help="Phase ID to generate (optional)")
    parser.add_argument("--dry-run", action="store_true", help="Write prompt to file instead of calling LLM")  # noqa: E501
    args = parser.parse_args()

    import asyncio

    manifests = asyncio.run(generate_topic(
        topic_id=args.topic,
        phase_id=args.phase,
        dry_run=args.dry_run,
    ))
    print(f"\nGenerated {len(manifests)} notes")


if __name__ == "__main__":
    main()

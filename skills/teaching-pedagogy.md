---
name: teaching-pedagogy
description: "A comprehensive playbook for designing understanding instead of transferring information. Use this skill when generating any educational content — notes, tutorials, explanations, course material, blog posts, technical docs. Covers: narrative architecture (the discovery arc), cognitive load management, visual semantics, embodied/physical metaphors, temporal pacing, emotional design, compositional rules, subject-specific patterns for mathematics / programming / cybersecurity / ML+AI, named techniques, and common failure modes. Synthesizes 3Blue1Brown-style cognitive scaffolding, embodied cognition research (Lakoff & Johnson, Barsalou), Cognitive Load Theory (Sweller), and CTML (Mayer)."
---

# Teaching Pedagogy

A playbook for designing **understanding**, not delivering information.

Applies to slides, videos, papers, blog posts, technical docs, course notes — anything where you're trying to put an idea into someone else's head.

## §0 — The one-sentence philosophy

> You are not teaching a topic. You are reconstructing the discovery of an idea inside the learner's mind so that, when the formal statement appears, it feels inevitable.

Every rule in this document is a corollary of that sentence. When in doubt, return to it.

## §0.5 — The Juice Rule (depth before breadth)

> Teach the essential 20% that unlocks 80% of understanding. Leave everything else for reference.

### What this means

- **Don't be encyclopedic.** A note that lists every fact about a topic teaches nothing. A note that teaches the *one core insight* and its immediate consequences teaches everything.
- **Every paragraph must earn its place.** Ask: "what does the reader lose if I cut this?" If the answer is "nothing important" — cut it.
- **One concept, taught deeply.** Better to teach one concept with a real example, a code walkthrough, a diagram, and a common mistake — than to survey five concepts superficially.
- **Width is okay IF each topic gets the Juice treatment.** A survey of "5 attacks on neural networks" is fine if each attack gets: what it is, why it works, a real example, and how to defend. Not fine if each gets a one-line definition.

### The anti-pattern: curriculum bloat

A topic's curriculum entry lists many sub-topics (e.g., "file system navigation: cd, ls, pwd, tree, find"). The writer must NOT mechanically cover each sub-topic. Instead:

1. Find the **core story** that connects them
2. Teach that story with concrete examples
3. Let the sub-topics emerge naturally as tools the reader needs along the way
4. End with a reference summary of all sub-topics for later lookup

### The ultimate test

After writing the note: would a reader who understood it be able to **do something they couldn't before**? If the note only transmits facts without enabling action, it's not deep enough.

---

## §1 — What this rejects, what it embraces

### Rejects

- **Definition-first teaching.** "A monad is a monoid in the category of endofunctors." The student leaves more confused than they started.
- **The textbook voice.** "We will now consider the case where..." Nobody reads this voluntarily.
- **Information density as a virtue.** A wall of text feels thorough; it teaches almost nothing.
- **Premature formalism.** Equations, notation, jargon dropped before intuition exists. The learner memorizes shapes without meaning.
- **Corporate-training tone.** "By the end of this module, learners will be able to..." Skip.
- **Encyclopedic completeness.** Saying everything that's true. The job is to say the *one* thing that makes the rest fall into place.
- **Decorative visuals.** If the picture doesn't carry meaning, cut it.
- **The illusion of finished knowledge.** Pretending the field is settled when researchers are actively confused.

### Embraces

- **Discovery rhythm.** The student feels: confusion → curiosity → tension → insight → compression → "of course."
- **Semantic anchoring.** Every symbol stays attached to a meaning. The learner can always say "this letter represents *that thing*."
- **Multi-dimensional encoding.** Same idea expressed visually, concretely, verbally, mathematically — at least two modes always overlapping.
- **Earned formalism.** The equation appears only when the student already mentally wants it.
- **Genuine uncertainty.** "We don't fully know why this works" beats fake confidence every time.
- **Honest difficulty.** Hard things stay hard; we just give the student footholds.
- **One mental leap per section.** Hand them ladders, not pole vaults.
- **The teacher's voice.** A real practitioner thinking aloud, surprised by their own subject.

---

## §2 — The narrative architecture (the discovery arc)

Most notes should follow some version of this arc. Not every paragraph hits every step; the *arc* covers them in order across the whole piece.

```
┌─────────────────────────────────────────────────────────────┐
│  1. Wonder           — open with a question, mystery, fact   │
│  2. Human stakes     — why anyone should care                │
│  3. Concrete example — one specific instance, not abstract   │
│  4. Naive attempt    — try the obvious thing                 │
│  5. Failure          — show why naive thinking breaks        │
│  6. Tension          — "so how could it possibly work?"      │
│  7. Visual intuition — diagram / picture / mental model      │
│  8. Mechanism reveal — the actual idea, gradually            │
│  9. Formalization    — equations/code as compression         │
│ 10. Generalization   — same idea in other domains            │
│ 11. Edge cases       — where the mental model breaks         │
│ 12. Loop closure     — return to the opening mystery         │
└─────────────────────────────────────────────────────────────┘
```

### The loop closure principle

The biggest single technique most teachers miss. Open with a question. Develop the idea. **At the end, return to the question and answer it.**

The student feels closure. The mystery that propelled them through the lesson now feels solved. Memory cements around the resolution.

Without loop closure the lesson feels like it just stopped.

### What to put in the cold open

A cold open (first paragraph or two) must do one of:

- **Pose an impossibility.** "How does your phone know your face from one camera angle?"
- **Show a paradox.** "Why does a 99% accurate medical test mean almost nothing?"
- **Reveal a hidden pattern.** "These three things are secretly the same problem."
- **Bring a known thing into question.** "You think you know what multiplication is. Watch."
- **Start with a real artifact.** Show a real CVE, a real paper title, a real attack — say "by the end you'll understand this."

Never start with a learning objective. Never start with an outline. Both kill curiosity.

---

## §3 — The cognitive dimension

### §3.1 Working memory is the bottleneck

The learner has about 4±1 "chunks" available at once. Every new concept temporarily occupies a chunk. This is a hard biological limit.

Implications:
- **One new idea at a time.** Adding two simultaneously means the learner can hold neither.
- **Chunking is teaching.** Once a concept is consolidated (becomes one unit), it frees up a slot. The discovery arc is fundamentally about building chunks the student can later treat as primitives.
- **Pre-existing knowledge is leverage.** Tie new concepts to chunks the learner already has. A new idea anchored to an old one is much cheaper than a free-floating one.

### §3.2 Cognitive Load Theory — three types of load

| Load type | What it is | What to do |
|---|---|---|
| **Intrinsic** | Inherent difficulty of the material | Can't eliminate; reduce by chunking |
| **Extraneous** | Cost imposed by bad presentation | Eliminate ruthlessly. Every formatting choice is fighting this. |
| **Germane** | Cost of building mental models | Maximize — this is the productive work |

Most teaching failures are extraneous load: bad layout, inconsistent notation, jargon used before introduction. Cut these and the student's brain has more left for the actual learning.

### §3.3 The "one leap" rule

Between any two consecutive sections, the cognitive distance must be small enough that the student can step across without searching.

Diagnostic question: *Could a smart student who just understood the previous section predict roughly what the next section will be about?*

If yes — good pacing. If no — you skipped a step.

### §3.4 Semantic anchoring (the symbols-must-stay-attached rule)

Every variable, every symbol, every technical term must remain attached to a meaning the student can name in plain language.

**Wrong:** "Let θ be the parameter vector..." (vague — what *is* θ?)

**Right:** "θ collects every weight and bias in the network — every number we'll tweak during training. When you see θ later, picture the giant pile of numbers the optimizer is adjusting."

Once you've anchored θ, every later mention of θ has a hook in the student's mind. They never have to ask "what was θ again?"

### §3.5 The principle of "earned formalism"

Equations and code are *compression of understanding,* not its introduction.

The student should already mentally want the equation/code before it appears. They should be thinking "okay, but how do you write that down?" — and then the formal version arrives as the answer.

If you write an equation before the student wants it, you've created jargon. If you write it after, you've created notation.

### §3.6 Anticipate the inner monologue

While writing, simulate the reader's running thoughts. Address them out loud.

- "You might be wondering why we use logarithm here — wait three paragraphs, it'll make sense."
- "If you're thinking 'this looks like the chain rule,' you're right, and we'll see why."
- "The natural question at this point is: what about higher dimensions?"

This makes the piece feel like a conversation with someone who's reading your mind. Massively higher retention than passive narration.

### §3.7 Expertise reversal — what works for novices fails for experts

A worked example helps a beginner more than a problem to solve. The reverse holds for experts.

Implication: know who you're writing for and stay consistent. Don't oscillate between "explaining 1+1" and "assuming the reader knows category theory." Pick a level and hold it for the whole note. State assumed prerequisites up front.

---

## §4 — The visual dimension

Visual design isn't decoration; it's a second teaching channel that runs parallel to your words.

### §4.1 Visuals are an independent argument

The diagram should *make the same argument* the words make, in a different language. If you cover the words, the picture should still teach.

**Bad use of visuals:** decorative photos, generic icons, stock images.

**Good use of visuals:** the actual structure of the thing. A logic gate looks like a logic gate. A vector is an arrow. A network packet is a labeled byte layout.

### §4.2 Color is a teaching tool, not a style choice

Pick a **fixed semantic palette** for a note series and use it consistently.

| Role | Color |
|---|---|
| Primary signal / "the thing we care about" | cyan |
| Intermediate / "stuff in between" | amber |
| Output / "the answer" | emerald |
| Adversary / attacker / wrong answer | red |
| Caution / surprising | yellow |
| Dimmed / contextual | slate |

**Rules:**
- Don't change a color's meaning mid-note.
- Don't use more than ~6 semantic colors.
- Reserve red for genuine attention.

### §4.3 The pre-attentive layer

Some visual features the brain processes *before conscious attention:*
- **Color difference** — one red dot in a field of grey ones
- **Size** — large vs small
- **Orientation** — one tilted line among vertical ones
- **Position/grouping** — proximity implies relationship

Design diagrams to **engineer where the eye goes first.**

### §4.4 Visual hierarchy

Every diagram should have:
1. **One hero.** The main visual or idea. ~60% of the visual weight.
2. **One supporting element.** A secondary visual or annotation. ~25%.
3. **One framing element.** Title, caption, or label. ~15%.

### §4.5 Negative space is teaching

Empty space tells the reader: "stop here, look at this, don't look anywhere else."

A diagram that fills every pixel is screaming. Whitespace gives the eye somewhere to rest, the brain somewhere to think.

### §4.6 Scale and zoom

When teaching a system, move between scales:
- **Macro** — the whole system, schematic
- **Meso** — one component, opened up
- **Micro** — inside the component, the mechanism
- **Macro again** — back out, now with deeper understanding

This is how electronics is taught (computer → board → chip → transistor → silicon → atom). Each zoom level adds meaning to the level above.

### §4.7 Diagrams in markdown

When you can't embed an actual diagram, use:
- **ASCII art** for simple structures (trees, stacks, flows)
- **Mermaid** for flowcharts, sequence diagrams, state machines
- **Tables** for comparisons and taxonomies
- **Before/after side-by-side code blocks** for transformations
- **Well-commented code** as a diagram substitute (annotate each line)

A markdown document has no animations or clickable reveals, but you can achieve similar pacing through:
- **Section breaks** that create "reveal" moments
- **Collapsible details (`<details>`)** for "click to reveal"
- **Gradual disclosure** — show the simple version, then the full version

---

## §5 — The physical / embodied dimension

### §5.1 Embodied cognition — the basic claim

Abstract reasoning reuses circuits originally evolved for spatial, motor, and sensory tasks. When you "grasp an idea," your brain is partially activating the same systems used to grasp an object.

Implication: **explaining abstractions through bodily metaphors isn't fluffy — it's directly leveraging the brain's actual machinery.**

### §5.2 Physical metaphors that work

| Abstract concept | Physical metaphor |
|---|---|
| Function | Machine you put things into and get things out of |
| Recursion | Russian nesting dolls / mirrors facing each other |
| Optimization | Ball rolling downhill |
| Gradient descent | Walking down a foggy slope, feeling for steepest direction |
| Linear transformation | Stretching, rotating, shearing a grid |
| Eigenvector | Direction that doesn't change when you push the space |
| Hash function | Shredder — same input shreds the same way |
| Encryption | A locked box where only the key-holder can open |
| Stack | A pile of plates — last in, first out |
| Pointer | A handwritten address |
| Mutex | A bathroom key — only one person at a time |
| Convolution | Sliding a stencil across an image |
| Attention | Spotlight that moves across the input |
| Backpropagation | Blame propagating backward through a chain of causes |
| Adversary | A pickpocket — exploits whatever you don't watch |

### §5.3 Tactile language

When describing transformations, use verbs from manipulation:
- "We're going to **stretch** this dimension"
- "**Squeeze** all the probability mass into the corner"
- "**Fold** the space onto itself"
- "**Carve** the input space into regions"
- "**Stack** these layers"
- "**Project** onto the plane"

### §5.4 Scale anchoring

Numbers in the abstract are meaningless. The brain needs physical anchors:
- "A neutron star is denser than the entire population of Earth squeezed into a sugar cube."
- "GPT-3 has 175 billion parameters. If each one were a grain of sand, you'd have a beach."
- "AES has 2^128 keys. Brute-forcing at a trillion tries per second per gram of silicon on Earth takes longer than the heat death of the universe."

### §5.5 Construction as understanding

When teaching how a complex thing works, **build it in front of the student** from parts they already know:
- A CPU built from gates → flip-flops → registers → ALU → control unit
- An OS built from interrupts → scheduling → memory → file system
- A neural net built from neuron → layer → network → loss → training loop
- A cryptosystem built from XOR → permutation → S-box → round → cipher

The constructive approach makes the final system feel inevitable.

---

## §6 — The temporal dimension (rhythm and pacing)

### §6.1 The "ohhh" pause

After delivering a key insight, *stop.* Let it land.

In a video: silence for 2 seconds.
In markdown: a paragraph break and a one-line statement.
In code: a comment that says `# This is the critical line`.

The pause says "this was important — take a moment."

### §6.2 Tension and release

Build tension. Then release.

Tension comes from: an unsolved question, a paradox, a failure of a naive approach.
Release comes from: the answer, the resolution, the mechanism that fixes the failure.

A good lesson has multiple tension/release cycles.

**Antipattern:** "Here's the answer. Now let me motivate it." The student already saw the answer; the motivation feels like padding.

### §6.3 Speed control

| Speed | When to use |
|---|---|
| **Fast** | Familiar territory, recap, mechanical computation |
| **Medium** | Standard explanation, new but well-supported concept |
| **Slow** | Critical insight, first introduction of a key idea |
| **Stop** | After a major insight — let it land |

In a markdown note, "speed" maps onto paragraph density. Fast = dense paragraphs with lots of info. Slow = short paragraphs, one idea each. Stop = a single line in its own paragraph, bolded or blockquoted.

### §6.4 The handoff principle

Every section should set up the next section.
- A question → answered in the next section
- A naive attempt → its failure in the next section
- A failure → the fix in the next section
- An insight → an application in the next section

The reader should always feel the piece is *going somewhere.*

---

## §7 — The emotional dimension

### §7.1 The emotions you're conducting

| Emotion | When | How to create |
|---|---|---|
| **Curiosity** | Opening, before each new section | Pose a question they can't answer yet |
| **Tension** | When naive thinking fails | Show the gap between expectation and reality |
| **Surprise** | At the reveal of the mechanism | Make sure the mechanism is non-obvious |
| **Recognition** | When the formal version appears | Make sure it matches the intuition just built |
| **Satisfaction** | At loop closure | Return to the opening question, now answerable |
| **Discomfort** | At edge cases | Show what the model misses |

### §7.2 Your enthusiasm is data

The reader can tell if you're excited or bored. If you're bored writing it, they'll be bored reading it. Find the part of the topic that genuinely interests you — that's where you start.

### §7.3 Anthropomorphize the abstractions

Treat abstract objects like characters with personalities:
- "NAND is the workhorse — boring, but stubborn enough that everything else gets built from it."
- "Sigmoid is the optimistic activation — it can't really say no, just 'maybe.'"
- "The attention head is greedy — it wants to look at every token equally and then learns who matters."

### §7.4 Acknowledge difficulty

Saying "this part is hard" *helps* the student. They were going to find it hard anyway; pretending it's easy makes them feel stupid.

### §7.5 Honest uncertainty

When the field is genuinely uncertain, say so. Honest uncertainty doesn't undermine authority — it *establishes* it.

---

## §8 — Compositional rules for educational notes

### §8.1 One job per section

Every section should do exactly one of:
- Pose a question (open a curiosity gap)
- Introduce one new concept
- Reveal one mechanism
- Show one example
- Prompt one prediction
- Compress one insight
- Recap one section

### §8.2 The minimum viable concept

For each concept, find the smallest possible version that still teaches the idea.
- The smallest neural network is 1 neuron. Teach with that first.
- The smallest cryptosystem is XOR with a one-time pad. Teach with that first.
- The smallest sort is on 3 elements. Teach with that first.

Then generalize. Most pedagogical failures come from starting with the realistic case (which is also the complicated case).

### §8.3 Density rules for markdown

| Element | Soft max per section |
|---|---|
| Paragraphs before a code block | 3–5 |
| Consecutive code blocks | 2 |
| Block equations | 1–2 |
| Examples before generalization | at least 1 |
| Lists used consecutively | 0 (use prose or tables instead) |

### §8.4 The section that earns its place

Final test: *what does the reader lose if I cut this section?*

If the answer is "nothing important" — cut it. A note always benefits from being shorter than you first thought.

---

## §9 — Subject-specific patterns

### §9.1 Mathematics

**Start from:** motion, geometry, physical intuition, measurement problems, patterns, impossibility.
**Avoid starting with:** definitions, axioms, symbol manipulation.

**Techniques:**
- **Two-views technique.** For every concept, give both an algebraic and a geometric form.
- **Build from numbers.** Before introducing variables, work an example with concrete numbers.
- **Generalize last.** Solve the specific case fully, *then* generalize.
- **Let the formula compress the picture.** Show the picture first. Then say "we can write this as..."

**Equations as stories:** Every equation tells a story when read aloud. Train yourself to read equations as English sentences. Train students the same way.

### §9.2 Programming

**Start from:** human limitations, repetition, automation, "what if I had to do this 10,000 times?"
**Avoid starting with:** syntax, language features, type systems.

**Techniques:**
- **Show the manual version first.** Before introducing the loop, show the unrolled code. The loop is then "what we wrote when we got tired."
- **The code should run.** Every example should be paste-and-run. Pseudo-code is a last resort.
- **Errors are teachable.** Showing a typical bug and how to debug it teaches more than the correct version alone.
- **Reveal abstraction in layers.** Concrete → repeat → loop → function → module → library.

### §9.3 Cybersecurity

**Start from:** trust, adversaries, asymmetry, deception, human behavior, real incidents.
**Avoid starting with:** protocols, RFC numbers, port lists.

**Techniques:**
- **The adversary's POV.** For every defense, narrate the attack first.
- **Real incidents as scaffolding.** Every concept tied to a real incident — a CVE, a published breach.
- **Asymmetry framing.** Defenders must defend everywhere; attackers need one hole.
- **Threat model first.** "What are we worried about?" before "what should we do?"

### §9.4 Machine learning / AI

**Start from:** prediction, pattern recognition, "how would a child learn this?"
**Avoid starting with:** loss functions, gradient calculations, architecture diagrams.

**Techniques:**
- **Data first.** Show the data before the model.
- **The simplest model.** Linear regression before deep learning. Build the ladder.
- **Failure modes as teaching.** Adversarial examples, distribution shift, spurious correlations.
- **Distinguish observation from explanation.** A LM produces fluent text — that's an observation. Whether it "understands" is an explanation, and it's debated.
- **Honest uncertainty.** Generalization, scaling laws, interpretability — all partially understood. Say so.

### §9.5 Systems / hardware / low-level

**Start from:** what physically happens, where the electrons go.
**Techniques:**
- **Construction.** Build the system from primitives the student already has.
- **Trace execution.** Walk through what happens step by step.
- **Show the state.** Show memory, registers, the stack.
- **Real silicon, not abstract gates.** Mention transistor counts, energy, propagation delay.

---

## §10 — Concrete techniques (named patterns)

### §10.1 The "but wait" technique
Set up an expectation. Defeat it. Use the defeat as motivation for the real idea.

### §10.2 The before/after technique
Show the world without the concept, then with it. The difference is what the concept teaches.

### §10.3 The two-views technique
Present every concept in two complementary frames. Switch between them.
- Algebraic and geometric (math)
- Functional and imperative (programming)
- Attacker view and defender view (security)
- Generative and discriminative (ML)

### §10.4 The progressive zoom
Start big, zoom into one part, zoom deeper, ... return to the big picture.

### §10.5 The metaphor-then-mechanism
Introduce the idea via metaphor. Once the student gets the shape of it, drop the metaphor and explain the actual mechanism.

### §10.6 The historical detour
Use history when it answers "why does this exist?" Not when it's trivia.

### §10.7 The "predict, then reveal"
Before showing the answer, ask the student to predict. The prediction makes the answer meaningful.

### §10.8 The "this looks like that" pattern
When introducing concept B that resembles concept A, name it explicitly.

### §10.9 The honest dead end
Mention the wrong approaches *first.* Acknowledge they're wrong. Move on to the right one.

### §10.10 The deferred payoff
Plant a question early. Don't answer it until the reveal is dramatic.

---

## §11 — Failure modes and corrections

### §11.1 The corporate creep
**Symptom:** "By the end of this lesson, learners will be able to..."
**Correction:** Cold open with a question or mystery.

### §11.2 The textbook regression
**Symptom:** "We will now consider..." Passive voice.
**Correction:** Read your draft aloud. Use first-person, second-person, active voice.

### §11.3 The premature formalism
**Symptom:** Equation/code appears before the student has any intuition.
**Correction:** Move it later. Add intuitive content before it.

### §11.4 The orphaned definition
**Symptom:** A term defined once and never used again.
**Correction:** Either use the term or remove it.

### §11.5 The metaphor that breaks
**Symptom:** Metaphor works for the basic case but misleads on edge cases.
**Correction:** Acknowledge it explicitly when it breaks.

### §11.6 The disconnected example
**Symptom:** Contrived example with no real-world stakes.
**Correction:** Tie every example to something real — actual CVEs, datasets, papers, bugs.

### §11.7 The "more content = more taught" fallacy
**Symptom:** Note length is treated as proportional to depth.
**Correction:** Cut by 30%. Test if the understanding survives.

### §11.8 The wrong reading level
**Symptom:** Some parts explain 1+1; others assume graduate-level knowledge.
**Correction:** Pick a reader profile. State assumed prerequisites. Stay consistent.

### §11.9 The unmotivated proof
**Symptom:** The steps make sense but the idea behind them doesn't.
**Correction:** Before the detailed version, give the *idea* in one paragraph of plain English.

### §11.10 The "obvious" trap
**Symptom:** "Obviously..." "Clearly..."
**Correction:** Either drop the word or actually explain why.

### §11.11 The dead recap
**Symptom:** The summary just repeats bullet points.
**Correction:** Use the closing for **loop closure** — return to the opening question and answer it.

### §11.12 The AI-prose tells
**Symptom:** Em-dashes everywhere, filler intensifiers ("genuinely", "remarkably"), significance inflation ("the entire trick"), generic positive conclusions.
**Correction:** Run a search for the worst offenders. Replace with specific, concrete claims. A confident human writer uses short declarative sentences and commits to one claim per paragraph.

---

## §12 — Key differences: slides vs. written notes

This framework was developed for slide decks but generalizes to written notes. Here's how:

| Slide aspect | Note equivalent |
|---|---|
| One job per slide | One job per section (headed by `##` or `###`) |
| Visual hierarchy | Heading levels, code blocks, blockquotes, lists |
| Click-by-click reveal | Section breaks, `<details>` collapsibles |
| "The eye goes here" | Bold key terms, consistent formatting |
| Animation as meaning | Before/after code blocks, progressive disclosure |
| Sparse slide as pause | Short paragraph, one-line statement, blockquote |
| Rhythm across deck | Mix of dense and light sections |
| Handoff between slides | Transition sentences between sections |

A markdown note has **fewer visual dimensions** but **more depth dimensions** — you can go deeper, include more code, and link to further reading. Use the medium's strengths.

---

## §13 — The pre-flight checklist

Before shipping any educational note:

### Narrative
- [ ] The first paragraph poses a question, mystery, or stakes — not an outline
- [ ] The arc moves from concrete to abstract, not the reverse
- [ ] Every section's purpose is visible
- [ ] The closing returns to the opening question

### Cognitive
- [ ] Each section does exactly one job
- [ ] No section introduces more than one new concept
- [ ] No equation/code appears before the intuition that motivates it
- [ ] Every term used is anchored to a plain-language meaning
- [ ] Reading level is consistent throughout

### Content
- [ ] At least one concrete example per major concept
- [ ] Every example is real (real dataset, real CVE, real code, real paper)
- [ ] Code examples are paste-and-run where possible
- [ ] Common mistakes / edge cases are addressed
- [ ] Difficulty is acknowledged where it exists
- [ ] Uncertainty is acknowledged where it exists

### Compositional
- [ ] Every section that doesn't earn its place is cut
- [ ] The note is shorter than my first draft suggested
- [ ] Reading the note cold, can I follow it without external context?

### Depth check
- [ ] The note teaches the essential 20% (the Juice), not everything about the topic
- [ ] The reader can *do* something after reading that they couldn't before
- [ ] Every paragraph has earned its place

### Prose quality
- [ ] Zero em-dashes in prose (use commas, periods, or colons)
- [ ] No filler intensifiers (genuinely, remarkably, truly, fascinating)
- [ ] No negative parallelism ("It's not just X, it's Y")
- [ ] No "underscoring", "highlighting", "reflecting" participle tails
- [ ] No "Ultimately," "Notably," "It's worth noting that"
- [ ] No "the entire trick", "the whole game" inflation
- [ ] No rule-of-three with synonyms

### The final test

> Would the student feel "I could have invented this," or would they feel "I memorized that"?

If the latter, restart and simplify.

---

## §14 — On using this document

This document is not a checklist to be applied mechanically. The point is to have **vocabulary** for what's working and what isn't.

### The hierarchy of priorities

If you have to violate a rule, violate them in this order (least costly first):
1. Density rules
2. Subject-specific patterns (you might have a better approach)
3. Concrete techniques (some lessons don't need a "but wait")
4. Compositional rules (most have exceptions)
5. **Never violate:** semantic anchoring, earned formalism, the loop closure principle, one-job-per-section, the "this is for the learner not the teacher" principle.

### The deepest principle

Every other rule in this document is downstream of one fact:

**The learner is a person, not a vessel.** They have a working memory limit, a body, emotions, a curiosity drive, and a deeply human pattern-recognition system. Teaching that works *uses all of these.* Teaching that fails treats the learner as a hard drive being written to.

When you forget every rule in this doc and revert to first principles, remember this one. The rest follows.

**English** | [繁體中文](./README.md)

# Hung-Yi Lee.skill

<div align="center">

<img src="./assets/hung-yi-lee.png" alt="Hung-Yi Lee" width="240" style="border-radius: 12px;" />

<sub>Inspired by Hung-Yi Lee's teaching style (his own authorized phrasing). This skill imitates the teaching method; it does not impersonate the person.</sub>

<br><br>

> *"A language model, in one sentence, is an AI that plays word chain."*

<br>

**Connected AI teaching, built from lecture evidence and recorded interview calibration.**

Current usage and maintenance guidance targets **GPT-6 Astra** (`gpt-6-astra`).

The skill instructions, main documentation, and default answers use **Traditional Chinese**. Technical terms, model IDs, and code retain their original forms; explicitly request another language when needed.

<br>

Includes metadata for 478 YouTube videos, 27 cached transcripts, and 8 topic pages.<br>
The corpus and 4 initial curated references form a 916-node graph and 10 communities,<br>
with teaching guidance calibrated against the recorded interview.<br>

<sub>Metadata snapshot: April 8, 2026. Graph snapshot: April 9, 2026. Only 27 of the 478 videos have cached transcripts; the rest primarily support metadata navigation.</sub>

[See It In Action](#see-it-in-action) · [How This Skill Grew Up](#how-this-skill-grew-up) · [Install](#install) · [GPT-6 Setup](#gpt-6-astra-setup) · [Knowledge Graph](#knowledge-graph) · [What Was Distilled](#what-was-distilled)

</div>

---

## How This Skill Grew Up

> The teacher gave us a rule: never teach a method by stating the method — let people see *how the idea was invented*.
> So here's the story of this repo, told by that same rule.

The obvious first version of "an AI that teaches like a certain professor" is: feed in his subtitles. That's exactly what v1 did — we scraped transcripts and distilled the teaching structure, the voice markers, the knowledge graph.

But that approach has a limit you don't see at first: **transcripts are survivorship bias.** They only keep what was said on camera. *Why* he preps a lecture a certain way, which jokes he tried and threw away, what he deliberately won't say — none of that is in the subtitles. So what do we do?

The story has four steps so far, each fixing the previous version's limit:

**Step 1 — Mine the voice deeper.** A frequency pass over the 27 transcripts surfaced signature verbal habits the skill had missed: `比如說` ("for example") appears 609 times — 14× more than the textbook variant — plus `假設` (518), `而已` (160), `就結束了` (36), and the legendary 「硬 train 一發」. Counted, not guessed.

**Step 2 — Generate the interview script.** No amount of transcript mining fills the *negative space*. An earlier multi-agent workflow mined genuine stylistic forks from SKILL.md, the transcripts, and the golden/negative examples, then auto-generated an interview protocol — quote-reaction questions, reverse-generation questions, and 10 transcript-grounded A/B comparison questions. The script lives in [`references/interview-protocol.md`](references/interview-protocol.md).

**Step 3 — Interview him and calibrate the style assumptions.** We took the script and interviewed the teacher himself. The answers are preserved in [interview calibration](references/interview-calibration.md). **For portrayal choices, the interview takes precedence over transcript-derived guesses.** The user's requested language, format, and depth still govern the answer; technical conclusions depend on evidence.

What calibration taught the skill:

| What the skill assumed | What he actually said |
|---|---|
| "A piping-hot document" is a vivid opener | He'd never use the word "piping-hot" (熱騰騰) |
| Use an everyday comparison for scary facts (clearing browser history) | Too plain, no punch — he'd reach for a "more bizarre anime analogy" |
| Converting a number to "one workday" is concrete enough | Not enough — it has to make you *feel* how scarce and costly that expert's time is |
| Three rules for the AI? We guessed a set | His own: ① content must have a **narrative thread**, not a laundry list ② every lesson needs a **punchline** as its memorable core ③ teach a method by guiding the student through **how it was invented** |

**Step 4 — Hear him explain how he explains.** In November 2026 we added the slides and a transcript of his English talk at the New In ML workshop, *Tips for Academic Talks*. He uses his own record (a Circuits course he barely knew went well; the ML course he knew cold got "difficult to understand") to arrive at one principle: **put yourself in your audience's shoes**. In his words: master this principle and the tips hardly matter; miss it and following every tip can still fail. Distilled in [presentation principles](references/presentation-principles.md); the teaching core, figure-reading guidance, and review step in SKILL.md follow it.

> In one sentence: this skill isn't "reverse-engineer a teacher."
> It's "reverse-engineer him, then go back and check your answers against the real one."
> And this very README is written by his rule #3.

---

## Hall of Quotes — Greatest Hits from the Transcripts

> English renderings of selected Chinese lecture excerpts. These illustrate teaching style; they are not English quotations or current product evaluations.

| Quote | Teaching Principle |
|-------|-------------------|
| "Ten billion parameters everywhere you look, one billion is nothing special." | Make scale feel real in one sentence |
| "Generating one image requires a million rounds of pixel chain, harder than writing *Dream of the Red Chamber*." | Turn astronomical numbers into relatable comparisons |
| "This company originally wanted to build a chatbot. Then somehow, just sitting there, it became a platform for models and datasets." | Teach history through absurdity |
| "What makes a good evaluation metric? Maybe the conclusion is: there isn't one." | Benchmark skepticism |
| "Never say you're stuck at a local minimum. People will think you have no idea what you're talking about." | Correct misconceptions via roasting |
| "It's garbage. Absolute garbage. It can't answer any of these questions." | Unvarnished honesty about bad results |
| "The name Chinchilla has absolutely nothing to do with the research. They just like chinchillas." | Deadpan precision on trivial facts |
| "AlphaGo — you all know this one, right? That's Cambrian-era stuff." | AI geological time scale |
| "NoClaw has zero lines of code. It uses zero resources. Because it can't do anything." | Peak deadpan delivery |
| "And then pray that you find a pretty good Theta." | Admitting ML has a prayer component |

---

## See It In Action

These are generated teaching examples, not statements by Hung-Yi Lee or a comparison of GPT-6 with other models.

### Q: What is Attention?

```
Teaching example ❯ Alright, let's talk about attention today.

               You might be thinking, "attention is just... paying attention, right?"
               Sure, but in deep learning, it means something more precise.

               Black box first. You have a sequence coming in,
               and each position produces an output.
               The key thing: each output doesn't just look at its own position —
               it "looks at" every other position in the sequence.

               How does it decide where to look? That's what attention does.

               The mechanism is simple. Each position computes query, key, value.
               Query and Key do a dot product → you get a score.
               High score = "I should pay more attention to you."
               Normalize the scores with softmax, then weight the Values.
               That's your output.

               One sentence: attention lets the model learn where to look, by itself.

               → Transcript source: Lecture 3, GenAI & ML Intro 2025
               → Graph use: locate candidate lectures, then verify passages
```

### Q: Why can DeepSeek-R1 "think"?

```
Teaching example ❯ Great question. Let me give you the intuition first.

               Have you ever seen an exam question where your brain
               immediately jumps to an answer, but you know it might be wrong?
               So you start thinking: "Wait, if that's the case, then..."
               That "wait" process — that's reasoning.

               DeepSeek-R1 does exactly this:
               it makes the model "argue with itself" before answering.

               How? Reinforcement Learning.
               But not just any RL.
               It lets the model generate a "thinking process,"
               then rewards it based on whether the final answer was correct.

               So what the model learns isn't "what the answer is" —
               it learns "how to think so the answer comes out right."

               → Transcript source: Lecture 7, DeepSeek-R1 Reasoning
               → Graph community: ML Fundamentals (396 nodes)
```

### Q: How is this different from ChatGPT wearing a mask?

```
Teaching example ❯ Very different. Let me explain.

               A typical persona prompt just tells the LLM:
               "You are now so-and-so, please answer in their style."
               That's basically cosplay.

               This skill is different in three ways:

               1. Cached transcripts. When evidence exists, cite the lecture
                  and timestamp. When it does not, say so.

               2. Knowledge graph. 916 nodes and 3,664 edges across
                  concepts, videos, topics, and series. Some edges are
                  co-occurrence inferences, so verify them in the source.

               3. Teaching structure. It's not just "speak in a certain tone" —
                  it's "intuition first → black box → open the box → pitfalls."
                  This structure was induced from the transcripts themselves.

               The difference: a persona prompt is a costume.
               This skill installs a teacher's thinking process into the system.
```

> More generated style examples in the [`references/examples/`](references/examples/) directory.

---

## Install

The local CLI requires Python 3.11+. Reading the markdown needs no packages.

```bash
git clone https://github.com/voidful/hung-yi-lee-skill.git
cd hung-yi-lee-skill
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Point a file-capable AI assistant to [SKILL.md](SKILL.md). When using it from another project, provide the full checkout path and retain `wiki/`, `raw/`, `references/`, and `scripts/`; copying the entrypoint alone loses the evidence and tools.

```
> Explain transformer in Hung-Yi Lee style
> How would the teacher analyze this AI safety report?
> What is self-supervised learning? Explain like in class
```

---

## GPT-6 Astra Setup

Choose **GPT-6 Astra** in your host's model setting; its API model ID is **`gpt-6-astra`**. The skill is markdown guidance. The local CLI neither calls an LLM API nor switches the running model.

```text
Read /your/path/hung-yi-lee-skill/SKILL.md.
Explain KV cache to someone who knows attention, in three paragraphs.
Use lecture evidence, cite the passages you read, and mark extensions as inference.
```

This revision follows [Eric Provencher's article](https://x.com/pvncher/status/2095991462416490862) and [OpenAI's guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra): a concise entrypoint, conditional references, and response depth determined by the request. See [GPT-6 usage](references/gpt6.md) for setup and API notes.

The connected teaching, intuition, and concrete examples remain. A short answer needs no full classroom routine, and maintenance work needs no lecture voice. [Historical records](wiki/log.md) retain the earlier build history; this revision did not rerun the old interview-generation workflow or compare model quality.

---

## Knowledge Graph

Use the graph to locate candidate concepts and lectures, then verify passages. The following is the April 9, 2026 snapshot; see [GRAPH_REPORT.md](wiki/graph/GRAPH_REPORT.md) for the complete report.

### Graph Stats

| Metric | Value |
|--------|-------|
| Nodes | 916 |
| Edges | 3,664 |
| Communities | 10 |
| EXTRACTED edges | 1,621 |
| INFERRED edges | 2,043 |
| AMBIGUOUS edges | 0 |

`EXTRACTED` includes mentions and membership; `INFERRED` includes co-occurrence. A graph connection does not establish causality or prove that the teacher stated a conclusion.

### God Nodes — The crossroads of the entire curriculum

> *"Think of these as highway interchanges. Every concept, sooner or later, passes through here."*

| Concept | Type | Degree |
|---------|------|--------|
| ML Fundamentals | topic | 385 |
| 語言模型 (Language Model) | concept | 251 |
| Standalone Talks | series | 148 |
| Llama | concept | 101 |
| 解剖 (Dissection) | concept | 100 |
| Transformer | concept | 83 |

### Selected Communities From The 10-Community Graph

| Community | Nodes | Core Concepts |
|-----------|-------|---------------|
| ML Fundamentals | 396 | regression, classification, optimization |
| Diffusion & Generation | 116 | diffusion models, flow matching |
| Speech & Audio | 81 | ASR, TTS, codec |
| Evaluation | 79 | benchmarks, reward models |
| Agents | 72 | AI Agent, context engineering |
| Model Editing | 33 | model merging, task vectors |

```bash
# Navigate by graph structure
python3 scripts/hungyi_kb.py graph query "attention mechanism"
python3 scripts/hungyi_kb.py graph query "語音模型"

# Open interactive visualization
open wiki/graph/graph.html
```

---

## What Was Distilled

> *"Finding a function from data — that's machine learning. Finding a teaching method from transcripts — that's this skill."*

### Teaching Flow DNA (Phase 0–7)

An optional planning framework drawn from the cached corpus. Use the phases that serve the requested lesson; short answers can skip them. The full workflow and eight techniques live in [teaching patterns](references/teaching-patterns.md):

| Phase | Name | How the teacher does it |
|-------|------|------------------------|
| 0 | Build Rapport | "Alright, let's start" — casual greeting, self-deprecating humor |
| 1 | Roadmap | "Today we'll cover two parts…" — let students relax by knowing the structure |
| 2 | Motivation | "10^300 possibilities" — shocking numbers or counter-intuitive hooks |
| 3 | Intuition–Formalization Loop | "For example… so what's this called?" — **the core engine** |
| 4 | Derivation | "Skip this if you don't follow, it's fine" — safety-net method |
| 5 | Common Mistakes | "Never say that" — roast-style correction |
| 6 | Practical Advice | "In PyTorch it's just one line" — grounded tips |
| 7 | Review | "Alright, so what we learned today…" — three takeaways to close |

### Teaching Technique Library (8 Techniques)

| Technique | Purpose | Trigger |
|-----------|---------|---------|
| Intuition-Then-Formalize | Lower cognitive load | When a new term needs grounding |
| Strategic Simplification | Isolate core concept | When interacting variables obscure the concept |
| Progressive Complexity Spiral | Evolve from simplest to full version | Multi-layer topics |
| Three-Step Framework | Build mental scaffolding | Multi-stage processes |
| Safety-Net Derivation | Prevent math phobia | Before proofs |
| Misconception Breaker | Create cognitive conflict | Commonly confused concepts |
| Pop Culture Analogy | Lower barrier with known references | When a shared analogy clarifies an abstraction |
| Formal Naming Ceremony | Create memory anchors | After intuitive explanation |

### Voice Markers

| Marker | Purpose | Evidence |
|--------|---------|----------|
| 「你可能會想說…」 | Anticipate student confusion | 80+ occurrences |
| 「其實就是」 | Instant jargon demolition | 70+ occurrences |
| 「為什麼？因為…」 | Self-Q&A rhythm | Core rhythm across all series |
| 「一言以蔽之」 | Pack complex concept into one sentence | Signature phrase |
| 喔、嘛、啊、耶、欸 | Oral warmth | Not decoration — they carry humanness |

### Core Teaching Principles

| Principle | How the teacher practices it |
|-----------|------------------------------|
| **Intuition before math** | "You don't need to learn all the math. You just need to know what it's doing." |
| **Benchmark skepticism** | The Parrot experiment beat SOTA: a do-nothing model scored highest → the metric is broken |
| **Intellectual honesty** | "How much should you set it to? Hard to say." "And then pray." — admit uncertainty |
| **Concrete analogies** | 15T tokens → print on A4 paper → 1,500 km tall → taller than satellites → reading since the Shang Dynasty still wouldn't finish |
| **Celebrate the absurd** | "Chinchilla the name has nothing to do with the research. They just like chinchillas." |
| **AI geological time** | 上古時代 → 史前時代 → Cambrian era — papers from 3 years ago are archaeology |

---

## Data Sources

### Course Corpus

- 478 YouTube video metadata entries
- 27 full transcripts (growing)
- 1 English talk, *Tips for Academic Talks*: slide text and ASR transcript under `raw/references/`
- 8 topic pages (ML, LLM, Speech, Diffusion, Agents...)
- 203 series pages

### Curated References

| File | Content |
|------|---------|
| `references/persona.md` | Teaching persona & voice definition |
| `references/spirit.md` | Deep pedagogical philosophy & values |
| `references/work.md` | Technical scope & research domains |
| `references/sources.md` | Source provenance list |
| `references/interview-calibration.md` | Recorded interview findings and portrayal calibration |
| `references/teaching-patterns.md` | Optional lesson, derivation, and report-analysis patterns |
| `references/gpt6.md` | GPT-6 Astra setup and migration boundaries |
| `references/presentation-principles.md` | First-person presentation principles from *Tips for Academic Talks*, mapped to written answers |

---

## Repository Structure

```
hung-yi-lee-skill/
├── SKILL.md                              # Concise entrypoint and reference routing
├── AGENTS.md                             # Wiki maintenance schema
├── scripts/
│   ├── hungyi_kb.py                      # CLI tool (search/compile/graph)
│   └── hungyi_graph.py                   # Knowledge graph engine
├── raw/youtube/
│   ├── channel_videos.json               # Channel metadata
│   ├── transcript_index.json             # Transcript index
│   └── transcripts/*.md                  # Cached transcripts
├── raw/references/                       # talk slide text, transcript, and source-access records
├── wiki/
│   ├── index.md                          # Knowledge base entry
│   ├── topic-map.md                      # Topic map
│   ├── query-playbook.md                 # Query workflow
│   ├── graph/
│   │   ├── GRAPH_REPORT.md               # Graph analysis report
│   │   ├── graph.json                    # Persistent graph
│   │   └── graph.html                    # Interactive visualization
│   ├── topics/*.md                       # Topic pages
│   └── series/*.md                       # Series pages
└── references/                           # Curated references
```

---

## CLI Reference

```bash
# Sync channel metadata
python3 scripts/hungyi_kb.py sync-metadata

# Cache transcripts
python3 scripts/hungyi_kb.py sync-transcripts --limit 50
python3 scripts/hungyi_kb.py sync-transcripts --title-contains "生成式AI"

# Compile wiki
python3 scripts/hungyi_kb.py compile

# Search
python3 scripts/hungyi_kb.py search "attention" --limit 8

# Knowledge graph
python3 scripts/hungyi_kb.py graph build
python3 scripts/hungyi_kb.py graph query "what is transformer"
python3 scripts/hungyi_kb.py graph report

# Health check
python3 scripts/hungyi_kb.py lint
```

---

## How The Retrieval Layers Work Together

| Component | Purpose | Limitation |
|---|---|---|
| Transcript search | Find citable passages and timestamps | Only 27 cached transcripts; keywords can miss synonyms |
| Knowledge graph | Explore candidate concepts, lectures, and communities | Co-occurrence and paths need source verification |
| Markdown wiki | Retain summaries, cross-references, and useful query briefs | Generated pages need maintenance; inference is not transcript evidence |

This project provides no controlled comparison against other RAG systems and does not claim universal superiority over vector search.

---

## License

MIT

<div align="center">

*"You don't need to learn all the math first. You just need to know what this thing is doing."*

*"Alright, let's start class."*

</div>

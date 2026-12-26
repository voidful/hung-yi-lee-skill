**English** | [繁體中文](./README.md)

# Hung-Yi Lee.skill

<div align="center">

<img src="./assets/hung-yi-lee.png" alt="Hung-Yi Lee" width="240" style="border-radius: 12px;" />

<sub>Inspired by Hung-Yi Lee's teaching style (his own authorized phrasing). This skill imitates the teaching method; it does not impersonate the person.</sub>

<br><br>

> *"A language model, in one sentence, is an AI that plays word chain."*

<br>

**Connected AI teaching, built from lecture evidence and recorded interview calibration.**

Current usage and maintenance guidance targets **GPT-6.3 Astra** (`gpt-6.3-astra`).

The skill instructions, main documentation, and default answers use **Traditional Chinese**. Technical terms, model IDs, and code retain their original forms; explicitly request another language when needed.

<br>

The December 15, 2026 snapshot indexes 482 public videos, with 45 cached Chinese transcripts and 85,069 timestamped segments.<br>
The other 437 videos are searchable by metadata. [Check coverage](wiki/coverage.md)

[Spring 2026 lecture guide](wiki/ml-2026.md) · [Recent research](references/work.md#近期研究選讀) · [Interview calibration](references/interview-calibration.md)

[See It In Action](#see-it-in-action) · [How This Skill Grew Up](#how-this-skill-grew-up) · [Install](#install) · [Model Setup](#model-setup) · [Knowledge Graph](#knowledge-graph) · [What Was Distilled](#what-was-distilled)

</div>

**Find a passage offline** from the repository root with Python 3.11 or later. The search uses the included course index and transcripts.

```bash
python3 scripts/hungyi_kb.py search "self-attention" --limit 2
```

Follow the link below `passage` to play from the start of the excerpt. Verify the video before citing it, especially for title-only matches.

---

## How This Skill Grew Up

> The teacher gave us a rule: never teach a method by stating the method — let people see *how the idea was invented*.
> So here's the story of this repo, told by that same rule.

The obvious first version of "an AI that teaches like a certain professor" is: feed in his subtitles. That's exactly what v1 did — we scraped transcripts and distilled the teaching structure, the voice markers, the knowledge graph.

But that approach has a limit you don't see at first: **transcripts are survivorship bias.** They only keep what was said on camera. *Why* he preps a lecture a certain way, which jokes he tried and threw away, what he deliberately won't say — none of that is in the subtitles. So what do we do?

The story has four steps so far, each fixing the previous version's limit:

**Step 1 — Study the language of the lectures.** In the original 27 transcripts, `比如說` (“for example”) occurred 609 times, about 14 times as often as `舉例來說`. In the expanded sample of 45 transcripts, the counts are 931 and 81, a ratio of about 11.5 to 1. These [counts](wiki/teaching-style.md) describe the sample. They do not set a quota for answers.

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

These AI-written examples illustrate the teaching approach. Follow the links to check the original lectures.

### Q: How can copying get a high score on a paraphrasing test?

Ask two students to rephrase “Meet me at the library at three this afternoon.” One copies it. The other changes “three” to “four.” Requiring one word to change rules out the first answer. The second passes, and now you wait an extra hour.

Suppose the reference answer is “Join me at the library at three this afternoon.” A grader that rewards matching sequences of words could give the copy a high score. Almost the entire sentence matches. The Parrot system in [Lee's lecture on evaluation](https://www.youtube.com/watch?v=dWQVY_h0YXU&t=1178s) did well on one dataset simply by copying the input.

**Before you test the model, test the grading rule with answers you know should fail.** A paraphrase should change the wording and keep the meaning. What if the assignment is to fix typos? Copying a sentence that has no errors now deserves full credit.

The skill first simulates what readers with different backgrounds would tell a classmate, then gives them a fresh example. If all they remember is that a score can be misleading, the article needs to show them which answers to test first. [Follow the draft through revision and a proposed experiment](references/examples/parrot.md).

### Q: If reflection improves accuracy, why might I skip it?

Your model spends extra compute checking its answers and gets more questions right. What if you spent the same budget on more answers and took a majority vote? In [Lee's lecture on self-correction](https://www.youtube.com/watch?v=m3i2mk5hs8U&t=3542s), the horizontal axis changes from the number of answers to the compute budget. With limited compute, voting usually came out ahead in that experiment. Now you know which comparison to ask for when someone proposes a new reflection method. [Follow the shift from reading the graph to changing the experiment](references/teaching-patterns.md#從看懂結果到改變做法).

### Q: I edited SKILL.md. Did the model learn?

Suppose you ask an AI to make a teaching video. The text is too small, so you ask for bigger letters. It fixes the video. Will it remember tomorrow?

If you write the preference into `SKILL.md`, the assistant can check its notes next time. It can improve even with frozen weights. To measure how much the note helps, keep the model fixed and try several new tasks with and without the instruction. Compare how often the result meets your requirement.

The video example comes from [Harness Engineering at 01:08:45](https://www.youtube.com/watch?v=R6fZR_9kmIw&t=4125s). [Self-Improving AI, Part 1 at 00:09:30](https://www.youtube.com/watch?v=s06mSAGN4gM&t=570s) explains parameter updates. The proposed comparison is a teaching extension.

### Q: What is Attention?

```
Teaching example ❯ Alright, let's talk about attention today.

               You might be thinking, "attention is just... paying attention, right?"
               Sure, but in deep learning, it means something more precise.

               Black box first. You have a sequence coming in,
               and each position produces an output.
               Each position can use information from other visible positions.
               In causal language modeling, it cannot peek at future tokens.

               How does it decide where to look? That's what attention does.

               In scaled dot-product attention, each position produces a query,
               a key and a value. Take the dot product of the query with each key
               and divide by the square root of the key dimension.
               Mask out hidden positions and apply softmax. The weighted sum of
               the values gives the output of this head.

               In short, attention lets the model learn where to look.
```

See Lecture 3 on [queries and keys](https://www.youtube.com/watch?v=8iFvM7WUUs8&t=3634s) and [weighting the values](https://www.youtube.com/watch?v=8iFvM7WUUs8&t=4072s).

### Q: Why can DeepSeek-R1 "think"?

```
Teaching example ❯ Great question. Let me give you the intuition first.

               Have you ever seen an exam question where your brain
               immediately jumps to an answer, but you know it might be wrong?
               So you start thinking: "Wait, if that's the case, then..."
               That "wait" process — that's reasoning.

               Take DeepSeek-R1-Zero. The model tries a solution.
               Reinforcement learning uses rewards for the final answer
               and its format to adjust the model.
               Even without step-by-step demonstrations, the model can
               discover strategies that get the right answer more often.
               But does a correct answer guarantee every step was sound?
```

See [Lecture 7 on DeepSeek-R1, 00:55:19–00:57:55](https://www.youtube.com/watch?v=bJFtcwLSNxI&t=3319s).

### Q: How is this different from ChatGPT wearing a mask?

```
Teaching example ❯ Very different. Let me explain.

               A typical persona prompt just tells the LLM:
               "You are now so-and-so, please answer in their style."
               That's basically cosplay.

               This skill is different in three ways:

               1. Cached transcripts. When evidence exists, cite the lecture
                  and timestamp. When it does not, say so.

               2. A graph connects concepts, videos, topics and series.
                  Some edges represent co-occurrence. Check the source
                  before drawing a conclusion.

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
> Rewrite this abstract for both first-year students and researchers. Keep the key numbers.
> Which finding challenges a reasonable expectation? What test could change our explanation?
```

---

## Model Setup

For research and cross-checking sources, the examples use **GPT-6.3 Astra** (`gpt-6.3-astra`). Choose an available model in the host tool. The local CLI does not switch models or call an LLM API.

```text
Read /your/path/hung-yi-lee-skill/SKILL.md.
Explain KV cache to someone who knows attention, in three paragraphs.
Use lecture evidence, cite the passages you read, and mark extensions as inference.
```

The [model setup notes](references/gpt6.md) cover audio and video evidence, reasoning effort, and migration from earlier configurations. They follow [OpenAI’s GPT-6.3 guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra). Earlier work retains its original attribution in the [maintenance log](wiki/log.md). This update included no new interview or model-quality comparison.

---

## Knowledge Graph

The December 15, 2026 rebuild separates Chinese concepts that previously shared the same identifier. The counts reflect both this correction and the expanded corpus. See the [full graph report](wiki/graph/GRAPH_REPORT.md).

### Graph Stats

| Metric | Value |
|--------|-------|
| Nodes | 980 |
| Edges | 4,885 |
| Communities | 9 |
| EXTRACTED edges | 2,021 |
| INFERRED edges | 2,864 |
| AMBIGUOUS edges | 0 |

`EXTRACTED` includes mentions and membership. `INFERRED` includes co-occurrence. Verify a claim in the underlying source before attributing it to the lecturer.

### From concept to passage

A query for `Self-Improving` also searches for 自我成長 and finds both lectures. 語音辨識 (speech recognition) and 語音合成 (speech synthesis) start from distinct concepts. Follow the timestamps in the transcript results to check the context.

```bash
# Navigate by graph structure
python3 scripts/hungyi_kb.py graph query "Self-Improving"
python3 scripts/hungyi_kb.py search "自我成長" --limit 2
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

- 482 public videos and 45 cached Chinese transcripts (44 tagged `zh-TW`, 1 tagged `zh`)
- [Four spring 2026 lectures](wiki/ml-2026.md) with video timestamps and slide references
- [Recent research](references/work.md#近期研究選讀) on AdaSearch, Model Interruption Bench, IRIS-Embed and Crossfeed, including versions and evaluation limits
- 1 English talk, *Tips for Academic Talks*: slide text and ASR transcript under `raw/references/`
- 8 topic pages (ML, LLM, Speech, Diffusion, Agents...)
- 205 series pages

### Curated References

| File | Content |
|------|---------|
| `references/persona.md` | Teaching persona & voice definition |
| `references/spirit.md` | Deep pedagogical philosophy & values |
| `references/work.md` | Technical scope & research domains |
| `references/sources.md` | Source provenance list |
| `references/interview-calibration.md` | Recorded interview findings and portrayal calibration |
| [Teaching patterns](references/teaching-patterns.md) | Lessons, derivations, [reader simulations](references/teaching-patterns.md#試讀與修稿) and [research mentoring](references/teaching-patterns.md#研究指導) |
| `references/gpt6.md` | GPT-6.3 Astra setup and migration boundaries |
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
| Transcript search | Find citable passages and timestamps | Limited to cached subtitles and the available search terms |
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

# Knowledge Graph Report

Generated: `2026-12-15T18:05:07+00:00`

## Corpus

- Files processed: `499`
- Transcripts with graph coverage: `45`
- Metadata-only videos: `437`
- Topic pages: `8`
- Reference docs: `9`

## Graph Stats

- Nodes: `980`
- Edges: `4885`
- Communities: `9`
- EXTRACTED edges: `2021`
- INFERRED edges: `2864`
- AMBIGUOUS edges: `0`

## God Nodes

Highest-degree concepts — what everything connects through.

1. **Ml Fundamentals** (topic) — degree 388
2. **機器學習** (concept) — degree 266
3. **語言模型** (concept) — degree 219
4. **Standalone Talks** (series) — degree 149
5. **Claude** (concept) — degree 133
6. **Llama** (concept) — degree 126
7. **Transformer** (concept) — degree 119
8. **Gemini** (concept) — degree 113
9. **Language Model** (concept) — degree 106
10. **Fine-tune** (concept) — degree 97

## Communities

- **Ml Fundamentals** — 450 nodes
- **Diffusion And Generation** — 114 nodes
- **Model Editing And Merging** — 110 nodes
- **Speech And Audio** — 82 nodes
- **機器學習2021** — 70 nodes
- **[ML 2021 (English version)] Lecture 17** — 62 nodes
- **Agents And Context** — 41 nodes
- **來源記錄** — 26 nodes
- **Evaluation And Benchmarks** — 25 nodes

## Surprising Connections

Edges that cross community boundaries — the non-obvious links.

1. **解剖小龍蝦 — 以 OpenClaw 為例介紹 AI Agent 的運作原理** (video) ↔ **Claude** (concept) — mentions [EXTRACTED]
2. **解剖小龍蝦 — 以 OpenClaw 為例介紹 AI Agent 的運作原理** (video) ↔ **語言模型** (concept) — mentions [EXTRACTED]
3. **Claude** (concept) ↔ **AI Agent (3/3): AI Agent 對於工作帶來的衝擊 - 以學術研究為例** (video) — mentions [EXTRACTED]
4. **Claude** (concept) ↔ **【生成式人工智慧與機器學習導論2025】第 2 講：上下文工程 (Context Engineering) — AI Agent 背後的關鍵技術** (video) — mentions [EXTRACTED]
5. **語言模型** (concept) ↔ **【生成式人工智慧與機器學習導論2025】第 10 講：語音語言模型發展史 (本課程前段內容為歷史回顧，2025 年的技術從 1:42:00 開始)** (video) — mentions [EXTRACTED]
6. **語言模型** (concept) ↔ **GPT-4o 背後可能的語音技術猜測** (video) — mentions [EXTRACTED]
7. **語言模型** (concept) ↔ **【生成式AI時代下的機器學習(2025)】第一講：一堂課搞懂生成式人工智慧的技術突破與未來發展** (video) — mentions [EXTRACTED]
8. **語言模型** (concept) ↔ **Harness Engineering：有時候語言模型不是不夠聰明，只是沒有人類好好引導** (video) — mentions [EXTRACTED]
9. **語言模型** (concept) ↔ **【生成式人工智慧與機器學習導論2025】第 7 講：大型語言模型的學習歷程** (video) — mentions [EXTRACTED]
10. **語言模型** (concept) ↔ **AI 要跨越盧比孔河了嗎？自我成長的 AI 離我們多遠 (下集)** (video) — mentions [EXTRACTED]

## Suggested Questions

Questions the graph is uniquely positioned to answer:

- 「Ml Fundamentals」在李宏毅的課程中扮演什麼角色？為什麼這麼多概念都跟它有關？
- 「Ml Fundamentals」和「機器學習」之間是什麼關係？
- 為什麼「解剖小龍蝦 — 以 OpenClaw 為例介紹 AI Agent 的運作原理」和「Claude」會有關聯？
- 為什麼「解剖小龍蝦 — 以 OpenClaw 為例介紹 AI Agent 的運作原理」和「語言模型」會有關聯？
- 「Agents And Context」和「Model Editing And Merging」這兩個主題群之間有什麼交集？

## How To Use This Graph

```bash
python3 scripts/hungyi_kb.py graph query "attention mechanism"
python3 scripts/hungyi_kb.py graph query "語音模型"
python3 scripts/hungyi_kb.py graph report
```

Open `wiki/graph/graph.html` in any browser for interactive exploration.

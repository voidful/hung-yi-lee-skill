# 來源記錄

## 演講〈Tips for Academic Talks〉：2026-11-02

- 使用者於 2026-11-02 提供 `presentation (v10).pptx`（46 頁）與錄影 `Unknown.mp4`（30 分 31 秒，1280×720，英文）。講題 "My road of becoming an ML YouTuber: Tips for Academic Talks"，講者自述場合為 New In ML workshop；投影片備註提到這是他第二次參加 NeurIPS，年份未另行查證。
- 投影片以 Python 標準函式庫解析 OOXML，抽出文字、表格、SmartArt 與講者備註，存為[投影片文字](../raw/references/2026-11-02-tips-for-academic-talks-slides.md)。錄影以 ffmpeg 抽出 16 kHz 單聲道音訊，用 faster-whisper（`large-v3-turbo`，CPU int8）轉錄，存為[錄影轉錄](../raw/references/2026-11-02-tips-for-academic-talks-transcript.md)；存取記錄見 [raw/references/2026-11-02-tips-for-academic-talks.json](../raw/references/2026-11-02-tips-for-academic-talks.json)。
- 影片與投影片原檔未收入倉庫。整理結果見[演講與講解原則](presentation-principles.md)；這是本人親述的講解原則，不是課程逐字稿，不經由 `sync-transcripts` 管理，也不影響知識圖譜。

## GPT-6 Astra 工作流程修訂：2026-09-07

- [Eric Provencher：Rethinking skills and prompts for GPT-6 Astra](https://x.com/pvncher/status/2095991462416490862)，發布於 2026-09-04，於 2026-09-07 讀取原文。用於精簡入口描述、按需載入參考資料，以及移除僵硬的教學流程。
- [OpenAI：Using GPT-6 Astra](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra)，於 2026-09-07 讀取。用於 [GPT-6 使用說明](gpt6.md)中的模型 ID 與遷移注意事項。
- [來源存取記錄](../raw/references/2026-09-07-gpt6-guidance.json)。這些是工作流程參考，不是課程來源，也不證明早期產物使用了 GPT-6。

本 skill 於 2026-04-08 初次整理，並於同日升級為知識庫工作流程。

## 結構參考

- [titanwings/colleague-skill](https://github.com/titanwings/colleague-skill)：參考其工作能力與教學語氣分開組織的想法。

## YouTube 頻道

- [李宏毅 YouTube 頻道](https://www.youtube.com/channel/UC2ggjtuuWvxrHHHiaDH1dlQ)

## 抽樣字幕語料

以下影片的字幕於 2026-04-08 直接取得。日期沿用當時記錄：

- 2025-09-15：[【生成式人工智慧與機器學習導論2025】第１講：一堂課搞懂生成式人工智慧的原理](https://www.youtube.com/watch?v=TigfpYPJk1s)
- 2025-09-28：[【生成式人工智慧與機器學習導論2025】第3講：解剖大型語言模型](https://www.youtube.com/watch?v=8iFvM7WUUs8)
- 2025-12-22：[【生成式人工智慧與機器學習導論2025】第 10 講：語音語言模型發展史](https://www.youtube.com/watch?v=CbIPjrOj2Tc)
- 2026-03-15：[AI Agent (1/3)：核心技術 Context Engineering 基本概念解說](https://www.youtube.com/watch?v=urwDLyNa9FU)

從這批樣本觀察到：

- 開場經常先交代路線圖。
- 反覆使用「今天」「接下來」「所以」「但是」「為什麼」。
- 先建立直覺，再深入機制。
- 經常討論限制、benchmark 與未解問題。

## Scholar 資料

- [Hung-yi Lee 的 Google Scholar](https://scholar.google.com/citations?user=DxLO11IAAAAJ&hl=en)
- 2026-04-08 記錄：任職國立臺灣大學，研究興趣包括深度學習、口語理解與語音處理。

## 當時資料中的代表論文

原題保留英文，便於查找：

- `SUPERB: Speech Processing Universal Performance Benchmark`（2021）
- `Temporal Pattern Attention for Multivariate Time Series Forecasting`（2019）
- `Can Large Language Models Be an Alternative to Human Evaluations?`（2023）
- `Self-supervised Speech Representation Learning: A Review`（2022）
- `Mockingjay: Unsupervised Speech Representation Learning with Deep Bidirectional Transformer Encoders`（2020）
- `TERA: Self-Supervised Learning of Transformer Encoder Representation for Speech`（2021）
- `One-shot Voice Conversion by Separating Speaker and Content Representations with Instance Normalization`（2019）
- `LAMOL: Language Modeling for Lifelong Language Learning`（2019）
- `DistilHuBERT: Speech Representation Learning by Layer-wise Distillation of Hidden-unit BERT`（2022）
- `Audio Word2Vec: Unsupervised Learning of Audio Segment Representations Using Sequence-to-sequence Autoencoder`（2016）

## 使用者提供的材料

初始草稿強調：

- colleague-skill 的雙軌結構。
- 機器學習的三步驟框架。
- 先看黑盒子，再講內部機制。
- 較強的角色扮演語氣。

本 skill 保留有用的結構；逐字稿沒有支持的誇張模仿，則降低強度。

## Karpathy 式知識庫流程

使用者要求採用 Andrej Karpathy 描述的知識管理模式：

- `raw/` 保存來源與逐字稿快取。
- `wiki/` 保存編譯後的 Markdown 索引與地圖。
- 腳本逐步維護來源與整理層。
- 查詢產物可寫回 Markdown 摘要。

本倉庫以 `scripts/hungyi_kb.py` 支援這套流程。

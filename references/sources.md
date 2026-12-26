# 來源記錄

## 2026-12-15 核對

- [頻道影片](https://www.youtube.com/channel/UC2ggjtuuWvxrHHHiaDH1dlQ/videos)以 `zh-TW` 讀取標題，按影片 ID 比對 4 月快照。原 478 支均保留，新增 4 支，另補 14 份舊片字幕。現有 45 份逐字稿，抓取狀態見[涵蓋範圍](../wiki/coverage.md)。同步日僅表示何時查詢頻道。
- [臺大 2026 春季機器學習課表](https://speech.ee.ntu.edu.tw/~hylee/ml/2026-spring.php)列出四堂新課的投影片與錄影。[課程導讀](../wiki/ml-2026.md)附字幕時間和投影片頁碼，[核對記錄](../raw/references/2026-12-15-ml-2026.json)保存檔案雜湊。
- [近期研究選讀](work.md#近期研究選讀)整理兩篇 EMNLP 2026 論文與兩篇 11 月預印本。見[論文版本與實驗條件](../raw/references/2026-12-15-research.json)。
- [OpenAI 模型目錄](https://developers.openai.com/api/docs/models)與[GPT-6.3 遷移指南](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra)用於[模型設定](gpt6.md)。另見[模型文件存取記錄](../raw/references/2026-12-15-model-guidance.json)。此處的模型選擇屬於倉庫維護決定。

## 演講〈Tips for Academic Talks〉：2026-11-02

- 使用者於 2026-11-02 提供 `presentation (v10).pptx`（46 頁）與錄影 `Unknown.mp4`（30 分 31 秒，1280×720，英文）。講題 "My road of becoming an ML YouTuber: Tips for Academic Talks"，講者自述場合為 New In ML workshop；投影片備註提到這是他第二次參加 NeurIPS，年份未另行查證。
- 投影片以 Python 標準函式庫解析 OOXML，抽出文字、表格、SmartArt 與講者備註，存為[投影片文字](../raw/references/2026-11-02-tips-for-academic-talks-slides.md)。錄影以 ffmpeg 抽出 16 kHz 單聲道音訊，用 faster-whisper（`large-v3-turbo`，CPU int8）轉錄，存為[錄影轉錄](../raw/references/2026-11-02-tips-for-academic-talks-transcript.md)；存取記錄見 [raw/references/2026-11-02-tips-for-academic-talks.json](../raw/references/2026-11-02-tips-for-academic-talks.json)。
- 影片與投影片原檔未收入倉庫。整理結果見[演講與講解原則](presentation-principles.md)；這是本人親述的講解原則，不是課程逐字稿，不經由 `sync-transcripts` 管理，也不影響知識圖譜。

## GPT-6 Astra 工作流程修訂：2026-09-07

- [Eric Provencher：Rethinking skills and prompts for GPT-6 Astra](https://x.com/pvncher/status/2095991462416490862)，發布於 2026-09-04，於 2026-09-07 讀取原文。用於精簡入口描述、按需載入參考資料，以及移除僵硬的教學流程。
- [OpenAI：Using GPT-6 Astra](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra)，於 2026-09-07 讀取，供當時的模型設定與遷移說明使用。
- [來源存取記錄](../raw/references/2026-09-07-gpt6-guidance.json)。這些是工作流程參考，不是課程來源，也不證明早期產物使用了 GPT-6。

本 skill 於 2026-04-08 初次整理，並於同日升級為知識庫工作流程。

## 結構參考

- [titanwings/colleague-skill](https://github.com/titanwings/colleague-skill)：參考其工作能力與教學語氣分開組織的想法。

2026-12-26（UTC）核對以下三個專案的做法，用在[試讀與修稿](teaching-patterns.md#試讀與修稿)和[研究指導](teaching-patterns.md#研究指導)。它們提供流程設計的參考。老師本人的想法另以[演講](presentation-principles.md)、[訪談記錄](interview-calibration.md)和課堂段落為據。

- [Sims](https://github.com/voidful/sims/blob/940cb58232c6590d15f90954dec6a554c0b2e89d/SKILL.md) 用任務檢查使用者是否真的做得到。寫作時讓不同先備知識的讀者試著解題，從誤讀處修稿，再出一道沒看過的題。
- [academic-skills](https://github.com/voidful/academic-skills/blob/306399807028aa7c20828c666a4428002d77b1e7/result-analysis/SKILL.md) 追查成功和失效條件。教學時把它變成讀者可以先猜、再對照實驗的問題。
- [P-Accept](https://github.com/mikutyan4/P-Accept/blob/c0d4e6511ae637e57a9109f83aaf048847cb1aff/prompts/README.md) 分開檢視研究價值與證據可信度。指導時先想學生的解釋若成立會帶來什麼改變，再逐句檢查反例能推翻哪一部分。

本 skill 可獨立使用，不需安裝上述專案，也不估計錄取機率。[來源存取記錄](../raw/references/2026-12-26-writing-research.json)另列[鸚鵡模型示例](examples/parrot.md)的課堂時間與論文表格。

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

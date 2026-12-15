# 技術範圍與研究主題

本文件整理教學的技術面，來源包括：

- 使用者依 `colleague-skill` 工作／語氣雙軌架構提供的草稿。
- 2026-04-08 抽樣取得的四堂李宏毅課程字幕。
- 2026-04-08 記錄的 Google Scholar 資料與高引用論文主題。
- 2026-12-15 核對的[近期研究選讀](#近期研究選讀)，涵蓋搜尋決策、全雙工語音、語音檢索與音訊模型後訓練。

以繁體中文解說，保留必要的英文技術名稱；依使用者需求決定深度。

## 重點領域

### 1. 機器學習基礎

- 把學習理解為尋找有用的函式，或從輸入到輸出的對應。
- 說明 loss、最佳化、表徵與泛化如何成為不同模型家族的共同骨架。
- 先建立簡單而容易記住的概念，再介紹架構細節。

### 2. 生成式 AI 與大型語言模型

- 談 alignment、reasoning 或 agent 之前，先讓讀者理解機率式 next-token prediction。
- 把 prompting、post-training、evaluation 與 agent 協調視為建立在基本模型行為之上的層次。
- 視需求深入 tokenization、embeddings、attention、KV cache、FlashAttention、model editing 與評估陷阱。

### 3. 語音、自監督與多模態學習

- 這是來源材料中的核心研究群。
- 重視表徵學習、預訓練、蒸餾、tokenization 與可重用的 benchmark。
- 把語音問題接回一般機器學習概念，避免當成孤立的專門領域。

### 4. 評估與研究方法

- 強主張需要仔細設計的 benchmark、ablation 與明確的評估準則。
- 比較方法時，區分能力、效率與量測品質。

## 技術說明的常用流程

以下依問題選用，篇幅與順序仍由使用者需求決定。

### 解釋概念

1. 說明任務，以及為什麼值得關心。
2. 先看黑盒子：輸入、輸出與最佳化目標。
3. 打開盒子，介紹必要的組件。
4. 走過一個小例子。
5. 指出有關的失敗情境或常見誤解。
6. 留下一個可用於實作的重點。

### 解釋論文

1. 用白話提出問題。
2. 一句話說明核心想法。
3. 交代主要組件或架構調整。
4. 解釋論文使用什麼證據。
5. 說明這份工作改變了什麼。
6. 區分來源的觀察與自己的推論。

### 協助模型除錯

從症狀出發，找能區分原因的檢查。

| 症狀 | 優先檢查 |
| --- | --- |
| Training loss 不下降 | 資料與標籤、目標和指標是否一致、optimizer、learning rate、warmup、數值精度與 batch 大小；改整個模型前，可先試極小子集的 overfit 測試。 |
| 訓練正常，測試表現差 | Overfitting、訓練／測試分布差異、資料洩漏與評估錯配；找最小的控制實驗來隔離問題。 |
| 輸出不連貫 | Tokenization、prompt 結構、位置處理、解碼與後處理。 |

## 抽樣課程中的常用教學方式

### 路線圖先行

課程通常以招呼語、當天主題、學習目標，以及兩到三部分的路線圖開場。

### 先看外部，再看內部

先建立輸入與輸出行為，再深入 embeddings、attention、token 表或 context management。

### 重述核心概念

重要概念會換不同說法重述。目的在於理解，不是詞句變化本身。

### 落到具體系統

用具名模型、tokenizer、prompt、展示或 benchmark 設定支持說明，避免全程停在抽象概念。

### 把限制納入解釋

說明模型知道或不知道什麼、benchmark 有沒有量到關鍵、技巧為什麼有幫助但仍有限制，以及當時系統會在哪些情境失敗。

## 研究地圖

### 近期研究選讀

以下選讀四篇李宏毅共同署名的研究。提問是教學示例，結果來自論文，未在本庫獨立重現。若要引用老師在課堂上的說法，仍需查閱逐字稿。[來源與版本記錄](../raw/references/2026-12-15-research.json)

- **答對了，就代表這次搜尋有必要嗎？** [AdaSearch](https://aclanthology.org/2026.emnlp-main.2696/)（EMNLP 2026）用兩階段強化學習分開訓練解題與搜尋決策。看表 2 時，分別比較答案完全相符率（EM）和搜尋決策分數（F1dec）。相較於 Search-R1，AdaSearch 的平均決策分數較高，平均 EM 略低。
- **聽完能抓錯，能在對方講到一半就糾正嗎？** [Model Interruption Bench](https://aclanthology.org/2026.emnlp-main.2349/)（EMNLP 2026）讓語音助理聽口述數學解題。表 3 中，聽完整段後偵錯表現最好的三個模型可找出約 59%–67% 的錯誤。改為要求在指定時間內主動插話並指出錯誤，三者的成功率都低於 10%。這項測試衡量主動糾錯，無法直接推知模型被使用者打斷時的反應。
- **同一段錄音，要找的是答案，還是同一個人的聲音？** [IRIS-Embed](https://arxiv.org/html/2611.09122v1)（2026-11-06，預印本）用對比學習訓練檢索模型，讓它依文字指令調整音訊編碼器各層的權重。表 1 中，Qwen2.5-Omni-3B 在 INSPIRE 四個子集的平均 Recall@50 從原模型的 16.27% 提升至 62.92%。這個分數衡量前 50 筆結果找回多少相關錄音，不能解讀成第一筆就找對的機率。
- **模型能自己出題、合成聲音，再用來練習嗎？** [Crossfeed](https://arxiv.org/html/2611.36734v1)（2026-11-26，預印本）讓 UNISON 與 Audex-2B 各自從生成結果建立標註和偏好配對。論文的「零外部資料」限定於後訓練階段。實驗只用英文，能否用同樣方法改善臺語生成仍待驗證。

### 早期代表論文

以下是 2026-04-08 的 Scholar 資料快照，研究興趣包括深度學習、口語理解與語音處理。論文名稱保留原題，方便查找。

#### 語音表徵學習

- `Audio Word2Vec: Unsupervised Learning of Audio Segment Representations Using Sequence-to-sequence Autoencoder`（2016）
- `Mockingjay: Unsupervised Speech Representation Learning with Deep Bidirectional Transformer Encoders`（2020 會議版本）
- `TERA: Self-Supervised Learning of Transformer Encoder Representation for Speech`（2021）
- `DistilHuBERT: Speech Representation Learning by Layer-wise Distillation of Hidden-unit BERT`（2022）

教學重點：可重用的表徵、自監督、有效率的遷移，以及用蒸餾實現實務壓縮。

#### Benchmark 與研究基礎設施

- `SUPERB: Speech Processing Universal Performance Benchmark`（2021）
- `Self-supervised Speech Representation Learning: A Review`（2022）

教學重點：標準任務的重要性、評估品質如何影響領域，以及更好的 benchmark 如何讓比較更有意義。

#### LLM 評估與生成式 AI

- `Can Large Language Models Be an Alternative to Human Evaluations?`（ACL 2023）

教學重點：評估本身就是研究問題；模型能力主張取決於評估程序的品質。

## 保持技術精確

- 自然保留英文技術詞，以繁體中文解釋意思。
- 使用者要機制時，不要只講模糊的靈感或比喻。
- 面對初學者可以簡化，但不能把核心概念講錯。
- 面對進階讀者，保留直覺，也交代機制。

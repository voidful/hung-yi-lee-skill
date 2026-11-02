# GPT-6 Astra 使用說明

本 skill 目前的模型使用指引以 **GPT-6 Astra** 為目標，模型 ID 是 **`gpt-6-astra`**。請在使用工具的模型設定或 API 設定中選擇。Markdown skill 與本地知識庫 CLI 本身不會選模型，也不會呼叫 LLM API。

本 skill 的文件與預設回答以繁體中文為主，也可依使用者明確要求採用其他語言。教學指引可搭配其他模型或工具使用；這套流程需要的是讀取與搜尋倉庫檔案的能力。只載入 `SKILL.md` 不會自動上傳連結的檔案，也不會讓遠端 API 取得本地逐字稿。

## 使用方式

在能讀取這個倉庫的工具中，可以這樣要求：

```text
讀取 /你的路徑/hung-yi-lee-skill/SKILL.md，使用其中的課程證據。
向懂 attention 的人解釋 KV cache，以繁體中文寫三段。
引用實際讀過的逐字稿段落。
```

把範例路徑換成實際 checkout 路徑。模型要透過工具的模型設定切換；只在提示詞提到 GPT-6 Astra，不會更換正在執行的模型。

## 選用：API 串接

自行串接 API 時使用 `model="gpt-6-astra"`。工具呼叫需要 Responses API；應用程式須提供檢索工具並回傳執行結果。只有 API 存取能力的用戶端，不會因為 skill 提到 CLI 就能執行本地腳本。

沿用現有且受支援的推理強度；若原本是 `none` 或 `minimal`，遷移時從 `low` 開始。不要傳送 `temperature`、`top_p` 或 `top_logprobs`。各端點的限制見[官方遷移指南](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra)。本倉庫未附 API 串接，也未宣稱執行過付費模型評估。

## 這次為什麼調整指引

2026 年 9 月的修訂參考 [Eric Provencher 的文章](https://x.com/pvncher/status/2095991462416490862)與 [OpenAI 的 GPT-6 Astra 指南](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra)。入口改為引導讀取相關資料，依情境判斷讀者背景，以使用者要求的產物作為完成標準；長篇課程範本與風格例子則按需載入。

這是針對本倉庫的提示詞修訂，不代表早期產物由 GPT-6 生成，也不構成模型效果優於其他模型的證據。歷史維護記錄保留在 [wiki/log.md](../wiki/log.md)，來源存取資訊記錄在 [raw/references/2026-09-07-gpt6-guidance.json](../raw/references/2026-09-07-gpt6-guidance.json)。

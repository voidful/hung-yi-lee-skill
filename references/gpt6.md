# GPT-6.3 Astra 使用說明

2026-12-15 依 [OpenAI 模型目錄](https://developers.openai.com/api/docs/models)與[模型頁](https://developers.openai.com/api/docs/models/gpt-6.3-astra)核對。本庫沿用 Astra 系列，研究導讀與多來源查證以 **GPT-6.3 Astra**（`gpt-6.3-astra`）為設定範例。日常文字問答若需控制成本，也可評估 **GPT-6.2 Sol**（`gpt-6.2-sol`）。

## 在本地使用

請在能讀取倉庫的宿主工具中選模型，實際選項依帳號與工具而定。只把模型名稱寫進提示詞不會切換模型。CLI 在本機搜尋 Markdown，不會呼叫模型 API。若工具只能讀取提供的文字，請一併提供用到的逐字稿段落、時間和來源。

```text
讀取 /你的路徑/hung-yi-lee-skill/SKILL.md。
我在 skill 裡補了一個例子，下一次模型就答對了，這樣算模型學會了嗎？
請用一個例子說給剛開始寫程式的人聽。附課程時間點，標明你建議怎麼驗證。
```

從[2026 春季導讀](../wiki/ml-2026.md)找候選段落，再回到逐字稿。檢查回答能否分辨工作流程、可讀取的記憶和模型參數，以及是否把建議的驗證方式說成已經量到的結果。

## 自行串接 Responses API

- 依[遷移指南](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra)設定 `model="gpt-6.3-astra"`。若沿用固定的 `reasoning.effort`，可選 `low`、`medium`、`high`、`xhigh`、`max`。原本使用 `none` 或 `minimal` 時可從 `low` 試起。使用 persistent reasoning 時省略 effort。
- 遷移既有 Responses 請求時移除 `reasoning.mode="pro"`。若原本使用 `service_tier="ultrafast"`，改用 `fast` 或省略這個欄位。兩種舊模式都不適用於 GPT-6.3 Astra。
- 應用程式需提供檢索工具並回傳結果，或直接附上選取的來源。遠端模型無法僅靠本地路徑讀取檔案。把來源文字和使用者指令分開傳遞，保留影片 ID、時間與證據種類，便於核對引用。

## 何時需要影音

字幕可以確認講到的內容。若要判斷語氣停頓，或確認老師在圖上指哪一條曲線，請在有權使用的材料中對照錄音、影片或投影片。GPT-6.3 Astra 在 Responses API 可接收[音訊](https://developers.openai.com/api/docs/guides/audio-understanding)，並可透過 [`video_read`](https://developers.openai.com/api/docs/guides/tools-video-understanding)取樣影片片段。註明實際查閱的時間或頁碼，不能從部分片段推定看過整支影片。倉庫只附文字與來源連結，沒有自動下載或上傳影音的功能。

模型頁列出的知識截止日為 2026-05-18。查更新的研究、模型版本或產品能力時，仍需讀取當期原始來源。版本與查證日期見[存取記錄](../raw/references/2026-12-15-model-guidance.json)。

## 修訂沿革

2026 年 9 月的 [GPT-6 Astra 修訂](../raw/references/2026-09-07-gpt6-guidance.json)引入按需載入與依讀者調整篇幅的做法。歷史產物與訪談沿用[原維護記錄](../wiki/log.md)。本次更新涵蓋設定指引與本地檢索，未進行付費 API 評測或跨模型品質比較。

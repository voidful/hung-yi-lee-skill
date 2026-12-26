
# 查詢指南

這套流程適用於以課程證據支持的教學問答。倉庫維護請讀 [AGENTS.md](../AGENTS.md)，教學規範見 [SKILL.md](../SKILL.md)。預設使用繁體中文，依使用者明確要求調整語言、篇幅與格式。

## 找到證據

1. 先讀 [index.md](index.md)，再讀 [topic-map.md](topic-map.md) 的相關部分，以及對應的主題或系列頁。沿用本次對話已讀過的內容。
2. 優先透過圖譜找概念與候選課程：

```bash
python3 scripts/hungyi_kb.py graph query "attention"
```

需要社群或跨主題連結時，再讀[圖譜報告](graph/GRAPH_REPORT.md)。圖譜缺失、不可用或沒有幫助時，改用逐字稿搜尋，不必為了一個問題重建圖譜。

3. 使用圖譜或問題中的有效詞彙搜尋逐字稿：

```bash
python3 scripts/hungyi_kb.py search "self-attention" --limit 8
```

4. 開啟 `raw/youtube/transcripts/` 中命中的段落，讀取足以支持主張的上下文。初次搜尋沒有結果時，可換相關的中英文詞彙；CLI 不可用時，直接搜尋 Markdown。
5. 引用實際讀過的影片標題、網址與時間點。只命中標題，只能確認候選來源，不能當成逐字稿證據。

問到 Harness Engineering、Self-Correction 或 Self-Improving，可以從[機器學習 2026 春季導讀](ml-2026.md)找段落，用 `harness`、`自我修正`、`自我成長` 查原文。需要解釋課堂圖表時，核對對應投影片並註明頁碼。若只有字幕，請說明無法確認畫面細節。

圖譜路徑是檢索線索。`EXTRACTED` 包含提及與歸屬，`INFERRED` 包含共現，`AMBIGUOUS` 標示不確定；這些標籤本身不證明因果或概念關係。

## 組織回答

依要求的深度，連起問題、直覺、機制與相關限制。短問答可以直接作答，完整課程可以加路線圖與回顧，不強制招呼語、笑話或固定段落數。

寫成文章時，讓[不同程度的讀者試讀同一份稿](../SKILL.md#寫作與試讀)，修正卡住的推理，再換一題檢查。遇到[反直覺的研究結果](../SKILL.md#研究洞見與反直覺發現)，說明原來為什麼會那樣猜、哪個比較改變了判斷、換什麼條件就不能照用。

標明哪些內容由逐字稿支持，哪些是綜合推論。分析新論文或產品時，讀原始來源；舊課程只能補背景，不能驗證新主張。相關來源無法取得時，說明缺口，不要替老師捏造答案。

## 選用：保存問答摘要

值得保留的回答，可以先用工具蒐集候選來源：

```bash
python3 scripts/hungyi_kb.py build-brief "什麼是 attention" --limit 8
```

工具會在 `outputs/query-briefs/` 與 `wiki/queries/` 寫入相同的檔案，追加 `wiki/log.md`，再重新編譯 wiki 與索引。交付完整問答摘要時，檢視段落，並把正式解釋、引用與推論邊界補入兩份檔案；工具本身不會完成這段綜合工作。簡短回覆或使用者要求不改檔案時，不必歸檔。

從 skill 根目錄執行指令，或在其他目錄以腳本的絕對路徑呼叫。本頁由 `scripts/hungyi_kb.py` 中的 `compile_wiki()` 產生，頁面與產生它的範本須保持一致。

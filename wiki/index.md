
# 李宏毅 AI 課程知識庫

## 資料快照

- 頻道索引更新時間 `2026-12-15T17:54:55+00:00`
- 公開影片 `482` 支
- 快取逐字稿 `45` 份，共 `85069` 個字幕片段

## 查課程與研究

- [主題地圖](./topic-map.md) · [查詢指南](./query-playbook.md) · [影片與系列](./video-catalog.md)
- [2026 春季機器學習](./ml-2026.md) - Harness Engineering、自我修正與自我成長的逐字稿和投影片
- [近期研究選讀](../references/work.md#近期研究選讀) - 搜尋決策、全雙工語音、語音檢索與音訊模型後訓練
- [教學語料](./teaching-style.md) · [字幕涵蓋範圍](./coverage.md) · [維護記錄](./log.md)

## 已歸檔的問答筆記

- [queries/什麼是-context-engineering.md](./queries/什麼是-context-engineering.md)
- [queries/什麼是-transformer-attention.md](./queries/什麼是-transformer-attention.md)


## 常用指令

```bash
python3 scripts/hungyi_kb.py sync-metadata
python3 scripts/hungyi_kb.py sync-transcripts --limit 50
python3 scripts/hungyi_kb.py compile
python3 scripts/hungyi_kb.py search "attention" --limit 8
python3 scripts/hungyi_kb.py build-brief "什麼是 attention"
python3 scripts/hungyi_kb.py graph build
python3 scripts/hungyi_kb.py graph query "attention mechanism"
python3 scripts/hungyi_kb.py lint
```

## 知識圖譜（`980` 個節點、`4885` 條邊）

- [圖譜報告](./graph/GRAPH_REPORT.md) · [互動圖譜](./graph/graph.html) · [圖譜資料](./graph/graph.json)

## 使用範圍

標題與圖譜可定位課程。引用講者說法請核對 `raw/youtube/transcripts/` 的影片與時間。其他來源見[來源記錄](../references/sources.md)，維護方式見 [AGENTS.md](../AGENTS.md)。

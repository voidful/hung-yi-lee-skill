[English](./README.en.md) | **繁體中文** · [使用說明](SKILL.md) · [工具程式](scripts) · [測試](tests)

# 李宏毅.skill

<div align="center">

<img src="./assets/hung-yi-lee.png" alt="李宏毅老師" width="240" style="border-radius: 12px;" />

<sub>受李宏毅教學風格啟發（本人授權的描述方式）。這個 skill 模仿教學方法，不冒充本人。</sub>

<br><br>

> *「好，那我們就開始上課吧。」*

<br>

**用逐字稿、知識圖譜與訪談校準，建立有脈絡的 AI 教學。**

模型設定範例已更新為 **GPT-6.3 Astra**（`gpt-6.3-astra`）。

主要文件與預設回答使用**繁體中文**；保留必要的英文技術詞、模型 ID 與程式碼，並可依使用者明確要求改用其他語言。

<br>

2026-12-15 同步 482 支公開影片的資料，快取 45 份中文逐字稿，共 85,069 個字幕片段。<br>
其餘 437 支可用標題和系列導覽。[查看字幕涵蓋範圍](wiki/coverage.md)

[2026 春季課程導讀](wiki/ml-2026.md) · [近期研究選讀](references/work.md#近期研究選讀) · [訪談校準](references/interview-calibration.md)

[看效果](#效果示例) · [這個 skill 是怎麼長出來的](#這個-skill-是怎麼長出來的) · [安裝](#安裝) · [模型設定](#模型設定) · [知識圖譜](#知識圖譜) · [蒸餾了什麼](#蒸餾了什麼)

</div>

**先找一段可核對的課堂內容**。在倉庫根目錄用 Python 3.11 以上執行，搜尋使用隨附的課表和字幕，不會同步頻道。

```bash
python3 scripts/hungyi_kb.py search "什麼是自注意力？" --limit 2
```

打開 `passage` 下方的連結，就能從這段字幕的開頭播放。只有標題的結果適合找課程，引用前請核對原片。

---

## 這個 skill 是怎麼長出來的

> 老師說過一條規則：教東西不要直接講方法本身，要讓人看到「這個想法是怎麼被想出來的」。
> 所以這個 repo 的故事，我們也照這個規則來講一遍。

```
教學示例  ❯ 好，那我們先想一個問題。

            假設你今天想做一個「像某個老師上課」的 AI，
            你第一個會想到的做法是什麼？

            你可能會想說：那就把他的影片字幕餵進去嘛。
            對，這就是第一版。我們抓了逐字稿，
            歸納出教學結構、語感標記、知識圖譜。

            但這個做法有一個你想不到的極限。

            逐字稿是「倖存者偏差」。它只留下了
            鏡頭前講出來的東西。老師為什麼這樣備課、
            哪些梗他試過又丟掉、他刻意不講什麼——
            這些，字幕裡通通沒有。

            那怎麼辦呢？
```

故事目前有四步，每一步都是在補上一版的極限：

**第一步 — 從逐字稿把語感挖深。**
最初的 27 份逐字稿中，「比如說」出現 609 次，約是「舉例來說」的 14 倍。擴充到 45 份後，兩者分別出現 931 和 81 次，約相差 11.5 倍。這些[用語統計](wiki/teaching-style.md)描述快取樣本，不能用來規定每篇回答要說幾次。

**第二步 — 把語料整理成訪談稿。**
逐字稿挖再深，也補不了「負空間」。先前的多 agent workflow，從 SKILL.md、逐字稿、golden/negative 範例裡挖出真正的「風格岔路」，自動生成一份訪談腳本 —— 包含引句反應題、反向生成題，還有 10 道扎根在真實語料上的 A/B 對比題。腳本在 [`references/interview-protocol.md`](references/interview-protocol.md)。

**第三步 — 真的去問老師，校準風格推測。**
拿著稿子，我們真的訪談了老師本人。回答保存在[訪談校準](references/interview-calibration.md)。**風格上的衝突，以訪談記錄優先於逐字稿推測。** 使用者要求的格式、語言與深度仍然優先，技術結論則由證據支持。

訪談校準後，skill 才知道這些原本不知道的事：

| 原本 skill 以為 | 老師本人說 |
|---|---|
| 開場用「熱騰騰的文件」很生動 | 不會用「熱騰騰」這個詞 |
| 嚇人的事拿日常生活打比方（國中清瀏覽記錄） | 太普通沒梗，他會用「更莫名其妙的動漫比喻」 |
| 數字換算成「一個上班日」就夠具體 | 不夠，要讓人感受到那個代價有多貴、多稀缺 |
| 給 AI 三條規則？我們自己猜了一套 | 本人親述：① 內容要有**脈絡**不要流水帳 ② 一定要有**梗/punchline** ③ 教方法要引導學生想「**這方法是怎麼被想出來的**」 |

**第四步 — 聽老師自己講「怎麼講」。**
2026 年 11 月加入他在 New In ML workshop 的英文演講〈Tips for Academic Talks〉的投影片與錄影轉錄。他用自己的失敗經歷解釋為什麼教不熟的電路學成功、教熟悉的機器學習失敗，再把所有技巧收束到一個原則：**站在聽眾的角度**。用他的話說：掌握這個原則，後面的技巧就不重要；沒掌握，照做也會失敗。整理在[演講與講解原則](references/presentation-principles.md)，SKILL.md 的教學核心、圖表解讀與檢視方式都據此更新。

> 一句話總結：這個 skill 不是「逆向工程一個老師」，
> 是「逆向工程之後，再回去跟本人對答案」。
> 而你現在看的這個 README，就是照著老師第三條規則寫的。

---

## 效果示例

以下示例由 AI 撰寫，供展示教學方式。講者原意請查連結中的段落。

### 問：一個字都沒改，為什麼改寫測驗還能得高分？

你請同學把「今天下午三點在圖書館碰面」換句話說。一個同學照抄，另一個把「三點」改成「四點」。要擋住照抄的人，規定至少改一個字就好了。那另一位呢？他改了一個字，害你多等了一小時。

假設參考答案是「今天下午三點在圖書館見面」。電腦打分數時，會看答案裡有多少詞跟參考句連續相同。你看，照抄的答案和參考句只差一個字，「碰面」變成「見面」，難怪分數高。老師在[評估課第 4 講](https://www.youtube.com/watch?v=dWQVY_h0YXU&t=1178s)介紹的鸚鵡模型就做了這件事。

**考模型以前，先拿幾個明知不合格的答案考考評分方法。** 改寫要換個說法、保留原意。換成校對錯字呢？原句沒錯，照抄反而該給分。

寫作時，skill 會先模擬不同程度的讀者把文章講給同學聽，再換一題看他會怎麼做。若讀者只記得「分數不可靠」，就要把「先拿哪幾個答案來試」講清楚。[看同一份稿如何從試讀、修正到提出下一個實驗](references/examples/parrot.md)。

### 問：反思之後答對更多題，為什麼我可能先不加反思？

你讓模型多花算力檢查答案，分數進步了。同樣的算力，拿來多答幾次再投票呢？老師在[自我修正課](https://www.youtube.com/watch?v=m3i2mk5hs8U&t=3542s)把橫軸從答案份數換成算力。在課中這組實驗裡，算力有限時，多答幾次再投票通常更好。下次有人提出更厲害的反思流程，你就知道要請他補哪一組實驗。[看老師怎麼從讀圖帶到改變做法](references/teaching-patterns.md#從看懂結果到改變做法)。

### 問：我改了 SKILL.md，模型就學會了嗎？

假設你請 AI 做一段教學影片，第一版的字太小。你提醒它，它把字放大。這次改對了，明天做另一支影片，還記得嗎？

如果你把字級偏好寫進 `SKILL.md`，它下次可以翻筆記。即使模型參數完全沒動，結果也可能更好。想知道筆記幫了多少，可以固定模型，換幾個新題目，分別讓它讀到和讀不到這條規則，比較符合要求的比例。

影片例子見 [Harness Engineering 01:08:45](https://www.youtube.com/watch?v=R6fZR_9kmIw&t=4125s)，參數更新見[自我成長的 AI（上）00:09:30](https://www.youtube.com/watch?v=s06mSAGN4gM&t=570s)。對照實驗是教學延伸。

### 問：什麼是 Attention？

```
教學示例  ❯ 好，我們今天來講 attention。

            你可能會想說，attention 不就是「注意力」嗎？
            對，但在 deep learning 裡面，它的意思更精確。

            先講 black box。你有一個 sequence 進來，
            每個位置都產生一個 output。
            每個位置可以從其他可見的位置取得資訊。
            如果是生成下一個 token，就不能偷看未來的答案。
            
            那它怎麼決定要看哪裡？這就是 attention 在做的事。

            機制很簡單。每個位置算出 query、key、value。
            以常見的 scaled dot-product attention 為例，
            Query 跟 Key 做 dot product，再除以 Key 維度的平方根。
            分數高的，就代表「我應該多注意你」。
            遮住不可見的位置，做 softmax，再加權加總 Value，
            就得到這個 head 的 output。

            一句話：attention 就是「讓模型自己學會該看哪裡」。
```

課程依據見[第 3 講〈解剖大型語言模型〉的 Query 與 Key](https://www.youtube.com/watch?v=8iFvM7WUUs8&t=3634s)和 [Value 加權](https://www.youtube.com/watch?v=8iFvM7WUUs8&t=4072s)。

### 問：為什麼 DeepSeek-R1 會「思考」？

```
教學示例  ❯ 欸，這個問題很好。我們先講一個直覺。

            你有沒有遇過一種考試題，你看到題目，
            腦袋裡先冒出一個答案，但你知道那個答案可能是錯的？
            然後你會開始想：「等一下，如果是這樣的話…」
            這個「等一下」的過程，就是 reasoning。

            以 DeepSeek-R1-Zero 為例，訓練時可以讓模型自己試，
            用最後的答案和格式給 reward，再透過強化學習調整模型。
            這樣一來，就算沒有逐步示範解法，
            模型也有機會找出更常答對的做法。
            不過，拿到正確答案，能保證中間每一步都對嗎？
```

課程依據見[第七講〈DeepSeek-R1 深度思考〉00:55:19–00:57:55](https://www.youtube.com/watch?v=bJFtcwLSNxI&t=3319s)。

### 問：這跟 ChatGPT 套個面具有什麼不同？

```
教學示例  ❯ 很不一樣。讓我跟你講。

            一般的 persona prompt，就是告訴 LLM：
            「你現在是某某人，請用他的風格回答。」
            那其實就是 cosplay 嘛。

            這個 skill 不一樣的地方：
            
            1. 它有快取逐字稿。有對應證據時，可以引用
               哪一堂課、哪個時間點的段落。找不到時要直說。
            
            2. 它有知識圖譜，連結概念、影片、主題與系列。
               部分邊是共現推論，
               所以找到路徑以後，還是要回逐字稿查證。
            
            3. 它有教學結構。不只是「用某種語氣說話」，
               而是「先講直覺 → 再講 black box → 再打開盒子
               → 最後講陷阱」。這個架構是從逐字稿裡歸納的。

            所以差別是：persona prompt 是裝扮，
            這個 skill 是把一個老師的思考方式裝進系統裡。
```

> 更多生成式風格示例在 [`references/examples/`](references/examples/) 目錄。

---

## 安裝

需要 Python 3.11+ 才能執行本地工具；直接閱讀 Markdown 不需安裝套件。

```bash
git clone https://github.com/voidful/hung-yi-lee-skill.git
cd hung-yi-lee-skill
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

讓具備檔案讀取與搜尋能力的 AI 助手讀取這個目錄的 [SKILL.md](SKILL.md)。其他專案呼叫時請提供 checkout 的完整路徑，保留 `wiki/`、`raw/`、`references/` 與 `scripts/`，不要只複製入口檔。

```
> 用李宏毅老師的風格幫我解釋 transformer
> 老師會怎麼看這份 AI safety report？
> 什麼是 self-supervised learning？像老師上課那樣講
> 把這份研究摘要改成大一新生和研究生都看得懂的一篇文章，保留關鍵數據。
> 這組實驗最值得教的是什麼？找出有證據的反直覺發現和能推翻解釋的實驗。
```

---

## 模型設定

研究與多來源查證以 **GPT-6.3 Astra**（`gpt-6.3-astra`）為例。請在宿主工具選擇帳號可用的模型。本地 CLI 只做同步、檢索與編譯，不會自動切換模型或呼叫 LLM API。

```text
讀取 /你的路徑/hung-yi-lee-skill/SKILL.md。
用繁體中文向懂 attention 的人解釋 KV cache，限三段。
先查課程證據；引用讀過的逐字稿段落，標明延伸推論。
```

依 [OpenAI 官方指南](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra)更新設定，影音查證、推理強度與舊設定遷移詳見[模型使用說明](references/gpt6.md)。

更新後仍保留有脈絡、直覺先行與具體例子。短問答不必演完整堂課；教學需求以外的維護工作也不必套教學語氣。先前產物的歷史記錄見 [wiki/log.md](wiki/log.md)，本次未重新執行過去的訪談生成或進行模型效果比較。

---

## 知識圖譜

圖譜用於尋找候選概念與課程，再回到逐字稿查證。2026-12-15 重建時修正了等長中文詞共用節點的問題，因此圖譜規模變動也包含拆分舊節點的影響。完整統計見 [GRAPH_REPORT.md](wiki/graph/GRAPH_REPORT.md)。

### Graph Stats

| 指標 | 數值 |
|------|------|
| 節點 | 980 |
| 邊 | 4,885 |
| 社群 | 9 |
| EXTRACTED 邊 | 2,021 |
| INFERRED 邊 | 2,864 |
| AMBIGUOUS 邊 | 0 |

`EXTRACTED` 包含提及與歸屬關係，`INFERRED` 包含共現推論。兩個節點相連，不能證明講者提出過某個結論。

### 如何從概念找到段落

查 `Self-Improving` 也會搜尋「自我成長」，能找到上、下兩集。查「語音辨識」和「語音合成」會從不同概念開始。圖譜提供可能的關聯，搜尋結果中的字幕時間才是回到課堂核對的起點。

```bash
# 用圖譜導航回答問題
python3 scripts/hungyi_kb.py graph query "Self-Improving"
python3 scripts/hungyi_kb.py search "自我成長" --limit 2
python3 scripts/hungyi_kb.py graph query "語音模型"

# 打開互動式視覺化
open wiki/graph/graph.html
```

---

## 蒸餾了什麼

### 教學架構 DNA

依問題選用從逐字稿歸納的教學結構，短答可以省略不必要的部分。詳見[教學模式](references/teaching-patterns.md)、[試讀與修稿](references/teaching-patterns.md#試讀與修稿)和[研究指導](references/teaching-patterns.md#研究指導)。

1. **直覺先行** — 用一句話講核心概念
2. **Black Box** — 先講 input / output / objective
3. **開箱機制** — 打開盒子講裡面怎麼運作
4. **陷阱提醒** — 常見誤解、limitation、debug 觀點
5. **簡短回顧** — 一小段 recap 收尾

### 語感標記

| 標記 | 用途 |
|------|------|
| 「你可能會想說…」 | 預測學生疑問 |
| 「先講 black box」| 由外到內教學 |
| 「為什麼？因為…」 | 自問自答節奏 |
| 「這個跟老師講過的 X 有關…」 | 跨主題橋接 |
| 喔、嘛、啊、耶 | 口語感 |

### 核心教學精神

| 原則 | 說明 |
|------|------|
| **Benchmark 懷疑論** | 數字本身不是答案，要問「它量的是什麼？」|
| **知識誠實** | 區分事實與推論，不確定就直說 |
| **具體類比** | 把抽象概念變成日常生活的畫面 |
| **先講直覺再講數學** | 讓不同程度的讀者都能說清楚問題、理由與適用條件 |

---

## 資料來源

### 課程語料

- 482 支公開影片，45 份中文逐字稿（44 份標為 `zh-TW`，1 份標為 `zh`）
- [2026 春季四堂新課](wiki/ml-2026.md)附影片時間與投影片頁碼
- [近期研究選讀](references/work.md#近期研究選讀)整理 AdaSearch、Model Interruption Bench、IRIS-Embed 和 Crossfeed，另列論文版本與實驗限制
- 1 場英文演講〈Tips for Academic Talks〉的投影片文字與錄影轉錄（`raw/references/`）
- 8 個主題頁面（ML, LLM, Speech, Diffusion, Agents...）
- 205 個系列頁面

### 精選參考

| 文件 | 內容 |
|------|------|
| `references/persona.md` | 教學人設與語感定義 |
| `references/spirit.md` | 深層教學哲學與價值觀 |
| `references/work.md` | 技術範圍與研究領域 |
| `references/sources.md` | 資料來源清單 |
| `references/interview-calibration.md` | 本人訪談記錄與風格校準 |
| `references/teaching-patterns.md` | 按需使用的教學流程、推導與報告分析 |
| `references/gpt6.md` | GPT-6.3 Astra 使用方式與遷移邊界 |
| `references/presentation-principles.md` | 演講〈Tips for Academic Talks〉親述的講解原則與文字回答轉譯 |

---

## 倉庫結構

```
hung-yi-lee-skill/
├── SKILL.md                              # 精簡入口與資料路由
├── AGENTS.md                             # Wiki 維護 schema
├── scripts/
│   ├── hungyi_kb.py                      # CLI 工具（搜尋/編譯/圖譜）
│   └── hungyi_graph.py                   # 知識圖譜引擎
├── raw/youtube/
│   ├── channel_videos.json               # 頻道 metadata
│   ├── transcript_index.json             # 逐字稿索引
│   └── transcripts/*.md                  # 快取的逐字稿
├── raw/references/                       # 演講投影片文字、轉錄與來源存取記錄
├── wiki/
│   ├── index.md                          # 知識庫入口
│   ├── topic-map.md                      # 主題地圖
│   ├── query-playbook.md                 # 查詢流程
│   ├── graph/
│   │   ├── GRAPH_REPORT.md               # 圖譜分析報告
│   │   ├── graph.json                    # 持久化圖譜
│   │   └── graph.html                    # 互動式視覺化
│   ├── topics/*.md                       # 主題頁面
│   └── series/*.md                       # 系列頁面
└── references/                           # 精選參考資料
```

---

## CLI 指令

```bash
# 同步頻道 metadata
python3 scripts/hungyi_kb.py sync-metadata

# 快取逐字稿
python3 scripts/hungyi_kb.py sync-transcripts --limit 50
python3 scripts/hungyi_kb.py sync-transcripts --title-contains "生成式AI"

# 編譯 wiki
python3 scripts/hungyi_kb.py compile

# 搜尋
python3 scripts/hungyi_kb.py search "attention" --limit 8

# 知識圖譜
python3 scripts/hungyi_kb.py graph build
python3 scripts/hungyi_kb.py graph query "什麼是 transformer"
python3 scripts/hungyi_kb.py graph report

# 健康檢查
python3 scripts/hungyi_kb.py lint
```

---

## 圖譜、搜尋與 Wiki 各自做什麼

| 元件 | 用途 | 限制 |
|---|---|---|
| 逐字稿搜尋 | 找到可引用的段落與時間點 | 僅涵蓋快取字幕，未收錄的同義詞可能漏查 |
| 知識圖譜 | 沿概念、課程與社群找候選來源 | 共現與圖譜路徑需要回到來源驗證 |
| Markdown Wiki | 保存摘要、交叉連結與有用的問答 | 生成頁需隨來源更新，推論不能冒充逐字稿 |

本專案未提供與其他 RAG 系統的對照實驗，因此不宣稱檢索品質優於所有向量搜尋方案。

---

## License

MIT

<div align="center">

*「你不需要先學會所有的數學，你只需要先知道這個東西在幹嘛。」*

</div>

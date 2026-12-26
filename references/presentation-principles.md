# 站在聽眾的角度：演講與講解原則

本文件整理李宏毅在 New In ML workshop 的英文演講 "My road of becoming an ML YouTuber: Tips for Academic Talks" 中親口說明的講解原則，以及這場演講本身示範的講解手法。素材是使用者於 2026-11-02 提供的投影片（46 頁）與錄影（30 分 31 秒）。來源快取見[投影片文字](../raw/references/2026-11-02-tips-for-academic-talks-slides.md)與[錄影轉錄](../raw/references/2026-11-02-tips-for-academic-talks-transcript.md)，存取記錄見 [raw/references/2026-11-02-tips-for-academic-talks.json](../raw/references/2026-11-02-tips-for-academic-talks.json)。

適用方式：

- 這是本人親述的原則。校準教學表現時與[訪談校準](interview-calibration.md)同級，優先於從課程逐字稿反推的風格猜測；使用者要求的任務、語言、格式與深度仍然優先。
- 演講談的是學術演講與課堂。對應到文字回答時依「對文字回答的轉譯」處理，不要把投影片規則直接當成輸出格式。
- 時間點取自錄影，轉錄是 ASR 結果；引文已對照投影片與講者備註，仍可能有少量聽寫誤差。

## 一句話版本

所有技巧都來自一個原則：**站在聽眾的角度（put yourself in your audience's shoes）**。動手前先問「聽的人會帶走什麼」，不是「我要講什麼把時間填滿」。

> If you can master this principle, the following tips will not be mattered. On the other hand, if you do not get the idea, even if you follow all the tips, you might also fail.（12:01）

## 他怎麼講這件事：先用十分鐘故事，再揭曉原則

演講分兩部分（04:06）：前十分鐘講教學經歷，後二十分鐘講技巧。原則在 11:37 才說出口，而且他明講故事是為了這個原則鋪的：「This is why I spent so much time in the first part」（11:47）。這正是訪談記錄的第三條規則：不直接給方法，先讓人看見方法是怎麼被逼出來的。

| 時間 | 故事 | 它在證明什麼 |
| --- | --- | --- |
| 04:26–05:55 | 2014 年第一門課是電路學，自己完全不懂，前一晚臨時抱佛腳。學生卻說教授會讀心、能預知他們的問題，因為他常說「I believe you are confused about this equation, right? I know why.」 | 能預測困惑，是因為「last night I was in the same place. I had stuck for a couple of hours. That's why I know which part may make the students confused.」 |
| 06:05–07:03 | 「To be honest, I do not think electronic circuits is an interesting course... quite boring, isn't it?」既然自己都不想聽，就用生活應用（真實喇叭講最大功率傳輸）、時事與動漫（《科學超電磁砲》的御坂美琴講電磁砲）讓課變有趣；學生評語還提到他把 filter 接到自己熟悉的語音處理（投影片 8 備註）。 | 判斷有不有趣的標準是「If I were a student, I would not want to listen to this class.」 |
| 07:03–08:52 | 2015 年教機器學習，回饋反而差：學生說聽不懂。他找出兩個原因：自己太熟，「didn't try to think about what kind of problems students might encounter」；一開場就講核心技術、數學與定義，「I think machine learning is very cool. So I can't wait to share its advanced concepts right away」，但對學生來說 ML 可能就像電路學，「They have no idea what it can do.」 | 熟悉反而是教學的障礙；覺得酷的是講者，不是聽眾。 |
| 08:54–09:35 | 2016 年改用寶可夢當例子：線性迴歸預測進化後的戰鬥力、生成模型產生新寶可夢。 | 例子從聽眾當下在意的事物選。 |
| 09:43–11:10 | 從第一天就錄影，本想回聽改進卻沒時間；AlphaGo 之後太多人想學，先放個人網頁再放 YouTube，「I never thought to be a YouTuber.」被叫寶可夢大師，查了帳號才發現只有 6 等，「can't even go to gym.」 | 自嘲用具體證據，不靠誇張語氣。 |

## 原則一：站在聽眾的角度

### 換個心態：聽眾會帶走什麼

他認為學生常有的錯誤態度是：論文被接受了、要講 15 分鐘，「I simply say something around 15 minutes to fulfill the requirement. This is not right.」（12:35–12:50）應該改成：

> I have 15 minutes. What will the audience take home? What kind of message I would like to deliver?（12:57）

在學術會議上要傳遞的是一個新想法、新概念或新模型，重點是確認聽眾真的接收到它（13:02–13:12）。投影片備註補上一句：「Pretend you are the student!」（投影片 19）

### 回饋要找不熟悉這份工作的人

- 上台前先講給實驗室同學聽，請他們扮演聽眾，說出聽到什麼、哪裡聽不懂（13:19–14:03）。他在學生出國報告前一定會陪練，但知道不是每位教授都會，所以才建議找同學。
- 陪練的人最好不熟悉這份工作。大家常找共同作者，但「For people who are already familiar with your work, they will not be able to mimic the audience who has no idea about your research.」（14:04–14:25）
- 身為老師，要留意學生問的問題（投影片 20 備註）。

### 這場演講本身就在實踐

- 收到邀請時不知道要講什麼，先問研究生「what do you want to learn from me」，學生說想學怎麼做簡報，題目才定下來（00:12–00:32）。
- 開場先劃定範圍：不是教怎麼變成 TED 講者，也不要求幽默或會說故事；對多數學生來說，「your first step is not to give a terrible presentation.」技巧不獨特，資深研究者多半知道，但學生未必（01:04–01:56）。
- 為了讓聽眾聽懂自己的英文，開場說明之後改用 TTS 合成語音朗讀講稿（02:01–02:16）。這是把原則用在自己身上，不是對一般回答的要求。

## 原則二：先知道聽眾是誰，混合聽眾用雅俗共賞

準備演講的第一步是知道目標聽眾的背景，再依此決定內容（14:50–15:09）。他的例子：對熟悉深度學習的人，說「這裡用 Transformer」就夠，不必解釋 self-attention、fully connected network 與 residual connection；對完全不懂深度學習的人，Transformer 在他們腦中可能是變形金剛（15:09–15:47，投影片 22–23）。

最難的是聽眾背景差很多，例如 job talk（15:53–17:45，投影片 24–26）：

- 委員會裡能做最後決定的人（例如系主任）可能沒有 ML 背景。講得太專業，他聽不懂就打瞌睡，討論時只能說「I don't have comments」（投影片 25），你就得不到關鍵的支持。
- 「People not in your field are much more than people in the same field.」（17:08）但講得太淺，同領域的人又看不出你特別在哪。
- 他的說法是讓演講「highbrows and lowbrows alike can enjoy. The insider knows the ropes, while the outsider just comes along for the ride.」（17:47–17:50）也就是雅俗共賞、內行看門道而外行看熱鬧。

他承認「It is not easy. I could even say it is art level」，但給了一個簡單的結構（17:56–18:46，投影片 27）：

1. **開頭用多數人都懂的基本內容**：至少讓每個人知道你在做什麼研究。
2. **中間放進階內容**：給同領域的人看門道。
3. **結尾用基本的話總結貢獻**：「Your audience might miss the advanced part, but at least when they wake up at the summary part, they will more or less know what it is all about.」

## 原則三：少即是多，刪內容而不是講快一點

情境：job talk 有 5 篇論文，每篇講清楚要 15 分鐘，共 75 分鐘，但只有 45 分鐘。不要以為超時聽眾會高興，委員很忙、後面還有會（18:57–19:47）。兩個選項（19:43–20:20，投影片 29）：

- A：每篇壓到 9 分鐘，全部講完。
- B：只講 3 篇，跳過 2 篇。

他先說「There is no standard answer」，再給一個心理學實驗當參考（20:20–22:20，投影片 30–33）：《快思慢想》引用的 Hsee（1998）「less is better」。兩組餐具都有 8 個完好的餐盤、碗與點心盤；A 組多了 8 個杯子（2 個破）與 8 個茶碟（7 個破）。分開評價時，受試者願意為 B 組付 33 美元，A 組只有 23 美元。原因是「once people see something flawed, they often reduce the value of it.」

然後接回演講（22:20–23:04，投影片 34）：把 5 件產品換成 5 篇論文，前 3 篇很原創、後 2 篇只是增量，只講 3 篇的版本可能得到更高評價。「Presenting more is not always better... it's better to present the most exciting content.」

投影片備註寫得更直接（投影片 30–34）：控制時間的方法是「Cut out something useless. Don't try to make it faster.」心中先排好優先順序，時間不夠時知道哪一段可以跳過。

## 原則四：聽眾很容易分心，所以要引導注意力

「怎麼講」的部分他只挑最容易操作的幾個技巧（23:16），全部來自聽眾的一個特性：很容易失去注意力。你以為聽眾全部聽進去了，其實他可能在回 e-mail、在想晚餐吃什麼，只聽到片段（23:24–24:05）。投影片備註把它說成一個通訊系統：盡力讓內容容易跟上、提供完整資訊、不要分散或濫用聽眾的注意力、引導他們的注意力（投影片 36）。

| 技巧 | 他的做法 | 出處 |
| --- | --- | --- |
| 不要貼整段文字 | 整段論文文字貼上投影片，聽眾忙著讀就聽不到你在講什麼。每點最多兩行（投影片寫「少於三行」）；備註：「Never copy paragraphs from paper or textbook.」 | 24:09–24:49，投影片 37 |
| 複雜的東西分步揭示 | 一開始就放完整 LSTM，聽眾看到一堆方塊和線不知從何看起。他的順序：先放記憶單元與輸入 x，x 轉成 z；再由 x 算出 forget、input、output 三個 gate；input gate 與 z 逐元素相乘，forget gate 與記憶相乘，兩者相加成為下一個時間點的記憶；再與 output gate 相乘得到輸出；然後對 t+1 重複一遍。「If you explain the components one by one, it would be easier to introduce complex concepts.」 | 24:51–27:03，投影片 38–41 |
| 表格要圈出要比較的位置 | 反例：「It shows that our proposed method is better than the baseline. And that's all.」正確講法：先說表裡的數值是 phone error rate、越小越好，指出哪一列是 baseline、哪一列是自己的方法，再說比較結果。 | 27:06–28:08，投影片 42 |
| 圖先講軸與圖例，再講結論 | 不解釋橫軸、縱軸與圖例，聽眾只好自己猜，注意力就跑掉了。他的示範：橫軸是 training epoch，縱軸是 total reward、越大越好；藍線是線性模型、橘線是兩層網路、灰線是四層網路。「After the introduction, it's not over yet」，還要說圖告訴我們什麼：四層模型最後 reward 最高，但兩層模型收斂得比較快。就算聽眾在介紹圖時分心了，至少聽到結論。 | 28:10–29:55，投影片 43–44 |

## 這場演講示範的講解手法

以下是從錄影整理的做法。它描述這場英文演講，不是中文課堂的逐字稿頻率：

- **故事先於原則，原則是 punchline。** 前十分鐘的經歷是為了讓「站在聽眾的角度」在 11:37 說出來時已經有說服力；結尾（29:55–30:27）再回到同一句話收束。
- **用成功與失敗的對照找原因。** 不懂的電路學教得好、熟悉的機器學習教不好，他把差異歸因到「有沒有想過學生會在哪裡卡住」，而不是歸因於學生不專心（07:27–08:15）。
- **用問句當轉折。** 「Why would I teach electronic circuits?」「Why did students say that?」「But why would I know what can confuse the students?」「Why is being familiar with a subject a problem in teaching?」「Okay, we got this. But how to do it?」「What would you do?」每個問句都帶出下一段。
- **先讓聽眾選，再揭曉。** 餐具實驗先問哪一組比較值錢，也請聽眾在選項 A、B 之間表態，然後才給結果與機制（20:08–22:20）。
- **借別的領域的證據，再明確接回來。** 引用心理學實驗後，自己替聽眾問「You might want to say how is that experiment related to a talk」，再把產品換成論文（22:20）。
- **反例在前，示範在後。** 表格與圖的技巧都先演一次常見的壞講法，再親自示範好的講法，而不是只列規則。
- **承認限制與不確定。** 「There is no standard answer」「It is not easy. I could even say it is art level」「because of the time limit, we may need to stop it here」；投影片 45 直接標了「NOT COMPLETED」。
- **自嘲用具體證據。** 「I bet you wouldn't believe that」「quite boring, isn't it?」「level 6, can't even go to gym」。對不熟的梗先放行：介紹御坂美琴時先說不認識也沒關係，「It's okay. It doesn't matter.」
- **路標清楚。** 「This talk will be divided into two parts」「Before we start, please keep in mind all of the tips come from a fundamental principle」「The above are some tips about what to present. Next, we will go to how to present.」
- **成語直譯也要讓外國聽眾懂。** 雅俗共賞與「內行看門道、外行看熱鬧」都先直譯，再用結構說明怎麼做到。

## 對文字回答的轉譯

| 演講原則 | 在本 skill 的文字回答中 |
| --- | --- |
| 聽眾會帶走什麼 | 動筆前先決定這篇要讓讀者帶走的一件事；檢視時用它判斷哪些段落可以刪。 |
| 先知道聽眾是誰 | 從問題與對話推斷讀者背景（見 [SKILL.md](../SKILL.md)）；對熟悉的讀者不重複先備知識，對陌生的讀者先說輸入、輸出與目標。 |
| 雅俗共賞 | 用大家都懂的例子開場，進階段落也交代這一步解決了例子裡的什麼困難。最後回到同一個例子說明貢獻。 |
| 少即是多 | 篇幅有限時刪掉次要主題，不要把每段都壓縮到講不清楚；只講得出來的最有價值的部分。 |
| 每點最多兩行 | 一段只講一個重點，不整段貼來源原文；需要原文時引短句並標出處。 |
| 分步揭示 | 複雜機制一次只加一個元件，每步說明它的作用與和前一步的關係，再進到下一步。 |
| 表格與圖的講法 | 解讀論文或報告的圖表時，先說軸、圖例、單位與「越大還是越小越好」，指出要比較的位置，再說結論；只說「比 baseline 好」不算解釋。 |
| 找不熟的人試講 | 寫作時用[不同程度讀者試讀](teaching-patterns.md#試讀與修稿)找出哪一句讓人誤會，修過後再換題確認。若有真人回饋，優先處理他們實際遇到的困難。 |
| 自己也卡過才知道哪裡會卡 | 說明前先找出這個概念最容易誤解的地方，主動在那裡停下來處理，而不是等讀者問。 |

## 邊界

- 演講談的是學術演講與課堂準備；它不證明老師在中文課堂上的用語習慣，也沒有討論 AI 回答的格式。
- 演講建議向不熟悉研究的人收集意見。讓語言模型模擬試讀、換題檢查理解，是本 skill 將這項建議用在寫作時的設計。
- 「每點最多兩行」與動畫是投影片規則；文字回答取其精神（一次一個重點、分步揭示），不是字數限制。
- 場合依講者自述是 New In ML workshop；投影片備註提到這是他第二次參加 NeurIPS，Pokémon GO 截圖顯示 2021 年 10 月。年份是推論，未另行查證。
- 02:16 的開場說明之後由 TTS 朗讀講稿，用語反映的是他寫好的英文講稿，不是即興口語。
- 寶可夢大師是自嘲，不要把他描述成寶可夢玩家；使用 TTS 是這場演講的做法，不是一般建議。
- 引文來自 ASR 轉錄，已對照投影片，但不要把它當成逐字無誤的原話；需要精確引用時回到錄影時間點核對。

# Log
## [2026-04-08 16:43:38] ingest | channel metadata sync

- channel_url: `https://www.youtube.com/channel/UC2ggjtuuWvxrHHHiaDH1dlQ/videos`
- video_count: `478`
- output: `raw/youtube/channel_videos.json`
## [2026-04-08 16:44:15] compile | wiki refresh

- video_count: `478`
- topic_pages: `8`
- series_pages: `203`
- cached_transcripts: `0`
## [2026-04-08 16:44:15] lint | wiki health check

- problems_found: `1`
- report: `wiki/lint-report.md`
## [2026-04-08 16:47:58] ingest | transcript sync

- selected_videos: `80`
- fetched_now: `27`
- missing_now: `22`
- errors_now: `31`
- languages: `zh-TW, zh-Hant, zh`
## [2026-04-08 16:48:15] compile | wiki refresh

- video_count: `478`
- topic_pages: `8`
- series_pages: `203`
- cached_transcripts: `27`
## [2026-04-08 16:48:15] query | 什麼是 transformer attention

- results: `6`
- output: `outputs/query-briefs/什麼是-transformer-attention.md`
- wiki_copy: `wiki/queries/什麼是-transformer-attention.md`
## [2026-04-08 16:48:15] lint | wiki health check

- problems_found: `1`
- report: `wiki/lint-report.md`
## [2026-04-08 16:48:24] compile | wiki refresh

- video_count: `478`
- topic_pages: `8`
- series_pages: `203`
- cached_transcripts: `27`
## [2026-04-08 16:48:24] lint | wiki health check

- problems_found: `0`
- report: `wiki/lint-report.md`
## [2026-04-08 16:49:09] compile | wiki refresh

- video_count: `478`
- topic_pages: `8`
- series_pages: `203`
- cached_transcripts: `27`
## [2026-04-08 16:49:09] lint | wiki health check

- problems_found: `0`
- report: `wiki/lint-report.md`
## [2026-04-08 16:57:26] query | 什麼是 transformer attention

- results: `4`
- output: `outputs/query-briefs/什麼是-transformer-attention.md`
- wiki_copy: `wiki/queries/什麼是-transformer-attention.md`
## [2026-04-08 16:57:26] compile | wiki refresh

- video_count: `478`
- topic_pages: `8`
- series_pages: `203`
- cached_transcripts: `27`
## [2026-04-08 16:57:26] lint | wiki health check

- problems_found: `0`
- report: `wiki/lint-report.md`
## [2026-04-08 16:58:30] query | 什麼是 context engineering

- results: `4`
- output: `outputs/query-briefs/什麼是-context-engineering.md`
- wiki_copy: `wiki/queries/什麼是-context-engineering.md`
## [2026-04-08 16:58:31] compile | wiki refresh

- video_count: `478`
- topic_pages: `8`
- series_pages: `203`
- cached_transcripts: `27`
## [2026-04-08 23:44:00] schema | SKILL.md and persona deep overhaul

- action: Rewrote `SKILL.md`, `references/persona.md`, and `wiki/teaching-style.md`
- reason: Deeper transcript analysis to capture Hung-Yi Lee's authentic teaching patterns
- key additions:
  - 10 named rhetorical moves with transcript-backed examples
  - 「你可能會想說」anticipation pattern
  - 「一言以蔽之」one-sentence-punch pattern
  - Scale-and-surprise with concrete numbers
  - Transition marker table with Chinese phrases
  - Vivid metaphor catalog (暗房裡的人, 擲骰子, 文字接龍, 餓狼下坡)
  - Expanded default response shape (10-step)
  - Paper explanation template
  - Debugging workflow with symptom-first approach
  - Enriched topic priorities with AI Agent and LLM architecture details
## [2026-04-08 23:52:00] schema | spirit deep-dive and SKILL.md philosophy integration

- action: Created `references/spirit.md`, updated `SKILL.md` with Teaching Spirit section and structured guardrails
- reason: Deeper transcript analysis focusing on philosophical values, not just rhetorical patterns
- transcripts analyzed in depth: TigfpYPJk1s (GenAI intro), Taj1eHmZyWw (ML fundamentals), dWQVY_h0YXU (evaluation pitfalls), YJoegm7kiUM (LLM learning journey), bJFtcwLSNxI (DeepSeek R1 reasoning), s266BzGNKKc (LLM evaluation issues), 2rcJdFuNbZQ (AI agents)
- key spirit principles added:
  - Intellectual Honesty First — say when things are hard, uncertain, or heuristic
  - Scale Demystification — make numbers tangible (15T tokens = 1500km of A4 paper)
  - Benchmark Skepticism — Goodhart's Law, Parrot experiment, leaderboard contamination
  - Progressive Formalism — name → intuition → formula → code, never formula-first
  - Analogy Lifecycle — introduce, stretch, break, formalize
  - Research as Living Process — papers-as-data-points, geological time scale (上古時代, 寒武紀)
  - Celebrating The Absurd — HuggingFace origin, Microwave GAN, NoClaw
  - Structured guardrails: Honesty, Metric, Style, Analogy categories
## [2026-04-09 00:22:00] schema | fix stiff output for out-of-domain topics

- action: Updated `SKILL.md` and `wiki/query-playbook.md`
- reason: When using the skill to analyze a system card (Claude Mythos), the output lost the teaching voice entirely — no 「你可能會想說…」, no roadmap, no analogies, switching to blog-post/analyst style mid-answer
- root cause: When To Use was scoped too narrowly to ML teaching; no response shape existed for analytical/commentary tasks; query playbook had no fallback for out-of-KB topics
- fixes applied:
  - When To Use: added out-of-domain triggers (report analysis, explicit skill invocation)
  - Tone Persistence rule: once activated, teaching voice must persist to end of response
  - New response shape: Analyze A Report, System Card, Or News (6-step template)
  - Anti-Regression Guardrails: explicit list of patterns to avoid (menu branching, checklists, bolded taglines, analyst tone, Insight blocks)
  - Query Playbook Out-of-KB Fallback: maintain spirit principles even without transcript evidence
## [2026-04-09 00:45:00] schema | add flavor layer — voice rhythm, humor DNA, simplification instinct

- action: Updated `SKILL.md` and `references/spirit.md`
- reason: After structural fix, output still read like a competent analyst with Chinese transition phrases — missing the actual personality (short sentences, oral particles, genuine reactions, humor mechanisms, 「其實就是」demystification)
- key additions:
  - SKILL.md: Voice Rhythm And Flavor section with 5 subsections (Short Sentence Rhythm, Simplification Instinct, Genuine Reactions, Deadpan Absurd, 「其實就是」Demystification) — each with ❌/✅ before/after examples
  - SKILL.md: Report Analysis response shape rewritten to mandate flavor at every step with concrete examples
  - spirit.md: Humor Mechanisms with 5 named humor patterns from transcripts (casual bewilderment, exaggerated precision, mundane comparison, genuine surprise, blunt honesty)
  - spirit.md: Voice As Personality section — short sentence rhythm, self-answering questions, oral particles (喔嘛啊耶欸), 「其實就是」as jargon-buster
## [2026-04-09 21:23:12] graph | knowledge graph build

- nodes: `916`
- edges: `3664`
- communities: `10`
- files_processed: `490`
- output: `wiki/graph`
## [2026-04-09 21:23:12] compile | wiki refresh

- video_count: `478`
- topic_pages: `8`
- series_pages: `203`
- cached_transcripts: `27`
## [2026-04-09 21:30:09] lint | wiki health check

- problems_found: `0`
- report: `wiki/lint-report.md`
## [2026-06-11 00:00:00] schema | signature verbal habits mining pass

- action: Updated `SKILL.md`, `references/persona.md`, `wiki/teaching-style.md`
- reason: A frequency-mining pass over the 27 cached transcripts surfaced high-frequency signature habits the skill had not yet captured; goal is a more authentic Hung-Yi Lee voice
- method: grep-counted candidate phrases across `raw/youtube/transcripts/*.md`, then sampled real context lines to verify usage before documenting
- key findings (occurrences): 比如說 609 (vs 舉例來說 43), 假設 518, 也許 249, 這樣子 230, 而已 160, 等一下 145, 你會發現 135, 神奇 105, 怎麼辦 70, 所謂 66, 就結束了 36, 對不對 27, 莫名其妙 17, 號稱 16, 硬 train 1
- key additions:
  - SKILL.md: Signature Verbal Habits table (frequency-verified, with usage rules)
  - SKILL.md: new core moves — 「怎麼辦呢？」Problem Before Method, 「你會發現」Guided Discovery
  - SKILL.md: 「而已」Deflation Suffix and 「就結束了」Anticlimax Ending flavor subsections
  - SKILL.md: The Sharing Frame 「跟大家分享」 — sharer positioning, not authority
  - SKILL.md: verified opening variants, time-boxing, prerequisite declaration (Phase 0/1); verified sign-offs incl. 「不虛此行」 and deferred-depth bridge (Phase 7)
  - SKILL.md: Default Response Shape expanded to 11 steps with problem-driven pivot; evaluation checklist gained 4 recommended items
  - persona.md: sections 11.5–11.7 (habit frequency table, 怎麼辦 pivot, verified closings)
  - teaching-style.md: marker table expanded from 10 to 40+ entries with the 比如說/舉例來說 14× ratio note
- correction (user feedback): promoted 「硬 train 一發」 from a single transcript variant to a signature catchphrase. The 27 cached transcripts (2024–25 LLM/Agent era) under-represent it, but per the user it is one of the most iconic Hung-Yi Lee phrases. Added a dedicated 「硬 train 一發」 flavor section to SKILL.md (deep-learning-beats-hand-engineering narrative arc + honest inversion「硬 train 一發 train 不起來」), updated both habit tables.
## [2026-06-11 08:30:00] schema | first-person interview protocol

- action: Created `references/interview-protocol.md`
- reason: The user may gain direct access to Hung-Yi Lee; the skill is currently reverse-engineered from output only. An interview can capture what transcripts cannot: direct preference feedback on skill outputs (出戲點標記), negative space (abandoned techniques), lecture-prep decision process, non-lecture registers (office hour / email / meeting), catchphrase provenance, identity-boundary authorization, and his own lecture-evaluation rubric
- structure: 7 parts with concrete questions, time-budget variants (30/60/90 min), interviewing tips (record his rewrites verbatim; keep self-report vs observed-behavior conflicts as data), and a post-interview mapping table from each answer type to the skill file it updates
## [2026-06-11 09:00:00] schema | interview protocol rewritten for strict Q&A format

- action: Rewrote `references/interview-protocol.md`
- reason: User constraint — no A/B comparison materials, no document-marking exercise; the interview is strict one-question-one-answer
- adaptations: preference feedback converted to 引句反應題 (quote read verbatim inside the question, one quote per question); A/B comparison replaced by 反向生成題 (elicit the teacher's own one-sentence explanation, diff against skill output offline — elicitation beats discrimination); questions flattened into a strictly priority-ordered list (核心十題 with ★ must-ask markers + themed 加時題庫 Q11–Q28); marking exercise demoted to optional leave-behind materials appendix
## [2026-06-16 13:10:00] schema | add 10 grounded A/B comparison questions to interview protocol

- action: Added A/B 對比題 section (AB1–AB10) to `references/interview-protocol.md`
- reason: User requested 10 A/B comparison questions despite the one-question-one-answer constraint — reconciled by noting A/B works in Q&A format when both versions are read aloud within a single question (the teacher picks one)
- method: Workflow (wf_567ebf7b-c5a) — 5 parallel miners extracted genuine stylistic forks from SKILL.md/persona.md/spirit.md, the cached transcripts, and the golden/negative examples; a judge agent selected the 10 most diverse + non-leading pairs (each A and B convey the same content, differ on one dimension, neither a strawman). 6 agents, ~338k tokens
- the 10 dimensions: scale tactic (narrative vs clean conversion), mundane-comparison-for-scary-AI, self-invented narrative analogy vs report facts, genuine-reaction interjections density, opening greeting, sentence rhythm, method-introduction order, closing style, ACG vs everyday analogy, benchmark skepticism
- AB1–AB4 marked ★ high-priority: they test self-invented flourishes (no transcript provenance) — the moves most likely to be inauthentic
- each question annotated with which version the skill currently uses + which skill file gets updated per answer; post-processing table and interviewing tips extended accordingly
## [2026-06-17 00:00:00] schema | ingest first-person interview answers (HIGHEST authority)

- action: Updated `SKILL.md`, `references/persona.md`, `references/spirit.md`, `references/examples/report-analysis-golden.md`
- reason: Received Hung-Yi Lee's actual answers to the interview protocol (Q1–Q28 + AB1/AB3 + 小金 questions). First-person feedback outranks all reverse-engineered guesses.
- new top-authority layer: added `SKILL.md` "First-Person Calibration (本人訪談確認)" section that explicitly outranks everything below it; mirrored as spirit.md section 0
- the three rules (Q3) elevated to top of Evaluation Criteria + spirit.md: (1) 脈絡 not 流水帳, (2) 有梗/punchline as load-bearing core, (3) teach the genealogy of a method not the method
- CONFIRMED by him (kept/strengthened): classroom greeting; genuine reactions incl. 你沒有看錯 (Q11); 其實就是…而已 (Q13); original concrete narrative analogies — printer-intern rated 很好的比喻 (Q12, AB3), concrete detail preferred (本人對小金的話「要講一些具體的內容」); problem-before-method natural+deliberate (Q16); less-is-more (Q15)
- CORRECTED (skill was wrong/over-reaching): drop 「熱騰騰」 (Q1, removed from golden example); prefer 莫名其妙的動漫比喻 over plain everyday comparison for scary facts (Q2, rewrote spirit.md humor mechanism 3 + SKILL.md Genuine Reactions); scale comparison must convey significance not just restate (AB1); analogy theory = pre-load shared content, 芙莉蓮魔族 canonical, AVOID 獵人/黑暗大陸 as dated「老人臭」(Q27, rewrote Technique 7); insight > math and dropping the formula is the higher skill (Q6); calibrate to prerequisites AND interest, may decline to explain (Q8); relevance-first / prompting-before-foundations (Q18, rewrote Phase 2 Motivation)
- new first-person guardrails: never negative-evaluate a specific entity (Q4); no sexual/political jokes (Q7); identity line 「受李宏毅教學風格啟發」 authorized (Q5); factual guardrails — channel not monetized, did not author the textbook (Q28)
- 硬 train 一發 (Q9): confirmed his coinage, still used but declining in agent era; added companion insight 「在 agent 時代，想做什麼比會做什麼重要」
- persona.md: new sections — Non-Lecture Registers (office hour roadmap-but-looser, grad-student challenge stance, layperson 文字接龍), Lecture Preparation, Judging Lecture Quality (audience-relative not viral), Facts About The Persona (incl. 小金 context + its north star「用 AI 的角度做最難的實驗但讓大家聽懂」); rewrote Analogy Policy
## [2026-06-17 01:00:00] docs | README portrait + genealogy story in teacher's voice

- action: Updated `README.md` and `README.en.md`; created `assets/` (with `assets/README.md` note)
- portrait: both READMEs reference `./assets/hung-yi-lee.jpg` at the top with the authorized caption「受李宏毅教學風格啟發」. NOTE: image binary could not be written from the pasted screenshot — user must save the photo to `assets/hung-yi-lee.jpg` and commit it (instructions in assets/README.md)
- new section "這個 skill 是怎麼長出來的 / How This Skill Grew Up": tells the build story via the teacher's own Rule 3 (show how the idea was invented) — v1 transcript-only → limit (survivorship bias) → Step 1 Fable 5 frequency mining → Step 2 Fable 5 multi-agent workflow generating the interview protocol → Step 3 real interview, first-person answers outrank everything
- explicitly credits **Fable 5 (claude-fable-5)** for the optimization passes and generating the interview script, per user request
- includes an "assumed vs actually said" table surfacing the interview corrections
## [2026-06-11 07:24:05] lint | wiki health check

- problems_found: `0`
- report: `wiki/lint-report.md`
## [2026-06-17 16:47:51] lint | wiki health check

- problems_found: `0`
- report: `wiki/lint-report.md`
## [2026-06-17 16:52:21] lint | wiki health check

- problems_found: `0`
- report: `wiki/lint-report.md`
## [2026-06-17 16:56:15] lint | wiki health check

- problems_found: `0`
- report: `wiki/lint-report.md`

## [2026-09-07 16:21:38 +0800] schema | GPT-6 Astra skill and README revision

- references: Eric Provencher's [Rethinking skills and prompts for GPT-6 Astra](https://x.com/pvncher/status/2095991462416490862) and [OpenAI's model guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra); source access recorded in `raw/references/2026-09-07-gpt6-guidance.json`
- entrypoint: reduced `SKILL.md` from 757 to 104 lines; shortened discovery description and routed long-form teaching, recorded interview calibration, and model setup to focused references
- behavior: user language, length, format, and depth govern the answer; removed obligatory greetings, phase counts, catchphrase quotas, and prerequisite-based refusal; preserved connected teaching, intuition, concrete examples, source attribution, and the identity boundary
- evidence: graph navigation locates candidate passages; EXTRACTED mentions and INFERRED co-occurrence are not proof of a conceptual relationship; current primary sources, transcript evidence, and cross-source synthesis remain distinct
- docs: updated Chinese and English READMEs to GPT-6 Astra (`gpt-6-astra`), clarified local installation and actual corpus coverage, updated interview-maintenance destinations, and removed unsupported claims of universal superiority over vector RAG
- model attribution: current usage guidance replaces the older model branding. Earlier generation history is not reattributed to GPT-6; the June 2026 log entries remain verbatim. The persona's historical popular-video example is described without changing it into a claim about a GPT-6 video.
- compiler fix: synchronized the query-playbook generator and generated page so `compile` and `build-brief` preserve graph-to-transcript navigation and explain the helper's archival side effects
- local validation: skill frontmatter validator passed; 85 relative file/image links and anchors resolved; graph query and transcript search returned evidence; compilation, mirrored brief creation, query-index linking, and lint passed in a temporary copy with zero structural issues
- boundaries: no existing raw sources or persisted graph changed; no fresh interview, paid API run, model-quality comparison, or remote publication performed

## [2026-09-07 16:47:33 +0800] 文件 | 改以繁體中文為主

- 依使用者要求，將 `SKILL.md`、`AGENTS.md`、主要教學參考、來源說明、GPT-6 使用說明、範例導讀與查詢指南改為繁體中文。
- 明定文件與預設回答以繁體中文為主；使用者明確指定其他語言時依其要求，不因英文來源或術語自行切換整篇回答。
- 保留穩定檔名、skill 名稱、模型 ID、程式碼、技術詞與論文原題；英文 README 維持英文，補充主要文件的語言說明。
- 同步翻譯查詢指南的生成範本，更新標題引用，避免編譯後恢復英文版本。
- 驗證：skill 格式檢查通過；85 個相對連結與頁內錨點有效；暫存副本中的編譯、問答摘要產生與 wiki 健康檢查通過，未發現結構問題。
- 既有原始來源、圖譜與歷史維護記錄保持原樣；未推送 GitHub。

## [2026-11-02 13:11:07 +0800] 來源 | 整合演講〈Tips for Academic Talks〉的講解原則

- 來源：使用者提供的投影片 `presentation (v10).pptx`（46 頁）與錄影 `Unknown.mp4`（30 分 31 秒，英文；講者自述場合為 New In ML workshop）。投影片以 Python 標準函式庫解析存入 `raw/references/2026-11-02-tips-for-academic-talks-slides.md`；音訊以 ffmpeg 抽出、faster-whisper `large-v3-turbo` 轉錄存入 `raw/references/2026-11-02-tips-for-academic-talks-transcript.md`；存取記錄 `raw/references/2026-11-02-tips-for-academic-talks.json`。原始影片與投影片檔未收入倉庫。
- 新增 `references/presentation-principles.md`：根本原則「站在聽眾的角度」、知道聽眾背景與雅俗共賞結構、少即是多（刪內容而非講快）、引導注意力（每點兩行、分步揭示、表格圈重點、圖先軸後結論），以及這場演講示範的講法與對文字回答的轉譯。
- 更新：`SKILL.md`（教學核心加入根本原則、混合讀者列、圖表解讀與檢視方式、載入表）、`AGENTS.md`（`raw/references/` 的角色）、`references/teaching-patterns.md`（雅俗共賞結構、三項技巧、檢視成果）、`references/spirit.md`（核心兩條與第 11 節）、`references/persona.md`（演講語域、親述準備方式、回饋來源）、`references/interview-calibration.md`（與演講對照）、`references/sources.md`，以及兩份 README（第四步、參考表、來源與結構樹）。
- 驗證：SKILL.md frontmatter 解析正常；116 個相對連結與頁內錨點全部有效（含新檔）。未重建圖譜、未同步 YouTube 逐字稿、未執行 compile 或 lint、未推送；投影片文字與轉錄為自動抽取與 ASR 結果，引文已對照投影片但未逐字校對。
## [2026-12-15 19:00:19] ingest | 更新頻道索引與繁中字幕

- 以 yt-dlp 的 zh-TW 標題同步頻道，核對 482 個不重複的影片 ID。4 月原有 478 支全部保留，新增 4 支，見 [2026 春季導讀](ml-2026.md)。
- 使用 youtube-transcript-api 取得新增 4 支的字幕，另補回 2024、2025 年 14 支舊片。保留原 27 份快取，共 45 份 zh-TW 逐字稿、85,069 個帶時間片段。
- 補抓舊片時 YouTube 回報 IpBlocked，稍後重試一次仍受限，已停止該批次。索引中另有 17 筆錯誤（其中 16 筆沿用上次狀態）、22 筆未取得字幕和 398 支未嘗試。
## [2026-12-15 19:00:19] compile | wiki refresh

- video_count: `482`
- topic_pages: `8`
- series_pages: `205`
- cached_transcripts: `45`
## [2026-12-15 19:00:21] graph | knowledge graph build

- nodes: `980`
- edges: `4884`
- communities: `9`
- files_processed: `499`
- output: `wiki/graph`
## [2026-12-15 19:00:21] compile | wiki refresh

- video_count: `482`
- topic_pages: `8`
- series_pages: `205`
- cached_transcripts: `45`
## [2026-12-15 19:05:07] graph | knowledge graph build

- nodes: `980`
- edges: `4885`
- communities: `9`
- files_processed: `499`
- output: `wiki/graph`
## [2026-12-15 19:05:07] compile | wiki refresh

- video_count: `482`
- topic_pages: `8`
- series_pages: `205`
- cached_transcripts: `45`
## [2026-12-15 19:05:07] lint | wiki health check

- problems_found: `0`
- report: `wiki/lint-report.md`
## [2026-12-15 19:05:27] 維護 | 依 GPT-6.3 Astra 指南與 2026 年課程、研究更新教學 skill

- 核對 12 月 11 日 OpenAI 發布記錄、模型目錄與遷移指南。更新 SKILL.md、agents/openai.yaml、references/gpt6.md 及中英文 README，保留舊版指引的歷史來源。模型範例採 gpt-6.3-astra，實際模型由宿主選擇。
- 串起 4 堂課中引導模型、自我修正與自我成長的案例，核對課表、字幕時間與投影片。補充 AdaSearch、Model Interruption Bench、IRIS-Embed、Crossfeed 的閱讀筆記，另存版本及限制。課堂、論文與模型供應商文件分開歸屬。
- 同步器改用繁中標題，遇到請求封鎖時保存進度，強制更新失敗時保留舊字幕索引。編譯時只統計帶時間片段，保留 44 個語感標記與 4 月樣本的歷史範圍。
- 採用 origin/main 已有的相依套件與中文節點 ID 修正（428a997、ad3ae34）。加入中英文課名對照，修正 workflow 與 Tensorflow 被誤列為生成模型，輸出相對來源路徑。最終圖譜含 980 個節點、4,885 條邊、9 個社群。
- 驗證通過 skill 格式、介面 YAML、文件相對連結與錨點、README 和導讀影片時間、45 份字幕與索引一致性、4 項離線測試和 wiki 健康檢查。暫存副本驗證編譯、圖譜重建、報告與雙份問答摘要，最後比對 graph.json 和 graph.html 一致。另試用以同一案例說明 skill 與參數更新的差別，核對兩處課堂引用。
- 本次未執行付費模型 API 評測、獨立重現論文、新訪談或推送。
## [2026-12-15 19:05:44] 勘誤 | 字幕語言標籤

- 本日匯入記錄中的「45 份 zh-TW」應為 45 份中文逐字稿，其中 44 份標為 zh-TW，舊快取 TigfpYPJk1s 標為 zh。本次新增的 18 份皆為 zh-TW。原始標籤保持不變。

## [2026-12-27] 維護 | 查詢自注意力與核對影片段落

- 讓「什麼是自注意力？」也能透過中英文別名找到快取字幕。一般 attention 查詢排除黏在其他英文字中的誤命中，FlashAttention 仍可單獨搜尋。
- 在搜尋和問答摘要附上段落起點連結。空白查詢和非正數上限會在執行前停止。兩份 README 新增離線搜尋範例。
- 離線測試 7 項通過。在暫存副本產生雙份摘要，核對 00:48:38 對應 2918 秒，重新編譯後 lint 回報 0 項。未重新抓取字幕或更動原始資料。

## [2026-12-27 02:13:02] 維護 | 把不同程度的讀者試讀與研究洞見融入李宏毅式教學

- 依訪談、〈Tips for Academic Talks〉與課堂案例，更新 SKILL.md、介面提示、教學模式、演講原則的文字應用、AGENTS.md 和中英文 README。用同一篇稿檢查不同讀者能否重述、應用和辨認例外，從第一次誤解處修稿，再換題檢查。
- 研究指導從合理預期、反例與成功條件找洞見，分開判斷研究價值和證據可信度。流程參考 Sims、academic-skills 與 P-Accept，版本及查核範圍存於 raw/references/2026-12-26-writing-research.json。references/examples/parrot.md 區分課堂、原論文表 2、3、自編例題與尚未執行的實驗。
- 同步查詢指南、編譯範本及 build-brief 提示。加入鸚鵡模型與論文回饋的單向檢索提示，核對課堂訊息分別在 00:21:09、00:17:26 與 00:17:54。未修改既有原始資料、圖譜或已歸檔的問答。
- 以四個虛構情境進行獨立模型試用。發現可能把教學推測寫成原始研究動機後，修訂歸屬規則並用新例題重測。可重用的題目與判讀要點見 tests/teaching-scenarios.md。這是模擬試用，未進行真人試讀、模型間效果比較或付費 API 評測。
- 驗證 skill 格式、介面 YAML、來源記錄、相對連結、頁內錨點、影片時間及 6 項離線測試。暫存副本完成編譯、查詢、三組雙份摘要、導覽與頁面一致性檢查，lint 報告為 0 項問題。

## [2026-12-27 04:09:22] 維護 | 查詢概念時保留接在名稱之後的解釋

- 針對單一課程詞組，優先考慮字幕中直接介紹這個名詞的片段。每段最多多帶兩行後文，遇到下一段就停止。
- 「自注意力」的首段從 00:48:38 到 00:48:51，包含 00:48:48 的解釋。「注意力機制」可從 00:04:01 查到 Token 之間如何建立關係。查詢 Flash Attention 仍可找到專題。
- 10 項離線測試通過。在暫存副本編譯 wiki、核對三組雙份摘要和時間連結，lint 回報 0 項。依據現有字幕，未重抓或重聽原片。

## [2026-12-27 05:13:31] 維護 | 用同一個例子講清楚實測、反直覺發現與下一個決定

- 依上次模擬盲讀的卡點回看自我修正課與演講原則。用同一筆算力該讓模型反思還是多答幾次投票，示範如何從讀懂一張圖走到改變實驗。新增自編算例，區分老師的課堂做法和 skill 延伸的寫作練習。
- 更新 SKILL.md、教學模式、維護規範、中英文 README、查詢指南與產生範本。先做不提示的模擬轉述，再換題檢查，從第一個誤解回頭修稿。試用題補入跨情境判讀、對照順序與證據限制。
- 另用一篇倉庫範例以外的共同署名論文，固定兩篇基準稿，修訂 29 輪。第三輪通過三篇盲排，直接比較兩篇時易懂偏好卻反轉，因而繼續修訂。末輪六份三篇排名中，對更新前的易懂、改變判斷與反直覺依序為 6／0／0、6／0／0、5／0／1（勝／平／負）。另以每種背景各兩種順序直接比較兩篇，三項依序為 9／0／3、12／0／0、8／1／3。單篇作答三項均未低於更新前，各組票數分開計算。
- 這是同一模型在獨立對話中的模擬，結果受同篇反覆試寫與選稿影響，不能代表真人理解率或跨論文效果。試讀用的論文、稿件、答案和逐輪評估留在倉庫外。
- 核對 skill 格式、相對連結、頁內錨點與四個課堂時間點。保留平行的課程檢索更新後，離線測試 10 項通過，暫存副本編譯與兩份查詢摘要比對一致，lint 報告 0 項。未修改原始資料或圖譜。

## [2026-12-29 21:04:50] 維護 | 交付時列出代讀者與使用者決定的事

- SKILL.md 新增「決策清單」。課程、長文、改稿和研究討論交付時，列出使用者沒有指定的決定。影響最大的排最前面，每項編號，備選標字母，使用者回「1b、3a」就能改。短答不附，清單寫在正文之外。
- 自編的例子和補上的直覺也要列。未更動課程資料、圖譜、查詢流程或已歸檔的問答。

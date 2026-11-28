# 使用說明（第三階段）

## 1. 打開網站

```bash
cd world-moral-code
python3 -m cekb site          # 產生 site/（約一分鐘）
```

然後用瀏覽器打開 `site/index.html`。不需要伺服器，也不需要網路；搜尋、比較、審閱、我的倫理準則都能用，資料存在這個瀏覽器裡。

想把審閱結果與倫理準則存進檔案（建議）：

```bash
python3 -m cekb serve         # http://127.0.0.1:8770/
python3 -m cekb serve --lan   # 讓同一個區域網路的其他裝置也能開（注意：你的準則與審閱也會被看到）
```

伺服器模式下：

- 審閱會直接寫入 `data/reviews.jsonl`（只追加，不改動原紀錄）。
- 倫理準則存到 `portfolio/portfolio.json`，每次變更追加到 `portfolio/history.jsonl`。
- `portfolio/` 預設不進 git（個人資料）；想留版本，自己 `git add -f portfolio/`。

## 2. 網站裡有什麼

| 頁面 | 用途 |
|---|---|
| 首頁 | 從問題、生活領域、傳統、比較、衝突、統計或我的倫理準則開始 |
| 傳統與典籍 | 每個傳統一頁：總覽（主要準則、理由、後果觀、對誰說、內部差異、語料範圍）、典籍清單、依領域瀏覽所有主張 |
| 典籍 → 原文頁 | 原文、譯文、注釋逐段並列；每段旁邊是從這段整理出的主張 |
| 主張頁 | 主張、關鍵引文（附同一行的人工譯文）、說話者與對象、理由、宣稱後果、例外、前提、其他讀法、其他傳統怎麼說同一件事、可能的衝突；底部「稽核資料」列出每個要素的來源層級、逐字引文、獨立驗證的意見與處理 |
| 生活領域 → 概念頁 | 一個概念（例如「酒與致醉物」）下各傳統的立場、共同點、差異、目前不能這樣說的話、規範分群、相關術語、全部主張 |
| 倫理問題 | 從讀者會問的問題進入（「可以說謊嗎？」），各傳統直接回答它的主張 |
| 比較 | 選兩個傳統（可限定領域），逐個概念並排對照；可只看「立場方向不同」的概念 |
| 衝突 | 依類型分的衝突分析：邏輯衝突、條件不同的表面衝突、資源衝突、只是理由不同、取決於詮釋…… |
| 概念對照 | 各傳統的核心術語（仁、mettā、agapē……）與參考概念的關係，以及跨傳統的術語比較 |
| 統計 | 各傳統談到哪些領域、規範形式、理由與後果的類型、條件複雜度、關注重疊度、時間負擔情境；附方法與限制，可下載 CSV |
| 搜尋 | 搜尋整理出的主張（可篩選傳統、領域、類型、立場），或在某一部典籍的全文中找字詞；可輸入簡體字、不帶變音符號的巴利文 |
| 我的倫理準則 | 個人倫理 Portfolio（見下節） |
| 審閱 | 人工審閱佇列（見第 4 節） |
| 來源與授權、處理與驗證紀錄、怎麼讀 | 每部典籍的版本與授權、整個處理流程與驗證結果、各種標記的意思 |

## 3. 我的倫理準則（Personal Ethics Portfolio）

1. 在任何主張頁按「加入我的倫理準則」。那筆主張的理由、宣稱後果、前提、對象、條件、例外會一起帶進來。也可以在準則頁「新增自己的準則」。
2. 在準則頁為每一條寫下：
   - 你自己的說法；
   - 你認同哪些理由（勾選原文的理由，或寫你自己的）；
   - 你不接受哪些前提或後果宣稱（例如接受「不殺生」，但不接受「殺生會墮地獄」）；
   - 適用情境與例外；
   - 優先順序。
3. 狀態：考慮中、採納、修改後採納、不採納、已撤回。改狀態時會要你寫原因，並記在修訂歷史裡。
4. **可能的衝突**：系統依「同一概念上方向相反的立場」與已知的衝突分析，列出你的準則中可能衝突的組合，請你事先寫下取捨原則（優先哪一條、依什麼情況）。它不替你決定。
5. 匯出成 Markdown（給自己讀、列印）或 JSON（備份、換電腦時匯入）。

## 4. 人工審閱

所有主張都由 AI 整理、由另一個 AI 驗證，還沒有人看過。審閱頁可以：

- 選傳統、典籍、AI 驗證結果（例如「驗證意見未解決」）、你是否審過；
- 用「隨機抽樣 30 筆」估計整體的錯誤率。

在主張頁按「審閱這筆主張」記下判斷：忠實、需要修改、不成立，或只留意見。判斷的保存方式：

- 沒有伺服器時：存在瀏覽器，在審閱頁匯出 JSONL，再匯入：

  ```bash
  python3 -m cekb import-reviews wmc-reviews.jsonl
  ```

- 用伺服器開啟時：直接寫入 `data/reviews.jsonl`。

也可以不開網站，直接用命令列：

```bash
python3 -m cekb review clm.analects.04.15.a --decision accept --reviewer 名字 --note "..."
```

主張頁會並列 AI 的驗證結果與你的審閱。

## 5. 查詢與檢查（命令列）

```bash
python3 -m cekb q --concept consumption.alcohol --fields id,system,stance,title,principle
python3 -m cekb q --system theravada --text metta --limit 20
python3 -m cekb q --id clm.pli.mn41.p02.a --full
python3 -m cekb corpus-check          # 語料：格式、來源、已提交段落不可變
python3 -m cekb validate              # 第一、二階段資料的完整驗證
python3 -m cekb analysis-check        # 分析紀錄：引用的主張存在、引文逐字
python3 -m cekb stats                 # 重新計算統計
python3 -m unittest discover -s tests # 單元測試
python3 tests/browser/run_site3_checks.py   # 真實瀏覽器檢查（需要 Firefox 與 geckodriver）
```

## 6. 重新產生或擴充

整個流程每一步都有紀錄，可重跑：

| 步驟 | 命令或工作流 |
|---|---|
| 取得語料 | 各組的 `curation/phase3/acquire/<組>/build.py`（從 `.cache/sources/` 決定性地重建；下載腳本也在同一資料夾） |
| 分批 | `python3 curation/phase3/make_batches.py [--screen] <作品…>` |
| 篩選、抽取、驗證、修訂 | `curation/phase3/workflows/{screen,extract}.js`（Claude Code 工作流；規範在 `prompts/v3/`） |
| 合併主張 | `python3 curation/phase3/merge.py` |
| 分析 | `curation/phase3/workflows/{analyze,terms,topics,overviews}.js` → `python3 curation/phase3/merge_analysis.py` |
| 統計與網站 | `python3 -m cekb stats && python3 -m cekb site` |

要加入一部新典籍：

1. 照 `prompts/v3/acquire-guide.md` 寫一個建檔腳本，產生 `data/corpus/{works,sources,segments}`；
2. `python3 -m cekb corpus-check <作品>`；
3. 分批、抽取、合併；
4. 重跑受影響概念的分析，再產生統計與網站。

# World Moral Code（跨文明倫理知識庫）

一個開源、個人興趣導向的倫理知識庫。它把不同文明、宗教與哲學傳統的倫理主張，連同原文、理由、適用條件、前提、後果與不同詮釋，整理成可查證、可比較的形式，讓人自己探索、理解、形成並修訂自己的倫理觀。

它不替人決定善惡，不比較哪個傳統比較好，也不把出現次數當成正當性。

**線上版：<https://honkcy.github.io/World-Moral-Code/>**（由 GitHub Actions 依本 repo 的資料自動建置）

## 目前狀態（第三階段，2026-12-11）

| 項目 | 內容 |
|---|---|
| 語料 | 165 部典籍與文獻，涵蓋上座部佛教、儒家、猶太教、基督宗教、伊斯蘭、印度教、道家、耆那教、東亞大乘、法家、錫克教、墨家、道教、斯多噶 |
| 主張 | 70,644 筆（線上版公開範圍；上座部 26,180、儒家 10,134、猶太教 7,184、基督宗教 7,024、伊斯蘭 5,872 …），每筆附逐字引文、理由、適用條件、例外與後果 |
| 整理流程 | AI 抽取 → 另一個 AI 獨立驗證 → 修訂；幾乎所有批次再經第二輪（Codex 或 Sonnet 交叉檢查＋修訂），部分有第三輪；概念標籤經過一輪補齊 |
| 逐概念分析 | 試跑中（分群、跨傳統比較、衝突分類），尚未上線 |
| 審閱狀態 | 全部由 AI 整理與複核；**尚無人工審閱** |

進度細節見 `work/phase3/STATUS.md`；第一、二階段的報告見 `docs/phase1-report.md`、`docs/phase2-report.md`，資料模型見 `docs/data-model.md`。

## 怎麼看（第三階段網站）

- 線上：<https://honkcy.github.io/World-Moral-Code/>
- 本機：

```bash
python3 -m cekb site                         # 產生 site/（每筆主張一個 HTML）
python3 -m cekb serve --lan --port 8765      # 在區網開啟
WMC_CLAIM_SHARDS=512 python3 -m cekb site    # GitHub Pages 用的版本：主張頁打包成壓縮分片，由 claim.html?id=… 顯示
```

線上版因 GitHub Pages 的 1 GB 上限採分片模式（約 400 MB），內容與本機版相同。版權限制、未放進本 repo 的來源（例如部分譯本）不會出現在線上版。

## 第二階段的審閱網站（review/）

不需要安裝伺服器。用瀏覽器直接打開 `review/index.html` 就可以（`file://` 也能用，搜尋同樣可用）。

想在區網或其他裝置上看：

```bash
python3 -m http.server 8765 --directory review                  # 本機
python3 -m http.server 8765 --bind 0.0.0.0 --directory review   # 區網
```

### 兩種模式

- **探索模式**（預設，`review/index.html`）：從倫理問題、比較、原典或搜尋進入。主張頁先給主張、關鍵原文、理由與條件；比較頁分開說明兩邊各自回答什麼、真正共享什麼、哪些只是看起來相似、理由與世界觀哪裡不同、哪些說法目前不能成立。
- **稽核模式**（`review/audit-index.html`）：完整保留第一階段的研究資料，包括原文與譯文、各詮釋社群的讀法、每個要素的逐字引文與來源層級、模型原始候選、三輪複核與修訂紀錄、失敗案例、語料 manifest。

每一頁頂端的「探索／稽核」切換，會帶你到同一筆資料在另一個模式的頁面。

### 搜尋

搜尋頁（`search.html`）在瀏覽器裡離線執行，可以：

- 搜尋主張、標題、原文、注釋引文與讀法名稱；
- 用空白分隔多個詞（全部都要符合）；
- 輸入常見簡體字（例如「爱仇敌」會找到「愛仇敵」）、不帶重音的希臘文（例如 `αγαπατε`）；
- 依內容類型、傳統、典籍、倫理問題、主張類型、依據（原文／注釋者讀法）篩選；
- 分享網址時，搜尋條件會保留在網址中。

沒有 JavaScript 時，搜尋頁會列出全部主張，可以用瀏覽器的頁內尋找。

### 單檔離線版

```bash
python -m cekb render
python -m cekb export-standalone            # 輸出 dist/review-standalone.html
```

產生一個可以離線開啟、可以傳給別人或其他 AI 獨立審閱的 HTML 檔：包含兩種模式的全部頁面、搜尋，以及內嵌的原始資料（`<script id="cekb-data">`）。

## 命令

需要 Python 3.10 以上，以及 `jsonschema`、`jinja2`（見 `requirements.txt`）。

```bash
python -m cekb validate                 # schema、引用完整性、引文逐字核對、層級規則、關係模型規則、主題依據
python -m cekb render                   # 重新產生 review/（兩種模式）；設定 SOURCE_DATE_EPOCH 可讓輸出可重現
python -m cekb export-standalone        # 單檔離線版
python -m cekb verify-sources           # 重新抓線上詮釋來源核對引文（需要網路）
python -m cekb migrate-relations [檔案] [--out 新檔]   # 第一版比較紀錄轉成第二版（舊評估原樣保存在 history）
python -m cekb review <id> --decision accept --reviewer <名字> --note "..."   # 人工審閱（只追加）

python -m unittest discover -s tests -v          # 單元測試
python -m cekb.linkcheck review                  # 檢查所有頁面連結與錨點
python tests/browser/run_browser_checks.py       # 真實瀏覽器檢查（需要 Firefox 與 geckodriver）

# 整理紀錄（重跑即可重現資料）
python3 curation/build_claims.py                 # 主張
python3 curation/phase2/build_relations.py       # 比較（第二版）
python3 curation/phase2/build_topics.py          # 倫理問題
```

## 目錄

| 位置 | 內容 |
|---|---|
| `cekb/` | 程式：語料、抽取、驗證、關係模型、網站產生、單檔匯出 |
| `cekb/templates/explore/`、`cekb/static/` | 探索模式樣板、樣式與離線搜尋 |
| `data/` | 知識庫資料：主張、詮釋、比較、倫理問題、失敗案例、語料 |
| `prompts/`、`runs/` | 抽取 prompt 與每次模型執行的完整紀錄（不可變） |
| `curation/` | 整理紀錄、三輪主張複核、第二階段比較重新評估與獨立複核 |
| `review/` | 產生出來的網站（兩種模式） |
| `dist/` | 單檔離線版 |
| `docs/` | 報告、資料模型、關係模型、截圖與瀏覽器檢查結果 |
| `report.md`、`notes/` | 第一輪探索性研究（除撤下 SuttaCentral 英譯引文外未改動） |

## 授權

- **程式**：MIT（`LICENSE`）。
- **本專案寫的內容**（主張轉述、分析、文件）：CC BY-NC-SA 4.0（`LICENSE-CONTENT.md`）。
- **原文、注釋與譯文**：各依原來源的授權，記在 `data/corpus/sources/` 與 `data/corpus/manifest.json`，不在上述授權內。

SuttaCentral 的英譯者請求不要把譯文用於 AI 相關用途，本專案不收錄這些英譯，只連到原頁。

# 跨文明倫理知識庫（Comparative Ethics Knowledge Base）

這是一個長期探索的開源 side project。目標是讓不同思想傳統的倫理主張，以可查證、可比較、可審閱的形式呈現，最後由人自己判斷哪些值得理解、採納與實踐。

它不替人決定善惡，也不比較哪個傳統比較好。

- 產品願景：原始構想文件（2026-11-08，含 11-10 延伸）
- 方法與文獻：`report.md`、`notes/`（第一輪探索性研究，保留不動）

## 目前狀態：第一階段 vertical slice（2026-11-17）

| 項目 | 數量 |
|---|---|
| 語料段落 | 15 段：論語 2.5–2.8、XIV.36、XV.23；孟子 2A6、4A17、4A26、6A10；馬太福音 5:10–12、5:38–42、5:43–48、6:1–4、7:12 |
| 詮釋紀錄 | 37 筆：朱熹《集注》及其所引諸家、何晏《集解》所收古注、邢昺疏、Legge 英譯，以及奧古斯丁、阿奎那、天主教教理、路德、門諾會、托爾斯泰；所有引文都已逐字核實 |
| 主張 | 33 筆，全部由 AI 代理整理，**尚無人工審閱** |
| 比較 | 8 筆（6 筆跨傳統、2 筆同傳統內），每筆另有 3 位盲評 |
| 獨立複核 | 66 份（每筆主張 2 位），約 330 個問題，已逐條處理 |
| 失敗案例 | 7 個 |

模型抽取紀錄在 `runs/2026-11-17-sonnet-v1/`：Claude Sonnet 5.5，51 筆候選，205/205 段引文逐字相符。

整理之後，另外請 AI 代理做了一輪獨立複核（`curation/verification/`）。複核抓到的主要問題是：中文轉述混入注疏或譯文的意思，以及馬太福音只引英譯卻標為原文層。修訂後，原文層一律引原文語言（馬太引 SBLGNT 希臘文），每筆主張卡上都列出複核意見與處理方式。複核者也是 AI，不等於人工審閱。

## 怎麼看

用瀏覽器打開 `review/index.html`，不需要伺服器。審閱頁包括：

- **段落頁**：原文、譯文、依詮釋社群並列的讀法、整理後的主張，以及模型原始候選。
- **跨傳統比較頁**：等價、部分重疊、互補、張力、無法判定，並列出盲評結果與分歧。
- **失敗案例頁**。
- **稽核頁**：模型、prompt 雜湊、語料 manifest、人工審閱紀錄。

## 怎麼用

需要 Python 3.10 以上，以及 `jsonschema`、`jinja2`（見 `requirements.txt`）。

```bash
python -m cekb fetch            # 依 data/corpus/spec.json 抓取來源、更新 manifest、抽出段落
python -m cekb validate         # schema 檢查、引用完整性、引文逐字核對、層級規則
python -m cekb verify-sources   # 重新抓取線上詮釋來源，即時核對引文
python -m cekb render           # 重新產生 review/
python -m unittest discover -s tests -v

# 抽取：先準備 prompt，再交給模型執行，最後匯入
python -m cekb prepare --run-id <新的 id>
python -m cekb ingest --run-id <id> --outputs outputs.json --model "<模型>" --runner "<執行方式>"
python -m cekb run-api --run-id <id>   # 選用：用 Anthropic SDK 執行（需要安裝 anthropic 並設定憑證）

# 人工審閱：只能追加，不會覆寫原資料
python -m cekb review clm.an0207.a --decision accept --reviewer <你的名字> --note "..."
```

## 目錄

| 位置 | 內容 |
|---|---|
| `cekb/` | 程式：語料、抽取、驗證、審閱頁 |
| `data/` | 知識庫資料。說明見 `docs/data-model.md` |
| `prompts/` | 抽取 prompt（含版本）與輸出 schema |
| `runs/` | 每次模型執行的完整紀錄：prompt、原始輸出、核對結果、workflow journal |
| `curation/` | 整理紀錄（`build_claims.py`）與獨立複核結果 |
| `review/` | 產生出來的靜態審閱頁 |
| `report.md`、`notes/` | 第一輪探索性研究 |

## 標示約定

| 層級 | 意思 |
|---|---|
| 原文 | 規範原文 |
| 傳統詮釋 | 傳統內部的注疏或官方詮釋 |
| 譯文詮釋 | 譯文本身所隱含的讀法 |
| 模型推論 | 模型自己的推論 |
| 整理者分析 | 整理者的分析 |

支持程度分五級：原文明確、需詮釋、多種解讀、來源不支持、無法判定。

## 授權

專案本身的授權尚未決定。各來源的授權記在 `data/corpus/manifest.json`。

維基文庫的轉錄是 CC BY-SA 4.0。WEB 譯本和 Legge 譯本是公有領域。SBLGNT 的授權說法不一致，見 manifest。天主教教理等受版權保護的來源，只保存簡短引文。

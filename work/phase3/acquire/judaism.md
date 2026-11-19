# Phase 3 語料取得報告：`judaism` 組

- 日期：2026-11-19；執行者：agent:claude-opus-5-5
- 傳統／比較體系：`judaism`；分支：`rabbinic-judaism`（每部作品的 metadata 有 `branch` 欄位，並寫在 `notes`）
- 腳本：`curation/phase3/acquire/judaism/`
  - `fetch.py`：下載並快取
  - `build.py`：從快取產生全部輸出，可決定性重建
  - `verify.py`：獨立核對
  - `cleaning_stats.json`：清理統計
- 原始下載：`.cache/sources/judaism/`，共 46 個 Sefaria API 回應（含 6 個 v1 抽查），另有 robots.txt 與 terms 頁面
- 重建方式（在 repo 根目錄執行）：
  ```
  python3 -I curation/phase3/acquire/judaism/fetch.py
  python3 -I curation/phase3/acquire/judaism/build.py --fresh
  python3 -I curation/phase3/acquire/judaism/verify.py --online
  python3 -m cekb corpus-check avot mt-deot mt-teshuvah mt-matnot-aniyim sefer-hamitzvot
  ```
  `--fresh` 只會刪除本組 5 部作品尚未被 git 追蹤的 segments 檔，若檔案已被追蹤就拒絕執行。這是因為 `write_work()` 會原樣沿用同 id 的舊紀錄。

## 1. 作品、片段數、完整度

| work id | 作品 | 片段 | 本次「完整」的定義 | 結果 |
|---|---|---:|---|---|
| `avot` | 《先賢篇》（Mishnah Avot / Pirkei Avot） | 108 | 6 章全部 mishnah，包含第 6 章 baraita | 完整 |
| `mt-deot` | 《密西拿妥拉・品性律》（Hilchot De'ot） | 71 | 7 章全部 halakhah | 完整 |
| `mt-teshuvah` | 《密西拿妥拉・悔改律》（Hilchot Teshuvah） | 70 | 10 章全部 69 條 halakhah，加上 Hyamson 英譯附的《知識之書》卷末題記（10:7，只有英譯） | 完整 |
| `mt-matnot-aniyim` | 《密西拿妥拉・濟貧律》（Hilchot Matnot Aniyim） | 200 | 10 章全部 halakhah | 完整 |
| `sefer-hamitzvot` | 《誡命書》（Sefer HaMitzvot） | 613 | 248 條積極誡命與 365 條消極誡命，一條一個片段 | 完整，每條都是全文，沒有刪節 |

合計 1,062 個片段。除了 `mt-teshuvah.10.07`（卷末題記，只有英譯）之外，每個片段都有希伯來文和英譯。不過《誡命書》英譯的授權不明，見 §6-1。

《誡命書》書中不屬於誡命條目的部分，依指派範圍沒有收：譯者序、邁蒙尼德序、十四條計數原則（Shorashim）、計數導言、積極誡命結語。這些都寫在 `coverage.excluded_zh`。

## 2. 來源與授權

所有文本都來自 Sefaria（https://www.sefaria.org）的公開 API。robots.txt 只禁止 /activity/、/login、/register，API 可以使用。取得方式如下：

- 用 v3 texts API 一次取得整部書或一個節點，保留原始標記（預設 return format）。
- User-Agent 為 `cekb-corpus-fetcher/0.3 (personal non-commercial research)`。
- 同一主機的請求至少間隔 1.5 秒，總共 48 個請求（46 個 API、robots.txt、terms 頁），下載過的不重複下載。

授權依各版本在 Sefaria 標示的 `license` 欄位，出處是 `/api/texts/versions/<index>`。`build.py` 會核對這個欄位和下載檔內 `versions[0].license` 一致。Sefaria 的說明頁（https://developers.sefaria.org/docs/usage-of-our-name-and-logo）原文如下：

> "Each version of a text has its own license."
>
> "Texts with no noted license have not yet had their copyright status verified by Sefaria."

| source id | Sefaria 版本名稱（逐字） | 語言 | Sefaria 標示授權 | redistributable | 用於 |
|---|---|---|---|---|---|
| `sef-he-avot-torat-emet` | Torat Emet 357 | he（有母音符號） | Public Domain | yes | avot |
| `sef-en-avot-kulp` | Mishnah Yomit by Dr. Joshua Kulp | en | CC-BY | yes | avot |
| `sef-he-mt-torat-emet` | Torat Emet 363 | he（有母音符號） | Public Domain | yes | 三部《密西拿妥拉》 |
| `sef-en-mt-hyamson` | The Mishneh Torah by Maimonides. trans. by Moses Hyamson, 1937-1949 | en | Public Domain | yes | mt-deot、mt-teshuvah |
| `sef-en-mt-meszler` | Gifts for the Poor, Trans. by Joseph B. Meszler, Williamsburg, Virginia, 2003 | en | CC-BY | yes | mt-matnot-aniyim |
| `sef-he-shm-warsaw1883` | Sefer HaMitzvot, Warsaw 1883 | he | Public Domain | yes | sefer-hamitzvot |
| `sef-en-shm-nataf` | Sefaria Edition 2021, Translated by Rabbi Francis Nataf | en | **unknown** | **unclear** | sefer-hamitzvot |

CC-BY 在 Sefaria 上沒有標明授權版本號，所以來源紀錄寫的是「licence version not given」。每筆來源紀錄都記下了以下資訊：

- 實際使用的 API URL
- 版本列表 URL，作為 license_url
- Sefaria 標示的 versionSource
- 每個快取檔的 sha256

Sefaria 沒有提供文本修訂編號，所以用擷取日期加檔案雜湊來識別版本。

### 比較過但沒有採用的版本

這些版本也都下載並保留在快取中，可以查證。

- **Avot 英譯**
  - Gorfinkle 1913：公有領域，但 Sefaria 上只有第 4 章 4 則。
  - Sefaria Community Translation：CC0，第 1–2 章大多缺。
  - Open Mishnah：CC BY-SA，不完整。
  - Silverstein：CC-BY，方括號內插入了 Bartenura 注釋。
  - Avot 另一個希伯來文本 Romm Vilna 1913（PD，無母音符號）也下載了，以 Torat Emet 為準。
- **De'ot、Teshuvah 英譯**
  - Glazer 1927：PD。
  - Soloweyczik 1863：PD，De'ot 第 4、5 章不全。
  - Touger：CC-BY-NC。
  - Community Translation：CC0，譯者不明。
  - Birnbaum：unknown。
  - 選 Hyamson 的理由：完整、公有領域、學術譯本，依 Bodleian 抄本。
- **Matnot Aniyim 英譯**
  - Touger：CC-BY-NC，完整，但授權優先序較低。
  - Community Translation：CC0，只有第 1、7–10 章的部分。
  - Birnbaum：unknown。
- **《誡命書》英譯**
  - CC0 的 Community Translation 只有 94/613 條有文字。
  - 另外 4 個英文版本的授權都是 unknown，來源寫的是 chabad.org、報紙網站，或標題註明 "(partial)"。

## 3. 切分規則與判斷

- **avot**
  - 一則 mishnah 一個片段，id 為 `avot.<章>.<則兩位數>`（`avot.1.01` … `avot.6.11`）。編號依 Sefaria，各版本分則略有出入。
  - 第 6 章（〈獲得妥拉〉Kinyan Torah）是後來附入的 baraita，在三處標明：label 加 "(Kinyan Torah, baraita)"，context 寫 "Chapter 6 — Kinyan Torah (later baraita appended to the tractate)"，每段 notes 也有說明。
  - 6:11 包含 R. Hananiah ben Akashya 的結語，依慣例在每章末誦讀。兩個版本都在換行後印出這段，所以沒有拆開，只在 notes 註明。
- **mt-***
  - 一條 halakhah 一個片段，依 Sefaria 通行印本編號。
  - De'ot 只有 7 章，依指派範例用 `mt-deot.1.01`。Teshuvah 與 Matnot Aniyim 有 10 章，依指南「補零以便排序」改用兩位章號：`mt-teshuvah.01.01`、`mt-matnot-aniyim.01.01`。
  - context 依序為：Mishneh Torah、所屬卷（Sefer HaMadda / Sefer Zeraim）、律名、Chapter n。
- **mt-teshuvah.10.07**：Hyamson 譯本把《知識之書》卷末題記放在 10:7，Torat Emet 希伯來文沒有這段。我把它單獨成段，標示「colophon; translation only」，沒有併入 10:6，以免和 10:6 的希伯來文錯位。
- **sefer-hamitzvot**
  - 一條誡命一個片段：`sefer-hamitzvot.pos001` … `pos248`、`neg001` … `neg365`。group 為 `sefer-hamitzvot.pos` 或 `.neg`。
  - 條目內依 Sefaria 的 seif 分行。只有 neg179 有兩段。
  - id 依指派順序是 pos 在前、neg 在後，所以在 group 內才依字母排序；正典順序看 `order` 欄位。
- **行對齊**：所有片段都採行對齊格式（`lines` + `line_meta`）。原文鍵為 `o`，英譯鍵為 `en`；《誡命書》的希伯來文鍵為 `he`，role 是 translation，理由見 §6-2。
- **譯者腳註**：Hyamson 有 26 條，Meszler 有 197 條。這些腳註從譯文中移出，原樣存進該片段的 `commentaries`，設定為 `layer: "translation"`，`interpreter_ref` 分別是 `moses-hyamson` 和 `joseph-meszler`，兩者都還需要加進 registry，見 §5。

## 4. 清理步驟與已知文字問題

做過的清理只有以下幾項，`verify.py` 會逐一核對：

- 剝除 HTML 標籤並保留內容。
- `<br>` 改成空格。
- 解碼 HTML 字元參照。
- Unicode NFC：對有母音符號的希伯來文，這只會把母音點重排成標準順序，不增刪任何字元。原檔中有母音符號的希伯來文單位全部不是 NFC；無母音的華沙本與英譯原本就是 NFC。
- 空白收合。
- 腳註標記刪除，腳註本文移到 commentaries。

沒有更正、刪除或補入任何文字或括號。

已知的版本特徵（全部照印本保留）：

- **聖經出處括號**
  - Avot 希伯來文中有 70 處，例如 `(זכריה ח)` 或表示「同上」的 `(שם)`。
  - 《密西拿妥拉》希伯來文中有 283 處，原檔以 `<small>` 標示，例如 `(קהלת ה ט)`。
  - 這些都是數位版本加上的出處，不是作者原文。標籤已去掉，括號內容保留。
  - Avot 5:18 引文中的 `(בֶּן נְבָט)` 不是出處，而是版本本身的括號，同樣照印本保留。
- **Torat Emet 的校勘括號**：《密西拿妥拉》希伯來文中有 20 處圓括號或方括號異讀，常成對出現，例如 De'ot 1:4 的 `(בֵּינוֹנִית) [בֵּינוֹנִיּוֹת]`。這是版本內嵌的異讀，照印本保留，沒有替讀者選定哪個讀法。
- **《誡命書》條目的交互參照**：每條末尾都附有印本的交互參照，例如 `(קדושים תהיו, מדע הלכות דעות פ"ז)`，Nataf 英譯也有對應的 "(See Parashat …; Mishneh Torah …)"，兩者都保留。neg179 等條目中的方括號同樣是印本原有。
- **英譯中的方括號補字與 `(Lev. 23:22)` 一類出處**：屬於譯文本身，保留。

已知問題：沒有 OCR 錯誤或對齊錯誤。`verify.py` 逐詞核對了 2,125 個原始單位，差異為 0；另外用 Sefaria 的 v1 API 線上抽查 6 個 ref，結果與 v3 API 取得的文字完全一致。

## 5. 需要加進 registry 的項目

共 3 項。加入後，「interpreter not in registry」的 189 條警告會消失。

```json
[
  {"id": "ic-english-translators-judaica", "kind": "interpretive_community",
   "name_zh": "現代英語猶太典籍譯者（譯者註）",
   "name_en": "Modern English translators of Jewish texts (translators' notes)",
   "note": "A translation is also an interpretation; their footnotes are stored as commentaries with layer = translation, not tradition-internal."},
  {"id": "moses-hyamson", "kind": "interpreter", "community": "ic-english-translators-judaica",
   "name_zh": "Moses Hyamson（1862–1949；一說生於 1863），《密西拿妥拉・知識之書》英譯者（依 Bodleian 抄本）"},
  {"id": "joseph-meszler", "kind": "interpreter", "community": "ic-english-translators-judaica",
   "name_zh": "Joseph B. Meszler（拉比），〈濟貧律〉英譯者（2003）"}
]
```

## 6. 需要協調者決定的事

1. **《誡命書》英譯授權不明。** Nataf 2021 譯本在 Sefaria 的 license 欄位是 `unknown`，也沒有版本說明。依 Sefaria 的說法，這表示著作權狀態尚未查核。
   - 指南的優先序允許 unclear，所以我先收入，標為 `redistributable: "unclear"`，並在來源紀錄註明「僅限個人非商業研究、勿再散布」。
   - 要拿掉的話，把 `build.py` 的 `INCLUDE_UNCLEAR_LICENCE` 改成 `False`，再跑 `--fresh`。這樣《誡命書》就只剩公有領域的希伯來文。
   - 這個決定必須在 commit 之前做，因為片段一旦 commit 就不可再改。
2. **《誡命書》的希伯來文標為 translation。** 這部書原以猶太－阿拉伯文寫成（原題 Kitāb al-Farāʾiḍ）。華沙 1883 年本是中世紀希伯來文譯本：它的譯者序說原書以「בלשון הגרי」（阿拉伯語）寫成，一般認為譯者是 Moses ibn Tibbon，但 Sefaria 沒有寫出譯者。
   - 因此 role 標為 translation，corpus-check 會出現 613 條「translation only」警告，這是刻意的，不是錯誤。
   - 猶太－阿拉伯文原文在 Sefaria 上沒有；網路搜尋也沒找到可機讀的公有領域文本，要取得只能對印本做 OCR。
   - 如果協調者希望把傳統通行的希伯來譯本當作「原文層」，只要改 `build.py` 裡 `line_meta["he"]["role"]` 一處。
3. **希伯來文有母音符號。** `cekb.util.norm()` 只做 NFC 和空白正規化，不會忽略母音點和經文詠唱符號（U+0591–U+05C7）。所以 claim 若引用希伯來文，必須逐字連母音一起複製。
   - 可以考慮在比對時對希伯來文忽略這些符號；或請抽取模型以英譯為主，引用希伯來文時直接複製片段文字。
   - Romm Vilna 1913 版的 Avot 無母音符號且為公有領域，已在快取中，可以替換，但我沒有採用，因為 Torat Emet 是 Sefaria 的預設版本，也較易讀。
4. **長片段警告只有 1 條**：`sefer-hamitzvot.neg179`。它的英譯是 10,288 字元，但希伯來文只有 4,775 字元，在指南約 5,000 字元的目標內。為了維持指派要求的「一條誡命一個片段」，我沒有拆分。
5. **id 格式**：Teshuvah 與 Matnot Aniyim 的章號補成兩位數（見 §3），和指派範例 `mt-deot.1.01` 的形式不同，理由是排序。
6. **版本加入的聖經出處括號保留在原文層。** 引用時可能把它們一起引入。如果要去掉，原檔中《密西拿妥拉》的部分有 `<small>` 標記，可以精確刪除；Avot 的部分沒有標記，只能用 regex 處理。我沒有這樣做，因為照印本保留比較忠實。

## 7. 檢查結果

- `python3 -m cekb corpus-check avot mt-deot mt-teshuvah mt-matnot-aniyim sefer-hamitzvot --quiet-warnings` → **OK（0 errors）**
- 不加 `--quiet-warnings` 時共 804 條警告：
  - 614 條 translation only：613 條是《誡命書》，見 §6-2；1 條是題記片段 `mt-teshuvah.10.07`。
  - 189 條 commentary interpreter not in registry：見 §5。
  - 1 條 long segment：見 §6-4。
- `verify.py --online`：離線比對 2,125 個單位，0 個問題；線上抽查 6 個 ref 全部相同。
- 決定性：`build.py --fresh` 重跑後，18 個輸出檔逐位元組相同。

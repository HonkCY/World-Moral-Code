# Phase 3 語料取得報告：`hinduism` 組

- 日期：2026-11-19；執行者：agent:claude-opus-5-5
- 傳統／比較體系：`hinduism` / `hinduism`。各作品的學派寫在 work `notes` 第一條（《薄伽梵歌》Vedānta / bhakti；《摩奴法論》與兩部法經 dharmaśāstra；《瑜伽經》Yoga；三部奧義書 Vedānta；《維杜羅治世箴言》Itihāsa）。
- 腳本：`curation/phase3/acquire/hinduism/`
  - `fetch.py`：下載並快取（同一主機間隔 ≥ 2 秒，User-Agent `cekb-corpus-fetcher/0.3 (personal non-commercial research)`）
  - `build.py`：從快取產生全部輸出（決定性：連跑兩次，輸出的 sha256 相同）
  - `verify.py`：獨立核對逐字性與完整性（目前 `problems: []`）
  - 各作品模組：`gita.py`、`gita_src.py`、`manu.py`、`grouping.py`、`dharmasutra.py`、`yoga.py`、`abbyy.py`、`upanisad.py`、`vidura.py`、`vidura_src.py`、`common.py`
  - `build_summary.json`：統計與清理計數
- 原始下載：`.cache/sources/hinduism/`（GRETIL 12 檔、archive.sacred-texts.com 約 190 頁、archive.org 的 Woods 掃描 OCR 2 檔，以及授權說明頁）。`derived/woods_abbyy_lines.json` 是從 ABBYY OCR 衍生的中間檔，若刪除，build 會重建。
- 重建方式（在 repo 根目錄執行）：
  ```
  python3 -I curation/phase3/acquire/hinduism/fetch.py
  python3 -I curation/phase3/acquire/hinduism/build.py
  python3 -I curation/phase3/acquire/hinduism/verify.py
  python3 -m cekb corpus-check gita manu apastamba-ds gautama-ds yoga-sutra upanisad-tait upanisad-isa upanisad-brhad5 vidura-niti
  ```
  `corpus-check` 結果為 `OK`，0 錯誤，也沒有警告（包括長片段警告）。

## 1. 作品、片段數、完整度

| work id | 作品 | 片段 | 「完整」的定義 | 結果 |
|---|---|---:|---|---|
| `gita` | 《薄伽梵歌》 | 149 | 18 章 700 頌 | 完整。每單位 3–8 頌；有 55 個說話者行 |
| `manu` | 《摩奴法論》 | 283 | 12 章全部頌 | 完整。Kullūka 本 2,684 頌，加上只見於 Medhātithi 本的 4 頌；Bühler 英譯 2,685 頌全部對齊 |
| `apastamba-ds` | 《阿帕斯坦巴法經》 | 115 | 2 問 61 節全部經文 | 完整。1,309 行經文與 1 行卷末題記；Bühler 英譯逐條對齊 |
| `gautama-ds` | 《喬達摩法經》 | 82 | 28 章全部經文 | 完整。1,000 條，梵英一一對齊 |
| `yoga-sutra` | 《瑜伽經》與毘耶娑注 | 195 | 4 品 195 經，連同毘耶娑注 | 完整。梵文注 278 段（約 10.7 萬字元）；Woods 英譯注 267 段（約 22.8 萬字元，未校對的 OCR） |
| `upanisad-tait` | 《鷓鴣氏奧義書》 | 31 | 3 篇 31 章 | 完整 |
| `upanisad-isa` | 《伊莎奧義書》 | 4 | 18 頌 | 完整，另收開頭祈禱文 |
| `upanisad-brhad5` | 《大森林奧義書》第 5 章 | 15 | 第 5 章 15 個梵書 | 完整 |
| `vidura-niti` | 《維杜羅治世箴言》（MBh 5.33–40） | 65 | 批判版 5.33–40 共 530 頌 | 完整。另有 49 個說話者行、77 個星號段（199 行）和 1 個附錄段；Ganguli 英譯第 XXXIII–XL 節全文都已分配到各單位 |

合計 939 個片段。所有片段都有梵文原文。以下片段沒有英譯：

- 《維杜羅》4 個片段（批判版 34.12–51），因為 Ganguli 所譯的通行本沒有這段。
- 《摩奴法論》的 4 頌只見於 Medhātithi 本，Bühler 沒有翻譯。
- 《伊莎奧義書》的祈禱文沒有英譯。

## 2. 來源與授權

| source id | 內容 | 網址 | 授權與出處 | redistributable |
|---|---|---|---|---|
| `gretil-manusmrti` | Manusmṛti（Yano & Ikari；Kullūka 本，附 Medhātithi 異文） | gretil…/corpustei/sa_manusmRti.xml | CC BY-NC-SA 4.0，見 TEI `<licence>` | non_commercial |
| `gretil-apastamba-ds` | Āpastamba DhS（Y. Ikari；Bühler 校本 BSS） | …/sa_ApastambadharmasUtra.xml | CC BY-NC-SA 4.0（TEI） | non_commercial |
| `gretil-gautama-ds` | Gautama DhS（N. Watase；ĀnSS 61，Stenzler 編號） | …/sa_gautama-dharmasUtra.xml | CC BY-NC-SA 4.0（TEI） | non_commercial |
| `gretil-yogasutra-bhasya` | Pātañjalayogaśāstra（Ph. A. Maas；Āgāśe 1904） | …/sa_pataJjali-yogasUtra-with-bhASya.xml | CC BY-NC-SA 4.0（TEI） | non_commercial |
| `gretil-taittiriya-up` | Taittirīya Up. 與 Śaṅkara 注（I. Andrijanić） | …/sa_taittirIyopaniSad-zaMkarabhASya.xml | CC BY-NC-SA 4.0（TEI） | non_commercial |
| `gretil-isa-up` | Īśā Up.（Kāṇva 本，Sansknet） | …/sa_IzopaniSad-…-comm.xml | CC BY-NC-SA 4.0（TEI） | non_commercial |
| `gretil-brhadaranyaka-up` | Bṛhadāraṇyaka Up.（Kāṇva 本，Sansknet） | …/sa_bRhadAraNyakopaniSad…-comm.xml | CC BY-NC-SA 4.0（TEI） | non_commercial |
| `gretil-bhagavadgita` | BhG，BORI 批判版（Tokunaga 輸入、J. Smith 修訂） | gretil…/1_sanskr/2_epic/mbh/ext/bhgce__u.htm | **不明**，見 §6-1 | unclear |
| `gretil-mbh-udyoga` | MBh 第 5 篇（同上，含校勘記段落） | gretil…/1_sanskr/2_epic/mbh/mbh_05_u.htm | **不明**，同上 | unclear |
| `st-telang-sbe08` | K. T. Telang, SBE 8（1882） | archive.sacred-texts.com/hin/sbe08/ | 譯文屬公有領域；sacred-texts 標題頁聲明可作任何非商業用途 | non_commercial |
| `st-buhler-manu-sbe25` | G. Bühler, SBE 25（1886） | …/hin/manu/ | 同上（Manu 頁面沒有自己的聲明，適用全站 cnote.htm） | non_commercial |
| `st-buhler-sbe02` | G. Bühler, SBE 2（1879） | …/hin/sbe02/ | 同上（標題頁聲明） | non_commercial |
| `st-muller-sbe01` | F. Max Müller, SBE 1（1879）Īśā | …/hin/sbe01/sbe01243.htm | 同上 | non_commercial |
| `st-muller-sbe15` | F. Max Müller, SBE 15（1884） | …/hin/sbe15/ | 同上 | non_commercial |
| `st-ganguli-udyoga` | K. M. Ganguli, Udyoga Parva XXXIII–XL | …/hin/m05/ | 同上 | non_commercial |
| `ia-woods-yogasystem-1914` | J. H. Woods, HOS 17（1914），archive.org `yogasystemofpata00wooduoft` 的 ABBYY OCR | archive.org/details/yogasystemofpata00wooduoft | 公有領域（1914 年出版；archive.org 標示 NOT_IN_COPYRIGHT） | yes |

授權查證方式：

- **GRETIL TEI 檔**：授權寫在 TEI header 的 `<licence target="https://creativecommons.org/licenses/by-nc-sa/4.0/">`。各檔的輸入者與日期都原文抄進了 source 紀錄。
- **sacred-texts**：
  - 各冊標題頁的聲明：「This text is in the public domain … These files may be used for any non-commercial purpose, provided this notice of attribution is left intact」。
  - 全站 `cnote.htm`：公有領域檔案「may be licensed for commercial use」。
  - 因此依標題頁的非商業條款使用。
  - 舊網址在主站會轉到新的網頁應用程式，所以改從其靜態鏡像 `archive.sacred-texts.com` 取得（robots.txt 允許）。
- **robots.txt**：GRETIL 沒有 robots.txt（回 404），sacred-texts 鏡像允許。
- **archive.org**：沒有讀取 robots 限制，只呼叫公開的 metadata 和 download 端點。

## 3. 分段規則與判斷

### 《薄伽梵歌》

- 依內容每 3–8 頌為一單位，優先在說話者轉換處切開，共 149 個單位。
- 梵文每頌一行。電子本把「X uvāca」與頌號放在一起，這一行另外成行，ref 以 `u` 結尾，例如 `2.54u`。
- Telang 譯文是不標頌號的散文。`gita.py` 的 `GROUPS` 為每個單位記下 Telang 譯文的起首文字，並檢查每段文字在該章只出現一次。
- 各單位的譯文連起來剛好等於整章譯文，由 `verify.py` 核對。
- 有 4 個單位的邊界句同時翻譯了兩頌，已在片段 `notes` 註明，例如 1.27cd–28ab、2.42–44。

### 《摩奴法論》

- 梵文與 Bühler 英譯逐頌對齊。
- 分組方法：
  - 先在套語處硬性切開。宣告套語如 nibodhata、pravakṣyāmi、"Learn/Hear …"；結語套語如 abhihita、"Thus has been declared"。
  - 剩下超過 15 頌的段落，用 TextTiling 方式在詞彙連貫度最低處遞迴切開，只在段落的中間一半裡找切點，讓各段長度平均。
  - 套語產生的單頌組，併入前一組或後一組。
- 結果是 283 組，每組 2–15 頌。這是自動分組，沒有逐組人工審定（見 §6-3）。
- 編號差異：
  - Bühler XI.52（「The stealer of a lamp …」）在 GRETIL 的 Kullūka 本中沒有梵文，獨立成行，ref `11.B52`。從這裡開始，Bühler 的編號比 GRETIL 大 1，片段的 `buhler_sbe25` locator 記錄 Bühler 的編號。
  - Bühler 把 6.76–77 合成一段，所以合為一行。
- 只見於 Medhātithi 本的 4 頌（7.87m、7.207m–209m）照 GRETIL 收入，只有梵文。

### 《阿帕斯坦巴法經》與《喬達摩法經》

- 每節（khaṇḍa）或每章超過 15 條時，平均切成幾段。
- 梵英逐條對齊。梵文電子本或 Bühler 合併數條的地方，以範圍作為一行，例如 `1.1.1.2-3`。
- 兩處編號不一致，以 `AP_RENUMBER` 對應到 Bühler 的條號：
  - 2.6.13：電子本第 2 條等於 Bühler 第 2–3 條，之後每條加 1。
  - 2.10.27：電子本第 18 條與第 19–20 條合起來，等於 Bühler 第 18–19 條。
- 《喬達摩法經》依 Stenzler 編號（與 Bühler 相同）。修正了電子本 3 個 xml:id 錯字，依 Ānandāśrama 編號判斷：6.1、14.33、23.4。電子本中只有 Ānandāśrama 編號的 6 個條目，處理見 work `notes`。

### 《瑜伽經》

- 一經一單位，經文是梵英對齊的一行。
- 毘耶娑注依規定放在 `commentaries`（`interpreter_ref: vyasa`，layer `tradition_commentary`），分兩筆：GRETIL 梵文一筆，Woods 英譯一筆。
- 注文中引出下一經的導語（avataraṇikā，例如「tatra ---」）歸入下一經的注。各品末的題記附在該品最後一經的注之後。
- Woods 英譯從 ABBYY OCR 取出，步驟如下：
  - 以 OCR 字級區分大字與小字：字級 ≥ 11 的大字是經文與毘耶娑注，小字是 Vācaspati 複注，不收。
  - 腳注以行距和位置辨認，不收；書眉也移除。
  - 每一經用三個條件定位：經號、與書前「經文單獨英譯」的相似度、字級。
  - 經文取粗體部分，再補到第一個句點為止。

  195 經全部定位成功。英文注與梵文注的長度比中位數約為 2.0（0.96–3.75），沒有空缺；第 1.6 經在兩種版本中都沒有注。

### 奧義書

- 《鷓鴣氏奧義書》一章（anuvāka）一單位，《大森林奧義書》第 5 章一梵書一單位。
- 梵文依 GRETIL 的小節或段落分行。Müller 的段號與小節不一致，所以他的譯文以整章、整梵書附上，成為獨立的 `texts`。
- 《伊莎奧義書》依主題分為 4 個單位（1–3、4–8、9–14、15–18），梵英逐頌對齊。Müller 的頌序與 GRETIL 的 Kāṇva 本相同。

### 《維杜羅治世箴言》

- 依批判版 33–40 章分段，每章再依話題或說話者切成不超過 15 頌的單位，共 65 個單位。
- 電子本夾在頌間的校勘記段落另外成行，並在 ref 標示：星號段為 `33.7d*166`，附錄段為 `39.31d@1`。若星號段插在一頌中間，該頌拆成 `…ab`／`…cd` 兩行。
- 英譯對齊方式：
  - Ganguli 的節號 XXXIII–XL 與批判版章號一致，但他沒有頌號，通行本的頌號也拿不到。所以編號以批判版為準，locator 另記 Ganguli 的節。
  - `vidura.py` 的 `GROUPS` 以人工比對內容，為每個單位找出 Ganguli 譯文中對應的起首文字。各單位的英譯連起來等於整節譯文，由 `verify.py` 核對。
  - 通行本獨有的格言留在 Ganguli 印出它的那個單位裡。
  - 批判版 34.12–51 在 Ganguli 譯本中完全找不到對應文字（34 節從 34.11 直接跳到 34.52），所以這 4 個單位只有梵文。

## 4. 清理步驟與已知文字問題

各作品的清理細節都寫在 work `notes`；計數見 `build_summary.json` 的 `cleaning`。

### 英文（sacred-texts）

- 移除 HTML 標記、頁碼錨點（433 個）和腳注標記（2,019 個）。腳注本身不收。
- 移除「[paragraph continues]」標記，把因換頁斷開的段落接回。
- 解碼 entity，空白壓成一格。
- SBE 用斜體或底線標示轉寫字母，移除標記後只留下字母，例如 Arguna、Sañgaya、Ganârdana，與現代 IAST 不同。
- sacred-texts 版的 Manu 沒有變音符號，也沒有注。

### 梵文

- **Manu**：
  - 只取無 @wit 的底本讀法，丟棄 356 個異文；分析版副本和 `<note>` 跳過。
  - 修正 GRETIL 兩個 xml:id 錯字（3.178、7.225）。
- **Āpastamba**：GRETIL 本是池田的語法分析本，處理如下：
  - 移除方括號裡的詞根分析、詞幹、異文、編號注記，以及 #、*、(ś) 等標記，還有 6 處輸入者的編輯說明。
  - 以「.」標複合詞界、「-」標拆開連音的寫法無法機械還原為連寫形式，所以保留。
  - `verify.py` 確認清理後的每一行只是從電子本刪去字元，沒有增加任何字元。
- **Gītā、MBh**：只把半頌行用空格接起來，沒有改動任何字元。

### 已知問題

- **Woods 英譯是未校對的 OCR**：
  - 斜體梵文詞常有錯字，例如「(ksipi&)」「(Jdega)」。
  - 少數腳注數字與正文之間有空格，無法安全移除，例如「in this sense 2 it」。
  - 行尾連字號依全書用字頻率判斷保留或刪除。Woods 大量使用連字複合詞，如 mind-stuff、Abstinence-from-falsehood，仍可能有少數判斷錯誤，例如 girdleshaped。
  - 以 Woods 為依據的主張應回頭對照梵文。
- **英譯沒有逐頌對齊的作品**：Telang、Ganguli 和兩部奧義書的英譯只按單位對齊，單位內不逐頌對應。
- **Ganguli 依據通行本**：單位內格言的順序可能與批判版不同。
- **sacred-texts 本身的小錯字照原樣保留**，例如 Gautama 1.3 的「ate observed」、Telang 的「lies at case」。
- **《鷓鴣氏奧義書》第 2 篇開頭的祈禱文**：Müller 譯了這段（saha nāv avatu），但 GRETIL 電子本沒有，已在 2.1 的片段 notes 註明。

## 5. 需新增的 registry 實體

`vyasa` 已存在，所以《瑜伽經》注沒有警告。下列 5 個學派實體用來把 notes 裡的學派正式化，也方便日後在 work 加 `school` 欄位：

```json
[
  {"id": "vedanta", "kind": "school", "part_of": "hinduism", "name_zh": "吠檀多", "name_en": "Vedānta"},
  {"id": "bhakti", "kind": "school", "part_of": "hinduism", "name_zh": "虔信（bhakti）傳統", "name_en": "Bhakti (devotional) traditions"},
  {"id": "yoga-darsana", "kind": "school", "part_of": "hinduism", "name_zh": "瑜伽派（帕坦伽利瑜伽）", "name_en": "Yoga darśana (Pātañjala Yoga)"},
  {"id": "dharmasastra", "kind": "school", "part_of": "hinduism", "name_zh": "法論傳統（dharmaśāstra）", "name_en": "Dharmaśāstra tradition"},
  {"id": "itihasa", "kind": "school", "part_of": "hinduism", "name_zh": "史詩傳統（itihāsa）", "name_en": "Epic (itihāsa) tradition"}
]
```

## 6. 需要協調者決定的事項

1. **BORI 批判版電子本的授權不明**（`gretil-bhagavadgita`、`gretil-mbh-udyoga`，標為 `redistributable: "unclear"`）。
   - GRETIL 檔頭寫著「FOR REFERENCE PURPOSES ONLY! COPYRIGHT AND TERMS OF USAGE AS FOR SOURCE FILE」。
   - 原檔標明「(C) Bhandarkar Oriental Research Institute, Pune, India, 1999」。J. Smith 的網站只說「made available with BORI's agreement」，沒有授權條款。
   - 個人非商業研究使用應無問題，但若要公開再散布，需要另作決定。
   - 替代方案：《薄伽梵歌》可以改用 GRETIL TEI 的通行本《薄伽梵歌》（`sa_bhagavadgItA-4comm.xml`，附四家注，CC BY-NC-SA 4.0）。《維杜羅》在 GRETIL 上沒有授權較清楚的替代本。
2. **《維杜羅》的校勘記段落要不要保留**：目前以標明的獨立行保留，ref 含 `*` 或 `@`。它們不屬於批判版正文，但 Ganguli 譯文大量包含這些內容。
3. **《摩奴法論》分組是自動產生的**：方法是套語加詞彙連貫度。若要更細緻的主題分組，可以在 `manu.py` 的 `EXTRA_BREAKS`／`NO_BREAKS` 加人工調整，片段 id 會跟著改變，所以應在 claims 引用前決定。
4. **Woods 英譯的品質**：可以接受未校對的 OCR，也可以安排人工對照掃描頁校對，例如只校對倫理相關的 2.29–2.45 等經。
5. **學派 registry 實體**：見 §5。是否要在 work 加 `school` 欄位，由協調者決定。

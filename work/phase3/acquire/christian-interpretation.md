# 擷取報告：christian-interpretation（基督宗教詮釋傳統）

日期：2026-11-19　執行者：agent:claude-opus-5-5
傳統／比較系統：`christianity` / `christianity`；全部作品 layer = `tradition_commentary`。
重建方式：`python3 -I curation/phase3/acquire/christian-interpretation/fetch_all.py`（只下載一次、已全部快取）→ `python3 -I curation/phase3/acquire/christian-interpretation/build.py`（只讀快取，輸出可重現；連續兩次重建 26 個輸出檔雜湊完全相同）。
檢查：`python3 -m cekb corpus-check <8 works> --quiet-warnings` → **OK（0 errors）**。不加 `--quiet-warnings` 時有 691 個警告，**全部**是「translation only」（多瑪斯、金口若望、羅馬教理只有英譯；路德序言、每日祈禱、職分表只有英譯），沒有任何 long-segment 警告。

## 1. 作品、單位數與完整度

| work id | 作品 | interpreter | genre | 單位數 | 「完整」的定義 | 是否達成 |
|---|---|---|---|---|---|---|
| `westminster-lc` | 西敏大要理問答（1648） | westminster-assembly | catechism | 196 | 全部 196 問答 | 是 |
| `westminster-sc` | 西敏小要理問答（1647） | westminster-assembly | catechism | 107 | 全部 107 問答 | 是 |
| `luther-small-catechism` | 路德小教理問答（1529） | luther-sc | catechism | 52 | 序言、五大部分、認罪、每日祈禱、職分表 | 是（德文原文缺 3 部分，見 §4） |
| `roman-catechism` | 羅馬教理（特利騰，1566） | trent-catechism | catechism | 122 | 第三部（十誡）全文＋第二部懺悔、婚姻兩章 | 是（無拉丁文） |
| `didache` | 十二使徒遺訓 | didache-author | catechism | 16 | 全部 16 章（含書題） | 是 |
| `chrysostom-matthew` | 金口若望《馬太福音講道集》選篇 | chrysostom | commentary（commentary_on: matthew） | 198 | 第 15–24、58–64、69–71、79 篇，共 21 篇全文 | 是 |
| `aquinas-st` | 多瑪斯《神學大全》II-II 選題 | aquinas | philosophy | 351 | 指定 51 題的全部 295 節＋51 個題目引言 | 是（無拉丁文） |
| `wesley-general-rules` | 衛斯理《聯合會社總規則》（1743） | john-wesley | other | 7 | 全文七段與署名 | 是 |

合計 **1,049 個單位**。所需 interpreter 全部已在 registry 中。

## 2. 來源與授權

| source id | 內容 | URL | 版本／雜湊 | 授權（出處） | redistributable |
|---|---|---|---|---|---|
| `tcp-a80320` | 西敏信條與兩部要理問答，London: R. Bostock, [1649]（EEBO-TCP A80320） | github.com/textcreationpartnership/A80320 | TCP Phase 2 (2013)；sha256 記於來源檔 | CC0 1.0（TEI header `<availability>`） | yes |
| `ccel-schaff-creeds3-luther-sc-de` | 小教理問答德文（1531 威登堡第三版，Schaff《Creeds of Christendom》III 現代化拼寫） | ccel.org/ccel/s/schaff/creeds3.xml | CCEL ThML | 原文公有領域；CCEL 版權政策：「may be used for personal, educational, or non-profit purposes」（ccel.org/about/copyright.html） | non_commercial |
| `boc-triglot-luther-sc-en` | 小教理問答英譯，Triglot Concordia（Bente & Dau, 1921） | bookofconcord.org/small-catechism/…（9 頁） | 9 頁 HTML 串接雜湊 | 「These texts are in the public domain and may be freely copied」（/about-the-translation/、/copyright/） | yes |
| `ia-trent-mchugh-callan-1923` | 羅馬教理英譯 McHugh & Callan（New York: Wagner, 1923） | archive.org catechismofcounc0000jose（底本）＋ …pope、…cath（校勘見證） | 3 個 OCR 檔雜湊 | 1923 年美國出版，美國公有領域 | yes |
| `first1k-didache-lake1912` | 遺訓希臘文，Kirsopp Lake 1912 | First1KGreek tlg1311.tlg001.1st1K-grc1.xml | 檔案雜湊 | CC BY-SA 4.0（TEI header `<licence>`） | yes |
| `ccel-anf07-didache` | 遺訓英譯，《前尼西亞教父》第 7 卷（1886） | ccel.org/ccel/s/schaff/anf07.xml | CCEL ThML | 同 CCEL 政策 | non_commercial |
| `ccel-npnf110` | 金口若望馬太講道集英譯（NPNF1-10，Prevost/Riddle, 1888） | ccel.org/ccel/s/schaff/npnf110.xml | CCEL ThML v3.0 | 同 CCEL 政策 | non_commercial |
| `ia-npnf110-ocr-consensus` | 同書 1888 印本三份掃描的 OCR（僅用來補 CCEL 遺失的四段） | archive.org selectlibraryofn10auguuoft、aselectlibrary10unknuoft、saintchrysostomh0000john | 3 個 OCR 檔雜湊 | 公有領域（archive.org: NOT_IN_COPYRIGHT） | yes |
| `gutenberg-18755-summa-2-2` | 神學大全 II-II 英譯（英格蘭道明會，Benziger 第二修訂版） | gutenberg.org/ebooks/18755（由 PGLAF 鏡像 gutenberg.pglaf.org 下載 zip） | 2006 年版 e-text；zip 與 txt 雜湊 | 美國公有領域；Project Gutenberg License | yes |
| `ia-wesley-works-v5-ocr-consensus` | 衛斯理《著作集》第五卷美國版（Emory 編）中的《總規則》，五份掃描 OCR | archive.org worksofrevjohnwe05wesluoft 等 5 件 | 5 個 OCR 檔雜湊 | 公有領域（19 世紀印本） | yes |

禮貌抓取：UA `cekb-corpus-fetcher/0.3 (personal non-commercial research)`；同主機至少 1.2 秒；ccel.org 依其 robots.txt 的 Crawl-delay 10 秒（fetch.py 跨程序記錄）。Gutenberg 依其要求改用鏡像。**一次違規已更正**：corpus.historyofmethodism.com 的 robots.txt 對一般 UA 禁止 `/passage/`，我在讀完 robots 前抓了兩頁；已刪除快取、完全未使用。

考察後**未採用**的來源：Wikisource／CCEL 的西敏大要理問答（來源不明的現代化文本）；New Advent（逐篇講道完整，但頁面標示「Copyright New Advent LLC」，無再利用條款）；Corpus Thomisticum（「Iura omnia asservantur」）；BKV 拉丁文《神學大全》（自稱可自由使用，但文本來自 Corpus Thomisticum，授權鏈不明）；Wikisource／sacred-texts 的 NPNF1-10（皆抄自 CCEL，缺同樣的四段）；archive.org 上 bookofconcord 德文 Triglot 的 PDF OCR（系統性亂碼，如 treün、unsenn）；舊版 bookofconcord.org 德文頁（2009，現代德文改寫本，來源不明）；Fordham Sourcebook 的羅馬教理 e-text（「Unknown etext」，拼字檢查改成英式拼法並引入新錯字）。

## 3. 切分規則與判斷

* **西敏兩部要理問答**：一問一答一單位（`westminster-lc.Q091`）。1649 印本的問題沒有編號，依次序編號；核對 WLC 99（十誡解釋規則）、107（第二誡）、109（含 "tolerating a false Religion"）、196 與 WSC 99、107 與通行編號一致。印本頁邊的經文證據不放入正文，另存於額外欄位 `scripture_proofs`（標記字母＋出處，照印本）。
* **路德小教理問答**：每一誡（含解釋）、十誡結語、信經每一條、主禱文引言／七祈求／結語、洗禮四問、認罪、聖餐四問、晨禱、晚禱、飯前、飯後祈禱、職分表 13 種身分各一單位；序言 10,351 字元依段落平均切成 3 段（`luther-sc.pref.p01`–`p03`）。德英兩欄依節對齊（不是逐句）。
* **羅馬教理**：依譯者標題分節，同一章內相鄰小節合併為 ≤ 4,000 字元的單位（`trent-cat.3.05.p03`，第三部第五誡第 3 段；`trent-cat.2.penance.p12`）。譯者標題不屬於 1566 年原文，只放 `context` 並列在每單位的 `notes`。
* **遺訓**：一章一單位，章內依通行節號逐節對齊希臘文與英譯（line-aligned；第 1 章另有書題一行）。ANF 第 11 章只編 11 節，最後一節對應 Lake 的 11.11–12，合成一行 `11.11-12`。
* **金口若望**：以講道為 group，依印本段號（§1、§2…）把整節合併成 ≤ 5,000 字元的單位（`chrys-mt.h018.p07`）；來自 OCR 的補文自成單位（不與 CCEL 文本混在同一單位）。label 標出涵蓋的節號。
* **多瑪斯**：一節（article）一單位（`aquinas-st.2-2.q064.a02`），內容依序為標題、反論、反之、正解、釋疑；每題另有引言單位 `.pr`。超過 9,000 字元的三節（33.7、122.4、154.2）依其自身結構切為 .p01…（共 8 部分）。**判斷**：59 個單位介於 5,000–9,000 字元而未切分，因為指派明定「一節一單位」，節是引用與主張的自然單位，也低於 corpus-check 的警告門檻。
* **衛斯理**：依原文七個編號段落各一單位（`wesley-gr.04`）。**判斷**：genre 用 `other` 而非預設的 `catechism`，因為這是會社生活規則而非問答體。

## 4. 清理步驟與已知文本問題

所有清理都在各作品 `notes` 與來源 `notes` 中逐項記錄。要點：

* **西敏（TCP）**：去 TEI 標記；行末連字號接合；長 s（ſ）改為 s（純字形正規化）；其餘 17 世紀拼寫、大小寫、標點不動（glorifie、Commandement、"sinnes forbidded" 照印本）。TCP 無法辨識的字母保留其佔位符「•」：大要理問答 54 處、小要理問答 15 處（多為單一字母，如 "prese•ve"）。印本自身的錯字（如 Q2 "saltion"）照錄。
* **路德**：德文為 CCEL 轉錄的 Schaff 本，含 OCR 型誤讀，照錄未改（"fondern"＝sondern、"unfers"、"fie"、"daß mir"＝daß wir、"Gobot"、"geshieht"）。跨頁斷開的句子依 Schaff 表格（一頁一表）邊界重新接合。**德文原文缺**：序言、每日祈禱、職分表（Schaff 未收；找不到可用的公有領域德文數位本，Fraktur 掃描 OCR 不可用），這 20 個單位只有 Triglot 英譯。英譯網站的方括號為 Triglot 原有（「不屬於正文本身」的補充），照錄；網站自加的強調符號與自己的腳注已移除。「基督徒問答」（Christian Questions，1551 年後才附入，網站用的是現代英譯）不收。德文 1531 本與英譯所據 1580 本為不同版本，個別處不一致（如認罪部分「什麼是認罪？」只有英譯有）。
* **羅馬教理**：底本是 1923 年印本的 OCR。逐頁去除頁碼、書眉（含 OCR 亂碼的頁碼）、頁底腳注區（經文出處與譯者 a/b/c 注）、黏進正文的腳注行與掃描雜訊（規則寫在 `w_trent.py`，切除內容全部檢視過，沒有誤刪正文）；跨頁段落重新接合。OCR 校正：只有在 1937 與 1962 兩個印本（同一版型；第一誡整章詞序列比對 98% 相同，差異只在腳注雜訊）的 OCR **一致**時才改，且只接受「像 OCR 錯誤」的改動——標點只能刪不能增、底本已是真字就不改（擋下了兩個後印本共有的版型磨損錯誤，如 fall→tall、committed→commutted、affirmatory→affrmatory）、改後必須是真字、插入至多兩個短字；共 140 處（其中 18 處經字表規則）。黏在字上的腳注標號（OCR 成 * ° ® ? 數字、直引號、無配對的右引號）以規則移除，真正的 ? ! 保留。殘留 OCR 錯誤可能存在（例：一處 "Jt" 未改為 "It"）。
* **遺訓**：希臘文為 First1KGreek 數位化，含少數重音／字形錯誤照錄（如 "μια"、"ὦν"、"οὑν"）；其以「:」表示上點（ano teleia）。英譯去腳注、去 ANF 編者章題（只放 context）、去行內節號。
* **金口若望**：**CCEL 本有四處文字遺失**（以 `verify_chrysostom.py` 對照 1888 印本 OCR 發現；Wikisource 與 sacred-texts 抄自 CCEL，有同樣缺陷）：第 18 篇約 770 字、第 24 篇約 700 字、第 57 篇結尾＋第 58 篇開頭約 870 字、第 78 篇結尾＋第 79 篇開頭約 530 字，都在句中被接合。四段改用三份 1888 年印本 OCR 以多數決重建（底本 Toronto 一份；其他兩份一致才改；另以兩部大型英文校對本的字表改正非字，如 tne→the、thmg→thing；一個被雙欄排版擠開的字 "setting" 依其他見證放回原位），共 3,169 字，自成 4 個單位並加註。殘留：少量 OCR 標點／引號雜訊（如 "comparison.'"、"strange:ind"、一段引號未成對的段落保留 OCR 的空格）。CCEL 正文：去腳注（含 Riddle 注與希臘文詞）、補回 CCEL 標記吞掉的字間空格（"Some say"）。
* **多瑪斯**：去斜體標記；譯者腳注 `[*…]`（含標題與題目引言中的腳注、字尾的 `*` 錨點）移出正文、存於單位 `notes`；e-text 編者依拉丁文所加的方括號訂正（無星號者）保留。e-text 的條目標題有誤植（如 q24 第 6 節無標籤、q104 "Q, 104"、q105 第 1 節標成 Art. 2），一律依各題順序編號，並以各題宣告的節數核對全部吻合。
* **衛斯理**：五份 OCR 以多數決合成（底本一份；其他四份中至少兩份一致且多於底本自身讀法；平手時以字表決定），共 7 處改動（如 1HE→THE、indee→indeed、"sal vation"→salvation、Mat→May）。文本為《著作集》所收的通行本，不是 1743 年初版印本；美國衛理公會後來加入《教規》的條文（如禁止買賣人口）不在其中。

## 5. Registry additions requested

```json
[
  {"id": "methodism", "kind": "branch", "part_of": "christianity", "name_zh": "循道宗（衛理公會）", "name_en": "Methodism",
   "note": "optional: parallels the existing branches reformed / lutheranism / catholicism / early-church, so that ic-wesleyan / john-wesley can be grouped by branch"}
]
```

（僅此一項，且為選用；本組所需的 interpreter 全部已存在。）

## 6. 需要協調者決定的事

1. **OCR 多見證校勘是否符合「逐字」原則**：羅馬教理、衛斯理全文與金口若望四段補文，都是用同一版次多份掃描的 OCR 互相校正（每個字都來自下載的見證，沒有手打或從記憶補字）。若協調者認為只能用單一 OCR，需改回單一見證（文字品質會明顯變差）。
2. **羅馬教理的 1934 年修訂版印本**被用作 OCR 校勘見證（只在與 1923 年本同字形時才可能採用，且不接受任何真字替換）；若對 1934 年版權狀態有疑慮，可改為只用 1923 年 OCR。
3. **CCEL 來源標為 `non_commercial`**（依其版權政策）；底層文本皆為 1877–1888 年公有領域。
4. **拉丁文《神學大全》未收**：可用的數位拉丁文本都來自 Corpus Thomisticum（保留所有權利）；BKV 轉載本授權鏈不明。若協調者接受 BKV 的「可自由使用」聲明，可在下一輪逐條對齊加入。
5. **多瑪斯長節不切分**（59 個 5,000–9,000 字元的單位）是否可接受。
6. **衛斯理 genre = `other`**（指派預設為 catechism）。
7. **路德德文缺序言、每日祈禱、職分表**（20 個單位只有英譯）。
8. **建置行為**：`write_work()` 會沿用已存在的單位記錄；本組 `build.py` 在寫入前會刪除自己尚未 commit 的單位檔以便完整重建（git HEAD 中已有的檔案不刪，維持已 commit 單位不可變）。

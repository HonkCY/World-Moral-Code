# 取得報告：pali-vinaya（巴利律藏）

日期 2026-11-19。取得者 agent:claude-opus-5-5。
重建方式：`bash curation/phase3/acquire/pali-vinaya/fetch.sh`（只在快取不存在時下載）→ `python3 -I curation/phase3/acquire/pali-vinaya/build.py`。
檢查：`python3 -m cekb corpus-check pli-vin-bu pli-vin-bi pli-vin-kd` → **OK，0 error、0 warning**。

## 1. 作品與段數

| 作品 | 內容 | 段數 | 行數（bilara 句段） | 單位（group） | 完整 |
|---|---|---|---|---|---|
| `pli-vin-bu` 比丘分別（大分別） | 227 條比丘學處：波羅夷 4、僧殘 13、不定 2、捨墮 30、波逸提 92、悔過 4、眾學 75、滅諍 7；連同毘蘭若章、各篇誦出序與結語、品末攝頌、全書總結 | 830 | 21,563 | 230 | 是 |
| `pli-vin-bi` 比丘尼分別 | 原典實際分別的全部學處：波羅夷 5–8、僧殘 1–6 與 10–13、捨墮 1–12、波逸提 1–96（91–93 合一）、悔過 1–8（2–8 合一）、眾學 1 與 75、滅諍 1–7，共 139 條；連同各篇誦出序、結語與全書總結 | 482 | 6,721 | 132 | 是 |
| `pli-vin-kd` 犍度（大品・小品） | 第 1–22 犍度全文：462 節 + 21 個犍度末攝頌（第 14 犍度原典無攝頌） | 707 | 29,403 | 483 | 是 |

「完整」的量法：`build.py` 會核對三件事，任何一項不符就中止——
(1) 範圍內每個檔案的每個非標題、非空的 bilara 句段都恰好出現一次；
(2) 每一行的 `o`／`en` 與來源檔案清理後的文字完全相同；
(3) 行的先後與原典順序一致。
另外連續三次重建（兩次全新、一次沿用舊檔）輸出的雜湊完全相同。

段落大小：比丘分別中位數 976 字元、最大 4,989；比丘尼分別中位數 599、最大 4,868；犍度中位數 3,224、最大 4,998（以巴利文與英譯中較長者計）。每段都有 PTS 頁碼定位。

範圍外：**《附隨》（Parivāra）不收**——它是後出的分析彙編，依任務指示排除。另有兩個獨立的《波羅提木叉》誦本（`pli-tv-bu-pm`、`pli-tv-bi-pm`）未收，原因見第 6 節。

## 2. 來源

| id | 內容 | 版本 | 授權（出處） |
|---|---|---|---|
| `sc-pli-ms-vin` | 巴利原文，Mahāsaṅgīti 版，SuttaCentral bilara-data `root/pli/ms/vinaya` | `published@b8defc2a2297f07c69afd71f38226c4b6e4de461`（2026-11-18） | 公有領域。SuttaCentral 授權頁第 3 節（字串 licensing:24）：「The original texts of Buddhism in Pali … are in the public domain.」原文取自 bilara-data `root/en/site/licensing_root-en-site.json`，也就是 https://suttacentral.net/licensing 頁面的文字來源。 |
| `sc-en-brahmali` | Bhikkhu Brahmali 英譯《Theravāda Collection on Monastic Law》，`translation/en/brahmali/vinaya` | 同一 commit；出版紀錄 scpub8 註明「Completed, revision is ongoing」 | CC0 1.0。見 bilara-data `_publication.json`（scpub8 的 license_statement）與 `LICENSE.md`。 |

同一 commit 的 `html/pli/ms/vinaya`（結構標記）與 `reference/pli/ms/vinaya`（PTS 頁碼）只用來判斷結構和計算頁碼，沒有從中取任何文字。四組檔案的 sha256 記在來源紀錄中。下載方式是淺層、不含 blob 的 sparse git clone；robots.txt 允許存取。

**授權附帶的請求（重要，見第 6 節）**：Brahmali 的 CC0 聲明最後寫道：「The translator respectfully requests that any use be in accordance with the values and principles of the Buddhist community. In particular, please do not use this work in AI training datasets, for the development of any AI model or algorithm, or in any AI-derived technologies.」SuttaCentral 授權頁（licensing:27）也寫：「We politely request that our content not be scraped or used in any way for the creation of datasets for generative AI or similar.」兩者都不是授權條件，但與本專案用語言模型抽取主張的做法直接相關。

## 3. 切分規則與判斷

**律分別（比丘、比丘尼）**：以學處為單位（`group` = `pli.vin.bu.pj01` 等），依 SuttaCentral 標記的段落類別按功能切分：

| 段落 id | 原典段落類別 | 內容 |
|---|---|---|
| `.origin` | `nidana`，以及最終戒條之前的 `suttanta`／`jataka`／`kamma`／`formal-statement` | 制戒因緣，含初制、隨制，以及佛陀的呵責和制戒理由 |
| `.rule` | 緣起之後的 `patimokkha` | 最終戒條 |
| `.analysis` | `padabhajaniya`、`cakka`，以及戒條之後的 `kamma`／`formal-statement`／`suttanta` | 語釋、犯相，以及捨墮的捨衣程序等 |
| `.nonoffence` | `anapatti` | 不犯 |
| `.cases` | `vinaya-vinita` | 判例，含其攝頌 |

- 超過約 5,000 字元時再分成 `-p01`、`-p02`…。切點以動態規劃選擇：優先在標題或章節處，其次在段落起點；只有當單一段落本身超過上限時才在段落內切（全庫只有一處，`pli.vin.kd13.19.p02`）。
- **短學處**：全文不超過 1,500 字元時整條一段（`pli.vin.bu.sk01`），共 71 條比丘、11 條比丘尼。段內仍保留譯者插入的「Origin story / Final ruling / Non-offenses」標題行，功能區分看得出來。
- **原典合併分別的學處**依原典合成一個單位：`pli.vin.bu.as01-07`、`pli.vin.bi.as01-07`（七滅諍只有列名）、`pli.vin.bi.pd02-08`、`pli.vin.bi.pc91-93`。行的 `ref` 保留各條自己的 SuttaCentral id，例如 `pli-tv-bi-vb-pd5:1.1.1`。
- **篇級段落**：`…<篇>.intro` 是各篇之首的誦出序（例如「Ime kho panāyasmanto terasa saṅghādisesā dhammā uddesaṁ āgacchanti」）；`…<篇>.conclusion` 是篇末的「Uddiṭṭhā kho …」問清淨，連同其後的篇末攝頌與篇結語。
- **品末**：`…np.vagga01` 等是品結語加攝頌。只有一行品結語、沒有攝頌時，那一行留在它結束的那條學處裡。
- **毘蘭若章**（`pli-tv-bu-vb-pj1` 第 1–4 節）是全律的緣起，獨立為 `pli.vin.bu.veranja.p01–p05`，不併入波羅夷 1。
- 比丘分別末尾的全波羅提木叉總結（as7 第 4–5 節）為 `pli.vin.bu.conclusion`，比丘尼同理。
- 《波逸提》冊首的禮敬文「Namo tassa …」放在 `pli.vin.bu.pc.intro`。

**犍度**：依 SuttaCentral 節號（segment id 的第一個數字，即 PTS 版的節號）一節一段：`pli.vin.kd01.06`，`group` 即節本身；長節再分 `.p01`…。

- 各犍度末的攝頌與結尾語另成 `pli.vin.kdNN.uddana`（第 18 犍度的攝頌分三段）。
- 18 個犍度的第一個 kathā 標題位於節號 0（`kd2:0.4` 等），已併入第 1 節。
- `context` 為「Theravāda Vinayapiṭaka › Mahāvagga／Cūḷavagga › 犍度名 › kathā 標題（› 子標題）」；一個 kathā 標題可能跨數節。
- 沒有自己巴利標題的節，標籤寫成「續」並附譯者的子標題，例如「比丘尼犍度 第 10 節（許比丘尼受具足戒・續：裝飾與放逸）」。

**行格式**：每行 `{"ref": "<SuttaCentral 句段 id>", "o": 巴利, "en": 英譯}`。
- 標題行（巴利原有的 kathā／品名標題，以及譯者插入、巴利為空的標題）加 `"kind": "heading"`。
- 原典標記為規定段落（`class='rule'`，包括初制、最終戒條，以及犍度中的開許與禁制）的行加 `"kind": "rule"`：比丘分別 559 行、比丘尼分別 198 行、犍度 2,566 行，可供後續篩選。

**定位**：
- `suttacentral`：uid 加句段範圍。
- `conventional`：SuttaCentral 縮寫加同一範圍，例如 `Bu Pc 51:2.3.0–2.3.10`；跨 uid 時寫成 `Bi Pd 2:1.2.9.0–8:1.1.2`。
- `pts`：PTS 版卷頁，例如 `Vin IV 110`，由 reference 檔的 pts-vp-pli 標記推算。

**標籤**：`label` 用原典標題與 Brahmali 的英文標題。`label_zh` 由本代理撰寫，是導覽用的元資料，不是正文：
- 學處名依各條最終戒條的內容命名，例如「比丘戒・波逸提 51（飲酒）・戒條」；眾學 1–26 的成對學處以「行／坐於俗家」區分。
- 篇名用波羅夷、僧殘、不定、捨墮、波逸提、悔過、眾學、滅諍。
- 犍度名用大犍度、布薩犍度……七百結集犍度。
- 354 個犍度標題各有中文提要。
- 全部對照表在 `curation/phase3/acquire/pali-vinaya/labels_zh.py`，歡迎校訂。

## 4. 清理與已知文字問題

清理（同時記在各作品的 `notes`）：
- 兩種文字都只收合並修剪空白。
- 英譯移除行內標記 `<i lang='pi' translate='no'>`（300 處）、`<em>`（4 處）、`<a href=…>`（45 處，只出現在譯者的「(To be expanded as in Bi NP 1:2.1.21–2.1.43 …)」交叉參照中），內文都保留；詩行接合符 `<j>`（31 處）改為空格。
- 巴利原文沒有任何標記。
- 全部文字都是 NFC，未做其他改動。

已知情況（都是原典本身如此，不是取得時的缺漏）：
- `pli-tv-bi-vb-pj1-4` 只有標題「Rules in common with the monks」，巴利原典沒有內文；唯一的正文行是譯者的附記（`class='add'`）：「The pārājika rules 1–4 for nuns are not found in any manuscript. Tradition says they are similar to the corresponding rules for monks.」這是譯者附記，不是譯文，所以未收，只記在 notes。
- `pli-tv-kd20:21.1.0` 在巴利與英譯中都是空句段，已略過。
- 第 14 犍度（滅諍犍度）在此版本沒有犍度末攝頌。
- 比丘尼眾學在原典中只分別第 1 與第 75 條，第 1 條末註「(Saṅkhittaṁ.)／(Contracted.)」，其餘依比丘眾學。
- 對齊方式：3,069 行只有巴利文（Brahmali 把數個句段合譯在一處）；310 行非標題的行只有英譯（譯者展開了巴利的「…pe…」省略或列舉）；另有 2,052 行是譯者插入的英文標題。這些都照原樣保留，不是錯誤。
- 巴利原典本身大量使用「…pe…」略寫，英譯有時展開，有時加注「(To be expanded as …)」。後續抽取引用時應注意：略寫處的完整內容要到所指的段落去找。
- Brahmali 的出版狀態為「revision is ongoing」，日後的 commit 可能修訂譯文。本次固定在 b8defc2a。

## 5. 申請新增的 registry 實體

```json
[]
```

（本組作品只用到已存在的 `buddhism`／`theravada`，沒有附注釋層。）

## 6. 需要協調者或使用者決定的事

1. **AI 使用請求（最重要）**：Brahmali 的英譯（CC0）請求不要用於「AI training datasets … or in any AI-derived technologies」；SuttaCentral 也請求不要把其內容用於生成式 AI 資料集。法律上無礙（CC0／公有領域），但本專案以語言模型抽取主張。這與 pali-sutta 組回報的 Sujato、Kovilo 英譯是同一個問題，可一併決定。可選做法：
   - (a) 照常使用，並在介面與報告中標明來源與請求；
   - (b) 抽取只讀巴利原文，英譯只給人閱讀。巴利原文本身屬公有領域，但它是 SuttaCentral 的數位版，仍在上述網站請求的範圍內；
   - (c) 先向 SuttaCentral 和譯者詢問；
   - (d) 換用公有領域英譯。Rhys Davids 與 Oldenberg 的《Vinaya Texts》（Sacred Books of the East 13、17、20 卷，1881–1885）涵蓋波羅提木叉與大品、小品，但不含律分別的緣起、語釋與判例，也不逐句對齊；Horner 的《Book of the Discipline》仍受版權保護。

   我只取得並記錄，沒有替使用者決定。
2. **《比丘尼波羅提木叉》**（`pli-tv-bi-pm`，Dvemātikāpāḷi，946 個句段，已在快取中）載有比丘尼全部學處，包括與比丘共通、比丘尼分別不重述的部分，例如比丘尼波羅夷 1「Yā pana bhikkhunī chandaso methunaṁ dhammaṁ paṭiseveyya …」。如果想要完整的比丘尼戒條清單，可以加作一部作品。它屬於後出的誦本、不在分派範圍內，而且其中的比丘尼不共學處與本組的 `.rule` 段落文字重複，統計時可能重複計數，所以這次沒有自行加入。`pli-tv-bu-pm` 則完全重複比丘分別的最終戒條，不建議加入。
3. 來源紀錄 `sc-pli-ms-vin` 與 pali-sutta 組的 `sc-pli-ms-sutta` 是同一版本、同一 commit，可以合併。
4. 未使用 Brahmali 的譯注（`comment/en/brahmali`）。若要作為學術注釋層附上，需要在 registry 新增譯者實體。
5. 上座部對律的注釋《一切善見律注》（Samantapāsādikā）不在本組範圍，應屬 pali-commentary 組。
6. 本組作品已可進入批次；之後若要修改，請依 STATUS 的規則，不要在批次進行中重建。

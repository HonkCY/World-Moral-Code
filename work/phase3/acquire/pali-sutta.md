# Phase 3 取得報告：pali-sutta（巴利經藏：四部與小部 9 書）

- 負責：agent:claude-opus-5-5，2026-11-19
- 腳本：`curation/phase3/acquire/pali-sutta/`（`fetch.sh` 下載、`build.py` 建檔、`bilara.py` 通用 bilara 讀取與切分、`cbeta.py` 中文標題、`names_zh.py` 書名、`verify.py` 獨立核對）
- 重建：`bash curation/phase3/acquire/pali-sutta/fetch.sh && python3 -I curation/phase3/acquire/pali-sutta/build.py --fresh`
  （`--fresh` 只刪除本組尚未進 git 的 segments 檔；不加時依 `write_work()` 規則沿用既有同 id 紀錄）
- 檢查結果：`python3 -m cekb corpus-check <13 works> --quiet-warnings` → **OK（0 errors）**；不加 `--quiet-warnings` 時 **0 warnings**。
  `verify.py`：4,186 uid、5,156 段、160,481 行逐行與快取原檔比對 → OK。同一快取連續重建三次，輸出位元組完全相同。

## 1. 作品與段數；「完整」的定義與達成情況

「完整」= SuttaCentral 導覽樹（sc-data `structure/tree/sutta/<book>-tree.json`）中該書的**每一個葉節點文本 uid** 都在，且每個 uid 的 bilara 分段編號全部收入（兩邊都空白的編號才略過；實際略過 0 個）。13 部全部達成。

| work | 書 | uid | 段數 | 切分的 uid | 分節數 | bilara 編號 | 無英譯的編號 | 英譯 |
|---|---|---:|---:|---:|---:|---:|---:|---|
| pli-dn | 長部 DN 1–34 | 34 | 315 | 33 | 314 | 16,401 | 1,983 | Sujato 全 |
| pli-mn | 中部 MN 1–152 | 152 | 551 | 147 | 546 | 27,195 | 4,167 | Sujato 全 |
| pli-sn | 相應部（SC 編號） | 1,819 | 1,901 | 69 | 151 | 43,468 | 6,680 | Sujato 全 |
| pli-an | 增支部（SC 編號，11 集） | 1,408 | 1,570 | 141 | 303 | 41,843 | 4,440 | Sujato 全 |
| pli-kp | 小誦 | 9 | 9 | 0 | 0 | 368 | 11 | Sujato 全 |
| pli-dhp | 法句經（26 品） | 26 | 27 | 1 | 2 | 2,234 | 381 | Sujato 全 |
| pli-ud | 自說經 | 80 | 92 | 11 | 23 | 2,681 | 413 | Sujato 全 |
| pli-iti | 如是語經 | 112 | 112 | 0 | 0 | 2,961 | 228 | Sujato 全 |
| pli-snp | 經集 | 73 | 89 | 12 | 28 | 5,765 | 216 | Sujato 全 |
| pli-thag | 長老偈 | 264 | 270 | 5 | 11 | 6,919 | 550 | Sujato 全 |
| pli-thig | 長老尼偈 | 73 | 77 | 3 | 7 | 2,466 | 86 | Sujato 全 |
| pli-vv | 天宮事 | 85 | 87 | 2 | 4 | 4,554 | 4,554 | **無**（只有巴利文） |
| pli-pv | 餓鬼事 | 51 | 56 | 4 | 9 | 3,626 | 3,609 | 只有 Pv 1（Kovilo，進行中） |
| **合計** | | **4,186** | **5,156** | 428 | 1,398 | 160,481 | 27,318 | |

- 「uid」是 SuttaCentral 的文本單位：多數是一經（`mn41`、`sn12.2`），AN/SN 的重複段與 Dhp 是 SuttaCentral 合為一文的一組經或一品（`an1.1-10`、`an5.308-1152`、`dhp1-20`）。完整性因此以 SuttaCentral 的切法計，不是以 PTS 或其他版本的經數計。
- 「無英譯的編號」不是缺漏，是譯者本來就沒有逐段翻（見 §4）。
- **不在本組範圍**（任務指定）：本生經 Jātaka（bilara 有 547 個巴利檔，Sujato 英譯只 83 檔）、譬喻經 Apadāna（tha-ap 563、thi-ap 40，無英譯）、佛種姓 Buddhavaṁsa（29，無英譯）、所行藏 Cariyāpiṭaka（35，Sujato 英譯 35）、義釋 Mahā/Cūḷaniddesa（16／23，無英譯）、無礙解道 Paṭisambhidāmagga（31，無英譯）、導論 Nettippakaraṇa（37）、藏釋 Peṭakopadesa（9）；彌蘭王問經由另一組負責。

## 2. 來源

| source id | 內容 | 版本 | 授權（出處） | redistributable |
|---|---|---|---|---|
| `sc-pli-ms-sutta` | 巴利原文，Mahāsaṅgīti Tipiṭaka Buddhavasse 2500（bilara-data `_author.json` 對 `ms` 的名稱），SuttaCentral 分段 | bilara-data `published@b8defc2a2297f07c69afd71f38226c4b6e4de461`（2026-11-18）；導覽樹 sc-data `main@482faafde8b9c52689d7926004706939f573cf2b` | 公有領域：suttacentral.net/licensing §3「The original texts of Buddhism in Pali … are in the public domain」；SuttaCentral 自己的分段、標記、名稱、樹為 CC0（§1） | yes |
| `sc-en-sujato-sutta` | Bhikkhu Sujato 英譯（DN、MN、SN、AN、Kp、Dhp、Ud、Iti、Snp、Thag、Thig） | 同上 bilara-data commit；各書出版紀錄 scpub1–7、16–19 | CC0 1.0：bilara-data `_publication-v2.json`（license_type「Creative Commons Zero」）與 `LICENSE.md` | yes |
| `sc-en-kovilo-pv` | Kovilo Bhikkhu《Buddhist Ghost Stories》（餓鬼事英譯，進行中，目前只有 pv1） | 同上；scpub106 | CC0 1.0（同上） | yes |
| `cbeta-n-yuanheng-toc` | CBETA XML P5：元亨寺《漢譯南傳大藏經》**目次標題**（只用於 `label_zh`，不進段落文字） | cbeta-org/xml-p5 `master@8ebac86d00719479db5777dc6cd77ba111c3067a`（2026-10-31） | CBETA 版權宣告（www.cbeta.org/copyright.php）：限非營利使用，CC BY-NC-SA 3.0 TW；底本 © 元亨寺。其「使用說明」與授權條款兩段已逐字存入來源紀錄 notes | non_commercial |

下載方式：GitHub 淺層、blob 過濾、sparse clone（只取需要的目錄），SuttaCentral 授權頁是 JS 應用，實際文字取自 `/localization/elements/licensing_en.json`；全部存於 `.cache/sources/pali-sutta/`。各來源紀錄的 `sha256` 是依書（目錄）計算的檔案串接雜湊，方法寫在紀錄 notes。

**授權疑慮（需協調者決定，見 §6-1）**：
- SuttaCentral 授權頁另有「AI」一節：「We politely request that our content not be scraped or used in any way for the creation of datasets for generative AI or similar.」
- Sujato 與 Kovilo 的授權聲明（CC0）附帶請求：「please do not use this work in AI training datasets, for the development of any AI model or algorithm, or in any AI-derived technologies.」
- 兩者在法律上都是請求、不是授權條件（CC0／公有領域不受限制），但本專案 phase D 會用語言模型讀這些文本抽取主張，屬於請求所涵蓋的灰色地帶。原文已逐字記在來源紀錄 notes 與每部作品的 notes／translation_note_zh。

## 3. 切分規則與判斷

- **單位**：一個 SuttaCentral 文本 uid 一段，id `pli.<uid>`（如 `pli.mn41`、`pli.an1.1-10`、`pli.dhp1-20`）。每個 bilara 分段編號一行（`ref`），`o` = 巴利文、`en` = 英譯；保留 `:0.x` 標題行。某行只放清理後不為空的鍵。
- **切分門檻**：英譯**或**巴利文超過 5,000 字元就切。任務說以英譯計，取得指引說原文也應 ≤ 約 5,000 字元；兩者都要滿足才不會出現英譯短、巴利文很長的段（例：MN 42 英譯 1,466、巴利文 8,868；Vv／Pv 沒有英譯）。結果：沒有任何一節的英譯或巴利文超過 5,000 字元（最大 5,000／4,999）。
- **切點**：用動態規劃在分段之間選切點，偏好依序為：(1) 標題或內含小經（`<h2>`–`<h5>`、`<article>`）之前，199 處；(2) bilara 段落邊界（`book:para.sentence` 的 para 改變處），742 處；(3) 只有在一個 bilara 段落本身就超過上限時，才在其中的 html 段落（`<p>`、`<blockquote>`、`<li>` 開頭）之間切，29 處（DN 32／33／34 的長列表與偈頌、MN 15／24／77／83／98、AN 6.60、DN 17）。標題行之後不切（不讓標題落單）。
- **未達 2,000 字元的節**：4 節，因為切在標題處比較合理：`pli.dn16.p01`（1,948）、`pli.mn134.p01`（1,976）、`pli.mn145.p01`（1,869）、`pli.an11.9.p02`（1,819）。
- **分節 id**：`pli.<uid>.p01`…，`group: "pli.<uid>"`；label 加「§n」，label_zh 加「第 n 節」。
- **locators**：整經 `{"conventional": "MN 41", "suttacentral": "mn41", "url": …}`；分節 `{"conventional": "MN 41:9–13", "suttacentral": "mn41:9.1–13.6", "url": …}`。`conventional` 用 SuttaCentral 的段落號（不是 PTS 頁碼）。
- **context**：SuttaCentral 導覽樹的上層節點，名稱取自 bilara-data `root/misc/site/name`（巴利文），例：`["Majjhimanikāya", "Mūlapaṇṇāsa", "Cūḷayamakavagga"]`；小部書以 `["Khuddakanikāya", "<書名>", …]` 開頭。分節再加上經名與分節起點所在的小標題（如 `["Dīghanikāya", "Sīlakkhandhavagga", "Brahmajālasutta", "2. Sīla", "2.2. Majjhimasīla"]`）。導覽名稱有時與原文 `:0.x` 標題不同（例：AN 1 第 1 品，導覽樹作 Cittapariyādānavagga，原文標題行作「1. Rūpādivagga」），原文標題行仍逐字保留在段內。
- **label**：`<縮寫> <編號> <巴利經名>`（取自 SuttaCentral 名稱檔），如「MN 41 Sāleyyakasutta」。名稱檔中無經名的 54 個 AN uid 只顯示編號。
- **label_zh**：
  - 有元亨寺標題者照錄 CBETA 目次（428 個）：長部 34、中部 152、小誦 9、法句經 26 品、經集 71、天宮事 85、餓鬼事 51。例：「中部 41 薩羅村婆羅門經」「法句經 1–20 雙品」「天宮事 1 椅子天宮」。標題內的〔 〕原樣保留（如「中部 93 阿攝惒經〔阿攝羅耶那〕」）。
  - 相應部：「相應部・<相應名> 12.2（Vibhaṅga）」，56 個相應名照錄元亨寺。各經標題不對應：兩邊在許多相應的編號不同，不能逐一對照。
  - 增支部、自說經、如是語經、長老偈、長老尼偈，以及經集 5.18／5.19（元亨寺把兩者合成一則「〔十六學童所問之結語〕」）：「<書名> <編號>（<巴利經名去掉 -sutta>）」。
  - 對照方式：Kp、Dhp、Vv、Pv、Snp 先核對每品的經數與 SuttaCentral 相同，再依序對應（`cbeta.py` 會在數目不符時中止）。
  - 起初我憑記憶列了 274 個中文標題，和 CBETA 比對後有 17 個不同，因此全部改為讀 CBETA。不同處：MN 12 師子吼大經、19 雙想經、20 想念止息經、68 那羅伽波寧村經、72 婆蹉衢多火〔喻〕經、82 賴吒惒羅經、93 阿攝惒經〔阿攝羅耶那〕；Kp 三歸文、十戒文、問沙彌文、三寶經、慈悲經；Dhp 賢品、安樂品、愛好品；SN 9 森林相應、53 靜慮相應。DN 34 個全部相同。

## 4. 清理步驟與已知文本問題

- **清理**（不更動任何字母或標點）：去頭尾空白、連續空白併為一個（288,412 個值有變動：287,637 個只是頭尾空白，bilara 值多以空格結尾；775 個含內部連續空白，多數是 `<j>` 換成空格後產生的）。英譯中的行內 html 去掉，文字保留：`<j>`（偈頌換行記號）換成空格，共 737 處；`<b>`、`<em>`、`<i lang='pi'>`、`<a href>` 的開始與結束標籤去掉，共 812 個。巴利原文沒有任何標記。全部值都已是 Unicode NFC。`verify.py` 用另寫的程式重做清理，逐行核對一致。
- **對齊是原樣**：Sujato 不逐段翻的地方，該行只有巴利文。包括：品末／經末記號（…niṭṭhitaṁ、Paṭhamaṁ.）、攝頌（uddāna）、法句經的故事標題（vatthu）、「…pe…」省略；他也會把數個巴利分段併成一段英譯，或濃縮重複的敘事（例：DN 1:1.4.4–1.4.8 的巴利文在英譯中濃縮進 1.4.3 一句）。因此讀英譯時應同時看相鄰各行的巴利文。
- **整節沒有英譯**（譯者濃縮重複內容所致）：`pli.dn32.p04`（DN 32:12.15–216，第二次誦出的護衛偈，英譯只說「repeating all the verses spoken」）、`pli.mn42.p02`（MN 42 與 MN 41 相同，英譯以「…」略過）、`pli.mn146.p04`（MN 146 第二天的開示，英譯只說「all unfolded just like the previous day」）。
- **天宮事**全部、**餓鬼事** 51 篇中的 50 篇只有巴利文：bilara-data 的 published 分支沒有其他英譯。其他網站的英譯（如 PTS 譯本）有版權，未使用。
- 巴利原文有 6 個空白分段（AN 3.102:4.3–4、AN 9.12:6.4、6.6、SN 35.24:1.5、SN 35.25:1.5），英譯在，該行只有 `en`。
- 來源是數位校訂本（非 OCR）；本次只核對「收錄文字＝來源文字」，沒有對照印本做逐字校勘。SuttaCentral 的段落號本身有範圍形式（如 `mn146:19-20.1`），`conventional` 照用。

## 5. 申請新增的 registry 實體

pali-vinaya 組可能也申請了 `tx-pli-mahasangiti` 或同類實體，請協調者合併。

```json
[
  {"id": "tx-pli-mahasangiti", "kind": "textual_transmission", "of_tradition": "buddhism",
   "name_zh": "巴利三藏 Mahāsaṅgīti 版（SuttaCentral 分段本）",
   "name_en": "Mahāsaṅgīti Tipiṭaka Buddhavasse 2500 (Pali; SuttaCentral segmented edition)",
   "note": "The Pali canon as transmitted in Theravāda; root text of the pli-* works (sources sc-pli-ms-sutta, sc-pli-ms-vin)."},
  {"id": "ic-suttacentral-translators", "kind": "interpretive_community",
   "name_zh": "SuttaCentral 當代英譯者（Bilara 平台，CC0）",
   "name_en": "SuttaCentral contemporary English translators (Bilara, CC0)",
   "note": "A translation is also an interpretation; layer = translation, not tradition-internal."},
  {"id": "bhikkhu-sujato", "kind": "interpreter", "community": "ic-suttacentral-translators",
   "name_zh": "Bhikkhu Sujato（當代上座部比丘；SuttaCentral 四部及小部多書英譯者）"},
  {"id": "kovilo-bhikkhu", "kind": "interpreter", "community": "ic-suttacentral-translators",
   "name_zh": "Kovilo Bhikkhu（當代比丘；SuttaCentral《餓鬼事》英譯者，進行中）"}
]
```

## 6. 需要協調者決定的事

1. **AI 使用請求（最重要）**：SuttaCentral 授權頁與 Sujato／Kovilo 的授權聲明都請求不要把內容用於生成式 AI 資料集或「AI-derived technologies」。法律上是 CC0／公有領域，但本專案以語言模型抽取主張。可選做法：(a) 照常使用，在介面與報告中清楚標示來源與請求；(b) 抽取只讀巴利原文，英譯只供人閱讀；(c) 先向 SuttaCentral 詢問；(d) 改用其他公有領域英譯（不完整、也不逐段對齊）。我只取得並記錄，未替使用者決定。
2. **來源紀錄是否合併**：本組用 `sc-pli-ms-sutta`，pali-vinaya 組用 `sc-pli-ms-vin`，兩者是同一個 bilara-data commit（b8defc2）與同一版本。我刻意用不同 id 以免互相覆寫；要合併時由協調者處理。
3. **CBETA 標題的授權是非營利**：`label_zh` 中的 428 個元亨寺標題與 56 個相應名來自 CBETA（CC BY-NC-SA 3.0 TW，限非營利）。本專案是個人非營利，可以用；若日後改成營利或改變授權，這些作品的 `label_zh` 要改回「（巴利經名）」格式：需修改 `build.py` 的 `label_zh_for()`／`chinese_titles()` 後重建（label 不是段落文字，但已提交的段落不可改，所以要在提交前決定）。
4. **無英譯的段**：pli-vv 全部 87 段、pli-pv 55 段，以及 DN 32 p04、MN 42 p02、MN 146 p04 只有巴利文；後續抽取需要能讀巴利文的流程，或明確標為只依原文。
5. **範圍外的小部書**（§1 列出）：是否另派人取得，請協調者決定。其中只有所行藏（Sujato 英譯 35 篇齊全）與本生經（547 個巴利檔中 Sujato 英譯 83 檔）有 CC0 英譯。

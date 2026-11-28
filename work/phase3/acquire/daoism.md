# 取材報告：daoism（道家與道教）

- 日期：2026-11-19　取材者：agent:claude-opus-5-5
- 腳本：`curation/phase3/acquire/daoism/`
  - `fetch.py`：下載。`fetch_all.py`：完整下載清單。
  - `build.py`：產生全部檔案。`verify.py`：交叉核對。
  - 輔助模組：`laozi.py`、`zhuangzi.py`、`shanshu.py`、`liaofan.py`、`zhws.py`（維基文庫 wikitext）、`sacred.py`（sacred-texts HTML）、`common.py`。
  - 人工對齊表：`zhuangzi_legge_align.json`。
- 重跑方式：先執行 `python3 -I curation/phase3/acquire/daoism/fetch_all.py`，再執行 `python3 -I curation/phase3/acquire/daoism/build.py`。
  - `build.py` 只讀 `.cache/sources/daoism/`。已驗證兩次執行的輸出位元組相同。
  - 寫入前，`build.py` 會把本組段落檔重設為 git HEAD 版本；從未提交的作品則先刪除舊檔。因為 `write_work()` 會原樣沿用同 id 的舊紀錄，不重設的話，重跑時新產生的內容會被舊檔蓋掉。
- 檢查：`python3 -m cekb corpus-check daodejing zhuangzi ganying yinzhiwen gongguoge liaofan`
  - 結果為 **OK，0 錯誤**。
  - 有 11 則警告，全部是同一件事：功過格小注的詮釋者 `youxuanzi` 尚未登錄 registry（見 §5）。
  - 沒有任何過長段落的警告。

## 1. 作品與段數；「完整」的定義與達成情形

| 作品 | system | 段數 | 單位 | 完整定義（任務書） | 結果 |
|---|---|---|---|---|---|
| `daodejing` 老子 | daojia | 81 | 一章一段 | 81 章；王弼本；王弼注與河上公章句（如有轉錄）；Legge SBE 39 | **完整**（各層收錄量見下方說明） |
| `zhuangzi` 莊子 | daojia | 315 | 維基文庫段落（289 段；其中 24 段因英譯過長再切為 2–3 部分） | 33 篇；Legge SBE 39–40；郭象注（如能乾淨分離） | **完整**（各層收錄量見下方說明） |
| `ganying` 太上感應篇 | daojiao | 33 | 意群；惡行清單每節約 5–10 條 | 全文；Legge SBE 40 | **完整**：全文與 Legge 英譯、腳注 28 則 |
| `yinzhiwen` 文昌帝君陰騭文 | daojiao | 13 | 意群 | 全文；Legge 譯本若 SBE 40 附錄有收 | **完整**（只有中文）。SBE 40 附錄 I–VIII 沒有《陰騭文》，因此無 Legge 譯本 |
| `gongguoge` 太微仙君功過格 | daojiao | 76 | 序、受持之法各一段；其餘一條一段 | 全文，只有中文 | **完整**：功格 36 條、過律 39 條，小注 13 則 |
| `liaofan` 了凡四訓 | daojiao | 41 | 篇內意群（由相連段落組成） | 全文，只有中文 | **完整**：四篇 119 段全收 |

合計 559 段。

各作品的完整性說明：

- **老子**
  - 王弼本經文 81 章全收。
  - 王弼注 405 則全收。第 31、66 章原本就無王弼注，已在段落 notes 註明。
  - 河上公章句 931 則全收，含河上公本經文與章名。
  - Legge 英譯 81 章及章後注 206 段全收，另收 Legge 在 SBE 39 目錄頁對第十四章注的〈Corrigendum〉。
- **莊子**
  - 33 篇 289 段經文全收。
  - Legge 英譯 33 卷全文逐段對齊。
  - 郭象注 2,977 則全收。
  - Legge 腳注 1,016 則全收。
- 字數核算（`verify.py`）：老子、感應篇、陰騭文、功過格、了凡四訓各頁正文與注文的每一個字，都能在段落文字或注釋塊中找到，逐字相同。功過格頁首的書名與門類總目共 47 字、各門條數小注 19 字，記在 `gongguoge.fanli` 的 notes。
- 莊子的檢核：各篇中文段落串接後與頁面全文相同；各卷 Legge 英文串接後與該卷譯文相同；每則 Legge 腳注都已附到段落。

## 2. 來源

授權宣告的出處：

- 維基文庫頁面：網站頁尾寫明 CC BY-SA 4.0（「本站的全部文字在知识共享 署名-相同方式共享 4.0协议之条款下提供」）。古籍本身屬公有領域。
- sacred-texts：見下方 `st-legge-sbe39-40` 的說明。

| source id | 內容 | 版本 | 授權 |
|---|---|---|---|
| `ws-laozi-wangbi` | 維基文庫〈道德經 (王弼本)〉：王弼注，「華亭張氏原本」，頁內按語稱據《四部備要》本；Textquality 75% | rev 12824403 | PD／CC BY-SA 4.0；yes |
| `ws-laozi-heshanggong` | 〈老子河上公章句〉及其 /上、/德經 兩頁（底本未註明） | revision 記於來源檔 | 同上 |
| `ws-zhuangzi` | 〈莊子〉主版本 33 篇子頁（各頁 Textquality 100%） | 34 頁 revision 記於來源檔 | 同上 |
| `ws-zhuangzi-zhushu` | 〈南華真經註疏〉35 卷（郭象注、成玄英疏，正統道藏本） | 36 頁 revision 記於來源檔 | 同上 |
| `ws-ganyingpian` | 〈太上感應篇〉 | revision 記於來源檔 | 同上 |
| `ws-yinzhiwen` | 〈文昌帝君陰騭文〉；Textquality 75% | 同上 | 同上 |
| `ws-gongguoge` | 〈太微仙君功過格〉（正統道藏）；TextQuality 75% | 同上 | 同上 |
| `ws-liaofan-sixun` | 〈了凡四訓〉，現代標點本 | 同上 | 同上 |
| `st-legge-sbe39-40` | Legge, *The Texts of Taoism*（SBE 39–40，1891），Internet Sacred Text Archive 轉錄本 | 見下方說明 | 見下方說明；**non_commercial** |
| `ws-laozi-skqs` | 〈老子道徳經 (四庫全書本)〉 | — | 只作校對 |
| `pg-legge-ttk-216` | Project Gutenberg #216（Legge 道德經譯本的另一份 ASCII 轉錄），自 PGLAF 鏡像站下載 | — | PD；只作校對 |

各來源網址：

- 維基文庫：`https://zh.wikisource.org/wiki/<頁名>`，頁名即上表所列。
- sacred-texts：`https://archive.sacred-texts.com/tao/sbe39/` 與 `…/tao/sbe40/`。
- Gutenberg：`https://gutenberg.pglaf.org/2/1/216/216.txt`。

`st-legge-sbe39-40` 的版本與授權：

- 版本：sacred-texts 標示「Scanned at sacred-texts 3/2001. J.B. Hare, redactor. Reformatted July 2003」。
- 授權宣告的出處：
  - 兩冊題名頁（sbe39000.htm、sbe4000.htm）寫明：「This text is in the public domain. These files may be used for any non-commercial purpose, provided this notice of attribution is left intact.」
  - 網站的 tos.htm 第 5 條、cnote.htm。
- 譯文出版於 1891 年，屬公有領域；限制只在轉錄本（非商業使用，並保留出處）。

下載方式：

- 維基文庫只讀條目路徑 `/wiki/<title>?action=raw`，另抓一次渲染頁，用來記錄 revision 與授權頁尾。這兩個網站的 robots.txt 禁止 `/w/`、`/api/`、`Special:`。
- sacred-texts 使用舊版靜態頁 archive.sacred-texts.com；新版網站是 JavaScript 應用程式。
- 同一主機兩次請求間隔 ≥1.6 秒，User-Agent 依指南設定。
- 共下載 307 個檔案，全部記錄在 `.cache/sources/daoism/fetch-log.json`。來源檔內的雜湊，是依 urls 順序把各檔 sha256 串接後再做的雜湊。

## 3. 切分規則與判斷

- **老子**：一章一段（`daodejing.01–81`）。
  - context 記上篇（道經）或下篇（德經）；locators 記河上公章名（如「體道」）與 Legge 頁碼。
  - 王弼注存為 commentaries，`anchors` 為注文所在的經文字元位置。
  - 河上公注另外存三樣東西：
    - `base_text`：河上公本經文全文；
    - `lemmata`：每則注之前的河上公本經文；
    - `anchors`：用 difflib 對齊王弼本後推算的位置。兩本各章相似度 0.82–1.00。
  - Legge 章後注存為 `james-legge`，layer 為 scholarly。
- **莊子**
  - 單位：維基文庫一個空行分隔的段落為一單位，id 為 `zhuangzi.篇.段`，group 為該篇。
  - 英譯對齊：Legge 英譯依 `zhuangzi_legge_align.json` 逐段對齊，每個中文段落記一段英文起句。
    - 這份對照表是我逐段讀中英文後判斷的。程式會檢查每個起句恰好出現一次、而且順序正確。
    - 大多數起點正好落在 Legge 段首；需要切在句中的有 16 處。
  - 長段落：有 24 段的英譯超過約 4,000 字元（語料檢查的上限）。這些段落在中英雙方都清楚對應的句首再切為 `.p01/.p02/.p03`。中文原文每段都不到 1,310 字，切分只是因為英譯太長。
  - 郭象注：取自《南華真經註疏》的〔注〕，用 difflib 對齊註疏本經文與維基文庫本後，分配到各段。對齊後，2,853 則的錨點前三字在兩本中一致；其餘 124 則的差異幾乎都是異體字（衆／眾、僞／偽）。
- **太上感應篇**：33 節。
  - 總綱、司過之神（兩節）、善行（兩節）、善報各成節；惡行清單之後的「如是等罪」、橫取人財、枉殺與非義之財、心念與改悔、三善三惡的結語也各為一節。
  - 惡行清單以分號句為界、同類相從，每節約 5–10 條，都不跨越轉錄本段落。
  - Legge 英文依各節起句切開。若 Legge 用一句話同時譯了前後兩節的交界，就在後一節開頭的子句處切開，例如「this is what is called a good man」對應「所謂善人」。
  - Legge 的旁注標題（The Thesis. 等）不放入正文，記在 context 與 notes。
- **陰騭文**：依內容切為 13 節，都不跨越轉錄本段落。內容依序是：帝君自述、史例、德目、宗教與教化、濟貧、公平與公益、護生、戒條（分兩節）、處世、修橋鋪路、慎獨、總結。
- **功過格**：序、受持之法各一段，其餘依門、依條切分，id 如 `gongguoge.gong1.04`、`gongguoge.guo4.06`。有兩處判斷：
  - 焚修門第一條在轉錄本斷成兩行（第一行以逗號結尾），合為一條。
  - 不軌門第一段含兩條（「傳教法…」與「注撰煙粉傳記…」，門下標六條），切為兩條。
- **了凡四訓**：依四篇及篇內子題（發心、工夫、效驗；十則善報故事、善的八種分辨、十種善行）把相連段落合成一節，一節不跨篇或子題，共 41 節，每節 76–655 字。

## 4. 清理步驟與已知文字問題

### 清理（各作品的 `notes` 都有記錄）

- **中文**
  - 小字注 `{{*|…}}` 移出正文，放入 commentaries 並保留位置。
  - `{{另|A|B}}`、`{{參|A|B}}` 只在正文保留 A；B 記在段落的 `variants` 與 notes。
  - 移除 `-{…}-` 標記（保留內容）、`[[連結|文字]]` 的連結語法，以及所有空白。
  - 標點依轉錄本保留，包括王弼本頁面的 ﹕﹗ 與莊子的（之德也，）等括號插字。
- **英文**
  - 移除 HTML、頁碼錨點、「[paragraph continues]」標記、腳注符號（連同其前的不換行空格）與圖片。
  - 被換頁拆開的段落重新接回；詩句保留分行。
  - 老子各章開頭的章號（「Ch. 1.」「2.」）刪除；Legge 的段號保留。
  - 圖片緊接的逗號：Legge 道德經章後注第一句原為「〔章名圖片〕, 'Embodying the Tâo.'」，刪除圖片後一併刪除其後的逗號。

### 已知問題（全部保留原樣，只加註）

1. **老子第 45 章**：維基文庫王弼本多出「其用不居」「其用不輟」「其用不差」三句，同站四庫全書本王弼本與河上公本都沒有。疑為轉錄者據他本增入，已在段落 notes 標示。第 16 章「公乃全，全乃天」、第 26 章「萬乘之主」與四庫本（作「王」）不同，也已加註。除此之外，王弼本經文與四庫本有 98.4% 的字依序相符，其餘差異多為異體字。
2. **頁面曾混入非經文行**：〈道德經 (王弼本)〉下篇標題下的「華亭張氏原本／晉王弼注」兩行，曾被讀進第 37 章。已修正，現在由程式排除。
3. **Legge 道德經與 Gutenberg #216 比對**：兩份獨立轉錄全文只有 4 處用字差異。
   - 第 16、57 章：maybe／may be。
   - 第 61、67 章：sacred-texts 本分別少了「a」與「I」。
   - 第 61、67 章已在段落 notes 說明。
4. **sacred-texts 轉錄的錯字**（保留原樣）：
   - Lien Shift（應作 Shû，01.05）
   - untroubled case（ease，01.07）
   - Dze-1î（06.06）
   - When 1 was（19.04）
   - the acute car（ear，26.08.p01）
   - treats with. clandestine（ganying.07）
   - 另有幾處多餘的空格或逗號。
5. **以圖片呈現的漢字無法取得**：老子章後注 175 處、莊子腳注 179 處、感應篇腳注 1 處。刪除後會留下「note , on」「( )」之類的空位，數量記在各注釋的 note。這些只出現在注中，譯文正文沒有。
6. **轉錄品質**：王弼本、陰騭文、功過格的頁面標 Textquality 75%；河上公、莊子、感應篇、了凡四訓的頁面未註明底本。
7. **中英對齊的錯位**：莊子有 4 處（涉及 5 個段落），Legge 的一句同時譯了兩段交界的文字，或句序與中文本不同（02.10/02.11、10.04、16.03、29.02），已在段落 notes 說明。其中 10.04 的首句「掊擊聖人…」Legge 沒有譯出。Legge 也有幾處段號異常（XVII §9 內出現「2.」、XXII「3,」），保留原樣。
8. **《南華真經註疏》的標記問題**：
   - 卷八有一則郭象注的結尾大括號被打在後面的疏之後，已修正為在疏之前結束。只動標記，沒有改任何字。
   - 卷五有一段疏含多餘的 `'''`；因為沒有收疏，不受影響。
9. **功過格條數不符**：救濟門標「十二條」，轉錄本只有 11 段，應有一段含兩條（可能是「賑濟…」與「濟饑渴之民…」）。依轉錄本分段，沒有依推測再切。
10. **同一則 Legge 腳注被兩段引用**：有 4 則 Legge 腳注在兩個段落各被引用一次，兩段都附上（Book IV 205:1、XXII 58:3、XXVIII 149:2、XXXIII 214:2）。

## 5. Registry 新增請求（2 項）

功過格的雙行小注是原書自帶的注（一般視為編者又玄子自注），用來說明條文的適用範圍與計算方式。為免與條文混讀，已移入 commentaries，需要以下實體：

```json
[
  {"id": "ic-gongguoge", "kind": "interpretive_community",
   "name_zh": "功過格傳統（《太微仙君功過格》及其後各種功過格）",
   "name_en": "Ledger-of-merit-and-demerit tradition (gongguo ge)",
   "note": "Daoist morality-book practice of daily self-scoring; Taiwei xianjun gongguo ge (preface 1171) is the earliest extant ledger."},
  {"id": "youxuanzi", "kind": "interpreter", "community": "ic-gongguoge",
   "name_zh": "又玄子（金，西山會真堂；《太微仙君功過格》序作者，原書雙行小注一般視為其自注）",
   "name_en": "Youxuanzi (compiler of the Taiwei xianjun gongguo ge, preface dated 1171)"}
]
```

其餘詮釋者（`wang-bi`、`heshanggong`、`guo-xiang`、`james-legge`）registry 都已存在。

## 6. 需要協調者決定的事

1. **成玄英疏**（4,087 則）能和郭象注乾淨分開，對齊方式也相同，可直接加入；但不在任務範圍內，沒有收。若要收，需新增 `cheng-xuanying` 與對應的 community。
2. **Legge 譯本授權**：sacred-texts 的轉錄本限非商業使用（`non_commercial`）。道德經另有 Gutenberg #216（公有領域，`yes`），但只有 ASCII、沒有變音符號，也沒有 Legge 的注，目前只用來校對。若日後需要可自由散布的版本，道德經可改用 Gutenberg；莊子與感應篇目前沒有其他乾淨的公有領域轉錄本可用。
3. **其他英譯**：Suzuki 與 Carus 1906 年的《陰騭文》《感應篇》英譯（公有領域，sacred-texts 上有）沒有收。陰騭文的譯本所據底本與維基文庫本次序不同，並刪去了史例。是否要以「另一譯本」的身分加入，請決定。
4. **未收的 Legge 材料**：序言、導論（包括第五章論感應篇），以及莊子各篇的導論（SBE 39 pp. 127–163），都沒有收。
5. **了凡四訓的歸屬**：依任務書歸入 `daojiao`。它的內容兼有儒（立命、改過、謙德）、佛（雲谷禪師、準提咒、回向、三輪體空）、道（功過格、符籙）三家，已寫在作品的 authority_zh 與 notes。比較統計時是否另作標示，請決定。
6. **老子第 45 章疑似增文**：目前只加註、不刪除。若要給讀者校正後的文字，需要一個有出處的校勘層。
7. **維基文庫上其他可用的注本**（都沒有收）：
   - 感應篇：〈太上感應篇 (李昌齡註鄭清之讃)〉、〈太上感應篇直講〉、〈太上感應篇集註〉；
   - 陰騭文：〈陰隲文註〉（朱珪）；
   - 老子：唐玄宗、宋徽宗、憨山等數十種注本（見〈道德經〉頁）。

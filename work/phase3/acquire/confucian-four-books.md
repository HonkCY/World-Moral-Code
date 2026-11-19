# 取材報告：confucian-four-books（四書：論語、孟子、大學、中庸）

- 日期：2026-11-19　取材者：agent:claude-opus-5-5
- 腳本：`curation/phase3/acquire/confucian-four-books/`（`fetch.py` 下載、`build.py` 產生、`verify.py` 檢查；`wikiparse.py`、`align.py` 為輔助模組）
- 重跑：`python3 -I curation/phase3/acquire/confucian-four-books/build.py`（只讀 `.cache/sources/confucian-four-books/`，輸出可重現；已驗證兩次執行位元組相同）
- 檢查：`python3 -m cekb corpus-check analects mencius daxue zhongyong` → **OK，0 錯誤、0 警告**（含不加 `--quiet-warnings` 的完整檢查）

## 1. 作品與段數；「完整」的定義與達成情形

| 作品 | 段數 | 單位 | 完整定義（任務書） | 結果 |
|---|---|---|---|---|
| `analects` 論語 | 499 | 朱熹《論語集注》分章，20 篇 | 全部 20 篇 | **完整**：20 篇 499 段，每段皆有原文、朱注全文、Legge 英譯 |
| `mencius` 孟子 | 279 | 朱熹《孟子集注》分章，7 篇 14 卷 260 章；13 個長章切成 32 段 | 全部 7 篇 14 卷 | **完整**：260 章全部有原文、朱注、Legge 英譯（逐段對齊 681 行） |
| `daxue` 大學 | 13 | 朱熹《大學章句》經一章、傳十章（傳十章切成 3 段） | 經一章、傳十章 | **完整**：11 章原文與朱注俱全；英譯缺傳五章一句（見 §4） |
| `zhongyong` 中庸 | 35 | 朱熹《中庸章句》33 章（第二十章切成 3 段） | 33 章 | **完整**：33 章原文、朱注、英譯俱全 |

- 各篇章數與朱熹自注「凡 N 章」逐篇核對相符（論語 20 篇、孟子 14 卷皆一致；鄉黨篇見 §3）。
- 朱熹注文：論語 890 塊、孟子 1,046 塊、大學 88 塊、中庸 159 塊，全部保留（含其所引程子、尹氏、趙氏等說）。
- **字數核算**（`verify.py --chars`）：四部書來源頁面上的每一個漢字，都能在產出的「原文＋朱注＋校記」中找到，差額為 0；唯一未存的是校記序號〔一〕的數字、頁面標題（大學章句／朱熹章句／中庸章句）與單獨成句的「右第N章」章號標記。
- 既有 10 個 phase-1 段落（analects.02.05–02.08、14.36、15.23；mencius.2A.06、4A.17、4A.26、6A.10）由 `write_work` 原樣保留（與 git HEAD 逐筆比對相同），未被重疊；新產生的同章原文經比對與其原文一致，證明章號對齊。`build.py` 在寫入前先把段落檔重設為 git HEAD 版本，因此重跑時只重產本組未提交的段落，已提交者永不改動。

## 2. 來源

| source id | 內容 | URL | 版本 | 授權（出處） |
|---|---|---|---|---|
| `ws-zh-sishu-jizhu` | 朱熹《四書章句集註》：論語集注卷一至十、孟子集注卷一至十四、大學章句、中庸章句（26 頁） | https://zh.wikisource.org/wiki/四書章句集註 及各子頁 | 各頁 revision id 與最後編輯時間記於來源檔 `pages`（皆早於 2026-11-17） | 頁面標 `{{PD-old}}`；網站頁尾：CC BY-SA 4.0（https://creativecommons.org/licenses/by-sa/4.0/deed.zh）；`redistributable: yes` |
| `ws-en-legge-analects` | James Legge, *Confucian Analects*（The Chinese Classics vol. I，1861／1893 二版），Books I–XX（20 頁） | https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects | 同上 | 作品索引頁 `{{translation license|original={{pd-old}}|translation={{pd-old}}}}`（Legge 卒於 1897）；頁尾 CC BY-SA 4.0；`yes` |
| `ws-en-legge-pinyin` | Legge, *The Great Learning*、*The Doctrine of the Mean*（vol. I）與 *The Works of Mencius*（vol. II，1861／1895）（16 頁） | 見來源檔 `urls` | 同上 | 同上；但人名已被改成拼音（見 §4） |

- 下載方式：兩個 Wikisource 的 robots.txt 對一般機器人禁止 `/w/`（index.php、api.php），但歡迎低速機器人讀取條目頁；因此以條目路徑 `https://<host>/wiki/<title>?action=raw` 取原始 wikitext，同主機間隔 ≥1.5 秒，User-Agent 依指南；另各取一次渲染頁，只用來記錄 revision id、最後編輯日期與授權頁尾。
- phase-1 已存的 12 個快照（論語集注卷一／七／八、孟子集注卷三／七／十一；Legge 論語 II／XIV／XV、孟子 chapter03／07／11）直接複製進快取，不重複下載；其 sha256 與 manifest 相同，且這些頁面目前版本的最後編輯時間皆早於快照時間，故即現行文本。
- 雜湊：來源檔 `sha256` 為各頁快取檔的雜湊，`combined_sha256` 為依 `pages` 順序串接後的雜湊。
- 已快取但未使用：大學章句序、中庸章句序、論語序說、讀論語孟子法、孟子序說（不屬四部作品本文，見 §6）。

## 3. 切分規則與判斷

- **論語**：一章一段，id `analects.BB.CC`，依朱熹分章；`locators` 記 `conventional`（如 1.1）、`zhuxi`（論語集注卷次・篇・章）、`legge`（Legge 章號）。Legge 與朱熹的分章在 20 篇中完全一致（以 Legge 頁面上所附中文逐章比對確認），唯一需判斷的是：
  - **鄉黨篇**：朱熹「舊說凡一章，今分為十七節」，並把「入太廟，每事問」注為「重出」。維基文庫轉錄把朱熹第一節拆成兩段、又把「寢不尸…」「升車…」兩節合成一段；依朱熹自己的「此一節…」節末注與 Legge X.1–X.18，編為 18 段（10.01–10.18），`locators.zhuxi` 記朱熹節次（X.14 為重出、不計節）。
  - **微子篇 18.8（逸民章）**：轉錄在注文「與，平聲。」後斷行成兩段，合併後該篇為朱熹所說 11 章。
  - Legge 英文去掉每章前的「Chapter N.」標題，章號改記在 `locators.legge`；Book II 頁面把第 18 章誤標為「Chapter XVII」，依位置記為 II.18 並加註。
- **孟子**：一章一段，id `mencius.<卷><A|B>.<CC>`（7 篇上下 = A/B）；`locators` 記 `conventional`（如 1A7）、`zhuxi`、`lines`。
  - 盡心上 7A41：轉錄把公孫丑之問與孟子之答分成兩段，合併後該篇為朱熹所說 46 章。
  - 採**逐段對齊格式**（`lines` + `line_meta`）：Legge 頁面每段英譯前附有該段中文；以中文比對把每段英譯對應到朱熹某章中的位置，將該章原文在相應處切成行（下一段第一個字之前切，開引號隨下一段）。各行原文串接後與該章原文逐字相同（程式內 assert）。行號 `1A7:3` 指該章第 3 個 Legge 段落。
  - 英譯超過約 3,600 字元或原文超過 1,200 字的章，只在「Legge 段落結束處恰好也是朱注節點」的位置切段（`.p01…`，`group` 記章號），段數取最少且大小平均；朱注隨其所接的經文分到各段。共 13 章切為 32 段：1A7、1B4、2A1、2A2、2B2、3A3、3A4、3B9、4A1、5B1、5B2、5B4、5B7。phase-1 的 2A6 不切。
- **大學**：依朱熹《大學章句》次序（非《禮記》古本），id `daxue.jing`、`daxue.zhuan01…zhuan10`。朱熹以大字寫在本文行中的文字——篇首「子程子曰…」、各章末「右經一章…／右傳之N章…」、傳五章的〈格物致知補傳〉——一律存為朱熹注（`commentaries`），不進原文。傳十章切為 3 段。
- **中庸**：33 章，id `zhongyong.01…33`；朱熹各章末「右第N章…」（轉錄以縮排 `::` 書寫）與篇首程子語存為朱熹注；29 章的「右第N章。」單獨成句，只用來編章號而不存（第 1、12、21、33 章的標記是長句開頭，保留）。第二十章切為 3 段。
- 每篇（論語、孟子）的朱熹篇題注（如「此為書之首篇…凡十六章」）另立一筆 commentary，掛在該篇第一章；大學、中庸的題下注與程子語掛在第一章。
- `context`：`["論語", "學而第一"]`、`["孟子", "梁惠王章句上"]`、`["大學章句", "經"|"傳"]`、`["中庸章句"]`。`label`／`label_zh` 用章首原句作識別（逐字取自原文）。

## 4. 清理步驟與已知文字問題

清理（每部作品的 `notes` 都有記錄）：去除 wikitext 標記（`{{ProperNoun}}`、`{{gap}}`、`[[連結|文字]]`→文字、繁簡轉換標記 `-{x}-`→x、`''`/`{{sc}}` 等）；去除段首全形空格、行內換行；去除註碼 ①…、〔一〕；朱熹注依原次序每個 `{{annotate}}` 一塊，◯／○ 分隔符保留。

已修正（皆屬標記錯誤，文字本身未改，逐段加註）：
1. **朱注漏標為注文**，混在《孟子》本文中（以 Legge 頁面所附另一版本的中文比對發現；該處皆無此文字）：3A3「陽虎，陽貨，魯季氏家臣也…」、3B4「羨，延面反…車工也。」、4B10「已，猶太也。楊氏曰…」。已移入朱注。
2. 章被斷成兩段：論語 18.8、孟子 7A41（合併）；鄉黨 10.1（合併）、10.16/10.17（依朱熹節末注拆開）。
3. **現代校記 27 則**（底本整理者所作，如「①『立』，原作『一』，據清仿宋大字本改」「〔一〕『修』原作『仁』…」，以及 `<ref>` 註）不是朱熹的話，已移出注文，逐條記在該段 `notes`。

未修正、只加註的問題：
4. **《孟子》本文 15 處疑似轉錄錯字**（與 Legge 頁面所附中文逐字比對；依「只用原文」規則不改字，段落 `notes` 並列兩頁文字）：6A2「袂諸西方」（Legge 頁：決）、2B2「东郭氏，公孙丑曰:」（簡體字與半形冒號）、3B3「丈失」（丈夫）、5A7「末聞」（未聞）、2B12「君士」（尹士）、4B31「如急去」（如伋去）、**5A8「孔子悅於魯衛」少一「不」字**（意思相反）、3A3「百榖」「谷祿」「余夫」、5A4「周余黎民」、5A2「郁陶」、3B1「范我馳驅」、7B14「旱干」、2A1「智能」（智慧）。全部 260 處字形差異（絕大多數是於/于、舉/擧之類異體）列在 `curation/phase3/acquire/confucian-four-books/legge-zh-differences.tsv`；論語、大學、中庸未見疑似錯字（差異皆為異體或 Legge 頁面本身的錯字）。
5. **Legge 孟子、大學、中庸頁面不是 Legge 原書的忠實轉錄**：人名地名被改成拼音（Gong Sun Chou、Guan Zhong、Zhong-ni、Zi-lu；同站 Legge 論語頁面仍用 Legge 拼法 Kwan Chung、Chung-ni、Tsze-lu），且改得不一致（6A10 同段有 zhong 與 chung）；頁面未說明數位來源。引用時應標明「Legge（維基文庫本，人名已現代化）」。論語頁面保留 Legge 拼法但去掉附加符號（Mang I、Tsze-hsia）。
6. 大學英文頁依《禮記》古本次序排列，已按中文改配到朱熹各章（傳三章兩段依朱熹次序）；該頁**沒有傳五章「此謂知本，此謂知之至也」的英譯**（中文印在經文段末，英文缺），故 `daxue.zhuan05` 只有原文與朱注。
7. 中庸英文頁有 4 段跨越朱熹章界（14/15、21/22、25/26、28/29），在下一章起句處切開英文（切點為原文句子開頭，記於作品 notes）。
8. Legge 論語 Book II 章號重複（見 §3）；Book VII 一處章號缺句點（不影響）。
9. 轉錄頁的底本頁面未標明；從校記內容（據清仿宋大字本、「吳英…詳本書附錄四書章句集注定本辨」）看，應是中華書局新編諸子集成本（1983）一類的現代點校本。
10. Legge 在原書中的大量注解不在這些頁面上（掃描對照版 1893 只轉錄了 Book I），本次未取。

## 5. Registry 新增請求（選用，2 項）

現有 registry 已有本組所需的 `zhu-xi`、`james-legge`、`confucianism`；作品資料不依賴新實體。以下兩項建議加入，方便日後標示主張所依據的文本形態（例如陽明主張古本《大學》）：

```json
[
  {"id": "tx-daxue-zhangju", "kind": "textual_transmission", "of_tradition": "confucianism",
   "name_zh": "《大學》朱熹章句本（經一章、傳十章；改定次序並補格物致知傳）",
   "name_en": "Zhu Xi's rearranged Great Learning (Daxue zhangju)",
   "note": "Order differs from the Liji 'old text' (古本大學) defended by Wang Yangming; the 補傳 is Zhu Xi's own text and is stored as commentary."},
  {"id": "tx-zhongyong-zhangju", "kind": "textual_transmission", "of_tradition": "confucianism",
   "name_zh": "《中庸》朱熹章句本（三十三章）",
   "name_en": "Zhu Xi's Doctrine of the Mean in 33 chapters (Zhongyong zhangju)",
   "note": "Same wording as Liji ch. 31; the chapter division is Zhu Xi's (Zheng Xuan divides differently)."}
]
```

## 6. 需要協調者決定的事

1. **朱熹序文**（大學章句序、中庸章句序、論語序說、讀論語孟子法、孟子序說）：重要的朱熹詮釋（道統、人心道心、小學大學之教），但不屬四部作品本文、也不在任務指定頁面內，所以沒有放進段落。頁面已快取；建議另立一部 `tradition_commentary` 作品（interpreter `zhu-xi`）。注意：維基文庫〈中庸章句序〉轉錄不全，止於「其曰『天命率性』，則道心之謂也」，〈大學章句序〉頁標「Textquality 75%」，需另找底本。
2. **Legge 拼音化文本**是否接受（目前接受並明確標註），或改用忠實轉錄本（需另找來源或逐頁抓取掃描對照頁）。
3. 上述 **15 處疑似錯字**：目前只標註不改。若要給讀者修正後的文字，需要一個有出處的校勘層。
4. 格式並存：phase-1 的 10 段保持舊格式（`embedded_commentary`，英文含「Chapter N.」）；新論語段用 `texts` + `commentaries`；孟子、大學、中庸用逐段對齊的 `lines`。下游呈現需同時支援。
5. 授權疑慮（輕微）：底本的現代標點與校記在部分法域可能有整理者權利；維基文庫以 PD-old 發布，我們保留標點、把校記移到 notes 並標明出處。

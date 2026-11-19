# 第三階段語料取得報告：bible 組（希伯來聖經／舊約、新約、第二正典）

日期：2026-11-19　取得者：agent:claude-opus-5-5　腳本：`curation/phase3/acquire/bible/build.py`（重建：`python3 -I curation/phase3/acquire/bible/build.py`；下載：`fetch.sh`）

結果：**83 部作品、4,807 個段落**，`python3 -m cekb corpus-check <83 ids> --quiet-warnings` → **OK（0 錯誤）**。不加 `--quiet-warnings` 時只有 78 則「translation only」警告，全部來自 2 Esdras（無原文，見 §6）；沒有任何「long segment」警告。同一份快取重建兩次，所有輸出檔的雜湊相同（決定性已驗證）。

## 1. 作品與段落數；「完整」的定義

| 群組 | 作品數 | 段落數 | tradition / system |
|---|---|---|---|
| 舊約（希伯來聖經，39 卷） | 39 | 3,003 | `judaism`，並加 `"also_scripture_of": ["christianity"]` |
| 新約（27 卷） | 27 | 1,200 | `christianity` |
| 第二正典與東正教／附錄書卷 | 17 | 604 | `christianity`（加 `canonical_in`） |

「完整」的意思：每卷書 WEB 與和合本的**每一節**（含詩篇標題），以及原文版本的**每一節**（WLC 23,213 節、SBLGNT 7,939 節、Brenton 希臘文第二正典各節），都恰好出現在一個段落的一行裡。建置時逐卷檢查（以參照與全文字串雙重比對），83 部全部達成，`coverage.complete = true`。例外與限制（都已寫入 work/segment 的 notes）：

* `matthew`：第一階段的 5 個段落（5:10–12、5:38–42、5:43–48、6:1–4、7:12，共 19 節）依規定原樣保留；它們用的是第一階段來源（MorphGNT 版 SBLGNT、bible-api 的 WEB），**沒有中文**。其餘段落都有希臘文、英文、中文。
* `esther-greek`、`prayer-of-azariah`、`susanna`、`bel-and-the-dragon` 只收希臘文增補部分（範圍見 §3），完整性以「增補全文」計。
* `2-esdras`：只有英譯（無原文，見 §6）。

| work id | 中文名 | tradition | 段落 | 行數 | 完整 |
|---|---|---|---|---|---|
| genesis | 創世記 | judaism | 170 | 1533 | 是 |
| exodus | 出埃及記 | judaism | 156 | 1213 | 是 |
| leviticus | 利未記 | judaism | 110 | 859 | 是 |
| numbers | 民數記 | judaism | 176 | 1288 | 是 |
| deuteronomy | 申命記 | judaism | 135 | 959 | 是 |
| joshua | 約書亞記 | judaism | 84 | 658 | 是 |
| judges | 士師記 | judaism | 86 | 618 | 是 |
| ruth | 路得記 | judaism | 9 | 85 | 是 |
| 1-samuel | 撒母耳記上 | judaism | 113 | 810 | 是 |
| 2-samuel | 撒母耳記下 | judaism | 99 | 695 | 是 |
| 1-kings | 列王紀上 | judaism | 99 | 816 | 是 |
| 2-kings | 列王紀下 | judaism | 99 | 719 | 是 |
| 1-chronicles | 歷代志上 | judaism | 126 | 942 | 是 |
| 2-chronicles | 歷代志下 | judaism | 121 | 822 | 是 |
| ezra | 以斯拉記 | judaism | 47 | 280 | 是 |
| nehemiah | 尼希米記 | judaism | 57 | 406 | 是 |
| esther | 以斯帖記 | judaism | 23 | 167 | 是 |
| job | 約伯記 | judaism | 116 | 1070 | 是 |
| psalms | 詩篇 | judaism | 249 | 2577 | 是 |
| proverbs | 箴言 | judaism | 96 | 915 | 是 |
| ecclesiastes | 傳道書 | judaism | 21 | 222 | 是 |
| song-of-songs | 雅歌 | judaism | 17 | 117 | 是 |
| isaiah | 以賽亞書 | judaism | 183 | 1292 | 是 |
| jeremiah | 耶利米書 | judaism | 209 | 1364 | 是 |
| lamentations | 耶利米哀歌 | judaism | 39 | 154 | 是 |
| ezekiel | 以西結書 | judaism | 177 | 1273 | 是 |
| daniel | 但以理書 | judaism | 44 | 357 | 是 |
| hosea | 何西阿書 | judaism | 21 | 197 | 是 |
| joel | 約珥書 | judaism | 8 | 73 | 是 |
| amos | 阿摩司書 | judaism | 26 | 146 | 是 |
| obadiah | 俄巴底亞書 | judaism | 2 | 21 | 是 |
| jonah | 約拿書 | judaism | 6 | 48 | 是 |
| micah | 彌迦書 | judaism | 13 | 105 | 是 |
| nahum | 那鴻書 | judaism | 5 | 47 | 是 |
| habakkuk | 哈巴谷書 | judaism | 8 | 56 | 是 |
| zephaniah | 西番雅書 | judaism | 5 | 53 | 是 |
| haggai | 哈該書 | judaism | 6 | 38 | 是 |
| zechariah | 撒迦利亞書 | judaism | 34 | 211 | 是 |
| malachi | 瑪拉基書 | judaism | 8 | 55 | 是 |
| matthew | 馬太福音 | christianity | 171 | 1052 | 是 |
| mark | 馬可福音 | christianity | 102 | 678 | 是 |
| luke | 路加福音 | christianity | 175 | 1150 | 是 |
| john | 約翰福音 | christianity | 112 | 879 | 是 |
| acts | 使徒行傳 | christianity | 129 | 1004 | 是 |
| romans | 羅馬書 | christianity | 65 | 436 | 是 |
| 1-corinthians | 哥林多前書 | christianity | 67 | 437 | 是 |
| 2-corinthians | 哥林多後書 | christianity | 39 | 257 | 是 |
| galatians | 加拉太書 | christianity | 22 | 149 | 是 |
| ephesians | 以弗所書 | christianity | 21 | 155 | 是 |
| philippians | 腓立比書 | christianity | 17 | 104 | 是 |
| colossians | 歌羅西書 | christianity | 16 | 95 | 是 |
| 1-thessalonians | 帖撒羅尼迦前書 | christianity | 14 | 89 | 是 |
| 2-thessalonians | 帖撒羅尼迦後書 | christianity | 7 | 47 | 是 |
| 1-timothy | 提摩太前書 | christianity | 21 | 113 | 是 |
| 2-timothy | 提摩太後書 | christianity | 14 | 83 | 是 |
| titus | 提多書 | christianity | 8 | 46 | 是 |
| philemon | 腓利門書 | christianity | 5 | 25 | 是 |
| hebrews | 希伯來書 | christianity | 47 | 303 | 是 |
| james | 雅各書 | christianity | 20 | 108 | 是 |
| 1-peter | 彼得前書 | christianity | 16 | 105 | 是 |
| 2-peter | 彼得後書 | christianity | 8 | 61 | 是 |
| 1-john | 約翰一書 | christianity | 19 | 105 | 是 |
| 2-john | 約翰二書 | christianity | 3 | 13 | 是 |
| 3-john | 約翰三書 | christianity | 3 | 15 | 是 |
| jude | 猶大書 | christianity | 3 | 25 | 是 |
| revelation | 啟示錄 | christianity | 76 | 405 | 是 |
| tobit | 多俾亞傳（多比傳） | christianity | 24 | 244 | 是 |
| judith | 友弟德傳（猶滴傳） | christianity | 34 | 339 | 是 |
| esther-greek | 艾斯德爾傳希臘文補錄（以斯帖補篇） | christianity | 8 | 46 | 是 |
| wisdom | 智慧篇（所羅門智訓） | christianity | 43 | 436 | 是 |
| sirach | 德訓篇（便西拉智訓） | christianity | 132 | 1360 | 是 |
| baruch | 巴路克（巴錄書；第 6 章為耶肋米亞書信） | christianity | 19 | 213 | 是 |
| 1-maccabees | 瑪加伯上（馬加比一書） | christianity | 87 | 924 | 是 |
| 2-maccabees | 瑪加伯下（馬加比二書） | christianity | 53 | 555 | 是 |
| prayer-of-azariah | 達尼爾書希臘文補錄：阿匝黎雅祈禱與三青年頌（亞撒利雅禱詞與三童歌） | christianity | 6 | 67 | 是 |
| susanna | 達尼爾書希臘文補錄：蘇撒納傳（蘇撒拿傳） | christianity | 7 | 64 | 是 |
| bel-and-the-dragon | 達尼爾書希臘文補錄：貝耳與大龍（比勒與大龍） | christianity | 4 | 42 | 是 |
| 1-esdras | 以斯拉續編上（1 Esdras） | christianity | 43 | 448 | 是 |
| prayer-of-manasseh | 瑪拿西禱詞 | christianity | 1 | 15 | 是 |
| psalm-151 | 詩篇第一百五十一篇 | christianity | 1 | 8 | 是 |
| 3-maccabees | 馬加比三書 | christianity | 20 | 228 | 是 |
| 2-esdras | 以斯拉續編下（2 Esdras） | christianity | 78 | 944 | 是 |
| 4-maccabees | 馬加比四書 | christianity | 44 | 484 | 是 |

（`psalm-151` 與 `prayer-of-manasseh` 各只有 1 段，因全篇只有 7／15 節。）

## 2. 來源（`data/corpus/sources/`）

| source id | 用途 | 版本 / 雜湊 | 授權與出處 | redistributable |
|---|---|---|---|---|
| `oshb-wlc` | 舊約原文（希伯來文／亞蘭文） | github.com/openscriptures/morphhb master@db6c5c9b…（WLC 4.20）；39 卷 XML + VerseMap.xml 串接 sha256 26b89320… | WLC 文字為公有領域；OSHB 的詞形標記為 CC BY 4.0（未使用）。見 repo 的 LICENSE.md、README.md，及各卷 OSIS header `<rights>Public Domain</rights>` | yes |
| `sblgnt` | 新約原文 | github.com/LogosBible/SBLGNT master@d7f35adc…（文本 v1.2，2023-07-10）；text+xml 串接 sha256 4c845df6… | **CC BY 4.0**（repo README 與 LICENSE；版本紀錄 v1.1，2022-12-19「Update public version and license on github」）。第一階段 MorphGNT 檔案仍寫 EULA，已過時 | yes |
| `ebible-engwebu` | 英譯（全部 83 部） | eBible.org `engwebu_usfm.zip` sha256 8115a429…（檔案日期 2026-11-19） | 公有領域（eBible.org 詳細頁與 zip 內 copr.htm）；「World English Bible」為商標，改動文字者不得沿用其名 | yes |
| `ebible-cmn-cu89t` | 中譯（舊約、新約） | eBible.org `cmn-cu89t_usfm.zip` sha256 ccf6cc2c…（檔案日期 2026-11-09） | eBible.org 只寫「Public Domain」。見 §6 第 1 點 | **unclear** |
| `ebible-grcbrent` | 第二正典希臘文 | eBible.org `grcbrent_usfm.zip` sha256 9de434f4…（檔案日期 2026-11-04） | 公有領域（Brenton 1851 年版，eBible.org 詳細頁與 copr.htm） | yes |
| `ebible-eng-brenton` | 只用於對齊，**沒有任何文字進入段落** | eBible.org `eng-Brenton_usfm.zip` sha256 40115b0d… | 公有領域 | yes |

指定的中文本「確切是哪一個」：eBible.org 代碼 **cmn-cu89t**（CHNCUV），標題「**新標點和合本** / Chinese Union Version (traditional)」，用「上帝」的版本（創 1:1「起初，上帝創造天地。」），新式標點，有原版的專名號與譯者增字標記（USFM `\pn`、`\add`）。

英文選 **WEB Updated（engwebu，以 LORD 表示神名）** 而非第一階段 bible-api 的 Classic WEB（Yahweh）：希伯來聖經在此以猶太教經典為主，猶太傳統不念出神名；新約與第二正典兩版文字相同。

## 3. 切分規則與判斷

* **行 = 節**，`ref` 為 `"章:節"`；鍵 `o`（原文：`hbo`／`arc`／`grc`）、`en`（WEB）、`zh`（和合本，`zh-Hant`）。行依 WEB 與和合本共用的英文（KJV 系）節數排列。
* **希伯來文節數**：依 OSHB `wlc/VerseMap.xml` 對應；共 2,034 行的希伯來文節號不同（如創 31:55 = 希伯來文 32:1、瑪 4:1–6 = 3:19–24、珥 2:28–32 = 3:1–5），該行加 `ref_o` 記原文節號，段落加 `locators.hebrew`。某希伯來節跨兩個英文節時，放在它開始的那一行（如王上 18:33 行含希伯來文 18:33–34）。
* **詩篇標題**：WEB／和合本把標題印成不編號的 `\d`，存為 `N:0` 行；希伯來文把標題算作第 1（或 1–2）節時，該希伯來文也放在 `N:0`（如詩 51:0 = 希伯來文 51:1–2），否則標題只有譯文、原文仍在第 1 行。詩 119 篇依 22 個字母小節切成 22 段（WEB 的 ALEPH… 是標題，不是經文，存在 `headings_en`）。
* **段落（pericope）**：每章各自切，不跨章。界線證據取自各來源的分段：WEB `\p`、`\b`、`\s`/`\ms`/`\d`、`\sp`；和合本 `\p`、`\b`、`\r`（平行經文標記）；希伯來文的開段 פ／閉段 ס（馬所拉分段）；SBLGNT 的 `<p>`；Brenton 希臘文的 `\p`。再以動態規劃決定切點：每段目標 3–15 節，越多來源同時分段的位置越優先；2 節以下的段只在三個來源都分段時才保留；名單、箴言 10–29 章等沒有分段的長章依篇幅切；字元上限（有中文時 3,800，第二正典 5,000）確保不觸發長段警告。結果：平均 7.8 節／段，中位數 8，最大 17 節。例：羅 12:1–2、12:3–8、12:9–21、13:1–7、13:8–10；出 20:1–7、20:8–12、20:13–17；利 19 依主題切成 5 段；哀 3 依離合體三節一組。
* 不跨章的代價：少數跨章的經典段落被章界切開（如賽 52:13–53:12 分在 `isaiah.52.11-15` 與 `isaiah.53.01-12`）。
* **id**：`<書卷>.章.起節-迄節`，章、節補零（詩篇章號 3 位；超過 99 節的章節號 3 位，如 `psalms.119.001-008`、`2-esdras.07.001-009`），單節如 `matthew.07.12`。`group` = `<書卷>.章`。
* **馬太福音**：第一階段 5 段強制保留，鄰段在其邊界切開（5:1–9、5:13–16 … 5:31–32、5:33–37、6:5–15、7:7–11、7:13–14）。這 5 段由 `write_work` 原樣帶入（沒有 `order`，舊格式 `texts`）。
* **第二正典的希臘文**：WEB 第二正典是 Brenton 英譯的現代化版本，而 eBible 的 Brenton 英文與 Brenton 希臘文節數一致，所以先用詞彙相似度把 WEB 每節對到 Brenton 英文（單調動態規劃；Sirach 30–36 章用多回合處理希臘文抄本的錯簡），再取同號的希臘文。對照表：`curation/phase3/acquire/bible/dc_alignment.tsv`。驗證：13 部整卷第二正典的每一節 Brenton 希臘文都恰好出現一次（字元總數一致）。
* **只收增補的作品**：`esther-greek` = WEB「Esther (Greek)」的 1:1（增補 A）、3:13（B）、4:18–47（C）、5:1–2（D）、8:13（E）、10:4–14（F）。WEB 把 A、B、E 併入單節，所以這三節也含幾句原有經文。`prayer-of-azariah` = 希臘文但以理書 3:24–90；`susanna` = 第 13 章；`bel-and-the-dragon` = 第 14 章（天主教章節編號）。希伯來文以斯帖記與但以理書是 `esther`、`daniel`。
* **德訓篇序言**：另成一段 `sirach.prologue`，用 `texts` 格式（WEB 印成一個導言段落，Brenton 編為 1:1–1:1g，無法逐行對齊）。
* **納入範圍的判斷**：除指定的第二正典外，另收 WEB 中東正教正典或附錄的書卷：`1-esdras`、`prayer-of-manasseh`、`psalm-151`、`3-maccabees`（東正教正典）、`2-esdras`、`4-maccabees`（附錄）。依 WEB 各書導言寫明正典地位（`authority_zh`、`canonical_in`）。若協調者認為超出範圍，可直接不使用這 6 部，不影響其他作品。

## 4. 清理步驟與已知文字問題

清理（逐項記在 source 與 work 的 notes）：
* WEB / 和合本 / Brenton（USFM）：刪除腳註 `\f…\f*`、交叉引用 `\x…\x*`、Strong 編號屬性、字元樣式標記（保留內容）；標題、說話者標記、書卷導言不算經文；空白合併。和合本另刪除全部空白（只來自換行與標記）。
* WLC（OSHB）：刪除詞素分隔 `/`、所有 `<note>`（WLC 校勘註、Qere 讀法、替代重音、KJV 節號註），保留 Ketiv；開段／閉段標記改為結構資訊；保留母音點與重音符號，不做 Unicode 正規化（OSHB 建議）。
* SBLGNT：刪除異文標記 ⸀⸁⸂⸃⸄⸅（及 ⸀1、⸀2 的數字），保留 [ ] 與 ⟦ ⟧；省略號用 U+02BC（第一階段 MorphGNT 用 U+2019）。

已知問題（都寫在相關段落的 notes）：
* 譯本與原文分節不同時，**段落層級的文字完整，但個別行可能錯開**：王上 18:33–34、20:2–3、22:43–44；詩 13:5–6；腓 1:16–17（WEB 用多數本次序，與 SBLGNT／和合本相反）；徒 19:40–41、林後 13:12–14、約三 14–15；第二正典 12 行沒有希臘文（該節希臘文併在同段相鄰行，或 Brenton 無此節：以斯帖補篇 4:21 等 6 行、德訓篇 3:25、33:18、33:32、亞撒利雅禱詞 3:53、3:68、馬加比四書 8:28）。
* **跨章**的錯開（文字分在相鄰兩段）：賽 64:1 的希伯來文在 63:19 行；啟 12:18（SBLGNT／和合本）在 WEB 是 13:1 開頭；本和合本把約 7:53 印在 8:1。
* 原文沒有的節（該行只有譯文）：尼 7:68（列寧格勒抄本無）；SBLGNT 省略的節（太 17:21、18:11、23:14；可 7:16、9:44、9:46、11:26、15:28；路 17:36、23:17；約 5:4；徒 8:37、15:34、24:7、28:29）；羅 16:25–27 頌讚（SBLGNT 無；WEB 放在 14:24–26；和合本在 16:25–27）。
* WEB 德訓篇有 24 個只有節號、沒有文字的節（WEB 註明「最佳抄本無此節」），不建立行，已列在 work notes。
* 希伯來文 Ketiv 未加母音（如詩 51:2「הרבה」），Qere 未收。
* 亞蘭文：但 2:4b–7:28、拉 4:8–6:18、7:12–26、耶 10:11。整段都是亞蘭文的段落 `line_meta.o.lang = "arc"`，混合段落維持 `hbo` 並在 notes 列出亞蘭文節。

## 5. 請求新增的 registry 項目

```json
[]
```

（使用的 `judaism`、`christianity`、`catholicism`、`orthodoxy` 都已存在。）

## 6. 需要協調者決定的事

1. **和合本授權**：eBible.org 標「public domain」，但標題是「新標點和合本」——1988/89 年香港聖經公會的新標點修訂本（如「不致滅亡」等用字），其標點／用字修訂是否另有版權，eBible 沒有說明，故 `redistributable: "unclear"`。若要公開再散布，需確認或改用 1919 年原版的數位本。
2. **語言碼 `arc`**：取得指南的語言碼表沒有亞蘭文；我用 ISO 639 的 `arc` 標記整段亞蘭文的段落（共 39 段）。若下游只接受表內代碼，可改回 `hbo`（notes 已記亞蘭文範圍）。
3. **範圍**：多收了 6 部東正教／附錄書卷（§3 最後一點）。
4. **馬太福音的中文缺口**：第一階段 5 段沒有中文，且不可修改；如需中文，只能另加一層（例如 commentary/translation 層）。
5. **2 Esdras 無原文**：原文（希伯來／亞蘭文）已佚，主要靠拉丁文傳世；指定規則只允許公有領域的希臘文原文，故只收英譯。如需拉丁文（Clementine Vulgate 附錄的 4 Esdras），可另行加入，但它是譯本，不應標為 `original`。
6. **不跨章**的切分規則（§3）。若希望跨章段落（如賽 52:13–53:12），需要放寬 id 格式。
7. 只收 Ketiv（不收 Qere）。

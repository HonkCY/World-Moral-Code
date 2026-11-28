# Phase 3 取材報告：pali-commentary（南傳注釋書、清淨道論 1–2、彌蘭王問經）

- 日期：2026-11-19　取材者：agent:claude-opus-5-5
- 腳本：`curation/phase3/acquire/pali-commentary/`（`fetch.py` 下載、`build.py` 由快取確定性重建、`verify.py` 獨立驗證；輔助模組 `cscd.py`、`nikaya.py`、`minor.py`、`milinda.py`、`scmap.py`、`units.py`）
- 原始下載：`.cache/sources/pali-commentary/`（tipitaka-xml 稀疏 clone、bilara-data 稀疏 clone、sacred-texts 靜態頁）
- `python3 -m cekb corpus-check <10 部> --quiet-warnings` → **OK（0 錯誤）**；不加 `--quiet-warnings` 亦 **0 警告**。
- `build.py` 連跑兩次輸出逐位元組相同（確定性已驗證）。

## 1. 作品與段數；「完整」的定義與達成情況

| 作品 id | 書名 | 段數 | 組數 | 巴利字元 | 完整？ |
|---|---|---:|---:|---:|---|
| pli-att-dn | Sumaṅgalavilāsinī（長部注） | 384 | 36 | 1,712,119 | 是：序（Ganthārambha、Nidāna＝第一結集）、34 經注、Nigamana |
| pli-att-mn | Papañcasūdanī（中部注） | 557 | 154 | 2,251,464 | 是：序、152 經注、Nigamana |
| pli-att-sn | Sāratthappakāsinī（相應部注） | 1,090 | 946 | 1,633,295 | 是：五品全部經注、序、Nigamana |
| pli-att-an | Manorathapūraṇī（增支部注） | 1,134 | 891 | 1,978,131 | 是：一集至十一集全部（含 Etadagga 長老傳） |
| pli-att-kp | Paramatthajotikā I（小誦注） | 83 | 11 | 368,904 | 是：序、九篇、結語 |
| pli-att-snp | Paramatthajotikā II（經集注） | 276 | 75 | 1,113,272 | 是：序、五品 73 單元、結語 |
| pli-att-dhp | Dhammapada-aṭṭhakathā（法句經注） | 490 | 307 | 1,558,732 | 是：序、305 則故事（涵蓋 423 偈）、結語 |
| pli-att-pm | Kaṅkhāvitaraṇī（波羅提木叉注） | 353 | 325 | 453,618 | 是：比丘與比丘尼戒經注全書 |
| pli-vism | Visuddhimagga 第 1–2 品 | 40 | 26 | 127,237 | 是（指派範圍）：卷首 Nidānādikathā＋第 1 品戒＋第 2 品頭陀支；第 3–23 品不在指派內 |
| pli-mil | Milindapañha（巴利＋Rhys Davids 英譯） | 315 | 248 | 657,347（英 797,662） | 是：巴利全書 248 問（＝SuttaCentral mil1–mil8 全部）；英譯第 I–VII 卷正文全收 |
| **合計** | | **4,722** | **3,019** | **≈ 11.85 M** | |

「完整」的檢驗方式（`verify.py`，以另一套純正則抽取、不經 build 的 ElementTree 程式）：

- 每部作品所有段落的巴利行依序串接後，與 CSCD 原檔重新抽出的全文**逐字相同**（字元數一致，例：Sv 1,716,193 = 1,716,193）；Kaṅkhāvitaraṇī 比對 vin04t 中注釋部分，Vism 比對第 3 品之前的部分。即每一行（含標題、偈頌、品末結語）都在且只在一個段落裡。
- 每一行巴利文都是原檔的逐字子字串（0 例外）。
- 3,138 個英文段落都是 sacred-texts 原頁文字的逐字子字串（1 段因下述頁面修復而跨兩處，分兩段逐字成立）。

## 2. 來源與授權

| source id | 來源 | 版本 | 授權（出處） | redistributable |
|---|---|---|---|---|
| `vri-cscd-romn-pali-commentary` | VRI 第六次結集版（Chaṭṭha Saṅgāyana Tipiṭaka，CSCD）羅馬字 XML，GitHub 鏡像 https://github.com/VipassanaTech/tipitaka-xml （romn/），亦見 https://tipitaka.org/romn/ | `main@69228f330f92af92fa3995609d73ac952c1a1586`，48 檔各自 sha256 | 鏡像 README.md：“These files are made freely available for non-commericial [sic] use. Please attribute Vipassana Research Institute when incorporating these files into your projects.”；tipitaka.org 頁尾 “Copyright Vipassana Research Institute”。巴利原典本身為公有領域，條款針對 VRI 數位版。 | non_commercial |
| `rhysdavids-milinda-sbe35-36` | T. W. Rhys Davids 英譯 *The Questions of King Milinda*（SBE 35, 1890；SBE 36, 1894），Internet Sacred Text Archive 靜態頁 https://archive.sacred-texts.com/bud/sbe35/ 與 /sbe36/ | 37 頁各自 sha256 | 譯文出版於 1890/1894，公有領域；轉錄聲明（sbe3500.htm 標題頁）：“This text is in the public domain. These files may be used for any non-commercial purpose, provided this notice of attribution is left intact.” | non_commercial |
| `sc-bilara-ms-reference-pali-commentary` | SuttaCentral bilara-data（published 分支）的 Mahāsaṅgīti 參照表（msdiv 段號、PTS 頁碼）與標題 | `published@b8defc2a2297f07c69afd71f38226c4b6e4de461`，9,950 檔合併雜湊 | bilara-data LICENSE.md：CC0。**只用作定位資料（段號→經號、Milinda 編號），沒有任何文字進入段落。** | yes |

說明：

- VRI 來源 id 帶群組後綴，只為避免多個代理同時寫入同名檔；與其他群組的 VRI 記錄是同一版本，協調者可合併。
- 新版 sacred-texts.com 改為 JavaScript 應用，故採用其保留的靜態舊站 archive.sacred-texts.com（robots.txt 允許；每頁間隔 1.5 秒；UA `cekb-corpus-fetcher/0.3`）。
- 注釋書與清淨道論**沒有可自由授權的譯本**（Ñāṇamoli、Bodhi 等英譯受版權保護）；依指派只收巴利文。

## 3. 切分規則與判斷

共通：行對齊格式，`line_meta = {"o": 巴利, source vri-cscd-…}`；每段落、標題、整首偈（gatha1…gathalast 以一個空格相連）各為一行；`ref` = CSCD 段號 n，無號行為 `<n>.<k>`，單元第一個編號段之前為 `0.<k>`；單元內重複的段號視為續段（ref 保持唯一）。超過約 5,000 字元的單元在行界切成 `.p01`、`.p02`…（動態規劃求最少段數、均衡長度、優先在小標題前切，絕不以標題結尾）；結果所有段 ≤ 5,000 字元，沒有單一段落超過 3,771 字元，故無需在段落內切。分段後的標籤與 context 附上該段開始處所屬的小標題（如 Etadagga 各長老傳名）。

各作品：

- **四部尼柯耶注**（`pli-att.<SuttaCentral uid>`）：被注之經為一組。CSCD 注釋段號 n 指根本經的第 n 段；以 SuttaCentral msdiv 表將（卷, n）對到經號（先以 CSCD 根本經標題驗證：3,284 個經標題中 3,269 個與 SC 標題吻合，其餘 15 個為 SC 範圍編號或 peyyāla 標題）。有經注標題處依標題切；無標題的品注（如增支部一集各品）依段號所屬經號切。Ganthārambhakathā→`.intro`、Nigamanakathā→`.nigamana`。`locators.on = pli.<uid>`，一個單元注多經時另有 `on_all`。用其他群組已產出的 pli-dn/mn/sn/an 核對：**所有 on/on_all 目標都存在**（0 缺漏）。
- **小誦注**：九篇各一組 `pli-att.kp1…kp9`（段號每篇重起，故依章題）。
- **經集注**：一經一組 `pli-att.snp1.1…snp5.19`；彼岸道品 Vatthugāthā→snp5.1、十六問→snp5.2–5.17、讚偈→snp5.18、隨誦偈→snp5.19。以根本經偈號驗證：每單元第一個編號段都落在正確的經。
- **法句經注**：一則故事一組，`pli-att.dhp.<品>.<故事>`（＝Burlingame 英譯編號；因第 416 偈有兩則故事，不能用偈號當 id），`locators.dhp_verses`、`story`、`on = pli.dhp1-20` 等（SuttaCentral 以品為單位）。305 則故事涵蓋 1–423 偈無缺漏。
- **Kaṅkhāvitaraṇī**：一條戒（或標題合併的數條）一組：比丘戒 `pli-att.kkh.pj01…`、比丘尼戒 `pli-att.kkh.bi.pj05…`；捨墮與單墮的標題每品重新編號，已依波羅提木叉的品首號換成連續號。`locators.on` 依律藏群組的實際 id 核對（**0 缺漏**）：比丘尼與比丘共通的戒（比丘尼波羅夷 1–4、僧殘 7–9、14–17）在 SuttaCentral 的比丘尼分別中沒有自己的章節，故指向相應的比丘戒（ss7/8/9→比丘 ss5/8/9，ss14–17→比丘 ss10–13）；合併單元指向合併組（as01-07、比丘尼 pd02-08、pc91-93）；比丘尼眾學→sk01/sk75；比丘尼共通單墮 97–166 沒有對應組（`on_note` 說明）。`locators.rules` 記錄涵蓋的戒號。
- **清淨道論 1–2**：依 CSCD 小標題一節一組：`pli-vism.01.00`（卷首 Nidānādikathā，傳統上屬第 1 品導言）、`01.01–01.11`、`02.01–02.14`。
- **彌蘭王問經**：一問一組，組號用 SuttaCentral 編號 `pli.mil3.1.9` 等（依 CSCD 標題逐一對應，248 組與 SC 的 248 檔完全一致）。巴利為行對齊；英譯為同段的 `texts`（translation, en）。英譯對齊：兩本都有 Trenckner（PTS）頁碼，每個巴利單元起點與英文段落起點都換算成連續頁座標，再以單調動態規劃選取英文起點，強烈偏好 Rhys Davids 自己的標題與編號段；英譯中整頁略去處以區間處理。長問的巴利分段後，英文在同一座標上切開；若某節英文會超過 8,500 字元，該問的巴利改以較小上限細切（只發生在第 VI 卷頭陀支）。248 問的英文起點已逐一在對齊表中檢視，另抽查多問的巴利／英文起訖語句相符（含 Rhys Davids 的章與 CSCD 品不一致處，如 CSCD Anumānapañha 1–3 品＝其第 IV 卷第 6–8 章；CSCD 拆成兩問而他合為一節處，英文在節內段落切開）。

## 4. 清理步驟與已知文字問題

巴利（全部記於各作品 `notes`）：刪除 `<note>` 異讀（連同其前空白）；`<pb>` 頁碼（P/M/V/T）自文字移除、只作定位；段首段號（paranum＋點）移除（即 ref）；粗體詞目等標記去除保留文字；空白壓縮。其他字元一律未改（包括 CSCD 為長複合詞所加的「- 」斷字，共 23 處，屬原版編排，保留）。

已知問題：

- 增支部各集開頭的 `<p rend="centre" n="0">. Namo tassa …` 原檔段號 0 遺失、只剩一個點：去掉該點並視為無號行。
- 中部注 MN 12 注中有一段原檔段號為「01」（夾在 ¶146 與 ¶147 之間，應是錄入錯誤）：保留為 ref，但不用來對應經號。
- CSCD 經集注中，一經之注最後一段的段號常是下一經的首偈號；經號以標題為準，不受影響。
- 清淨道論的 CSCD 檔沒有 PTS 頁碼，定位改給 VRI 與緬甸版頁碼及 CSCD 段號（與 Ñāṇamoli 的章.節編號不同）。
- Sv（長部注）PTS 頁碼在 I 320 之後直接接 II 349（原版分冊編頁如此，非缺文）。

英文（Rhys Davids）：

- 清理：去掉導覽、注腳標號與注腳、SBE 頁碼（另存 `locators.sbe`）、Trenckner 頁碼（用於對齊）、「[paragraph continues]」並把被分頁切斷的段落接回、橫線分隔；去掉斜體標記（原書以斜體表示帶點子音，如 Nirvâ*n*a）；解 HTML 實體。轉寫用 â/î/û 等原樣保留。
- 修復兩處 sacred-texts 錯誤（記於 pli-mil notes）：sbe3611.htm 把 SBE 36 第 319 頁正文誤放在注腳清單中，已移回第 318 與 320 頁之間；sbe3515.htm 頁碼「[1981」讀作 [198]。
- Rhys Davids 未譯兩則難問（原書以括號說明）：受胎（pli.mil5.1.6，「This dilemma goes into details which can be best consulted in the Pâli」）與如來隱處（pli.mil5.3.3）；巴利完整，段落 notes 註明。
- 轉錄本身的 OCR 小誤保留原樣（如第 VII 卷目錄表格中的「Is.」為 15.、「117.」為 17.）；第 VII 卷目錄表格被攤平成一段。

## 5. 申請新增的 registry 實體

```json
[]
```

所用的 interpreter `buddhaghosa`、`atthakatha-anon`，tradition `buddhism`、system `theravada` 都已存在。

## 6. 需要協調者決定的事項

1. **授權**：VRI CSCD 數位版只允許非商業使用（須標示 VRI）；sacred-texts 轉錄聲明亦為非商業。兩者都標為 `non_commercial`。若日後需要可商用版本，巴利根本經可改用 SuttaCentral（CC0）的 Mahāsaṅgīti 版，但注釋書與清淨道論目前沒有可替代的自由授權數位版。
2. **作者歸屬**：依指派，Paramatthajotikā I–II 與 Kaṅkhāvitaraṇī、四部注、清淨道論記為 `buddhaghosa`，法句經注為 `atthakatha-anon`；Paramatthajotikā 與法句經注的覺音歸屬在現代學界受質疑，已寫入 `authority_zh`。
3. **commentary_on**：Kaṅkhāvitaraṇī 依指派設為 `pli-vin-bu`，但其後半注比丘尼戒，`locators.on` 指向 `pli.vin.bi.*`；清淨道論不是單一作品的注釋，`commentary_on: null`。
4. **共通比丘尼戒的連結**：目前指向比丘戒組；比丘尼單墮 97–166 無目標。若律藏群組日後為共通戒建組，需改連結。
5. **SuttaCentral 與 CSCD 編號差異**（已記錄，不影響正確性）：增支部一集 SC an1.71-81 含 CSCD 第 9 品首經（故該品注的第一段歸入 an1.71-81 組）；SC an3.47 合併 CSCD 的 Saṅkhata 與 Asaṅkhatalakkhaṇa 兩經；SC 以範圍編號（如 an2.1-10）處理的品，多個 CSCD 經注同屬一組（.p01…）。相應部 180 個、增支部 100 個單元一次注多經，以 `on_all` 列出。
6. **集合名稱**：彌蘭王問經 `collection: "pali-paracanonical"`（緬甸版列入小部，其他傳統視為藏外）；如需統一請改。
7. **兩個英譯缺口**（Rhys Davids 未譯的兩則難問）若要補，只能由整理者依巴利轉述或另找公有領域譯本。

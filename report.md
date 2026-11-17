# World Moral Code：探索性研究報告

> 狀態：撰寫中（骨架）

## 0. 摘要

## 1. 研究問題、範圍與名詞

### 1.1 研究問題

這份報告要回答一個前置問題：**這個構想值不值得投入**。它不是要建一個資料庫。具體來說有五個子問題：

1. 不同規範體系要求人們做什麼、禁止什麼？規範的適用條件、例外、權威來源怎麼表示？
2. 能不能建立一個共同的形式化表示，讓不同來源的規範可以互相比較？本報告把這個表示稱為 **Conditional Norm（CN）**。
3. 不同體系在 coverage、density、complexity、conflicts 上有什麼差異？更根本的問題是：**這些量本身能不能跨體系比較？**
4. 怎麼區分三種衝突：真正的規範衝突、適用條件不同造成的表面衝突、有限資源造成的實踐衝突？
5. 已經有哪些相關研究、資料集、知識表示方法、計算框架？這個構想有多新、多可行？

### 1.2 範圍

**納入**三類規範來源：

- **宗教**：經典本文、權威註釋、成文的宗教規範。例如猶太律法、伊斯蘭法學、佛教戒律、錫克教行為規範。
- **世俗倫理**：倫理學理論裡的規則（例如 Gert 的道德規則、Kant）、專業倫理守則（醫學）、人權文件。
- **科學與公共衛生**：WHO 等機構的健康指引，以及各國的飲食與飲酒指引。

**不納入**，但會在報告中討論：

- 國家法律：當作方法上的類比。
- 禮儀與習俗。
- 原住民規範體系：涉及資料主權與文化敏感性，見第 8 節。

### 1.3 名詞

- **規範（norm）與規範表述（norm-formulation）**
  - 規範是意義內容：要求、允許或禁止某種行為。
  - 規範表述是承載這個意義的文字。
  - 兩者不是一對一。一段文字可能表達好幾條規範，好幾段文字也可能表達同一條規範。這是第 7.2 節「個體化」問題的起點。
- **Conditional Norm（CN）**
  - 本研究的**工作假說**：任何指引行為的陳述，都能寫成「誰（承擔者），在什麼條件下，除了哪些例外，必須／應該／可以／不應該／不可以做什麼，依據什麼權威，違反會有什麼後果」。
  - 它是待檢驗的假說，不是預設正確的 schema。第 5 節把它拆成六個可以檢驗的子假說，第 7.1 節報告檢驗結果。
- **衝突（conflict）**
  - 本報告把衝突定義成相對於某個**主體處境（agent profile）**的關係。主體處境指一個人同時接受哪些規範體系、扮演什麼角色、處在什麼狀況。
  - 例如，伊斯蘭的齋戒規範和糖尿病醫療指引，只有對「同時接受兩者的穆斯林糖尿病患者」才可能構成衝突。脫離主體處境的「體系 A 和體系 B 互相衝突」，通常沒有明確意義。

**三層標示。** 報告全篇用三種標記，把不同性質的內容分開：

| 標記 | 意思 | 範例 |
|---|---|---|
| 【原文】（L0） | 規範原文，附出處、版本或譯本、URL、取用日期 | 古蘭經 2:185 的經文與譯文 |
| 【詮釋】（L1） | 該傳統的權威註釋，或學者的解讀，附出處 | 經注家對「生病」範圍的說明 |
| 【本報告推論】（L2） | 本研究自己的分析、分類、形式化與判斷 | 把豁免條款寫成 `r2 ≻ r1` |

**證據等級。** 每項文獻主張都標明證據強度：

| 等級 | 意思 |
|---|---|
| V1 | 讀過全文或相關章節 |
| V2 | 讀過官方摘要頁、出版社頁或資料庫紀錄 |
| V3 | 只在搜尋結果的摘要裡看過。報告不把 V3 當成已讀；若引用，會明確標示 |

### 1.4 閱讀指引

- **只想知道結論**：讀第 0 節和第 9 節。
- **想評估方法**：讀第 5 節（pilot 設計）和第 7 節（分析），尤其是 7.2「個體化與可比性」。
- **想查來源**：第 4 節是資料來源盤點，附錄 C 是參考文獻。

## 2. 文獻地圖

## 3. 最接近的既有研究與新穎性評估

## 4. 資料來源盤點

## 5. Pilot 設計

### 5.1 目的

這個 pilot 不是要建一個能拿來做統計的資料集，而是要**檢驗 CN 假說**：

- 哪些規範能放進 CN？
- 哪些放不進去？
- 放不進去的原因是什麼？

所以抽樣、編碼、評估三件事，都是為了找出失敗模式而設計的。

### 5.2 把 CN 拆成六個可以檢驗的子假說

| 代號 | 子假說 | 不成立時會看到什麼 |
|---|---|---|
| H1 deontic 可歸類 | 每條陳述都能放到共同的 deontic 刻度上（O 必須、R 建議、P 可以、D 不建議、F 禁止），而不嚴重扭曲原意 | 陳述其實是自願受持的「學處」、風險的連續量、理想性的勸勉，或品德描述 |
| H2 以行為為對象 | 規範管的是行為（作為或不作為），而且這個行為不必靠內心狀態就能描述 | 規範的對象是心理狀態（貪戀）或態度（敬）；或者意圖本身就是構成要件 |
| H3 條件可明示 | 適用條件與例外可以寫成有限、明確的條件 | 例外要靠開放式判斷（例如「公正理性的人會不會公開允許」）或詮釋程序來決定 |
| H4 可個體化 | 有原則性的方法把文本切成一條一條規範，而且不同的合理切法結果相近 | 同一段文本，在不同傳統或不同切分規則下，數出來的條數差很多 |
| H5 跨體系可對應 | 行為與條件可以對應到共同詞彙，讓比較有意義 | 「殺」的對象範圍、「工作」、「致醉物」在各體系的意思不同 |
| H6 權威與後果可分型 | 權威來源和違反後果可以用一套共同類型描述 | 超自然的記帳式懲罰、業報、機率性的健康風險、社群懲戒，難以放進同一欄 |

這六個子假說彼此相關。例如 H5 失敗，常常是 H4 失敗的後果。第 7.1 節逐卡報告檢驗結果。

### 5.3 抽樣

**主要目標：15 張完整紀錄卡。**

- **抽樣方式**：最大差異的立意抽樣（purposive, maximum-variation sampling）。
- **涵蓋面**：刻意分散到 11 個傳統或體系，並涵蓋不同的規範形態：
  - 有條件與豁免的
  - 構成性的
  - 有優先規則的
  - 以心理狀態為對象的
  - 理想性的
  - 量化的
  - 只給風險資訊的
- **預期**：預期會成功和預期會失敗的案例都有。

> **重要限制：** 15 張卡的「成功率」**不能**拿來估計任何傳統整體的可形式化程度。這個數字只描述這個刻意納入難例的樣本。

**次要目標：總表。** 卡片完成後再補，用來支援第 7 節的主題比較與衝突案例。不為湊數犧牲品質。

| # | 傳統 | 條目 | 主要測試的子假說與特徵 |
|---|---|---|---|
| 1 | 伊斯蘭 | 古蘭經 2:183–185 齋戒 | H3：條件、豁免、補救（補齋、fidya） |
| 2 | 伊斯蘭 | 古蘭經 5:6 小淨與土淨 | H2/H3：構成性規則；水不夠時可以替代 |
| 3 | 猶太教 | 安息日：出埃及記 20:8–11、申命記 5:12–15，加 Yoma 85a–b | H3/H4：救命優先；同一條規範有兩種理由 |
| 4 | 猶太教／基督宗教 | 「不可貪戀」：出 20:17、申 5:21 | H2/H4：對象是心理狀態；十誡的分條問題 |
| 5 | 基督宗教 | 馬太福音 5:38–42 | H1：理想性要求；同一經文的多種詮釋 |
| 6 | 上座部佛教 | 五戒第一戒，加註釋書的殺生五支 | H1/H2：「受持學處」的 deontic 地位；意圖條件 |
| 7 | 上座部律 | Pācittiya 37 非時食 | H3：只約束出家眾；開緣條款 |
| 8 | 瑜伽派 | Yoga Sūtra 2.30–2.31，加 Vyāsa 註 | H3：原典自己討論「適用條件」 |
| 9 | 耆那教 | Tattvārtha Sūtra 7.1–7.2，加 hiṃsā 的定義 | H2/H3：嚴格程度隨角色不同；用意圖來定義 |
| 10 | 錫克教 | Rehat Maryada 四大禁戒中的菸草禁令 | H6：現代成文的宗教規範；罰則 |
| 11 | 儒家 | 《論語》2.7 | H2：態度（敬）是規範的一部分 |
| 12 | 道教善書 | 《太上感應篇》，加一則功過格條目 | H5/H6：量化的超自然賞罰；保護範圍延伸到草木 |
| 13 | 世俗哲學 | Gert 的「Do not deceive」與辯護程序 | H3：用後設規則處理例外 |
| 14 | 公共衛生 | WHO 2020 成人身體活動建議 | H1：量化門檻、證據分級、效果是梯度 |
| 15 | 公共衛生 | Canada 2023 酒精與健康指引 | H1：只有風險連續量，沒有命令句 |

### 5.4 紀錄卡格式

每張卡分四塊：

1. **L0【原文】**：出處、原文語言片段、具名譯本、URL、取用日期、授權。
2. **L1【詮釋】**：至少一個傳統註釋或學術詮釋，並標證據等級。
3. **L2【本報告推論】形式化嘗試**：
   - 一張欄位表，每個欄位都標明「值來自哪一層」：
     - L0：原文直接給出
     - L1：詮釋補上
     - L2：本報告推定
   - 半形式記法（見 5.5）。
4. **評估**：結果（成功／部分／失敗）、H1–H6 的檢驗結果、資訊損失標籤、失敗原因。

欄位設計參考 Institutional Grammar（ADICO）、LegalRuleML、Hohfeld 的法律關係、GRADE、伊斯蘭法學的五種判定（來源見第 2 節）：

| 欄位 | 說明 |
|---|---|
| 承擔者 | 誰受約束，例如全體信徒、出家眾、18–64 歲成人 |
| 對象／受益者 | 這個義務是對誰負的，例如神、父母、一切眾生、自己 |
| deontic | O／R／P／D／F，同時保留原傳統的標籤 |
| 強度 | 原傳統自己的嚴重度或強度分級，例如律的罪別、GRADE 的強建議與條件式建議 |
| 行為 | 動詞＋受詞，並註明型態：作為、不作為、維持某狀態、週期性 |
| 量化門檻 | 例如每週 150 分鐘、財產的 2.5% |
| 適用條件 | 時間、地點、狀態、角色 |
| 例外 | 讓規範不適用的情況；註明例外出自原文還是詮釋 |
| 優先關係 | 和其他規範衝突時，誰優先 |
| 補救 | 違反或豁免之後的替代或補償義務，例如補齋、贖罪、懺悔 |
| 後果 | 法律、社會、超自然或業報、健康風險 |
| 理由 | 原文自己給的理由 |
| 權威 | 啟示、先知或聖人言行、師承共識、理性、實證證據 |

「值來自哪一層」是這個設計的重點之一。它直接顯示形式化有多依賴詮釋。

### 5.5 形式化記法

這裡用的是半形式記法，不是程式。

| 寫法 | 意思 |
|---|---|
| `rN: 條件 ⇒ 模態(行為)` | 一條規則；模態是 O／R／P／D／F 其中之一 |
| `rA ≻ rB` | 兩條規則衝突時，rA 勝出 |
| `rN: 違反(rM) ⇒ O(補救)` | 違反 rM 之後才產生的次級義務（contrary-to-duty，例如贖罪、懺悔、重新受洗） |
| `rN: 豁免(rM) ⇒ O(替代)` | rM 因例外而**不適用**時，才產生的替代義務（例如因病不齋戒之後補齋） |

例外寫成另一條規則，再加上優先關係。這是 defeasible 規則系統常見的寫法（見 2.1）。

最後兩種寫法必須分開。Prakken & Sergot 指出：被**違反**的義務仍然有效，所以會引出補救義務；被**例外排除**的義務則根本不適用（notes/01，V1）。一般人常把補齋和贖罪都稱為「補償」，但它們的邏輯地位不同。

### 5.6 評估標準

| 結果 | 標準 |
|---|---|
| 成功 | 所有對比較有意義的內容都放得進欄位；需要的詮釋層補充都能明確引用出處 |
| 部分 | 主要結構放得進去，但有重要內容只能寫在自由文字的備註裡，或某些欄位只能靠本報告推定 |
| 失敗 | 硬放進 CN 會扭曲原意。例如把態度當成行為、把風險資訊當成命令、把開放式判斷當成固定條件 |

資訊損失標籤：模糊、品德／性情、意圖／心理狀態、敘事／儀式脈絡、詮釋多元、依賴翻譯、超義務／理想性、關係／互惠、範圍不明、量不明、構成性規則、風險連續量。

### 5.7 這個設計的限制

- **樣本**：15 張卡是立意抽樣，不能推論到母體。
- **編碼者**：編碼與評估都由本報告單獨完成，沒有編碼者間信度。正式研究一定要做（見第 11 節）。
- **翻譯**：原文多半要透過英文或中文譯本理解，而翻譯本身就帶有詮釋。相關卡片會標出這一點。
- **判斷**：「成功／部分／失敗」是本報告的判斷（L2）。標準雖然寫明了，仍有主觀成分。

## 6. Pilot dataset

## 7. 初步分析

## 8. 方法論困難與風險

## 9. 可行性與研究價值判斷

## 10. 尚未解決的問題

## 11. 最值得進一步研究的方向

## 附錄 A：完整紀錄卡

**卡片的讀法**

- **格式**：每張卡都照第 5.4 節的格式寫。
- **欄位表的「層」欄**：記錄這個值是原文直接給的（L0）、靠詮釋補上的（L1），還是本報告推定的（L2）。
- **原文來源**：所有原文都在 2026-11-17 從標註的 URL 擷取。來源包括官方 API 的原始輸出，或去除標籤後的原始 HTML。逐條擷取紀錄見 `notes/05a`、`notes/05b`、`notes/06`。
- **形式化記法**：見 5.5。

---

### 卡 1｜伊斯蘭｜古蘭經 2:183–185：齋戒

**L0【原文】**

- **出處**：古蘭經 2:183–185。
  - 阿拉伯文：Tanzil Uthmani 1.1（CC BY 3.0，不得修改；https://tanzil.net）。
  - 英譯：M. M. Pickthall（alquran.cloud `en.pickthall`）。
- **2:183** كُتِبَ عَلَيْكُمُ ٱلصِّيَامُ … لَعَلَّكُمْ تَتَّقُونَ
  - "Fasting is prescribed for you … that ye may ward off (evil)"
- **2:184** فَمَن كَانَ مِنكُم مَّرِيضًا أَوْ عَلَىٰ سَفَرٍ فَعِدَّةٌ مِّنْ أَيَّامٍ أُخَرَ وَعَلَى ٱلَّذِينَ يُطِيقُونَهُۥ فِدْيَةٌ طَعَامُ مِسْكِينٍ
  - "(for) him who is sick among you, or on a journey, (the same) number of other days; and for those who can afford it there is a ransom: the feeding of a man in need"
- **2:185** فَمَن شَهِدَ مِنكُمُ ٱلشَّهْرَ فَلْيَصُمْهُ … يُرِيدُ ٱللَّهُ بِكُمُ ٱلْيُسْرَ وَلَا يُرِيدُ بِكُمُ ٱلْعُسْرَ
  - "whosoever of you is present, let him fast the month … Allah desireth for you ease; He desireth not hardship for you"

**L1【詮釋】**

- **伊本・凱西爾，阿拉伯原文**（Quran.com tafsir id 14，V1）
  - 病人與旅人：因為齋戒對他們造成困難，所以在生病、旅行期間不齋戒，之後補足同樣天數。
  - 老年衰弱、無法齋戒的人：可以不齋戒，也不必補齋。
    - 是否要付 fidya，「有兩說」。
    - 「須付」被標為較正確、多數學者所持的立場（وهو الصحيح، وعليه أكثر العلماء）。
    - 「不必付」一說的理由，引用了「神不責成任何人能力以外的事」（لا يكلف الله نفسا إلا وسعها）。
  - 孕婦與哺乳者：「學者之間分歧很多」，共列四說：
    1. 不齋戒，付 fidya，也補齋。
    2. 只付 fidya。
    3. 只補齋。
    4. 都不必。
- **同一部注釋的英文節譯本**（Quran.com tafsir id 169，V1）：只保留一種結論。老人 "is required to pay a Fidyah"；孕婦與哺乳者付 fidya、不必補齋。**節譯本把四說壓成了一說。**
- **fidya 條款的效力本身也有爭議**（兩條都是 V1）：
  - Sahih al-Bukhari 4505，伊本・阿拔斯："This Verse is not abrogated, but it is meant for old men and old women who have no strength to fast"
  - Sahih al-Bukhari 4507，Salama：這一節原本允許以贖金代替齋戒，"till the Verse succeeding it was revealed and abrogated it"
- **譯文已經嵌入詮釋**（V1）：يُطِيقُونَهُ 一詞——
  - Pickthall 譯 "those who can afford it"
  - Saheeh International 譯 "those who are able [to fast, but with hardship]"
  - Abdel Haleem 譯 "can fast only with extreme difficulty"

**L2【本報告推論】形式化嘗試**

```
r1: 穆斯林 ∧ 成年且心智健全 ∧ 身處齋月 ⇒ O(白天禁食)
r2: r1 的條件 ∧ (生病 ∨ 旅行中) ⇒ P(不禁食)
r3: 豁免(r1, 依 r2) ⇒ O(日後補足相同天數)                  〔替代義務，不是違反後的補救〕
r4: r1 的條件 ∧ 年老衰弱無法齋戒 ⇒ P(不禁食) ∧ ¬O(補齋)
r5: 豁免(r1, 依 r4) ∧ 有財力 ⇒ O(每日供養一位窮人)         〔多數說；另一說無此義務〕
（故意破齋的贖罪屬於「違反(r1) ⇒ O(補救)」，本次沒有擷取相關法學文獻）
r6: 孕婦或哺乳者 ∧ 擔心自身或孩子 ⇒ P(不禁食)；
    其後的義務 ∈ { fidya＋補齋, 只 fidya, 只補齋, 皆無 }     〔四說並存〕
r2 ≻ r1；r4 ≻ r1
```

| 欄位 | 值 | 層 |
|---|---|---|
| 承擔者 | 「信者」（2:183）；具體說是成年、心智健全的穆斯林 | L0＋L1 |
| 對象／受益者 | 神（敬拜義務）；fidya 的受益者是窮人 | L0 |
| deontic | O | L0（كُتِبَ عَلَيْكُمُ，「已為你們規定」） |
| 行為 | 不作為：齋戒。「齋戒」具體禁止什麼、時段怎麼算，本段沒有定義 | L0＋L1 |
| 量化門檻 | 整個齋月；補齋天數與缺齋天數相同；fidya 為每日一位窮人的食物 | L0 |
| 適用條件 | 身處齋月（شَهِدَ） | L0 |
| 例外 | 生病、旅行（L0）；年老、孕哺（L1）；「生病」到什麼程度才算（L1） | L0＋L1 |
| 優先關係 | 豁免規則優先於一般義務 | L2（由 L0 的句法結構推得） |
| 補救 | 補齋（L0）；fidya（條款在 L0，但效力與適用對象要靠 L1） | L0＋L1 |
| 後果 | 本段沒有說明違反的後果 | — |
| 理由 | 「使你們敬畏」；「神要你們容易，不要你們困難」 | L0 |
| 權威 | 啟示；聖伴的傳述；法學家的共識與分歧 | L0＋L1 |

**評估：成功（但有兩項保留）**

- **H1 成立。** 義務是 O，豁免是 P。
- **H2 成立。** 規範的對象是可以觀察的不作為。
- **H3 大致成立。** 例外在原文就已明列；但「生病」的門檻，以及年老、孕哺怎麼處理，都要靠 L1，而 L1 本身多說並存。r6 只能寫成「義務的集合」。
- **H4 依層級而變。** 只看原文可以抽出 3 條規則；納入詮釋層之後至少 6 條。
- **H5 部分成立。** 「齋戒」可以對應到跨傳統的「時段性飲食限制」類目（對照卡 7、天主教法典 1251–1252 條），但齋戒的具體內容由 L1 定義。
- **H6 成立。** 權威來源可以分型；違反的後果不在本段原文裡。

**資訊損失標籤**：詮釋多元、依賴翻譯。

**關鍵觀察**

- 原文本身就是「條件＋例外＋補救」的結構，CN 很適合它。
- 但只要往詮釋層走一步，就會遇到**同一欄位有好幾個合法值**的情況。這不是資料錯誤，而是傳統本身的特徵（ikhtilāf，學派分歧）。
- 如果 CN 規定每個欄位只能有一個值，它就會把多說壓成一說，正好重演英文節譯本做的事。

---

### 卡 2｜伊斯蘭｜古蘭經 5:6：小淨與土淨

**L0【原文】**

- **出處**：古蘭經 5:6。阿拉伯文為 Tanzil 版，英譯為 Pickthall。
- 關鍵句：

  وَإِن كُنتُم مَّرْضَىٰٓ أَوْ عَلَىٰ سَفَرٍ أَوْ جَآءَ أَحَدٌ مِّنكُم مِّنَ ٱلْغَآئِطِ أَوْ لَٰمَسْتُمُ ٱلنِّسَآءَ فَلَمْ تَجِدُوا۟ مَآءً فَتَيَمَّمُوا۟ صَعِيدًا طَيِّبًا

- 英譯："When ye rise up for prayer, wash you [sic] faces, and your hands up to the elbows, and lightly rub your heads and (wash) your feet up to the ankles. And if ye are unclean, purify yourselves. And if ye are sick or on a journey, or one of you cometh from the closet, or ye have had contact with women, and ye find not water, then go to clean, high ground and rub your faces and your hands with some of it. Allah would not place a burden on you, but He would purify you …"

**L1【詮釋】**

- **伊本・凱西爾英文節譯本**（V1）："He allowed you to use Tayammum when you are ill and when you do not find water … Allah made it the same as ablution with water for the one who it is legitimate for, except for certain things"
- **Sahih al-Bukhari 338**（V1）：示範土淨的做法——以手拍地，吹去塵土，擦臉和手。
- **Sunan Abi Dawud 334**（V1；網站標示 al-Albānī 評為 ṣaḥīḥ）：ʿAmr ibn al-ʿĀṣ 在寒夜擔心洗浴會喪命，改用土淨；先知笑了，什麼也沒說。
- **Sunan Abi Dawud 336**（V1）：頭部受傷的人洗浴後死亡；這條傳述中有一句「他只要做土淨就足夠了」。
  - **注意**：網站列出的分級是 al-Albānī 評為 ḥasan，**但恰恰把「做土淨就足夠」這一句排除在外**。
- **譯文差異**（V1）：صَعِيدًا طَيِّبًا 一詞——
  - Pickthall 譯 "clean, high ground"
  - Saheeh 譯 "clean earth"
  - 伊本・凱西爾節譯本寫 "sand"

**L2【本報告推論】形式化嘗試**

```
r1: 將禮拜 ∧ 小不潔 ⇒ O(洗臉、洗手至肘、抹頭、洗腳至踝)
r2: 將禮拜 ∧ 大不潔 ⇒ O(全身潔淨)
r3: (r1 或 r2 的條件) ∧ C ⇒ O(以潔淨的地面擦臉和手)            〔C 的範圍見下〕
r4: 依 r3 完成 ⇒ 視為已潔淨（counts-as），禮拜因而有效
r3 ≻ r1, r2
```

條件 C 有兩種可能的括號方式，原文的句法無法決定：

- **讀法 (a)**：`(生病 ∨ 旅行 ∨ 如廁 ∨ 接觸女性) ∧ 找不到水`
- **讀法 (b)**：`生病 ∨ ((旅行 ∨ 如廁 ∨ 接觸女性) ∧ 找不到水)`

伊本・凱西爾採讀法 (b)，即「生病本身就足夠」（L1）。

| 欄位 | 值 | 層 |
|---|---|---|
| 承擔者 | 將要禮拜的信者 | L0 |
| deontic | O，但真正的功能是**構成性**的：讓禮拜有效 | L0＋L1 |
| 行為 | 洗或抹特定部位；替代方案是以土擦拭 | L0；做法細節為 L1 |
| 適用條件 | 將禮拜、處於不潔狀態 | L0；不潔的分類為 L1 |
| 例外／替代 | 找不到水或生病時改用土 | L0；條件的範圍要靠 L1 定 |
| 後果 | 禮拜無效（nullity），不是懲罰 | L1 |
| 理由 | 「神不要使你們為難，而要使你們潔淨」 | L0 |
| 權威 | 啟示，加上聖訓。聖訓的權威分級逐句不同 | L0＋L1 |

**評估：部分成功**

- **H1 成立。**
- **H2 部分不成立。** 這條規範主要在規定什麼「算作」潔淨（構成性規則），不只是命令一個行為。違反它的後果是禮拜無效，不是受罰。CN 的 O／F／P 刻度無法區分「有義務」和「是有效性的前提」。
- **H3 部分不成立。** 形式化**逼迫**我們在兩種括號方式中選一種，而原文的句法無法決定。選擇本身就是詮釋行為；做出選擇的伊本・凱西爾，引用的聖訓證據又帶有分級保留。
- **H5 是假相似。** 表面上很像 WHO 的手部衛生，但功能完全不同：一個是儀式潔淨，一個是去除病原體。用土擦拭在衛生邏輯下沒有意義。**只按「行為」對應，會產生錯誤的比較**，所以 CN 需要一個「功能／目的」欄位。
- **H6 部分不成立。** 後果的類型是「無效」，不在懲罰類型的清單裡。

**資訊損失標籤**：構成性規則、範圍不明、依賴翻譯、詮釋多元。

**關鍵觀察**

- **資源限制被寫進規範內部**：水不夠時，規範本身就提供替代方案。
- 這是「有限資源造成實踐衝突」被**體系內部化解**的例子。第 7.4 節會拿它和 Ketubot 50a（施捨上限）比較。

---

### 卡 3｜猶太教｜安息日：出 20:8–11、申 5:12–15，加 Yoma 85b

**L0【原文】**

- **出處**：
  - 希伯來文：Sefaria「Tanach with Nikkud」（公有領域）。
  - 英譯：JPS 1917（公有領域）。
  - 分節依希伯來文本。
- **出 20:8–11 的關鍵字句**
  - זָכוֹר אֶת־יוֹם הַשַּׁבָּת לְקַדְּשׁוֹ — "Remember the sabbath day, to keep it holy."
  - "in it thou shalt not do any manner of work, thou, nor thy son, nor thy daughter, nor thy man-servant, nor thy maid-servant, nor thy cattle, nor thy stranger that is within thy gates; for in six days the LORD made heaven and earth …"
- **申 5:12–15 的關鍵字句**
  - שָׁמוֹר אֶת־יוֹם הַשַׁבָּת — "Observe the sabbath day …"
  - "… that thy man-servant and thy maid-servant may rest as well as thou. And thou shalt remember that thou was [sic] a servant in the land of Egypt … therefore the LORD thy God commanded thee to keep the sabbath day."

**L1【詮釋】**

- **巴比倫塔木德 Yoma 85b**（William Davidson 版；CC-BY-NC；V1）
  - Shmuel 引利未記 18:5：「וְחַי בָּהֶם — וְלֹא שֶׁיָּמוּת בָּהֶם」（"and live by them, and not that he should die by them"）。
  - 同段接著確認：這條原則對**不確定的**危險也適用。
- **Mishnah Yoma 8:6**（V1）："וְכָל סְפֵק נְפָשׁוֹת דּוֹחֶה אֶת הַשַּׁבָּת"（凡是生命危險不確定的情況，都優先於安息日）。
- **Mishnah Shabbat 7:2**（V1）：「工作」被定義成 39 類「主要工作」，包括播種、耕地、寫兩個字母、點火、把物品從一個領域搬到另一個領域等。
- **英譯的層次問題**：Koren 英譯用粗體標示直譯，非粗體是編者的解說。例如 "In all circumstances, one must take care not to die as a result of fulfilling the mitzvot" 是非粗體，所以**屬於編者的解說，不是塔木德原文**。

**L2【本報告推論】形式化嘗試**

```
r1: 安息日 ⇒ F(工作)
    承擔者：家主本人、兒女、僕婢；並負責使牲畜、寄居者不工作
    工作 := Mishnah Shabbat 7:2 的 39 類主要工作及其衍生
r2: 安息日 ⇒ O(記念 / 守為聖日)
r3: 安息日 ∧ (生命危險 ∨ 生命危險不確定) ⇒ O(救命，即使該行為屬於 r1 所禁)
r3 ≻ r1
```

| 欄位 | 值 | 層 |
|---|---|---|
| 承擔者 | 家主。原文的清單裡包括牲畜，但牲畜不是道德行動者，所以實際上是**家主對其所轄者負有的義務** | L0；解讀為 L2 |
| 受益者 | 申命記版明說：「使你的僕婢可以和你一樣安息」 | L0（只見於申命記） |
| deontic | F（工作）＋ O（守為聖日） | L0 |
| 行為 | 「工作」（מְלָאכָה）。原文沒有定義，靠 39 類清單把它變得可操作 | L0＋L1 |
| 適用條件 | 第七日 | L0 |
| 例外 | 救命，包括危險不確定的情況 | **全部來自 L1** |
| 優先關係 | 救命 ≻ 安息日 | L1 |
| 理由 | **兩個不同的理由**：出埃及記是「創造」，申命記是「你曾作奴僕」 | L0 |
| 權威 | 啟示，加上拉比的推導 | L0＋L1 |

**評估：成功**

這張卡的結構最貼近 defeasible 規則系統。

- **H1、H2 成立。**
- **H3 成立，但例外完全來自 L1。** 例外的條件包含「不確定的危險」，這其實是一個機率性條件。
- **H4 有問題。** 這段文字包含多條規範：記念、守、不工作，以及一份承擔者清單。「六日要勞碌做工」是命令還是許可，也取決於詮釋。
- **H5 不成立。** מְלָאכָה ≠ 一般語意的「勞動」。用「休息」把它和勞動法、睡眠建議對應，會失真。
- **H6 部分成立。** 本段沒有罰則。

**資訊損失標籤**：構成性（「聖日」）、敘事脈絡（兩種理由）、範圍不明（「工作」）。

**關鍵觀察**

- 從原文到可操作的規範，**幾乎所有操作內容都在 L1**。
- 原文只有一條禁令；Mishnah 擴展成 39 類；後世的法典又再擴展。這條規範的「複雜度」取決於選哪一層，不是規範本身的屬性（見 7.2）。
- 理由欄必須能放多個值。同一條規範在兩卷經書中給了兩個不同的理由。

---

### 卡 4｜猶太教／基督宗教｜「不可貪戀」：出 20:17、申 5:21

**L0【原文】**

- **分節問題**：英文聖經的出 20:17、申 5:21，在希伯來分節（Sefaria、邁蒙尼德）是 **出 20:14、申 5:18**。同一節經文，有兩個「地址」。
- **出埃及記**
  - לֹא תַחְמֹד בֵּית רֵעֶךָ לֹא־תַחְמֹד אֵשֶׁת רֵעֶךָ …
  - JPS 1917："Thou shalt not covet thy neighbour’s house; thou shalt not covet thy neighbour’s wife, nor his man-servant, nor his maid-servant, nor his ox, nor his ass, nor any thing that is thy neighbour’s."
- **申命記**
  - וְלֹא תַחְמֹד אֵשֶׁת רֵעֶךָ וְלֹא תִתְאַוֶּה בֵּית רֵעֶךָ שָׂדֵהוּ …
  - JPS 1917："Neither shalt thou covet thy neighbour’s wife; neither shalt thou desire thy neighbour’s house, his field, …"
- **兩版的差異**（V1，直接比對希伯來文）
  - 順序：出埃及記先房屋後妻子；申命記先妻子後房屋。
  - 動詞：申命記的第二個動詞改成 תִתְאַוֶּה（渴望）。
  - 對象：申命記多了「田地」。

**L1【詮釋】**

**邁蒙尼德《Mishneh Torah》Hilchot Gezelah va-Avedah 1:9–12**（Touger 英譯，CC-BY-NC；V1）

- **1:9（不可貪戀）**："One does not violate this commandment until one actually takes the article he covets"
  - 同一條又說，違反這條 "is not punished by lashes, because it does not involve a deed"。邁蒙尼德的文本內部本身就有張力。
- **1:10（不可渴望）**：當人心裡盤算「怎樣才能取得它」並且動了心，就已經違反——"Desire refers to feelings in the heart alone"（原文 ואין תאוה אלא בלב בלבד）。
- **1:11–12**：渴望導致貪戀，貪戀導致搶奪，搶奪可能導致殺人。
  - 只是渴望，違反一條禁令。
  - 施壓取得，違反兩條。
  - 搶奪，違反三條。

**十誡編號傳統**（V1，均有原文出處；詳見 `notes/05a`）

| 傳統 | 怎麼處理「貪戀」 |
|---|---|
| 猶太（Mekhilta） | 「我是耶和華你的神」算第一言，「不可貪戀」整句算第十言 |
| Josephus | 第十誡："not admit of the desire of any thing that is another's" |
| 天主教 | 依奧古斯丁的分法（CCC 2066），和路德宗相同 |
| 路德《小教理問答》 | 「貪戀房屋」是第九誡；「貪戀妻子、僕婢、牲畜……」是第十誡 |
| 東正教與改革宗 | 依希臘教父的分法（據 CCC 2066 的描述，未取得東正教一手文獻） |

**L2【本報告推論】形式化嘗試**

```
（原文層）
r0: ⇒ F(貪戀 鄰舍之 {房屋, 妻子, 僕, 婢, 牛, 驢, 一切所有})
    「貪戀」是行為還是心理狀態，原文沒有決定

（依邁蒙尼德）
r1: ⇒ F(以施壓或反覆請求的方式，取得物主不願出售的他人之物)    〔行為規範〕
r2: ⇒ F(在心中盤算如何取得他人之物，並為之動心)              〔純心理狀態規範〕
```

**評估：部分（r1）／失敗（r0、r2）**

- **H2 在原文層不成立。** 對象是心理狀態，或者至少不確定。
  - 邁蒙尼德把它拆成兩條：r1 是行為規範，H2 成立；r2 明說「只在心中」，H2 不成立。
  - CN 的欄位存得下 r2，但 r2 **既無法觀察是否遵守，也無法和其他體系的行為規範對應**。
- **H4 明確不成立。** 同一節經文：
  - 在猶太、東正教、改革宗傳統中算 1 條誡命。
  - 在天主教、路德宗傳統中算 2 條（第九、第十誡）。
  - 依邁蒙尼德，出埃及記與申命記的兩個動詞分屬 2 條不同的禁令。
  - 如果按對象切分，可以有 7 條。
  - 連經節編號也有兩套（20:14 / 20:17）。

**資訊損失標籤**：意圖／心理狀態、詮釋多元、個體化歧義。

**關鍵觀察**

- 個體化問題不是抽象的哲學問題。
- 同一節經文可以是 1、2 或 7 條規範；而依據不同的權威，規範對象還會在「取得行為」和「心理狀態」之間切換。
- 任何「每千字幾條規範」式的 density，都會被這種選擇左右（見 7.2）。

---

### 卡 5｜基督宗教｜馬太福音 5:38–42：「不要與惡人作對」

**L0【原文】**

- **出處**：希臘文 SBLGNT（CC BY 4.0；經 MorphGNT 原始檔擷取）；英譯 World English Bible（公有領域）。
- 5:39 ἐγὼ δὲ λέγω ὑμῖν μὴ ἀντιστῆναι τῷ πονηρῷ· ἀλλ’ ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην·
- WEB："But I tell you, don't resist him who is evil; but whoever strikes you on your right cheek, turn to him the other also. If anyone sues you to take away your coat, let him have your cloak also. Whoever compels you to go a mile, go with him two. Give to him who asks you, and don't turn away him who desires to borrow from you."
- **譯法差異**：τῷ πονηρῷ 在 WEB 譯作 "him who is evil"（人），在 KJV 譯作 "evil"（抽象的惡）。譯者選哪一個，就已經決定了「不抵抗」的對象是什麼。

**L1【詮釋】**：五種彼此分歧的讀法，全部 V1，引文見 `notes/05a`。

| 讀法 | 代表 | 核心主張 |
|---|---|---|
| A 字面規則 | 托爾斯泰《My Religion》；門諾會信綱第 22 條 | "Jesus meant neither more nor less than what he said"；"practicing nonresistance even in the face of violence and warfare" |
| B 內在心態 | 奧古斯丁 Letter 138 §13、Contra Faustum XXII.76；阿奎那 II-II q.40 a.1 ad 2；CCC 2262、2265 | "not a bodily action, but an inward disposition"；"borne in readiness of mind"；正當防衛 "can be not only a right but a grave duty" |
| C 兩國度 | 路德《論世俗權柄》（1523） | 上帝國度和世俗國度的子民 "have two kinds of law" |
| D 給完全者的勸諭 | **路德轉述並批評的讀法** | "not as precepts binding on all Christians alike but as mere counsels for the perfect" |
| E 刀劍在基督的完全之外 | Schleitheim 信條第 6 條（1527） | "The sword is ordained of God outside the perfection of Christ" |

讀法 D 的注意事項：本次**沒有找到天主教一手文獻**把這段經文歸為「勸諭」而非「誡命」，只有路德的論戰性轉述。所以 D 只能標成「路德所歸給經院學者的立場」。

**L2【本報告推論】形式化嘗試：無法寫成單一 CN**

```
A: 所有基督徒 ⇒ F(以暴力抵抗惡人)；被打右臉 ⇒ O(轉過另一邊)            〔字面規則〕
B: 所有基督徒 ⇒ O(內心保持忍耐與善意的預備)；
   外在行為 ⇒ 依「公共善」判斷；負責他人生命者 ⇒ P／O(正當防衛)       〔心態規範＋開放式判斷〕
C: 以私人身分 ⇒ F(為自己報復)；以世俗職分 ⇒ P／O(使用刀劍)            〔依角色切分〕
D: 追求完全者 ⇒ R(不抵抗)；一般信徒 ⇒ 不受此約束                     〔強度降為 R〕
```

**評估：失敗**（作為單一 CN）

- **H1 不成立。** 依讀法不同，這段經文的 deontic 類型可以是：
  - O（讀法 A）
  - 對「心態」的 O（讀法 B）
  - 依角色切分的 O／P（讀法 C）
  - R（讀法 D）

  也就是說，**連 deontic 類型都是詮釋的產物**。
- **H2 在讀法 B 下不成立。** 規範對象是內在心態。
- **H3 在讀法 B 下不成立。** 外在行為要依「公共善」做開放式判斷。
- **H5 有問題。** 臉頰、外衣、一里路這些例子，究竟是規則，還是用來說明一個原則的修辭例示？這是文類問題。

**資訊損失標籤**：超義務／理想性、詮釋多元、修辭／例示、依賴翻譯。

**關鍵觀察**

- CN 可以把每一種讀法各存成一筆紀錄，並加上「持守社群」欄位。
- 這意味著比較的基本單位，應該是**「某社群所持守的規範」**，而不是「某段文本中的規範」。
- 這對整個構想是重要的設計修正，見第 9 節。

---

### 卡 6｜上座部佛教｜五戒第一戒，加註釋書的殺生五支

**L0【原文】**（SuttaCentral，Mahāsaṅgīti 底本；英譯 CC0；V1）

- **Khuddakapāṭha 2**（十學處第一條）
  - 原文："Pāṇātipātā veramaṇisikkhāpadaṁ samādiyāmi."
  - Sujato 譯："I undertake the precept to refrain from killing living creatures."
- **AN 8.25**（在家五戒，第三人稱的定義句）
  - 原文："upāsako pāṇātipātā paṭivirato hoti … ettāvatā kho, mahānāma, upāsako sīlavā hotī"
  - Sujato 譯："When a lay follower doesn’t kill living creatures, … they’re considered to be an ethical lay follower."
- **AN 8.39**：不殺生是一種布施——"they give to countless sentient beings the gift of freedom from fear, enmity, and ill will."
- **律藏 Kd 1:56**：佛「允許／制定」（anujānāmi）沙彌應學的十學處。

**L1【詮釋】**

- **《Papañcasūdanī》**（MN 9 註；VRI CST4 原始 XML；約 PTS Ps I 198；V1）
  - "Tassa pañca sambhārā honti pāṇo, pāṇasaññitā, vadhakacittaṃ, upakkamo, tena maraṇanti."
  - 五個構成要件是：有情、知道它是有情、殺心、加行、因此而死。
  - 同段又把殺生定義為「殺的意志」（vadhakacetanā），並說殺小動物罪輕、殺大型動物罪重（khuddake pāṇe appasāvajjo, mahāsarīre mahāsāvajjo）。
- **《Khuddakapāṭha-aṭṭhakathā》**（V1）：用「pañca aṅgāni」這個不同的措辭，列出同樣五項。
- **Bhikkhu Bodhi 1981**（L2，V1）
  - "if we step on an insect we do not see, the precept is not broken because the perception or awareness of a living being is lacking"
  - 戒的根本目的 "can also be understood to prohibit injuring, maiming, and torturing as well"

**L2【本報告推論】形式化嘗試**

```
r1: 已受持此學處者 ⇒ F(殺有情)
    「殺」:= 對象為有情 ∧ 知其為有情 ∧ 有殺心 ∧ 有加行 ∧ 對象因此死亡
r1′: 已受持者 ⇒ F(傷害、殘害、折磨有情)          〔Bodhi 的延伸解讀〕
嚴重度：依對象的體型等因素而有輕重
```

| 欄位 | 值 | 層 |
|---|---|---|
| 承擔者 | 在家人：自願受持。沙彌：依律制而有此身分義務 | L0 |
| deontic | 形式上是第一人稱的「受持」，不是他人下達的命令 | L0 |
| 行為 | 殺有情。構成要件包括心理條件（知、殺心） | L0＋L1 |
| 對象範圍 | pāṇa：一切有情，包含動物與昆蟲 | L0＋L1 |
| 嚴重度 | 依對象的體型等因素而定 | L1 |
| 後果 | 本段原文沒有外在罰則。業報屬於另一套評價語彙（善／不善），不是罰則 | L1／L2 |

**評估：部分成功**

- **H1 部分不成立。** 「受持」可以寫成條件，即「已受持 ⇒ F」，就像承諾或契約。但這樣會掩蓋另一層：殺生在佛教裡**不論有沒有受戒，都是「不善」**。AN 9.63 稱它為「學的弱點」，AN 8.39 稱不殺為「布施」。CN 只有 deontic 層，**沒有善／不善的評價層**。
- **H2 成立。** 心理要件（知、殺心）可以放進條件欄。這和卡 4 不同：卡 4 的規範對象本身就是心理狀態；這裡的對象是行為，只是構成要件裡有心理條件。
- **H3 成立。** 構成要件在 L1 已經明確列出。
- **H5 不成立。** 英文同樣寫 "kill"，範圍卻差很多：
  - 這裡指一切有情。
  - 出埃及記的 לֹא תִרְצָח（JPS 1917 譯 "Thou shalt not murder"）。
  - Gert 的規則（見卡 13 與 notes/06）。

  只按英文動詞把它們對應起來，會產生假的「共識」。

**資訊損失標籤**：意圖（已放入條件欄，未損失）、範圍不明、依賴翻譯（precept 還是 training rule）、缺少評價層。

---

### 卡 7｜上座部律｜Pācittiya 37：非時食

**L0【原文】**（SuttaCentral，Brahmali 譯，CC0；V1）

- **學處本文**
  - 原文："Yo pana bhikkhu vikāle khādanīyaṁ vā bhojanīyaṁ vā khādeyya vā bhuñjeyya vā, pācittiyan”ti."
  - 英譯："If a monk eats fresh or cooked food at the wrong time, he commits an offense entailing confession."
- **經分別**（Vibhaṅga，與學處屬同一正典層，記為 L0.5）
  - **「非時」的定義**："Vikālo nāma majjhanhike vītivatte yāva aruṇuggamanā"（日中之後到翌日黎明）。
  - **犯相**："For every mouthful swallowed, he commits an offense entailing confession"；為了吃而接受食物，是較輕的 dukkaṭa。
  - **感知條件**：
    - 非時而以為是時 → 仍然犯 pācittiya。
    - 是時而以為非時，或不確定 → dukkaṭa。
  - **不犯**："if, when there is a reason, he uses post-midday tonics, seven-day tonics, or lifetime tonics; if he is insane; if he is the first offender."

**L1／L2【詮釋】**：Thanissaro《Buddhist Monastic Code》，2025-09-10 修訂版，CC BY-NC 4.0；V1。

- **日中**：以當地太陽到達天頂為準，"rather than by the clock"。
- **註釋書的立場**：註釋書明說，日中前開始吃的人，也不能吃到日中之後。
- **病比丘**："No exception is granted to an ill bhikkhu, because there are a number of edibles an ill bhikkhu may consume at the wrong time without involving an offense: juice drinks, the five tonics, and medicines."

**L2【本報告推論】形式化嘗試**

```
r1: 比丘 ∧ 時間 ∈ [日中, 翌日黎明) ⇒ F(吃主食或副食)    違反單位：每吞一口 = 一次 pācittiya
r2: 比丘 ∧ 非時 ∧ 為吃而接受食物 ⇒ 犯 dukkaṭa
r3: 比丘 ∧ 有正當理由 ⇒ P(非時服用 果汁／五種補品／藥)
r4: 比丘 ∧ (精神失常 ∨ 最初犯者) ⇒ 不構成犯
補救：懺悔（pācittiya 即「應懺悔罪」）
r3 ≻ r1；r4 ≻ r1, r2
```

**評估：成功**

這是 pilot 裡**最像法典**的文本。它具備刑法式的全部要素：

- 罪的定義
- 心理要件與感知規則
- 罪的分級（pācittiya、dukkaṭa）
- 抗辯事由：精神失常；「最初犯者」不罰，類似不溯及既往

H1、H2、H3、H6 都成立。CN 需要一個「罪別」欄位，以保留原傳統的分級。

**和其他卡片的關鍵差異：例外的架構不同**

- 卡 1 的齋戒用**承擔者條件**做例外：生病就免除，之後補齋。
- 這裡的病比丘**不免除**，例外是開放**另一類可食物**。

所以 CN 至少要能表示兩種例外：「人的條件」和「物的類別」。兩者在比較時不能互換。

**資訊損失標籤**：敘事脈絡。每條律都有制戒緣起故事，本次沒有擷取，也放不進 CN 的欄位。

---

### 卡 8｜瑜伽派｜Yoga Sūtra 2.30–2.31，加 Vyāsa 註

**L0【原文】**

- **出處**：
  - 梵文：GRETIL，Āgāśe 1904 本，Maas 輸入（V1）。
  - 英譯：J. H. Woods 1914，HOS 17，公有領域（V1，OCR）。
- **2.30** "ahiṃsāsatyāsteyabrahmacaryāparigrahā yamāḥ"
  - Woods 譯："Abstinence from injury and from falsehood and from theft and from incontinence and from acceptance of gifts are the abstentions."
- **2.31** "jātideśakālasamayānavacchinnāḥ sārvabhaumā mahāvratam"
  - Woods 譯："When they are unqualified by species or place or time or exigency and when [covering] all [these] classes— [under these circumstances exists] the Great Course-of-conduct."

**L1【詮釋】**：Vyāsa《Bhāṣya》（V1；以 Woods 英譯為準）

- **2.30**："abstinence from injury means the abstinence from malice towards all living creatures in every way and at all times."
  - 原文同段說，其餘的 yama 與 niyama「都以它為根，為了成就它而被教導」（tanmūlās tatsiddhiparatayaiva）。
- **2.31** 列出四種限定方式：
  - **對象種類**："a catcher of fish does injury to fishes only and to nothing else"
    - GRETIL 本作 matsyavadhaka，意為「殺魚者」。
  - **地點**："I will not slay in a holy place"
  - **時間**："I will not slay on the fourteenth day … nor on a day of good omen"
  - **情境**："For the sake of gods and brahmans and not otherwise I will slay"；武士："In battle only"
  - 不受這些限定的，才是普遍的 mahāvrata。

**L2【本報告推論】形式化嘗試**

```
限定的誓言（以殺魚者為例）：對象 ≠ 魚 ⇒ F(傷害)
限定的誓言（以武士為例）：  情境 ≠ 戰鬥 ⇒ F(傷害)
mahāvrata：               （無限定） ⇒ F(在任何情況下，以任何方式，傷害任何有情)
```

**評估：部分成功**

- **H3 獲得原典的直接支持。** 對象種類（jāti）、地點（deśa）、時間（kāla）、情境（samaya）四個維度，幾乎就是 CN「適用條件」欄的四個子欄。這是一個古代文本**自己提出的條件理論**：有條件的版本是受限的誓言，不設條件的才是「大誓」。
- **H1 部分不成立。** yama 是修行道上的一支，是為了解脫目標而實踐的。它的規範性比較接近「若要 X，則做 Y」的手段性規範，而不是上位者的命令。
- **H2 部分不成立。** 註釋把 ahiṃsā 定義為「無惡意」（anabhidroha），這是心理狀態。
- **H4 有問題。** 註釋說其他規範都以 ahiṃsā 為根。那麼這裡是 10 條並列的規範，還是 1 條根本規範加上 9 條工具性規範？計數方式取決於採用哪種結構。

**資訊損失標籤**：品德／性情、依賴翻譯（mahāvrata 譯作 "great vow" 或 "Great Course-of-conduct"；samaya 譯作 exigency 或 circumstance）、目的導向。

---

### 卡 9｜耆那教｜Tattvārtha Sūtra 7.1–7.2，加 hiṃsā 的定義

**L0【原文】**

- **出處**：梵文取自 Sanskrit Wikisource（天衣派編次）；英譯有兩種（皆 V1）：
  - S. A. Jain 英譯，收於 Vijay K. Jain 2011。
  - K. K. Dixit 英譯的 Sanghavi 註本（白衣派編次）。
- **7.1** "हिंसाऽनृतस्तेयाब्रह्मपरिग्रहेभ्यो विरतिर्व्रतम्"
  - 英譯："Desisting from injury, falsehood, stealing, unchastity, and attachment, is the (fivefold) vow."
- **7.2** "देश-सर्वतोऽणुमहती"
  - Dixit 譯："Partial renunciation is aṇu-vrata or minor-scale vow, total renunciation is maha-vrata or major-scale vow."
- **hiṃsā 的定義** "प्रमत्तयोगात्प्राणव्यपरोपणं हिंसा"。**編號依派別不同**：天衣派是 7.13，白衣派是 7.8。
  - S. A. Jain 譯："The severance of vitalities out of passion is injury."
  - Dixit 譯："The destruction of life due to an act involving negligence is violence."

**L1／L2【詮釋】**：Sanghavi 註，Dixit 英譯（V1）

- **兩個構成要件**："pramattayoga … meaning an act that involves attachment-cum-aversion and is careless"，加上 "prāṇavadha"。前者是原因，後者是結果。
- **為什麼要加上心理要件**："it was not deemed sufficient that violence be defined as mere deprivation of life"
- **夜食戒**：不是根本誓言，而是 "a sort of necessary vrata that is implied by a fundamental vrata"。

**L2【本報告推論】形式化嘗試**

```
hiṃsā(x) := 生命力被斷除 ∧ 斷除出於 pramattayoga
r1: 受大誓者（出家）⇒ F(hiṃsā)，以身、語、意，一切形式
r2: 受小誓者（在家）⇒ F(hiṃsā 的某一部分)        〔哪一部分，經文沒有規定〕
r3: 受誓者 ⇒ F(夜食)                              〔由根本誓言推導出的規範〕
```

**評估：部分成功**

- **角色相對的強度表示得很好。** 同一組誓言，出家者全受、在家者部分受。CN 的「承擔者＋強度」兩欄就能表示。
- **H3 在小誓上不成立。** 「部分捨離」到底包含哪些，經文沒有說，要靠後世的在家戒律文獻（本次未擷取）。在原文層，r2 的行為欄是空的。
- **H4 有問題。**
  - 7.1 說「是誓」，用單數。那麼這是 1 條誓言，還是 5 條？
  - 編號依派別不同（7.8 對 7.13）。
  - 推導出的規範（夜食戒）要不要算進條數？
- **H5 有問題：兩種英譯把心理要件譯成不同的心理狀態。**
  - 一種是 "out of passion"（出於激情）。
  - 一種是 "involving negligence"（涉及疏忽）。
  - 一個接近故意，一個接近過失。**譯者的選擇決定了構成要件的類型。**

**跨卡觀察（與卡 8 對照）**

- 瑜伽經 2.30 和這裡的 7.1 列出**同樣五項**：不傷害、不妄語、不偷盜、梵行或不淫、不執取。
- 兩者都把不受限的形式稱為「大」誓。
- 但限定的方式不同：
  - 瑜伽經依**條件**：對象、地點、時間、情境。
  - 耆那教依**角色**：在家、出家。
- 這說明「同一份規範清單」在不同傳統裡，可能嵌在不同的條件結構中。只比對清單，看不出這個差異。

**資訊損失標籤**：意圖／心理狀態、範圍不明、個體化、依賴翻譯。

---

### 卡 10｜錫克教｜Sikh Rehat Maryada：四大禁戒中的菸草

**L0【原文】**

- **出處**：SGPC 官方英文本（Kulraj Singh 英譯，序署 1994-08-31）。官方 PDF 沒有文字層，由研究支線逐頁讀圖轉錄（V1）。第 56–58 頁。
- **四大禁戒與後果**（第 56 頁）："The undermentioned four transgressions (tabooed practices) must be avoided: (1) Dishonouring the hair; (2) Eating the meat of an animal slaughtered the Muslim way; (3) Cohabiting with a person other than one's spouse; (4) Using tobacco. In the event of the commission of any of these transgressions, the transgressor must get rebaptised. If a transgression is committed unintentionally and unknowingly, the transgressor shall not be liable to punishment. You must not associate with … a Sikh who smokes."
- **自動抵制**（第 57 頁）："The following individuals shall be liable to chastisement involving automatic boycott: (1) … users of tobacco or killers of female infants … (5) Users of intoxicants (hemp, opium, liquor, narcotics, cocaine, etc.)"
- **懲戒程序**（第 58 頁）：
  - 違反者向會眾懺悔。
  - 會眾推選五位 "beloved ones" 提出懲戒。
  - "The punishment that is imposed should be some kind of service, especially some service that can be performed with hands."
- **通過沿革**（第 11 頁）：1936-08-01、1936-10-12、1945-01-07、1945-02-03 的決議。

**L1【詮釋】**

- 本次**沒有取得**學術詮釋（缺口）。
- 英文本沒有使用 kurahit 與 tankhah 這兩個詞。它們和英文用語的對應，沒有以旁遮普文原文核實。
- 英譯者自述："recast the text into divisions and sub-divisions devised entirely by him"。所以「Article XXIV」等編號是英譯者自訂的，不是原文的結構。

**L2【本報告推論】形式化嘗試**

```
r1: 已受洗的錫克教徒 ⇒ F(使用菸草)
r2: 違反(r1) ∧ (故意 ∨ 知情) ⇒ O(重新受洗)
r3: 違反(r1) ∧ 無意 ∧ 不知情 ⇒ 不受懲罰
r4: 已受洗者 ⇒ F(與吸菸的錫克教徒往來)
r5: 使用菸草者 ⇒ 受「自動抵制」的懲戒
程序：違反紀律 ⇒ O(在會眾前懺悔) → 推選五人提出懲戒（以服務為主）→ 祈禱
```

**評估：成功**

- **H1、H2、H3、H6 都成立。**
  - 權威來源最清楚：機構決議，有日期。
  - 罰則明確，而且分型：重新受洗（儀式性的再入）、社群抵制、服務性懲戒。
  - 心理條件明文寫出：無意且不知情者不罰。
- **H4 有問題。** 菸草禁令出現在兩處（第 56、57 頁），後果不同。這是一條規範，還是兩條？此外，條文的「地址」（Article 編號）依賴英譯者的分段。
- **H5 有問題。** 菸草是「四大禁戒」之一，其他致醉物則屬於另一級懲戒。和古蘭經的 khamr、五戒的 surāmeraya 比較時，必須先建立一套**物質分類**，否則「是否禁止致醉物」這個問題本身就不明確。

**關鍵觀察**

- 現代成文、由機構通過的宗教規範，在形式上和法典很像，CN 表現良好。
- **可形式化程度看的是文類與機構化程度，不是「宗教或世俗」。**

---

### 卡 11｜儒家｜《論語》2.7：子游問孝

**L0【原文】**

- **出處**：中文維基文庫《四書章句集註》（V1）；英譯為 Legge，公有領域（V1）。
- 原文：子游問孝。子曰：「今之孝者，是謂能養。至於犬馬，皆能有養；不敬，何以別乎？」
- Legge 譯："The filial piety of now-a-days means the support of one's parents. But dogs and horses likewise are able to do something in the way of support;—without reverence, what is there to distinguish the one support given from the other?"

**L1【詮釋】**：朱熹《論語集注》（V1）

- **2.7 注**：「養，謂飲食供奉也。……言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。甚言不敬之罪，所以深警之也。」
- **胡氏**：「聖人直恐其愛踰於敬，故以是深警發之也。」
- **2.8 注引程子**（本報告另行擷取核對，V1）：
  - 「告懿子，告眾人者也。告武伯者，以其人多可憂之事。子游能養而或失於敬，子夏能直義而或少溫潤之色。各因其材之高下，與其所失而告之，故不同也。」
- 同一頁的鄰近章節（V1）：四位弟子問孝，得到四個不同的答案。
  - 2.5 答孟懿子：「無違」
  - 2.6 答孟武伯：「父母唯其疾之憂」
  - 2.7 答子游：本章
  - 2.8 答子夏：「色難……曾是以為孝乎？」。朱注：「服勞奉養未足為孝也」
- **詮釋分歧**：朱熹把犬馬讀成**被人飼養**的一方；Legge 讀成犬馬**能為人服勞**。

**L2【本報告推論】形式化嘗試**

```
嘗試 1：子女 ⇒ O(供養父母)                         ← 本章的重點恰恰是：這樣不夠
嘗試 2：子女 ⇒ O(以「敬」供養父母)                 ← 「敬」是態度，不是行為
嘗試 3：子游 ⇒ O(留意「愛踰於敬」的傾向)            ← 規範的承擔者變成特定個人
```

**評估：失敗**

- **H1 不成立。** 本章是在**界定一種德性**（什麼才算孝），並糾正一般人的理解，不是發出指令。任何 deontic 讀法都是 L2 的重建。
- **H2 不成立。** 決定性的成分是「敬」。它是態度，而且是被用來和「供養」這個行為**對比**的。
- **H3 不成立。** 依程子的說法，答案「各因其材之高下，與其所失」而不同。也就是說，**這條規範的條件包括聽者本人的性格與缺點**。這不是可以寫成有限條件的普遍規範。
- **H5 會產生系統性誤導。** 如果只抽出「供養父母」這個行為，再和其他傳統比較（出 20:12、古蘭經 17:23、DN 31），會得到「各傳統都要求供養父母」這個表面共識。但這段文本要說的正好是：**光有供養，和養犬馬沒有分別**。比較的結果，會恰恰錯在這個傳統最強調的地方。

**資訊損失標籤**：品德／性情、對話脈絡（因材施教）、詮釋多元、依賴翻譯。

---

### 卡 12｜道教善書｜《太上感應篇》，加《太微仙君功過格》

**L0【原文】**

**《太上感應篇》**

- **出處**：中文維基文庫，並與《正統道藏》本（DZ1167，經 Kanripo 轉錄）對校（V1）。
- **制裁機制**：「是以天地有司過之神，依人所犯輕重，以奪人算。算減則貧耗，多逢憂患；……算盡則死。」
  - 道藏本「天地」作「大地」。
- **監察者與時程**：「又有三尸神，在人身中，每到庚申日，輒上詣天曹，言人罪過。月晦之日，竈神亦然。凡人有過，大則奪紀，小則奪算。」
- **延及後代**：「死有餘責，乃殃及子孫。」
- **保護範圍**：「積德累功，慈心於物；……昆蟲草木，猶不可傷。」

**《太微仙君功過格》**

- **出處**：DZ0186，Kanripo 涵芬樓本校正（V1）。序署「大定辛卯」，研究支線推算為 1171 年。
- **殺傷條目**：「故傷殺人性命為百過，誤傷殺性命為八十過。……故殺有力報人之畜，一命為十過，誤殺為五過；故殺無力報人之畜，飛禽走獸之類，一命為八過，誤殺為四過；故殺蟲蟻飛蛾濕生之屬，一命為二過，誤殺為一過；故殺傷人害物者、惡獸毒蟲為一過。」
- **對應的功格**：「救有力報人之畜一命為十功。」
- **使用方式**（序）：「自記功過，一月一小比，一年一大比。」

**L1／L2【詮釋】**

- **李昌齡《傳》**（V1）對紀、算的長度各有兩說：
  - 「一云十二年爲一紀，一云三百日爲一紀」
  - 「一云百日爲一筭，一云一日爲一筭」
- **Brokaw 1991**（V2，僅讀到出版社頁）："lists of good and bad deeds, each assigned a certain number of merit or demerit points"。

**L2【本報告推論】形式化嘗試**

```
（感應篇）
r1: 任何人 ⇒ F(傷害昆蟲草木)
s1: 犯過 ⇒ 被減紀（大過）或減算（小過）；算盡 ⇒ 死；死有餘責 ⇒ 殃及子孫
    紀、算的長度：兩說並存

（功過格）權重，不是義務
w(故殺人) = −100    w(誤殺人) = −80
w(故殺有力報人之畜) = −10    w(誤殺) = −5
w(故殺蟲蟻) = −2             w(誤殺) = −1
w(救有力報人之畜) = +10 …
修行者 ⇒ O(每日自記功過，每月小比，每年大比)
```

**評估：部分成功**

- **H1 部分不成立。** 感應篇的「猶不可傷」是 F。但功過格**根本不是 deontic 結構**：它給行為一個**純量權重**，越多功越好，不是二元的「必須／禁止」。
  - 這和卡 15 加拿大酒精指引的風險連續量、卡 14 WHO 的劑量反應，在結構上同屬「**純量規範性**」。一部 12 世紀的道教功過格和 2023 年的健康指引，在這一點上比它們各自和十誡更接近。
- **H5 有問題：心理狀態怎麼影響結果，各體系不同。**

  | 體系 | 規則 | 心理狀態的作用 |
  |---|---|---|
  | 佛教（卡 6） | 沒有殺心就不算犯 | 必要條件 |
  | 錫克教（卡 10） | 無意且不知情就不罰 | 免責條件 |
  | 功過格 | 誤殺人仍有八成的過（80 對 100）；誤殺畜為一半（5 對 10） | **權重的乘數** |

  CN 不能只記錄「是否涉及意圖」，還要記錄**意圖怎麼影響結果**。
- **保護對象的分級依據也不同。**
  - 功過格依「是否有力報人」，也就是對人的用處來分級。
  - 佛教註釋書依體型等因素分級。
  - 感應篇把保護範圍延伸到草木。
- **H6 部分成立。** 罰則可以描述：神明記帳、扣減壽命、延及子孫，還有固定的監察時程（庚申日、月晦）。但它無法和法律罰則或健康風險**放在同一刻度上比較**；而且扣多少（紀、算的長度）本身就有兩說。

**資訊損失標籤**：量不明（紀、算）、宇宙論脈絡、依賴版本（天地／大地）、純量（非 deontic）。

**關鍵觀察**

- 這個傳統**本身就是量化的**，看起來最適合做 density 或權重比較。
- 但這些數值只在它自己的功過經濟裡有意義。要和律的罪別、天主教的大罪小罪、GRADE 分級換算，需要一個共同刻度，而**目前沒有任何理論基礎可以建立這種換算**。

---

### 卡 13｜世俗哲學｜Gert 的「Don't Deceive」與違規的正當化

**L0【原文】**

- **出處**：Bernard Gert, "Morality versus Slogans," *Center for the Study of Ethics in Society Papers* 3(2), 1989，Western Michigan University。原站回應 403，經 Wayback 2025-05-21 的快照取得（V1）。
- **十條規則**（pp. 22–23）："Do not Kill / Do not Cause Pain / Do not Disable / Do not Deprive of Freedom / Do not Deprive of Pleasure … Don't Deceive / Keep Your Promise / Don't Cheat / Obey the Law / Do Your Duty--where Duty includes those actions you are required to do by your job, your position, your family, your circumstances, etc."
- **規則的性質**（p. 24）："They are all prohibitions, or can be stated as prohibitions, e.g., "Keep Your Promise" is exactly equivalent to "Don't Break Your Promise." … The moral rules are not absolute, they have exceptions. They are, however, universal--they apply to everyone."
- **違反的正當化**（pp. 25–28）：
  - "If you are going to break a moral rule you have to be willing that everyone be publicly allowed to break the rule in the same circumstances."
  - "When you break a moral rule with regard to someone with their consent and for their benefit, everyone agrees that it is completely justified"
  - "These are the cases in which impartial rational persons can disagree on whether they would publicly allow such a violation."

**L1／L2【詮釋】**：2004 年《Common Morality》的版本。只有次級來源（NDPR 書評、McMaster 大學課程講義），證據等級為「對原書次級」。

- **規則措辭的版本差異**：2004 年版作 "Do not deceive"、"Keep your promises"。
- **兩步驟程序**：
  1. 辨識行為的道德相關特徵。
  2. 比較「公開允許具有這些特徵的違反」和「公開不允許」的後果。
- **道德相關特徵**：講義列出十項，包括造成或防止的傷害、對方的意願與信念、是否為緊急情況等。講義另註 "Gert does not claim completeness for his list"。
- **正當化程度**：
  - 所有公正理性的人都會公開允許 → 強正當化
  - 部分人會 → 弱正當化
  - 沒有人會 → 不正當
- **未核實**：2004／2005 年原書的逐字句式，例如 "can advocate that violating it be publicly allowed"。

**L2【本報告推論】形式化嘗試**

```
r1: 任何道德行動者 ⇒ F(欺騙)
r2: 在情境 s 中違反 r1 為正當
    ⟺ 公正理性的人願意公開允許「所有人在具有 s 的道德相關特徵的情境下都可違反 r1」
r3: 對方同意 ∧ 為對方的利益 ⇒ 違反為完全正當                  〔1989 p. 27〕
正當化分級：強 / 弱 / 不正當                                   〔依公正理性者的一致程度〕
```

**評估：部分成功**

- **H1、H2 成立。** Gert 本人就把所有規則改寫成禁止句。這本身就是一個**規範化**（normalization）的動作。
- **H3 依設計不成立。** 例外**刻意不列舉**。r2 的條件是後設層的判斷程序，而且容許判斷者之間的分歧（弱正當化）。CN 只能把 r2 存成一個「可廢止條件」的謂詞，而這個謂詞**無法從紀錄本身判定真假**。
- **H4 有問題。**
  - 1989 年版與 2004 年版的措辭不同（單數或複數、Don't 或 Do not）。
  - "Obey the Law" 和 "Do Your Duty" 實際上把**其他規範體系**（法律、職業倫理、家庭角色）**以引用的方式納入**。這兩條規則的行為範圍，定義在 Gert 的文本之外。
- **H5 有問題。** "deceive" 的範圍比「作假見證」（出 20:16，證言情境）和「妄語」（musāvāda，言語）都寬，因為它也包含非言語的欺騙。

**跨卡觀察：三種例外架構**（詳見 7.4 C3）

| 架構 | 例子 | 怎麼處理例外 |
|---|---|---|
| 無例外 | Kant 1797（notes/06 S7） | 沒有例外 |
| 列舉式 | Sahih Muslim 2605、Yevamot 65b | 原文或詮釋層列出例外 |
| 程序式 | Gert | 給一個判斷程序，不列清單 |

任何「例外條數」式的指標，都會把 Gert 這個原則上最允許例外的體系，算成「0 條例外」。

**資訊損失標籤**：開放式判斷、版本差異、引用其他規範體系。

---

### 卡 14｜公共衛生｜WHO 2020 成人（18–64 歲）身體活動建議

**L0【原文】**

- **出處**：*WHO guidelines on physical activity and sedentary behaviour*（2020），主文 pp. 32、38；CC BY-NC-SA 3.0 IGO（V1）。
- **身體活動建議**："It is recommended that: All adults should undertake regular physical activity. *Strong recommendation, moderate certainty evidence.* Adults should do at least 150–300 minutes of moderate-intensity aerobic physical activity; or at least 75–150 minutes of vigorous-intensity aerobic physical activity; or an equivalent combination … throughout the week, for substantial health benefits. *Strong recommendation, moderate certainty evidence.* Adults should also do muscle-strengthening activities … on 2 or more days a week … *Strong recommendation, moderate certainty evidence.* Adults may increase moderate-intensity aerobic physical activity to more than 300 minutes … for additional health benefits. *Conditional recommendation, moderate certainty evidence.*"
- **久坐行為**："Adults should limit the amount of time spent being sedentary. … *Strong recommendation, moderate certainty evidence.*"
- **良好實務陳述**："Doing some physical activity is better than doing none."
  - 指引自己說明，這些陳述 "are not "graded recommendations" per se"。

**L1【詮釋】**：Bull et al. 2020，*BJSM* 54(24)；CC BY 4.0；V1。

- **分級的定義**：
  - Strong："the desirable effects of adherence to the recommendation outweigh the undesirable consequences"
  - Conditional："less certainty about the balance … or if the recommendations might not be applicable to all the population group"
- **措辭漂移**：
  - Bull 的摘要把兩條建議合成一句。
  - 結論寫成 "should aim to achieve at least 150 min"，和原指引的區間「150–300」不同。
  - 研究支線因此建議：資料集以 WHO 原文為準。
- **久坐沒有量化門檻**："evidence was insufficient to quantify a sedentary behaviour threshold"。
- **讀者對 deontic 用語的理解差異很大**（Lomotan et al. 2010，見 notes/02）：
  - "must" 的中位數是 100
  - "may" 是 37
  - "may consider" 是 33

**L2【本報告推論】形式化嘗試**

```
r1: 成人 ⇒ R[strong](規律身體活動)
r2: 成人 ⇒ R[strong](每週中強度有氧 150–300 分鐘 ∨ 高強度 75–150 分鐘 ∨ 等效組合)
r3: 成人 ⇒ R[strong](每週 ≥ 2 天肌力訓練，涵蓋所有主要肌群)
r4: 成人 ⇒ R[conditional](中強度有氧 > 300 分鐘)                ——「額外效益」
r5: 成人 ⇒ R[strong](限制久坐時間)                              —— 無量化門檻
劑量—效益：效益(活動量) 單調遞增；「做一些勝過完全不做」          —— 不分級
```

**評估：部分成功**

- **H1 部分不成立。**
  - CN 可以存下 R 和 GRADE 分級。強度標示比任何宗教文本都明確。
  - 但這裡的規範性是**手段—目的式**的：若要「substantial health benefits」，則……
  - 而且效益是**劑量—效益的梯度**。以 150 分鐘為門檻的二元 CN，會把每週 100 分鐘的人記為「未遵守」；但依 WHO 的良好實務陳述，這個人「勝過完全不做」。CN 需要一個純量（或劑量—效益）欄位。
- **H3 成立。** 人口條件很明確。成人、慢性病患、孕產婦、老年人各有一組建議。
- **H5 揭露 coverage 的不對稱。** 久坐和運動量在前現代經典裡沒有對應的類目。所以 coverage 比較首先反映的是**各體系面對的問題環境**，不是各體系的「完整度」。
- **H6 成立。** 權威是證據加上專家小組。後果是機率性的健康效益或風險。

**命名衝突**（notes/02）：GRADE 的 "conditional recommendation" 指「弱建議」，和本研究的「Conditional Norm」同名異義。正式研究應改名。

**資訊損失標籤**：純量／劑量反應、目的導向、措辭漂移。

---

### 卡 15｜公共衛生｜Canada's Guidance on Alcohol and Health（CCSA，2023）

**L0【原文】**

- **出處**：*Canada's Guidance on Alcohol and Health: Final Report*，Canadian Centre on Substance Use and Addiction，2023（V1）。
- **核心本文**（p. 6）："To reduce the risk of harm from alcohol, it is recommended that people living in Canada consider reducing their alcohol use. The reasons to do so derive from the following facts: a. There is a continuum of risk associated with weekly alcohol consumption where the risk of harm from alcohol is: • Low for individuals who consume 2 standard drinks or less per week; • Moderate for those who consume between 3 and 6 standard drinks per week; and • Increasingly high for those who consume 7 standard drinks or more per week. b. Consuming more than 2 standard drinks per drinking occasion is associated with an increased risk of harms … c. When pregnant or trying to get pregnant, there is no known safe amount of alcohol use. d. When breastfeeding, not drinking alcohol is safest."
- **原則**（p. 7）："The guidance is based on the principle of autonomy in harm reduction and a fundamental idea behind it is that people living in Canada have a right to know."
- **標準杯**（p. 4）："17.05 millilitres or 13.45 grams of pure alcohol"
  - p. 14 注："Around the world, what constitutes a standard drink ranges from 8 to 20 grams of pure alcohol."
- **零飲酒情境**（p. 10）："When Zero's the Limit"，包括開車、操作機械、服用有交互作用的藥物、從事危險活動、負責他人安全、做重要決定。
- **公眾版圖卡**（PDF 於 2025-01-21 修改）：
  - "0 drinks per week [No risk]"
  - "make sure you don't exceed 2 drinks on any day"

**L1【詮釋】**

- 指引用 AMSTAR 2 與 GRADE 評估系統性綜述："the overall quality score of most retained reviews was low"。
- 結論以共識達成。**沒有逐條的建議強度或確定性標示**（V1）。

**L2【本報告推論】形式化嘗試**

```
r1: 加拿大居民 ⇒ R[weak](考慮減少飲酒)                       ——本文唯一的規範句
風險(每週杯數 n)：低 (n ≤ 2)、中 (3–6)、漸高 (n ≥ 7)；「每多一杯，風險增加」
z:  (開車 ∨ 操作機械 ∨ …) ⇒ 「零飲酒最安全」                  ——仍然是風險陳述，不是禁令
（圖卡）⇒ R(單日不超過 2 杯)                                  ——圖卡新增的指令句
```

**評估：失敗**（作為 deontic CN）

- **H1 不成立。** 這份指引的核心是**風險資訊**，唯一的規範句只是「考慮減少」。它的原則是「知情權」與自主，**刻意不下命令**。
  - 把它寫成 F(每週 > 2 杯)，會扭曲原意。
  - 只收錄 r1，又會丟掉全部的實質內容。
- **H4／H6 有問題：同一機構的兩份文本，deontic 形式不同。** 本文是風險陳述，圖卡是指令句。而且圖卡的「0 = No risk」和本文的「2 or less = Low」措辭也不同。哪一份才是「這條規範」？
- **H5 跨體系比較的結果：行為收斂，形式與理由各異。**

  | 體系 | 原文的形式 | 依據 |
  |---|---|---|
  | 古蘭經 5:90 | "Leave it aside"（迴避） | 撒但的穢行；引起仇恨，使人遠離記念神與禮拜（5:91） |
  | 五戒第五戒 | 受持「離」致醉物的學處 | 修行的弱點（AN 9.63） |
  | Rehat Maryada | 菸草是四大禁戒；其他致醉物受懲戒 | 機構決議 |
  | 普珥節（Megillah 7b） | 拉巴：「有義務」喝醉；Rema 註為「比平時多喝並入睡」 | 節慶誡命 |
  | Canada 2023 | 風險連續量加「考慮減少」 | 實證與知情權 |

  另外，各國的「標準杯」從 8 到 20 克純酒精不等。即使只比較健康指引之間的門檻，也必須先換算單位。

**資訊損失標籤**：風險連續量、自主框架（刻意不命令）、文件版本漂移、單位換算。

**關鍵觀察**

- 越來越多現代健康指引的「規範」，其實是**一條風險函數加上尊重自主的框架**。
- CN 至少要新增「風險／效益函數」這種規範類型。否則和宗教禁令比較時，只有兩種結果：把指引扭曲成禁令，或把它排除在外。

---

## 附錄 B：衝突案例細節

## 附錄 C：參考文獻

## 附錄 D：研究過程與本調查的限制

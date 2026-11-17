# 07｜規範個體化（什麼算「一條規範」）與覆蓋度／密度／複雜度的跨系統可比性

> 研究日期：2026-11-17。本串流只處理「計數單位」與「跨系統比較的效度」，不建資料集。
>
> **證據等級**：【V1】實際讀到全文或相關段落（含：以 pdftotext 抽出 PDF 全文後逐字核對；或以 WebFetch 讀取該頁相關段落）；【V2】只讀到官方摘要／出版社／目錄／資料庫記錄頁；【V3】只見於搜尋摘要或二手轉述，未核實（不可當作已讀）。
>
> **引文標記**：「（pdftotext 逐字）」＝我從 PDF 抽取文字後逐字核對；「（WebFetch 逐字）」＝WebFetch 小模型回傳的引文，原則上逐字，但未經第二次比對；「（WebFetch 摘述）」＝該工具的轉述，不是原文。
>
> **限制說明**：本輪後段，多個代理共用的 WebSearch 配額已用盡（系統訊息），因此有些線索停在 V3，全部列在第 6 節。Sefaria、SuttaCentral 等網站以 API 讀取，連結仍給一般網頁版。
>
> **術語**：本文用「規範表述」（norm-formulation）指文本中的句子或條文，用「規範」（norm）指其內容；這兩者的區分見 2.1。

---

## 1. 摘要（≤300 字）

「一條規範」不是文本的自然單位。Raz 指出法律分類都預設個體化原則，且可切出永不衝突的規範，代價是條數少、每條繁（V1）。LegalRuleML 明訂條文與規則為 N:M（V1）；IG 兩個版本切法不同（V1）。

宗教數字亦屬約定。613 由十四原則篩出，《塔木德》同段又化約到 11、6、3、2、1（V1）。Pātimokkha 由「150 餘條」增至 218–263 條，差在 sekhiya（V1）。法律經文「約 500」無法確定，經文總數亦依計節傳統為 6205–6236（V1）。

結論：以條數為分子或分母的密度與複雜度不可跨系統比較。可辯護的是固定功能分類上的分層有無覆蓋、結構特徵有無編碼、系統內縱向比較，並報告單元化信度。

---

## 2. 關鍵文獻／資源

### 2.1 規範個體化理論（Key Q1）

#### Takeaway

法理學沒有中立的「一條規範」判準。Bentham、Kelsen、Raz、von Wright、Alchourrón & Bulygin 各自的判準服務不同的理論目的。Raz 的論證直接說明：條數、每條的複雜度、衝突數三者都由同一個個體化原則決定，而且可以互相換算。

#### Cited Findings（逐筆來源）

**[T1] Raz, Joseph. 1972. "Legal Principles and the Limits of Law." *Yale Law Journal* 81(5): 823–854.**【V1】[Yale OpenYLS PDF](https://openyls.law.yale.edu/server/api/core/bitstreams/85288963-5670-4860-baeb-980e682ff3d7/content)

- **做什麼**：回應 Dworkin 的規則／原則區分之前，先處理個體化問題（§I.A）。
- **重點**（pdftotext 逐字）：
  - "The classification of laws presupposes a solution to the more fundamental problem of the individuation of laws, i.e., an answer to the question 'What is to count as one complete law?'"
  - "Every theory about the logical types of laws presupposes a doctrine of the individuation of laws"（p. 827）
  - "It is possible to devise principles of individuation which guarantee that every rule includes all its qualifications and that no rules ever conflict with each other. But it would be wrong to accept such principles of individuation."（p. 831）
  - 他以傷害罪為例：如果把正當防衛等限制都併進每一條刑法，"We will have fewer laws ..., but those which remain will be enormously complex. They will also be very repetitive"（p. 831）。
  - "The principles of individuation are the method of carving small and manageable units out of the total legal material in a way which will promote our understanding of the law"（p. 831）
  - 他建議採用的原則："keeps laws to a manageable size, avoids repetition, minimizes the need to refer to a great variety of statutes and cases as the sources of a single law, and does not deviate unnecessarily from the (admittedly hazy) common sense notion of a law"（p. 832）。
  - 他轉引 Bentham（IPML 1789 年的註）："What is a law? What the part of a law? The subject of these questions, it is to be observed, is the logical, the ideal, the intellectual whole, not the physical one: the law, and not the statute."
  - 註 5 說完整理論見 *The Concept of a Legal System*（1970）第 4、6 章。
- **與本研究的關係**：這篇直接證明「衝突數」「每條規範的條件／例外數」「規範總數」不是獨立的觀測量，而是個體化原則的函數。Raz 的實用判準（大小可管理、避免重複、少引用多個來源、貼近常識）可以當作 Conditional Norm 切分指引的起點。
- **限制**：論證以國家法為對象。它是目的導向的判準，不是可操作的編碼規則。1972 年的文章只摘要了書中的完整理論。

**[T2] von Wright, Georg Henrik. 1963. *Norm and Action: A Logical Enquiry*（Gifford Lectures）. Ch. VI §1.**【V1】[Gifford Lectures archive](https://giffordarchives.org/node/1515)

- **重點**（WebFetch 逐字）：
  - "The norm-formulation is the sign or symbol (the words) used in enunciating (formulating) the norm."
  - "A traffic-light for example normally serves as a norm-formulation."
  - "The distinction between norm and norm-formulation is reminiscent of the distinction between proposition and sentence."
  - §6（WebFetch 摘述）：未來式句子 "You will be leaving the room" 可以與 "Leave the room"、"You ought to leave the room" 同義，也就是同一規範可以有多種表述。
- **與本研究的關係**：數條文、經文或句子，數到的是 norm-formulation，不是 norm。翻譯、重述與重複都會改變表述的數量，但不改變規範的數量（對應 Maimonides 第 9 原則，見第 3 節）。
- **限制**：von Wright 沒有發展兩者之間的映射程序。

**[T3] Alchourrón, Carlos E. & Bulygin, Eugenio. 1976. "On the Concept of Legal Order." *Crítica* 8(23): 3–23.** DOI 10.22201/iifs.18704905e.1976.186【V2】[Crítica](https://critica.filosoficas.unam.mx/index.php/critica/article/view/186)

- **摘要**（由 Javier Esquivel 撰寫；WebFetch 逐字）：
  - "'system' is understood to be a deductive system —a set of sentences which contains all its logical consequences—"
  - 論點 III："It is a system of norms."
  - 論點 IV："Its norms are created and derogated by acts of will."
- *Normative Systems*（1971）中「案例宇宙／解答」與「完備性」等概念，本次只見於二手描述【V3】，列在第 6 節。
- **與本研究的關係**（推論）：如果系統的同一性由後果集合 Cn(A) 決定，那麼「條數」只是基底 A 的寫法屬性，而 Cn(A) 本身是無限的，所以計數不良定義。另一方面，「相對於一個固定案例宇宙的完備性」是一個不依賴個體化的覆蓋度概念（見 4.1、4.2 D3）。

**[T4] Kelsen 的「完整法律規範」與 Hart 對化約為單一形式的批評**：本輪未讀到一手文本或可靠的二手文本【V3】，列在第 6 節。

#### Inferences（我的推論）

- **四類個體化判準**：
  - (a) 文本／物理判準：條、節、經文，也就是 Bentham 所說的 "statute"。
  - (b) 邏輯完整性判準：Kelsen 式，條件加制裁才算一條完整規範。
  - (c) 實用／解釋判準：Raz 的判準。
  - (d) 語意等價判準：von Wright 的「不同表述、同一規範」，以及 A&B 以後果集合判定同一性。
- **Maimonides 十四原則已觸及 (a)(b)(d)**（見第 3 節）：
  - 第 9 原則「不按出現次數計」對應 norm 與 formulation 的區分。
  - 第 14 原則「制裁按類型計」對應制裁的地位問題。
  - 第 1、2 原則對應語料邊界，以及基底 A 與推導閉包 Cn(A) 的區分。
- **對 Conditional Norm 的意涵**：除了 schema 本身，還必須另訂一份可版本化的「個體化政策」。政策至少要明示：例外是否併入主規範、制裁是否獨立成規範、推得的規範是否計入。這些應當作實驗變因，並做敏感度分析。

#### Gaps

- Raz 書中的 limiting／guiding requirements 全文、Kelsen 原文、Hart 原文都沒有讀到（第 6 節）。

---

### 2.2 條文（provision）與規範（norm）：法律資訊學與 Institutional Grammar（Key Q1 續）

#### Takeaway

工程標準與編碼方法都把「文本單位」和「規範單位」分開處理，並承認兩者是 N:M 對應、而且同一條文可有多種詮釋。同一方法家族的不同版本，切分規則也不一致。所以「陳述數」取決於方法。

#### Cited Findings

**[L1] LegalRuleML Core Specification Version 1.0. OASIS Standard, 30 August 2021. Edited by Monica Palmirani, Guido Governatori, Tara Athan, Harold Boley, Adrian Paschke, and Adam Wyner.**【V1】[OASIS PDF](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/legalruleml-core-spec-v1.0.pdf)

- **N:M 對應**（pdftotext 逐字）："LegalRuleML includes a mechanism, based on IRI, that allows many to many (N:M) relationships among the rules and the textual provisions: multiple rules are embedded in the same provision, several provisions contribute to the same rule."
- **定義**：
  - "Legal Norm: a binding directive from a Legal Authority to addressees (i.e. Bearers or Auxiliary Parties)."
  - "Legal Rule: a formal representation of a Legal Norm."
  - "Isomorphism: a relationship between a set of Legal Rules with a set of Legal Sources such that the origin of the Legal Rules is tied to the Legal Sources."
- **需求 R4（同構）**："there should be a one-to-one correspondence between collections of rules in the formal model and the units of (controlled) natural language text that express the rules in the original legal sources, such as sections of legislation"。注意：這是「規則集合」對「文本單位」，不是單條對單條。
- **顆粒度**："The mechanism must support a fine granularity (rules, fragments of rules, atoms, fragments of atoms connected with provisions, fragments of provisions, letters, numbers, paragraphs, sentences, and word)"
- **替代詮釋**：`<lrml:Alternatives>` 用來記錄 "mutually incompatible formalizations of the same legal source"。規格中的範例是同一條產假給付條文的兩種時間解釋。
- **與本研究的關係**：可以直接借來設計 Conditional Norm 的出處欄位（N:M 連結加替代詮釋）。它也說明「一條文等於一條規範」的假設在工程上早已被放棄。
- **限制**：規格不提供計數規則；同構是維護目標，不是個體化理論。

**[L2] Frantz, Christopher K. & Siddiki, Saba N. *Institutional Grammar 2.0 Codebook*, Version 1.4 (20 Oct 2024). arXiv:2008.08937v5.**【V1】[arXiv](https://arxiv.org/abs/2008.08937)

- **原子陳述的定義**（pdftotext 逐字）："an atomic institutional statement is a statement of regulative or constitutive kind that contains the corresponding necessary components, alongside potential optional components other than the Or else, and in which none of the components contains multiple values (component-level combinations) or is otherwise nested"
- **例子**："Organic farmers must commit to organic farming standards" 是原子陳述。加上 "and accommodate regular reviews of their practices" 之後，它就 "is not atomic in kind"，要經 horizontal nesting 拆成兩個以 [AND] 連結的原子陳述。
- **三個表達力層級**（IG Core／IG Extended／IG Logico）："the level of granularity with which components are parsed differs across levels."
- **必要成分**：規制性陳述（regulative statement）必須有 Attributes、Aim、Context；Object、Deontic、Or else 屬於 "sufficient components"，可以隱含。
- **自承的信度問題**："Where a specific preference for regulative or constitutive forms exists based on analytical preferences, this poses challenges to coding reliability"
- **與本研究的關係**：IG 2.0 是最接近 Conditional Norm 的成熟編碼法。對應關係是：Attribute＝誰、Deontic＝must/may、Aim/Object＝做什麼、Context＝條件、Or else＝制裁。IG 2.0 明確收入構成性陳述（constitutive statement，例如定義與授權），這類陳述不是行為規範，只收條件式行為規範的 schema 會漏掉它們。
- **限制**：為政策文本設計；codebook 本身不提供信度數據。

**[L3] Brady, U., Basurto, X., Bennett, A., Carter, D. P., Hanlon, J., Heikkila, T., Lien, A., Miller Chonaiew, S., et al. 2018. *Institutional Analysis of Rules-In-Form Coding Guidelines*. CBIE Working Paper #CBIE-2018-006, Arizona State University（Version 1.0, May 14, 2018）.**【V1】[ASU PDF](https://globalfutures.asu.edu/cbie/wp-content/uploads/sites/25/2023/11/CBIE_WP_2018-006-1.pdf)

- **切分程序**：先以章、節、款等 "outline indicators" 為初始單元，再依句子細分。指引也承認："In some instances, a single rule, norm, or strategy may span outline indicators."
- **與 IG 2.0 不一致之處**（pdftotext 逐字）：
  - "If there are two attributes for which all other fields are identical, including the Deontic, aIm, Condition, etc., then the statement does not need to be divided up into multiples statements."
  - 對多個 aIm："If you have multiple aIms in a statement assigned to one attribute, the definitions of which are unambiguous and well understood, than the statement does not need to be broken up."
- **信度慣例**（pdftotext 逐字）：
  - "Preferably 20% of the coded statements should be subject to intercoder reliability testing. At this time, coder agreement is generally assessed through simple percent agreement."
  - "...generally intercoder agreement ≤85% is evidence of low coder agreement..."
  - "Basurto et al. (2010) and Siddiki, et al. (2011) set acceptable intercoder agreement at ≥80%."
  - "...applying a different statistic, such as Krippendorff or Cohen's kappa is difficult and may not be appropriate."
- **作者間分歧與未成熟之處**：
  - "there exists some disagreement among the authors of these coding guidelines as to whether 'What' conditions sufficiently meet the conceptual definition of a condition."
  - "the constitutive syntax coding methods may require further development to attain satisfactory reliability."
- **適用範圍**：這些方法 "were not developed for application to unwritten institutions (aka rules-in-use)"，並指向 Watkins & Westphal (2016) "People Don't Talk in Institutional Statements"。
- **與本研究的關係**（推論）：
  - 同一句 "Producers and handlers must keep records" 在 2018 年指引下記為 1 個陳述，在 IG 2.0 的原子層級是 2 個。同一方法家族的陳述數就可以差一倍。
  - IG 文獻常見的「≥80% 一致」是單元切好之後的成分編碼一致度，而且沒有校正機率一致。它不能代替單元化（切分）信度。
- **限制**：這是工作論文；信度門檻是慣例，不是實證結果。

**[L4] Siddiki, S., Weible, C. M., Basurto, X. & Calanni, J. 2011. "Dissecting Policy Designs: An Application of the Institutional Grammar Tool." *Policy Studies Journal* 39(1): 79–103.** DOI 10.1111/j.1541-0072.2010.00397.x【V1：作者手稿版】[IUPUI ScholarWorks](https://scholarworks.indianapolis.iu.edu/items/b428dcad-58c9-4c34-bff8-04146cc817cd)

- 手稿列出八步驟編碼程序。
  - 第 7 步："Subdivide all sentence-based units of observation that have more than one rule, norm, or strategy into separate units"
  - 第 8 步要求 "at least an eighty percent inter-coder reliability criteria"。
- **術語陷阱**："a rule has all components, a norm has ADIC components, and strategy has AIC components"。IG 的「norm」指沒有制裁（Or else）的陳述，和法理學的 norm 不是同一個意思。本研究使用 IG 時必須改名，避免混淆。
- 我讀到的手稿版沒有報告實際一致度數字，只說相關分析 "will also be conducted"。正式版是否有報告沒有查核（第 6 節）。

#### Inferences

- 「規範」的計數單位至少有三層候選：
  - 文本單位：條、節、經文。
  - 陳述單位：IG 陳述，依版本而異。
  - 邏輯單位：原子陳述，或 LegalRuleML 的 rule。
- 三者之間是 N:M 關係。任何計數都必須先宣告用哪一層，並報告在不同層之間換算時的不穩定度。

#### Gaps

- 沒有找到以「條文數 vs 形式化規則數」報告實證比率的研究（DAPRECO 的數字未核，見第 6 節）。

---

### 2.3 單元化與編碼信度（Key Q3）

#### Takeaway

內容分析方法論把「切分單元」視為需要單獨檢驗信度的步驟。目前最成熟的大型比較資料庫（CCP）刻意不數條文，而是用固定問卷做特徵有無編碼，並把編碼者之間的不一致當作文本「可解讀性」的測量。

#### Cited Findings

**[U1] Krippendorff, Klaus. "Replacement of Section 12.4 [Agreement when Unitizing and Coding Finite Continua]" for *Content Analysis: An Introduction to Its Methodology*, 3rd ed. (Sage, 2013). Posted 2014-04-12, revised 2015-09-23.**【V1】[UPenn ASC PDF](https://www.asc.upenn.edu/sites/default/files/2021-03/Replacement%20of%20section%2012.4%20on%20unitizing%20a%20continuum%20of%20Content%20Analysis%2C%203rd%20ed..pdf)

- **重點**（pdftotext 逐字）：
  - "Pages of books, 30-second intervals of conversations, scenes in film, or the first 100 words of articles are easily separable and countable, give the researcher the impression of objectivity, but can also create meaningless data."
  - "without testing the reliability of emerging unitizations, inferences drawn from them stand on epistemologically shaky ground."
  - 他評 Guetzkow (1950)："his coefficient measures the extent to which two observers disagree on the number of units they identify, not on whether units are of the same kind, leaving open the question of what the coders actually counted."
  - 單元化三步驟："First, partitioning that continuum into mutually exclusive segments, second identifying among them the units of analysis ..., and third, categorizing or valuing these units."
- 他撤回了第 3 版首刷中提出的簡化係數（法國團隊測試發現 "an undesirable insensitivity"），改提 UD 與 uD 系列係數。
- **與本研究的關係**：兩人都數出「613 條」，不代表兩人切出的是同一組 613 條；計數一致不等於單元一致。本研究若要報告條數，至少要同時報告單元化 α。
- **限制**：係數計算複雜。它處理線性連續文本，對散見各處的例外如何合併成一個單元，支援有限。

**[U2] Krippendorff, K., Mathet, Y., Bouvry, S. & Widlöcher, A. 2016. "On the reliability of unitizing textual continua: Further developments." *Quality & Quantity* 50(6): 2347–2364.** DOI 10.1007/s11135-015-0266-1【V2】[IDEAS](https://ideas.repec.org/a/spr/qualqt/v50y2016i6d10.1007_s11135-015-0266-1.html)

- 摘要指出，原定義在超過兩位編碼者時 "turned out to behave not as expected"。論文因此擴展為四個係數，並提供計算軟體。

**[U3] Melton, James, Zachary Elkins, Tom Ginsburg & Kalev Leetaru. 2013. "On the Interpretability of Law: Lessons from the Decoding of National Constitutions." *British Journal of Political Science* 43(2): 399–423.** DOI 10.1017/S0007123412000361

- 正式版：【V2】摘要 [Cambridge](https://www.cambridge.org/core/journals/british-journal-of-political-science/article/on-the-interpretability-of-law-lessons-from-the-decoding-of-national-constitutions/DFDE88751DE32BBBE50AA935EE1AC265)
- 2010 年會議工作論文版：【V1】[UT Austin PDF](https://law.utexas.edu/conferences/measuring/The%20Papers/ruleoflawconf.melkinsburgtaru%20texas%20march%2020.pdf)
- **正式版摘要**（WebFetch 逐字）："Surprisingly, however, the most important determinants of variance are not contextual (for example, era, language or culture), but textual."
- **工作論文**（pdftotext 逐字；數字可能與正式版不同）：
  - 設計："Constitutions are coded (at least) twice by separate coders after which the codings are reconciled by a third person"；"the survey instrument includes 669 questions"；"In total, 96 individuals have worked with us as coders, and of this group, 14 have become reconcilers"；樣本 "includes full information on 420 of the 867 constitutional systems"。
  - 題型：先以 "root" 題確認某主題的條款是否存在，再接分支題。"Some questions are highly consensual across coders with almost no disagreement, while others exhibited levels of agreement as low as 20%"。
  - 前提："We begin with the assumption that there is some determinate answer to each of our survey questions"，例如 "Does the constitution provide for the right to free speech?"。這是特徵有無題，不是數條文。
  - 翻譯："The reliability of interpretations of constitutions from countries with English as one of their official languages was, on average, 1.3 points higher than that of the constitutions that were read in translation."。區域虛擬變數、普通法／大陸法虛擬變數都不顯著。
  - 範圍效應："constitutions that include the largest number of provisions exhibit reliability scores more than nine points lower – an effect the size of almost two standard deviations in the dependent variable"。
  - 可讀性："the Flesch readability index shows a non-significant effect of a full 22 points"。
  - 編碼經驗："reliability of coders improves with each constitution that they code (an increase of .08 per coding ...)"。
- **與本研究的關係**：
  - 示範了「不數條文、只問特徵有無」可以在 400 多部憲法、跨語言、跨兩百年的資料上運作。
  - 翻譯對有無編碼影響小，文本範圍與寫法影響大。
  - 把編碼不一致轉化為「可解讀性」指標，可以作為「複雜度」的另一種操作化（見 4.3）。
- **限制**：
  - 編碼者主要是美國的學生，而且主要讀英譯本。
  - 信度是「編碼者 vs 調和者」的加權一致度，不是 Krippendorff α。
  - 樣本全是國家憲法，屬同一文類；外推到經典或指南沒有經過檢驗。

**[U4] Constitute Project, "Constitutional Indices"（CCP 指數說明頁）.**【V1】[constituteproject.org](https://constituteproject.org/content/indices_data?lang=en)

- **Scope**："measures the percentage of 70* major topics"。出自 Elkins, Ginsburg & Melton 2009, *The Endurance of National Constitutions*, Table A.2。
- **Length**："the total number of words in the constitution"，以 Microsoft Word 計算。
- **Detail**："the average number of words per topic in the constitution"。
- **Number of Rights**：計算一部憲法包含多少項權利，清單為 "a set of 117** different rights"。
- **加總型特徵指數**：Executive Power（0–7）、Judicial Independence（0–6）等，都是若干二元特徵的加總。
- **與本研究的關係**：Scope 是「固定分類上的覆蓋度」的現成先例。Detail 是「每主題字數」型的密度，但字數會隨語言而變（推論）。
- **限制**：70 個主題以國家憲法為母體選出，不能直接套用到宗教或倫理文本。Scope 也不區分條款的深淺。

**[U5] Jobin, Anna, Marcello Ienca & Effy Vayena. 2019. "The global landscape of AI ethics guidelines." *Nature Machine Intelligence* 1（已發表版本的卷期頁碼與 DOI 未於本次查核）. 預印本："Artificial Intelligence: the global landscape of ethics guidelines", arXiv:1906.11668.**【V1：預印本】[arXiv](https://arxiv.org/abs/1906.11668)

- **方法**（pdftotext 逐字）：
  - "Content analysis of the 84 sources was independently conducted by two researchers in two cycles of manual coding and one cycle of code mapping"
  - "one researcher exhaustively tagged all relevant text through inductive coding attributing a total of 3457 codes, out of which 1180 were subsequently discovered to pertain to ethical principles"
  - "Thirteen ethical categories emerging from code mapping, two of which were merged with others"
  - 一致性靠 "deliberative mutual adjustment" 與 "reflective equilibrium" 確認，沒有報告任何量化信度係數。
- **語言**：收錄英、德、法、義、希臘語文件，並自承 "A language bias may have skewed our corpus towards English results."
- **結果**：以「出現在幾份文件中」呈現，例如 Transparency 73/84、Justice & fairness 68/84、Solidarity 6/84。但作者也同時指出 "significant semantic and conceptual divergences in both how the eleven ethical principles are interpreted and the specific recommendations or areas of concern derived from each"。
- **與本研究的關係**：AI 倫理後設分析用的正是「原則有無」的覆蓋編碼。它的自述說明：同一個標籤底下可以有很大的實質分歧，有無編碼可以比較，但會把分歧掩蓋掉。
- **限制**：類別數由 13 合併成 11 是研究者的決定。類別顆粒度一改，「覆蓋」結果就跟著改。

**[U6] Fjeld, Jessica & Adam Nagy（頁面只列此二人；完整作者名單未核）. 2020. *Principled Artificial Intelligence: Mapping Consensus in Ethical and Rights-based Approaches to Principles for AI*. Berkman Klein Center. SSRN 3518482.**【V2】[Berkman Klein Center](https://cyber.harvard.edu/publication/2020/principled-ai)

- 頁面寫明比較了 "thirty-six prominent AI principles documents side-by-side"，涵蓋 "forty-seven individual principles"，歸為 "eight key thematic trends"。
- 頁面沒有說明編碼程序或信度。

#### Inferences

- 在本次取得的證據中，問卷式的「特徵有無」設計（CCP、AI 倫理後設分析）是唯一在跨語言大樣本上系統運作過的作法。但只有 CCP 系統性地量化並解釋了編碼不一致。
- IG 研究常用的「≥80% 百分比一致」與 Krippendorff 所要求的單元化信度是兩回事。前者不能證明切分可重複。

#### Gaps

- 沒有找到 IG 研究直接報告「陳述切分」信度係數的已發表數據。
- Fjeld 等人的編碼方法沒有讀到。

---

### 2.4 測量效度與跨脈絡可比性（Key Q4）

#### Takeaway

比較政治、比較法、跨文化心理學三條傳統得到同一個要求：先定義與脈絡無關的比較基準（系統化概念、功能、潛在構念），再用證據檢驗等值性。不能假設同名的類別、或同樣的字數，在不同系統裡代表同一件事。

#### Cited Findings

**[M1] Adcock, Robert & David Collier. 2001. "Measurement Validity: A Shared Standard for Qualitative and Quantitative Research." *American Political Science Review* 95(3): 529–546.** DOI 10.1017/S0003055401003100【V2】[Cambridge](https://www.cambridge.org/core/journals/american-political-science-review/article/measurement-validity-a-shared-standard-for-qualitative-and-quantitative-research/91C7A9800DB26A76EBBABC5889A50C8B)

- **摘要**（WebFetch 逐字片段）："Second, we underscore the need to draw a clear distinction between measurement issues and disputes about concepts."
- 摘要的其餘主題（WebFetch 摘述）：
  - 建立質化與量化研究共用的效度框架。
  - 更重視脈絡、在一般性與效度之間取得平衡的測量策略。
  - 把眾多「效度類型」整理成三種主要的驗證類型。
- **與本研究的關係**：「什麼是一條規範」屬於概念爭議，「怎麼數」屬於測量問題，兩者必須分開處理。這也支持「脈絡特定指標」：不同傳統可以用不同指標測同一個系統化概念。
- **限制**：只讀了摘要，全文細節未核。

**[M2] Michaels, Ralf. 2006. "The Functional Method of Comparative Law." In M. Reimann & R. Zimmermann (eds.), *The Oxford Handbook of Comparative Law*, pp. 339–382. Oxford UP.** DOI 10.1093/oxfordhb/9780199296064.013.0011【V1】[Oxford Handbooks Online 列印本（UZH 託管）](https://www.ius.uzh.ch/dam/jcr:a7e93134-bd18-47e8-8e37-c2526e03bbc9/Michaels-oxfordhb-9780199296064-e-011.pdf)

- **重點**（pdftotext 逐字）：
  - "'the functional method' is a triple misnomer. First, there is not one ('the') functional method, but many."
  - "function itself serves as tertium comparationis. Institutions, both legal and non-legal, even doctrinally different ones, are comparable if they are functionally equivalent"
  - "Comparison traditionally requires an invariant element. ... in reality, as long as institutions are non-universal, only problems can play the role of a constant."
  - 社會需求清單的兩個陷阱：清單可能 "too abstract for meaningful comparative law"，或者 "problems are contingent on specific societal structures and thus no longer universal"。
  - 他轉述 Zweigert 的 praesumptio similitudinis：找不到功能等價物時，比較者應 "check again whether the terms in which he posed his original question were indeed purely functional, and whether he has spread the net of his researches quite wide enough"（引自 Zweigert & Kötz, *Introduction to Comparative Law*, p. 40）。
  - "when the comparatist uses one function as his tertium comparationis, he deliberately leaves other functions out of his view"
  - "In so far as functional equivalence means similarity regarding one function, the presumption is tautological"
  - "Functionalism leads to comparability of institutions that can thereby maintain their difference even in the comparison. It neither presumes, nor does it lead to, similarity."
- **與本研究的關係**：功能分類（例如殺人、繼承、性行為管制、飲食）可以當作覆蓋度的 tertium comparationis，但有三個限制：
  - 一次只能比一個功能。
  - 清單本身可能過度抽象，或帶有特定社會結構的預設。
  - 不能把「涵蓋同一功能」讀成「規範相似」。
- **限制**：討論的是法律制度比較，不是規範計數，也沒有提供操作程序。

**[M3] Iurino, Kathryn & Gerard Saucier. 2020. "Testing Measurement Invariance of the Moral Foundations Questionnaire Across 27 Countries." *Assessment* 27(2): 365–372.** DOI 10.1177/1073191118817916【V1】[作者 PDF](https://darkwing.uoregon.edu/~gsaucier/SaucierIurino2020MoralFoundationsCrossCulturalMeasurementNonInvariance.pdf)

- **摘要**（pdftotext 逐字）："We find that it is difficult to specify Moral Foundations Questionnaire items in a quantitative five-factor model that will converge nonproblematically across a wide variety of populations."
- **Table 4**（Set-2 國家，N = 1,906）：

  | 等值層級 | CFI | RMSEA | SRMR |
  |---|---|---|---|
  | Configural | .870 | .065 | .065 |
  | Factorial | .819 | .072 | .131 |
  | Scalar | .621 | .100 | .161 |
  | Full | .492 | .111 | .215 |

- 作者寫道 "we were not able to replicate Graham et al.'s (2011) results"，並說非正定矩陣 "indicates overextraction (five factors overly highly correlated, too many factors for the data)"。
- **與本研究的關係**：連專為跨文化比較設計的道德問卷，其「類別數」與平均分數都沒有通過跨國等值檢驗。因此，跨傳統比較道德類別的覆蓋或強度之前，必須先檢驗等值性。
- **限制**：用的是短版 MFQ；把它類比到文本編碼是我的推論。

**[M4] Atari, M., Haidt, J., Graham, J., Koleva, S., Stevens, S. T. & Dehghani, M. 2023. "Morality Beyond the WEIRD: How the Nomological Network of Morality Varies Across Cultures." *Journal of Personality and Social Psychology*（125(5): 1157–1188，卷頁取自搜尋摘要）.** DOI 10.1037/pspp0000470【V1：摘要與方法段落，作者稿】[NSF PAR](https://par.nsf.gov/servlets/purl/10531651)

- 用 25 個族群的資料建構 MFQ-2，並主張 "equality and proportionality are distinct moral foundations"，基礎數由五個變成六個。
- 用 alignment 方法處理近似等值，採用 25% 非等值作為可接受門檻（文中歸於 Muthén 與 Asparouhov）。
- 文中回顧 Iurino & Saucier (2020) 與 Atari, Graham & Dehghani (2020) 報告的非等值結果。
- **與本研究的關係**：類別系統（有幾個「基礎」）本身會在遇到跨文化資料後被修訂。這和「有幾條規範」是同構的問題。
- **限制**：Table 6 的非等值比例沒有讀到。

**[M5] Laufer, Heinz. 1987. "Der überregelte Staat." *Aus Politik und Zeitgeschichte*（APuZ）15/1987.**【V1】[bpb](https://www.bpb.de/shop/zeitschriften/apuz/archiv/534077/der-ueberregelte-staat/)

- 文中區分三個常被混稱為「密度」的概念（WebFetch 逐字）：
  - "Regelungsbesatz (= Zunahme der Menge gültiger Rechtsnormen)"：有效規範的數量增加。
  - Regelungsdichte：「bisher ungeregelte Lebensbereiche werden rechtlich geregelt」，即被法律規範的生活領域增加。
  - Regelungstiefe：「die Normierung wird immer detaillierter und spezieller」，即規範越來越細。
- 他也說 "Der Maßstab für Überregelung sind die Folgen"，並說所需的法律量 "läßt sich wahrscheinlich abstrakt gar nicht mit letzter Sicherheit festlegen"。
- **與本研究的關係**：這三分法正好對應本研究的 count（數量）、coverage（覆蓋）、depth（細緻度）。建議直接借用為術語規範。
- **限制**：1987 年的政論性文章，用條文、頁數、字數當指標，沒有正式量表。

**[M6] Sartori, Giovanni. 1970. "Concept Misformation in Comparative Politics." *APSR* 64(4): 1033–1053.** DOI 10.2307/1958356【V3】

- 抽象階梯（ladder of abstraction）與概念延伸（conceptual stretching）。二手摘要稱，被延伸的概念 "cover more by saying less"（p. 1041，轉引）。原文未讀，列在第 6 節。

#### Inferences

- 跨文化心理學的等值層級可以類比到文本比較：
  - configural：兩個系統能不能用同一個分類結構描述。
  - metric：同一類別在兩個系統中的權重能不能比較。
  - scalar：計數或比例能不能直接相減。
- 證據顯示，連問卷都常只到 configural 層級。文本計數不會自動達到 scalar 層級。

#### Gaps

- Sartori 原文、Adcock & Collier 全文、Zweigert & Kötz 原書都沒有直接讀。

---

### 2.5 法律複雜度、管制計量及其批評（Key Q4 續）

#### Takeaway

結構、語言、引用網絡類的「法律複雜度」指標，在單一法域內做縱向描述是有用的；跨法域時，主要反映的是立法起草風格。以義務詞計數的 RegData，在它自己的原生法域裡就已經有實證反例。

#### Cited Findings

**[C1] Coupette, Corinna, Janis Beckedorf, Dirk Hartung, Michael Bommarito & Daniel Martin Katz. 2021. "Measuring Law Over Time: A Network Analytical Framework with an Application to Statutes and Regulations in the United States and Germany." *Frontiers in Physics* 9: 658463.** DOI 10.3389/fphy.2021.658463【V1】[Frontiers PDF](https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2021.658463/pdf)

- **重點**（pdftotext 逐字）：
  - 起草風格："rule-making agents in the United States and Germany favor different mechanisms to handle the token growth of their statutory corpora: Americans like adding hierarchical structure, while Germans prefer adding references"
  - 個案："Both statutes have similar degrees of structure at the section level and above, but the DFA contains ten to fifteen times the amount of items below section level, indicating a vastly more granular hierarchical organization."（DFA 指美國 Dodd-Frank Act，STA 是與它比較的德國法律）
  - 自承："Our model is deliberately document type and country agnostic"。但對設計選擇（例如不同文件類型的 token 是否同權）作者也說 "it is difficult to assess whether the modified method would be superior"，並且 "The results we report are mostly descriptive"。
- **與本研究的關係**（推論）：同一套指標下，美國法偏向多層級、德國法偏向多引用。結構深度或引用密度的跨國差異，首先反映的是起草慣例，而不是規範內容的複雜度。
- **限制**：只比較兩國；兩國都是現代成文法體系，和宗教文本的差距更大。

**[C2] Al-Ubaydli, Omar & Patrick A. McLaughlin. 2017. "RegData: A numerical database on industry-specific regulations for all United States industries and federal regulations, 1997–2012." *Regulation & Governance* 11(1): 109–123.** DOI 10.1111/rego.12107【V2】[EconPapers](https://econpapers.repec.org/RePEc:wly:reggov:v:11:y:2017:i:1:p:109-123)

- 摘要（WebFetch 逐字）："We created this database using text analysis to count binding constraints in the wording of regulations, as codified in the Code of Federal Regulations"。作者以已知的管制增減事件做驗證。

**[C3] Short, Jodi L. 2018. "Cutting Through the Rhetoric of Cutting Red Tape." *The Regulatory Review*, July 31, 2018.**【V1】[The Regulatory Review](https://www.theregreview.org/2018/07/31/short-cutting-rhetoric-cutting-red-tape/)

- 批評要點（WebFetch 逐字）：
  - "Regulation counts do not account for variation in the weight of regulations."
  - "They double-count—and triple-count, and so on—many regulatory requirements."
  - "they count subtractions from regulatory costs and burdens as additions to regulatory costs and burdens."
  - "they count outright benefits to regulated entities as costs and burdens on them."
- 她也指出，約束政府自身的規定被算成受管制者的負擔。
- **限制**：評論文章，不是實證研究。

**[C4] Simkovic, Michael & Miao Ben Zhang. 2019. "Measuring Regulation." Working paper（June 2019），NBER conference paper.**【V1】[NBER PDF](https://conference.nber.org/conf_papers/f125600/f125600.pdf)

- **重點**（pdftotext 逐字）：
  - "more words do not always translate into more stringent regulation, and there are many sources of regulation that are not reflected in the selected texts."
  - "the RegData measure struggles to identify deregulation"
  - 2005 年 EPAct 之後："the RegData regulation measure based on counting restrictive words of the CFR does not detect the decline in regulation for oil and gas extraction"，反而顯示上升。
  - Dodd-Frank 之後保險業的劇增："can be due to RegData's inclusion of regulations that are ineffective due to court rulings and concessions made by regulators"。
- **與本研究的關係**（推論）：義務詞計數在它原生的語言與法域中，就分不出「加管制」與「減管制」，因為放寬管制的條文本身也含 shall/must。跨語言、跨文類只會更糟。
- **限制**：工作論文；它的替代指標（法遵人力支出）不適用於宗教或倫理系統。

**[C5] Tricoci, P., et al. 2009. "Scientific evidence underlying the ACC/AHA clinical practice guidelines." *JAMA*（卷頁未核）.** DOI 10.1001/jama.2009.205（DOI 取自搜尋摘要）【V2】[Duke Scholars 摘要頁](https://scholars.duke.edu/publication/763387)

- 摘要（WebFetch 逐字）：
  - "Fifty-three guidelines on 22 topics, including a total of 7196 recommendations, were abstracted."
  - 有修訂過的指南："the number of recommendations increased from 1330 to 1973 (+48%)"。
  - 現行建議 "largely developed from lower levels of evidence or expert opinion"。
- **與本研究的關係**（推論）：健康指南的計數單位是作者自己編號的 recommendation，屬於作者個體化，可以在同一指南家族內縱向比較。宗教傳統的計數單位多由後世詮釋者個體化，兩者不同質。

**[C6] Katz & Bommarito 2014（*Artificial Intelligence and Law* 22）、Ruhl & Katz 2015（*Iowa Law Review* 101: 191）**【V3】

- 只見於搜尋摘要；SSRN 回傳 403，未讀。列在第 6 節。

#### Inferences

- 結構、語言、詞彙計數，在「同一法域、同一語言、同一起草傳統」內可以做時間序列。跨系統時，無法區分內容差異與起草慣例差異。

#### Gaps

- Katz & Bommarito 2014 原文未讀。
- 沒有找到專門批評其跨國適用性的已發表文獻。

---

## 3. 各傳統的計數爭議

#### Takeaway

每個傳統內部都承認，數字是在某個抽象層級上的約定，而且常同時保留好幾個層級。連「文本單位」本身（經文、學處）都會因傳統而異。

### 主表

| 傳統 | 常見數字 | 不同算法 | 造成差異的原因（個體化維度） | 來源與證據等級 |
|---|---|---|---|---|
| 猶太教：613 誡（Taryag） | 613；其中禁令 365 條，正面誡命 248 條（613−365=248，算術一致） | ① 同一段經文中，R. Simlai 依次把 613 誡「建立於」11 條（大衛，詩 15）、6 條（以賽亞）、3 條（彌迦）、2 條（以賽亞），最後是 1 條（先說阿摩司，因有異議改為哈巴谷「義人因信得生」）。<br>② Halakhot Gedolot 把拉比誡命（光明節燈、讀以斯帖記）算進 613；Maimonides 第 1 原則把它們排除。<br>③ Naḥmanides、SeMaG、SeMaK 各自刪改 Maimonides 的清單。 | 語料邊界與權威層級（Torah 與拉比法）；推導閉包（由十三釋經法推得的不計）；概括性誡命不計；重複出現不重計（表述 vs 規範）；複合行為不拆開；制裁按類型計，Maimonides 說若按每種違犯計，正面誡命會超過 400 條（第 14 原則） | Makkot 23b–24a（Sefaria）【V1】；Sefer HaMitzvot 第 1、14 原則（Sefaria）【V1】；Chabad 改寫版十四原則【V1】；JE 1906【V1】；248 這個數字另見 JE 搜尋摘要【V3】 |
| 挪亞律（Noahide laws） | 7 | Ulla 說挪亞後裔「接受了 30 條誡命」（Chullin 92a） | 顆粒度與層級：標題級 vs 細目級 | Sanhedrin 56a【V1】；Chullin 92a【V1】 |
| 十誡 | 10 | 天主教與路德宗依 Augustine：合併「不可有別神」與「不可造像」，把貪戀拆成兩條。英國與瑞士新教依 Philo、Josephus、Origen 的分法。CCC 說希臘教父的分法見於東正教與改革宗。猶太傳統以「我是耶和華你的神」為第一「言」【V3】。 | 經文本身沒有編號；分歧集中在「第一條崇拜誡命」的範圍 | CCC 2066、2056（USCCB）【V1】；Catholic Encyclopedia 1908【V1】；猶太分法【V3】 |
| 天主教：教會誡命與教會法典 | 教會誡命 5 條（CCC 2041–2043）；教會法典最後一條是 can. 1752 | 誡命之外另列「供應教會物質需要」的義務；歷史上誡命條數曾不同【V3】。法典的一條（canon）常含多個 §：vatican.va 第七卷 can. 1732–1752 共 21 條，其中 8 條有多個 §（WebFetch 計數）。 | 層級不同：誡命是最低限度的摘要；法典大量是程序與組織性（構成性）規範 | CCC 2041–2043（vatican.va）【V1】；can. 1752（vatican.va）【V1】 |
| 上座部 Pātimokkha（比丘） | 227 | Parivāra 記為 220（不計 7 條 adhikaraṇasamatha，即滅諍法）；比丘尼 311（Wikipedia，無引註）或 304（Parivāra） | 是否把程序性的滅諍法算作「學處」 | Brahmali 2023【V1】；Wikipedia【V1，三級來源】 |
| 早期佛教 | 「150 餘學處」 | AN 3.86（另見 AN 3.84、3.87、3.88）："over a hundred and fifty training rules"；同一經又說它們「皆收攝於三學」 | 文本增長（sekhiya 後加）；同一傳統自行化約到不同層級 | AN 3.86（SuttaCentral）【V1】；Brahmali【V1】 |
| 各部派 Prātimokṣa | 大眾部 218 ～ 說一切有部 263；藏傳根本說一切有部比丘 253、比丘尼 364；法藏部 250（常見說法，未核） | sekhiya 條數：大眾部 66（Brahmali 引 Pachow；他處常見 67，未核）～說一切有部 113。各部派幾乎相同的 sekhiya 只有 28 條（若忽略只有一部缺少者則為 45 條）。 | 差異集中在地位最低的禮儀類（sekhiya），佛滅後仍可增補。分類本身也有爭議：Prasad 認為八類中只有五類是真正的「罪—懺」類；sekhiya 違犯無罰，只是「bad manners」；aniyata 不應獨立成類；adhikaraṇa-śamatha 是爭議處理程序。Bechert 則說分為「七組」。 | Bechert（Encyclopedia of Religion）【V1】；Brahmali（引 Pachow 1955）【V1】；Prasad 1972【V1】；Wikipedia（253／364）【V1，三級】；法藏部 250【V3】 |
| 伊斯蘭：法律經文（āyāt al-aḥkām） | 約 500 | 什葉派法學家普遍說 500，Muqātil b. Sulaymān 可能最早提出；《al-Kāfī》所載說法為四分之一或三分之一的經文涉及教法。Kamali 約 350、Hallaq 約 500、其他 150 或 200【V3】。 | 「哪些經文推得出法律」因法學家而異："a jurist deduces a ruling from a verse, but another jurist does not"。計數依附於詮釋，即推導閉包。 | WikiShia【V1，三級】；其他數字【V3】 |
| 伊斯蘭：大罪（kabāʾir） | 7（「七大毀滅性罪」聖訓）；al-Dhahabī 約 70；al-Haytamī 數百 | 版本與定義不同：聖訓的列舉是示例而非窮舉；後世以「有今世固定刑罰，或有後世火獄威脅」等判準擴充 | 列舉的地位（示例 vs 窮舉）；判準寬嚴不同 | Ibn Kathir 對 Q 4:31 的註（七罪聖訓）【V1】；al-Dhahabī 70（版本有 70／76）、al-Haytamī 461／467／476【V3，互相矛盾】 |
| 《古蘭經》經文總數（文本單元本身） | 6236（現行通行本，Kufan 系統） | 誦讀伊瑪目的傳述：Medinan 6217（另有 6214、6210）、Meccan 6219、Basran 6205、Damascene 6220。聖門弟子：Ibn Masʿūd 6218、Ubayy 6210、Ibn ʿAbbās 6216。 | 同一文本、不同的計節（斷節）傳統。注意：該文英文摘要把 Medinan 誤植為 6127，土耳其文正文是 6217。 | Öge & Üren 2021【V1】；JIQSA 2019 七系統比較【V2】 |
| 耆那教在家眾戒 | 12 戒（5 小戒＋3 德戒＋4 學戒），每戒 5 項 aticāra | 各 śrāvakācāra 作者的清單不同（Williams 1963 的綜述） | 未核 | Williams 1963【V3】 |
| 道教功過格 | 未核 | — | — | 未驗證（第 6 節） |
| 對照：AI 倫理指南 | 11 項原則（84 份文件）；另一研究 47 項原則、8 個主題（36 份文件） | Jobin 等把 13 類合併為 11 類 | 研究者的類別合併決定 | Jobin 2019【V1】；Fjeld 2020【V2】 |
| 對照：臨床指南（ACC/AHA） | 7196 條建議（53 份指南） | 修訂後由 1330 條增為 1973 條 | 作者自行編號；版本更替改變條數 | Tricoci 2009【V2】 |

### 表中關鍵原文

- **Makkot 23b–24a**（Sefaria；Koren-Steinsaltz 英譯；WebFetch 逐字）【V1】
  - [23b](https://www.sefaria.org/Makkot.23b)："There were 613 mitzvot stated to Moses in the Torah, consisting of 365 prohibitions"（工具在此截斷）。
  - 希伯來文："דָּרַשׁ רַבִּי שִׂמְלַאי: שֵׁשׁ מֵאוֹת וּשְׁלֹשׁ עֶשְׂרֵה מִצְוֹת נֶאֶמְרוּ לוֹ לְמֹשֶׁה"。
  - [24a](https://www.sefaria.org/Makkot.24a)："King David came and established the 613 mitzvot upon eleven mitzvot"；"Isaiah came and established the 613 mitzvot upon six"；"Micah came and established the 613 mitzvot upon three"；"Isaiah then established the 613 mitzvot upon two"；"Amos came and established the 613 mitzvot upon one"；最後改為 "Rather, say: Habakkuk came and established the 613 mitzvot upon one, as it is stated: 'But the righteous person shall live by his faith.'"
- **Sefer HaMitzvot，第 1 原則**（[Sefaria](https://www.sefaria.org/Sefer_HaMitzvot%2C_Shorashim.1)；WebFetch 逐字）【V1】
  - "That it is inappropriate to count rabbinic commandments in this category" ／「שאין ראוי למנות בכלל הזה המצות שהן מדרבנן」。
  - "many erred and counted the Chanukah light and the reading of the Megillah" ／「שטעו בו רבים ומנו נר חנוכה ומקרא מגילה」。
- **Sefer HaMitzvot，第 14 原則**（[Sefaria](https://www.sefaria.org/Sefer_HaMitzvot%2C_Shorashim.14)）【V1】
  - 標題（WebFetch 逐字）：「שאין ראוי למנות קיום (הגדרים) [העונשים] במצות עשה」／"That it is inappropriate to count the enactment of (fences) [punishments] among the positive commandments."
  - 正文（WebFetch 摘述）：每一「類」刑罰各算一條正面誡命，四種死刑算 4 條，鞭刑算 1 條；若按每種違犯分別計，會超過 400 條正面誡命，他不採這種算法。
- **十四原則清單**（[Chabad.org，Sefer Hamitzvot (Abridged and Adapted)](https://www.chabad.org/9799)；改寫版，WebFetch 逐字）【V1】
  - 1 "Do not count Rabbinic Commandments in this list."
  - 2 "Do not include laws which are derived from one of the Thirteen Principles of Torah Exegesis."
  - 3 "Do not count mitzvot which are not binding on all generations."
  - 4 "We do not include 'encompassing' directives in the count."
  - 5 "The reason for a mitzvah is not counted on its own."
  - 6 "A mitzvah that has both negative and positive components is counted as two."
  - 7 "The different applications of a mitzvah are not individually counted."
  - 8 "Do not count a negative statement amongst the prohibitions."
  - 9 "Do not count the number of times a commandment is mentioned in the Torah, only the act which is prohibited or commanded."
  - 10 "Do not count a preparatory act as an independent mitzvah."
  - 11 "If a mitzvah is comprised of a number of elements, do not count them separately."
  - 12 "When commanded to do a certain action, do not count each part of the action separately."
  - 13 "We do not count the amount of days a mitzvah is performed."
  - 14 "We do not count the punishment administered for each transgression."
- **Jewish Encyclopedia（1906），"Commandments, the 613"**（Kaufmann Kohler & Isaac Broydé）【V1】[JE](https://www.jewishencyclopedia.com/articles/4566-commandments-the-613)
  - 613 這個數 "is apparently based upon ancient tradition"。
  - 歸於 Simlai 的說法 "has been questioned by authorities such as Naḥmanides and Abraham ibn Ezra"（未說明理由）。
  - Halakhot Gedolot（Simeon Kayyara）"the first to undertake the task of identifying the commandments"；Kayyara 與詩人為湊滿 613 條，須加入 "many rabbinical laws"。
  - Naḥmanides 等人 "showed that Maimonides himself had not always been consistent"。
- **學術專論**：Ben-Menahem, Hanina. 2000. "Maimonides' fourteen roots: logical structure and conceptual analysis." *Jewish Law Annual* 13: 3–30.【V2】[HUJI CRIS](https://cris.huji.ac.il/en/publications/maimonides-fourteen-roots-logical-structure-and-conceptual-analys/)
- **CCC 2066**（WebFetch 逐字）【V1】[USCCB](https://www.usccb.org/catechism/pt3sect2)
  - "The division and numbering of the Commandments have varied in the course of history." "The present catechism follows the division of the Commandments established by St. Augustine, which has become traditional in the Catholic Church."
  - 也是路德宗信條所採的分法。
  - "The Greek Fathers worked out a slightly different division, which is found in the Orthodox Churches and Reformed communities."
  - CCC 2056：Decalogue 字面意思是 "ten words"。
- **CCC 2041–2043**（vatican.va；WebFetch 逐字）【V1】[vatican.va](https://www.vatican.va/archive/ENG0015/__P75.HTM)
  - "The precepts of the Church are set in the context of a moral life bound to and nourished by liturgical life."
  - 五條：
    - "You shall attend Mass on Sundays and holy days of obligation."
    - "You shall confess your sins at least once a year."
    - "You shall humbly receive your Creator in Holy Communion at least during the Easter season."
    - "You shall keep holy the holy days of obligation."
    - "You shall observe the prescribed days of fasting and abstinence."
  - 另加："The faithful also have the duty of providing for the material needs of the Church, each according to his abilities."
- **Catholic Encyclopedia（1908），"The Ten Commandments"**（J. Stapleton；WebFetch 逐字）【V1】[New Advent](https://www.newadvent.org/cathen/04153a.htm)
  - "There is no numerical division of the Commandments in the Books of Moses, but the injunctions are distinctly tenfold."
  - 分歧的原因 "due to a difference of opinion concerning the initial precept on Divine worship"。
  - 天主教分法 "based on the Hebrew text, was made by St. Augustine"，並為 Trent 大公會議採用；"It is followed also by the German Lutherans, except those of the school of Bucer."
  - 英國與瑞士新教則 "on the authority of Philo Judæus, Josephus, Origen, and others"。
- **Code of Canon Law, can. 1752**（WebFetch 逐字）【V1】[vatican.va Book VII](https://www.vatican.va/archive/cod-iuris-canonici/eng/documents/cic_lib7-cann1732-1752_en.html)："...and the salvation of souls, which must always be the supreme law in the Church, is to be kept before one's eyes."
- **Sanhedrin 56a**（WebFetch 逐字）【V1】[Sefaria](https://www.sefaria.org/Sanhedrin.56a)："The descendants of Noah, i.e., all of humanity, were commanded to observe seven mitzvot"
- **Chullin 92a**（WebFetch 逐字）【V1】[Sefaria](https://www.sefaria.org/Chullin.92a)："Ulla says: These are the thirty mitzvot that the descendants of Noah initially accepted upon themselves; but they fulfill only three of them."
- **AN 3.86**（Paṭhamasikkhāsutta；Sujato 英譯；WebFetch 逐字）【V1】[SuttaCentral](https://suttacentral.net/an3.86/en/sujato)
  - Pali："Sādhikamidaṁ, bhikkhave, diyaḍḍhasikkhāpadasataṁ anvaddhamāsaṁ uddesaṁ āgacchati, yattha attakāmā kulaputtā sikkhanti."
  - 英譯："Mendicants, each fortnight over a hundred and fifty training rules come up for recitation"
  - 同經又說："These are the three trainings that include them all."
- **Brahmali, "Introduction to the Suttavibhaṅga"**（SuttaCentral 論壇草稿，2023-09-24；WebFetch 逐字與摘述）【V1】[SuttaCentral Discourse](https://discourse.suttacentral.net/t/introduction-to-the-suttavibha-ga/30623)
  - Pachow 比較了 "altogether ten recensions coming from seven different schools of early Buddhism"。
  - "The number of sekhiyas varies from 66 in the Mahāsāṅghika recension to 113 for the Sarvāstivādins."
  - "28 sekhiyas are found in almost identical form across the various schools"，"a number that increases to 45 if we disregard cases where only a single school is missing a rule"。
  - "the discrepancy is to be found among the sekhiyas"。
  - Parivāra（Pvr 10:38）記比丘 220 條、比丘尼 304 條，不計 7 條 adhikaraṇasamatha（摘述）。
  - 他推論早期 Pātimokkha 有「超過 150 條」，可能較接近 150 而非 200（摘述）。
- **Bechert, Heinz, "Saṃgha: An Overview"**，*Encyclopedia of Religion*（1987, 2005；WebFetch 逐字）【V1】[Encyclopedia.com](https://encyclopedia.com/environment/encyclopedias-almanacs-transcripts-and-maps/samgha-overview)
  - "ranging from 218 rules for the Mahāsāṃghikas to 263 rules for the Sarvāstivādins"
  - "These regulations are divided into seven groups according to the seriousness of offenses against them."
- **Prasad, Nand Kishor. 1972. *Studies in Buddhist and Jaina Monachism*. Muzaffarpur: Research Institute of Prakrit Jainology & Ahimsa, 第 250 頁（印刷頁 229）**【V1】[jainqq.org](https://jainqq.org/explore/006567/250)
  - 主張八類中只有五類是違犯與懺悔的類別；sekhiya 違犯無罰，只是 "simply bad manners"（引 Pachow）。
  - 第三類（aniyata）不應獨立成類；adhikaraṇa-śamatha 是處理爭議的方法，不是定義違犯（WebFetch 摘述）。
- **WikiShia, "Verses of rulings"**（WebFetch 逐字）【V1，三級來源】[WikiShia](https://en.wikishia.net/view/Verses_of_rulings)
  - "commonly believed among Shi'a jurists that the verses of rulings are five hundred verses"
  - "no exact number can be said in this regard"
  - "a jurist deduces a ruling from a verse, but another jurist does not."
- **Ibn Kathir 對 Q 4:31 的註**（quran.com 英譯；WebFetch 逐字）【V1】[quran.com](https://quran.com/4:31/tafsirs/en-tafisr-ibn-kathir)
  - "(Avoid the seven great destructive sins.)"，接著列出以物配主、殺人、巫術、吃利息、侵吞孤兒財產、臨陣脫逃、誣告貞潔婦女。
- **Öge, Ali & Halil İbrahim Üren. 2021. "Âyet Sayılarındaki İhtilafların Sûrelere Göre Tespiti / Identifying Disputes About the Number of the Quranic Verses According to Surahs." *Hitit İlahiyat Dergisi* 20(2): 915–954**（pdftotext 逐字）【V1】[DergiPark PDF](https://dergipark.org.tr/en/download/article-file/1776159)
  - 「mevcut mushafta âyet sayısı 6236'dır」
  - 「Kırâat imamlarından da Medineliler 6217, Mekkeliler 6219, Basralılar 6205, Kûfeliler 6236, Şamlılar 6220 sayılarını vererek...」
- **"The Verse Numbering Systems of the Qurʾān: A Statistical and Literary Comparison."** *JIQSA* 4（2019；作者姓名頁面未顯示）【V2】[IQSA](https://beta.iqsaweb.org/resources/the-verse-numbering-systems-of-the-qur%ca%bean-a-statistical-and-literary-comparison)
  - 比較 "seven verse numbering systems ... Medina I, Medina II, Mecca, Damascus, Ḥimṣ, Basra, and Kufa"，並提出 Kufan 系統如何成為主流的情境。

### 跨傳統觀察（推論）

- **各傳統都保留多個層級**：猶太教 613↔11↔6↔3↔2↔1；佛教 227↔220↔150 餘↔三學；天主教法典 1752 條↔教會誡命 5 條↔十誡；伊斯蘭 7↔約 70↔數百。這就是 Sartori 抽象階梯的宗教版本：在哪一階計數，結果相差兩個數量級。
- **差異來源可歸為六個個體化維度**，每一個在 2.1–2.2 都有法理學或編碼學的對應：
  - ① 語料邊界與權威層級：Torah 與拉比法；Pātimokkha 與 Khandhaka；《古蘭經》與法學手冊。
  - ② 推導閉包：由釋經法推得的是否計入；法學家對經文能否推出法律的判斷。
  - ③ 程序與制裁算不算規範：adhikaraṇasamatha；Maimonides 第 14 原則。
  - ④ 重複與表述：第 9 原則；norm 與 formulation 的區分。
  - ⑤ 複合行為與多元成分是否拆分：第 11、12 原則；IG 的原子陳述。
  - ⑥ 禮儀與瑣細規範是否納入：sekhiya。
- 這六項可以當作本研究個體化政策的「必須明示」清單。
- **分母同樣不穩定**：《古蘭經》經數 6205–6236；Pātimokkha 條數 220／227。所以以經文或條文為分母的密度，分母本身就不穩定。

#### Gaps

- 法藏部 250 條、al-Haytamī 確切條數、Kamali／Hallaq 的原文、耆那教 aticāra 的作者差異、道教功過格條目數，都沒有驗證（第 6 節）。

---

## 4. 指標可比性評估

> 本節除了標明【V1】【V2】的引用之外，**都是我的推論**。評估判準是：指標是否對 (i) 個體化選擇、(ii) 翻譯、(iii) 語料邊界（經典／註釋／後期法典）、(iv) 文類（法典／智慧文學／指南）保持不變。

### 4.1 覆蓋度（Coverage）

**可行定義**（推論）

- C(S, T, L)：在一個固定、外部定義的功能分類 T（領域 × 情境類型 × 角色）中，系統 S 在語料層 L 內「至少有一條相關規範」的格子所佔比例。每格只編碼「有／無」。
- 已有先例：
  - CCP Scope，即 70 個主題中涵蓋的比例【V1】。
  - Jobin 等人的「原則出現在幾份文件中」【V1】。
  - A&B 的「相對於案例宇宙的完備性」【V2／V3】。

**對四個維度的不變性**

| 維度 | 判定 | 理由 |
|---|---|---|
| (i) 個體化 | 大致不變 | 把規範拆開或合併，不會改變某一格是「有」還是「無」。但它對推導閉包敏感：推得的規範算不算（對應 A&B 的 A vs Cn(A)，以及 Maimonides 第 2 原則【V1】）。必須固定推導政策，例如「只計明示的，加上該傳統權威註釋明示的」。 |
| (ii) 翻譯 | 有條件不變 | CCP 用英譯本做有無編碼，信度只比原文英語憲法低 1.3 分【V1】。但概念等值要逐類別檢驗：MFQ 連五個類別都沒有通過 scalar 等值【V1】。 |
| (iii) 語料邊界 | 不是不變的 | 613 是否含拉比誡命【V1】、Pātimokkha 與 Khandhaka、《古蘭經》與法學書，都會改變覆蓋結果。必須把 L 當作明示的分層變數分開報告。 |
| (iv) 文類 | 弱 | 智慧文學用格言和範例表達，先要判斷是否構成義務陳述。IG 指引自承不適用於 rules-in-use【V1】。CCP 顯示文本寫法是信度的主因【V1／V2】，所以預期非法典文類的信度會下降。 |

**失效條件**

- 分類取自單一傳統，就會出現概念延伸（Sartori【V3】）。
- 分類過度抽象，或預設特定社會結構（Michaels 的兩個陷阱【V1】）。
- 把「同一類別裡都有規範」誤讀成「規範相似」。Michaels 說功能比較 "neither presumes, nor does it lead to, similarity"【V1】；Jobin 等指出同名原則之下有顯著的語意分歧【V1】。
- 類別合併的決定（13 類併成 11 類【V1】）會直接改變結果。

**替代設計（建議）**

- 分層：經典、權威註釋、後期法典分開。每一層都做「功能分類 × 有無」。
- 每一格附一個簡單的「內容向量」（義務方向：要求／禁止／允許；主要條件），補上有無編碼所掩蓋的分歧。
- 每個類別報告 Krippendorff α。
- 準備粗、細兩版分類，做顆粒度敏感度分析。

### 4.2 密度（Density）

建議先採用 Laufer 的三分法：數量（Regelungsbesatz）、覆蓋（Regelungsdichte）、細緻度（Regelungstiefe）【V1】。不要把「覆蓋」或「條數」都叫「密度」。以下三種定義：

**D1 = 規範數 ÷ 文本長度（每千字、每節）**

- (i) 分子由個體化決定。Raz 說同一法體可以是「少而繁」或「多而簡」【V1】；Maimonides 第 14 原則顯示，同一批材料按違犯計會多出 400 條以上【V1】。
- (ii) 分母依語言而定：字數或 token 跨語言不可比，CCP 的 Detail 指標也一樣。以經節為分母時，經節數本身就因計節傳統而異（6205–6236【V1】）。
- (iii)(iv) 敘事、詩歌、註釋會稀釋分母。
- **判定：跨系統沒有意義。**

**D2 = 規範數 ÷ 已覆蓋的格數**（近似 Regelungstiefe）

- 分子仍由個體化決定，所以跨系統不可比。
- 判定：在固定編碼規則下，只能做系統內的縱向比較。

**D3 = 語意深度**（推論）

- 在每一個已覆蓋的格中，計算「會改變義務結果的區分條件」有幾個，也就是 A&B 式「案例—解答表」中被規範區分開的案例數。
- 優點：對表述方式與分條方式不變。同一種案例劃分，寫成一條或三條，結果都一樣。
- 前提：要用一份共同的、外部定義的案例屬性清單，例如行為者身分、對象、時間、地點、意圖、緊急狀況、親屬關係。
- 缺點：成本高；需要高信度的條件編碼；仍然受語料邊界影響。
- **判定：唯一可能跨系統比較的「密度」，但屬實驗性質，需要先做信度前測。**

### 4.3 複雜度（Complexity）

**結構複雜度**（層級深度、條內子項、交叉引用）

- Coupette 等顯示美德起草風格不同：美國加層級，德國加引用；Dodd-Frank Act 在 section 以下的子項是德國對照法律的 10–15 倍【V1】。
- 宗教典籍的章節與編號多半是後世編排：摩西五經裡十誡沒有編號【V1】；《古蘭經》的斷節有分歧【V1】。
- **判定：跨系統沒有意義；在同一系統、同一版本體例內做縱向比較可用。**

**語言複雜度**（可讀性、熵）

- 依語言而定；CCP 中 Flesch 可讀性的效應不顯著【V1】。
- **判定：跨語言沒有意義。**

**每條規範的邏輯複雜度**（條件數、例外數）

- 由個體化決定，見 Raz 的取捨【V1】。
- **判定：跨系統沒有意義。**
- 可改用系統層級的總量（例外關係數、優先規則數、案例—解答表大小），在固定的案例宇宙下計算（推論）。但 LegalRuleML 的 Alternatives 顯示，同一條文可以有互斥的形式化【V1】，所以必須同時報告詮釋多重性。

**可解讀性（以編碼不一致當作複雜度）**

- CCP 把編碼不一致當作可解讀性指標【V1】。只要問卷相同，這個指標就可以跨系統使用。
- 但它會混入編碼者因素：CCP 中每多編一部憲法，信度提高 0.08；讀翻譯本則低 1.3 分【V1】。宗教文本的編碼者專業背景差異更大，必須控制。
- **判定：可辯護，但要在設計上控制編碼者背景。**

**結構特徵有無**（推論，建議作為主力）

- 編碼以下二元特徵是否存在：
  - 明示的例外條款。
  - 優先或衝突規則（類似 lex specialis）。
  - 救濟或制裁（IG 的 Or else；Maimonides 把刑罰「類型」算作誡命【V1】）。
  - 爭議處理程序（例如 Pātimokkha 的 adhikaraṇa-samatha【V1】）。
  - 關於詮釋權威的規定。
  - 豁免（緊急、疾病等）。
  - 修訂或廢止機制。
- 這些特徵大致不受個體化與翻譯影響；對語料邊界敏感，但可以分層報告。

### 4.4 衝突（附帶）

- Raz 證明可以設計出「永不衝突」的個體化方式【V1】。因此衝突數是個體化方式的屬性，不是系統的屬性。**判定：直接比較衝突數沒有意義。**
- 替代作法（推論）：準備一組固定的情境（vignettes）。對每個情境，先套用該系統自己的優先規則，再看是否仍出現互斥的義務要求。報告「情境衝突率」，而不是「規範對衝突數」。

### 4.5 對 Conditional Norm 表示法的檢驗意涵（推論）

1. **加「陳述類型」欄**：regulative／constitutive／principle／exemplar。IG 2.0 收入構成性陳述【V1】；Raz 的例子也包括授權性法律（立法權、立遺囑權）【V1】；AI 倫理文件大多是原則，不是條件式規範（Jobin 的 11 項原則【V1】）。只收條件式行為規範的 schema 會系統性低估這些系統。
2. **加 provision↔norm 的 N:M 連結與 alternatives**：照 LegalRuleML 的設計【V1】。
3. **加「語料層」與「權威」欄**：例如 Torah 與拉比法【V1】、Pātimokkha 與註釋。
4. **制裁欄可以指向另一條陳述**：用 IG 的 vertical nesting【V1】，不要強迫每條規範都附制裁（Kelsen「完整規範」問題【V3】）。
5. **例外應可獨立成規範**，再用優先關係連結：這是 Raz 偏好的個體化方式；否則每條規範都會變得 "enormously complex"【V1】。
6. **個體化政策要版本化，並至少用兩種切分做敏感度分析**：粗切（Raz 式，或 IG Core）與細切（IG 原子層級）。報告所有計數在兩種切分之間的變動幅度。

### 4.6 總表（推論）

| 指標 | (i) 個體化 | (ii) 翻譯 | (iii) 語料邊界 | (iv) 文類 | 判定 |
|---|---|---|---|---|---|
| 覆蓋：功能分類上的有無 | 大致不變（須固定推導政策） | 有條件（須做等值檢驗） | 不變性差，須分層 | 弱 | **可辯護**（分層加信度） |
| 密度 D1：條數÷字數或經節 | ✗ | ✗ | ✗ | ✗ | **跨系統無意義** |
| 密度 D2：條數÷已覆蓋格數 | ✗ | 部分 | ✗ | ✗ | 只能系統內縱向比較 |
| 密度 D3：區分條件數 | 理論上 ✓ | 有條件 | ✗（須分層） | 弱 | 實驗性 |
| 結構複雜度（層級、引用） | ✗ | ✗ | ✗ | ✗ | 只能系統內縱向比較 |
| 語言複雜度 | 不適用 | ✗ | ✗ | ✗ | **無意義** |
| 每條規範的邏輯複雜度 | ✗ | 部分 | ✗ | ✗ | **無意義** |
| 系統層級結構特徵有無 | ✓ | 有條件 | 須分層 | 弱 | **可辯護** |
| 可解讀性（編碼不一致） | ✓（問卷固定時） | 影響小（CCP） | 須分層 | 未知 | 可辯護，須控制編碼者 |
| 衝突數 | ✗ | — | ✗ | ✗ | **無意義**，改用情境測試 |

---

## 5. 引用追蹤發現

### 往回追（被引文獻）

- Raz 1972 → Bentham, IPML 1789 的註（"the law, and not the statute"）；Raz, *Concept of a Legal System* 第 4、6 章。
- LegalRuleML R4 → Bench-Capon & Coenen,〈Isomorphism and Legal Knowledge Based Systems〉, *Artificial Intelligence and Law*（規格參考文獻第 7 筆；細節【V3】）。
- Brady et al. 2018 → Basurto et al. 2010 與 Siddiki et al. 2011（≥80% 門檻）；Guest & MacQueen 2008（≤85% 視為低）；Watkins & Westphal 2016（rules-in-use）。
- Krippendorff 第 12.4 節替換稿 → Guetzkow 1950（只比較單元數量）；Krippendorff 1995；Bouvry、Mathet、Widlöcher 的測試 → Krippendorff et al. 2016。
- CCP 工作論文 → Elkins, Ginsburg & Melton 2009（scope 指標）。
- Michaels → Zweigert & Kötz, p. 40（praesumptio similitudinis）。
- Iurino & Saucier → Graham et al. 2011；Davis et al. 2016（"factorial but not scalar invariance"）。
- Atari et al. 2023 → Iurino & Saucier 2020；Atari, Graham & Dehghani 2020（非等值）；Asparouhov & Muthén（alignment 方法）。
- Simkovic & Zhang → Al-Ubaydli & McLaughlin 2017。
- Coupette et al. → Ruhl, Katz & Bommarito,〈Harnessing Legal Complexity〉, *Science*【V3】。
- Brahmali → Pachow 1955；AN 3.84／3.86／3.87／3.88；Pvr 10:38。
- Prasad 1972 → Pachow（sekhiya 無罰）。
- JE 1906 → Halakhot Gedolot、Saadia 與 Gabirol 的 Azharot、Maimonides、SeMaG、SeMaK。
- Öge & Üren 2021 → 古典計節（ʿadd al-āy）傳述：聖門弟子、再傳弟子、誦讀伊瑪目。

### 往前追（後續發展）

- CCP：2010 年工作論文 → 2013 年 BJPS 正式版，兩者結論一致（文本因素是主因）。
- IG：Siddiki et al. 2011 → 2018 年 Rules-in-Form 指引 → IG 2.0 codebook（2020–2024）。原子性規則改變了切分方式。
- MFQ：Graham 2011 → Iurino & Saucier 2020（非等值）→ MFQ-2（Atari 2023，五個基礎改為六個，並改用 alignment）。

### 浮現的模式（推論）

- IG 線與 MFQ 線都顯示：分類單位或切分規則在遇到跨情境資料後會被修訂。本研究的 Conditional Norm schema 與個體化政策也應預期會版本化，並保留舊版本以便重算。

---

## 6. 未能驗證的線索

以下內容都**不可當作已讀**。括號內說明狀態與原因。

1. **Raz, *The Concept of a Legal System*（1970；第 2 版 1980）的目錄與內容**【V3】
   - 搜尋摘要顯示的條目："Kelsen's approach to the individuation of laws"（p. 77）；"Kelsen versus Bentham, a comparison"（p. 85）；"Two Alternative Principles of Individuation"（p. 110）；"The Structure of a System and the Individuation of its Laws"（p. 140）；"A. Limiting Requirements"（p. 142）；"B. Guiding Requirements"（p. 143）；"Power-Conferring Laws"（p. 156）。
   - limiting 與 guiding requirements 的具體內容沒有讀到。書目記錄：[Berkeley lawcat](https://lawcat.berkeley.edu/record/91031)。
   - 網路上有疑似未授權的全文 PDF，刻意沒有使用。
2. **Kelsen 的「完整法律規範」與非獨立規範**【V3】
   - 搜尋摘要稱 Raz（1980, 80, 82）把 Kelsen 的個體化原則描述為只承認「對官員規定制裁的規範」，見 [CORE 檔案](https://core.ac.uk/download/217001195.pdf)；下載時被擋，未讀。
3. **Hart, *The Concept of Law* 對 Kelsen 式化約的批評**（常被引為 "distortion as the price of uniformity"）：這句措辭與頁碼都未找到來源。
4. **Bentham, *Of Laws in General*（ed. H. L. A. Hart, 1970）與 *Of the Limits of the Penal Branch of Jurisprudence*（ed. P. Schofield, 2010）**：未讀。目前只有 Raz 轉引的 IPML 1789 註【V1，經轉引】。
5. **Alchourrón & Bulygin, *Normative Systems*（1971）**：「案例宇宙」「完備性」「封閉性」的確切定義只見於西班牙文二手文獻的搜尋摘要【V3】（例：[Dialnet PDF](https://dialnet.unirioja.es/descarga/articulo/8850518.pdf)）。Goble 與 Broome 關於「禁止露營」推論的爭議只見於搜尋摘要，作者歸屬未核。
6. **Bench-Capon & Coenen,〈Isomorphism and Legal Knowledge Based Systems〉**：卷期頁碼未核（記憶中為 *AI & Law* 1, 1992）。
7. **DAPRECO 知識庫**（Robaldo, Bartolini, Palmirani 等, *Journal of Logic, Language and Information* 2019／2020）：GDPR 條文數與形式化公式數的比例未核。可作為「條文 vs 規範」實證比率的候選來源：[iRiSC 頁面](https://irisc-lab.uni.lu/formalizing-gdpr-provisions-in-rei-ed-i-o-logic-the-dapreco-knowledge-base/)。
8. **Katz & Bommarito 2014；Ruhl & Katz 2015**：SSRN 回 403，只有搜尋摘要【V3】：[SSRN 2307352](https://papers.ssrn.com/abstract=2307352)、[Iowa Law Review](https://ilr.law.uiowa.edu/node/5166)。
9. **Sartori 1970**：原文未讀【V3】，[DOI](https://doi.org/10.2307/1958356)。
10. **Siddiki et al. 2011 正式版是否報告一致度數字**：手稿版沒有。另外 Rice, Siddiki 等人的 IG 機器編碼論文（*Public Administration*）只見於新聞頁【V3】：[Maxwell School](https://www.maxwell.syr.edu/research/article/siddiki-article-on-machine-coding-of-policy-texts-with-the-institutional-grammar-published-in-pa)。
11. **Mathet 等人的 γ 係數**（可處理重疊單元）：只見於搜尋摘要【V3】，[ACL Anthology 預覽](https://preview.aclanthology.org/fix_video/J17-3006.pdf)。
12. **《古蘭經》法律經文的學者估計**
    - Kamali 約 350 節：搜尋摘要轉述，[Literature & History](https://literatureandhistory.com/?p=4631)。
    - Hallaq 約 500 節：[IUB 期刊](https://journals.iub.edu.pk/index.php/pjqs/article/download/3896/2028/13996)。
    - 500／200／150 等說法：[Republika](https://en.republika.co.id/berita/s602sm451/what-are-the-number-of-legal-verses-in-the-quran)。
    - 都是【V3】。Coulson「約 80 節」完全沒有找到來源。
13. **大罪數目**【V3，互相矛盾】
    - al-Dhahabī 70，有版本作 76：[出版商頁](https://www.deensquare.com/collections/aqeedah/products/the-major-sins-al-kabair-by-imam-al-dhahabi-maktabah-al-sunnah)。
    - al-Haytamī《al-Zawājir》：461（[Utah 館藏](https://collections.lib.utah.edu/details?id=2900796)）、467（[書商頁](https://www.sifatusafwa.com/en/blameworthy/az-zawajir-an-iqtiraf-al-kaba-ir-ibn-hajar-al-haytami.html)）、476。
    - Ibn ʿAbbās「接近七十而非七」以及「七百」的說法：本次讀到的 Ibn Kathir 頁面沒有包含。
14. **法藏部比丘 250 條、比丘尼 348 條**；**大眾部 sekhiya 是 66 還是 67 條**；**根本說一切有部梵本條數**；**Prebish 1975 的內容**（只有目錄記錄）。配額用盡，無法再搜尋。
15. **十誡的猶太分法**（以「我是耶和華」為第一言）：只見於 [bible-researcher.com](https://bible-researcher.com/decalogue.html) 的摘要【V3】。
16. **Ibn Ezra《Yesod Mora》與 Naḥmanides 對第 1 原則的評注原文**
    - 【V3】，見 [Wikipedia "613 commandments"](https://en.wikipedia.org/wiki/613_commandments)。
    - R. Michael Abraham 的課程頁（AI 英譯）在討論 Naḥmanides 為 Halakhot Gedolot 辯護時寫道："the sages—and indeed the Torah itself—are not always exact in matters of enumeration"【V1，但為機器翻譯的二手講稿】：[mikyab.net](https://mikyab.net/translated-books-rabbi-michael-abraham/roots-outstretched/lesson-2-root-1/)。
    - 「Naḥmanides 稱 613 出自 aggadah」這個說法未能證實。
17. **耆那教 aticāra 在各作者間的差異**：Williams, *Jaina Yoga*（Oxford UP, 1963）只見目錄【V3】。
18. **道教功過格**（例如《太微仙君功過格》）的條目數，以及 Brokaw 1991 *The Ledgers of Merit and Demerit*：完全沒有驗證。
19. **天主教教會誡命在歷史上的條數變化**（5／6／7 條）：只見於搜尋摘要【V3】。
20. **德國 Regelungsdichte 的憲法脈絡**（Bundestag WD 3-043/15：Regelungsdichte 是「如何」規範的問題，與 Wesentlichkeit 相關）：只見於搜尋摘要【V3】，[Bundestag PDF](https://www.bundestag.de/resource/blob/413272/8101846ab75a4f07c94c27de20962ed6/WD-3-043-15-pdf-data.pdf)。
21. **書目細節未核**：Jobin et al. 2019 已發表版的卷期頁碼與 DOI；Tricoci et al. 2009 的卷期頁碼；Atari et al. 2023 的卷期頁碼（取自搜尋摘要）。

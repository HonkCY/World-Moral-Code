# 規範表示 schema、規範抽取方法，與臨床／公衛指引的形式化與衝突偵測（Stream 02 筆記）

> 證據等級：**V1** = 讀過全文或相關章節（自行下載 PDF 以 pdftotext 抽文字，或以 WebFetch 讀取全文頁面）；**V2** = 只讀過官方摘要／出版社／資料庫記錄（Europe PMC、Crossref、arXiv abs 頁、ACL Anthology 頁等）；**V3** = 只見於搜尋摘要（機器生成，可能錯誤）。
> 引文標記：「逐字（pdftotext）」= 我從 PDF 抽出的原文逐字；「逐字（WebFetch）」= WebFetch 小模型回傳的短引文，原則上逐字但未經我比對原頁。WebFetch 對部分長頁只讀前 100k 字元，已在各處註明「部分」。
> 研究日期：2026-11-17。

---

## 1. 摘要

既有標準已覆蓋「Conditional Norm」多數欄位。LegalRuleML 原生支援承擔者、相對人、條件、可廢止、優先、權威、管轄、時效、罰則與構成性規則；IG 2.0 是最成熟的社科編碼方案，但人工信度多為簡單百分比一致（約 80%），機器編碼準確率僅 0.70–0.74。LLM 抽取有進步，但評估規模小，常由 LLM 當裁判。臨床指引（GEM、BRIDGE-Wiz、FHIR）補上強度與證據確定性，並有衝突類型與時間負擔證據。缺口在德性／態度、勸導與超義務、風險分級與原則權衡；我沒找到把宗教／倫理文本抽成此類 schema 並做評估的研究。

---

## 2. 關鍵文獻／資源

每筆格式：完整書目｜DOI/URL｜證據等級｜做了什麼｜與本研究關係｜限制。

### A. Institutional Grammar（IG）

**A1. Frantz, C. K., & Siddiki, S. N. *Institutional Grammar 2.0 Codebook*. arXiv:2008.08937, v5（2024-10-20；文內標為 Version 1.4），122 pp., Report IG-001.**
- URL：https://arxiv.org/abs/2008.08937 ｜DOI 10.48550/arXiv.2008.08937
- 證據：**V1**（下載全文；讀第 1、2.1–2.5、4.4.4、5 節與附錄 A）
- 內容：定義 IG 2.0 的規制性陳述（Attributes、Deontic、Aim、Object、Context＝Activation Condition／Execution Constraint、Or else）與構成性陳述（Constituted Entity、Modal、Constitutive Function、Constituting Properties、Context、Or else）。另外定義原子陳述、水平／垂直巢狀、三層表達力（IG Core / Extended / Logico）、Context 分類法與詮釋範圍（narrow/wide）。
- 關係：**可直接借用的方法**。它是「Conditional Norm」最接近的社科編碼方案，而且 Deontic 被定義為連續體，支持「強度欄位」的設計。
- 限制：codebook 沒有提供任何信度數據；沒有優先、可廢止、出處／權威等元資料欄位。

**A2. Frantz, C. K., & Siddiki, S. (2021). Institutional Grammar 2.0: A specification for encoding and analyzing institutional design. *Public Administration*, 99(2), 222–247.**
- DOI：https://doi.org/10.1111/padm.12719
- 證據：**V2**（Crossref 摘要；Wiley 全文 403）
- 內容：IG 2.0 的理論規格論文，與 A1 配套。
- 關係：方法依據。
- 限制：我沒讀到全文。

**A3. Crawford, S. E. S., & Ostrom, E. (1995). A Grammar of Institutions. *American Political Science Review*, 89(3), 582–600.**
- DOI：https://doi.org/10.2307/2082975 ｜[Cambridge 頁](https://www.cambridge.org/core/journals/american-political-science-review/article/grammar-of-institutions/7D37CD3BC5ED2D9FD57D2EE292958F47)
- 證據：**V2**（出版社摘要）。ADICO 細節取自 A1 與 A4 的轉述，屬 V1 的二手資料。
- 內容：把制度陳述分為 rules、norms、shared strategies 三類。依 A4 的逐字轉述：strategies 含行為者、行動、條件；norms 再加上 deontic；rules 再加上誘因（Or else）。
- 關係：**支持**。「有無制裁」被當成區分 norm 與 rule 的標準，這正好可用來描述宗教／倫理規範常缺正式制裁的特性。
- 限制：我沒讀原文全文。

**A4. Rice, D., Siddiki, S., Frey, S., Kwon, J., & Sawyer, A. (2021). Machine coding of policy texts with the Institutional Grammar. *Public Administration*, 99(2), 248–262.**
- DOI：https://doi.org/10.1111/padm.12711 ｜NSF PAR 出版版本 https://par.nsf.gov/servlets/purl/10284681 ｜較早手稿 https://par.nsf.gov/servlets/purl/10170557
- 證據：**V1**（兩個版本都下載全文，讀了方法與表 1–4）
- 內容：用 CoreNLP 依存句法與 Universal Dependencies 特徵，在 19 份食品政策文件上做詞級（token-level）IG 成分分類，比較 SVM 與神經網路。
- 關係：**削弱／校正預期**。自動 IG 編碼只達中等準確率，Or else 幾乎抓不到。
- 限制：只做成分標註，沒有自動切分陳述，也沒有分類制度類型；測試集只有 922 個詞；兩個版本的數字不同（見 §4）。

**A5. Brady, U., Basurto, X., Bennett, A., Carter, D. P., Hanlon, J., Heikkila, T., Lien, A., Miller Chonaiew, S., et al. (2018). *Institutional Analysis of Rules-In-Form Coding Guidelines*. CBIE Working Paper #CBIE-2018-006, Arizona State University.**
- URL：https://globalfutures.asu.edu/cbie/wp-content/uploads/sites/25/2023/11/CBIE_WP_2018-006-1.pdf
- 證據：**V1**（讀「Intercoder Reliability Testing」與適用範圍說明）
- 內容：IG 編碼操作指引（是 IG 2.0 codebook 的前身之一）。
- 關係：**提供信度證據，同時削弱過度樂觀的預期**。實務上只用簡單百分比一致；構成性語法的信度尚不足；方法並非為「不成文制度」設計。
- 限制：屬工作論文。

**A6. Siddiki, S., Weible, C., Basurto, X., & Calanni, J. (2011). Dissecting Policy Designs: An Application of the Institutional Grammar Tool. *Policy Studies Journal*, 39(1), 79–103.**
- DOI：https://doi.org/10.1111/j.1541-0072.2010.00397.x
- 證據：**V2**（Crossref 摘要）
- 內容：修訂 IG 編碼指引，新增 oBject 成分（因此成為 ABDICO），並套用到科羅拉多州水產養殖政策。
- 關係：方法來源。
- 限制：我沒讀到其信度數字。A5 轉述它把可接受一致度定在 ≥80%（V1 二手）。

**A7. Watkins, C., & Westphal, L. (2016; Crossref 標 2015 線上). People Don't Talk in Institutional Statements: A Methodological Case Study of the Institutional Analysis and Development Framework. *Policy Studies Journal*, 44(S1).**
- DOI：https://doi.org/10.1111/psj.12139
- 證據：**V2**（Crossref 摘要）
- 內容：把 ADICO 用在訪談與參與觀察資料（芝加哥生態復育決策），抽出 rules、norms、strategies，結果發現 norms 普遍而且重要。
- 關係：**支持**。IG 可以延伸到非成文、非法律的規範。
- 限制：只是單一案例；摘要沒有給信度數字。

**A8. Frantz, C. K. (2025). IG Parser: A Software Package for the Encoding of Institutional Statements using the Institutional Grammar. arXiv:2505.13393 (v2, 2025-05-20).**
- URL：https://arxiv.org/abs/2505.13393
- 證據：**V2**（arXiv 摘要）
- 內容：提出 IG Script 標記語法與解析器，可輸出 IG Core / Extended / Logico 表格。摘要明說適用對象包含「informal norms, conventions, and strategies」。
- 關係：**可借用的工具**，適合做人工編碼平台。
- 限制：只是工具論文，不是自動編碼。

### B. 法律知識表示標準

**B1. OASIS (2021). *LegalRuleML Core Specification Version 1.0*. OASIS Standard, 30 August 2021. Eds. Palmirani, Governatori, Athan, Boley, Paschke, Wyner.**
- URL：https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/legalruleml-core-spec-v1.0.html
- 證據：**V1（部分）**（WebFetch 讀全文約 230k 字元中的前 100k；元素定義為短引文）
- 內容：提供 Bearer、AuxiliaryParty、Obligation/Prohibition/Permission/Right、PenaltyStatement、ReparationStatement、Override、Authority、Jurisdiction、LegalSource、TemporalCharacteristic、strength（defeasible/strict/defeater）、ConstitutiveStatement／PrescriptiveStatement／FactualStatement、Compliance/Violation 等元素。
- 關係：**支持；可作為目標表示**。在 Conditional Norm 的 11 個核心欄位中，有 8 個有明確構造；相對人介於明確與部分之間；行為與強度只能部分表達（見 §3）。
- 限制：沒有「建議／勸阻」等分級義務，也沒有證據確定性欄位；其 strength 指的是邏輯可廢止性，不是規範強度。

**B2. Athan, T., Governatori, G., Palmirani, M., Paschke, A., & Wyner, A. (2015). LegalRuleML: Design Principles and Foundations. In *Reasoning Web 2015*, LNCS, pp. 151–188.**
- DOI：https://doi.org/10.1007/978-3-319-21768-0_6
- 證據：**V2**（Crossref 書目記錄）
- 內容：LegalRuleML 的設計原理。
- 關係：背景文獻。
- 限制：我沒讀到內容。

**B3. Hoekstra, R., Breuker, J., Di Bello, M., & Boer, A. (2007). The LKIF Core Ontology of Basic Legal Concepts. LOAIT 2007, CEUR-WS Vol-321.**
- URL：https://ceur-ws.org/Vol-321/paper3.pdf
- 證據：**V1**（全文）
- 內容：一個 OWL 法律核心本體，包含 expression、norm、process、action、role、place、time、mereology 等模組。規範被建模為對情境的 qualification（Allowed／Disallowed、Obliged、Permission、Right；Obligation 與 Prohibition 視為等價類）。
- 關係：**支持「評價／指令」二分**。論文逐字（pdftotext）寫道：「The Norm is a statement combining two performative meanings: it is deontic … and it is directive … These meanings do not have to occur together. It is perfectly possible to attach a moral qualification to something without directing anyone」。
- 限制：Core 論文本身沒有例外、優先、制裁的結構。LKIF 的規則層我沒驗證。

**B4. OASIS (2018). *Akoma Ntoso Version 1.0, Part 1: XML Vocabulary*. OASIS Standard, 29 August 2018. Eds. Palmirani, Sperberg, Vergottini, Vitali.**
- URL：https://docs.oasis-open.org/legaldocml/akn-core/v1.0/akn-core-v1.0-part1-vocabulary.html
- 證據：**V1（部分，246k 字元讀前 100k）**
- 內容：法律文件結構、FRBR 四層元資料、生命週期與版本（@start／@end／@status）、引用命名、修正分析。
- 關係：**可借用其來源與版本層**（作品／表現／版本、效力時間）。
- 限制：在已讀部分中，它不建模義務、條件、例外或制裁。

**B5. W3C (2018). *ODRL Information Model 2.2*. W3C Recommendation, 15 February 2018. Eds. R. Iannella, S. Villata.**
- URL：https://www.w3.org/TR/odrl-model/
- 證據：**V1（約 94% 內容）**
- 內容：Policy（Set/Offer/Agreement）、Rule（Permission／Prohibition／Duty）、Action、Asset/target、Party（assigner/assignee）、Constraint（leftOperand–operator–rightOperand，多個 constraint 為合取）、Refinement、consequence（未履行義務的後果）、remedy（違反禁止後的補救）。conflict 有 perm、prohibit、invalid 三種策略，預設為 invalid。管轄可用 dc:coverage 表示。
- 關係：**可借用**其 constraint 結構與政策層衝突策略。
- 限制：範圍是「usage of content and services」；沒有強度、構成性規則或效力期間的構造。

**B6. OMG (2019). *Semantics of Business Vocabulary and Business Rules (SBVR) v1.5*. formal/19-10-02.**
- URL：https://www.omg.org/spec/SBVR/1.5/ （PDF：https://www.omg.org/spec/SBVR/1.5/PDF）
- 證據：**V1**（下載 841 頁 PDF，讀 §18.1.x 與 modal formulation 定義）
- 內容：區分 behavioral（operative）與 definitional（structural）規則。obligation formulation 定義為「true in all acceptable worlds」，necessity formulation 為「true in all possible worlds」。規則與 advice of permission / possibility 並列。enforcement level 定義為「position in a graded or ordered scale of values that specifies the severity of action imposed in order to put or keep a behavioral business rule in force」（逐字 pdftotext），示例刻度為 strict／deferred／pre-authorized／post-justified／override／guideline，其中 guideline 的定義是「suggested, but not enforced」。
- 關係：**支持「強度欄位」的設計，也可借用**其「執行強度」與「規範模態」分開表示的做法。
- 限制：「Like all rules in SBVR, this rule takes no action」（逐字）。制裁只能另立規則表達：「Applicable sanctions could be specified in the form of additional behavioral business rules … out of scope」（逐字）。

**B7. Merigoux, D., Chataing, N., & Protzenko, J. (2021). Catala: A Programming Language for the Law. *Proceedings of the ACM on Programming Languages*, 5(ICFP), 1–29.**
- DOI：https://doi.org/10.1145/3473582 ｜arXiv:2103.03198
- 證據：**V1**（arXiv v2 全文）
- 內容：以 prioritized default logic 為基礎的法律程式語言；用 US §121 與法國家庭津貼做案例，並在官方實作中找到錯誤。
- 關係：**可借用其「一般規則＋例外」語意**。論文逐字（pdftotext）：「The main issue in modeling legal texts therefore lies in their underlying logic, which relies heavily on the pattern of having a default case followed by exceptions」；「Prioritized logic adds a strict partial order over defaults」；「Exceptions to exceptions are actually found in the law」。
- 限制：它計算法律後果的「值」，不是義務模型，所以沒有承擔者或制裁欄位。

**B8. FLINT（van Doesburg & van Engers）。**
- (a) van Doesburg, R., & van Engers, T. (2016). Perspectives on the Formal Representation of the Interpretation of Norms. JURIX 2016, *FAIA*, DOI https://doi.org/10.3233/978-1-61499-726-9-183 —**V2**（Crossref 摘要）。
- (b) Bakker, R. M., de Boer, M. H. T., van Drie, R. A. N., & Vos, D. (2022). Extracting Structured Knowledge from Dutch Legal Texts: A Rule-based Approach. EKAW'22 Companion, CEUR-WS Vol-3256, https://ceur-ws.org/Vol-3256/km4law1.pdf —**V1**。
- (c) Lutz, S. (2022). Deontic Paradoxes in Library Lending Regulations: A Case Study in Flint. arXiv:2212.05893 —**V1**（ar5iv 全文）。
- 內容：act frame 的欄位有 Act、Actor、Object、Recipient、Precondition、Creating postcondition、Terminating postcondition、Source（見 (b) 表 1）。duty frame 由「創設／執行／終止」三個 act 構成（見 (c)）。
- 關係：**可借用**其 Recipient 與 Source 欄位，以及「動作創設與終止規範關係」的動態觀。
- 限制：(c) 指出 FLINT 是「an ought-to-do language, not an ought-to-be language」（逐字 WebFetch）。(b) 只做質性評估，Recipient 常抽錯。

**B9. UFO-L（Griffo, Almeida, Guizzardi）。**
- (a) Griffo, C. (2015). UFO-L: A Core Ontology of Legal Concepts Built from a Legal Relations Perspective. DC3K 2015 Doctoral Consortium, pp. 13–20, https://www.scitepress.org/Papers/2015/56477/56477.pdf —**V1**。
- (b) Griffo, C., Almeida, J. P. A., & Guizzardi, G. (2018). Conceptual Modeling of Legal Relations. ER 2018, LNCS, pp. 169–183, DOI https://doi.org/10.1007/978-3-030-00847-5_14 —**V2**（書目）。
- 內容：在 UFO 基礎本體之上，以 relator 建模 Hohfeld 法律關係，並以 Alexy 的基本權理論（含權衡結構）為理論基礎。(a) 也回顧了 128 篇法律核心本體研究，其中只有 35 篇（約 27%）直接使用法理論原始來源。
- 關係：**可借用**其「關係型」觀點：每條規範都有相對人（權利人／義務人）。
- 限制：(a) 只是研究計畫，我沒讀到完整的形式定義。

### C. Deontic NLP 與規範抽取（含 LLM）

**C1. Chalkidis, I., Androutsopoulos, I., & Michos, A. (2018). Obligation and Prohibition Extraction Using Hierarchical RNNs. *Proceedings of ACL 2018 (Volume 2: Short Papers)*（頁碼以 Anthology 記錄為準）.**
- URL：https://aclanthology.org/P18-2041
- 證據：**V1**（全文）
- 內容：在 100 份英文服務合約上做句子／條款 6 類分類，最佳模型 H-BILSTM-ATT 的 macro-F1 為 0.89。
- 關係：顯示合約領域的 deontic 分類已相當成熟，可作**方法參照**。
- 限制：每節只由一名法律系學生標註，再由一名 paralegal 校正，沒有報告標註者間一致度；資料集因保密不公開。

**C2. O'Neill, J., Robin, C., Buitelaar, P., & O'Brien, L. (2017). Classifying sentential modality in legal language: a use case in financial regulations, acts and directives. *ICAIL 2017*, 159–168.**
- DOI：https://doi.org/10.1145/3086512.3086528
- 證據：**V2**（Galway 機構典藏摘要）
- 內容：用集成神經網路分類 deontic modality，並把校準後的機率當作類別隸屬程度；held-out 準確率 82.33%。摘要指出嚴格的 deontic logic「does not allow for such quantitative measures」（逐字 WebFetch）。
- 關係：**支持**「強度＝連續值」的想法。
- 限制：我沒讀全文。

**C3. Wyner, A., & Peters, W. (2011). On Rule Extraction from Regulations. *JURIX 2011*, FAIA.**
- DOI：https://doi.org/10.3233/978-1-60750-981-3-113
- 證據：**V2**（Crossref 摘要）
- 內容：用 GATE 以語言學規則從 US CFR 抽出條件規則與 deontic 規則。
- 關係：規則式方法的先例。
- 限制：摘要只說有「initial results」，沒有給數字。

**C4. Dragoni, M., Villata, S., Rizzi, W., & Governatori, G. (2018). Combining Natural Language Processing Approaches for Rule Extraction from Legal Documents. In *AI Approaches to the Complexity of Legal Systems* (AICOL), LNCS 10791, 287–300.**
- DOI：https://doi.org/10.1007/978-3-030-00178-0_19
- 證據：**V2**（Crossref 書目）。效能數字取自 C7 的轉述（V1 二手）。
- 內容：結合 WordNet、句法規則與邏輯依存，從澳洲 Telecommunications Consumer Protections Code 抽取 DDL 規則。
- 關係：它是 C7 的金標準來源。
- 限制：C7 指出其召回率與 F1 跟它自己的計數不一致（見 §4）。

**C5. Camilleri 等人的 C-O Diagrams 研究（task 所指的「Camilleri et al. 2017」有兩個候選）。**
- (a) Camilleri, J. J., Grūzītis, N., & Schneider, G. (2016). Extracting Formal Models from Normative Texts. NLDB 2016, LNCS 9612, 403–408, DOI https://doi.org/10.1007/978-3-319-41754-7_40；擴充版 arXiv:1706.04997（2017）—**V2**（arXiv 摘要）。
- (b) Camilleri, J. J., & Schneider, G. (2017). Modelling and analysis of normative documents. *Journal of Logical and Algebraic Methods in Programming*, 91, 33–59, DOI https://doi.org/10.1016/j.jlamp.2017.05.002 —**V2**（書目）＋ **V3**（內容僅見於搜尋摘要）。
- 內容：(a) 用 Stanford Parser 依存結構加自訂規則，把句子拆成表格欄位，再轉成 C-O Diagram；摘要承認通常需要人工後編修。
- 關係：**半自動＋人工校正**的流程先例。
- 限制：摘要沒有量化評估數字。

**C6. Sancheti, A., Garimella, A., Srinivasan, B. V., & Rudinger, R. (2022). Agent-Specific Deontic Modality Detection in Legal Language. *EMNLP 2022*, 11563–11579.**
- DOI：https://doi.org/10.18653/v1/2022.emnlp-main.795
- 證據：**V2**（ACL Anthology 摘要）
- 內容：LEXDEMOD 合約語料，針對「各個當事人」標註其承擔的 deontic modality 與觸發詞。
- 關係：**支持「承擔者／相對人」必須與模態綁定標註**。
- 限制：標籤集、規模與 IAA 我都沒讀到。

**C7. Horner, E., Mateis, C., Governatori, G., & Ciabattoni, A. (2025). Toward Robust Legal Text Formalization into Defeasible Deontic Logic using LLMs. arXiv:2506.08899（v3, 2025-12-31，擴充版；task 稱 ASAIL，但 arXiv 頁未列出 venue）。**
- URL：https://arxiv.org/abs/2506.08899
- 證據：**V1（115k 字元讀前 100k）**
- 內容：LLM 管線（分段→few-shot chain-of-instructions→XML DDL→atom 名稱精煉），在 TCP Code §8.2.1(a)–(c) 上與 Dragoni 金標準比較。
- 關係：這是 **2025 年最具代表性的「LLM→可廢止義務邏輯」研究，可直接借用其六問評估法**（completeness、syntax、semantics、modality、preconditions、atom naming）。
- 限制：只有 22 個金標準片段；superiority（優先）關係「currently omitted due to limited occurrences in the dataset」（逐字 WebFetch）；temperature 0 仍出現非決定性輸出。

**C8. Guliani, K., Gill, D., Landsman, D., Eshraghi, N., Kumar, K., & Gondara, L. (2026). De Jure: Iterative LLM Self-Refinement for Structured Extraction of Regulatory Rules. arXiv:2604.02276.**
- URL：https://arxiv.org/abs/2604.02276
- 證據：**V1（158k 字元讀前 100k）**
- 內容：Markdown 正規化→LLM 拆成 rule units→LLM-as-judge 依 19 項準則評分→迭代修補。
- 關係：**可借用**其 rule unit 欄位（action、action object、method、conditions、constraints、exceptions、penalties、purpose、verbatim source span、targets、citations）作為欄位對照。
- 限制：**完全沒有人類金標準或人類驗證**，評估與下游比較都由 LLM 判斷（見 §7 Q3）。

**C9. Kaewsawee, P., Silpasuwanchai, C., & Anutariya, C. (2026). PolicyKG: An Agentic LLM Pipeline for Translating Institutional Policies into SHACL Knowledge Graphs. arXiv:2608.09028（投稿 IJCKG 2026 審查中）。**
- URL：https://arxiv.org/abs/2608.09028
- 證據：**V2**（arXiv 摘要）
- 內容：句子分為 obligation／permission／prohibition，轉成一階 deontic logic，再輸出 SHACL；以 YAML 詞彙表把謂詞接地到目標本體。
- 關係：**支持也提醒風險**。換領域只需換詞彙表，但詞彙不匹配時效能大跌。
- 限制：作者自稱只是單一語料的稽核結果，「not a proof of FOL sufficiency」（逐字 WebFetch）。

**C10. 規範衝突的 NLP：Aires, J. P., Granada, R., Monteiro, J., Barros, R. C., & Meneguzzi, F. (2019). Classifying Norm Conflicts using Learned Semantic Representations. arXiv:1906.02121.**
- URL：https://arxiv.org/abs/1906.02121
- 證據：**V2**
- 內容：在合約中把規範對的衝突分為 4 類。
- 關係：**與 §7 Q5 的臨床衝突偵測互為參照**。
- 限制：摘要沒列出類型名稱與數字。前作 Aires et al. 2017（*AI & Law* 25(4):397–428，DOI 10.1007/s10506-017-9205-x）只有 **V3**。

### D. 非法律（倫理／宗教／社會規範）文本

**D1. Forbes, M., Hwang, J. D., Shwartz, V., Sap, M., & Choi, Y. (2020). Social Chemistry 101: Learning to Reason about Social and Moral Norms. *EMNLP 2020*, 653–670.**
- DOI：https://doi.org/10.18653/v1/2020.emnlp-main.48
- 證據：**V2**
- 內容：292k 條 rules-of-thumb，沿 12 個維度共超過 450 萬筆標註（包括善惡判斷、moral foundations、預期文化壓力、預設合法性）。
- 關係：**最接近「日常倫理規範」的大型結構化資料，可作為 schema 比較物**。它的單位是評價句（例：「it is rude to run a blender at 5am」），不是 ADICO。
- 限制：資料來自群眾外包的日常情境，不是宗教或典籍文本。

**D2. Feder, Y. (2025). Using AI to identify moral categories in ancient taboo lists. *Humanities and Social Sciences Communications*, 12.**
- DOI：https://doi.org/10.1057/s41599-025-05509-0
- 證據：**V2**（DOAJ 記錄摘要）
- 內容：用 AI 從美索不達米亞、埃及、以色列的禁忌清單（會招致神罰的行為清單）歸納道德類別，再由人類與其他 AI 模型評估。
- 關係：**這是我找到最接近「LLM 處理宗教規範文本」的研究**，但它做的是類別歸納，不是逐條形式化。
- 限制：我沒讀全文，模型、文本與數字都未知。

**D3. Hutchinson, B. (2024). Modeling the Sacred: Considerations when Using Religious Texts in Natural Language Processing. *Findings of NAACL 2024*, 1029–1043.**
- DOI：https://doi.org/10.18653/v1/2024.findings-naacl.65
- 證據：**V2**
- 內容：一篇立場論文，談宗教文本進入 NLP 時的資料來源、文化脈絡與傳教用途等倫理問題。
- 關係：**提醒風險**，本研究的資料管線需要做倫理審視。

**D4. Abdelwahab, E. (2026). Computational Extraction of Legal Causes via al-Sabr wa al-Taqsim: A Set-Theoretic Formalization for Closed Fiqh Chapters. arXiv:2607.25605；*J. Academica* 15(1), 3–18.**
- 證據：**V2**
- 內容：給定一章 fiqh 的完整判決真值表，計算最小的規則生成元，產生「候選 'illa」，仍需法學家評估。
- 關係：顯示伊斯蘭法有形式化研究，但**不是 NLP 抽取**，也沒有評估。

**D5. Bulla, L., Gangemi, A., & Mongiovì, M. (2024). Do Language Models Understand Morality? Towards a Robust Detection of Moral Content. arXiv:2406.04143.**
- 證據：**V2**
- 內容：GPT-3.5 與 NLI 零樣本的道德價值偵測。
- 關係：屬於道德「價值」偵測，不是規範結構抽取。注意：搜尋摘要曾把它誤當成希伯來聖經的 LLM 偏誤研究，經查證後確認不是。

**D6. Stanford Encyclopedia of Philosophy, "Deontic Logic"（first published 2006-02-07; substantive revision 2021-03-11）。**
- URL：https://plato.stanford.edu/entries/logic-deontic/
- 證據：**V1（部分，149k 字元讀前 100k）**
- 內容：supererogation 與 permissible suboptimality「are plainly not representable in SDL」（逐字 WebFetch）。McNamara 的擴充把規範位置從 3 格擴到 12 格，加入褒貶後成為 84 格。Chisholm 的 contrary-to-duty 條件句無法忠實地以 SDL 表示。
- 關係：**直接支持**「勸導性／超義務規範」需要額外欄位。

**D7. Joerden, J. C. (2012). Deontological Square, Hexagon, and Decagon: A Deontic Framework for Supererogation. *Logica Universalis*, 6(1–2), 201–216.**
- DOI：https://doi.org/10.1007/s11787-012-0041-1
- 證據：**V2**（只讀書目）
- 內容：「可用於詮釋伊斯蘭法術語」這一說法只見於搜尋摘要（V3）。

### E. 可計算臨床指引（CIG）與建議強度

**E1. Peleg, M. (2013). Computer-interpretable clinical guidelines: A methodological review. *Journal of Biomedical Informatics*, 46(4), 744–763.**
- DOI：https://doi.org/10.1016/j.jbi.2013.06.009
- 證據：**V2**（Europe PMC 摘要；ScienceDirect 403）
- 內容：回顧 8 個主題：建模語言、知識擷取、EHR 整合、驗證、執行引擎、exception handling、維護、共享；另提及 patient-centric 與 distributed CIG。
- 關係：領域總覽。

**E2. Peleg, M., Tu, S., Bury, J., Ciccarese, P., Fox, J., Greenes, R. A., et al. (2003). Comparing Computer-interpretable Guideline Models: A Case-study Approach. *JAMIA*, 10(1), 52–68.**
- URL：https://pmc.ncbi.nlm.nih.gov/articles/PMC150359/ （DOI 10.1197/jamia.M1135）
- 證據：**V1**
- 內容：以兩份指引比較 Asbru、EON、GLIF、GUIDE、PRODIGY、PROforma 六種模型在 8 個面向上的差異。
- 關係：**可借用**以下要點：PROforma 與 PRODIGY 用「支持／反對的論證」建模決策；Asbru 把意圖（achieve／maintain／avoid）形式化。這些可作為「風險分級建議」與「目的欄位」的先例。
- 限制：六種模型都沒有建議強度或證據等級的構造。

**E3. Shiffman, R. N., Karras, B. T., Agrawal, A., Chen, R., Marenco, L., & Nath, S. (2000). GEM: A Proposal for a More Comprehensive Guideline Document Model Using XML. *JAMIA*, 7(5), 488–498.**
- URL：https://pmc.ncbi.nlm.nih.gov/articles/PMC79044 （DOI 10.1136/jamia.2000.0070488）
- 證據：**V1**
- 內容：conditional 建議寫成「If CONDITION then ACTION(s) {because REASON(s)}」，由 decision.variable、action、reason、flexibility、cost、link、reference、logic 構成。imperative 建議則用 must/should 等字。另有 evidence.quality、strength、method.evidence.grading/rating.scheme 等元素。
- 關係：**可借用**其 strength、evidence.quality、reason、cost（負擔）、flexibility（可選項）欄位。
- 限制：沒有正式的標記者間一致度評估。

**E4. Lomotan, E. A., Michel, G., Lin, Z., et al. (2010). How "should" we write guideline recommendations? Interpretation of deontic terminology in clinical practice guidelines: survey of the health services community. *Qual Saf Health Care*, 19(6), 509–513.**
- URL：https://pmc.ncbi.nlm.nih.gov/articles/PMC2982946 （PMID 20702437）
- 證據：**V1**
- 內容：見 §7 Q4 的數字。
- 關係：**直接支持**把「must/should/may」對應到連續的義務程度，並與建議強度連動。

**E5. Shiffman, R. N., Michel, G., Rosenfeld, R. M., & Davidson, C. (2012). Building better guidelines with BRIDGE-Wiz: development and evaluation of a software assistant to promote clarity, transparency, and implementability. *JAMIA*, 19(1), 94–101.**
- URL：https://pmc.ncbi.nlm.nih.gov/articles/PMC3240753 （DOI 10.1136/amiajnl-2011-000172）
- 證據：**V1**
- 內容：建議模板為 WHEN／WHO／OUGHT（義務程度）／To DO WHAT／To WHOM／WHY-HOW，並依證據品質與利害權衡提出 must/should/may。
- 關係：**這是健康領域中與「Conditional Norm」幾乎同構的既有模板（強力先例）**。
- 限制：只做可用性評估，沒有比較語義一致性。

**E6. HL7 (2024). *Clinical Practice Guidelines (CPG-on-FHIR) Implementation Guide*, v2.0.0 (STU2), FHIR R4, 2024-11-26.**
- URL：https://hl7.org/fhir/uv/cpg/ ；[CPGRecommendationDefinition](https://hl7.org/fhir/uv/cpg/StructureDefinition-cpg-recommendationdefinition.html)
- 證據：**V1（部分）**
- 內容：RecommendationDefinition 是 type 固定為 eca-rule 的 PlanDefinition。action.condition 的種類為 applicability/start/stop。擴充有 cqf-strengthOfRecommendation（example binding）、cpg-directionOfRecommendation（for/against，required binding）、cqf-qualityOfEvidence（example binding）、cpg-rating。邏輯以 CQL Library 撰寫。
- 關係：**可借用**「強度＋方向＋證據品質」三欄。
- 限制：強度與證據品質只是 example binding，標準並未強制使用 GRADE 代碼。

**E7. *GRADE Handbook*（GRADEpro GDT 線上版；編者與版本未在已讀部分核對）。**
- URL：https://gdt.gradepro.org/app/handbook/handbook.html
- 證據：**V1（部分：第 1、5 節）**
- 內容：「weak also known as conditional recommendations」；「strong recommendations can result from low or even very low confidence in effect estimates」（逐字 WebFetch）。證據確定性分 high／moderate／low／very low 四級。
- 關係：**術語警示**：GRADE 的「conditional」指的是弱建議，跟 IG 裡「帶條件」的意思不同。

### F. 指引互動、衝突與負擔

**F1. Boyd, C. M., Darer, J., Boult, C., Fried, L. P., Boult, L., & Wu, A. W. (2005). Clinical practice guidelines and quality of care for older patients with multiple comorbid diseases: implications for pay for performance. *JAMA*, 294(6), 716–724.**
- DOI：https://doi.org/10.1001/jama.294.6.716
- 證據：**V2**（Europe PMC 摘要）
- 關係：**支持**「多規範疊加會產生負擔與衝突」。

**F2. Dumbreck, S., Flynn, A., Nairn, M., Wilson, M., Treweek, S., Mercer, S. W., Alderson, P., Thompson, A., Payne, K., & Guthrie, B. (2015). Drug-disease and drug-drug interactions: systematic examination of recommendations in 12 UK national clinical guidelines. *BMJ*, 350, h949.**
- DOI：https://doi.org/10.1136/bmj.h949 （PMC4356453）
- 證據：**V1**
- 關係：**可借用其方法**：以外部權威知識庫（BNF）界定衝突的嚴重度，並由三人小組按傷害類型分類。

**F3. Zamborlini, V., Hoekstra, R., da Silveira, M., Pruski, C., ten Teije, A., & van Harmelen, F. (2016). Inferring recommendation interactions in clinical guidelines. *Semantic Web*, 7(4), 421–446.**
- DOI：https://doi.org/10.3233/SW-150212 ；VU 版本 PDF https://research.vu.nl/ws/files/1351030/2015SWJ.pdf
- 證據：**V1**（VU 版本 PDF）
- 內容：TMR4I 模型，建議被表示為「促進或避免某個狀態轉移（transition）」；互動類型見 §7 Q5。
- 關係：**可直接借用其衝突類型學**（矛盾／重複／替代）。
- 限制：作者名單與年份在不同來源間不一致（見 §4）。

**F4. Wilk, S., Michalowski, W., Michalowski, M., Farion, K., Hing, M. M., & Mohapatra, S. (2013). Mitigation of adverse interactions in pairs of clinical practice guidelines using constraint logic programming. *JBI*, 46(2), 341–353.**
- DOI：https://doi.org/10.1016/j.jbi.2013.01.002
- 證據：**V2**
- 內容：以 interaction operators 與 revision operators 加上 CLP，求出可行療法；只處理兩份指引。
- 關係：**可借用「偵測＋修正運算子」的二段式設計**。

**F5. Bilici, E., Despotou, G., & Arvanitis, T. N. (2018). The use of computer-interpretable clinical guidelines to manage care complexities of patients with multimorbid conditions: A review. *Digital Health*, 4, 1–21.**
- DOI：https://doi.org/10.1177/2055207618804927
- 證據：**V1**（相關段落）
- 內容：回顧 2011–2017 年文獻，納入 71 篇。

**F6. Xie, S., & Du, J. (2026). Neuro-Symbolic Resolution of Recommendation Conflicts in Multimorbidity Clinical Guidelines. arXiv:2604.17340（arXiv 註明為 AAAI-26 Bridge Program on Logic & AI）。**
- 證據：**V2**
- 內容：多代理 LLM 把指引文字轉成符號邏輯，再用 SAT 求解器檢查。資料為 12 份 SGLT2 抑制劑指引；90.6% 的衝突屬於 Local（來自共病交集）；F1 為 0.861。作者稱 SOTA LLM 直接偵測衝突會失敗。
- 關係：**這是 2026 年「LLM 抽取＋符號衝突檢查」的直接先例**。
- 限制：我沒讀全文，不知道驗證方式。

**F7. Yarnall, K. S., Pollak, K. I., Østbye, T., Krause, K. M., & Michener, J. L. (2003). Primary care: is there enough time for prevention? *AJPH*, 93(4), 635–641.** DOI https://doi.org/10.2105/ajph.93.4.635 —**V2**。

**F8. Østbye, T., Yarnall, K. S., Krause, K. M., Pollak, K. I., Gradison, M., & Michener, J. L. (2005). Is there time for management of patients with chronic diseases in primary care? *Ann Fam Med*, 3(3), 209–214.** DOI https://doi.org/10.1370/afm.310 —**V2**。

**F9. May, C., Montori, V. M., & Mair, F. S. (2009). We need minimally disruptive medicine. *BMJ*, 339, b2803.** DOI https://doi.org/10.1136/bmj.b2803 —**V2**（BMJ 頁開頭段落＋Europe PMC 記錄；全文付費牆）。

---

## 3. 欄位比較表

圖例：✔ 有明確構造；◐ 只能間接或部分表達；✘ 沒有；? 我沒驗證到（不代表沒有）。括號內為構造名稱。等級標在標準名後。

### 表 3-1：Conditional Norm 11 個核心欄位

| 標準（證據） | 承擔者 | 相對人／受益人 | 行為 | 條件 | 例外／可廢止 | 優先 | 權威／來源／管轄 | 時間效力 | 制裁 | 強度／等級 | 構成性規則 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **IG 2.0**（V1） | ✔ Attributes | ◐ Direct/Indirect Object | ✔ Aim(+Object) | ✔ Activation Condition / Execution Constraint＋Context 分類 | ◐ 以 [NOT]/[XOR] 與條件改寫，無可廢止語意 | ✘ 未見 | ◐ 可用構成性陳述描述職權；無出處欄位 | ◐ temporal context 描述行為時間，非效力期間 | ✔ Or else（垂直巢狀） | ◐ Deontic「continuum」，無固定刻度 | ✔ 構成性陳述 |
| **LegalRuleML**（V1 部分） | ✔ Bearer | ✔/◐ AuxiliaryParty | ◐ deontic spec 作用於 state/act | ✔ rule antecedent | ✔ defeasible/defeater | ✔ Override | ✔ Authority, LegalSource, Jurisdiction | ✔ TemporalCharacteristic（in force, efficacious） | ✔ Penalty/ReparationStatement | ◐ strict/defeasible 是邏輯強度；只有 O/F/P/Right | ✔ ConstitutiveStatement |
| **LKIF Core**（V1） | ◐ role/agent | ◐ Right | ✔ action 模組 | ◐ Qualified situation | ? | ? | ◐ Legislative_Body、powers | ◐ 一般時間本體 | ✘ 只在文字提及 | ✘ Obliged/Allowed | ◐ 定義以 OWL 類表達 |
| **Akoma Ntoso**（V1 部分） | ✘ | ✘ | ✘ | ✘ | ✘ | ✘ | ✔ FRBR、引用、出版 | ✔ lifecycle、@start/@end、版本 | ✘ | ✘ | ✘（文件層） |
| **ODRL 2.2**（V1） | ✔ assignee | ✔ assigner 等角色 | ✔ Action＋target Asset | ✔ Constraint/Refinement | ◐ 只有政策層衝突策略 | ◐ perm/prohibit/invalid | ◐ assigner；dc:coverage | ◐ dateTime constraint | ◐ consequence / remedy | ✘ | ✘ |
| **SBVR 1.5**（V1） | ◐ 隱含於詞彙 | ◐ | ◐ 規則要求 state of affairs | ✔ logical formulation | ◐ enforcement level 中的 override 類 | ✘ 未見 | ? | ? | ◐ 須另立規則 | ✔ enforcement level（strict…guideline）＋ obligation/necessity | ✔ definitional rules |
| **Catala**（V1） | ✘ | ✘ | ✘（計算值） | ✔ under condition | ✔ exception（可巢狀） | ✔ prioritized default logic | ✘ | ◐ date/duration 型別 | ✘ | ✘ | ◐ 以定義計算法律概念 |
| **FLINT**（V1，經 Bakker 2022；Lutz 2022） | ✔ Actor | ✔ Recipient | ✔ Act＋Object | ✔ Precondition | ◐ 以 fact frame 表達 | ✘ 未見 | ✔ Source；管轄 ✘ | ◐ creating/terminating postcondition | ◐ duty frame 的 enforcing act | ✘ | ◐ fact frame、創設 postcondition |
| **UFO-L**（V1/V2，驗證有限） | ✔ legal relator 兩端 | ✔ Hohfeld 對應關係 | ◐ | ? | ? | ◐ 以 Alexy 權衡為理論，未見構造 | ◐ power–subjection（V2 標題） | ? | ? | ✘ | ◐ legal fact 產生 relator |
| **DDL**（Horner 管線，V1） | ◐ atom 中的變數 X | ✘ | ◐ atom | ✔ antecedent | ✔ defeasible rules | ✔ superiority（但該研究省略） | ✘ | ✘ | ? | ✘ [O]/[P]/[F] | ✘ |
| **GEM**（V1） | ◐ 執行者隱含 | ? | ✔ action | ✔ decision.variable＋logic | ◐ flexibility | ✘ | ◐ reference（證據引用） | ? | ✘ 改用 benefits/risks/harms | ✔ strength＋evidence.quality | ? |
| **BRIDGE-Wiz**（V1） | ✔ WHO | ✔ TO WHOM | ✔ DO WHAT（279 個動詞） | ✔ WHEN（可判定性檢查） | ✘ 布林連接詞受限 | ✘ | ◐ 證據評估 | ✘ | ✘ | ✔ 強度→must/should/may | ✘ |
| **FHIR CPG RecommendationDefinition**（V1 部分） | ? | ? | ✔ action.definition | ✔ action.condition＋CQL | ◐ 可寫成條件 | ? | ? | ? | ✘ | ✔ strength / direction / quality / rating | ✘ |
| **Social-Chem RoT**（V2） | ◐ 隱含 | ✘ | ✔ | ◐ 情境 | ✘ | ✘ | ✘ | ✘ | ✘ | ◐ 社會評價、文化壓力 | ✘ |

### 表 3-2：Conditional Norm 可能需要的擴充欄位

| 標準 | 證據確定性 | 理由／目的 | 成本／負擔 | ought-to-be／德性／態度 | 勸導／超義務（recommended/discouraged） | 規範間衝突機制 | 原始用途 |
|---|---|---|---|---|---|---|---|
| IG 2.0（V1） | ✘ | ✔ Context: Purpose/Function（屬於「Aspirational Context」） | ✘ | ✘ Aim 必須是行動 | ◐ Deontic 連續體 | ✘ 只有邏輯組合 | 政策文本的社科編碼 |
| LegalRuleML（V1 部分） | ✘ | ? | ✘ | ◐ deontic spec 可作用於「state」 | ✘ | ✔ Override＋可廢止 | 法律規則交換與推理 |
| SBVR（V1） | ✘ | ? | ✘ | ◐ obligation 作用於 state of affairs | ◐ advice of permission；enforcement level「guideline」 | ◐ | 企業規則 |
| LKIF Core（V1） | ✘ | ✘ | ✘ | ◐ norm 可以只有評價、沒有指令 | ✘ | ? | 法律知識交換 |
| ODRL（V1） | ✘ | ? | ✘ | ✘ | ✘ | ✔ 政策層衝突策略 | 內容／服務使用政策 |
| Catala（V1） | ✘ | ✘ | ✘ | ✘ | ✘ | ✔ 優先預設邏輯，未決衝突會報錯 | 可執行法律計算 |
| FLINT（V1） | ✘ | ✘ | ✘ | ✘ 只有 ought-to-do | ✘ | ? | 法律詮釋 |
| GEM（V1） | ✔ evidence.quality | ✔ reason | ✔ cost | ✘ | ◐ strength＋flexibility | ✘（link 只記錄關係） | 指引文件標記 |
| BRIDGE-Wiz（V1） | ✔ 證據品質評估 | ✔ WHY/HOW | ✘ | ✘ | ✔ must/should/may，限制「consider」 | ✘ | 撰寫指引建議 |
| FHIR CPG（V1 部分） | ✔ cqf-qualityOfEvidence | ✔ action.reason / documentation | ? | ✘ | ✔ strength＋direction（for/against） | ? | 可執行的臨床決策支援 |
| TMR4I（V1） | ✘ | ✔ 建議＝促進或避免某個 transition | ✘ | ✘ | ✘ | ✔ 矛盾／重複／替代，外部知識庫用 DrugBank | 多重疾病指引互動 |
| Social-Chem（V2） | ✘ | ✘ | ✘ | ◐ 評價句 | ◐ | ✘ | 社會常識推理 |

**表的判讀（推論）**：
- 單就欄位覆蓋，LegalRuleML 最完整（11 欄中 8 欄 ✔；相對人為 ✔/◐；行為與強度為 ◐）。
- IG 2.0 是最適合「人工從異質文本編碼」的方案，因為它容許無制裁的 norm 與 strategy，有 Purpose 欄位，也有工具與編碼指引。
- 臨床標準獨有證據確定性、方向、成本與理由等欄位。
- 所有標準都缺少德性／態度（ought-to-be 的性格狀態）與原則權衡。

---

## 4. 引用追蹤發現

1. **Horner et al. 2025 → Dragoni et al. 2017/2018（後向）。** Horner 重算 Dragoni 的金標準：他們在 §8.2.1(a)–(c) 數出 69 個 atom 與 52 條 rule，而 Dragoni 報告 65 個 term 與 36 條 rule。以 52 條為分母時，Dragoni 報告的規則召回率 91.67% 重算後只有 63.46%。Horner 明說 Dragoni 的召回率與 F1「do not match their own counts」（[Horner et al.](https://arxiv.org/abs/2506.08899)，V1）。**這意味著較早的規範抽取數字可能偏高，引用時應謹慎。**
2. **Rice et al. 的兩個版本數字不同。** 較早手稿（NSF PAR 10170557）：神經網路準確率 0.74、XGBoost 0.73，測試集中 Or/Else 只有 3 個，P/R 皆 0.33。出版版本（PAR 10284681，DOI 10.1111/padm.12711）：SVM 0.70（MCC 0.54）、三層神經網路 0.74（MCC 0.61），Or/Else 有 9 個，三層神經網路的 recall 只有 0.22。兩版內文都寫訓練集為 8,320 個詞，表格註腳卻寫 8,120（V1）。**應以出版版本為準。**
3. **IG 方法譜系**：Crawford & Ostrom 1995 → Siddiki et al. 2011（加入 oBject，信度門檻 ≥80%）→ Brady et al. 2018（CBIE 指引）→ Frantz & Siddiki IG 2.0（2020–2024）→ IG Parser（2025）。另有一條分支：Watkins & Westphal 2016 把 IG 用在口述的「rules-in-use」，但 CBIE 指引明說其方法並非為不成文制度設計（V1/V2）。
4. **臨床 deontic 措辭譜系（Shiffman 團隊）**：GEM 2000（strength / evidence.quality 元素）→ Lomotan 2010（讀者對 must/should/may 的義務感知）→ BRIDGE-Wiz 2012（依 Lomotan 建議 deontic 用語）（V1）。這是**健康領域把 deontic 強度、證據與建議模板串起來的完整先例**。
5. **CIG 模型間的關係**：Peleg 2003 指出 GLIF 的表達式語言最初基於 Arden Syntax；GEM 式的文件屬性在研究後被加入 GUIDE 與 GLIF（V1）。FHIR CPG（2024）以 cqf 擴充承接強度、方向與證據品質，但只給 example binding（V1）。
6. **多重疾病衝突譜系**：Boyd 2005（質性案例）→ Dumbreck 2015（系統性計數）→ CIG 偵測與修正：Wilk/Michalowski 2013（CLP）→ Michalowski 2014 的 FOL 擴充（僅 V3）；TMR4I（Zamborlini 2016）與 Jafarpour（OWL/SWRL）及 Lopez-Vallverdu（規則式合併）比較；Bilici 2018 綜述提到 GLINDA 與 Anselma/Piovesan/Terenziani 的時間互動研究；Xie & Du 2026（LLM＋SAT）。
7. **時間與負擔譜系**：Yarnall 2003（預防服務，每日 7.4 小時）→ Østbye 2005（10 種慢性病，每日 3.5 小時，病情未控制時升到 10.6 小時）→ May, Montori & Mair 2009（treatment burden、minimally disruptive medicine）（V2）。
8. **Catala → Lawsky 與 Brewka**：Catala 採用 prioritized default logic，並引用 Lawsky 的主張，認為此類 default logic 最適合表達法律（V1）。
9. **同一社群重疊**：Governatori 同時是 LegalRuleML 編輯、DDL 作者、Dragoni 2018 與 Horner 2025 的共同作者（V1/V2）。好處是 DDL 與 LegalRuleML 之間有現成的轉換傳統；風險是評估語料與金標準高度集中在同一份 TCP Code。
10. **書目不一致**：TMR4I 在 Crossref 記為 *Semantic Web* 7(4):421–446（2016），作者 6 人（含 van Harmelen）；VU 典藏 PDF 封面卻只列 5 人，並標 2015。引用時應以 Crossref 為準並註明（V1/V2）。

---

## 5. 對可行性與新穎性的證據（正反並陳）

### 支持可行性
- **有現成且近乎同構的模板。** BRIDGE-Wiz 的 WHEN／WHO／OUGHT／DO WHAT／TO WHOM／WHY-HOW 與「Conditional Norm」幾乎一一對應，並已被 5 個國家級指引小組使用（[Shiffman 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3240753)，V1）。IG 2.0 則提供跨領域編碼的語法與原子化規則（[codebook](https://arxiv.org/abs/2008.08937)，V1）。
- **欄位覆蓋已高。** LegalRuleML 原生有承擔者、輔助當事人、條件、可廢止性、Override、Authority、Jurisdiction、時間效力、罰則與構成性陳述（[OASIS](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/legalruleml-core-spec-v1.0.html)，V1 部分）。
- **分級 deontic 有多個獨立先例。** IG 2.0 把 Deontic 定義為連續體（V1）；SBVR 有 enforcement level，示例刻度的最後一級是「guideline（suggested, but not enforced）」（V1）；O'Neill 2017 用機率表示模態程度（V2）；Lomotan 2010 的實證顯示「must」中位數 100、「may」37、「may consider」33（V1）；FHIR 與 GEM 都有強度與證據欄位（V1）。
- **IG 能處理非法律規範。** Watkins & Westphal 從訪談中抽出 norms 並發現其重要性（V2）；IG Parser 的摘要把 informal norms 列入適用範圍（V2）。
- **跨規範系統比較所需的衝突類型學與負擔指標已成熟。** 包括 TMR4I 的矛盾／重複／替代（V1）、單一行動與多行動互動（Bilici，V1）、Dumbreck 以外部知識庫界定嚴重度（V1），以及時間負擔的量化先例（Yarnall、Østbye，V2）。
- **LLM 抽取在小型法律語料上已接近或超過舊系統。** Horner 的完整規則對應 F1 最高 0.74，舊系統 Dragoni 為精確率 58.54%、召回率 66.67%；deontic 標籤在其實驗中全部正確（V1）。

### 削弱可行性
- **人工信度偏弱，而且衡量方法粗糙。** IG 實務只用簡單百分比一致，門檻約 ≥80%；指引自承 Krippendorff α 與 Cohen's κ「difficult and may not be appropriate」。構成性語法「may require further development to attain satisfactory reliability」（[Brady et al. 2018](https://globalfutures.asu.edu/cbie/wp-content/uploads/sites/25/2023/11/CBIE_WP_2018-006-1.pdf)，V1 逐字）。Rice et al. 也承認，兩位受訓編碼者在詞級達到約 75% 一致就算「largely successful」（V1 逐字）。
- **自動編碼品質有限。** IG 詞級準確率為 0.70–0.74；Attribute 的 recall 只有 0.36–0.62；Or/Else 的 recall 只有 0.00–0.22（V1）。對本研究而言，「誰」與「制裁」恰好是最需要的欄位。
- **LLM 評估方法薄弱。** De Jure 沒有人類金標準，評分與下游比較都由 LLM 判定（V1）。Horner 只有 22 個金標準片段，而且省略了優先關係（V1）。PolicyKG 換到租約語料後 Macro-F1 跌到 0.370（V2）。Chalkidis 的資料只有單一標註者、不公開、也沒有 IAA（V1）。
- **邏輯表達力有已知硬限制。** SDL 無法表示 supererogation 與 contrary-to-duty（SEP，V1 部分）；FLINT 只能表達 ought-to-do（V1）；IG 的 Aim 必須是行動（V1）；Catala 不是義務模型（V1）。宗教與倫理文本大量出現的德性、態度（「要謙卑」）與勸導性規範，正落在這些限制上。
- **強度欄位缺乏標準化。** FHIR 的強度與證據品質只有 example binding（V1）；Lomotan 發現多數用語的 IQR 寬而且彼此重疊（V1）；GRADE 的強建議可以建立在低確定性證據上（V1 部分）。換言之，「措辭強度」「證據確定性」「推薦方向」是三個互相獨立的維度，不能合成一個分數。
- **衝突偵測依賴領域外部知識庫**（DrugBank、BNF；V1）。宗教與倫理領域沒有對應的「交互作用資料庫」；而且倫理衝突常是價值權衡（UFO-L 的 Alexy 背景，V1），不是邏輯矛盾。
- **術語碰撞。** GRADE 的「conditional recommendation」指的是弱建議（V1 部分），與本研究「Conditional Norm」中「conditional」指帶條件的意思衝突，最終報告必須釐清。

### 新穎性
- **我沒有找到任何研究**把宗教、世俗倫理與公衛指引規範放進同一個 schema，再比較覆蓋度、密度或衝突。也沒有找到把 ADICO、LegalRuleML 或 DDL 抽取方法用在宗教或倫理典籍並做評估的研究。這是「未找到」而不是「不存在」，因為搜尋有限。
- 最接近的鄰近研究有：Feder 2025（AI 從古代禁忌清單歸納道德類別，V2）、Social Chemistry 101（日常規範評價句，V2）、Watkins & Westphal（IG 用於口述規範，V2）、Abdelwahab 2026（fiqh 集合論形式化，無評估，V2），以及臨床多重疾病衝突研究（同一領域內）。
- **推論**：表示法與抽取法本身都不新，新穎之處在「跨系統比較」。若要宣稱方法上的新貢獻，比較可能的點是：①一套同時容納法律式 deontic、臨床式強度／證據、以及德性／勸導的分級模態；②跨系統的衝突類型學（邏輯矛盾、重複、替代、資源／時間負擔）。

---

## 6. 未能驗證的線索

| 線索 | 現況 | 建議查證 |
|---|---|---|
| Siddiki et al. 2011 的 IG 信度數字，以及「人類編碼者最難的是 Attributes」 | V3（搜尋摘要）；開放典藏下載得到的是 HTML，不是 PDF | 讀 PSJ 全文 DOI 10.1111/j.1541-0072.2010.00397.x |
| LLM 做 IG 編碼的評估（華沙大學 2024 年 1 月講座：few-shot LLM 做 IG 編碼） | V3，只見講座預告 | 搜尋該團隊後續論文 |
| 用 semantic role labeling 自動編碼非營利法規的 IG（宣稱與人工「strong agreement」） | V3；PAR 10451010 已下架 | 找原始期刊論文 |
| 「ig-tagger」工具 | 沒找到；可能不存在或名稱不同 | 向 IG 社群（IGRI）確認 |
| Horner et al. 的 venue「ASAIL」 | arXiv 頁未列 venue | 查 ASAIL 2025 議程 |
| Aires et al. 2017（*AI & Law* 25(4):397–428）用 CNN 偵測規範衝突，約 85% 準確率（以人工植入衝突的資料做 10-fold） | V3 | 讀全文 DOI 10.1007/s10506-017-9205-x |
| Arden Syntax 的 MLM 結構（maintenance／library／knowledge／resources；evoke／logic／action slots），以及 Edition 3.0（2023-12，Trial） | V3；HL7 wiki 憑證過期 | 讀 HL7 官方規格 |
| Michalowski et al. 2014 AMIA 的 FOL 擴充，以及其對 CLP 限制（無法表示劑量等物件屬性）的說明 | V3 | 讀 PMC4419977 |
| Bowles et al. 2019 的衝突偵測框架（定理證明器＋約束求解器）；GoCom（PROforma 目標、偵測範圍限於「開始與停止同一藥物」與生理效應衝突） | V3 | 讀 Lancaster eprint 185151 與 JBI 2020 論文（10.1016/j.jbi.2020.103587） |
| 多代理 LLM 規劃多重疾病療法（arXiv 2507.10911）；ConflictMedQA（arXiv 2505.07968，涵蓋 7 個模型、4,290 個情境） | V3 | 讀 arXiv 摘要 |
| 用希伯來聖經（十誡、約拿書）測 LLM 的倫理與神學偏誤（HIPHIL Novum，tidsskrift.dk） | V3（曾被搜尋摘要誤配到 arXiv 2406.04143） | 讀 https://tidsskrift.dk/hiphilnovum/article/view/143407 |
| 伊斯蘭法五分類（wajib／mandub／mubah／makruh／haram）的 deontic 形式化（Ibn Ḥazm 重構、Mabrouk 2017 的混合推論系統）；Joerden 2012 decagon 可詮釋伊斯蘭法術語 | V3／V2 書目 | 讀 HAL halshs-01808440 與 Joerden 全文 |
| FLINT／Calculemus 的目的是「比較不同詮釋」 | V3（搜尋摘要） | 讀 van Doesburg & van Engers 2016/2019 全文 |
| FHIR recommendation-strength / evidence-quality 的代碼表 | 抓取時頁面只回傳重新導向通知 | 查 terminology.hl7.org 的 CodeSystem 頁 |
| LKIF 規則層（非 Core 本體）對例外與優先的支援 | 未讀 | 讀 Estrella LKIF 規格 D1.1 |
| GEM「超過 100 個元素」，以及每個元素都有「source」屬性 | V3（搜尋摘要；我讀的 PMC 全文段落未見） | 再讀 GEM 全文的元素表 |

---

## 7. 逐題發現（researcher.md 格式）

### Q1. Institutional Grammar：ADICO、IG 2.0、陳述類型、原子化、信度、自動編碼

#### Takeaway
IG 2.0 是目前最適合人工把異質規範文本拆成「誰、模態、做什麼、何時、否則」的方案，同時涵蓋規制性與構成性陳述，並有明確的原子化與巢狀規則。但它的人工信度以 ≥80% 的簡單百分比一致為慣例；自動編碼只有 0.70–0.74 的詞級準確率，而且最弱的正好是 Attributes 與 Or else。

#### Cited Findings
- 依 Crawford & Ostrom 1995，制度陳述分為 rules、norms、shared strategies 三類 — [Cambridge 摘要](https://www.cambridge.org/core/journals/american-political-science-review/article/grammar-of-institutions/7D37CD3BC5ED2D9FD57D2EE292958F47)（V2）。Rice 手稿逐字（pdftotext）轉述：「Strategies … convey actions, actors associated with those actions, and temporal, spatial, and procedural conditions of actions. Norms, convey all of this information, as well as indicate whether actions are required, allowed, or forbidden. Rules … also specify incentives for action/inaction.」 — [Rice et al. 手稿](https://par.nsf.gov/servlets/purl/10170557)（V1）。
- IG 2.0 的必要與充分成分，逐字（pdftotext）：「To qualify as a complete regulative institutional statement, the statement must at least contain Attributes, Aim, and Context components (necessary components; however, they can be contextually implied or inferred). The Object, Deontic, and Or else components are deemed sufficient components.」構成性陳述的必要成分則是 Constituted Entity、Constitutive Function、Context — [IG 2.0 Codebook](https://arxiv.org/abs/2008.08937)（V1）。
- Deontic 的定義，逐字（pdftotext）：「A prescriptive or permissive operator that defines to what extent the action of an institutional statement is compelled, restrained, or discretionary. In institutional statements varying levels of prescriptiveness or strength thereof are represented with different terms or language that situate along a continuum.」構成性的 Modal 也是連續體 — [IG 2.0 Codebook](https://arxiv.org/abs/2008.08937)（V1）。
- Context 分為 Activation Condition（預設「under all conditions」）與 Execution Constraint（預設「no constraints」）。分類法包含 Temporal（時點、時段、頻率）、Spatial、Domanial（活動／主題／存在領域）、Procedural（順序、方法）、Aspirational（Purpose/Function）、Situational（State、Event） — [IG 2.0 Codebook §2.1、§5.1](https://arxiv.org/abs/2008.08937)（V1）。
- 原子化規則，逐字（pdftotext）：原子陳述是「a statement of regulative or constitutive kind that contains the corresponding necessary components, alongside potential optional components other than the Or else, and in which none of the components contains multiple values (component-level combinations) or is otherwise nested」。多個 aim 或 object 要拆成以 [AND]／[OR]／[XOR] 連接的水平巢狀；「陳述 A＋違反 A 的制裁陳述 B」則以垂直巢狀表示，A 稱 monitored statement，B 稱 consequential statement — [IG 2.0 Codebook §2.2](https://arxiv.org/abs/2008.08937)（V1）。
- 陳述類型的判別依賴詮釋。codebook 提供 regulative／constitutive 判別啟發法、hybrid 與 polymorphic 陳述，並區分 narrow／wide 詮釋範圍。codebook 承認若詮釋不一致，「can lead to reliability challenges」，並建議做「small-scale inter-coder reliability tests」；全文中我沒找到任何信度數字 — [IG 2.0 Codebook §2.5、§4.4.4](https://arxiv.org/abs/2008.08937)（V1，依全文關鍵字比對）。
- 人工信度慣例，逐字（pdftotext）：「coder agreement is generally assessed through simple percent agreement … intercoder agreement ≤85% is evidence of low coder agreement … Basurto et al. (2010) and Siddiki, et al. (2011) set acceptable intercoder agreement at ≥80%」。指引也承認 κ 與 α「difficult and may not be appropriate」；constitutive syntax「may require further development to attain satisfactory reliability」；方法「were not developed for application to unwritten institutions (aka rules-in-use)」 — [Brady et al. 2018](https://globalfutures.asu.edu/cbie/wp-content/uploads/sites/25/2023/11/CBIE_WP_2018-006-1.pdf)（V1）。注意：同一段落同時寫「≤85% 為低一致」和「≥80% 可接受」，兩個門檻彼此不一致，可見 IG 社群對信度標準並無共識。
- 自動編碼（出版版）的設定：19 份食品政策文件（資料來自 Siddiki 2014），共 7,848 個特徵，測試集 922 個詞。
  - SVM：準確率 0.70，MCC 0.54。Aim P/R .95/.57；Attribute .85/.36；Condition .67/.66；Deontic .97/.80；Object .66/.83；Or/Else .00/.00（n=9）。
  - 三層神經網路：準確率 0.74，MCC 0.61。Aim .89/.80；Attribute .62/.62；Condition .71/.68；Deontic .95/1.00；Object .74/.79；Or/Else .50/.22。
  - 比較基準：隨機猜測 0.32；全部猜 Object 的 Zero Rule 為 0.43。
  - 作者逐字：「were one to train two coders in the IG … achieving agreement on approximately 75 per cent of all classified terms would be deemed largely successful」
  - 來源：[Rice et al. 2021](https://doi.org/10.1111/padm.12711)；[PAR 版](https://par.nsf.gov/servlets/purl/10284681)（V1）。
- 自動映射使用 Universal Dependencies：Attribute←nsubj／nsubjpass／csubj；Deontic←aux；Aim←root 等；Condition←nmod／advmod／xcomp／ccomp／advcl；Or else 沒有對應的依存標籤 — [Rice et al. 表 1](https://par.nsf.gov/servlets/purl/10284681)（V1）。
- Siddiki et al. 2011 新增 oBject 成分（ABDICO） — [Crossref 摘要](https://doi.org/10.1111/j.1541-0072.2010.00397.x)（V2）。
- IG 已用於訪談與參與觀察資料，結果發現 norms 普遍而且重要 — [Watkins & Westphal](https://doi.org/10.1111/psj.12139)（V2）。
- IG Parser／IG Script 支援三層輸出，摘要把 informal norms 列入適用範圍 — [arXiv 2505.13393](https://arxiv.org/abs/2505.13393)（V2）。

#### Inferences
- 依 Crawford & Ostrom 的分類，宗教與倫理規範中許多屬於「norm」（有 deontic、無正式 Or else），也有屬於「strategy」的。如果 Conditional Norm 把「制裁」設為必填，就會把它們錯歸類。建議把制裁設為可選欄位，並區分制裁來源：法律、神罰、社會、健康後果。
- IG 的「Context＝必要成分，但可隱含」與「預設 under all conditions」對比較研究很有用：可以把「無條件規範」與「條件未寫明」區分開來，前提是編碼時必須標註「隱含／推論」。
- 自動編碼最弱的成分（Attribute、Or else）正好是比較研究最在意的「誰」與「後果」。預期需要人工主導，並以 LLM 輔助、人工校正。

#### Gaps
- 我沒找到經同儕審查、以 LLM 做 IG 編碼並與人工比較的評估（截至 2026-11）。
- 我沒拿到 Siddiki 2011 與 Basurto 2010 的原始信度數字，也沒找到任何使用 chance-corrected 指標（κ、α）的 IG 研究。
- 沒讀到 Frantz & Siddiki 2021 的 PA 全文。

### Q2. 法律知識表示標準的欄位比較

#### Takeaway
LegalRuleML 是欄位最完整的「目標表示」。Catala 與 DDL 提供「一般規則＋例外＋優先」的形式語意。ODRL、SBVR、Akoma Ntoso 各自只覆蓋某一層：ODRL 管使用政策，SBVR 管業務規則與強制強度，AKN 管文件、來源與版本。沒有任何一個法律標準表示「證據確定性」或「勸導／超義務」。

#### Cited Findings
- LegalRuleML（OASIS Standard 2021-08-30）的定義（逐字 WebFetch）：
  - Bearer：「a role in a Deontic Specification to which the Deontic Specification is primarily directed」；AuxiliaryParty：「a role … to which the Deontic Specification is related」。
  - Override：「an indication that a Legal Rule takes precedence over another Legal Rule」。
  - Authority：「a person or organization with the power to create, endorse, or enforce Legal Norms」；Jurisdiction：「a geographic area or subject-matter over which an Authority applies its legal power」。
  - ConstitutiveStatement：「defines concepts and does not prescribe behaviors」，而且不能有 deontic 結論。
  - 另有 PenaltyStatement、ReparationStatement、TemporalCharacteristic（法律狀態如 in force、efficacious）、strength（defeasible／strict／defeater）。
  - 來源：[LegalRuleML spec](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/legalruleml-core-spec-v1.0.html)（V1 部分）
- ODRL 2.2 有 Permission／Prohibition／Duty、assigner/assignee、Constraint（三元結構、合取）、Refinement、consequence、remedy；conflict 有 perm、prohibit、invalid，預設 invalid；管轄僅以 dc:coverage 表示；沒有強度或構成性規則 — [W3C ODRL](https://www.w3.org/TR/odrl-model/)（V1）。
- SBVR 1.5 區分 behavioral 與 definitional 規則，以可能世界語意定義 obligation 與 necessity，並有 enforcement level 刻度（strict 到 guideline）；制裁與行動在範圍之外 — [OMG SBVR 1.5](https://www.omg.org/spec/SBVR/1.5/)（V1）。
- Akoma Ntoso v1.0 提供 FRBR 元資料、lifecycle 與事件、@start／@end／@status 效力、修正分析；已讀部分沒有 deontic 建模 — [OASIS AKN](https://docs.oasis-open.org/legaldocml/akn-core/v1.0/akn-core-v1.0-part1-vocabulary.html)（V1 部分）。
- Catala 以 prioritized default logic 表達例外與例外之例外；多個例外同時成立時會報衝突錯誤；內建 date／duration 型別；在法國家庭津貼的官方實作中找到差異 — [Merigoux et al. 2021](https://arxiv.org/abs/2103.03198)（V1）。
- LKIF Core 以 qualification 建模規範（Allowed／Disallowed；Obligation 與 Prohibition 等價），並明說道德評價可以不帶指令 — [Hoekstra et al. 2007](https://ceur-ws.org/Vol-321/paper3.pdf)（V1）。
- FLINT 的 act frame 欄位為 Act／Actor／Object／Recipient／Precondition／Creating 與 Terminating postcondition／Source — [Bakker et al. 2022](https://ceur-ws.org/Vol-3256/km4law1.pdf)（V1）。duty frame 由創設、執行、終止三個 act 構成，且只能表達 ought-to-do — [Lutz 2022](https://arxiv.org/abs/2212.05893)（V1）。
- UFO-L 以 relator 建模 Hohfeld 法律關係，理論基礎含 Alexy；在 128 篇法律核心本體研究中，只有 35 篇（約 27%）直接以法理論為原始來源 — [Griffo 2015](https://www.scitepress.org/Papers/2015/56477/56477.pdf)（V1）。

#### Inferences
- 建議的分工：**IG 2.0 作「人工編碼層」**，**LegalRuleML 類的元資料作「推理與交換層」**（Authority、Jurisdiction、TemporalCharacteristic、Override），**Akoma Ntoso 或 FRBR 作「來源與版本層」**（同一部經典的不同譯本與版本，對應 Work／Expression），**Catala 或 DDL 的語意作「例外與優先」的形式化依據**。
- LegalRuleML 的「strength」不能當成規範強度使用。「must／should／may」或「wajib／mandub／mubah」需要另設一個有序的模態欄位。

#### Gaps
- LegalRuleML 與 AKN 規格只讀了部分。SBVR 對時間與來源的處理、LKIF 規則層、UFO-L 的完整形式定義都沒有驗證。
- 我沒找到「把同一組規範同時編成 IG 與 LegalRuleML 並比較」的實證研究。

### Q3. Deontic NLP 與規範抽取（含 2024–2026 年 LLM 研究）；是否已應用於宗教或倫理文本

#### Takeaway
合約與法規上的 deontic 句子分類已達中高水準（合約 macro-F1 0.89；金融法規準確率 82.33%）。LLM 轉成 DDL、SHACL 或結構化規則的管線在 2025–2026 年快速出現，但評估語料小、金標準少，甚至只用 LLM 當裁判。把這些方法用到宗教或倫理文本並正式評估的研究，我沒有找到；最接近的是 Feder 2025 的禁忌清單類別歸納與 Social Chemistry 的評價句資料集。

#### Cited Findings
- **Chalkidis et al. 2018**：資料為 100 份英文服務合約，切成 6,385／1,595／1,420 個條文段（train/dev/test），共 31,545／8,036／5,563 個句子或條款，分 6 類。H-BILSTM-ATT 的 macro-F1 為 0.89、micro-F1 為 0.95；Obligation F1 0.90、Prohibition F1 0.84；基線 BILSTM 的 macro-F1 為 0.70。逐字（pdftotext）：「Each section was annotated by a single law student (5 students in total). All the annotations were checked and corrected by a single paralegal expert」；「the dataset is currently not available due to confidentiality issues」 — [ACL P18-2041](https://aclanthology.org/P18-2041)（V1）。
- **O'Neill et al. 2017**：準確率 82.33%，以校準機率表示隸屬程度 — [DOI](https://doi.org/10.1145/3086512.3086528)（V2）。
- **Wyner & Peters 2011**：以 GATE 規則抽取 CFR 中的條件規則與 deontic 規則，摘要只有「initial results」 — [DOI](https://doi.org/10.3233/978-1-60750-981-3-113)（V2）。
- **Dragoni et al. 2018**（數字經 Horner 轉述）：term 精確率 83.05%；rule 精確率 80.49%、召回率 91.67%（F1 0.86）；完整規則精確率 58.54%、召回率 66.67%；deontic 標註正確率 95.92% — [Horner et al.](https://arxiv.org/abs/2506.08899)（V1 二手）。
- **Camilleri et al.**：用 Stanford Parser 依存結構加規則抽取表格，再轉成 C-O Diagram，通常需要人工後編修 — [arXiv 1706.04997](https://arxiv.org/abs/1706.04997)（V2）。
- **LEXDEMOD**：在合約中針對各當事人標註 deontic modality 與觸發詞 — [EMNLP 2022](https://doi.org/10.18653/v1/2022.emnlp-main.795)（V2）。
- **Horner et al. 2025（LLM→DDL）**，語料為 TCP Code §8.2.1(a)–(c)：
  - 結果：term F1 最高 0.82（DeepSeek-R1 0528＋refinement）；rule counterpart F1 最高 0.82（fine-tuned GPT-4.1 與 o3＋refinement）；完整規則對應精確率最高 76.92%、召回率最高 75.00%、F1 最高 0.74（o3＋refinement）；deontic 標籤在其實驗中 100% 正確。
  - 錯誤類型：幻覺 atom、模態錯誤（早期 prompt 把 permission 寫成 obligation）、and／or 混淆、多餘前提、atom 命名不一致或過長、XML 輸出殘缺、合併了應分開的規則、跨條文參照失效、微調後過擬合。
  - 方法限制：一對一比對會懲罰合理的額外規則。
  - 來源：[arXiv 2506.08899](https://arxiv.org/abs/2506.08899)（V1 部分）
- **De Jure 2026**：
  - 語料：SEC Investment Advisers Act（約 50 節）、EU AI Act（113 節）、HIPAA Privacy Rule（約 30 節）。
  - 評分：19 項 LLM-judge 準則，1–5 分。GPT-5-mini 在 SEC 4.85、HIPAA 4.76、EU AI Act 4.71；Llama-3.1-8B 在 SEC 4.74。
  - 下游比較：在 HIPAA 上對 Datla et al. 2025 的勝率為 73.75（k=1）、77.42（k=5）、84.00（k=10），由 LLM 判定。
  - 論文主張無需人類標註，也沒有報告人類驗證或 judge 與人類的一致度。
  - 來源：[arXiv 2604.02276](https://arxiv.org/abs/2604.02276)（V1 部分）
- **PolicyKG 2026**：分類準確率 86.9%；SHACL shape F1 0.866；GDPR 詞彙表使屬性精確對齊從 1/15 升到 11/15；租約語料 Macro-F1 0.370；稽核 443 條規則，未發現二階以上構造 — [arXiv 2608.09028](https://arxiv.org/abs/2608.09028)（V2）。
- **非法律文本**：
  - Social Chemistry 101：292k 條 RoT、12 個維度、超過 450 萬筆標註 — [EMNLP 2020](https://doi.org/10.18653/v1/2020.emnlp-main.48)（V2）。
  - Feder 2025：AI 從古代近東禁忌清單歸納道德類別，經人類與 AI 評估，作者稱 AI 有「human-like competence」 — [HSSC](https://doi.org/10.1057/s41599-025-05509-0)（V2）。
  - Hutchinson 2024：宗教文本用於 NLP 的倫理問題 — [Findings NAACL](https://doi.org/10.18653/v1/2024.findings-naacl.65)（V2）。
  - Abdelwahab 2026：fiqh 的集合論形式化，無評估 — [arXiv 2607.25605](https://arxiv.org/abs/2607.25605)（V2）。
  - Bulla 2024：道德價值的零樣本偵測 — [arXiv 2406.04143](https://arxiv.org/abs/2406.04143)（V2）。

#### Inferences
- LLM 在「分辨模態」上已很可靠（Horner 100%、PolicyKG 86.9%），難點在「切分」「條件與例外的邊界」「跨條文參照」與「術語一致性」。宗教與倫理文本敘事性更高、跨章節的參照與詮釋傳統更重，預期這些錯誤會更多。
- 如果本研究用 LLM 抽取，至少需要：①人工金標準樣本，並報告 κ 或 α，而不只是百分比；②沿用 Horner 式的分項錯誤分析；③不能只用 LLM 當裁判，De Jure 是反例。

#### Gaps
- 沒找到 deontic 分類器或 ADICO 抽取在宗教或倫理典籍上的效能數字。Feder 2025 的細節（模型、文本、數字）也沒讀到全文。
- O'Neill 2017 與 LEXDEMOD 的資料規模與 IAA 未讀。

### Q4. 可計算臨床指引（CIG）與建議強度的表示

#### Takeaway
經典 CIG 模型（Asbru、EON、GLIF、GUIDE、PRODIGY、PROforma）擅長流程、決策與目標，卻不表示建議強度。強度與證據確定性是由文件模型（GEM）、撰寫工具（BRIDGE-Wiz）與 FHIR CPG 擴充補上的。實證顯示 deontic 用語的義務感知是連續而模糊的，只有「must」穩定。

#### Cited Findings
- Peleg 2003 比較 6 個模型在 8 個面向上的差異。PROforma 把禁忌症、適應症、藥物交互作用表示為「arguments for decision alternatives」；PRODIGY 用支持與反對的論證規則；EON 與 GLIF 用 switch 加條件式；Asbru 把意圖形式化為 achieve、maintain、avoid。六個模型都沒有建議強度或證據等級 — [PMC150359](https://pmc.ncbi.nlm.nih.gov/articles/PMC150359/)（V1）。
- Peleg 2013 回顧 8 個主題，包括 exception handling，並提及 patient-centric CIG — [Europe PMC 記錄](https://doi.org/10.1016/j.jbi.2013.06.009)（V2）。
- GEM：conditional 建議寫成「If CONDITION then ACTION(s) {because REASON(s)}」；另有 flexibility、cost、reference；imperative 建議則用 must/should；有 evidence.quality、strength、method.evidence.grading 等元素；沒有做正式的標記一致度評估 — [PMC79044](https://pmc.ncbi.nlm.nih.gov/articles/PMC79044)（V1）。
- Lomotan 2010：1,332 名 AHRQ 會議註冊者中有 445 人回覆（36%），以 0–100 的滑桿評估作者意圖的義務程度。「must」中位數 100（IQR 5）；「may」中位數 37；「may consider」中位數 33；其餘用語居中，IQR 寬而且重疊。作者建議「link deontic terms to grades of recommendation strength」（逐字 WebFetch） — [PMC2982946](https://pmc.ncbi.nlm.nih.gov/articles/PMC2982946)（V1）。
- BRIDGE-Wiz：
  - 模板為 WHEN／WHO／OUGHT／DO WHAT／TO WHOM／WHY-HOW；依利害權衡與證據品質提出 must/should/may（引用 Lomotan）。
  - 行動動詞限於 14 類共 279 個及物動詞；「consider」除非行動類型是 conclude，否則禁用；一旦選定 AND 或 OR，後續只能用同一種連接詞。
  - 4 個指引小組共 50 人受訪，有用度中位數 8（IQR 7.5–9）。
  - 來源：[PMC3240753](https://pmc.ncbi.nlm.nih.gov/articles/PMC3240753)（V1）
- FHIR CPG RecommendationDefinition 的擴充有 cqf-strengthOfRecommendation（example binding）、cpg-directionOfRecommendation（required binding）、cqf-qualityOfEvidence（example binding）、cpg-rating；邏輯以 CQL 撰寫 — [HL7 CPG](https://hl7.org/fhir/uv/cpg/StructureDefinition-cpg-recommendationdefinition.html)（V1 部分）。
- GRADE：weak 也稱 conditional；強建議可以建立在低或極低確定性證據上；確定性分四級 — [GRADE Handbook](https://gdt.gradepro.org/app/handbook/handbook.html)（V1 部分）。

#### Inferences
- 這提示 Conditional Norm 應把三個維度分開表示：「deontic 措辭（文本裡寫了什麼）」「建議強度（作者意圖）」「證據確定性（為什麼）」，並加上「方向（for／against）」。這樣才能把「伊斯蘭法的 mandub（建議）」與「GRADE 的條件式建議」放在同一軸上比較，又不會混淆兩者的證據基礎。
- BRIDGE-Wiz 的「限制 consider」與「可判定性檢查」可以借來做規範可編碼性的品質指標，例如計算各傳統中不可判定條件的比例。

#### Gaps
- FHIR 強度與證據代碼表的實際內容沒有驗證；Arden Syntax 只有 V3 資訊。
- 我沒找到「CIG 表示法能否表達非臨床（倫理或宗教）規範」的研究。

### Q5. 指引互動與衝突：類型學、偵測方法、資源與時間衝突

#### Takeaway
臨床領域已有實證（Boyd、Dumbreck）、類型學（TMR4I、Bilici）、偵測與修正演算法（CLP、SAT，以及 2026 年的 LLM 加符號求解）。它也證明「衝突」不只是邏輯矛盾，還包括重複、替代與累積負擔（時間）。這是比較跨規範系統時最直接的方法先例。

#### Cited Findings
- **Boyd 2005**：從 15 種常見慢性病中選出 9 種。假想一位 79 歲女性同時患有 COPD、第 2 型糖尿病、骨質疏鬆、高血壓與骨關節炎，若遵循各指引，要服用 12 種藥（每月 406 美元），外加複雜的非藥物療程，並可能出現藥物與疾病的不良交互作用。多數指引沒有討論共病、負擔或病人偏好 — [JAMA](https://doi.org/10.1001/jama.294.6.716)（V2）。
- **Dumbreck 2015**：
  - 範圍：NICE 指引中的 3 個指標疾病（T2D、憂鬱症、心衰竭），對照另外 11 種疾病。
  - 藥物與疾病交互作用：32／6／10 起，其中慢性腎病分別占 27（84%）／6／10。
  - 藥物與藥物交互作用：133／89／111 起。
  - 指引實際提及的很少：T2D 指引只提 1 起藥物與疾病、2 起藥物與藥物；心衰竭指引 1 起與 0 起；憂鬱症指引 0 起與 1 起。
  - 方法：以 BNF 的「potentially serious」為準（定義為「should be avoided (or only undertaken with caution and appropriate monitoring)」），反映的是傷害嚴重度而非發生機率；由三人小組按傷害類型分類。
  - 作者承認的限制：只用單一知識庫，以及風險往往難以量化。
  - 來源：[BMJ](https://doi.org/10.1136/bmj.h949)（V1）
- **TMR4I 互動類型**（逐字 pdftotext，Table 2）：
  - 「Contradiction Interactions: two recommendations that would lead to a conflict if recommended together (i.e. they cannot be both followed at the same time)」，下分 opposed recommendations to the same care action、opposed recommendations to similar transitions、recommendations to inverse transitions 三種。
  - 「Repetition Interactions: set of recommendations that are susceptible to optimization」。
  - 「Alternative Interactions: set of recommendations that hold as alternatives」。
  - 另區分 internal 與 external 互動，外部互動以 DrugBank 判斷。案例為 OA＋HT＋DB 與 DU＋TIA。
  - 來源：[Zamborlini et al.](https://research.vu.nl/ws/files/1351030/2015SWJ.pdf)（V1）
- **Bilici 2018**（逐字 pdftotext）：「A single action interaction appears as two guidelines have different recommendations for the same therapy」；「Multi-action interactions appear when medications recommended by different guidelines interact with each other」。後者包括藥物與藥物、藥物與疾病、藥物與病人、藥物與食物的交互作用；另有時間順序的互動 — [Digital Health](https://doi.org/10.1177/2055207618804927)（V1）。
- **Wilk et al. 2013**：用 CLP 結合交互作用運算子與修正運算子，接受兩份指引與不完整的病人資訊，輸出可行療法並指出互動與修正，定位為提醒工具 — [JBI](https://doi.org/10.1016/j.jbi.2013.01.002)（V2）。
- **Xie & Du 2026**：LLM 轉成符號邏輯後用 SAT 求解；12 份 SGLT2 指引中 90.6% 的衝突屬於 Local；F1 為 0.861 — [arXiv 2604.17340](https://arxiv.org/abs/2604.17340)（V2）。
- **合約規範衝突**：4 類衝突的分類器 — [Aires et al. 2019](https://arxiv.org/abs/1906.02121)（V2）。
- **時間與資源衝突**：
  - 要完整執行 USPSTF 的預防建議，2,500 名病人的名單每年需要 1,773 小時，相當於每個工作日 7.4 小時 — [Yarnall 2003](https://doi.org/10.2105/ajph.93.4.635)（V2）。
  - 10 種慢性病在病情穩定時每年需要 828 小時（每日 3.5 小時）；若病情未控制則乘以 3，變成 2,484 小時（每日 10.6 小時） — [Østbye 2005](https://doi.org/10.1370/afm.310)（V2）。
  - 「This treatment burden induces poor adherence, wasted resources, and poor outcomes」；MDM 的目標是「tailor treatment regimens to the realities of the daily lives of patients」（逐字 WebFetch） — [May et al. 2009](https://doi.org/10.1136/bmj.b2803)（V2）。

#### Inferences
- 可以移植到跨規範系統的衝突類型學：
  - (a) **規範性矛盾**：同一行為一方要求、另一方禁止，或彼此是反向狀態轉移；
  - (b) **重複**：多個系統要求同一行為，各有理由；
  - (c) **替代**：不同行為達成同一目的；
  - (d) **資源與時間競爭**：每條都可行，但加總超出可用的時間、金錢或注意力，參考 Yarnall／Østbye 的做法；
  - (e) **情境交集衝突**：只在多重身分或情境交集時出現，參考 Xie & Du 的「Local」。
  - 其中 (d) 需要在 schema 裡加入「成本或時間」欄位（GEM 已有 cost 元素）。
- 臨床偵測依賴外部知識庫（藥理）。宗教、倫理與公衛之間的衝突（例如齋戒與用藥、儀式飲酒與酒精指引）需要建立類似的「行為效應知識」對照表，這可能是工作量最大、也最可能有原創性的部分。

#### Gaps
- 沒讀到 Boyd、Wilk、Xie & Du 的全文。我沒找到臨床以外（例如宗教與醫療之間）的規範衝突形式化偵測研究。

### Q6. 批判性評估：哪個既有 schema 最接近 Conditional Norm？系統性遺漏是什麼？

#### Takeaway
最接近的是 **LegalRuleML**（欄位最完整）和 **BRIDGE-Wiz／GEM**（健康指引中幾乎同構，並帶強度與證據）；**IG 2.0** 最適合當跨領域的人工編碼層。所有既有 schema 都偏向「行為導向的 ought-to-do」，因此系統性地遺漏以下幾類：
1. 德性、態度、性格（ought-to-be）；
2. 超義務、勸導、譴責等分級（recommended／discouraged）；
3. 風險分級建議與證據確定性（法律標準完全沒有）；
4. 原則權衡（weighing）；
5. 非法律制裁（神罰、社會評價、健康後果）的型別化；
6. 詮釋多元性（不同學派或譯本）。

#### Cited Findings
- 對 SDL 而言，supererogation 與 permissible suboptimality「plainly not representable」；McNamara 擴充到 12 格以至 84 格規範位置 — [SEP Deontic Logic](https://plato.stanford.edu/entries/logic-deontic/)（V1 部分）。
- FLINT 是「ought-to-do」而非「ought-to-be」語言 — [Lutz 2022](https://arxiv.org/abs/2212.05893)（V1）。IG 的 Aim 是必要成分，而且定義為行動 — [IG 2.0](https://arxiv.org/abs/2008.08937)（V1）。
- LKIF：道德評價可以不帶指令 — [Hoekstra et al.](https://ceur-ws.org/Vol-321/paper3.pdf)（V1）。SBVR 的 obligation 作用於 state of affairs，規則本身「takes no action」 — [SBVR](https://www.omg.org/spec/SBVR/1.5/)（V1）。
- 只有臨床標準表示證據確定性、方向、理由與成本 — GEM、FHIR CPG、BRIDGE-Wiz（V1）。
- UFO-L 以 Alexy 的權衡為理論基礎，但我沒讀到可計算的權衡構造（V1）。
- IG 2.0 允許 polymorphic 陳述與 narrow／wide 詮釋範圍，但承認這會造成信度問題 — [IG 2.0](https://arxiv.org/abs/2008.08937)（V1）。

#### Inferences（對 Conditional Norm 的具體建議，屬假說）
1. **模態欄位改為有序多值**，例如：義務／建議／允許（無差別）／不建議／禁止，並保留原文措辭。另外加「評價型 vs 指令型」標記（LKIF 的二分），讓「X 是可恥的」這類評價句不必被硬轉成禁令。
2. **新增「規範對象型別」欄位**：行為（ought-to-do）、狀態（ought-to-be，SBVR 式）、性格或德性（disposition）。德性規範也許只能半結構化編碼，應如實記錄其「不可完全形式化」的比例，這本身就是一項發現。
3. **把強度拆成三個獨立欄位**：措辭強度（Lomotan）、權威強度或執行強度（SBVR enforcement level）、證據確定性（GRADE）；並加上方向（for／against）。
4. **「條件」與「例外」分開**，並允許優先關係（Override 或 Catala 式的例外樹）。宗教法中常見的豁免（病人、旅人）比較適合當例外，而不是條件。
5. **制裁欄位改為可選並型別化**：法律、神罰或來世、社會、自然或健康後果、無。依 Crawford & Ostrom，無制裁的陳述就是 norm 而不是 rule。
6. **元資料層**參照 AKN 的 FRBR 與 LegalRuleML 的 Authority、Jurisdiction、TemporalCharacteristic：文本（Work）、版本或譯本（Expression）、詮釋傳統或學派（Interpretation，可參照 IG 的 interpretational scope）。
7. **命名**：避免和 GRADE 的「conditional recommendation」混淆，可考慮改名或在定義中說明。

#### Gaps
- 上述建議尚未在任何資料上測試。德性或態度規範的可編碼比例沒有既有數據。我沒找到「同一組宗教或倫理文本由多位編碼者以 IG 編碼」的信度研究。

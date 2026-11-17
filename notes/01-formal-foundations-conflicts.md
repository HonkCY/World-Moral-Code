# 01 形式基礎與規範衝突理論：規範的形式表示、衝突類型學、宗教傳統的形式化

研究日期：2026-11-17。本串流只負責文獻筆記，不建資料集、不寫最終報告。

**證據等級**
- **V1**：我實際讀過全文或相關章節。多數經 pdftotext 抽出全文後以 grep 與閱讀核對；標「WebFetch 逐字」者是 WebFetch 小模型回傳的短引文，可能有誤差。
- **V2**：只讀過官方摘要、出版社頁或目錄記錄。
- **V3**：只見於搜尋摘要或二手轉述，未核實。

**方法限制**：本輪 WebSearch 配額（與其他 agent 共用，上限 200 次）在研究後段用盡。之後只能 WebFetch 或下載已知網址，部分線索因此無法追查，見第 5 節。

---

## 1. 摘要（≤300 字）

SDL 無法一致表示「違反後的補救」（Chisholm、gentle murderer）。候選框架是二元／條件義務邏輯、可廢止義務邏輯（⊗ 補救鏈）、I/O logic 或論證框架。LegalRuleML 已涵蓋義務類型、補救鏈、覆蓋、權威、管轄、受益方與多重詮釋，最接近「Conditional Norm」。

宗教形式化：Mīmāṃsā 最深入，Talmud 與伊斯蘭只有初步工作，且都需要非標準設計（義務、禁止、建議不可互相定義；許可只作例外；五級評價需兩個以上算子；伊斯蘭研究暫略例外）。佛教戒律與儒家禮未見形式化。

衝突分三層：邏輯不相容、適用條件明示後消失、資源造成的不可兼行；第三層尚無成熟邏輯。

結論：共同「資料表示」可行，單一「推論邏輯」不可行，需多邏輯參數化。

---

## 2. 關鍵文獻／資源

### Q1. 哪些形式系統能表示「帶條件、例外、優先序、補救」的規範？已知限制為何？

#### Takeaway

SDL 會把 CTD 情境推成矛盾或爆炸。二元義務邏輯可以一致地表示 CTD，但事實分離（factual detachment）有困難。

能直接表示「補救／贖罪鏈」的是 Governatori–Rotolo 的 ⊗ 連接詞，以及 LegalRuleML 的 SuborderList／ReparationStatement。

Prakken–Sergot 的關鍵提醒是：**違反不等於例外**。被違反的主義務仍然有效，罰則照樣到期。任何 schema 都必須把「例外觸發」與「違反觸發」分開。

#### Cited Findings（文獻條目）

**[S1] McNamara, Paul & Frederik Van De Putte. "Deontic Logic." *Stanford Encyclopedia of Philosophy*.** 首次發表 2006-02-07，實質修訂 2021-03-11。
- URL：https://plato.stanford.edu/entries/logic-deontic/
- 證據：**V1**（WebFetch 讀 §4.1、§4.2、§6.1、§6.4；後段只讀到參考書目）
- 內容
  - Chisholm 四句（主義務、CTD 條件義務、事實）在 SDL 中的三種符號化，都會違反「互相一致」或「互相獨立」。WebFetch 逐字：「Each SDL symbolization of the original violates one of our desiderata: either mutual consistency or joint independence.」〔V1〕
  - Hansson 式二元義務：OB(q|p) 為真，當且僅當最佳的 p-世界都是 q-世界。它支持 deontic detachment，因而避開 Chisholm 不一致；代價是 factual detachment 失效。條目建議以「前件已定（□p）」限制事實分離，但承認仍留下「a bit of a puzzle」。〔V1〕
  - Forrester「gentle murderer」被列為 factual detachment 的難題。〔V1〕
  - 衝突義務在 SDL 中「simply excluded by NC」。任何含 K 與必然化規則的正規模態邏輯都會出現 deontic explosion（從 OBp、OB¬p 推出一切皆義務）。容忍衝突的邏輯則放棄 aggregation 等原則，例如 Goble 的 P。〔V1〕
  - I/O logic 被描述為建立在對條件規範做事實分離之上。〔V1〕
- 與本研究關係：提供評測基準（CTD 悖論），並構成「不可用 SDL 作為共同表示」的直接證據。
- 限制：屬綜述；WebFetch 摘要可能失真。

**[S2] Benzmüller, C., Parent, X., & van der Torre, L. (2020). "Designing normative theories for ethical and legal reasoning: LogiKEy framework, methodology, and tool support." *Artificial Intelligence* 287: 103348.**
- DOI：10.1016/j.artint.2020.103348；預印本 https://arxiv.org/abs/1903.10187（v6）
- 證據：**V1**（arXiv v6 全文）
- 內容
  - 把 SDL、Åqvist 的二元義務系統 E、Carmo–Jones DDL、I/O logic（out1、out2）嵌入高階邏輯（HOL），用 Isabelle/HOL 與 Leo-III 實驗。〔V1〕
  - GDPR 案例：
    - 規範：資料須合法處理；若不合法處理則須刪除；另一份協議規定合法處理時須保存；事實是已不合法處理。
    - 在 SDL 中，Nitpick 判定不一致，metis 證出 falsum，並且能推出「the obligation to kill Mary」。〔V1〕
    - 改用系統 E 則不出現此問題。〔V1〕
  - 文中區分兩種範式。
    - 「norm-based」範式：I/O logic、Horty 的 reasons 理論、Hansen 的 prioritized conditional obligations。
    - 法律推理的兩個最低要求（引 Palmirani 等，即 LegalRuleML 團隊）：區分 constitutive 與 prescriptive rules；可廢止性。〔V1〕
  - 註明 Åqvist DDL 支援 prima facie obligations，並提到 Kjos-Hanssen 指出 Carmo–Jones DDL 有限制。〔V1〕
  - 結論逐字：「a wider range of explicit ethical theories must be studied and formalized.」〔V1〕
- 與本研究關係
  - 可借用的方法：在同一個後設邏輯（HOL）中並存、切換、比較多種義務邏輯。
  - 支持「共同表示不必等於單一邏輯」。
- 限制
  - 只有兩個案例（GDPR、Gewirth PGC），沒有比較多部道德規範的實證。
  - 論證框架的嵌入列為未來工作。〔V1〕

**[S3] Governatori, G., & Rotolo, A. (2006). "Logic of Violations: A Gentzen System for Reasoning with Contrary-To-Duty Obligations." *Australasian Journal of Logic* 4: 193–215.**
- URL：https://ojs.victoria.ac.nz/ajl/article/view/1780
- 證據：**V1**（全文）
- 內容
  - 把 CTD 視為「a special kind of normative exception」。〔V1〕
  - 引入非古典連接詞 ⊗，A ⊗ B 讀作「B is the reparation of A」，可以多層串接成補救鏈。〔V1〕
  - 遵守主義務與遵守 CTD 對應不同的「ideality」等級。〔V1〕
  - 主義務不因違反而被取消；系統也不設「主規範被 CTD 覆蓋」的機制。〔V1〕
  - 用 Chisholm、Forrester 等悖論檢驗。〔V1〕
- 與本研究關係
  - 最直接可借用的「補救／贖罪」表示法。
  - 例：「應齋戒 ⊗ 事後補齋 ⊗ 額外贖罪」。這只是我舉的例，作者並未涉及宗教。
- 限制
  - 把 CTD 稱為「例外」的說法，與 S4 的立場衝突。
  - 命題層級；沒有分級強度、主體或時間。

**[S4] Prakken, H., & Sergot, M. "Dyadic Deontic Logic and Contrary-to-Duty Obligations." 收於 Nute (ed.), *Defeasible Deontic Logic* (1997)。**
- 作者預印本：https://webspace.science.uu.nl/~prakk101/pubs/DyadicCTD.pdf
- 證據：**V1**（預印本全文）。論文集頁碼未核實。
- 內容
  - 結論：Hansson–Lewis 系統必須擴充才能捕捉 CTD 最基本的特徵，而且這些擴充「cannot be undertaken using standard model-theoretic devices」。〔V1〕
  - 反對用非單調技術「封鎖」被違反的主義務。逐字：「violating an obligation in a situation does not make it inapplicable to that situation.」〔V1〕
  - 經典例子：
    - (1) There must be no fence；
    - (2) If there is a fence, it must be a white fence（CTD）；
    - (3) If the cottage is by the sea, there may be a fence（例外）。
    - 海邊小屋有籬笆者不違反 (1)。非海邊而有白籬笆者遵守 (2)，卻仍違反 (1)，罰款仍須支付。〔V1〕
  - 相關期刊論文：Prakken & Sergot (1996) "Contrary-to-duty obligations." *Studia Logica* 57(1): 91–115, DOI 10.1007/BF00370671〔V3：只見搜尋摘要；其「CTD 不是可廢止推理」的立場與 1997 文一致〕。
- 與本研究關係
  - 宗教規範常同時有「豁免後的替代義務」與「違反後的補救」。例如病人或旅人免齋但須補齋，相對於故意破齋須補齋並贖罪。這是我的推論，見 4.3。
  - S4 證明兩者在邏輯上必須分開編碼。
- 限制：以 1990 年代的語意學框架為主。

**[S5] Makinson, D., & van der Torre, L. (2007). "What is Input/Output Logic? Input/Output Logic, Constraints, Permissions." Dagstuhl Seminar Proceedings 07122.**
- URL：https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.07122.32
- 證據：**V1**（全文）
- 原始論文：Makinson & van der Torre (2000) "Input/output logics," *JPL* 29: 383–408, DOI 10.1023/A:1004748624537〔V3〕；(2001) "Constraints for input/output logics," *JPL* 30(2): 155–185〔V3〕。
- 內容
  - 逐字：「We avoid assuming that conditional norms bear truth-values.」規範只是有序對 (a, x)：輸入是條件，輸出是要求。〔V1〕
  - 回應 Jørgensen／Dubislav 指出的「規範無真值」問題，並承接 Stenius、Alchourrón & Bulygin 的路線。〔V1〕
  - 處理 CTD 的方法：用 maxfamily／outfamily 施加一致性約束，即取與輸入一致的極大規範子集。〔V1〕
  - 與 AGM 修正、Poole、Reiter 預設邏輯有形式關聯。〔V1〕
  - 區分 negative permission（nihil obstat）與 positive permission（forward／backward permission）。〔V1〕
- 與本研究關係
  - 「規範＝(條件, 要求) 對」幾乎就是 Conditional Norm 的資料形態，可以直接借用。
  - 區分弱許可與強許可，對編碼「may」很重要。
- 限制
  - Lellmann 等（S32）指出 I/O logic 需要明確的規則優先序。〔V1〕
  - 基本版沒有分級強度、主體或時間。

**[S6] Horty, J. F. (2012). *Reasons as Defaults*. Oxford University Press；書評 Thomason, R. H., *Notre Dame Philosophical Reviews*, 2012-10-01。**
- 書評 URL：https://ndpr.nd.edu/reviews/reasons-as-defaults/
- 證據：書評 **V1**；書本身 **V3**（OUP 頁面抓取為空）
- 內容（依書評）
  - 理由被建模為帶優先序的 defaults；「scenario」是建構 extension 時所用的 defaults 集合。〔V1〕
  - 兩種義務邏輯：
    - credulous 版「allows moral conflicts」；
    - skeptical 版只在所有 extension 都支持時才成立，得到無衝突的 oughts。〔V1〕
  - 書評指出尚未解決的問題：reinstatement 問題；行為者如何習得 defaults 及其例外；實踐推理中的計畫與意圖。〔V1〕
- 與本研究關係
  - 兩種邏輯正好對應兩種研究立場：「保留衝突並計數」與「依優先序消解後才計數」。
- 限制
  - Lellmann 等指出：Horty 的框架無法區分「經典命令」與「人的推演」，且套用 specificity 的方式不同。〔V1，見 S32〕
  - Olson 等指出：Horty 只在規範的情境端處理可廢止性，並且把規範視為與順序無關的集合。〔V1，見 S27〕

**[S7] Nute, D. (ed.) (1997). *Defeasible Deontic Logic*. Synthese Library 263. Kluwer.**
- DOI：10.1007/978-94-015-8851-5
- 證據：**V3**（搜尋摘要；頁數各來源不一：x+354 或 x+358）
- 內容：可廢止義務邏輯的奠基論文集，收入 Horty、Åqvist、Prakken & Sergot、Carmo & Jones 等人的論文。〔V3〕
- SEP "Defeasible Reasoning"（實質修訂 2025-06-13）〔V1，WebFetch〕
  - 引 Nute 1997 等，說明 Chisholm 類悖論可以透過「從 imperative 到 actual duty 的推論是可廢止的」來處理。
  - 介紹 specificity 原則：較特殊前件的規則優先。
  - 介紹 Horty 為 defaults 加入優先序。
- 與本研究關係：構成「可廢止＋優先序」路線的文獻起點。
- 限制：未讀原書。

**[S8] Modgil, S., & Prakken, H. (2014). "The ASPIC+ framework for structured argumentation: a tutorial." *Argument & Computation* 5(1): 31–62.**
- DOI：10.1080/19462166.2013.869766
- 證據：**V2**（Utrecht 研究入口摘要）
- 內容
  - 推論規則分兩種：strict rules（前提保證結論）與 defeasible rules（前提只建立推定）。〔V2〕
  - 衝突以明確的偏好排序解決。〔V2〕
  - 三種攻擊：攻擊不確定前提、攻擊可廢止推論本身、攻擊可廢止推論的結論。〔V2〕
  - 逐字：「ASPIC+ is not a system but a framework for specifying systems.」〔V2〕
- 與本研究關係
  - 適合表示「學派／詮釋之爭」：同一傳統內不同權威給出的不同裁決，可以成為互相攻擊的論證。
- 限制：本身不是義務邏輯，需要另行實例化。

**[S9] OASIS. *LegalRuleML Core Specification Version 1.0*. OASIS Standard, 2021-08-30.**
- URL：https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/legalruleml-core-spec-v1.0.html
- 證據：**V1**（WebFetch 讀前約 10 萬字元，約占全文 43%；以下為 WebFetch 逐字片段）
- 內容
  - **義務類型**：Obligation、Prohibition、Permission、Right。
    - 弱許可＝沒有相反的義務或禁止。
    - 「a strong Permission is an exception or derogation of the Obligation or Prohibition to the contrary」。
  - **違反與補救**：Violation；PenaltyStatement（「a sanction (e.g. a punishment or a correction)」）；ReparationStatement。
    - **SuborderList**：一串義務規定；後一項只在前面各項「have been violated」時才成立，即補救鏈。
  - **優先與可廢止**：Override（「a Legal Rule takes precedence over another」）；Defeater（只能阻擋相反結論）。
  - **權威與管轄**：Authority（「a person or organization with the power to create, endorse, or enforce Legal Norms」）；Jurisdiction。
  - **時間**：TemporalCharacteristic，涵蓋生效、效力、適用。
  - **方向性**：Bearer（義務主要指向的角色）與 AuxiliaryParty（相關的另一方）。
  - **規則類型**：ConstitutiveStatement（「defines concepts and does not prescribe behaviors」）與 PrescriptiveStatement。
  - **多重詮釋**：Alternatives，即同一條文的互斥詮釋集合，依情境選擇其一。〔以上皆 V1〕
- 與本研究關係
  - 這是**現成、已標準化、幾乎是 Conditional Norm 超集合的 schema**，強烈建議作為欄位設計的參照。
  - 已讀部分未見「建議／不鼓勵」等分級強度構件，也沒有資源需求構件。
- 限制
  - 為法律文本設計；後半部未讀。
  - 「是否支援分級強度」只能說我沒看到，不能斷言沒有。

#### Inferences
- 「補救／贖罪」在形式上至少有兩種結構，schema 必須都能表示。
  - (i) **違反觸發的補救鏈**：S3 的 ⊗，或 S9 的 SuborderList；
  - (ii) **例外觸發的替代義務**：S4 的海邊小屋型。例如合法豁免後補行；這時沒有違反，不應計入違規。
- 沒有任何單一系統同時原生支援以下全部：分級強度、權威層級、時間、方向性、補救鏈、多重詮釋。LegalRuleML 是覆蓋面最廣的資料格式，但它本身不是推論邏輯。

#### Gaps
- Horty 2012 原書、Nute 1997 原書、Carmo & Jones 2002 Handbook 章節都未能直接讀到。
- LegalRuleML 後半部未讀，無法確認是否有分級強度或建議類構件。

---

### Q2. 規範體系理論：Alchourrón–Bulygin、von Wright、Hohfeld、Handbook、LogiKEy；是否有人把多種倫理理論或道德規範放進同一框架比較？

#### Takeaway

規範體系理論給出三件可直接用的工具：
- 完備性／漏洞（gap）的定義，可以當作「覆蓋度」指標的理論根據；
- 規範與規範命題之分；
- 強許可與弱許可之分。

Hohfeld 理論明言並非所有義務都有權利人，因此宗教義務的「對方」常常不存在，或者是神，需要另設欄位。

「多理論同框比較」的實證很少：
- HERA 比較了 4 個倫理原則，結論是它們在困難案例上給出不同裁決；
- Mīmāṃsā 研究比較了同一傳統內 3 位作者的義務理論；
- 機器倫理綜述顯示，混合或可組態的系統只占少數。

#### Cited Findings

**[S10] Alchourrón, C. E., & Bulygin, E. (1971). *Normative Systems*. Springer (Library of Exact Philosophy 5), xviii+208 pp.**
- 證據：**V3**（大學目錄的搜尋摘要；出版地記為 Wien／New York，兩個 ISBN 0-387-81019-6 與 3-211-81019-6）
- 內容主要經 S11 二手轉述，見下。
- 與本研究關係：是「覆蓋度」與「規範漏洞」的理論根據。一部宗教或健康規範集對「一組情境」是否給出每個行為的義務評價，就是 A&B 意義下的完備性問題（我的推論）。
- 限制：未讀原書。

**[S11] Barca, A. (2020). "Mind the (legal) gap. Completezza e chiusura dei sistemi normativi." *Analisi e Diritto* 2020: 157–188.**
- URL：https://journal.edizioniets.eu/index.php/aed/article/view/242
- 證據：**V1**（全文；義大利文正文附英文摘要）
- 內容
  - A&B 在 *Normative Systems*（第 VII 章）證明：「principle of prohibition」（未禁止者即許可）無法保證法體系必然完備。〔V1〕
  - 理由一：此原則若理解為**規範**，就不是同義反復。〔V1〕
  - 理由二：若理解為**規範命題**，可以必然為真，卻仍不能「關閉」任何體系。〔V1〕
  - 由此區分 permesso negativo／debole（體系中沒有禁止）與 permesso positivo／forte（體系中有明文許可）。〔V1〕
  - 完備性的定義：體系對任何行為都給出義務、禁止或許可的評價。〔V1〕
- 與本研究關係
  - 「may」至少要分成「明文許可」與「沒有禁止」兩種編碼。否則覆蓋度與衝突計數都會失真。
- 限制：二手文獻；聚焦於法學爭論。

**[S12] Wenar, L., & Cruft, R. "Rights." *Stanford Encyclopedia of Philosophy*.** 首次發表 2005-12-19，實質修訂 2025-06-07。
- URL：https://plato.stanford.edu/entries/rights/
- 證據：**V1**（WebFetch）
- 內容
  - Hohfeld 四種權利要素（privilege、claim、power、immunity）及其對應關係。WebFetch 逐字：「A has a claim that B φ if and only if B has a duty to A to φ.」〔V1〕
  - claim-right 的特徵是義務「owed to」權利人，也就是 directed duty。〔V1〕
  - 但條目明言並非所有義務都有指向。例子是富人行善的義務：違反它是「wrong」，卻不是對特定人的「wronging」。〔V1〕
  - will theory 與 interest theory 對「誰能是權利人」看法不同。條目沒有分析神作為權利人。〔V1〕
- 與本研究關係
  - Conditional Norm 需要「受益者／對方」欄位，且必須允許空值、群體、神、自身等值。
  - LegalRuleML 已有 Bearer 與 AuxiliaryParty 可對應（S9）。
- 限制：哲學分析，不是形式系統；沒有談宗教義務的對方是誰。

**[S13] Gabbay, D., Horty, J., Parent, X., van der Meyden, R., & van der Torre, L. (eds.). *Handbook of Deontic Logic and Normative Systems*.**
- 第 1 冊：College Publications，2013-10-31，ISBN 978-1-84890-132-2，3 部分 9 章。**V2**（出版社頁）https://collegepublications.co.uk/handbooks/?00001
- 第 2 冊：2021-07，ISBN 978-1-84890-363-0，4 部分 10 章。目錄 **V1**（出版社目錄 PDF）https://collegepublications.co.uk/contents/handbooks00005.pdf
- 第 2 冊各章作者已核實：
  - Parent「Preference Semantics for Hansson-type Dyadic Deontic Logic」
  - McNamara「Logics for Supererogation and Allied Normative Concepts」
  - Van De Putte, Beirlaen & Meheus「Adaptive Deontic Logics」
  - Nair「Deontic Logic and Ethics」
  - Governatori, Rotolo & Sartor「Logic and the Law: Philosophical Foundations, Deontics, and Defeasible Reasoning」
  - Thomason「Practical Reasoning」
  - Roy「Deontic Logic and Game Theory」等〔V1〕
- 第 1 冊 Goble「Prima Facie Norms, Normative Conflicts, and Dilemmas」（p. 241）：**V3**（只見搜尋摘要中的目錄片段）。
- 與本研究關係
  - McNamara 一章直接處理「超義務／建議」類分級概念，對應伊斯蘭的 mandūb／makrūh 與 Mīmāṃsā 的建議。
  - Goble 一章是衝突處理邏輯的系統綜述。
- 限制：各章內容未讀。

**[S14] Parent, X., & van der Torre, L. *Introduction to Deontic Logic and Normative Systems*. College Publications（Texts in Logic and Reasoning, Vol. 1），ISBN 978-1-84890-269-5。**
- URL：https://www.collegepublications.co.uk/TLR/
- 證據：**V2**（出版社系列頁確認作者與 ISBN）。出版年 2018-12、106 頁、涵蓋 monadic／dyadic／I/O logic，這幾點為 **V3**（零售商摘要）。
- 與本研究關係：可作為研究團隊的入門教材。
- 限制：內容未讀。

**[S2 再引] LogiKEy**
- 證據：**V1**
- 結論明言「a wider range of explicit ethical theories must be studied and formalized」。也就是說，在這個框架內尚未有多部道德規範的系統性比較。〔V1〕

**[S15] Lindner, F., Bentzen, M. M., & Nebel, B. (2017). "The HERA Approach to Morally Competent Robots." IROS 2017.**
- URL：https://gki.informatik.uni-freiburg.de/papers/lindner-bentzen-nebel-iros2017.pdf
- 證據：**V1**（全文）
- 內容
  - 在同一個「causal agency model」（Pearl–Halpern 式因果圖）中實作多個原則。逐字：「HERA implements utilitarianism, the principle of double effect, a Do-No-Harm principle, and a Pareto principle」。〔V1〕
  - 對三個兩難（trolley、boat、lying）比較各原則的許可判斷（Table I）。〔V1〕
  - 逐字：「In some cases, the Principle of Double Effect forbids actions that both Utilitarianism and the Pareto principle permit.」〔V1〕
  - 引一項心理學研究：效益原則與 Pareto 原則恰在受試者評為困難的案例上意見分歧。〔V1，二手引用〕
- 與本研究關係：「同框比較多理論」的實例。顯示共同情境表示可以成立，各原則的裁決則分歧。
- 限制
  - 只有 3 個案例；只比較抽象原則，不是成套道德規範；
  - 布林變數加效用數值的表示過度簡化。

**[S16] Tolmeijer, S., Kneer, M., Sarasua, C., Christen, M., & Bernstein, A. (2020). "Implementations in Machine Ethics: A Survey." *ACM Computing Surveys* 53(6), Article 132.**
- DOI：10.1145/3419633；https://arxiv.org/abs/2001.07573
- 證據：**V1**（全文）
- 內容（逐字）
  - 「About 50% of the proposals draw on a single type of ethical theory」
  - 「About a quarter of the approaches are of a hybrid nature」
  - 「A little less than 10% of the papers do not have a specific theory implemented」：屬「Configurable ethics」，例如 Bonnemains et al. 2018、Cointe et al. 2016、Ganascia 2007、Thornton et al. 2017。〔V1〕
  - 作者找不到混合系統數量增加的證據。〔V1〕
  - 文獻表中有 Bringsjord & Taylor (2012) "Introducing divine-command robot ethics"（MIT Press）。〔V1，指存在此引用；內容 V3〕
- 與本研究關係：顯示「可組態、多理論並存」的系統在機器倫理中屬少數，可作為新穎性的旁證。
- 限制：涵蓋到 2020 年左右；只看機器倫理實作，不含宗教比較。

**[S17] Berreby, F., Bourgne, G., & Ganascia, J.-G. (2017). "A Declarative Modular Framework for Representing and Applying Ethical Principles." AAMAS 2017, pp. 96–104.**
- URL：https://hal.sorbonne-universite.fr/hal-01564675
- 證據：**V3**（搜尋摘要；HAL 擋爬蟲）。S16（V1）把它歸類為「Hybrid undefined dominance (D & C)」。
- 內容：以 Event Calculus 加 ASP 表示多種倫理原則。〔V3〕
- 限制：未讀全文。

**[S18] Peterson, C. (2020). "How to Act? Reasoning with Conflicting Obligations." FLAIRS-33（AAAI）。**
- URL：https://cdn.aaai.org/ocs/18495/18495-79435-1-PB.pdf
- 證據：**V1**（全文）
- 內容
  - 用 monoidal／子結構邏輯避免 deontic explosion，但承認邏輯本身「does not tell us what to do」，需要系統外的人介入決定優先序。〔V1〕
  - 逐字（原文文法）：「normative codes cannot foresee each and every situations that might occur」。〔V1〕
- 與本研究關係：屬於反方證據，說明形式化在原理上無法窮盡情境，衝突的消解需要外部裁量。
- 限制：短文，是立場論述多於系統。

#### Inferences
- A&B 的完備性概念可以轉成可計算的「覆蓋度」：給定情境空間（條件組合），計算規範集有給出義務評價的比例。這需要先把「明文許可」與「沒有禁止」分開編碼。
- 方向性（Hohfeld）對宗教規範是開放欄位：可以是神、社群、他人或自身，也可以是無指向。不應強迫每條規範都有權利人。

#### Gaps
- **von Wright 的規範／規範表述／規範命題之分，以及 *Norm and Action*（1963）的「規範組成要素」，未能從一手或可靠二手來源核實**（見第 5 節）。本輪只核實到書目存在（S37 參考書目中的 von Wright 1963）。
- 沒有找到把多部「宗教或道德規範」放進同一形式框架做系統比較的研究。只找到「多個抽象原則」（S15）與「同一傳統內多位作者」（S33）兩類。

---

### Q3. 規範衝突：定義、類型學、道德兩難、資源造成的實務衝突

#### Takeaway

衝突的定義有兩條軸，彼此不同，不宜混為一談。
- **狹義 vs 廣義**
  - 狹義（Jenks）：無法同時遵守兩方義務。
  - 廣義（Kelsen／Vranes）：遵守或適用一方時，另一方「必然或可能」被違反，並且包含許可。
- **功能論（Hill）**：一規範妨礙另一規範發揮功能，較接近「目的落空」。

類型學方面：
- Ross：total-total、total-partial、partial-partial；
- Kelsen：雙邊／單邊、必然／潛在、全部／部分；
- Hill：contradiction、collision、competition。

道德兩難文獻（Marcus）提供了區分「邏輯衝突」與「情境造成的衝突」的關鍵：一套規範只要在某個可能世界可全部遵守就是一致的，但現實情境仍可造成兩難。

**資源有限造成的衝突，沒有找到成熟的專門義務邏輯。** Porello & Troquard 的線性邏輯工作處理的是 agency／artefacts，不是 deontic。

#### Cited Findings

**[S19] Vranes, E. (2006). "The Definition of 'Norm Conflict' in International Law and Legal Theory." *European Journal of International Law* 17(2): 395–418.**
- PDF：http://www.ejil.org/pdfs/17/2/80.pdf；記錄頁 https://www.iilj.org/publications/definition-norm-conflict-international-law-legal-theory/
- 證據：**V1**（全文）
- 內容
  - **狹義定義**：引 Jenks 1953：「A conflict in the strict sense of direct incompatibility arises only where a party to the two treaties cannot simultaneously comply with its obligations under both treaties.」〔V1〕
    - Jenks 明確把「defeat the object of one or both of the divergent instruments」的情形只算 divergence，不算衝突。〔V1〕
  - **核心批評**：狹義定義不承認「a permissive norm may conflict with a prescriptive norm」，因此 lex posterior 與 lex specialis 無法套用到許可（如 WTO 例外）。〔V1〕
  - **聯合遵守測試**（legal theory 主流）有缺陷。若兩規範內容「incompatible not logically, but merely empirically」，用邏輯矛盾測試得不到明確結果。〔V1〕
  - **Kelsen 的分類**（Vranes 轉引）：bilateral／unilateral、potential／necessary、total／partial。〔V1〕
  - **Vranes 提議的定義**（逐字）：「There is a conflict between two norms, one of which may be permissive, if in obeying or applying one norm, the other one is necessarily or possibly violated.」〔V1〕
  - **示例**：禁止限制進口，對上「環保不足時可禁進口」。這是單邊、潛在衝突，可以靠不行使許可來避免。〔V1〕
  - 也區分「行為規範」與「權限規範」之間的衝突。〔V1〕
- 與本研究關係
  - Vranes 的「廣義」**不是「目的落空」**，而是「必然或可能違反，且含許可」。委託書把 Vranes 歸為「broad = frustration of purpose」需要修正：目的落空較接近 Hill 的功能論，以及被 Jenks 排除的「divergence」。
  - Kelsen 的「潛在／必然」區分可直接用於 (a)／(c) 判定。
- 限制：國際法脈絡；不是形式邏輯。

**[S20] Hill, H. H. (1987). "A functional taxonomy of normative conflict." *Law and Philosophy* 6(2): 227–247.**
- DOI：10.1007/BF00145430
- 證據：**V3**（搜尋摘要）；以下內容另有 V1 二手轉述（S21）。
- 內容（依 S21 轉述與轉引）
  - Hill 認為以「impossibility-of-joint-compliance test」為基礎的分析過窄，因為這個測試無法偵測涉及許可的衝突。〔V1 二手〕
  - Hill 用「conformity」取代「obedience」：每個許可有兩個 conformity 陳述，即做與不做。〔V1 二手〕
  - 轉引 Hill pp. 238–239：「The generic phenomenon of normative conflict occurs when norms interact in ways that the function of one or more of the norms involved is thwarted.」〔V1 二手轉引，未對原文核對〕
  - 三類：
    - normative contradiction：純義務性，可用聯合遵守測試偵測；
    - normative collision：例如義務與許可、或非義務性規範之間，屬功能不相容而非邏輯不一致；
    - normative competition。S21 的轉述是「regards norm conflicts from distinct normative systems」。〔V1 二手；**此定義未能與 Hill 原文核對，存疑**〕
- 與本研究關係
  - 若 competition 確指「不同規範體系間」的衝突，就正好對應本研究的跨傳統比較（宗教 vs 公衛）。
- 限制：原文未讀；competition 的定義存疑。

**[S21] Braga, C., Haeusler, E. H., & Santos, J. S. (2017/2018). "Modeling Normative Multi-Agent Systems from a Kelsenian Perspective." arXiv:1709.02018（v2 2018-03-26）。**
- URL：https://arxiv.org/abs/1709.02018
- 證據：**V1**（全文）
- 內容
  - 以 Kelsen 法理學加上直覺主義混合邏輯建模 NorMAS。〔V1〕
  - 依 Hill 分類：normative contradiction 在 SDL 中是 O(a)∧O(¬a)；collision 是 O(¬a)∧P(a)。〔V1〕
  - 註明 CTD 悖論在 SDL 中會呈現為 contradiction 型衝突。〔V1〕
- 限制：未正式出版的預印本。

**[S22] Ross, A. (1958). *On Law and Justice*.（total-total／total-partial／partial-partial）**
- 證據：**V3**（未讀原書；搜尋也沒找到直接描述）。
- 二手（V1）：S27 Olson 等把三類衝突對應為：
  - Direct = Ross's Total-Total（行為等同、情境相交、評價不一致）；
  - Indirect = Total-Partial（一方行為蘊含另一方）；
  - Intersecting = Ross's Intersection（行為部分重疊）。〔V1〕
- 限制：搜尋摘要另提到英譯本 1959 年版被批評為節譯且失真。〔V3〕所以 Ross 原意應以 Holtermann & Bindreiter 新譯或丹麥文原本核對。

**[S23] Elhag, A. A. O., Breuker, J. A. P. J., & Brouwer, P. W. (2000). "On the formal analysis of normative conflicts." *Information & Communications Technology Law* 9(3): 207–217.**
- URL：https://dare.uva.nl/id/4db004e8-708c-40e6-a15a-0a7308f3df05（hdl 11245/1.169203）
- 證據：**V2**（書目記錄，無摘要）
- 內容：S27 引 Elhag et al.（1999）提出「grounds of application」概念。兩規範在共享適用基礎、但義務評價不一致時構成衝突。〔V1 二手〕
- 限制：內容未讀。

**[S24] Lindahl, L., & Reidhav, D. (2015). "Conflict of legal norms: definition and varieties." 收於 Araszkiewicz & Pleszka (eds.), *Logic in the theory and practice of lawmaking*, Springer, pp. 49–95.**
- URL：https://www.lunduniversity.lu.se/lup/publication/1076bc29-d0ae-4ad9-8ff6-c40a00e734ed
- 證據：**V2**（機構記錄摘要）
- 內容
  - 以形式語言加原則定義衝突；涵蓋義務規範之間、以及義務規範與 capacitative（權限）規範之間的衝突。〔V2〕
  - 關鍵詞含「compliance conflict」，但記錄頁未解釋。〔V2〕
- 限制：內文未讀。

**[S25] Vasconcelos, W. W., Kollingbaum, M. J., & Norman, T. J. (2009). "Normative conflict resolution in multi-agent systems." *Autonomous Agents and Multi-Agent Systems* 19(2): 124–152.**
- DOI：10.1007/s10458-008-9070-9
- 證據：**V3**（搜尋摘要：一階合一與約束求解；直接與間接衝突；authority 與委派；形式定義 lex superior、lex posterior）。
- 研討會版：Kollingbaum, Vasconcelos, García-Camino & Norman (2007) "Managing Conflict Resolution in Norm-Regulated Environments"
  - URL：https://www.iiia.csic.es/media/filer_public/a4/3a/a43abd6c-4fe2-4316-8595-5607ac7626ce/iiia-2007-1635.pdf
  - 證據：**V1**
  - 內容
    - 規範帶有一階變數上的約束（如 X < 120），以及宣告、啟動、到期時間。〔V1〕
    - 衝突靠「curtailment」消解：對衝突規範加上約束，縮小其適用範圍。〔V1〕
    - 示例：賣出後 5 個時間單位內須付款。〔V1〕
- 與本研究關係
  - 能表示數量與時間約束。這是最接近「資源量」的現成規範衝突機制，但它處理的是規範內容的數值範圍，不是資源預算的共用。
- 限制：MAS 工程導向。

**[S26] McConnell, T. "Moral Dilemmas." *Stanford Encyclopedia of Philosophy*.** 首次發表 2002-04-15，實質修訂 2022-07-25。
- URL：https://plato.stanford.edu/entries/moral-dilemmas/
- 證據：**V1**（WebFetch）
- 內容
  - **定義**：行為者被要求做兩件以上的事，各自可做卻無法全做。只有「neither is overridden」時才是真兩難。〔V1〕
  - **區分**
    - epistemic vs ontological；
    - self-imposed vs world-imposed；
    - obligation vs prohibition dilemmas；
    - single-agent vs multi-person（interpersonal）。〔V1〕
  - **Marcus 1980**：規則集的一致性＝在某可能世界可全部遵守。WebFetch 逐字：「rules are consistent if there are possible circumstances in which no conflict will emerge」。所以一致的規則仍可能因偶然情境而產生兩難。〔V1〕
  - **Williams 1965**：與 agglomeration 原則及 moral residue（道德殘留）論證相關。〔V1〕
  - **W. D. Ross**：所有道德準則都可在特定情境被凌駕，且沒有固定位階。〔V1〕
  - **形式論證**：由 OA、OB、¬◇(A∧B)，加上 ought-implies-can 與 agglomeration，可推出矛盾。〔V1〕
  - **資源型例子**（WebFetch 逐字）：「if two people are drowning and an agent is situated so that she can save either of the two but only one」；以及只能捐助一家慈善機構的例子。條目沒有討論「時間有限」作為兩難來源。〔V1〕
- 原典書目（依 SEP 書目，V1；原文內容 V3）
  - Williams, B. (1965) "Ethical Consistency," *Proc. Aristotelian Society Suppl.* 39: 103–124
  - Marcus, R. B. (1980) "Moral Dilemmas and Consistency," *J. Phil.* 77: 121–136
  - Ross, W. D. (1930) *The Right and the Good*, OUP
  - van Fraassen, B. (1973) "Values and the Heart's Command," *J. Phil.* 70: 5–19
- 與本研究關係：Marcus 的一致性概念正是「(a) 邏輯衝突」與「(c) 情境／資源衝突」的分界線。
- 限制：哲學綜述。

**[S27] Olson, T., Salas-Damian, R., & Forbus, K. D. (2024). "A Defeasible Deontic Calculus for Resolving Norm Conflicts." arXiv:2407.04869（2024-07-05 提交；arXiv 頁沒有列出期刊或會議）。**
- URL：https://arxiv.org/abs/2407.04869
- 證據：**V1**（全文）
- 內容：見 Q4。衝突類型學部分以 Ross 為本，見 S22。

**[S28] Porello, D., & Troquard, N. (2015). "Non-normal modalities in variants of Linear Logic." arXiv:1503.04193（v2；JANCL 2015 postprint）；及 (2014) "A Resource-Sensitive Account of the Use of Artifacts (Extended Abstract)," AAMAS 2014。**
- URL：https://arxiv.org/abs/1503.04193；https://www.inf.unibz.it/~ntroquard/PAPERS/PoTr14aamas.pdf
- 證據：**V1**（兩篇全文）
- 內容
  - 在直覺主義線性邏輯上加非正規模態 E_i，讀作「agent i brings about the resource A」，用於 agency 與 artefact 的資源敏感使用。〔V1〕
  - 全文 grep 不到 obligation、deontic、permission。〔V1〕
- 與本研究關係：**負面發現**。委託書所稱「Porello & Troquard 的資源敏感義務邏輯」，在我讀到的兩篇中並不存在。他們的框架只提供「資源可被消耗」的語意，可作為日後建構資源型義務邏輯的材料。
- 相關：Porello (2018) "A Logic for Reasoning about Group Norms," DEON 2018 (pp. 301–315)，處理群體規範與集體責任，不是資源。https://philarchive.org/rec/PORALF-2〔V3〕
- 限制：只讀了兩篇；不排除其後有 deontic 版本，但本輪無法再搜尋。

**[S29] Barker, C. (2010). "Free choice permission as resource-sensitive reasoning." *Semantics and Pragmatics* 3, Article 10（article 編號由 DOI 推斷；頁碼未列）。**
- DOI：10.3765/sp.3.10；https://semprag.org/index.php/sp/article/view/sp.3.10
- 證據：**V2**（摘要頁）
- 內容
  - 承 Lokhorst (1997)，主張「permission is a limited resource」，用 Girard 線性邏輯處理 free choice permission。例如許可是否足夠吃兩個水果或只夠吃一個。〔V2〕
  - 摘要只談許可，不談義務。〔V2〕
- 與本研究關係：「規範作為可消耗資源」的語意先例，但與時間、金錢、水等外部資源的稀缺是不同問題。
- 限制：語言學取向；Lokhorst 原作為 V3。

#### Inferences
- 依現有文獻，可以這樣操作性區分三類衝突（詳見 4.3）：
  - (a) 規範內容在同一適用條件下邏輯不相容；
  - (b) 適用條件、例外、資格明示後就沒有共同適用情境，或由特殊性等內部後設規則消解；
  - (c) 在某可能世界可同時遵守（Marcus-一致）、亦即 Kelsen 意義的「potential」衝突，但在給定資源與情境下不可兼行。
- 跨體系衝突（宗教規範 vs 公衛指引）沒有共同的 lex superior。Hill 若確有「competition」一類，正是為此而設（存疑）。研究應「偵測並分類」跨體系衝突，而不是用某一方的後設規則去「解決」它。

#### Gaps
- Hill 1987 原文、Ross 1958 原文、Elhag et al. 2000 內文、Vasconcelos et al. 2009 期刊版都未讀。
- **沒有找到任何把時間、金錢、水等外部資源預算納入義務評價的成熟形式系統。** 機器倫理與 NorMAS 的規劃文獻可能有，見第 5 節線索，但本輪無法搜尋。

---

### Q4. 特定宗教傳統的形式化：形式化了什麼、需要哪些非標準邏輯、作者承認哪些捕捉不到

#### Takeaway

**Mīmāṃsā 是唯一有系列、深入、經同儕審查之形式化的宗教規範傳統**（TU Wien 團隊，2015–2025）。

Talmud 有 Abraham–Gabbay–Schild 的直覺主義義務邏輯。

伊斯蘭有：
- 以 Constructive Type Theory 分析五級裁定的初步工作，作者自稱「尚非規範邏輯」；
- 對 qiyās 的對話邏輯研究；
- 一篇會議摘要。

**佛教戒律、儒家禮未見任何形式化。**

各形式化反覆出現的「非標準需求」：
- 義務、禁止、建議不可互相定義；
- 許可只能作為例外；
- 條件或資格（adhikāra）決定適用對象；
- 依特殊性消解衝突；
- 權威來源層級；
- 同一傳統內不同作者需要不同邏輯。

#### Cited Findings

##### Mīmāṃsā

**[S30] Ciabattoni, A., Freschi, E., Genco, F. A., & Lellmann, B. (2015). "Mīmāṃsā deontic logic: proof theory and applications." TABLEAUX 2015, LNCS 9323。**
- arXiv：https://arxiv.org/abs/1705.03211
- 證據：**V1**（全文）
- 形式化了什麼
  - 從 Mīmāṃsā 後設規則（nyāya）抽出基本 Mīmāṃsā 義務邏輯 bMDL。
  - bMDL＝S4 加上二元義務算子 O(·/·) 與三條公理，並建立 cut-free sequent calculus、可判定性、複雜度與鄰域語意。〔V1〕
- 為何需要非標準邏輯
  - 逐字：「Any reasonable formalisation of the statements A. and B. leads in SDL to a contradiction」。A 是「One should not harm any living being」，B 是「One should sacrifice bewitching with the Śyena」。〔V1〕
  - 採用二元算子，理由之一是後設規則「Each action is prescribed in relation to a responsible person who is identified because of her desire」（PMS 6.1.1–3）。〔V1〕
  - 選古典邏輯為底、不選直覺主義，理由是 Mīmāṃsā 承認歸謬法（RAA）。〔V1〕
- Śyena 的處理
  - 公式集 {O(¬hrm/⊤), O(sy/des_hrm_en), …} 在 bMDL 中不推出 ⊥。〔V1〕
  - 模型對應 Prabhākara 的解法：存在一個「Vedic state」，在那裡所有義務都被滿足。〔V1〕
  - 逐字：Vedic prescriptions are「instructions to attain desired outcomes」rather than absolute imperatives。〔V1〕
- 作者承認捕捉不到或需要擴充的部分（逐字）
  - 「the principle "the agent of a duty needs to be the one identified by a given prescription" (PMS 6.1.1–3) seems to require first-order quantification」；
  - 區分同一行為不同重複的後設規則，「suggest the introduction of temporal operators」；
  - Vedas 優先於其他權威文本，「suggests the need of a system to manage conflicts among different authorities」。
  - 共考察約 200 條 nyāya，其中 50 條關於義務；並非所有後設規則都已從梵文譯出。〔V1〕
- 文中也記錄
  - Talmud 的義務邏輯「is based on intuitionistic logic and contains an external mechanism for resolving conflicts among obligations」〔V1〕；
  - Navya Nyāya 的形式分析不含義務模態〔V1〕。

**[S31] Freschi, E., Ciabattoni, A., Genco, F. A., & Lellmann, B. (2017). "Understanding Prescriptive Texts: Rules and Logic as Elaborated by the Mīmāṃsā School." *Journal of World Philosophies* 2(1).**
- URL：https://scholarworks.iu.edu/iupjournals/index.php/jwp/article/view/922
- 證據：**V2**（摘要頁）
- 內容
  - 區分詮釋性、語言性、義務性三類原則，並提出義務原則的數學形式化，應用於 Śyena。〔V2〕
  - 搜尋摘要另稱，在此之前只有 Horn 與 Freschi 2012（以 SDL 分析少數規定）。〔V3〕

**[S32] Lellmann, B., Gulisano, F., & Ciabattoni, A. (2021). "Mīmāṃsā deontic reasoning using specificity: a proof theoretic approach." *Artificial Intelligence and Law* 29: 351–394。**
- DOI：10.1007/s10506-020-09278-w；OA：https://repositum.tuwien.at/handle/20.500.12708/138295
- 證據：**V1**（全文）
- 形式化了什麼
  - 把 bMDL 擴為多模態二元邏輯 MD+：O（義務）、F（禁止）、R（建議）。〔V1〕
  - 以 sequent calculus 對 prima facie 命令做「受限單調」封閉，用特殊性（guṇapradhāna，即 lex specialis）避免衝突。〔V1〕
  - 結果可判定，複雜度為 PSPACE。〔V1〕
- 非標準需求
  - (1) 各義務算子**不可互相定義**，與 Talmud 情況相似。prescription（vidhi）是「被推動去行動」，prohibition（niṣedha）是「被阻止」，「one irreducible to the other」。〔V1〕
  - (2) 依祭儀分類：fixed（nitya）、occasional（naimittika）適合 O；elective（kāmya）較像建議 R。〔V1〕
  - (3) 建議 R 只有 ¬R(⊥/A)，比 D 公理弱。逐字：「it is possible to have two recommended rituals for getting the same result which cannot be performed at the same time」。例如兩種求雨祭，一種即足夠，「both recommendations remain in force」。〔V1〕
  - (4) **沒有獨立的許可算子**。逐字：permissions「are instead treated exclusively as explicit exceptions to obligations or to prohibitions」。〔V1〕
  - (5) vikalpa 原則。逐字（英譯轉述）：「If a prescription enjoins X and a prohibition forbids one to perform the same act X under the same conditions, and no other interpretation is possible, the act X should be considered optional.」作者說這被視為「very last resort」。〔V1〕
- 與既有框架比較（逐字）
  - 「none of the various proposals can be used "out of the box" for representing Mīmāṃsā reasoning」。〔V1〕
  - 理由：
    - Prakken–Sartor 的論證方法與 Horty 的 default logic 不區分 Vedic 命令與人的推演；
    - Governatori–Rotolo 的 DDL 與 I/O logic「use explicit priorities among rules—which are not present in Mīmāṃsā」；
    - Horty 2012 套用 specificity 的方式不同。〔V1〕
- 跨領域示例（Example 4）
  - 把「在嬰兒面前不應吸菸」（道德義務 O）、「在酒吧吸菸會被罰」（法律禁止 F）、「通風良好時可吸菸」（歸屬不明的許可）放進同一邏輯。
  - 用推論後果比較兩種詮釋。〔V1〕
- 詮釋問題（逐字）：「in Sanskrit the same word is used both for "obligations" and "recommendations"」。系統可以用來比較不同詮釋的後果。〔V1〕
- 作者承認未完成
  - 下一步要處理 Kumārila《Tantravārttika》3.3.14（balābala-adhikaraṇa）中依**來源層級**的優先序。原文例子是「a Vedic prescription defeats a contradictory prescription in the 'traditional texts based on the Vedas'」。另外還有「invalidating as few injunctions as possible」準則。〔V1〕
- 與本研究關係
  - 證明一個宗教傳統能以「條件義務＋特殊性＋分級」形式化。
  - 同時證明現成框架需要調整。
  - Example 4 是道德規範與法律規範在同一表示中混合的先例。

**[S33] van Berkel, K., Ciabattoni, A., Freschi, E., Gulisano, F., & Olszewski, M. (2023). "Deontic Paradoxes in Mīmāṃsā Logics: There and Back Again." *Journal of Logic, Language and Information* 32: 19–62。**
- DOI：10.1007/s10849-022-09375-w；OA：https://repositum.tuwien.at/handle/20.500.12708/135848
- 證據：全文 **V1**；卷期頁 **V3**（PDF 只有 DOI，以及「Accepted: 1 July 2022 © 2022」）
- 形式化了什麼：**同一傳統內三位作者的三套邏輯**〔V1〕
  - Prabhākara：LPr+，非正規模態邏輯；
  - Kumārila：LKu+，非正規模態邏輯；
  - Maṇḍana：LMa−，把義務化約為工具性與制裁的行動邏輯。
- Śyena 的三種解法〔V1〕
  - **Prabhākara**：屬 CTD。殺敵之欲被視為不可逆的決定，也就是違反；Śyena 義務只在這種「sub-ideal eligibility condition」下生效。
  - **Kumārila**：elective 祭儀「has no deontic force」，所以不構成悖論。作者類比為把 elective duties 排在最低位階的優先序方案。
  - **Maṇḍana**：承認真兩難，但理性行為者會因惡業（bad karma）的代價而不做 Śyena。
- 以悖論為基準〔V1〕
  - 測試 Chisholm、Gentle Murder、Considerate Assassin、Ross、Good Samaritan、Alternative Service。
  - 逐字：「Prabhākara's logic LPr+ and Kumārila's logic LKu+ solve most of these paradoxes, while Maṇḍana's logic LMa− solves all of them」。
  - LPr+ 與 LKu+ 刻意不做 deontic／factual detachment，因而能表示 CTD；但太弱，偵測不到 Considerate Assassin 應有的不一致。
  - 逐字：「Ross's paradox cannot be avoided in Prabhākara's and Kumārila's logics」。
- 禁止與否定義務不同（逐字）：「prohibitions cannot be defined in terms of obligations (i.e., as a negative obligation)」。〔V1〕
  - 遵守禁止只帶來「沒有制裁」；遵守否定義務則需要額外的心理行為（決心不說謊），並帶來結果。〔V1〕
  - 另區分 puruṣārtha（終身適用於人）與 kratvartha（只在祭儀情境適用）的禁止。〔V1〕
- 與 Talmud 對照（註腳，逐字）
  - 「Talmudic deontic reasoning depends on the mediation of a rabbi who applies it, Mīmāṃsā deontic reasoning does not」；
  - Talmud 作者追求「not a logical solution but a practical one」。〔V1〕
- 與本研究關係：**這是「同一框架內比較多個義務理論」的最佳實例**。結論是：同一經典、不同詮釋者，需要不同邏輯，並在基準問題上表現不同。
- 限制：Mīmāṃsā 本身是詮釋學派，不是行為規範的完整法典。

**[S34] Ciabattoni, A., [Dik, J.?], Freschi, E. (2025). "Mīmāṃsā on 'better-not' Permissions." *Journal of Philosophical Logic*.**
- URL：https://www.ruhr-uni-bochum.de/lodex/publication/ciabattoni-dik-freschi-jphilos-2025/
- 證據：**V2**（研究計畫頁摘要）
- 作者全名只確認 Ciabattoni；Dik 與 Freschi 取自網址代稱，未核實。DOI 可能是 10.1007/s10992-025-09798-3（V3，未核實對應）。
- 內容
  - Mīmāṃsā 否認義務概念彼此可互相定義，主張許可「always refer to less desirable actions ('better-not' permissions)」，而且是禁止或否定義務的例外。〔V2〕
  - 形式化方式：以 Hilbert 公理加入 ceteris-paribus 偏好的鄰域語意，並用當代悖論檢驗。〔V2〕
- 與本研究關係：「許可」本身也帶評價強度，五值以外可能還需要「許可但不宜」這一級。

##### Talmud（猶太律法）

**[S35] Abraham, M., Gabbay, D. M., & Schild, U. (2011). "Obligations and prohibitions in Talmudic deontic logic." *Artificial Intelligence and Law* 19(2–3): 117–148。**
- DOI：10.1007/s10506-011-9109-0；記錄頁 https://cris.biu.ac.il/en/publications/obligations-and-prohibitions-in-talmudic-deontic-logic-2/
- 證據：**V2**（摘要）
- 內容
  - 逐字：「at first approximation we need deontic logic with several connectives」：Talmudic obligation O_T、Talmudic prohibition F_T、標準 O_D、F_D。〔V2〕
  - 古典邏輯下 O_D 與 F_D 可互相定義，而對 T 算子「This is not the case in the Talmud」。〔V2〕
  - 逐字：「We must change our underlying logic」→ 採直覺主義義務邏輯。〔V2〕
  - 摘要沒有提到衝突消解，CTD 只出現在關鍵詞。〔V2〕
- 相關版本
  - DEON 2010 會議版（LNAI 6181, pp. 166–178）〔V3〕。
  - 專書 *Talmudic Deontic Logic*（College Publications, 2010-08，308 頁，ISBN 9781848900189，Studies in Talmudic Logic 系列）〔V3〕。零售商對作者是 Abraham 一人或三人合著，說法不一。
  - 搜尋摘要稱：雙重否定的 Talmud 禁止只是弱禁止或建議，不等於強禁止。〔V3〕
- 二手評述（V1）
  - S30 稱其含「external mechanism for resolving conflicts」；
  - S33 稱其依賴拉比的中介，追求實務解而非邏輯解。
- 與本研究關係：與 Mīmāṃsā 獨立地得出「義務與禁止不可互相定義」，這是跨傳統的結構共性。但兩者的底層邏輯相反：直覺主義對古典（S30 明言因 RAA 選古典）。
- 限制：全文未讀，作者自述的「捕捉不到」部分無法確認。

##### 伊斯蘭（uṣūl al-fiqh／al-aḥkām al-khamsa）

**[S36] Rahman, S., Granström, J. G., & Farjami, A. (2019). "Legal Reasoning and Some Logic after All. The Lessons of the Elders."**
- 收於 John Woods 紀念文集（College Publications "Tributes" 系列，2019；卷號與頁碼未核實）。
- PDF：https://farjami110.github.io/Papers/Legal%20Reasoning%20-%20the%20Lessons%20of%20Elders.pdf
- 證據：**V1**（全文）
- 形式化了什麼
  - 以 Ibn Ḥazm（994–1064）的「heteronomous imperatives」為基本單位，在 Martin-Löf Constructive Type Theory 中分析五種義務限定。〔V1〕
  - 五種限定都以「做或不做 → 獎賞、制裁或兩者皆無」定義〔V1〕：
    - wājib：做則獎，不做則罰；
    - ḥarām：做則罰，不做則獎；
    - mubāḥ mustaḥabb：做則獎，不做無獎罰；
    - mubāḥ makrūh：不做則獎，做無獎罰；
    - mubāḥ mustawin：皆無。
  - 註明此分類假設獎賞與制裁「incompatible but not contradictory」，這點對引入程度與分級很關鍵。〔V1〕
  - 比較 ʿAbd al-Jabbār 的分類：缺 reprehended，改用「not obligatory」。並引 Hilpinen & McNamara 的看法，認為後者近似 Meinong 的規範邏輯。〔V1〕
- 作者承認未做到（逐字）
  - 「Our incipient exploration ... does not yet deliver a logic of norms, but a logical analysis of deontic notions」。〔V1〕
  - 免責（excuse）條件 ¬E(z)，例子是「the prescribed fasting during Ramadan is not obligatory, for example, while travelling」，作者說「we leave E(x) out, since this relates to defeasibility」。〔V1〕
  - 結論承認尚須與伊斯蘭法律論證（Rahman & Iqbal 關於可廢止性的研究）結合，「this is still subject of work in progress」。〔V1〕
- 與本研究關係
  - 五值尺度可由「做／不做 × 獎／罰」兩個維度生成。這是分級強度的一種可計算編碼。
  - 但例外與豁免（旅行免齋）正是作者暫時放棄的部分。

**[S37] Dart, B. (2024). "Deontic Logic of al-ahkam al-khamsah." American Society of Islamic Philosophy and Theology 2024 年會摘要。**
- PDF：https://asipt.org/wp-content/uploads/2024/12/2024-Conference-Abstracts.pdf
- 證據：**V1**（摘要全文；ResearchGate 上的全文未讀）
- 內容（逐字）
  - 「If we are to provide a formalization of deontic logic according to al-ahkam al-khamsah, then we need to use at least two deontic operators.」〔V1〕
  - 以「做或不做 × 獎或罰」產生 16 種可能，需要公設把它收斂到 5 種。〔V1〕
  - 指出 SDL 只能給三分類（必然、不可能、偶然），也指出五值並未在 Qurʾān 或 Hadith 中明言，約在 al-Ghazālī 時代定型。〔V1〕
- 限制：只是會議摘要。

**[S38] Rahman, S., Iqbal, M., & Soufi, Y. (2019). *Inferences by Parallel Reasoning in Islamic Jurisprudence: Al-Shīrāzī's Insights into the Dialectical Constitution of Meaning and Knowledge*. Logic, Argumentation & Reasoning 19. Springer.**
- DOI：10.1007/978-3-030-22382-3（由 Springer 轉址得知）
- 證據：**V2**（Lille STL 介紹頁）
- 內容
  - 以對話邏輯加 Constructive Type Theory 研究 qiyās。Part I 是 qiyās al-ʿilla；Part II 是 qiyās al-dalāla 與 qiyās al-shabah。〔V2〕
  - 主張 qiyās「does not seem to reduce to the standard forms of analogical reasoning」。〔V2〕
- 與本研究關係：伊斯蘭規範的「來源」包含類比推得的裁定。所以 authority 欄位需要能記錄「經由何種推理從何處得出」。

**[S39] Komath, M. (2024). "Defeasible Reasoning in Islamic Legal Theory." *Informal Logic* 44(3): 431–467.**
- DOI：10.22329/il.v44i3.8910；https://erudit.org/fr/revues/informallogic/2024-v44-n3-informallogic09629/1113983ar/
- 證據：**V2**（摘要頁）
- 內容
  - 以 al-Juwainī、al-Ghazzālī 論證 uṣūl al-fiqh 承認非演繹（可廢止）推理；qiyās 是可廢止推理的一例。〔V2〕
  - 屬概念與歷史論證，**不是形式系統**。〔V2〕

##### 規範計算（社會／道德規範）

**[S27] Olson, Salas-Damian, & Forbus (2024)：Defeasible Deontic Inheritance Calculus（DDIC）。**
- 證據：**V1**（全文）
- 形式化了什麼
  - 規範＝⟨A, B, C, D⟩：持有信念的行為者、行為、情境、D ∈ {Obl, Opt, Imp}。〔V1〕
  - 以 OB-RM（deontic inheritance）偵測 direct／indirect／intersecting 衝突，以 Reiter 式 defaults 消解。〔V1〕
- 主要主張（逐字）
  - lex posterior「falls out of two norms being in contradiction under deontic inheritance」；
  - 「We then revealed the strategy of Lex Specialis as a red herring」，即特殊性優先只是「沒有衝突的繼承」的結果。〔V1〕
- 作者承認的限制（逐字）
  - 「while we only considered conflicts within a single normative theory here, we plan to explore merging across theories, particularly across diverse individuals and institutions」；
  - 尚未處理說話者可靠性與自然語言歧義；
  - 是證明論工作，在 Companion 認知架構中的實作仍在進行。〔V1〕
  - Lex Superior 只在背景中列為 NMAS 常用策略，**沒有被公理化**。〔V1〕
  - 只有三值（Obl／Opt／Imp），沒有分級強度。〔V1〕
- 與本研究關係
  - ⟨A,B,C,D⟩ 是 Conditional Norm 的最小核心，可作為基線。
  - 作者明言跨理論合併尚未做，這正是本研究的空白。
- 相關（V1 為引用存在；內容 V3）
  - Olson & Forbus (2023) "Mitigating Adversarial Norm Training with Moral Axioms," *Proc. AAAI* 37(10): 11882–11889；
  - Olson & Forbus (2021) "Learning Norms via Natural Language Teachings," ACS 2021。

##### 佛教戒律（Vinaya）、儒家禮

**[S40] 負面發現。**
- 英文與中文多組關鍵詞的搜尋，都**沒有找到**對 Vinaya／Pāṭimokkha 或儒家禮的義務邏輯或知識表示形式化。〔V3：搜尋結果只有一般介紹〕
- 最接近的是 *Religions*（MDPI）2023, 14(6): 774 的一篇 Vinaya 分析（https://mdpi.com/2077-1444/14/6/774）。
  - 據搜尋摘要，它分析四波羅夷（pārājika）在意圖、行為、結果上的制裁邏輯，屬結構分析，不是形式系統。〔V3；網頁 403〕
- 搜尋摘要另稱 Pāṭimokkha 比丘 227 條、比丘尼 311 條，並有依嚴重程度的分級罪類。〔V3〕
- 儒家方面，搜尋摘要顯示詮釋者爭論「禮」是規則手冊，還是需要情境判斷的實踐（例如可「depart from such rules when appropriate」）。〔V3〕
- 與本研究關係
  - 這兩個傳統若納入資料集，將是**首次形式化**，沒有可借用的先例。
  - 「情境判斷型」規範（禮）可能根本抗拒條件規則化。這是可行性的風險（我的推論）。

**[S41] Bringsjord, S., & Taylor, J. (2012). "Introducing divine-command robot ethics." 收於 *Robot Ethics*（MIT Press），pp. 85–108。**
- 證據：**V3**（只見 S16 文獻表；內容未讀）
- 這是把「神諭命令論」形式化的機器倫理工作，可能是少數直接處理「宗教型」規範來源的形式化。

#### Inferences
- **反覆出現的「非標準」需求**（跨 Mīmāṃsā、Talmud、伊斯蘭、DDIC）：
  - (1) 義務、禁止、建議不可互相定義（S32、S33、S35）；
  - (2) 分級強度至少五級，加上「better-not」許可（S34、S36、S37）；
  - (3) 以資格或欲求決定適用對象（adhikāra，S30、S33）；
  - (4) 特殊性優先（S32、S27）；
  - (5) 權威來源層級（S30、S32 未來工作）；
  - (6) 時間與重複（S30）；
  - (7) 主體量化（S30）；
  - (8) 豁免與例外（S36 暫略）；
  - (9) 同一傳統內有多種詮釋（S32、S33）。
- **我讀到的宗教形式化，沒有一篇真的形式化了「贖罪、補行、補償」**（對 S30、S32、S33、S36 全文 grep "expia/atone/prāyaś/kaff/qaḍ/make up/reparat/compensat"，只有 S33 一處無關的「compensated by heaven or public」，其餘無結果）。
  - 只有 Prabhākara 的 Śyena 被重構成 CTD，而那是「次理想資格下的義務」，不是補救。
  - 因此「宗教補救義務作為 CTD」是**明顯的研究空白**，同時是新穎性所在。

#### Gaps
- Talmud 論文全文、伊斯蘭的 Rahman & Iqbal 可廢止性研究、Vinaya 的 2023 文章都未讀。
- 印度教 Dharmaśāstra 的 prāyaścitta（贖罪）、伊斯蘭 kaffāra／qaḍāʾ、猶太 teshuvah 與 korban 的形式化，**都沒有找到**（本輪無法再搜尋）。

---

### Q5. 綜合：共同形式表示是否可行？哪些特徵是「必備」？

#### Takeaway

文獻支持**分層判斷**。
- **資料表示層**：共同表示可行，而且已有標準先例。
  - LegalRuleML 已涵蓋大部分欄位；
  - 制度文法 ADICO 已在多領域編碼使用。
- **推論層**：單一共同邏輯不可行。
  - 各傳統在底層邏輯（古典 vs 直覺主義）、算子是否可互相定義、衝突消解機制（文本內部消解 vs 拉比中介）上互相抵觸。
  - 合理方案是 LogiKEy 式的「多邏輯參數化」：每條規範記錄所屬傳統的推論規則與後設規則。

#### Cited Findings

**[S42] Crawford, S. E. S., & Ostrom, E. (1995). "A Grammar of Institutions." *American Political Science Review* 89(3): 582–600.**
- DOI：10.2307/2082975；https://www.cambridge.org/core/journals/american-political-science-review/article/grammar-of-institutions/7D37CD3BC5ED2D9FD57D2EE292958F47
- 證據：**V2**（摘要頁）
- 內容
  - 制度＝「enduring regularities of human action in situations structured by rules, norms, and shared strategies」；語法把制度陳述分為三類。〔V2〕
- 配套文獻：Basurto, Kingsley, McQueen, Smith & Weible (2010) "A Systematic Approach to Institutional Analysis: Applying Crawford and Ostrom's Grammar," *Political Research Quarterly* 63(3): 523–537, DOI 10.1177/1065912909334430。
  - 證據：**V2**（vLex 摘錄頁，只見部分正文）
  - 內容
    - 「The attribute is the individual or organization to which the institutional statement applies」；
    - strategies＝AIC；norms＝ADIC；rules＝ADICO（attribute、deontic、aim、condition、or else）。〔V2〕
    - 作者說論文結尾描述「implementation challenges」，但摘錄未含細節。〔V2〕
- 與本研究關係
  - **ADICO 幾乎與「Conditional Norm」同構**：誰、義務、做什麼、條件、否則（制裁）。
  - 而且已有跨文件、跨國的編碼研究傳統，可以借用編碼手冊與評分者間信度方法。
- 限制
  - ADICO 沒有例外、優先序、補救鏈、權威層級等推論欄位。
  - IG 2.0 的擴充未能核實（見第 5 節）。

**[S43] Schünemann, H., Brożek, J., Guyatt, G., & Oxman, A. (eds.). *GRADE Handbook*（updated October 2013）。**
- URL：https://gdt.gradepro.org/app/handbook/handbook.html
- 證據：**V1**（WebFetch 讀前 1/3；第 6 章正文未讀到）
- 內容（WebFetch 逐字）
  - 「weak also known as conditional recommendations」；
  - 「strong recommendations can result from low or even very low confidence in effect estimates」；
  - 價值與偏好差異大時，傾向給 weak recommendation；
  - 建議的方向與強度「may be modified after taking into account the implications for resource utilization」。〔V1〕
  - 頁面註明已由 GRADE Book 取代。〔V1〕
- 與本研究關係
  - 公衛規範有自己的二級強度（strong／conditional），並且明文把資源使用納入強度判定。
  - 這與宗教的五級評價屬不同尺度，需要對映表，不能直接等同（我的推論）。

**[S9] LegalRuleML（再引）**
- 證據：**V1**
- 已涵蓋的欄位：deontic 類型、強與弱許可、補救鏈、override、defeater、authority、jurisdiction、時間、Bearer 與 AuxiliaryParty、constitutive 與 prescriptive、Alternatives（互斥詮釋）。

**[S32 Example 4、S15、S33]（再引）**
- 證據：**V1**
- 三個實例：道德與法律規範同框；多倫理原則同框；同傳統多作者同框。結果都是「表示可共用，裁決分歧」。

#### Inferences：「必備特徵」清單

依跨文獻重現程度排序；括號內為支持來源。

1. **適用條件與資格**，即二元或條件結構：S1、S5、S30、S33、S9、S42、S27。
2. **例外與可廢止性，並與違反分開**：S4、S3、S32、S36。
3. **補救鏈（CTD）**：S3、S9。宗教端尚無形式化。
4. **優先序**，至少三種來源：特殊性（S32、S27）、權威或來源層級（S30、S32、S25）、時間先後（S27）。
5. **分級強度**：五值（S36、S37）、建議（S32）、better-not 許可（S34）、強與弱許可（S11、S5、S9）、GRADE 的 strong／conditional（S43）、超義務（S13）。
6. **不可互相定義的義務原語**：禁止不等於否定義務（S32、S33、S35）。
7. **角色與對象的相對性**，含主體量化：S30、S42 attribute、S9 Bearer。
8. **方向性與受益者**，允許無指向或指向神：S12、S9 AuxiliaryParty。
9. **時間**：期限、重複、生效：S30、S9、S25。
10. **權威、來源與推得方式**：S9、S38、S30。
11. **構成性規則**（效力條件、counts-as）與規範性規則之分：S2、S9。
12. **多重詮釋**：S9 Alternatives、S32、S33。
13. **結果或理由類型**：業報、獎懲、健康效益。Mīmāṃsā 的禁止與否定義務正是以「結果類型」區分（S33），伊斯蘭以「獎／罰」定義五值（S36）。
14. **資源需求**：沒有任何標準 schema 具備（推論）。若要偵測 (c) 類衝突，必須新增。

#### Gaps
- 沒有找到 ADICO 或 LegalRuleML 被用於宗教文本或健康指引的實證（本輪無法搜尋）。

---

## 3. 引用追蹤發現

**向後追蹤**
- Mīmāṃsā 系列兩次把 Talmud 義務邏輯列為「另一個經典文本」的唯一先例：S30 參考文獻 [1]；S33 註 10「A notable exception is Talmudic logic」。〔V1〕
  - 顯示 2015–2023 年間，他們所知的宗教規範義務邏輯只有這兩個傳統。
- S32 指向兩份衝突消解方法綜述：Batsakis et al. (2018)、Calegari et al. (2019)〔V1 引用；內容未讀〕。也提到 Straßer & Arieli (2019) 的論證式方法。
- S27 的衝突類型學鏈：Ross (1958) → Elhag et al. (1999) 的「grounds of application」→ Santos et al. (2017) NMAS 綜述（lex specialis／posterior／superior 三策略）〔V1 引用〕。
  - 另評 Cholvy & Cuppens (2000) FUSION「did not explicitly consider conditional norms」，以及 Da Silva & Zahn (2014) 的改寫式方法難以維護。〔V1〕
- S2 LogiKEy 的兩項法律推理基本要求取自 LegalRuleML 團隊（Palmirani 等）。並引 Kjos-Hanssen 對 Carmo–Jones DDL 的限制，以及 Liao 等以論證處理道德兩難。〔V1〕
- S19 Vranes 的源流：Jenks (1953) 的狹義定義、Kelsen《Allgemeine Theorie der Normen》(1979) 與〈Derogation〉的「test of violation」、Engisch (1935)、Pauwelyn (2003) 的廣義定義。〔V1〕
- S36 引 Hilpinen & McNamara（Handbook 第 1 冊導論章）：ʿAbd al-Jabbār 的分類接近 Meinong。〔V1 引用〕
  - 由此可見，Handbook 第 1 冊導論章本身就討論過伊斯蘭義務分類（未讀，V3）。
- S4 Prakken & Sergot 引 Loewer & Belzer (1983)、Alchourrón (1993)，這兩人把 Hansson–Lewis 系統解為 prima facie 邏輯；作者反對這種解讀。〔V1〕

**向前追蹤**
- Mīmāṃsā 系列的演進〔V1、V2〕：
  - 2015 TABLEAUX（只有 O）
  - → 2017 JWP
  - → 2018 會議版
  - → 2021 AI&L（加入 F、R 與特殊性）
  - → 2021 DEON「The gentle murder paradox in Sanskrit philosophy」（S33 參考文獻，V1 引用）
  - → 2023 JoLLI（三位作者的邏輯）
  - → 2025 JPL（better-not 許可）
- Vranes 2006 被 Ka Lok Yip 的 *Asian Journal of International Law* 文章（2024 或 2025）當作衝突三型的理論基礎。〔V3〕
- Hill 1987 被 NorMAS 文獻（S21）稱為「an important reference」。〔V1〕
- Olson 等在 2024 年把 NMAS 的消解策略歸結回 SDL 的 inheritance 原則。〔V1〕

**意外發現**
- LegalRuleML 已有「Alternatives」構件，專門表示同一條文的互斥詮釋。〔V1〕
  - 這正好對應宗教傳統內的學派分歧（四大法學派、Mīmāṃsā 三家），可以直接借用。
- Mīmāṃsā 的建議（R）明文允許「兩個無法同時實行的建議並存」。〔V1〕
  - 這是傳統內部對「資源或時間型衝突不算矛盾」的處理先例，對本研究的 (c) 類分類極有參考價值。

---

## 4. 對可行性與新穎性的證據（正反並陳）

### 4.1 支持「共同表示可行」的證據
- **已有標準化、跨主題的規範交換格式**：LegalRuleML（S9，V1）。它的構件幾乎是 Conditional Norm 的超集合，並且原生支援補救鏈、優先序、權威、方向性與多重詮釋。
- **制度文法 ADICO**（S42，V2）與 Conditional Norm 同構，並已有社會科學的大規模編碼傳統。
- **同一表示內混合不同性質規範的先例**：
  - 道德義務與法律禁止（S32 Example 4，V1）；
  - 多倫理原則共用一個情境模型（S15，V1）；
  - 同一經典的三套詮釋邏輯（S33，V1）。
- **後設邏輯層的多邏輯並存技術成熟**：S2 LogiKEy（V1）可在 HOL 中嵌入並比較 SDL、二元義務邏輯與 I/O logic。
- **跨傳統的結構共性確實存在**：Mīmāṃsā 與 Talmud 各自獨立地發現「義務與禁止不可互相定義」（S32、S35，V1／V2）；條件、資格與特殊性在 Mīmāṃsā、法律、NMAS 中反覆出現（S32、S27、S25）。

### 4.2 反對或限制可行性的證據
- **沒有一個現成邏輯能「out of the box」表示單一宗教傳統**，遑論多個（S32 逐字，V1）。
- **各傳統的底層邏輯互相抵觸**：Talmud 用直覺主義（S35，V2）；Mīmāṃsā 因承認歸謬法而明確選古典（S30，V1）。所以「單一推論邏輯」不可行。
- **衝突消解機制性質不同**：Mīmāṃsā 追求文本內部一致；Talmud 依賴拉比中介，追求「practical」解（S33 註，V1）。前者可演算法化，後者本質上需要權威裁量。
- **同一傳統內部也不是單一規範體系**：三位 Mīmāṃsā 作者需要三套邏輯，對悖論的表現也不同（S33，V1）。資料集必須以「傳統 × 學派／詮釋者」為單位，否則衝突計數受詮釋選擇支配。
- **語言歧義直接影響分級編碼**：梵文同一詞可表義務或建議（S32，V1）。伊斯蘭五值在 Qurʾān 或 Hadith 中沒有明言（S37，V1）。
- **作者自承捕捉不到的部分**：
  - 豁免與例外（S36 略去「旅行免齋」，V1）；
  - 主體量化、時間、權威衝突（S30，V1）；
  - 來源層級（S32 未來工作，V1）；
  - 跨理論合併與 lex superior（S27，V1）。
- **原理性批評**：規範集無法預見所有情境，衝突消解需要系統外的人（S18，V1）。儒家「禮」被部分詮釋者視為情境判斷，而非規則（S40，V3）。
- **覆蓋缺口**：佛教戒律、儒家禮沒有任何形式化先例（S40，V3 負面結果）。
- **機器倫理中的「多理論可組態系統」仍屬少數**（不到 10%），混合系統也沒有增長（S16，V1）。
- **資源型衝突**沒有成熟的形式工具（S28 負面結果，V1；S29 只處理許可，V2）。

### 4.3 如何區分 (a) 真／邏輯衝突、(b) 表面衝突、(c) 資源型實務衝突

這是**推論**，依據在括號內。建議對每一對可能衝突的規範 (N1, N2)，依序做三層可滿足性測試。

1. **適用層**
   - 先把條件、資格、例外、時間、主體全部明示，再檢查是否存在一個情境 s，使 N1 與 N2 同時適用。
     - 依據：Elhag et al. 的「grounds of application」與 Olson 等的情境相交（S23、S27）；Prakken–Sergot 的海邊小屋例外（S4）；Prabhākara 以資格消解 Śyena（S30、S33）。
   - 若不存在 → **(b) 表面衝突，因適用條件不交而消失**。
   - 若存在，但傳統自身的後設規則能決定優先 → **(b') 傳統內可消解**。後設規則包括特殊性（guṇapradhāna、lex specialis，S32、S27）、來源層級（S30、S32）、時間先後（S27）。
   - CTD 結構（主義務被違反後的次義務）也屬此類：不是衝突，而是補救（S1、S3、S4）。
2. **邏輯層**
   - 在共同適用的 s 中，檢查兩者的義務輸出是否在**每一個**可能世界都不可共存，例如 O p ∧ O ¬p、O p ∧ F p。
   - 若是 → **(a) 真衝突**，對應 Kelsen 的「necessary」與 Ross 的 total-total（S19、S22）。
   - 傳統內的處理方式可以並列記錄，例如 Maṇḍana 承認 Śyena 是真兩難（S33）；vikalpa 把兩者降為可選（S32）。
   - 許可對禁止屬 Vranes 或 Hill 意義的 collision 或單邊潛在衝突（S19、S20），應另列。
3. **可行層**
   - 若在某可能世界兩者可以同時遵守（Marcus-一致，S26），就把資源與情境約束 R（時間、金錢、水、身體能力、唯一的救援機會）加為背景事實，再檢查在 s ∧ R 下能否同時遵守。
   - 若不能 → **(c) 實務或資源衝突**，對應 Kelsen 的「potential」衝突、Vranes 的「incompatible not logically, but merely empirically」（S19），以及 SEP 的溺水與慈善例子（S26）。
   - 技術上可借用 I/O logic 的約束集 C（S5）、LogiKEy／bMDL 的 alethic 層（S2、S30），或 Vasconcelos 等的變數約束（S25）。
   - 需要注意：**沒有現成邏輯原生支援「共享資源預算」**（S28、S29），需自訂。
- **附帶規則**：對建議類規範，(c) 類衝突可能不算違反。Mīmāṃsā 明言兩個不能同時實行的求雨建議「both remain in force」（S32），所以 (c) 的嚴重度應依強度分級加權。

### 4.4 對「Conditional Norm」假說 schema 的檢驗

原假說欄位：who、must／should／may／must-not、what、conditions、exceptions、authority、sanction。

依文獻，**必須新增或細分**的部分如下：
1. **義務類型**：至少要有獨立原語 O／F／R（建議）／D（不鼓勵）、強許可、弱許可、better-not 許可（S32、S34、S36、S11、S9）。
2. **觸發類型**：區分「條件或資格觸發」「例外觸發的替代義務」「違反觸發的補救」（S4、S3、S33）。
3. **補救鏈**：有序串列（S3、S9 SuborderList）。
4. **優先關係**：需要特殊性、來源層級、時間三種，並註明這是哪個傳統的後設規則（S32、S27、S30）。
5. **受益者或指向**：可以為空（S12、S9）。
6. **時間與頻率**：例如 nitya／naimittika／kāmya（S32、S30）。
7. **詮釋或學派**：Alternatives（S9、S33）。
8. **構成性規則**：效力條件（S2、S9）。
9. **結果類型**：業報、獎懲、健康效益（S33、S36、S43）。
10. **資源需求**：新增，用於 (c) 類偵測（推論）。

「sanction」欄位本身也要分型：法律或社會制裁、宗教獎懲、純結果性（健康）。因為 Mīmāṃsā 與伊斯蘭的形式化，都是以「結果或獎懲的型態」來定義義務類型（S33、S36）。

### 4.5 新穎性判斷
- **未找到**：把多個宗教傳統、世俗倫理與健康指引放進同一形式表示，並做覆蓋度、密度、衝突比較的研究。
  - 最接近的是：單一傳統的形式化（S30–S36）；同一傳統多作者比較（S33）；抽象倫理原則比較（S15）；道德與法律混合示例（S32）。
  - Olson 等明言跨理論合併尚未做（S27，V1）。
  - **這是缺乏證據，不是證明沒有**：本輪搜尋配額用盡，無法進一步排除。
- **宗教補救義務作為 CTD 的形式化**，在讀到的文獻中完全沒有（4.2、Q4 Inferences）。這是具體的新穎性切入點。

---

## 5. 未能驗證的線索

以下都**未能在本輪核實**。原因包括 WebSearch 配額用盡、網站擋爬蟲，或只出自我的背景知識。使用前必須查證。

1. **von Wright, G. H. (1963). *Norm and Action*. Routledge & Kegan Paul.**
   - 書目存在已由 S36 參考文獻核實（V1）。
   - 我的背景知識是：書中列出 prescription 的組成要素，包括 character、content、condition of application、authority、subject、occasion、promulgation、sanction。這與 Conditional Norm 幾乎一一對應。**未核實**，應優先查證，可能是最早的「規範 schema」先例。
   - 規範、規範表述、規範命題之分也未核實。
2. **Frantz, C. K., & Siddiki, S. (2021/2022). "Institutional Grammar 2.0: A specification for encoding and analyzing institutional design." *Public Administration*, DOI 10.1111/padm.12719。**
   - DOI 確實轉址到 Wiley，但頁面回 403，內容未讀。
   - 背景知識：IG 2.0 加入構成性陳述與巢狀結構。未核實。
3. **伊斯蘭 ḥuqūq Allāh（神的權利）與 ḥuqūq al-ʿibād（人的權利）之分**
   - 可能文獻：Emon, A. M. (2006) "Ḥuqūq Allāh and Ḥuqūq al-ʿIbād: A Legal Heuristic for a Natural Rights Regime," *Islamic Law and Society* 13(3)。
   - 背景知識，未核實。這是宗教義務「對方是誰」的傳統內分類，可直接對應 Hohfeld 方向性欄位。
4. **猶太律法 bein adam la-Makom（人與神之間）與 bein adam la-chavero（人與人之間）之分**：背景知識，未核實。用途同上。
5. **伊斯蘭 farḍ ʿayn（個人義務）與 farḍ kifāya（集體充足義務）**
   - 背景知識，未核實。這對個體主義義務邏輯是挑戰。
   - Porello (2018) DEON 群體規範邏輯（V3）可能是形式工具。
6. **齋戒的補行與贖罪**：《古蘭經》2:184 對病人與旅人的補齋與 fidya；故意破齋的 kaffāra。
   - 背景知識，未核實。S36（V1）只確認「旅行時齋戒不是義務」被作者當作例外的例子而略去。
   - 這是測試「例外觸發替代義務」與「違反觸發補救」之分的理想案例。
7. **Abraham, Gabbay & Schild 的 Talmud 時間或回溯條件研究**（例如 "Contrary to time conditionals in Talmudic logic"，AI & Law 2012?）：背景知識，未核實。
8. **Santos, J. S., Zahn, J. O., Silvestre, E. A., Silva, V. T., & Vasconcelos, W. W. (2017). "Detection and resolution of normative conflicts in multi-agent systems: a literature survey." *JAAMAS*, DOI 10.1007/s10458-017-9362-z。**
   - V3，僅搜尋摘要。S27 以它作為三策略的來源（V1 引用）。
9. **Zamborlini, V., et al. (2017). "Analyzing interactions on combining multiple clinical guidelines." *Artificial Intelligence in Medicine*, DOI 10.1016/j.artmed.2017.03.012。**
   - DOI 確實轉址到 Elsevier（PII S0933365717301501），內容 403 未讀。
   - 背景知識：以 TMR 模型偵測臨床指引建議間的矛盾、重複、替代等互動。這可能是健康規範衝突偵測最直接的先例，建議交由健康規範串流核實。
10. **NorMAS 的「practical reasoning with norms」研究**（例如 Shams, De Vos, Padget & Vasconcelos 2017 前後）：
    - 背景知識，未核實。可能把規範、目標、時間與資源一起排程，是 (c) 類衝突最接近的形式先例。
11. **Lokhorst, G. J. C. (1997) 的 deontic linear logic**：只在 S29 摘要中被提及（V2 提及，內容 V3）。
12. **Goble, L. (2013). "Prima Facie Norms, Normative Conflicts, and Dilemmas." Handbook 第 1 冊 p. 241**：V3（目錄片段）。這是衝突容忍邏輯的系統綜述，建議優先取得。
13. **Hilpinen, R., & McNamara, P. (2013). Handbook 第 1 冊的導論章**：據 S36 轉述，討論過 ʿAbd al-Jabbār 的分類（V1 轉述）。原文未讀。
14. **Governatori, G. (2018). "Practical Normative Reasoning with Defeasible Deontic Logic." Reasoning Web 2018, LNCS 11078, pp. 1–25**：V3。
15. **Carmo, J., & Jones, A. J. I. (2002). "Deontic logic and contrary-to-duties." *Handbook of Philosophical Logic* vol. 8**：S2、S33 都引用（V1 引用），內容未讀。
16. **Ka Lok Yip,〈Reconceptualizing norm conflict in international law〉, *Asian Journal of International Law*（2024 或 2025）**：V3。據稱以 Vranes 為衝突三型的理論基礎。
17. **Berreby et al. 2017／2018 的法文期刊版（*Revue d'Intelligence Artificielle* 32: 479–518）**、**Bonnemains et al. 2018**（*Ethics and Information Technology* 20(1): 41–58）、**Ganascia 2007**：都是多倫理原則同框比較的候選，內容未讀（V3 或僅見 S16 文獻表）。
18. **Vinaya 罪類分級**（pārājika 至 dukkaṭa）與「未遂得較輕罪」的結構：搜尋摘要層級（V3）。若屬實，是天然的「分級＋條件」規範集，形式化難度可能低於預期。

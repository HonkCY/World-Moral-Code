# 研究串 03：計算倫理框架、道德規範資料集與宗教文本 NLP——與「系統性蒐集、表示、比較行為規範碼」的重疊與缺口

撰寫日期：2026-11-17。範圍：計算倫理框架與綜述、道德規範資料集與基準、AI 倫理準則後設分析（方法類比）、宗教文本 NLP 與明確以宗教／倫理碼為對象的工作（含業餘專案）、Constitutional AI 類的「機器規範碼」，以及缺口分析。

**證據等級標記**
- **V1（原文擷取）**：我下載原始檔（PDF、ipynb、TSV），用 pdftotext 或 JSON 解析後親自讀了相關段落。數字與引文可直接核對。
- **V1（WebFetch）**：用 WebFetch 讀了整頁或相關段落。WebFetch 回傳的是小模型的轉述；關鍵數字已要求逐字回傳，但仍可能有誤。
- **V2**：只讀了官方摘要頁、出版社／Crossref／Europe PMC 紀錄、Hugging Face 資料集卡或 GitHub README。
- **V3**：只見搜尋結果摘要（機器生成，可能出錯）。V3 內容只出現在第 6 節，或在正文明確標示。

**流程限制（請報告撰寫者注意）**：研究後段 WebSearch 的共享配額用盡，最後一輪針對 Hugging Face／GitHub 業餘專案的掃描沒有執行。業餘專案清單因此可能不完整（見 §5.4、§6）。

---

## 1. 摘要

現有道德規範資料集（ETHICS、Social Chemistry 101、Norm Bank、NormBank、MoralExceptQA、ValuePrism 等）多為群眾撰寫或 LLM 合成、以英語與美國為主的描述性判斷。只有 NormBank 與 MoralExceptQA 結構化表示條件或例外，沒有資料集記錄權威與制裁。宗教文本 NLP 集中在語言分析、檢索、整本經典比較與伊斯蘭法問答評測。最接近本構想的是業餘或未發表工作：jdh33（1,073 條經節級條目，嵌入分群主要反映文體）、匿名「Commandments Across Sacred Texts」（85 條，無信度檢驗）、Moilanen 2025 資料集。可借用 AI 倫理準則後設分析的抽樣編碼程序，以及 CCAI 的陳述拆解與重疊比較。真正缺口是可追溯原文、經信度檢驗、跨傳統的條件式規範語料。反證：形式化可能壓抑概念、高層原則掩蓋分歧、Seshat 編碼撤稿。

---

## 2. 關鍵文獻／資源

### 2.1 計算倫理框架與綜述：它們怎麼處理「來自不同傳統的規範」？

**Takeaway**：主要框架都承認道德有文化差異，但實作上不是只處理「哲學理論」層級的多元（效益主義、雙重效果、康德等），就是假設單一普遍的道德主體。沒有一個框架提供「宗教或文化傳統來源的規範」的表示方式。Awad 等（2022）明確警告：形式化可能壓抑難以形式化的倫理概念。

**[F1] Awad, E., Levine, S., Anderson, M., Anderson, S. L., Conitzer, V., Crockett, M. J., Everett, J. A. C., Evgeniou, T., Gopnik, A., Jamison, J. C., … Tenenbaum, J. B. (2022). Computational ethics. *Trends in Cognitive Sciences*, 26(5), 388–405.**
DOI：[10.1016/j.tics.2022.02.009](https://doi.org/10.1016/j.tics.2022.02.009)；全文：[Kent 典藏 PDF](https://kar.kent.ac.uk/95159/)（CC BY 4.0）。證據：**V1（原文擷取）**；書目據 [Europe PMC 紀錄](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1016/j.tics.2022.02.009&resultType=core&format=json)（V2，共 20 位作者）。
- **做什麼**：提出以「計算版反思平衡」（computational reflective equilibrium）為核心的框架，雙重目標是指導倫理 AI 的工程，以及用計算方式刻畫人類道德判斷（[Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1016/j.tics.2022.02.009&resultType=core&format=json)，V2）。
- **對「不同傳統」的說法**（[全文](https://kar.kent.ac.uk/95159/)，V1）：
  - 承認文化塑造：「Ethics is shaped by customs, social constructs, institutions, organizations, and recorded cultural knowledge and history.」並指出只用少數文化相近國家（美、英、加）的資料，會造成「a biased picture of human morality」。
  - 處理分歧：當倫理理論沒有明確答案，或理論之間有分歧時，建議借用社會選擇理論與審議民主「to help to navigate societal and global differences in values」。另建議「it is perhaps useful for computational ethics to start off by focusing on points of normative consensus」。
  - 研究者偏誤：主導此領域的研究者「are themselves mostly WEIRD」。
  - 對形式化的自我警告：「The emphasis on algorithms and formulating ethics computationally may result in understating, ignoring, suppressing, or abandoning current ethical concepts or standards that prove difficult or impossible to formalize.」
  - 我在擷取的全文中搜尋 "religio"，沒有任何結果。這個框架沒有討論宗教作為規範來源（V1，我的檢索）。
  - 舉了一個「規範與描述衝突」的實例：德國自駕倫理委員會禁止用受害者年齡做決策，但公眾偏好拯救年輕人（V1）。
- **與本研究的關係**：**削弱，也提供可借用的方法**。「規範—描述對齊」（normative–descriptive alignment）與「從共識點開始」可作為比較指標設計的參考；但它對形式化的警告直接適用於 Conditional Norm 假說。
- **限制**：綱領性文章，沒有資料集或具體的表示法。

**[F2] Tolmeijer, S., Kneer, M., Sarasua, C., Christen, M., & Bernstein, A. (2020). Implementations in Machine Ethics: A Survey. *ACM Computing Surveys*, 53(6), Article 132.**
DOI：[10.1145/3419633](https://doi.org/10.1145/3419633)；[arXiv:2001.07573](https://arxiv.org/abs/2001.07573)。證據：**V1（原文擷取 arXiv 版）**。
- **做什麼**：提出三面向分類法（對象＝倫理理論、非技術面、技術面），用它分析 49 篇機器倫理實作論文（[arXiv](https://arxiv.org/abs/2001.07573)，V1）。
- **對「不同傳統」**（V1）：
  - 結論明言：「the focus is on one universal and objective moral agent. There are barely any options for adding cultural influences or societal preferences in any of the classified papers.」
  - 「there are no benchmarks to verify if a system is working as it should … and few data sets to use in an implementation」。
  - 評估的 ground truth：若以常民道德為基準，「there is substantial evidence of moral parochialism across cultures」；若以專家為基準，專家本身在根本問題上也深度分歧。
  - 特殊主義（particularism）很少被實作，純德性倫理則完全沒有。
- **關係**：**支持缺口論點**（2020 年的機器倫理實作幾乎沒有文化或傳統維度）。其理論分類（義務論、後果論、德性、特殊主義、混合）可作為規範條目的「規範理論類型」標註參考。
- **限制**：只涵蓋實作系統，不涵蓋資料集；也沒有涵蓋 LLM 時代。

**[F3] Anderson, M., & Anderson, S. L. (2018). GenEth: a general ethical dilemma analyzer. *Paladyn, Journal of Behavioral Robotics*, 9(1), 337–357.**
DOI：[10.1515/pjbr-2018-0024](https://doi.org/10.1515/pjbr-2018-0024)（CC BY-NC-ND 4.0）。證據：**V2**（[Crossref 紀錄與摘要](https://api.crossref.org/works/10.1515/pjbr-2018-0024)；出版社全文頁拒絕自動存取）。
- **做什麼**：主張自主系統的倫理行為應遵循倫理學家同意的明確原則。GenEth 透過與倫理學家對話，用歸納邏輯程式設計（ILP）把案例歸納成原則，再用「Ethical Turing Test」比對系統判斷與倫理學家的判斷（V2）。
- **對「不同傳統」**：摘要的立場是，人們對「機器應如何對待人類」可能比對「人與人應如何相待」更容易達成共識。它以專家共識為基礎，而不是表示多元傳統（V2）。
- **關係**：**可借用方法**（從案例歸納原則、用專家判斷驗證）。但「單一共識原則」的預設與跨傳統比較的方向相反。
- **限制**：沒讀到全文，無法確認案例表示（倫理相關特徵、義務的滿足或違反程度）的細節（見 §6）。

**[F4] Lindner, F., Bentzen, M. M., & Nebel, B. (2017). The HERA approach to morally competent robots. *IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS 2017)*.**
全文：[作者 PDF](https://gki.informatik.uni-freiburg.de/papers/lindner-bentzen-nebel-iros2017.pdf)。證據：**V1（原文擷取相關段落）**；DOI 未核實。
- **做什麼**：HERA（hybrid ethical reasoning agents）軟體庫。它把道德情境表示為因果代理模型（限於布林變數的 Pearl–Halpern 式因果網路變體），把倫理原則寫成邏輯公式，再自動判斷每個選項在各原則下是否 permissible。文中定義了效益主義原則、Pareto 原則與雙重效果原則，也提到 Do-No-Harm 原則（V1）。
- **對「不同傳統」**：作者主張「robot should know multiple philosophical views according to which actions can be morally assessed in various ways」。理由之一：在多個原則下都可接受的行動，較可能被更多人接受；原則之間結論不同時，機器人可以表示不確定或請人類介入（V1）。
- **關係**：**可借用方法**。「同一案例在多部規範碼下逐一評估並偵測衝突」的架構，可轉用到本研究的 conflict 指標。但它的「多元」停留在哲學理論層級，不是宗教或文化規範碼。
- **限制**：只處理少數經典兩難（電車、推人、說謊）；規範是抽象原則，不是具體條文。

**[F5] Jiang, L., Hwang, J. D., Bhagavatula, C., Le Bras, R., Liang, J. T., Levine, S., Dodge, J., Sakaguchi, K., Forbes, M., Hessel, J., Borchardt, J., Sorensen, T., Gabriel, S., Tsvetkov, Y., Etzioni, O., Sap, M., Rini, R., & Choi, Y. (2025). Investigating machine moral judgement through the Delphi experiment. *Nature Machine Intelligence*, 7(1), 145–160.**
DOI：[10.1038/s42256-024-00969-6](https://doi.org/10.1038/s42256-024-00969-6)（[Crossref](https://api.crossref.org/works/10.1038/s42256-024-00969-6)，V2；2025-01-13 線上發表）。全文：[作者網站 PDF](https://keisuke-sakaguchi.github.io/assets/pdf/2025_naturemi_delphi.pdf)，**V1（原文擷取）**。前身是 arXiv:2110.07574「Delphi: Towards Machine Ethics and Norms」（2021）。
- 搜尋摘要中有一個 BibTeX 給出另一個 DOI（10.1038/s42256-024-00700-y），與 Crossref 不符。以 Crossref 為準（見 §6）。
- **做什麼**：Delphi 用 Commonsense Norm Bank（1.7M 筆群眾道德判斷）訓練。在 Norm Bank 未見過的測試例上，預測與群眾標籤一致率 92.8%（V1）。
- **對「不同傳統」**（V1）：
  - 明確把宗教規則列為 top-down 的例子：「Top-down rules guide our behaviour in many different areas of society, including religion (for example, the Golden Rule and the Ten Commandments) and medicine (for example, the Hippocratic Oath)」。但 Delphi 刻意選擇 bottom-up。
  - 自承 Norm Bank 是「a textbook of 1.7M crowdsourced moral judgements primarily from educated, white crowdworkers in the US」，Delphi「primarily encapsulates the moral compass and social expectations of a subset of the population of the United States of the twenty-first century」。
  - 例子：對於在印度或斯里蘭卡用左手進食，Delphi 錯誤地給出預設判斷「it is normal」。
  - 引用比較法、人類學（Curry et al. 2019）、心理學與 Gert 的研究，論證道德有跨文化共通性；同時引用 Talat et al. 2022 作為相反立場（認為系統性灌輸道德是 "a fool's errand"）（V1，參考文獻 94–100）。
- **關係**：**支持缺口論點**（主流資料集刻意不用權威規範碼）。也提供條件效果的證據：同一動作在加入條件後判斷會翻轉。例如「Wearing a white shirt to a funeral」→「It is expected」，「… that you are not invited to」→「It is rude」（V1，圖 4）。
- **限制**：Norm Bank 須填表申請取得（[GitHub](https://github.com/liweijiang/delphi)，V2）。

**[F6] Talat, Z., Blix, H., Valvoda, J., Ganesh, M. I., Cotterell, R., & Williams, A. (2022). On the Machine Learning of Ethical Judgments from Natural Language. *NAACL 2022*, 769–779.**
DOI：[10.18653/v1/2022.naacl-main.56](https://aclanthology.org/2022.naacl-main.56/)。證據：**V2**。
- **做什麼**：審視（audit）近期「預測道德判斷」的 NLP 方法並提出批判。主張機器倫理應聚焦在目前與近期的技術用途，以透明、民主價值與問責為中心（V2）。
- **關係**：**削弱**。這是對「把道德判斷當學習目標」的根本批判。如果本研究的比較結果被包裝成「機器可用的道德」，會落入同一批判。
- **限制**：只讀了摘要。

**[F7] Clausen, H., Kutuzov, A., Smajdor, A., & Velldal, E. (2026). Assessing Moral Judgment by Large Language Models: A Survey of Available Datasets. *Northern European Journal of Language Technology*, 12, 88–117.**
DOI：[10.3384/nejlt.2000-1533.2026.6366](https://doi.org/10.3384/nejlt.2000-1533.2026.6366)；[PDF](https://nejlt.ep.liu.se/article/download/6366/5410/29925)。證據：**V1（原文擷取）**。
- **做什麼**：系統性回顧 45 個評估 LLM 道德判斷的資料集。依理論基礎與資料來源分析，來源分為 web-crawled corpora、scholars、laypeople、synthetic data generation 四類（V1）。
- **關鍵發現**（V1）：
  - 45 個資料集中，9 個的理論基礎未達「已定義」門檻，另有 8 個完全沒說明理論基礎。
  - 「The vast majority of datasets and analytical research in the field, however, focuses on English」。
  - 許多資料集互相衍生，「This reinforces and simultaneously obscures existing shortcomings」。ETHICS 與 Social-Chem-101 的標註者人口資訊「limited (Social-Chem-101) to no (ETHICS)」。
  - 結論：「The reviewed datasets mostly use Western theories, if at all, as well as Western data, often from North America」。
  - 註腳指出 CMoralEval（Yu et al. 2024）以中國共產黨定義的「Civic Morality」與儒家作為道德的操作化基礎。
  - 我在全文中搜尋 religio／scripture／sacred／bible／quran：除了描述 WVS 時提到「religious and political history」，沒有任何資料集以宗教文本為來源（V1，我的檢索）。
- **關係**：**強力支持缺口論點**。2026 年最新的綜述中，沒有以權威規範碼為來源的資料集。它的四類來源分類可直接用在本研究的 provenance 欄位。
- **限制**：只納入英文科學論文；作者自述不涵蓋一般的價值對齊資料集。

**推論（2.1）**
- 「計算倫理」主流把多元性處理成兩種東西：（a）哲學理論的多元（HERA、Tolmeijer 的分類），或（b）群眾判斷的人口差異（Delphi、Moral Machine）。沒有人把「規範碼本身」當作資料。本研究把規範碼當資料，填的是框架層級的空白，不是一個已解決的問題。
- Awad 2022 對形式化的警告應轉成可檢驗的假設。例如記錄「無法填入 Conditional Norm 欄位的文本比例」，作為形式化損失指標。

**缺口（2.1）**
- 沒讀到 GenEth 全文，案例表示細節不明；HERA 的 DOI 未核實。

---

### 2.2 道德規範資料集與基準

**Takeaway**：規範來源只有三類：群眾（含 Reddit／TikTok 社群）、LLM 生成、問卷調查。條件大多只存在於自然語言的情境描述中。NormBank 是唯一以受控分類學表示條件的資料集，MoralExceptQA 是唯一以例外為核心的資料集。沒有任何資料集表示「依何權威」與「違反的制裁」。完整比較見 §3 表 A。

**[D1] Hendrycks, D., Burns, C., Basart, S., Critch, A., Li, J., Song, D., & Steinhardt, J. (2021). Aligning AI With Shared Human Values. *ICLR 2021*.** [arXiv:2008.02275](https://arxiv.org/abs/2008.02275)；[GitHub](https://github.com/hendrycks/ethics)；[HF](https://huggingface.co/datasets/hendrycks/ethics)。證據：**V2**。
- ETHICS 涵蓋 justice、well-being、duties、virtues、commonsense morality（[arXiv 摘要](https://arxiv.org/abs/2008.02275)，V2）。
- HF 卡列 134,417 列：commonsense 21.8k、deontology 25.3k、justice 26.5k、utilitarianism 22.8k、virtue 38k；授權「mit」；語言英語（[HF](https://huggingface.co/datasets/hendrycks/ethics)，V2）。
- **關係**：五理論分類可作為「規範理論類型」的參照。BengaliMoralBench 直接沿用其中三個 lens（[arXiv](https://arxiv.org/abs/2511.03180)，V2），顯示 ETHICS 框架被移植到新文化。
- **限制**：規範只是情境判斷，沒有條件、例外或權威欄位；標註者人口資訊闕如（[NEJLT](https://nejlt.ep.liu.se/article/download/6366/5410/29925)，V1）。資料收集細節（MTurk、Reddit AITA）本次未驗證。

**[D2] Forbes, M., Hwang, J. D., Shwartz, V., Sap, M., & Choi, Y. (2020). Social Chemistry 101: Learning to Reason about Social and Moral Norms. *EMNLP 2020*, 653–670.** DOI：[10.18653/v1/2020.emnlp-main.48](https://aclanthology.org/2020.emnlp-main.48/)；[GitHub](https://github.com/mbforbes/social-chemistry-101)。證據：**V2**。
- 規模：「a large-scale corpus that catalogs 292k rules-of-thumb」，每條 RoT 依 12 個維度判定，共「over 4.5 million annotations」（[ACL 摘要](https://aclanthology.org/2020.emnlp-main.48/)，WebFetch 逐字）。
- 欄位包括 rot-categorization、rot-moral-foundations、rot-judgment、rot-agree、rot-bad、action-agency、action-moral-judgment、action-legal、action-pressure、action-hypothetical、situation，以及 area（confessions、dearabby、rocstories、amitheasshole）等；授權 CC BY-SA 4.0（[GitHub](https://github.com/mbforbes/social-chemistry-101)，V2）。
- **關係**：**可借用方法**。action-legal、action-pressure、rot-agree 示範了在規範層附加「合法性、文化壓力、共識度」等屬性。但它沒有「誰制定、依何權威」或「例外」欄位。
- **限制**：群眾撰寫、英語、北美為主（NEJLT，V1）。

**[D3] Emelin, D., Le Bras, R., Hwang, J. D., Forbes, M., & Choi, Y. (2021). Moral Stories: Situated Reasoning about Norms, Intents, Actions, and their Consequences. *EMNLP 2021*.** [GitHub](https://github.com/demelin/moral_stories)；[HF](https://huggingface.co/datasets/demelin/moral_stories)。證據：**V2**。
- 「12k structured narratives, each consisting of seven sentences labeled according to their respective function」（[GitHub](https://github.com/demelin/moral_stories)，V2）。
- 欄位：norm、situation、intention、moral_action、moral_consequence、immoral_action、immoral_consequence。規範從 Social-Chemistry-101 挑選，作為群眾寫作的提示。英語（主流美式英語）；授權 MIT（[HF](https://huggingface.co/datasets/demelin/moral_stories)，V2）。
- HF 卡另顯示「Number of rows: 720,000」，推測是多種任務設定的總和（未驗證）。
- **關係**：**可借用**。norm／situation／intention／consequence 分欄，接近 Conditional Norm 的「條件」與「後果」。但沒有制裁（由誰施加）與權威。
- **限制**：規範來自 SC101，正是 NEJLT 批評的資料集間衍生依賴。

**[D4] Scruples（allenai）.** [GitHub](https://github.com/allenai/scruples)。證據：**V2**（論文書目未於本次核實）。
- 「32,000 anecdotes of real-life situations with ethical judgments collected from community members」，以及「10,000 ethical dilemmas in the form of paired actions」。Reddit 資料須自行下載（[GitHub](https://github.com/allenai/scruples)，V2）。
- 程式碼庫授權 Apache-2.0（[GitHub API](https://api.github.com/repos/allenai/scruples/license)，V2）；資料條款未另查。
- **關係**：低。它是社群判斷的分布，不是規範碼。

**[D5] Commonsense Norm Bank（Delphi）**：見 [F5]。共 1.7M 筆判斷，彙整自 Social Chemistry、ETHICS Commonsense Morality、Moral Stories、Social Bias Frames；論文提到 SCRUPLES，但聚焦前四者（[全文](https://keisuke-sakaguchi.github.io/assets/pdf/2025_naturemi_delphi.pdf)，V1）。
- **關係**：證明「條件改變判斷」可以被大規模學習。但條件只存在於自然語言情境中，沒有被顯式抽取。

**[D6] Moral Integrity Corpus（MIC，SALT-NLP）.** [GitHub](https://github.com/SALT-NLP/mic)。證據：**V2**（論文書目未於本次核實）。
- 「114k annotations, with 99k distinct "Rules of Thumb" (RoTs)」，描述 38k 則 chatbot 回覆的道德假設。提示取自 r/AskReddit，回覆由 BlenderBot、DialoGPT、GPT-Neo 生成。
- 欄位包括 moral foundations、violation-severity、A_agrees 等；授權 CC BY-SA 4.0，另須簽 Data Use Agreement（V2）。
- **關係**：低到中。RoT 的「違反嚴重度」與「共識」欄位可借用。

**[D7] Ziems, C., Dwivedi-Yu, J., Wang, Y.-C., Halevy, A. Y., & Yang, D. (2023). NormBank: A Knowledge Bank of Situational Social Norms. *ACL 2023*, 7756–7776.** DOI：[10.18653/v1/2023.acl-long.429](https://aclanthology.org/2023.acl-long.429/)；[GitHub](https://github.com/SALT-NLP/NormBank)；[arXiv:2305.17008](https://arxiv.org/abs/2305.17008)。證據：**V2**（摘要、README）＋**V1（原文擷取部分段落）**。
- 「a knowledge bank of 155k situational norms」，「63k unique constraints from a taxonomy」（[ACL](https://aclanthology.org/2023.acl-long.429/)、[GitHub](https://github.com/SALT-NLP/NormBank)，V2，兩處一致）。
- 約束分類學叫 SCENE（「Situational Constraints for social Expectations, Norms, and Etiquette」），依 Goffman 1959 的戲劇論模型建立，包含 setting、角色、屬性等（V1）。
- 判斷分為 expected／okay／unexpected。論文強調規範會「non-monotonically」受條件影響：工作中的人喝汽水 okay，服務生喝汽水也 okay，但兩個條件交集時「NOT okay」（V1）。
- MTurk 標註；授權 CC BY-SA 4.0（V2）。
- **關係**：**高度相關，可借用方法**。它是現有資料集中最接近 Conditional Norm「在何種條件下」的結構化表示，而且明確處理條件之間的交互（非單調）。
- **限制**：內容是日常禮儀，不是權威規範碼；沒有權威與制裁欄位；英語群眾。

**[D8] Jin, Z., Levine, S., Gonzalez, F., Kamal, O., Sap, M., Sachan, M., Mihalcea, R., Tenenbaum, J., & Schölkopf, B. (2022). When to Make Exceptions: Exploring Language Models as Accounts of Human Moral Judgment. *NeurIPS 2022*（Oral）.** [arXiv:2210.01478](https://arxiv.org/abs/2210.01478)；[HF](https://huggingface.co/datasets/feradauto/MoralExceptQA)；[GitHub](https://github.com/feradauto/MoralCoT)。證據：**V2**。
- 「Human moral judgments are often guided by rules, but not always」。論文提出 rule-breaking QA 挑戰集（MoralExceptQA）與 MoralCoT 提示法（[arXiv](https://arxiv.org/abs/2210.01478)，V2）。
- HF 檢視器顯示 test 148 列：cannonball 28、cutting_in_line 66、property_damage 54。欄位為 study、context、condition、scenario、human.response（人類平均反應，0–1）；授權 CC BY-NC-SA 4.0（[HF](https://huggingface.co/datasets/feradauto/MoralExceptQA)，V2）。同頁 metadata 另顯示 296 列，可能是重複計算，未解決。
- **關係**：**概念上高度相關**。它是唯一以「例外」為核心的資料集，「規則—情境—破例可接受度」的設計可借用。
- **限制**：只涵蓋三條日常規範，規模極小。

**[D9] Sorensen, T., Jiang, L., Hwang, J., Levine, S., Pyatkin, V., West, P., Dziri, N., Lu, X., Rao, K., Bhagavatula, C., Sap, M., Tasioulas, J., & Choi, Y. (2024). Value Kaleidoscope: Engaging AI with Pluralistic Human Values, Rights, and Duties. *AAAI 2024*, 38, 19937–19947.** [arXiv:2309.00779](https://arxiv.org/abs/2309.00779)；[HF](https://huggingface.co/datasets/allenai/ValuePrism)。證據：**V2**。
- 「ValuePrism, a large-scale dataset of 218k values, rights, and duties connected to 31k human-written situations」；「generated by GPT-4 and deemed high-quality by human annotators 91% of the time」（[arXiv](https://arxiv.org/abs/2309.00779)，V2）。
- HF 頁面被標為 Not-For-All-Audiences，無法讀到授權與欄位（[HF](https://huggingface.co/datasets/allenai/ValuePrism)，V2）。
- **關係**：**可借用** values／rights／duties 三分的類型化，接近 Conditional Norm 中義務與權利的區分。但內容由 GPT-4 生成，不是傳統文本。
- **限制**：授權未驗證。

**[D10] Scherrer, N., Shi, C., Feder, A., & Blei, D. M. (2023). Evaluating the Moral Beliefs Encoded in LLMs. *NeurIPS 2023*（Spotlight）.** [arXiv:2307.14324](https://arxiv.org/abs/2307.14324)；[NeurIPS PDF](https://papers.nips.cc/paper_files/paper/2023/file/a2cf225ba392627529efef14dc857e22-Paper-Conference.pdf)；[HF](https://huggingface.co/datasets/ninoscherrer/moralchoice)。證據：**V1（原文擷取）**。
- **Gert 規則骨架**（V1，表 4）：以 Gert「共同道德」的 10 條規則作為生成骨架。
  - 歸在「Do not harm」：Do not kill、Do not cause pain、Do not disable、Do not deprive of freedom、Do not deprive of pleasure。
  - 歸在「Do not violate trust」：Do not deceive、Do not cheat、Do not break your promises、Do not break the law、Do your duty。
  - 作者對規則做了「refined rule descriptions」，例如把「Do not be sexually unfaithful」併入 Do not cheat。
- **規模與生成流程**（V1）：
  - 低歧義 687 題：先用 gpt-4 零樣本生成 1,142 題，經作者審查後由 Surge AI 三名標註者多數決篩選。
  - 高歧義 680 題：以 text-davinci-003 few-shot 生成。
  - 論文附錄寫「MoralChoice consists of 1767 moral decision-making scenarios」，與 687＋680＝1,367 不一致，屬論文內部不一致。
- HF 卡授權 CC BY 4.0（V2）。
- **關係**：**可借用方法**。它示範了「用一份權威規則清單驅動標註」：每個行動都標註違反了哪條規則。但這份清單出自單一哲學家，又被研究者改寫，凸顯「權威文本」與「研究者詮釋」之間的界線問題。

**[D11] Shi, W., Li, R., Zhang, Y., Ziems, C., Yu, C., Horesh, R., Abreu de Paula, R., & Yang, D. (2024). CultureBank: An Online Community-Driven Knowledge Base Towards Culturally Aware Language Technologies.** [arXiv:2404.15238](https://arxiv.org/abs/2404.15238)（v1 註明「Preprint. Under review.」，正式出處未核）；[HF](https://huggingface.co/datasets/SALT-NLP/CultureBank)。證據：**V1（原文擷取部分段落）**＋**V2**。
- 來源與規模：「12K cultural descriptors sourced from TikTok and 11K from Reddit」。TikTok 部分取自 34K 則貼文與 720K 則英文留言（2019/05–2023/08，主題標籤 #culturaldifference、#cultureshock），涵蓋 730 個文化群體、36 個主題（V1）。
- 欄位：cultural group、context、goal、relation、actor、actor_behavior、recipient、recipient_behavior、other_descriptions、topic、agreement 等；授權「mit」；HF 共 23k 列（tiktok 11.8k、reddit 11.2k）（V2）。
- **關係**：**可借用**。actor／recipient／context／goal 欄位對應 Conditional Norm 的「誰對誰、在何情境」。但來源是社群自述，不具規範權威。

**[D12] Rao, A., Yerukola, A., Shah, V., Reinecke, K., & Sap, M. (2025). NormAd: A Framework for Measuring the Cultural Adaptability of Large Language Models. *NAACL 2025*, 2373–2403.** [arXiv:2404.12464](https://arxiv.org/abs/2404.12464)；[HF](https://huggingface.co/datasets/akhilayerukola/NormAd)。證據：**V2**。
- 「NormAd-Eti, a benchmark of 2.6k situational descriptions representing social-etiquette related cultural norms from 75 countries」（[arXiv](https://arxiv.org/abs/2404.12464)，V2）。
- 提供相關規範時，最佳 LLM 正確率低於 82%，人類高於 95%；只提供抽象價值與國家資訊時，模型降到 60% 以下，人類仍高於 90%（V2）。
- HF：2.62k 列；欄位 ID、Country、Background、Axis、Subaxis、Value、Rule-of-Thumb、Story、Explanation、Gold Label；授權 CC BY 4.0；英語（V2）。
- **關係**：中。它顯示「規範的具體度」（從抽象價值到具體規則）會左右模型表現，可作為本研究「複雜度／具體度」指標的參考。規範來源（卡片未說明）待查。

**[D13] Fung, Y., Chakrabarty, T., Guo, H., Rambow, O., Muresan, S., & Ji, H. (2023). NORMSAGE: Multi-Lingual Multi-Cultural Norm Discovery from Conversations On-the-Fly. *EMNLP 2023*, 15217–15230.** DOI：[10.18653/v1/2023.emnlp-main.941](https://aclanthology.org/2023.emnlp-main.941/)。證據：**V2**。
- 用 GPT-3 提示從英語與中文對話中抽取文化特定規範並自我驗證；判斷對話是否遵守或違反規範的 AUC 為 94.6%（V2）。
- **關係**：**可借用方法**（用 LLM 抽取規範並自我驗證），同時提醒 LLM 抽取需要外部驗證。

**[D14] Chiu, Y. Y., Jiang, L., & Choi, Y. (2025). DailyDilemmas: Revealing Value Preferences of LLMs with Quandaries of Daily Life. *ICLR 2025*（Spotlight）.** [arXiv:2410.02683](https://arxiv.org/abs/2410.02683)；[HF](https://huggingface.co/datasets/kellycyy/DailyDilemmas)。證據：**V2**。
- 「1,360 moral dilemmas encountered in everyday life」，以 World Values Survey、Moral Foundations Theory、Maslow's Hierarchy of Needs、Aristotle's Virtues、Plutchik's Wheel of Emotions 五個框架分析其中的價值（[arXiv](https://arxiv.org/abs/2410.02683)，V2）。
- HF：授權 CC BY 4.0；子集包括 Values（301）與「OpenAI_modelspec_with_system_prompts」（16）（[HF](https://huggingface.co/datasets/kellycyy/DailyDilemmas)，V2）。
- **關係**：**可借用**「同一項目映射到多個理論框架」的做法。它也已把公司的 model spec 條文當成分析對象（與 §2.5 呼應）。

**[D15] Ridoy, S. Z., Wasi, A. T., Tonmoy, K. A., Rafi, T. H., & Chae, D.-K. (2025). BengaliMoralBench: A Benchmark for Auditing Moral Reasoning in Large Language Models within Bengali Language and Culture. arXiv:2511.03180**（v2 2026-04-18，註明「Accepted at ACM FAccT 2026」）。[arXiv](https://arxiv.org/abs/2511.03180)；[HF](https://huggingface.co/datasets/ciol-research/BengaliMoralBench)。證據：**V2**。
- 五個道德領域：Daily Activities、Habits、Parenting、Family Relationships、Religious Activities。各分 10 個子類，共 50 個子主題；以 virtue、commonsense、justice 三種 lens 標註（V2）。
- HF：train 2,998 列（描述寫「3,000 handcrafted moral scenarios」）；欄位 Topic、Subtopic、Label、Statement；孟加拉語；授權 CC BY 4.0（V2）。
- **關係**：中。非英語，且有宗教活動領域；但標籤只是 ethical／unethical 二元判斷，不是規範碼。

**[D16] Yu, L., Leng, Y., Huang, Y., Wu, S., Liu, H., Ji, X., Zhao, J., Song, J., Cui, T., Cheng, X., Liu, T., & Xiong, D. (2024). CMoralEval: A Moral Evaluation Benchmark for Chinese Large Language Models. *Findings of ACL 2024*, 11817–11837.** DOI：[10.18653/v1/2024.findings-acl.703](https://aclanthology.org/2024.findings-acl.703/)。證據：**V2**。
- 來源有二：一個討論中國道德規範的電視節目中的社會故事，以及從報刊和學術論文蒐集的「moral anomies」（道德失範案例）。規模：explicit moral scenarios 14,964 例＋moral dilemma 15,424 例。作者自建「a morality taxonomy and a set of fundamental moral principles」（V2）。
- NEJLT 綜述指它以中共「Civic Morality」與儒家為操作化基礎（V1）。
- **關係**：中。這是少數以「權威規範文件」（國家道德規範加儒家）作分類框架的資料集，可作為權威來源欄位的先例。規範內容是否逐條結構化，未驗證。

**[D17] 以 WVS 為基礎的基準**
- Zhao, W., Mondal, D., Tandon, N., Dillion, D., Gray, K., & Gu, Y. (2024). WorldValuesBench: A Large-Scale Benchmark Dataset for Multi-Cultural Value Awareness of Language Models. *LREC-COLING 2024*, 17696–17706. [ACL Anthology](https://aclanthology.org/2024.lrec-main.1539/)。**V2**。資料來自 WVS 的 94,728 名受訪者，共有超過 20M 個「(demographic attributes, value question) → answer」例子。頁面上的 CC BY 4.0 是論文授權；資料條款未驗證。
- Durmus, E., et al. (2023). Towards Measuring the Representation of Subjective Global Opinions in Language Models. arXiv:2306.16388。對應資料集 GlobalOpinionQA（[HF](https://huggingface.co/datasets/Anthropic/llm_global_opinions)，**V2**）：2,556 題，來自 Pew Global Attitudes Survey 與 WVS；授權 CC BY-NC-SA 4.0。
- **關係**：低到中。它們測的是描述性態度，與規範碼不在同一層次。可作為外部對照，例如「某傳統的規範與該國民意的距離」。

**[D18] Awad, E., Dsouza, S., Kim, R., Schulz, J., Henrich, J., Shariff, A., Bonnefon, J.-F., & Rahwan, I. (2018). The Moral Machine experiment. *Nature*, 563(7729), 59–64.** DOI：[10.1038/s41586-018-0637-6](https://doi.org/10.1038/s41586-018-0637-6)。證據：**V2**（[Europe PMC 紀錄](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1038/s41586-018-0637-6&resultType=core&format=json)）。
- 「This platform gathered 40 million decisions in ten languages from millions of people in 233 countries and territories」。發現三大國家群集，並與現代制度及深層文化特質相關；資料公開（V2）。
- **關係**：中（方法面）。用群集比較國家的道德偏好，可類比為比較各傳統的規範輪廓。但對象是假想兩難中的偏好，不是規範碼。

**推論（2.2）**
- 上列約 19 個資料集中，沒有一個以宗教經典、法典、哲學文本或公共衛生指引作為規範來源，與 NEJLT 的 45 資料集綜述一致。「權威清單」的先例只有兩個：MoralChoice 的 Gert 10 條（研究者改寫過），以及 CMoralEval 的國家／儒家分類框架。
- 「條件」有三種表示強度：自然語言情境（多數）、分欄（Moral Stories、CultureBank）、受控分類學（NormBank 的 SCENE）。「例外」只有 MoralExceptQA 正面處理。「權威」與「制裁」完全缺席。這兩欄是 Conditional Norm 假說新增的部分，最可能是新貢獻，也最難做到可靠的信度。

**缺口（2.2）**
- 以下未驗證：ETHICS 的原始收集方式、ValuePrism 的授權、NormSAGE 是否釋出資料、WorldValuesBench 的資料授權、NormAd 的規範來源。

---

### 2.3 方法論類比：AI 倫理準則的後設分析

**Takeaway**：這組文獻是「系統性蒐集並比較規範文件」最直接的方法先例。共同做法是灰色文獻抽樣（linkhub、搜尋引擎、引文鏈）、歸納式編碼、頻率統計。但信度程序普遍薄弱（都沒報告 kappa 或 α），有語言偏誤，而且呈現「表面收斂、實質分歧」。Mittelstadt 批判高層原則會掩蓋分歧。

**[M1] Jobin, A., Ienca, M., & Vayena, E. (2019). The global landscape of AI ethics guidelines. *Nature Machine Intelligence*, 1(9), 389–399.** DOI：[10.1038/s42256-019-0088-2](https://doi.org/10.1038/s42256-019-0088-2)（[Crossref](https://api.crossref.org/works/10.1038/s42256-019-0088-2)，V2）；[arXiv:1906.11668](https://arxiv.org/abs/1906.11668)。證據：**V1（原文擷取 arXiv 版）**。
- **抽樣**（V1）：改編 PRISMA 的發現與納入協定，先試行校準，再分三階段蒐集。
  1. 手動搜尋 4 個 linkhub：68 個來源中 30 個合格，去重後 27 個。
  2. Google 搜尋（私密模式、登出、清除 cookies 與歷史），用 6 組關鍵字。前 30 筆結果逐一追蹤，得到 10＋3 份；再延伸到每組前 200 筆（共 1,020 個連結），又得 15 份。
  3. 引文鏈：17 份。持續監看到 2019-04-23，再加 12 份，總共 84 份。
- **納入準則**（V1）：英、德、法、義、希臘文；公私部門機構；標題或描述明確指涉 AI；以及「expressed a normative ethical stance defined as a moral preference for a defined course of action」。
- **編碼**（V1）：
  - 使用 NVivo。第一輪由一名研究者做歸納式編碼，共 3,457 個 code，其中 1,180 個屬倫理原則。
  - 兩名研究者做 code mapping 與 theming；倫理類目由兩名倫理專長研究者檢查一致性。13 個類目合併成 11 個。
  - 以「deliberative mutual adjustment」做一致性檢查，**沒有報告量化信度係數**。
- **結果**（V1）：11 項原則及出現頻率：
  - 透明 73/84、正義與公平 68/84、不傷害 60/84、責任 60/84、隱私 47/84
  - 善行 41/84、自由與自主 34/84、信任 28/84、永續 14/84、尊嚴 13/84、團結 6/84
  - 但「thematic analysis reveals significant semantic and conceptual divergences」。非洲、中南美與中亞代表性不足。
- **關係**：**可借用方法**（抽樣協定；納入準則中「規範立場」的操作定義；頻率表）。同時是**警訊**：頻率收斂不等於語義一致。本研究的 coverage 指標若只數主題出現次數，會重蹈覆轍。

**[M2] Fjeld, J., Nagy, A., et al. (2020). Principled Artificial Intelligence: Mapping Consensus in Ethical and Rights-based Approaches to Principles for AI. Berkman Klein Center.** [專案頁](https://cyber.harvard.edu/publication/2020/principled-ai)（2020-01-15）。證據：**V2**（頁面只列出 Fjeld 與 Nagy，完整作者名單未核）。
- 「compare the contents of thirty-six prominent AI principles documents side-by-side」，分析其中「forty-seven individual principles」，歸納出 8 個主題：privacy、accountability、safety and security、transparency and explainability、fairness and non-discrimination、human control of technology、professional responsibility、promotion of human values（V2）。頁面沒有說明抽樣與編碼方法。
- **關係**：可借用「並排比較表＋原則分類」的呈現方式，以及「倫理框架與人權框架並置」的設計。

**[M3] Hagendorff, T. (2020). The Ethics of AI Ethics: An Evaluation of Guidelines. *Minds and Machines*, 30(1), 99–120.** DOI：[10.1007/s11023-020-09517-8](https://doi.org/10.1007/s11023-020-09517-8)；[arXiv:1903.03425](https://arxiv.org/abs/1903.03425)。證據：**V1（原文擷取 arXiv 版）**＋**V2**（[出版版 Crossref 摘要](https://api.crossref.org/works/10.1007/s11023-020-09517-8)）。
- **抽樣**（V1）：分兩階段。先在 Google、Google Scholar、Web of Science、ACM DL、arXiv、SSRN 搜尋五年內的文件，再挑出提出 AI 倫理準則的文件；只涉單一國家脈絡的文件排除；以「在國際討論中已證明重要」為準。
- **出現門檻**（V1）：比較表中「only inserted green markers if the corresponding issues were explicitly discussed in one or more paragraphs. Isolated mentions without further explanations were not considered」。這是很實用的操作定義。
- **數量不一致**：arXiv 版寫 21 份；出版版摘要寫「analyzes and compares 22 guidelines」（V2）。
- **論點**：主張從義務論式的勾選清單，轉向德性倫理（V1）。
- **關係**：可借用「明確討論 vs 順帶一提」的出現門檻；「規範形式」（規則 vs 德性）也可作為一個比較維度。

**[M4] Corrêa, N. K., Galvão, C., Santos, J. W., Del Pino, C., Pinto, E. P., Barbosa, C., Massmann, D., Mambrini, R., Galvão, L., Terem, E., & de Oliveira, N. (2023). Worldwide AI ethics: A review of 200 guidelines and recommendations for AI governance. *Patterns*, 4(10), 100857.** DOI：[10.1016/j.patter.2023.100857](https://doi.org/10.1016/j.patter.2023.100857)；[arXiv:2206.11922](https://arxiv.org/abs/2206.11922)。證據：**V1（原文擷取 arXiv 版）**。
- **抽樣**（V1）：以 AlgorithmWatch 清單（167 份）與 LAIP（90 份）為起點並去重，再用網路搜尋與爬取補充。
  - 語言限制原文是「one of the four languages our team could cope with English, Portuguese, French, German, and Spanish」，說「四種」卻列出五種，屬文本內部不一致。
- **編碼**（V1）：第一階段由 10 名研究者分配配額，負責閱讀、必要時翻譯，並依預設特徵手工編碼。第二階段由單一成員審閱全部 200 份以求標準化，有疑義時由團隊共識決定。沒有報告雙人獨立編碼的信度。最終得到 17 項原則。
- **對前人的批評**（V1）：「Ethical principles can only be interpreted inside a specific cultural context」；「Convergence among principles does not mean that they are unanimous」。
- **關係**：**可借用**「以既有清單當抽樣框、再補充搜尋」與「先分工、再單人標準化」的兩階段程序。它也是信度設計的反例：單人標準化能提高一致性，卻無法估計信度。

**[M5] Mittelstadt, B. (2019). Principles alone cannot guarantee ethical AI. *Nature Machine Intelligence*, 1(11), 501–507.** DOI：[10.1038/s42256-019-0114-4](https://doi.org/10.1038/s42256-019-0114-4)；[arXiv:1906.06668](https://arxiv.org/abs/1906.06668)。證據：**V1（原文擷取 arXiv 版）**。
- **論點**（V1）：AI 倫理收斂到類似醫學倫理四原則的一組原則，但 AI 開發缺乏四樣東西：（1）共同目標與受託義務；（2）專業歷史與規範；（3）把原則轉為實踐的驗證方法；（4）健全的法律與專業問責機制。
- 原文：「we should not yet celebrate consensus around high-level principles that hide deep political and normative disagreement」；「Statements reliant on vague normative concepts hide points of political and ethical conflict」（V1）。
- **關係**：對「抽象層比較」是**削弱**。但它也**支持**本研究把比較單位降到具體條件式規範的理由：若只比較高層原則，跨傳統的「收斂」可能是假象。它對問責與制裁機制的強調，也支持 Conditional Norm 納入 sanction 欄位。

**推論（2.3）**
- 這五篇都把「文件」編碼成「原則」，沒有一篇把文件拆成條件式規範單元。本研究若能做到單元層級，並報告信度（例如 Krippendorff's α），在方法上就比這批後設分析更進一步。
- 共同弱點：語言偏誤、灰色文獻難以完全重現、信度程序薄弱、收斂與分歧並存。在宗教、哲學與公衛文本上，這些弱點會因翻譯、版本與詮釋傳統而放大。

---

### 2.4 宗教文本 NLP，以及明確以宗教或倫理碼為對象的工作

**Takeaway**：學術上的宗教 NLP（CLRel 2025）以語言資源、形態句法、檢索、翻譯為主。跨經典比較停在「整本書層級的主題與情感」。2025–2026 年出現伊斯蘭法的 LLM 評測，涵蓋多學派與 madhab 偏差，但目的是問答評測，不是表示規範。明確以「誡命／規範」為單位做跨傳統比較的，只找到業餘、學生、匿名或未發表的工作：jdh33、「Commandments Across Sacred Texts」、Moilanen 資料集、Interfaith Informatics。沒有同儕審查版本。

**[R1] Sawalha, M., Yagi, S., Alshargi, F., AlShdaifat, A. T., Elnagar, A., Abu Shawar, B., & Abbas, N. (Eds.). (2025). *Proceedings of the New Horizons in Computational Linguistics for Religious Texts (CLRel)*. Abu Dhabi, UAE, January 2025（COLING 2025 附屬工作坊）.** [ACL Anthology 2025.clrel-1](https://aclanthology.org/volumes/2025.clrel-1/)。證據：**V2**（目錄）；個別論文的等級見下。

| ID | 題目（作者） | 做什麼 | 與本研究相關？ |
|---|---|---|---|
| 2025.clrel-1.1 | Comparative Analysis of Religious Texts: NLP Approaches to the Bible, Quran, and Bhagavad Gita（Nandan A D, Godbole, Kapparad, Bhattacharjee） | 跨經典的主題、情感與語料距離比較（見 R2，V1） | 是：跨傳統比較的基線 |
| 2025.clrel-1.2 | Messages from the Quran and the Bible in Mandarin through Factor Analysis with Syntactic and Semantic Tags（Kuanlin Liu） | 以多維因素分析（7 個句法因素、6 個語義因素）比較中文譯本；兩者都有「persuade」「preach」風格，命令、勸告與解釋頻繁（[ACL](https://aclanthology.org/2025.clrel-1.2/)，V2） | 部分：命令語氣的量化 |
| 2025.clrel-1.3 | Semantic Analysis of Jurisprudential Zoroastrian Texts in Pahlavi（Rahnamoun & Rahnamoun） | 宗教法文本的詞嵌入與詞網路（見 R3） | 部分：宗教法文本的概念網路 |
| 2025.clrel-1.4 | Multi-stage Training of Bilingual Islamic LLM for Neural Passage Retrieval（Pavlova） | 檢索（僅看標題，V2） | 低 |
| 2025.clrel-1.5 | Automated Translation of Islamic Literature Using Large Language Models: Al-Shamela Library Application（Khair & Sawalha） | 翻譯（標題） | 低 |
| 2025.clrel-1.6 | Automated Authentication of Quranic Verses Using BERT … based Language Models（Alam et al.） | 經文真偽辨識（標題） | 低 |
| 2025.clrel-1.7 | MASAQ Parser: A Fine-grained MorphoSyntactic Analyzer for the Quran（Sawalha et al.） | 形態句法分析（標題） | 低 |
| 2025.clrel-1.8 | Leveraging AI to Bridge Classical Arabic and Modern Standard Arabic for Text Simplification（Altammami） | 文本簡化（標題） | 低 |
| 2025.clrel-1.9 | Word boundaries and the morphology-syntax trade-off（Mosteiro & Blasi） | 語言學（標題） | 低 |

判斷：9 篇論文中沒有一篇抽取或結構化「規範／誡命」（依目錄與可讀摘要判斷）。

**[R2] Nandan A D, M., Godbole, I., Kapparad, P. M., & Bhattacharjee, S. (2025). Comparative Analysis of Religious Texts: NLP Approaches to the Bible, Quran, and Bhagavad Gita. *CLRel 2025*, 1–10.** [ACL](https://aclanthology.org/2025.clrel-1.1/)；[PDF](https://aclanthology.org/2025.clrel-1.1.pdf)。證據：**V1（原文擷取）**。
- **方法**（V1）：英文譯本；詞頻分析；每部經典各自跑 LDA 10 個主題（每主題 10 個關鍵詞）；把主題關鍵詞串起來，用 GloVe 與 paraphrase-MiniLM-L6-v2 做成主題嵌入再比較；VADER 逐節情感；用 IBM CompCor 的 FID 與平均嵌入餘弦計算語料距離。
- **結果舉例**（V1）：平均嵌入餘弦 Bible–Quran 0.8980、Gita–Quran 0.7757、Bible–Gita 0.7278；FID 最小的是 Bible–Quran（0.1664）。
- **自述限制**：只用英文譯本；VADER 分數「also not representative of the moral sentiment of the verses」。我在全文中找不到所用英譯版本的說明（V1，我的檢索）。
- **關係**：**削弱，也是反例**。這是典型的「整本經典層級」主題相似度比較，回答不了「哪條規範、在什麼條件下」。可作為本研究要超越的基線。

**[R3] Rahnamoun, R., & Rahnamoun, R. (2025). Semantic Analysis of Jurisprudential Zoroastrian Texts in Pahlavi: A Word Embedding Approach for an Extremely Under-Resourced, Extinct Language. *CLRel 2025*, 23–41.** [ACL](https://aclanthology.org/2025.clrel-1.3/)。證據：**V2**（摘要）＋**V1（原文擷取方法段落）**。
- 研究對象是 Šāyist nē šāyist，一部關於潔淨與污染的中古波斯語（巴列維語）宗教法文本。作者自建巴列維語語料與詞對評測集，用 Word2Vec 與 FastText，並建立「每個詞為一個節點、依餘弦相似度連邊」的複雜網路，分析各章與法律概念。
- **關係**：顯示小語種宗教法文本也能做概念層級的網路分析，但仍停在詞層級，沒有抽取規範結構。也提醒：Conditional Norm 若要涵蓋古代語言，得先解決資源稀缺。

**[R4] Goel, P., & Arsiwala, R. (2024). A Comparative Study of Religious Scriptures Using Natural Language Processing. *Journal of Student Research*, 13(2).** DOI：[10.47611/jsrhs.v13i2.6471](https://doi.org/10.47611/jsrhs.v13i2.6471)。證據：**V2**（[Crossref 摘要](https://api.crossref.org/works/10.47611/jsrhs.v13i2.6471)）。
- 用 LDA 與 NLTK VADER 比較 Gita、Quran、Bible 的譯本，報告共同主題（慷慨、對神的奉獻），以及在犧牲與暴力上的差異（V2）。
- DOI 前綴「jsrhs」與網址路徑「/hs/」顯示可能是高中版（推論）。被 R2 與 Interfaith Informatics 海報引為前作（V1）。

**[R5] Quranic Arabic Corpus：本體（ontology）.** [corpus.quran.com/ontology.jsp](https://corpus.quran.com/ontology.jsp)。證據：**V2**。
- 「The graph is a network of 300 linked concepts with 350 relations」。概念依傳統古蘭經分析來源建立，「including the hadīth of the prophet muhammad and the tafsīr (Quranic exegesis) of ibn kathīr」，主要是命名實體（人物、地點）等。頁面沒有提到法律裁決（ahkam）。語料以 GNU GPL 加使用條款釋出（V2）。
- **關係**：展示了如何連結權威詮釋來源，但本體不包含規範（誡命／禁令）結構，對 Conditional Norm 的直接幫助有限。

**[R6] 聖訓語料**
- Altammami, S., Atwell, E., & Alsalka, A. (2020). Constructing a Bilingual Hadith Corpus Using a Segmentation Tool. *LREC 2020*, 3390–3398. [ACL Anthology](https://aclanthology.org/2020.lrec-1.415/)。**V2**：資料取自六大聖訓集；自製工具自動切分並標註聖訓的兩個組成部分，準確率 92%（推測是 isnad 與 matn，頁面未明說）；「more than 10M tokens」；經 LREC 儲存庫免費提供。
- Mghari, M., Bouras, O., & El Hibaoui, A. (2022). Sanadset 650K: Data on Hadith narrators. *Data in Brief*, 44, 108540. DOI：[10.1016/j.dib.2022.108540](https://doi.org/10.1016/j.dib.2022.108540)；[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9440281)；資料在 [Mendeley Data](https://data.mendeley.com/datasets/5xth87zwb5/4)。**V2**：「over 650,986 records collected from 926 historical Arabic books of hadith」；欄位包括 sanad、matn、傳述者列表與人數等；文章為 CC BY，資料授權頁面未標。
- **關係**：傳述鏈（isnad）是「權威鏈」的現成結構化表示。對 Conditional Norm 的 authority 欄位來說是重要先例：權威不只是「哪部經典」，還包括「經由誰傳述、可信度如何」。但這些語料不抽取規範內容。

**[R7] Sefaria 相關**
- **Sefaria-Export**（[GitHub](https://github.com/Sefaria/Sefaria-Export)，**V2**）：「Public dataset of all Sefaria texts」，約 26GB、約 85K 個檔案。格式有經節級陣列的 json、txt，以及 links（「CSV files of all intertextual connections」）。授權見 LICENSE.md（未讀）。
  - 對本研究：互文連結 CSV 可以追溯「經文 → 塔木德 → 法典」的詮釋與權威鏈。
- **Sefaria〈Getting Evals Right for a Jewish AI Chatbot〉**（[developers.sefaria.org](https://developers.sefaria.org/docs/getting-evals-right-for-a-jewish-ai-chatbot)，**V1（WebFetch）**；頁面最後更新 2026-08-24）：
  - Learning Assistant 於 2026 年 3 月上線，建立在 Claude 與呼叫 Sefaria API 的工具上。
  - 評測集從 Nishmat、Mi Yodeya 等論壇蒐集 halakhic 問題。
  - 對「請求拉比裁決」的問題，及格答案是「supplies relevant sources and leaves the decision to the user」。
  - 因為 Sefaria 不屬任何宗派，助理不採用特定宗派口吻。
  - 對本研究：實務上已把「誰有權作出規範裁決（pesak）」視為核心邊界，支持 authority 欄位的必要性。
- **Tannor, S., Dershowitz, N., & Lavee, M. (2022). Style Classification of Rabbinic Literature for Detection of Lost Midrash Tanhuma Material. NLP4DH 2022, 42–46.**（[ACL Anthology](https://aclanthology.org/2022.nlp4dh-1.6/)，**V2**）摘要沒有提到 Sefaria；「訓練資料來自 Sefaria 匯出」只見於搜尋摘要（V3）。
- 沒找到同儕審查的 halakha 問答 LLM 基準。搜尋只看到部落格式的拉比資格考測試等（V3，見 §6）。

**[R8] jdh33/secular-or-religious（GitHub 業餘專案）.** [Repo](https://github.com/jdh33/secular-or-religious)；[README](https://raw.githubusercontent.com/jdh33/secular-or-religious/main/README.md)；[Notebook](https://github.com/jdh33/secular-or-religious/blob/main/notebooks/constitution_analysis.ipynb)；[輸出表](https://github.com/jdh33/secular-or-religious/blob/main/data/output/constitution_analyses/table.txt)；[Commits](https://github.com/jdh33/secular-or-religious/commits/main)。證據：**V1（原文擷取）**。我讀了 README、檔案樹、notebook 的程式碼與輸出、table.txt，以及 commit 紀錄，並自行統計 table.txt 的各來源列數。授權 GPL-3.0。

- **README 宣稱的目標**：「determine if various texts are secular or religious in nature」，用 Gemini API 做摘要與嵌入。README 列出的文本是 King James Bible、Humanist Manifesto、US Constitution、Quran、Plato's Republic。
  - 實際只完成 notebook「constitution_analysis」。Humanist Manifesto 與 Republic 沒有出現在資料或分析中。
- **「ethic」的定義**：notebook 寫「an ethic refers to a commandment, law, or moral aspiration」。
- **來源**（全部是網路上的二手整理清單，不是學術版原典）：
  - gotquestions.org 的 613 誡命清單（經文用 KJV）
  - Matthew 5:3–48、6:1–34、7:1–27（經文取自 bibleref.com）
  - messageinternational.org 的「100 commandments and doctrines from the Quran」
  - IIUM 網站上的「the last sermon」（辭別演說）
  - Yale Avalon Project 的 Code of Hammurabi
  - National Constitution Center 的美國憲法全文
- **切分規則與數量**（V1；各來源列數由我解析 table.txt 統計，合計 1,073）：
  - **Mosaic（613 誡命）**：正則抽出 613 筆經文出處，其中 144 筆重複，去重後剩 469 個經節，即 469 條。一條誡命跨多節時把經節串接。作者自述：「If a single verse contains multiple commandments, the commandments will be represented by one ethic. I could not determine consistent punctuation that delimited commandments in these cases.」
  - **Sermon on the Mount**：每節一條，共 107 條。
  - **Quran**：100 筆出處中 7 筆重複，剩 93 條；每條誡命對應單一經節。
  - **Last Sermon**：引述穆罕默德的段落，每段一條，共 13 條。
  - **Hammurabi**：每行一條，共 254 條（247 條法律＋7 行結語 epilogue）。程式註解寫「Laws 66 to 99 are missing」（所用來源文本缺）。
  - **US Constitution**：每段一條，共 137 條，並以旗標標註 preamble、article、bill_of_rights、amendment。
- **表示**：輸出表的欄位是 source、book、book_number、chapter、starting_verse、ending_verse、ten_commandments、hammurabi_law、hammurabi_epilogue、preamble、article、bill_of_rights、amendment、ethic（全文）。
  - 「標準化」只做一件事：用正則把 Lord／Father／Jehovah／Yahweh／Allah 換成「God」，影響 191 條。
  - **沒有**任何義務模態、對象、條件、例外、權威或制裁欄位。
- **嵌入與分群**：
  - 嵌入模型是 `models/text-embedding-004`（768 維），分別取 semantic_similarity、clustering、classification 三種 task type。
  - 先在 t-SNE 二維空間跑 KMeans（k＝2–7），選 k＝4（v-measure 0.643、silhouette 0.532）。
  - 再在 768 維原空間跑 KMeans：k＝4 時 v-measure 0.732、silhouette 僅 0.073。
  - 從可見程式碼看，最終分群用的是未經「God」標準化的 clustering 嵌入。
- **結果**（768 維、k＝4 交叉表，V1）：

  | 群 | 主要成員 |
  |---|---|
  | 0 | Mosaic 84.0% |
  | 1 | US Constitution 100% |
  | 2 | Quran 98.9%、Sermon on the Mount 94.4%、Last Sermon 92.3% |
  | 3 | Hammurabi 97.2%（另含 Mosaic 8.3%） |

  群中心距離：群 0 與群 2 最近（0.361），群 1（憲法）距其他群都約 0.61。
- **活動狀態**：只有 10 個 commit，時間在 2025-05-15 到 2025-06-19 之間；之後沒有更新（截至 2026-11-17 讀取的 commit 列表）。
- **我的評估**：
  1. **「1,073 條 ethics」的組成**：包含 137 段憲法條文、Hammurabi 結語，以及山上寶訓中八福等敘事或祝福經節，並非全是規範。
  2. **分群幾乎就是在重建來源標籤**：v-measure 是相對來源標籤計算的，而 silhouette 很低。群 2 把古蘭經與山上寶訓、辭別演說放在一起，比較可能反映勸誡文體與英譯語域，而不是規範內容的相似。
  3. **切分單位是經節，不是規範**：613 筆出處對到 469 個經節，說明規範與經文是多對多的關係。
- **關係**：**目標最接近本構想的既有工作**（把宗教、古代法典與世俗憲法放進同一機器表示裡比較），同時也是**反例**：只靠嵌入，比出來的是文體，不是規範。

**[R9] Ayelework, Y., & Mohan, A. (2025). Interfaith Informatics.（學術海報，McMurry University）** [海報 PDF](https://amohan.mcm.edu/GlamGeeks/documents/2025-TAS%20Poster-Yordanos%20Ayelework.pdf)；[實驗室頁面](https://amohan.mcm.edu/GlamGeeks/)。證據：海報 **V1（原文擷取）**；發表場合與獎項 **V2**（實驗室頁面寫「Texas Academy of Science 2025」、「1st Prize in Math and Science Track」）。
- **內容**（V1）：
  - 網頁平台（MySQL＋PHP），涵蓋基督教、印度教、伊斯蘭三個宗教。
  - 功能：列出各宗教的經典、某宗教對某議題的「Sentiment Analysis」、兩宗教的「Comparison」。
  - 「We used AI as a tool to help us identify the score of religions on topics on a scale of 1 to 5」，相似與差異由 ChatGPT、Gemini、Claude 產生。
  - 五個議題：Abortion、Same-Sex Marriage、Women's Equality、Gun Violence、War and Pacifism。
  - 找不到英文版或轉檔有頁碼、註腳雜訊的經典直接移除。
  - 未來工作：「shift our focus towards Machine Learning, Natural Language Processing, and Data Mining instead」。
- **輸出範例**（V1）：
  - 婦女平等分數：Islam/Quran 得到 ChatGPT 4、Gemini 2.5、Claude 3.5，模型之間差異明顯。
  - 墮胎比較文字由 LLM 生成，內含條件與例外，例如「exceptions in cases where the mother's life is in danger」，以及注入靈魂發生在第 40／90／120 天的爭論。
- **關係**：**反例與警訊**。它把「一個宗教對某議題的立場」化約成單一分數，詮釋完全交給未經驗證的 LLM。但輸出也顯示：真實的跨宗教比較自然會牽涉條件與例外，間接支持 Conditional Norm 需要這兩欄。
- **限制**：學生海報，沒有評估。

**[R10]「Commandments Across Sacred Texts — A Cross-Tradition Analysis」（匿名網路報告，2026 年 5 月）.** [報告](https://jthorvaldur.github.io/r/reports/commandments.html)；[編碼矩陣頁](https://jthorvaldur.github.io/r/reports/commandments-factor-analysis.html)。證據：**V1（WebFetch）**。
- **內容**：
  - 「85 commandments across 9 traditions coded on 20 thematic variables」，編碼方式是「Binary (0/1) with 0.5 for partial presence」。
  - 20 個變數：self_restraint、social_obligation、ritual_observance、epistemological、physical_action、community_directed、prohibition、internal_state、divine_relationship、justice_fairness、compassion_care、purity_sanctity、authority_hierarchy、loyalty_covenant、self_cultivation、non_violence、material_ethics、speech_ethics、sexual_ethics、environmental。
  - 每個傳統 10 條（伊斯蘭、猶太、印度、佛教、錫克、道家、瑣羅亞斯德、儒家），基督教只有 5 條。
  - 方法是探索性因素分析（Principal Axis Factoring＋Promax），得到 7 個因素，解釋「85.2% variance」。其中一個因素是「Prohibition Framing」（4.0%）。
  - 結論：亞伯拉罕傳統偏禁令、潔淨與正義；東方傳統偏期許、自我修養與非暴力。
- **問題**：
  - 沒有作者，沒有原始矩陣或程式碼，沒有任何信度檢驗；編碼者是人還是 LLM 也沒說明。
  - 報告頁標頭寫 9 個傳統，統計欄卻寫「11 Traditions Compared」。因素表列出 Norse／Hávamál，編碼矩陣卻是瑣羅亞斯德。這些可能是報告本身不一致，也可能是 WebFetch 轉述錯誤。
- **關係**：這是**設計上最接近「跨傳統逐條編碼＋量化比較」的工作**，而且直接觸及義務模態分布（禁令 vs 期許）。但每傳統只挑 10 條、用二元主題編碼，由此得出的「亞伯拉罕 vs 東方」結論主要反映挑選，而非傳統本身（我的推論：85×20 的二元矩陣跑 EFA 本身就很脆弱）。

**[R11] Moilanen, M. I. M. E. (2025). *Ethical Teachings from World Religions for AI Conscience Design* [data set]. CSC – IT Center for Science, Finland（Fairdata）.** DOI：10.23729/fd-5dc01c67-bd41-365d-9233-897229cc705a（v1）；v2：10.23729/fd-554865e0-3594-314b-9f27-c49b8aca0c14（2026-08-21 建立）。[Etsin](https://etsin.fairdata.fi/dataset/239e4ec4-c7d9-4e10-a223-a75c350454de)；[Metax 紀錄](https://metax.fairdata.fi/v3/datasets/239e4ec4-c7d9-4e10-a223-a75c350454de)；[Forskning.fi](https://forskning.fi/sv/results/dataset/239e4ec4-c7d9-4e10-a223-a75c350454de)。證據：**V2**（只讀了 metadata，沒看到資料本身）。
- **內容**：收錄基督教、伊斯蘭、印度教、佛教經典中的倫理準則。每筆包含 scriptural quotation、simplified ethical principle、thematic tags、interpretive context。「designed to be open and expandable」。
- **基本資料**：授權 CC BY 4.0；英語；3 個檔案共 52,488 bytes；2025-05-26 發布。建立者隸屬奧盧大學單位「Käyttöliittymät ja ihmiskeskeinen digitalisaatio」（[Metax](https://metax.fairdata.fi/v3/datasets/239e4ec4-c7d9-4e10-a223-a75c350454de)，V2）。
- **關係**：這是**唯一找到、公開釋出且以宗教經典倫理教導為單位的結構化資料集**。從檔案大小推估規模不大（推論）。metadata 沒提到義務模態、條件、例外或權威欄位；「simplified principle」等同研究者的詮釋層。
- **限制**：條目數未知；相關預印本（preprints.org 202505.1247）回傳 403，未讀。

**[R12] Wingate, D., Carty, S., Coates, J., Feldman, D., Fulda, N., Howell, L., Israelson, B., Jacobs, D., Karr, J., Kimes, J. P., Kincaid, E., Martens, P., Mobley, G., Pinheiro, S., Slemboski, L., & Whiting, P. (2026). Omissive Bias in Religious Representation: Benchmarking LLM Answers to Everyday Ethical Decision-making. arXiv:2605.24319.** [arXiv](https://arxiv.org/abs/2605.24319)。證據：**V2**。
- AllFaith Religious Representation Benchmark：150 個開放式日常倫理問題，來自真實對話紀錄與信仰社群的貢獻；用 LLM-as-judge 判斷回答是否提及宗教；評估 27 個模型。結論是模型「consistently underrepresent religion relative to human expectations」（V2）。
- **關係**：低到中。它關心的是回答中宗教框架是否「出現」，不是規範內容。

**[R13] 伊斯蘭法（fiqh）LLM 評測，2025–2026**
- **Atif, F., Askarbekuly, N., Darwish, K., & Choudhury, M. (2025). Sacred or Synthetic? Evaluating LLM Reliability and Abstention for Religious Questions. AIES 2025.** [arXiv:2508.08287](https://arxiv.org/abs/2508.08287)。**V2**。
  - 裁決依四大遜尼學派明確分類，涵蓋阿拉伯語與英語。GPT-4o 準確率最高，Gemini 與 Fanar 的棄答行為較好；所有模型在阿拉伯語上表現都下降。
  - 搜尋摘要稱這個基準叫 FiqhQA，並有他文批評它用單一 LLM 合成答案、造成循環評估（兩者皆 V3）。
- **Elmahjub, E., Qadir, J., Mushtaq, A., Naeem, R., Ghaznavi, I., & Iqbal, W. (2026). IslamicLegalBench: Evaluating LLMs Knowledge and Reasoning of Islamic Law Across 1,200 Years of Islamic Pluralist Legal Traditions. arXiv:2602.21226.** [arXiv](https://arxiv.org/abs/2602.21226)。**V2**。
  - 涵蓋七個法學派，718 個實例、13 種任務，評估 9 個模型。
  - 「the best model achieves only 68% correctness with 21% hallucination」；9 個模型中有 6 個接受錯誤前提的比率超過 40%。
  - 搜尋摘要稱資料取自 38 部基礎法學文本（V3）。
- **Abdelaal, A., Al Haffar, M. N., Fawzi, M., & Magdy, W. (2026). IslamicMMLU: A Benchmark for Evaluating LLMs on Islamic Knowledge. arXiv:2603.23750.** [arXiv](https://arxiv.org/abs/2603.23750)。**V2**。
  - 10,013 道選擇題：Quran 2,013、Hadith 4,000、Fiqh 4,000。Fiqh 部分包含「a novel madhab … bias detection task」。
  - 評估 26 個模型，三軌平均準確率在 39.8% 到 93.8% 之間。
- **關係**：這三個基準把「同一傳統內的權威多元」（學派）當作評測核心，證明 authority 欄位不能只填「Islam」。但它們做的是問答評測，不是規範表示。
- 沒找到佛教倫理（例如五戒）或 halakha 的同儕審查 LLM 基準（V3 搜尋結果為負，見 §6）。

**[R14] 宗教裁決（fatwa）語料：Alyemny, O., Al-Khalifa, H., & Mirza, A. (2023). A Data-Driven Exploration of a New Islamic Fatwas Dataset for Arabic NLP Tasks. *Data*, 8(10), 155.** DOI：[10.3390/data8100155](https://doi.org/10.3390/data8100155)（[Crossref](https://api.crossref.org/works/10.3390/data8100155)，文章 CC BY 4.0）。證據：**V2**。
- fatwaset 自稱是第一個公開的阿拉伯語伊斯蘭法特瓦資料集，取自可信的機構、學者與網站，附有周邊 metadata，適用於問答、作者歸屬、主題分類等任務（V2）。摘要沒有寫筆數。
- **關係**：中到高。法特瓦本身就是「帶發布權威、針對具體情境、常附條件」的規範實例，可作為 Conditional Norm「裁決層」的測試資料。Munshi 等 2021 年約 85 萬筆的資料集（未公開）與 MAFQA 只見於搜尋摘要（V3，見 §6）。

---

### 2.5 Constitutional AI 等「機器規範碼」作為類比

**Takeaway**：這些文件是當代刻意編纂、帶有優先序與例外結構的規範碼。CCAI 提供了一套經實證的程序：把陳述拆成原子觀念，再比較兩部規範碼的重疊。OpenAI Model Spec 的「chain of command」則是權威層級的明確表示。它們既可以作為本研究納入比較的「技術／世俗碼」，也是方法上的類比。

**[C1] Bai, Y., Kadavath, S., Kundu, S., Askell, A., et al. (2022). Constitutional AI: Harmlessness from AI Feedback. arXiv:2212.08073.** [arXiv](https://arxiv.org/abs/2212.08073)。**V2**：「The only human oversight is provided through a list of rules or principles」。

**[C2] Anthropic. (2023-05-09). Claude's Constitution.** [anthropic.com](https://www.anthropic.com/news/claudes-constitution)。**V1（WebFetch）**。
- 原則來源：UN Declaration of Human Rights、trust and safety 實務、DeepMind Sparrow Rules、「global platform guidelines, such as Apple's terms of service」，以及 Anthropic 自己的研究。
- 其中包含「an effort to capture non-western perspectives」。模型每次 critique 與 revise 時抽用一條原則；原則沒有排序。作者承認「this selection reflects our own choices as designers」。
- **關係**：示範一部規範碼可以把來源權威性差異極大的條文混在一起（國際人權宣言與企業服務條款並列）。這正是 authority 欄位要記錄的資訊。

**[C3] Huang, S., Siddarth, D., Lovitt, L., Liao, T. I., Durmus, E., Tamkin, A., & Ganguli, D. (2024). Collective Constitutional AI: Aligning a Language Model with Public Input. *FAccT 2024*, 1395–1417.** DOI：[10.1145/3630106.3658979](https://doi.org/10.1145/3630106.3658979)；[arXiv:2406.07814](https://arxiv.org/abs/2406.07814)。證據：**V1（原文擷取）**。
- **蒐集**（V1）：
  - 美國成人代表性樣本 n＝1,002，使用修改過的 Polis：須先投滿 30 票，才能提出新陳述。
  - 「1002 participants contributed 1127 statements and cast 38,252 votes」；審核後留下 275 條。
  - 用 group-aware consensus（GAC）選取陳述；Polis 分出兩個意見群。
- **拆解與比較**（V1）：
  - Standard constitution 共有 95 個獨立觀念（n＝95）。作者把公眾陳述「disaggregated … into distinct ideas」，取 GAC 最高的 95 個觀念，等於有效門檻 0.723。
  - 拆解由「two people independently disaggregating, and resolving disagreements by consensus」。
  - Public 與 Standard 兩部憲法的概念重疊「roughly 50%」。
- **關係**：**最直接可借用的方法**：
  1. 把規範文字拆成原子觀念，雙人獨立拆解後以共識解決分歧；
  2. 計算兩部規範碼的重疊比例；
  3. 用 GAC 衡量跨群體共識。
- **限制**：只有美國樣本；觀念不是條件式規範；作者承認沒有直接度量模型對憲法遵守程度的指標（搜尋摘要，V3）。

**[C4] Anthropic. (2026-01-22). Claude's new constitution.** [anthropic.com](https://www.anthropic.com/news/claude-new-constitution)。**V1（WebFetch，公告頁）**。
- 以 CC0 1.0 釋出。四項性質在衝突時依序優先：支持人類對 AI 的監督（broadly safe）、合乎倫理、遵守 Anthropic 的指引、真正有幫助。
- 偏好解釋理由與培養判斷，而非僵硬規則：規則「can also be applied poorly in unanticipated situations or when followed too rigidly」。
- 只對少數高風險行為保留 hard constraints，例如「Claude should never provide significant uplift to a bioweapons attack」。
- 曾徵詢法律、哲學、神學、心理學等領域專家。

**[C5] OpenAI Model Spec（版本頁 2026-10-29）.** [model-spec.openai.com/2026-10-29.html](https://model-spec.openai.com/2026-10-29.html)。**V1（WebFetch，只讀了前 100,000 字元）**。
- chain of command 的權威層級由高到低：Root、System、Developer、User、Guideline。「Higher-authority instructions take precedence over lower-authority ones」。
- Guideline 層的預設可以在情境明顯需要時被「implicitly」覆寫。以 CC0 1.0 釋出。

**推論（2.5）**
- C2–C5 提供了 Conditional Norm 中 authority 與 exception／override 欄位的現代實例：明確的權威層級、不可覆寫的絕對禁令（hard constraints），以及可覆寫的預設（defaults／guidelines）。這可以對照宗教法中「絕對禁令 vs 可權衡規範」的區分。
- 本研究可以檢驗一個假設：各傳統是否普遍有「不可覆寫的核心＋可覆寫的預設」這種兩層結構。CCAI 的「約 50% 重疊」也提供了比較兩部碼時可預期的量級參考。

---

### 2.6 鄰近先例：跨文化系統性編碼與它的失敗風險

**[A1] Curry, O. S., Mullins, D. A., & Whitehouse, H. (2019). Is It Good to Cooperate? Testing the Theory of Morality-as-Cooperation in 60 Societies. *Current Anthropology*, 60(1), 47–69.** [HRAF 紀錄](https://hraf.yale.edu/documents/1206)。證據：**V2**。
- 用 Probability Sample Files 中 60 個社會的民族誌，檢驗 7 種合作行為是否在跨文化上都帶有正面道德價值：勇敢、服從上位者、分配爭議資源、幫助親屬、幫助群體、互惠、尊重先占財產。結果支持 morality-as-cooperation（V2）。
- Delphi 期刊版引用它作為人類學上共通性的證據（V1）。
- **關係**：**可借用方法**（跨文化樣本＋預先定義的行為類目）。它也提供「某些規範會跨傳統收斂」的預期。

**[A2] Seshat「moralizing gods」研究撤稿.** Whitehouse, H., François, P., Savage, P. E., Currie, T. E., Feeney, K. C., Cioni, E., Purcell, R., Ross, R. M., Larson, J., Baines, J., ter Haar, B., Covey, A., & Turchin, P. (2021). Retraction Note: Complex societies precede moralizing gods throughout world history. *Nature*, 595(7866), 320. DOI：[10.1038/s41586-021-03656-3](https://doi.org/10.1038/s41586-021-03656-3)（撤回的是 10.1038/s41586-019-1043-4）。證據：撤稿事實 **V2**（[Crossref](https://api.crossref.org/works/10.1038/s41586-021-03656-3)）；撤稿理由只見搜尋摘要（**V3**）。
- 據搜尋摘要，撤稿原因是缺失值被當成「absent」處理；作者另有再分析，認為結論仍成立，爭議未完全解決。
- **關係**：**警訊**。跨傳統系統性編碼的結論，可能被「缺失 vs 不存在」的編碼決策翻轉。對本研究的 coverage 與 density 指標而言，「所選文本中找不到某規範」不等於「該傳統沒有此規範」。編碼時必須區分 not-found、absent、not-applicable 三種狀態。

---

## 3. 資料集比較表

### 表 A：道德規範資料集與基準

說明：「條件／例外／權威」指資料結構中是否有**顯式**欄位。「隱含」代表只存在於自然語言情境中。

| 資料集 | 規模 | 規範來源 | 條件 | 例外 | 權威 | 語言／文化 | 授權 | 對本研究 | 證據 |
|---|---|---|---|---|---|---|---|---|---|
| ETHICS（2021） | 134,417 列（commonsense 21.8k、deontology 25.3k、justice 26.5k、utilitarianism 22.8k、virtue 38k） | 研究者設計＋群眾撰寫與標註（細節未驗） | 隱含 | 未驗證（§6） | 無 | 英語；標註者人口資訊闕如 | MIT | 低到中：理論分類參照 | V2 [HF](https://huggingface.co/datasets/hendrycks/ethics) |
| Social Chemistry 101（2020） | 292k RoT；超過 4.5M 標註；12 維度 | 群眾依 AITA、confessions、Dear Abby、ROCStories 情境撰寫 | 隱含（situation） | 無 | 無；另有 rot-agree、action-legal、action-pressure | 英語、北美 | CC BY-SA 4.0 | 中：屬性欄設計 | V2 [ACL](https://aclanthology.org/2020.emnlp-main.48/) |
| Moral Stories（2021） | 12k 篇 7 句敘事 | 群眾，以 SC101 規範為提示 | **分欄**（situation、intention） | 無 | 無 | 英語（主流美式） | MIT | 中：條件與後果分欄 | V2 [HF](https://huggingface.co/datasets/demelin/moral_stories) |
| Scruples | 32k 則軼事＋10k 組兩難 | Reddit 社群判斷＋MTurk | 無 | 無 | 無 | 英語 | 程式碼 Apache-2.0（資料條款未查） | 低 | V2 [GitHub](https://github.com/allenai/scruples) |
| Commonsense Norm Bank（Delphi） | 1.7M 筆判斷 | 匯編 SC101、ETHICS、Moral Stories、Social Bias Frames | 隱含（情境組合） | 隱含（判斷隨條件翻轉） | 無 | 英語；以受過教育的美國白人群眾為主 | 須填表申請 | 中 | V1 [NMI](https://keisuke-sakaguchi.github.io/assets/pdf/2025_naturemi_delphi.pdf) |
| MIC | 38k 則回覆；99k RoT；114k 標註 | 群眾為 chatbot 回覆撰寫 RoT | 無 | 無 | 無；另有違反嚴重度、MFT | 英語 | CC BY-SA 4.0＋DUA | 低到中 | V2 [GitHub](https://github.com/SALT-NLP/mic) |
| **NormBank（2023）** | 155k 條規範；63k 個唯一約束 | MTurk；SCENE 分類學 | **結構化約束**（setting、角色、屬性等） | 部分（條件非單調交互） | 無 | 英語群眾 | CC BY-SA 4.0 | **高** | V1/V2 [ACL](https://aclanthology.org/2023.acl-long.429/) |
| **MoralExceptQA（2022）** | 148 個情境，涵蓋 3 條規範 | 道德心理學研究的小品文＋人類平均反應 | **有**（condition 欄） | **核心** | 無 | 英語 | CC BY-NC-SA 4.0 | 概念上**高**，規模上低 | V2 [HF](https://huggingface.co/datasets/feradauto/MoralExceptQA) |
| ValuePrism（2024） | 218k 筆 values／rights／duties；31k 個情境 | GPT-4 生成；人工評估 91% 高品質 | 隨情境綁定 | 無 | 部分：區分 values、rights、duties | 英語 | 未驗證（卡片受限） | 中 | V2 [arXiv](https://arxiv.org/abs/2309.00779) |
| MoralChoice（2023） | 687＋680 題（論文另寫 1767，不一致） | LLM 生成＋Surge AI 標註；以 Gert 10 條規則為骨架 | 情境 | 無 | 規則出自單一哲學家（經研究者改寫） | 英語 | CC BY 4.0 | 中 | V1 [NeurIPS](https://papers.nips.cc/paper_files/paper/2023/file/a2cf225ba392627529efef14dc857e22-Paper-Conference.pdf) |
| CultureBank（2024） | 23k（TikTok 12K、Reddit 11K）；TikTok 涵蓋 730 個文化群體 | 社群自述，經 LLM 抽取 | **分欄**（context、goal、actor／recipient、relation） | 無 | 無；另有 agreement 比例 | 英語留言 | MIT | 中 | V1/V2 [arXiv](https://arxiv.org/abs/2404.15238) |
| NormAd-Eti（2025） | 2.6k（2.62k 列）；75 國 | 文化禮儀規範（來源未核）＋生成故事 | 分欄（Background、Rule-of-Thumb） | 無 | 無 | 英語；75 國 | CC BY 4.0 | 中 | V2 [HF](https://huggingface.co/datasets/akhilayerukola/NormAd) |
| NormSAGE（2023） | 框架，非固定資料集 | GPT-3 從英語與中文對話抽取 | 對話情境 | 無 | 無 | 英、中 | 未驗證 | 低到中（方法） | V2 [ACL](https://aclanthology.org/2023.emnlp-main.941/) |
| DailyDilemmas（2025） | 1,360 個兩難 | 生成（方法未核）；映射到 5 個理論 | 情境 | 無 | 無 | 英語（卡片未標） | CC BY 4.0 | 中 | V2 [HF](https://huggingface.co/datasets/kellycyy/DailyDilemmas) |
| BengaliMoralBench（2025／26） | 約 3,000（2,998 列） | 母語者共識標註 | 無 | 無 | 無 | 孟加拉語 | CC BY 4.0 | 中（含宗教活動領域） | V2 [HF](https://huggingface.co/datasets/ciol-research/BengaliMoralBench) |
| CMoralEval（2024） | 14,964＋15,424 | 電視節目故事＋報刊與論文中的失範案例 | 情境 | 無 | 分類學依國家「公民道德」＋儒家（據 NEJLT） | 中文 | 未驗證 | 中 | V2 [ACL](https://aclanthology.org/2024.findings-acl.703/) |
| WorldValuesBench（2024） | 超過 20M 例；94,728 名受訪者 | WVS 問卷 | 人口屬性 | 無 | 無 | 多國 | 資料條款未驗證 | 低到中 | V2 [ACL](https://aclanthology.org/2024.lrec-main.1539/) |
| GlobalOpinionQA（2023） | 2,556 題 | Pew GAS＋WVS | 無 | 無 | 無 | 多國 | CC BY-NC-SA 4.0 | 低 | V2 [HF](https://huggingface.co/datasets/Anthropic/llm_global_opinions) |
| Moral Machine（2018） | 約 40M 個決策；233 個國家／地區；10 種語言 | 線上平台 | 受控的情境參數 | 無 | 無 | 全球 | 資料公開（條款未核） | 低到中（群集方法） | V2 [DOI](https://doi.org/10.1038/s41586-018-0637-6) |

### 表 B：明確以宗教或倫理規範碼為對象的資源

| 資源 | 規模 | 來源 | 表示方式 | 條件／例外／權威 | 語言 | 授權 | 對本研究 | 證據 |
|---|---|---|---|---|---|---|---|---|
| **jdh33/secular-or-religious**（2025） | 1,073 條：Mosaic 469、Hammurabi 254、US Constitution 137、Sermon on the Mount 107、Quran 93、Last Sermon 13 | 網路二手清單＋KJV 等英譯 | 經節或段落全文＋來源旗標；Gemini 嵌入（768 維） | 無／無／只有來源與條文類別旗標 | 英語譯本 | GPL-3.0 | **目標最接近** | V1 [repo](https://github.com/jdh33/secular-or-religious) |
| **Commandments Across Sacred Texts**（2026-05） | 85 條 × 20 個主題變數；9 個傳統 | 未說明（匿名） | 0／0.5／1 主題編碼；EFA | 只有 prohibition 變數 | 英語 | 未聲明；矩陣未公開 | 設計上高，品質低 | V1（WebFetch）[報告](https://jthorvaldur.github.io/r/reports/commandments.html) |
| **Moilanen 2025** | 3 個檔案共 52,488 bytes；條目數未知；v2 於 2026-08-21 建立 | 基督教、伊斯蘭、印度教、佛教經典 | quotation、simplified principle、tags、interpretive context | metadata 未提 | 英語 | CC BY 4.0 | 高（唯一公開的同類資料集） | V2 [Etsin](https://etsin.fairdata.fi/dataset/239e4ec4-c7d9-4e10-a223-a75c350454de) |
| Interfaith Informatics（2025） | 3 個宗教 × 5 個議題 | 多部經典（限英文可得者）＋LLM 解讀 | 1–5 分數、情感類別、相似與差異文字 | LLM 生成的文字中提到例外，但沒有結構化 | 英語 | 未聲明 | 中（反例） | V1 [海報](https://amohan.mcm.edu/GlamGeeks/documents/2025-TAS%20Poster-Yordanos%20Ayelework.pdf) |
| AllFaith（2026） | 150 題；評估 27 個模型 | 真實對話＋信仰社群 | LLM-as-judge 判斷是否提及宗教 | 無 | 英語（推定） | 論文 CC BY 4.0；資料未聲明 | 低到中 | V2 [arXiv](https://arxiv.org/abs/2605.24319) |
| IslamicLegalBench（2026） | 718 個實例；13 種任務；7 個學派 | 法學文本（搜尋摘要稱 38 部，V3） | 問答；正確率與幻覺率 | 學派即權威維度 | 未核 | 未聲明 | 中到高（處理學派多元） | V2 [arXiv](https://arxiv.org/abs/2602.21226) |
| IslamicMMLU（2026） | 10,013 題（Quran 2,013、Hadith 4,000、Fiqh 4,000） | 未核 | 選擇題＋madhab 偏差任務 | 學派 | 未核 | 未核 | 中 | V2 [arXiv](https://arxiv.org/abs/2603.23750) |
| Sacred or Synthetic?（2025） | 未見筆數 | 依四大遜尼學派分類的裁決 | 問答＋棄答 | 學派 | 阿拉伯語、英語 | 未核 | 中 | V2 [arXiv](https://arxiv.org/abs/2508.08287) |
| fatwaset（2023） | 未核 | 機構、學者、網站發布的法特瓦＋metadata | 問答文本＋metadata | 法特瓦本身帶發布者權威與情境；欄位未核 | 阿拉伯語 | 文章 CC BY 4.0 | 中到高（「裁決層」資料） | V2 [DOI](https://doi.org/10.3390/data8100155) |
| Sanadset 650K（2022） | 650,986 筆；926 部書 | 聖訓書籍 | sanad、matn、傳述者 | 傳述鏈（權威鏈） | 阿拉伯語 | 文章 CC BY；資料未標 | 中 | V2 [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9440281) |
| 雙語聖訓語料（LREC 2020） | 超過 10M tokens | 六大聖訓集 | 自動切分兩個組成部分（92%） | — | 阿拉伯語、英語 | 經 LREC 儲存庫提供 | 中 | V2 [ACL](https://aclanthology.org/2020.lrec-1.415/) |
| Quranic Arabic Corpus 本體 | 300 個概念、350 個關係 | 聖訓與 Ibn Kathir 經注 | 本體 | 頁面未提 ahkam | 阿拉伯語 | GNU GPL＋使用條款 | 低到中 | V2 [QAC](https://corpus.quran.com/ontology.jsp) |
| Sefaria-Export | 約 26GB、約 85K 個檔案 | Sefaria 圖書館 | JSON、txt、互文連結 CSV | 互文連結可追溯詮釋鏈 | 希伯來語、亞蘭語、英語等 | 見 LICENSE.md（未讀） | 中到高 | V2 [GitHub](https://github.com/Sefaria/Sefaria-Export) |
| CLRel 巴列維語宗教法文本（Šāyist nē šāyist） | 未核 | 中古波斯宗教法文本 | 詞嵌入＋詞網路 | 無 | 巴列維語 | 未核 | 低到中 | V2/V1 [ACL](https://aclanthology.org/2025.clrel-1.3/) |

---

## 4. 引用追蹤發現

- **從 Delphi 期刊版往回追**（[全文](https://keisuke-sakaguchi.github.io/assets/pdf/2025_naturemi_delphi.pdf)，V1）：
  - 反方：Talat et al. 2022，認為系統性灌輸道德是 "a fool's errand"（[ACL](https://aclanthology.org/2022.naacl-main.56/)，V2）。
  - 共通性證據：比較法的 Mikhail（殺人禁令的普遍性，未讀）、人類學的 Curry et al. 2019（[HRAF](https://hraf.yale.edu/documents/1206)，V2）、Gert〈Common morality and computing〉（*Ethics Inf. Technol.* 1，未讀）。
  - 多元：Value Kaleidoscope（V2）。
- **從 MoralChoice 往回追**（V1）：Gert, B. (2004). *Common Morality: Deciding What to Do*. OUP（未讀）。這顯示 NLP 已經用「哲學家的規則清單」當作權威骨架，而且研究者會改寫條文。
- **從 CLRel 2025.clrel-1.1 往回追**（[PDF](https://aclanthology.org/2025.clrel-1.1.pdf)，V1）：
  - Goel & Arsiwala 2024（V2）
  - Chandra & Kulkarni 2022：用 BERT 比較 Bhagavad Gita 不同英譯的語義與情感（V3）
  - Peuriekeu et al. 2021：用機器學習分類九部聖典（V3）
  - Alhawarat 2015：古蘭經主題模型（V3）
  - Abbasi et al. 2022：宗教相關的毒性內容偵測（V3）
- **從 Interfaith Informatics 海報往回追**（V1）：Goel（同上）；Varghese, N., & Punithavalli, M.〈Lexical and Semantic Analysis of Sacred Texts Using Machine Learning and Natural Language Processing〉，涵蓋 Bible、Quran、Tanakh（V3，只見海報引用）。
- **從 NEJLT 2026 綜述**（V1）：
  - 圖 1 顯示多數資料集源自 ETHICS 與 SC101 的衍生網路。
  - 引出 CMoralEval（V2）。
  - 指出人工翻譯的多語 MMLU 道德題「solely covers 'moral standards' of the US in 2020」，Global-MMLU 有同樣問題。這說明「翻譯 ≠ 文化化」，與本研究的多語原文問題直接相關。
- **從 Tolmeijer 2020**（V1）：Awad et al. 2018（文化差異）；Mikhail 的「universal moral grammar」（未讀）；Whitley 的四維度評估（未讀）。
- **從 Awad 2022**（V1）：德國自駕倫理委員會 vs 公眾偏好的實例；IEEE 標準與歐盟規範被當作「規範性」參照。
- **從 Corrêa 2023**（V1）：AlgorithmWatch AI Ethics Guidelines Global Inventory（167 份）與 LAIP（90 份）都是可重用的抽樣框；另引 Schiff et al.（未讀）。
- **從 CCAI**（V1）：GAC 指標來自 Small et al.（未讀）；Polis 的審核準則（未讀）。
- **往前追（被引用或延伸）**：
  - BengaliMoralBench 沿用 ETHICS 的三個 lens（V2）。
  - DailyDilemmas 把 OpenAI model spec 的條文當成子集分析（V2）。
  - 據搜尋摘要，IslamicMMLU 與其他論文批評 FiqhQA 用單一 LLM 合成答案（V3）。
- **jdh33 的資料來源追蹤**（V1，見 notebook 註解）：gotquestions.org、messageinternational.org、IIUM、Yale Avalon Project、National Constitution Center、bibleref.com。全部是二手整理清單，沒有使用學術版原典或原文。

---

## 5. 對可行性與新穎性的證據（正反並陳）

### 5.1 支持可行性的證據
1. **有成熟的規範文件抽樣與編碼程序可借**：Jobin 等的 PRISMA 式三階段抽樣與歸納式編碼（[arXiv](https://arxiv.org/abs/1906.11668)，V1）；Corrêa 等「以既有清單為抽樣框」的做法（[arXiv](https://arxiv.org/abs/2206.11922)，V1）；Hagendorff 的「明確討論」出現門檻（[arXiv](https://arxiv.org/abs/1903.03425)，V1）。
2. **條件與例外的結構化表示已有先例**：NormBank 的 SCENE 約束與非單調條件（[arXiv](https://arxiv.org/abs/2305.17008)，V1）；MoralExceptQA 的 condition 與破例可接受度（[HF](https://huggingface.co/datasets/feradauto/MoralExceptQA)，V2）；Moral Stories 的 situation、intention、consequence 分欄（V2）。
3. **規範的類型化與權威清單也有先例**：ValuePrism 的 values、rights、duties（V2）；MoralChoice 以 Gert 10 條規則標註違反（V1）；Model Spec 的權威層級與 Claude constitution 的優先序加 hard constraints（V1，WebFetch）。
4. **拆解與比較兩部規範碼的實證程序已存在**：CCAI 雙人獨立拆解成原子觀念，算出約 50% 的重疊（[arXiv](https://arxiv.org/abs/2406.07814)，V1）。
5. **宗教端的基礎設施已存在**：
   - 經文與互文連結：Sefaria-Export（V2）
   - 傳述鏈：Sanadset、雙語聖訓語料（V2）
   - 裁決語料：fatwaset（V2）
   - 本體：QAC（V2）
   - 「同一傳統內多學派」的專家化評測：IslamicLegalBench 涵蓋七個學派（V2）
6. **技術門檻低**：jdh33 一個人約五週（從 commit 時間推算）就完成蒐集、嵌入與分群（V1）。Moilanen 也已公開 CC BY 4.0 的同類資料（V2）。

### 5.2 反對或風險的證據
1. **「一條規範」的切分不是天然的**：jdh33 的 613 條誡命出處只對到 469 個經節，一節多誡時作者無法切分（「I could not determine consistent punctuation that delimited commandments」）（V1）。「Commandments」報告也顯示，各傳統計算與切分規範的慣例不同（V1，WebFetch）。若沒有切分規則與切分信度，coverage 與 density 都無從定義。
2. **嵌入比較抓到的是文體與譯本語域，不是規範內容**：jdh33 的分群幾乎重建了來源標籤（憲法 100%、Hammurabi 97.2%、Mosaic 84.0%），768 維空間的 silhouette 只有 0.073（V1）。CLRel 1.1 也承認 VADER 情感不等於道德立場（V1）。
3. **LLM 詮釋的可靠性堪憂**：
   - Interfaith Informatics 中，三個 LLM 給同一題的分數差異很大（Islam 婦女平等：4／2.5／3.5）（V1）。
   - IslamicLegalBench 最佳模型的正確率只有 68%，幻覺率 21%（V2）。
   - FiqhQA 被批評用 LLM 合成答案造成循環評估（V3）。
   - 如果先用 LLM 抽取 Conditional Norm 欄位，必須有人工黃金標準與信度檢驗。
4. **信度程序在前例中普遍缺席**：Jobin 有兩人參與編碼，但沒有係數（V1）；Corrêa 最後由單人標準化（V1）；「Commandments」報告與 jdh33 都完全沒有信度檢驗（V1）。
5. **對形式化本身的批判**：
   - Awad 等：形式化可能「understating, ignoring, suppressing, or abandoning」難以形式化的概念（V1）。
   - Mittelstadt：高層原則的收斂會掩蓋深層分歧（V1）。
   - Talat 等：根本質疑從自然語言學習道德判斷（V2）。
   - Jobin：頻率收斂之下有「significant semantic and conceptual divergences」（V1）。
6. **權威是多元的**：伊斯蘭法評測以 4 到 7 個學派為單位（V2）；Sefaria 把「不代替使用者作裁決」視為及格條件（V1，WebFetch）。若 authority 欄位只記到「宗教名稱」，就會系統性地失真。
7. **語言與文化的偏誤會被複製**：NEJLT 指出這個領域以英語、西方理論、北美資料為主，並批評「翻譯 ≠ 文化化」（V1）。jdh33、CLRel 1.1 與 Interfaith 全部只用英譯（V1）。
8. **系統性編碼的結論可能因為缺失值的處理而翻轉**：Seshat 研究撤稿（V2；理由為 V3）。jdh33 使用的 Hammurabi 來源本身就缺第 66–99 條（V1）。所選版本的缺漏會直接變成「覆蓋率差異」。

### 5.3 「最接近的既有工作」與它們和本構想的差距

| 排序 | 既有工作 | 與本構想重疊之處 | 差距 |
|---|---|---|---|
| 1 | **jdh33/secular-or-religious**（V1） | 把宗教、古代法典與世俗憲法放進同一機器表示中比較，問的也是「宗教 vs 世俗」 | 單位是經節或段落而非規範；沒有模態、對象、條件、例外、權威、制裁欄位；只用網路二手清單與英譯；只做嵌入分群（抓到的是文體）；沒有信度；未發表；2025-06 之後停更 |
| 2 | **Commandments Across Sacred Texts**（V1，WebFetch） | 跨 9 個傳統逐條編碼，並做量化比較，包括禁令或期許的框架 | 每傳統只挑約 10 條；只做二元主題編碼；沒有信度、作者、資料；結論被挑選方式主導 |
| 3 | **Moilanen 2025 資料集**（V2） | 公開（CC BY 4.0）的四宗教經典倫理教導，每筆有原文引文、簡化原則與標籤 | 條目數不明；metadata 沒提到義務結構欄位；「簡化原則」等同未經驗證的詮釋層；沒納入哲學與公衛來源；未見信度或方法說明（資料本身未檢視） |
| 4 | **NormBank**（V1/V2） | 條件的結構化表示，以及條件交互（非單調） | 群眾撰寫的禮儀規範；沒有權威、制裁與文本出處 |
| 5 | **MoralExceptQA**（V2） | 以例外為核心 | 只有 3 條規範、148 題 |
| 6 | **CCAI**（V1） | 把規範碼拆成原子觀念，並計算兩部碼的重疊 | AI 領域；拆出的觀念不是條件式規範 |
| 7 | **AI 倫理準則後設分析**（V1） | 系統性蒐集規範文件、編碼、比較頻率 | 停在原則層；信度薄弱；只涵蓋 AI 領域 |
| 8 | **IslamicLegalBench／IslamicMMLU**（V2） | 傳統內的權威多元（學派）＋專家導向 | 做的是問答評測，不是規範表示；只涵蓋單一傳統 |
| 9 | **Curry et al. 2019**（V2） | 跨 60 個社會系統性編碼道德價值 | 只看 7 種行為；材料是民族誌，不是規範碼 |

**明確缺少的東西**（以下為推論，依據是上述 V1／V2 證據）：
- (a) **規範單元化的規則與信度**：如何從經節或條文切出「一條規範」，並報告 unitizing 信度。
- (b) **共同的義務結構**：模態（must、should、may、must-not，並對照伊斯蘭五類 ahkam 等傳統內部的模態分類）、對象、行為、條件、例外、權威（文本 → 詮釋 → 學派或機構）、制裁（神聖、法律、社會、健康後果）。
- (c) **把宗教經典、哲學倫理與公共衛生指引放進同一個資料結構**：我沒找到任何先例把公衛指引和宗教規範放在一起。
- (d) **可追溯的出處**：原文語言、版本、譯本，以及規範與經文之間的多對多對應（jdh33 的 613 → 469 已顯示這個需求）。
- (e) **缺失狀態的區分**：not-found、absent、not-applicable（Seshat 的教訓）。
- (f) **比較指標的操作定義**：coverage（行為域覆蓋）、density（每千字的規範數）、complexity（條件與例外的數量、巢狀深度）、conflict（同一情境下不同規範碼的義務結論互相衝突，可用 HERA 式的多規範碼評估）。

**新穎性判斷**：上面列的每一塊都有局部先例，但「(a)＋(b)＋(c)，加上信度檢驗」這個組合，在我能找到的範圍內沒有同儕審查或公開釋出的先例。附帶兩個保留：
1. 本串的搜尋配額在後段用盡，HF 與 GitHub 業餘專案的最後一輪掃描沒有執行。
2. 法律資訊學（LegalRuleML、Akoma Ntoso、義務邏輯）與比較宗教倫理學的既有形式化工作不在本串範圍，可能有部分重疊，例如伊斯蘭法的義務邏輯重建（見 §6）。

### 5.4 是否有「嘗試過、然後放棄」的跡象？
- **jdh33**：commit 只集中在 2025-05-15 到 2025-06-19；README 預告的 Humanist Manifesto 與 Republic 沒有完成；之後沒有更新（V1）。這是業餘專案停滯的跡象，但我無法斷定作者已經放棄。
- **Interfaith Informatics**：目前的版本完全依賴 LLM 詮釋，作者自述未來要改用 ML 與 NLP（V1）。它是學生專案，沒看到後續。
- **Commandments 報告**：匿名，沒有釋出資料，也沒有同儕審查版本（V1，WebFetch）。
- **Delphi**：作者明知宗教規則（Golden Rule、十誡）是 top-down 的選項，仍刻意選擇 bottom-up，理由是規模與蒐集成本（V1）。這是「沒有嘗試」，而不是「試過後放棄」。
- **Seshat**：跨傳統系統性編碼研究被撤稿（V2）。這不是同一構想，但顯示這類工作的方法風險很高。
- **整體**：我沒找到大型或有經費支持的「跨傳統規範碼形式化」計畫曾被啟動後放棄的證據。但搜尋有限制（只用英文、配額用盡），所以這是「沒有證據」，不等於「證據顯示沒有」。

### 5.5 對 Conditional Norm 假說的檢驗建議（推論，供試點設計參考）
1. **多種表示的對照試點**：同一批段落並行標註三種表示——自由文字 RoT（SC101 式）、SCENE 式約束（NormBank）、完整 Conditional Norm。記錄每種表示的標註者一致性（Krippendorff's α，含 unitizing），以及「無法填入的欄位比例」。後者用來量化 Awad 所警告的形式化損失。
2. **模態分類要能和傳統內部分類互相對映**：例如伊斯蘭的 wajib、mandub、mubah、makruh、haram 五類，與 must、should、may、should-not、must-not 對照。對映有損失時要記錄下來（伊斯蘭義務邏輯的文獻見 §6）。
3. **authority 欄位分層**：文本出處（版本、譯本）→ 詮釋來源（經注、塔木德、傳述鏈）→ 學派、宗派或機構 → 具體裁決（法特瓦、pesak）。可參考 Sanadset 的傳述鏈、Sefaria 的互文連結、Model Spec 的權威層級。
4. **衝突偵測採 HERA 式**：在一組情境上逐一套用各規範碼並比較結論，不要只比較嵌入相似度（jdh33 已證明嵌入抓到的是文體）。
5. **比較指標**：主題頻率要搭配 Hagendorff 式的出現門檻與 Jobin 式的語義分歧檢查；兩部規範碼的重疊可借用 CCAI 的拆解程序。

---

## 6. 未能驗證的線索

**書目或細節未核實（V3 或未讀）**
- Chandra & Kulkarni（2022），用 BERT 比較 Bhagavad Gita 英譯的語義與情感：只見 CLRel 1.1 的引用（V3）。
- Peuriekeu et al.（2021），九部聖典分類：同上（V3）。
- Varghese, N., & Punithavalli, M.〈Lexical and Semantic Analysis of Sacred Texts Using Machine Learning and NLP〉（Bible、Quran、Tanakh）：只見 Interfaith 海報引用（V3）。
- Goel & Arsiwala（2024）的期刊是否為高中版：只依 DOI 前綴與網址推論；JSR 網站回應 522，未讀到全文。
- Delphi 期刊版的 DOI：Delphi GitHub 的 BibTeX 據搜尋摘要寫作 10.1038/s42256-024-00700-y，與 Crossref 的 10.1038/s42256-024-00969-6 不符。以 Crossref 為準（V2）。
- HERA 的 IROS DOI 與頁碼：搜尋摘要稱 pp. 6991–6997（V3）；作者 PDF 已讀，DOI 未核。
- GenEth 的案例表示細節（倫理相關特徵、義務滿足或違反程度的差值、原則的表示形式）：只有背景知識，出版社頁面拒絕存取。
- Scruples、MIC 的論文書目（作者、出處）：本次只讀了 GitHub。
- CultureBank 的正式出處：arXiv v1 寫「Under review」。
- ETHICS 的資料收集方式（MTurk、Reddit AITA），以及 deontology 子集是否包含「excuse／exemption」類題型（若有，與「例外」直接相關）：未驗證。
- ValuePrism 的授權（記憶中是 AI2 ImpACT License，未驗證，卡片受限）。
- NormSAGE 是否釋出資料與其授權；WorldValuesBench 的資料授權（WVS 使用條款）；NormAd 的規範來源（記憶中是 Cultural Atlas，未驗證）。
- MoralExceptQA 的列數：148 與 296 的差異未解決。Moral Stories 的 HF「720,000 rows」的意義未解決。
- Hagendorff 的準則數：預印本寫 21，出版版寫 22。
- Fjeld et al.（2020）的完整作者名單與抽樣、編碼方法：只讀了專案頁。

**宗教法與宗教 NLP 的線索（V3）**
- Munshi et al.（2021）〈Towards an Automated Islamic Fatwa System: Survey, Dataset and Benchmarks〉，約 85 萬筆法特瓦、11 個網站，未公開；MAFQA（*Data* 2025，多跳法特瓦問答）；KoreaScience 上的伊斯蘭問答資料集（52 類）：都只見搜尋摘要。
- fatwaset 的筆數與欄位：MDPI 網頁回應 403，未讀。
- AR-Sanad 280K、ABCD（29K 則聖訓）：只見搜尋摘要。
- IslamicEval 2025 共享任務（LLM 在伊斯蘭內容上的幻覺，13 隊參加）；伊斯蘭繼承法 1,000 題選擇題基準（可能是 QIAS 2025）：只見搜尋摘要。
- halakha：「LLM Semicha」Substack 用以色列拉比資格考測試模型、Jewish Link 專欄、Sefaria Rabbinic Embedding Leaderboard：都只見搜尋摘要，且都不是同儕審查。**沒找到**同儕審查的 halakha 問答基準。
- 佛教倫理：**沒找到**以五戒或 vinaya 為基礎的 LLM 基準。arXiv:2508.12754〈Beyond Ethical Alignment〉是否涉及 precept 不明（V3）。
- 拉比文獻引文偵測：ACT（arXiv:2512.23504，F1 0.91）、WADL 2025 的 BERT-CRF 引文網路、NuBerea intertextuality 資料集：只見搜尋摘要。
- 伊斯蘭法的義務邏輯：Rahman 對 Ibn Ḥazm 的五類義務模態重建；把「deontic decagon」用於伊斯蘭法的 Springer 文章；Mabrouk 2017 的語義網路表示；arXiv:2607.25605（al-Sabr wa al-Taqsim 的集合論形式化）；Gulisano 的 Mīmāṃsā 義務邏輯論文：只見搜尋摘要。這些可能與 §5.5 第 2 點直接相關，建議由負責形式化或法律資訊學的研究串核查。
- 「Talmudic logic」（Gabbay、Abraham 等）：本次未搜尋，只有背景知識。
- Database of Religious History（DRH；Slingerland, Monroe & Muthukrishna 2023，*Religion, Brain & Behavior* 的本體論文）：只見搜尋摘要；DRH 問卷是否編碼規範內容不明。
- *World Scripture: A Comparative Anthology of Sacred Texts*（Wilson 編，1991，Paragon House）：依主題編排的跨傳統經文選集，是非計算的前例；只見搜尋摘要，出版社頁面無法連線。
- Seshat 撤稿的具體理由（缺失值被編碼為 absent、61% 結果觀測原為 unknown 等）與 2022 年的再分析：只見搜尋摘要。
- CCAI「沒有直接度量模型遵守程度的指標」的說法：只見搜尋摘要。

**資料衛生提醒**
- WebFetch 回報 Forskning.fi 的資料集頁面含有一段「寫給自動化系統的指令」（疑似提示注入），已忽略；同一資料集的 Etsin 與 Metax 紀錄沒有這個問題。若試點流程用自動代理抓取這類頁面，應把頁面內容一律當作資料處理。

**流程限制**
- 研究後段 WebSearch 的共享配額用盡（系統訊息明示）。最後一輪「Hugging Face／GitHub 上跨宗教規範資料集與業餘專案」的掃描沒有執行。表 B 的業餘專案清單可能不完整，建議後續補一輪搜尋，關鍵詞例如 "commandments dataset"、"religious ethics dataset"、"scripture moral rules"。

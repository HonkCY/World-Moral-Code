# 06 世俗倫理、專業倫理與公共衛生規範：原文逐條檢索，以及跨國健康指引比較研究

> 檢索日期：2026-11-17（文中「抓取」都指這一天）。
> 證據等級：**V1** 指本次實際讀到全文或相關段落；**V2** 指只讀到官方摘要、出版社、目錄或資料庫紀錄頁；**V3** 指只見於搜尋結果片段或機器摘要。V3 不可當作已讀。
> 引文慣例：引號內是逐字原文，保留原拼寫（behaviour、recognise、practise 等）。「…」表示省略，［ ］是本筆記的補註。PDF 抽字產生的斷字或黏字已依版面還原，例如 raw 模式的 "Strongrecommendation"。凡有改動都另行註明。

## 1. 摘要

三項優先條目中，WHO 2020 身體活動指引的成人建議（含強度、確定性與良好實務陳述）和加拿大 2023 酒精與健康指引（含風險連續體、標準杯、單次飲酒、懷孕與哺乳）都由官方 PDF 本地抽字逐字核對（V1），並用 Bull 等 2020 交叉比對。Gert 的十條規則只取得 1989 年演講稿原文（V1），以及 2004 年《Common Morality》的書評與講義轉述（次級）。2004/2005 年版「impartial rational person can advocate that violating it be publicly allowed」的完整句式沒有取得原文。補充條目除 Singer 中版與 IDF-DAR 2021 切點外，大多達 V1。跨國比較方面，Herforth 2019 為 V1，Kalinowski 2016、Parrish 2020 與 Kahlmeier 2015 為 V2。

## 2. 逐條原文

### 2.0 檢索方法代碼與共通注意

- **M1**：用 curl 下載官方 PDF，以 pdftotext 的 `-layout` 與 `-raw` 兩種模式抽字並交叉核對，再用 grep 定位。這是本地逐字，可信度最高。
- **M2**：用 curl 下載 HTML，去除標籤後 grep（本地逐字）。
- **M3**：透過 Europe PMC REST API 取得 OA 全文 XML 或資料庫摘要（XML 屬全文 V1，摘要屬 V2）。
- **M4**：WebFetch。回傳的是小模型的回答，可能改寫或截斷。拿它當逐字來源時都另行標註。
- **M5**：WebSearch 摘要，只能當線索（V3）。
- **M6**：Wayback Machine 存檔副本。只在原站以 403 阻擋自動化存取時使用，而且是在搜尋額度用完之前。
- 無法存取的來源：core.ac.uk、WMU 原站 PDF、philarchive、PhilPapers 回 403；idf.org 無限轉址；utilitarian.net 網域已停放；JSTOR 與 OUP 產品頁無內容；Google Books API 額度用盡。此外，**本輪 WebSearch 額度在後段用盡**，之後只抓取已知的直接網址，沒有再搜尋。

---

### 項目 13：Bernard Gert 的道德規則與違規正當化程序【優先】

**要點**：1989 年演講稿確認了十條規則及「願意讓所有人被公開允許違反」的公開性檢驗（Gert 本人文字，V1）。2004 年《Common Morality》的十條措辭（例如 "Do not deceive"、"Keep your promises"）、兩步驟程序與「道德相關特徵」都只有次級轉述（書評與課程講義）。2004/2005 年版完整的「道德態度」句式沒有取得原文（見 §4）。

#### 13a 十條規則：1989 年 Gert 原文版本
- 原文（pp. 22–23）：
  > "A list of these rules contains the following five rules: Do not Kill / Do not Cause Pain / Do not Disable / Do not Deprive of Freedom / Do not Deprive of Pleasure." … "This is the list of the next five rules: Don't Deceive / Keep Your Promise / Don't Cheat / Obey the Law / Do Your Duty--where Duty includes those actions you are required to do by your job, your position, your family, your circumstances, etc., e.g., a teacher has a duty to show up for class."
  （原文每條獨立成行，這裡用「/」分隔。）
- 原文（p. 24）：
  > "They are all prohibitions, or can be stated as prohibitions, e.g., "Keep Your Promise" is exactly equivalent to "Don't Break Your Promise."" … "The moral rules are not absolute, they have exceptions. They are, however, universal--they apply to everyone."
- 書目：Gert, Bernard. "Morality versus Slogans." *Center for the Study of Ethics in Society Papers*, vol. 3, no. 2 (1989)，Western Michigan University。1988 年 4 月 1 日於 WMU 發表（資料來自 [WMU ScholarWorks 紀錄頁](https://scholarworks.wmich.edu/ethics_papers/12) 的 bepress metadata，V2）。
- 取得方式：原站 PDF（[viewcontent](https://scholarworks.wmich.edu/cgi/viewcontent.cgi?article=1011&context=ethics_papers)）回 403，改用 M6 的 [Wayback 2025-05-21 快照](http://web.archive.org/web/20250521093939/https://scholarworks.wmich.edu/cgi/viewcontent.cgi?article=1011&context=ethics_papers)（43 頁），再以 M1 抽字。**V1**。
- 授權：未查核。
- 義務語態：祈使式規則，未分級。

#### 13b 違規的正當化：1989 年 Gert 原文
- 原文（pp. 25–26）：
  > "If you are going to break a moral rule you have to be willing that everyone be publicly allowed to break the rule in the same circumstances. … This kind of impartiality does not require that we break a moral rule only when we would will that everyone actually break the rule in the same circumstances. Rather it requires that we break the rule only when we would be willing to publicly allow that everyone break it."
- 原文（p. 27，與醫療和同意相關）：
  > "When you break a moral rule with regard to someone with their consent and for their benefit, everyone agrees that it is completely justified, because everyone would be willing to publicly allow such violations of the moral rules."
- 原文（pp. 27–28）：
  > "These are the cases in which impartial rational persons can disagree on whether they would publicly allow such a violation."
- 出處與方法同 13a。**V1**。

#### 13c 十條規則：2004 年《Common Morality: Deciding What to Do》版本（次級轉述）
- NDPR 書評列出：
  > "1. Do not kill 2. Do not cause pain, 3. Do not disable, 4. Do not deprive of freedom, 5. Do not deprive of pleasure, 6. Do not deceive, 7. Keep your promises, 8. Do not cheat, 9. Obey the law, and 10. Do your duty."

  出處：Philip Stratton-Lake 對 Gert, *Common Morality: Deciding What to Do*（Oxford University Press, 2004, 208pp, ISBN 0195173716）的書評，2005.06.03，[NDPR](https://ndpr.nd.edu/reviews/common-morality-deciding-what-to-do/)。取得方式為 M4，標點可能經過整理。對書評本身是 V1；對 Gert 2004 原書只到**次級**程度。
- [Wikipedia: Bernard Gert](https://en.wikipedia.org/wiki/Bernard_Gert) 的十條措辭與 NDPR 相同，引用 *Common Morality*（2004），沒有頁碼。取得方式為 M4，次級。
- **版本差異**：1989 年版是 "Keep Your Promise"（單數）、"Don't Deceive"、"Don't Cheat"；2004 年版據次級來源是 "Keep your promises"、"Do not deceive"、"Do not cheat"。建資料集時必須指定版本。2005 年修訂版《Morality: Its Nature and Justification》的措辭本次**未取得**。

#### 13d 兩步驟程序（2004，次級）
- NDPR 書評（書評者的文字，不是 Gert 原文，M4 片段）：
  > "Gert offers a two-step procedure for justifying violations." "First, one must find out all of the morally relevant facts and with these provide a complete description of the morally relevant features of the action." "Second, one must estimate the consequences of everyone knowing that that kind of violation is allowed" … "If general knowledge that such violations are allowed leads to a better outcome" … "then the violation is justified."
- McMaster 大學課程講義 [GertI55-79](https://www.humanities.mcmaster.ca/~hitchckd/GertI55-79.htm)（M2，V1，但屬講者的轉述與提綱，括號頁碼指向 *Common Morality* 2004）：
  > "The 2-step procedure (57) Identify the action's morally relevant features. Ask whether the consequences of its being publicly known that any action with just those morally relevant features is allowed are better than the consequences of its being publicly known that any such action is not allowed."

  講義同頁另列：「Qualified person = an impartial* rational* person who knows all the morally relevant features of the situation」；正當化的程度分為「all --> strongly justified / some (but not all) --> weakly justified / none --> unjustified」（57）。

#### 13e 道德相關特徵（morally relevant features，2004；講義的提問式轉述，非逐字）
- 依 [McMaster 講義](https://www.humanities.mcmaster.ca/~hitchckd/GertI55-79.htm)，共十項，括號內為講義標示的頁碼：
  1. 被違反的是哪條規則（59–60）
  2. 違規造成、避免造成或防止了哪些傷害（60–62）
  3. 3a 被違規者的欲望（62–63）；3b 被違規者的信念（63–64）
  4. 違規者是否有不經同意而違規的職責（65–66）
  5. 違規促成的善與利益（66–67）
  6. 是否為了防止一個未獲強正當化的違規（67–68）
  7. 是否回應（懲罰）一個未獲強正當化的違規（68–69）
  8. 是否有道德上更好的替代方案（69–70）
  9. 違規是有意為之，還是僅為預見（70–71）
  10. 是否屬於緊急情境（72–73）
- 講義另註：「Gert does not claim completeness for his list. (59, 73)」。講義中與 "Do not deceive" 相關的對照例：在重傷病人可能因得知妻子死訊而死亡時欺騙他，對照不會死亡時欺騙他。這是講者的轉述。

#### 13f 「impartial rational person … publicly allow」：1998 年版轉引
- Sayre-McCord〈On the Relevance of Ignorance to the Demands of Morality〉轉引 Gert：
  > the general rule that one should obey the law does admit of exceptions—exactly when, and only if, "an impartial rational person can publicly allow the law to be ignored or broken"

  注 27 標「Morality, 202」，注 2 為 Bernard Gert, *Morality: Its Nature and Justification*（New York: Oxford University Press, 1998）。PDF 頁碼 49–50 顯示這是某本書的章節，但所屬書目未核實。來源：[UNC 哲學系 PDF](https://philosophy.unc.edu/wp-content/uploads/sites/122/2014/07/On-the-Relevance-of-Ignorance-to-the-Demands-of-Morality.pdf)，取得方式 M1。對 Gert 原文而言是次級轉引。

#### 13g SEP〈The Definition of Morality〉
- 作者為 Joshua Gert 與 Bernard Gert，首次發表於 2002-04-17，最近一次實質修訂為 2025-01-28（[SEP](https://plato.stanford.edu/entries/morality-definition/)，M4）。據 WebFetch 檢查，該條目**沒有列出十條規則**，也沒有出現 "impartial rational person"、"publicly allowed"、"morally relevant features" 這些字樣，只把道德描述為「informal public system」。否定性的檢查結論是由 WebFetch 得出，可靠度中等。
- OUP 出版社頁面（global.oup.com）抓取為空，**未取得**。

**推論與批判註記**
- Gert 明言規則「not absolute」而「universal」，例外本身也須能公開普遍化。這類可廢止的禁止，與 Kant（S7）的「unconditional」形成清楚對照。
- 1989 年版的檢驗句是「willing that everyone be publicly allowed」，並沒有 "advocate" 一詞。2004 年版（依講義）改為比較「公開允許」與「公開禁止」兩者的後果。兩版之間有措辭演變。

**缺口**：2004/2005 年原書的逐字句式與頁碼；OUP 頁面；2005 年修訂版的規則措辭。

---

### 項目 14：WHO 2020 身體活動與久坐行為指引，成人 18–64 歲【優先】

**來源**：*WHO guidelines on physical activity and sedentary behaviour*. Geneva: World Health Organization; 2020。ISBN 978-92-4-001512-8（電子版），978-92-4-001513-5（印刷版）。授權為 **CC BY-NC-SA 3.0 IGO**（PDF 版權頁，V1）。IRIS 紀錄：[handle 10665/336656](https://iris.who.int/handle/10665/336656)。PDF：[IRIS bitstream](https://iris.who.int/server/api/core/bitstreams/faa83413-d89e-4be9-bb01-b24671aef7ca/content)，共 104 頁，MD5 27e7c01d51dde86e0aefded6f7de28e1。舊網址 `…/bitstream/handle/10665/336656/9789240015128-eng.pdf` 現在只回傳 DSpace 7 的 HTML 殼。取得方式 M1，**V1**。

**要點**：四條身體活動建議中三條是 Strong、一條是 Conditional，兩條久坐建議都是 Strong，六條的證據確定性都是 moderate。另有三條「良好實務陳述」，指引明言它們不是分級建議。

#### 14a 身體活動建議（主文 p. 32，即 PDF 第 42 頁；PDF 第 12 頁的 executive summary 版措辭相同）
> "It is recommended that:
> All adults should undertake regular physical activity.
> *Strong recommendation, moderate certainty evidence*
> Adults should do at least 150–300 minutes of moderate-intensity aerobic physical activity; or at least 75–150 minutes of vigorous-intensity aerobic physical activity; or an equivalent combination of moderate- and vigorous-intensity activity throughout the week, for substantial health benefits.
> *Strong recommendation, moderate certainty evidence*
> Adults should also do muscle-strengthening activities at moderate or greater intensity that involve all major muscle groups on 2 or more days a week, as these provide additional health benefits.
> *Strong recommendation, moderate certainty evidence*
> Adults may increase moderate-intensity aerobic physical activity to more than 300 minutes; or do more than 150 minutes of vigorous-intensity aerobic physical activity; or an equivalent combination of moderate- and vigorous-intensity activity throughout the week for additional health benefits.
> *Conditional recommendation, moderate certainty evidence*"

#### 14b 久坐行為建議（主文 p. 38，即 PDF 第 48 頁；executive summary 措辭相同）
> "Adults should limit the amount of time spent being sedentary. Replacing sedentary time with physical activity of any intensity (including light intensity) provides health benefits.
> *Strong recommendation, moderate certainty evidence*
> To help reduce the detrimental effects of high levels of sedentary behaviour on health, adults should aim to do more than the recommended levels of moderate- to vigorous-intensity physical activity.
> *Strong recommendation, moderate certainty evidence*"

定義（同頁）：
> "For adults, sedentary behaviour is defined as time spent sitting or lying with low energy expenditure, while awake, in the context of occupational, educational, home and community settings, and transportation."

#### 14c 良好實務陳述（成人，pp. 32 與 executive summary）
> "• Doing some physical activity is better than doing none.
> • If adults are not meeting these recommendations, doing some physical activity will benefit their health.
> • Adults should start by doing small amounts of physical activity, and gradually increase the frequency, intensity and duration over time."

地位說明（Methods 章）：
> "These good practice statements are not "graded recommendations" per se, but are derived from scientific evidence and from practical considerations reviewed and recommended by the GDG."

#### 14d Bull 等 2020（BJSM）交叉核對
- 書目：Bull FC, Al-Ansari SS, Biddle S, Borodulin K, et al. World Health Organization 2020 guidelines on physical activity and sedentary behaviour. *Br J Sports Med* 2020;54(24):1451–1462. doi:[10.1136/bjsports-2020-102955](https://doi.org/10.1136/bjsports-2020-102955)；PMID 33239350；[PMC7719906](https://pmc.ncbi.nlm.nih.gov/articles/PMC7719906/)。授權為 **CC BY 4.0**（XML 授權聲明）。取得方式 M3 全文，**V1**。
- Table 4 的成人段：條文與 WHO 文件實質相同，但只標 "Strong recommendation"／"Conditional recommendation"，**沒有標確定性**。標題寫作「Adults (aged 18–64 years) including those with chronic conditions and those living with disability」。Conditional 條另加「(when not contraindicated for those with chronic conditions)」，並把 "moderate- to vigorous-intensity" 寫成 "moderate-to-vigorous physical activity"。
- 確定性的說明（正文）：
  > "The adult guidelines include strong recommendations based on overall moderate-certainty evidence on weekly volumes of aerobic and muscle-strengthening physical activity."
- 正文的良好實務陳述版本：
  > "For all populations, doing some physical activity is better than doing none. If individuals are not currently meeting these recommendations, doing some physical activity will bring benefits to health. Individuals should start with small amounts of physical activity and gradually increase frequency, intensity and duration over time."
- 與 2010 年版的差異：
  > "MVPA bouts of any duration now count towards these recommendations … This recommendation differs from the requirement of bouts of at least 10 min in the previous WHO 2010 guidelines."
- 久坐門檻：摘要寫 "evidence was insufficient to quantify a sedentary behaviour threshold"。
- Table 2 的分級定義：
  > Strong: "Strong recommendations communicate the message that the guideline is based on the confidence that the desirable effects of adherence to the recommendation outweigh the undesirable consequences."
  > Conditional: "Conditional recommendations are made when there is less certainty about the balance between the benefits and harms or disadvantages of implementing a recommendation, or if the recommendations might not be applicable to all the population group."

**推論與批判註記**
- 措辭會漂移。Bull 摘要寫 "All adults should undertake 150–300 min of moderate-intensity, or 75–150 min of vigorous-intensity physical activity…, per week"，把兩條建議合併成一句；結論又寫 "should aim to achieve at least 150 min…"，與原指引的區間式「150–300」不同。**資料集應以 WHO 原文為準。**
- 義務語態有分層："should"（Strong）、"may increase"（Conditional）、"should aim to"（久坐條，雖然是 Strong）。
- 每組建議前都有效益陳述（"confers benefits"、"are associated with"），屬於風險與效益資訊，不是指令。

---

### 項目 15：Canada's Guidance on Alcohol and Health: Final Report（CCSA，2023 年 1 月）【優先】

**來源**：Paradis, C., Butt, P., Shield, K., Poole, N., Wells, S., Naimi, T., Sherk, A., & the Low-Risk Alcohol Drinking Guidelines Scientific Expert Panels. (2023). *Canada's Guidance on Alcohol and Health: Final Report*. Ottawa, Ont.: Canadian Centre on Substance Use and Addiction. ISBN 978-1-77871-046-9。版權為「© Canadian Centre on Substance Use and Addiction, 2023」，再利用條款未查核。封面標「January 2023」。[CCSA 官方 PDF](https://www.ccsa.ca/sites/default/files/2023-01/CCSA_Canadas_Guidance_on_Alcohol_and_Health_Final_Report_en.pdf)，取得方式 M1，**V1**。
**版本警示**：PDF 注 2 寫 "The version of this document previously published contained an error that has been corrected in the current version"（指癌症死亡人數），可知發布後曾修訂。

**要點**：核心文字是「建議考慮減量」加上四項以事實陳述呈現的風險資訊（a–d），**沒有建議強度分級**。公眾版圖卡的語氣較指令化，例如「make sure you don't exceed 2 drinks on any day」。

#### 15a 指引本文（Technical Summary，p. 6）
> "To reduce the risk of harm from alcohol, it is recommended that people living in Canada consider reducing their alcohol use.
> The reasons to do so derive from the following facts:
> a. There is a continuum of risk associated with weekly alcohol consumption where the risk of harm from alcohol is:
> • Low for individuals who consume 2 standard drinks or less per week;
> • Moderate for those who consume between 3 and 6 standard drinks per week; and
> • Increasingly high for those who consume 7 standard drinks or more per week.
> b. Consuming more than 2 standard drinks per drinking occasion is associated with an increased risk of harms to self and others, including injuries and violence.
> c. When pregnant or trying to get pregnant, there is no known safe amount of alcohol use.
> d. When breastfeeding, not drinking alcohol is safest."

同頁另有一句「less is better」式的原文：
> "Taken together, overwhelming evidence confirms that when it comes to drinking alcohol, less consumption means less risk of harm from alcohol."

#### 15b 連續體的補充與減量訊息（pp. 7–8）
> "…a clear continuum of risk whereby the risk for those who consume 2 standard drinks or less per week is low, it is moderate for those who consume between 3 and 6 standard drinks per week, and it is increasingly high for those who consume above 6 standard drinks per week, with increasing risk conferred by every additional drink." (pp. 7–8)
> "People should not start to use alcohol or increase their alcohol use for health benefits. Any reduction in alcohol use is beneficial. This applies even for those who are unable or unwilling to reduce their risk to low or moderate levels." (p. 8)

門檻依據（p. 7）：自願活動一般採「a 1 in 1,000 risk of premature death」，酒精建議過去常採「a moderate risk level, equivalent to a 1 in 100 risk of premature death」。
原則（p. 7）：
> "The guidance is based on the principle of autonomy in harm reduction and a fundamental idea behind it is that people living in Canada have a right to know."

#### 15c 標準杯定義（"Notes on a Standard Drink"，p. 4）
> "In Canada, a standard drink is 17.05 millilitres or 13.45 grams of pure alcohol, which is the equivalent of:
> • A bottle of beer (12 oz., 341 ml, 5% alcohol)
> • A bottle of cider (12 oz., 341 ml, 5% alcohol)
> • A glass of wine (5 oz., 142 ml, 12% alcohol)
> • A shot glass of spirits (1.5 oz., 43 ml, 40% alcohol)"

報告後段（約 p. 40）重複同一定義，單位寫作「17.05 ml」。p. 14 的注 3 提供國際比較：
> "Around the world, what constitutes a standard drink ranges from 8 to 20 grams of pure alcohol. In Canada, it is defined as 13.45 grams (Paula et al., 2020)."

#### 15d 單次飲酒、懷孕與哺乳、青少年、零飲酒情境（pp. 8–10）
> 單次飲酒（p. 8）："The risk of negative outcomes begins to increase with any alcohol use and consuming more than 2 standard drinks per occasion is associated with a significant increased risk of harms to self and others."
> 暴飲定義（p. 8）："Binge drinking, usually defined as consuming five or more standard drinks in one setting for men, or four or more standard drinks in one setting for women…"
> 哺乳（p. 9）："Therefore, when breastfeeding, no alcohol use is safest for the baby. Consuming a standard drink on occasion can be okay, as long as it is planned."
> 青少年（p. 10）："…recommendations related to the risks associated with weekly levels of alcohol use and alcohol use per occasion do not apply to youth under the legal drinking age. For them, the main message should be to delay alcohol use for as long as possible."
> 零飲酒情境（p. 10）："When Zero's the Limit: There are circumstances when no alcohol use is safest. For example, when: • Driving a motor vehicle; • Using machinery and tools; • Taking medicine or other drugs that interact with alcohol; • Doing any kind of dangerous physical activity; • Being responsible for the safety of others; and • Making important decisions."

#### 15e 公眾版圖卡 "Drinking less is better"
- 最終報告 p. 5 的 Public Summary 是影像，無法抽字。改抓獨立的 [PDF](https://ccsa.ca/sites/default/files/2023-05/CGAH-Drinking-Less-is-Better-en.pdf)，取得方式 M1，**V1**。PDF metadata：建立於 2022-12-22，**修改於 2025-01-21**。[介紹頁](https://ccsa.ca/canadas-guidance-alcohol-and-health-public-summary-drinking-less-better-infographic) 標示日期 January 16, 2023（M4）。
> "Research shows that no amount or kind of alcohol is good for your health. … That's why if you drink, it's better to drink less."
> 0 drinks per week［No risk］："Not drinking has benefits, such as better health, and better sleep."
> 1 to 2 standard drinks per week［Low risk］："You will likely avoid alcohol-related consequences for yourself and others."
> 3 to 6 standard drinks per week［Moderate risk］："Your risk of developing several different types of cancer, including breast and colon cancer, increases."
> 7 or more standard drinks per week［Increasingly high risk］："Your risk of heart disease or stroke increases."
> "Each additional standard drink — Radically increases the risk of these alcohol-related consequences."
> "During pregnancy, none is the only safe option."
> "Set a weekly drinking target. If you're going to drink, make sure you don't exceed 2 drinks on any day."
> "You can reduce your drinking in steps! Every drink counts: any reduction in alcohol use has benefits."

#### 15f 證據分級資訊
- 用 AMSTAR 2 與 GRADE 評估系統性綜述（§2.1.3，目錄頁碼 p. 21）：
  > "Hence, the overall quality score of most retained reviews was low but this was expected."

  建議是經「consensus」達成的（p. 18：「The main conclusions and agreement on final recommendations was reached through consensus.」）。**沒有逐條的建議強度或確定性標示。**

**推論與批判註記**
- 本文 a–d 是風險資訊。唯一的規範句「it is recommended that people … consider reducing」語氣很弱。
- 圖卡把風險區間寫成「1 to 2」並把 0 標為「No risk」，與本文的「2 or less」不同；圖卡另加了「don't exceed 2 drinks on any day」這類指令，本文 b 只陳述關聯。
- 7 杯以上這一級，本文寫「Increasingly high」，圖卡寫「Your risk of heart disease or stroke increases」。坊間流傳「increases significantly」的版本，本次**未見**。
- 舊版是 2011 年的 Low-Risk Alcohol Drinking Guidelines（LRDGs），本指引明言「intended to replace」它（p. 6）。

---

### S1 WHO 健康飲食：fact sheet、糖（2015）、鈉（2012）

#### S1a WHO Healthy diet fact sheet
- [WHO fact sheet](https://www.who.int/news-room/fact-sheets/detail/healthy-diet)，頁面日期 **26 January 2026**。取得方式 M2，**V1**。網站使用條款未查核。
> "The consumption of free sugars should be limited to less than 10% of total daily energy intake, which is equivalent to 50 g (or about 12 level teaspoons) for a person of healthy body weight consuming about 2000 calories per day. Limiting further to 5% or less of total daily energy intake may provide additional health benefits."
> "In adults, salt intake should be limited to less than 5 grams per day (2 grams per day sodium). For children the maximum amount of sodium is less and needs to be estimated based on energy intake."
> "No more than 10% of total energy intake should come from saturated fat and no more than 1% of total energy from trans fat of any type."
> "Everyone older than 10 years of age should aim for at least 400 grams of fruits and vegetables per day…"
- 頁面**沒有**建議強度或證據等級。註記：fact sheet 寫「5% or less」並以「may provide」降格語氣表述，原指引則寫「below 5%」並標 conditional。fact sheet 也新增「should be accomplished without the use of non-sugar sweeteners」與低鈉鹽替代品等新內容。

#### S1b WHO Guideline: sugars intake for adults and children（2015）
- ISBN 978 92 4 154902 8。版權為「©World Health Organization, 2015 All rights reserved」。[IRIS 10665/149782](https://iris.who.int/handle/10665/149782)，[PDF](https://iris.who.int/server/api/core/bitstreams/4be74f01-de93-4596-bbd1-02a97afb1221/content)。取得方式 M1，**V1**。
- 建議見 p. 16 "Recommendations and remarks"，executive summary 在 p. 4：
> "• WHO recommends a reduced intake of free sugars throughout the lifecourse (strong recommendation).
> • In both adults and children, WHO recommends reducing the intake of free sugars to less than 10% of total energy intake (strong recommendation).
> • WHO suggests a further reduction of the intake of free sugars to below 5% of total energy intake (conditional recommendation)."
- 證據品質（同頁）：
> "…body weight (low and moderate quality evidence) and dental caries (very low and moderate quality evidence)." "The recommendation to limit free sugars intake to less than 10% of total energy intake is based on moderate quality evidence from observational studies of dental caries." "The recommendation to further limit free sugars intake to less than 5% of total energy intake is based on very low quality evidence from ecological studies…"
- 分級定義（腳注）：
  > Strong：「"the desirable effects of adherence to the recommendation outweigh the undesirable consequences" … "the recommendation can be adopted as policy in most situations"」
  > Conditional：「…"policy-making will require substantial debate and involvement of various stakeholders"」
- 註記：WHO 以動詞區分強度，**recommends 對應 strong，suggests 對應 conditional**。

#### S1c WHO Guideline: Sodium intake for adults and children（2012，2014 年重印）
- ISBN 978 92 4 150483 6。版權為「© World Health Organization, 2012 (Reprinted, 2014) All rights reserved」。[IRIS 10665/77985](https://iris.who.int/handle/10665/77985)，[PDF](https://iris.who.int/server/api/core/bitstreams/d0f9feb5-ed78-44d1-9e06-533a93352012/content)。取得方式 M1，**V1**。建議見 p. 18。
> "• WHO recommends a reduction in sodium intake to reduce blood pressure and risk of cardiovascular disease, stroke and coronary heart disease in adults (strong recommendation). WHO recommends a reduction to <2 g/day sodium (5 g/day salt) in adults (strong recommendation).
> • WHO recommends a reduction in sodium intake to control blood pressure in children (strong recommendation). The recommended maximum level of intake of 2 g/day sodium in adults should be adjusted downward based on the energy requirements of children relative to those of adults."
- 證據品質（Annex 8，p. 37）：
> "High-quality evidence that decreasing sodium is beneficial for blood pressure in adults." "Moderate-quality evidence that reduced sodium is beneficial for controlling blood pressure in children." "High and moderate-quality evidence that consuming <2 g sodium/day compared with consuming ≥2 g sodium/day is beneficial for reducing blood pressure and risk of cardiovascular disease, stroke and coronary heart disease in adults."
- 正文附註：死亡率與心血管結局的證據「was of lower quality」。Strong 的定義（腳注 1）："A strong recommendation is one for which the guideline development group is confident that the desirable effects of adherence outweigh the undesirable effects."

---

### S2 WHO/Europe 2023 新聞稿與 Anderson 等 2023（Lancet Public Health）

#### S2a WHO/Europe 新聞稿
- 標題 "No level of alcohol consumption is safe for our health"，日期 **4 January 2023**。[WHO/Europe](https://www.who.int/europe/news/item/04-01-2023-no-level-of-alcohol-consumption-is-safe-for-our-health)，取得方式 M2，**V1**。
> "The risks and harms associated with drinking alcohol have been systematically evaluated over the years and are well documented. The World Health Organization has now published a statement in The Lancet Public Health: when it comes to alcohol consumption, there is no safe amount that does not affect health."
> "The new WHO statement clarifies: currently available evidence cannot indicate the existence of a threshold at which the carcinogenic effects of alcohol "switch on" and start to manifest in the human body."
> "We cannot talk about a so-called safe level of alcohol use. It doesn't matter how much you drink – the risk to the drinker's health starts from the first drop of any alcoholic beverage. The only thing that we can say for sure is that the more you drink, the more harmful it is – or, in other words, the less you drink, the safer it is," explains Dr Carina Ferreira-Borges, acting Unit Lead for Noncommunicable Disease Management and Regional Advisor for Alcohol…
- **頁面附有更正**："A paragraph in this article was amended on 17 September 2026 to correct the description of alcohol consumption levels associated with alcohol-attributable cancers in the WHO European Region and prevent misinterpretation of the underlying findings, particularly given that definitions of drinking levels vary across studies and settings." 現行段落寫的是 "around half of all alcohol-attributable cancers in the WHO European Region occur among people whose alcohol consumption does not meet the definition of heavy drinking"。修訂前的措辭本次未見。

#### S2b Anderson 等 2023
- Anderson BO, Berdzuli N, Ilbawi A, Kestel D, Kluge HP, Krech R, Mikkelsen B, Neufeld M, Poznyak V, Rekve D, Slama S, Tello J, Ferreira-Borges C. Health and cancer risks associated with low levels of alcohol consumption. *Lancet Public Health* 2023;8(1):e6–e7. doi:[10.1016/S2468-2667(22)00317-6](https://doi.org/10.1016/S2468-2667(22)00317-6)；[PMC9831798](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831798/)。© 2023 World Health Organization，授權為 **CC BY-NC-ND**。取得方式 M3，**V1**。
> "Evidence does not indicate the existence of a particular threshold at which the carcinogenic effects of alcohol start to manifest in the human body. As such, no safe amount of alcohol consumption for cancers and health can be established. Alcohol consumers should be objectively informed about the risks of cancer and other health conditions associated with alcohol consumption."
> 免責聲明："The authors alone are responsible for the views expressed here and these do not necessarily represent the decisions or the stated policy of WHO."
> EU 數據："In the EU, light to moderate alcohol consumption (<20 g of pure alcohol per day…) was associated with almost 23 000 new cancer cases in 2017, accounting for 13·3% of all alcohol-attributable cancers…"

**批判註記**
- 新聞稿把這篇稱為「WHO statement」，但文章本身聲明不必然代表 WHO 政策。
- 標題「No level … is safe」是本體式的強主張；評論本文是知識論式的「no safe amount … can be established」（無法證明存在閾值）。兩者強度不同。
- 新聞稿「around half」所指的是「非重度飲酒者」，評論的 13.3% 所指的是「<20 g/日」。兩者定義不同，不可直接比較；2026 年那次更正正是為了這個問題。

---

### S3 UK Chief Medical Officers' Low Risk Drinking Guidelines（2016 年 8 月）

- 書目：*UK Chief Medical Officers' Low Risk Drinking Guidelines*, August 2016，11 頁，© Crown copyright 2016。文件內沒有看到 OGL 聲明，再利用條款未查核。[gov.uk PDF](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/545937/UK_CMOs__report.pdf)，取得方式 M1，**V1**。生效日期依 para 6："The new guidelines took effect from 8 January 2016"，之後諮詢至 2016-04-01。
- 每週準則（p. 4，對男女相同）：
> "The Chief Medical Officers' guideline for both men and women is that:
> • To keep health risks from alcohol to a low level it is safest not to drink more than 14 units a week on a regular basis.
> • If you regularly drink as much as 14 units per week, it is best to spread your drinking evenly over 3 or more days. If you have one or two heavy drinking episodes a week, you increase your risks of death from long term illness and from accidents and injuries.
> • The risk of developing a range of health problems (including cancers of the mouth, throat and breast) increases the more you drink on a regular basis.
> • If you wish to cut down the amount you drink, a good way to help achieve this is to have several drink-free days each week."
- 其他原文：
> para 20（p. 5）："…there is no level of regular drinking that can be considered as completely safe in relation to some cancers."
> 單次飲酒（p. 6）："…to keep their short term health risks from single occasion drinking episodes to a low level is to reduce them by: • limiting the total amount of alcohol you drink on any single occasion • drinking more slowly, drinking with food, and alternating with water • planning ahead to avoid problems…"
> para 26（p. 7）：專家"did not advise on a specific number of units for single occasion drinking"
> 懷孕（p. 8）："If you are pregnant or think you could become pregnant, the safest approach is not to drink alcohol at all, to keep risks to your baby to a minimum."
> 原則（para 8）："It is for individuals to make their own judgements as to the risks they are willing to accept when they drink alcohol…"
- 義務語態：用「it is safest not to」與「it is best to」，屬於風險框架，沒有分級。
- **文件內沒有「1 unit」的定義**（未見 8 g 或 10 ml），見 §4。

---

### S4 AASM/SRS 2015 成人睡眠時數共識（Watson 等）

- 書目：Watson NF, Badr MS, Belenky G, Bliwise DL, Buxton OM, Buysse D, Dinges DF, Gangwisch J, Grandner MA, Kushida C, Malhotra RK, Martin JL, Patel SR, Quan SF, Tasali E. Recommended amount of sleep for a healthy adult: a joint consensus statement of the American Academy of Sleep Medicine and Sleep Research Society. *J Clin Sleep Med* 2015;11(6):591–592. doi:10.5664/jcsm.4758；[PMC4442216](https://pmc.ncbi.nlm.nih.gov/articles/PMC4442216/)。版權為「© 2015 American Academy of Sleep Medicine」，PMC copyright notice，**不是開放授權**。取得方式 M2，**V1**。
- 文中注明它先刊於 *SLEEP* 38(6)（"Sleep. 2015;38:843–4"），屬雙重刊登。方法學全文為 JCSM 11(8):931–952（[Europe PMC 紀錄](https://europepmc.org/article/MED/26235159)，V2）。
> "Adults should sleep 7 or more hours per night on a regular basis to promote optimal health. Sleeping less than 7 hours per night on a regular basis is associated with adverse health outcomes, including weight gain and obesity, diabetes, hypertension, heart disease and stroke, depression, and increased risk of death. … Sleeping more than 9 hours per night on a regular basis may be appropriate for young adults, individuals recovering from sleep debt, and individuals with illnesses. For others, it is uncertain whether sleeping more than 9 hours per night is associated with health risk. People concerned they are sleeping too little or too much should consult their healthcare provider."
- 方法：15 名專家，"modified RAND Appropriateness Method"，"further guided by the Oxford grading system"。適用對象為「adults aged 18 to 60 years」。**沒有強度標籤**，屬共識聲明。
- 註記：「≥7 小時」是 should；「>9 小時」用 may 與 uncertain 雙重避險。

---

### S5 IDF-DAR《Diabetes and Ramadan: Practical Guidelines 2021》

- 書目：Hassanein M, Afandi B, Yakoob Ahmedani M, et al. Diabetes and Ramadan: Practical guidelines 2021. *Diabetes Res Clin Pract* 2022;185:109185. doi:[10.1016/j.diabres.2021.109185](https://doi.org/10.1016/j.diabres.2021.109185)；PMID 35016991；Europe PMC 首次發表日期 2022-01-08。只取得 [Europe PMC 摘要](https://europepmc.org/article/MED/35016991)，**V2**。IDF 頁面（[idf.org](https://idf.org/about-diabetes/resources/diabetes-and-ramadan-practical-guidelines-2021/)）無限轉址，**全文未取得**。
- 摘要逐字（宗教豁免與醫療建議的關係）：
> "Fasting during Ramadan is one of the five pillars of Islam and is obligatory for all healthy Muslims from the age of puberty. Though individuals with some illness and serious medical conditions, including some people with diabetes, can be exempted from fasting, many will fast anyway. It is of paramount importance that people with diabetes that fast are given the appropriate guidance and receive proper care. … to provide real-world recommendations to health professionals and the people with diabetes who choose to fast."
- 次級來源 NHS Greater Glasgow & Clyde 臨床指引《Diabetes, Management of Diabetes Mellitus During Ramadan》（Version 4，2022-02-19 核准，[PDF](https://www.nhsggc.org.uk/media/271477/ramadan-amended-v3.pdf)，M1，對該文件是 V1）：
> "As of 2021, in an attempt to simplify risk and make it more patient-centric, the latest IDF-DAR guidance has moved away from a more prescriptive risk quantification approach to a risk scoring system. They have abolished the very high risk category. Whilst the new scoring system is welcomed, it is not evidence based or validated and has significant limitations…"
- 2021 年計分表在該文件中是影像（附錄 1–2，「Reproduced with permission from the IDF」），**無法抽字**。附錄 3 是舊版（2016/2017 年型）分層表，經 NHSGGC 改編，欄名為「Risk category and Religious Opinion of Fasting」：
> "Category 1: very high risk — Advise MUST NOT fast"；"Category 2: high risk — Advise should NOT fast"；"Category 3: moderate/low risk — Decision to not fast based on discretion of medical opinion and ability of the individual to tolerate fast"
> 注 a："In all categories, people with diabetes should be advised to follow medical opinion due to probability of harm. The decision to fast is a personal decision for the person with diabetes, who should be supported to achieve best possible outcomes."
- NHSGGC 自撰的宗教說明（不是 IDF-DAR 原文）：
> "Islam permits, and indeed supports, those with appropriate ailments to terminate the fast or be exempted from fasting…"
- **批判註記**：醫療風險分級與宗教義務的豁免，是以「醫療意見加上個人決定」連結的。舊表把宗教意見（MUST NOT／should NOT）直接寫進風險分級欄位。2021 年改為計分制並取消「very high risk」一級。分數切點未驗證，見 §4。

---

### S6 WHO「My 5 Moments for Hand Hygiene」（2009）與洗手時間

- 書目：*WHO guidelines on hand hygiene in health care*. Geneva: WHO; 2009。ISBN 978 92 4 159790 6。版權為「© World Health Organization 2009 All rights reserved」。[IRIS 10665/44102](https://iris.who.int/handle/10665/44102)，[PDF](https://iris.who.int/server/api/core/bitstreams/b7cdc469-d662-4958-adfd-949a750e5ad9/content)。取得方式 M1，**V1**。
- 五時刻（Part I §21.4，Table I.21.4）："1. Before touching a patient"；"2. Before clean/aseptic procedure"；"3. After body fluid exposure risk"；"4. After touching a patient"；"5. After touching patient surroundings"。
- 對應的共識建議（Part II §1.D），含證據等級：
> "D. Perform hand hygiene: a. before and after touching the patient (IB); b. before handling an invasive device for patient care, regardless of whether or not gloves are used (IB); c. after contact with body fluids or excretions, mucous membranes, non-intact skin, or wound dressings (IA); d. if moving from a contaminated body site to another body site during care of the same patient (IB); e. after contact with inanimate surfaces and objects (including medical equipment) in the immediate vicinity of the patient (IB); f. after removing sterile (II) or non-sterile gloves (IB)."
- 等級定義：
> "Category IA. Strongly recommended for implementation and strongly supported by well-designed experimental, clinical, or epidemiological studies"；"Category IB. Strongly recommended for implementation and supported by some experimental, clinical, or epidemiological studies and a strong theoretical rationale."；"Category IC. Required for implementation, as mandated by federal and/or state regulation or standard."；"Category II. Suggested for implementation and supported by suggestive clinical or epidemiological studies or a theoretical rationale or a consensus by a panel of experts."
- 時間：Figure II.1「How to handrub … Duration of the entire procedure: 20-30 seconds」（p. 155）；Figure II.2「How to handwash … Duration of the entire procedure: 40-60 seconds」（p. 156）。
- 註記：40–60 秒指**整個程序**（含沾濕、沖洗、擦乾），對象是醫療照護情境。這與社區衛教常見的「至少搓洗 20 秒」不同，後者本次未驗證。五時刻模型源自瑞士全國運動，據文件"widely adopted in more than 400 hospitals worldwide in 2006–2008"。

---

### S7 Kant 1797〈On a Supposed Right to Tell Lies from Benevolent Motives〉（T. K. Abbott 譯）

- 文本：Online Library of Liberty《Kant's Critique of Practical Reason and Other Works on the Theory of Ethics》Appendix I 的 PDF，存放在 [UBC 課程網站](https://blogs.ubc.ca/phil230/files/2014/08/Online-Library-of-Liberty-Kant%E2%80%99s-Critique-of-Practical-Reason-and-Other-Works-on-the-Theory-of-Ethics-Portable-Library-of-Liberty-Kant_0212_EBk_v6.0-OnSupposedRightToLie.pdf)。取得方式 M1，**V1**。PDF 內沒有版次或年份。德文原題與首刊（*Über ein vermeintes Recht aus Menschenliebe zu lügen*，*Berlinische Blätter* 1797）只有 V3 來源。
- 授權：Abbott 譯本屬 19 世紀出版物，**推定**為公有領域，但 OLL 條款未查核。
- 逐字引文。OLL 抽字中有「by,a,lie」這類逗號錯字，已還原為空格：
> "For instance, if you have by a lie hindered a man who is even now planning a murder, you are legally responsible for all the consequences. But if you have strictly adhered to the truth, public justice can find no fault with you, be the unforeseen consequence what it may. … Whoever then tells a lie, however good his intentions may be, must answer for the consequences of it, even before the civil tribunal, and must pay the penalty for them, however unforeseen they may have been; because truthfulness is a duty that must be regarded as the basis of all duties founded on contract, the laws of which would be rendered uncertain and useless if even the least exception to them were admitted.
> To be truthful (honest) in all declarations is therefore a sacred unconditional command of reason, and not to be limited by any expediency."
- 情境來源（Kant 所引的 Constant）：
  > "…to tell a falsehood to a murderer who asked us whether our friend, of whom he was in pursuit, had not taken refuge in our house, would be a crime."
- 註記：義務語態是「sacred unconditional command」，同文另有「the duty of veracity, which is quite unconditional」，明確排除例外。

---

### S8 Singer 1972〈Famine, Affluence, and Morality〉

- 原文**未取得**：utilitarian.net 網域已停放，JSTOR 與 PhilPapers 無法存取，WebSearch 額度用盡。
- 次級轉引：[Wikipedia](https://en.wikipedia.org/wiki/Famine,_Affluence,_and_Morality)（以 M2 取得 wikitext，對 Wikipedia 本身是 V1，對原文是次級）標註 p. 231：
> "If it is in our power to prevent something bad from happening, without thereby sacrificing anything of comparable moral importance, then we ought, morally, to do it".
- 書目（依 Wikipedia 引用格式，對原刊屬 V3）：*Philosophy & Public Affairs* 1(3):229–243, Spring 1972, JSTOR 2265052。
- **注意**：Wikipedia 版本有「then」，常見引文沒有。是否為轉引誤差無法確認。**中版（"very bad" / "morally significant"）本次未取得**，見 §4。

---

### S9 Giving What We Can 10% Pledge

- 誓詞頁 [givingwhatwecan.org/pledge/leaf](https://www.givingwhatwecan.org/pledge/leaf)，取得方式 M2 讀 HTML 原始字串（M4 先取得，再以 M2 核對），**V1**：
> "I recognise that I can use part of my income to do a significant amount of good. Since I can live well enough on a smaller income, I pledge that from [commencement date] and for the rest of my life or until the day I retire, I shall give at least 10% of what I earn to whichever organisations can most effectively use it to improve the lives of others. I make this pledge freely, openly, and sincerely."

  ［commencement date］在 HTML 中是一個空白遮罩欄位，表單另行收集（"Commencement date (defaults to today)"，M4）。
- [主頁](https://www.givingwhatwecan.org/pledge)（M2）："Give a minimum of 10% of your income, until you retire." "You can also pledge a % of wealth (suggested at 2.5%)"。誓詞源自 2009 年，原名 "Giving What We Can Pledge"。抓取當日顯示 11,476 名 pledgers，來自 122 國。
- 註記：誓詞是自願的公開承諾，網站另有 FAQ「Is a giving pledge legally binding?」（未讀）。歷史版本措辭未查證。

---

### S10 WMA《Declaration of Geneva》（2017）與《International Code of Medical Ethics》（2022）

#### S10a Declaration of Geneva
- 1948 年採納，**2017 年 10 月 Chicago 第 68 屆 WMA General Assembly 修訂**，頁面標「14th October 2017」。[WMA](https://www.wma.net/policies-post/wma-declaration-of-geneva/)，取得方式 M2，**V1**。網站頁尾為「© 2026 World Medical Association」。
> "AS A MEMBER OF THE MEDICAL PROFESSION: … I WILL RESPECT the autonomy and dignity of my patient; … I WILL RESPECT the secrets that are confided in me, even after the patient has died; I WILL PRACTISE my profession with conscience and dignity and in accordance with good medical practice; … I MAKE THESE PROMISES solemnly, freely, and upon my honour."
- 註記：**通篇沒有明文提到 honesty、truthfulness 或 informed consent**，最接近的是「autonomy」。採第一人稱誓詞形式（I WILL）。

#### S10b International Code of Medical Ethics
- 1949 年採納，**2022 年 10 月 Berlin 第 73 屆 WMA General Assembly 修訂**。[WMA](https://www.wma.net/policies-post/wma-international-code-of-medical-ethics/)，取得方式 M2，**V1**。版權為「©2022 World Medical Association. All Rights Reserved. All intellectual property rights in the International Code of Medical Ethics are vested in the World Medical Association.」
- 與誠實相關的條文：
> 4. "The physician must practise with conscience, honesty, integrity, and accountability, while always exercising independent professional judgement and maintaining the highest standards of professional conduct."
> 24. "…ensure that all information used by the physician in advertising and marketing is factual and not misleading."
> 35. "…should ensure that their own statements are scientifically accurate and understandable. Physicians must indicate if their own opinions are contrary to evidence-based scientific information."
- 與知情同意相關的條文：
> 13. "…The physician must respect the patient's right to freely accept or refuse care in keeping with the patient's values and preferences."
> 15. "The physician must respect the patient's right to be informed in every phase of the care process. The physician must obtain the patient's voluntary informed consent prior to any medical care provided, ensuring that the patient receives and understands the information needed to make an independent, informed decision about the proposed care. The physician must respect the patient's decision to withhold or withdraw consent at any time and for any reason."
> 17. "In emergencies, where the patient is not able to participate in decision making and no representative is readily available, the physician may initiate an intervention without prior informed consent in the best interests of the patient…"
- 註記：法典本身規定了語態的用法（"must" 與 "should" 有別，前言寫 "should be read as a whole"）。沒有獨立的「truth-telling」條。

---

### S11 Dietary Guidelines for Americans：2026 年底的現行版本

- **現行版本為 2025–2030 年版**。[dietaryguidelines.gov](https://www.dietaryguidelines.gov/) 首頁連到 [cdn.realfood.gov/DGA.pdf](https://cdn.realfood.gov/DGA.pdf)。PDF 標題 "Dietary Guidelines for Americans, 2025–2030"，共 10 頁，**metadata 建立日期 2026-01-07**。取得方式 M1，**V1**。2026-01-07 由 HHS 與 USDA 發布一事，只有新聞摘要佐證（V3）。授權未查核；聯邦政府著作通常屬公有領域，此為推論。
- 主要量化限值（逐字）：
> 飽和脂肪："In general, saturated fat consumption should not exceed 10% of total daily calories."
> 添加糖："While no amount of added sugars or non-nutritive sweeteners is recommended or considered part of a healthy or nutritious diet, one meal should contain no more than 10 grams of added sugars."
> 零食："…grain snacks (e.g., crackers) should not exceed 5 grams of added sugar per ¾ ounce whole-grain equivalent, and dairy snacks (e.g., yogurt) should not exceed 2.5 grams of added sugar per ⅔ cup equivalent."
> 鈉："The general population, ages 14 and above, should consume less than 2,300 mg per day of sodium." 兒童分為 1–3 歲 <1,200 mg、4–8 歲 <1,500 mg、9–13 歲 <1,800 mg。
> 酒精："Consume less alcohol for better overall health." "People who should completely avoid alcohol include pregnant women, people who are recovering from alcohol use disorder or are unable to control the amount they drink, and people taking medications or with medical conditions that can interact with alcohol."
- 註記：在這份 10 頁 PDF 中**找不到「添加糖 <10% 熱量」**，只有「每餐 ≤10 g」與「no amount … recommended」。酒精也**沒有數字上限**。WebSearch 摘要（V3，ACC 文章）聲稱有「<10% of daily calories」，與本次 V1 結果不符，可能出自配套的科學報告，待查。2020–2025 年版的數值本次未查證。

---

## 3. 跨國健康指引比較研究（方法、發現、可借用之處、限制）

### 3.1 FAO 食物導向膳食指南（FBDG）資料庫
- FAO 頁面（[FAO regions](https://www.fao.org/nutrition/education/food-dietary-guidelines/regions/en/)，M2，V1）：
  > "Worldwide more than 100 countries have developed or are currently developing food-based dietary guidelines, with many revised at least once."
- 其他計數（皆 V3，來自搜尋摘要）：2016 年 FAO/FCRN 報告稱 215 國中有 83 國有官方 FBDG；2024 年一項份量研究取用了 96 國的 FBDG。**計數因年份與「已發布」或「發展中」的定義而異。**

### 3.2 Herforth 等 2019〈A Global Review of Food-Based Dietary Guidelines〉
- 書目：*Adv Nutr* 10(4):590–605。doi:10.1093/advances/nmy130。[PMC6628851](https://pmc.ncbi.nlm.nih.gov/articles/PMC6628851/)，授權 CC BY 4.0，取得方式 M3 全文，**V1**。文章曾經更正（"See Adv Nutr. 2019 Jul 15;10(4):730"）。
- **方法**：
  - 資料來自 FAO 資料庫的國家頁面，「information was extracted from the webpages in September, 2017, and updated in July, 2018」。
  - 「Verbatim key messages were organized by food groups」；同時談兩個食物組的訊息會交叉歸類。
  - 「Messages were classified as qualitative or quantitative: quantitative messages stated specific guidance on the quantity (grams, servings) and/or frequency…」
  - 以 WHO Healthy Diet Fact Sheet 為對照基準。
- **範圍**："FBDG are currently available for 90 countries globally: 7 in Africa, 17 in Asia and the Pacific, 33 in Europe, 27 in Latin America and the Caribbean, 4 in the Near East, and 2 in North America. The year of publication of current versions ranges from 1986 to 2017 (mean 2009)."
- **發現**：
  - "Some guidance appears nearly universally across countries: … to limit sugar, fat, and salt. Guidelines on dairy, red meat, fats and oils, and nuts are more variable."
  - 鹽：「only 8 countries have a quantitative message about salt intake limits consistent with the WHO ceiling of 5 g/d」。
  - 糖：「only 1 country (the United States) includes a quantitative message on limiting sugar」。
  - 蔬果：「One-third of countries recommend either 5 servings or more per day, or 400 g/d」。
  - 單位問題：「note that the meaning of a "serving" is not always well defined」，而且食物分類「wide variability」，豆類、堅果與動物性食物尤其如此。
- **自述限制**：沒有分析特定族群；沒有審視證據基礎；沒有閱讀「detailed guidance documents, many of which are only available in national languages」。

### 3.3 Kalinowski & Humphreys 2016（Addiction）
- 書目：*Addiction* 111(7):1293–1298。doi:10.1111/add.13341。PMID 27073140。只讀到 [Europe PMC 摘要](https://europepmc.org/article/MED/27073140)，**V2**。
- **方法**："A pool of 75 countries … was created using World Health Organization (WHO) information and the authors' own judgement. Structured internet searches … were supplemented by efforts to contact government agencies directly and to consult with alcohol experts in the country."
- **發現**："Among the 37 that were so identified, the modal standard drink size was 10 g pure ethanol, but variation was wide (8-20 g). Significant variability was also evident for low-risk drinking guidelines, ranging from 10-42 g per day for women and 10-56 g per day for men to 98-140 g per week for women and 150-280 g per week for men."
- 與一手來源對照：CCSA 2023 的注 3 同樣指出「8 to 20 grams」（V1，見 15c）。

### 3.4 身體活動指引的跨國比較
- Parrish 等 2020，*IJBNPA* 17:16，doi:10.1186/s12966-020-0914-2（[PMC7011603](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7011603/)；只讀摘要，**V2**）：
  - 範圍與方法：兒童與青少年 5–18 歲；PROSPERO 註冊、PRISMA 報告；灰色文獻搜尋加國際專家諮詢；以 **AGREE II** 評品質。
  - 發現："50 national or international guidelines"、"Nineteen countries and the European Union adopted the WHO guidelines"、"Guidelines varied in relation to date of release (2008 to 2019), targeted age group, and guideline wording regarding: type, amount, duration, intensity, frequency and total amount of physical activity"、品質分數為「25.8 to 95.3%」。
- Kahlmeier 等 2015，*BMC Public Health* 15:133，doi:10.1186/s12889-015-1412-3（PMC4404650；只讀摘要，**V2**）：
  - 資料：WHO 歐洲區 37 國，資訊收至 2012 年夏；"Sixteen countries did not have national recommendations while 21 countries did."
  - 發現："For adults, most countries still follow the 1995 United States recommendations of "at least 30 minutes on 5 days a week". Three countries were fully in line with the WHO recommendations."
- Bull 等 2020（V1）：2020 年建議「remain largely unchanged from 2010 and are consistent with other recently developed physical activity guidelines from several countries」。
- **成人指引的全球系統性比較**：本次沒有找到 2020 年後的研究。搜尋額度用盡，屬缺口。

### 3.5 可借用之處（給資料集設計的方法先例）
1. **單位正規化**：
   - 酒精換算為每週純酒精克數，並標註原單位：CCSA 一杯 13.45 g；國際範圍 8–20 g；UK 的「unit」本次未驗證克數。
   - 身體活動換算為每週分鐘數，加上強度類別；2020 年起取消 10 分鐘 bout 的要求。
   - 飲食用三種單位：熱量百分比、每日克數、份數；份數的定義常常不明確。
2. **閾值的語意類型**要分開記錄：上限、目標、區間、風險分區，以及每次、每日、每週等時間單位。CCSA 是「風險連續體」，UK 是「上限加分散天數」，WHO 身體活動是「區間加加碼」。
3. **規範強度的對應**：
   - WHO 以 recommends 對 strong、suggests 對 conditional，另標 GRADE 確定性；
   - WHO 手部衛生用 IA/IB/IC/II；
   - AASM 是共識法（RAND/UAM 加 Oxford grading），沒有強度標籤；
   - CCSA 與 UK 是風險資訊加上弱建議；
   - 良好實務陳述明言不分級；
   - WMA 自訂 must 與 should 的區別。
   建議資料集同時保存「原文動詞」與「來源自訂的分級」，不要只保存其中一種。
4. **Herforth 式流程**：先逐字擷取 key messages，再依主題歸類，然後區分質性與量化，最後與國際基準（WHO）比對。這可直接借用到宗教與世俗規範的比對。
5. **品質評估**：AGREE II 已用於身體活動指引（Parrish）與加拿大舊版酒精指引。依 CCSA，PHAC 給 2011 年 LRDGs 的整體分數是 60.7%。
6. **版本控管**：本次發現 WHO/Europe 新聞稿在 2026-09-17 修訂、CCSA 報告有更正注、CCSA 圖卡 PDF 在 2025 年修改。每筆資料都應記錄抓取日期與版本。

### 3.6 限制
- 既有比較多屬描述性。FAO 頁面由各國自行提供，以英文 key messages 為主。Kalinowski 依賴網路搜尋與聯繫，可能遺漏。
- 資料時間落差大：Kahlmeier 的資料截至 2012 年，Herforth 截至 2018 年。
- 既有研究都**沒有系統分析義務語態或證據分級**。Herforth 只分質性與量化。
- 「serving」「standard drink」「moderate drinking」的定義各國不同，跨國數值比較必須附上定義。

---

## 4. 未能驗證的線索

1. **Gert 2004/2005 年「道德態度」完整句式**：常見轉述為「Everyone is always to obey the rule except when an impartial rational person can advocate that violating it be publicly allowed. Anyone who violates the rule when an impartial rational person cannot advocate that such a violation be publicly allowed may be punished.」本次**沒有取得原書或可靠逐字來源**。精確字串搜尋只得到課程講義與論文的轉述（V3），因此不得作為引文。2005 年修訂版的頁碼也未知。
2. **Gert 的欺騙案例**：WebSearch 摘要（V3）稱 Gert 以「deceiving a hired killer in order to save an innocent person's life」為所有公正理性人都會贊成違規的例子，可與 Kant（S7）對照。未讀原文。
3. **Singer 中版原則**：常見措辭為「if it is in our power to prevent something very bad from happening, without thereby sacrificing anything morally significant, we ought, morally, to do it」。這是**研究者背景知識，未查證**。強版是否有「then」也待對照原刊 p. 231。
4. **IDF-DAR 2021 計分切點與各級建議用語**：WebSearch 摘要（V3）稱總分 0–3 為低風險、3.5–6 為中風險、>6 為高風險；研究者背景知識（未查證）中，各級措辭類似「fasting is probably safe / safety uncertain / probably unsafe」。另有 V3 摘要稱計分表腳注為「pregnant and breastfeeding women have the right to not fast」。**以上都需要對照 IDF 原 PDF**（官網轉址失敗）。
5. **UK「1 unit」定義**（8 g 或 10 ml 純酒精）：CMO 2016 文件內沒有，本次未查證。
6. **DGA 2025–2030「添加糖 <10% 熱量」**：只見於 V3 摘要，與本次 V1 的 PDF 不符。2020–2025 年版的酒精上限（男性 2 杯、女性 1 杯）與添加糖 <10% 屬背景知識，未查證。
7. **CCSA 圖卡舊版**：是否曾寫「increases significantly」未查證。最終報告 p. 5 的影像版文字無法抽取比對。
8. **WHO/Europe 新聞稿 2026-09-17 修訂前的段落原文**：未取得。
9. **社區洗手「至少 20 秒」**（例如 CDC 或 WHO 的公眾版建議）：未查證。
10. **Kant Abbott 譯本的版次與年份**（OLL 底本）：PDF 中沒有，未查證。
11. **Kalinowski & Humphreys、Parrish、Kahlmeier**：只讀摘要。各國明細表（例如各國每日或每週克數）未讀。
12. **2020 年後成人身體活動指引的跨國系統性比較**：沒有找到。本輪 WebSearch 額度已用盡；若需要，可在後續請求中續查。

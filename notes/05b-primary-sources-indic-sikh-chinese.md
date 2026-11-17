# 05b 原典與詮釋來源：印度系（佛教、瑜伽／印度教、耆那教）、錫克教、中國（儒、道）

- 檢索日期：2026-11-17（所有 URL 皆於當日存取）。
- 證據等級：**V1**＝實際取得全文或相關段落；**V2**＝只讀到官方摘要／出版社／目錄（catalog）頁；**V3**＝僅見搜尋結果摘要（機器生成，可能有誤）。
- 取得方法標記：〔API raw〕＝curl 取得 API 原始 JSON 並直接輸出；〔raw 檔〕＝curl 取得原始 HTML／XML／wikitext／OCR 文字檔後 grep；〔PDF 影像直讀〕＝官方 PDF 無文字層，以讀圖方式逐字轉錄（轉錄者為本研究者，可能有極少量抄寫誤差）；〔WebFetch 摘要〕＝經小模型摘要，可能非逐字。
- 層次標記（供資料集區分原文與詮釋）：**L0**＝規範本文；**L0.5**＝與本文同一正典層的字義分析（如律藏經分別 Vibhaṅga）；**L1**＝傳統註釋；**L2**＝現代學術或教內詮釋；**T**＝譯文。
- 引文中的「…」為本筆記刪節；「[sic]」表示原文如此。

---

## 1. 摘要

本筆記為七項優先規範及補充項目蒐集可逐字引用的原文、具名譯文與註釋來源，並盤點數位來源。佛教第一戒（含兩部義註的殺生五支）、Pācittiya 37（巴利、Brahmali 譯、Thanissaro《BMC》）、瑜伽經 2.30–2.32（梵文含 Bhāṣya、Woods 1914）、錫克《Rehat Maryada》（SGPC 官方英文 PDF）、論語 1.6／2.7（朱熹集注、Legge 譯）、《太上感應篇》與《太微仙君功過格》均已取得原始文字（V1）。諦義證得經已取得梵文與兩種英譯（白衣派 7.8／天衣派 7.13），但 Tatia 1994 譯文未取得。Brokaw 1991 僅有出版社頁（V2）。ctext API 需授權；SGPC PDF 無文字層；多處異讀已標註。

---

## 2. 逐條原文

### 項目 6｜佛教第一戒（pāṇātipātā veramaṇī sikkhāpadaṃ samādiyāmi）

#### Takeaway
第一人稱受持句型「…veramaṇī sikkhāpadaṃ samādiyāmi」的正典出處是 Khuddakapāṭha 2（十學處）。AN 諸經中的在家五戒則以第三人稱描述語「pāṇātipātā paṭivirato hoti」出現。殺生「五支」的確切措辭（pāṇo, pāṇasaññitā, vadhakacittaṃ, upakkamo, tena maraṇaṃ）出自《Papañcasūdanī》（中部義註，MN 9 註）。《Khuddakapāṭha-aṭṭhakathā》則以「pañca aṅgāni」另一措辭列出同樣五項（皆 V1）。

#### 6-A 正典出處（L0，原文＋具名譯文）

**(1) Khuddakapāṭha 2《Dasasikkhāpada》（十學處）**：全文十條，同時滿足補充項目「Kp 2 十學處」。
- URL：[SuttaCentral kp2（Sujato）](https://suttacentral.net/kp2/en/sujato)；API：[bilarasuttas/kp2/sujato](https://suttacentral.net/api/bilarasuttas/kp2/sujato?lang=en)
- 版本：root text＝SuttaCentral Mahāsaṅgīti 版（"ms"）；譯文＝Bhikkhu Sujato, "Basic Passages 2: The Ten Precepts"。
- 授權：bilara-data README 載明「`license` must be set to CC0. Note that all translations supported by SuttaCentral must use CC0 licence.」——[bilara-data README](https://github.com/suttacentral/bilara-data/blob/published/README.md)（V1）。
- 取得方法：〔API raw〕；證據等級：V1。

| segment | Pāli（原文照錄，含 ṁ 拼法） | Sujato 譯 |
|---|---|---|
| kp2:1.1 | Pāṇātipātā veramaṇisikkhāpadaṁ samādiyāmi. | I undertake the precept to refrain from killing living creatures. |
| kp2:2.1 | Adinnādānā veramaṇisikkhāpadaṁ samādiyāmi. | I undertake the precept to refrain from stealing. |
| kp2:3.1 | Abrahmacariyā veramaṇisikkhāpadaṁ samādiyāmi. | I undertake the precept to refrain from sexual activity. |
| kp2:4.1 | Musāvādā veramaṇisikkhāpadaṁ samādiyāmi. | I undertake the precept to refrain from lying. |
| kp2:5.1 | Surāmerayamajjapamādaṭṭhānā veramaṇisikkhāpadaṁ samādiyāmi. | I undertake the precept to refrain from intoxicants of beer, wine, and liquor. |
| kp2:6.1 | Vikālabhojanā veramaṇisikkhāpadaṁ samādiyāmi. | I undertake the precept to refrain from food at the wrong time. |
| kp2:7.1 | Naccagītavāditavisūkadassanā veramaṇisikkhāpadaṁ samādiyāmi. | I undertake the precept to refrain from seeing shows of dancing, singing, and music. |
| kp2:8.1 | Mālāgandhavilepanadhāraṇamaṇḍanavibhūsanaṭṭhānā veramaṇisikkhāpadaṁ samādiyāmi. | I undertake the precept to refrain from attiring and adorning myself with garlands, fragrance, and makeup. |
| kp2:9.1 | Uccāsayanamahāsayanā veramaṇisikkhāpadaṁ samādiyāmi. | I undertake the precept to refrain from high and luxurious beds. |
| kp2:10.1 | Jātarūparajatapaṭiggahaṇā veramaṇisikkhāpadaṁ samādiyāmi. | I undertake the precept to refrain from receiving gold and currency. |
| kp2:11.1 | Dasasikkhāpadaṁ. | （無譯文） |

- Sujato 於 kp2:1.1 的註（L2，譯者註）："These are the ten novice precepts (Kd 1:56.1.4)."（V1，同上 API）

**(2) 律藏 Mahāvagga（Kd 1）56〈Sikkhāpadakathā〉**：佛為沙彌制十學處。
- 原文（pli-tv-kd1:56.1.4–56.1.15，節錄）："anujānāmi, bhikkhave, sāmaṇerānaṁ dasa sikkhāpadāni, tesu ca sāmaṇerehi sikkhituṁ— pāṇātipātā veramaṇī, adinnādānā veramaṇī, abrahmacariyā veramaṇī, musāvādā veramaṇī, surāmerayamajjapamādaṭṭhānā veramaṇī, vikālabhojanā veramaṇī, naccagītavāditavisūkadassanā veramaṇī, mālāgandhavilepanadhāraṇamaṇḍanavibhūsanaṭṭhānā veramaṇī, uccāsayanamahāsayanā veramaṇī, jātarūparajatapaṭiggahaṇā veramaṇī."
- 譯文（Bhikkhu Brahmali）："There are ten training rules for the novice monks: Abstention from killing living beings, Abstention from stealing, Abstention from sexual activity, Abstention from lying, Abstention from alcoholic drinks that cause heedlessness, Abstention from eating at the wrong time, Abstention from dancing, singing, music, and seeing shows, Abstention from wearing garlands and using scents and cosmetics, Abstention from high and luxurious resting places, Abstention from receiving gold, silver, and money."
- URL：[SuttaCentral pli-tv-kd1（Brahmali）](https://suttacentral.net/pli-tv-kd1/en/brahmali)；API：[bilarasuttas/pli-tv-kd1/brahmali](https://suttacentral.net/api/bilarasuttas/pli-tv-kd1/brahmali?lang=en)。授權 CC0。〔API raw〕V1。

**(3) AN 8.25《Mahānāmasutta》**：在家五戒作為「具戒優婆塞」的定義。
- 原文（an8.25:2.1–2.3）："Kittāvatā pana, bhante, upāsako sīlavā hotī”ti? “Yato kho, mahānāma, upāsako pāṇātipātā paṭivirato hoti, adinnādānā paṭivirato hoti, kāmesumicchācārā paṭivirato hoti, musāvādā paṭivirato hoti, surāmerayamajjapamādaṭṭhānā paṭivirato hoti; ettāvatā kho, mahānāma, upāsako sīlavā hotī”ti."
- 譯文（Sujato）："But how is an ethical lay follower defined?" "When a lay follower doesn’t kill living creatures, steal, commit sexual misconduct, lie, or consume intoxicants of beer, wine, and liquor, they’re considered to be an ethical lay follower."
- URL：[SuttaCentral an8.25](https://suttacentral.net/an8.25/en/sujato)；API：[bilarasuttas/an8.25/sujato](https://suttacentral.net/api/bilarasuttas/an8.25/sujato?lang=en)。CC0。〔API raw〕V1。

**(4) AN 8.39《Abhisandasutta》**：不殺生為「五大施」之第一。
- 原文（an8.39:3.5–3.7）："Idha, bhikkhave, ariyasāvako pāṇātipātaṁ pahāya pāṇātipātā paṭivirato hoti. Pāṇātipātā paṭivirato, bhikkhave, ariyasāvako aparimāṇānaṁ sattānaṁ abhayaṁ deti, averaṁ deti, abyābajjhaṁ deti. Aparimāṇānaṁ sattānaṁ abhayaṁ datvā averaṁ datvā abyābajjhaṁ datvā aparimāṇassa abhayassa averassa abyābajjhassa bhāgī hoti."
- 譯文（Sujato）："Firstly, a noble disciple gives up killing living creatures. By so doing they give to countless sentient beings the gift of freedom from fear, enmity, and ill will. And they themselves also enjoy unlimited freedom from fear, enmity, and ill will."
- URL：[SuttaCentral an8.39](https://suttacentral.net/an8.39/en/sujato)。CC0。〔API raw〕V1。

**(5) AN 9.63《Sikkhādubbalyasutta》**：五事稱為「學的弱點」（sikkhādubbalya）。
- 原文（an9.63:1.1–1.4）："Pañcimāni, bhikkhave, sikkhādubbalyāni. Katamāni pañca? Pāṇātipāto, adinnādānaṁ, kāmesumicchācāro, musāvādo, surāmerayamajjapamādaṭṭhānaṁ— imāni kho, bhikkhave, pañca sikkhādubbalyāni."
- 譯文（Sujato）："Mendicants, there are these five weaknesses when you’re training. What five? Killing living creatures, stealing, sexual misconduct, lying, and intoxicants of beer, wine, and liquor. These are the five weaknesses when you’re training."
- URL：[SuttaCentral an9.63](https://suttacentral.net/an9.63/en/sujato)。CC0。〔API raw〕V1。

#### 6-B 註釋與詮釋（L1／L2）

**(1) 《Papañcasūdanī》（中部義註，Mūlapaṇṇāsa-aṭṭhakathā），MN 9《Sammādiṭṭhisutta》註，〈Akusalakammapathavaṇṇanā〉**（L1）：「五支」的確切措辭出處。
- 原文："Pāṇoti cettha vohārato satto, paramatthato jīvitindriyaṃ. Tasmiṃ pana pāṇe pāṇasaññino jīvitindriyupacchedakaupakkamasamuṭṭhāpikā kāyavacīdvārānaṃ aññataradvārappavattā vadhakacetanā pāṇātipāto. So guṇavirahitesu tiracchānagatādīsu pāṇesu khuddake pāṇe appasāvajjo, mahāsarīre mahāsāvajjo. … **Tassa pañca sambhārā honti pāṇo, pāṇasaññitā, vadhakacittaṃ, upakkamo, tena maraṇanti.** Cha payogā sāhatthiko, āṇattiko, nissaggiyo, thāvaro, vijjāmayo, iddhimayoti. … Atthikehi pana samantapāsādikaṃ vinayaṭṭhakathaṃ (pārā. aṭṭha. 2.172) oloketvā gahetabbo."
- 頁碼：CST XML 頁碼標記 `<pb ed="P" n="1.0198"/>`，即約 PTS 版 Ps I 198（另有 VRI 1.206、Myanmar 1.202 標記）。
- 來源：VRI Chaṭṭha Saṅgāyana（CST4）XML，[s0201a.att.xml（raw）](https://raw.githubusercontent.com/VipassanaTech/tipitaka-xml/main/romn/s0201a.att.xml)。檔頭標題為 "Majjhimanikāye / Mūlapaṇṇāsa-aṭṭhakathā"。
- 取得方法：〔raw 檔〕UTF-16LE XML，以 iconv 轉碼後 grep；V1。
- 授權：未查得（見盤點表）。
- 本筆記自譯（僅供理解，不可作為引文）：pāṇo＝有情（living being）；pāṇasaññitā＝知其為有情；vadhakacittaṃ＝殺心；upakkamo＝方便／加行；tena maraṇaṃ＝因此而死。

**(2) 《Khuddakapāṭha-aṭṭhakathā》（小誦義註），〈Purimapañcasikkhāpadavaṇṇanā〉之〈Ekatānānatādivinicchayaṃ〉**（L1）：以「五分」（aṅga）的另一措辭列出同五項。
- 原文："Aṅgatoti ettha ca pāṇātipātassa pañca aṅgāni bhavanti – pāṇo ca hoti, pāṇasaññī ca, vadhakacittañca paccupaṭṭhitaṃ hoti, vāyamati, tena ca maratīti."
- 同註對 pāṇātipāta 與 abrahmacariya 的定義："pāṇātipātoti ettha tāva pāṇoti jīvitindriyappaṭibaddhā khandhasantati, taṃ vā upādāya paññatto satto. Tasmiṃ pana pāṇe pāṇasaññino tassa pāṇassa jīvitindriyupacchedakaupakkamasamuṭṭhāpikā kāyavacīdvārānaṃ aññataradvārappavattā vadhakacetanā pāṇātipāto. … Abrahmacariyanti aseṭṭhacariyaṃ, dvayaṃdvayasamāpattimethunappaṭisevanā kāyadvārappavattā asaddhammappaṭisevanaṭṭhānavītikkamacetanā abrahmacariyaṃ."
- 頁碼：CST 標記 `<pb ed="P" n="0.0031"/>`，約 PTS 版 Kp-a 31 前後。
- 來源：[s0501a.att.xml（raw）](https://raw.githubusercontent.com/VipassanaTech/tipitaka-xml/main/romn/s0501a.att.xml)，檔頭為 "Khuddakanikāye / Khuddakapāṭha-aṭṭhakathā"。〔raw 檔〕V1。

**(3) Bhikkhu Bodhi, *Going for Refuge & Taking the Precepts*（The Wheel Publication No. 282/284，Buddhist Publication Society，1981）**（L2，學術／教內詮釋）
- URL：[Access to Insight 版](https://accesstoinsight.org/lib/authors/bodhi/wheel282.html)；〔raw 檔〕V1。
- 授權（頁內 license 區塊，V1）："You may copy, reformat, reprint, republish, and redistribute this work in any medium whatsoever, provided that: (1) you only make such copies, etc. available free of charge and, in the case of reprinting, only in quantities of no more than 50 copies; (2) you clearly indicate that any derivatives of this work (including translations) are derived from this source document; and (3) you include the full text of this license in any copies or derivatives of this work. Otherwise, all rights reserved."（SOURCE_COPYRIGHT_OWNER = Buddhist Publication Society，1981）
- 逐字引文：
  - "The first of the five precepts reads in Pali, Panatipata veramani sikkhapadam samadiyami; in English, "I undertake the training rule to abstain from taking life." … Though the precept's wording prohibits the killing of living beings, in terms of its underlying purpose it can also be understood to prohibit injuring, maiming, and torturing as well."
  - "A complete act of killing constituting a full violation of the precept involves five factors: (1) a living being; (2) the perception of the living being as such; (3) the thought or volition of killing; (4) the appropriate effort; and (5) the actual death of the being as a result of the action. … Thus if we step on an insect we do not see, the precept is not broken because the perception or awareness of a living being is lacking."
  - 第三戒在家版："The third precept reads: Kamesu micchacara veramani sikkhapadam samadiyami, "I undertake the training rule to abstain from misconduct in regard to sense pleasures.""
  - 關於「自願」（此句談的是**皈依**，不是戒條本身）："The going for refuge is also an act of volition. It results from a voluntary decision free from coercion or outside pressures. It is a choice that must be aparappaccaya, "not compelled by others.""

#### 6-C 在家五戒與沙彌十戒的差異（V1 文本比對）
- 第三條：在家為 **kāmesumicchācārā**（AN 8.25；Sujato 譯 "commit sexual misconduct"；Bodhi 譯 "misconduct in regard to sense pleasures"）；沙彌十戒為 **abrahmacariyā**（Kp 2、Kd 1:56；Sujato／Brahmali 譯 "sexual activity"）。Kp-a 將 abrahmacariya 定義為 "dvayaṃdvayasamāpattimethunappaṭisevanā…"，即兩人交合的性行為。
- 第 6–10 條（非時食、歌舞觀聽、香鬘塗飾、高廣床、受金銀）只見於十學處。
- 第五條的措辭各版不同：Kp 2 為 "surāmerayamajjapamādaṭṭhānā"；Sujato 譯 "intoxicants of beer, wine, and liquor"，Brahmali（Kd 1）譯 "alcoholic drinks that cause heedlessness"。

#### 6-D 「自願受持的學處」措辭
- Kp 2 為第一人稱現在式 **samādiyāmi**（Sujato："I undertake the precept…"），名詞為 **sikkhāpada**（Bodhi："training rule"）（V1）。
- AN 諸經則以第三人稱描述「paṭivirato hoti」（離…），不是受持句（V1）。

#### 譯文與異讀注意
- 拼法差異：SuttaCentral（Mahāsaṅgīti）作 "veramaṇisikkhāpadaṁ"（短 i、合寫、ṁ）；Kd 1:56 作 "veramaṇī"（長 ī）；任務提供的形式與 Bodhi 作 "veramaṇī sikkhāpadaṃ"（分寫、ṃ）。資料集引用時應註明採用的版本。
- 兩部義註的措辭不同：Ps 作 "pañca sambhārā … pāṇasaññitā … upakkamo, tena maraṇaṃ"；Kp-a 作 "pañca aṅgāni … pāṇasaññī ca … vāyamati, tena ca maratīti"。

#### 推論（Inferences）
- 在家五戒「…sikkhāpadaṃ samādiyāmi」的完整第一人稱誦句，本次未在正典中找到逐字出處。現行在家受戒儀軌可能是比照 Kp 2 句型而來；此為推論，未驗證。
- Kd 1:56 是佛「允許／制定」（anujānāmi）沙彌應學的十學處。因此對沙彌而言，十戒屬於身分義務；「自願」主要指受持的語法形式與出家本身的選擇。此為推論。

#### 缺口（Gaps）
- 未取得 Ps／Kp-a 這兩段的出版英譯（如 Ñāṇamoli 的 Kp-a 英譯 *The Minor Readings and The Illustrator of Ultimate Meaning*）；書名來自背景知識，未驗證。
- VRI CST4 XML 的授權條款未查。

---

### 項目 7｜Pācittiya 37（vikālabhojana，非時食；上座部比丘波羅提木叉）

#### Takeaway
學處本文、經分別（Vibhaṅga）對「非時」的定義（"majjhanhike vītivatte yāva aruṇuggamanā"）、犯相與不犯條款都已取得巴利原文與 Brahmali 英譯（V1）。Thanissaro《BMC》的討論與藥類開許也已逐字取得（V1）。

#### 7-A 原文（L0 學處本文＋L0.5 經分別）與譯文
- URL：[SuttaCentral pli-tv-bu-vb-pc37（Brahmali）](https://suttacentral.net/pli-tv-bu-vb-pc37/en/brahmali)；API：[bilarasuttas/pli-tv-bu-vb-pc37/brahmali](https://suttacentral.net/api/bilarasuttas/pli-tv-bu-vb-pc37/brahmali?lang=en)。版本：Mahāsaṅgīti root；譯者 Bhikkhu Brahmali。授權 CC0（bilara README）。〔API raw〕V1。

| segment | 層次 | Pāli | Brahmali 譯 |
|---|---|---|---|
| 0.5 | 標題 | 37. Vikālabhojanasikkhāpada | Eating at the wrong time |
| 1.22.1 | L0 學處 | “Yo pana bhikkhu vikāle khādanīyaṁ vā bhojanīyaṁ vā khādeyya vā bhuñjeyya vā, pācittiyan”ti. | ‘If a monk eats fresh or cooked food at the wrong time, he commits an offense entailing confession.’ |
| 2.1.5–6 | L0.5 定義 | Vikālo nāma majjhanhike vītivatte yāva aruṇuggamanā. | At the wrong time: when the middle of the day has passed, until dawn. |
| 2.1.7–8 | L0.5 | Khādanīyaṁ nāma pañca bhojanāni—yāmakālikaṁ sattāhakālikaṁ yāvajīvikaṁ ṭhapetvā avasesaṁ khādanīyaṁ nāma. | Fresh food: apart from the five cooked foods, the post-midday tonics, the seven-day tonics, and the lifetime tonics, the rest is called “fresh food”. |
| 2.1.9–10 | L0.5 | Bhojanīyaṁ nāma pañca bhojanāni—odano, kummāso, sattu, maccho, maṁsaṁ. | Cooked food: there are five kinds of cooked food: cooked grain, porridge, flour products, fish, and meat. |
| 2.1.11–12 | L0.5 犯相 | “Khādissāmi bhuñjissāmī”ti paṭiggaṇhāti, āpatti dukkaṭassa. Ajjhohāre ajjhohāre āpatti pācittiyassa. | If he receives fresh or cooked food with the intention of eating it, he commits an offense of wrong conduct. For every mouthful swallowed, he commits an offense entailing confession. |
| 2.2.3 | L0.5 | Vikāle kālasaññī khādanīyaṁ vā bhojanīyaṁ vā khādati vā bhuñjati vā, āpatti pācittiyassa. | If it is the wrong time, but he perceives it as the right time, and he eats fresh or cooked food, he commits an offense entailing confession. |
| 2.2.4–5 | L0.5 | Yāmakālikaṁ sattāhakālikaṁ yāvajīvikaṁ āhāratthāya paṭiggaṇhāti, āpatti dukkaṭassa. Ajjhohāre ajjhohāre āpatti dukkaṭassa. | If he receives post-midday tonics, seven-day tonics, or lifetime tonics for the purpose of food, he commits an offense of wrong conduct. For every mouthful swallowed, he commits an offense of wrong conduct. |
| 2.2.6–8 | L0.5 | Kāle vikālasaññī, āpatti dukkaṭassa. Kāle vematiko, āpatti dukkaṭassa. Kāle kālasaññī, anāpatti. | If it is the right time, but he perceives it as the wrong time, … wrong conduct. If it is the right time, but he is unsure of it, … wrong conduct. If it is the right time, and he perceives it as such, there is no offense. |
| 2.3.1–4 | L0.5 不犯 | Anāpatti— yāmakālikaṁ sattāhakālikaṁ yāvajīvikaṁ sati paccaye paribhuñjati, ummattakassa, ādikammikassāti. | There is no offense: if, when there is a reason, he uses post-midday tonics, seven-day tonics, or lifetime tonics; if he is insane; if he is the first offender. |

- 五種「七日藥」的正典列舉（NP 23，pli-tv-bu-vb-np23:1.3.32.1）："Yāni kho pana tāni gilānānaṁ bhikkhūnaṁ paṭisāyanīyāni bhesajjāni, seyyathidaṁ— sappi navanītaṁ telaṁ madhu phāṇitaṁ, tāni paṭiggahetvā sattāhaparamaṁ sannidhikārakaṁ paribhuñjitabbāni." Brahmali 譯："After being received, the tonics allowable for sick monks—that is, ghee, butter, oil, honey, and syrup—should be used from storage for at most seven days."——[SuttaCentral NP 23](https://suttacentral.net/pli-tv-bu-vb-np23/en/brahmali)（〔API raw〕V1，CC0）。

#### 7-B L2 詮釋：Thanissaro Bhikkhu, *The Buddhist Monastic Code, Volumes I & II*
- URL：[BMC〈Four: The Food Chapter〉](https://www.dhammatalks.org/vinaya/bmc/Section0019.html)；[版權頁](https://www.dhammatalks.org/vinaya/bmc/Section0002.html)；[目錄](https://www.dhammatalks.org/vinaya/bmc/)。
- 版本：目錄頁標示 "Published in 1994 • Revised September 10, 2025"（V1）。
- 授權（V1）："This work is licensed under the Creative Commons Attribution-NonCommercial 4.0 International. … “Commercial” shall mean any sale, whether for commercial or non-profit purposes or entities."
- 取得方法：〔raw 檔〕；V1。
- 逐字引文：
  - 學處譯文："Should any bhikkhu chew or consume staple or non-staple food at the wrong time, it is to be confessed."
  - 非時定義："The Vibhaṅga defines the wrong time as from noon until dawnrise of the following day. (See Appendix I for a discussion of how dawnrise is defined.) Noon is reckoned as the moment the sun reaches its zenith, rather than by the clock—in other words, by local rather than standard or daylight-savings time. … Some have argued that one may eat after noon if one has begun one’s meal before noon, but the Commentary says explicitly that this is not the case."
  - "Perception as to whether one is eating at the wrong time or the right time is not a mitigating factor here (see Pc 4)."
  - 病比丘："No exception is granted to an ill bhikkhu, because there are a number of edibles an ill bhikkhu may consume at the wrong time without involving an offense: juice drinks, the five tonics, and medicines. Also, there is an allowance in Mv.VI.14.7 for a bhikkhu who has taken a purgative to take strained meat broth, strained rice broth, or strained green gram (mung bean) broth at any time of the day."
  - 不犯："There is no offense if, having a reason, one consumes juice drinks, any of the five tonics, or medicine after noon or before dawnrise."
  - 摘要："Summary: Eating staple or non-staple food in the period from noon till the next dawnrise is a pācittiya offense."
  - 果汁："Juice drinks include the freshly squeezed juice of sugar cane, water lily root, all fruits except grain, all leaves except cooked greens, and all flowers except licorice (Mv.VI.35.6)."
  - 五種補品（five tonics）："The five tonics are discussed in detail under NP 23."
  - 藥："According to the Mahāvagga (VI.3.1-8), any items in the six following categories that, by themselves, are not used as staple or non-staple food are medicines: roots, astringent decoctions, leaves, fruits, resins, and salts."
  - 各類可食物的保存期限（life span）："Food may be kept and consumed until noon of the day it is received; juice drinks, until dawnrise of the following day; the five tonics, until dawnrise of the seventh day after they are received; and medicines, for the remainder of one’s life."
  - 另提及 loṇasovīraka（Mv.VI.16.3）的開許，以及 miso 是否可比照的爭議："this is a controversial point"。

#### 譯文與術語對照
- Brahmali 譯 yāmakālika／sattāhakālika／yāvajīvika 為 "post-midday tonics／seven-day tonics／lifetime tonics"。Thanissaro 用 "juice drinks／the five tonics／medicines"。依 BMC 的 life span 段落，三者對應依次為「至翌晨」「七日」「盡壽」（此對應為推論，但與 NP 23 的 sattāhaparamaṃ 一致）。
- Brahmali 把 khādanīya／bhojanīya 譯為 "fresh／cooked food"；Thanissaro 譯為 "non-staple／staple food"。

#### 缺口
- 未取得 Samantapāsādikā（律義註）對 Pc 37 的原文，只有 BMC 轉述的 "the Commentary says…"（L2 轉述，非 L1 原文）。

---

### 項目 8｜《瑜伽經》2.30–2.32＋Vyāsa《Bhāṣya》（2.31）

#### Takeaway
GRETIL 本（Āgāśe 1904 校訂本）提供 2.30–2.32 經文與 Bhāṣya 全文（V1）。Woods 1914（HOS 17，公版）提供英譯，包括 2.31 註的「捕魚者」例（V1，OCR）。

#### 8-A 梵文（L0 經＋L1 Bhāṣya）
- URL：[GRETIL Patañjali: Yogasūtra with Bhāṣya（patyogbu.htm）](http://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/3_phil/yoga/patyogbu.htm)。
- 檔頭："Based on the edition by Kāśinātha Śāstrī Āgāśe: Vācaspatimiśraviracitaṭīkāsaṃvalitavyāsabhāṣyasametāni Pātañjalayogasūtrāṇi … Pune : Ānandāśramamudraṇālaye 1904 (Ānandāśrama Sanskrit Series, 47). Input and proof reading by Philipp A. Maas."
- 條款："THIS GRETIL TEXT FILE IS FOR REFERENCE PURPOSES ONLY! COPYRIGHT AND TERMS OF USAGE AS FOR SOURCE FILE."
- 取得方法：〔raw 檔〕；V1。
- 經 2.30："ahiṃsāsatyāsteyabrahmacaryāparigrahā yamāḥ || YS_2.30 ||"
- Bhāṣya 2.30（首句）："tatrāhiṃsā sarvathā sarvadā sarvabhūtānām anabhidrohaḥ. uttare ca yamaniyamās tanmūlās tatsiddhiparatayaiva tatpratipādanāya pratipādyante."
- 經 2.31："jātideśakālasamayānavacchinnāḥ sārvabhaumā mahāvratam || YS_2.31 ||"
- **Bhāṣya 2.31（全文）**："tatrāhiṃsā jātyavacchinnā matsyavadhakasya matsyeṣv eva nānyatra hiṃsā. saiva deśāvacchinnā na tīrthe haniṣyāmīti. saiva kālāvacchinnā na caturdaśyāṃ na puṇye 'hani haniṣyāmīti. saiva tribhir uparatasya samayāvacchinnā devabrāhmaṇārthe nānyathā haniṣyāmīti. yathā ca kṣatriyāṇāṃ yuddha eva hiṃsā nānyatreti. ebhir jātideśakālasamayair anavacchinnā ahiṃsādayaḥ sarvathaiva paripālanīyāḥ. sarvabhūmiṣu sarvaviṣayeṣu sarvathaivāviditavyabhicārāḥ sārvabhaumā mahāvratam ity ucyante. 2.31"
- 經 2.32："śaucasaṃtoṣatapaḥsvādhyāyeśvarapraṇidhānāni niyamāḥ || YS_2.32 ||"

#### 8-B 英譯（T，公版）：James Haughton Woods, *The Yoga-System of Patañjali*（Harvard Oriental Series 17；Cambridge, Mass.: Harvard University Press, 1914）
- URL：[archive.org yogasystemofpata00wooduoft](https://archive.org/details/yogasystemofpata00wooduoft)；[OCR 全文](https://archive.org/download/yogasystemofpata00wooduoft/yogasystemofpata00wooduoft_djvu.txt)。
- 版權：archive.org metadata 標記 "possible-copyright-status: NOT_IN_COPYRIGHT"。creator "Woods, James Haughton, 1864-1935"（V1）。
- 頁碼：OCR 書眉顯示 2.30 在 p. 178、2.31–2.32 約在 pp. 180–182。
- 取得方法：〔raw 檔〕OCR；V1。OCR 有少量錯字，如 "Icvara"＝Içvara。
- 2.30 經："Abstinence from injury and from falsehood and from theft and from incontinence and from acceptance of gifts are the abstentions."
- 2.30 註（首句）："Of these [five] abstinence from injury means the abstinence from malice towards all living creatures in every way and at all times."
- 2.31 經："When they are unqualified by species or place or time or exigency and when [covering] all [these] classes— [under these circumstances exists] the Great Course-of-conduct."
- **2.31 註（Bhāṣya 英譯）**："Of these [five], abstinence-from-injury is qualified in respect of species as follows, a catcher of fish does injury to fishes only and to nothing else. — The same is qualified in respect of place, as when one says, 'I will not slay in a holy place.' — The same is qualified in respect of time, as when one says, 'I will not slay on the fourteenth day [of the lunar fortnight] nor on a day of good omen. — The same, in the case of one who refrains from [these] three is qualified in respect of exigency, as when one says, 'For the sake of gods and brahmans and not otherwise I will slay.' Likewise also in the case of the warrior who says, 'In battle only [I will do] injury, and nowhere else.' Abstinence-from-injury and the other [abstinences] unqualified by these species or times or places or exigencies must be kept when [covering] no less than all [these] cases. …"
- 2.32 經："Cleanliness and contentment and self-castigation and study and devotion to the Icvara are the observances."
- 層次注意：Woods 書中把 Vācaspati Miśra《Tattvavaiśāradī》的小字疏插在 Bhāṣya 之後，OCR 無法區分字體。例如 "«Now as for these. » The sutra begins with the words 31 … The Comment is easy." 屬 Vācaspati（L2），不是 Bhāṣya。資料集引用時只取書中 Bhāṣya 段落。

#### 譯文與異讀注意
- GRETIL（Āgāśe 本）作 **matsyavadhakasya**（「殺魚者」）。Woods 譯 "a catcher of fish"，似對應 matsyabandhaka 一讀（推論，未查 Woods 底本）。任務所稱 "fisherman example" 即此。
- samaya：Woods 譯 "exigency"；任務稱 "circumstance"。mahāvrata：Woods 譯 "Great Course-of-conduct"（不是常見的 "great vow"）。

#### 缺口
- 只有 GRETIL HTML 頁頭的條款。GRETIL 的 TEI 版有 `sa_pataJjali-yogasUtra-with-bhASya.xml`（見索引，V1），但其 availability 條款未查。

---

### 項目 9｜《諦義證得經》（Tattvārtha Sūtra）7.1–7.2 與 hiṃsā 定義（白衣派 7.8／天衣派 7.13）

#### Takeaway
梵文（天衣派本）7.1、7.2、7.13 已取得。英譯取得兩種：白衣派編次的 Sanghavi／Dixit（hiṃsā＝**7.8**），以及天衣派編次的 Vijay K. Jain 2011（英譯摘自 S. A. Jain《Reality》；hiṃsā＝**7.13**）（V1）。Tatia 1994 的逐字譯文未取得。

#### 9-A 梵文（L0）
- 來源：[Sanskrit Wikisource〈तत्त्वार्थसूत्रम्/सप्तमोऽध्यायः〉](https://sa.wikisource.org/wiki/तत्त्वार्थसूत्रम्/सप्तमोऽध्यायः)。頁首未標底本與作者（編次屬天衣派：7.4–7.8 分列五誓言的 bhāvanā）。〔raw 檔〕wikitext；V1。
  - 7.1："हिंसाऽनृतस्तेयाब्रह्मपरिग्रहेभ्यो विरतिर्व्रतम् |१|"
  - 7.2："देश-सर्वतोऽणुमहती |२|"
  - 7.3："तत्स्थैर्यार्थं भावना: पंच पंच |३|"
  - 7.13："प्रमत्तयोगात्प्राणव्यपरोपणं हिंसा |१३|"
- 同一梵文亦見 Vijay K. Jain 2011（見下），作 "हिंसाऽनृतस्तेयाब्रह्मपरिग्रहेभ्यो विरतिव्रतम् ॥१॥"（OCR 漏 र्）、"देशसर्वतोऽणुमहती ॥२॥"、"प्रमत्तयोगात्प्राणव्यपरोपणं हिंसा ॥ १३ ॥"（V1）。

#### 9-B 英譯一（天衣派編次）：Vijay K. Jain (ed.), *Achārya Umāsvami's Tattvārthsūtra – With Hindi and English Translation*（2011）
- URL：[jainqq.org booktext 009661](https://jainqq.org/booktext/Tattvartha_Sutra/009661)。7.1–7.3 在 PDF 第 106 頁，7.13 在第 112 頁。〔raw 檔〕OCR；V1。
- 英譯來源（書內說明，V1）："English translation excerpted from: 'Reality' by Prof. S.A. Jain"（S. A. Jain《Reality》為 Pūjyapāda《Sarvārthasiddhi》英譯）。
- 授權（書內，V1）："Non-Copyright This work may be reproduced, translated and published in any language without any special permission, provided that it is true to the original and that a mention is made of the source." ISBN 81-903639-2-1；"Published, in the year 2011, by: Vikalp Printers … Dehradun"。
  - 出版者有衝突：jainqq metadata 記為 "Veer Shasan Sangh Calcutta"，與書內題頁不一致。
- 7.1："Desisting from injury, falsehood, stealing, unchastity, and attachment, is the (fivefold) vow."
- 7.2："(The vow is of two kinds), small and great, from its being partial and complete."
- 7.2 印地文釋："व्रत के दो भेद हैं - [देशतः अणुः ] उपरोक्त हिंसादि पापों का एकदेश त्याग करना सो अणुव्रत और [ सर्वतः महती] सर्वदेश त्याग करना सो महाव्रत है।"
- 7.13："The severance of vitalities out of passion is injury."
- 旁證：英文維基〈Ahimsa in Jainism〉引用同句 "the severance of vitalities out of passion is injury"，出處標 Vijay K. Jain 2011 p. 99——[Wikipedia](https://en.wikipedia.org/wiki/Ahimsa_in_Jainism)（V1，二手）。

#### 9-C 英譯二（白衣派編次）＋L2 註釋：Pt. Sukhlal Sanghavi, *Tattvārtha Sūtra*（commentary），K. K. Dixit 英譯（L. D. Institute of Indology, Ahmedabad）
- URL（jainqq 頁文字）：[p.424（7.1）](https://jainqq.org/pagetext/Tattvartha_Sutra/006796/424)；[p.426（7.2）](https://jainqq.org/pagetext/Tattvartha_Sutra/006796/426)；[p.433（7.8，書頁 260）](https://jainqq.org/pagetext/Tattvartha_Sutra/006796/433)；[p.434（書頁 261）](https://jainqq.org/pagetext/Tattvartha_Sutra/006796/434)；[p.436（書頁 263）](https://jainqq.org/pagetext/Tattvartha_Sutra/006796/436)。
- 頁腳條款（V1）："Jain Education International … For Personal & Private Use Only"。出版年在本次讀到的頁面中未見，背景知識為 1974，屬 V3。
- 取得方法：〔raw 檔〕OCR；V1。
- 7.1："To refrain-through manas, speech and body-from violence, untruth, theft, sexual intercourse, and attachment-forpossession—that is called vrata. 1."
- 7.2："Partial renunciation is aņu-vrata or minor-scale vow, total renunciation is maha-vrata or major-scale vow. 2."（OCR "aņu"＝aṇu）
- 7.2 註："(1) Through manas, speech and body to get rid of all forms of a defilement like violence etc.,-that is maha-vrata of the form of non-violence etc. (2) To get rid of the above defilements on a partial scale, howsoever small—that is anu-vrata of the form of non-violence etc."
- **7.8（hiṃsā）**："The Nature of Violence : The destruction of life due to an act involving negligence is violence. 8."
- 7.8 註（L2）："The present definition of non-violence has been rendered complete through two constituents; of these the first is pramattayoga (translated as 'an act involving negligence') meaning an act that involves attachment-cum-aversion and is careless, the second prāṇavadha (translated as 'the destruction of life'). Here the first constituent is of the form of a cause, the second of the form of its effect. Hence the net meaning of the aphorism is that whatever prāṇavadha is due to pramattayoga that is himsā or violence."
- 書頁 263："…it was not deemed sufficient that violence be defined as mere deprivation of life but an important element in the form of pramattayoga or 'act involving negligence' was superadded to the proposed definition."
- 7.1 註（關於夜食戒）："Question : There is a well-known vrata that goes by the name of rātribhojanaviramaņa or refrainment from eating during night-time. Why has that not been mentioned in the aphorism? Answer : … that is not a fundamental vrata; it rather is a sort of necessary vrata that is implied by a fundamental vrata."

#### 9-D Tatia 1994
- 書目：*That Which Is: Tattvārtha Sūtra*，tr. Nathmal Tatia（Sacred Literature Series；San Francisco: HarperCollins, 1994；含 Umāsvāti／Pūjyapāda／Siddhasenagaṇi 註；ISBN 0060689854）。以上僅見搜尋摘要與 Cambridge JRAS 書評 URL 名稱（V3）；英文維基〈Tattvartha Sutra〉亦引此書（"Umāsvāti 1994 … pp=169-170"）（V1，二手）。
- Tatia 對 7.1／7.2／7.8 的逐字譯文：**未取得**。

#### 編次說明
- 白衣派本把五誓言各自的 bhāvanā 收在註中，天衣派本則列為經 7.4–7.8。因此 hiṃsā 定義在白衣派本為 7.8（Sanghavi／Dixit 為證，V1），在天衣派本為 7.13（Wikisource 與 Vijay K. Jain 為證，V1）。此結構解釋來自比對兩本的編次（V1 觀察）。

#### 缺口
- 未取得 Umāsvāti 自註 Bhāṣya 或 Pūjyapāda《Sarvārthasiddhi》7.8／7.13 註的梵文原文。

---

### 項目 10｜《錫克行為準則》（Sikh Rehat Maryada，SGPC 官方英文本）：四大禁戒、制裁與通過沿革

#### Takeaway
SGPC 官網英文頁現在只嵌入一份無文字層的 PDF（64 頁，2023-01-24 製作）。本研究逐頁讀圖轉錄了第 11 頁（通過沿革）、第 55–56 頁（Article XXIV(p)：四大禁戒與重新受洗）、第 57 頁（XXIV(q)：應受懲戒者）、第 58 頁（Article XXV：懲戒程序）（V1）。英文本未出現 "kurahit"、"tankhah" 二詞，分別作 "four transgressions (tabooed practices)" 與 "chastisement"。

#### 10-A 來源
- 頁面：[SGPC – Sikh Rehat Maryada in English](https://sgpc.net/sikh-rehat-maryada-in-english/)（V1）。
- 嵌入 PDF：[Sikh-Rehat-Maryada-English-n.pdf](https://sgpc.net/storage/2025/06/Sikh-Rehat-Maryada-English-n.pdf)；另有連結版 [Sikh_Rehat_Maryada_English.pdf](https://sgpc.net/storage/2026/06/Sikh_Rehat_Maryada_English.pdf)。兩檔大小相同（16,774,159 bytes）。PDF metadata：Title "Sikh Rehat Maryada English.cdr"，CorelDRAW X7，CreationDate 2023-01-24，64 頁；pdftotext 抽不出文字（V1）。
- 舊版：2022 年存檔頁嵌入 [reht-maryada-2.pdf](https://sgpc.net/wp-content/uploads/2013/06/reht-maryada-2.pdf)（25 頁，亦無文字層）——[Wayback 2022](http://web.archive.org/web/20220121162258/http://sgpc.net/sikh-rehat-maryada-in-english/)；2015 年存檔頁嵌入 old.sgpc.net/CDN/Sikh_Rehat_Maryada_English.pdf——[Wayback 2015](http://web.archive.org/web/20150527020132/http://sgpc.net:80/sikh-rehat-maryada-in-english/)（V1）。
- 授權：本次讀到的頁面未見授權或版權聲明（缺口）。
- 取得方法：〔PDF 影像直讀〕；證據等級 V1。

#### 10-B 逐字原文（官方英文本，印刷頁碼＝PDF 頁碼）
- **Article XXIV（p）**（第 55 頁起）："(p) After this, one from amongst the five beloved ones should explain to the initiates the discipline of the order : …"
- 第 56 頁（四大禁戒與後果）：
  > "Have, on your person, all the time, the five K's : The Keshas (unshorn hair), the Kirpan (sheathed sword)¹, the Kachhehra², the Kanga (comb), the Karha (steel bracelet).³
  > The undermentioned four transgressions (tabooed practices) must be avoided:
  > (1) Dishonouring the hair;
  > (2) Eating the meat of an animal slaughtered the Muslim way;
  > (3) Cohabiting with a person other than one's spouse;
  > (4) Using tobacco.
  > In the event of the commission of any of these transgressions, the transgressor must get rebaptised. If a transgression is committed unintentionally and unknowingly, the transgressor shall not be liable to punishment. You must not associate with a Sikh who had uncut hair earlier and has cut it or a Sikh who smokes. …
  > You must remain fully aligned to the Khalsa brotherhood in accordance with the principles of the Khalsa faith. If you commit transgression of the Khalsa discipline, you must present yourself before the congregation and beg pardon, accepting whatever punishment is awarded. You must also resolve to remain watchful against defaults in the future."
- **Article XXIV（q）**（第 57 頁）："(q) The following individuals shall be liable to chastisement involving automatic boycott: (1) Anyone maintaining relations or communion with elements antagonistic to the Panth including the minas (reprobates), the masands (…), followers of Dhirmal or Ram Rai, et. aI. [sic], or users of tobacco or killers of female infants. (2) One who eats/drinks left-overs of the unbaptised or the fallen Sikhs; (3) One who dyes his beard; (4) One who gives off son or daughter in matrimony for a price or reward; (5) Users of intoxicants (hemp, opium, liquor, narcotics, cocaine, etc.); (6) One holding, or being a party to, ceremonies or practices contrary to the Guru's way; (7) One who defaults in the maintenance of Sikh discipline."
- **Article XXV〈Method of Imposing Chastisement〉**（第 58 頁）："(a) Any Sikh who has committed any default in the observance of the Sikh discipline should approach the nearby Sikh congregation and make a confession of his lapse standing before the congregation. (b) The congregation should then, in the holy presence of Guru Granth Sahib, elect from among themselves five beloved ones who should ponder over the suppliant's fault and propose the chastisement (punishment) for it. (c) The congregation should not take an obdurate stand in granting pardon. Nor should the defaulter argue about the chastisement. The punishment that is imposed should be some kind of service, especially some service that can be performed with hands. (d) And finally an Ardas for correction should be performed."
- 目錄（第 10 頁）："Article XXIV Ceremony of Baptism or Initiation 51"；"Article XXV Method of Imposing Chastisement 58"。

#### 10-C 通過沿革（第 11 頁〈PREFACE〉，逐字）
> "The All India Sikh Mission Board accorded their acceptance to the Shiromani Gurdwara Parbhandhak Committee's Conduct and Conventions Sub-Committee's draft of conduct and conventions by their resolution no. 1 of 1st August 1936 and the Shiromani Gurdwara Parbhandhak Committee, by their solution [sic] No. 149 of 12th October, 1936. The S.G.P.C.'s Advisory Committee on Religious Matters again considered the draft in its meeting on 7th January, 1945 and made recommendations for certain additions to and deletions from it. … The additions and deletions as per the Advisory Committee's recommendations received the S:G.P.C.'s acceptance by its resolution No. 97 passed at its meeting held on 3rd Feb., 1945."

- 日期整理：1936-08-01（All India Sikh Mission Board 決議第 1 號）；1936-10-12（SGPC 決議第 149 號）；1945-01-07（宗教事務顧問委員會建議增刪）；1945-02-03（SGPC 決議第 97 號）。四個日期皆來自上述引文（V1）。

#### 10-D 英譯本的編輯層（L2，影響引用方式）
- 第 3 頁："This English version of the Sikh Reht Maryada is a faithful translation of the Punjabi original."
- 第 4–5 頁：譯者 "has made a rather radical departure from the system of division of the original text and recast the text into divisions and sub-divisions devised entirely by him without rearranging the text … he has organised the entire text into six sections, thirteen chapters and twentyseven articles."
- 第 6 頁署名："Patiala, 31st August, 1994　Kulraj Singh"。譯者並致謝 "Dr. Surjit Singh Gandhi, who, in fact, prepared a version himself for the S.G.P.C."（V1）。
- 意涵：「Article XXIV」「Article XXV」等編號是英譯者自訂的分段，不是旁遮普文原本的編號（依上引文）。

#### 缺口
- 未取得任何學術詮釋來源（如 W. H. McLeod 關於 Rahit 的專著）。本次 WebSearch 配額已用盡，只能列為未驗證線索。
- 未讀旁遮普文 PDF（頁面上有 [ਸਿੱਖ ਰਹਿਤ ਮਰਯਾਦਾ 旁遮普文 PDF 連結](https://sgpc.net/storage/2026/06/ਸਖ_ਰਹਤ_ਮਰਯਦ_ਪਜਬ.pdf)，未開啟）。因此「kurahit／tankhah」與英文用語的對應未經原文驗證。
- Article XVI（日常生活規範）中關於菸酒的條款未讀。

---

### 項目 11｜《論語》2.7（子游問孝）與 1.6（弟子入則孝）＋朱熹《論語集注》＋Legge 譯

#### Takeaway
兩章經文與朱熹集注取自中文維基文庫《四書章句集註／論語集注卷一》；Legge 譯取自英文維基文庫《The Chinese Classics》Vol. I（皆 V1）。ctext 的 API 與網頁本次都無法以程式取得（V1 觀察）。

#### 11-A 經文（L0）
- 來源一：[中文維基文庫〈四書章句集註/論語集注卷一〉](https://zh.wikisource.org/wiki/四書章句集註/論語集注卷一)（朱熹集注所附經文；〔raw 檔〕wikitext；V1）。
  - 1.6：子曰：「弟子入則孝，出則弟，謹而信，泛愛眾，而親仁。行有餘力，則以學文。」
  - 2.7：子游問孝。子曰：「今之孝者，是謂能養。至於犬馬，皆能有養；不敬，何以別乎？」
- 來源二：Legge 本所附中文（英文維基文庫，V1）：
  - 1.6：【第六章】子曰、弟子、入則孝、出則弟、謹而信、**凡**愛眾、而親仁、行有餘力、則以學文。
  - 2.7：【第七章】子游問孝、子曰、今之孝者、是謂能養、至於犬馬、皆能有養、不敬、何以別乎。
- 異讀：1.6 集注本作「**泛**愛眾」，Legge 本中文作「**凡**愛眾」。可能是 Legge 底本異文，也可能是 Wikisource 轉錄錯誤，需對照掃描本。

#### 11-B 譯文（T）：James Legge, *The Chinese Classics*, Vol. I, Confucian Analects
- URL：[Book I](https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects/I)；[Book II](https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects/II)。〔raw 檔〕wikitext；V1。
- 版本：Wikisource 註記 "A section of Vol. I of Legge's Chinese Classics (1861), reprinted in 1893."，並標 "migrate to Index:The Chinese Classics - Legge - 2nd ed - 1893 - Vol 1.djvu"。因此轉錄依據是 1861 還是 1893 第二版未明確（V1 觀察）。
- 授權：Legge（卒於 1897）譯文屬公版；Wikisource 網站內容 CC BY-SA 4.0（站方 rightsinfo，V1）。
- 1.6："Chapter VI. The Master said, "A youth, when at home, should be filial, and, abroad, respectful to his elders. He should be earnest and truthful. He should overflow in love to all, and cultivate the friendship of the good. When he has time and opportunity, after the performance of these things, he should employ them in polite studies.""
- 2.7："Chapter VII. Tsze-yu asked what filial piety was. The Master said, "The filial piety of now-a-days means the support of one's parents. But dogs and horses likewise are able to do something in the way of support;—without reverence, what is there to distinguish the one support given from the other?""

#### 11-C 朱熹《論語集注》（L1；同上維基文庫頁，V1）
- **1.6 集注**：「弟子之弟，上聲。則弟之弟，去聲。◯ 謹者，行之有常也。信者，言之有實也。泛，廣也。眾，謂眾人。親，近也。仁，謂仁者。餘力，猶言暇日。以，用也。文，謂詩書六藝之文。◯ 程子曰：「為弟子之職，力有餘則學文，不修其職而先文，非為己之學也。」尹氏曰：「德行，本也。文藝，末也。窮其本末，知所先後，可以入德矣。」洪氏曰：「未有餘力而學文，則文滅其質；有餘力而不學文，則質勝而野。」愚謂力行而不學文，則無以考聖賢之成法，識事理之當然；而所行或出於私意，非但失之於野而已。」
  - 層次：「謹者…六藝之文」與「愚謂…」為朱熹本人語；「程子曰／尹氏曰／洪氏曰」為朱熹引用的前人說法。
- **2.7 集注**：「養，去聲。別，彼列反。◯ 子游，孔子弟子，姓言，名偃。養，謂飲食供奉也。犬馬待人而食，亦若養然。言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。甚言不敬之罪，所以深警之也。◯ 胡氏曰：「世俗事親，能養足矣。狎恩恃愛，而不知其漸流於不敬，則非小失也。子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。」
  - 轉錄瑕疵：維基文庫原文在「胡氏曰：「……發之也。」之後缺少收尾的「」」。上方引文照錄。

#### 推論
- 對「犬馬皆能有養」的理解有分歧。朱熹解為「人畜犬馬，皆能有以養之」，即犬馬是**被養者**。Legge 譯 "dogs and horses likewise are able to do something in the way of support"，讀成犬馬**能養（服務）人**。資料集若同時收錄兩者，應標為不同詮釋。此判斷由比對兩段文字而來；Legge 自己的註解未讀。

#### 缺口
- ctext 本次無法取得：API 回傳 "ERR_REQUIRES_AUTHENTICATION … Please access the API from a registered IP address or supply a valid API key."，網頁 curl 只取得反爬蟲說明（V1）。因此未以 ctext 本對校。

---

### 項目 12｜《太上感應篇》（制裁機制；「昆蟲草木，猶不可傷」）＋《太微仙君功過格》＋Brokaw 1991

#### Takeaway
兩段經文已取自中文維基文庫，並以 Kanripo 所收《正統道藏》本（DZ1167，李昌齡傳）對校，發現「天地／大地」一處異文（V1）。《太微仙君功過格》（DZ0186）的殺生功過條目與數值已逐字取得，Kanripo 對校另發現維基文庫一處衍字（V1）。Brokaw 1991 僅讀到出版社頁與目錄記錄（V2）。

#### 12-A 《太上感應篇》本文（L0）
- 來源一：[中文維基文庫〈太上感應篇〉](https://zh.wikisource.org/wiki/太上感應篇)（頁首 noauthor=太上老君，type=善書，未標底本；CC BY-SA 4.0；〔raw 檔〕；V1）。
  - 開篇：「太上曰：「禍福無門，惟人自召；善惡之報，如影隨形。」」
  - **(a) 制裁機制**：「是以天地有司過之神，依人所犯輕重，以奪人算。算減則貧耗，多逢憂患；人皆惡之，刑禍隨之，吉慶避之，惡星災之；算盡則死。」
  - 「又有三台、北斗神君，在人頭上，錄人罪惡，奪其紀算。又有三尸神，在人身中，每到庚申日，輒上詣天曹，言人罪過。月晦之日，竈神亦然。凡人有過，大則奪紀，小則奪算。其過大小，有數百事，欲求長生者，先須避之。」
  - 惡行清單結尾：「……如是等罪，司命隨其輕重，奪其紀算。算盡則死；死有餘責，乃殃及子孫。」
  - **(b)**：「是道則進，非道則退。不履邪徑，不欺暗室；積德累功，慈心於物；忠孝友悌，正己化人；矜孤恤寡，敬老懷幼；**昆蟲草木，猶不可傷**。」
- 來源二（對校，道藏本）：[Kanripo KR5f0001《太上感應篇》](https://github.com/kanripo/KR5f0001)；檔頭 "DZID DZ1167"，"SOURCE 正統道藏，三家本，1988，27—1 三十篇 太清部"，BASEEDITION HFL（涵芬樓）；GitHub 描述「太上感應篇--李昌齡」。取自 [KR5f0001_001.txt（raw）](https://raw.githubusercontent.com/kanripo/KR5f0001/master/KR5f0001_001.txt) 與 _003.txt；〔raw 檔〕V1。
  - 「是以**大**地有司過之神依人所犯輕重以奪人筭」（HFL 1-4a/4b）——與維基文庫「**天**地」不同，需對照掃描本確認。
  - 「又有三台北斗神君在人頭上録人罪惡奪…」；「又有三尸神在人身中每到庚申日輒上詣…」；「月晦之日竈神亦然」；「凡人有過大則奪紀小則奪筭」（HFL 1-18a）；「昆蟲草木猶不可傷」（卷 3）。
- 字形：「算／筭」「錄／録」「竈」（任務寫作「灶」；兩本皆作「竈」）。「三台、北斗神君」的頓號是維基文庫加的標點，道藏本無標點。

#### 12-B L1 傳統註：李昌齡《傳》（道藏本 DZ1167，Kanripo 轉錄）
- 紀、算的長度：「傳曰紀之爲說一云十二年爲一紀一云三百日爲一紀筭之爲說一云百日爲一筭一云一日爲一筭大抵三百日自不可奪況十二年乎一日□不可奪況百日乎」（HFL 1-18a；□＝Kanripo 檔內無法解碼字元）。
- 三台：「傳曰三台共有六星每台二星上台司命……」（節錄）。
- 層次：上述「傳曰」為註文，不是《感應篇》本文。歸屬李昌齡依 Kanripo 描述（V1），未另查。

#### 12-C 功過格條目：《太微仙君功過格》（L0）
- 來源一：[中文維基文庫〈太微仙君功過格〉](https://zh.wikisource.org/wiki/太微仙君功過格)（頁首 from=正統道藏；TextQuality 75%；〔raw 檔〕V1）。
- 來源二（對校）：[Kanripo KR5a0187](https://github.com/kanripo/KR5a0187)；[raw](https://raw.githubusercontent.com/kanripo/KR5a0187/master/KR5a0187_000.txt)；檔頭 "DZID DZ0186"，"SOURCE 正統道藏，三家本，1988，3—449 一卷 洞真部戒律類"，BASEEDITION HFL（V1）。
- 序（節錄）：「余於大定辛卯之歲，仲春二日子正之時，夢遊紫府，朝禮太微仙君，得受功過之格……著斯功格三十六條、過律三十九條，各分四門，以明功過之數，付修真之士明書日月，自記功過，一月一小比，一年一大比，自知功過多寡，與上天真司考校之數，昭然相契……」署名「西山會真堂無憂軒又玄子序」。
- 結構：「功格三十六條：救濟門十二條、教典門七條、焚修門五條、用事門十二條；過律三十九條：不仁門十五條、不善門八條……」
- **過律・不仁門（殺傷條，以 Kanripo 校正）**：
  - 「故傷殺人性命為百過，誤傷殺性命為八十過，以言遽殺者，同使人殺者，為六十過。」
  - 「故殺有力報人之畜，一命為十過，誤殺為五過；故殺無力報人之畜，飛禽走獸之類，一命為八過，誤殺為四過；故殺蟲蟻飛蛾濕生之屬，一命為二過，誤殺為一過；故殺傷人害物者、惡獸毒蟲為一過。（謂虎、狼、蛇、蝎、毒蟲之屬）使人殺者同上論。」
    - 維基文庫作「飛**一**禽走獸之類」；Kanripo HFL（9b–10a）作「飛禽走獸之𩔖」。判斷「一」為維基文庫衍字。小字夾注「（謂虎狼蛇蝎毒蟲之屬）」在兩本中都存在。
  - 「見殺不救，隨本人之過減半，無門可救，不生慈念為二過，助讚殺生為五過。」
- **功格・救濟門（對應條）**：「救有力報人之畜一命為十功。（謂駝、騾、牛、馬、驢畜等。）救無力報人之畜一命為八功，（謂山野禽獸之屬）蟲蟻飛蛾濕生之類一命為一功。」
- 飲食條：「食肉，故殺性命食之為六過，買肉食之為三過……」

#### 12-D 學術詮釋（L2）：Cynthia J. Brokaw, *The Ledgers of Merit and Demerit: Social Change and Moral Order in Late Imperial China*
- 出版社頁：[Princeton University Press](https://press.princeton.edu/books/paperback/9780691608792/the-ledgers-of-merit-and-demerit)〔WebFetch 摘要〕V2。頁面資訊：Princeton Legacy Library；"Published: Jul 14, 2014"；"Originally published in 1991"；ISBN 9780691608792；300 頁。簡介首句："The ledgers of merit and demerit were a type of morality book that achieved sudden and widespread popularity in China…"；"Consisting of lists of good and bad deeds, each assigned a certain number of merit or demerit points,…"（WebFetch 回報，可能非完整逐字）。
- 目錄記錄：[Open Library OL4447638W](https://openlibrary.org/works/OL4447638W)（V2）："first_publish_year 1991"，publisher Princeton University Press，ISBN 含 0691055432／9780691055435、9780691608792、9780691637181、9781400861941。中譯《功過格》（浙江人民出版社 1999；上海人民出版社 2021）見 Open Library（V2）。
- 書中內容：未讀（不可轉述其論點）。

#### 推論
- 「大定辛卯」換算為西元 1171 年（金世宗大定年號 1161–1189，辛卯年＝1171）。此為本筆記推算。

---

### 補充項目

#### S1｜在家五戒全文與 Kp 2 十學處
- 在家五戒：見項目 6-A(3) AN 8.25（V1）與 Bodhi 的第一人稱誦句（V1）。十學處全文：見項目 6-A(1) 表格（V1）。

#### S2｜DN 31《Sigālovādasutta》父母子女互負義務＋漢譯《善生經》
- 巴利（dn31:28.1–28.5，Mahāsaṅgīti）："Pañcahi kho, gahapatiputta, ṭhānehi puttena puratthimā disā mātāpitaro paccupaṭṭhātabbā— bhato ne bharissāmi, kiccaṁ nesaṁ karissāmi, kulavaṁsaṁ ṭhapessāmi, dāyajjaṁ paṭipajjāmi, atha vā pana petānaṁ kālaṅkatānaṁ dakkhiṇaṁ anuppadassāmīti. Imehi kho, gahapatiputta, pañcahi ṭhānehi puttena puratthimā disā mātāpitaro paccupaṭṭhitā pañcahi ṭhānehi puttaṁ anukampanti. Pāpā nivārenti, kalyāṇe nivesenti, sippaṁ sikkhāpenti, patirūpena dārena saṁyojenti, samaye dāyajjaṁ niyyādenti."
- Sujato 譯："A child should serve their parents as the eastern quarter in five ways, thinking: ‘I will support those who supported me. I’ll do my duty for them. I’ll maintain the family lineage. I’ll take care of the inheritance. When they have passed away, I’ll make an offering on their behalf.’ Parents served by the children in these five ways show sympathy to them in five ways. They keep them from doing bad. They support them in doing good. They train them in a profession. They connect them with a suitable partner. They transfer the inheritance in due time."
- URL：[SuttaCentral dn31](https://suttacentral.net/dn31/en/sujato)；CC0；〔API raw〕V1。
- 漢譯平行本《長阿含經》卷 11（一六）〈善生經〉（T01n0001，p. 71c05–c17；佛陀耶舍、竺佛念譯本，譯者歸屬為背景知識 V3）：「善生！夫為人子，當以五事敬順父母，云何為五？一者供奉能使無乏，二者凡有所為先白父母，三者父母所為恭順不逆，四者父母正令不敢違背，五者不斷父母所為正業。善生！夫為人子，當以此五事敬順父母，父母復以五事敬親其子。云何為五？一者制子不聽為惡，二者指授示其善處，三者慈愛入骨徹髓，四者為子求善婚娶，五者隨時供給所須。善生！子於父母敬順恭奉，則彼方安隱，無有憂畏。」
  - 來源：[CBETA API juans?work=T0001&juan=11](https://cbdata.dila.edu.tw/stable/juans?work=T0001&juan=11)（〔API raw〕JSON 內含 HTML，含行號 T01n0001_p0071c05 等；V1）。
  - 授權：CBETA 核心授權 CC BY-NC-SA 4.0 國際（見盤點表，V1）。
- 未取得：《中阿含・善生經》（MA 135）、《尸迦羅越六方禮經》、《善生子經》等其他平行本（缺口）。

#### S3｜《摩奴法論》10.63
- 梵文（[Sanskrit Wikisource〈मनुस्मृतिः/दशमोध्यायः〉](https://sa.wikisource.org/wiki/मनुस्मृतिः/दशमोध्यायः)，未標底本；〔raw 檔〕V1）："अहिंसा सत्यं अस्तेयं शौचं इन्द्रियनिग्रहः । एतं सामासिकं धर्मं चातुर्वर्ण्येऽब्रवीन्मनुः ॥ १०.६३ ॥"（Wikisource 原文以「।<br>」「। । १०.६३ । ।」標示）
- Bühler 譯（*The Laws of Manu*, SBE 25, Oxford: Clarendon, 1886；公版）："63. Abstention from injuring (creatures), veracity, abstention from unlawfully appropriating (the goods of others), purity, and control of the organs, Manu has declared to be the summary of the law for the four castes."——[archive.org lawsofmanu00manuuoft](https://archive.org/details/lawsofmanu00manuuoft)；[OCR](https://archive.org/download/lawsofmanu00manuuoft/lawsofmanu00manuuoft_djvu.txt)。〔raw 檔〕OCR；V1。OCR 雜訊 "4k" 已刪。Clarendon 出版者為背景知識，未在 OCR 中核對。
- sacred-texts.com 的 Bühler 頁對 curl 回傳 Cloudflare 封鎖（"Sorry, you have been blocked"），本次未使用（V1 觀察）。
- GRETIL TEI 本 `sa_manusmRti.xml`（附 Medhātithi、Kullūka 註）只含第 1–8 章，查無 10.63（V1）——[GRETIL TEI](http://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_manusmRti.xml)。
- Olivelle 校勘本：Open Library 有 "Manu's Code of Law"（Patrick Olivelle，with Suman Olivelle；Oxford University Press；ISBN 0195171462／9780195171464）記錄，但年份欄混雜（列 2004 等），未直接顯示 2005（V2，有出入）——[Open Library 搜尋](https://openlibrary.org/search?q=manu%27s+code+of+law+olivelle)。另有 Oxford World's Classics《The Law Code of Manu》（2004，ISBN 0192802712）記錄（V2）。Olivelle 對 10.63 的校勘文字與譯文未取得。

---

## 3. 資料來源盤點表

| 來源 | URL | 內容 | 格式／API | 授權／條款 | 版本／譯本 | 權威地位 | 注意事項（含證據等級） |
|---|---|---|---|---|---|---|---|
| SuttaCentral | [suttacentral.net](https://suttacentral.net/)；[bilara-data](https://github.com/suttacentral/bilara-data) | 巴利三藏（經、律）及多語譯文、平行本 | 分段 JSON（segment ID，如 kp2:1.1）；API（官方文件未查）：`/api/bilarasuttas/{uid}/{translator}?lang=en`，回傳 root_text／translation_text／comment_text／html_text／keys_order（V1 實測，免金鑰）；GitHub bilara-data `published` 分支 | README："all translations supported by SuttaCentral must use CC0 licence"（V1）。root text 授權未另查 | root＝Mahāsaṅgīti（ms）；英譯 Sujato（經）、Brahmali（律） | 非教團官方機構；學術與修行界廣用 | niggahīta 拼作 ṁ；拼寫與 VRI／PTS 有別（如 veramaṇisikkhāpadaṁ）；API 文件未查（V1） |
| VRI Chaṭṭha Saṅgāyana Tipiṭaka（CST4）XML | [GitHub VipassanaTech/tipitaka-xml](https://github.com/VipassanaTech/tipitaka-xml) | 三藏＋義註（aṭṭhakathā）＋疏鈔 | TEI 風格 XML，**UTF-16LE**；含 `<pb ed="P/V/M/T">` 多版頁碼 | 未查（缺口） | 第六次結集（緬甸）本 | 上座部廣用之結集本（背景知識，V3） | 轉碼後才能 grep；PTS 頁碼可由 pb 標記推得（V1） |
| Access to Insight | [accesstoinsight.org](https://accesstoinsight.org/) | 譯文與論文（含 BPS Wheel 系列） | 靜態 HTML；頁內 metadata 區塊（[LICENSE]=…） | 依文件而異；Bodhi Wheel 282/284 為 BPS 免費流通授權（V1）；站方 termsofuse.html 回傳 404（V1） | — | 非官方；二手詮釋 | 需逐頁核對授權；curl 需 -L（會轉址到無 www 網域）（V1） |
| dhammatalks.org（Thanissaro） | [BMC](https://www.dhammatalks.org/vinaya/bmc/) | 《Buddhist Monastic Code I & II》等 | HTML（epub 式分節） | CC BY-NC 4.0；「Commercial」含非營利販售（V1） | "Revised September 10, 2025"（V1） | 現代個人詮釋（泰國森林傳統比丘），不是僧團判例 | 版本持續修訂，引用需記錄修訂日期（V1） |
| CBETA | [CBETA 版權宣告](https://www.cbeta.org/copyright)；[cbdata API](https://cbdata.dila.edu.tw/stable/juans?work=T0001&juan=11) | 大正藏、卍續藏、嘉興藏等漢文佛典 | API 回傳 JSON（內含 HTML，含 T 冊頁欄行號）（V1）；另有 GitHub XML P5（未查） | 「核心授權…採用『Creative Commons 姓名標示-非商業性-相同方式分享 4.0 國際授權條款』」；限非營利；再傳播需附說明與版本資訊；底本分 A 類（隨 CC 開放，如大正藏 1–85 冊）等（V1） | 2023-08-07 起由財團法人佛教電子佛典基金會接續（V1） | 漢文佛典數位標準版之一 | 商業利用需另洽著作權人（V1） |
| GRETIL（哥廷根） | [GRETIL 索引](http://gretil.sub.uni-goettingen.de/gretil.html) | 梵文等電子文本 | 舊版 HTML；新版 TEI XML＋HTML／plaintext 轉換（V1） | 依檔而異：YS HTML 為 "FOR REFERENCE PURPOSES ONLY! COPYRIGHT AND TERMS OF USAGE AS FOR SOURCE FILE."（V1）；Manu TEI 為 "Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International"＋善意提供聲明（V1） | YS：Āgāśe 1904（ĀnSS 47），Maas 輸入（V1）；Manu TEI 含 Medhātithi／Kullūka 註，**僅 1–8 章**（V1） | 學術輸入本，非校勘本 | 索引中未見《諦義證得經》（V1）；異讀如 matsyavadhaka |
| 84000 | [84000.co](https://84000.co/?p=5963)；[GitHub 84000/data-tei](https://github.com/84000/data-tei) | 藏文甘珠爾／丹珠爾英譯 | TEI（GitHub repo 存在，license 欄 None，V1）；EPUB | 搜尋摘要稱 CC BY-NC-ND 3.0（**V3**） | — | 翻譯計畫，非教團官方 | 本研究未用；授權待核 |
| Jain eLibrary／jainqq.org | [jainqq.org](https://jainqq.org/) | 耆那教書籍掃描＋OCR | `pagetext/{書名}/{編號}/{頁}`、`booktext/{書名}/{編號}`（含 JSON metadata）（V1） | 頁腳 "For Personal & Private Use Only"（V1）；個別書另有聲明（如 VKJ 2011 "Non-Copyright"）（V1） | 例：Sanghavi／Dixit（白衣派）；Vijay K. Jain 2011（天衣派） | 鏡像站；原書權威性依版本 | OCR 錯字（ņ／ṇ、漏字）；metadata 可能與題頁不符（V1） |
| 《諦義證得經》版本 | 見項目 9 | 經文＋英譯 | — | 見項目 9 | 天衣派（7.13）vs 白衣派（7.8）；Tatia 1994（HarperCollins，V3） | 兩派共尊（搜尋摘要稱「all four Jaina traditions」，V3） | 引用需標明採用哪一派編次（V1） |
| SGPC《Sikh Rehat Maryada》英文頁 | [sgpc.net](https://sgpc.net/sikh-rehat-maryada-in-english/) | 官方準則英譯（64 頁 PDF） | 只有嵌入 PDF，**無文字層**（CorelDRAW 匯出）（V1） | 未見授權聲明（缺口） | Kulraj Singh 英譯（序署 1994-08-31）；PDF 製作 2023-01-24（V1） | 由 SGPC 決議通過（1936、1945，見項目 10，V1） | 英譯分段（Section／Chapter／Article）為譯者自訂（V1）；需 OCR 或人工轉錄 |
| BaniDB API | [GitHub KhalisFoundation/banidb-api](https://github.com/KhalisFoundation/banidb-api) | Gurbani 資料庫 API | REST API（程式碼） | 程式碼 MIT（GitHub license 欄，V1）；資料授權未查 | 最後推送 2026-10-23（V1） | 社群／非營利組織（Khalis Foundation）建置，非 SGPC | 是否含 Rehat Maryada：未查（推測不含）；SikhiToTheMax 未查（V3） |
| ctext.org | [ctext.org](https://ctext.org/)；[API](https://api.ctext.org/gettext?urn=ctp:analects/wei-zheng) | 先秦至近代中文典籍＋部分英譯（Legge） | JSON API；`gettext` 現回傳 "ERR_REQUIRES_AUTHENTICATION … registered IP address or supply a valid API key."（V1，2026-11-17） | 網頁："Web scraping of this site is in violation of our terms of service"（WebFetch 摘要，V1–V2）；"Subscriptions are currently our only source of revenue"（curl，V1） | — | 研究平台，非官方 | 程式化取用需訂閱或 API key；本次未能使用 |
| 中文維基文庫 | [zh.wikisource.org](https://zh.wikisource.org/) | 四書章句集註、太上感應篇、太微仙君功過格等 | MediaWiki API；`action=raw` 取 wikitext（V1） | CC BY-SA 4.0（siteinfo rightsinfo，V1）；古籍本身屬公版 | 多頁未標底本；功過格頁 TextQuality 75%（V1） | 志工轉錄 | 已發現錯誤：「飛一禽」衍字、2.7 胡氏引文缺收尾引號（V1） |
| 英文／梵文維基文庫 | [en.wikisource](https://en.wikisource.org/wiki/The_Chinese_Classics)；[sa.wikisource](https://sa.wikisource.org/) | Legge《Chinese Classics》；梵文 TS、Manu | 同上 | CC BY-SA（網站）；底本公版 | Legge 1861／1893 未明（V1）；梵文頁無底本資訊（V1） | 志工轉錄 | 引用時需對照掃描本 |
| Kanripo（漢籍リポジトリ） | [github.com/kanripo](https://github.com/kanripo) | 正統道藏等漢籍全文（如 KR5a0187 太微仙君功過格 DZ0186；KR5f0001 太上感應篇 DZ1167；KR5i0013 太上感應篇箋注；KR5i0014 太上感應篇集注；KR5i0095 十戒功過格；KR5i0096 警世功過格）（V1） | org-mode／mandoku 純文字＋`<pb:…_HFL_…>` 頁碼（對應涵芬樓本）（V1） | GitHub license 欄 None（V1）；整體授權未查 | 底本 HFL（涵芬樓），參校三家本 1988（V1） | 學術轉錄 | 有無法解碼字元（□）（V1） |
| archive.org | [Woods 1914](https://archive.org/details/yogasystemofpata00wooduoft)；[Bühler 1886](https://archive.org/details/lawsofmanu00manuuoft) | 公版譯本掃描 | djvu.txt OCR；metadata API（V1） | Woods 標 NOT_IN_COPYRIGHT（V1） | HOS 17；SBE 25 | 公版學術譯本 | OCR 錯字；Woods 書中 Bhāṣya 與 Vācaspati 疏混排 |
| sacred-texts.com／Project Gutenberg | — | 公版譯本 | — | — | — | — | sacred-texts 對 curl 回 Cloudflare 封鎖；Gutenberg 檢索時 "Temporarily Down for Maintenance"（V1 觀察） |

---

## 4. 未能驗證的線索

1. **Tatia 1994 譯文**：對 TS 7.1／7.2／7.8 的逐字英譯未取得（V3 書目）。據搜尋摘要，Cambridge JRAS 曾刊書評（URL 名稱含 "pp. xxxxv, 324 … HarperCollins, 1994"）。
2. **Rehat Maryada 的學術詮釋**：常被引用的是 W. H. McLeod 關於 Khalsa Rahit 的專著（如 *Sikhs of the Khalsa: A History of the Khalsa Rahit*, OUP 2003）。此書目來自背景知識，WebSearch 配額用盡，未驗證。
3. **旁遮普文原本**中「ਕੁਰਹਿਤ（kurahit）」「ਤਨਖਾਹ（tankhah）」與英文 "transgressions (tabooed practices)"／"chastisement" 的對應：未讀原文 PDF。
4. **Ps／Kp-a 的作者歸屬**（傳統上歸於 Buddhaghosa 等）與 PTS 英譯書目：背景知識，未驗證。
5. **Maas 2006 瑜伽經校勘本**：只校訂 Samādhipāda（第一章），未涵蓋 2.30–2.32。另有 Maas「經＋Bhāṣya 為同一著作（Pātañjalayogaśāstra）」之說。兩者皆為背景知識（V3），未查證。
6. **Woods 底本**是否讀作 matsyabandhaka：未查 Woods 序言或註腳。
7. **Olivelle 2005 校勘本**的正式出版年與 10.63 校勘讀法：Open Library 年份欄不一致，未讀正文。
8. **《感應篇》「天地／大地」異文**：Kanripo（涵芬樓本）作「大地」，維基文庫作「天地」，未對照掃描影像。
9. **朱熹集注作為元代以後科舉標準**、**《感應篇》成書年代與李昌齡生平**：背景知識，未查證。
10. **84000 授權**（CC BY-NC-ND 3.0）只見搜尋摘要（V3）；**VRI CST4、Kanripo 的整體授權**未查。
11. **SuttaCentral API 的官方文件與使用條款**：未查，只實測端點可用。
12. **Legge 譯文版本**（1861 初版或 1893 修訂二版）：維基文庫註記不明確，兩版譯文可能有差異。

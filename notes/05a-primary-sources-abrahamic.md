# 亞伯拉罕宗教規範：逐字原文、具名譯文、詮釋來源與數位資源盤點（05a）

- 擷取日期：2026-11-17。
- **擷取方法**：所有逐字引文都是用 `curl -s` 直接抓官方或準官方 API 的原始 JSON（Sefaria v3、Quran.com v4、alquran.cloud、bible-api.com、MorphGNT 的 GitHub raw 檔、Tanzil 下載檔），或抓原始 HTML（sunnah.com、vatican.va、newadvent.org 等）後在本機去除標籤再讀。**本次完全沒有使用 WebFetch**，所以沒有經過小模型改寫的風險。
- **證據等級**：V1＝本次實際擷取並讀過全文或相關段落；V2＝只讀到官方目錄或中繼資料（例如 GitHub API 的授權欄位）；V3＝只見於搜尋摘要，或屬於本次未查證的背景知識。V3 一律不當作已讀。
- **粗體記號**：引文中的 `**…**` 是來源 HTML 的 `<b>` 粗體，本筆記刻意保留。在 Sefaria 的 William Davidson 塔木德英譯（Koren Noé 版）裡，**粗體是原文直譯，非粗體是編者補充的解說**。建資料集時必須保留這個區分，否則會把詮釋誤當原文。
- **經文分節警告**：Sefaria 與邁蒙尼德採用希伯來文本的分節。出埃及記「不可貪戀」在 Sefaria 是 **Exodus 20:14**，在基督教英文聖經是 20:17；申命記則是 **Deuteronomy 5:18**，對應英文 5:21。請見 JUD-02。

## 1. 摘要

五個優先項目（ISL-01、ISL-02、JUD-01、JUD-02、CHR-01）都已取得原文、具名譯文，以及至少一個傳統或學術詮釋來源，全部達 V1。補充項目也全部取得。

需要特別留意的發現有六點：

1. Sefaria 和邁蒙尼德用希伯來分節，Exod 20:14 / Deut 5:18 等於英文的 20:17 / 5:21。
2. 同一個 Saheeh International 譯本，在 alquran.cloud 和 Quran.com 上的文字有出入。
3. 伊本・凱西爾的英文節譯本只保留一種意見，阿拉伯原文其實列出多種學者意見（例如孕婦與哺乳者有四說）。
4. Muslim 2605a 裡的「三種情況」是伊本・西哈布本人的話；在 2605b 中則歸給 Umm Kulthum。
5. Koren 塔木德英譯用粗體區分直譯與解說。
6. 天主教「誡命／勸諭」的讀法，只找到路德的轉述，沒有找到天主教一手文獻。

## 2. 逐條原文

---

### ISL-01｜古蘭經 2:183–185（齋戒；病人與旅人的豁免、補齋 qaḍāʾ、贖金 fidya、永久豁免者）

**要點**：經文只說病人與旅人「以其他日數補足」（2:184、2:185），並說「能夠承受者」須付 fidya（2:184）。至於「老人與無法康復者永久豁免、改付 fidya」，是**詮釋層**的內容，出自伊本・阿拔斯的傳述、伊本・凱西爾的經注，以及學者之間的意見分歧，並不是經文明文。

**阿拉伯文原文**［V1；Tanzil 官方下載檔（Uthmani 1.1，`txt-2` 格式，預設參數，不含停頓符號）：https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2&agree=true ；擷取方法：curl 下載原始文字檔］

- 2:183 يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوا۟ كُتِبَ عَلَيْكُمُ ٱلصِّيَامُ كَمَا كُتِبَ عَلَى ٱلَّذِينَ مِن قَبْلِكُمْ لَعَلَّكُمْ تَتَّقُونَ
- 2:184 أَيَّامًا مَّعْدُودَٰتٍ فَمَن كَانَ مِنكُم مَّرِيضًا أَوْ عَلَىٰ سَفَرٍ فَعِدَّةٌ مِّنْ أَيَّامٍ أُخَرَ وَعَلَى ٱلَّذِينَ يُطِيقُونَهُۥ فِدْيَةٌ طَعَامُ مِسْكِينٍ فَمَن تَطَوَّعَ خَيْرًا فَهُوَ خَيْرٌ لَّهُۥ وَأَن تَصُومُوا۟ خَيْرٌ لَّكُمْ إِن كُنتُمْ تَعْلَمُونَ
- 2:185 شَهْرُ رَمَضَانَ ٱلَّذِىٓ أُنزِلَ فِيهِ ٱلْقُرْءَانُ هُدًى لِّلنَّاسِ وَبَيِّنَٰتٍ مِّنَ ٱلْهُدَىٰ وَٱلْفُرْقَانِ فَمَن شَهِدَ مِنكُمُ ٱلشَّهْرَ فَلْيَصُمْهُ وَمَن كَانَ مَرِيضًا أَوْ عَلَىٰ سَفَرٍ فَعِدَّةٌ مِّنْ أَيَّامٍ أُخَرَ يُرِيدُ ٱللَّهُ بِكُمُ ٱلْيُسْرَ وَلَا يُرِيدُ بِكُمُ ٱلْعُسْرَ وَلِتُكْمِلُوا۟ ٱلْعِدَّةَ وَلِتُكَبِّرُوا۟ ٱللَّهَ عَلَىٰ مَا هَدَىٰكُمْ وَلَعَلَّكُمْ تَشْكُرُونَ

**具名英譯：Mohammed Marmaduke William Pickthall**［V1；alquran.cloud API 的 `en.pickthall` 版本，API 中繼資料寫明譯者全名：https://api.alquran.cloud/v1/surah/2/en.pickthall?offset=182&limit=3 ；擷取方法：API 原始文字］

> 183: O ye who believe! Fasting is prescribed for you, even as it was prescribed for those before you, that ye may ward off (evil);
> 184: (Fast) a certain number of days; and (for) him who is sick among you, or on a journey, (the same) number of other days; and for those who can afford it there is a ransom: the feeding of a man in need - but whoso doeth good of his own accord, it is better for him: and that ye fast is better for you if ye did but know -
> 185: The month of Ramadan in which was revealed the Qur'an, a guidance for mankind, and clear proofs of the guidance, and the Criterion (of right and wrong). And whosoever of you is present, let him fast the month, and whosoever of you is sick or on a journey, (let him fast the same) number of other days. Allah desireth for you ease; He desireth not hardship for you; and (He desireth) that ye should complete the period, and that ye should magnify Allah for having guided you, and that peradventure ye may be thankful.

**對照譯本（2:184 一節；顯示譯文如何嵌入詮釋）**：

- Saheeh International（alquran.cloud `en.sahih`）［V1；https://api.alquran.cloud/v1/surah/2/en.sahih?offset=182&limit=3 ］："[Fasting for] a limited number of days. So whoever among you is ill or on a journey [during them] - then an equal number of days [are to be made up]. And upon those who are able [to fast, but with hardship] - a ransom [as substitute] of feeding a poor person [each day]. And whoever volunteers excess - it is better for him. But to fast is best for you, if you only knew."
- Saheeh International（Quran.com 資源 id 20）［V1；https://api.quran.com/api/v4/verses/by_key/2:184?translations=20,19,85,131&fields=text_uthmani ］："[Fasting for] a limited number of days. So whoever among you is ill or on a journey [during them] - then an equal number of other days [are to be made up]. And upon those who are able [to fast, but with hardship] - a ransom [as substitute] of feeding a poor person [each day]. And whoever volunteers good [i.e., excess] - it is better for him. But to fast is best for you, if you only knew."
- M.A.S. Abdel Haleem（Quran.com 資源 id 85；輸出被截斷，只取得前段）［V1，部分］："Fast for a specific number of days, but if one of you is ill, or on a journey, on other days later. For those who can fast only with extreme difficulty, there is a way to compensate- feed a needy person. But if anyone does good of his own accord, it is better for him, and fasting is better for you, if …"

**授權**：

- Tanzil 文本採 Creative Commons Attribution 3.0，並附條款 "Permission is granted to copy and distribute verbatim copies of this text, but CHANGING IT IS NOT ALLOWED." 以及「須標示來源並連結 tanzil.net」［V1；見上方下載檔尾端的版權區塊］。
- Pickthall、Saheeh、Abdel Haleem 的授權本次都沒有在官方頁面查證，請見第 4 節。

**L1 詮釋來源**

1. **伊本・凱西爾《古蘭經注》英文節譯本**（Quran.com 標示為 "Ibn Kathir (Abridged)"，作者 "Hafiz Ibn Kathir"；這個 API 把 2:183–184 合為同一段注釋）［V1；https://api.quran.com/api/v4/tafsirs/169/by_ayah/2:184 ；API 原始文字］。逐字摘錄如下：
   - "Ibn `Abbas then commented, "(This Ayah) was not abrogated, it is for the old man and the old woman who are able to fast with difficulty, but choose instead to feed a poor person for every day (they do not fast)." … So the abrogation here applies to the healthy person, who is not traveling and who has to fast …"
   - "As for the old man (and woman) who cannot fast, he is allowed to abstain from fasting and does not have to fast another day instead, because he is not likely to improve and be able to fast other days. So he is required to pay a Fidyah for every day missed."
   - "The same ruling applies for the pregnant and breast-feeding women if they fear for themselves or their children or fetuses. In this case, they pay the Fidyah and do not have to fast other days in place of the days that they missed."
   - 注 2:185 的部分［V1；https://api.quran.com/api/v4/tafsirs/169/by_ayah/2:185 ］："This Ayah indicates that ill persons who are unable to fast or fear harm by fasting, and the traveler, are all allowed to break the fast. When one does not fast in this case, he is obliged to fast other days instead." 以及 "As for making up for missed fasting days, it is not required to be consecutive. One may do so consecutively or not consecutively."
2. **伊本・凱西爾阿拉伯原文**（Quran.com tafsir id 14）［V1；https://api.quran.com/api/v4/tafsirs/14/by_ayah/2:184 ］。逐字摘錄如下：
   - 病人與旅人："أي : المريض والمسافر لا يصومان في حال المرض والسفر ; لما في ذلك من المشقة عليهما ، بل يفطران ويقضيان بعدة ذلك من أيام أخر ."
   - 老人："وأما الشيخ الفاني [ الهرم ] الذي لا يستطيع الصيام فله أن يفطر ولا قضاء عليه ، لأنه ليست له حال يصير إليها يتمكن فيها من القضاء ، ولكن هل يجب عليه [ إذا أفطر ] أن يطعم عن كل يوم مسكينا إذا كان ذا جدة ؟ فيه قولان للعلماء ، أحدهما : لا يجب عليه إطعام ; لأنه ضعيف عنه لسنه ، فلم يجب عليه فدية كالصبي ; لأن الله لا يكلف نفسا إلا وسعها ، وهو أحد قولي الشافعي . والثاني وهو الصحيح ، وعليه أكثر العلماء : أنه يجب عليه فدية عن كل يوم …"
   - 孕婦與哺乳者："الحامل والمرضع ، إذا خافتا على أنفسهما أو ولديهما ، ففيهما خلاف كثير بين العلماء ، فمنهم من قال : يفطران ويفديان ويقضيان . وقيل : يفديان فقط ، ولا قضاء . وقيل : يجب القضاء بلا فدية . وقيل : يفطران ، ولا فدية ولا قضاء ."
3. **聖訓（伴侶傳述的經注）**：
   - Sahih al-Bukhari 4505（伊本・阿拔斯：此節未被廢止，適用於年老體衰者）［V1；https://sunnah.com/bukhari:4505 ；原始 HTML］。阿拉伯文："…عَنْ عَطَاءٍ ، سَمِعَ ابْنَ عَبَّاسٍ ، يَقْرَأُ {وَعَلَى الَّذِينَ يُطَوَّقُونَهُ فِدْيَةٌ طَعَامُ مِسْكِينٍ} . قَالَ ابْنُ عَبَّاسٍ لَيْسَتْ بِمَنْسُوخَةٍ، هُوَ الشَّيْخُ الْكَبِيرُ وَالْمَرْأَةُ الْكَبِيرَةُ لاَ يَسْتَطِيعَانِ أَنْ يَصُومَا، فَلْيُطْعِمَانِ مَكَانَ كُلِّ يَوْمٍ مِسْكِينًا ." 英文（sunnah.com）："Narrated 'Ata: That he heard Ibn `Abbas reciting the Divine Verse:-- "And for those who can fast they had a choice either fast, or feed a poor for every day.." (2.184) Ibn `Abbas said, "This Verse is not abrogated, but it is meant for old men and old women who have no strength to fast, so they should feed one poor person for each day of fasting (instead of fasting)." 編號：Reference : Sahih al-Bukhari 4505｜In-book reference : Book 65, Hadith 32｜USC-MSA web (English) reference : Vol. 6, Book 60, Hadith 32 (deprecated numbering scheme)。
   - Sahih al-Bukhari 4507（Salama ibn al-Akwaʿ：此節已被下一節廢止）［V1；https://sunnah.com/bukhari:4507 ］："When the Divine Revelation: "For those who can fast, they had a choice either fast, or feed a poor for every day," (2.184) was revealed, it was permissible for one to give a ransom and give up fasting, till the Verse succeeding it was revealed and abrogated it." 阿拉伯文作 "{وَعَلَى الَّذِينَ يُطِيقُونَهُ فِدْيَةٌ طَعَامُ مِسْكِينٍ}"。

**譯文與異文注意事項**

- **讀法異文**（V1，見上方各原文）：sunnah.com 收錄的 Bukhari 4505 阿拉伯文，讓伊本・阿拔斯讀作 **يُطَوَّقُونَهُ**（yuṭawwaqūnahu）；通行經文是 **يُطِيقُونَهُ**（yuṭīqūnahu）。但伊本・凱西爾阿拉伯文電子版在引用同一條 Bukhari 傳述時，寫的卻是 "وعلى الذين يطيقونه"。也就是說，兩個數位版本對同一傳述的讀法記錄不一致。由於伊本・阿拔斯的論證正好依賴這個讀法，正式引用前應核對印刷本。
- **節譯本與原文的落差**（V1，比對上方兩段）：英文節譯本把孕婦與哺乳者寫成單一結論（付 fidya、不必補齋）；阿拉伯原文其實列出四種學者意見。英文本也把老人寫成 "is required to pay a Fidyah"；原文則提出兩種意見，並把「須付」標為較正確且為多數學者所持的立場（وهو الصحيح، وعليه أكثر العلماء）。
- **譯文嵌入詮釋**（V1）：Pickthall 把 يُطِيقُونَهُ 譯為 "those who can afford it"，Saheeh 譯為 "those who are able [to fast, but with hardship]"（方括號內是補充），Abdel Haleem 譯為 "can fast only with extreme difficulty"。Bukhari 英譯則寫成 "they had a choice either fast, or feed…"。以上譯法都已經選定了一種詮釋（或是「早期可選擇、後被廢止」，或是「伊本・阿拔斯的老人說」）。
- 同一個 Saheeh 譯本，在兩個 API 的文字不同（"an equal number of days" 對 "an equal number of other days"；"volunteers excess" 對 "volunteers good [i.e., excess]"）［V1］。推論：兩站採用的修訂版本不同。資料集應記錄 API 來源與擷取日期。
- 阿拉伯文編碼差異：alquran.cloud 的 `quran-uthmani`、Quran.com 的 `text_uthmani` 和 Tanzil 預設下載檔，三者在 26 節中有 24 節的位元組不一致［V1，自動比對］。抽查 2:184 後，差異在於停頓符號（ۚ ۖ）與 tanwīn 的字形編碼（例如 أَيَّامًۭا 對 أَيَّامًا），不是詞彙差異。我沒有逐字元比對全部經節。

**未找到**：「慢性病、無望痊癒者」（مريض لا يرجى برؤه）的明文規則，在本次擷取的經注段落中沒有出現；fidya 的具體份量（如一 mudd 或半 ṣāʿ）也沒有取得相應的法學文獻。

---

### ISL-02｜古蘭經 5:6（小淨 wuḍūʾ 與土淨 tayammum）

**要點**：經文本身列出兩類條件，一是「生病或旅行」，二是「……而找不到水」，在這些情況下以「潔淨的地面」（صَعِيدًا طَيِّبًا）擦臉和手。至於「疾病本身即使有水也可以用土淨」「做法是拍一次地、擦臉和手」「土淨在效力上等同水淨」等細節，則來自經注與聖訓。

**阿拉伯文**［V1；Tanzil 下載檔，同上］
يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوٓا۟ إِذَا قُمْتُمْ إِلَى ٱلصَّلَوٰةِ فَٱغْسِلُوا۟ وُجُوهَكُمْ وَأَيْدِيَكُمْ إِلَى ٱلْمَرَافِقِ وَٱمْسَحُوا۟ بِرُءُوسِكُمْ وَأَرْجُلَكُمْ إِلَى ٱلْكَعْبَيْنِ وَإِن كُنتُمْ جُنُبًا فَٱطَّهَّرُوا۟ وَإِن كُنتُم مَّرْضَىٰٓ أَوْ عَلَىٰ سَفَرٍ أَوْ جَآءَ أَحَدٌ مِّنكُم مِّنَ ٱلْغَآئِطِ أَوْ لَٰمَسْتُمُ ٱلنِّسَآءَ فَلَمْ تَجِدُوا۟ مَآءً فَتَيَمَّمُوا۟ صَعِيدًا طَيِّبًا فَٱمْسَحُوا۟ بِوُجُوهِكُمْ وَأَيْدِيكُم مِّنْهُ مَا يُرِيدُ ٱللَّهُ لِيَجْعَلَ عَلَيْكُم مِّنْ حَرَجٍ وَلَٰكِن يُرِيدُ لِيُطَهِّرَكُمْ وَلِيُتِمَّ نِعْمَتَهُۥ عَلَيْكُمْ لَعَلَّكُمْ تَشْكُرُونَ

**具名英譯：Pickthall**［V1；https://api.alquran.cloud/v1/surah/5/en.pickthall?offset=5&limit=1 ］
> O ye who believe! When ye rise up for prayer, wash you [sic] faces, and your hands up to the elbows, and lightly rub your heads and (wash) your feet up to the ankles. And if ye are unclean, purify yourselves. And if ye are sick or on a journey, or one of you cometh from the closet, or ye have had contact with women, and ye find not water, then go to clean, high ground and rub your faces and your hands with some of it. Allah would not place a burden on you, but He would purify you and would perfect His grace upon you, that ye may give thanks.

對照 Saheeh International（alquran.cloud）［V1；https://api.alquran.cloud/v1/surah/5/en.sahih?offset=5&limit=1 ］："… then seek clean earth and wipe over your faces and hands with it. Allah does not intend to make difficulty for you …"

**L1 詮釋來源**

1. 伊本・凱西爾英文節譯本，注 5:6［V1；https://api.quran.com/api/v4/tafsirs/169/by_ayah/5:6 ］。逐字：
   - 段落標題："Performing Tayammum with Clean earth When There is no Water and When One is Ill"
   - "We discussed all of this in Surat An-Nisa', and thus we do not need to repeat it here."（注：詳細討論在 4:43 的注釋，本次未擷取。）
   - "This is why He allowed you to use Tayammum when you are ill and when you do not find water, to make things comfortable for you and as mercy for you. Allah made Tayammum in place of Wudu', and Allah made it the same as ablution with water for the one who it is legitimate for, except for certain things, as we mentioned before. For example; Tayammum only involves one strike with the hand on the sand and wiping the face and hands."
2. Sahih al-Bukhari 338（ʿAmmār；土淨的做法）［V1；https://sunnah.com/bukhari:338 ］。英文："'It would have been sufficient for you to do like this.' The Prophet then stroked lightly the earth with his hands and then blew off the dust and passed his hands over his face and hands." 阿拉伯文："إِنَّمَا كَانَ يَكْفِيكَ هَكَذَا ‏"‏‏.‏ فَضَرَبَ النَّبِيُّ صلى الله عليه وسلم بِكَفَّيْهِ الأَرْضَ، وَنَفَخَ فِيهِمَا ثُمَّ مَسَحَ بِهِمَا وَجْهَهُ وَكَفَّيْهِ"。編號：Book 7, Hadith 5；USC-MSA Vol. 1, Book 7, Hadith 334。頁面上的傳述者行原樣為 "Narrated `Abdur Rahman bin Abza [??]:"。
3. Sunan Abi Dawud 334（ʿAmr ibn al-ʿĀṣ 在寒夜怕洗浴致死而改用土淨）［V1；https://sunnah.com/abudawud:334 ；網站標示 Grade: Sahih (Al-Albani)］："I had a sexual dream on a cold night in the battle of Dhat as-Salasil. I was afraid, if I washed I would die. I, therefore, performed tayammum and led my companions in the dawn prayer. … The Messenger of Allah (ﷺ) laughed and did not say anything."
4. Sunan Abi Dawud 336（頭部受傷者沐浴後死亡）［V1；https://sunnah.com/abudawud:336 ］："They killed him, may Allah kill them! Could they not ask when they did not know? The cure for ignorance is inquiry. It was enough for him to perform tayammum and to pour some drops of water or bind a bandage over the wound …"。**分級**：網站列出 "حسن دون قوله إنما كان يكفيه (الألباني)"，意思是阿爾巴尼評為 ḥasan，**但「只要做土淨就足夠」這一句除外**。因此，以這條聖訓支持「疾病可用土淨」時，必須附上這項分級保留。

**注意事項**：Pickthall 把 صَعِيدًا طَيِّبًا 譯為 "clean, high ground"，Saheeh 譯為 "clean earth"，伊本・凱西爾的英文節譯寫 "sand"。用哪個詞，取決於 ṣaʿīd 的詮釋。وَأَرْجُلَكُمْ（腳：洗或抹）的讀法爭議本次沒有查證，見第 4 節。

---

### JUD-01｜安息日：出 20:8–11；申 5:12–15；《巴比倫塔木德》Yoma 85a–b；Mishnah Yoma 8:6；Mishnah Shabbat 7:2

**要點**：

- 出埃及記以「創造」為理由（神六日造天地，第七日安息）；申命記以「出埃及」為理由（你曾在埃及作奴僕），並多了「使你的僕婢可以和你一樣安息」。開頭動詞也不同：出埃及記用 זָכוֹר（記念），申命記用 שָׁמוֹר（守）。
- 塔木德 Yoma 85b 中，Shmuel 從利 18:5「人遵行就必因此活著」推出「保命優先於安息日」（ולא שימות בהם），並明確適用於**不確定**的危險。
- Mishnah Shabbat 7:2 列出 39 類「主要工作」（אבות מלאכות），這是經文「不可做任何工」在詮釋傳統中擴展成類目清單的例子。

**希伯來文**［V1；Sefaria「Tanach with Nikkud」，授權 Public Domain，來源 tanach.us；https://www.sefaria.org/api/v3/texts/Exodus.20.8-11?version=hebrew%7CTanach%20with%20Nikkud ；API 原始文字。注意：此版本在 20:8–10 與 5:12 的節尾沒有 sof pasuq（׃），以下照錄］

- 出 20:8 זָכוֹר אֶת־יוֹם הַשַּׁבָּת לְקַדְּשׁוֹ
- 20:9 שֵׁשֶׁת יָמִים תַּעֲבֹד וְעָשִׂיתָ כָּל־מְלַאכְתֶּךָ
- 20:10 וְיוֹם הַשְּׁבִיעִי שַׁבָּת לַיהוָה אֱלֹהֶיךָ לֹא־תַעֲשֶׂה כָל־מְלָאכָה אַתָּה וּבִנְךָ־וּבִתֶּךָ עַבְדְּךָ וַאֲמָתְךָ וּבְהֶמְתֶּךָ וְגֵרְךָ אֲשֶׁר בִּשְׁעָרֶיךָ
- 20:11 כִּי שֵׁשֶׁת־יָמִים עָשָׂה יְהוָה אֶת־הַשָּׁמַיִם וְאֶת־הָאָרֶץ אֶת־הַיָּם וְאֶת־כָּל־אֲשֶׁר־בָּם וַיָּנַח בַּיּוֹם הַשְּׁבִיעִי עַל־כֵּן בֵּרַךְ יְהוָה אֶת־יוֹם הַשַּׁבָּת וַיְקַדְּשֵׁהוּ׃
- 申 5:12 שָׁמוֹר אֶת־יוֹם הַשַׁבָּת לְקַדְּשׁוֹ כַּאֲשֶׁר צִוְּךָ יְהוָה אֱלֹהֶיךָ
- 5:13 שֵׁשֶׁת יָמִים תַּעֲבֹד וְעָשִׂיתָ כָּל־מְלַאכְתֶּךָ׃
- 5:14 וְיוֹם הַשְּׁבִיעִי שַׁבָּת לַיהוָה אֱלֹהֶיךָ לֹא תַעֲשֶׂה כָל־מְלָאכָה אַתָּה וּבִנְךָ־וּבִתֶּךָ וְעַבְדְּךָ־וַאֲמָתֶךָ וְשׁוֹרְךָ וַחֲמֹרְךָ וְכָל־בְּהֶמְתֶּךָ וְגֵרְךָ אֲשֶׁר בִּשְׁעָרֶיךָ לְמַעַן יָנוּחַ עַבְדְּךָ וַאֲמָתְךָ כָּמוֹךָ׃
- 5:15 וְזָכַרְתָּ כִּי־עֶבֶד הָיִיתָ בְּאֶרֶץ מִצְרַיִם וַיֹּצִאֲךָ יְהוָה אֱלֹהֶיךָ מִשָּׁם בְּיָד חֲזָקָה וּבִזְרֹעַ נְטוּיָה עַל־כֵּן צִוְּךָ יְהוָה אֱלֹהֶיךָ לַעֲשׂוֹת אֶת־יוֹם הַשַׁבָּת׃

**具名英譯：The Holy Scriptures: A New Translation (JPS 1917)**［V1；Sefaria 標示授權 Public Domain；https://www.sefaria.org/api/v3/texts/Exodus.20.2-17?version=english%7CThe%20Holy%20Scriptures%3A%20A%20New%20Translation%20(JPS%201917) 以及 Deuteronomy.5.12-21 的同類請求］

> Ex 20:8 Remember the sabbath day, to keep it holy. 9 Six days shalt thou labour, and do all thy work; 10 but the seventh day is a sabbath unto the LORD thy God, in it thou shalt not do any manner of work, thou, nor thy son, nor thy daughter, nor thy man-servant, nor thy maid-servant, nor thy cattle, nor thy stranger that is within thy gates; 11 for in six days the LORD made heaven and earth, the sea, and all that in them is, and rested on the seventh day; wherefore the LORD blessed the sabbath day, and hallowed it.
>
> Dt 5:12 Observe the sabbath day, to keep it holy, as the LORD thy God commanded thee. 13 Six days shalt thou labour, and do all thy work; 14 but the seventh day is a sabbath unto the LORD thy God, in it thou shalt not do any manner of work, thou, nor thy son, nor thy daughter, nor thy man-servant, nor thy maid-servant, nor thine ox, nor thine ass, nor any of thy cattle, nor thy stranger that is within thy gates; that thy man-servant and thy maid-servant may rest as well as thou. 15 And thou shalt remember that thou was [sic] a servant in the land of Egypt, and the LORD thy God brought thee out thence by a mighty hand and by an outstretched arm; therefore the LORD thy God commanded thee to keep the sabbath day.

（Sefaria 目前預設的英譯是 "THE JPS TANAKH: Gender-Sensitive Edition"，授權 CC-BY-NC［V1］。例如申 5:15 譯為 "Remember that you were a slave in the land of Egypt and the ETERNAL your God freed you from there …"。）

**Yoma 85a–b**［V1；Sefaria「William Davidson Edition - Vocalized Aramaic / - English」，授權 CC-BY-NC，來源 Koren Noé 版；https://www.sefaria.org/api/v3/texts/Yoma.85a?version=source&version=english 、 https://www.sefaria.org/api/v3/texts/Yoma.85b?version=source&version=english ；API 原始文字；角括號內為 Sefaria 段號］

- 85a〈13〉 וּכְבָר הָיָה רַבִּי יִשְׁמָעֵאל וְרַבִּי עֲקִיבָא וְרַבִּי אֶלְעָזָר בֶּן עֲזַרְיָה מְהַלְּכִין בַּדֶּרֶךְ, וְלֵוִי הַסַּדָּר וְרַבִּי יִשְׁמָעֵאל בְּנוֹ שֶׁל רַבִּי אֶלְעָזָר בֶּן עֲזַרְיָה מְהַלְּכִין אַחֲרֵיהֶן. נִשְׁאֲלָה שְׁאֵלָה זוֹ בִּפְנֵיהֶם: מִנַּיִין לְפִקּוּחַ נֶפֶשׁ שֶׁדּוֹחֶה אֶת הַשַּׁבָּת?
  - 英："… **This question was asked before them: From where** is it derived **that saving a life overrides Shabbat?**"
- 85b〈3〉 רַבִּי שִׁמְעוֹן בֶּן מְנַסְיָא אוֹמֵר: ״וְשָׁמְרוּ בְנֵי יִשְׂרָאֵל אֶת הַשַּׁבָּת״, אָמְרָה תּוֹרָה: חַלֵּל עָלָיו שַׁבָּת אַחַת כְּדֵי שֶׁיִּשְׁמוֹר שַׁבָּתוֹת הַרְבֵּה. אָמַר רַב יְהוּדָה אָמַר שְׁמוּאֵל: אִי הֲוַאי הָתָם, הֲוָה אָמֵינָא דִּידִי עֲדִיפָא מִדִּידְהוּ: ״וְחַי בָּהֶם״ — וְלֹא שֶׁיָּמוּת בָּהֶם.
  - 英："**Rabbi Shimon ben Menasya said:** It is stated: **“And the children of Israel shall keep Shabbat,** to observe Shabbat” (Exodus 31:16).** The Torah said: Desecrate one Shabbat on his behalf so he will observe many Shabbatot. Rav Yehuda said** that **Shmuel said: If I would** have been **there** among those Sages who debated this question, **I would have said** that **my proof is preferable to theirs,** as it states: “You shall keep My statutes and My ordinances, which a person shall do **and live by them”** (Leviticus 18:5), **and not that he** should **die by them.** In all circumstances, one must take care not to die as a result of fulfilling the mitzvot."（最後一句沒有粗體，是英譯編者的解說，不是原文。）
- 85b〈6〉 וְכוּלְּהוּ אַשְׁכְּחַן וַדַּאי, סָפֵק מְנָא לַן? וְדִשְׁמוּאֵל, וַדַּאי לֵית לֵיהּ פִּירְכָא. …
  - 英："**And for all** the other arguments as well, **we** have **found** proofs for saving a life from **certain** danger. But for cases of uncertainty, **from where do we** derive this? … the proof **that Shmuel** brought … **there is certainly no refutation.** …"

**Mishnah Yoma 8:6（「凡涉及生命的不確定，皆優先於安息日」）**［V1；希伯來文 Torat Emet 357（PD），英文 William Davidson（CC-BY-NC）；https://www.sefaria.org/api/v3/texts/Mishnah_Yoma.8.6?version=source&version=english ］
"… וְעוֹד אָמַר רַבִּי מַתְיָא בֶן חָרָשׁ, הַחוֹשֵׁשׁ בִּגְרוֹנוֹ, מַטִּילִין לוֹ סַם בְּתוֹךְ פִּיו בְּשַׁבָּת, מִפְּנֵי שֶׁהוּא סְפֵק נְפָשׁוֹת, וְכָל סְפֵק נְפָשׁוֹת דּוֹחֶה אֶת הַשַּׁבָּת:" — 英："… **And** a case of **uncertainty** concerning a **life-threatening** situation **overrides Shabbat.**"

**Mishnah Shabbat 7:2（39 類主要工作）**［V1；希伯來文 Torat Emet 357（PD）；英文 William Davidson Edition - English（CC-BY-NC）；https://www.sefaria.org/api/v3/texts/Mishnah_Shabbat.7.2?version=source&version=english ］

אֲבוֹת מְלָאכוֹת אַרְבָּעִים חָסֵר אֶחָת. הַזּוֹרֵעַ. וְהַחוֹרֵשׁ. וְהַקּוֹצֵר. וְהַמְעַמֵּר. הַדָּשׁ. וְהַזּוֹרֶה. הַבּוֹרֵר. הַטּוֹחֵן. וְהַמְרַקֵּד. וְהַלָּשׁ. וְהָאוֹפֶה. הַגּוֹזֵז אֶת הַצֶּמֶר. הַמְלַבְּנוֹ. וְהַמְנַפְּצוֹ. וְהַצּוֹבְעוֹ. וְהַטּוֹוֶה. וְהַמֵּסֵךְ. וְהָעוֹשֶׂה שְׁנֵי בָתֵּי נִירִין. וְהָאוֹרֵג שְׁנֵי חוּטִין. וְהַפּוֹצֵעַ שְׁנֵי חוּטִין. הַקּוֹשֵׁר. וְהַמַּתִּיר. וְהַתּוֹפֵר שְׁתֵּי תְפִירוֹת. הַקּוֹרֵעַ עַל מְנָת לִתְפֹּר שְׁתֵּי תְפִירוֹת. הַצָּד צְבִי. הַשּׁוֹחֲטוֹ. וְהַמַּפְשִׁיטוֹ. הַמּוֹלְחוֹ, וְהַמְעַבֵּד אֶת עוֹרוֹ. וְהַמּוֹחֲקוֹ. וְהַמְחַתְּכוֹ. הַכּוֹתֵב שְׁתֵּי אוֹתִיּוֹת. וְהַמּוֹחֵק עַל מְנָת לִכְתֹּב שְׁתֵּי אוֹתִיּוֹת. הַבּוֹנֶה. וְהַסּוֹתֵר. הַמְכַבֶּה. וְהַמַּבְעִיר. הַמַּכֶּה בַפַּטִּישׁ. הַמּוֹצִיא מֵרְשׁוּת לִרְשׁוּת. הֲרֵי אֵלּוּ אֲבוֹת מְלָאכוֹת אַרְבָּעִים חָסֵר אֶחָת:

英文（節錄；全文見 URL）："This fundamental mishna enumerates those who perform the **primary categories of labor** prohibited on Shabbat, which number **forty-less-one.** They are grouped in accordance with their function: **One who sows, and one who plows, and one who reaps, and one who gathers** sheaves into a pile, **and one who threshes,** … **One who strikes** a blow **with a hammer** to complete the production process of a vessel (Rabbeinu Ḥananel), **and one who carries out** an object **from domain to domain.** All **these are primary categories of labor,** and they number **forty-less-one.**"（第一句和 "(Rabbeinu Ḥananel)" 都是英譯編者的解說層。）

**推論**：經文（出 20:10、申 5:14）只說 לֹא־תַעֲשֶׂה כָל־מְלָאכָה（不可做任何工）；「39 類」以及「生命優先」的推導，都屬於拉比詮釋層。資料集應把兩者分成不同層級記錄。

**未找到**：Shabbat 73a–b 及 49b 對 39 類來源的討論（例如與會幕工作的關聯）本次沒有擷取。

---

### JUD-02｜「不可貪戀」：出 20:17（希伯來分節 20:14）、申 5:21（希伯來分節 5:18）；十誡編號傳統；邁蒙尼德

**經文分節**（V1）：

- Sefaria 的 MAM 與「Tanach with Nikkud」版本都把四條短誡合為 Exodus 20:13，「不可貪戀」為 20:14，而 Sefaria 的 Exodus 20:17 是「摩西對百姓說……」（等於英文 20:20）。申命記同理：5:17 為四短誡，5:18 為貪戀。
- 依據：Sefaria API 回傳的 Exodus.20.2-17 與 Deuteronomy.5.12-21［V1；https://www.sefaria.org/api/v3/texts/Exodus.20.2-17?version=source ］。
- 世界英文聖經（WEB）則採基督教分節：Exodus 20:17、Deuteronomy 5:21 為貪戀［V1；https://bible-api.com/exodus+20:13-17?translation=web 、 https://bible-api.com/deuteronomy+5:17-21?translation=web ］。
- 邁蒙尼德自己引用時寫「(שמות כ יד) (דברים ה יח)」，也就是希伯來分節［V1，見下文］。

**希伯來文**（Tanach with Nikkud，PD）［V1；https://www.sefaria.org/api/v3/texts/Exodus.20.14?version=hebrew%7CTanach%20with%20Nikkud ；Deuteronomy.5.18 同］

- 出 20:14（英 20:17）：לֹא תַחְמֹד בֵּית רֵעֶךָ לֹא־תַחְמֹד אֵשֶׁת רֵעֶךָ וְעַבְדּוֹ וַאֲמָתוֹ וְשׁוֹרוֹ וַחֲמֹרוֹ וְכֹל אֲשֶׁר לְרֵעֶךָ׃
- 申 5:18（英 5:21）：וְלֹא תַחְמֹד אֵשֶׁת רֵעֶךָ וְלֹא תִתְאַוֶּה בֵּית רֵעֶךָ שָׂדֵהוּ וְעַבְדּוֹ וַאֲמָתוֹ שׁוֹרוֹ וַחֲמֹרוֹ וְכֹל אֲשֶׁר לְרֵעֶךָ׃
- MAM 版（Miqra according to the Masorah，CC-BY-SA）在兩處都標示段落分隔 {ס}：出埃及記在 "לֹ֥א תַחְמֹ֖ד בֵּ֣ית רֵעֶ֑ךָ {ס}" 之後；申命記在 "וְלֹ֥א תַחְמֹ֖ד אֵ֣שֶׁת רֵעֶ֑ךָ {ס}" 之後［V1］。另外，MAM 版的十誡帶有雙重 cantillation 符號，字面上會出現重疊的重音符；需要乾淨文本時，建議改用 Nikkud 版。

**具名英譯：JPS 1917（PD）**［V1］

- Ex 20:14 (=Eng 20:17)："Thou shalt not covet thy neighbour’s house; thou shalt not covet thy neighbour’s wife, nor his man-servant, nor his maid-servant, nor his ox, nor his ass, nor any thing that is thy neighbour’s."
- Dt 5:18 (=Eng 5:21)："Neither shalt thou covet thy neighbour’s wife; neither shalt thou desire thy neighbour’s house, his field, or his man-servant, or his maid-servant, his ox, or his ass, or any thing that is thy neighbour’s."
- WEB（PD）［V1］：Ex 20:17 "You shall not covet your neighbor’s house. You shall not covet your neighbor’s wife, nor his male servant, nor his female servant, nor his ox, nor his donkey, nor anything that is your neighbor’s."；Dt 5:21 "You shall not covet your neighbor’s wife. Neither shall you desire your neighbor’s house, his field, or his male servant, or his female servant, his ox, or his donkey, or anything that is your neighbor’s."

**措辭差異**（V1，直接比對上方希伯來文）：

1. 順序：出埃及記是「房屋」在先、「妻子」在後；申命記是「妻子」在先、「房屋」在後。
2. 申命記第二個動詞改為 **תִתְאַוֶּה**（渴望、欲求），出埃及記兩處都用 תַחְמֹד。
3. 申命記多了 **שָׂדֵהוּ**（他的田地）。
4. 申命記開頭加了連接詞 וְ。
5. 順帶一提：在「作假見證」一條，出埃及記作 עֵד שָׁקֶר，申命記作 עֵד שָׁוְא［V1，MAM 版］。

**十誡編號傳統**

| 傳統 | 劃分方式（只寫來源中實際讀到的內容） | 來源 | 證據 |
|---|---|---|---|
| 猶太（Mekhilta de-Rabbi Yishmael） | 十言分刻兩版、各五條。「אָנֹכִי יי אֱלֹהֶיךָ」（我是耶和華你的神）與「לֹא תִרְצָח」相對；「כַּבֵּד אֶת אָבִיךָ」與「לֹא תַחְמֹד」相對。也就是說，「我是……」算第一言，「不可貪戀」整句算第十言。〈21〉段結尾為「לְכָךְ נִתְּנוּ עֲשֶׂרֶת הַדִּבְּרוֹת, חֲמִשָּׁה עַל לוּחַ זֶה, וַחֲמִשָּׁה עַל לוּחַ זֶה. דִּבְרֵי רַבִּי חֲנַנְיָה בֶן גַּמְלִיאֵל」，即這段話歸於 R. Ḥanina b. Gamliel | Mekhilta DeRabbi Yishmael, Tractate Bachodesh 8，段〈16〉與〈21〉：https://www.sefaria.org/api/v3/texts/Mekhilta_DeRabbi_Yishmael%2C_Tractate_Bachodesh.8?version=source&version=english （希伯來文 Beeri ed., Koren 2019, CC-BY-NC；英譯 Shraga Silverstein, CC-BY） | V1 |
| Josephus（Whiston 譯） | "The first commandment teaches us that there is but one God, and that we ought to worship him only. The second commands us not to make the image of any living creature to worship it. The third, that we must not swear by God in a false matter. The fourth, that we must keep the seventh day … The fifth, that we must honor our parents. The sixth that we must abstain from murder. The seventh that we must not commit adultery. The eighth, that we must not be guilty of theft. The ninth, that we must not bear false witness. The tenth, that we must not admit of the desire of any thing that is another's." | Antiquities 3.5.5（Whiston 分段）：https://sacred-texts.com/jud/josephus/ant-3.htm | V1 |
| 改革宗（Westminster Shorter Catechism） | "Q. 45. Which is the first commandment? A. The first commandment is, Thou shalt have no other gods before me." "Q. 49. Which is the second commandment? A. The second commandment is, Thou shalt not make unto thee any graven image …" | https://opc.org/sc.html | V1（只讀到第一、第二誡；第十誡的條文沒有出現在擷取輸出中） |
| 天主教（奧古斯丁）、路德宗、東正教、改革宗的總述 | CCC 2066："The division and numbering of the Commandments have varied in the course of history. the present catechism follows the division of the Commandments established by St. Augustine, which has become traditional in the Catholic Church. It is also that of the Lutheran confessions. the Greek Fathers worked out a slightly different division, which is found in the Orthodox Churches and Reformed communities." | https://www.vatican.va/archive/ENG0015/__P78.HTM | V1（這是天主教官方文件對其他傳統的描述；本次沒有取得東正教一手文獻） |
| 路德宗（Luther, Small Catechism） | "The First Commandment. Thou shalt have no other gods." "The Second Commandment. Thou shalt not take the name of the Lord, thy God, in vain." "The Ninth Commandment. Thou shalt not covet thy neighbor’s house." "The Tenth Commandment. Thou shalt not covet thy neighbor’s wife, nor his man-servant, nor his maid-servant, nor his cattle, nor anything that is his." | https://bookofconcord.org/small-catechism/ | V1（網站採用哪個譯本，在擷取的段落中沒有標明） |

**推論**（未經來源直接陳述，請標為推論）：

- 依 Mekhilta 的配對方式，猶太傳統的第二言應包含「不可有別神」與「不可造像」；但本次沒有擷取到 Mekhilta 中段的配對文字。
- 路德的第九、第十誡依出埃及記的順序（先房屋後妻子）。CCC 的第九、第十誡標題本次沒有擷取。

**邁蒙尼德，《Mishneh Torah》Hilchot Gezelah va-Avedah 1:9–12**［V1；希伯來文 Torat Emet 363（PD）；英譯 "Mishneh Torah, trans. by Eliyahu Touger. Jerusalem, Moznaim Pub. c1986-c2007"，Sefaria 標示 CC-BY-NC；https://www.sefaria.org/api/v3/texts/Mishneh_Torah%2C_Robbery_and_Lost_Property.1.9-12?version=source&version=english ；API 原始文字］

- 1:9 כָּל הַחוֹמֵד עַבְדּוֹ אוֹ אֲמָתוֹ אוֹ בֵּיתוֹ וְכֵלָיו שֶׁל חֲבֵרוֹ אוֹ דָּבָר שֶׁאֶפְשָׁר לוֹ שֶׁיִּקְנֵהוּ מִמֶּנּוּ וְהִכְבִּיר עָלָיו בְּרֵעִים וְהִפְצִיר בּוֹ עַד שֶׁלְּקָחוֹ מִמֶּנּוּ אַף עַל פִּי שֶׁנָּתַן לוֹ דָּמִים רַבִּים הֲרֵי זֶה עוֹבֵר בְּלֹא תַּעֲשֶׂה שֶׁנֶּאֱמַר (שמות כ יד) (דברים ה יח) "לֹא תַחְמֹד". וְאֵין לוֹקִין עַל לָאו זֶה מִפְּנֵי שֶׁאֵין בּוֹ מַעֲשֶׂה. וְאֵינוֹ עוֹבֵר בְּלָאו זֶה עַד שֶׁיִּקַּח הַחֵפֶץ שֶׁחָמַד. כָּעִנְיָן שֶׁנֶּאֱמַר (דברים ז כה) "לֹא תַחְמֹד כֶּסֶף וְזָהָב עֲלֵיהֶם וְלָקַחְתָּ לָךְ". חִמּוּד שֶׁיֵּשׁ בּוֹ מַעֲשֶׂה:
- 1:10 כָּל הַמִּתְאַוֶּה בֵּיתוֹ אוֹ אִשְׁתּוֹ וְכֵלָיו שֶׁל חֲבֵרוֹ. וְכֵן כָּל כַּיּוֹצֵא בָּהֶן מִשְּׁאָר דְּבָרִים שֶׁאֶפְשָׁר לוֹ לִקְנוֹתָן מִמֶּנּוּ. כֵּיוָן שֶׁחָשַׁב בְּלִבּוֹ הֵיאַךְ יִקְנֶה דָּבָר זֶה וְנִפְתָּה בְּלִבּוֹ בַּדָּבָר עָבַר בְּלֹא תַּעֲשֶׂה שֶׁנֶּאֱמַר (דברים ה יח) "לֹא תִתְאַוֶּה" וְאֵין תַּאֲוָה אֶלָּא בַּלֵּב בִּלְבַד:
- 1:11 הַתַּאֲוָה מְבִיאָה לִידֵי חִמּוּד וְהַחִמּוּד מֵבִיא לִידֵי גֵּזֶל. שֶׁאִם לֹא רָצוּ הַבְּעָלִים לִמְכֹּר אַף עַל פִּי שֶׁהִרְבָּה לָהֶם בְּדָמִים וְהִפְצִיר בְּרֵעִים יָבוֹא לִידֵי גֵּזֶל שֶׁנֶּאֱמַר (מיכה ב ב) "וְחָמְדוּ בָּתִּים וְגָזָלוּ". וְאִם עָמְדוּ הַבְּעָלִים בְּפָנָיו לְהַצִּיל מָמוֹנָם אוֹ מְנָעוּהוּ מִלִּגְזל יָבוֹא לִידֵי שְׁפִיכוּת דָּמִים. צֵא וּלְמַד מִמַּעֲשֵׂה אַחְאָב וְנָבוֹת:
- 1:12 הָא לָמַדְתָּ שֶׁהַמִּתְאַוֶּה עוֹבֵר בְּלָאו אֶחָד וְהַקּוֹנֶה דָּבָר שֶׁהִתְאַוָּה בְּהֶפְצֵר שֶׁהִפְצִיר בַּבְּעָלִים אוֹ בְּבַקָּשָׁה מֵהֶן עוֹבֵר בִּשְׁנֵי לָאוִין. לְכָךְ נֶאֱמַר (שמות כ יד) (דברים ה יח) "לֹא תַחְמֹד" וְ(דברים ה יח) "לֹא תִתְאַוֶּה". וְאִם גָּזַל עָבַר בִּשְׁלֹשָׁה לָאוִין:

Touger 英譯（逐字）：

> 1:9 Anyone who covets a servant, a maidservant, a house or utensils that belong to a colleague, or any other article that he can purchase from him and pressures him with friends and requests until he agrees to sell it to him, violates a negative commandment,even though he pays much money for it, as Exodus 20:14 states: "Do not covet."The violation of this commandment is not punished by lashes, because it does not involve a deed. One does not violate this commandment until one actually takes the article he covets, as reflected by Deuteronomy 7:25: "Do not covet the gold and silver on these statues and take it for yourself." Implied is that the Hebrew tachmod refers to coveting accompanied by a deed.
> 1:10 Anyone who desires a home, a wife, utensils, or anything else belonging to a colleague that he can acquire from him, violates a negative commandment at the time he thinks in his heart, "How is it possible to acquire this from him?" and his heart is aroused by the matter, as Deuteronomy 5:18 states: "Do not desire...." Desire refers to feelings in the heart alone.
> 1:11 Desire leads to coveting and coveting leads to robbery.For if the owners do not desire to sell despite the offer of much money and many supplications by friends, the person motivated by desire will be moved to robbery, as Michah 2:2 states: "They coveted houses and stole."And if the owner stands up against them to save his property, or in another way prevents the person motivated by desire from robbing, he will be moved to murder. Take, for example, the narrative of Ach'av and Navot.
> 1:12 Thus, we see that a person who desires another person's property violates one negative commandment. One who purchases an object he desires after pressuring the owners and repeatedly asking them, violates two negative commandments. For that reason, the Torah prohibits both desiring and coveting. If he takes the article by robbery, he violates three negative commandments.

（引文中缺空格的地方，例如 "commandment,even"、"covet."The"，都是來源原樣。）

**詮釋要點**（V1，直接依上文）：

- **לא תחמד**：要到實際以施壓等手段取得那件物品才算違反（"ואינו עובר בלאו זה עד שיקח החפץ שחמד"）。
- **לא תתאוה**：只要心裡盤算如何取得、並且動了心，就算違反（"ואין תאוה אלא בלב בלבד"）。
- 文本內部有一處張力：1:9 一方面說這條禁令「因為不涉及行為」所以不受鞭刑（"מפני שאין בו מעשה"），另一方面又要求必須「取得」物品才構成違反。資料集若要形式化，應保留這兩句原文。
- Touger 的 "Implied is that the Hebrew tachmod refers to coveting accompanied by a deed" 是意譯；原文只有 "חִמּוּד שֶׁיֵּשׁ בּוֹ מַעֲשֶׂה"。1:12 的 "For that reason, the Torah prohibits both desiring and coveting" 也是意譯。

**未找到**：斐羅（Philo, De Decalogo）的十誡劃分、東正教一手教理問答、邁蒙尼德 Sefer HaMitzvot 對「我是耶和華」的計數，本次都沒有擷取（見第 4 節）。

---

### CHR-01｜馬太福音 5:38–42（「不要與惡人作對……轉過另一邊臉」）

**希臘文：SBLGNT**［V1；MorphGNT 的 SBLGNT 原始檔 https://raw.githubusercontent.com/morphgnt/sblgnt/master/61-Mt-morphgnt.txt ，取第 4 欄（含標點的文字）依節重組；擷取方法：raw 文字檔（curl）＋awk 依節拼接。原檔在 ῥαπίζει、εἰς、σιαγόνα、δός 前有 ⸀ 符號，這是 SBLGNT 的異文位置標記；異文內容本次沒有擷取。下方先附原樣，再附去除符號的版本］

- 原樣 5:39：ἐγὼ δὲ λέγω ὑμῖν μὴ ἀντιστῆναι τῷ πονηρῷ· ἀλλ’ ὅστις σε ⸀ῥαπίζει ⸀εἰς τὴν δεξιὰν ⸀σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην·
- 去除符號：
  - 5:38 Ἠκούσατε ὅτι ἐρρέθη· Ὀφθαλμὸν ἀντὶ ὀφθαλμοῦ καὶ ὀδόντα ἀντὶ ὀδόντος.
  - 5:39 ἐγὼ δὲ λέγω ὑμῖν μὴ ἀντιστῆναι τῷ πονηρῷ· ἀλλ’ ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην·
  - 5:40 καὶ τῷ θέλοντί σοι κριθῆναι καὶ τὸν χιτῶνά σου λαβεῖν, ἄφες αὐτῷ καὶ τὸ ἱμάτιον·
  - 5:41 καὶ ὅστις σε ἀγγαρεύσει μίλιον ἕν, ὕπαγε μετ’ αὐτοῦ δύο.
  - 5:42 τῷ αἰτοῦντί σε δός, καὶ τὸν θέλοντα ἀπὸ σοῦ δανίσασθαι μὴ ἀποστραφῇς.
- 授權：sblgnt.com 的授權頁現在是「Creative Commons Attribution 4.0 International Public License」［V1；https://sblgnt.com/license/ ］。不過 MorphGNT 的 README 仍寫 "The SBLGNT text itself is subject to the SBLGNT EULA"，而其 morphology 標記採 CC-BY-SA 3.0［V1；https://github.com/morphgnt/sblgnt ］。兩處說法有落差，應以 sblgnt.com 為準並註明。

**具名英譯：World English Bible（WEB，PD）**［V1；https://bible-api.com/matthew+5:38-42?translation=web ；API 標示 "World English Bible | Public Domain"］
> 38 “You have heard that it was said, ‘An eye for an eye, and a tooth for a tooth.’ 39 But I tell you, don’t resist him who is evil; but whoever strikes you on your right cheek, turn to him the other also. 40 If anyone sues you to take away your coat, let him have your cloak also. 41 Whoever compels you to go a mile, go with him two. 42 Give to him who asks you, and don’t turn away him who desires to borrow from you.

對照 KJV（API 標示 Public Domain）［V1；https://bible-api.com/matthew+5:38-42?translation=kjv ］：39 "But I say unto you, That ye resist not evil: but whosoever shall smite thee on thy right cheek, turn to him the other also."

**譯文注意事項**：τῷ πονηρῷ 在 WEB 譯作 "him who is evil"（人），在 KJV 譯作 "evil"（抽象的惡）。推論：這個與格的語法性別有陽性與中性兩種可能，因此譯法已經帶入詮釋。

**彼此分歧的 L1 詮釋傳統**（全部 V1，逐字摘錄）：

1. **奧古斯丁：內在心態說**
   - Letter 138（致 Marcellinus）§13［https://www.newadvent.org/fathers/1102138.htm ；raw HTML］："In fine, that these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men, requiring us, in the inmost heart, to cherish patience along with benevolence, but in the outward action to do that which seems most likely to benefit those whose good we ought to seek, is manifest from the fact that our Lord Jesus Himself … when He was smitten on the face, answered: If I have spoken evil, bear witness of the evil, but if not, why do you smite me? John 18:23"。§9 記載當時的質疑，認為這些誡命 "contrary to the duties and rights of citizens"。
   - Contra Faustum XXII.76［https://www.newadvent.org/fathers/140622.htm ］："If it is supposed that God could not enjoin warfare, because in after times it was said by the Lord Jesus Christ, "I say unto you, That ye resist not evil …" Matthew 5:39 the answer is, that what is here required is not a bodily action, but an inward disposition."
2. **阿奎那與天主教官方立場：「心中預備」＋正當防衛**
   - Summa Theologiae II-II q.40 a.1 ad 2［https://www.newadvent.org/summa/3040.htm ］："Such like precepts, as Augustine observes (De Serm. Dom. in Monte i, 19), should always be borne in readiness of mind, so that we be ready to obey them, and, if necessary, to refrain from resistance or self-defense. Nevertheless it is necessary sometimes for a man to act otherwise for the common good, or for the good of those with whom he is fighting."
   - CCC 2262［https://www.vatican.va/archive/ENG0015/__P7Z.HTM ］："In the Sermon on the Mount, the Lord recalls the commandment, "You shall not kill," and adds to it the proscription of anger, hatred, and vengeance. Going further, Christ asks his disciples to turn the other cheek, to love their enemies. He did not defend himself and told Peter to leave his sword in its sheath."
   - CCC 2265："Legitimate defense can be not only a right but a grave duty for someone responsible for another's life. … those holding legitimate authority have the right to repel by armed force aggressors against the civil community entrusted to their charge."
3. **路德：兩國度＋批判「勸諭」讀法**。《Temporal Authority: To What Extent It Should Be Obeyed》（1523）［https://pages.uoregon.edu/sshoemak/323/texts/luther~1.htm ；raw HTML；**網頁沒有標明譯者與版權**］：
   - 獻辭："… they taught that Christ did not demand these things but merely offered them as advice or counsel to those who would be perfect. … And their poisonous error has spread thus to the whole world until everyone regards these teachings of Christ not as precepts binding on all Christians alike but as mere counsels for the perfect."
   - 正文："Hence, the sophists also say that Christ has thereby abolished the law of Moses. Of such commandments they make "counsels" for the perfect. They divide Christian teaching and Christians into two classes. One part they call the perfect, and assign to it such counsels. The other they call the imperfect, and assign to it the commandments. This they do out of sheer wantonness and caprice, without any scriptural basis."
   - 兩國度："It is to be noted that the two classes of Adam's children-the one in God's kingdom under Christ and the other in the kingdom of the world under governing authority, as was said above-have two kinds of law."
   - 注意：「經院學者把這些話當成勸諭（counsels）」是**路德的論戰性轉述**，不是天主教自己的陳述。
4. **重洗派／門諾會：不抵抗**
   - Schleitheim Confession（1527）第六條，J. C. Wenger 譯［https://courses.washington.edu/hist112/SCHLEITHEIM%20CONFESSION%20OF%20FAITH.htm ；頁面標示 "Translated by J. C. Wenger"；網頁有編碼亂碼，已略去］："The sword is ordained of God outside the perfection of Christ. It punishes and puts to death the wicked, and guards and protects the good. In the Law the sword was ordained for the punishment of the wicked and for their death, and the same [sword] is [now] ordained to be used by the worldly magistrates. In the perfection of Christ, however, only the ban is used for a warning and for the excommunication of the one who has sinned, without putting the flesh to death, -- simply the warning and the command to sin no more."
   - 現代門諾會官方信綱：Confession of Faith in a Mennonite Perspective, Article 22 "Peace, Justice, and Nonresistance"［https://www.mennoniteusa.org/who-are-mennonites/what-we-believe/confession-of-faith/peace-justice-and-nonresistance/ ］："Led by the Holy Spirit, we follow Christ in the way of peace, doing justice, bringing reconciliation, and practicing nonresistance even in the face of violence and warfare." 以及 "… to love enemies, to forgive rather than to seek revenge, to practice right relationships, to rely on the community of faith to settle disputes, and to resist evil without violence."
5. **托爾斯泰：字面主義**。《My Religion》（即 What I Believe），Huntington Smith 譯，第一章［https://en.wikisource.org/wiki/My_Religion/Chapter_I ；用 Wikisource parse API 取得；頁面中繼資料寫 translator = Huntington Smith］："This was the passage that gave me the key to the whole:— “Ye have heard that it hath been said, An eye for an eye, and a tooth for a tooth: But I say unto you, That ye resist not evil.” (Matt. v. 38, 39.) One day the exact and simple meaning of these words came to me; I understood that Jesus meant neither more nor less than what he said."

**未找到**：

- 沒有找到**天主教一手文獻**明確把太 5:39 歸為「福音勸諭」（counsel）而非「誡命」（precept）。目前只有路德的轉述（V1），而阿奎那 II-II 40.1 ad 2 用的是「心中預備」的框架。
- 路德 1532 年《登山寶訓講解》中「基督徒身分／世俗身分」的說法沒有擷取（V3 線索）。
- 現代學術注釋（例如 Luz 的 Hermeneia 註釋書）的「詮釋史」章節沒有擷取。

---

### 補充項目（簡要）

**ISL-S1｜古蘭經 17:22–39**［V1；阿拉伯文取自 alquran.cloud `quran-uthmani`（與 Tanzil 下載檔僅有符號編碼差異，見 ISL-01）；英文 Pickthall；https://api.alquran.cloud/v1/surah/17/quran-uthmani?offset=21&limit=18 、 https://api.alquran.cloud/v1/surah/17/en.pickthall?offset=21&limit=18 ］。全段 18 節都可以從 API 取得，以下只節錄幾節：

- 17:23 وَقَضَىٰ رَبُّكَ أَلَّا تَعْبُدُوٓا۟ إِلَّآ إِيَّاهُ وَبِٱلْوَٰلِدَيْنِ إِحْسَٰنًا … — "Thy Lord hath decreed, that ye worship none save Him, and (that ye show) kindness to parents. If one of them or both of them attain old age with thee, say not "Fie" unto them nor repulse them, but speak unto them a gracious word."
- 17:31 "Slay not your children, fearing a fall to poverty, We shall provide for them and for you. Lo! the slaying of them is great sin."
- 17:32 وَلَا تَقْرَبُوا۟ ٱلزِّنَىٰٓ … — "And come not near unto adultery. Lo! it is an abomination and an evil way."
- 17:33 "And slay not the life which Allah hath forbidden save with right. …"
- 17:34 "Come not near the wealth of the orphan save with that which is better till he come to strength; and keep the covenant. …"
- 17:35 "Fill the measure when ye measure, and weigh with a right balance; …"
- 17:36 "(O man), follow not that whereof thou hast no knowledge. …"
- 17:37 "And walk not in the earth exultant. …"

**JUD-S1｜出埃及記 20:2–17 全文（十誡）**［V1；實際擷取的是 https://www.sefaria.org/api/v3/texts/Exodus.20.2-17?version=source&version=english （回傳 MAM 希伯來文、"THE JPS TANAKH: Gender-Sensitive Edition" 與 JPS 1917），涵蓋希伯來分節 20:2–14，等於英文 20:2–17。MAM 帶雙重 cantillation，這裡不全文轉錄。乾淨的 Nikkud 版本只擷取了 20:8–11 與 20:14；`Exodus.20.2-14?version=hebrew%7CTanach%20with%20Nikkud` 是依同一格式組出的網址，**本次沒有實際擷取**］。JPS 1917（PD）逐字：
> 2 I am the LORD thy God, who brought thee out of the land of Egypt, out of the house of bondage. 3 Thou shalt have no other gods before Me. 4 Thou shalt not make unto thee a graven image, nor any manner of likeness, of any thing that is in heaven above, or that is in the earth beneath, or that is in the water under the earth; 5 thou shalt not bow down unto them, nor serve them; for I the LORD thy God am a jealous God, visiting the iniquity of the fathers upon the children unto the third and fourth generation of them that hate Me; 6 and showing mercy unto the thousandth generation of them that love Me and keep My commandments. 7 Thou shalt not take the name of the LORD thy God in vain; for the LORD will not hold him guiltless that taketh His name in vain. 8–11 （見 JUD-01） 12 Honour thy father and thy mother, that thy days may be long upon the land which the LORD thy God giveth thee. 13 Thou shalt not murder. Thou shalt not commit adultery. Thou shalt not steal. Thou shalt not bear false witness against thy neighbour. 14 （見 JUD-02）

（上面的節號 2–14 是 Sefaria／希伯來分節。）

**ISL-S2｜古蘭經 5:90–91（致醉物）**［V1；Tanzil 阿拉伯文；Pickthall］

- 5:90 يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوٓا۟ إِنَّمَا ٱلْخَمْرُ وَٱلْمَيْسِرُ وَٱلْأَنصَابُ وَٱلْأَزْلَٰمُ رِجْسٌ مِّنْ عَمَلِ ٱلشَّيْطَٰنِ فَٱجْتَنِبُوهُ لَعَلَّكُمْ تُفْلِحُونَ — "O ye who believe! Strong drink and games of chance and idols and divining arrows are only an infamy of Satan's handiwork. Leave it aside in order that ye may succeed."
- 5:91 إِنَّمَا يُرِيدُ ٱلشَّيْطَٰنُ أَن يُوقِعَ بَيْنَكُمُ ٱلْعَدَٰوَةَ وَٱلْبَغْضَآءَ فِى ٱلْخَمْرِ وَٱلْمَيْسِرِ وَيَصُدَّكُمْ عَن ذِكْرِ ٱللَّهِ وَعَنِ ٱلصَّلَوٰةِ فَهَلْ أَنتُم مُّنتَهُونَ — "Satan seeketh only to cast among you enmity and hatred by means of strong drink and games of chance, and to turn you from remembrance of Allah and from (His) worship. Will ye then have done?"
- 注意：ٱلْخَمْرُ 在 Pickthall 譯作 "Strong drink"，在 Saheeh 譯作 "intoxicants"［V1］。這兩種譯法都已經延伸了 khamr 的範圍（是否涵蓋所有致醉物屬於詮釋問題）。

**JUD-S2｜Megillah 7b（普珥節飲酒）＋ Shulchan Arukh OC 695:2 與 Rema 註**［V1；https://www.sefaria.org/api/v3/texts/Megillah.7b?version=source&version=english （William Davidson, CC-BY-NC）； https://www.sefaria.org/api/v3/texts/Shulchan_Arukh%2C_Orach_Chayim.695.2?version=source&version=english （希伯來文 "Maginei Eretz: Shulchan Aruch Orach Chaim, Lemberg, 1893"，PD；英文 "Sefaria Community Translation"，CC0）］

- Megillah 7b〈7〉：אָמַר רָבָא: מִיחַיַּיב אִינִישׁ לְבַסּוֹמֵי בְּפוּרַיָּא עַד דְּלָא יָדַע בֵּין אָרוּר הָמָן לְבָרוּךְ מָרְדֳּכַי. — "**Rava said: A person is obligated to become intoxicated** with wine **on Purim until he** is so intoxicated **that he does not know** how to distinguish **between cursed is Haman and blessed is Mordecai.**"
- Megillah 7b〈8〉（緊接著的反面故事）：רַבָּה וְרַבִּי זֵירָא עֲבַדוּ סְעוּדַת פּוּרִים בַּהֲדֵי הֲדָדֵי. אִיבַּסּוּם. קָם רַבָּה שַׁחְטֵיהּ לְרַבִּי זֵירָא. … — "**Rabba and Rabbi Zeira prepared a Purim feast with each other,** and **they became intoxicated** to the point that **Rabba arose and slaughtered Rabbi Zeira.** … **Miracles do not happen each and every hour** …"
- SA OC 695:2：חייב אינש לבסומי בפוריא עד דלא ידע בין ארור המן לברוך מרדכי: הגה וי"א דא"צ להשתכר כל כך אלא שישתה יותר מלימודו (כל בו) ויישן ומתוך שישן אינו יודע בין ארור המן לברוך מרדכי (מהרי"ל) ואחד המרבה ואחד הממעיט ובלבד שיכוין לבו לשמים … — 英（Community）："One is obligated to be intoxicated on Purim to the point where he does not know [the difference] between "accursed is Haman" and "blessed is Mordechai". Rema: Some say it is not necessary to become drunk so much, but rather to drink more than he is used to (Kol Bo), and to fall asleep, and while he sleeps he does not know [the difference] … (Maharil). [There is no difference on Purim] between one who has more and one who has less, as long as his heart is directed to heaven."
- 注意：Rema 的註解以「הגה」開頭。同一段的 Rema 註解後面還有一條："ויש אומרים דאם הזיק אחד את חבירו מכח שמחת פורים פטור מלשלם"（有人說因普珥節歡樂而造成損害者免於賠償）［V1］。

**ISL-S3｜Sahih Muslim 2605（三種情況可以不說實話）**——**sunnah.com 的編號已核實**：`muslim:2605a`／`2605b`／`2605c`［V1；https://sunnah.com/muslim:2605a 、 https://sunnah.com/muslim:2605b 、 https://sunnah.com/muslim:2605c ］

- 2605a（In-book reference: Book 45, Hadith 130；USC-MSA Book 32, Hadith 6303）阿拉伯文："… لَيْسَ الْكَذَّابُ الَّذِي يُصْلِحُ بَيْنَ النَّاسِ وَيَقُولُ خَيْرًا وَيَنْمِي خَيْرًا ‏" ‏ ‏.‏ قَالَ ابْنُ شِهَابٍ وَلَمْ أَسْمَعْ يُرَخَّصُ فِي شَىْءٍ مِمَّا يَقُولُ النَّاسُ كَذِبٌ إِلاَّ فِي ثَلاَثٍ الْحَرْبُ وَالإِصْلاَحُ بَيْنَ النَّاسِ وَحَدِيثُ الرَّجُلِ امْرَأَتَهُ وَحَدِيثُ الْمَرْأَةِ زَوْجَهَا ‏.‏"
- 英文（sunnah.com）："A liar is not one who tries to bring reconciliation amongst people and speaks good (in order to avert dispute), or he conveys good. Ibn Shihab said he did not hear that exemption was granted in anything what the people speak as lie but in three cases: in battle, for bringing reconciliation amongst persons and the narration of the words of the husband to his wife, and the narration of the words of a wife to her husband (in a twisted form in order to bring reconciliation between them)."
- **原文與詮釋的界線**（V1）：在 2605a 中，「三種情況」是**伊本・西哈布（al-Zuhrī）本人的話**，不是先知的話。在 2605b（Salih 的傳述鏈）中則寫作 "وَقَالَتْ وَلَمْ أَسْمَعْهُ يُرَخِّصُ فِي شَىْءٍ مِمَّا يَقُولُ النَّاسُ إِلاَّ فِي ثَلاَثٍ"，也就是歸給 Umm Kulthum；穆斯林本人也註明這和 Yunus 把它當作伊本・西哈布之語的版本相同（"بِمِثْلِ مَا جَعَلَهُ يُونُسُ مِنْ قَوْلِ ابْنِ شِهَابٍ"）。2605c（Maʿmar 的傳述鏈）只到 "وَنَمَى خَيْرًا" 為止，沒有三種情況的內容。英譯中的括號 "(in a twisted form in order to bring reconciliation between them)" 是譯者加上的。

**JUD-S3｜Yevamot 65b（為了和平可以改變事實）**［V1；https://www.sefaria.org/api/v3/texts/Yevamot.65b?version=source&version=english ］

- 〈7〉 וְאָמַר רַבִּי אִילְעָא מִשּׁוּם רַבִּי אֶלְעָזָר בְּרַבִּי שִׁמְעוֹן: מוּתָּר לוֹ לָאָדָם לְשַׁנּוֹת בִּדְבַר הַשָּׁלוֹם, שֶׁנֶּאֱמַר: ״אָבִיךְ צִוָּה וְגוֹ׳ כֹּה תֹאמְרוּ לְיוֹסֵף אָנָּא שָׂא נָא וְגוֹ׳״. — "**And Rabbi Ile’a** further **said in the name of Rabbi Elazar, son of Rabbi Shimon: It is permitted for a person to depart** from the truth **in a matter** that will bring **peace** …"（"from the truth" 不是粗體，屬於英譯補充；原文只有 לְשַׁנּוֹת，意為「改變」。）
- 〈8〉 רַבִּי נָתָן אוֹמֵר: מִצְוָה … — "**Rabbi Natan says:** It is **a mitzva** …"
- 〈9〉 גָּדוֹל הַשָּׁלוֹם, שֶׁאַף הַקָּדוֹשׁ בָּרוּךְ הוּא שִׁינָּה בּוֹ …

**JUD-S4｜Ketubot 50a（捐獻不超過五分之一）**［V1；https://www.sefaria.org/api/v3/texts/Ketubot.50a?version=source&version=english ］
〈2〉 אָמַר רַבִּי אִילְעָא, בְּאוּשָׁא הִתְקִינוּ: הַמְבַזְבֵּז — אַל יְבַזְבֵּז יוֹתֵר מֵחוֹמֶשׁ. תַּנְיָא נָמֵי הָכִי: הַמְבַזְבֵּז — אַל יְבַזְבֵּז יוֹתֵר מֵחוֹמֶשׁ, שֶׁמָּא יִצְטָרֵךְ לַבְּרִיּוֹת. … — "**Rabbi Ile’a said: In Usha** the Sages **instituted** that **one who dispenses** his money to charity **should not dispense more than one-fifth. That** opinion **is also taught** in a baraita: **One who scatters should not scatter more than one-fifth, lest he** render himself destitute and **need** the help **of** other **people.** …"（〈3〉以創 28:22 的 עַשֵּׂר אֲעַשְּׂרֶנּוּ 作為經文暗示。）注意：原文的 הַמְבַזְבֵּז 只是「花費、散財」，沒有出現「慈善」一詞；"to charity" 是英譯補充。

**ISL-S4｜古蘭經 9:60 與天課 2.5%**［V1］

- 9:60（Tanzil）：إِنَّمَا ٱلصَّدَقَٰتُ لِلْفُقَرَآءِ وَٱلْمَسَٰكِينِ وَٱلْعَٰمِلِينَ عَلَيْهَا وَٱلْمُؤَلَّفَةِ قُلُوبُهُمْ وَفِى ٱلرِّقَابِ وَٱلْغَٰرِمِينَ وَفِى سَبِيلِ ٱللَّهِ وَٱبْنِ ٱلسَّبِيلِ فَرِيضَةً مِّنَ ٱللَّهِ وَٱللَّهُ عَلِيمٌ حَكِيمٌ — Pickthall："The alms are only for the poor and the needy, and those who collect them, and those whose hearts are to be reconciled, and to free the captives and the debtors, and for the cause of Allah, and (for) the wayfarer; a duty imposed by Allah. Allah is Knower, Wise."（Saheeh 把 ٱلصَّدَقَٰتُ 譯為 "Zakah expenditures"，Pickthall 譯為 "The alms"。）
- 2.5% 的聖訓來源：
  - Sahih al-Bukhari 1454（阿布・伯克爾寫給安納斯的天課文書）［https://sunnah.com/bukhari:1454 ］阿拉伯文 "وَفِي الرِّقَةِ رُبْعُ الْعُشْرِ"；英文 "For silver the Zakat is one-fortieth of the lot (i.e. 2.5%), and if its value is less than two-hundred Dirhams, Zakat is not required …"。"(i.e. 2.5%)" 是譯者加上的。編號：Book 24, Hadith 57；USC-MSA Vol. 2, Book 24, Hadith 534。
  - Sunan Abi Dawud 1572（Grade: Sahih (Al-Albani)）［https://sunnah.com/abudawud:1572 ］："هَاتُوا رُبْعَ الْعُشُورِ مِنْ كُلِّ أَرْبَعِينَ دِرْهَمًا دِرْهَمٌ وَلَيْسَ عَلَيْكُمْ شَىْءٌ حَتَّى تَتِمَّ مِائَتَىْ دِرْهَمٍ فَإِذَا كَانَتْ مِائَتَىْ دِرْهَمٍ فَفِيهَا خَمْسَةُ دَرَاهِمَ" — "Pay a fortieth. A dirham is payable on every forty, but you are not liable for payment until you have accumulated two hundred dirhams. When you have two hundred dirhams, five dirhams are payable …"。英文開頭還有 "Zuhayr said: I think, the Prophet (ﷺ) said"，阿拉伯文作 "قَالَ زُهَيْرٌ أَحْسَبُهُ عَنِ النَّبِيِّ"，表示傳述者自己對這句是否出自先知有所保留。

**ISL-S5｜古蘭經 4:103（定時禮拜）**［V1；Tanzil］
فَإِذَا قَضَيْتُمُ ٱلصَّلَوٰةَ فَٱذْكُرُوا۟ ٱللَّهَ قِيَٰمًا وَقُعُودًا وَعَلَىٰ جُنُوبِكُمْ فَإِذَا ٱطْمَأْنَنتُمْ فَأَقِيمُوا۟ ٱلصَّلَوٰةَ إِنَّ ٱلصَّلَوٰةَ كَانَتْ عَلَى ٱلْمُؤْمِنِينَ كِتَٰبًا مَّوْقُوتًا — Pickthall："When ye have performed the act of worship, remember Allah, standing, sitting and reclining. And when ye are in safety, observe proper worship. Worship at fixed times hath been enjoined on the believers."；Saheeh："… Indeed, prayer has been decreed upon the believers a decree of specified times."

**CHR-S1｜天主教《教會法典》1250–1253 條（守齋與小齋；年齡規定）**［V1；英文官方網站 https://www.vatican.va/archive/cod-iuris-canonici/eng/documents/cic_lib4-cann1244-1253_en.html ；raw HTML］
> Can. 1250 The penitential days and times in the universal Church are every Friday of the whole year and the season of Lent.
> Can. 1251 Abstinence from meat, or from some other food as determined by the Episcopal Conference, is to be observed on all Fridays, unless a solemnity should fall on a Friday. Abstinence and fasting are to be observed on Ash Wednesday and Good Friday.
> Can. 1252 The law of abstinence binds those who have completed their fourteenth year. The law of fasting binds those who have attained their majority, until the beginning of their sixtieth year. Pastors of souls and parents are to ensure that even those who by reason of their age are not bound by the law of fasting and abstinence, are taught the true meaning of penance.
> Can. 1253 The conference of bishops can determine more precisely the observance of fast and abstinence as well as substitute other forms of penance, especially works of charity and exercises of piety, in whole or in part, for abstinence and fast.

這一頁沒有出現版權字樣，也沒有拉丁文連結［V1］。拉丁文正式文本本次沒有擷取。

**CHR-S2｜《天主教教理》2041–2043（教會的誡命）**［V1；https://www.vatican.va/archive/ENG0015/__P75.HTM ；頁尾 "Copyright © Libreria Editrice Vaticana"］
> 2041 The precepts of the Church are set in the context of a moral life bound to and nourished by liturgical life. the obligatory character of these positive laws decreed by the pastoral authorities is meant to guarantee to the faithful the indispensable minimum in the spirit of prayer and moral effort, in the growth in love of God and neighbor:
> 2042 The first precept (“You shall attend Mass on Sundays and holy days of obligation.") requires the faithful to participate in the Eucharistic celebration when the Christian community gathers together on the day commemorating the Resurrection of the Lord. The second precept (“You shall confess your sins at least once a year.") ensures preparation for the Eucharist by the reception of the sacrament of reconciliation, which continues Baptism's work of conversion and forgiveness. The third precept (“You shall humbly receive your Creator in Holy Communion at least during the Easter season.") guarantees as a minimum the reception of the Lord's Body and Blood in connection with the Paschal feasts, the origin and center of the Christian liturgy.
> 2043 The fourth precept (“You shall keep holy the holy days of obligation.") completes the Sunday observance by participation in the principal liturgical feasts which honor the mysteries of the Lord, the Virgin Mary, and the saints. The fifth precept (“You shall observe the prescribed days of fasting and abstinence.") ensures the times of ascesis and penance which prepare us for the liturgical feasts; they help us acquire mastery over our instincts and freedom of heart. The faithful also have the duty of providing for the material needs of the Church, each according to his abilities.

（原頁的註腳號 82–87 已略去。）

**版本差異**（V1）：梵蒂岡網站上的《天主教教理綱要》（2005）§432 列出的五條，內容和上述 CCC 英文頁不同［https://www.vatican.va/archive/compendium_ccc/documents/archive_2005_compendium-ccc_en.html ］："They are: 1) to attend Mass on Sundays and other holy days of obligation and to refrain from work and activities which could impede the sanctification of those days; 2) to confess one's sins, receiving the sacrament of Reconciliation at least once each year; 3) to receive the sacrament of the Eucharist at least during the Easter season; 4) to abstain from eating meat and to observe the days of fasting established by the Church; and 5) to help to provide for the material needs of the Church, each according to his own ability."

差別在於：CCC 頁把「守聖日」列為第四條，「物質需要」只是不編號的附帶義務；《綱要》則把「禁肉與守齋」列為第四條、「物質需要」列為第五條。差異的原因（可能是 1997 年拉丁文標準版的修訂）本次沒有查證，見第 4 節。

---

## 3. 資料來源盤點表

| 來源 | URL | 內容 | 格式／API | 授權／條款 | 版本／譯本 | 權威地位 | 注意事項（證據等級） |
|---|---|---|---|---|---|---|---|
| Sefaria | https://www.sefaria.org ；API：`/api/v3/texts/{ref}?version=…`、`/api/texts/versions/{book}` | 塔納赫、米示拿、塔木德、Mekhilta、邁蒙尼德、Shulchan Arukh 等，多版本並列 | JSON REST，不需要金鑰（本次 V1 實測）；匯出：https://github.com/Sefaria/Sefaria-Export | **每部文本各自授權**。LICENSE.md："Each text is licensed separately … generally either "Public Domain", "CC0", "CC-BY", "CC-BY-SA" or "CC-BY-NC"" [V1]；API 每個版本都附 `license` 欄位 [V1] | 本次實際遇到：MAM（CC-BY-SA）、Tanach with Nikkud（PD）、JPS 1917（PD）、JPS Gender-Sensitive（CC-BY-NC，目前 Tanakh 預設英譯）、The Contemporary Torah（CC-BY-NC）、Everett Fox（"Copyright: Schocken"）、William Davidson 塔木德（CC-BY-NC）、Torat Emet（PD）、Touger 譯邁蒙尼德（CC-BY-NC）、Maginei Eretz SA（PD）、Sefaria Community Translation（CC0）、Mekhilta Beeri（CC-BY-NC）、Silverstein（CC-BY） [V1] | 聚合平台，本身不是宗教權威；文本來自既有出版版本 | (1) 採希伯來分節；(2) 預設版本可能更動，引用時請固定 `versionTitle`；(3) Koren 英譯的粗體／非粗體必須保留；(4) Mekhilta 的正確書名是 "Mekhilta DeRabbi Yishmael, Tractate Bachodesh" [V1] |
| Tanzil | https://tanzil.net ；下載：https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2&agree=true | 古蘭經阿拉伯文全文 | txt（`sura|aya|text`），另有其他格式（本次只下載 txt-2）[V1] | "Creative Commons Attribution 3.0"；"CHANGING IT IS NOT ALLOWED"；須標示來源並連結 tanzil.net [V1] | "Tanzil Quran Text (Uthmani, Version 1.1)" [V1]；其他文字類型與譯文條款本次未查 | 自述 "carefully produced, highly verified and continuously monitored by a group of specialists" [V1] | 預設下載不含停頓符號，與其他 API 的編碼不同 [V1]；底本與讀法（如 Ḥafṣ）本次未查證 [V3] |
| Quran.com API v4（Quran Foundation） | https://api.quran.com/api/v4/ ；文件：https://api-docs.quran.foundation/ | 經文（text_uthmani 等）、上百種譯本、經注 | JSON REST；`verses/by_key`、`tafsirs/{id}/by_ayah`、`resources/translations|tafsirs` 本次不帶金鑰即可使用 [V1]；文件頁提到 OAuth2/OpenID Connect（Quran ID、User APIs）[V1] | 譯本與經注的授權本次未查證 [V3] | 英譯 id：20 Saheeh International、85 Abdel Haleem、19 Pickthall、22 Yusuf Ali、203 Hilali & Khan、84 T. Usmani、95 Maududi、149 Fadel Soliman；經注 id：169 Ibn Kathir (Abridged) 英、14 Ibn Kathir 阿、15 al-Tabari、90 al-Qurtubi、91 al-Sa'di、93 al-Wasit、94 al-Baghawi、16 Muyassar、168 Ma'arif al-Qur'an 英、817 Tazkirul Quran 英 [V1] | 流通很廣的平台，不是教法權威 | 經注依經節群組回傳（例如 2:183–184 合為一段）[V1]；英文節譯本與阿拉伯原文有實質落差 [V1，見 ISL-01]；內容 API 未來是否需要 client credentials 本次未查證 |
| alquran.cloud（使用者清單外，本次有使用） | https://api.alquran.cloud/v1/ | 經文與多種譯本 | JSON REST [V1] | 本次未查證 | `quran-uthmani`、`en.pickthall`（中繼資料："Mohammed Marmaduke William Pickthall"）、`en.sahih` [V1] | 第三方 | 它的 Saheeh 文字和 Quran.com 的不同 [V1]；`quran-uthmani` 的編碼與 Tanzil 下載檔不同 [V1] |
| Quranic Arabic Corpus | https://corpus.quran.com/ | 形態標註、句法樹庫、逐詞翻譯 | 網頁（下載檔格式本次未查證） | "The Quranic Arabic Corpus is available under the GNU public license with terms of use." [V1] | "Copyright © Kais Dukes, 2009-2017. Maintained by the quran.com team."；University of Leeds 研究計畫 [V1] | 學術語言資源，不是宗教權威 | 逐詞英譯本身就帶詮釋（V3 推論） |
| sunnah.com | https://sunnah.com ；開發者頁：https://sunnah.com/developers | 布哈里、穆斯林、阿布・達烏德等聖訓集，阿拉伯文與英文並列，並附學者分級 | 網頁 [V1]；API 文件在 "sunnah.stoplight.io/docs/api/"；"You will need an API key … create an issue on our GitHub repo to request one"；離線資料 "(not available yet)" [V1] | 本次未查到明確授權條款 | 多套編號並列："Reference"、"In-book reference"、"USC-MSA web (English) reference … (deprecated numbering scheme)" [V1]；英文譯者在擷取段落中沒有顯示 | 聖訓集本身在遜尼派中地位崇高（V3 背景）；分級來自具名學者，例如 "(Al-Albani)" [V1] | 英譯常加括號補充，例如 "(i.e. 2.5%)"、"(in a twisted form …)" [V1]；同一號碼下可能有 a/b/c 等異傳 [V1] |
| World English Bible（WEB） | https://ebible.org/find/details.php?id=engwebp ；API：https://bible-api.com/ | 新舊約（engwebp 版不含次經） | USFM、USFX、VPL、HTML、ePub、Sword module 等 [V1]；bible-api.com 提供 JSON [V1] | "The World English Bible is a Public Domain translation of the Holy Bible into modern English." [V1] | engwebp："omits the Deuterocanon/Apocrypha, but is otherwise identical to the World English Bible Updated" [V1] | 不屬於任何教派的現代譯本 | 採基督教分節 [V1]；商標限制本次未查證 [V3] |
| SBLGNT／MorphGNT | https://sblgnt.com/license/ ；https://github.com/morphgnt/sblgnt | 希臘文新約批判文本＋形態標註 | 純文字檔，每詞一行，欄位：bcv、詞性、解析、含標點文字、詞、正規化、詞元 [V1] | sblgnt.com：CC BY 4.0 [V1]；MorphGNT README：文本 "subject to the SBLGNT EULA"、標註 CC-BY-SA 3.0 [V1]（說法不一致） | SBLGNT | 學術批判文本 | 文字中含 ⸀ 等異文標記，使用前要清理 [V1] |
| STEPBible Data | https://github.com/STEPBible/STEPBible-Data | 原文標註資料（Tyndale House） | GitHub 資料檔（細節本次未查） | README："**CC BY 4.0**" [V1] | 本次未查證 | 學術資料；README："compared with non-public sources so that differences can be checked by Tyndale scholars" [V1] | — |
| Open Scriptures Hebrew Bible（morphhb） | https://github.com/openscriptures/morphhb | 希伯來文 WLC＋詞元與形態 | GitHub（格式本次未查證） | README：詞元與形態資料採 CC BY 4.0；文本標示 Public Domain [V1]；GitHub 授權欄位為 NOASSERTION [V2] | WLC | 學術資料 | — |
| Vatican.va | CCC：https://www.vatican.va/archive/ENG0015/_INDEX.HTM ；綱要：…/archive_2005_compendium-ccc_en.html ；CIC：…/cod-iuris-canonici/eng/… | 教理、教理綱要、教會法典 | 靜態 HTML [V1] | CCC 頁尾 "Copyright © Libreria Editrice Vaticana" [V1]；CIC 英文頁沒有出現版權字樣 [V1] | 英文；同類條文在 CCC 與綱要之間措辭不同 [V1] | 聖座官方網站（具官方地位） | 拉丁文正式文本本次未擷取；CCC 英文頁的版次本次未查證 |
| newadvent.org | https://www.newadvent.org/fathers/ 、 /summa/ | 教父著作（NPNF 英譯）、阿奎那《神學大全》 | 靜態 HTML [V1] | 本次未查證 | 譯者資訊本次未擷取 | 第三方網站上的古典譯本 | 引用時應另外核對譯本出處 |
| 開放聖訓語料 | https://github.com/fawazahmed0/hadith-api ；https://github.com/AhmedBaset/hadith-json ；https://github.com/mhashim6/Open-Hadith-Data ；https://github.com/OpenITI/RELEASE | 多部聖訓集，含譯文或阿拉伯文 | JSON 或資料庫 [V2] | GitHub 授權欄位：hadith-api 為 "Unlicense"；hadith-json 未偵測到授權；Open-Hadith-Data 為 NOASSERTION（README 中沒有授權字樣）；OpenITI/RELEASE 未偵測到授權 [V2] | 本次未查證 | 非官方彙編 | 推論：repo 的授權不一定涵蓋其中譯文的版權（譯文屬原出版者）。使用前需逐一確認 |
| Mechon Mamre | （使用者建議的來源；本次未擷取） | — | — | — | — | — | 本次未擷取，所以不列任何事實 |
| Project Gutenberg | https://www.gutenberg.org | — | — | — | — | — | 擷取當時回傳 "Temporarily Down for Maintenance" [V1]，因此改用 Wikisource 與 sacred-texts |

## 4. 未能驗證的線索

1. **Philo, De Decalogo** 的十誡劃分（據稱與 Josephus 同屬「第二誡＝禁止造像」的系統），本次沒有擷取 [V3]。
2. **東正教一手教理問答**（例如 Philaret 的 Longer Catechism）對十誡的劃分沒有取得；目前只有 CCC 2066 的轉述 [V1 轉述]。
3. **邁蒙尼德 Sefer HaMitzvot（正面誡命第 1 條，אנכי）** 本次沒有擷取 [V3 背景]。
4. **CCC 第九誡與第十誡的標題**（據知是「妻子」與「財物」）本次沒有擷取 [V3]。
5. **CCC 2042–2043 的版次差異**（可能是 1997 年拉丁文標準版的修訂）沒有查證；只確認了 CCC 英文頁與《綱要》§432 的措辭不同 [V1]。
6. **各譯本授權**：
   - Pickthall（1930 年出版，譯者 1936 年卒）可能已屬公有領域，這是推論，不是法律意見 [V3]。
   - Saheeh International、Abdel Haleem、伊本・凱西爾英文節譯本（出版者未在 API 中顯示）可能受版權保護 [V3]。
   - sunnah.com 各書的英文譯者身分沒有查證 [V3]。
7. **Tanzil 譯文頁的條款**、**Quran Foundation 內容 API 的認證要求**，本次都沒有查證。
8. **5:6 中 وَأَرْجُلَكُمْ 的讀法爭議**（洗腳或抹腳；不同讀法與教派立場）沒有查證 [V3]。伊本・凱西爾在 4:43 處的詳細土淨討論也沒有擷取。
9. **慢性病者的 fidya 規則**、**fidya 份量**（mudd／ṣāʿ）、**Muwaṭṭaʾ 中安納斯老年改付贖金的條目**：本次都沒有取得一手法學文獻 [V3]。
10. **路德譯本身分**：uoregon 頁面沒有標明譯者；另一個譯本中 "pure effrontery and wilfulness" 的措辭只出現在搜尋摘要 [V3]。路德 1532 年《登山寶訓講解》也沒有擷取 [V3]。
11. **Schleitheim 信條**：Wenger 譯本（1945，據搜尋摘要刊於 *Mennonite Quarterly Review*）的版權狀態不明 [V3]；德文原件（museum-schleitheim.ch）沒有擷取 [V3]。
12. **CIC 拉丁文原文**（1252 條關於年齡的原文措辭）沒有擷取；英譯的出處（譯者或機構）頁面上沒有標明 [V1 觀察]。
13. **KJV 在英國的皇家特許權限制**沒有查證 [V3]。
14. **OpenITI 語料授權**（據稱為 CC BY-NC-SA）沒有查證 [V3]。

"""Reference ontology for cross-tradition alignment (phase 3).

    python3 curation/phase3/build_ontology.py   -> data/ontology/{domains,concepts,vocab}.json

Design
------
* DOMAINS are life / ethical domains. They merge the eight provisional categories of the original
  concept (Step 5: 誠實與真實、仁慈與愛人、公義與責任、欲望與節制、自我修養、人際關係、社會秩序、
  苦幸福與安寧), the life domains of the 2026-11-10 extension (飲食、活動、睡眠、性、財產、人際、
  儀式、疾病預防) and the cooperation domains of Curry, Mullins & Whitehouse 2019 (family, group,
  reciprocity, bravery, deference, fairness, property).
* CONCEPTS are normative topics ("what the norm is about"), not virtues of one tradition. Each claim
  takes a STANCE (require / recommend / permit / discourage / prohibit / praise / condemn / exempt /
  rank / define) on one or more concepts. Two claims on the same concept with opposed stances are
  conflict candidates; nothing more is inferred automatically.
* A concept label is a neutral reference point. Tradition-specific terms (仁, mettā, agapē, ahiṃsā,
  tzedakah, aretē …) are mapped to concepts later with SKOS-style relations (exact/close/broad/
  narrow/related) in data/ontology/alignments.json — they are never assumed identical.
* The list is extendable: extraction agents may propose new concepts; proposals are reviewed and
  merged (see `concept_proposals` in claims).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "ontology"

DOMAINS = [
    ("life", "生命與傷害", "Life and harm", "殺生、傷害、暴力、救命與保護生命"),
    ("war", "戰爭與武力", "War and force", "發動戰爭、戰爭中的限制、不抵抗、從軍"),
    ("speech", "言語與誠實", "Speech and truthfulness", "說謊、欺騙、毀謗、惡口、誓言、守信、慎言"),
    ("property", "財物與交易", "Property and exchange", "偷盜、詐欺、交易、利息、債務、求財與用財"),
    ("generosity", "布施、救助與款待", "Giving, aid and hospitality", "布施、救濟、款待、助人、供養與宗教捐獻"),
    ("sexuality", "性與婚姻", "Sexuality and marriage", "邪淫、通姦、貞潔、婚姻、離婚、欲望"),
    ("family", "家庭與孝親", "Family and filial duties", "孝、父母與子女、夫妻、兄弟、祖先、親疏"),
    ("relationships", "人際、互惠與對待他人", "Relationships and reciprocity", "互惠、仁愛、悲憫、對敵人、寬恕、感恩、友誼、忠信"),
    ("justice", "公義、審判與刑罰", "Justice, judgement and punishment", "公正、刑罰、死刑、審判、權利、為弱者伸張、奴役"),
    ("governance", "政治與治理", "Politics and government", "統治者的德性、仁政、法治與德治、忠君、諫諍、暴君、賦稅"),
    ("social", "禮、身分與社會秩序", "Ritual propriety, roles and social order", "禮、名分、尊卑、恭敬、種姓、性別角色、名譽、和諧"),
    ("community", "群體、宗教共同體與外人", "Groups, religious community and outsiders", "共同體義務、群體忠誠、外人與陌生人、傳教、背教、擇友"),
    ("worship", "宗教實踐與崇拜", "Religious practice and worship", "祈禱、敬拜、偶像、聖日、獻祭、潔淨、朝聖、誓願"),
    ("death", "死亡、喪葬與祭祀", "Death, funerals and ancestral rites", "喪禮、守喪、祭祖、面對死亡"),
    ("consumption", "飲食與致醉物", "Food, drink and intoxicants", "酒與毒品、肉食與素食、飲食禁忌、齋戒、節制、健康飲食"),
    ("health", "身體、健康與衛生", "Body, health and hygiene", "身體活動、久坐、睡眠、清潔、求醫、疾病預防、心理健康"),
    ("self", "自我修養與德性", "Self-cultivation and virtue", "修身、自省、誠、謙、勤、言行一致、良知、中道"),
    ("mind", "心念、情緒與欲望", "Mind, emotions and desire", "節欲、瞋、貪、嫉、慢、知足、平等心、正念、意圖"),
    ("wellbeing", "苦、幸福與人生目的", "Suffering, happiness and the goal of life", "幸福、苦、心安、快樂的價值、解脫與救贖、命運"),
    ("knowledge", "學習、知識與智慧", "Learning, knowledge and wisdom", "學習、教導、智慧、正見、求真、研讀經典"),
    ("work", "工作與生計", "Work and livelihood", "正當生計、勤勞、不當職業、休息、職業責任"),
    ("nature", "動物與自然", "Animals and nature", "對待動物（殺生以外）、草木、自然環境"),
    ("monastic", "出家與修行生活", "Monastic and renunciant life", "出家、衣食住、財物、與在家眾及異性的界限、僧團程序、威儀、懺悔"),
    ("repair", "過失、悔改與補救", "Wrongdoing, repentance and repair", "悔改、懺悔、認罪、贖罪、改過"),
    ("courage", "勇氣、犧牲與受苦", "Courage, sacrifice and persecution", "勇氣、殉道與舍生取義、受逼迫"),
    ("meta", "倫理的根據與方法", "Grounds and method of ethics", "最高原則、道德知識、義務與結果、行善動機、例外與權變、人性、普遍與差等"),
]

C = {
 "life": [
  ("killing_humans", "殺人", "Killing human beings", "剝奪他人生命（謀殺、故意殺人、殺害無辜）"),
  ("killing_animals", "殺害動物", "Killing animals", "殺害動物或其他非人類有情（不含以不傷害一切生命為總原則的主張）"),
  ("nonviolence", "不傷害一切生命", "Non-harm as a universal principle", "以不傷害任何生命為總原則（如 ahiṃsā、不殺生作為普遍戒）"),
  ("harm_injury", "傷害與暴力", "Injury and violence", "毆打、傷害身體、恐嚇、以暴力對待他人（不致死）"),
  ("cruelty", "殘忍與折磨", "Cruelty and torture", "施加不必要的痛苦、以他人痛苦為樂"),
  ("self_defense", "自衛與防衛他人", "Self-defence and defence of others", "為保護自己或他人而使用武力"),
  ("saving_life", "救人與保護生命", "Saving and protecting life", "積極救助陷於危險者、保護生命的義務"),
  ("suicide", "自殺與自我傷害", "Suicide and self-harm", ""),
  ("abortion", "墮胎與胎兒", "Abortion and the unborn", ""),
  ("euthanasia", "加速死亡與安樂死", "Hastening death", ""),
 ],
 "war": [
  ("just_cause", "戰爭的正當性", "When war is justified", "何時可以或應當發動戰爭、征伐"),
  ("conduct", "戰爭中的限制", "Conduct in war", "對俘虜、平民、敵兵、財物的限制"),
  ("nonresistance", "不抵抗與和平主義", "Non-resistance and pacifism", "不以武力回應武力"),
  ("military_service", "從軍與兵役", "Military service", ""),
  ("peacemaking", "締造和平", "Peacemaking", "群體或國家之間的和解與止戰"),
 ],
 "speech": [
  ("lying", "說謊", "Lying", "說自己認為不實的話以使人相信"),
  ("truthfulness", "誠實與真實語", "Truthfulness", "說真話、言語與事實及內心一致（正面陳述）"),
  ("deception", "欺騙與誤導", "Deception and misleading", "以言語以外的方式或半真話使人誤信、隱瞞"),
  ("false_witness", "作偽證與誣告", "False witness and false accusation", ""),
  ("slander", "毀謗與背後說人壞話", "Slander and backbiting", ""),
  ("divisive", "兩舌與離間", "Divisive speech", "以言語挑撥、破壞他人的和合"),
  ("harsh", "惡口與辱罵", "Harsh and abusive speech", ""),
  ("idle", "綺語與無益之言", "Idle and frivolous talk", ""),
  ("flattery", "諂媚與巧言", "Flattery and glib speech", ""),
  ("gentle", "和言與愛語", "Kind and gentle speech", ""),
  ("restraint", "慎言與少言", "Restraint in speech", "言語謹慎、不多言、言必有據"),
  ("oaths", "發誓與立誓", "Oaths and swearing", "以神明或他物為誓、起誓的限制"),
  ("promises", "守信與守諾", "Keeping promises", "履行承諾與約定"),
  ("secrets", "守密與揭露", "Confidentiality and disclosure", ""),
  ("admonish", "規勸與指正他人", "Admonishing others", "勸人改過、責善、兄弟間的勸誡"),
 ],
 "property": [
  ("theft", "偷盜與不與取", "Theft", "未經同意取走他人財物"),
  ("fraud", "詐欺與不公平交易", "Fraud and cheating", ""),
  ("fair_trade", "公平交易與度量衡", "Fair trade and honest measures", ""),
  ("usury", "利息與放貸", "Interest and lending", ""),
  ("debt", "債務與歸還", "Debts and repayment", ""),
  ("wages", "工資與僱傭", "Wages and employment", ""),
  ("bribery", "賄賂", "Bribery", ""),
  ("restitution", "賠償與歸還", "Restitution", "對造成的損失加以賠償、歸還取走的東西"),
  ("lost_property", "遺失物", "Lost property", ""),
  ("inheritance", "繼承", "Inheritance", ""),
  ("ownership", "財產權與共有", "Ownership and common property", ""),
  ("wealth_acquisition", "求財之道（義與利）", "Acquiring wealth (right vs profit)", "財富可否追求、以何種方式取得"),
  ("wealth_use", "財富的使用", "Use of wealth", "儉約、奢侈、積蓄、分配、與人分享"),
 ],
 "generosity": [
  ("giving", "布施與施捨", "Giving and almsgiving", "把自己的財物給予他人（一般性）"),
  ("poor", "救濟貧困", "Relieving the poor", ""),
  ("hospitality", "款待客人與旅人", "Hospitality", ""),
  ("helping", "助人與救急", "Helping others", "在他人需要時給予協助（非財物為主）"),
  ("motive", "施予的動機與方式", "Motive and manner of giving", "不求回報、暗中施捨、恭敬地給"),
  ("care_sick", "照顧病人", "Caring for the sick", ""),
  ("supporting_religious", "供養宗教人士", "Supporting religious persons", "供養僧侶、祭司、教會人員"),
  ("religious_dues", "什一、天課與宗教捐獻", "Tithes and religious dues", ""),
 ],
 "sexuality": [
  ("adultery", "通姦", "Adultery", ""),
  ("misconduct", "邪淫（一般性的性不當行為）", "Sexual misconduct (general)", ""),
  ("chastity", "貞潔、獨身與梵行", "Chastity and celibacy", ""),
  ("desire", "淫欲與色欲", "Lust", "對性的欲望、念頭本身的評價"),
  ("marriage", "婚姻的締結與意義", "Marriage", ""),
  ("marital_relations", "夫妻性生活", "Marital sexual relations", ""),
  ("divorce", "離婚", "Divorce", ""),
  ("polygamy", "多偶", "Polygamy", ""),
  ("incest", "亂倫", "Incest", ""),
  ("same_sex", "同性性行為", "Same-sex sexual acts", ""),
  ("procreation", "生育", "Procreation", ""),
  ("modesty", "端莊、服飾與男女之防", "Modesty and separation of the sexes", ""),
 ],
 "family": [
  ("filial_piety", "孝：奉養與尊敬父母", "Filial piety: supporting and honouring parents", ""),
  ("obedience_parents", "順從父母與其界限", "Obeying parents and its limits", ""),
  ("remonstrance", "勸諫父母", "Remonstrating with parents", ""),
  ("parental_duties", "父母對子女的責任", "Duties of parents", "養育、教導、婚配、傳承"),
  ("spouses", "夫妻的義務與關係", "Duties between spouses", ""),
  ("siblings", "兄弟姊妹", "Siblings", ""),
  ("ancestors", "祖先、宗族與傳宗接代", "Ancestors, lineage and descendants", ""),
  ("elderly", "敬老與奉養老人", "Respecting and caring for the elderly", ""),
  ("kin_priority", "親疏有別與對親人的優先", "Priority of kin", "對家人親族的義務是否優先於他人"),
 ],
 "relationships": [
  ("golden_rule", "互惠原則（己所不欲勿施於人等）", "Golden rule / reciprocity principle", ""),
  ("benevolence", "仁愛與善意", "Benevolence and loving-kindness", "對他人的一般善意與愛"),
  ("compassion", "悲憫與同情", "Compassion", "對他人痛苦的感受與想解除之心"),
  ("enemies", "對敵人與傷害者的回應", "Responding to enemies and those who harm us", ""),
  ("retaliation", "報復與以牙還牙", "Retaliation", ""),
  ("forgiveness", "寬恕", "Forgiveness", ""),
  ("gratitude", "感恩與報恩", "Gratitude", ""),
  ("friendship", "交友與擇友", "Friendship", ""),
  ("loyalty", "忠誠與忠信", "Loyalty and good faith", ""),
  ("respect", "尊重他人", "Respect for others", "不輕慢、不羞辱、尊重人的地位與感受"),
  ("judging", "論斷他人", "Judging others", ""),
  ("teachers", "尊師與師生關係", "Teachers and students", ""),
  ("elders", "長幼與敬長", "Elders and juniors", ""),
  ("reconciliation", "和解與調停", "Reconciliation", ""),
  ("impartiality", "平等對待與不偏私", "Impartial treatment", ""),
 ],
 "justice": [
  ("fairness", "公正無私", "Fairness", ""),
  ("punishment", "刑罰的目的與尺度", "Purpose and measure of punishment", ""),
  ("capital_punishment", "死刑", "Capital punishment", ""),
  ("courts", "審判與司法程序", "Courts and judicial procedure", ""),
  ("rights", "權利與人的尊嚴", "Rights and human dignity", ""),
  ("equality", "法律與身分上的平等", "Equality", ""),
  ("oppressed", "為弱者伸張正義", "Justice for the oppressed", "孤兒、寡婦、窮人、寄居者"),
  ("slavery", "奴役與人身自由", "Slavery and bondage", ""),
  ("retribution", "罪罰相當", "Retributive justice", ""),
  ("mercy", "寬赦", "Clemency", ""),
  ("responsibility", "罪責的歸屬", "Attribution of guilt", "個人罪責、集體或連坐、意圖與過失"),
 ],
 "governance": [
  ("ruler_virtue", "統治者的德性", "Virtue of rulers", ""),
  ("benevolent_rule", "仁政與養民", "Benevolent government", ""),
  ("law_vs_virtue", "以法治或以德禮治", "Rule by law vs rule by virtue and ritual", ""),
  ("loyalty_ruler", "忠君與為臣之道", "Duties of ministers and subjects", ""),
  ("remonstrance", "諫諍", "Remonstrating with rulers", ""),
  ("tyranny", "暴君與反抗", "Tyranny and resistance", ""),
  ("obedience_state", "服從政權與法律", "Obedience to the state", ""),
  ("taxation", "賦稅與徭役", "Taxation and labour levies", ""),
  ("officials", "選賢與官吏", "Selecting officials", ""),
  ("public_good", "公共事務與公益", "Public affairs and common good", ""),
 ],
 "social": [
  ("ritual_propriety", "禮與合宜的行為", "Ritual propriety", ""),
  ("roles", "名分與角色義務", "Roles and role duties", ""),
  ("hierarchy", "尊卑與等級", "Rank and hierarchy", ""),
  ("deference", "恭敬與謙讓", "Deference and courtesy", ""),
  ("caste", "種姓與身分制度", "Caste and hereditary status", ""),
  ("gender_roles", "男女角色與地位", "Gender roles", ""),
  ("etiquette", "禮貌與儀態", "Manners and deportment", ""),
  ("reputation", "名譽與榮辱", "Reputation and honour", ""),
  ("harmony", "和諧", "Social harmony", ""),
  ("custom", "風俗與傳統的遵循", "Following custom", ""),
 ],
 "community": [
  ("religious_community", "宗教共同體的義務", "Duties within the religious community", "僧團、教會、烏瑪、會眾"),
  ("group_loyalty", "對群體的忠誠", "Group loyalty", ""),
  ("outsiders", "對外人、外邦人與異教徒", "Outsiders and people of other faiths", ""),
  ("strangers", "寄居者與陌生人", "Strangers and sojourners", ""),
  ("association", "交往對象的選擇", "Choice of company", "親近善人、遠離惡人"),
  ("proselytizing", "傳教與弘法", "Spreading the teaching", ""),
  ("apostasy", "背教與異端", "Apostasy and heresy", ""),
  ("public_service", "公共服務與利他", "Public service", ""),
 ],
 "worship": [
  ("prayer", "祈禱與禮拜", "Prayer and worship services", ""),
  ("one_god", "敬拜獨一神", "Worship of the one God alone", ""),
  ("idolatry", "偶像崇拜", "Idolatry", ""),
  ("holy_days", "安息日、聖日與齋日", "Sabbath and holy days", ""),
  ("sacrifice", "獻祭與供奉", "Sacrifice and offerings", ""),
  ("purity", "宗教潔淨", "Ritual purity", ""),
  ("pilgrimage", "朝聖", "Pilgrimage", ""),
  ("divine_name", "神名與神聖之物的敬畏", "Reverence for the divine name and holy things", ""),
  ("sincerity", "宗教行為的真誠", "Sincerity in religious acts", "不為人看、不以宗教行為求名"),
  ("devotion", "虔信與皈依", "Devotion and refuge", ""),
  ("divination", "占卜、巫術與迷信", "Divination and magic", ""),
  ("scripture", "誦讀與尊重經典", "Reciting and honouring scripture", ""),
  ("vows", "宗教誓願與受戒", "Religious vows and precepts taken", ""),
 ],
 "death": [
  ("funeral", "喪禮", "Funerals", ""),
  ("mourning", "守喪", "Mourning", ""),
  ("ancestor_rites", "祭祀祖先", "Ancestral sacrifices", ""),
  ("attitude", "面對死亡的態度", "Attitude toward death", ""),
 ],
 "consumption": [
  ("alcohol", "酒與致醉物", "Alcohol and intoxicants", ""),
  ("drugs_tobacco", "毒品與菸草", "Drugs and tobacco", ""),
  ("meat", "肉食與素食", "Meat-eating and vegetarianism", ""),
  ("dietary_laws", "食物禁忌與潔食規定", "Dietary laws", "依宗教或禮制區分可食與不可食"),
  ("fasting", "齋戒與禁食", "Fasting", ""),
  ("moderation", "飲食節制", "Moderation in eating", ""),
  ("meal_times", "進食時間", "Meal times", "如過午不食、齋月日間不食"),
  ("sugar_salt_fat", "糖、鹽、脂肪的攝取", "Sugar, salt and fat intake", ""),
  ("healthy_foods", "蔬果、全穀等健康飲食", "Healthy foods", ""),
  ("waste", "不浪費食物與物資", "Not wasting food and goods", ""),
 ],
 "health": [
  ("physical_activity", "身體活動與運動", "Physical activity", ""),
  ("sedentary", "久坐", "Sedentary behaviour", ""),
  ("sleep", "睡眠與作息", "Sleep and daily rhythm", ""),
  ("hygiene", "清潔與衛生", "Hygiene and cleanliness", ""),
  ("medical_care", "求醫與醫療", "Seeking medical care", ""),
  ("body_care", "愛惜身體", "Care for one's body", "不毀傷身體、保養身體"),
  ("disease_prevention", "疾病預防", "Disease prevention", ""),
  ("mental_health", "心理健康", "Mental health", ""),
 ],
 "self": [
  ("cultivation", "修身與成德", "Self-cultivation", ""),
  ("self_examination", "自省", "Self-examination", ""),
  ("sincerity", "誠與誠意", "Sincerity", ""),
  ("humility", "謙遜", "Humility", ""),
  ("diligence", "精進與不放逸", "Diligence and heedfulness", ""),
  ("integrity", "言行一致與表裡如一", "Integrity", ""),
  ("exemplar", "效法聖賢與理想人格", "Following exemplars", "君子、聖人、阿羅漢、聖徒等理想人格"),
  ("conscience", "良知、本心與內在善端", "Conscience and innate moral sense", ""),
  ("shame", "知恥", "Sense of shame", ""),
  ("patience", "忍耐與忍辱", "Patience and forbearance", ""),
  ("mean", "中道、中庸與適度", "The mean and moderation", ""),
  ("core_virtue", "核心德目與德性的整體", "Core virtues and the unity of virtue", ""),
  ("autonomy", "自主與自律", "Autonomy and self-legislation", ""),
 ],
 "mind": [
  ("temperance", "節制欲望", "Temperance", ""),
  ("anger", "憤怒與瞋", "Anger", ""),
  ("ill_will", "怨恨與惡意", "Hatred and ill will", ""),
  ("greed", "貪與貪求", "Greed", ""),
  ("envy", "嫉妒", "Envy", ""),
  ("pride", "驕慢", "Pride and arrogance", ""),
  ("contentment", "知足與少欲", "Contentment", ""),
  ("equanimity", "平等心與不動心", "Equanimity", ""),
  ("sensual_pleasure", "感官享樂", "Sensual pleasure", ""),
  ("attachment", "執著與渴愛", "Attachment and craving", ""),
  ("fear", "憂懼與焦慮", "Fear and anxiety", ""),
  ("mindfulness", "正念、專注與禪定", "Mindfulness and meditation", ""),
  ("intention", "意圖與心念的道德地位", "Moral status of intention", "心念本身是否算作善惡、業"),
  ("joy", "喜與隨喜", "Joy and rejoicing in others' good", ""),
 ],
 "wellbeing": [
  ("happiness", "幸福與好的生活", "Happiness and the good life", ""),
  ("suffering", "苦的理解與回應", "Understanding and responding to suffering", ""),
  ("tranquility", "心安與寧靜", "Tranquillity", ""),
  ("pleasure", "快樂與痛苦的價值", "Value of pleasure and pain", ""),
  ("liberation", "解脫、救贖與終極目標", "Liberation, salvation and the final goal", ""),
  ("fate", "命運、天命與接受", "Fate and acceptance", ""),
 ],
 "knowledge": [
  ("learning", "學習", "Learning", ""),
  ("teaching", "教導與傳授", "Teaching", ""),
  ("wisdom", "智慧與明辨", "Wisdom and discernment", ""),
  ("right_view", "正見與正確的信念", "Right view and right belief", ""),
  ("inquiry", "求真與探究", "Inquiry and truth-seeking", ""),
  ("scripture_study", "研讀經典", "Study of sacred texts", ""),
 ],
 "work": [
  ("livelihood", "正當生計", "Right livelihood", ""),
  ("diligence", "勤勞與不怠惰", "Industriousness", ""),
  ("forbidden_trades", "不當或禁止的職業", "Forbidden trades", ""),
  ("rest", "休息與工作的節律", "Rest and work rhythm", ""),
  ("professional_duty", "職業責任", "Professional duties", "醫者、官員、商人、教師等職責"),
 ],
 "nature": [
  ("animal_treatment", "對待動物（殺生以外）", "Treatment of animals", "役使、照顧、虐待"),
  ("plants", "草木與植物", "Plants", ""),
  ("environment", "自然環境與資源", "Environment and resources", ""),
 ],
 "monastic": [
  ("ordination", "出家與受戒", "Ordination", ""),
  ("possessions", "出家人的財物", "Monastic possessions", "衣缽、金錢、用具的持有"),
  ("alms", "乞食與受供", "Alms-round and receiving offerings", ""),
  ("food", "出家人的飲食規定", "Monastic food rules", ""),
  ("robes_dwelling", "衣、住處與用具", "Robes, dwellings and requisites", ""),
  ("laity_relations", "與在家眾的往來", "Relations with laypeople", ""),
  ("opposite_sex", "與異性的界限", "Boundaries with the opposite sex", ""),
  ("sangha_procedures", "僧團議事與羯磨", "Sangha procedures", ""),
  ("deportment", "威儀", "Deportment", "行住坐臥、進食、說法時的舉止"),
  ("confession", "懺悔與出罪程序", "Confession and rehabilitation procedures", ""),
  ("disputes", "僧團爭議的處理", "Settling disputes in the community", ""),
  ("teacher_pupil", "和尚與弟子的義務", "Preceptor and pupil", ""),
  ("asceticism", "苦行、頭陀行與出離", "Ascetic practices and renunciation", ""),
  ("nuns", "比丘尼與比丘的關係", "Relations between nuns and monks", ""),
 ],
 "repair": [
  ("repentance", "悔改與懺悔", "Repentance", ""),
  ("confession", "認罪與告白", "Confession of wrongdoing", ""),
  ("atonement", "贖罪與補贖", "Atonement and penance", ""),
  ("correcting_faults", "改過", "Correcting one's faults", ""),
 ],
 "courage": [
  ("bravery", "勇氣", "Courage", ""),
  ("martyrdom", "殉道與舍生取義", "Martyrdom and dying for what is right", ""),
  ("persecution", "受逼迫時的態度", "Attitude under persecution", ""),
 ],
 "meta": [
  ("supreme_principle", "最高原則或總綱", "Master principle", "如仁、愛、定言令式、效益原則、一以貫之"),
  ("moral_knowledge", "如何知道善惡", "How right and wrong are known", "良知、啟示、理性、經驗、傳統"),
  ("duty_vs_consequence", "依義務或依結果判斷", "Duty versus consequences", ""),
  ("motivation", "為何行善", "Why be good", "賞罰、本性、愛、理性"),
  ("exceptions", "規則的例外與權變", "Exceptions and discretion", "經與權、規則何時可以破例"),
  ("human_nature", "人性善惡", "Human nature", ""),
  ("universality", "普遍之愛與差等之愛", "Universal versus graded concern", ""),
  ("relativism", "道德的普遍性與相對性", "Universality and relativity of morals", ""),
 ],
}

STANCES = [
    ("require", "必須", "obligation: the act/attitude is required", "positive"),
    ("recommend", "應當／建議", "encouraged, exhorted or recommended but not strictly required", "positive"),
    ("permit", "允許", "explicitly allowed", "positive"),
    ("praise", "讚揚", "a virtue, person or ideal is praised", "positive"),
    ("discourage", "勸阻／不建議", "advised against but not forbidden", "negative"),
    ("prohibit", "禁止", "forbidden", "negative"),
    ("condemn", "譴責", "a vice, act or person is condemned", "negative"),
    ("exempt", "豁免／例外", "states an exception to or exemption from another norm", "qualifier"),
    ("rank", "價值排序", "ranks values or duties (A over B)", "qualifier"),
    ("define", "界定", "says what a virtue/duty consists in", "qualifier"),
]

POPULATIONS = [
    ("all_people", "所有人"), ("adherents", "該傳統的信徒"), ("laity", "在家眾／一般信徒"),
    ("householders", "家主"), ("monastics", "出家眾"), ("bhikkhus", "比丘"), ("bhikkhunis", "比丘尼"),
    ("novices", "沙彌／沙彌尼"), ("clergy", "神職人員／祭司"), ("renunciants", "苦行者／遁世者"),
    ("rulers", "統治者"), ("officials", "官員／臣"), ("judges", "審判者"), ("soldiers", "軍人"),
    ("junzi", "君子／有志修身者"), ("scholars", "士／讀書人"), ("teachers", "師長"), ("students", "學生／弟子"),
    ("parents", "父母"), ("children", "子女"), ("sons", "兒子"), ("daughters", "女兒"),
    ("husbands", "丈夫"), ("wives", "妻子"), ("men", "男性"), ("women", "女性"),
    ("elders", "長者"), ("youth", "年輕人"), ("rich", "富人"), ("poor", "窮人"),
    ("merchants", "商人"), ("physicians", "醫者"), ("researchers", "研究者"), ("employers", "雇主"),
    ("servants_slaves", "僕人／奴隸"), ("strangers", "寄居者／外人"), ("sick", "病人"),
    ("travelers", "旅人"), ("pregnant", "孕婦"), ("brahmins", "婆羅門"), ("kshatriyas", "剎帝利"),
    ("vaishyas", "吠舍"), ("shudras", "首陀羅"), ("infants_under5", "5 歲以下兒童"),
    ("children_5_17", "5–17 歲兒童與青少年"), ("adults_18_64", "18–64 歲成人"),
    ("older_adults_65plus", "65 歲以上長者"), ("pregnant_postpartum", "孕期與產後婦女"),
    ("people_with_conditions", "有慢性病或身心障礙者"), ("drinkers", "飲酒者"), ("governments", "政府／國家"),
]

JUSTIFICATION_KINDS = [
    ("analogy", "類比"), ("thought_experiment", "思想實驗"), ("conceptual_definition", "概念界定"),
    ("reciprocity", "互惠"), ("appeal_to_authority", "訴諸權威"), ("divine_command", "神的命令"),
    ("imitation_of_god", "效法神"), ("appeal_to_consequence", "訴諸後果"),
    ("appeal_to_human_nature", "訴諸人性"), ("rhetorical_question", "反問"), ("exemplar", "典範"),
    ("karma", "業報"), ("liberation", "解脫／救贖／成聖"), ("cosmic_order", "天道、法、宇宙秩序"),
    ("social_harmony", "社會秩序與和諧"), ("relationship_role", "角色關係"),
    ("virtue_character", "成就品格"), ("emotion_sympathy", "同情與情感"),
    ("self_interest", "自身福祉"), ("utility", "整體效益"), ("rational_principle", "理性與普遍化"),
    ("rights_dignity", "權利與尊嚴"), ("purity", "潔淨"), ("tradition_precedent", "傳統與先例"),
    ("empirical_evidence", "實證研究"), ("protecting_community", "保護共同體與其聲譽"),
    ("other", "其他"),
]

OUTCOME_TYPES = [
    ("character", "品格"), ("relational", "人際關係"), ("social_political", "社會與政治"),
    ("supernatural_reward", "超自然賞報"), ("supernatural_status", "超自然身分"),
    ("moral_evaluation", "道德評價"), ("karmic_rebirth", "業報與來世"),
    ("liberation_salvation", "解脫、救贖、天國"), ("divine_punishment", "神罰"),
    ("health_risk", "健康風險（統計）"), ("worldly_benefit", "現世利益"), ("worldly_harm", "現世損害"),
    ("psychological", "心理狀態"), ("legal_penalty", "法律刑罰"), ("communal_sanction", "團體處分"),
    ("other", "其他"),
]

STRENGTH_LEVELS = [
    ("absolute", "根本、無例外", "a fundamental rule whose breach is gravest (e.g. pārājika) or stated without exception"),
    ("strong", "強", "clearly binding / strong recommendation"),
    ("moderate", "中", "binding but lesser, or a recommendation of ordinary weight"),
    ("weak", "弱", "minor, advisory, conditional or optional"),
    ("unspecified", "未說明", "the text gives no indication"),
]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    doms = [{"id": d, "label_zh": zh, "label_en": en, "scope_zh": sc} for d, zh, en, sc in DOMAINS]
    known = {d["id"] for d in doms}
    concepts = []
    for dom, items in C.items():
        assert dom in known, dom
        for cid, zh, en, df in items:
            concepts.append({"id": f"{dom}.{cid}", "domain": dom, "label_zh": zh, "label_en": en,
                             "definition_zh": df or None, "origin": "reference-v1"})
    pm = OUT / "proposal-map.json"
    if pm.exists():
        for nc in json.loads(pm.read_text(encoding="utf-8")).get("new_concepts", []):
            assert nc["domain"] in known, nc
            concepts.append({"id": nc["id"], "domain": nc["domain"], "label_zh": nc["label_zh"],
                             "label_en": nc.get("label_en", ""), "definition_zh": nc.get("definition_zh"),
                             "origin": "proposals-v1"})
    sys.path.insert(0, str(Path(__file__).parent))
    from scope_notes import SCOPE_NOTES
    for c in concepts:
        if c["id"] in SCOPE_NOTES:
            c["scope_note_zh"] = SCOPE_NOTES[c["id"]]
    ids = [c["id"] for c in concepts]
    assert len(ids) == len(set(ids))
    note = ("Reference ontology for World Moral Code phase 3 (curation/phase3/build_ontology.py). "
            "Concepts are neutral reference points; tradition-specific terms are mapped to them in alignments.json.")
    (OUT / "domains.json").write_text(json.dumps({"note": note, "domains": doms}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (OUT / "concepts.json").write_text(json.dumps({"note": note, "version": "reference-v1", "concepts": concepts},
                                                  ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    vocab = {
        "note": note,
        "stances": [{"id": a, "label_zh": b, "meaning": c, "polarity": d} for a, b, c, d in STANCES],
        "populations": [{"id": a, "label_zh": b} for a, b in POPULATIONS],
        "justification_kinds": [{"id": a, "label_zh": b} for a, b in JUSTIFICATION_KINDS],
        "outcome_types": [{"id": a, "label_zh": b} for a, b in OUTCOME_TYPES],
        "strength_levels": [{"id": a, "label_zh": b, "meaning": c} for a, b, c in STRENGTH_LEVELS],
    }
    (OUT / "vocab.json").write_text(json.dumps(vocab, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(doms)} domains, {len(concepts)} concepts")


if __name__ == "__main__":
    main()

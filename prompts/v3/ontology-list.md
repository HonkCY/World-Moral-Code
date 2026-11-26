# 參考概念清單（data/ontology/concepts.json 的可讀版；由 curation/phase3/build_ontology.py 產生）

每筆主張的 `stances[].concept` 必須是下列 id 之一，或 `proposed:<中文標籤>`（並在 `concept_proposals` 說明）。選 1–3 個原文直接談到的概念。標 ▸ 的概念附有邊界說明（驗證者最常指出誤用的概念），用之前先讀。


## life — 生命與傷害（殺生、傷害、暴力、救命與保護生命）
- `life.killing_humans` 殺人：剝奪他人生命（謀殺、故意殺人、殺害無辜）
- `life.killing_animals` 殺害動物：殺害動物或其他非人類有情（不含以不傷害一切生命為總原則的主張）
- `life.nonviolence` 不傷害一切生命：以不傷害任何生命為總原則（如 ahiṃsā、不殺生作為普遍戒）
- `life.harm_injury` 傷害與暴力：毆打、傷害身體、恐嚇、以暴力對待他人（不致死）
- `life.cruelty` 殘忍與折磨：施加不必要的痛苦、以他人痛苦為樂
- `life.self_defense` 自衛與防衛他人：為保護自己或他人而使用武力
- `life.saving_life` 救人與保護生命：積極救助陷於危險者、保護生命的義務
- `life.suicide` 自殺與自我傷害
- `life.abortion` 墮胎與胎兒
- `life.euthanasia` 加速死亡與安樂死

## war — 戰爭與武力（發動戰爭、戰爭中的限制、不抵抗、從軍）
- `war.just_cause` 戰爭的正當性：何時可以或應當發動戰爭、征伐
- `war.conduct` 戰爭中的限制：對俘虜、平民、敵兵、財物的限制
- `war.nonresistance` 不抵抗與和平主義：不以武力回應武力
- `war.military_service` 從軍與兵役
- `war.peacemaking` 締造和平：群體或國家之間的和解與止戰

## speech — 言語與誠實（說謊、欺騙、毀謗、惡口、誓言、守信、慎言）
- `speech.lying` 說謊：說自己認為不實的話以使人相信
- `speech.truthfulness` 誠實與真實語：說真話、言語與事實及內心一致（正面陳述）
  ▸ 說真話、言語與事實一致（正面）。不包括：守諾（speech.promises）、信任他人。
- `speech.deception` 欺騙與誤導：以言語以外的方式或半真話使人誤信、隱瞞
  ▸ 以言語以外的方式或半真話使人誤信、隱瞞。直接說假話用 speech.lying。
- `speech.false_witness` 作偽證與誣告
- `speech.slander` 毀謗與背後說人壞話
  ▸ 毀謗、背後說人壞話、離間（pisuṇā vācā）。不包括：一般的批評或「不要這樣說」的制止。
- `speech.divisive` 兩舌與離間：以言語挑撥、破壞他人的和合
- `speech.harsh` 惡口與辱罵
- `speech.idle` 綺語與無益之言
- `speech.flattery` 諂媚與巧言
  ▸ 諂媚、巧言令色、以好聽話討好。不包括：一般的言語不實（speech.lying）或口才。
- `speech.gentle` 和言與愛語
- `speech.restraint` 慎言與少言：言語謹慎、不多言、言必有據
  ▸ 慎言、少言、言必有據、不輕易出口。不包括：說話的時機合宜與否之外的其他言語問題（毀謗、惡口、說謊各有概念）。
- `speech.oaths` 發誓與立誓：以神明或他物為誓、起誓的限制
- `speech.promises` 守信與守諾：履行承諾與約定
  ▸ 履行承諾與約定。「信」不一定是守諾——「好信」「民無信不立」可能指誠信或信任，依文意選 relationships.loyalty、speech.truthfulness 或 governance.*，無法判斷就不要用本概念。
- `speech.secrets` 守密與揭露
- `speech.admonish` 規勸與指正他人：勸人改過、責善、兄弟間的勸誡

## property — 財物與交易（偷盜、詐欺、交易、利息、債務、求財與用財）
- `property.theft` 偷盜與不與取：未經同意取走他人財物
- `property.fraud` 詐欺與不公平交易
- `property.fair_trade` 公平交易與度量衡
- `property.usury` 利息與放貸
- `property.debt` 債務與歸還
- `property.wages` 工資與僱傭
- `property.bribery` 賄賂
- `property.restitution` 賠償與歸還：對造成的損失加以賠償、歸還取走的東西
- `property.lost_property` 遺失物
- `property.inheritance` 繼承
- `property.ownership` 財產權與共有
- `property.wealth_acquisition` 求財之道（義與利）：財富可否追求、以何種方式取得
  ▸ 財富可否追求、以何種方式取得（義與利）。不包括：貪欲（mind.*）、布施（generosity.*）。
- `property.wealth_use` 財富的使用：儉約、奢侈、積蓄、分配、與人分享

## generosity — 布施、救助與款待（布施、救濟、款待、助人、供養與宗教捐獻）
- `generosity.giving` 布施與施捨：把自己的財物給予他人（一般性）
- `generosity.poor` 救濟貧困
- `generosity.hospitality` 款待客人與旅人
- `generosity.helping` 助人與救急：在他人需要時給予協助（非財物為主）
- `generosity.motive` 施予的動機與方式：不求回報、暗中施捨、恭敬地給
- `generosity.care_sick` 照顧病人
- `generosity.supporting_religious` 供養宗教人士：供養僧侶、祭司、教會人員
- `generosity.religious_dues` 什一、天課與宗教捐獻

## sexuality — 性與婚姻（邪淫、通姦、貞潔、婚姻、離婚、欲望）
- `sexuality.adultery` 通姦
- `sexuality.misconduct` 邪淫（一般性的性不當行為）
- `sexuality.chastity` 貞潔、獨身與梵行
- `sexuality.desire` 淫欲與色欲：對性的欲望、念頭本身的評價
- `sexuality.marriage` 婚姻的締結與意義
- `sexuality.marital_relations` 夫妻性生活
- `sexuality.divorce` 離婚
- `sexuality.polygamy` 多偶
- `sexuality.incest` 亂倫
- `sexuality.same_sex` 同性性行為
- `sexuality.procreation` 生育
- `sexuality.modesty` 端莊、服飾與男女之防

## family — 家庭與孝親（孝、父母與子女、夫妻、兄弟、祖先、親疏）
- `family.filial_piety` 孝：奉養與尊敬父母
- `family.obedience_parents` 順從父母與其界限
- `family.remonstrance` 勸諫父母
- `family.parental_duties` 父母對子女的責任：養育、教導、婚配、傳承
- `family.spouses` 夫妻的義務與關係
- `family.siblings` 兄弟姊妹
- `family.ancestors` 祖先、宗族與傳宗接代
- `family.elderly` 敬老與奉養老人
- `family.kin_priority` 親疏有別與對親人的優先：對家人親族的義務是否優先於他人

## relationships — 人際、互惠與對待他人（互惠、仁愛、悲憫、對敵人、寬恕、感恩、友誼、忠信）
- `relationships.golden_rule` 互惠原則（己所不欲勿施於人等）
- `relationships.benevolence` 仁愛與善意：對他人的一般善意與愛
- `relationships.compassion` 悲憫與同情：對他人痛苦的感受與想解除之心
- `relationships.enemies` 對敵人與傷害者的回應
- `relationships.retaliation` 報復與以牙還牙
- `relationships.forgiveness` 寬恕
- `relationships.gratitude` 感恩與報恩
- `relationships.friendship` 交友與擇友
- `relationships.loyalty` 忠誠與忠信
  ▸ 對朋友、主人、團體的忠誠與忠信。君臣之忠用 governance.loyalty_ruler。
- `relationships.respect` 尊重他人：不輕慢、不羞辱、尊重人的地位與感受
  ▸ 對他人地位與感受的尊重、不輕慢。不包括：對聖者、師長的恭敬禮拜（worship.devotion、family.*、social.ritual_propriety）；不要作為「不尊重任何人」的通用補充概念。
- `relationships.judging` 論斷他人
- `relationships.teachers` 尊師與師生關係
- `relationships.elders` 長幼與敬長
- `relationships.reconciliation` 和解與調停
- `relationships.impartiality` 平等對待與不偏私

## justice — 公義、審判與刑罰（公正、刑罰、死刑、審判、權利、為弱者伸張、奴役）
- `justice.fairness` 公正無私
- `justice.punishment` 刑罰的目的與尺度
- `justice.capital_punishment` 死刑
- `justice.courts` 審判與司法程序
- `justice.rights` 權利與人的尊嚴
- `justice.equality` 法律與身分上的平等
- `justice.oppressed` 為弱者伸張正義：孤兒、寡婦、窮人、寄居者
- `justice.slavery` 奴役與人身自由
- `justice.retribution` 罪罰相當
- `justice.mercy` 寬赦
- `justice.responsibility` 罪責的歸屬：個人罪責、集體或連坐、意圖與過失

## governance — 政治與治理（統治者的德性、仁政、法治與德治、忠君、諫諍、暴君、賦稅）
- `governance.ruler_virtue` 統治者的德性
  ▸ 統治者個人應有的德性（修己、儉、不貪、以身作則）。不包括：施政措施（governance.benevolent_rule、taxation）、用人（governance.officials）。
- `governance.benevolent_rule` 仁政與養民
  ▸ 以養民、輕刑、薄斂等施政照顧人民。不包括：統治者的個人德性（ruler_virtue）、泛泛的「和」。
- `governance.law_vs_virtue` 以法治或以德禮治
- `governance.loyalty_ruler` 忠君與為臣之道
  ▸ 只用於臣民對君主的忠誠、事君之道本身被談到時（盡忠、諫、去留）。不包括：一般的君臣相處、臣的職責與能力（陳力就列→governance.officials）、敬君（relationships.respect）、拒絕參與弒逆的個人操守（self.integrity）；原文沒有「忠」而只有朱注談忠時不可用於原文主張。
- `governance.remonstrance` 諫諍
- `governance.tyranny` 暴君與反抗
- `governance.obedience_state` 服從政權與法律
- `governance.taxation` 賦稅與徭役
  ▸ 只用於原文談到賦稅、徭役、徵斂時。往役、服從命令本身不是賦稅。
- `governance.officials` 選賢與官吏
  ▸ 選用賢能、官吏的職責與出仕的條件。不包括：忠君本身（loyalty_ruler）、一般的學習（knowledge.learning）。
- `governance.public_good` 公共事務與公益

## social — 禮、身分與社會秩序（禮、名分、尊卑、恭敬、種姓、性別角色、名譽、和諧）
- `social.ritual_propriety` 禮與合宜的行為
  ▸ 禮作為行為規範（依禮而行、非禮勿動）。不包括：只是場合中的具體儀節（social.etiquette）或祭祀（worship.*）。
- `social.roles` 名分與角色義務
- `social.hierarchy` 尊卑與等級
- `social.deference` 恭敬與謙讓
- `social.caste` 種姓與身分制度
- `social.gender_roles` 男女角色與地位
- `social.etiquette` 禮貌與儀態
- `social.reputation` 名譽與榮辱
- `social.harmony` 和諧
- `social.custom` 風俗與傳統的遵循

## community — 群體、宗教共同體與外人（共同體義務、群體忠誠、外人與陌生人、傳教、背教、擇友）
- `community.religious_community` 宗教共同體的義務：僧團、教會、烏瑪、會眾
- `community.group_loyalty` 對群體的忠誠
- `community.outsiders` 對外人、外邦人與異教徒
- `community.strangers` 寄居者與陌生人
- `community.association` 交往對象的選擇：親近善人、遠離惡人
  ▸ 交往對象的選擇：親近善人、遠離惡人（擇友、近善知識）。不包括：一般的交友之道或社群生活。
- `community.proselytizing` 傳教與弘法
- `community.apostasy` 背教與異端
- `community.public_service` 公共服務與利他

## worship — 宗教實踐與崇拜（祈禱、敬拜、偶像、聖日、獻祭、潔淨、朝聖、誓願）
- `worship.prayer` 祈禱與禮拜
- `worship.one_god` 敬拜獨一神
- `worship.idolatry` 偶像崇拜
- `worship.holy_days` 安息日、聖日與齋日
- `worship.sacrifice` 獻祭與供奉
- `worship.purity` 宗教潔淨
- `worship.pilgrimage` 朝聖
- `worship.divine_name` 神名與神聖之物的敬畏
- `worship.sincerity` 宗教行為的真誠：不為人看、不以宗教行為求名
- `worship.devotion` 虔信與皈依
  ▸ 對神、佛、三寶的虔信、皈依、禮拜。不包括：勸人生信解、去疑（knowledge.right_view 或 proposed:）。
- `worship.divination` 占卜、巫術與迷信
  ▸ 占卜、星相、預言。醫療、咒術、儀式各有不同，不要都放這裡。
- `worship.scripture` 誦讀與尊重經典
- `worship.vows` 宗教誓願與受戒

## death — 死亡、喪葬與祭祀（喪禮、守喪、祭祖、面對死亡）
- `death.funeral` 喪禮
- `death.mourning` 守喪
- `death.ancestor_rites` 祭祀祖先
- `death.attitude` 面對死亡的態度

## consumption — 飲食與致醉物（酒與毒品、肉食與素食、飲食禁忌、齋戒、節制、健康飲食）
- `consumption.alcohol` 酒與致醉物
- `consumption.drugs_tobacco` 毒品與菸草
- `consumption.meat` 肉食與素食
- `consumption.dietary_laws` 食物禁忌與潔食規定：依宗教或禮制區分可食與不可食
- `consumption.fasting` 齋戒與禁食
- `consumption.moderation` 飲食節制
- `consumption.meal_times` 進食時間：如過午不食、齋月日間不食
- `consumption.sugar_salt_fat` 糖、鹽、脂肪的攝取
- `consumption.healthy_foods` 蔬果、全穀等健康飲食
- `consumption.waste` 不浪費食物與物資

## health — 身體、健康與衛生（身體活動、久坐、睡眠、清潔、求醫、疾病預防、心理健康）
- `health.physical_activity` 身體活動與運動
- `health.sedentary` 久坐
- `health.sleep` 睡眠與作息
- `health.hygiene` 清潔與衛生
- `health.medical_care` 求醫與醫療
- `health.body_care` 愛惜身體：不毀傷身體、保養身體
- `health.disease_prevention` 疾病預防
- `health.mental_health` 心理健康

## self — 自我修養與德性（修身、自省、誠、謙、勤、言行一致、良知、中道）
- `self.cultivation` 修身與成德
  ▸ 以修身、成德為對象的主張（修身為本、為己之學）。不包括：任何「好的行為」的總稱——有更具體的概念時用具體的；原文沒有談修身而只有注釋談時不用。
- `self.self_examination` 自省
  ▸ 反省、內省自己的過失。不包括：「禍由自取」之類的因果陳述（那是後果或理由，不是要求自省）。
- `self.sincerity` 誠與誠意
- `self.humility` 謙遜
- `self.diligence` 精進與不放逸
  ▸ 努力、不懈怠、不放逸（appamāda、viriya）。不包括：心不怯弱、勇氣（courage.*）、一般的修行。
- `self.integrity` 言行一致與表裡如一
  ▸ 言行一致、表裡如一、不因處境改變操守。不包括：誠實說話（speech.truthfulness）、守諾（speech.promises）。
- `self.exemplar` 效法聖賢與理想人格：君子、聖人、阿羅漢、聖徒等理想人格
  ▸ 以理想人格為**範本**、要人效法（見賢思齊、學聖人）。不包括：只是描述君子／小人的分別而沒有要人效法——那種句子用它所談的具體德性或行為。
- `self.conscience` 良知、本心與內在善端
- `self.shame` 知恥
- `self.patience` 忍耐與忍辱
- `self.mean` 中道、中庸與適度
  ▸ 明白談中道、適度、過與不及。不包括：任何溫和的建議。
- `self.core_virtue` 核心德目與德性的整體
  ▸ 談德目的總體或某一德作為一切德的根本（仁為眾德之總）。不包括：個別德目的一般讚揚。
- `self.autonomy` 自主與自律

## mind — 心念、情緒與欲望（節欲、瞋、貪、嫉、慢、知足、平等心、正念、意圖）
- `mind.temperance` 節制欲望
  ▸ 節制欲望（飲食、享樂）。不包括：感官享樂本身的評價（mind.sensual_pleasure）、守護根門（若有更具體概念）。
- `mind.anger` 憤怒與瞋
- `mind.ill_will` 怨恨與惡意
- `mind.greed` 貪與貪求
- `mind.envy` 嫉妒
- `mind.pride` 驕慢
- `mind.contentment` 知足與少欲
- `mind.equanimity` 平等心與不動心
- `mind.sensual_pleasure` 感官享樂
  ▸ 對感官享樂（kāma）的評價。不包括：一般的欲望節制（mind.temperance）、情慾（sexuality.*）。
- `mind.attachment` 執著與渴愛
- `mind.fear` 憂懼與焦慮
- `mind.mindfulness` 正念、專注與禪定
  ▸ 念（sati）、正念、專注的修習。禪那（jhāna）整體、增上心（adhicitta）、定（samādhi）不等於念——沒有更合適的概念時用 proposed:。
- `mind.intention` 意圖與心念的道德地位：心念本身是否算作善惡、業
- `mind.joy` 喜與隨喜

## wellbeing — 苦、幸福與人生目的（幸福、苦、心安、快樂的價值、解脫與救贖、命運）
- `wellbeing.happiness` 幸福與好的生活
- `wellbeing.suffering` 苦的理解與回應
- `wellbeing.tranquility` 心安與寧靜
- `wellbeing.pleasure` 快樂與痛苦的價值
- `wellbeing.liberation` 解脫、救贖與終極目標
- `wellbeing.fate` 命運、天命與接受
  ▸ 天命、命運作為規範的根據。描述「順天者存」的因果句通常是後果或前提，不是對天命的立場。

## knowledge — 學習、知識與智慧（學習、教導、智慧、正見、求真、研讀經典）
- `knowledge.learning` 學習
  ▸ 學習、求知、讀書的要求或讚許。陳述「學成」「知之」的事實句不是讚揚學習。
- `knowledge.teaching` 教導與傳授
- `knowledge.wisdom` 智慧與明辨
  ▸ 智慧、明辨是非作為德性。不包括：知識、學習本身（knowledge.learning）、正見（knowledge.right_view）。
- `knowledge.right_view` 正見與正確的信念
  ▸ 正見（sammā-diṭṭhi）、正確信念的要求。不包括：一般的智慧（knowledge.wisdom）。
- `knowledge.inquiry` 求真與探究
- `knowledge.scripture_study` 研讀經典

## work — 工作與生計（正當生計、勤勞、不當職業、休息、職業責任）
- `work.livelihood` 正當生計
- `work.diligence` 勤勞與不怠惰
- `work.forbidden_trades` 不當或禁止的職業
- `work.rest` 休息與工作的節律
- `work.professional_duty` 職業責任：醫者、官員、商人、教師等職責

## nature — 動物與自然（對待動物（殺生以外）、草木、自然環境）
- `nature.animal_treatment` 對待動物（殺生以外）：役使、照顧、虐待
- `nature.plants` 草木與植物
- `nature.environment` 自然環境與資源

## monastic — 出家與修行生活（出家、衣食住、財物、與在家眾及異性的界限、僧團程序、威儀、懺悔）
- `monastic.ordination` 出家與受戒
- `monastic.possessions` 出家人的財物：衣缽、金錢、用具的持有
  ▸ 出家人的衣缽、金錢、用具的持有與處理。
- `monastic.alms` 乞食與受供
  ▸ 乞食、受供的方式與規範。不包括：出家人持有財物（monastic.possessions）、在家人布施（generosity.*）。
- `monastic.food` 出家人的飲食規定
- `monastic.robes_dwelling` 衣、住處與用具
- `monastic.laity_relations` 與在家眾的往來
  ▸ 出家人與在家眾的一般往來（拜訪、說法、受請）。不包括：媒合、傳話、與女人獨處等具體學處——那些用它們自己的具體概念或 proposed:。
- `monastic.opposite_sex` 與異性的界限
- `monastic.sangha_procedures` 僧團議事與羯磨
  ▸ 僧團的議事、羯磨、舉罪、出罪程序本身。不包括：個別學處的內容。
- `monastic.deportment` 威儀：行住坐臥、進食、說法時的舉止
- `monastic.confession` 懺悔與出罪程序
- `monastic.disputes` 僧團爭議的處理
- `monastic.teacher_pupil` 和尚與弟子的義務
- `monastic.asceticism` 苦行、頭陀行與出離
- `monastic.nuns` 比丘尼與比丘的關係

## repair — 過失、悔改與補救（悔改、懺悔、認罪、贖罪、改過）
- `repair.repentance` 悔改與懺悔
- `repair.confession` 認罪與告白
- `repair.atonement` 贖罪與補贖
- `repair.correcting_faults` 改過

## courage — 勇氣、犧牲與受苦（勇氣、殉道與舍生取義、受逼迫）
- `courage.bravery` 勇氣
- `courage.martyrdom` 殉道與舍生取義
  ▸ 為義或信仰捨命。不包括：一般的勇氣或不怕死的心理準備。
- `courage.persecution` 受逼迫時的態度

## meta — 倫理的根據與方法（最高原則、道德知識、義務與結果、行善動機、例外與權變、人性、普遍與差等）
- `meta.supreme_principle` 最高原則或總綱：如仁、愛、定言令式、效益原則、一以貫之
- `meta.moral_knowledge` 如何知道善惡：良知、啟示、理性、經驗、傳統
- `meta.duty_vs_consequence` 依義務或依結果判斷
- `meta.motivation` 為何行善：賞罰、本性、愛、理性
- `meta.exceptions` 規則的例外與權變：經與權、規則何時可以破例
  ▸ 主張**談論**規則的例外與權變（經與權）。一般主張有例外時，例外放 exceptions 欄位，不要加本概念。
- `meta.human_nature` 人性善惡
- `meta.universality` 普遍之愛與差等之愛
- `meta.relativism` 道德的普遍性與相對性

## 立場 stance
- `require` 必須 — obligation: the act/attitude is required
- `recommend` 應當／建議 — encouraged, exhorted or recommended but not strictly required
- `permit` 允許 — explicitly allowed
- `praise` 讚揚 — a virtue, person or ideal is praised
- `discourage` 勸阻／不建議 — advised against but not forbidden
- `prohibit` 禁止 — forbidden
- `condemn` 譴責 — a vice, act or person is condemned
- `exempt` 豁免／例外 — states an exception to or exemption from another norm
- `rank` 價值排序 — ranks values or duties (A over B)
- `define` 界定 — says what a virtue/duty consists in
  ▸ `define`（界定）只用於原文說明某德或某義務**是什麼**（「孝而不敬，何以別乎」）。描述、定性、歸類一個行為（「這是臭穢」「這就是堯」）不是 define。

## 適用對象 population.tags
`all_people` 所有人、`adherents` 該傳統的信徒、`laity` 在家眾／一般信徒、`householders` 家主、`monastics` 出家眾、`bhikkhus` 比丘、`bhikkhunis` 比丘尼、`novices` 沙彌／沙彌尼、`clergy` 神職人員／祭司、`renunciants` 苦行者／遁世者、`rulers` 統治者、`officials` 官員／臣、`judges` 審判者、`soldiers` 軍人、`junzi` 君子／有志修身者、`scholars` 士／讀書人、`teachers` 師長、`students` 學生／弟子、`parents` 父母、`children` 子女、`sons` 兒子、`daughters` 女兒、`husbands` 丈夫、`wives` 妻子、`men` 男性、`women` 女性、`elders` 長者、`youth` 年輕人、`rich` 富人、`poor` 窮人、`merchants` 商人、`physicians` 醫者、`researchers` 研究者、`employers` 雇主、`servants_slaves` 僕人／奴隸、`strangers` 寄居者／外人、`sick` 病人、`travelers` 旅人、`pregnant` 孕婦、`brahmins` 婆羅門、`kshatriyas` 剎帝利、`vaishyas` 吠舍、`shudras` 首陀羅、`infants_under5` 5 歲以下兒童、`children_5_17` 5–17 歲兒童與青少年、`adults_18_64` 18–64 歲成人、`older_adults_65plus` 65 歲以上長者、`pregnant_postpartum` 孕期與產後婦女、`people_with_conditions` 有慢性病或身心障礙者、`drinkers` 飲酒者、`governments` 政府／國家

## 理由類型 justifications[].kind
`analogy` 類比、`thought_experiment` 思想實驗、`conceptual_definition` 概念界定、`reciprocity` 互惠、`appeal_to_authority` 訴諸權威、`divine_command` 神的命令、`imitation_of_god` 效法神、`appeal_to_consequence` 訴諸後果、`appeal_to_human_nature` 訴諸人性、`rhetorical_question` 反問、`exemplar` 典範、`karma` 業報、`liberation` 解脫／救贖／成聖、`cosmic_order` 天道、法、宇宙秩序、`social_harmony` 社會秩序與和諧、`relationship_role` 角色關係、`virtue_character` 成就品格、`emotion_sympathy` 同情與情感、`self_interest` 自身福祉、`utility` 整體效益、`rational_principle` 理性與普遍化、`rights_dignity` 權利與尊嚴、`purity` 潔淨、`tradition_precedent` 傳統與先例、`empirical_evidence` 實證研究、`protecting_community` 保護共同體與其聲譽、`other` 其他

## 後果類型 claimed_consequences[].outcome_type
`character` 品格、`relational` 人際關係、`social_political` 社會與政治、`supernatural_reward` 超自然賞報、`supernatural_status` 超自然身分、`moral_evaluation` 道德評價、`karmic_rebirth` 業報與來世、`liberation_salvation` 解脫、救贖、天國、`divine_punishment` 神罰、`health_risk` 健康風險（統計）、`worldly_benefit` 現世利益、`worldly_harm` 現世損害、`psychological` 心理狀態、`legal_penalty` 法律刑罰、`communal_sanction` 團體處分、`other` 其他

## 強度 strength.level
- `absolute` 根本、無例外 — a fundamental rule whose breach is gravest (e.g. pārājika) or stated without exception
- `strong` 強 — clearly binding / strong recommendation
- `moderate` 中 — binding but lesser, or a recommendation of ordinary weight
- `weak` 弱 — minor, advisory, conditional or optional
- `unspecified` 未說明 — the text gives no indication

"""Boundary notes for the reference concepts most often mis-assigned by extraction agents.

Derived from the independent verifiers' stance findings (2026-11-26: 203 verified batches + trial v3.1).
build_ontology.py copies them into concepts.json (`scope_note_zh`); render_ontology_list() writes them
into prompts/v3/ontology-list.md. Format: 包括…；不包括…（改用…）.
"""

SCOPE_NOTES = {
    "governance.loyalty_ruler": "只用於臣民對君主的忠誠、事君之道本身被談到時（盡忠、諫、去留）。不包括：一般的君臣相處、"
                                "臣的職責與能力（陳力就列→governance.officials）、敬君（relationships.respect）、"
                                "拒絕參與弒逆的個人操守（self.integrity）；原文沒有「忠」而只有朱注談忠時不可用於原文主張。",
    "governance.ruler_virtue": "統治者個人應有的德性（修己、儉、不貪、以身作則）。不包括：施政措施（governance.benevolent_rule、"
                               "taxation）、用人（governance.officials）。",
    "governance.benevolent_rule": "以養民、輕刑、薄斂等施政照顧人民。不包括：統治者的個人德性（ruler_virtue）、泛泛的「和」。",
    "governance.officials": "選用賢能、官吏的職責與出仕的條件。不包括：忠君本身（loyalty_ruler）、一般的學習（knowledge.learning）。",
    "governance.taxation": "只用於原文談到賦稅、徭役、徵斂時。往役、服從命令本身不是賦稅。",
    "self.cultivation": "以修身、成德為對象的主張（修身為本、為己之學）。不包括：任何「好的行為」的總稱——有更具體的概念時用具體的；"
                        "原文沒有談修身而只有注釋談時不用。",
    "self.exemplar": "以理想人格為**範本**、要人效法（見賢思齊、學聖人）。不包括：只是描述君子／小人的分別而沒有要人效法——"
                     "那種句子用它所談的具體德性或行為。",
    "self.core_virtue": "談德目的總體或某一德作為一切德的根本（仁為眾德之總）。不包括：個別德目的一般讚揚。",
    "self.integrity": "言行一致、表裡如一、不因處境改變操守。不包括：誠實說話（speech.truthfulness）、守諾（speech.promises）。",
    "self.mean": "明白談中道、適度、過與不及。不包括：任何溫和的建議。",
    "self.self_examination": "反省、內省自己的過失。不包括：「禍由自取」之類的因果陳述（那是後果或理由，不是要求自省）。",
    "self.diligence": "努力、不懈怠、不放逸（appamāda、viriya）。不包括：心不怯弱、勇氣（courage.*）、一般的修行。",
    "speech.restraint": "慎言、少言、言必有據、不輕易出口。不包括：說話的時機合宜與否之外的其他言語問題（毀謗、惡口、說謊各有概念）。",
    "speech.flattery": "諂媚、巧言令色、以好聽話討好。不包括：一般的言語不實（speech.lying）或口才。",
    "speech.deception": "以言語以外的方式或半真話使人誤信、隱瞞。直接說假話用 speech.lying。",
    "speech.truthfulness": "說真話、言語與事實一致（正面）。不包括：守諾（speech.promises）、信任他人。",
    "speech.promises": "履行承諾與約定。「信」不一定是守諾——「好信」「民無信不立」可能指誠信或信任，依文意選 relationships.loyalty、"
                       "speech.truthfulness 或 governance.*，無法判斷就不要用本概念。",
    "speech.slander": "毀謗、背後說人壞話、離間（pisuṇā vācā）。不包括：一般的批評或「不要這樣說」的制止。",
    "relationships.respect": "對他人地位與感受的尊重、不輕慢。不包括：對聖者、師長的恭敬禮拜（worship.devotion、family.*、"
                             "social.ritual_propriety）；不要作為「不尊重任何人」的通用補充概念。",
    "relationships.loyalty": "對朋友、主人、團體的忠誠與忠信。君臣之忠用 governance.loyalty_ruler。",
    "community.association": "交往對象的選擇：親近善人、遠離惡人（擇友、近善知識）。不包括：一般的交友之道或社群生活。",
    "social.ritual_propriety": "禮作為行為規範（依禮而行、非禮勿動）。不包括：只是場合中的具體儀節（social.etiquette）或祭祀（worship.*）。",
    "knowledge.wisdom": "智慧、明辨是非作為德性。不包括：知識、學習本身（knowledge.learning）、正見（knowledge.right_view）。",
    "knowledge.learning": "學習、求知、讀書的要求或讚許。陳述「學成」「知之」的事實句不是讚揚學習。",
    "knowledge.right_view": "正見（sammā-diṭṭhi）、正確信念的要求。不包括：一般的智慧（knowledge.wisdom）。",
    "mind.mindfulness": "念（sati）、正念、專注的修習。禪那（jhāna）整體、增上心（adhicitta）、定（samādhi）不等於念——"
                        "沒有更合適的概念時用 proposed:。",
    "mind.temperance": "節制欲望（飲食、享樂）。不包括：感官享樂本身的評價（mind.sensual_pleasure）、守護根門（若有更具體概念）。",
    "mind.sensual_pleasure": "對感官享樂（kāma）的評價。不包括：一般的欲望節制（mind.temperance）、情慾（sexuality.*）。",
    "monastic.laity_relations": "出家人與在家眾的一般往來（拜訪、說法、受請）。不包括：媒合、傳話、與女人獨處等具體學處——"
                                "那些用它們自己的具體概念或 proposed:。",
    "monastic.alms": "乞食、受供的方式與規範。不包括：出家人持有財物（monastic.possessions）、在家人布施（generosity.*）。",
    "monastic.possessions": "出家人的衣缽、金錢、用具的持有與處理。",
    "monastic.sangha_procedures": "僧團的議事、羯磨、舉罪、出罪程序本身。不包括：個別學處的內容。",
    "worship.devotion": "對神、佛、三寶的虔信、皈依、禮拜。不包括：勸人生信解、去疑（knowledge.right_view 或 proposed:）。",
    "worship.divination": "占卜、星相、預言。醫療、咒術、儀式各有不同，不要都放這裡。",
    "meta.exceptions": "主張**談論**規則的例外與權變（經與權）。一般主張有例外時，例外放 exceptions 欄位，不要加本概念。",
    "property.wealth_acquisition": "財富可否追求、以何種方式取得（義與利）。不包括：貪欲（mind.*）、布施（generosity.*）。",
    "courage.martyrdom": "為義或信仰捨命。不包括：一般的勇氣或不怕死的心理準備。",
    "wellbeing.fate": "天命、命運作為規範的根據。描述「順天者存」的因果句通常是後果或前提，不是對天命的立場。",
}

STANCE_NOTE = ("`define`（界定）只用於原文說明某德或某義務**是什麼**（「孝而不敬，何以別乎」）。描述、定性、歸類一個行為"
               "（「這是臭穢」「這就是堯」）不是 define。")

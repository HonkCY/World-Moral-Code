"""Book table for the bible group: ids, names, canonical grouping, dating (metadata only).

Chinese titles of the Old and New Testament books are read from the CUV source files at build
time (\\h line); the Deuterocanon is not in the CUV, so its Chinese names are given here
(Catholic name first, Protestant name in brackets).
"""

OT_DIV = {
    "torah": ("Torah (Pentateuch)", "妥拉（摩西五經）"),
    "former": ("Nevi'im: Former Prophets", "先知書・前先知書"),
    "latter": ("Nevi'im: Latter Prophets", "先知書・後先知書"),
    "twelve": ("Nevi'im: The Twelve", "先知書・十二小先知"),
    "ketuvim": ("Ketuvim (Writings)", "聖卷（文集）"),
}
NT_DIV = {
    "gospels": ("Gospels", "福音書"),
    "acts": ("Acts", "使徒行傳"),
    "pauline": ("Pauline Epistles", "保羅書信"),
    "general": ("Hebrews and General Epistles", "希伯來書與普通書信"),
    "rev": ("Revelation", "啟示錄"),
}
DC_DIV = {
    "co": ("Deuterocanonical books (Catholic and Orthodox canon)", "第二正典（天主教與東正教正典）"),
    "o": ("Additional books of the Orthodox canon", "東正教正典的其他書卷"),
    "app": ("Appendix books (Slavonic Bible / Vulgate / Septuagint appendix)", "附錄書卷（斯拉夫文聖經、武加大、七十士譯本附錄）"),
}

TORAH_DATE = "傳統歸於摩西；學界多認為由多個來源與編修層累積而成，約於前 6–前 5 世紀（波斯時期）定型。"
DTR_DATE = "敘述以色列進入迦南至亡國；學界多認為屬『申命記學派歷史』，約前 7–前 6 世紀編成，其後續有編修。"
PASTORAL = "教牧書信，傳統歸於保羅；學界多認為是保羅身後的託名作品，約 80–110 年。"

# (usfm, work id, English name, abbreviation, osis/file key, division, Hebrew title, date)
OT = [
    ("GEN", "genesis", "Genesis", "Gen", "Gen", "torah", "בראשית", TORAH_DATE),
    ("EXO", "exodus", "Exodus", "Exod", "Exod", "torah", "שמות", TORAH_DATE),
    ("LEV", "leviticus", "Leviticus", "Lev", "Lev", "torah", "ויקרא", TORAH_DATE),
    ("NUM", "numbers", "Numbers", "Num", "Num", "torah", "במדבר", TORAH_DATE),
    ("DEU", "deuteronomy", "Deuteronomy", "Deut", "Deut", "torah", "דברים",
     "核心法典（12–26 章）多認為與前 7 世紀約西亞改革有關；全書於前 6–前 5 世紀定型。傳統歸於摩西。"),
    ("JOS", "joshua", "Joshua", "Josh", "Josh", "former", "יהושע", DTR_DATE),
    ("JDG", "judges", "Judges", "Judg", "Judg", "former", "שופטים", DTR_DATE),
    ("1SA", "1-samuel", "1 Samuel", "1Sam", "1Sam", "former", "שמואל א", DTR_DATE),
    ("2SA", "2-samuel", "2 Samuel", "2Sam", "2Sam", "former", "שמואל ב", DTR_DATE),
    ("1KI", "1-kings", "1 Kings", "1Kgs", "1Kgs", "former", "מלכים א", DTR_DATE),
    ("2KI", "2-kings", "2 Kings", "2Kgs", "2Kgs", "former", "מלכים ב", DTR_DATE),
    ("ISA", "isaiah", "Isaiah", "Isa", "Isa", "latter", "ישעיהו",
     "1–39 章多歸於前 8 世紀的先知以賽亞（含後來增補）；40–55 章約前 6 世紀被擄期；56–66 章約前 6 世紀末–前 5 世紀。"),
    ("JER", "jeremiah", "Jeremiah", "Jer", "Jer", "latter", "ירמיהו", "先知耶利米活動於前 627–約前 580 年；書卷其後經編修（希伯來文本與七十士譯本篇幅、次序不同）。"),
    ("EZK", "ezekiel", "Ezekiel", "Ezek", "Ezek", "latter", "יחזקאל", "前 6 世紀（巴比倫被擄期，約前 593–前 571 年）。"),
    ("HOS", "hosea", "Hosea", "Hos", "Hos", "twelve", "הושע", "前 8 世紀中後期（北國以色列）。"),
    ("JOL", "joel", "Joel", "Joel", "Joel", "twelve", "יואל", "年代不確定；學界多主張波斯時期（約前 5–前 4 世紀）。"),
    ("AMO", "amos", "Amos", "Amos", "Amos", "twelve", "עמוס", "前 8 世紀中葉（約前 760–前 750 年）。"),
    ("OBA", "obadiah", "Obadiah", "Obad", "Obad", "twelve", "עובדיה", "約前 6 世紀（耶路撒冷陷落後）。"),
    ("JON", "jonah", "Jonah", "Jonah", "Jonah", "twelve", "יונה", "故事背景前 8 世紀；成書多認為約前 5–前 4 世紀。"),
    ("MIC", "micah", "Micah", "Mic", "Mic", "twelve", "מיכה", "前 8 世紀末（部分章節可能較晚）。"),
    ("NAM", "nahum", "Nahum", "Nah", "Nah", "twelve", "נחום", "前 7 世紀（尼尼微於前 612 年陷落前後）。"),
    ("HAB", "habakkuk", "Habakkuk", "Hab", "Hab", "twelve", "חבקוק", "前 7 世紀末（巴比倫興起時）。"),
    ("ZEP", "zephaniah", "Zephaniah", "Zeph", "Zeph", "twelve", "צפניה", "前 7 世紀（約西亞年間）。"),
    ("HAG", "haggai", "Haggai", "Hag", "Hag", "twelve", "חגי", "前 520 年。"),
    ("ZEC", "zechariah", "Zechariah", "Zech", "Zech", "twelve", "זכריה", "1–8 章約前 520–前 518 年；9–14 章較晚（約前 5–前 4 世紀）。"),
    ("MAL", "malachi", "Malachi", "Mal", "Mal", "twelve", "מלאכי", "約前 5 世紀（第二聖殿重建之後）。"),
    ("PSA", "psalms", "Psalms", "Ps", "Ps", "ketuvim", "תהלים", "個別詩篇自王國時期至波斯時期陸續寫成；全集約前 3–前 2 世紀前後定型。傳統將許多詩篇歸於大衛。"),
    ("PRO", "proverbs", "Proverbs", "Prov", "Prov", "ketuvim", "משלי", "收集王國時期至波斯時期的箴言；約前 5–前 4 世紀編成。傳統歸於所羅門。"),
    ("JOB", "job", "Job", "Job", "Job", "ketuvim", "איוב", "約前 6–前 4 世紀。"),
    ("SNG", "song-of-songs", "Song of Songs", "Song", "Song", "ketuvim", "שיר השירים", "年代不確定，約前 5–前 3 世紀；傳統歸於所羅門。"),
    ("RUT", "ruth", "Ruth", "Ruth", "Ruth", "ketuvim", "רות", "年代有爭議，約前 6–前 4 世紀。"),
    ("LAM", "lamentations", "Lamentations", "Lam", "Lam", "ketuvim", "איכה", "耶路撒冷於前 587/586 年陷落之後；傳統歸於耶利米。"),
    ("ECC", "ecclesiastes", "Ecclesiastes", "Eccl", "Eccl", "ketuvim", "קהלת", "約前 3 世紀；傳統歸於所羅門。"),
    ("EST", "esther", "Esther", "Esth", "Esth", "ketuvim", "אסתר", "約前 4–前 3 世紀。"),
    ("DAN", "daniel", "Daniel", "Dan", "Dan", "ketuvim", "דניאל", "故事背景前 6 世紀；學界多認為全書約於前 2 世紀中葉（約前 164 年）完成。2:4b–7:28 為亞蘭文。"),
    ("EZR", "ezra", "Ezra", "Ezra", "Ezra", "ketuvim", "עזרא", "約前 5–前 4 世紀；4:8–6:18、7:12–26 為亞蘭文。"),
    ("NEH", "nehemiah", "Nehemiah", "Neh", "Neh", "ketuvim", "נחמיה", "約前 5–前 4 世紀（含尼希米的第一人稱回憶錄）。"),
    ("1CH", "1-chronicles", "1 Chronicles", "1Chr", "1Chr", "ketuvim", "דברי הימים א", "約前 4 世紀（波斯時期晚期）。"),
    ("2CH", "2-chronicles", "2 Chronicles", "2Chr", "2Chr", "ketuvim", "דברי הימים ב", "約前 4 世紀（波斯時期晚期）。"),
]
# canonical Christian (and WEB) order of the Old Testament books
OT_ORDER = ["GEN", "EXO", "LEV", "NUM", "DEU", "JOS", "JDG", "RUT", "1SA", "2SA", "1KI", "2KI", "1CH",
            "2CH", "EZR", "NEH", "EST", "JOB", "PSA", "PRO", "ECC", "SNG", "ISA", "JER", "LAM", "EZK",
            "DAN", "HOS", "JOL", "AMO", "OBA", "JON", "MIC", "NAM", "HAB", "ZEP", "HAG", "ZEC", "MAL"]

NT = [
    ("MAT", "matthew", "Matthew", "Matt", "Matt", "gospels", "約 80–90 年；作者傳統上歸於使徒馬太。"),
    ("MRK", "mark", "Mark", "Mark", "Mark", "gospels", "約 65–75 年；多認為是最早寫成的福音書。"),
    ("LUK", "luke", "Luke", "Luke", "Luke", "gospels", "約 80–90 年；與使徒行傳同一作者（傳統歸於路加）。"),
    ("JHN", "john", "John", "John", "John", "gospels", "約 90–100 年。"),
    ("ACT", "acts", "Acts", "Acts", "Acts", "acts", "約 80–90 年；與路加福音同一作者。"),
    ("ROM", "romans", "Romans", "Rom", "Rom", "pauline", "約 57 年（保羅）。"),
    ("1CO", "1-corinthians", "1 Corinthians", "1Cor", "1Cor", "pauline", "約 53–55 年（保羅）。"),
    ("2CO", "2-corinthians", "2 Corinthians", "2Cor", "2Cor", "pauline", "約 55–56 年（保羅；可能由數封書信合編）。"),
    ("GAL", "galatians", "Galatians", "Gal", "Gal", "pauline", "約 50–55 年（保羅）。"),
    ("EPH", "ephesians", "Ephesians", "Eph", "Eph", "pauline", "約 60–90 年；是否出自保羅本人有爭議。"),
    ("PHP", "philippians", "Philippians", "Phil", "Phil", "pauline", "約 54–62 年（保羅，寫於監禁中）。"),
    ("COL", "colossians", "Colossians", "Col", "Col", "pauline", "約 60–80 年；是否出自保羅本人有爭議。"),
    ("1TH", "1-thessalonians", "1 Thessalonians", "1Thess", "1Thess", "pauline", "約 50 年（保羅）；現存最早的新約文獻之一。"),
    ("2TH", "2-thessalonians", "2 Thessalonians", "2Thess", "2Thess", "pauline", "約 50–90 年；是否出自保羅本人有爭議。"),
    ("1TI", "1-timothy", "1 Timothy", "1Tim", "1Tim", "pauline", PASTORAL),
    ("2TI", "2-timothy", "2 Timothy", "2Tim", "2Tim", "pauline", PASTORAL),
    ("TIT", "titus", "Titus", "Titus", "Titus", "pauline", PASTORAL),
    ("PHM", "philemon", "Philemon", "Phlm", "Phlm", "pauline", "約 54–62 年（保羅，寫於監禁中）。"),
    ("HEB", "hebrews", "Hebrews", "Heb", "Heb", "general", "約 60–95 年；作者不詳。"),
    ("JAS", "james", "James", "Jas", "Jas", "general", "約 50–100 年；傳統歸於耶穌的兄弟雅各。"),
    ("1PE", "1-peter", "1 Peter", "1Pet", "1Pet", "general", "約 60–90 年；傳統歸於使徒彼得。"),
    ("2PE", "2-peter", "2 Peter", "2Pet", "2Pet", "general", "約 100–130 年；學界多認為是託名作品。"),
    ("1JN", "1-john", "1 John", "1John", "1John", "general", "約 90–110 年。"),
    ("2JN", "2-john", "2 John", "2John", "2John", "general", "約 90–110 年。"),
    ("3JN", "3-john", "3 John", "3John", "3John", "general", "約 90–110 年。"),
    ("JUD", "jude", "Jude", "Jude", "Jude", "general", "約 50–100 年。"),
    ("REV", "revelation", "Revelation", "Rev", "Rev", "rev", "約 95 年（羅馬皇帝多米田時期）。"),
]

AUTH_CO = ("天主教與東正教（希臘、俄羅斯等）視為正典（天主教稱『第二正典』）；新教不列入正典，稱為『次經』。"
           "WEB 在本書導言中也如此說明。")
# DC works: (work id, English, abbreviation, zh title, WEB usfm code, chapters/selection, Greek source spec, canon, date)
DC = [
    dict(wid="tobit", en="Tobit", abbr="Tob", zh="多俾亞傳（多比傳）", web="TOB", grc=("TOB",), canon="co",
         date="約前 3–前 2 世紀。WEB 與 Brenton 所據為七十士譯本較短的本子（梵蒂岡抄本系）。"),
    dict(wid="judith", en="Judith", abbr="Jdt", zh="友弟德傳（猶滴傳）", web="JDT", grc=("JDT",), canon="co",
         date="約前 2 世紀末–前 1 世紀初。"),
    dict(wid="esther-greek", en="Esther (Greek additions)", abbr="AddEsth", zh="艾斯德爾傳希臘文補錄（以斯帖補篇）",
         web="ESG", grc=("ESG",), canon="co",
         date="六段增補（A–F）約前 2–前 1 世紀以希臘文寫成或譯成；書末附言（F 段末）提到『托勒密與克麗奧佩脫拉在位第四年』（約前 114 年或前 78/77 年）。"),
    dict(wid="wisdom", en="Wisdom of Solomon", abbr="Wis", zh="智慧篇（所羅門智訓）", web="WIS", grc=("WIS",), canon="co",
         date="約前 1 世紀，可能寫於亞歷山大城，原文為希臘文；託名所羅門。"),
    dict(wid="sirach", en="Sirach (Ecclesiasticus)", abbr="Sir", zh="德訓篇（便西拉智訓）", web="SIR", grc=("SIR",), canon="co",
         date="耶穌・便・西拉約前 180 年以希伯來文寫成；其孫於前 132 年後在埃及譯為希臘文並作序。"),
    dict(wid="baruch", en="Baruch (with the Letter of Jeremiah)", abbr="Bar", zh="巴路克（巴錄書；第 6 章為耶肋米亞書信）",
         web="BAR", grc=("BAR", "LJE"), canon="co",
         date="約前 2–前 1 世紀；第 6 章《耶利米書信》約前 4–前 2 世紀，在部分希臘文抄本與東正教聖經中自成一卷。"),
    dict(wid="1-maccabees", en="1 Maccabees", abbr="1Macc", zh="瑪加伯上（馬加比一書）", web="1MA", grc=("1MA",), canon="co",
         date="約前 100 年，原文為希伯來文，僅存希臘文譯本。"),
    dict(wid="2-maccabees", en="2 Maccabees", abbr="2Macc", zh="瑪加伯下（馬加比二書）", web="2MA", grc=("2MA",), canon="co",
         date="約前 124–前 63 年間，節錄自古利奈人耶孫的五卷史書，原文為希臘文。"),
    dict(wid="prayer-of-azariah", en="Prayer of Azariah and the Song of the Three Young Men", abbr="PrAzar",
         zh="達尼爾書希臘文補錄：阿匝黎雅祈禱與三青年頌（亞撒利雅禱詞與三童歌）", web="DAG", chapters={3: (24, 90)},
         grc=("DAG",), canon="co", date="約前 2–前 1 世紀；在希臘文但以理書中插於 3:23 之後（天主教編為但以理書 3:24–90）。"),
    dict(wid="susanna", en="Susanna", abbr="Sus", zh="達尼爾書希臘文補錄：蘇撒納傳（蘇撒拿傳）", web="DAG", chapters={13: None},
         grc=("SUS",), canon="co", date="約前 2–前 1 世紀；天主教編為但以理書第 13 章。WEB 與 Brenton 所據為狄奧多田（Theodotion）本。"),
    dict(wid="bel-and-the-dragon", en="Bel and the Dragon", abbr="Bel", zh="達尼爾書希臘文補錄：貝耳與大龍（比勒與大龍）",
         web="DAG", chapters={14: None}, grc=("BEL",), canon="co",
         date="約前 2–前 1 世紀；天主教編為但以理書第 14 章。"),
    dict(wid="1-esdras", en="1 Esdras", abbr="1Esd", zh="以斯拉續編上（1 Esdras）", web="1ES", grc=("1ES",), canon="o",
         date="約前 2 世紀，重述歷代志下 35 章至尼希米記 8 章並加入『三個侍衛』故事。"),
    dict(wid="prayer-of-manasseh", en="Prayer of Manasseh", abbr="PrMan", zh="瑪拿西禱詞", web="MAN", grc=("MAN",), canon="o",
         date="約前 2–前 1 世紀。"),
    dict(wid="psalm-151", en="Psalm 151", abbr="Ps151", zh="詩篇第一百五十一篇", web="PS2", grc=("PSA151",), canon="o",
         date="希伯來文較長的版本見於死海古卷 11QPs(a)；希臘文本約前 2 世紀前後。"),
    dict(wid="3-maccabees", en="3 Maccabees", abbr="3Macc", zh="馬加比三書", web="3MA", grc=("3MA",), canon="o",
         date="約前 1 世紀，埃及亞歷山大城的猶太人以希臘文寫成。"),
    dict(wid="2-esdras", en="2 Esdras", abbr="2Esd", zh="以斯拉續編下（2 Esdras）", web="2ES", grc=None, canon="app",
         date="核心部分（3–14 章，即《以斯拉四書》）約 100 年寫成；1–2 章與 15–16 章為 2–3 世紀的基督徒增補。原文已佚，主要靠拉丁文本傳世。"),
    dict(wid="4-maccabees", en="4 Maccabees", abbr="4Macc", zh="馬加比四書", web="4MA", grc=("4MA",), canon="app",
         date="約 1 世紀，以希臘文寫成，帶斯多葛色彩的哲學論說（理性主宰激情）。"),
]

DC_AUTH = {
    "co": AUTH_CO,
    "1-esdras": "希臘正教與俄羅斯正教視為正典；天主教不列入正典，但武加大譯本將它列於附錄（稱《厄斯德拉三書》）；新教視為次經。（依 WEB 導言。）",
    "prayer-of-manasseh": "希臘正教與俄羅斯正教視為正典；武加大譯本列於附錄；天主教與新教不列入正典。（依 WEB 導言。）",
    "psalm-151": "希臘正教與俄羅斯正教視為正典；天主教與新教不列入正典。（依 WEB 導言。）",
    "3-maccabees": "希臘正教與俄羅斯正教視為正典；其他多數教會傳統視為次經。（依 WEB 導言。）",
    "2-esdras": "收於斯拉夫文聖經（稱《以斯拉三書》），並列於武加大附錄（稱《厄斯德拉四書》）；多數教會傳統視為次經；衣索比亞正教會則列入正典。（前半依 WEB 導言。）",
    "4-maccabees": "見於七十士譯本的附錄；多數教會傳統視為次經。（依 WEB 導言。）",
}

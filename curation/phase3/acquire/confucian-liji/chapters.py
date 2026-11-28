"""Chapter table for the 禮記 (conventional 49-chapter order of the 鄭玄注 / 孔穎達疏 text) and
its correspondence to James Legge's "The Lî Kî" (SBE 27-28, 46 books).

Each row: (number, name, Legge book (roman), Legge section within the book or None,
           sacred-texts archive page, Legge's romanised title, English title)
Chapters 31 中庸 and 42 大學 are separate works in this corpus (`zhongyong`, `daxue`).
"""

CHAPTERS = [
    (1, "曲禮上", "I", "I", "liki/liki01.htm", "Khü Lî", "Summary of the Rules of Propriety, Part 1"),
    (2, "曲禮下", "I", "II", "liki/liki01.htm", "Khü Lî", "Summary of the Rules of Propriety, Part 2"),
    (3, "檀弓上", "II", "I", "liki/liki02.htm", "Than Kung", "Than Kung, Part 1"),
    (4, "檀弓下", "II", "II", "liki/liki02.htm", "Than Kung", "Than Kung, Part 2"),
    (5, "王制", "III", None, "liki/liki03.htm", "Wang Kih", "Royal Regulations"),
    (6, "月令", "IV", None, "liki/liki04.htm", "Yüeh Ling", "Proceedings of Government in the Different Months"),
    (7, "曾子問", "V", None, "liki/liki05.htm", "Zang-dze Wan", "The Questions of Zang-dze"),
    (8, "文王世子", "VI", None, "liki/liki06.htm", "Wan Wang Shih-dze", "King Wan as Son and Heir"),
    (9, "禮運", "VII", None, "liki/liki07.htm", "Lî Yun", "The Conveyance of Rites"),
    (10, "禮器", "VIII", None, "liki/liki08.htm", "Lî Khî", "Rules of Propriety in the Formation of Character"),
    (11, "郊特牲", "IX", None, "liki/liki09.htm", "Kiâo Theh Sang", "The Single Victim at the Border Sacrifices"),
    (12, "內則", "X", None, "liki/liki10.htm", "Nêi Zeh", "The Pattern of the Family"),
    (13, "玉藻", "XI", None, "liki2/liki211.htm", "Yü Zâo", "The Jade-Bead Pendants of the Royal Cap"),
    (14, "明堂位", "XII", None, "liki2/liki212.htm", "Ming Thang Wei", "The Places in the Hall of Distinction"),
    (15, "喪服小記", "XIII", None, "liki2/liki213.htm", "Sang Fû Hsiâo Kî", "Record of Smaller Matters in the Dress of Mourning"),
    (16, "大傳", "XIV", None, "liki2/liki214.htm", "Tâ Kwân", "The Great Treatise"),
    (17, "少儀", "XV", None, "liki2/liki215.htm", "Shâo Î", "Smaller Rules of Demeanour"),
    (18, "學記", "XVI", None, "liki2/liki216.htm", "Hsio Kî", "Record on the Subject of Education"),
    (19, "樂記", "XVII", None, "liki2/liki217.htm", "Yo Kî", "Record of Music"),
    (20, "雜記上", "XVIII", "I", "liki2/liki218.htm", "Zâ Kî", "Miscellaneous Records, Part 1"),
    (21, "雜記下", "XVIII", "II", "liki2/liki218.htm", "Zâ Kî", "Miscellaneous Records, Part 2"),
    (22, "喪大記", "XIX", None, "liki2/liki219.htm", "Sang Tâ Kî", "The Greater Record of Mourning Rites"),
    (23, "祭法", "XX", None, "liki2/liki220.htm", "Kî Fâ", "The Law of Sacrifices"),
    (24, "祭義", "XXI", None, "liki2/liki221.htm", "Kî Î", "The Meaning of Sacrifices"),
    (25, "祭統", "XXII", None, "liki2/liki222.htm", "Kî Thung", "A Summary Account of Sacrifices"),
    (26, "經解", "XXIII", None, "liki2/liki223.htm", "King Kieh", "The Different Teaching of the Different Kings"),
    (27, "哀公問", "XXIV", None, "liki2/liki224.htm", "Âi Kung Wan", "Questions of Duke Âi"),
    (28, "仲尼燕居", "XXV", None, "liki2/liki225.htm", "Kung-Nî Yen Kü", "Kung-Nî at Home at Ease"),
    (29, "孔子閒居", "XXVI", None, "liki2/liki226.htm", "Khung-dze Hsien Kü", "Confucius at Home at Leisure"),
    (30, "坊記", "XXVII", None, "liki2/liki227.htm", "Fang Kî", "Record of the Dykes"),
    (32, "表記", "XXIX", None, "liki2/liki229.htm", "Piâo Kî", "The Record on Example"),
    (33, "緇衣", "XXX", None, "liki2/liki230.htm", "Dze Î", "The Black Robes"),
    (34, "奔喪", "XXXI", None, "liki2/liki231.htm", "Pan Sang", "Rules on Hurrying to Mourning Rites"),
    (35, "問喪", "XXXII", None, "liki2/liki232.htm", "Wan Sang", "Questions about Mourning Rites"),
    (36, "服問", "XXXIII", None, "liki2/liki233.htm", "Fû Wan", "Subjects for Questioning about the Mourning Dress"),
    (37, "間傳", "XXXIV", None, "liki2/liki234.htm", "Kien Kwan", "Treatise on Subsidiary Points in Mourning Usages"),
    (38, "三年問", "XXXV", None, "liki2/liki235.htm", "San Nien Wan", "Questions about the Mourning for Three Years"),
    (39, "深衣", "XXXVI", None, "liki2/liki236.htm", "Shan Î", "The Long Dress in One Piece"),
    (40, "投壺", "XXXVII", None, "liki2/liki237.htm", "Thâu Hû", "The Game of Pitch-Pot"),
    (41, "儒行", "XXXVIII", None, "liki2/liki238.htm", "Zû Hsing", "The Conduct of the Scholar"),
    (43, "冠義", "XL", None, "liki2/liki240.htm", "Kwan Î", "The Meaning of the Ceremony of Capping"),
    (44, "昏義", "XLI", None, "liki2/liki241.htm", "Hwan Î", "The Meaning of the Marriage Ceremony"),
    (45, "鄉飲酒義", "XLII", None, "liki2/liki242.htm", "Hsiang Yin Kiû Î", "The Meaning of the Drinking Festivity in the Districts"),
    (46, "射義", "XLIII", None, "liki2/liki243.htm", "Shê Î", "The Meaning of the Ceremony of Archery"),
    (47, "燕義", "XLIV", None, "liki2/liki244.htm", "Yen Î", "The Meaning of the Banquet"),
    (48, "聘義", "XLV", None, "liki2/liki245.htm", "Phing Î", "The Meaning of the Interchange of Missions between Different Courts"),
    (49, "喪服四制", "XLVI", None, "liki2/liki246.htm", "Sang Fû Sze Kih", "The Four Principles Underlying the Dress of Mourning"),
]

EXCLUDED = {31: ("中庸", "zhongyong", "XXVIII"), 42: ("大學", "daxue", "XXXIX")}

# 禮記正義 subpages on zh.wikisource (numbering of the 63-卷 arrangement used by these pages;
# several subpages are redirects to 禮記注疏/NN.x pages, which the API resolves).
_ZY = [f"{i:02d}" for i in range(1, 50)] + [
    "50.1", "50.2", "50.3", "51.1", "51.2", "52", "53", "54", "55", "56.1", "56.2", "57.1", "57.2",
    "58", "59.1", "59.2", "59.3", "60", "61.1", "61.2", "61.3", "62.1", "62.2", "63.1", "63.2"]
ZHENGYI_PAGES = [(k, f"禮記正義/{k}") for k in _ZY]
# Gaps in the 禮記正義 set: 王制 (from 禮記註疏/王制) and the 孟春 part of 月令 (四庫全書本 卷14).
EXTRA_PAGES = [("zhushu-wangzhi", "禮記註疏/王制"), ("skqs-14", "禮記注疏 (四庫全書本)/卷14")]

LEGGE_PAGES = sorted({row[4] for row in CHAPTERS})
LEGGE_EXTRA = ["liki/index.htm", "liki2/index.htm", "liki2/liki200.htm", "liki/liki00.htm"]

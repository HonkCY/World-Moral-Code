"""Labels (English / Traditional Chinese) and context paths for Jacobi's Jaina Sūtras.

English lecture titles are Jacobi's (SBE 22, 45, as in the sacred-texts tables of contents).
The Chinese renderings are the curator's translations of Jacobi's English titles: these works
have no established Chinese titles (stated in the work notes).
"""

from __future__ import annotations

ACA_TITLES = {
    (1, 1): ("Knowledge of the Weapon", "武器之知"),
    (1, 2): ("Conquest of the World", "征服世間"),
    (1, 3): ("Hot and Cold", "冷與熱"),
    (1, 4): ("Righteousness", "正義"),
    (1, 5): ("Essence of the World", "世間的精髓"),
    (1, 6): ("The Cleaning", "滌除"),
    (1, 7): ("Liberation", "解脫"),
    (1, 8): ("The Pillow of Righteousness", "正法之枕"),
    (2, 1): ("Begging of Food", "乞食"),
    (2, 2): ("Begging for a Couch", "乞求住處"),
    (2, 3): ("Walking", "行走"),
    (2, 4): ("Modes of Speech", "言語的方式"),
    (2, 5): ("Begging of Clothes", "乞衣"),
    (2, 6): ("Begging for a Bowl", "乞缽"),
    (2, 7): ("Regulation of Possession", "持有之規範"),
    (2, 15): ("The Clauses", "條款（五大誓及其修習）"),
    (2, 16): ("The Liberation", "解脫"),
}
ACA_PART = {range(1, 8): ("First Part", "第一部"), range(8, 15): ("Second Part: The Seven Lectures", "第二部（七講）"),
            range(15, 16): ("Third Part", "第三部"), range(16, 17): ("Fourth Part", "第四部")}
ZH_NUM = "〇一二三四五六七八九十"


def zh_num(n: int) -> str:
    if n <= 10:
        return ZH_NUM[n] if n < 10 else "十"
    if n < 20:
        return "十" + (ZH_NUM[n - 10] if n > 10 else "")
    t, u = divmod(n, 10)
    return ZH_NUM[t] + "十" + (ZH_NUM[u] if u else "")


def roman(n: int) -> str:
    return ["", "I", "II"][n]


def aca_part(lecture: int) -> tuple[str, str]:
    for r, v in ACA_PART.items():
        if lecture in r:
            return v
    raise KeyError(lecture)


def acaranga_labels(book: int, lecture: int, lesson: int | None) -> dict:
    en_t, zh_t = ACA_TITLES.get((book, lecture), (None, None))
    loc = f"{roman(book)}.{lecture}" + (f".{lesson}" if lesson else "")
    lab = f"Ācārāṅga Sūtra {loc}"
    lab_zh = f"《行持經》第{zh_num(book)}書 第{zh_num(lecture)}講"
    if en_t:
        lab += f" ({en_t}" + (f", Lesson {lesson})" if lesson else ")")
        lab_zh += f"〈{zh_t}〉"
    elif lesson:
        lab += f" (Lesson {lesson})"
    if lesson:
        lab_zh += f"第{zh_num(lesson)}課"
    ctx = ["Ācārāṅga Sūtra (tr. Jacobi, SBE 22)", f"{'First' if book == 1 else 'Second'} Book"]
    if book == 2:
        ctx.append(aca_part(lecture)[0])
    ctx.append(f"Lecture {lecture}" + (f": {en_t}" if en_t else ""))
    if lesson:
        ctx.append(f"Lesson {lesson}")
    return {"label": lab, "label_zh": lab_zh, "context": ctx, "conventional": f"Ācārāṅga {loc}"}


VOW_EN = ["killing", "lying", "taking what is not given", "sexual pleasures", "attachments"]
VOW_ZH = ["不殺生", "不妄語", "不與取", "斷淫欲", "無執著（不蓄財物）"]


def acaranga_vow_labels(k: int) -> dict:
    r = ["i", "ii", "iii", "iv", "v"][k - 1]
    return {"label": f"Ācārāṅga Sūtra II.15, great vow {r} (renouncing {VOW_EN[k - 1]}) with its five clauses",
            "label_zh": f"《行持經》第二書 第十五講〈條款〉第{zh_num(k)}大誓（{VOW_ZH[k - 1]}）及其五條款",
            "context": ["Ācārāṅga Sūtra (tr. Jacobi, SBE 22)", "Second Book", "Third Part",
                        "Lecture 15: The Clauses", f"The {['first', 'second', 'third', 'fourth', 'fifth'][k - 1]} great vow"],
            "conventional": f"Ācārāṅga II.15, vow {r}"}


def acaranga_coda_labels() -> dict:
    return {"label": "Ācārāṅga Sūtra II.15, conclusion (the five great vows and their twenty-five clauses)",
            "label_zh": "《行持經》第二書 第十五講〈條款〉結語（五大誓與二十五條款）",
            "context": ["Ācārāṅga Sūtra (tr. Jacobi, SBE 22)", "Second Book", "Third Part", "Lecture 15: The Clauses"],
            "conventional": "Ācārāṅga II.15, end"}


def samacari_labels(rule: int | None, lines: list[dict]) -> dict:
    nums = [ln["ref"] for ln in lines if ln["ref"] not in ("end",)]
    span = f"§ {nums[0]}" if len(nums) == 1 else f"§§ {nums[0]}–{nums[-1]}"
    ctx = ["Kalpa Sūtra (tr. Jacobi, SBE 22)", "Rules for Yatis (Sāmācārī)"]
    if rule is None:
        return {"label": f"Kalpa Sūtra, Rules for Yatis, conclusion ({span})",
                "label_zh": f"《劫波經・雨季行規》結語（{span}）", "context": ctx,
                "conventional": f"Kalpa Sūtra, Sāmācārī {span}"}
    return {"label": f"Kalpa Sūtra, Rules for Yatis, rule {rule} ({span})",
            "label_zh": f"《劫波經・雨季行規》第{zh_num(rule)}條（{span}）", "context": ctx,
            "conventional": f"Kalpa Sūtra, Sāmācārī {span}"}


UTT = [
    ("On Discipline", "論調伏（紀律）"), ("On Troubles", "論諸難"), ("The Four Requisites", "四要件"),
    ("Impurity", "不淨"), ("Death Against One's Will", "非自願之死"), ("The False Ascetic", "偽苦行者"),
    ("The Parable of the Ram, etc.", "公羊之喻等"), ("Kapila's Verses", "迦毘羅偈"),
    ("The Pravragyâ of King Nami", "那彌王出家"), ("The Leaf of the Tree", "樹葉"),
    ("The Very Learned", "博學者"), ("Harikêsa", "訶利計舍"), ("Kitra and Sambhûta", "質多與商菩多"),
    ("Ishukâra", "伊蘇迦羅"), ("The True Monk", "真比丘"),
    ("The Ten Conditions of Perfect Chastity", "完全梵行的十項條件"), ("The Bad Sramana", "惡沙門"),
    ("Sañgaya", "散闍耶"), ("The Son of Mrigâ", "鹿女之子"),
    ("The Great Duty of the Nirgranthas", "尼乾陀的大義務"), ("Samudrapâla", "海護"),
    ("Rathanêmi", "羅他涅彌"), ("Kêsi and Gautama", "計士與喬答摩"), ("The Samitis", "諸謹慎（行儀）"),
    ("The True Sacrifice", "真正的祭祀"), ("The Correct Behaviour", "正確的行儀"),
    ("The Bad Bullocks", "劣牛"), ("The Road to Final Deliverance", "通往最終解脫之道"),
    ("The Exertion in Righteousness", "精進於正法"), ("The Road of Penance", "苦行之道"),
    ("Mode of Life", "生活方式"), ("The Causes of Carelessness", "放逸之因"),
    ("The Nature of Karman", "業的本質"), ("On Lêsyâ", "論勒舍（業色）"), ("The Houseless Monk", "無家比丘"),
    ("On Living Beings and Things Without Life", "論有情與無生命之物"),
]


def uttara_labels(lec: int) -> dict:
    en, zh = UTT[lec - 1]
    return {"label": f"Uttarādhyayana Sūtra {lec} ({en})",
            "label_zh": f"《後章經》第{zh_num(lec)}講〈{zh}〉",
            "context": ["Uttarādhyayana Sūtra (tr. Jacobi, SBE 45)", f"Lecture {lec}: {en}"],
            "conventional": f"Uttarādhyayana {lec}"}


SUT1 = [("The Doctrine", "教義"), ("The Destruction of Karman", "滅業"), ("The Knowledge of Troubles", "諸難之知"),
        ("Knowledge of Women", "關於女人之知"), ("Description of the Hells", "地獄之描述"),
        ("Praise of Mahâvîra", "讚大雄"), ("Description of the Wicked", "惡人之描述"), ("On Exertion", "論精進"),
        ("The Law", "法"), ("Carefulness", "謹慎"), ("The Path", "道"), ("The Creed", "信條"),
        ("The Real Truth", "真實"), ("The Nirgrantha", "尼乾陀"), ("The Yamakas", "疊句偈（Yamaka）"),
        ("The Song", "頌歌")]
SUT2 = [("The Lotus", "蓮花"), ("On Activity", "論行為"), ("Knowledge of Food", "食物之知"),
        ("Renunciation of Activity", "捨棄行為"), ("Freedom from Error", "離謬誤"), ("Ârdraka", "阿爾德羅迦"),
        ("Nâlandâ", "那爛陀")]


def sutrakritanga_labels(book: int, lecture: int, chapter: int | None) -> dict:
    en, zh = (SUT1 if book == 1 else SUT2)[lecture - 1]
    loc = f"{roman(book)}.{lecture}" + (f".{chapter}" if chapter else "")
    lab = f"Sūtrakṛtāṅga Sūtra {loc} ({en}" + (f", Chapter {chapter})" if chapter else ")")
    lab_zh = f"《論說經》第{zh_num(book)}書 第{zh_num(lecture)}講〈{zh}〉" + (f"第{zh_num(chapter)}章" if chapter else "")
    ctx = ["Sūtrakṛtāṅga Sūtra (tr. Jacobi, SBE 45)", f"{'First' if book == 1 else 'Second'} Book",
           f"Lecture {lecture}: {en}"] + ([f"Chapter {chapter}"] if chapter else [])
    return {"label": lab, "label_zh": lab_zh, "context": ctx, "conventional": f"Sūtrakṛtāṅga {loc}"}

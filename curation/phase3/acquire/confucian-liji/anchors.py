"""Bilingual anchors (Chinese pattern ↔ Legge's English) used only to *score* candidate
alignments between the Chinese segments and Legge's paragraphs.  They never produce text.

Each entry: (weight, Chinese regex, English regex).  English regexes are matched
case-insensitively unless they contain an upper-case proper name; Legge's romanisation
(Wade-Giles with circumflexes) is matched with optional diacritics.
"""
from __future__ import annotations

import re

ANCHORS: list[tuple[float, str, str]] = [
    # people and places (high weight)
    (3.0, "孔子|仲尼", r"Confucius|Kung-n[iî]|Khung"),
    (3.0, "曾子|曾參|曾申", r"Zang[- ](?:dze|Shan|Shän)"),
    (3.0, "子游|言偃|言游", r"Dze-y[uû]\b"),
    (3.0, "子夏|卜商", r"Dze-hsi[aâ]"),
    (3.0, "子貢|子贛|端木賜", r"Dze-kung"),
    (3.0, "子路|仲由", r"Dze-l[uû]\b"),
    (3.0, "子張", r"Dze-kang"),
    (3.0, "子思", r"Dze-sze"),
    (3.0, "有子|有若", r"Y[uû]-dze"),
    (3.0, "子羔|子臯", r"Dze-k[aâ]o"),
    (2.5, "魯", r"\bL[uû]\b"),
    (2.5, "衛", r"\bWei\b"),
    (2.5, "晉", r"\bZin\b"),
    (2.5, "楚", r"\bKh[uû]\b"),
    (2.5, "宋", r"\bSung\b"),
    (2.5, "秦", r"\bKhin\b"),
    (2.5, "殷", r"\bYin\b"),
    (2.0, "周", r"\bK[aâ]u\b"),
    (2.5, "夏后氏|夏后", r"\bHsi[aâ]\b"),
    (2.5, "有虞氏|虞", r"\bY[uü]\b|Shun"),
    (2.5, "文王", r"\bW[aă]n\b"),
    (2.5, "武王", r"\bW[uû]\b"),
    (2.5, "周公", r"duke of K[aâ]u"),
    (2.5, "舜", r"\bShun\b"),
    (2.5, "堯", r"\bY[aâ]o\b"),
    (2.5, "湯", r"\bTh[aâ]ng\b"),
    (2.5, "哀公", r"duke [AÂ]i\b"),
    (2.0, "季孫|季氏|季武子|季康子|季子", r"\bK[iî][- ]"),
    (2.0, "孟獻子|孟氏|孟孫", r"\bM[aă]ng\b|Mang"),
    (2.0, "穆公", r"duke M[uû]\b"),
    (2.0, "悼公", r"duke T[aâ]o\b"),
    (2.0, "莊公", r"duke Kw?[aâ]ng\b"),
    (2.0, "桓公", r"duke Hw[aă]n\b"),
    # numbers
    (1.2, "二|兩|再", r"\b(?:two|second|twice|twenty|both)\b"),
    (1.2, "三", r"\b(?:three|third|thrice|thirty|thirteen)\b"),
    (1.2, "四", r"\b(?:four|fourth|forty|fourteen)\b"),
    (1.2, "五", r"\b(?:five|fifth|fifty|fifteen)\b"),
    (1.2, "六", r"\b(?:six|sixth|sixty|sixteen)\b"),
    (1.2, "七", r"\b(?:seven|seventh|seventy|seventeen)\b"),
    (1.2, "八", r"\b(?:eight|eighth|eighty|eighteen)\b"),
    (1.2, "九", r"\b(?:nine|ninth|ninety|nineteen)\b"),
    (1.2, "百", r"\bhundred"),
    (1.2, "千", r"\bthousand"),
    # ranks and roles
    (1.0, "天子", r"son of Heaven|\bking\b"),
    (1.0, "諸侯", r"feudal|princes?\b|lords? of (?:the )?states?"),
    (1.0, "大夫", r"Great officer|great officer"),
    (0.6, "士", r"\bofficers?\b|\bscholars?\b"),
    (0.8, "庶人|庶民", r"common (?:people|man|men|officers?)|\bpeople\b"),
    (1.2, "尸", r"personator"),
    (0.8, "賓|客", r"\bguests?\b|\bvisitors?\b|stranger"),
    (0.8, "主人", r"\bhost\b|master|chief mourner|principal"),
    (0.5, "臣", r"\bministers?\b|\bminister|\bsubjects?\b|servant"),
    (0.4, "君", r"\brulers?\b|\blords?\b|\bprinces?\b"),
    # kin
    (0.8, "父母|親", r"\bparents?\b|father and mother"),
    (0.7, "父", r"\bfathers?\b"),
    (0.7, "母", r"\bmothers?\b"),
    (0.7, "兄|昆", r"elder brothers?|\bbrothers?\b"),
    (0.6, "弟", r"younger brothers?|\bbrothers?\b"),
    (0.8, "妻", r"\bwi(?:fe|ves)\b"),
    (0.6, "婦", r"\bwi(?:fe|ves)\b|\bwom[ae]n\b|daughter-in-law"),
    (0.6, "女", r"daughters?|\bwom[ae]n\b|\bfemales?\b|\bgirls?\b|\blad(?:y|ies)\b"),
    (0.8, "孫", r"grandsons?|grandchild"),
    (0.8, "舅|姑", r"\buncles?\b|\baunts?\b|father-in-law|mother-in-law"),
    # mourning and sacrifice
    (0.6, "喪", r"\bmourn|\bfuneral|\bburial"),
    (1.0, "哭", r"\bwail"),
    (1.0, "弔|吊", r"condol"),
    (0.8, "葬", r"\bbur(?:y|ied|ial)|interment|\binter\b"),
    (0.6, "祭|祀", r"sacrific|offering"),
    (0.8, "廟", r"\btemples?\b|shrine"),
    (1.0, "殯|斂", r"coffin|encoffin|dress(?:ed|ing)"),
    (1.0, "衰", r"sackcloth|mourning dress|mourning robe"),
    (1.0, "絰", r"\bband|cincture|girdle"),
    (1.0, "杖", r"\bstaffs?\b|\bstaves\b|\bstick"),
    (1.0, "練|祥|禫", r"sacrifice of good fortune|\bsilk\b|\bLien\b|Hsiang"),
    # objects
    (0.8, "酒|醴", r"\bspirits\b|\bwine\b|must\b"),
    (0.8, "車|乘", r"\bcarriages?\b|\bchariots?\b"),
    (0.8, "馬", r"\bhorses?\b"),
    (0.9, "席|筵", r"\bmats?\b"),
    (0.9, "冠|冕|弁", r"\bcaps?\b|\bcapp(?:ed|ing)\b"),
    (0.9, "屨", r"\bshoes?\b|sandals?"),
    (0.9, "玉|圭|璋|璧", r"\bjade|\bsymbol"),
    (0.9, "劍", r"\bswords?\b"),
    (0.9, "鼓", r"\bdrums?\b"),
    (0.8, "琴|瑟", r"\blutes?\b|cithern"),
    (0.6, "衣|裳|服", r"\brobes?\b|\bdress|\bclothes|\bgarments?\b|\bskirts?\b|\bclothing"),
    (0.8, "牛|牲", r"\b(?:ox|oxen|bull|bulls|cattle|victims?)\b"),
    (0.9, "羊", r"\bsheep\b|\bgoats?\b|\blambs?\b"),
    (0.9, "豕|豚", r"\bpigs?\b|swine|\bboars?\b"),
    (0.9, "犬|狗", r"\bdogs?\b"),
    (0.9, "魚", r"\bfish"),
    (0.8, "鳥|雉|雁|鴈", r"\bbirds?\b|pheasants?|\bgeese\b|\bgoose\b"),
    # places and directions
    (0.6, "堂", r"\bhall\b"),
    (0.6, "階|阼", r"\bsteps\b|\bstairs?\b"),
    (0.5, "門", r"\bgates?\b|\bdoors?\b|\bgateway"),
    (0.6, "東", r"\beast"),
    (0.6, "西", r"\bwest"),
    (0.6, "南", r"\bsouth"),
    (0.6, "北", r"\bnorth"),
    (0.5, "左", r"\bleft\b"),
    (0.5, "右", r"\bright\b"),
    # seasons, time, nature
    (0.9, "春", r"\bspring\b"),
    (0.9, "秋", r"\bautumn"),
    (0.9, "冬", r"\bwinter"),
    (0.5, "月", r"\bmonths?\b|\bmoon\b"),
    (0.4, "年|歲|期", r"\byears?\b|\banniversar"),
    (0.6, "天", r"\bheaven|\bsky\b"),
    (0.5, "地", r"\bearth\b|\bground\b|\bland\b"),
    (0.6, "水", r"\bwaters?\b"),
    (0.6, "火", r"\bfires?\b"),
    (0.6, "山", r"\bhills?\b|\bmountains?\b"),
    (0.8, "鬼神|神", r"\bspirit|\bspiritual|\bgods?\b"),
    # virtues and actions
    (0.8, "孝", r"\bfilial"),
    (0.7, "仁", r"benevolen|humanity|\bvirtue"),
    (0.7, "義", r"righteous|\bduty\b|\bright\b"),
    (0.6, "樂", r"\bmusic|\bjoy|\bpleasure|\bdelight"),
    (0.6, "學", r"\blearn|\bschool|\bstud(?:y|ies|ent)|\bcollege"),
    (0.6, "教", r"\bteach|\binstruct|\blesson"),
    (0.8, "刑", r"\bpunish"),
    (0.6, "死|卒|薨|崩", r"\bdie|\bdied\b|\bdead\b|\bdeath"),
    (0.5, "飲", r"\bdrink"),
    (0.4, "食", r"\beat|\bfood|\bmeal|\bfed\b"),
    (0.5, "問", r"\bask|\bquestion|\binquir"),
    (0.5, "拜", r"\bbow(?:ed|s|ing)?\b|obeisance"),
]

_ZH = [(w, re.compile(z)) for w, z, _ in ANCHORS]
_EN = [re.compile(e, 0 if re.search(r"[A-Z]", e) else re.I) for _, _, e in ANCHORS]
WEIGHTS = [w for w, _, _ in ANCHORS]


def zh_counts(text: str) -> dict[int, int]:
    out = {}
    for k, (_, rx) in enumerate(_ZH):
        n = len(rx.findall(text))
        if n:
            out[k] = n
    return out


def en_counts(text: str) -> dict[int, int]:
    out = {}
    for k, rx in enumerate(_EN):
        n = len(rx.findall(text))
        if n:
            out[k] = n
    return out

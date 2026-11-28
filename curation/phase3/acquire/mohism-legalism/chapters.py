"""Chapter lists of the two works (traditional numbering) and the scope decision for each chapter.

Mozi: the received text numbers 71 chapters (篇) in 15 juan; 18 are lost (闕).  Numbering follows
the traditional 71-chapter order (as in Sun Yirang's 墨子閒詁 and Mei's 1929 translation), so the
lost chapters keep their numbers and are simply absent.
Status:  "in"       = in scope, acquired completely
         "lost"     = chapter lost in the received text (only the title, or nothing, survives)
         "logic"    = 經上/經下/經說上/經說下: Mohist canons on logic, epistemology, optics, mechanics
                      (out of scope by assignment)
         "defence"  = chapters 52-71 on siege defence engineering (out of scope by assignment)

Han Feizi: 55 chapters in 20 juan.
Status:  "full"     = argumentative chapter, acquired completely
         "jing"     = 內儲說/外儲說: only the summary and 經 ("canon") paragraphs are acquired; the
                      說 (illustrative story) paragraphs are excluded by assignment
         "stories"  = 說林上/下: anecdote collections, excluded by assignment
"""
from __future__ import annotations

# (number, Wikisource subpage title, status)
MOZI_ALL = [
    (1, "親士", "in"), (2, "修身", "in"), (3, "所染", "in"), (4, "法儀", "in"), (5, "七患", "in"),
    (6, "辭過", "in"), (7, "三辯", "in"),
    (8, "尚賢上", "in"), (9, "尚賢中", "in"), (10, "尚賢下", "in"),
    (11, "尚同上", "in"), (12, "尚同中", "in"), (13, "尚同下", "in"),
    (14, "兼愛上", "in"), (15, "兼愛中", "in"), (16, "兼愛下", "in"),
    (17, "非攻上", "in"), (18, "非攻中", "in"), (19, "非攻下", "in"),
    (20, "節用上", "in"), (21, "節用中", "in"), (22, "節用下", "lost"),
    (23, "節葬上", "lost"), (24, "節葬中", "lost"), (25, "節葬下", "in"),
    (26, "天志上", "in"), (27, "天志中", "in"), (28, "天志下", "in"),
    (29, "明鬼上", "lost"), (30, "明鬼中", "lost"), (31, "明鬼下", "in"),
    (32, "非樂上", "in"), (33, "非樂中", "lost"), (34, "非樂下", "lost"),
    (35, "非命上", "in"), (36, "非命中", "in"), (37, "非命下", "in"),
    (38, "非儒上", "lost"), (39, "非儒下", "in"),
    (40, "經上", "logic"), (41, "經下", "logic"), (42, "經說上", "logic"), (43, "經說下", "logic"),
    (44, "大取", "in"), (45, "小取", "in"),
    (46, "耕柱", "in"), (47, "貴義", "in"), (48, "公孟", "in"), (49, "魯問", "in"), (50, "公輸", "in"),
    (51, "（闕）", "lost"),
    (52, "備城門", "defence"), (53, "備高臨", "defence"), (54, "備鉤", "lost"), (55, "備衝", "lost"),
    (56, "備梯", "defence"), (57, "備堙", "lost"), (58, "備水", "defence"), (59, "備空", "lost"),
    (60, "備轒轀", "lost"), (61, "備突", "defence"), (62, "備穴", "defence"), (63, "備蛾傅", "defence"),
    (64, "（闕）", "lost"), (65, "（闕）", "lost"), (66, "（闕）", "lost"), (67, "（闕）", "lost"),
    (68, "迎敵祠", "defence"), (69, "旗幟", "defence"), (70, "號令", "defence"), (71, "雜守", "defence"),
]
assert [n for n, _t, _s in MOZI_ALL] == list(range(1, 72))
MOZI_CHAPTERS = [c for c in MOZI_ALL if c[2] == "in"]

# juan (卷) of each Mozi chapter, as on the Wikisource index page 墨子
MOZI_JUAN = {}
for _j, _rng in enumerate([(1, 7), (8, 10), (11, 13), (14, 16), (17, 19), (20, 25), (26, 28), (29, 32),
                           (33, 39), (40, 43), (44, 46), (47, 48), (49, 51), (52, 63), (64, 71)], 1):
    for _n in range(_rng[0], _rng[1] + 1):
        MOZI_JUAN[_n] = _j

HANFEI_ALL = [
    (1, "初見秦", "full"), (2, "存韓", "full"), (3, "難言", "full"), (4, "愛臣", "full"), (5, "主道", "full"),
    (6, "有度", "full"), (7, "二柄", "full"), (8, "揚權", "full"), (9, "八姦", "full"),
    (10, "十過", "full"),
    (11, "孤憤", "full"), (12, "說難", "full"), (13, "和氏", "full"), (14, "奸劫弑臣", "full"),
    (15, "亡徵", "full"), (16, "三守", "full"), (17, "備內", "full"), (18, "南面", "full"), (19, "飾邪", "full"),
    (20, "解老", "full"),
    (21, "喻老", "full"), (22, "說林上", "stories"),
    (23, "說林下", "stories"), (24, "觀行", "full"), (25, "安危", "full"), (26, "守道", "full"),
    (27, "用人", "full"), (28, "功名", "full"), (29, "大體", "full"),
    (30, "內儲說上七術", "jing"),
    (31, "內儲說下六微", "jing"),
    (32, "外儲說左上", "jing"),
    (33, "外儲說左下", "jing"),
    (34, "外儲說右上", "jing"),
    (35, "外儲說右下", "jing"),
    (36, "難一", "full"), (37, "難二", "full"),
    (38, "難三", "full"), (39, "難四", "full"),
    (40, "難勢", "full"), (41, "問辯", "full"), (42, "問田", "full"), (43, "定法", "full"), (44, "說疑", "full"),
    (45, "詭使", "full"),
    (46, "六反", "full"), (47, "八說", "full"), (48, "八經", "full"),
    (49, "五蠹", "full"), (50, "顯學", "full"),
    (51, "忠孝", "full"), (52, "人主", "full"), (53, "飭令", "full"), (54, "心度", "full"), (55, "制分", "full"),
]
assert [n for n, _t, _s in HANFEI_ALL] == list(range(1, 56))
HANFEI_CHAPTERS = [c for c in HANFEI_ALL if c[2] in ("full", "jing")]

# juan (卷) of each Han Feizi chapter, as on the Wikisource index page 韓非子
HANFEI_JUAN = {}
for _j, _rng in enumerate([(1, 5), (6, 9), (10, 10), (11, 14), (15, 19), (20, 20), (21, 22), (23, 29),
                           (30, 30), (31, 31), (32, 32), (33, 33), (34, 34), (35, 35), (36, 37), (38, 39),
                           (40, 45), (46, 48), (49, 50), (51, 55)], 1):
    for _n in range(_rng[0], _rng[1] + 1):
        HANFEI_JUAN[_n] = _j

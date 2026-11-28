"""Reviewed corrections to the proposed Chinese ↔ Legge alignment (see review.py).

CORRECTIONS: chapter -> list of (segment number (1-based), Legge paragraph) meaning "a group
starts at this segment together with this Legge paragraph", or (segment number, "merge")
meaning "this segment does not start a group: its English is given with the previous segment".
Legge paragraphs are written as in review.py: S<section>P<part>¶<n>, or ¶<n> for books
without sections.

STRADDLE: (chapter, segment number) -> (Legge paragraph, clause, direction).  The Legge
paragraph is given with this segment, but part of it translates a clause of a neighbouring
segment: direction "next" = its last part renders the opening `clause` of the next segment;
"prev" = its first part renders the closing `clause` of the previous segment.  build.py writes
a note on both segments.
"""

CORRECTIONS: dict[int, list[tuple[int, str]]] = {
    1: [(4, "SIPI¶6"), (5, "SIPI¶8"), (6, "SIPI¶13"), (12, "SIPII¶5"), (13, "SIPII¶9"),
        (14, "SIPII¶14"), (15, "SIPII¶15"), (16, "SIPII¶16"), (25, "SIPIII¶20"),
        (40, "SIPIV¶40"), (47, "SIPV¶22"), (48, "SIPV¶28")],
    2: [(9, "SIIPI¶18"), (32, "SIIPIII¶6"), (33, "SIIPIII¶10")],
    3: [(2, "SIPI¶2"), (18, "SIPI¶19"), (46, "SIPII¶19"), (69, "SIPIII¶2"), (72, "SIPIII¶5")],
    5: [(15, "SII¶7"), (16, "merge"), (17, "SII¶8")],
    6: [(3, "SIPI¶3"), (4, "SIPI¶4"), (5, "SIPI¶5"),
        (18, "SIPII¶5"), (19, "SIPII¶9"), (20, "merge"), (21, "SIPII¶10"),
        (42, "SIIPI¶1"), (43, "SIIPI¶2"),
        (61, "SIIPII¶11"), (62, "SIIPII¶13"), (63, "SIIPII¶14"), (64, "SIIPII¶15"),
        (65, "merge"), (66, "merge"), (67, "merge"), (68, "SIIPII¶16"),
        (92, "SSuppl¶4"), (93, "SSuppl¶5"), (94, "merge"), (95, "SSuppl¶6"),
        (99, "SIIIPI¶4"), (100, "SIIIPI¶5"), (151, "SIVPI¶4"), (152, "SIVPI¶5")],
    7: [(16, "SI¶24"), (17, "SI¶26"), (33, "SII¶18"), (34, "SII¶19"), (35, "SII¶20"),
        (36, "SII¶21"), (37, "merge"), (38, "merge"), (39, "SII¶22")],
    8: [(18, "SI¶21"), (20, "SII¶1"), (21, "merge"), (22, "SII¶4"), (30, "SII¶23"), (31, "SII¶24")],
    11: [(20, "SI¶22"), (21, "SII¶2"), (22, "merge"), (23, "merge"), (24, "SII¶4"), (25, "merge"),
         (26, "SII¶5"), (27, "merge"), (28, "SII¶6"), (32, "SII¶10"), (33, "SII¶11"), (34, "merge"),
         (35, "merge"), (36, "SII¶12"), (37, "SII¶13"), (38, "SII¶14")],
    13: [(3, "SI¶7"), (4, "SI¶10"), (5, "SI¶11"), (18, "SII¶9"), (19, "SII¶11"), (22, "SII¶14"),
         (23, "merge"), (24, "merge"), (25, "merge"), (26, "merge"), (27, "merge"), (28, "merge"),
         (29, "merge"), (30, "merge"), (31, "SII¶16"), (46, "SIII¶20"), (47, "merge"), (48, "SIII¶22"), (49, "SIII¶23")],
    14: [(2, "¶6"), (3, "¶7"), (4, "¶9"), (5, "¶11")],
    18: [(3, "¶3"), (4, "¶4"), (5, "¶6")],
    20: [(7, "SIPI¶5"), (8, "SIPI¶6"), (18, "SIPI¶16"), (19, "SIPI¶17"), (30, "SIPI¶28"),
         (31, "SIPI¶30")],
    21: [(46, "SIIPII¶17"), (47, "SIIPII¶18"), (48, "merge"), (49, "SIIPII¶19")],
    37: [(1, "¶1"), (2, "¶10"), (3, "merge")],
    49: [(7, "¶8"), (8, "none")],
    19: [(52, "SIII¶15"), (53, "merge"), (54, "merge"), (55, "merge"), (56, "merge"), (57, "merge"),
         (58, "SIII¶16"), (59, "merge"), (62, "SIII¶18"), (63, "merge"), (64, "SIII¶19"),
         (65, "SIII¶20")],
}

STRADDLE: dict[tuple[int, int], tuple[str, str]] = {
    (1, 13): ("SIPII¶13", "孝子不服闇，不登危，懼辱親也", "next"),
    (1, 39): ("SIPIV¶39", "助葬必執紼", "next"),
    (2, 9): ("SIIPI¶18", "君子將營宮室，宗廟爲先，廄庫爲次，居室爲後", "prev"),
    (6, 5): ("SIPI¶5", "其音角", "prev"),
    (6, 100): ("SIIIPI¶5", "其音商", "prev"),
    (6, 143): ("SIIIPIII¶17", "蟄蟲咸俯在内，皆墐其户", "prev"),
    (6, 152): ("SIVPI¶5", "其音羽", "prev"),
    (7, 11): ("SI¶18", "女在塗，而女之父母死，則女反。」", "next"),
    (7, 36): ("SII¶21", "孔子曰：「有陰厭，有陽厭。」曾子問曰：「殤不祔祭，何謂陰厭陽厭？」", "prev"),
    (8, 1): ("SI¶1", "食上，必在視寒煖之節。食下，問所膳。命膳宰曰：「末有原。」應曰：「諾。」然後退。", "next"),
    (8, 14): ("SI¶17", "設四輔及三公，不必備，唯其人。」語使能也。", "next"),
    (37, 2): ("¶10", "易服者何爲易輕者也？斬衰之喪，既虞、卒哭，遭齊衰之喪，輕者包，重者特。既練，遭大功之喪，麻葛重。", "prev"),
    (22, 32): ("SI¶32", "七十唯衰麻在身。", "next"),
    (19, 63): ("SIII¶18", "分夾而進，事蚤濟也。久立於綴，以待諸侯之至也。", "next"),
    (14, 3): ("¶7", "七年，致政於成王。成王以周公爲有勳勞於天下。", "prev"),
    (13, 5): ("SI¶11", "至于八月不雨，君不舉。", "prev"),
    (13, 19): ("SII¶11", "朝服之以縞也，自季康子始也。", "prev"),
    (11, 25): ("SII¶4", "獻命庫門之内，戒百官也。大廟之命，戒百姓也。", "next"),
    (8, 17): ("SI¶20", "是故抗世子法於伯禽，使之與成王居，欲令成王之知父子、君臣、長幼之義也。", "next"),
}

# (chapter, segment number) -> words of the segment that Legge's translation does not render.
OMITTED: dict[tuple[int, int], str] = {
}

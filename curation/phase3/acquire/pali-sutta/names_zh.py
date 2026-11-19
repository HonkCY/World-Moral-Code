"""Traditional-Chinese book names for the pali-sutta labels (metadata only; never segment text).

Sutta, chapter and saṁyutta titles are NOT typed here: they are read from CBETA's XML of 元亨寺
《漢譯南傳大藏經》 by cbeta.py (an earlier hand-typed table from the agent's memory differed from that
edition in 17 of the 274 titles it contained, so it was dropped).  Books without per-text titles in that edition
(Ud, Iti, Thag, Thig) and texts whose numbering differs (AN, SN suttas, Snp 5.18–19) fall back
to "<書名> <編號>（<Pali title>）".
"""

BOOK_ZH = {
    "dn": "長部", "mn": "中部", "sn": "相應部", "an": "增支部",
    "kp": "小誦", "dhp": "法句經", "ud": "自說經", "iti": "如是語經", "snp": "經集",
    "thag": "長老偈", "thig": "長老尼偈", "vv": "天宮事", "pv": "餓鬼事",
}

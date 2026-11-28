"""Stanza boundaries in Macauliffe's Sukhmani (vol. 3) that the OCR lost.

Macauliffe numbers the eight stanzas of each ashtapadi (1-8, on a line of their own).  Where the
OCR dropped the number, the stanza is recognised by the verbatim beginning of its first line,
listed here: {ashtapadi: {stanza number: start of first line}}.  These anchors were chosen by the
curator by comparing with the Gurmukhi pads and checked against the page images; they are
alignment data, never copied into the corpus.
"""

STANZA_ANCHORS: dict[int, dict[int, str]] = {
    1: {2: "By remembering God man doth not again enter the", 8: "By remembering God  His saints"},
    2: {2: "The king of the whole world is miserable", 6: "The name of God is the way of salvation"},
    3: {6: "Among all men foremost is he"},
    6: {2: "Why shouldest thou be enamoured"},
    7: {2: "By association with saints the Unseen", 6: "By association with saints man hath no travail"},
    8: {6: "The man who knoweth God is called a Brahmgyani"},
    11: {2: "If it please God, man obtaineth salvation"},
    12: {8: "True, true, true is the Lord God"},
    13: {6: "He who slandereth the saints shall cry aloud"},
    14: {2: "O man, praise the Formless One", 6: "He is not born, neither doth He die"},
    16: {2: "God is the fulfiller of desires", 8: "Man wondereth at the wonders"},
    17: {6: "Ever, ever, ever repeat God's name"},
    18: {6: "This divine essence only few obtain"},
    19: {3: "Thy mind which now wandereth", 4: "It is the true man who meditateth",
         6: "Take the advice of the Guru, O silly man"},
    20: {2: "In God's favouring glance", 6: "The wish of my soul and body is"},
    21: {6: "When the undeceivable"},
    22: {2: "Men and the lower animals"},
    24: {8: "He in whose heart this Sukhmani dwelleth"},
}

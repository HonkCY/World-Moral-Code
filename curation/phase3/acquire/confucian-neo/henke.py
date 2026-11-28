"""English layer for 《傳習錄》 from F. G. Henke, The Philosophy of Wang Yang-ming (1916).

Source: archive.org OCR text (djvu.txt) of the Cornell University Library copy
(identifier cu31924032290771).  Henke's Book I ("Instructions for Practical Life", Parts I–III)
translates 卷上 and Book II ("Record of Discourses") translates 卷下, both selectively: he omits
some 條, fuses some, moves a few, and adds his own topical headings.  The alignment below is a
hand-made table of verbatim anchors (judgement recorded as data); the English attached to a
segment is the OCR text from its anchor up to the next anchor, after the cleaning in
henke_text.py and the deletions listed in FIXES (every fix only deletes characters or changes
whitespace — checked by `_only_deletes`).  OCR misreadings are not corrected.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from henke_text import paragraphs

OCR_FILE = "henke/cu31924032290771_djvu.txt"
SOURCE_ID = "henke-1916"
# line ranges (0-based, end exclusive) of the two books in the OCR file
BOOKS = {"I": (2405, 6541), "II": (6541, 9273)}

# (segment id or None, anchor).  An anchor is a verbatim substring of the cleaned text; the span
# starts at the beginning of the paragraph containing it, or exactly at it when prefixed with '>'.
# None = text that belongs to no segment of this edition (Henke's headings that OCR did not set
# apart, footnote residue, passages from other editions).
ALIGN: dict[str, list[tuple[str | None, str]]] = {
    "I": [
        ("chuanxilu.1.xu-ai-preface", "In all that the Teacher said regarding the"),
        ("chuanxilu.1.001", "which the philosopher Chu said should be translated"),
        ("chuanxilu.1.002", "where to rest, the object of pursuit is"),
        ("chuanxilu.1.003", "Though the highest virtue be sought within the mind only"),
        ("chuanxilu.1.004", "Cheng Chao-shuo asked whether"),
        ("chuanxilu.1.005", "Because I did not understand the admonition of the Teacher"),
        (None, "The Philosopher Chu's Mistaken Interpretation"),
        ("chuanxilu.1.006", "Yesterday I heard the Teacher's instructions about resting"),
        ("chuanxilu.1.007", "The 'examine' of 'examining into the nature of things'"),
        ("chuanxilu.1.008", "Knowledge is native to the mind"),
        ("chuanxilu.1.009", "Though I ponder deeply I am unable to understand the use"),
        ("chuanxilu.1.010", "An upright (righteous) mind is master of the body"),
        ("chuanxilu.1.011.p01", "I asked concerning Wen Chung-tzu and Han T"),
        ("chuanxilu.1.011.p02", ">The Teacher said: \"You say that the interpretation of the Annals of Spring"),
        ("chuanxilu.1.012", "The method of government previous to the T'ang"),
        (None, ">The Six Classics May Be Viewed as History"),
        ("chuanxilu.1.013", ">I said: \"When former scholars discussed the Six Classies"),
        ("chuanxilu.1.014", "The Five Classics also are merely history"),
        ("chuanxilu.1.xu-ai-postface", "Because of interest in the loss of the original sayings"),
        (None, "Part II"),
        ("chuanxilu.1.095", "Seize hold of a good resolution as if the mind were distressed"),
        ("chuanxilu.1.015", "I, Lu Ch'eng, made inquiry saying"),
        ("chuanxilu.1.016", "made inquiry regarding the fixing of one's determination"),
        ("chuanxilu.1.017", "If during the day one. feels that work is becoming annoying"),
        ("chuanxilu.1.018", ">In having intercourse with friends, mutually strive to be humble"),
        ("chuanxilu.1.020", "There have been many commentators in the past"),
        ("chuanxilu.1.021", "Does the unlimited adaptability of the sage"),
        ("chuanxilu.1.022", "The principles of righteousness have no fixed abode"),
        ("chuanxilu.1.023", "When I am tranquil I am conscious of good ideas"),
        ("chuanxilu.1.024", "asked concerning the advancement of learning"),
        (None, "In ancient times there were only these sages"),
        (None, "The Meaning of the Expression"),
        ("chuanxilu.1.025", "What sort of effort is involved in being discriminating"),
        ("chuanxilu.1.027", ">The Teacher said: \"Ch'i Tiao-k'ai said"),
        ("chuanxilu.1.028", "May the time in which one is in a tranquil"),
        ("chuanxilu.1.029", "The disciples of Confucius discussed their wishes"),
        ("chuanxilu.1.030", "What shall the individual do when he finds that he is making no progress"),
        ("chuanxilu.1.031", "What shall be done when one studies and is unable to understand"),
        ("chuanxilu.1.033", "Some one inquired about the philosopher Chu"),
        ("chuanxilu.1.034", "All men have natural endowment (mind)"),
        ("chuanxilu.1.035", "Analyze heaven-given principles"),
        ("chuanxilu.1.036", "Self -investigation should be nurtured"),
        ("chuanxilu.1.037", "I frequently made inquiry about Hsiang-shan"),
        ("chuanxilu.1.038", "Is it true that we have the names benevolence"),
        (None, "The Connotation of the Word"),
        ("chuanxilu.1.038", "On another day I said, \"Are the feelings of commiseration"),
        ("chuanxilu.1.039", "On a certain day I discussed studying"),
        ("chuanxilu.1.040", "regarding the man who at night is afraid of spirits"),
        ("chuanxilu.1.041", "It is natural law that the mind in its original nature"),
        ("chuanxilu.1.042", "I made inquiry as to whether the Great Learning and the Doctrine"),
        ("chuanxilu.1.043", "Confucius corrected the mutual relationships"),
        ("chuanxilu.1.044", "in charge of the granaries of the Court of Ce"),
        ("chuanxilu.1.045", "Do not say that the equilibrium in which the passions"),
        ("chuanxilu.1.047", "The restorative influence of the night"),
        ("chuanxilu.1.048", "I made inquiry regarding the chapter, \"Hold it (mind) fast"),
        ("chuanxilu.1.049", "Wang Chia-Hsiu made inquiry saying"),
        (None, "Taoists and Buddhists are somewhat like Confucianists in that they devote"),
        ("chuanxilu.1.052", "Wei Ch'ien made inquiry regarding the saying of Mencius"),
        ("chuanxilu.1.053", "made inquiry saying: \"Is it true that in fixing the determi"),
        ("chuanxilu.1.054", "It is of first importance that mental and animal energy"),
        ("chuanxilu.1.055", "made inquiry saying, \"What sort of a man was Wen Chung-tzu"),
        ("chuanxilu.1.058", "Pleasure, anger, sorrow, and joy ajre in their natu"),
        ("chuanxilu.1.060", "In subduing one's self, one must dear out selfish desire"),
        ("chuanxilu.1.061", "He asked regarding the Lii Lii Hsin Shu"),
        ("chuanxilu.1.062", "The mind may be compared to a mirror. The mind of t"),
        ("chuanxilu.1.063", "He asked regarding the general plan and the details"),
        ("chuanxilu.1.064", "Sirs, how is it that recently when you approach me"),
        ("chuanxilu.1.065", "After knowledge has been completed one can say"),
        ("chuanxilu.1.066", "Though there is but this one doctrine"),
        ("chuanxilu.1.067", "Is it necessary first to investigate the mutu"),
        ("chuanxilu.1.068", "To dig a pond several hundred mu"),
        ("chuanxilu.1.070", "In what way may the mind devote itself to things"),
        ("chuanxilu.1.072", "Love of lust, love of gain, love of fame"),
        ("chuanxilu.1.073", "The will is first and chief, and the passion nature is subordinate"),
        ("chuanxilu.1.074", "Former scholars said: 'The truths expressed by"),
        ("chuanxilu.1.075", "I-ch'uan said, 'One should not seek the state"),
        ("chuanxilu.1.076", "An ordinary man surely is unable completely to"),
        (None, "Wang Eulogizes Yen"),
        ("chuanxilu.1.077", "died and the learning of the sage pe"),
        ("chuanxilu.1.078", "The mind is the master of the body; knowledge"),
        ("chuanxilu.1.079", "It is only necessary to cherish the mind and see"),
        ("chuanxilu.1.081", "Shang-ch'ien made inquiry as to whether there was a difference"),
        ("chuanxilu.1.082", "When all nature is exuberant in growth"),
        ("chuanxilu.1.084", "Very many of those whom I describe as students of"),
        (None, "szMencius, Book II, Pt. I, Ch. 2"),
        ("chuanxilu.1.087", "Should one expend effort in the inv"),
        (None, "Investigations Should Proceed for the Purpose of Developing"),
        ("chuanxilu.1.088", "The difficulty of the task rests wholly in invest"),
        ("chuanxilu.1.089", "From the investigation of things for the purpose of developing the in"),
        ("chuanxilu.1.090", ">To say that one manifests his original illustrious virtue"),
        ("chuanxilu.1.091", "Nature is the highest good. Nature is in its origin"),
        ("chuanxilu.1.092", "Knowledge of the highest good"),
        ("chuanxilu.1.093", "The philosopher Ch'eng said, 'The b"),
        ("chuanxilu.1.094", "Yen P'ing said, ' He who acts in ac"),
        ("chuanxilu.1.096", "To devote one's self to cherisliing heaven-giv"),
        (None, "Growth in Virtue Shovid Not Be Forced"),
        ("chuanxilu.1.097", "The Teacher asked his friends who were seated with him"),
        ("chuanxilu.1.098", "When his friends studied, there were many who selected Hui-an"),
        ("chuanxilu.1.099", "Hsi Yen made inquiry saying"),
        ("chuanxilu.1.100", "Ssu Te made inquiry saying"),
        ("chuanxilu.1.101", "was pulling the weeds out from among the flowers"),
        ("chuanxilu.1.102", "The Teacher said to his disciples: \"When one devotes himself to study"),
        ("chuanxilu.1.103", "Because of his parents, a student canno"),
        ("chuanxilu.1.104", "What is your estimate of the following"),
        ("chuanxilu.1.105", "The great defect of students is to be found in love of fame"),
        ("chuanxilu.1.106", "I was of ten repentant"),
        ("chuanxilu.1.107", "Te Chang said: \"I have heard the Teacher compare the sage"),
        ("chuanxilu.1.108", "Former scholars considered the tranquility of"),
        ("chuanxilu.1.109", "Why is it impossible to change the wise of the highest class"),
        ("chuanxilu.1.110", "The disciples of Tzu-hsia made inquiry regardi"),
        ("chuanxilu.1.111", "Tzu Jen made inquiry saying"),
        ("chuanxilu.1.112", "Kuo Ying made inquiry saying"),
        ("chuanxilu.1.113", "Huang Ch'eng-fu made inquiry regarding the chapter which begins"),
        (None, "points: — whether, in transaeting business for others"),
        ("chuanxilu.1.114", "did not transfer his anger nor repeat his"),
        ("chuanxilu.1.115", "As he who grows a tree should not neglect to cult"),
        ("chuanxilu.1.116", "spoke about the disciples of the Teacher"),
        ("chuanxilu.1.117", "Liang Jih-fu made inquiry saying"),
        ("chuanxilu.1.119", "Shou Heng made inquiry saying"),
        ("chuanxilu.1.120", "Cheng-chih made inquiry saying, \"Apprehensiveness"),
        ("chuanxilu.1.121", "Chih Tao made inquiry saying"),
        ("chuanxilu.1.122", "Hsiao Hui made inquiry saying: \"One's own passion is hard to control"),
        ("chuanxilu.1.123", "One of the students had sore eyes"),
        ("chuanxilu.1.124", "Hsiao Hui was very fond of Taoist and Buddhist doctrines"),
        ("chuanxilu.1.125", "Liu Kuan-shih made inquiry as to the meaning"),
        ("chuanxilu.1.126", "Hsiao Hui made inquiry regarding death and life"),
        ("chuanxilu.1.127", "made inquiry saying: \"Referring to regulating the path"),
        (None, "of Oovernment"),
        ("chuanxilu.1.128", "Former scholars held that the in"),
        (None, "Sincerity of Purpose is the Best Point of Departure"),
        ("chuanxilu.1.129", "made inquiry saying: \"In the later"),
        ("chuanxilu.1.019", "had the defects of considering himself always in the right"),
    ],
    "II": [
        (None, "Makes the Acquaintance of Wang and Be"),
        ("chuanxilu.3.201", "In the tenth year of the emperor Cheng Te, Chiu-ch'uan first saw"),
        (None, "Since Body, Mind, Purpose, Knowledge, and Things Are a Unit"),
        ("chuanxilu.3.201", "Thereupon I made inquiry of Hsi Yen"),
        (None, "Investigating Things Means Investigating and Recognizing Natural Law"),
        ("chuanxilu.3.201", "at the time understood thoroughly and dispelled the doubt"),
        ("chuanxilu.3.202", "In recent years because of a dislike"),
        ("chuanxilu.3.203", "If at the time when the indi"),
        ("chuanxilu.3.204", "If I try while sitting quiet"),
        ("chuanxilu.3.206", "In the fifteenth year of the emperor Cheng Te"),
        ("chuanxilu.3.210", "If the Teacher's idea regarding the extension of knowl"),
        ("chuanxilu.3.211", "The Teacher asked Chiu-ch'uan what progress he was making"),
        ("chuanxilu.3.214", "In general it may be said that friends should seldo"),
        ("chuanxilu.3.215", "was sick abed at Ch'ienehou"),
        (None, "Learning is Increased by Ea"),
        ("chuanxilu.3.218", "A subordinate official having for a long time heard"),
        ("chuanxilu.3.220", "Kuo-shang were feasting with the Teacher"),
        ("chuanxilu.3.221", "The sages, also, have first devoted themsel"),
        (None, ">Man's Original Nature is All-inclusive"),
        ("chuanxilu.3.222", ">Huang I-fang made inquiry regarding the Teacher's discussion"),
        (None, ">Necessary Qualities of Character of the Sage"),
        ("chuanxilu.3.223", "Sages and good men serve their fellowmen"),
        ("chuanxilu.3.224", "The purpose of the sage is to be a man w"),
        ("chuanxilu.3.226", "I asked the Teacher regarding the union of knowledge and pract"),
        (None, ">The Sage Does Not Need to Know the Details of Everything"),
        ("chuanxilu.3.227", ">The Teacher said: ' ' The omniscience of the sage"),
        ("chuanxilu.3.228", "The Teacher frequently says that good"),
        (None, ">How to Beayme a Sage"),
        ("chuanxilu.3.229", ">The Teacher frequently said: \" To be a sage"),
        ("chuanxilu.3.230", "I inquired about the chapter in the Doctrine of the Mean which"),
        ("chuanxilu.3.231", "In the third watch the Confucian schol"),
        ("chuanxilu.3.232", "While the disciples were sitting in the presence of the Teache"),
        ("chuanxilu.3.236", "The Teacher frequently said that though the Buddhists do not e"),
        ("chuanxilu.3.237", ">Huang Mien-shu made inquiry saying, \"I do not know whether"),
        ("chuanxilu.3.240", "I made inquiry regarding the chapter which treats of fixing the will"),
        ("chuanxilu.3.242", "The philosopher Kao aj)t> said"),
        ("chuanxilu.3.243", "Sirs, in your task (of int"),
        ("chuanxilu.3.245", "One of his friends easily became annoyed and upbraided others"),
        ("chuanxilu.3.247", "I made inquiry regarding the Book of Changes saying"),
        (None, "The Importance of the Phrase, \"Having No Depraved Thoughts\""),
        ("chuanxilu.3.249", "How does it come that the phrase, 'hav"),
        ("chuanxilu.3.250", "I made inquiry regarding the mind which ig devoted to the path"),
        ("chuanxilu.3.252", "One of his friends asked him why it was that he did not remember"),
        ("chuanxilu.3.254", "I made inquiry regarding the chapter which reads: ' ' The dete"),
        ("chuanxilu.3.258", "The Teacher said tp Lu Yiian-ching"),
        ("chuanxilu.3.267", "I made inquiry with reference to understanding day and night"),
        ("chuanxilu.3.269", "In so far as the Taoists speak of the cont"),
        ("chuanxilu.3.270", "The Buddhists also devote thems"),
        ("chuanxilu.3.271", "Some one made inquiry regarding heterodoxy"),
        ("chuanxilu.3.274", "Chu Pen-ssu made inquiry saying, \"When the mind is emptied of"),
        ("chuanxilu.3.275", "The Teacher was taking recreation at Nanchen"),
        ("chuanxilu.3.277", "Perception has no structure upon which it de"),
        ("chuanxilu.3.283", "He alone is possessed of the highest sagely"),
        ("chuanxilu.3.286", "Chu Pen-ssu made inquiry regarding the saying of Menciua"),
        ("chuanxilu.3.290", "He (Chu) made inquiry saying, \"Intuitive knowledge should be c"),
        ("chuanxilu.3.292", "Chu made inquiry saying: \"Joy is by nature characteristic"),
        ("chuanxilu.3.294", "Among the country people a father and son engaged in litigatio"),
        ("chuanxilu.3.296", "If one gradually makes progress in self-gov"),
        ("chuanxilu.3.306", "The wisdom of Su Ch'in and Chang I had the"),
        ("chuanxilu.3.307", "Some one made inquiry regarding the state in which there are n"),
        ("chuanxilu.3.313", "In refining and perfecting anyone, a word from the Teacher"),
        ("chuanxilu.3.317", "I (Huang I-fang) made inquiry saying"),
        (None, "Through Actual Test Wang Found that Some of the Philosopher Chu"),
        ("chuanxilu.3.318", "The common people say that in investigat"),
        ("chuanxilu.3.319", "One of the desciples said, \"Shao Tuan-feng argues"),
        ("chuanxilu.3.321", "One of the disciples made inquiry saying, ' ' In what way do k"),
        ("chuanxilu.3.324", "I made inquiry regarding the section, \"He honors his virtuous nature"),
        ("chuanxilu.3.325", "Those who in this day discuss nature are nu"),
        ("chuanxilu.3.329", "friends mentioned the practice of the Budd"),
        ("chuanxilu.3.336", "The mind of man, and things, have a"),
        ("chuanxilu.3.339", "The great disease of mankind is all expr"),
        ("chuanxilu.3.342", "often spoke to Te-hung (Ch'ien Tehung) saying"),
        ("chuanxilu.3.216", "I examine my thoughts to fin"),
        ("chuanxilu.3.241", "When I study, the idea of a"),
        ("chuanxilu.3.276", "Pen-ssu made inquiry saying, \"If the sage and things have a co"),
        ("chuanxilu.3.332", "I realize that I have recently had les"),
        ("chuanxilu.3.341", "Confucius said, 'Hui is not a man who"),
        ("chuanxilu.3.209", "In case the individual knows the secret of"),
        ("chuanxilu.3.262", "sitting quietly came to a realization"),
        ("chuanxilu.3.289", "The knowledge of the sage may be compared to the sun on a"),
        ("chuanxilu.3.291", "If it is self-evident that the sage is"),
        ("chuanxilu.3.297", "For many years the music of the ancients has not been used"),
        ("chuanxilu.3.300", "Most of the men who have faults spend their efforts"),
        ("chuanxilu.3.301", ">Present-day people while eating"),
        ("chuanxilu.3.308", "The discussions of the ancients reg"),
        ("chuanxilu.3.312", "Hsieh Shang-ch'ien, Ts'ou Ch'ien-chih, Ma Tzu-hsin"),
        (None, "The disciples asked him to explain the difference between"),
        ("chuanxilu.3.315", "In the sixth year of Chia Ching, in the ninth month"),
        ("chuanxilu.3.331", "Sirs, you should fix your minds upon defini"),
        ("chuanxilu.3.311", "During a single day the individual experiences the world"),
        (None, "From the time when he was at Nanchang, the Teacher, whenever"),
    ],
}

# Exact deletions in the joined text (footnotes that OCR printed inside the running text,
# headings glued to a paragraph, line-break hyphens across a deleted note).  (old, new): `new`
# must be obtainable from `old` by deleting characters and changing whitespace only.
FIXES: dict[str, list[tuple[str, str]]] = {
    "I": [
        ("natural law little by\niBecorded by Lu Ch'eng. little becomes", "natural law little by little becomes"),
        ("and its branch-\ns The Emperor Chieh ruled about 1818 B.C. He was detested for his cruelty. The Emperor "
         "Chou was the last ruler of the Shang dynasty. His crimes caused the overthrow of the dynasty at about "
         "1154 B. C.\nMenoius, Book IV, Pt. II, Ch. 20, H 3. es spread", "and its branches spread"),
        ("vicissitudes of\nII Vide Biography, footnote 14, p. 29. life.", "vicissitudes of life."),
        ("The task of\niMencius, Book VI, Pt. I, Ch. 8, H 4. holding fast", "The task of holding fast"),
        ("I wish to ask\nIB Analects, Book XrV, C!h. 45. in what way", "I wish to ask in what way"),
        ("the illustrious virtue here\nS3 ' ' Things being investigated, knowledge became complete. Their knowledge "
         "being complete, their thoughts were sincere. Their thoughts being sincere, their hearts were then rectified. "
         "Their hearts being rectified, their persons were cultivated. Their persons being cultivated, their families "
         "were regulated. Their families being regulated, their States were rightly governed. Their States being "
         "rightly governed, the whole kingdom was made tranquil and happy. ' ' — The Great Learning, Introduction, "
         "If 5. referred to", "the illustrious virtue here referred to"),
        ("If one occupies himself\nIS Refers to the philosopher Chu. with expelling", "If one occupies himself with expelling"),
        ("In the later\n\"AU who have the government of the kingdom with its States and families have nine standard "
         "rules to follow; — viz. the cultivation of their own characters; the honouring of men of virtue and "
         "talents; affection towards their relatives; respect towards the great ministers; kind and considerate "
         "treatment of the whole body of officers; dealing with the mass of the people as children; encouraging the "
         "resort of all classes of artisans; indulgent treatment of men from a distance; and the kindly cherishing of "
         "the princes of the States.\" — Doctrine of the Mean, Ch. 20, If 12. edition of the Great Learning",
         "In the later edition of the Great Learning"),
    ],
    "II": [
        ("Again I\nYen was one of the disciples of Confucius. Also is written Yen-tzu. thought:", "Again I thought:"),
        ("lives in ac-\nis Doctrine of the Mean, Ch. 1, | 1. cordanee", "lives in accordanee"),
        ("live in the house\n6 At this point Huang Hsui-i (Huang Mien-shu) begins to write. Analects, Book VII, Ch. 6. "
         "and not leave it.", "live in the house and not leave it."),
        ("Divination by means of the tortoise\nIS Hsiang was the half-brother of Shun. shell",
         "Divination by means of the tortoise shell"),
        ("these prin-\n22 Ihid., Book XV, Ch. 8. ciples", "these principles"),
        ("if he hits the mark, all\n2s Doctrine of the Mean, Ch. 31, If 1.\nT Meneius, Book V, Pt. II, Ch. 1, % 7. "
         "say that he has skill.", "if he hits the mark, all say that he has skill."),
        ("manifestations of\n2S From this point Huang I-fang takes up the record.\ni3Ibid., Book I, Oh. 6. heaven-given",
         "manifestations of heaven-given"),
        ("and 'maintaining constant inquiry\nS5 Mencius, Book III, Pt. I, Ch. 1, 1[ 3. S8 Doctrine of the Mean, Ch. 26, "
         "1[ 7. Ibid., Ch. 27, If 6. and study' into two?", "and 'maintaining constant inquiry and study' into two?"),
        ("Can it really be that\no The title of the candidate who wins the first place at the Triennial Palace "
         "Examination which is the final test of the already successful graduates of the third degree. The holder is "
         "thus, popularly you do not know", "Can it really be that you do not know"),
        ("you will naturally\nspeaking, the best man of his year. (Giles, Herbert A.: Chinese Eng. Dictionary, Kelly & "
         "Walsh, Shanghai, 1892, p. 284.) have moral courage.", "you will naturally have moral courage."),
        ("Prin-\ni Mencius, Book II, Pt. I, Ch. 2, f 15. Vide Great Learning, Introduction, If 7. ciples", "Principles"),
        ("What they said and heard\n3 Analects, Book XI, Ch. 3. Ch 'u is a eity in Anhul. was inconsistent",
         "What they said and heard was inconsistent"),
    ],
}

SEG_NOTES = {
    "chuanxilu.1.095": "Henke translates only the opening sentence (as a saying of the Teacher), at the head of his "
                       "Part II (陸澄錄), not at this 條's place in 薛侃錄.",
    "chuanxilu.1.019": "Henke places this 條 at the end of his Part III (薛侃錄), not in 陸澄錄.",
    "chuanxilu.1.017": "Henke runs this 條 and 條 18 together in one paragraph; split at 'In having intercourse with friends'.",
    "chuanxilu.1.018": "Split from the paragraph Henke shares with 條 17.",
    "chuanxilu.1.025": "Henke continues the same paragraph with 條 27 (條 26 is not translated).",
    "chuanxilu.1.027": "Split from the paragraph Henke shares with 條 25.",
    "chuanxilu.1.089": "Henke runs this 條 and 條 90 together; split at 'To say that one manifests'.",
    "chuanxilu.1.090": "Split from the paragraph Henke shares with 條 89.",
    "chuanxilu.3.236": "Henke continues the same paragraph with 條 237; split at 'Huang Mien-shu made inquiry'.",
    "chuanxilu.3.237": "Split from the paragraph Henke shares with 條 236.",
    "chuanxilu.3.312": "The longer discussion of 鄉愿 and 狂者 that follows in Henke is not part of this 條 in this edition "
                       "and is not attached.",
    "chuanxilu.3.300": "Henke runs this 條 and 條 301 together; split at 'Present-day people while eating'.",
    "chuanxilu.3.301": "Split from the paragraph Henke shares with 條 300.",
    "chuanxilu.3.201": "Henke's topical headings inside this 條 are omitted.",
    "chuanxilu.1.049": "Henke gives only Wang Jiaxiu's question here; the passage that follows it in his book "
                       "('Taoists and Buddhists are somewhat like Confucianists…' to Liang Rifu's last question) is a "
                       "translation of the second half of 條 117, which he translates again in full in Part III; that "
                       "passage is not attached anywhere.",
}


def _only_deletes(old: str, new: str) -> bool:
    a, b = re.sub(r"\s+", "", old), re.sub(r"\s+", "", new)
    it = iter(a)
    return all(ch in it for ch in b)


def book_text(lines: list[str], book: str) -> str:
    lo, hi = BOOKS[book]
    paras = [p["text"] for p in paragraphs(lines[lo:hi]) if "text" in p and p["text"]]
    text = "\n".join(paras)
    for old, new in FIXES.get(book, []):
        if not _only_deletes(old, new):
            raise ValueError(f"fix would add text: {new!r}")
        if text.count(old) != 1:
            raise ValueError(f"fix target found {text.count(old)} times: {old[:60]!r}")
        text = text.replace(old, new)
    return text


def spans(text: str, table: list[tuple[str | None, str]]) -> list[tuple[str | None, str]]:
    pos = []
    for sid, anchor in table:
        exact = anchor.startswith(">")
        a = anchor[1:] if exact else anchor
        n = text.count(a)
        if n != 1:
            raise ValueError(f"anchor {a!r} found {n} times")
        i = text.index(a)
        if not exact:
            i = text.rfind("\n", 0, i) + 1
        pos.append(i)
    if pos != sorted(pos):
        bad = [table[k][1] for k in range(1, len(pos)) if pos[k] < pos[k - 1]]
        raise ValueError(f"anchors out of order: {bad[:3]}")
    out = []
    for k, (sid, _) in enumerate(table):
        end = pos[k + 1] if k + 1 < len(pos) else len(text)
        out.append((sid, text[pos[k]:end].strip()))
    return out


def build(cache: Path) -> tuple[dict, dict]:
    """{segment id: texts[] entry} and the source record."""
    raw = (cache / OCR_FILE).read_text(encoding="utf-8")
    lines = raw.split("\n")
    result: dict[str, list[str]] = {}
    for book, table in ALIGN.items():
        for sid, chunk in spans(book_text(lines, book), table):
            if sid and chunk:
                result.setdefault(sid, []).append(chunk)
    entries = {}
    for sid, chunks in result.items():
        e = {"role": "translation", "lang": "en", "source_id": SOURCE_ID, "text": "\n".join(chunks),
             "translator": "Frederick Goodrich Henke (1916)", "translator_ref": "frederick-henke",
             "note": "OCR text of the 1916 edition (uncorrected); Henke's translation is free and sometimes abridged."}
        if sid in SEG_NOTES:
            e["alignment_note"] = SEG_NOTES[sid]
        entries[sid] = e
    log = {e["file"]: e for e in json.loads((cache / "fetch_log.json").read_text(encoding="utf-8"))}
    meta = json.loads((cache / "henke" / "meta_cu31924032290771.json").read_text(encoding="utf-8"))["metadata"]
    src = {
        "id": SOURCE_ID,
        "title": "Frederick Goodrich Henke (tr.), The Philosophy of Wang Yang-ming (London & Chicago: Open Court, 1916) — "
                 "archive.org OCR text",
        "urls": ["https://archive.org/details/cu31924032290771",
                 "https://archive.org/download/cu31924032290771/cu31924032290771_djvu.txt"],
        "retrieved_at": log[OCR_FILE]["retrieved_at"][:10],
        "version": f"archive.org item cu31924032290771 ({meta.get('contributor')}; OCR {meta.get('ocr')})",
        "sha256": {OCR_FILE: hashlib.sha256(raw.encode('utf-8')).hexdigest()},
        "edition": "First edition, 1916 (Book I 'Instructions for Practical Life' = 傳習錄卷上; Book II "
                   "'Record of Discourses' = 傳習錄卷下; letters and other writings not used).",
        "translator": "Frederick Goodrich Henke (b. 1876)", "language": "en",
        "license": "Public domain in the United States (published 1916, before 1930). The catalogue records consulted "
                   "give no death year for Henke, so protection in countries with a life+70 term cannot be ruled out.",
        "license_url": "https://archive.org/details/cu31924032290771",
        "redistributable": "yes",
        "attribution": "F. G. Henke (1916); scan and OCR: Cornell University Library / Internet Archive",
        "notes": [
            "The item page states no licence; the archive.org metadata of other scans of the same edition "
            "(philosophyofwang00wanguoft, thephilosophyofw00henkuoft) give possible-copyright-status NOT_IN_COPYRIGHT.",
            "OCR (ABBYY FineReader) is used as is: misread words (e.g. 'Exnbodiment', 'art;ate') are not corrected. "
            "Cleaning: running heads and page numbers, footnotes, footnote markers (^ * « » ° and stray digits after "
            "punctuation), the folio numbers of the Chinese text in parentheses, Henke's topical headings, and "
            "line-break hyphens removed; whitespace normalised; specific footnotes printed inside the text removed "
            "(henke.py FIXES).",
            "Henke omits several 條 and translates freely; see the work notes for the coverage.",
        ],
    }
    return entries, src

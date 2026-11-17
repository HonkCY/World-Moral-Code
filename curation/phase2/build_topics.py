"""Curation record for data/topics.json (phase 2).

A topic is an ethical QUESTION a reader might bring, not a doctrine. A claim is a
member only if one of its own evidence quotes shows that it addresses the
question; the reason says how. Membership is many-to-many and says nothing about
how members relate to each other — that is what relations are for.

The `concept_category_zh` field maps each topic to the provisional categories in
the original concept (2026-11-08, Step 5). It is an index, not a claim about the
texts.

Run:  python3 curation/phase2/build_topics.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from cekb.kb import load  # noqa: E402
from cekb.util import dump_json  # noqa: E402
from cekb.verify import _elements  # noqa: E402

BY, DATE = "agent:claude-opus-5-5", "2026-11-17"

# (claim_id, quote fragment that must occur in one of the claim's evidence quotes, reason)
TOPICS = [
    dict(id="topic.filial", title_zh="孝：子女該怎樣對待父母", short_zh="孝親與家庭義務",
         concept_category_zh=["人際關係"],
         question_zh="子女對父母的義務是什麼？做到哪一步才算孝？順從父母就是孝嗎？",
         description_zh="論語 2.5–2.8 是四位學生問孝、孔子各給不同回答；孟子 4A26 談「不孝有三」。歷代注釋對同一句話常有不同讀法，這裡把各家讀法並列。",
         members=[
             ("clm.an0205.a", "生，事之以禮；死，葬之以禮，祭之以禮。", "孔子把孝說成生前、死後都依禮對待父母。"),
             ("clm.an0205.b", "而以從親之令為孝", "朱熹的讀法：孔子擔心有人把順從父母的命令當成孝。"),
             ("clm.an0206.a", "人子體此", "朱熹的讀法：子女體會父母擔心自己生病，因而謹慎保全自己。"),
             ("clm.an0206.b", "言孝子不妄爲非唯疾病然後使父母憂", "馬融的讀法：孝子不做壞事，只有生病才讓父母擔心。"),
             ("clm.an0206.c", "乃可謂孝", "朱熹記錄的舊說：讓父母只需擔心你生病，才可說是孝。"),
             ("clm.an0207.a", "不敬，何以別乎？", "孔子說只有供養不夠，必須有敬。"),
             ("clm.an0208.a", "曾是以為孝乎？", "孔子反問：替長輩做事、讓長輩先吃，就算孝嗎？"),
             ("clm.an0208.b", "色難，謂事親之際，惟色為難也。", "朱熹的讀法：侍奉父母最難的是子女自己的和顏悅色。"),
             ("clm.an0208.c", "舊說，承順父母之色為難", "舊說：難在承順父母的臉色。"),
             ("clm.m4a26.a", "不孝有三，無後為大。", "孟子說不孝有三種，沒有後嗣最嚴重。"),
             ("clm.m4a26.b", "阿意曲從，陷親不義", "趙岐列出的三不孝，第一項是迎合父母、使父母陷於不義。"),
             ("clm.m4a26.c", "告者禮也。不告者權也。", "朱熹與范氏討論舜不先稟告父母就娶妻，何時可以成立。"),
         ]),
    dict(id="topic.responding-to-wrong", title_zh="怎樣回應傷害你、敵視你的人", short_zh="如何對待敵對者",
         concept_category_zh=["仁慈與愛人", "公義與責任"],
         question_zh="有人傷害你、與你結怨、甚至迫害你時，應該怎樣回應？要回報、要公正，還是要愛？",
         description_zh="孔子拒絕「以德報怨」，主張「以直報怨」；登山寶訓要人不抵抗惡人、愛仇敵。基督宗教內部對「不抵抗」又有多種讀法。",
         members=[
             ("clm.an1436.a", "以直報怨，以德報德。", "孔子回答「以德報怨」的提問：以直報怨，以德報德。"),
             ("clm.an1436.b", "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。", "朱熹把「直」解為對所怨之人愛憎取捨出於公心。"),
             ("clm.mt0543.a", "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν", "耶穌要聽眾愛仇敵、為逼迫者禱告。"),
             ("clm.mt0538.a", "μὴ ἀντιστῆναι τῷ πονηρῷ", "耶穌要聽眾不要抵抗惡人，被打右臉連左臉也轉過去。"),
             ("clm.mt0538.augustine", "inward disposition", "奧古斯丁的讀法：這些誡命主要約束內心的態度。"),
             ("clm.mt0538.aquinas", "readiness of mind", "阿奎那的讀法：心志上常備，必要時不抵抗；為公共善有時須另行行動。"),
             ("clm.mt0538.ccc", "turn the other cheek", "天主教教理：門徒要轉臉、愛仇敵。"),
             ("clm.mt0538.mennonite", "practicing nonresistance", "門諾會信綱：即使面對暴力與戰爭也實踐不抵抗。"),
             ("clm.mt0538.tolstoy", "neither more nor less", "托爾斯泰：耶穌的話照字面理解。"),
             ("clm.mt0538.luther", "two kinds of law", "路德區分兩類人、兩種法；它與不抵抗的關係在現有摘錄中無法判定。"),
             ("clm.mt0510.a", "μακάριοι οἱ δεδιωγμένοι", "受逼迫的人有福，要歡喜：面對迫害時的態度。"),
         ]),
    dict(id="topic.reciprocity", title_zh="推己及人：用自己的感受衡量怎樣待人", short_zh="互惠與推己及人",
         concept_category_zh=["人際關係", "仁慈與愛人"],
         question_zh="能不能用「我希望／不希望別人怎樣對我」來決定怎樣對待別人？互惠夠不夠？",
         description_zh="論語 15.23 與馬太 7:12 常被並稱為「金律」，但一個是禁止、一個是要求。馬太 5:46–47 另外質疑只對愛你的人好。",
         members=[
             ("clm.an1523.a", "己所不欲，勿施於人。", "自己不想要的，不要加在別人身上。"),
             ("clm.an1523.b", "推己及物", "朱熹以「推己及物」解這一章。"),
             ("clm.mt0712.a", "ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι", "你們希望別人怎樣待你們，也要怎樣待人。"),
             ("clm.an1436.a", "以德報德", "以德報德：對恩惠以恩惠回報，是一種互惠。"),
             ("clm.mt0543.a", "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς", "耶穌反問：只愛愛你們的人，有什麼賞賜？——質疑只停在互惠。"),
         ]),
    dict(id="topic.righteousness-cost", title_zh="為了義，可以付出多少代價", short_zh="正義與生命",
         concept_category_zh=["公義與責任", "苦、幸福與安寧"],
         question_zh="當堅持正義會讓自己受苦、受迫害甚至喪命時，應該怎麼看？",
         description_zh="孟子用「魚與熊掌」說明生與義不可兼得時捨生取義；登山寶訓說為義受逼迫的人有福。兩者都談為義付出代價，但形式與理由不同。",
         members=[
             ("clm.m6a10.a", "二者不可得兼，舍生而取義者也。", "生與義不可兼得時，捨生取義。"),
             ("clm.mt0510.a", "ἕνεκεν δικαιοσύνης", "為義受逼迫的人有福。"),
         ]),
    dict(id="topic.inner-outer", title_zh="內心與外在行為：只做對的事就夠了嗎", short_zh="動機與外在行為",
         concept_category_zh=["自我修養"],
         question_zh="一件看起來正確的行為，如果缺了某種內在態度或動機，還算數嗎？",
         description_zh="這組主張都說外在行為本身不足，但各自說的「內在」不同：對父母的敬、和顏悅色、不求人看見的動機、心志上的預備。它們回答的問題不一定相同，比較時要小心。",
         members=[
             ("clm.an0207.a", "今之孝者，是謂能養。", "只有供養、沒有敬，不足以為孝。"),
             ("clm.an0208.a", "曾是以為孝乎？", "代勞、奉食還不算孝。"),
             ("clm.an0208.b", "服勞奉養未足為孝也", "朱熹：服勞奉養不足，難在和顏悅色。"),
             ("clm.mt0601.a", "πρὸς τὸ θεαθῆναι αὐτοῖς", "行義不要為了讓人看見。"),
             ("clm.mt0538.augustine", "not a bodily action, but an inward disposition", "奧古斯丁：這裡要求的不是身體的行動，而是內在的心態。"),
             ("clm.mt0538.aquinas", "readiness of mind", "阿奎那：誡命要存於心志的預備中。"),
         ]),
    dict(id="topic.rules-exceptions", title_zh="規則與例外：什麼時候可以不照常規", short_zh="規則與例外（經與權）",
         concept_category_zh=["社會秩序", "公義與責任"],
         question_zh="一般規則在什麼情況下可以有例外？由誰、依什麼判斷？",
         description_zh="孟子用「權」說明嫂溺援之以手、舜不告而娶；朱熹與范氏限定權的使用。基督宗教的讀法中，阿奎那與天主教教理也為不抵抗加上限定。",
         members=[
             ("clm.m4a17.a", "嫂溺援之以手者，權也。", "男女授受不親是禮，嫂子溺水用手救是權。"),
             ("clm.m4a17.b", "權而得中，是乃禮也。", "朱熹：權衡得中本身就是禮。"),
             ("clm.m4a26.a", "舜不告而娶，為無後也，君子以為猶告也。", "舜不先稟告就娶妻，君子認為等同稟告。"),
             ("clm.m4a26.c", "權非體道者不能用也", "范氏：權只有體道的人能用。"),
             ("clm.mt0538.aquinas", "act otherwise for the common good", "阿奎那：為了公共善，有時必須採取不同的行動。"),
             ("clm.mt0538.ccc", "grave duty", "天主教教理：對他人生命負責者，正當防衛可能是嚴重的義務（把它當成例外是整理者的連結）。"),
         ]),
    dict(id="topic.moral-source", title_zh="道德從哪裡來：人性、本心，還是效法神", short_zh="道德的根據",
         concept_category_zh=["自我修養"],
         question_zh="我們為什麼會、也為什麼應該向善？根據在人的本性裡，還是在神的樣子裡？",
         description_zh="孟子認為人人都有惻隱等四端與「所欲有甚於生」之心；登山寶訓以天父為標準，要人愛仇敵、要完全。這裡只並列各自給出的根據，不判斷哪個對。",
         members=[
             ("clm.m2a6.a", "所以謂人皆有不忍人之心者", "孟子：人人都有不忍人之心，應擴充四端。"),
             ("clm.m2a6.b", "惻隱、羞惡、辭讓、是非，情也。", "朱熹：四端是情，仁義禮智是性。"),
             ("clm.m6a10.a", "非獨賢者有是心也，人皆有之，賢者能勿喪耳。", "孟子：比生命更想要的那顆心，人人都有。"),
             ("clm.mt0543.a", "ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν", "愛仇敵是為了／以致於成為天父的兒子。"),
             ("clm.mt0548.a", "ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν", "要完全，如同天父完全。"),
         ]),
]


def main() -> None:
    kb = load()
    out = []
    for t in TOPICS:
        members = []
        for cid, frag, reason in t["members"]:
            c = kb.claims[cid]
            quotes = [ev["quote"] for _, e in _elements(c) for ev in e["support"]["evidence"]]
            hit = next((q for q in quotes if frag in q), None)
            if hit is None:
                raise SystemExit(f"{t['id']}: {cid} has no evidence quote containing {frag!r}")
            members.append({"claim_id": cid, "reason_zh": reason, "quote": frag})
        out.append({k: v for k, v in t.items() if k != "members"} | {"members": members})
    dump_json({"note": "Ethical questions used as entry points in explore mode. Membership is many-to-many; each member "
                       "cites a fragment of one of that claim's own evidence quotes. Membership does not assert any "
                       "relation between members. Curated by an AI agent; not human-reviewed.",
               "schema_version": 1, "assigned_by": BY, "date": DATE, "topics": out},
              ROOT / "data" / "topics.json")
    print(f"{len(out)} topics, {sum(len(t['members']) for t in out)} memberships")


if __name__ == "__main__":
    main()

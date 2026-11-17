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
         description_zh="論語 2.5–2.8 記四個人（孟懿子、孟武伯、子游、子夏）問孝，孔子各給不同回答；孟子 4A26 談「不孝有三」。歷代注釋對同一句話常有不同讀法，這裡把各家讀法並列。",
         members=[
             ("clm.an0205.a", "生，事之以禮；死，葬之以禮，祭之以禮。", "孔子對樊遲說明「無違」：生前、死後都依禮對待（對象原文省略，依語境指父母）。"),
             ("clm.an0205.b", "而以從親之令為孝", "朱熹的讀法：孔子擔心孟懿子會錯意，把順從父母的命令當成孝。"),
             ("clm.an0206.a", "人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣", "朱熹的讀法：子女體會父母擔心自己生病，因而謹慎保全自己，這可以算是孝。"),
             ("clm.an0206.b", "言孝子不妄爲非唯疾病然後使父母憂", "馬融的讀法：孝子不做壞事，只有生病才讓父母擔心。"),
             ("clm.an0206.c", "乃可謂孝", "朱熹記錄的舊說：讓父母只需擔心你生病，才可說是孝。"),
             ("clm.an0207.a", "不敬，何以別乎？", "孔子以反問「不敬，何以別乎？」暗示只供養而無敬就談不上孝（結論為隱含，原文未直述）。"),
             ("clm.an0208.a", "曾是以為孝乎？", "孔子反問：有事時年輕人代長輩操勞，有酒食時奉給長輩享用，這樣就算孝嗎？"),
             ("clm.an0208.b", "色難，謂事親之際，惟色為難也。", "朱熹的讀法：事親最難的是「色」（朱注以孝子的和氣、愉色、婉容來說明；「色」是子女自己的，屬整理者的歸納）。"),
             ("clm.an0208.c", "舊說，承順父母之色為難", "舊說：難在承順父母的臉色。"),
             ("clm.m4a26.a", "不孝有三，無後為大。", "孟子說不孝有三種，沒有後嗣最嚴重。"),
             ("clm.m4a26.b", "阿意曲從，陷親不義", "趙岐列出的三不孝，第一項是迎合父母、使父母陷於不義。"),
             ("clm.m4a26.c", "舜告焉則不得娶，而終於無後矣。", "朱熹與范氏討論：舜為了避免無後而不先稟告父母就娶妻，這在什麼條件下才正當。"),
         ]),
    dict(id="topic.responding-to-wrong", title_zh="怎樣回應傷害你、敵視你的人", short_zh="如何對待敵對者",
         concept_category_zh=["仁慈與愛人", "公義與責任"],
         question_zh="有人傷害你、與你結怨、甚至迫害你時，應該怎樣回應？要回報、要公正，還是要愛？",
         description_zh="有人問以德報怨如何，孔子反問「何以報德？」，答以「以直報怨，以德報德」；登山寶訓要人不要抵抗（「τῷ πονηρῷ」可譯為惡人或惡，譯法有分歧）、愛仇敵。基督宗教內部對「不抵抗」有多種讀法；路德、托爾斯泰的讀法另見原典頁，因為現有摘錄沒有直接談到這個問題。",
         members=[
             ("clm.an1436.a", "以直報怨，以德報德。", "有人問以德報怨如何，孔子反問「何以報德？」，答以「以直報怨，以德報德」。"),
             ("clm.an1436.b", "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。", "朱熹把「直」解為對所怨之人愛憎取捨出於公心。"),
             ("clm.mt0543.a", "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν", "要聽眾愛仇敵、為逼迫者禱告。"),
             ("clm.mt0538.a", "μὴ ἀντιστῆναι τῷ πονηρῷ", "要聽眾不要抵抗（惡人／惡），被打右臉連另一邊也轉過去。"),
             ("clm.mt0538.augustine", "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men", "奧古斯丁的讀法：這些誡命主要約束內心的態度（摘錄指的是本段誡命，是整理者依詮釋紀錄的歸屬）。"),
             ("clm.mt0538.aquinas", "to refrain from resistance or self-defense", "阿奎那的讀法：心志上常備，必要時不抵抗、不自衛；為公共善或交戰對象的益處，有時須另行行動（出處是論戰爭的一節；指涉本段誡命是整理者的歸屬）。"),
             ("clm.mt0538.ccc", "turn the other cheek", "天主教教理：基督要求門徒轉臉、愛仇敵。"),
             ("clm.mt0538.mennonite", "practicing nonresistance even in the face of violence and warfare", "門諾會信綱：即使面對暴力與戰爭也實踐不抵抗。"),
             ("clm.mt0510.a", "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης", "為義（或因「我」）受逼迫的人有福，要歡喜。本題取的是受害者自身的態度；經文沒有說怎樣對待逼迫者。"),
         ]),
    dict(id="topic.reciprocity", title_zh="推己及人與回報：以自己或以對方的作為為準", short_zh="推己及人與回報",
         concept_category_zh=["人際關係", "仁慈與愛人"],
         question_zh="能不能用「我自己想要／不想要什麼」來決定怎樣待人？只按對方怎樣待我來回應，夠不夠？",
         description_zh="這裡有兩種不同的「互惠」：一種以自己的意願為準決定怎樣待人（論語 15.23、馬太 7:12，常被並稱為「金律」，但一禁一令）；另一種按對方怎樣待我來回應：論語 14.36 主張以德報德；馬太 5:46 則反問只愛那愛你們的人有什麼賞賜，把它當作不足的對照。「互惠」一詞在論語中只出現在 Legge 對「恕」的英譯（reciprocity）。",
         members=[
             ("clm.an1523.a", "己所不欲，勿施於人。", "自己不想要的，不要加在別人身上。"),
             ("clm.an1523.b", "推己及物", "朱熹以「推己及物」解這一章。"),
             ("clm.mt0712.a", "ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι", "你們希望人怎樣待你們，也要怎樣待他們。"),
             ("clm.an1436.a", "以直報怨，以德報德。", "孔子說以「德」回報「德」、以「直」回報「怨」，並以反問「何以報德？」回應以德報怨（「德」作恩惠解依朱注）。"),
             ("clm.an1436.b", "於其所德者，則必以德報之", "朱熹的讀法：對有恩於我的人必以德回報、不可忘；對所怨之人則以公心取捨。"),
             ("clm.mt0543.a", "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς", "第 46 節反問：你們若愛那愛你們的人，有什麼賞賜？稅吏不也這樣做嗎？〔整理者推論〕這是在質疑只做到對等回應是否足夠。"),
         ]),
    dict(id="topic.righteousness-cost", title_zh="為了義，可以付出多少代價", short_zh="為義受苦",
         concept_category_zh=["公義與責任", "苦、幸福與安寧"],
         question_zh="當為了義會讓自己受苦、受逼迫甚至喪命時，應該怎麼看？",
         description_zh="孟子用「魚與熊掌」說明生與義不可兼得時捨生取義；登山寶訓說為義受逼迫的人有福。兩者都談為義承受代價，但回答的問題不同（取捨的規則／受害後的處境與態度），「義」與 δικαιοσύνη 也未必是同一概念。",
         members=[
             ("clm.m6a10.a", "二者不可得兼，舍生而取義者也。", "生與義不可兼得時，捨生取義。"),
             ("clm.mt0510.a", "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης", "為義受逼迫的人有福。"),
         ]),
    dict(id="topic.inner-outer", title_zh="內心與外在行為：只做對的事就夠了嗎", short_zh="動機與外在行為",
         concept_category_zh=["自我修養"],
         question_zh="一件看起來正確的行為，如果缺了某種內在態度或動機，還算數嗎？誡命要求的是內心還是行為？",
         description_zh="這組主張都談內在態度與外在行為的關係，但方向不同：論語 2.7 孔子反問「不敬，何以別乎？」，暗示只有供養還不算孝（結論為隱含）；朱熹讀 2.8 說難在出於深愛的愉色婉容；馬太 6:1–4 說為了讓人看見而行義，就沒有天父的賞賜；奧古斯丁則說這類誡命要求的主要是內心的態度。它們回答的問題不一定相同，比較時要小心。",
         members=[
             ("clm.an0207.a", "不敬，何以別乎？", "孔子說現在所謂的孝只是能養，並反問不敬何以區別（只供養不算孝是隱含的結論）。"),
             ("clm.an0208.b", "服勞奉養未足為孝也", "朱熹的讀法：服勞奉養還不足以為孝，難在事親時的愉色婉容，他說這出於深愛（和氣→愉色→婉容）。"),
             ("clm.mt0601.a", "πρὸς τὸ θεαθῆναι αὐτοῖς", "行義不要為了讓人看見。"),
             ("clm.mt0538.augustine", "not a bodily action, but an inward disposition", "奧古斯丁：這裡要求的不是身體的行動，而是內在的心態（他談的是誡命要求的對象，不是外在行為做了是否足夠）。"),
         ]),
    dict(id="topic.rules-exceptions", title_zh="規則與例外：什麼時候可以不照常規", short_zh="規則與例外（經與權）",
         concept_category_zh=["社會秩序", "公義與責任"],
         question_zh="一般規則在什麼情況下可以有例外？由誰、依什麼判斷？",
         description_zh="孟子用「權」說明嫂溺援之以手；舜不先稟告就娶妻，孟子記「君子以為猶告」，朱熹注把它稱為「權」。朱熹把權衡得中視為禮本身；朱注所引范氏則限定權只有體道者能用、出於不得已。基督宗教方面，阿奎那說為公共善有時須不同於不抵抗而行。",
         members=[
             ("clm.m4a17.a", "嫂溺援之以手者，權也。", "男女授受不親是禮，嫂子溺水用手救是權。"),
             ("clm.m4a17.b", "權而得中，是乃禮也。", "朱熹：權衡得中本身就是禮。"),
             ("clm.m4a26.a", "舜不告而娶，為無後也，君子以為猶告也。", "原文只記舜為了避免無後而不先稟告，君子認為等同稟告；「稟告屬禮」與「這是權」來自朱注。"),
             ("clm.m4a26.c", "權非體道者不能用也", "范氏（朱注所引）：權只有體道的人能用。"),
             ("clm.mt0538.aquinas", "act otherwise for the common good", "阿奎那：為了公共善，有時必須採取不同的行動。"),
         ]),
    dict(id="topic.moral-source", title_zh="道德從哪裡來：人心本有，還是像天父那樣", short_zh="道德的根據",
         concept_category_zh=["自我修養"],
         question_zh="我們為什麼會、也為什麼應該向善？根據在人本有的心裡，還是在天父的作為裡？",
         description_zh="孟子認為人人都有不忍人之心與「所欲有甚於生」之心；登山寶訓要人愛仇敵，以成為天父的兒子，又說「你們要（或：將會）完全，如同天父完全」。這裡只並列各自給出的根據，不判斷哪個對。",
         members=[
             ("clm.m2a6.a", "所以謂人皆有不忍人之心者", "孟子：人人都有不忍人之心（以孺子將入於井為證）。"),
             ("clm.m2a6.b", "天地以生物為心", "朱熹：天地以生物為心，人得之以為心，所以人皆有不忍人之心；四端是情，仁義禮智是性（理學框架，原文沒有這些用語）。"),
             ("clm.m6a10.a", "非獨賢者有是心也，人皆有之，賢者能勿喪耳。", "孟子：比生命更想要的那顆心，人人都有。"),
             ("clm.mt0543.a", "ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν", "愛仇敵是為了／以致於成為天父的兒子。"),
             ("clm.mt0548.a", "ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν", "「你們要（或：將會）完全，如同天上的父是完全的」：以天父作比較（是否為命令有爭議）。"),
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

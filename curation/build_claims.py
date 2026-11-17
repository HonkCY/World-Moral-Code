"""Curation record for run 2026-11-17-sonnet-v1 → data/claims/*.json.

This script is the AI curator's (Claude Opus 5.5) working record: every claim
says which model candidates it came from and what was changed and why. The
JSON it writes is the source of truth; re-running reproduces it exactly.
Run:  python3 curation/build_claims.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from cekb.util import dump_json  # noqa: E402

RUN = "2026-11-17-sonnet-v1"
BY = "agent:claude-opus-5-5"
DATE = "2026-11-17"


# ------------------------------------------------------------------ helpers
def P(seg, quote, role="original"):           # primary-text / translation evidence
    return {"segment_id": seg, "role": role, "quote": quote}


def C(seg, quote):                            # commentary printed with the edition
    return {"segment_id": seg, "role": "commentary", "quote": quote}


def I(int_id, quote):                         # an interpretation record
    return {"interpretation_id": int_id, "quote": quote}


def S(status, layer, *ev, note=None):
    s = {"status": status, "layer": layer, "evidence": list(ev)}
    if note:
        s["note_zh"] = note
    return s


def el(text, sup, **kw):
    d = {"statement_zh": text, "support": sup}
    d.update(kw)
    return d


def J(kind, text, sup):
    return el(text, sup, kind=kind)


def K(outcome, direction, text, sup):
    return el(text, sup, outcome_type=outcome, direction=direction)


def A(kind, text, sup):
    return el(text, sup, kind=kind)


NONE_SCOPE = S("undetermined", "curator", note="原文未說明")


def claim(cid, segs, trad, ctype, title, principle, *, js=(), ks=(), scope=None, ex=(), asm=(),
          istatus="direct_textual_claim", reading=None, alts=(), unit=None, cands=(),
          rel="edited", notes="", issues=()):
    reading = reading or {"basis": "primary_text", "interpretation_ids": [], "community": None}
    addr, cond, ssup = scope or (None, None, NONE_SCOPE)
    return {
        "id": cid, "segment_ids": list(segs), "tradition": trad, "claim_type": ctype, "title_zh": title,
        "reading": reading, "principle": principle, "justifications": list(js),
        "claimed_consequences": list(ks),
        "scope": {"addressees_zh": addr, "conditions_zh": cond, "support": ssup},
        "exceptions": list(ex), "assumptions": list(asm), "interpretation_status": istatus,
        "alternatives": list(alts), "known_issues_zh": list(issues),
        "provenance": {
            "extraction": {"run_id": RUN, "unit_id": unit or segs[0], "candidate_ids": list(cands),
                           "relation_to_candidates": rel} if cands else None,
            "curation": {"by": BY, "date": DATE, "notes_zh": notes}},
    }


def R(ints, comm, label):
    return {"basis": "interpretation", "interpretation_ids": ints, "community": comm, "label_zh": label}


CHENGZI_SCOPE = I("int.an0205-08.chengzi", "各因其材之高下，與其所失而告之，故不同也。")
ZX = "ic-zhuxi-jizhu"

# ================================================================ ANALECTS
A25, A26, A27, A28 = "analects.02.05", "analects.02.06", "analects.02.07", "analects.02.08"
analects = [
    claim("clm.an0205.a", [A25], "confucianism", "action_obligation", "孝＝生事、死葬、祭皆以禮",
          el("孝就是「無違」，孔子對樊遲的說明是：父母在世時依禮侍奉，去世後依禮安葬、依禮祭祀。",
             S("explicit", "primary_text", P(A25, "生，事之以禮；死，葬之以禮，祭之以禮。"))),
          scope=("子女對父母（「事、葬、祭」的對象原文省略，英譯補為 parents）", "生前、死後、祭祀三階段，皆以禮為準；「禮」的內容原文未說",
                 S("interpretive", "tradition_commentary", CHENGZI_SCOPE,
                   note="這是對孟懿子的回答。程子認為四人問孝的回答因人而異，所以「普遍適用於所有子女」需要詮釋才能成立。")),
          alts=["clm.an0205.b"], cands=["c1"], rel="edited",
          notes="採用候選 c1；把適用範圍的說明改為引用程子的「因材施教」注，不把它寫成原文已說。"),
    claim("clm.an0205.b", [A25], "confucianism", "action_obligation", "朱熹：「無違」是不違理，不是順從親命",
          el("「無違」指事親不違背理（以禮為準），而不是順從父母的命令；孔子刻意讓樊遲追問，就是怕孟懿子把「從親之令」誤當成孝。",
             S("interpretive", "tradition_commentary",
               I("int.an0205.zhuxi.wuwei", "無違，謂不背於理。"),
               I("int.an0205.zhuxi.fanchi", "恐其失指，而以從親之令為孝"))),
          js=[J("conceptual_definition", "禮是理的節文，依禮就是不背於理。",
                S("interpretive", "tradition_commentary", C(A25, "禮，即理之節文也。"))),
              J("other", "胡氏：孝心雖無窮，名分卻有限；做了不該做的、或該做而不做，都同樣是不孝。",
                S("interpretive", "tradition_commentary", I("int.an0205.hushi", "得為而不為，與不得為而為之，均於不孝。")))],
          ks=[K("character", "if_followed", "事親自始至終一於禮而不苟，是尊親的極致。",
                S("interpretive", "tradition_commentary", C(A25, "人之事親，自始至終，一於禮而不苟，其尊親也至矣。")))],
          asm=[A("metaphysical", "禮與理一致（禮是理的節文）——理學的前提，不在孔子原文。",
                 S("interpretive", "tradition_commentary", C(A25, "禮，即理之節文也。")))],
          scope=("為人子者；朱熹說孔子當時亦藉此警示僭禮的三家，但語意不專為三家而發", None,
                 S("interpretive", "tradition_commentary", C(A25, "是時三家僭禮，故夫子以是警之"))),
          istatus="reasonable_interpretation", reading=R(["int.an0205.zhuxi.wuwei", "int.an0205.zhuxi.fanchi", "int.an0205.hushi"], ZX, "朱熹（含所引胡氏）"),
          alts=["clm.an0205.a"], cands=["c2", "c3"], rel="merged",
          notes="合併候選 c2（朱熹）與 c3（胡氏）：胡氏為集注所引，屬同一詮釋社群，可以合為一筆；不同社群則一律分開。"),

    claim("clm.an0206.a", [A26], "confucianism", "virtue_or_character", "朱熹主解：體會父母憂子之疾而謹慎守身",
          el("「其」指子女：父母最擔心子女生病；子女體會這份心，就會謹慎保全自身，這可以算是孝。",
             S("contested", "tradition_commentary", I("int.an0206.zhuxi.main", "人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣"))),
          js=[J("appeal_to_human_nature", "父母愛子之心無所不至，唯恐子女生病。",
                S("interpretive", "tradition_commentary", I("int.an0206.zhuxi.main", "言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。")))],
          scope=("為人子者（朱熹語「人子」）；原文只是對孟武伯的回答", None,
                 S("interpretive", "tradition_commentary", CHENGZI_SCOPE)),
          istatus="contested", reading=R(["int.an0206.zhuxi.main"], ZX, "朱熹主解（讀法甲）"),
          alts=["clm.an0206.b", "clm.an0206.c"], cands=["c2"], rel="edited",
          notes="候選 c2 基本照收；把支持程度改為 contested，因為朱熹自己並列「舊說」並評為「亦通」。"),
    claim("clm.an0206.b", [A26], "confucianism", "action_prohibition", "馬融：不妄為非，只以疾病使父母憂",
          el("孝子不胡作非為；只有生病這件事才讓父母擔憂。",
             S("contested", "tradition_commentary", I("int.an0206.marong", "言孝子不妄爲非唯疾病然後使父母憂"))),
          istatus="contested", reading=R(["int.an0206.marong"], "ic-hanwei-jijie", "馬融（經何晏《集解》）（讀法乙）"),
          alts=["clm.an0206.a", "clm.an0206.c"], cands=["c3"], rel="split",
          notes="候選 c3 把馬融與朱熹所記「舊說」合成一筆，但兩者屬於不同詮釋社群（漢魏古注／朱熹集注），因此拆成兩筆。",
          issues=["引文依四庫本用字（爲），與通行字不同；逐字核對時不做異體字歸併。"]),
    claim("clm.an0206.c", [A26], "confucianism", "action_prohibition", "朱熹所記「舊說」：只讓父母憂子之疾，不憂其陷於不義",
          el("子女的作為好到父母不必擔心他陷於不義，唯一的擔憂只剩疾病，才可說是孝。朱熹記此說並評「亦通」。",
             S("contested", "tradition_commentary", I("int.an0206.jiushuo", "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。"))),
          istatus="contested", reading=R(["int.an0206.jiushuo"], ZX, "朱熹所記舊說（讀法乙）"),
          alts=["clm.an0206.a", "clm.an0206.b"], cands=["c3"], rel="split",
          notes="由候選 c3 拆出（見 clm.an0206.b）。與馬融說內容相近，但來自不同社群的傳述，保留為各自獨立的紀錄、互不覆寫。"),

    claim("clm.an0207.a", [A27], "confucianism", "virtue_or_character", "孝不止於能養，必須有敬",
          el("孝不能只是供養；沒有敬，就無法把孝和一般的「養」區別開來。",
             S("explicit", "primary_text", P(A27, "今之孝者，是謂能養。"), P(A27, "不敬，何以別乎？")),
             ),
          js=[J("analogy", "犬馬的比喻：連犬馬也有「養」，所以光是能養不足以構成孝。比喻的方向有兩種讀法（見下兩條）。",
                S("contested", "primary_text", P(A27, "至於犬馬，皆能有養"),
                  note="「養」的主詞是犬馬（犬馬養人）還是人（人養犬馬），原文沒有決定。")),
              J("analogy", "讀法甲（朱熹）：人也會餵養犬馬；只供養父母而不敬，與養犬馬沒有分別。",
                S("contested", "tradition_commentary", I("int.an0207.zhuxi", "言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。"))),
              J("analogy", "讀法乙（包咸第一說；Legge 英譯同方向）：犬守禦、馬代勞，都是在「養人」；子女只供養而不敬，和犬馬沒有分別。",
                S("contested", "tradition_commentary", I("int.an0207.baoxian", "犬以守禦馬以代勞皆養人者"))),
              J("rhetorical_question", "以反問「不敬，何以別乎？」把敬當成區分孝與一般供養的標準。",
                S("explicit", "primary_text", P(A27, "不敬，何以別乎？")))],
          scope=("子游所問；對象是父母（由「孝」與注疏可知，原文未寫出）", None,
                 S("interpretive", "tradition_commentary", I("int.an0207.hushi", "聖人直恐其愛踰於敬，故以是深警發之也。"),
                   note="胡氏認為這是針對子游「愛踰於敬」的警示，未必是對所有人的普遍要求。")),
          ex=[],
          alts=[], cands=["c1", "c2", "c3"], rel="edited",
          notes="主體採候選 c1，但修正它的一個錯誤：c1 把「犬馬也能得到『養』」標成原文明確（explicit），等於把朱熹的讀法當成原文。改為 contested，並把兩種讀法並列為各自的理由（分別出自 c2、c3）。見 fail.extract.an0207。",
          issues=["邢昺疏明說此譬「其說有二」（int.an0207.xingbing）；兩說結論相同（孝必須敬），只是理由的結構不同。"]),

    claim("clm.an0208.a", [A28], "confucianism", "virtue_or_character", "代勞、供食不足以稱孝",
          el("只替長輩代勞、有酒食先給長輩吃，還不能算是孝。",
             S("explicit", "primary_text", P(A28, "有事弟子服其勞，有酒食先生饌，曾是以為孝乎？"))),
          js=[J("rhetorical_question", "以反問否定「服勞、供食即孝」。", S("explicit", "primary_text", P(A28, "曾是以為孝乎？")))],
          scope=("原文稱「弟子」對「先生」；朱熹解「先生」為父兄", None,
                 S("interpretive", "tradition_commentary", C(A28, "先生，父兄也。"))),
          alts=["clm.an0208.b", "clm.an0208.c"], cands=["c1"], rel="edited",
          notes="候選 c1 將本條歸為 constitutive_rule（界定什麼算孝）。這個分類有道理；但本知識庫的「構成性規則」保留給「X 算作 Y、否則不成立」的制度性規則（如禮儀有效性），所以改為德性類，並在此註明分類分歧。",
          issues=["分類分歧：模型判為構成性規則，整理者判為德性類；待人工決定分類政策。"]),
    claim("clm.an0208.b", [A28], "confucianism", "virtue_or_character", "朱熹：難在子女自己的和顏悅色",
          el("「色難」指侍奉父母時，最難的是保持和氣、愉色、婉容；這是深愛的自然流露。",
             S("contested", "tradition_commentary", I("int.an0208.zhuxi.main", "故事親之際，惟色為難耳，服勞奉養未足為孝也。"))),
          js=[J("appeal_to_human_nature", "深愛者必有和氣，和氣者必有愉色，愉色者必有婉容。",
                S("interpretive", "tradition_commentary", C(A28, "蓋孝子之有深愛者，必有和氣；有和氣者，必有愉色；有愉色者，必有婉容")))],
          scope=("為人子者；程子認為這是針對子夏「少溫潤之色」而說", None,
                 S("interpretive", "tradition_commentary", I("int.an0205-08.chengzi", "各因其材之高下，與其所失而告之，故不同也。"))),
          istatus="contested", reading=R(["int.an0208.zhuxi.main"], ZX, "朱熹主解（色＝子女之色）"),
          alts=["clm.an0208.a", "clm.an0208.c"], cands=["c2"], rel="accepted_as_is",
          notes="候選 c2 照收（只調整引文長度）。"),
    claim("clm.an0208.c", [A28], "confucianism", "action_obligation", "舊說：難在承順父母的臉色",
          el("「色難」指難在察覺並承順父母的臉色（心意）。朱熹記此說並評「亦通」。",
             S("contested", "tradition_commentary", I("int.an0208.jiushuo", "舊說，承順父母之色為難，亦通。"))),
          istatus="contested", reading=R(["int.an0208.jiushuo"], ZX, "朱熹所記舊說（色＝父母之色）"),
          alts=["clm.an0208.a", "clm.an0208.b"], cands=["c3"], rel="accepted_as_is",
          notes="候選 c3 照收。兩種讀法裡的「色」指不同的人，規範類型也隨之不同（態度 vs 行為）。"),

    claim("clm.an1436.a", ["analects.14.36"], "confucianism", "action_obligation", "以直報怨，以德報德",
          el("對傷害（怨）以「直」回應，不以恩德回應；對恩德則以恩德回應。",
             S("explicit", "primary_text", P("analects.14.36", "以直報怨，以德報德。"))),
          js=[J("rhetorical_question", "若以德報怨，那要用什麼報答真正的恩德？以反問指出「以德報怨」會使報德失去分別。",
                S("interpretive", "primary_text", P("analects.14.36", "何以報德？")))],
          scope=("回答「或人」的一般性提問，未限定身分", "受到傷害或恩惠時；「直」的內容原文未定義",
                 S("interpretive", "primary_text", P("analects.14.36", "或曰：「以德報怨，何如？」"))),
          alts=["clm.an1436.b"], cands=["c1"], rel="accepted_as_is",
          notes="候選 c1 照收。「直」的意義依詮釋而定：Legge 譯為 justice，朱熹解為至公無私（見 clm.an1436.b）。",
          issues=["Legge 把「直」譯為 justice（translation 層）；與朱熹的「至公無私」不完全相同。"]),
    claim("clm.an1436.b", ["analects.14.36"], "confucianism", "virtue_or_character", "朱熹：「直」＝對所怨之人好惡取捨一以至公無私",
          el("對所怨之人，愛憎取捨完全出於至公無私，這就是「直」；對有恩於我的人則必報，不可忘。",
             S("interpretive", "tradition_commentary", I("int.an1436.zhuxi.zhi", "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。"))),
          js=[J("other", "以德報怨看似厚道，其實出於有意之私，使怨與德的回報都失去公平。",
                S("interpretive", "tradition_commentary", C("analects.14.36", "然以聖人之言觀之，則見其出於有意之私，而怨德之報皆不得其平也。")))],
          ks=[K("relational", "if_followed", "照孔子的話做，怨與德的回報各得其所；而且「怨有不讎」，仍不失寬厚。",
                S("interpretive", "tradition_commentary", C("analects.14.36", "然怨有不讎，而德無不報，則又未嘗不厚也。")))],
          istatus="reasonable_interpretation", reading=R(["int.an1436.zhuxi.zhi", "int.an1436.zhuxi.laozi"], ZX, "朱熹"),
          alts=["clm.an1436.a"], cands=["c2"], rel="edited",
          notes="候選 c2；補上朱熹「怨有不讎」一句——它說明「直」不等於報復，這是比較時的關鍵。"),

    claim("clm.an1523.a", ["analects.15.23"], "confucianism", "action_prohibition", "己所不欲，勿施於人（恕）",
          el("自己不願意別人加在自己身上的事，就不要加在別人身上；孔子稱之為「恕」，是可以終身奉行的一言。",
             S("explicit", "primary_text", P("analects.15.23", "其恕乎！己所不欲，勿施於人。"))),
          scope=("所有人（原文以「人」泛稱）；回答「有一言而可以終身行之者乎」", "終身",
                 S("explicit", "primary_text", P("analects.15.23", "有一言而可以終身行之者乎？"))),
          alts=["clm.an1523.b"], cands=["c1", "c2"], rel="merged",
          notes="合併候選 c1（禁止規範）與 c2（恕為終身之德）：原文把兩者當成同一回答。候選 c1 裡的朱熹注理由移到 clm.an1523.b，不留在原文層主張中。"),
    claim("clm.an1523.b", ["analects.15.23"], "confucianism", "virtue_or_character", "朱熹／尹氏：恕＝推己及物，是求仁之方",
          el("恕就是推己及物；它是孔子所教的求仁之方。",
             S("interpretive", "tradition_commentary", I("int.an1523.zhuxi", "推己及物，其施不窮，故可以終身行之。"),
               I("int.an1523.yinshi", "孔子告以求仁之方也。"))),
          js=[J("appeal_to_authority", "尹氏：推到極處，連聖人的無我也不出乎此。",
                S("interpretive", "tradition_commentary", C("analects.15.23", "推而極之，雖聖人之無我，不出乎此。")))],
          asm=[A("metaphysical", "「仁」可以透過方法去求，並有「聖人無我」的最高境界——注釋者的預設，原文未提仁。",
                 S("interpretive", "tradition_commentary", C("analects.15.23", "孔子告以求仁之方也。")))],
          istatus="reasonable_interpretation", reading=R(["int.an1523.zhuxi", "int.an1523.yinshi"], ZX, "朱熹（含所引尹氏）"),
          alts=["clm.an1523.a"], cands=["c3"], rel="edited",
          notes="候選 c3（尹氏）加上候選 c1 中原本放錯層的朱熹理由。"),
]

# ================================================================= MENCIUS
M26, M417, M426, M610 = "mencius.2A.06", "mencius.4A.17", "mencius.4A.26", "mencius.6A.10"
mencius = [
    claim("clm.m2a6.a", [M26], "confucianism", "ideal_or_exhortation", "擴充四端",
          el("凡是身上有四端的人，都應當知道把它們擴大、充實起來。",
             S("explicit", "primary_text", P(M26, "凡有四端於我者，知皆擴而充之矣"))),
          js=[J("thought_experiment", "孺子將入於井：人人頓生驚懼同情之心，而且不是為了結交孩子父母、博取名聲或厭惡哭聲——所以此心是人本有的。",
                S("explicit", "primary_text", P(M26, "今人乍見孺子將入於井，皆有怵惕惻隱之心。"),
                  P(M26, "非所以內交於孺子之父母也，非所以要譽於鄉黨朋友也，非惡其聲而然也。"))),
              J("analogy", "人有四端，如同有四肢。", S("explicit", "primary_text", P(M26, "人之有是四端也，猶其有四體也。"))),
              J("analogy", "四端如同剛點燃的火、剛湧出的泉，會自己成長。", S("explicit", "primary_text", P(M26, "若火之始然，泉之始達。")))],
          ks=[K("social_political", "if_followed", "能擴充四端，足以保有四海。", S("explicit", "primary_text", P(M26, "苟能充之，足以保四海"))),
              K("relational", "if_violated", "不擴充四端，連侍奉父母都做不到。", S("explicit", "primary_text", P(M26, "苟不充之，不足以事父母。"))),
              K("moral_evaluation", "if_violated", "自稱做不到的人是戕害自己；說君主做不到，是戕害君主。",
                S("explicit", "primary_text", P(M26, "有是四端而自謂不能者，自賊者也；謂其君不能者，賊其君者也。")))],
          asm=[A("anthropological", "人皆有不忍人之心。", S("explicit", "primary_text", P(M26, "人皆有不忍人之心。"))),
               A("anthropological", "沒有惻隱、羞惡、辭讓、是非之心，就不是人。", S("explicit", "primary_text", P(M26, "無惻隱之心，非人也"))),
               A("anthropological", "四心各是仁、義、禮、智的端緒。", S("explicit", "primary_text", P(M26, "惻隱之心，仁之端也")))],
          scope=("凡有四端於我者（孟子認為即所有人）", None,
                 S("explicit", "primary_text", P(M26, "凡有四端於我者"))),
          alts=["clm.m2a6.b"], cands=["c1", "c2", "c4"], rel="merged",
          notes="合併候選 c1（擴充）、c2（不可自謂不能）、c4（無四心非人）。c4 被模型歸為構成性規則；整理者認為「無四心非人也」在本章的功能是論證前提，所以放進 Assumptions，而不是另立一條規範。候選 c3（先王之政）本輪未收，見已知問題。",
          issues=["候選 c3（為政者以不忍人之心行不忍人之政）是政治理想，本輪為控制範圍未收錄。",
                  "分類分歧：「無四心非人也」——模型判為構成性規則，整理者判為人性前提。"]),
    claim("clm.m2a6.b", [M26], "confucianism", "ideal_or_exhortation", "朱熹／程子：四端是情、仁義禮智是性；擴充在己",
          el("學者應反求、默識並擴充四端；人人都有此心，能否擴充取決於自己，不能者是自棄。",
             S("interpretive", "tradition_commentary", I("int.m2a6.chengzi", "人皆有是心，惟君子為能擴而充之。不能然者，皆自棄也。"))),
          js=[J("conceptual_definition", "四端是「情」，仁義禮智是「性」；擴充四端，就是讓性的本然完全呈現。",
                S("interpretive", "tradition_commentary", I("int.m2a6.zhuxi.qingxing", "惻隱、羞惡、辭讓、是非，情也。仁、義、禮、智，性也。")))],
          asm=[A("metaphysical", "天地以生物為心，人得天地之心以為心——理學的宇宙論前提，孟子原文沒有。",
                 S("interpretive", "tradition_commentary", C(M26, "天地以生物為心"))),
               A("metaphysical", "乍見之心是天理之自然；出於內交、要譽則是人欲之私（謝氏）。",
                 S("interpretive", "tradition_commentary", I("int.m2a6.xieshi", "非思而得，非勉而中，天理之自然也。")))],
          istatus="reasonable_interpretation",
          reading=R(["int.m2a6.chengzi", "int.m2a6.zhuxi.qingxing", "int.m2a6.xieshi"], ZX, "朱熹（含所引程子、謝氏）"),
          alts=["clm.m2a6.a"], cands=["c5"], rel="edited",
          notes="候選 c5。這筆的價值在於把理學的形上學前提（性情論、天理）標在詮釋層，不混進孟子原文的主張。"),

    claim("clm.m4a17.a", [M417], "confucianism", "action_prohibition", "男女授受不親；嫂溺援之以手（權）",
          el("男女之間遞物接物不親手相觸，這是禮。",
             S("explicit", "primary_text", P(M417, "男女授受不親，禮也；"))),
          ks=[K("moral_evaluation", "if_violated", "（就例外而言）嫂溺而不救，是豺狼。",
                S("explicit", "primary_text", P(M417, "嫂溺不援，是豺狼也。")))],
          ex=[el("嫂子溺水時，用手救她；孟子稱之為「權」。",
                 S("explicit", "primary_text", P(M417, "嫂溺援之以手者，權也。")))],
          scope=("男女之間", "遞物、接物時", S("explicit", "primary_text", P(M417, "男女授受不親"))),
          alts=["clm.m4a17.b"], cands=["c1", "c2"], rel="merged",
          notes="合併候選 c1（禮的一般規定）與 c2（嫂溺必援）：原文把兩者放在同一句「禮也……權也」中，一般規則加例外的結構最適合放在同一筆。c2 中「救人重於禮」的排序是模型推論（模型已誠實標示），這裡不寫成原文主張。",
          issues=["例外與一般規則的優先關係，原文只用「權」字表達，沒有說「救人重於禮」；這個排序屬於推論。"]),
    claim("clm.m4a17.b", [M417], "confucianism", "constitutive_rule", "朱熹：權而得中，是乃禮也",
          el("「權」是衡量輕重而取中；權衡得當本身就合於禮。所以援嫂不是違禮，而是更高層次的禮。",
             S("interpretive", "tradition_commentary", I("int.m4a17.zhuxi.quan", "權而得中，是乃禮也。"))),
          js=[J("analogy", "權的本義是秤錘：秤量物的輕重，往來移動以取得平衡。",
                S("interpretive", "tradition_commentary", I("int.m4a17.zhuxi.quan", "權，稱錘也，稱物輕重而往來以取中者也。")))],
          istatus="reasonable_interpretation", reading=R(["int.m4a17.zhuxi.quan"], ZX, "朱熹"),
          alts=["clm.m4a17.a"], cands=["c2"], rel="split",
          notes="從候選 c2 的朱熹理由拆出為獨立主張：朱熹把「例外」重新界定為「禮」本身，這是一條構成性的詮釋（什麼算作禮），會改變它和原文主張的關係。",
          issues=["本章後半「天下溺，援之以道」的政治論點（候選 c3、c4）本輪未收錄。"]),

    claim("clm.m4a26.a", [M426], "confucianism", "value_ranking", "不孝有三，無後為大；舜不告而娶",
          el("不孝有三種，其中以沒有後嗣最為嚴重。",
             S("explicit", "primary_text", P(M426, "不孝有三，無後為大。"))),
          ex=[el("舜為了避免無後而沒有先稟告父母就娶妻；君子評價這樣做如同已經稟告。",
                 S("explicit", "primary_text", P(M426, "舜不告而娶，為無後也，君子以為猶告也。")))],
          asm=[A("social_order", "娶妻前通常應稟告父母，所以「不告」才需要辯護。",
                 S("interpretive", "model_inference", note="候選 c2 中由模型推論並自行標為 model_inference；原文只以「猶告」暗示。"))],
          scope=("為人子者", None, S("undetermined", "curator", note="原文未限定對象")),
          alts=["clm.m4a26.b", "clm.m4a26.c"], cands=["c1", "c2"], rel="merged",
          notes="合併候選 c1、c2。原文說「三」，卻沒有列出是哪三項；列舉出自趙岐（見 clm.m4a26.b），不得寫進原文層。",
          issues=["「三」的具體內容不在原文：這是原文與詮釋層界線的典型例子。"]),
    claim("clm.m4a26.b", [M426], "confucianism", "action_prohibition", "趙岐：三不孝＝阿意曲從、不為祿仕、不娶無子",
          el("依禮，不孝有三：一、阿意曲從，使父母陷於不義；二、家貧親老而不出仕求祿；三、不娶無子，斷絕祖先祭祀。",
             S("interpretive", "tradition_commentary", I("int.m4a26.zhaoqi", "謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。"))),
          js=[J("other", "無後所以最重，是因為會斷絕先祖的祭祀。",
                S("interpretive", "tradition_commentary", I("int.m4a26.zhaoqi", "不娶無子，絕先祖祀")))],
          asm=[A("social_order", "後嗣負有延續祖先祭祀的責任。",
                 S("interpretive", "tradition_commentary", I("int.m4a26.zhaoqi", "絕先祖祀")))],
          istatus="reasonable_interpretation", reading=R(["int.m4a26.zhaoqi"], "ic-zhaoqi-zhangju", "趙岐（經朱熹轉引）"),
          alts=["clm.m4a26.a", "clm.m4a26.c"], cands=["c5"], rel="accepted_as_is",
          notes="候選 c5。注意傳遞路徑：趙岐的話是經朱熹《集注》轉引而來，本輪沒有讀到趙岐《孟子章句》原本。",
          issues=["第一項「阿意曲從，陷親不義」說明：在這條詮釋裡，盲目順從本身就是不孝——可與論語 2.5「無違」的讀法對照。"]),
    claim("clm.m4a26.c", [M426], "confucianism", "action_prohibition", "朱熹／范氏：不告是權，常人不可援引",
          el("稟告是禮，不稟告是權；權只屬於不得已且能體道的人。若不是舜那樣的處境而不告而娶，就是天下的罪人。",
             S("interpretive", "tradition_commentary", I("int.m4a26.zhuxi.quan", "告者禮也。不告者權也。"),
               I("int.m4a26.fanshi", "若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。"))),
          js=[J("conceptual_definition", "道有正有權：正是萬世之常，權是一時之用。",
                S("interpretive", "tradition_commentary", C(M426, "天下之道，有正有權。正者萬世之常，權者一時之用。")))],
          ks=[K("moral_evaluation", "if_violated", "常人援引此例不告而娶，即為天下之罪人。",
                S("interpretive", "tradition_commentary", I("int.m4a26.fanshi", "則天下之罪人也。")))],
          ex=[el("例外只在「父如瞽瞍、子如大舜」的極端處境才成立。",
                 S("interpretive", "tradition_commentary", I("int.m4a26.fanshi", "若父非瞽瞍，子非大舜")))],
          istatus="reasonable_interpretation", reading=R(["int.m4a26.zhuxi.quan", "int.m4a26.fanshi"], ZX, "朱熹（含所引范氏）"),
          alts=["clm.m4a26.a", "clm.m4a26.b"], cands=["c3", "c4"], rel="merged",
          notes="合併候選 c3（朱熹）與 c4（范氏，集注所引，同一社群）。這筆把原文的例外收窄到幾乎不可援引——詮釋改變了例外的範圍。"),

    claim("clm.m6a10.a", [M610], "confucianism", "value_ranking", "舍生取義",
          el("生與義都是人所想要的；兩者不能兼得時，捨生而取義。",
             S("explicit", "primary_text", P(M610, "二者不可得兼，舍生而取義者也。"))),
          js=[J("analogy", "魚與熊掌：兩者不可兼得時，捨魚取熊掌。",
                S("explicit", "primary_text", P(M610, "魚，我所欲也；熊掌，亦我所欲也，二者不可得兼，舍魚而取熊掌者也。"))),
              J("thought_experiment", "反事實：若人最想要的莫過於生，就會不擇手段求生；但人確有不用的手段，可見有比生更重的東西。",
                S("explicit", "primary_text", P(M610, "如使人之所欲莫甚於生，則凡可以得生者，何不用也？"))),
              J("exemplar", "路人、乞丐面對無禮的施捨，寧可不受。",
                S("explicit", "primary_text", P(M610, "嘑爾而與之，行道之人弗受；蹴爾而與之，乞人不屑也。")))],
          ks=[K("character", "if_violated", "為了宮室、妻妾、受惠者的感恩而接受不合禮義的萬鐘，就是「失其本心」。",
                S("explicit", "primary_text", P(M610, "此之謂失其本心。")))],
          asm=[A("anthropological", "「所欲有甚於生」之心人人皆有，賢者只是能不喪失。",
                 S("explicit", "primary_text", P(M610, "非獨賢者有是心也，人皆有之，賢者能勿喪耳。"))),
               A("metaphysical", "朱熹：此心是「秉彝義理之良心」——理學的詮釋，不在原文。",
                 S("interpretive", "tradition_commentary", I("int.m6a10.zhuxi.liangxin", "乃秉彝義理之良心")))],
          scope=("所有人（孟子說人皆有之）", "生與義不可兼得時", S("explicit", "primary_text", P(M610, "二者不可得兼"))),
          cands=["c1", "c2", "c3"], rel="merged",
          notes="合併候選 c1（舍生取義）、c2（不受無禮義之萬鐘）、c3（本心）。c2 的「不受萬鐘」在原文中是同一論證的延伸，改寫成本筆的「宣稱後果」（失其本心）。朱熹的良心說放進 Assumptions，並標為詮釋層。"),
]

# ================================================================= MATTHEW
MT510, MT538, MT543, MT601, MT712 = "matthew.05.10-12", "matthew.05.38-42", "matthew.05.43-48", "matthew.06.01-04", "matthew.07.12"
NONRES = ["clm.mt0538.augustine", "clm.mt0538.aquinas", "clm.mt0538.ccc", "clm.mt0538.luther",
          "clm.mt0538.mennonite", "clm.mt0538.tolstoy"]


def alts_except(me):
    return [x for x in ["clm.mt0538.a"] + NONRES if x != me]


matthew = [
    claim("clm.mt0510.a", [MT510], "christianity", "ideal_or_exhortation", "為義受逼迫的人有福，要歡喜",
          el("為義受逼迫、因耶穌的緣故受辱罵毀謗的人是有福的；受逼迫時要歡喜快樂。",
             S("explicit", "primary_text", P(MT510, "Blessed are those who have been persecuted for righteousness’ sake", "translation"),
               P(MT510, "Rejoice, and be exceedingly glad", "translation"))),
          js=[J("exemplar", "先前的先知也是這樣被逼迫。",
                S("explicit", "primary_text", P(MT510, "For that is how they persecuted the prophets who were before you.", "translation")))],
          ks=[K("supernatural_reward", "if_followed", "天國是他們的；他們在天上的賞賜是大的。",
                S("explicit", "primary_text", P(MT510, "for theirs is the Kingdom of Heaven.", "translation"),
                  P(MT510, "for great is your reward in heaven.", "translation"),
                  note="「天國是他們的」用現在式，是福的內容還是將來的賞報，原文沒有決定（候選 c1 已指出）。"))],
          asm=[A("theological", "存在天國與天上的賞賜。", S("explicit", "primary_text", P(MT510, "great is your reward in heaven", "translation")))],
          scope=("為義、為耶穌的緣故受逼迫的人（第 11 節轉為第二人稱，對聽眾說）", None,
                 S("explicit", "primary_text", P(MT510, "for my sake", "translation"))),
          cands=["c1", "c2", "c3"], rel="merged",
          notes="合併三筆候選：同一段八福的延伸，分成三筆會讓規範、理由、後果散在不同紀錄。"),

    claim("clm.mt0538.a", [MT538], "christianity", "ideal_or_exhortation", "不要與惡者作對；轉過另一邊臉（經文層）",
          el("不要抵抗惡者；被打右臉，連左臉也轉過去；有人要外衣，連外袍也給；被強迫走一里，就陪走二里；有求的就給，借的不要拒絕。",
             S("explicit", "primary_text", P(MT538, "don’t resist him who is evil", "translation"),
               P(MT538, "turn to him the other also", "translation"), P(MT538, "μὴ ἀντιστῆναι τῷ πονηρῷ"))),
          js=[J("appeal_to_authority", "以「我告訴你們」對照「以眼還眼」的舊說；經文沒有另給理由。",
                S("explicit", "primary_text", P(MT538, "But I tell you", "translation"),
                  P(MT538, "An eye for an eye, and a tooth for a tooth.", "translation")))],
          scope=("聽講的門徒（第二人稱）", "受侵害、被控告、被強徵、被請求時",
                 S("interpretive", "primary_text", P(MT538, "whoever strikes you on your right cheek", "translation"),
                   note="這些例子是「規則」還是「說明原則的修辭例示」，經文沒有決定；正是詮釋分歧的起點。")),
          istatus="contested", alts=NONRES, cands=["c1", "c2"], rel="merged",
          notes="合併候選 c1（不抵抗）與 c2（讓步多給）。類型由模型的 action_prohibition 改為 ideal_or_exhortation：deontic 類型本身正是各詮釋社群的爭點（見六筆讀法），在經文層先不替它定案。",
          issues=["τῷ πονηρῷ 可譯「惡人」或「惡」：WEB 作 him who is evil，KJV 作 evil（notes/05a）。"]),
    claim("clm.mt0538.augustine", [MT538], "christianity", "virtue_or_character", "奧古斯丁：要求的是內在心態，不是外在行為",
          el("這些誡命主要關乎內心的態度（忍耐與善意），而不是人前的外在行為。",
             S("interpretive", "tradition_commentary",
               I("int.mt0538.augustine.letter138", "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men"),
               I("int.mt0538.augustine.faustum", "what is here required is not a bodily action, but an inward disposition"))),
          istatus="contested", reading=R(["int.mt0538.augustine.letter138", "int.mt0538.augustine.faustum"], "ic-augustinian", "奧古斯丁"),
          alts=alts_except("clm.mt0538.augustine"), cands=["c3"], rel="split",
          notes="候選 c3 合併了奧古斯丁與阿奎那；兩者屬不同詮釋社群（拉丁教父傳統／多瑪斯傳統），拆成兩筆。"),
    claim("clm.mt0538.aquinas", [MT538], "christianity", "virtue_or_character", "阿奎那：心中常備，為公共善可另行行動",
          el("這類誡命要常存於心、隨時準備遵行；但為了公共善，有時必須採取不同的行動。",
             S("interpretive", "tradition_commentary", I("int.mt0538.aquinas", "should always be borne in readiness of mind"))),
          ex=[el("為了公共善（或交戰對象的益處），有時必須採取不同的行動。",
                 S("interpretive", "tradition_commentary", I("int.mt0538.aquinas", "should always be borne in readiness of mind"),
                   note="完整句「Nevertheless it is necessary sometimes for a man to act otherwise for the common good」見 notes/05a（V1）；本紀錄只存經即時核對的較短引文。"))],
          istatus="contested", reading=R(["int.mt0538.aquinas"], "ic-thomist", "阿奎那"),
          alts=alts_except("clm.mt0538.aquinas"), cands=["c3"], rel="split", notes="由候選 c3 拆出。"),
    claim("clm.mt0538.ccc", [MT538], "christianity", "ideal_or_exhortation", "天主教教理：轉臉、愛仇敵＋正當防衛可為義務",
          el("基督要求門徒轉臉、愛仇敵；同時，對他人生命負有責任的人，正當防衛不只是權利，還可能是嚴重的義務。",
             S("interpretive", "tradition_commentary", I("int.mt0538.ccc2262", "Christ asks his disciples to turn the other cheek, to love their enemies"),
               I("int.mt0538.ccc2265", "Legitimate defense can be not only a right but a grave duty for someone responsible for another's life"))),
          ex=[el("對他人生命負責者的正當防衛。",
                 S("interpretive", "tradition_commentary", I("int.mt0538.ccc2265", "Legitimate defense can be not only a right but a grave duty for someone responsible for another's life")))],
          istatus="contested", reading=R(["int.mt0538.ccc2262", "int.mt0538.ccc2265"], "ic-catholic-magisterium", "天主教訓導權"),
          alts=alts_except("clm.mt0538.ccc"), cands=["c4"], rel="edited",
          notes="候選 c4 被模型歸為 other；改為理想／勸勉加上明示例外——教理把轉臉列為要求，但用正當防衛限定其範圍。"),
    claim("clm.mt0538.luther", [MT538], "christianity", "other", "路德：兩國度、兩種法",
          el("亞當的子孫分屬基督之下的上帝國與政權之下的世界國，兩者有兩種法。（不抵抗屬於哪一種、適用於誰，需要更長的原文才能確定。）",
             S("undetermined", "tradition_commentary", I("int.mt0538.luther", "have two kinds of law"),
               note="本輪只核實了這一句；notes/05a 的研究摘要（基督徒以私人身分不抵抗、世俗職分可用刀劍）未在此逐字核實，所以不寫進主張。")),
          istatus="undeterminable", reading=R(["int.mt0538.luther"], "ic-luther-two-kingdoms", "路德"),
          alts=alts_except("clm.mt0538.luther"), cands=["c5"], rel="accepted_as_is",
          notes="候選 c5 誠實地判為「摘錄太短、無法確定」；整理者同意並保留這個判斷，不用研究筆記的轉述補上內容。",
          issues=["路德轉述並批評的「給完全者的勸諭」讀法（int.mt0538.luther.counsels）沒有建立為主張：本輪沒有找到持此說者的一手文獻，只有路德的論戰性轉述。"]),
    claim("clm.mt0538.mennonite", [MT538], "christianity", "action_prohibition", "門諾會：即使面對暴力與戰爭也不抵抗",
          el("跟隨基督走和平之路，即使面對暴力與戰爭也實踐不抵抗。",
             S("interpretive", "tradition_commentary", I("int.mt0538.mennonite", "practicing nonresistance even in the face of violence and warfare"))),
          scope=("門諾會信徒", "包括暴力與戰爭的情境", S("interpretive", "tradition_commentary", I("int.mt0538.mennonite", "even in the face of violence and warfare"))),
          istatus="contested", reading=R(["int.mt0538.mennonite"], "ic-mennonite-church-usa", "美國門諾會（1995）"),
          alts=alts_except("clm.mt0538.mennonite"), cands=["c7"], rel="split",
          notes="候選 c7 合併了門諾會與托爾斯泰；前者是教會的正式信綱，後者是個人的讀法，拆成兩筆。Schleitheim 信條（候選 c8）本輪未另立主張，見其詮釋紀錄。"),
    claim("clm.mt0538.tolstoy", [MT538], "christianity", "action_prohibition", "托爾斯泰：字面上一字不差地照做",
          el("耶穌的話就是字面意思，不多也不少：不抵抗惡。",
             S("interpretive", "tradition_commentary", I("int.mt0538.tolstoy", "Jesus meant neither more nor less than what he said"))),
          istatus="contested", reading=R(["int.mt0538.tolstoy"], "ic-tolstoyan", "托爾斯泰"),
          alts=alts_except("clm.mt0538.tolstoy"), cands=["c7"], rel="split", notes="由候選 c7 拆出。"),

    claim("clm.mt0543.a", [MT543], "christianity", "action_obligation", "要愛仇敵，為逼迫你們的人禱告",
          el("要愛你們的仇敵，祝福咒詛你們的，善待恨你們的，為虐待、逼迫你們的人禱告。",
             S("explicit", "primary_text", P(MT543, "love your enemies, bless those who curse you, do good to those who hate you, and pray for those who mistreat you and persecute you", "translation"))),
          js=[J("imitation_of_god", "天父使日頭照好人也照歹人，降雨給義人也給不義的人。",
                S("explicit", "primary_text", P(MT543, "For he makes his sun to rise on the evil and the good, and sends rain on the just and the unjust.", "translation"))),
              J("rhetorical_question", "只愛愛你的人，連稅吏也這樣做，有什麼賞賜？",
                S("explicit", "primary_text", P(MT543, "For if you love those who love you, what reward do you have? Don’t even the tax collectors do the same?", "translation")))],
          ks=[K("supernatural_status", "if_followed", "這樣就可以作天父的兒女。",
                S("interpretive", "primary_text", P(MT543, "that you may be children of your Father who is in heaven", "translation"),
                  note="ὅπως 子句：是目的、條件還是結果，經文沒有說明（候選 c1 已指出）。"))],
          asm=[A("theological", "神是天上的父，信徒可以成為祂的兒女；祂對善惡一視同仁地施恩。",
                 S("explicit", "primary_text", P(MT543, "your Father who is in heaven", "translation")))],
          scope=("聽講的門徒", "對仇敵、咒詛者、恨你者、逼迫者", S("explicit", "primary_text", P(MT543, "But I tell you", "translation"))),
          alts=[], cands=["c1", "c2"], rel="merged",
          notes="合併候選 c1 與 c2（不要只做互惠之事）：c2 是 c1 的論證部分，改為本筆的理由。"),
    claim("clm.mt0548.a", [MT543], "christianity", "ideal_or_exhortation", "你們要完全，像天父完全一樣",
          el("你們要完全，如同你們天上的父是完全的。",
             S("explicit", "primary_text", P(MT543, "Therefore you shall be perfect, just as your Father in heaven is perfect.", "translation"))),
          js=[J("imitation_of_god", "完全的標準是天父自己；由「所以」（οὖν）連接上文對天父一視同仁的描述。",
                S("interpretive", "primary_text", P(MT543, "Therefore you shall be perfect", "translation")))],
          asm=[A("theological", "天父是完全的，可作效法的標準。", S("explicit", "primary_text", P(MT543, "your Father in heaven is perfect", "translation")))],
          istatus="contested", cands=["c3"], rel="accepted_as_is",
          notes="候選 c3 照收。這是典型的理想／勸勉：義務強度（是對所有人的命令，還是追求的方向）依詮釋傳統而異，本輪沒有收錄相關詮釋。"),
    claim("clm.mt0601.a", [MT601], "christianity", "action_prohibition", "行義不要為了給人看；施捨要在暗中",
          el("不要為了讓人看見而在人前行善（施捨）；施捨時不要張揚，要在暗中，連左手也不讓知道右手所做的。",
             S("explicit", "primary_text", P(MT601, "Be careful that you don’t do your charitable giving before men, to be seen by them", "translation"),
               P(MT601, "don’t let your left hand know what your right hand does", "translation"))),
          js=[J("exemplar", "反面榜樣：假冒為善的人在會堂和街上吹號，為要得人的榮耀。",
                S("explicit", "primary_text", P(MT601, "as the hypocrites do in the synagogues and in the streets, that they may get glory from men", "translation")))],
          ks=[K("supernatural_reward", "if_violated", "若為給人看，就不能從天父得賞賜；張揚者已經得了他們的賞賜。",
                S("explicit", "primary_text", P(MT601, "or else you have no reward from your Father who is in heaven", "translation"),
                  P(MT601, "they have received their reward", "translation"))),
              K("supernatural_reward", "if_followed", "在暗中察看的父必回報你。",
                S("explicit", "primary_text", P(MT601, "your Father who sees in secret will reward you openly", "translation")))],
          asm=[A("theological", "天父能看見隱密中的事，並且是賞賜的來源。", S("explicit", "primary_text", P(MT601, "your Father who sees in secret", "translation")))],
          scope=("聽講的門徒", "行善、施捨時", S("explicit", "primary_text", P(MT601, "when you do merciful deeds", "translation"))),
          cands=["c1", "c2", "c3"], rel="merged",
          notes="合併三筆候選（同一個規範的三個部分）。",
          issues=["譯本與原文底本不同：WEB 第 1 節作 charitable giving，SBLGNT 作 δικαιοσύνην（義）；KJV 一系的 alms 反映另一個抄本讀法。本筆以 WEB 為引文，原文層的用語應以希臘文核對。"]),
    claim("clm.mt0712.a", [MT712], "christianity", "action_obligation", "金律：你們願意人怎樣待你們，也要怎樣待人",
          el("凡你們希望別人怎樣對待你們，你們也要照樣對待他們。",
             S("explicit", "primary_text", P(MT712, "whatever you desire for men to do to you, you shall also do to them", "translation"),
               P(MT712, "Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι"))),
          js=[J("appeal_to_authority", "這就是律法和先知（這條原則概括了律法與先知書）。",
                S("explicit", "primary_text", P(MT712, "for this is the law and the prophets", "translation")))],
          scope=("聽講的門徒；對象是「人」", None, S("explicit", "primary_text", P(MT712, "for men to do to you", "translation"))),
          cands=["c1"], rel="accepted_as_is", notes="候選 c1 照收。"),
]


def main():
    out = {"analects": analects, "mencius": mencius, "matthew": matthew}
    for work, claims in out.items():
        dump_json({"note": f"Curated claims ({work}). Generated by curation/build_claims.py from run {RUN}; "
                           "review status: AI-agent reviewed, NOT human reviewed.", "claims": claims},
                  ROOT / "data" / "claims" / f"{work}.json")
    print({k: len(v) for k, v in out.items()}, "total", sum(len(v) for v in out.values()))


if __name__ == "__main__":
    main()

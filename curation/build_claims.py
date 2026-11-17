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


def T(seg, quote):                            # translation evidence (supporting only, never primary)
    return P(seg, quote, "translation")


ANS = "原文只記為對此問者的回答；是否另有適用範圍，原文未說。"
CHENGZI_SCOPE = I("int.an0205-08.chengzi", "各因其材之高下，與其所失而告之，故不同也。")
ZX = "ic-zhuxi-jizhu"
AUDIT = "第二輪（獨立複核後）修訂："

# ================================================================ ANALECTS
A25, A26, A27, A28 = "analects.02.05", "analects.02.06", "analects.02.07", "analects.02.08"
A1436, A1523 = "analects.14.36", "analects.15.23"
analects = [
    claim("clm.an0205.a", [A25], "confucianism", "action_obligation", "孝＝生事、死葬、祭皆以禮",
          el("孝就是「無違」；孔子向樊遲說明：生時依禮事奉，死後依禮安葬、依禮祭祀。（「事、葬、祭」的對象原文省略，依問孝的語境指父母。）",
             S("explicit", "primary_text", P(A25, "子曰：「無違。」"), P(A25, "生，事之以禮；死，葬之以禮，祭之以禮。"),
               T(A25, "That parents, when alive, be served according to propriety"),
               note="賓語「父母」是補足的：原文三個「之」沒有寫出對象，Legge 英譯補為 parents，朱注稱「事親」。")),
          scope=("孟懿子（問者）；答語經樊遲轉述", "生前、死後、祭祀三階段，皆以禮為準；「禮」的內容原文未說",
                 S("explicit", "primary_text", P(A25, "孟懿子問孝"), P(A25, "生，事之以禮；死，葬之以禮，祭之以禮。"),
                   note="是否普遍適用於所有為人子者，原文未說。程子認為孔子依問者的資質與缺失作不同回答（int.an0205-08.chengzi），所以普遍化需要詮釋。")),
          alts=["clm.an0205.b"], cands=["c1"], rel="edited",
          notes="採用候選 c1。" + AUDIT + "把補足的賓語「父母」標明為補足；適用範圍改為原文所記的問答情境，程子的因材施教說只作為備註。"),
    claim("clm.an0205.b", [A25], "confucianism", "action_obligation", "朱熹：「無違」是不背於理，並防誤作從親之令",
          el("「無違」指不背於理（以禮為準）；孔子因孟懿子未能理解、又不再發問，擔心他誤以「從親之令」為孝，所以告訴樊遲，藉此闡明。",
             S("interpretive", "tradition_commentary",
               I("int.an0205.zhuxi.wuwei", "無違，謂不背於理。"),
               I("int.an0205.zhuxi.fanchi", "夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。"))),
          js=[J("conceptual_definition", "禮是理的節文，依禮就是不背於理。",
                S("interpretive", "tradition_commentary", C(A25, "禮，即理之節文也。"))),
              J("other", "胡氏：孝親之心雖無窮，名分卻有限；該做而不做、不該做而做，同樣是不孝；所謂「以禮」，就是只做名分上可以做的事。",
                S("interpretive", "tradition_commentary", I("int.an0205.hushi", "心雖無窮，而分則有限。"),
                  I("int.an0205.hushi", "得為而不為，與不得為而為之，均於不孝。"),
                  I("int.an0205.hushi", "所謂以禮者，為其所得為者而已矣。")))],
          ks=[K("character", "if_followed", "事親自始至終一於禮而不苟，是尊親的極致。",
                S("interpretive", "tradition_commentary", C(A25, "人之事親，自始至終，一於禮而不苟，其尊親也至矣。")))],
          scope=("朱熹以為孔子當時主要是警示僭禮的三家（孟懿子即仲孫氏），但又說語意渾然，「若」不專為三家而發，所以也可通於一般為人子者", None,
                 S("interpretive", "tradition_commentary", C(A25, "孟懿子，魯大夫仲孫氏"), C(A25, "是時三家僭禮，故夫子以是警之"),
                   C(A25, "然語意渾然，又若不專為三家發者"))),
          istatus="reasonable_interpretation", reading=R(["int.an0205.zhuxi.wuwei", "int.an0205.zhuxi.fanchi", "int.an0205.hushi"], ZX, "朱熹（含所引胡氏）"),
          alts=["clm.an0205.a"], cands=["c2", "c3"], rel="merged",
          notes="合併候選 c2（朱熹）與 c3（胡氏）：胡氏為集注所引，屬同一詮釋社群。" + AUDIT + "刪去「刻意讓樊遲追問」（朱注說的是孔子主動告訴樊遲）；適用範圍保留朱注「若」的推測語氣與主次；把「理學前提」的定位移到已知問題，標為整理者判斷。",
          issues=["〔整理者推論〕由朱注「恐其……以從親之令為孝」可推出「不可把順從親命直接當成孝」；朱熹沒有用這個否定句式直說。",
                  "〔整理者定位〕「禮即理之節文」屬朱熹的理學概念框架；孔子原文沒有「理」字。"]),

    claim("clm.an0206.a", [A26], "confucianism", "virtue_or_character", "朱熹主解：體會父母憂子之疾而謹慎守身",
          el("「其」指子女：父母愛子無所不至，常擔心子女生病；子女體會這份心、以父母之心為心，就會謹慎保全自身。",
             S("interpretive", "tradition_commentary", I("int.an0206.zhuxi.main", "人子體此，而以父母之心為心，則凡所以守其身者，自不容於不謹矣"))),
          js=[J("appeal_to_human_nature", "父母愛子之心無所不至，常擔心子女生病。",
                S("interpretive", "tradition_commentary", I("int.an0206.zhuxi.main", "言父母愛子之心，無所不至，惟恐其有疾病，常以為憂也。")))],
          scope=("為人子者（朱熹語「人子」）；原文是對孟武伯之問的回答", None,
                 S("interpretive", "tradition_commentary", I("int.an0206.zhuxi.main", "人子體此"), P(A26, "孟武伯問孝。"))),
          istatus="contested", reading=R(["int.an0206.zhuxi.main"], ZX, "朱熹主解（讀法甲）"),
          alts=["clm.an0206.b", "clm.an0206.c"], cands=["c2"], rel="edited",
          notes="候選 c2 基本照收。" + AUDIT + "「最擔心」改為「常擔心」（排序意味屬舊說）；適用範圍改引朱注「人子」與原文問者；原則刪去「這可以算是孝」（第三輪改以朱注反問「豈不可以為孝乎」接回）。",
          issues=["朱熹在同段並列「舊說」並評為「亦通」，所以整筆的詮釋狀態標為存在爭議；元素層的「需詮釋」只表示這是朱熹對經文的讀法。"]),
    claim("clm.an0206.b", [A26], "confucianism", "action_prohibition", "馬融：不妄為非，只以疾病使父母憂",
          el("孝子不胡作非為；只有生病這件事才讓父母擔憂。",
             S("interpretive", "tradition_commentary", I("int.an0206.marong", "言孝子不妄爲非唯疾病然後使父母憂"))),
          scope=("孟武伯（問者）", None, S("explicit", "primary_text", P(A26, "孟武伯問孝。"), note=ANS)),
          istatus="contested", reading=R(["int.an0206.marong"], "ic-hanwei-jijie", "馬融（經何晏《集解》）（讀法乙）"),
          alts=["clm.an0206.a", "clm.an0206.c"], cands=["c3"], rel="split",
          notes="候選 c3 把馬融與朱熹所記「舊說」合成一筆，但兩者屬於不同詮釋社群（漢魏古注／朱熹集注），因此拆成兩筆。" + AUDIT + "適用範圍改為原文記載的問者。",
          issues=["引文依四庫本用字（爲），與通行字不同；逐字核對時不做異體字歸併。",
                  "歸屬依據：四庫本《論語注疏》此注前有「注馬曰」標記（「注馬曰武伯懿子之子仲孫彘武謚也言孝子不妄爲非」），可在快照 ws-lunyu-zhushu-2 中查到。"]),
    claim("clm.an0206.c", [A26], "confucianism", "virtue_or_character", "朱熹所記「舊說」：使父母只憂其疾，不憂其陷於不義",
          el("子女能使父母不必擔心他陷於不義，只擔心他生病，才可說是孝。",
             S("interpretive", "tradition_commentary", I("int.an0206.jiushuo", "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。"))),
          istatus="contested", reading=R(["int.an0206.jiushuo"], ZX, "朱熹所記舊說（讀法乙）"),
          alts=["clm.an0206.a", "clm.an0206.b"], cands=["c3"], rel="split",
          notes="由候選 c3 拆出（見 clm.an0206.b）。" + AUDIT + "類型由行為禁止改為德性／態度（這是「怎樣才可謂孝」的判準，不是禁令）；陳述改為貼近舊說原句。",
          issues=["「舊說」是朱熹以前的未具名讀法，朱熹只是記錄者，並評為「亦通」。詮釋社群標為朱熹集注，是因為本輪唯一可見的傳述出自集注。",
                  "內容與馬融注（clm.an0206.b）幾乎相同；兩者分屬不同的傳述，保留為各自獨立的紀錄、互不覆寫。",
                  "原文「父母唯其疾之憂」沒有「不義」二字，是舊說補入的。"]),

    claim("clm.an0207.a", [A27], "confucianism", "virtue_or_character", "孝不止於能養，必須有敬",
          el("孝不能只是供養；沒有敬，就無法把孝和一般的「養」區別開來。",
             S("explicit", "primary_text", P(A27, "今之孝者，是謂能養。"), P(A27, "不敬，何以別乎？"))),
          js=[J("analogy", "犬馬也有「養」。",
                S("explicit", "primary_text", P(A27, "至於犬馬，皆能有養"),
                  note="「養」的方向（犬馬被人養，還是犬馬養人）原文沒有決定，所以這個比喻怎麼支持「必須有敬」，依讀法而不同（見下兩條）。")),
              J("analogy", "讀法甲（朱熹）：人也會餵養犬馬；只供養父母而不敬，與養犬馬沒有分別。",
                S("contested", "tradition_commentary", I("int.an0207.zhuxi", "言人畜犬馬，皆能有以養之，若能養其親而敬不至，則與養犬馬者何異。"))),
              J("analogy", "讀法乙（包咸第一說）：犬守禦、馬代勞，都是在「養人」。",
                S("contested", "tradition_commentary", I("int.an0207.baoxian", "犬以守禦馬以代勞皆養人者"),
                  note="包咸此說只解釋了犬馬養人；由此推出「子女只供養而不敬，與犬馬無別」，是整理者依原文「不敬，何以別乎」補上的推論。")),
              J("analogy", "Legge 英譯採與讀法乙相同的方向：犬馬也能做某種「供養」。",
                S("contested", "translation", I("int.an0207.legge", "dogs and horses likewise are able to do something in the way of support"))),
              J("rhetorical_question", "以反問「不敬，何以別乎？」把敬當成區分孝與一般供養的標準。",
                S("explicit", "primary_text", P(A27, "不敬，何以別乎？")))],
          scope=("子游（問者）；孝的對象（父母）原文未寫出", None,
                 S("interpretive", "tradition_commentary", I("int.an0207.hushi", "世俗事親，能養足矣。"),
                   I("int.an0207.hushi", "子游聖門高弟，未必至此，聖人直恐其愛踰於敬，故以是深警發之也。"),
                   note="胡氏把「能養就夠了」看成世俗的一般毛病，並說孔子是怕子游愛多於敬而特別提醒（子游未必已如此）。這段話是否是對所有人的普遍要求，原文與胡氏都沒有直說。")),
          cands=["c1", "c2", "c3"], rel="edited",
          notes="主體採候選 c1，但修正它的一個錯誤：c1 把「犬馬也能得到『養』」標成原文明確，等於把朱熹的讀法當成原文。見 fail.extract.an0207。" + AUDIT + "把原文明確的部分（犬馬皆能有養）和方向未定的部分拆開；包咸說縮到他實際說的內容；Legge 英譯另立一條譯文層理由；胡氏的意思改為貼近原文，不再寫成「未必普遍」。",
          issues=["邢昺疏明說此譬「其說有二」（int.an0207.xingbing）。〔整理者判斷〕兩說結論相同（孝必須敬），只是理由的結構不同。",
                  "reading.basis 標「依原文」只描述規範原則；理由與適用範圍另引注疏，各自標了層級。"]),

    claim("clm.an0208.a", [A28], "confucianism", "virtue_or_character", "代勞、奉食不足以稱孝",
          el("有事時由弟子（年輕人）代勞，有酒食時讓先生（年長者）享用——孔子反問：這樣就算孝了嗎？",
             S("explicit", "primary_text", P(A28, "有事弟子服其勞，有酒食先生饌，曾是以為孝乎？"),
               note="「先生饌」：「先生」是名詞（朱注：父兄），「饌」是動詞（朱注：飲食之也），不是「先給」。")),
          js=[J("rhetorical_question", "以反問否定「服勞、奉食即孝」。", S("explicit", "primary_text", P(A28, "曾是以為孝乎？")))],
          scope=("原文稱「弟子」對「先生」；朱熹解「先生」為父兄", None,
                 S("interpretive", "tradition_commentary", C(A28, "先生，父兄也。"))),
          alts=["clm.an0208.b", "clm.an0208.c"], cands=["c1"], rel="edited",
          notes="候選 c1 將本條歸為 constitutive_rule（界定什麼算孝）。本知識庫的「構成性規則」保留給「X 算作 Y、否則不成立」的制度性規則，所以改為德性類，並在此註明分類分歧。" + AUDIT + "改正「先生饌」的語法（原誤作「先給長輩吃」）。",
          issues=["分類分歧：模型判為構成性規則，整理者判為德性類；待人工決定分類政策。"]),
    claim("clm.an0208.b", [A28], "confucianism", "virtue_or_character", "朱熹：難在子女自己的和顏悅色",
          el("「色難」指事親時最難的是「色」；光是代勞、奉養還不足以為孝。",
             S("interpretive", "tradition_commentary", C(A28, "色難，謂事親之際，惟色為難也。"),
               I("int.an0208.zhuxi.main", "故事親之際，惟色為難耳，服勞奉養未足為孝也。"))),
          js=[J("appeal_to_human_nature", "深愛者必有和氣，有和氣者必有愉色，有愉色者必有婉容——所以這裡的「色」是子女自己的臉色，出自深愛。",
                S("interpretive", "tradition_commentary", C(A28, "蓋孝子之有深愛者，必有和氣；有和氣者，必有愉色；有愉色者，必有婉容")))],
          scope=("為人子者；程子認為子夏或許欠缺溫潤之色，所以孔子這樣回答", None,
                 S("interpretive", "tradition_commentary", C(A28, "子夏能直義而或少溫潤之色"), CHENGZI_SCOPE)),
          istatus="contested", reading=R(["int.an0208.zhuxi.main"], ZX, "朱熹主解（色＝子女之色）"),
          alts=["clm.an0208.a", "clm.an0208.c"], cands=["c2"], rel="edited",
          notes="候選 c2。" + AUDIT + "原則只寫朱熹的斷語，「深愛→和氣→愉色→婉容」移到理由並補引文；刪去「自然流露」；程子說補上「或」字的保留語氣。"),
    claim("clm.an0208.c", [A28], "confucianism", "action_obligation", "舊說：難在承順父母的臉色",
          el("「色難」指承順父母的臉色是難事。",
             S("interpretive", "tradition_commentary", I("int.an0208.jiushuo", "舊說，承順父母之色為難，亦通。"))),
          istatus="contested", reading=R(["int.an0208.jiushuo"], ZX, "朱熹所記舊說（色＝父母之色）"),
          alts=["clm.an0208.a", "clm.an0208.b"], cands=["c3"], rel="edited",
          notes="候選 c3。兩種讀法裡的「色」指不同的人，規範類型也隨之不同（態度 vs 行為）。" + AUDIT + "刪去「察覺」與「（心意）」兩處引申。",
          issues=["「舊說」是朱熹記錄的未具名前人讀法，朱熹以自己的讀法為主、評舊說「亦通」；詮釋社群標為朱熹集注，是因為本輪唯一可見的傳述出自集注。"]),

    claim("clm.an1436.a", [A1436], "confucianism", "action_obligation", "以直報怨，以德報德",
          el("用「直」回報怨，用「德」回報德。",
             S("explicit", "primary_text", P(A1436, "以直報怨，以德報德。"))),
          js=[J("rhetorical_question", "對「以德報怨」的提議，孔子先反問「何以報德？」。",
                S("explicit", "primary_text", P(A1436, "或曰：「以德報怨，何如？」"), P(A1436, "何以報德？"))),
              J("rhetorical_question", "朱熹：若對所怨的人已經以德回報，那麼有恩於我的人又拿什麼回報？",
                S("interpretive", "tradition_commentary", C(A1436, "言於其所怨，既以德報之矣；則人之有德於我者，又將何以報之乎？")))],
          scope=("發問者是不具名的「或」；原文未限定身分", "「直」的內容原文未定義",
                 S("explicit", "primary_text", P(A1436, "或曰"))),
          alts=["clm.an1436.b"], cands=["c1"], rel="edited",
          notes="候選 c1。" + AUDIT + "原則只保留原文明說的兩句；「對怨不用德」的否定面由反問推出，改放在理由；朱熹對反問的解釋另列一條詮釋層理由。",
          issues=["「怨」譯作 injury（傷害）依 Legge；「德」解為恩惠依朱注「德，謂恩惠也」；兩者都不屬原文層，本筆因此保留原字。",
                  "「直」的意義依詮釋而定：Legge 譯為 justice，朱熹解為至公無私（見 clm.an1436.b）。",
                  "朱熹指出「以德報怨」今見《老子》（int.an1436.zhuxi.laozi）。"]),
    claim("clm.an1436.b", [A1436], "confucianism", "virtue_or_character", "朱熹：「直」＝對所怨之人好惡取捨一以至公無私",
          el("對所怨之人，愛憎取捨完全出於至公無私，這就是「直」；對有恩於我的人則必以德回報，不可忘。",
             S("interpretive", "tradition_commentary", I("int.an1436.zhuxi.zhi", "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。"),
               I("int.an1436.zhuxi.zhi", "於其所德者，則必以德報之，不可忘也。"))),
          js=[J("other", "以德報怨看似厚道，其實出於有意之私，使怨與德的回報都失去公平。",
                S("interpretive", "tradition_commentary", C(A1436, "然以聖人之言觀之，則見其出於有意之私，而怨德之報皆不得其平也。")))],
          ks=[K("relational", "if_followed", "照孔子的話做，怨與德的回報各得其所；而且「怨有不讎」，仍不失寬厚。",
                S("interpretive", "tradition_commentary", C(A1436, "必如夫子之言，然後二者之報各得其所。"),
                  C(A1436, "然怨有不讎，而德無不報，則又未嘗不厚也。")))],
          istatus="reasonable_interpretation", reading=R(["int.an1436.zhuxi.zhi", "int.an1436.zhuxi.laozi"], ZX, "朱熹"),
          alts=["clm.an1436.a"], cands=["c2"], rel="edited",
          notes="候選 c2；補上朱熹「怨有不讎，而德無不報，則又未嘗不厚也」一句：朱熹以此論證照孔子的話做仍不失厚。〔整理者推論〕這也表示「直」不等於報復，是比較時的關鍵。" + AUDIT + "原則與後果都補足引文。"),

    claim("clm.an1523.a", [A1523], "confucianism", "action_prohibition", "己所不欲，勿施於人（恕）",
          el("子貢問有沒有一句話可以終身奉行；孔子答：大概是「恕」吧！自己不想要的，不要加在別人身上。",
             S("explicit", "primary_text", P(A1523, "有一言而可以終身行之者乎？"), P(A1523, "其恕乎！己所不欲，勿施於人。"),
               note="「其恕乎」帶推度語氣（Legge 譯為反問 Is not reciprocity such a word?）。")),
          scope=("子貢（問者）；規範措辭泛指行為者，未限定身分；行為的對象是「人」（他人）", "終身",
                 S("interpretive", "primary_text", P(A1523, "子貢問曰"), P(A1523, "勿施於人"), P(A1523, "可以終身行之"),
                   note="「終身」是原文明說的；「適用於任何人」是由措辭未限定身分推出的。")),
          alts=["clm.an1523.b"], cands=["c1", "c2"], rel="merged",
          notes="合併候選 c1（禁止規範）與 c2（恕為終身之德）：原文把兩者當成同一回答。候選 c1 裡的朱熹注理由移到 clm.an1523.b。" + AUDIT + "保留「其恕乎」的推度語氣；適用範圍拆開明說與推論。"),
    claim("clm.an1523.b", [A1523], "confucianism", "virtue_or_character", "朱熹／尹氏：推己及物；求仁之方",
          el("朱熹以「推己及物，其施不窮」解此章，所以可以終身奉行；尹氏說孔子這是告訴子貢「求仁之方」。",
             S("interpretive", "tradition_commentary", I("int.an1523.zhuxi", "推己及物，其施不窮，故可以終身行之。"),
               I("int.an1523.yinshi", "孔子告以求仁之方也。"),
               note="朱注沒有寫成「恕者，推己及物」的定義句；說它是在解「恕」，是依注文緊接「其恕乎」的位置推得。")),
          js=[J("appeal_to_authority", "尹氏：推到極處，連聖人的無我也不出乎此。",
                S("interpretive", "tradition_commentary", C(A1523, "推而極之，雖聖人之無我，不出乎此。")))],
          asm=[A("other", "仁是可以循方法去求的（尹氏「求仁之方」）；原文本章沒有提到仁。",
                 S("interpretive", "tradition_commentary", I("int.an1523.yinshi", "孔子告以求仁之方也。")))],
          istatus="reasonable_interpretation", reading=R(["int.an1523.zhuxi", "int.an1523.yinshi"], ZX, "朱熹（含所引尹氏）"),
          alts=["clm.an1523.a"], cands=["c3"], rel="edited",
          notes="候選 c3（尹氏）加上候選 c1 中原本放錯層的朱熹理由。" + AUDIT + "朱熹與尹氏的話分開標示；刪去「最高境界」。"),
]

# ================================================================= MENCIUS
M26, M417, M426, M610 = "mencius.2A.06", "mencius.4A.17", "mencius.4A.26", "mencius.6A.10"
mencius = [
    claim("clm.m2a6.a", [M26], "confucianism", "ideal_or_exhortation", "擴充四端",
          el("凡是自身有四端的人，知道把它們全都擴而充之，就會像火剛燃起、泉剛湧出。",
             S("interpretive", "primary_text", P(M26, "凡有四端於我者，知皆擴而充之矣，若火之始然，泉之始達。"),
               T(M26, "let them know to give them all their development and completion"),
               note="原句句末「矣」是陳述語氣，也可讀成條件句（知擴充，則若火始然）。「應當擴充」的勸勉語氣來自 Legge 的祈使譯法、朱注「學者於此，反求默識而擴充之」，以及下文的後果句。")),
          js=[J("thought_experiment", "孺子將入於井：人人都會生出怵惕惻隱之心，而且不是為了結交孩子的父母、博取鄉黨朋友的稱譽，也不是因為厭惡那個「聲」——所以說人人都有不忍人之心。",
                S("explicit", "primary_text", P(M26, "今人乍見孺子將入於井，皆有怵惕惻隱之心。"),
                  P(M26, "非所以內交於孺子之父母也，非所以要譽於鄉黨朋友也，非惡其聲而然也。"),
                  P(M26, "所以謂人皆有不忍人之心者"),
                  note="「聲」，朱注訓為「名」，Legge 作 reputation（不救的惡名）；本筆保留原字。把這個例子歸為「思想實驗」是整理者的分類。")),
              J("analogy", "人有四端，如同有四肢。", S("explicit", "primary_text", P(M26, "人之有是四端也，猶其有四體也。"))),
              J("analogy", "擴充的勢頭如同剛燃起的火、剛湧出的泉。", S("explicit", "primary_text", P(M26, "若火之始然，泉之始達。"),
                note="「日新又新，將有不能自已者」的引申出自朱注，不在原文。"))],
          ks=[K("social_political", "if_followed", "能擴充四端，足以保有四海。", S("explicit", "primary_text", P(M26, "苟能充之，足以保四海"))),
              K("relational", "if_violated", "不擴充四端，連侍奉父母都做不到。", S("explicit", "primary_text", P(M26, "苟不充之，不足以事父母。"))),
              K("moral_evaluation", "if_violated", "自稱做不到的人是戕害自己；說君主做不到，是戕害君主。",
                S("explicit", "primary_text", P(M26, "有是四端而自謂不能者，自賊者也；謂其君不能者，賊其君者也。")))],
          asm=[A("anthropological", "人皆有不忍人之心。", S("explicit", "primary_text", P(M26, "人皆有不忍人之心。"))),
               A("anthropological", "沒有惻隱、羞惡、辭讓、是非之心，就不是人。", S("explicit", "primary_text", P(M26, "無惻隱之心，非人也"))),
               A("anthropological", "四心各是仁、義、禮、智的端緒。", S("explicit", "primary_text", P(M26, "惻隱之心，仁之端也")))],
          scope=("凡有四端於我者（孟子認為即所有人）", None,
                 S("explicit", "primary_text", P(M26, "凡有四端於我者"), P(M26, "人皆有不忍人之心。"))),
          alts=["clm.m2a6.b"], cands=["c1", "c2", "c4"], rel="merged",
          notes="合併候選 c1（擴充）、c2（不可自謂不能）、c4（無四心非人）。c4 被模型歸為構成性規則；整理者認為「無四心非人也」在本章的功能是論證前提，所以放進 Assumptions。" + AUDIT + "原則改為「需詮釋」並說明勸勉語氣的來源；「本有」改為原文的「皆有」；「聲」不再譯為「哭聲」；火泉比喻刪去「會自己成長」。",
          issues=["候選 c3（為政者以不忍人之心行不忍人之政）是政治理想，本輪為控制範圍未收錄。",
                  "分類分歧：「無四心非人也」——模型判為構成性規則，整理者判為人性前提。"]),
    claim("clm.m2a6.b", [M26], "confucianism", "ideal_or_exhortation", "朱熹／程子：反求默識而擴充；四端是情、仁義禮智是性",
          el("學者應在此反求、默識並擴充四端（朱熹按語）；人人都有此心，只有君子能擴充，不能者是自棄，擴充與否在自己（程子）。",
             S("interpretive", "tradition_commentary", C(M26, "學者於此，反求默識而擴充之"),
               I("int.m2a6.chengzi", "人皆有是心，惟君子為能擴而充之。不能然者，皆自棄也。然其充與不充，亦在我而已矣。"))),
          js=[J("conceptual_definition", "四端是情，仁義禮智是性；「端」是緒，從情的發用可以看見性的本然。",
                S("interpretive", "tradition_commentary", I("int.m2a6.zhuxi.qingxing", "惻隱、羞惡、辭讓、是非，情也。仁、義、禮、智，性也。"),
                  C(M26, "端，緒也。因其情之發，而性之本然可得而見"))),
              J("conceptual_definition", "擴充，就是把四端推廣出去，充滿它本然的分量。",
                S("interpretive", "tradition_commentary", C(M26, "知皆即此推廣，而充滿其本然之量")))],
          asm=[A("metaphysical", "天地以生物為心，所生之物各得天地生物之心以為心，所以人皆有不忍人之心。",
                 S("interpretive", "tradition_commentary", C(M26, "天地以生物為心，而所生之物因各得夫天地生物之心以為心，所以人皆有不忍人之心也。"))),
               A("metaphysical", "謝氏：乍見孺子入井時的怵惕之心是真心，是天理之自然；出於內交、要譽、惡其聲，就是人欲之私。",
                 S("interpretive", "tradition_commentary", I("int.m2a6.xieshi", "非思而得，非勉而中，天理之自然也。"),
                   I("int.m2a6.xieshi", "內交、要譽、惡其聲而然，即人欲之私矣。")))],
          istatus="reasonable_interpretation",
          reading=R(["int.m2a6.chengzi", "int.m2a6.zhuxi.qingxing", "int.m2a6.xieshi"], ZX, "朱熹（含所引程子、謝氏）"),
          alts=["clm.m2a6.a"], cands=["c5"], rel="edited",
          notes="候選 c5。這筆的價值在於把理學的形上學前提標在詮釋層，不混進孟子原文的主張。" + AUDIT + "原則的三層意思各補引文並標明說話者；「擴充＝性之本然完全呈現」拆成朱注實際的兩句；天地生物之心補全；謝氏補上「惡其聲」與後半句。",
          issues=["〔整理者定位〕天地生物之心、天理人欲、性情之分屬理學框架，孟子原文沒有這些概念。"]),

    claim("clm.m4a17.a", [M417], "confucianism", "action_prohibition", "男女授受不親；嫂溺援之以手（權）",
          el("男女之間授受不親，這是禮。",
             S("explicit", "primary_text", P(M417, "男女授受不親，禮也；"),
               note="朱注：「授，與也。受，取也」，即給與、接取東西時不親身直接交接；Legge 譯作不讓手相觸。原文本身只說「授受不親」。")),
          ks=[K("moral_evaluation", "if_violated", "（就例外而言）嫂溺而不救，是豺狼。",
                S("explicit", "primary_text", P(M417, "嫂溺不援，是豺狼也。")))],
          ex=[el("嫂子溺水時，用手救她；孟子稱之為「權」。",
                 S("explicit", "primary_text", P(M417, "嫂溺援之以手者，權也。")))],
          scope=("男女之間", "授受（給與、接取）時", S("explicit", "primary_text", P(M417, "男女授受不親"))),
          alts=["clm.m4a17.b"], cands=["c1", "c2"], rel="merged",
          notes="合併候選 c1（禮的一般規定）與 c2（嫂溺必援）：原文把兩者放在同一句「禮也……權也」中。c2 中「救人重於禮」的排序是模型推論（模型已誠實標示），這裡不寫成原文主張。" + AUDIT + "原則改回原文字面；「授，與也。受，取也」註明出自朱注，「手相觸」註明出自 Legge。",
          issues=["例外與一般規則的優先關係，原文只用「權」字表達，沒有說「救人重於禮」；這個排序屬於推論。"]),
    claim("clm.m4a17.b", [M417], "confucianism", "constitutive_rule", "朱熹：權而得中，是乃禮也",
          el("「權」是秤錘，稱量輕重、往來移動以取中；權衡得中，本身就是禮。",
             S("interpretive", "tradition_commentary", I("int.m4a17.zhuxi.quan", "權，稱錘也，稱物輕重而往來以取中者也。權而得中，是乃禮也。"))),
          istatus="reasonable_interpretation", reading=R(["int.m4a17.zhuxi.quan"], ZX, "朱熹"),
          alts=["clm.m4a17.a"], cands=["c2"], rel="split",
          notes="從候選 c2 的朱熹理由拆出：朱熹說「權而得中，是乃禮也」——權衡而得中即是禮，這是一條構成性的詮釋（什麼算作禮）。" + AUDIT + "刪去「更高層次的禮」；秤錘的訓釋併入原則。",
          issues=["〔整理者推論〕把這句套到嫂溺，得出「援嫂不是違禮」；朱注在這一句沒有提到嫂，是依注文位置推得。",
                  "本章後半「天下溺，援之以道」的政治論點（候選 c3、c4）本輪未收錄。"]),

    claim("clm.m4a26.a", [M426], "confucianism", "value_ranking", "不孝有三，無後為大；舜不告而娶",
          el("不孝有三種，其中以沒有後嗣最為嚴重。",
             S("explicit", "primary_text", P(M426, "不孝有三，無後為大。"))),
          ex=[el("舜沒有先稟告父母就娶妻，為的是避免無後；君子認為這等於稟告了。",
                 S("explicit", "primary_text", P(M426, "舜不告而娶，為無後也，君子以為猶告也。"), C(M426, "為無之為，去聲"),
                   note="「為無後也」讀作「為了（避免）無後」，依朱注的讀音；把舜的做法看成「娶妻應告父母」的例外，是朱注「告者禮也。不告者權也」的框架（見 clm.m4a26.c），原文沒有用「例外」或「權」字。"))],
          asm=[A("social_order", "娶妻前通常應稟告父母，所以「不告」才需要辯護。",
                 S("interpretive", "tradition_commentary", C(M426, "告者禮也。"), C(M426, "舜告焉則不得娶"),
                   note="原文只以「猶告」暗示。候選 c2 由模型推論並自標為模型推論；朱注有直接相關的話，所以改引朱注。"))],
          scope=(None, None, S("undetermined", "curator", note="原文未限定對象；「不孝」一詞隱含子女身分，這是整理者推論。")),
          alts=["clm.m4a26.b", "clm.m4a26.c"], cands=["c1", "c2"], rel="merged",
          notes="合併候選 c1、c2。原文說「三」，卻沒有列出是哪三項；列舉出自趙岐（見 clm.m4a26.b），不得寫進原文層。" + AUDIT + "例外的「為了避免」讀法與「例外」框架都註明出自朱注；前提改引朱注；適用對象清空。",
          issues=["「三」的具體內容不在原文：這是原文與詮釋層界線的典型例子。"]),
    claim("clm.m4a26.b", [M426], "confucianism", "action_prohibition", "趙岐：三不孝＝阿意曲從、不為祿仕、不娶無子",
          el("依禮，不孝有三：一、阿意曲從，使父母陷於不義；二、家貧親老而不出仕求祿；三、不娶無子，斷絕祖先祭祀。",
             S("interpretive", "tradition_commentary", I("int.m4a26.zhaoqi", "謂阿意曲從，陷親不義，一也；家貧親老，不為祿仕，二也；不娶無子，絕先祖祀，三也。"))),
          js=[J("other", "趙岐說明第三項：不娶無子，會斷絕先祖的祭祀。",
                S("interpretive", "tradition_commentary", I("int.m4a26.zhaoqi", "不娶無子，絕先祖祀"),
                  note="趙岐沒有明說「無後最重」的理由就是斷絕祭祀；兩者的因果連結是整理者的推論。"))],
          asm=[A("social_order", "後嗣負有延續祖先祭祀的責任。",
                 S("interpretive", "tradition_commentary", I("int.m4a26.zhaoqi", "絕先祖祀")))],
          istatus="reasonable_interpretation", reading=R(["int.m4a26.zhaoqi"], "ic-zhaoqi-zhangju", "趙岐（經朱熹轉引）"),
          alts=["clm.m4a26.a", "clm.m4a26.c"], cands=["c5"], rel="edited",
          notes="候選 c5。注意傳遞路徑：趙岐的話是經朱熹《集注》轉引而來，本輪沒有讀到趙岐《孟子章句》原本。" + AUDIT + "刪去「無後最重是因為斷絕祭祀」的因果說法。",
          issues=["第一項「阿意曲從，陷親不義」說明：在這條詮釋裡，盲目順從本身就是不孝——可與論語 2.5「無違」的讀法對照。"]),
    claim("clm.m4a26.c", [M426], "confucianism", "action_prohibition", "朱熹／范氏：不告是權，權非體道者不能用",
          el("稟告是禮，不稟告是權（朱熹）；常道人人可守，權只有體道者能用，而且出於不得已（范氏）。",
             S("interpretive", "tradition_commentary", I("int.m4a26.zhuxi.quan", "告者禮也。不告者權也。"),
               I("int.m4a26.fanshi", "常道人皆可守，權非體道者不能用也。蓋權出於不得已者也"))),
          js=[J("conceptual_definition", "范氏：道有正有權；正是萬世之常，權是一時之用。",
                S("interpretive", "tradition_commentary", I("int.m4a26.fanshi", "天下之道，有正有權。正者萬世之常，權者一時之用。")))],
          ks=[K("moral_evaluation", "if_violated", "范氏：若父非瞽瞍、子非大舜，而想不告而娶，就是天下的罪人。",
                S("interpretive", "tradition_commentary", I("int.m4a26.fanshi", "若父非瞽瞍，子非大舜，而欲不告而娶，則天下之罪人也。")))],
          ex=[el("范氏以舜的處境（父為瞽瞍、子為大舜）作為「不告」可以成立的情形；處境不同而想不告而娶，就不成立。",
                 S("interpretive", "tradition_commentary", I("int.m4a26.fanshi", "若父非瞽瞍，子非大舜")))],
          istatus="reasonable_interpretation", reading=R(["int.m4a26.zhuxi.quan", "int.m4a26.fanshi"], ZX, "朱熹（含所引范氏）"),
          alts=["clm.m4a26.a", "clm.m4a26.b"], cands=["c3", "c4"], rel="merged",
          notes="合併候選 c3（朱熹）與 c4（范氏，集注所引，同一社群）。〔整理者判斷〕孟子原文只記舜一事；范氏另外加上「父非瞽瞍，子非大舜」與「體道者」的限定，使這個先例幾乎不可援用。" + AUDIT + "原則補上范氏「權非體道者不能用」「出於不得已」的引文；「正／權」改標為范氏語；刪去「援引此例」「常人」「極端處境」等整理者用語。"),

    claim("clm.m6a10.a", [M610], "confucianism", "value_ranking", "舍生取義",
          el("生與義都是我想要的；兩者不能兼得時，捨生而取義。",
             S("explicit", "primary_text", P(M610, "生，亦我所欲也；義，亦我所欲也，二者不可得兼，舍生而取義者也。"),
               note="原文是第一人稱的偏好宣示，再以「人皆有之」推廣（見前提與適用範圍）。")),
          js=[J("analogy", "魚與熊掌：兩者不可兼得時，捨魚取熊掌。",
                S("explicit", "primary_text", P(M610, "魚，我所欲也；熊掌，亦我所欲也，二者不可得兼，舍魚而取熊掌者也。"))),
              J("thought_experiment", "反事實：若人最想要的莫過於生，就會用盡一切求生的手段；但人確有不用的手段，可見有比生更想要的東西。",
                S("explicit", "primary_text", P(M610, "如使人之所欲莫甚於生，則凡可以得生者，何不用也？"),
                  P(M610, "由是則生而有不用也"))),
              J("exemplar", "一簞食、一豆羹，得之則生、不得則死；但被呼喝著給，路人不受；被踐踏著給，乞丐也不屑。",
                S("explicit", "primary_text", P(M610, "一簞食，一豆羹，得之則生，弗得則死。"),
                  P(M610, "嘑爾而與之，行道之人弗受；蹴爾而與之，乞人不屑也。"),
                  note="朱注說這是「猶惡無禮」；「無禮」是朱注的概括，原文只描述呼喝、踐踏的給法。"))],
          ks=[K("character", "if_violated", "為了宮室之美、妻妾之奉、讓所認識的窮乏者得到我的接濟，就不分辨禮義而接受萬鐘，這叫做「失其本心」。",
                S("explicit", "primary_text", P(M610, "萬鐘則不辨禮義而受之。"), P(M610, "今為宮室之美為之"),
                  P(M610, "今為妻妾之奉為之"), P(M610, "今為所識窮乏者得我而為之"), P(M610, "此之謂失其本心。"),
                  note="朱注把「所識窮乏者得我」解為「感我之惠」（受惠者的感恩）；本筆依原文字面。"))],
          asm=[A("anthropological", "「所欲有甚於生」之心人人皆有，賢者只是能不喪失。",
                 S("explicit", "primary_text", P(M610, "非獨賢者有是心也，人皆有之，賢者能勿喪耳。"))),
               A("metaphysical", "朱熹注：此心是「秉彝義理之良心」。",
                 S("interpretive", "tradition_commentary", I("int.m6a10.zhuxi.liangxin", "乃秉彝義理之良心")))],
          scope=("原文以第一人稱「我」宣示，再以「人皆有之」推廣到所有人", "生與義不可兼得時",
                 S("interpretive", "primary_text", P(M610, "非獨賢者有是心也，人皆有之"), P(M610, "二者不可得兼"),
                   note="「人皆有之」說的是人人都有此心（描述）；「人人都應如此行」是由此推出的。")),
          cands=["c1", "c2", "c3"], rel="merged",
          notes="合併候選 c1（舍生取義）、c2（不受無禮義之萬鐘）、c3（本心）。c2 的「不受萬鐘」在原文中是同一論證的延伸，改寫成本筆的「宣稱後果」。" + AUDIT + "刪去「感恩」與「無禮」兩處朱注用語；補上「得之則生，弗得則死」；後果補齊引文；適用範圍分開描述與推論；刪去「理學」定性。"),
]

# ================================================================= MATTHEW
MT510, MT538, MT543, MT601, MT712 = "matthew.05.10-12", "matthew.05.38-42", "matthew.05.43-48", "matthew.06.01-04", "matthew.07.12"
NONRES = ["clm.mt0538.augustine", "clm.mt0538.aquinas", "clm.mt0538.ccc", "clm.mt0538.luther",
          "clm.mt0538.mennonite", "clm.mt0538.tolstoy"]
YOU = "受話者「你們」（第二人稱；本段沒有界定其身分）"
GREEK = "（引文以 SBLGNT 希臘文為原文層證據；中文是整理者依希臘文的翻譯，WEB 英譯只作輔助。）"
AXES = ("本段的詮釋爭點至少有三條：(1) 是約束所有人的誡命，還是勸勉／給完全者的勸諭；(2) 要求的是內心態度，還是外在行為；"
        "(3) 只限私人關係，還是也包括公職、正當防衛與戰爭。各讀法見「同一段文字的其他讀法」。")


def alts_except(me):
    return [x for x in ["clm.mt0538.a"] + NONRES if x != me]


matthew = [
    claim("clm.mt0510.a", [MT510], "christianity", "ideal_or_exhortation", "為義受逼迫的人有福，要歡喜",
          el("為義受逼迫的人有福；你們因「我」的緣故被人辱罵、逼迫、捏造各樣壞話攻擊時，也是有福的；要歡喜快樂。",
             S("explicit", "primary_text", P(MT510, "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης"),
               P(MT510, "μακάριοί ἐστε ὅταν ὀνειδίσωσιν ὑμᾶς καὶ διώξωσιν καὶ εἴπωσιν πᾶν πονηρὸν καθ’ ὑμῶν ψευδόμενοι ἕνεκεν ἐμοῦ."),
               P(MT510, "χαίρετε καὶ ἀγαλλιᾶσθε"),
               note="第 10 節「為義」與第 11 節「為我」是兩個並列的條件，經文沒有說兩者是否同一群人。「我」在本段沒有點名，依福音書上下文是耶穌。" + GREEK)),
          js=[J("exemplar", "先前的先知也是這樣被逼迫。",
                S("interpretive", "primary_text", P(MT510, "οὕτως γὰρ ἐδίωξαν τοὺς προφήτας τοὺς πρὸ ὑμῶν."),
                  note="這句話本身是明文；但 γάρ 支持的是「要歡喜」、「賞賜是大的」（你們與先知同列），還是只說明逼迫並不稀奇，經文沒有說。"))],
          ks=[K("supernatural_status", "unspecified", "天國是他們的。",
                S("explicit", "primary_text", P(MT510, "ὅτι αὐτῶν ἐστιν ἡ βασιλεία τῶν οὐρανῶν."),
                  note="用 ὅτι 說明「為何有福」；ἐστιν 是現在式，「天國是他們的」是福的內容還是將來的賞報，經文沒有決定（本輪候選 c1 已指出）。")),
              K("supernatural_reward", "unspecified", "你們在天上的賞賜是大的。",
                S("explicit", "primary_text", P(MT510, "ὅτι ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς"),
                  note="用 ὅτι 引出「要歡喜」的理由；賞賜繫於受逼迫的處境，不是繫於「遵行歡喜的命令」，所以方向標為未指定。"))],
          asm=[A("theological", "經文預設有天國與天上的賞賜。",
                 S("interpretive", "curator", P(MT510, "ἡ βασιλεία τῶν οὐρανῶν"), P(MT510, "ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς"),
                   note="經文直接斷言天國與賞賜，把它們列為「前提」是整理者的重建。"))],
          scope=("第 10 節：為義受逼迫的人；第 11–12 節：" + YOU,
                 "被人辱罵、逼迫、虛謊地說各樣壞話時；第 10 節限定「為義」，第 11 節限定「為我的緣故」",
                 S("explicit", "primary_text", P(MT510, "ἕνεκεν δικαιοσύνης"), P(MT510, "ψευδόμενοι ἕνεκεν ἐμοῦ"),
                   T(MT510, "falsely, for my sake"))),
          cands=["c1", "c2", "c3"], rel="merged",
          notes="合併三筆候選：同一段八福的延伸，分成三筆會讓規範、理由、後果散在不同紀錄。" + AUDIT + "原文層證據改引希臘文；把兩個後果分開並標為方向未指定；補上「虛謊地」「為義／為我」的條件；「耶穌」改為「我」並加註；理由的推論關係改標需詮釋；前提改標整理者分析。"),

    claim("clm.mt0538.a", [MT538], "christianity", "other", "不要與惡者作對；轉過另一邊臉（經文層）",
          el("不要抵抗惡者；有人打你的右臉，連另一邊也轉給他；有人想告你、要拿你的裡衣，連外衣也讓給他；有人強迫你走一里，就陪他走二里；求你的就給他，想向你借貸的不要拒絕。",
             S("explicit", "primary_text", P(MT538, "μὴ ἀντιστῆναι τῷ πονηρῷ"),
               P(MT538, "ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην"),
               P(MT538, "τῷ θέλοντί σοι κριθῆναι καὶ τὸν χιτῶνά σου λαβεῖν, ἄφες αὐτῷ καὶ τὸ ἱμάτιον"),
               P(MT538, "ὅστις σε ἀγγαρεύσει μίλιον ἕν, ὕπαγε μετ’ αὐτοῦ δύο"),
               P(MT538, "τῷ αἰτοῦντί σε δός, καὶ τὸν θέλοντα ἀπὸ σοῦ δανίσασθαι μὴ ἀποστραφῇς"),
               note="χιτών 是裡衣、ἱμάτιον 是外衣（WEB 作 coat／cloak）；κριθῆναι 是打官司。τῷ πονηρῷ 譯作「惡者」是一種選擇，見已知問題。" + GREEK)),
          js=[J("appeal_to_authority", "以「你們聽過有話說……但我告訴你們」的對照句式，回應「以眼還眼」的舊說；經文沒有另給理由。",
                S("interpretive", "curator", P(MT538, "Ἠκούσατε ὅτι ἐρρέθη· Ὀφθαλμὸν ἀντὶ ὀφθαλμοῦ καὶ ὀδόντα ἀντὶ ὀδόντος."),
                  P(MT538, "ἐγὼ δὲ λέγω ὑμῖν"),
                  note="對照句式是明文；把它歸為「訴諸說話者的權威」是整理者的分類，經文沒有說「因為我有權柄」。"))],
          scope=(YOU, "被打、被告、被強徵、被求、被借時",
                 S("interpretive", "primary_text", P(MT538, "ἐγὼ δὲ λέγω ὑμῖν"), P(MT538, "ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα"),
                   note="這些例子是「規則」還是「說明原則的修辭例示」，經文沒有決定。" + AXES)),
          istatus="contested", alts=NONRES, cands=["c1", "c2"], rel="merged",
          notes="合併候選 c1（不抵抗）與 c2（讓步多給）。" + AUDIT + "類型改為「其他」：第 39–42 節語法上全是命令式，但它是約束所有人的誡命還是勸勉，正是各詮釋社群的爭點，經文層不替它定案（先前標為理想／勸勉，已經站在其中一方）。原則補齊第 40–42 節並引希臘文；分清裡衣／外衣、補上「告你」；受話者改為「你們」，不再寫「門徒」（那是 CCC 2262 的說法）；理由的分類改標整理者分析。",
          issues=["τῷ πονηρῷ 是與格，可讀作陽性（惡人；WEB 作 him who is evil）或中性（惡）；本筆的「惡者」只是其中一種譯法。",
                  "語法上第 39–42 節都是命令式（στρέψον、ἄφες、ὕπαγε、δός、μὴ ἀποστραφῇς）；deontic 類型留給詮釋層。"]),
    claim("clm.mt0538.augustine", [MT538], "christianity", "virtue_or_character", "奧古斯丁：這些誡命主要關乎內心的態度",
          el("這些誡命與其說關乎人前的外在行為，不如說關乎內心的態度；《駁福斯德》更說，這裡要求的不是身體的行動，而是內在的心態。",
             S("interpretive", "tradition_commentary",
               I("int.mt0538.augustine.letter138", "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men"),
               I("int.mt0538.augustine.faustum", "what is here required is not a bodily action, but an inward disposition"),
               note="兩處語氣強弱不同：書信 138 是比較（rather … than），《駁福斯德》是二選一的否定（not … but）。")),
          istatus="contested", reading=R(["int.mt0538.augustine.letter138", "int.mt0538.augustine.faustum"], "ic-augustinian", "奧古斯丁"),
          alts=alts_except("clm.mt0538.augustine"), cands=["c3"], rel="split",
          notes="候選 c3 合併了奧古斯丁與阿奎那；兩者屬不同詮釋社群，拆成兩筆。" + AUDIT + "刪去「（忍耐與善意）」；標題改為比較語氣；分別標出兩處引文的語氣。",
          issues=[AXES, "摘錄中的 these precepts／what is here required 指的是本段經文，依據是詮釋紀錄所記的出處位置；摘錄本身沒有寫出經節。"]),
    claim("clm.mt0538.aquinas", [MT538], "christianity", "virtue_or_character", "阿奎那：心志上常備遵行；為公共善有時須另行行動",
          el("這類誡命應當隨時存於心志的預備中：準備好遵行，必要時不抵抗、不自衛。",
             S("interpretive", "tradition_commentary",
               I("int.mt0538.aquinas", "should always be borne in readiness of mind, so that we be ready to obey them, and, if necessary, to refrain from resistance or self-defense"),
               note="引文的主詞在摘錄之前；依出處（《神學大全》論戰爭一節）指的是 5:39 這類誡命，摘錄本身沒有寫出。")),
          ex=[el("為了公共善，或為了交戰對象的益處，有時必須採取不同的行動。",
                 S("interpretive", "tradition_commentary",
                   I("int.mt0538.aquinas", "Nevertheless it is necessary sometimes for a man to act otherwise for the common good, or for the good of those with whom he is fighting.")))],
          scope=(None, "心志上常備；外在行動可依公共善調整",
                 S("interpretive", "tradition_commentary", I("int.mt0538.aquinas", "should always be borne in readiness of mind"))),
          istatus="contested", reading=R(["int.mt0538.aquinas"], "ic-thomist", "阿奎那"),
          alts=alts_except("clm.mt0538.aquinas"), cands=["c3"], rel="split",
          notes="由候選 c3 拆出。" + AUDIT + "詮釋紀錄改存經即時核對的完整句子，例外因此有了引文支持（先前只有前半句）；原則不再重複例外內容。",
          issues=[AXES, "類型標為德性／態度只涵蓋原則；例外談的是行動的許可，單一類型無法同時表達。"]),
    claim("clm.mt0538.ccc", [MT538], "christianity", "ideal_or_exhortation", "天主教教理：門徒要轉臉、愛仇敵（另見正當防衛）",
          el("基督要求門徒轉過另一邊臉、愛他們的仇敵。",
             S("interpretive", "tradition_commentary", I("int.mt0538.ccc2262", "Christ asks his disciples to turn the other cheek, to love their enemies"))),
          ex=[el("對他人生命負有責任的人，正當防衛不只是權利，還可能是嚴重的義務。把這一條看成轉臉要求的限定或例外，是整理者把 CCC 2262 與 2265 連起來的推論。",
                 S("interpretive", "curator", I("int.mt0538.ccc2265", "Legitimate defense can be not only a right but a grave duty for someone responsible for another's life"),
                   note="兩段摘錄各自獨立；摘錄本身沒有說 2265 是在限定 5:39。"))],
          scope=("基督的門徒（CCC 2262 的說法）；正當防衛的義務主體是「對他人生命負有責任者」（CCC 2265）", None,
                 S("interpretive", "tradition_commentary", I("int.mt0538.ccc2262", "Christ asks his disciples"),
                   I("int.mt0538.ccc2265", "for someone responsible for another's life"))),
          istatus="contested", reading=R(["int.mt0538.ccc2262", "int.mt0538.ccc2265"], "ic-catholic-magisterium", "天主教訓導權"),
          alts=alts_except("clm.mt0538.ccc"), cands=["c4"], rel="edited",
          notes="候選 c4 被模型歸為 other；改為理想／勸勉。" + AUDIT + "原則只保留 CCC 2262；正當防衛移到例外並改標整理者分析；適用範圍填入兩段教理各自說明的對象。",
          issues=[AXES, "「愛仇敵」屬 5:43–48；CCC 2262 把它和轉臉並列，所以出現在這裡。",
                  "例外部分是義務語言（grave duty），和原則的勸勉類型不同。"]),
    claim("clm.mt0538.luther", [MT538], "christianity", "other", "路德：兩類人、兩種法",
          el("亞當的子孫分為兩類——在基督之下屬上帝國的人，與在政權之下屬世界國的人；這兩類人有兩種法。",
             S("interpretive", "tradition_commentary",
               I("int.mt0538.luther", "the two classes of Adam's children-the one in God's kingdom under Christ and the other in the kingdom of the world under governing authority, as was said above-have two kinds of law"))),
          scope=(None, None, S("undetermined", "curator", note="這段話和 5:38–42「不抵抗」的關係——不抵抗屬於哪一種法、適用於誰——所附摘錄沒有說明，需要更長的原文才能確定。")),
          istatus="undeterminable", reading=R(["int.mt0538.luther"], "ic-luther-two-kingdoms", "路德"),
          alts=alts_except("clm.mt0538.luther"), cands=["c5"], rel="edited",
          notes="候選 c5 誠實地判為「摘錄太短、無法確定」；整理者同意，不用研究筆記的轉述補上內容。" + AUDIT + "原則改引完整句子並標為需詮釋（路德確實這樣說）；無法判定的部分（與本段經文的關係）移到適用範圍；修正主詞（是兩類人有兩種法，不是兩個國度）。",
          issues=[AXES, "路德文中提到的「給完全者的勸諭」讀法（int.mt0538.luther.counsels）沒有建立為主張：本摘錄只有一句；依 notes/05a，這是路德轉述並批評的對方讀法，但本輪沒有找到持此說者的一手文獻。"]),
    claim("clm.mt0538.mennonite", [MT538], "christianity", "action_prohibition", "門諾會：即使面對暴力與戰爭也不抵抗",
          el("跟隨基督走和平之路：行公義、促成和好，即使面對暴力與戰爭也實踐不抵抗。",
             S("interpretive", "tradition_commentary", I("int.mt0538.mennonite", "we follow Christ in the way of peace, doing justice, bringing reconciliation, and practicing nonresistance even in the face of violence and warfare"))),
          scope=("信綱中的「我們」（認信此信綱者）", "包括暴力與戰爭的情境",
                 S("interpretive", "tradition_commentary", I("int.mt0538.mennonite", "we follow Christ"),
                   I("int.mt0538.mennonite", "even in the face of violence and warfare"))),
          istatus="contested", reading=R(["int.mt0538.mennonite"], "ic-mennonite-church-usa", "美國門諾會（1995）"),
          alts=alts_except("clm.mt0538.mennonite"), cands=["c7"], rel="split",
          notes="候選 c7 合併了門諾會與托爾斯泰；前者是教會的正式信綱，後者是個人的讀法，拆成兩筆。Schleitheim 信條（候選 c8）本輪未另立主張。" + AUDIT + "詮釋紀錄改存完整子句，「跟隨基督走和平之路」因此有了引文；受話者改為信綱的「我們」。",
          issues=[AXES, "「美國門諾會（1995）」的年份與文獻名來自登錄表與來源網址（信綱第 22 條），不在摘錄文字中。",
                  "引文是正面的「實踐不抵抗」；歸為行為禁止是整理者的轉寫。",
                  "摘錄沒有引出 5:38–42；把它當成本段經文的詮釋，依據的是信綱該條的主題，摘錄本身沒有寫出經節。"]),
    claim("clm.mt0538.tolstoy", [MT538], "christianity", "action_prohibition", "托爾斯泰：耶穌的話照字面理解，不多也不少",
          el("耶穌的意思不多也不少，就是祂所說的。",
             S("interpretive", "tradition_commentary", I("int.mt0538.tolstoy", "Jesus meant neither more nor less than what he said"))),
          istatus="contested", reading=R(["int.mt0538.tolstoy"], "ic-tolstoyan", "托爾斯泰"),
          alts=alts_except("clm.mt0538.tolstoy"), cands=["c7"], rel="split",
          notes="由候選 c7 拆出。" + AUDIT + "原則只保留托爾斯泰的詮釋原則，經文內容（不抵抗）不再混入；標題由「照做」改為「照字面理解」。",
          issues=[AXES, "〔整理者推論〕把這個原則套到第 39 節（μὴ ἀντιστῆναι τῷ πονηρῷ），結論是照字面不抵抗；摘錄本身沒有引出經文，也沒有說他取「惡人」還是「惡」的讀法。",
                  "類型標為行為禁止，是依上述推論；摘錄本身是一條詮釋原則。"]),

    claim("clm.mt0543.a", [MT543], "christianity", "action_obligation", "要愛仇敵，為逼迫你們的人禱告",
          el("要愛你們的仇敵，為逼迫你們的人禱告。",
             S("explicit", "primary_text", P(MT543, "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς"),
               T(MT543, "love your enemies"),
               note="WEB 第 44 節另有 bless those who curse you, do good to those who hate you, mistreat you，SBLGNT 沒有，屬抄本異文，本筆不收。" + GREEK)),
          js=[J("imitation_of_god", "天父使日頭照惡人也照好人，降雨給義人也給不義的人。",
                S("interpretive", "primary_text", P(MT543, "ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους."),
                  note="ὅτι 句直接說明的是「成為天父的兒子」；歸為「效法神」要連到第 48 節「如同你們的天父」才明確。")),
              J("rhetorical_question", "若只愛愛你們的人，有什麼賞賜？稅吏不也這樣做嗎？",
                S("explicit", "primary_text", P(MT543, "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε; οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν;"))),
              J("rhetorical_question", "若只問候你們的弟兄，比別人多做了什麼？外邦人不也這樣做嗎？",
                S("explicit", "primary_text", P(MT543, "καὶ ἐὰν ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον, τί περισσὸν ποιεῖτε; οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν;"),
                  note="WEB 第 47 節作 friends／tax collectors，和希臘文 ἀδελφοὺς（弟兄）／ἐθνικοὶ（外邦人）不同。"))],
          ks=[K("supernatural_status", "if_followed", "（愛仇敵、為逼迫者禱告）為了／以致於成為你們天上之父的兒子。",
                S("interpretive", "primary_text", P(MT543, "ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς"),
                  note="ὅπως 子句是目的還是結果，經文沒有決定（本輪候選 c1 已指出）；γένησθε 是「成為」；υἱοί 是「兒子」，WEB 作 children。"))],
          asm=[A("theological", "神是受話者「在天上的父」，並且不分善惡地使日頭出來、降雨。",
                 S("explicit", "primary_text", P(MT543, "τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς"), P(MT543, "βρέχει ἐπὶ δικαίους καὶ ἀδίκους")))],
          scope=(YOU, None, S("explicit", "primary_text", P(MT543, "ἐγὼ δὲ λέγω ὑμῖν"))),
          cands=["c1", "c2"], rel="merged",
          notes="合併候選 c1 與 c2（不要只做互惠之事）：c2 是 c1 的論證部分，改為本筆的理由。" + AUDIT + "原則只收希臘文有的兩項；補上第 47 節的平行反問；後果改為不預設目的／結果；前提刪去「信徒」與「施恩」；受話者改為「你們」。",
          issues=["第 48 節（要完全）另立為 clm.mt0548.a；兩筆屬同一段論證。"]),
    claim("clm.mt0548.a", [MT543], "christianity", "ideal_or_exhortation", "你們要完全，像天父完全一樣",
          el("你們要完全（或：你們將會完全），如同你們天上的父是完全的。",
             S("contested", "primary_text", P(MT543, "Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν."),
               T(MT543, "Therefore you shall be perfect, just as your Father in heaven is perfect."),
               note="Ἔσεσθε 是未來式直陳語氣，可讀成命令（你們要），也可讀成應許或預言（你們將會）；英譯 shall be 同樣兩可。")),
          js=[J("imitation_of_god", "完全的標準是天父自己（「如同你們天上的父」）。",
                S("explicit", "primary_text", P(MT543, "ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν"))),
              J("other", "第 48 節以 οὖν（所以）承接上文：第 45 節天父不分善惡施予日頭和雨，第 46–47 節只愛愛你們的人、只問候弟兄，與稅吏、外邦人無異。",
                S("interpretive", "primary_text", P(MT543, "Ἔσεσθε οὖν"), P(MT543, "ἐπὶ πονηροὺς καὶ ἀγαθοὺς"), P(MT543, "τί περισσὸν ποιεῖτε"),
                  note="照這個語境，「完全」可以讀成把愛擴及仇敵，也就是限定在愛這方面的完全；也可以讀成一般性的完全。"))],
          asm=[A("theological", "天父是完全的。", S("explicit", "primary_text", P(MT543, "ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν")))],
          scope=(YOU + "，即第 43–44 節「我告訴你們」的聽者", None,
                 S("explicit", "primary_text", P(MT543, "Ἔσεσθε οὖν ὑμεῖς"), P(MT543, "ἐγὼ δὲ λέγω ὑμῖν"))),
          istatus="contested", cands=["c3"], rel="edited",
          notes="候選 c3。" + AUDIT + "改引希臘文；標出 Ἔσεσθε 的語氣兩可；理由補上第 46–47 節的語境；前提刪去重複的「可作效法的標準」；受話者改為「你們」。",
          issues=["爭議點：(1) Ἔσεσθε 是命令還是應許；(2) τέλειος 是限於愛的面向，還是一般性的完全。本輪沒有收錄相關的傳統詮釋。"]),
    claim("clm.mt0601.a", [MT601], "christianity", "action_prohibition", "行義不要為了給人看；施捨要在暗中",
          el("要小心，不要為了讓人看見而在人前行你們的義；施捨時不要在自己面前吹號張揚，要在暗中，連左手也不讓知道右手所做的。",
             S("explicit", "primary_text", P(MT601, "Προσέχετε δὲ τὴν δικαιοσύνην ὑμῶν μὴ ποιεῖν ἔμπροσθεν τῶν ἀνθρώπων πρὸς τὸ θεαθῆναι αὐτοῖς"),
               P(MT601, "μὴ σαλπίσῃς ἔμπροσθέν σου"), P(MT601, "μὴ γνώτω ἡ ἀριστερά σου τί ποιεῖ ἡ δεξιά σου"),
               P(MT601, "ὅπως ᾖ σου ἡ ἐλεημοσύνη ἐν τῷ κρυπτῷ"),
               note="第 1 節是總綱，對象是「義」（δικαιοσύνη）；第 2–4 節把它套到施捨（ἐλεημοσύνη）。" + GREEK)),
          js=[J("exemplar", "反面榜樣：假冒為善的人在會堂和街上這樣做，為要得人的榮耀。",
                S("explicit", "primary_text", P(MT601, "ὥσπερ οἱ ὑποκριταὶ ποιοῦσιν ἐν ταῖς συναγωγαῖς καὶ ἐν ταῖς ῥύμαις, ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων")))],
          ks=[K("supernatural_reward", "if_violated", "若為給人看而行，就不能從天父那裡得賞賜。",
                S("explicit", "primary_text", P(MT601, "μισθὸν οὐκ ἔχετε παρὰ τῷ πατρὶ ὑμῶν τῷ ἐν τοῖς οὐρανοῖς"))),
              K("other", "if_violated", "張揚的假冒為善者「已經得了他們的賞賜」——依上文，就是得人的榮耀。",
                S("interpretive", "primary_text", P(MT601, "ἀπέχουσιν τὸν μισθὸν αὐτῶν"), P(MT601, "ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων"),
                  note="經文沒有說這份賞賜是什麼；說它是人的榮耀，是依同節的 ὅπως 子句推得。")),
              K("supernatural_reward", "if_followed", "在暗中察看的父必回報你。",
                S("explicit", "primary_text", P(MT601, "ὁ πατήρ σου ὁ βλέπων ἐν τῷ κρυπτῷ ἀποδώσει σοι"),
                  note="WEB 作 will reward you openly；SBLGNT 沒有「公開地」（ἐν τῷ φανερῷ）。"))],
          asm=[A("theological", "天父看見隱密中的事，並且是賞賜的來源。",
                 S("explicit", "primary_text", P(MT601, "ὁ βλέπων ἐν τῷ κρυπτῷ"), P(MT601, "μισθὸν οὐκ ἔχετε παρὰ τῷ πατρὶ ὑμῶν")))],
          scope=(YOU, "行義時；第 2–4 節特指施捨時",
                 S("explicit", "primary_text", P(MT601, "Προσέχετε δὲ τὴν δικαιοσύνην ὑμῶν"), P(MT601, "Ὅταν οὖν ποιῇς ἐλεημοσύνην"))),
          cands=["c1", "c2", "c3"], rel="merged",
          notes="合併三筆候選（同一個規範的三個部分）。" + AUDIT + "改引希臘文；分清第 1 節的「義」與第 2–4 節的「施捨」；「已得賞賜」另立為人間報償，不再標為超自然賞賜；前提補上賞賜來源的引文；受話者改為「你們」。",
          issues=["譯本與原文底本不同：WEB 第 1 節作 charitable giving（SBLGNT 作 δικαιοσύνην，義），第 4 節多出 openly（SBLGNT 無）。這些差異可能反映不同的抄本底本；本輪沒有核對抄本證據。"]),
    claim("clm.mt0712.a", [MT712], "christianity", "action_obligation", "金律：你們願意人怎樣待你們，也要怎樣待人",
          el("凡你們希望別人怎樣對待你們，你們也要照樣對待他們。",
             S("explicit", "primary_text", P(MT712, "Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς"),
               T(MT712, "whatever you desire for men to do to you, you shall also do to them"), note=GREEK)),
          js=[J("other", "因為這就是律法和先知。",
                S("explicit", "primary_text", P(MT712, "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται"),
                  note="γάρ 讓這句成為理由。它可以讀成訴諸經典權威，也可以讀成「這條原則等同或總結律法與先知」；分類由整理者保留未定。"))],
          scope=(YOU + "；對待的對象是「人」", None,
                 S("explicit", "primary_text", P(MT712, "ὅσα ἐὰν θέλητε"), P(MT712, "οἱ ἄνθρωποι"))),
          cands=["c1"], rel="edited",
          notes="候選 c1。" + AUDIT + "原文證據補上命令主句 οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς；理由刪去「概括」並改為未定分類；受話者改為「你們」。",
          issues=["句首 οὖν（所以）表示承接前文；本段只收 7:12，承接的內容沒有收錄。"]),
]


ROUND3 = ROOT / "curation" / "round3"


def apply_round3(claims: list[dict]) -> list[dict]:
    """Round 3 (after the re-check): an accepted revision in curation/round3/claims/<id>.json
    replaces the claim built above. Locked fields always come from this script."""
    accepted = json.loads((ROUND3 / "accepted.json").read_text(encoding="utf-8")) \
        if (ROUND3 / "accepted.json").exists() else {}
    out = []
    for c in claims:
        rec = accepted.get(c["id"])
        path = ROUND3 / "claims" / f"{c['id']}.json"
        if not rec or not path.exists():
            out.append(c)
            continue
        new = {k: v for k, v in json.loads(path.read_text(encoding="utf-8")).items() if not k.startswith("_")}
        for k in ("id", "segment_ids", "tradition", "alternatives"):
            new[k] = c[k]
        new["provenance"] = json.loads(json.dumps(c["provenance"]))
        new["provenance"]["curation"]["notes_zh"] += " 第三輪（再複核後）修訂：" + rec["resolution_zh"]
        out.append(new)
    return out


def main():
    out = {"analects": apply_round3(analects), "mencius": apply_round3(mencius), "matthew": apply_round3(matthew)}
    for work, claims in out.items():
        dump_json({"note": f"Curated claims ({work}). Generated by curation/build_claims.py from run {RUN}; "
                           "review status: AI-agent reviewed, NOT human reviewed.", "claims": claims},
                  ROOT / "data" / "claims" / f"{work}.json")
    print({k: len(v) for k, v in out.items()}, "total", sum(len(v) for v in out.values()))


if __name__ == "__main__":
    main()

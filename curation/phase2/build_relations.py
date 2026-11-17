"""Phase 2 re-assessment of every comparison under relation model v2.

Inputs, in order of weight:
  1. the definitions in docs/relation-taxonomy.md (applied literally);
  2. the claims and source texts;
  3. blind dimension-by-dimension assessments (curation/phase2/blind/, two
     assessors per pair, Claude Opus 5.5 + Claude Sonnet 5.5) — used as
     arguments to weigh, NOT as votes;
  4. the phase-1 history (kept verbatim in `history`).

The v1 file is read from git (commit bd33254) so that the history is exactly
what phase 1 published. Re-running reproduces data/relations.json.

Run:  python3 curation/phase2/build_relations.py
"""

from __future__ import annotations

import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from cekb.relations import derive_label  # noqa: E402
from cekb.util import dump_json  # noqa: E402

V1_COMMIT = "bd33254"
DATE = "2026-11-17"
BY = "agent:claude-opus-5-5"
BLIND = ROOT / "curation" / "phase2" / "blind" / "workflow_journal.jsonl"
BLIND_RUN = "wf_dd89edd8-0af"

A1523, MT712, A1436, MT543, MT538 = "analects.15.23", "matthew.07.12", "analects.14.36", "matthew.05.43-48", "matthew.05.38-42"
M610, MT510, A27, MT601, M26 = "mencius.6A.10", "matthew.05.10-12", "analects.02.07", "matthew.06.01-04", "mencius.2A.06"
A25, M426, A26 = "analects.02.05", "mencius.4A.26", "analects.02.06"


def O(seg, q, side):
    return {"segment_id": seg, "role": "original", "quote": q, "side": side}


def T(seg, q, side):
    return {"segment_id": seg, "role": "translation", "quote": q, "side": side}


def C(seg, q, side):
    return {"segment_id": seg, "role": "commentary", "quote": q, "side": side}


def I(iid, q, side):
    return {"interpretation_id": iid, "quote": q, "side": side}


def D(value, basis, *ev, status=None, alts=()):
    d = {"value": value, "basis_zh": basis}
    if status:
        d["status"] = status
    if alts:
        d["alternatives"] = [{"value": v, "basis_zh": b, "source": s} for v, b, s in alts]
    if ev:
        d["evidence"] = list(ev)
    return d


NA = lambda why: D("not_applicable", why)  # noqa: E731
BLIND_SRC = f"盲評（{BLIND_RUN}）"
V1_SRC = "第一版整理者判斷"
V1_BLIND = "第一版盲評（wf_f8587833-143）"
THEMATIC_NA = "可比性不是同一或相關問題，依模型不評估此維度。"


def item(statement, *ev, why=None):
    d = {"statement_zh": statement}
    if why:
        d["why_zh"] = why
    if ev:
        d["evidence"] = list(ev)
    return d


def diff(aspect, a, b, *ev, note=None):
    d = {"aspect": aspect, "a_zh": a, "b_zh": b}
    if ev:
        d["evidence"] = list(ev)
    if note:
        d["note_zh"] = note
    return d


def var(side, reading, effect, claim_id=None):
    d = {"side": side, "reading_zh": reading, "effect_zh": effect}
    if claim_id:
        d["claim_id"] = claim_id
    return d


def cand(label, basis, source, **dims):
    c = {"label": label, "basis_zh": basis, "source": source}
    if dims:
        c["dimensions"] = dims
    return c


# =================================================================== current
CURRENT = {}

CURRENT["rel.golden-rule"] = dict(
    shared_question_zh="決定怎樣對待別人時，能不能以「自己希望或不希望別人怎樣對待自己」作為標準？",
    dimensions=dict(
        comparability=D("same_question", "兩邊的規範原則都直接回答這個問題：A「己所不欲，勿施於人」以自己不想要的為準；B 以「你們希望人怎樣待你們」（ὅσα ἐὰν θέλητε）為準。問題在兩邊原文的字面就找得到，不必上升到更抽象的層次。",
                        O(A1523, "己所不欲，勿施於人", "a"), O(MT712, "ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι", "b"),
                        alts=[("related_question", "若把 A 讀成回答子貢「有沒有一句可以終身奉行的話」，A 的問題比 B 高一層；但「己所不欲，勿施於人」本身仍直接談怎樣待人，這個讀法較弱。", BLIND_SRC)]),
        normative_overlap=D("partial", "共同的規範內容是「以自己對被怎樣對待的意願，作為對待別人的標準」，兩邊都有原文。差異在形式與範圍：A 是禁止（勿施），只管自己不想要的；B 是要求（ποιεῖτε），只管自己希望的。",
                            alts=[("none", "嚴格照字面，A 管「不欲」的事、B 管「所欲」的事，兩組行為不相交；共同點只剩句型。依此讀法重疊為 none。", BLIND_SRC)]),
        compatibility=D("compatible", "可以檢查一個共同情境：同一個人既不把自己不想要的加給別人，又把自己希望得到的對待給別人。兩邊沒有一方否定另一方的要求。"),
        complementarity=D("undetermined", "A 有禁止、B 有要求，字面上各說了對方沒說的一半；但「正負兩種形式」算不算同一問題的不同面向，以及 B 的「希望」是否已涵蓋「希望別人不要對我做 X」，原文都沒有決定。由於重疊判為部分，這一維不影響摘要標籤。",
                          alts=[("supported", "把禁止與要求看成同一標準的兩個面向，合起來不需改寫任何一方。", BLIND_SRC),
                                ("not_supported", "兩者是同一標準的正負表述，不是處理不同面向；而且原文都沒有把自己定位為對方的補足。", BLIND_SRC)]),
        justification_relation=D("different", "A 在原文層沒有給理由（「推己及物」「求仁之方」是朱熹集注的說法）；B 以「這就是律法和先知」（γάρ）作理由。",
                                 O(MT712, "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται", "b"), I("int.an1523.zhuxi", "推己及物", "a")),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=False, notes_zh=None),
    summary=dict(label="partial_overlap", status="provisional", candidates=[
        cand("complementary", "若嚴格照字面把兩邊管的行為看成不相交（重疊 none），並承認禁止與要求是同一問題的兩個面向，摘要會變成互補。", BLIND_SRC,
             normative_overlap="none", complementarity="supported")]),
    reading=dict(
        side_questions=dict(a_zh="子貢問：有沒有一句話可以終身奉行？孔子答以「恕」，並說明為「己所不欲，勿施於人」。",
                            b_zh="應當怎樣對待別人？（句首「所以」承接前文，前文未收錄。）"),
        shared_content=[item("以自己對「別人怎樣對待我」的意願，作為對待別人的標準；對象都是泛稱的「人」。",
                             O(A1523, "己所不欲，勿施於人", "a"),
                             O(MT712, "Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς", "b"))],
        surface_similarities=[
            item("兩者常被並稱為「金律」。", why="這是後世的歸類名稱，兩邊原文都沒有這個說法，也不表示兩條規範相同。"),
            item("兩者都被抬到很高的地位：A 是「可以終身行之」的一言，B「就是律法和先知」。",
                 O(A1523, "有一言而可以終身行之者乎？", "a"), O(MT712, "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται", "b"),
                 why="A 的地位來自子貢的提問與孔子帶推度語氣的回答，B 的地位是用 γάρ 引出的理由，功能不同。"),
            item("Legge 把「恕」譯為 reciprocity（相互）。", T(A1523, "Is not reciprocity such a word?", "a"),
                 why="這是譯文層的用詞，不能據此說「恕」與 B 同義。")],
        differences=[
            diff("form", "禁止：不要把自己不想要的加給別人（勿施）。", "要求：把自己希望得到的對待給別人（ποιεῖτε，命令式）。",
                 O(A1523, "勿施於人", "a"), O(MT712, "οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς", "b")),
            diff("scope", "只管自己「不欲」的事。", "只管自己「希望」的事。",
                 note="「積極版範圍比消極版大」不成立：兩者管的是不同的行為，遵守一方不保證遵守另一方。"),
            diff("addressee", "回答子貢；規範措辭沒有點名行為者。", "第二人稱「你們」；本段沒有界定身分。",
                 O(A1523, "子貢問曰", "a"), O(MT712, "ὑμεῖς", "b")),
            diff("justification", "原文沒有給理由；朱熹以「推己及物」解釋、尹氏說這是「求仁之方」（注疏層）。", "「因為這就是律法和先知」。",
                 I("int.an1523.yinshi", "孔子告以求仁之方也。", "a"), O(MT712, "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται", "b"))],
        interpretive_variation=[
            var("b", "把「希望（θέλητε）」讀成也包括「希望別人不要對我做 X」", "B 就涵蓋了 A 的禁止；重疊仍是部分（形式不同），但「互補」的理由對 A 一方不成立。"),
            var("a", "把「其恕乎」讀成提出一個德目（恕），「己所不欲，勿施於人」只是對恕的說明", "比較的對象會從一條禁令轉為「恕」這個德性，與 B 的命令式規則形式更遠。", "clm.an1523.b"),
            var("b", "把「律法和先知」讀成總結了包括禁令在內的全部律法", "B 可能被讀成也包含 A 的禁止面，重疊向「相同」靠近；但字面仍是積極要求。")],
        cannot_claim=[
            item("兩者是同一條規範（真正等價）。", why="一禁一令，管的行為不同。"),
            item("積極版要求更高，所以比消極版更好。", why="兩邊原文沒有這種比較；而且兩者管的是不同的行為，不是範圍大小的差別。"),
            item("兩者的理由相同。", why="A 原文沒有理由；B 的理由是「律法和先知」。"),
            item("兩者有歷史影響或共同來源。", why="來源文本沒有任何這方面的證據。")]),
    rationale_zh="兩邊回答同一個問題，共享「以己之所欲／不欲為準」這個標準，所以是部分重疊；但一禁一令、管的行為不同，理由也不同（A 原文無理由，B 訴諸律法和先知）。嚴格照字面讀時，兩者管的行為不相交，這時有人會改判為互補，所以標為暫定。",
    evidence=[O(A1523, "己所不欲，勿施於人", "a"), O(MT712, "Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς", "b")],
    confidence="medium")

CURRENT["rel.injury-kindness"] = dict(
    shared_question_zh="對與自己有怨、敵視甚至逼迫自己的人，應該怎樣回應？",
    dimensions=dict(
        comparability=D("same_question", "A 回應「以德報怨，何如？」這個提問；B 回應「愛鄰人、恨仇敵」的舊說。兩邊的原則都在回答怎樣對待「怨」或「仇敵、逼迫者」。",
                        O(A1436, "或曰：「以德報怨，何如？」", "a"), O(MT543, "Ἀγαπήσεις τὸν πλησίον σου καὶ μισήσεις τὸν ἐχθρόν σου", "b"),
                        alts=[("related_question", "A 用「報」（回報）的框架，B 談的是態度（愛）與行動（禱告），沒有「報」字；較謹慎的讀法會說 B 只對 A 的情境給了答案，不是同一個問題。", BLIND_SRC)]),
        normative_overlap=D("undetermined", "A 要求「以直報怨」，原文沒有定義「直」；B 要求愛仇敵、為逼迫者禱告，本段沒有說這個愛包不包括具體的善待。要比對兩邊要求什麼，先得對齊「直」與「愛」，材料沒有提供。",
                            alts=[("none", "把「直」讀成公正的對等回應，把愛與禱告讀成不求回報的善意，兩邊要求的內容沒有交集。", BLIND_SRC),
                                  ("partial", "依朱熹把「直」讀成至公無私、且「怨有不讎」，兩邊都排除出於私意的報復；但這個共同點是整理者合成的，兩邊都沒有明說。", BLIND_SRC)]),
        compatibility=D("tension", "孔子以反問「何以報德？」回應「以德報怨」，主張對怨與對德分開回應；耶穌推翻「恨仇敵」，以天父不分善惡地施予為範，並說只愛愛你的人沒有什麼賞賜。在「愛仇敵包括以善意回應敵意」的讀法下，孔子不採的回應接近耶穌要求的回應。但不是在所有讀法下都衝突，所以是張力不是矛盾。",
                        O(A1436, "何以報德？以直報怨，以德報德。", "a"), O(MT543, "ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς", "b"),
                        alts=[("compatible", "若「直」只是公正、不報私怨（朱注「怨有不讎」），愛只是態度與禱告而不是以恩惠「回報」，同一個人可以公正處理所受的傷害，同時愛對方、為對方禱告。A 否定的是以德「報」怨，B 沒有用回報的說法。", BLIND_SRC),
                              ("undetermined", "「直」與 ἀγαπάω 的具體內容都沒有定義，可以認為無法建構可檢查的共同情境。", BLIND_SRC)]),
        complementarity=D("not_supported", "相容性不是「可以同時遵行」，互補不成立。"),
        justification_relation=D("different", "A 的理由（依朱注）是怨與德的回報要各得其平；B 的理由是效法天父對善人惡人一樣施予，以及只愛愛你的人不算什麼。",
                                 C(A1436, "怨德之報皆不得其平也", "a"), O(MT543, "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε;", "b")),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=False, notes_zh="張力的強弱取決於「直」與「愛」怎麼讀，見詮釋分歧。"),
    summary=dict(label="tension", status="provisional", candidates=[
        cand("insufficient_evidence", "若認為「直」與「愛」的內容都未定義，無法建構可檢查的共同情境，相容性只能判為無法判定。", BLIND_SRC,
             compatibility="undetermined", complementarity="undetermined")]),
    reading=dict(
        side_questions=dict(a_zh="有人提議「以德報怨」——用恩惠回報對你有怨的人，這樣好嗎？",
                            b_zh="舊說「愛你的鄰人、恨你的仇敵」；那麼對仇敵和逼迫你的人，該持什麼態度？"),
        shared_content=[],
        surface_similarities=[
            item("兩段都在回應一個先前的說法：「或曰」與「你們聽見有話說」。",
                 O(A1436, "或曰", "a"), O(MT543, "Ἠκούσατε ὅτι ἐρρέθη", "b"), why="形式相似，回應的方向卻相反。"),
            item("兩段都拿「對善待我的人怎樣回應」作對照：以德報德／愛那愛你們的人。",
                 O(A1436, "以德報德", "a"), O(MT543, "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς", "b"),
                 why="孔子把它當成應有的規範，耶穌把它當成不足以稱道的基準，評價相反。"),
            item("WEB 英譯第 44 節的 do good to those who hate you，字面很像「以德報怨」。",
                 T(MT543, "do good to those who hate you", "b"), why="SBLGNT 希臘文沒有這一句；本比較不採用。")],
        differences=[
            diff("form", "以「報」（回報）的框架回答：怨與德分開回報。", "以態度與行動回答：愛、為對方禱告；沒有「回報」的說法。",
                 O(A1436, "以直報怨", "a"), O(MT543, "προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς", "b")),
            diff("justification", "依朱注，怨與德的回報要各得其平；以德報怨會使兩者都失去公平。", "效法天父：日頭照惡人也照好人。",
                 C(A1436, "必如夫子之言，然後二者之報各得其所。", "a"), O(MT543, "ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς", "b")),
            diff("premise", "回應應依對方的作為而有區別（以德報德）。", "只對善待我的人好，與稅吏、外邦人無異；愛不應以對方的作為為條件。",
                 O(A1436, "以德報德", "a"), O(MT543, "οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν;", "b")),
            diff("worldview", "原文沒有訴諸神或來世。", "以天上的父為標準，並以「成為天父的兒子」連結。",
                 O(MT543, "ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς", "b"))],
        interpretive_variation=[
            var("a", "「直」依 Legge 讀為 justice，且含對等的回報", "張力最強。", "clm.an1436.a"),
            var("a", "「直」依朱熹讀為對所怨之人愛憎取捨一以至公無私，並且「怨有不讎」", "不必然是報復，張力減弱，可能接近相容。", "clm.an1436.b"),
            var("b", "「愛」包含具體的善待（WEB 版本有 do good to those who hate you，但 SBLGNT 沒有）", "愛仇敵接近孔子不採的「以德報怨」，張力增強。"),
            var("b", "「愛」只是態度與禱告", "較容易與「以直報怨」並行。")],
        cannot_claim=[
            item("孔子主張報復或敵視傷害自己的人。", why="原文沒有定義「直」，朱注還說「怨有不讎」。"),
            item("孔子拒絕的「以德報怨」就是耶穌命令的「愛仇敵」。", why="孔子否定的是用恩惠回報怨；SBLGNT 本段只說愛與禱告。兩者內容沒有對齊。"),
            item("兩者矛盾。", why="只在特定讀法下衝突；「直」與「愛」都有可以並存的讀法。"),
            item("兩者都主張公正無私。", why="「至公而無私」是朱熹的注，不是原文；天父普照是不分善惡的施予，與依公道分辨不同。")]),
    rationale_zh="兩邊回答同一個問題，在「愛仇敵包括以善意回應敵意」的讀法下方向相反：孔子對「以德報怨」提出反問並主張以直報怨，耶穌推翻恨仇敵、以天父不分善惡施予為範。但「直」與「愛」都沒有定義，換一組讀法可以並存，所以是依讀法而定的張力，不是矛盾，也找不到可以明說的共同規範內容。",
    evidence=[O(A1436, "何以報德？以直報怨，以德報德。", "a"), O(MT543, "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς", "b")],
    confidence="medium")

CURRENT["rel.zhi-inward"] = dict(
    shared_question_zh="（相關問題）怎樣回應冒犯自己的人：朱熹談回報要依什麼標準，奧古斯丁談這類誡命約束的是心還是行為。",
    dimensions=dict(
        comparability=D("related_question", "朱熹回答「以直報怨」的「直」是什麼；奧古斯丁回答不抵抗的誡命約束的是內心態度還是人前的行為。兩者都屬於「怎樣回應冒犯者」，後者的問題預設了前者的情境，但兩者回答的不是同一個問題。",
                        I("int.an1436.zhuxi.zhi", "所謂直也", "a"), I("int.mt0538.augustine.letter138", "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men", "b")),
        normative_overlap=D("undetermined", "奧古斯丁的摘錄只說誡命關乎「內心的態度」，沒有說這個態度的內容；無法與朱熹的「至公無私」逐項比對。",
                            alts=[("none", "朱熹談回報的公正標準，奧古斯丁談誡命約束的層次，兩者沒有共同的規範內容。", BLIND_SRC)]),
        compatibility=D("undetermined", "要檢查相容性，需要知道奧古斯丁要求的內心態度是什麼；摘錄沒有說，無法建構共同情境。",
                        alts=[("compatible", "一個人可以對所怨之人愛憎取捨一以公心，同時把不抵抗的誡命理解為約束內心；看不出互相否定。", BLIND_SRC)]),
        complementarity=D("not_supported", "相容性未確立；也找不到原文說明一方補足另一方哪一部分。「重點都在內在」是整理者的抽象。"),
        justification_relation=D("undetermined", "朱熹的理由是怨與德的回報要各得其平；奧古斯丁的摘錄沒有給理由。"),
    ),
    dependence=dict(interpretation_dependent=False, context_dependent=False, notes_zh="結論主要受限於奧古斯丁摘錄太短，而不是讀法分歧。"),
    summary=dict(label="insufficient_evidence", status="provisional", candidates=[
        cand("complementary", "第一版修訂後的判斷，也是第一版三位盲評中兩位的判斷：兩者都把重點放在內在，彼此相容。依第二版定義，「都重視內在」是整理者的抽象，互補需要的引文證據不存在，所以不採用。", V1_SRC,
             normative_overlap="none", compatibility="compatible", complementarity="supported"),
        cand("insufficient_evidence", "第二版：相關問題、相容性與重疊都無法判定。", "整理者（第二版）")]),
    reading=dict(
        side_questions=dict(a_zh="「以直報怨」的「直」是什麼意思？",
                            b_zh="「不要抵抗惡人」這類誡命，約束的是人前的行為，還是內心的態度？"),
        shared_content=[],
        surface_similarities=[
            item("兩者都可以被說成「重點在內在，不在外在的回報行為」。",
                 why="朱熹說的是回報要依公心、不依私意；奧古斯丁說的是誡命主要約束內心。這個共同點是整理者的抽象，第一版曾據此判為部分重疊，後來又改判互補，兩次都已撤回。")],
        differences=[
            diff("form", "給出一個回報的標準：對所怨之人愛憎取捨一以至公無私；對有恩者必報。", "說明誡命約束的層次：主要是內心態度，而不是人前的行為。",
                 I("int.an1436.zhuxi.zhi", "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。", "a"),
                 I("int.mt0538.augustine.faustum", "what is here required is not a bodily action, but an inward disposition", "b")),
            diff("justification", "依朱注，以德報怨出於有意之私，使怨德之報都失去公平。", "摘錄沒有給理由。",
                 C(A1436, "則見其出於有意之私，而怨德之報皆不得其平也。", "a"))],
        interpretive_variation=[],
        cannot_claim=[
            item("朱熹的「直」與奧古斯丁的「內在心態」是同一種態度。", why="奧古斯丁的摘錄沒有說內在心態的內容。"),
            item("兩者互補。", why="互補需要先確立相容，並有引文說明各自補足什麼；這兩點都沒有。"),
            item("奧古斯丁要求「忍耐與善意」。", why="這四個字是第一版整理者補寫的，摘錄中沒有，已被獨立複核指出並刪除。")]),
    rationale_zh="兩者屬於相關問題，但奧古斯丁的摘錄只說誡命關乎內心，沒有說內心應有什麼態度，所以既無法比對規範內容，也無法檢查相容性。第一版先判部分重疊、後改互補，都依賴「都重視內在」這個整理者的抽象（第一次還依賴補寫的「忍耐與善意」）。依第二版定義，結論是證據不足。補上奧古斯丁較長的原文後，值得重新評估。",
    evidence=[I("int.an1436.zhuxi.zhi", "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。", "a"),
              I("int.mt0538.augustine.letter138", "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men", "b")],
    confidence="medium")

CURRENT["rel.righteousness-over-life"] = dict(
    shared_question_zh=None,
    dimensions=dict(
        comparability=D("thematic_only", "孟子回答「生與義不可兼得時取哪一個」，是第一人稱的價值排序與主動取捨；馬太回答「為義受逼迫的人處境如何、應以什麼態度面對」，是對已受逼迫者的祝福與勸勉，沒有提到生死取捨。兩邊都沒有回答對方的問題，「為義付出代價」是整理者的抽象主題。另外，「義」與 δικαιοσύνη 是否同一概念，兩邊原文都沒有對齊。",
                        O(M610, "二者不可得兼，舍生而取義者也。", "a"), O(MT510, "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης", "b"),
                        status="contested",
                        alts=[("related_question", "馬太祝福為義受逼迫的人，隱含肯定人在付出代價時仍持守義，這預設了「義與自身安危衝突時取義」的立場，正好接上孟子的「患有所不辟」。但這個預設是從祝福推出來的，經文沒有明說。", BLIND_SRC)]),
        normative_overlap=NA(THEMATIC_NA), compatibility=NA(THEMATIC_NA),
        complementarity=NA(THEMATIC_NA), justification_relation=NA(THEMATIC_NA),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=False, notes_zh="結論取決於能不能把馬太的祝福讀成一個關於取捨的立場。"),
    summary=dict(label=None, status="contested", candidates=[
        cand("thematic_only", "依第二版定義字面套用：兩邊回答不同的問題，共同主題是整理者的抽象。第二版兩位盲評都這樣判。", "整理者（第二版）；" + BLIND_SRC),
        cand("partial_overlap", "第一版整理者的判斷：共同核心是「義的分量重於自身安全乃至生命」。要成立，須先把馬太的祝福讀成隱含「不因逼迫而放棄義」的要求。", V1_SRC,
             comparability="related_question", normative_overlap="partial", compatibility="compatible",
             complementarity="not_supported", justification_relation="different"),
        cand("complementary", "第一版三位盲評的判斷：孟子給取捨的規則，馬太給受害後的態度與福分，處理同一關切的不同面向。要成立，須先接受兩者回答相關問題，並把孟子的第一人稱宣示讀成普遍規範。", V1_BLIND,
             comparability="related_question", normative_overlap="none", compatibility="compatible",
             complementarity="supported", justification_relation="different")]),
    reading=dict(
        side_questions=dict(a_zh="生和義都是我想要的；兩者不能兼得時，取哪一個？",
                            b_zh="為義（以及為「我」）受逼迫、受辱罵的人，處境如何？該以什麼態度面對？"),
        shared_content=[],
        surface_similarities=[
            item("兩邊都出現「義」：孟子的「義」與馬太的 δικαιοσύνη（義）。",
                 O(M610, "義，亦我所欲也", "a"), O(MT510, "ἕνεκεν δικαιοσύνης", "b"),
                 why="中文都譯作「義」，但兩邊原文都沒有界定這個概念；孟子的「義」由下文的受與之道可知與羞惡有關，馬太本段沒有說明 δικαιοσύνη 的內容。"),
            item("兩邊都談為了義而承受損失。",
                 O(M610, "所惡有甚於死者，故患有所不辟也", "a"), O(MT510, "οἱ δεδιωγμένοι", "b"),
                 why="孟子談的是主動取捨（可以避開的禍患也不避），馬太談的是已經發生的逼迫；馬太沒有說逼迫會致死，也沒有「不可兼得」的抉擇結構。")],
        differences=[
            diff("form", "第一人稱的價值排序與選擇：「舍生而取義」。", "對受逼迫者的祝福（有福）與勸勉（要歡喜）。",
                 O(M610, "舍生而取義者也", "a"), O(MT510, "χαίρετε καὶ ἀγαλλιᾶσθε", "b")),
            diff("justification", "人人都有「所欲有甚於生」之心，賢者只是能不喪失。", "天國是他們的；天上的賞賜是大的；先前的先知也這樣被逼迫。",
                 O(M610, "非獨賢者有是心也，人皆有之，賢者能勿喪耳。", "a"), O(MT510, "ὅτι ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς", "b")),
            diff("consequence", "為宮室妻妾而受不辨禮義的萬鐘，叫做「失其本心」（品格上的後果）。", "天國、天上的賞賜（超自然的後果）。",
                 O(M610, "此之謂失其本心。", "a"), O(MT510, "ὅτι αὐτῶν ἐστιν ἡ βασιλεία τῶν οὐρανῶν", "b")),
            diff("worldview", "不訴諸任何來世或外在報償。", "以天國與天上的賞賜為框架。")],
        interpretive_variation=[
            var("b", "把「為義受逼迫的人有福」讀成隱含「不可因逼迫而放棄義」的立場", "兩邊可以算回答相關問題，摘要可能變成部分重疊或互補（見候選）。"),
            var("a", "孟子的「舍生而取義」是第一人稱宣示，「人皆有之」只說人人有此心", "若不把它讀成普遍規範，與馬太的勸勉更難構成同一層次的比較。"),
            var(None, "「義」與 δικαιοσύνη 是否同一概念", "若認為無法對齊，可比性甚至應判為無法判定。")],
        cannot_claim=[
            item("孟子與馬太都主張「義重於生命」。", why="馬太本段沒有談生命，也沒有取捨；這是把孟子的立場投射到馬太上。"),
            item("孟子的「義」就是馬太的 δικαιοσύνη。", why="兩邊原文都沒有界定，中文同字不等於同一概念。"),
            item("兩者理由相同。", why="孟子訴諸人人本有的心，馬太訴諸天國、賞賜與先知前例。")]),
    rationale_zh="依第二版定義，兩邊回答不同的問題（取捨規則／受害後的處境與態度），共同點「為義付出代價」是整理者的抽象，所以傾向「只有主題相近」。但若把馬太的祝福讀成隱含持守義的立場，兩邊可以算回答相關問題，第一版的部分重疊與第一版盲評的互補都有其依據。這三個候選取決於一個讀法問題，目前不替它定案。",
    evidence=[O(M610, "二者不可得兼，舍生而取義者也。", "a"), O(MT510, "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης", "b")],
    confidence="low")

CURRENT["rel.inner-over-outward"] = dict(
    shared_question_zh=None,
    dimensions=dict(
        comparability=D("thematic_only", "論語 2.7 回答「只有供養父母算不算孝」，判準是對父母的「敬」；馬太 6:1–4 回答「行義、施捨可不可以做給人看」，判準是不為讓人看見。前者談對受養者的態度，後者談行為者面對旁觀者的動機；任何一方都沒有回答另一方的問題。「內在重於外在」是整理者的抽象。",
                        O(A27, "不敬，何以別乎？", "a"), O(MT601, "μὴ ποιεῖν ἔμπροσθεν τῶν ἀνθρώπων πρὸς τὸ θεαθῆναι αὐτοῖς", "b"),
                        alts=[("related_question", "若把馬太第 1 節的「你們的義」讀成涵蓋一切義行（包括奉養父母）的總綱，兩邊可算相關問題；但這只表示 B 的規則可以套用在孝上，原文沒有提到孝。即使採用，重疊為無、互補無正面證據，摘要也只會是「證據不足」，不會是互補。", BLIND_SRC)]),
        normative_overlap=NA(THEMATIC_NA), compatibility=NA(THEMATIC_NA),
        complementarity=NA(THEMATIC_NA), justification_relation=NA(THEMATIC_NA),
    ),
    dependence=dict(interpretation_dependent=False, context_dependent=False,
                    notes_zh="兩邊的讀法分歧（「養」的方向；δικαιοσύνη 與 charitable giving）都不改變這個結論。"),
    summary=dict(label="thematic_only", status="provisional", candidates=[
        cand("complementary", "第一版整理者與第一版三位盲評的判斷：兩者都主張外在行為不足、內在狀態關鍵，處理不同面向。依第二版定義，這個共同關切是整理者的抽象，兩邊原則回答的是不同問題；「看不出衝突」也不等於互補。", V1_SRC + "；" + V1_BLIND)]),
    reading=dict(
        side_questions=dict(a_zh="現在所謂的孝只是能供養父母；只有供養，算不算孝？",
                            b_zh="行義、施捨時，可以為了讓人看見而做嗎？"),
        shared_content=[],
        surface_similarities=[
            item("兩邊都說外在的善行本身不夠。",
                 O(A27, "今之孝者，是謂能養。", "a"), O(MT601, "πρὸς τὸ θεαθῆναι αὐτοῖς", "b"),
                 why="論語缺的是對父母的敬，馬太防的是求人看見；兩個「不夠」指的是不同的東西。"),
            item("兩邊都涉及物質給予：供養父母與施捨。",
                 why="對象、關係與所防的錯誤都不同：論語胡氏說危險是太親近而失敬，馬太說危險是求人的榮耀。")],
        differences=[
            diff("form", "對受養者（父母）的態度：要有敬。", "行為者的動機與觀眾：不要為讓人看見而做，要在暗中。",
                 O(A27, "不敬，何以別乎？", "a"), O(MT601, "ὅπως ᾖ σου ἡ ἐλεημοσύνη ἐν τῷ κρυπτῷ", "b")),
            diff("justification", "犬馬的比喻：只有養，無以區別。", "假冒為善者已經得了人的榮耀；暗中察看的父必回報。",
                 O(A27, "至於犬馬，皆能有養", "a"), O(MT601, "ὁ πατήρ σου ὁ βλέπων ἐν τῷ κρυπτῷ ἀποδώσει σοι", "b"))],
        interpretive_variation=[],
        cannot_claim=[
            item("論語的「敬」就是馬太的「不為人看見」。", why="一個是對父母的態度，一個是面對旁觀者的動機，原文沒有把兩者對應。"),
            item("孔子在這章反對為了給人看而行孝。", why="論語本章與所收注疏沒有談旁觀者或名聲。"),
            item("兩者互補，合起來構成完整的內在德行教導。", why="互補需要先回答同一或相關的問題，這裡沒有。"),
            item("兩者相容是經過檢查的結論。", why="沒有共同情境，只能說看不出衝突。")]),
    rationale_zh="兩段回答不同的問題：論語問只有供養算不算孝（要有敬），馬太問行義可不可以做給人看（不可）。「內在重於外在」是整理者替兩者找的共同主題，不是任何一方原則的內容。第一版判為互補，正是把「找不到衝突」當成互補的例子。",
    evidence=[O(A27, "不敬，何以別乎？", "a"), O(MT601, "μὴ ποιεῖν ἔμπροσθεν τῶν ἀνθρώπων πρὸς τὸ θεαθῆναι αὐτοῖς", "b")],
    confidence="medium")

CURRENT["rel.ren-agape"] = dict(
    shared_question_zh=None,
    dimensions=dict(
        comparability=D("thematic_only", "孟子回答「人身上的四端要不要擴充、擴充會如何」，對象是自己的內在發端，全章沒有提到仇敵或敵對者；馬太回答「對仇敵與逼迫者該持什麼態度」。兩邊都沒有回答對方的問題。把兩者連起來的「仁與愛能推多遠」是整理者的抽象，而且比較題目只取四端中的惻隱，本身已是整理者的切割。",
                        O(M26, "凡有四端於我者，知皆擴而充之矣", "a"), O(MT543, "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν", "b"),
                        alts=[("undetermined", "惻隱、仁之端與 ἀγάπη 的概念對齊在材料中沒有依據；孟子的原則句也可以讀成陳述或條件句。若認為因此無法判斷兩邊在回答什麼問題，應判無法判定。", BLIND_SRC + "；" + V1_SRC),
                              ("related_question", "若依 Legge 把「足以保四海」譯成 love and protect all within the four seas，並讀成擴充後的仁及於所有人，愛仇敵可以視為其中一個特例；但這要把後果句提升為原則，且「愛」只出自英譯，原文作「保」。", BLIND_SRC)]),
        normative_overlap=NA(THEMATIC_NA), compatibility=NA(THEMATIC_NA),
        complementarity=NA(THEMATIC_NA), justification_relation=NA(THEMATIC_NA),
    ),
    dependence=dict(interpretation_dependent=False, context_dependent=False,
                    notes_zh="原始構想本身提醒：「仁」與「愛」可能有交集，但不能未經分析就視為同一概念。"),
    summary=dict(label="thematic_only", status="provisional", candidates=[
        cand("insufficient_evidence", "第一版整理者的判斷：概念對齊需要本輪語料之外的段落（例如孟子論愛有差等）。依第二版，這屬於另一個問題——即使概念能對齊，兩段原則回答的問題仍不同。", V1_SRC,
             comparability="undetermined"),
        cand("complementary", "第一版三位盲評的判斷：孟子提供善意的內在根源，馬太提供對象範圍。依第二版，這需要把孟子的四端改寫成愛仇敵的來源，違反「不改寫任何一方」的條件。", V1_BLIND,
             comparability="related_question", normative_overlap="none", compatibility="compatible",
             complementarity="supported", justification_relation="different")]),
    reading=dict(
        side_questions=dict(a_zh="人人都有惻隱、羞惡、辭讓、是非四端；知道把它們擴充起來，會怎樣？",
                            b_zh="舊說「愛鄰人、恨仇敵」；那麼對仇敵和逼迫你的人呢？"),
        shared_content=[],
        surface_similarities=[
            item("Legge 把「足以保四海」譯為 love and protect all within the four seas，出現了 love。",
                 T(M26, "they will suffice to love and protect all within the four seas", "a"),
                 why="原文是「保」，而且是擴充的後果句，不是原則；不能據此說孟子在談愛所有人。"),
            item("兩者常被概括為「仁」與「愛」。", why="原始構想就提醒，兩者可能有交集，但不能未經分析就視為同一概念。")],
        differences=[
            diff("form", "勸勉擴充自己身上已有的四端（句末「矣」也可讀為陳述或條件）。", "命令：愛仇敵、為逼迫者禱告。",
                 O(M26, "知皆擴而充之矣", "a"), O(MT543, "προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς", "b")),
            diff("addressee", "凡有四端於我者；沒有提到仇敵。", "仇敵與逼迫者是明確的對象。",
                 O(M26, "凡有四端於我者", "a"), O(MT543, "τοὺς ἐχθροὺς ὑμῶν", "b")),
            diff("justification", "人皆有不忍人之心；四端如人有四體。", "效法天父對善人惡人一樣施予。",
                 O(M26, "人之有是四端也，猶其有四體也。", "a"), O(MT543, "βρέχει ἐπὶ δικαίους καὶ ἀδίκους", "b"))],
        interpretive_variation=[],
        cannot_claim=[
            item("孟子的「仁」就是耶穌的「愛」（agape）。", why="材料中沒有任何概念對齊的依據；原始構想也明確提醒不能未經分析視為同一。"),
            item("孟子要人愛仇敵，或耶穌在談人性中的善端。", why="孟子 2A6 沒有提到仇敵；馬太 5:43–48 沒有談人性的發端。"),
            item("兩者互補：一個給動機、一個給對象。", why="這需要改寫其中一方，原文沒有這種分工。")]),
    rationale_zh="孟子 2A6 談擴充自身的四端，馬太 5:44 談對仇敵的態度；兩段原則回答不同的問題，連結它們的「仁與愛的擴展」是整理者的抽象。第一版判「無法判定」的理由（仁與愛的概念未對齊）仍然成立，但它是次一層的問題；即使概念能對齊，這兩段也沒有在回答同一個問題。",
    evidence=[O(M26, "凡有四端於我者，知皆擴而充之矣", "a"), O(MT543, "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν", "b")],
    confidence="medium")

CURRENT["rel.no-blind-obedience"] = dict(
    shared_question_zh="順從父母的意旨或命令，本身是否就算孝？",
    dimensions=dict(
        comparability=D("related_question", "朱熹的讀法整體回答「無違」是什麼（不背於理、事親一於禮），其中的警語碰到順從與孝的關係；趙岐整體回答哪些行為算不孝，其中第一項「阿意曲從，陷親不義」碰到同一個子問題。兩邊都只有一部分在回答這個問題。",
                        I("int.an0205.zhuxi.fanchi", "而以從親之令為孝", "a"), I("int.m4a26.zhaoqi", "阿意曲從，陷親不義", "b"),
                        alts=[("same_question", "若把比較限縮到「順從父母本身算不算孝」這個子問題，兩邊都有直接的文字。", BLIND_SRC)]),
        normative_overlap=D("partial", "共同的內容是：順從父母的意旨，不能直接當成孝。差異在條件與形式：趙岐以「陷親不義」為成立要件，並明確列為不孝；朱熹的標準是正面的禮與理，否定句式（不可把順從當孝）是整理者從「恐其……以從親之令為孝」推出的。",
                            alts=[("none", "若不計整理者推出的否定句，朱熹說的只是事親一於禮的正面標準，與趙岐有條件的禁止沒有實質交集。", BLIND_SRC),
                                  ("undetermined", "朱熹的「理」與趙岐的「義」是否同一標準，需要另加推論才能對齊。", BLIND_SRC)]),
        compatibility=D("compatible", "共同情境：父母的意旨會使其陷於不義。依朱熹，事親不背於理、不以從親之令為孝；依趙岐，曲從而陷親不義是不孝。兩者都要求不曲從。父母的要求合禮時，兩者也不衝突。"),
        complementarity=D("undetermined", "朱熹給出正面的標準（禮、理），趙岐給出不孝的一種情形；但要說兩者互相補足，需要把「不背於理」與「不陷親不義」連起來，兩位注者都沒有這樣做。重疊判為部分，這一維不影響摘要。",
                          alts=[("supported", "朱熹提供判準，趙岐提供反面案例，合起來不需改寫任何一方。", BLIND_SRC),
                                ("not_supported", "共同點是重疊，不是各補一面。", BLIND_SRC)]),
        justification_relation=D("undetermined", "趙岐沒有為第一項給理由；朱熹的理由是禮即理之節文。無法比較。"),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=True,
                    notes_zh="趙岐的不孝只在「陷親不義」時成立；若改用論語 2.5 的字面讀法（Legge：not being disobedient），結論會改變。"),
    summary=dict(label="partial_overlap", status="provisional", candidates=[
        cand("insufficient_evidence", "若不計整理者從朱注推出的否定句，或認為「理」與「義」無法對齊，重疊只能判為無或無法判定，摘要變成證據不足。", BLIND_SRC,
             normative_overlap="undetermined", complementarity="undetermined")]),
    reading=dict(
        side_questions=dict(a_zh="孔子答孟懿子「無違」，是什麼意思？",
                            b_zh="孟子說「不孝有三」，是哪三項？"),
        shared_content=[item("順從父母的意旨，不能直接當成孝：朱熹說孔子擔心有人以從親之令為孝；趙岐把迎合父母、使父母陷於不義列為不孝。",
                             I("int.an0205.zhuxi.fanchi", "恐其失指，而以從親之令為孝", "a"),
                             I("int.m4a26.zhaoqi", "阿意曲從，陷親不義，一也", "b"))],
        surface_similarities=[
            item("兩邊都出現「禮」字。", I("int.an0205.zhuxi.wuwei", "無違，謂不背於理。", "a"), I("int.m4a26.zhaoqi", "於禮有不孝者三事", "b"),
                 why="朱熹用禮規定事親的方式，趙岐用禮引出不孝的清單，同字不同用。")],
        differences=[
            diff("form", "對「無違」的正面詮釋，加上一句防誤讀的說明。", "不孝清單中的一項，並排在「無後」之後。",
                 I("int.an0205.zhuxi.wuwei", "無違，謂不背於理。", "a"), C(M426, "三者之中，無後為大。", "b")),
            diff("scope", "涵蓋生、死、葬、祭整個事親過程。", "只在「陷親不義」時成立；另有不為祿仕、不娶無子兩項。",
                 I("int.m4a26.zhaoqi", "家貧親老，不為祿仕，二也", "b"))],
        interpretive_variation=[
            var("a", "論語 2.5 依 Legge 的字面讀法：「無違」是不違抗（not being disobedient）", "與趙岐「不可曲從」至少有張力，重疊與相容性都會改變。", "clm.an0205.a"),
            var("b", "把「阿意曲從」讀成順從本身就是不孝", "比原意更強，與朱熹「事之以禮」的強度不同。")],
        cannot_claim=[
            item("朱熹與趙岐一致主張不要順從父母。", why="朱熹的否定面是整理者的推論；趙岐的禁止只限「陷親不義」。"),
            item("朱熹注論語時採用了趙岐的三不孝。", why="兩條出自不同章節，朱熹在孟子處只引「趙氏曰」，沒有就第一項表態。")]),
    rationale_zh="同一傳統內兩條不同來源的讀法，在「順從父母本身算不算孝」上方向一致：朱熹說孔子擔心有人以從親之令為孝，趙岐把曲從而陷親不義列為不孝。但趙岐有條件、朱熹的否定面是整理者推出的，所以標為暫定的部分重疊。",
    evidence=[I("int.an0205.zhuxi.fanchi", "而以從親之令為孝", "a"), I("int.m4a26.zhaoqi", "阿意曲從，陷親不義", "b")],
    confidence="medium")

CURRENT["rel.marong-jiushuo"] = dict(
    shared_question_zh="「父母唯其疾之憂」所說的孝，是要子女怎樣？",
    dimensions=dict(
        comparability=D("same_question", "兩邊都在注解同一句經文，都把「其」讀成子女，直接回答同一個問題。",
                        O(A26, "父母唯其疾之憂", "a"), O(A26, "父母唯其疾之憂", "b")),
        normative_overlap=D("partial", "核心相同：子女不做不當之事，使父母擔心的只剩疾病。但有可指認的差異：馬融說「不妄爲非」（「妄」限定為任意、輕率），舊說說「不以其陷於不義為憂」；馬融描述孝子的作為，舊說給出「乃可謂孝」的判準，而且著眼於父母的心理狀態。",
                            I("int.an0206.marong", "言孝子不妄爲非唯疾病然後使父母憂", "a"),
                            I("int.an0206.jiushuo", "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。", "b"),
                            status="contested",
                            alts=[("same", "若把「不妄爲非」當成「不為非」的慣用說法，「非」與「不義」同義，兩邊的形式差異只是措辭，則行為、對象、條件、強度都相同。第一版整理者與第一版三位盲評都採此讀。", V1_SRC + "；" + V1_BLIND)]),
        compatibility=D("compatible", "兩邊要求的方向一致，任何情境下遵行一方都不妨礙另一方。"),
        complementarity=D("not_supported", "兩邊處理的是同一個面向，差異在措辭與語式，沒有一方補上另一方沒談的部分。"),
        justification_relation=D("undetermined", "兩邊都沒有給理由。"),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=False, notes_zh="取決於「妄」字是否構成限定，以及舊說是否多了一層「讓父母安心」的要求。"),
    summary=dict(label=None, status="contested", candidates=[
        cand("partial_overlap", "第二版兩位盲評與整理者：「妄爲非」與「陷於不義」、描述與判準、自身作為與父母心理之間有可指認的差異，依「相同」的排除條件不能判等價。", "整理者（第二版）；" + BLIND_SRC),
        cand("equivalent", "第一版判斷：差異只是措辭，規範內容、對象、條件與方向相同。", V1_SRC + "；" + V1_BLIND, normative_overlap="same")]),
    reading=dict(
        side_questions=dict(a_zh="孟武伯問孝，孔子說「父母唯其疾之憂」：這句話要孝子怎樣？（馬融注）",
                            b_zh="同一句話：怎樣才算孝？（朱熹所記的舊說）"),
        shared_content=[
            item("子女不做不當之事，使父母不必為此擔憂。",
                 I("int.an0206.marong", "不妄爲非", "a"), I("int.an0206.jiushuo", "不以其陷於不義為憂", "b")),
            item("能讓父母擔憂的，只剩子女的疾病。",
                 I("int.an0206.marong", "唯疾病然後使父母憂", "a"), I("int.an0206.jiushuo", "而獨以其疾為憂", "b"))],
        surface_similarities=[],
        differences=[
            diff("scope", "「不妄爲非」：「妄」是任意、輕率。", "「不以其陷於不義為憂」：「陷」有落入某種處境的意思。",
                 I("int.an0206.marong", "不妄爲非", "a"), I("int.an0206.jiushuo", "陷於不義", "b")),
            diff("form", "描述孝子的樣子（「言孝子……」）。", "給出孝的判準（「乃可謂孝」）。",
                 I("int.an0206.marong", "言孝子", "a"), I("int.an0206.jiushuo", "乃可謂孝", "b"))],
        interpretive_variation=[
            var("a", "「妄」只是慣用語，不構成限定", "兩邊的行為範圍相同，重疊升為「相同」，摘要變成真正等價。", "clm.an0206.b"),
            var("b", "「使父母不……憂」另有要求：讓父母在心理上安心、信任子女", "舊說比馬融多一層以結果為準的要求，部分重疊更確定。", "clm.an0206.c")],
        cannot_claim=[
            item("朱熹所記的「舊說」就是馬融注，或出自馬融。", why="舊說未具名，材料中看不到兩者的傳承關係。"),
            item("朱熹認為舊說比他的主說好。", why="朱熹只評「亦通」，並把自己的讀法放在前面。"),
            item("這個讀法就是經文的本意。", why="經文沒有「不義」或「非」，是兩種注各自補入的。")]),
    rationale_zh="兩條同一傳統內、不同來源的讀法，核心內容一致：子女不做不當之事，使父母擔憂的只剩疾病。是否「真正等價」取決於細節怎麼讀：「妄爲非」與「陷於不義」、描述句與判準句是否只是措辭差異。第一版判等價；第二版依「相同」的排除條件，傾向部分重疊。兩者都保留。",
    evidence=[I("int.an0206.marong", "言孝子不妄爲非唯疾病然後使父母憂", "a"),
              I("int.an0206.jiushuo", "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。", "b")],
    confidence="medium")


REASONS = {
    "rel.golden-rule": "第二版重新評估：類型不變，改以維度呈現，並標出嚴格字面讀法下的候選。",
    "rel.injury-kindness": "第二版重新評估：類型不變；重疊改為無法判定，張力依讀法而定。",
    "rel.zhi-inward": "第二版重新評估：互補缺乏正面證據，改為證據不足。",
    "rel.righteousness-over-life": "第二版重新評估：兩邊回答不同問題，候選分類有爭議，保留三個候選。",
    "rel.inner-over-outward": "第二版重新評估：只有主題相近；第一版的互補是把「沒有衝突」當成互補。",
    "rel.ren-agape": "第二版重新評估：只有主題相近；「無法判定」一詞拆分後，原理由屬次一層問題。",
    "rel.no-blind-obedience": "第二版重新評估：類型不變，可比性改為相關問題，標為暫定。",
    "rel.marong-jiushuo": "第二版重新評估：「相同」的排除條件下有可指認的差異，等價與部分重疊並列為候選。",
}


def blind_v2() -> dict[str, list[dict]]:
    """Blind results, attributed to the model through the journal's started-entry labels
    ('opus:<rel>' / 'sonnet:<rel>'), joined on agentId."""
    lines = [json.loads(ln) for ln in BLIND.read_text(encoding="utf-8").splitlines() if ln.strip()]
    label_of = {o["agentId"]: o["label"] for o in lines if o.get("type") == "started"}
    model = {"opus": "claude-opus-5-5", "sonnet": "claude-sonnet-5-5"}
    out = defaultdict(list)
    for o in lines:
        if o.get("type") != "result" or not o.get("result"):
            continue
        r = o["result"]
        lab = label_of[o["agentId"]]
        assert lab.endswith(":" + r["relation_id"]), (lab, r["relation_id"])
        dims = {k: r[k]["value"] for k in ("comparability", "normative_overlap", "compatibility", "complementarity",
                                            "justification_relation")}
        out[r["relation_id"]].append({"assessor": model[lab.split(":", 1)[0]], "agent_id": o["agentId"],
                                      "dimensions": dims,
                                      "derived_label": derive_label({k: {"value": v} for k, v in dims.items()}),
                                      "summary_zh": r["summary_zh"]})
    for rid in out:
        out[rid].sort(key=lambda x: x["assessor"])
    return out


def main() -> None:
    v1 = json.loads(subprocess.check_output(["git", "-C", str(ROOT), "show", f"{V1_COMMIT}:data/relations.json"]))
    blind = blind_v2()
    rels = []
    for r in v1["relations"]:
        cur = dict(CURRENT[r["id"]])
        cur.update(assessed_by=BY, date=DATE)
        rels.append({
            "id": r["id"], "a": r["a"], "b": r["b"], "question_zh": r["question_zh"],
            "schema_version": 2, "status": "assessed", "current": cur,
            "independent_check": r["independent_check"],
            "independent_checks_v2": [{
                "method_zh": "盲評（第二版定義）：評估者只看到定義、兩筆主張與來源，看不到任何先前判斷；逐維度判斷。結果作為論證參考，不作為投票。",
                "workflow_run_id": BLIND_RUN, "date": DATE, "assessments": blind[r["id"]]}],
            "history": [{"version": 1, "superseded_on": DATE, "reason_zh": REASONS[r["id"]],
                         "assessment": r["assessment"]}],
        })
    dump_json({"note": "Comparisons between claims, relation model v2 (docs/relation-taxonomy.md). Each assessed pair "
                       "answers independent dimensions; the summary label is derived from them, or null with candidate "
                       "labels when contested. Phase-1 assessments are kept verbatim in `history`. All assessments are "
                       "by an AI agent and are NOT human-reviewed. Built by curation/phase2/build_relations.py.",
               "schema_version": 2, "relations": rels}, ROOT / "data" / "relations.json")
    for r in rels:
        s = r["current"]["summary"]
        print(r["id"], s["label"] or "contested:" + "/".join(c["label"] for c in s["candidates"]), s["status"])


if __name__ == "__main__":
    main()

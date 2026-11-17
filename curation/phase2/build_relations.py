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


def hcand(label, basis, source, **dims):
    """A historical candidate: an earlier judgement shown for transparency; not a live alternative."""
    c = cand(label, basis, source, **dims)
    c["historical"] = True
    return c


CUR = "整理者"
CUR_FROM_BLIND = "整理者（參考盲評摘要中以假設語氣提到的讀法；兩位盲評本身未採此值）"
INF = "〔整理者推論〕"

# =================================================================== current
CURRENT = {}

CURRENT["rel.golden-rule"] = dict(
    shared_question_zh="應當怎樣對待別人？",
    dimensions=dict(
        comparability=D("same_question", "兩邊的規範原則都直接回答怎樣待人：A「勿施於人」，B「οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς」（你們也要照樣對待他們）；這個問題在兩邊原則的字面就找得到。兩邊都以行為者自己的意願為準，是共同內容（見下），不是問題本身。",
                        O(A1523, "己所不欲，勿施於人", "a"), O(MT712, "ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι", "b"),
                        alts=[("related_question", "若把 A 讀成回答子貢「有沒有一句可以終身奉行的話」，A 的問題比 B 高一層，只預設了「怎樣待人」。", CUR)]),
        normative_overlap=D("partial", "共同的規範內容是「以自己的意願（不欲／所欲）作為決定怎樣待人的標準」。這是規範本身的判準，不只是句型：它決定了什麼行為被要求或禁止。差異在形式與範圍：A 是禁止（勿施），只管自己不想要的；B 是要求（ποιεῖτε），只管自己希望的。",
                            status="contested",
                            alts=[("none", "嚴格照字面，A 只管「不欲」的事、B 只管「所欲」的事，兩組行為不相交；若認為「以己意為準」只是衡量方法而不是共同的規範內容，重疊為 none。", CUR_FROM_BLIND)]),
        compatibility=D("compatible", "可以檢查一個共同情境：同一個人既不把自己不想要的加給別人，又把自己希望得到的對待給別人。兩邊沒有一方否定另一方的要求。"),
        complementarity=D("undetermined", "A 有禁止、B 有要求，字面上各說了對方沒說的一半；但「正負兩種形式」算不算同一問題的不同面向，以及 B 的「希望」是否已涵蓋「希望別人不要對我做 X」，原文都沒有決定。這一維決定了重疊為 none 時是互補還是證據不足。", status="contested",
                          alts=[("supported", "把禁止與要求看成同一標準的兩個面向，合起來不需改寫任何一方。", f"盲評 claude-opus-5-5（{BLIND_RUN}）"),
                                ("not_supported", "兩者是同一標準的正負表述，不是處理不同面向；原文也沒有把自己定位為對方的補足。", f"盲評 claude-sonnet-5-5（{BLIND_RUN}）")]),
        justification_relation=D("undetermined", "A 在原文層沒有給理由（朱熹集注的「推己及物」說明的是為什麼可以終身行之，尹氏的「求仁之方」是對這個回答的定性，兩者都屬注疏層）；B 以「這就是律法和先知」（γάρ）作理由。一方原文無理由，無從比較理由是否相同。",
                                 O(MT712, "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται", "b"),
                                 alts=[("different", "若把注疏層的說明當作 A 的理由，兩邊理由不同；但那是原文層無理由與注疏層說明之間的差別。", CUR)]),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=False, notes_zh=None),
    summary=dict(label=None, status="contested", candidates=[
        cand("partial_overlap", "把「以己意為準」看成共同的規範內容（重疊為部分）。", CUR),
        cand("complementary", "重疊為 none，且承認禁止與要求是同一問題的兩個面向（互補有正面證據）。", CUR_FROM_BLIND,
             normative_overlap="none", complementarity="supported"),
        cand("insufficient_evidence", "重疊為 none，且認為正負兩種形式不是同一問題的不同面向（互補條件 (3) 不成立）；若互補只判為無法判定，也會導出同一標籤。", CUR_FROM_BLIND,
             normative_overlap="none", complementarity="not_supported")]),
    reading=dict(
        side_questions=dict(a_zh="子貢問：有沒有一句話可以終身奉行？孔子答「其恕乎！」，接著說「己所不欲，勿施於人」。",
                            b_zh="應當怎樣對待別人？（句首「所以」承接前文，前文未收錄。）"),
        shared_content=[item("以自己想要或不想要的事，作為對待別人（「人」）的標準。",
                             O(A1523, "己所不欲，勿施於人", "a"),
                             O(MT712, "Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς", "b"),
                             why="論語原文只說「己所不欲」；把它限定為「不希望別人對我做的事」，是通行讀法與 Legge 譯文（done to yourself）的補足。")],
        surface_similarities=[
            item("兩者常被並稱為「金律」。", why="這是後世的歸類名稱，兩邊原文都沒有這個說法，也不表示兩條規範相同。"),
            item("兩者都處在很高的位置：A 出現在子貢問「可以終身行之」的一言時，孔子答「其恕乎」之後接的話；B「就是律法和先知」。",
                 O(A1523, "有一言而可以終身行之者乎？", "a"), O(MT712, "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται", "b"),
                 why="A 的地位來自子貢的提問與孔子委婉的回答（「其……乎」可讀為推度或反問），B 的地位是用 γάρ 引出的理由，功能不同。"),
            item("Legge 把「恕」譯為 reciprocity（相互）。", T(A1523, "Is not reciprocity such a word?", "a"),
                 why="這是譯文層的用詞，不能據此說「恕」與 B 同義。")],
        differences=[
            diff("form", "禁止：不要把自己不想要的加給別人（勿施）。", "要求：把自己希望得到的對待給別人（ποιεῖτε，命令式）。",
                 O(A1523, "勿施於人", "a"), O(MT712, "οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς", "b")),
            diff("scope", "只管自己「不欲」的事。", "只管自己「希望」的事。",
                 note=INF + "依字面，兩邊各管一邊，遵守一方不保證遵守另一方；但若把 θέλητε 讀成也含「希望別人不要對我做 X」，B 就涵蓋 A。實際的行為也可能重疊（例如不辱人與尊重人）。"),
            diff("addressee", "回答子貢；規範措辭沒有點名行為者。", "第二人稱「你們」；本段沒有界定身分。",
                 O(A1523, "子貢問曰", "a"), O(MT712, "ὑμεῖς", "b")),
            diff("justification", "原文沒有給理由（朱熹集注以「推己及物」說明可終身行之；集注所引尹氏說這是「求仁之方」，均為注疏層）。", "「因為這就是律法和先知」。",
                 I("int.an1523.yinshi", "孔子告以求仁之方也。", "a"), O(MT712, "οὗτος γάρ ἐστιν ὁ νόμος καὶ οἱ προφῆται", "b"))],
        interpretive_variation=[
            var("a", "依通行讀法與 Legge 譯文（done to yourself），把「己所不欲」限定為不希望別人對我做的事（本紀錄的基準是較寬的字面讀法）", "A 與 B 的結構更對稱（都以「別人怎樣對我」為準），共同內容更明確，部分重疊的判斷更穩。"),
            var("b", "把「希望（θέλητε）」讀成也包括「希望別人不要對我做 X」", "B 就涵蓋了 A 的禁止；重疊仍是部分（形式不同），但「互補」對 A 一方不成立。"),
            var("a", "把「其恕乎」讀成提出一個德目（恕），「己所不欲，勿施於人」只是對恕的說明", "比較的對象會從一條禁令轉為「恕」這個德性，與 B 的命令式規則形式更遠。", "clm.an1523.b"),
            var(None, "嚴格照字面，把兩邊管的行為看成不相交", "重疊變成 none；摘要變成互補或證據不足，取決於是否承認禁止與要求互補（見候選）。")],
        cannot_claim=[
            item("兩者是同一條規範（真正等價）。", why="一禁一令，形式與範圍不同。"),
            item("積極版要求更高，所以比消極版更好。", why="兩邊原文沒有這種比較；而且依字面，兩者管的是不同的行為，不是同一範圍的大小之別（整理者推論）。"),
            item("兩者的理由相同。", why="A 原文沒有理由；B 的理由是「律法和先知」。"),
            item("兩者有歷史影響或共同來源。", why="來源文本沒有任何這方面的證據。")]),
    rationale_zh="兩邊都以自己的意願為準來決定怎樣待人，但一禁一令。關鍵爭點是：「以己意為準」算不算兩邊共同的規範內容。算的話是部分重疊；若嚴格照字面，兩邊管的行為不相交，摘要就變成互補或證據不足，取決於是否承認禁止與要求是同一問題的兩個面向。依關係模型第 4 節，這種合理分歧不強選一個，三個候選並列。",
    evidence=[O(A1523, "己所不欲，勿施於人", "a"), O(MT712, "Πάντα οὖν ὅσα ἐὰν θέλητε ἵνα ποιῶσιν ὑμῖν οἱ ἄνθρωποι, οὕτως καὶ ὑμεῖς ποιεῖτε αὐτοῖς", "b")],
    confidence="medium")

CURRENT["rel.injury-kindness"] = dict(
    shared_question_zh="對傷害自己、與自己敵對甚至逼迫自己的人，應該怎樣回應？",
    dimensions=dict(
        comparability=D("same_question", "A 回應「以德報怨，何如？」這個提問；B 回應「愛鄰人、恨仇敵」的舊說。把 A 的「怨」（所怨之人，或所受的傷害）與 B 的「仇敵、逼迫者」對齊為「傷害或敵視自己的人」，是整理者的對齊；兩邊原文都沒有互相指涉。",
                        O(A1436, "或曰：「以德報怨，何如？」", "a"), O(MT543, "Ἀγαπήσεις τὸν πλησίον σου καὶ μισήσεις τὸν ἐχθρόν σου", "b"),
                        alts=[("related_question", "A 用「報」（回報）的框架，B 談的是態度（愛）與行動（禱告），沒有「報」字；較謹慎的讀法會說 B 只對 A 的情境給了答案，不是同一個問題。", CUR)]),
        normative_overlap=D("undetermined", "A 要求「以直報怨」，原文沒有定義「直」；B 要求愛仇敵、為逼迫者禱告，本段沒有明說愛的具體內容（第 45 節以天父施予惡人為類比）。要比對兩邊要求什麼，先得對齊「直」與「愛」，材料沒有提供。",
                            alts=[("none", "把「直」讀成公正的對等回應，把愛與禱告讀成不求回報的善意，兩邊要求的內容沒有交集。", CUR)]),
        compatibility=D("tension", "張力依第一條成立：在「愛仇敵」包括具體恩惠或善待（相當於朱注所說的「德」）的讀法下，遵行愛仇敵等於以德報怨，會使「以直報怨，以德報德」難以同時遵行。不援用「一方明確否定的做法正是另一方的要求」那一條，因為孔子對以德報怨只是反問，「不採」是整理者的推論。第 45 節說天父使日頭照惡人也照好人；把它讀成愛的內容包括具體施予，是整理者的讀法（ὅτι 句承接哪一句未定）。若「愛」只是態度與禱告，兩者可以並行，所以是依讀法而定的張力，不是矛盾。",
                        O(A1436, "何以報德？以直報怨，以德報德。", "a"), O(MT543, "ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς", "b"),
                        alts=[("compatible", "若「直」只是至公無私的取捨、未必報復（朱注「怨有不讎」；朱注沒有說一律不報），愛只是態度與禱告而不是以恩惠「回報」，同一個人可以公正處理所受的傷害，同時愛對方、為對方禱告。", "整理者（參考盲評摘要中提到的讀法）"),
                              ("undetermined", "「直」與 ἀγαπάω 的具體內容都沒有定義，可以認為無法建構可檢查的共同情境。", CUR)]),
        complementarity=D("not_supported", "相容性不是「可以同時遵行」，互補不成立。"),
        justification_relation=D("different", "A 的理由在原文是反問「何以報德？」：〔整理者推論〕德應留給有德於我者；朱注進一步說以德報怨會使怨德之報都失去公平（clm.an1436.b 的讀法）。B 的理由是天父對惡人好人一樣施予（連到第 48 節「如同你們的天父」才可讀為效法天父），以及只愛那愛你們的人不算過人。",
                                 O(A1436, "何以報德？", "a"), O(MT543, "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε;", "b")),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=False, notes_zh="張力的強弱取決於「直」與「愛」怎麼讀，見「換一種讀法會怎樣」。"),
    summary=dict(label="tension", status="provisional", candidates=[
        cand("insufficient_evidence", "若認為「直」與「愛」的內容都未定義，無法建構可檢查的共同情境（相容性無法判定）；或採相容的讀法（重疊仍無法判定），依推導第 9 條都會得出證據不足。", CUR,
             compatibility="undetermined", complementarity="not_supported")]),
    reading=dict(
        side_questions=dict(a_zh="有人提議「以德報怨」——用「德」（朱注：恩惠）回報令你生怨、傷害你的人，這樣好嗎？",
                            b_zh="舊說「愛你的鄰人、恨你的仇敵」；那麼對仇敵和逼迫你的人，該持什麼態度？"),
        shared_content=[],
        surface_similarities=[
            item("兩段都在回應一個先前的說法：「或曰」與「你們聽見有話說」。",
                 O(A1436, "或曰", "a"), O(MT543, "Ἠκούσατε ὅτι ἐρρέθη", "b"),
                 why="形式相似；孔子對提議提出反問，耶穌對舊說提出新的要求，方向不同。"),
            item("兩段都拿「對善待我的人怎樣回應」作對照：以德報德／愛那愛你們的人。",
                 O(A1436, "以德報德", "a"), O(MT543, "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς", "b"),
                 why="孔子把以德報德當作應有的回應；耶穌把愛那愛你們的人當作稅吏也做得到的基本做法，沒有否定它，只說它不算過人。"),
            item("WEB 英譯第 44 節的 do good to those who hate you，字面很像「以德報怨」。",
                 T(MT543, "do good to those who hate you", "b"), why="SBLGNT 希臘文沒有這一句；本比較不採用。")],
        differences=[
            diff("form", "以「報」（回報）的框架回答：怨與德分開回報。", "以態度與行動回答：愛、為對方禱告；沒有「回報」的說法。",
                 O(A1436, "以直報怨", "a"), O(MT543, "προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς", "b")),
            diff("justification", "原文以反問「何以報德？」作答（〔整理者推論〕德應留給有德於我者）；朱注另說以德報怨使怨德之報都失去公平。",
                 "第 45 節天父使日頭照惡人也照好人（連到第 48 節才可讀為效法天父；ὅτι 句承接哪一句，本段未定）；第 46–47 節反問只愛那愛你們的人不算過人。",
                 O(A1436, "何以報德？", "a"), C(A1436, "必如夫子之言，然後二者之報各得其所。", "a"),
                 O(MT543, "ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς", "b"),
                 O(MT543, "Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν.", "b")),
            diff("premise", "回應應依對方的作為而有區別（以德報德）。", "只對善待我的人好，與稅吏、外邦人無異；愛不應以對方的作為為條件。",
                 O(A1436, "以德報德", "a"), O(MT543, "οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν;", "b")),
            diff("worldview", "本章原文沒有訴諸神或來世。", "以「成為你們天上之父的兒子」連結（ὅπως 子句），並以天父作比較。",
                 O(MT543, "ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς", "b"))],
        interpretive_variation=[
            var("a", "「直」讀為對等相稱的回報（整理者設想的讀法；Legge 譯為 justice，譯文本身沒有說明是否含對等回報）", "張力最強。"),
            var("a", "「直」依朱熹讀為對所怨之人愛憎取捨一以至公無私，並且「怨有不讎」", "減弱「以直報怨即報復」這一路的張力；但朱注同時把以德報怨判為「有意之私」，若「愛」含具體恩惠，這一路的張力不變。是否接近相容，要看「愛」的讀法。", "clm.an1436.b"),
            var("b", "「愛」包含具體的恩惠或善待（整理者推論：SBLGNT 本段沒有明說，可由第 45 節天父施予的類比推得）", "愛仇敵接近孔子質疑的「以德報怨」，張力增強。"),
            var("b", "「愛」只是態度與禱告", "較容易與「以直報怨」並行。")],
        cannot_claim=[
            item("孔子主張報復或敵視傷害自己的人。", why="原文沒有定義「直」，朱注還說「怨有不讎」。"),
            item("孔子明文禁止「以德報怨」。", why="原文只有反問「何以報德？」；「不採以德報怨」是依反問的推論。"),
            item("孔子質疑的「以德報怨」就是耶穌命令的「愛仇敵」。", why="孔子以反問回應的是用德回報怨；SBLGNT 本段只說愛與禱告。兩者內容沒有對齊。"),
            item("兩者矛盾。", why="只在特定讀法下衝突；「直」與「愛」都有可以並存的讀法。"),
            item("兩者都主張公正無私。", why="「至公而無私」是朱熹的注，不是原文；天父普照是不分善惡的施予，與依公道分辨不同。")]),
    rationale_zh="兩邊回答同一個問題。若「愛仇敵」包括以具體恩惠回應敵意，遵行它等於以德報怨，會使「以直報怨，以德報德」難以同時遵行；若「愛」只是態度與禱告、「直」只是至公無私而未必報復，兩者可以並行。張力的定義本身已涵蓋「依讀法而定」，所以判為張力（暫定），另一種讀法列為候選，不標為有爭議。也找不到兩邊都明說的共同規範內容。",
    evidence=[O(A1436, "何以報德？以直報怨，以德報德。", "a"), O(MT543, "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς", "b")],
    confidence="medium")

CURRENT["rel.zhi-inward"] = dict(
    shared_question_zh="（相關問題）怎樣回應冒犯者：朱熹談回報要依什麼標準；奧古斯丁談（整理者歸屬於馬太 5:38–42 的）這些誡命約束的是心還是行為。",
    dimensions=dict(
        comparability=D("related_question", "朱熹回答「以直報怨」的「直」是什麼；奧古斯丁回答某些誡命約束的是內心態度還是人前的行為。若接受整理者把奧古斯丁摘錄中的 these precepts 歸屬於馬太 5:38–42（摘錄本身沒有寫出經節），他的問題預設了「怎樣回應惡者」的情境，與朱熹的問題相關。",
                        I("int.an1436.zhuxi.zhi", "所謂直也", "a"), I("int.mt0538.augustine.letter138", "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men", "b"),
                        status="contested",
                        alts=[("thematic_only", "不依賴整理者的經節歸屬時，兩邊只在很抽象的層次上都涉及內心：朱熹講回報出於公心或私意（他並沒有把內心與外在行為對立，「愛憎取捨」本身就包括實際怎樣回報），奧古斯丁講某些誡命關乎內心態度。", f"盲評兩位（{BLIND_RUN}）都把它列為合理的另一判斷")]),
        normative_overlap=D("undetermined", "奧古斯丁的摘錄只說誡命關乎「內心的態度」，沒有說這個態度的內容；無法與朱熹的「至公無私」逐項比對。",
                            alts=[("none", "朱熹談回報的公正標準，奧古斯丁談誡命約束的層次，兩者沒有共同的規範內容。", f"盲評 claude-sonnet-5-5（{BLIND_RUN}）")]),
        compatibility=D("undetermined", "要檢查相容性，需要知道奧古斯丁要求的內心態度是什麼；摘錄沒有說，無法建構共同情境。",
                        alts=[("compatible", "一個人可以對所怨之人愛憎取捨一以公心，同時把這些誡命理解為約束內心；看不出互相否定。", f"盲評 claude-sonnet-5-5（{BLIND_RUN}）")]),
        complementarity=D("not_supported", "相容性未確立；也找不到原文說明一方補足另一方哪一部分。"),
        justification_relation=D("undetermined", "朱熹的理由是怨與德的回報要各得其平；奧古斯丁的摘錄沒有給理由。"),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=False, notes_zh="結論同時受限於奧古斯丁摘錄太短，以及「these precepts」指哪些誡命。"),
    summary=dict(label=None, status="contested", candidates=[
        cand("insufficient_evidence", "接受整理者的經節歸屬：兩者回答相關問題，但重疊與相容性都無法判定。", CUR),
        cand("thematic_only", "不依賴經節歸屬：兩邊只在很抽象的層次上都涉及內心，沒有回答相關的問題。", f"盲評兩位（{BLIND_RUN}）列為合理的另一判斷",
             comparability="thematic_only", normative_overlap="not_applicable", compatibility="not_applicable",
             complementarity="not_applicable", justification_relation="not_applicable"),
        hcand("complementary", "第一版最終判為互補（信心低），主要依據是摘錄中找不到互相否定之處；較早的草稿曾用「都把重點移向內在」，在第一階段第三輪已刪。依第二版定義，「沒有衝突」不足以成立互補。", V1_SRC,
              normative_overlap="none", compatibility="compatible", complementarity="supported")]),
    reading=dict(
        side_questions=dict(a_zh="「以直報怨」的「直」是什麼意思？",
                            b_zh="（整理者依詮釋紀錄歸屬於馬太 5:38–42）這些誡命約束的是人前的行為，還是內心的態度？"),
        shared_content=[],
        surface_similarities=[
            item("兩邊都涉及內心層面。",
                 why="朱熹說的是回報要依公心、不依私意，並沒有把內心與外在行為對立；奧古斯丁說的是某些誡命主要約束內心。這個共同點只在很抽象的層次上成立。")],
        differences=[
            diff("form", "給出一個回報的標準：對所怨之人愛憎取捨一以至公無私；對有恩者必報。", "說明誡命約束的層次：主要是內心態度，而不是人前的行為。",
                 I("int.an1436.zhuxi.zhi", "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。", "a"),
                 I("int.mt0538.augustine.faustum", "what is here required is not a bodily action, but an inward disposition", "b")),
            diff("justification", "依朱注，以德報怨出於有意之私，使怨德之報都失去公平。", "摘錄沒有給理由。",
                 C(A1436, "則見其出於有意之私，而怨德之報皆不得其平也。", "a"))],
        interpretive_variation=[
            var("b", "these precepts 是否指馬太 5:38–42 的不抵抗誡命", "接受此歸屬，兩者回答相關問題（證據不足）；不接受，只剩主題相近。"),
            var("b", "奧古斯丁所說的內在態度，讀成對加害者主動施恩", "會碰上朱熹對以德報怨「出於有意之私」的批評，可能形成張力。不列為候選，因為摘錄沒有給出內在態度的內容，這個讀法沒有文本依據。"),
            var("b", "內在態度讀成不懷恨的寬忍", "較可能與朱熹的「至公無私」並存。")],
        cannot_claim=[
            item("朱熹的「直」與奧古斯丁的「內在心態」是同一種態度。", why="奧古斯丁的摘錄沒有說內在心態的內容。"),
            item("兩者互補。", why="互補需要先確立相容，並有引文說明各自補足什麼；這兩點都沒有。"),
            item("奧古斯丁在這裡點名談「不要抵抗惡人」。", why="摘錄只說 these precepts、what is here required，沒有寫出經節；歸屬於 5:38–42 是整理者依詮釋紀錄所做的。"),
            item("奧古斯丁要求「忍耐與善意」。", why="這四個字是第一版整理者補寫的，摘錄中沒有，已被獨立複核指出並刪除。")]),
    rationale_zh="奧古斯丁的摘錄只說某些誡命關乎內心，沒有說內心應有什麼態度，也沒有寫出是哪些誡命。若接受整理者把它歸屬於馬太 5:38–42，兩者回答相關問題，但規範內容與相容性都無法判定（證據不足）；若不接受，兩邊只在很抽象的層次上都涉及內心（朱熹並未把內心與外在行為對立）。兩種判斷都合理，並列。第一版的互補判斷依據的是「找不到衝突」，第二版定義不接受。補上奧古斯丁較長的原文後值得重新評估。",
    evidence=[I("int.an1436.zhuxi.zhi", "於其所怨者，愛憎取捨，一以至公而無私，所謂直也。", "a"),
              I("int.mt0538.augustine.letter138", "these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men", "b")],
    confidence="medium")

CURRENT["rel.righteousness-over-life"] = dict(
    shared_question_zh=None,
    dimensions=dict(
        comparability=D("thematic_only", "孟子回答「生與義不可兼得時取哪一個」，是第一人稱的價值排序與主動取捨；馬太回答「為義受逼迫的人處境如何、應以什麼態度面對」，是對已受逼迫者的祝福與勸勉，沒有提到生死取捨。兩邊都沒有回答對方的問題，「為義付出代價」是整理者的抽象主題。另外，「義」與 δικαιοσύνη 是否同一概念，兩邊原文都沒有對齊。",
                        O(M610, "二者不可得兼，舍生而取義者也。", "a"), O(MT510, "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης", "b"),
                        ),
        normative_overlap=NA(THEMATIC_NA), compatibility=NA(THEMATIC_NA),
        complementarity=NA(THEMATIC_NA), justification_relation=NA(THEMATIC_NA),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=False, notes_zh="讀法只影響「主題相近」的強弱，不改變摘要（見換一種讀法會怎樣）。"),
    summary=dict(label="thematic_only", status="provisional", candidates=[
        hcand("partial_overlap", "第一版最終判斷：共同核心是「正面看待為義承受代價」（採寬門檻；馬太一側是從祝福推出的，不是明文）。依第二版定義，部分重疊需要雙方各有引文的共同規範內容，這裡沒有。這裡的維度值是整理者把第一版類型映射到第二版的重建，第一版沒有逐維度判斷。", V1_SRC,
              comparability="related_question", normative_overlap="partial", compatibility="compatible",
              complementarity="not_supported", justification_relation="different"),
        hcand("complementary", "第一版三位盲評只給了「互補」這個類型，理由（見第一版紀錄）是兩者沒有共享的核心規範——這正是第二版排除的「找不到衝突＝互補」。這裡的維度值是整理者把第一版類型映射到第二版的重建；第二版盲評之一明說互補缺少正面證據。", V1_BLIND,
              comparability="related_question", normative_overlap="none", compatibility="compatible",
              complementarity="supported", justification_relation="different")]),
    reading=dict(
        side_questions=dict(a_zh="生和義都是我想要的；兩者不能兼得時，取哪一個？",
                            b_zh="為義（以及為「我」）受逼迫、受辱罵的人，處境如何？該以什麼態度面對？"),
        shared_content=[],
        surface_similarities=[
            item("兩邊都出現「義」：孟子的「義」與馬太的 δικαιοσύνη（中文常譯為義）。",
                 O(M610, "義，亦我所欲也", "a"), O(MT510, "ἕνεκεν δικαιοσύνης", "b"),
                 why="孟子本段沒有界定「義」（下文出現「不辨禮義」；朱注以「羞惡之心」解「本心」，屬注釋層）；馬太本段也沒有說明 δικαιοσύνη 的內容。中文同字不等於同一概念。"),
            item("兩邊都談為了義而承受損失。",
                 O(M610, "所惡有甚於死者，故患有所不辟也", "a"), O(MT510, "οἱ δεδιωγμένοι", "b"),
                 why="孟子談的是主動取捨（可以避開的禍患也不避），馬太談的是已經發生的逼迫；馬太沒有說逼迫會致死，也沒有「不可兼得」的抉擇結構。")],
        differences=[
            diff("form", "第一人稱的價值排序與選擇：「舍生而取義」。", "對受逼迫者的祝福（有福）與勸勉（要歡喜）。",
                 O(M610, "舍生而取義者也", "a"), O(MT510, "χαίρετε καὶ ἀγαλλιᾶσθε", "b")),
            diff("justification", "魚與熊掌的類比、反事實推論（若人最想要的是生，為何不用盡手段求生）、一簞食之例；以「人皆有之」為前提。",
                 "以 ὅτι 說明為何有福（天國是他們的）與為何要歡喜（天上的賞賜是大的）；先知前例在論證中的作用，經文未定。",
                 O(M610, "魚，我所欲也；熊掌，亦我所欲也，二者不可得兼，舍魚而取熊掌者也。", "a"),
                 O(M610, "如使人之所欲莫甚於生，則凡可以得生者，何不用也？", "a"),
                 O(MT510, "ὅτι ὁ μισθὸς ὑμῶν πολὺς ἐν τοῖς οὐρανοῖς", "b")),
            diff("consequence", "原文把「失其本心」用在對照案例（為身外之物而受不辨禮義的萬鐘），沒有直接說捨義取生的後果。", "天國與天上的賞賜附在受逼迫的處境上；是福的內容還是將來的賞報，經文未定。",
                 O(M610, "萬鐘則不辨禮義而受之。", "a"), O(MT510, "ὅτι αὐτῶν ἐστιν ἡ βασιλεία τῶν οὐρανῶν", "b"),
                 note="兩者不在同一條「後果」軸上，並列只是為了對照。"),
            diff("worldview", "本段（6A10）的論證沒有提到來世或外在報償（只就本段而言，不涉及整個傳統）。", "以天國與天上的賞賜為框架。")],
        interpretive_variation=[
            var("b", "把「為義受逼迫的人有福」讀成隱含「不可因逼迫而放棄義」的立場（盲評在條件句中提及，兩位本身皆判只有主題相近）", "即使採此讀法，依定義仍不構成相關問題：關聯是從祝福推出的立場，不是一方的問題包含或預設另一方的問題；也仍缺少雙方各有引文的共同規範內容。"),
            var("a", "孟子的「舍生而取義」是第一人稱宣示，「人皆有之」只說人人有此心", "若不把它讀成普遍規範，與馬太的勸勉更難構成同一層次的比較。"),
            var(None, "「義」與 δικαιοσύνη 是否同一概念", "若認為無法對齊，「為義付出代價」這個主題只靠中文同一個「義」字相連，只有主題相近的判斷會更弱；但兩邊各自在回答什麼問題仍然可以判斷，所以不構成無法判定。")],
        cannot_claim=[
            item("孟子與馬太都主張「義重於生命」。", why="馬太本段沒有談生命，也沒有取捨；這是把孟子的立場投射到馬太上。"),
            item("孟子的「義」就是馬太的 δικαιοσύνη。", why="兩邊原文都沒有界定，中文同字不等於同一概念。"),
            item("兩者理由相同。", why="孟子以類比、反事實與事例論證（以人皆有此心為前提）；馬太以天國、賞賜與先知前例說明為何有福、為何要歡喜。")]),
    rationale_zh="依第二版定義，兩邊回答不同的問題：孟子給出生義衝突時的取捨，馬太說為義受逼迫者的處境與應有的態度。「為義付出代價」是整理者的抽象，所以判為只有主題相近（暫定）。第一版的部分重疊與第一版盲評的互補保留為歷史判斷：前者缺少雙方各有引文的共同內容，後者正是把「找不到衝突」當成互補。",
    evidence=[O(M610, "二者不可得兼，舍生而取義者也。", "a"), O(MT510, "μακάριοι οἱ δεδιωγμένοι ἕνεκεν δικαιοσύνης", "b")],
    confidence="medium")

CURRENT["rel.inner-over-outward"] = dict(
    shared_question_zh=None,
    dimensions=dict(
        comparability=D("thematic_only", "論語 2.7 回答「只有供養父母算不算孝」，判準是對父母的「敬」；馬太 6:1–4 回答「行義、施捨可不可以做給人看」，判準是不為讓人看見。前者談對受養者的態度，後者談行為者面對旁觀者的動機；任何一方都沒有回答另一方的問題。「內在重於外在」是整理者的抽象。",
                        O(A27, "不敬，何以別乎？", "a"), O(MT601, "μὴ ποιεῖν ἔμπροσθεν τῶν ἀνθρώπων πρὸς τὸ θεαθῆναι αὐτοῖς", "b"),
                        alts=[("related_question", "若把馬太第 1 節的「你們的義」讀成涵蓋一切義行（包括奉養父母）的總綱，兩邊可算相關問題；但這只表示 B 的規則可以套用在孝上，原文沒有提到孝。", CUR_FROM_BLIND)]),
        normative_overlap=NA(THEMATIC_NA), compatibility=NA(THEMATIC_NA),
        complementarity=NA(THEMATIC_NA), justification_relation=NA(THEMATIC_NA),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=False,
                    notes_zh="「義」取寬讀時，改變的是可比性這一維，摘要會從「只有主題相近」變成「證據不足」，但不會變成互補。δικαιοσύνη 與 WEB 的 charitable giving 是譯本差異。"),
    summary=dict(label="thematic_only", status="provisional", candidates=[
        cand("insufficient_evidence", "把第 1 節的「義」讀成總綱（相關問題）：重疊為無；互補的條件 (3)(4)——兩邊各補一面、合起來不需改寫——在寬讀下無法確認，所以依推導第 9 條得出證據不足。", CUR_FROM_BLIND,
             comparability="related_question", normative_overlap="none", compatibility="compatible",
             complementarity="undetermined", justification_relation="different"),
        hcand("complementary", "第一版整理者的理由是：兩者不衝突、可以並存、互相補充，主題相近但太泛（這個描述其實較接近只有主題相近）；第一版三位盲評判為互補，但沒有記錄理由。這裡的維度值是整理者依推導表倒推出的「導出互補所需的維度」，不是第一版判斷者所做。依第二版定義，「看不出衝突」不等於互補。", V1_SRC + "；" + V1_BLIND,
              comparability="related_question", normative_overlap="none", compatibility="compatible",
              complementarity="supported", justification_relation="different")]),
    reading=dict(
        side_questions=dict(a_zh="現在所謂的孝只是能供養父母；只有供養，算不算孝？",
                            b_zh="行義、施捨時，可以為了讓人看見而做嗎？"),
        shared_content=[],
        surface_similarities=[
            item("表面上容易讀成：兩邊都在說光做出善行還不夠。",
                 O(A27, "今之孝者，是謂能養。", "a"), O(MT601, "πρὸς τὸ θεαθῆναι αὐτοῖς", "b"),
                 why="只有論語 2.7 表示「只有養」不足（以反問句隱含）；馬太限制的是動機與觀眾（不為讓人看見），沒有說善行本身不夠。"),
            item("兩邊都涉及對人的給予：供養父母與施捨（「物質給予」是整理者依朱注「飲食供奉」的概括）。",
                 O(A27, "今之孝者，是謂能養。", "a"), O(MT601, "Ὅταν οὖν ποιῇς ἐλεημοσύνην", "b"),
                 why="對象、關係與所防的錯誤都不同：朱熹集注所引胡氏認為危險是親近恃愛而漸流於不敬；馬太說的是為了得人的榮耀。")],
        differences=[
            diff("form", "對受養者（父母）的態度：要有敬。", "行為者的動機與觀眾：不要為讓人看見而做，要在暗中。",
                 O(A27, "不敬，何以別乎？", "a"), O(MT601, "ὅπως ᾖ σου ἡ ἐλεημοσύνη ἐν τῷ κρυπτῷ", "b")),
            diff("justification", "犬馬的比喻：只有養，無以區別。", "假冒為善者「已經得了他們的賞賜」（他們這樣做是為要得人的榮耀）；暗中察看的父必回報。",
                 O(A27, "至於犬馬，皆能有養", "a"), O(MT601, "ἀπέχουσιν τὸν μισθὸν αὐτῶν", "b"),
                 O(MT601, "ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων", "b"), O(MT601, "ὁ πατήρ σου ὁ βλέπων ἐν τῷ κρυπτῷ ἀποδώσει σοι", "b"))],
        interpretive_variation=[
            var("b", "把第 1 節的「你們的義」（δικαιοσύνη）讀成涵蓋一切義行（包括奉養父母）的總綱", "可比性提高為相關問題；但重疊為無、互補沒有正面證據，摘要變成「證據不足」，不會是互補。")],
        cannot_claim=[
            item("論語的「敬」就是馬太的「不為人看見」。", why="一個是對父母的態度，一個是面對旁觀者的動機，原文沒有把兩者對應。"),
            item("孔子在這章反對為了給人看而行孝。", why="論語本章與所收注疏沒有談旁觀者或名聲。"),
            item("馬太說善行本身不夠。", why="馬太限制的是做善行的動機與方式（不為讓人看見、在暗中）。"),
            item("兩者互補，合起來構成完整的內在德行教導。", why="互補需要先回答同一或相關的問題，並有正面證據；這裡都沒有。"),
            item("兩者相容是經過檢查的結論。", why="沒有共同情境，只能說看不出衝突。")]),
    rationale_zh="兩段回答不同的問題：論語問只有供養算不算孝（要有敬），馬太問行義可不可以做給人看（不可）。「內在重於外在」是整理者替兩者找的共同主題，不是任何一方原則的內容。第一版判為互補，正是把「找不到衝突」當成互補的例子。",
    evidence=[O(A27, "不敬，何以別乎？", "a"), O(MT601, "μὴ ποιεῖν ἔμπροσθεν τῶν ἀνθρώπων πρὸς τὸ θεαθῆναι αὐτοῖς", "b")],
    confidence="medium")

CURRENT["rel.ren-agape"] = dict(
    shared_question_zh=None,
    dimensions=dict(
        comparability=D("thematic_only", "孟子 2A6 的原則句說：凡有四端的人，知道把它們擴充起來會怎樣；馬太 5:44 回答對仇敵與逼迫者該持什麼態度。就兩段現有的原則句看，沒有一方回答另一方的問題，2A6 也沒有提到仇敵或敵對者。把兩者連起來的「仁與愛能推多遠」是整理者的抽象；比較題目只取四端中的惻隱，本身也是整理者的切割。",
                        O(M26, "凡有四端於我者，知皆擴而充之矣", "a"), O(MT543, "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν", "b"),
                        alts=[("related_question", "若依 Legge 把「足以保四海」譯成 love and protect all within the four seas，並讀成擴充後的仁及於所有人，愛仇敵可以視為其中一個特例；但這要把後果句提升為原則，且「愛」只出自英譯，原文作「保」。", f"盲評兩位（{BLIND_RUN}）都提及為最可辯護的另一讀法，但都未採用"),
                              ("undetermined", "惻隱、仁之端與 ἀγάπη 的概念對齊在材料中沒有依據；若認為因此無法判斷兩邊在回答什麼問題，應判無法判定。", "整理者依第一版「概念對應界定不了」的理由推演；第一版本身沒有判可比性")]),
        normative_overlap=NA(THEMATIC_NA), compatibility=NA(THEMATIC_NA),
        complementarity=NA(THEMATIC_NA), justification_relation=NA(THEMATIC_NA),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=False,
                    notes_zh="採 Legge 對後果句的讀法時可比性可能提高；認為概念無法對齊時應判無法判定。這裡採原則句本身已可讀出的問題，不必先解決概念對齊。"),
    summary=dict(label="thematic_only", status="provisional", candidates=[
        hcand("insufficient_evidence", "第一版最終判斷：只靠 2A6 與馬太 5:43–48，無法確認擴充是否及於仇敵，所以相容與互補都無法確認，也界定不了惻隱與 ἀγάπη 的對應。這裡把它映射為「可比性無法判定」，是整理者的重建。", V1_SRC,
              comparability="undetermined"),
        hcand("complementary", "第一版三位盲評只給了「互補」這個類型，沒有逐維度判斷；這裡的維度值是整理者的機械映射。第二版兩位盲評都判只有主題相近，沒有人採用互補。", V1_BLIND,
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
            item("兩段都有普遍性的說法：擴充則「足以保四海」；天父使日頭照惡人也照好人。",
                 O(M26, "苟能充之，足以保四海", "a"), O(MT543, "ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς", "b"),
                 why="一個是擴充後的政治後果，一個是天父不分善惡施予的類比，不是同一種普遍性。")],
        differences=[
            diff("form", "陳述或條件句：凡有四端者，知皆擴而充之，則若火始然、泉始達（勸勉讀法來自 Legge 的祈使譯法與朱注）。", "命令：愛仇敵、為逼迫者禱告。",
                 O(M26, "知皆擴而充之矣", "a"), O(MT543, "προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς", "b")),
            diff("addressee", "凡有四端於我者。", "第二人稱「你們」；本段未界定身分。",
                 O(M26, "凡有四端於我者", "a"), O(MT543, "ἐγὼ δὲ λέγω ὑμῖν", "b")),
            diff("scope", "原則句沒有指明擴充及於何人；例子是陌生孺子將入於井，後果句說「足以保四海」「不足以事父母」。2A6 沒有說擴充是否及於仇敵。", "明指仇敵與逼迫者。",
                 O(M26, "今人乍見孺子將入於井", "a"), O(MT543, "τοὺς ἐχθροὺς ὑμῶν", "b")),
            diff("justification", "人皆有不忍人之心；人有四端，如同有四體。", "天父使日頭照惡人也照好人（連到第 48 節才可讀為效法天父，屬詮釋）；另以稅吏的反問說明只愛那愛你們的人不算過人。",
                 O(M26, "人之有是四端也，猶其有四體也。", "a"), O(MT543, "βρέχει ἐπὶ δικαίους καὶ ἀδίκους", "b"),
                 O(MT543, "ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε;", "b"))],
        interpretive_variation=[
            var("a", "依 Legge 把「足以保四海」讀成擴充後的仁及於所有人", "可比性可能提高為相關問題；這裡不採，因為那是後果句，且原文是「保」不是「愛」。"),
            var(None, "惻隱、仁之端與 ἀγάπη 能否對齊", "若認為無法對齊，可比性應判為無法判定。第一版以這個理由判整體無法判定，但針對的是相容與互補，不是可比性。")],
        cannot_claim=[
            item("孟子的「仁」就是耶穌的「愛」（agape）。", why="兩段文本中沒有任何一句把仁、惻隱與愛連在一起。"),
            item("孟子要人愛仇敵，或耶穌在談人性中的善端。", why="孟子 2A6 沒有提到仇敵；馬太 5:43–48 沒有談人性的發端。"),
            item("兩者互補：一個給動機、一個給對象。", why="這需要改寫其中一方，原文沒有這種分工。")]),
    rationale_zh="孟子 2A6 談擴充自身的四端，馬太 5:44 談對仇敵的態度；就現有的原則句看，兩段回答不同的問題，連結它們的「仁與愛的擴展」是整理者的抽象。若依 Legge 把後果句讀成仁及於所有人，或認為概念無法對齊，結論會不同（見讀法）；這裡採原則句本身可讀出的問題。",
    evidence=[O(M26, "凡有四端於我者，知皆擴而充之矣", "a"), O(MT543, "ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν", "b")],
    confidence="medium")

CURRENT["rel.no-blind-obedience"] = dict(
    shared_question_zh="依從父母（命令或心意）本身，是否就算孝？",
    dimensions=dict(
        comparability=D("same_question", "比較限縮到一個子問題：依從父母本身算不算孝。趙岐的「阿意曲從，陷親不義」直接處理它；朱熹一側是間接處理——他說孔子擔心孟懿子把「從親之令」當成孝，要經整理者推論才成為對子問題的回答。在定義空隙（§7）下仍判為同一問題，因為兩邊的文字都落在這個子問題上。兩邊原則的其餘部分（無違的完整意思、三不孝的另兩項）不在比較範圍內。",
                        I("int.an0205.zhuxi.fanchi", "恐其失指，而以從親之令為孝", "a"), I("int.m4a26.zhaoqi", "阿意曲從，陷親不義", "b"),
                        alts=[("related_question", "看整條原則：朱熹回答「無違」是什麼，趙岐回答哪些行為算不孝；兩個問題沒有誰明確包含誰。照現行定義它其實也不符合「一方包含或預設另一方」，只能算定義空隙下的候選。", f"盲評 claude-sonnet-5-5（{BLIND_RUN}）；整理者補充（盲評 claude-opus-5-5 判同一問題）")]),
        normative_overlap=D("partial", "兩邊都不把單純依從父母直接等同於孝：朱熹說孔子擔心孟懿子以從親之令為孝（「不可把順從當孝」是整理者由此推出的）；趙岐把導致陷親不義的曲從列為不孝。差異：朱熹談的是「親之令」（命令），標準是正面的禮與理；趙岐談的是「阿意曲從」（迎合心意、委曲遷就），以「陷親不義」為成立要件。",
                            alts=[("none", "若不計整理者推出的否定句，朱熹說的只是事親一於禮的正面標準，與趙岐有條件的禁止沒有實質交集。", "整理者（依盲評提出的顧慮推演；兩位盲評實際都判部分重疊）"),
                                  ("undetermined", "朱熹的「理」與趙岐的「義」是否同一標準，需要另加推論才能對齊。", "整理者（依盲評提出的顧慮推演；兩位盲評實際都判部分重疊）")]),
        compatibility=D("compatible", "整理者建構的共同情境：父母的意旨會使其陷於不義。依朱熹，事親以不背於理為準（〔整理者推論〕由此不以從親之令為孝）；依趙岐，曲從而陷親不義是不孝。在這個情境下，兩者的標準都不支持曲從，這需要先對齊「理」與「義」。父母的要求合禮的情境，兩邊文字都沒有直接處理。"),
        complementarity=D("undetermined", "朱熹給出正面的標準（禮、理），趙岐給出不孝的一種情形；但要說兩者互相補足，需要把「不背於理」與「不陷親不義」連起來，兩位注者都沒有這樣做。重疊判為部分，這一維不影響摘要。",
                          alts=[("supported", "朱熹提供判準，趙岐提供反面案例，合起來不需改寫任何一方。", f"盲評 claude-opus-5-5（{BLIND_RUN}）"),
                                ("not_supported", "共同點是重疊，不是各補一面。", f"盲評 claude-sonnet-5-5（{BLIND_RUN}）")]),
        justification_relation=D("undetermined", "趙岐沒有為第一項給理由（「於禮有不孝者三事」只是整份清單的框架）；朱熹的理由是禮即理之節文。",
                                 alts=[("partly_shared", "兩邊都以禮為框架：朱熹「禮，即理之節文也」，趙岐「於禮有不孝者三事」。", f"盲評 claude-opus-5-5（{BLIND_RUN}）")]),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=True,
                    notes_zh="趙岐的不孝只在「陷親不義」時成立；若改用論語 2.5 的字面讀法（Legge：not being disobedient），結論需要重新檢查。"),
    summary=dict(label="partial_overlap", status="provisional", candidates=[
        cand("insufficient_evidence", "若不計整理者從朱注推出的否定句，或認為「理」與「義」無法對齊，重疊只能判為無或無法判定，摘要變成證據不足。", "整理者（依盲評提出的顧慮推演）",
             normative_overlap="undetermined", complementarity="undetermined")]),
    reading=dict(
        side_questions=dict(a_zh="孔子答孟懿子「無違」，是什麼意思？（朱熹的讀法）",
                            b_zh="孟子說「不孝有三」，是哪三項？（趙岐注，經朱熹集注轉引）"),
        shared_content=[item("兩邊都不把單純依從父母直接等同於孝：朱熹說孔子擔心孟懿子會錯意、以從親之令為孝（「不可把順從當孝」是整理者由此推出的）；趙岐把迎合父母、使父母陷於不義的曲從列為不孝。",
                             I("int.an0205.zhuxi.fanchi", "恐其失指，而以從親之令為孝", "a"),
                             I("int.m4a26.zhaoqi", "阿意曲從，陷親不義，一也", "b"),
                             why="「依從父母」是整理者對「從親之令」與「阿意曲從」的概括；兩者並不相同（見差異）。")],
        surface_similarities=[
            item("兩邊都以「禮」為框架。", C(A25, "禮，即理之節文也。", "a"), I("int.m4a26.zhaoqi", "於禮有不孝者三事", "b"),
                 why="朱熹以禮為事親的標準並說明禮與理的關係；趙岐只用「於禮」作為列舉的框架，沒有說明禮的內容。用法是否相同無法判定。")],
        differences=[
            diff("addressee", "對象是「親之令」：父母的命令。", "對象是「阿意曲從」：迎合父母心意、委曲遷就（「阿」「曲」本身帶貶義）。",
                 I("int.an0205.zhuxi.fanchi", "恐其失指，而以從親之令為孝", "a"), I("int.m4a26.zhaoqi", "阿意曲從", "b")),
            diff("form", "對「無違」的正面詮釋，加上說明孔子為何告訴樊遲。", "不孝清單三項中的第一項；趙注另說三者之中以無後為最重。",
                 I("int.an0205.zhuxi.wuwei", "無違，謂不背於理。", "a"), C(M426, "三者之中，無後為大。", "b")),
            diff("scope", "涵蓋生、死、葬、祭整個事親過程。", "只在「陷親不義」時成立；另有不為祿仕、不娶無子兩項。",
                 I("int.m4a26.zhaoqi", "家貧親老，不為祿仕，二也", "b"))],
        interpretive_variation=[
            var("a", "論語 2.5 依 Legge 的字面讀法：「無違」是不違抗（not being disobedient）", "與朱熹「防誤作從親之令」的方向不同；是否與趙岐衝突，需要另外檢查。", "clm.an0205.a"),
            var("b", "把「阿意曲從」讀成順從本身就是不孝", "比趙岐的條件式（陷親不義）更強，與朱熹「事之以禮」的強度不同。")],
        cannot_claim=[
            item("朱熹與趙岐一致主張不要順從父母。", why="朱熹的否定面是整理者的推論；趙岐的禁止只限「陷親不義」。"),
            item("朱熹注論語時採用了趙岐的三不孝。", why="兩條出自不同章節，朱熹在孟子處只引「趙氏曰」，沒有就第一項表態。"),
            item("兩個詮釋社群各自獨立得出相同結論。", why="趙岐的說法本輪只見於朱熹集注的轉引，兩條材料都經朱熹之手，獨立性有限。")]),
    rationale_zh="同一傳統內兩條不同來源的讀法，在「依從父母本身算不算孝」這個子問題上方向一致：朱熹說孔子擔心孟懿子以從親之令為孝，趙岐把曲從而陷親不義列為不孝。但兩邊說的對象不同（命令／迎合心意），趙岐有條件，朱熹的否定面是整理者推出的，而且趙岐說只經朱熹集注轉引、獨立性有限，所以標為暫定的部分重疊。",
    evidence=[I("int.an0205.zhuxi.fanchi", "恐其失指，而以從親之令為孝", "a"), I("int.m4a26.zhaoqi", "阿意曲從，陷親不義", "b")],
    confidence="medium")

CURRENT["rel.marong-jiushuo"] = dict(
    shared_question_zh="「父母唯其疾之憂」所說的孝，是要子女怎樣？",
    dimensions=dict(
        comparability=D("same_question", "兩邊都在注解同一句經文，都把「其」讀成子女，直接回答同一個問題。",
                        O(A26, "父母唯其疾之憂", "a"), O(A26, "父母唯其疾之憂", "b")),
        normative_overlap=D("partial", "逐項看：行為或態度——共同點是不為非或不陷於不義，範圍可能不同（爭點，見下）；對象——子女；條件——都沒有附加條件；強度——「言孝子……」的描述與「乃可謂孝」的判準，都把只剩疾病之憂當作孝的要求，看不出強度差異。可能的實質差異在行為範圍：馬融說「不妄爲非」，若「妄」是限定語（任意、輕率），排除的只是任意妄為的過失；舊說說「不以其陷於不義為憂」，「陷」可能包括非出於自身作為而落入不義的處境。描述句與判準句的語式差異，本身不足以排除「相同」。",
                            I("int.an0206.marong", "言孝子不妄爲非唯疾病然後使父母憂", "a"),
                            I("int.an0206.jiushuo", "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。", "b"),
                            status="contested",
                            alts=[("same", "若「妄」不構成限定，而且「爲非」與「陷於不義」的範圍相同（「陷」不另外涵蓋非出於自身作為的情形），四項都相同。", f"整理者（第二版），依盲評提示（claude-sonnet-5-5 明言 same 可辯護；claude-opus-5-5 以條件句提及）")]),
        compatibility=D("compatible", "兩邊要求的方向一致，任何情境下遵行一方都不妨礙另一方。"),
        complementarity=D("not_supported", "兩邊處理同一個面向；不論差異算實質或措辭，都沒有一方補上另一方沒談的內容。"),
        justification_relation=D("undetermined", "兩邊都沒有給理由。"),
    ),
    dependence=dict(interpretation_dependent=True, context_dependent=False, notes_zh="取決於「妄」字是否構成限定，以及「陷於不義」的範圍。"),
    summary=dict(label=None, status="contested", candidates=[
        cand("partial_overlap", "把「妄」讀成限定語，或認為「陷於不義」涵蓋非出於自身作為的情形：兩邊行為範圍可能不同。第二版兩位盲評也判部分重疊，但理由較寬（含語式與表述角度，本紀錄認為這兩項不足以排除相同）。", "整理者（第二版）；" + BLIND_SRC),
        cand("equivalent", "「妄」不構成限定，且「爲非」與「陷於不義」範圍相同：差異只是措辭。", "整理者（第二版），依盲評提示", normative_overlap="same"),
        hcand("equivalent", "第一版判為等價，理由是「爲非」與「不義」在此處看不出可辨的實質範圍差別，「妄」當作用語差異處理；第一版三位盲評也判等價（沒有記錄理由）。", V1_SRC + "；" + V1_BLIND, normative_overlap="same")]),
    reading=dict(
        side_questions=dict(a_zh="孟武伯問孝，孔子說「父母唯其疾之憂」：這句話要孝子怎樣？（馬融注）",
                            b_zh="同一句話：怎樣才算孝？（朱熹所記的舊說）"),
        shared_content=[
            item("兩邊都以子女「不做或不陷於不好的事」作為父母不必為此擔憂的條件；「妄爲非」與「陷於不義」是否同範圍，見差異。",
                 I("int.an0206.marong", "言孝子不妄爲非", "a"), I("int.an0206.jiushuo", "人子能使父母不以其陷於不義為憂", "b")),
            item("能讓父母擔憂的，只剩子女的疾病。",
                 I("int.an0206.marong", "唯疾病然後使父母憂", "a"), I("int.an0206.jiushuo", "而獨以其疾為憂", "b"))],
        surface_similarities=[],
        differences=[
            diff("scope", "「不妄爲非」：若「妄」是限定語（任意、輕率），只排除任意妄為的過失。", "「不以其陷於不義為憂」：不限於出於輕率。",
                 I("int.an0206.marong", "不妄爲非", "a"), I("int.an0206.jiushuo", "陷於不義", "b"),
                 note="「妄」「陷」的字義是整理者的訓解，注文本身沒有解釋；這個差異是否改變範圍，正是本筆的爭點。"),
            diff("form", "描述孝子的樣子（「言孝子……」）。", "給出孝的判準（「乃可謂孝」）。",
                 I("int.an0206.marong", "言孝子", "a"), I("int.an0206.jiushuo", "乃可謂孝", "b"),
                 note="語式差異本身不足以排除「相同」，列出供讀者參考。")],
        interpretive_variation=[
            var("a", "「妄」只是慣用語，不構成限定", "若同時「陷於不義」與「爲非」範圍相同，重疊升為「相同」，摘要變成真正等價。", "clm.an0206.b"),
            var("b", "「陷於不義」包括非出於自身作為而落入不義的處境（例如被牽連）", "舊說的範圍比「爲非」寬，部分重疊更確定。", "clm.an0206.c")],
        cannot_claim=[
            item("朱熹所記的「舊說」就是馬融注，或出自馬融。", why="舊說未具名，材料中看不到兩者的傳承關係。"),
            item("朱熹認為舊說比他的主說好。", why="朱熹只評「亦通」，並把自己的讀法放在前面。"),
            item("兩邊任一方的讀法就是經文的本意。", why="經文沒有「不義」或「非」，是注文補入的。")]),
    rationale_zh="兩條同一傳統內、不同來源的讀法，核心內容一致：子女不做或不陷於不好的事，使父母擔憂的只剩疾病。是否「真正等價」主要取決於兩點：馬融「不妄爲非」的「妄」是否構成限定，以及「陷於不義」是否涵蓋非出於自身作為的情形。若兩者都否，差異只是措辭，是真正等價；否則是部分重疊。兩者都保留。",
    evidence=[I("int.an0206.marong", "言孝子不妄爲非唯疾病然後使父母憂", "a"),
              I("int.an0206.jiushuo", "人子能使父母不以其陷於不義為憂，而獨以其疾為憂，乃可謂孝。", "b")],
    confidence="medium")


REASONS = {
    "rel.golden-rule": "第二版重新評估：「以己意為準」算不算共同規範內容有合理分歧，部分重疊、互補、證據不足三個候選並列。",
    "rel.injury-kindness": "第二版重新評估：類型不變；重疊改為無法判定，張力依讀法而定。",
    "rel.zhi-inward": "第二版重新評估：互補缺乏正面證據；證據不足與只有主題相近並列（取決於奧古斯丁摘錄的經節歸屬）。",
    "rel.righteousness-over-life": "第二版重新評估：兩邊回答不同問題，判為只有主題相近（暫定）；第一版的部分重疊與互補保留為歷史判斷。",
    "rel.inner-over-outward": "第二版重新評估：只有主題相近；第一版的互補是把「沒有衝突」當成互補。",
    "rel.ren-agape": "第二版重新評估：只有主題相近；「無法判定」一詞拆分後，原理由屬次一層問題。",
    "rel.no-blind-obedience": "第二版重新評估：類型不變；可比性判為同一問題（限縮到子問題，相關問題列為替代），標為暫定。",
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


V1_GENERIC = "（第二階段補註：此盲評依第一版類型定義進行，「與整理者判斷一致」指的是第一版判斷（見 history），不代表目前的結論；第二版盲評見 independent_checks_v2。）"
V1_CHECK_NOTES = {
    "rel.injury-kindness": "（第二階段補註：盲評時馬太一側含 WEB 異文「善待恨你們的人」等，這可能強化張力判斷；整理後已移除，這次盲評對現行版本的參考價值有限。）",
}


def annotate_v1_check(rid: str, ic: dict | None) -> dict | None:
    """Phase-1 blind-check records are kept; phase-2 remarks are appended and marked, never replacing text."""
    if ic is None:
        return ic
    out = dict(ic)
    note = out.get("note_zh") or ""
    note = note.replace("判斷方向不受影響。", "判斷方向不受影響（第一版當時的說法，已由下方補註撤回）。")
    note = note.replace("整理者判部分重疊（以「義重於自身安全」為共同核心）", "整理者判部分重疊（第一版第三輪前以「義重於自身安全」為共同核心；第一版最終改為「正面看待為義承受代價」，第二版改判只有主題相近）")
    note = note.replace("整理者判無法判定（「仁」與「愛」的概念對齊需要本輪語料之外的段落）", "整理者判無法判定（此處轉述的理由寫於第一版第三輪修訂前；第一版最終理由是：只靠兩段文本無法確認擴充是否及於仇敵，也界定不了惻隱與 ἀγάπη 的對應）")
    out["note_zh"] = note + V1_CHECK_NOTES.get(rid, "") + V1_GENERIC
    return out


QUESTION_OVERRIDES = {   # phase-1 titles that stated an inference as fact; the old title is kept in history
    "rel.injury-kindness": "孔子對「以德報怨」反問「何以報德？」，耶穌要人「愛仇敵」——兩者衝突嗎？",
    "rel.zhi-inward": "在詮釋層比較：朱熹的「直＝至公無私」與奧古斯丁對（整理者歸屬於）馬太 5:38–42 的「內在心態」讀法，是什麼關係？",
    "rel.no-blind-obedience": "（傳統內部）朱熹讀論語「無違」與趙岐列「三不孝」（經朱熹轉引），對「依從父母」的看法一致嗎？",
    "rel.marong-jiushuo": "（傳統內部）馬融說與朱熹所記「舊說」是同一個讀法嗎？",
}


def main() -> None:
    v1 = json.loads(subprocess.check_output(["git", "-C", str(ROOT), "show", f"{V1_COMMIT}:data/relations.json"]))
    blind = blind_v2()
    rels = []
    for r in v1["relations"]:
        cur = dict(CURRENT[r["id"]])
        cur.update(assessed_by=BY, date=DATE)
        rels.append({
            "id": r["id"], "a": r["a"], "b": r["b"], "question_zh": QUESTION_OVERRIDES.get(r["id"], r["question_zh"]),
            "schema_version": 2, "status": "assessed", "current": cur,
            "independent_check": annotate_v1_check(r["id"], r["independent_check"]),
            "independent_checks_v2": [{
                "method_zh": "盲評（第二版定義）：評估者只看到定義、兩筆主張與來源，看不到任何先前判斷；逐維度判斷。結果作為論證參考，不作為投票。",
                "workflow_run_id": BLIND_RUN, "date": DATE, "assessments": blind[r["id"]]}],
            "history": [{"version": 1, "superseded_on": DATE, "reason_zh": REASONS[r["id"]],
                         "assessment": r["assessment"],
                         **({"question_zh": r["question_zh"]} if r["id"] in QUESTION_OVERRIDES else {})}],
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

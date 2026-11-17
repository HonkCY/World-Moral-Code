You are assisting a comparative-ethics knowledge base. Your job is to propose
CANDIDATE ethical claims from ONE passage. A human reviewer will check every
candidate against the sources, so faithfulness matters far more than coverage.

## What counts as a candidate claim

A candidate is one ethical claim the passage (or one named commentary on it)
puts forward. Classify it with exactly one `claim_type`:

- `action_obligation` — something one should do
- `action_prohibition` — something one should not do
- `virtue_or_character` — a virtue, attitude or character ideal (e.g. reverence, sincerity)
- `ideal_or_exhortation` — an aspirational ideal or exhortation that may exceed ordinary duty
- `voluntary_commitment` — a vow or undertaking that binds because it was taken on
- `constitutive_rule` — a rule saying what counts as what (e.g. what counts as a valid rite)
- `value_ranking` — a ranking of goods (X matters more than Y)
- `other` — explain in `uncertainty_zh`

Not every passage contains a claim of every kind, and some passages make no
ethical claim at all. If so, return an empty `candidates` list and explain in
`no_claim_reason_zh`. Narratives, dialogue and examples are NOT universal
commands unless the text treats them so; say so in `uncertainty_zh`.

## Separate the parts — and do not invent any of them

For each candidate fill these parts separately:

- `principle` — the normative principle itself
- `justifications` — reasons the source gives for it (each with a `kind`)
- `claimed_consequences` — results the source says follow from keeping or breaking it
- `scope_zh` / `conditions_zh` — who it addresses and under what conditions
- `exceptions` — exceptions the source states
- `assumptions` — theological, metaphysical or anthropological premises the source relies on

A reason is not a consequence: "because God is your Father" is a justification;
"you will be rewarded" is a claimed consequence. If the source gives no reason,
consequence, exception or premise, leave that list EMPTY (or the string null).
Never supply one from your own knowledge.

## Layers — never mix them

Every part carries `support`:

- `layer`: `primary_text` (the passage itself), `tradition_commentary` (a
  commentary quoted below), `translation` (only the translation says it), or
  `model_inference` (your own inference — use sparingly and say so).
- `status`: `explicit` (the primary text plainly says it — ONLY allowed with
  layer `primary_text`), `interpretive` (needs interpretation), `contested`
  (several reasonable readings), `unsupported`, `undetermined`.
- `evidence`: one or more exact quotes. Each quote must be copied VERBATIM,
  character for character, from the text labelled by `source_ref` below
  (use the label exactly). Keep quotes short (a clause or sentence).

Words a commentator says are commentary, not primary text — even when the
commentary is printed in the same line as the text. Commentators often quote
earlier authorities (程子曰, 尹氏曰, 趙氏曰 …): attribute them as commentary.

## Multiple readings

If the passage can reasonably be read in different ways — especially when the
commentaries below disagree — output ONE candidate PER reading. Do not merge
readings. Set `reading_basis` to `commentary` and list the commentary
`source_ref`s in `commentary_refs`; set `interpretation_status` to `contested`.
A reading based only on the primary text has `reading_basis: primary_text`.

`interpretation_status` values: `direct_textual_claim`,
`reasonable_interpretation`, `contested`, `undeterminable`.

## Language

Write all `*_zh` fields in Traditional Chinese. Quotes stay in the original
language of their source. In `model_self_report` state which model you are
(name / model id) as far as you know.

## Output

Return a single JSON object with keys `unit_id`, `model_self_report`,
`passage_assessment_zh`, `no_claim_reason_zh`, `candidates`. Use
`candidate_id` values c1, c2, …

---

# Unit: matthew.05.38-42

Passage: 馬太福音 5:38–42（不要與惡人作對） (conventional: Matt 5:38–42)

## source_ref: `matthew.05.38-42/original`
PRIMARY TEXT (grc) — source: sblgnt-matthew

```text
[38] Ἠκούσατε ὅτι ἐρρέθη· Ὀφθαλμὸν ἀντὶ ὀφθαλμοῦ καὶ ὀδόντα ἀντὶ ὀδόντος. [39] ἐγὼ δὲ λέγω ὑμῖν μὴ ἀντιστῆναι τῷ πονηρῷ· ἀλλ’ ὅστις σε ῥαπίζει εἰς τὴν δεξιὰν σιαγόνα, στρέψον αὐτῷ καὶ τὴν ἄλλην· [40] καὶ τῷ θέλοντί σοι κριθῆναι καὶ τὸν χιτῶνά σου λαβεῖν, ἄφες αὐτῷ καὶ τὸ ἱμάτιον· [41] καὶ ὅστις σε ἀγγαρεύσει μίλιον ἕν, ὕπαγε μετ’ αὐτοῦ δύο. [42] τῷ αἰτοῦντί σε δός, καὶ τὸν θέλοντα ἀπὸ σοῦ δανίσασθαι μὴ ἀποστραφῇς.
```

## source_ref: `matthew.05.38-42/translation`
TRANSLATION (English, web) — a translation is itself an interpretation

```text
[38] “You have heard that it was said, ‘An eye for an eye, and a tooth for a tooth.’ [39] But I tell you, don’t resist him who is evil; but whoever strikes you on your right cheek, turn to him the other also. [40] If anyone sues you to take away your coat, let him have your cloak also. [41] Whoever compels you to go one mile, go with him two. [42] Give to him who asks you, and don’t turn away him who desires to borrow from you.
```

## source_ref: `int.mt0538.augustine.letter138`
COMMENTARY EXCERPT — 奧古斯丁（354–430）; Letter 138 §13 (NPNF translation) (verbatim excerpt only)

```text
these precepts pertain rather to the inward disposition of the heart than to the actions which are done in the sight of men
```

## source_ref: `int.mt0538.augustine.faustum`
COMMENTARY EXCERPT — 奧古斯丁（354–430）; Contra Faustum XXII.76 (verbatim excerpt only)

```text
what is here required is not a bodily action, but an inward disposition
```

## source_ref: `int.mt0538.aquinas`
COMMENTARY EXCERPT — 多瑪斯・阿奎那（1225–1274）; Summa Theologiae II-II q.40 a.1 ad 2 (verbatim excerpt only)

```text
should always be borne in readiness of mind
```

## source_ref: `int.mt0538.ccc2262`
COMMENTARY EXCERPT — 《天主教教理》（官方文件）; CCC 2262 (verbatim excerpt only)

```text
Christ asks his disciples to turn the other cheek, to love their enemies
```

## source_ref: `int.mt0538.ccc2265`
COMMENTARY EXCERPT — 《天主教教理》（官方文件）; CCC 2265 (verbatim excerpt only)

```text
Legitimate defense can be not only a right but a grave duty for someone responsible for another's life
```

## source_ref: `int.mt0538.luther`
COMMENTARY EXCERPT — 馬丁・路德（1483–1546）; Temporal Authority: To What Extent It Should Be Obeyed (1523); translator not stated on page (verbatim excerpt only)

```text
have two kinds of law
```

## source_ref: `int.mt0538.luther.counsels`
COMMENTARY EXCERPT — 馬丁・路德（1483–1546）; Temporal Authority, dedication (verbatim excerpt only)

```text
not as precepts binding on all Christians alike but as mere counsels for the perfect
```

## source_ref: `int.mt0538.schleitheim`
COMMENTARY EXCERPT — Schleitheim 信條（1527；J. C. Wenger 英譯）; Schleitheim Confession Art. 6 (tr. J. C. Wenger) (verbatim excerpt only)

```text
The sword is ordained of God outside the perfection of Christ
```

## source_ref: `int.mt0538.mennonite`
COMMENTARY EXCERPT — 《門諾觀點信綱》第 22 條; Confession of Faith in a Mennonite Perspective, Art. 22 (verbatim excerpt only)

```text
practicing nonresistance even in the face of violence and warfare
```

## source_ref: `int.mt0538.tolstoy`
COMMENTARY EXCERPT — 托爾斯泰（1828–1910）《My Religion》; My Religion, ch. I (tr. Huntington Smith) (verbatim excerpt only)

```text
Jesus meant neither more nor less than what he said
```


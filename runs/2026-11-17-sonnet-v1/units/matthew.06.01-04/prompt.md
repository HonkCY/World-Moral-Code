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

# Unit: matthew.06.01-04

Passage: 馬太福音 6:1–4（暗中施捨） (conventional: Matt 6:1–4)

## source_ref: `matthew.06.01-04/original`
PRIMARY TEXT (grc) — source: sblgnt-matthew

```text
[1] Προσέχετε δὲ τὴν δικαιοσύνην ὑμῶν μὴ ποιεῖν ἔμπροσθεν τῶν ἀνθρώπων πρὸς τὸ θεαθῆναι αὐτοῖς· εἰ δὲ μή γε, μισθὸν οὐκ ἔχετε παρὰ τῷ πατρὶ ὑμῶν τῷ ἐν τοῖς οὐρανοῖς. [2] Ὅταν οὖν ποιῇς ἐλεημοσύνην, μὴ σαλπίσῃς ἔμπροσθέν σου, ὥσπερ οἱ ὑποκριταὶ ποιοῦσιν ἐν ταῖς συναγωγαῖς καὶ ἐν ταῖς ῥύμαις, ὅπως δοξασθῶσιν ὑπὸ τῶν ἀνθρώπων· ἀμὴν λέγω ὑμῖν, ἀπέχουσιν τὸν μισθὸν αὐτῶν. [3] σοῦ δὲ ποιοῦντος ἐλεημοσύνην μὴ γνώτω ἡ ἀριστερά σου τί ποιεῖ ἡ δεξιά σου, [4] ὅπως ᾖ σου ἡ ἐλεημοσύνη ἐν τῷ κρυπτῷ· καὶ ὁ πατήρ σου ὁ βλέπων ἐν τῷ κρυπτῷ ἀποδώσει σοι.
```

## source_ref: `matthew.06.01-04/translation`
TRANSLATION (English, web) — a translation is itself an interpretation

```text
[1] “Be careful that you don’t do your charitable giving before men, to be seen by them, or else you have no reward from your Father who is in heaven. [2] Therefore when you do merciful deeds, don’t sound a trumpet before yourself, as the hypocrites do in the synagogues and in the streets, that they may get glory from men. Most certainly I tell you, they have received their reward. [3] But when you do merciful deeds, don’t let your left hand know what your right hand does, [4] so that your merciful deeds may be in secret, then your Father who sees in secret will reward you openly.
```


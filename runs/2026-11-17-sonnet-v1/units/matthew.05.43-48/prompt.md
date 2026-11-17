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

# Unit: matthew.05.43-48

Passage: 馬太福音 5:43–48（要愛你們的仇敵） (conventional: Matt 5:43–48)

## source_ref: `matthew.05.43-48/original`
PRIMARY TEXT (grc) — source: sblgnt-matthew

```text
[43] Ἠκούσατε ὅτι ἐρρέθη· Ἀγαπήσεις τὸν πλησίον σου καὶ μισήσεις τὸν ἐχθρόν σου. [44] ἐγὼ δὲ λέγω ὑμῖν, ἀγαπᾶτε τοὺς ἐχθροὺς ὑμῶν καὶ προσεύχεσθε ὑπὲρ τῶν διωκόντων ὑμᾶς· [45] ὅπως γένησθε υἱοὶ τοῦ πατρὸς ὑμῶν τοῦ ἐν οὐρανοῖς, ὅτι τὸν ἥλιον αὐτοῦ ἀνατέλλει ἐπὶ πονηροὺς καὶ ἀγαθοὺς καὶ βρέχει ἐπὶ δικαίους καὶ ἀδίκους. [46] ἐὰν γὰρ ἀγαπήσητε τοὺς ἀγαπῶντας ὑμᾶς, τίνα μισθὸν ἔχετε; οὐχὶ καὶ οἱ τελῶναι τὸ αὐτὸ ποιοῦσιν; [47] καὶ ἐὰν ἀσπάσησθε τοὺς ἀδελφοὺς ὑμῶν μόνον, τί περισσὸν ποιεῖτε; οὐχὶ καὶ οἱ ἐθνικοὶ τὸ αὐτὸ ποιοῦσιν; [48] Ἔσεσθε οὖν ὑμεῖς τέλειοι ὡς ὁ πατὴρ ὑμῶν ὁ οὐράνιος τέλειός ἐστιν.
```

## source_ref: `matthew.05.43-48/translation`
TRANSLATION (English, web) — a translation is itself an interpretation

```text
[43] “You have heard that it was said, ‘You shall love your neighbor

and hate your enemy.’ [44] But I tell you, love your enemies, bless those who curse you, do good to those who hate you, and pray for those who mistreat you and persecute you, [45] that you may be children of your Father who is in heaven. For he makes his sun to rise on the evil and the good, and sends rain on the just and the unjust. [46] For if you love those who love you, what reward do you have? Don’t even the tax collectors do the same? [47] If you only greet your friends, what more do you do than others? Don’t even the tax collectors
do the same? [48] Therefore you shall be perfect, just as your Father in heaven is perfect.
```


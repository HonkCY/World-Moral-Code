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

# Unit: analects.02.05

Passage: 論語・為政（孟懿子問孝） (conventional: 2.5, legge: II.5)

## source_ref: `analects.02.05/original`
PRIMARY TEXT (lzh) — source: ws-lunyu-jizhu-1

```text
孟懿子問孝。子曰：「無違。」樊遲御，子告之曰：「孟孫問孝於我，我對曰『無違』。」樊遲曰：「何謂也？」子曰：「生，事之以禮；死，葬之以禮，祭之以禮。」
```

## source_ref: `analects.02.05/zhuxi-commentary`
COMMENTARY — 朱熹《集注》 printed with this edition (Zhu Xi, 12th c.; it also quotes earlier authorities such as 程子、尹氏、胡氏、趙氏). One paragraph per printed note.

```text
孟懿子，魯大夫仲孫氏，名何忌。無違，謂不背於理。
樊遲，孔子弟子，名須。御，為孔子御車也。孟孫，即仲孫也。夫子以懿子未達而不能問，恐其失指，而以從親之令為孝，故語樊遲以發之。
生事葬祭，事親之始終具矣。禮，即理之節文也。人之事親，自始至終，一於禮而不苟，其尊親也至矣。是時三家僭禮，故夫子以是警之，然語意渾然，又若不專為三家發者，所以為聖人之言也。◯ 胡氏曰：「人之欲孝其親，心雖無窮，而分則有限。得為而不為，與不得為而為之，均於不孝。所謂以禮者，為其所得為者而已矣。」
```

## source_ref: `analects.02.05/translation`
TRANSLATION (English, james-legge) — a translation is itself an interpretation

```text
Chapter V. 1. Mang I asked what filial piety was. The Master said, "It is not being disobedient." 2. Soon after, as Fan Ch'ih was driving him, the Master told him, saying, "Mang-sun asked me what filial piety was, and I answered him,—'not being disobedient.'" 3. Fan Ch'ih said, "What did you mean?" The Master replied, "That parents, when alive, be served according to propriety; that, when dead, they should be buried according to propriety; and that they should be sacrificed to according to propriety."
```


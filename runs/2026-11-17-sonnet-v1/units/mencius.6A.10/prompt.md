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

# Unit: mencius.6A.10

Passage: 孟子・告子上（魚與熊掌） (conventional: 6A10)

## source_ref: `mencius.6A.10/original`
PRIMARY TEXT (lzh) — source: ws-mengzi-jizhu-11

```text
孟子曰：「魚，我所欲也；熊掌，亦我所欲也，二者不可得兼，舍魚而取熊掌者也。生，亦我所欲也；義，亦我所欲也，二者不可得兼，舍生而取義者也。生亦我所欲，所欲有甚於生者，故不為苟得也；死亦我所惡，所惡有甚於死者，故患有所不辟也。如使人之所欲莫甚於生，則凡可以得生者，何不用也？使人之所惡莫甚於死者，則凡可以辟患者，何不為也？由是則生而有不用也，由是則可以辟患而有不為也。是故所欲有甚於生者，所惡有甚於死者，非獨賢者有是心也，人皆有之，賢者能勿喪耳。一簞食，一豆羹，得之則生，弗得則死。嘑爾而與之，行道之人弗受；蹴爾而與之，乞人不屑也。萬鐘則不辨禮義而受之。萬鐘於我何加焉？為宮室之美、妻妾之奉、所識窮乏者得我與？鄉為身死而不受，今為宮室之美為之；鄉為身死而不受，今為妻妾之奉為之；鄉為身死而不受，今為所識窮乏者得我而為之，是亦不可以已乎？此之謂失其本心。」
```

## source_ref: `mencius.6A.10/zhuxi-commentary`
COMMENTARY — 朱熹《集注》 printed with this edition (Zhu Xi, 12th c.; it also quotes earlier authorities such as 程子、尹氏、胡氏、趙氏). One paragraph per printed note.

```text
舍，上聲。魚與熊掌皆美味，而熊掌尤美也。
惡、辟，皆去聲，下同。釋所以舍生取義之意。得，得生也。欲生惡死者，雖眾人利害之常情；而欲惡有甚於生死者，乃秉彝義理之良心，是以欲生而不為苟得，惡死而有所不避也。
設使人無秉彝之良心，而但有利害之私情，則凡可以偷生免死者，皆將不顧禮義而為之矣。
由其必有秉彝之良心，是以其能舍生取義如此。
喪，去聲。羞惡之心，人皆有之，但眾人汨於利欲而忘之，惟賢者能存之而不喪耳。
食，音嗣。嘑，呼故反。蹴，子六反。豆，木器也。嘑，咄啐之貌。行道之人，路中凡人也。蹴，踐踏也。乞人，丐乞之人也。不屑，不以為潔也。言雖欲食之急而猶惡無禮，有寧死而不食者。是其羞惡之本心，欲惡有甚於生死者，人皆有之也。
為，去聲。與，平聲。萬鐘於我何加，言於我身無所增益也。所識窮乏者得我，謂所知識之窮乏者感我之惠也。上言人皆有羞惡之心，此言眾人所以喪之。由此三者，蓋理義之心雖曰固有，而物慾之蔽，亦人所易昏也。
鄉、為，並去聲。為之之為，並如字。言三者身外之物，其得失比生死為甚輕。鄉為身死猶不肯受嘑蹴之食，今乃為此三者而受無禮義之萬鐘，是豈不可以止乎？本心，謂羞惡之心。此章言羞惡之心，人所固有。或能決死生於危迫之際，而不免計豐約於宴安之時，是以君子不可頃刻而不省察於斯焉。
```

## source_ref: `mencius.6A.10/translation`
TRANSLATION (English, james-legge) — a translation is itself an interpretation

```text
Mencius said, 'I like fish, and I also like bear's paws. If I cannot have the two together, I will let the fish go, and take the bear's paws. So, I like life, and I also like righteousness. If I cannot keep the two together, I will let life go, and choose righteousness. I like life indeed, but there is that which I like more than life, and therefore, I will not seek to possess it by any improper ways. I dislike death indeed, but there is that which I dislike more than death, and therefore there are occasions when I will not avoid danger. If among the things which man likes there were nothing which he liked more than life, why should he not use every means by which he could preserve it? If among the things which man dislikes there were nothing which he disliked more than death, why should he not do everything by which he could avoid danger? There are cases when men by a certain course might preserve life, and they do not employ it; when by certain things they might avoid danger, and they will not do them. Therefore, men have that which they like more than life, and that which they dislike more than death. They are not men of distinguished talents and virtue only who have this mental nature. All men have it; what belongs to such men is simply that they do not lose it. Here are a small basket of rice and a platter of soup, and the case is one in which the getting them will preserve life, and the want of them will be death; if they are offered with an insulting voice, even a tramper will not receive them, or if you first tread upon them, even a beggar will not stoop to take them. And yet a man will accept of ten thousand zhong, without any consideration of propriety or righteousness. What can the ten thousand chung add to him? When he takes them, is it not that he may obtain beautiful mansions, that he may secure the services of wives and concubines, or that the poor and needy of his acquaintance may be helped by him? In the former case the offered bounty was not received, though it would have saved from death, and now the emolument is taken for the sake of beautiful mansions. The bounty that would have preserved from death was not received, and the emolument is taken to get the service of wives and concubines. The bounty that would have saved from death was not received, and the emolument is taken that one's poor and needy acquaintance may be helped by him. Was it then not possible likewise to decline this? This is a case of what is called "Losing the proper nature of one's mind."'
```


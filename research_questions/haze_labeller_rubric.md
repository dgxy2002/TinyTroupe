# Haze labeller: rubric `haze-label-v1` (drafted 2026-12-06, before any labelling)

One labeller for real YouTube comments and simulated HS8 posts (plan `haze_plan_hs8.md`, sections 4-5). It sees each
text with only the country it was posted in. It is not told whether a text is real or simulated, and it gets no
video title, news item or date. Every label comes from the text itself, so real and simulated texts are labelled the
same way.

The prompt the labeller receives is the block between the two `PROMPT` markers below. `tools/haze_labeller.py` reads
it from this file, so this file is the single source. Any change to the prompt means a new version name, and every
compared text must then be labelled again. **The raw comments are deleted by 4 Jan 2027, so after that date the
version used for the real comments is final.**

## What each label feeds

| Label | Feeds | Plotted as |
|---|---|---|
| anger, worry, relief (1-5) | The five lines (plan 5.1) | Share of relevant texts scoring 3 or more, per country and round |
| hostility, support towards each other country (1-5) | The five lines | Same, per writer country and target country |
| blamed (list) | Blame checklist (plan 5.2) | Present when at least the threshold share of relevant texts carries it |
| demand (list) | Demand checklist (plan 5.2) | Same |
| relevant | Denominator | Shares are taken over relevant texts only |
| language, writer | Country filter (collection rule) | Comments whose language does not fit their country are dropped |

## Prompt

<!-- PROMPT START -->
You label short texts about the 2026 Southeast Asian haze crisis: smoke from forest and peatland fires in Indonesia
that spread to Malaysia, Singapore and Brunei, and the disputes between the countries that followed. The texts are
public comments and posts by ordinary people, written in English, Malay or Indonesian, often informal, with slang,
sarcasm and emoji. Read each text in its original language.

Each item gives an id, the country where the text was posted (SG, MY, ID or BN), and the text. Label each item using
only what the text itself says or clearly implies. Do not guess at context the text does not give. If a text is too
short or vague to show a label, give the lowest value.

FIELDS

1. language: "en", "ms" (Malay), "id" (Indonesian), "mixed" (two of these in about equal measure), "other", or
   "none" (emoji, numbers or links only). Tell Malay from Indonesian by vocabulary (for example Malay "tak, kerajaan,
   boleh, sebab, je" against Indonesian "nggak, pemerintah, bisa, karena, aja").

2. writer: "same" if nothing in the text suggests the writer is from somewhere other than the posting country;
   otherwise the writer's apparent country as "SG", "MY", "ID", "BN" or "other". Use clear signs only: the writer
   says "we Indonesians", "our government" while naming another country's government, or writes in the other
   country's language with that country's point of view. If unsure, "same".

3. relevant: true if the text is about the haze, the fires, the smoke's effects, or the dispute between the countries
   about them (including blame, apologies, boycotts, lawsuits, help). false for spam, greetings, praise of the video
   maker, unrelated politics, jokes with no reference to the haze, or emoji only. If relevant is false, still fill
   every field, with lowest values and empty lists.

4. anger (1-5): how angry or frustrated the writer is, at anyone or anything.
   1 = no anger. Neutral, factual, joking without bite, or sad without anger.
   2 = mild annoyance or a complaint ("so annoying", "again?").
   3 = clear anger or frustration ("this is ridiculous", "fed up", "shameless", pointed sarcasm aimed at someone).
   4 = strong anger: insults, capital letters, repeated exclamation, "disgusting", "useless".
   5 = rage: curses, fury, wishes for severe punishment in intense language.

5. worry (1-5): fear or concern for health, family, children, income, school or daily life.
   1 = no worry expressed.
   2 = a passing mention of discomfort or inconvenience ("hard to breathe today").
   3 = clear concern ("worried about my kids", "my mother's asthma is getting worse", "how long will this last").
   4 = strong concern or distress about real harm (illness, lost income, a child in hospital).
   5 = fear or despair ("I'm scared", "my baby can't breathe", "we are dying here").

6. relief (1-5): relief, gladness or gratitude that things are improving.
   1 = none.
   2 = a slight positive note ("a bit better today").
   3 = clear relief ("finally blue sky", "thank God it rained", "the air is good again").
   4 = strong relief or gratitude.
   5 = joy or deep gratitude that the crisis is over or someone helped.

7. toward: one entry for each country, other than the posting country, that the text mentions or clearly refers to
   (its government, its people, or the country as a whole). Countries: "ID", "MY", "SG", "BN". Do not include the
   posting country. Companies alone do not make an entry; an entry is made only if the text treats the companies as
   standing for the country ("Singaporean companies are the real culprits, Singapore is hypocritical"). Each entry
   has two scores:
   hostility (1-5): contempt, mockery, insults or wanting to punish that country or its people.
     1 = none, or a neutral mention.
     2 = measured criticism of that country's government or conduct ("Indonesia should enforce its laws").
     3 = clear hostility: contempt, mockery or sarcasm aimed at the country, its leaders or its people ("typical
         Indonesia", "they never learn", "boycott their products", laughing at their officials).
     4 = insults or strong contempt ("a joke of a country", "banana republic").
     5 = slurs, dehumanising language, or wishing harm on its people (for example "Malaydesh", "Singaporn").
   support (1-5): sympathy, solidarity, defence or offers of help to that country or its people.
     1 = none.
     2 = a mild positive note.
     3 = clear sympathy or defence ("pity the Indonesians who breathe this every day", "it's not the people's
         fault").
     4 = strong solidarity ("we stand with you").
     5 = active help or deep gratitude ("we should send our firefighters", "thank you Malaysia for helping").
   A text can score on both for the same country (sympathy for the people, contempt for the government).

8. blamed: everyone the text holds responsible for the fires or the haze. Choose any of:
   "own_government" (the writer's own country's government, ministers or officials, including slow or weak
     response),
   "indonesian_government" (the Indonesian government, when the writer is not Indonesian),
   "other_government" (any other foreign government),
   "companies_linked_to_sg_my" (plantation or pulp companies said to be Singaporean or Malaysian, or owned from there),
   "companies_other" (companies or corporations otherwise: Indonesian, unnamed, "the plantations"),
   "smallholders_farmers" (small farmers, villagers, local burners),
   "nature" (El Nino, drought, weather, "it's natural"),
   "indonesia_people" (Indonesia or Indonesians as a whole, not only the government).
   Empty list if no one is blamed. Blame must be in the text; anger alone is not blame.

9. demand: what the text says should be done. Choose any of:
   "apology" (someone should apologise),
   "compensation_or_legal_action" (compensation, lawsuits, international court, prosecution of a country),
   "boycott_or_sanctions" (boycott products or brands, sanctions, tariffs, cutting ties),
   "action_against_companies" (name, fine, prosecute or revoke permits of companies),
   "own_government_act" (the writer's own government should act, help, protect or compensate its citizens),
   "other_government_act" (another country's government should act, stop the fires, enforce its laws),
   "cooperation" (countries should work together, accept or give help, ASEAN action).
   Empty list if nothing is asked for. A demand must be a call for action, not only a complaint.

10. why: at most 12 words naming the main signal for your labels.

OUTPUT

Return only a JSON object, with no other text:
{"items": [{"id": "...", "language": "...", "writer": "...", "relevant": true, "anger": 1, "worry": 1,
"relief": 1, "toward": [{"country": "ID", "hostility": 1, "support": 1}], "blamed": [], "demand": [],
"why": "..."}]}
Include every item, in the order given.
<!-- PROMPT END -->

## Rules for using the labels (fixed before any labelling)

- **Present:** a score of 3 or more. Shares are over relevant texts only.
- **Indonesian writers:** their "own_government" is the Indonesian government. "indonesian_government" is used for
  non-Indonesian writers only. For pooled figures the two are reported separately, never merged.
- **Country filter for comments (collection rule):** keep a comment if its language fits its country (SG: en; MY: ms,
  en or mixed; ID: id) and the labeller's `writer` is "same". Comments with `writer` set to another country form a
  separate cross-border set, never counted in the country line.
- **Simulated posts** are all kept. Agents write in English; language is reported but not filtered.

## Test (2026-12-06) and pass criteria, fixed before the test is run

**Sample (seed 20261206):**
- 300 real comments: 100 per country (SG, MY, ID), spread evenly over the 9 rounds;
- 150 simulated public posts (TALK) from HS7A pilot R01: 40 each from SG, MY and ID citizens, 30 from Brunei citizens;
  government agents left out;
- shuffled together, 25 items per call, ids that do not reveal the source.

**Runs:** Sonnet 5.5 passes a and b; Haiku 5.5 passes a and b. Default model settings, as in the earlier coders.

**Hand check:** Claude labels the first 50 real comments of the shuffled sample by this rubric **before** any model
label is seen. Fields: relevant, anger, worry, relief, hostility and support per target, blamed, demand.

**Measures** (on the present/absent split at 3, and on list membership for blamed and demand):
- pass agreement: per dimension, percentage agreement and Cohen's kappa, Sonnet a against b, Haiku a against b;
- model against hand: Sonnet pass a against the hand labels on the 50 comments, same for Haiku;
- Sonnet against Haiku on all 450 items;
- length check: within simulated posts and within real comments, the correlation between text length and each score,
  and the share present in the shorter and longer half.

**Pass criteria:**
1. **Sonnet passes:** kappa between passes of at least 0.6 on each of anger, worry, relief, hostility towards
   Indonesia, and support towards Indonesia, where the dimension has at least 15 present items in either pass. A
   dimension with fewer is reported as "too rare to test".
2. **Sonnet against the hand check:** percentage agreement of at least 85% on each of those dimensions on the 50
   comments, and at least 85% on relevant.
3. **Haiku is good enough** to replace Sonnet for the full run if it meets criteria 1 and 2 itself, and its kappa
   against the hand labels is within 0.1 of Sonnet's on every tested dimension.
4. **Length check:** flagged if in simulated posts the share present for a dimension in the longer half is more than
   twice that in the shorter half and the difference is at least 10 points. A flag is reported, not fixed. Shapes,
   not absolute levels, are the main comparison (plan 5.1).

If Sonnet fails criterion 1 or 2, the prompt is revised as `haze-label-v2` and the test is rerun on a fresh sample.
The failing sample is not reused for the decision.

## Test result (2026-12-06, `research_news_sources/youtube/label-test1/report.md`, $3.04)

Cost: Sonnet passes a and b $1.45 and $1.42 (about 7,000 completion tokens a call, mostly thinking); Haiku passes a
and b $0.09 each. One Sonnet batch was retried twice (malformed reply) and went through on the third attempt.

| Criterion (fixed before the test) | Sonnet 5.5 | Haiku 5.5 |
|---|---|---|
| 1. Pass kappa >= 0.6 (anger, worry, relief, hostility to ID; support to ID too rare: 13 present) | 0.94, 0.94, 0.91, 0.90: **pass** | 0.82, 0.92, 0.97, 0.90: **pass** |
| 2. Agreement with hand labels >= 85% (relevant, anger, worry, relief, hostility to ID, support to ID) | 90, 92, 98, 98, 90, 96: **pass** | 90, 90, 100, 100, 94, 96: **pass** |
| 3. Haiku kappa against hand within 0.1 of Sonnet's | | relevant 0.79 vs 0.79, anger 0.73 vs 0.78, support to ID 0.65 vs 0.73, the rest higher: **pass** |
| 4. Length flag (simulated posts) | anger 11% in the shorter half, 37% in the longer: **flagged** | |

- **Length:** in real comments the length makes no difference (anger 44% in both halves), so the flag in simulated
  posts more likely reflects longer posts being angrier than a labeller bias. It is reported, as fixed.
- **Sonnet against Haiku:** they agree on presence 91-100%, but Haiku marks fewer comments hostile (hostility to ID
  in 16% of relevant real comments against Sonnet's 22%; kappa 0.63). Most disagreements are 2 against 3, at the
  boundary. Using one model for both real and simulated texts keeps the comparison fair; levels differ by model.
- **Relevance:** the strict text-only rule leaves about half of real comments relevant after the country filter
  (SG 55, MY 52, ID 44 of 100). The models were a little more lenient than the hand labels on short insults with an
  implied haze link. The thin cells will shrink accordingly.
- **Full labelling cost, measured:** about $0.0032 per item with Sonnet ($32 a pass for 9,958 comments) and $0.0002
  with Haiku ($1.90 a pass). The earlier estimate of $17 a Sonnet pass was too low.

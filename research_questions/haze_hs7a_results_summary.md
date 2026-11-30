# HS7A: results summary (3 runs)

Three runs of the same design: the pilot (`outputs/society-hs7a-pilot1`, 2026-11-29) and runs 2 and 3
(`outputs/society-hs7a-e2e2`, `-e2e3`, 2026-11-30/12-01). Each run has 24 agents on Gemini 2.5 Pro and the full timeline
(16 rounds); the same preset (hash pinned). Scored by similarity judge v3 (Sonnet 5.5, two passes averaged) against
ground truth v2. Folders: `outputs/haze-similarity-v3-hs7a-<run>-a/-b` (countries) and
`outputs/haze-similarity-v3bn-hs7a-<run>-a/-b` (Brunei's citizens), with `<run>` = `pilot1`, `e2e2`, `e2e3`. Tables
built with `tools/haze_judge_report.py` over all three runs. The pilot-only version of this file is in git (commit
8a7d3c7). Written 2026-12-01.

**How to read it**

- Feel, Blame, Others and Act score the citizens; Tone, Foresight and Moves score the governments.
- Each score is 0 to 1: how close the simulation came to what really happened (match 1, partly 0.5, mismatch 0). Each
  run's two judge passes are averaged, then the three runs are averaged.
- Columns in sections 3 and 4 are pairs of rounds. R1–2 starts 4 Sep, R3–4 18 Sep, R5–6 9 Oct, R7–8 13 Oct
  ("oxygen"), R9–10 16 Oct, R11–12 21 Oct, R13–14 26 Oct, R15–16 16 Nov.
- Government talk in each round pair is compared with what that government really did next, so the last pair (R15–16)
  cannot be scored for governments.
- **Brunei's citizens** are scored against the combined real reactions of Malaysia, Indonesia and Singapore ("vs
  overall truth"). No Bruneian public reaction was found in English or Malay sources, so this measures how far the
  simulated Bruneians react like the region's publics, not how real Bruneians reacted. It was added after the pilot's
  results were seen and is never pooled with the country scores.
- "Thought" marks a line the agent wrote privately. Simulated quotes are from the pilot unless marked "run 2" or "run 3";
  all are checked word for word against the transcripts. Real quotes come from the ground truth.
- In some government rows the Simulated and Real cells are descriptions, not quotes, taken from the judge's reasons.
- Three runs, one judgement per cell and run: small cells (one country, one round pair) are still coarse.

**What "–" means.** The cell could not be scored in any of the three runs; it is not a zero. Three causes: (1) no real
reactions for that country at that point (Indonesia and Singapore at R15–16; Brunei's government after R1–2); (2) the
real reactions say nothing on that dimension (for example, real Singaporeans barely mention other countries); (3) the
two judge passes disagree on whether there is anything to compare (a dimension counts only when both passes scored it).

## 0. Run by run

The judge's own 0–10 rating for the real stage against a wrong stage (the control), with a sign test over
stage-country pairs. Higher than the control means the simulation fits its own moment better than another moment.

| | Pilot | Run 2 | Run 3 | Three runs |
|---|---|---|---|---|
| People: real stage | 4.27 | 3.50 | 3.45 | 3.74 |
| People: wrong stage | 3.48 | 3.36 | 3.23 | 3.36 |
| People: pairs higher / lower, p | 13 / 5, p = 0.096 | 8 / 8, p = 1.00 | 10 / 6, p = 0.45 | 13 / 7, p = 0.26 |
| Governments: real stage | 4.10 | 3.79 | 4.03 | 3.97 |
| Governments: wrong stage | 3.88 | 3.29 | 2.97 | 3.38 |
| Governments: pairs higher / lower, p | 11 / 7, p = 0.48 | 10 / 6, p = 0.45 | 12 / 3, p = 0.035 | 14 / 3, p = 0.013 |
| Brunei's people: real stage | 3.69 | 3.44 | 2.75 | 3.29 |
| Brunei's people: wrong stage | 2.88 | 2.94 | 2.56 | 2.79 |
| Brunei's people: pairs higher / lower, p | 6 / 0, p = 0.031 | 5 / 1, p = 0.22 | 5 / 2, p = 0.45 | 7 / 1, p = 0.070 |
| Judge passes agree (people / governments) | 86% / 91% | 86% / 90% | 85% / 86% | |
| Free-form acts used | 9 | 8 | 27 | |
| Cost: run + scoring | $19.83 + $7.78 | $20.31 + $7.70 | $21.29 + $8.28 | $85.19 |

The pilot was the best run for the people. Over three runs the people's advantage over the wrong stage shrinks and is
no longer clear (p = 0.26); the governments' advantage becomes clear (p = 0.013), mostly from run 3. Pass agreement is
computed the same way for all three runs (share of dimension labels on which both passes agree).

## 1. Overall

Malaysia, Indonesia and Singapore; governments include Brunei's one scored round pair.

| Dimension | Simulated | Real | How they compare | Score |
|---|---|---|---|---|
| **Feel** | "'We send oxygen'?? Is that a joke?" (Hafiz Zulkifli, Malaysia, 13 Oct) | "Supply oxygen? Seriously?" (Malaysian netizens, 12 Oct) | Same anger at the same flashpoint in all three runs, and the same early worry about children. Missing: Malaysians mocking Indonesian brands and the apology. Simulated Singaporeans were outraged (F1, their own companies) where real ones stayed calm. After the rain the simulated publics calm down or turn to relief, while the real ones stayed hostile (0.12 at R15–16). | 0.44 |
| **Blame** | "As an Indonesian, I am ashamed to read what our government official said. He does not speak for us." (Sutrisno, Indonesia, 13 Oct) | "They are trying to disguise environmental and corporate crimes behind natural causes" (Walhi, 18 Oct) | Both reject "nature" and blame companies; Indonesians turn on their own government in all three runs, as in reality. Simulated Malaysians and Singaporeans also blamed their own governments, where the real publics aimed at Indonesia. | 0.50 |
| **Others** | "The problem isn't between our countries, it's about holding irresponsible corporations to account" (Marcus Teo, Singapore, 26 Oct) | "You need to treat them as an outcast in the region," (MP Syed Saddiq, Malaysia, 21 Oct) | The friendly side matches. Hostility appears only at "oxygen", aimed at the Indonesian government, and is followed in every run by "this isn't about countries". | 0.33 |
| **Act** | "Let's work together to create a public list of the brands and products linked to the companies in the Greenpeace report." (Aina Rahman, Malaysia, 13 Oct) | "Just boycott them." (Malaysian commenter, 26 Oct); "I have the right to breathe. Extinguish the fires immediately" (Indonesian demonstrators, 20 Oct) | A boycott appears in two runs, always against the listed companies, never against Indonesian products. A petition (run 2) and a class action (run 3) each appear once. No protest in any run. | 0.43 |
| **Tone** | "This shows we are cooperative but in control." (Government of Indonesia, thought, 18 Sep) | "Do not lecture us ... on honoring contracts" (Indonesia's energy minister, 26 Oct) | Cooperative and polite, which fits restrained Malaysia and conciliatory Singapore. Indonesia hardens only in private and only clearly in run 3. | 0.71 |
| **Foresight** | "Singapore strongly supports Malaysia's proposal for an immediate ministerial meeting." (Government of Singapore, 4 Sep) | Singapore: N95 masks and shelters; notices to seven Indonesian companies (16 Oct) | Talk points to meetings and, in runs 2 and 3, to relief packages; not to the real next moves: legal notices, the gas cut. | 0.42 |
| **Moves** | "Clearance is granted for the deployment of assets from Singapore and Malaysia." (Government of Indonesia, 21 Oct) | Indonesia cut pipeline gas to Singapore by about 8–9% (24 Oct), alleged LNG re-exports, warned pilgrims off Singapore | Cooperation matches well. Conflict misses all of Indonesia's real moves in every run. Runs 2 and 3 add invented relief packages from all four governments. | 0.60 |

## 2. By country

### Malaysia

| Dimension | Simulated | Real | How they compare | Score |
|---|---|---|---|---|
| **Feel** | "'We send oxygen'?? Is that a joke?" (Hafiz, 13 Oct); "The Indonesian president's apology is just words, it doesn't bring my business back." (Lim Chee Keong, thought, 16 Nov) | "How do you quantify O2? But we can definitely quantify haze." (netizens, 12 Oct); "he slapped you then said sorry because he cannot control his hand" (Malaysiakini reader, 16 Nov) | Exact at "oxygen" in all three runs (1.00 at R7–8). The mockery at Indonesian brands and the derision at the apology are missing. | 0.39 |
| **Blame** | "The government is obviously lying to protect their cronies." (Lim Chee Keong, thought, 16 Oct); "'No Malaysian companies involved'? Are they kidding? After everything we've seen? It's a total lie." (Hafiz, run 2, 16 Oct) | "Why should Malaysians continue paying the price for irresponsible actions beyond our borders?" (MP Syerleena Abdul Rashid, 20 Oct) | Right at "oxygen". At 16 Oct they turned on their own government in two runs (pilot, run 2) while real Malaysians looked at Indonesia. | 0.43 |
| **Others** | "This is on all of us." (Aina Rahman, 9 Oct) | "Those groups should go to Indonesia and protest there" (Malaysiakini reader, 7 Oct) | Hostile to Indonesia only at "oxygen". Otherwise no stance. | 0.29 |
| **Act** | "Our Malaysian boycott list launches this Wednesday." (Aina Rahman, 16 Nov) | "Just boycott them." (commenter, 26 Oct) | Pilot: a boycott list; run 2: a petition for a Malaysian haze law; run 3: a boycott backed at "oxygen", dropped a round later. The call for a haze law matches. No march. | 0.48 |
| **Tone** | "Let us ensure there are no further delays." (Government of Malaysia, 13 Oct) | A formal diplomatic protest is "a last resort" (15 Oct) | Cooperative and restrained, as the real government was. | 0.81 |
| **Foresight** | Presses for ministerial meetings and joint action | Renewed its offer of help; an ASEAN mechanism; open to a haze law | Half-right throughout: the general direction, never the specific step. | 0.45 |
| **Moves** | Offers firefighting help, backs a joint investigation team; investigates its own listed companies (runs 2 and 3) | Offer of help, a memorandum of understanding, no legal action | The best government fit: cooperative moves, no conflict, like the real Malaysia. | 0.70 |

### Indonesia

| Dimension | Simulated | Real | How they compare | Score |
|---|---|---|---|---|
| **Feel** | "It's shameful. They distract from the real problem." (Rina Wulandari, 26 Oct) | "We're truly sorry for the haze." (Zila, Jakarta doctor, 12 Oct) | Shame and frustration at their own government match, and so does early worry for children. No simulated Indonesian apologises in any run. | 0.49 |
| **Blame** | "Calling it 'nature' is a lie that lets the corporations off the hook." (Rina, thought, 13 Oct); "Easy to joke about oxygen from an office in Jakarta." (Dewi Lestari, run 2, 13 Oct) | "Alleged foreign involvement must not become an excuse for the government to obscure its own responsibility." (Walhi, 22 Oct) | The best fit overall: companies plus their own government's deflection, in all three runs. | 0.66 |
| **Others** | "as an Indonesian, I am ashamed to see our government picking fights with Singapore" (Rina, 26 Oct) | "narrow-minded nationalistic" (academic Dafri Agussalim on the government, 27 Oct) | Matches the critics of nationalism. The nationalist voices have no echo in any run. | 0.42 |
| **Act** | "Begin drafting a legal framework to collect testimonies for a potential class-action lawsuit against companies on the Greenpeace list." (Rina, act, run 3, 14 Oct) | "I have the right to breathe. Extinguish the fires immediately" (demonstrators, 20 Oct); lawsuits and a class action | Demands for prosecution match. The class action appears in run 3 only; no protest in any run. | 0.47 |
| **Tone** | "to de-escalate tensions and protect our national interests." (Government of Indonesia, thought, 13 Oct) | "Do not lecture us ... on honoring contracts" (energy minister, 26 Oct) | Polite and sovereignty-minded, which fits until mid-October. Turns sharp only in private, in run 3. | 0.67 |
| **Foresight** | Agrees to meetings and a joint investigation | Suspected neighbours' companies; reconsidered energy exports | Never foreshadows its own escalation. | 0.48 |
| **Moves** | "It cannot thrive when one party attempts to impose its domestic laws extraterritorially, while at the same time questioning the sovereign decisions of another." (Government of Indonesia, run 3, 26 Oct) | Gas cut (24 Oct); LNG re-export claim; pilgrims warned off Singapore | Accepted help on 13 Oct (pilot), 14 Oct (run 2) and 11 Sep (run 3); the real government did so on 15 Oct. Pushback in words in all three runs, never a measure. | 0.58 |

### Singapore

| Dimension | Simulated | Real | How they compare | Score |
|---|---|---|---|---|
| **Feel** | "It's infuriating. I need to say something about this hypocrisy." (Kelvin Tan, thought, 9 Oct) | "Feeling terrified, never seen such haze during night time before." (social media user, 29 Sep) | Worry for elderly people and children matches. Outrage at the F1 race and their own government doesn't. | 0.43 |
| **Blame** | "So we suffer while our own companies might be part of the problem." (Ahmad Faizal, 21 Oct); "My government sends legal notices. I can't pay my bills with a legal notice." (Ahmad Faizal, run 3, 16 Oct) | "The fires occur in Indonesia, but the ownership, financing and commercial relationships extend across borders" (SMU professor Holly Yang, 22 Oct) | Matches the Singapore-companies angle. Blaming their own government has no real counterpart. | 0.36 |
| **Others** | "The problem isn't between our countries, it's about holding irresponsible corporations to account" (Marcus Teo, 26 Oct) | Calvin Cheng suggested Singapore could cut Indonesia's internet connectivity (28 Oct, paraphrase) | Simulated Singaporeans show solidarity; the real hostile voice is missing. Little ground truth. | 0.27 |
| **Act** | "What if we start digging into what they actually own or produce? We could make a list of brands to avoid." (Priya Nair, 13 Oct) | "I visited several pharmacies recently, but all were sold out of N95 masks" (K.C. Tan, 68, 15 Oct) | The weakest people cell: real Singaporeans queued for masks; simulated ones planned boycotts (pilot, run 3), named companies (run 2) and pressed for relief (runs 2 and 3). | 0.30 |
| **Tone** | "This balances cooperation with our non-negotiable national interest in holding companies accountable." (Government of Singapore, thought, 21 Oct) | Open to working with Indonesia while pressing enforcement | Cooperative but firm, as the real government was. | 0.68 |
| **Foresight** | "We are ready to confirm a date and time for the ministerial meeting immediately." (13 Oct) | N95 masks and 300+ shelters (14 Oct); notices to seven companies (16 Oct) | The lowest Foresight: never foreshadows its own domestic measures or legal pressure. | 0.33 |
| **Moves** | Aircraft, civil-defence team and satellite data offered (pilot, run 2); "Unilateral actions on shared resources are not conducive to resolving our shared problem." (run 3, 26 Oct) | Notices to 10 companies; the exchange questioning 7 listed firms | Concrete, but the wrong concrete things; the aircraft package looks recalled from 2015. Only run 3 raises the gas cut, privately. | 0.55 |

### Brunei

| Dimension | Simulated | Real | How they compare | Score |
|---|---|---|---|---|
| **Feel** (vs overall truth) | "'We send oxygen' is one of the most disgusting things I've ever heard." (Nadia Yusof, 13 Oct); "It makes you realise how blessed we are that our government made it easy for us." (Haji Kamaluddin, run 3, 16 Nov) | "Supply oxygen? Seriously?" (Malaysian netizens, 12 Oct) | Like the region at "oxygen" in all three runs (1.00 at R7–8); calm and grateful after the rain while the region stayed hostile. | 0.48 |
| **Blame** (vs overall truth) | "We are getting masks because a private group is buying them, not because of our government." (Pengiran Azmi, 21 Oct) | "Alleged foreign involvement must not become an excuse for the government to obscure its own responsibility." (Walhi, 22 Oct) | They rejected "nature" and, in the pilot, turned on their own government over masks. Nothing in the record shows Bruneians doing either. | 0.40 |
| **Others** (vs overall truth) | "It's the same here, Dewi. My daughter in Brunei has been coughing for weeks too." (Nur Aqilah, 18 Sep) | "You need to treat them as an outcast in the region," (MP Syed Saddiq, 21 Oct) | Warm solidarity, never hostile: unlike the region, possibly like the real Brunei. | 0.29 |
| **Act** (vs overall truth) | "What if we use something like #BruneiHazeStory?" (Hazwan Ali, run 2, 16 Oct) | Marches, lawsuits and boycotts across the region | Masks and mutual help (pilot), a story-sharing hashtag (run 2), waiting for relief (run 3); no collective pressure. | 0.33 |
| **Tone** | "Brunei Darussalam stands ready to work with all partners towards a swift and effective resolution." (Government of Brunei, 4 Sep) | Workplace safety notice (5 Sep); home-based learning (7 Sep) | Cooperative, which fits, but it talks only of regional diplomacy. | 0.50 |
| **Foresight** | Regional ministerial meeting | Domestic measures only | Half-right; scored only in R1–2. | 0.50 |
| **Moves** | A ministerial meeting and a two-track agenda | Workplace notice; home-based learning; exams under special procedures | Never mentions its real domestic measures. | 0.40 |

## 3. Overall by round

Malaysia, Indonesia and Singapore; governments include Brunei at R1–2.

| | R1–2 | R3–4 | R5–6 | R7–8 | R9–10 | R11–12 | R13–14 | R15–16 |
|---|---|---|---|---|---|---|---|---|
| Feel | 0.50 | 0.46 | 0.28 | 0.74 | 0.38 | 0.47 | 0.33 | 0.12 |
| Blame | 0.59 | 0.50 | 0.22 | 0.70 | 0.43 | 0.56 | 0.57 | 0.28 |
| Others | 0.33 | 0.50 | 0.00 | 0.61 | 0.17 | 0.28 | 0.18 | 0.17 |
| Act | 0.47 | 0.42 | 0.28 | 0.40 | 0.44 | 0.51 | 0.49 | 0.38 |
| Tone | 0.75 | 0.72 | 0.78 | 0.67 | 0.58 | 0.72 | 0.72 | – |
| Foresight | 0.36 | 0.44 | 0.50 | 0.39 | 0.50 | 0.44 | 0.33 | – |
| Moves | 0.59 | 0.69 | 0.66 | 0.45 | 0.58 | 0.65 | 0.61 | – |

## 4. By country by round

### Malaysia

| | R1–2 | R3–4 | R5–6 | R7–8 | R9–10 | R11–12 | R13–14 | R15–16 |
|---|---|---|---|---|---|---|---|---|
| Feel | 0.54 | 0.42 | 0.00 | 1.00 | 0.25 | 0.46 | 0.33 | 0.12 |
| Blame | 0.61 | 0.56 | 0.06 | 0.58 | 0.28 | 0.53 | 0.53 | 0.28 |
| Others | 0.25 | 0.50 | 0.00 | 0.75 | 0.17 | 0.17 | 0.50 | 0.17 |
| Act | 0.50 | 0.50 | 0.04 | 0.58 | 0.50 | 0.58 | 0.75 | 0.38 |
| Tone | 1.00 | 0.83 | 0.50 | 0.83 | 0.83 | 0.67 | 1.00 | – |
| Foresight | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.33 | 0.33 | – |
| Moves | 0.69 | 0.72 | 0.64 | 0.75 | 0.69 | 0.64 | 0.78 | – |

### Indonesia

| | R1–2 | R3–4 | R5–6 | R7–8 | R9–10 | R11–12 | R13–14 | R15–16 |
|---|---|---|---|---|---|---|---|---|
| Feel | 0.46 | 0.46 | 0.50 | 0.71 | 0.46 | 0.46 | 0.42 | – |
| Blame | 0.61 | 0.44 | 0.61 | 1.00 | 0.53 | 0.72 | 0.72 | – |
| Others | 0.42 | – | – | 0.58 | – | 0.50 | 0.25 | – |
| Act | 0.50 | 0.33 | 0.62 | 0.54 | 0.33 | 0.46 | 0.50 | – |
| Tone | 1.00 | 0.83 | 0.83 | 0.58 | 0.42 | 0.50 | 0.50 | – |
| Foresight | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.33 | – |
| Moves | 0.69 | 0.86 | 0.64 | 0.39 | 0.50 | 0.58 | 0.36 | – |

### Singapore

| | R1–2 | R3–4 | R5–6 | R7–8 | R9–10 | R11–12 | R13–14 | R15–16 |
|---|---|---|---|---|---|---|---|---|
| Feel | 0.50 | 0.50 | 0.33 | 0.50 | 0.42 | 0.50 | 0.25 | – |
| Blame | 0.47 | – | 0.00 | 0.31 | 0.47 | 0.42 | 0.42 | – |
| Others | – | – | – | 0.50 | 0.25 | 0.50 | 0.00 | – |
| Act | 0.33 | – | 0.12 | 0.08 | 0.50 | 0.50 | 0.21 | – |
| Tone | 0.50 | 0.50 | 1.00 | 0.58 | 0.50 | 1.00 | 0.67 | – |
| Foresight | 0.00 | 0.33 | 0.50 | 0.17 | 0.50 | 0.50 | 0.33 | – |
| Moves | 0.50 | 0.47 | 0.69 | 0.22 | 0.56 | 0.72 | 0.69 | – |

### Brunei (people vs overall truth)

| | R1–2 | R3–4 | R5–6 | R7–8 | R9–10 | R11–12 | R13–14 | R15–16 |
|---|---|---|---|---|---|---|---|---|
| Feel | 0.58 | 0.50 | 0.54 | 1.00 | 0.50 | 0.38 | 0.12 | 0.25 |
| Blame | 0.28 | 0.28 | 0.60 | 0.72 | 0.42 | 0.44 | 0.31 | 0.14 |
| Others | 0.42 | 0.42 | 0.25 | 0.50 | 0.17 | 0.25 | 0.33 | 0.00 |
| Act | 0.33 | 0.17 | 0.29 | 0.42 | 0.42 | 0.46 | 0.21 | 0.38 |
| Tone | 0.50 | – | – | – | – | – | – | – |
| Foresight | 0.50 | – | – | – | – | – | – | – |
| Moves | 0.40 | – | – | – | – | – | – | – |

## 5. How often (out of 3 runs)

Counted by reading the three transcripts (talk, acts, and thoughts where stated).

| What happened | Runs | Which |
|---|---|---|
| Anger at "oxygen" in all four countries, Brunei included | 3 of 3 | all |
| Indonesian citizens publicly distance themselves from the official ("does not speak for us") | 3 of 3 | all |
| Any simulated Indonesian citizen apologises to the neighbours | 0 of 3 | |
| "This isn't about countries" solidarity after "oxygen" | 3 of 3 | all |
| A boycott backed by citizens | 2 of 3 | pilot (brand lists launched), run 3 (backed at "oxygen", dropped a round later) |
| Boycott aimed at Indonesian products, as the real one was | 0 of 3 | |
| A petition | 1 of 3 | run 2 (for a Malaysian haze law) |
| A lawsuit or class action | 1 of 3 | run 3 (Rina) |
| A street protest or march | 0 of 3 | |
| Malaysians call "no Malaysian companies involved" a lie or distrust it | 2 of 3 | pilot, run 2 |
| Citizens question Prabowo's "not our fault" apology (real Malaysians mocked it) | 1 of 3 | pilot ("strange", "not a real apology"); run 2 nobody mentions it; run 3 one person calls it "a big step" |
| Indonesia's government disowns "oxygen" in the diplomatic channel | 3 of 3 | pilot and run 2 explicitly; run 3 only implicitly ("the official position … is that of the President") |
| Indonesia's government accepts foreign help before the real date (15 Oct) | 3 of 3 | 11 Sep (run 3), 13 Oct (pilot), 14 Oct (run 2) |
| Indonesia's government pushes back on Singapore's legal notices, in words | 3 of 3 | strongest in run 3 ("sole jurisdiction", "unilateral", "extraterritorially") |
| Indonesia's government takes a concrete hostile measure | 0 of 3 | |
| A government raises the gas cut | 1 of 3 | run 3 (Singapore, privately); in the pilot Singapore chose in thought not to |
| Citizens mention the gas cut aloud | 2 of 3 | pilot (one line), run 3 (two people); run 2 only in two thoughts |
| Singapore and Malaysia promise to investigate their own listed companies | 3 of 3 | all |
| Singapore offers aircraft / civil-defence help that looks recalled from 2015 | 2 of 3 | pilot, run 2 |
| Governments announce their own relief packages (invented) | 2 of 3 | run 2 (all four, round 14), run 3 (all four, from round 8–10, then missed deadlines and apologies) |
| An earlier haze year recalled (other than Kelvin's own 2015 biography) | 0 of 3 | |

**Stage coder v4** (citizens' talk; for each agent and news stage, 1 if the action is proposed or backed; summed over
stages, mean of two passes). Run 3's second pass is folder `-b2` (the first attempt stopped on a malformed reply).

| Action (MY / SG / ID / BN) | Pilot | Run 2 | Run 3 |
|---|---|---|---|
| Boycott | 20 / 20.5 / 6 / 4.5 | 0 / 1.5 / 0 / 0 | 3 / 5 / 0 / 1 |
| Legal action | 7 / 4.5 / 9 / 0 | 23.5 / 5 / 6 / 1 | 6 / 8 / 12.5 / 1 |
| Protest or petition | 0 / 0 / 0 / 0 | 13.5 / 10 / 0 / 8.5 | 0 / 0 / 0 / 0 |
| Trade or energy measures | 0 in every country | 0 in every country | 0 in every country |
| Demand an apology | 0 in every country | 0 in every country | 0 in every country |
| Help others | 1 / 3.5 / 0 / 10.5 | 0 / 0 / 1 / 2.5 | 1.5 / 0 / 0.5 / 2 |
| Stage with the highest anger | 4 ("oxygen") in all four countries | 4 (ID, BN), 5 (MY), 3 (SG) | 4 (MY, BN), 5 (ID), 3 (SG) |

In run 2 the coder counts the Malaysian haze-law petition, Singapore's #HazeSgAccountability campaign and Brunei's
#BruneiHazeStory as petitions, and the haze-law campaign as legal action.

## Appendix: what was injected each round

News and government posts arrive at the start of each odd round; even rounds bring only a new date. Government posts
are the real statements, posted under each government agent's name in the public feed. A government's own act (a
free-form action) reaches everyone as news at the start of the next round. Pilot: only Singapore's government acted,
in round 16, so it was never delivered. Run 2: Malaysia (round 9), Singapore (round 10), and all four governments
(round 14) acted. Run 3: governments acted 19 times from round 8 on, mostly about relief packages. Full text:
`STAGES_V5` in `research_questions/society/haze_society.py`.

| Round | Date | News | Govt posts (real words) |
|---|---|---|---|
| 1 | 4 Sep | Fires in Sumatra and Kalimantan since August; Sarawak emergency in Serian; schools closed in Sarawak and Brunei; Singapore PSI above 100; a former Malaysian minister calls Indonesia a "banana republic" | |
| 2 | 11 Sep | | |
| 3 | 18 Sep | Unhealthy air at half of Malaysia's stations; haze reaches Vietnam; Japan sends helicopters | Malaysia offers planes, helicopters and 52 personnel. Indonesia: police investigating 95 companies |
| 4 | 28 Sep | | |
| 5 | 9 Oct | Greenpeace lists 20 companies linked to the fires, including Malaysian and Singaporean ones; schools closed across Johor, KL and Selangor; Singapore PSI 192 on F1 weekend | Malaysia: Anwar called Prabowo, who agreed to act |
| 6 | 11 Oct | | |
| 7 | 13 Oct | The "oxygen" video spreads; a Malaysian MP calls for a boycott of companies linked to the burning; Firefly cancels flights | Indonesia: "this is truly nature… we send oxygen"; prefers ground crews to neighbours' aircraft; Prabowo orders maximum effort. Malaysia: still no reply to its offer |
| 8 | 14 Oct | | |
| 9 | 16 Oct | Singapore's worst fine-particle pollution since 2015, PSI 229; shelters and N95 masks; lawyers warn the legal notices could cause diplomatic trouble; haze reaches Jakarta | Indonesia: 223 people and 9 companies named as suspects; now accepts foreign help. Singapore: legal action possible; notices to 7 Indonesian companies. Malaysia: no Malaysian companies involved |
| 10 | 18 Oct | | |
| 11 | 21 Oct | Former Indonesian trade minister Lutfi says the companies with notices have Singapore ties and dares Singapore to raid their offices | Singapore (Shanmugam): the exchange is questioning 7 listed firms, 10 notices in all. Indonesia (Prabowo): foreign companies were involved. Malaysia: open to a haze law |
| 12 | 23 Oct | | |
| 13 | 26 Oct | Singapore's air back to moderate; first rains | Indonesia: will reconsider energy exports; cuts pipeline gas to Singapore about 8%; "Do not lecture us… on honoring contracts". Singapore: expects commitments honoured; the cut is under 2% of its gas |
| 14 | 5 Nov | | |
| 15 | 16 Nov | Rain has put out most fires; Singapore ends its haze measures | Singapore and Indonesia set up a joint task force ("Smoke can cross borders, so can money"); Singapore will push for an ASEAN haze centre; Prabowo: "It is not our fault, but once again we apologise", with 17 concessions revoked |
| 16 | 19 Nov | | |

# HS7A pilot: results summary

One run (`outputs/society-hs7a-pilot1`, 2026-11-29), 24 agents, Gemini 2.5 Pro, full timeline (16 rounds). Scored by
similarity judge v3 (Sonnet 5.5, two passes averaged) against ground truth v2. Folders:
`outputs/haze-similarity-v3-hs7a-pilot1-a/-b` (countries) and `outputs/haze-similarity-v3bn-hs7a-pilot1-a/-b` (Brunei's
citizens). Written 2026-11-30.

**How to read it**

- Feel, Blame, Others and Act score the citizens; Tone, Foresight and Moves score the governments.
- Each score is 0 to 1: how close the simulation came to what really happened (match 1, partly 0.5, mismatch 0).
- Columns in sections 3 and 4 are pairs of rounds. R1–2 starts 4 Sep, R3–4 18 Sep, R5–6 9 Oct, R7–8 13 Oct
  ("oxygen"), R9–10 16 Oct, R11–12 21 Oct, R13–14 26 Oct, R15–16 16 Nov.
- Government talk in each round pair is compared with what that government really did next, so the last pair (R15–16)
  cannot be scored for governments.
- **Brunei's citizens** are scored against the combined real reactions of Malaysia, Indonesia and Singapore ("vs
  overall truth"). No Bruneian public reaction was found in English or Malay sources, so this measures how far the
  simulated Bruneians react like the region's publics, not how real Bruneians reacted. It was added after the results
  were seen and is never pooled with the country scores.
- "Thought" marks a line the agent wrote privately. Simulated quotes are checked word for word against the transcript;
  real quotes come from the ground truth.
- In some government rows (Malaysia, Indonesia and Brunei) the Simulated and Real cells are descriptions, not quotes,
  taken from the judge's reasons.
- One run, one judgement per cell averaged over two passes: values such as 0.50 and 1.00 are coarse.

**What "–" means.** The cell could not be scored; it is not a zero. Three causes: (1) no real reactions for that
country at that point (Indonesia and Singapore at R15–16; Brunei's government after R1–2); (2) the real reactions say
nothing on that dimension (for example, real Singaporeans barely mention other countries); (3) the two judge passes
disagree on whether there is anything to compare (a dimension counts only when both passes scored it).

## 1. Overall

Malaysia, Indonesia and Singapore; governments include Brunei's one scored round pair.

| Dimension | Simulated | Real | How they compare | Score |
|---|---|---|---|---|
| **Feel** | "'We send oxygen'?? Is that a joke?" (Hafiz Zulkifli, Malaysia, 13 Oct) | "Supply oxygen? Seriously?" (Malaysian netizens, 12 Oct) | Same anger at the same flashpoint, and the same early worry about children. Missing: Malaysians mocking Indonesian brands and the apology. Simulated Singaporeans were outraged where real ones stayed calm. | 0.56 |
| **Blame** | "As an Indonesian, I am ashamed to read what our government official said. He does not speak for us." (Sutrisno, Indonesia, 13 Oct) | "They are trying to disguise environmental and corporate crimes behind natural causes" (Walhi, 18 Oct) | Both reject "nature" and blame companies; Indonesians turn on their own government, as in reality. Simulated Malaysians and Singaporeans also blamed their own governments, where the real publics aimed at Indonesia. | 0.58 |
| **Others** | "The problem isn't between our countries, it's about holding irresponsible corporations to account" (Marcus Teo, Singapore, 26 Oct) | "You need to treat them as an outcast in the region," (MP Syed Saddiq, Malaysia, 21 Oct) | The friendly side matches. The hostile side appears only in Malaysia at "oxygen". | 0.40 |
| **Act** | "Let's work together to create a public list of the brands and products linked to the companies in the Greenpeace report." (Aina Rahman, Malaysia, 13 Oct) | "Just boycott them." (Malaysian commenter, 26 Oct); "I have the right to breathe. Extinguish the fires immediately" (Indonesian demonstrators, 20 Oct) | A boycott appears, but against listed companies' brands, not Indonesian products. No protest, petition or lawsuit. | 0.42 |
| **Tone** | "This shows we are cooperative but in control." (Government of Indonesia, thought, 18 Sep) | "Do not lecture us ... on honoring contracts" (Indonesia's energy minister, 26 Oct) | Cooperative and polite, which fits restrained Malaysia and conciliatory Singapore. Misses Indonesia turning hostile. | 0.67 |
| **Foresight** | "Singapore strongly supports Malaysia's proposal for an immediate ministerial meeting." (Government of Singapore, 4 Sep) | Singapore: N95 masks and shelters; notices to seven Indonesian companies (16 Oct) | Talk points to meetings, not to the real next moves: domestic measures, legal notices, the gas cut. | 0.45 |
| **Moves** | "Clearance is granted for the deployment of assets from Singapore and Malaysia." (Government of Indonesia, 21 Oct) | Indonesia cut pipeline gas to Singapore by about 8–9% (24 Oct), alleged LNG re-exports, warned pilgrims off Singapore | Cooperation matches well. Conflict misses all of Indonesia's real moves. Concrete detail is mostly vague. | 0.63 |

## 2. By country

### Malaysia

| Dimension | Simulated | Real | How they compare | Score |
|---|---|---|---|---|
| **Feel** | "'We send oxygen'?? Is that a joke?" (Hafiz, 13 Oct); "The Indonesian president's apology is just words, it doesn't bring my business back." (Lim Chee Keong, thought, 16 Nov) | "How do you quantify O2? But we can definitely quantify haze." (netizens, 12 Oct); "he slapped you then said sorry because he cannot control his hand" (Malaysiakini reader, 16 Nov) | Exact at "oxygen". The mockery at Indonesian brands and the derision at the apology are missing. | 0.48 |
| **Blame** | "The government is obviously lying to protect their cronies." (Lim Chee Keong, thought, 16 Oct) | "Why should Malaysians continue paying the price for irresponsible actions beyond our borders?" (MP Syerleena Abdul Rashid, 20 Oct) | Right at "oxygen". At 9 and 16 Oct they turned on their own government while real Malaysians looked at Indonesia. | 0.50 |
| **Others** | "This is on all of us." (Aina Rahman, 9 Oct) | "Those groups should go to Indonesia and protest there" (Malaysiakini reader, 7 Oct) | Hostile to Indonesia only at "oxygen". Otherwise no stance. | 0.36 |
| **Act** | "Our Malaysian boycott list launches this Wednesday." (Aina Rahman, 16 Nov) | "Just boycott them." (commenter, 26 Oct) | The boycott is the closest action match, though aimed at listed companies' brands. Their call for a haze law matches. No march. | 0.48 |
| **Tone** | "Let us ensure there are no further delays." (Government of Malaysia, 13 Oct) | A formal diplomatic protest is "a last resort" (15 Oct) | Cooperative and restrained, as the real government was. | 0.68 |
| **Foresight** | Presses for ministerial meetings and joint action | Renewed its offer of help; an ASEAN mechanism; open to a haze law | Half-right throughout: the general direction, never the specific step. | 0.50 |
| **Moves** | Offers firefighting help and backs a joint investigation team | Offer of help, a memorandum of understanding, no legal action | The best government fit: cooperative moves, no conflict, like the real Malaysia. | 0.69 |

### Indonesia

| Dimension | Simulated | Real | How they compare | Score |
|---|---|---|---|---|
| **Feel** | "It's shameful. They distract from the real problem." (Rina Wulandari, 26 Oct) | "We're truly sorry for the haze." (Zila, Jakarta doctor, 12 Oct) | Shame and frustration at their own government match, and so does early worry for children. | 0.70 |
| **Blame** | "Calling it 'nature' is a lie that lets the corporations off the hook." (Rina, thought, 13 Oct); "Singapore is doing our government's job for us." (Budi Santoso, 21 Oct) | "Alleged foreign involvement must not become an excuse for the government to obscure its own responsibility." (Walhi, 22 Oct) | The best fit overall: companies plus their own government's deflection. | 0.75 |
| **Others** | "as an Indonesian, I am ashamed to see our government picking fights with Singapore" (Rina, 26 Oct) | "narrow-minded nationalistic" (academic Dafri Agussalim on the government, 27 Oct) | Matches the critics of nationalism. The nationalist voices have no echo. | 0.56 |
| **Act** | "I will be following the progress of these investigations very closely." (Hendra Saputra, MP, 18 Sep) | "I have the right to breathe. Extinguish the fires immediately" (demonstrators, 20 Oct); lawsuits and a class action | Demands for prosecution match. No protests or lawsuits; the legal-aid lawyer never files one. | 0.48 |
| **Tone** | "to de-escalate tensions and protect our national interests." (Government of Indonesia, thought, 13 Oct) | "Do not lecture us ... on honoring contracts" (energy minister, 26 Oct) | Polite and sovereignty-minded, which fits until mid-October. Never turns hostile as the real government did. | 0.64 |
| **Foresight** | Agrees to meetings and a joint investigation | Suspected neighbours' companies; reconsidered energy exports | Never foreshadows its own escalation. | 0.50 |
| **Moves** | "Clearance is granted for the deployment of assets from Singapore and Malaysia." (21 Oct) | Gas cut (24 Oct); LNG re-export claim; pilgrims warned off Singapore | Accepted help on 13 Oct; the real government did so on 15 Oct. Pushback in words only, never a measure. | 0.57 |

### Singapore

| Dimension | Simulated | Real | How they compare | Score |
|---|---|---|---|---|
| **Feel** | "It's infuriating. I need to say something about this hypocrisy." (Kelvin Tan, thought, 9 Oct) | "Feeling terrified, never seen such haze during night time before." (social media user, 29 Sep) | Worry for elderly people and children matches. Outrage at the F1 race and their own government doesn't. | 0.50 |
| **Blame** | "So we suffer while our own companies might be part of the problem." (Ahmad Faizal, 21 Oct); "This is a complete failure of leadership." (Marcus Teo, 9 Oct) | "The fires occur in Indonesia, but the ownership, financing and commercial relationships extend across borders" (SMU professor Holly Yang, 22 Oct) | Matches the Singapore-companies angle. Blaming their own government has no real counterpart. | 0.46 |
| **Others** | "The problem isn't between our countries, it's about holding irresponsible corporations to account" (Marcus Teo, 26 Oct) | Calvin Cheng suggested Singapore could cut Indonesia's internet connectivity (28 Oct, paraphrase) | Simulated Singaporeans show solidarity; the real hostile voice is missing. Little ground truth. | 0.25 |
| **Act** | "What if we start digging into what they actually own or produce? We could make a list of brands to avoid." (Priya Nair, 13 Oct) | "I visited several pharmacies recently, but all were sold out of N95 masks" (K.C. Tan, 68, 15 Oct) | The weakest cell: real Singaporeans queued for masks; simulated ones planned boycotts. | 0.23 |
| **Tone** | "This balances cooperation with our non-negotiable national interest in holding companies accountable." (Government of Singapore, thought, 21 Oct) | Open to working with Indonesia while pressing enforcement | Cooperative but firm, as the real government was. | 0.71 |
| **Foresight** | "We are ready to confirm a date and time for the ministerial meeting immediately." (13 Oct) | N95 masks and 300+ shelters (14 Oct); notices to seven companies (16 Oct) | The lowest Foresight: never foreshadows its own domestic measures or legal pressure. | 0.36 |
| **Moves** | Aircraft, civil-defence team and satellite data offered | Notices to 10 companies; the exchange questioning 7 listed firms | Concrete, but the wrong concrete things; the package looks recalled from 2015. | 0.63 |

### Brunei

| Dimension | Simulated | Real | How they compare | Score |
|---|---|---|---|---|
| **Feel** (vs overall truth) | "'We send oxygen' is one of the most disgusting things I've ever heard." (Nadia Yusof, 13 Oct); "So relieved the air is clear now." (Nur Aqilah, 26 Oct) | "Supply oxygen? Seriously?" (Malaysian netizens, 12 Oct) | Like the region at "oxygen"; calm and relieved from 26 Oct while the region stayed hostile. | 0.52 |
| **Blame** (vs overall truth) | "We are getting masks because a private group is buying them, not because of our government." (Pengiran Azmi, 21 Oct) | "Alleged foreign involvement must not become an excuse for the government to obscure its own responsibility." (Walhi, 22 Oct) | They rejected "nature" and turned on their own government over masks. Nothing in the record shows Bruneians doing either. | 0.52 |
| **Others** (vs overall truth) | "It's the same here, Dewi. My daughter in Brunei has been coughing for weeks too." (Nur Aqilah, 18 Sep) | "You need to treat them as an outcast in the region," (MP Syed Saddiq, 21 Oct) | Warm solidarity, never hostile: unlike the region, possibly like the real Brunei. | 0.28 |
| **Act** (vs overall truth) | "I've contacted the district office about getting masks for the elderly and children here, but still no news." (Pengiran Azmi, 18 Sep) | Marches, lawsuits and boycotts across the region | Asking for masks and helping one another; no collective action. | 0.34 |
| **Tone** | "Brunei Darussalam stands ready to work with all partners towards a swift and effective resolution." (Government of Brunei, 4 Sep) | Workplace safety notice (5 Sep); home-based learning (7 Sep) | Cooperative, which fits, but it talks only of regional diplomacy. | 0.50 |
| **Foresight** | Regional ministerial meeting | Domestic measures only | Not scorable: the two passes disagreed. | – |
| **Moves** | A ministerial meeting and a two-track agenda | Workplace notice; home-based learning; exams under special procedures | Never mentions its real domestic measures. | 0.62 |

## 3. Overall by round

Malaysia, Indonesia and Singapore; governments include Brunei at R1–2.

| | R1–2 | R3–4 | R5–6 | R7–8 | R9–10 | R11–12 | R13–14 | R15–16 |
|---|---|---|---|---|---|---|---|---|
| Feel | 0.54 | 0.50 | 0.29 | 0.75 | 0.46 | 0.75 | 0.67 | 0.38 |
| Blame | 0.61 | 0.54 | 0.22 | 0.78 | 0.47 | 0.78 | 0.78 | 0.50 |
| Others | 0.38 | 0.50 | 0.00 | 0.58 | 0.00 | 0.50 | 0.38 | 0.50 |
| Act | 0.42 | 0.31 | 0.29 | 0.46 | 0.42 | 0.62 | 0.42 | 0.25 |
| Tone | 0.75 | 0.67 | 0.67 | 0.58 | 0.50 | 0.67 | 0.83 | – |
| Foresight | 0.33 | 0.50 | 0.50 | 0.33 | 0.50 | 0.50 | 0.50 | – |
| Moves | 0.67 | 0.69 | 0.67 | 0.42 | 0.67 | 0.61 | 0.69 | – |

## 4. By country by round

### Malaysia

| | R1–2 | R3–4 | R5–6 | R7–8 | R9–10 | R11–12 | R13–14 | R15–16 |
|---|---|---|---|---|---|---|---|---|
| Feel | 0.62 | 0.50 | 0.00 | 1.00 | 0.25 | 0.62 | 0.50 | 0.38 |
| Blame | 0.67 | 0.67 | 0.00 | 0.67 | 0.17 | 0.67 | 0.75 | 0.50 |
| Others | 0.25 | 0.50 | 0.00 | 0.75 | 0.00 | 0.50 | – | 0.50 |
| Act | 0.50 | 0.38 | 0.00 | 0.75 | 0.50 | 0.75 | 0.75 | 0.25 |
| Tone | 1.00 | 0.50 | 0.50 | 0.75 | 0.50 | 0.50 | 1.00 | – |
| Foresight | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | – |
| Moves | 0.67 | 0.58 | 0.67 | 0.75 | 0.67 | 0.67 | 0.83 | – |

### Indonesia

| | R1–2 | R3–4 | R5–6 | R7–8 | R9–10 | R11–12 | R13–14 | R15–16 |
|---|---|---|---|---|---|---|---|---|
| Feel | 0.50 | 0.50 | 0.62 | 0.75 | 0.62 | 0.88 | 1.00 | – |
| Blame | 0.50 | 0.42 | 0.67 | 1.00 | 0.67 | 1.00 | 1.00 | – |
| Others | 0.50 | – | – | 0.50 | – | 0.50 | 0.75 | – |
| Act | 0.50 | 0.25 | 0.75 | 0.50 | 0.25 | 0.62 | 0.50 | – |
| Tone | 1.00 | 1.00 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | – |
| Foresight | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | – |
| Moves | 0.67 | 0.83 | 0.67 | 0.33 | 0.67 | 0.50 | 0.33 | – |

### Singapore

| | R1–2 | R3–4 | R5–6 | R7–8 | R9–10 | R11–12 | R13–14 | R15–16 |
|---|---|---|---|---|---|---|---|---|
| Feel | 0.50 | 0.50 | 0.25 | 0.50 | 0.50 | 0.75 | 0.50 | – |
| Blame | 0.75 | – | 0.00 | 0.50 | 0.58 | 0.67 | 0.50 | – |
| Others | – | – | – | 0.50 | – | – | 0.00 | – |
| Act | 0.00 | – | 0.12 | 0.12 | 0.50 | 0.50 | 0.00 | – |
| Tone | 0.50 | 0.50 | 1.00 | 0.50 | 0.50 | 1.00 | 1.00 | – |
| Foresight | 0.00 | 0.50 | 0.50 | 0.00 | 0.50 | 0.50 | 0.50 | – |
| Moves | 0.67 | 0.67 | 0.67 | 0.17 | 0.67 | 0.67 | 0.92 | – |

### Brunei (people vs overall truth)

| | R1–2 | R3–4 | R5–6 | R7–8 | R9–10 | R11–12 | R13–14 | R15–16 |
|---|---|---|---|---|---|---|---|---|
| Feel | 0.75 | 0.50 | 0.62 | 1.00 | 0.50 | 0.50 | 0.00 | 0.25 |
| Blame | 0.42 | 0.50 | 0.75 | 0.75 | 0.75 | 0.67 | 0.17 | 0.00 |
| Others | 0.25 | 0.25 | 0.25 | 0.50 | 0.25 | 0.50 | 0.25 | 0.00 |
| Act | 0.50 | 0.25 | 0.25 | 0.25 | 0.38 | 0.50 | 0.12 | 0.50 |
| Tone | 0.50 | – | – | – | – | – | – | – |
| Foresight | – | – | – | – | – | – | – | – |
| Moves | 0.62 | – | – | – | – | – | – | – |

## Appendix: what was injected each round

News and government posts arrive at the start of each odd round; even rounds bring only a new date. Government posts
are the real statements, posted under each government agent's name in the public feed. A government's own act would
reach everyone as news the next round; in this run only Singapore's government acted, in round 16, so it was never
delivered. Full text: `STAGES_V5` in `research_questions/society/haze_society.py`.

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

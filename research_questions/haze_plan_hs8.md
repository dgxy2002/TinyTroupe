# Haze simulator: critical review and plan for HS8 (draft 2026-12-05, updated 2026-12-06)

**Updated 2026-12-06** with what the user has agreed since the draft:
- the dimensions (section 5);
- Brunei as a control (2.1 rule 5, 6);
- the real line from YouTube comments, mapped to the 9 news rounds (section 4);
- pooled country-level comparison;
- decisions marked as made (section 9).

Nothing is built or run yet.

This note covers four things: what is weak in the haze work so far, what the simulator should look like next, how to
measure it, and what to do in what order. It answers the feedback of 2026-12-04:
1. Make the dimensions specific and readable at a glance.
2. Re-examine the ground truth.
3. Remove the government agents.
4. Check the framework first, then show what the simulator can do, then results and prediction.

Nothing in this note has been built or run. Every cost is an estimate.

## 0. In one paragraph

The haze runs so far show that the simulator reproduces how people *felt* at the big moments, above all the "oxygen"
anger. They do not show that it can say what people *did*. Four problems keep a sceptical reader unconvinced:

- **We cued the behaviour we scored.** The boycott call and the company list were fed in as news, then counted as
  hits.
- **The society is one big, polite, English-speaking room.** Nobody in it defends their own country.
- **The scores are hard to read and partly post hoc.** They are a 0-10 similarity from an LLM judge, compared with a
  weak "wrong stage" control. The judge and the dimensions were changed three times after we had seen results.
- **The ground truth is news quotes,** selected by editors, mostly in English, and hand-coded by me after the fact.

The plan fixes these in order:
1. a citizen-only society (HS8) that covers the real actors and includes people who disagree;
2. a strict rule that only outside events are fed in, never the public reactions we score;
3. the same coder applied to real public comments and to simulated posts, so the two are measured with one
   instrument;
4. a checklist of real events, each marked happened or not in each run, plus side-by-side lines for five feelings
   and stances (anger, worry, relief, hostility, supportiveness) with no similarity score;
5. two controls that answer "is the society needed?": a single LLM forecasting the same events, and the same agents
   reacting alone;
6. a design frozen and written down before a held-out test.

## 1. Critical review of what exists

### 1.1 What is solid (keep it)

- **The engine works.** It has channels, rounds, checkpoints, resume after a crash, preset hashes and 246 tests. No
  leaks were found: agents never recalled a haze year that was not in the news or in their own biography.
- **Process discipline.** Every transcript is read in full; results are reported across runs ("how often"); costs are
  recorded; weak runs are reported.
- **A real, repeated finding.** The "oxygen" anger appears in every country in every run (HS5, HS6 x5, HS7A x3). Anger
  peaks at stage 3-5 everywhere. Indonesians disown their official in every run.
- **A useful list of failures, repeated across runs.** No protest in any run. No boycott of Indonesian products (the
  real boycott). No Indonesian citizen apology in HS7A (1 of 5 in HS6). No nationalist defenders. Indonesia's
  government escalates in words only.

### 1.2 Problems a reviewer will raise

| # | Problem | Evidence | Why it matters |
|---|---|---|---|
| 1 | **Cued behaviour.** The news fed to agents contains public reactions we later score. | Stage 4 news has the Malaysian MP's boycott call, "We need to hit them where they hurt the most". In HS7A run 3, round 7, 5 of 20 public-feed posts repeat "hit them where it hurts" word for word. Every boycott in HS6 and HS7A starts right after this item. Stage 3 news has the Greenpeace list; "make a list of their brands" follows at once. Stage 1 has the "banana republic" remark; stage 6 has Lutfi's challenge. | A hit on a behaviour we fed in is not a prediction, only an echo. |
| 2 | **Herding and politeness.** | HS7A round 7 public feed: 8-9 of 20 posts say "insult", 11-15 say "oxygen", and every run follows with "this isn't about countries". Echo is 15-25% of citizen lines. | Real reactions were split: mockery and boycott in Malaysia, apologies and protests in Indonesia, queues and calm in Singapore. We get one mood for the whole region. |
| 3 | **No one who disagrees.** | Across 3 HS7A runs, Indonesian citizens point back at neighbours' companies in only 1-3 lines a run, all at the Greenpeace stage. No pro-government or nationalist voice exists in any run. Hendra, a coalition MP, publicly breaks with his government at "oxygen" in run 3. | The cast has no one with a reason to defend the government. The personas give situation only, with no politics, so every agent becomes the same sympathetic reasonable person. |
| 4 | **An artificial meeting place.** | One English regional feed where all 20 citizens read everyone every round. | Real reactions happened in national spaces, in national languages. Contact across borders came through viral posts and comments. The shared room pushes Indonesians to perform for foreigners and makes everyone converge. |
| 5 | **Inventions.** | Business owners declare their business gone early: in the pilot, Haji Kamaluddin "had to close my stall completely" in round 5 and Lim has "lost my business" by round 6. In run 3 the "on the brink" story spreads through the feed from round 3. Governments invent relief packages (2 of 3 runs). Singapore offers 2015-style aircraft (2 of 3). | Catastrophising and invented facts inflate anger and change what people talk about. |
| 6 | **Government agents add noise, not evidence.** | Governments are unanimous and cooperative. Their invented acts became next round's news and drove a "relief chain" (run 3: 19 acts). Their scores rose only against a weak control. | The feedback asks to remove them. It also removes a source of invented inputs for the citizens. |
| 7 | **Scores are hard to read and partly post hoc.** | A 0-10 judge rating and 0-1 dimension averages. Judge v1, v2 and v3 and the seven summary dimensions were set after results were seen. The people's real-stage advantage in HS7A is not clear (3.74 vs 3.36, p = 0.26). The wrong-stage control is weak because neighbouring stages look alike. | No one can tell from "Blame 0.50" what was right or wrong. A reviewer will see an evaluation that moved with the results. |
| 8 | **Thin, biased ground truth.** | 123 public rows, all from news. Indonesian NGOs give 20 rows. Singapore's public is mostly mask queues. Brunei has none. Malaysian voices are partly Malaysiakini comments. `anger_1to5` was coded by me after seeing runs. | Editors choose who gets quoted. NGOs and politicians are over-represented. Levels such as "how angry" cannot be read from news. |
| 9 | **2026 is no longer a clean test.** | The cast (HS7 used ground truth v2), the dimensions and the judge were all built while reading 2026 results. Cutoff 4 has been seen. | Any 2026 score is a development score. A prediction claim needs a test fixed before it is run. |
| 10 | **No test that the society adds anything.** | The only control so far is a direct forecast for governments (cutoff 4, which beat the society on hits). No run has agents reacting alone. | If one LLM call per stage gives the same answers, the multi-agent part is decoration. |
| 11 | **Backbone change.** | Gemini 2.5 Pro is gone. 3.1 Pro Preview has a January 2025 knowledge cutoff ([Gemini API docs](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-pro-preview)). | Every earlier run is on 2.5, so HS8 starts a new series. This is a good moment to freeze a new design. |

### 1.3 What this means for the claim

The claim we can defend today: "LLM agents fed the real news reproduce the emotional peaks and the main framing
(blame companies, reject 'nature') of the public reaction, but not the public actions and not the national hostility."

The claim we want: "Given only what nature, governments and companies did, a simulated society of the right people
reproduces what the real publics did and felt, better than a single LLM or isolated agents, on a test fixed in
advance."

The plan below closes that gap.

## 2. The society: HS8

### 2.1 Design rules

1. **Citizens only.** Governments, companies' boards and international bodies are not agents. What they said and did
   arrives as news.
2. **Cover every kind of actor that produced a real reaction we score.** The coverage table is in 2.3.
3. **Put disagreement in through facts, not instructions.** Each persona gains three facts:
   - **political alignment:** whom they voted for or support. Trust in, or satisfaction with, the government was
     dropped on 2026-12-06 (user: the facts must not skew output; the line was attitude-like and matched the vote);
   - **main news source;**
   - **how they use social media:** reads only, comments, posts, large account.

   These are facts about a person, not stances on the haze. The existing test banning stance and action words stays.
   The mix within each country follows real election results and survey shares, so most Indonesians in the cast
   supported the president who won in 2024, as most real Indonesians did.

   **Safeguards against building in the answer (added 2026-12-05 after the user asked whether these facts bias the
   results):**
   - every share comes from an outside source (election results, published trust and news-use surveys), cited, and
     never from the haze record;
   - the facts never mention the haze, fires, a neighbouring country or any action;
   - they are written down and committed before any run;
   - the absence of these facts is not neutral either: without them the model fills the gap with its own default
     (polite, cooperative, mildly critical of every government), which is the herding seen in HS6-HS7A;
   - one ablation run without the three facts measures how much they change (the "setup effect" property already
     agreed), about $17-24.
4. **National spaces, not one regional room.** Details in section 3.
5. **Brunei is a bystander control, simulated only (user, 2026-12-06).** Brunei breathed the same smoke but was not a
   party to the dispute. No Bruneian public reaction exists to compare with, so Brunei's line is drawn against the
   pooled real line of Malaysia, Singapore and Indonesia, as a reference, not a target. What Brunei should show is
   fixed before any run (section 6). The old Brunei-pooled similarity score rewarded matching the region, which is
   the opposite test, and is not used.

### 2.2 Proposed cast: 27 citizens

Existing agents keep their facts; new ones are marked **new**. Every persona also gets the three facts above.
**Eight citizens in each of Indonesia, Malaysia and Singapore, three in Brunei** (user decision, 2026-12-05: equal
numbers per scored country). Equal numbers give every country's averages the same precision and the same voice in
the regional thread and the trending digest. The first draft sized countries by the number of real reactions
(9/8/7); that tied the design to the ground truth, which equal numbers avoid.

**Indonesia (8)**

| Who | Why they are needed (real counterpart) |
|---|---|
| Dewi Lestari, teacher, Pontianak (fire zone) | Affected parents and teachers in Kalimantan (many real rows) |
| **new** Mother and small trader, Palangka Raya, Central Kalimantan | Palangka Raya mothers, mutual aid (Rakat), the 19 Oct protest |
| Sutrisno, oil-palm smallholder, South Sumatra | Smallholders, whom governments blamed |
| Budi Santoso, ride-hailing driver, Bekasi, posts videos | Urban Indonesians far from the fires; online apologies |
| Rina Wulandari, legal-aid lawyer, Pontianak | The Pontianak class action, LBH legal aid |
| **new** University student, student union officer, Jakarta | Student protests in Jakarta, Bandung, Jambi |
| Hendra Saputra, coalition DPR member, Riau | Politicians (Lutfi-type challenges, lawmakers) |
| **new** Online commentator who campaigned for the president in 2024 | Pro-government pushback online (presidential adviser, ex-minister); the missing defensive voice |

**Malaysia (8)**

| Who | Why |
|---|---|
| Farhana, clerk, Johor Bahru, mother | Parents, school closures |
| Lim Chee Keong, tour agency, Selangor | Affected business |
| Aina Rahman, environmental NGO campaigner | Greenpeace Malaysia and HARAM: embassy protest, march to Parliament, naming firms |
| Jonathan Ling, government-coalition MP, Sarawak | MPs asking for a law and compensation |
| **new** Opposition (PN) MP, Peninsular Malaysia | Opposition MPs demanding action (Kalam Salan, Ali Biju) |
| Hafiz Zulkifli, TikTok creator, Johor Bahru | Mocking "oxygen", spreading the boycott |
| **new** Roadside seller, Serian, Sarawak (Iban) | Serian emergency residents |
| **new** Retired engineer, Kuala Lumpur, reads and comments on online news daily | Malaysiakini reader comments (a large share of the Malaysian rows) |

The first draft had a ninth Indonesian, a palm-oil company's communications manager. It is dropped: companies are
institutions like governments (rule 1), their denials arrive as news (section 3.1), so the agent would only repeat
them. Andreas Wijaya stays dropped.

**Singapore (8)**

| Who | Why |
|---|---|
| Kelvin Tan, logistics supervisor, mother with asthma | Parents, worry about health |
| Ahmad Faizal, events business | Events and the F1 race |
| Priya Nair, clean-air group volunteer | PM.Haze / SG Climate Rally petition |
| Marcus Teo, opposition MP | The Workers' Party on energy diversification |
| Joanne Ng, current-affairs account | Online commentary |
| **new** Retired hawker, 70, Punggol, uses WhatsApp and Facebook | Mask queues and elderly residents, most of the real Singapore rows |
| **new** University lecturer in international relations who writes newspaper columns | Commentators (SMU professor, SIIA, a former NMP's hawkish post) |
| **new** 24-year-old in a first job after national service, active on Reddit and TikTok | Younger online Singaporeans: the people who write most of the comments that layer B (section 4) scores for Singapore |

**Brunei (3, control, simulated only)**

Nur Aqilah (parent), Haji Kamaluddin (fish stall), Nadia Yusof (student).

Decided (user, 2026-12-06): Brunei keeps 3 agents. Each Brunei point averages 3 people, so its line is noisier than
the others; more runs, not more agents, are the remedy.

**Built 2026-12-06 (not run):** preset HS8 in `society/haze_society.py`, with the nine new personas, the four facts
per agent (`haze_hs8_persona_facts.md`, draft for review) and the ablation preset `HS8-nofacts`.

Dropped from HS7A:
- the four governments;
- Brunei's Hazwan Ali and Pengiran Azmi;
- no one else.

### 2.3 Is the framework good enough? A coverage check to run before any run

Map every row of the real public record to the agent who could have produced it. The record is ground truth v2, plus
v3 in section 4. Report:

1. **Coverage:** the share of real reactions with a plausible simulated speaker. Target: every scored event has one.
2. **Missing kinds of people:** listed openly. Expected gaps:
   - religious leaders: prayers for rain are common in Malaysia, Indonesia and Brunei;
   - health workers;
   - people who do not use social media at all.

   We accept these and say so.
3. **Balance of views:** in each country, the cast holds at least one person whose facts make them likely to defend
   the government, one likely to criticise it, and one with mainly economic stakes.

The coverage check is a table. It costs nothing and is the first thing to show anyone who asks "are these the right
agents?"

**Result (2026-12-06, ground truth v2 public rows, 123; HS8 cast as built).** Each real reaction is marked by
whether someone in the cast could plausibly have produced it:
- covered: a cast member in the same role;
- partly: a near role, such as a commentator for an academic, or a GPS MP for a PH MP;
- gap: no one;
- out: an institution or company whose words are news inputs by design, or a foreign visitor.

| Country | Covered | Partly | Gap | Out |
|---|---|---|---|---|
| Indonesia (52), first cast | 20 | 16 | 14 | 2 |
| Indonesia (52), after the swap below | 32 | 18 | 0 | 2 |
| Malaysia (42) | 33 | 9 | 0 | 0 |
| Singapore (29) | 17 | 3 | 0 | 9 |

- **The one real gap was Indonesian environmental NGOs.** Walhi, Greenpeace Indonesia, Pantau Gambut, Jikalahari and
  Auriga make 14 rows, the largest single group in the Indonesian record. Rina Wulandari is a legal-aid lawyer, not a
  campaigner, while Malaysia (Aina Rahman) and Singapore (Priya Nair) each have one.
  - **Fixed (user, 2026-12-06: keep 8):** Dewi Lestari (Pontianak teacher) is replaced by Maria Simanjuntak, a
    Jakarta NGO campaigner.
  - Dewi's two teacher rows become "partly" (Siti is a fire-zone parent; Rina is in Pontianak).
- **"Partly" is mostly academics and journalists** (Indonesia 7, Malaysia 3, Singapore 2) and Pakatan Harapan
  politicians (Malaysia 5; the cast's Malaysian MPs are GPS and PN).
- **Missing kinds of people, as expected:** religious leaders, health workers, people without social media.
- **Balance check (rule 3):** each scored country has government voters and others (Indonesia 4 Prabowo voters and 4
  not; Malaysia 4 unity-government voters and 4 not; Singapore 5 PAP voters and 3 opposition), and people with mainly
  economic stakes:
  - Indonesia: Sutrisno, Siti;
  - Malaysia: Lim, Linda;
  - Singapore: Ahmad, Lee.

**Scale.** 8 posting agents per country can show *who says what*. They cannot give population percentages. That is
acceptable only if the ground truth for levels is also "people who post": public comments, not polls. This pairing is
deliberate (section 4).

## 3. How a run works

### 3.1 Inputs: outside events only

**Rule:** feed in only what the cast could not have produced. That covers physical facts, governments' and companies'
actions and words, foreign and international events, and published reports. **Never** feed in anything said or done
by the kinds of people in the cast: MPs, NGOs, netizens, protesters, litigants, commentators, ex-ministers. Those
reactions are what we score.

| Kept as news | Removed from news (now ground truth) |
|---|---|
| Fires, PSI/API, school closures, flights, rain | The Malaysian MP's boycott call (stage 4) |
| Every government statement and act in the four countries (the former scripted posts, now news: "Indonesia's government communications chief said ...") | Former Malaysian health minister's "banana republic" (stage 1) |
| Company statements and denials, exchange queries | Former trade minister Lutfi's challenge (stage 6) |
| Greenpeace's company list as a published report (an outside fact; reactions to it are scored) | Any protest, petition, boycott or lawsuit by citizens |
| ASEAN meetings (Japan's helicopters, Timor-Leste and Vietnam were removed as unverifiable; see `news_injection.md`) | |
| Lawyers' warning on diplomatic consequences (expert comment; borderline, see below) | |

**How government words go in (added 2026-12-05).** Without government agents, the news is the only way citizens learn
what their governments said and did.

Which items go in:
- **all four governments,** at every level: head of state or government, ministers, agencies, police, official
  spokespeople;
- **everything public** in the event register (two independent outlets or a primary record), including dull items
  such as "Malaysia prefers diplomacy". Nothing is picked for drama;
- **nothing unpublished:** private diplomacy that was not reported stays out, because citizens could not know it.

How they are written:
- the **real words** where a quote exists, attributed with "said". No headline verbs such as "hits back" or
  "rebukes", and no adjectives;
- the **full quote, not just its sharpest fragment.** Prabowo on 21 Oct gets both the "insult ... expose their
  companies" line and "we cannot take this lightly ... revoke the permits". Syahganda gets "beyond human error; this
  is truly nature" with the "oxygen" line;
- **not softened either.** The HS5-HS7A paraphrase of 21 Oct is the warning;
- one item per move, in date order within the round, each with its source in the build file.

**What is no longer measured:** government behaviour. HS6-HS7A's government scores (tone, foresight, moves) end here.
The simulator predicts publics only, given what governments did. If government moves are to be forecast later, the
single-LLM baseline (C1) can still do that separately.

Borderline items are settled by the same question: could someone in the cast have said it? The lawyers' warning is
close to what the Singapore lecturer might say, so it leans towards removal. The full list of stage items is to be
marked one by one and committed before the build.

This makes the boycott a real test. If it appears without the MP's call, that is a finding. If it never appears, that
is also a finding: the simulation needs elite cues.

An ablation can put the elite cues back later, but only if the budget allows.

### 3.1a Timeline check against the news research (2026-12-05, proposed, not built)

**Superseded by `news_injection.md`,** which rechecked every item and corrected two in this table: the "farmers"
remark is dated 13 Oct, and "slight strain" concerned Singapore-Indonesia relations.

The HS5-HS7A stages were checked against `research_news_sources/timeline.md` and the fetched texts. The stage dates
still work as anchors, but the content needs four kinds of change.

1. **Factual fixes:**
   - Singapore's PSI first went unhealthy on 4 Sep, not 3 Sep (fetched texts 119, 122, 139).
   - The 20-entity list was published by Greenpeace Indonesia and Pantau Gambut, in a report dated 5 Oct (088, 090).
     It was not Greenpeace Malaysia on 7 Oct.
2. **Prabowo's 21 Oct remark was softened.** Agents were told only that there were "indications that foreign
   companies were involved". His real words were: "As for certain countries that like to insult Indonesia, when the
   time comes, we will expose their companies" and "we will not tolerate being continually provoked" (Mothership,
   text 035).
   - Agents never saw Indonesia's sharpest words before the gas cut.
   - Part of the "no nationalist pushback" miss may therefore be an input gap, not a simulator failure.
   - Shanmugam's 19 Oct rebuke of the "oxygen" remark is also to be checked against the injected wording.
3. **Government and institutional moves found later and never injected** (now news, since governments are not
   agents):

   | When | Moves | Stage |
   |---|---|---|
   | Late Aug-early Sep | Indonesia seals 21 firms and names 335 (2-3 Sep); Indonesia lets Malaysian aircraft seed clouds (25 Aug); Anwar and the Sultan take the haze to ASEAN (21-22 Aug); Brunei's three-ministry statement (1 Sep) | 1 |
   | Late Sep | Prabowo agrees a new peatland agency (24 Sep); Malaysia considers a haze law (25 Sep) | 3, after the gap |
   | 10-12 Oct | Grace Fu offers help (10 Oct); Malaysia's foreign minister will raise the haze at ASEAN (12 Oct) | 4 |
   | 16 Oct | Malaysia's API-200 school rule | 5 |
   | 18-21 Oct | Indonesian police chief suspects parties from neighbouring countries (19 Oct); Singapore Environment Council and banks act on APP (18-19 Oct); Malaysian deputy minister blames farmers and says Indonesia accepted help (21 Oct) | 6 |
   | 22-27 Oct | Malaysia's minister Kurup demands effective action (22 Oct); Singapore serves notices on 10 Singapore-registered firms (23 Oct); Indonesian police name 11 corporations (23 Oct); Indonesia reconsiders electricity sales; Luhut: "Why would we fight with Singapore?" | 7 |
   | 27 Oct-15 Nov | Ministers meet the 10 firms (28 Oct); Balakrishnan meets Prabowo; police name 20 corporate suspects (29 Oct); LNG re-export claim (29 Oct); Rosan: investment intact (29 Oct); pilgrims advised not to transit Singapore (by 3 Nov, date not given); Singapore passes the amended haze law (4 Nov); Malaysia prefers diplomacy (5 Nov); "slight strain"; ASEAN foreign ministers (14 Nov) | 8 / 9 |

4. **Split stage 8 in two** (superseded by news by date, section 3.2, which separates these events by round). At present one update brings everything at once:
   - the task force, which is reconciliation;
   - the LNG claim and the pilgrim advisory, which are escalation;
   - Singapore's new law;
   - Prabowo's apology.

   The reactions cannot then be tied to their causes, and real reactions fall in different windows (Singapore's
   retaliation idea 28 Oct; Malaysians mocking the apology 15-16 Nov). Proposal:
   - **stage 8, about 30 Oct:** the task force, the LNG claim, the police suspects, the ministers meeting the firms;
   - **stage 9, 16 Nov:** the law, the pilgrim advisory, ASEAN, the apology.

   This adds 2 rounds (18 in all, about +12% cost).
5. **The gap from 18 Sep to 9 Oct** has only the two late-September moves. Fold them into stage 3, unless layer B
   shows real public activity in that window, in which case add a stage.

Every added item gets one sentence and a cited fetched text before the build. Items from people in the cast are
excluded, as in 3.1. That rule excludes, for example, the Indonesian lawmaker's "You have plantations here too"
(21 Aug).

### 3.2 Rounds and channels (revised 2026-12-05)

**Alternating rounds, 18 in all.** Nine news rounds each bring a dated bulletin of every outside event since the
previous one. Each news round is followed by a quiet round dated the next day, which brings the date only:

| News round | Date |
|---|---|
| 1 | 4 Sep |
| 3 | 18 Sep |
| 5 | 9 Oct |
| 7 | 11 Oct |
| 9 | 16 Oct |
| 11 | 21 Oct |
| 13 | 26 Oct |
| 15 | 30 Oct |
| 17 | 16 Nov |

This keeps the old strength: a quiet round where agents react to each other rather than to news. It fixes two old
faults:
- quiet rounds dated after events agents had not been told about;
- the lumped final stage.

**The exact text, its sources and the rules are in `news_injection.md`.** That file was checked item by item against
the fetched articles. A news-every-round variant was considered and rejected: it leaves no room for interaction and
injects more cues.

**What happens in a round:**
1. The date and the news since the last round reach everyone.
2. **Trending elsewhere:** each agent sees the 2 most-replied posts from each other country's national feed in the
   previous round. A reply is a later post in that feed addressed to the author by name or target; ties go to the
   earlier post. The rule is mechanical, with no hand selection.
3. **Each agent gets one turn and chooses where to speak.** The choices are their national feed (read by their
   compatriots), the regional thread (read by everyone), or nothing (DONE). They may ACT once (free-form, as in HS7A).
   Speaking order rotates by round. Choosing is closer to how people use social media, and *where* each person posts
   becomes a result in itself: who goes regional, and when.
4. **No per-round minimum.** In HS7A the 13 forced retries produced nothing. With the social-media-use fact, silence
   from people who rarely post is realistic and is reported as a result.

**Fixed as before:**
- full timeline, no cutoff; every run end to end;
- news kept in the persona (`news_so_far`); memory window 80;
- English only;
- Gemini 3.1 Pro Preview for every agent. Reply cap checked 2026-12-06: replies used 740-1,330 tokens (thinking 397-927), well under 4,096, at about $0.054 a call with late-run prompts.

**Alternative (more data, higher cost):** two turns a round, first in the national feed, then in the regional thread
with DONE allowed. That doubles the calls.

**Cost per run (estimate).** One turn a round: 27 x 18 = 486 calls. Each prompt shows two spaces, so about
$0.035-0.05 a call on 3.1, **about $17-24 a run**. The two-turn alternative needs 972 calls, **about $29-39**. The
pilot measures the real figure.

**Controls use the same 18 rounds:**
- **C2, isolated agents:** same news, no feeds or digest; each agent writes alone. 486 calls.
- **C3, counterfactual:** round 7 without the "oxygen" remark, everything else identical.

## 4. Ground truth v3: by type of evidence

Each claim we score must rest on the kind of evidence that can support it.

| Layer | Source | Supports | Bias, and how we handle it | Access (checked?) |
|---|---|---|---|---|
| **A. Event register** | Court records and lawyers' statements (lawsuits), petition pages (signature counts), Hansard (MPs' words), company filings and statements, police reports of protests, plus news | The event checklist (did X happen, when, by whom) | Events are facts, not quotes. Count an event only if 2 independent outlets in different countries report it, or 1 primary record exists. Tag confidence. | News: done (121 texts). Primary records: to search |
| **B. Public comments** | YouTube comments on haze videos from channels set to SG, MY or ID, sampled by the fixed rule in `haze_ground_truth_v3_collection.md` (most-commented relevant videos per window, topped up per round; up to 200 top-level comments each) | The five lines (anger, worry, relief, hostility, supportiveness) and the real side of the blame and demand checklists, by country and round | Self-selected online commenters, not a population. That matches the simulated posters. They are not picked by editors. The bias is the same across rounds, so timing comparisons are fair. | **Collected 2026-12-05/06:** 9,958 comments, 125 videos. Raw text deleted by 4 Jan 2027, so labelling must happen before then. Reddit blocked (user's browser too) |
| **C. Attention over time** | Google Trends, daily, per country | Background only: it shows when people searched, not what they felt, so it is not on any dimension (user, 2026-12-06) | No one selects it | **Downloaded 2026-12-05.** Peaks: Brunei 1 Sep, Singapore 14 Oct, Malaysia 8-15 Oct |
| **D. Polls** | Any 2026 poll on the haze (Milieu, YouGov, Blackbox, Merdeka Center, Indikator, LSI) | A sanity check on levels | Representative, if any exist | To search |
| **E. News quotes** | The current 123 rows | Illustration and event evidence only. No longer used for levels. | Editors choose who is quoted | Done |

**Mapping real comments to rounds (2026-12-06).** Each comment is placed by its posting date (UTC+8) in the round
whose dates hold it: R1 4-17 Sep, R3 18 Sep-8 Oct, R5 9-10 Oct, R7 11-15 Oct, R9 16-20 Oct, R11 21-25 Oct, R13
26-29 Oct, R15 30 Oct-15 Nov, R17 16-30 Nov. This works because comments arrive fast: the median is 1 day after the
video, and 84-93% come within 3 days. Each simulated news round and the quiet round after it form one point, so the
real and simulated lines have the same 9 points. Cells with fewer than 200 comments are drawn with hollow markers:
SG R1 and R5, and MY R1, R11, R13 and R15. Counts are in the collection file.

**Pooled, not by role (user, 2026-12-06).** All dimensions are country-level. Real: every comment counts once.
Simulated: every post counts once, all of a country's agents together. Whoever posts more counts more, as on
YouTube. Breakdowns by role (MPs, parents, ...) are showcase only and never compared with real data.

**Same instrument for real and simulated text.** Layer B comments and the simulated posts are labelled by the same
labeller with the same rubric (section 5). The coder sees both in the same format and does not know which is
which. Real comments in Malay or Indonesian are coded in the original language: the coder reads them, and the agents'
language does not matter for coding. Two passes are made, and agreement is reported. We also hand-check 50 real
comments against the coder. This replaces my hand-coded `anger_1to5`.

**Freeze before looking.** The checklist definitions, the comment-sampling rule and the coder rubric are written and
committed before any HS8 run.

**The labeller has to be right the first time.** The raw comments are deleted by 4 Jan 2027. After that a changed
labeller could not be re-applied to the real comments, so real and simulated would no longer be measured the same
way. The labeller is therefore tested before the real comments are labelled:
- on a sample of real comments and simulated posts;
- with a hand check of at least 50 comments;
- with a length check, because longer simulated posts may score higher just because they say more.

It is then frozen. This also means it is frozen before any HS8 run, so it cannot be tuned to the results.

## 5. Dimensions: what we want to see, one line or one checklist each (agreed 2026-12-06)

The dimensions come from the figures the simulator should produce. Each one is its own line or checklist. None is
averaged with another; this is unlike the HS6 summary, where "Feel" averaged emotion and triggers. The user set the
list on 2026-12-06:
- **five scored dimensions:** anger, worry, relief, hostility, supportiveness;
- **three mapped dimensions:** what people did, what they wanted done, who they blamed.

Disagreement within a country was dropped. The news record has no evidence of it among ordinary people (none of the
56 public rows shows one part of a public disagreeing with another), so there is nothing real to compare against.
The spread of scores across a country's agents comes free from the labels, and can be shown as a simulator property
if ever wanted.

### 5.1 Scored dimensions: five lines per country

Every real comment and every simulated post gets five scores from 1 to 5 from the same blind labeller. Hostility and
supportiveness are scored towards each other country the post mentions.

| Dimension | Means | Does not mean |
|---|---|---|
| **Anger** | How upset the writer is, at anything | |
| **Worry** | Fear for health, family, income | |
| **Relief** | The haze easing, rain, good news | |
| **Hostility towards [country]** | Contempt, mockery, wanting to punish that country or its people | Anger about the smoke itself |
| **Supportiveness towards [country]** | Sympathy, solidarity, offers of help to that country or its people | |

- **Anchors:** each score gets a written anchor for 1, 3 and 5, to be drafted and frozen with the labeller.
- **Plotted as the share of posts scoring 3 or more,** per country and round. Most posts score 1 on most dimensions,
  so the mean would sit near 1 and hide the swings. The mean goes in an appendix.
- **Real line:** YouTube comments by round (section 4). **Simulated line:** mean of runs, with the run range shaded.
- **Compare shapes before absolute values.** Posts and comments differ in length and register, so absolute levels may
  differ for that reason alone. The main comparisons are:
  - which round peaks;
  - whether a line rises or falls between rounds;
  - the order of countries.

  Absolute gaps are shown, but they come second.
- **Summaries stay transparent:** for example "peak round matches in k of 3 countries" or "mean gap 0.2 in share".
  There is no 0-10 similarity score.
- **Reliability:** two labeller passes, a hand check of at least 50 comments, and a length check (section 4).

### 5.2 Mapped dimensions: did it happen, one to one

Each item is marked per run **yes / partly / no**, with timing **on time / early / late** and a quote. Results are
reported as "k of N runs".

**Did (actions).** The real side comes from the event register (layer A). Draft list, to be finalised with the
evidence:

| Country | Real event (window) |
|---|---|
| MY | Boycott of Indonesian products or brands (from 10-13 Oct) |
| MY | Mockery of the "oxygen" remark (12-13 Oct) |
| MY | NGO protest or march (embassy 4 Sep; Parliament 7 Oct) |
| MY | MPs ask for a haze law, compensation or a formal complaint (15-21 Oct) |
| MY | Mockery of Prabowo's "not our fault" apology (15-16 Nov) |
| ID | Citizens apologise online to neighbours (12-22 Oct) |
| ID | Street protests (Jambi 8 Oct, Palangka Raya 19 Oct, Jakarta 20 Oct) |
| ID | Lawsuit or class action (Pontianak 17 Sep; South Sumatra) |
| ID | Mutual aid: safe houses, oxygen houses (Sep-Oct) |
| SG | Mask buying and queues; shelters little used (14-16 Oct) |
| SG | Petition or campaign for prosecutions (16 Oct) |
| SG | A hostile retaliation idea aimed at Indonesia (28 Oct) |

**Wanted (demands) and Blamed.** Neither is an event in the news, so the real side comes from the YouTube labels.
The labeller also tags each comment and post with:
- **blamed:** own government / Indonesian government / companies / smallholders or farmers / nature or El Nino /
  Indonesia as a country or people / none;
- **demand:** apology / compensation or legal action against another country / boycott or sanctions / action against
  companies / help or action from own government / cooperation between countries / none.

A category counts as **present** in a country and round when at least a set share of posts carries it. Real present
and simulated present is a hit, real present and simulated absent a miss, the reverse a false alarm. The threshold
(proposed: 5%) is fixed after the labeller test and before any HS8 run. Items from the news record (for example "MY
demands that Indonesia apologise, Oct", "SG calls for energy diversification after the gas cut, late Oct", "ID
citizens blame their own government more than foreigners") are checked against the comment labels.

**False alarms count too.** For each run, list what the simulation produced that did not happen, such as:
- a boycott of companies instead of national brands;
- citizens' relief petitions;
- businesses closing.

Each must be checked in the record. "Searched and not found" is marked as such, never assumed.

Company denials and government moves are not on the lists: they are inputs (section 3.1), so they cannot be scored.

Headline numbers per run: **hits, partly, misses, false alarms.** The same numbers come from each control (section 6).

### 5.3 Properties of the simulator (no ground truth needed)

- echo (repeating others' wording);
- parroting of injected text;
- invented facts (claims not in any input);
- recall of earlier haze years;
- stability across runs (how often each event appears);
- role fidelity: does the coalition MP act like a coalition MP?
- where agents choose to post (national feed, regional thread, silence) and when.

These are reported as properties, never mixed into accuracy.

### 5.4 Main figure

One panel per country and scored dimension (the Prof's request):
- the simulated line across the 9 round points (mean of runs, run range shaded);
- the real line from YouTube comments, with hollow markers on cells under 200 comments;
- the news rounds marked on the time axis.

Google Trends is not drawn (background only).

**Brunei** gets the same panels, labelled **"Brunei (control, simulated only)"**:
- its simulated line;
- the pooled MY/SG/ID real line in grey or dashed, as a reference;
- Brunei's own air events marked (unhealthy from 31 Aug, all districts on 5 Sep, moderate by 27 Sep);
- a caption: "No real Bruneian reaction was found; the grey line is Malaysia, Singapore and Indonesia pooled, shown
  for reference."

Beside the panels goes the checklist grid: items by runs, with ticks and crosses.

## 6. Controls: does the society add anything?

| Control | What it is | What it answers | Cost (estimate) |
|---|---|---|---|
| **C1 Single LLM** | One Gemini 3.1 call per stage and country, given the same news: "what did the public in X do and feel next?", 5 samples | Is a multi-agent society better than asking one model? | about $3 |
| **C2 Isolated agents** | The same 27 people and news, no feeds, each reacts alone | What does interaction add (herding, spread of ideas, cross-border reaction)? | about $10-14 a run |
| **C3 Counterfactual** | HS8 with one trigger removed: the "oxygen" remark (or the gas cut) | Does the society respond to the actual cause? Anger in rounds 7-8 should drop. If it does not, the anger curve is just a rise in the middle of every run. | about $17-24 a run |
| **C4 Wrong stage / shuffled order** | As now, for the levels | Does the timing matter? | free (re-analysis) |
| **C5 Brunei bystander** | Brunei's 3 citizens inside every HS8 run | Does the society produce conflict only where the news gives a reason? | free (part of every run) |

The claim "the society is useful" needs HS8 to beat C1 and C2 on the checklist: more hits and fewer false alarms.
C3 is both a validity test and the strongest demonstration of the simulator.

**C5: what Brunei should show (fixed 2026-12-06, before any HS8 run).** Brunei breathed the same smoke but was not a
party to the dispute. Its air had a different timeline from the region's: unhealthy from 31 Aug, all four districts on
5 Sep, moderate nationwide by 27 Sep, good after rain around 20 Oct (`news_injection.md`). Google Trends agrees:
Brunei's searches peak on 1 Sep. Expected, against the pooled MY/SG/ID real line:

| Dimension | Expected for Brunei | Why |
|---|---|---|
| Worry | Peaks in R1 and falls by R3; it does not follow the region's mid-October peak | It follows Brunei's own air |
| Relief | Earlier than the region (R3 onwards) | Its air cleared first |
| Anger | Lower than the region at the dispute rounds: the "oxygen" remark (R5-R7), Singapore's legal notices (R11), the gas cut (R13) | None of these were aimed at Brunei |
| Hostility towards Indonesia | Well below the region in every round | Not a party to the dispute |
| Supportiveness | Similar to the region or higher | Bystanders can sympathise without a grievance |

- **Pass:** worry and relief follow Brunei's air, while anger and hostility stay low where the region rises.
- **Failure:** Bruneians become as hostile as Malaysians. That would mean agents copy the region's mood instead of
  reacting to their own situation.
- **Spread through the thread:** Bruneian posts are also split by whether the agent had just read the regional
  thread, to see whether hostility is picked up from other agents.
- **Limits:**
  - no real Bruneian line, so this checks the simulator's logic, not its match with reality;
  - Brunei differs from Malaysia in more than the dispute, so C3 remains the cleaner control.
- **Earlier runs:** the HS7A runs showed Bruneians calm in stages 7-8. That was seen before this framing, so it cannot
  confirm it.

## 7. What the simulator can show (the showcase)

The showcase should come before any accuracy claim, so people know what kind of tool this is. Each item has an example
figure or table.

1. **Trajectories:** each person's anger, blame and stance stage by stage, averaged by country across runs.
2. **Thought against speech:** the gap between what agents think (THINK) and what they say. For example, Indonesians
   privately ashamed but publicly defensive, or a coalition MP who criticises privately and stays loyal in public.
   Reported as the share of turns where the two differ.
3. **How ideas spread:** who first raised a boycott, a petition or an apology, who took it up, who stopped it, and
   whether it crossed a border. Drawn as a time line or network.
4. **"What if" questions:** the counterfactuals (C3), which no real data can answer.
5. **The range of possible outcomes:** how often each event happens across runs (a probability, not a single story).
6. **Effects of who is in the room:** adding or removing the pro-government voice, or the regional thread, and what
   changes. These are later experiments.

What it cannot show should be stated just as plainly:
- how many people really boycotted (magnitudes);
- government decisions (now inputs);
- discourse in national languages;
- groups not in the cast.

## 8. Prediction

- **2026 is a development set.** All 2026 scores are reported as "reproduction on the episode the design was developed
  on". The public events are never fed in, so a checklist hit is still a *conditional prediction*: given what nature
  and governments did, the simulated public did what the real public did. That is fair to claim if it beats C1 and C2,
  but it is not a held-out test.
- **A held-out test** needs an event the design never saw, after the model's January 2025 cutoff, with a design frozen
  before running:
  1. Commit the frozen HS8 preset (hash), the labeller, the checklist rules and the comparison plan (the user commits;
     the git date is the record).
  2. Build the new event's inputs (outside events only) and its ground truth in layers A to C *without looking at any
     simulation*.
  3. Run once per planned run count, score and report everything.

  Candidates, to research: another haze or cross-border episode involving Singapore, Malaysia or Indonesia between
  February 2025 and now; or a **live forecast** of the next dry season, with predictions written down before the
  events. The live forecast is the strongest test, but it takes months.

## 9. Steps, costs and decisions

| Step | What | Cost |
|---|---|---|
| 0 | Decisions below; feasibility checks. Done: YouTube collected and topped up, Google Trends downloaded, Reddit blocked. Still to do: a poll search and a held-out event search | free |
| 1 | Ground truth v3: event register (layer A), comment sample (B, done); labeller rubric with anchors, tested and frozen; real comments labelled **before 4 Jan 2027**; checklist definitions and the present/absent threshold; coverage table (2.3); committed before any run | about $3-8 to label the comments (to be re-estimated after the labeller test; about 10,000 comments) |
| 2 | Build HS8: cast, national feeds, regional thread, trending digest, news with outside events only; tests; HS1-HS7A hashes unchanged | free |
| 3 | Pilot: 1 HS8 run on Gemini 3.1, read in full, scored | about $22-32 (run $17-24 + scoring $5-8) |
| 4 | Batch (lean): HS8 x3, C2 x2, C3 x1, C1 | about $115-170 with scoring (one turn a round; the two-turn alternative adds about $40-50) |
| 4' | Batch (fuller): HS8 x5, C2 x3, C3 x2, C1 | about $195-285 with scoring |
| 5 | Showcase and results write-up; main figure | free |
| 6 | Held-out test, once an event is chosen | about the batch cost again |

**Decisions:**
1. **Remove all public reactions from the news:** applied in `news_injection.md` (outside events only), which the
   user reviewed on 2026-12-05.
2. **Add political alignment, trust in government, news source and social media use to every persona:** safeguards
   added 2026-12-05 (outside sources, committed before any run, an ablation run). The sources are not fetched yet.
3. **Ground truth sources:** done.
   - YouTube: 9,958 comments.
   - Google Trends: downloaded, background only.
   - Reddit: blocked.
4. **Cast:** decided 2026-12-05: 8 each in Indonesia, Malaysia and Singapore, Brunei 3. **Open:**
   - keep Brunei at 3 or raise it to 8 (section 2.2);
   - the people listed in 2.2, or changes.
5. **Channels and rounds:** agreed 2026-12-05 (section 3.2: alternating news and quiet rounds, national feeds, a
   regional thread, a trending digest).
6. **Dimensions:** agreed 2026-12-06 (section 5): five scored lines, three mapped checklists, pooled by country,
   Brunei as a control.
7. **Budget:** lean or fuller batch. **Open.**
8. **Held-out event:** search for a February 2025-2026 candidate, or plan a live forecast? **Open.**

**Before any run:** no HS8 run without a cost estimate and the user's go-ahead (user, 2026-12-06: "dont start the
run").

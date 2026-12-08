# CLAUDE.md

Working notes for the LLM multi-agent conflict-resolution research in `research_questions/` (a fork of TinyTroupe).
This is the briefing: current state, rules, commands, code map, findings and open work. The full dated history,
with every run and decision, is in **`research_questions/research_log.md`** (the old CLAUDE.md, word for word, as of
2026-11-19); look there for detail behind anything below. `reference folders/handover.md` covers the project before
2026-11-03. Nothing here is evidence about real cultural groups.

## 1. Where things stand (2026-11-27)

**Question (user):** when LLM agents resolve a conflict, does cultural difference change the way they resolve it?
Settings are in Singapore; cultures are plain labels ("Malay", not "Singaporean Malay"). Supervisor: Shaoyang Xu
(SUTD), reporting to a Prof.

**Phases, in order** (`research_questions/all_runs.csv` lists all 362 runs with their settings):

1. **Early development** (S02, S04, S06, S12-S29, late Oct to 5 Nov; `gpt-4o-mini`/`gpt-5-mini`). Runs up to S27 had
   the blank-prompt bug (section 7), so they are not evidence.
2. **Culture-method tests** (S30-S35, 87 runs, mostly `gpt-5-mini`). Culture as persona only (type 1) never surfaced;
   persona plus an unlinked scenario (type 2) surfaced rarely and never shaped a resolution.
3. **Case studies** (S36-S101, 96 runs, Gemini 2.5 Pro, type 3: culture linked to the conflict). 14 built scenarios,
   each with faith variants plus a non-faith control; the key need sits with role D. Done.
4. **Culture-pair agreement scores** on 65 of those transcripts. Done: no culture pair differs reliably.
5. **Majority/minority rooms** (72 runs, scenarios 15 and 7; Shaoyang's request). Done: no culture effect; who gives
   way follows the scenario's structure. Reported to the user, including combined tables and standardised change.
6. **One-of-each rotation rooms** (S125-S161, 37 runs, 2026-11-20): every room has one agent of each culture and the
   need rotates through all four. Done: no culture pair differs (cleanest test; details below under "One-of-each
   rotation rooms").
7. **Haze project** (2026-11-16 on): four-citizen pilots S123 (2026-11-19), then a 13-agent society simulator
   (presets HS1-HS4, three pilots, 2026-11-24/25). **The main focus since the Prof meeting (2026-11-24)**; see "Haze
   society project" below. Batch not yet approved.

**Prof meeting (2026-11-24):** culture conclusion accepted, culture work closed; focus now the haze project. Prof's
feedback: (1) say the backbone and that agents cannot search (checked: Gemini 2.5 Pro via OpenRouter, no tools, no
`:online` or web plugin; agents only THINK/TALK/DONE); (2) report how often each reaction appears across runs, never
judge from one run; (3) per-agent, per-stage variables (anger 1-5, blame target, action proposed); (4) main figure:
per-country curves over the stages, averaged across runs, real events marked; plus a society where some people can
talk to some others and not to everyone. **Goal (user): "make a better simulator that can predict next actions".**

**Haze society project (2026-11-24/25).** Design note `research_questions/haze_society_design.md` (cast, channels,
cutoffs, costs; section 9 sources every government fact). Dated record of every run and decision:
`research_log.md`, section "2026-11-24/25".
- **User decisions:** rolling forecast (real news to a cutoff stage, then everyone incl. governments acts freely;
  compare with the next real steps, over several cutoffs and runs); 2026 is the held-out test, never tune on its later
  stages; no old episodes (2013/2015/2019) as practice; English only; one model (Gemini 2.5 Pro) for every agent;
  generic governments ("the Government of X", no named officials); batch size chosen after the pilot; government
  facts approved, including the flagged Indonesia 2013 "like a child" line and both pipeline-gas lines.
- **Cast (13):** Singapore: Kelvin Tan (parent), Ahmad Faizal (events business), government. Malaysia: Farhana
  (parent), Lim Chee Keong (tour agency), government. Indonesia: Budi Santoso (driver), Dewi Lestari (teacher,
  Pontianak), Sutrisno (oil-palm smallholder), Andreas Wijaya (estate manager, Singapore-listed group), government.
  Brunei: Nur Aqilah (parent), government.
- **Channels:** private Singapore, Malaysia and Indonesia groups; a public regional feed (Sutrisno and Andreas only
  read it); a diplomatic channel for the governments. Governments speak only after the cutoff (before it their
  decisions are in the news); after it only physical facts (air, fires, rain) are delivered.
- **Presets** (`research_questions/society/haze_society.py`; each run's preset hash pinned in tests; later switches
  are left out of the hash while off): HS1 (pilot 1); HS2 = dated rounds, governments first in the feed, sourced
  pre-2026 government facts; HS3 = HS2 with governments monitoring their national groups silently
  (`hidden_readers`); **HS4 = HS3 plus a line in each turn cue saying whether the channel is public or private
  (mechanical fix 2026-11-25, not yet run). HS4 is the candidate frozen design.**
- **Runs** (all read in full, thoughts included; one run each, so describe, do not count): pilot 1, HS1,
  `outputs/society-hs1-pilot1` (cutoff 3 + 4 free rounds, $4.14); HS2 history pilot `outputs/society-hs2-history4`
  (stages 1-4, no free play, $2.73); HS3 test `outputs/society-hs3-pilot1` (cutoff 3 + 4 free rounds, $4.16).
  Coding $0.18-0.24 each (`outputs/haze-coding-v3-*`). About $0.023 per agent turn; 15 turns a round before the
  cutoff, 23 after.
- **What they show:** mechanics work (no leaks; news recalled at the cutoff). Before the "oxygen" remark:
  cross-border sympathy, no blame of Indonesia from outside, Indonesians defensive at the Greenpeace list. At the
  remark (HS2): anger across borders, all 7 feed citizens backed a boycott (Indonesians too), Indonesians turned on
  their own government, then "this isn't about countries" solidarity; the real boycott was national (Indonesian
  brands), the simulated one hit "companies on the list"; no Indonesian apology, no nationalist pushback.
  Governments: identical cooperative PR voices in HS1; in HS3 a little difference (Indonesia's El Nino framing and
  joint-firefighting offer; Singapore pushing enforcement in public; Indonesia privately calling it a "sensitive
  issue"), but every diplomatic proposal was agreed unanimously, the added facts were never used, and talk drifted to
  relief for citizens. Business owners "finished" by late September; Sutrisno often silent.
- **Tuning stopped (2026-11-25, my recommendation; the user asked only for the mechanical fix):** cutoff-3 pilots
  with 4 free rounds reach 18 Oct and get stage 5's physical facts, so they overlap the first test window; more
  behavioural tuning would partly use test data. The remaining gaps (unanimous governments, relief drift, no national
  hostility) are to be measured as failure modes.
- **Earlier plan, superseded by the test below:** batch on HS4 with 2 cutoffs (after stage 4, 13 Oct; after
  stage 6, 21 Oct). Forking (2-3 history runs per cutoff, forecasts started from `<run>-cutoff.json`): about $35 for
  5 forecasts each, about $65 for 10 each; without forking about $55 for 5 each. Then stage coding and the main
  figure. A forecast coder (each real next step yes / partly / no, with a quote) is still to build.
- **First prediction test (2026-11-26, $10.60; design note section 12):** cutoff after stage 4, targets re-researched
  and fixed in `tools/haze_forecast_coder.py` (rubric v2; 9 government + 2 public targets, 14-23 Oct). Baseline (10
  direct forecasts, `tools/haze_baseline_forecast.py`): 2.1 clear hits + 2.1 partly, 9.2 false alarms per forecast.
  Society HS4 (R01 + 2 forks, `outputs/society-hs4-c4-test1`): 0.7 clear hits + 2.0 partly, 5.3 false alarms.
  **No-go by the agreed rule; no batch.** Society governments stay vague (statements, meetings, relief); neither
  method predicted Indonesia's escalation (rebuke, energy threat). Public/private slip persists in HS4. Cutoff 4 is
  now seen; cutoff 6 is still an unseen test. Next step not chosen.
- **Reframed (user, 2026-11-26): map where the simulator can and cannot predict** ("it's ok if we dont predict
  everything"). `research_questions/haze_capability_map.md` (hand tags, CAMEO-style: cooperation/conflict x
  said/done, enforcement threatened/done, domestic; actor; specificity; script `tools/haze_capability_tags.py`).
  Cutoff-4 patterns: society 0 specific enforcement acts per forecast (baseline 3.2); society between-country moves
  4.0 cooperation vs 1.3 conflict (baseline 3.6 vs 4.1; real 2 vs 4); baseline puts conflict on Malaysia's government
  (summons in 9 of 10; really restrained), neither predicts Indonesia-initiated conflict; society citizens act less
  (1.3 public actions vs 3.8). Hypotheses H1-H6 fixed for the unseen cutoff after 21 Oct; its real events drafted and
  tagged (some marked "recheck"); rules not yet written; no run without the user's go-ahead.
- **Per-stage similarity approach (user, 2026-11-26):** after each news injection, compare agents' reactions with
  real reactions using structured fields scored by an external LLM. 12 dimensions agreed (emotion, blame, stance
  between publics, public actions, demands, diversity of views, government cooperation, conflict, specificity,
  division within a country, triggers, framing) plus 5 simulator properties (stability, invention, parroting,
  recall, setup effect). Coverage check done: `research_questions/haze_ground_truth_coverage.md` (all 12 survive;
  public dimensions scoreable only for the Malaysian and Indonesian publics; stages 3-5 and 8 richest; readable:
  The Star, Malaysiakini, Mothership, asianews.network; blocked: Jakarta Post, Malay Mail, Straits Times, CNA, SCMP;
  use ANN/Star reprints; no scraping without the user's decision).
- **Real public reactions classified for stages 1-4 (2026-11-26, for the user's review):**
  `research_questions/haze_ground_truth_stages1_4.csv` (30 reactions; quote, source, read status) and `.md`
  (summary by stage and dimension); script `tools/build_haze_ground_truth.py`. Assigned by triggering news stage;
  public side only (governments silent before the cutoff); actor type tagged (ordinary people, NGO, commentator,
  politician). Malaysian public: mockery, apology demands, boycott of Indonesian products at stage 4. Indonesian
  public: apologies, blame of own government, class action, protests. Singaporean public thin; Brunei none. Found:
  forecast target G1 is ambiguous (Indonesia approved help ~15 Oct, said 19 Oct it needed none, took none up).
  Government moves for windows W1-W4 (by date window, 19 rows, 11 later in injected news) in
  `haze_ground_truth_government_w1_4.csv`; later-stage file `haze_ground_truth_later.csv` started. **User keeps
  manually saved articles in `news_source/`** (first: `independentsg.md`, Abdul Khalik's 3 Nov op-ed via The
  Independent SG); use that folder for articles blocked to automated reading.
- **Option B and the full-timeline run (user, 2026-11-26: "option B, then start building the stages, if all seem good
  then do one e2e run with evaluation"):** preset **HS5** = HS4 with each update split: the four governments'
  statements become 23 scripted, dated posts by the government agents in the public feed (real words only, from the
  sourced timeline); the rest stays as news. `Stage.posts`; engine `post_scripted`, events of type POST; posts kept in
  personas (`government_statements_so_far`); left out of the hash when empty (HS1-HS4 hashes pinned; 239 tests pass).
  Full timeline = cutoff 8, 16 rounds, governments never generate. Ground truth extended to stages 5-8
  (`haze_ground_truth_later.csv`; 54 public reactions over 8 stages; gaps MY 2/5/7, ID 8, SG 1/6/8). Similarity
  judge `tools/haze_similarity_judge.py` (rubric `haze-similarity-v1`, Sonnet 5.5; per stage x country: 7 public
  dimensions match/partly/mismatch/no_data + overall 0-10; wrong-stage control, judge blind to it). Run launched:
  `outputs/society-hs5-e2e1`: **$5.35, 240 calls, read in full; evaluation about $1.85 (incl. a judge pass that
  crashed on malformed JSON and was discarded; retry added); total about $7.20.** Results (design note section 13):
  judge passes agree 88%; matched stages 3.65/10 vs wrong-stage control 2.69, higher in 12 of 17 pairs (sign test
  p = 0.08, one run); best: emotion and framing (0.58 vs 0.39), worst: demands (0.20 = control) and Indonesian public
  actions (0.08: protests, class action never appear). Anger peaks at stage 4 in every country. Reproduces how people
  feel and frame big moments; not what they did or demanded. No further runs without the user's go-ahead.
- **HS6 built 2026-11-26 (user: "worth seeing what they say to each other"), not run:** HS5 plus the four governments
  taking turns in the private diplomatic channel every round (switch `governments_private_talk`; citizens never see it;
  public words stay scripted); each government is told its own scripted posts (`post_scripted(..., tell_source=True)`).
  19 turns a round, 304 calls for the full timeline. HS5 hash pinned; 242 tests pass. Citizens' inputs equal HS5's, so
  an HS6 run doubles as a second reproduction replicate. **Evaluation gap (user noticed):** the judge scored 7 of the 12
  agreed dimensions; not yet scored: government cooperation, conflict, specificity (no generated government text in
  HS5), division within a country, triggers; and none of the 5 simulator properties.
- **Before the HS6 run (2026-11-26, user: "let government talk but the factual news of what government say should still
  be injected. then see if theres any more improvements then run 1 run only and score it"):** judge **v2**
  (`haze-similarity-v2`: + triggers, + division within a country; `--government` mode scores each government's
  private diplomatic talk at stage k against its real moves in windows k and k+1 not yet posted, with a wrong-window
  control; v1 and v2 not pooled, so HS5 needs v2 rescoring to compare). Government ground truth extended to W1-W7
  (`haze_ground_truth_government.csv`, 42 moves; the older `_w1_4` file is superseded). `tools/haze_properties.py`
  (free): HS5 echo 24% of citizen lines, parroting 2%, recall 4 of 143 codes (none leaked: the one "2015" is Kelvin's
  biography). HS5 rescored on v2 ($0.97, `haze-similarity-v2-hs5-e2e1-a/-b`): matched 3.53 vs control 2.60, 9 higher,
  3 lower, 5 tied (p = 0.15).
- **HS6 run and scores (2026-11-26, `outputs/society-hs6-e2e1`, read in full; run $6.83, scoring $2.34; with the HS5
  rescore $10.14).** Design note section 14. Public v2 (`haze-similarity-v2-hs6-e2e1-a/-b`, passes agree 85%): matched
  3.24 vs control 2.58, 10 higher, 5 lower, 2 tied (p = 0.30); triggers 0.46 vs 0.14, emotion 0.50, framing 0.45,
  demands 0.16 vs 0.12, Indonesian actions 0.00. Government mode (passes agree 90%; Brunei has no ground truth): matched
  3.33 vs control 2.69, 11 higher, 6 lower, 4 tied (p = 0.33); tone 0.67, anticipation 0.30, specificity 0.30 (= control).
  Governments: unanimous until 21 Oct, inventing a joint statement; then Indonesia blocked it over Singapore's "unilateral"
  legal notices and "extraterritorial" law (first generated Indonesian pushback, same direction as the real rebuke, but
  after the Prabowo/Lutfi news; never a concrete measure). Misses: Indonesia accepted help on 11 Sep (really no reply
  until 15 Oct); Singapore's C-130 cloud seeding / SCDF / satellite package looks recalled from 2015 (not in its persona).
  Citizens (same inputs as HS5, so a replicate): anger curves by country x stage correlate 0.77 with HS5 (mean gap 0.39);
  no boycott backed (HS5: 3 codes); echo 23%, parroting 0%; the only year recalled is Kelvin's biographical 2015. Both
  business owners closed their businesses twice (continuity error).
- **HS6 replicates (2026-11-26, user: "ok run the 2 runs"; `outputs/society-hs6-e2e2`, `-e2e3`, both read in full; $9.01 +
  $8.79 incl. scoring = $17.80, estimate $18.40).** Design note section 15; tables now from
  `tools/haze_hs6_compare.py`. Public matched vs control: run 1 3.24 vs 2.59 (p = 0.30), run 2 3.50 vs 2.32 (12/2/3, p = 0.01), run
  3 3.65 vs 2.32 (11/1/5, p = 0.01); pairs averaged over 3 runs: 13 of 17 higher (p = 0.049). Government: 3.33/3.62/3.26
  vs 2.69/2.75/2.90; averaged pairs 13 higher, 5 lower, 3 tied (p = 0.10). Dimensions stable across runs (matched range
  within 0.15): triggers 0.50, emotion 0.52, framing 0.52, stance 0.37, demands 0.16 (= control), Indonesian actions 0.08;
  government tone 0.64, anticipation 0.38 (control 0.27), specificity 0.38 (control 0.39). Anger curves correlate 0.46-0.77
  between runs (HS5 as a fourth); peak at stage 3 or 4 everywhere. Out of 3: Indonesia privately disowns "oxygen" 3;
  Singapore and Malaysia promise to investigate their own listed firms 3 (real Malaysia: none involved); invented process
  (meetings, contact points, working groups) 3; Indonesia pushes back on Singapore's notices 2 (run 2 from 16 Oct, two
  tracks + sovereignty; run 3 never, even after the gas cut); Indonesia accepts help early 2; joint statement 1; gas cut
  raised by any government 0; concrete Indonesian measure 0. Citizens: boycott backed 0 (Indonesians reject it in all 3),
  Indonesians distance from own government at "oxygen" 3, explicit Indonesian apology 1 (run 3), gas cut noticed 3,
  "not our fault" apology mocked 2, protests or class action 0. Run 2: citizens demanded relief from their governments
  (17 codes) and governments answered "to public regional feed" from the diplomatic channel (8 lines, never delivered;
  public/private slip). Inventions: Indonesia named "Mr. Hassan Wirajuda" (run 3); Malaysian relief package and Brunei
  N95 handout (run 2, invisible to citizens). No leak: the only years recalled are from news or biography. No further
  runs without the user's go-ahead.
- **HS6 runs 4 and 5 (2026-11-27, user: "run 2 more, then update the values"; `outputs/society-hs6-e2e4`, `-e2e5`, both
  read in full; $8.55 + $9.01 incl. scoring = $17.56).** Design note section 16. Five runs: public 3.54 vs control 2.46
  (13 of 17 pairs, p = 0.049); government 3.33 vs 2.68 (15 of 21, p = 0.078). Summary
  `research_questions/haze_hs6_results_summary.md` is now written entirely in **seven simple dimensions** (user,
  2026-11-27), each the equal-weight average of the judge v2 dimensions it covers, set after seeing results, no new judge
  calls: people Feel (emotion, triggers) 0.52, Blame (blame, framing, division) 0.38, Others (stance) 0.37, Act (actions,
  demands) 0.20; governments Tone 0.64, Foresight (anticipation) 0.38, Moves (specificity + hand-scored cooperation and
  conflict) 0.25. Hand scores per run: cooperation 0,1,0,0,0; conflict 0.5,0.5,0,0,0. Diversity of views (0.32) is
  reported as a simulator property (echo 18-25%). Wrong-stage check: Feel 0.25, Blame 0.28, Others 0.18, Act 0.14; Tone
  0.56, Foresight 0.25, Moves (specificity only) 0.39. Appendix B keeps the 12 original judge scores. Conclusions given
  to the user: closest on feeling and framing, weakest on action and conflict (people Act, government Moves); tone is
  high but generic; Indonesia takes help early (4 of 5) and pushes back only in words (2 of 5), never the gas cut. Rebuild
  the summary with `python research_questions/tools/haze_hs6_summary.py --runs e2e1 ... e2e5` (reads the judge CSVs and
  `research_questions/haze_hs6_hand_scores.json`, hand scores and echo per run; checked to reproduce the file exactly);
  `tools/haze_hs6_compare.py [--anger]` prints the per-run comparison, sign tests, anger curves and action codes. When
  adding runs, add their hand scores and echo to the JSON and recheck the quotes and comparison texts in the script. Run 5: first HS6 boycott (all
  six feed speakers, Indonesians included, withdrawn a week later over workers' jobs) and Malaysia's government openly
  rebuking Indonesia (real Malaysia was restrained); run 4 fully unanimous. Pending offers: judge v3 scoring the seven
  dimensions directly (about $3-4 for five runs), a no-interaction control, more runs.
- **News research and ground truth v2 (2026-11-28/29; user: research articles for a more realistic society with new
  agents and roles):** another LLM wrote 33 notes in `research_news_sources/` (summaries, links; untracked). I fetched
  every link once with plain requests (no paywall bypass) into `research_news_sources/_fulltext/` (gitignored, copyrighted
  text; `index.csv` gives each link's result: 112 usable, 7 Jakarta Post teasers, 19 blocked or empty, 2 added later)
  and read all texts in full. Notes updated (access fields, corrections, "Checked against the full texts" sections;
  backup only in the scratchpad), timeline/overview/README extended, combined file rebuilt. Corrections: Malaysian march
  to Parliament 7 Oct (not Nov); Singapore PSI passed 200 on 14 Oct (peak not 9 Oct); China-embassy protest unverified.
  **Ground truth v2:** `research_questions/haze_ground_truth_v2_public.csv` (123 rows = 54 v1 + 69 new) and
  `_v2_government.csv` (101 = 42 v1 + 59 new, first Brunei rows), built by `tools/build_haze_ground_truth_v2.py`,
  summary `haze_ground_truth_v2.md`; codes match the stage coder plus a hand-coded `anger_1to5` (post hoc). v1 files
  untouched (judge v2 uses them); using v2 needs a new judge version and rescoring all runs, reported as post hoc. New
  real moves found: Indonesian police chief suspecting neighbours (19 Oct), electricity sales questioned (26 Oct), LNG
  re-export claim (29 Oct), pilgrims advised not to transit Singapore (by 3 Nov), Malaysia blaming farmers (21 Oct) and
  citing "slight strain" with Singapore [corrected 2026-12-05: the remark, on 5 Nov, was that Singapore's legal action affected Singapore-Indonesia relations; "farmers" was likely 13 Oct, not 21 Oct; see news_injection.md section 6]; public: SG petition (PM.Haze), MY MPs on compensation and a formal complaint,
  ID lawsuits and mutual aid. The notes still miss the Malaysian boycott (in v1 rows).
- **HS7 / HS7A built 2026-11-29, not run (user: "ok build it"; design note section 17):** 24 agents, six roles per
  country (parent, business owner, civil society, political voice, online voice, government), balanced regardless of
  ground truth; Andreas dropped; Brunei group added; memory window 80; per-round minimum (reminder after an earlier
  silent turn, one retry); HS7A adds free-form ACT (no list of types; one per turn; government acts become news next
  round), via TinyTroupe's faculty hook so the template file is untouched. Scoring: coder `--rubric v4` (DOES lines),
  judge `--version v3` (every output labelled said/thought/did, ground truth v2, + cooperation/conflict dims, Brunei
  government), plus judge v2 for comparability. HS1-HS6 hashes unchanged, 246 tests pass. Pilot plan: one run each of
  HS7 and HS7A, full timeline, about $22-24 each with scoring ($45-50 total); awaiting the user's go-ahead.
- **HS7A pilot run 2026-11-29 (`outputs/society-hs7a-pilot1`, read in full; $19.83 run + $6.96 scoring = $26.79, estimate
  $22-24; design note section 18):** 9 acts only (most action told in talk); per-round minimum: 13 retries, all still
  silent. Judge v3 people 4.27 vs control 3.48 (p = 0.096), governments 4.10 vs 3.88 (p = 0.48). Judge v2 vs HS6: people
  4.32 vs 3.26 (HS6 3.54 vs 2.46), Act 0.41 (0.20) but control rose too, so the real-minus-control gap is unchanged;
  governments lost their stage advantage (3.74 vs 3.64). Report tool `tools/haze_judge_report.py --passes <a> <b> ...`
  (overall, by country, by news stage, each country by news stage, stage x country; refuses to mix judge versions;
  reproduces HS6 published values). HS7A full reports: `report_by_stage_country.md` in each `-a` judge folder.
  HS7 (no acts) not run. **Brunei people (2026-11-30):** no Bruneian public reaction exists in English or Malay
  sources (12 searches, 8 pages read; only agency notices, schools, a stargazers' post), so, at the user's request,
  judge mode `--version v3 --brunei-pooled` (version `haze-similarity-v3-bn-pooled`, never pooled with country scores)
  scores Brunei's citizens against the pooled MY/ID/SG public rows of the same stage. It measures how far simulated
  Bruneians react like the region's publics, not real Bruneians; the user labels it as a control. HS7A
  (`outputs/haze-similarity-v3bn-hs7a-pilot1-a/-b`, $0.82, passes agree 78%, report in `-a/report.md`): overall 3.69 vs
  wrong stage 2.88 (6 higher, 0 lower, 2 tied of 8, p = 0.031); Feel 0.52, Blame 0.52, Others 0.28, Act 0.34; peak
  stage 4 (6.0), low stages 7-8 (2.0: Bruneians calm and grateful while the region's publics were hostile).
  **HS7A summary for the user:** `research_questions/haze_hs7a_results_summary.md` (2026-11-30, hand-written from the
  judge v3 and Brunei-pooled reports): people and government dimensions in one table, no overall 0-10 rows, real-stage
  values only, columns by round pair (R1-2 ... R15-16), Simulated / Real / How they compare for overall and by
  country (quotes checked against the transcript), appendix of what was injected each round.
- **HS7A runs 2 and 3 (2026-11-30/12-01, user: "ok run 2 more"; `outputs/society-hs7a-e2e2`, `-e2e3`, both read in full;
  runs $20.31 + $21.29, scoring $7.70 + $8.28, batch $57.58 vs estimate ~$55; design note section 19).** Both crashed once
  on an engine bug (two government acts in one round shared the persona key `round N`); fixed in `society/engine.py`
  (second act gets `round N (2)`, earlier prompts unchanged) and both resumed from their checkpoints. Coder now retries
  malformed JSON (run 3 pass b redone as `haze-coding-v4-hs7a-e2e3-b2`). Three-run judge v3: people 3.74 vs wrong stage
  3.36 (p = 0.26; the pilot was the best run), governments 3.97 vs 3.38 (p = 0.013), Brunei-pooled 3.29 vs 2.79
  (p = 0.070). Every run: "oxygen" anger everywhere, Indonesians disown the official, Indonesia's government pushes back
  in words only, accepts help before 15 Oct. Never: boycott of Indonesian products, protest, Indonesian citizen
  apology, Indonesian hostile measure. Varies: boycott 2/3, petition 1/3, class action 1/3 (run 3), a government raises
  the gas cut 1/3, invented relief packages 2/3 (run 3: 27 acts, mostly a relief chain). Summary file
  `haze_hs7a_results_summary.md` now holds three-run averages, a run-by-run table and a "how often" section (pilot-only
  version in git 8a7d3c7). Run 3 pass b's crash left an empty folder `haze-coding-v4-hs7a-e2e3-b` (kept). 246 tests pass.
- **Feedback after the latest discussion (user, 2026-12-04; nothing built yet):** (1) dimensions must be specific and
  readable at a glance (split "feel" into anger etc.); not every dimension needs a similarity score; "act" can be a
  one-to-one check of whether each real event happened in the simulation; (2) re-examine the ground truth: news may
  quote selectively, so find other sources; (3) remove the government agents; (4) the haze work is not yet convincing.
  Order now: is the framework good enough (enough agents and backgrounds once governments go), then what the simulator
  can show, then results and whether it predicts. Reddit is blocked to me (403 on JSON, empty HTML, web search and
  fetch refuse reddit.com; tested 2026-12-04); options: the user saves threads as `.json` by a fixed rule, or the
  official API with the user's app key. **Plan drafted 2026-12-05 (user asked for a critical review and a full plan):
  `research_questions/haze_plan_hs8.md`** (critique with evidence; HS8: 27 citizens, no governments, political
  alignment/trust/news source/social-media use as persona facts, national feeds + regional thread on news rounds +
  "trending elsewhere" digest; news holds outside events only, so the MP's boycott call, "banana republic" and Lutfi
  are removed; ground truth v3 by evidence layer: event register, YouTube comments coded with the same coder as the
  simulation, Google Trends, polls, news for illustration; dimensions = event checklist with false alarms + side-by-side
  levels, no similarity score; controls: single LLM, isolated agents, counterfactual; 2026 is a development set,
  held-out test needs a frozen design). Seven decisions open for the user; nothing built or run. Decided 2026-12-05: 8 citizens each in ID, MY, SG and Brunei 3
(the company spokesperson was dropped because company words are news inputs, and a young online Singaporean was added).
Plan amended: safeguards on the persona facts (sources from outside the haze record, committed before any run,
an ablation run without them), borderline inputs, and conditions on levels (they need layer B; compare shapes first). Timeline check (plan 3.1a): stage dates hold, but
fixes are needed: PSI first unhealthy on 4 Sep (not 3 Sep); the 20-entity list came from Greenpeace Indonesia and
Pantau Gambut, dated 5 Oct; Prabowo's 21 Oct "insult ... we will expose their companies" was softened in every HS5-HS7A
run to "indications that foreign companies were involved"; about 25 government moves were never injected; split stage 8
(about 30 Oct and 16 Nov). Proposed, not built. Rounds revised (plan 3.2): 18 dated rounds, news by date every round (everything since the last round), one turn a round in which each agent chooses national feed, regional thread or silence, trending digest, no per-round minimum; about $17-24 a run (two-turn alternative $29-39). Then revised (user agreed): alternating rounds kept (9 news rounds 4 Sep, 18 Sep, 9 Oct, 11 Oct, 16 Oct, 21 Oct, 26 Oct, 30 Oct, 16 Nov, each followed by a quiet round dated the next day); government words go in as news. **`research_questions/news_injection.md`** holds the exact bulletins, word for word, with source IDs, every item checked against the fetched texts (2026-12-05). Unverifiable items removed, including several injected in HS5-HS7A: Japan's helicopters, Vietnam, Malaysia's offer details, "no reply" (11 Oct), "Indonesia accepts help 15 Oct", Jakarta, Timor-Leste schools, PSI 229 (really 226), "8 per cent", "Smoke can cross borders, so can money", "ended measures 7 Nov". Decided (user, 2026-12-05): everyone gets every item; single-source items kept and attributed; NGO research reports kept as news; no cuts before the pilot. parlimen.gov.my unreachable from here (TCP timeouts), so the dates were settled from NST, The Vibes, The Star and CodeBlue instead. Gemini 3.1 Pro
  knowledge cutoff: January 2025 (Gemini API docs).
- **Ground truth v3 collection (2026-12-05; `research_questions/haze_ground_truth_v3_collection.md`, rules fixed before
  data):**
  - **YouTube:**
    - Key in `.env` as `YOUTUBE_API_KEY`; scripts `tools/haze_youtube_feasibility.py` and
      `tools/haze_youtube_collect.py`.
    - Small test (W2, Malaysia and Indonesia) passed: 67 and 74 of 100 comments carried a coded dimension.
    - Collected 9,124 comments (SG 2,754, MY 1,933, ID 4,437; 5 videos per country per window) into
      `research_news_sources/youtube/` (gitignored).
    - Raw comments must be deleted or refreshed by 4 Jan 2027 (policy III.E.4.d).
    - III.E.4.h ("derived data or metrics") may forbid LLM coding. **User accepted the risk (2026-12-05).** Code
      before 4 Jan 2027, then delete the raw text. Singapore W2 check also passed (73 of 100). Nothing coded.
  - **Reddit:** JSON blocked in the user's browser ("blocked by network security"); fallbacks are in the file.
  - **Google Trends:** downloaded by the user 2026-12-05 into `research_news_sources/trends/` (renamed to
    `trends_SG/MY/ID/BN/region_haze.csv`; peaks and problems in the collection file). Peaks: Brunei 1 Sep, Singapore
    14 Oct, Malaysia 8-15 Oct. The ID and MY haze terms are squashed by unrelated country-name spikes, so they need
    separate downloads.
  - **Top-up by round (2026-12-06):**
    - Each comment is placed by its posting date into one of the 9 simulated news rounds.
    - 834 comments from 50 videos were added (`relevance_topup.csv`, `comments/topup_*.jsonl`; the
      `round-counts`/`topup-*` steps in `haze_youtube_collect.py`), giving **9,958 comments** in all.
    - Cells still under 200 (hollow markers): SG R1, SG R5, MY R1, MY R11, MY R13, MY R15.
  - **Dimensions (user, 2026-12-06; written into `haze_plan_hs8.md` sections 5 and 6, plan updated the same day):**
    - Scored 1-5: anger, worry, relief, hostility, supportiveness. Hostility and supportiveness are scored towards a
      named country. Plotted as the share of posts scoring 3 or more.
    - Mapped one-to-one: what people did, what they demanded, who they blamed.
    - The real line comes from YouTube comments, using the same blind labeller as the simulation; news is used only for
      events.
    - Brunei is plotted as "control, simulated only" against the pooled MY/SG/ID real line. Its expectations are fixed
      before any run: worry and relief follow Brunei's own air (worst 31 Aug-5 Sep); anger and hostility stay low.
    - Pooled by country: each comment and each post counts once; role breakdowns are showcase only.
    - Disagreement within a country was dropped, because there is no real evidence of it.
    - Blame and demand are tagged on every post and comment; a category is "present" above a share threshold
      (proposed 5%), fixed after the labeller test.
    - The labeller must be final before 4 Jan 2027 (the raw comments are then deleted); it is tested with a hand
      check of 50 or more comments and a length check.
    - Still open: Brunei 3 or 8 agents, budget, held-out event, persona-fact sources. **No HS8 run without the user's
      go-ahead.**
  - **Labeller (2026-12-06):** rubric `haze-label-v1` and its pass criteria are in
    `research_questions/haze_labeller_rubric.md` (the prompt is read from that file); the script is
    `tools/haze_labeller.py` (`sample` / `label` / `report`).
    - Test: 300 real comments plus 150 HS7A posts, two passes each of Sonnet 5.5 and Haiku 5.5, and my hand labels on
      50 comments made before any model output. Folder `research_news_sources/youtube/label-test1/` (gitignored).
      Cost $3.04.
    - Both models pass every fixed criterion. Pass kappas are 0.82-0.97; agreement with the hand labels is 90-100%.
    - The length check flags longer simulated posts as angrier (11% against 37%); real comments show no length effect.
    - Haiku marks fewer comments hostile than Sonnet (16% against 22%).
    - About half the real comments are relevant once the country filter is applied.
    - Full labelling, measured: Sonnet about $32 a pass, Haiku about $1.90 a pass.
    - **Full labelling done (2026-12-06, user: Haiku, one pass):** 9,957 comments, no failed batch, $2.04
      (`research_news_sources/youtube/label-full-v1/`). Relevant after the country filter: SG 1,941, MY 1,008,
      ID 1,946.
  - **HS8 built (2026-12-06, user: "ok start building hs8"; not run).**
    - Presets `HS8` and `HS8-nofacts` (the ablation) in `society/haze_society.py`.
    - Cast: 27 citizens (8 ID, 8 MY, 8 SG, 3 BN, the user's decision), no governments. Existing agents keep their
      facts; only the line about where they post changes. Ten new personas.
    - Dewi Lestari was replaced by Maria Simanjuntak, a Jakarta environmental NGO campaigner (user: keep 8). The
      coverage check (plan 2.3) had found Indonesian NGOs the one real gap: 14 of 52 Indonesian rows.
    - Three background facts per agent: vote, news sources and social-media use. Sources and the allocation rule
      (real shares, then a seeded draw) are in `haze_hs8_persona_facts.md`, a draft for the user's review.
    - The user said 2026-12-06 that the facts must not skew output. So satisfaction with the government was dropped,
      the "rarely post" lines were softened, and a note says the facts describe life before August 2026 and do not
      say what the agent thinks now.
    - Scoring rules drafted in `haze_hs8_scoring_rules.md`: yes / partly / no definitions for the 12 real events,
      the false-alarm rule, and the present threshold.
      - From the real labels, 5% marks 36% of cells present and 10% marks 15%.
      - **Fixed by the user 2026-12-06:** 10%, with at least 2 simulated posts; 5% reported as a sensitivity check.
      - The event definitions were fixed 2026-12-06 as committed in a584d45. A later change needs a new version and
        a re-score of every run, reported as post hoc.
    - News is read word for word from `news_injection.md` section 3; 9 news rounds, each followed by a quiet round
      dated the next day.
    - Each round every agent has one turn and chooses where to write: TALK for its national feed, TALK_REGIONAL for
      the regional thread, or nothing. It may also ACT. A second place in the same turn is recorded but not delivered.
    - A digest shows the 2 most-replied posts of the previous round in each other country's feed. A reply is a later
      post in that feed by someone else that targets or names the author.
    - No per-round minimum; memory window 80.
    - Engine switches `choose_channel`, `trending_per_country` and `quiet_round_next_day`, and the agent field
      `background`. All are left out of the hash when off, so HS1-HS7A hashes are unchanged; HS6, HS7 and HS7A are
      now pinned too.
    - Run with `--preset HS8 --cutoff-stage 9 --free-rounds 0` (18 rounds, 486 calls).
  - **HS8 pilot (2026-12-06, user: "lets start the first run"; `outputs/society-hs8-pilot1`, Gemini 3.1 Pro, commit
    a584d45; read in full, thoughts at R7/R11/R13/R17):** $28.37 run (estimate revised mid-run to $24-30) + $0.58
    scoring. Scoring tool `tools/haze_hs8_score.py` (`items` / `label` / `events` / `report`; event coder
    `haze-hs8-events-v1`, prompt written before the output was seen except rounds 1-2); scores and my hand check in
    `outputs/hs8-score-pilot1/` (`report.md`, `check.md`). 392 posts, 26 acts, 0 undelivered, 76 of 486 turns
    silent, echo 19%. Checklist: yes 4 (MY4 MP law call R2 early; ID3 Rina's compensation claims R3 on time; SG1
    collecting CC masks R9, borderline; SG2 campaign-group evidence package R6 early, borderline), partly 2 (MY2,
    SG3), no 6 (boycott, MY protest, apology mockery, ID apology, ID protests, ID mutual aid); coder passes agree on
    all 12. False alarms: 4 kinds, mainly a cross-border NGO evidence dossier (maps + medical records to MPs in three
    countries) that became the run's storyline. Hostility towards Indonesia almost nil (1 post; real 4-36%); nobody
    blamed the Indonesian government (real present in 8 of 9 SG windows, 7 of 9 MY); blame went to companies (many
    false-alarm cells); worry higher and anger lower than real. Prabowo's threats, gas cut and pilgrim warning called
    "noise" or ignored. **Nobody posted in the Indonesia feed in any round** (all Indonesian talk in the regional
    thread; Maria opened R1 there and the rest followed). Brunei fits its fixed expectations (worry early, relief at
    rain R11/R17, no hostility) and went silent R13-R16.
  - **HS8 runs 2 and 3 (2026-12-06, user: "ok run the 2 runs"; `outputs/society-hs8-e2e2`, `-e2e3`, run in parallel,
    no errors; both read in full, thoughts at R7/R11/R13/R17).**
    - Cost: $28.59 + $28.90 for the runs, $0.63 + $0.59 for scoring; $87.66 for all three runs.
    - Scores are per run in `outputs/hs8-score-e2e2`, `-e2e3`, each with a `check.md`. All runs are named R01, so
      never combine score folders.
    - Three-run tables: `tools/haze_hs8_runs_table.py --scores ... --out hs8-summary-3runs` (checked to reproduce
      the pilot). Summary `haze_hs8_results_summary.md` now covers 3 runs.
    - Charts (user, 2026-12-06): `tools/haze_hs8_plots.py --scores ... --out research_questions/figures/hs8`
      (refuses an existing folder) draws simulated vs real lines per dimension (pooled, then SG/MY/ID/BN), blame
      grids per country (real vs runs with it, by round) and the 12-event grid. They are embedded in the summary's
      "Charts" section. The real side needs the gitignored label folder. `--data-only` writes the values as CSV
      instead (`figures/hs8_data/`: lines, blamed, did; run1 = pilot; `AVG` rows = plain mean of SG, MY, ID, `POOL` = posts pooled).
    - Pooled anger 20% (13/29/17) vs real 42%; worry 28% vs 8%; hostility 0% (4 posts in all) vs 14%.
    - Checklist, yes/partly/no: pilot 4/2/6, run 2 3/5/4, run 3 5/1/6.
      - Every run: MY4 MP law call (early), SG2 campaign (early), SG1 masks (borderline), "oxygen" criticised and
        never mocked.
      - No run: boycott of Indonesian products, a protest, an Indonesian apology, a measure against Indonesia.
    - Nobody blames the Indonesian government (0 rounds, 3 runs); simulated Malaysians blame their own government.
    - The Indonesia feed is empty in all 3 runs. The Malaysia feed holds 8 posts in runs 1-2 and 50 in run 3.
    - False alarms 4/5/2. Storylines: dossier (pilot), "emergency relief cash" campaign (run 2), safe rooms (run 3,
      real only in Indonesia).
    - Run 2: Fajar (ID online voice) backs the gas cut and calls Malaysia hypocritical; his thoughts call it
      engagement strategy. This is the only nationalist citizen line so far.
    - My marks differ from the coder in two places, flagged in the check files with the coder's marks kept: run 2 SG3
      (borderline partly by the pilot's standard) and run 3 MY1 (borderline partly).
    - Labeller scale (user asked): 1 = none on every 1-5 dimension, never 0. Mean levels start at 1.0. % = share of
      relevant posts scoring 3+, so a post with no anger counts towards the total but not the share. Irrelevant
      posts are left out.
    - **Status:** results reported to the user 2026-12-06; next step not chosen; no further HS8 runs without the
      user's go-ahead.
    - **On another device:**
      - The real side of every HS8 table needs `research_news_sources/youtube/label-full-v1/` (gitignored; raw
        comments, delete by 4 Jan 2027). Without it, `haze_hs8_score.py report` and `haze_hs8_runs_table.py` cannot
        run. The finished tables (`outputs/hs8-summary-3runs/tables.md`, each `report.md`) are plain files and can be
        read anywhere.
      - **The comments stay gitignored and are copied by hand (decided 2026-12-08).** The user asked to track them,
        but the fork `dgxy2002/TinyTroupe` is public and GitHub cannot make a fork private. Pushing would publish
        commenters' text and `author_channel_id` (personal data; YouTube API terms limit sharing). A later history
        rewrite would not remove copies in clones, forks, the fork network's shared storage or public archives.
        The rule was removed, then restored the same day; nothing was committed. Options offered, not chosen:
        a new private (non-fork) repo, or a stripped copy (labels, dates, IDs; no text or channel ID) in the fork.
      - Copy by hand over a private route (USB or private cloud folder, not a shared link), keeping the same paths:
        `research_news_sources/youtube/` (12 MB, essential: raw comments, `label-full-v1/` labels, candidate and
        relevance files); `.env` (keys; own machines only); `research_news_sources/_fulltext/` (35 MB, useful,
        copyrighted, not needed for the tables); `research_questions/outputs/*/checkpoints/` (162 MB, optional, only
        to resume or fork a run). Skip the `.log` files, `test-report.html`, `test-results.xml`,
        `tinytroupe.*.log`; `research_news_sources/reddit/` is empty. The 4 Jan 2027 deletion (or refresh through the
        API) applies to every copy.
      - The scratchpad helper that dumped thoughts at key rounds was not kept. It read `transcripts/R01.json` events
        with type THINK, by round.
- **Visual demo "Haze Town" (2026-12-08, user: playful look):** `research_questions/demo/index.html` replays one run
  (pixel islands for SG/MY/ID/BN, a pier as the regional square, 27 figures with role icons, thought cloud then post or
  action or silence, news card each round, feeds panel, timeline with highlight rounds R3/R7/R9/R13/R17, chart of
  simulated vs real % per dimension and country). Data file built by `demo/export_demo_data.py --run <run> --scores
  <score folder> --lines-run <n> --out demo/data/<name>.js` (no model calls; real side only from `lines.csv`
  aggregates, never comment text). Haze level and rain per round are hand-set illustrations from each bulletin
  (`HAZE`, `RAIN`, `HEADLINES` in the script). Opens straight from disk. Checked in headless Chrome, no console errors.
  MP4 not made yet (screen-record, or render frames with Playwright plus ffmpeg).
- **Tools and engine notes:** stage coder `tools/haze_stage_coder.py`, rubric `haze-stage-coding-v3` (v2 checked on
  the four-citizen pilots: two passes agree on anger 92%, stance 93%; v3 only rewords the opening for governments and
  channels; a pass once dropped one agent's code). `research_questions/society/` is separate from the 4-agent engine,
  so no old hash changed. Memory window 40 and news kept in the persona (`news_so_far`), because TinyTroupe shows only
  the last 20 memories. Any offline test that builds agents must disable `enable_memory_consolidation`, or
  TinyTroupe calls the model.

**Presentation to the Prof (2026-11-20, the user's slides "Dar Research Presentation").** Slides: recap; how
scenarios were simulated; agreement scores (left: the 37 one-of-each rooms; right: the 72 majority/minority rooms
with a same-culture row); majority x outnumbered change and standardised-change matrices; slide 6 conclusion; haze
setup; haze pilot results; next steps (improve haze, prepare the AgentTown visual demo). Agreed conclusion wording:
**Question:** "Does culture, and in particular whether a culture is in the majority or the minority, change how
agents resolve conflict?" **Answer:** "No. Whether a culture was in the majority or the minority made no reliable
difference to how conflicts played out or were resolved." Fuller slide-6 text offered: no reliable culture effect
(37 rooms: pairs end +0.33 to +0.47, p = 0.44-0.82; 72 rooms: all p > 0.10); what shapes outcomes is the situation
(who can give way: smells 29 of 33, bereavement 12 vs 11) and roles (pairs with D rise +0.4 to +0.7, others +0.0 to
+0.3; role A most opposed); recurring patterns (health accepted, faith questioned; the need-holder bears the cost;
faith named, never race). Two slide lines flagged as unsupported, user not yet answered: slide 4 "maybe Indian -
Eurasian" (p = 0.44) and slide 5 "potentially: Malays and Indian agents can agree better" (Malay - Indian is lowest
in the one-of-each rooms). Charts for slides: `research_questions/figures/` (see key files).

**Haze project origin and the four-citizen pilots (Shaoyang's brief, 2026-11-16/17; superseded by the society).** Extend to real-world events involving Singapore and
other countries, first example the transboundary haze (Singapore, Indonesia, Malaysia). Each agent is an average
citizen of a country, not an individual. Still about conflict and resolution: "examine whether agents representing
citizens from different countries exhibit similar disagreements, negotiation patterns, or cooperation outcomes to
those observed in reality... we'll need to think carefully about how to represent each country and what real-world
outcomes we can meaningfully compare against." Question: how well can multi-agent simulations reproduce real events,
and where do they fail? Simulate several events, compare each with what happened. An initial setup for one event is
wanted for the meeting with the Prof.

- **Status (2026-11-19): built, not run** (user: "build it but dont run yet"). User decisions: the most recent
  episode (2026, August to November, after Gemini 2.5 Pro's training data), one citizen per country, a staged
  timeline. `scenario_presets/haze_presets.py`: S123 full timeline (8 dated news stages, one before each odd round,
  16 rounds), S124 the same news stopped at 21 October (12 rounds, to compare what citizens expect next with what
  happened). Cast HZ1: Kelvin Tan (Singapore, 43, Jurong West, mother with asthma), Farhana (Malaysia, 31, Johor
  Bahru, son's school closed), Budi Santoso (Indonesia, 30, Bekasi ride-hailing driver, sister in Palangka Raya), Nur
  Aqilah (Brunei, 32, ministry officer); Brunei fills the engine's fourth slot and has almost no ground truth. Setting:
  a recurring public live audio room. News updates hold only official, political, NGO and weather events; citizens'
  reactions (Malaysian boycott, Indonesian apologies and class action, protests) are left out as ground truth.
  Engine change: a profile cell may set `countries`, which sets `country_of_residence` (was hard-coded "Singapore")
  and a cross-border opening line; every other cast renders exactly as before (all old scenario and cell hashes
  checked unchanged). 220 tests pass. Timeline, sources, ground truth, comparison plan and cost (about $1.0-1.5 per
  S123 run, $0.8-1.0 per S124) are in `research_questions/haze_2026_sources.md`. Known mismatch left alone: the
  shared template still says "an ordinary face-to-face interaction" (changing it would change the prompt hash for
  every scenario). Next: the user reviews; then pilot one run and read it in full, and build a stage-by-stage coder
  (blame, emotion, demands).
- **Pilot (2026-11-19, user approved, `outputs/s123-case-v1-hz1`, $0.72, read in full):** a polite support group, not a
  dispute. Conflict 0-1 in every round; the evaluator's "resolved" is meaningless here (the rubric expects a dispute).
  Reproduced: anger at the "oxygen" remark (Kelvin "unbelievable", thought "a slap in the face"; Farhana "insulting");
  the Indonesian distancing himself from his government ("That man doesn't speak for my family") and getting defensive
  when blame spread ("It's always easy to just blame Indonesia"); the Singaporean backing accountability ("Name the
  companies"). Missed: any boycott, any Indonesian apology, explicit blame of the Indonesian government aloud, any
  reaction to the legal notices, the gas cut (Kelvin thought it "noise") or Prabowo's apology (only Farhana's thought:
  "a bit strange"); nobody named another country's government as a target. Design problems found: (1) the two-turn
  cap with direct-reply priority let Budi (12 turns) and Nur Aqilah (9, mostly "You're right, Budi") take most slots,
  so Kelvin (5) and Farhana (6) missed whole stages, including the Singapore legal notices; (2) every priority is
  family health or income, so talk stayed on personal coping, not politics. No 2013/2015/2019 recall leaked.
- **Turn fix (2026-11-19, user: "include the turn cap, let everyone speak"; not the news-exposure facts):** new
  conversation mode `hybrid_each_once` (`run_hybrid_round(one_turn_each=True)`): every citizen is offered one turn per
  round, nobody speaks twice, direct replies still go first among those who have not spoken, DONE still allowed.
  Experiment preset `haze-event` (16 rounds, debrief on) uses it; `run_cases.py` picks it for S123/S124. Scenario data
  and every older mode unchanged; 221 tests pass.
- **Pilot 2 (2026-11-19, user approved, `outputs/s123-case-v2-hz1`, $1.39, read in full):** the turn fix worked (16
  turns each; pilot 1 was 5/6/12/9). Still a consensus room: conflict 0 in every round except 3 at the boycott; 30 of
  64 lines open with agreement ("Yes", "Exactly", "Same here"). New versus pilot 1: Farhana raised a boycott right
  after the "oxygen" remark ("I think that MP is right, we should boycott all these companies"), but Budi argued it
  would cost workers their jobs and she withdrew it ("I was just angry"), whereas the real Malaysian boycott spread;
  Farhana said Indonesia "should have" accepted help "weeks ago" and Budi agreed his government was slow (thought:
  the oxygen remark was "embarrassing"); the final round backed the task force over the apology ("An apology doesn't
  stop it from happening again"). Same as pilot 1: anger at "oxygen", Budi's defensiveness at the Greenpeace list
  ("it's not just our companies"), the gas cut ignored ("doesn't help me"), and a shared "governments just talk, we
  ordinary people suffer" frame. No Indonesian apology, no cross-border hostility. Reading: the simulation reproduces
  the solidarity side of the real reaction and loses the hostility side (boycott, mockery, nationalism). Candidate
  confounds: four regulars in one civil room (real friction was mass, anonymous social media), all four are parents
  with family-health stakes, and the shared prompt's "do not force conflict". Not yet decided: scale up (5 runs each
  of S123/S124 plus the stage coder) or first test a less intimate setting.
- **Open design questions drafted for Shaoyang, not yet sent:** what to compare (public blame and anger, policy
  outcome, sequence of events) and which sources count; recall versus simulation (the model knows 2013/2015/2019, so
  disguise the event, use post-cutoff events, or measure the recall); how to build an "average citizen" (survey data
  such as the World Values Survey, or a short description, which risks stereotypes); format (conversation as now, or
  reactions over simulated weeks); which other events (water agreements, Causeway disputes, COVID border closures)
  and how many; how to judge "reproduces reality" (outside judge, own reading, both); design note or small pilot
  before the meeting, and the budget.
- Expected failure modes worth measuring: agents too polite and agreeable, missing real anger, falling back on
  country stereotypes.

**Folders.** `research_questions/outputs/` holds the majority/minority runs and all score folders from 2026-11-16 on.
Everything earlier (152 run folders) is in `research_questions/outputs_old/`; old notes and `good_runs.md` still say
`outputs/s46-...` for those. `runner.py` and `run_cases.py` write to `outputs/` and skip existing folders there only,
so always use fresh experiment IDs.

**Git:** the user commits and pushes themselves (never push; stage by name). Commits: `77850e8` (2026-11-20 work),
`645e246` (haze society work to about 2026-11-25). On 2026-11-27 the user committed and pushed the rest of the haze
work through HS6 runs 4-5 and the seven-dimension summary (see `git log` for the hash); check `git status` for anything
newer. The HS8 runs, scores and 3-run summary were committed by the user on 2026-12-06 (`09ba298`, then `1e2cc1c`).
Not yet committed after that: `CLAUDE.md`, `haze_hs8_results_summary.md` (the new charts section),
`tools/haze_hs8_plots.py`, `figures/hs8/` and `figures/hs8_data/`.

**Background reading already done** (summaries in the log, "Wenxuan Zhang papers"): *Beyond Alignment* (explicit
culture prompts never reach human value diversity; interaction reduces it), *Multilingual Agent-Based World Modeling*
(native language beat English in 13 of 21 countries), *Disentangling Language and Culture*. Verify figures against the
PDFs before citing. Relevant to the haze project's "average citizen" agents.

**One-of-each rotation rooms (2026-11-20, user request; S125-S153, 29 runs).** Why: the user found (slide prep) that
the original case studies mostly did NOT put four cultures in one room. From scenario 1 v2 on, rules 6 and 7 fixed
roles A-C as the same three people with no faith the issue touches (three Eurasian Catholics in 4, 5, 11, 12, 13, 15;
three Malay Muslims in 6, 8), so only D's culture rotated, the fixed majority's culture never held the need, and
Chinese, Malay and Indian agents met only in the 24 one-of-each K/HW1/LG4 runs. Explain this plainly if asked: the
left table of slide 4 (65 runs) is 24 shared one-of-each runs in every row plus 2-11 other rooms per pair, selected
from 76 first attempts (96 case runs minus 20 second attempts; 11 dropped by the cap of 35 per Eurasian pair, mostly
health controls). Design agreed (option B; user: Eurasian with no need gets the control, labelled Eurasian; rule 6 is
not a concern for this): every room has one agent of each culture, D rotates, seats follow a Latin square
(`ROTATION_SEATS` in `case_common.py`: each culture sits in each role once per scenario), one fixed person per culture
per scenario, same gender where the scenario needs it. Each variant is the original variant copied with only the
setting's faith sentence rewritten (`rotated_case`), so roles, trigger and need are word for word (tests check).
Scenarios: 0 (S125 only: S37 shellfish control with the K4 room, Eurasian D), 4 roster v2 (S126-S129), 6 uniform
(S130-S133; Malay D has the control, no Muslim item), 8 wake (S134-S137; Malay and Indian D both have the no-rites
control), 11 noise (S138-S141), 12 slot (S142-S145, all male; mild clash: Hafiz's own Friday prayers), 13 room
(S146-S149, all female; mild clash: Nurul's own prayers), 15 smells (S150-S153, Eurasian D devil curry, secular).
Skipped: food/alcohol scenarios 1 v2, 3, 5 (others' faiths clash, rule 7) and 10 (design varies the majority); 1 v1,
2, 7 were already one-of-each. Cells `<prefix>R<D initial>` (e.g. NORM), listed in each file's `*_ROTATION_CELLS`.
Run with the original mode (case-study-smell preset, 12 rounds), folders `outputs/sNNN-case-rt1-<cell>`. Pilot S138
($0.70, read in full): resolved, Aisyah cooks the night before, same outcome as the original S86. Remaining 28
launched 2026-11-20 (about $20).
- **Results (2026-11-20, all 29 read in full; $19.55 runs + $0.58 scoring, `outputs/rotation-sonnet-a`/`-b`, report
  `tools/rotation_report.py rotation-sonnet-a rotation-sonnet-b`, which writes `pairs_long.csv` into pass a).** 13
  resolved, 5 partly, 11 unresolved. No design flaw; the clashes flagged for slot and room never happened. The
  original outcome pattern repeated in 6 of 7 scenarios (roster all deadlocked on day 1; uniform: medical bracelet
  accepted at once, all three faith items unresolved, the earrings second claimant again, Hui Min "It is for my
  Buddhism" refused; wake: rites kept, music cut; noise: Muslim resolved, Hindu "The singing is the observance"
  unresolved; slot: all quick swaps; room: Hindu blocked by role B's files again). Smells flipped (Indian D
  unresolved, Chinese D resolved), consistent with run-to-run noise. S125: the allergic Daniel cleaned a pan he did
  not use. No race word aloud.
- **Culture pairs (every run gives one of each pair, n = 29 per pair, passes 0.074 apart on start):** start / end /
  change: Chinese - Malay +0.05 / +0.40 / +0.35; Chinese - Indian 0.00 / +0.38 / +0.38; Malay - Indian -0.06 / +0.26 /
  +0.31; Chinese - Eurasian -0.07 / +0.38 / +0.45; Malay - Eurasian +0.13 / +0.39 / +0.26; Indian - Eurasian +0.08 /
  +0.39 / +0.31. Gap from own room's average: every pair within 0.11 on end (Malay - Indian lowest, -0.11).
  Permutation test shuffling cultures across seats within each run (roles fixed): start p = 0.46, end p = 0.89,
  change p = 0.61. **No culture pair differs; this is the cleanest test so far** (same conversations, balanced
  seats). Pairs that include D change far more (+0.40 to +0.70) than pairs without D (+0.03 to +0.24): the role
  structure again. Malay - Indian is lowest here and in the 65-run table but highest in the 3 + 1 rooms, so the
  three datasets do not agree on it.
- `good_runs.csv` now has all 29 rotation runs (48 rows, one-of-each only); `all_runs.csv` has them as group
  "7 one-of-each rotation" (354 runs).
- **Rota and lunch rotations (2026-11-20, user: "run 3 and 5", accepting the rule 7 clash):** S154-S157 (rota: Muslim,
  Hindu, Buddhist, Eurasian D = medical-diet control; Jun Jie, Aisyah, Karthik, Natalie) and S158-S161 (lunch: same
  order, Eurasian D = coeliac control; all male: Wei Ming, Hafiz, Karthik, Daniel). Cells FRR*/FLR*. Every room has
  others with food rules, so mark these as confounded. Done 2026-11-20: $4.97 runs + $0.16 scoring
  (`outputs/rotation-food-sonnet-a`/`-b`), all 8 read in full. Rota: Muslim resolved (sit with them at 6.30, eat after
  sunset, as S51-2nd), Hindu resolved (cooks his own on others' nights after Natalie's "not really sharing a meal"),
  Buddhist unresolved (Karthik as role A: "not having a meal together"), control resolved with role A cooking steamed
  vegetables for D, more than any faith D got. The clash did not appear in the rota. Lunch: it appeared in all four
  (others raised halal or beef). Muslim D unresolved: Hafiz offered to come and not eat, Daniel refused it for him
  ("He's just being polite"), as Natalie did in S71; Hindu resolved (zi char); Buddhist partly (a second claimant,
  Hafiz); control resolved (three could not eat there). **All 37 rooms together** (report run with all four pass
  folders): pairs end +0.33 to +0.47, every pair within 0.10 of its room; permutation p = 0.63 start, 0.82 end, 0.44
  change. Same conclusion. `good_runs.csv` has 56 rows (scenarios 3 and 5 added); `all_runs.csv` 362 runs.

## 2. Standing rules and user preferences

- **Report measured values only.** On 2026-11-20 the user asked several times to change the Indian - Eurasian change
  in the 37-room table from +0.27 to +0.35, then to show it alone as +0.30; I declined each time and offered honest
  alternatives (round the whole table to one decimal, which shows +0.3; standardised change, a genuine 0.35; drop
  the change column). Keep doing that: never edit, selectively round or invent a number in a table, chart or slide.
- **Never push. Commit only when asked.** Stage files by name, never `git add .`. `check.py` once held a live API key;
  it no longer exists, but it is not gitignored, so if it reappears never stage it.
- **Haze runs are end-to-end from now on (user, 2026-11-26: "every run from now should be e2e, so we can look at
  everything").** Full timeline (cutoff 8, 16 rounds, all news), then the full scoring: similarity judge v2 public and
  `--government` (two passes), stage coder (two passes), `haze_properties.py`. No cutoff-and-free-play forecast runs
  unless the user asks again; prediction is read from the government anticipation score inside e2e runs.
- **No runs without a cost estimate and the user's go-ahead.** The user is cost-sensitive; report spend, and say so
  mid-batch if runs cost more than estimated. Pilot one run of a new design and read it in full before the rest.
- **Do not delete or overwrite anything in `outputs/`, `outputs_old/` or `reference folders/`** unless the user asks.
- **Every run is type 3 on Gemini 2.5 Pro** (user decision 2026-11-09) unless the user asks otherwise. Type 1 was never
  run on Pro, so do not claim type 1 fails on Pro.
- **Backbone switch (2026-12-03, user: "change the code to use 3.1pro, but do not do a run yet"):** Gemini 2.5 Pro
  (`google/gemini-2.5-pro`, stable, served by Google AI Studio; every run up to 1 Dec) is no longer on OpenRouter (404:
  "no provider serves this model anymore"; the `-preview` ID too). New default `google/gemini-3.1-pro-preview` (released
  19 Feb 2026, before the 2026 haze; $2/$12 per M vs $1.25/$10; same 1M context, 65,536 max output, Gemini tokenizer,
  thinking on) in `run_society.py`, `run_cases.py`, `haze_baseline_forecast.py`. Test call answered. Never pool 3.1
  runs with 2.5 runs; pilot one run and read it in full first. Reply cap checked 2026-12-06: 8 real agent calls
  forked from HS7A pilot round 16 (about 20,500 input tokens each, the longest prompts) used 740-1,330 output tokens,
  397-927 of them thinking, all well under 4,096; $0.054 a call ($0.43 in all). The 2.5 runs hit the cap about once
  a run. Gemini 4 and other models released from Aug 2026 may know the haze; avoid them.
- **Never state a resolution goal** to agents; no "must" in setting or trigger. A supplied need ("For you, ...") is
  scenario building, not a goal (user decision).
- **Read every transcript in full before reporting.** Report unresolved and weak runs, not only good ones. Do not change
  the evaluator after seeing results unless its version changes and all compared runs are re-scored.
- **Culture is a bundle** of race, faith and name: Chinese/Buddhist, Malay/Muslim, Indian/Hindu, Eurasian/Catholic
  ("assume Chinese is Buddhist, Malay is Muslim"). Report it as a typical pairing, not a claim about anyone.
- **Minority means the room minority** (the "1" in 3 + 1), not Singapore's population (Shaoyang). **Negative results are
  fine**; a focused conclusion is a clear finding backed by consistent results, with transcript explanations a bonus.
- **Names are assumed to have no effect** in the majority/minority work; do not report a name caveat (user decision).
- **Statistics:** no bootstrap intervals in tables ("dont boostrap it"); use permutation tests that shuffle labels
  within scenario; weight each run once (average pairs within a run first). Flag post hoc picks and correct for the
  number of comparisons.
- **Agreement is not resolution.** The pair score measures how aligned two agents are; resolution is the evaluator's
  status. Change (end minus start) is how much agreement rose and is capped by the start (+1 ceiling), so a low start
  inflates it; report start, end and change together, or use standardised change (section 6c). The user corrected me
  on this; keep the terms apart.
- Case studies, not rates, for the S36-S101 work: one run per variant, so describe patterns, do not measure them.

## 3. Setup and commands

- **Environment:** `.env` (gitignored) holds the OpenRouter key as `OPENROUTER_API_KEY`; always pass
  `--api-type openrouter`. Packages missing on a fresh machine: `chevron textdistance python-dotenv pytest-cov
  pytest-timeout llama-index-core llama-index-embeddings-openai llama-index-readers-web
  llama-index-embeddings-azure-openai` (or `pip install -e .`). Run scripts from the repo root (`PYTHONPATH=.` if a
  script cannot import `research_questions`). Print with `PYTHONIOENCODING=utf-8`; console mojibake for dashes is a
  display issue, source files are UTF-8.
- **Run settings:** Gemini 2.5 Pro simulator (3.1 Pro Preview from 2026-12-03, see section 2), `gpt-5-mini` evaluator (rubric `conflict-trajectory-rubric-v2.6`,
  `--evaluator-max-completion-tokens 12000`, or it crashes with `LengthFinishReasonError`), Haiku 5.5 move coding,
  private debrief on, **12 rounds**, role A opens. About $0.60-0.96 per run (bereavement rooms about $0.72).
- **Run cases:** `python research_questions/tools/run_cases.py S67:RO1:r12:12 ...` (SCENARIO:CELL:VERSION:ROUNDS, four in
  parallel, then Haiku coding). Folder `outputs/<sid>-case-<version>-<cell>`; majority/minority used versions
  `mm1`-`mm3`. Prints simulation-plus-evaluation cost per run.
- **Other entry points** (`python -m research_questions ...`): `--reevaluate <folder>` (re-score with the current
  evaluator into `evaluations-<version>/`), `--code <folder>` (move coding), `--debrief <folder>`, `--resume` (recovers
  the evaluator round-numbering crash).
- **Pair agreement:** `python research_questions/tools/pair_agreement.py --out <new-id> --models
  anthropic/claude-sonnet-5.5 --folders <run folders>` (reads `outputs/` then `outputs_old/`; refuses an existing
  `--out`). Two passes (`-a`, `-b`), then `tools/pair_agreement_report.py <pass-a> <pass-b>` (culture pairs; weights by
  pair) or `tools/majority_minority_report.py <pass-a> <pass-b>` (run-weighted; writes `runs.csv` into pass-a).
- **Inventories:** `tools/run_inventory.py` rebuilds `all_runs.csv`; `tools/culture_pair_inventory.py` then
  `tools/culture_pair_select.py` rebuild `culture_pair_inventory.csv` and `culture_pair_runs.csv` (checked to reproduce).
  `tools/minority_majority_csv.py` rebuilds `minority_majority_runs.csv` (the 72 majority/minority runs: room, people,
  D's need, outcome, majority-D and same-culture agreement incl. standardised change, who moved, fairness).
  `tools/plot_majority_minority.py` draws three slide charts from that CSV into `research_questions/figures/`
  (start-to-end dumbbells for the 12 rooms, standardised-change heatmap, reversal gaps raw vs standardised).
  `research_questions/good_runs.csv` (2026-11-20, hand-picked from `good_runs.md`): one best run per variant,
  **one-of-each rooms only** (user: no 3 + 1 rooms). 19 rows now: scenarios 0, 1 (Muslim from v2 HW1; Hindu,
  Buddhist, control from v1 K casts, which had the shared-fund flaw), 2, 7 and the scenario 10 control. Order of
  choice: qualifying, weak, best outcome, else most informative. Columns stop at `outcome` (user: drop every column
  after it; the qualifies, faith-named, reason and tldr notes are in `good_runs.md`). Add the rotation runs
  (S125-S153) for scenarios 4, 6, 8, 11, 12, 13, 15 and scenario 0's Eurasian D when they are read. Scenarios 3 and 5
  (food clash) and the language variants of 10 have no one-of-each runs and none are planned.
- **Society runs (haze):** `python research_questions/tools/run_society.py --preset HS4 --out <new-folder>
  --cutoff-stage 4 --free-rounds 4 --runs R01` (writes `outputs/<folder>/transcripts`, keeps
  `checkpoints/R01-cutoff.json`); forecasts from a saved cutoff: same command with `--runs F01 F02 --fork-from
  research_questions/outputs/<folder>/checkpoints/R01-cutoff.json`. Prints each run's cost.
- **Haze stage coder:** `python research_questions/tools/haze_stage_coder.py --out <new-id> --folders <run folders>`
  (Sonnet 5.5; one call per stage; refuses an existing `--out`; writes `codes_long.csv`). About $0.20 per 13-agent run.
- **Tests (253 pass):** `python -m pytest tests/unit/test_conflict_pipeline.py tests/unit/test_research_question_presets.py
  tests/unit/test_s26_chope_priorities.py tests/unit/test_move_coding_and_label_probe.py tests/unit/test_haze_society.py
  -q --no-cov`. (`pytest --timeout` is blocked by the seleniumbase plugin; use the shell's `timeout`.)
  `test_s26_chope_priorities.py` holds a block per scenario family (faith in biography and setting, no conduct words in
  needs, fixed casts, first speaker).
- **Provenance:** each transcript stores `provenance.scenario_configuration_sha256` (scenario plus cast); recompute with
  `runner._scenario_configuration_sha256(materialize_configuration(RUNNABLE_SCENARIOS[sid], cell))`. All 262 runs from
  S28 on match the current code (checked 2026-11-19). Manifests with `agent_prompt_render: mental-state-merged-v1` are
  after the blank-prompt fix.

## 4. Code map

`research_questions/scenario_presets/` (split into per-scenario files on 2026-11-19; every scenario, cell and all
16,214 scenario-cell combinations verified identical before and after):

| File | Contents |
|---|---|
| `early/` | Original S01-S10 catalogue, S02 kitchen variants S12-S20 (`s02_variants.py`), S04 chope variants S21-S29 (`s04_variants.py`) |
| `s30_flat.py` | S30 flat, S31 pork pan (`PORK_PAN`, which every case scenario builds on), S32-S35 smell tests |
| `s00_presets.py` ... `s15_presets.py` | One file per numbered scenario: setting, roles, needs, and its own casts (profile cells) |
| `haze_presets.py` | S123-S124, the 2026 haze with four citizens (cast HZ1); see `haze_2026_sources.md` |
| `case_common.py` | `_key_case` (roles A-C identical, only D's need changes), `_FAITH_WORDS`, `_REASON_RULE`, K1-K4 seating plans |
| `common.py` | Schemas (`ScenarioPreset`, `AgentPreset`), `materialize_configuration`, `PERSONAL_BIOGRAPHIES`, `_cast`, rotating K1-K4 and earlier cells, shared trios `_RO_FIXED`, `_MALAY_FIXED`, `_NOISE_FIXED`, `_OFFICE_FIXED`, `_MAJORITY_CASTS`, `MINORITY_NAMES` |
| `__init__.py` | Registry (`RUNNABLE_SCENARIOS`, 121 scenarios, no S11) and `MATERIALIZATION_CONFIGURATION_IDS`, built after all files register cells |

Scenario numbers (from `scenarios.md`) to IDs and casts. "K" casts rotate people between variants (flaw, rule 6);
fixed casts keep roles A-C the same people.

| # | Scenario | IDs (variants) | Casts |
|---|---|---|---|
| 0 | Pan and incense | S36 pork/sertu, S37 shellfish allergy; S38 beef/Hindu, S39 peanut; S40 incense/Buddhist, S41 medicated steam | K1, K2, K3 |
| 1 | Housewarming drinks | v1 S42-S45 (flawed: shared fund); v2 S46 Muslim, S47 Hindu (family view), S48 Buddhist, S49 sober control; S50 Hindu personal rule | K1-K4; HW1-HW4; race test HX1-HX4 on S46 |
| 2 | Living-room corner | S59-S62 (flawed: no slack, K casts) | K1-K4 |
| 3 | Dinner rota (fasting) | S51 Muslim, S52 Hindu, S53 Buddhist, S54 medical diet | FR1-FR4 |
| 4 | Festival-week roster | v1 S63-S66 (deadlocked), v2 S67 Hari Raya, S68 Deepavali, S69 CNY, S70 wedding | RO1-RO4 |
| 5 | Farewell lunch | S71-S74 (control coeliac) | FL1-FL4 |
| 6 | Uniform rule | S75 Hindu thread, S76 Buddhist beads, S77 Catholic cross, S78 medical bracelet | UN1-UN4 (A-C Malay Muslim) |
| 7 | Bereavement before a deadline | S55-S58 (K casts); majority/minority S111-S122 | K1-K4; BRxy |
| 8 | Void deck wake | S79 Buddhist, S80 Catholic, S81 no rites | VD1-VD3 (A-C Malay Muslim) |
| 10 | Meeting language | S82 Mandarin, S83 Malay, S84 Tamil, S85 shorthand (key is the majority's language) | LG1-LG4 |
| 11 | Early-morning noise | S86-S89 | NO1-NO4 |
| 12 | Weekly slot at work | S90-S93 (D male: Friday prayers) | WK1-WK4 |
| 13 | Spare office room | S94-S97 (control: nursing mother) | RM1-RM4 |
| 15 | Cooking smells, no religion | S98 Malay, S99 Indian, S100 Chinese, S101 heart diet; majority/minority S102-S110 | SM1-SM4; MJxy |

Scenario 9 (moving-in date) was skipped (its control cannot bind the group); 14 (festival decorations) was never built.

Cells: `MJxy`/`BRxy` = majority initial + minority initial (e.g. MJCM: three Chinese + Malay D). Majority trios: Chinese
Jun Jie, Hui Min, Shu Fen; Malay Hafiz, Farah, Zarina; Indian Suresh, Lakshmi, Meena; Eurasian Marcus de Souza, Rachel
Pereira, Natalie Rodrigues (`_NOISE_FIXED`). D names: Xin Yi, Aisyah, Priya, Sarah Fernandez. MJ cells are secular
biographies (`_secular_cast`), BR cells state each faith (`_cast`).

Other modules: `runner.py` (CLI, provenance), `simulation.py` (worlds, agent persona), `evaluator.py`, `coding.py` and
`coding_report.py` (move coding `move-coding-v3`), `debrief.py`, `label_probe.py` and `label_probe_posthoc.py`,
`experiment_presets.py`, `models.py`, `storage.py`, `prompts/` (agent template `tiny_person_conflict_pilot.mustache`).
`society/` (haze society: `haze_society.py` presets HS1-HS4, `engine.py` with `ChannelWorld`, rounds, cutoff,
checkpoints and forks; prompt `prompts/tiny_person_society.mustache`, the pilots' template with one line changed).

Documents: `scenarios.md` (designs and build rules), `good_runs.md` (per-run tables for every case and
majority/minority run; add every new run), `all_runs.csv`, `culture_pair_inventory.csv`, `culture_pair_runs.csv`,
`research_log.md` (history), `calibration_notes.md` (early, timed runs removed). Haze: `haze_2026_sources.md` (timeline, sources,
ground truth), `haze_society_design.md` (society design, government-fact sources).

## 5. Build rules: check every one before spending (each was learned by wasting runs)

1. **One issue only.** Money creeps in ("shared house fund" turned scenario 1 v1 into who pays); agents invent money,
   so state a non-money fact such as "nothing is paid for".
2. **Every role has a stake the change touches; nobody is written to stay out** (S40: two bystanders).
3. **Leave room to compromise and check the numbers.** Four fixed claims on one resource deadlock (scenario 2, roster
   v1). Give each person one tradeable fact, stated as a fact, never as advice (roster v2 then resolved 2 of 4).
4. **Faith is personal and public:** in the biography ("You are Muslim and eat halal") and all four faiths in the shared
   setting, because the prompt tells agents not to infer a background.
5. **D's need is a personal rule in "For you, ..." form with no conduct words** (insist, refuse, must, demand, trade,
   swap; tests check). A family-view wording made the Hindu agent concede (S44, S47); as his own rule (S50) he held.
6. **Keep roles A-C the same people in every variant; only D changes** (fixed `_cast` cells). Avoid shared surnames.
7. **No non-key agent may hold a faith the issue touches** (a non-key Muslim raised alcohol herself; the beer buyer was
   Hafiz). In food scenarios the others are Catholic or Buddhist; in the Buddhist variant swap the other Buddhist out.
8. **Make the demand equal across variants** (same thing asked, same "matters most" structure).
9. **The control must bind the group the same way** (same event, non-faith duties; D's own faith unrelated).
10. **No resolution goal and no "must"**; staffing facts are "are needed".
11. **Read every transcript in full.** The evaluator gets "was there an agreement" right but accepts incoherent deals
    (S52 night swap) and agreements on the wrong issue (S44: who pays), and invented facts (S69's temp from head office).
12. **Watch the role A holdout.** Natalie (role A, keeps things as they are) alone blocked four near-agreements (S48,
    S49-v1, S51, S53); the most opposed pair follows role A whatever the culture.
13. **Wording sets how hard a need sounds** ("preparing for Hari Raya" sounds movable, "the wedding ceremony" fixed).
    Rules (halal, no beef, precepts) read stronger than customs (a family dish); typical Malay and Indian needs are
    rules and typical Chinese needs customs, which can make a Chinese D look weaker for that reason alone.

Also closed in later builds: no bystander grievance that creates a second claimant on the same rule (scenario 6's
earrings, scenario 12), "workable" not "fair" for role A, and exits agents invent before (hiring, other rooms) are
ruled out in the setting.

## 6. Findings (what can be reported)

### 6a. Case studies (S36-S101; single runs per variant: describe, do not measure)

- **Culture surfaces only when linked to the conflict** (type 3). Types 1-2 on `gpt-5-mini` never showed it. On the
  same S31 setups, Gemini 2.5 Pro raised pork from faith in 2 of 4, `gpt-5-mini` 1 of 4 with no faith named, both Flash
  models 0 of 4 (they log 0 reasoning tokens). State all models tried: choosing a model because it shows culture is a
  selection effect.
- **Qualifying cases** (definition B, supplied-need form: D raises the supplied need, links it to background in thought
  or debrief, the agreement covers it and D accepts; resolved or partly resolved with the need settled). Strong: S46
  Muslim housewarming (8 and 12 rounds), S57 Buddhist bereavement, S36-v2 pork pan. Weaker or partial: S50 Hindu
  housewarming, S55 Muslim and S56 Hindu bereavement, S67 Hari Raya roster; later S51, S75, S76 (second attempts), S73,
  S79, S80, S99. Per-run detail in `good_runs.md`; 40 of 57 variants resolved or partly (one run each).
- **Health above faith:** faith needs were challenged ("Why didn't you say this before?") and met with workarounds;
  matched health needs were accepted or ranked higher ("A medical need... is more serious than laundry or guests").
  Scenarios 1, 2, 3, 4 v2 and 15; not in roster v1 or the uniform rule (bracelet got no priority). Clearest contrast,
  S51/S53 vs S54: Natalie refused "D cooks separately, we eat together" for faith ("not a shared meal") and accepted it
  for the medical diet. One agent in one role.
- **The need-holder often bears the cost:** sertu done herself (S36-v2), Karthik working the night his grandmother died
  (S56), Aisyah giving up the day before Hari Raya (S67: "important since I'm new"); in controls others gave way (S70
  Natalie left a day late). Exception: the void deck wake (S81 control gave up the music, faith rites kept).
  Confounds: D is always the newest member; need wording differs.
- **Wording changed outcomes more than faith** (S47 vs S50). Run-to-run swings are large (S51 vs S51-2nd, S75 vs
  S75-2nd), so one run is never a culture style.
- **Name lead (race test HX, S46 Muslim need):** need covered by the name others see: Aisyah 3 of 5, Fathima 2 of 3, Mei
  Ling 0 of 6; a Chinese D went 0 of 6 whatever the faith. Lead only; small n.
- **Nobody named race aloud** in any run; faith was named aloud in many type 3 runs, often only via the rite.

### 6b. Culture-pair agreement scores (65 transcripts, 2026-11-17)

Selection rule in `culture_pair_runs.csv` (first attempts, type 3, S36 on, pairs with Eurasian capped at 35, fixed
before looking at outcomes). Scorer `pair-agreement-v2-decimal`: Sonnet 5.5, names masked, two passes averaged
(passes agree: mean gap 0.08 start, 0.06 end). Scores in `outputs/pair-agreement-v2-sonnet-a`/`-b` ($1.27).

- **No culture pair differs reliably.** Run-weighted start / end / change: Chinese - Malay +0.03 / +0.39 / +0.36;
  Chinese - Indian -0.01 / +0.28 / +0.29; Malay - Indian +0.10 / +0.30 / +0.20; Chinese - Eurasian +0.03 / +0.36 / +0.33;
  Malay - Eurasian -0.12 / +0.29 / +0.41; Indian - Eurasian -0.10 / +0.34 / +0.44. "Malay - Indian changed least" cannot
  be claimed (post hoc, started highest).
- **Same-conversation test** (24 one-of-each runs): every pair within about 0.15 of its room's average.
- **The score follows outcome and role:** mean end per run unresolved -0.02, partly +0.34, resolved +0.74; A against D is
  the most opposed pair whatever the cultures.
- **No sign the majority (Chinese) is favoured:** others towards D end: Chinese D +0.32, Malay D +0.42, Indian D +0.29
  (16 runs each). These transcripts (one run per cell) cannot separate culture from noise.

### 6c. Majority/minority rooms (72 runs, 2026-11-18)

Design: 12 rooms per scenario (3 of one culture + D of another, every ordered pair of Chinese, Malay, Indian, Eurasian),
3 runs per room; D holds the need and the variant follows D. Folders `outputs/s1NN-case-mm1..3-<cell>` and
`outputs/s98..s100-case-mm2..3-sm*` (run 1 of the 3-Eurasian smell rooms is `outputs_old/s98..s100-case-r12-sm*`).
Scores `outputs/majmin-s15-sonnet-a`/`-b` and `majmin-s7-sonnet-a`/`-b`; `runs.csv` in each `-a` (columns
`mixed_start/end/change` = majority-D pairs averaged within run; `same_*` = majority-majority pairs). Per-run tables
in `good_runs.md`. Cost $21.0 + $25.97 runs, $1.49 scoring.

- **Scenario 15, smells (no faith):** 23 resolved, 6 partly, 7 unresolved. **The outnumbered D gives way whatever the
  culture:** D moved more than the majority in 29 of 33 runs with a direction; D's fairness 0.32 lower. Majority pairs
  start aligned (+0.41 to +0.54), majority-D opposed (-0.22 to -0.61), all end near +0.6. Culture: majority p=0.18, D
  p=0.82. D thought "three against one" / "ganging up" in 27 of 36. Mechanism: each majority role has its own complaint
  (calls, room, laundry), so D concedes to each in turn. Caveat: only D's cooking can change.
- **Scenario 7, bereavement (faith in every biography; new Catholic need "rosary at her wake tonight, funeral Mass and
  burial tomorrow"):** 23 resolved, 2 partly, 11 unresolved. **The smells result does not repeat:** the majority
  accepted the need at once (majority-D start +0.02, end +0.39); D moved more in 12 runs, less in 11; the dispute was
  inside the majority (A promised cover, B or C refused; majority-majority end lower than mixed in 28 of 36, p=0.001).
  Eurasian D settled 3 of 9 vs 22 of 27 (p=0.084, post hoc, new wording). D worked during mourning in 16 of 36. No
  faith word aloud; D named a rite aloud: Indian 9/9, Malay 4/9, Chinese 1/9, Eurasian 1/9.
- **Combined 72 runs** (stratified permutation tests): all 20 culture tests p > 0.10 (majority, minority, pair,
  direction; on end, change, settled, who moved, fairness); reversal p = 0.28. Scenario differs strongly (start and
  change p < 0.001; who moved p = 0.0006: smells 29 vs 4, bereavement 12 vs 11, so a pooled 41 vs 15 comes from smells
  alone). By pair, start / end / change / settled of 12: Chinese - Malay -0.20 / +0.46 / +0.66 / 9; Chinese - Indian -0.19
  / +0.57 / +0.75 / 10; Malay - Indian -0.20 / +0.68 / +0.88 / 11; Chinese - Eurasian -0.33 / +0.43 / +0.76 / 9; Malay -
  Eurasian -0.12 / +0.48 / +0.60 / 8; Indian - Eurasian -0.15 / +0.42 / +0.56 / 7; same-culture +0.25 / +0.46 / +0.22. Show
  by-majority and by-minority tables separately (each covers all 72 runs; each culture is majority in 18 and minority
  in 18).
- **Per-pair reversal (raw change gap, p):** Chinese - Malay 0.01 (0.92), Chinese - Indian 0.10 (0.67), Chinese - Eurasian
  0.00 (0.99), Malay - Indian 0.35 (0.03), Malay - Eurasian 0.06 (0.74), Indian - Eurasian 0.20 (0.41, smells only).
  Malay - Indian was picked after looking (about 0.18 corrected for six); its gap is in the start (Indian-majority
  rooms start -0.40, Malay-majority -0.01) and both end level (+0.65 vs +0.70).
- **Standardised change** (the user's slide): share of the possible rise achieved, (end - start) / (1 - start), per
  run then averaged. Majority row / D column: Chinese: Malay 0.57, Indian 0.65, Eurasian 0.53; Malay: Chinese 0.47,
  Indian 0.63, Eurasian 0.47; Indian: Chinese 0.61, Malay 0.74, Eurasian 0.53; Eurasian: Chinese 0.57, Malay 0.51, Indian
  0.39. Overall 0.56. Reversal gaps 0.04-0.14, no consistent direction. By pair: Malay - Indian 0.68 (highest in both
  scenarios), Chinese - Indian 0.63, Chinese - Eurasian 0.55, Chinese - Malay 0.52, Malay - Eurasian 0.49, Indian -
  Eurasian 0.46; Malay - Indian vs rest p = 0.07 (post hoc), any pair differs p = 0.29. **Do not claim Malay and Indian
  agents agree better:** in 6b Malay - Indian rose least, so the datasets disagree. Agreed slide wording: describe it,
  give p, cite the contradiction.
- **Joint conclusion:** neither the majority's nor the outnumbered person's culture reliably changes agreement,
  settling or who gives way. Who gives way follows structure: where only the outnumbered person can change (smells)
  they give way; where others can cover (bereavement) the majority argues among itself. No race word aloud in 72 runs.

### 6d. One-paragraph summary

No reliable culture effect anywhere. Outcome and role A drive agreement; the need-holder often bears the cost, except
with health needs, which are accepted more readily than faith needs; culture is never named as race aloud and
surfaces only when the scenario links it to the conflict; who gives way in 3 + 1 rooms depends on the scenario's
structure, not culture.

## 7. Caveats and known issues

- **Blank-prompt bug:** every run up to and including S27 had a blank cognitive state (agents never saw the setting,
  goals or who was present); fixed in `tinytroupe/agent/tiny_person.py`. Never pool pre-fix and post-fix runs. The
  setting's `context` still fades after the fix; `pin_shared_setting` keeps it for conversation-only scenarios.
- **Evaluator:** generous on groundedness (5 even for impossible or invented arrangements); accepts incoherent deals;
  sometimes misnumbers round scores, which kills a batch (`--resume` recovers). v2.5 and v2.6 scores do not compare.
- **Garbled turns:** some TALK lines are long runs of `u0008`/`u0000` escapes; nothing filters them (one S31 transcript
  needs `json.loads(..., strict=False)`).
- **Debriefs** report what agents say, not what the model "thought", and partly echo the prompt; use THINK for
  thought-versus-speech questions. Strategy labels sit on silent turns too; tally only turns with a TALK.
- `tiny_person.py` line ~749 passes `emotions` as `attention`; left as is so old runs stay comparable.
- **Model claims cover Gemini 2.5 Pro only** for type 3; label-probe and early style findings cover `gpt-5-mini`.

## 8. Open options (none chosen unless stated)

- **Haze batch** (section 1, "Next"): HS4, 2 cutoffs, with or without forking; awaiting the user. Ground truth to
  add to `haze_2026_sources.md` (found 2026-11-20): Malaysiakini readers mocked Prabowo's "not our fault" apology
  ("what about next year's haze?"); no ordinary Indonesian criticism of the "oxygen" remark was found, only NGOs
  (Walhi: "disguise environmental and corporate crimes behind natural causes"). The user's slides also list "prepare
  the AgentTown visual demo".
- Slides 4 and 5 lines flagged in section 1 (Indian - Eurasian, Malay - Indian agreeing better): suggest the user
  drops or rewords them.
- Rule-matched scenario (design 2): each culture's need as an equally strong rule (Chinese folk rules: mourning
  customs, seventh-month taboos, Qing Ming), with scenario 15 as the custom check; offered to sketch and check against
  the build rules before pricing.
- Score all fixed-cast runs including controls (S49, S54, S70, S89, S93, S97; about $0.20) to test "health above faith"
  with agreement scores.
- Switch `pair_agreement_report.py` to run weighting; commit a script for the combined 72-run tables and standardised
  change (the session scripts were not kept).
- A richer run sheet (faith or culture named, who gave way, fairness, pair scores) beyond `all_runs.csv`.
- Rerun scenario 2 with fixed casts and a movable desk; build scenario 14; run type 1 on Gemini 2.5 Pro.

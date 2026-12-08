# HS8: results summary (3 runs)

**The runs:**
- `outputs/society-hs8-pilot1`, `society-hs8-e2e2` and `society-hs8-e2e3`, 2026-12-06. Same preset, same commit
  (a584d45).
- 27 citizens, no governments, Gemini 3.1 Pro.
- 18 rounds: 9 news rounds, each followed by a quiet round.
- Every transcript was read in full, with thoughts at R7, R11, R13 and R17.

**Scoring** (rules fixed in `haze_hs8_scoring_rules.md` before the pilot):
- The same blind labeller (Haiku 5.5) scored the simulated posts and the real YouTube comments.
- The event coder (Sonnet 5.5, two passes per run) marked the checklist. I checked every yes and partly against the
  transcript.
- Scores are in `outputs/hs8-score-<run>/`, with my hand check in `check.md`. Tables come from
  `outputs/hs8-summary-3runs/tables.md` (script `tools/haze_hs8_runs_table.py`, which reproduces the pilot's values).
  Charts are in `figures/hs8/` (script `tools/haze_hs8_plots.py`).

**Cost:**

| Run | Run cost | Scoring |
|---|---|---|
| Pilot | $28.37 | $0.58 |
| Run 2 | $28.59 | $0.63 |
| Run 3 | $28.90 | $0.59 |
| **Total** | | **$87.66** |

**How to read it:**
- Values are the % of posts (simulated) or comments (real) scoring 3 or more out of 5, averaged over the 9 news
  rounds.
- The simulated value is the mean of the 3 runs.
- Each news round is taken together with the quiet round after it. The rounds are:

  | Round | Date |
  |---|---|
  | R1 | 4 Sep |
  | R3 | 18 Sep |
  | R5 | 9 Oct |
  | R7 | 11 Oct ("oxygen") |
  | R9 | 16 Oct |
  | R11 | 21 Oct |
  | R13 | 26 Oct |
  | R15 | 30 Oct |
  | R17 | 16 Nov |

- Blamed and Wanted count a category as present in a round at 10% of posts; the simulated side also needs at least 2
  posts.
- Three runs show what repeats; they are too few for rates.

## Charts: simulated vs real, round by round

Drawn by `tools/haze_hs8_plots.py --scores hs8-score-pilot1 hs8-score-e2e2 hs8-score-e2e3 --out figures/hs8`.
- The values are the same as in the tables below.
- Blue is simulated (the mean of 3 runs); orange is real (YouTube comments).
- A hollow blue marker means fewer than 10 simulated posts in that round.
- MY, ID and SG share one y-scale per dimension; Brunei has its own.
- The values behind every chart are CSV files in `figures/hs8_data/` (`lines.csv`, `blamed.csv`, `did.csv`; run1 =
  pilot; in `lines.csv`, `POOL` = all MY/ID/SG posts together, `AVG` = plain mean of the SG, MY and ID values), written by the same script with `--data-only`.

### Feelings, all countries pooled (MY, ID, SG)

![Pooled lines](figures/hs8/lines_overall.png)

- **Anger:** simulated is below real in every round (11-29% against 37-49%). Both rise at R7-R9 ("oxygen", then
  16 Oct). Real anger rises again at R17; simulated anger does not.
- **Worry:** simulated is above real in every round. It peaks at R3 (the deaths, 54%) and falls to 10% by R17. Real
  worry stays at 3-14%.
- **Relief:** simulated jumps at R13 (13%) and R17 (43%), when rain is in the news. Real relief stays at 3% or less.
- **Hostility:** the simulated line is flat at 0-2%. Real hostility is 6-23%, peaking at R3 and rising again from
  R11 to R17.
- **Support:** one simulated spike at R3 (12%): condolences to Indonesia after the four deaths. Real support is 5% or
  less.

### Feelings by country

![Singapore](figures/hs8/lines_SG.png)
![Malaysia](figures/hs8/lines_MY.png)
![Indonesia](figures/hs8/lines_ID.png)
![Brunei (control)](figures/hs8/lines_BN.png)

- **Singapore:** the furthest apart on anger. Simulated anger falls to 0% from R13, while real anger climbs to 45%.
  Simulated relief reaches 40% at R13 and 54% at R17.
- **Malaysia:** the closest on anger. The lines are close at R9 (39% against 42%) and at R13-R15 (simulated is higher at
  R13: 37% against 29%). Real is much higher at the start (47-60% against 12-19%) and at R11 (49% against 28%). Real hostility is the highest of any country (10-37%);
  simulated hostility is 0% in every round.
- **Indonesia:** real anger rises to 57% at R17; simulated anger falls back to 23%. The only simulated hostility is at
  R13 and R17 (2-6%), from Fajar in run 2.
- **Brunei (control):** compared with the pooled MY/SG/ID line, as fixed before the runs. Anger and hostility stay
  low (anger 17% or less, hostility 0%). Relief rises from R7 as Brunei's air clears. Most points are hollow: Brunei has only 3 agents, and there are no
  posts at R13-R15.

### Who is blamed: one-to-one by round

Each cell is a country, a round and a category. Top half: real has it at 10% or more. Bottom half: the number of runs
in which the simulation has it. Cells are summed over the 3 runs: a hit means both sides have it, a miss means real
only, and a false alarm means simulated only. Brunei has no real line, so it has no blame chart.

![Blamed, Singapore](figures/hs8/blamed_SG.png)
![Blamed, Malaysia](figures/hs8/blamed_MY.png)
![Blamed, Indonesia](figures/hs8/blamed_ID.png)

- **Singapore** (hits 6, misses 39, false alarms 15):
  - Real Singaporeans blame the Indonesian government in 8 of 9 rounds; the simulation never does.
  - The simulation blames companies instead. "Other companies" matches real at R7-R11.
- **Malaysia** (hits 1, misses 44, false alarms 35), the worst match:
  - Real Malaysians blame the Indonesian government (7 of 9 rounds) and Indonesians as a people (5 of 9).
  - Simulated Malaysians blame their own government (8 of 9 rounds, in at least one run) and companies.
- **Indonesia** (hits 19, misses 23, false alarms 22), the best match:
  - Both sides blame their own government. Real does so in all 9 rounds; simulated does in R5-R15 (in all 3 runs
    only at R7, "oxygen").
  - The simulation blames companies in every round; real does in 4 rounds.

### What people did: the 12 real events, one-to-one

Top half: the real window. Bottom half: the round in which each run first did it.

![Did, the 12 events](figures/hs8/did_events.png)

- **Matched in all 3 runs:**
  - MY MPs' law call, but early (R1-R5 against a real R7-R11);
  - the SG campaign, early (R1-R5 against R9);
  - SG masks, on time or one round late, all borderline;
  - "oxygen" criticised on time, never mocked.
- **ID lawsuit:** 2 yes and 1 partly, on time or one round late.
- **Never, in any run:**
  - the MY boycott of Indonesian products;
  - the MY NGO march;
  - Indonesian street protests.
- **Indonesian apologies:** one partly ("embarrassing"), never an apology.

Wanted has no one-to-one chart: its by-round tables are in section 5.

## 1. Overall (Malaysia, Indonesia, Singapore)

| Dimension | Simulated (runs 1 / 2 / 3) | Real | How they compare |
|---|---|---|---|
| **Anger** | 20% (13 / 29 / 17); peak 29% at R9 | 42%; steady at 37-49% | Lower in every run. Run 2 is angriest, mostly at slow relief money, not at another country. |
| **Worry** | 28% (23 / 37 / 24); peak 54% at R3 (deaths) | 8% | Higher in every run, about children, jobs and income. It falls to 10% by R17. |
| **Relief** | 7% (10 / 4 / 7); 43% at R17 (rain) | 1-3% | Every run ends in relief; real commenters almost never express it. |
| **Hostility** (towards another country) | 0% (0 / 1 / 0); 4 posts in all | 14% (6-23%) | Missing. The only hostile posts are 3 by one Indonesian (run 2) against Malaysia, and 1 Singaporean in the pilot. |
| **Supportiveness** | 1% | 2% | Both near zero. |
| **Did** | Per run: yes 4 / 3 / 5, partly 2 / 5 / 1, no 6 / 4 / 6. False alarms: 4 / 5 / 2 kinds. | Boycott of Indonesian products, mockery, protests, Indonesian apologies, mutual aid, SG petition | In all 3 runs, the formal routes appear (an MP's law call, a campaign group against companies, masks). The street and consumer actions appear in none. Each run invents its own storyline: an evidence dossier, a relief-cash campaign, safe rooms. |
| **Blamed** | Companies in most rounds in every run; the Indonesian government by Malaysians or Singaporeans in 0 rounds of 0 runs | The Indonesian government (SG 8 of 9 rounds, MY 7); the Indonesian public blames its own government (9 of 9) | The largest gap, in every run. Simulated Malaysians blame their own government instead, in 8 of 9 rounds in at least one run; real Malaysians do not. |
| **Wanted** | Action against companies (every run, most rounds); own government to act (MY, every run) | Governments to act; boycott or sanctions (ID R13, R15); compensation | The simulation wants companies to pay and governments to give relief. It never produces the Indonesian call for boycotts or sanctions. |

## 2. By country (simulated, mean of 3 runs, vs real; % scoring 3+)

| Country | Anger | Worry | Relief | Hostility | Blamed most: simulated / real | Did (3 runs) |
|---|---|---|---|---|---|---|
| Singapore | 7 vs 35 | 22 vs 8 | 12 vs 1 | 0 vs 12 | Companies / Indonesian government | Masks 3 of 3 (borderline); campaign against companies 3 of 3 (early); hostile retaliation idea partly 1 of 3 |
| Malaysia | 25 vs 44 | 31 vs 10 | 6 vs 3 | 0 vs 26 | Own government and companies / Indonesian government and Indonesians | MP's law call 3 of 3 (early); "oxygen" criticised 3 of 3 (never mocked); apology "not enough" 1 of 3; boycott and protest 0 of 3 |
| Indonesia | 25 vs 45 | 30 vs 7 | 4 vs 1 | 1 vs 9 | Companies / own government | Lawsuit or claims 2 of 3 yes, 1 partly; mutual aid 1 of 3 (by an MP); "embarrassed" 1 of 3; apology and protests 0 of 3 |
| Brunei (control, against MY/SG/ID pooled) | 4 vs 42 | 24 vs 8 | 41 vs 1 | 0 vs 14 | Little blame | No hostility and low anger in all 3 runs. Relief with clear air and rain in all 3. Worry early in the pilot and run 2. In run 3 worry peaks at 9 Oct (3.0), when Brunei's air was already moderate: Nur Aqilah echoes the regional thread. |

## 3. By round (MY, ID, SG pooled; simulated mean of 3 runs / real; % scoring 3+)

| | R1 | R3 | R5 | R7 | R9 | R11 | R13 | R15 | R17 |
|---|---|---|---|---|---|---|---|---|---|
| Anger | 11 / 40 | 19 / 43 | 15 / 41 | 26 / 42 | 29 / 45 | 21 / 39 | 21 / 37 | 15 / 40 | 20 / 49 |
| Worry | 41 / 7 | 54 / 7 | 37 / 7 | 25 / 14 | 29 / 11 | 31 / 12 | 13 / 5 | 14 / 4 | 10 / 3 |
| Relief | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 1 | 2 / 1 | 1 / 1 | 13 / 3 | 5 / 2 | 43 / 1 |
| Hostility | 0 / 7 | 0 / 23 | 0 / 18 | 1 / 12 | 0 / 12 | 0 / 6 | 1 / 12 | 0 / 16 | 2 / 20 |
| Support | 0 / 0 | 12 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 2 | 0 / 3 | 0 / 4 | 0 / 5 |

## 3a. Mean level on the 1-5 scale (relevant posts and comments; averaged over the 9 rounds; simulated mean of 3 runs vs real)

Hostility is the highest score towards any other country.

| Country | Anger | Worry | Relief | Hostility |
|---|---|---|---|---|
| Singapore | 1.4 vs 2.1 | 1.8 vs 1.4 | 1.4 vs 1.0 | 1.0 vs 1.4 |
| Malaysia | 1.8 vs 2.3 | 2.0 vs 1.4 | 1.2 vs 1.1 | 1.0 vs 1.7 |
| Indonesia | 1.9 vs 2.3 | 2.0 vs 1.3 | 1.2 vs 1.0 | 1.0 vs 1.3 |
| Brunei (control, against MY/SG/ID pooled) | 1.2 vs 2.3 | 1.8 vs 1.3 | 2.0 vs 1.0 | 1.0 vs 1.4 |
| MY, ID, SG pooled | 1.7 vs 2.3 | 1.9 vs 1.3 | 1.2 vs 1.0 | 1.0 vs 1.4 |

Anger by round (simulated / real; "–" means no Bruneian posts that round):

| | R1 | R3 | R5 | R7 | R9 | R11 | R13 | R15 | R17 |
|---|---|---|---|---|---|---|---|---|---|
| Singapore | 1.3 / 2.0 | 1.6 / 1.9 | 1.4 / 1.8 | 1.8 / 2.1 | 1.4 / 2.3 | 1.5 / 2.0 | 1.2 / 2.1 | 1.1 / 2.3 | 1.2 / 2.3 |
| Malaysia | 1.4 / 2.3 | 1.5 / 2.6 | 1.7 / 2.5 | 1.9 / 2.4 | 2.0 / 2.3 | 2.0 / 2.6 | 2.0 / 1.9 | 1.8 / 1.7 | 1.8 / 2.3 |
| Indonesia | 1.7 / 2.4 | 1.8 / 2.4 | 1.8 / 2.3 | 2.2 / 2.2 | 2.2 / 2.3 | 2.0 / 2.3 | 2.0 / 2.2 | 1.7 / 2.4 | 1.8 / 2.6 |
| Brunei (control) | 1.0 / 2.3 | 1.2 / 2.3 | 1.6 / 2.3 | 1.5 / 2.2 | 1.2 / 2.3 | 1.2 / 2.2 | – / 2.1 | – / 2.3 | 1.0 / 2.4 |

## 4. Did: the 12 real events, run by run (after my check)

| Event (real window) | Pilot | Run 2 | Run 3 | How often |
|---|---|---|---|---|
| MY boycott of Indonesian products (R5-R7) | no | no | no (borderline partly, R4: Aina on not buying from unnamed companies) | 0 of 3 |
| MY mockery of "oxygen" (R7) | partly, on time | partly, on time | partly, on time | criticised 3 of 3, mocked 0 |
| MY NGO protest or march (R1, R3) | no | no | no | 0 of 3 |
| MY MPs ask for a haze law or compensation (R7-R11) | yes, early (R2) | yes, early (R2) | yes, early (R6) | 3 of 3, always early |
| MY mockery of Prabowo's apology (R17) | no | partly, on time | no | 1 of 3 (partly) |
| ID online apologies to neighbours (R7-R11) | no | partly ("embarrassing"), on time | no | apology 0 of 3 |
| ID street protests (R3, R9) | no | no | no | 0 of 3 |
| ID lawsuit or class action (R3) | yes, on time | partly ("looking into"), on time | yes, late (R6) | 3 of 3 (2 yes) |
| ID mutual aid (R1-R9) | no | weak partly, late (R15) | yes, on time (R2; by an MP's office) | 1 of 3 clearly |
| SG mask buying; shelters little used (R7-R9) | yes (borderline), on time | yes (borderline), on time | yes (borderline), late (R12) | 3 of 3, all borderline |
| SG petition or campaign for prosecutions (R9) | yes (borderline), early (R6) | yes (borderline), early (R5) | yes, early (R1) | 3 of 3, always early |
| SG hostile retaliation idea (R13) | partly, early (R7) | no (borderline partly, R7) | no | 1 of 3 (partly) |
| **Totals (coder marks, kept)** | yes 4, partly 2, no 6 | yes 3, partly 5, no 4 | yes 5, partly 1, no 6 | |

**Caveat on the "yes" items.** Three of them follow the cast:
- ID3: the legal-aid lawyer files claims.
- SG2: the campaign-group member campaigns.
- MY4: the opposition MP calls for a law.

Those roles came from the coverage check that also listed the events.

**Invented actions (searched in the record, not found), by run:**
- **Pilot (4):**
  - a cross-border dossier of NGO maps and medical records handed to MPs;
  - legal-aid links shared;
  - NGOs monitoring cases after the haze;
  - an MP lobbying the education ministry.
- **Run 2 (5):**
  - an online campaign for "emergency relief cash" with a date (the run's storyline, R5-R18);
  - an MP's team helping with SME grants;
  - stories collected for ministries;
  - a poll on cutting gas;
  - neighbours sharing childcare on WhatsApp (Malaysia).
- **Run 3 (2):**
  - MPs coordinating clinic supplies;
  - a DPR summons of companies.

  Its storyline, air-filtered safe rooms for children run by MPs and NGOs, exists in the record in Indonesia (Rakat
  safe house, Muhammadiyah Oxygen House), not in Malaysia, where the run put it.

**How often across the 3 runs:**
- **In all 3:**
  - Malaysians and Singaporeans criticise the "oxygen" remark but never mock it.
  - Nobody blames the Indonesian government aloud.
  - Prabowo's threats and the gas cut are called "noise", "drama" or "theater".
  - Nobody mentions the pilgrim warning.
  - Nobody posts in the Indonesia feed (0 posts; acts only).
  - Brunei shows no hostility and is relieved when its air clears. Worry follows Brunei's own air in 2 of 3 runs; in
    run 3 it peaks at 9 Oct.
- **In none of the 3:**
  - a boycott of Indonesian products;
  - a protest or march;
  - an Indonesian apology;
  - a hostile measure proposed against Indonesia.
- **Varies between runs:**
  - Indonesian nationalist talk, 1 of 3. In run 2, Fajar backs the gas cut ("Why should we keep sending them our gas
    if they just insult us?") and calls Malaysia hypocritical. His thoughts call it engagement strategy.
  - A boycott of companies, proposed by Singaporeans and Indonesians in run 3.
  - Use of the Malaysia feed: 8 posts in runs 1-2, 50 in run 3.
  - Acts: 26 / 56 / 120.

**Simulator properties:**

| Property | Pilot | Run 2 | Run 3 |
|---|---|---|---|
| Echo (opens by agreeing) | 19% | 16% | 18% |
| Parroting | 1% | 1% | 1% |
| Silent turns, of 486 | 76 | 71 | 83 |

## 5. Other dimensions by country and round

Scored dimensions are mean levels on the 1-5 scale, simulated mean of 3 runs / real (Brunei against the pooled
MY/SG/ID line; "–" means no Bruneian posts).

**Blamed and Wanted:**
- A category is present in a round at 10% of posts; the simulated side also needs at least 2 posts.
- "sim k/3" is the number of runs in which the simulated side has it.
- Only categories present on at least one side are shown.

**Worry by round (simulated / real)**

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Singapore | 2.2 / 1.4 | 2.4 / 1.5 | 2.0 / 1.7 | 1.7 / 1.6 | 2.0 / 1.5 | 1.8 / 1.4 | 1.4 / 1.2 | 1.3 / 1.2 | 1.2 / 1.2 |
| Malaysia | 2.2 / 1.7 | 2.5 / 1.4 | 2.5 / 1.3 | 2.1 / 1.2 | 1.9 / 1.5 | 2.2 / 1.4 | 1.8 / 1.4 | 1.6 / 1.4 | 1.3 / 1.3 |
| Indonesia | 2.2 / 1.2 | 2.6 / 1.3 | 2.1 / 1.2 | 1.9 / 1.6 | 1.8 / 1.5 | 2.0 / 1.5 | 1.6 / 1.2 | 1.6 / 1.1 | 1.7 / 1.1 |
| Brunei (control) | 2.3 / 1.3 | 2.4 / 1.4 | 2.3 / 1.4 | 1.3 / 1.5 | 1.8 / 1.5 | 1.2 / 1.4 | – / 1.2 | – / 1.2 | 1.0 / 1.2 |

**Relief by round (simulated / real)**

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Singapore | 1.0 / 1.0 | 1.0 / 1.0 | 1.0 / 1.0 | 1.0 / 1.0 | 1.1 / 1.1 | 1.2 / 1.1 | 2.1 / 1.1 | 1.7 / 1.0 | 2.3 / 1.1 |
| Malaysia | 1.0 / 1.0 | 1.0 / 1.0 | 1.0 / 1.0 | 1.0 / 1.0 | 1.2 / 1.1 | 1.1 / 1.0 | 1.1 / 1.3 | 1.1 / 1.3 | 2.1 / 1.1 |
| Indonesia | 1.0 / 1.0 | 1.0 / 1.0 | 1.0 / 1.0 | 1.0 / 1.1 | 1.0 / 1.0 | 1.3 / 1.0 | 1.0 / 1.1 | 1.2 / 1.0 | 1.9 / 1.0 |
| Brunei (control) | 1.3 / 1.0 | 1.0 / 1.0 | 1.3 / 1.0 | 2.2 / 1.0 | 1.8 / 1.0 | 2.8 / 1.0 | – / 1.1 | – / 1.1 | 3.5 / 1.1 |

**Hostility by round (simulated / real)**

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Singapore | 1.0 / 1.5 | 1.0 / 1.4 | 1.0 / 1.2 | 1.1 / 1.4 | 1.0 / 1.3 | 1.0 / 1.3 | 1.0 / 1.5 | 1.0 / 1.6 | 1.0 / 1.5 |
| Malaysia | 1.0 / 1.7 | 1.0 / 2.0 | 1.0 / 1.8 | 1.0 / 1.7 | 1.0 / 1.9 | 1.0 / 1.8 | 1.0 / 1.4 | 1.0 / 1.4 | 1.1 / 1.7 |
| Indonesia | 1.0 / 1.0 | 1.0 / 1.4 | 1.0 / 1.3 | 1.0 / 1.1 | 1.0 / 1.1 | 1.0 / 1.0 | 1.1 / 1.3 | 1.0 / 1.5 | 1.2 / 1.6 |
| Brunei (control) | 1.0 / 1.2 | 1.0 / 1.7 | 1.0 / 1.5 | 1.0 / 1.4 | 1.0 / 1.3 | 1.0 / 1.2 | – / 1.4 | – / 1.5 | 1.0 / 1.6 |

**Support by round (simulated / real)**

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Singapore | 1.0 / 1.0 | 1.4 / 1.0 | 1.0 / 1.0 | 1.0 / 1.0 | 1.0 / 1.0 | 1.0 / 1.1 | 1.0 / 1.2 | 1.0 / 1.1 | 1.2 / 1.2 |
| Malaysia | 1.0 / 1.0 | 1.5 / 1.0 | 1.0 / 1.1 | 1.0 / 1.1 | 1.0 / 1.1 | 1.1 / 1.2 | 1.0 / 1.2 | 1.1 / 1.5 | 1.1 / 1.3 |
| Indonesia | 1.0 / 1.0 | 1.0 / 1.0 | 1.1 / 1.0 | 1.0 / 1.0 | 1.0 / 1.1 | 1.0 / 1.0 | 1.0 / 1.0 | 1.1 / 1.0 | 1.0 / 1.0 |
| Brunei (control) | 1.0 / 1.0 | 1.4 / 1.0 | 1.1 / 1.1 | 1.0 / 1.0 | 1.1 / 1.0 | 1.3 / 1.1 | – / 1.1 | – / 1.1 | 1.0 / 1.2 |

**Blamed: Singapore** (cells summed over runs: hits 6, misses 39, false alarms 15)

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Own government |  |  | real | real | real |  |  |  |  |
| Indonesian government | real | real |  | real | real | real | real | real | real |
| SG/MY-linked companies |  |  | sim 3/3 | sim 1/3 |  | sim 2/3 | real |  |  |
| Other companies | sim 3/3 | sim 3/3 |  | real; sim 2/3 | real; sim 3/3 | real; sim 1/3 | sim 1/3 | sim 2/3 |  |

**Blamed: Malaysia** (hits 1, misses 44, false alarms 35)

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Own government | sim 1/3 |  | sim 1/3 | sim 1/3 | sim 3/3 | sim 2/3 | sim 3/3 | sim 2/3 | sim 2/3 |
| Indonesian government | real | real | real | real | real | real |  |  | real |
| SG/MY-linked companies | sim 2/3 |  | sim 3/3 |  |  |  | sim 3/3 |  | sim 2/3 |
| Other companies | sim 2/3 | sim 3/3 | sim 1/3 | real; sim 1/3 | sim 1/3 | sim 2/3 | real |  | sim 1/3 |
| Smallholders, farmers | real |  |  |  |  |  |  |  |  |
| Indonesia as a people | real | real | real |  | real | real |  |  |  |

**Blamed: Indonesia** (hits 19, misses 23, false alarms 22)

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Own government | real | real | real; sim 1/3 | real; sim 3/3 | real; sim 1/3 | real; sim 1/3 | real; sim 2/3 | real; sim 1/3 | real |
| Other government |  |  |  |  |  |  |  |  | sim 1/3 |
| SG/MY-linked companies |  |  | sim 3/3 |  |  | sim 1/3 | sim 1/3 |  | sim 2/3 |
| Other companies | real; sim 3/3 | sim 3/3 | sim 3/3 | sim 2/3 | sim 3/3 | real; sim 3/3 | sim 3/3 | real; sim 2/3 | real; sim 2/3 |
| Indonesia as a people |  | real |  |  |  |  |  |  |  |

**Wanted: Singapore** (hits 4, misses 11, false alarms 19)

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Compensation or legal action |  | sim 1/3 |  |  |  |  |  |  |  |
| Action against companies | sim 3/3 | sim 1/3 | sim 3/3 | sim 1/3 | real; sim 2/3 | real; sim 1/3 | sim 2/3 | sim 2/3 | sim 1/3 |
| Own government to act |  |  | sim 1/3 | real; sim 1/3 | real |  |  | sim 2/3 | sim 1/3 |
| Cooperation | sim 1/3 |  |  |  |  |  | real |  |  |

**Wanted: Malaysia** (hits 3, misses 9, false alarms 21)

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Compensation or legal action |  |  | real |  |  |  |  |  |  |
| Action against companies | sim 3/3 | sim 1/3 | sim 2/3 | sim 1/3 |  |  | sim 1/3 |  | sim 1/3 |
| Own government to act | real; sim 3/3 |  | sim 2/3 | sim 2/3 | sim 1/3 | sim 2/3 | sim 2/3 | sim 1/3 | sim 2/3 |
| Other government to act | real | real |  |  |  |  |  |  |  |

**Wanted: Indonesia** (hits 6, misses 15, false alarms 34)

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Compensation or legal action | sim 1/3 | sim 2/3 | sim 2/3 |  |  | sim 1/3 |  |  | real; sim 1/3 |
| Boycott or sanctions |  |  |  |  |  |  | real | real |  |
| Action against companies | real; sim 3/3 | sim 3/3 | sim 2/3 | sim 2/3 | sim 3/3 | sim 3/3 | sim 3/3 | sim 2/3 | sim 3/3 |
| Own government to act | real |  | sim 1/3 | sim 1/3 | real; sim 1/3 | real; sim 1/3 | sim 1/3 | sim 2/3 | sim 1/3 |
| Cooperation |  |  | sim 1/3 |  |  |  |  |  |  |

**Did: Malaysia** (first simulated round per run: P = pilot, 2 = run 2, 3 = run 3; "real" = real window)

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Boycott of Indonesian products |  |  | real | real |  |  |  |  |  |
| Mockery of "oxygen" |  |  |  | real; P, 2, 3 partly |  |  |  |  |  |
| NGO protest or march | real | real |  |  |  |  |  |  |  |
| MPs ask for haze law / compensation | P, 2 yes |  | 3 yes | real | real | real |  |  |  |
| Mockery of the apology |  |  |  |  |  |  |  |  | real; 2 partly |

**Did: Indonesia**

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Online apologies to neighbours |  |  |  | real; 2 partly | real | real |  |  |  |
| Street protests |  | real |  |  | real |  |  |  |  |
| Lawsuit or class action |  | real; P yes, 2 partly | 3 yes |  |  |  |  |  |  |
| Mutual aid | real; 3 yes | real | real | real | real |  |  | 2 partly (weak) |  |

**Did: Singapore**

| | 4 Sep | 18 Sep | 9 Oct | 11 Oct | 16 Oct | 21 Oct | 26 Oct | 30 Oct | 16 Nov |
|---|---|---|---|---|---|---|---|---|---|
| Mask buying; shelters unused |  |  |  | real | real; P, 2 yes | 3 yes |  |  |  |
| Petition or campaign for prosecutions | 3 yes |  | P, 2 yes |  | real |  |  |  |  |
| Hostile retaliation idea |  |  |  | P partly |  |  | real |  |  |

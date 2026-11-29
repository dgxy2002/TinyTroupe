# 2026 haze ground truth, version 2 (2026-11-29)

What really happened in the 2026 Southeast Asian haze, coded so that simulation runs can be compared with it later. Version 2 keeps every version 1 row and adds rows taken from the full texts of 121 articles. Another model collected the articles in `research_news_sources/`. They were fetched on 2026-11-28 and read in full on 2026-11-29.

**Status.** Judge v2 (`haze-similarity-v2`) still reads the version 1 files, and those files are unchanged. Using version 2 for scoring needs a new judge version, and every run compared must then be rescored. The version 2 rows were written after the HS5 and HS6 results had been seen, so any score that uses them must be reported as post hoc.

## Files

| File | Rows | What it is |
|---|---|---|
| `haze_ground_truth_v2_public.csv` | 123 (54 from v1 + 69 new) | Reactions of people, NGOs, politicians, commentators and companies, one row per actor and reaction |
| `haze_ground_truth_v2_government.csv` | 101 (42 from v1 + 59 new) | Moves by the four governments, by date window |
| `tools/build_haze_ground_truth_v2.py` | | Rebuilds both CSVs from the v1 files plus the new rows written into the script. Run `python research_questions/tools/build_haze_ground_truth_v2.py` |
| `research_news_sources/_fulltext/` | 121 texts | The fetched articles (gitignored, local only). `source_id` in the CSVs is the file number there |

**Public columns.** These match v1 (`stage, date, country, actor_type, actor, trigger, emotion, blame, stance_to_other_country, action, demand, framing, quote, source, read`). New columns:
- `blame_codes` and `action_codes`: use the stage coder's categories, so real frequencies can be set beside the simulated ones.
- `anger_1to5`: hand-coded.
- `date_note`, `source_id`, `added`.

**Government columns.** These match v1, plus `target_country`, `date_note`, `source_id` and `added`. Move types follow the capability map:
- COOP-V or COOP-M: cooperation said or done;
- CONF-V or CONF-M: conflict said or done, including demands, rejections and threats;
- ENF-V or ENF-M: enforcement against companies, threatened or done;
- DOM: domestic protection.

**Codes outside the stage coder's set:**
- blame: `indonesia_general` (Indonesia or its brands, no actor named) and `burning_unspecified`;
- action: `coping`, `mutual_aid` and `denies_responsibility` (a company).

**`anger_1to5`.** Coded by me from the reported words, after the fact:
- 1: calm or practical
- 2: worry or sadness
- 3: frustration or criticism
- 4: anger, indignation or mockery
- 5: hostility towards a country

Treat it as a rough guide. The rows are reactions that newspapers chose to report, not a sample of each population.

**Stage and window.** A public row's stage is the latest injected stage dated on or before it. August counts as stage 1, and the June SIIA outlook is stage 0. Government windows are as in v1: W1 is 4–21 Sep, W2 22 Sep–9 Oct, W3 10–13 Oct, W4 14–15 Oct, W5 16–20 Oct, W6 21–25 Oct and W7 26 Oct–15 Nov. W0 is before 4 Sep. That covers Brunei's August advice, which is the first Brunei government ground truth.

## Coverage

Public rows by stage and country (v1 and v2 together). Brunei has none.

| Stage (date) | Indonesia | Malaysia | Singapore |
|---|---|---|---|
| 1 (4 Sep, includes August) | 20 | 6 | 1 |
| 2 (18 Sep) | 6 | 5 | 2 |
| 3 (9 Oct) | 2 | 2 | 2 |
| 4 (13 Oct) | 12 | 14 | 7 |
| 5 (16 Oct) | 4 | 3 | 11 |
| 6 (21 Oct) | 2 | 7 | 3 |
| 7 (26 Oct) | 6 | 2 | 3 |
| 8 (16 Nov) | 0 | 3 | 0 |

The gaps narrowed. Singapore stages 1 and 6 now have rows. Malaysia stages 2 and 7 have more. Indonesia stage 8 and Singapore stage 8 are still empty.

Government rows: Brunei 5, Indonesia 47, Malaysia 26, Singapore 23.

| Type | Brunei | Indonesia | Malaysia | Singapore |
|---|---|---|---|---|
| COOP-V | 1 | 11 | 10 | 5 |
| COOP-M | 0 | 2 | 1 | 1 |
| CONF-V | 0 | 12 | 6 | 3 |
| CONF-M | 0 | 1 | 0 | 0 |
| ENF-V | 0 | 2 | 1 | 3 |
| ENF-M | 0 | 10 | 0 | 6 |
| DOM | 4 | 9 | 8 | 5 |

## What the public did: codes by country (all rows)

Counts are rows mentioning each code. A row can carry several codes.

| Action | Indonesia | Malaysia | Singapore |
|---|---|---|---|
| demand government action | 24 | 14 | 5 |
| accountability (name, investigate, prosecute firms) | 16 | 14 | 5 |
| coping (masks, staying in, purifiers) | 6 | 5 | 9 |
| protest or petition | 6 | 2 | 1 |
| legal action | 4 | 3 | 1 |
| regional cooperation | 4 | 3 | 1 |
| boycott | 0 | 7 | 0 |
| rejected boycott | 0 | 2 | 0 |
| demand apology | 1 | 3 | 0 |
| apologise | 1 | 0 | 0 |
| mutual aid | 2 | 0 | 2 |
| denies responsibility (companies) | 0 | 0 | 4 |
| trade or energy measures | 0 | 1 | 1 |

| Blame | Indonesia | Malaysia | Singapore |
|---|---|---|---|
| Indonesian government | 34 | 12 | 2 |
| companies, unnamed | 11 | 8 | 3 |
| Indonesia in general (country, brands) | 0 | 9 | 0 |
| Indonesian companies | 5 | 1 | 0 |
| Singapore- or Malaysia-linked companies | 3 | 4 | 2 |
| Malaysian government | 0 | 4 | 0 |
| smallholders or farmers | 0 | 1 | 0 |
| Singapore government | 1 | 0 | 0 |

**Mean `anger_1to5`:**

| Country | Mean | Rows |
|---|---|---|
| Malaysia | 3.1 | 42 |
| Indonesia | 2.9 | 52 |
| Singapore | 1.7 | 29 |

By stage, with few rows per cell:
- Indonesia peaks at stage 5 (3.8: the Jakarta and Palangka Raya protests).
- Malaysia peaks at stages 2 and 4 (3.4) and stage 8 (3.7, readers mocking the apology).
- Singapore stays at 1–2 until stage 7 (2.7: Calvin Cheng and the opposition).

**Patterns:**
- **Indonesians blame their own government most, not foreigners.** They make the most demands, protest, sue (two lawsuits) and help each other.
- **Malaysians are angriest at Indonesia as a country or its brands.** They are the only ones to boycott, and they also turn on their own government and companies.
- **Singaporeans cope and lobby.** They queue for masks, petition for prosecutions and push widened eligibility. The one openly hostile voice was a former NMP.

## Government moves worth checking runs against

Things that really happened, in order. Each can be checked as yes or no in a run.

**Indonesia**
- Defers or declines foreign help:
  - 12 Oct, "We are still capable";
  - 19 Oct, it can cope;
  - agrees to Malaysia's offer, reported 21 Oct;
  - no deployment reported in any source.
- Officials blame nature (10 Oct) and then neighbours:
  - 19 Oct, the police chief suspects foreign parties;
  - 21 Oct, Prabowo's "insult" remarks;
  - a presidential adviser pushes back on Instagram.
- Energy pressure:
  - export threat, 22 Oct;
  - gas cut, 24 Oct;
  - electricity sales questioned, 26 Oct;
  - LNG re-export accusation, 29 Oct.
- Advises pilgrims not to transit through Singapore (by 3 Nov).
- Mass domestic enforcement:
  - suspects named, permits suspended and revoked;
  - foreign-backed firms counted (Singapore 9, Malaysia 8).
- At the same time, conciliatory voices: Luhut, Rosan, Meutya, the foreign ministry.
- Apology with "It is not our fault", 15 Nov.

**Malaysia**
- ASEAN route from August (with Brunei).
- Formal offer of help, 9 Sep.
- PM's phone call to Prabowo, 8 Oct.
- Royal and ministry school closures.
- Denies its firms are involved and blames farmers (16 and 21 Oct).
- Demands "effective action" at ASEAN, 22 Oct.
- Weighs but does not pass a haze law.
- Complains of "slight strain" with Singapore (early Nov).
- Cordial at the ASEAN meeting, 14 Nov.

**Singapore**
- Health measures: advisories; masks and shelters from 14 Oct.
- Legal and market pressure on firms:
  - notices, 16, 19 and 23 Oct;
  - SGX queries, banks and MAS;
  - meeting with the firms, 28 Oct;
  - the law amended, 4 Nov.
- Kept cordial towards Jakarta itself: offers of help, "respects sovereignty", the foreign minister's visit and task force.
- Two pointed replies with no country named: "honour commitments", 25 Oct; "resource nationalism", 26 Oct.

**Brunei**
- Only domestic advice, a whole-of-government statement and the ASEAN agreement with Malaysia.
- No statement aimed at Indonesia.

## Public reactions worth checking runs against

- Malaysian consumer boycott of Indonesian brands (Kahf, Indomie, Indocafe), from 10 Oct. Some voices rejected it.
- Malaysian mockery of the "oxygen" remark (12 Oct), and demands for an apology (Johor PH, Andrew Chen).
- Malaysian MPs calling for an ASEAN task force, compensation claims, a formal complaint and a haze law (15–21 Oct). One MP appealed to Prabowo in Javanese.
- Malaysian NGOs: embassy protest (4 Sep); march to Parliament (7 Oct); naming Malaysian-linked firms (5 Oct, 26 Oct, 12 Nov).
- Indonesians apologising online and asking neighbours to press Jakarta (12–22 Oct).
- Indonesian protests:
  - Jambi, 8 Oct;
  - South Sumatra;
  - Palangka Raya, 19 Oct;
  - Jakarta on Prabowo's anniversary, 20 Oct;
  - Greenpeace banners.
- Indonesian lawsuits: Pontianak class action against the President and others (17 Sep); 11 South Sumatra residents against timber firms.
- Indonesian mutual aid: Rakat safe houses, Muhammadiyah's Oxygen House.
- Singapore: mask queues with shelters barely used; PM.Haze and SG Climate Rally petition (16 Oct); calls to widen mask eligibility; a former NMP floating cutting Indonesia's internet; the Workers' Party asking for energy diversification.
- Companies denying responsibility (First Resources, APP, Golden Agri, Wilmar, Kencana).

## Who acted: an actor inventory for possible new agents

| Country | Actor types that visibly acted (rows) | Examples |
|---|---|---|
| Indonesia | public 17, NGO 20 (+2 with public), commentators 8, politicians 3, human rights commission 1, business 1 | affected parents and teachers in Kalimantan and Sumatra; Walhi, Greenpeace Indonesia, Pantau Gambut, Jikalahari, LBH legal aid, Rakat; academics (UGM, UI); ex-minister Lutfi; Komnas HAM |
| Malaysia | public 25, politicians 9, NGOs 5, commentators 3 | Serian residents, parents, online commenters; MPs Syed Saddiq, Lim Guan Eng, Ali Biju, Kelvin Yii, Syerleena, Kalam Salan; Greenpeace Malaysia, HARAM |
| Singapore | public 14, companies 4, commentators 4, NGOs 3, business 3 | mask-queue residents, hawkers; PM.Haze, SG Climate Rally, Red Cross, Singapore Environment Council; listed plantation firms; banks; SIIA; ex-NMP Calvin Cheng |
| Governments | several voices each | Indonesia: President, energy minister, police chief, communications chief, foreign ministry, investment minister, economic council. Malaysia: PM, foreign, environment and deputy environment ministers, King and Johor Regent. Singapore: PM, SM Shanmugam, environment, foreign and energy ministers |

## Corrections to earlier material

- The march to Malaysia's Parliament was on 7 Oct, not in November.
- Singapore's PSI peak came after 14 Oct, not on 9 Oct. The season's PM2.5 high was 288, on 14 Oct.
- The Bernama runner is a woman, Syahirah Atikah.
- The Brunei workplace notice came from SHENA.
- The 22 Oct protest at China's embassy in Jakarta appears in no fetched text. It is not in the CSVs.
- The national police chief changed between September (Listyo Sigit Prabowo) and October (Suyudi Ario Seto).
- Bahlil's LNG re-export claim was made on 29 Oct. The v1 government row that dates it to 26 Oct is kept as it was.
- Indonesia's acceptance of help remains ambiguous (forecast target G1):
  - approved, 15 Oct;
  - "can cope", 19 Oct;
  - "agreed" to Malaysia's offer, 21 Oct;
  - "not yet taken up", 22 Oct;
  - Singapore said on 3 Nov that Indonesia did not require help.

## Limits

- These rows are what English, Malay and Indonesian news chose to report. There is no social media scraping, and the reader comments are a few anonymous voices.
- Brunei's public is absent. Singapore's public is mostly mask queues.
- Some dates are approximate. Each is marked in `date_note`.
- `anger_1to5` and all codes are my judgement.
- Leads seen only as headlines or one-line mentions, worth saving by hand:
  - Malaysiakini, "'Phone diplomacy's not enough': S'pore minister meets Prabowo as thousands protest haze";
  - Malaysiakini, "Govt widens electricity bill subsidy to 800kWh due to hot weather, haze";
  - Malaysiakini, "Wan Saiful urges haze compensation fund";
  - The Straits Times, "Malaysia's haze frustration boils over school closures";
  - The Jakarta Post, "Singapore reaches out to cool diplomatic row" and "Singapore embassy rejects claims of meeting with Indonesian figures";
  - Reuters, the pilgrim advisory and the MSCI claim;
  - the 19 not-fetched sources listed in `research_news_sources/_fulltext/index.csv` (SCMP above all).

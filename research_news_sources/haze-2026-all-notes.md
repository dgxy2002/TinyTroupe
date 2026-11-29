# 2026 Southeast Asian transboundary haze: news notes on reactions in Singapore, Malaysia, Indonesia and Brunei

Compiled 28 November 2026 from web searches and article fetches covering about late June to mid-November 2026, with most material from August to November.

## What's in here

```
haze-2026-md/
├── README.md                 ← this file
├── reactions-overview.md     ← synthesis by country, with cross-country patterns
├── timeline.md               ← dated event list linked to the notes
├── singapore/   (8 notes)
├── malaysia/    (8 notes)
├── indonesia/   (9 notes)
├── brunei/      (4 notes)
└── regional/    (4 notes: SIIA outlook, MY–BN talks, cross-country residents, ASEAN meetings)
```

Each note covers one event or theme and usually draws on several articles. Every note has the same structure:

- **YAML front matter:** `event_date`, `countries`, `actors`, `reaction_types`, and a `sources` list giving outlet, headline, date, URL and **access level**.
- **Summary:** what happened.
- **Reactions:** grouped as Government, Organisations and Public.
- **Key quote:** at most one short quote, attributed.
- **Notes:** caveats, discrepancies between sources, and links to related files.

## Important: these are notes, not copies of the articles

News articles are copyrighted, so the files **do not reproduce article text**. They contain:

- summaries and paraphrases in my own words,
- facts, figures and attributions (who said or did what, and when),
- at most one short quote per source (under 15 words),
- the link to each original article, so you can read and cite the primary text.

If you need verbatim text for analysis (for example discourse or sentiment work), go to the original articles at the links provided.

## Access levels (check before citing)

The `access` field shows how much of each source was actually read:

- **full text read:** the article page was fetched and read in full.
- **search excerpt only:** only the search snippets were seen. Several sites (The Jakarta Post, SCMP, Malaysiakini) are paywalled, and some pages (Mongabay Indonesia, The Online Citizen) could not be fetched.
- **Indonesian / Malay:** sources marked as such were summarised into English from snippets in those languages.

Check details from "excerpt only" sources against the original before quoting them in your own work.

## Coverage gaps

- **Brunei:** Almost all available coverage is official advisories and air-quality bulletins from the Borneo Bulletin. Little was found on public or civil-society reactions in Brunei.
- **Indonesian-language press:** Kompas, Tempo, Detik and others were covered only lightly, mainly through Mongabay Indonesia, Katadata and NU Online.
- **Social media:** Online reactions appear only as reported by news outlets. No platforms were scraped directly.
- **Company responses:** The firms named by Singapore or by NGOs are mostly reported as attending meetings or "pledging cooperation". Their own statements were not collected.

## Suggested uses

- Filter notes by `reaction_types` or `actors` in the front matter, for example to compare how governments and civil society responded.
- Use `timeline.md` for sequencing and `reactions-overview.md` as a starting summary.

## Full texts fetched and read (2026-11-28/29)

Every source URL was fetched once with a plain request (no paywall or block circumvention) into `_fulltext/` (gitignored: copyrighted article text, kept only on this machine). `_fulltext/index.csv` lists each URL with its result: 83 full articles, 29 short news items (full), 7 paywall teasers (opening paragraphs; The Jakarta Post), 19 not fetched (SCMP, Khaleej Times, Business Today, Daily Sun, Mongabay English blocked; NEA, theSun, UKAS pages with no text; one dead link), plus 2 links the first pass missed (Thairath, Malay Mail), fetched afterwards. Malaysiakini pages include readers' comments.

All fetched texts were read in full on 2026-11-29. Each note's `access` field now says what was actually read, and notes that changed have a section "Checked against the full texts (2026-11-29)". Corrections: the Malaysian march to Parliament was on 7 Oct; Singapore's PSI peak was after 14 Oct, not on 9 Oct; the runner in the Bernama feature is a woman (Syahirah Atikah); the Brunei workplace notice came from SHENA; the 22 Oct China-embassy protest is unverified. A backup of the notes before these edits is not kept in the repo.

Still missing: the Malaysian consumer boycott (#BoikotKahf, Indocafe, Sosro, Kara), covered in `research_questions/haze_ground_truth_stages1_4.csv` from earlier reading but not in these notes; Singapore and Brunei public reaction beyond the mask queues; companies' own statements beyond short replies.



# Overview: how the four countries reacted

This is a synthesis of the per-article notes in this folder. Each claim can be traced to the files listed.

## Singapore: from health measures to corporate prosecution

- **State:** First came routine Haze Task Force measures: advisories, purifiers in schools, MOM workplace guidance (Sep). Then came scaled-up welfare measures: N95 distribution and haze shelters (Oct). Last came legal action against companies: Wong's warning, notices to 20 firms, ministers summoning executives, and a tenfold increase in THPA penalties passed on 4 November.
- **Tone towards Indonesia:** Cooperative towards the government and hard on companies. Ministers repeatedly offered help and said they were acting in line with Prabowo's crackdown. The one sharp public rebuke (Shanmugam, 19 Oct) was aimed at the "oxygen" remark. Singapore responded to the gas cut without naming Indonesia.
- **Public:** Long queues for masks and little use of shelters. Pharmacies sold out of N95s, and clinic visits rose. Business worried about Singapore's image as an events hub during the F1.
- Files: `singapore/*`

## Malaysia: hardest hit, leaning on diplomacy, under pressure to legislate

- **State:** The most severe local impacts were a state of emergency in Serian (API above 500), hundreds of Sarawak school closures, and closures across the peninsula affecting more than 2 million students. The monarchy stepped in directly: the King set the API threshold for closing schools and the Johor Regent decreed closures. Anwar phoned Prabowo, cloud seeding ran almost daily, and Malaysia took the issue to ASEAN.
- **Tone towards Indonesia:** Firm but diplomatic ("effective action" demanded at ASEAN). The government rejected NGO claims about Malaysian firms and preferred diplomacy to a Singapore-style law.
- **Civil society:** The most active advocacy came from Malaysia: an embassy protest, a march to Parliament, and Greenpeace research naming Malaysian-linked groups. It pushed the government to look at Malaysian companies, not only at Indonesia.
- Files: `malaysia/*`, `regional/2026-08-22`

## Indonesia: source country, mixed messages

- **State:** Large firefighting operation (71,000 firefighters, 16 deaths among them). The government declined to declare a national disaster. Defensive messaging followed: the "oxygen" remark, Prabowo's "insult" warning, and a gas export cut widely read as retaliation. At the same time a legal crackdown proceeded: 17 concessions revoked, 104 companies investigated. It ended with a formal apology at the ASEAN Summit on 15 November.
- **Public and civil society:** Far more severe exposure (hazardous readings, more than 100,000 ISPA cases in Kalimantan). Mutual aid (Rakat safe houses, Muhammadiyah Oxygen House), a citizen class action in Pontianak, and NGO criticism of nationalist rhetoric and weak corporate enforcement. Some ordinary Indonesians apologised online to neighbours and asked them to keep up the pressure.
- Files: `indonesia/*`

## Brunei: technocratic and public-health led

- **State:** Agency advisories (MOH, JASTRe, Meteorological Department), a three-ministry joint statement, PM2.5 added to the PSI, five PSI updates a day, workplace reminders, and home-based learning in schools. No public statements aimed at Indonesia. Its diplomatic position went through the Malaysia–Brunei ALC-27 agreement to use ASEAN mechanisms.
- **Coverage gap:** Very few public or civil-society reactions from Brunei appear in the English-language press found here.
- Files: `brunei/*`, `regional/2026-08-22`

## Patterns across countries

1. **Companies became the target.** Singapore, Malaysian NGOs and later Prabowo himself all put corporate responsibility at the centre.
2. **ASEAN was the shared forum.** Malaysia and Brunei (Aug), Malaysia (Oct) and Singapore as 2027 chair (Nov) all pointed to the ASEAN agreement and the coordination centre in Indonesia.
3. **What officials said differed from what people did.** Indonesian officials were defensive while many Indonesian citizens apologised. Malaysian officials were diplomatic while Malaysian NGOs pushed hard on accountability.
4. **The haze spilled into energy.** The gas export cut brought the haze into energy-security politics between Indonesia and Singapore.

## Added after reading the full texts (2026-11-29)

- **Indonesia's escalation went further than the gas cut.** The police chief said foreign parties from neighbouring countries were suspected (19 Oct); a presidential adviser (Ignasius Jonan) and an ex-minister (Lutfi) pushed back online; Bahlil also questioned electricity sales and accused Singapore of re-exporting LNG (29 Oct); Indonesia warned pilgrims not to transit through Singapore (by 3 Nov). Other ministers de-escalated at the same time (Luhut, Rosan, Meutya, the foreign ministry), so Indonesia spoke with several voices.
- **Help was offered early and never used.** Malaysia's formal offer went in on 9 Sep; Jakarta deferred it because the fires were not a national disaster, said on 19 Oct it could cope, and Malaysia reported on 21 Oct that Indonesia had agreed to accept. No deployment is reported.
- **Malaysia's government blamed farmers and defended its firms** ("most of the fires in Kalimantan are caused by farmers"), while its MPs from both sides asked for a law, compensation claims and a formal complaint, and NGOs kept naming Malaysian-linked groups. Malaysia also said Singapore's company actions caused "some slight strain" with Singapore.
- **Singapore's pressure ran through markets, not only law:** SGX queries, bank questions, MAS supervision, the Singapore Environment Council's green-label restriction on APP, retailers watching (FairPrice). Companies replied by denying responsibility.
- **Singapore's public:** masks in heavy demand, shelters barely used, a civil-society petition (PM.Haze, SG Climate Rally), requests to widen mask eligibility, and one prominent hostile voice (former NMP Calvin Cheng on cutting Indonesia's internet).
- **Indonesian public:** mutual aid (Rakat, Muhammadiyah), protests in Jambi, South Sumatra, Palangka Raya and Jakarta, two lawsuits (Pontianak class action against the President and others; 11 South Sumatra residents against three timber firms), and online apologies to neighbours.
- **Brunei:** still no public reaction found; the government's actions were all domestic advice plus the ASEAN agreement with Malaysia.
- Structured rows for all of this are in `research_questions/haze_ground_truth_v2_public.csv` and `haze_ground_truth_v2_government.csv`; summary in `research_questions/haze_ground_truth_v2.md`.



# Timeline: 2026 Southeast Asian transboundary haze (Singapore, Malaysia, Indonesia, Brunei)

Dates are 2026. Each entry names the actor and what they did. File names point to the detailed notes.

## Before the episode

| Date | Country | What happened | File |
|---|---|---|---|
| 7 May | SG | Grace Fu warns that a possible "Godzilla El Niño" could bring severe regional haze later in the year | singapore/…diplomacy… |
| 24 Jun | Regional | SIIA raises its Haze Outlook 2026 to red for BN, ID, MY and SG | regional/2026-06-24 |
| 9 Jul | Regional | ASEAN sub-regional haze ministers meet in Bali and note an 86% rise in hotspots | regional/2026-06-24 |
| 30 Jul | ID | BMKG forecasts peak fire risk in August–September | indonesia/2026-08-24 |
| 3 Aug | Regional | ASMC raises southern ASEAN to Alert Level 2 | regional/2026-06-24 |

## August: Borneo first

| Date | Country | What happened | File |
|---|---|---|---|
| Early–mid Aug | MY/ID | Smoke from West Kalimantan crosses into Sarawak. Pekanbaru air reaches very unhealthy | indonesia/2026-09 |
| 18 Aug | BN | Haze begins in Brunei | brunei/2026-08-30 |
| 21–22 Aug | MY/BN | Anwar and the Sultan agree at ALC-27 to take the haze to ASEAN | regional/2026-08-22 |
| 21 Aug | ID | An Indonesian lawmaker tells Malaysia and Singapore "You have plantations here too" (Jakarta Globe, cited in the Greenpeace memorandum) | malaysia/2026-09-04_ngo |
| 22–25 Aug | ID | BNPB updates; more than 24,000 firefighters deployed; Prabowo visits fire zones | indonesia/2026-08-24 |
| 24 Aug | ID/MY | Greenpeace Indonesia and Malaysia call for faster, more transparent action | malaysia/2026-11-12 |
| 25 Aug | MY/ID | Indonesia lets Malaysian aircraft seed clouds in its airspace along the border | malaysia/2026-08-26 |
| 26 Aug | MY | MOE stops outdoor school activities where the API is above 100 | malaysia/2026-08-26 |
| 27 Aug | ID | Volunteer firefighter Akhmad Rizani dies after breathing problems | indonesia/2026-09 |
| 30–31 Aug | BN | Joint agency advisory; visibility falls to 2 km | brunei/2026-08-30 |

## September: Sarawak emergency, Singapore unhealthy

| Date | Country | What happened | File |
|---|---|---|---|
| 1 Sep | BN | Three-ministry joint statement; PM2.5 added to the PSI | brunei/2026-09-01 |
| 2 Sep | BN | MOH expands advice; IBTE publishes its haze plan | brunei/2026-09-01, 2026-09-05 |
| 2–3 Sep | ID | Environment Minister Jumhur: 21 firms sealed; 335 companies indicated for deliberate burning | indonesia/2026-08-24 |
| 4 Sep | MY | The King consents to an emergency in Serian (API above 500) | malaysia/2026-09-04_serian |
| 4 Sep | MY | Greenpeace Malaysia and HARAM protest at the Indonesian Embassy in KL | malaysia/2026-09-04_ngo |
| 4 Sep | SG | PSI 101, the first unhealthy reading since 2023. Haze Task Force measures start | singapore/2026-09-04 |
| 5 Sep | BN | All four districts unhealthy. Workplaces told to step up precautions | brunei/2026-09-05 |
| 5 Sep | ID | Indonesia says it is stepping up ASEAN coordination | indonesia/2026-08-24 |
| 7 Sep | MY | Fadhlina says parents may keep children home | malaysia/2026-08-26 |
| 7–11 Sep | MY | 647 Sarawak schools closed | regional/2026-09 |
| 9 Sep | MY | Formal offer of firefighting help sent to Jakarta | malaysia/2026-10-21 |
| Early Sep | BN | Schools move to home-based learning | brunei/2026-09 |
| 17 Sep | ID | Tim Hukum Nafas Kalbar files a class action in Pontianak | indonesia/2026-09 |
| 18 Sep | ID | Police: 219 cases, 162 suspects, 95 corporations under investigation | indonesia/2026-09 |
| 24 Sep | ID | Prabowo meets 22 experts and agrees to a new peatland agency | indonesia/2026-10-12 |
| 25 Sep | MY | Government says it is considering a special haze law | malaysia/2026-10-21 |

## October: the crisis peaks and becomes a diplomatic row

| Date | Country | What happened | File |
|---|---|---|---|
| 5 Oct | Regional | Greenpeace and Pantau Gambut name 20 entities, including Malaysian and Singaporean firms | malaysia/2026-11-12 |
| 7 Oct | MY | About 40 marchers (Greenpeace Malaysia, HARAM) take haze-law demands to Parliament; eight MPs receive them | malaysia/2026-10-21 |
| 7–9 Oct | MY | Johor Regent's decree, the King's API 150 rule, closures across the peninsula | malaysia/2026-10-09 |
| 8 Oct | MY | Anwar phones Prabowo and steps up cloud seeding | malaysia/2026-10-08 |
| 9 Oct | SG | PSI 192 on the F1 weekend. HTF readies N95 distribution | singapore/2026-10-14 |
| 9–11 Oct | SG | F1 Grand Prix runs in unhealthy air | singapore/2026-10-09 |
| 10 Oct | SG | Grace Fu offers Indonesia's environment minister help | singapore/…diplomacy… |
| 10 Oct | ID | Syahganda's "oxygen" remark | indonesia/2026-10-10 |
| 12 Oct | ID | Prabowo orders tougher firefighting. No national disaster declared | indonesia/2026-10-12 |
| 12 Oct | MY | FM Mohamad says Malaysia will raise the haze at the ASEAN FM meeting | regional/2026-11-14 |
| 12 Oct | ID | A Jakarta doctor posts an apology to Malaysians and Singaporeans | indonesia/2026-10-22 |
| 14 Oct | SG | PSI enters very unhealthy. N95 distribution and haze shelters open | singapore/2026-10-14 |
| 14 Oct | SG | 24-hour PSI passes 200 for the first time (203, west, 9pm); PM2.5 season high 288 | singapore/2026-10-14 |
| 15 Oct | SG | PM Wong says Singapore is looking into the companies responsible | singapore/2026-10-15 |
| 15 Oct | MY | MPs Lim Guan Eng and Ali Biju call for an ASEAN task force, compensation claims and a formal complaint to Indonesia | malaysia/2026-10-21 |
| 16 Oct | SG | NEA serves preventive notices on 7 Indonesian companies (3 more on 19 Oct) | singapore/2026-10-23 |
| 16 Oct | MY | MOH sets the API 200 closure rule. Government says no Malaysian firms are implicated | malaysia/2026-10-09, 2026-10-21 |
| 16 Oct | SG | PM.Haze and SG Climate Rally launch a petition for prosecutions under the haze law | singapore/2026-10-14 |
| 19 Oct | SG | Shanmugam rebukes the oxygen remark. SGX queries seven listed firms | singapore/2026-10-19 |
| 18–19 Oct | SG | Singapore Environment Council restricts APP's green label; banks question borrowers | singapore/2026-10-19 |
| 19 Oct | ID | Police chief Suyudi: foreign parties from neighbouring countries suspected. Dudung: Indonesia can manage without help | indonesia/2026-10-21 |
| 21 Oct | ID | Prabowo's "insult" remarks at the cabinet meeting | indonesia/2026-10-21 |
| 21 Oct | MY | Dewan Rakyat debates a haze law. Malaysia and Indonesia explore an MoU | malaysia/2026-10-21 |
| 21 Oct | MY | Deputy minister: Indonesia has agreed to accept Malaysia's help; "most of the fires in Kalimantan are caused by farmers" | malaysia/2026-10-21 |
| 22 Oct | ID | Bahlil threatens gas curbs (a reported protest at China's embassy in Jakarta is unverified) | indonesia/2026-10-24, 2026-10-21 |
| 22 Oct | MY | Kurup says Malaysia will demand effective action from Indonesia | malaysia/2026-10-21 |
| 23 Oct | SG | NEA serves THPA notices on 10 Singapore-registered firms. Second mask distribution | singapore/2026-10-23, 2026-10-14 |
| 23 Oct | ID | Police name 11 corporations as suspects | indonesia/2026-10-23 |
| 24 Oct | ID | Pipeline gas to Singapore cut by 31 MMSCFD | indonesia/2026-10-24 |
| ~26 Oct | MY/ID | WALHI links 21 Malaysian-connected firms to fires | malaysia/2026-11-12 |
| 26–27 Oct | ID/SG | Bahlil defends the cut. Wong and Tan See Leng respond | indonesia/2026-10-24 |
| 26–27 Oct | ID | Bahlil also reconsidering electricity sales to Singapore; Luhut: "Why would we fight with Singapore?" | indonesia/2026-10-24 |
| 27 Oct | SG/ID | Balakrishnan meets Arrmanatha in Jakarta. Fu announces a THPA review | singapore/…diplomacy…, 2026-10-23 |
| 28 Oct | SG | Three ministers meet the 10 firms | singapore/2026-10-23 |
| 28 Oct | SG/ID | Balakrishnan meets Prabowo; joint task force agreed during the 27–29 Oct visit | singapore/…diplomacy… |
| 29 Oct | ID | Rosan says Singapore investment is intact | indonesia/2026-10-24 |
| 29 Oct | ID | Police name 20 corporate suspects (4 foreign-owned); Bahlil alleges Singapore re-exports Indonesian LNG | indonesia/2026-10-23, 2026-10-24 |

## November: legislation, apology, haze clears

| Date | Country | What happened | File |
|---|---|---|---|
| 3 Nov | SG | Fu pledges to push the haze agenda as 2027 ASEAN chair | singapore/…diplomacy… |
| By 3 Nov | ID | Indonesia warns Muslim pilgrims to avoid transiting through Singapore (Reuters; date not given) | singapore/…diplomacy… |
| 4 Nov | SG | Parliament passes THPA amendments (fines up to S$20m) | singapore/2026-11-04 |
| 5 Nov | MY | Malaysia reaffirms it prefers diplomacy | malaysia/2026-10-21 |
| Early Nov | MY | Deputy minister: Singapore's moves caused "some slight strain" in Malaysia–Singapore relations | malaysia/2026-10-21 |
| 12 Nov | Regional | ASMC: no transboundary smoke haze in the southern region | indonesia/2026-11-15 |
| 12–13 Nov | MY/ID | Greenpeace report links Genting, IOI and KLK to fire-affected concessions | malaysia/2026-11-12 |
| 14 Nov | Regional | ASEAN FMs urge the haze control centre to start operating quickly | regional/2026-11-14 |
| 15 Nov | ID | Prabowo apologises to Singapore and Malaysia at the 49th ASEAN Summit | indonesia/2026-11-15 |

## Checked against the full texts (2026-11-29)

Rows marked above were added or corrected after reading the fetched articles. The year's peak was not 9 October: the 24-hour PSI first passed 200 on 14 October. The Malaysian march to Parliament was on 7 October, not in November. The China-embassy protest (22 October) is not in any fetched text. Dates for the pilgrim advisory and Calvin Cheng's internet remark are not given in the sources.



# ===== SINGAPORE =====



<!-- file: singapore/2026-09-04_haze-task-force-measures.md -->

---
title: "Singapore's PSI enters the unhealthy range; Haze Task Force agencies roll out measures"
event_date: 2026-09-04
countries: [Singapore]
actors: [NEA, Haze Task Force, MOH, MOE, ECDA, MOM, MINDEF/SAF, MHA, LTA, Sport Singapore, People's Association, MPA, Singapore Red Cross]
reaction_types: [public-health advisory, school measures, workplace guidance, community measures]
sources:
  - outlet: National Environment Agency (press release)
    title: "Singapore government agencies implement measures to mitigate impact of haze"
    date: 2026-09-04
    url: https://www.nea.gov.sg/media/news/news/index/singapore-government-agencies-implement-measures-to-mitigate-impact-of-haze-Aug2026
    access: full text read by the original researcher; could not be re-fetched 2026-11-28 (no text extracted)
  - outlet: Maritime and Port Authority of Singapore
    title: "Port Marine Notice No. 110 of 2026 – Haze Alert, 24-hour PSI >100"
    date: 2026-09-04
    url: https://www.mpa.gov.sg/api/media/8f266376-e4cc-49ff-bb10-6c5e10fa27e9/PMN-110-of-2026---Haze-Advisory-PSI-100-and-above.pdf
    access: full text read (fetched 2026-11-28, _fulltext/text/107.md)
  - outlet: Malay Mail (citing The Straits Times)
    title: "Singapore haze tips air quality into unhealthy range for first time since 2023"
    date: 2026-09-04
    url: https://www.malaymail.com/amp/news/singapore/2026/09/04/singapore-haze-tips-air-quality-into-unhealthy-range-for-first-time-since-2023/233833
    access: full text read (fetched 2026-11-28, _fulltext/text/140.md)
  - outlet: Thairath Online
    title: "Singapore Steps Up Response to Haze and Heatwave; Red Cross Distributes Air Purifiers to Vulnerable Groups"
    date: 2026-09-07
    url: https://en.thairath.co.th/news/foreign/2957950
    access: full text read (fetched 2026-11-28, _fulltext/text/139.md)
retrieved: 2026-11-28
---

# Singapore's PSI enters the unhealthy range; Haze Task Force agencies roll out measures

## Summary

At 7am on 4 September 2026, the 24-hour PSI in Singapore's central region reached 101. That put it in the "Unhealthy" band for the first time because of haze since 8 October 2023. The same day, the National Environment Agency (NEA) started daily evening haze advisories with a 24-hour PSI forecast. The inter-agency Haze Task Force (HTF), which NEA chairs and which has 28 member agencies, activated its action plans.

## Reactions

### Government

| Agency | What it did or advised |
|---|---|
| NEA / Haze Task Force | Started daily advisories with a PSI forecast. Published readings on haze.gov.sg, nea.gov.sg and the myENV app. Promised further advisories if conditions worsened. |
| Ministry of Health | Hospitals and long-term care providers to use air purifiers, fans and coolers. Public hospitals monitor patients. N95 masks advised only for long outdoor exposure at very high PSI. Vulnerable people should avoid outdoor activity above PSI 200. N95s not needed for short exposure such as commuting. |
| Ministry of Education | Every classroom in primary, secondary, JC, Millennia Institute, MOE Kindergarten and SPED schools already had air purifiers. Schools stayed open and national exams went ahead, with candidates moved to purifier-equipped rooms when the PSI was unhealthy. |
| ECDA (preschools) | Cut back prolonged outdoor and strenuous activity. Children with chronic heart or lung conditions were exempted from outdoor activity. Every preschool has at least one room with an air purifier. |
| Ministry of Manpower | Employers urged to reduce strenuous outdoor work, protect vulnerable and chronically ill workers, and give rest breaks, water and protective equipment. |
| MINDEF/SAF and MHA Home Team | Training and outdoor activity adjusted to PSI and PM2.5 readings. |
| LTA | Motorists told to switch on headlights in low visibility. |
| Sport Singapore | Organisers to monitor air quality and make their own risk decisions. Facilities stay open. |
| People's Association | Community activities follow the PSI forecast. Air-conditioned rooms at community clubs put on standby as shelters if the PSI goes above 200. |
| Maritime and Port Authority | Port Marine Notice 110 warned shipping, harbour craft and pleasure craft that visibility in the Singapore Strait could fall sharply. It also pointed operators to MOM's haze guidelines for employers. |

### Organisations

- **Singapore Red Cross** (reported 7 Sept by Thairath): gave air purifiers to vulnerable groups and N95 masks to staff and volunteers working outdoors in the haze.

### Public

None of these sources report individual public reactions. See `2026-10-14_n95-masks-shelters-public.md` for that.

## Notes

- The first response came mainly through advisories and adjusted routines, with no closures. Schools were kept open on purpose, relying on the air purifiers installed in classrooms.

## Checked against the full texts (2026-11-29)

- Malay Mail (full): PSI 101 in the central region at 7am on 4 Sep; the Meteorological Service had warned on 1 Sep; the Haze Task Force told The Straits Times on 24 Aug it had stepped up awareness efforts.
- Thairath (full): the Red Cross reached about 700 people. About 200 seniors over 70 living alone received air purifiers and heat-and-haze kits plus **three months of electricity bill support**; 500 others received health kits.
- The NEA press release could not be re-fetched (no text in the page).



<!-- file: singapore/2026-10-09_formula-one-grand-prix-under-haze.md -->

---
title: "Singapore Grand Prix goes ahead under unhealthy haze"
event_date: 2026-10-08 to 2026-10-11
countries: [Singapore]
actors: [Singapore Tourism Board, Singapore GP Pte Ltd, FIA, Haze Task Force, spectators]
reaction_types: [event contingency planning, business/economic concern]
sources:
  - outlet: Bernama
    title: "Singapore Gears Up For Grand Prix Under A Cloud Of Haze"
    date: 2026-10-09
    url: https://bernama.com/en/news.php?id=2617934
    access: full text read (fetched 2026-11-28, _fulltext/text/108.md)
  - outlet: Al Jazeera
    title: "Malaysia shuts schools as haze from Indonesian fires chokes Southeast Asia"
    date: 2026-10-09
    url: https://www.aljazeera.com/news/2026/10/9/malaysia-shuts-schools-as-haze-from-indonesian-fires-chokes-southeast-asia
    access: full text read (fetched 2026-11-28, _fulltext/text/071.md)
  - outlet: New Straits Times (Reuters)
    title: "Singapore Grand Prix entertainment may be curbed if haze worsens, FIA says"
    date: 2026-10-08
    url: https://www.nst.com.my/amp/sports/motor-sports/2026/10/1550795/singapore-grand-prix-entertainment-may-be-curbed-if-haze
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/109.md)
  - outlet: South China Morning Post
    title: "Cloudy outlook? How haze crisis is testing Singapore's events economy"
    date: 2026-10 (mid-October)
    url: https://scmp.com/week-asia/health-environment/article/3370882/cloudy-outlook-how-haze-crisis-testing-singapores-events-economy
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
retrieved: 2026-11-28
---

# Singapore Grand Prix goes ahead under unhealthy haze

## Summary

The Formula One Singapore Grand Prix ran from 9 to 11 October 2026, while all five regions of Singapore had unhealthy PSI readings. At 6pm on 9 October the 24-hour PSI was 192 in the central region, 187 in the west, 167 in the south, 166 in the east and 135 in the north. Organisers and the government decided to hold the race, with contingency plans scaled to the PSI.

## Reactions

### Government

- **Singapore Tourism Board** said it was monitoring the haze with promoter Singapore GP Pte Ltd and the Haze Task Force. It had a contingency plan for different PSI and PM2.5 levels, and agencies would assess the situation with the promoter before changing anything.
- On the eve of the race, the government warned that readings could go above 200 into the "very unhealthy" range (reported by GPFans).

### Organisations

- **Singapore GP (promoter):** Executive director Adam Firth said there were no plans yet to change the entertainment programme, and that any changes would be announced through official channels. Planned on-site measures were updates for attendees, medical teams on standby and N95 masks if needed.
- **FIA:** The governing body said some outdoor activities such as entertainment might be restricted if the haze worsened, but the race itself would not be (Reuters via NST). In the similar 2019 haze, organisers had first aid ready and gave out N95 masks.
- Organisers told AFP they would race as planned, with masks and extra medical staff available.

### Public / visitors

- SCMP interviewed an Australian fan who had flown in for the race. She said the haze hid the skyline she had expected and made the heat and humidity worse. SCMP's broader argument was that repeated haze could weaken Singapore's appeal as an events hub.

## Key quote

Organisers described the haze as "not a threat" to the race (Al Jazeera).

## Notes

- Correction (2026-11-29): 9 October was not the year's peak. The 24-hour PSI first passed 200 at 9pm on 14 October (203 in the west) and later reached 226 in the central region; the one-hour PM2.5 high of the season was 288 (west, 3pm, 14 October). See `2026-10-14_n95-masks-shelters-public.md`.



<!-- file: singapore/2026-10-10_diplomacy-offers-of-help-and-asean-chair.md -->

---
title: "Singapore's diplomatic track: offers of help, foreign minister talks in Jakarta, and the 2027 ASEAN chair pledge"
event_date: 2026-10-10 to 2026-11-03
countries: [Singapore, Indonesia]
actors: [Grace Fu, Indonesian Environment Minister Jumhur Hidayat, Foreign Minister Vivian Balakrishnan, Indonesian Foreign Minister Arrmanatha Nasir]
reaction_types: [offers of assistance, bilateral diplomacy, ASEAN institution-building]
sources:
  - outlet: Mothership
    title: "Grace Fu: haze, Indonesia"
    date: 2026-10-10
    url: https://mothership.sg/2026/10/grace-fu-haze-indonesia/
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/111.md)
  - outlet: The Jakarta Post
    title: "Indonesia, Singapore to work together on regional haze"
    date: 2026-10-28
    url: https://www.thejakartapost.com/world/2026/10/28/indonesia-singapore-to-work-together-on-regional-haze
    access: opening paragraphs only (paywall; fetched 2026-11-28, _fulltext/text/112.md)
  - outlet: The Star (Reuters)
    title: "Singapore will push for stronger action against transboundary haze as ASEAN chair in 2027, says minister"
    date: 2026-11-03
    url: https://www.thestar.com.my/news/world/2026/11/03/singapore-will-push-for-stronger-action-against-transboundary-haze-as-asean-chair-in-2027-says-minister
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/113.md)
  - outlet: Mothership
    title: "S'pore to help establish regional haze control centre in Indonesia as 2027 Asean chair"
    date: 2026-11-03
    url: https://mothership.sg/2026/11/spore-haze-centre-indonesia-asean/
    access: full text read (fetched 2026-11-28, _fulltext/text/114.md)
  - outlet: Bernama
    title: "Singapore To Boost ASEAN Haze Agreement Under 2027 Chairmanship"
    date: 2026-11-03
    url: https://bernama.com/tv/news.php?id=2629529
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/115.md)
  - outlet: South China Morning Post
    title: "Singapore eyes regional haze control centre in Indonesia as Asean chair"
    date: 2026-11-03
    url: https://www.scmp.com/news/asia/southeast-asia/article/3373091/singapore-eyes-regional-haze-control-centre-indonesia-asean-chair
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
retrieved: 2026-11-28
---

# Singapore's diplomatic track: offers of help, foreign minister talks in Jakarta, and the 2027 ASEAN chair pledge

## Summary

While pursuing companies, Singapore kept a cooperative approach towards the Indonesian government.

- **10 Oct:** Speaking to media at Our Tampines Hub, Grace Fu said she had been in touch with Indonesian Environment Minister Jumhur Hidayat. She said Singapore stood ready to help and praised his efforts to contain the fires.
- **27 Oct:** Foreign Minister Vivian Balakrishnan met Indonesian Foreign Minister Arrmanatha Nasir in Jakarta. The meeting came during a tense period over the haze and Indonesia's gas export cut (see `indonesia/2026-10-24_gas-export-cut-row.md`). In a joint statement after their talks, Arrmanatha described Indonesia's good-neighbour foreign policy as one of shared responsibility and respect.
- **3 Nov:** In Parliament, Fu said that as ASEAN chair in 2027 Singapore would push for stronger implementation of the ASEAN Agreement on Transboundary Haze Pollution. It would also help set up the ASEAN Coordinating Centre for Transboundary Haze Pollution Control in Indonesia. She noted that Indonesia had said it could handle the fires, and that Singapore's offered help included support for firefighters and for cloud seeding operations, under the environmental cooperation agreement the two countries signed in June 2026. Singapore would also tell other members how it intends to act against companies responsible for the haze.

## Reactions

### Government (Singapore)

- Singapore positioned itself as a partner ready to help where it was needed and welcome, and kept its sharper criticism for companies.

### Government (Indonesia)

- Arrmanatha said differences should be resolved constructively and respectfully.

## Key quote

Arrmanatha said the relationship was "mature enough to speak candidly, especially when we differ" (The Jakarta Post).

## Notes

- SCMP reported that the regional coordination centre will come into force only after six ASEAN members ratify the agreement establishing it.
- In May 2026, before the episode, Fu had already warned that a possible "Godzilla El Niño" could bring severe haze (The Star, 7 May). See the timeline.

## Checked against the full texts (2026-11-29)

- Fu (3 Nov, Mothership full): Singapore will submit its ratification of the ASEAN haze centre agreement "in the next few days". She said Indonesia stated on 19 Oct that it could handle the fires without foreign help, and Singapore respects its sovereignty.
- Reuters (3 Nov, The Star): Singapore "has been subject to angry rhetoric from Jakarta"; a former Indonesian official claimed without evidence that Singapore's sovereign wealth funds played a role in MSCI's warning on Indonesian stocks; **Indonesia warned Muslim pilgrims to avoid transiting through Singapore** (date not given) and cut gas supplies.
- Balakrishnan's visit ran 27-29 Oct and included a meeting with Prabowo on 28 Oct; the two sides agreed a joint task force on information-sharing and enforcement (ANN/ST, 30 Oct).



<!-- file: singapore/2026-10-14_n95-masks-shelters-public.md -->

---
title: "N95 mask distribution, haze shelters and how Singapore residents responded"
event_date: 2026-10-09 to 2026-10-23
countries: [Singapore]
actors: [Haze Task Force, NEA, People's Association, community clubs, SM Lee Hsien Loong, Grace Fu, residents, pharmacies/retailers]
reaction_types: [mask distribution, haze shelters, public behaviour, consumer demand]
sources:
  - outlet: Asia News Network (The Straits Times)
    title: "Lines form for N95 masks as haze situation persists in Singapore; conditions could improve only by weekend"
    date: 2026-10-16
    url: https://asianews.network/?p=308356
    access: full text read (fetched 2026-11-28, _fulltext/text/117.md)
  - outlet: Asia News Network (The Straits Times)
    title: "Haze shelters to open in Singapore, N95 masks to be distributed amid worsening haze"
    date: 2026-10-14
    url: https://asianews.network/?p=308097
    access: full text read (fetched 2026-11-28, _fulltext/text/118.md)
  - outlet: Asia News Network (The Straits Times)
    title: "Singapore is experiencing its 12th consecutive day of unhealthy air, the longest since 2015 haze crisis"
    date: 2026-10-16
    url: https://asianews.network/?p=308529
    access: full text read (fetched 2026-11-28, _fulltext/text/119.md)
  - outlet: Mothership
    title: "SM Lee collects N95 masks at CC, reminds residents to wear masks when necessary & stay safe"
    date: 2026-10-15
    url: https://mothership.sg/2026/10/lee-hsien-loong-collects-n95-masks/
    access: full text read (fetched 2026-11-28, _fulltext/text/120.md)
  - outlet: Mothership
    title: "N95 masks will be distributed to vulnerable Singaporeans when PSI hits unhealthy range, Haze Task Force convened"
    date: 2026-10-09
    url: https://mothership.sg/2026/10/haze-task-force-step-up-measures/
    access: full text read (fetched 2026-11-28, _fulltext/text/121.md)
  - outlet: Asia News Network (The Straits Times)
    title: "Second haze mask distribution starts Oct 23 for Singaporeans aged 60 and above"
    date: 2026-10 (about 22 Oct)
    url: https://asianews.network/?p=309990
    access: full text read (fetched 2026-11-28, _fulltext/text/122.md)
retrieved: 2026-11-28
---

# N95 mask distribution, haze shelters and how Singapore residents responded

## Summary

On the evening of 9 October, the Haze Task Force said it would hand out N95 masks to eligible Singaporeans if air quality reached "very unhealthy". On 14 October the one-hour PM2.5 went above 200 in many areas, and that night the 24-hour PSI passed 200 for the first time in 2026 (203 in the west at 9pm). Community clubs started giving out masks that day. Air-conditioned rooms at more than 300 community clubs and residents' committee and network centres opened as haze shelters. By 16 October Singapore had recorded unhealthy PSI every day since 5 October. At 12 days, this was the longest unbroken stretch since the 2015 crisis.

## Reactions

### Government and community bodies

- **People's Association and community clubs:** Gave masks to Pioneer and Merdeka Generation seniors, lower-income families, pregnant women, children and asthma patients. In the first round each person could collect two masks.
- **NEA:** Said shelter hours would run to 10pm if the PSI reached the hazardous range.
- **MOM guidance:** Employers who still needed staff to do prolonged outdoor work were strongly urged to provide N95 or equivalent masks.
- **Senior Minister Lee Hsien Loong** collected masks at Teck Ghee CC on 14 October and reminded residents to wear masks when needed.
- **Minister Grace Fu** announced a second distribution from 23 October for everyone aged 60 and above. She asked people to look out for vulnerable neighbours, and said eligible people could send someone else to collect their masks.

### Public

From reporting on the 15 October queues (paraphrased):

- A 73-year-old coffee shop assistant took masks as a precaution and was spending less time outdoors.
- A salon worker in her 50s had nose irritation and headaches during the spike. She said two disposable masks would not last long and planned to buy an air purifier.
- A 68-year-old retiree had a sore throat, stopped his morning exercise, and found pharmacies sold out of N95s.
- A 40-year-old real estate consultant collected masks for his primary school children because shop stock was limited.
- A retiree collected masks for herself, her husband and neighbours who live alone.

The shelters were far quieter than the mask points. One Punggol CC's shelter had one visitor, a retired ship captain with a sore throat. A financial consultant without an air purifier at home used the Kreta Ayer CC shelter to work. Some residents' network shelters were locked and opened only on demand.

### Business / retail

- Pharmacies were reported sold out of N95 masks. During the October rush at least two retailers limited how many each customer could buy.
- The Straits Times reported on 13 October that visits to clinics and emergency departments had spiked.

## Notes

- Residents behaved quite differently towards the two services. Masks were in heavy demand, while the shelters were barely used.

## Checked against the full texts (2026-11-29)

- Peak readings: PM2.5 reached 284 in the west on the afternoon of 14 Oct, and the season's high of 288 (west, 3pm, 14 Oct). The 24-hour PSI first passed 200 at 9pm on 14 Oct (203, west) and reached 226 in the central region at 8am on a later morning. 12 straight unhealthy days from 5 Oct (longest since 2015's 14 days).
- 14 Oct: ActiveSG closed outdoor stadiums and pools; SAFRA clubs, Maris Stella High and CHIJ (Kellock) suspended outdoor activities; MPs David Hoe and Goh Pei Ming cancelled house visits; Firefly extended its Seletar-Subang suspension to 16 Oct.
- GPs and telemedicine providers reported 20-30% more haze-related patients; MOH knew of no ICU cases or deaths.
- **16 Oct: PM.Haze and SG Climate Rally launched an online petition** asking the Government to use the haze law to investigate and prosecute companies and to update the public on the four 2015 cases still open; they may support civil claims under the Act.
- 22 Oct: about 22% of eligible people had collected masks. Fu named Sheng Siong, Giant and Cold Storage as retailers restocked from the national stockpile. Benjamin Pakiam, 72, asked for eligibility to extend to people in their 50s. Fu and MP Wan Rizal gave haze-relief bags (masks, herbal syrup, coconut water) to stallholders at Beo Crescent Market.



<!-- file: singapore/2026-10-15_pm-wong-warns-of-legal-action.md -->

---
title: "PM Lawrence Wong says Singapore is looking into companies behind the fires"
event_date: 2026-10-15
countries: [Singapore, Indonesia]
actors: [PM Lawrence Wong]
reaction_types: [legal threat, corporate accountability]
sources:
  - outlet: South China Morning Post
    title: "Singapore weighs legal action against companies over worsening transboundary haze"
    date: 2026-10-15
    url: https://www.scmp.com/news/asia/southeast-asia/article/3371058/singapore-weighs-legal-action-against-companies-over-worsening-transboundary-haze
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
  - outlet: New Straits Times (Bernama)
    title: "Singapore weighs action against companies link to transboundary haze, says PM Wong"
    date: 2026-10-16
    url: https://www.nst.com.my/amp/world/region/2026/10/1556516/singapore-weighs-action-against-companies-link-transboundary-haze-says
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/124.md)
retrieved: 2026-11-28
---

# PM Lawrence Wong says Singapore is looking into companies behind the fires

## Summary

On Thursday 15 October 2026, the middle of the worst haze week, Prime Minister Lawrence Wong said in a social media post that Singapore was trying to identify the companies responsible for the forest and peatland fires in Indonesia. He said the haze came from those fires and had been made worse by a long dry spell. He also said Singapore would consider acting jointly with other countries.

## Reactions

### Government

- Wong said Singapore would use its **Transboundary Haze Pollution Act (THPA)** where warranted. This was the government's first public move from health measures towards legal accountability for companies.
- Over the next two weeks the government followed through: ministers repeated the warning (19 October), NEA served notices (from 16 October), ministers met 10 companies (28 October), and the law was amended (4 November). See the related files.

## Key quote

"Where warranted, we will take action under Singapore's Transboundary Haze Pollution Act" (Wong, quoted by SCMP).

## Notes

- Wong aimed the statement at companies, not at the Indonesian government. Singapore officials kept to that line throughout the episode.

## Checked against the full texts (2026-11-29)

- Full Bernama text (NST): Wong said "We have offered our assistance to Indonesia" and "We cannot control the weather or the winds, nor can we directly control what happens beyond our borders"; support would be available to those who need it.



<!-- file: singapore/2026-10-19_shanmugam-rebukes-oxygen-remark.md -->

---
title: "Shanmugam calls Indonesian official's 'oxygen' remark disappointing and vows sustained action against haze firms"
event_date: 2026-10-19
countries: [Singapore, Indonesia]
actors: [Senior Minister K Shanmugam, Singapore Exchange (SGX), Syahganda Nainggolan (Indonesia)]
reaction_types: [diplomatic rebuke, legal/regulatory threat, market regulator action]
sources:
  - outlet: Malay Mail
    title: "'It's not right to say this': Singapore senior minister rebukes Indonesian official's oxygen remark"
    date: 2026-10-19
    url: https://www.malaymail.com/news/singapore/2026/10/19/its-not-right-to-say-this-singapore-senior-minister-rebukes-indonesian-officials-oxygen-remark/239768
    access: full text read (fetched 2026-11-28, _fulltext/text/125.md)
  - outlet: Mothership
    title: "Indonesian official remark: Prabowo, Shanmugam"
    date: 2026-10-19
    url: https://mothership.sg/2026/10/indonesian-official-remark-prabowo-shanmugam/
    access: full text read (fetched 2026-11-28, _fulltext/text/126.md)
  - outlet: The Online Citizen
    title: "Shanmugam vows sustained action against haze-linked firms, rebukes Indonesian official over oxygen remarks"
    date: 2026-10-19
    url: https://theonlinecitizen.com/2026/10/19/shanmugam-vows-sustained-action-against-haze-linked-firms-rebukes-indonesian-official-over-oxygen-remarks
    access: full text read (fetched 2026-11-28, _fulltext/text/127.md)
  - outlet: Eco-Business
    title: "Indonesia signals gas export curbs for countries that do not 'respect' it"
    date: 2026-10-22
    url: https://www.eco-business.com/news/indonesia-signals-gas-export-curbs-for-countries-that-do-not-respect-it/
    access: full text read (fetched 2026-11-28, _fulltext/text/045.md)
retrieved: 2026-11-28
---

# Shanmugam calls Indonesian official's "oxygen" remark disappointing and vows sustained action against haze firms

## Summary

Speaking to reporters on 19 October 2026, Senior Minister K Shanmugam responded to a comment made about a week earlier by Syahganda Nainggolan, head of Indonesia's Government Communications Agency. Syahganda had said that when there is no haze, Singapore and Malaysia breathe oxygen from Indonesia's forests. Shanmugam called it disappointing and inappropriate while the region was suffering. He also said Singapore would go after the companies responsible for "as long as it takes", using every legal, regulatory and economic tool it has.

## Reactions

### Government (Singapore)

- **On the remark:** He said such comments were wrong to make while companies breaking Indonesian rules were causing the haze. He did not think many in Indonesia's government or public shared the view.
- **On the public mood:** He said Singaporeans were deeply frustrated, health was being seriously affected, and the haze was entirely preventable.
- **On companies:** He described the haze as profit-driven rather than natural, and said responsibility had to be assigned. He repeated PM Wong's warning about THPA action. He acknowledged a detailed statement from First Resources on its zero-burning policy and firefighting, but stressed that companies are still accountable (The Online Citizen excerpt).
- **On diplomacy:** He said Singapore could not hold back while its people suffered, and he did not expect legal action to cause bilateral problems. He said Indonesians were suffering too, so dealing with the companies served Indonesia as well.
- **Common ground with Jakarta:** He said Singapore's approach matched President Prabowo's own measures. He cited the change of leadership at the firefighting and disaster agency, the ban on slash-and-burn on peatland, the focus on prevention, and Prabowo's approval of foreign firefighting help.

### Market regulator

- Shanmugam said the **Singapore Exchange had queried seven listed agricultural companies** about possible links to the fires (Eco-Business).

## Key quote

Shanmugam said it was "not right" to make such a remark while the region suffered (Malay Mail).

## Notes

- The Indonesian remark itself is covered in `indonesia/2026-10-10_syahganda-oxygen-remark.md`.

## Checked against the full texts (2026-11-29)

- The Online Citizen and Little Big Red Dot (both full): Shanmugam spoke at Woodlands Checkpoint. Beyond the SGX queries he said banks lending to the firms had sent them questions (MAS supervises how banks manage that risk) and that agencies would check whether the firms receive government grants or incentives. He said Singapore would pursue the groups and people that control concession holders, and named APP (buys from three noticed suppliers; four of the ten noticed firms supply APP), First Resources, Bumitama Agri and First Borneo Plantations.
- SGX's seven: Golden Agri-Resources, Bumitama Agri, First Resources, Wilmar, Kencana Agri, Indofood Agri, TSH Resources. Kencana disclosed an Indonesian preliminary inquiry into a subsidiary's fire but denied land clearing; Golden Agri and Wilmar issued statements distancing themselves (Friday, about 16 Oct).
- The Singapore Environment Council placed temporary restrictions on APP's SGLS+ green label on 18-19 Oct (daily fire reports at three South Sumatra supplier concessions). APP said on 20 Oct it was not a suspension; FairPrice, which pulled APP products in 2015, said it was monitoring (CNA via Little Big Red Dot).



<!-- file: singapore/2026-10-23_thpa-notices-and-meeting-with-10-firms.md -->

---
title: "Singapore serves haze-law notices on Indonesian and Singapore-based firms; ministers meet 10 companies"
event_date: 2026-10-16 to 2026-10-28
countries: [Singapore, Indonesia]
actors: [NEA, K Shanmugam, DPM Gan Kim Yong, Grace Fu, 10 Singapore-registered plantation/pulp companies, Indonesian Investment Minister Rosan Roeslani]
reaction_types: [legal enforcement, corporate accountability, legislative review]
sources:
  - outlet: Mothership
    title: "Shanmugam, Gan Kim Yong & Grace Fu meet with 10 S'pore-based companies linked to haze"
    date: 2026-10-28
    url: https://mothership.sg/2026/10/ministers-notice-companies-meeting/
    access: full text read (fetched 2026-11-28, _fulltext/text/128.md)
  - outlet: Mothership
    title: "S'pore examining adequacy of Transboundary Haze Pollution Act, will introduce new laws or amendments if necessary: Grace Fu"
    date: 2026-10-27
    url: https://mothership.sg/2026/10/grace-fu-transboundary-haze-act/
    access: full text read (fetched 2026-11-28, _fulltext/text/129.md)
  - outlet: Malay Mail
    title: "Singapore aims to strengthen haze law, may introduce new legislation where necessary, says minister"
    date: 2026-10-27
    url: https://www.malaymail.com/amp/news/singapore/2026/10/27/singapore-aims-to-strengthen-haze-law-may-introduce-new-legislation-where-necessary-says-minister/240812
    access: full text read (fetched 2026-11-28, _fulltext/text/130.md)
  - outlet: The Star (The Straits Times)
    title: "Singapore aims to tighten haze law amid hurdles in gathering evidence, securing cooperation: Minister"
    date: 2026-10-27
    url: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/10/27/singapore-aims-to-tighten-haze-law-amid-hurdles-in-gathering-evidence-securing-cooperation-minister
    access: full text read (fetched 2026-11-28, _fulltext/text/131.md)
  - outlet: Little Big Red Dot
    title: "Shanmugam vows on 19 October to use every legal lever against haze firms as SGX queries seven listed companies"
    date: 2026-10 (about 19–20 Oct)
    url: https://littlebigreddot.com/?p=29177
    access: full text read (fetched 2026-11-28, _fulltext/text/132.md)
  - outlet: Asia News Network (The Straits Times)
    title: "Indonesia minister accuses Singapore of reselling LNG amid calls to ease bilateral tensions"
    date: 2026-10-30
    url: https://asianews.network/?p=311692
    access: full text read (fetched 2026-11-28, _fulltext/text/048.md)
retrieved: 2026-11-28
---

# Singapore serves haze-law notices on Indonesian and Singapore-based firms; ministers meet 10 companies

## Summary

In the second half of October Singapore moved from warnings to formal enforcement under the Transboundary Haze Pollution Act (THPA), in two parts.

1. **Preventive measure notices to companies in Indonesia.** NEA served notices on seven companies on 16 October and three more on 19 October (PT Buana Megatama Jaya, PT Mananjung Hayak and PT Baratama Putra Perkasa) over fires in Kalimantan. The notices told the companies to fight fires on their land, prevent burning and submit action plans.
2. **Section 10 notices to Singapore-registered firms.** On 23 October NEA served notices on 10 Singapore-registered palm oil and pulp companies with land concessions in Indonesia. The notices asked about related companies, concessions, fire prevention and firefighting.

On 28 October Senior Minister K Shanmugam, Deputy Prime Minister Gan Kim Yong and Minister Grace Fu met senior representatives of all 10 firms:
Asia Pulp & Paper Company Ltd, Asia Pulp & Paper Company (China) Ltd, Bumitama Agri, Golden Agri International, First Resources, Indofood Agri Resources, Kencana Agri, TSH Global Plantation, TSH Oversea, and Wilmar International.

## Reactions

### Government (Singapore)

- **Shanmugam** told the firms these were formal statutory notices, not routine requests. Failing to comply can bring a fine of up to S$5,000, a month in jail, or both. He said the government wanted real cooperation and transparency, not just technical compliance, and was not looking for scapegoats. He announced amendments to the THPA for November, including a power to make suspected firms appoint independent assessors with full access to documents, sites and supply chains.
- **Grace Fu (27 Oct)** said the government was reviewing whether the THPA was adequate and would amend it or pass new laws. She named two obstacles: getting evidence from abroad, and getting companies to cooperate, since serving notices in another country may need that government's consent. She said three of the firms had also been linked to earlier haze episodes. She told companies that sustainability certification cannot be a one-off and that they are responsible for their supply chains.

### Companies

- Mothership reports that all 10 firms sent representatives, but carries no statements from them. Other reports said executives pledged to cooperate. Shanmugam separately noted First Resources' public statement on its zero-burning policy (see the 19 Oct file).

### Indonesia's reaction

- On 29 October Indonesian Investment Minister **Rosan Roeslani** said Singapore's investment commitments to Indonesia were unaffected by the haze and gas disputes, and welcomed Singapore summoning the 10 companies (ANN excerpt).

## Key quote

"The haze is preventable and unacceptable." (Grace Fu, quoted by Mothership)

## Notes

- Bernama counted 10 Indonesian companies and 10 Singapore-registered companies. One Eco-Business article calls all the recipients Indonesian companies. This file follows the split above.

## Checked against the full texts (2026-11-29)

- The Straits Times (via The Star, full): by 26 Oct all 10 firms had acknowledged the notices; most said they would cooperate and three did not say so explicitly. Three of the four firms noticed in 2015 (cases still open) were implicated again. Section 9 notices (Indonesian firms) carry no penalty for non-response; Section 10 notices do.
- Mothership (full, 28 Oct): each firm must engage assessors from a government-set specialist panel (an investigations firm plus a law firm), paid by the company and reporting to NEA through Davinder Singh Chambers. The government will publicly name the CEOs and companies that commit voluntarily.



<!-- file: singapore/2026-11-04_thpa-amendments-passed.md -->

---
title: "Singapore Parliament passes tougher Transboundary Haze Pollution Act"
event_date: 2026-11-04
countries: [Singapore]
actors: [Parliament of Singapore, Grace Fu, NEA, SIIA (Simon Tay), Greenpeace Malaysia]
reaction_types: [legislation, corporate accountability]
sources:
  - outlet: Bernama
    title: "Singapore Strengthens Haze Law With Higher Fines, Tougher Enforcement"
    date: 2026-11-04
    url: https://www.bernama.com/tv/news.php?id=2630213
    access: full text read (fetched 2026-11-28, _fulltext/text/133.md)
  - outlet: Mothership
    title: "Maximum fine for haze offences to be raised to S$20 million under proposed amendment of THPA"
    date: 2026-11-04
    url: https://mothership.sg/2026/11/fines-haze-offences/
    access: full text read (fetched 2026-11-28, _fulltext/text/134.md)
  - outlet: South China Morning Post
    title: "Singapore passes tougher anti-haze laws, fines to increase 10 times against offenders"
    date: 2026-11-04
    url: https://www.scmp.com/week-asia/health-environment/article/3373296/singapore-passes-tougher-anti-haze-laws-fines-increase-10-times-against-offenders
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
  - outlet: Daily Sun (AFP)
    title: "Singapore toughens haze law with arrest powers, bigger fines"
    date: 2026-11-04
    url: https://www.daily-sun.com/business/907208
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
  - outlet: Malay Mail
    title: "Singapore raises maximum haze pollution fine tenfold to S$20m in tougher crackdown"
    date: 2026-11-05
    url: https://www.malaymail.com/news/singapore/2026/11/05/singapore-raises-maximum-haze-pollution-fine-tenfold-to-s20m-in-tougher-crackdown/242053
    access: full text read (fetched 2026-11-28, _fulltext/text/137.md)
  - outlet: Malaysiakini
    title: "'Diplomacy alone won't solve haze': Greenpeace pushes for Clean Air Act"
    date: 2026-11
    url: https://www.malaysiakini.com/news/888979-diplomacy-alone-wont-solve-haze-greenpeace-pushes-for-clean-air-act
    access: full text read (fetched 2026-11-28, _fulltext/text/138.md)
retrieved: 2026-11-28
---

# Singapore Parliament passes tougher Transboundary Haze Pollution Act

## Summary

On 4 November 2026 Parliament passed amendments to the Transboundary Haze Pollution Act (THPA). The law dates from 2014, but no company had ever been charged under it, because evidence held overseas was hard to get and the companies were outside Singapore's jurisdiction. Grace Fu presented the amendments as a response to Singapore's most severe haze since 2015. Investigations into the September–October episode were still going on.

Main changes reported:

- The maximum daily fine for the main offence rises from S$100,000 to S$1 million, and the total cap from S$2 million to S$20 million.
- New arrest powers and stronger investigation and enforcement powers.
- The government can direct firms to appoint private-sector assessors to examine their practices and supply chains.
- Business restrictions can be imposed on companies linked to the haze.
- Singapore can act once an overseas fire poses a risk of haze, before the smoke arrives.

## Reactions

### Government

- Fu said the government was committed to using its powers to reduce the incentives for unsustainable forestry and farming. She also cautioned that the law was only one tool and could not solve the problem alone.

### Organisations

- **SIIA chairman Simon Tay** said the amendments would strengthen penalties, but that the problem also needed regional cooperation, especially with Indonesia (Malay Mail; The Independent).
- **Greenpeace Malaysia** pointed to Singapore's amendments when it pressed the Malaysian government for a Clean Air Act with cross-border provisions (Malaysiakini). See `malaysia/2026-10-21_haze-law-debate-and-demands.md`.
- Experts quoted in The Straits Times (via The Star, 6 Nov) said the changes could make non-compliant firms "corporate pariahs" and push agro-forestry and retail companies to check their business ties.

## Key quote

"The THPA is not a silver bullet" (Grace Fu, quoted by Bernama).

## Notes

- The Independent SG gives the passage date as 5 November. Bernama, Mothership and SCMP give 4 November.

## Checked against the full texts (2026-11-29)

- Mothership (full): courts can add penalties based on profits gained or losses avoided; a new civil penalty of up to S$10 million (with the Public Prosecutor's consent) as an alternative to prosecution; the law now covers fires that risk haze in Singapore before the smoke arrives.



# ===== MALAYSIA =====



<!-- file: malaysia/2026-08-26_education-guidelines-and-cloud-seeding.md -->

---
title: "Malaysia's early responses: school activity limits, parents' choice and cross-border cloud seeding"
event_date: 2026-08-24 to 2026-09-07
countries: [Malaysia, Indonesia]
actors: [Ministry of Education, Education Minister Fadhlina Sidek, Malaysian Meteorological Department, Royal Malaysian Air Force, Indonesian government]
reaction_types: [school guidelines, weather modification, bilateral cooperation]
sources:
  - outlet: Bernama
    title: "Haze: MoE Orders Outdoor Activities Suspended Where API Exceeds 100"
    date: 2026-08-26
    url: https://bernama.com/en/news.php?id=2599259
    access: full text read (fetched 2026-11-28, _fulltext/text/056.md)
  - outlet: Bernama
    title: "Haze: Parents Can Choose Not To Send Children To School Amid Health Concerns - Fadhlina"
    date: 2026-09-07
    url: https://www.bernama.com/tv/news.php?id=2603952
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/057.md)
  - outlet: 1News NZ (Associated Press)
    title: "Indonesia intensifies firefighting as wildfire smoke invades Malaysia"
    date: 2026-08-25
    url: https://www.1news.co.nz/2026/08/25/indonesia-intensifies-firefighting-as-wildfire-smoke-invades-malaysia/
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 404: blocked or missing)
  - outlet: Mongabay
    title: "In Southeast Asia, residents grapple with life under Indonesia's wildfire haze"
    date: 2026-09
    url: https://news.mongabay.com/2026/09/in-southeast-asia-residents-grapple-with-life-under-indonesias-wildfire-haze/
    access: full text read by the original researcher; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
retrieved: 2026-11-28
---

# Malaysia's early responses: school activity limits, parents' choice and cross-border cloud seeding

## Summary

Haze reached Sarawak in early August and Peninsular Malaysia later that month. Before the larger closures in October, Malaysia's response combined school rules tied to API readings with cloud seeding, some of it carried out with Indonesia.

## Reactions

### Government

- **Ministry of Education (26 Aug):** Told schools to stop outdoor activities wherever the API went above 100, citing existing circulars from 2016 and 2019. School sports events at national and Islamic education levels were to be moved indoors or to safer places where necessary.
- **Education Minister Fadhlina Sidek (7 Sept):** Said parents could keep their children at home if worried about their health. She restated the National Haze Action Plan rules: outdoor activities stop above API 100 and schools close above API 200.
- **Cloud seeding:** Malaysia said Indonesia had allowed Malaysian aircraft into Indonesian airspace to seed clouds along the shared border (AP, 25 Aug). Cloud seeding in Sarawak brought some rain (Mongabay).
- **Sarawak schools:** 647 schools in 12 districts closed from 7 to 11 September and nearly 200,000 students moved online (Mongabay).

### Public

- The Ministry of Health reported that asthma cases rose 259% and upper respiratory infections 124% in one week in late August (Mongabay). For residents' accounts see `regional/2026-09_residents-across-the-region.md`.

## Notes

- The thresholds tightened later. In October the King set API 150 as the trigger for closing schools, and the Ministry of Health required closures above API 200 (see later files).

## Checked against the full texts (2026-11-29)

- MoE statement (26 Aug) came from Director-General Mohd Azam Ahmad; Health Minister Dzulkefly Ahmad had said about 30 areas were unhealthy.
- 7 Sep: Samarahan 226, 40 areas unhealthy (Bernama, full).



<!-- file: malaysia/2026-09-04_ngo-protest-at-indonesian-embassy.md -->

---
title: "Greenpeace Malaysia and HARAM protest at Indonesian Embassy, demand disclosure on Malaysian-linked firms"
event_date: 2026-09-04
countries: [Malaysia, Indonesia]
actors: [Greenpeace Malaysia, Himpunan Advokasi Rakyat Malaysia (HARAM), Embassy of Indonesia in Kuala Lumpur]
reaction_types: [civil society protest, memorandum, corporate accountability demand]
sources:
  - outlet: The Star
    title: "NGOs hold haze protest at Indonesian embassy"
    date: 2026-09-05
    url: https://www.thestar.com.my/news/nation/2026/09/05/ngos-hold-haze-protest-at-indonesian-embassy
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/058.md)
  - outlet: Business Today Malaysia
    title: "Haze: Civil Society Calls On Indonesia To Disclose If Malaysian Companies Are Linked To Forest Fire"
    date: 2026-09-04
    url: https://www.businesstoday.com.my/2026/09/04/haze-civil-society-calls-on-indonesia-to-disclose-if-malaysian-companies-are-linked-to-forest-fire/
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
  - outlet: Greenpeace Malaysia (memorandum PDF)
    title: "2026 Transboundary Haze Memorandum to the Embassy of the Republic of Indonesia in Kuala Lumpur"
    date: 2026-09-04
    url: https://www.greenpeace.org/static/planet4-malaysia-stateless/2026/09/127ef8b8-2026-transboundary-haze-memorandum-to-the-embassy-of-the-republic-of-indonesia-in-kuala-lumpur.pdf
    access: full text read (fetched 2026-11-28, _fulltext/text/060.md)
retrieved: 2026-11-28
---

# Greenpeace Malaysia and HARAM protest at Indonesian Embassy, demand disclosure on Malaysian-linked firms

## Summary

On 4 September 2026 Greenpeace Malaysia and Himpunan Advokasi Rakyat Malaysia (HARAM) protested outside the Indonesian Embassy in Kuala Lumpur and handed in a memorandum addressed to the ambassador. They said the protest expressed solidarity with affected communities, including in Indonesia, and concern over wildlife losses. They asked for transparency about any Malaysian companies linked to the fires, and said they were not there to blame Indonesia as a country.

## Reactions

### Organisations

- **Demands to Indonesia:** Publish fire locations, hotspot data, concession maps, investigation findings and any evidence linking Malaysian companies to the fires.
- **Demand to Malaysia:** Act on any credible evidence Indonesia shares, so Malaysian companies cannot avoid accountability.
- **Greenpeace Malaysia (Heng Kiah Chun)** said Jakarta holds information that could show who is responsible, and that accountability should reach beyond Indonesia's borders.
- **HARAM (Brendon Gan)** said gaps in enforcement let large plantations burn land without consequences, and called it a problem of enforcement and politics rather than climate.
- The memorandum noted reports that Indonesia was inspecting 19 companies linked to the fires (Reuters, 31 Aug). It also noted that an Indonesian lawmaker had asked Malaysia and Singapore to look at their own companies.

### Government

- The Star reported no response from the embassy.

## Key quote

"This protest is not about blaming Indonesia for the haze." (Heng Kiah Chun, Business Today)

## Notes

- This is the start of a civil-society campaign on Malaysian-linked companies that runs through October and November. See `2026-11-12_ngos-name-malaysian-linked-firms.md`.

## Checked against the full texts (2026-11-29)

- Memorandum (full PDF): addressed to Ambassador Mohammad Iman Hascarya Kusumo; endorsed by 13 organisations including SUARAM, KUASA, ECOMY and student groups; delivered with a petition and "The ASEAN Haze Trauma Report". It asks for reciprocal disclosure and enforcement (each state pursues its own companies) and commits the groups to press Malaysia's Parliament for a Transboundary Haze Pollution Act or Clean Air Act.
- It cites a Jakarta Globe report (21 Aug) of an Indonesian lawmaker telling Malaysia and Singapore "You have plantations here too": an Indonesian pushback seven weeks before the oxygen remark.



<!-- file: malaysia/2026-09-04_serian-sarawak-haze-emergency.md -->

---
title: "State of emergency declared in Serian, Sarawak as API passes 500"
event_date: 2026-09-04
countries: [Malaysia]
actors: [Yang di-Pertuan Agong Sultan Ibrahim, PM Anwar Ibrahim, Sarawak Deputy Premier Douglas Uggah Embas, Sarawak Disaster Management Committee, Department of Environment]
reaction_types: [emergency declaration, monitoring/enforcement, workplace rules]
sources:
  - outlet: The Jakarta Post (Agencies)
    title: "Sarawak declares emergency in Serian district due to haze"
    date: 2026-09-04
    url: https://www.thejakartapost.com/world/2026/09/04/sarawak-declares-emergency-in-serian-district-due-to-haze
    access: opening paragraphs only (paywall; fetched 2026-11-28, _fulltext/text/061.md)
  - outlet: Malay Mail
    title: "King consents to emergency declaration in Serian as haze reaches hazardous levels"
    date: 2026-09-04
    url: https://www.malaymail.com/amp/news/malaysia/2026/09/04/king-declares-emergency-in-serian-over-hazardous-haze/233941
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/062.md)
  - outlet: Bernama
    title: "Serian Haze Emergency: DOE Steps Up Monitoring, Enforcement"
    date: 2026-09-05
    url: https://bernama.com/tv/news.php?id=2603187
    access: full text read (fetched 2026-11-28, _fulltext/text/063.md)
  - outlet: Bernama
    title: "Serian Haze Emergency: Workplaces May Continue Operations With Health Precautions"
    date: 2026-09-05
    url: https://www.bernama.com/en/news.php?id=2603324
    access: full text read (fetched 2026-11-28, _fulltext/text/064.md)
  - outlet: UKAS (Sarawak government news)
    title: "Serian API Hits 475, Six More Areas In Sarawak Record Hazardous Levels"
    date: 2026-08-30/31
    url: https://ukas.sarawak.gov.my/web/subpage/news_view/47667
    access: search excerpt only; could not be re-fetched 2026-11-28 (no text extracted)
  - outlet: The Jakarta Post (AFP)
    title: "Haze emergency grips Sarawak town"
    date: 2026-09-06
    url: https://thejakartapost.com/world/2026/09/06/haze-emergency-grips-sarawak-town
    access: opening paragraphs only (paywall; fetched 2026-11-28, _fulltext/text/066.md)
retrieved: 2026-11-28
---

# State of emergency declared in Serian, Sarawak as API passes 500

## Summary

Sarawak, on Borneo, was hit hardest and earliest in Malaysia. By the end of August Serian had recorded an API of 475, and six other Sarawak areas were in the hazardous range. Sarawak's Deputy Premier said the state had nine hotspots on 29 August against 1,180 in Kalimantan, and that the wind was carrying the smoke in from Kalimantan. On 4 September Serian's API rose above 500 (readings between 514 and 521 were reported). That is Malaysia's threshold for an emergency, and the King agreed to declare a state of emergency across the Serian Division.

## Reactions

### Government

- **Federal:** The Prime Minister's Office announced that the King had consented. Anwar had earlier said that further steps, including an emergency, would be decided with the Sarawak government.
- **Department of Environment:** Raised air-quality monitoring and preparedness to its highest level. Kuching (299), Samarahan (286) and Sri Aman (247) were also very unhealthy that day.
- **Sarawak Disaster Management Committee (Uggah):** Said offices, plantations, construction sites and quarries in Serian could keep operating if they took health precautions. The committee would watch the API for three days before advising the Premier and the Prime Minister on whether to keep the emergency. On 5 September the emergency stayed in place even though readings had dropped below the hazardous level.

### Public

- AFP described acrid smoke getting into homes and covering roadside stalls in Serian, about 65 km from Kuching, as residents tried to carry on with daily life.
- Around 108 schools in Serian closed (Bernama, as reported by The Financial Express).

## Notes

- Sarawak continued to have very unhealthy readings, above API 200, into mid-September (Bernama Malay-language updates, 6–11 Sept).

## Checked against the full texts (2026-11-29)

- AFP via The Jakarta Post (opening paragraphs, which include the quotes): Ajen Anak Kunok, 64, a retired technician, went to hospital with breathlessness ("Even when I turn on the air conditioner, I can still smell the smoke in my house"); durian seller Siaw Thien Ha, 53, earned less than half his usual weekend income; teacher Sister Irmina Peter feared a Covid-style lockdown for schools. The API peaked at 512; rain from cloud seeding brought it to 219 on 5 Sep.
- A three-day cloud-seeding operation (C-130, air force, NADMA, MetMalaysia) targeted three hydroelectric dams and 13 catchments.



<!-- file: malaysia/2026-10-08_anwar-calls-prabowo.md -->

---
title: "Anwar personally calls Prabowo, steps up cloud seeding and seeks urgent ASEAN meeting"
event_date: 2026-10-08
countries: [Malaysia, Indonesia]
actors: [PM Anwar Ibrahim, President Prabowo Subianto, Foreign Minister Mohamad Hasan, NRES Minister Arthur Joseph Kurup, Royal Malaysian Air Force]
reaction_types: [leader-level diplomacy, cloud seeding, ASEAN escalation]
sources:
  - outlet: Malay Mail
    title: "Anwar personally contacts Indonesian President Prabowo over haze crisis"
    date: 2026-10-08
    url: https://malaymail.com/news/malaysia/2026/10/08/anwar-personally-contacts-indonesian-president-prabowo-over-haze-crisis/238245
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/067.md)
  - outlet: The Edge Malaysia
    title: "(Anwar on haze, 8 Oct)"
    date: 2026-10-08
    url: https://theedgemalaysia.com/node/821046
    access: full text read (fetched 2026-11-28, _fulltext/text/068.md)
  - outlet: theSun
    title: "Anwar speaks with Prabowo over worsening haze, agrees on need for cooperation"
    date: 2026-10-08
    url: https://thesun.my/?p=686160
    access: search excerpt only; could not be re-fetched 2026-11-28 (no text extracted)
  - outlet: Bernama
    title: "Malaysia To Raise Haze Issue At ASEAN Foreign Ministers' Meeting – Mohamad"
    date: 2026-10-12
    url: https://bernama.com/en/news.php?id=2619029
    access: full text read (fetched 2026-11-28, _fulltext/text/070.md)
retrieved: 2026-11-28
---

# Anwar personally calls Prabowo, steps up cloud seeding and seeks urgent ASEAN meeting

## Summary

On 8 October 2026, with 38 areas recording unhealthy API readings, Prime Minister Anwar Ibrahim said he had phoned President Prabowo Subianto that day about the haze, and that Prabowo had agreed to take the necessary steps. He spoke to reporters in Putrajaya after a Budget 2027 event.

## Reactions

### Government

- **Leader-level contact:** Anwar said that for several weeks Malaysia had offered Jakarta any help it needed, because of public worry about health.
- **Cloud seeding:** He said the Royal Malaysian Air Force and other agencies were carrying out cloud seeding and rain-making almost every day, although recent results had been disappointing.
- **Ministers:** He told Foreign Minister Mohamad Hasan and NRES Minister Arthur Joseph Kurup to work with their counterparts. He asked the Foreign Minister to contact the ASEAN Secretariat about a meeting of ASEAN environment ministers.
- **12 Oct:** Mohamad Hasan said Malaysia would raise the haze at the ASEAN Foreign Ministers' Meeting before the 49th Summit in Manila. He said haze needed special attention because ASEAN's natural-disaster mechanisms do not cover it.

## Key quote

"The matter of the haze is at an alarming level" (Anwar, Malay Mail).

## Notes

- MetMalaysia attributed the return of the haze to 238 hotspots in Kalimantan and Sumatra and 4 in Sabah and Sarawak (The Edge).

## Checked against the full texts (2026-11-29)

- Bernama (12 Oct, full): Mohamad said Arrmanatha told him Indonesia had three to four aircraft and 34 helicopters grounded by poor visibility and 60,000 people on the ground; Malaysia "sympathised" and hoped for more effective measures.



<!-- file: malaysia/2026-10-09_school-closures-peninsular-malaysia.md -->

---
title: "Schools close across Peninsular Malaysia as haze worsens"
event_date: 2026-10-07 to 2026-10-16
countries: [Malaysia]
actors: [Yang di-Pertuan Agong Sultan Ibrahim, Regent of Johor Tunku Ismail, Ministry of Education, Education Minister Fadhlina Sidek, Ministry of Health, parents]
reaction_types: [school closures, royal intervention, health thresholds]
sources:
  - outlet: Al Jazeera
    title: "Malaysia shuts schools as haze from Indonesian fires chokes Southeast Asia"
    date: 2026-10-09
    url: https://www.aljazeera.com/news/2026/10/9/malaysia-shuts-schools-as-haze-from-indonesian-fires-chokes-southeast-asia
    access: full text read (fetched 2026-11-28, _fulltext/text/071.md)
  - outlet: Khaleej Times (Reuters)
    title: "Malaysia closes schools in capital, parts of country due to haze"
    date: 2026-10-09
    url: https://www.khaleejtimes.com/world/asia/malaysia-closes-schools-in-capital-parts-of-country-haze
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
  - outlet: Asia News Network (The Star)
    title: "Southeast Asia haze: More schools, educational institutions in Malaysia to close"
    date: 2026-10-09
    url: https://asianews.network/?p=306755
    access: full text read (fetched 2026-11-28, _fulltext/text/073.md)
  - outlet: theSun
    title: "(MOE closure thresholds, 8 Oct)"
    date: 2026-10-08
    url: https://thesun.my/?p=686263
    access: search excerpt only; could not be re-fetched 2026-11-28 (no text extracted)
  - outlet: Anadolu Agency (A News)
    title: "Haze forces Malaysia to close schools"
    date: 2026-10-09
    url: https://anews.com.tr/world/2026/10/09/haze-forces-malaysia-to-close-schools
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/075.md)
  - outlet: Bernama
    title: "Haze: All Schools In Johor, Melaka, Negeri Sembilan Closed On Wednesday"
    date: 2026-10-13
    url: https://www.bernama.com/tv/news.php?id=2619585
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/076.md)
  - outlet: Bernama
    title: "Haze: Schools Must Close, Public Gatherings Halted If API Exceeds 200 – MOH"
    date: 2026-10-16
    url: https://www.bernama.com/tv/news.php?id=2621391
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/077.md)
retrieved: 2026-11-28
---

# Schools close across Peninsular Malaysia as haze worsens

## Summary

In the second week of October smoke from southern Sumatra pushed API readings above 150 across the southern and central peninsula. Schools closed in stages:

- **7 Oct:** The Regent of Johor, Tunku Ismail, decreed a two-day closure of Johor schools.
- **8 Oct:** The King said schools should close when the API reaches 150 or more, and told ministries to protect students, the elderly and people with respiratory illness. The Ministry of Education ordered closures from 9 October wherever the API was above 180, and from 12 October wherever it had been above 150 for three days in a row.
- **9 Oct:** Schools closed in Kuala Lumpur, Putrajaya, Johor, Melaka, Negeri Sembilan, Selangor and the Rompin district of Pahang. More than 2 million students stayed home (Bloomberg figure cited by Anadolu).
- **14 Oct:** All schools in Johor, Melaka and Negeri Sembilan closed.
- **16 Oct:** The Ministry of Health said all schools and childcare centres must close when the API is above 200. All outdoor activities and public gatherings must stop when readings are very unhealthy or hazardous.

## Reactions

### Government

- **Education Minister Fadhlina Sidek** announced the closures on Facebook. She acknowledged the disruption for parents and promised them more notice of future closures.
- **The monarchy** intervened directly. Both the King and the Johor Regent moved ahead of, or alongside, the ministry's own thresholds.

### Public

- Al Jazeera quotes no parents or students. For residents' accounts see `regional/2026-09_residents-across-the-region.md` and `2026-10-16_health-impacts-and-public-concern.md`.

## Key quote

Fadhlina said closures "will affect the daily affairs of parents" (Khaleej Times / Reuters).

## Notes

- Al Jazeera's list of states slightly differs from Reuters'. Both include Johor, Melaka, Negeri Sembilan, Selangor, Kuala Lumpur, Putrajaya and Rompin, Pahang.



<!-- file: malaysia/2026-10-16_health-impacts-and-public-concern.md -->

---
title: "Health toll and public concern in Malaysia: Bernama feature and Ministry of Health rules"
event_date: 2026-10-16
countries: [Malaysia]
actors: [Malaysian residents, Sunway Centre for Planetary Health, Ministry of Health, MetMalaysia]
reaction_types: [public health, personal accounts, expert warnings]
sources:
  - outlet: Bernama (Fokus Bernama, Malay)
    title: "Ketika ancaman jerebu ke atas kesihatan meningkat, gesaan tindakan tegas juga semakin kuat"
    date: 2026-10-16
    url: https://bernama.com/bm/news.php?id=2621078
    access: full text read (fetched 2026-11-28, _fulltext/text/078.md)
  - outlet: The Edge Malaysia
    title: "(MOH: institutions must close above API 200)"
    date: 2026-10-16
    url: https://theedgemalaysia.com/node/822152
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/079.md)
retrieved: 2026-11-28
---

# Health toll and public concern in Malaysia: Bernama feature and Ministry of Health rules

## Summary

On 16 October 2026 Bernama ran a long Malay-language feature on the haze's growing health effects and the rising calls for firm action. The same day, the Ministry of Health tightened its closure rules for schools and childcare centres.

## Reactions

### Public (from the Bernama feature, paraphrased from Malay)

- Syahirah Atikah, 36, a runner, took part in a marathon in Kuala Lumpur because the API was below 100 at the start. The haze then worsened. Afterwards she had chest tightness and difficulty breathing, and took sick leave the next day with a headache and a bad cold. She said she had no previous health problems.
- Muhammad Syahir Azali, 35, of Setiawangsa, said his nine-year-old daughter, who has had asthma since childhood, was admitted to hospital for the first time in late August with a Mycoplasma infection and bronchitis that the doctor linked to the haze. She was discharged after five days and told to wear a mask even indoors.
- The feature also notes that schools were told to have pupils wear face masks while schools stayed open.

### Organisations / experts

- Prof. Tolullah Oni (University of Cambridge), interviewed at a Global Tipping Points conference run by the Sunway Centre for Planetary Health Malaysia, said exercising during haze carries risks, especially near busy roads. He added that cross-border haze covers much wider areas than traffic pollution, so people cannot easily go somewhere cleaner.
- MetMalaysia warned of a possible strong or "super" El Niño, with very hot weather expected from March to May 2027. That would keep the haze risk alive if winds change.

### Government

- **Ministry of Health (16 Oct):** All educational institutions, including childcare centres, must close above API 200. Outdoor activities and public gatherings must stop at very unhealthy or hazardous readings. The ministry called the haze a public health threat that needs serious attention.

## Notes

- The Bernama article was read only as search excerpts, and the Malay was summarised in English. Check the original before quoting.



<!-- file: malaysia/2026-10-21_haze-law-debate-and-demands.md -->

---
title: "Malaysia debates a transboundary haze law and demands 'effective action' from Indonesia"
event_date: 2026-09-25 to 2026-11-05
countries: [Malaysia, Indonesia]
actors: [NRES Minister Arthur Joseph Kurup, Deputy Minister Syed Ibrahim, MPs (Iskandar Dzulkarnain, Kelvin Yii, Syahredzan Johan), government spokesman Fahmi Fadzil, Greenpeace Malaysia and civil society groups]
reaction_types: [parliamentary debate, proposed legislation, ASEAN diplomacy, civil society advocacy]
sources:
  - outlet: New Straits Times
    title: "Malaysia demands effective action from Indonesia on transboundary haze"
    date: 2026-10-22
    url: https://www.nst.com.my/amp/news/nation/2026/10/1561422/malaysia-demands-effective-action-indonesia-transboundary-haze
    access: full text read (fetched 2026-11-28, _fulltext/text/080.md)
  - outlet: The Vibes
    title: "Govt seeks haze law to hold polluters accountable as diplomacy falls short"
    date: 2026-10-21
    url: https://www.thevibes.com/articles/news/128611/govt-seeks-haze-law-to-hold-polluters-accountable-as-diplomacy-falls-short
    access: full text read (fetched 2026-11-28, _fulltext/text/081.md)
  - outlet: Malaysiakini
    title: "Evidence hurdles in holding firms accountable for overseas haze – deputy minister"
    date: 2026-10
    url: https://www.malaysiakini.com/news/887007-evidence-hurdles-in-holding-firms-accountable-for-overseas-haze-deputy-minister
    access: full text read (fetched 2026-11-28, _fulltext/text/082.md)
  - outlet: The Star
    title: "Laws cannot stop cross-border haze without regional cooperation, says ministry"
    date: 2026-10-13
    url: https://www.thestar.com.my/news/nation/2026/10/13/laws-cannot-stop-cross-border-haze-without-regional-cooperation-says-ministry
    access: full text read (fetched 2026-11-28, _fulltext/text/083.md)
  - outlet: Business Today Malaysia (Bernama)
    title: "Malaysia Considers Special Law To Fight Transboundary Haze"
    date: 2026-09-25
    url: https://www.businesstoday.com.my/2026/09/25/malaysia-considers-special-law-to-fight-transboundary-haze/
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
  - outlet: Bernama
    title: "Malaysia, Indonesia Explore Proposed MoU To Tackle Transboundary Haze"
    date: 2026-10-21
    url: https://www.bernama.com/tv/news.php?id=2623477
    access: full text read (fetched 2026-11-28, _fulltext/text/085.md)
  - outlet: Bernama
    title: "Establish ASEAN Task Force To Combat Haze, MP Tells Dewan Rakyat"
    date: 2026-10-15
    url: https://bernama.com/en/news.php?id=2620988
    access: full text read (fetched 2026-11-28, _fulltext/text/086.md)
  - outlet: Malaysiakini
    title: "Groups take haze report findings to Parliament, renew push for corporate accountability"
    date: 2026-10-07 (march date from other reports)
    url: https://malaysiakini.com/news/886463-groups-take-haze-report-findings-to-parliament-renew-push-for-corporate-accountability
    access: full text read (fetched 2026-11-28, _fulltext/text/087.md)
  - outlet: The Independent SG
    title: "Indonesia's forest fires linked to 21 Malaysian-affiliated companies, NGO alleges"
    date: 2026-10
    url: https://theindependent.sg/indonesia-s-forest-fires-linked-to-21-malaysian-affiliated-companies-ngo-alleges
    access: full text read (fetched 2026-11-28, _fulltext/text/088.md)
retrieved: 2026-11-28
---

# Malaysia debates a transboundary haze law and demands "effective action" from Indonesia

## Summary

Through October, Malaysian ministers, MPs and NGOs argued over how hard Malaysia should push. The options were diplomacy within ASEAN, or a Singapore-style law covering companies whose fires cause haze abroad. The government kept to diplomacy but became more assertive in what it said.

## Reactions

### Government

- **25–26 Sept:** The government said it was considering a special haze law and studying Singapore's approach. It also called for haze data to be shared more openly between countries. At the July sub-regional ASEAN haze meeting, Malaysia had already proposed "science diplomacy" and a Sustainable Haze Fund. The Star reported that Indonesia, Brunei, Singapore, Thailand and Timor-Leste supported a Malaysian proposal at a meeting, but the excerpt does not make clear which proposal or which meeting.
- **13 Oct (NRES ministry):** Said laws alone cannot stop cross-border haze. A law works only if evidence can be gathered and enforced against parties outside Malaysia. The ministry said it was treating the 2026 experience in Serian seriously.
- **16 Oct (spokesman Fahmi Fadzil):** Said checks had found no Malaysian plantation companies with Indonesian oil palm concessions involved in the fires, and that most fires were outside Malaysian concessions.
- **21 Oct (Dewan Rakyat):** Deputy Minister Syed Ibrahim said the government was considering a dedicated law and that diplomacy with Indonesia had to produce real results. He listed the hurdles as evidence, jurisdiction and diplomatic fallout. If allegations were proven, Malaysian companies operating in Indonesia could be summoned and warned. He said Malaysia and Indonesia were exploring a memorandum of understanding (MoU) on haze.
- **22 Oct (Minister Arthur Joseph Kurup, Putrajaya):** Said Malaysia respects its ties with Indonesia but has the right to demand action to protect Malaysians' health. Malaysia would ask Indonesia at the ASEAN Foreign Ministers' Meeting in Manila to put out fires at their source and act firmly against those responsible. He also said any new haze law had to be enforceable, not just a response to public pressure.
- **5 Nov:** Malaysia reportedly confirmed it preferred diplomacy to legal action (cited by Greenpeace Malaysia).

### Parliament

- MPs pushed for stronger measures. Kelvin Yii (PH–Bandar Kuching) and Syahredzan Johan (PH–Bangi) called for a dedicated law. Iskandar Dzulkarnain (Independent–Kuala Kangsar) asked about diplomatic measures with Indonesia. On 15 October an MP called for an ASEAN haze task force.

### Civil society

- On 7 October (date from The Straits Times and Bernama; Malaysiakini gives no date), about 40 people from Greenpeace Malaysia, HARAM, Zero Waste Malaysia and KUASA marched from Tugu Negara to Parliament to push for a transboundary haze law; eight MPs received them. They noted that a 2019 attempt under the Pakatan Harapan government had stalled (Malaysiakini).
- Greenpeace Malaysia's Heng Kiah Chun said the law could not stay on the drawing board while communities kept suffering.

## Notes

- Malaysia's officials leaned on ASEAN processes more than Singapore's did. They sounded firmer by late October, but did not adopt the legal approach Singapore was taking.

## Checked against the full texts (2026-11-29)

- The Vibes and Bernama (full): Malaysia's formal offer of help (water bombing, amphibious aircraft, cloud seeding) went to Jakarta on **9 Sep**; on 21 Oct Syed Ibrahim said Indonesia had agreed to accept it. MP Iskandar Dzulkarnain noted Indonesia had earlier deferred foreign help because the fires were not a national disaster.
- Malaysiakini (full, with reader comments): Syed Ibrahim said "Most of the fires in Kalimantan are caused by farmers, as burning is part of their traditional practices", and that Malaysian firms could be summoned and warned if allegations were proven. Kelvin Yii asked about using trade leverage. Readers: one backed the Western palm-oil boycott, one asked for firms to be "named, shamed and prosecuted", one agreed evidence is too hard to get.
- 15 Oct Budget debate (Bernama, full): Lim Guan Eng (PH-Bagan) proposed a permanent ASEAN task force and, if Indonesia refused it on sovereignty grounds, legal action for compensation, plus aid for gig workers; Ali Biju (PN-Saratok) called it "a man-made disaster" and asked for a formal complaint to Indonesia and a disaster fund.
- Other MPs: Syerleena Abdul Rashid ("Why should Malaysians continue paying the price for irresponsible actions beyond our borders?"); Kalam Salan (PN) appealed to Prabowo in Javanese in the 21 Oct Budget debate (Katadata).
- Early November (Malaysiakini): Syed Ibrahim told the Dewan Rakyat that Singapore's moves had caused "some slight strain" in Malaysia's relations with Singapore. Greenpeace's Heng: "We have been using the Asean way of working for more than 20 years - we need to do more than that." Related headline (not read): the government widened an electricity bill subsidy to 800 kWh "due to hot weather, haze".



<!-- file: malaysia/2026-11-12_ngos-name-malaysian-linked-firms.md -->

---
title: "NGOs link Malaysian business groups to fire-affected concessions in Indonesia"
event_date: 2026-10-05 to 2026-11-13
countries: [Malaysia, Indonesia]
actors: [Greenpeace Malaysia, Greenpeace Indonesia, Pantau Gambut, WALHI, Pusaka Bentala Rakyat, Nusantara Atlas, Malaysian government]
reaction_types: [NGO research, corporate accountability, government rebuttal]
sources:
  - outlet: Greenpeace Malaysia (press statement)
    title: "(Malaysian-linked companies and haze-source points, 12 Nov 2026)"
    date: 2026-11-12
    url: https://www.greenpeace.org/malaysia/?p=85025
    access: full text read (fetched 2026-11-28, _fulltext/text/089.md)
  - outlet: New Straits Times
    title: "Indonesian NGO alleges 21 Malaysian-linked firms involved in forest fires"
    date: 2026-10-26
    url: https://www.nst.com.my/amp/news/nation/2026/10/1564188/indonesian-ngo-alleges-21-malaysian-linked-firms-involved-forest-fires
    access: full text read (fetched 2026-11-28, _fulltext/text/090.md)
  - outlet: New Straits Times
    title: "Haze: Malaysian, Singaporean firms under investigation"
    date: 2026-10-11
    url: https://www.nst.com.my/amp/news/nation/2026/10/1552703/haze-malaysian-singaporean-firms-under-investigation
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/091.md)
  - outlet: The Edge Malaysia
    title: "(Greenpeace / Pantau Gambut briefing, 5 Oct)"
    date: 2026-10-06
    url: https://theedgemalaysia.com/node/820713
    access: full text read (fetched 2026-11-28, _fulltext/text/092.md)
  - outlet: Greenpeace Southeast Asia
    title: "New report on transboundary haze: ASEAN govts must stop dodging responsibility"
    date: 2026-11-13
    url: https://www.greenpeace.org/southeastasia/press/69401/new-report-on-transboundary-haze-asean-govts-must-stop-dodging-responsibility/
    access: full text read (fetched 2026-11-28, _fulltext/text/093.md)
retrieved: 2026-11-28
---

# NGOs link Malaysian business groups to fire-affected concessions in Indonesia

## Summary

Three rounds of NGO research put pressure on Malaysia over its own companies:

1. **5 Oct (Kuala Lumpur briefing):** Greenpeace and the Indonesian NGO Pantau Gambut reported 6,811 likely smoke-source points from 1 August to 1 October in Kalimantan, Sumatra, Papua, Sulawesi and Maluku. They named 20 entities, including Malaysian and Singaporean plantation companies (one Malaysian group and four Singapore-linked concessions, per NST).
2. **About 26 Oct:** WALHI said 21 companies tied to business groups with Malaysian links were involved in fires in Indonesia.
3. **12–13 Nov:** Greenpeace, Pusaka Bentala Rakyat and Nusantara Atlas reported 17,805 haze-source points in 23 Indonesian districts between 8 August and 31 October. About 2,270 fell inside 264 oil palm concessions and 2,938 inside 143 pulpwood concessions. At least 21 companies across six Malaysian business groups were connected to affected concessions, including concessions linked to Genting, IOI and Kuala Lumpur Kepong.

## Reactions

### Organisations

- Greenpeace stressed that a hotspot inside a concession does not by itself prove who lit the fire or who is legally liable, but said it justifies investigation.
- It estimated that 27.6 million people in 11 Malaysian states were affected, and that more than 600 Sarawak schools closed from mid-August.
- It asked the Malaysian government to investigate Malaysian-linked interests with Indonesia, improve corporate transparency, support stronger regional accountability mechanisms, and move towards a Clean Air Act that reaches harm caused abroad.
- Greenpeace Southeast Asia's regional report said ASEAN governments must stop dodging responsibility. It noted that Indonesia had become the world's largest source of carbon emissions from fires as of 31 October (Copernicus data).

### Government

- On 16 October the Malaysian government spokesman said checks found most fires were outside Malaysian-owned concessions (see `2026-10-21_haze-law-debate-and-demands.md`).

## Key quote

"Diplomatic cooperation is important, and it must lead to concrete action." (Greenpeace Malaysia)

## Notes

- Names of companies and groups are given here as the NGOs reported them. They are allegations, not findings of liability.

## Checked against the full texts (2026-11-29)

- Greenpeace's 9 Oct Indonesian statement (on the same page) said the Prabowo-Gibran administration was "ignoring calls to declare it a national disaster" while about 40 million people in Kalimantan and Sumatra breathed hazardous air.
- The Indonesian Consul-General in Johor Bahru (11 Oct, NST) said 57 businesses had been identified and 26 sanctioned. Sari Wilson-Pohan, an Indonesian living in Johor, wrote an open letter to Prabowo ("Enough is enough. People must come before profits.").



# ===== INDONESIA =====



<!-- file: indonesia/2026-08-24_early-government-firefighting-response.md -->

---
title: "Indonesia's early government response: BMKG warning, mass firefighting and Prabowo's field visits"
event_date: 2026-07-30 to 2026-09-05
countries: [Indonesia]
actors: [BMKG, BNPB, President Prabowo Subianto, military and police, Indonesian Foreign Ministry]
reaction_types: [early warning, firefighting, weather modification, ASEAN coordination]
sources:
  - outlet: NU Online
    title: "5 Ribu Titik Potensi Karhutla Imbas Musim Kemarau, Kalbar dan Riau Terbanyak"
    date: 2026-07-31
    url: https://nu.or.id/nasional/5-ribu-titik-potensi-karhutla-imbas-musim-kemarau-kalbar-dan-riau-terbanyak-g3khO
    access: full text read (fetched 2026-11-28, _fulltext/text/014.md)
  - outlet: 1News NZ (Associated Press)
    title: "Indonesia intensifies firefighting as wildfire smoke invades Malaysia"
    date: 2026-08-25
    url: https://www.1news.co.nz/2026/08/25/indonesia-intensifies-firefighting-as-wildfire-smoke-invades-malaysia/
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 404: blocked or missing)
  - outlet: CTV News (Associated Press)
    title: "Indonesia intensifies aerial firefighting as forest fires scorch multiple provinces"
    date: 2026-08-24
    url: https://www.ctvnews.ca/climate-and-environment/article/indonesia-intensifies-aerial-firefighting-as-forest-fires-scorch-multiple-provinces/
    access: search excerpt only; could not be re-fetched 2026-11-28 (page needs JavaScript)
  - outlet: Investortrust.id
    title: "Update Karhutla 2026: Lahan Terbakar Terluas di Sumatra Terjadi di Riau, Ribuan Hotspot Terdeteksi di Kalbar"
    date: 2026-08-22
    url: https://investortrust.id/national/113827/update-karhutla-2026-lahan-terbakar-terluas-di-sumatra-terjadi-di-riau-ribuan-hotspot-terdeteksi-di-kalbar
    access: full text read (fetched 2026-11-28, _fulltext/text/017.md)
  - outlet: Bernama
    title: "Transboundary Haze: Indonesia Steps Up Regional Coordination Through ASEAN Mechanisms"
    date: 2026-09-05
    url: https://www.bernama.com/tv/news.php?id=2603302
    access: full text read (fetched 2026-11-28, _fulltext/text/018.md)
  - outlet: Modern Diplomacy (opinion)
    title: "Is Prabowo leaving ASEAN in the haze?"
    date: 2026-09-17
    url: https://moderndiplomacy.eu/2026/09/17/is-prabowo-leaving-asean-in-the-haze/
    access: full text read (fetched 2026-11-28, _fulltext/text/019.md)
retrieved: 2026-11-28
---

# Indonesia's early government response: BMKG warning, mass firefighting and Prabowo's field visits

## Summary

Indonesia's weather agency gave an early warning, and the government then ran a large domestic firefighting operation. Early on, it said little in public about the effect on its neighbours.

## Reactions

### Government

- **BMKG (30 July):** The agency's climatology deputy, Ardhasena Sopaheluwakan, said fire risk would peak in August and September, mainly in Sumatra and Kalimantan. He named Riau, South Sumatra, Jambi, West Kalimantan, Central Kalimantan and South Papua as priority provinces.
- **BNPB (22–25 Aug):** Reported updates for six provinces. Officials said West and Central Kalimantan needed the fastest response.
- **Firefighting:** More than 24,000 ground firefighters were sent to Sumatra and Borneo, with more water-bombing aircraft and weather modification (AP).
- **President Prabowo:** Visited fire areas in Central Kalimantan, then Riau and South Sumatra. He promised more water-bombing helicopters and oxygen for firefighters, called for more public education, and said about 1,000 military and police personnel would help with awareness and prevention.
- **Cloud seeding with Malaysia:** Indonesia let Malaysian aircraft seed clouds in its airspace along the border (AP).
- **ASEAN (5 Sept):** An official told Bernama that Indonesia was stepping up regional coordination through ASEAN and pushing for the ASEAN Coordinating Centre for Transboundary Haze Pollution Control to become fully operational.

### Commentary

- An opinion piece in Modern Diplomacy (17 Sept) argued that Prabowo had not treated the haze as a regional problem, and called for an official statement or apology to neighbours. Two months later, Prabowo apologised at the ASEAN summit.

## Notes

- Indonesian-language sources were summarised in English from search excerpts only.

## Checked against the full texts (2026-11-29)

- Investortrust and Mongabay Indonesia (full): on 22 Aug Prabowo chaired a meeting at Kubu Raya with eight central agencies and ten regional leaders; on 24 Aug in Riau the police said 36 individual suspects so far this year, all individuals, and described firms using smallholders to burn; Prabowo ordered such suspects brought to Jakarta for examination with the intelligence agency (BIN).
- Environment Minister Jumhur Hidayat (2-3 Sep): 21 firms sealed; 335 companies indicated for deliberate burning; "enforcement must drag in corporate leaders". Forestry Ministry: 20 companies under administrative sanctions by 5 Sep.
- Bernama (5 Sep, full): the spokesperson was Vahd Nabyl; the ASEAN alert stood at Level 3 from 26 Aug and Indonesia said it had met every daily reporting duty.
- Civil society criticised the Riau visit as a briefing-room exercise (Jikalahari, Greenpeace Indonesia, Auriga).



<!-- file: indonesia/2026-09_residents-civil-society-and-lawsuit.md -->

---
title: "Indonesian residents, civil society and a citizen lawsuit: life inside the smoke"
event_date: 2026-08-23 to 2026-11-09
countries: [Indonesia]
actors: [Residents of Pontianak, Palangka Raya, Pekanbaru, Padang and Banjarmasin; Rakat coalition; Muhammadiyah; LBH Padang; Tim Hukum Nafas Kalbar; WALHI; Greenpeace Indonesia; Jikalahari; local governments]
reaction_types: [mutual aid, litigation, NGO advocacy, school closures, health impacts]
sources:
  - outlet: Mongabay Indonesia
    title: "Nestapa Warga Kalimantan Hirup Racun Asap Kebakaran Hutan dan Gambut"
    date: 2026-09-03
    url: https://mongabay.co.id/2026/09/03/nestapa-warga-kalimantan-hirup-racun-asap-kebakaran-hutan-dan-gambut/
    access: full text read (fetched 2026-11-28, _fulltext/text/020.md)
  - outlet: Mongabay Indonesia
    title: "Tuntut Pemerintah Lindungi Warga Terdampak Asap Karhutla"
    date: 2026-09-13
    url: https://mongabay.co.id/2026/09/13/tuntut-pemerintah-lindungi-warga-terdampak-asap-karhutla/
    access: full text read (fetched 2026-11-28, _fulltext/text/021.md)
  - outlet: Mongabay Indonesia
    title: "Kebakaran Hutan Parah, Pemerintah Kedodoran, Warga Kalbar Menggugat"
    date: 2026-10-14
    url: https://mongabay.co.id/2026/10/14/kebakaran-hutan-parah-pemerintah-kedodoran-warga-kalbar-menggugat/
    access: full text read (fetched 2026-11-28, _fulltext/text/022.md)
  - outlet: Mongabay Indonesia
    title: "Kebakaran Hutan Bahayakan Kesehatan Masyarakat dan Rugikan Ekonomi"
    date: 2026-09-26
    url: https://mongabay.co.id/2026/09/26/kebakaran-hutan-bahayakan-kesehatan-masyarakat-dan-rugikan-ekonomi/
    access: full text read (fetched 2026-11-28, _fulltext/text/023.md)
  - outlet: Mongabay Indonesia
    title: "Ratusan Orang Tersangka Karhutla, Bagaimana Penegakan Hukum Korporasi?"
    date: 2026-09-10
    url: https://mongabay.co.id/2026/09/10/ratusan-orang-tersangka-karhutla-bagaimana-penegakan-hukum-korporasi/
    access: full text read (fetched 2026-11-28, _fulltext/text/024.md)
  - outlet: Mongabay Indonesia
    title: "Kebakaran Hutan Masih Membara, Ini Fakta dan Dampaknya"
    date: 2026-11-09
    url: https://mongabay.co.id/2026/11/09/kebakaran-hutan-masih-membara-ini-fakta-dan-dampaknya/amp/
    access: full text read (fetched 2026-11-28, _fulltext/text/025.md)
  - outlet: Mongabay (English)
    title: "In Southeast Asia, residents grapple with life under Indonesia's wildfire haze"
    date: 2026-09
    url: https://news.mongabay.com/2026/09/in-southeast-asia-residents-grapple-with-life-under-indonesias-wildfire-haze/
    access: full text read by the original researcher; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
  - outlet: CNA Indonesia
    title: "Kabut asap karhutla perburuk kualitas udara sejumlah kota, dari Pekanbaru hingga Pontianak"
    date: 2026-08 (mid-August)
    url: https://www.cna.id/indonesia/asap-karhutla-kualitas-udara-indonesia-malaysia-49736
    access: full text read (fetched 2026-11-28, _fulltext/text/027.md)
retrieved: 2026-11-28
---

# Indonesian residents, civil society and a citizen lawsuit: life inside the smoke

## Summary

Indonesians in Kalimantan and Sumatra lived with far worse air than their neighbours. Pontianak, Palangka Raya and Palembang had readings in the hazardous range. Residents organised mutual aid, NGOs pressed the government, and a citizens' legal team in West Kalimantan sued state officials.

## Reactions

### Public

- **Pontianak, West Kalimantan:** Tursih, a resident who also writes for Mongabay, said her children had coughs and colds for weeks. The family used surgical masks because they could not afford N95s, and schools moved online. She said the smoke returns every year because land is cleared every year.
- **Palangka Raya, Central Kalimantan:** A mother with a five-month-old found a fire 200 metres from her home. Another parent took a wheezing seven-year-old to a shelter run by volunteers.
- **Padang, West Sumatra:** A resident named Indah worried because her children had coughs and diarrhoea.
- **Deaths:** A volunteer firefighter, Akhmad Rizani, died on 27 August after breathing difficulties. A primary school teacher, Lisna, died in Banjarmasin in late September after shortness of breath in the smoke.

### Organisations

- **Rakat** (Central Kalimantan Wildfire Haze Response Coalition) ran two safe houses with air purifiers, nebulisers and oxygen. Mongabay described this as "rakyat bantu rakyat", people helping people.
- **Muhammadiyah** opened a "Rumah Oksigen" (Oxygen House) in Pontianak, offering free oxygen therapy and delivering oxygen tanks to residents and firefighters.
- **LBH Padang** (legal aid institute; director Diki Rafiqi) said the government should not wait until fires are large and smoke is severe before treating them seriously.
- **Tim Hukum Nafas Kalbar** filed a class action against several state officials over the fires and smoke at the Pontianak District Court on 17 September 2026.
- **WALHI** called the situation a national health crisis. Campaigners said corporate enforcement remained weak. For example, a case involving five concession companies from the 2025 fires in Riau was still stalled with the police.
- **Jikalahari** (Riau forest-rescue network) commented on the Riau fires in August.
- **Greenpeace Indonesia** found 592 haze-source points in Kalimantan in mid-August, 455 of them on peat. It later estimated that about 41.1 million Indonesians were affected by smoke from August to early October.

### Government (local and national)

- **Pekanbaru, Riau:** The city government briefly closed schools when air quality worsened.
- **Health ministry figures:** Weekly acute respiratory infection (ISPA) cases were reported at about 4,958–5,298 in West Kalimantan, 2,561 in Riau, about 2,053 in Jambi city and about 1,083 in South Kalimantan (Mongabay, 26 Sept). There were 113,336 ISPA cases in Kalimantan as of 9 September. The Centre for Research on Energy and Clean Air (CREA) estimated 1,700 deaths in August from wildfire pollution.

## Notes

- All Mongabay Indonesia pieces were read as search excerpts in Indonesian and summarised in English. The 14 October article could not be fetched in full.

## Checked against the full texts (2026-11-29)

- Full texts add: Ilma Naela Anjeli, mother of a five-month-old, "trapped" by a fire 200 m from her house in Palangka Raya; Adelina Saragih took her coughing son to the Rakat safe house; Rakat helped 84 people by 31 Aug. In Padang, parents Indah and Dika criticised the city for waiting "until it goes viral"; Walhi West Sumatra, PBHI and LP2M asked for a gender- and disability-aware response; LBH Padang mapped hotspots onto concessions (PT MSS, PT SJW) and set out five demands.
- The class action (case 292, Pontianak District Court, 17 Sep) names 10 defendants including the President and Vice-President, the forestry, environment, health and finance ministers, the police chief, the disaster agency, the West Kalimantan governor and police, and the district heads (Mongabay, 14 Oct). Lawyer: Glorio Sanen.
- Deaths named: volunteer firefighter Ahmad Rizani (27 Aug), teacher Lisna (Banjarmasin, late Sep), online motorcycle-taxi driver Hardiansyah (Palembang, 2 Oct); two killed in a haze-related pile-up in Lampung (6 Oct). MOH: 174,694 acute respiratory infections 18 Aug-21 Sep (40,363 in under-fives).
- Walhi South Kalimantan reported four oil palm firms to police; 11 South Sumatra residents are suing three timber firms; Komnas HAM called the state's failure "negligence"; CELIOS estimated Rp39-123 trillion in costs for January-August.
- The Straits Times (13 Oct) reports protests in South Sumatra and Jambi.
- The Mongabay English feature could not be re-fetched (blocked).



<!-- file: indonesia/2026-10-10_syahganda-oxygen-remark.md -->

---
title: "Indonesian communications chief: forests 'send oxygen' when there is no haze"
event_date: 2026-10-10
countries: [Indonesia, Malaysia, Singapore]
actors: [Syahganda Nainggolan (head, Government Communication Agency), social media users in Malaysia/Singapore]
reaction_types: [official deflection, online backlash]
sources:
  - outlet: Mothership
    title: "Indonesian govt official says forest fires 'beyond human error' & their forests 'send oxygen' if there's no haze"
    date: 2026-10-11
    url: https://mothership.sg/2026/10/indonesia-communications-head-when-no-smoke-send-oxygen/
    access: full text read (fetched 2026-11-28, _fulltext/text/028.md)
  - outlet: Malay Mail
    title: "'We send oxygen when there's no smoke': Indonesian official brushes off haze criticism in Malaysia, Singapore"
    date: 2026-10-12
    url: https://www.malaymail.com/amp/news/malaysia/2026/10/12/we-send-oxygen-when-theres-no-smoke-indonesian-official-brushes-off-haze-criticism-in-malaysia-singapore/238761
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/029.md)
  - outlet: New Straits Times
    title: "Indonesian official roasted over 'oxygen' response to haze"
    date: 2026-10-12
    url: https://www.nst.com.my/amp/news/nation/2026/10/1553658/indonesian-official-roasted-over-oxygen-response-haze
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/030.md)
  - outlet: South China Morning Post
    title: "Indonesia's haze rhetoric 'unempathetic': oxygen quip tests regional cooperation"
    date: 2026-10
    url: https://www.scmp.com/week-asia/health-environment/article/3370743/indonesias-haze-rhetoric-unempathetic-oxygen-quip-tests-regional-cooperation
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
retrieved: 2026-11-28
---

# Indonesian communications chief: forests "send oxygen" when there is no haze

## Summary

On 10 October 2026, in remarks reported by Kompas, Syahganda Nainggolan, the newly appointed head of Indonesia's Government Communication Agency, responded to criticism from Malaysia and Singapore. He said Jakarta understood their concerns and was explaining what it was doing about the fires. He also described the fires as a natural phenomenon beyond human error. Then he argued that Indonesia does not only send smoke: when there is no smoke, its forests supply the oxygen Singapore and Malaysia breathe.

## Reactions

### Government (Indonesia)

- Syahganda said Malaysia's and Indonesia's foreign ministers were in detailed talks on joint solutions. Anwar had sent a delegate through his foreign minister.
- Separately, Indonesian officials told The Straits Times they appreciated the offers of help from Singapore and Malaysia. A disaster agency spokesman said ground crews were preferred over foreign aircraft because low visibility made flying difficult.

### Public (Malaysia / Singapore)

- The remark was widely mocked online. One social media user sarcastically asked whether Syahganda thought Malaysia was on Mars (NST).
- SCMP said the remark renewed criticism of Indonesia's handling of the fires and was seen as lacking empathy.

### Government (Singapore)

- Senior Minister K Shanmugam responded on 19 October. See `singapore/2026-10-19_shanmugam-rebukes-oxygen-remark.md`.

## Key quote

"The oxygen in Singapore and Malaysia also comes from our forests" (Syahganda, Malay Mail).

## Notes

- The remark was cited again in coverage of Prabowo's apology a month later (Al Jazeera, 16 Nov).

## Checked against the full texts (2026-11-29)

- NST (full): named Malaysian netizens (Johari Johar: "is Malaysia a desert?"; Sheeren Ren; Azhar Za Lacabusier) and Stulang assemblyman Andrew Chen, who called the remark "a joke" and "unacceptable".



<!-- file: indonesia/2026-10-12_prabowo-orders-tougher-action.md -->

---
title: "Prabowo orders tougher firefighting; Jakarta says no national disaster declaration needed"
event_date: 2026-10-12
countries: [Indonesia, Singapore, Malaysia]
actors: [President Prabowo Subianto, Indonesian officials (Dudung)]
reaction_types: [domestic firefighting orders, rejection of disaster status]
sources:
  - outlet: Asia News Network (The Straits Times)
    title: "President Prabowo orders tougher action on Indonesia fires; foreign offers to help tackle haze not discussed"
    date: 2026-10-13
    url: https://asianews.network/?p=307415
    access: full text read (fetched 2026-11-28, _fulltext/text/032.md)
  - outlet: The Star (The Straits Times)
    title: "Prabowo orders tougher action on Indonesia fires; foreign offers to help tackle haze not discussed"
    date: 2026-10-13
    url: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/10/13/prabowo-orders-tougher-action-on-indonesia-fires-foreign-offers-to-help-tackle-haze-not-discussed
    access: full text read (fetched 2026-11-28, _fulltext/text/033.md)
  - outlet: The Star
    title: "Prabowo turns to experts to tackle Indonesia's peatland fires after swipe at researchers"
    date: 2026-09-28
    url: https://www.thestar.com.my/aseanplus/2026/09/28/prabowo-turns-to-experts-to-tackle-indonesia039s-peatland-fires-after-swipe-at-researchers
    access: full text read (fetched 2026-11-28, _fulltext/text/034.md)
retrieved: 2026-11-28
---

# Prabowo orders tougher firefighting; Jakarta says no national disaster declaration needed

## Summary

On 12 October 2026, with smoke over Singapore and Malaysia at its worst, Prabowo chaired a meeting and ordered stronger action against the fires. The offers of help from Singapore and Malaysia were not discussed there. An official named Dudung, who briefed reporters, ruled out declaring the fires a national disaster for now.

## Reactions

### Government (Indonesia)

- Before the meeting, Dudung said Prabowo was very concerned about the effect on neighbouring countries.
- He did not respond directly to Malaysia's complaints. He said nothing about specific instructions on transboundary haze and focused on Indonesia's own firefighting.
- In late September Prabowo had reportedly turned to peatland experts, after earlier criticising researchers (The Star headline, 28 Sept).

### Neighbours

- The meeting came two days after Grace Fu said she had offered help to Indonesia's environment minister, and four days after Anwar's call with Prabowo.

## Key quote

"We are still capable of handling it." (Dudung, on not declaring a national disaster, ANN)

## Notes

- Indonesian residents asked for the opposite. Some, like Firda in Palangka Raya, wanted the fires declared a national disaster (see `2026-10-22_indonesians-apologise-online.md`).
- Dudung Abdurachman is the Coordinating Minister for Political and Security Affairs (full ANN text).



<!-- file: indonesia/2026-10-21_prabowo-insult-remarks-and-backlash.md -->

---
title: "Prabowo warns countries that 'insult' Indonesia; critics at home push back"
event_date: 2026-10-21 to 2026-10-30
countries: [Indonesia, Singapore, Malaysia]
actors: [President Prabowo Subianto, Presidential Advisory Council member Ignasius Jonan, WALHI (Umi Ma'rufah), analysts, The Jakarta Post]
reaction_types: [nationalist rhetoric, threat to expose foreign firms, domestic criticism]
sources:
  - outlet: Mothership
    title: "Prabowo warns countries that 'insult' Indonesia over forest fires, vows to expose their companies"
    date: 2026-10-22
    url: https://mothership.sg/2026/10/prabowo-insult-forest-fires/
    access: full text read (fetched 2026-11-28, _fulltext/text/035.md)
  - outlet: The Online Citizen
    title: "Prabowo hits back at countries criticising Indonesia over haze, warns he will expose companies"
    date: 2026-10-22
    url: https://theonlinecitizen.com/2026/10/22/prabowo-hits-back-at-countries-criticising-indonesia-over-haze-warns-he-will-expose-companies
    access: full text read (fetched 2026-11-28, _fulltext/text/036.md)
  - outlet: Asia News Network (The Jakarta Post)
    title: "Haze crisis debate heats up ahead of ASEAN summit"
    date: 2026-10-23
    url: https://asianews.network/?p=309908
    access: full text read (fetched 2026-11-28, _fulltext/text/037.md)
  - outlet: The Jakarta Post
    title: "Nationalist rhetoric clouds Indonesia's haze accountability"
    date: 2026-10-30
    url: https://www.thejakartapost.com/indonesia/2026/10/30/nationalist-rhetoric-clouds-indonesias-haze-accountability
    access: opening paragraphs only (paywall; fetched 2026-11-28, _fulltext/text/038.md)
  - outlet: New Straits Times (AFP)
    title: "Focus turns to firms as Indonesia fire haze worsens"
    date: 2026-10-22
    url: https://www.nst.com.my/amp/opinion/columnists/2026/10/1561319/focus-turns-firms-indonesia-fire-haze-worsens
    access: full text read (fetched 2026-11-28, _fulltext/text/039.md)
retrieved: 2026-11-28
---

# Prabowo warns countries that "insult" Indonesia; critics at home push back

## Summary

At a cabinet meeting in Jakarta on 21 October 2026, Prabowo said Indonesia had faced repeated criticism from abroad and would not accept being disparaged forever. Without naming any country, he warned that Indonesia would eventually reveal companies from those countries that were involved in the fires. He said many corporations bore responsibility. He ordered police, prosecutors and the forestry ministry to investigate, and said the permits of firms found to have broken the rules could be revoked.

## Reactions

### Government and political figures (Indonesia)

- **Ignasius Jonan**, a member of the Presidential Advisory Council, also pushed back at Singapore and Malaysia in an Instagram video. He urged them to cooperate with Indonesia and to hold their own companies to account.
- The next day the energy minister threatened gas export curbs. See `2026-10-24_gas-export-cut-row.md`.

### Civil society and media (Indonesia)

- **WALHI campaigner Umi Ma'rufah** criticised Prabowo for focusing on supposed foreign insults instead of his government's responsibility for fires that were still choking Indonesians. She also pointed out that some firms prosecuted in the past had never paid their fines or restored the land.
- A commentator quoted by The Jakarta Post asked whether the debates would put out the fires, and urged the countries to cooperate under the ASEAN haze agreement.
- **The Jakarta Post (30 Oct)** reported concern that the government was using nationalist feeling to deflect scrutiny of its handling of the fires, and recasting legitimate criticism as hostility.
- **Unverified (2026-11-29):** the earlier version said protesters in gas masks demonstrated outside China's embassy in Jakarta on 22 October (AFP). None of the fetched texts mentions this, including the full AFP piece (NST, 22 Oct). Treat as unconfirmed until a source is found.

## Key quote

Prabowo took aim at "certain countries that like to insult Indonesia" (Mothership).

## Notes

- Within four weeks Prabowo's public tone changed sharply, from this warning to a formal apology at the ASEAN summit on 15 November.

## Checked against the full texts (2026-11-29)

- Mothership (full): on 19 Oct National Police chief **Suyudi Ario Seto** said foreign parties, some from neighbouring countries, were suspected of involvement, and 98 corporations were under investigation.
- ANN (full): former trade minister Muhammad Lutfi hit back on social media (20 Oct); on 22 Oct Prabowo said Indonesians could take over the management of plantations whose permits are revoked; his approval ratings were at their lowest ahead of his second anniversary. Hikmahanto Juwana: "will these debates put out the fires in Kalimantan and Sumatra? No, they will not."
- The Online Citizen (full): the remarks followed Syed Saddiq's call (reported 16 Oct) for Indonesia to be treated as an "outcast"; Anwar defended Malaysia's engagement with Jakarta.



<!-- file: indonesia/2026-10-22_indonesians-apologise-online.md -->

---
title: "'We're truly sorry': ordinary Indonesians apologise online and ask neighbours to pressure Jakarta"
event_date: 2026-10-12 to 2026-10-22
countries: [Indonesia, Malaysia, Singapore]
actors: [Indonesian social media users, Hikmahanto Juwana (University of Indonesia)]
reaction_types: [online apologies, citizen activism, calls for foreign pressure]
sources:
  - outlet: Asia News Network (The Jakarta Post)
    title: "'I'm sorry': Indonesians apologise, urge foreign pressure over haze"
    date: 2026-10-22
    url: https://asianews.network/?p=309924
    access: full text read (fetched 2026-11-28, _fulltext/text/040.md)
  - outlet: The Jakarta Post
    title: "'I'm sorry': Indonesians apologize, urge foreign pressure over haze"
    date: 2026-10-22
    url: https://www.thejakartapost.com/indonesia/2026/10/22/im-sorry-indonesians-apologize-urge-foreign-pressure-over-haze
    access: opening paragraphs only (paywall; fetched 2026-11-28, _fulltext/text/041.md)
retrieved: 2026-11-28
---

# "We're truly sorry": ordinary Indonesians apologise online and ask neighbours to pressure Jakarta

## Summary

While officials in Jakarta were taking a combative line, many ordinary Indonesians used TikTok, Threads and other platforms to vent their frustration, apologise to Malaysians and Singaporeans, and ask people across the region to put pressure on their government.

## Reactions

### Public (Indonesia)

- **Firda Ayu Wahyuni**, a homemaker in Palangka Raya, Central Kalimantan, posted a video of orange skies over her city. It drew millions of views and was picked up by news outlets. She hoped it would push the regional and central governments to respond faster and declare the fires a national disaster.
- **Andreas Pandu**, an office worker in Jakarta, asked Southeast Asians, whom he called SEAblings, to speak up. He argued that foreigners can criticise the Indonesian government more freely than Indonesians, and that outside criticism might push it to act.
- **Zila**, a doctor in Jakarta, posted an apology to Malaysians and Singaporeans on 12 October. She translates information for friends abroad and hoped people overseas would protest to the Indonesian government, or even take legal action.

### Experts

- **Hikmahanto Juwana**, an international law professor at the University of Indonesia, said taking Indonesia to an international court was probably not feasible. He suggested using ASEAN mechanisms instead, which rely on the affected country's consent. He argued that if Indonesia put its ego aside and accepted help, neighbours would be less angry and Indonesians would see their government acting.

## Key quote

"We're truly sorry for the haze." (Zila, Threads post, via ANN / The Jakarta Post)

## Notes

- These posts came after the oxygen remark (10 Oct) and while the "insult" exchange (21 Oct) was unfolding. They show a split between official rhetoric and some public opinion in Indonesia.

## Checked against the full texts (2026-11-29)

- ANN (full): Arrmanatha had said Prabowo approved accepting foreign help, "but neither offers have yet to take ground"; Dudung (after the 19 Oct ministerial meeting): "Don't be swayed by claims that we're doing nothing." Forestry Minister Raja Juli Antoni suspended six more permits (32 companies in total).



<!-- file: indonesia/2026-10-23_police-name-corporate-suspects.md -->

---
title: "Indonesian police name corporate suspects as enforcement push gathers pace"
event_date: 2026-08-31 to 2026-11-15
countries: [Indonesia]
actors: [Indonesian National Police (Bareskrim), Ministry of Environment/Forestry, NGOs (WALHI, ClientEarth)]
reaction_types: [criminal investigation, administrative sanctions, permit revocation]
sources:
  - outlet: New Straits Times (Bernama, citing Antara)
    title: "Indonesian police link 11 firms to forest, land fires"
    date: 2026-10-23
    url: https://www.nst.com.my/amp/world/region/2026/10/1561665/indonesian-police-link-11-firms-forest-land-fires
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/042.md)
  - outlet: Asia News Network
    title: "Indonesia names 20 companies as forest fire suspects in crackdown on haze culprits"
    date: 2026-10 (late October)
    url: https://asianews.network/?p=311458
    access: full text read (fetched 2026-11-28, _fulltext/text/043.md)
  - outlet: The Jakarta Post (AFP)
    title: "Focus turns to firms as Indonesia fire haze worsens"
    date: 2026-10-22
    url: https://thejakartapost.com/world/2026/10/22/focus-turns-to-firms-as-indonesia-fire-haze-worsens
    access: opening paragraphs only (paywall; fetched 2026-11-28, _fulltext/text/044.md)
  - outlet: Mongabay Indonesia
    title: "Ratusan Orang Tersangka Karhutla, Bagaimana Penegakan Hukum Korporasi?"
    date: 2026-09-10
    url: https://mongabay.co.id/2026/09/10/ratusan-orang-tersangka-karhutla-bagaimana-penegakan-hukum-korporasi/
    access: full text read (fetched 2026-11-28, _fulltext/text/024.md)
retrieved: 2026-11-28
---

# Indonesian police name corporate suspects as enforcement push gathers pace

## Summary

Indonesia's legal action against companies grew from inspections in late August to criminal suspects in late October:

- **31 Aug:** Authorities were inspecting 19 companies linked to fires covering 11,047 ha in seven provinces (Reuters, cited by NGOs).
- **By 10 Sept:** Hundreds of individuals had been named suspects. NGOs said corporate enforcement was lagging (Mongabay Indonesia).
- **22 Oct:** Indonesia announced administrative sanctions against dozens of firms and criminal proceedings against 125 individuals and corporations (AFP).
- **23 Oct:** Police named 11 corporations as suspects, three of them foreign-invested. They said owners and shareholders could be held responsible, and that 98 police reports on corporate-linked fires had moved to formal investigation (Antara via Bernama).
- **Late Oct:** The number of companies named as suspects rose to 20 (ANN).
- **15 Nov:** Prabowo told ASEAN leaders that 17 concessions had been revoked and 104 companies were under police investigation (see the apology file).

## Reactions

### Civil society

- **WALHI (Umi Ma'rufah)** said firms prosecuted in earlier years had often not paid their fines or restored the land, so the real test was whether the government had the will to enforce.
- **ClientEarth lawyer Azam Hawari** said firms can be legally responsible even when fires start by accident or outside their concessions (AFP).

## Notes

- This file covers Indonesia's own legal action, which ran alongside Singapore's THPA notices. Singapore ministers repeatedly described their actions as in line with Prabowo's crackdown.

## Checked against the full texts (2026-11-29)

- ANN (full, 29 Oct briefing in Pontianak): 20 companies named suspects, four foreign-owned (initials HKI, RKA, API, AI; investors from Singapore, Malaysia and South Korea); 22 of the 97 companies under investigation have foreign backing (Singapore 9, Malaysia 8, Britain 2, China, Japan, South Korea 1 each); police asked for 23 permits to be revoked; 245 individual suspects.
- The 11 suspects of 23 Oct were announced by police chief Suyudi Ario Seto (not named in the earlier note). The police chief in early September was Listyo Sigit Prabowo (Mongabay Indonesia), so the post changed hands between September and October.
- Corporate replies (AFP, full): First Resources said fires "originating outside our boundaries" spread in; APP said supplier fires do not necessarily mean deliberate burning. SMU's Holly Yang mapped owners, creditors and investors of the listed concessions.



<!-- file: indonesia/2026-10-24_gas-export-cut-row.md -->

---
title: "Indonesia cuts pipeline gas to Singapore amid the haze row"
event_date: 2026-10-21 to 2026-10-30
countries: [Indonesia, Singapore, Malaysia]
actors: [Energy Minister Bahlil Lahadalia, President Prabowo, PM Lawrence Wong, Energy Minister Tan See Leng, Energy Market Authority, Investment Minister Rosan Roeslani, Foreign Ministry spokesperson Yvonne Mewengang, Dafri Agussalim (Gadjah Mada University)]
reaction_types: [economic retaliation (alleged), diplomatic dispute, de-escalation]
sources:
  - outlet: Eco-Business
    title: "Indonesia signals gas export curbs for countries that do not 'respect' it"
    date: 2026-10-22
    url: https://www.eco-business.com/news/indonesia-signals-gas-export-curbs-for-countries-that-do-not-respect-it/
    access: full text read (fetched 2026-11-28, _fulltext/text/045.md)
  - outlet: Asia News Network (The Jakarta Post)
    title: "Ministers up ante in Indonesia-Singapore row"
    date: 2026-10-27
    url: https://asianews.network/?p=310802
    access: full text read (fetched 2026-11-28, _fulltext/text/046.md)
  - outlet: Metro TV News
    title: "Bahlil Assures Indonesia Has Not Violated Gas Export Contract with Singapore"
    date: 2026-10-26
    url: https://www.metrotvnews.com/read/KXyCmp51-bahlil-assures-indonesia-has-not-violated-gas-export-contract-with-singapore
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/047.md)
  - outlet: Asia News Network (The Straits Times)
    title: "Indonesia minister accuses Singapore of reselling LNG amid calls to ease bilateral tensions"
    date: 2026-10-30
    url: https://asianews.network/?p=311692
    access: full text read (fetched 2026-11-28, _fulltext/text/048.md)
  - outlet: Katadata
    title: "Indonesia Kurangi Ekspor Gas ke Singapura per Hari Ini, Buntut Kritik Karhutla?"
    date: 2026-10-24
    url: https://katadata.co.id/amp/berita/energi/6adc40d50f6b8/indonesia-kurangi-ekspor-gas-ke-singapura-per-hari-ini-buntut-kritik-karhutla
    access: full text read (fetched 2026-11-28, _fulltext/text/049.md)
retrieved: 2026-11-28
---

# Indonesia cuts pipeline gas to Singapore amid the haze row

## Summary

A day after Prabowo's "insult" remarks, Energy Minister Bahlil Lahadalia warned that Indonesia might stop gas exports to countries that do not respect it. On 24 October Indonesia cut 31 million standard cubic feet per day (MMSCFD) from pipeline gas exports to Singapore, citing domestic demand. Bahlil said this was about 8% of the 409.55 MMSCFD exported by pipeline and within the minimum contract volumes. Singapore's Energy Market Authority said the actual reduction amounted to less than 2% of the country's daily gas demand. Many observers linked the cut to the haze dispute.

## Reactions

### Government (Indonesia)

- **21–22 Oct:** After the cabinet meeting, Bahlil said Indonesia might not renew export contracts with neighbours. At a gas field opening off East Kalimantan he said he would not hesitate to halt exports to countries that disrespect Indonesia, and called the policy "survival mode", with resources going to domestic needs first. He named no country. Five months earlier he had promised producers that export quotas would not be cut in 2026.
- **26 Oct:** He said Indonesia had broken no contract, that the cut followed Prabowo's instructions, and that Indonesia was still supplying 146 LNG cargoes. He told Singapore not to lecture Indonesia about honouring contracts. Later he accused Singapore of reselling LNG.
- **Foreign Ministry spokesperson Yvonne Mewengang** said Indonesia remained committed to working with its neighbours on fire control.
- **29 Oct:** Investment Minister Rosan Roeslani said Singapore's investment commitments were intact despite the disputes.

### Government (Singapore)

- **PM Lawrence Wong**, without naming Indonesia, urged all parties to gas contracts to honour their commitments. He said Singapore would keep standing up for its national interests.
- **Energy Minister Tan See Leng** called "resource nationalism" a concerning trend at an energy conference, also without naming a country.

### Analysts

- **Dafri Agussalim**, an international relations scholar at Gadjah Mada University, said relations were at a low. He called Jakarta's handling of the haze narrow-minded and nationalistic, and said quiet diplomacy would have worked better.
- Observers noted that the cut affected no other country and came in the middle of the haze dispute (ANN).

## Key quote

Bahlil: "Do not lecture us, especially the energy ministry, on the importance of honoring contracts" (ANN / The Jakarta Post).

## Notes

- Singapore generates about 95% of its electricity from natural gas, but LNG made up more than half of its gas imports in 2024. The pipeline contracts with Indonesia expire at the end of 2028 (Eco-Business, citing MTI).
- Jakarta floated a similar halt in 2011 and later said only the supply source would change (Eco-Business).

## Checked against the full texts (2026-11-29)

- Katadata (full): SKK Migas head Djoko Siswanto announced the cut on the evening of 23 Oct (Natuna 15 BBTUD, Sumatra 16 BBTUD), only for Singapore; Bahlil on 21 Oct: "if other countries take a different view of us, be careful".
- The Jakarta Post (30 Oct, opening paragraphs): Bahlil also signalled on 26 Oct that Indonesia was reconsidering a plan to sell electricity to Singapore.
- ANN (30 Oct, full): Bahlil's LNG re-export claim was made on 29 Oct; EMA said the actual cut was 17 billion BTU a day over 18 days. National Economic Council chair Luhut (27 Oct): "Why would we fight with Singapore? There's no reason to." Kadin's Shinta Kamdani hoped the Balakrishnan-Prabowo meeting would ease tensions. Communications Minister Meutya Hafid called for restraint after former Singapore NMP Calvin Cheng suggested Singapore could cut Indonesia's internet connectivity.
- Related headlines (not read): "Singapore embassy rejects claims of meeting with Indonesian figures, says it's 'disinformation'"; "Singapore reaches out to cool diplomatic row".



<!-- file: indonesia/2026-11-15_prabowo-apologises-at-asean-summit.md -->

---
title: "Prabowo apologises to Singapore and Malaysia at the ASEAN Summit in Manila"
event_date: 2026-11-15
countries: [Indonesia, Singapore, Malaysia, Brunei, Philippines]
actors: [President Prabowo Subianto, Philippine Foreign Secretary Theresa Lazaro, ASEAN leaders incl. PM Lawrence Wong and Sultan Hassanal Bolkiah]
reaction_types: [formal apology, enforcement figures, prevention pledge]
sources:
  - outlet: Al Jazeera
    title: "Indonesian president apologises to Singapore, Malaysia for wildfire haze"
    date: 2026-11-16
    url: https://www.aljazeera.com/news/2026/11/16/indonesian-president-apologises-to-singapore-malaysia-for-wildfire-haze
    access: full text read (fetched 2026-11-28, _fulltext/text/050.md)
  - outlet: Bernama
    title: "Prabowo Apologises To Malaysia, Singapore Over Transboundary Haze"
    date: 2026-11-16
    url: https://bernama.com/en/news.php?id=2634904
    access: full text read (fetched 2026-11-28, _fulltext/text/051.md)
  - outlet: Malay Mail
    title: "Indonesia's Prabowo tells Asean Summit haze 'not our fault' but apologises to Malaysia, Singapore"
    date: 2026-11-16
    url: https://www.malaymail.com/news/world/2026/11/16/indonesias-prabowo-tells-asean-summit-haze-not-our-fault-but-apologises-to-malaysia-singapore/243447
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/052.md)
  - outlet: Mothership
    title: "Indonesian president Prabowo apologises to S'pore & M'sia over haze"
    date: 2026-11-16
    url: https://mothership.sg/2026/11/prabowo-apologise-singapore-malaysia-transboundary-haze/
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/053.md)
  - outlet: South China Morning Post
    title: "Indonesia's Prabowo apologises to Singapore, Malaysia over transboundary haze"
    date: 2026-11-15
    url: https://www.scmp.com/news/asia/southeast-asia/article/3374510/indonesias-prabowo-apologises-singapore-malaysia-over-transboundary-haze
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
  - outlet: Khaleej Times (Reuters)
    title: "Indonesia President conveys apology to Singapore, Malaysia over wildfire haze"
    date: 2026-11-15
    url: https://www.khaleejtimes.com/world/asia/indonesia-president-apology-singapore-malaysia-wildfire-haze
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
retrieved: 2026-11-28
---

# Prabowo apologises to Singapore and Malaysia at the ASEAN Summit in Manila

## Summary

On Sunday 15 November 2026, at a plenary session of the 49th ASEAN Summit in Manila, President Prabowo Subianto apologised to Malaysia and Singapore, on behalf of the Indonesian government and people, for the haze from fires that took nearly four months to bring under control. He also told leaders the haze was not Indonesia's fault and that Indonesia had done its best. The Presidential Secretariat posted the remarks on YouTube.

## Reactions

### Government (Indonesia)

- **Enforcement record presented:** 17 concessions revoked, 104 companies under police investigation, 11 companies charged with 23 more lined up, 71,000 firefighters deployed, 16 deaths among firefighters, and two helicopters lost.
- **Policy:** Zero tolerance for companies that contribute to fires. He also said Indonesia would move from firefighting towards prevention and set up a new agency for wildfire prevention.

### Regional

- **Philippine Foreign Secretary Theresa Lazaro** said Jakarta was very frank about its efforts. She said leaders encouraged member states to ratify the agreement setting up the ASEAN Coordinating Centre for Transboundary Haze Pollution Control.
- Al Jazeera's sources include no direct response from Singapore or Malaysia to the apology.

## Key quote

"we apologise if we have created suffering for the people of Singapore and Malaysia" (Prabowo, Bernama).

## Notes

- **Framing:** Al Jazeera wrote that Malaysia and Singapore had "refrained from criticising Indonesia". That holds for their criticism of the Indonesian state, but Singapore ministers had openly criticised the oxygen remark and the companies involved.
- By the time of the apology the haze had largely cleared. On 12 November the ASEAN Specialised Meteorological Centre issued a notice saying there was no transboundary smoke haze in the southern region.
- Wildfires had burned about 2.88 million ha in 2026 by mid-November (Nusantara Atlas, via Reuters).
- Indonesia last apologised in a similar way in 2013, when President Yudhoyono did so.

## Checked against the full texts (2026-11-29)

- Bernama (full): Prabowo called the El Nino "the harshest in 50 years". ASEAN foreign ministers (14 Nov, Bernama/PNA): Lazaro said Singapore and Malaysia were "very cordial" to Indonesia's statement ("Singapore remarked positively, and Malaysia, the same thing").



# ===== BRUNEI =====



<!-- file: brunei/2026-08-30_joint-press-release-public-advisory.md -->

---
title: "Brunei agencies issue joint haze advisory as Borneo hotspots surge"
event_date: 2026-08-30 to 2026-08-31
countries: [Brunei]
actors: [Ministry of Health, Department of Environment, Parks and Recreation (JASTRe), Brunei Darussalam Meteorological Department (BDMD), Fire and Rescue Department]
reaction_types: [public health advisory, open-burning ban reminder, public information]
sources:
  - outlet: Asia News Network (Borneo Bulletin)
    title: "Brunei public advised to take precautions amid haze"
    date: 2026-08-31
    url: https://asianews.network/?p=297706
    access: full text read (fetched 2026-11-28, _fulltext/text/001.md)
  - outlet: The Star (Xinhua)
    title: "Haze affecting Brunei as hotspots increase across Borneo"
    date: 2026-08-30
    url: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/08/30/haze-affecting-brunei-as-hotspots-increase-across-borneo
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/002.md)
  - outlet: The Star (Borneo Bulletin)
    title: "Haze lowers visibility across Brunei"
    date: 2026-09-02
    url: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/09/02/haze-lowers-visibility-across-brunei
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/003.md)
retrieved: 2026-11-28
---

# Brunei agencies issue joint haze advisory as Borneo hotspots surge

## Summary

Brunei had been hazy since 18 August 2026, with visibility at Brunei International Airport of 6 to 9 km. Satellite data from the ASEAN Specialised Meteorological Centre showed hotspot counts on Borneo, mostly in Central and West Kalimantan, of 514 on 27 August, 1,734 on 28 August and 1,180 on 29 August. Southwesterly monsoon winds carried the smoke towards Brunei. On 30 August JASTRe, the Ministry of Health and the Meteorological Department issued a joint press release. On 31 August visibility fell to 2 km.

## Reactions

### Government

- **Ministry of Health:** At moderate PSI (50–100), people may have minor coughs, eye irritation and a runny nose. People with asthma, lung or heart disease, pregnant women, children, the elderly and people with dust allergies should cut back on outdoor exertion. Anyone with persistent or worsening breathing symptoms should go to a health centre.
- **JASTRe:** Would publish air quality updates on RTB radio, its website and Instagram.
- **Meteorological Department:** Forecast August rainfall 20–40% below normal and maximum temperatures of 33–36°C, and expected the haze to continue.
- **Public duties:** People were told not to burn anything in the open, to report bush and forest fires to the Fire and Rescue Department on 995, and to use the Darussalam Hotline 123 for complaints and health information.

### Public

- These sources record no individual public reactions.

## Notes

- Brunei's response was technocratic and focused on public health. It came from line agencies, with no political statements aimed at Indonesia. Brunei's diplomatic position was expressed through the Malaysia–Brunei talks (see `regional/2026-08-22_malaysia-brunei-alc27-asean-mechanism.md`).

## Checked against the full texts (2026-11-29)

- All Brunei pages were re-fetched and read; they still contain no individual public reactions.



<!-- file: brunei/2026-09-01_moh-advisory-and-joint-statement.md -->

---
title: "Brunei ministries issue joint statement; Ministry of Health expands haze advice"
event_date: 2026-09-01 to 2026-09-02
countries: [Brunei]
actors: [Ministry of Development, Ministry of Health, Ministry of Home Affairs, JASTRe]
reaction_types: [inter-ministerial statement, public health advisory, monitoring change]
sources:
  - outlet: Asia News Network (Borneo Bulletin)
    title: "Brunei health ministry issues public haze advisory"
    date: 2026-09-02
    url: https://asianews.network/?p=298327
    access: full text read (fetched 2026-11-28, _fulltext/text/004.md)
  - outlet: Asia News Network (Borneo Bulletin)
    title: "Haze eases as air quality improves in Brunei"
    date: 2026-09-04
    url: https://asianews.network/?p=298899
    access: full text read (fetched 2026-11-28, _fulltext/text/005.md)
retrieved: 2026-11-28
---

# Brunei ministries issue joint statement; Ministry of Health expands haze advice

## Summary

On Tuesday 1 September 2026 the Ministry of Development, the Ministry of Health and the Ministry of Home Affairs issued a Joint Statement on the Haze Situation in Brunei Darussalam. The Ministry of Health then published more detailed advice for households. From 2pm the same day, JASTRe began including PM2.5 fine-particle readings in Brunei's PSI, which made the index more accurate for smoke haze.

## Reactions

### Government

- **Ministry of Health:** Said haze can cause coughing, eye irritation and a runny nose, and can worsen asthma, lung disease and heart disease. Its practical advice:
  - Wash face and hands after being outdoors, and drink enough fluids.
  - Limit time outdoors and wear a properly fitted mask when necessary, especially if the haze worsens.
  - Consider a HEPA air purifier indoors.
  - People with chronic illness should keep taking their prescribed medicine.
  - Anyone with a persistent cough or cold, allergies or breathing difficulty should see a doctor promptly.
- **JASTRe (Ministry of Development):** Added PM2.5 to the PSI from 1 September, and asked the public to follow its air quality updates.

### Public

- These sources report no individual public reactions.

## Notes

- Bringing in a three-ministry statement, including Home Affairs, which oversees disaster management and fire services, moved the response up from line agencies to a whole-of-government footing.



<!-- file: brunei/2026-09-05_unhealthy-psi-workplaces-and-recovery.md -->

---
title: "All four Brunei districts hit unhealthy PSI; workplaces told to step up precautions; air clears by October"
event_date: 2026-09-05 to 2026-10-21
countries: [Brunei]
actors: [Ministry of Health, JASTRe, employers/workplaces, Institute of Brunei Technical Education (IBTE)]
reaction_types: [health advisory, workplace safety, business continuity, monitoring]
sources:
  - outlet: The Star (Borneo Bulletin/ANN)
    title: "Haze blankets Brunei as all districts hit unhealthy levels"
    date: 2026-09-05
    url: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/09/05/haze-blankets-brunei-as-all-districts-hit-unhealthy-levels
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/006.md)
  - outlet: The Star (Borneo Bulletin/ANN)
    title: "Brunei workplaces reminded to exercise heightened precautions during hazy conditions"
    date: 2026-09-05
    url: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/09/05/brunei-workplaces-reminded-to-exercise-heightened-precautions-during-hazy-conditions
    access: full text read (fetched 2026-11-28, _fulltext/text/007.md)
  - outlet: The Star (Borneo Bulletin/ANN)
    title: "Haze worsens in Brunei's Belait district as PSI reaches 152"
    date: 2026-09-07
    url: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/09/07/haze-worsens-in-brunei039s-belait-district-as-psi-reaches-152
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/008.md)
  - outlet: Institute of Brunei Technical Education
    title: "IBTE BCP and Haze Response Plan"
    date: 2026-09-02
    url: https://ibte.edu.bn/cms-content/uploads/2026/09/IBTE-BCP-AND-HAZE-RESPONSE-PLAN-02092026-compressed.pdf
    access: full text read (fetched 2026-11-28, _fulltext/text/009.md)
  - outlet: The Star (Borneo Bulletin/ANN)
    title: "Brunei-Muara haze reaches unhealthy level"
    date: 2026-09-10
    url: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/09/10/brunei-muara-haze-reaches-unhealthy-level
    access: full text read (fetched 2026-11-28, _fulltext/text/010.md)
  - outlet: The Star (Borneo Bulletin/ANN)
    title: "Brunei air quality at moderate levels nationwide"
    date: 2026-09-27
    url: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/09/27/brunei-air-quality-at-moderate-levels-nationwide
    access: full text read (fetched 2026-11-28, _fulltext/text/011.md)
  - outlet: The Star (Borneo Bulletin/ANN)
    title: "Brunei's air quality remains good after rainfall"
    date: 2026-10-21
    url: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/10/21/bruneis-air-quality-remains-good-after-rainfall
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/012.md)
retrieved: 2026-11-28
---

# All four Brunei districts hit unhealthy PSI; workplaces told to step up precautions; air clears by October

## Summary

Brunei's worst days were in early September. On the morning of 5 September all four districts (Brunei-Muara, Belait, Tutong and Temburong) had PSI above 100. Belait reached 137 on 6 September and 152 on the afternoon of 7 September. Conditions improved quickly from 9 September, although Brunei-Muara went back into the unhealthy range on 10 September. Readings stayed mostly moderate through late September and the first half of October, and were good across all districts by 21 October after rain.

## Reactions

### Government

- **Ministry of Health:** Its advice was tied to PSI bands. In the unhealthy range (101–200), people should cut down on strenuous or prolonged outdoor activity and avoid unnecessary exposure. In the moderate range, normal outdoor activity could continue.
- **JASTRe:** Published PSI updates five times a day (7am, 9am, 11am, 2pm and 4pm) throughout the hazy period.
- **Workplaces:** The Safety, Health and Environment National Authority (SHENA) issued a Workplace Safety and Health Notice reminding employers of their duties under the Workplace Safety and Health Act: progressively stricter measures as PSI rises, less strenuous outdoor work, HEPA purifiers, N95 respirators where the risk assessment calls for them.

### Organisations

- **IBTE (Institute of Brunei Technical Education)** published a haze response and business continuity plan for staff and students on 2 September. It covered extra protection for vulnerable people, cleaner-air arrangements, approved remote learning or work where appropriate, and exams following government arrangements. Students on industrial attachment were to follow their host company's haze and safety procedures.

### Public

- These sources record no individual public reactions.

## Notes

- Brunei's episode was shorter and milder than Singapore's or Sarawak's, and the coverage reflects that. It consists mostly of air-quality bulletins and agency advice from the Borneo Bulletin.

## Checked against the full texts (2026-11-29)

- 5 Sep, 9am (The Star, full): Brunei-Muara 155, Belait 164, Temburong 104, Tutong 123. The article calls Brunei-Muara's 155 "the highest" although Belait's figure is higher; the source is inconsistent.



<!-- file: brunei/2026-09_schools-switch-to-home-based-learning.md -->

---
title: "Brunei schools switch to home-based learning and adapt exam arrangements"
event_date: 2026-09 (early September)
countries: [Brunei]
actors: [Ministry of Education, Sultan Haji Hassanal Bolkiah Arabic School (Rimba), Duli Pengiran Muda Al-Muhtadee Billah College, teachers, parents]
reaction_types: [school closures / remote learning, exam adaptations]
sources:
  - outlet: Asia News Network (Borneo Bulletin)
    title: "Brunei schools adapt amid ongoing haze"
    date: 2026-09
    url: https://asianews.network/?p=299546
    access: full text read (fetched 2026-11-28, _fulltext/text/013.md)
retrieved: 2026-11-28
---

# Brunei schools switch to home-based learning and adapt exam arrangements

## Summary

Because of the haze, Brunei's schools moved to home-based learning (HBL) while preparing for public examinations. Individual schools set their own arrangements in consultation with the Ministry of Education.

## Reactions

### Schools

- **Sultan Haji Hassanal Bolkiah Arabic School, Rimba:** Teachers gave online lessons and learning packs. For written exams, students had to arrive on time, wear masks if needed and wait in a designated room. Students with breathing problems were told to bring their medication. An oral exam went ahead in person. Headmaster Haji NorHisyam bin Haji Mohd Noor asked students to join online lessons on time, and asked parents to provide what students needed for study and to report health concerns straight away.
- **Duli Pengiran Muda Al-Muhtadee Billah College (Maktab Duli):** Taught online for three days before end-of-month exams. After feedback from teachers and consultation with the Ministry of Education, pre-university students returned to air-conditioned classrooms. Principal Dayangku Hajah Nooramaliatifah binti Pengiran Haji Ahmad said the focus was on safety, wellbeing and keeping academic progress going. A college survey found no major problems with internet or device access. She credited teachers' preparation, including their use of AI tools, for the smooth move online.

### Parents

- Schools asked parents to keep children hydrated, support their physical and mental health, and give them quiet study space at home.

## Notes

- The article does not give the ministry's own instructions in detail, and it quotes no students.



# ===== REGIONAL =====



<!-- file: regional/2026-06-24_siia-red-haze-outlook.md -->

---
title: "SIIA rates 2026 haze risk 'red' for Brunei, Indonesia, Malaysia and Singapore"
event_date: 2026-06-24
countries: [Singapore, Malaysia, Indonesia, Brunei]
actors: [Singapore Institute of International Affairs (SIIA), ASEAN Sub-Regional Ministerial Steering Committee on Transboundary Haze Pollution]
reaction_types: [early warning, think-tank analysis]
sources:
  - outlet: SIIA (media release)
    title: "SIIA Haze Outlook 2026 Warns of High Risk of Severe Transboundary Haze Event"
    date: 2026-06-24
    url: https://siiaonline.org/siia-haze-outlook-2026-media-release
    access: full text read (fetched 2026-11-28, _fulltext/text/094.md)
  - outlet: Nation Thailand
    title: "ASEAN warned of severe transboundary haze risk as El Niño returns"
    date: 2026-06-24
    url: https://www.nationthailand.com/news/asean/40067840
    access: full text read (fetched 2026-11-28, _fulltext/text/095.md)
  - outlet: Malaysiakini
    title: "(SIIA red alert, June 2026)"
    date: 2026-06-24
    url: https://www.malaysiakini.com/news/778108
    access: full text read (fetched 2026-11-28, _fulltext/text/096.md)
  - outlet: Asia News Network (Borneo Bulletin)
    title: "ASEAN hotspot count surges to 86 percent as El Niño raises haze concerns"
    date: 2026-07-10
    url: https://asianews.network/asean-hotspot-count-surges-to-86-percent-as-el-nino-raises-haze-concerns/
    access: full text read (fetched 2026-11-28, _fulltext/text/097.md)
  - outlet: ASEAN Secretariat
    title: "Twenty-seventh Meeting of the Sub-Regional Ministerial Steering Committee on Transboundary Haze Pollution"
    date: 2026-07-09
    url: https://asean.org/twenty-seventh-meeting-of-the-sub-regional-ministerial-steering-committee-on-transboundary-haze-pollution/
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 307: blocked or missing)
retrieved: 2026-11-28
---

# SIIA rates 2026 haze risk "red" for Brunei, Indonesia, Malaysia and Singapore

## Summary

On 24 June 2026 the Singapore Institute of International Affairs raised its Haze Outlook 2026 to red, the top level on its scale. This was only the second red rating since the outlook began in 2019. It warned of a high risk of severe haze affecting Brunei, Indonesia, Malaysia and Singapore, and named August–September as the peak. The causes it listed were El Niño, a positive Indian Ocean Dipole, demand for biofuels, and economic pressures.

## Reactions

### Organisations

- SIIA called the outlook a test of whether governments, businesses and communities could work together to prevent fires. It argued that haze prevention belongs within sustainable land management and climate adaptation, and needs proper funding.

### Governments (ASEAN)

- On 9 July in Bali, ministers from Brunei, Indonesia, Malaysia, Singapore, Thailand and Timor-Leste met under the chairmanship of Indonesian Environment Minister Jumhur Hidayat. They noted that hotspot counts across southern ASEAN in the first half of 2026 were up about 86% on 2025, and warned that the risk could grow. They also welcomed Indonesia's progress towards setting up the ASEAN Coordinating Centre for Transboundary Haze Pollution Control.
- On 3 August the ASEAN Specialised Meteorological Centre raised the southern ASEAN region to Alert Level 2 (Singapore parliamentary reply).

## Notes

- Background to the whole collection: the reactions from August to November followed warnings that had been issued well in advance.

## Checked against the full texts (2026-11-29)

- SIIA release (full): risks also included fertiliser and fuel price shocks from the Strait of Hormuz disruptions and rising biofuel demand (Khor Yu-Leng). The July MSC meeting in Bali was attended by Brunei's Deputy Minister of Development Nor Imtihan; next AATHP meetings in Da Nang (October, later reported as December) and the 28th MSC in Malaysia in 2027.



<!-- file: regional/2026-08-22_malaysia-brunei-alc27-asean-mechanism.md -->

---
title: "Malaysia and Brunei agree to take haze to ASEAN at annual leaders' consultation"
event_date: 2026-08-20 to 2026-08-22
countries: [Malaysia, Brunei, Indonesia]
actors: [PM Anwar Ibrahim, Sultan Hassanal Bolkiah, Foreign Minister Mohamad Hasan, Malaysian High Commissioner to Brunei Mohd Aini Atan]
reaction_types: [bilateral leader diplomacy, ASEAN escalation, disaster cooperation MoU]
sources:
  - outlet: The Star (Bernama)
    title: "Malaysia, Brunei agree to use Asean mechanism to tackle transboundary haze"
    date: 2026-08-22
    url: https://www.thestar.com.my/news/nation/2026/08/22/malaysia-brunei-agree-to-use-asean-mechanism-to-tackle-transboundary-haze
    access: full text read (fetched 2026-11-28, _fulltext/text/099.md)
  - outlet: Bernama
    title: "Issue Of Haze To Be Discussed By PM Anwar And Sultan Of Brunei – High Commissioner"
    date: 2026-08-20
    url: https://www.bernama.com/en/news.php/?id=2597123
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/100.md)
  - outlet: New Straits Times (Bernama)
    title: "Malaysia to use Asean diplomatic channels to address transboundary haze"
    date: 2026-08-21
    url: https://www.nst.com.my/amp/news/nation/2026/08/1516079/malaysia-use-asean-diplomatic-channels-address-transboundary-haze
    access: full text read (fetched 2026-11-28, _fulltext/text/101.md)
  - outlet: The Jakarta Post
    title: "Malaysia, Brunei to raise cross-border haze issue at ASEAN"
    date: 2026-08-24
    url: https://www.thejakartapost.com/world/2026/08/24/malaysia-brunei-to-raise-cross-border-haze-issue-at-asean
    access: opening paragraphs only (paywall; fetched 2026-11-28, _fulltext/text/102.md)
  - outlet: Malay Mail
    title: "Anwar: ALC-27 boosts Malaysia-Brunei strategic cooperation and bilateral goodwill"
    date: 2026-08-23
    url: https://www.malaymail.com/amp/news/malaysia/2026/08/23/anwar-alc27-boosts-malaysiabrunei-strategic-cooperation-and-bilateral-goodwill/232338
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/103.md)
retrieved: 2026-11-28
---

# Malaysia and Brunei agree to take haze to ASEAN at annual leaders' consultation

## Summary

The haze reached Sarawak and Brunei, both on Borneo, before it reached Singapore. Its first leader-level discussion was at the 27th Malaysia–Brunei Annual Leaders' Consultation (ALC-27) in Bandar Seri Begawan on 21–22 August 2026. Anwar Ibrahim and Sultan Hassanal Bolkiah agreed to use ASEAN mechanisms to deal with the haze from fires in Indonesia.

## Reactions

### Government (Malaysia)

- **20 Aug:** The Malaysian High Commissioner to Brunei, Mohd Aini Atan, said the haze would be among the issues the two leaders discussed, as a shared concern.
- **21 Aug:** Foreign Minister Mohamad Hasan, who was in Brunei for the related Exchange of Letters meeting, said Malaysia would use ASEAN diplomatic channels to address the haze.
- **22 Aug:** After a one-to-one meeting at Istana Nurul Iman, Anwar announced the agreement to use the ASEAN mechanism. The two leaders also watched the signing of a memorandum of understanding (MoU) on disaster management cooperation.

### Government (Brunei)

- The Sultan agreed to the joint approach through ASEAN. These sources contain no separate public statement from Brunei on the haze. Brunei's domestic response was handled by its agencies (see the `brunei/` folder).

## Notes

- The Jakarta Post covered the agreement from Indonesia's side as two neighbours taking a recurring problem to the regional level.



<!-- file: regional/2026-09_residents-across-the-region.md -->

---
title: "Residents across the region describe life under the haze (Mongabay)"
event_date: 2026-08 to 2026-09
countries: [Malaysia, Singapore, Indonesia, Brunei]
actors: [residents of Kuching, Kota Belud, Kuala Lumpur, Singapore, Pontianak and Palangka Raya; Muhammadiyah; Rakat; CREA]
reaction_types: [personal accounts, behaviour change, mutual aid]
sources:
  - outlet: Mongabay
    title: "In Southeast Asia, residents grapple with life under Indonesia's wildfire haze"
    date: 2026-09
    url: https://news.mongabay.com/2026/09/in-southeast-asia-residents-grapple-with-life-under-indonesias-wildfire-haze/
    access: full text read by the original researcher; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
retrieved: 2026-11-28
---

# Residents across the region describe life under the haze (Mongabay)

## Summary

In September Mongabay published accounts from residents in several countries. Together they show what the haze meant for daily life, from people managing it at home in Singapore to families in Kalimantan with fires near their houses.

## Reactions (paraphrased)

### Malaysia

- **Kuching, Sarawak:** A video editor checked the API constantly, cut his runs to two indoor sessions a week, and kept his windows shut with purifiers running. He said all his outdoor routines had stopped. He also described a drive home from Lawas on 31 August during which the haze kept getting thicker.
- **Kota Belud, Sabah:** A youth activist and tutor had repeated headaches, dizziness and fatigue, which made commuting and meetings harder.
- **Kuala Lumpur:** A theatre practitioner had a sore throat and worried about his 88-year-old grandmother's respiratory infection. A mother said her four-year-old developed skin rashes, and other parents told her of children with asthma struggling to breathe.

### Singapore

- A mother with sinusitis said the haze was manageable indoors with purifiers, but found the outdoor smell nauseating. Her two-year-old's kindergarten cancelled outdoor activities.

### Indonesia

- **Pontianak:** A mother's children coughed for weeks. The family could only afford surgical masks. Muhammadiyah's Oxygen House gave free oxygen treatment.
- **Palangka Raya:** One family found a fire 200 metres from home. Another took a wheezing child to a safe house run by the Rakat coalition.
- A volunteer firefighter died on 27 August after breathing problems.

### Brunei

- Mongabay mentions that the haze reached Brunei but quotes no one there.

## Figures cited

- Malaysian health ministry: asthma cases up 259% and upper respiratory infections up 124% in one week in late August.
- Sarawak: 647 schools in 12 districts closed from 7 to 11 September, and about 200,000 students moved online.
- Indonesian health ministry: 113,336 acute respiratory infection cases in Kalimantan by 9 September. CREA estimated 1,700 deaths in August from wildfire pollution.

## Notes

- This is the only source in the collection that compares ordinary people's experiences across all four countries.



<!-- file: regional/2026-11-14_asean-ministers-and-summit.md -->

---
title: "ASEAN foreign ministers and leaders take up the haze in Manila"
event_date: 2026-10-12 to 2026-11-15
countries: [Singapore, Malaysia, Indonesia, Brunei, Philippines]
actors: [ASEAN Foreign Ministers, ASEAN chair Philippines, Philippine Foreign Secretary Theresa Lazaro, Malaysia FM Mohamad Hasan]
reaction_types: [regional diplomacy, institution-building]
sources:
  - outlet: New Straits Times (Bernama)
    title: "Asean pushes for faster operationalisation of haze control hub"
    date: 2026-11-15
    url: https://www.nst.com.my/amp/world/region/2026/11/1578058/asean-pushes-faster-operationalisation-haze-control-hub
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/104.md)
  - outlet: bdnews24 (Reuters)
    title: "ASEAN to discuss tackling transboundary haze ahead of November summit"
    date: 2026-10-13
    url: https://bdnews24.com/world/south-east-asia/33esnmkzvx
    access: full text read (short news item; fetched 2026-11-28, _fulltext/text/105.md)
  - outlet: Khaleej Times (Reuters)
    title: "Indonesia President conveys apology to Singapore, Malaysia over wildfire haze"
    date: 2026-11-15
    url: https://www.khaleejtimes.com/world/asia/indonesia-president-apology-singapore-malaysia-wildfire-haze
    access: search excerpt only; could not be re-fetched 2026-11-28 (http 403: blocked or missing)
  - outlet: Al Jazeera
    title: "Indonesian president apologises to Singapore, Malaysia for wildfire haze"
    date: 2026-11-16
    url: https://www.aljazeera.com/news/2026/11/16/indonesian-president-apologises-to-singapore-malaysia-for-wildfire-haze
    access: full text read (fetched 2026-11-28, _fulltext/text/050.md)
retrieved: 2026-11-28
---

# ASEAN foreign ministers and leaders take up the haze in Manila

## Summary

After pressure from Malaysia, ASEAN chair the Philippines said on 13 October that foreign ministers would discuss the transboundary haze at their November meeting. On Saturday 14 November in Pasay City, the ASEAN Foreign Ministers' Meeting called for the ASEAN Coordinating Centre for Transboundary Haze Pollution Control to start operating quickly. At the 49th Summit the next day, Indonesia's president apologised to Singapore and Malaysia, and leaders urged member states to ratify the agreement setting up the centre.

## Reactions

### Governments

- **Malaysia** asked for the discussion. On 12 October Foreign Minister Mohamad Hasan said existing ASEAN natural-disaster mechanisms did not cover haze.
- **Philippines (chair):** Foreign Secretary Theresa Lazaro said Indonesia had been very candid about its firefighting, and that leaders encouraged ratification of the coordination centre agreement.
- **Indonesia:** Prabowo apologised. See `indonesia/2026-11-15_prabowo-apologises-at-asean-summit.md`.
- **Singapore:** Had already said it would push this agenda as ASEAN chair in 2027. See `singapore/2026-10-10_diplomacy-offers-of-help-and-asean-chair.md`.

## Background (from Al Jazeera)

- The 2002 ASEAN Agreement on Transboundary Haze Pollution binds all members legally, but has no enforcement body. Disputes can only be settled by negotiation.
- A coordinating office in Jakarta opened only in April 2026, nearly 25 years after it was first proposed.

## Notes

- This collection did not find a public communiqué with the exact text agreed at the November meetings. These points come from press reports.

## Checked against the full texts (2026-11-29)

- Bernama/PNA (15 Nov, full): Lazaro said Singapore and Malaysia were "very cordial" to Indonesia's statement at the foreign ministers' meeting.
- Reuters (13 Oct, bdnews24): the fires were Indonesia's most intense in 11 years.

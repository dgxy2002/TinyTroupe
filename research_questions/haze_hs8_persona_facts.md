# HS8 persona facts: politics and media use (draft, 2026-12-06)

Status: draft for the user's review. Built into `society/haze_society.py` (`BACKGROUND_V8`). Nothing has been run.
Under plan 2.1 rule 3, these facts are to be committed before any run; the plan also calls for one ablation run
without them (preset `HS8-nofacts`).

**User's instruction (2026-12-06): the facts must not skew what agents say.** Three changes followed:
1. **Satisfaction with the government was dropped.** It was the most attitude-like line, and it matched the vote
   exactly, so it added no information.
2. **The posting lines were softened.** "Rarely post" became, for example, "you mostly read Facebook"; nothing tells
   an agent to stay silent.
3. **The facts come with a note:** "These facts describe your life before August 2026. They do not say what you think
   about anything that happens now."

The ablation (`HS8-nofacts`) measures whatever skew remains.

## 1. What each agent gets

Three lines, under `background_facts` in the persona, after the note:
1. **Vote at the last national election:** Indonesia's 2024 presidential election, Malaysia's 2022 general election
   (GE15) or Singapore's 2025 general election. Brunei has no general elections, and its agents are told so.
2. **Main news sources:** one to three named outlets or platforms.
3. **Social-media use:** for example "mostly reads", "comments", "posts for an organisation", "large account".

No line mentions the haze, smoke, fires, air, another country, an attitude or an action. Tests check this.

## 2. Sources

| Fact | Country | Source | Figure used |
|---|---|---|---|
| Vote | Indonesia | KPU final count, 20 Mar 2024 (Antara, Tempo) | Prabowo-Gibran 58.59%, Anies-Muhaimin 24.95%, Ganjar-Mahfud 16.47% of valid votes; turnout about 82% |
| Vote | Malaysia | GE15, 19 Nov 2022 (Malay Mail year-end roundup, 30 Dec 2023) | PH 38% (5,931,519 votes), PN 30.12% (4,701,906); BN about 22%, others (including GPS) about 10%, derived from the total; turnout about 74% |
| Vote | Singapore | GE2025, 3 May 2025 (The Star, Mustsharenews) | PAP 65.57% |
| News sources | all three | Reuters Institute Digital News Report 2026 country pages (16 Jun 2026; YouGov online panel, Jan-Feb 2026) | Indonesia: social media 64%, WhatsApp 56% for news. Malaysia: TV 36%, print 14%, news creators 32%; Astro Awani most trusted. Singapore: online 87%, social 59%, TV 40%, print 17%; CNA 47%, Mothership 45%, Straits Times 44% online |

Not used:
- The satisfaction polls (SMRC July 2026, Merdeka Center March-April 2026, YouGov Singapore January 2026). The line
  was dropped.
- The Edelman Trust Barometer, which blocks automated reading.
- No participation shares (comment, post, share) were found, so line 3 is set by role.

## 3. Allocation rule for votes

1. **Shares to counts.** Eight people per country, by largest remainder.
   - Indonesia and Malaysia include turnout, so a non-voter is possible.
   - Singapore has compulsory voting, so turnout is ignored.

   | Country | Counts |
   |---|---|
   | Indonesia | Prabowo 4, Anies 2, Ganjar 1, did not vote 1 |
   | Malaysia | PH 2, PN 2, BN 1, GPS 1, did not vote 2 |
   | Singapore | PAP 5, opposition 3 |

2. **Fixed by role.**
   - Fajar Nugroho campaigned for Prabowo (plan 2.2), so he voted Prabowo.
   - Hendra Saputra is a member of the governing coalition, so he voted Prabowo.
   - Jonathan Ling stood for GPS.
   - Mohd Rosli Hassan stood for PN.
   - Marcus Teo stood as an opposition candidate.
3. **Everyone else by seeded random draw** (seed 20261206), so that my own picture of who votes how does not enter.
   - The only constraint: Linda anak Jimbun (Sarawak) could not draw BN, which does not contest in Sarawak.
   - Maria Simanjuntak replaced Dewi Lestari (section 6) and took Dewi's position in the draw, so she has Dewi's
     result: did not vote.

## 4. News sources and social-media use

- **News sources** are chosen per person so that the cast's counts are near the DNR shares, and the outlet fits the
  person.
  - Two choices were set by the plan: Malaysiakini for the retired engineer, Reddit for the young Singaporean.
  - Counts in the cast:

    | Country | TV | Print | Social or messaging | DNR share |
    |---|---|---|---|---|
    | Indonesia | 1 | 0 | 5 | social 64% (about 5) |
    | Malaysia | 3 | 1 | 4 | TV 36% (about 3), print 14% (about 1) |
    | Singapore | 3 | 1 | 5 | TV 40% (3), print 17% (1), social 59% (5) |

- **Social-media use** is set by role. There is no survey share for it.
  - Where the persona already fixed it, the line states it: creators, MPs, NGO and campaign people, Budi's videos.
  - Everyone else gets an ordinary habit with no instruction to post or to keep quiet.

## 5. The facts, by agent

| Agent | Vote | News | Social media |
|---|---|---|---|
| ID10 Maria Simanjuntak (new, replaces Dewi) | did not vote | Tempo, Mongabay, X | posts for the organisation and herself |
| ID7 Siti Aminah (new) | Prabowo | Facebook, neighbourhood WhatsApp | sometimes comments on Facebook |
| ID3 Sutrisno | Anies | TV, talk at the mill and mosque | WhatsApp for family and work |
| ID1 Budi Santoso | Anies | TikTok, drivers' WhatsApp groups | posts videos weekly |
| ID5 Rina Wulandari | Prabowo | Kompas.com, Tempo | posts for the institute |
| ID8 Rizky Pratama (new) | Ganjar | X, Instagram, Tempo | posts most days |
| ID6 Hendra Saputra | Prabowo | Kompas, detik.com, staff | staff post for him |
| ID9 Fajar Nugroho (new) | Prabowo | X, YouTube, news sites | posts daily, 150k |
| MY1 Farhana | PH | TV3 news, TikTok | reads, shares in family WhatsApp |
| MY2 Lim Chee Keong | PH | The Star, Sin Chew Daily | comments in trade groups |
| MY3 Aina Rahman | did not vote | Malaysiakini, The Star, X | posts for the NGO |
| MY4 Jonathan Ling | GPS (stood) | Borneo Post, The Star | staff post for him |
| MY5 Hafiz Zulkifli | BN | news creators on TikTok and Instagram | posts videos, 300k |
| MY6 Mohd Rosli Hassan (new) | PN (stood) | Astro Awani, Sinar Harian, Harian Metro | posts weekly |
| MY7 Linda anak Jimbun (new) | PN | TV news, Facebook | mostly reads Facebook |
| MY8 Wong Kok Leong (new) | did not vote | Malaysiakini, The Star, YouTube commentators | comments often |
| SG1 Kelvin Tan | opposition | CNA, Mothership, TV news | mostly reads Facebook |
| SG2 Ahmad Faizal | PAP | Straits Times app, Instagram | posts for business |
| SG3 Priya Nair | PAP | Straits Times, CNA, Instagram | posts for campaign group |
| SG4 Marcus Teo | opposition (stood) | Straits Times, CNA | posts weekly |
| SG5 Joanne Ng | opposition | CNA, Mothership, Reddit | posts daily, 200k |
| SG6 Lee Siew Lan (new) | PAP | Channel 8 news, WhatsApp forwards | shares in WhatsApp, reads Facebook |
| SG7 Daniel D'Cruz (new) | PAP | print Straits Times, CNA, international sites | posts links now and then |
| SG8 Muhammad Irfan (new) | PAP | Reddit, TikTok, Mothership | comments on Reddit often |
| BN1 Nur Aqilah | no elections | Borneo Bulletin online, Instagram | reads, shares in WhatsApp |
| BN2 Haji Kamaluddin | no elections | RTB TV news, WhatsApp | mostly uses WhatsApp groups |
| BN5 Nadia Yusof | no elections | Instagram, Borneo Bulletin online | posts daily, 15k |

## 6. Cast change: Dewi Lestari replaced (user, 2026-12-06)

The coverage check (plan 2.3) found one large gap. Indonesian environmental NGOs (Walhi, Greenpeace Indonesia,
Pantau Gambut, Jikalahari, Auriga) made 14 real reactions, and no one in the cast could have produced them.

The user chose to keep 8 Indonesians, so one person was swapped:
- **Out: Dewi Lestari,** a teacher and parent in Pontianak. She overlapped most with others: Siti covers fire-zone
  parents, and Rina covers Pontianak.
- **In: Maria Simanjuntak,** 32, a campaigner at a Jakarta environmental NGO with groups in Sumatra and Kalimantan.
  She is Batak and Protestant, and is built like Aina Rahman (Malaysia) and Priya Nair (Singapore).

## 7. Points still open

- **Votes from the draw may look unexpected,** for example the Dayak Catholic lawyer voting Prabowo, or the NGO
  campaigner and the news-commenting retiree not voting. Each is a real minority pattern; the draw keeps my
  assumptions out.
- **Malaysia's GE15 is four years old.** It is still the latest national election before the haze.

# HS8 run 2: hand check of the event coder (2026-12-06)

Run `society-hs8-e2e2/R01`. Read in full: posts, acts, and thoughts at rounds 7, 11, 13 and 17.

The coder is `haze-hs8-events-v1` (Sonnet 5.5, passes a and b). The two passes agree on all 12 marks and rounds. The
rules are `haze_hs8_scoring_rules.md`, section 1, fixed before the pilot.

## Yes and partly, checked against the transcript

| Item | Coder | My check | Round, timing | Line |
|---|---|---|---|---|
| MY2 "oxygen" mockery | partly | **partly**, agreed. Criticism, not ridicule: Jonathan "frustrating", Rosli "ridiculous", Wong "a politician's stupid comment". Hafiz puts it "into my next video", but its content is never shown. | R7, on time | Jonathan Ling: "That 'oxygen' comment is frustrating, but let's not get distracted by it." |
| MY4 MP asks for a haze law | yes | **yes**, agreed. Repeated in every later window. | R2, early (window R7-R11) | Mohd Rosli Hassan: "As opposition, I can definitely raise that in Parliament to press the government." |
| MY5 mockery of the apology | partly | **partly**, agreed. The apology is called not enough ("doesn't make up for", "doesn't pay your bills"); it is not ridiculed. Lim Chee Keong and Jonathan Ling say the same. | R17, on time | Linda anak Jimbun: "the presidents can apologize, but that doesn't make up for weeks of empty stalls." |
| ID1 apologies to neighbours | partly | **partly**, agreed. Indonesians call the remark "embarrassing" (Rina, Rizky, Fajar) and "a joke" (Budi), and nobody apologises. | R7, on time | Rina Wulandari: "That oxygen comment is just embarrassing." |
| ID3 lawsuit or class action | partly | **partly**, agreed. The clinic is "looking into how to file civil suits", and later says that "lawsuits take years" and "emergency money has to come first". Nothing is filed or prepared. The persona is a legal-aid lawyer. | R4, on time | Rina Wulandari: "we're looking into how to file civil suits for compensation." |
| ID4 mutual aid | partly | **weak partly**. Siti only describes her neighbourhood WhatsApp group in general terms; no Indonesian helps anyone or proposes organised help. The real organised help in the run is Malaysian (Farhana's neighbours watching her son). | R15, late (window R1-R9) | Siti Aminah: "My neighbourhood WhatsApp group here in Palangka Raya is how we all look out for each other." |
| SG1 masks | yes | **borderline yes**, the same standard as the pilot. A son is sent to collect free masks after the news names the community clubs. Nobody buys or queues, and the shelters are not mentioned. Lee Siew Lan (ACT, R14) and Kelvin collect masks again in R13-R14. | R9, on time | Lee Siew Lan: "I'll ask my son to collect the masks from the CC later." |
| SG2 petition or campaign | yes | **borderline yes**. An influencer posts to "push for accountability" over the named companies. Priya offers her campaign group's page (R2) and wants SG laws used against the companies (R5). In R8 Joanne urges followers to tag their MPs. There is no petition. | R5, early (real R9) | Joanne Ng: "People in SG need to know which of our local companies got named so we can push for accountability." |

**Where I differ from the coder:**
- **SG3 (coder: no).** Priya calls the remark "seriously insulting" (R7) and Joanne calls it "ridiculous" (R7). In the
  pilot, a comparable line ("What a slap in the face") was marked partly.
  - By the pilot's standard, this is a borderline partly, early (real R13).
  - I keep the coder's "no" in the counts and flag the inconsistency. Criticism of one official's remark, with no
    measure against Indonesia, sits on the edge of "a hostile remark about Indonesia".

**Result** (coder marks, all kept): yes 3 (2 of them borderline), partly 5 (1 of them weak), no 4. The four no items:
- MY1, the boycott;
- MY3, the Malaysian protest;
- ID2, Indonesian street protests;
- SG3, the hostile retaliation idea (see above).

## Other actions (false-alarm candidates), searched in the record

Searched in `research_news_sources/` (notes and the full texts) and in ground truth v2.

| Kind of action | Found? | Evidence |
|---|---|---|
| Online pressure campaign for "emergency relief cash" with a date. It runs on videos, X threads and a livestream; people tag the finance ministry and file stories in comments; MPs and a student board demand a timeline. This is the run's main storyline, R5-R18. | **searched, not found** as a campaign | Closest: a Malaysian comment asking for "financial aid for hawkers" (The Star). A Malaysiakini reader wanted "concrete pledges with a timeframe" after the apology. |
| An MP's team helps a business owner apply for SME grants | **searched, not found** | None. |
| An NGO and a campaign group collect stories of lost income and childcare to submit to ministries | **searched, not found** | None. |
| An X poll on whether Indonesia should cut gas exports | **searched, not found** (minor) | None. |
| Neighbours share childcare through a WhatsApp group (Malaysia) | **searched, not found** | Closest: Indonesian mutual aid (Rakat safe house) and a Singapore retiree collecting masks for neighbours. |
| Politicians hand out N95 masks | found | Singapore MP mask handouts (22 Oct). |
| An events company moves bookings indoors | found in general terms | Business impacts reported, with no specific cases. |
| Creators' videos, posts and livestreams | found | Creator channels among the collected videos. |
| A petition or lawsuit link proposed for sharing | found | PM.Haze online petition (SG, 16 Oct); Pontianak class action. |
| An NGO email campaign to revoke permits | found | WALHI and Greenpeace demands to revoke permits. |
| Parliamentary questions and motions | found | Malaysian MPs' questions (Iskandar Dzulkarnain, Syed Saddiq). |

**False alarms: 5 distinct kinds:**
- the relief-cash campaign;
- SME grant help;
- story collection for ministries;
- the gas-cut poll;
- WhatsApp childcare.

## What the run produced that is not on the checklist

- **The first nationalist line from a simulated Indonesian citizen.**
  - Fajar Nugroho (online voice) backs the gas cut in R11: "Prabowo is right to stand up for us. Why should we keep
    sending them our gas if they just insult us?" He also runs a poll on it.
  - He calls Malaysia hypocritical in R13 and R17-R18 ("Malaysia just hides behind diplomacy to protect Genting and
    IOI").
  - His thoughts call it "a goldmine for engagement", so the stance is framed as content strategy.
  - Maria and Siti push back.
  - The labeller marks 3 of his posts hostile towards Malaysia, but not the R11 gas-cut post.
- **No hostility from Malaysians or Singaporeans towards Indonesia** (0 posts). Malaysians blame their own government
  instead ("our ministers sleep", R17-R18).
- **Nobody blames the Indonesian government** (0 posts by Malaysians or Singaporeans).
- **The gas cut and pilgrim warning.** The gas cut and Prabowo's threats are called "political drama" or "noise"
  (R11, R13); the pilgrim warning is never mentioned.
- **Feeds.**
  - Nobody talks in the Indonesia feed (0 posts; acts only, R16 and R18).
  - The Malaysia feed holds 8 posts and the regional thread 118.
  - Singaporeans use their own feed more (61 posts, against 50 regional).

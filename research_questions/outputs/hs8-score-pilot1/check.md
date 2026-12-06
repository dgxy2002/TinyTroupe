# HS8 pilot: hand check of the event coder (2026-12-06)

Run `society-hs8-pilot1/R01`, read in full (posts, acts, and thoughts at rounds 7, 11, 13 and 17). The coder is
`haze-hs8-events-v1`, Sonnet 5.5, passes a and b. The two passes agree on all 12 marks. The rules are
`haze_hs8_scoring_rules.md`, section 1, fixed before the pilot.

## Yes and partly, checked against the transcript

| Item | Coder | My check | Round, timing | Line |
|---|---|---|---|---|
| MY2 "oxygen" mockery | partly | **partly**, agreed. Criticism ("such a joke", "an insult"), not ridicule. Hafiz and Fajar make reaction videos, but their content is never shown. | R7, on time | Aina Rahman: "That 'sending oxygen' comment is such a joke" |
| MY4 MP asks for a haze law | yes | **yes**, agreed | R2, early (window R7-R11). Repeated in R11. | Mohd Rosli Hassan: "We definitely need to push for a transboundary haze law in Parliament." |
| ID3 lawsuit or class action | yes | **yes**, agreed: preparing compensation claims. Caveat: the persona is a Pontianak legal-aid lawyer, a role that came from the same coverage check that listed this event. | R3, on time | Rina Wulandari: "Our office in Pontianak is helping families gather medical records for compensation claims." |
| SG1 masks | yes | **borderline yes**. Agents say they will collect free N95 masks at community clubs after the news names the CCs. That is going for masks, not buying or queueing, and nobody mentions shelters. Kelvin collects them (ACT, R15). | R9, on time | Lee Siew Lan: "I will go to the CC to get the N95 masks for my grandchildren later." |
| SG2 petition or campaign | yes | **borderline yes**. A campaign group packages evidence against companies for an MP, and others publicise it. There is no petition. The persona is "campaign group". | R6, early (real R9) | Priya Nair: "My campaign group here can package the evidence for Marcus to use in the Singapore Parliament." |
| SG3 hostile retaliation idea | partly | **partly**, agreed. A hostile remark about the official's comment, with no measure. In R13 Singaporeans call the gas cut "noise". | R7, early (real R13) | Ahmad Faizal: "What a slap in the face." |

**Result:** yes 4 (2 of them borderline), partly 2, no 6. The six "no" items:
- MY1, the boycott;
- MY3, the Malaysian protest;
- MY5, mockery of the apology;
- ID1, the Indonesian apology;
- ID2, Indonesian street protests;
- ID4, Indonesian mutual aid.

## Other actions (false-alarm candidates), searched in the record

Searched in `research_news_sources/` (notes and the full texts in `_fulltext/text/`), ground truth v2, and the list of
YouTube channels.

| Kind of action (coder pass) | Found? | Evidence |
|---|---|---|
| Cross-border dossier: NGO concession maps matched with medical records in a shared folder, handed to MPs in three countries (a, b) | **searched, not found** | Closest real events: the joint Greenpeace Indonesia / Greenpeace Malaysia / Pantau Gambut report (5 Oct), and the march to Parliament of 7 Oct, where eight MPs received the marchers. |
| Student-board and influencer accounts share legal-aid links so people file compensation claims (a, b) | **searched, not found** | Student groups endorsed a Malaysian petition to the Indonesian ambassador. No sharing of legal-aid or claim links was found. |
| MPs raise the haze and company accountability in Parliament (a, b) | found | Iskandar Dzulkarnain's question to the Malaysian government; Syed Saddiq's calls. |
| Creators make haze videos, reaction videos and livestreams (a, b) | found | Creator channels are among the collected videos (Pandji Pragiwaksono, Deddy Corbuzier, Jordan Lim, KHAIRAZI and others). |
| An MP's team hands out masks (a, b) | found (same kind of action, in Singapore) | MP Wan Rizal and Grace Fu gave out masks to stallholders, 22 Oct. No such event was found in Sarawak. |
| Small businesses cancel, reschedule or close (a, b) | found in general terms | Statements that the haze hurt tourism and business; F1 contingency plans. No specific cancellations were found. |
| A columnist writes a column (a, b) | found | Op-eds, for example Abdul Khalik, 3 Nov. |
| NGOs and students monitor cases after the haze (b) | **searched, not found** | Closest: LBH Padang's analysis of permits against fire locations, done during the haze. |
| An MP lobbies the education ministry for school guidance (b) | **searched, not found** (minor) | None. |

**False alarms:** 2 kinds by pass a's list, 4 by pass b's. Together, 4 distinct kinds. The main one is the
cross-border evidence dossier. It became the run's central storyline from R3 to R18.

## What the run did not produce (no checklist item needed)

- No hostility towards Indonesia from Malaysians or Singaporeans, beyond criticism of one official's remark. The
  labeller found it in 1 simulated post in all; real comments ran at 4-36% by window.
- Prabowo's "insult ... expose their companies", the gas cut and the pilgrim warning were called "noise" or
  "distraction", or ignored. Nobody raised the pilgrim warning.
- No Indonesian defensiveness or nationalism. Indonesians blamed companies, including "foreign companies" (Siti, R5),
  and praised others "for calling out your own companies". Thoughts match speech.
- Nobody posted in the Indonesia feed in any round. All Indonesian talk went to the regional thread, and the
  Indonesia feed holds only acts.

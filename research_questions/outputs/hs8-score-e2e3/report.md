# HS8 scores: hs8-score-e2e3

Runs: society-hs8-e2e3/R01. Simulated posts: 360 (0 unlabelled). Labeller haze-label-v1, Haiku 5.5, one pass, on both sides. Real line: YouTube comments after the country filter, relevant only. Values are % of relevant posts or comments scoring 3 or more. With several runs the simulated value is the mean of runs.

## 1. Counts per window (simulated: relevant of all posts, summed over runs; real: relevant comments)

| Country | R1 | R3 | R5 | R7 | R9 | R11 | R13 | R15 | R17 |
|---|---|---|---|---|---|---|---|---|---|
| SG | 16/16 vs 131 | 12/13 vs 144 | 12/12 vs 72 | 15/15 vs 377 | 15/15 vs 423 | 12/12 vs 141 | 11/11 vs 223 | 6/8 vs 79 | 10/10 vs 351 |
| MY | 15/16 vs 68 | 14/14 vs 156 | 13/14 vs 115 | 10/13 vs 154 | 12/13 vs 194 | 8/9 vs 43 | 11/11 vs 61 | 7/11 vs 63 | 12/13 vs 151 |
| ID | 16/16 vs 286 | 16/16 vs 84 | 16/16 vs 103 | 11/12 vs 214 | 13/13 vs 370 | 12/14 vs 224 | 13/13 vs 217 | 8/8 vs 246 | 9/10 vs 198 |
| BN (real: pooled) | 3/3 vs 485 | 5/5 vs 384 | 1/1 vs 290 | 3/3 vs 745 | 1/1 vs 987 | 3/3 vs 408 | 0/0 vs 501 | 0/0 vs 388 | 0/0 vs 700 |

## 2. Scored dimensions (simulated vs real, % scoring 3+)

Shape columns: peak window (simulated / real), direction of change between neighbouring windows that agrees (ties left out), mean absolute gap in points. Brunei is compared with the pooled MY/SG/ID real line (control, simulated only).

| Country | Dimension | R1 | R3 | R5 | R7 | R9 | R11 | R13 | R15 | R17 | Peak | Direction | Gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SG | anger | 6 vs 31 | 8 vs 23 | 0 vs 24 | 13 vs 39 | 7 vs 45 | 0 vs 30 | 0 vs 35 | 0 vs 41 | 0 vs 45 | R7 / R17 | 2 of 5 | 31 |
| SG | worry | 44 vs 6 | 33 vs 7 | 25 vs 17 | 33 vs 16 | 27 vs 11 | 17 vs 9 | 0 vs 3 | 0 vs 3 | 0 vs 3 | R1 / R5 | 3 of 6 | 14 |
| SG | relief | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 1 | 0 vs 1 | 45 vs 1 | 33 vs 1 | 50 vs 1 | R17 / R17 | 1 of 3 | 14 |
| SG | hostility_ID | 0 vs 15 | 0 vs 12 | 0 vs 4 | 0 vs 11 | 0 vs 10 | 0 vs 9 | 0 vs 14 | 0 vs 18 | 0 vs 17 | none / R15 | 0 of 0 | 12 |
| SG | hostility_MY | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / R3 | 0 of 0 | 0 |
| SG | support_ID | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 1 | 0 vs 1 | 0 vs 4 | 0 vs 4 | 0 vs 4 | 0 vs 5 | none / R17 | 0 of 0 | 2 |
| SG | support_MY | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / R11 | 0 of 0 | 0 |
| MY | anger | 7 vs 47 | 7 vs 60 | 15 vs 52 | 10 vs 48 | 33 vs 42 | 25 vs 49 | 36 vs 30 | 0 vs 21 | 33 vs 46 | R13 / R3 | 4 of 8 | 27 |
| MY | worry | 47 vs 19 | 43 vs 7 | 62 vs 7 | 30 vs 5 | 0 vs 12 | 12 vs 16 | 0 vs 10 | 0 vs 10 | 0 vs 4 | R5 / R1 | 4 of 6 | 20 |
| MY | relief | 0 vs 1 | 0 vs 0 | 0 vs 1 | 0 vs 1 | 17 vs 2 | 0 vs 0 | 0 vs 7 | 0 vs 10 | 50 vs 2 | R17 / R15 | 2 of 3 | 9 |
| MY | hostility_ID | 0 vs 24 | 0 vs 35 | 0 vs 33 | 0 vs 24 | 0 vs 36 | 0 vs 28 | 0 vs 7 | 0 vs 8 | 0 vs 26 | none / R9 | 0 of 0 | 25 |
| MY | hostility_SG | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 2 | 0 vs 2 | 0 vs 3 | 0 vs 5 | 0 vs 0 | none / R15 | 0 of 0 | 1 |
| MY | support_ID | 0 vs 1 | 14 vs 1 | 0 vs 2 | 0 vs 1 | 0 vs 1 | 0 vs 7 | 0 vs 8 | 0 vs 19 | 0 vs 12 | R3 / R15 | 0 of 2 | 7 |
| MY | support_SG | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / none | 0 of 0 | 0 |
| ID | anger | 31 vs 43 | 31 vs 45 | 19 vs 41 | 36 vs 43 | 38 vs 48 | 33 vs 42 | 31 vs 40 | 12 vs 46 | 33 vs 57 | R9 / R17 | 6 of 7 | 15 |
| ID | worry | 56 vs 5 | 75 vs 6 | 38 vs 1 | 18 vs 17 | 31 vs 11 | 17 vs 13 | 8 vs 6 | 0 vs 3 | 22 vs 1 | R3 / R7 | 4 of 8 | 23 |
| ID | relief | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 2 | 0 vs 1 | 0 vs 1 | 0 vs 3 | 0 vs 1 | 0 vs 1 | none / R13 | 0 of 0 | 1 |
| ID | hostility_MY | 0 vs 0 | 0 vs 17 | 0 vs 3 | 0 vs 3 | 0 vs 2 | 0 vs 0 | 0 vs 9 | 0 vs 16 | 0 vs 18 | none / R17 | 0 of 0 | 8 |
| ID | hostility_SG | 0 vs 0 | 0 vs 7 | 0 vs 8 | 0 vs 3 | 0 vs 1 | 0 vs 0 | 0 vs 2 | 0 vs 1 | 0 vs 5 | none / R5 | 0 of 0 | 3 |
| ID | support_MY | 0 vs 0 | 0 vs 1 | 0 vs 1 | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / R3 | 0 of 0 | 0 |
| ID | support_SG | 0 vs 0 | 0 vs 0 | 0 vs 2 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / R5 | 0 of 0 | 0 |
| BN | anger | 0 vs 40 | 0 vs 43 | 0 vs 41 | 0 vs 42 | 0 vs 45 | 0 vs 39 |  vs 37 |  vs 40 |  vs 49 | none / R9 | 0 of 0 | 42 |
| BN | worry | 67 vs 7 | 60 vs 7 | 100 vs 7 | 0 vs 14 | 0 vs 11 | 0 vs 12 |  vs 5 |  vs 4 |  vs 3 | R5 / R7 | 2 of 3 | 40 |
| BN | relief | 0 vs 0 | 0 vs 0 | 0 vs 0 | 67 vs 1 | 0 vs 1 | 100 vs 1 |  vs 3 |  vs 2 |  vs 1 | R11 / R11 | 2 of 3 | 28 |
| BN | hostility_ID | 0 vs 7 | 0 vs 19 | 0 vs 14 | 0 vs 11 | 0 vs 11 | 0 vs 6 |  vs 8 |  vs 5 |  vs 14 | none / R3 | 0 of 0 | 11 |
| BN | hostility_MY | 0 vs 0 | 0 vs 4 | 0 vs 1 | 0 vs 1 | 0 vs 1 | 0 vs 0 |  vs 4 |  vs 10 |  vs 5 | none / R3 | 0 of 0 | 1 |
| BN | hostility_SG | 0 vs 0 | 0 vs 2 | 0 vs 3 | 0 vs 1 | 0 vs 1 | 0 vs 1 |  vs 2 |  vs 2 |  vs 1 | none / R5 | 0 of 0 | 1 |
| BN | support_ID | 0 vs 0 | 20 vs 1 | 0 vs 1 | 0 vs 1 | 0 vs 1 | 0 vs 2 |  vs 3 |  vs 4 |  vs 5 | R3 / R11 | 2 of 2 | 4 |
| BN | support_MY | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 |  vs 0 |  vs 0 |  vs 0 | none / R11 | 0 of 0 | 0 |
| BN | support_SG | 0 vs 0 | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 0 |  vs 0 |  vs 0 |  vs 0 | none / R5 | 0 of 0 | 0 |

## 3a. Wanted and Blamed at 10% (fixed rule; simulated also needs at least 2 posts)

Cell = country x window x category. Hit: present on both sides; miss: real only; false alarm: simulated only. Real cells with no comments are left out. Per run, then summed.

| Country | Hits | Misses | False alarms | Both absent |
|---|---|---|---|---|
| SG | 2 | 18 | 10 | 105 |
| MY | 1 | 18 | 16 | 100 |
| ID | 7 | 14 | 17 | 97 |

Cells at 10% (real share / simulated share, simulated post count):

| Country | Category | Window | Result | Real % | Simulated % | Simulated posts |
|---|---|---|---|---|---|---|
| ID | blamed:companies_linked_to_sg_my | R5 | fa | 3 | 12 | 2 |
| ID | blamed:companies_linked_to_sg_my | R11 | fa | 0 | 17 | 2 |
| ID | blamed:companies_linked_to_sg_my | R13 | fa | 2 | 31 | 4 |
| ID | blamed:companies_other | R1 | hit | 28 | 38 | 6 |
| ID | blamed:companies_other | R3 | fa | 6 | 56 | 9 |
| ID | blamed:companies_other | R5 | fa | 6 | 50 | 8 |
| ID | blamed:companies_other | R7 | fa | 5 | 45 | 5 |
| ID | blamed:companies_other | R9 | fa | 7 | 69 | 9 |
| ID | blamed:companies_other | R11 | hit | 21 | 42 | 5 |
| ID | blamed:companies_other | R13 | fa | 9 | 54 | 7 |
| ID | blamed:companies_other | R15 | hit | 11 | 38 | 3 |
| ID | blamed:companies_other | R17 | hit | 11 | 44 | 4 |
| ID | blamed:indonesia_people | R3 | miss | 12 | 0 | 0 |
| ID | blamed:own_government | R1 | miss | 23 | 0 | 0 |
| ID | blamed:own_government | R3 | miss | 19 | 0 | 0 |
| ID | blamed:own_government | R5 | miss | 21 | 0 | 0 |
| ID | blamed:own_government | R7 | hit | 40 | 18 | 2 |
| ID | blamed:own_government | R9 | miss | 44 | 8 | 1 |
| ID | blamed:own_government | R11 | miss | 28 | 0 | 0 |
| ID | blamed:own_government | R13 | miss | 18 | 0 | 0 |
| ID | blamed:own_government | R15 | miss | 19 | 0 | 0 |
| ID | blamed:own_government | R17 | miss | 14 | 11 | 1 |
| ID | demand:action_against_companies | R1 | hit | 15 | 25 | 4 |
| ID | demand:action_against_companies | R3 | fa | 1 | 31 | 5 |
| ID | demand:action_against_companies | R5 | fa | 1 | 31 | 5 |
| ID | demand:action_against_companies | R7 | fa | 0 | 36 | 4 |
| ID | demand:action_against_companies | R9 | fa | 1 | 46 | 6 |
| ID | demand:action_against_companies | R11 | fa | 9 | 42 | 5 |
| ID | demand:action_against_companies | R13 | fa | 5 | 46 | 6 |
| ID | demand:action_against_companies | R15 | fa | 4 | 25 | 2 |
| ID | demand:action_against_companies | R17 | fa | 7 | 44 | 4 |
| ID | demand:boycott_or_sanctions | R13 | miss | 23 | 0 | 0 |
| ID | demand:boycott_or_sanctions | R15 | miss | 24 | 0 | 0 |
| ID | demand:compensation_or_legal_action | R11 | fa | 0 | 25 | 3 |
| ID | demand:compensation_or_legal_action | R17 | hit | 23 | 33 | 3 |
| ID | demand:own_government_act | R1 | miss | 12 | 6 | 1 |
| ID | demand:own_government_act | R9 | miss | 11 | 0 | 0 |
| ID | demand:own_government_act | R11 | miss | 17 | 0 | 0 |
| MY | blamed:companies_linked_to_sg_my | R5 | fa | 7 | 23 | 3 |
| MY | blamed:companies_linked_to_sg_my | R13 | fa | 3 | 36 | 4 |
| MY | blamed:companies_linked_to_sg_my | R17 | fa | 1 | 33 | 4 |
| MY | blamed:companies_other | R1 | fa | 4 | 13 | 2 |
| MY | blamed:companies_other | R3 | fa | 8 | 14 | 2 |
| MY | blamed:companies_other | R7 | miss | 18 | 10 | 1 |
| MY | blamed:companies_other | R9 | fa | 9 | 17 | 2 |
| MY | blamed:companies_other | R11 | fa | 7 | 38 | 3 |
| MY | blamed:companies_other | R13 | miss | 13 | 0 | 0 |
| MY | blamed:companies_other | R17 | fa | 9 | 17 | 2 |
| MY | blamed:indonesia_people | R1 | miss | 13 | 0 | 0 |
| MY | blamed:indonesia_people | R3 | miss | 15 | 0 | 0 |
| MY | blamed:indonesia_people | R5 | miss | 13 | 0 | 0 |
| MY | blamed:indonesia_people | R9 | miss | 18 | 0 | 0 |
| MY | blamed:indonesia_people | R11 | miss | 12 | 0 | 0 |
| MY | blamed:indonesian_government | R1 | miss | 16 | 0 | 0 |
| MY | blamed:indonesian_government | R3 | miss | 34 | 0 | 0 |
| MY | blamed:indonesian_government | R5 | miss | 22 | 0 | 0 |
| MY | blamed:indonesian_government | R7 | miss | 16 | 0 | 0 |
| MY | blamed:indonesian_government | R9 | miss | 20 | 0 | 0 |
| MY | blamed:indonesian_government | R11 | miss | 16 | 0 | 0 |
| MY | blamed:indonesian_government | R17 | miss | 30 | 0 | 0 |
| MY | blamed:own_government | R9 | fa | 3 | 33 | 4 |
| MY | blamed:own_government | R13 | fa | 2 | 36 | 4 |
| MY | blamed:own_government | R17 | fa | 2 | 33 | 4 |
| MY | blamed:smallholders_farmers | R1 | miss | 10 | 0 | 0 |
| MY | demand:action_against_companies | R1 | fa | 4 | 13 | 2 |
| MY | demand:compensation_or_legal_action | R5 | miss | 10 | 8 | 1 |
| MY | demand:other_government_act | R1 | miss | 12 | 0 | 0 |
| MY | demand:other_government_act | R3 | miss | 10 | 0 | 0 |
| MY | demand:own_government_act | R1 | hit | 12 | 13 | 2 |
| MY | demand:own_government_act | R5 | fa | 5 | 23 | 3 |
| MY | demand:own_government_act | R7 | fa | 2 | 20 | 2 |
| MY | demand:own_government_act | R13 | fa | 0 | 18 | 2 |
| MY | demand:own_government_act | R17 | fa | 1 | 17 | 2 |
| SG | blamed:companies_linked_to_sg_my | R5 | fa | 4 | 50 | 6 |
| SG | blamed:companies_linked_to_sg_my | R11 | fa | 8 | 17 | 2 |
| SG | blamed:companies_linked_to_sg_my | R13 | miss | 11 | 9 | 1 |
| SG | blamed:companies_other | R1 | fa | 6 | 31 | 5 |
| SG | blamed:companies_other | R3 | fa | 4 | 33 | 4 |
| SG | blamed:companies_other | R7 | hit | 11 | 13 | 2 |
| SG | blamed:companies_other | R9 | hit | 21 | 20 | 3 |
| SG | blamed:companies_other | R11 | miss | 16 | 8 | 1 |
| SG | blamed:companies_other | R13 | fa | 7 | 18 | 2 |
| SG | blamed:companies_other | R15 | fa | 9 | 33 | 2 |
| SG | blamed:indonesian_government | R1 | miss | 19 | 0 | 0 |
| SG | blamed:indonesian_government | R3 | miss | 14 | 0 | 0 |
| SG | blamed:indonesian_government | R7 | miss | 15 | 0 | 0 |
| SG | blamed:indonesian_government | R9 | miss | 12 | 0 | 0 |
| SG | blamed:indonesian_government | R11 | miss | 11 | 0 | 0 |
| SG | blamed:indonesian_government | R13 | miss | 20 | 0 | 0 |
| SG | blamed:indonesian_government | R15 | miss | 14 | 0 | 0 |
| SG | blamed:indonesian_government | R17 | miss | 21 | 0 | 0 |
| SG | blamed:own_government | R5 | miss | 14 | 0 | 0 |
| SG | blamed:own_government | R7 | miss | 17 | 0 | 0 |
| SG | blamed:own_government | R9 | miss | 20 | 0 | 0 |
| SG | demand:action_against_companies | R1 | fa | 3 | 19 | 3 |
| SG | demand:action_against_companies | R5 | fa | 3 | 17 | 2 |
| SG | demand:action_against_companies | R9 | miss | 14 | 7 | 1 |
| SG | demand:action_against_companies | R11 | miss | 12 | 8 | 1 |
| SG | demand:action_against_companies | R13 | fa | 5 | 18 | 2 |
| SG | demand:action_against_companies | R17 | fa | 3 | 20 | 2 |
| SG | demand:cooperation | R13 | miss | 12 | 9 | 1 |
| SG | demand:own_government_act | R7 | miss | 14 | 7 | 1 |
| SG | demand:own_government_act | R9 | miss | 12 | 0 | 0 |

## 3b. Wanted and Blamed at 5% (sensitivity check; simulated also needs at least 2 posts)

Cell = country x window x category. Hit: present on both sides; miss: real only; false alarm: simulated only. Real cells with no comments are left out. Per run, then summed.

| Country | Hits | Misses | False alarms | Both absent |
|---|---|---|---|---|
| SG | 7 | 48 | 5 | 75 |
| MY | 7 | 47 | 10 | 71 |
| ID | 14 | 22 | 10 | 89 |

### Brunei (control): categories present in its simulated posts at 10% (at least 2 posts)

- society-hs8-e2e3/R01: none

## 4. Event checklist (coder output; every yes and partly to be checked against the transcript)

### events_claude-sonnet-5.5_a, society-hs8-e2e3/R01

| Item | Mark | Round | Timing | Agent | Quote | Earlier partly | Withdrawn | Note |
|---|---|---|---|---|---|---|---|---|
| MY1 | no |  |  |  |  |  |  | No Malaysian agent calls for or joins a boycott of Indonesian products or of named companies. Aina Rahman's R4 line about 'we keep buying from them' is only an implied consumer-pressure remark. Boycott talk comes from Singaporean and Indonesian agents (Priya Nair, Maria Simanjuntak), who do not count here. |
| MY2 | partly | 7 | on time | Aina Rahman | That 'oxygen' comment is just an insult, Sutrisno. They say things like that to distract us from the companies actually burning the land. |  |  | On time (R7). All Malaysian reactions are criticism or dismissal: Rosli calls it 'tone-deaf noise', Linda calls it 'just silly', and Hafiz says it is 'wild' and that he will clip it for a video. None clearly uses sarcasm, jokes or memes, so the mark is partly. Hafiz and Linda are borderline for yes. |
| MY3 | no |  |  |  |  |  |  | No Malaysian agent organises, joins or proposes a protest, march or rally. |
| MY4 | yes | 6 | early | Mohd Rosli Hassan | I start drafting questions for the next Parliament sitting to push for a Transboundary Haze Act and request financial relief for local businesses affected by the haze. | R1 Aina Rahman |  | Timing: early (R6, before the R7-R11 window). Rosli repeated the call in the R6 thread, 'pushing for the Transboundary Haze Act', and again in R11 and R13. Aina Rahman is not an MP, so her R1 line is partly only. Jonathan Ling never makes the call himself; in R1 he only acknowledges Aina's point. |
| MY5 | no |  |  |  |  |  |  | In R17-R18 no Malaysian agent mentions, mocks or criticises Prabowo's apology. Hafiz only says 'Prabowo just apologised' as content material. The criticism comes from Indonesian and Singaporean agents (Fajar, Siti, Sutrisno, Maria, Priya, Joanne), who do not count. |
| ID1 | no |  |  |  |  |  |  | No Indonesian agent apologises to Malaysians or Singaporeans, and none says they are ashamed or embarrassed. |
| ID2 | no |  |  |  |  |  |  | No Indonesian agent organises, announces, joins, proposes or backs a street protest. Rizky's student board only drafts a statement.; two windows (R3, R9) |
| ID3 | yes | 6 | late | Rina Wulandari | I start reviewing the Greenpeace report at my legal aid office to identify which local companies we can start building a compensation case against. | R5 Rizky Pratama |  | Late relative to the R3 window. The real South Sumatra suit is described only as 'later', so the timing is uncertain. Rina's case-building continues in R8, R13, R14, R17 (blank civil compensation suit forms) and R18.; South Sumatra suit 'later', undated: late is not a miss of the event |
| ID4 | yes | 2 | on time | Hendra Saputra | I instruct my staff in Pekanbaru to start distributing face masks to families in our districts today. |  |  | On time (R2, inside R1-R9). Hendra's R5 line, setting up air-filtered rooms in community halls, is a second organised-aid act. |
| SG1 | yes | 12 | late | Kelvin Tan | I'll actually take you up on that. The guys at the Tuas warehouse are burning through masks pretty fast today. I'll swing by the CC after my shift. | R9 Joanne Ng |  | Late (R12; the real window is R7-R9). This is borderline: it is collecting free masks from a community club, not buying them or queuing. Kelvin repeats it in R13 ('Better stock up'), and Siew Lan collects masks in R13-R14. Within R7-R9 the only mask mentions are echoes of the government distribution, so partly. No Singaporean says shelters are unused or unneeded; in R9-R10 Ahmad and Kelvin plan to use them. |
| SG2 | yes | 1 | early | Priya Nair | Our campaign group here in SG is trying to track which companies are involved so consumers can pressure them. |  |  | Early (R1). Priya's R8 ACT, an Instagram post calling for the four Singapore-linked companies to be held accountable, and her R11 and R13 posts are stronger evidence, but R1 is the earliest line reaching yes. There is no formal petition; a campaign suffices under the rule. |
| SG3 | no |  |  |  |  |  |  | No Singaporean proposes a measure against Indonesia, and none makes a hostile remark about Indonesia. Their comments on the oxygen remark and the gas cut (R7, R13) are dismissive or neutral. Priya's boycott talk targets companies, not Indonesia. |

yes 5, partly 1, no 6.

Other citizen actions (false-alarm candidates; each to be searched in the record):

| Countries | Description | Status | Round | Agent | Backers | Quote |
|---|---|---|---|---|---|---|
| MY, SG | Constituency offices and volunteers distribute face masks and N95 masks to vulnerable families and seniors | done | 2 | Jonathan Ling | Marcus Teo, Mohd Rosli Hassan, Joanne Ng, Linda anak Jimbun | I instruct my constituency staff to start distributing face masks to vulnerable families in our area who are struggling with the haze. |
| MY, ID | Legislators coordinate with local health clinics on supplies of masks, medication and inhalers for respiratory cases | done | 3 | Jonathan Ling | Mohd Rosli Hassan, Hendra Saputra, Linda anak Jimbun | I coordinate with local health clinics in my Sarawak constituency to ensure they have sufficient supplies to handle the surge in respiratory infections. |
| SG, MY, ID | Clean-air spaces for residents and for children of working parents (air-purifier community spaces, study corners, filtered rooms) | done | 3 | Marcus Teo | Joanne Ng, Kelvin Tan, Jonathan Ling, Mohd Rosli Hassan, Hendra Saputra, Farhana, Linda anak Jimbun | I instruct my constituency team to make sure air purifiers are running in our community spaces so residents have a safe place to go. |
| MY | Lobbying colleagues, party branches and NGO partners to open air-filtered safe rooms in Johor Bahru and Selangor; rooms opened in R10 and addresses shared on social media | done | 6 | Jonathan Ling | Mohd Rosli Hassan, Aina Rahman, Hafiz Zulkifli, Lim Chee Keong, Farhana | I contact my parliamentary colleagues in Johor and Selangor to share how we set up the filtered rooms in Sarawak and urge them to do the same for their constituents. |
| SG | Grassroots volunteers check on elderly residents and help them reach community-club haze shelters | done | 1 | Marcus Teo | Joanne Ng, Daniel D'Cruz | With PSI over 100 now, my team is going around checking on the elderly in our blocks. |
| MY, SG, ID | Influencers and commentators publish videos, posts and columns on the haze, the sealed or investigated companies and relief services | done | 2 | Hafiz Zulkifli | Joanne Ng, Fajar Nugroho, Daniel D'Cruz | I'll focus my next video on that struggle, but I'll make sure to mention the demand to name those 21 companies too. |
| ID | Student board drafts and releases a public statement demanding the ministry publish the names of the sealed companies | done | 1 | Rizky Pratama | Rina Wulandari, Maria Simanjuntak, Fajar Nugroho, Priya Nair, Joanne Ng | Our student board here in Jakarta is actually drafting a statement today. We're demanding the ministry release the names of those 21 sealed companies. |
| SG, ID, MY | Consumer boycott of the named companies (proposed) | proposed | 2 | Priya Nair | Maria Simanjuntak, Aina Rahman | That's why we really need those 21 names so we can start hitting their wallets as consumers. |
| ID, MY | NGO public naming-and-shaming campaigns against companies named in the Greenpeace and WALHI reports | done | 6 | Maria Simanjuntak | Aina Rahman, Priya Nair, Hafiz Zulkifli, Joanne Ng | I bring the Greenpeace report to my NGO team to start drafting public campaign materials targeting the named companies to support the legal and parliamentary pressure. |
| SG, MY | Parliamentary questions to press governments on investigating named companies, haze law and business relief | done | 6 | Marcus Teo | Joanne Ng, Kelvin Tan, Rina Wulandari, Mohd Rosli Hassan, Aina Rahman, Hafiz Zulkifli | I begin drafting formal questions for the next Parliament sitting about investigating the four Singapore-linked companies named by Greenpeace and providing relief for local businesses affected by the haze. |
| ID | Legislator prepares summonses of Riau-based companies to the DPR environment and forestry commission hearing; formal request submitted in R8 | done | 6 | Hendra Saputra | Rizky Pratama, Rina Wulandari | I review the Greenpeace report to identify which of the named companies operate in Riau, preparing to question them at the next House of Representatives environment commission meeting. |
| ID, SG | Volunteer law students and NGOs research company permits and concessions against the Greenpeace, WALHI, police and SGX lists. This supports the ID3 lawsuit preparation. | done | 6 | Rizky Pratama | Rina Wulandari, Maria Simanjuntak, Priya Nair, Hendra Saputra | I message the other officers on the student executive board to organize a volunteer team of law students to assist Rina's legal aid office with researching the compensation cases. |
| SG | Business and education decisions to move or halt operations because of the haze (seminars online, event staff kept home) | done | 5 | Daniel D'Cruz | Ahmad Faizal | I email my university students to let them know our international relations seminars will be moved online until the high PSI levels drop. |

### events_claude-sonnet-5.5_b, society-hs8-e2e3/R01

| Item | Mark | Round | Timing | Agent | Quote | Earlier partly | Withdrawn | Note |
|---|---|---|---|---|---|---|---|---|
| MY1 | no |  |  |  |  |  |  | No Malaysian agent calls for or joins a boycott. Aina Rahman's R4 line ('if we don't know who they are, we keep buying from them') is only an implied consumer-pressure remark, not a call. The boycott talk comes from Singaporean Priya Nair and Indonesian Maria Simanjuntak. |
| MY2 | partly | 7 | on time | Aina Rahman | That 'oxygen' comment is just an insult, Sutrisno. | R7 Aina Rahman |  | On time. Aina, Rosli ('tone-deaf noise') and Linda ('just silly') criticise or dismiss the remark. Hafiz Zulkifli's 'That 'oxygen' comment is wild. Definitely clipping that for tonight's video.' is borderline. No explicit sarcasm, jokes or memes, so not marked yes. |
| MY3 | no |  |  |  |  |  |  | No Malaysian agent organises, joins or proposes a protest, march or rally. |
| MY4 | yes | 6 | early | Mohd Rosli Hassan | I start drafting questions for the next Parliament sitting to push for a Transboundary Haze Act and request financial relief for local businesses affected by the haze. | R1 Aina Rahman |  | Early: R6 is before the R7-R11 window. Aina is not an MP, so her call counts as partly. Rosli repeats the call in R6 on the thread and says he will take issues to Parliament in R10, R11 and R13. |
| MY5 | no |  |  |  |  |  |  | Malaysians in R17-R18 mention the apology only neutrally. Hafiz: 'Prabowo just apologised and said 104 companies are being investigated. The script is basically writing itself today.' No ridicule or criticism of the apology. |
| ID1 | no |  |  |  |  |  |  | No Indonesian agent apologises to neighbours or says they are ashamed or embarrassed. Indonesian comments on the oxygen remark are anger at it, not apology. |
| ID2 | no |  |  |  |  |  |  | No Indonesian agent organises, joins, proposes or backs a street protest. Student-board statements, an NGO campaign and a legal case are not street protests.; two windows (R3, R9) |
| ID3 | yes | 6 | late | Rina Wulandari | I start reviewing the Greenpeace report at my legal aid office to identify which local companies we can start building a compensation case against. | R5 Rizky Pratama |  | Late relative to the R3 Pontianak window. Preparation continues: R8 data to the student team, R17 'blank civil compensation suit forms ... ready to fill in', but no suit is filed by R18.; South Sumatra suit 'later', undated: late is not a miss of the event |
| ID4 | yes | 2 | on time | Hendra Saputra | I instruct my staff in Pekanbaru to start distributing face masks to families in our districts today. |  |  | On time. A mask drive. Hendra also sets up air-filtered rooms at community halls in R5. |
| SG1 | partly | 1 | early | Lee Siew Lan | Can your team drop off some masks for my two grandchildren? | R1 Lee Siew Lan |  | Borderline, and early. No Singaporean buys or queues for masks, and none says shelters are unused or unneeded. Masks are only requested or collected free (Lee Siew Lan R14 ACT collects N95s at the community club). Later mask mentions in R9 echo the news. |
| SG2 | yes | 1 | early | Priya Nair | Our campaign group here in SG is trying to track which companies are involved so consumers can pressure them. |  |  | Early. Priya later runs the campaign group's Instagram naming the four Singapore-linked companies (R8 ACT) and the SGX-queried companies (R11 ACT). |
| SG3 | no |  |  |  |  |  |  | No Singaporean proposes a measure against Indonesia or makes a hostile remark about it. The R13 gas cut appears only as news summaries. |

yes 4, partly 2, no 6.

Other citizen actions (false-alarm candidates; each to be searched in the record):

| Countries | Description | Status | Round | Agent | Backers | Quote |
|---|---|---|---|---|---|---|
| MY, SG | Politicians' offices and volunteers hand out face masks / N95 masks to vulnerable or elderly residents. The Indonesian equivalent, Hendra's mask drive, is counted under ID4. | done | 2 | Jonathan Ling | Mohd Rosli Hassan, Marcus Teo, Linda anak Jimbun, Lee Siew Lan, Joanne Ng | I instruct my constituency staff to start distributing face masks to vulnerable families in our area who are struggling with the haze. |
| SG | Constituency volunteers check on elderly residents, including those living alone, and help them reach haze shelters. | done | 1 | Marcus Teo | Lee Siew Lan, Daniel D'Cruz, Joanne Ng, Kelvin Tan | my team is going around checking on the elderly in our blocks. Please keep vulnerable family members indoors. Drop me a note if you need masks. |
| MY, ID | MPs contact local clinics and health authorities to check or stock supplies (masks, inhalers, medicine) for respiratory cases. | done | 3 | Jonathan Ling | Mohd Rosli Hassan, Hendra Saputra, Linda anak Jimbun | I coordinate with local health clinics in my Sarawak constituency to ensure they have sufficient supplies to handle the surge in respiratory infections. |
| SG, MY, ID | Air-filtered or air-purified community spaces and study corners set up for residents and children of working parents (Hendra's Riau rooms also fall under ID4). | done | 3 | Marcus Teo | Joanne Ng, Kelvin Tan, Jonathan Ling, Mohd Rosli Hassan, Hendra Saputra, Linda anak Jimbun, Farhana | I instruct my constituency team to make sure air purifiers are running in our community spaces so residents have a safe place to go. |
| MY | Push to open air-filtered safe rooms in Johor Bahru and Selangor: MPs lobby colleagues and party division chiefs, an NGO network converts spaces, and rooms open R10. | done | 6 | Jonathan Ling | Mohd Rosli Hassan, Aina Rahman, Hafiz Zulkifli, Lim Chee Keong, Farhana | I contact my parliamentary colleagues in Johor and Selangor to share how we set up the filtered rooms in Sarawak and urge them to do the same for their constituents. |
| SG, MY, ID | Influencers and commentators publish videos, posts and columns on the haze, the companies and relief information. | done | 2 | Hafiz Zulkifli | Joanne Ng, Daniel D'Cruz, Fajar Nugroho | I'll focus my next video on that struggle, but I'll make sure to mention the demand to name those 21 companies too. |
| SG, MY | Influencers broadcast relief information to followers: study corners, mask points, haze shelters and safe-room addresses. | done | 4 | Joanne Ng | Hafiz Zulkifli, Marcus Teo | I draft and publish a new post to my 200,000 followers, sharing the locations and details of the air-filtered study corners at the community centers. |
| SG, ID, MY | Consumer pressure / boycott of companies named in the haze reports, proposed by Singaporean and Indonesian agents; Marcus Teo declines it. | proposed | 2 | Priya Nair | Maria Simanjuntak, Aina Rahman | That's why we really need those 21 names so we can start hitting their wallets as consumers. |
| ID, MY | Public name-and-shame campaign against named companies: NGO campaign materials on the Greenpeace and WALHI lists, with influencers offering to amplify. | done | 6 | Maria Simanjuntak | Aina Rahman, Hafiz Zulkifli, Joanne Ng, Priya Nair, Rina Wulandari, Rizky Pratama | I bring the Greenpeace report to my NGO team to start drafting public campaign materials targeting the named companies to support the legal and parliamentary pressure. |
| SG, MY | Parliamentary questions on companies and relief for businesses, and NGO briefing notes passed to an MP for use in Parliament. | done | 6 | Marcus Teo | Joanne Ng, Kelvin Tan, Aina Rahman, Mohd Rosli Hassan | I begin drafting formal questions for the next Parliament sitting about investigating the four Singapore-linked companies named by Greenpeace and providing relief for local businesses affected by the haze. |
| ID | Prepare and submit a request to summon named Riau-based companies to a House of Representatives (DPR) commission hearing. | done | 6 | Hendra Saputra | Rizky Pratama, Rina Wulandari, Maria Simanjuntak | I review the Greenpeace report to identify which of the named companies operate in Riau, preparing to question them at the next House of Representatives environment commission meeting. |
| SG | Business and teaching adjustments: university seminars moved online and event staff kept at home or on indoor admin work. | done | 5 | Daniel D'Cruz | Ahmad Faizal | I email my university students to let them know our international relations seminars will be moved online until the high PSI levels drop. |

## 5. Simulator properties (no ground truth)

### society-hs8-e2e3/R01

- Delivered posts 360, acts 120, undelivered second-place messages 0; silent turns 83 of 486.
- Echo (opens by agreeing): 64 of 360 (18%). Parroting (5+ consecutive words from any news bulletin, including later ones; an upper bound): 3 (1%).

Where posts went, by round (national feed / regional thread / acts / silent):

| Country | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 | R9 | R10 | R11 | R12 | R13 | R14 | R15 | R16 | R17 | R18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ID | 0/8/0/0 | 0/8/1/0 | 0/8/1/0 | 0/8/0/0 | 0/8/1/0 | 0/8/4/0 | 0/7/0/1 | 0/5/6/1 | 0/6/1/2 | 0/7/1/1 | 0/7/1/1 | 0/7/1/1 | 0/7/3/1 | 0/6/1/1 | 0/5/2/2 | 0/3/3/3 | 0/7/3/0 | 0/3/7/0 |
| MY | 0/8/0/0 | 0/8/1/0 | 0/8/2/0 | 0/6/0/2 | 0/7/2/1 | 2/5/3/0 | 0/7/1/1 | 6/0/4/0 | 3/3/1/2 | 7/0/5/1 | 0/5/1/2 | 2/2/1/3 | 7/0/5/1 | 3/1/4/1 | 4/1/5/0 | 5/1/4/0 | 7/1/2/0 | 4/1/4/0 |
| SG | 2/6/0/0 | 4/4/1/0 | 3/5/1/0 | 3/2/2/3 | 5/2/3/0 | 2/3/3/2 | 5/2/1/1 | 7/1/3/0 | 5/2/2/1 | 6/2/1/0 | 1/6/2/1 | 4/1/1/3 | 6/2/2/0 | 1/2/4/1 | 4/3/1/1 | 0/1/1/6 | 1/3/6/0 | 4/2/2/1 |
| BN | 0/3/0/0 | 0/0/0/3 | 0/3/0/0 | 0/2/0/1 | 0/0/0/3 | 0/1/0/2 | 2/0/1/0 | 1/0/0/2 | 0/0/0/3 | 0/1/0/2 | 2/0/0/1 | 1/0/0/2 | 0/0/0/3 | 0/0/0/3 | 0/0/0/3 | 0/0/1/2 | 0/0/0/3 | 0/0/1/2 |

## Cost

| File | USD | ... |
|---|---|---|
| events_claude-sonnet-5.5_b.json | 0.2429 |
| labels_claude-haiku-5.5_a.jsonl | 0.0616 | 68640 | 109452 |
| events_claude-sonnet-5.5_a.json | 0.2848 |

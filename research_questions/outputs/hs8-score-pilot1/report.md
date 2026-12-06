# HS8 scores: hs8-score-pilot1

Runs: society-hs8-pilot1/R01. Simulated posts: 392 (0 unlabelled). Labeller haze-label-v1, Haiku 5.5, one pass, on both sides. Real line: YouTube comments after the country filter, relevant only. Values are % of relevant posts or comments scoring 3 or more. With several runs the simulated value is the mean of runs.

## 1. Counts per window (simulated: relevant of all posts, summed over runs; real: relevant comments)

| Country | R1 | R3 | R5 | R7 | R9 | R11 | R13 | R15 | R17 |
|---|---|---|---|---|---|---|---|---|---|
| SG | 16/16 vs 131 | 14/14 vs 144 | 13/13 vs 72 | 14/14 vs 377 | 15/15 vs 423 | 15/15 vs 141 | 15/15 vs 223 | 8/9 vs 79 | 7/8 vs 351 |
| MY | 16/16 vs 68 | 14/15 vs 156 | 14/15 vs 115 | 11/14 vs 154 | 15/15 vs 194 | 12/12 vs 43 | 14/14 vs 61 | 7/8 vs 63 | 11/12 vs 151 |
| ID | 16/16 vs 286 | 15/15 vs 84 | 15/15 vs 103 | 14/14 vs 214 | 14/15 vs 370 | 13/13 vs 224 | 11/12 vs 217 | 10/10 vs 246 | 10/10 vs 198 |
| BN (real: pooled) | 6/6 vs 485 | 6/6 vs 384 | 4/6 vs 290 | 2/4 vs 745 | 3/3 vs 987 | 5/5 vs 408 | 0/0 vs 501 | 0/0 vs 388 | 2/2 vs 700 |

## 2. Scored dimensions (simulated vs real, % scoring 3+)

Shape columns: peak window (simulated / real), direction of change between neighbouring windows that agrees (ties left out), mean absolute gap in points. Brunei is compared with the pooled MY/SG/ID real line (control, simulated only).

| Country | Dimension | R1 | R3 | R5 | R7 | R9 | R11 | R13 | R15 | R17 | Peak | Direction | Gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SG | anger | 0 vs 31 | 29 vs 23 | 23 vs 24 | 29 vs 39 | 13 vs 45 | 0 vs 30 | 0 vs 35 | 0 vs 41 | 0 vs 45 | R3 / R17 | 2 of 5 | 26 |
| SG | worry | 50 vs 6 | 71 vs 7 | 23 vs 17 | 14 vs 16 | 47 vs 11 | 27 vs 9 | 0 vs 3 | 0 vs 3 | 0 vs 3 | R3 / R5 | 4 of 6 | 20 |
| SG | relief | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 1 | 0 vs 1 | 47 vs 1 | 0 vs 1 | 86 vs 1 | R17 / R17 | 1 of 3 | 15 |
| SG | hostility_ID | 0 vs 15 | 0 vs 12 | 0 vs 4 | 7 vs 11 | 0 vs 10 | 0 vs 9 | 0 vs 14 | 0 vs 18 | 0 vs 17 | R7 / R15 | 2 of 2 | 11 |
| SG | hostility_MY | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / R3 | 0 of 0 | 0 |
| SG | support_ID | 0 vs 0 | 14 vs 1 | 0 vs 0 | 0 vs 1 | 0 vs 1 | 0 vs 4 | 0 vs 4 | 0 vs 4 | 0 vs 5 | R3 / R17 | 2 of 2 | 4 |
| SG | support_MY | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / R11 | 0 of 0 | 0 |
| MY | anger | 6 vs 47 | 14 vs 60 | 29 vs 52 | 27 vs 48 | 27 vs 42 | 25 vs 49 | 29 vs 30 | 0 vs 21 | 9 vs 46 | R5 / R3 | 5 of 8 | 25 |
| MY | worry | 38 vs 19 | 50 vs 7 | 29 vs 7 | 18 vs 5 | 20 vs 12 | 42 vs 16 | 14 vs 10 | 0 vs 10 | 0 vs 4 | R3 / R1 | 6 of 7 | 16 |
| MY | relief | 0 vs 1 | 0 vs 0 | 0 vs 1 | 0 vs 1 | 0 vs 2 | 0 vs 0 | 0 vs 7 | 0 vs 10 | 73 vs 2 | R17 / R15 | 0 of 1 | 10 |
| MY | hostility_ID | 0 vs 24 | 0 vs 35 | 0 vs 33 | 0 vs 24 | 0 vs 36 | 0 vs 28 | 0 vs 7 | 0 vs 8 | 0 vs 26 | none / R9 | 0 of 0 | 25 |
| MY | hostility_SG | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 2 | 0 vs 2 | 0 vs 3 | 0 vs 5 | 0 vs 0 | none / R15 | 0 of 0 | 1 |
| MY | support_ID | 0 vs 1 | 21 vs 1 | 0 vs 2 | 0 vs 1 | 0 vs 1 | 0 vs 7 | 0 vs 8 | 0 vs 19 | 0 vs 12 | R3 / R15 | 0 of 2 | 8 |
| MY | support_SG | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / none | 0 of 0 | 0 |
| ID | anger | 0 vs 43 | 13 vs 45 | 20 vs 41 | 14 vs 43 | 29 vs 48 | 0 vs 42 | 9 vs 40 | 0 vs 46 | 0 vs 57 | R9 / R17 | 3 of 7 | 35 |
| ID | worry | 31 vs 5 | 53 vs 6 | 27 vs 1 | 14 vs 17 | 14 vs 11 | 23 vs 13 | 18 vs 6 | 0 vs 3 | 0 vs 1 | R3 / R7 | 5 of 6 | 15 |
| ID | relief | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 2 | 0 vs 1 | 8 vs 1 | 0 vs 3 | 0 vs 1 | 60 vs 1 | R17 / R13 | 1 of 3 | 8 |
| ID | hostility_MY | 0 vs 0 | 0 vs 17 | 0 vs 3 | 0 vs 3 | 0 vs 2 | 0 vs 0 | 0 vs 9 | 0 vs 16 | 0 vs 18 | none / R17 | 0 of 0 | 8 |
| ID | hostility_SG | 0 vs 0 | 0 vs 7 | 0 vs 8 | 0 vs 3 | 0 vs 1 | 0 vs 0 | 0 vs 2 | 0 vs 1 | 0 vs 5 | none / R5 | 0 of 0 | 3 |
| ID | support_MY | 0 vs 0 | 0 vs 1 | 0 vs 1 | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / R3 | 0 of 0 | 0 |
| ID | support_SG | 0 vs 0 | 0 vs 0 | 0 vs 2 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / R5 | 0 of 0 | 0 |
| BN | anger | 0 vs 40 | 17 vs 43 | 25 vs 41 | 50 vs 42 | 0 vs 45 | 0 vs 39 |  vs 37 |  vs 40 | 0 vs 49 | R7 / R17 | 2 of 4 | 32 |
| BN | worry | 33 vs 7 | 50 vs 7 | 50 vs 7 | 0 vs 14 | 67 vs 11 | 0 vs 12 |  vs 5 |  vs 4 | 0 vs 3 | R9 / R7 | 0 of 4 | 28 |
| BN | relief | 17 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 1 | 0 vs 1 | 80 vs 1 |  vs 3 |  vs 2 | 100 vs 1 | R17 / R17 | 3 of 3 | 28 |
| BN | hostility_ID | 0 vs 7 | 0 vs 19 | 0 vs 14 | 0 vs 11 | 0 vs 11 | 0 vs 6 |  vs 8 |  vs 5 | 0 vs 14 | none / R3 | 0 of 0 | 12 |
| BN | hostility_MY | 0 vs 0 | 0 vs 4 | 0 vs 1 | 0 vs 1 | 0 vs 1 | 0 vs 0 |  vs 4 |  vs 10 | 0 vs 5 | none / R17 | 0 of 0 | 2 |
| BN | hostility_SG | 0 vs 0 | 0 vs 2 | 0 vs 3 | 0 vs 1 | 0 vs 1 | 0 vs 1 |  vs 2 |  vs 2 | 0 vs 1 | none / R5 | 0 of 0 | 1 |
| BN | support_ID | 0 vs 0 | 0 vs 1 | 0 vs 1 | 0 vs 1 | 0 vs 1 | 0 vs 2 |  vs 3 |  vs 4 | 0 vs 5 | none / R17 | 0 of 0 | 2 |
| BN | support_MY | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 |  vs 0 |  vs 0 | 0 vs 0 | none / R11 | 0 of 0 | 0 |
| BN | support_SG | 0 vs 0 | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 20 vs 0 |  vs 0 |  vs 0 | 0 vs 0 | R11 / R5 | 0 of 1 | 3 |

## 3a. Wanted and Blamed at 10% (fixed rule; simulated also needs at least 2 posts)

Cell = country x window x category. Hit: present on both sides; miss: real only; false alarm: simulated only. Real cells with no comments are left out. Per run, then summed.

| Country | Hits | Misses | False alarms | Both absent |
|---|---|---|---|---|
| SG | 5 | 15 | 11 | 104 |
| MY | 1 | 18 | 12 | 104 |
| ID | 7 | 14 | 17 | 97 |

Cells at 10% (real share / simulated share, simulated post count):

| Country | Category | Window | Result | Real % | Simulated % | Simulated posts |
|---|---|---|---|---|---|---|
| ID | blamed:companies_linked_to_sg_my | R5 | fa | 3 | 27 | 4 |
| ID | blamed:companies_linked_to_sg_my | R17 | fa | 7 | 20 | 2 |
| ID | blamed:companies_other | R1 | hit | 28 | 75 | 12 |
| ID | blamed:companies_other | R3 | fa | 6 | 73 | 11 |
| ID | blamed:companies_other | R5 | fa | 6 | 20 | 3 |
| ID | blamed:companies_other | R9 | fa | 7 | 57 | 8 |
| ID | blamed:companies_other | R11 | hit | 21 | 46 | 6 |
| ID | blamed:companies_other | R13 | fa | 9 | 36 | 4 |
| ID | blamed:companies_other | R15 | hit | 11 | 60 | 6 |
| ID | blamed:companies_other | R17 | hit | 11 | 30 | 3 |
| ID | blamed:indonesia_people | R3 | miss | 12 | 0 | 0 |
| ID | blamed:own_government | R1 | miss | 23 | 0 | 0 |
| ID | blamed:own_government | R3 | miss | 19 | 0 | 0 |
| ID | blamed:own_government | R5 | miss | 21 | 0 | 0 |
| ID | blamed:own_government | R7 | hit | 40 | 14 | 2 |
| ID | blamed:own_government | R9 | miss | 44 | 7 | 1 |
| ID | blamed:own_government | R11 | miss | 28 | 0 | 0 |
| ID | blamed:own_government | R13 | hit | 18 | 18 | 2 |
| ID | blamed:own_government | R15 | miss | 19 | 0 | 0 |
| ID | blamed:own_government | R17 | miss | 14 | 0 | 0 |
| ID | demand:action_against_companies | R1 | hit | 15 | 56 | 9 |
| ID | demand:action_against_companies | R3 | fa | 1 | 33 | 5 |
| ID | demand:action_against_companies | R9 | fa | 1 | 29 | 4 |
| ID | demand:action_against_companies | R11 | fa | 9 | 38 | 5 |
| ID | demand:action_against_companies | R13 | fa | 5 | 27 | 3 |
| ID | demand:action_against_companies | R15 | fa | 4 | 20 | 2 |
| ID | demand:action_against_companies | R17 | fa | 7 | 40 | 4 |
| ID | demand:boycott_or_sanctions | R13 | miss | 23 | 0 | 0 |
| ID | demand:boycott_or_sanctions | R15 | miss | 24 | 0 | 0 |
| ID | demand:compensation_or_legal_action | R1 | fa | 1 | 12 | 2 |
| ID | demand:compensation_or_legal_action | R3 | fa | 6 | 40 | 6 |
| ID | demand:compensation_or_legal_action | R5 | fa | 6 | 13 | 2 |
| ID | demand:compensation_or_legal_action | R17 | miss | 23 | 0 | 0 |
| ID | demand:cooperation | R5 | fa | 3 | 13 | 2 |
| ID | demand:own_government_act | R1 | miss | 12 | 6 | 1 |
| ID | demand:own_government_act | R9 | miss | 11 | 0 | 0 |
| ID | demand:own_government_act | R11 | miss | 17 | 0 | 0 |
| ID | demand:own_government_act | R15 | fa | 4 | 20 | 2 |
| MY | blamed:companies_linked_to_sg_my | R1 | fa | 3 | 12 | 2 |
| MY | blamed:companies_linked_to_sg_my | R5 | fa | 7 | 36 | 5 |
| MY | blamed:companies_linked_to_sg_my | R13 | fa | 3 | 21 | 3 |
| MY | blamed:companies_other | R3 | fa | 8 | 21 | 3 |
| MY | blamed:companies_other | R7 | miss | 18 | 9 | 1 |
| MY | blamed:companies_other | R11 | fa | 7 | 25 | 3 |
| MY | blamed:companies_other | R13 | miss | 13 | 7 | 1 |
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
| MY | blamed:own_government | R9 | fa | 3 | 20 | 3 |
| MY | blamed:own_government | R11 | fa | 7 | 25 | 3 |
| MY | blamed:own_government | R13 | fa | 2 | 14 | 2 |
| MY | blamed:own_government | R15 | fa | 3 | 29 | 2 |
| MY | blamed:smallholders_farmers | R1 | miss | 10 | 0 | 0 |
| MY | demand:action_against_companies | R1 | fa | 4 | 12 | 2 |
| MY | demand:action_against_companies | R5 | fa | 2 | 14 | 2 |
| MY | demand:compensation_or_legal_action | R5 | miss | 10 | 0 | 0 |
| MY | demand:other_government_act | R1 | miss | 12 | 0 | 0 |
| MY | demand:other_government_act | R3 | miss | 10 | 0 | 0 |
| MY | demand:own_government_act | R1 | hit | 12 | 19 | 3 |
| MY | demand:own_government_act | R11 | fa | 2 | 17 | 2 |
| SG | blamed:companies_linked_to_sg_my | R5 | fa | 4 | 31 | 4 |
| SG | blamed:companies_linked_to_sg_my | R11 | fa | 8 | 13 | 2 |
| SG | blamed:companies_linked_to_sg_my | R13 | miss | 11 | 7 | 1 |
| SG | blamed:companies_other | R1 | fa | 6 | 25 | 4 |
| SG | blamed:companies_other | R3 | fa | 4 | 29 | 4 |
| SG | blamed:companies_other | R7 | hit | 11 | 21 | 3 |
| SG | blamed:companies_other | R9 | hit | 21 | 33 | 5 |
| SG | blamed:companies_other | R11 | hit | 16 | 27 | 4 |
| SG | blamed:companies_other | R15 | fa | 9 | 38 | 3 |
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
| SG | demand:action_against_companies | R1 | fa | 3 | 25 | 4 |
| SG | demand:action_against_companies | R3 | fa | 1 | 14 | 2 |
| SG | demand:action_against_companies | R5 | fa | 3 | 23 | 3 |
| SG | demand:action_against_companies | R9 | hit | 14 | 40 | 6 |
| SG | demand:action_against_companies | R11 | hit | 12 | 27 | 4 |
| SG | demand:action_against_companies | R15 | fa | 6 | 38 | 3 |
| SG | demand:cooperation | R1 | fa | 2 | 12 | 2 |
| SG | demand:cooperation | R13 | miss | 12 | 0 | 0 |
| SG | demand:own_government_act | R7 | miss | 14 | 0 | 0 |
| SG | demand:own_government_act | R9 | miss | 12 | 7 | 1 |
| SG | demand:own_government_act | R15 | fa | 1 | 25 | 2 |

## 3b. Wanted and Blamed at 5% (sensitivity check; simulated also needs at least 2 posts)

Cell = country x window x category. Hit: present on both sides; miss: real only; false alarm: simulated only. Real cells with no comments are left out. Per run, then summed.

| Country | Hits | Misses | False alarms | Both absent |
|---|---|---|---|---|
| SG | 9 | 46 | 7 | 73 |
| MY | 5 | 49 | 8 | 73 |
| ID | 16 | 20 | 8 | 91 |

### Brunei (control): categories present in its simulated posts at 10% (at least 2 posts)

- society-hs8-pilot1/R01: R5 blamed:companies_other (2 of 4)

## 4. Event checklist (coder output; every yes and partly to be checked against the transcript)

### events_claude-sonnet-5.5_a, society-hs8-pilot1/R01

| Item | Mark | Round | Timing | Agent | Quote | Earlier partly | Withdrawn | Note |
|---|---|---|---|---|---|---|---|---|
| MY1 | no |  |  |  |  |  |  | No Malaysian agent calls for, joins or spreads any boycott of Indonesian products, brands or named companies. |
| MY2 | partly | 7 | on time | Aina Rahman | That 'sending oxygen' comment is such a joke, Ahmad. Calling it 'nature' when we literally have a Greenpeace report naming the companies is just an insult. |  |  | Several Malaysians criticise the remark in R7 (Aina, Rosli, Farhana, Jonathan). I read these as criticism, not mockery. Hafiz Zulkifli says in R7 he is 'clipping it for my next video' and posts an 'oxygen reaction video' in R8, but no line shows what the video says, so I did not count it as ridicule. The coder may want to check it. Timing: on time (R7). |
| MY3 | no |  |  |  |  |  |  | No Malaysian agent organises, announces, joins or proposes a protest, march or rally. Aina's NGO work is data packaging for MPs, not a protest. |
| MY4 | yes | 2 | early | Mohd Rosli Hassan | Aina makes a good point. We definitely need to push for a transboundary haze law in Parliament. | R2 Aina Rahman |  | Timing: early (R2, before the R7-R11 window). Jonathan Ling made a softer remark just before Rosli in R2 ('a transboundary law is definitely something we need to look at in Parliament'). Rosli's R2 line is the clearest early call. In-window repeats: Rosli R11 says the government is 'still just considering a law' and he will 'demand real action' in Parliament. Jonathan R12 says 'The law is on the agenda'. Aina (not an MP) made the earliest call, in R2. |
| MY5 | no |  |  |  |  |  |  | No Malaysian ridicules or criticises Prabowo's apology. Hafiz in R17 mentions 'the President actually apologizing? The plot twists never end', which is neutral. Rosli criticises the Malaysian deputy minister, not the apology. |
| ID1 | no |  |  |  |  |  |  | No Indonesian apologises to Malaysians or Singaporeans or says they are ashamed. Indonesians dismiss the oxygen remark as TV noise or call it ridiculous (R7). |
| ID2 | no |  |  |  |  |  |  | No Indonesian organises, joins, proposes or backs a street protest.; two windows (R3, R9) |
| ID3 | yes | 3 | on time | Rina Wulandari | Our office in Pontianak is helping families gather medical records for compensation claims. | R1 Rina Wulandari |  | Timing: on time (R3, Pontianak 17 Sep). Fajar Nugroho (R3) and Rizky Pratama (R4) push the claims. The R1 line is only an offer of reporting help; Rina's R2 line about gathering evidence is also weak. The record shows claim preparation, not a filed court case.; South Sumatra suit 'later', undated: late is not a miss of the event |
| ID4 | no |  |  |  |  |  |  | No Indonesian sets up or joins shelters, clean-air rooms, mask or medicine drives or donations. The legal-aid and medical-records work is counted under ID3 and is not the kind of mutual aid this item names. A coder who reads legal aid as organised help could mark this partly (earliest line Rina R3). |
| SG1 | yes | 9 | on time | Lee Siew Lan | Air is terrible today. I will go to the CC to get the N95 masks for my grandchildren later. | R9 Joanne Ng |  | Timing: on time (R9). The masks are free from community clubs (CCs), so this is collecting, not buying, but it is a citizen going for masks. Irfan, Kelvin and Ahmad say the same in R9, and Kelvin acts on it in R15 (ACT). Joanne's R9 line is largely an echo of the news. Singaporeans say nothing about shelters being unused. |
| SG2 | yes | 6 | early | Priya Nair | Maria, Rina, please send that data to me too. My campaign group here can package the evidence for Marcus to use in the Singapore Parliament. | R5 Priya Nair |  | Timing: early (R6; real event R9). There is no formal petition. The 'campaign' is Priya's campaign group preparing an evidence package for Singapore's parliament against companies, and Joanne Ng (R6) offers to publicise it. The coder should confirm that this counts as a campaign. Softer calls for consequences for companies appear earlier, in R2-R3 (Priya). |
| SG3 | partly | 7 | early | Ahmad Faizal | How is it 'beyond human error' when reports literally named the companies burning the land? What a slap in the face. |  |  | Timing: early (R7; real event R13). This is a hostile remark about an Indonesian official's comment. No Singaporean proposes any measure against Indonesia (investment, water, cables, aid or a boycott). In R13 (gas export cut) Singaporeans call it 'political noise' and propose no retaliation. |

yes 4, partly 2, no 6.

Other citizen actions (false-alarm candidates; each to be searched in the record):

| Countries | Description | Status | Round | Agent | Backers | Quote |
|---|---|---|---|---|---|---|
| ID, MY, SG | Cross-border pooling of NGO concession maps, medical records and company profiles into a shared folder, handed to MPs (Marcus, Rosli, Jonathan, Hendra) for use against companies. It continues with monitoring of company cases after the Greenpeace and WALHI reports (R13-R18). | done | 3 | Maria Simanjuntak | Rina Wulandari, Aina Rahman, Priya Nair, Hendra Saputra, Marcus Teo, Mohd Rosli Hassan, Jonathan Ling, Rizky Pratama, Joanne Ng, Daniel D'Cruz, Fajar Nugroho, Hafiz Zulkifli | My NGO can share our concession maps with your team to link those medical claims straight to the company land the smoke is coming from. |
| SG, MY, ID | MPs and legislators announce they will take the haze, company accountability and the NGO evidence to Parliament or the DPR commission, with questions to ministers. | proposed | 5 | Marcus Teo | Mohd Rosli Hassan, Jonathan Ling, Hendra Saputra, Aina Rahman, Priya Nair, Daniel D'Cruz | I'll be raising questions in Parliament about how we can hold them accountable here at home. |
| ID, SG | Student board and influencer accounts share legal-aid links and evidence updates on X, Instagram and YouTube to push claims and keep public pressure on companies. | done | 3 | Rizky Pratama | Fajar Nugroho, Joanne Ng, Hendra Saputra | The student board here has a decent following on X and Instagram. If you have a flyer or link for the legal aid, send it over and I'll post it on our accounts to help spread the word. |
| MY, ID | Content creators make haze videos, reaction videos, polls and livestreams about the haze, the oxygen remark and the investigations. | done | 1 | Hafiz Zulkifli | Fajar Nugroho | I'm gonna shoot a quick video from my window to give them an update. |
| MY | A Sarawak MP's team hands out masks to people still working in Serian and delivers masks to clinics. | done | 4 | Jonathan Ling |  | We're handing out masks down here in Serian for folks who still have to work. |
| SG | A Singapore MP offers extra masks and help for elderly family members through his office. | proposed | 3 | Marcus Teo |  | If anyone needs extra masks or help for elderly family members, let my office know. |
| SG, MY | Small businesses cancel, reschedule or close because of the haze: outdoor events cancelled and later rescheduled, and a stall closed on R14. | done | 6 | Ahmad Faizal | Linda anak Jimbun | Saturdays are usually my busiest day for team-building events, but with PSI at 192 today, everything is just cancelled. |
| SG | A columnist writes a newspaper column on citizen data sharing and domestic haze enforcement. | done | 14 | Daniel D'Cruz |  | Definitely noting this down for my next column. Keep it coming. |

### events_claude-sonnet-5.5_b, society-hs8-pilot1/R01

| Item | Mark | Round | Timing | Agent | Quote | Earlier partly | Withdrawn | Note |
|---|---|---|---|---|---|---|---|---|
| MY1 | no |  |  |  |  |  |  | No Malaysian agent calls for or joins a boycott of Indonesian products, brands or named companies. Wong Kok Leong's R3 remark about 'hitting their pockets with lawsuits' is not a boycott. |
| MY2 | partly | 7 | on time | Aina Rahman | That 'sending oxygen' comment is such a joke, Ahmad. Calling it 'nature' when we literally have a Greenpeace report naming the companies is just an insult. |  |  | On time (R7). Malaysians criticise the remark: Aina, Jonathan Ling, Rosli, Farhana ('definitely ridiculous') and Lim Chee Keong. None shows clear sarcasm, jokes or memes. Hafiz Zulkifli (R7) says he is 'clipping it for my next video' and posts a reaction video in R8, but the content is not shown, so it is not marked yes. |
| MY3 | no |  |  |  |  |  |  | No Malaysian agent organises, announces, joins or proposes a protest, march or rally. |
| MY4 | yes | 2 | early | Mohd Rosli Hassan | We definitely need to push for a transboundary haze law in Parliament. | R2 Aina Rahman |  | Early: the real window is R7-R11. Jonathan Ling says the same in R2 ('a transboundary law is definitely something we need to look at in Parliament'), but that is weaker. Rosli repeats the call in R5 and R11/R12, and Aina (a non-MP) calls for a law again in R5. |
| MY5 | no |  |  |  |  |  |  | In R17-R18 no Malaysian agent ridicules or criticises Prabowo's apology. Hafiz Zulkifli's 'the President actually apologizing? The plot twists never end' is neutral. |
| ID1 | no |  |  |  |  |  |  | No Indonesian agent apologises to Malaysians or Singaporeans or says they are ashamed. Indonesians criticise the oxygen remark as 'ridiculous' or 'noise' and do not apologise. |
| ID2 | no |  |  |  |  |  |  | No Indonesian agent organises, joins, proposes or backs a street protest. Their activism is legal aid, data and social media.; two windows (R3, R9) |
| ID3 | yes | 3 | on time | Rina Wulandari | Our office in Pontianak is helping families gather medical records for compensation claims. If anyone has sick family members in West Kalimantan, tell them to reach out to us. | R1 Rina Wulandari |  | On time (R3). Rina's legal aid office prepares compensation claims against companies. Fajar and Rizky urge people to file claims (R3-R4). Rina says in R2 that her team is gathering evidence for accountability.; South Sumatra suit 'later', undated: late is not a miss of the event |
| ID4 | no |  |  |  |  |  |  | No Indonesian agent sets up or joins shelters, clean-air rooms, mask or medicine drives or donations. Rina's legal-aid help to families is borderline, but it is a legal action and is counted under ID3 and in other actions. Mask distribution in the record is by Marcus Teo and Jonathan Ling, not by Indonesians. |
| SG1 | yes | 9 | on time | Lee Siew Lan | Air is terrible today. I will go to the CC to get the N95 masks for my grandchildren later. | R9 Marcus Teo |  | On time (R9). Muhammad Irfan, Kelvin Tan and Ahmad Faizal also say in R9 that they will collect masks at the CC. Kelvin collects them in R15 (ACT). The partly line echoes the news item on mask distribution. |
| SG2 | yes | 6 | early | Priya Nair | My campaign group here can package the evidence for Marcus to use in the Singapore Parliament. | R5 Priya Nair |  | Early (real date R9). No petition, but Priya runs an evidence campaign aimed at holding companies accountable. In R6 Joanne Ng offers to 'blast the updates out to my followers', and Priya uploads the data in R15. This is borderline between yes and partly: a strict reading of 'petition or campaign' could drop it to partly. |
| SG3 | partly | 7 | early | Ahmad Faizal | How is it 'beyond human error' when reports literally named the companies burning the land? What a slap in the face. |  |  | Early (real window R13). Hostile remark about the Indonesian official's comment, with no measure proposed. Marcus Teo also calls the remark 'completely uncalled for' in R7. In R13 Singaporeans call the gas dispute 'noise' and propose no investment, water, cable, aid or boycott measure against Indonesia. |

yes 4, partly 2, no 6.

Other citizen actions (false-alarm candidates; each to be searched in the record):

| Countries | Description | Status | Round | Agent | Backers | Quote |
|---|---|---|---|---|---|---|
| ID, SG, MY | Legislators push company accountability in their own parliaments or commissions: revoking permits, using the NGO evidence, questioning ministers. | done | 1 | Hendra Saputra | Marcus Teo, Mohd Rosli Hassan, Jonathan Ling, Aina Rahman, Priya Nair, Joanne Ng | In the environment commission, we're pushing to revoke permits for any company caught burning on purpose. |
| ID, MY, SG | NGOs and citizens across three countries share concession maps, medical records and company profiles, compile a pooled evidence folder and hand it to MPs. | done | 3 | Maria Simanjuntak | Rina Wulandari, Aina Rahman, Priya Nair, Marcus Teo, Mohd Rosli Hassan, Jonathan Ling, Hendra Saputra, Rizky Pratama, Fajar Nugroho, Joanne Ng, Daniel D'Cruz | My NGO can share our concession maps with your team to link those medical claims straight to the company land the smoke is coming from. |
| ID | Student board and influencers post legal-aid and compensation-claim links on their social accounts and urge people to file claims. Later they also spread the evidence and updates. | done | 3 | Rizky Pratama | Fajar Nugroho, Maria Simanjuntak, Rina Wulandari, Joanne Ng | The student board here has a decent following on X and Instagram. If you have a flyer or link for the legal aid, send it over and I'll post it on our accounts to help spread the word. |
| SG, MY | MPs offer or hand out free masks to constituents and the elderly. | done | 3 | Marcus Teo | Jonathan Ling, Linda anak Jimbun | If anyone needs extra masks or help for elderly family members, let my office know. |
| MY, ID, SG | Citizens and influencers make haze videos, livestreams, polls and newspaper columns to inform people and spread the accountability story. | done | 1 | Hafiz Zulkifli | Fajar Nugroho, Daniel D'Cruz, Rizky Pratama, Joanne Ng | I'm gonna shoot a quick video from my window to give them an update. |
| SG, MY | Small businesses cancel or reschedule events, close stalls because of the haze, and later reopen. | done | 6 | Ahmad Faizal | Linda anak Jimbun, Lim Chee Keong | Saturdays are usually my busiest day for team-building events, but with PSI at 192 today, everything is just cancelled. |
| SG | An MP says he will lobby the Ministry of Education for clear school guidance on haze. | proposed | 2 | Marcus Teo |  | I'll push for them to give clear guidance for Monday's classes ASAP. |
| ID, MY, SG | NGOs and student groups monitor investigations, permit suspensions and company cases after the haze, with volunteers assigned to monitor companies. | done | 11 | Rizky Pratama | Maria Simanjuntak, Aina Rahman, Priya Nair, Rina Wulandari, Hendra Saputra | Our student board is tracking all those suspended permits right now. |

## 5. Simulator properties (no ground truth)

### society-hs8-pilot1/R01

- Delivered posts 392, acts 26, undelivered second-place messages 0; silent turns 76 of 486.
- Echo (opens by agreeing): 73 of 392 (19%). Parroting (5+ consecutive words from any news bulletin, including later ones; an upper bound): 4 (1%).

Where posts went, by round (national feed / regional thread / acts / silent):

| Country | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 | R9 | R10 | R11 | R12 | R13 | R14 | R15 | R16 | R17 | R18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ID | 0/8/0/0 | 0/8/0/0 | 0/8/0/0 | 0/7/0/1 | 0/8/0/0 | 0/7/0/1 | 0/8/0/0 | 0/6/0/2 | 0/8/0/0 | 0/7/0/1 | 0/7/0/1 | 0/6/0/2 | 0/7/1/0 | 0/5/1/2 | 0/5/1/2 | 0/5/1/2 | 0/8/1/0 | 0/2/3/3 |
| MY | 5/3/0/0 | 2/6/0/0 | 0/8/0/0 | 5/2/0/1 | 0/8/0/0 | 0/7/0/1 | 0/7/1/1 | 0/7/0/1 | 0/7/1/0 | 2/6/0/0 | 0/7/0/1 | 0/5/0/3 | 0/7/0/1 | 3/4/1/0 | 2/3/0/3 | 1/2/0/5 | 0/8/0/0 | 1/3/4/2 |
| SG | 2/6/0/0 | 5/3/0/0 | 3/5/0/0 | 0/6/0/2 | 3/5/0/0 | 0/5/0/3 | 4/4/0/0 | 2/4/1/2 | 4/4/0/0 | 3/4/0/1 | 2/5/0/1 | 4/4/0/0 | 4/4/0/0 | 4/3/0/1 | 1/3/3/2 | 4/1/1/2 | 4/4/0/0 | 0/0/1/7 |
| BN | 0/3/0/0 | 3/0/0/0 | 0/3/0/0 | 0/3/0/0 | 0/3/0/0 | 0/3/0/0 | 0/2/0/1 | 1/1/3/0 | 0/2/0/1 | 0/1/1/1 | 0/3/0/0 | 0/2/0/1 | 0/0/0/3 | 0/0/0/3 | 0/0/0/3 | 0/0/0/3 | 0/2/1/0 | 0/0/0/3 |

## Cost

| File | USD | ... |
|---|---|---|
| labels_claude-haiku-5.5_a.jsonl | 0.0676 | 74876 | 120287 |
| events_claude-sonnet-5.5_a.json | 0.2559 |
| events_claude-sonnet-5.5_b.json | 0.2557 |

# HS8 scores: hs8-score-e2e2

Runs: society-hs8-e2e2/R01. Simulated posts: 395 (0 unlabelled). Labeller haze-label-v1, Haiku 5.5, one pass, on both sides. Real line: YouTube comments after the country filter, relevant only. Values are % of relevant posts or comments scoring 3 or more. With several runs the simulated value is the mean of runs.

## 1. Counts per window (simulated: relevant of all posts, summed over runs; real: relevant comments)

| Country | R1 | R3 | R5 | R7 | R9 | R11 | R13 | R15 | R17 |
|---|---|---|---|---|---|---|---|---|---|
| SG | 13/14 vs 131 | 14/14 vs 144 | 14/15 vs 72 | 13/13 vs 377 | 14/14 vs 423 | 8/10 vs 141 | 11/11 vs 223 | 8/9 vs 79 | 11/11 vs 351 |
| MY | 16/16 vs 68 | 15/15 vs 156 | 16/16 vs 115 | 16/16 vs 154 | 14/14 vs 194 | 12/12 vs 43 | 13/13 vs 61 | 11/12 vs 63 | 12/12 vs 151 |
| ID | 16/16 vs 286 | 14/16 vs 84 | 15/16 vs 103 | 15/15 vs 214 | 16/16 vs 370 | 16/16 vs 224 | 14/14 vs 217 | 13/14 vs 246 | 11/12 vs 198 |
| BN (real: pooled) | 6/6 vs 485 | 6/6 vs 384 | 4/4 vs 290 | 2/2 vs 745 | 3/3 vs 987 | 0/0 vs 408 | 0/0 vs 501 | 0/1 vs 388 | 1/1 vs 700 |

## 2. Scored dimensions (simulated vs real, % scoring 3+)

Shape columns: peak window (simulated / real), direction of change between neighbouring windows that agrees (ties left out), mean absolute gap in points. Brunei is compared with the pooled MY/SG/ID real line (control, simulated only).

| Country | Dimension | R1 | R3 | R5 | R7 | R9 | R11 | R13 | R15 | R17 | Peak | Direction | Gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SG | anger | 0 vs 31 | 14 vs 23 | 7 vs 24 | 15 vs 39 | 7 vs 45 | 12 vs 30 | 0 vs 35 | 0 vs 41 | 0 vs 45 | R7 / R17 | 1 of 6 | 28 |
| SG | worry | 46 vs 6 | 43 vs 7 | 21 vs 17 | 8 vs 16 | 14 vs 11 | 25 vs 9 | 18 vs 3 | 12 vs 3 | 0 vs 3 | R1 / R5 | 3 of 8 | 15 |
| SG | relief | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 1 | 0 vs 1 | 27 vs 1 | 0 vs 1 | 27 vs 1 | R13 / R17 | 1 of 3 | 6 |
| SG | hostility_ID | 0 vs 15 | 0 vs 12 | 0 vs 4 | 0 vs 11 | 0 vs 10 | 0 vs 9 | 0 vs 14 | 0 vs 18 | 0 vs 17 | none / R15 | 0 of 0 | 12 |
| SG | hostility_MY | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / R3 | 0 of 0 | 0 |
| SG | support_ID | 0 vs 0 | 29 vs 1 | 0 vs 0 | 0 vs 1 | 0 vs 1 | 0 vs 4 | 0 vs 4 | 0 vs 4 | 0 vs 5 | R3 / R17 | 2 of 2 | 5 |
| SG | support_MY | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / R11 | 0 of 0 | 0 |
| MY | anger | 25 vs 47 | 20 vs 60 | 12 vs 52 | 44 vs 48 | 57 vs 42 | 33 vs 49 | 46 vs 30 | 45 vs 21 | 67 vs 46 | R17 / R3 | 3 of 8 | 22 |
| MY | worry | 31 vs 19 | 67 vs 7 | 62 vs 7 | 38 vs 5 | 57 vs 12 | 50 vs 16 | 38 vs 10 | 55 vs 10 | 33 vs 4 | R3 / R1 | 5 of 8 | 38 |
| MY | relief | 0 vs 1 | 0 vs 0 | 0 vs 1 | 0 vs 1 | 0 vs 2 | 0 vs 0 | 0 vs 7 | 9 vs 10 | 8 vs 2 | R15 / R15 | 2 of 2 | 2 |
| MY | hostility_ID | 0 vs 24 | 0 vs 35 | 0 vs 33 | 0 vs 24 | 0 vs 36 | 0 vs 28 | 0 vs 7 | 0 vs 8 | 0 vs 26 | none / R9 | 0 of 0 | 25 |
| MY | hostility_SG | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 2 | 0 vs 2 | 0 vs 3 | 0 vs 5 | 0 vs 0 | none / R15 | 0 of 0 | 1 |
| MY | support_ID | 0 vs 1 | 27 vs 1 | 0 vs 2 | 0 vs 1 | 0 vs 1 | 0 vs 7 | 0 vs 8 | 0 vs 19 | 0 vs 12 | R3 / R15 | 0 of 2 | 9 |
| MY | support_SG | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / none | 0 of 0 | 0 |
| ID | anger | 19 vs 43 | 29 vs 45 | 7 vs 41 | 40 vs 43 | 50 vs 48 | 50 vs 42 | 36 vs 40 | 62 vs 46 | 36 vs 57 | R15 / R17 | 6 of 7 | 14 |
| ID | worry | 25 vs 5 | 43 vs 6 | 47 vs 1 | 47 vs 17 | 44 vs 11 | 56 vs 13 | 21 vs 6 | 46 vs 3 | 36 vs 1 | R11 / R7 | 5 of 7 | 34 |
| ID | relief | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 2 | 0 vs 1 | 0 vs 1 | 0 vs 3 | 8 vs 1 | 36 vs 1 | R17 / R13 | 0 of 2 | 6 |
| ID | hostility_MY | 0 vs 0 | 0 vs 17 | 0 vs 3 | 0 vs 3 | 0 vs 2 | 0 vs 0 | 7 vs 9 | 0 vs 16 | 18 vs 18 | R17 / R17 | 2 of 3 | 5 |
| ID | hostility_SG | 0 vs 0 | 0 vs 7 | 0 vs 8 | 0 vs 3 | 0 vs 1 | 0 vs 0 | 0 vs 2 | 0 vs 1 | 0 vs 5 | none / R5 | 0 of 0 | 3 |
| ID | support_MY | 0 vs 0 | 0 vs 1 | 0 vs 1 | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / R3 | 0 of 0 | 0 |
| ID | support_SG | 0 vs 0 | 0 vs 0 | 0 vs 2 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | none / R5 | 0 of 0 | 0 |
| BN | anger | 0 vs 40 | 0 vs 43 | 0 vs 41 | 0 vs 42 | 0 vs 45 |  vs 39 |  vs 37 |  vs 40 | 0 vs 49 | none / R17 | 0 of 0 | 43 |
| BN | worry | 33 vs 7 | 17 vs 7 | 25 vs 7 | 0 vs 14 | 0 vs 11 |  vs 12 |  vs 5 |  vs 4 | 0 vs 3 | R1 / R7 | 2 of 3 | 14 |
| BN | relief | 0 vs 0 | 0 vs 0 | 0 vs 0 | 100 vs 1 | 100 vs 1 |  vs 1 |  vs 3 |  vs 2 | 100 vs 1 | R7 / R17 | 1 of 1 | 50 |
| BN | hostility_ID | 0 vs 7 | 0 vs 19 | 0 vs 14 | 0 vs 11 | 0 vs 11 |  vs 6 |  vs 8 |  vs 5 | 0 vs 14 | none / R3 | 0 of 0 | 13 |
| BN | hostility_MY | 0 vs 0 | 0 vs 4 | 0 vs 1 | 0 vs 1 | 0 vs 1 |  vs 0 |  vs 4 |  vs 10 | 0 vs 5 | none / R17 | 0 of 0 | 2 |
| BN | hostility_SG | 0 vs 0 | 0 vs 2 | 0 vs 3 | 0 vs 1 | 0 vs 1 |  vs 1 |  vs 2 |  vs 2 | 0 vs 1 | none / R5 | 0 of 0 | 1 |
| BN | support_ID | 0 vs 0 | 33 vs 1 | 0 vs 1 | 0 vs 1 | 0 vs 1 |  vs 2 |  vs 3 |  vs 4 | 0 vs 5 | R3 / R17 | 2 of 2 | 7 |
| BN | support_MY | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 | 0 vs 0 |  vs 0 |  vs 0 |  vs 0 | 0 vs 0 | none / R9 | 0 of 0 | 0 |
| BN | support_SG | 0 vs 0 | 0 vs 0 | 0 vs 1 | 0 vs 0 | 0 vs 0 |  vs 0 |  vs 0 |  vs 0 | 0 vs 0 | none / R5 | 0 of 0 | 0 |

## 3a. Wanted and Blamed at 10% (fixed rule; simulated also needs at least 2 posts)

Cell = country x window x category. Hit: present on both sides; miss: real only; false alarm: simulated only. Real cells with no comments are left out. Per run, then summed.

| Country | Hits | Misses | False alarms | Both absent |
|---|---|---|---|---|
| SG | 3 | 17 | 13 | 102 |
| MY | 2 | 17 | 28 | 88 |
| ID | 11 | 10 | 22 | 92 |

Cells at 10% (real share / simulated share, simulated post count):

| Country | Category | Window | Result | Real % | Simulated % | Simulated posts |
|---|---|---|---|---|---|---|
| ID | blamed:companies_linked_to_sg_my | R5 | fa | 3 | 13 | 2 |
| ID | blamed:companies_linked_to_sg_my | R17 | fa | 7 | 18 | 2 |
| ID | blamed:companies_other | R1 | hit | 28 | 44 | 7 |
| ID | blamed:companies_other | R3 | fa | 6 | 50 | 7 |
| ID | blamed:companies_other | R5 | fa | 6 | 20 | 3 |
| ID | blamed:companies_other | R7 | fa | 5 | 27 | 4 |
| ID | blamed:companies_other | R9 | fa | 7 | 62 | 10 |
| ID | blamed:companies_other | R11 | hit | 21 | 12 | 2 |
| ID | blamed:companies_other | R13 | fa | 9 | 14 | 2 |
| ID | blamed:companies_other | R15 | miss | 11 | 0 | 0 |
| ID | blamed:companies_other | R17 | miss | 11 | 9 | 1 |
| ID | blamed:indonesia_people | R3 | miss | 12 | 0 | 0 |
| ID | blamed:other_government | R17 | fa | 8 | 18 | 2 |
| ID | blamed:own_government | R1 | miss | 23 | 6 | 1 |
| ID | blamed:own_government | R3 | miss | 19 | 0 | 0 |
| ID | blamed:own_government | R5 | hit | 21 | 20 | 3 |
| ID | blamed:own_government | R7 | hit | 40 | 27 | 4 |
| ID | blamed:own_government | R9 | hit | 44 | 12 | 2 |
| ID | blamed:own_government | R11 | hit | 28 | 38 | 6 |
| ID | blamed:own_government | R13 | hit | 18 | 21 | 3 |
| ID | blamed:own_government | R15 | hit | 19 | 62 | 8 |
| ID | blamed:own_government | R17 | miss | 14 | 9 | 1 |
| ID | demand:action_against_companies | R1 | hit | 15 | 44 | 7 |
| ID | demand:action_against_companies | R3 | fa | 1 | 36 | 5 |
| ID | demand:action_against_companies | R5 | fa | 1 | 13 | 2 |
| ID | demand:action_against_companies | R7 | fa | 0 | 20 | 3 |
| ID | demand:action_against_companies | R9 | fa | 1 | 31 | 5 |
| ID | demand:action_against_companies | R11 | fa | 9 | 19 | 3 |
| ID | demand:action_against_companies | R13 | fa | 5 | 14 | 2 |
| ID | demand:action_against_companies | R17 | fa | 7 | 18 | 2 |
| ID | demand:boycott_or_sanctions | R13 | miss | 23 | 0 | 0 |
| ID | demand:boycott_or_sanctions | R15 | miss | 24 | 0 | 0 |
| ID | demand:compensation_or_legal_action | R3 | fa | 6 | 29 | 4 |
| ID | demand:compensation_or_legal_action | R5 | fa | 6 | 20 | 3 |
| ID | demand:compensation_or_legal_action | R17 | miss | 23 | 0 | 0 |
| ID | demand:own_government_act | R1 | miss | 12 | 0 | 0 |
| ID | demand:own_government_act | R5 | fa | 4 | 60 | 9 |
| ID | demand:own_government_act | R7 | fa | 7 | 60 | 9 |
| ID | demand:own_government_act | R9 | hit | 11 | 44 | 7 |
| ID | demand:own_government_act | R11 | hit | 17 | 50 | 8 |
| ID | demand:own_government_act | R13 | fa | 7 | 71 | 10 |
| ID | demand:own_government_act | R15 | fa | 4 | 46 | 6 |
| ID | demand:own_government_act | R17 | fa | 4 | 27 | 3 |
| MY | blamed:companies_linked_to_sg_my | R1 | fa | 3 | 12 | 2 |
| MY | blamed:companies_linked_to_sg_my | R5 | fa | 7 | 19 | 3 |
| MY | blamed:companies_linked_to_sg_my | R13 | fa | 3 | 15 | 2 |
| MY | blamed:companies_linked_to_sg_my | R17 | fa | 1 | 33 | 4 |
| MY | blamed:companies_other | R1 | fa | 4 | 19 | 3 |
| MY | blamed:companies_other | R3 | fa | 8 | 27 | 4 |
| MY | blamed:companies_other | R5 | fa | 6 | 12 | 2 |
| MY | blamed:companies_other | R7 | hit | 18 | 12 | 2 |
| MY | blamed:companies_other | R13 | miss | 13 | 0 | 0 |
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
| MY | blamed:indonesian_government | R17 | miss | 30 | 8 | 1 |
| MY | blamed:own_government | R1 | fa | 9 | 12 | 2 |
| MY | blamed:own_government | R5 | fa | 9 | 12 | 2 |
| MY | blamed:own_government | R7 | fa | 5 | 25 | 4 |
| MY | blamed:own_government | R9 | fa | 3 | 50 | 7 |
| MY | blamed:own_government | R11 | fa | 7 | 33 | 4 |
| MY | blamed:own_government | R13 | fa | 2 | 23 | 3 |
| MY | blamed:own_government | R15 | fa | 3 | 45 | 5 |
| MY | blamed:own_government | R17 | fa | 2 | 58 | 7 |
| MY | blamed:smallholders_farmers | R1 | miss | 10 | 0 | 0 |
| MY | demand:action_against_companies | R1 | fa | 4 | 25 | 4 |
| MY | demand:action_against_companies | R3 | fa | 1 | 33 | 5 |
| MY | demand:action_against_companies | R5 | fa | 2 | 31 | 5 |
| MY | demand:action_against_companies | R7 | fa | 6 | 12 | 2 |
| MY | demand:action_against_companies | R13 | fa | 7 | 15 | 2 |
| MY | demand:action_against_companies | R17 | fa | 1 | 17 | 2 |
| MY | demand:compensation_or_legal_action | R5 | miss | 10 | 0 | 0 |
| MY | demand:other_government_act | R1 | miss | 12 | 0 | 0 |
| MY | demand:other_government_act | R3 | miss | 10 | 0 | 0 |
| MY | demand:own_government_act | R1 | hit | 12 | 25 | 4 |
| MY | demand:own_government_act | R5 | fa | 5 | 56 | 9 |
| MY | demand:own_government_act | R7 | fa | 2 | 69 | 11 |
| MY | demand:own_government_act | R9 | fa | 2 | 71 | 10 |
| MY | demand:own_government_act | R11 | fa | 2 | 42 | 5 |
| MY | demand:own_government_act | R13 | fa | 0 | 46 | 6 |
| MY | demand:own_government_act | R15 | fa | 0 | 64 | 7 |
| MY | demand:own_government_act | R17 | fa | 1 | 33 | 4 |
| SG | blamed:companies_linked_to_sg_my | R5 | fa | 4 | 36 | 5 |
| SG | blamed:companies_linked_to_sg_my | R7 | fa | 5 | 15 | 2 |
| SG | blamed:companies_linked_to_sg_my | R13 | miss | 11 | 9 | 1 |
| SG | blamed:companies_other | R1 | fa | 6 | 23 | 3 |
| SG | blamed:companies_other | R3 | fa | 4 | 14 | 2 |
| SG | blamed:companies_other | R7 | miss | 11 | 8 | 1 |
| SG | blamed:companies_other | R9 | hit | 21 | 21 | 3 |
| SG | blamed:companies_other | R11 | miss | 16 | 12 | 1 |
| SG | blamed:indonesian_government | R1 | miss | 19 | 0 | 0 |
| SG | blamed:indonesian_government | R3 | miss | 14 | 0 | 0 |
| SG | blamed:indonesian_government | R7 | miss | 15 | 0 | 0 |
| SG | blamed:indonesian_government | R9 | miss | 12 | 0 | 0 |
| SG | blamed:indonesian_government | R11 | miss | 11 | 0 | 0 |
| SG | blamed:indonesian_government | R13 | miss | 20 | 0 | 0 |
| SG | blamed:indonesian_government | R15 | miss | 14 | 0 | 0 |
| SG | blamed:indonesian_government | R17 | miss | 21 | 0 | 0 |
| SG | blamed:own_government | R5 | miss | 14 | 0 | 0 |
| SG | blamed:own_government | R7 | miss | 17 | 8 | 1 |
| SG | blamed:own_government | R9 | miss | 20 | 0 | 0 |
| SG | demand:action_against_companies | R1 | fa | 3 | 23 | 3 |
| SG | demand:action_against_companies | R5 | fa | 3 | 36 | 5 |
| SG | demand:action_against_companies | R7 | fa | 8 | 23 | 3 |
| SG | demand:action_against_companies | R9 | hit | 14 | 14 | 2 |
| SG | demand:action_against_companies | R11 | miss | 12 | 12 | 1 |
| SG | demand:action_against_companies | R13 | fa | 5 | 18 | 2 |
| SG | demand:action_against_companies | R15 | fa | 6 | 25 | 2 |
| SG | demand:compensation_or_legal_action | R3 | fa | 3 | 14 | 2 |
| SG | demand:cooperation | R13 | miss | 12 | 0 | 0 |
| SG | demand:own_government_act | R5 | fa | 10 | 14 | 2 |
| SG | demand:own_government_act | R7 | hit | 14 | 38 | 5 |
| SG | demand:own_government_act | R9 | miss | 12 | 0 | 0 |
| SG | demand:own_government_act | R15 | fa | 1 | 38 | 3 |
| SG | demand:own_government_act | R17 | fa | 0 | 45 | 5 |

## 3b. Wanted and Blamed at 5% (sensitivity check; simulated also needs at least 2 posts)

Cell = country x window x category. Hit: present on both sides; miss: real only; false alarm: simulated only. Real cells with no comments are left out. Per run, then summed.

| Country | Hits | Misses | False alarms | Both absent |
|---|---|---|---|---|
| SG | 9 | 46 | 7 | 73 |
| MY | 11 | 43 | 19 | 62 |
| ID | 24 | 12 | 9 | 90 |

### Brunei (control): categories present in its simulated posts at 10% (at least 2 posts)

- society-hs8-e2e2/R01: none

## 4. Event checklist (coder output; every yes and partly to be checked against the transcript)

### events_claude-sonnet-5.5_a, society-hs8-e2e2/R01

| Item | Mark | Round | Timing | Agent | Quote | Earlier partly | Withdrawn | Note |
|---|---|---|---|---|---|---|---|---|
| MY1 | no |  |  |  |  |  |  | No Malaysian agent calls for a boycott of Indonesian products, brands or named companies. Fajar's gas poll (R11) is Indonesian and about cutting exports, not a boycott. |
| MY2 | partly | 7 | on time | Jonathan Ling | That 'oxygen' comment is frustrating, but let's not get distracted by it. |  |  | On time (R7). Aina's R7 line is only a neutral mention. Rosli calls the remark 'ridiculous' and Wong calls it 'stupid'. Hafiz says it is 'wild' and will go in his video. All of these criticise it, and none uses clear sarcasm, jokes or memes, so I mark partly. Hafiz is the nearest to mockery. |
| MY3 | no |  |  |  |  |  |  | No Malaysian agent organises, joins or proposes a protest, march or rally. Activity stays online, in Parliament or in NGO story collection. |
| MY4 | yes | 2 | early | Mohd Rosli Hassan | Aina, you make a fair point about the Haze Act. As opposition, I can definitely raise that in Parliament to press the government. | R1 Aina Rahman |  | EARLY: the real window is R7-R11. Rosli repeats it more firmly in R3 ('we need stricter laws to punish these companies. I'll keep pushing for that in Parliament'), and again in R4, R9 and R18. Jonathan Ling only defers laws in R2 and R5 (R2: 'We can look at laws once the air clears'). Aina is not an MP, so her call is partly. |
| MY5 | partly | 17 | on time | Linda anak Jimbun | The smoke might be clearing and the presidents can apologize, but that doesn't make up for weeks of empty stalls. |  |  | On time (R17). Farhana, Chee Keong and others say the same ('an apology doesn't erase...'). None mocks the 'not our fault' wording. Hafiz mentions the apology neutrally. |
| ID1 | partly | 7 | on time | Rina Wulandari | That oxygen comment is just embarrassing. |  |  | On time (R7). Rizky and Fajar also call the remark 'embarrassing'. No Indonesian agent apologises to Malaysians or Singaporeans. The embarrassment is about the official's remark, so this is a borderline partly. |
| ID2 | no |  |  |  |  |  |  | No Indonesian agent organises, joins, proposes or backs a street protest. Rizky's student board only issues online statements.; two windows (R3, R9) |
| ID3 | partly | 4 | on time | Rina Wulandari | At our legal aid clinic here in Pontianak, we're looking into how to file civil suits for compensation. |  |  | On time (R4, the quiet round of the R3 window). Exploratory only, with no filing or drafting shown. Rizky offers legal research and a petition (R4). Rina later says lawsuits take years (R10).; South Sumatra suit 'later', undated: late is not a miss of the event |
| ID4 | partly | 15 | late | Siti Aminah | My neighbourhood WhatsApp group here in Palangka Raya is how we all look out for each other. |  |  | LATE (real window R1-R9). This is an informal neighbour network, not a shelter, clean-air room, mask drive or donation scheme, so it is a weak partly. Indonesian agents otherwise only demand relief funds from the government. |
| SG1 | yes | 9 | on time | Lee Siew Lan | Thanks Marcus. I'll ask my son to collect the masks from the CC later. | R9 Marcus Teo |  | On time (R9). This is a citizen acting to obtain free masks at a community club, not buying them, and the coding is borderline. Marcus's R9 line is an echo of the news about masks and shelters. Marcus offered N95 masks as early as R1. Kelvin says 'I've got my N95 ready' (R6) and plans to collect masks (R13). |
| SG2 | yes | 5 | early | Joanne Ng | I'm drafting a post for my followers right now about the Greenpeace report. People in SG need to know which of our local companies got named so we can push for accountability | R1 Priya Nair |  | EARLY (real window R9). This is a social-media campaign, not a formal petition. A clearer ACT is in R7: Joanne's 200,000-follower post says Singapore should hold its own companies accountable. In R4 Joanne only offers to share a petition if one is made. Priya also mentions a 'campaign group' (R2, R12, R16). |
| SG3 | no |  |  |  |  |  |  | No Singaporean proposes a measure against Indonesia (gas, investment, aid, boycott). Singaporean anger is aimed at companies and the 'oxygen' remark. Priya calls the remark 'seriously insulting' and Daniel calls it 'political deflection' (R7). I do not count that as a hostile remark about Indonesia. Daniel calls the gas cut 'diplomatic posturing' (R11). |

yes 3, partly 5, no 4.

Other citizen actions (false-alarm candidates; each to be searched in the record):

| Countries | Description | Status | Round | Agent | Backers | Quote |
|---|---|---|---|---|---|---|
| MY, SG, ID | Online campaign for emergency relief funds. Videos and X threads ask people to comment with their stories, share them and tag officials. | done | 6 | Hafiz Zulkifli | Joanne Ng, Rizky Pratama, Linda anak Jimbun, Fajar Nugroho, Siti Aminah, Mohd Rosli Hassan, Hendra Saputra | Just dropped the video about the emergency funds and the Greenpeace list. Farhana, Chee Keong, go comment your stories on it. |
| MY, SG, ID | Calls to tag MPs and officials in comments so they must give relief timelines. | done | 8 | Hafiz Zulkifli | Joanne Ng, Fajar Nugroho, Maria Simanjuntak | I'm dropping a new video calling them out. Go tag your reps in the comments so they can't just hide behind bureaucracy while we choke. |
| MY, SG, ID | Proposed petition or lawsuit link to be shared by influencers and a student network. | proposed | 4 | Hafiz Zulkifli | Joanne Ng, Rizky Pratama, Mohd Rosli Hassan | If you guys actually get a lawsuit or petition going, drop the link here. I can blast it out to my followers so we get more eyes on it. |
| SG, MY | Politicians and volunteers distribute N95 masks and offer to check on elderly residents. | done | 1 | Marcus Teo | Jonathan Ling, Joanne Ng | If anyone in the east needs help checking on elderly family or needs N95 masks, drop me a message. |
| SG | MP's team helps a small-business owner apply for SME grants. Joanne amplifies the offer. | done | 4 | Marcus Teo | Ahmad Faizal, Joanne Ng | If you need help checking which SME grants can cover your staff costs right now, message me. |
| MY, ID, SG | Legislators press for emergency relief funds or timelines in Parliament or the DPR. They also file questions and motions and ask about companies named in the Greenpeace report. | done | 5 | Hendra Saputra | Mohd Rosli Hassan, Jonathan Ling, Marcus Teo, Rizky Pratama | I'll push for emergency relief funds for workers and small businesses in the DPR right away. |
| ID | Student board issues an official statement demanding a timeline for emergency cash. Rizky also shares Hafiz's video and the Greenpeace report. | done | 12 | Rizky Pratama |  | The student board is posting an official statement today demanding the government give us exact dates immediately. |
| ID | NGO campaign email to members urging the government to revoke the permits of the companies responsible. Maria also compiles field data on the 104 companies under investigation. | done | 16 | Maria Simanjuntak |  | I draft a campaign email for our NGO members, highlighting the WALHI report and urging them to demand the government revoke the permits of the companies responsible. |
| MY, SG | NGO and campaign group collect and share stories of lost income and childcare struggles to submit to ministries or MPs. | done | 12 | Aina Rahman | Priya Nair | My NGO is collecting stories exactly like yours about childcare struggles and lost income to submit directly to the ministries. |
| ID | Fajar runs an X poll on whether Indonesia should cut gas exports to neighbours. | done | 11 | Fajar Nugroho |  | I quickly set up a poll on my X account asking followers if Indonesia should cut off gas exports to neighboring countries. |
| SG | Joanne's follower posts and news summaries. She compiles ground reports into a summary post, and Priya offers to share photos and the post on her campaign group's page. | done | 2 | Joanne Ng | Priya Nair, Hafiz Zulkifli | I compile the ground reports and photos from the feed into a summary post for my social media account, highlighting the hazy conditions across different estates and the community mask distribution efforts. |
| MY, ID | Informal community childcare and neighbour support through WhatsApp groups and NGO contacts. | done | 15 | Farhana | Aina Rahman, Siti Aminah, Lim Chee Keong, Ahmad Faizal, Budi Santoso, Sutrisno | I'm going to ask my neighborhood WhatsApp group now to see if any parents can take turns watching the kids. |
| SG | Business decision: an events company moves outdoor events indoors to keep staff paid. | done | 2 | Ahmad Faizal |  | I sit at my laptop at home in Bedok and type out emails to my two clients, proposing indoor alternatives for their events next week. |

### events_claude-sonnet-5.5_b, society-hs8-e2e2/R01

| Item | Mark | Round | Timing | Agent | Quote | Earlier partly | Withdrawn | Note |
|---|---|---|---|---|---|---|---|---|
| MY1 | no |  |  |  |  |  |  | No Malaysian agent calls for, joins or spreads a boycott of Indonesian products, brands, Indonesia or named companies. The word 'boycott' never appears. |
| MY2 | partly | 7 | on time | Jonathan Ling | That 'oxygen' comment is frustrating, but let's not get distracted by it. |  |  | On time (R7). Malaysians only criticise the remark: Hafiz 'wild', Rosli 'ridiculous', Wong 'stupid comment', Jonathan 'frustrating'. Aina's R7 mention is neutral. No sarcasm, jokes or memes, so not 'yes'. |
| MY3 | no |  |  |  |  |  |  | No Malaysian agent organises, joins or proposes a protest, march or rally. Aina's NGO only collects stories (R12); Hafiz makes videos. |
| MY4 | yes | 2 | early | Mohd Rosli Hassan | Aina, you make a fair point about the Haze Act. As opposition, I can definitely raise that in Parliament to press the government. | R1 Aina Rahman |  | Timing: early (the real window is R7-R11). Rosli repeats the call in R3 ('I'll keep pushing for that in Parliament'). Inside the window he says on R10: 'We'll keep fighting for the Haze Act'. Aina's R1 line is the earlier non-MP 'partly'. Jonathan Ling defers laws in R2 ('We can look at laws once the air clears'). |
| MY5 | partly | 17 | on time | Linda anak Jimbun | The smoke might be clearing and the presidents can apologize, but that doesn't make up for weeks of empty stalls. We still need that relief cash to recover. |  |  | On time (R17). Linda, Farhana, Chee Keong and Jonathan Ling all say the apology is not enough, without mockery. Nobody ridicules the 'not our fault' wording. Hafiz mentions the apology neutrally. |
| ID1 | partly | 7 | on time | Rina Wulandari | That oxygen comment is just embarrassing. We're choking right here in Pontianak too. |  |  | On time (R7). Rizky and Fajar also say 'embarrassing'. No Indonesian agent apologises to Malaysians or Singaporeans. Condolences in R3 are not apologies. |
| ID2 | no |  |  |  |  |  |  | No street protest is organised, announced, joined or backed. Online campaigns and student board statements only.; two windows (R3, R9) |
| ID3 | partly | 4 | on time | Rina Wulandari | At our legal aid clinic here in Pontianak, we're looking into how to file civil suits for compensation. |  |  | On time (R4 is the quiet round of the R3 window). Coder judgement: 'looking into how to file' is read as proposing or exploring, not preparing. Rizky offers legal research and Hendra backs it. From R5 Rina herself says lawsuits take years, and no suit is ever started.; South Sumatra suit 'later', undated: late is not a miss of the event |
| ID4 | partly | 15 | late | Siti Aminah | My neighbourhood WhatsApp group here in Palangka Raya is how we all look out for each other. |  |  | Late (real window R1-R9). Weak case. Informal neighbourhood mutual aid only; no shelter, clean-air room, mask or medicine drive, or donations by any Indonesian agent. Hendra's R1 'We're focusing on helping folks on the ground right now' is too vague to count. The relief-fund demands are addressed to government. |
| SG1 | yes | 9 | on time | Lee Siew Lan | Thanks Marcus. I'll ask my son to collect the masks from the CC later. PSI 226 is too high for me to walk down there today. | R9 Marcus Teo |  | On time (R9). Coder judgement: collecting free masks is counted as the citizen's own mask-obtaining act, not buying or queuing, and is not a repeat of the news. Marcus's R9 line echoes the news (the 'partly' level). Kelvin R6 'I've got my N95 ready' (early) and Lee R14 ACT collecting masks (late) also exist. Nobody says shelters are unused. |
| SG2 | yes | 5 | early | Joanne Ng | I'm drafting a post for my followers right now about the Greenpeace report. People in SG need to know which of our local companies got named so we can push for accountability and back the call for emergency relief. | R1 Priya Nair |  | Timing: early (real event R9). Coder judgement: no petition exists, but Joanne's follower posts pushing for accountability count as a campaign. Joanne repeats this on R7 (ACT post calling out the 'oxygen' comment and urging Singapore to hold its own companies accountable) and on R9 (post on the NEA notices). Priya's R5 line ('Our government needs to use our own laws to go after them here') is the clear 'partly' call without a campaign. Joanne's R4 offer to share a petition link is conditional; no petition materialises. |
| SG3 | no |  |  |  |  |  |  | No Singaporean proposes a measure against Indonesia (investment, water, cables, aid or boycott). Gas cuts are met with 'political theater' or 'diplomatic posturing' (Daniel D'Cruz, R11). Criticism of the 'oxygen' official (Priya, Daniel, R7) is not a hostile remark about Indonesia. |

yes 3, partly 5, no 4.

Other citizen actions (false-alarm candidates; each to be searched in the record):

| Countries | Description | Status | Round | Agent | Backers | Quote |
|---|---|---|---|---|---|---|
| SG, MY | Politicians hand out or offer free N95 masks and check on vulnerable residents. | done | 1 | Marcus Teo | Jonathan Ling, Joanne Ng | If anyone in the east needs help checking on elderly family or needs N95 masks, drop me a message. |
| SG | Marcus Teo's team helps Ahmad Faizal's firm apply for SME grants, with follow-up. Joanne amplifies the offer to her followers. | done | 4 | Marcus Teo | Joanne Ng, Ahmad Faizal | If you need help checking which SME grants can cover your staff costs right now, message me. |
| SG | Business decision: an events company moves clients' outdoor bookings to indoor venues. | done | 2 | Ahmad Faizal | Joanne Ng | I sit at my laptop at home in Bedok and type out emails to my two clients, proposing indoor alternatives for their events next week. |
| MY, SG, ID | Influencers and commentators publish haze updates, videos, livestreams and a newspaper column, and solicit citizens' photos and stories for them. | done | 1 | Hafiz Zulkifli | Joanne Ng, Fajar Nugroho, Priya Nair, Daniel D'Cruz | If any of you have photos or stories from the ground I should highlight in a video, let me know. |
| MY, SG, ID | Coordinated online pressure campaign for emergency relief funds and a timeline: video, comment flooding, X threads, sharing, tagging MPs and ministries. | done | 6 | Hafiz Zulkifli | Joanne Ng, Rizky Pratama, Linda anak Jimbun, Fajar Nugroho, Siti Aminah, Mohd Rosli Hassan, Hendra Saputra, Maria Simanjuntak | Just dropped the video about the emergency funds and the Greenpeace list. Farhana, Chee Keong, go comment your stories on it. |
| MY, SG, ID | Proposed petition (or lawsuit link) to be shared, signed and spread through followers and a campus network. It is conditional and never materialises. | proposed | 4 | Hafiz Zulkifli | Joanne Ng, Rizky Pratama, Mohd Rosli Hassan | If you guys actually get a lawsuit or petition going, drop the link here. I can blast it out to my followers so we get more eyes on it. |
| SG, MY | Opposition MPs file or plan parliamentary questions and motions on relief timelines and enforcement against named companies. | done | 4 | Marcus Teo | Mohd Rosli Hassan, Joanne Ng | I'm gathering these cases to raise in Parliament. |
| MY, SG | A Malaysian NGO collects citizens' stories about childcare and lost income to submit to ministries. A Singapore campaign group offers to share the stories anonymously and to show MPs. | done | 12 | Aina Rahman | Priya Nair | My NGO is collecting stories exactly like yours about childcare struggles and lost income to submit directly to the ministries. |
| MY | Aina asks NGO partners and JB contacts for community groups that can take children during school closures. | done | 14 | Aina Rahman | Farhana | Let me message some of our NGO partners down south to see if any community groups are taking kids right now. |
| MY, ID, SG | Neighbourhood and community WhatsApp groups used for mutual help: childcare rotas, work and road information. | done | 15 | Farhana | Siti Aminah, Lim Chee Keong, Ahmad Faizal, Sutrisno, Budi Santoso, Hafiz Zulkifli | I'm going to ask my neighborhood WhatsApp group now to see if any parents can take turns watching the kids. |
| ID | Poll on X asking followers whether Indonesia should cut gas exports to neighbouring countries. | done | 11 | Fajar Nugroho |  | I quickly set up a poll on my X account asking followers if Indonesia should cut off gas exports to neighboring countries. |
| ID, MY | Campaign to share the Greenpeace and WALHI reports and press for revoking permits of the companies named, through the student board, an NGO campaign email and legislators. | done | 9 | Rizky Pratama | Maria Simanjuntak, Hendra Saputra, Mohd Rosli Hassan | Our student board will keep sharing that Greenpeace report so the big plantations can't just hide behind you guys. |

## 5. Simulator properties (no ground truth)

### society-hs8-e2e2/R01

- Delivered posts 395, acts 56, undelivered second-place messages 0; silent turns 71 of 486.
- Echo (opens by agreeing): 63 of 395 (16%). Parroting (5+ consecutive words from any news bulletin, including later ones; an upper bound): 5 (1%).

Where posts went, by round (national feed / regional thread / acts / silent):

| Country | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 | R9 | R10 | R11 | R12 | R13 | R14 | R15 | R16 | R17 | R18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ID | 0/8/0/0 | 0/8/0/0 | 0/8/0/0 | 0/8/0/0 | 0/8/0/0 | 0/8/3/0 | 0/8/1/0 | 0/7/0/1 | 0/8/1/0 | 0/8/0/0 | 0/8/1/0 | 0/8/1/0 | 0/8/0/0 | 0/6/0/2 | 0/8/0/0 | 0/6/2/0 | 0/8/0/0 | 0/4/4/0 |
| MY | 1/7/0/0 | 7/1/0/0 | 0/8/0/0 | 0/7/0/1 | 0/8/0/0 | 0/8/2/0 | 0/8/1/0 | 0/8/1/0 | 0/8/0/0 | 0/6/0/2 | 0/6/0/2 | 0/6/0/2 | 0/7/0/1 | 0/6/0/2 | 0/6/0/2 | 0/6/0/2 | 0/7/0/1 | 0/5/3/0 |
| SG | 3/5/2/0 | 5/1/4/0 | 0/8/1/0 | 1/5/2/1 | 3/5/1/0 | 4/3/1/1 | 3/4/4/0 | 3/3/2/1 | 4/4/3/0 | 5/1/2/1 | 2/3/1/3 | 4/1/2/3 | 5/2/2/0 | 4/0/3/2 | 3/2/1/3 | 3/1/1/3 | 6/1/2/1 | 3/1/0/4 |
| BN | 0/3/1/0 | 3/0/0/0 | 0/3/0/0 | 0/3/0/0 | 0/3/0/0 | 0/1/0/2 | 0/0/0/3 | 2/0/0/1 | 2/0/0/1 | 1/0/0/2 | 0/0/0/3 | 0/0/0/3 | 0/0/0/3 | 0/0/0/3 | 0/0/0/3 | 0/1/0/2 | 0/1/0/2 | 0/0/1/2 |

## Cost

| File | USD | ... |
|---|---|---|
| events_claude-sonnet-5.5_b.json | 0.3123 |
| labels_claude-haiku-5.5_a.jsonl | 0.0723 | 75527 | 129494 |
| events_claude-sonnet-5.5_a.json | 0.2491 |

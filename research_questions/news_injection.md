# News injection for HS8: method and exact text (draft, 2026-12-05)

This file holds the exact text that HS8 agents will receive, word for word, round by round, and the rules that
produced it. Status: a draft for the user's review. Nothing is built or run. When it is approved, the text below
is copied into the preset unchanged, and the build tests check that the two match.

Every item was checked against the article texts fetched on 2026-11-28 (`research_news_sources/_fulltext/`; source
IDs refer to `index.csv` there). Items whose only source could not be read (HTTP 403 or 404, a search summary,
Wikipedia, a headline) are left out. Section 5 lists them.

## 1. Method

**Rounds.** There are 18 rounds, alternating:
- **News rounds** (1, 3, ..., 17) deliver a bulletin.
- **Quiet rounds** (2, 4, ..., 18) are dated the day after their news round and deliver only the date line.

| Round | Date | Round | Date |
|---|---|---|---|
| 1 | Fri 4 Sep | 2 | Sat 5 Sep |
| 3 | Fri 18 Sep | 4 | Sat 19 Sep |
| 5 | Fri 9 Oct | 6 | Sat 10 Oct |
| 7 | Sun 11 Oct | 8 | Mon 12 Oct |
| 9 | Fri 16 Oct | 10 | Sat 17 Oct |
| 11 | Wed 21 Oct | 12 | Thu 22 Oct |
| 13 | Mon 26 Oct | 14 | Tue 27 Oct |
| 15 | Fri 30 Oct | 16 | Sat 31 Oct |
| 17 | Mon 16 Nov | 18 | Tue 17 Nov |

**What a bulletin holds.** Each bulletin covers everything dated after the previous news round, up to and including
its own date. An event dated on a quiet round's day waits for the next bulletin and is given its own date.

**What goes in:** outside events only. That means:
- physical facts: air readings, fires, rain, school closures, flights;
- the public words and acts of all four governments: leaders, ministers, agencies, police, official spokespeople;
- regional bodies: ASEAN, ASMC;
- companies' public statements, and regulators' and certifiers' actions on companies;
- published research reports with new data (the Greenpeace and Pantau Gambut analysis, WALHI's mapping).

**What stays out:** anything said or done by the kinds of people in the cast. Those reactions are what we score.
That means:
- MPs, NGO campaigns and protests;
- former ministers and presidential advisers;
- commentators;
- citizens' boycotts, petitions, lawsuits, apologies, queues and online reactions.

A government item that cannot be stated without revealing such an action also stays out. For example, Indonesia's
reply to a former Singapore NMP's remark (section 5).

**Dating.** An item is dated by when the thing was said or done. If the article does not say, the item goes in the
latest news round that the publication date allows. These items are marked [date to recheck] in the sources.

**Wording:**
- "said", with no headline verbs ("hits back", "rebukes") and no adjectives;
- real quotes where an English quote exists, given in full rather than only the sharpest line;
- Indonesian-language sources are paraphrased, except one two-word quote marked "(translated)";
- numbers exactly as the source gives them;
- when a running count is updated within one bulletin, only the latest figure is kept.

**Who receives it:** every agent receives the same bulletin. Agents know their own nationality, and past runs show
they rarely take up another country's domestic news (section 6, point 4).

## 2. Changes from the HS5-HS7A news

| Change | Item |
|---|---|
| Removed, could not be verified in any fetched text | Japan's military helicopters (stage 2); haze in southern Vietnam on 14 Sep; Malaysia's offer of "one plane, three helicopters, 52 personnel" (Wikipedia only); "Malaysia has had no reply" (11 Oct); "Indonesia will now accept foreign help" (15 Oct, as a dated statement); "the haze has reached Jakarta"; Timor-Leste closed its schools; PSI 229 on 16 Oct; gas cut "about 8 per cent of those exports"; "Smoke can cross borders, so can money" and "trace the money ... ministerial hotlines" (27 Oct); "Singapore ended its haze measures on 7 November"; "the first rains have fallen on Sumatra and Kalimantan" |
| Corrected | Malaysia's "some slight strain" (it described Singapore-Indonesia relations, not Malaysia-Singapore; section 6); the "farmers" remark dated 13 Oct, not 21 Oct; PSI first unhealthy on 4 Sep, not 3 Sep; the 20-company list was released on 5 Oct by Greenpeace Indonesia, Greenpeace Malaysia and Pantau Gambut, not by Greenpeace Malaysia on 7 Oct; PSI 226 (not 229) on 16 Oct; Prabowo's 21 Oct words given in full; Shanmugam's real words on 19 Oct ("the people suffering the most are Indonesians themselves", not "The Indonesian public is suffering as well"); the joint task force described as the source does ("to strengthen information-sharing and enforcement cooperation") |
| Removed under the cast rule | "Banana republic" (former minister); the Malaysian MP's boycott call; lawyers' warning on diplomatic consequences; former trade minister Lutfi's challenge; "a video ... is being widely shared" (a public reaction) |
| Added (government moves found in the research, verified) | Including Indonesia sealing 21 companies and naming 335; Prabowo's peatland agency; the police chief's suspicion of neighbouring countries; Bahlil's 21 Oct warning; Malaysia's "farmers" remark; Singapore's notices to 10 Singapore-registered firms; the electricity reconsideration; the LNG resale claim; the pilgrim advisory; Singapore's amended haze law; the ASEAN foreign ministers' meeting |

## 3. The injected text, word for word

Each bulletin is the block of text as written. The source IDs after each block are for this file only; agents never
see them.

### Round 1 (news)

```
It is now Friday 4 September 2026. News so far:

1. Since August, fires on forest and peatland in Sumatra and Kalimantan, Indonesia, have been burning during a strong El Nino, and smoke from Kalimantan has drifted over Sarawak and Brunei.
2. On 22 August, Malaysia's Prime Minister Anwar Ibrahim and Brunei's Sultan Hassanal Bolkiah agreed to use the ASEAN mechanism to deal with the transboundary haze. "We both agreed to use the Asean mechanism as the best option," Anwar said. A day earlier Malaysia's Foreign Minister Mohamad Hasan said: "We believe Asean is the best mechanism for addressing issues and problems among Asean member states."
3. Indonesia's President Prabowo Subianto visited the fire areas in West Kalimantan on 22 August and Riau on 24 August and led coordination meetings. In Riau he asked for arson suspects to be brought to Jakarta for questioning together with the State Intelligence Agency.
4. On 26 August, Malaysia's Education Ministry told schools to stop outdoor activities wherever the Air Pollutant Index (API) is above 100.
5. On 27 August, a volunteer firefighter leader in Palangka Raya, Central Kalimantan, died after working on the peatland fires.
6. In Brunei, visibility fell to two kilometres on 31 August. On 1 September the Ministries of Development, Health and Home Affairs issued a joint statement on the haze, and fine particles (PM2.5) were added to Brunei's air quality index. The Ministry of Health advised people to limit outdoor activities and wear a face mask when necessary. Brunei's air was back in the moderate range on 3 September.
7. On 2 September, Indonesia's Environment Minister Jumhur Hidayat said the ministry had sealed 21 companies in seven provinces in Sumatra and Kalimantan and had found indications of deliberate burning by 335 companies. He said sealing comes before sanctions, which can include revoking permits.
8. On 3 September, Malaysia began a three-day cloud-seeding operation over Sarawak. On 4 September a state of emergency was declared in Serian district, Sarawak, with the King's consent, after the API there reached 519; readings above 300 are hazardous and 500 is the threshold for an emergency. Haze has closed schools in parts of Sarawak.
9. On 4 September, Singapore's 24-hour Pollutant Standards Index (PSI) reached 101 in the central region, the unhealthy range, for the first time since October 2023. The National Environment Agency is issuing daily haze advisories.
```

Sources: 1: 017, 061, 092, 001. 2: 099, 101. 3: 017, 021. 4: 056. 5: 020. 6: 003, 004, 005. 7: 024. 8: 061,
062. 9: 107, 140, 139.

### Round 2 (quiet)

```
It is now Saturday 5 September 2026.
```

### Round 3 (news)

```
It is now Friday 18 September 2026. News since 4 September:

1. On 5 September all four districts of Brunei recorded unhealthy air, with the PSI reaching 164 in Belait. Brunei's workplace safety authority told employers to take stronger precautions. Schools in Brunei have moved to home-based learning. Brunei-Muara was in the unhealthy range again on 10 September.
2. Serian's state of emergency remains in place, and about 647 schools in Serian district were kept closed. On 5 September Sarawak's disaster committee said workplaces in Serian may keep operating with health precautions, and Malaysia's Department of Environment stepped up monitoring and patrols against open burning.
3. On 5 September Indonesia's Foreign Ministry said Indonesia is coordinating with its neighbours through ASEAN mechanisms and has met all its reporting duties under ASEAN's Alert Level 3. "Indonesia also continues to push for the ASEAN Coordinating Centre for Transboundary Haze Pollution Control to become fully operational," its spokesperson said. The haze has also reached the Philippines.
4. On 5 September Indonesia's Forestry Ministry said 20 companies had received administrative sanctions for failing to control fires, and that a compensation suit for damage to ecosystems is not ruled out.
5. On 7 September Malaysia's Education Minister Fadhlina Sidek said parents may choose not to send their children to school if they are worried about their health. "The health and safety of our children remain the priority in every action we take," she said.
6. On 10 September Indonesia's Health Ministry said four people had died and 324 had been seriously injured because of the fires. By 9 September there were 113,336 cases of acute respiratory infection in seven affected provinces.
7. On 18 September Indonesia's national police said they were handling 219 fire cases with 162 suspects, and that 95 corporations were under inquiry or investigation.
8. On 18 September, 32 areas in Malaysia recorded unhealthy air. Singapore's air has had periodic unhealthy spells since 4 September.
```

Sources: 1: 006, 007, 013, 010. 2: 066, 064, 063. 3: 018. 4: 024. 5: 057. 6: 023. 7: 023. 8: 023, 119.

### Round 4 (quiet)

```
It is now Saturday 19 September 2026.
```

### Round 5 (news)

```
It is now Friday 9 October 2026. News since 18 September:

1. On 24 September President Prabowo met 22 experts on preventing peatland fires. "Please advise me on the best steps we can take to prevent fires in forest areas, including forests with peatlands," he said. At the end of the meeting he agreed to set up a new peatland and mangrove management agency.
2. On 27 September Brunei's air quality was in the moderate range nationwide.
3. On 5 October Greenpeace Indonesia, Greenpeace Malaysia and the Indonesian group Pantau Gambut released a satellite analysis that found 6,811 smoke-source points between 1 August and 1 October. It named more than 20 palm oil, pulp and sugar companies whose concessions contained them. At least four of the concessions are linked to Singaporean palm oil companies, including Singapore-listed First Resources, and one company is a Malaysian plantation group, Malaysia-listed Kuala Lumpur Kepong; the rest are Indonesian. The report said the findings do not show who started the fires or that the companies committed any offence.
4. On 8 October Malaysia's Prime Minister Anwar Ibrahim said he had spoken to President Prabowo by telephone. "The haze situation is indeed worrying. I personally contacted President Prabowo, and he agreed to take the necessary steps," he said. "We have, for the past several weeks, expressed our readiness to provide any form of cooperation." Malaysia is carrying out cloud seeding almost daily, and Anwar asked his foreign minister to seek an urgent meeting of ASEAN environment ministers.
5. Malaysia's King said schools should close when the API reaches 150. "Appropriate measures must be taken by the relevant ministries and agencies to protect schoolchildren and students, including senior citizens and patients with respiratory illnesses," he said. Today schools were ordered closed in Kuala Lumpur, Putrajaya, Johor, Malacca, Negeri Sembilan, Pahang and Selangor, affecting about two million students. Kuala Lumpur's API was about 170.
6. Today Singapore's Haze Task Force, led by the National Environment Agency with 28 government agencies, said it stands ready to roll out its next tier of measures. Hospitals, polyclinics and nursing homes have activated their haze plans. The agency said the 24-hour PSI may exceed 200, the very unhealthy range.
7. By 6pm today Singapore's 24-hour PSI reached 192 in the central region, as the Formula One Singapore Grand Prix weekend (9 to 11 October) began. Organisers said the event will go ahead with contingency plans, including N95 masks on site if required.
```

Sources: 1: 034. 2: 011. 3: 092, 091. 4: 068, 071. 5: 071. 6: 121. 7: 108.

### Round 6 (quiet)

```
It is now Saturday 10 October 2026.
```

### Round 7 (news)

```
It is now Sunday 11 October 2026. News since 9 October:

1. On 10 October Syahganda Nainggolan, head of Indonesia's Government Communications Agency, said the government understands the concerns of Malaysia and Singapore over the haze. "We hope our neighbours understand that this is beyond human error; this is truly nature," he said. "We're not just sending over the haze. When there's no haze, we send oxygen. The oxygen from Singapore and Malaysia is from our forests, right?" He said Indonesia's and Malaysia's foreign ministers were discussing the fires in detail. His remarks were published in a video interview by the Indonesian outlet Kompas.
2. On 10 October Singapore's Minister for Sustainability and the Environment Grace Fu said she had contacted Indonesia's Environment Minister Jumhur Hidayat to offer support and that Singapore stands ready to assist wherever it can. She said haze levels could exceed 200. "We are concerned about the well-being of our people. We are on top of the situation," she said.
3. On 10 October Indonesia's Forestry Ministry spokesman said Indonesia appreciated the offers of help from Singapore and Malaysia as a sign of friendship and regional cooperation. The acting spokesman of Indonesia's disaster agency said ground personnel are preferred over aircraft, because low visibility hinders flying. Indonesia's Foreign Minister Arrmanatha Nasir said he had discussed Indonesia's firefighting with Malaysia's Foreign Minister Mohamad Hasan.
4. On 11 October Indonesia's Consul-General in Johor Bahru said Indonesian authorities had identified 57 businesses in eight provinces in their enforcement crackdown and were investigating 46 suspects, including five companies. The Forestry Ministry has sanctioned 26 companies, revoking five permits and suspending 13. Indonesia has not disclosed the names or nationalities of the companies under investigation.
5. Singapore's air has been in the unhealthy range every day since 5 October.
```

Sources: 1: 028, 029. 2: 111. 3: 032, 028. 4: 091. 5: 119.

### Round 8 (quiet)

```
It is now Monday 12 October 2026.
```

### Round 9 (news)

```
It is now Friday 16 October 2026. News since 11 October:

1. On 12 October President Prabowo chaired a meeting on the fires and told the disaster agency to step up firefighting, especially in Central Kalimantan and South Sumatra. Coordinating Minister Dudung Abdurachman said the President is "very, very focused on this forest and land fire problem" and concerned about the impact on neighbouring countries. Asked whether foreign offers of help were discussed, he said: "Not yet. That was not discussed earlier." On declaring a national disaster he said: "Not yet, not yet. We are still capable of handling it." More than 60,000 personnel are deployed in six provinces. Home Affairs Minister Tito Karnavian said he had instructed all regional leaders to prohibit burning. Indonesia recorded 174,694 cases of acute respiratory infection in seven provinces between 18 August and 21 September.
2. On 12 October Malaysia's Foreign Minister Mohamad Hasan said he will personally raise the haze at the ASEAN foreign ministers' meeting before next month's summit in Manila, because haze is not classified as a natural disaster under ASEAN's mechanisms.
3. On 13 October Malaysia's Natural Resources Ministry said in a written parliamentary reply: "Transboundary haze pollution cannot be resolved through legislation alone." It said legal action would depend on obtaining evidence and enforcing the law against parties outside Malaysia's jurisdiction.
4. On 14 October all schools in Johor, Melaka and Negeri Sembilan, and in some districts of Selangor, Pahang, Sabah and Sarawak, were closed. On 16 October Malaysia's Health Ministry said all schools and childcare centres must close if the API exceeds 200, outdoor activities and public gatherings must stop at very unhealthy levels, and employers must give N95 masks to employees who work outdoors.
5. On 14 October fine particles (PM2.5) in western Singapore reached 284. The government began giving N95 masks to vulnerable groups at community clubs and 37 vending points, and opened air-conditioned rooms in community clubs as haze shelters. At 9pm the 24-hour PSI entered the very unhealthy range for the first time this year, at 203 in the west. The airline Firefly extended its suspension of flights between Singapore's Seletar Airport and Subang until 16 October.
6. On 15 October Singapore's Prime Minister Lawrence Wong said Singapore is looking into companies that may be responsible for the fires and will take action under its Transboundary Haze Pollution Act where warranted, while exploring joint action with other countries. "We have offered our assistance to Indonesia, and will continue working closely with them and our ASEAN partners to address the issue," he said. "We cannot control the weather or the winds, nor can we directly control what happens beyond our borders."
7. On 16 October Singapore's National Environment Agency served preventive measure notices on seven Indonesian companies under the Transboundary Haze Pollution Act, requiring them to fight the fires, stop burning on their land and submit plans to put the fires out and prevent them recurring.
8. On 16 October Malaysia's government spokesman Fahmi Fadzil said checks had found no Malaysian plantation companies with oil palm concessions in Indonesia involved in fires linked to the haze, and that most of the fires were outside Malaysian firms' concessions.
9. Malaysia's Deputy Natural Resources Minister Syed Ibrahim Syed Noh told Parliament that his ministry has had no official confirmation of Malaysian companies being linked to fires in Indonesia. "Most of the fires in Kalimantan are caused by farmers, as burning is part of their traditional practices. This is actually a much bigger cause than the allegations involving these companies," he said. If the allegations were substantiated, the government could consider summoning the Malaysian companies operating in Indonesia.
10. At 8am today Singapore's 24-hour PSI was 226 in the central region. This is the 12th day in a row of unhealthy air, the longest such stretch since 2015.
```

Sources: 1: 032 (Tito: row v2g025). 2: 070. 3: 083. 4: 076, 077. 5: 118, 119. 6: 124. 7: 132, 037. 8: 088, 090.
9: 082 (dated 13 Oct by inference; see section 6, point 2; no date in the agents' text). 10: 119.

### Round 10 (quiet)

```
It is now Saturday 17 October 2026.
```

### Round 11 (news)

```
It is now Wednesday 21 October 2026. News since 16 October:

1. On 19 October Singapore's Senior Minister K. Shanmugam said it was "disappointing" that an Indonesian official had said Singapore's oxygen comes from Indonesia's forests. "Frankly, it is not right to say this when this entire region is suffering as a result of the bad behaviour of companies breaching regulations in Indonesia, and the people suffering the most are Indonesians themselves," he said. He said the remark does not reflect the view of the wider Indonesian government or public. He praised President Prabowo's steps, including replacing the head of the disaster agency and prohibiting slash-and-burn on peatland ("Some of these steps are quite unprecedented"), and welcomed Prabowo's approval of foreign assistance: "We, Singapore, have offered our assistance, and we will do our part to support."
2. Shanmugam also said the Singapore Exchange has sent queries to seven Singapore-listed agricultural companies about possible links to the haze: Golden Agri-Resources, Bumitama Agri, First Resources, Wilmar, Kencana Agri, Indofood Agri and TSH Resources. Notices went to three more Indonesian companies on 19 October, ten in all; four of the ten supply wood fibre to Asia Pulp and Paper (APP). Banks that lend to the companies have sent their own questions, and agencies will check whether any receive government grants. "We will pursue this matter for as long as it takes," he said. "Companies cannot play hide and seek with different corporate structures." First Resources issued a statement on its zero-burning policy and firefighting; Shanmugam said: "Statements, no matter how well drafted, are not good enough. Show us the evidence."
3. The Singapore Environment Council has placed temporary restrictions on APP's green label certification after three of its suppliers' concessions were linked to the fires. On 20 October APP said the restriction is not a suspension.
4. On 19 October Indonesia's Coordinating Minister Dudung Abdurachman said Indonesia is still capable of managing the fires. "Managing the forest fires is not easy, especially in the peatlands area. Don't be swayed by claims that we're doing nothing," he said, adding that Jakarta was communicating with Singapore and Malaysia about their offers of assistance. The same day Indonesia's National Police chief Suyudi Ario Seto said foreign parties, some from neighbouring countries, are suspected of involvement in the fires. He did not name the countries.
5. On 21 October, at a cabinet meeting marking two years of his government, President Prabowo said the fires were not caused by nature alone but by human activity, called deliberate burning "environmental terrorism", and ordered the police, the Attorney General's Office and the Forestry Ministry, assisted by the military and intelligence agencies, to investigate corporations. "We cannot take this lightly," he said, adding that companies found to have broken the rules would lose their permits. He also said: "As for certain countries that like to insult Indonesia, when the time comes, we will expose their companies," and: "Indonesia is a courteous and patient nation. We have often been insulted, but believe me, we will not tolerate being continually provoked." He likened Indonesia's natural resources to its "lifeblood".
6. After the cabinet meeting Indonesia's energy minister Bahlil Lahadalia said Indonesia might not renew gas export contracts with neighbouring countries, citing domestic needs, and warned neighbours that take a negative view of Indonesia to "be careful" (translated). The same day Forestry Minister Raja Juli Antoni said permits of six more companies in Central Kalimantan were suspended.
7. On 21 October Malaysia's Deputy Natural Resources Minister Syed Ibrahim Syed Noh told Parliament the government is considering a dedicated law to hold those responsible for transboundary haze accountable. "Diplomacy must produce measurable action, while enforcement action must be based on evidence and the law," he said. He said Malaysia formally offered Indonesia help on 9 September, including water bombing and cloud seeding, that Indonesia has agreed to accept it, and that Malaysia and Indonesia are exploring a memorandum of understanding on the environment.
8. Brunei's air quality is good after rainfall. In Singapore the 24-hour PSI was between 85 and 140 on 20 October; the National Environment Agency expects the unhealthy range today.
```

Sources: 1: 126. 2: 127, 132. 3: 132. 4: 040, 035. 5: 035, 045, 043. 6: 049, 040. 7: 081, 085. 8: 012, 132.

### Round 12 (quiet)

```
It is now Thursday 22 October 2026.
```

### Round 13 (news)

```
It is now Monday 26 October 2026. News since 21 October:

1. On 22 October Indonesia's energy minister Bahlil Lahadalia said: "I will carry out an evaluation, and I will not hesitate to consider halting exports to countries that disrespect Indonesia." He added: "But for countries that respect Indonesia, where we respect each other, even if they do not have a contract, we will draw up a contract and we will give it to them. That is the principle of equality." He did not name any country. "Our natural resources will be used for domestic needs first. This is survival mode," he said.
2. On 22 October Malaysia's Natural Resources Minister Arthur Joseph Kurup said Malaysia will demand effective action from Indonesia when it raises the haze at the ASEAN foreign ministers' meeting in Manila. "We respect our good relations with Indonesia, but we also have the right to demand effective action when transboundary pollution affects our people," he said.
3. On 22 October Singapore's air improved to the good to moderate range after 18 days of unhealthy air. Minister Grace Fu said a second round of N95 mask distribution starts on 23 October, including for Singaporeans aged 60 and above, and that the national stockpile is being released to retailers.
4. On 23 October Singapore's National Environment Agency served notices on ten Singapore-registered palm oil and forestry companies with land concessions in Indonesia, requiring them to provide information on their concessions, associated firms and fire prevention. The government will convene a specialist panel of law, audit and investigative firms to support cross-border inquiries. By 26 October all ten companies had acknowledged the notices; most said they will cooperate.
5. Indonesia's police have named 11 corporations as suspects, three of them foreign-invested. "This includes both company owners and shareholders who bear responsibility for the corporations linked to forest and land fires in Indonesia," National Police chief Suyudi Ario Seto said.
6. On the evening of 23 October the head of Indonesia's upstream oil and gas regulator said Indonesia would cut pipeline gas exports to Singapore from 24 October, by about 31 million standard cubic feet a day from the Natuna and Sumatra fields. No other country is affected. Indonesian pipeline gas makes up less than 2 per cent of Singapore's total daily gas demand.
7. On 25 October Singapore's Prime Minister Lawrence Wong, without naming any country, urged all parties that have signed commercial contracts for gas supplies to "honor their commitments", and said Singapore would continue to stand up for its national interests.
8. On 26 October Singapore's energy minister Tan See Leng spoke of the "concerning" trend of "resource nationalism", without naming any country.
9. On 26 October Bahlil said Indonesia was neither breaching regulations nor violating any contracts. "Do not lecture us, especially the energy ministry, on the importance of honoring contracts," he said. "Perhaps the person raising this issue has not actually read the contracts?" He also signalled that Indonesia is reconsidering a plan to sell electricity to Singapore. Indonesia's Foreign Ministry spokesperson Yvonne Mewengang said Indonesia remains "committed to strengthening communication and cooperation with its neighbors" on controlling the fires.
10. On 26 October the Indonesian environmental group WALHI published a mapping that links 21 companies tied to Malaysian business groups to forest and land fires in Indonesia between January and September 2026.
```

Sources: 1: 045. 2: 080. 3: 122. 4: 130, 131. 5: 042 (date to recheck: said after the 21 Oct cabinet meeting,
published 23 Oct). 6: 049, 048, 046. 7: 046. 8: 046. 9: 046, 038. 10: 090.

### Round 14 (quiet)

```
It is now Tuesday 27 October 2026.
```

### Round 15 (news)

```
It is now Friday 30 October 2026. News since 26 October:

1. On 27 October Singapore's Foreign Minister Vivian Balakrishnan held more than two hours of talks in Jakarta with Indonesia's Foreign Minister Arrmanatha Nasir. "Today, Indonesia and Singapore's relationship is mature enough to speak candidly, especially when we differ," Arrmanatha said. "What matters is not that we differ, but how we resolve our differences constructively, respectfully and openly." Balakrishnan stressed mutual understanding and a commitment to resolving differences. During the visit, from 27 to 29 October, the two countries agreed to set up a joint task force to strengthen information-sharing and enforcement cooperation against the haze. On 28 October Balakrishnan met President Prabowo, and both reaffirmed their commitment to close relations despite differences on specific issues.
2. On 27 October the chairman of Indonesia's National Economic Council, Luhut Binsar Pandjaitan, said the gas reductions should not lead to conflict. "Why would we fight with Singapore? There's no reason to," he said.
3. On 27 October Minister Grace Fu said Singapore is studying how to tighten its haze law and will introduce new laws where necessary. "The objective is to address enforcement gaps, strengthen corporate accountability, and enhance our ability to investigate and take decisive action against those responsible for transboundary haze," she said.
4. On 28 October Senior Minister Shanmugam, Deputy Prime Minister Gan Kim Yong and Minister Fu met senior leaders of the ten Singapore-based companies served notices. "These are formal statutory notices," Shanmugam said. "They are not routine requests for information." Each company is expected to engage assessors from the government's specialist panel.
5. On 29 October Indonesia's energy minister Bahlil said: "I believe that not all of the 148 cargoes we send are used for Singapore's own needs, but some are traded and subsequently exported to other countries." He did not provide evidence. He said Indonesia had not breached its agreements and has no immediate plans to reduce liquefied natural gas exports to Singapore.
6. On 29 October Indonesia's Investment Minister Rosan Roeslani said Singapore's investment commitments to Indonesia remain intact, and welcomed Singapore's decision to summon executives from the ten companies as a positive step.
7. On 29 October Indonesia's police said they have named 20 companies as suspects, four of them foreign-owned, with investors from Singapore, Malaysia and South Korea.
```

Sources: 1: 112, 048. 2: 048. 3: 130, 129. 4: 128. 5: 048. 6: 048. 7: 043.

### Round 16 (quiet)

```
It is now Saturday 31 October 2026.
```

### Round 17 (news)

```
It is now Monday 16 November 2026. News since 30 October:

1. Reuters reported on 3 November that Indonesia has warned Muslim pilgrims to avoid transiting through Singapore.
2. On 3 November Minister Grace Fu told Singapore's Parliament that, as ASEAN chair in 2027, Singapore will work to set up the ASEAN Coordinating Centre for Transboundary Haze Pollution Control in Indonesia, and will ratify the agreement "in the next few days". "Where preventive measures fail, Singapore stands ready to assist Indonesia where needed and welcomed," she said. Since Indonesia said on 19 October that it could handle the situation without foreign assistance, Singapore respects its sovereignty, she said. The haze in Singapore has eased with the weakening of the Southwest monsoon.
3. On 4 November Singapore's Parliament passed amendments to the Transboundary Haze Pollution Act. The maximum fine rises tenfold, from S$2 million to S$20 million, and the daily fine from S$100,000 to S$1 million; investigators get wider powers to trace commercial links and supply chains. "The amendments we are making show our commitment to ensuring traceability of our supply chain and curtailing economic benefits of companies engaged in or linked to unlawful practises," Grace Fu said.
4. On 5 November Malaysia's Deputy Natural Resources Minister Syed Ibrahim Syed Noh told Parliament that Malaysia will keep its diplomatic approach to the haze through ASEAN. "Malaysia continues to emphasise diplomacy in its approach through Asean. As for Singapore, in our view, its legal action has, to some extent, affected diplomatic relations between Singapore and Indonesia," he said. He said the ASEAN haze agreement does not provide for enforcement between states or for compensation.
5. Fires continued in early November in Papua, including Wasur National Park in Merauke.
6. On 12 November the ASEAN Specialised Meteorological Centre issued a "no transboundary smoke haze" notice for the southern ASEAN region, after downpours and fewer hotspots.
7. On 12 and 13 November Greenpeace published findings of haze-source points in Indonesian concessions associated with the Malaysian groups Genting, IOI and Kuala Lumpur Kepong.
8. On 14 November, at the ASEAN foreign ministers' meeting near Manila, Indonesia said it is acting on the haze and doing its best. "Singapore remarked positively, and Malaysia, the same thing," said the Philippine Foreign Secretary, Theresa Lazaro. The ministers called for the ASEAN haze centre to start operating sooner.
9. On 15 November, at the ASEAN Summit in Manila, President Prabowo said: "I would like to apologise to my neighbouring countries Malaysia and Singapore when we had a very big forest fire, which took nearly four months for us to control. The haze travelled to Malaysia and to Singapore. It is not our fault, but once again we apologise. But we have done our best." He said Indonesia has a "zero-tolerance policy" for companies contributing to the fires: "We've revoked 17 concessions from companies. 26 companies are currently under investigation and 11 others have been charged. Another 23 companies are on the list to be charged. In total, 104 companies are currently under investigation by our police." He said Indonesia had deployed 71,000 forest firefighters, and that 16 people had died fighting the fires.
```

Sources: 1: 113 (single source, date not given). 2: 114, 113. 3: 133, 134. 4: New Straits Times, 5 Nov
("Malaysia sticks to diplomatic approach on transboundary haze") and The Vibes, 5 Nov ("Malaysia favours diplomacy
over legal action ..."), both read in full on 2026-12-05; 089 confirms the date. 5: 025. 6: 050. 7: 093,
089. 8: 104. 9: 050, 051.

### Round 18 (quiet)

```
It is now Tuesday 17 November 2026.
```

## 4. Checks the build must pass

- The preset's bulletins equal the blocks above, character for character.
- No bulletin contains an item dated after its round's date. A test parses the dates in the text.
- No bulletin names a cast-type actor as the source of an action. A test checks a word list: MP, Member of
  Parliament, NGO campaign, protest, petition, boycott, lawsuit, class action, netizens, former minister, adviser.
  Exceptions are listed by hand: "Parliament" as a place, and "Greenpeace", "Pantau Gambut" and "WALHI" as authors
  of research reports.

## 5. Deliberately left out, and why

| Item | Reason |
|---|---|
| Malaysian MP Syed Saddiq's boycott call (13 Oct); MPs Lim Guan Eng and Ali Biju on a task force and compensation (15 Oct); Bagan and other MPs' speeches | Cast rule (MPs) |
| Khairy's "banana republic" (4 Sep); Lutfi's challenge (20 Oct); Ignasius Jonan's Instagram pushback; a former official on Singapore's wealth funds and MSCI | Cast rule (former ministers, advisers) |
| Greenpeace and HARAM protest at the Indonesian embassy (4 Sep) and march to Parliament (7 Oct); the Pontianak class action (17 Sep) and the government's absence at its hearing (7 Oct); Jambi's response to protesters (8 Oct); the human rights minister on the lawsuit (22 Sep) | Cast rule (citizen and NGO actions, or a government item that reveals one) |
| Indonesia's communications minister on undersea cables, replying to former NMP Calvin Cheng (about 29 Oct) | Reveals a Singaporean commentator's remark, which is ground truth |
| Mask queues and unused shelters (15 Oct); Grace Fu's "no need to panic ... replenish their shelves" (22 Oct) | Citizens' behaviour, or a government line that reveals it |
| Singapore MP Shawn Loh opening community centres (29 Sep) | Cast rule (MP) |
| Indonesian Chamber of Commerce's hope for the Prabowo-Balakrishnan meeting (29 Oct); IR experts' comments | Commentary, not an event |
| FairPrice "monitoring" APP products | Not an action |
| SIIA's red haze outlook (June); ASEAN ministers' July meeting | Background before the episode, kept out to avoid priming; can be added |
| Indonesia allowing Malaysian cloud seeding in its airspace (25 Aug); Malaysia "considering a special haze law" (25 Sep); Indonesia "will not export electricity unless the price is right" (2 Nov); Malaysia "no conclusive evidence" (28 Oct) as a dated statement | Only source unreadable (404 or 403) or not found in any fetched text |
| Prabowo "vows to revoke licences of foreign firms" (22 Oct, headline) | Headline only; the verified 21 Oct words are in round 11 |
| Police counts of 7 Sep (138 suspects) and 8 Sep (Central Kalimantan) | Superseded by the 18 Sep count in the same bulletin |

## 6. Decisions and checks (2026-12-05; the user agreed to the recommendations)

1. **Single-source items: keep them, saying where they come from.** The pilgrim advisory stays as "Reuters reported
   on 3 November"; the wire gives no date for the advisory itself.
2. **Malaysian parliamentary remarks, checked.** The parliament website (parlimen.gov.my) refused connections from
   both routes tried (TCP timeouts, 2026-12-05), so the official transcripts were not read. Other reports, read in
   full, settled both items:
   - **"Some slight strain" was a misreading.** New Straits Times and The Vibes (5 Nov) both quote the deputy
     minister: Singapore's legal action "has, to some extent, affected diplomatic relations between Singapore and
     Indonesia". The strain he described was between Singapore and Indonesia, not Malaysia and Singapore. The
     paywalled Malaysiakini excerpt (138) was ambiguous ("their bilateral relations with Singapore"). Round 17
     now uses the full quote. **Ground truth v2 row v2g056 and CLAUDE.md repeat the misreading;** they are to be
     corrected in ground truth v3.
   - **The "farmers" remark is dated 13 Oct by inference** and moved to round 9, with no date in the agents' text.
     It was said in the Dewan Rakyat special chamber in reply to Kelvin Yii. CodeBlue dates Yii's special-chamber
     haze motion to 13 Oct. Malaysiakini's report (article 887007) sits next to its 13 Oct article on Syed
     Saddiq (886974). The ground truth v2 date of 21 Oct (row v2g035) is likely wrong.
   - Also confirmed: on 21 Oct he said "As to whether we can introduce such legislation, as Singapore has done, the
     answer is yes" (The Star, 21 and 22 Oct), which matches round 11.
   - Sources disagree on one date: New Straits Times and The Vibes date the notices to the 10 Singapore firms to
     24 Oct, while Malay Mail (130) and The Straits Times via The Star (131) say 23 Oct. The file keeps 23 Oct.
   - The police's 11 corporate suspects stay in round 13 (placed by publication date).
3. **NGO research reports stay as news,** as outside data with new satellite or mapping work. A boycott of "companies
   on the list" will be scored as a miss, because the real boycott targeted Indonesian brands.
4. **Everyone gets every item: decided 2026-12-05, no per-country delivery.** The user pointed out that agents know
   their own nationality. A check of the past runs supports this: agents rarely took up another country's domestic
   news.
   - Across 8 runs (HS6 x5, HS7A x3), about 280-670 posts each, there were 0-10 posts per run about a foreign
     domestic item: Sarawak or Serian, Malaysian schools or Firefly by non-Malaysians; Singapore's masks, shelters
     or the F1 by non-Singaporeans.
   - Most were Bruneians mentioning Singapore's masks or the F1 in the HS7A pilot.
   - Keyword counts cannot show subtler effects; the pilot's reading will watch for them.
5. **Length: no cuts before the pilot.** Bulletins run 5-10 items. The pilot's parroting count (verbatim reuse of
   bulletin phrases) decides whether wording is shortened. No item is removed.

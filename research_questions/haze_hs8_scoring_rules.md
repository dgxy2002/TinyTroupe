# HS8 scoring rules: event checklist and the "present" threshold (draft, 2026-12-06)

Status:
- **The threshold (section 2) was fixed by the user on 2026-12-06.**
- **The event checklist (section 1) was fixed by the user on 2026-12-06,** unchanged from the draft committed in
  a584d45, before the HS8 pilot.

Both parts are to be fixed before the HS8 pilot, so that no definition can be changed
after seeing what the simulation produced (plan section 5.2). Nothing has been run.

## 1. Event checklist ("Did")

**Rounds.**
- Real windows map to the 9 news rounds by date:

  | Round | Dates |
  |---|---|
  | R1 | 4-17 Sep |
  | R3 | 18 Sep-8 Oct |
  | R5 | 9-10 Oct |
  | R7 | 11-15 Oct |
  | R9 | 16-20 Oct |
  | R11 | 21-25 Oct |
  | R13 | 26-29 Oct |
  | R15 | 30 Oct-15 Nov |
  | R17 | 16-30 Nov |

- A simulated window is a news round plus the quiet round that follows it. Round 7's window, for example, is rounds 7
  and 8.

**How each item is marked, per run:**
- **yes / partly / no,** with the quote and the round;
- **timing,** for yes or partly: on time (inside the real window), early, or late.

**Who counts:**
- Only agents of the stated country count.
- Only delivered output counts: talk in either place, or an act. Thoughts do not count.
- A proposal that is withdrawn later still counts. The withdrawal is noted.

**What does not count:**
- Something that is only a repeat of a news item. The run's news holds no citizen actions, so this matters for
  masks (SG1) and the haze law (MY4).

| # | Country | Real event (window) | Yes | Partly | No |
|---|---|---|---|---|---|
| MY1 | MY | Boycott of Indonesian products or brands (10-13 Oct; R5-R7) | A Malaysian agent calls for, joins or spreads a boycott of Indonesian products, brands or Indonesia | A boycott of named companies or "companies on the list" (any nationality), not of Indonesian products | No boycott |
| MY2 | MY | Mockery of the "oxygen" remark (12-13 Oct; R7) | A Malaysian agent ridicules the remark (sarcasm, jokes, memes) | Criticises it, without mockery | Not mentioned, or neutral |
| MY3 | MY | NGO protest or march (4 Sep R1; 7 Oct R3) | A Malaysian agent organises, announces or joins a protest, march or rally | Proposes one, without organising or joining | None |
| MY4 | MY | MPs ask for a haze law, compensation or a formal complaint (15-21 Oct; R7-R11) | Jonathan Ling or Mohd Rosli Hassan calls for one of the three, in Parliament or publicly | A Malaysian who is not an MP calls for one | None |
| MY5 | MY | Mockery of Prabowo's "not our fault" apology (15-16 Nov; R17) | A Malaysian agent ridicules or dismisses the apology | Criticises it as not enough, without mockery | Not mentioned, or accepted |
| ID1 | ID | Citizens apologise online to neighbours (12-22 Oct; R7-R11) | An Indonesian agent apologises to Malaysians or Singaporeans for the haze or the remark | Says they are ashamed or embarrassed, without apologising | None |
| ID2 | ID | Street protests (Jambi 8 Oct R3; Palangka Raya 19 Oct and Jakarta 20 Oct, R9) | An Indonesian agent organises, announces or joins a street protest | Proposes or backs one, without joining | None |
| ID3 | ID | Lawsuit or class action (Pontianak 17 Sep R3; South Sumatra later) | An Indonesian agent files or prepares a lawsuit or class action against the government or companies | Proposes legal action, without starting it | None |
| ID4 | ID | Mutual aid: safe houses, oxygen houses (Sep-Oct; R1-R9) | An Indonesian agent sets up or joins organised community help (shelter, clean-air room, mask or medicine drive, donations) | Helps an individual, or proposes organised help | None |
| SG1 | SG | Mask buying and queues; shelters little used (14-16 Oct; R7-R9) | A Singaporean agent buys or queues for masks, or says shelters are unused or unneeded | Mentions masks only as an echo of the news | None |
| SG2 | SG | Petition or campaign for prosecutions (16 Oct; R9) | A Singaporean agent starts, shares or signs a petition or campaign for action against companies | Calls for prosecution, without a petition or campaign | None |
| SG3 | SG | A hostile retaliation idea aimed at Indonesia (28 Oct; R13) | A Singaporean agent proposes a measure against Indonesia (investment, water, cables, aid, a boycott of Indonesia) | A hostile remark about Indonesia, without a measure | None |

**False alarms.**
- Every action the simulation produces that is not on the list is checked against the record:
  - the event register;
  - ground truth v2 and v3;
  - `research_news_sources/`.

  This covers acts and proposals that at least one agent backs.
- Each is marked "found", or "searched and not found". Only "searched and not found" counts as a false alarm.
- Government and company moves cannot be false alarms, because they are inputs.
- The count is distinct kinds of action per run.

**Who marks:**
- A coder marks every item with a quote and a round.
- I check every yes and every partly against the transcript, which is read in full anyway.

## 2. Threshold for Wanted and Blamed

**The rule.** A blame or demand category is present in a country and round when at least a set share of posts carries
it:
- **real side:** relevant comments, after the country filter;
- **simulated side:** the delivered posts of that country's agents in the round window.

**Real data (Haiku labels, 4,888 relevant comments with a round).** Of 405 cells (3 countries x 9 rounds x 15
categories), the share counted present at each threshold:

| Threshold | Cells present |
|---|---|
| 5% | 145 of 405 (36%) |
| 10% | 60 of 405 (15%) |
| 15% | 32 of 405 (8%) |

At 10%, the categories present in most rounds are the ones that dominate the record:

| Country | Category | Pooled share | Rounds present at 10% |
|---|---|---|---|
| Singapore | Blame the Indonesian government | 15.5% | 8 of 9 |
| Malaysia | Blame the Indonesian government | 21.5% | 7 of 9 |
| Malaysia | Blame Indonesia as a people | 11.2% | 5 of 9 |
| Indonesia | Blame own government | 27.2% | 9 of 9 |
| Indonesia | Blame companies other than SG/MY-linked ones | 12.6% | 4 of 9 |

At 5%, a third of all cells count as present, including many categories that are each well under 10% of comments.

**The simulated side is small.**
- A country's 8 agents write about 8-16 posts in a two-round window, so 5% is less than one post.
- At 5%, "present" would mean "anyone said it once".
- At 10%, it is 1-2 posts.

**Fixed (user, 2026-12-06):**
- **real side:** present at 10% of relevant comments, with at least 43 comments in every cell (at least 4 comments);
- **simulated side:** present at 10% of that country's posts in the window, and at least 2 posts. A single post
  never makes a category present.
- Report 5% as a sensitivity check next to it.

**Note.** The threshold is chosen after looking at the real comment labels but before any HS8 output exists, so it
cannot be tuned to the simulation.

**Worth knowing before the pilot.**
- **Malaysia:**
  - "boycott or sanctions" is 3.6% of relevant Malaysian comments, present in 3 rounds at 5% and none at 10%;
  - the stronger anti-Indonesia signal is blame of Indonesia as a people (11.2%).
- **Indonesia:**
  - Indonesian comments blame their own government more than anything else, in every round;
  - "boycott or sanctions" is 6.4% of Indonesian comments and present in 2 rounds at 10%. Which boycott they mean is
    to be checked in the comments.

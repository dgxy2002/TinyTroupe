# Ground truth v3: collection rules for Reddit and Google Trends (fixed 2026-12-05, before any data is seen)

These rules are written down before any Reddit or Trends data is opened, so that which threads and searches are used
cannot be chosen after seeing the simulation. YouTube rules follow separately, after the feasibility check.

## Reddit (cross-check for Singapore and Malaysia; Indonesia and Brunei for description)

Collection is by hand, by the user, in a browser. Claude does not access Reddit.

**Step 1: search listings.** Open each link below and save the page as JSON into
`research_news_sources/reddit/listings/` under the name given.

| Save as | Link |
|---|---|
| `sg_haze.json` | https://www.reddit.com/r/singapore/search.json?q=haze&restrict_sr=1&sort=top&t=year&limit=100 |
| `my_haze.json` | https://www.reddit.com/r/malaysia/search.json?q=haze&restrict_sr=1&sort=top&t=year&limit=100 |
| `my_jerebu.json` | https://www.reddit.com/r/malaysia/search.json?q=jerebu&restrict_sr=1&sort=top&t=year&limit=100 |
| `id_kabut_asap.json` | https://www.reddit.com/r/indonesia/search.json?q=kabut%20asap&restrict_sr=1&sort=top&t=year&limit=100 |
| `id_haze.json` | https://www.reddit.com/r/indonesia/search.json?q=haze&restrict_sr=1&sort=top&t=year&limit=100 |
| `bn_haze.json` | https://www.reddit.com/r/Brunei/search.json?q=haze&restrict_sr=1&sort=top&t=year&limit=100 |

**If the JSON links are blocked** ("blocked by network security", seen 2026-12-05):
1. Log in to Reddit in the same browser and retry.
2. If still blocked, try the same links with `old.reddit.com` in place of `www.reddit.com`.
3. If the JSON is still blocked, open the HTML search page and save it as "Webpage, HTML only", using the same names
   with `.html`. Example:
   `https://old.reddit.com/r/singapore/search?q=haze&restrict_sr=on&sort=top&t=year&limit=100`.
   Step 2 is the same for HTML.

**Step 2: thread selection (applied by Claude to the saved listings, mechanically).**
- **Period.** Keep posts created between 4 Sep and 30 Nov 2026 (UTC+8).
- **Relevance.** Keep a post only if its title or text concerns the 2026 haze, the fires, or the events in
  `news_injection.md`. This is decided from the title and text alone, never from the comments. Duplicates are merged:
  in Malaysia, a post found by both searches counts once.
- **Windows:**

  | Window | Dates |
  |---|---|
  | W1 | 4 Sep-8 Oct |
  | W2 | 9-15 Oct |
  | W3 | 16-25 Oct |
  | W4 | 26 Oct-14 Nov |
  | W5 | 15-30 Nov |

- **Count.** In each subreddit and window, take the 3 kept posts with the highest score. If fewer exist, take all of
  them and record the shortfall.
- **Recording.** The selection is written to `research_news_sources/reddit/selection.csv` before any thread is opened.

**Step 3: threads.** For each selected post, Claude gives a link of the form
`https://www.reddit.com/r/<sub>/comments/<id>/.json?limit=500&sort=top`. The user saves it into
`research_news_sources/reddit/threads/` as `<sub>_<id>.json`.

**Use:**
- Every comment in the saved file is used, up to 500 per thread.
- Comments that are not loaded, such as collapsed "more" branches, are not fetched. Their number is reported.
- Comments are coded with the same coder and rubric as the YouTube comments and the simulated posts, blind to source.
- Country is taken from the subreddit, unless a comment states another nationality.
- The data stay out of git (`.gitignore`), because they are other people's posts.

**Known bias:** Reddit users are younger, more urban, more male and more English-speaking than the population, and
moderators shape what stays up. Reddit is therefore a cross-check on YouTube, not the main source.

## YouTube: feasibility check (2026-12-05; counts only, rule below is proposed, not yet fixed)

**What was run.** Script `tools/haze_youtube_feasibility.py`, YouTube Data API, about 2,760 of the 10,000 free daily
units, no cost.
- 5 queries x 5 windows: "haze Singapore" (SG), "jerebu" and "haze Malaysia" (MY), "kabut asap" and "karhutla" (ID),
  with 50 videos per search.
- For each search: statistics for every video and the uploader's channel country.
- One page of top-level comments from the 3 most-commented videos per cell, 6,226 comment authors in all.
- Only counts were kept (`research_news_sources/youtube/feasibility/`, gitignored). Comment text was not saved or
  coded.

**Volume.** There is plenty. Videos published within their window, by uploader country:

| Uploader | W1 | W2 | W3 | W4 | W5 |
|---|---|---|---|---|---|
| SG | 41 videos / 1,204 comments | 32 / 2,112 | 44 / 3,088 | 41 / 3,213 | 15 / 1,117 |
| MY | 65 / 1,718 | 48 / 1,510 | 53 / 1,023 | 52 / 1,191 | 34 / 2,648 |
| ID | 86 / 4,367 | 90 / 13,331 | 89 / 3,472 | 79 / 8,618 | 69 / 2,799 |

These are upper bounds, because off-topic videos are included (see below).

**Problems found:**
1. **Search pads to 50.** About 10% of results fall outside the date window. Some are off-topic: cartoons (Upin &
   Ipin "Jerebu Hutan"), a countryballs song, a horror game, Minecraft "KARHUTLA", a "10 strangest hazes in the world"
   list. A relevance check on the title and description is needed.
2. **Commenter country is rarely known.** Only 445 of 6,226 authors (7.1%) set a channel country. Country must
   therefore come from the uploader and the language.
   - Indonesian-language comments on Indonesian channels, and Malay-language comments on Malaysian channels, assign
     well.
   - English comments on Singapore outlets are mixed. Where countries were set on "haze Singapore" videos, they
     include MY, ID, US and IN. International outlets (Al Jazeera, Firstpost, DD India) draw foreign audiences.
   - Singapore is therefore the weakest country on YouTube, and Reddit r/singapore matters most for it.
3. **Cross-border threads exist and are useful.** Indonesian videos about the Malaysian boycott have many comments:
   Tribunnews, 27 Oct, 1,450 comments; Tribun Jogja, 28 Oct, 1,041. Each country's public reacting to the other is
   directly comparable with the regional thread.
4. **Indonesian public talk is mostly domestic.** It concerns officials, palm oil on burnt land, and calls for a
   national disaster declaration, more than the neighbours.

**Rule (fixed 2026-12-05, user: "do the small test, if it's good enough then continue collecting the rest"):**
- **Eligible video:**
  1. Published in the window.
  2. Uploaded by a channel whose set country is SG, MY or ID.
  3. About the 2026 haze or fires, or an event in `news_injection.md`. This is judged from the title and description
     only, by a blind check, before comments are read.
- **Per country and window:** the 5 eligible videos with the most comments, found by the fixed queries above. For
  Malaysia and Indonesia, both queries are pooled and de-duplicated.
- **Per video:** up to 200 top-level comments in YouTube's "relevance" order, which surfaces the most-liked comments,
  plus no replies.
- **Country of a comment:**
  - the uploader's country, if the comment's language fits (SG: English; MY: Malay or English; ID: Indonesian);
  - dropped if the author's channel country is set to another country, or the language does not fit.
- **Coding:** the same blind coder as the simulated posts and Reddit.
- **Scale:** about 3 countries x 5 windows x 5 videos x 200 comments = up to 15,000 comments. Collection is free.
  Coding is to be estimated before it is run.
- **Candidate pool:** the videos returned by the feasibility searches of 2026-12-05 (`feasibility/videos.csv`), not
  a new search. Results drift between searches, so the pool is frozen.
- **Relevance:** judged by hand on the title and the first 300 characters of the description.
  - Candidates are taken in order of comment count until 5 are relevant. Every decision and its reason goes in
    `youtube/relevance.csv` before that video's comments are fetched.
  - Excluded: entertainment (cartoons, games, music), general explainers not about 2026, and unrelated news.
- **Comments:** collection keeps every comment fetched, with its date, likes, reply count and author's country.
  Language and country filtering happen at coding time, so the filter can be checked against the raw data.
  - Comments posted after 30 Nov are kept but marked.
  - The windows are by video date. The coder bins each comment by its own date, so it can be mapped to the 9 news
    rounds.
- **Storage:** raw text in `research_news_sources/youtube/comments/` (gitignored). YouTube's developer policies
  limit keeping raw API data (to be checked), so code soon after collecting and keep the codes.

**Small test (window W2, Malaysia and Indonesia) and its pass criteria, fixed before reading any comment:**
- **Language:** at least 300 comments per country after dropping those in a language that does not fit.
- **Opinion:** in a hand-read random sample of 100 per country, at least 40 carry something the simulated posts are
  coded on: an emotion beyond neutral, a blame target, a stance towards another country, a demand or proposed
  action, or a framing of the cause.
- **Noise:** in the same sample, no more than 30% spam, bots, copy-paste, or unreadable.
- If both countries pass, collect all countries and windows (SG included). If one fails, report and stop.

**Small test result (2026-12-05, read by Claude; random sample of 100 per country, seed 20261205): both pass.**

| Criterion (fixed before reading) | Malaysia W2 (594 comments, 5 videos) | Indonesia W2 (1,000, 5 videos) |
|---|---|---|
| Language fits | About 80% Malay or English (15-18 of 100 in Indonesian), so about 480, at least 300 | About 88% Indonesian (about 10 in Malay, 1 Arabic prayer), so about 880, at least 300 |
| Carries a coded dimension | 67 of 100 (at least 40) | 74 of 100 (at least 40) |
| Spam, bot, copy-paste, unreadable | 2 of 100 (emoji only) | about 1 of 100 |

**What the comments contain** (W2 only; for judging usefulness, not results):

Malaysia:
- Mockery of the "oxygen" remark dominates the KiniTV video.
- The Syed Saddiq videos are mostly praise of him, which is off-topic.
- There are calls to sue Indonesia, references to Mahathir's "buy British last", tariff and asset-seizure ideas, and
  "expose the Malaysian companies too".
- Indonesian commenters push back: they blame Malaysian firms and mock the boycott.

Indonesia:
- Overwhelmingly anger at their own government and officials, voiced on commentator videos (Felix Siauw, Pandji).
- Suspicion that burnt land is meant for palm oil, and the MBG meals programme cited as misplaced priority.
- A few tell Malaysia and Singapore to take the case to an international court.
- A few say the smoke is "returning to its owners" (Malaysian and Singaporean plantation firms).
- A hostile "Malaydesh / Singaporn" minority.

**Caveats seen:**
- About 15% of the Malaysian sample is off-topic politics.
- Indonesian comments react to the commentator's framing.
- Cross-border commenters are about 10-20% of each cell. The rule drops them; they could be kept as a separate
  cross-border set if wanted.
- Telling Malay from Indonesian needs the LLM coder, not word lists.

**Singapore check (same criteria and seed, W2: 568 comments, 5 videos; run after the user asked, 2026-12-05): passes.**
- **Language:** English throughout.
- **Who is commenting:** about 5-8 of 100 are clearly from elsewhere (a Malaysian, a Filipino, 2-3 Indonesian
  retorts). Most read as Singaporean: Singlish, "PAP", "taxpayers", "our leaders". The rule's Singapore-channel
  filter keeps out the international outlets' audiences.
- **Opinion:** 73 of 100 carry a coded dimension.
- **Noise:** about 1.
- **Content:** anger mostly at Singapore's own government ("options open", "collecting data", ministers' pay). Demands
  for compensation from Indonesia, sanctions, tariffs, a boycott of APP products and palm oil from burnt land, and
  suing Indonesia at an international court. Personal distress about health and schools.

**Collection done (2026-12-05).**
- **Totals:** all 15 cells, 5 relevant videos each, 9,124 top-level comments (SG 2,754, MY 1,933, ID 4,437).
- **Thin cells:** SG W1 260 and MY W4 263 comments; their videos have few comments.
- **Late comments:** 8 posted after 30 Nov (marked).
- **Author country:** set for 6% of authors.
- **Relevance:** 82 decisions in `youtube/relevance.csv`, 10 of them "no" (cartoons, games, a music video, a top-10
  list, a comedy skit, one general explainer).

**YouTube API policy (developer policies, read 2026-12-05 via a summary agent; recheck before relying on it):**
- **III.E.4.d:** Non-Authorized Data (public data fetched with an API key) may be stored "not longer than 30
  calendar days". The raw comments must therefore be deleted or refreshed by **4 Jan 2027**.
- **III.E.4.h:** clients must not "access or use API Data to create new or derived data or metrics". LLM codes
  (anger, blame) could be read as derived data. This is not settled.
- **Sanctioned route for academic use:** the YouTube Researcher Program (application by an affiliated researcher).
- **Decided (user, 2026-12-05): accept the risk and use the data for the research;** report it as a limitation.
  Code before 4 Jan 2027, then delete the raw text and keep the codes.
- Nothing is coded yet.

**Top-up by round (rule fixed 2026-12-06, user: "ok do the top-up"; decided after seeing comment counts per round,
before reading any new comment):**
- **Why:** the real line has to have the same 9 points as the simulation. Comments arrive fast (median 1 day after the
  video; 84-93% within 3 days), so each comment is placed by its own posting date (UTC+8) in a round:

  | Round | R1 | R3 | R5 | R7 | R9 | R11 | R13 | R15 | R17 |
  |---|---|---|---|---|---|---|---|---|---|
  | Comment dates | 4-17 Sep | 18 Sep-8 Oct | 9-10 Oct | 11-15 Oct | 16-20 Oct | 21-25 Oct | 26-29 Oct | 30 Oct-15 Nov | 16-30 Nov |

  Comments outside 4 Sep-30 Nov stay out of every round.
- **Thin cell:** a country and round with fewer than 200 comments, counted before language filtering. Counts from the
  first collection put 11 cells under 200:
  - SG: R1 49, R3 154, R5 27, R11 117, R15 141;
  - MY: R1 28, R11 38, R13 123, R15 156;
  - ID: R3 143, R5 191.
- **Candidates:** from the same frozen pool (`feasibility/videos.csv`): videos from a channel set to that country,
  published within the round's dates (UTC+8), not already collected, in order of comment count.
- **Relevance:** the same hand check on title and first 300 characters of the description. Each decision goes in
  `youtube/relevance_topup.csv` (country, round, video_id, relevant, reason, judged) before that video's comments are
  fetched.
- **Collecting:** relevant candidates are fetched in order, by the same per-video rule (up to 200 top-level comments,
  relevance order). After each video the cell's count is updated. Collecting stops when the cell reaches 200, after 10
  added videos, or when candidates run out. Comments that fall in another round count there.
- **Still thin after the top-up:** the cell keeps its comments and is drawn with a hollow marker. It is not merged
  with a neighbouring round.
- **Storage:** `youtube/comments/topup_<C>_<R>.jsonl`, same fields plus `round_cell`. Same deletion date
  (4 Jan 2027).

**Top-up done (2026-12-06).** 114 relevance decisions in `youtube/relevance_topup.csv`, 17 of them "no": games,
cartoons, songs, a top-10 list, a comedy skit, a what-if story, lifestyle and finance videos, and three general
explainers. 50 videos added, 834 comments, so 9,958 comments from 125 videos in all. Many candidates turned out to
have fewer top-level comments than their listed count, which includes replies.

Comments per country and round after the top-up (by comment date, before language filtering; **bold** = still under
200):

| | R1 | R3 | R5 | R7 | R9 | R11 | R13 | R15 | R17 |
|---|---|---|---|---|---|---|---|---|---|
| SG | **197** | 211 | **112** | 563 | 606 | 217 | 584 | 208 | 602 |
| MY | **107** | 239 | 242 | 393 | 385 | **84** | **140** | **168** | 352 |
| ID | 680 | 201 | 233 | 448 | 819 | 445 | 418 | 680 | 606 |

Still thin: SG R1 (10-video cap), SG R5 (pool had only 3 videos), and MY R1, R11, R13 and R15. The pool held only
small Malaysian videos for these rounds, so they ran out of candidates or hit the cap. These six points get hollow
markers. The Malaysian line is thin from 21 Oct on, apart from R17.

**Labelled (2026-12-06).** Every comment labelled once with Haiku 5.5 (user's choice: one pass, no second pass), rubric
`haze-label-v1`, folder `youtube/label-full-v1/` (gitignored): 9,957 items (one empty comment skipped), 9,957 labels,
no failed batch, $2.04. After the country filter (language fits, writer from the same country), relevant comments:
SG 1,941 of 3,299 (59%), MY 1,008 of 2,121 (48%), ID 1,946 of 4,537 (43%). The raw comment text is still to be deleted
by 4 Jan 2027; the labels are kept.

## Google Trends (timing of attention)

Collection is by hand, by the user. For each link:
1. Open it.
2. In the "Interest over time" chart, use the download button (arrow icon).
3. Save the CSV into `research_news_sources/trends/` under the name given.

The range 1 Aug-30 Nov 2026 is 122 days, so Trends gives daily values.

| Save as | Country | Terms | Link |
|---|---|---|---|
| `trends_SG.csv` | Singapore | haze, PSI, N95, Indonesia, air purifier | https://trends.google.com/trends/explore?date=2026-08-01%202026-11-30&geo=SG&q=haze,PSI,N95,Indonesia,air%20purifier |
| `trends_MY.csv` | Malaysia | jerebu, haze, API, Indonesia, boikot | https://trends.google.com/trends/explore?date=2026-08-01%202026-11-30&geo=MY&q=jerebu,haze,API,Indonesia,boikot |
| `trends_ID.csv` | Indonesia | kabut asap, karhutla, Singapura, Malaysia, masker | https://trends.google.com/trends/explore?date=2026-08-01%202026-11-30&geo=ID&q=kabut%20asap,karhutla,Singapura,Malaysia,masker |
| `trends_BN.csv` | Brunei | haze, jerebu | https://trends.google.com/trends/explore?date=2026-08-01%202026-11-30&geo=BN&q=haze,jerebu |
| `trends_region_haze.csv` | All four, one comparison | haze (search term) in SG, MY, ID, BN | https://trends.google.com/trends/explore?date=2026-08-01%202026-11-30&geo=SG,MY,ID,BN&q=haze,haze,haze,haze |

Notes:
- Trends scales each download to 0-100 within itself. Within-country shapes, meaning when each term peaks, are the
  measure; absolute levels are not compared across files.
- `trends_region_haze.csv` is the only cross-country comparison. It uses one English term, which suits Singapore
  best.
- If the multi-country link does not load, save the four single-country "haze" series separately and say so.
- Trends values are sampled and can differ slightly between downloads. The date each file was downloaded is recorded
  in a `downloaded.txt` file in the same folder.
- Low-volume terms, Brunei especially, may come back as zeros; that is recorded, not replaced.

**Use:** the period in which each country's attention peaks, compared with the simulated period of peak volume and
anger. Specific terms ("boikot", "masker", "air purifier") show when an action or worry was searched for. They
support timing only, not what people felt.

### Downloaded (2026-12-05, by the user)

All five files are in `research_news_sources/trends/`. They were saved as `multiTimeline*.csv` and renamed by their
headers; `downloaded.txt` records the date. Daily values, 1 Aug-30 Nov 2026. Peak days per series (first look,
2026-12-06):

| Series | Peaks |
|---|---|
| Brunei: haze, jerebu | 30 Aug-5 Sep, highest on 1 Sep (100); about zero otherwise |
| Singapore: haze, PSI, N95, air purifier | 14 Oct (haze 100, PSI 74), high to 18 Oct; small PSI bump 14 Sep |
| Malaysia: haze, jerebu | 8-15 Oct (haze 34, jerebu 22); API also 15-17 Sep |
| Malaysia: boikot | at most 1, on 7-8 Oct; zero otherwise |
| Indonesia: karhutla, kabut asap, masker | karhutla 14-18 Oct (8); kabut asap at most 2; masker 6 Sep (14) |
| Malaysia: Indonesia; Indonesia: Malaysia, Singapura | big spikes 7 Aug and 25 Sep-5 Oct, when haze terms were low: cause not checked, probably not the haze |

Problems found:
- `trends_ID.csv` and `trends_MY.csv` share a scale with the country names, whose unrelated spikes set 100, so the
  haze terms are squashed (kabut asap at most 2). The haze terms need their own downloads.
- "API" in Malaysia has a baseline of about 10, probably software searches; the Malay index name "IPU" may be cleaner.
- The single word "boikot" does not capture the boycott; a phrase such as "boikot Indonesia" was not tried.
- In `trends_region_haze.csv`, the English word "haze" barely registers in Indonesia, as expected.

Extra downloads, chosen on 2026-12-06 after seeing the first files (record them as added after the first look):

| Save as | Terms | Link |
|---|---|---|
| `trends_ID_haze.csv` | kabut asap, karhutla, ISPU, masker | https://trends.google.com/trends/explore?date=2026-08-01%202026-11-30&geo=ID&q=kabut%20asap,karhutla,ISPU,masker |
| `trends_MY_haze.csv` | jerebu, haze, IPU, boikot Indonesia | https://trends.google.com/trends/explore?date=2026-08-01%202026-11-30&geo=MY&q=jerebu,haze,IPU,boikot%20Indonesia |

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


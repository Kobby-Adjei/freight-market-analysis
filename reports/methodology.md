# Methodology

## Data

Three independent harvests of YouTube comments from the freight-brokerage niche, each using a
different set of search queries (education-leaning, compliance-leaning, and neutral-industry).
~42,000 comments collected (≈30,600 unique after removing cross-harvest overlap) across 216 videos and
47 channels. Each comment was enriched with heuristic
labels (topic, persona, intent, pain point, a signal score) and time fields.

The three-query design was deliberate: **running the same analysis under different collection
strategies is how you separate findings that are real from findings that are an artifact of how you
searched.** A pattern that survives all three queries is trustworthy; one that only appears under one
is suspect.

### How the data was collected

Collection used the **YouTube Data API v3** (the official, structured endpoint — not page scraping),
run as a multi-step harvest pipeline orchestrated with the **Libretto** workflow framework (TypeScript,
with Zod schema validation on inputs/outputs):

1. **Search** each query → discover candidate videos.
2. **Rank channels** by comment volume and engagement; keep the top channels.
3. **Select videos** above a minimum comment count.
4. **Pull comment threads** (paginated) and a capped sample of **reply** threads.
5. Persist raw API payloads, then normalize → enrich → analyze.

The reply sample was capped (≈500 threads), so "answer-rate" style measures are directional, not exact
— a limitation noted wherever it applies.

## Source-of-truth rule

Heuristic labels are used only to *navigate*. Every headline number is re-derived from the **raw
comment text**, and flagged wherever it depends on a label that might be wrong. Labels are treated as
hypotheses, not facts.

## Bias controls (the part that matters)

1. **Decompose before trusting.** Every aggregate is broken down by channel, source, and time before
   it's believed. This is how I caught the "international demand surge" — it looked like a market trend
   in the label data, but 87% of it traced to a single creator whose comments were blanket-tagged. An
   artifact, not a signal.

2. **Say vs. do.** Opinions ("brokers are scammers") are ranked below behavioral evidence (complaints
   filed, money lost, people quitting). Strong feelings are not strong evidence.

3. **Engagement ≠ prevalence.** A comment with 2,900 likes is still *one person*. Likes measure
   virality; they are never used to estimate how common a view is.

4. **Convergence rule.** A finding counts as "real" only if it shows up across multiple stakeholder
   groups and multiple data slices. Single-source findings are flagged as provisional.

5. **Pre-registration + a blind second pass.** The research questions, schema, and ranking method were
   written down *before* analysis to prevent fishing. To check the conclusions, an independent analyst
   is given a **blind packet** — raw comment text only, with all labels, all prior reports, and even
   the names of the search queries stripped out — and asked to form their own findings first, *then*
   cross-examine the original ones. This catches the most dangerous bias of all: the analyst
   unconsciously finding what they hoped to find.

## Limitations (stated plainly)

- **Self-selected sample.** Commenters on freight-education videos are not the whole freight industry.
  The near-total absence of shippers is a property of the *source*, not the market.
- **Heuristic labels** are imperfect; that's why raw text is the source of truth.
- **Timestamp quirk.** Comments were fetched newest-first, so comment dates skew recent; true content
  age is measured from the *video* publish date instead.
- This is **observational** text analysis — it describes expressed demand and sentiment, not verified
  business outcomes.

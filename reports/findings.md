# Findings

Full study: ~42,000 comments collected across three harvests (≈30,600 unique after dedup). Numbers below are from the complete dataset;
the shipped 500-row sample reproduces the same patterns at small scale.

## 1. Audience: a career-entry market, not a buyer's market

The people in these comment sections are aspiring brokers, truckers wanting to transition, and
dispatchers — not the customers (shippers) who actually buy freight services.

- Dominant personas: student/training-seeker and carrier/owner-operator.
- **Shippers numbered exactly 4 in every one of the three harvests.** Changing the search queries did
  not change this — it's a structural blind spot of YouTube as a source. *If you wanted to study
  buy-side demand, this is the wrong place to look* — itself a useful finding.

![personas](../figures/personas.png)

## 2. A stable 6-question demand spine

The same six topics rank at the top **regardless of which query set produced the data**, which is
strong evidence they're real and query-independent:

1. Load boards / tools / software
2. Pricing, margins, rate negotiation
3. Training / mentorship
4. Authority / licensing / bonds (MC/DOT/FMCSA)
5. Agent-vs-broker / working under a company
6. Factoring / getting paid / cash flow

![intents](../figures/intents.png)

## 3. The loudest sentiment is anti-broker

"Cut out the middleman" / disintermediation / distrust language is a small share of comments (~2%)
but a large share of all *likes* (~9–15%). Under neutral queries it sharpened from "is this a scam"
into "why does the broker role exist at all." The most-liked *freight-related* comment in the corpus
(≈2,900 likes) was a one-line complaint about a broker. (The single highest-liked comment overall was
off-topic sales content that one query strategy accidentally pulled in — itself a contamination finding,
see §4.) The emotional center of this niche is distrust of the broker role.

## 4. The fake trend I caught

The heuristic labels showed `remote/international` demand *surging* — the biggest "trend" in the
label data. Decomposing by channel showed **87% of those comments came from one creator** whose entire
comment section had been blanket-tagged, and whose "recent" comments were one-word quiz answers. The
surge evaporated on inspection.

**Lesson:** the most confident-looking number in a dataset can be an artifact of collection or
labeling. Decomposing by source before trusting an aggregate is what separates analysis from
storytelling.

## 5. Volume is rising

Comment volume in the niche has grown sharply year over year, indicating an expanding (if noisy)
audience — though some of the apparent recency is a fetch-order artifact, corrected by using video
publish dates.

![volume](../figures/volume_over_time.png)

## So what

For anyone serving this market: lead with **trust and transparency** (the role's legitimacy is under
attack), build around the **six durable questions**, and **don't expect to find shippers here.** The
biggest opportunities and the biggest blind spot both come straight out of the data.

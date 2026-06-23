# Freight Brokerage Market — Comment Analysis

A from-scratch data analysis of **~42,000 collected YouTube comments (≈30,600 unique** after removing
cross-harvest overlap) across three harvests of the freight-
brokerage niche: who's actually in this market, what they struggle with, and — the part most analyses
skip — **how to tell a real signal from an artifact of how the data was collected.**

> This repo ships a runnable **500-comment anonymized sample** and the full analysis code. The
> headline numbers below come from the complete ~42k-comment study.

![pain points](figures/pain_points.png)

## TL;DR findings

- **It's a career-entry market, not a buyer's market.** The audience is overwhelmingly aspiring
  brokers, truckers looking to transition, and dispatchers. Across all three harvests, *actual
  shippers (the buy-side) numbered exactly 4 each* — a structural blind spot of the data source.
- **A stable 6-question demand spine** appears regardless of search strategy: load-board/tools,
  pricing/margins, training, authority/licensing, agent-vs-broker, and factoring/cash-flow.
- **The most viral sentiment is anti-broker.** "Cut out the middleman" / disintermediation language
  is ~2% of comments but ~9–15% of *all likes* — the loudest energy in the niche is distrust of the
  broker role itself.
- **I caught a fake trend.** The labels showed an "international demand surge"; decomposing by channel
  revealed **87% of it came from a single creator** whose comments were blanket-tagged. It was an
  artifact, not a market shift. (See *Methodology → bias controls*.)

## Why this project is different

Most portfolio analyses run pandas on a clean Kaggle CSV. This one:

1. **Sourced its own real-world data** — collected via the **YouTube Data API v3**, orchestrated as a
   multi-step harvest pipeline (search → rank channels → select videos → pull comment threads → pull
   replies) using the **Libretto** workflow framework.
2. **Treated the data as guilty until proven innocent** — every aggregate is decomposed by source
   before it's trusted, opinions are separated from behavioral evidence, and engagement (likes) is
   never mistreated as prevalence.
3. **Used a pre-registered, bias-controlled design** — including a *blind second-pass* protocol where
   an independent analyst sees only raw text (no labels, no prior conclusions) to check the findings.
   See [`reports/methodology.md`](reports/methodology.md).

## Run it

```bash
pip install -r requirements.txt
python3 scripts/analyze.py      # prints stats, writes charts to figures/
```

Or open [`notebooks/freight_analysis.ipynb`](notebooks/freight_analysis.ipynb).

## Repo map

| Path | What |
|---|---|
| `data/sample_comments.csv` | 500 anonymized comments (runnable sample) |
| `data/README.md` | data provenance + ethics / anonymization notes |
| `scripts/analyze.py` | the analysis → charts |
| `scripts/make_sample.py` | how the anonymized sample was produced |
| `notebooks/freight_analysis.ipynb` | charts notebook |
| `reports/findings.md` | full findings write-up |
| `reports/methodology.md` | method + the bias controls (the interesting part) |
| `figures/` | generated charts |

## Stack
Python · pandas · matplotlib · regex / lightweight text mining · YouTube Data API v3 · Libretto
(TypeScript) workflow orchestration for the collection pipeline.

## Ethics
Data was collected through the **official YouTube Data API** (not scraping). Comments are public, but
this repo still does **not** republish commenter identities — display names and channel IDs are dropped
and replaced with salted hashes. The API key lives in an untracked `.env`; no keys or private data are
in the repo. See [`data/README.md`](data/README.md).

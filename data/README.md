# Data

## `sample_comments.csv` — 500 anonymized comments

A random, seeded sample (seed=7) drawn from one of the three harvests, shipped so the analysis runs
end-to-end without any private data. The full study used ~42,000 collected comments (≈30,600 unique).

### Columns

| Column | Meaning |
|---|---|
| `author_hash` | salted, truncated hash of the commenter — **identity is not published** |
| `channel` | the YouTube channel the comment was posted on (public creator) |
| `video_title` | the video |
| `kind` | `topLevel` or `reply` |
| `like_count` | likes (engagement, not prevalence) |
| `published_at` | comment date (skews recent — fetched newest-first) |
| `video_published_at` | video date (use for true content age) |
| `topic`, `personas`, `intents`, `pain_points` | heuristic labels (pipe-separated); navigation only |
| `signal_score` | heuristic comment-quality score |
| `has_question` | whether the comment contains a question |
| `text` | the raw comment text — the source of truth |

## Ethics & privacy

- Comments were **publicly posted** on YouTube. The text is public.
- This repo does **not** republish *who* said what: display names and channel IDs are removed and
  replaced with salted hashes (so duplicate-author analysis still works without exposing identity).
- No API keys, credentials, or private datasets are included.
- The full raw corpus is intentionally **not** published — republishing tens of thousands of
  identifiable personal comments would be poor practice regardless of their public status.

## Reproducing the sample

`scripts/make_sample.py` documents exactly how this file was produced from the private source. It runs
only if you have that source; the committed CSV is its output.

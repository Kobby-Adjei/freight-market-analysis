"""
Build the anonymized public sample (500 rows) from the private enriched dataset.

This script documents provenance and HOW the public sample was produced. It will only run if you
have the private source data; the committed repo ships only its output (data/sample_comments.csv).

Privacy: commenter identity (display name, channel id) is NOT published. It is replaced with a
salted, truncated hash purely so duplicate-author analysis remains possible. Comment TEXT is public
(it was posted publicly on YouTube), but we do not republish who said it.
"""
import json, hashlib, csv, random, os

# Private source (not in repo). One representative harvest.
SRC = "/Users/kobby/libretto-browser-automation/data/youtube-freight-comments/2026-06-23T18-49-57-165Z/derived/comments_enriched.jsonl"
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "sample_comments.csv")
SEED, N, SALT = 7, 500, "portfolio-sample-v1"

def author_hash(d):
    raw = (d.get("authorChannelId") or d.get("authorDisplayName") or "") + SALT
    return "author_" + hashlib.sha1(raw.encode()).hexdigest()[:10]

rows = [json.loads(l) for l in open(SRC)]
rng = random.Random(SEED)
pick = rng.sample(rows, min(N, len(rows)))

cols = ["author_hash","channel","video_title","kind","like_count","published_at",
        "video_published_at","topic","personas","intents","pain_points","signal_score",
        "has_question","text"]

with open(OUT, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(cols)
    for d in pick:
        w.writerow([
            author_hash(d),
            d.get("channelTitle"),
            d.get("videoTitle"),
            d.get("kind"),
            d.get("likeCount"),
            d.get("publishedAt"),
            d.get("videoPublishedAt"),
            d.get("topicBucket"),
            "|".join(d.get("personas") or []),
            "|".join(d.get("intents") or []),
            "|".join(d.get("painPoints") or []),
            d.get("signalScore"),
            bool(d.get("hasQuestionMark")),
            (d.get("textOriginal") or "").replace("\r"," ").replace("\n"," ").strip(),
        ])
print(f"wrote {len(pick)} anonymized rows -> {os.path.normpath(OUT)}")

"""
Freight market comment analysis — runs on the public anonymized sample (data/sample_comments.csv).

Produces summary stats + charts in figures/. The full study ran the same logic over ~42k comments
across three harvests; this script reproduces the method on the shipped 500-row sample so anyone can
run it end-to-end with no private data.

    python3 scripts/analyze.py
"""
import os, re, collections
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(__file__)
CSV = os.path.join(HERE, "..", "data", "sample_comments.csv")
FIG = os.path.join(HERE, "..", "figures")
os.makedirs(FIG, exist_ok=True)

df = pd.read_csv(CSV)
df["text"] = df["text"].fillna("")
print(f"Loaded {len(df)} comments across {df['channel'].nunique()} channels.\n")

def explode_counts(col):
    c = collections.Counter()
    for v in df[col].dropna():
        for item in str(v).split("|"):
            if item: c[item] += 1
    return pd.Series(c).sort_values(ascending=False)

def barchart(series, title, fname, color):
    if series.empty: return
    fig, ax = plt.subplots(figsize=(8, 4.5))
    series.iloc[::-1].plot.barh(ax=ax, color=color)
    ax.set_title(title, fontsize=12, weight="bold")
    ax.set_xlabel("comments")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, fname), dpi=130); plt.close(fig)
    print(f"  saved figures/{fname}")

# 1. Pain points
pains = explode_counts("pain_points")
print("Top pain points:\n", pains.head(10), "\n")
barchart(pains.head(10), "Freight comments — top pain points", "pain_points.png", "#2b6cb0")

# 2. Intents
intents = explode_counts("intents")
barchart(intents.head(10), "Freight comments — commenter intent", "intents.png", "#2f855a")

# 3. Personas (audience composition)
personas = explode_counts("personas")
print("Audience (personas):\n", personas, "\n")
barchart(personas, "Who is commenting (persona)", "personas.png", "#6b46c1")

# 4. Comments over time (true content age via video_published_at)
df["ym"] = pd.to_datetime(df["video_published_at"], errors="coerce", utc=True).dt.tz_localize(None).dt.to_period("M").astype(str)
ts = df[df["ym"] != "NaT"]["ym"].value_counts().sort_index()
if len(ts) > 1:
    fig, ax = plt.subplots(figsize=(9, 4))
    ts.plot(ax=ax, color="#c05621")
    ax.set_title("Comment volume by video month", fontsize=12, weight="bold")
    ax.set_ylabel("comments"); ax.set_xlabel("")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "volume_over_time.png"), dpi=130); plt.close(fig)
    print("  saved figures/volume_over_time.png")

# 5. Sentiment probe: anti-broker / disintermediation language (raw-text, auditable rule)
anti = re.compile(r"(?:cut out|get rid of|don.t need|without).{0,15}(?:broker|middle ?man)|"
                  r"broker.{0,20}(?:scam|rude|cheap|steal|useless)|middle ?man", re.I)
df["anti_broker"] = df["text"].str.contains(anti)
n_anti = int(df["anti_broker"].sum())
share_likes = df.loc[df["anti_broker"], "like_count"].sum() / max(df["like_count"].sum(), 1)
print(f"Anti-broker / disintermediation language: {n_anti}/{len(df)} comments "
      f"({100*n_anti/len(df):.1f}%), carrying {100*share_likes:.0f}% of all likes in the sample.")
print("\nDone. Charts in figures/.")

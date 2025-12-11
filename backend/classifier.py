import json
import os
from pathlib import Path
from collections import Counter

KEYFILE = Path(os.getenv("KEYFILE", "/data/keywords.json"))

def load_keywords():
    try:
        with open(KEYFILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def tag_text(text, keywords=None):
    if keywords is None:
        keywords = load_keywords()
    txt = text.lower()
    hits = {}
    for tag, kws in keywords.items():
        count = 0
        for kw in kws:
            if kw.lower() in txt:
                count += txt.count(kw.lower())
        if count:
            hits[tag] = count
    if not hits:
        # fallback: short heuristic
        words = [w for w in txt.split() if len(w) >= 3]
        top = Counter(words).most_common(3)
        return {"tags": [], "confidence": 0.0, "explanation": f"no keyword match, top words: {top}"}
    # compute simple confidence
    total = sum(hits.values())
    tags = [{"tag": t, "score": v/total, "count": v} for t, v in hits.items()]
    return {"tags": tags, "confidence": max(v/total for v in hits.values()), "explanation": f"matched keywords {hits}"}
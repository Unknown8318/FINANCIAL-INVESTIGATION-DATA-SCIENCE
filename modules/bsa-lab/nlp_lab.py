import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from pathlib import Path
DATA=Path(__file__).resolve().parents[2]/"datasets"/"bsa"

docs=[json.loads(line) for line in (DATA/"sar_narratives.jsonl").read_text(encoding="utf-8").splitlines()]
vectorizer=TfidfVectorizer(ngram_range=(1,2))
matrix=vectorizer.fit_transform([d["narrative"] for d in docs])
query="inventory invoices missing"
scores=cosine_similarity(vectorizer.transform([query]),matrix)[0]
for i in scores.argsort()[::-1][:5]:
    if scores[i]>0:
        d=docs[i]
        print(d["report_id"],round(float(scores[i]),3),re.findall(r"\bBA\d+\b",d["narrative"]),d["narrative"])

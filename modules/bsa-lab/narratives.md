# SAR narrative analysis and linked intelligence

Narratives contain reported claims. TF-IDF weights terms by frequency and rarity; cosine similarity measures textual similarity, not truth. Use bounded regex to identify candidate IDs and verify them against underlying records. Negation, templates and incomplete evidence can mislead extraction. Retain source report IDs and excerpts; do not use actual SAR text in unapproved services.

Run nlp_lab.py. Test five queries including a legitimate explanation; inspect irrelevant matches and verify candidate account IDs. Build a claim/evidence matrix. Use Week 9 NetworkX to build a bipartite report–subject graph with distinct node prefixes; co-appearance does not establish common ownership. Compare event and filing dates in the timeline.
import re
from collections import Counter
from pathlib import Path

import jiwer


def normalize(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9' ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


reference = Path("results/reference_ES2004a.txt").read_text()
hypothesis = normalize(Path("results/transcripts/ES2004a.Mix-Headset.txt").read_text())

out = jiwer.process_words(reference, hypothesis)
ref_words = reference.split()
hyp_words = hypothesis.split()

dels = Counter()
subs = Counter()
for chunk in out.alignments[0]:
    if chunk.type == "delete":
        for w in ref_words[chunk.ref_start_idx:chunk.ref_end_idx]:
            dels[w] += 1
    elif chunk.type == "substitute":
        r = ref_words[chunk.ref_start_idx:chunk.ref_end_idx]
        h = hyp_words[chunk.hyp_start_idx:chunk.hyp_end_idx]
        for a, b in zip(r, h):
            subs[(a, b)] += 1

fillers = {"uh", "um", "mm", "hmm", "mhm", "huh", "er", "erm", "ah"}
filler_dels = sum(c for w, c in dels.items() if w in fillers)
total_dels = sum(dels.values())

print("total deletions:", total_dels)
print("deletions that are fillers:", filler_dels)
print()
print("Top 15 deleted words:")
for w, c in dels.most_common(15):
    print("  ", w, c)
print()
print("Top 15 substitutions (reference -> model):")
for (a, b), c in subs.most_common(15):
    print("  ", a, "->", b, c)

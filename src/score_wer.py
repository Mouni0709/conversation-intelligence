import re
import xml.etree.ElementTree as ET
from pathlib import Path

import jiwer

MEETING = "ES2004a"
ann_dir = Path("data/annotations/words")
hyp_path = Path(f"results/transcripts/{MEETING}.Mix-Headset.txt")


def local(tag):
    return tag.split("}")[-1]


def load_words(path):
    root = ET.parse(path).getroot()
    items = []
    for el in root.iter():
        if local(el.tag) != "w":
            continue
        if el.attrib.get("punc") == "true":
            continue
        start = el.attrib.get("starttime")
        text = (el.text or "").strip()
        if start is None or not text:
            continue
        items.append((float(start), text))
    return items


def normalize(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9' ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


all_words = []
for spk in "ABCD":
    p = ann_dir / f"{MEETING}.{spk}.words.xml"
    if p.exists():
        w = load_words(p)
        print("speaker", spk, ":", len(w), "words")
        all_words.extend(w)

all_words.sort(key=lambda x: x[0])
reference = normalize(" ".join(t for _, t in all_words))
hypothesis = normalize(hyp_path.read_text())

print("reference words:", len(reference.split()))
print("hypothesis words:", len(hypothesis.split()))

out = jiwer.process_words(reference, hypothesis)
print("WER:", round(out.wer, 3))
print("hits:", out.hits, "substitutions:", out.substitutions,
      "deletions:", out.deletions, "insertions:", out.insertions)

Path("results/reference_ES2004a.txt").write_text(reference)

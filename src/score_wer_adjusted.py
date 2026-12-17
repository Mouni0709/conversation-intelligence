import re
from pathlib import Path

import jiwer
from num2words import num2words

FILLERS = {"uh", "um", "mm", "hmm", "mhm", "huh", "er", "erm", "ah"}
VARIANTS = {
    "gonna": "going to",
    "wanna": "want to",
    "programme": "program",
    "cheapie": "cheapy",
}


def normalize(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9' ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def digits_to_words(text):
    def repl(m):
        return num2words(int(m.group())).replace("-", " ").replace(",", "")
    return re.sub(r"\d+", repl, text)


def adjust(text):
    words = []
    for w in digits_to_words(text).split():
        if w in FILLERS:
            continue
        words.extend(VARIANTS.get(w, w).split())
    return " ".join(words)


reference = Path("results/reference_ES2004a.txt").read_text()
hypothesis = normalize(Path("results/transcripts/ES2004a.Mix-Headset.txt").read_text())

strict = jiwer.process_words(reference, hypothesis)
adj = jiwer.process_words(adjust(reference), adjust(hypothesis))

print("strict WER:  ", round(strict.wer, 3))
print("adjusted WER:", round(adj.wer, 3))
print("adjusted: substitutions", adj.substitutions,
      "deletions", adj.deletions, "insertions", adj.insertions)

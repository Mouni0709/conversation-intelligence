# Decisions

## Baseline transcription
- Model: faster-whisper "base", CPU, int8
- Data: AMI meeting ES2004a, mixed headset audio (about 17 min)
- Result: WER 0.309 (231 substitutions, 534 deletions, 54 insertions)
- Both texts lowercased and stripped of punctuation before scoring,
  because the AMI reference has neither.
- Main error type: deletions, 534 of 819 total errors (about 65%).
- Next: check which words were deleted, then try a larger model and
  compare accuracy against time.

## Error analysis (baseline)
- 534 of 819 errors are deletions. Only 112 of the 534 are true fillers
  (mm, hmm, um, uh); another group is short acknowledgments (yeah, okay,
  right) and small function words.
- The most common substitutions are mostly scoring artifacts, not mishearings:
  informal forms (gonna, wanna), numbers as digits (25 vs twenty five) and
  British vs American spelling (programme vs program).
- Next: report strict WER (0.309, unchanged) and a second, adjusted WER that
  ignores fillers and normalizes numbers and these spelling variants.
  Both will be reported, with the adjustments listed.

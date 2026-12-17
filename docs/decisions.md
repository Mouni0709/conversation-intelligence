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

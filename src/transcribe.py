import time
import wave
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel


def load_wav(path):
    with wave.open(str(path), "rb") as w:
        assert w.getframerate() == 16000, "expected 16 kHz audio"
        assert w.getnchannels() == 1, "expected mono audio"
        assert w.getsampwidth() == 2, "expected 16-bit audio"
        frames = w.readframes(w.getnframes())
    return np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0


model = WhisperModel("base", device="cpu", compute_type="int8")

audio_dir = Path("data/audio")
out_dir = Path("results/transcripts")
out_dir.mkdir(parents=True, exist_ok=True)

for audio in sorted(audio_dir.glob("*.wav")):
    start = time.time()
    samples = load_wav(audio)
    segments, info = model.transcribe(samples, language="en")
    text = " ".join(seg.text.strip() for seg in segments)
    (out_dir / f"{audio.stem}.txt").write_text(text)
    elapsed = round(time.time() - start)
    print(audio.name, "done in", elapsed, "seconds,", len(text.split()), "words")

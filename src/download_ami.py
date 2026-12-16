from pathlib import Path
import shutil
from huggingface_hub import hf_hub_download, list_repo_files

REPO = "FluidInference/ami-corpus-mirror"

files = list_repo_files(REPO, repo_type="dataset")
matches = [f for f in files if "ES2004a" in f and f.endswith(".wav")]
print("found:", matches)

if not matches:
    raise SystemExit("No ES2004a wav found. First files in the repo: " + str(files[:30]))

path = hf_hub_download(repo_id=REPO, filename=matches[0], repo_type="dataset")

out = Path("data/audio")
out.mkdir(parents=True, exist_ok=True)
shutil.copy(path, out / "ES2004a.Mix-Headset.wav")
print("saved to", out / "ES2004a.Mix-Headset.wav")
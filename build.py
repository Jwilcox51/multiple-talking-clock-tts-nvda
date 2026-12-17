import zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
ADDON = ROOT / "addon"
OUTPUT = ROOT / "dist" / "multipleTalkingClockTTS-0.7.0.nvda-addon"
OUTPUT.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(OUTPUT, "w", zipfile.ZIP_DEFLATED) as z:
    for path in sorted(ADDON.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            z.write(path, path.relative_to(ADDON))
print(f"Wrote {OUTPUT} ({OUTPUT.stat().st_size} bytes)")

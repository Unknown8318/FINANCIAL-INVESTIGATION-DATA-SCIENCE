import hashlib
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sample"
CASE = ROOT / "investigations" / "operation-paper-trail" / "evidence"

# Starter evidence inventory only: no case answers or conclusions.
for path in sorted(CASE.iterdir()):
    if path.is_file():
        print(path.name,hashlib.sha256(path.read_bytes()).hexdigest())

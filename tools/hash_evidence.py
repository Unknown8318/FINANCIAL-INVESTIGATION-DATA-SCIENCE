"""Print SHA-256 digests of files; never modify source evidence."""
import hashlib
import sys
from pathlib import Path

if __name__ == "__main__":
    folder = Path(sys.argv[1])
    for path in sorted(folder.rglob("*")):
        if path.is_file():
            with path.open("rb") as f:
                digest = hashlib.sha256()
                for block in iter(lambda: f.read(65536), b""):
                    digest.update(block)
            print(digest.hexdigest(), path.relative_to(folder))

"""Local smoke test runner for Week 02–13 starter examples."""
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        for week in range(2,14):
            script = ROOT / "modules" / f"week-{week:02}" / "example.py"
            result = subprocess.run([sys.executable, str(script)], cwd=tmp, capture_output=True, text=True)
            if result.returncode:
                failures.append(week)
                print(f"Week {week:02}: FAILED")
                print(result.stderr)
            else:
                print(f"Week {week:02}: OK")
    return int(bool(failures))

if __name__ == "__main__":
    raise SystemExit(main())

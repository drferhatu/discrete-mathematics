"""
Mutation check for a lab: apply one text replacement to the solution and report how many tests fail.
A good test suite fails for every wrong variant.

    python scripts/mutate_lab.py lab12 graphs.py "<old text>" "<new text>"
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main(lab: str, filename: str, old: str, new: str) -> None:
    solution = (ROOT / "private" / "solutions" / lab / filename).read_text()
    if old not in solution:
        sys.exit(f"text not found in the solution: {old!r}")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / lab
        shutil.copytree(ROOT / "labs" / "templates" / lab, work)
        (work / filename).write_text(solution.replace(old, new))
        out = subprocess.run([sys.executable, "-m", "pytest", "-q", "tests"], cwd=work, capture_output=True, text=True)
        print(out.stdout.strip().splitlines()[-1], "|", repr(old[:40]), "→", repr(new[:40]))


if __name__ == "__main__":
    main(*sys.argv[1:5])

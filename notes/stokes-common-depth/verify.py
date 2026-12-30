"""Replay the original certificate, second calculation and extensions."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--baseline-only", action="store_true",
                    help="stop after reproducing the original h >= 2 certificate")
args = parser.parse_args()
source = Path(__file__).resolve().parent / "checks"
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    for module in source.glob("*.py"):
        shutil.copyfile(module, work / module.name)
    for name in ("verify.py", "check_explicit.py", "certify.py"):
        print("Running", name, flush=True)
        subprocess.run([sys.executable, "-B", "-E", name], cwd=work, check=True)
    def receipt(folder):
        return json.loads((folder / "certificate.json").read_text(encoding="utf8"))
    actual = receipt(work)
    if actual != receipt(source):
        raise SystemExit("Certificate changed. Check python-flint version and subdivisions.")
    if actual["uniform"] != {"h": ["2", "11.5"], "p": [2, "infinity"]} or (
        actual["finite"] != {"h": ["1.99", "2"], "p": [2, 32]}
    ):
        raise SystemExit("Unexpected depth or order range")
    print("PASS deep bounds and full Arb replay match the reviewed certificate")

if not args.baseline_only:
    for name in ("independent_high.py", "depth.py", "amplitude.py"):
        print("Running", name, flush=True)
        subprocess.run([sys.executable, "-B", "-E", name], cwd=source, check=True)
    print("PASS joint receipt, depth extension and exact amplitude coefficients")


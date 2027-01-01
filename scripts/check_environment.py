"""Check actual interpreter, installed pytest, pip consistency; optionally run baseline."""
import argparse, importlib.util, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--test",action="store_true")
    a=p.parse_args()
    print("Python:",sys.version,"Interpreter:",sys.executable,flush=True)
    if sys.version_info[:2] != (3,12):
        print("ERROR: Python 3.12 required"); return 2
    if importlib.util.find_spec("pytest") is None:
        print("ERROR: pytest missing. Run this interpreter with -m pip install -r requirements-core.txt"); return 2
    rc=subprocess.call([sys.executable,"-m","pip","check"],cwd=ROOT)
    if rc: return rc
    if a.test: return subprocess.call([sys.executable,"-m","pytest","-q"],cwd=ROOT)
    return 0
if __name__=="__main__": raise SystemExit(main())

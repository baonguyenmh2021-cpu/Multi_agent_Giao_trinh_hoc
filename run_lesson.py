"""Run the executable test for a single lesson (1-50)."""
import sys,subprocess
from pathlib import Path
if len(sys.argv)!=2 or not sys.argv[1].isdigit() or not 1<=int(sys.argv[1])<=50:
    raise SystemExit('Usage: python run_lesson.py 1  (lesson number 1-50)')
raise SystemExit(subprocess.call([sys.executable,'-m','pytest','-q','-k',f'b{int(sys.argv[1]):02d}_'],cwd=Path(__file__).parent))

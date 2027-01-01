"""Compatibility entry: actual framework demo, offline models by default."""
import sys,asyncio
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'integrations'))
from crew_autogen import crew_run,autogen_run
if __name__=='__main__':
    print(crew_run())
    print(asyncio.run(autogen_run()).messages[-1].content)

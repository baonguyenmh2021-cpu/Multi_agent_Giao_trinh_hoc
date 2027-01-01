"""Offline structure checker; does not certify correctness or approval."""
from pathlib import Path
import re, sys
ROOT=Path(__file__).resolve().parent.parent
required=["## Hiểu bài","## Tự viết và thay đổi","## Test bài gốc","## Test cá nhân","## Evidence và giới hạn","## Review"]
bounds={1:(1,7),2:(8,15),3:(16,22),4:(23,29),5:(30,36),6:(37,43),7:(44,50)}
errors=[]; count=0
for file in sorted((ROOT/"practice").glob("TV*/P*/B*/report.md")):
    rel=file.relative_to(ROOT).as_posix()
    match=re.fullmatch(r"practice/TV[123]/P(0[1-7])/B(\d{2})/report\.md",rel)
    if not match:
        errors.append("invalid path: "+rel); continue
    ph,no=map(int,match.groups())
    if not bounds[ph][0]<=no<=bounds[ph][1]: errors.append("wrong phase: "+rel)
    text=file.read_text(encoding="utf-8")
    for heading in required:
        if heading not in text: errors.append(rel+": missing "+heading)
    count+=1
print(f"Checked {count} report structure(s); format check only, not a certification of learning.")
for error in errors: print(error,file=sys.stderr)
raise SystemExit(1 if errors else 0)

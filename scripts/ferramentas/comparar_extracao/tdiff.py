import json, sys, difflib
from pathlib import Path
A, D = Path(sys.argv[1]), Path(sys.argv[2]); ids=set(open(sys.argv[3]).read().split())
for fa in sorted(A.glob("*/*_D?_CD*.json")):
    fd = D / fa.relative_to(A)
    if not fd.exists(): continue
    qa = {q["id"]: q for q in json.loads(fa.read_text()) if isinstance(q, dict)}
    qd = {q["id"]: q for q in json.loads(fd.read_text()) if isinstance(q, dict)}
    for i in sorted(ids & set(qa)):
        f=lambda q:[("[FIG]" if b["tipo"]=="figura" else f'{b.get("estilo") or ""}| {b["texto"]}') for b in (q.get("blocos") or [])]
        la=[];[la.extend(x.split("\n")) for x in f(qa[i])]
        ld=[];[ld.extend(x.split("\n")) for x in f(qd[i])]
        print("##", i)
        for l in difflib.unified_diff(la, ld, lineterm="", n=0):
            if not l.startswith(("---","+++","@@")): print("  ", l[:160])

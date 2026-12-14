import json, sys, hashlib
from pathlib import Path
A, D = Path(sys.argv[1]), Path(sys.argv[2])
def h(p): return hashlib.md5(p.read_bytes()).hexdigest() if p.exists() else None
so_fig, texto = [], []
for fa in sorted(A.glob("*/*_D?_CD*.json")):
    fd = D / fa.relative_to(A)
    qa = {q["id"]: q for q in json.loads(fa.read_text()) if isinstance(q, dict)}
    qd = {q["id"]: q for q in json.loads(fd.read_text()) if isinstance(q, dict)}
    for i in qa:
        a, d = qa[i].get("blocos") or [], qd[i].get("blocos") or []
        ta = [(b["tipo"], b.get("texto"), b.get("estilo")) for b in a]
        td = [(b["tipo"], b.get("texto"), b.get("estilo")) for b in d]
        fa_ = [h(fa.parent / b["imagem"]) for b in a if b["tipo"] == "figura"]
        fd_ = [h(fd.parent / b["imagem"]) for b in d if b["tipo"] == "figura"]
        if ta != td: texto.append(i)
        elif fa_ != fd_: so_fig.append(i)
print("texto/estrutura:", len(texto)); print("so figura:", len(so_fig))
open("texto.ids","w").write("\n".join(texto)); open("fig.ids","w").write("\n".join(so_fig))

"""Compara duas saídas (antes/depois) do extrator+estruturador.
uso: comparar.py <antes/enem> <depois/enem> [--detalhe]"""
import json, sys, hashlib, difflib
from pathlib import Path
A, D = Path(sys.argv[1]), Path(sys.argv[2])
det = "--detalhe" in sys.argv
def h(p): return hashlib.md5(p.read_bytes()).hexdigest() if p.exists() else None
def resumo(q, raiz):
    blocos = []
    for b in q.get("blocos") or []:
        blocos.append(("FIG", h(raiz / b["imagem"])) if b["tipo"] == "figura" else ("TXT", b.get("estilo"), b["texto"]))
    return {"enunciado": q["enunciado"], "alternativas": q["alternativas"], "blocos": blocos,
            "alt_img": {k: h(raiz / v) for k, v in (q.get("alternativas_imagem") or {}).items()},
            "imagem": h(raiz / q["imagem"]) if q.get("imagem") else None, "revisar": q.get("revisar")}
mud = []
for fa in sorted(A.glob("*/*_D?_CD*.json")):
    if "textos_base" in fa.name: continue
    fd = D / fa.relative_to(A)
    qa = {q["id"]: q for q in json.loads(fa.read_text())}
    if not fd.exists(): continue
    qd = {q["id"]: q for q in json.loads(fd.read_text())}
    if set(qa) != set(qd):
        print("IDS DIFERENTES", fa.relative_to(A), set(qa) ^ set(qd))
    for i in qa:
        if i not in qd: continue
        ra, rd = resumo(qa[i], fa.parent), resumo(qd[i], fd.parent)
        campos = [k for k in ra if ra[k] != rd[k]]
        if campos:
            mud.append(i)
            print(i, campos)
            if det:
                for k in campos:
                    a = json.dumps(ra[k], ensure_ascii=False, indent=0).splitlines()
                    d = json.dumps(rd[k], ensure_ascii=False, indent=0).splitlines()
                    for l in difflib.unified_diff(a, d, lineterm="", n=0):
                        if not l.startswith(("---", "+++", "@@")): print("   ", l[:300])
print(f"{len(mud)} questões mudaram")

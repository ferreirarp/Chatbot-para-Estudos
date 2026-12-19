"""Ajudantes da correção: blocos(id) com caminhos completos, gravar_blocos(id, blocos, nota), alt_texto(id, {letra: texto}, nota).
Uso: sys.path.insert(0, "docs/status/listas"); from aj import *"""
import sys, copy
sys.path.insert(0, "docs/status/listas")
from editar import editar, origem
def blocos(qid):
    """Blocos de origem com caminho de figura completo (exigência das edições)."""
    q = origem(qid); ano = qid[:4]; bs = copy.deepcopy(q["blocos"])
    for b in bs:
        if b.get("tipo") == "figura" and not b["imagem"].startswith("data/"):
            b["imagem"] = f"data/enem/{ano}/" + b["imagem"]
    return bs
def enunciado_de(bs):
    return "\n".join(b["texto"] for b in bs if b.get("tipo") == "texto")
def gravar_blocos(qid, bs, nota, extra=None):
    c = {"blocos": bs, "enunciado": enunciado_de(bs)}
    if extra: c.update(extra)
    editar(qid, c, nota)
def alt_texto(qid, novas, nota):
    o = origem(qid); alt = dict(o["alternativas"]); alt.update(novas)
    ai = {k: v for k, v in (o.get("alternativas_imagem") or {}).items() if k not in novas}
    ai = {k: (v if v.startswith("data/") else f"data/enem/{qid[:4]}/" + v) for k, v in ai.items()}
    editar(qid, {"alternativas": alt, "alternativas_imagem": ai}, nota)

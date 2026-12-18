"""Grava uma correção em data/enem/edicoes/edicoes.json (sessão de correção).
Uso em Python: from editar import editar; editar(id, {"enunciado": ...}, "nota")"""
import json
ARQ = "data/enem/edicoes/edicoes.json"

def origem(qid):
    ano, apl, dia, cd = qid.split("-")[:4]
    d = json.load(open(f"data/enem/{ano}/{apl}_{dia}_{cd}.json", encoding="utf-8"))
    qs = d["questoes"] if isinstance(d, dict) else d
    return next(q for q in qs if q["id"] == qid)

def editar(qid, campos, nota, data="2026-12-18"):
    E = json.load(open(ARQ, encoding="utf-8"))
    ant = E.get(qid, {})
    novo = dict(ant.get("campos", {})); novo.update(campos)
    E[qid] = {"campos": novo, "atualizado": data,
              "nota": (ant.get("nota", "") + " | " if ant.get("nota") else "") + nota}
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(E, f, ensure_ascii=False, indent=2); f.write("\n")

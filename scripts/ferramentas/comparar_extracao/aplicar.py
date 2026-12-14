"""Aplica em data/enem as questões melhoradas da rodada d3.
Só questões sem edição manual (ou com edição só de 'revisar') e cujos campos no
repositório ainda são iguais aos da saída 'antes' (ninguém mexeu à mão)."""
import json, shutil, sys
from pathlib import Path
A, D, R = Path("antes/enem"), Path("d3/enem"), Path(__file__).resolve().parents[3] / "data" / "enem"
seco = "--seco" in sys.argv
ids = set(open("aplicar.ids").read().split())
ed = json.load(open(R / "edicoes/edicoes.json")); ed = ed.get("edicoes", ed)
CAMPOS = ["enunciado", "alternativas", "blocos", "alternativas_imagem", "imagem", "revisar",
          "texto_fiel", "elementos_visuais", "alertas"]
def arquivos(q):
    r = [b["imagem"] for b in q.get("blocos") or [] if b["tipo"] == "figura"]
    r += list((q.get("alternativas_imagem") or {}).values())
    if q.get("imagem"): r.append(q["imagem"])
    return r
feitas, pul = [], []
for fd in sorted(D.glob("*/*_D?_CD*.json")):
    rel = fd.relative_to(D); fr, fa = R / rel, A / rel
    if "textos_base" in fd.name or not isinstance(json.loads(fd.read_text()), list): continue
    qd = {q["id"]: q for q in json.loads(fd.read_text())}
    qa = {q["id"]: q for q in json.loads(fa.read_text())}
    lista = json.loads(fr.read_text()); mudou = False
    for q in lista:
        i = q["id"]
        if i not in ids: continue
        e = ed.get(i)
        so_imagem = False
        if e and set(e) - {"atualizado", "nota", "motivo", "campos"} or (e and set(e.get("campos", {})) - {"revisar"}):
            # editada: só a imagem "como está na prova", se a edição não mexe nela
            if "imagem" in (e.get("campos") or {}) or e.get("imagem"): pul.append((i, "editada")); continue
            so_imagem = True
        if any(q.get(k) != qa[i].get(k) for k in CAMPOS):
            pul.append((i, "repositório difere de antes")); continue
        campos = ["imagem"] if so_imagem else CAMPOS
        novos = [p for p in arquivos(qd[i]) if not so_imagem or p == qd[i].get("imagem")]
        if so_imagem:
            if not (q.get("imagem") and qd[i].get("imagem")): pul.append((i, "editada")); continue
            src, dst = fd.parent / qd[i]["imagem"], fr.parent / q["imagem"]
            if not dst.exists() or src.read_bytes() == dst.read_bytes(): pul.append((i, "editada")); continue
        velhos = set(arquivos(q)) - set(arquivos(qd[i])) if not so_imagem else set()
        if not seco:
            for p in novos:
                (fr.parent / p).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(fd.parent / p, fr.parent / p)
            for p in velhos:
                (fr.parent / p).unlink(missing_ok=True)
            for k in campos:
                if k in qd[i]: q[k] = qd[i][k]
            mudou = True
        feitas.append((i, "só imagem" if so_imagem else "tudo", len(velhos)))
    if mudou:
        fr.write_text(json.dumps(lista, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("aplicadas:", len(feitas)); [print("  ", *f) for f in feitas]
print("puladas:", len(pul)); from collections import Counter; print(Counter(m for _, m in pul))

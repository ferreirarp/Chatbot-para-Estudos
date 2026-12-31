"""Procura, nas coleções vindas do questoes-biologia.pdf, as questões que já existem nas provas do ENEM.

Uso: rode montar_questoes_biologia.py com --todas, depois este, depois montar de novo sem --todas.
Compara sequências de 4 palavras. Grava data/privado/fontes/questoes-biologia_repetidas.json.
O gabarito oficial é levado pelo TEXTO da alternativa, porque a ordem das letras pode mudar.
"""
import glob, json, re, unicodedata
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
txt = (RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
banco, _ = json.JSONDecoder().raw_decode(txt[txt.index("= [") + 2:])
provas = [dict(q, no_banco=True) for q in banco]
nobanco = {q["id"] for q in banco}
for f in glob.glob(str(RAIZ / "data/enem/[12]*/*.json")):
    if "textos_base" in f: continue
    d = json.loads(Path(f).read_text(encoding="utf-8"))
    ano, nome = Path(f).parts[-2], Path(f).stem.replace("_", "-")
    for q in d if isinstance(d, list) else d.get("questoes", []):
        i = q.get("id") or f"{ano}-{nome}-Q{q['numero']:03d}"
        if i not in nobanco: provas.append(dict(id=i, enunciado=q.get("enunciado") or "", alternativas=q.get("alternativas") or {}, gabarito=q.get("gabarito"), no_banco=False))


def plano(s):
    return re.sub("[^a-z0-9]+", " ", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()).split()


def quartetos(q):
    s = plano(q["enunciado"] + " " + " ".join(str(v) for v in (q.get("alternativas") or {}).values()))
    return {tuple(s[k:k + 4]) for k in range(len(s) - 3)}


indice = {}
for k, q in enumerate(provas):
    for x in quartetos(q): indice.setdefault(x, []).append(k)
# alternativas em desenho, conferidas olhando as duas figuras: a ordem das letras é a mesma
CONFERIDAS = {"1999-regular-D1-CD1-Q050"}
saida = {}
for f in ("biologia-geral", "biologia-anglo-doencas", "biologia-evolucao", "materia-massa-volume"):
    for q in json.loads((RAIZ / f"data/privado/proprias/{f}.json").read_text(encoding="utf-8"))["questoes"]:
        n = quartetos(q); cont = Counter(k for x in n for k in indice.get(x, ()))
        if not cont: continue
        k, v = max(cont.items(), key=lambda kv: (kv[1], provas[kv[0]]["no_banco"])); o = provas[k]; grau = v / len(n)
        if grau < .5 and not (grau > .2 and (q["origem"] or "").startswith("ENEM")): continue
        alvo = (o["alternativas"] or {}).get(o["gabarito"]) or ""
        nota = {L: SequenceMatcher(None, plano(t), plano(str(alvo))).ratio() for L, t in q["alternativas"].items()} if alvo else {}
        melhor = max(nota, key=nota.get) if nota else None
        gab = melhor if melhor and nota[melhor] > .8 else o["gabarito"] if o["id"] in CONFERIDAS else None
        saida[f"{f}-{q['numero']}"] = dict(id=o["id"], no_banco=o["no_banco"], semelhanca=round(grau, 2), gabarito=gab, oficial=o["gabarito"], no_pdf=q["gabarito"])
        print(f, q["numero"], q["origem"], "->", o["id"], "NO BANCO" if o["no_banco"] else "fora do banco", round(grau, 2), "| pdf", q["gabarito"], "| oficial", o["gabarito"], "| letra aqui", gab)
(RAIZ / "data/privado/fontes/questoes-biologia_repetidas.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

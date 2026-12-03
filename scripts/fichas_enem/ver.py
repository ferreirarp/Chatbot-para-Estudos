"""Mostra as questões de um lote: python ver.py 2025-regular-D2-CD7 91 100"""
import json, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
def carregar(var):
    s = (RAIZ / "data/banco_questoes.js").read_text(); i = s.index(var) + len(var)
    return json.JSONDecoder().raw_decode(s[i:].lstrip(" ="))[0]
B, T = carregar("window.BANCO_QUESTOES"), carregar("window.TEXTOS_BASE")
pref, ini, fim = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
vistos = set()
for q in B:
    if not q["id"].startswith(pref + "-Q"): continue
    n = int(q["id"].split("-Q")[1].split("-")[0])
    if not ini <= n <= fim: continue
    h, d = q.get("habilidade") or {}, q.get("dificuldade") or {}
    print(f"\n===== {q['id'].split('-',4)[-1]} | gab {q.get('gabarito')}{' ANULADA' if q.get('anulada') else ''} | INEP {h.get('chave')} | {d.get('nivel')} (nota {d.get('nota_equivalente')})")
    print("provisória:", [(c.get('disciplina'), c.get('topico')) for c in q.get("classificacao") or []])
    tb = q.get("texto_base")
    if tb and tb not in vistos:
        vistos.add(tb); print("TEXTO-BASE", tb, ":", " ".join(b.get("texto", "[FIG " + str(b.get("imagem")) + "]") for b in T[tb]["blocos"])[:3000])
    if q.get("blocos"):
        for b in q["blocos"]:
            print("[FIG " + b["imagem"] + "]" if b.get("imagem") else b.get("texto", ""))
    else:
        print(q.get("enunciado") or "", "\n[QUESTÃO INTEIRA: " + str(q.get("imagem")) + "]")
    for L in "ABCDE":
        im = (q.get("alternativas_imagem") or {}).get(L)
        print(f"{L}) " + (f"[IMG {im}]" if im else (q.get("alternativas") or {}).get(L, "")))

#!/usr/bin/env python3
"""Mede o leiaute dos cadernos de 1998-2008 (só lê; não muda nada).

  python3 docs/status/listas/medir_leiaute_antigo.py [ano ...]

Para cada caderno: tamanho das páginas, linhas verticais longas (divisória entre colunas),
faixa vertical do texto (topo e base), marcas de questão encontradas e linhas repetidas no
alto ou no pé da página (cabeçalho e rodapé)."""
import re, sys
from collections import Counter
from pathlib import Path
import pdfplumber

RAIZ = Path(__file__).resolve().parents[3]
# marcas de questão vistas nos cadernos antigos: "1", "01", "Questão 1", "QUESTÃO 01" no começo da linha
RE_Q = re.compile(r"^\s*(?:quest[ãa]o\s*)?(\d{1,2})\s*[.)\-–]?\s*$|^\s*(?:quest[ãa]o\s*)(\d{1,2})\b", re.I)

def medir(ano):
    pdf = pdfplumber.open(RAIZ / f".cache/enem/{ano}/{ano}_amarela.pdf")
    tam = Counter((round(p.width, 1), round(p.height, 1)) for p in pdf.pages)
    print(f"== {ano}: {len(pdf.pages)} pág.; tamanhos {dict(tam)}")
    topos, bases, alto, pe = [], [], Counter(), Counter()
    for i, p in enumerate(pdf.pages, 1):
        palavras = [w for w in p.extract_words() if w["bottom"] - w["top"] > 3.5]
        if not palavras:
            print(f"  p{i}: sem texto"); continue
        linhas = {}
        for w in palavras:
            linhas.setdefault(round(w["top"]), []).append(w)
        ys = sorted(linhas)
        alto[" ".join(w["text"] for w in linhas[ys[0]])[:40]] += 1
        pe[" ".join(w["text"] for w in linhas[ys[-1]])[:40]] += 1
        verticais = sorted({round(l["x0"], 1) for l in p.lines + p.rects
                            if abs(l["x1"] - l["x0"]) < 2 and (l["bottom"] - l["top"]) > 0.5 * p.height})
        marcas = []
        for y in ys:
            ws = sorted(linhas[y], key=lambda w: w["x0"])
            t = " ".join(w["text"] for w in ws)
            m = re.match(r"^(?:QUEST[ÃA]O|Quest[ãa]o)\s*(\d{1,2})\b", t) or re.match(r"^(\d{1,2})$", ws[0]["text"]) and len(ws) <= 3 and re.match(r"^(\d{1,2})", t)
            if m:
                marcas.append(f"{m.group(1)}@{ws[0]['x0']:.0f},{y}")
        x0 = min(w["x0"] for w in palavras); x1 = max(w["x1"] for w in palavras)
        topos.append(ys[0]); bases.append(ys[-1])
        print(f"  p{i}: texto x {x0:.0f}-{x1:.0f} y {ys[0]}-{ys[-1]:.0f}; verticais {verticais}; marcas {' '.join(marcas[:14])}")
    print("  1ª linha mais comum:", alto.most_common(3))
    print("  última linha mais comum:", pe.most_common(3))

for a in (sys.argv[1:] or range(1998, 2009)):
    medir(int(a))

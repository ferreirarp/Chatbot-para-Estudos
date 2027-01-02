#!/usr/bin/env python3
"""Tira das fichas os links abertos e reprovados (lista em links_ruins.json).

Uso:
  python3 scripts/fichas_enem/links_ruins.py            # só mostra o que sairia
  python3 scripts/fichas_enem/links_ruins.py --gravar   # tira e grava os .json

Olha só "recursos" e "professor.recursos"; "fontes_consultadas" fica como está
(é o registro do que foi lido). Usado também por base.salvar() e por comentarios.py.
"""
import json
import sys
from pathlib import Path

PASTA = Path(__file__).resolve().parent
COM = PASTA.parents[1] / "data" / "enem" / "comentarios"
INICIOS = tuple(r["inicio"] for r in json.loads((PASTA / "links_ruins.json").read_text(encoding="utf-8")))


def _listas(ficha):
    """Os dois lugares da ficha onde há recursos: (dicionário, nome do campo)."""
    for dono in (ficha, ficha.get("professor") or {}):
        if dono.get("recursos"):
            yield dono, "recursos"


def achar(ficha):
    """URLs ruins presentes na ficha (repetidas, se aparecerem duas vezes)."""
    return [r["url"] for d, c in _listas(ficha) for r in d[c] if str(r.get("url", "")).startswith(INICIOS)]


def tirar(fichas):
    """Remove os links ruins (altera o dicionário). Devolve (links tirados, fichas mexidas)."""
    links = mexidas = 0
    for f in fichas.values():
        n = len(achar(f))
        if not n:
            continue
        for d, c in _listas(f):
            d[c] = [r for r in d[c] if not str(r.get("url", "")).startswith(INICIOS)]
        links, mexidas = links + n, mexidas + 1
    return links, mexidas


def main():
    gravar = "--gravar" in sys.argv[1:]
    links = mexidas = provas = 0
    for arq in sorted(COM.glob("*.json")):
        fichas = json.loads(arq.read_text(encoding="utf-8"))
        n, m = tirar(fichas)
        if not n:
            continue
        links, mexidas, provas = links + n, mexidas + m, provas + 1
        print(f"{arq.stem}: {n} links em {m} fichas")
        if gravar:
            arq.write_text(json.dumps(fichas, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"TOTAL: {links} links em {mexidas} fichas, {provas} provas" + (" (gravado)" if gravar else " (simulação)"))


if __name__ == "__main__":
    main()

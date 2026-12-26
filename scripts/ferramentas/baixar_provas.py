#!/usr/bin/env python3
"""Baixa para .cache/enem/<ano>/ os PDFs (prova e gabarito) de todas as provas
já importadas (data/enem/<ano>/<aplicacao>_D<dia>_CD<caderno>.json), com o
nome padrão que o extrator e o estruturador procuram.

    python scripts/ferramentas/baixar_provas.py            # todos os anos
    python scripts/ferramentas/baixar_provas.py 2016 2017  # só esses anos

Arquivo que já está no cache não é baixado de novo.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import extrair_prova_regular as ex  # noqa: E402
from comum import CACHE, baixar, contexto_ssl  # noqa: E402

RE = re.compile(r"^(regular|reaplicacao|belem|terceira|segunda|digital)_D(\d)_CD(\d+)\.json$")
anos = set(sys.argv[1:])
ctx = contexto_ssl()
for arq in sorted(ex.SAIDA.glob("*/*.json")):
    m = RE.match(arq.name)
    if not m or (anos and arq.parent.name not in anos):
        continue
    ano, (apl, dia, cad) = int(arq.parent.name), (m.group(1), int(m.group(2)), int(m.group(3)))
    if ex.urls_espanhol(ano, apl, dia, cad):
        # 2020 digital, 1º dia: dois PDFs no INEP (inglês e espanhol), juntados num caderno no cache
        print("montado " + str(ex.juntar_versoes_digitais(ano, apl, dia, cad, ctx)[0].relative_to(ex.RAIZ)))
        continue
    for url, nome in zip(ex.urls(ano, apl, dia, cad), ex.arquivos(ano, apl, dia, cad)):
        destino = CACHE / str(ano) / nome
        novo = not destino.exists()
        try:
            baixar(url, destino, ctx)
            print(("baixado " if novo else "já tinha ") + str(destino.relative_to(ex.RAIZ)))
        except Exception as e:  # segue com os outros; o erro fica na tela
            print(f"ERRO {url}: {e}")

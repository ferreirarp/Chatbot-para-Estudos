#!/usr/bin/env python3
# Uso (na raiz do repositório): python3 docs/status/listas/itens_fora_do_banco.py <ano>
# Lê o ITENS_PROVA do zip remoto dos microdados (guardado em .cache/, fora do git).
# Agrupa os itens do ITENS_PROVA por código de prova e mostra quais conjuntos de
# itens já estão no banco (códigos gravados em data/enem/oficial) e quais não.
import sys, csv, io, json, glob, collections
sys.path.insert(0, "scripts")  # roda da raiz do repositório
from pathlib import Path
import importar_microdados as im
from comum import contexto_ssl
ano = int(sys.argv[1])
dest = Path(f".cache/enem/{ano}/microdados/ITENS_PROVA_{ano}.csv")
im.extrair_do_zip(ano, r"ITENS_PROVA_\d{4}\.csv$", dest, contexto_ssl())
txt = dest.read_bytes().decode("latin-1")
linhas = list(csv.DictReader(io.StringIO(txt), delimiter=";"))
por = collections.defaultdict(set); area = {}
for r in linhas:
    por[r["CO_PROVA"]].add(r["CO_ITEM"]); area[r["CO_PROVA"]] = r["SG_AREA"]
usados = set()
for f in glob.glob(f"data/enem/oficial/{ano}_*_D*_CD*.json"):
    for cods in json.load(open(f))["codigos_prova"].values(): usados.update(cods)
banco = set().union(*(por[c] for c in usados if c in por))
for c in sorted(por, key=int):
    novos = len(por[c] - banco)
    print(c, area[c], len(por[c]), "no banco" if c in usados else "", f"itens fora do banco: {novos}")

#!/usr/bin/env python3
"""Amostra fixa de fichas para leitura humana da habilidade (área revisão). Só lê.

Uso:
  python3 scripts/fichas_enem/amostra_habilidade.py listar            # grava a lista da amostra
  python3 scripts/fichas_enem/amostra_habilidade.py mostrar 2016 2017  # imprime as fichas desses anos

Sorteio fixo (semente 2026): 3 fichas com habilidade por prova publicada, 6 do banco próprio.
A lista fica em docs/status/revisao_auditoria/amostra.md, onde também se anota o resultado.
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from regra10 import COM, RAIZ, _banco, id_da_ficha  # noqa: E402

SAIDA = RAIZ / "docs" / "status" / "revisao_auditoria" / "amostra.md"


def amostra(banco):
    """Devolve {prova: [chaves sorteadas]} só com fichas cuja questão tem habilidade."""
    res = {}
    for arq in sorted(COM.glob("*.json")):
        prova = arq.stem
        if not (prova.startswith("proprio_") or prova[:4] >= "2016"):
            continue  # só as provas publicadas
        fichas = json.loads(arq.read_text(encoding="utf-8"))
        com_h = [k for k in fichas
                 if ((banco.get(id_da_ficha(prova, k)) or {}).get("habilidade") or {}).get("codigo")]
        if not com_h:
            continue
        n = 6 if prova.startswith("proprio_") else 3
        # Semente por prova: o sorteio de uma prova não muda se outra prova entrar
        res[prova] = sorted(random.Random(f"2026-{prova}").sample(com_h, min(n, len(com_h))),
                            key=lambda c: (int(c.split("-")[0]), c))
    return res


def mostrar(anos):
    banco = _banco()
    for prova, chaves in amostra(banco).items():
        if anos and not any(prova.startswith(a) for a in anos):
            continue
        fichas = json.loads((COM / f"{prova}.json").read_text(encoding="utf-8"))
        for k in chaves:
            f, h = fichas[k], banco[id_da_ficha(prova, k)]["habilidade"]
            arg = next((p for p in f["professor"]["analise"].split("\n\n")
                        if p.startswith("**Habilidade na questão")), "(sem parágrafo de habilidade)")
            print(f"===== {prova} Q{k} | {h['codigo']}: {h['texto']}")
            print("ENUNC:", f["enunciado"][:420].replace("\n", " "))
            print("CORRETA:", f["correta"][:260].replace("\n", " "))
            print("ARG:", arg.replace("**Habilidade na questão:** ", ""))


def listar():
    linhas = ["# Amostra lida da habilidade (etapa 2)", "",
              "Gerada por `scripts/fichas_enem/amostra_habilidade.py` (sorteio fixo). "
              "Resultado por ficha: ok, ou o defeito e a correção.", ""]
    for prova, chaves in amostra(_banco()).items():
        linhas.append(f"- {prova}: " + ", ".join("Q" + c for c in chaves))
    SAIDA.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(SAIDA)


if __name__ == "__main__":
    cmd, args = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 1 else ("listar", [])
    listar() if cmd == "listar" else mostrar(args)

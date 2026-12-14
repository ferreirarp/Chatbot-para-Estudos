#!/usr/bin/env python3
"""Junta os dados da redação num arquivo só, para a página (questoes.html).

    python3 scripts/redacao/empacotar.py

Gera:
  data/redacao/redacao.js          (vai para o git) window.REDACAO = {competencias, propostas, comentarios}
  data/redacao/pacotes/<id>.json   (fora do git) nome da PNG -> data URL, um pacote por proposta.
                                   A página publicada não serve as PNGs soltas; ela baixa o pacote.

Rode de novo sempre que mudar algo em data/redacao/propostas, comentarios ou competencias.json.
"""
import base64
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "redacao"

# Campos de uso interno (posição do recorte no PDF), que a página não usa.
INTERNOS = {"regiao"}


def ler(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def limpar_texto(t: dict) -> dict:
    return {k: v for k, v in t.items() if k not in INTERNOS}


def main() -> None:
    propostas = []
    for p in sorted((DADOS / "propostas").glob("*.json")):
        d = ler(p)
        d["textos_motivadores"] = [limpar_texto(t) for t in d["textos_motivadores"]]
        d["imagem_pagina"] = f"data/redacao/img/{d['id']}_p1.png"
        propostas.append(d)
    # Mais recentes primeiro; dentro do ano, a regular antes das outras.
    ordem_aplic = {"regular": 0, "belem": 1, "reaplicacao": 2}
    propostas.sort(key=lambda d: (-d["ano"], ordem_aplic.get(d["aplicacao"], 9)))

    comentarios = {}
    pasta_com = DADOS / "comentarios"
    if pasta_com.exists():
        for p in sorted(pasta_com.glob("*.json")):
            c = ler(p)
            comentarios[c["id"]] = c

    tudo = {
        "competencias": ler(DADOS / "competencias.json"),
        "propostas": propostas,
        "comentarios": comentarios,
    }
    js = ("// Gerado por scripts/redacao/empacotar.py — não editar à mão.\n"
          "window.REDACAO = " + json.dumps(tudo, ensure_ascii=False) + ";\n")
    (DADOS / "redacao.js").write_text(js, encoding="utf-8")

    # Pacotes de imagens: um por proposta (página inteira + recortes dos textos visuais).
    pasta_pac = DADOS / "pacotes"
    pasta_pac.mkdir(exist_ok=True)
    for d in propostas:
        caminhos = [d["imagem_pagina"]] + [t["imagem"] for t in d["textos_motivadores"] if t.get("imagem")]
        pacote = {}
        for c in caminhos:
            arq = RAIZ / c
            if not arq.exists():
                print("FALTA", c)
                continue
            pacote[arq.name] = "data:image/png;base64," + base64.b64encode(arq.read_bytes()).decode()
        (pasta_pac / f"{d['id']}.json").write_text(json.dumps(pacote), encoding="utf-8")

    print(f"{len(propostas)} propostas, {len(comentarios)} comentários, {len(propostas)} pacotes")


if __name__ == "__main__":
    main()

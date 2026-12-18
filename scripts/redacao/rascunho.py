#!/usr/bin/env python3
"""Primeiro passo da extração: acha as páginas da proposta de redação em cada
caderno, salva a imagem de cada página e um rascunho do texto.

- Imagem: data/redacao/img/<id>_p<n>.png (a página inteira, fiel ao PDF).
- Rascunho: .cache/redacao/<id>.txt (texto cru, com as posições das linhas,
  para a transcrição conferida que fica em data/redacao/propostas/<id>.json).

O texto cru não vai direto para os dados porque o PDF mistura colunas,
gráficos e (em 2017) fontes sem tabela de letras: a transcrição final é
conferida à mão com a imagem.

Uso: python scripts/redacao/rascunho.py [id ...]   (sem id: todas)
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent))
import fontes_cff  # noqa: E402,F401  (ao importar, corrige as fontes sem tabela de letras)
import pdfplumber  # noqa: E402
from comum import RAIZ  # noqa: E402
from fontes import PROVAS, caminho  # noqa: E402

IMG = RAIZ / "data" / "redacao" / "img"
RASCUNHO = RAIZ / ".cache" / "redacao"
DPI = 110  # legível na tela sem deixar o arquivo pesado


def paginas_da_proposta(pdf) -> list[int]:
    """Índices (base 0) das páginas com os textos motivadores e a proposta.

    Até 2024 a página começa com "INSTRUÇÕES PARA A REDAÇÃO" e segue com os
    textos; em 2025-2026 as instruções foram para a página do rascunho, que vem
    DEPOIS da proposta. Por isso o início é a 1ª página com "TEXTOS MOTIVADORES"
    (ou com as instruções seguidas de "TEXTO I") e o fim é a página com o
    parágrafo "... sobre o tema". A capa também cita a redação: pula a 1ª página."""
    inicio = fim = None
    for i, pg in enumerate(pdf.pages[1:], start=1):
        t = (pg.extract_text() or "").upper()
        if inicio is None and ("TEXTOS MOTIVADORES" in t or ("INSTRUÇÕES PARA A REDAÇÃO" in t and "TEXTO I" in t)):
            inicio = i
        if inicio is not None and "SOBRE O TEMA" in " ".join(t.split()):
            fim = i
            break
    if inicio is None or fim is None:
        raise SystemExit("proposta não encontrada")
    return list(range(inicio, fim + 1))


def pagina_das_instrucoes(pdf) -> int:
    """Índice da página com "INSTRUÇÕES PARA A REDAÇÃO" (fora a capa).
    Em 2015 o título é só "INSTRUÇÕES:", no fim da página da proposta."""
    # 2010 (2ª aplicação): o texto da página sai "I :" + "NSTRUÇÕES" (letra inicial separada)
    for titulo in ("INSTRUÇÕES PARA A REDAÇÃO", "INSTRUÇÕES:", "NSTRUÇÕES"):
        for i, pg in enumerate(pdf.pages[1:], start=1):
            if titulo in (pg.extract_text() or "").upper():
                return i
    raise SystemExit("instruções não encontradas")


# Provas cuja página da proposta é só uma imagem escaneada (sem texto no PDF): a busca por
# palavras não funciona, então a página é dada aqui (índice base 0). A transcrição fica em ajustes.py ("_manual").
PAGINAS_FIXAS = {"2009_regular": [1],
                 # 1998-2008: a proposta divide a página com as questões; a busca por palavras não serve
                 "1998_regular": [0], "1999_regular": [0],
                 **{f"{a}_regular": [1] for a in range(2000, 2009)}}


def processar(pid: str) -> None:
    arq = caminho(pid)
    IMG.mkdir(parents=True, exist_ok=True)
    RASCUNHO.mkdir(parents=True, exist_ok=True)
    saida = []
    with pdfplumber.open(arq) as pdf:
        paginas = PAGINAS_FIXAS.get(pid) or paginas_da_proposta(pdf)
        for n, i in enumerate(paginas, start=1):
            pg = pdf.pages[i]
            saida.append(f"===== página {i + 1} do PDF (largura {pg.width:.0f}, altura {pg.height:.0f})")
            # Uma linha por linha de texto, com a altura (top) e o x inicial,
            # para achar onde começa cada texto motivador e recortar figuras.
            for ln in pg.extract_text_lines():
                saida.append(f"[{ln['top']:6.1f} x{ln['x0']:5.0f}-{ln['x1']:4.0f}] {fontes_cff.desfaz_ligaduras(ln['text'])}")
            destino = IMG / f"{pid}_p{n}"
            subprocess.run(["pdftoppm", "-png", "-r", str(DPI), "-f", str(i + 1), "-l", str(i + 1),
                            "-singlefile", str(arq), str(destino)], check=True)
    (RASCUNHO / f"{pid}.txt").write_text("\n".join(saida), encoding="utf-8")
    print(pid, "páginas", [p + 1 for p in paginas])


if __name__ == "__main__":
    for pid in sys.argv[1:] or PROVAS:
        if caminho(pid).exists():
            processar(pid)
        else:
            print(pid, "PDF ainda não baixado (rode fontes.py)")

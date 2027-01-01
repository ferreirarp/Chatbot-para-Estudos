#!/usr/bin/env python3
"""Tira a área em branco à direita das figuras das alternativas (pedido da Roberta, 01/01/2027).

    python3 scripts/aparar_alternativas.py            # só mostra o que mudaria
    python3 scripts/aparar_alternativas.py --gravar   # corta os arquivos

O recorte da prova pega a coluna inteira; quando o desenho é estreito, sobra branco à direita.
Só sai branco: o desenho e os outros lados não mudam, e rodar de novo não corta mais nada.
Rodar depois de extrair prova nova. Desfazer: git checkout dos arquivos.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from revisao_humana import RAIZ, ler_banco  # noqa: E402

FOLGA = 10    # pontos de branco que ficam à direita
MINIMO = 20   # sobra menor que isso não incomoda: o arquivo fica como está
BRANCO = 250  # mais escuro que isto (0 a 255) é desenho


def largura_util(im: Image.Image) -> int:
    """Largura até o último ponto desenhado, com a folga."""
    colunas = np.where((np.asarray(im.convert("L")) < BRANCO).any(axis=0))[0]
    return min(im.width, int(colunas[-1]) + 1 + FOLGA) if len(colunas) else im.width


def main():
    gravar, questoes, n = "--gravar" in sys.argv, set(), 0
    banco, _ = ler_banco()
    vistos = set()
    for qid, q in banco.items():
        for letra, caminho in (q.get("alternativas_imagem") or {}).items():
            if caminho in vistos:
                continue
            vistos.add(caminho)
            with Image.open(RAIZ / caminho) as im:
                im.load()
                largura = largura_util(im)
                if im.width - largura + FOLGA <= MINIMO:
                    continue
                print(f"{qid} {letra}: {im.width} -> {largura}  {caminho}")
                questoes.add(qid)
                n += 1
                if gravar:
                    im.crop((0, 0, largura, im.height)).save(RAIZ / caminho, optimize=True)
    print(f"{n} figuras em {len(questoes)} questões" + ("" if gravar else " (nada gravado)"))


if __name__ == "__main__":
    main()

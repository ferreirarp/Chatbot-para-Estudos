"""Recorta de novo uma figura cujo topo trouxe uma linha de texto (título partido ou fim de frase).
refazer(qid, bloco, linha, depois): `linha` = texto da última linha que está DENTRO da figura e deve sair dela;
`depois` = começo do texto que vem logo depois da figura no PDF (fica fora do recorte). A figura nova vai de
baixo de `linha` até cima de `depois`, na largura da coluna. Devolve o caminho do PNG (*_ed1.png), 200 dpi."""
import json, re, sys, pdfplumber
sys.path.insert(0, "scripts")
import fontes_cff  # noqa: E402  (2021: fontes sem tabela de letras)
sys.path.insert(0, "docs/status/listas")
from editar import origem

def _pdf(qid):
    ano, apl, dia, cd = qid.split("-")[:4]
    q = origem(qid); url = q["fonte"]["prova"]
    return f".cache/enem/{ano}/{url.rsplit('/', 1)[1]}", ano

def refazer(qid, bloco, linha, depois, sufixo="ed1", regex=False):
    caminho, ano = _pdf(qid)
    q = origem(qid)
    antigo = q["blocos"][bloco]["imagem"]
    novo = f"data/enem/{ano}/" + re.sub(r"(_f\d+)?\.png$", f"_{sufixo}.png", antigo)
    with pdfplumber.open(caminho) as p:
        for pg in p.pages:
            a = pg.search(linha, regex=regex)
            if not a:
                continue
            a = a[0]
            m = pg.width / 2
            esq = (a["x0"] + a["x1"]) / 2 < m  # centro da palavra (a borda pode passar do meio)
            # largura da coluna pelas palavras da mesma coluna
            col = [w for w in pg.extract_words() if (w["x1"] < m + 3 if esq else w["x0"] > m - 3)]
            x0, x1 = min(w["x0"] for w in col), max(w["x1"] for w in col)
            b = [r for r in pg.search(depois, regex=False) if r["top"] > a["bottom"] and (((r["x0"] + r["x1"]) / 2 < m) == esq)]
            if not b:
                continue
            caixa = (x0 - 1, a["bottom"] + 2, x1 + 1, b[0]["top"] - 3)
            pg.crop(caixa).to_image(resolution=200).original.convert("RGB").save(novo, optimize=True)
            return novo, [round(v, 1) for v in caixa]
    raise SystemExit(f"não achei: {linha!r} / {depois!r}")


def limpar_bordas(caminho):
    """Tira do PNG a linha vertical que separa as colunas (quando encosta na borda) e apara o branco."""
    import numpy as np
    from PIL import Image
    im = Image.open(caminho).convert("RGB"); a = np.asarray(im.convert("L")) < 128
    h, w = a.shape
    esq, dir_ = 0, w
    for x in range(min(30, w)):            # linha escura quase da altura toda, perto da borda esquerda
        if a[:, x].mean() > 0.8: esq = x + 1
    for x in range(w - 1, max(w - 31, 0), -1):
        if a[:, x].mean() > 0.8: dir_ = min(dir_, x)
    b = a[:, esq:dir_]
    cols = np.where(b.any(axis=0))[0]; rows = np.where(b.any(axis=1))[0]
    x0, x1 = esq + cols[0], esq + cols[-1] + 1; y0, y1 = rows[0], rows[-1] + 1
    im.crop((max(x0 - 4, esq), max(y0 - 4, 0), min(x1 + 4, dir_), min(y1 + 4, h))).save(caminho, optimize=True)

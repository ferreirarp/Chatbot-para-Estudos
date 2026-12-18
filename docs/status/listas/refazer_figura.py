"""Recorta de novo uma figura cujo topo trouxe uma linha de texto (título partido ou fim de frase).
refazer(qid, bloco, linha, depois): `linha` = texto da última linha que está DENTRO da figura e deve sair dela;
`depois` = começo do texto que vem logo depois da figura no PDF (fica fora do recorte). A figura nova vai de
baixo de `linha` até cima de `depois`, na largura da coluna. Devolve o caminho do PNG (*_ed1.png), 200 dpi."""
import json, re, sys, pdfplumber
sys.path.insert(0, "scripts")
import fontes_cff  # noqa: E402  (2021: fontes sem tabela de letras)
sys.path.insert(0, "docs/status/listas")
from editar import origem

def _limites(col):
    """Borda esquerda/direita da coluna: percentis 2 e 98 (ignora palavra solta na margem, como "CADERNO")."""
    xs0 = sorted(w["x0"] for w in col); xs1 = sorted(w["x1"] for w in col)
    return xs0[int(len(xs0) * 0.02)], xs1[min(len(xs1) - 1, int(len(xs1) * 0.98))]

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
            col = [w for w in pg.extract_words() if (w["x1"] - w["x0"]) < m * 0.95 and (w["x1"] < m + 3 if esq else w["x0"] > m - 3)]  # sem a marca-d'água larga
            x0, x1 = _limites(col)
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


def recortar_entre(qid, nome, acima, abaixo, regex=False, incluir_abaixo=False, apos=None):
    """Recorta a região da coluna entre o texto `acima` (fica fora) e o texto `abaixo` (fica fora, ou dentro com
    incluir_abaixo=True). `apos` (opcional): texto que precisa aparecer antes na mesma coluna (para achar a página
    certa). Salva data/enem/<ano>/img/blocos/<nome>.png e limpa as bordas. Devolve o caminho."""
    caminho, ano = _pdf(qid)
    novo = f"data/enem/{ano}/img/blocos/{nome}.png"
    with pdfplumber.open(caminho) as p:
        for pg in p.pages:
            for a in pg.search(acima, regex=regex):
                m = pg.width / 2
                esq = (a["x0"] + a["x1"]) / 2 < m
                bs = [r for r in pg.search(abaixo, regex=regex) if r["top"] > a["bottom"] and (((r["x0"] + r["x1"]) / 2 < m) == esq)]
                if not bs:
                    continue
                b = bs[0]
                col = [w for w in pg.extract_words() if (w["x1"] - w["x0"]) < m * 0.95 and (((w["x0"] + w["x1"]) / 2 < m) == esq)]  # sem a marca-d'água larga
                x0, x1 = _limites(col)
                fim = b["bottom"] + 3 if incluir_abaixo else b["top"] - 3
                pg.crop((x0 - 2, a["bottom"] + 2, x1 + 2, fim)).to_image(resolution=200).original.convert("RGB").save(novo, optimize=True)
                limpar_bordas(novo)
                return novo
    raise SystemExit(f"não achei: {acima!r} / {abaixo!r}")


def recortar_largo(qid, nome, acima, abaixo, regex=False):
    """Como recortar_entre, mas na largura da página (figura ou tabela que passa por cima das duas colunas)."""
    caminho, ano = _pdf(qid)
    novo = f"data/enem/{ano}/img/blocos/{nome}.png"
    with pdfplumber.open(caminho) as p:
        for pg in p.pages:
            for a in pg.search(acima, regex=regex):
                bs = [r for r in pg.search(abaixo, regex=regex) if r["top"] > a["bottom"]]
                if not bs:
                    continue
                ws = [w for w in pg.extract_words() if (w["x1"] - w["x0"]) < pg.width * 0.45]
                x0, x1 = _limites(ws)
                pg.crop((x0 - 2, a["bottom"] + 2, x1 + 2, bs[0]["top"] - 3)).to_image(resolution=200).original.convert("RGB").save(novo, optimize=True)
                limpar_bordas(novo)
                return novo
    raise SystemExit(f"não achei: {acima!r} / {abaixo!r}")

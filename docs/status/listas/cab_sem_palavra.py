"""Acha o número que abre cada questão nos PDFs de 1998-2005 sem a palavra "Questão".

Cada ano usa um formato ("04" em Garamond negrito em 2003, "4." em Times negrito 14 em 2004, "4" em Arial
negrito 12 em 2005...). Em vez de uma regra por ano, a função procura o estilo de letra (fonte + tamanho)
em que mais números de 1 a 63 aparecem: esse é o estilo do cabeçalho. Ficam só os números nesse estilo
(tamanho com folga de 1,2 pt), fora da capa (página 1) e do rodapé.
Usado por painel.py e comparar_pdf.py."""
import re
from collections import defaultdict

NUM = re.compile(r"\d{1,2}\.?")


def cabecalhos(pdf, nmax=63):
    """pdf: objeto pdfplumber aberto. Devolve {página: [palavra, ...]} só com os números de cabeçalho."""
    cand = []
    for ip, pg in enumerate(pdf.pages):
        if ip == 0:
            continue  # capa e instruções
        for w in pg.extract_words(extra_attrs=["size", "fontname"]):
            if NUM.fullmatch(w["text"]) and w["top"] < pg.height - 60 and 1 <= int(w["text"].rstrip(".")) <= nmax:
                cand.append((ip, w))
    if not cand:
        return {}
    estilos = defaultdict(set)
    for ip, w in cand:
        estilos[(w["fontname"], round(w["size"]))].add(int(w["text"].rstrip(".")))
    (fonte, tam), _ = max(estilos.items(), key=lambda kv: len(kv[1]))
    por_pag = defaultdict(list)
    for ip, w in cand:
        if w["fontname"] == fonte and abs(w["size"] - tam) <= 1.2:
            por_pag[ip].append(w)
    return por_pag

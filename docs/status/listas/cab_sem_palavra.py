"""Acha o número que abre cada questão nos PDFs de 1998-2005 sem a palavra "Questão".

Cada ano usa um formato ("04" em Garamond negrito em 2003, "4." em Times negrito 14 em 2004, "4" em Arial
negrito 12 em 2005...). Em vez de uma regra por ano, a função procura o estilo de letra (fonte + tamanho)
em que mais números de 1 a 63 aparecem: esse é o estilo do cabeçalho. Ficam só os números nesse estilo
(tamanho com folga de 1,2 pt), fora da capa (página 1) e do rodapé.
Só valem números na posição horizontal das colunas; número que falta pode vir em outra fonte
(2000). Em 2001 o número vem com cada dígito repetido 4 vezes (ver desdobrar).
Usado por painel.py e comparar_pdf.py."""
import re
from collections import Counter, defaultdict

NUM = re.compile(r"\d{1,2}\.?")


def desdobrar(t):
    """2001 imprime o número em "negrito falso": cada letra repetida 4 vezes ("8888" = 8, "11112222" = 12).
    Junta as repetições; texto comum volta igual."""
    if len(t) >= 4 and len(t) % 4 == 0 and all(len(set(t[i:i + 4])) == 1 for i in range(0, len(t), 4)):
        return t[::4]
    return t


def cabecalhos(pdf, nmax=63):
    """pdf: objeto pdfplumber aberto. Devolve {página: [palavra, ...]} só com os números de cabeçalho."""
    cand = []
    for ip, pg in enumerate(pdf.pages):
        if ip == 0:
            continue  # capa e instruções
        for w in pg.extract_words(extra_attrs=["size", "fontname"]):
            w = dict(w, text=desdobrar(w["text"]))
            if NUM.fullmatch(w["text"]) and w["top"] < pg.height - 60 and 1 <= int(w["text"].rstrip(".")) <= nmax:
                cand.append((ip, w))
    if not cand:
        return {}
    estilos = defaultdict(set)
    for ip, w in cand:
        estilos[(w["fontname"], round(w["size"]))].add(int(w["text"].rstrip(".")))
    (fonte, tam), _ = max(estilos.items(), key=lambda kv: len(kv[1]))
    no_estilo = [(ip, w) for ip, w in cand if w["fontname"] == fonte and abs(w["size"] - tam) <= 1.2]
    # Colunas: posições horizontais (x0) onde os cabeçalhos se repetem (3 vezes ou mais).
    # Só quando o mesmo número aparece mais de uma vez no estilo certo, fica o que está numa coluna
    # (1998: "1" e "2" soltos no texto da questão 2).
    cont = Counter(round(w["x0"]) for _, w in no_estilo)
    colunas = [x for x, n in cont.items() if n >= 3]
    na_coluna = lambda w: any(abs(w["x0"] - x) <= 3 for x in colunas)
    vezes = Counter(int(w["text"].rstrip(".")) for _, w in no_estilo)
    por_pag = defaultdict(list)
    achados = set()
    for ip, w in no_estilo:
        n = int(w["text"].rstrip("."))
        if vezes[n] == 1 or na_coluna(w):
            por_pag[ip].append(w); achados.add(n)
    # 2000: alguns números saíram em outra fonte (Courier New) no próprio PDF; aceita o mesmo tamanho na
    # mesma coluna, só para os números que ainda faltam.
    for ip, w in cand:
        n = int(w["text"].rstrip("."))
        if n not in achados and w["fontname"] != fonte and abs(w["size"] - tam) <= 1.2 and na_coluna(w):
            por_pag[ip].append(w); achados.add(n)
    for ip in por_pag:
        por_pag[ip].sort(key=lambda w: (w["x0"], w["top"]))
    return por_pag

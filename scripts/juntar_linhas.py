#!/usr/bin/env python3
"""Junta as linhas que o PDF quebrou no meio do parágrafo.

Usado por gerar_banco.py na montagem do banco: os JSONs extraídos continuam
com as quebras do PDF, então dá para desfazer (é só tirar a chamada e gerar o
banco de novo). Regra aprovada pela Roberta em 22/12/2026.

A pergunta central, para cada linha: "a primeira palavra da linha de baixo
caberia aqui, antes da margem?"
  - não caberia: quem quebrou foi a margem do PDF -> junta com espaço;
  - caberia: alguém quis quebrar ali (verso, item, fim de parágrafo) -> mantém.
Referências, títulos ("TEXTO I"), listas, tabelas, falas com travessão e
poemas têm proteção própria. Só mudam espaços e quebras; nenhuma letra muda.

No resultado, "\\n" é quebra de verdade dentro do trecho (verso, item, fala) e
"\\n\\n" separa parágrafos.
"""

from __future__ import annotations

import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

# casos que a regra não reconhece, conferidos à mão: {id: [[fim da linha, começo da seguinte], ...]}
LISTA = Path(__file__).resolve().parent.parent / "docs" / "status" / "listas" / "quebras_a_juntar.json"

# ---------------------------------------------------------------- larguras
# Largura das letras na fonte Helvetica/Arial (milésimos do tamanho da letra).
# Contar letras não serve: "mmm" ocupa quatro vezes mais que "iii".
_GRUPOS = {
    191: "'", 222: "ijl‘’‚", 260: "|¦", 278: " !,./:;I[\\]ft·ıİ", 333: "()-`r¡¨¯²³´¸¹“”„‹›",
    334: "{}", 350: "•", 355: '"', 365: "º", 370: "ª", 389: "*", 400: "°", 453: "√", 469: "^", 471: "◊",
    476: "∂", 500: "Jcksvxyz", 537: "¶", 549: "≠≤≥", 584: "+<=>~¬±×÷−", 600: "∑", 611: "FTZ¿ßø", 612: "∆",
    643: "ď", 667: "&ABEKPSVXYÞ", 722: "CDHNRUwÐĐ", 737: "©®", 778: "GOQØ", 833: "Mm", 834: "¼½¾",
    889: "%æ", 944: "Wœ", 1000: "ÆŒ—…‰™", 1015: "@", 167: "⁄",
}
LARGURA_LETRA = {c: v for v, letras in _GRUPOS.items() for c in letras}
LARGURA_PADRAO = 556  # algarismos e a maioria das minúsculas
ESPACO = 0.278
PAGINA_INTEIRA = 2.05  # a página inteira tem 2,05 vezes a largura de uma coluna


def largura(linha: str) -> float:
    """Largura da linha impressa, sem as marcas de negrito/itálico/sublinhado."""
    linha = re.sub(r"\*\*|__|\+\+", "", linha)
    # NFD separa a letra do acento ("ã" -> "a" + "~"): vale a largura da letra
    return sum(LARGURA_LETRA.get(unicodedata.normalize("NFD", c)[0], LARGURA_PADRAO) for c in linha) / 1000


def largura_da_coluna(textos: list[str], maxima: float = 36) -> float:
    """Largura da coluna da prova, medida pelas próprias linhas dela (as mais
    compridas, sem contar referências, que são impressas em letra menor).
    Linha acima de `maxima` não é de coluna: ocupa a página inteira."""
    linhas = [l for t in textos for l in t.split("\n") if len(l) > 30 and not AUTOR.match(l) and not MARCA_REF.search(l)]
    medidas = sorted(x for x in map(largura, linhas) if x < maxima)
    return medidas[int(len(medidas) * 0.93)] if medidas else 25.0


def ocupa(a: str, b: str, coluna: float) -> float:
    """Quanto da coluna a linha `a` ocuparia com a 1ª palavra de `b` junto
    (1 = cheia; acima disso a palavra não caberia)."""
    return (largura(a) + ESPACO + largura(b.split()[0])) / coluna


def pagina_inteira(linhas: list[str], coluna: float) -> bool:
    v = sorted(map(largura, linhas))
    return v[len(v) // 2] > 1.15 * coluna or v[-1] > 1.75 * coluna or (len(v) <= 3 and v[-1] > 1.6 * coluna)


# ------------------------------------------------- como reconhecer cada tipo
# "SILVA, J." / "Disponível em" / "Acesso em" / "Fonte:" começam referência
AUTOR = re.compile(
    r"^(?:[A-ZÀ-Ý][A-ZÀ-Ý'’\-]+(?: (?:[A-ZÀ-Ý][A-ZÀ-Ý'’\-]+|d[aeo]s?|e))*, (?:[A-ZÀ-Ý]\.|[A-ZÀ-Ý][a-zà-ÿ]+)"
    r"|Dispon[ií]ve(?:l|is) em|Acesso em|Fonte:)")
# "BRASIL. ...", "PLATÃO. ...": só vale se houver um fim de referência logo abaixo
AUTOR_FRACO = re.compile(
    r"^[A-ZÀ-Ý][A-ZÀ-Ý'’\-]{2,}(?: [A-ZÀ-Ý'’\-]+)*(?: e [A-ZÀ-Ý][^.,]{2,30})?[.,] \S")
FIM_REF = re.compile(
    r"(Acesso em:?.*\d{4}\.?|\((?:adaptad[oa]|fragmento|trecho|excerto)[^)]*\)\.?"
    r"|(?:1[5-9]|20)\d\d\)?[a-z]?\.?|s\.? ?[/.]? ?d\.)$", re.I)
FIM_REF_CERTO = re.compile(r"(Acesso em:?.*\d{4}\.?|\((?:adaptad[oa]|fragmento)[^)]*\)\.?)$", re.I)
# pedaços típicos do meio de uma referência: "São Paulo: Global", "n. 3", "jan. 2010"
MARCA_REF = re.compile(
    r"^[A-ZÀ-Ý][^:]{2,45}: \S|\b(n|v|p|ed|vol|nº|N°|t)\.? ?\d|(adaptado|fragmento)|Dispon[ií]vel|Acesso em"
    r"|\b(jan|fev|mar|abr|jun|jul|ago|set|out|nov|dez)\. \d{4}|(1[5-9]|20)\d\d\.?$")
TITULO = re.compile(r"^(TEXTO|Texto|FIGURA|Figura|QUADRO|TABELA|GRÁFICO)\s+([IVX]+|\d+|[A-E])\b.{0,3}$")
# item de lista ("•", "I -", "2.", "a)", "Etapa 1:") ou fala ("— ")
ITEM = re.compile(
    r"^(•|▪|·|\*\s|\(?[IVX]{1,4}\s?[.\-–—)]\s|\(?\d{1,2}[.)ºª]\s|[a-eA-E]\)\s|[-–—]\s?\S"
    r"|(?:Etapa|Passo|Fase|Regra|Opção|Proposta|Plano)\s+\w+\s?[:–—-])")
FIM_FRASE = re.compile(r"[.:;?!…][\"”’')\]]*$")


def referencia(linha: str) -> bool:
    return bool(AUTOR.match(linha) or MARCA_REF.search(linha) or FIM_REF.search(linha))


def linha_de_tabela(linha: str) -> bool:
    if re.match(r"—\s", linha):
        return False  # fala curta ("— O quê?")
    partes = linha.split()
    return len(partes) >= 2 and sum(bool(re.search(r"\d", p)) or len(p) < 2 for p in partes) >= 0.6 * len(partes)


def separador(a: str, b: str) -> str:
    """O que vai entre duas linhas juntadas: espaço; ou nada depois de hífen
    ("guarda-" + "chuva") e no meio de endereço de site."""
    if re.search(r"[A-Za-zÀ-ÿ]-$", a) and re.match(r"[A-Za-zÀ-ÿ]", b):
        return ""
    ultima = a.split()[-1]
    if re.search(r"https?:|www\.", ultima) and (
            re.search(r"[/\-_=?&]$", ultima) or (ultima.endswith(".") and re.match(r"[a-z]", b))):
        return ""
    return " "


# ------------------------------------------------------------------- a regra
def juntar(texto: str, coluna: float) -> str:
    """Texto com as linhas do mesmo parágrafo juntadas."""
    # linha mais larga que a página: o texto já está corrido (corrigido à mão). Referência não
    # conta: em letra miúda, na largura da página inteira, ela também passa dessa medida.
    if any(largura(l) > 2.4 * coluna and not referencia(l) for l in texto.split("\n")):
        return texto
    paragrafos: list[list[str]] = []
    for par in re.split(r"\n\s*\n", texto.strip("\n")):
        linhas = [l.strip() for l in par.split("\n") if l.strip()]
        if not linhas:
            continue
        if paragrafos and _linha_em_branco_falsa(paragrafos[-1], linhas[0], coluna):
            paragrafos[-1] += linhas
        else:
            paragrafos.append(linhas)
    return "\n\n".join(_juntar_paragrafo(p, coluna) for p in paragrafos)


def _linha_em_branco_falsa(anterior: list[str], b: str, coluna: float) -> bool:
    """Linha em branco no meio de uma frase: "...a margem / (vazia) / do rio"."""
    a = anterior[-1]
    cheia = coluna * PAGINA_INTEIRA if pagina_inteira(anterior, coluna) else coluna
    return bool(
        re.match(r"[a-zà-ÿ]", b) and re.search(r"[a-zà-ÿ,]$", a)
        and 0.85 < ocupa(a, b, cheia) < 1.35 and largura(a) <= 1.1 * cheia and not linha_de_tabela(a)
        and all(largura(x) > 0.75 * cheia for x in anterior[-3:]))


def _tipos(L: list[str], coluna: float) -> list[str]:
    """Tipo de cada linha: "Ri" = começo de referência, "R" = continuação da
    referência, "T" = título, "N" = texto normal."""
    n, tipos, i = len(L), ["N"] * len(L), 0
    while i < n:
        linha = L[i]
        if TITULO.match(linha):
            tipos[i] = "T"
            i += 1
            continue
        inicio = None
        # "COI. A partir..." no meio da frase não é autor: a linha de cima está cheia e sem ponto final
        meio = i > 0 and tipos[i - 1] == "N" and not FIM_FRASE.search(L[i - 1]) and ocupa(L[i - 1], linha, coluna) > 0.88
        if AUTOR.match(linha) or (
                AUTOR_FRACO.match(linha) and not meio and any(FIM_REF.search(x) for x in L[i:i + 4])):
            inicio = i
        elif (re.search(r"Dispon[ií]vel em:|Acesso em:", linha) or FIM_REF_CERTO.search(linha)
              or (largura(linha) > 1.12 * coluna and not pagina_inteira(L, coluna))):
            # referência que não começa por autor: volta até a linha que vem depois de um ponto final
            for j in range(i, max(-1, i - 4), -1):
                if tipos[j] != "N":
                    break
                if j == 0 or tipos[j - 1] != "N" or FIM_FRASE.search(L[j - 1]):
                    inicio = j
                    break
            if inicio is None and re.match("Dispon|Acesso", linha):
                inicio = i
        if inicio is None:
            i += 1
            continue
        tipos[inicio] = "Ri"
        for j in range(inicio + 1, i + 1):
            tipos[j] = "R"
        while i + 1 < n and _referencia_continua(L, i):
            i += 1
            tipos[i] = "R"
        i += 1
    return tipos


def _referencia_continua(L: list[str], i: int) -> bool:
    """A linha i+1 ainda é da mesma referência que a linha i?"""
    a, b = L[i], L[i + 1]
    if b[0] == "•":
        return False
    if re.match(r"(Acesso|Dispon|\((?:adapt|frag))", b):
        return True
    if FIM_REF.search(a) and not re.match(r"[a-z\d]", b):
        return False
    if TITULO.match(b) or (AUTOR.match(b) and FIM_FRASE.search(a) and not a.endswith(";")):
        return False
    if re.search(r"[.)\"”]$", a) and not re.search(r"\b(In|et al|Org|Orgs|[A-Z])\.\)?$", a) and not MARCA_REF.search(b):
        # a linha de cima terminou e a de baixo não parece referência: só
        # continua se a linha seguinte parecer o fim dela
        return bool(i + 2 < len(L) and re.search(r"(\d{4}|\)|[A-Z]\w+)\.$", L[i + 2]) and MARCA_REF.search(L[i + 2]))
    return True


def _juntar_paragrafo(L: list[str], coluna: float) -> str:
    """Separa o parágrafo em trechos (texto, título, referência) e junta cada um."""
    trechos: list[tuple[str, list[str]]] = []
    for linha, tipo in zip(L, _tipos(L, coluna)):
        if trechos and (tipo == "R" or (tipo == "N" and trechos[-1][0] == "N")):
            trechos[-1][1].append(linha)
        else:
            trechos.append((tipo, [linha]))
    prontos = []
    for tipo, linhas in trechos:
        if tipo in ("R", "Ri"):
            prontos.append(_juntar_tudo(linhas))
        elif tipo == "T":
            prontos.append(linhas[0])
        else:
            cheia = coluna * PAGINA_INTEIRA if pagina_inteira(linhas, coluna) else coluna
            prontos.append(_juntar_texto(linhas, cheia))
    return "\n\n".join(prontos)


def _juntar_tudo(linhas: list[str]) -> str:
    r = linhas[0]
    for b in linhas[1:]:
        r += separador(r, b) + b
    return r


def _juntar_texto(L: list[str], coluna: float) -> str:
    n = len(L) - 1  # quantidade de quebras
    if n == 0:
        return L[0]
    medidas = [largura(l) for l in L]
    maior = max(medidas)
    ocup = [ocupa(L[i], L[i + 1], coluna) for i in range(n)]
    # a linha de baixo continua a frase: começa com minúscula e a de cima não terminou
    continua = [bool(re.match(r"[a-zà-ÿ(]", L[i + 1])) and not FIM_FRASE.search(L[i]) for i in range(n)]

    # texto ao lado de figura: as linhas enchem uma coluna mais estreita
    if n >= 3 and maior < coluna * 0.93:
        estreita = [ocupa(L[i], L[i + 1], maior) for i in range(n)]
        cheias = sorted(medidas[:-1])[n // 2] >= 0.86 * maior
        pontuadas = sum(bool(re.search(r"[,.;:!?…]$", l)) for l in L[:-1])
        if (maior >= 0.5 * coluna and cheias and pontuadas <= 0.3 * n
                and sum(x < 0.88 for x in estreita) <= 0.25 * n and sum(continua) >= 0.5 * n):
            ocup = estreita

    # poema: a maioria dos versos acaba bem antes da margem...
    poema = n >= 2 and sum(x < 0.9 for x in ocup) >= 0.6 * n and sum(x < 0.8 for x in ocup) >= 0.4 * n
    # ...ou quase toda linha começa com maiúscula sem a anterior ter terminado (versos longos)
    maiusculas = sum(bool(re.match(r"[“\"‘(—–-]?\s?[A-ZÀ-Ý]", l)) for l in L)
    soltas = sum(bool(re.match(r"[A-ZÀ-Ý]", L[i + 1])) and not re.search(r"[.!?…:][\"”’')\]]*$", L[i]) for i in range(n))
    if n >= 3 and maiusculas >= 0.8 * len(L) and soltas >= 0.3 * n:
        poema = True
    if sum(bool(ITEM.match(l)) for l in L) >= 2:
        poema = False  # lista ou diálogo

    r = L[0]
    for i in range(n):
        a, b, o = L[i], L[i + 1], ocup[i]
        terminou = bool(FIM_FRASE.search(a))
        if (linha_de_tabela(a) or (linha_de_tabela(b) and largura(b) < 0.7 * coluna)) and o < 0.9:
            s = "\n"
        elif ITEM.match(b) and (terminou or o < 0.85):
            s = "\n" if b[0] in "•–-" else "\n\n"
        elif "→" in a and "→" in b:  # equações químicas, uma por linha
            s = "\n"
        elif poema:
            s = separador(a, b) if continua[i] and o > 0.95 else "\n"
        elif continua[i]:
            s = separador(a, b) if o > 0.6 else "\n"
        elif terminou:
            s = "\n\n" if o < 0.88 else separador(a, b)
        else:  # título ou rótulo sozinho na linha
            s = separador(a, b) if o > 0.8 else "\n\n"
        r += s + b
    return r


# ------------------------------------------------------- aplicação no banco
def juntar_da_lista(texto: str, pares: list[list[str]], usados: set[int]) -> str:
    """Junta as quebras da lista conferida; anota em `usados` os pares achados."""
    for i, (a, b) in enumerate(pares):
        texto, n = re.subn(re.escape(a) + r"\n+" + re.escape(b), lambda _: a + separador(a, b) + b, texto)
        if n:
            usados.add(i)
    return texto


def juntar_no_banco(banco: list[dict], textos_base: dict) -> int:
    """Aplica a regra às questões e aos textos-base do ENEM. Devolve quantos
    textos mudaram.

    Ficam de fora: blocos com estilo próprio (poema numerado, tabela etc.), as
    questões autorais e o que já tem "corrido": true. Essa marca é posta aqui
    em cada bloco juntado; quando uma correção à mão copia o bloco para
    edicoes.json, a marca vai junto e a regra não mexe nele de novo."""
    por_prova = defaultdict(list)  # prova -> [(id, dono do texto, nome do campo)]
    for id_, dono in [(q["id"], q) for q in banco] + list(textos_base.items()):
        if not re.match(r"\d{4}-", id_):
            continue
        prova = re.sub(r"-[QT]\d+.*$", "", id_)
        por_prova[prova] += [(id_, b, "texto") for b in dono.get("blocos") or [] if b.get("texto")]
        if dono.get("enunciado"):
            por_prova[prova].append((id_, dono, "enunciado"))
    lista = {k: v for k, v in json.loads(LISTA.read_text(encoding="utf-8")).items() if not k.startswith("_")}
    usados = defaultdict(set)
    mudaram = 0
    for campos in por_prova.values():
        # o enunciado de questão com blocos repete o texto deles: não entra na medida
        # 2020 digital: uma coluna só, da largura da página (linhas de ~42); com o limite de 36 a medida saía errada
        maxima = 60 if any("-digital-" in id_ for id_, _, _ in campos) else 36
        coluna = largura_da_coluna([d[c] for _, d, c in campos if c == "texto" or not d.get("blocos")], maxima)
        for id_, dono, campo in campos:
            if dono.get("estilo") or dono.get("corrido"):
                continue
            novo = juntar_da_lista(juntar(dono[campo], coluna), lista.get(id_, []), usados[id_])
            if novo == dono[campo]:
                continue
            if "".join(novo.split()) != "".join(dono[campo].split()):
                raise ValueError(f"juntar_linhas mudou letras do texto: {dono[campo][:80]!r}")
            dono[campo] = novo
            mudaram += 1
            if campo == "texto":
                dono["corrido"] = True
    ids = {q["id"] for q in banco} | set(textos_base)
    for id_, pares in lista.items():
        for i, par in enumerate(pares):
            if id_ in ids and i not in usados[id_]:
                print(f"  aviso: {LISTA.name}: {id_}: quebra não encontrada: {par}")
    return mudaram

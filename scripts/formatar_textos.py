#!/usr/bin/env python3
"""Formata títulos, subtítulos, referências, negrito, itálico e parágrafos das questões do ENEM.

Usado por gerar_banco.py na montagem do banco, depois de juntar_linhas.py. O que é
título, subtítulo ou referência vem de data/enem/formatacao/, lido dos PDFs do Inep por
formatacao_pdf.py. Os JSONs extraídos não mudam: para desfazer, basta tirar a chamada
em gerar_banco.py e gerar o banco de novo.

Cada trecho é procurado no texto do banco e vira um bloco com o estilo que a página já
conhece (centro, titulo, fonte, legenda), com **negrito** e __itálico__ onde o PDF tem.
Só mudam marcas, espaços e quebras; se uma letra mudasse, o script pararia com erro.
Quando o trecho não é achado com certeza, o texto fica como está e o caso vai para
docs/status/listas/formatacao_duvidas.json.
"""

from __future__ import annotations

import json
import re
import unicodedata
from itertools import groupby
from collections import Counter
from pathlib import Path

from juntar_linhas import ITEM, LISTA, separador

RAIZ = Path(__file__).resolve().parent.parent
FORMATACAO = RAIZ / "data" / "enem" / "formatacao"
DUVIDAS = RAIZ / "docs" / "status" / "listas" / "formatacao_duvidas.json"
MARCA = re.compile(r"\*\*|__|\+\+")


def conta(c: str) -> bool:
    """Letra ou algarismo que serve para comparar PDF e banco. Índice e expoente ("CO₂",
    "m²") ficam de fora: no PDF eles saem em outra linha."""
    return c.isalnum() and unicodedata.category(c) != "No"


# ------------------------------------------------------ marcas de negrito e itálico
def marcar(texto: str, estilos: list[tuple[bool, bool]]) -> str:
    """Põe ** e __ no texto. `estilos` tem (negrito, itálico) de cada letra ou algarismo.
    A marca vai por palavra; pontuação nas pontas do trecho fica fora, a não ser
    quando ele é a linha inteira. Cada linha
    fecha as suas marcas, porque a página não lê marca que atravessa a quebra."""
    if MARCA.search(texto):
        return texto
    k, linhas = 0, []
    for linha in texto.split("\n"):
        palavras = []
        for palavra in linha.split():
            n = sum(conta(c) for c in palavra)
            letras = estilos[k:k + n]
            k += n
            # palavra com pedaços em fontes diferentes: vale a da maioria das letras
            palavras.append([palavra, max(set(letras), key=letras.count) if letras else None])
        for i, (_, e) in enumerate(palavras):
            if e is None:  # só sinais ("–", "&"): como as vizinhas, se forem iguais
                antes = next((x for _, x in reversed(palavras[:i]) if x), (False, False))
                depois = next((x for _, x in palavras[i + 1:] if x), (False, False))
                palavras[i][1] = (antes[0] and depois[0], antes[1] and depois[1])
        linhas.append(_envolver(palavras, 0))
    return "\n".join(linhas)


def _envolver(palavras: list, qual: int, linha_inteira: bool = True) -> str:
    """Negrito por fora (qual=0) e itálico por dentro (qual=1)."""
    if qual == 2:
        return " ".join(p for p, _ in palavras)
    partes = []
    for ligado, grupo in groupby(palavras, key=lambda x: x[1][qual]):
        grupo = list(grupo)
        inteira = linha_inteira and len(grupo) == len(palavras)
        t = _envolver(grupo, qual + 1, inteira)
        if ligado and inteira:
            t = ("**", "__")[qual] + t + ("**", "__")[qual]  # a linha inteira: com a pontuação
        elif ligado:
            ini, meio, fim = re.match(r"([(\[“\"‘]*)(.*?)([.,;:)\]”\"’]*)$", t, re.S).groups()
            # aspas e parênteses que abrem e fecham dentro do trecho ficam dentro dele
            if ini and not fim or not ini and re.search(r"[)\]”\"’]", fim):
                corte = len(fim) - len(fim.lstrip(")]”\"’")) if not ini else 0
                ini, meio, fim = ("", meio + fim[:corte], fim[corte:]) if not ini else ("", ini + meio, fim)
            marca = ("**", "__")[qual]
            t = f"{ini}{marca}{meio}{marca}{fim}" if meio else t
        partes.append(t)
    return " ".join(partes)


def ler_marcas(texto: str) -> tuple[str, list[tuple[bool, bool]]]:
    """O contrário de marcar(): texto sem marcas e o estilo de cada letra."""
    limpo, estilos, n, i = "", [], False, False
    for pedaco in re.split(r"(\*\*|__)", texto):
        if pedaco == "**":
            n = not n
        elif pedaco == "__":
            i = not i
        else:
            limpo += pedaco
            estilos += [(n, i)] * sum(conta(c) for c in pedaco)
    return limpo, estilos


# ------------------------------------------------------ achar o trecho no banco
def _normal(c: str) -> str:
    return unicodedata.normalize("NFKD", c)[0].lower()


def indice(texto: str) -> tuple[str, list[int]]:
    """Só letras e algarismos, sem acento e em minúsculas, com a posição de cada um."""
    pos = [i for i, c in enumerate(texto) if conta(c)]
    return "".join(_normal(texto[i]) for i in pos), pos


def localizar(texto: str, procurado: str, inicio: int, titulo: bool) -> tuple[int, int] | None:
    """(começo, fim) do trecho em `texto`, a partir de `inicio`; None se não der certeza.
    As pontas têm de cair em espaço ou quebra. Título tem de começar uma linha."""
    chave = indice(procurado)[0]
    letras, pos = indice(texto)
    if len(chave) < 3:
        return None
    k = letras.find(chave)
    while k >= 0:
        a, b = pos[k], pos[k + len(chave) - 1] + 1
        while a > 0 and not texto[a - 1].isspace() and not texto[a - 1].isalnum():
            a -= 1
        while b < len(texto) and not texto[b].isspace() and not texto[b].isalnum():
            b += 1
        sinais = re.search(r"\W*$", procurado).group()  # "... do país, em %"
        if texto.startswith(sinais, pos[k + len(chave) - 1] + 1):
            b = max(b, pos[k + len(chave) - 1] + 1 + len(sinais.rstrip()))
        solto = (a == 0 or texto[a - 1].isspace()) and (b == len(texto) or texto[b].isspace())
        comeca_linha = a == 0 or not texto[inicio:a].strip() or "\n" in texto[len(texto[:a].rstrip()):a]
        if a >= inicio and solto and (comeca_linha or not titulo):
            return a, b
        k = letras.find(chave, k + 1)
    return None


# ------------------------------------------------------ formatar uma questão
def _novo_texto(original: str, trecho: dict) -> str:
    """Texto do banco com a quebra e as marcas do PDF. As letras são as do banco."""
    limpo, estilos = ler_marcas(trecho.get("texto", ""))
    if trecho["tipo"] == "fonte":
        partes = original.split("\n")
        texto = ""
        for p in filter(None, (x.strip() for x in partes)):
            texto = texto + separador(texto, p) + p if texto else p
    else:
        # quebras do PDF: contadas em letras, para valer mesmo com pontuação diferente
        cortes, n = set(), 0
        for linha in limpo.split("\n")[:-1]:
            n += sum(conta(c) for c in linha)
            cortes.add(n)
        texto, n = "", 0
        for palavra in original.split():
            texto += ("" if not texto else "\n" if n in cortes else " ") + palavra
            n += sum(conta(c) for c in palavra)
    if trecho["tipo"] == "titulo":
        return texto  # esse estilo já é negrito na página
    return marcar(texto, estilos)


def quebrar_versos(original: str, do_pdf: str) -> str:
    """Põe a quebra onde o PDF começa um verso e tira a do meio do verso. O resto dos
    espaços fica como no banco (a linha vazia entre estrofes, por exemplo)."""
    cortes, n = set(), 0
    for linha in do_pdf.split("\n"):
        n += sum(conta(c) for c in linha)
        cortes.add(n)
    texto, n, feito = "", 0, None  # feito = último corte já quebrado
    for pedaco in re.split(r"(\s+)", original):
        if pedaco.isspace():
            # depois do "•" ainda não veio letra nenhuma: é o mesmo corte, não quebra de novo
            if n in cortes and "\n" not in pedaco and n != feito:
                pedaco = "\n"
            elif n not in cortes and "\n" in pedaco:
                pedaco = " "
            if "\n" in pedaco:
                feito = n
        texto += pedaco
        n += sum(conta(c) for c in pedaco)
    return texto


def _so_letras(texto: str) -> str:
    return "".join(re.sub(r"\*\*|__", "", texto).split())


def continua_a_frase(texto: str, fim: int, titulo: str, quebras: list[dict]) -> bool:
    """O título do PDF está dentro da figura e o que se achou no texto é só a mesma palavra
    no começo da frase ("GOAL has worked...", 2020 digital D1 Q001)? Compara o que vem
    depois, na mesma linha, com o que vem depois do título no PDF."""
    resto = texto[fim:].split("\n")[0]
    chave, seguinte = indice(titulo)[0], indice(resto)[0][:12]
    depois = [q["depois"] for q in quebras if q["antes"] == chave[-12:]]
    return bool(seguinte and depois) and not any(d.startswith(seguinte) or seguinte.startswith(d) for d in depois)


def formatar_blocos(blocos: list[dict], trechos: list[dict], quebras: list[dict] = ()) -> tuple[list[dict], list[dict], int]:
    """(blocos novos, trechos não achados, quantos foram aplicados)."""
    blocos = [dict(b) for b in blocos]
    for t in trechos:
        if t["tipo"] == "versos":
            for b in blocos:
                lugar = b.get("texto") and not b.get("estilo") and localizar(b["texto"], t["texto"], 0, True)
                if lugar:
                    a, z = lugar
                    b["texto"] = b["texto"][:a] + quebrar_versos(b["texto"][a:z], t["texto"]) + b["texto"][z:]
                    b["corrido"] = True
                    break
    trechos = [t for t in trechos if t["tipo"] != "versos"]
    faltam, feitos, onde, ini = [], 0, 0, 0
    achados: dict[int, list] = {}
    for t in trechos:
        procurado = ler_marcas(t["texto"])[0]
        lugar = None
        for i in range(onde, len(blocos)):
            b = blocos[i]
            if b.get("tipo") != "texto" or not b.get("texto"):
                continue
            lugar = localizar(b["texto"], procurado, ini if i == onde else 0, t["tipo"] in ("centro", "titulo"))
            if lugar and t["tipo"] in ("centro", "titulo") and continua_a_frase(b["texto"], lugar[1], procurado, quebras):
                lugar = None
            if lugar:
                break
        if not lugar:
            faltam.append(t)
            continue
        onde, ini = i, lugar[1]
        a, z = lugar
        # bloco já formatado à mão ou trecho com marca própria: fica como está
        if b.get("estilo") or MARCA.search(b["texto"][a:z]) or b["texto"][:a].count("**") % 2:
            continue
        achados.setdefault(i, []).append((a, z, t))
    saida = []
    for i, b in enumerate(blocos):
        if i not in achados:
            saida.append(b)
            continue
        texto, fim, partes = b["texto"], 0, []
        resto = {k: v for k, v in b.items() if k != "texto"}
        for a, z, t in achados[i]:
            if texto[fim:a].strip():
                partes.append(dict(resto, texto=texto[fim:a].strip(), corrido=True))
            novo = _novo_texto(texto[a:z], t)
            partes.append({"tipo": "texto", "estilo": t["tipo"], "texto": novo, "corrido": True})
            fim, feitos = z, feitos + 1
        if texto[fim:].strip():
            partes.append(dict(resto, texto=texto[fim:].strip(), corrido=True))
        if _so_letras("".join(p["texto"] for p in partes)) != _so_letras(texto):
            raise ValueError(f"formatar_textos mudou letras do texto: {texto[:80]!r}")
        saida += partes
    return saida, faltam, feitos


# ------------------------------------------------------ negrito e itálico no meio do texto
ESTILO = {"negrito": (True, False), "italico": (False, True), "negrito e italico": (True, True)}
NADA = (False, False)


def _lugares(letras: str, e: dict) -> list[tuple[int, int, int]]:
    """Onde o realce aparece em `letras`: [(posição, lados que conferem, letras vizinhas iguais)].
    Um lado confere quando todas as letras vizinhas são iguais ou o texto acaba ali."""
    chave, saida = indice(e["texto"])[0], []
    k = letras.find(chave) if chave else -1
    while k >= 0:
        antes, depois = letras[:k][-len(e["antes"]):] if e["antes"] else "", letras[k + len(chave):][:len(e["depois"])]
        iguais_a = next((n for n, (x, y) in enumerate(zip(antes[::-1], e["antes"][::-1])) if x != y), min(len(antes), len(e["antes"])))
        iguais_d = next((n for n, (x, y) in enumerate(zip(depois, e["depois"])) if x != y), min(len(depois), len(e["depois"])))
        lados = (iguais_a == len(antes)) + (iguais_d == len(depois))
        saida.append((k, lados, iguais_a + iguais_d))
        k = letras.find(chave, k + 1)
    return saida


def achar_realce(textos: list[str], e: dict) -> tuple[int, int] | None:
    """(qual texto, posição em letras), só quando há um único lugar que confere."""
    n = len(indice(e["texto"])[0])
    achados = [(lados, iguais, i, k) for i, t in enumerate(textos) for k, lados, iguais in _lugares(t, e)]
    certos = [x for x in achados if x[0] == 2 and (x[1] >= 8 or n + x[1] >= 12 or n + x[1] == len(textos[x[2]]))]
    if not certos:  # um lado difere (figura, índice ou número no meio): o outro tem de bastar
        certos = [x for x in achados if x[1] >= 12]
    if not certos:
        return None
    melhor = max(x[1] for x in certos)
    certos = [x for x in certos if x[1] == melhor]
    return certos[0][2:] if len(certos) == 1 else None


def _em_linhas(e: dict) -> list[dict]:
    """Realce de várias linhas do PDF separado linha a linha, cada uma com a sua vizinhança."""
    linhas = e["texto"].split("\n")
    chaves = [indice(l)[0] for l in linhas]
    return [dict(e, texto=l, antes=(e["antes"] + "".join(chaves[:i]))[-20:], depois=("".join(chaves[i + 1:]) + e["depois"])[:20])
            for i, l in enumerate(linhas)] if len(linhas) > 1 else []


def realcar(texto: str, estilos: list[tuple[bool, bool]]) -> str:
    """Põe ** e __ nas letras com realce, sem mexer em mais nada (nem em espaços).
    Linha que já tem marca, ou lacuna "____", fica como está."""
    saida, k = [], 0
    for linha in texto.split("\n"):
        n = sum(conta(c) for c in linha)
        letras = iter(estilos[k:k + n])
        k += n
        por_letra = [next(letras) if conta(c) else None for c in linha]
        if MARCA.search(linha) or not any(e and any(e) for e in por_letra):
            saida.append(linha)
            continue
        # palavra com mais de 3 letras é realçada inteira ou não é; nas curtas vale letra a letra ("pK")
        for w in re.finditer(r"[^\W\d_]{4,}", linha):
            dentro = [e for e in por_letra[w.start():w.end()] if e]
            maioria = max(sorted(set(dentro)), key=dentro.count) if dentro else NADA
            por_letra[w.start():w.end()] = [maioria if e else None for e in por_letra[w.start():w.end()]]
        # sinal ou espaço entre duas letras com o mesmo realce fica dentro dele
        posicoes = [i for i, e in enumerate(por_letra) if e]
        trechos = []  # [começo, fim, estilo]
        for i in posicoes:
            if trechos and trechos[-1][2] == por_letra[i]:
                trechos[-1][1] = i + 1
            else:
                trechos.append([i, i + 1, por_letra[i]])
        if len(trechos) == 1:  # a linha inteira: com a pontuação das pontas
            trechos[0][:2] = len(linha) - len(linha.lstrip()), len(linha.rstrip())
        nova, fim = "", 0
        for a, b, e in trechos:
            if any(e):
                # aspas ou parênteses que abrem dentro do realce fecham dentro dele, e vice-versa
                for abre, fecha in ("()", "[]", "“”", "‘’"):
                    dentro = linha[a:b]
                    if dentro.count(abre) > dentro.count(fecha) and linha[b:b + 1] == fecha:
                        b += 1
                    elif dentro.count(fecha) > dentro.count(abre) and a > fim and linha[a - 1] == abre:
                        a -= 1
                marca = "**" * e[0] + "__" * e[1]
                nova += linha[fim:a] + marca + linha[a:b] + marca[::-1]
                fim = b
        saida.append(nova + linha[fim:])
    novo = "\n".join(saida)
    if re.sub(r"\*\*|__", "", novo) != re.sub(r"\*\*|__", "", texto):
        raise ValueError(f"realcar mudou o texto: {texto[:80]!r}")
    return novo


def aplicar_enfases(blocos: list[dict], alternativas: dict, realces: list[dict]) -> tuple[int, int, list[dict]]:
    """Marca os realces nos blocos e nas alternativas (muda os dois no lugar).
    Devolve (quantos nos blocos, quantos nas alternativas, os que ficaram em dúvida)."""
    # lugares: blocos de texto primeiro, depois as alternativas
    donos = [(b, "texto") for b in blocos if b.get("tipo") == "texto" and b.get("texto")]
    n_blocos = len(donos)
    donos += [(alternativas, L) for L in sorted(alternativas or {}) if alternativas[L]]
    textos = [indice(d[k])[0] for d, k in donos]
    estilos = [[NADA] * len(t) for t in textos]
    feitos, faltam = [0, 0], []

    def tentar(e):
        if e.get("alt"):
            faixa = [i for i in range(n_blocos, len(donos)) if donos[i][1] == e["alt"]]
        else:
            faixa = list(range(n_blocos))
        lugar = achar_realce([textos[i] for i in faixa], e)
        if not lugar:
            return False
        i, k = faixa[lugar[0]], lugar[1]
        n = len(indice(e["texto"])[0])
        if donos[i][0].get("estilo"):
            return True  # título, referência ou legenda: já formatado
        estilos[i][k:k + n] = [ESTILO[e["tipo"]]] * n
        feitos[i >= n_blocos] += 1
        return True

    for e in realces:
        if tentar(e):
            continue
        for parte in _em_linhas(e) or [e]:
            if parte is not e and tentar(parte):
                continue
            # só é dúvida se alguma letra vizinha também confere; senão a palavra é de uma figura
            # (rótulo de gráfico, por exemplo) e só por acaso aparece também no texto
            onde = [t for i, t in enumerate(textos) if (i >= n_blocos) == bool(e.get("alt")) and not donos[i][0].get("estilo")]
            if any(iguais >= 4 for t in onde for _, _, iguais in _lugares(t, parte)):
                faltam.append(parte)
    for (d, k), est in zip(donos, estilos):
        if any(map(any, est)):
            d[k] = realcar(d[k], est)
    return feitos[0], feitos[1], faltam


# ------------------------------------------------------ parágrafos, falas, versos e estrofes
def aplicar_quebras(texto: str, quebras: list[dict], juntadas: list[list[str]]) -> tuple[str, int]:
    """Põe no texto as quebras do PDF que se perderam. Devolve (texto, quantas mudaram).
    Só troca espaço por quebra, ou uma quebra por outra; `juntadas` são os pares que alguém
    conferiu e mandou juntar (quebras_a_juntar.json): ali não se quebra de novo."""
    letras, pos = indice(texto)
    proibidas = [(indice(a)[0][-12:], indice(b)[0][:12]) for a, b in juntadas]
    trocas = {}
    vezes = Counter((q["antes"] + q["depois"], q["sinais"]) for q in quebras)
    ja = Counter()
    for q in quebras:
        chave = q["antes"] + q["depois"]
        lugares = [m.start() for m in re.finditer(f"(?={chave})", letras)]
        ja[chave, q["sinais"]] += 1
        # verso repetido: vale quando se repete tantas vezes no texto quanto no PDF, na mesma ordem
        if not lugares or len(lugares) != vezes[chave, q["sinais"]]:
            continue
        k = lugares[ja[chave, q["sinais"]] - 1]
        if any(
                a and b and q["antes"].endswith(a[-len(q["antes"]):]) and q["depois"].startswith(b[:len(q["depois"])]) for a, b in proibidas):
            continue
        n = k + len(q["antes"])
        a, b = pos[n - 1] + 1, pos[n]
        vaos = [m for m in re.finditer(r"\s+", texto[a:b])]
        if len(vaos) > 1:  # sinais dos dois lados (". •"): vale o vão que vem depois dos sinais da linha de cima
            ate = lambda m: "".join(texto[a:a + m.start()].split())
            vaos = [m for m in vaos if ate(m) == q["sinais"] or (q["sinais"] and ate(m).endswith(q["sinais"]))]
        if len(vaos) != 1:
            continue
        atual, quer = vaos[0].group(), None
        if "\n" not in atual:
            resto = re.sub(r"^[*_+]+", "", texto[a + vaos[0].end():])
            item = ITEM.match(resto) and resto[0] not in "•–-"  # itens ficam separados como em juntar_linhas
            quer = "\n\n" if q["tipo"] == "paragrafo" or q.get("espaco") or (q["tipo"] == "linha" and item) else "\n"
        elif q["tipo"] == "verso" and atual.count("\n") > 1 and not q.get("espaco"):
            quer = "\n"
        elif q["tipo"] != "linha" and atual.count("\n") == 1 and q.get("espaco"):
            quer = "\n\n"
        if quer:
            trocas[a + vaos[0].start(), a + vaos[0].end()] = quer
    novo, fim = "", 0
    for (a, b), quer in sorted(trocas.items()):
        novo += texto[fim:a] + quer
        fim = b
    novo += texto[fim:]
    if "".join(novo.split()) != "".join(texto.split()):
        raise ValueError(f"aplicar_quebras mudou letras do texto: {texto[:80]!r}")
    return novo, len(trocas)


# ------------------------------------------------------ poema verso a verso, como no PDF
RECUO = "\u2003"  # espaço da largura de 1 "em": no começo da linha, é o recuo que a página mostra


def aplicar_poema(blocos: list[dict], poema: dict) -> list[dict]:
    """Deixa o poema com as linhas, os recuos e as estrofes do PDF. Só mudam espaços e quebras.
    Bloco com formatação feita à mão (estilo) não é tocado; poema não achado para com erro."""
    linhas = poema["linhas"]
    chave = indice("".join(l["texto"] for l in linhas))[0]
    for i, b in enumerate(blocos):
        texto = b.get("texto") or ""
        letras, pos = indice(texto)
        k = letras.find(chave)
        if k < 0:
            continue
        if b.get("estilo"):
            return blocos
        a, z = pos[k], pos[k + len(chave) - 1] + 1
        while a > 0 and not texto[a - 1].isspace():
            a -= 1
        if texto[:a].rstrip(" ").endswith("—"):  # a fala começa no travessão
            a = texto[:a].rindex("—")
        while z < len(texto) and not texto[z].isspace():
            z += 1
        cortes, n = {}, 0
        for l, seguinte in zip(linhas, linhas[1:]):
            n += sum(conta(c) for c in l["texto"])
            cortes[n] = ("\n\n" if seguinte.get("espaco") else "\n") + RECUO * seguinte.get("recuo", 0)
        novo, n, feito = RECUO * linhas[0].get("recuo", 0), 0, None
        for pedaco in re.split(r"(\s+)", texto[a:z]):
            if pedaco.isspace():
                # depois do "—" ainda não veio letra nenhuma: é o mesmo corte, não quebra de novo
                pedaco, feito = (cortes[n], n) if n in cortes and n != feito else (" ", feito)
            novo += pedaco
            n += sum(conta(c) for c in pedaco)
        if "".join(novo.split()) != "".join(texto[a:z].split()):
            raise ValueError(f"aplicar_poema mudou letras do texto: {texto[:80]!r}")
        antes, depois = texto[:a].rstrip(), texto[z:].strip()
        meio = dict(b, texto=novo, corrido=True, **({"estilo": "centro"} if poema.get("centro") else {}))
        partes = [dict(b, texto=antes, corrido=True)] * bool(antes) + [meio] + [dict(b, texto=depois, corrido=True)] * bool(depois)
        return blocos[:i] + partes + blocos[i + 1:]
    raise ValueError(f"poema não achado no texto do banco: {linhas[0]['texto']!r}")


# ------------------------------------------------------ aplicação no banco
def formatar_no_banco(banco: list[dict], textos_base: dict) -> tuple[int, int, int]:
    """Aplica a formatação às questões e aos textos-base do ENEM e grava a lista de
    dúvidas. Devolve (títulos e referências formatados, realces de negrito e itálico, quebras corrigidas). Questão só com enunciado ganha
    blocos apenas se houver o que formatar; a que aparece como imagem inteira fica fora."""
    formatacao = {}
    for arq in sorted(FORMATACAO.glob("*.json")):
        formatacao.update(json.loads(arq.read_text(encoding="utf-8")))
    juntadas = json.loads(LISTA.read_text(encoding="utf-8"))
    total, realces, cortes, duvidas = 0, 0, 0, {}
    for id_, dono in [(q["id"], q) for q in banco] + list(textos_base.items()):
        f = formatacao.get(id_)
        if not f:
            continue
        # alternativa que é imagem não recebe marca (o texto dela não aparece)
        em_imagem = dono.get("alternativas_imagem") or {}
        alternativas = {L: v for L, v in (dono.get("alternativas") or {}).items() if L not in em_imagem}
        if not dono.get("blocos") and dono.get("imagem"):
            if not any(re.search(r"\*\*|__", v or "") for v in alternativas.values()):
                realces += aplicar_enfases([], alternativas, [e for e in f.get("enfases", []) if e.get("alt")])[1]
                (dono.get("alternativas") or {}).update(alternativas)
            continue
        blocos = dono.get("blocos") or [{"tipo": "texto", "texto": dono.get("enunciado") or ""}]
        # questão em que alguém já pôs negrito, itálico ou título à mão: não ganha realce novo
        # ("*******@site.com.br", 2020 digital D2 Q140, são asteriscos da prova, não negrito)
        a_mao = any(b.get("estilo") or re.search(r"(?<!\*)\*\*(?!\*).+?\*\*|(?<!_)__[^_\n]+__(?!_)", b.get("texto") or "") for b in blocos)
        if not a_mao:
            blocos = [dict(b) for b in blocos]
            for b in blocos:
                if b.get("tipo") == "texto" and b.get("texto"):
                    b["texto"], n = aplicar_quebras(b["texto"], f.get("quebras", []), juntadas.get(id_, []))
                    cortes += n
                    if n:
                        b["corrido"] = True
        novos, faltam, feitos = formatar_blocos(blocos, f["trechos"], f.get("quebras", []))
        total += feitos
        sem_lugar = []
        if not a_mao:
            nos_blocos, nas_alternativas, sem_lugar = aplicar_enfases(novos, alternativas, f.get("enfases", []))
            if nas_alternativas:
                dono["alternativas"].update(alternativas)
            realces += nos_blocos + nas_alternativas
            feitos += nos_blocos
        if f.get("poema"):
            novos = aplicar_poema(novos, f["poema"])
            feitos += 1
        if not dono.get("blocos") and not feitos:  # só versos: continua sem blocos
            dono["enunciado"] = novos[0]["texto"]
        else:
            dono["blocos"] = novos
        tudo = indice(" ".join(b.get("texto") or "" for b in blocos))[0]
        lista = []
        for t in faltam:
            limpo = ler_marcas(t["texto"])[0]
            pedacos = [indice(" ".join(limpo.split()[i:i + 3]))[0] for i in range(0, len(limpo.split()), 3)]
            # boa parte do trecho está no texto, mas não inteiro
            if sum(len(p) for p in pedacos if len(p) > 5 and p in tudo) >= 0.6 * sum(map(len, pedacos)):
                lista.append({"motivo": "o texto do banco difere do PDF neste trecho", "tipo": t["tipo"], "texto": limpo})
            # sem vestígio no texto: o trecho está dentro de uma figura recortada
        for d in f.get("duvidas", []):
            chave = indice(ler_marcas(d["texto"])[0])[0]
            # negrito fora da posição de título: resolvido se entrou como negrito no meio do texto
            resolvido = d["motivo"].startswith("negrito") and not a_mao and not any(indice(e["texto"])[0] in chave for e in sem_lugar)
            if len(chave) > 3 and chave in tudo and not resolvido:
                lista.append(d)
        for e in sem_lugar:
            lista.append({"motivo": "negrito ou itálico sem lugar certo no texto do banco", "tipo": e["tipo"], "texto": e["texto"]})
        if lista:
            duvidas[id_] = lista
    DUVIDAS.write_text(json.dumps(duvidas, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return total, realces, cortes

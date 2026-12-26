#!/usr/bin/env python3
"""Formata títulos, subtítulos e referências das questões do ENEM.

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
from pathlib import Path

from juntar_linhas import separador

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
    texto, n = "", 0
    for pedaco in re.split(r"(\s+)", original):
        if pedaco.isspace():
            if n in cortes and "\n" not in pedaco:
                pedaco = "\n"
            elif n not in cortes and "\n" in pedaco:
                pedaco = " "
        texto += pedaco
        n += sum(conta(c) for c in pedaco)
    return texto


def _so_letras(texto: str) -> str:
    return "".join(re.sub(r"\*\*|__", "", texto).split())


def formatar_blocos(blocos: list[dict], trechos: list[dict]) -> tuple[list[dict], list[dict], int]:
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


# ------------------------------------------------------ aplicação no banco
def formatar_no_banco(banco: list[dict], textos_base: dict) -> int:
    """Aplica a formatação às questões e aos textos-base do ENEM e grava a lista de
    dúvidas. Devolve quantos trechos foram formatados. Questão só com enunciado ganha
    blocos apenas se houver o que formatar; a que aparece como imagem inteira fica fora."""
    formatacao = {}
    for arq in sorted(FORMATACAO.glob("*.json")):
        formatacao.update(json.loads(arq.read_text(encoding="utf-8")))
    total, duvidas = 0, {}
    for id_, dono in [(q["id"], q) for q in banco] + list(textos_base.items()):
        f = formatacao.get(id_)
        if not f or (not dono.get("blocos") and dono.get("imagem")):
            continue
        blocos = dono.get("blocos") or [{"tipo": "texto", "texto": dono.get("enunciado") or ""}]
        novos, faltam, feitos = formatar_blocos(blocos, f["trechos"])
        if not dono.get("blocos") and not feitos:  # só versos: continua sem blocos
            dono["enunciado"] = novos[0]["texto"]
        else:
            dono["blocos"] = novos
            total += feitos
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
            if len(chave) > 3 and chave in tudo:
                lista.append(d)
        if lista:
            duvidas[id_] = lista
    DUVIDAS.write_text(json.dumps(duvidas, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return total

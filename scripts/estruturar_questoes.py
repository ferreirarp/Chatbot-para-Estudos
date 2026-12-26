#!/usr/bin/env python3
"""Transforma questões salvas como imagem inteira em TEXTO + recortes só dos
objetos visuais (foto, gráfico, desenho, tabela, fórmula complexa).

    python scripts/estruturar_questoes.py --ano 2024 --dia 2 --caderno 7 [--aplicacao reaplicacao] [--questoes 97,112]

Para cada questão com imagem, grava no JSON da prova:
  "blocos":  [{"tipo": "texto", "texto": ...}, {"tipo": "figura", "imagem": ..., "motivo": ...}, ...]
             na ordem de leitura do caderno;
  "alternativas_imagem": {"A": caminho, ...} quando a alternativa é um desenho;
  "revisar": [motivos]   pontos em que a conversão é menos confiável.
A imagem inteira da questão ("imagem") continua salva como referência.

Regras:
- Objeto visual = imagem raster ou desenho vetorial que não seja decoração da
  página. Linhas de texto que se sobrepõem verticalmente ao objeto (rótulos,
  legendas de eixo, texto dentro de tabela) fazem parte do recorte: no caderno
  do ENEM as figuras ocupam a largura da coluna, sem texto ao lado.
- Índices e expoentes viram caracteres Unicode (H₂O, x², 10⁻³). Linhas com
  fração (traço horizontal curto com números acima e abaixo), raiz com barra,
  ou caracteres sem equivalente Unicode viram recorte pequeno ("fórmula").
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
import unicodedata
from pathlib import Path

import pdfplumber
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extrair_prova_regular as ex  # noqa: E402

RESOLUCAO = 200
ESPACO = 0.15        # intervalo máximo (fração do corpo da letra) que ainda junta letras
MODO_ESPACO = "relativo"
FOLGA = 3.0           # pontos de margem em volta de cada recorte
JUNTAR = 8.0          # objetos mais próximos que isso viram um recorte só
# 1998-2008 (ligado por extrair_prova_antiga.py; decisão da Roberta: crédito é texto, não figura): a
# linha de crédito colada na borda de baixo ou de cima de uma figura sai do recorte e vira texto
CREDITO_FORA = False
# 1998-2008 (também ligado por extrair_prova_antiga.py): traço que encosta, na mesma altura, em outro traço
# é borda de célula de tabela, não traço de fração (2007 T23: "38.962" sobre "20, n.º 5," do crédito)
FIO_DE_TABELA_NAO_E_FRACAO = False
# 1998-2008 (ligado por extrair_prova_antiga.py): poemas. Número de verso da margem entra na linha dele, duas
# colunas saem uma depois da outra, linha em branco só onde há espaço maior (estrofe) e moldura de traços finos
# em volta de texto não é figura (2003 T10, 2004 T20/T26, 2005 T01/T20/T58, 2006 T05, 2007 T27, 2008 T12)
POEMA_ANTIGO = False
# 1998-2008 (ligado por extrair_prova_antiga.py): símbolo solto maior que o resto da linha ("ε" em corpo 12 numa
# linha de corpo 9,5, 2006 T52) não define o tamanho da linha; antes, as letras normais viravam índices e a linha,
# fórmula recortada como imagem
TEXTO_ANTIGO = False
# 2010 (ligado em main): as 5 alternativas numa imagem só, em coluna (2ª aplicação D2: cubos, frações, raízes);
# cada letra pegava a imagem inteira e as 5 saíam iguais. Ligado, a imagem é cortada em faixas, uma por letra.
ALTERNATIVAS_FATIADAS = False
# Linhas que o PDF não deixa ler (fórmula gravada como imagem, fonte sem tabela de letras) e viravam figura no meio
# da frase: texto conferido à vista em docs/status/listas/linhas_texto_conferidas.json. Carregado em main:
# {página: [(top, x0, texto, caixa, rotulo)]} da prova em curso. Opcionais: "caixa" [x0, top, x1, bottom] = área da
# linha quando a fração dela vem em pedaços soltos (algarismos, traço, parênteses): o que está nela não vira figura
# nem outra linha (2016 2ª apl. D2 Q156); "rotulo": true = a linha é o título do eixo e entra na figura logo abaixo
# (2016 2ª apl. D2 Q171), sem "texto".
LINHAS_CONFERIDAS_ARQ = ex.RAIZ / "docs" / "status" / "listas" / "linhas_texto_conferidas.json"
LINHAS_FIXAS: dict[int, list] = {}
CAIXAS_FIXAS: dict[int, list] = {}  # caixas dessas linhas, por página (a conferência com o PDF as pula)
RE_CREDITO = re.compile(r"adapta|Fonte:|Dispon[ií]vel|Acesso em|Internet:|\bIn:|Minist[ée]rio|[,/]\s?(?:19|20)\d{2}\b"
                        r"|\bvol\.|n\.\s?º|\bp\.\s?\d|\bpp\.\s?\d")

SOBRESCRITO = str.maketrans("0123456789+-−=()niaxyboc", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁼⁽⁾ⁿⁱᵃˣʸᵇᵒᶜ")
SUBSCRITO = str.maketrans("0123456789+-−=()aeoxhklmnpstrijuv", "₀₁₂₃₄₅₆₇₈₉₊₋₋₌₍₎ₐₑₒₓₕₖₗₘₙₚₛₜᵣᵢⱼᵤᵥ")
DE_SUBSCRITO = str.maketrans("ₐₑₒₓₕₖₗₘₙₚₛₜᵣᵢⱼᵤᵥ", "aeoxhklmnpstrijuv")


def _privado(ch: str) -> bool:
    return any(0xE000 <= ord(c) <= 0xF8FF for c in ch) or "(cid:" in ch


def _decorativo(o, r, chars_pedaco, faixas_cab, ip) -> bool:
    vertical_divisoria = ex.DIVISORIA[0] < o["x0"] < ex.DIVISORIA[1] and o["x1"] - o["x0"] < 1
    # decoração do cabeçalho: objeto inteiro dentro da faixa do "QUESTÃO N"
    # (um quadro que só começa logo abaixo dela não é decoração)
    no_cabecalho = any(ex.na_faixa(f, ip, o) for f in faixas_cab)
    horizontal_longo = o["bottom"] - o["top"] < 1.5 and o["x1"] - o["x0"] >= 0.7 * (r[2] - r[0])
    fecho = horizontal_longo and not any(c["top"] > o["bottom"] for c in chars_pedaco)
    fora = (not ex.X_ESQ <= (o["x0"] + o["x1"]) / 2 <= ex.X_DIR
            or not ex.TOPO <= (o["top"] + o["bottom"]) / 2 <= ex.BASE)
    return vertical_divisoria or no_cabecalho or fecho or fora or ex.faixa_de_titulo(o, chars_pedaco)


def _circunflexo(o, chars):
    """Curva pequena em forma de "^" (sobe até o meio e desce) logo acima de
    uma letra maiúscula: o acento de ângulo (EÂD). Devolve a letra, ou None."""
    pts = o.get("pts") or []
    w, h = o["x1"] - o["x0"], o["bottom"] - o["top"]
    if len(pts) < 3 or not (2.0 <= w <= 6.0 and 1.2 <= h <= 3.5):
        return None
    # o ponto mais alto fica no meio da largura; as pontas, embaixo
    topo = min(pts, key=lambda p: p[1])
    if abs(topo[0] - (o["x0"] + o["x1"]) / 2) > w * 0.25:
        return None
    meio = (o["x0"] + o["x1"]) / 2
    cands = [c for c in chars if c["text"].isalpha() and c["text"].isupper()
             and c["x0"] <= meio <= c["x1"] and c["top"] - 4 <= o["bottom"] <= c["top"] + 1.0]
    return min(cands, key=lambda c: abs((c["x0"] + c["x1"]) / 2 - meio), default=None)


def _caixa(o, r):
    """Caixa do objeto limitada ao pedaço."""
    return [max(o["x0"], r[0]), max(o["top"], r[1]), min(o["x1"], r[2]), min(o["bottom"], r[3])]


def _sublinha_ordinal(o: dict, chars: list[dict]) -> bool:
    """Traço curto logo abaixo de uma letra elevada e da mesma largura dela:
    é o sublinhado de "1ª"/"2º", não traço de fração (2018 D2 Q171: as
    linhas "• 1ª mudança: 135º" viravam recortes de fórmula)."""
    for c in chars:
        if (c["text"] in "aoªº" and -1.5 <= o["top"] - c["bottom"] <= 2.5
                and abs(c["x0"] - o["x0"]) < 1.5 and abs(c["x1"] - o["x1"]) < 1.5):
            return True
    return False


def _juntar(caixas: list[list[float]]) -> list[list[float]]:
    caixas = [c[:] for c in caixas]
    mudou = True
    while mudou:
        mudou = False
        for i in range(len(caixas)):
            for j in range(i + 1, len(caixas)):
                a, b = caixas[i], caixas[j]
                if a[0] - JUNTAR < b[2] and b[0] - JUNTAR < a[2] and a[1] - JUNTAR < b[3] and b[1] - JUNTAR < a[3]:
                    caixas[i] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
                    del caixas[j]
                    mudou = True
                    break
            if mudou:
                break
    return caixas


def _fracoes(pg, r, chars):
    """Frações simples: traço horizontal curto com caracteres logo acima e
    logo abaixo, dentro da largura do traço. Retorna [(traço, num, den)]."""
    out = []
    tam = statistics.median(c["size"] for c in chars) if chars else None
    if chars and len(chars) < 10:
        tam = max(c["size"] for c in chars)
    tracos = [o for o in pg.lines + pg.rects
              if o["bottom"] - o["top"] < 1.5 and 1.5 < o["x1"] - o["x0"] < 80
              and r[0] <= (o["x0"] + o["x1"]) / 2 <= r[2] and r[1] <= o["top"] <= r[3]]
    for o in tracos:
        # fração dentro de fração: nenhuma delas vira texto (fica o recorte)
        if any(t is not o and t["x0"] < o["x1"] and o["x0"] < t["x1"] and abs(t["top"] - o["top"]) < 15 for t in tracos):
            continue
        if FIO_DE_TABELA_NAO_E_FRACAO and any(
                t is not o and t["bottom"] - t["top"] < 1.5 and abs(t["top"] - o["top"]) < 0.5
                and (abs(t["x1"] - o["x0"]) < 1.5 or abs(t["x0"] - o["x1"]) < 1.5) for t in pg.lines + pg.rects):
            continue
        na_largura = [c for c in chars if c["x0"] >= o["x0"] - 1.5 and c["x1"] <= o["x1"] + 1.5]
        # 2016: a letra pode encostar no traço (o "M" de "M/m" desce 0,1 pt além dele, 2ª apl. D1 Q090)
        tol = -0.5 if getattr(ex, "LINHA_2016", False) else 0
        num = [c for c in na_largura if tol <= o["top"] - c["bottom"] < 4.5]
        den = [c for c in na_largura if tol <= c["top"] - o["bottom"] < 4.5]
        # fração dentro de expoente (letras pequenas, como em 3^(t/2)) não vira
        # texto: fica para o recorte de fórmula
        # conservador: tudo o que está em volta do traço (na largura dele, até
        # 8 pt acima ou abaixo) tem de ser numerador ou denominador; se sobrar
        # algo (um expoente mais alto, como em cm²·s), a fração fica no recorte
        usados = {id(c) for c in num + den}
        sobra = [c for c in chars if id(c) not in usados and o["x0"] - 1 <= (c["x0"] + c["x1"]) / 2 <= o["x1"] + 1
                 and (0 <= o["top"] - c["bottom"] <= 8 or 0 <= c["top"] - o["bottom"] <= 8)]
        if num and den and not sobra and tam and max(c["size"] for c in num + den) >= tam * 0.85:
            out.append((o, sorted(num, key=lambda c: c["x0"]), sorted(den, key=lambda c: c["x0"])))
    return out


def _parte(cs):
    # expoente/índice dentro do numerador ou denominador (m² em W/m²)
    grande = max(c["size"] for c in cs)
    base = max(c["bottom"] for c in cs if c["size"] >= grande * 0.85)
    cs = sorted(cs, key=lambda c: c["x0"])
    t = ""
    for i, c in enumerate(cs):
        # espaço entre palavras ("volume de dados"): explícito no PDF ou folga larga
        if i and c["size"] >= grande * 0.85 and (c.get("_esp") or c["x0"] - cs[i - 1]["x1"] > 0.12 * c["size"]):
            t += " "
        t += ((c["text"].translate(SOBRESCRITO) if c["bottom"] < base - 1 else c["text"].translate(SUBSCRITO))
              if c["size"] < grande * 0.85 else c["text"])
    return f"({t})" if re.search(r"[+\-−×·⋅ ]", t) else t


def _juntar_sobrepostas_v(caixas, tol=3.0):
    """Une caixas que se tocam (com folga `tol` nos dois sentidos)."""
    out = []
    for c in caixas:
        c = c[:]
        mudou = True
        while mudou:
            mudou = False
            for o in out:
                if c[0] < o[2] + tol and o[0] < c[2] + tol and c[1] < o[3] + tol and o[1] < c[3] + tol:
                    c = [min(o[0], c[0]), min(o[1], c[1]), max(o[2], c[2]), max(o[3], c[3])]
                    out.remove(o)
                    mudou = True
                    break
        out.append(c)
    return out


def _juntar_sobrepostas(caixas, tol=4.0):
    """Une caixas que se sobrepõem, ou que estão lado a lado na mesma altura
    a até `tol` pontos (metades de uma fórmula, figuras coladas)."""
    out = []
    for c in caixas:
        for o in out:
            if c[0] < o[2] + tol and o[0] < c[2] + tol and c[1] < o[3] and o[1] < c[3]:
                o[:] = [min(o[0], c[0]), min(o[1], c[1]), max(o[2], c[2]), max(o[3], c[3])]
                break
        else:
            out.append(c[:])
    return out if len(out) == len(caixas) else _juntar_sobrepostas(out, tol)


def _linhas(pg, r):
    """Linhas de texto da região (sem o cabeçalho). Agrupa pela linha de base
    dos caracteres de tamanho normal; índices e expoentes (menores) entram na
    linha a que estão encostados. Um caractere pertence à região em que cai
    o seu centro."""
    # o PDF traz os espaços entre palavras como caracteres; marca quem vem
    # logo depois de um (fontes com larguras erradas deixam folgas falsas
    # entre letras, e o espaço explícito é a referência mais confiável)
    depois_de_espaco = False
    for c in pg.chars:
        if not c["text"].strip():
            depois_de_espaco = True
            continue
        c["_esp"] = depois_de_espaco
        depois_de_espaco = False
    chars = [c for c in pg.chars if c["text"].strip()
             and r[0] <= (c["x0"] + c["x1"]) / 2 <= r[2] and r[1] <= (c["top"] + c["bottom"]) / 2 <= r[3]]
    if not chars:
        return []
    # glifos repetidos no mesmo lugar (ligaduras "fl", negrito simulado)
    unicos = []
    for c in sorted(chars, key=lambda c: (round(c["top"]), c["x0"])):
        if any(u["text"] == c["text"] and abs(u["x0"] - c["x0"]) < 1 and abs(u["top"] - c["top"]) < 1 for u in unicos[-6:]):
            continue
        unicos.append(c)
    chars = unicos
    tam = statistics.median(c["size"] for c in chars)
    if len(chars) < 10:  # poucos caracteres (²₁D): a mediana pode ser o tamanho pequeno
        tam = max(c["size"] for c in chars)
    # frações simples viram texto "num/den" na linha em que o traço está
    insercoes = []
    for o, num, den in _fracoes(pg, r, chars):
        usados = {id(c) for c in num + den}
        chars = [c for c in chars if id(c) not in usados]
        # a caixa vai do numerador ao denominador (um recorte que inclua a
        # linha não pode cortar a fração)
        insercoes.append({"text": f"{_parte(num)}/{_parte(den)}", "x0": o["x0"], "x1": o["x1"],
                          "top": min(c["top"] for c in num), "bottom": max(c["bottom"] for c in den),
                          "size": tam, "fontname": "fracao", "eixo": o["top"]})
    if not chars and not insercoes:
        return []

    pequenos_cand = sorted([c for c in chars if c["size"] < tam * 0.85], key=lambda c: c["x0"])
    ids_cand = {id(c) for c in pequenos_cand}
    normais = sorted([c for c in chars if id(c) not in ids_cand], key=lambda c: c["bottom"])
    grupos, grupo_de = [], {}
    for c in normais:
        # até 3 pt: em 2021 a fonte itálica declara outra descida e a caixa
        # da letra itálica fica 2 pt acima da linha ("pontos A e B")
        if grupos and abs(c["bottom"] - grupos[-1]["base"]) < min(3.0, c["size"] * 0.32):
            grupos[-1]["chars"].append(c)
        else:
            grupos.append({"base": c["bottom"], "chars": [c]})
        grupo_de[id(c)] = grupos[-1]
    # Índice/expoente: caractere menor encostado (até 4 pt, em cadeia) a um
    # vizinho à esquerda — ou à direita, como em ¹⁴C — na mesma altura.
    soltos = []
    # repete até estabilizar: numa cadeia como ¹²₆C o "1" só se liga depois do "2"
    pendentes = list(pequenos_cand)
    while True:
        antes = len(pendentes)
        restantes = []
        for c in pendentes:
            meio = (c["top"] + c["bottom"]) / 2
            dv = lambda g: abs((g["top"] + g["bottom"]) / 2 - meio)
            ancorados = [g for g in normais + [x for x in pequenos_cand if id(x) in grupo_de]
                         if g is not c and dv(g) < g["size"] * 0.7]
            esq = [g for g in ancorados if -1.0 <= c["x0"] - g["x1"] < 4.0]
            dir_ = [g for g in ancorados if -1.0 <= g["x0"] - c["x1"] < 4.0]
            viz = (min(esq, key=lambda g: max(0, c["x0"] - g["x1"]) + 2 * dv(g), default=None)
                   or min(dir_, key=lambda g: max(0, g["x0"] - c["x1"]) + 2 * dv(g), default=None))
            if viz is not None and id(viz) in grupo_de:
                grupo_de[id(viz)]["chars"].append(c)
                grupo_de[id(c)] = grupo_de[id(viz)]
            else:
                restantes.append(c)
        pendentes = restantes
        if len(pendentes) == antes:
            break
    soltos += pendentes
    # texto pequeno de verdade (fonte, legenda): linhas próprias
    for c in sorted(soltos, key=lambda c: c["bottom"]):
        alvo = next((g for g in grupos if g.get("pequeno") and abs(g["base"] - c["bottom"]) < 1.5), None)
        if alvo:
            alvo["chars"].append(c)
        else:
            grupos.append({"base": c["bottom"], "chars": [c], "pequeno": True})
    for f in insercoes:  # o traço da fração fica na altura do meio da linha
        alvo = min(grupos, key=lambda g: abs(g["base"] - tam * 0.3 - f["eixo"]), default=None)
        if alvo and abs(alvo["base"] - tam * 0.3 - f["eixo"]) < tam:
            alvo["chars"].append(f)
        else:
            grupos.append({"base": f["eixo"] + tam * 0.3, "chars": [f]})
    # setas e símbolos soltos (→, ⇌) com linha de base própria voltam à linha
    # em cuja altura estão
    caixa_g = lambda g: (min(c["top"] for c in g["chars"]), max(c["bottom"] for c in g["chars"]))
    for g in list(grupos):
        if len(g["chars"]) <= 3 and not any(c["text"].isalnum() for c in g["chars"]):
            t, b = caixa_g(g)
            meio = (t + b) / 2
            dono = next((h for h in grupos if h is not g and len(h["chars"]) > 3
                         and caixa_g(h)[0] <= meio <= caixa_g(h)[1]), None)
            if dono:
                dono["chars"] += g["chars"]
                grupos.remove(g)
    out = []
    for g in grupos:
        cs = sorted(g["chars"], key=lambda c: c["x0"])
        texto = "".join(c["text"] for c in cs)
        if re.fullmatch(r"\s*QUESTÃO\s*\d+\.?\s*", texto, re.I) or re.fullmatch(r"\s*Textoparaas?Questões?de\d+a\d+\.?\s*", texto):
            continue  # "QUESTÃO 96." com ponto: 2012 PPL D2
        out.append({"top": min(c["top"] for c in cs), "bottom": max(c["bottom"] for c in cs),
                    "x0": min(c["x0"] for c in cs), "x1": max(c["x1"] for c in cs), "chars": cs, "texto": texto})
    # "Questão" e o número em linhas separadas (corpos 7 e 8 pt, bases diferentes;
    # 2009 D1 Q14 e Q83): o par, colado lado a lado, é o cabeçalho
    for a in [ln for ln in out if re.fullmatch(r"QUESTÃO", ln["texto"], re.I)]:
        num = next((b for b in out if re.fullmatch(r"\d+\.?", b["texto"]) and abs(b["top"] - a["top"]) < 6
                    and 0 <= b["x0"] - a["x1"] < 20), None)
        if num is not None:
            out = [ln for ln in out if ln is not a and ln is not num]
    return sorted(out, key=lambda l: l["top"])


def _texto_linha(ln) -> tuple[str, bool]:
    """Texto da linha com índices/expoentes em Unicode. Retorna (texto, complexa)."""
    if ln.get("fixo"):  # linha conferida à vista (LINHAS_FIXAS)
        return ln["fixo"], False
    chars = ln["chars"]
    normais = [c for c in chars if not ex.fonte_de_alternativa(c["fontname"])]
    if not normais:
        return ex.fontes_cff.desfaz_ligaduras(ln["texto"]), False
    # tamanho "normal" da linha: o maior presente (numa linha como ²₁D os
    # caracteres pequenos são maioria)
    tam = max([round(c["size"], 1) for c in normais if c["fontname"] != "fracao"] or [round(normais[0]["size"], 1)])
    if TEXTO_ANTIGO or getattr(ex, "LINHA_2016", False):  # 2016: o "·" da Symbol (12,7) numa linha de 9,8
        grandes = [c for c in normais if round(c["size"], 1) == tam]
        resto = [round(c["size"], 1) for c in normais if round(c["size"], 1) < tam and c["fontname"] != "fracao"]
        if len(grandes) <= 2 and len(resto) >= 10 and not any(c["text"].isascii() and c["text"].isalnum() for c in grandes):
            tam = max(resto)
    base = statistics.median([c["bottom"] for c in normais if abs(c["size"] - tam) < 0.6 and c["fontname"] != "fracao"]
                             or [c["bottom"] for c in normais])
    # Espaço entre palavras: relativo ao espaçamento entre letras da própria
    # linha (a mediana dos intervalos), porque linhas justificadas podem estar
    # comprimidas (letras a -0,3 pt, palavras a +1,4 pt).
    intervalos = [b["x0"] - a["x1"] for a, b in zip(chars, chars[1:])]
    base_letras = statistics.median(intervalos) if len(intervalos) >= 4 else 0.0
    def limiar_espaco(a, b):
        corpo = max(a["size"], b["size"])
        if MODO_ESPACO == "fixo":
            return ESPACO * corpo
        if b.get("_esp") and b["x0"] - a["x1"] > -0.5 and abs(a["size"] - b["size"]) < 0.5:
            return -1e9  # espaço explícito no PDF
        if a["x1"] - a["x0"] < 0.05 and a["text"].strip():
            return 1e9   # glifo sem largura na fonte (2026): a folga é falsa
        return min(ESPACO * corpo, max(0.06 * corpo, base_letras + 0.11 * corpo))
    # pilha de índice e expoente na mesma posição (²₁D): o expoente vem primeiro
    def tipo(c):
        if c["size"] >= tam * 0.85 or ex.fonte_de_alternativa(c["fontname"]):
            return "n"
        return "sup" if c["bottom"] < base - 1.0 else "sub" if c["bottom"] > base + 0.6 else "n"
    ordem, i = [], 0
    while i < len(chars):
        if tipo(chars[i]) == "n":
            ordem.append(chars[i]); i += 1; continue
        j = i
        while j < len(chars) and tipo(chars[j]) != "n":
            j += 1
        bloco = chars[i:j]
        sups = [c for c in bloco if tipo(c) == "sup"]
        subs = [c for c in bloco if tipo(c) == "sub"]
        empilhado = sups and subs and min(c["x1"] for c in sups + subs) > max(c["x0"] for c in sups + subs) - 6
        # íon (CO₃²⁻, NH₄⁺): a pilha vem DEPOIS do símbolo e o expoente é uma
        # carga (tem sinal); aí o índice vem primeiro. Sem sinal (C⁴₁₀) ou
        # antes do símbolo (²₁D) fica o expoente primeiro.
        ion = (empilhado and ordem and tipo(ordem[-1]) == "n" and ordem[-1]["text"].strip()
               and any(c["text"] in "+-−–" for c in sups) and all(c["text"].isdigit() for c in subs))
        ordem += (subs + sups) if ion else (sups + subs) if empilhado else bloco
        i = j
    chars = ordem
    partes, complexa, anterior = [], False, None
    # 2010: linha de frase (15 ou mais minúsculas no tamanho normal), não fórmula sozinha na linha
    frase = getattr(ex, "FUNDO_2010", False) and sum(
        c["text"].islower() and c["size"] >= tam * 0.85 for c in chars) >= 15
    for k, c in enumerate(chars):
        t = _texto_char(c)
        # sublinhado (marcado só pelo extrator de 1998-2008): ++trecho++
        if c.get("_sub") and not (k and chars[k - 1].get("_sub")):
            if anterior is not None and c["x0"] - anterior["x1"] > limiar_espaco(anterior, c):
                partes.append(" ")
            partes.append("++")
            anterior = None
        if _privado(t):
            complexa = True
        if anterior is not None and c["x0"] - anterior["x1"] > limiar_espaco(anterior, c):
            partes.append(" ")
        if c["size"] < tam * 0.85 and t.strip() and t not in ",.;:" and not ex.fonte_de_alternativa(c["fontname"]):
            if c["bottom"] < base - 1.0:
                conv = t.translate(SOBRESCRITO)
            elif c["bottom"] > base + 0.6:
                conv = t.translate(SUBSCRITO)
            else:
                conv = t
            # estado físico "(g)", "(l)", "(s)", "(v)" em índice numa linha de frase (2010): não há "g" em índice
            # no Unicode; a linha fica texto, com "(g)" normal (abaixo). Fórmula sozinha na linha segue recorte.
            estado = (frase and t in "glsv" and c["bottom"] > base + 0.6 and 0 < k < len(chars) - 1
                      and chars[k - 1]["text"] == "(" and chars[k + 1]["text"] == ")")
            if conv == t and (c["bottom"] < base - 1.0 or c["bottom"] > base + 0.6) and not estado:
                complexa = True  # índice/expoente sem equivalente Unicode
            t = conv
        partes.append(t + ("\u20d7" if c.get("seta") else "") + ("\u0302" if c.get("circ") else ""))
        if c.get("_sub") and not (k + 1 < len(chars) and chars[k + 1].get("_sub")):
            partes.append("++")
        anterior = c
    texto = re.sub(r" {2,}", " ", "".join(partes)).strip()
    texto = re.sub(r"(?<=[\d)]) (?=[.,;:](?:\s|$))", "", texto)  # "15/60 ." -> "15/60."
    texto = re.sub(r" (?=[,.;:!?)\]](?:\s|$|[,.;:!?)\]]))", "", texto)   # "F ," -> "F,"
    texto = re.sub(r"(?<=[(\[]) ", "", texto)                            # "( t" -> "(t"
    texto = re.sub(r"([⁰¹²³⁴⁵⁶⁷⁸⁹]+[₀₁₂₃₄₅₆₇₈₉]+) (?=[A-Z])", r"\1", texto)   # "¹²₆ C" -> "¹²₆C"
    if getattr(ex, "FUNDO_2010", False):
        # 2010: estado físico em índice ("CH₄₍g₎", "H₂O₍ᵥ₎"): não há "g" em índice no Unicode; sai "CH₄(g)", "H₂O(v)"
        texto = re.sub(r"₍([glsᵥ])₎", lambda m: "(" + m.group(1).translate(DE_SUBSCRITO) + ")", texto)
    # A + circunflexo combinante -> Â (uma letra só)
    texto = ex.fontes_cff.desfaz_ligaduras(texto)
    return (unicodedata.normalize("NFC", texto) if "\u0302" in texto else texto), complexa


FONTE_ALT = ex.FONTE_ALTERNATIVA
# Codificação padrão da fonte Symbol (Adobe): a letra latina guardada no PDF
# é desenhada como a grega correspondente (a -> α, D -> Δ ...).
SYMBOL = str.maketrans("ABCDEFGHIKLMNOPQRSTUWXYZabcdefghijklmnopqrstuvwxyz",
                       "ΑΒΧΔΕΦΓΗΙΚΛΜΝΟΠΘΡΣΤΥΩΞΨΖαβχδεφγηιϕκλμνοπθρστυϖωξψζ")


def _texto_char(c) -> str:
    t = c["text"]
    if getattr(ex, "LINHA_2016", False) and t == "." and "symbol" in c["fontname"].lower():
        return "·"  # 2016: ponto de multiplicação da Symbol ("Al₂O₃·3H₂O", 2ª apl. D1 Q055)
    if getattr(ex, "FUNDO_2010", False) and t == "\x83" and "extra" in c["fontname"].lower():
        return "⇌"  # 2010: seta de equilíbrio da fonte MT-Extra (1º dia regular, Q067)
    return t.translate(SYMBOL) if "symbol" in c["fontname"].lower() and len(t) == 1 and t.isascii() and t.isalpha() else t


def _marcadores(pg, r) -> list[dict]:
    """Letras (A)...(E) das alternativas no pedaço (fonte própria do ENEM;
    em 2023 a letra vem duplicada, fica só uma)."""
    ms = []
    for c in sorted(pg.chars, key=lambda c: (round(c["top"]), c["x0"])):
        if ex.fonte_de_alternativa(c["fontname"]) and c["text"].upper() in "ABCDE" and c["text"].strip() \
                and r[0] <= (c["x0"] + c["x1"]) / 2 <= r[2] and r[1] <= (c["top"] + c["bottom"]) / 2 <= r[3]:
            if ms and ms[-1]["letra"] == c["text"].upper() and abs(ms[-1]["top"] - c["top"]) < 3 \
                    and c["x0"] - ms[-1]["x1"] < 3:
                ms[-1]["x1"] = c["x1"]
                continue
            ms.append({"letra": c["text"].upper(), "x0": c["x0"], "x1": c["x1"], "top": c["top"], "bottom": c["bottom"]})
    return ms


def _conteudo(pg, ip, caixa, faixas_cab, revisar):
    """Itens (topo, tipo, dados) de uma região: linhas de texto convertidas e
    recortes de figuras/fórmulas."""
    r = caixa
    chars_reg = [c for c in pg.chars if ex._intersecta(c, r) and c["text"].strip()]
    linhas = [ln for ln in _linhas(pg, r)
              if not all(ex.fonte_de_alternativa(c["fontname"]) for c in ln["chars"])]
    numerado = POEMA_ANTIGO and _numeros_de_verso(linhas)
    fixas = []  # caixas das linhas conferidas à vista (LINHAS_FIXAS)
    areas = []     # áreas "caixa": os pedaços soltos da fração saem (já estão no texto conferido)
    for top, x0, texto, area, rotulo in LINHAS_FIXAS.get(ip, []):
        for ln in linhas:
            if abs(ln["top"] - top) <= 3 and abs(ln["x0"] - x0) <= 3:
                if rotulo:
                    ln["rotulo"] = True
                    continue
                ln["fixo"] = texto
                fixas.append((ln["x0"], ln["top"], ln["x1"], ln["bottom"]))
                if area:
                    areas.append(area)
    na_area = lambda o: any(a[0] <= (o["x0"] + o["x1"]) / 2 <= a[2] and a[1] <= (o["top"] + o["bottom"]) / 2 <= a[3]
                            for a in areas)
    linhas = [ln for ln in linhas if ln.get("fixo") or not na_area(ln)]
    fixas += [tuple(a) for a in areas]
    CAIXAS_FIXAS.setdefault(ip, []).extend(f for f in fixas if f not in CAIXAS_FIXAS.get(ip, []))
    # imagem pequena (fórmula) cujo centro cai na linha conferida
    dentro_fixa = lambda o: any(f[0] - 3 <= (o["x0"] + o["x1"]) / 2 <= f[2] + 3
                                and f[1] - 3 <= (o["top"] + o["bottom"]) / 2 <= f[3] + 3 for f in fixas)
    objetos = [_caixa(im, r) for im in pg.images if ex._fracao_dentro(im, r) >= 0.3 and not dentro_fixa(im)]
    centro_dentro = lambda o: r[0] <= (o["x0"] + o["x1"]) / 2 <= r[2] and r[1] <= (o["top"] + o["bottom"]) / 2 <= r[3]
    sep = ex.separadores(pg)  # traços do separador de fim de questão (2013-2014)
    vetores = [o for o in pg.lines + pg.rects + pg.curves
               if centro_dentro(o) and not _decorativo(o, r, chars_reg, faixas_cab, ip) and id(o) not in sep
               and not na_area(o)]
    if POEMA_ANTIGO:
        vetores = _sem_moldura(vetores, pg, chars_reg)
    # seta de vetor: traço curto (e a ponta) logo acima de uma letra -> f⃗
    setas = set()
    for o in vetores:
        if o["x1"] - o["x0"] > 12 or o["bottom"] - o["top"] > 5:
            continue
        if o["object_type"] == "curve":
            # curva sozinha não é seta: a seta tem sempre o traço reto (a
            # ponta, curva, é tratada depois). Curva em "^" é o circunflexo
            # de ângulo (EÂD, 2016); outras são letras desenhadas (2021).
            alvo = _circunflexo(o, chars_reg)
            if alvo is not None:
                alvo["circ"] = True
                setas.add(id(o))
            continue
        for c in chars_reg:
            if c["text"].isalpha() and o["x0"] < c["x1"] + 3 and o["x1"] > c["x0"] - 3 \
                    and c["top"] - 5 <= o["bottom"] <= c["top"] + 0.5:
                # letra colada a outra do mesmo tamanho à direita está no meio
                # de uma palavra: o traço é de tabela/gráfico, não seta de vetor
                # (2022 D2: "tre⃗inamentos", "Tem⃗po")
                if any(d["text"].isalpha() and abs(d["top"] - c["top"]) < 1 and -1.5 < d["x0"] - c["x1"] < 1 and d is not c
                       and d["size"] >= 0.8 * c["size"] for d in chars_reg):
                    continue
                c["seta"] = True
                setas.add(id(o))
                break
    # ponta da seta (curva pequena encostada no traço já reconhecido)
    tracos = [o for o in vetores if id(o) in setas and o["object_type"] != "curve"]
    for o in vetores:
        if (o["object_type"] == "curve" and id(o) not in setas and o["x1"] - o["x0"] <= 5
                and o["bottom"] - o["top"] <= 5
                and any(o["x0"] <= t["x1"] + 1.5 and o["x1"] >= t["x0"] - 1.5
                        and o["top"] <= t["bottom"] + 1.5 and o["bottom"] >= t["top"] - 1.5 for t in tracos)):
            setas.add(id(o))
    vetores = [o for o in vetores if id(o) not in setas]
    # traços finos e curtos (barra de fração, de raiz, sublinhado) são de
    # fórmula; formas pequenas (círculo, quadrado de legenda) são figura
    pequenos = [o for o in vetores if o["x1"] - o["x0"] < 60 and o["bottom"] - o["top"] < 15
                and min(o["x1"] - o["x0"], o["bottom"] - o["top"]) < 1.5]
    objetos += [_caixa(o, r) for o in vetores if o not in pequenos]
    # traços finos agrupados (2 ou mais, com altura) formam um desenho feito
    # de linhas (planta de terreno, gráfico de eixos): é figura, não fórmula
    # mesmo conjunto de caracteres que _linhas usa (centro dentro da região):
    # um traço que não vira "a/b" lá tem de virar recorte aqui
    centro_em_r = [c for c in chars_reg if r[0] <= (c["x0"] + c["x1"]) / 2 <= r[2] and r[1] <= (c["top"] + c["bottom"]) / 2 <= r[3]]
    tracos_fracao = {id(o) for o, _n, _d in _fracoes(pg, r, centro_em_r)}
    soltos_ = [o for o in pequenos if id(o) not in tracos_fracao]
    grupos_t = []
    for o in soltos_:
        cx = [o["x0"], o["top"], o["x1"], o["bottom"]]
        for g in grupos_t:
            b = g["caixa"]
            if cx[0] - 2 < b[2] and b[0] - 2 < cx[2] and cx[1] - 2 < b[3] and b[1] - 2 < cx[3]:
                g["caixa"] = [min(b[0], cx[0]), min(b[1], cx[1]), max(b[2], cx[2]), max(b[3], cx[3])]
                g["n"] += 1
                g["ids"].add(id(o))
                break
        else:
            grupos_t.append({"caixa": cx, "n": 1, "ids": {id(o)}})
    desenhados = set()
    for g in grupos_t:
        if g["n"] >= 2 and g["caixa"][3] - g["caixa"][1] >= 6:
            objetos.append(g["caixa"])
            desenhados |= g["ids"]
    pequenos = [o for o in pequenos if id(o) not in desenhados]
    if getattr(ex, "FUNDO_2010", False):
        # 2010: tabela feita só de fios horizontais longos (2ª apl. D1 Q052): cada fio sozinho é "traço solto" e a
        # tabela virava texto embaralhado. Três ou mais fios de mais de 60% da largura: a tabela é figura, com a
        # linha de títulos acima do 1º fio (linhas recuadas logo acima; o parágrafo começa na margem).
        fios = [o for o in vetores if o["bottom"] - o["top"] < 2 and o["x1"] - o["x0"] > 0.6 * (r[2] - r[0])]
        if len(fios) >= 3:
            tab = [min(o["x0"] for o in fios), min(o["top"] for o in fios),
                   max(o["x1"] for o in fios), max(o["bottom"] for o in fios)]
            for ln in sorted(linhas, key=lambda ln: -ln["bottom"]):
                if ln["bottom"] > tab[1] + 1:
                    continue
                if ln["bottom"] < tab[1] - 30 or ln["x0"] < r[0] + 15:
                    break
                tab[1] = min(tab[1], ln["top"])
            objetos.append(tab)
    caixas = [c for c in _juntar(objetos) if c[3] - c[1] >= 3]  # traço solto (separador) não é figura
    for o in pequenos:  # pequenos traços encostados num desenho fazem parte dele
        for c in caixas:
            if o["x0"] < c[2] + JUNTAR and o["x1"] > c[0] - JUNTAR and o["top"] < c[3] + JUNTAR and o["bottom"] > c[1] - JUNTAR:
                c[:] = [min(c[0], o["x0"]), min(c[1], o["top"]), max(c[2], o["x1"]), max(c[3], o["bottom"])]
                break
    formulas = [[o["x0"], o["top"] - 1, o["x1"], o["bottom"] + 1] for o in pequenos
                if id(o) not in tracos_fracao and o["bottom"] - o["top"] < 1.5 and o["x1"] - o["x0"] > 1.5
                and not any(c[1] - 1 <= o["top"] <= c[3] + 1 for c in caixas)
                and not _sublinha_ordinal(o, chars_reg)]

    def so_pequenos(ln):  # linha só de índices/expoentes soltos
        return tam_reg and max(c["size"] for c in ln["chars"]) < tam_reg * 0.85

    def outro_traco(ln, cx):
        """A linha encosta no traço de outra fração (fora de cx): é o
        numerador dela, não deste recorte (2019 reapl. D2 Q104)."""
        return any(t[0] < ln["x1"] and t[2] > ln["x0"] and t[1] - 1 <= ln["bottom"] and ln["top"] <= t[3] + 1
                   and not (t[0] >= cx[0] and t[2] <= cx[2] and t[1] >= cx[1] and t[3] <= cx[3])
                   for t in formulas)

    def absorver(cx, formula=False):
        mudou = True
        while mudou:
            mudou = False
            for ln in linhas:
                encosta = so_pequenos(ln) and ln["top"] <= cx[3] + 3 and ln["bottom"] >= cx[1] - 3
                # pedaço de 1-2 letras colado embaixo/em cima de um recorte de
                # fórmula: denominador/numerador (o "2" de "3/2", 2021 reapl.
                # D2 Q116, ficava como linha de texto solta). Só em fórmulas:
                # em figuras e tabelas, puxar linhas curtas desmontava o
                # recorte (2018 D2 Q136, a matriz perdia a última linha).
                miuda = (formula and not ln.get("usada")
                         and len("".join(c["text"] for c in ln["chars"]).strip()) <= 2
                         and not outro_traco(ln, cx)
                         and ln["x0"] >= cx[0] and ln["x1"] <= cx[2]
                         and ln["top"] <= cx[3] + 1 and ln["bottom"] >= cx[1] - 1)
                encosta = encosta or miuda
                if not ln.get("usada") and (encosta or min(ln["bottom"], cx[3]) - max(ln["top"], cx[1]) > 0.4 * (ln["bottom"] - ln["top"])):
                    cx[:] = [min(cx[0], ln["x0"]), min(cx[1], ln["top"]), max(cx[2], ln["x1"]), max(cx[3], ln["bottom"])]
                    ln["usada"] = mudou = True

    tam_reg = statistics.median(c["size"] for c in chars_reg) if chars_reg else None
    # margens do bloco de texto (linhas de tamanho normal), não da região
    normais_reg = [ln for ln in linhas if tam_reg and statistics.median(c["size"] for c in ln["chars"]) >= tam_reg * 0.95]
    bloco_x0 = min([ln["x0"] for ln in normais_reg] or [r[0]])
    bloco_x1 = max([ln["x1"] for ln in normais_reg] or [r[2]])
    itens = []
    def rotulos(cx):
        """Linha curta, fora da margem do parágrafo, sem pontuação final e
        encostada na figura é rótulo dela (“Círculo C₁”)."""
        mudou = True
        while mudou:
            mudou = False
            for ln in linhas:
                if ln.get("usada"):
                    continue
                txt = "".join(ch["text"] for ch in ln["chars"]).strip()
                curta = ln["x1"] - ln["x0"] < 0.6 * (bloco_x1 - bloco_x0)
                fora_da_margem = ln["x0"] > bloco_x0 + 8 or ln.get("rotulo")
                sem_ponto = not re.search(r"[.:;?!]$", txt)
                # rótulos de figuras lado a lado ficam numa linha só, com
                # buracos grandes entre as palavras ("Terreno 1    Terreno 2")
                cs = ln["chars"]
                esparsa = len(cs) > 1 and max(b["x0"] - a["x1"] for a, b in zip(cs, cs[1:])) > 15
                dist = 18 if esparsa else 14
                perto = (0 <= ln["top"] - cx[3] <= dist) or (0 <= cx[1] - ln["bottom"] <= dist)
                sobrepoe = ln["x0"] < cx[2] + 20 and ln["x1"] > cx[0] - 20
                if ((curta and fora_da_margem) or esparsa) and sem_ponto and perto and sobrepoe:
                    cx[:] = [min(cx[0], ln["x0"]), min(cx[1], ln["top"]), max(cx[2], ln["x1"]), max(cx[3], ln["bottom"])]
                    ln["usada"] = mudou = True

    # absorve linhas e rótulos; figuras que passam a se sobrepor viram uma só
    while True:
        for c in caixas:
            absorver(c)
            rotulos(c)
            absorver(c)
        juntas = _juntar_sobrepostas(caixas)
        if len(juntas) == len(caixas):
            break
        caixas = juntas
    sem_credito = []  # figuras de onde saiu crédito: o aparo abaixo não corta o desenho delas (2007 T45)
    if CREDITO_FORA:
        sem_credito = [c for c in caixas if _tirar_credito(pg, c, linhas, tam_reg)]
    for c in caixas:
        itens.append((c[1], "figura", (c, "figura")))
    for f in _juntar(formulas):
        if any(f[1] < c[3] and f[3] > c[1] for _, t, (c, _m) in itens):
            continue
        # o traço leva junto o que está colado acima e abaixo (numerador e
        # denominador); depois as linhas inteiras entram pela absorção
        # A caixa da letra pode passar um pouco do traço (2016 D2 Q163: a do
        # "3" de "3/4" desce 1 pt abaixo dele), então aceita até 3 pt de
        # sobreposição (o traço já tem 1 pt de folga em f); sem o numerador, a linha da fração não era absorvida
        # e o recorte ficava só com o "4".
        t0 = list(f)  # distâncias medidas a partir do traço, sem encadear
        for c in chars_reg:
            meio = (c["top"] + c["bottom"]) / 2  # a letra fica de um lado do traço, não atravessada nele (2018 D2 Q171)
            if c["x1"] > t0[0] - 1 and c["x0"] < t0[2] + 1 and ((-3 <= t0[1] - c["bottom"] <= 4.5 and meio < t0[1])
                                                               or (-3 <= c["top"] - t0[3] <= 4.5 and meio > t0[3])):
                f[:] = [min(f[0], c["x0"]), min(f[1], c["top"]), max(f[2], c["x1"]), max(f[3], c["bottom"])]
        absorver(f, formula=True)
        itens.append((f[1], "figura", (f, "fórmula")))
        revisar.add("fórmula recortada como imagem")
    # um recorte não invade linha que ficou como texto (caixas de imagem
    # costumam ser maiores que a parte visível)
    # O aparo não passa do conteúdo do próprio recorte (2016: o traço da raiz
    # de "√2" fica dentro da faixa da linha de cima e o aparo cortava o "√2").
    def conteudo(c):
        dentro = lambda o: c[0] <= (o["x0"] + o["x1"]) / 2 <= c[2] and c[1] <= (o["top"] + o["bottom"]) / 2 <= c[3]
        objs = [ch for ln in linhas if ln.get("usada") for ch in ln["chars"] if dentro(ch)]
        objs += [o for o in pg.lines + pg.curves + pg.rects + pg.images if dentro(o)]
        return (min(o["top"] for o in objs), max(o["bottom"] for o in objs)) if objs else (c[3], c[1])
    for _, t, (c, _m) in itens:
        topo_c, base_c = conteudo(c) if _m == "fórmula" or any(c is s for s in sem_credito) else (c[3], c[1])
        for ln in linhas:
            if ln.get("usada") or min(ln["bottom"], c[3] + FOLGA) - max(ln["top"], c[1] - FOLGA) <= 0:
                continue
            if (ln["top"] + ln["bottom"]) / 2 > (c[1] + c[3]) / 2:
                c[3] = min(c[3], max(ln["top"] - 1 - FOLGA, base_c))
            else:
                c[1] = max(c[1], min(ln["bottom"] + 1 + FOLGA, topo_c))
    # recorte que ficou sem altura depois de aparado não tinha conteúdo próprio
    itens = [it for it in itens if it[1] != "figura" or it[2][0][3] - it[2][0][1] >= 3]
    # 1ª passada: linhas complexas viram recorte e incorporam índices colados
    for ln in linhas:
        if ln.get("usada"):
            continue
        texto, complexa = _texto_linha(ln)
        if complexa:
            ln["usada"] = True
            cx = [ln["x0"], ln["top"], ln["x1"], ln["bottom"]]
            absorver(cx, formula=True)
            itens.append((cx[1], "figura", (cx, "fórmula")))
            revisar.add("fórmula recortada como imagem")
    # recortes de fórmula na mesma faixa de altura viram um só
    formulas_it = [it for it in itens if it[1] == "figura" and it[2][1] == "fórmula"]
    outros = [it for it in itens if not (it[1] == "figura" and it[2][1] == "fórmula")]
    juntas = []
    for _, _, (cx, _m) in sorted(formulas_it, key=lambda it: it[2][0][1]):
        for j in juntas:
            if cx[1] < j[3] and j[1] < cx[3]:
                j[:] = [min(j[0], cx[0]), min(j[1], cx[1]), max(j[2], cx[2]), max(j[3], cx[3])]
                break
        else:
            juntas.append(cx[:])
    itens = outros + [(j[1], "figura", (j, "fórmula")) for j in juntas]
    # 2ª passada: o resto é texto
    anterior = None  # linha de texto logo acima (sem figura no meio)
    tops_fig = [t for t, tipo, _d in itens if tipo == "figura"]
    if POEMA_ANTIGO:
        livres = [ln for ln in linhas if not ln.get("usada")]
        ordem = _colunas(livres)
        normais = [ln for ln in livres if tam_reg and statistics.median(c["size"] for c in ln["chars"]) >= tam_reg * 0.95]
        curtas = sum(ln["x1"] < bloco_x1 - 0.15 * (bloco_x1 - bloco_x0) for ln in normais)
        if numerado or ordem is not None or (len(normais) >= 4 and curtas >= 0.6 * len(normais)):
            return sorted(itens + _versos(ordem or [(ln["top"], ln) for ln in livres], tops_fig), key=lambda t: t[0])
    for ln in linhas:
        if ln.get("usada"):
            continue
        texto, _ = _texto_linha(ln)
        # layout: linha centralizada (equação) é parágrafo próprio; recuo
        # de primeira linha abre parágrafo
        esq, dir_ = ln["x0"] - bloco_x0, bloco_x1 - ln["x1"]
        centro = esq > 12 and dir_ > 12 and abs(esq - dir_) < 10
        # linha colada à de cima: espaço entre as duas menor que meia linha
        # e nenhuma figura entre elas
        colada = anterior is not None and ln["top"] - anterior["ln"]["bottom"] < 0.5 * (ln["bottom"] - ln["top"]) \
            and not any(anterior["ln"]["bottom"] <= t <= ln["top"] for t in tops_fig)
        if centro:
            if colada and anterior["centro"]:
                # legenda ou título centralizado em várias linhas (2017-2019):
                # um parágrafo só, sem linha em branco entre as linhas
                d = itens[anterior["i"]]
                itens[anterior["i"]] = (d[0], d[1], d[2].rstrip("\n"))
                texto = texto + "\n"
            else:
                texto = "\n" + texto + "\n"
        elif 8 < esq < 40 and dir_ < 25 and tam_reg and statistics.median(c["size"] for c in ln["chars"]) >= tam_reg * 0.95:
            # recuo abre parágrafo só se a linha de cima terminou (pontuação
            # final ou linha curta); senão é continuação de item de lista
            # com recuo (2016-2021: "linhas em branco no meio dos itens")
            fim_ant = anterior["texto"].rstrip() if colada else ""
            terminou = (not colada or anterior["centro"] or re.search(r"[.:;!?…\"”)]$", fim_ant)
                        or anterior["ln"]["x1"] < bloco_x1 - 20)
            if terminou:
                texto = "\n" + texto
        anterior = {"ln": ln, "centro": centro, "i": len(itens), "texto": texto}
        itens.append((ln["top"], "linha", texto))
    return sorted(itens, key=lambda t: t[0])


def _sem_moldura(vetores, pg, chars_reg):
    """Tira de vetores a moldura de um quadro só de texto: traços finos ligados entre si, todos na borda de um
    retângulo que tem letras dentro e nenhum outro desenho (2004 T20 e T26: poema em quadro virava figura)."""
    fino = lambda o: min(o["x1"] - o["x0"], o["bottom"] - o["top"]) <= 1.5
    finos = [o for o in vetores if fino(o)]
    grupos = []
    for o in finos:  # agrupa os traços que se encostam
        toca = [g for g in grupos if any(o["x0"] <= q["x1"] + 1.5 and q["x0"] <= o["x1"] + 1.5
                                         and o["top"] <= q["bottom"] + 1.5 and q["top"] <= o["bottom"] + 1.5 for q in g)]
        novo = [o] + [q for g in toca for q in g]
        grupos = [g for g in grupos if not any(g is h for h in toca)] + [novo]
    fora = set()
    for g in grupos:
        x0, x1 = min(o["x0"] for o in g), max(o["x1"] for o in g)
        t0, t1 = min(o["top"] for o in g), max(o["bottom"] for o in g)
        if x1 - x0 < 50 or t1 - t0 < 30:
            continue
        borda = lambda o: o["x1"] <= x0 + 2 or o["x0"] >= x1 - 2 or o["bottom"] <= t0 + 2 or o["top"] >= t1 - 2
        dentro = lambda o: x0 + 2 < (o["x0"] + o["x1"]) / 2 < x1 - 2 and t0 + 2 < (o["top"] + o["bottom"]) / 2 < t1 - 2
        ids = {id(o) for o in g}
        # quadro isolado: nenhum outro desenho dentro nem a menos de 10 pt (o quadro de baixo de uma tabela dupla,
        # 1998 T22, continua figura)
        perto = lambda o: o["x0"] < x1 + 10 and o["x1"] > x0 - 10 and o["top"] < t1 + 10 and o["bottom"] > t0 - 10
        if (all(borda(o) for o in g) and sum(dentro(c) for c in chars_reg) >= 20
                and not any(perto(o) for o in pg.lines + pg.rects + pg.curves + pg.images if id(o) not in ids)):
            fora |= ids
    return [o for o in vetores if id(o) not in fora]


def _numeros_de_verso(linhas) -> bool:
    """Número de verso/linha na margem esquerda (letra menor, outra linha de base: vinha como linha própria no meio
    do poema, 2008 T12 e 2006 T05) vai para a linha de texto à direita dele, em ln["num"]. Pelo menos 2 números."""
    if not linhas:
        return False
    tam = statistics.median(c["size"] for ln in linhas for c in ln["chars"])
    meio = lambda ln: (ln["top"] + ln["bottom"]) / 2
    nums = [ln for ln in linhas if re.fullmatch(r"\d{1,3}", ln["texto"])
            and statistics.median(c["size"] for c in ln["chars"]) < tam * 0.85]
    pares = []
    for n in nums:
        alvos = [ln for ln in linhas if ln not in nums and ln["x0"] > n["x1"] + 2 and abs(meio(ln) - meio(n)) < 3]
        if alvos:
            pares.append((n, min(alvos, key=lambda ln: (round(abs(meio(ln) - meio(n))), ln["x0"]))))
    if len(pares) < 2:
        return False
    for n, alvo in pares:
        alvo["num"] = n["texto"]
        linhas.remove(n)
    return True


def _colunas(livres):
    """Poema em duas colunas (2005 T01, T20, T58; 2007 T27): versos na mesma altura vinham juntos numa linha.
    Acha o corredor entre as colunas (o ponto coberto por mais vãos de 10 pt ou mais) e, em cada sequência de
    linhas que não atravessam o corredor (com 3 ou mais linhas partidas por ele), põe a coluna da esquerda
    inteira e depois a da direita. Devolve [(chave de ordem, linha)] ou None se não há colunas."""
    vaos = []
    for ln in livres:
        cs = sorted(ln["chars"], key=lambda c: c["x0"])
        vaos += [(a["x1"], b["x0"]) for a, b in zip(cs, cs[1:]) if b["x0"] - a["x1"] >= 10]
    if len(vaos) < 3:
        return None
    pts = sorted({v for par in vaos for v in par})
    n, xc = max(((sum(a <= (p + q) / 2 <= b for a, b in vaos), (p + q) / 2) for p, q in zip(pts, pts[1:])),
                default=(0, 0))
    if n < 3:
        return None

    def partes(ln):
        e = [c for c in ln["chars"] if (c["x0"] + c["x1"]) / 2 < xc]
        d = [c for c in ln["chars"] if (c["x0"] + c["x1"]) / 2 >= xc]
        if e and d:
            # partida só com vão de verdade no corredor (o espaço entre palavras de uma linha corrida é menor)
            if min(c["x0"] for c in d) - max(c["x1"] for c in e) < 5:
                return "X", None, None
            return "S", e, d
        return ("L", e, None) if e else ("R", None, d)

    def pedaco(ln, cs, com_num):
        cs = sorted(cs, key=lambda c: c["x0"])
        novo = {k: v for k, v in ln.items() if com_num or k != "num"}
        novo.update(chars=cs, texto="".join(c["text"] for c in cs), x0=min(c["x0"] for c in cs),
                    x1=max(c["x1"] for c in cs), top=min(c["top"] for c in cs), bottom=max(c["bottom"] for c in cs))
        return novo

    ordem, corrida, achou = [], [], False

    def fecha():
        nonlocal achou
        # coluna da esquerda só de rótulos curtos ("Proposta 1:", 1998 T37) é quadro de itens, não poema
        esq_txt = ["".join(c["text"] for c in e) for k, _ln, e, _d in corrida if k == "S"]
        if len(esq_txt) >= 3 and statistics.median(len(s) for s in esq_txt) >= 12:
            achou = True
            esq = [pedaco(ln, e, True) for k, ln, e, d in corrida if e]
            dir_ = [pedaco(ln, d, False) for k, ln, e, d in corrida if d]
            base = corrida[0][1]["top"]
            ordem.extend((base + i * 1e-3, ln) for i, ln in enumerate(esq + dir_))
        else:
            ordem.extend((ln["top"], ln) for _k, ln, _e, _d in corrida)
        corrida.clear()

    for ln in sorted(livres, key=lambda l: l["top"]):
        k, e, d = partes(ln)
        if k == "X":
            fecha()
            ordem.append((ln["top"], ln))
        else:
            corrida.append((k, ln, e, d))
    fecha()
    return ordem if achou else None


def _versos(ordem, tops_fig):
    """Itens de texto de um poema: uma linha por verso, número do verso na frente; linha em branco só onde o
    espaço até a linha de cima é maior que o comum (estrofe), na volta para o alto (2ª coluna) ou depois de figura."""
    vaos = [b["top"] - a["bottom"] for (_x, a), (_y, b) in zip(ordem, ordem[1:]) if b["top"] - a["bottom"] >= -2]
    comum = statistics.median(vaos) if vaos else 0.0
    itens, ant = [], None
    for chave, ln in ordem:
        texto, _ = _texto_linha(ln)
        if ln.get("num"):
            texto = f"{ln['num']} {texto}"
        if ant is not None:
            vao = ln["top"] - ant["bottom"]
            figura = any(ant["bottom"] <= t <= ln["top"] for t in tops_fig)
            # troca de letra pequena (crédito) para a normal: começa outro texto (2007 T27: "Gonçalves Dias." / "Macunaíma")
            tam = lambda l: statistics.median(c["size"] for c in l["chars"])
            if figura or vao < -2 or vao > comum + 0.4 * (ln["bottom"] - ln["top"]) or tam(ant) < 0.85 * tam(ln):
                texto = "\n" + texto
        ant = ln
        itens.append((chave, "linha", texto))
    return itens


def _tirar_credito(pg, c, linhas, tam_reg) -> bool:
    """Tira da figura c as linhas de crédito da borda de baixo (ou de cima) e as devolve ao texto.
    Crédito: linha com marca de fonte ("(com adaptações)", "Fonte:", "Disponível", ", 2003"...), linha
    menor que o texto e alinhada à direita da figura, ou 1ª linha de um crédito cuja 2ª linha já está
    fora, terminando no mesmo ponto à direita (2008 T22: "Raymong A. Serway e John W. Jewett. Princípios").
    Só sai linha que fica fora do desenho: nenhum traço ou imagem da figura na altura dela ou além (a
    linha "total" de uma tabela fica entre os fios dela). Repete para crédito em mais de uma linha.
    Devolve True se tirou algum crédito."""
    tirou = False
    desenho = [o for o in pg.images + pg.lines + pg.rects + pg.curves
               if c[0] <= (o["x0"] + o["x1"]) / 2 <= c[2] and c[1] <= (o["top"] + o["bottom"]) / 2 <= c[3]]
    # desenho na mesma faixa horizontal da linha (2005 T17: a molécula começa na altura do crédito, à esquerda)
    # (traço miúdo dentro da altura da própria linha, como o sublinhado do "º" de "nº", é da linha)
    debaixo = lambda ln: [o for o in desenho if o["x1"] > ln["x0"] and o["x0"] < ln["x1"]
                          and not (o["x1"] - o["x0"] < 6 and o["top"] >= ln["top"] - 1 and o["bottom"] <= ln["bottom"] + 1)]
    texto = lambda ln: "".join(ch["text"] for ch in ln["chars"])
    miuda = lambda ln: len(texto(ln).strip()) <= 2  # "º" de "nº" solto numa linha própria

    def eh_credito(ln):
        pequena = tam_reg and statistics.median(ch["size"] for ch in ln["chars"]) < tam_reg * 0.9
        if RE_CREDITO.search(texto(ln)) or (pequena and abs(ln["x1"] - c[2]) < 4):
            return True
        return any(not o.get("usada") and RE_CREDITO.search(texto(o)) and 0 <= o["top"] - ln["bottom"] <= 4
                   and abs(o["x1"] - ln["x1"]) < 2 for o in linhas)

    def soltar(ln, corte, abaixo):
        """Devolve ln ao texto, com os "º" soltos colados nela; o que outra linha da figura tiver do
        outro lado do corte (2007 T23: "20, n.º 5," na mesma linha que "total" da tabela) vem junto."""
        ln["usada"] = False
        for o in list(linhas):  # cópia: a linha que fica vazia sai da lista
            if o is ln or not o.get("usada"):
                continue
            na_linha = lambda ch: ln["top"] - 1 <= (ch["top"] + ch["bottom"]) / 2 <= ln["bottom"] + 1
            if miuda(o) and all(na_linha(ch) for ch in o["chars"]):
                lado = list(o["chars"])  # o "º" entra no crédito; a linha dele fica vazia
            else:
                lado = [ch for ch in o["chars"] if ((ch["top"] + ch["bottom"]) / 2 > corte) == abaixo]
                if not (lado and len(lado) < len(o["chars"]) and all(na_linha(ch) for ch in lado)):
                    continue
            if lado:
                o["chars"] = [ch for ch in o["chars"] if ch not in lado]
                ln["chars"] = sorted(ln["chars"] + lado, key=lambda ch: ch["x0"])
                if not o["chars"]:
                    linhas.remove(o)
                for d in (o, ln) if o["chars"] else (ln,):
                    d["top"] = min(ch["top"] for ch in d["chars"]); d["bottom"] = max(ch["bottom"] for ch in d["chars"])
                    d["x0"] = min(ch["x0"] for ch in d["chars"]); d["x1"] = max(ch["x1"] for ch in d["chars"])
                    d["texto"] = texto(d)

    while True:
        dentro = [ln for ln in linhas if ln.get("usada") and not miuda(ln) and ln["top"] >= c[1] - 1
                  and ln["bottom"] <= c[3] + 1 and ln["x0"] >= c[0] - 1 and ln["x1"] <= c[2] + 1]
        if not dentro:
            return tirou
        baixo = max(dentro, key=lambda ln: (round(ln["bottom"]), ln["top"]))
        cima = min(dentro, key=lambda ln: (round(ln["top"]), -ln["bottom"]))
        if (baixo["bottom"] >= c[3] - 6 and eh_credito(baixo)
                and not any(o["bottom"] > baixo["top"] + 0.5 for o in debaixo(baixo))):
            # o corte não sobe acima do desenho (a linha de baixo da tabela fica, 2003 T57)
            c[3] = max([baixo["top"] - 1] + [o["bottom"] + 0.5 for o in desenho if o["bottom"] <= baixo["top"] + 0.5])
            soltar(baixo, c[3], True)
        elif (cima["top"] <= c[1] + 6 and eh_credito(cima)
                and not any(o["top"] < cima["bottom"] - 0.5 for o in debaixo(cima))):
            c[1] = min([cima["bottom"] + 1] + [o["top"] - 0.5 for o in desenho if o["top"] >= cima["bottom"] - 0.5])
            soltar(cima, c[1], False)
        else:
            return tirou
        tirou = True


def _fronteira(pg, a, b, x0, x1):
    """Altura que separa a alternativa a da b (b abaixo, mesma coluna): o
    meio da maior faixa vazia entre as duas, considerando letras e objetos."""
    ocup, desenho, letras = [], [], []
    for o in pg.chars + pg.images + pg.lines + pg.rects + pg.curves:
        if o.get("object_type") == "char" and not o["text"].strip():
            continue
        # só objetos com o centro nesta coluna (a caixa de uma imagem da
        # coluna vizinha pode passar do corredor)
        if x0 <= (o["x0"] + o["x1"]) / 2 <= x1 and o["bottom"] > a["top"] and o["top"] < b["top"]:
            # fio vertical que separa as colunas da página (passa acima de a
            # e abaixo de b): não é desenho de nenhuma alternativa e, contado
            # como ocupado, apagava a faixa vazia entre elas
            if o.get("object_type") != "char" and o["x1"] - o["x0"] < 2 \
                    and o["top"] < a["top"] - 5 and o["bottom"] > b["top"] + 5:
                continue
            if o.get("object_type") == "char":
                letras.append(o)
            else:
                desenho.append([o["x0"], o["top"], o["x1"], o["bottom"]])
    # Só texto comum entre a e b (sem desenho, letras do mesmo tamanho): é o
    # caso de 2021, com linhas tão juntas que a última linha de a encosta no
    # topo da letra de b. Aí a base da caixa das letras de cima é descontada
    # (é folga de descendente) e, se preciso, mede-se até o texto de b.
    texto_ab = [o for o in letras if not ex.fonte_de_alternativa(o["fontname"])]
    med = statistics.median(o["size"] for o in texto_ab) if texto_ab else 0
    simples = not desenho and texto_ab and all(0.9 * med <= o["size"] <= 1.1 * med for o in texto_ab) \
        and not any(re.search(r"symbol|math", o["fontname"], re.I) for o in texto_ab)
    for o in letras:
        fim_c = o["bottom"] - 0.22 * o["size"] if simples and o["top"] < b["top"] - 3 else o["bottom"]
        ocup.append((max(o["top"], a["top"]), min(fim_c, b["top"])))
    # fio horizontal que separa as linhas de uma grade de alternativas (2020:
    # numerais maias A/D, B/E, C): ocupa a coluna toda e não tem nada colado
    # acima nem abaixo (eixo de gráfico e borda de tabela têm). É a fronteira.
    if desenho and "x1" in b:
        larg = x1 - x0
        for d in sorted(desenho, key=lambda d: -d[1]):
            if d[3] - d[1] < 1.5 and d[2] - d[0] >= 0.8 * larg and a["top"] + 3 < d[1] < b["top"] - 3:
                perto = [o for o in desenho if o is not d and o[1] < d[3] + 4 and o[3] > d[1] - 4
                         and not (o[3] - o[1] < 1.5 and abs(o[1] - d[1]) < 0.5)] + \
                        [o for o in letras if o["top"] < d[3] + 4 and o["bottom"] > d[1] - 4]
                if not perto:
                    return (d[1] + d[3]) / 2
    # traço de fração + o que está colado acima e abaixo dele = bloco único
    for d in desenho:
        if d[3] - d[1] < 1.5 and d[2] - d[0] < 80:
            t0 = list(d)  # distâncias medidas a partir do traço, sem encadear
            # todos os caracteres da coluna (o denominador pode passar da letra b)
            for c in [c for c in pg.chars if c["text"].strip() and x0 <= (c["x0"] + c["x1"]) / 2 <= x1]:
                if c["x1"] > t0[0] - 1 and c["x0"] < t0[2] + 1 and (0 <= t0[1] - c["bottom"] <= 4.5 or 0 <= c["top"] - t0[3] <= 4.5):
                    d[:] = [min(d[0], c["x0"]), min(d[1], c["top"]), max(d[2], c["x1"]), max(d[3], c["bottom"])]
    # traços que se tocam formam um bloco sólido (um gráfico inteiro, e não
    # as linhas de grade com espaços entre elas)
    solidos = _juntar_sobrepostas_v(desenho)
    # desenho que atravessa a linha da letra de b começa acima dela: o topo
    # dele é a fronteira (o desenho inteiro é da alternativa b)
    cruzam = [c for c in solidos if c[1] < b["top"] < c[3] and c[1] >= a["top"] - 2]
    if cruzam:
        limite = min(c[1] for c in cruzam)
        # rótulo colado no topo do desenho de b (o "R$" do eixo, logo acima
        # da seta) é desse desenho, não da alternativa de cima (2020)
        # rótulo = letras pequenas ou texto curto (até 3 caracteres, "R$");
        # uma fórmula da alternativa de cima colada num sinal de raiz não é
        corpo = _corpo(pg)
        # só quando o desenho de b é grande (gráfico, figura); sinal de raiz não
        mudou = max(c[3] - c[1] for c in cruzam) >= 25
        while mudou:
            mudou = False
            colados = [o for o in letras if not ex.fonte_de_alternativa(o["fontname"])
                       and o["top"] < limite <= o["bottom"] + 3 and o["top"] > a["top"] + 1]
            if colados and (len(colados) <= 3 or all(corpo and o["size"] < 0.85 * corpo for o in colados)):
                limite, mudou = min(o["top"] for o in colados), True
        # rótulo solto acima do desenho de b (2020: "V⃗₀" com a seta, acima
        # da mesa): a separação entre as alternativas é a faixa vazia bem
        # maior que as outras, não a que encosta no desenho
        livre = _faixa_maior(ocup + [(max(c[1], a["top"]), min(c[3], limite)) for c in solidos if c[1] < limite],
                             a["top"], limite, solidos, letras, _corpo(pg))
        return livre if livre is not None else max(a["top"], limite - 0.5)
    for c in solidos:
        ocup.append((max(c[1], a["top"]), min(c[3], b["top"])))
    ocup.sort()
    # faixas vazias entre a e b; a fronteira é a faixa vazia mais próxima de
    # b (a mais larga pode estar dentro de a, como entre o traço e o
    # denominador de uma fração)
    vazias, y = [], a["top"]
    for t, fim in ocup:
        if t - y >= 0.8:
            vazias.append((y, t))
        y = max(y, fim)
    if b["top"] - y >= 0.8:
        vazias.append((y, b["top"]))
    # 2021: linhas tão juntas que a última linha de a passa do topo da letra
    # de b (a letra é mais alta que o texto). Se não sobrou espaço vazio logo
    # acima de b, mede até o topo do TEXTO de b, não da letra.
    if simples and (not vazias or vazias[-1][1] < b["top"] - 3):
        texto_b = [c for c in pg.chars if c["text"].strip() and not ex.fonte_de_alternativa(c["fontname"])
                   and b.get("x1", b["top"]) <= c["x0"] <= b.get("x1", 0) + 20 and abs(c["top"] - b["top"]) < 4] \
            if pg is not None and "x1" in b else []
        inicio = vazias[-1][1] if vazias else a["top"]
        linha = [o for o in letras if inicio - 0.5 <= o["top"] < b["top"] - 3]
        if texto_b and linha:
            tam = statistics.median(c["size"] for c in texto_b)
            # só uma linha de texto comum (não matriz, colchete alto ou fração)
            uma_linha = max(o["top"] for o in linha) - min(o["top"] for o in linha) < 1.5 \
                and all(0.9 * tam <= o["size"] <= 1.1 * tam for o in linha)
            tt = min(c["top"] for c in texto_b)
            fim = max(o["bottom"] - 0.22 * o["size"] for o in linha)
            if uma_linha and fim < tt - 0.5:
                return (fim + tt) / 2
    # desenho de b em partes separadas acima da letra (2020: numeral maia
    # com pontos em cima e barras embaixo da letra; rótulo acima do gráfico)
    livre = _faixa_maior(ocup, a["top"], b["top"], solidos, letras, _corpo(pg))
    if livre is not None:
        return livre
    if not vazias:
        # caixas dos caracteres se sobrepõem (frações, colchetes altos): procura
        # a faixa sem tinta na imagem da região
        y = _faixa_branca(pg, a, b, x0, x1)
        return y if y is not None else b["top"] - 0.3
    y0, y1 = vazias[-1]
    return (y0 + y1) / 2


_CORPO = {}


def _corpo(pg):
    """Tamanho mediano das letras da página (corpo do texto)."""
    if id(pg) not in _CORPO:
        tams = [c["size"] for c in pg.chars if c["text"].strip()]
        _CORPO[id(pg)] = statistics.median(tams) if tams else None
    return _CORPO[id(pg)]


def _faixa_maior(ocup, y_ini, y_fim, solidos, letras=(), corpo=None):
    """Meio da faixa vazia entre y_ini e y_fim que é bem maior que a faixa
    mais próxima de y_fim (≥ 6 pt e ≥ 2 vezes), quando entre ela e y_fim há
    desenho (o desenho da alternativa de baixo começa acima da letra, em
    partes separadas). Sem esse caso, None: vale a regra de sempre."""
    vazias, y = [], y_ini
    for t, fim in sorted(ocup):
        if t - y >= 0.8:
            vazias.append((y, t))
        y = max(y, fim)
    if y_fim - y >= 0.8:
        vazias.append((y, y_fim))
    if len(vazias) < 2:
        return None
    perto = vazias[-1]
    maior = max(vazias[:-1], key=lambda v: v[1] - v[0])
    largura = lambda v: v[1] - v[0]
    if largura(maior) < 6 or largura(maior) < 2 * largura(perto):
        return None
    if not any(maior[1] - 0.5 <= c[1] < y_fim and c[3] - c[1] >= 1 for c in solidos):
        return None
    # texto em tamanho normal entre a faixa e a letra (fórmula com raiz,
    # linha de texto): a regra é só para desenho e rótulo pequeno
    if corpo and any(maior[1] - 0.5 <= o["top"] < y_fim and o["size"] >= 0.85 * corpo
                     and not ex.fonte_de_alternativa(o["fontname"]) for o in letras):
        return None
    return (maior[0] + maior[1]) / 2


def _faixa_branca(pg, a, b, x0, x1):
    """Altura de corte entre a e b pela tinta da imagem renderizada: o meio
    da faixa branca mais larga; sem faixa branca, a linha com menos tinta no
    meio do intervalo. A busca vai um pouco abaixo do topo da letra b,
    porque fórmulas altas ficam centradas na letra e sobem acima dela."""
    if pg is None or b["top"] - a["top"] < 4:
        return None
    escala = 4  # 288 dpi
    altura_b = (b.get("bottom") or b["top"] + 10) - b["top"]
    caixa = (max(0, x0), max(0, a["top"]), min(pg.width, x1), min(pg.height, b["top"] + 0.6 * altura_b))
    im = pg.crop(caixa).to_image(resolution=72 * escala).original.convert("L")
    w, h = im.size
    px = im.load()
    tinta = [sum(1 for x in range(w) if px[x, yy] < 200) for yy in range(h)]
    melhor, ini = None, None
    for yy, t in enumerate(tinta + [1]):
        if t == 0 and ini is None:
            ini = yy
        elif t and ini is not None:
            if ini > 0 and (melhor is None or yy - ini > melhor[1] - melhor[0]):
                melhor = (ini, yy)
            ini = None
    if melhor and melhor[1] - melhor[0] >= 2:
        return caixa[1] + (melhor[0] + melhor[1]) / 2 / escala
    lo, hi = int(h * 0.25), int(h * 0.85)
    if hi <= lo:
        return None
    meio = h / 2
    yy = min(range(lo, hi), key=lambda r: (tinta[r], abs(r - meio)))
    return caixa[1] + yy / escala


def _zonas_alternativas(ms, r, topo_texto, pg=None):
    """Área de cada alternativa: da metade do espaço até a alternativa de
    cima até a metade do espaço até a de baixo, na mesma coluna; à direita,
    até a coluna de alternativas seguinte (alternativas em grade)."""
    colunas = []
    for m in sorted(ms, key=lambda m: m["x0"]):
        for col in colunas:
            if abs(col[0]["x0"] - m["x0"]) < 10:
                col.append(m)
                break
        else:
            colunas.append([m])
    zonas = {}
    for col in colunas:
        col.sort(key=lambda m: m["top"])
        passo = statistics.median([b["top"] - a["top"] for a, b in zip(col, col[1:])]) if len(col) > 1 else 60.0
        for i, m in enumerate(col):
            direita = min([o["x0"] - 2 for o in ms if o["x0"] > m["x0"] + 20 and abs(o["top"] - m["top"]) < passo] or [r[2]])
            # 1ª da coluna: último espaço vazio entre o fim do enunciado e ela
            # (o desenho da alternativa pode subir acima da letra)
            topo = _fronteira(pg, col[i - 1], m, m["x0"], direita) if i else max(topo_texto, _fronteira(pg, {"top": topo_texto}, m, m["x0"], direita))
            base = _fronteira(pg, m, col[i + 1], m["x0"], direita) if i + 1 < len(col) else r[3]
            zonas[m["letra"]] = (m, [m["x1"] + 0.5, topo, direita, base])
    # grade: as primeiras de cada coluna que estão na mesma linha começam na
    # mesma altura (2020: o topo do desenho da D ficava fora de qualquer área)
    primeiras = [min(col, key=lambda m: m["top"]) for col in colunas]
    for m in primeiras:
        mesma = [o for o in primeiras if abs(o["top"] - m["top"]) < 5]
        if len(mesma) > 1:
            zonas[m["letra"]][1][1] = min(zonas[o["letra"]][1][1] for o in mesma)
    return zonas


NORMALIZA = str.maketrans(dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹ⁿⁱᵃˣʸᵇᵒᶜ₀₁₂₃₄₅₆₇₈₉ₐₑₒₓₕₖₗₘₙₚₛₜᵣᵢⱼᵤᵥ",
                                     "0123456789niaxyboc0123456789aeoxhklmnpstrijuv")))


def _conferir(pdf, q, faixas_cab, cortes, blocos, alternativas):
    """Compara as letras e números do PDF com os do texto produzido, por um
    caminho independente da conversão (todos os caracteres dos pedaços).
    Falta: caractere que não está no texto nem na imagem salva (que inclui a
    margem FOLGA). Sobra: texto que repete o que está dentro de um recorte,
    ou que não existe no PDF."""
    from collections import Counter

    def contar(margem):
        cont = Counter()
        for ip, r in q["pedacos"]:
            vistos = []
            for c in pdf.pages[ip].chars:
                t = _texto_char(c)
                if not t.strip() or ex.fonte_de_alternativa(c["fontname"]) or "(cid:" in t:
                    continue
                cx, cy = (c["x0"] + c["x1"]) / 2, (c["top"] + c["bottom"]) / 2
                if not (r[0] <= cx <= r[2] and r[1] <= cy <= r[3]):
                    continue
                if any(i == ip and h["top"] - 1 <= cy <= h["bottom"] + 1 for i, h in q["cabecalhos"]):
                    continue  # linha do cabeçalho "QUESTÃO N"
                if any(i == ip and b[0] - margem <= cx <= b[2] + margem and b[1] - margem <= cy <= b[3] + margem
                       for i, b in cortes):
                    continue  # aparece na imagem de um recorte
                if any(f[0] - 1 <= cx <= f[2] + 1 and f[1] - 1 <= cy <= f[3] + 1 for f in CAIXAS_FIXAS.get(ip, [])):
                    continue  # linha conferida à vista: o PDF não deixa ler as letras dela
                if any(v[0] == t and abs(v[1] - c["x0"]) < 1 and abs(v[2] - c["top"]) < 1 for v in vistos[-6:]):
                    continue  # glifo repetido no mesmo lugar
                vistos.append((t, c["x0"], c["top"]))
                # ligadura do PDF ("ﬁ") conta como as letras separadas, como no texto
                # da questão (desfaz_ligaduras); antes dava "faltam: ﬁ; sobram: fi"
                t = t.translate(LIGADURAS)
                cont.update(ch for ch in t.translate(NORMALIZA).translate(SEM_CIRCUNFLEXO) if ch.isalnum())
        return cont
    saida = " ".join([b["texto"] for b in blocos if b["tipo"] == "texto"] + list(alternativas.values()))
    for ip in {ip for ip, _r in q["pedacos"]}:  # linhas conferidas à vista: fora da conta (pulo acima)
        for _top, _x0, texto, _area, _rotulo in LINHAS_FIXAS.get(ip, []):
            if texto:
                saida = saida.replace(texto, " ")
    # o "Â" do ângulo (A + circunflexo desenhado) conta como A dos dois lados
    out_chars = Counter(ch for ch in saida.translate(NORMALIZA).translate(SEM_CIRCUNFLEXO) if ch.isalnum())
    fmt = lambda c: "".join(sorted(c.elements()))[:40]
    return fmt(contar(FOLGA) - out_chars), fmt(out_chars - contar(0))


# títulos de texto de apoio que saem do texto: "Texto para as questões ..." e, em 2010, "Figura para as
# questões 5 e 6" e "A partir do gráfico a seguir, responda às questões 11 e 12." (este, de fonte ilegível no PDF)
TITULO_TEXTO_BASE = re.compile(r"^\s*(?:Textos? para as? [Qq]uestões? (?:de )?\d+ (?:a|e) \d+\.?"
                               r"|(?:Figura|Gráfico|Quadro) para as questões \d+ e \d+\.?"
                               r"|A partir d[oa] [^,\n]{1,40}, responda às questões \d+ e \d+\.?)\s*")
SEM_CIRCUNFLEXO = str.maketrans("ÂÊÎÔÛâêîôû", "AEIOUaeiou")
LIGADURAS = str.maketrans({"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl"})


def _alternativas_raster(pdf, pedacos) -> dict:
    """{letra: (página, caixa)} quando cada letra A-E da questão tem, logo à
    direita, uma imagem (bitmap) que a contém na vertical. Procura a página
    inteira na faixa vertical da questão, porque essas alternativas podem
    atravessar o corredor entre as colunas."""
    achadas, letras = {}, {}
    for ip in sorted({ip for ip, _ in pedacos}):
        pg = pdf.pages[ip]
        topo = min(r[1] for j, r in pedacos if j == ip)
        base = max(r[3] for j, r in pedacos if j == ip)
        # a letra tem de estar na coluna da própria questão: sem isso, uma
        # questão de alternativas vetoriais herdava as imagens da vizinha
        # (ENEM 2025 Q108 recebeu as alternativas da Q107)
        esq = min(r[0] for j, r in pedacos if j == ip)
        dir_ = max(r[2] for j, r in pedacos if j == ip)
        for c in pg.chars:
            if not ex.fonte_de_alternativa(c["fontname"]) or c["text"] not in "ABCDE" or c["text"] in achadas:
                continue
            if not topo <= c["top"] <= base or not esq - 2 <= c["x0"] <= dir_:
                continue
            if ALTERNATIVAS_FATIADAS and not any(j == ip and r[0] - 2 <= c["x0"] <= r[2] and r[1] <= c["top"] <= r[3]
                                                 for j, r in pedacos):
                continue  # letra fora dos pedaços da questão (2ª apl. D2 Q137 pegava as letras da Q136)
            meio = (c["top"] + c["bottom"]) / 2
            cand = [i for i in pg.images if 0 <= i["x0"] - c["x1"] <= 30 and i["top"] <= meio <= i["bottom"]]
            if cand:
                i = min(cand, key=lambda i: i["x0"] - c["x1"])
                achadas[c["text"]] = (ip, (i["x0"], i["top"], i["x1"], i["bottom"]))
                letras[c["text"]] = (c["top"], c["bottom"])
    if sorted(achadas) != list("ABCDE"):
        return {}
    if ALTERNATIVAS_FATIADAS:
        # mesma imagem para várias letras: cada letra fica com a faixa dela (do meio do espaço até a letra de cima
        # ao meio do espaço até a de baixo; a 1ª e a última vão até a borda da imagem)
        grupos: dict = {}
        for L, v in achadas.items():
            grupos.setdefault(v, []).append(L)
        for (ip, cx), ls in grupos.items():
            if len(ls) < 2:
                continue
            ls.sort(key=lambda L: letras[L][0])
            # corte entre duas letras: no meio da faixa branca mais alta da imagem entre elas (o meio do espaço
            # entre as letras deixava pedaço da figura vizinha: cubos, frações)
            cinza = pdf.pages[ip].crop(cx).to_image(resolution=144).original.convert("L")
            w, h = cinza.size
            linhas = [min(cinza.crop((0, y, w, y + 1)).getdata()) >= 200 for y in range(h)]
            def corte(a, b):
                ya, yb = max(0, int((a - cx[1]) * 2)), min(h, int((b - cx[1]) * 2))
                melhor, ini = None, None
                for y in range(ya, yb + 1):
                    if y < yb and linhas[y]:
                        ini = y if ini is None else ini
                    elif ini is not None:
                        if melhor is None or y - ini > melhor[1] - melhor[0]:
                            melhor = (ini, y)
                        ini = None
                return cx[1] + (sum(melhor) / 2 if melhor else (ya + yb) / 2) / 2
            cortes = [corte(letras[ls[k]][0], letras[ls[k + 1]][1]) for k in range(len(ls) - 1)]
            for k, L in enumerate(ls):
                cima = cx[1] if k == 0 else cortes[k - 1]
                baixo = cx[3] if k == len(ls) - 1 else cortes[k]
                achadas[L] = (ip, (cx[0], cima, cx[2], baixo))
    return achadas


def estruturar(pdf, q: dict, pasta_img: Path, prefixo: str) -> dict:
    ex.marcar_sublinhados_da_questao(pdf, q)  # 2009+: só se a questão cita "sublinhad" (++trecho++)
    faixas_cab = ex.faixas_de_cabecalho(pdf, q)  # inclui as das outras questões (2009)
    revisar: set[str] = set()
    blocos, alternativas, alt_img = [], {}, {}
    n_fig = [0]

    cortes = []  # (página, caixa) de cada recorte, para a conferência
    _cab_pg = {}

    def cabecalhos_pg(ip):  # cabeçalhos "Questão N" de outras questões na página
        if ip not in _cab_pg:
            pg = pdf.pages[ip]
            proprios = {h["numero"] for j, h in q["cabecalhos"] if j == ip}
            lista = []
            for h in ex.cabecalhos(pg):
                if h["numero"] in proprios:
                    continue
                # largura do cabeçalho: o texto e a faixa decorativa colada nele
                x1 = h["x0"] + 60
                faixa = sorted((o for o in pg.curves + pg.rects + pg.lines
                                if o["top"] >= h["top"] - 4 and o["bottom"] <= h["bottom"] + 4 and o["x0"] >= h["x0"] - 5),
                               key=lambda o: o["x0"])
                for o in faixa:
                    if o["x0"] <= x1 + 15:
                        x1 = max(x1, o["x1"])
                lista.append(dict(h, x1=x1))
            _cab_pg[ip] = lista
        return _cab_pg[ip]
    caixas_de = {}  # caminho do recorte -> (página, caixa)

    def recortar(ip, c, limite=None, motivo=None):
        c = list(c)
        for j, h in q["cabecalhos"]:  # o cabeçalho "QUESTÃO N" nunca entra no recorte
            if j == ip and c[1] < h["bottom"] + 1 < c[3]:
                if ALTERNATIVAS_FATIADAS and not (h["x0"] < c[2] and h.get("x1", h["x0"] + 60) > c[0]):
                    continue  # cabeçalho em outra coluna (2ª apl. D2 Q137: cortava a alternativa E)
                c[1] = h["bottom"] + 1
        cortes.append((ip, tuple(c)))  # caixa do conteúdo; a imagem salva tem FOLGA a mais
        n_fig[0] += 1
        nome = f"{prefixo}_f{n_fig[0]}.png"
        pg = pdf.pages[ip]
        caixa = [max(0, c[0] - FOLGA), max(0, c[1] - FOLGA), min(pg.width, c[2] + FOLGA), min(pg.height, c[3] + FOLGA)]
        cheia = list(caixa)  # caixa com a folga inteira (antes de aparar pelas letras vizinhas)
        if motivo == "fórmula":
            # linha de texto recortada: a folga de cima e de baixo não pega
            # letras das linhas vizinhas (pedaços de letra cortados na imagem)
            for ch in pg.chars:
                cy = (ch["top"] + ch["bottom"]) / 2
                if not ch["text"].strip() or ch["x1"] <= caixa[0] or ch["x0"] >= caixa[2] or c[1] <= cy <= c[3]:
                    continue
                if cy < c[1] and ch["bottom"] > caixa[1]:
                    caixa[1] = min(c[1], ch["bottom"] + 0.3)
                elif cy > c[3] and ch["top"] < caixa[3]:
                    caixa[3] = max(c[3], ch["top"] - 0.3)
        if limite is not None:
            # a folga não passa da área da alternativa quando, na faixa de
            # folga, há objeto da vizinha (bolinha da letra, expoente, rótulo;
            # 2020). Traço da própria alternativa que passa da área fica.
            fora = lambda o: not (limite[0] <= (o["x0"] + o["x1"]) / 2 <= limite[2]
                                  and limite[1] <= (o["top"] + o["bottom"]) / 2 <= limite[3])
            objs = [o for o in pg.chars + pg.curves + pg.rects + pg.lines + pg.images
                    if (o.get("object_type") != "char" or o["text"].strip()) and fora(o)]
            def invade(x0, t, x1, b):
                return any(o["x1"] > x0 and o["x0"] < x1 and o["bottom"] > t and o["top"] < b for o in objs)
            if caixa[0] < min(limite[0], c[0]) and invade(caixa[0], caixa[1], min(limite[0], c[0]), caixa[3]):
                caixa[0] = min(limite[0], c[0])
            if caixa[1] < min(limite[1], c[1]) and invade(caixa[0], caixa[1], caixa[2], min(limite[1], c[1])):
                caixa[1] = min(limite[1], c[1])
            if caixa[2] > max(limite[2], c[2]) and invade(max(limite[2], c[2]), caixa[1], caixa[2], caixa[3]):
                caixa[2] = max(limite[2], c[2])
            if caixa[3] > max(limite[3], c[3]) and invade(caixa[0], max(limite[3], c[3]), caixa[2], caixa[3]):
                caixa[3] = max(limite[3], c[3])
        # nem passa do cabeçalho de outra questão logo abaixo (a faixa
        # "2020enem" do cabeçalho seguinte entrava na última alternativa)
        # (a faixa decorativa começa ~3 pt acima do texto "Questão N")
        for h in (cabecalhos_pg(ip) if limite is not None else []):
            if c[1] + 5 < h["top"] - 3.5 < caixa[3] and h["x0"] < caixa[2] and h["x1"] > caixa[0]:
                caixa[3] = h["top"] - 3.5
        if motivo == "fórmula" and (caixa[1] > cheia[1] or caixa[3] < cheia[3]):
            # A caixa da letra (char) nem sempre cobre a tinta: acento, raiz e
            # denominador de fração passam dela, e aparar pelas letras vizinhas
            # cortava o topo das letras (2020) ou o "2" de "3/2" (2021). Então
            # olha a tinta: a partir do conteúdo próprio, sobe (e desce) enquanto
            # houver tinta colada; para na primeira faixa em branco. Só aparece
            # tinta vizinha se ela encostar; aí fica o aparo pelas letras.
            esc = RESOLUCAO / 72
            cinza = pg.crop(tuple(cheia)).to_image(resolution=RESOLUCAO).original.convert("L")
            w, h = cinza.size
            px = cinza.load()
            vazia = lambda y: all(px[x, y] >= 200 for x in range(w))
            y0, y1 = int((c[1] - cheia[1]) * esc), int((c[3] - cheia[1]) * esc)
            y = y0 - 1 if caixa[1] > cheia[1] else -1  # só o lado que foi aparado
            while y >= 0 and not vazia(y):
                y -= 1  # tinta colada ao conteúdo (acento, traço da raiz)
            if y >= 0:
                while y >= 0 and vazia(y):
                    y -= 1  # faixa em branco até a tinta da linha vizinha
                caixa[1] = cheia[1] + (y + 2) / esc if y >= 0 else cheia[1]
            y = y1 + 1 if caixa[3] < cheia[3] else h
            while y < h and not vazia(y):
                y += 1  # tinta colada (denominador, índice)
            if y < h:
                while y < h and vazia(y):
                    y += 1
                caixa[3] = cheia[1] + (y - 1) / esc if y < h else cheia[3]
        caixa = tuple(caixa)
        img = pg.crop(caixa).to_image(resolution=RESOLUCAO).original.convert("RGB")
        # alternativa: objeto escondido por recorte do PDF (2020: letras e
        # traços de uma fórmula química em outro lugar da página) aumenta a
        # caixa sem aparecer; se a tinta visível ocupa bem menos, corta até ela
        tinta = Image.eval(img.convert("L"), lambda v: 255 if v < 245 else 0).getbbox() if limite is not None else None
        if tinta:
            esc = RESOLUCAO / 72
            fx, fy = FOLGA * esc, FOLGA * esc
            w, h = img.size
            novo = [max(0, tinta[0] - fx), max(0, tinta[1] - fy), min(w, tinta[2] + fx), min(h, tinta[3] + fy)]
            sobra_x, sobra_y = w - (novo[2] - novo[0]), h - (novo[3] - novo[1])
            if (sobra_x > 0.25 * w and sobra_x > 15 * esc) or (sobra_y > 0.25 * h and sobra_y > 15 * esc):
                img = img.crop(tuple(int(v) for v in novo))
        (pasta_img).mkdir(parents=True, exist_ok=True)
        img.save(pasta_img / nome, optimize=True)
        caixas_de[f"img/blocos/{nome}"] = (ip, tuple(c))
        return f"img/blocos/{nome}"

    def ao_enunciado(itens, ip):
        for _, tipo, d in itens:
            if tipo == "linha":
                if blocos and blocos[-1]["tipo"] == "texto":
                    blocos[-1]["texto"] += "\n" + d
                else:
                    blocos.append({"tipo": "texto", "texto": d})
            else:
                blocos.append({"tipo": "figura", "imagem": recortar(ip, d[0], motivo=d[1]), "motivo": d[1]})

    ultima = None
    for ip, r in q["pedacos"]:
        pg = pdf.pages[ip]
        ms = [m for m in _marcadores(pg, r) if m["letra"] not in alternativas and m["letra"] not in alt_img]
        if not ms:
            itens = _conteudo(pg, ip, list(r), faixas_cab, revisar)
            if ultima is None:
                ao_enunciado(itens, ip)
            else:  # continuação da última alternativa em outra coluna/página
                for _, tipo, d in itens:
                    if tipo == "linha" and ultima in alternativas:
                        alternativas[ultima] += " " + d.strip()
                    else:
                        revisar.add("alternativa continua em outra coluna: conferir")
            continue
        topo_alt = min(m["top"] for m in ms)
        # texto do enunciado que acaba antes das alternativas
        # fim do enunciado: última linha de comprimento normal acima das
        # alternativas (rótulos curtos acima da letra A são do desenho dela)
        def corrida(ln):  # linha de texto contínua (não rótulos espalhados)
            cs = ln["chars"]
            return len(cs) >= 8 and max(b["x0"] - a["x1"] for a, b in zip(cs, cs[1:])) <= 15
        linhas_acima = [ln for ln in _linhas(pg, (r[0], r[1], r[2], topo_alt - 1))
                        if ln["x1"] - ln["x0"] >= 0.35 * (r[2] - r[0]) and corrida(ln)]
        topo_texto = max([ln["bottom"] + 1 for ln in linhas_acima] or [r[1]])
        zonas = _zonas_alternativas(ms, r, topo_texto, pg)
        inicio = min(z[1] for _, z in zonas.values())
        if inicio - r[1] > 2:
            ao_enunciado(_conteudo(pg, ip, [r[0], r[1], r[2], inicio], faixas_cab, revisar), ip)
        for letra in sorted(zonas):
            m, z = zonas[letra]
            itens = _conteudo(pg, ip, z, faixas_cab, revisar)
            if any(t == "figura" for _, t, _d in itens):
                # a alternativa é um desenho: recorta tudo o que está na área
                xs = [d[0] for _, t, d in itens if t == "figura"]
                ys = [ln for ln in _linhas(pg, z)]
                caixa = [min([c[0] for c in xs] + [l["x0"] for l in ys]), min([c[1] for c in xs] + [l["top"] for l in ys]),
                         max([c[2] for c in xs] + [l["x1"] for l in ys]), max([c[3] for c in xs] + [l["bottom"] for l in ys])]
                alt_img[letra] = recortar(ip, caixa, z)
                alternativas[letra] = ""
            else:
                alternativas[letra] = " ".join(d.strip() for _, t, d in itens).strip()
            ultima = letra
    if ex.ALTERNATIVAS_POR_LINHA and not alt_img:
        # 2009-2010: linhas tão juntas que a caixa de uma linha encosta na da
        # seguinte; a divisão pela faixa vazia entre as letras errava e a 2ª
        # linha de uma alternativa ia para o começo da seguinte (ou a deixava
        # vazia). Sem alternativa em desenho, vale a leitura linha a linha do
        # extrator (a linha que começa com a letra abre a alternativa).
        bruto = ex.texto_da_questao(pdf, q)[1]
        # Troca se alguma alternativa saiu vazia ou se o começo (só as letras, sem
        # algarismos, índices nem pontuação) difere. Algarismos ficam de fora: a
        # leitura linha a linha solta índices e frações ("CO₂" vira "CO ... 2",
        # "1/2" vira ". 2"), e alternativa só de números não é comparada.
        def letras(t):
            return re.sub(r"[\W\d_]", "", t.translate(NORMALIZA)).lower()

        def difere(a, b):  # compara até 6 letras, no máximo o tamanho da mais curta
            a, b = letras(a), letras(b)
            n = min(6, len(a), len(b))
            return n > 0 and a[:n] != b[:n]
        if sorted(bruto) == list("ABCDE") and all(bruto.values()) and any(
                not alternativas.get(L) or difere(bruto[L], alternativas[L]) for L in "ABCDE"):
            alternativas = dict(bruto)
    for L, t in alternativas.items():  # título de seção colado na última alternativa
        alternativas[L] = re.sub(r"\s*Questões de \d+ a \d+\s*(\(opção [a-zçê]+\))?\s*$", "", t)
    if alt_img or sorted(alternativas) != list("ABCDE") or any(not alternativas.get(L) and L not in alt_img for L in "ABCDE"):
        # Alternativas que são imagens inteiras ao lado da letra (gráficos em
        # duas colunas que atravessam o corredor central): usa a caixa da imagem.
        achadas = _alternativas_raster(pdf, q["pedacos"])
        if achadas:
            usados = set(achadas.values())
            def cai_em_alternativa(ip, c):
                caixa = dict(zip(("x0", "top", "x1", "bottom"), c))
                return any(ip == j and ex._intersecta(caixa, cx) for j, cx in usados)
            blocos = [b for b in blocos if b["tipo"] != "figura" or b["imagem"] not in caixas_de
                      or not cai_em_alternativa(*caixas_de[b["imagem"]])]
            cortes = [(ip, c) for ip, c in cortes if not cai_em_alternativa(ip, c)]
            alt_img, alternativas = {}, {}
            for letra, (ip, cx) in sorted(achadas.items()):
                alt_img[letra] = recortar(ip, list(cx))
                alternativas[letra] = ""
            revisar.discard("alternativa continua em outra coluna: conferir")
    if sorted(alternativas) != list("ABCDE"):
        revisar.add("alternativas incompletas: conferir com a imagem original")
    for b in blocos:
        if b["tipo"] == "texto":
            b["texto"] = re.sub(r"\n{3,}", "\n\n", b["texto"]).strip("\n")
            b["texto"] = re.sub(r"\n?(CIÊNCIAS DA NATUREZA|MATEMÁTICA|LINGUAGENS|CIÊNCIAS HUMANAS)[^\n]*Questões de \d+ a \d+\s*$", "", b["texto"]).strip()
    if q.get("texto_base") and blocos and blocos[0]["tipo"] == "texto":
        # título do texto-base ("Texto para as Questões de 06 a 10", "Texto para as questões
        # 112 e 113."): sai antes da conferência, senão as letras dele "sobram"
        blocos[0]["texto"] = TITULO_TEXTO_BASE.sub("", blocos[0]["texto"]).strip()
    blocos = [b for b in blocos if b["tipo"] != "texto" or b["texto"]]
    falta, sobra = _conferir(pdf, q, faixas_cab, cortes, blocos, alternativas)
    if falta or sobra:
        revisar.add("texto difere do PDF" + (f"; faltam: {falta}" if falta else "") + (f"; sobram: {sobra}" if sobra else ""))
    return {"blocos": blocos, "alternativas": alternativas, "alternativas_imagem": alt_img, "revisar": sorted(revisar)}


def gravar_textos_base(pdf, ano: int, aplicacao: str, dia: int, caderno: int, pasta: Path) -> None:
    """Textos compartilhados ("Texto para as Questões de 06 a 10", "Texto para as questões 12 e 13"),
    guardados uma vez em <chave>_textos_base.json. Usa ex.TEXTOS_BASE, preenchido pelo segmentar()
    (2009+ por este script; 2005-2008 pelo extrair_prova_antiga.py)."""
    chave = f"{aplicacao}_D{dia}_CD{caderno}"
    bases = {}
    for t in ex.TEXTOS_BASE:
        a0, a1 = t["texto_base"]
        tid = ex.id_texto_base(ano, aplicacao, dia, caderno, t)
        sufixo = f"_{t['lingua']}" if t.get("lingua") else ""
        res = estruturar(pdf, t, pasta / "img" / "blocos", f"{chave}_T{a0:02d}{sufixo}")
        blocos = res["blocos"]  # o título já saiu em estruturar (a interface mostra o seu)
        for b in blocos:
            if b["tipo"] != "texto":
                continue
            # linhas numeradas (1, 2, 3...) são citadas pelas questões: mantêm a quebra
            ls = [l for l in b["texto"].split("\n") if l.strip()]
            numeradas = sum(bool(re.match(r"^\d{1,3}\s", l)) for l in ls)
            if len(ls) >= 5 and numeradas >= 0.6 * len(ls):
                b["estilo"] = "linhas"
            elif POEMA_ANTIGO:
                # poema numerado de 3 em 3 (1, 4, 7...): números em ordem crescente bastam
                nums = [int(m.group(1)) for m in (re.match(r"^(\d{1,3})\s", l) for l in ls) if m]
                if len(nums) >= 2 and nums == sorted(set(nums)) and nums[-1] <= len(ls) + 1:
                    b["estilo"] = "linhas"
        # linhas sem número antes da linha 1 (título, subtítulo) viram blocos próprios
        novos = []
        for b in blocos:
            if b.get("estilo") == "linhas":
                ls = b["texto"].split("\n")
                i = next((k for k, l in enumerate(ls) if re.match(r"^\d{1,3}\s", l)), 0)
                if i:
                    novos.append({"tipo": "texto", "estilo": "titulo", "texto": ls[0]})
                    if i > 1:
                        novos.append({"tipo": "texto", "estilo": "centro", "texto": " ".join(ls[1:i])})
                    b = dict(b, texto="\n".join(ls[i:]))
                # crédito depois da última estrofe numerada fica fora das linhas numeradas
                cauda = b["texto"].rsplit("\n\n", 1)
                if POEMA_ANTIGO and len(cauda) == 2 and not re.search(r"(?m)^\d{1,3}\s", cauda[1]):
                    novos.append(dict(b, texto=cauda[0]))
                    b = {"tipo": "texto", "texto": cauda[1]}
            novos.append(b)
        blocos = [b for b in novos if b["tipo"] != "texto" or b["texto"]]
        bases[tid] = {"id": tid, "questoes": [a0, a1], "blocos": blocos,
                      "revisar": [r for r in res["revisar"] if "alternativas" not in r]}
        print(f"  texto-base {tid}: {len(blocos)} blocos{' | revisar: ' + '; '.join(bases[tid]['revisar']) if bases[tid]['revisar'] else ''}")
    arq_bases = pasta / f"{chave}_textos_base.json"
    if bases:
        arq_bases.write_text(json.dumps(bases, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    elif arq_bases.exists():
        arq_bases.unlink()



def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ano", type=int, required=True)
    ap.add_argument("--dia", type=int, choices=(1, 2), required=True)
    ap.add_argument("--caderno", type=int, required=True)
    ap.add_argument("--aplicacao", choices=tuple(ex.APLICACOES), default="regular")
    ap.add_argument("--questoes", help="números separados por vírgula (padrão: todas com imagem); 1-ingles para a língua")
    a = ap.parse_args()

    chave = f"{a.aplicacao}_D{a.dia}_CD{a.caderno}"
    pdf_arq = ex.CACHE / str(a.ano) / ex.arquivos(a.ano, a.aplicacao, a.dia, a.caderno)[0]
    ex.fontes_cff.CORRIGIR_CAIXA = a.ano <= 2019  # ToUnicode com caixa trocada (2019)
    global ALTERNATIVAS_FATIADAS
    ALTERNATIVAS_FATIADAS = a.ano == 2010
    LINHAS_FIXAS.clear()
    CAIXAS_FIXAS.clear()
    if LINHAS_CONFERIDAS_ARQ.exists():
        for e in json.loads(LINHAS_CONFERIDAS_ARQ.read_text(encoding="utf-8"))["provas"].get(f"{a.ano}/{chave}", []):
            LINHAS_FIXAS.setdefault(e["pagina"], []).append(
                (e["top"], e["x0"], e.get("texto"), e.get("caixa"), e.get("rotulo", False)))
    bruto = pdfplumber.open(str(pdf_arq))
    # recortes desenhados da cópia sem o gabarito marcado (ver ex.sem_gabarito); texto: original
    bruto.path = ex.sem_gabarito(pdf_arq, a.ano, a.aplicacao, a.dia, a.caderno)
    ex.configurar_geometria(bruto, a.ano, a.aplicacao)
    pdf = ex.Documento(bruto)
    pasta = ex.SAIDA / str(a.ano)
    arq_json = pasta / f"{chave}.json"
    questoes_json = json.loads(arq_json.read_text(encoding="utf-8"))
    por_chave = {str(q["numero"]) + (f"-{q['lingua_estrangeira']}" if q["lingua_estrangeira"] else ""): q for q in questoes_json}
    pedidas = set(a.questoes.split(",")) if a.questoes else None

    vistos: dict[int, int] = {}
    feitas = 0
    for q in ex.segmentar(pdf):
        n = q["numero"]
        vistos[n] = vistos.get(n, 0) + 1
        lingua = ("ingles" if vistos[n] == 1 else "espanhol") if ex.questao_de_lingua(a.ano, a.dia, n) else None
        k = str(n) + (f"-{lingua}" if lingua else "")
        alvo = por_chave.get(k)
        # 2009-2010: questão só de texto sem as 5 alternativas (alternativas em grade,
        # 2009 D2 Q154) também passa por aqui, que lê a grade pela posição das letras
        grade = ex.ALTERNATIVAS_POR_LINHA and alvo is not None and len(alvo["alternativas"]) != 5
        if not alvo or not (alvo["imagem"] or grade) or (pedidas and k not in pedidas and str(n) not in pedidas):
            continue
        prefixo = f"{chave}_Q{n:03d}" + (f"_{lingua}" if lingua else "")
        res = estruturar(pdf, q, pasta / "img" / "blocos", prefixo)
        alvo["blocos"] = res["blocos"]
        alvo["alternativas_imagem"] = res["alternativas_imagem"]
        alvo["revisar"] = res["revisar"]
        # o texto das alternativas passa a ser o convertido (índices em Unicode)
        for L, t in res["alternativas"].items():
            alvo["alternativas"][L] = t
        figs = sum(b["tipo"] == "figura" for b in res["blocos"])
        print(f"  Q{k}: {len(res['blocos'])} blocos ({figs} recortes), alternativas em texto {len(res['alternativas'])}, "
              f"em imagem {len(res['alternativas_imagem'])}{' | revisar: ' + '; '.join(res['revisar']) if res['revisar'] else ''}")
        feitas += 1
    arq_json.write_text(json.dumps(questoes_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{feitas} questões estruturadas em {arq_json.relative_to(ex.RAIZ)}")

    gravar_textos_base(pdf, a.ano, a.aplicacao, a.dia, a.caderno, pasta)


if __name__ == "__main__":
    main()

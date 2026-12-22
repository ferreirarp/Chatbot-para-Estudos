#!/usr/bin/env python3
"""Extrai as questões das provas do ENEM de 1998 a 2008 (um caderno por ano, 63 questões).

Extrator à parte do `extrair_prova_regular.py` (decisão de 19/12/2026): os cadernos antigos marcam
a questão de um jeito por ano, e mudar o extrator atual arriscaria as provas de 2009 em diante.
Este script NÃO altera o extrator atual: reaproveita as funções dele (colunas, recorte das figuras,
imagem da questão) e só troca, enquanto roda, a forma de achar o número da questão.

Uso:
    python3 scripts/extrair_prova_antiga.py 2008            # um ano
    python3 scripts/extrair_prova_antiga.py 1998-2008       # vários
    python3 scripts/extrair_prova_antiga.py 2008 --saida <pasta>   # grava fora de data/enem (teste)

Lê:   .cache/enem/<ano>/<ano>_amarela.pdf (baixar com scripts/comum.py, endereço em docs/status/download.md)
      docs/status/listas/gabaritos_1998_2008.json (gabarito da prova amarela)
Gera: <saida>/<ano>/regular_D1_CD1.json e <saida>/<ano>/img/regular_D1_CD1_Q<nnn>.png (só com figura)
      <saida>/oficial/<ano>_regular_D1_CD1.json (habilidade da matriz de 1998-2008 por questão)

Decisão da Roberta (20/12/2026): a prova amarela é a "Prova 1" de um dia só, então fica com o nome
padrão regular_D1_CD1 (entra no gerar_banco.py sem mudança) e `area: null` (a prova não tinha área).
Só entra no banco quando a correção a liberar em data/enem/provas_liberadas.txt.
Medições de cada ano: docs/status/listas/leiaute_1998_2008.md.
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
import statistics
import re
import sys
from pathlib import Path

import pdfplumber

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extrair_prova_regular as E  # noqa: E402
import estruturar_questoes as ES  # noqa: E402  (textos compartilhados, como em 2009+)
ES.CREDITO_FORA = True  # crédito colado na figura dos textos de apoio vira texto (pedido de 21/12)
ES.FIO_DE_TABELA_NAO_E_FRACAO = True  # borda de célula não é traço de fração (2007 T23)
ES.TEXTO_ANTIGO = True  # letra grega maior que a linha não a torna fórmula (2006 T52)
ES.POEMA_ANTIGO = True  # números de verso, duas colunas, estrofes e quadro de poema (pedido de 21/12)
from comum import CACHE, RAIZ  # noqa: E402

URL_PROVA = "https://download.inep.gov.br/educacao_basica/enem/provas/{ano}/{ano}_amarela.pdf"
GABARITOS = RAIZ / "docs" / "status" / "listas" / "gabaritos_1998_2008.json"
HABILIDADES = RAIZ / "docs" / "status" / "listas" / "habilidades_1998_2008.json"
# textos de apoio compartilhados sem título reconhecido (lista conferida; ver "tipos" no arquivo)
COMPARTILHADOS = RAIZ / "docs" / "status" / "listas" / "textos_compartilhados_1998_2008.json"
CHAVE = "regular_D1_CD1"

# Geometria (pontos PDF, página A4 595 x 842) e marca do número de cada ano.
# marca: (fonte, corpos aceitos, regex do texto). "Questão" = palavra "Questão" seguida do número.
# TOPO/BASE deixam de fora o cabeçalho ("ENEM 2003") e o rodapé ("PROVA 1 - AMARELA").
# A linha entre colunas fica em x = 297 nos anos de 2 colunas; página sem a linha = 1 coluna.
PERFIS = {
    # alt: como a letra da alternativa aparece ("parenteses" = "(A)"; "circulo" = fonte de letras em
    # círculo; "isolada" = letra sozinha com espaço largo depois)
    # 1998: o cabeçalho "ENEM/98" (texto e fios) vai de 19,8 a 45,5; o texto da prova começa em 53
    # BASE: a alternativa E da última linha da página desce até 803 (1998), 798 (2002) e 738 (2005); o pedaço
    # que encosta na BASE perde 2 pt (MARGEM do segmentar). Rodapé: fio em 805 (1998), fio em 799,2 (2002),
    # texto em 740,2 (2005).
    1998: {"TOPO": 48, "BASE": 805, "X_ESQ": 28, "X_DIR": 566, "marca": (r"Helvetica-Bold", (10,), r"(\d{1,2})"), "alt": "parenteses"},
    1999: {"TOPO": 45, "BASE": 805, "X_ESQ": 22, "X_DIR": 575, "marca": (r"Arial-Bold", (12,), r"(\d{1,2})"), "alt": "parenteses"},
    2000: {"TOPO": 50, "BASE": 808, "X_ESQ": 22, "X_DIR": 575,
           "marca": (r"Franklin Gothic Heavy|Courier New", (12,), r"(\d{1,2})"), "alt": "parenteses"},
    # 2001: cada algarismo do número vem repetido 4 vezes ("8888" = 8; "22227777" = 27)
    2001: {"TOPO": 45, "BASE": 806, "X_ESQ": 24, "X_DIR": 570, "marca": (r"FuturaBdCnBT", (11, 12), r"(\d{4}|\d{8})"), "alt": "parenteses"},
    2002: {"TOPO": 48, "BASE": 800, "X_ESQ": 24, "X_DIR": 570, "marca": (r"Arial,Bold", (18,), r"(\d{1,2})"), "alt": "parenteses"},
    2003: {"TOPO": 68, "BASE": 777, "X_ESQ": 30, "X_DIR": 568, "marca": (r"GaramondITCbyBT-Bold", (11, 12), r"(\d{1,2})"), "alt": "parenteses"},
    2004: {"TOPO": 67, "BASE": 777, "X_ESQ": 34, "X_DIR": 562, "marca": (r"TimesNewRoman,Bold", (14,), r"(\d{1,2})\."), "alt": "parenteses"},
    2005: {"TOPO": 38, "BASE": 740, "X_ESQ": 34, "X_DIR": 570, "marca": (r"Arial,Bold", (12,), r"(\d{1,2})"), "alt": "parenteses"},
    2006: {"TOPO": 28, "BASE": 740, "X_ESQ": 27, "X_DIR": 568, "marca": "Questão", "alt": "isolada"},
    2007: {"TOPO": 28, "BASE": 740, "X_ESQ": 27, "X_DIR": 568, "marca": "Questão", "alt": "circulo"},
    2008: {"TOPO": 60, "BASE": 770, "X_ESQ": 28, "X_DIR": 566, "marca": "Questão", "alt": "circulo"},
}

MARCAS: dict[int, list[dict]] = {}  # página -> marcas aceitas (preenchido por achar_marcas)
NUMEROS: dict[int, tuple] = {}  # questão -> (página, caixa do número), para tirar o número do texto
ANO = 0  # ano em processamento
# 2006: fonte das letras de alternativa (a mais comum no início das linhas de alternativa);
# rótulos A-E de desenho (2006 Q10, outra fonte) não quebram a linha
FONTE_LETRA = None


def achar_fonte_letra(pdf) -> str | None:
    cont = Counter()
    for pg in pdf.pages:
        for ln in pg.extract_text_lines(return_chars=True, strip=True):
            cs = [c for c in ln["chars"] if c["text"].strip()]
            if len(cs) > 1 and cs[0]["text"] in "ABCDE" and cs[1]["x0"] - cs[0]["x1"] > 4.5:
                cont[cs[0]["fontname"]] += 1
    return cont.most_common(1)[0][0] if cont else None
_zonas_originais = E.zonas_da_pagina


def zonas_da_pagina(pagina) -> list[tuple]:
    """A linha entre as colunas muda de lugar em algumas páginas (2008: x = 297, mas 315 na p. 13
    e 275 na p. 18). Antes de dividir a página, centra a faixa da divisória na linha desta página."""
    # a mais alta (e, no empate, a mais perto do meio): a borda de um quadro de figura também é
    # uma linha vertical alta perto do meio (2007 p. 12-14: x 343, 260, 341; divisória em 297)
    cand = sorted((l for l in pagina.lines if 250 < l["x0"] < 345 and abs(l["x1"] - l["x0"]) < 1
                   and l["bottom"] - l["top"] > 200),
                  key=lambda l: (-(l["bottom"] - l["top"]), abs(l["x0"] - 297)))
    linhas = [l["x0"] for l in cand]
    x = linhas[0] if linhas else 297.0
    E.DIVISORIA = (x - 5, x + 5)
    if not linhas:
        # 2000-2001 (e outros): a divisória é um retângulo fino, não uma linha. Divide a página
        # na altura do retângulo; acima e abaixo dele, largura total.
        rets = [r for r in pagina.rects if 250 < r["x0"] < 345 and r["x1"] - r["x0"] < 2
                and r["bottom"] - r["top"] > 200 and not E.eh_moldura(r)]
        # o mais alto primeiro (mesmo motivo das linhas acima); a altura usada é a dele
        rets = sorted(rets, key=lambda r: (-(r["bottom"] - r["top"]), abs(r["x0"] - 297)))[:1]
        if rets:
            x = (rets[0]["x0"] + rets[0]["x1"]) / 2
            y0 = max(E.TOPO, min(r["top"] for r in rets))
            y1 = min(E.BASE, max(r["bottom"] for r in rets))
            y0 = E.TOPO if y0 - E.TOPO < 20 else y0
            y1 = E.BASE if E.BASE - y1 < 20 else y1
            zonas = [(E.X_ESQ, E.TOPO, E.X_DIR, y0)] if y0 - E.TOPO > 12 else []
            zonas += [(E.X_ESQ, y0, x - 5, y1), (x + 5, y0, E.X_DIR, y1)]
            zonas += [(E.X_ESQ, y1, E.X_DIR, E.BASE)] if E.BASE - y1 > 12 else []
            return zonas
    return _zonas_originais(pagina)


def fim_do_titulo_objetivas(pagina) -> list[float]:
    """1998: a proposta de redação e as primeiras questões dividem a página 1; as questões começam
    no título "QUESTÕES OBJETIVAS". Devolve a base do título (ou nada), usada como separador."""
    return [l["bottom"] for l in pagina.extract_text_lines()
            if re.fullmatch(r"QUEST[ÕO]ES\s*OBJETIVAS", l["text"].strip())]


def configurar(ano: int) -> None:
    """Ajusta as constantes de geometria do extrator atual para o caderno antigo."""
    p = PERFIS[ano]
    E.TOPO, E.BASE, E.X_ESQ, E.X_DIR = p["TOPO"], p["BASE"], p["X_ESQ"], p["X_DIR"]
    E.DIVISORIA, E.COM_LINHA_DIVISORIA = (292.0, 302.0), True
    E.CORREDOR_ADAPTATIVO = E.BOLINHAS = E.CORREDOR_SEM_LINHA = False


def separadores_1998(pagina) -> list[float]:
    """1998: as questões são separadas por uma fileira de imagens de 1 pt (não por uma linha).
    Devolve a altura de cada fileira com mais de 300 pt de largura."""
    largura: Counter = Counter()
    for im in pagina.images:
        if im["bottom"] - im["top"] < 2:
            largura[round(im["top"])] += im["x1"] - im["x0"]
    return sorted(y for y, w in largura.items() if w > 300)


def candidatas(ano: int, pagina) -> list[dict]:
    """Palavras que podem ser o número da questão, pela fonte e corpo do ano."""
    marca = PERFIS[ano]["marca"]
    ws = pagina.extract_words(extra_attrs=["fontname", "size"])
    achadas = []
    for i, w in enumerate(ws):
        fonte = w["fontname"].split("+")[-1]
        if marca == "Questão":
            prox = ws[i + 1] if i + 1 < len(ws) else None
            if w["text"].upper() in ("QUESTÃO", "QUESTAO") and prox and prox["text"].isdigit() \
                    and abs(prox["top"] - w["top"]) < 3:
                achadas.append({"numero": int(prox["text"]), "x0": w["x0"], "top": w["top"],
                                "bottom": w["bottom"], "caixa": (w["x0"], w["top"], prox["x1"], prox["bottom"])})
            continue
        rx_fonte, corpos, rx = marca
        if not re.fullmatch(rx_fonte, fonte) or round(w["size"]) not in corpos:
            continue
        m = re.fullmatch(rx, w["text"])
        if not m:
            continue
        t = m.group(1)
        if ano == 2001:
            t = t[::4]  # "22227777" -> "27"
        achadas.append({"numero": int(t), "x0": w["x0"], "top": w["top"], "bottom": w["bottom"],
                        "caixa": (w["x0"], w["top"], w["x1"], w["bottom"])})
    return [a for a in achadas if 1 <= a["numero"] <= 63]


def achar_marcas(ano: int, pdf) -> None:
    """Acha as marcas de todas as páginas e descarta as que estão fora das posições habituais
    (ex.: 1998, números de itens soltos nas p. 17 e 19). Posição habitual = coluna x (de 10 em 10 pt)
    onde caem pelo menos 5 marcas."""
    todas = [(ip, a) for ip, pg in enumerate(pdf.pages) for a in candidatas(ano, pg)]
    colunas = Counter(round(a["x0"] / 10) for _, a in todas)
    boas = {c for c, n in colunas.items() if n >= 5}
    MARCAS.clear()
    NUMEROS.clear()
    vistos = set()
    for ip, a in todas:
        if not set(range(round(a["x0"] / 10) - 4, round(a["x0"] / 10) + 5)) & boas:
            continue
        if a["numero"] in vistos:
            continue  # o mesmo número duas vezes: fica o primeiro (ordem de leitura)
        vistos.add(a["numero"])
        if ano == 1998:
            # a questão começa na fileira separadora acima do número (o texto de apoio fica acima dele)
            # (ou no título "QUESTÕES OBJETIVAS": sem ele, a Q01 levava a proposta de redação inteira)
            acima = [y for y in separadores_1998(pdf.pages[ip]) + fim_do_titulo_objetivas(pdf.pages[ip])
                     if y < a["top"] - 2]
            a = dict(a, top=(max(acima) + 2) if acima else E.TOPO)
        NUMEROS[a["numero"]] = (ip, a["caixa"])
        MARCAS.setdefault(ip, []).append(a)
    if ano == 2001:
        abrir_blocos_2001(pdf)


def separadores_2001(pagina) -> list[dict]:
    """2001: linha sem número que ocupa a coluna inteira (x 27-293 ou a direita) abre um bloco
    (texto de apoio) da questão seguinte. As linhas com número ficam coladas ao número."""
    achadas = []
    for o in pagina.lines + pagina.rects:
        if o["bottom"] - o["top"] >= 3 or not E.TOPO < o["top"] < E.BASE - 5:
            continue
        coluna_esq = o["x0"] <= 32 and o["x1"] >= 288
        coluna_dir = 295 <= o["x0"] <= 312 and o["x1"] >= 565
        if coluna_esq or coluna_dir:
            achadas.append({"x0": o["x0"], "top": o["top"] + 3, "dir": coluna_dir})  # +3: o recorte começa 2 pt acima
    return achadas


def abrir_blocos_2001(pdf) -> None:
    """Uma questão cujo bloco começa numa linha sem número (antes dela, na ordem de leitura) passa a
    começar nessa linha: o texto de apoio entre a linha e o número é dela, não da questão anterior."""
    def chave(ip, x0, top):
        return (ip, 1 if x0 > 297 else 0, top)
    marcas = sorted(((ip, h) for ip, hs in MARCAS.items() for h in hs), key=lambda t: chave(t[0], t[1]["x0"], t[1]["top"]))
    linhas = [(ip, l) for ip, pg in enumerate(pdf.pages) for l in separadores_2001(pg)
              if not any(abs(h["top"] - l["top"]) < 15 for h in MARCAS.get(ip, []))]
    for k in range(1, len(marcas)):
        ant, (ip, h) = marcas[k - 1], marcas[k]
        entre = [(il, l) for il, l in linhas
                 if chave(ant[0], ant[1]["x0"], ant[1]["top"]) < chave(il, l["x0"], l["top"]) < chave(ip, h["x0"], h["top"])]
        if not entre:
            continue
        il, l = min(entre, key=lambda t: chave(t[0], t[1]["x0"], t[1]["top"]))
        MARCAS[ip].remove(h)  # a questão passa a começar na linha
        MARCAS.setdefault(il, []).append(dict(h, x0=l["x0"] + 2, top=l["top"]))


def mover_inicios(pdf, questoes: list[dict]) -> int:
    """Onde sobra texto depois da alternativa E (texto de apoio da questão seguinte, que vem antes
    do número dela), a questão seguinte passa a começar ali. Devolve quantas mudaram."""
    mudou = 0
    for q, prox in zip(questoes, questoes[1:]):
        if "texto_base" in q or "texto_base" in prox:
            continue
        ln = fim_das_alternativas(pdf, q)
        if ln is None:
            continue
        for ip, hs in MARCAS.items():
            for h in hs:
                if h["numero"] == prox["numero"]:
                    hs.remove(h)
                    zona_x = min((r[0] for i, r in q["pedacos"] if i == ln["ip"] and r[0] <= ln["x0"] <= r[2]),
                                 default=ln["x0"])
                    MARCAS.setdefault(ln["ip"], []).append(dict(h, x0=zona_x + 2, top=ln["top"] - 1))
                    mudou += 1
                    break
            else:
                continue
            break
    return mudou


TITULOS_EXTRA: dict[int, list[dict]] = {}  # página -> títulos de texto compartilhado achados por este script
# (1ª, última questão) -> cabeçalho do texto compartilhado novo: None = sem faixa de cabeçalho (a 1ª linha é
# conteúdo); (página, caixa) = só o número da questão (tipo "dentro"). Sem entrada: faixa de sempre (título).
CABECALHO_EXTRA: dict[tuple, tuple | None] = {}
_TITULO_ORIGINAL = ES.TITULO_TEXTO_BASE
# avisos que são só título (saem do texto, como "Texto para as questões ..."; o "Instruções:" é sublinhado no PDF
# e pode vir como ++Instruções:++ ou ++Instruções++:); "Para responder às questões 9 e
# 10, analise o quadro..." fica no texto (é instrução)
RE_AVISO_TITULO = (r"(?:Diagrama|Gr[áa]fico|Figura|Quadro) para as quest[õo]es \d+ e \d+\.?\s*"
                   r"|(?:(?:\+\+)?Instruções(?:\+\+)?:(?:\+\+)?\s*)?As quest[õo]es (?:de n[úu]meros )?\d+ e \d+ referem-\s?se ao [^.\n]*\.\s*")
_titulos_originais = E.titulos_de_secao
# avisos de texto compartilhado que o extrator atual não reconhece (ele só conhece "Texto(s) para as questões"):
# 2008 "Diagrama/Gráfico/Figura para as questões 22 e 23"; 2003-2004 "Instruções: As questões de números 20 e 21
# referem-se ao poema"; 2005 "As questões 1 e 2 referem-se ao poema"; 2006 "Para responder às questões 9 e 10"
RE_AVISO = re.compile(r"(?:(?:Diagrama|Gr[áa]fico|Figura|Quadro)\s*para\s*as\s*quest[õo]es\s*(\d+)\s*e\s*(\d+)"
                      r"|(?:(?:\+\+)?Instruções(?:\+\+)?:(?:\+\+)?\s*)?As\s*quest[õo]es\s*(?:de\s*n[úu]meros\s*)?(\d+)\s*e\s*(\d+)\s*referem"
                      r"|Para\s*responder\s*[àa]s\s*quest[õo]es\s*(\d+)\s*e\s*(\d+))", re.I)


def titulos_antigos(pagina) -> list[dict]:
    """Substitui E.titulos_de_secao: os títulos de sempre e os deste script (TITULOS_EXTRA)."""
    ip = getattr(pagina, "page_number", 0) - 1
    return _titulos_originais(pagina) + TITULOS_EXTRA.get(ip, [])


def _avisos(pdf) -> list[tuple[int, dict]]:
    """(página, título) dos avisos de RE_AVISO, com o texto_base (1ª, última questão)."""
    achados = []
    for ip, pg in enumerate(pdf.pages):
        for ln in pg.extract_text_lines(return_chars=True):
            m = RE_AVISO.search(ln["text"])
            if not m:
                continue
            a, z = [int(g) for g in m.groups() if g][:2]
            letras = [c for c in ln["chars"]]
            c0 = letras[min(m.start(), len(letras) - 1)]
            achados.append((ip, {"x0": c0["x0"], "top": ln["top"], "texto_base": (a, z)}))
    return achados


def _marca(numero: int):
    """(página, marca) da questão numero."""
    for ip, hs in MARCAS.items():
        for h in hs:
            if h["numero"] == numero:
                return ip, h
    return None, None


def _linha_que_comeca(pdf, q: dict, prefixo: str):
    alvo = re.sub(r"\s+", "", prefixo)
    return next((ln for ln in linhas_da_questao(pdf, q, dividir=False)
                 if re.sub(r"\s+", "", ln["texto"]).startswith(alvo)), None)


def marcar_textos_compartilhados(ano: int, pdf, questoes: list[dict]) -> bool:
    """Põe os títulos (invisíveis) dos textos de apoio compartilhados e acerta as marcas das questões.
    O segmentar faz o resto: do título até o número seguinte vira texto compartilhado (texto_base),
    ligado às questões da faixa, como os "Texto para as questões" de 2005-2008. Devolve se mudou algo.
    - aviso (RE_AVISO): título no aviso; a 1ª questão passa a começar no próprio número;
    - "acima": título onde a 1ª questão começa hoje; ela passa a começar no número;
    - "dentro": título no número da 1ª questão; ela recomeça na linha "ate";
    - "pe": a questão passa a começar na linha "comeca_em" (no pé da anterior; se ela não for texto,
      logo abaixo da alternativa E da anterior)."""
    por_numero = {q["numero"]: q for q in questoes}
    lista = json.loads(COMPARTILHADOS.read_text(encoding="utf-8"))["textos"].get(str(ano), [])
    mudou = False

    def descer_ao_numero(n: int) -> None:
        ip, h = _marca(n)
        nip, caixa = NUMEROS[n]
        if ip is None:
            return
        if ip != nip:  # a marca tinha subido para a página anterior (apoio no pé dela)
            MARCAS[ip].remove(h)
            MARCAS.setdefault(nip, []).append(h)
        h["top"] = caixa[1] - 1

    for ip, t in _avisos(pdf):
        a = t["texto_base"][0]
        if _marca(a)[1] is None:
            continue
        if any(abs(o["top"] - t["top"]) < 20 and abs(o["x0"] - t["x0"]) < 60 for o in _titulos_originais(pdf.pages[ip])):
            continue  # já reconhecido pelo extrator atual
        TITULOS_EXTRA.setdefault(ip, []).append(t)
        if not re.match(RE_AVISO_TITULO, " ".join(pdf.pages[ip].crop(
                (t["x0"] - 1, t["top"] - 1, pdf.pages[ip].width, t["top"] + 14)).extract_text().split())):
            CABECALHO_EXTRA[t["texto_base"]] = None
        descer_ao_numero(a)
        mudou = True
    for item in lista:
        if item["tipo"] == "pe":
            n = item["questao"]
            ln = _linha_que_comeca(pdf, por_numero[n - 1], item["comeca_em"])
            if ln is None:
                # o começo é desenho, não texto (2004 Q25: título da tirinha na imagem): logo abaixo da alternativa E
                es = [x for x in linhas_da_questao(pdf, por_numero[n - 1]) if x["letra"] == "E"]
                ln = dict(es[-1], top=es[-1]["bottom"] + 2) if es else None
            ip, h = _marca(n)
            if ln is None or h is None:
                print(f"  AVISO: {ano} Q{n}: linha \"{item['comeca_em']}\" não achada na Q{n - 1}")
                continue
            zona_x = min((r[0] for i, r in por_numero[n - 1]["pedacos"] if i == ln["ip"] and r[0] <= ln["x0"] <= r[2]),
                         default=ln["x0"])
            MARCAS[ip].remove(h)
            MARCAS.setdefault(ln["ip"], []).append(dict(h, x0=zona_x + 2, top=ln["top"] - 1))
            mudou = True
            continue
        a, z = item["questoes"][0], item["questoes"][-1]
        ip, h = _marca(a)
        if item["tipo"] == "acima":
            TITULOS_EXTRA.setdefault(ip, []).append({"x0": h["x0"], "top": h["top"], "texto_base": (a, z)})
            CABECALHO_EXTRA[(a, z)] = None
            descer_ao_numero(a)
        else:  # "dentro"
            ln = _linha_que_comeca(pdf, por_numero[a], item["ate"])
            if ln is None:
                print(f"  AVISO: {ano} Q{a}: linha \"{item['ate']}\" não achada")
                continue
            nip, caixa = NUMEROS[a]
            TITULOS_EXTRA.setdefault(nip, []).append({"x0": h["x0"], "top": caixa[1] - 1, "texto_base": (a, z)})
            CABECALHO_EXTRA[(a, z)] = (nip, caixa)
            MARCAS[ip].remove(h)
            MARCAS.setdefault(ln["ip"], []).append(dict(h, top=ln["top"] - 1))
        mudou = True
    return mudou


def figura_ao_lado(ano: int, pdf, questoes: list[dict]) -> None:
    """Item "acima" com "figura_ao_lado": a figura (imagem do PDF) começa ao lado do texto de apoio e desce
    ao lado da 1ª questão (2002 Q60: gráfico da atmosfera ao lado do nº 60). Sem isto, o corte no número
    partia a figura: o topo se perdia e o resto ficava só na 1ª questão.
    O texto de apoio fica com o lado esquerdo (até o número) e com o lado direito inteiro (figura e legenda);
    a 1ª questão fica só com o lado esquerdo do seu 1º pedaço."""
    lista = json.loads(COMPARTILHADOS.read_text(encoding="utf-8"))["textos"].get(str(ano), [])
    por_numero = {q["numero"]: q for q in questoes}
    for item in lista:
        if not item.get("figura_ao_lado"):
            continue
        a, z = item["questoes"][0], item["questoes"][-1]
        tb = next((t for t in E.TEXTOS_BASE if t["texto_base"] == (a, z)), None)
        q = por_numero.get(a)
        if tb is None or q is None or not tb["pedacos"]:
            print(f"  AVISO: {ano} Q{a}: texto de apoio da figura ao lado não achado")
            continue
        ip, (x0, top, x1, fim_tb) = tb["pedacos"][-1]
        qip, (qx0, qtop, qx1, qfim) = q["pedacos"][0]
        pg = pdf.pages[ip]
        # a imagem que atravessa o corte do número (começa no texto de apoio e termina na questão)
        ims = [im for im in pg.images if im["top"] < fim_tb < im["bottom"] and x0 < im["x0"] < x1]
        if qip != ip or not ims:
            print(f"  AVISO: {ano} Q{a}: figura ao lado não achada")
            continue
        im = max(ims, key=lambda o: (o["x1"] - o["x0"]) * (o["bottom"] - o["top"]))
        corte = im["x0"] - 2
        # legenda e rótulos logo abaixo da imagem, do lado direito ("Data atual", "Adaptado de ...")
        legenda = [c["bottom"] for c in pg.chars
                   if c["x0"] >= corte and im["bottom"] <= c["top"] < min(im["bottom"] + 30, qfim)]
        baixo = max(legenda + [im["bottom"]]) + 2
        tb["pedacos"][-1] = (ip, (x0, top, corte, fim_tb))
        tb["pedacos"].append((ip, (corte, top, x1, baixo)))
        q["pedacos"][0] = (qip, (qx0, qtop, corte, qfim))


def acertar_textos_compartilhados(ano: int) -> None:
    """Cabeçalho dos textos compartilhados novos (ver CABECALHO_EXTRA) e o que sai do começo do texto deles:
    o título dos avisos e, no tipo "dentro", o número da questão."""
    numeros = []
    for tb in E.TEXTOS_BASE:
        if tb["texto_base"] not in CABECALHO_EXTRA:
            continue
        info = CABECALHO_EXTRA[tb["texto_base"]]
        if info is None:
            tb["cabecalhos"] = []
        else:
            ip, (x0, top, x1, bottom) = info
            tb["cabecalhos"] = [(ip, {"numero": tb["numero"], "x0": x0, "top": top, "bottom": bottom})]
            numeros.append(tb["texto_base"][0])
    extra = RE_AVISO_TITULO + "".join(f"|{n:02d}\\s+" for n in numeros)
    ES.TITULO_TEXTO_BASE = re.compile(rf"^\s*(?:{_TITULO_ORIGINAL.pattern.removeprefix(r"^\s*")}|{extra})")


RE_RASCUNHO = re.compile(r"(?i)R\s*A\s*S\s*C\s*U\s*N\s*H\s*O")


def cortar_no_rascunho(pdf, questoes: list[dict]) -> None:
    """2006-2008: depois da alternativa E vem a faixa "RASCUNHO" (quadrinho com a palavra e um traço até
    a margem) e um espaço em branco. A questão termina logo acima dela; pedaços seguintes (ex.: 2007
    Q12, o alto da página seguinte, com a borda do quadro da Q13) saem."""
    for q in questoes:
        for k, (ip, r) in enumerate(q["pedacos"]):
            pg = pdf.pages[ip]
            achados = [m for m in pg.search(RE_RASCUNHO, regex=True)
                       if r[0] - 2 <= m["x0"] and m["x1"] <= r[2] + 2 and r[1] < m["top"] < r[3]]
            if not achados:
                continue
            topo = min(m["top"] for m in achados) - 4  # o quadrinho sobe ~2,5 pt acima da palavra
            q["pedacos"] = q["pedacos"][:k] + ([(ip, (r[0], r[1], r[2], topo))] if topo - r[1] > 5 else [])
            break


def cabecalhos_antigos(pagina) -> list[dict]:
    """Substitui E.cabecalhos enquanto este script roda: devolve as marcas da página."""
    ip = getattr(pagina, "page_number", 0) - 1
    return sorted(MARCAS.get(ip, []), key=lambda h: (h["top"], h["x0"]))


def nao_e_pagina_de_redacao(pagina) -> bool:
    return False  # as páginas sem marca (capa, redação) já ficam de fora por não ter questão


RE_ALT = re.compile(r"^\(([A-E])\)\s*(.*)$")


def _com_sublinhado(ln) -> str:
    """Texto da linha com ++ em volta das letras sublinhadas (marcadas por marcar_sublinhados).
    Anda pelo texto e pelas letras ao mesmo tempo; se não casarem, devolve o texto sem marca."""
    texto, chars = ln["text"], ln["chars"]
    if not any(c.get("_sub") for c in chars):
        return texto
    out, pos, dentro = [], 0, False
    for c in chars:
        t = c["text"]
        if not t.strip():
            continue
        k = texto.find(t, pos)
        if k < 0:
            return texto
        if c.get("_sub") and not dentro:
            out.append(texto[pos:k] + "++")
            dentro = True
        elif not c.get("_sub") and dentro:
            out.append(texto[pos:k].rstrip() + "++" + texto[pos:k][len(texto[pos:k].rstrip()):])
            dentro = False
        else:
            out.append(texto[pos:k])
        out.append(t)
        pos = k + len(t)
    out.append(("++" if dentro else "") + texto[pos:])
    return "".join(out)


def linhas_da_questao(pdf, q: dict, dividir: bool = True) -> list[dict]:
    """Linhas de texto da questão, em ordem, com a letra da alternativa (se houver) e a posição.
    A letra vem como "(A)" (1998-2005), em fonte de letras em círculo (2007-2008) ou sozinha,
    com espaço largo depois (2006)."""
    linhas = []
    caixas = [NUMEROS[q["numero"]]] if q["numero"] in NUMEROS else []
    for ip, r in q["pedacos"]:
        caixas_pag = [c for i, c in caixas if i == ip]
        # tira o número da questão (e o "Questão") do texto
        # caractere só entra se o centro dele está na região: a linha na fronteira entre duas
        # questões (2000 Q44/Q45) entrava nas duas e empurrava o texto para a seguinte
        # (filtra antes de recortar: o recorte corta a caixa do caractere na borda e o centro mudava)
        pg = pdf.pages[ip].filter(lambda o: o.get("object_type") != "char" or (
            r[0] <= (o["x0"] + o["x1"]) / 2 <= r[2] and r[1] <= (o["top"] + o["bottom"]) / 2 <= r[3]
            and not any(c[0] - 1 <= (o["x0"] + o["x1"]) / 2 <= c[2] + 1 and c[1] - 1 <= (o["top"] + o["bottom"]) / 2 <= c[3] + 1
                        for c in caixas_pag))).crop(r)
        # tolerância proporcional à letra: no crédito em corpo 6 de 2008 o espaço não vem como caractere e o
        # vão é de 1,6 pt ("et al.O mecanismo", "Chronicle.In:"); com a tolerância fixa de 3 pt sumia
        for ln in pg.extract_text_lines(return_chars=True, strip=True, x_tolerance_ratio=0.25):
            chars = [c for c in ln["chars"] if c["text"].strip()]
            if not chars:
                continue
            texto, letra = _com_sublinhado(ln).strip(), None
            m = RE_ALT.match(texto)
            c0 = chars[0]
            modo = PERFIS[ANO]["alt"]
            if modo == "parenteses" and m:
                letra, texto = m.group(1), m.group(2)
            elif c0["text"] in "ABCDE" and len(chars) > 1 and (
                    modo == "circulo" and "circled" in c0["fontname"].lower()
                    or modo == "isolada" and chars[1]["x0"] - c0["x1"] > 4.5 and c0["x0"] - r[0] < 25):
                letra, texto = c0["text"], texto[1:].strip()
            if letra and dividir:
                # alternativas curtas na mesma linha ("(A) I. (B) II. (C) III.") ou em grade
                # (A e D numa linha, B e E na outra): a linha é quebrada nas outras letras
                partes = partes_da_linha(pg, ln, chars, modo, r)
                if len(partes) > 1:
                    for k, (l2, t2, x2) in enumerate(partes):
                        linhas.append({"texto": t2 if k else texto_ate(pg, ln, chars, partes, r),
                                       "letra": l2 if k else letra, "ip": ip, "x0": x2, "top": ln["top"],
                                       "bottom": ln["bottom"]})
                    continue
            linhas.append({"texto": texto, "letra": letra, "ip": ip, "x0": c0["x0"], "top": ln["top"],
                           "bottom": ln["bottom"]})
    return linhas


def _marcas_na_linha(chars, modo) -> list[tuple[int, int, str]]:
    """(início, fim, letra) de cada letra de alternativa depois da 1ª, no meio da linha."""
    marcas = []
    for i, c in enumerate(chars):
        if i == 0:
            continue
        t = c["text"]
        if modo == "parenteses":
            if t == "(" and i + 2 < len(chars) and chars[i + 1]["text"] in "ABCDE" and chars[i + 2]["text"] == ")":
                marcas.append((i, i + 2, chars[i + 1]["text"]))
        elif t in "ABCDE" and (
                modo == "circulo" and "circled" in c["fontname"].lower()
                or modo == "isolada" and c["x0"] - chars[i - 1]["x1"] > 4 and i + 1 < len(chars)
                and chars[i + 1]["x0"] - c["x1"] > 4.5 and c["fontname"] == chars[0]["fontname"] == FONTE_LETRA):
            marcas.append((i, i, t))
    # só vale se as letras forem diferentes entre si e da 1ª (senão é texto comum)
    letras = [m[2] for m in marcas]
    return marcas if len(set(letras)) == len(letras) else []


def _texto_entre(pg, ln, x0, x1, r) -> str:
    caixa = (max(r[0], x0), max(r[1], ln["top"] - 1), min(r[2], x1), min(r[3], ln["bottom"] + 1))
    if caixa[2] - caixa[0] < 1:
        return ""
    return (pg.crop(caixa).extract_text() or "").replace("\n", " ").strip()


def partes_da_linha(pg, ln, chars, modo, r) -> list[tuple[str, str, float]]:
    """[(letra, texto, x0)] das alternativas que começam no meio da linha (a 1ª entra vazia,
    o texto dela vem de texto_ate)."""
    marcas = _marcas_na_linha(chars, modo)
    if not marcas:
        return []
    partes = [(None, "", chars[0]["x0"])]
    for k, (i, j, letra) in enumerate(marcas):
        fim = chars[marcas[k + 1][0]]["x0"] - 0.5 if k + 1 < len(marcas) else r[2]
        partes.append((letra, _texto_entre(pg, ln, chars[j]["x1"] + 0.5, fim, r), chars[i]["x0"]))
    return partes


def texto_ate(pg, ln, chars, partes, r) -> str:
    """Texto da 1ª alternativa da linha: depois da letra dela até a 2ª letra."""
    modo = PERFIS[ANO]["alt"]
    ini = chars[2]["x1"] + 0.5 if modo == "parenteses" else chars[0]["x1"] + 0.5
    return _texto_entre(pg, ln, ini, partes[1][2] - 0.5, r)


def fim_das_alternativas(pdf, q: dict) -> dict | None:
    """Primeira linha depois da alternativa E que volta para a margem da letra (as linhas de
    continuação da alternativa ficam recuadas). Daí em diante o texto é da questão seguinte
    (texto de apoio dela, com ou sem título "Texto para as questões ..."). None se não houver."""
    atual, x_letra, base_e = None, None, (-1, 0.0)  # base_e: (página, base) da linha da E
    # linhas quebradas nas letras do meio ("(A) 1. (B) 2. ... (E) 5." numa linha: o texto
    # da linha seguinte, na margem, já é da questão seguinte; 2000 Q45 e Q51). Os rótulos
    # A-E de desenho de 2006 (Q10) não quebram a linha (fonte da letra, FONTE_LETRA).
    for ln in linhas_da_questao(pdf, q):
        letra = ln["letra"]
        if letra and (atual is None and letra == "A" or atual and ord(letra) == ord(atual) + 1):
            # margem = a letra mais à esquerda (com as letras na mesma linha, a E fica no meio)
            atual, x_letra = letra, ln["x0"] if x_letra is None else min(x_letra, ln["x0"])
            base_e = (ln["ip"], ln["bottom"]) if letra == "E" else base_e
            continue
        # linha que começa com letra de alternativa (cópia da linha "(A) 1. (B) 2. ...", 2000
        # Q44) não é o começo da questão seguinte
        # e linha sem palavras (índices "1 2 1 3" de uma fórmula, 2004 Q38) também não
        # e linha ao lado da alternativa E (tabela à esquerda das alternativas, 2005 Q26: a linha
        # "Lâmpadas" começa na altura da E) ainda é da questão: só vale o que começa abaixo dela
        if atual == "E" and ln["x0"] <= x_letra + 3 and not letra \
                and (ln["ip"] != base_e[0] or ln["top"] >= base_e[1] - 1) \
                and sum(ch.isalpha() for ch in ln["texto"]) >= 3:
            return ln
    return None


def texto_da_questao(pdf, q: dict) -> tuple[str, dict[str, str]]:
    """Enunciado e alternativas."""
    corpo, alternativas, atual = [], {}, None
    for ln in linhas_da_questao(pdf, q):
        t, letra = ln["texto"], ln["letra"]
        # começa na letra A (evita "A lei ..." no meio do enunciado); depois dela, qualquer
        # letra ainda não usada (alternativas em grade vêm na ordem A, D, B, E, C)
        if letra and (atual is None and letra == "A" or atual and letra not in alternativas and letra > "A"):
            atual = letra
            alternativas[atual] = t
        elif atual:
            # "cana-de-" no fim da linha + "açúcar": palavra composta, junta sem espaço (o "I-" de "I- a
            # afirmativa", 1998 Q013, fica: antes do hífen tem de haver letra minúscula)
            junta = "" if re.search(r"[a-zà-ÿ]-$", alternativas[atual]) else " "
            alternativas[atual] = (alternativas[atual] + junta + t).strip()
        else:
            corpo.append(t)
    return "\n".join(corpo).strip(), alternativas


def ajustar_bordas(pdf, q: dict) -> dict:
    """Cópia da questão com o topo e o pé de cada pedaço ajustados ao conteúdo dela, só para a imagem
    inteira. Corrige (pedido da correção de 21/12): fio ou linha tracejada de separação no pé (1998-2002,
    2008), resto da faixa "Questão N"/"RASCUNHO" do bloco seguinte (2005-2007), pedaço de figura de
    cima no topo (1998 Q018) e a última linha cortada (2000, 2001: o corte fica 2 pt acima do número
    da questão seguinte e a descida das letras passava dele).
    Conta como conteúdo: letras, imagens e desenhos com o centro dentro do pedaço. Não conta: fio fino
    horizontal (até 1,5 pt de altura), que é separação; um quadro continua inteiro porque os lados
    verticais dele contam. O topo só sobe e o pé só desce até 1,8 pt além do corte original.
    No 1º pedaço, desenho que começa acima da borda é da questão de cima (1998 Q018: base da balança).
    Pedaços lado a lado que formam um retângulo são juntados antes (senão o ajuste os desalinharia)."""
    novos = []
    for i, (ip, (x0, t, x1, b)) in enumerate(E._juntar_pedacos(q["pedacos"])):
        pg = pdf.pages[ip]
        # Fio de separação: traços finos (até 1,5 pt de altura) na mesma altura que, somados, cobrem ao menos
        # 10% da largura do pedaço (1998: fileira de imagens de 0,5 pt; 1999: fio duplo do cabeçalho, 0,7 e
        # 1,44 pt; 2002: linha tracejada, 11%; 2007: borda da faixa "Questão N" do bloco seguinte, 13%).
        # Traço fino curto (marca de régua, sinal de menos) continua contando como conteúdo.
        graficos = list(pg.images) + list(pg.curves) + list(pg.rects) + list(pg.lines)
        finos: dict[int, float] = {}
        for o in graficos:
            if o["bottom"] - o["top"] <= 1.5 and o["x1"] > x0 and o["x0"] < x1:
                y = round((o["top"] + o["bottom"]) / 2)
                finos[y] = finos.get(y, 0) + min(o["x1"], x1) - max(o["x0"], x0)
        # borda de quadro ou tabela não é fio: altura em que começa ou termina um traço vertical da
        # própria questão (centro dentro do pedaço; 2006 Q035 e Q044: linha de baixo da tabela)
        pontas = {round(y) + d for o in graficos if o["bottom"] - o["top"] > 1.5 and o["x1"] - o["x0"] <= 1.5
                  and x0 <= (o["x0"] + o["x1"]) / 2 <= x1 and t <= (o["top"] + o["bottom"]) / 2 <= b
                  for y in (o["top"], o["bottom"]) for d in (-1, 0, 1)}
        fios = {y for y, w in finos.items() if w >= 0.1 * (x1 - x0) and y not in pontas}
        objs = list(pg.chars) + [o for o in graficos if (o["bottom"] - o["top"] > 1.5
                                 or round((o["top"] + o["bottom"]) / 2) not in fios)
                                 and not (i == 0 and o["top"] < t - 0.1)]
        # fios dentro do pedaço (topo e base de cada um), para a folga não alcançá-los
        linhas_fio = [(o["top"], o["bottom"]) for o in graficos if o["bottom"] - o["top"] <= 1.5
                      and round((o["top"] + o["bottom"]) / 2) in fios and t <= o["top"] and o["bottom"] <= b + 2]
        dentro = [o for o in objs
                  if x0 <= (o["x0"] + o["x1"]) / 2 <= x1 and t <= (o["top"] + o["bottom"]) / 2 <= b
                  and (o.get("text") or "x").strip()]
        if not dentro:
            # nada da questão aqui (2007: só a borda da faixa "Questão N" do bloco seguinte, no topo da
            # outra coluna): o pedaço sai da imagem
            continue
        cima = min(o["top"] for o in dentro)
        topo = max([t, cima - 1.5] + [fb + 0.1 for ft, fb in linhas_fio if fb <= cima])
        if i == 0:
            # Imagem da própria questão que começa um pouco acima do número (2005 Q024: o gráfico começa 9 pt
            # acima do "24" e saía com o título cortado). Conta se começa até 20 pt acima da borda, tem o
            # centro dentro do pedaço e não há nada visível (letra ou desenho) entre o topo dela e a borda,
            # na largura do pedaço: assim não pega conteúdo da questão de cima (1998 Q018).
            for im in pg.images:
                if not (t - 20 <= im["top"] < t - 0.1 and x0 <= (im["x0"] + im["x1"]) / 2 <= x1
                        and t <= (im["top"] + im["bottom"]) / 2 <= b):
                    continue
                faixa = (x0, im["top"] - 1.5, x1, t)
                outros = [o for o in list(pg.chars) + graficos if o is not im and E._intersecta(o, faixa)
                          and (o.get("text") or "x").strip()
                          and not (E._intersecta(o, (im["x0"], im["top"], im["x1"], im["bottom"]))
                                   and o["top"] >= im["top"] - 0.1)]
                if not outros:
                    topo = min(topo, im["top"] - 1.5)
        fundo = max(o["bottom"] for o in dentro)
        # só desce além do corte quando o conteúdo passa dele (descida das letras), e no mínimo possível
        pe = min(b + 1.8, fundo + 0.3) if fundo > b else min(b, fundo + 1.5)
        pe = min([pe] + [ft - 0.1 for ft, fb in linhas_fio if ft >= fundo])
        novos.append((ip, (x0, topo, x1, max(pe, topo + 1))))
    return dict(q, pedacos=novos or q["pedacos"])


def symbol_padrao(prova: Path) -> Path:
    """1999: a fonte Symbol vem como TrueType sem o arquivo da fonte embutido. O desenho das imagens usa
    então uma fonte comum no lugar e troca os símbolos pela letra do mesmo código ("→" vira "Æ", "×" vira
    "¥", "≤" vira "£"). Declarada como Type1, a Symbol passa a ser a fonte padrão do PDF (vem com o
    leitor), com os símbolos certos. Grava uma cópia corrigida ao lado do original no cache e devolve o
    caminho dela; sem essa fonte no PDF, devolve o original. A cópia serve só para DESENHAR as imagens:
    lido pela cópia, o texto piora ("→" sai "fi"), então o texto continua vindo do original."""
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import NameObject

    copia = prova.with_name(prova.stem + "_symbol.pdf")
    if copia.exists():
        return copia
    escritor = PdfWriter(clone_from=PdfReader(str(prova)))
    trocou = False
    for pg in escritor.pages:
        fontes = pg["/Resources"].get_object().get("/Font") if "/Resources" in pg else None
        for ref in (fontes.get_object().values() if fontes else []):
            f = ref.get_object()
            fd = f.get("/FontDescriptor")
            embutida = fd is not None and any(k in fd.get_object() for k in ("/FontFile", "/FontFile2", "/FontFile3"))
            if f.get("/BaseFont") == "/Symbol" and f.get("/Subtype") == "/TrueType" and not embutida:
                f[NameObject("/Subtype")] = NameObject("/Type1")
                trocou = True
    if not trocou:
        return prova
    escritor.write(str(copia))
    return copia


# Fonte Symbol (Adobe), códigos 0x22-0x7E fora das letras e 0xA0-0xFF: o PDF guarda o código e o pdfplumber o
# lê como Latin-1 ("®" no lugar de "→", 1999) ou como "(cid:N)" (1998). As letras (a -> α) vêm do
# estruturar_questoes.SYMBOL. O 0xBE (extensor de seta) é usado como travessão (1998 Q017): vira "—".
SYMBOL_ALTO = dict(zip(
    [0x22, 0x24, 0x27, 0x2A, 0x2D, 0x40, 0x5C, 0x5E, 0x7E] + list(range(0xA1, 0xC0)) + list(range(0xC0, 0xE0)),
    "∀∃∋∗−≅∴⊥∼" "ϒ′≤⁄∞ƒ♣♦♥♠↔←↑→↓°±″≥×∝∂•÷≠≡≈…⏐—↵" "ℵℑℜ℘⊗⊕∅∩∪⊃⊇⊄⊂⊆∈∉∠∇®©™∏√⋅¬∧∨⇔⇐⇑⇒⇓"))
# "(cid:N)" de outras fontes, conferidos no PDF (pedido da correção de 21/12)
CID_CONHECIDO = {
    (2005, "Wingdings", 131): "•",        # marcador de lista (Q055)
    (2008, "ArialMT-Identity-H", 377): "•",  # marcador de lista dos projetos I-III (Q007)
    (2008, "SymbolMT-Identity-H", 80): "μ",  # "(μm)" no eixo do gráfico (Q024)
}


def corrigir_caracteres(ano: int, pdf) -> None:
    """Acerta o texto dos caracteres antes de qualquer leitura (questões e textos de apoio): fonte Symbol
    (1998, 1999), "(cid:N)" conhecidos (2005, 2008) e as aspas de 2000 (a fonte Franklin Gothic traz “ ” como
    "―" e "‖"; em 2004 o "―" é travessão de verdade e fica). Não muda as imagens."""
    for pg in pdf.pages:
        for c in pg.chars:
            t, fonte = c["text"], c["fontname"]
            m = re.fullmatch(r"\(cid:(\d+)\)", t)
            if m:
                n = int(m.group(1))
                novo = next((v for (a, f, k), v in CID_CONHECIDO.items() if a == ano and f in fonte and k == n), None)
                if novo is None and fonte.split("+")[-1] == "Symbol":
                    novo = SYMBOL_ALTO.get(n)
                if novo:
                    c["text"] = novo
            elif fonte.split("+")[-1] == "Symbol" and len(t) == 1:
                if ord(t) in SYMBOL_ALTO:
                    c["text"] = SYMBOL_ALTO[ord(t)]
                elif t.isascii() and t.isalpha():
                    c["text"] = t.translate(ES.SYMBOL)
            elif ano == 2000 and "Franklin Gothic" in fonte and t in "―‖":
                c["text"] = "“" if t == "―" else "”"


def marcar_sublinhados(pdf) -> None:
    """Marca com "_sub" as letras sublinhadas no PDF; o texto sai com ++trecho++ e a página mostra
    sublinhado (2003 Q024 pergunta pelo "trecho sublinhado"; em 1998-2008 o sublinhado também
    destaca palavras como "apenas" e "respectivamente").
    Sublinhado = traço fino (até 1,5 pt de altura, 8 pt ou mais de largura) colado embaixo (de 2,5 pt
    acima a 1,5 pt abaixo da base) de 3 ou mais letras de uma mesma linha, que cobrem ao menos 60% do
    traço e chegam às duas pontas dele. Não conta: linha de tabela (traço vertical nas pontas, ou outro
    traço igual a até 40 pt acima ou abaixo)."""
    for pg in pdf.pages:
        chars = [c for c in pg.chars if c["text"].strip()]
        grafs = list(pg.rects) + list(pg.lines)
        verts = [o for o in grafs + list(pg.curves) if o["bottom"] - o["top"] > 3 and o["x1"] - o["x0"] <= 1.5]
        for o in grafs:
            if o["bottom"] - o["top"] > 1.5 or o["x1"] - o["x0"] < 8:
                continue
            em = [c for c in chars if o["x0"] - 1.5 <= (c["x0"] + c["x1"]) / 2 <= o["x1"] + 1.5
                  and -2.5 <= o["top"] - c["bottom"] <= 1.5]
            if len(em) < 3:
                continue
            base = statistics.median(c["bottom"] for c in em)
            em = [c for c in em if abs(c["bottom"] - base) < 2]
            if (not em or sum(c["x1"] - c["x0"] for c in em) < 0.6 * (o["x1"] - o["x0"])
                    or min(c["x0"] for c in em) > o["x0"] + 4 or max(c["x1"] for c in em) < o["x1"] - 4):
                continue
            if any(abs(v["x0"] - o["x0"]) < 2 or abs(v["x1"] - o["x1"]) < 2
                   for v in verts if v["top"] - 2 <= o["top"] <= v["bottom"] + 2):
                continue
            if any(p is not o and abs(p["x0"] - o["x0"]) < 2 and abs(p["x1"] - o["x1"]) < 2
                   and 0 < abs(p["top"] - o["top"]) < 40 and p["bottom"] - p["top"] <= 1.5 for p in grafs):
                continue
            for c in em:
                c["_sub"] = True


def processar(ano: int, saida_raiz: Path) -> Path:
    prova = CACHE / str(ano) / f"{ano}_amarela.pdf"
    if not prova.exists():
        sys.exit(f"Falta {prova}: baixe com baixar() de scripts/comum.py (ver docs/status/download.md).")
    para_desenhar = symbol_padrao(prova)
    gab = json.loads(GABARITOS.read_text(encoding="utf-8"))["gabaritos"][str(ano)]
    global ANO
    ANO = ano
    configurar(ano)
    bruto = pdfplumber.open(str(prova))
    bruto.path = para_desenhar  # o pdfplumber desenha as imagens a partir deste arquivo (texto: original)
    pdf = E.Documento(bruto)
    achar_marcas(ano, pdf)
    # Negrito "falso" (cada letra desenhada 2 ou 4 vezes no mesmo lugar): o texto saía
    # "ÁÁllccooooll" (2007) e "aaaannnnoooossss" (2001). Tira as cópias depois de achar as
    # marcas, porque a marca de 2001 ("8888") depende delas.
    # Cópias ficam a até 0,7 pt; letras dobradas de verdade ("ll" de "William") a 1,2 pt ou mais.
    pdf.pages = [pg.dedupe_chars(tolerance=1.0) for pg in pdf.pages]
    corrigir_caracteres(ano, pdf)
    marcar_sublinhados(pdf)  # 2003 T24: "o trecho sublinhado" (o texto sai com ++trecho++)
    global FONTE_LETRA
    FONTE_LETRA = achar_fonte_letra(pdf) if PERFIS[ano]["alt"] == "isolada" else None
    # troca, só durante este script, as funções do extrator atual que dependem da marca "QUESTÃO N"
    E.cabecalhos = cabecalhos_antigos
    E.e_pagina_de_redacao = nao_e_pagina_de_redacao
    E.zonas_da_pagina = zonas_da_pagina
    E.titulos_de_secao = titulos_antigos
    TITULOS_EXTRA.clear()
    questoes = E.segmentar(pdf)
    if mover_inicios(pdf, questoes):
        questoes = E.segmentar(pdf)  # de novo, com os inícios corrigidos
    # textos de apoio compartilhados: depois do mover_inicios (que subiria de novo a marca da questão)
    CABECALHO_EXTRA.clear()
    if marcar_textos_compartilhados(ano, pdf, questoes):
        questoes = E.segmentar(pdf)
    figura_ao_lado(ano, pdf, questoes)  # 2002 Q60: o gráfico ao lado do número vai inteiro para o texto de apoio
    acertar_textos_compartilhados(ano)
    if ano >= 2006:  # 1999 p. 3: "RASCUNHO" no meio da página, com texto da Q07 abaixo dele
        cortar_no_rascunho(pdf, questoes)

    pasta = saida_raiz / str(ano)
    saida, alertas_gerais = [], []
    for q in questoes:
        n = q["numero"]
        enunciado, alternativas = texto_da_questao(pdf, q)
        visuais = E.elementos_visuais(pdf, q)
        imagem = None
        if visuais:
            arq = pasta / "img" / f"{CHAVE}_Q{n:03d}.png"
            E.salvar_imagem(pdf, ajustar_bordas(pdf, q), arq)  # topo e pé pelo conteúdo (sem fio de separação)
            imagem = arq.relative_to(pasta).as_posix()
        resposta = gab.get(str(n))
        alertas = []
        if len(alternativas) != 5:
            alertas.append(f"{len(alternativas)} alternativas no texto (esperado 5)" + ("; ver a imagem" if visuais else ""))
        elif any(not v for v in alternativas.values()):
            # letras achadas, texto vazio: as alternativas são desenhos (ou o texto se perdeu)
            vazias = "".join(k for k, v in sorted(alternativas.items()) if not v)
            alertas.append(f"alternativa sem texto ({vazias})" + ("; ver a imagem" if visuais else ""))
        if not resposta:
            alertas.append("sem resposta no gabarito")
        if not enunciado:
            alertas.append("enunciado vazio")
        if len(alternativas) == 5:
            tamanhos = sorted(len(v) for v in alternativas.values())
            if len(alternativas["E"]) > max(200, 4 * tamanhos[2]):
                alertas.append("alternativa E longa: pode ter puxado texto da questão seguinte; conferir")
        if "(cid:" in enunciado + " ".join(alternativas.values()):
            alertas.append("caractere sem mapa (cid) no texto")
        alertas_gerais += [f"Q{n}: {a}" for a in alertas]
        saida.append({
            "id": f"{ano}-regular-D1-CD1-Q{n:03d}",
            "prova": {"ano": ano, "aplicacao": "regular", "reaplicacao": False,
                      "rotulo_aplicacao": "Aplicação regular", "descricao": f"ENEM {ano} · Aplicação regular"},
            "area": None,  # 1998-2008: prova sem área
            "numero": n,
            "lingua_estrangeira": None,
            "enunciado": enunciado,
            "alternativas": alternativas,
            "gabarito": resposta,
            "anulada": False,
            # "Texto para as questões 12 e 13": o texto em si é montado depois (estruturar), como em 2009+
            "texto_base": next((E.id_texto_base(ano, "regular", 1, 1, t) for t in E.TEXTOS_BASE
                                if t["texto_base"][0] <= n <= t["texto_base"][1]), None),
            "elementos_visuais": visuais,
            "imagem": imagem,
            "texto_fiel": not visuais,
            "alertas": alertas,
            "fonte": {"prova": URL_PROVA.format(ano=ano), "gabarito": "docs/status/listas/gabaritos_1998_2008.json"},
        })
    alertas_gerais += E.verificar_cobertura(pdf, questoes + E.TEXTOS_BASE)
    pasta.mkdir(parents=True, exist_ok=True)
    destino = pasta / f"{CHAVE}.json"
    destino.write_text(json.dumps(saida, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    gravar_habilidades(ano, saida_raiz)
    # "Texto para as questões 12 e 13" (2005-2008): o texto em si vai para
    # regular_D1_CD1_textos_base.json, pela mesma função de 2009+
    ES.gravar_textos_base(pdf, ano, "regular", 1, 1, pasta)
    numeros = [q["numero"] for q in saida]
    faltando = sorted(set(range(1, 64)) - set(numeros))
    cinco = sum(1 for q in saida if len(q["alternativas"]) == 5)
    print(f"{ano}: {len(saida)} questões (esperado 63), {cinco} com 5 alternativas no texto, "
          f"{sum(1 for q in saida if q['imagem'])} com imagem -> {destino}")
    if faltando:
        print("  FALTANDO:", faltando)
    if E.TEXTOS_BASE:
        print("  textos compartilhados:", ", ".join(f"{a}-{b}" for a, b in (t["texto_base"] for t in E.TEXTOS_BASE)))
    print(f"  alertas: {len(alertas_gerais)}")
    for a in alertas_gerais:
        print("   -", a)
    return destino


def gravar_habilidades(ano: int, saida_raiz: Path) -> None:
    """Habilidade (matriz enem1998, "H1"-"H21") de cada questão, tirada pela download dos relatórios
    pedagógicos, no lugar onde o gerar_banco.py procura (oficial/<ano>_regular_D1_CD1.json).
    Questões inferidas ou duvidosas no relatório levam "habilidade_conferir"."""
    d = json.loads(HABILIDADES.read_text(encoding="utf-8"))
    por_questao = d["habilidade_por_questao"].get(str(ano)) or {}
    conferir = {str(n) for n in (d.get("duvidosos") or {}).get(str(ano), [])}
    conferir |= set((d.get("inferidos") or {}).get(str(ano), {}))
    if not por_questao:
        return  # ano ainda sem habilidade por questão
    questoes = {n: {"habilidade": f"H{h}", **({"habilidade_conferir": True} if n in conferir else {})}
                for n, h in por_questao.items() if h}
    arq = saida_raiz / "oficial" / f"{ano}_{CHAVE}.json"
    arq.parent.mkdir(parents=True, exist_ok=True)
    arq.write_text(json.dumps({"prova": f"{ano} {CHAVE}", "matriz": "enem1998",
                               "fonte": "docs/status/listas/habilidades_1998_2008.json (relatórios pedagógicos do Inep)",
                               "questoes": questoes}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("anos", help="ano (2008) ou faixa (1998-2008)")
    ap.add_argument("--saida", type=Path, default=RAIZ / "data" / "enem", help="pasta raiz da saída")
    a = ap.parse_args()
    ini, _, fim = a.anos.partition("-")
    for ano in range(int(ini), int(fim or ini) + 1):
        processar(ano, a.saida)


if __name__ == "__main__":
    main()

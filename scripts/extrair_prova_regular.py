#!/usr/bin/env python3
"""Extrai as questões de UMA prova regular do ENEM (caderno impresso do INEP).

Para cada questão salva o texto (enunciado + alternativas) e o gabarito.
Quando a questão tem elementos que o texto não representa bem (imagem,
gráfico, desenho, tabela ou fórmula), salva também a imagem da questão
recortada do PDF oficial, que passa a ser a referência fiel.

Uso (uma prova por vez):
    pip install pdfplumber pypdf
    python scripts/extrair_prova_regular.py --ano 2023 --dia 2 --caderno 7

Saída:
    data/enem/<ano>/D<dia>_CD<caderno>.json
    data/enem/<ano>/img/D<dia>_CD<caderno>_Q<numero>.png   (só quando há visual)
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
import logging
import re
import statistics
import sys
from pathlib import Path

try:
    import pdfplumber
    from PIL import Image
except ImportError:  # pragma: no cover
    sys.exit("Instale as dependências: pip install pdfplumber pypdf")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import (  # noqa: E402
    BASE_DOWNLOAD, BASE_INEP, CACHE, RAIZ, URLS_ATE_2019, URLS_ESPANHOL, baixar, contexto_ssl, ler_gabarito, normalizar_resposta,
)
from importar_microdados import URL_MICRODADOS, gabarito_dos_itens  # noqa: E402
import fontes_cff  # noqa: E402,F401  (2021: fontes sem tabela de letras; ver o módulo)

logging.getLogger("pdfminer").setLevel(logging.ERROR)

SAIDA = RAIZ / "data" / "enem"
# Avisos de texto de apoio que o PDF não deixa ler (fonte sem tabela de letras: "(cid:31)(cid:9)..."),
# com página e posição conferidas à mão. Chave "<ano>/<aplicacao>_D<dia>_CD<caderno>".
TITULOS_CONFERIDOS_ARQ = RAIZ / "docs" / "status" / "listas" / "titulos_texto_base_conferidos.json"
TITULOS_CONFERIDOS: dict[int, list[dict]] = {}  # página (0 = 1ª) -> títulos da prova em processamento
RESOLUCAO = 150  # dpi das imagens recortadas

# Geometria do caderno do ENEM (pontos PDF; página 567 x 780). Medida em 2023.
TOPO, BASE = 60.0, 740.0            # abaixo do cabeçalho da página, acima do rodapé
X_ESQ, X_DIR = 25.0, 545.0          # margens laterais do conteúdo
DIVISORIA = (280.0, 288.0)          # faixa entre as colunas (linha divisória ou corredor vazio)
COM_LINHA_DIVISORIA = True          # 2023: linha vertical; 2024: só espaço em branco
MARGEM = 2.0
TAMANHO_MIN_CARACTERE = 3.5         # ignora microtexto de segurança (2024: corpo 1,2–1,8)

# Perfis medidos em cada formato de caderno. Novo formato = novo perfil.
PERFIS = {
    "2023": {"largura": 566.9, "TOPO": 60.0, "BASE": 740.0, "X_ESQ": 25.0, "X_DIR": 545.0,
             "DIVISORIA": (280.0, 288.0), "COM_LINHA_DIVISORIA": True},
    # 2018: dois tamanhos de página (o mesmo leiaute deslocado ~2,5 pt);
    # linha entre as colunas em x = 311,7 / 314,2; rodapé a partir de 765
    "2018a": {"largura": 623.1, "TOPO": 92.0, "BASE": 763.0, "X_ESQ": 52.0, "X_DIR": 571.0,
              "DIVISORIA": (307.0, 317.0), "COM_LINHA_DIVISORIA": True},
    "2018b": {"largura": 628.1, "TOPO": 95.0, "BASE": 766.0, "X_ESQ": 54.0, "X_DIR": 574.0,
              "DIVISORIA": (309.5, 319.5), "COM_LINHA_DIVISORIA": True},
    # 2016: mesma largura do 2018b, mas texto a partir de ~79 pt e rodapé em
    # 778; linha entre colunas em x = 314,1 (de 74 a 769). Só vale até 2016.
    "2016": {"largura": 628.1, "TOPO": 70.0, "BASE": 773.0, "X_ESQ": 54.0, "X_DIR": 574.0,
             "DIVISORIA": (309.5, 319.5), "COM_LINHA_DIVISORIA": True, "ate_ano": 2016, "LINHA_2016": True},
    # 2012-2015 (medido em 16/12/2026 nos 14 cadernos de 628,1 pt): o leiaute do
    # "2016", mas a linha do rodapé fica em 769,7-772,0 (acima da BASE 773) e o
    # texto da prova termina em até 769,9. Com a BASE do "2016" a linha entrava na
    # questão do pé da coluna como "figura" falsa. Só vale até 2015.
    "2015": {"largura": 628.1, "TOPO": 70.0, "BASE": 769.5, "X_ESQ": 54.0, "X_DIR": 574.0,
             "DIVISORIA": (309.5, 319.5), "COM_LINHA_DIVISORIA": True, "ate_ano": 2015},
    # 2011 regular e D2 da 2ª aplicação (628,1 pt): linha do rodapé em 763,8,
    # texto da prova até 761,2. Só vale até 2011.
    "2011": {"largura": 628.1, "TOPO": 70.0, "BASE": 762.5, "X_ESQ": 54.0, "X_DIR": 574.0,
             "DIVISORIA": (309.5, 319.5), "COM_LINHA_DIVISORIA": True, "ate_ano": 2011},
    # 2014 (regular D1): página maior (639,4 x 837,9), o leiaute de 2016
    # deslocado ~5,65 pt; linha entre colunas em x = 319,7 (de 79 a 775).
    # Sem este perfil o caderno cairia no de 2024 (636,6). Só vale até 2014.
    # Rodapé: linha em 775,4 e texto da prova até 772,7 (BASE era 778,7 até 16/12/2026).
    "2014": {"largura": 639.4, "TOPO": 75.7, "BASE": 774.0, "X_ESQ": 59.7, "X_DIR": 579.7,
             "DIVISORIA": (315.2, 325.2), "COM_LINHA_DIVISORIA": True, "ate_ano": 2014},
    # 2009 (medido em 15/12/2026): A4 (595 x 842), sem cabeçalho no alto e sem
    # linha entre as colunas; texto de ~43 a ~736, rodapé em 746; corredor vazio
    # entre as colunas em x = 288-307. Só vale até 2009 (o "2010r" tem a mesma largura).
    "2009": {"largura": 595.0, "TOPO": 38.0, "BASE": 741.0, "X_ESQ": 30.5, "X_DIR": 562.0,
             "DIVISORIA": (290.0, 305.0), "COM_LINHA_DIVISORIA": False, "ate_ano": 2009,
             "CORREDOR_DE_RESERVA": True, "ALTERNATIVAS_POR_LINHA": True, "FOLGA_CABECALHO": 4.0},
    # 2014 3ª aplicação (medido em 16/12/2026): A4 (595 x 842). Código e "2014"
    # no alto (45-62), linha decorativa em 71,8, texto a partir de ~84; rodapé
    # com linha em 788 e texto em 793. Linha entre colunas em x = 297,5 (73-786)
    # só nas páginas de 2 colunas; as outras têm 1 coluna (a página toda).
    # Só vale até 2014 (2009 e 2010r, também A4, têm prioridade nos anos deles).
    "2014t": {"largura": 595.0, "TOPO": 76.0, "BASE": 785.0, "X_ESQ": 35.5, "X_DIR": 562.0,
              "DIVISORIA": (292.5, 302.5), "COM_LINHA_DIVISORIA": True, "ate_ano": 2014},
    # 2011 2ª aplicação D1 (medido em 16/12/2026): 623,1 x 821,5, o leiaute do
    # "2016" (2011 regular e D2 da 2ª aplicação, 628,1 pt) deslocado -2,5 pt:
    # linha entre colunas em x = 311,5 (de 100 a 761), texto 101-757. Fora da
    # área: linha decorativa em 68,7 e o rodapé (linha em 761,3, texto em 767).
    "2011r": {"largura": 623.1, "TOPO": 90.0, "BASE": 759.0, "X_ESQ": 51.5, "X_DIR": 571.5,
              "DIVISORIA": (307.0, 317.0), "COM_LINHA_DIVISORIA": True, "ate_ano": 2011},
    # 2010 (medidos em 15/12/2026): três formatos, só valem até 2010.
    # Regular D1: 608,9 x 821,5; cabeçalho "2010" até 73, texto 76-775, rodapé
    # em 782; linha entre colunas em x = 304,4. Regular D2: 613,9 x 826,5, o
    # mesmo leiaute deslocado ~2,5 pt (linha em x = 306,9).
    "2010a": {"largura": 608.9, "TOPO": 75.0, "BASE": 779.0, "X_ESQ": 41.0, "X_DIR": 568.0,
              "DIVISORIA": (299.4, 309.4), "COM_LINHA_DIVISORIA": True, "ate_ano": 2010,
              "BOLINHAS": True, "FUNDO_2010": True, "ALTERNATIVAS_POR_LINHA": True},
    "2010b": {"largura": 613.9, "TOPO": 78.0, "BASE": 782.0, "X_ESQ": 43.5, "X_DIR": 570.5,
              "DIVISORIA": (301.9, 311.9), "COM_LINHA_DIVISORIA": True, "ate_ano": 2010,
              "BOLINHAS": True, "FUNDO_2010": True, "ALTERNATIVAS_POR_LINHA": True},
    # 2ª aplicação 2010: A4 (595 x 842); código "*azul75sab2*" em 50 e "2010"
    # em 72-82, texto 87-783, rodapé em 791; linha em x = 297,4-297,9.
    # Toda página tem uma moldura (curva 29-567 x 83-789) e algumas páginas de 2 colunas
    # não têm a linha divisória (D2 p. 12): essas são lidas pelo corredor vazio.
    "2010r": {"largura": 595.0, "TOPO": 84.0, "BASE": 787.0, "X_ESQ": 35.0, "X_DIR": 563.0,
              "DIVISORIA": (292.7, 302.7), "COM_LINHA_DIVISORIA": True, "ate_ano": 2010,
              "CORREDOR_SEM_LINHA": True, "FUNDO_2010": True, "ALTERNATIVAS_POR_LINHA": True},
    # 2020 aplicação digital (medido em 26/12/2026): A4 (595,9 x 842,9), uma questão por página, em uma coluna
    # (texto de x 87 a 510). Cabeçalho "Questão 02 - Linguagens, ..." em faixa preta (29-64; na 1ª questão de
    # cada área 64-101, abaixo do título da área), rodapé em faixa a partir de 813. Letras das alternativas
    # em Arial negrito dentro de dois círculos desenhados. Só vale para a aplicação digital (ver PAGINA_DIGITAL).
    "2020d": {"largura": 595.9, "TOPO": 25.0, "BASE": 808.0, "X_ESQ": 85.0, "X_DIR": 512.0,
              "DIVISORIA": (295.0, 300.0), "COM_LINHA_DIVISORIA": True, "aplicacao": "digital",
              "PAGINA_DIGITAL": True},
    "2024": {"largura": 636.6, "TOPO": 95.0, "BASE": 780.0, "X_ESQ": 50.0, "X_DIR": 578.0,
             "DIVISORIA": (311.5, 324.5), "COM_LINHA_DIVISORIA": False},
}


CORREDOR_ADAPTATIVO = False  # 2025+: o corredor entre colunas muda de página para página
CORREDOR_SEM_LINHA = False  # página sem linha divisória (num perfil com linha) é lida pelo corredor vazio
BOLINHAS = False  # 2010 regular: letras das alternativas desenhadas e fundo de página (ver Documento)
FOLGA_CABECALHO = 3.0  # quanto a caixa do "Questão N" sobe acima do texto dele (2009: até 3,6 pt)
ALTERNATIVAS_POR_LINHA = False  # 2009-2010: alternativas de texto pela leitura linha a linha quando o estruturador erra
CORREDOR_DE_RESERVA = False  # 2009: página com as colunas deslocadas usa o corredor medido nela
FUNDO_2010 = False  # 2010: faixas decorativas na borda da página e limpeza do texto (só perfis de 2010)
# 2016 (lido pelo estruturador): ponto "·" da Symbol maior que a linha não define o tamanho dela (2ª apl. D1 Q055,
# "Al₂O₃·3H₂O") e letra que encosta no traço da fração ainda é numerador (2ª apl. D1 Q090, "M/m")
LINHA_2016 = False
PAGINA_DIGITAL = False  # 2020 digital: uma coluna; cabeçalho, rodapé e alternativas desenhados (ver preparar_pagina_digital)


def configurar_geometria(pdf, ano: int | None = None, aplicacao: str | None = None) -> str:
    """Escolhe o perfil pelo tamanho da página e ajusta as constantes."""
    global TOPO, BASE, X_ESQ, X_DIR, DIVISORIA, COM_LINHA_DIVISORIA, CORREDOR_ADAPTATIVO, BOLINHAS, CORREDOR_SEM_LINHA, FUNDO_2010, \
        CORREDOR_DE_RESERVA, ALTERNATIVAS_POR_LINHA, FOLGA_CABECALHO, LINHA_2016, PAGINA_DIGITAL
    CORREDOR_ADAPTATIVO = bool(ano and ano >= 2025)
    # largura mais comum entre as páginas: capa, redação ou uma página avulsa de
    # outro tamanho (2009 D2: só a 2ª página tem 566 pt) não enganam a escolha
    larguras = Counter(round(p.width, 1) for p in pdf.pages)
    largura = max(larguras, key=lambda w: (larguras[w], w == round(pdf.pages[min(1, len(pdf.pages) - 1)].width, 1)))
    # perfis com "ate_ano" só valem até aquele ano (e têm prioridade nele)
    # perfis com "aplicacao" (2020 digital) só valem para aquela aplicação, e nela têm prioridade
    candidatos = {k: v for k, v in PERFIS.items() if (not ano or ano <= v.get("ate_ano", 9999))
                  and v.get("aplicacao") in (None, aplicacao)}
    if any(v.get("aplicacao") == aplicacao for v in candidatos.values()):
        candidatos = {k: v for k, v in candidatos.items() if v.get("aplicacao") == aplicacao}
    nome, perfil = min(candidatos.items(),
                       key=lambda kv: (abs(kv[1]["largura"] - largura), kv[1].get("ate_ano", 9999)))
    if abs(perfil["largura"] - largura) > 3:
        sys.exit(f"Formato de página desconhecido (largura {largura:.1f}); é preciso medir um perfil novo.")
    TOPO, BASE, X_ESQ, X_DIR = perfil["TOPO"], perfil["BASE"], perfil["X_ESQ"], perfil["X_DIR"]
    DIVISORIA, COM_LINHA_DIVISORIA = perfil["DIVISORIA"], perfil["COM_LINHA_DIVISORIA"]
    BOLINHAS = perfil.get("BOLINHAS", False)
    FUNDO_2010 = perfil.get("FUNDO_2010", False)
    LINHA_2016 = perfil.get("LINHA_2016", False)
    CORREDOR_DE_RESERVA = perfil.get("CORREDOR_DE_RESERVA", False)
    ALTERNATIVAS_POR_LINHA = perfil.get("ALTERNATIVAS_POR_LINHA", False)
    FOLGA_CABECALHO = perfil.get("FOLGA_CABECALHO", 3.0)
    CORREDOR_SEM_LINHA = perfil.get("CORREDOR_SEM_LINHA", False)
    PAGINA_DIGITAL = perfil.get("PAGINA_DIGITAL", False)
    if PAGINA_DIGITAL:
        return nome  # uma coluna só: não há linha divisória a procurar
    if COM_LINHA_DIVISORIA and not any(
            DIVISORIA[0] < l["x0"] < DIVISORIA[1] and abs(l["x1"] - l["x0"]) < 1 and l["bottom"] - l["top"] > 300
            for pg in pdf.pages[1:6] for l in pg.lines):
        # 2022: mesma página de 2023, mas sem a linha entre as colunas;
        # as colunas são achadas pelo corredor vazio entre elas
        COM_LINHA_DIVISORIA = False
        nome += " sem linha divisória"
    return nome


# Sublinhado do PDF vira ++trecho++ no texto (a página mostra sublinhado). Em 2009+ só nas questões que citam
# "sublinhad" (ver marcar_sublinhados_da_questao). Liga/desliga para comparar antes x depois.
MARCAR_SUBLINHADO = True


def marcar_sublinhados_da_questao(pdf, q: dict) -> None:
    """2009+: marca o sublinhado só dentro da questão, e só se o texto dela cita "sublinhad" (2016 2ª aplicação
    D2 Q104: "o elemento de coesão sublinhado", nas alternativas). Fora disso, nos cadernos de 2009+, o traço
    fino embaixo de letras é quase sempre outra coisa: traço em cima da linha de baixo (X romano, segmento PC,
    raiz), barra de fração, seta de reação, cota de medida (varredura de 22/12/2026, 35 casos conferidos)."""
    if not MARCAR_SUBLINHADO:
        return
    texto = " ".join(pdf.pages[ip].crop(r).extract_text() or "" for ip, r in q["pedacos"])
    if not re.search(r"sublinhad", texto, re.I):
        return
    for ip, r in q["pedacos"]:
        marcar_sublinhados([pdf.pages[ip]], caixa=r)


def marcar_sublinhados(paginas, caixa=None) -> None:
    """Marca com "_sub" as letras sublinhadas no PDF; o texto sai com ++trecho++ (2003 Q024 pergunta pelo
    "trecho sublinhado"; 2016 2ª aplicação D2 Q104, pelo "elemento de coesão sublinhado" nas alternativas;
    em 1998-2008 o sublinhado também destaca palavras como "apenas" e "respectivamente").
    Sublinhado = traço fino (até 1,5 pt de altura, 5 pt ou mais de largura) colado embaixo (de 2,5 pt acima a
    1,5 pt abaixo da base) de 2 ou mais letras de uma mesma linha, que cobrem ao menos 60% do traço e chegam às
    duas pontas dele. Não conta: linha de tabela (traço vertical nas pontas, ou outro traço igual a até 40 pt
    acima ou abaixo) nem barra de fração (traço curto, letra logo abaixo dele, numerador isolado)."""
    for pg in paginas:
        chars = [c for c in pg.chars if c["text"].strip()]
        grafs = list(pg.rects) + list(pg.lines)
        verts = [o for o in grafs + list(pg.curves) if o["bottom"] - o["top"] > 3 and o["x1"] - o["x0"] <= 1.5]
        for o in grafs:
            if o["bottom"] - o["top"] > 1.5 or o["x1"] - o["x0"] < 5:
                continue
            # letra com folga de 1,5 pt nas pontas; pontuação só em cima do traço ("conquistá-la." sublinha só "la")
            em = [c for c in chars if -2.5 <= o["top"] - c["bottom"] <= 1.5
                  and (o["x0"] - 1.5 <= (c["x0"] + c["x1"]) / 2 <= o["x1"] + 1.5 if c["text"].isalnum()
                       else o["x0"] <= (c["x0"] + c["x1"]) / 2 <= o["x1"])]
            if len(em) < 2:
                continue
            base = statistics.median(c["bottom"] for c in em)
            em = [c for c in em if abs(c["bottom"] - base) < 2]
            if (len(em) < 2 or sum(c["x1"] - c["x0"] for c in em) < 0.6 * (o["x1"] - o["x0"])
                    or min(c["x0"] for c in em) > o["x0"] + 4 or max(c["x1"] for c in em) < o["x1"] - 4):
                continue
            # fração: letra colada embaixo do traço e, em cima, um numerador isolado (nenhuma outra letra da
            # mesma linha a até 12 pt das pontas; texto justificado chega a 7 pt entre palavras). Texto
            # sublinhado continua na linha ("conquistá-la"; 2003 T24: "asfixiante. Não").
            # Traço de 60 pt ou mais não é fração (título de gráfico sublinhado, 2001 Q43; sequência de DNA, 1998 T31).
            if o["x1"] - o["x0"] < 60 \
                    and any(o["x0"] <= (c["x0"] + c["x1"]) / 2 <= o["x1"] and 0 <= c["top"] - o["bottom"] <= 2.5 for c in chars) \
                    and not any(c not in em and abs(c["bottom"] - base) < 2
                                and (o["x0"] - 12 < c["x1"] <= o["x0"] + 0.5 or o["x1"] - 0.5 <= c["x0"] < o["x1"] + 12)
                                for c in chars):
                continue
            if any(abs(v["x0"] - o["x0"]) < 2 or abs(v["x1"] - o["x1"]) < 2
                   for v in verts if v["top"] - 2 <= o["top"] <= v["bottom"] + 2):
                continue
            if any(p is not o and abs(p["x0"] - o["x0"]) < 2 and abs(p["x1"] - o["x1"]) < 2
                   and 0 < abs(p["top"] - o["top"]) < 40 and p["bottom"] - p["top"] <= 1.5 for p in grafs):
                continue
            for c in em:
                # com caixa: só as letras com o centro dentro dela (a questão)
                if caixa is None or (caixa[0] <= (c["x0"] + c["x1"]) / 2 <= caixa[2]
                                     and caixa[1] <= (c["top"] + c["bottom"]) / 2 <= caixa[3]):
                    c["_sub"] = True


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



class Documento:
    """PDF com páginas sem o microtexto de segurança (caracteres minúsculos)."""

    def __init__(self, pdf):
        self.pdf = pdf
        self.pages = [p.filter(lambda o: o.get("object_type") != "char"
                               or o.get("size", 10) >= TAMANHO_MIN_CARACTERE) for p in pdf.pages]
        if BOLINHAS:
            for pg in self.pages:
                trocar_bolinhas(pg)
        if FUNDO_2010:
            for pg in self.pages:
                tirar_faixas_da_borda(pg)
        if CORREDOR_DE_RESERVA:
            for pg in self.pages:
                tirar_divisoria_desenhada(pg)
        if PAGINA_DIGITAL:
            for pg in self.pages:
                preparar_pagina_digital(pg)


def preparar_pagina_digital(pg) -> None:
    """2020 digital: deixa a página como as dos outros anos para o resto do extrator e o estruturador.
    - Faixa preta do cabeçalho e faixa do rodapé (curva e retângulo da largura do texto, até 45 pt de
      altura): saem (senão viram figura). Do texto da faixa do cabeçalho fica só "Questão NN", em negrito
      (como em `cabecalhos`); o " - <área>" sai.
    - Título da área acima do cabeçalho (1ª questão de cada área; corpo 12,6): sai.
    - Letra da alternativa (Arial negrito dentro de dois círculos de ~10,5 e ~12,6 pt): passa para a fonte
      dos marcadores (como em `trocar_bolinhas`) e os círculos saem."""
    largura = X_DIR - X_ESQ
    largos = [o for o in pg.objects.get("curve", []) + pg.objects.get("rect", []) if o["x1"] - o["x0"] > 0.8 * largura]
    if pg.page_number == 1:
        return  # capa (moldura azul da página toda): fica como está
    faixas = [o for o in largos if o["bottom"] - o["top"] < 45]
    tirar = {id(o) for o in faixas}
    # Moldura de largura total (questões 53-56 do D1: retângulo preto com um branco 1 pt menor por dentro) e
    # sobras escondidas sob um retângulo branco (2ª página da questão 16): retângulos brancos largos e os
    # pretos que têm um branco largo por dentro saem; o texto dentro deles fica.
    branco = lambda o: o.get("non_stroking_color") in ((1, 1, 1), (1.0, 1.0, 1.0), [1, 1, 1])
    brancos = [o for o in largos if o["bottom"] - o["top"] >= 45 and branco(o)]
    for o in largos:
        if o["bottom"] - o["top"] < 45:
            continue
        if branco(o) or any(abs(w["x0"] - o["x0"]) < 3 and abs(w["x1"] - o["x1"]) < 3 and w is not o
                            and (w["top"] <= o["top"] + 3) for w in brancos):
            tirar.add(id(o))
    cabecalho = [f for f in faixas if f["top"] < 120]
    chars = pg.objects.get("char", [])
    ficam = []
    for c in chars:
        meio = (c["top"] + c["bottom"]) / 2
        na_faixa = any(f["top"] <= meio <= f["bottom"] and f["x0"] <= c["x0"] <= f["x1"] for f in cabecalho)
        if na_faixa:
            ficam.append(c)
        elif cabecalho and c["size"] >= 11.5 and c["bottom"] <= min(f["top"] for f in cabecalho) + 1:
            continue  # título da área
        else:
            ficam.append(c)
    # na faixa do cabeçalho: fica de "Questão" até o número; do hífen em diante sai
    saem = set()
    for f in cabecalho:
        linha = sorted((c for c in ficam if f["top"] <= (c["top"] + c["bottom"]) / 2 <= f["bottom"]
                        and f["x0"] <= c["x0"] <= f["x1"]), key=lambda c: c["x0"])
        corte = next((i for i, c in enumerate(linha) if c["text"] == "-"), len(linha))
        for i, c in enumerate(linha):
            if i >= corte:
                saem.add(id(c))
            else:
                c["fontname"] = "Digital+Arial-BoldMT"
    ficam = [c for c in ficam if id(c) not in saem]
    # alternativas: letra A-E com o centro dentro de um círculo de 9 a 14 pt
    circulos = [o for o in pg.objects.get("curve", []) if 9 <= o["x1"] - o["x0"] <= 14 and 9 <= o["bottom"] - o["top"] <= 14]
    for c in ficam:
        if c["text"] not in "ABCDE" or not c["text"] or "bold" not in c["fontname"].lower():
            continue
        cx, cy = (c["x0"] + c["x1"]) / 2, (c["top"] + c["bottom"]) / 2
        em = [o for o in circulos if o["x0"] <= cx <= o["x1"] and o["top"] <= cy <= o["bottom"]]
        if em:
            c["fontname"] = "Digital+BundesbahnPi"
            tirar |= {id(o) for o in em}
    pg.objects["char"] = acertar_espacos(ficam)
    for tipo in ("curve", "rect"):
        if tipo in pg.objects:
            pg.objects[tipo] = [o for o in pg.objects[tipo] if id(o) not in tirar]


def acertar_espacos(chars: list[dict]) -> list[dict]:
    """2020 digital: em algumas linhas o PDF não grava o espaço entre as palavras (só afasta as letras: "ofim",
    "horaspordia") ou grava um espaço que não ocupa lugar no meio da palavra ("prolifera ção"). Dentro da
    palavra as letras ficam encostadas (vão de 0 pt), então quem manda é o vão que se vê na página:
    - espaço gravado entre duas letras encostadas (menos de 0,3 pt): sai;
    - vão de 1 a 4,5 pt entre duas letras do mesmo tamanho, sem espaço gravado (ou com um espaço em letra
      menor, que a leitura descarta, D2 Q162 e Q167): ganha um espaço."""
    linhas: list[list[dict]] = []
    for c in sorted(chars, key=lambda c: c["bottom"]):
        if linhas and c["bottom"] - linhas[-1][0]["bottom"] < 1:
            linhas[-1].append(c)
        else:
            linhas.append([c])
    visiveis = [c for c in chars if c["text"].strip()]
    saem, novos = set(), {}
    for linha in linhas:
        linha.sort(key=lambda c: c["x0"])
        letras = [c for c in linha if c["text"].strip()]
        for a, b in zip(letras, letras[1:]):
            vao = b["x0"] - a["x1"]
            if abs(a["size"] - b["size"]) >= 0.5 or vao >= 4.5:
                continue
            entre = [c for c in linha if not c["text"].strip() and
                     (a["x0"] + a["x1"]) / 2 < c["x0"] < (b["x0"] + b["x1"]) / 2]
            inteiros = [c for c in entre if abs(c["size"] - a["size"]) < 0.5]
            if entre and -0.3 < vao < 0.3:
                saem |= {id(c) for c in entre}
            elif not inteiros and vao >= 1 and not any(  # índice ou expoente no vão ("CO₂,"): não é espaço
                    a["x1"] - 0.5 < (c["x0"] + c["x1"]) / 2 < b["x0"] + 0.5 and c["top"] < a["bottom"] - 1
                    and c["bottom"] > a["top"] + 1 and c is not a and c is not b for c in visiveis):
                novos[id(b)] = dict(a, text=" ", x0=a["x1"], x1=b["x0"], width=vao)
    saida = []
    for c in chars:
        if id(c) in novos:
            saida.append(novos[id(c)])
        if id(c) not in saem:
            saida.append(c)
    return saida


def incluir_figuras_da_borda(pdf, questoes: list[dict]) -> None:
    """2020 digital: figura que passa um pouco da área de texto (à direita na D2 Q121, embaixo na D2 Q123) saía
    cortada. O pedaço da questão cresce até a borda da figura."""
    for q in questoes:
        for i, (ip, (x0, t, x1, b)) in enumerate(q["pedacos"]):
            figs = [o for o in pdf.pages[ip].images if x0 <= o["x0"] < x1 and t <= o["top"] < b]
            q["pedacos"][i] = (ip, (x0, t, max([x1] + [o["x1"] + 1 for o in figs if o["x1"] < x1 + 25]),
                                    max([b] + [o["bottom"] + 1 for o in figs if o["bottom"] < b + 25])))


def tirar_divisoria_desenhada(pg) -> None:
    """2009: a linha entre as colunas vem desenhada como retângulo fino (x 297 ou
    316, da altura da página), não como linha. Não é conteúdo de questão: no
    recorte de uma coluna ela virava "desenho" (2009 D1 Q42: a alternativa E
    inteira salva como imagem por causa dela)."""
    rects = pg.objects.get("rect", [])
    fora = [r for r in rects if r["x1"] - r["x0"] < 2 and r["bottom"] - r["top"] >= 0.6 * (BASE - TOPO)
            and X_ESQ + 100 < r["x0"] < X_DIR - 100]
    if fora:
        pg.objects["rect"] = [r for r in rects if not any(r is f for f in fora)]


def tirar_faixas_da_borda(pg) -> None:
    """2010: faixa decorativa alta na borda da página (curva ou retângulo que
    passa da margem do texto, mais estreito que meia página; ex.: regular D2,
    x 493-605). Não é figura, mas entrava na coluna: virava "figura" falsa e
    tapava o espaço entre as alternativas (a 2ª linha de uma ia para a outra).
    A moldura da 2ª aplicação (quase a página toda) também sai, logo abaixo."""
    for tipo in ("curve", "rect"):
        objs = pg.objects.get(tipo, [])
        fora = [o for o in objs if o["bottom"] - o["top"] >= 0.6 * (BASE - TOPO)
                and o["x1"] - o["x0"] < 0.5 * pg.width and (o["x0"] < X_ESQ - 1 or o["x1"] > X_DIR + 1)]
        if fora:
            pg.objects[tipo] = [o for o in objs if not any(o is f for f in fora)]
    # moldura da página (2ª aplicação): já não separava colunas (`eh_moldura`), mas na questão de largura total o
    # meio dela cai dentro da questão e tudo virava figura (2ª apl. D1 Q052 e Q060)
    for tipo in ("curve", "rect"):
        objs = pg.objects.get(tipo, [])
        if any(eh_moldura(o) for o in objs):
            pg.objects[tipo] = [o for o in objs if not eh_moldura(o)]
    # faixa cinza do "Questão N" e logotipo do alto: curvas preenchidas no cinza
    # da decoração que passam da área do texto (pela margem ou pelo alto). A
    # caixa delas desce 55-300 pt abaixo do rótulo, então não cabiam na faixa do
    # cabeçalho e viravam "figura", levando junto o 1º parágrafo da questão
    # (regular D1 Q013, 2ª apl. D2 Q147). Figura de questão não sai da coluna.
    curvas = pg.objects.get("curve", [])
    decoracao = [o for o in curvas if o.get("fill") and str(o.get("non_stroking_color")) in CINZA_DECORACAO_2010
                 and (o["x0"] < X_ESQ - 1 or o["x1"] > X_DIR + 1 or o["top"] < TOPO - 1)]
    if decoracao:
        pg.objects["curve"] = [o for o in curvas if not any(o is d for d in decoracao)]
    # imagem que passa da borda da página (regular D2 Q144: figura em 567-1097
    # numa página de 826): conta só a parte visível. Sem isso, a parte dentro
    # da questão ficava abaixo de 30% da caixa e a figura não era vista.
    # Folha A4 escaneada inteira: troca a imagem pelos pedaços que aparecem (uma imagem por pedaço; nenhuma se
    # nada aparece). O recorte da figura desenha a página, então só a caixa importa.
    imagens = []
    for im in pg.objects.get("image", []):
        x0, top, x1, bottom = max(im["x0"], 0), max(im["top"], 0), min(im["x1"], pg.width), min(im["bottom"], pg.height)
        caixas = caixas_da_tinta(im, (x0, top, x1, bottom), pg) if x1 > x0 and bottom > top else None
        for c in caixas or []:
            imagens.append(dict(im, x0=c[0], top=c[1], x1=c[2], bottom=c[3], width=c[2] - c[0], height=c[3] - c[1],
                                y0=pg.height - c[3], y1=pg.height - c[1]))
        if caixas is None:
            if (x0, top, x1, bottom) != (im["x0"], im["top"], im["x1"], im["bottom"]) and x1 > x0 and bottom > top:
                im.update(x0=x0, top=top, x1=x1, bottom=bottom, width=x1 - x0, height=bottom - top)
            imagens.append(im)
    pg.objects["image"] = imagens
    tirar_rotulos_2010(pg)


def caixas_da_tinta(im, visivel, pg):
    """2010: algumas figuras vêm como uma folha A4 escaneada inteira (srcsize de 1500 px ou mais nos dois lados) ou
    como imagem de fundo branco com mais de 500 letras da página por cima,
    quase toda branca, posta fora do lugar e recortada pelo PDF (regular D2 Q160: caixa de -187 a 527 na
    horizontal; Q138: três folhas sobrepostas, cada uma mostrando um pedaço). A caixa dela cobria a questão toda e
    o texto virava parte da figura (questões inteiras numa imagem só; alternativas-imagem repetidas).
    Devolve as caixas só dos pedaços que aparecem na página:
    1. a tinta da folha (pixel mais escuro que 200 de 255), sem o lugar das letras da página (a folha às vezes traz
       o texto da questão, escondido e reescrito por cima como letras), é partida em pedaços miúdos (faixa branca
       de 6 pt);
    2. um pedaço aparece se 70% da tinta dele está escura na página desenhada E a página não tem tinta onde a folha
       é branca (a folha é opaca: o que aparece dela é igual a ela). Some assim o que o PDF esconde: cabeçalho
       "MT - PROVA I", número de página, código do arquivo, desenhos de outras questões;
    3. os pedaços que aparecem viram uma caixa por bloco (separados por 24 pt na vertical ou 36 pt na horizontal).
    None se a imagem não é desse tipo ou os pixels não dão para ler."""
    larg, alt = im.get("srcsize") or (0, 0)
    letras = sum(1 for c in pg.chars if visivel[0] < (c["x0"] + c["x1"]) / 2 < visivel[2]
                 and visivel[1] < (c["top"] + c["bottom"]) / 2 < visivel[3] and c["text"].strip())
    # folha escaneada, ou imagem de fundo branco sob muito texto (regular D1 Q075: mapa em caixa que desce até o
    # fim da coluna, sob 900 letras). Com pouco texto por cima é figura de verdade (rótulos, texto escondido).
    if (larg < 1500 or alt < 1500) and letras < 500:
        return None
    try:
        from PIL import Image, ImageChops, ImageDraw, ImageFilter
        import io
        filtros = [f for f, _ in im["stream"].get_filters()]
        dados = im["stream"].get_data()
        if filtros and "DCTDecode" in str(filtros[-1]):
            img = Image.open(io.BytesIO(dados)).convert("L")
        else:
            img = Image.frombytes("L", (larg, alt), dados)
    except Exception:
        return None
    K = 2  # pixels por ponto
    x0, top, x1, bottom = visivel
    px = lambda x: (x - im["x0"]) / (im["x1"] - im["x0"]) * img.width
    py = lambda y: (y - im["top"]) / (im["bottom"] - im["top"]) * img.height
    tam = (max(1, round((x1 - x0) * K)), max(1, round((bottom - top) * K)))
    escura = lambda i: i.point(lambda v: 255 if v < 200 else 0)
    tinta = escura(img.crop((px(x0), py(top), px(x1), py(bottom))).resize(tam))
    pagina = escura(pg.crop((x0, top, x1, bottom)).to_image(resolution=72 * K).original.convert("L").resize(tam))
    for camada in (tinta, pagina):  # o lugar das letras da página não conta, nem na folha nem na página
        apaga = ImageDraw.Draw(camada)
        for c in pg.chars:
            if c["x1"] > x0 and c["x0"] < x1 and c["bottom"] > top and c["top"] < bottom:
                apaga.rectangle(((c["x0"] - x0) * K - 1, (c["top"] - top) * K - 1,
                                 (c["x1"] - x0) * K + 1, (c["bottom"] - top) * K + 1), fill=0)
    # engrossadas 3 px: a folha e o desenho da página não batem pixel a pixel
    pagina_grossa = pagina.filter(ImageFilter.MaxFilter(7))
    tinta_grossa = tinta.filter(ImageFilter.MaxFilter(7))
    conta = lambda i, c: i.crop(c).histogram()[255]  # pixels de tinta em c

    def cortes(c, horizontal, vao):
        """Partes de c (x0, y0, x1, y1 em pixels) com tinta, separadas por `vao` pixels brancos."""
        parte = tinta.crop(c)
        perfil = list(parte.resize((parte.width, 1) if horizontal else (1, parte.height), Image.BOX).getdata())
        out, ini, branco = [], None, 0
        for i, v in enumerate(perfil + [0] * vao):
            if v:
                ini = i if ini is None else ini
                branco = 0
            elif ini is not None:
                branco += 1
                if branco >= vao:
                    a, b = ini, i - branco + 1
                    out.append((c[0] + a, c[1], c[0] + b, c[3]) if horizontal else (c[0], c[1] + a, c[2], c[1] + b))
                    ini, branco = None, 0
        return out

    def miudos(c, horizontal=False, parado=0):
        """Corte em X e Y alternado até não partir mais (2 tentativas seguidas sem partir)."""
        partes = cortes(c, horizontal, 6 * K)
        if len(partes) == 1 and partes[0] == c or not partes:
            return [c] if parado else miudos(c, not horizontal, 1)
        return [m for p in partes for m in miudos(p, not horizontal, 0)]

    def aparece(c):
        tot = conta(tinta, c)
        if not tot:
            return False
        vista = conta(ImageChops.multiply(tinta, pagina_grossa), c)
        sobra = conta(ImageChops.subtract(pagina, tinta_grossa), c)  # página escura onde a folha é branca
        return vista >= 0.7 * tot and sobra <= 0.3 * tot

    visiveis = [m for m in miudos((0, 0) + tinta.size) if aparece(m)]
    # agrupa os pedaços que aparecem: blocos separados por 24 pt na vertical ou 36 pt na horizontal
    grupos = []
    for m in sorted(visiveis, key=lambda m: (m[1], m[0])):
        for g in grupos:
            if m[0] < g[2] + 36 * K and g[0] < m[2] + 36 * K and m[1] < g[3] + 24 * K and g[1] < m[3] + 24 * K:
                g[:] = [min(g[0], m[0]), min(g[1], m[1]), max(g[2], m[2]), max(g[3], m[3])]
                break
        else:
            grupos.append(list(m))
    caixas = [(x0 + g[0] / K, top + g[1] / K, x0 + g[2] / K, top + g[3] / K) for g in grupos]
    return [c for c in caixas if c[2] - c[0] >= 15 and c[3] - c[1] >= 15]  # risco ou pedaço de letra não é figura


# cinza da faixa do "Questão N": 30% de preto (CMYK) no regular, RGB na 2ª aplicação
CINZA_DECORACAO_2010 = {"(0.0, 0.0, 0.0, 0.3)", "(0.73333, 0.74118, 0.74902)"}

ROTULO_ESCONDIDO_2010 = re.compile(r"Rascunho|(MT|CN|CH|LC)-PROVAI+")


def tirar_rotulos_2010(pg) -> None:
    """2010: tira da página caracteres que não são texto da questão:
    - fonte Courier (só no regular D2): marcas de arquivo das figuras, escondidas,
      com linhas de 80 "_" e números ("006", "45"), que se misturavam ao texto
      ("pe_lo__h_á_b_it_o") e viravam números soltos;
    - linha de 40 ou mais "_" seguidos na mesma fonte (regular D2 p. 27);
    - rótulo "MT - PROVA I" escondido nas figuras;
    - rótulo "Rascunho" do espaço de rascunho (entrava na alternativa E).
    Os grupos são feitos por fonte e altura, para não pegar letras de outra linha."""
    chars = pg.objects.get("char", [])
    tirar = {id(c) for c in chars if c["fontname"].split("+")[-1] == "Courier"}
    grupos: dict[tuple, list] = {}
    for c in chars:
        if id(c) not in tirar:
            grupos.setdefault((c["fontname"], round(c["top"])), []).append(c)
    for cs in grupos.values():
        cs = sorted((c for c in cs if c["text"].strip()), key=lambda c: c["x0"])
        texto = "".join(c["text"] for c in cs)
        for m in re.finditer(r"_{40,}", texto):
            tirar |= {id(c) for c in cs[m.start():m.end()]}
        for m in ROTULO_ESCONDIDO_2010.finditer(texto):
            # "Rascunho" só quando é a palavra solta (o rótulo; pode dividir a
            # altura com o "Questão N" da outra coluna), não dentro de uma frase
            a, b = m.start(), m.end()
            if m.group() == "Rascunho" and (a and cs[a]["x0"] - cs[a - 1]["x1"] < 20
                                            or b < len(cs) and cs[b]["x0"] - cs[b - 1]["x1"] < 20):
                continue
            tirar |= {id(c) for c in cs[m.start():m.end()]}
    if tirar:
        pg.objects["char"] = [c for c in chars if id(c) not in tirar]


# 2010 regular: a letra da alternativa é um disco preto (~7 pt) com a letra
# vazada em branco, feita de curvas, sem caractere. A letra é reconhecida pelo
# número de pontos das curvas de dentro do disco (medido nos 2 cadernos azuis:
# 90 e 95 de cada letra, nenhuma outra bolinha com essas formas).
LETRA_DA_BOLINHA = {(4, 9): "A", (10, 10, 16): "B", (19,): "C", (12, 12): "D", (13,): "E"}


def trocar_bolinhas(pg) -> None:
    """Troca cada bolinha de alternativa por um caractere da letra, na fonte
    dos marcadores (o resto do extrator e o estruturador passam a vê-la como
    nos outros anos), e tira as curvas da bolinha (senão viram figura)."""
    curvas = pg.objects.get("curve", [])
    modelo = next((c for c in pg.chars if c.get("size", 0) >= 8), None)
    if modelo is None:
        return
    tirar = set()
    for d in curvas:
        w, h = d["x1"] - d["x0"], d["bottom"] - d["top"]
        if not (6 <= w <= 8.5 and 6 <= h <= 8.5 and d.get("fill")):
            continue
        dentro = [c for c in curvas if c is not d and c["x0"] >= d["x0"] - .1 and c["x1"] <= d["x1"] + .1
                  and c["top"] >= d["top"] - .1 and c["bottom"] <= d["bottom"] + .1]
        letra = LETRA_DA_BOLINHA.get(tuple(sorted(len(c["pts"]) for c in dentro)))
        if not letra:
            continue
        tirar |= {id(d)} | {id(c) for c in dentro}
        ch = dict(modelo)  # mesmo formato de um caractere real da página
        ch.update(text=letra, fontname="Bolinha+BundesbahnPi", x0=d["x0"], x1=d["x1"], width=w,
                  top=d["top"], bottom=d["bottom"], height=h, doctop=d["doctop"], y0=d["y0"], y1=d["y1"])
        pg.objects["char"].append(ch)
    # Fundo da página (curvas do tamanho da folha, algumas saindo dela): não é
    # figura de nenhuma questão, mas encostava em todas.
    for c in curvas:
        if (c["bottom"] - c["top"] >= 0.6 * (BASE - TOPO)
                and (c["x0"] < 0 or c["x1"] > pg.width or c["x1"] - c["x0"] >= 0.9 * (X_DIR - X_ESQ))):
            tirar.add(id(c))
    if tirar:
        pg.objects["curve"] = [c for c in curvas if id(c) not in tirar]
        pg.objects["char"].sort(key=lambda c: (c["doctop"], c["x0"]))

AREAS = {
    (1, "LC"): range(1, 46), (1, "CH"): range(46, 91),
    (2, "CN"): range(91, 136), (2, "MT"): range(136, 181),
}
# Nomes oficiais das áreas de conhecimento do ENEM.
NOMES_AREA = {
    "LC": "Linguagens, Códigos e suas Tecnologias",
    "CH": "Ciências Humanas e suas Tecnologias",
    "CN": "Ciências da Natureza e suas Tecnologias",
    "MT": "Matemática e suas Tecnologias",
}
APLICACOES = {
    # aplicação: (trecho do nome do arquivo no INEP até 2024, rótulo)
    "regular": ("impresso", "Aplicação regular"),
    "reaplicacao": ("reaplicacao_PPL", "Reaplicação"),
    # 2014: 3ª aplicação, com os mesmos números de caderno da PPL (D1 CD3, D2 CD6)
    "terceira": ("terceira_aplicacao", "3ª aplicação"),
    # 2016: 2ª aplicação (dez./2016, escolas ocupadas); só para o nome no cache (endereço em URLS_ATE_2019)
    "segunda": ("segunda_aplicacao", "2ª aplicação"),
    # 2025: aplicação própria para Belém, Ananindeua e Marituba (outra prova)
    "belem": (None, "Aplicação Belém, Ananindeua e Marituba"),
    # 2020: aplicação digital (prova feita no computador). No 1º dia o INEP publica dois arquivos por
    # caderno, um com as questões de inglês e outro com as de espanhol (ver arquivos_espanhol)
    "digital": ("digital", "Aplicação digital"),
}
# Desde 2025 todas as aplicações usam "impresso" e os dias seguem em
# sequência: regular D1/D2, Belém D3/D4, reaplicação D5/D6.
DESLOCAMENTO_DIA_2025 = {"regular": 0, "belem": 2, "reaplicacao": 4}


def arquivos(ano: int, aplicacao: str, dia: int, caderno: int) -> tuple[str, str]:
    """Nomes (prova, gabarito) no site do INEP. `dia` é o dia lógico (1 ou 2)."""
    if ano >= 2025:
        trecho, d = "impresso", dia + DESLOCAMENTO_DIA_2025[aplicacao]
    else:
        trecho, d = APLICACOES[aplicacao][0], dia
        if trecho is None:
            sys.exit(f"Aplicação {aplicacao!r} não existe em {ano}.")
    # digital, 1º dia: este nome é só do cache, para o caderno montado por juntar_versoes_digitais
    # (o INEP publica as versões com inglês e com espanhol em arquivos separados)
    return f"{ano}_PV_{trecho}_D{d}_CD{caderno}.pdf", f"{ano}_GB_{trecho}_D{d}_CD{caderno}.pdf"


def arquivos_espanhol(ano: int, aplicacao: str, dia: int, caderno: int) -> tuple[str, str] | None:
    """Digital, 1º dia: nomes (prova, gabarito) da versão com espanhol, de onde vêm só as questões 1 a 5
    de espanhol (as 40 comuns de LC estão nela em outra ordem). Nas outras aplicações: None."""
    if (ano, aplicacao, dia, caderno) not in URLS_ESPANHOL:
        return None
    return tuple(c.rsplit("/", 1)[1] for c in URLS_ESPANHOL[(ano, aplicacao, dia, caderno)])


def urls_espanhol(ano: int, aplicacao: str, dia: int, caderno: int) -> tuple[str, str] | None:
    """Endereços (prova, gabarito) da versão com espanhol; None se não houver (ver arquivos_espanhol)."""
    if (ano, aplicacao, dia, caderno) not in URLS_ESPANHOL:
        return None
    return tuple(BASE_INEP + c for c in URLS_ESPANHOL[(ano, aplicacao, dia, caderno)])


def _pagina_da_questao(leitor, numero: int) -> int:
    """Índice da 1ª página com o cabeçalho "Questão NN -" (PDF da aplicação digital)."""
    for i, pg in enumerate(leitor.pages):
        if re.search(rf"Questão\s*0*{numero}\s*-", pg.extract_text() or ""):
            return i
    sys.exit(f"Questão {numero} não encontrada no PDF digital.")


def juntar_versoes_digitais(ano: int, aplicacao: str, dia: int, caderno: int, ctx) -> tuple[Path, dict]:
    """Digital, 1º dia: baixa as versões com inglês e com espanhol e monta no cache um caderno só, como o
    dos outros anos: páginas da versão com inglês até a questão 5, depois as das questões 1 a 5 da versão
    com espanhol, depois o resto da versão com inglês (as 40 comuns de LC ficam na ordem da versão com
    inglês). Devolve (caderno montado, gabarito juntado no formato de `ler_gabarito`)."""
    from pypdf import PdfReader, PdfWriter
    pastas = CACHE / str(ano)
    (u_pv_in, u_gb_in), (u_pv_es, u_gb_es) = urls(ano, aplicacao, dia, caderno), urls_espanhol(ano, aplicacao, dia, caderno)
    pv_in, gb_in, pv_es, gb_es = (baixar(u, pastas / u.rsplit("/", 1)[1], ctx) for u in (u_pv_in, u_gb_in, u_pv_es, u_gb_es))
    destino = pastas / arquivos(ano, aplicacao, dia, caderno)[0]
    if not destino.exists():
        ing, esp = PdfReader(str(pv_in)), PdfReader(str(pv_es))
        p6_in, p1_es, p6_es = _pagina_da_questao(ing, 6), _pagina_da_questao(esp, 1), _pagina_da_questao(esp, 6)
        escritor = PdfWriter()
        for pg in list(ing.pages[:p6_in]) + list(esp.pages[p1_es:p6_es]) + list(ing.pages[p6_in:]):
            escritor.add_page(pg)
        with destino.open("wb") as f:
            escritor.write(f)
    g_in, g_es = ler_gabarito(gb_in)["comum"], ler_gabarito(gb_es)["comum"]
    linguas = {n: {"ingles": g_in[n], "espanhol": g_es[n]} for n in range(1, 6)}
    comum = {n: g for n, g in g_in.items() if n > 5}
    return destino, {"comum": comum, "linguas": linguas}


def urls(ano: int, aplicacao: str, dia: int, caderno: int) -> tuple[str, str]:
    """Endereços reais (prova, gabarito) no site do INEP. Até 2019 vêm da
    tabela URLS_ATE_2019 (outras pastas e outros nomes); depois, do padrão."""
    if (ano, aplicacao, dia, caderno) in URLS_ATE_2019:
        # gabarito None = sem gabarito em PDF legível; vem do ITENS_PROVA (microdados)
        return tuple(BASE_INEP + c if c else None for c in URLS_ATE_2019[(ano, aplicacao, dia, caderno)])
    nome_prova, nome_gab = arquivos(ano, aplicacao, dia, caderno)
    return BASE_DOWNLOAD + nome_prova, BASE_DOWNLOAD + nome_gab
SIMBOLOS_FORMULA = set("√∑∫∞≤≥≠≈±×÷πΔ∆θλμσΩωαβγ⋅·∙")
FONTES_FORMULA = ("symbol", "math", "cambria", "euclid", "mt extra", "mtextra")
FONTE_ALTERNATIVA = "bundesbahnpi"   # fonte dos marcadores (A)...(E)
# Fontes que só desenham a letra da alternativa: BundesbahnPi (anos recentes) e
# Circled-Letters (2009: letra dentro de um círculo).
FONTES_ALTERNATIVA = (FONTE_ALTERNATIVA, "circled-letters")


def fonte_de_alternativa(nome: str) -> bool:
    return any(f in nome.lower() for f in FONTES_ALTERNATIVA)


# Até 2016 a ordem dos dias era outra: 1º dia CH (1-45) e CN (46-90);
# 2º dia LC (91-135, com a língua estrangeira em 91-95) e MT (136-180).
AREAS_ATE_2016 = {
    (1, "CH"): range(1, 46), (1, "CN"): range(46, 91),
    (2, "LC"): range(91, 136), (2, "MT"): range(136, 181),
}
# 2009: 1º dia com CN (1-45) antes de CH (46-90); 2º dia igual a 2010-2016,
# mas LC com 45 questões e sem língua estrangeira.
AREAS_2009 = {
    (1, "CN"): range(1, 46), (1, "CH"): range(46, 91),
    (2, "LC"): range(91, 136), (2, "MT"): range(136, 181),
}


def tabela_de_areas(ano: int) -> dict:
    return AREAS_2009 if ano <= 2009 else AREAS_ATE_2016 if ano <= 2016 else AREAS


def area_da_questao(dia: int, numero: int, ano: int = 2017) -> str:
    for (d, area), faixa in tabela_de_areas(ano).items():
        if d == dia and numero in faixa:
            return area
    return "?"


def questao_de_lingua(ano: int, dia: int, numero: int) -> bool:
    """As 5 primeiras questões de Linguagens têm versão em inglês e em espanhol."""
    if ano <= 2009:
        return False  # 2009: sem língua estrangeira (entrou em 2010)
    if ano <= 2016:
        return dia == 2 and 91 <= numero <= 95
    return dia == 1 and numero <= 5


# --------------------------------------------------------------- segmentação
def corredor_da_pagina(pagina) -> tuple[float, float]:
    """Corredor medido na página (2025+): a faixa vertical perto do centro
    com menos letras. Linhas de largura total cobrem todos os x por igual e
    não mudam onde fica o mínimo."""
    meio = (DIVISORIA[0] + DIVISORIA[1]) / 2
    xs = range(int(meio) - 30, int(meio) + 31)
    cont = {x: 0 for x in xs}
    for c in pagina.chars:
        if c["text"].strip() and TOPO <= c["top"] < BASE:
            for x in xs:
                if c["x0"] <= x + 0.5 and c["x1"] >= x - 0.5:
                    cont[x] += 1
    minimo = min(cont.values())
    # maior sequência de x com a contagem mínima, a mais próxima do centro
    seqs, atual = [], []
    for x in xs:
        if cont[x] == minimo:
            atual.append(x)
        elif atual:
            seqs.append(atual); atual = []
    if atual:
        seqs.append(atual)
    melhor = max(seqs, key=lambda q: (len(q), -abs((q[0] + q[-1]) / 2 - meio)))
    if len(melhor) < 4:
        return DIVISORIA
    return (melhor[0] - 0.5, melhor[-1] + 0.5)


def eh_moldura(o) -> bool:
    """Moldura da página (2010 2ª aplicação: curva 29-567 x 83-789): passa das margens
    da área de texto dos dois lados e ocupa quase toda a altura. Não separa nem junta
    colunas. Figura grande de largura total (infográfico de 2024 PPL D1 Q39, estruturas
    de 2025 Belém D2 Q105) fica dentro das margens e continua contando."""
    return (o["x0"] < X_ESQ - 2 and o["x1"] > X_DIR + 2
            and o["bottom"] - o["top"] >= 0.9 * (BASE - TOPO))


def _largura_total(zonas) -> float:
    """Altura somada das zonas de largura total (página lida em uma coluna)."""
    return sum(z[3] - z[1] for z in zonas if z[2] - z[0] > 0.7 * (X_DIR - X_ESQ))


def zonas_por_corredor(pagina, corredor=None) -> list[tuple[float, float, float, float]]:
    """Sem linha divisória: tudo o que atravessa o corredor entre as colunas
    (linha de texto ou figura de largura total) marca uma faixa de largura
    total; o resto da página é lido em duas colunas."""
    if corredor is None and CORREDOR_DE_RESERVA:
        # 2009 D1 p. 16 e 25: as colunas estão deslocadas (texto da esquerda até
        # x 305, ou o da direita começando em 299) e invadem o corredor fixo; a
        # página saía inteira em uma coluna, com as linhas das duas misturadas.
        # Se mais da metade da página fica em largura total, tenta o corredor
        # medido nela e fica com ele se a página passar a ter duas colunas.
        fixas = zonas_por_corredor(pagina, DIVISORIA)
        if _largura_total(fixas) > 0.5 * (BASE - TOPO):
            medidas = zonas_por_corredor(pagina, corredor_da_pagina(pagina))
            if _largura_total(medidas) < 0.5 * _largura_total(fixas):
                return medidas
        return fixas
    g0, g1 = corredor or (corredor_da_pagina(pagina) if CORREDOR_ADAPTATIVO else DIVISORIA)
    bloqueios = []
    for c in pagina.chars:
        # folga de 1,5 pt: texto alinhado à direita termina encostado no corredor
        if c["text"].strip() and TOPO <= c["top"] < BASE and g0 + 1.5 < (c["x0"] + c["x1"]) / 2 < g1 - 1.5:
            bloqueios.append((c["top"] - 2, c["bottom"] + 2))
        # letra grande que cruza o meio do corredor sem ter o centro nele
        # (2022 D1 Q32: título "MANUAL DE ORIENTAÇÃO" partido em duas colunas)
        elif c["text"].strip() and TOPO <= c["top"] < BASE and c["x0"] < (g0 + g1) / 2 - 1 < (g0 + g1) / 2 + 1 < c["x1"]:
            bloqueios.append((c["top"] - 2, c["bottom"] + 2))
    for o in pagina.rects + pagina.curves + pagina.images + pagina.lines:
        if eh_moldura(o):
            continue
        # só é largura total se avançar bem nas duas colunas (imagens podem
        # ter a caixa maior que a parte visível)
        if o["x0"] < g0 - 20 and o["x1"] > g1 + 20 and o["bottom"] > TOPO and o["top"] < BASE \
                and o["x1"] < X_DIR + 5:
            bloqueios.append((o["top"] - 2, o["bottom"] + 2))
    bloqueios.sort()
    faixas: list[list[float]] = []
    for t, b in bloqueios:
        if faixas and t - faixas[-1][1] < 25:  # junta linhas da mesma faixa larga
            faixas[-1][1] = max(faixas[-1][1], b)
        else:
            faixas.append([t, b])
    # Questão de largura total: a faixa larga começa no cabeçalho dela, não
    # alguns pontos abaixo (senão o topo do cabeçalho fica na questão anterior).
    topos = [h["top"] for h in cabecalhos(pagina)]
    for f in faixas:
        perto = [t for t in topos if f[0] - 14 <= t < f[0] + 2]
        if perto:
            f[0] = min(perto) - 3
    meio = (g0 + g1) / 2  # cada coluna fica com metade do corredor
    g0 = g1 = meio
    zonas, y = [], TOPO
    for t, b in faixas:
        t, b = max(TOPO, t), min(BASE, b)
        if t - y > 12:
            zonas += [(X_ESQ, y, g0, t), (g1, y, X_DIR, t)]
            inicio = t
        else:
            inicio = y  # sobra estreita acima da faixa larga: pertence a ela
        zonas.append((X_ESQ, inicio, X_DIR, b))
        y = b
    if BASE - y > 12:
        zonas += [(X_ESQ, y, g0, BASE), (g1, y, X_DIR, BASE)]
    return zonas


def zonas_da_pagina(pagina) -> list[tuple[float, float, float, float]]:
    if PAGINA_DIGITAL:
        return [(X_ESQ, TOPO, X_DIR, BASE)]  # 2020 digital: uma questão por página, em uma coluna
    if not COM_LINHA_DIVISORIA:
        return zonas_por_corredor(pagina)
    """Retângulos (x0, topo, x1, base) em ordem de leitura. Onde há a linha
    divisória vertical, a faixa é lida como duas colunas; fora dela, largura
    total."""
    candidatas = [
        (l["top"], l["bottom"]) for l in pagina.lines
        if DIVISORIA[0] < l["x0"] < DIVISORIA[1] and abs(l["x1"] - l["x0"]) < 1
        and l["bottom"] - l["top"] > 20
    ]

    def atravessa(t: float, b: float) -> bool:
        # Uma divisória de colunas não é cruzada por nada; uma linha vertical
        # de gráfico ou tabela é (ex.: 2023 D2 CD7, página 17).
        objs = pagina.chars + [l for l in pagina.lines if l["bottom"] - l["top"] < 1.5]
        # Linha que ocupa quase a página toda é a divisória mesmo; desenhos
        # vetoriais podem ter partes escondidas (recortadas) que "cruzam" a
        # linha sem aparecer (2020 D2 CD7, página 27). Aí só texto conta.
        if b - t < 0.8 * (BASE - TOPO):
            objs += [o for o in pagina.rects + pagina.curves if not eh_moldura(o)]
        # A faixa decorativa do cabeçalho "Questão N" pode encostar na ponta
        # da divisória (2020 D2 CD7, página 27): só conta o que cruza o meio.
        return any(o["x0"] < DIVISORIA[0] - 1 and o["x1"] > DIVISORIA[1] + 1
                   and o["bottom"] > t + 10 and o["top"] < b - 10 for o in objs)

    trechos = sorted((t, b) for t, b in candidatas if not atravessa(t, b))
    if not trechos:
        if CORREDOR_SEM_LINHA and not candidatas:
            # Só se houver um trecho alto em 2 colunas (D2 p. 12: a página toda). Página de
            # 1 coluna com tabela ou alternativas curtas tem o meio vazio em trechos baixos
            # (D1 p. 17): essa continua inteira.
            zonas = zonas_por_corredor(pagina)
            if any(z[2] - z[0] < 0.7 * (X_DIR - X_ESQ) and z[3] - z[1] >= 0.4 * (BASE - TOPO) for z in zonas):
                return zonas
        return [(X_ESQ, TOPO, X_DIR, BASE)]
    y0, y1 = min(t for t, _ in trechos), max(b for _, b in trechos)
    # A divisória termina alguns pontos antes da última linha de texto
    # (em 2023: divisória até 730, texto até 733). Se ela vai até perto
    # da margem, a coluna vai até a margem.
    if y0 - TOPO < 20:
        y0 = TOPO
    if BASE - y1 < 20:
        y1 = BASE
    zonas = []
    if y0 - TOPO > 12:
        zonas.append((X_ESQ, TOPO, X_DIR, y0))
    zonas.append((X_ESQ, max(TOPO, y0), DIVISORIA[0], min(BASE, y1)))
    zonas.append((DIVISORIA[1], max(TOPO, y0), X_DIR, min(BASE, y1)))
    if BASE - y1 > 12:
        zonas.append((X_ESQ, y1, X_DIR, BASE))
    return zonas


def _cabecalhos_por_caracteres(pagina) -> list[dict]:
    """"QUESTÃO N" com letras espaçadas (2026: "Q U ES T Ã O 09"): junta os
    caracteres em negrito de cada linha, ignorando os espaços."""
    cs = sorted((c for c in pagina.chars if c["text"].strip() and "bold" in c["fontname"].lower()),
                key=lambda c: (round(c["top"]), c["x0"]))
    linhas: list[list] = []
    for c in cs:
        if linhas and abs(linhas[-1][0]["top"] - c["top"]) < 2:
            linhas[-1].append(c)
        else:
            linhas.append([c])
    achados = []
    for ln in linhas:
        ln.sort(key=lambda c: c["x0"])
        texto = "".join(c["text"] for c in ln)
        for m in re.finditer(r"QUEST[ÃAã]O(\d{2,3})", texto, re.I):
            c0 = ln[m.start()]
            achados.append({"numero": int(m.group(1)), "x0": c0["x0"], "top": c0["top"],
                            "bottom": max(c["bottom"] for c in ln[m.start():m.end()])})
    return achados


def cabecalhos(pagina) -> list[dict]:
    palavras = pagina.extract_words(extra_attrs=["fontname"])
    achados = []
    for i, w in enumerate(palavras[:-1]):
        prox = palavras[i + 1]
        # 2025: a fonte codifica o "Ã" como "ã" ("QUESTãO")
        if w["text"].upper() == "QUESTÃO" and "bold" in w["fontname"].lower() and prox["text"].isdigit():
            achados.append({"numero": int(prox["text"]), "x0": w["x0"], "top": w["top"],
                            "bottom": w["bottom"]})
    vistos = {h["numero"] for h in achados}
    achados += [h for h in _cabecalhos_por_caracteres(pagina) if h["numero"] not in vistos]
    return sorted(achados, key=lambda h: (h["top"], h["x0"]))


RE_TITULO_AREA = re.compile(
    r"^\s*(LINGUAGENS|CIÊNCIAS|MATEMÁTICA)[^\n]*(\n[^\n]*)?Questões de \d+ a \d+[^\n]*\s*$", re.S)


def e_titulo_de_area(texto: str) -> bool:
    """Pedaço que contém só o título de área ("MATEMÁTICA ... Questões de
    136 a 180"), que não pertence a nenhuma questão."""
    t = re.sub(r"\s+", " ", texto).strip()
    return bool(re.fullmatch(r"(LINGUAGENS|CIÊNCIAS|MATEMÁTICA).{0,80}Questões de \d+ a \d+.{0,40}", t))


def e_pagina_de_redacao(pagina) -> bool:
    """Páginas da proposta de redação (no meio do caderno do 1º dia): não
    pertencem a nenhuma questão objetiva."""
    texto = (pagina.extract_text() or "").upper()
    titulo = "INSTRUÇÕES PARA A REDAÇÃO" in texto or "PROPOSTA DE REDAÇÃO" in texto
    return titulo and not cabecalhos(pagina)


def _titulos_por_linhas(pagina) -> list[dict]:
    """Títulos com letras espaçadas (2026: "Q uestõ es de 136 a 180")."""
    achados = []
    linhas = pagina.extract_text_lines(return_chars=True)
    for i, ln in enumerate(linhas):
        sem = ln["text"].replace(" ", "")
        m = re.match(r"Textoparaas?Questões?de(\d+)a(\d+)", sem)
        if m:
            achados.append({"x0": ln["x0"], "top": ln["top"], "texto_base": (int(m.group(1)), int(m.group(2)))})
            continue
        # 2009-2011: "Texto para as questões 112 e 113." / "Textos para as questões 107 e 108",
        # em qualquer ponto da linha (a linha extraída junta as duas colunas)
        m = re.search(r"Textos?paraas?questões(?:de)?(\d+)(?:e|a)(\d+)", sem)
        if m:
            letras = [c for c in ln["chars"] if c["text"].strip()]
            c0 = letras[m.start()] if m.start() < len(letras) else ln
            achados.append({"x0": c0["x0"], "top": c0["top"], "texto_base": (int(m.group(1)), int(m.group(2)))})
            continue
        # 2010 regular D1: "Figura para as questões 5 e 6" (só nos perfis de 2010, para não mexer nos outros anos)
        m = re.search(r"(?:Figura|Gráfico|Quadro)paraas?questões(\d+)e(\d+)", sem) if FUNDO_2010 else None
        if m:
            letras = [c for c in ln["chars"] if c["text"].strip()]
            c0 = letras[m.start()] if m.start() < len(letras) else ln
            achados.append({"x0": c0["x0"], "top": c0["top"], "texto_base": (int(m.group(1)), int(m.group(2)))})
            continue
        if re.match(r"Questõesde\d+a\d+", sem):
            topo = ln["top"]
            for ac in linhas[max(0, i - 2):i]:  # nome da área logo acima
                if ln["top"] - ac["top"] < 25 and re.match(r"(LINGUAGENS|CIÊNCIAS|MATEMÁTICA)", ac["text"], re.I):
                    topo = ac["top"]
            achados.append({"x0": ln["x0"], "top": topo})
    ip = getattr(pagina, "page_number", 0) - 1
    achados += [dict(ti) for ti in TITULOS_CONFERIDOS.get(ip, [])]
    return achados


def titulos_de_secao(pagina) -> list[dict]:
    """Títulos como "Questões de 01 a 05 (opção espanhol)" ou "MATEMÁTICA E
    SUAS TECNOLOGIAS / Questões de 136 a 180". Encerram a questão anterior."""
    palavras = pagina.extract_words(extra_attrs=["fontname"])
    achados = []
    for i, w in enumerate(palavras[:-2]):
        if w["text"] == "Questões" and palavras[i + 1]["text"] == "de" and palavras[i + 2]["text"].isdigit():
            topo = w["top"]
            # 2025+: "Texto para as Questões de 06 a 10." abre um texto-base
            ant = [p["text"] for p in palavras[max(0, i - 3):i] if abs(p["top"] - w["top"]) < 3]
            if len(ant) == 3 and ant[0] == "Texto" and ant[1] == "para":
                fim = palavras[i + 4]["text"] if i + 4 < len(palavras) else palavras[i + 2]["text"]
                achados.append({"x0": palavras[i - 3]["x0"], "top": topo,
                                "texto_base": (int(palavras[i + 2]["text"]), int(re.sub(r"\D", "", fim) or 0))})
                continue
            # inclui o nome da área em maiúsculas logo acima, se houver
            acima = [p for p in palavras if w["top"] - 30 <= p["top"] < w["top"] - 2
                     and p["text"].isupper() and len(p["text"]) > 2
                     and abs(p["x0"] - w["x0"]) < 260 and "bold" in p["fontname"].lower()]
            if acima:
                topo = min(p["top"] for p in acima)
                # nome da área em mais de uma linha (2016/2019: "CIÊNCIAS DA
                # NATUREZA E SUAS" / "TECNOLOGIAS"): sobe linha a linha
                while True:
                    mais = [p for p in palavras if topo - 22 <= p["top"] < topo - 2
                            and p["text"].isupper() and len(p["text"]) > 2 and not p["text"].startswith("QUEST")
                            and abs(p["x0"] - w["x0"]) < 200 and "bold" in p["fontname"].lower()]
                    if not mais:
                        break
                    topo = min(p["top"] for p in mais)
            achados.append({"x0": w["x0"], "top": topo})
    por_linha = _titulos_por_linhas(pagina)
    for t in por_linha:
        igual = [a for a in achados if abs(a["top"] - t["top"]) < 20 and abs(a["x0"] - t["x0"]) < 60]
        if not igual:
            achados.append(t)
        elif t["top"] < igual[0]["top"]:  # o nome da área acima (em qualquer caixa) começa o título
            igual[0]["top"] = t["top"]
    return achados


def pedaco_vazio(pagina, caixa) -> bool:
    x0, t, x1, b = caixa
    dentro = lambda o: o["x1"] > x0 and o["x0"] < x1 and o["bottom"] > t and o["top"] < b
    tem_texto = any(dentro(c) and c["text"].strip() for c in pagina.chars)
    tem_figura = any(dentro(o) for o in pagina.images + pagina.curves + pagina.rects
                     if (o["x1"] - o["x0"]) > 3 or (o["bottom"] - o["top"]) > 3)
    return not tem_texto and not tem_figura


TEXTOS_BASE: list[dict] = []  # preenchido por segmentar (2025+ e 2009-2011)


def id_texto_base(ano, aplicacao, dia, caderno, t) -> str:
    """Id do texto-base; o de língua estrangeira leva a língua (há um por versão)."""
    lingua = f"-{t['lingua']}" if t.get("lingua") else ""
    return f"{ano}-{aplicacao}-D{dia}-CD{caderno}-T{t['texto_base'][0]:02d}{lingua}"


def segmentar(pdf) -> list[dict]:
    """Retorna as questões em ordem de leitura, cada uma com seus pedaços
    (página, retângulo) e a posição dos seus cabeçalhos. Textos-base
    ("Texto para as Questões de 06 a 10") ficam em TEXTOS_BASE."""
    TEXTOS_BASE.clear()
    questoes: list[dict] = []
    atual = None
    for ip, pagina in enumerate(pdf.pages):
        if e_pagina_de_redacao(pagina):
            atual = None  # a questão anterior termina antes da redação
            continue
        heads = cabecalhos(pagina)
        titulos = titulos_de_secao(pagina)
        if not heads and atual is None and not any(t.get("texto_base") for t in titulos):
            continue  # capa / instruções
        zonas = zonas_da_pagina(pagina)

        def zona_de(item) -> int | None:
            """Cada cabeçalho/título vai para UMA zona: a primeira em que cabe
            inteiro; se nenhuma, a primeira que contém o seu topo."""
            cands = [i for i, (x0, t, x1, b) in enumerate(zonas)
                     if x0 - 8 <= item["x0"] <= x1 and t - 3 <= item["top"] < b]
            inteiras = [i for i in cands if item["top"] < zonas[i][3] - 6]
            return (inteiras or cands or [None])[0]

        por_zona: dict[int, list] = {}
        for h in heads:
            por_zona.setdefault(zona_de(h), []).append((h["top"], "questao", h))
        for ti in titulos:
            por_zona.setdefault(zona_de(ti), []).append((ti["top"], "titulo", ti))
        for iz, (x0, t, x1, b) in enumerate(zonas):
            eventos = sorted(por_zona.get(iz, []), key=lambda e: e[0])
            cortes = [t] + [e[0] for e in eventos] + [b]
            for k in range(len(cortes) - 1):
                if k > 0:
                    _, tipo, h = eventos[k - 1]
                    if tipo == "titulo" and h.get("texto_base"):
                        # texto-base: tudo até a próxima questão é dele
                        a, z = h["texto_base"]
                        # o título funciona como cabeçalho (a faixa colorida dele é decoração)
                        cab = {"numero": f"T{a}-{z}", "x0": h["x0"], "top": h["top"] - 5, "bottom": h["top"] + 12}
                        # "apos": índice da questão seguinte (dá a língua do texto, 2009-2011)
                        atual = {"numero": f"T{a}-{z}", "texto_base": (a, z), "pedacos": [], "cabecalhos": [(ip, cab)],
                                 "apos": len(questoes)}
                        TEXTOS_BASE.append(atual)
                    elif tipo == "titulo":
                        atual = None  # título de seção: o que vem até a próxima questão não é de ninguém
                        continue
                    else:
                        atual = {"numero": h["numero"], "pedacos": [], "cabecalhos": []}
                        atual["cabecalhos"].append((ip, h))
                        questoes.append(atual)
                if atual is not None and cortes[k + 1] - cortes[k] > 4:
                    caixa = (x0, cortes[k], x1, cortes[k + 1])
                    if k == 0 and "texto_base" not in atual and e_titulo_de_area(pagina.crop(caixa).extract_text() or ""):
                        continue
                    if k == 0 and pedaco_vazio(pagina, caixa):
                        continue  # sobra sem conteúdo antes de um título ou no topo da coluna
                    # margem só antes de um cabeçalho/título (fim de zona não tem)
                    antes_de_cabecalho = k + 1 < len(cortes) - 1
                    fim = cortes[k + 1] - (MARGEM if antes_de_cabecalho or b >= BASE else 0)
                    atual["pedacos"].append((ip, (x0, cortes[k] - MARGEM if k else cortes[k], x1, fim)))
        if not heads and atual is not None and ip == len(pdf.pages) - 1:
            break
    # Descarta pedaços finais em páginas sem nenhum cabeçalho depois da última
    # questão (folha de rascunho etc.).
    ultima_pag = max(ip for q in questoes for ip, _ in q["cabecalhos"])
    # (2020 digital: não há rascunho, e a última questão pode seguir na página seguinte, D2 Q180)
    if questoes and not PAGINA_DIGITAL:
        questoes[-1]["pedacos"] = [(ip, r) for ip, r in questoes[-1]["pedacos"] if ip <= ultima_pag]
    if PAGINA_DIGITAL:
        incluir_figuras_da_borda(pdf, questoes)
    # Texto-base na parte de língua estrangeira (2010 regular D2: "Texto para as questões
    # 92 e 93" só na versão em espanhol): tem a língua da questão que vem depois dele. Número
    # que aparece duas vezes = questão de língua (1ª vez inglês, 2ª espanhol, como em processar).
    numeros = [q["numero"] for q in questoes]
    for tb in TEXTOS_BASE:
        i = tb.get("apos", len(questoes))
        n = numeros[i] if i < len(numeros) else None
        tb["lingua"] = (("ingles" if numeros.index(n) == i else "espanhol")
                        if n is not None and numeros.count(n) > 1 else None)
    return questoes


# -------------------------------------------------------- detecção de visuais
def _intersecta(obj, r) -> bool:
    x0, t, x1, b = r
    return obj["x1"] > x0 and obj["x0"] < x1 and obj["bottom"] > t and obj["top"] < b


def _fracao_dentro(obj, r) -> float:
    """Fração da área do objeto que fica dentro do retângulo. Imagens podem
    ter a caixa maior que a parte visível (máscara de recorte); só contam
    para a questão que contém a maior parte delas."""
    x0, t, x1, b = r
    w = max(0.0, min(obj["x1"], x1) - max(obj["x0"], x0))
    h = max(0.0, min(obj["bottom"], b) - max(obj["top"], t))
    area = max(1e-6, (obj["x1"] - obj["x0"]) * (obj["bottom"] - obj["top"]))
    return w * h / area


def faixa_de_titulo(o, chars) -> bool:
    """Decoração de 2025+: faixa colorida baixa atrás de um título de seção
    ("Texto para as Questões de 06 a 10", "LINGUAGENS... Questões de 01 a 05"),
    ou marca pequena encostada na margem."""
    w, h = o["x1"] - o["x0"], o["bottom"] - o["top"]
    if w < 12 and h < 12 and (o["x0"] < X_ESQ or o["x1"] > X_DIR):
        return True
    if h > 36 or w < 150:
        return False
    dentro = "".join(c["text"] for c in chars if o["x0"] <= (c["x0"] + c["x1"]) / 2 <= o["x1"]
                     and o["top"] <= (c["top"] + c["bottom"]) / 2 <= o["bottom"])
    return bool(re.search(r"Questões\s*de\s*\d+|Textopara|QUESTÃO", dentro.replace(" ", ""), re.I))


def faixas_de_cabecalho(pdf, q: dict) -> list[tuple]:
    """Faixas de altura onde ficam os cabeçalhos "QUESTÃO N" (decoração).
    (página, topo, base) para o cabeçalho da própria questão; (página, topo,
    base, x0, x1) para os das outras questões nas mesmas páginas, que só valem
    na coluna deles. Em 2009 a caixa do "Questão n" começa 2,5-3,6 pt acima do
    texto e a borda de cima cai no fim da questão anterior."""
    # 2009: com folga de 3 pt, a caixa de 54 questões ficava fora e virava a 1ª figura
    faixas = [(ip, h["top"] - FOLGA_CABECALHO, h["bottom"] + 8) for ip, h in q["cabecalhos"]]
    meia = (X_DIR - X_ESQ) / 2
    for ip in sorted({ip for ip, _ in q["pedacos"]}):
        faixas += [(ip, h["top"] - 5, h["bottom"] + 8, h["x0"] - 5, h["x0"] + meia)
                   for h in cabecalhos(pdf.pages[ip]) if h["numero"] != q["numero"]]
    return faixas


def na_faixa(f, ip: int, o, base_folga: float = 2) -> bool:
    """O objeto o (da página ip) está inteiro dentro da faixa de cabeçalho f."""
    return (f[0] == ip and f[1] <= o["top"] and o["bottom"] <= f[2] + base_folga
            and (len(f) == 3 or f[3] <= (o["x0"] + o["x1"]) / 2 <= f[4]))


_SEPARADORES: dict = {}


def separadores(pg) -> set:
    """ids dos traços do separador de fim de questão de 2013-2014: exatamente
    3 traços horizontais curtos (30-60 pt), iguais e empilhados (a ~2,7 pt um
    do outro), com uma linha longa (> 150 pt) na altura do traço do meio que
    termina onde eles começam. Não são fórmula nem figura. (Só os 3 traços
    empilhados também aparecem em figuras: fios de um ímã em 2014 regular D1,
    linhas de tabela em 2022 D1; por isso a exigência da linha longa.)"""
    if id(pg) not in _SEPARADORES:
        horiz = [o for o in pg.lines + pg.rects if o["bottom"] - o["top"] < 1]
        curtos = [o for o in horiz if 30 < o["x1"] - o["x0"] < 60]
        longos = [o for o in horiz if o["x1"] - o["x0"] > 150]
        ids = set()
        for a in curtos:
            irmaos = [b for b in curtos if b is not a and abs(b["x0"] - a["x0"]) < 1 and abs(b["x1"] - a["x1"]) < 1
                      and 0 < abs(b["top"] - a["top"]) < 6.5]
            if len(irmaos) != 2 or not (irmaos[0]["top"] < a["top"] < irmaos[1]["top"]
                                        or irmaos[1]["top"] < a["top"] < irmaos[0]["top"]):
                continue  # a é o traço do meio de um trio
            if any(abs(l["top"] - a["top"]) < 1 and a["x0"] - 5 <= l["x1"] <= a["x1"] for l in longos):
                ids |= {id(a)} | {id(b) for b in irmaos}
        _SEPARADORES[id(pg)] = ids
    return _SEPARADORES[id(pg)]


def elementos_visuais(pdf, q: dict) -> list[str]:
    tipos: set[str] = set()
    faixas_cab = faixas_de_cabecalho(pdf, q)
    for ip, r in q["pedacos"]:
        pg = pdf.pages[ip]
        if any(_fracao_dentro(im, r) >= 0.3 for im in pg.images):
            tipos.add("imagem")

        texto_pedaco = [c for c in pg.chars if _intersecta(c, r) and c["text"].strip()]

        def decorativo(o):
            vertical_divisoria = DIVISORIA[0] < o["x0"] < DIVISORIA[1] and o["x1"] - o["x0"] < 1
            # própria: só o topo na faixa (como antes); outras: objeto inteiro na coluna
            no_cabecalho = any(f[0] == ip and f[1] <= o["top"] <= f[2] if len(f) == 3 else na_faixa(f, ip, o)
                               for f in faixas_cab)
            # Traço que encerra a questão: horizontal, longo, sem texto abaixo.
            horizontal_longo = (o["bottom"] - o["top"] < 1.5
                                and o["x1"] - o["x0"] >= 0.7 * (r[2] - r[0]))
            fecho = horizontal_longo and not any(c["top"] > o["bottom"] for c in texto_pedaco)
            fora_da_area = (not X_ESQ <= (o["x0"] + o["x1"]) / 2 <= X_DIR
                            or not TOPO <= (o["top"] + o["bottom"]) / 2 <= BASE)
            return (vertical_divisoria or no_cabecalho or fecho or fora_da_area or faixa_de_titulo(o, pg.chars)
                    or id(o) in separadores(pg))

        vetores = [o for o in pg.lines + pg.rects + pg.curves if _intersecta(o, r) and not decorativo(o)]
        if vetores:
            curvas = [o for o in vetores if o.get("object_type") == "curve"]
            horiz = [o for o in vetores if abs(o["bottom"] - o["top"]) < 1.5]
            vert = [o for o in vetores if abs(o["x1"] - o["x0"]) < 1.5]
            if not curvas and len(horiz) >= 3 and len(vert) >= 2:
                tipos.add("tabela")
            elif all(o["x1"] - o["x0"] < 60 and o["bottom"] - o["top"] < 15 for o in vetores):
                tipos.add("formula")  # traços de fração, sinal de raiz
            else:
                tipos.add("figura/gráfico")

        chars = [c for c in pg.chars if _intersecta(c, r)
                 and not fonte_de_alternativa(c["fontname"])]
        if not chars:
            continue
        if any(c["text"] in SIMBOLOS_FORMULA for c in chars) or any(
                any(f in c["fontname"].lower() for f in FONTES_FORMULA) for c in chars):
            tipos.add("formula")
        tamanho_texto = statistics.median(c["size"] for c in chars)
        grandes = [c for c in chars if c["size"] >= tamanho_texto * 0.95]
        for c in chars:
            # índice/expoente: caractere menor, colado a um caractere de
            # tamanho normal e com linha de base deslocada.
            if c["size"] < tamanho_texto * 0.85 and c["text"].strip() and c["text"] not in ",.;:":
                for g in grandes:
                    if abs(g["x1"] - c["x0"]) < 1.5 and abs(g["bottom"] - c["bottom"]) > 1.2 \
                            and abs(g["top"] - c["top"]) < g["size"]:
                        tipos.add("formula")
                        break
            if "formula" in tipos:
                break
    return sorted(tipos)


def verificar_cobertura(pdf, questoes: list[dict]) -> list[str]:
    """Cada caractere do conteúdo (entre a primeira e a última questão) deve
    cair em exatamente um recorte. Detecta cortes e sobreposições."""
    pedacos: dict[int, list] = {}  # página -> [(número da questão, retângulo)]
    for q in questoes:
        for ip, r in q["pedacos"]:
            pedacos.setdefault(ip, []).append((q["numero"], r))
    if not pedacos:
        return ["nenhuma questão encontrada"]
    problemas = []
    primeira = min(ip for q in questoes for ip, _ in q["cabecalhos"])
    for ip in range(primeira, max(pedacos) + 1):
        if e_pagina_de_redacao(pdf.pages[ip]):
            continue
        fora, duplo = [], []
        for c in pdf.pages[ip].chars:
            if not c["text"].strip() or c["top"] < TOPO or c["bottom"] > BASE + 2 \
                    or not X_ESQ <= (c["x0"] + c["x1"]) / 2 <= X_DIR:
                continue
            donos = {n for n, r in pedacos.get(ip, []) if _intersecta(c, r)
                     and r[0] <= (c["x0"] + c["x1"]) / 2 <= r[2]
                     and r[1] <= (c["top"] + c["bottom"]) / 2 <= r[3]}
            if not donos:
                fora.append(c)
            elif len(donos) > 1:
                duplo.append(c)
        if ip == primeira:  # título da área antes da 1ª questão
            fora = [c for c in fora if c["top"] > min(h["top"] for q in questoes
                                                       for i, h in q["cabecalhos"] if i == ip)]
        texto_fora = re.sub(r"\s+", " ", "".join(c["text"] for c in fora))
        if fora and re.fullmatch(r"[A-ZÀ-Ýa-zà-ý ,]*Questões ?de ?\d+ ?a ?\d+.{0,40}",
                                 texto_fora.replace("Questõesde", "Questões de"), re.I):
            fora = []  # só o título de área
        if fora:
            amostra = "".join(c["text"] for c in fora[:40])
            problemas.append(f"página {ip + 1}: {len(fora)} caracteres fora de qualquer questão: {amostra!r}")
        if duplo:
            problemas.append(f"página {ip + 1}: {len(duplo)} caracteres em duas questões")
        # Figuras e desenhos não podem ser cortados pela borda de um recorte.
        pg = pdf.pages[ip]
        for o in pg.images + pg.curves + pg.rects:
            if o["top"] < TOPO or o["bottom"] > BASE or not X_ESQ <= (o["x0"] + o["x1"]) / 2 <= X_DIR \
                    or faixa_de_titulo(o, pg.chars):
                continue  # fora da área útil (decoração das bordas da página)
            donos = {n for n, r in pedacos.get(ip, []) if _fracao_dentro(o, r) > 0.02}
            if len(donos) == 1 and sum(_fracao_dentro(o, r) for _, r in pedacos.get(ip, [])) > 0.98:
                continue  # dividido entre pedaços da MESMA questão: não há corte
            fracoes = [_fracao_dentro(o, r) for _, r in pedacos.get(ip, [])]
            maior = max(fracoes, default=0)
            if o["object_type"] == "image":
                cortado = maior < 0.7  # tolera máscara de recorte
            else:
                cortado = 0.02 < maior < 0.98
            if cortado:
                problemas.append(f"página {ip + 1}: {o['object_type']} em "
                                 f"({o['x0']:.0f},{o['top']:.0f})-({o['x1']:.0f},{o['bottom']:.0f}) "
                                 f"cortado entre recortes (maior parte: {maior:.0%})")
                break
    return problemas


# ------------------------------------------------------------------- texto
def texto_da_questao(pdf, q: dict) -> tuple[str, dict[str, str]]:
    # Cada linha vira (texto, letra do marcador ou None). O marcador da
    # alternativa é reconhecido pela fonte (BundesbahnPi), não pelo texto:
    # em 2023 a letra vem duplicada ("AA"), em 2024 vem simples ("A").
    marcar_sublinhados_da_questao(pdf, q)
    linhas = []
    for ip, r in q["pedacos"]:
        for ln in pdf.pages[ip].crop(r).extract_text_lines(return_chars=True, strip=True):
            chars = [c for c in ln["chars"] if c["text"].strip()]
            n = 0
            while n < len(chars) and fonte_de_alternativa(chars[n]["fontname"]):
                n += 1
            letra = chars[0]["text"].upper() if n and chars[0]["text"].upper() in "ABCDE" else None
            texto = _com_sublinhado(ln)
            if letra:
                texto = texto.replace(" ", "", 0)
                texto = texto[n:] if texto[:n].replace(" ", "").upper() == letra * n else texto[1:]
            linhas.append((texto.strip(), letra))
    # remove o cabeçalho "QUESTÃO N"
    linhas = [(t, l) for t, l in linhas if not re.fullmatch(r"QUESTÃO\d+", t.replace(" ", ""), re.I)]
    # cabeçalho da própria questão colado no começo da 1ª linha de texto
    # (2014 3ª aplicação D2: "QUESTÃO 99 Nessa introdução...")
    # (2012 PPL D2: "QUESTÃO 96 .", com espaço antes do ponto)
    proprio = re.compile(rf"^\s*QUESTÃO\s*0*{q['numero']}(?!\d)\s*\.?\s*", re.I)
    linhas = [(proprio.sub("", t), l) for t, l in linhas]
    linhas = [(t, l) for t, l in linhas if t or l]
    corpo, alternativas, atual = [], {}, None
    for l, letra in linhas:
        if letra and (atual is None and letra == "A" or atual and ord(letra) == ord(atual) + 1):
            atual = letra
            alternativas[atual] = l
        elif atual:
            alternativas[atual] = (alternativas[atual] + " " + l.strip()).strip()
        else:
            corpo.append(l)
    enunciado = "\n".join(corpo).strip()
    enunciado = re.sub(r"\n?(CIÊNCIAS DA NATUREZA|MATEMÁTICA|LINGUAGENS|CIÊNCIAS HUMANAS)[^\n]*Questões de \d+ a \d+\s*$",
                       "", enunciado)
    enunciado = fontes_cff.desfaz_ligaduras(enunciado)
    alternativas = {k: fontes_cff.desfaz_ligaduras(v) for k, v in alternativas.items()}
    return enunciado, alternativas


def _juntar_pedacos(pedacos: list) -> list:
    # Pedaços seguidos da mesma página que, juntos, cobrem exatamente um
    # retângulo (ex.: alternativas em desenho lado a lado, A-C à esquerda e
    # D-E à direita) viram um recorte só. Empilhá-los um embaixo do outro
    # desalinhava a imagem "como está na prova" (2025 Q138, 2026 Q180).
    saida, i = [], 0
    while i < len(pedacos):
        ip = pedacos[i][0]
        j = i
        while j + 1 < len(pedacos) and pedacos[j + 1][0] == ip:
            j += 1
        grupo = [r for _, r in pedacos[i:j + 1]]
        caixa = (min(r[0] for r in grupo), min(r[1] for r in grupo),
                 max(r[2] for r in grupo), max(r[3] for r in grupo))
        area = sum((r[2] - r[0]) * (r[3] - r[1]) for r in grupo)
        # O corredor entre dois pedaços lado a lado (mesmo topo e base) não
        # pertence a nenhum deles, mas faz parte do retângulo: conta como
        # coberto. Sem isso, uma figura cortada pelo corredor (2016 D1 Q86)
        # tinha a metade direita empilhada embaixo da esquerda, e as setas
        # apareciam fora do lugar.
        area += sum((b[0] - a[2]) * (a[3] - a[1]) for a in grupo for b in grupo
                    if abs(a[1] - b[1]) < 1 and abs(a[3] - b[3]) < 1 and 0 < b[0] - a[2] < 20)
        area_caixa = (caixa[2] - caixa[0]) * (caixa[3] - caixa[1])
        # faixas finas (< 25 pt) lado a lado são sobras do topo da página
        # seguinte, não alternativas: nelas o empilhamento antigo continua
        lado_a_lado = any(abs(a[1] - b[1]) < 1 and abs(a[3] - b[3]) < 1 and a[0] != b[0]
                          and a[3] - a[1] >= 25 for a in grupo for b in grupo)
        if len(grupo) > 1 and lado_a_lado and abs(area - area_caixa) < 1:
            saida.append((ip, caixa))
        else:
            saida += pedacos[i:j + 1]
        i = j + 1
    return saida


# Cadernos "PV" com a resposta certa marcada (achado pela correção em 22/12/2026; varridos 2009-2026):
# (ano, aplicação, dia, caderno) -> como a marca vem no PDF.
#   "traco_verde": círculo desenhado em volta da letra certa, com traço desta cor (2010 2ª aplicação);
#   "anotacao":    círculo como anotação do PDF ("Circle", com um "Popup"), por cima da página (2013).
GABARITO_MARCADO = {
    (2010, "reaplicacao", 1, 1): "traco_verde",
    (2010, "reaplicacao", 2, 7): "traco_verde",
    (2013, "regular", 1, 1): "anotacao",
}
COR_MARCA_GABARITO = (0.25098, 0.66667, 0.33333)  # verde do círculo de 2010 (RGB de 0 a 1)


def sem_gabarito(prova: Path, ano: int, aplicacao: str, dia: int, caderno: int) -> Path:
    """Cópia do PDF sem o círculo que marca a resposta certa, só para DESENHAR as imagens (o texto
    continua vindo do original). Grava ao lado do original no cache e devolve o caminho; caderno sem
    marca devolve o próprio original.
    - "traco_verde": o círculo é um caminho só com traço, nesta cor; o comando que pinta o traço
      ("S" ou "s") vira "n" (termina o caminho sem pintar). Nada mais da página muda.
    - "anotacao": tira da página as anotações "Circle" e "Popup" (não fazem parte da prova impressa)."""
    tipo = GABARITO_MARCADO.get((ano, aplicacao, dia, caderno))
    if tipo is None:
        return prova
    copia = prova.with_name(prova.stem + "_sem_gabarito.pdf")
    if copia.exists():
        return copia
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import ArrayObject, ContentStream, NameObject

    escritor = PdfWriter(clone_from=PdfReader(str(prova)))
    for pg in escritor.pages:
        if tipo == "anotacao" and "/Annots" in pg:
            ficam = [a for a in pg["/Annots"] if a.get_object().get("/Subtype") not in ("/Circle", "/Popup")]
            pg[NameObject("/Annots")] = ArrayObject(ficam)
        if tipo == "traco_verde":
            conteudo = ContentStream(pg.get_contents(), escritor)
            pilha, cor, mudou = [], None, False   # cor do traço atual; q/Q guardam e devolvem a cor
            for i, (args, op) in enumerate(conteudo.operations):
                if op == b"q":
                    pilha.append(cor)
                elif op == b"Q":
                    cor = pilha.pop() if pilha else None
                elif op in (b"SCN", b"SC", b"RG"):
                    cor = tuple(float(a) for a in args if hasattr(a, "__float__"))
                elif (op in (b"S", b"s") and cor and len(cor) == 3
                      and all(abs(a - b) < 0.002 for a, b in zip(cor, COR_MARCA_GABARITO))):
                    conteudo.operations[i] = ([], b"n")
                    mudou = True
            if mudou:
                pg.replace_contents(conteudo)
    escritor.write(str(copia))
    return copia


def salvar_imagem(pdf, q: dict, destino: Path) -> None:
    partes = [pdf.pages[ip].crop(r).to_image(resolution=RESOLUCAO).original.convert("RGB")
              for ip, r in _juntar_pedacos(q["pedacos"])]
    largura = max(p.width for p in partes)
    altura = sum(p.height for p in partes)
    final = Image.new("RGB", (largura, altura), "white")
    y = 0
    for p in partes:
        final.paste(p, (0, y))
        y += p.height
    destino.parent.mkdir(parents=True, exist_ok=True)
    final.save(destino, optimize=True)


# -------------------------------------------------------------------- main
def processar(ano: int, dia: int, caderno: int, aplicacao: str = "regular") -> Path:
    ctx = contexto_ssl()
    rotulo_aplicacao = APLICACOES[aplicacao][1]
    nome_prova, nome_gab = arquivos(ano, aplicacao, dia, caderno)
    chave = f"{aplicacao}_D{dia}_CD{caderno}"
    url_prova, url_gab = urls(ano, aplicacao, dia, caderno)
    # no cache, o arquivo fica com o nome padrão (o resto do pipeline procura por ele)
    if urls_espanhol(ano, aplicacao, dia, caderno):
        prova, gab = juntar_versoes_digitais(ano, aplicacao, dia, caderno, ctx)  # 2020 digital, 1º dia
    else:
        prova = baixar(url_prova, CACHE / str(ano) / nome_prova, ctx)
        gab = ler_gabarito(baixar(url_gab, CACHE / str(ano) / nome_gab, ctx)) if url_gab else None

    fontes_cff.CORRIGIR_CAIXA = ano <= 2019  # ToUnicode com caixa trocada (2019)
    bruto = pdfplumber.open(str(prova))
    # o pdfplumber desenha as imagens a partir deste arquivo (cópia sem o gabarito marcado; texto: original)
    bruto.path = sem_gabarito(prova, ano, aplicacao, dia, caderno)
    perfil = configurar_geometria(bruto, ano, aplicacao)
    pdf = Documento(bruto)
    capa = (pdf.pages[0].extract_text() or "").upper()
    cor = next((c for c in ("AZUL", "AMARELO", "BRANCO", "ROSA", "CINZA", "VERDE", "LARANJA")
                if c in capa), "?").capitalize()
    if gab is None:
        # 2009-2011: gabarito pelo ITENS_PROVA, escolhendo a prova pela cor da capa.
        # A cor tem de vir logo depois de "CADERNO n": a capa da 2ª aplicação de
        # 2010 cita "azul" nas instruções mesmo no caderno amarelo. O número pode
        # faltar (2009 D2: "Caderno AZUL").
        m = re.search(r"CADERNO\s*\d*\s*[-–:]?\s*(AZUL|AMARELO|BRANCO|ROSA|CINZA|VERDE|LARANJA)",
                      " ".join(capa.split()))
        if not m:
            sys.exit("Cor do caderno não encontrada na capa; não dá para achar o gabarito nos microdados.")
        cor = m.group(1).capitalize()
        gab = gabarito_dos_itens(ano, aplicacao, dia, cor, ctx)
        url_gab = URL_MICRODADOS.format(ano=ano)

    TITULOS_CONFERIDOS.clear()
    if TITULOS_CONFERIDOS_ARQ.exists():
        lista = json.loads(TITULOS_CONFERIDOS_ARQ.read_text(encoding="utf-8"))["provas"].get(f"{ano}/{chave}", [])
        for ti in lista:
            TITULOS_CONFERIDOS.setdefault(ti["pagina"], []).append(
                {"x0": ti["x0"], "top": ti["top"], "texto_base": tuple(ti["questoes"])})
    pasta = SAIDA / str(ano)
    saida, alertas_gerais, vistos = [], [], {}
    questoes = segmentar(pdf)
    for q in questoes:
        n = q["numero"]
        vistos[n] = vistos.get(n, 0) + 1
        lingua = None
        if questao_de_lingua(ano, dia, n):
            lingua = "ingles" if vistos[n] == 1 else "espanhol"
        enunciado, alternativas = texto_da_questao(pdf, q)
        visuais = elementos_visuais(pdf, q)
        bruta = gab["linguas"].get(n, {}).get(lingua) if lingua else gab["comum"].get(n)
        resposta, anulada = normalizar_resposta(bruta)

        sufixo = f"_{lingua}" if lingua else ""
        imagem = None
        if visuais:
            arq = pasta / "img" / f"{chave}_Q{n:03d}{sufixo}.png"
            salvar_imagem(pdf, q, arq)
            imagem = arq.relative_to(pasta).as_posix()

        alertas = []
        if len(alternativas) != 5:
            alertas.append(f"{len(alternativas)} alternativas no texto (esperado 5)"
                           + ("; ver a imagem" if visuais else ""))
        if bruta is None:
            alertas.append("sem resposta no gabarito")
        if not enunciado:
            alertas.append("enunciado vazio")
        alertas_gerais += [f"Q{n}{sufixo}: {a}" for a in alertas]

        saida.append({
            "id": f"{ano}-{aplicacao}-D{dia}-CD{caderno}-Q{n:03d}{sufixo.replace('_', '-')}",
            "prova": {
                "ano": ano,
                "aplicacao": aplicacao,
                # a 2ª e a 3ª aplicação também são reaplicação (a página agrupa por este campo)
                "reaplicacao": aplicacao in ("reaplicacao", "terceira", "segunda"),
                "rotulo_aplicacao": rotulo_aplicacao,
                "descricao": f"ENEM {ano} · {rotulo_aplicacao}",
            },
            "area": NOMES_AREA.get(area_da_questao(dia, n, ano)),
            # Número no caderno: só para rastrear até o PDF e o gabarito oficiais.
            "numero": n,
            "lingua_estrangeira": lingua,
            "enunciado": enunciado,
            "alternativas": alternativas,
            "gabarito": resposta,
            "anulada": anulada,
            "texto_base": next((id_texto_base(ano, aplicacao, dia, caderno, t)
                                for t in TEXTOS_BASE if t["texto_base"][0] <= n <= t["texto_base"][1]
                                and t.get("lingua") == lingua), None),
            "elementos_visuais": visuais,
            "imagem": imagem,
            "texto_fiel": not visuais,
            "alertas": alertas,
            # 2020 digital: as 5 de espanhol vêm do arquivo da versão com espanhol
            "fonte": dict(zip(("prova", "gabarito"), urls_espanhol(ano, aplicacao, dia, caderno)))
            if lingua == "espanhol" and urls_espanhol(ano, aplicacao, dia, caderno)
            else {"prova": url_prova, "gabarito": url_gab},
        })

    alertas_gerais += verificar_cobertura(pdf, questoes + TEXTOS_BASE)

    pasta.mkdir(parents=True, exist_ok=True)
    destino = pasta / f"{chave}.json"
    destino.write_text(json.dumps(saida, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # até 2016 a língua estrangeira ficava no 2º dia; em 2009 não havia
    dia_da_lingua = None if ano <= 2009 else 2 if ano <= 2016 else 1
    esperado = 95 if dia == dia_da_lingua else 90
    numeros = sorted({q["numero"] for q in saida})
    print(f"{ano} dia {dia} caderno {caderno} ({cor}): {len(saida)} questões "
          f"(esperado {esperado}) -> {destino.relative_to(RAIZ)}")
    faltando = sorted(set(range(1 if dia == 1 else 91, 91 if dia == 1 else 181)) - set(numeros))
    if faltando:
        print("  FALTANDO:", faltando)
    so_texto = sum(1 for q in saida if not q["elementos_visuais"])
    print(f"  só texto: {so_texto} | com imagem salva: {len(saida) - so_texto}")
    contagem: dict[str, int] = {}
    for q in saida:
        for v in q["elementos_visuais"]:
            contagem[v] = contagem.get(v, 0) + 1
    print("  elementos:", contagem)
    print(f"  alertas: {len(alertas_gerais)}")
    for a in alertas_gerais:
        print("   -", a)
    return destino


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ano", type=int, required=True)
    ap.add_argument("--dia", type=int, choices=(1, 2), required=True)
    ap.add_argument("--caderno", type=int, required=True)
    ap.add_argument("--aplicacao", choices=tuple(APLICACOES), default="regular",
                    help="regular (padrão), reaplicacao (PPL), belem (2025), terceira (2014), segunda (2016) "
                         "ou digital (2020)")
    a = ap.parse_args()
    processar(a.ano, a.dia, a.caderno, a.aplicacao)


if __name__ == "__main__":
    main()

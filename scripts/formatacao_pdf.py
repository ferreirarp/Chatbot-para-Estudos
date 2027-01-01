#!/usr/bin/env python3
"""Lê nos PDFs do Inep o que é título, subtítulo, referência, negrito e itálico em cada questão.

    python3 scripts/ferramentas/baixar_provas.py 2013     # baixa os PDFs (uma vez)
    python3 scripts/formatacao_pdf.py 2013/regular_D1_CD1 # uma prova
    python3 scripts/formatacao_pdf.py                     # todas as liberadas

Grava data/enem/formatacao/<ano>_<prova>.json, que vai para o git. Quem usa é
formatar_textos.py, na montagem do banco: por isso gerar o banco não precisa dos PDFs.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import groupby
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extrair_prova_regular as ex  # noqa: E402
from comum import CACHE, RAIZ  # noqa: E402
from formatar_textos import conta, indice, marcar  # noqa: E402
from juntar_linhas import ESPACO, FIM_FRASE, FIM_REF, ITEM, largura, linha_de_tabela  # noqa: E402
from gerar_banco import provas_liberadas  # noqa: E402

LINHAS = CACHE.parent / "formatacao"  # leitura crua das linhas (fora do git; demora, então fica guardada)
SAIDA = RAIZ / "data" / "enem" / "formatacao"
POEMAS = RAIZ / "docs" / "status" / "listas" / "poemas_como_no_pdf.json"  # {id: {de, ate, centro}}: conferidos à mão


# ------------------------------------------------------------ leitura do PDF
def ler_linhas(prova: str) -> dict:
    """{id da questão ou do texto-base: [linha, ...]}. As linhas das alternativas têm "alt": true.
    Linha: x0/x1 (posição na coluna), y0/y1, texto, margens da coluna e `trechos`,
    pedaços seguidos com a mesma fonte: [letras sem espaço, nome da fonte, tamanho]."""
    guardado = LINHAS / f"{prova.replace('/', '_')}.json"
    if guardado.exists():
        return json.loads(guardado.read_text(encoding="utf-8"))
    ano, resto = prova.split("/")
    apl, dia, cad = re.match(r"(\w+)_D(\d)_CD(\d+)$", resto).groups()
    ano, dia, cad = int(ano), int(dia), int(cad)
    ex.fontes_cff.CORRIGIR_CAIXA = ano <= 2019  # como em estruturar_questoes.py
    bruto = ex.pdfplumber.open(str(CACHE / str(ano) / ex.arquivos(ano, apl, dia, cad)[0]))
    ex.configurar_geometria(bruto, ano, apl)
    pdf = ex.Documento(bruto)
    saida, vistos = {}, {}
    questoes = ex.segmentar(pdf)
    for q in questoes + list(ex.TEXTOS_BASE):
        if "texto_base" in q:
            id_ = ex.id_texto_base(ano, apl, dia, cad, q)
        else:
            n = q["numero"]
            vistos[n] = vistos.get(n, 0) + 1
            id_ = f"{ano}-{apl}-D{dia}-CD{cad}-Q{n:03d}"
            if ex.questao_de_lingua(ano, dia, n):
                id_ += "-ingles" if vistos[n] == 1 else "-espanhol"
        saida[id_] = _linhas_da_questao(pdf, q)
    LINHAS.mkdir(parents=True, exist_ok=True)
    guardado.write_text(json.dumps(saida, ensure_ascii=False), encoding="utf-8")
    return saida


def _linhas_da_questao(pdf, q: dict) -> list[dict]:
    linhas, alt = [], False
    for ip, r in q["pedacos"]:
        for ln in pdf.pages[ip].crop(r).extract_text_lines(return_chars=True, strip=True):
            chars = [c for c in ln["chars"] if c["text"].strip()]
            if not chars:
                continue
            if ex.fonte_de_alternativa(chars[0]["fontname"]) and chars[0]["text"].upper() == "A":
                alt = True
            if re.match(r"QUEST[ÃA]O\s*\d+\s*\.?$", ln["text"], re.I) or "texto_base" in q and re.match(
                    r"textos?\s+para\s+as\s+quest", ln["text"], re.I):
                continue
            trechos = []
            for c in chars:
                fonte, tam = c["fontname"].split("+")[-1], round(c["size"], 1)
                letra = ex.fontes_cff.desfaz_ligaduras(c["text"])
                if trechos and trechos[-1][1:] == [fonte, tam]:
                    trechos[-1][0] += letra
                else:
                    trechos.append([letra, fonte, tam])
            linhas.append({"pag": ip, "col": [round(r[0], 1), round(r[2], 1)],
                           "x0": round(ln["x0"], 1), "x1": round(ln["x1"], 1),
                           "y0": round(ln["top"], 1), "y1": round(ln["bottom"], 1),
                           "texto": ex.fontes_cff.desfaz_ligaduras(ln["text"]), "trechos": trechos,
                           **({"alt": True} if alt else {})})
    return linhas


# ------------------------------------------------------------ classificação
NEGRITO = re.compile(r"bold|black|heavy|demi", re.I)
ITALICO = re.compile(r"ital|obliq", re.I)
CARA_DE_REF = re.compile(r"Dispon[ií]ve(l|is) em|Acesso em|\((?:adaptad[oa]|fragmento)\)|\b(1[5-9]|20)\d\d\b")
FOLGA = 4.0  # pontos: até aqui a linha conta como encostada na margem


def _moda(valores, padrao=None):
    c = Counter(valores)
    return c.most_common(1)[0][0] if c else padrao


def tamanho(linha: dict) -> float:
    c = Counter()
    for t, _, tam in linha["trechos"]:
        c[tam] += len(t)
    return c.most_common(1)[0][0]


def fracao(linha: dict, marca: re.Pattern) -> float:
    letras = [(sum(ch.isalnum() for ch in t), f) for t, f, _ in linha["trechos"]]
    total = sum(n for n, _ in letras)
    return sum(n for n, f in letras if marca.search(f)) / total if total else 0.0


def medir_prova(linhas_por_id: dict) -> dict:
    """Tamanho da letra do texto e da referência, e margens de cada coluna."""
    todas = [l for L in linhas_por_id.values() for l in L]
    corpo = _moda([round(tamanho(l), 1) for l in todas if len(l["texto"]) > 25])
    ref = _moda([round(tamanho(l), 1) for l in todas if tamanho(l) < corpo - 1 and CARA_DE_REF.search(l["texto"])], corpo * 0.6)
    larguras, por_coluna = defaultdict(list), defaultdict(list)
    for l in todas:
        if abs(tamanho(l) - corpo) < 0.6:
            por_coluna[l["pag"], *l["col"]].append(l)
            larguras[round((l["col"][1] - l["col"][0]) / 20)].append(l)
    # posição típica das margens, em relação à coluna, para as colunas com poucas linhas
    tipica = {k: (_moda([round(l["x0"] - l["col"][0]) for l in L]), _moda([round(l["x1"] - l["col"][0]) for l in L])) for k, L in larguras.items()}
    margens = {}
    for l in todas:
        chave = (l["pag"], *l["col"])
        if chave in margens:
            continue
        L = por_coluna.get(chave, [])
        esq, dir_ = Counter(round(x["x0"]) for x in L).most_common(1), Counter(round(x["x1"]) for x in L).most_common(1)
        t = tipica.get(round((chave[2] - chave[1]) / 20), (6, chave[2] - chave[1] - 6))
        # a margem típica da prova vale se alguma linha da coluna a usa: numa coluna cheia de
        # versos com recuo, a posição mais comum é a do recuo, não a da margem
        usa = lambda lado, valor: any(abs(x[lado] - valor) <= 2 for x in L)
        margens[chave] = (
            chave[1] + t[0] if usa("x0", chave[1] + t[0]) or not (esq and esq[0][1] >= 3) else esq[0][0],
            chave[1] + t[1] if usa("x1", chave[1] + t[1]) or not (dir_ and dir_[0][1] >= 3) else dir_[0][0])
    passo = _moda([round(b["y0"] - a["y0"], 1) for L in linhas_por_id.values() for a, b in zip(L, L[1:])
                   if a["pag"] == b["pag"] and a["col"] == b["col"] and corpo < b["y0"] - a["y0"] < 1.5 * corpo], 1.15 * corpo)
    return {"corpo": corpo, "ref": ref, "margens": margens, "passo": passo}


def descrever(l: dict, m: dict) -> dict:
    """Alinhamento e tipo de letra da linha."""
    esq, dir_ = m["margens"][l["pag"], *l["col"]]
    a, b = l["x0"] - esq, dir_ - l["x1"]
    tam = tamanho(l)
    return {"a": a, "b": b, "tam": tam, "pequena": abs(tam - m["ref"]) < 0.8 and tam < m["corpo"] - 1,
            "direita": abs(b) <= FOLGA, "esquerda": abs(a) <= FOLGA,
            "centro": a > 12 and b > 12 and abs(a - b) <= 8,
            "negrito": fracao(l, NEGRITO) > 0.95, "italico": fracao(l, ITALICO) > 0.95,
            "letras": sum(c.isalpha() for c in l["texto"])}


def estilos_da_linha(linha: dict) -> list[tuple[bool, bool]]:
    """(negrito, itálico) de cada letra do texto da linha. O PDF às vezes repete letras
    ("fi" como uma peça só, mais o "i"): as que sobram nos trechos são puladas."""
    letras = [(c, (bool(NEGRITO.search(f)), bool(ITALICO.search(f)))) for t, f, _ in linha["trechos"] for c in t]
    k, saida, ultimo = 0, [], (False, False)
    for c in linha["texto"]:
        if c.isspace():
            continue
        achou = next((q for q in range(k, min(k + 5, len(letras))) if letras[q][0] == c), None)
        if achou is not None:
            ultimo, k = letras[achou][1], achou + 1
        if conta(c):
            saida.append(ultimo)
    return saida


def com_marcas(linhas: list[dict]) -> str:
    """Texto das linhas, juntadas com espaço, com **negrito** e __itálico__."""
    return marcar(" ".join(l["texto"] for l in linhas), [e for l in linhas for e in estilos_da_linha(l)])


# cabeçalho da questão que a leitura deixou passar ("Q U ES T Ã O 05", "QQuueessttõões 06 a 45")
CABECALHO = re.compile(r"QUEST[ÃA]O\d+$|TEXTOPARAASQUEST|Q?QUUE+SS?TT?|QQUU?EE", re.I)
# referência que se reconhece pelo conteúdo, esteja onde estiver na página
REF_CERTA = re.compile(r"Dispon[ií]ve(l|is) em|Acesso em|\((?:adaptad[oa]|fragmento)\)\.?$|: [^:]+, (1[5-9]|20)\d\d|\b(1[5-9]|20)\d\d\.$")
ROTULO = re.compile(r"^(TEXTO|Texto|teXto)\s+([IVX]+|\d+)\b.{0,3}$")
AUTOR = re.compile(r"^[A-ZÀ-Ý][A-ZÀ-Ý'’\-]+(?: [A-ZÀ-Ý'’\-]+)*, [A-ZÀ-Ý]")


def classificar(L: list[dict], m: dict) -> tuple[list[dict], list[dict]]:
    """(trechos com formatação certa, dúvidas) de uma questão. Tipos de trecho:
    fonte (referência), titulo (à esquerda), centro (título e subtítulo centralizados)
    e legenda (letra menor, centralizada, junto de figura)."""
    L = [l for l in L if not CABECALHO.match("".join(l["texto"].split()))]
    D = [descrever(l, m) for l in L]
    trechos, duvidas, i, n = [], [], 0, len(L)
    corpo = lambda x: abs(x["tam"] - m["corpo"]) < 1.6
    vizinhas = lambda a, b, salto: L[a]["pag"] == L[b]["pag"] and L[a]["col"] == L[b]["col"] and L[b]["y0"] - L[a]["y0"] <= salto
    comeco = True  # posição em que cabe um título: começo da questão, depois de referência ou de "TEXTO I"
    while i < n:
        x, l = D[i], L[i]
        # ---- referência: letra pequena encostada na margem direita
        if x["pequena"] and x["letras"] > 3 and (x["b"] <= FOLGA or CARA_DE_REF.search(l["texto"])):
            j = i
            while j + 1 < n and D[j + 1]["pequena"] and (
                    # perto, ou um pouco mais longe se a de cima ainda não terminou a referência (2009)
                    vizinhas(j, j + 1, (1.9 if FIM_REF.search(L[j]["texto"]) or re.match("Dispon|Fonte", L[j + 1]["texto"]) else 2.6) * m["ref"]) if L[j]["pag"] == L[j + 1]["pag"] and L[j]["col"] == L[j + 1]["col"]
                    else not re.search(r"[.)]$", L[j]["texto"])):
                j += 1
            grupo = range(i, j + 1)
            texto = com_marcas([L[k] for k in grupo])
            autor = AUTOR.match(l["texto"]) or re.match(r"Dispon|Acesso|[A-ZÀ-Ý]{3,}[.,] ", l["texto"])
            if autor and REF_CERTA.search(texto) or any(D[k]["b"] <= FOLGA for k in grupo) and not (
                    texto.startswith("**") and texto.endswith("**") and not texto[2].isupper()) and (CARA_DE_REF.search(texto) or AUTOR.match(l["texto"]) or x["letras"] > 12):
                trechos.append({"tipo": "fonte", "texto": texto})
                comeco = True
            else:
                duvidas.append({"motivo": "letra de referência fora da margem direita", "texto": texto})
            i = j + 1
            continue
        # ---- rótulo "TEXTO I"
        if ROTULO.match(l["texto"]) and corpo(x):
            if x["negrito"] or x["centro"]:
                trechos.append({"tipo": "centro" if x["centro"] else "titulo",
                                "texto": com_marcas([l]) if x["centro"] else l["texto"]})
            comeco, i = True, i + 1
            continue
        # ---- título: negrito, centralizado (com ou sem o recuo do parágrafo)
        if x["negrito"] and corpo(x) and x["letras"] > 2:
            j = i
            while j + 1 < n and D[j + 1]["negrito"] and corpo(D[j + 1]) and vizinhas(j, j + 1, 2.2 * m["corpo"]):
                j += 1
            grupo = list(range(i, j + 1))
            centrado = all(D[k]["a"] > -FOLGA and abs(D[k]["a"] - D[k]["b"]) <= 20 for k in grupo) and any(D[k]["a"] > 4 for k in grupo)
            # de ponta a ponta da coluna, ou sobre um poema (que fica num quadro mais estreito)
            centrado = centrado or all(abs(D[k]["a"]) <= FOLGA and abs(D[k]["b"]) <= FOLGA for k in grupo) or (
                len(grupo) == 1 and D[i]["a"] > 20 and D[i]["b"] > 20) or (
                len(grupo) == 1 and D[i]["a"] > 12 and i + 1 < n and D[i + 1]["b"] > 30 and not D[i + 1]["negrito"])
            rotulos = re.match(r"TEXTO \S+ TEXTO", l["texto"])  # dois rótulos lado a lado
            if comeco and len(grupo) <= 4 and centrado and not rotulos:
                # subtítulo: linhas de outra letra (itálico) ou centralizadas, coladas no título
                k = j
                while k + 1 < n and k - j < 6 and vizinhas(k, k + 1, 2.4 * m["corpo"]) and not D[k + 1]["pequena"] \
                        and D[k + 1]["italico"] and not D[k + 1]["negrito"]:
                    k += 1
                if k > j and not any(D[q]["centro"] for q in range(j + 1, k + 1)):
                    k = j  # nenhuma linha centralizada: é o texto (em itálico), não um subtítulo
                trechos.append({"tipo": "centro", "texto": _com_quebras(L, D, i, k)})
                i, comeco = k + 1, False
                continue
            if comeco and not rotulos and len(grupo) <= 2 and D[i]["esquerda"] and D[j]["b"] > 12:
                trechos.append({"tipo": "titulo", "texto": "\n".join(L[k]["texto"] for k in grupo)})
            else:
                duvidas.append({"motivo": "negrito fora da posição de título", "texto": " ".join(L[k]["texto"] for k in grupo)})
            i, comeco = j + 1, False
            continue
        # ---- legenda: letra um pouco menor, centralizada, com autor ou colada numa referência
        if x["centro"] and m["ref"] + 0.8 <= x["tam"] < m["corpo"] - 0.5 and AUTOR.match(l["texto"]):
            j = i
            while j + 1 < n and abs(D[j + 1]["tam"] - x["tam"]) < 0.3 and vizinhas(j, j + 1, 1.5 * x["tam"]) and abs(D[j + 1]["a"] - D[j + 1]["b"]) <= 10:
                j += 1
            trechos.append({"tipo": "legenda", "texto": com_marcas(L[i:j + 1])})
            comeco, i = False, j + 1
            continue
        # ---- centralizado sem negrito, no lugar de título
        elif comeco and x["centro"] and corpo(x) and x["letras"] > 3:
            duvidas.append({"motivo": "centralizado sem negrito", "texto": l["texto"]})
        comeco, i = False, i + 1
    return trechos, duvidas


def _com_quebras(L, D, i: int, j: int) -> str:
    """Linhas i..j de um título. A quebra fica quando foi escolhida: mudou a letra, a linha de
    cima termina em pontuação ou sobrou espaço nela. Senão foi só falta de espaço na coluna."""
    grupos = [[L[i]]]
    for k in range(i + 1, j + 1):
        a, b = L[k - 1], L[k]
        sobra = (D[k - 1]["a"] + D[k - 1]["b"]) / (a["col"][1] - a["col"][0])
        mesmo_estilo = (D[k - 1]["negrito"], D[k - 1]["italico"]) == (D[k]["negrito"], D[k]["italico"])
        if (not mesmo_estilo or sobra > 0.35 or re.match("[A-ZÀ-Ý]", b["texto"])
                or sobra > 0.1 and re.search(r"[.:;,!?…]$", a["texto"])):
            grupos.append([b])
        else:
            grupos[-1].append(b)
    return "\n".join(com_marcas(g) for g in grupos)


def versos(L: list[dict], m: dict) -> list[dict]:
    """Poemas e letras de música impressos com recuo de parágrafo em cada verso: linha
    com recuo é verso novo; linha encostada na margem é o resto do verso de cima."""
    saida, bloco = [], []

    def fechar():
        # poema: 4 versos ou mais, a maioria acabando bem antes da margem direita
        recuadas = [x for x, _ in bloco if x["a"] > 12]
        if len(recuadas) >= 4 and sorted(x["b"] for x, _ in bloco)[len(bloco) // 2] > 25 and (
                sum(x["b"] <= FOLGA for x, _ in bloco) < 0.4 * len(bloco)):
            grupos = []
            passos = sorted(b["y0"] - a["y0"] for (_, a), (_, b) in zip(bloco, bloco[1:]))
            normal = passos[len(passos) // 2]
            for k, (x, l) in enumerate(bloco):
                # verso comprido dobrado: a linha de cima vai até a margem e a de baixo vem mais colada
                dobra = k and bloco[k - 1][0]["b"] <= FOLGA and l["y0"] - bloco[k - 1][1]["y0"] < 0.92 * normal
                if (x["a"] > 12 and not dobra) or not grupos:
                    grupos.append([l["texto"]])
                else:
                    grupos[-1].append(l["texto"])
            saida.append({"tipo": "versos", "texto": "\n".join(" ".join(g) for g in grupos)})
        bloco.clear()

    for l in L:
        x = descrever(l, m)
        recuo, margem = 14 <= x["a"] <= 21, abs(x["a"]) <= FOLGA
        mesmo = bloco and bloco[-1][1]["pag"] == l["pag"] and bloco[-1][1]["col"] == l["col"] and l["y0"] - bloco[-1][1]["y0"] < 2.6 * m["corpo"]
        if abs(x["tam"] - m["corpo"]) > 0.6 or not (recuo or margem) or x["negrito"]:
            fechar()
            continue
        if bloco and not mesmo:
            fechar()
        if linha_de_tabela(l["texto"]) and re.search(r"\d", l["texto"]):
            fechar()
            continue
        if margem and not (bloco and bloco[-1][0]["b"] < 45 and l["y0"] - bloco[-1][1]["y0"] <= 1.32 * m["corpo"]):
            fechar()  # na margem, longe da linha de cima ou sem ela estar cheia: não é resto de verso
            continue
        bloco.append((x, l))
    fechar()
    return saida


CONTEXTO = 20  # letras vizinhas guardadas de cada lado do realce, para achar o lugar certo no banco


def enfases(L: list[dict]) -> list[dict]:
    """Palavras em negrito ou itálico, com as letras vizinhas. `texto` guarda as quebras de
    linha do PDF; `alt` diz em qual alternativa o realce está."""
    partes = [("", [])]  # (alternativa, [(letra, estilo, linha, posição)])
    for i, l in enumerate(L):
        if CABECALHO.match("".join(l["texto"].split())):
            continue
        texto, trecho = l["texto"], l["trechos"][0]
        if l.get("alt") and ex.fonte_de_alternativa(trecho[1]) and trecho[0].upper() in tuple("ABCDE"):
            partes.append((trecho[0].upper(), []))
            # a letra da alternativa não faz parte do texto (às vezes sai repetida)
            texto = texto[len(trecho[0]):] if texto.startswith(trecho[0]) else texto
            l = dict(l, texto=texto, trechos=l["trechos"][1:])
        estilos = iter(estilos_da_linha(l))
        partes[-1][1].extend((c, next(estilos), i, k) for k, c in enumerate(texto) if conta(c))
    saida = []
    for alt, letras in partes:
        k = 0
        for estilo, grupo in groupby(letras, key=lambda x: x[1]):
            grupo = list(grupo)
            a, k = k, k + len(grupo)
            if not any(estilo):
                continue
            linhas = []
            for i, g in groupby(grupo, key=lambda x: x[2]):
                g = list(g)
                base = L[i]["texto"]
                if alt and L[i]["trechos"][0][0].upper() == alt and base.startswith(L[i]["trechos"][0][0]):
                    base = base[len(L[i]["trechos"][0][0]):]
                linhas.append(base[g[0][3]:g[-1][3] + 1])
            junta = lambda parte: indice("".join(x[0] for x in parte))[0]
            saida.append({"tipo": {(True, False): "negrito", (False, True): "italico"}.get(estilo, "negrito e italico"),
                          **({"alt": alt} if alt else {}), "antes": junta(letras[max(0, a - CONTEXTO):a]),
                          "texto": "\n".join(linhas), "depois": junta(letras[k:k + CONTEXTO])})
    return saida


def quebras(L: list[dict], m: dict) -> list[dict]:
    """Onde o PDF começa parágrafo, verso ou item novo: [{"antes", "depois", "tipo"}], com as letras
    dos dois lados da quebra. Tipos: paragrafo, verso e linha (item, linha solta). `espaco` diz que o
    PDF deixa um vão ali, e só ali (não em todas as linhas): é o que separa estrofes.
    Quebra só por falta de espaço na coluna não entra; na incerteza, também não."""
    L = [l for l in L if not CABECALHO.match("".join(l["texto"].split()))
         and not re.fullmatch(r"\s*[.·,]\s*", l["texto"])]  # ponto solto: sinal de multiplicação de fórmula
    corpo = lambda l: abs(tamanho(l) - m["corpo"]) < 1.6
    junto = lambda a, b: a["pag"] == b["pag"] and a["col"] == b["col"]
    # índice e expoente ("log₁₀") saem como linha própria, quase na altura da linha de cima ou de baixo
    L = [l for i, l in enumerate(L) if corpo(l) or not any(
        0 <= k < len(L) and junto(L[k], l) and corpo(L[k]) and abs(L[k]["y0"] - l["y0"]) < 0.8 * m["corpo"] for k in (i - 1, i + 1))]
    if not L:
        return []
    esquerda, direita = {}, {}
    for chave in {(l["pag"], *l["col"]) for l in L}:
        x = [l for l in L if (l["pag"], *l["col"]) == chave and corpo(l)]
        esq, dir_ = m["margens"][chave]
        # quase tudo com recuo (falas de teatro): a margem é a posição mais à esquerda que se repete
        recuadas = Counter(round(l["x0"]) for l in x if 10 < esq - l["x0"] < 30)
        esquerda[chave] = recuadas.most_common(1)[0][0] if recuadas and recuadas.most_common(1)[0][1] >= 2 else esq
        # texto ao lado de figura: a margem direita é a posição em que 3 linhas ou mais acabam juntas
        fins = Counter(round(l["x1"]) for l in x)
        cheia = max((k for k, n in fins.items() if n + fins[k + 1] >= 3), default=dir_)
        direita[chave] = cheia if cheia < dir_ - 10 and max((l["x1"] for l in x), default=0) < cheia + 6 else dir_
    passos = [round(b["y0"] - a["y0"], 1) for a, b in zip(L, L[1:]) if junto(a, b) and corpo(a) and corpo(b) and 0 < b["y0"] - a["y0"] < 2 * m["corpo"]]
    normal = min(_moda(passos, 1.15 * m["corpo"]), m["passo"] * 1.08)
    P = []  # um item por par de linhas
    for i, (a, b) in enumerate(zip(L, L[1:])):
        chave = (a["pag"], *a["col"])
        if not (corpo(a) and corpo(b)):
            P.append(None)
            continue
        sobra = direita[chave] - a["x1"]
        # três linhas vizinhas que acabam no mesmo ponto: é a margem de um texto em coluna mais estreita
        justa = sum(junto(a, l) and abs(l["x1"] - a["x1"]) < 0.8 for l in L[max(0, i - 6):i + 7]) >= 3
        cabe = not justa and sobra > (largura(b["texto"].split()[0]) + ESPACO) * m["corpo"] + 3
        P.append({"a": a, "b": b, "junto": junto(a, b), "salto": (b["y0"] - a["y0"]) / normal, "cabe": cabe,
                  "terminou": bool(FIM_FRASE.search(a["texto"])), "minuscula": bool(re.match(r"[a-zà-ÿ,;)]", b["texto"])),
                  "recuo_a": a["x0"] - esquerda[chave], "recuo_b": b["x0"] - esquerda[(b["pag"], *b["col"])]})
    seguido = lambda p: p and p["junto"] and abs(p["a"]["x0"] - p["b"]["x0"]) < 2.5 and 0.8 < p["salto"] < 1.2
    # versos: 3 linhas ou mais, no mesmo recuo, em que a maioria acaba antes da margem por escolha
    tipo = [None] * len(P)
    i = 0
    while i < len(P):
        j = i
        while j < len(P) and seguido(P[j]):
            j += 1
        grupo = P[i:j]
        if len(grupo) >= 2:
            maiusculas = sum(not p["minuscula"] for p in grupo)
            tabela = sum(linha_de_tabela(p["b"]["texto"]) for p in grupo) > 0.3 * len(grupo)
            if (sum(p["cabe"] for p in grupo) >= 0.6 * len(grupo) and maiusculas >= 0.6 * len(grupo)
                    and sum(p["terminou"] for p in grupo) < 0.9 * len(grupo) and not tabela
                    and sum(bool(ITEM.match(p["b"]["texto"])) for p in grupo) < 0.5 * len(grupo)):  # diálogo ou lista
                for k in range(i, j):
                    tipo[k] = "verso" if P[k]["cabe"] or not P[k]["minuscula"] else None
                    P[k]["verso"] = True
        i = max(j, i + 1)
    # par de versos solto (estrofe de dois versos, ou ao lado de verso dobrado na margem)
    recuos = {round(p["a"]["x0"]) for p in P if p and p.get("verso")}
    for k, p in enumerate(P):
        if (seguido(p) and not tipo[k] and p["cabe"] and not p["minuscula"] and not p["terminou"]
                and round(p["a"]["x0"]) in recuos and not ITEM.match(p["b"]["texto"])):
            tipo[k] = "verso"
            p["verso"] = True
    saida = []
    for k, p in enumerate(P):
        if not p:
            continue
        perto_de_verso = any(0 <= j < len(P) and P[j] and P[j].get("verso") for j in (k - 1, k + 1))
        a, b = p["a"], p["b"]
        volta = k + 1 < len(P) and P[k + 1] and P[k + 1]["recuo_b"] < p["recuo_b"] - 8  # a linha seguinte volta à margem
        recuada = 9 < p["recuo_b"] < 30
        if tipo[k] or p.get("verso"):
            pass
        elif re.search(r"[A-Za-zÀ-ÿ]-$", a["texto"]):
            pass
        elif ITEM.match(b["texto"]):
            if b["texto"][0] in "•▪" or p["cabe"] or p["terminou"] and (p["salto"] > 1.12 or abs(p["recuo_a"] - p["recuo_b"]) > 4):
                tipo[k] = "linha"
        elif recuada and not p["minuscula"] and p["terminou"] and p["junto"] and (
                volta or p["cabe"] or p["salto"] > 1.12) and (p["recuo_a"] < p["recuo_b"] + 2.5):
            tipo[k] = "paragrafo"
        elif recuada and not p["minuscula"] and p["terminou"] and not p["junto"] and volta:
            tipo[k] = "paragrafo"  # parágrafo que começa no alto da outra coluna
        elif p["junto"] and p["salto"] > 1.2 and (p["cabe"] or p["terminou"] or perto_de_verso) and not p["minuscula"]:
            tipo[k] = "paragrafo"
        elif p["cabe"] and p["terminou"] and not p["minuscula"] and p["junto"]:
            tipo[k] = "paragrafo" if p["recuo_b"] < 4 and p["recuo_a"] < 30 else "linha"
        if tipo[k]:
            # vão maior que o das linhas vizinhas (lista toda espaçada não conta)
            vizinhos = [P[q]["salto"] for q in (k - 1, k + 1) if 0 <= q < len(P) and P[q] and P[q]["junto"]]
            espaco = p["junto"] and 1.3 < p["salto"] < 2.6 and p["salto"] > max(vizinhos + [1]) + 0.12
            fim = re.search(r"[^\w\s]*$", a["texto"]).group()
            letras = lambda linhas: indice("".join(x["texto"] for x in linhas))[0]
            ini = k
            while ini and P[ini - 1] and len(letras(L[ini:k + 1])) < 12:
                ini -= 1
            ate = k + 1
            while ate < len(P) and P[ate] and len(letras(L[k + 1:ate + 1])) < 12:
                ate += 1
            antes, depois = letras(L[ini:k + 1])[-12:], letras(L[k + 1:ate + 1])[:12]
            if min(len(antes), len(depois)) >= 3 and len(antes + depois) >= 12:
                saida.append({"tipo": tipo[k], "antes": antes, "sinais": fim, "depois": depois,
                              **({"espaco": True} if espaco else {})})
    return saida


def poema(L: list[dict], m: dict, marca: dict) -> dict:
    """Poema conferido à mão (docs/status/listas/poemas_como_no_pdf.json), linha a linha como no PDF:
    cada linha com o recuo que tem na página, em "em" (1 em = tamanho da letra). Serve para a prosa poética,
    que parece parágrafo comum, e para versos fora da margem. `centro`: o poema todo é centralizado."""
    i = next(k for k, l in enumerate(L) if l["texto"].startswith(marca["de"]))
    j = next(k for k, l in enumerate(L) if k >= i and l["texto"].startswith(marca["ate"]))
    P = L[i:j + 1]
    esq = min(l["x0"] for l in P)
    passos = sorted(b["y0"] - a["y0"] for a, b in zip(P, P[1:]))
    normal = passos[len(passos) // 2]
    linhas = []
    for k, l in enumerate(P):
        # a letra da página é uns 6% mais larga que a do PDF; "[" já marca o resto do verso de cima
        recuo = 0 if marca.get("centro") or l["texto"].startswith("[") else round(1.06 * (l["x0"] - esq) / m["corpo"])
        linhas.append({"texto": l["texto"], **({"recuo": recuo} if recuo else {}),
                       **({"espaco": True} if k and l["y0"] - P[k - 1]["y0"] > 1.4 * normal else {})})
    return {**({"centro": True} if marca.get("centro") else {}), "linhas": linhas}


def na_ordem(trechos: list[dict], L: list[dict]) -> list[dict]:
    """Trechos na ordem da página (os versos são achados à parte)."""
    tudo = "".join(c for l in L for c in l["texto"] if conta(c))
    onde = lambda t: tudo.find("".join(c for c in t["texto"] if conta(c))[:25])
    return sorted(trechos, key=onde) if any(t["tipo"] == "versos" for t in trechos) else trechos


def gravar(prova: str) -> str:
    todas = ler_linhas(prova)
    linhas = {id_: [l for l in L if not l.get("alt")] for id_, L in todas.items()}
    m = medir_prova(linhas)
    poemas = json.loads(POEMAS.read_text(encoding="utf-8"))
    saida = {}
    for id_, L in linhas.items():
        trechos, duvidas = classificar(L, m)
        trechos = na_ordem(trechos + versos(L, m), L)
        realces = enfases(todas[id_])
        cortes = quebras(L, m)
        verso_a_verso = poema(L, m, poemas[id_]) if id_ in poemas else None
        if trechos or duvidas or realces or cortes or verso_a_verso:
            saida[id_] = {"trechos": trechos, **({"duvidas": duvidas} if duvidas else {}),
                          **({"enfases": realces} if realces else {}), **({"quebras": cortes} if cortes else {}),
                          **({"poema": verso_a_verso} if verso_a_verso else {})}
    SAIDA.mkdir(parents=True, exist_ok=True)
    (SAIDA / f"{prova.replace('/', '_')}.json").write_text(
        json.dumps(saida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return f"{prova}: {sum(len(v['trechos']) for v in saida.values())} trechos em {len(saida)} questões"


if __name__ == "__main__":
    provas = sys.argv[1:] or sorted(provas_liberadas())
    with ProcessPoolExecutor(4) as pool:
        for r in pool.map(gravar, provas):
            print(r, flush=True)

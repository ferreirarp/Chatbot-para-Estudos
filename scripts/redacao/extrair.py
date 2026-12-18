#!/usr/bin/env python3
"""Segundo passo: monta um rascunho estruturado da proposta (instruções,
textos motivadores com fonte, proposta e tema) a partir das posições das
palavras no PDF.

Saída: .cache/redacao/<id>.json (rascunho cru). Com --gravar, aplica as
correções conferidas à mão em ajustes.py e grava data/redacao/propostas/<id>.json.
Para corrigir um texto, edite ajustes.py (nunca o JSON de data/) e rode de novo.

Como separa os textos: cada cabeçalho "TEXTO I", "TEXTO II"... abre um
bloco que vai até o próximo cabeçalho. Quando dois cabeçalhos estão na
mesma altura (textos lado a lado), a página é dividida em colunas no ponto
médio entre eles. A fonte (referência) é a parte final do bloco escrita em
letra menor que o corpo do texto.

Uso: python scripts/redacao/extrair.py [--gravar] [id ...]
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent))
import fontes_cff  # noqa: E402  (corrige fontes sem tabela de letras)
import pdfplumber  # noqa: E402
from comum import RAIZ  # noqa: E402
from fontes import PROVAS, caminho  # noqa: E402
from ajustes import AJUSTES, CONFERIDOS  # noqa: E402
from rascunho import pagina_das_instrucoes, paginas_da_proposta  # noqa: E402

RASCUNHO = RAIZ / ".cache" / "redacao"
DESTINO = RAIZ / "data" / "redacao" / "propostas"
ROMANOS = {"I", "II", "III", "IV", "V", "VI", "VII", "VIII"}
ARABICOS = {str(n) for n in range(1, 10)}  # 2026 numera "TEXTO 1", "TEXTO 2"...
DESLOCAMENTO = 2000  # soma à altura das páginas seguintes, para tratar tudo como uma página só


def palavras(pdf, paginas):
    """Palavras de todas as páginas da proposta, sem cabeçalho nem rodapé."""
    todas = []
    for n, i in enumerate(paginas):
        pg = pdf.pages[i]
        ws = pg.extract_words(extra_attrs=["size"], keep_blank_chars=False)
        # rodapé "LC - 1º dia | Caderno 1 - AZUL - Página 19": corta da linha dele para baixo
        # (2025+: "20 LINGUAGENS, CÓDIGOS... | 1º DIA | CADERNO 1 | AZUL")
        rodape = [w["top"] for w in ws if w["text"] in ("Página", "CADERNO") and w["top"] > pg.height - 90]
        corte = min(rodape) - 2 if rodape else pg.height
        for w in ws:
            t = w["text"] = w["text"].replace("(cid:120)(cid:3)", "•")
            if not t:
                continue
            if re.fullmatch(r"\*[A-Z0-9]+\*", t) or w["top"] >= corte:  # código de barras ou rodapé
                continue
            # marca d'água "ENEM2024ENEM2024..." (2024+; às vezes com letras trocadas, "ENEN", "20E4")
            if re.fullmatch(r"ENE[MN]20\w\w", t) or t.count("ENE") >= 2:
                continue
            w = dict(w, top=w["top"] + n * DESLOCAMENTO, bottom=w["bottom"] + n * DESLOCAMENTO, largura=pg.width)
            todas.append(w)
    return todas


def linhas(ws, tol=2.5):
    """Agrupa palavras em linhas (mesma altura) e devolve
    [(top, x0, tamanho, texto)] em ordem de leitura."""
    ws = sorted(ws, key=lambda w: (w["top"], w["x0"]))
    grupos: list[list[dict]] = []
    for w in ws:
        if grupos and abs(grupos[-1][0]["top"] - w["top"]) <= tol:
            grupos[-1].append(w)
        else:
            grupos.append([w])
    saida = []
    for g in grupos:
        g.sort(key=lambda w: w["x0"])
        tam = Counter(round(w["size"], 1) for w in g).most_common(1)[0][0]
        saida.append((g[0]["top"], g[0]["x0"], tam, " ".join(w["text"] for w in g)))
    return saida


def juntar(ls, esquerda):
    """Junta linhas em parágrafos. Recuo na 1ª linha = parágrafo novo."""
    pars: list[str] = []
    for top, x0, _, txt in ls:
        novo = not pars or x0 > esquerda + 8
        if novo:
            pars.append(txt)
        elif pars[-1].endswith("-"):
            pars[-1] += txt  # palavra composta quebrada no fim da linha
        else:
            pars[-1] += " " + txt
    return [fontes_cff.desfaz_ligaduras(p) for p in pars]


def achar(ws, frase):
    """Primeira palavra que começa a frase (ex.: "PROPOSTA DE REDAÇÃO")."""
    # Ignora maiúsculas/minúsculas no meio da palavra (2025 imprime "REDAÇãO"),
    # mas exige a 1ª letra maiúscula, para não pegar "proposta de redação" no meio das instruções.
    def igual(w, palavra):
        return w["text"].upper() == palavra and w["text"][:1].isupper()

    primeira, *resto = frase.split()
    for i, w in enumerate(ws):
        if igual(w, primeira) and all(
            i + k + 1 < len(ws) and igual(ws[i + k + 1], r) for k, r in enumerate(resto)
        ):
            return w
    return None


def achar_instrucoes(ws):
    """Título "INSTRUÇÕES:" (2011-2015). Em 2011 vem em versalete ("inSTRuÇÕES:"), com
    a 1ª letra minúscula; com os dois-pontos a palavra não é ambígua, então vale qualquer caixa."""
    return (achar(ws, "INSTRUÇÕES:") or next((w for w in ws if w["text"].upper() == "INSTRUÇÕES:"), None)
            # 2010: o "I" maior do versalete sai como palavra separada e sobra "nSTRuÇõES"
            or next((w for w in ws if w["text"].upper().rstrip(":") == "NSTRUÇÕES"), None))


def extrair(pid: str) -> dict:
    ano, aplicacao, url, _ = PROVAS[pid]
    manual = AJUSTES.get(pid, {}).get("_manual")
    if manual:  # página escaneada (2009): proposta inteira transcrita à mão em ajustes.py
        return {"id": pid, "ano": ano, "aplicacao": aplicacao, "fonte_pdf": url, **manual}
    with pdfplumber.open(caminho(pid)) as pdf:
        paginas = paginas_da_proposta(pdf)
        ws = palavras(pdf, paginas)
        p_instr = pagina_das_instrucoes(pdf)
        ws_instr = ws if p_instr in paginas else palavras(pdf, [p_instr])
    ordem = sorted(ws, key=lambda w: (round(w["top"]), w["x0"]))
    largura = ws[0]["largura"]

    w_motiv = achar(ordem, "TEXTOS MOTIVADORES")
    w_prop = achar(ordem, "PROPOSTA DE REDAÇÃO")
    # cabeçalhos "TEXTO I", "TEXTO II"... (a palavra seguinte na mesma linha é o número)
    # Até 2013 os textos não têm cabeçalho "TEXTO I"; o leiaute é livre (título próprio,
    # imagens lado a lado). Nesses anos, ajustes.py declara a região de cada texto em "_blocos":
    # lista de (numero, top, bottom, x0, x1), em pontos da página, na ordem da prova.
    manuais = AJUSTES.get(pid, {}).get("_blocos")
    cab = [{"numero": n, "top": t, "bottom": t, "x0": x0} for n, t, _, x0, _ in manuais or []]
    for i, w in enumerate([] if manuais else ordem[:-1]):
        prox = ordem[i + 1]
        # 2015 imprime "TExTO" (versalete): compara em maiúsculas, mas exige o "T" maiúsculo
        if w["text"].upper() == "TEXTO" and w["text"][0] == "T" and (prox["text"] in ROMANOS or prox["text"] in ARABICOS) and abs(prox["top"] - w["top"]) < 2:
            cab.append({"numero": prox["text"], "top": w["top"], "bottom": w["bottom"], "x0": w["x0"]})
    if not cab:  # proposta sem textos numerados (texto único)
        inicio = (w_motiv or achar(ordem, "INSTRUÇÕES PARA A REDAÇÃO"))["bottom"]
        cab = [{"numero": "I", "top": inicio, "bottom": inicio, "x0": 0}]

    # 2025+: a proposta vem logo abaixo do título, ANTES dos textos;
    # até 2024 ela vem depois dos textos.
    primeiro = min(c["top"] for c in cab)
    proposta_em_cima = w_prop["top"] < primeiro
    fim_textos = max(w["bottom"] for w in ws) + 1 if proposta_em_cima else w_prop["top"] - 1
    # 2015: as instruções ("INSTRUÇÕES:") vêm depois dos textos; o último texto acaba antes delas
    w_instr_fim = achar_instrucoes(ordem)
    if w_instr_fim and w_instr_fim["top"] > primeiro:
        # -4: o til de "INSTRUÇÕES" fica acima da linha da palavra e entraria no recorte
        fim_textos = min(fim_textos, w_instr_fim["top"] - 4)

    # Cada texto vira um bloco (cabeçalho, faixa vertical y0-y1, faixa horizontal xa-xb)
    blocos = []
    direita = [c for c in cab if c["x0"] > largura * 0.4]
    # Duas colunas com cabeçalhos desencontrados (2025+): um cabeçalho da direita
    # que não tem par na mesma altura do lado esquerdo.
    desencontrado = any(all(abs(d["top"] - c["top"]) >= 3 for c in cab if c not in direita) for d in direita)
    if manuais:  # regiões declaradas à mão (até 2013): o bloco começa no título do texto
        blocos = [(c, top, bottom, x0, x1) for c, (_, top, bottom, x0, x1) in zip(cab, manuais)]
    elif desencontrado:
        meio = min(d["x0"] for d in direita) - 5
        for col, (xa, xb) in enumerate([(0, meio), (meio, largura)]):
            da_col = sorted([c for c in cab if (c["x0"] > largura * 0.4) == bool(col)], key=lambda c: c["top"])
            for k, c in enumerate(da_col):
                y1 = da_col[k + 1]["top"] - 0.5 if k + 1 < len(da_col) else fim_textos
                blocos.append((c, c["bottom"] + 0.5, y1, xa, xb))
    else:
        # Linhas de cabeçalho (textos lado a lado ficam na mesma linha)
        fileiras: list[list[dict]] = []
        for c in sorted(cab, key=lambda c: (c["top"], c["x0"])):
            if fileiras and abs(fileiras[-1][0]["top"] - c["top"]) < 3:
                fileiras[-1].append(c)
            else:
                fileiras.append([c])
        for k, fila in enumerate(fileiras):
            y0 = fila[0]["bottom"] + 0.5
            y1 = fileiras[k + 1][0]["top"] - 0.5 if k + 1 < len(fileiras) else fim_textos
            cortes = [0] + [(a["x0"] + b["x0"]) / 2 for a, b in zip(fila, fila[1:])] + [largura]
            # Divisão melhor que o ponto médio: começo da coluna da direita = x do cabeçalho dela
            if len(fila) > 1:
                cortes = [0] + [b["x0"] - 5 for b in fila[1:]] + [largura]
            for j, c in enumerate(fila):
                blocos.append((c, y0, y1, cortes[j], cortes[j + 1]))
    # ordem do caderno: I, II, III... (ou 1, 2, 3...)
    def chave(b):
        n = b[0]["numero"]
        return int(n) if n.isdigit() else ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"].index(n)
    blocos.sort(key=chave)

    textos = []
    for c, y0, y1, xa, xb in blocos:
        bloco = [w for w in ws if y0 <= w["top"] < y1 and xa <= (w["x0"] + w["x1"]) / 2 < xb]
        ls = linhas(bloco)
        if not ls:
            textos.append({"numero": c["numero"], "texto": [], "fonte": "", "visual": True, "regiao": None})
            continue
        # região do bloco no PDF (para recortar a imagem de gráficos e tirinhas)
        pag = int(y0 // DESLOCAMENTO)
        regiao = {"pagina": pag + 1, "x0": round(xa, 1), "x1": round(min(xb, largura), 1),
                  "top": round(c["top"] - pag * DESLOCAMENTO - 2, 1),
                  "bottom": round(y1 - pag * DESLOCAMENTO, 1)}
        corpo_tam = Counter(t for _, _, t, _ in ls).most_common(1)[0][0]
        # fonte: linhas finais em letra menor que o corpo
        n = len(ls)
        while n > 0 and ls[n - 1][2] < corpo_tam - 0.3:
            n -= 1
        corpo, fonte = ls[:n], ls[n:]
        esquerda = min(x for _, x, _, _ in corpo) if corpo else 0
        pars = juntar(corpo, esquerda)
        # gráfico/infográfico/tirinha: muitas linhas curtas ou quase nenhum texto
        curtas = sum(len(p) < 45 for p in pars)
        visual = sum(map(len, pars)) < 150 or (len(pars) >= 4 and curtas / len(pars) > 0.6)
        textos.append({
            "numero": c["numero"],
            "texto": pars,
            "fonte": " ".join(t for *_, t in fonte),
            "visual": visual,
            "regiao": regiao,
        })

    # Instruções: entre o título e "TEXTOS MOTIVADORES" (ou o 1º texto); em
    # 2025+ ficam na página do rascunho, até a 1ª linha numerada do rascunho.
    ordem_i = sorted(ws_instr, key=lambda w: (round(w["top"]), w["x0"]))
    w_instr = achar(ordem_i, "INSTRUÇÕES PARA A REDAÇÃO") or achar_instrucoes(ordem_i)
    if w_instr["top"] > primeiro:  # 2015: instruções no fim da página, depois dos textos
        lim = 10 ** 6
    elif ws_instr is ws:
        lim = w_motiv["top"] if w_motiv else min(c["top"] for c in cab)
    else:
        lim = 10 ** 6
    instr: list[str] = []
    for _, _, _, t in linhas([w for w in ws_instr if w_instr["top"] + 2 < w["top"] < lim]):
        if re.fullmatch(r"\d+( \S)*", t):  # "1", "2"... = linhas numeradas da folha de rascunho
            break
        # item novo começa com marcador ("•", "1.", "4.1."); senão continua o anterior
        if not instr or re.match(r"(•|\d+(\.\d+)*\.|Receberá)", t):
            instr.append(t)
        else:
            instr[-1] += " " + t
    # 2012: palavra em negrito seguida de vírgula/ponto vira "tinta , na" (palavras separadas no PDF)
    instr = [re.sub(r" ([,.;:])", r"\1", t) for t in instr]

    # Proposta: do título até o fim (até 2024) ou até o 1º texto (2025+)
    lim_prop = primeiro if proposta_em_cima else 10 ** 6
    prop_ls = linhas([w for w in ws if w_prop["top"] + 2 < w["top"] < lim_prop])
    proposta = " ".join(t for *_, t in prop_ls)
    proposta = re.sub(r"(\w)- (\w)", r"\1-\2", proposta)
    # o parágrafo termina em "ponto de vista."; o que vier depois é rodapé
    fim = re.search(r"ponto de vista\.", proposta)
    if fim:
        proposta = proposta[:fim.end()]
    m = re.search(r"sobre o tema\s*[“\"](.+?)[”\"]", proposta)
    if not m:  # 2014: tema sem aspas (só em negrito), até ", apresentando"
        m = re.search(r"sobre o tema\s+(.+?),\s*apresentando", proposta)
    return {
        "id": pid,
        "ano": ano,
        "aplicacao": aplicacao,
        "fonte_pdf": url,
        "paginas_pdf": [p + 1 for p in paginas],
        "tema": m.group(1) if m else "",
        "instrucoes": instr,
        "textos_motivadores": textos,
        "proposta": proposta,
    }


def aplicar_ajustes(d: dict) -> dict:
    aj = AJUSTES.get(d["id"], {})
    d.update(aj.get("_proposta", {}))
    for t in d["textos_motivadores"]:
        a = dict(aj.get(t["numero"], {}))
        # "pular": descarta os N primeiros parágrafos do rascunho (ex.: título quebrado em 2 linhas)
        t["texto"] = a.pop("prefixo", []) + t["texto"][a.pop("pular", 0):]
        t.update(a)
        t.setdefault("transcrito_da_imagem", False)
    d["conferido"] = d["id"] in CONFERIDOS  # True = já comparado com a imagem da página
    return d


if __name__ == "__main__":
    args = sys.argv[1:]
    gravar = "--gravar" in args
    ids = [a for a in args if not a.startswith("--")] or list(PROVAS)
    RASCUNHO.mkdir(parents=True, exist_ok=True)
    for pid in ids:
        if not caminho(pid).exists():
            print(pid, "PDF não baixado")
            continue
        d = extrair(pid)
        txt = json.dumps(d, ensure_ascii=False, indent=2)
        (RASCUNHO / f"{pid}.json").write_text(txt + "\n", encoding="utf-8")
        if gravar:
            DESTINO.mkdir(parents=True, exist_ok=True)
            final = json.dumps(aplicar_ajustes(d), ensure_ascii=False, indent=2)
            (DESTINO / f"{pid}.json").write_text(final + "\n", encoding="utf-8")
        print(pid, "|", d["tema"], "|", len(d["textos_motivadores"]), "textos")

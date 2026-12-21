"""Compara o texto das questões do banco final (data/banco_questoes.js) com o texto do PDF da prova.

Ferramenta da sessão de correção (revisão das questões publicadas, 18/12/2026).
Uso: python3 docs/status/listas/comparar_pdf.py 2016 2026 > saida.tsv
Precisa dos PDFs em .cache/enem/<ano>/ (nome = final do link em fonte.prova).

Para cada questão, pega no PDF as palavras entre o cabeçalho "QUESTÃO N" e o próximo
(ordem de leitura: página, coluna, altura) e mede:
- sobra: palavras com letra (3+ caracteres) ou números (2+ dígitos) do banco que não
  existem no trecho do PDF (nem nos trechos vizinhos, por causa de textos compartilhados);
- falta: sequências de 6+ palavras seguidas do PDF que não estão no texto do banco.
  Em questão com figura isso pode ser texto de dentro da figura (alarme falso).
"""
import json, re, sys, glob, unicodedata
from pathlib import Path
from collections import Counter
import pdfplumber
sys.path.insert(0, "scripts")
import fontes_cff  # noqa: E402  (2021: fontes sem tabela de letras; o mesmo do extrator)

SUB = str.maketrans(dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹ⁿⁱᵃˣʸᵇᵒᶜ₀₁₂₃₄₅₆₇₈₉ₐₑₒₓₕₖₗₘₙₚₛₜᵣᵢⱼᵤᵥ",
                             "0123456789niaxyboc0123456789aeoxhklmnpstrijuv")))
LIG = str.maketrans({"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl"})


def norm(t):
    t = unicodedata.normalize("NFC", t.translate(LIG)).translate(SUB).lower()
    return t

def separar_cab(ws):
    """2007: o PDF traz "Questão11" numa palavra só; separa em "Questão" + "11"."""
    out = []
    for w in ws:
        m = re.fullmatch(r"(?i)(quest[ãa]o)(\d{1,3})", w["text"])
        if m:
            out += [dict(w, text=m.group(1)), dict(w, text=m.group(2), x0=w["x0"] + 1)]
        else:
            out.append(w)
    # 2007: o número do cabeçalho fica 2 pt acima de "Questão"; alinha para a ordem de leitura
    for c in [w for w in out if re.fullmatch(r"(?i)quest[ãa]o", w["text"])]:
        for w in out:
            if re.fullmatch(r"\d{1,3}", w["text"]) and 0 < w["x0"] - c["x1"] < 30 and abs(w["top"] - c["top"]) < 5:
                w["top"] = c["top"]
    return out


def tokens(t):
    # separa em palavras de letras/dígitos (hífen e pontuação separam)
    return re.findall(r"[0-9a-zà-öø-ÿ]+", norm(t))


def carregar_banco():
    s = open("data/banco_questoes.js", encoding="utf-8").read()
    dec = json.JSONDecoder()
    def var(nome):
        i = s.index(f"window.{nome} = ") + len(f"window.{nome} = ")
        return dec.raw_decode(s[i:])[0]
    return var("BANCO_QUESTOES"), var("TEXTOS_BASE")


def texto_final(q, TB):
    partes = []
    if q.get("blocos"):
        partes += [b.get("texto", "") for b in q["blocos"] if b.get("tipo") == "texto"]
    else:
        partes.append(q.get("enunciado") or "")
    partes += [v or "" for v in (q.get("alternativas") or {}).values()]
    tb = TB.get(q.get("texto_base") or "")
    if tb:
        partes += [b.get("texto", "") for b in tb.get("blocos", []) if b.get("tipo") == "texto"]
    return " ".join(partes)


RUIDO = re.compile(r"E SUAS TECNOLOGIAS|4\.1\. tiver|Redação 1 2|texto definitivo|espaço apropriado|"
                   r"Questões de \d+ a \d+|sua Redação|folha própria")
CAB = re.compile(r"(?i)^quest[ãa]o$")


def janelas_pdf(pdf_path):
    """Devolve lista [(numero, [palavras em ordem de leitura])] na ordem em que aparecem."""
    itens = []  # (pagina, coluna, top, x0, texto)
    with pdfplumber.open(pdf_path) as pdf:
        npag = len(pdf.pages)
        from cab_sem_palavra import cabecalhos
        # chave (página, topo, x0) -> número já limpo (2001 repete cada dígito 4 vezes)
        cab_estilo = {(ip, round(w["top"]), round(w["x0"], 1)): int(w["text"].rstrip("."))
                      for ip, ws in cabecalhos(pdf).items() for w in ws}
        por_pag = Counter()
        for ip, pg in enumerate(pdf.pages):
            meio = pg.width / 2
            ws = separar_cab(pg.extract_words(keep_blank_chars=False, use_text_flow=False, extra_attrs=["fontname", "size"]))
            for w in ws:
                col = 0 if (w["x0"] + w["x1"]) / 2 < meio else 1
                margem = w["top"] < 70 or w["bottom"] > pg.height - 60
                itens.append((ip, col, round(w["top"]), w["x0"], w["text"], margem, (w["fontname"].split("+")[-1], round(w["size"], 1))))
            # só conta palavras das margens de cima/baixo (cabeçalho e rodapé da página)
            for t in set(norm(w["text"]) for w in ws if w["top"] < 70 or w["bottom"] > pg.height - 60):
                por_pag[t] += 1
    # palavras de cabeçalho/rodapé: aparecem em muitas páginas
    mobilia = {t for t, n in por_pag.items() if n >= max(4, npag * 0.3)}
    # 1998-2005 sem a palavra "Questão": o número da questão é achado pelo estilo de letra
    # (cab_sem_palavra.py), em coluna única. Nesse caso tudo vira uma coluna só.
    sem_cab = sum(1 for it in itens if CAB.match(it[4])) < 10  # 2005 tem um "questão" solto no texto
    if sem_cab:
        itens = [(ip, 0, top, x0, t, m, f) for ip, col, top, x0, t, m, f in itens]
    itens.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    # 2026: em algumas questões o PDF só traz o número do cabeçalho (a palavra QUESTÃO não
    # vem como texto). Reconhece esses números pela fonte e tamanho dos números de cabeçalho.
    fonte_num, achados = set(), set()
    for i, it in enumerate(itens[:-1]):
        if CAB.match(it[4]) and re.fullmatch(r"\d{1,3}", itens[i + 1][4]):
            fonte_num.add(itens[i + 1][6]); achados.add(int(itens[i + 1][4]))
    lo, hi = (min(achados) - 5, max(achados)) if achados else (0, -1)
    def so_numero(i):
        it = itens[i]
        return (re.fullmatch(r"\d{2,3}", it[4]) and it[6] in fonte_num and int(it[4]) not in achados
                and lo <= int(it[4]) <= hi
                and not (i > 0 and CAB.match(itens[i - 1][4])))
    janelas, atual = [], None
    for i, (ip, col, top, x0, t, margem, fonte) in enumerate(itens):
        if sem_cab and (ip, top, round(x0, 1)) in cab_estilo:
            atual = [cab_estilo[(ip, top, round(x0, 1))], []]
            janelas.append(atual)
            continue
        if so_numero(i):
            atual = [int(t), []]
            janelas.append(atual)
            continue
        if CAB.match(t) and i + 1 < len(itens) and re.fullmatch(r"\d{1,3}", itens[i + 1][4]):
            atual = [int(itens[i + 1][4]), []]
            janelas.append(atual)
            continue
        if atual is None:
            continue
        if atual[1] == [] and re.fullmatch(r"\d{1,3}", t) and int(t) == atual[0]:
            continue  # o número logo depois de "QUESTÃO"
        if t.startswith("*") and t.endswith("*"):
            continue  # código do caderno
        if re.fullmatch(r"(?i)(mene|\d{4}|enem\d{4}|enen\d{4}|2202)+", t) and len(t) >= 4 and not t.isdigit() or t in ("MENE", "2202"):
            continue  # marca-d'água do fundo ("ENEM2026ENEM2026...", em 2022 espelhada: "MENE 2202")
        if margem and norm(t) in mobilia and not CAB.match(t):  # 2007: "Questão" no alto da página
            continue
        atual[1].append(t)
    return janelas


def comparar(final, janela_pal, vizinhas_pal, todo_pdf="", texto_vizinhas=""):
    ft = tokens(final)
    # falta: aceita palavra que está no texto das questões vizinhas do banco (a continuação
    # de uma questão em outra coluna/página pode cair no trecho da seguinte)
    fset = set(ft) | set(tokens(texto_vizinhas))
    # tokens do PDF, juntando palavra partida por hífen no fim da linha ("conheci-" + "da")
    pdf_tokens = []
    pal = janela_pal
    for i, w in enumerate(pal):
        pdf_tokens += tokens(w)
        if w.endswith("-") and i + 1 < len(pal):
            pdf_tokens += tokens(w[:-1] + pal[i + 1])
    viz = []
    for vp in vizinhas_pal:
        for i, w in enumerate(vp):
            viz += tokens(w)
            if w.endswith("-") and i + 1 < len(vp):
                viz += tokens(w[:-1] + vp[i + 1])
    pset = set(pdf_tokens) | set(viz)
    digitos = "".join(re.findall(r"\d", " ".join(pal + [w for vp in vizinhas_pal for w in vp])))
    # texto do PDF colado, sem espaços: aceita fórmula em pedaços ("ch" "3" "br") e
    # palavra separada letra a letra ("d is p on í ve l")
    colado = "".join(tokens(" ".join(pal + [w for vp in vizinhas_pal for w in vp])))
    sobra = []
    for t in dict.fromkeys(ft):
        if t in pset or t in colado:
            continue
        if re.search(r"\d", t) and re.search(r"[a-zà-ÿ]", t):
            # fórmula (h2so4): o índice sai em outra linha do PDF; confere letras e dígitos à parte
            letras = re.findall(r"[a-zà-ÿ]+", t); nums = re.findall(r"\d+", t)
            if all(x in colado for x in letras) and all(n in digitos for n in nums):
                continue
        if re.search(r"[a-zà-ÿ]", t) and len(t) >= 3:
            # palavra partida no banco por hífen ("cartões- postais") ou junção
            sobra.append(t)
        elif t.isdigit() and len(t) >= 2 and t not in digitos:
            sobra.append(t)
    # falta: sequências de 6+ palavras do PDF ausentes do banco
    faltas, run = [], []
    seq = [tokens(w) for w in pal]
    for i, ts in enumerate(seq):
        ok = (not ts) or any(t in fset for t in ts) or (
            pal[i].endswith("-") and i + 1 < len(pal) and any(t in fset for t in tokens(pal[i][:-1] + pal[i + 1])))
        if i > 0 and pal[i - 1].endswith("-") and any(t in fset for t in tokens(pal[i - 1][:-1] + pal[i])):
            ok = True
        if not ok:
            run.append(pal[i])
        else:
            if len(run) >= 6:
                faltas.append(" ".join(run))
            run = []
    if len(run) >= 6:
        faltas.append(" ".join(run))
    # sequência feita de "(cid:N)" é fonte de símbolo ou desenho, não texto perdido
    faltas = [f for f in faltas if f.count("(cid:") < len(f.split()) / 2]
    # título da área, instruções e folha de redação no fim de um bloco: não é da questão
    faltas = [f for f in faltas if not RUIDO.search(f)]
    # título com letras espaçadas no PDF ("H is tó r ia"): está no banco se colado bate
    fcol = "".join(ft)
    faltas = [f for f in faltas if "".join(tokens(f)) not in fcol]
    ausente = [t for t in sobra if t not in todo_pdf]
    fora = [t for t in sobra if t in todo_pdf]
    return ausente, fora, faltas


def main():
    a0, a1 = int(sys.argv[1]), int(sys.argv[2])
    B, TB = carregar_banco()
    print("id\ttem_figura\tsobra_ausente_do_pdf\tn_sobra_fora_do_trecho\tsobra_fora_do_trecho\tfalta")
    por_pdf, url_de = {}, {}
    for q in B:
        m = re.match(r"(\d{4})-([a-z]+)-(D\d)-(CD\d+)-Q(\d+)", q["id"])
        if not m or not (a0 <= int(m.group(1)) <= a1):
            continue
        ano = int(m.group(1))
        q["numero"] = int(m.group(5))
        # link do PDF: vem do JSON de origem (o banco final não guarda o campo fonte)
        origem = f"data/enem/{ano}/{m.group(2)}_{m.group(3)}_{m.group(4)}.json"
        if origem not in url_de:
            d = json.load(open(origem, encoding="utf-8"))
            url_de[origem] = (d["questoes"] if isinstance(d, dict) else d)[0]["fonte"]["prova"]
        por_pdf.setdefault((ano, url_de[origem]), []).append(q)
    for (ano, url), qs in sorted(por_pdf.items()):
        caminho = Path(f".cache/enem/{ano}/{url.rsplit('/', 1)[1]}")
        if not caminho.exists():
            print(f"#SEM PDF\t{caminho}")
            continue
        fontes_cff.CORRIGIR_CAIXA = ano <= 2019  # como no extrator
        jan = janelas_pdf(caminho)
        todo = "".join(tokens(" ".join(w for _, pal in jan for w in pal)))
        # número -> lista de janelas (2 para as questões de língua: inglês, espanhol)
        idx = {}
        for k, (n, pal) in enumerate(jan):
            idx.setdefault(n, []).append(k)
        for q in qs:
            n = q["numero"] if "numero" in q else int(re.search(r"Q(\d+)", q["id"]).group(1))
            ks = idx.get(n)
            if not ks:
                print(f"{q['id']}\t-\tSEM JANELA\t")
                continue
            k = ks[1] if (q["id"].endswith("-espanhol") and len(ks) > 1) else ks[0]
            viz = [jan[j][1] for j in (k - 1, k + 1) if 0 <= j < len(jan)]
            tv = " ".join(texto_final(x, TB) for x in qs if x is not q and abs(x["numero"] - n) <= 3)
            ausente, fora, faltas = comparar(texto_final(q, TB), jan[k][1], viz, todo, tv)
            fig = any(b.get("tipo") == "figura" for b in (q.get("blocos") or [])) or bool(q.get("alternativas_imagem"))
            if ausente or fora or faltas:
                print(f"{q['id']}\t{'fig' if fig else 'texto'}\t{' '.join(ausente)[:300]}\t{len(fora)}\t{' '.join(fora)[:150]}\t{' || '.join(faltas)[:400]}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Página online da revisão humana (Roberta). Como usar e como publicar: docs/status/interface-revisao.md

Uso:
  python3 scripts/revisao_humana.py gerar [prova ...]
      prepara a página em .cache/revisao-online/ (fora do git) e lista os arquivos a publicar.
      Sem prova: atualiza as que já estão no ar. Com prova (ex.: 2014_regular_D1_CD1): acrescenta.
      Questões de autoria: proprio_biologia-banco-200
  python3 scripts/revisao_humana.py publicado
      depois de publicar: anota em docs/revisao-humana/online.json o que está no ar
  python3 scripts/revisao_humana.py receber <arquivo do db_list> [...]
      traz da página os problemas gerais (docs/revisao-humana/problemas.json) e as decisões por questão
      (docs/revisao-humana/<ano>.json), e aplica os consertos de texto e de figura
  python3 scripts/revisao_humana.py aplicar 2013_regular_D1_CD1
      aplica de novo as correções já guardadas (ex.: um lote antigo de fichas desfez alguma)

Onde cada correção é gravada:
  texto da questão do ENEM  -> data/enem/edicoes/edicoes.json (o banco é gerado de novo)
  figura recortada ou melhorada -> data/enem/<ano>/img/blocos/*_ed<N>.png (arquivo novo; o antigo fica) e edicoes.json
  questão de autoria        -> data/proprias/<colecao>.json (corrigir ou excluir)
  comentário                -> data/enem/comentarios/<prova>.json
Cada correção leva o texto de antes: se ele mudou no repositório nesse meio-tempo (outra sessão), a
correção NÃO é gravada e aparece como conflito.
"""
import base64
import datetime
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(RAIZ / "scripts"), str(RAIZ / "scripts" / "fichas_enem")]
from auditar_habilidade import auditar_ficha  # noqa: E402  (só a função; main() gravaria o relatório)
from comum import CACHE, baixar, contexto_ssl  # noqa: E402
from manutencao import anomalias  # noqa: E402
from regra10 import id_da_ficha  # noqa: E402

DECISOES = RAIZ / "docs" / "revisao-humana"
REGISTRO = DECISOES / "online.json"      # o que está no ar: provas, versão de cada texto e de cada arquivo
PROBLEMAS = DECISOES / "problemas.json"  # problemas gerais que ela escreveu na página
SITE = RAIZ / ".cache" / "revisao-online"
MODELO = RAIZ / "scripts" / "revisao_online.html"
DPI = 130
DPI_FIGURA = 300  # figura recortada na revisão (as da extração têm 200)
DPI_ALTERNATIVA = 200  # questoes.html desenha figura de alternativa contando com 200
SEMELHANCA = 0.8  # abaixo disso, a figura do banco não é considerada a mesma do PDF
PACOTE = 2_000_000  # tamanho aproximado de cada pacote de imagens (o artifact aceita 511 arquivos por versão)
CAMPOS_FICHA = ("enunciado", "correta", "distratores", "resposta", "erros", "dica", "analise", "recursos", "professor")


def ler_banco():
    """Questões e textos-base de data/banco_questoes.js (cada 'window.NOME = {...}' é um JSON)."""
    js = (RAIZ / "data" / "banco_questoes.js").read_text(encoding="utf-8")

    def variavel(nome):
        i = js.index(f"window.{nome} = ") + len(f"window.{nome} = ")
        return json.JSONDecoder().raw_decode(js[i:])[0]

    return {q["id"]: q for q in variavel("BANCO_QUESTOES")}, variavel("TEXTOS_BASE")


def agora():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def resumo(dados):
    """Código curto que muda sempre que o conteúdo muda (hash): é a 'versão' de um texto ou arquivo."""
    if not isinstance(dados, bytes):
        dados = json.dumps(dados, ensure_ascii=False, sort_keys=True).encode()
    return hashlib.sha1(dados).hexdigest()[:10]


def bloco_pronto(b):
    if b["tipo"] == "figura":
        return {"img": b["imagem"], "dpi": b.get("dpi", 200)}
    # "normal" é o parágrafo comum que ela formatou à mão (a marca impede o script de formatação de refazer)
    return {"texto": b["texto"], "estilo": None if b.get("estilo") == "normal" else b.get("estilo")}


def arquivo_decisoes(prova):
    return DECISOES / f"{prova.split('_')[0]}.json"  # 2013.json, proprio.json


def ler_json(arq):
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}


def gravar_json(arq, dados, indent):
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- páginas do PDF do INEP

def mapa_do_pdf(pdf):
    """[página, coluna, altura (0 a 1), número] de cada cabeçalho 'QUESTÃO N', na ordem de leitura."""
    import pdfplumber
    achados = []
    with pdfplumber.open(pdf) as doc:
        for ip, pg in enumerate(doc.pages):
            ws = pg.extract_words()
            for a, b in zip(ws, ws[1:]):
                # maiúscula no Q e número na mesma linha: descarta "questão" no meio de uma frase
                if re.match(r"Q(?i:uest[ãa]o)$", a["text"]) and b["text"].isdigit() and abs(a["top"] - b["top"]) < 4:
                    achados.append([ip, int(a["x0"] > pg.width / 2 - 10), round(a["top"] / float(pg.height), 3), int(b["text"])])
    return sorted(achados)


def lugar_da_questao(mapa, numero, lingua):
    """[[página, coluna, altura]] onde a questão começa e, se for a última da página, também a página seguinte."""
    pos = [i for i, m in enumerate(mapa) if m[3] == numero]
    if not pos:
        return []
    # inglês vem antes de espanhol no caderno
    i = pos[min(1, len(pos) - 1)] if lingua == "espanhol" else pos[0]
    ip, col, alt, _ = mapa[i]
    ultima = i + 1 == len(mapa) or mapa[i + 1][0] != ip
    return [[ip + 1, col, alt]] + ([[ip + 2, None, None]] if ultima else [])


def em_webp(imagem, figura=False):
    """Página da prova: compactada, só para conferir. Figura: sem perda (foto, com muitas cores: quase sem)."""
    buf, imagem = io.BytesIO(), imagem.convert("RGB")
    if not figura:
        imagem.save(buf, "WEBP", quality=60)
    elif imagem.getcolors(maxcolors=4096):
        imagem.save(buf, "WEBP", lossless=True)
    else:
        imagem.save(buf, "WEBP", quality=92)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


def empacotar(prova, letra, imagens):
    """Junta as imagens em poucos arquivos img/<prova>_<letra>N.json. Devolve {nome da imagem: arquivo}."""
    onde, pacote, tamanho, n = {}, {}, 0, 1

    def fechar():
        (SITE / f"img/{prova}_{letra}{n}.json").write_text(json.dumps(pacote), encoding="utf-8")

    for nome, dado in imagens:
        if pacote and tamanho + len(dado) > PACOTE:
            fechar()
            pacote, tamanho, n = {}, 0, n + 1
        pacote[nome] = dado
        tamanho += len(dado)
        onde[nome] = f"img/{prova}_{letra}{n}.json"
    if pacote:
        fechar()
    return onde


def preparar_pdf(prova):
    """Só na primeira vez da prova: baixa o PDF, acha as questões e desenha as páginas. O registro guarda o
    resultado, então atualizar textos depois não precisa do PDF."""
    import pypdfium2
    ano, resto = prova.split("_", 1)
    extraidas = json.loads((RAIZ / "data" / "enem" / ano / f"{resto}.json").read_text(encoding="utf-8"))
    fonte = extraidas[0]["fonte"]["prova"]
    pdf = baixar(fonte, CACHE / "revisao-humana" / f"{prova}.pdf", contexto_ssl())
    mapa = mapa_do_pdf(pdf)
    usadas = {m[0] for m in mapa} | {m[0] + 1 for m in mapa}
    doc = pypdfium2.PdfDocument(str(pdf))
    paginas = empacotar(prova, "p", ((str(ip + 1), em_webp(doc[ip].render(scale=DPI / 72).to_pil()))
                                     for ip in range(len(doc)) if ip in usadas))
    return {"pdf": fonte, "mapa": mapa, "paginas": paginas}


# ---------------------------------------------------------------- gerar a página

def tipo_da_questao(q, textos):
    """Tipo para variar o sorteio (o que costuma dar problemas diferentes)."""
    if q["lingua"]:
        return "língua estrangeira"
    if any(a["figura"] for a in q["alternativas"].values()):
        return "alternativas em imagem"
    if any(b.get("estilo") == "tabela" for b in q["base"] + q["blocos"]):
        return "tabela"
    # três ou mais quebras simples no mesmo parágrafo: verso, diálogo ou lista
    if any(p.count("\n") >= 3 for t in textos for p in re.split(r"\n\s*\n", t)):
        return "versos ou lista"
    if q["imagem"] or any("img" in b for b in q["base"] + q["blocos"]):
        return "com figura"
    return "só texto"


def montar_prova(prova, banco, textos_base, avisos_verificador, registro):
    """Grava provas/<prova>.json e as figuras. Devolve as linhas do índice (uma por questão)."""
    from PIL import Image
    prefixo = prova.replace("_", "-") + "-Q"
    ids = [i for i in banco if i.startswith(prefixo)]
    if not ids:
        sys.exit(f"{prova} não está no banco (a prova precisa estar liberada e o banco, regerado).")
    fichas = {id_da_ficha(prova, k): f
              for k, f in ler_json(RAIZ / "data" / "enem" / "comentarios" / f"{prova}.json").items()}
    if prova not in registro["provas"]:
        registro["provas"][prova] = ({"pdf": None, "mapa": [], "paginas": {}} if prova.startswith("proprio_")
                                     else preparar_pdf(prova))
    reg = registro["provas"][prova]

    questoes, indice, figuras = [], [], {}  # figuras: caminho -> versão do arquivo

    def figura(caminho):
        if caminho not in figuras:
            arq = RAIZ / caminho
            if not arq.exists():
                print("AVISO: figura não encontrada:", caminho)
            figuras[caminho] = resumo(arq.read_bytes()) if arq.exists() else None
        return figuras[caminho]

    for qid in ids:
        q, f = banco[qid], fichas.get(qid)
        m = re.search(r"-Q(\d+)(?:-(\w+))?$", qid)
        numero, lingua = int(m.group(1)), m.group(2)
        lugares = lugar_da_questao(reg["mapa"], numero, lingua)
        tb = textos_base.get(q["texto_base"]) if q.get("texto_base") else None
        if tb:  # o texto compartilhado fica na página da primeira questão do grupo
            tem = {p[0] for p in lugares}
            lugares = [p for p in lugar_da_questao(reg["mapa"], tb["questoes"][0], lingua) if p[0] not in tem] + lugares
            lugares.sort(key=lambda p: p[0])
        motivos = [f"Verificador: {t}" for t in avisos_verificador.get(qid, [])]
        if f:
            motivos += [f"Auditor [{tipo}]: {t}" for tipo, t in auditar_ficha(prova, qid, f, q) or []]
        alts_img = q.get("alternativas_imagem") or {}
        pronta = {
            "id": qid, "autoral": bool(q.get("autoral")), "numero": numero, "lingua": lingua, "area": q["area"],
            "motivos": motivos,
            "base_id": q.get("texto_base") if tb else None,
            "base": [bloco_pronto(b) for b in tb["blocos"]] if tb else [],
            "blocos": [bloco_pronto(b) for b in q["blocos"]] if q.get("blocos") else [{"texto": q["enunciado"]}],
            "enunciado_solto": not q.get("blocos"),  # questão sem blocos: o texto mora em "enunciado"
            # sem blocos e com figura, a página pública mostra a questão inteira como imagem
            "imagem": {"img": q["imagem"], "dpi": 150} if q.get("imagem") and not q.get("blocos") else None,
            "alternativas": {L: {"texto": (q["alternativas"] or {}).get(L) or "",
                                 "figura": {"img": alts_img[L], "dpi": 200} if alts_img.get(L) else None} for L in "ABCDE"},
            "gabarito": "anulada" if q.get("anulada") else q.get("gabarito"),
            "habilidade": {k: q["habilidade"].get(k) for k in ("codigo", "texto")} if q.get("habilidade") else None,
            "ficha": {k: f.get(k) for k in CAMPOS_FICHA} if f else None,
            "lugares": lugares,
        }
        blocos = pronta["base"] + pronta["blocos"]
        imagens = [x["img"] for x in blocos if "img" in x] + [a["figura"]["img"] for a in pronta["alternativas"].values() if a["figura"]]
        if pronta["imagem"]:
            imagens.append(pronta["imagem"]["img"])
        # versão = <questão>-<comentário>; cada anotação dela guarda a versão que estava na tela
        versao = resumo([blocos, pronta["imagem"], pronta["alternativas"], pronta["gabarito"], [figura(i) for i in imagens]]) \
            + "-" + resumo(pronta["ficha"])
        antiga = registro["textos"].get(qid)
        mudou = "" if antiga is None else antiga[1] if antiga[0].split("-")[0] == versao.split("-")[0] else agora()
        registro["textos"][qid] = [versao, mudou]
        pronta["versao"] = versao
        questoes.append(pronta)
        indice.append({"id": qid, "numero": numero, "lingua": lingua, "area": q["area"],
                       "tipo": tipo_da_questao(pronta, [b["texto"] for b in blocos if "texto" in b]),
                       "versao": versao, "mudou": mudou, "avisos": len(motivos), "autoral": pronta["autoral"],
                       "base_id": pronta["base_id"]})
        if reg["pdf"] and not lugares:
            print("AVISO: página do PDF não encontrada:", qid)

    sem_ficha = sum(not q["ficha"] for q in questoes)
    if sem_ficha:
        print(f"AVISO: {prova}: {sem_ficha} questões sem comentário")
    onde = empacotar(prova, "f", ((c, em_webp(Image.open(RAIZ / c), True)) for c, v in figuras.items() if v))
    dados = {"prova": prova, "pdf": reg["pdf"], "dpi": DPI, "imagens": onde, "paginas": reg["paginas"], "questoes": questoes}
    (SITE / f"provas/{prova}.json").write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")
    q0 = banco[ids[0]]["prova"]
    dia = re.search(r"_D(\d)", prova)
    return {"prova": prova, "nome": q0["descricao"] + (f" · {dia.group(1)}º dia" if dia else ""),
            "ano": q0.get("ano"), "questoes": indice}


def regras_da_pagina():
    """Copia de questoes.html as funções e o CSS que desenham o texto. Assim a prévia é sempre igual à página do
    banco; se alguém renomear uma função lá, a geração para aqui em vez de mostrar outra coisa."""
    linhas = (RAIZ / "questoes.html").read_text(encoding="utf-8").split("\n")

    def trecho(inicio):
        i = next((n for n, l in enumerate(linhas) if l.startswith("  " + inicio)), None)
        if i is None:
            sys.exit(f"questoes.html não tem mais '{inicio}': ajustar regras_da_pagina() em revisao_humana.py")
        fim = i + 1
        while re.match(r"    |  [})]|$", linhas[fim]):  # continuação: recuo maior ou a chave que fecha
            fim += 1
            if linhas[fim - 1].startswith("  }"):
                break
        return "\n".join(linhas[i:fim])

    js = "\n".join(trecho(t) for t in (
        "const esc =", "const SUP =", "const SUB =", "const SUBLINHADO =", "const fmt =", "const indices =",
        "const FONTE =", "function paragrafos(", "const CLASSE_ESTILO =", "const htmlLinhas =", "function htmlBlocos(",
        "function textoComent(", "function ajustar("))
    css = "\n".join(l for l in linhas if re.match(r"\.(enunciado|b-|figura\.recorte|alt-img)", l))
    return js, css


def gerar(provas):
    registro = ler_json(REGISTRO) or {"provas": {}, "textos": {}, "arquivos": {}}
    todas = list(dict.fromkeys([*registro["provas"], *provas]))
    if not todas:
        sys.exit("Nenhuma prova no ar ainda: diga qual gerar.")
    shutil.rmtree(SITE, ignore_errors=True)
    (SITE / "provas").mkdir(parents=True)
    (SITE / "img").mkdir()
    banco, textos_base = ler_banco()
    avisos = {}
    for linha in anomalias():
        qid, _, texto = linha.partition(": ")
        avisos.setdefault(qid, []).append(texto)

    registro["textos"] = {i: v for i, v in registro["textos"].items() if i in banco}
    indice = {"gerado": agora(), "provas": [montar_prova(p, banco, textos_base, avisos, registro) for p in todas]}
    indice["decisoes"] = {i: d for p in todas for i, d in ler_json(arquivo_decisoes(p)).get(p, {}).items() if i in banco}
    (SITE / "indice.json").write_text(json.dumps(indice, ensure_ascii=False), encoding="utf-8")
    js, css = regras_da_pagina()
    (SITE / "index.html").write_text(MODELO.read_text(encoding="utf-8").replace("/*REGRAS_JS*/", js).replace("/*REGRAS_CSS*/", css),
                                     encoding="utf-8")

    # o que mudou em relação ao que está no ar (a data de geração não conta como mudança)
    antes = registro["arquivos"]
    novos = {str(a.relative_to(SITE)): resumo({**indice, "gerado": ""} if a.name == "indice.json" else a.read_bytes())
             for a in sorted(SITE.rglob("*.json")) + [SITE / "index.html"]}
    # pacotes de páginas do PDF que não foram redesenhados agora continuam no ar
    paginas = {a for r in registro["provas"].values() for a in r["paginas"].values()}
    novos.update({a: v for a, v in antes.items() if a in paginas and a not in novos})
    publicar = [a for a, v in novos.items() if antes.get(a) != v]
    registro["arquivos"] = dict(sorted(novos.items()))
    gravar_json(SITE.parent / "revisao-online-registro.json", registro, None)
    for p in indice["provas"]:
        print(f"{p['prova']}: {len(p['questoes'])} questões, {sum(q['avisos'] > 0 for q in p['questoes'])} com aviso automático")
    print(f"{len(novos)} arquivos no ar (limite 511). PUBLICAR ({len(publicar)}), pasta {SITE}:")
    for a in publicar:
        print(f"  {a}  ({(SITE / a).stat().st_size / 1e6:.2f} MB)")
    sobrando = [a for a in antes if a not in novos]
    if sobrando:
        print("REMOVER do ar:", ", ".join(sobrando))


def publicado():
    novo = SITE.parent / "revisao-online-registro.json"
    if not novo.exists():
        sys.exit("Rode 'gerar' antes.")
    r = ler_json(novo)
    # uma questão por linha, para o git mostrar bem o que mudou
    partes = [f'"provas": {json.dumps(r["provas"], ensure_ascii=False)}',
              '"textos": {\n' + ",\n".join(f"{json.dumps(i)}: {json.dumps(v)}" for i, v in r["textos"].items()) + "\n}",
              f'"arquivos": {json.dumps(r["arquivos"], indent=1)}']
    REGISTRO.write_text("{" + ",\n".join(partes) + "}\n", encoding="utf-8")
    print(f"{REGISTRO.relative_to(RAIZ)} atualizado: fazer commit dele.")


# ---------------------------------------------------------------- receber, guardar e aplicar

CAMPO = re.compile(r"base:\d+|bloco:\d+|enunciado|alt:[A-E]|ficha:(enunciado|correta|dica|resposta|erros|analise"
                   r"|distratores\.[A-E]|professor\.(analise|em_sala|atualidades))")


def item_valido(x):
    """Um parágrafo {texto, estilo} ou uma figura {img, dpi} ou {corte: {p, x, y, w, h}}, com ajuste opcional."""
    if "texto" in x:
        return isinstance(x["texto"], str) and x.get("estilo") in (None, "titulo", "centro", "fonte", "legenda", "tabela", "linhas", "nota")
    a, c = x.get("ajuste") or {}, x.get("corte")
    if any(k not in ("brilho", "contraste", "nitidez") or not -100 <= v <= 100 for k, v in a.items()):
        return False
    if c:
        return isinstance(c["p"], int) and 0 <= c["x"] < c["x"] + c["w"] <= 1.001 and 0 <= c["y"] < c["y"] + c["h"] <= 1.001
    return isinstance(x.get("img"), str)


def figuras_de(itens):
    """Arquivos de imagem citados: o conserto só pode usar os que a questão já tinha."""
    return {x["img"] for x in itens if x and x.get("img")}


def validar_registro(qid, d, prefixo):
    ok = (re.fullmatch(re.escape(prefixo) + r"\d{3}(-(ingles|espanhol))?", qid)
          and d.get("decisao") in ("aprovado", "problema", None)
          and all(CAMPO.fullmatch(c) and isinstance(v.get("antes"), str) and isinstance(v.get("depois"), str)
                  for c, v in (d.get("correcoes") or {}).items())
          and all(c in ("base", "bloco") and all(item_valido(x) for x in v["antes"] + v["depois"])
                  and figuras_de(v["depois"]) <= figuras_de(v["antes"]) for c, v in (d.get("trechos") or {}).items())
          and all(re.fullmatch("alt:[A-E]", c) and all(x is None or "texto" not in x and item_valido(x) for x in (v["antes"], v["depois"]))
                  and figuras_de([v["depois"]]) <= figuras_de([v["antes"]]) for c, v in (d.get("figuras") or {}).items())
          and (not d.get("excluir") or qid.startswith("proprio-")))  # só questão de autoria pode ser excluída
    if not ok:
        sys.exit(f"Registro inválido em {qid}. Nada foi gravado.")


def vazio(d):
    return not any(d.get(k) for k in ("decisao", "nota", "correcoes", "trechos", "figuras", "bordas", "excluir"))


def guardar(prova, decisoes):
    """Junta as decisões às já registradas (a mesma questão é substituída) e aplica as correções."""
    if not re.fullmatch(r"(\d{4}|proprio)_[\w-]+", prova):
        sys.exit(f"Nome de prova inválido: {prova!r}")
    for qid, d in decisoes.items():
        validar_registro(qid, d, prova.replace("_", "-") + "-Q")
    destino = arquivo_decisoes(prova)
    tudo = ler_json(destino)
    da_prova = tudo.setdefault(prova, {})
    da_prova.update(decisoes)
    tudo[prova] = dict(sorted((i, d) for i, d in da_prova.items() if not vazio(d)))
    DECISOES.mkdir(parents=True, exist_ok=True)
    gravar_json(destino, tudo, 1)
    ds = tudo[prova].values()
    print(f"{destino.relative_to(RAIZ)}: {sum(d.get('decisao') == 'aprovado' for d in ds)} aprovadas, "
          f"{sum(d.get('decisao') == 'problema' for d in ds)} com problema")
    aplicar(prova)


def documentos(arquivo):
    """Documentos de um arquivo salvo pelo db_list: qualquer objeto com 'id' e 'data', em qualquer nível."""
    texto, achados, i = Path(arquivo).read_text(encoding="utf-8"), [], 0

    def catar(x):
        if isinstance(x, dict) and isinstance(x.get("id"), str) and isinstance(x.get("data"), dict):
            achados.append((x["id"], x["data"]))
        elif isinstance(x, (dict, list)):
            for y in x.values() if isinstance(x, dict) else x:
                catar(y)

    while (m := re.compile(r"[{\[]").search(texto, i)):  # o arquivo pode ter um JSON só ou um por linha
        try:
            x, i = json.JSONDecoder().raw_decode(texto, m.start())
            catar(x)
        except json.JSONDecodeError:
            i = m.start() + 1
    return achados


def receber(arquivos):
    por_prova, problemas = {}, ler_json(PROBLEMAS)
    textos, chegaram = ler_json(REGISTRO).get("textos", {}), []
    for qid, d in (x for a in arquivos for x in documentos(a)):
        if "situacao" in d and "exemplos" in d:
            problemas[qid] = d
            chegaram.append(qid)
        elif "decisao" in d and re.search(r"-Q\d{3}", qid):
            prova = d.get("prova") or ""
            guardada = ler_json(arquivo_decisoes(prova)).get(prova, {}).get(qid)
            # a que está no repositório vale se for da mesma hora ou mais nova (ex.: recorte já refeito)
            if not guardada or d.get("data", "") > guardada.get("data", ""):
                if guardada or not vazio(d):
                    por_prova.setdefault(prova, {})[qid] = d
    if chegaram:
        gravar_json(PROBLEMAS, dict(sorted(problemas.items(), key=lambda x: x[1].get("criado", ""))), 1)
    abertos = [(i, p) for i, p in problemas.items() if p["situacao"] == "aberto"]
    print(f"PROBLEMAS GERAIS ABERTOS: {len(abertos)}")
    for i, p in abertos:
        print(f"\n[{i}]{' (VOLTOU: ela conferiu e ainda acontece)' if p.get('voltou') else ''} {p['texto']}")
        for e in p["exemplos"]:
            atual = (textos.get(e["id"]) or ["?"])[0].split("-")[0]
            print(f"   exemplo {e['id']}" + ("" if atual == e["versao"].split("-")[0] else "  <- o texto mudou depois que ela viu: conferir se ainda acontece"))
    print(f"\nDECISÕES NOVAS: {sum(map(len, por_prova.values()))}")
    for prova, ds in por_prova.items():
        guardar(prova, ds)


def trocar(dono, chave, c, onde, resultado):
    """Troca dono[chave] só se o texto ainda for o que ela viu na página. Devolve True se trocou."""
    atual = dono.get(chave) if isinstance(dono, dict) else dono[chave]
    if atual == c["depois"] or (atual or "") == c["depois"]:
        resultado["ja"].append(onde)
        return False
    if (atual or "") != c["antes"]:
        resultado["conflito"].append(onde)
        return False
    dono[chave] = c["depois"]
    resultado["feito"].append(onde)
    return True


def corrigir_enem(qid, campo, c, banco, textos_base, edicoes, resultado):
    """Grava a correção em edicoes.json, somando ao que a sessão de correção já tinha editado ali."""
    tipo, _, resto = campo.partition(":")
    q, onde = banco[qid], f"{qid} {campo}"
    alvo = q["texto_base"] if tipo == "base" else qid
    if tipo in ("base", "bloco"):
        blocos = (textos_base[alvo] if tipo == "base" else q)["blocos"] or []
        i = int(resto)
        # correção antiga já gravada: o script de formatação pode ter dividido o bloco ou posto negrito depois
        letras = lambda t: "".join(x for x in t if x.isalnum())
        if c["antes"] != (blocos[i].get("texto") if i < len(blocos) else None) \
                and letras(c["depois"]) in letras("".join(b.get("texto") or "" for b in blocos)):
            return resultado["ja"].append(onde)
        if i >= len(blocos) or blocos[i]["tipo"] != "texto":
            return resultado["conflito"].append(onde)
        if not trocar(blocos[i], "texto", c, onde, resultado):
            return
        novos = {"blocos": blocos}
    elif tipo == "alt":
        if not trocar(q["alternativas"], resto, c, onde, resultado):
            return
        novos = {"alternativas": q["alternativas"]}
    else:
        if not trocar(q, "enunciado", c, onde, resultado):
            return
        novos = {"enunciado": q["enunciado"]}
    reg = edicoes.setdefault(alvo, {"campos": {}})
    campos = reg.setdefault("campos", {})
    # enunciado já editado à mão (usado na busca) não acompanha os blocos sozinho
    if tipo == "bloco" and "enunciado" in campos:
        if c["antes"] in campos["enunciado"]:
            campos["enunciado"] = campos["enunciado"].replace(c["antes"], c["depois"], 1)
        else:
            resultado["aviso"].append(f"{qid}: conferir o campo 'enunciado' em edicoes.json (a busca usa esse texto)")
    anotar_edicao(edicoes, alvo, novos)


# ---- consertos com formatação e figura

def limpo(x):
    """Sem as chaves vazias, para comparar o que veio da página com o que está no banco."""
    if isinstance(x, dict):
        return {k: limpo(v) for k, v in x.items() if v is not None}
    return [limpo(v) for v in x] if isinstance(x, list) else x


def pdf_da_prova(prova):
    import pypdfium2
    fonte = ler_json(REGISTRO)["provas"][prova]["pdf"]
    return pypdfium2.PdfDocument(str(baixar(fonte, CACHE / "revisao-humana" / f"{prova}.pdf", contexto_ssl())))


def recorte_do_pdf(doc, corte, dpi):
    pg = doc[corte["p"] - 1]
    larg, alt = pg.get_size()
    # crop: quanto tirar de cada lado (esquerda, embaixo, direita, em cima), em pontos
    lados = (corte["x"] * larg, (1 - corte["y"] - corte["h"]) * alt, (1 - corte["x"] - corte["w"]) * larg, corte["y"] * alt)
    return pg.render(scale=dpi / 72, crop=tuple(max(0, v) for v in lados)).to_pil().convert("RGB")


def achar_no_pdf(doc, imagem, paginas):
    """Lugar da figura no PDF: compara o recorte de 200 dpi com a página desenhada em 200 dpi (correlação por FFT).
    Devolve o corte, ou None se nenhum lugar bater quase ponto a ponto."""
    import numpy as np
    alvo = np.asarray(imagem.convert("L"), float)
    a, melhor = 255 - alvo, (0, None)
    for p in paginas:
        pag = 255 - np.asarray(doc[p - 1].render(scale=200 / 72).to_pil().convert("L"), float)
        (H, W), (h, w) = pag.shape, a.shape
        if h > H or w > W:
            continue
        tam = (H, W)
        cruz = np.fft.irfft2(np.fft.rfft2(pag, tam) * np.conj(np.fft.rfft2(a, tam)), tam)[:H - h + 1, :W - w + 1]
        s = np.pad(np.cumsum(np.cumsum(pag ** 2, 0), 1), ((1, 0), (1, 0)))
        soma = s[h:, w:] - s[:-h, w:] - s[h:, :-w] + s[:-h, :-w]
        # semelhança de 0 a 1 em cada posição (1 = igual); traço fino deslocado menos de um ponto dá perto de 0,9
        nota = cruz / np.sqrt(np.maximum(soma, 1) * (a ** 2).sum() + 1)
        y, x = np.unravel_index(nota.argmax(), nota.shape)
        if nota[y, x] > melhor[0]:
            melhor = (nota[y, x], {"p": p, "x": max(0, x - 1) / W, "y": max(0, y - 1) / H,
                                        "w": min(W - x, w + 2) / W, "h": min(H - y, h + 2) / H})
    return melhor[1] if melhor[0] > SEMELHANCA else None


def ajustar_imagem(im, a):
    """Mesma conta de ajustar() em questoes.html: brilho e contraste por tabela, nitidez pelos vizinhos."""
    from PIL import ImageFilter
    if a.get("brilho") or a.get("contraste"):
        c = a.get("contraste", 0) * 2.55
        f = 259 * (c + 255) / (255 * (259 - c))
        im = im.point([max(0, min(255, round(f * (v - 128) + 128 + a.get("brilho", 0) * 2.55))) for v in range(256)] * 3)
    if a.get("nitidez"):
        k = a["nitidez"] / 100 * 1.5
        im = im.filter(ImageFilter.Kernel((3, 3), (0, -k, 0, -k, 1 + 4 * k, -k, 0, -k, 0), scale=1))
    return im


class Figuras:
    """Faz os arquivos novos das figuras de uma prova. O nome leva _ed1, _ed2...: nenhum arquivo é sobrescrito."""

    def __init__(self, prova):
        self.prova, self.doc, self.novos, self.falhas = prova, None, [], []

    def fazer(self, qid, x, parte):
        """{img, dpi} pronto para o banco. Figura sem corte, ajuste ou refazer volta como está."""
        from PIL import Image
        corte, dpi = x.get("corte"), DPI_ALTERNATIVA if parte.startswith("alt") else DPI_FIGURA
        if not corte and not x.get("ajuste") and not x.get("refazer"):
            return {"img": x["img"], "dpi": x.get("dpi", 200)}
        if (corte or x.get("refazer")) and not self.doc:
            self.doc = pdf_da_prova(self.prova)
        if not corte and x.get("refazer"):
            numero, lingua = re.search(r"-Q(\d+)(?:-(\w+))?$", qid).groups()
            lugares = lugar_da_questao(ler_json(REGISTRO)["provas"][self.prova]["mapa"], int(numero), lingua)
            corte = achar_no_pdf(self.doc, Image.open(RAIZ / x["img"]), [p for p, *_ in lugares if p <= len(self.doc)])
            if not corte:
                self.falhas.append(f"{qid}: não achei {x['img']} no PDF para refazer; recortar à mão")
        if corte:
            im = recorte_do_pdf(self.doc, corte, dpi)
        else:
            im, dpi = Image.open(RAIZ / x["img"]).convert("RGB"), x.get("dpi", 200)
        im = ajustar_imagem(im, x.get("ajuste") or {})
        ano, resto = self.prova.split("_", 1)
        base = f"data/enem/{ano}/img/blocos/{resto}_{qid[len(self.prova) + 1:].replace('-', '_')}_{parte}_ed"
        n = next(n for n in range(1, 999) if not (RAIZ / f"{base}{n}.png").exists())
        im.save(RAIZ / f"{base}{n}.png", optimize=True)
        self.novos.append(f"{base}{n}.png")
        return {"img": f"{base}{n}.png", "dpi": dpi}


def blocos_novos(qid, c, atuais, figuras):
    """Lista de blocos do banco a partir do que ela deixou na página. Bloco que não mudou é o mesmo de antes."""
    sobra, novos = list(atuais), []
    for i, x in enumerate(c["depois"]):
        igual = next((b for b in sobra if limpo(bloco_pronto(b)) == limpo(x)), None)
        if igual:
            sobra.remove(igual)
            novos.append(igual)
        elif "texto" in x:
            novos.append({"tipo": "texto", "texto": x["texto"], "estilo": x.get("estilo") or "normal"})
        else:
            f = figuras.fazer(qid, x, f"b{i}")
            antigo = next((b for b in sobra if x.get("img") and b.get("imagem") == x["img"]), {"motivo": "figura"})
            novos.append({**antigo, "tipo": "figura", "imagem": f["img"], "dpi": f["dpi"]})
    return novos


def anotar_edicao(edicoes, alvo, novos):
    reg = edicoes.setdefault(alvo, {"campos": {}})
    reg.setdefault("campos", {}).update(novos)
    reg["atualizado"] = datetime.date.today().isoformat()
    if "corrigida na revisão humana" not in (reg.get("nota") or ""):
        reg["nota"] = "; ".join(x for x in (reg.get("nota"), "corrigida na revisão humana") if x)
    return reg


def corrigir_estrutura(qid, d, banco, textos_base, edicoes, figuras, resultado):
    """Consertos que mexem na lista de parágrafos e figuras ou na figura de uma alternativa."""
    q = banco[qid]
    for prefixo, c in (d.get("trechos") or {}).items():
        onde, alvo = f"{qid} {'texto compartilhado' if prefixo == 'base' else 'enunciado'}", q.get("texto_base") if prefixo == "base" else qid
        if c.get("aplicado"):
            resultado["ja"].append(onde)
            continue
        dono = textos_base.get(alvo) if prefixo == "base" else q
        atuais = dono and (dono.get("blocos") or [{"tipo": "texto", "texto": q["enunciado"]}])
        if not dono or limpo([bloco_pronto(b) for b in atuais]) != limpo(c["antes"]):
            resultado["conflito"].append(onde)
            continue
        if prefixo == "bloco" and not q.get("blocos") and q.get("imagem"):
            resultado["aviso"].append(f"{qid}: aparecia como imagem inteira e passa a aparecer como texto")
        dono["blocos"] = blocos_novos(qid, c, atuais, figuras)
        reg = anotar_edicao(edicoes, alvo, {"blocos": dono["blocos"]})
        if "enunciado" in reg["campos"]:  # texto corrido usado na busca
            reg["campos"]["enunciado"] = re.sub(r"\*\*|__|\+\+", "", "\n\n".join(b["texto"] for b in dono["blocos"] if b["tipo"] == "texto"))
        # recortes antigos por posição já estão dentro dos blocos; se ficassem, trocariam a figura errada
        reg["recortes"] = {k: v for k, v in (reg.get("recortes") or {}).items() if not re.fullmatch(r"b\d+", k)}
        c["aplicado"] = True
        resultado["feito"].append(onde)
    for chave, c in (d.get("figuras") or {}).items():
        L, onde, atual = chave[4:], f"{qid} figura da alternativa {chave[4:]}", dict(q.get("alternativas_imagem") or {})
        if c.get("aplicado"):
            resultado["ja"].append(onde)
            continue
        if atual.get(L) != (c["antes"] or {}).get("img"):
            resultado["conflito"].append(onde)
            continue
        if c["depois"]:
            atual[L] = figuras.fazer(qid, c["depois"], f"alt{L}")["img"]
        else:
            atual.pop(L)
        q["alternativas_imagem"] = atual
        reg = anotar_edicao(edicoes, qid, {"alternativas_imagem": atual})
        reg["recortes"] = {k: v for k, v in (reg.get("recortes") or {}).items() if not k.startswith("alt-")}
        c["aplicado"] = True
        resultado["feito"].append(onde)
    for alvo in (qid, q.get("texto_base")):
        if alvo in edicoes and not edicoes[alvo].get("recortes", True):
            del edicoes[alvo]["recortes"]


def corrigir_autoral(qid, campo, c, colecao, resultado):
    tipo, _, resto = campo.partition(":")
    onde = f"{qid} {campo}"
    q = next(x for x in colecao["questoes"] if x["numero"] == int(qid[-3:]))
    if tipo == "alt":
        return trocar(q["alternativas"], resto, c, onde, resultado)
    if tipo == "base":  # no banco, o título do estímulo vira o primeiro bloco
        t, i = colecao["textos"][q["texto_base"]], int(resto)
        if t.get("titulo"):
            if i == 0:
                return trocar(t, "titulo", c, onde, resultado)
            i -= 1
        return trocar(t["blocos"][i], "texto", c, onde, resultado) if t.get("blocos") else trocar(t, "texto", c, onde, resultado)
    if q.get("blocos"):
        return trocar(q["blocos"][int(resto)], "texto", c, onde, resultado)
    return trocar(q, "enunciado", c, onde, resultado)


def corrigir_ficha(qid, campo, c, fichas, resultado):
    f = fichas.get(qid)
    if not f:
        return resultado["conflito"].append(f"{qid} {campo} (sem ficha)")
    *pais, ultimo = campo.removeprefix("ficha:").split(".")
    dono = f.get(pais[0]) if pais else f
    if dono is None:
        return resultado["conflito"].append(f"{qid} {campo}")
    trocar(dono, ultimo, c, f"{qid} {campo}", resultado)


def rodar(script):
    r = subprocess.run([sys.executable, str(RAIZ / "scripts" / script)], cwd=RAIZ, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"{script} falhou. Desfazer com git checkout antes de continuar.\n{r.stdout[-3000:]}{r.stderr[-2000:]}")


def aplicar(prova):
    decisoes = ler_json(arquivo_decisoes(prova)).get(prova, {})
    # o banco precisa estar em dia com as edições das outras sessões, senão a gravação as desfaria
    rodar("gerar_banco.py")
    banco, textos_base = ler_banco()
    autoral = prova.startswith("proprio_")
    arq_fichas = RAIZ / "data" / "enem" / "comentarios" / f"{prova}.json"
    arq_edicoes = RAIZ / "data" / "enem" / "edicoes" / "edicoes.json"
    arq_colecao = RAIZ / "data" / "proprias" / f"{prova.removeprefix('proprio_')}.json"
    por_chave, edicoes = ler_json(arq_fichas), ler_json(arq_edicoes)
    colecao = ler_json(arq_colecao) if autoral else None
    fichas = {id_da_ficha(prova, k): f for k, f in por_chave.items()}
    originais = [json.dumps(x, ensure_ascii=False) for x in (por_chave, edicoes, colecao)]

    resultado = {"feito": [], "ja": [], "conflito": [], "aviso": []}
    figuras = Figuras(prova)
    for qid, d in decisoes.items():
        if qid not in banco:
            if not d.get("excluir"):
                resultado["conflito"].append(f"{qid} (não está no banco)")
            continue
        if autoral and d.get("excluir"):
            num = int(qid[-3:])
            colecao["questoes"] = [q for q in colecao["questoes"] if q["numero"] != num]
            por_chave.pop(str(num), None)
            resultado["feito"].append(f"{qid} EXCLUÍDA")
            continue
        for campo, c in (d.get("correcoes") or {}).items():
            if campo.startswith("ficha:"):
                corrigir_ficha(qid, campo, c, fichas, resultado)
            elif autoral:
                corrigir_autoral(qid, campo, c, colecao, resultado)
            else:
                corrigir_enem(qid, campo, c, banco, textos_base, edicoes, resultado)
        if autoral and any(not c.get("aplicado") for k in ("trechos", "figuras") for c in (d.get(k) or {}).values()):
            resultado["aviso"].append(f"{qid}: questão de autoria: passar à mão o conserto de 'trechos'/'figuras' para {arq_colecao.name}")
        elif not autoral:
            corrigir_estrutura(qid, d, banco, textos_base, edicoes, figuras, resultado)
    if autoral:  # estímulo que ficou sem nenhuma questão sai junto
        usados = {q.get("texto_base") for q in colecao["questoes"]}
        colecao["textos"] = {t: v for t, v in colecao["textos"].items() if t in usados}

    # só regrava o que mudou, no mesmo formato de cada arquivo
    mudou = [json.dumps(x, ensure_ascii=False) != o for x, o in zip((por_chave, edicoes, colecao), originais)]
    if mudou[0]:
        gravar_json(arq_fichas, por_chave, 1)
    if mudou[1]:
        gravar_json(arq_edicoes, edicoes, 2)
    if mudou[2]:
        gravar_json(arq_colecao, colecao, 1)
    if any(mudou):
        rodar("gerar_banco.py")
        rodar("comentarios.py")  # valida as fichas e gera os .js que a página pública lê
        # o que ficou no banco é mesmo o que ela pediu? (o script de formatação roda depois das edições)
        novo, novos_textos = ler_banco()
        for qid, d in decisoes.items():
            for prefixo in (d.get("trechos") or {}) if qid in banco and not autoral else ():
                alvo = banco[qid].get("texto_base") if prefixo == "base" else qid
                a, b = ((textos_base, novos_textos) if prefixo == "base" else (banco, novo))
                if limpo([bloco_pronto(x) for x in a[alvo]["blocos"]]) != limpo([bloco_pronto(x) for x in b[alvo]["blocos"]]):
                    resultado["aviso"].append(f"{alvo}: o banco gerado ficou diferente do conserto dela; conferir")
    if any(c.get("aplicado") for d in decisoes.values() for k in ("trechos", "figuras") for c in (d.get(k) or {}).values()):
        tudo = ler_json(arquivo_decisoes(prova))
        tudo[prova] = decisoes
        gravar_json(arquivo_decisoes(prova), tudo, 1)
    resultado["aviso"] += figuras.falhas

    print(f"gravadas agora: {len(resultado['feito'])} | já estavam: {len(resultado['ja'])} | "
          f"CONFLITOS (não gravadas): {len(resultado['conflito'])}")
    for rotulo in ("feito", "conflito", "aviso"):
        for x in resultado[rotulo]:
            print(f"  {rotulo}: {x}")
    if figuras.novos:
        print("  FIGURAS NOVAS (conferir uma a uma e pôr no commit):", *figuras.novos, sep="\n    ")
    for qid, d in decisoes.items():
        for b in (d.get("bordas") or {}).values():
            if b.get("situacao") != "refeita":
                print(f"  RECORTAR DE NOVO: {qid} {b.get('imagem')}: {b.get('nota') or '(sem descrição)'}")


if __name__ == "__main__":
    comando, resto = (sys.argv[1:] or [""])[0], sys.argv[2:]
    if comando == "gerar":
        gerar(resto)
    elif comando == "publicado" and not resto:
        publicado()
    elif comando == "receber" and resto:
        receber(resto)
    elif comando == "aplicar" and len(resto) == 1:
        aplicar(resto[0])
    else:
        sys.exit(__doc__)

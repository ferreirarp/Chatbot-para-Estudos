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
      (docs/revisao-humana/<ano>.json), e aplica as correções de texto
  python3 scripts/revisao_humana.py aplicar 2013_regular_D1_CD1
      aplica de novo as correções já guardadas (ex.: um lote antigo de fichas desfez alguma)

Onde cada correção é gravada:
  texto da questão do ENEM  -> data/enem/edicoes/edicoes.json (o banco é gerado de novo)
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
    return {"texto": b["texto"], "estilo": b.get("estilo")}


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


def em_webp(imagem):
    buf = io.BytesIO()
    imagem.convert("RGB").save(buf, "WEBP", quality=60)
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
    onde = empacotar(prova, "f", ((c, em_webp(Image.open(RAIZ / c))) for c, v in figuras.items() if v))
    dados = {"prova": prova, "pdf": reg["pdf"], "imagens": onde, "paginas": reg["paginas"], "questoes": questoes}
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
        "function textoComent("))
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


def validar_registro(qid, d, prefixo):
    ok = (re.fullmatch(re.escape(prefixo) + r"\d{3}(-(ingles|espanhol))?", qid)
          and d.get("decisao") in ("aprovado", "problema", None)
          and all(CAMPO.fullmatch(c) and isinstance(v.get("antes"), str) and isinstance(v.get("depois"), str)
                  for c, v in (d.get("correcoes") or {}).items())
          and (not d.get("excluir") or qid.startswith("proprio-")))  # só questão de autoria pode ser excluída
    if not ok:
        sys.exit(f"Registro inválido em {qid}. Nada foi gravado.")


def vazio(d):
    return not any(d.get(k) for k in ("decisao", "nota", "correcoes", "bordas", "excluir"))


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
    campos.update(novos)
    reg["atualizado"] = datetime.date.today().isoformat()
    if "corrigida na revisão humana" not in (reg.get("nota") or ""):
        reg["nota"] = "; ".join(x for x in (reg.get("nota"), "corrigida na revisão humana") if x)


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

    print(f"gravadas agora: {len(resultado['feito'])} | já estavam: {len(resultado['ja'])} | "
          f"CONFLITOS (não gravadas): {len(resultado['conflito'])}")
    for rotulo in ("feito", "conflito", "aviso"):
        for x in resultado[rotulo]:
            print(f"  {rotulo}: {x}")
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

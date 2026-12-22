#!/usr/bin/env python3
"""Página da revisão humana (Roberta), antes de publicar uma prova.

Uso:
  python3 scripts/revisao_humana.py gerar 2013_regular_D1_CD1
      cria .cache/revisao-humana/revisao_<prova>.html (fora do git; abrir no navegador).
      Questões de autoria: gerar proprio_biologia-banco-200
  python3 scripts/revisao_humana.py guardar decisoes_<prova>.json
      junta o arquivo baixado da página em docs/revisao-humana/<ano>.json e aplica as correções
  python3 scripts/revisao_humana.py aplicar 2013_regular_D1_CD1
      aplica de novo as correções já guardadas (ex.: um lote antigo de fichas desfez alguma)

Na página: primeiro o que o auditor da habilidade e o verificador apontaram, depois 5 sorteadas e
por fim o resto da prova (opcional).

Onde cada correção é gravada:
  texto da questão do ENEM  -> data/enem/edicoes/edicoes.json (o banco é gerado de novo)
  questão de autoria        -> data/proprias/<colecao>.json (corrigir ou excluir)
  comentário                -> data/enem/comentarios/<prova>.json
Cada correção leva o texto de antes: se ele mudou no repositório nesse meio-tempo (outra sessão), a
correção NÃO é gravada e aparece como conflito.
"""
import base64
import datetime
import io
import json
import random
import re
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
PAGINAS = RAIZ / ".cache" / "revisao-humana"
AMOSTRA = 5
DPI = 130


def ler_banco():
    """Questões e textos-base de data/banco_questoes.js (cada 'window.NOME = {...}' é um JSON)."""
    js = (RAIZ / "data" / "banco_questoes.js").read_text(encoding="utf-8")

    def variavel(nome):
        i = js.index(f"window.{nome} = ") + len(f"window.{nome} = ")
        return json.JSONDecoder().raw_decode(js[i:])[0]

    return {q["id"]: q for q in variavel("BANCO_QUESTOES")}, variavel("TEXTOS_BASE")


def embutir(caminho):
    """Imagem do repositório virando texto dentro do HTML (data URI), para a página ser um arquivo só."""
    arq = RAIZ / caminho
    return "data:image/png;base64," + base64.b64encode(arq.read_bytes()).decode() if arq.exists() else None


def imagem_pronta(caminho):
    return {"img": embutir(caminho), "caminho": caminho}


def blocos_prontos(blocos):
    return [imagem_pronta(b["imagem"]) if b["tipo"] == "figura" else {"texto": b["texto"], "estilo": b.get("estilo")}
            for b in blocos]


def arquivo_decisoes(prova):
    return DECISOES / f"{prova.split('_')[0]}.json"  # 2013.json, proprio.json


def ler_json(arq):
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}


def gravar_json(arq, dados, indent):
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")


def mapa_do_pdf(pdf):
    """Lista de (página, número) de cada cabeçalho 'QUESTÃO N', na ordem de leitura (coluna, depois altura)."""
    import pdfplumber
    achados = []
    with pdfplumber.open(pdf) as doc:
        for ip, pg in enumerate(doc.pages):
            ws = pg.extract_words()
            for a, b in zip(ws, ws[1:]):
                # maiúscula no Q e número na mesma linha: descarta "questão" no meio de uma frase
                if re.match(r"Q(?i:uest[ãa]o)$", a["text"]) and b["text"].isdigit() and abs(a["top"] - b["top"]) < 4:
                    achados.append((ip, a["x0"] > pg.width / 2 - 10, a["top"], int(b["text"])))
    return [(ip, n) for ip, _, _, n in sorted(achados)]


def paginas_da_questao(mapa, numero, lingua):
    """Página onde a questão começa e, se ela for a última da página, também a seguinte (pode continuar lá)."""
    pos = [i for i, (_, n) in enumerate(mapa) if n == numero]
    if not pos:
        return []
    # inglês vem antes de espanhol no caderno
    i = pos[min(1, len(pos) - 1)] if lingua == "espanhol" else pos[0]
    ip = mapa[i][0]
    ultima = i + 1 == len(mapa) or mapa[i + 1][0] != ip
    return [ip, ip + 1] if ultima else [ip]


def desenhar_paginas(pdf, indices):
    import pypdfium2
    doc = pypdfium2.PdfDocument(str(pdf))
    saida = {}
    for ip in sorted(indices):
        if ip < len(doc):
            buf = io.BytesIO()
            doc[ip].render(scale=DPI / 72).to_pil().convert("RGB").save(buf, "JPEG", quality=70)
            saida[ip + 1] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    return saida


def gerar(prova):
    banco, textos_base = ler_banco()
    prefixo = prova.replace("_", "-") + "-Q"
    ids = [i for i in banco if i.startswith(prefixo)]
    if not ids:
        sys.exit(f"{prova} não está no banco (a prova precisa estar liberada e o banco, regerado).")

    arq = RAIZ / "data" / "enem" / "comentarios" / f"{prova}.json"
    fichas = {id_da_ficha(prova, k): f for k, f in json.loads(arq.read_text(encoding="utf-8")).items()} if arq.exists() else {}

    # 1. motivos: o que o auditor e o verificador apontaram
    motivos = {}
    for linha in anomalias():
        qid, _, texto = linha.partition(": ")
        if qid in banco and qid in ids:
            motivos.setdefault(qid, []).append(f"Verificador: {texto}")
    for qid, f in fichas.items():
        if qid in ids:
            for tipo, texto in auditar_ficha(prova, qid, f, banco[qid]) or []:
                motivos.setdefault(qid, []).append(f"Auditor [{tipo}]: {texto}")
    apontadas = [i for i in ids if i in motivos]

    # 2. amostra: ordem sorteada fixa (a semente é o nome da prova), então gerar de novo repete o sorteio
    #    (as já excluídas entram na conta para o sorteio das outras não mudar)
    decisoes = ler_json(arquivo_decisoes(prova)).get(prova, {})
    ordem = sorted(set(ids) | {i for i, d in decisoes.items() if d.get("excluir")})
    random.Random(prova).shuffle(ordem)
    amostra = [i for i in ordem if i in ids and i not in motivos][:AMOSTRA]

    # 3. imagens das páginas do PDF do INEP
    #    (questões de autoria não têm PDF)
    fonte, pdf, mapa = None, None, []
    if not prova.startswith("proprio_"):
        ano, resto = prova.split("_", 1)
        extraidas = json.loads((RAIZ / "data" / "enem" / ano / f"{resto}.json").read_text(encoding="utf-8"))
        fonte = extraidas[0]["fonte"]["prova"]
        pdf = baixar(fonte, CACHE / "revisao-humana" / f"{prova}.pdf", contexto_ssl())
        mapa = mapa_do_pdf(pdf)

    questoes, usadas = [], set()
    grupos = [("apontadas", apontadas), ("amostra", amostra),
              ("resto", [i for i in ids if i not in motivos and i not in amostra])]
    for grupo, qid in [(g, i) for g, lista in grupos for i in lista]:
        q = banco[qid]
        m = re.search(r"-Q(\d+)(?:-(\w+))?$", qid)
        numero, lingua = int(m.group(1)), m.group(2)
        pags = paginas_da_questao(mapa, numero, lingua)
        tb = textos_base.get(q["texto_base"]) if q.get("texto_base") else None
        if tb:  # o texto compartilhado fica na página da primeira questão do grupo
            pags = sorted(set(pags) | set(paginas_da_questao(mapa, tb["questoes"][0], lingua)))
        usadas |= set(pags)
        f = fichas.get(qid)
        questoes.append({
            "id": qid, "grupo": grupo, "autoral": bool(q.get("autoral")), "numero": numero, "lingua": lingua, "area": q["area"],
            "motivos": motivos.get(qid, []),
            "base_id": q.get("texto_base") if tb else None,
            "base": blocos_prontos(tb["blocos"]) if tb else [],
            "blocos": blocos_prontos(q["blocos"]) if q.get("blocos") else [{"texto": q["enunciado"]}],
            "enunciado_solto": not q.get("blocos"),  # questão sem blocos: o texto mora em "enunciado"
            # sem blocos e com figura, a página pública mostra a questão inteira como imagem
            "imagem": imagem_pronta(q["imagem"]) if q.get("imagem") and not q.get("blocos") else None,
            "alternativas": {L: {"texto": (q["alternativas"] or {}).get(L) or "",
                                 "figura": imagem_pronta(q["alternativas_imagem"][L]) if (q.get("alternativas_imagem") or {}).get(L) else None}
                             for L in "ABCDE"},
            "gabarito": "anulada" if q.get("anulada") else q.get("gabarito"),
            "habilidade": q.get("habilidade"),
            "ficha": {k: f.get(k) for k in ("enunciado", "correta", "distratores", "resposta", "erros", "dica", "analise", "recursos", "professor")} if f else None,
            "paginas": [p + 1 for p in pags],
        })

    dados = {"prova": prova, "pdf": fonte, "questoes": questoes,
             "paginas": desenhar_paginas(pdf, usadas) if pdf else {},
             "decisoes": decisoes}
    PAGINAS.mkdir(parents=True, exist_ok=True)
    saida = PAGINAS / f"revisao_{prova}.html"
    # "<" vira \u003c para nenhum texto de questão fechar a tag <script> por engano
    saida.write_text(HTML.replace("__DADOS__", json.dumps(dados, ensure_ascii=False).replace("<", "\\u003c")), encoding="utf-8")
    print(f"{saida.relative_to(RAIZ)} ({saida.stat().st_size / 1e6:.1f} MB): {len(apontadas)} apontadas + {len(amostra)} sorteadas + {len(questoes) - len(apontadas) - len(amostra)} opcionais")
    print("obrigatórias:", ", ".join(i[len(prefixo) - 1:] for i in apontadas + amostra))
    for q in questoes:
        if pdf and not q["paginas"]:
            print("AVISO: página do PDF não encontrada:", q["id"])
        if not q["ficha"]:
            print("AVISO: sem ficha:", q["id"])


# ---------------------------------------------------------------- guardar e aplicar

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


def guardar(arquivo):
    novo = json.loads(Path(arquivo).read_text(encoding="utf-8"))
    prova, decisoes = novo["prova"], novo["decisoes"]
    if not re.fullmatch(r"(\d{4}|proprio)_[\w-]+", prova):
        sys.exit(f"Nome de prova inválido: {prova!r}")
    for qid, d in decisoes.items():
        validar_registro(qid, d, prova.replace("_", "-") + "-Q")
    destino = arquivo_decisoes(prova)
    tudo = ler_json(destino)
    da_prova = tudo.setdefault(prova, {})
    da_prova.update(decisoes)  # soma às anteriores; a mesma questão é substituída
    tudo[prova] = dict(sorted((i, d) for i, d in da_prova.items() if not vazio(d)))
    DECISOES.mkdir(parents=True, exist_ok=True)
    gravar_json(destino, tudo, 1)
    ds = tudo[prova].values()
    print(f"{destino.relative_to(RAIZ)}: {sum(d.get('decisao') == 'aprovado' for d in ds)} aprovadas, "
          f"{sum(d.get('decisao') == 'problema' for d in ds)} com problema")
    aplicar(prova)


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


HTML = r"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Revisão</title>
<style>
body{font:16px/1.45 sans-serif;margin:0}
#topo{position:sticky;top:0;background:#eee;padding:8px;border-bottom:1px solid #999;z-index:1}
#topo button,#topo select{font-size:16px;padding:6px 10px}
textarea{width:100%;box-sizing:border-box;font:inherit;margin-top:6px}
#corpo{display:flex}
#corpo>div{width:50%;padding:12px;box-sizing:border-box}
#corpo.sempdf>div{width:100%;max-width:900px}
#corpo.sempdf #pdf{display:none}
#pdf{position:sticky;top:105px;height:calc(100vh - 110px);overflow:auto}
#pdf img{width:100%;border:1px solid #999}
#questao img{max-width:100%}
.campo,.figura{margin:8px 0;padding:4px}
.campo p{margin:6px 0}
.certa{background:#d8f0d8}
.motivo{background:#fff3c4;padding:6px}
.corrigido{outline:2px solid #06c}
.borda{outline:2px solid #c00}
.marcado{outline:3px solid #000;font-weight:bold}
.cite,.b-legenda{font-size:.85em}
.b-titulo{font-weight:bold}
.b-centro{text-align:center}
td,th{border:1px solid #999;padding:4px}
</style></head><body>
<div id="topo">
<button id="ant">Anterior</button> <select id="lista"></select> <button id="prox">Próxima</button>
<button id="aprovado">Aprovado</button> <button id="problema">Problema</button> <button id="excluir">Excluir questão</button>
<button id="baixar">Baixar decisões</button> <span id="conta"></span>
<textarea id="nota" rows="2" placeholder="Nota"></textarea>
</div>
<div id="corpo"><div id="questao"></div><div id="pdf"></div></div>
<script>
const D = __DADOS__;
const $ = (id) => document.getElementById(id);
const CHAVE = "revisao-humana:" + D.prova;
// começa com o que já está no repositório; o que foi feito neste navegador vale mais
let dec = Object.assign({}, D.decisoes);
try { Object.assign(dec, JSON.parse(localStorage.getItem(CHAVE) || "{}")); } catch (e) {}
let atual = 0;
let campos = {};  // textos editáveis da questão na tela: chave -> {dono, original, mostrar}

// ---- Como o texto aparece: cópia das regras de questoes.html, para a prévia ficar igual à página do banco
const esc = (t) => String(t ?? "").replace(/[&<>"]/g, (c) => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱᵃˣʸᵇᵒᶜ", SUP_N = "0123456789+−=()niaxyboc";
const SUB = "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₕₖₗₘₙₚₛₜᵣᵢⱼᵤᵥ", SUB_N = "0123456789+−=()aeoxhklmnpstrijuv";
const SUBLINHADO = /(?<!\+)\+\+(?![\s+])(.+?)(?<![\s+])\+\+(?!\+)/g;
const fmt = (h) => h.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>").replace(/__(.+?)__/g, "<em>$1</em>").replace(SUBLINHADO, "<u>$1</u>");
const indices = (h) => h
  .replace(new RegExp(`[${SUP}]+`, "g"), (m) => "<sup>" + [...m].map((c) => SUP_N[SUP.indexOf(c)]).join("") + "</sup>")
  .replace(new RegExp(`[${SUB}]+`, "g"), (m) => "<sub>" + [...m].map((c) => SUB_N[SUB.indexOf(c)]).join("") + "</sub>");
const linha = (t) => fmt(indices(esc(t)));
const AUTOR = /^[A-ZÀ-Ý][A-ZÀ-Ý'\-]+(?: [A-ZÀ-Ý][A-ZÀ-Ý'\-]+)*, [A-ZÀ-Ý]\./;
const FONTE = /Disponível em|Acesso em|\(adaptado\)|^[A-ZÀ-Ý][A-ZÀ-Ý'\-]+, [A-ZÀ-Ý]\./;
function paragrafos(t) {
  const L = (t || "").split("\n").map((l) => l.trim());
  const continua = (l) => /^\[(?!\s*(\.\.\.|…))/.test(l);
  const ehFonte = (l) => /^Disponível em/.test(l) || AUTOR.test(l);
  const trecho = []; let n = 0;
  L.forEach((l, i) => { trecho[i] = n; if (ehFonte(l)) n++; });
  const poema = new Set(L.map((l, i) => (continua(l) ? trecho[i] : -1)).filter((x) => x >= 0));
  const largura = Math.max(30, ...L.map((l) => l.length));
  const curta = (l) => !!l && !continua(l) && l.length < largura * 0.72;
  const verso = (i) => poema.has(trecho[i]) || (curta(L[i]) && (curta(L[i - 1]) || curta(L[i + 1])));
  const out = []; let cur = "";
  L.forEach((s, i) => {
    if (!s) { if (cur) { out.push(cur); cur = ""; } return; }
    const ant = L[i - 1] || "";
    const novo = /^[•\-–]\s/.test(s) || ehFonte(s);
    if (continua(s) && cur) { cur += " " + s.slice(1); return; }
    if (!cur || novo) { if (cur) out.push(cur); cur = s; }
    else if (FONTE.test(cur) && /[.)]$/.test(ant)) { out.push(cur); cur = s; }
    else if (verso(i - 1) && verso(i)) cur += "\n" + s;
    else if (/[.:?!)]$/.test(ant) && curta(ant)) { out.push(cur); cur = s; }
    else cur += " " + s;
  });
  if (cur) out.push(cur);
  return out.map((p) => (FONTE.test(p) && p.length < 400 ? '<p class="cite">' : "<p>") + linha(p).replace(/\n/g, "<br>") + "</p>").join("");
}
function textoBloco(estilo) {
  const classe = {titulo: "b-titulo", legenda: "b-legenda", fonte: "cite", centro: "b-centro"}[estilo];
  if (estilo === "tabela") return (t) => "<table>" + t.split("\n").map((l) => "<tr>" + l.split(" | ").map((c) => `<td>${linha(c)}</td>`).join("") + "</tr>").join("") + "</table>";
  if (classe || estilo === "linhas") return (t) => `<p class="${classe || ""}">${t.split("\n").map(linha).join("<br>")}</p>`;
  return paragrafos;
}
function textoFicha(t) {
  const l = (x) => esc(x).replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>").replace(/(^|[\s(])_([^_]+)_(?=[\s).,;:!?]|$)/g, "$1<i>$2</i>")
    .replace(/\[([^\]]+)\]\((https:\/\/[^)\s]+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>');
  return (t || "").split(/\n\s*\n/).map((p) => {
    const ls = p.trim().split("\n");
    return ls.every((x) => /^- /.test(x)) ? "<ul>" + ls.map((x) => `<li>${l(x.slice(2))}</li>`).join("") + "</ul>" : "<p>" + ls.map(l).join("<br>") + "</p>";
  }).join("");
}

// ---- Registro das decisões e correções
function salvar() {
  try { localStorage.setItem(CHAVE, JSON.stringify(dec)); }
  catch (e) { alert("Este navegador não guardou a mudança. Baixe as decisões antes de fechar a página."); }
  barra();
}
function gravar(id, mudar) {
  const d = dec[id] = Object.assign({decisao: null, nota: ""}, JSON.parse(JSON.stringify(dec[id] || {})));
  mudar(d);
  d.motivos = D.questoes.find((q) => q.id === id).motivos;
  d.data = new Date().toISOString();
  salvar();
}
const correcao = (chave) => ((dec[campos[chave].dono] || {}).correcoes || {})[chave];
const valor = (chave) => { const c = correcao(chave); return c ? c.depois : campos[chave].original; };
function corrigir(chave, texto) {
  const {dono, original} = campos[chave];
  gravar(dono, (d) => {
    d.correcoes = d.correcoes || {};
    if (texto === original) delete d.correcoes[chave];
    else d.correcoes[chave] = {antes: original, depois: texto};
  });
}

// ---- Desenho
function estadoCampo(chave) {
  const c = correcao(chave), o = campos[chave].original;
  if (!c) return "";
  if (c.depois === o) return "correção já gravada no banco";
  return (c.antes !== o ? "ATENÇÃO: o texto mudou no repositório depois da sua correção; edite de novo. " : "corrigido ")
    + `<button data-desfazer="${chave}">Desfazer</button>`;
}
function campo(chave, dono, original, mostrar, classe, antes) {
  campos[chave] = {dono, original: original || "", mostrar};
  const c = correcao(chave);
  return `<div class="campo ${classe || ""} ${c && c.depois !== original ? "corrigido" : ""}" data-campo="${chave}">${antes || ""}`
    + `<div class="previa">${mostrar(valor(chave)) || "[vazio]"}</div>`
    + `<button data-corrigir="${chave}">Corrigir texto</button> <span class="estado">${estadoCampo(chave)}</span></div>`;
}
function figura(chave, dono, f) {
  const b = ((dec[dono] || {}).bordas || {})[chave];
  return `<div class="figura ${b ? "borda" : ""}">${f.img ? `<img src="${f.img}">` : "[figura não encontrada]"}<br>`
    + `<button data-borda="${chave}" data-dono="${dono}" data-imagem="${esc(f.caminho)}">${b ? "Desfazer borda errada" : "Borda errada"}</button>`
    + (b ? (b.situacao === "refeita" ? " recorte já refeito; confira" : "")
      + `<textarea rows="2" data-notaborda="${chave}" data-dono="${dono}" placeholder="O que sobra ou o que falta na imagem?">${esc(b.nota)}</textarea>` : "") + "</div>";
}
const blocos = (bs, prefixo, dono, solto) => bs.map((b, i) => "texto" in b
  ? campo(solto ? "enunciado" : `${prefixo}:${i}`, dono, b.texto, textoBloco(b.estilo)) : figura(`${prefixo}:${i}`, dono, b)).join("");
const links = (rs) => "<ul>" + (rs || []).map((r) => `<li>${/^https?:/.test(r.url) ? `<a href="${esc(r.url)}" target="_blank" rel="noopener">${esc(r.titulo)}</a>` : esc(r.titulo)}</li>`).join("") + "</ul>";

function ficha(q) {
  const f = q.ficha;
  if (!f) return "<p>Esta questão ainda não tem ficha.</p>";
  const p = f.professor || {};
  const c = (titulo, chave, t) => t == null ? "" : `<h3>${titulo}</h3>` + campo("ficha:" + chave, q.id, t, textoFicha);
  return c("Entendendo a pergunta", "enunciado", f.enunciado) + c("Resposta certa", "correta", f.correta) + c("Resposta comentada", "resposta", f.resposta)
    + (f.distratores ? "<h3>Alternativas erradas</h3>" + Object.entries(f.distratores).map(([l, t]) => campo("ficha:distratores." + l, q.id, t, textoFicha, "", `<b>${l})</b>`)).join("") : "")
    + c("Erros comuns", "erros", f.erros) + c("Dica", "dica", f.dica) + c("Análise", "analise", f.analise)
    + "<h3>Recursos do aluno</h3>" + links(f.recursos)
    + c("Professor: análise", "professor.analise", p.analise) + c("Professor: em sala", "professor.em_sala", p.em_sala)
    + c("Professor: atualidades", "professor.atualidades", p.atualidades) + "<h3>Recursos do professor</h3>" + links(p.recursos);
}

const nome = (q) => `Q${q.numero}${q.lingua ? " " + q.lingua : ""}`;
const decidida = (q) => { const d = dec[q.id] || {}; return !!(d.decisao || d.excluir); };

function barra() {
  const q = D.questoes[atual], d = dec[q.id] || {};
  $("aprovado").className = d.decisao === "aprovado" ? "marcado" : "";
  $("problema").className = d.decisao === "problema" ? "marcado" : "";
  $("excluir").hidden = !q.autoral;  // só questões de autoria da Roberta
  $("excluir").className = d.excluir ? "marcado" : "";
  $("excluir").textContent = d.excluir ? "Desfazer exclusão" : "Excluir questão";
  const obrig = D.questoes.filter((x) => x.grupo !== "resto");
  $("conta").textContent = `${obrig.filter(decidida).length} de ${obrig.length} obrigatórias · ${D.questoes.filter(decidida).length} de ${D.questoes.length} na prova`;
  const opcoes = (g) => D.questoes.map((x, i) => {
    if (x.grupo !== g) return "";
    const e = dec[x.id] || {};
    const marca = (e.excluir ? "🗑 " : {aprovado: "✓ ", problema: "✗ "}[e.decisao] || "")
      + (Object.keys(e.correcoes || {}).length || Object.keys(e.bordas || {}).length ? "✎ " : "");
    return `<option value="${i}">${marca}${nome(x)}</option>`;
  }).join("");
  $("lista").innerHTML = [["apontadas", "Apontadas"], ["amostra", "Amostra sorteada"], ["resto", "Resto (opcional)"]]
    .map(([g, t]) => `<optgroup label="${t}">${opcoes(g)}</optgroup>`).join("");
  $("lista").value = atual;
  $("ant").disabled = atual === 0;
  $("prox").disabled = atual === D.questoes.length - 1;
}

function desenhar() {
  const q = D.questoes[atual], h = q.habilidade;
  campos = {};
  // texto-base é compartilhado: a correção fica registrada na primeira questão do grupo
  const dono = q.base_id ? D.questoes.filter((x) => x.base_id === q.base_id).map((x) => x.id).sort()[0] : null;
  $("questao").innerHTML = `<h2>${nome(q)} · ${esc(D.prova)}</h2><p>${esc(q.area)}</p>`
    + (q.motivos.length ? q.motivos.map((m) => `<p class="motivo">Aviso. ${esc(m)}</p>`).join("")
      : `<p class="motivo">${q.grupo === "amostra" ? "Sem aviso: amostra sorteada" : "Sem aviso: opcional"}</p>`)
    + "<p>Para formatar: linha em branco separa parágrafos; **negrito**; na questão, __itálico__ e ++sublinhado++; na ficha, _itálico_.</p>"
    + (q.base.length ? "<h3>Texto-base (compartilhado com outras questões)</h3>" + blocos(q.base, "base", dono) : "")
    + "<h3>Enunciado</h3>" + (q.imagem ? "<p>A página do banco mostra esta questão como imagem:</p>" + figura("questao", q.id, q.imagem) : "")
    + blocos(q.blocos, "bloco", q.id, q.enunciado_solto)
    + "<h3>Alternativas</h3>" + Object.entries(q.alternativas).map(([l, a]) => {
      const cl = l === q.gabarito ? "certa" : "";
      return a.figura ? `<div class="${cl}"><b>${l})</b>${figura("alt:" + l, q.id, a.figura)}</div>` : campo("alt:" + l, q.id, a.texto, linha, cl, `<b>${l})</b>`);
    }).join("")
    + `<p><b>Gabarito: ${esc(q.gabarito || "sem gabarito")}</b></p>`
    + "<h3>Habilidade</h3>" + (h ? `<p><b>${esc(h.codigo)}</b> ${esc(h.texto)}</p>` : "<p>Sem habilidade no banco.</p>")
    + "<h2>Ficha de comentário</h2>" + ficha(q);
}

function mostrar(i) {
  atual = i;
  const q = D.questoes[i];
  $("nota").value = (dec[q.id] || {}).nota || "";
  desenhar();
  $("corpo").className = D.pdf ? "" : "sempdf";
  $("pdf").innerHTML = q.paginas.filter((p) => D.paginas[p]).map((p) =>
    `<p>Página ${p} do PDF (clique para ampliar)</p><img src="${D.paginas[p]}" onclick="this.style.width = this.style.width ? '' : '200%'">`).join("")
    || `<p>Página não encontrada. <a href="${esc(D.pdf)}" target="_blank">Abrir o PDF</a></p>`;
  barra();
  scrollTo(0, 0);
  $("pdf").scrollTop = 0;
}

// ---- Cliques e digitação dentro da questão
$("questao").onclick = (e) => {
  const b = e.target.dataset;
  if (b.corrigir) {
    const caixa = e.target.closest(".campo"), aberta = caixa.querySelector("textarea");
    if (aberta) { aberta.remove(); e.target.textContent = "Corrigir texto"; return; }
    const t = document.createElement("textarea");
    t.value = valor(b.corrigir);
    t.rows = Math.min(20, 2 + t.value.split("\n").length + Math.round(t.value.length / 90));
    t.dataset.texto = b.corrigir;
    caixa.append(t);
    e.target.textContent = "Fechar";
    t.focus();
  } else if (b.desfazer) {
    corrigir(b.desfazer, campos[b.desfazer].original);
    desenhar();
  } else if (b.borda) {
    gravar(b.dono, (d) => {
      d.bordas = d.bordas || {};
      if (d.bordas[b.borda]) delete d.bordas[b.borda];
      else d.bordas[b.borda] = {imagem: b.imagem, nota: "", situacao: "pendente"};
    });
    desenhar();
  }
};
$("questao").oninput = (e) => {
  const b = e.target.dataset;
  if (b.texto) {
    corrigir(b.texto, e.target.value);
    const caixa = e.target.closest(".campo");
    caixa.querySelector(".previa").innerHTML = campos[b.texto].mostrar(e.target.value) || "[vazio]";
    caixa.querySelector(".estado").innerHTML = estadoCampo(b.texto);
    caixa.classList.toggle("corrigido", !!correcao(b.texto));
  } else if (b.notaborda) {
    gravar(b.dono, (d) => { d.bordas[b.notaborda].nota = e.target.value; d.bordas[b.notaborda].situacao = "pendente"; });
  }
};

// ---- Barra de cima. Clicar de novo no mesmo botão desfaz a decisão.
const idAtual = () => D.questoes[atual].id;
const decidir = (v) => gravar(idAtual(), (d) => { d.decisao = d.decisao === v ? null : v; });
$("aprovado").onclick = () => decidir("aprovado");
$("problema").onclick = () => decidir("problema");
$("excluir").onclick = () => {
  const ja = (dec[idAtual()] || {}).excluir;
  if (!ja && !confirm(`Excluir ${nome(D.questoes[atual])} do banco? Ela sai quando você enviar o arquivo de decisões.`)) return;
  gravar(idAtual(), (d) => { d.excluir = !ja; });
};
$("nota").oninput = () => gravar(idAtual(), (d) => { d.nota = $("nota").value; });
$("ant").onclick = () => mostrar(atual - 1);
$("prox").onclick = () => mostrar(atual + 1);
$("lista").onchange = () => mostrar(+$("lista").value);
$("baixar").onclick = () => {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([JSON.stringify({prova: D.prova, decisoes: dec}, null, 1)], {type: "application/json"}));
  a.download = `decisoes_${D.prova}.json`;
  a.click();
};
document.title = "Revisão " + D.prova;
mostrar(0);
</script></body></html>
"""


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("gerar", "guardar", "aplicar"):
        sys.exit(__doc__)
    {"gerar": gerar, "guardar": guardar, "aplicar": aplicar}[sys.argv[1]](sys.argv[2])

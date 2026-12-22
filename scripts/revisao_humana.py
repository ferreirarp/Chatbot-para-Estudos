#!/usr/bin/env python3
"""Página da revisão humana (Roberta), antes de publicar uma prova.

Uso:
  python3 scripts/revisao_humana.py gerar 2013_regular_D1_CD1
      cria .cache/revisao-humana/revisao_<prova>.html (fora do git; abrir no navegador)
  python3 scripts/revisao_humana.py guardar decisoes_<prova>.json
      junta o arquivo baixado da página em docs/revisao-humana/<ano>.json

Entram na página: o que o auditor da habilidade e o verificador apontaram, e mais 5 sorteadas.
Só lê o banco, as fichas e os outros scripts; não altera nenhum deles.
"""
import base64
import io
import json
import random
import re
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


def blocos_prontos(blocos):
    return [{"img": embutir(b["imagem"])} if b["tipo"] == "figura" else {"texto": b["texto"]} for b in blocos]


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
    ano, resto = prova.split("_", 1)
    extraidas = json.loads((RAIZ / "data" / "enem" / ano / f"{resto}.json").read_text(encoding="utf-8"))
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
    ordem = sorted(ids)
    random.Random(prova).shuffle(ordem)
    amostra = [i for i in ordem if i not in motivos][:AMOSTRA]

    # 3. imagens das páginas do PDF do INEP
    fonte = extraidas[0]["fonte"]["prova"]
    pdf = baixar(fonte, CACHE / "revisao-humana" / f"{prova}.pdf", contexto_ssl())
    mapa = mapa_do_pdf(pdf)

    questoes, usadas = [], set()
    for qid in apontadas + amostra:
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
            "id": qid, "numero": numero, "lingua": lingua, "area": q["area"],
            "motivos": motivos.get(qid) or ["Amostra sorteada"],
            "base": blocos_prontos(tb["blocos"]) if tb else [],
            "blocos": blocos_prontos(q["blocos"]) if q.get("blocos") else [{"texto": q["enunciado"]}],
            "alternativas": {L: {"texto": (q["alternativas"] or {}).get(L) or "",
                                 "img": embutir(q["alternativas_imagem"][L]) if L in (q.get("alternativas_imagem") or {}) else None}
                             for L in "ABCDE"},
            "gabarito": "anulada" if q.get("anulada") else q.get("gabarito"),
            "habilidade": q.get("habilidade"),
            "ficha": {k: f.get(k) for k in ("enunciado", "correta", "distratores", "dica", "recursos", "professor")} if f else None,
            "paginas": [p + 1 for p in pags],
        })

    guardadas = DECISOES / f"{ano}.json"
    dados = {"prova": prova, "pdf": fonte, "questoes": questoes, "paginas": desenhar_paginas(pdf, usadas),
             "decisoes": json.loads(guardadas.read_text(encoding="utf-8")).get(prova, {}) if guardadas.exists() else {}}
    PAGINAS.mkdir(parents=True, exist_ok=True)
    saida = PAGINAS / f"revisao_{prova}.html"
    # "<" vira \u003c para nenhum texto de questão fechar a tag <script> por engano
    saida.write_text(HTML.replace("__DADOS__", json.dumps(dados, ensure_ascii=False).replace("<", "\\u003c")), encoding="utf-8")
    print(f"{saida.relative_to(RAIZ)} ({saida.stat().st_size / 1e6:.1f} MB): {len(apontadas)} apontadas + {len(amostra)} sorteadas")
    print("questões:", ", ".join(q["id"][len(prefixo) - 1:] for q in questoes))
    for q in questoes:
        if not q["paginas"]:
            print("AVISO: página do PDF não encontrada:", q["id"])
        if not q["ficha"]:
            print("AVISO: sem ficha:", q["id"])


def guardar(arquivo):
    novo = json.loads(Path(arquivo).read_text(encoding="utf-8"))
    prova, decisoes = novo["prova"], novo["decisoes"]
    if not re.fullmatch(r"\d{4}_\w+", prova):
        sys.exit(f"Nome de prova inválido: {prova!r}")
    prefixo = prova.replace("_", "-") + "-Q"
    for qid, d in decisoes.items():
        if not qid.startswith(prefixo) or d.get("decisao") not in ("aprovado", "problema", None):
            sys.exit(f"Decisão inválida em {qid}: {d}. Nada foi gravado.")
    destino = DECISOES / f"{prova[:4]}.json"
    tudo = json.loads(destino.read_text(encoding="utf-8")) if destino.exists() else {}
    da_prova = tudo.setdefault(prova, {})
    da_prova.update(decisoes)  # soma às anteriores; a mesma questão é substituída
    for qid in [i for i, d in da_prova.items() if not d.get("decisao") and not d.get("nota")]:
        del da_prova[qid]  # decisão desfeita na página
    DECISOES.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(tudo, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    contagem = [d.get("decisao") for d in decisoes.values()]
    print(f"{destino.relative_to(RAIZ)}: {contagem.count('aprovado')} aprovadas, {contagem.count('problema')} com problema, "
          f"{contagem.count(None)} sem decisão (só nota, ou desfeitas)")


HTML = r"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Revisão</title>
<style>
body{font:16px/1.45 sans-serif;margin:0}
#topo{position:sticky;top:0;background:#eee;padding:8px;border-bottom:1px solid #999}
#topo button,#topo select{font-size:16px;padding:6px 10px}
#nota{width:100%;box-sizing:border-box;font:inherit;margin-top:6px}
#corpo{display:flex}
#corpo>div{width:50%;padding:12px;box-sizing:border-box}
#pdf img{width:100%;border:1px solid #999}
#questao img{max-width:100%}
.texto{white-space:pre-line;margin:8px 0}
.certa{background:#d8f0d8}
.motivo{background:#fff3c4;padding:6px}
.marcado{outline:3px solid #000;font-weight:bold}
</style></head><body>
<div id="topo">
<button id="ant">Anterior</button> <select id="lista"></select> <button id="prox">Próxima</button>
<button id="aprovado">Aprovado</button> <button id="problema">Problema</button>
<button id="baixar">Baixar decisões</button> <span id="conta"></span>
<textarea id="nota" rows="2" placeholder="Nota"></textarea>
</div>
<div id="corpo"><div id="questao"></div><div id="pdf"></div></div>
<script>
const D = __DADOS__;
const $ = (id) => document.getElementById(id);
const CHAVE = "revisao-humana:" + D.prova;
// começa com o que já está no repositório; o que foi clicado neste navegador vale mais
let dec = Object.assign({}, D.decisoes);
try { Object.assign(dec, JSON.parse(localStorage.getItem(CHAVE) || "{}")); } catch (e) {}
let atual = 0;

const esc = (t) => String(t ?? "").replace(/[&<>"]/g, (c) => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
// marcações usadas no banco e nas fichas: **negrito**, __itálico__, ++sublinhado++
const fmt = (t) => esc(t).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/__(.+?)__/g, "<i>$1</i>")
  .replace(/\+\+(?![\s+])(.+?)\+\+/g, "<u>$1</u>");
const par = (t) => `<div class="texto">${fmt(t)}</div>`;
const blocos = (bs) => bs.map((b) => "texto" in b ? par(b.texto) : b.img ? `<p><img src="${b.img}"></p>` : "<p>[figura não encontrada]</p>").join("");
const links = (rs) => "<ul>" + (rs || []).map((r) => `<li>${/^https?:/.test(r.url) ? `<a href="${esc(r.url)}" target="_blank" rel="noopener">${esc(r.titulo)}</a>` : esc(r.titulo)}</li>`).join("") + "</ul>";

function ficha(f) {
  if (!f) return "<p>Esta questão ainda não tem ficha.</p>";
  const p = f.professor || {};
  return "<h3>Entendendo a pergunta</h3>" + par(f.enunciado) + "<h3>Resposta certa</h3>" + par(f.correta)
    + "<h3>Alternativas erradas</h3>" + Object.entries(f.distratores || {}).map(([l, t]) => par(`**${l})** ${t}`)).join("")
    + "<h3>Dica</h3>" + par(f.dica) + "<h3>Recursos do aluno</h3>" + links(f.recursos)
    + "<h3>Professor: análise</h3>" + par(p.analise) + "<h3>Professor: em sala</h3>" + par(p.em_sala)
    + "<h3>Professor: atualidades</h3>" + par(p.atualidades) + "<h3>Recursos do professor</h3>" + links(p.recursos);
}

const nome = (q) => `Q${q.numero}${q.lingua ? " " + q.lingua : ""}`;

function barra() {
  const d = dec[D.questoes[atual].id] || {};
  $("aprovado").className = d.decisao === "aprovado" ? "marcado" : "";
  $("problema").className = d.decisao === "problema" ? "marcado" : "";
  const feitas = D.questoes.filter((q) => (dec[q.id] || {}).decisao).length;
  $("conta").textContent = `${feitas} de ${D.questoes.length} decididas`;
  $("lista").innerHTML = D.questoes.map((q, i) => {
    const s = {aprovado: "✓ ", problema: "✗ "}[(dec[q.id] || {}).decisao] || "";
    return `<option value="${i}">${s}${nome(q)}${q.motivos[0] === "Amostra sorteada" ? " (amostra)" : " (apontada)"}</option>`;
  }).join("");
  $("lista").value = atual;
  $("ant").disabled = atual === 0;
  $("prox").disabled = atual === D.questoes.length - 1;
}

function mostrar(i) {
  atual = i;
  const q = D.questoes[i], h = q.habilidade;
  $("nota").value = (dec[q.id] || {}).nota || "";
  $("questao").innerHTML = `<h2>${nome(q)} · ${esc(D.prova)}</h2><p>${esc(q.area)}</p>`
    + q.motivos.map((m) => `<p class="motivo">${esc(m)}</p>`).join("")
    + (q.base.length ? "<h3>Texto-base</h3>" + blocos(q.base) : "")
    + "<h3>Enunciado</h3>" + blocos(q.blocos)
    + "<h3>Alternativas</h3>" + Object.entries(q.alternativas).map(([l, a]) =>
      `<div class="texto${l === q.gabarito ? " certa" : ""}"><b>${l})</b> ${fmt(a.texto)}${a.img ? `<br><img src="${a.img}">` : ""}${!a.texto && !a.img ? "[vazia]" : ""}</div>`).join("")
    + `<p><b>Gabarito: ${esc(q.gabarito || "sem gabarito")}</b></p>`
    + "<h3>Habilidade</h3>" + (h ? par(`**${h.codigo}** ${h.texto}`) : "<p>Sem habilidade do INEP no banco.</p>")
    + "<h2>Ficha de comentário</h2>" + ficha(q.ficha);
  $("pdf").innerHTML = q.paginas.filter((p) => D.paginas[p]).map((p) =>
    `<p>Página ${p} do PDF (clique para ampliar)</p><img src="${D.paginas[p]}" onclick="this.style.width = this.style.width ? '' : '200%'">`).join("")
    || `<p>Página não encontrada. <a href="${esc(D.pdf)}" target="_blank">Abrir o PDF</a></p>`;
  barra();
  scrollTo(0, 0);
}

function gravar(mudanca) {
  const q = D.questoes[atual];
  dec[q.id] = Object.assign({decisao: null, nota: ""}, dec[q.id], mudanca, {motivos: q.motivos, data: new Date().toISOString()});
  try { localStorage.setItem(CHAVE, JSON.stringify(dec)); }
  catch (e) { alert("Este navegador não guardou a decisão. Baixe as decisões antes de fechar a página."); }
  barra();
}
// clicar de novo no mesmo botão desfaz a decisão
const decidir = (v) => gravar({decisao: (dec[D.questoes[atual].id] || {}).decisao === v ? null : v});

$("aprovado").onclick = () => decidir("aprovado");
$("problema").onclick = () => decidir("problema");
$("nota").oninput = () => gravar({nota: $("nota").value});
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
    if len(sys.argv) != 3 or sys.argv[1] not in ("gerar", "guardar"):
        sys.exit(__doc__)
    {"gerar": gerar, "guardar": guardar}[sys.argv[1]](sys.argv[2])

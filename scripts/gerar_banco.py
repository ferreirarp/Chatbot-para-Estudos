#!/usr/bin/env python3
"""Junta as provas extraídas e as classificações num único banco de questões
para a interface (questoes.html).

    python scripts/gerar_banco.py

Lê:   data/enem/<ano>/<aplicacao>_D<dia>_CD<caderno>.json
      data/enem/classificacao/<ano>_<aplicacao>_D<dia>_CD<caderno>.json
Gera: data/banco_questoes.js  (window.BANCO_QUESTOES = [...])

Só entram as provas listadas em data/enem/provas_liberadas.txt (as que a
correção já liberou); as outras extraídas aparecem como aviso.

Um arquivo .js (e não .json) permite abrir questoes.html direto do disco,
sem servidor: navegadores bloqueiam fetch() de arquivos locais.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from formatar_textos import formatar_no_banco
from juntar_linhas import juntar_no_banco

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "data" / "enem"
SAIDA = RAIZ / "data" / "banco_questoes.js"
LIBERADAS = DADOS / "provas_liberadas.txt"
MATRIZES = RAIZ / "data" / "matrizes"  # uma matriz de habilidades por arquivo (enem2009.json, ...)
RE_PROVA = re.compile(r"^(regular|reaplicacao|belem|terceira|segunda|digital)_D\d_CD\d+\.json$")
SIGLA = {
    "Linguagens, Códigos e suas Tecnologias": "LC",
    "Ciências Humanas e suas Tecnologias": "CH",
    "Ciências da Natureza e suas Tecnologias": "CN",
    "Matemática e suas Tecnologias": "MT",
}

# Dificuldade: medida pela "nota equivalente" da questão (k·b + m, na escala
# de notas do ENEM daquela área e ano; ver importar_microdados.py), que é
# comparável entre anos. Cada ÁREA tem a sua barra: vai da questão mais fácil
# à mais difícil daquela área no banco, dividida em 7 faixas de largura igual.
# A calibração é refeita a cada execução, ou seja, sempre que entra uma prova.
# Únicas disciplinas aceitas na classificação.
DISCIPLINAS_VALIDAS = {
    "Língua Portuguesa", "Língua Inglesa", "Língua Espanhola", "Artes", "Educação Física",
    "Geografia", "História", "Filosofia", "Sociologia",
    "Matemática", "Biologia", "Física", "Química",
}
NIVEIS = ["Para não zerar", "Facílima", "Fácil", "Mediana", "Difícil", "Dificílima", "Impossível"]
MIN_QUESTOES_CALIBRACAO = 10


# Itens com discriminação muito baixa (a ≈ 0,2) podem ter b extremo (nota
# equivalente > 1700) e, sozinhos, comprimiriam a barra da área inteira. Por
# isso os limites da barra ignoram valores além da cerca de Tukey (3·IQR); esses
# itens ficam presos à ponta da barra e são marcados como "fora_da_escala".
FATOR_IQR = 3.0


def quartil(v: list[float], p: float) -> float:
    v = sorted(v)
    i = (len(v) - 1) * p
    lo = int(i)
    return v[lo] + (v[min(lo + 1, len(v) - 1)] - v[lo]) * (i - lo)


def calibrar(banco: list[dict]) -> dict:
    escalas = {}
    for area in SIGLA:
        notas = [q["dificuldade"]["nota_equivalente"] for q in banco
                 if q["area"] == area and q["dificuldade"] and q["dificuldade"]["nota_equivalente"] is not None]
        if len(notas) >= MIN_QUESTOES_CALIBRACAO:
            q1, q3 = quartil(notas, .25), quartil(notas, .75)
            lo, hi = q1 - FATOR_IQR * (q3 - q1), q3 + FATOR_IQR * (q3 - q1)
            dentro = [n for n in notas if lo <= n <= hi]
            escalas[area] = {"min": min(dentro), "max": max(dentro), "n": len(notas),
                             "fora_da_escala": len(notas) - len(dentro), "niveis": NIVEIS}
    return escalas


def nivel(nota: float, esc: dict) -> str:
    largura = (esc["max"] - esc["min"]) / len(NIVEIS) or 1
    i = int((nota - esc["min"]) // largura)
    return NIVEIS[max(0, min(len(NIVEIS) - 1, i))]


TAXONOMIA = json.loads((DADOS / "taxonomia.json").read_text(encoding="utf-8"))
_TOPICOS = {(c["nome"]): {t["nome"] for t in c["topicos"]} for a in TAXONOMIA["areas"].values() for c in a["conteudos"]}
_DISC_DO_CONTEUDO = {c["nome"]: set(c["disciplinas"]) for a in TAXONOMIA["areas"].values() for c in a["conteudos"]}


def validar_item(item: dict) -> str | None:
    """Confere disciplina > conteúdo > tópico contra a taxonomia (o
    subtópico é livre: a matriz não chega a esse nível)."""
    if item.get("disciplina") not in DISCIPLINAS_VALIDAS:
        return f"disciplina {item.get('disciplina')!r}"
    if item.get("conteudo") not in _TOPICOS:
        return f"conteúdo {item.get('conteudo')!r}"
    if item["disciplina"] not in _DISC_DO_CONTEUDO[item["conteudo"]]:
        return f"{item['disciplina']} não tem o conteúdo {item['conteudo']!r}"
    if item.get("topico") and item["topico"] not in _TOPICOS[item["conteudo"]]:
        return f"tópico {item['topico']!r}"
    return None


def taxonomia_compacta() -> dict:
    """Árvore para a interface: área > conteúdo > tópicos (com disciplinas)."""
    return {sig: [{"nome": c["nome"], "disciplinas": c["disciplinas"], "origem": c["origem"],
                   "topicos": [{"nome": t["nome"], **({"disciplinas": t["disciplinas"]} if t.get("disciplinas") else {}),
                                **({"origem": "complemento"} if t["origem"] == "complemento" else {})}
                               for t in c["topicos"]]}
                  for c in a["conteudos"]]
            for sig, a in TAXONOMIA["areas"].items()}


def carregar_matrizes() -> dict:
    """Todas as matrizes de habilidades: {"enem2009": {...}, ...}. Cada arquivo tem id, nome,
    fonte, por_area e as habilidades ("areas": {sigla: {código: ...}} ou "habilidades": {código: ...})."""
    return {arq.stem: json.loads(arq.read_text(encoding="utf-8")) for arq in sorted(MATRIZES.glob("*.json"))}


def matriz_da_prova(ano: int) -> str:
    """Matriz das provas do INEP: a de 1998-2008 (5 competências, 21 habilidades) ou a atual."""
    return "enem1998" if ano <= 2008 else "enem2009"


def montar_habilidade(matrizes: dict, mid: str, sigla: str | None, hab: str | None, avisos: list, onde: str) -> dict | None:
    """Habilidade como vai para o banco. Para a matriz atual o formato é o de sempre
    (chave "CN H17"), mais o campo `matriz`; outras matrizes levam o id na chave."""
    if not hab:
        return None
    m = matrizes.get(mid)
    if m is None:
        avisos.append(f"{onde}: matriz {mid} não encontrada em data/matrizes/")
        info = {}
    else:
        tabela = m.get("areas", {}).get(sigla, {}) if m.get("por_area") else m.get("habilidades", {})
        info = tabela.get(hab)
        if info is None:
            avisos.append(f"{onde}: habilidade {hab} não existe na matriz {mid}")
            info = {}
    chave = f"{sigla} {hab}" if mid == "enem2009" else f"{mid} {hab}"
    h = {"codigo": hab, "chave": chave, "texto": info.get("texto"),
         "competencia": info.get("competencia"), "matriz": mid}
    if "competencias" in info:  # matriz de 1998-2008: a habilidade se liga a várias competências
        h["competencias"] = [(m or {}).get("competencias", {}).get(c, {"romano": c}) for c in info["competencias"]]
    return h


def carregar_autorais(banco: list, textos_base: dict, matrizes: dict, avisos: list, pasta: Path | None = None) -> None:
    """Questões autorais (data/proprias/<colecao>.json): entram no banco com
    `autoral: true`, o estímulo como texto compartilhado e a habilidade da
    Matriz. Não têm dados do INEP (dificuldade, TRI). A matriz vem de "matriz"
    na questão ou na coleção; sem isso, a atual (enem2009)."""
    for arq in sorted((pasta or RAIZ / "data" / "proprias").glob("*.json")):
        if arq.stem.endswith("_comentarios"):
            continue
        d = json.loads(arq.read_text(encoding="utf-8"))
        col = d["colecao"]
        sigla = SIGLA.get(d["area"])
        # coleções privadas guardam os comentários também fora do git
        coment_dir = (RAIZ / "data" / "privado" / "comentarios") if pasta else (DADOS / "comentarios")
        coment_arq = coment_dir / f"proprio_{col}.json"
        fichas = json.loads(coment_arq.read_text(encoding="utf-8")) if coment_arq.exists() else {}
        for tid, t in (d.get("textos") or {}).items():
            nums = [q["numero"] for q in d["questoes"] if q.get("texto_base") == tid]
            blocos = t.get("blocos") or [{"tipo": "texto", "texto": t.get("texto", "")}]
            if t.get("titulo"):
                blocos = [{"tipo": "texto", "estilo": "titulo", "texto": t["titulo"]}] + blocos
            textos_base[f"proprio-{col}-{tid}"] = {"id": f"proprio-{col}-{tid}", "questoes": [min(nums), max(nums)] if nums else [],
                                                   "blocos": blocos, "revisar": []}
        for q in d["questoes"]:
            chave = str(q["numero"])
            ficha = fichas.get(chave)
            mid = q.get("matriz") or d.get("matriz") or "enem2009"
            habilidade = montar_habilidade(matrizes, mid, sigla, q.get("habilidade"), avisos, f"autoral {col} {chave}")
            classificacao = (ficha or {}).get("classificacao") or q.get("classificacao") or []
            for item in classificacao:
                problema = validar_item(item)
                if problema:
                    avisos.append(f"autoral {col} {chave}: classificação fora da taxonomia ({problema})")
            discs = list(dict.fromkeys([i["disciplina"] for i in classificacao] or [d.get("disciplina")]))
            banco.append({
                "id": f"proprio-{col}-Q{q['numero']:03d}",
                "autoral": True,
                "prova": {"ano": None, "aplicacao": "autoral", "reaplicacao": False, "descricao": d["titulo"]},
                "colecao": {"id": col, "titulo": d["titulo"], "url": (d.get("fonte") or {}).get("url")},
                "numero": q["numero"],
                "tipo": q.get("tipo", "multipla"),
                "serie": q.get("serie"),
                "area": d["area"],
                "disciplinas": discs,
                "conteudos": list(dict.fromkeys(i["conteudo"] for i in classificacao)) if classificacao else ([q["objeto"]] if q.get("objeto") else []),
                "classificacao": classificacao,
                "classificacao_provisoria": not classificacao,
                "comentario": (coment_arq.with_suffix(".js").relative_to(RAIZ).as_posix() if ficha else None),
                "observacao": None,
                "lingua": None,
                "gabarito": q.get("gabarito"),
                "anulada": False,
                "enunciado": q["enunciado"],
                "blocos": q.get("blocos") or [{"tipo": "texto", "texto": q["enunciado"]}],
                "alternativas": q.get("alternativas") or {},
                "alternativas_imagem": None,
                "resposta_esperada": q.get("resposta_esperada"),
                "texto_base": f"proprio-{col}-{q['texto_base']}" if q.get("texto_base") else None,
                "imagem": None, "texto_fiel": True, "elementos_visuais": [], "revisar": [],
                "habilidade": habilidade,
                "dificuldade": None, "tri": None, "descartada_da_nota": False, "motivo_descarte": None,
            })


def completar_caminhos(qid: str, ed: dict, avisos: list[str]) -> None:
    """Figura citada numa edição com caminho relativo ("img/blocos/x.png") ganha o prefixo
    data/enem/<ano>/, como as figuras da extração; sem isso a figura saía quebrada na página
    (2021 reg D2 Q157). Avisa quando o arquivo citado não existe."""
    ano = qid[:4] if qid[:4].isdigit() else None

    def corrigir(c, onde):
        if not isinstance(c, str) or not c or c.startswith(("data/", "http:", "https:")):
            if isinstance(c, str) and c.startswith("data/") and not (RAIZ / c).exists():
                avisos.append(f"edição de {qid}: figura não existe ({onde}: {c})")
            return c
        if not ano:
            avisos.append(f"edição de {qid}: caminho relativo sem ano ({onde}: {c})")
            return c
        novo = f"data/enem/{ano}/{c}"
        avisos.append(f"edição de {qid}: caminho relativo completado ({onde}: {c})")
        if not (RAIZ / novo).exists():
            avisos.append(f"edição de {qid}: figura não existe ({onde}: {novo})")
        return novo

    campos = ed.get("campos", {})
    for i, b in enumerate(campos.get("blocos") or []):
        if isinstance(b, dict) and b.get("tipo") == "figura":
            b["imagem"] = corrigir(b.get("imagem"), f"bloco {i}")
    if isinstance(campos.get("alternativas_imagem"), dict):
        for L, c in campos["alternativas_imagem"].items():
            campos["alternativas_imagem"][L] = corrigir(c, f"alternativa {L}")
    if "imagem" in campos:
        campos["imagem"] = corrigir(campos["imagem"], "imagem")
    for chave, r in (ed.get("recortes") or {}).items():
        if isinstance(r, dict) and "imagem" in r:
            r["imagem"] = corrigir(r["imagem"], f"recorte {chave}")
    if ed.get("imagem"):
        ed["imagem"] = corrigir(ed["imagem"], "imagem da questão")


RE_ID_TEXTO = re.compile(r"^\d{4}-.+-T\d+$")  # id de texto de apoio: "1998-regular-D1-CD1-T31"


def aplicar_edicao_texto(tid: str, ed: dict, textos_base: dict, avisos: list[str]) -> None:
    """Edição de um texto de apoio (arquivos *_textos_base.json). Só os campos "blocos",
    "questoes" e "revisar" podem ser trocados; a figura com caminho relativo ganha o
    prefixo do ano, como nas questões."""
    t = textos_base.get(tid)
    if not t:
        avisos.append(f"edição de {tid}: texto de apoio não existe no banco")
        return
    completar_caminhos(tid, ed, avisos)
    campos = ed.get("campos", {})
    outros = set(campos) - {"blocos", "questoes", "revisar"}
    if outros:
        avisos.append(f"edição de {tid}: campos ignorados em texto de apoio: {sorted(outros)}")
    for k in ("blocos", "questoes", "revisar"):
        if k in campos:
            t[k] = campos[k]
    t["editado_no_repositorio"] = True


def aplicar_edicoes(banco: list[dict], avisos: list[str], textos_base: dict | None = None) -> None:
    """Edições feitas na interface e incorporadas por aplicar_edicoes.py.
    Além das questões, aceita (21/12/2026, pedido da correção):
    - id de texto de apoio ("...-T31"): troca os blocos do texto;
    - {"apagar": true, "motivo": "..."} numa questão: tira a questão do banco
      (questão falsa da extração; o JSON de origem não muda)."""
    arq = DADOS / "edicoes" / "edicoes.json"
    if not arq.exists():
        return
    edicoes = json.loads(arq.read_text(encoding="utf-8"))
    por_id = {q["id"]: q for q in banco}
    for qid, ed in edicoes.items():
        if RE_ID_TEXTO.match(qid):
            aplicar_edicao_texto(qid, ed, textos_base or {}, avisos)
            continue
        if ed.get("apagar"):
            if qid in por_id:
                banco.remove(por_id.pop(qid))
                if not ed.get("motivo"):
                    avisos.append(f"edição de {qid}: questão apagada sem motivo")
            else:
                avisos.append(f"edição de {qid}: questão a apagar não existe no banco")
            continue
        q = por_id.get(qid)
        if not q:
            avisos.append(f"edição de {qid}: questão não existe no banco")
            continue
        completar_caminhos(qid, ed, avisos)
        for k, v in ed.get("campos", {}).items():
            q[k] = v
        if "enunciado" in ed.get("campos", {}):
            q["_enunciado_editado"] = True
        if ed.get("campos", {}).get("classificacao"):
            cl = q["classificacao"]
            for item in cl:
                problema = validar_item(item)
                if problema:
                    avisos.append(f"edição de {qid}: classificação fora da taxonomia ({problema})")
            q["disciplinas"] = list(dict.fromkeys(i["disciplina"] for i in cl))
            q["conteudos"] = list(dict.fromkeys(i["conteudo"] for i in cl if i.get("conteudo")))
            q["classificacao_provisoria"] = False
        for chave, r in (ed.get("recortes") or {}).items():
            if chave.startswith("alt-") and q.get("alternativas_imagem"):
                q["alternativas_imagem"][chave[4:]] = r["imagem"]
            elif q.get("blocos") and chave[1:].isdigit() and int(chave[1:]) < len(q["blocos"]):
                q["blocos"][int(chave[1:])]["imagem"] = r["imagem"]
        # Vale também para questões com blocos: nelas "imagem" é a questão
        # "como está na prova", que pode precisar de correção (2016 D1 Q86).
        if ed.get("imagem") and q["imagem"]:
            q["imagem_original"] = q["imagem"]
            q["imagem"] = ed["imagem"]
        invalidas = [d for d in q["disciplinas"] if d not in DISCIPLINAS_VALIDAS]
        if invalidas:
            avisos.append(f"edição de {qid}: disciplina fora da lista oficial: {invalidas}")
        if set(ed.get("campos", {})) - {"revisar"} or ed.get("recortes") or ed.get("imagem"):
            q["editada_no_repositorio"] = True  # só limpar avisos conferidos não conta como edição


def enunciado_dos_blocos(banco: list[dict]) -> None:
    """Questões do ENEM com blocos: o enunciado em texto corrido passa a ser
    a junção dos blocos de texto, já limpos. O texto cru do PDF trazia restos
    de rótulos de figura, texto girado e índices soltos (2020: "t a ç ú a ç
    i o..."). Edição que já define o enunciado fica como está."""
    for q in banco:
        editado = q.pop("_enunciado_editado", False)
        if editado or not q.get("blocos") or not re.match(r"^\d{4}-", q.get("id", "")):
            continue
        textos = [b["texto"].strip() for b in q["blocos"] if b.get("tipo") == "texto" and b.get("texto", "").strip()]
        if not textos:
            continue
        # sem as marcas de negrito e itálico: o enunciado serve para busca, não para exibir
        novo = re.sub(r"\*\*(.+?)\*\*", r"\1", re.sub(r"(?<!_)__([^_]+?)__(?!_)", r"\1", "\n\n".join(textos)))
        # só troca quando os blocos guardam quase todas as palavras do texto
        # cru: se o conteúdo principal está dentro de uma imagem (tirinha,
        # tabela, texto em inglês recortado), o texto cru é o único lugar
        # onde ele existe em texto e fica como está
        palavras = lambda t: re.findall(r"[^\W\d_]{3,}", t.lower())
        antigas, novas = palavras(q["enunciado"]), set(palavras(novo))
        if not antigas or sum(w in novas for w in antigas) >= 0.85 * len(antigas):
            q["enunciado"] = novo


def provas_liberadas() -> set[str]:
    """Lê a lista de provas liberadas: uma por linha, "<ano>/<arquivo sem .json>"."""
    linhas = LIBERADAS.read_text(encoding="utf-8").splitlines()
    return {l.strip() for l in linhas if l.strip() and not l.strip().startswith("#")}


def main() -> None:
    banco, avisos = [], []
    liberadas = provas_liberadas()
    fora = []  # provas extraídas que ainda não estão na lista (não entram no banco)
    matrizes = carregar_matrizes()
    escalas_nota = {}  # "ano|área" -> {k, m}: conversão θ → nota usada pela calculadora
    textos_base = {}   # id -> {questoes, blocos}: textos compartilhados (2025+)
    for arq in sorted(DADOS.glob("*/*_textos_base.json")):
        ano = arq.parent.name
        if f"{ano}/{arq.name.removesuffix('_textos_base.json')}" not in liberadas:
            continue  # textos-base de prova não liberada
        for tid, t in json.loads(arq.read_text(encoding="utf-8")).items():
            t["blocos"] = [dict(b, imagem=f"data/enem/{ano}/{b['imagem']}") if b["tipo"] == "figura" else b for b in t["blocos"]]
            textos_base[tid] = t
    for arq in sorted(DADOS.glob("*/*.json")):
        if not RE_PROVA.match(arq.name):
            continue
        ano = arq.parent.name
        if f"{ano}/{arq.stem}" not in liberadas:
            fora.append(f"{ano}/{arq.stem}")
            continue
        coment_arq = DADOS / "comentarios" / f"{ano}_{arq.name}"
        comentarios = json.loads(coment_arq.read_text(encoding="utf-8")) if coment_arq.exists() else {}
        classif_arq = DADOS / "classificacao" / f"{ano}_{arq.name}"
        classif = json.loads(classif_arq.read_text(encoding="utf-8"))["questoes"] if classif_arq.exists() else {}
        if not classif:
            avisos.append(f"{arq.relative_to(RAIZ)}: sem classificação por disciplina")
        oficial_arq = DADOS / "oficial" / f"{ano}_{arq.name}"
        oficial = json.loads(oficial_arq.read_text(encoding="utf-8"))["questoes"] if oficial_arq.exists() else {}
        if not oficial:
            avisos.append(f"{arq.relative_to(RAIZ)}: sem dados dos microdados (rode importar_microdados.py)")
        esc_arq = DADOS / "oficial" / f"{ano}_escala_notas.json"
        if esc_arq.exists():
            for sig, e in json.loads(esc_arq.read_text(encoding="utf-8"))["areas"].items():
                nome = next(n for n, s in SIGLA.items() if s == sig)
                escalas_nota[f"{ano}|{nome}"] = {"k": e["k"], "m": e["m"]}
        for q in json.loads(arq.read_text(encoding="utf-8")):
            chave = str(q["numero"]) + (f"-{q['lingua_estrangeira']}" if q.get("lingua_estrangeira") else "")
            c = classif.get(chave, {})
            ficha = comentarios.get(chave)
            if ficha and ficha.get("classificacao"):  # classificação revista na ficha: definitiva
                c = dict(c, classificacao=ficha["classificacao"], provisorio=False)
            classificacao = c.get("classificacao") or []
            for item in classificacao:
                problema = validar_item(item)
                if problema:
                    avisos.append(f"{q['id']}: classificação fora da taxonomia ({problema})")
            if classificacao:
                c = dict(c, disciplinas=list(dict.fromkeys(i["disciplina"] for i in classificacao)),
                         conteudos=list(dict.fromkeys(i["conteudo"] for i in classificacao)))
            invalidas = [d for d in c.get("disciplinas", []) if d not in DISCIPLINAS_VALIDAS]
            if invalidas:
                avisos.append(f"{q['id']}: disciplina fora da lista oficial: {invalidas}")
            if classif and not c:
                avisos.append(f"{q['id']}: não classificada")
            of = oficial.get(chave, {})
            if oficial and not of:
                avisos.append(f"{q['id']}: sem dados dos microdados")
            sigla = SIGLA.get(q["area"])
            habilidade = montar_habilidade(matrizes, matriz_da_prova(int(ano)), sigla, of.get("habilidade"), avisos, q["id"])
            b = of.get("param_b")
            banco.append({
                "id": q["id"],
                "prova": q["prova"],
                "area": q["area"],
                "disciplinas": c.get("disciplinas", []),
                "conteudos": c.get("conteudos", []),
                # disciplina > conteúdo > tópico > subtópico (taxonomia da Matriz)
                "classificacao": classificacao,
                "classificacao_provisoria": bool(c.get("provisorio")),
                # comentários da questão: arquivo da prova, carregado sob demanda
                "comentario": (f"data/enem/comentarios/{ano}_{arq.stem}.js" if ficha else None),
                "observacao": c.get("observacao"),
                "lingua": q.get("lingua_estrangeira"),
                "texto_base": q.get("texto_base"),
                "enunciado": re.sub(r"^\s*QUESTÃO\s*\d+[ \d]*\n", "", q["enunciado"]),  # cabeçalho residual
                "alternativas": q["alternativas"],
                "gabarito": q["gabarito"],
                "anulada": q["anulada"],
                "visuais": q["elementos_visuais"],
                "imagem": (f"data/enem/{ano}/{q['imagem']}" if q["imagem"] else None),
                "texto_fiel": q["texto_fiel"],
                # versão estruturada: texto + recortes só dos objetos visuais
                "blocos": ([dict(b, imagem=f"data/enem/{ano}/{b['imagem']}") if b["tipo"] == "figura" else b
                            for b in q["blocos"]] if q.get("blocos") else None),
                "alternativas_imagem": ({L: f"data/enem/{ano}/{v}" for L, v in q["alternativas_imagem"].items()}
                                        if q.get("alternativas_imagem") else None),
                # "fórmula recortada como imagem" é nota de extração, não erro
                "revisar": [r for r in q.get("revisar") or [] if r != "fórmula recortada como imagem"],
                "habilidade": habilidade,
                "dificuldade": ({
                    "b": round(b, 3),
                    "nota_equivalente": of.get("nota_equivalente"),
                } if b is not None and not of.get("gabarito_microdado") else None),
                # parâmetros da TRI para a calculadora de nota
                "tri": ({"a": of["param_a"], "b": of["param_b"], "c": of["param_c"]}
                        if b is not None and not of.get("descartada_da_nota")
                        and not of.get("gabarito_microdado") else None),
                "gabarito_microdado": of.get("gabarito_microdado"),
                "descartada_da_nota": of.get("descartada_da_nota", False),
                "motivo_descarte": of.get("motivo_descarte"),
            })
    carregar_autorais(banco, textos_base, matrizes, avisos)
    # coleções privadas (material de livro didático): fora do git, só na página publicada
    privado, textos_privados = [], {}
    pasta_privada = RAIZ / "data" / "privado" / "proprias"
    if pasta_privada.exists():
        carregar_autorais(privado, textos_privados, matrizes, avisos, pasta_privada)
        (RAIZ / "data" / "banco_privado.js").write_text(
            "// Gerado por scripts/gerar_banco.py a partir de data/privado/ (fora do git).\n"
            "window.BANCO_PRIVADO = " + json.dumps({"questoes": privado, "textos_base": textos_privados}, ensure_ascii=False) + ";\n",
            encoding="utf-8")
        print(f"{len(privado)} questões privadas -> data/banco_privado.js")
    aplicar_edicoes(banco, avisos, textos_base)
    # depois das edições (que ainda podem ter as quebras do PDF) e antes de
    # enunciado_dos_blocos, que copia os blocos já juntados para o enunciado
    print(f"{juntar_no_banco(banco, textos_base)} textos com linhas do PDF juntadas")
    # títulos, subtítulos e referências com o formato do PDF (depois de juntar as linhas)
    # e negrito e itálico no meio do texto e nas alternativas
    print("{} títulos, subtítulos e referências formatados; {} realces em negrito ou itálico; {} quebras de parágrafo, verso ou estrofe corrigidas".format(*formatar_no_banco(banco, textos_base)))
    enunciado_dos_blocos(banco)
    escalas = calibrar(banco)
    for q in banco:
        d, e = q["dificuldade"], escalas.get(q["area"])
        if d and e and d["nota_equivalente"] is not None:
            d["nivel"] = nivel(d["nota_equivalente"], e)
            pos = (d["nota_equivalente"] - e["min"]) / ((e["max"] - e["min"]) or 1)
            d["posicao"] = round(max(0.0, min(1.0, pos)), 4)
            if not 0 <= pos <= 1:
                d["fora_da_escala"] = True
                avisos.append(f"{q['id']}: dificuldade fora da escala da área (nota equivalente {d['nota_equivalente']:.0f}); presa à ponta da barra")
        elif d:
            d["nivel"] = None
            avisos.append(f"{q['id']}: dificuldade sem calibração (área com poucas questões ou sem escala de notas)")
    SAIDA.write_text(
        "// Gerado por scripts/gerar_banco.py — não editar à mão.\n"
        "window.BANCO_QUESTOES = " + json.dumps(banco, ensure_ascii=False) + ";\n"
        "window.ESCALA_DIFICULDADE = " + json.dumps(escalas, ensure_ascii=False) + ";\n"
        "window.ESCALA_NOTAS = " + json.dumps(escalas_nota, ensure_ascii=False) + ";\n"
        "window.TEXTOS_BASE = " + json.dumps(textos_base, ensure_ascii=False) + ";\n"
        "window.TAXONOMIA = " + json.dumps(taxonomia_compacta(), ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
    print(f"{len(banco)} questões -> {SAIDA.relative_to(RAIZ)}")
    if fora:
        print(f"  fora do banco (não estão em {LIBERADAS.relative_to(RAIZ)}): {', '.join(fora)}")
    sem_arquivo = sorted(l for l in liberadas if not (DADOS / f"{l}.json").exists())
    if sem_arquivo:
        print(f"  aviso: na lista de liberadas, mas sem arquivo: {', '.join(sem_arquivo)}")
    for area, e in escalas.items():
        largura = (e["max"] - e["min"]) / len(NIVEIS)
        cortes = " | ".join(f"{n}: {e['min'] + i * largura:.0f}–{e['min'] + (i + 1) * largura:.0f}" for i, n in enumerate(NIVEIS))
        print(f"  {area} ({e['n']} questões, {e['fora_da_escala']} fora da escala): {cortes}")
    for q in banco:
        if q["texto_base"] and q["texto_base"] not in textos_base:
            avisos.append(f"{q['id']}: texto-base {q['texto_base']} não encontrado (rode estruturar_questoes.py)")
    for a in avisos:
        print("  aviso:", a)


if __name__ == "__main__":
    main()

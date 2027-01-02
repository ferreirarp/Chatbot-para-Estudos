#!/usr/bin/env python3
"""Comentários (feedback padrão) das questões: validação e publicação.

    python scripts/comentarios.py            # valida e gera os .js da interface
    python scripts/comentarios.py --pendentes 2025_regular_D2_CD7   # lista o que falta
    python scripts/comentarios.py --regra10 2016_regular_D1_CD1     # lista os avisos da regra 10

Fonte: data/enem/comentarios/<ano>_<prova>.json  ->  {"<numero>[-lingua]": ficha}
Saída: data/enem/comentarios/<ano>_<prova>.js     (carregado sob demanda pela página)

Ficha (7 comentários + recursos):
{
  "enunciado":   "o que o enunciado diz, destrinchado",
  "correta":     "por que a alternativa do gabarito está certa",
  "distratores": {"A": "...", ...}      # as 4 alternativas erradas, uma a uma
  "analise":     "objetivo da questão, o que facilita e o que dificulta",
  "recursos": [{"titulo", "url", "tipo", "trecho", "credito"?}],
  "classificacao": [{"disciplina", "conteudo", "topico", "subtopico"}],
  "fontes_consultadas": ["url", ...],   # comentários e materiais lidos na pesquisa
  "pesquisado_em": "AAAA-MM-DD",
  "revisado": false                     # true depois de conferência humana
}
Texto: parágrafos separados por linha em branco; **negrito**, _itálico_ e
links [texto](https://...). Os comentários são redigidos a partir da
pesquisa, nunca copiados de terceiros; as fontes vão em "recursos".

tipo de recurso: comentario | video | artigo | wikipedia | imagem | dados | apostila | simulador
trecho: enunciado | correta | A-E | analise   (onde o recurso aparece)

Questões autorais (data/proprias ou data/privado/proprias): arquivo
proprio_<colecao>.json, chave = número da questão. As de coleções privadas
ficam em data/privado/comentarios/ (fora do git). Questão aberta troca
"correta" e "distratores" por:
  "resposta": "resposta comentada (o que uma resposta completa precisa ter)",
  "erros":    "erros e confusões comuns"
e os recursos usam trecho enunciado | resposta | erros | analise.

Formato com dois perfis (estudante e professor): os textos acima são escritos
PARA O ESTUDANTE (linguagem direta, positiva, apontando onde estudar), e
"analise" dá lugar a
  "dica":      "o que levar para a próxima questão (estudante)",
  "professor": {"analise": "objetivo, o que facilita e o que dificulta",
                "em_sala": "como trabalhar a questão em aula",
                "atualidades": "ligação com fatos e debates atuais",
                "recursos": [{"titulo", "url", "tipo", "credito"?}]}
Fichas sem "professor" (formato antigo) continuam válidas.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "data" / "enem" / "comentarios"
TIPOS = {"comentario", "video", "artigo", "wikipedia", "imagem", "dados", "apostila", "simulador"}
TRECHOS = {"enunciado", "correta", "analise", "resposta", "erros", "dica", *"ABCDE"}
PRIVADO = RAIZ / "data" / "privado"
RE_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent / "fichas_enem"))
from links_ruins import achar as links_ruins  # noqa: E402


def questoes_da_prova(nome: str) -> dict:
    if nome.startswith("proprio_"):
        col = nome.removeprefix("proprio_")
        for pasta in (RAIZ / "data" / "proprias", PRIVADO / "proprias"):
            if (pasta / f"{col}.json").exists():
                return {str(q["numero"]): q for q in json.loads((pasta / f"{col}.json").read_text(encoding="utf-8"))["questoes"]}
        raise SystemExit(f"coleção {col} não encontrada")
    ano, prova = nome.split("_", 1)
    lista = json.loads((RAIZ / "data" / "enem" / ano / f"{prova}.json").read_text(encoding="utf-8"))
    return {str(q["numero"]) + (f"-{q['lingua_estrangeira']}" if q.get("lingua_estrangeira") else ""): q for q in lista}


def validar(nome: str, fichas: dict) -> list[str]:
    from gerar_banco import validar_item
    erros = []
    qs = questoes_da_prova(nome)
    for chave, f in fichas.items():
        q = qs.get(chave)
        onde = f"{nome} {chave}"
        if q is None:
            erros.append(f"{onde}: questão não existe")
            continue
        aberta = q.get("tipo") == "aberta"
        prof = f.get("professor")
        fim = "dica" if prof is not None else "analise"
        if prof is not None:
            for campo in ("analise", "em_sala", "atualidades"):
                if not (prof.get(campo) or "").strip():
                    erros.append(f"{onde}: falta 'professor.{campo}'")
        for campo in ("enunciado", "resposta", "erros", fim) if aberta else ("enunciado", "correta", fim):
            if not (f.get(campo) or "").strip():
                erros.append(f"{onde}: falta '{campo}'")
        if aberta:
            esperadas = set()
        elif q.get("anulada"):
            esperadas = set("ABCDE")
        else:
            esperadas = set(q.get("alternativas") or "ABCDE") - {q["gabarito"]}
        dist = f.get("distratores") or {}
        if set(dist) != esperadas or not all((v or "").strip() for v in dist.values()):
            erros.append(f"{onde}: distratores devem ser {sorted(esperadas)}, vieram {sorted(dist)}")
        textos = [f.get(k, "") for k in ("enunciado", "correta", "resposta", "erros", "analise", "dica")] + list(dist.values())
        textos += [(prof or {}).get(k, "") for k in ("analise", "em_sala", "atualidades")]
        for t in textos:
            for _, url in RE_LINK.findall(t or ""):
                if not url.startswith("https://"):
                    erros.append(f"{onde}: link sem https: {url}")
        for r in (prof or {}).get("recursos") or []:
            if not str(r.get("url", "")).startswith("https://"):
                erros.append(f"{onde}: recurso do professor sem https: {r.get('url')}")
            if r.get("tipo") not in TIPOS:
                erros.append(f"{onde}: tipo de recurso inválido: {r.get('tipo')}")
        for r in f.get("recursos") or []:
            if not str(r.get("url", "")).startswith("https://"):
                erros.append(f"{onde}: recurso sem https: {r.get('url')}")
            if r.get("tipo") not in TIPOS:
                erros.append(f"{onde}: tipo de recurso inválido: {r.get('tipo')}")
            if r.get("trecho") not in TRECHOS:
                erros.append(f"{onde}: trecho inválido: {r.get('trecho')}")
            if r.get("tipo") == "imagem" and not r.get("credito"):
                erros.append(f"{onde}: imagem sem crédito/licença")
        for url in links_ruins(f):
            erros.append(f"{onde}: link reprovado (links_ruins.json): {url}")
        for item in f.get("classificacao") or []:
            p = validar_item(item)
            if p:
                erros.append(f"{onde}: classificação: {p}")
        if not f.get("classificacao"):
            erros.append(f"{onde}: falta a classificação")
    return erros


def habilidades_da_prova(nome: str) -> dict:
    """Chave da ficha -> código da habilidade ("H23"). ENEM: só a habilidade
    informada pelo INEP (data/enem/oficial). Autorais: a da própria questão."""
    if nome.startswith("proprio_"):
        return {k: q["habilidade"] for k, q in questoes_da_prova(nome).items() if q.get("habilidade")}
    arq = RAIZ / "data" / "enem" / "oficial" / f"{nome}.json"
    if not arq.exists():
        return {}
    qs = json.loads(arq.read_text(encoding="utf-8")).get("questoes", {})
    return {k: v["habilidade"] for k, v in qs.items() if v.get("habilidade")}


def avisos_regra10(nome: str, fichas: dict) -> list[str]:
    """Regra 10 (docs/comentarios_enem.md): a análise do professor deve citar a
    habilidade da questão. Por enquanto é só AVISO (não bloqueia): as fichas
    antigas estão sendo ajustadas. A checagem é mínima (o código aparece fora
    do parágrafo "Dados do INEP"); se o argumento liga mesmo a habilidade à
    resolução, só a leitura diz."""
    habs = habilidades_da_prova(nome)
    avisos = []
    for chave, f in fichas.items():
        hab = habs.get(chave)
        if not hab:
            continue  # sem habilidade informada: a regra não se aplica
        analise = (f.get("professor") or {}).get("analise") or f.get("analise") or ""
        # o parágrafo "**Dados do INEP:** habilidade H23 ..." só cita o código;
        # a regra pede o argumento, então ele não conta
        analise = "\n\n".join(p for p in analise.split("\n\n") if not p.lstrip().startswith("**Dados do INEP"))
        # aceita "H23", "H 23" e "habilidade 23"
        num = hab.lstrip("H")
        if not re.search(rf"\bH\s?{num}\b|\bhabilidade\s+{num}\b", analise, re.IGNORECASE):
            avisos.append(f"{nome} {chave}: a análise do professor não cita a habilidade {hab}")
    return avisos


def gerar_js(nome: str, fichas: dict, pasta: Path = PASTA) -> Path:
    por_id = {}
    for chave, f in fichas.items():
        num, _, lingua = chave.partition("-")
        if nome.startswith("proprio_"):
            qid = f"proprio-{nome.removeprefix('proprio_')}-Q{int(num):03d}"
        else:
            ano, prova = nome.split("_", 1)
            qid = f"{ano}-{prova.replace('_', '-')}-Q{int(num):03d}" + (f"-{lingua}" if lingua else "")
        por_id[qid] = {k: f[k] for k in ("enunciado", "correta", "distratores", "resposta", "erros", "analise", "dica", "professor", "recursos", "pesquisado_em", "revisado") if k in f}
    destino = pasta / f"{nome}.js"
    corpo = json.dumps(por_id, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    destino.write_text("// Gerado por scripts/comentarios.py: não editar.\n"
                       f"Object.assign(window.COMENTARIOS = window.COMENTARIOS || {{}}, {corpo});\n", encoding="utf-8")
    return destino


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pendentes", help="prova (ex.: 2025_regular_D2_CD7): lista as questões sem ficha")
    ap.add_argument("--regra10", nargs="?", const="", metavar="PROVA",
                    help="lista os avisos da regra 10 (todas as provas, ou só a indicada)")
    args = ap.parse_args()
    if args.pendentes:
        arq = next((p / f"{args.pendentes}.json" for p in (PASTA, PRIVADO / "comentarios") if (p / f"{args.pendentes}.json").exists()), PASTA / "_")
        feitas = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
        print(" ".join(k for k in questoes_da_prova(args.pendentes) if k not in feitas))
        return
    total, erros, avisos = 0, [], {}
    for arq in sorted([*PASTA.glob("*.json"), *(PRIVADO / "comentarios").glob("*.json")]):
        fichas = json.loads(arq.read_text(encoding="utf-8"))
        if args.regra10 is not None:
            if args.regra10 in ("", arq.stem):
                for a in avisos_regra10(arq.stem, fichas):
                    print("  aviso:", a)
            continue
        erros += validar(arq.stem, fichas)
        avisos[arq.stem] = len(avisos_regra10(arq.stem, fichas))
        gerar_js(arq.stem, fichas, arq.parent)
        total += len(fichas)
    if args.regra10 is not None:
        return
    for e in erros:
        print("  erro:", e)
    if sum(avisos.values()):
        # aviso não muda o código de saída (só erro muda)
        print(f"regra 10 (aviso): {sum(avisos.values())} ficha(s) sem a habilidade do INEP na análise do professor:")
        print("  " + ", ".join(f"{p} {n}" for p, n in avisos.items() if n))
        print("  detalhe: python scripts/comentarios.py --regra10 [prova]")
    print(f"{total} fichas de comentário; {len(erros)} erro(s)")
    if erros:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

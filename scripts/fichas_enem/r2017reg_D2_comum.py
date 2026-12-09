#!/usr/bin/env python3
"""ENEM 2017, aplicação regular (1ª aplicação), 2º dia, caderno 7 azul: recursos comuns aos lotes r2017reg_D2_*.

Todas as URLs abaixo apareceram em resultados de busca desta sessão (WebSearch, dez. 2026); nenhuma foi montada.
Cada lote acrescenta as resoluções que achou com link(); este módulo não grava nada.
"""
import ast
import json
from pathlib import Path

from base import novo, rec

PROVA = "2017_regular_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

OBJ = "https://www.curso-objetivo.br/vestibular/resolucao_comentada/enem/2017/2dia/enem2017_2dia.pdf"
DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia"
novo("obj17", "ENEM 2017, 2º dia: prova com resolução comentada (Curso Objetivo, PDF)", OBJ, "comentario")
novo("desc17", "Prova do ENEM 2017, 2º dia: todas as questões comentadas (Descomplica)", DESC_IDX, "comentario")

# Resoluções específicas de cada questão vistas nas buscas: n -> [(chave, título, url)]
LINKS = {}


def link(n, chave, titulo, url):
    """Registra uma resolução da questão n cuja URL apareceu numa busca desta sessão."""
    novo(chave, titulo, url, "comentario")
    LINKS.setdefault(n, []).append((chave, titulo, url))


def desc(n, url):
    link(n, f"d17_{n}", f"Questão {n} da prova azul do 2º dia do ENEM 2017 (Descomplica)", url)


def ass(n, url):
    link(n, f"ass17_{n}", f"Questão {n}, caderno azul do ENEM 2017, dia 2 (Plataforma Assaad)", url)


def chaves(n):
    """Chaves das resoluções da questão n, para recp()."""
    return [k for k, _t, _u in LINKS.get(n, [])]


# Crédito de cada resolução, pelo começo da chave registrada com link()/desc()/ass()
_CRED = (("d17_", "Descomplica"), ("ass17_", "Plataforma Assaad"), ("ag", "Projeto Agatha"), ("pz", "Profez"))


def recs_pub(n):
    """Recursos do estudante quando há resolução publicada da questão n: a primeira explica a
    resposta correta, as outras (e a prova resolvida do Objetivo) servem de análise extra."""
    r = []
    for i, k in enumerate(chaves(n)):
        cred = next(c for p, c in _CRED if k.startswith(p))
        r.append(rec(k, "correta" if i == 0 else "analise", cred))
    r.append(rec("obj17", "analise", "Curso Objetivo"))
    return r


# Frases da regra 8 quando há resolução publicada (substituem SEM_BUSCA)
FONTE = ("**Fonte:** resoluções publicadas desta questão (ver recursos) concordam com o gabarito oficial; "
         "a resposta foi refeita aqui antes de gravar.")
FONTE_SO = ("**Fonte:** há resolução publicada desta questão (ver recursos), mas o resumo visto na busca não "
            "mostrava a letra marcada; a resposta foi refeita aqui por dois caminhos e confere com o gabarito oficial.")


def fontes(n, *extra):
    """Fontes consultadas: resoluções vistas nas buscas e a prova resolvida do Curso Objetivo."""
    return tuple(u for _k, _t, u in LINKS.get(n, [])) + (OBJ,) + extra


def _matriz():
    """Lê os textos das habilidades (HCN e HMT) do módulo de 2019 sem executá-lo."""
    arv = ast.parse((Path(__file__).parent / "r2019reg_D2_comum.py").read_text(encoding="utf-8"))
    d = {}
    for no in arv.body:
        if isinstance(no, ast.Assign) and isinstance(no.targets[0], ast.Name) and no.targets[0].id in ("HCN", "HMT"):
            d[no.targets[0].id] = ast.literal_eval(no.value)
    return d["HCN"], d["HMT"]


HCN, HMT = _matriz()

# Habilidade do INEP lida do banco (a mesma que ver.py mostra; para 2017 o banco não traz nível de dificuldade)
_RAIZ = Path(__file__).resolve().parents[2]
_s = (_RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2017-regular-D2-CD7-Q")}


def inep(n):
    """Frase final da análise com a habilidade do INEP para a questão n."""
    q = _B[f"2017-regular-D2-CD7-Q{n:03d}"]
    h = (q.get("habilidade") or {}).get("chave") or ""
    if not h:
        return "**Dados do INEP:** o banco não traz a habilidade desta questão."
    area, num = h.split()[0], int(h.split()[-1][1:])
    txt = (HCN if area == "CN" else HMT)[num]
    return f"**Dados do INEP:** H{num} ({txt})."


SEM_BUSCA = ("**Sem resolução específica consultada:** o limite de buscas da sessão acabou antes desta questão "
             "(só a prova resolvida do 2º dia do Curso Objetivo e o índice do Descomplica apareceram nas buscas). "
             "Por isso a resposta foi refeita por dois caminhos, descritos acima, e confere com o gabarito oficial.")
SO_TITULO = ("**Fonte:** a página desta questão no Descomplica apareceu numa busca feita para outra questão, mas o limite de "
             "buscas da sessão acabou antes de procurar outras resoluções. Por isso a resposta foi refeita por dois caminhos, "
             "descritos acima, e confere com o gabarito oficial.")
GERAL = ("obj17", "desc17")  # recursos gerais do professor quando não houve resolução específica nas buscas

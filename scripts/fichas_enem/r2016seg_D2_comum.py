#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação (no projeto, "segunda"), 2º dia, caderno 7: comum aos lotes r2016seg_D2_* (Matemática).
Adaptado de r2016seg_D1_comum.py. Endereços do Descomplica: lidos no índice da prova; o final de cada um vem de
docs/status/listas/descomplica_2016_segunda_D2.txt (letra conferida na página, 01/01/2027). Q152 fica fora (página
marca A; o gabarito é C).
"""
import json
import re
from pathlib import Path

from base import cl, mc, novo, rec, recp

PROVA = "2016_segunda_D2_CD7"
RAIZ = Path(__file__).resolve().parents[2]

DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2016-segunda-aplicacao/segundo-dia"
novo("desc16s2", "Prova do ENEM 2016, 2ª aplicação, 2º dia: questões comentadas (Descomplica)", DESC_IDX, "comentario")

# Disciplinas (como em data/enem/taxonomia.json)
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# Preenchidos por registrar(): número da questão (texto) -> URL
DESC, ASSAAD, AGATHA, OUTRAS = {}, {}, {}, {}
# Questões cuja resolução publicada apareceu na busca SEM a letra visível no texto da página (ver nota()).
SEM_LETRA = set()
LETRA_LIDA = set()
# Páginas do Descomplica que mostram só a letra, sem comentário (abertas por script em 02/01/2027).
SO_LETRA = {f"{n}-{l}" for n in range(91, 96) for l in ("ingles", "espanhol")}


def rotulo(k):
    """'91-ingles' -> '91 (inglês)'; '96' -> '96'."""
    n, _, ling = k.partition("-")
    return f"{n} ({'inglês' if ling == 'ingles' else ling})" if ling else n



def registrar(k, desc=None, assaad=None, agatha=None, outra=None, sem_letra=False):
    """Registra os links de resolução da questão k (texto; todos vistos em resultado de busca)."""
    assert isinstance(k, str), "chave sempre em texto"
    if desc:
        DESC[k] = DESC_IDX + "/" + desc
        novo(f"d16s2_{k}", f"{'Gabarito' if k in SO_LETRA else 'Resolução'} da questão {rotulo(k)} do 2º dia do ENEM 2016, 2ª aplicação (Descomplica)", DESC[k], "comentario")
    if assaad:
        ASSAAD[k] = assaad
        novo(f"a16s2_{k}", f"Resolução comentada da questão {k}, ENEM 2016, 2ª aplicação (Plataforma Assaad)", assaad, "comentario")
    if agatha:
        AGATHA[k] = agatha
        novo(f"g16s2_{k}", f"Resolução da questão {k} do ENEM 2016, 2ª aplicação (Projeto Agatha)", agatha, "comentario")
    if outra:
        titulo, url, tipo = outra
        OUTRAS[k] = url
        novo(f"o16s2_{k}", titulo, url, tipo)
    if sem_letra and k not in LETRA_LIDA:
        SEM_LETRA.add(k)


def recs(k, *extras):
    """Recursos do estudante: a resolução do Descomplica (ou, sem ela, a da Plataforma Assaad) e a do Projeto Agatha."""
    r = []
    if k in DESC:
        r.append(rec(f"d16s2_{k}", "correta", "Descomplica"))
    elif k in ASSAAD:
        r.append(rec(f"a16s2_{k}", "correta", "Plataforma Assaad"))
    if k in AGATHA:
        r.append(rec(f"g16s2_{k}", "correta", "Projeto Agatha"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: todas as resoluções vistas nas buscas e leituras extras."""
    ch = [f"{p}_{k}" for p, d in (("d16s2", DESC), ("a16s2", ASSAAD), ("g16s2", AGATHA), ("o16s2", OUTRAS)) if k in d]
    return recp(*(ch + list(extras) or ["desc16s2"]))


def fontes(k):
    """URLs consultadas para a questão k (todas apareceram nas buscas)."""
    us = [d[k] for d in (DESC, ASSAAD, AGATHA, OUTRAS) if k in d]
    us.append(DESC_IDX)
    return tuple(us)


# --- habilidade do INEP lida do banco ---
_s = (RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2016-segunda-D2-CD7-Q")}
del _s, _i

_AREA = {"MT": "Matemática"}


def _qid(k):
    n, _, ling = k.partition("-")
    return f"2016-segunda-D2-CD7-Q{int(n):03d}" + (f"-{ling}" if ling else "")


def inep(k):
    """Parágrafo '**Dados do INEP:**' só com a habilidade (nível fica para o final; decisão de 14/12/2026)."""
    h = _B[_qid(k)].get("habilidade") or {}
    if not h.get("chave"):
        return ""
    area, cod = h["chave"].split()
    txt = (h.get("texto") or "").rstrip(".")
    return f"\n\n**Dados do INEP:** habilidade {cod} de {_AREA[area]}" + (f" ({txt[0].lower() + txt[1:]})" if txt else "") + "."


def hab(k, texto):
    """Parágrafo '**Habilidade na questão:**' (regra 10); confere que o texto cita o código certo do banco."""
    cod = _B[_qid(k)]["habilidade"]["codigo"]
    assert re.search(rf"\b{cod}\b", texto), f"{k}: o argumento precisa citar {cod}"
    return f"\n\n**Habilidade na questão:** {texto}"


def nota(k, anulada=False):
    """Frase de fonte, conforme o que se viu nas buscas (letra vista, só o endereço, nenhuma página ou questão anulada)."""
    if anulada:
        assert _B[_qid(k)].get("anulada"), f"{k}: o banco não marca a questão como anulada"
        return ("\n\n**Fonte:** a questão aparece como anulada no gabarito oficial; não há alternativa oficial a "
                "confirmar. A leitura foi refeita aqui antes de gravar.")
    if k == "152":
        return ("\n\n**Fonte:** a página desta questão no Descomplica marca a alternativa A, mas o cálculo do próprio "
                "comentário chega a 345 · 3³, que é a C; por isso ela ficou fora dos recursos. A resposta foi refeita "
                "aqui e coincide com o gabarito oficial.")
    if not any(k in d for d in (DESC, ASSAAD, AGATHA, OUTRAS)):
        return ("\n\n**Fonte:** não encontramos resolução publicada desta questão; a resposta foi refeita aqui por dois "
                "caminhos (a leitura da alternativa certa e a eliminação das outras) e coincide com o gabarito oficial.")
    if k in SO_LETRA:
        return ("\n\n**Fonte:** a página publicada (ver recursos) mostra só a letra, que coincide com o gabarito oficial; "
                "a resposta foi refeita aqui antes de gravar.")
    if k in SEM_LETRA:
        return ("\n\n**Fonte:** há resolução publicada desta questão (ver recursos); a resposta foi refeita aqui "
                "por dois caminhos (a leitura da alternativa certa e a eliminação das outras) e coincide com o gabarito oficial.")
    return ("\n\n**Fonte:** a resolução publicada desta questão (ver recursos) concorda com o gabarito oficial; "
            "a resposta foi refeita aqui antes de gravar.")


def prof(k, objetivo, facilita, dificulta, argumento, extra="", anulada=False):
    """Monta a análise do professor (sem nível). extra: observação sobre fontes ou sobre o item."""
    return (f"**Objetivo:** {objetivo}\n\n**O que facilita:** {facilita}\n\n**O que dificulta:** {dificulta}"
            + nota(k, anulada) + (f"\n\n{extra}" if extra else "") + inep(k) + hab(k, argumento))


def topico(area, prefixo):
    """Nome completo de um tópico de data/enem/taxonomia.json, achado pelo começo do nome (evita nome digitado errado)."""
    t = json.loads((RAIZ / "data/enem/taxonomia.json").read_text(encoding="utf-8"))
    achados = [x["nome"] for c in t["areas"][area]["conteudos"] for x in c["topicos"] if x["nome"].startswith(prefixo)]
    assert len(achados) == 1, f"tópico ambíguo ou inexistente: {prefixo} -> {achados}"
    return achados[0]


# Final do endereço de cada página (só as que marcam a mesma letra do banco)
SLUG = {}
for _l in (RAIZ / "docs/status/listas/descomplica_2016_segunda_D2.txt").read_text(encoding="utf-8").splitlines():
    if _l and not _l.startswith("#"):
        _n, _letra, _gab, _slug = _l.split("\t")
        if _letra == _gab:
            SLUG[_n] = _slug

SEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
NUM, GEO, EST, ALG, ALGEO = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                             "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos",
                             "Conhecimentos algébricos/geométricos")
F = {}


def q(n, enun, correta, dist, dica, classif, objetivo, facilita, dificulta, argumento, sala, atual):
    """Monta a ficha da questão n. classif: lista de (conteúdo, começo do nome do tópico, subtópico)."""
    k = str(n)
    registrar(k, SLUG.get(k))
    F[k] = mc(enun, correta, dist, dica, recs(k),
              [cl("Matemática", c, topico("MT", t), s) for c, t, s in classif],
              prof(k, objetivo, facilita, dificulta, argumento), sala, atual, recsp(k), fontes(k))

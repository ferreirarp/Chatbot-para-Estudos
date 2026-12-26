#!/usr/bin/env python3
"""ENEM 2012, 2ª aplicação (PPL; no projeto, "reaplicacao"), 1º dia, caderno 3 branco: recursos e funções comuns
aos lotes r2012rea_D1_*.

Ordem antiga dos dias: em 2012 o 1º dia tem Ciências Humanas (Q1-45) e Ciências da Natureza (Q46-90).
Chaves sempre em texto ("1", não 1), iguais em registrar(), recs() e no dicionário de fichas.
Endereços do Descomplica: índice (.../2012-segunda-aplicacao/primeiro-dia/) visto na busca do firecrawl e aberto com
firecrawl_scrape (formato links) em 26/12/2026; o final de cada endereço vem de
docs/status/listas/descomplica_2012rea_D1.txt (casado 90 de 90 pelo texto). O Descomplica pode numerar por outro
caderno: a letra só vale quando o texto da página bate com o da questão do caderno 3.
Figuras: recortes em data/enem/2012/img/blocos/reaplicacao_D1_CD3_*. Habilidade do INEP no banco nas 90 questões.
"""
import json
import re
from pathlib import Path

from base import novo, rec, recp

PROVA = "2012_reaplicacao_D1_CD3"
RAIZ = Path(__file__).resolve().parents[2]

DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2012-segunda-aplicacao/primeiro-dia"
novo("desc12r1", "Prova do ENEM 2012, 2ª aplicação, 1º dia: questões comentadas (Descomplica)", DESC_IDX, "comentario")

# Disciplinas (como em data/enem/taxonomia.json)
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# Preenchidos por registrar(): número da questão (texto) -> URL
DESC, ASSAAD, AGATHA, OUTRAS = {}, {}, {}, {}
# Questões cuja resolução publicada apareceu na busca SEM a letra visível (ver nota()).
SEM_LETRA = set()


def registrar(k, desc=None, assaad=None, agatha=None, outra=None, sem_letra=False):
    """Registra os links de resolução da questão k (texto; todos vistos em resultado de busca)."""
    assert isinstance(k, str), "chave sempre em texto"
    if desc:
        DESC[k] = DESC_IDX + "/" + desc
        novo(f"d12r1_{k}", f"Resolução da questão {k} do 1º dia do ENEM 2012, 2ª aplicação (Descomplica)", DESC[k], "comentario")
    if assaad:
        ASSAAD[k] = assaad
        novo(f"a12r1_{k}", f"Resolução comentada da questão {k}, ENEM PPL 2012 (Plataforma Assaad)", assaad, "comentario")
    if agatha:
        AGATHA[k] = agatha
        novo(f"g12r1_{k}", f"Resolução da questão {k} do ENEM PPL 2012 (Projeto Agatha)", agatha, "comentario")
    if outra:
        titulo, url, tipo = outra
        OUTRAS[k] = url
        novo(f"o12r1_{k}", titulo, url, tipo)
    if sem_letra:
        SEM_LETRA.add(k)


def recs(k, *extras):
    """Recursos do estudante: a resolução do Descomplica (ou, sem ela, a da Plataforma Assaad) e a do Projeto Agatha."""
    r = []
    if k in DESC:
        r.append(rec(f"d12r1_{k}", "correta", "Descomplica"))
    elif k in ASSAAD:
        r.append(rec(f"a12r1_{k}", "correta", "Plataforma Assaad"))
    if k in AGATHA:
        r.append(rec(f"g12r1_{k}", "correta", "Projeto Agatha"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: todas as resoluções vistas nas buscas e leituras extras."""
    ch = [f"{p}_{k}" for p, d in (("d12r1", DESC), ("a12r1", ASSAAD), ("g12r1", AGATHA), ("o12r1", OUTRAS)) if k in d]
    return recp(*(ch + list(extras) or ["desc12r1"]))


def fontes(k):
    """URLs consultadas para a questão k (todas apareceram nas buscas)."""
    us = [d[k] for d in (DESC, ASSAAD, AGATHA, OUTRAS) if k in d]
    us.append(DESC_IDX)
    return tuple(us)


# --- habilidade do INEP lida do banco ---
_s = (RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2012-reaplicacao-D1-CD3-Q")}
del _s, _i

_AREA = {"CH": "Ciências Humanas", "CN": "Ciências da Natureza"}


def _qid(k):
    return f"2012-reaplicacao-D1-CD3-Q{int(k):03d}"


def inep(k):
    """Parágrafo '**Dados do INEP:**' só com a habilidade (nível de dificuldade fica para o final; decisão de 14/12/2026)."""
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


def nota(k):
    """Frase de fonte: resolução publicada concorda com o gabarito (letra vista) ou só o endereço foi visto."""
    if k in SEM_LETRA:
        return ("\n\n**Fonte:** há resolução publicada desta questão (ver recursos); a resposta foi refeita aqui "
                "por dois caminhos (a leitura da alternativa certa e a eliminação das outras) e coincide com o gabarito oficial.")
    return ("\n\n**Fonte:** a resolução publicada desta questão (ver recursos) concorda com o gabarito oficial; "
            "a resposta foi refeita aqui antes de gravar.")


def prof(k, objetivo, facilita, dificulta, argumento, extra=""):
    """Monta a análise do professor (sem nível de dificuldade). extra: observação sobre fontes."""
    return (f"**Objetivo:** {objetivo}\n\n**O que facilita:** {facilita}\n\n**O que dificulta:** {dificulta}"
            + nota(k) + (f"\n\n{extra}" if extra else "") + inep(k) + hab(k, argumento))

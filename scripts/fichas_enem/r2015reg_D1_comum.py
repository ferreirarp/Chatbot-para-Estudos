#!/usr/bin/env python3
"""ENEM 2015, aplicação regular, 1º dia, caderno 1 azul: recursos e funções comuns aos lotes r2015reg_D1_*.

Ordem antiga dos dias: em 2015 o 1º dia tem Ciências Humanas (Q1-45) e Ciências da Natureza (Q46-90).
Todas as URLs registradas pelos lotes apareceram em resultados de busca desta sessão (WebSearch, dez. 2026);
nenhuma foi montada à mão. As páginas da Plataforma Assaad não podem ser abertas (o proxy bloqueia o site):
entram a partir do título e do resumo vistos na busca.

Diferença em relação ao 2º dia: os links não ficam numa lista fixa aqui; cada lote chama registrar()
para as questões que pesquisou.
"""
import json
import re
from pathlib import Path

from base import novo, rec, recp

PROVA = "2015_regular_D1_CD1"
RAIZ = Path(__file__).resolve().parents[2]

DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2015/primeiro-dia"
novo("desc15d1", "Prova do ENEM 2015, 1º dia: questões comentadas (Descomplica)", DESC_IDX, "comentario")

# Disciplinas (como em data/enem/taxonomia.json)
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# Preenchidos por registrar(): número da questão -> URL
DESC, ASSAAD, AGATHA, OUTRAS = {}, {}, {}, {}
# Questões cuja resolução publicada apareceu na busca SEM a letra visível (ver nota()).
SEM_LETRA = set()


def registrar(k, desc=None, assaad=None, agatha=None, outra=None, sem_letra=False):
    """Registra os links de resolução da questão k (todos vistos em resultado de busca)."""
    if desc:
        DESC[k] = DESC_IDX + "/" + desc
        novo(f"d15d1_{k}", f"Resolução da questão {k} da prova azul do 1º dia do ENEM 2015 (Descomplica)", DESC[k], "comentario")
    if assaad:
        ASSAAD[k] = assaad
        novo(f"a15d1_{k}", f"Resolução comentada da questão {k}, caderno azul do ENEM 2015 (Plataforma Assaad)", assaad, "comentario")
    if agatha:
        AGATHA[k] = agatha
        novo(f"g15d1_{k}", f"Resolução da questão {k} do ENEM 2015 (Projeto Agatha)", agatha, "comentario")
    if outra:
        titulo, url, tipo = outra
        OUTRAS[k] = url
        novo(f"o15d1_{k}", titulo, url, tipo)
    if sem_letra:
        SEM_LETRA.add(k)


def recs(k, *extras):
    """Recursos do estudante: a resolução do Descomplica (ou, sem ela, a da Plataforma Assaad) e a do Projeto Agatha."""
    r = []
    if k in DESC:
        r.append(rec(f"d15d1_{k}", "correta", "Descomplica"))
    elif k in ASSAAD:
        r.append(rec(f"a15d1_{k}", "correta", "Plataforma Assaad"))
    if k in AGATHA:
        r.append(rec(f"g15d1_{k}", "correta", "Projeto Agatha"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: todas as resoluções vistas nas buscas e leituras extras."""
    ch = [f"{p}_{k}" for p, d in (("d15d1", DESC), ("a15d1", ASSAAD), ("g15d1", AGATHA), ("o15d1", OUTRAS)) if k in d]
    return recp(*(ch + list(extras) or ["desc15d1"]))


def fontes(k):
    """URLs consultadas para a questão k (todas apareceram nas buscas)."""
    us = [d[k] for d in (DESC, ASSAAD, AGATHA, OUTRAS) if k in d]
    us.append(DESC_IDX)
    return tuple(us)


# --- habilidade do INEP lida do banco ---
_s = (RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2015-regular-D1-CD1-Q")}
del _s, _i

_AREA = {"CH": "Ciências Humanas", "CN": "Ciências da Natureza"}


def _qid(k):
    return f"2015-regular-D1-CD1-Q{k:03d}"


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
    """Monta a análise do professor no formato de 2015 D2 (sem nível de dificuldade). extra: observação sobre fontes."""
    return (f"**Objetivo:** {objetivo}\n\n**O que facilita:** {facilita}\n\n**O que dificulta:** {dificulta}"
            + nota(k) + (f"\n\n{extra}" if extra else "") + inep(k) + hab(k, argumento))

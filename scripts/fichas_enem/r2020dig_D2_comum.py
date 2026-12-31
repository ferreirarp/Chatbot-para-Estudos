#!/usr/bin/env python3
"""ENEM 2020 digital, 2º dia, caderno 7 azul: recursos e funções comuns aos lotes r2020dig_D2_*.

Cópia adaptada de r2016seg_D1_comum.py. Q91-135 Ciências da Natureza, Q136-180 Matemática.
Habilidade do INEP lida do banco (data/banco_questoes.js; vem de data/enem/oficial/2020_digital_D2_CD7.json).
Chaves sempre em texto ("91", não 91), iguais em registrar(), recs() e no dicionário de fichas.
Endereços do Descomplica: vistos em resultado de busca (WebSearch, 31/12/2026). O Descomplica numera pelo caderno
azul, o mesmo deste arquivo; mesmo assim cada página foi casada também pelo texto do enunciado. Outras URLs só se
aparecerem em resultado de busca; nenhuma montada à mão.
"""
import json
import re
from pathlib import Path

from base import novo, rec, recp

PROVA = "2020_digital_D2_CD7"
RAIZ = Path(__file__).resolve().parents[2]

DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2020-digital/segundo-dia"
novo("desc20d2", "Prova do ENEM 2020 digital, 2º dia: questões comentadas (Descomplica)", DESC_IDX, "comentario")

# Disciplinas (como em data/enem/taxonomia.json)
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# Preenchidos por registrar(): número da questão (texto) -> URL
DESC, ASSAAD, AGATHA, OUTRAS = {}, {}, {}, {}
# Questões cuja resolução publicada apareceu na busca SEM a letra visível no texto da página (ver nota()).
SEM_LETRA = set()
# Letras lidas no texto das páginas do Descomplica em 31/12/2026 ("A resposta correta da questão N ... é a
# alternativa X"), todas iguais ao gabarito do banco: para estas questões o sem_letra=True dos lotes deixa de valer.
LETRA_LIDA = {str(n) for n in range(91, 136)} - {"126"}


def registrar(k, desc=None, assaad=None, agatha=None, outra=None, sem_letra=False):
    """Registra os links de resolução da questão k (texto; todos vistos em resultado de busca)."""
    assert isinstance(k, str), "chave sempre em texto"
    if desc:
        DESC[k] = DESC_IDX + "/" + desc
        novo(f"d20d2_{k}", f"Resolução da questão {k} do 2º dia do ENEM 2020 digital, caderno azul (Descomplica)", DESC[k], "comentario")
    if assaad:
        ASSAAD[k] = assaad
        novo(f"a20d2_{k}", f"Resolução comentada da questão {k}, ENEM 2020 digital (Plataforma Assaad)", assaad, "comentario")
    if agatha:
        AGATHA[k] = agatha
        novo(f"g20d2_{k}", f"Resolução da questão {k} do ENEM 2020 digital (Projeto Agatha)", agatha, "comentario")
    if outra:
        titulo, url, tipo = outra
        OUTRAS[k] = url
        novo(f"o20d2_{k}", titulo, url, tipo)
    if sem_letra and k not in LETRA_LIDA:
        SEM_LETRA.add(k)


def recs(k, *extras):
    """Recursos do estudante: a resolução do Descomplica (ou, sem ela, a da Plataforma Assaad) e a do Projeto Agatha."""
    r = []
    if k in DESC:
        r.append(rec(f"d20d2_{k}", "correta", "Descomplica"))
    elif k in ASSAAD:
        r.append(rec(f"a20d2_{k}", "correta", "Plataforma Assaad"))
    if k in AGATHA:
        r.append(rec(f"g20d2_{k}", "correta", "Projeto Agatha"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: todas as resoluções vistas nas buscas e leituras extras."""
    ch = [f"{p}_{k}" for p, d in (("d20d2", DESC), ("a20d2", ASSAAD), ("g20d2", AGATHA), ("o20d2", OUTRAS)) if k in d]
    return recp(*(ch + list(extras) or ["desc20d2"]))


def fontes(k):
    """URLs consultadas para a questão k (todas apareceram nas buscas)."""
    us = [d[k] for d in (DESC, ASSAAD, AGATHA, OUTRAS) if k in d]
    us.append(DESC_IDX)
    return tuple(us)


# --- habilidade do INEP lida do banco ---
_s = (RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2020-digital-D2-CD7-Q")}
del _s, _i

_AREA = {"CN": "Ciências da Natureza", "MT": "Matemática"}


def _qid(k):
    return f"2020-digital-D2-CD7-Q{int(k):03d}"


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
                "confirmar. A leitura do gráfico foi refeita aqui antes de gravar.")
    if not any(k in d for d in (DESC, ASSAAD, AGATHA, OUTRAS)):
        return ("\n\n**Fonte:** não encontramos resolução publicada desta questão; a resposta foi refeita aqui por dois "
                "caminhos (a leitura da alternativa certa e a eliminação das outras) e coincide com o gabarito oficial.")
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

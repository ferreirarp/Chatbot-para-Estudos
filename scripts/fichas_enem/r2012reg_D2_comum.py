#!/usr/bin/env python3
"""ENEM 2012, aplicação regular, 2º dia, caderno 7 azul: recursos e funções comuns aos lotes r2012reg_D2_*.

Em 2012 o 2º dia tem Linguagens (Q91-135; Q91-95 em inglês ou espanhol) e Matemática (Q136-180).
Chaves sempre em texto ("96", "91-ingles", "91-espanhol"), iguais em registrar(), recs() e no dicionário de fichas.
Nenhuma URL foi montada à mão. A página do Descomplica de 2012 (DESC_IDX) apareceu na busca (firecrawl, 26/12/2026) e
foi aberta com firecrawl (formato links): ela traz o endereço completo de cada questão do 2º dia
(DESC_BASE + "/" + final). Os finais estão em docs/status/listas/descomplica_2012_D2.txt (casados 95 de 95 com o
texto do banco); cada página é aberta no lote para ler a letra e o comentário.
Texto e figuras conferidos no PDF do INEP (baixar() de scripts/comum.py, chave (2012, "regular", 2, 7)).
Matemática: o texto extraído pode perder números; conferir na imagem da página.
"""
import json
import re
from pathlib import Path

from base import novo, rec, recp

PROVA = "2012_regular_D2_CD7"
RAIZ = Path(__file__).resolve().parents[2]

# Página do Descomplica com as questões de 2012 (vista na busca); DESC_BASE só serve de prefixo dos links que ela traz.
DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2012/"
DESC_BASE = "https://descomplica.com.br/gabarito-enem/questoes/2012/segundo-dia"
novo("desc12d2", "Prova do ENEM 2012: questões comentadas dos dois dias (Descomplica)", DESC_IDX, "comentario")

# Disciplinas (como em data/enem/taxonomia.json). Artes e Educação Física: definir no lote, se aparecerem.
ING, ESP, POR, MAT = "Língua Inglesa", "Língua Espanhola", "Língua Portuguesa", "Matemática"

# Preenchidos por registrar(): chave da questão (texto) -> URL
DESC, ASSAAD, AGATHA, OUTRAS = {}, {}, {}, {}
# Questões cuja resolução publicada apareceu na busca SEM a letra visível (ver nota()).
SEM_LETRA = set()


def rotulo(k):
    """Texto da questão para títulos: "96" -> "96"; "91-ingles" -> "91 (inglês)"."""
    if "-" in k:
        n, lingua = k.split("-")
        return f"{n} ({'inglês' if lingua == 'ingles' else 'espanhol'})"
    return k


def registrar(k, desc=None, assaad=None, agatha=None, outra=None, sem_letra=False):
    """Registra os links de resolução da questão k (texto; todos vistos em resultado de busca)."""
    assert isinstance(k, str), "chave sempre em texto"
    if desc:
        DESC[k] = DESC_BASE + "/" + desc
        novo(f"d12d2_{k}", f"Resolução da questão {rotulo(k)} da prova azul do 2º dia do ENEM 2012 (Descomplica)",
             DESC[k], "comentario")
    if assaad:
        ASSAAD[k] = assaad
        novo(f"a12d2_{k}", f"Resolução comentada da questão {rotulo(k)}, caderno azul do 2º dia do ENEM 2012 "
             "(Plataforma Assaad)", assaad, "comentario")
    if agatha:
        AGATHA[k] = agatha
        novo(f"g12d2_{k}", f"Resolução da questão {rotulo(k)} do 2º dia do ENEM 2012 (Projeto Agatha)", agatha, "comentario")
    if outra:
        titulo, url, tipo = outra
        OUTRAS[k] = url
        novo(f"o12d2_{k}", titulo, url, tipo)
    if sem_letra:
        SEM_LETRA.add(k)


def recs(k, *extras):
    """Recursos do estudante: a resolução do Descomplica (ou, sem ela, a da Plataforma Assaad) e a do Projeto Agatha."""
    r = []
    if k in DESC:
        r.append(rec(f"d12d2_{k}", "correta", "Descomplica"))
    elif k in ASSAAD:
        r.append(rec(f"a12d2_{k}", "correta", "Plataforma Assaad"))
    if k in AGATHA:
        r.append(rec(f"g12d2_{k}", "correta", "Projeto Agatha"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: todas as resoluções vistas nas buscas e leituras extras."""
    ch = [f"{p}_{k}" for p, d in (("d12d2", DESC), ("a12d2", ASSAAD), ("g12d2", AGATHA), ("o12d2", OUTRAS)) if k in d]
    return recp(*(ch + list(extras) or ["desc12d2"]))


def fontes(k):
    """URLs consultadas para a questão k (todas apareceram nas buscas)."""
    us = [d[k] for d in (DESC, ASSAAD, AGATHA, OUTRAS) if k in d]
    us.append(DESC_IDX)
    return tuple(us)


# --- habilidade do INEP lida do banco ---
_s = (RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2012-regular-D2-CD7-Q")}
del _s, _i

_AREA = {"LC": "Linguagens, Códigos e suas Tecnologias", "MT": "Matemática e suas Tecnologias"}


def _qid(k):
    """ "96" -> 2012-regular-D2-CD7-Q096; "91-ingles" -> 2012-regular-D2-CD7-Q091-ingles."""
    if "-" in k:
        n, lingua = k.split("-")
        return f"2012-regular-D2-CD7-Q{int(n):03d}-{lingua}"
    return f"2012-regular-D2-CD7-Q{int(k):03d}"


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

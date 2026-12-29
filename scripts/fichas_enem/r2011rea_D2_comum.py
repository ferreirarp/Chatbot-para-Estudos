#!/usr/bin/env python3
"""ENEM 2011, 2ª aplicação (PPL; no projeto, "reaplicacao"), 2º dia, caderno 6: recursos e funções comuns aos lotes
r2011rea_D2_*.

Em 2011 (como em 2012) o 2º dia tem Linguagens (Q91-135; Q91-95 em inglês ou espanhol) e Matemática (Q136-180).
Chaves sempre em texto ("96", "91-ingles", "91-espanhol"), iguais em registrar(), recs() e no dicionário de fichas.
Nenhuma URL foi montada à mão. A página do Descomplica do 2º dia da 2ª aplicação de 2011 (DESC_IDX) apareceu na busca
(firecrawl, 29/12/2026) e foi aberta com firecrawl (formato links): ela traz o endereço completo de cada questão. Os
finais (relativos a DESC_IDX) estão em docs/status/listas/descomplica_2011rea_D2.txt (casados 95 de 95 com o texto do
banco). O Descomplica pode numerar por outro caderno: a letra só vale quando o texto da página bate com o da questão.
Q163: gabarito trocado para D pela Roberta (20/12/2026; edicoes.json); a ficha explica que o oficial era B.
Figuras: recortes em data/enem/2011/img/blocos/reaplicacao_D2_CD6_*. Habilidade do INEP no banco nas 95 questões.
Matemática: o texto extraído pode perder números; conferir na imagem.
"""
import json
import re
from pathlib import Path

from base import novo, rec, recp

PROVA = "2011_reaplicacao_D2_CD6"
RAIZ = Path(__file__).resolve().parents[2]

DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2011-segunda-aplicacao/segundo-dia/"
novo("desc11r2", "Prova do ENEM 2011, 2ª aplicação, 2º dia: questões comentadas (Descomplica)", DESC_IDX, "comentario")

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
        DESC[k] = DESC_IDX + desc
        novo(f"d11r2_{k}", f"Resolução da questão {rotulo(k)} do 2º dia do ENEM 2011, 2ª aplicação (Descomplica)",
             DESC[k], "comentario")
    if assaad:
        ASSAAD[k] = assaad
        novo(f"a11r2_{k}", f"Resolução comentada da questão {rotulo(k)}, 2º dia do ENEM PPL 2011 "
             "(Plataforma Assaad)", assaad, "comentario")
    if agatha:
        AGATHA[k] = agatha
        novo(f"g11r2_{k}", f"Resolução da questão {rotulo(k)} do 2º dia do ENEM PPL 2011 (Projeto Agatha)", agatha, "comentario")
    if outra:
        titulo, url, tipo = outra
        OUTRAS[k] = url
        novo(f"o11r2_{k}", titulo, url, tipo)
    if sem_letra:
        SEM_LETRA.add(k)


def recs(k, *extras):
    """Recursos do estudante: a resolução do Descomplica (ou, sem ela, a da Plataforma Assaad) e a do Projeto Agatha."""
    r = []
    if k in DESC:
        r.append(rec(f"d11r2_{k}", "correta", "Descomplica"))
    elif k in ASSAAD:
        r.append(rec(f"a11r2_{k}", "correta", "Plataforma Assaad"))
    if k in AGATHA:
        r.append(rec(f"g11r2_{k}", "correta", "Projeto Agatha"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: todas as resoluções vistas nas buscas e leituras extras."""
    ch = [f"{p}_{k}" for p, d in (("d11r2", DESC), ("a11r2", ASSAAD), ("g11r2", AGATHA), ("o11r2", OUTRAS)) if k in d]
    return recp(*(ch + list(extras) or ["desc11r2"]))


def fontes(k):
    """URLs consultadas para a questão k (todas apareceram nas buscas)."""
    us = [d[k] for d in (DESC, ASSAAD, AGATHA, OUTRAS) if k in d]
    us.append(DESC_IDX)
    return tuple(us)


# --- habilidade do INEP lida do banco ---
_s = (RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2011-reaplicacao-D2-CD6-Q")}
del _s, _i

_AREA = {"LC": "Linguagens, Códigos e suas Tecnologias", "MT": "Matemática e suas Tecnologias"}


def _qid(k):
    """ "96" -> 2011-reaplicacao-D2-CD6-Q096; "91-ingles" -> 2011-reaplicacao-D2-CD6-Q091-ingles."""
    if "-" in k:
        n, lingua = k.split("-")
        return f"2011-reaplicacao-D2-CD6-Q{int(n):03d}-{lingua}"
    return f"2011-reaplicacao-D2-CD6-Q{int(k):03d}"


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

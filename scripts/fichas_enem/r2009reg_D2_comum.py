#!/usr/bin/env python3
"""ENEM 2009, aplicação regular, 2º dia, caderno 7 (CD7 no banco): recursos e funções comuns aos lotes r2009reg_D2_*.

Cópia adaptada de r2009reg_D1_comum.py (com o anulada=True de r2016seg_D1_comum.py). Em 2009 o 2º dia tem
Linguagens (Q91-135, sem língua estrangeira) e Matemática (Q136-180). Q101 anulada no banco (sem gabarito).
Diferente do 1º dia, o banco traz a habilidade do INEP das questões do 2º dia (ex.: Q91 = LC H13; Q101, anulada,
sem habilidade): prof() monta "Dados do INEP" e exige o argumento da regra 10 com o código da habilidade.
Chaves sempre em texto ("1", não 1), iguais em registrar(), recs() e no dicionário de fichas.
Endereços do Descomplica: índice visto na busca (WebSearch, 01/01/2027); o final de cada endereço vem de
docs/status/listas/descomplica_2009_D2.txt (links do índice, letra lida em cada página por curl). Outras
URLs só se aparecerem em resultado de busca; nenhuma montada à mão.
Texto e figuras conferidos no PDF do INEP (baixar() de scripts/comum.py, chave (2009, "regular", 2, 7)).
"""
import json
import re
from pathlib import Path

from base import novo, rec, recp

PROVA = "2009_regular_D2_CD7"
RAIZ = Path(__file__).resolve().parents[2]

DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2009/segundo-dia"
novo("desc09d2", "Prova do ENEM 2009, 2º dia: questões comentadas (Descomplica)", DESC_IDX, "comentario")

# Disciplinas (como em data/enem/taxonomia.json)
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
MAT = "Matemática"

# Preenchidos por registrar(): número da questão (texto) -> URL
DESC, ASSAAD, AGATHA, OUTRAS = {}, {}, {}, {}
# Questões cuja resolução publicada apareceu na busca SEM a letra visível (ver nota()).
SEM_LETRA = set()
# Letras lidas no texto das páginas do Descomplica em 01/01/2027 ("A resposta correta da questão N ... é a
# alternativa X"), iguais ao gabarito do banco. Fora: Q101 (anulada, sem página) e Q120 (página D, banco C: ficha com C, fontes Assaad e Agatha).
LETRA_LIDA = {str(n) for n in range(91, 146)} - {"101", "120"}


def registrar(k, desc=None, assaad=None, agatha=None, outra=None, sem_letra=False):
    """Registra os links de resolução da questão k (texto; todos vistos em resultado de busca)."""
    assert isinstance(k, str), "chave sempre em texto"
    if desc:
        DESC[k] = DESC_IDX + "/" + desc
        novo(f"d09d2_{k}", f"Resolução da questão {k} da prova azul do 2º dia do ENEM 2009 (Descomplica)", DESC[k], "comentario")
    if assaad:
        ASSAAD[k] = assaad
        novo(f"a09d2_{k}", f"Resolução comentada da questão {k}, caderno azul do ENEM 2009 (Plataforma Assaad)", assaad, "comentario")
    if agatha:
        AGATHA[k] = agatha
        novo(f"g09d2_{k}", f"Resolução da questão {k} do ENEM 2009 (Projeto Agatha)", agatha, "comentario")
    if outra:
        titulo, url, tipo = outra
        OUTRAS[k] = url
        novo(f"o09d2_{k}", titulo, url, tipo)
    if sem_letra and k not in LETRA_LIDA:
        SEM_LETRA.add(k)


def recs(k, *extras):
    """Recursos do estudante: a resolução do Descomplica (ou, sem ela, a da Plataforma Assaad) e a do Projeto Agatha."""
    r = []
    if k in DESC:
        r.append(rec(f"d09d2_{k}", "correta", "Descomplica"))
    elif k in ASSAAD:
        r.append(rec(f"a09d2_{k}", "correta", "Plataforma Assaad"))
    if k in AGATHA:
        r.append(rec(f"g09d2_{k}", "correta", "Projeto Agatha"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: todas as resoluções vistas nas buscas e leituras extras."""
    ch = [f"{p}_{k}" for p, d in (("d09d2", DESC), ("a09d2", ASSAAD), ("g09d2", AGATHA), ("o09d2", OUTRAS)) if k in d]
    return recp(*(ch + list(extras) or ["desc09d1"]))


def fontes(k):
    """URLs consultadas para a questão k (todas apareceram nas buscas)."""
    us = [d[k] for d in (DESC, ASSAAD, AGATHA, OUTRAS) if k in d]
    us.append(DESC_IDX)
    return tuple(us)


# --- habilidade do INEP lida do banco ---
_s = (RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2009-regular-D2-CD7-Q")}
del _s, _i

_AREA = {"LC": "Linguagens, Códigos e suas Tecnologias", "MT": "Matemática"}


def _qid(k):
    return f"2009-regular-D2-CD7-Q{int(k):03d}"


def inep(k):
    """Parágrafo '**Dados do INEP:**' só com a habilidade (nível de dificuldade fica para o final; decisão de 14/12/2026)."""
    h = _B[_qid(k)].get("habilidade") or {}
    if not h.get("chave"):
        return ""
    area, cod = h["chave"].split()
    txt = (h.get("texto") or "").rstrip(".")
    return f"\n\n**Dados do INEP:** habilidade {cod} de {_AREA[area]}" + (f" ({txt[0].lower() + txt[1:]})" if txt else "") + "."


def hab(k, texto):
    """Parágrafo '**Habilidade na questão:**' (regra 10); só existe se o banco tiver a habilidade da questão."""
    h = _B[_qid(k)].get("habilidade") or {}
    if not h.get("codigo"):
        # questão sem habilidade no banco (Q101, anulada): nada a citar
        assert not texto, f"{k}: o banco não tem habilidade; deixe o argumento vazio"
        return ""
    cod = h["codigo"]
    assert re.search(rf"\b{cod}\b", texto), f"{k}: o argumento precisa citar {cod}"
    return f"\n\n**Habilidade na questão:** {texto}"


def nota(k, anulada=False):
    """Frase de fonte: questão anulada, resolução publicada concorda com o gabarito (letra vista) ou só o endereço."""
    if anulada:
        assert _B[_qid(k)].get("anulada"), f"{k}: o banco não marca a questão como anulada"
        return ("\n\n**Fonte:** a questão aparece como anulada no gabarito oficial; não há alternativa oficial a "
                "confirmar. A leitura do texto foi refeita aqui antes de gravar.")
    if not any(k in d for d in (DESC, ASSAAD, AGATHA, OUTRAS)):
        # nenhuma resolução individual apareceu nas buscas: só o índice da prova fica nos recursos do professor
        return ("\n\n**Fonte:** não encontramos resolução publicada desta questão; a resposta foi refeita aqui por dois "
                "caminhos (a leitura da alternativa certa e a eliminação das outras) e coincide com o gabarito oficial.")
    if k in SEM_LETRA:
        return ("\n\n**Fonte:** há resolução publicada desta questão (ver recursos); a resposta foi refeita aqui "
                "por dois caminhos (a leitura da alternativa certa e a eliminação das outras) e coincide com o gabarito oficial.")
    return ("\n\n**Fonte:** a resolução publicada desta questão (ver recursos) concorda com o gabarito oficial; "
            "a resposta foi refeita aqui antes de gravar.")


def prof(k, objetivo, facilita, dificulta, argumento="", extra="", anulada=False):
    """Monta a análise do professor (sem nível de dificuldade). extra: observação sobre fontes."""
    return (f"**Objetivo:** {objetivo}\n\n**O que facilita:** {facilita}\n\n**O que dificulta:** {dificulta}"
            + nota(k, anulada) + (f"\n\n{extra}" if extra else "") + inep(k) + hab(k, argumento))


def topico(area, prefixo):
    """Nome completo de um tópico de data/enem/taxonomia.json, achado pelo começo do nome (evita nome digitado errado)."""
    t = json.loads((RAIZ / "data/enem/taxonomia.json").read_text(encoding="utf-8"))
    achados = [x["nome"] for c in t["areas"][area]["conteudos"] for x in c["topicos"] if x["nome"].startswith(prefixo)]
    assert len(achados) == 1, f"tópico ambíguo ou inexistente: {prefixo} -> {achados}"
    return achados[0]


# Conteúdos de Linguagens (exatamente como em data/enem/taxonomia.json)
TXT = "Estudo do texto"
PRAT = "Estudo das práticas corporais"
ARTC = "Produção e recepção de textos artísticos"
LITC = "Estudo do texto literário"
ASPD = "Estudo dos aspectos linguísticos em diferentes textos"
ARGC = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASPLP = "Estudo dos aspectos linguísticos da língua portuguesa"
DIG = "Estudo dos gêneros digitais"
GRAM = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"


def TL(prefixo):
    """Tópico de Linguagens pelo começo do nome."""
    return topico("LC", prefixo)


# Final do endereço de cada página do Descomplica (lista conferida à mão, com a letra lida na página)
SLUG = {}
for _l in (RAIZ / "docs/status/listas/descomplica_2009_D2.txt").read_text(encoding="utf-8").splitlines():
    if _l and not _l.startswith("#"):
        _n, _letra, _gab, _slug = _l.split("\t")[:4]
        if _letra == _gab:
            SLUG[_n] = _slug.split()[0]

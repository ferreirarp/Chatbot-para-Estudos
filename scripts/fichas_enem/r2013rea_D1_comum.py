#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação (PPL; no projeto, "reaplicacao"), 1º dia, caderno 3 branco: recursos e funções comuns
aos lotes r2013rea_D1_*.

Ordem antiga dos dias: em 2013 o 1º dia tem Ciências Humanas (Q1-45) e Ciências da Natureza (Q46-90).
Chaves sempre em texto ("1", não 1), iguais em registrar(), recs() e no dicionário de fichas.
Todas as URLs registradas pelos lotes apareceram em resultados de busca desta sessão (WebSearch, dez. 2026);
nenhuma foi montada à mão (Firecrawl sem créditos: o índice do Descomplica não foi aberto). O Descomplica pode
numerar as questões por outro caderno: a página só entra quando o texto da questão na busca bate com o do caderno 3.
As páginas da Plataforma Assaad não podem ser abertas (o proxy bloqueia o site).
Texto e figuras conferidos no PDF do INEP (baixar() de scripts/comum.py, chave (2013, "reaplicacao", 1, 3);
arquivo .cache/enem/2013/2013_PV_reaplicacao_PPL_D1_CD3.pdf, 32 páginas).

Esta aplicação não tem dados do INEP no banco (nenhuma das 90 questões traz habilidade): as fichas não trazem
habilidade (a regra 10 não se aplica) nem nível de dificuldade.
"""
from base import novo, rec, recp

PROVA = "2013_reaplicacao_D1_CD3"

DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2013-segunda-aplicacao/primeiro-dia"
novo("desc13r1", "Prova do ENEM 2013, 2ª aplicação, 1º dia: questões comentadas (Descomplica)", DESC_IDX, "comentario")

# Disciplinas (como em data/enem/taxonomia.json)
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# Preenchidos por registrar(): número da questão -> URL
DESC, ASSAAD, AGATHA, OUTRAS = {}, {}, {}, {}
# Questões cuja resolução publicada apareceu na busca SEM a letra visível (ver nota()).
SEM_LETRA = set()


def registrar(k, desc=None, assaad=None, agatha=None, outra=None, sem_letra=False):
    """Registra os links de resolução da questão k (texto; todos vistos em resultado de busca).
    desc: final do endereço da página do Descomplica (depois do índice), como apareceu na busca."""
    assert isinstance(k, str), "chave sempre em texto"
    if desc:
        DESC[k] = DESC_IDX + "/" + desc
        novo(f"d13r1_{k}", f"Resolução da questão {k} do 1º dia do ENEM 2013, 2ª aplicação (Descomplica)", DESC[k], "comentario")
    if assaad:
        ASSAAD[k] = assaad
        novo(f"a13r1_{k}", f"Resolução comentada da questão {k}, ENEM PPL 2013 (Plataforma Assaad)",
             assaad, "comentario")
    if agatha:
        AGATHA[k] = agatha
        novo(f"g13r1_{k}", f"Resolução da questão {k} do ENEM PPL 2013 (Projeto Agatha)", agatha, "comentario")
    if outra:
        titulo, url, tipo = outra
        OUTRAS[k] = url
        novo(f"o13r1_{k}", titulo, url, tipo)
    if sem_letra:
        SEM_LETRA.add(k)


def _tem(k):
    return any(k in d for d in (DESC, ASSAAD, AGATHA, OUTRAS))


def recs(k, *extras):
    """Recursos do estudante: a resolução do Descomplica (ou, sem ela, a da Plataforma Assaad) e a do Projeto Agatha."""
    r = []
    if k in DESC:
        r.append(rec(f"d13r1_{k}", "correta", "Descomplica"))
    elif k in ASSAAD:
        r.append(rec(f"a13r1_{k}", "correta", "Plataforma Assaad"))
    if k in AGATHA:
        r.append(rec(f"g13r1_{k}", "correta", "Projeto Agatha"))
    if k in OUTRAS:
        r.append(rec(f"o13r1_{k}", "correta"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: todas as resoluções vistas nas buscas e leituras extras."""
    ch = [f"{p}_{k}" for p, d in (("d13r1", DESC), ("a13r1", ASSAAD), ("g13r1", AGATHA), ("o13r1", OUTRAS)) if k in d]
    return recp(*(ch + list(extras) or ["desc13r1"]))


def fontes(k):
    """URLs consultadas para a questão k (todas apareceram nas buscas)."""
    us = [d[k] for d in (DESC, ASSAAD, AGATHA, OUTRAS) if k in d]
    us.append(DESC_IDX)
    return tuple(us)


def nota(k):
    """Frase de fonte: letra vista na resolução publicada, só o endereço visto, ou nenhuma resolução (regra 8)."""
    if not _tem(k):
        return ("\n\n**Sem resolução publicada localizada:** as buscas não acharam página de resolução desta questão "
                "da 2ª aplicação. A resposta foi resolvida aqui por dois caminhos (a leitura da alternativa certa e a "
                "eliminação das outras), e ambos coincidem com o gabarito oficial.")
    if k in SEM_LETRA:
        return ("\n\n**Fonte:** há resolução publicada desta questão (ver recursos); a resposta foi refeita aqui "
                "por dois caminhos (a leitura da alternativa certa e a eliminação das outras) e coincide com o gabarito oficial.")
    return ("\n\n**Fonte:** a resolução publicada desta questão (ver recursos) concorda com o gabarito oficial; "
            "a resposta foi refeita aqui antes de gravar.")


def prof(k, objetivo, facilita, dificulta, extra=""):
    """Análise do professor (sem nível de dificuldade e sem habilidade: a 2ª aplicação de 2013 não tem dados do
    INEP no banco). extra: observação sobre fontes (por exemplo, divergência de gabarito)."""
    return (f"**Objetivo:** {objetivo}\n\n**O que facilita:** {facilita}\n\n**O que dificulta:** {dificulta}"
            + nota(k) + (f"\n\n{extra}" if extra else ""))

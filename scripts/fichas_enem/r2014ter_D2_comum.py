#!/usr/bin/env python3
"""ENEM 2014, 3ª aplicação (no projeto, "terceira"), 2º dia, caderno 6: recursos e funções comuns aos lotes
r2014ter_D2_*.

Ordem antiga dos dias: em 2014 o 2º dia tem Linguagens (Q91-135, com língua estrangeira em Q91-95: chaves
"91-ingles", "91-espanhol" etc.) e Matemática (Q136-180). Chaves sempre em texto ("96", não 96).
Todas as URLs registradas pelos lotes apareceram em resultados de busca desta sessão (WebSearch, dez. 2026);
nenhuma foi montada à mão. O Descomplica não publica esta aplicação; a fonte de resolução é a Plataforma Assaad
("Questão NNN caderno cinza ENEM 2014 terceira aplicação 2° Dia"). As páginas da Assaad não podem ser abertas
(o proxy bloqueia o site): entram a partir do título e do resumo vistos na busca.

Esta aplicação não tem dados do INEP no banco (ver.py mostra "INEP None"): as fichas não trazem habilidade
(a regra 10 não se aplica) nem nível de dificuldade.
"""
from base import novo, rec, recp

PROVA = "2014_terceira_D2_CD6"

# Disciplinas (como em data/enem/taxonomia.json)
ING, ESP, POR, MAT = "Língua Inglesa", "Língua Espanhola", "Língua Portuguesa", "Matemática"

# Preenchidos por registrar(): número da questão -> URL
ASSAAD, AGATHA, OUTRAS = {}, {}, {}
# Questões cuja resolução publicada apareceu na busca SEM a letra visível (ver nota()).
SEM_LETRA = set()


def rotulo(k):
    """Texto da questão para títulos: "96" -> "96"; "91-ingles" -> "91 (inglês)"."""
    if "-" in k:
        n, lingua = k.split("-")
        return f"{n} ({'inglês' if lingua == 'ingles' else 'espanhol'})"
    return k


def registrar(k, assaad=None, agatha=None, outra=None, sem_letra=False):
    """Registra os links de resolução da questão k (todos vistos em resultado de busca)."""
    if assaad:
        ASSAAD[k] = assaad
        novo(f"a14t2_{k}", f"Resolução comentada da questão {rotulo(k)}, ENEM 2014, 3ª aplicação, 2º dia (Plataforma Assaad)",
             assaad, "comentario")
    if agatha:
        AGATHA[k] = agatha
        novo(f"g14t2_{k}", f"Resolução da questão {rotulo(k)} do ENEM 2014, 3ª aplicação (Projeto Agatha)", agatha, "comentario")
    if outra:
        titulo, url, tipo = outra
        OUTRAS[k] = url
        novo(f"o14t2_{k}", titulo, url, tipo)
    if sem_letra:
        SEM_LETRA.add(k)


def _tem(k):
    return any(k in d for d in (ASSAAD, AGATHA, OUTRAS))


def recs(k, *extras):
    """Recursos do estudante: a resolução da Plataforma Assaad e a do Projeto Agatha, quando houver."""
    r = []
    if k in ASSAAD:
        r.append(rec(f"a14t2_{k}", "correta", "Plataforma Assaad"))
    if k in AGATHA:
        r.append(rec(f"g14t2_{k}", "correta", "Projeto Agatha"))
    if k in OUTRAS:
        r.append(rec(f"o14t2_{k}", "correta"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: todas as resoluções vistas nas buscas e leituras extras."""
    ch = [f"{p}_{k}" for p, d in (("a14t2", ASSAAD), ("g14t2", AGATHA), ("o14t2", OUTRAS)) if k in d]
    return recp(*(ch + list(extras)))


def fontes(k):
    """URLs consultadas para a questão k (todas apareceram nas buscas)."""
    return tuple(d[k] for d in (ASSAAD, AGATHA, OUTRAS) if k in d)


def nota(k):
    """Frase de fonte: letra vista na resolução publicada, só o endereço visto, ou nenhuma resolução (regra 8)."""
    if not _tem(k):
        return ("\n\n**Sem resolução publicada localizada:** as buscas não acharam página de resolução desta questão "
                "da 3ª aplicação. A resposta foi resolvida aqui por dois caminhos (a leitura da alternativa certa e a "
                "eliminação das outras), e ambos coincidem com o gabarito oficial.")
    if k in SEM_LETRA:
        return ("\n\n**Fonte:** há resolução publicada desta questão (ver recursos); a resposta foi refeita aqui "
                "por dois caminhos (a leitura da alternativa certa e a eliminação das outras) e coincide com o gabarito oficial.")
    return ("\n\n**Fonte:** a resolução publicada desta questão (ver recursos) concorda com o gabarito oficial; "
            "a resposta foi refeita aqui antes de gravar.")


def prof(k, objetivo, facilita, dificulta, extra=""):
    """Análise do professor (sem nível de dificuldade e sem habilidade: a 3ª aplicação de 2014 não tem dados do
    INEP no banco). extra: observação sobre fontes (por exemplo, divergência de gabarito)."""
    return (f"**Objetivo:** {objetivo}\n\n**O que facilita:** {facilita}\n\n**O que dificulta:** {dificulta}"
            + nota(k) + (f"\n\n{extra}" if extra else ""))

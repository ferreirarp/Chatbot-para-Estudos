#!/usr/bin/env python3
"""Função q() dos lotes de Ciências Humanas (Q46-90) do ENEM 2020 digital; mesmo modelo de r2016seg_D1_hum.py."""
from base import cl, mc, novo, salvar
from r2020dig_D1_comum import PROVA, fontes, prof, recs, recsp, registrar, topico

FOR = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
EST = "Características e transformações das estruturas produtivas"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
REP = "Representação espacial"
FILO, SOCC = "Filosofia: períodos e temas (complemento)", "Sociologia: conceitos e temas (complemento)"
GEOC, HISC = "Geografia: conceitos e população (complemento)", "História: períodos e historiografia (complemento)"


def c(disciplina, conteudo, prefixo, sub):
    return cl(disciplina, conteudo, topico("CH", prefixo), sub)


F, EXTRAS = {}, {}


def lote(slugs, fontes_extras=()):
    """slugs: {questão: trecho final da URL do Descomplica}; fontes_extras: {chave: (título, url, tipo)}."""
    for k, s in slugs.items():
        registrar(k, s + "/")
    for ch, (t, u, tp) in dict(fontes_extras).items():
        novo(ch, t, u, tp)
        EXTRAS[ch] = u


def q(k, enun, correta, dist, dica, classif, objetivo, facilita, dificulta, argumento, sala, atual, extras=(), alunos=(),
      extra_prof=""):
    """alunos: chaves de recursos extras mostrados ao estudante (quando não há página do Descomplica)."""
    urls = tuple(EXTRAS[x] for x in extras)
    F[k] = mc(enun, correta, dist, dica, recs(k, *[(x, "correta") for x in alunos]), classif,
              prof(k, objetivo, facilita, dificulta, argumento, extra_prof),
              sala, atual, recsp(k, *extras) if extras else recsp(k), fontes(k) + urls)
    F[k]["pesquisado_em"] = "2027-01-01"


def gravar():
    salvar(PROVA, F)

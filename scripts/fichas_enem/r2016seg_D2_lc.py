#!/usr/bin/env python3
"""Comum aos lotes de Linguagens de ENEM 2016, 2ª aplicação, 2º dia (lote04 em diante).

Resolução às cegas (pedido de 01/01/2027): letras anotadas antes de ver gabarito e Descomplica.
Endereços do Descomplica: tirados dos links da página de índice, aberta com curl; cada página foi aberta, casada pelo
enunciado, e traz comentário e a mesma letra do gabarito.
"""
from base import cl, mc, salvar
from r2016seg_D2_comum import _AREA, PROVA, SLUG, fontes, prof, recs, recsp, registrar, topico

_AREA["LC"] = "Linguagens"

LP, ARTES = "Língua Portuguesa", "Artes"
TEXTO, ARTIS, LIT = "Estudo do texto", "Produção e recepção de textos artísticos", "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
PORT = "Estudo dos aspectos linguísticos da língua portuguesa"
DIG, FUN = "Estudo dos gêneros digitais", "Funções da linguagem e comunicação (complemento)"


def c(disciplina, conteudo, prefixo, sub):
    return cl(disciplina, conteudo, topico("LC", prefixo), sub)


F = {}


def q(k, slug, enun, correta, dist, dica, classif, objetivo, facilita, dificulta, argumento, sala, atual, extra=""):
    registrar(k, slug)
    F[k] = mc(enun, correta, dist, dica, recs(k), classif,
              prof(k, objetivo, facilita, dificulta, argumento, extra), sala, atual, recsp(k), fontes(k))
    F[k]["pesquisado_em"] = "2027-01-01"


def gravar():
    salvar(PROVA, F)


# Língua estrangeira (chaves "91-ingles", "91-espanhol")
EN, ES = "Língua Inglesa", "Língua Espanhola"
LE = "Língua estrangeira: leitura e gramática (complemento)"
GLOBAL, VOC = "Compreensão global", "Vocabulário e expressões"


def ce(disciplina, prefixo, sub):
    return c(disciplina, LE, prefixo, sub)

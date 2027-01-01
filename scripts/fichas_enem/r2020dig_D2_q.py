"""Função q() dos lotes de Matemática (Q136-180) do ENEM 2020 digital: monta a ficha no padrão r2016seg_D2.
O campo `enunciado` segue a regra de 01/01/2027 ("Entendendo a pergunta": o que se pede e no que prestar atenção)."""
from pathlib import Path

from base import cl, mc
from r2020dig_D2_comum import RAIZ, fontes, prof, recs, recsp, registrar, topico

NUM, GEO, EST = "Conhecimentos numéricos", "Conhecimentos geométricos", "Conhecimentos de estatística e probabilidade"
ALG, ALGEO = "Conhecimentos algébricos", "Conhecimentos algébricos/geométricos"
SEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

# Letra e endereço do Descomplica (lista feita em 01/01/2027); só entra o link se a letra bate com o banco.
SLUG = {}
for _l in (RAIZ / "docs/status/listas/descomplica_2020_digital_D2_MT.txt").read_text(encoding="utf-8").splitlines():
    if _l and not _l.startswith("#"):
        _n, _letra, _gab, _slug = _l.split("\t")
        if _letra == _gab:
            SLUG[_n] = _slug + "/"
F = {}


def q(n, enun, correta, dist, dica, classif, objetivo, facilita, dificulta, argumento, sala, atual, extra=""):
    """Monta a ficha da questão n. classif: lista de (conteúdo, começo do nome do tópico, subtópico)."""
    k = str(n)
    registrar(k, SLUG.get(k))
    F[k] = mc(enun, correta, dist, dica, recs(k),
              [cl("Matemática", c, topico("MT", t), s) for c, t, s in classif],
              prof(k, objetivo, facilita, dificulta, argumento, extra, anulada=(k == "157")),
              sala, atual, recsp(k), fontes(k))

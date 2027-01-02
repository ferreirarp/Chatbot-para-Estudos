#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Linguagens (línguas Q1-5 e Q6-45). Comum aos lotes r2020dig_D1_lote10 em diante.

Resolução às cegas: letras anotadas antes de ver gabarito e Descomplica (no cabeçalho de cada lote).
Endereços e letras do Descomplica: docs/status/listas/descomplica_2020_digital_D1_LC.txt (links da página de índice;
cada página aberta em 02/01/2027 e casada pelas alternativas; todas mostram só a letra, igual à do banco).
"""
from base import cl, mc, salvar
from r2020dig_D1_comum import DESC_IDX, PROVA, RAIZ, _B, fontes, recs, recsp, registrar, topico

SLUG = {}
for _l in (RAIZ / "docs/status/listas/descomplica_2020_digital_D1_LC.txt").read_text(encoding="utf-8").split("\n"):
    if _l:
        _k, _letra, _u = _l.split()
        SLUG[_k] = _u[len(DESC_IDX) + 1:]

LP, ARTES, EF = "Língua Portuguesa", "Artes", "Educação Física"
TEXTO, ARTIS, LIT = "Estudo do texto", "Produção e recepção de textos artísticos", "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
PORT = "Estudo dos aspectos linguísticos da língua portuguesa"
CORPO, DIG = "Estudo das práticas corporais", "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
EN, ES = "Língua Inglesa", "Língua Espanhola"
LE = "Língua estrangeira: leitura e gramática (complemento)"
GLOBAL, VOC = "Compreensão global", "Vocabulário e expressões"


def c(disciplina, conteudo, prefixo, sub):
    return cl(disciplina, conteudo, topico("LC", prefixo), sub)


def ce(disciplina, prefixo, sub):
    return c(disciplina, LE, prefixo, sub)


def _q(k):
    n, _, lingua = k.partition("-")
    return _B[f"2020-digital-D1-CD1-Q{int(n):03d}" + (f"-{lingua}" if lingua else "")]


def analise(k, objetivo, facilita, dificulta, argumento, extra):
    h = _q(k)["habilidade"]
    cod, txt = h["codigo"], (h.get("texto") or "").rstrip(".")
    assert cod + " " in argumento, f"{k}: o argumento precisa citar {cod}"
    return (f"**Objetivo:** {objetivo}\n\n**O que facilita:** {facilita}\n\n**O que dificulta:** {dificulta}"
            "\n\n**Fonte:** a página do Descomplica mostra só a letra, igual à do gabarito oficial; a explicação foi "
            "escrita aqui a partir do enunciado."
            + (f"\n\n{extra}" if extra else "")
            + f"\n\n**Dados do INEP:** habilidade {cod} de Linguagens ({txt[0].lower() + txt[1:]})."
            + f"\n\n**Habilidade na questão:** {argumento}")


F = {}


def q(k, enun, correta, dist, dica, classif, objetivo, facilita, dificulta, argumento, sala, atual, extra=""):
    assert set(dist) == set("ABCDE") - {_q(k)["gabarito"]}, f"{k}: distratores não batem com o gabarito"
    assert correta.rstrip().endswith(f"**{_q(k)['gabarito']}**."), f"{k}: letra da correta"
    registrar(k, SLUG[k])
    F[k] = mc(enun, correta, dist, dica, recs(k), classif,
              analise(k, objetivo, facilita, dificulta, argumento, extra), sala, atual, recsp(k), fontes(k))
    F[k]["pesquisado_em"] = "2027-01-02"


def gravar():
    salvar(PROVA, F)

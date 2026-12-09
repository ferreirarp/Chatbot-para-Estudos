#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 1º dia (caderno 1, azul): recursos e funções comuns aos lotes r2016reg_D1_*.

Em 2016 o 1º dia era Ciências Humanas (Q1-45) e Ciências da Natureza (Q46-90).
Todas as URLs registradas pelos lotes apareceram em resultados de busca desta sessão (WebSearch, dez. 2026);
nenhuma foi montada à mão. Este módulo não grava nada: cada lote chama salvar().
"""
import json
from pathlib import Path

from base import novo, rec, recp

PROVA = "2016_regular_D1_CD1"
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# Índice das questões do 1º dia no Descomplica (apareceu em várias buscas)
DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2016/primeiro-dia"
novo("desc16", "Prova do ENEM 2016, 1º dia: questões comentadas (Descomplica)", DESC_IDX, "comentario")

# Resoluções específicas de cada questão vistas nas buscas: n -> [(chave, título, url)]
LINKS = {}


def link(n, chave, titulo, url):
    """Registra uma resolução da questão n cuja URL apareceu numa busca desta sessão."""
    novo(chave, titulo, url, "comentario")
    LINKS.setdefault(n, []).append((chave, titulo, url))


def desc(n, url):
    link(n, f"d16_{n}", f"Questão {n} da prova azul do 1º dia do ENEM 2016 (Descomplica)", url)


def ass(n, url):
    link(n, f"ass16_{n}", f"Questão {n}, caderno azul do ENEM 2016, dia 1 (Plataforma Assaad)", url)


def ag(n, titulo, url):
    link(n, f"ag16_{n}", f"ENEM 2016: {titulo} (Projeto Agatha)", url)


# Crédito de cada resolução, pelo começo da chave
_CRED = (("d16_", "Descomplica"), ("ass16_", "Plataforma Assaad"), ("ag16_", "Projeto Agatha"))


def chaves(n):
    return [k for k, _t, _u in LINKS.get(n, [])]


def recs(n, *extras):
    """Recursos do estudante: a 1ª resolução explica a correta; as outras servem de análise extra.
    Sem resolução específica, entra o índice do Descomplica como dica de estudo."""
    r = []
    for i, k in enumerate(chaves(n)):
        cred = next(c for p, c in _CRED if k.startswith(p))
        r.append(rec(k, "correta" if i == 0 else "analise", cred))
    if not r:
        r.append(rec("desc16", "dica", "Descomplica"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(n, *extras):
    """Recursos do professor: as mesmas resoluções (ou o índice, se não houver) e leituras extras."""
    return recp(*((chaves(n) or ["desc16"]) + list(extras)))


def fontes(n, *extra):
    return tuple(u for _k, _t, u in LINKS.get(n, [])) + extra


# ---- dados do INEP lidos do banco (os mesmos que ver.py mostra) ----
_RAIZ = Path(__file__).resolve().parents[2]
_s = (_RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2016-regular-D1-CD1-Q")}
_AREA = {"CH": "Ciências Humanas", "CN": "Ciências da Natureza"}


def inep(n):
    """Parágrafo final da análise: habilidade, dificuldade (ou o descarte da nota)."""
    q = _B[f"2016-regular-D1-CD1-Q{n:03d}"]
    h, d = q.get("habilidade") or {}, q.get("dificuldade") or {}
    partes = []
    if h.get("chave"):
        area, hab = h["chave"].split(" ", 1)
        partes.append(f"habilidade {hab} de {_AREA.get(area, area)} ({h['texto'].rstrip('.')})")
    if d.get("nivel"):
        partes.append(f"dificuldade {d['nivel'].lower()} (nota equivalente {d['nota_equivalente']})")
    if q.get("descartada_da_nota"):
        partes.append("questão descartada do cálculo da nota pelo INEP (não anulada), com o motivo registrado "
                      f"nos dados do INEP: \"{q.get('motivo_descarte')}\"")
    return "\n\n**Dados do INEP:** " + "; ".join(partes) + "." if partes else ""


FONTE = ("\n\n**Fonte:** a resolução publicada desta questão (ver recursos) concorda com o gabarito oficial; "
         "a resposta foi refeita aqui antes de gravar.")


def sem_fonte(c1, c2, letra):
    """Nota da regra 8: sem resolução publicada encontrada, resolução por dois caminhos."""
    return ("\n\n**Fontes:** não encontramos resolução publicada desta questão nas buscas desta sessão "
            "(o limite de buscas acabou antes). "
            f"Resolvemos por dois caminhos: (1) {c1}; (2) {c2}. "
            f"Os dois levam à letra {letra}, que é o gabarito oficial.")


def nota(n, c1=None, c2=None):
    """FONTE quando há resolução publicada da questão n; senão, a nota da regra 8 (precisa de c1 e c2)."""
    if LINKS.get(n):
        return FONTE
    letra = _B[f"2016-regular-D1-CD1-Q{n:03d}"]["gabarito"]
    return sem_fonte(c1, c2, letra)

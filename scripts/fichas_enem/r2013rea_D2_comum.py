#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação (PPL; no projeto, "reaplicacao"), 2º dia, caderno 6 cinza: recursos e funções comuns
aos lotes r2013rea_D2_*.

Ordem antiga dos dias: em 2013 o 2º dia tem Linguagens (Q91-135; Q91-95 em inglês ou espanhol) e Matemática
(Q136-180). Chaves sempre em texto ("96", "91-ingles", "91-espanhol"), iguais em registrar(), recs() e no
dicionário de fichas.
Nenhuma URL foi montada à mão. O índice do Descomplica deste dia apareceu na busca (firecrawl, 22/12/2026) e foi
aberto com firecrawl; o final do endereço de cada questão foi copiado da lista de links desse índice, salva em
docs/status/listas/descomplica_2013rea_D2.txt (o índice tem duas "Questão 100" e não lista a 112: conferir o texto).
As páginas da Plataforma Assaad não podem ser abertas (o proxy bloqueia o site).
Texto e figuras conferidos no PDF do INEP (baixar() de scripts/comum.py, chave (2013, "reaplicacao", 2, 6);
o INEP publica o arquivo com "D1" no nome: .cache/enem/2013/2013_PV_reaplicacao_PPL_D1_CD6.pdf, 32 páginas; a capa
diz 2º dia, caderno 6 cinza). Matemática: o texto extraído perde números; conferir na imagem da página
(pdftoppm -f N -l M -r 70 -png).

Esta aplicação não tem dados do INEP no banco (ver.py mostra "INEP None"): as fichas não trazem habilidade
(a regra 10 não se aplica) nem nível de dificuldade.
"""
from base import novo, rec, recp

PROVA = "2013_reaplicacao_D2_CD6"

DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2013-segunda-aplicacao/segundo-dia"
novo("desc13r2", "Prova do ENEM 2013, 2ª aplicação, 2º dia: questões comentadas (Descomplica)", DESC_IDX, "comentario")

# Disciplinas (como em data/enem/taxonomia.json). Artes e Educação Física: definir no lote, se aparecerem.
ING, ESP, POR, MAT = "Língua Inglesa", "Língua Espanhola", "Língua Portuguesa", "Matemática"

# Preenchidos por registrar(): chave da questão (texto) -> URL
DESC, ASSAAD, AGATHA, OUTRAS = {}, {}, {}, {}
# Questões cuja resolução publicada apareceu SEM a letra visível (ver nota()).
SEM_LETRA = set()


def rotulo(k):
    """Texto da questão para títulos: "96" -> "96"; "91-ingles" -> "91 (inglês)"."""
    if "-" in k:
        n, lingua = k.split("-")
        return f"{n} ({'inglês' if lingua == 'ingles' else 'espanhol'})"
    return k


def registrar(k, desc=None, assaad=None, agatha=None, outra=None, sem_letra=False):
    """Registra os links de resolução da questão k (texto; todos vistos em busca ou na lista de links do índice).
    desc: final do endereço da página do Descomplica (depois do índice)."""
    assert isinstance(k, str), "chave sempre em texto"
    if desc:
        DESC[k] = DESC_IDX + "/" + desc
        novo(f"d13r2_{k}", f"Resolução da questão {rotulo(k)} do 2º dia do ENEM 2013, 2ª aplicação (Descomplica)",
             DESC[k], "comentario")
    if assaad:
        ASSAAD[k] = assaad
        novo(f"a13r2_{k}", f"Resolução comentada da questão {rotulo(k)}, 2º dia do ENEM PPL 2013 (Plataforma Assaad)",
             assaad, "comentario")
    if agatha:
        AGATHA[k] = agatha
        novo(f"g13r2_{k}", f"Resolução da questão {rotulo(k)} do 2º dia do ENEM PPL 2013 (Projeto Agatha)",
             agatha, "comentario")
    if outra:
        titulo, url, tipo = outra
        OUTRAS[k] = url
        novo(f"o13r2_{k}", titulo, url, tipo)
    if sem_letra:
        SEM_LETRA.add(k)


def _tem(k):
    return any(k in d for d in (DESC, ASSAAD, AGATHA, OUTRAS))


def recs(k, *extras):
    """Recursos do estudante: a resolução do Descomplica (ou, sem ela, a da Plataforma Assaad) e a do Projeto Agatha."""
    r = []
    if k in DESC:
        r.append(rec(f"d13r2_{k}", "correta", "Descomplica"))
    elif k in ASSAAD:
        r.append(rec(f"a13r2_{k}", "correta", "Plataforma Assaad"))
    if k in AGATHA:
        r.append(rec(f"g13r2_{k}", "correta", "Projeto Agatha"))
    if k in OUTRAS:
        r.append(rec(f"o13r2_{k}", "correta"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: todas as resoluções vistas e leituras extras."""
    ch = [f"{p}_{k}" for p, d in (("d13r2", DESC), ("a13r2", ASSAAD), ("g13r2", AGATHA), ("o13r2", OUTRAS)) if k in d]
    return recp(*(ch + list(extras) or ["desc13r2"]))


def fontes(k):
    """URLs consultadas para a questão k."""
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

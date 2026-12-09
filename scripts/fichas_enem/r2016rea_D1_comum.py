"""ENEM 2016, 3ª aplicação (PPL; no projeto "reaplicacao"), 1º dia, caderno 9 branco: constantes e links comuns.

Ordem antiga dos dias: Q1-45 Ciências Humanas, Q46-90 Ciências da Natureza.
Esta aplicação não está nos microdados do INEP: as fichas não citam habilidade nem nível de dificuldade.

Todas as URLs abaixo apareceram em resultados de busca (WebSearch) desta sessão, com título que identifica a
questão do ENEM PPL 2016, caderno branco (9); a lista é explícita, nunca montada por fórmula.
"""
from base import novo

PROVA = "2016_reaplicacao_D1_CD9"
GEO, HIS, SOC, FIL = "Geografia", "História", "Sociologia", "Filosofia"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# Conteúdos de Humanas (exatamente como em data/enem/taxonomia.json)
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
REP = "Representação espacial"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"

# Plataforma Assaad: "Questão NN, caderno branco (9) do ENEM PPL 2016" (só endereços vistos em busca)
ASSAAD = {
    1: "https://plataformaassaad.com.br/?p=24128",
    2: "https://plataformaassaad.com.br/?p=24134",
    4: "https://plataformaassaad.com.br/?p=24140",
    6: "https://plataformaassaad.com.br/?p=24145",
    15: "https://plataformaassaad.com.br/?p=24302",
    16: "https://plataformaassaad.com.br/?p=24305",
    17: "https://plataformaassaad.com.br/?p=24308",
    18: "https://plataformaassaad.com.br/?p=24310",
    20: "https://plataformaassaad.com.br/?p=24315",
    22: "https://plataformaassaad.com.br/?p=24384",
    23: "https://plataformaassaad.com.br/?p=24395",
    24: "https://plataformaassaad.com.br/?p=24399",
    29: "https://plataformaassaad.com.br/?p=24792",
    34: "https://plataformaassaad.com.br/?p=24121",
    35: "https://plataformaassaad.com.br/?p=24123",
    44: "https://plataformaassaad.com.br/?p=24169",
}

# Índice e prova (vistos em busca)
novo("pa16p_indice", "ENEM 2016 PPL: questões resolvidas por caderno (Plataforma Assaad)",
     "https://plataformaassaad.com.br/blog/enem-2016-ppl/", "comentario")
novo("prova16p_d1", "ENEM 2016 PPL, 1º dia, caderno branco: prova em PDF (Estratégia Vestibulares)",
     "https://vestibulares.estrategia.com/portal/wp-content/uploads/2023/11/2016-ppl-1dia-branco-prova.pdf",
     "apostila")
IND = "pa16p_indice"
PROVA_PDF = "prova16p_d1"


def pa(n, desc):
    """Registra a resolução da Plataforma Assaad da questão n e devolve (chave, url)."""
    url = ASSAAD[n]
    chave = f"pa16p{n}"
    novo(chave, f"ENEM PPL 2016, caderno branco (9), questão {n:02d}: {desc} (resolução, Plataforma Assaad)", url,
         "comentario")
    return chave, url


def tem(n):
    return n in ASSAAD


def links(n, desc):
    """Devolve (recursos do estudante, recursos do professor, fontes) para a questão n."""
    if tem(n):
        k, u = pa(n, desc)
        return [k], [k, IND, PROVA_PDF], (u,)
    return [], [IND, PROVA_PDF], ()


SEM_RES = ("**Sem resolução publicada localizada** nas buscas desta sessão: a questão foi resolvida duas vezes, "
           "por caminhos diferentes, antes de gravar (regra 8). ")


def ficha(n, desc, enun, correta, dist, dica, classif, objetivo, facilita, dificulta, em_sala, atualidades,
          extra_est=(), extra_prof=(), nota=""):
    """Monta a ficha da questão n no padrão dos lotes (sem dados do INEP, que esta aplicação não tem).

    extra_est: recursos de apoio já montados com rec(); extra_prof: chaves de recursos extras do professor;
    nota: observação final da análise (divergência, erro nos dados etc.)."""
    from base import mc, rec, recp
    est, prof, fontes = links(n, desc)
    recursos = [rec(k, "correta", "Plataforma Assaad") for k in est] + list(extra_est)
    analise = (f"**Objetivo:** {objetivo}\n\n**O que facilita:** {facilita}\n\n**O que dificulta:** {dificulta}")
    if not est:
        analise += "\n\n" + SEM_RES.strip()
    if nota:
        analise += "\n\n" + nota
    return mc(enun, correta, dist, dica, recursos, classif, analise, em_sala, atualidades,
              recp(*prof, *extra_prof), fontes)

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
    3: "https://plataformaassaad.com.br/?p=24137",
    4: "https://plataformaassaad.com.br/?p=24140",
    5: "https://plataformaassaad.com.br/?p=24143",
    6: "https://plataformaassaad.com.br/?p=24145",
    7: "https://plataformaassaad.com.br/?p=24147",
    8: "https://plataformaassaad.com.br/?p=24150",
    9: "https://plataformaassaad.com.br/?p=24152",
    10: "https://plataformaassaad.com.br/?p=24154",
    11: "https://plataformaassaad.com.br/?p=24287",
    12: "https://plataformaassaad.com.br/?p=24290",
    13: "https://plataformaassaad.com.br/?p=24296",
    14: "https://plataformaassaad.com.br/?p=24299",
    15: "https://plataformaassaad.com.br/?p=24302",
    16: "https://plataformaassaad.com.br/?p=24305",
    17: "https://plataformaassaad.com.br/?p=24308",
    18: "https://plataformaassaad.com.br/?p=24310",
    19: "https://plataformaassaad.com.br/?p=24313",
    20: "https://plataformaassaad.com.br/?p=24315",
    21: "https://plataformaassaad.com.br/?p=24381",
    22: "https://plataformaassaad.com.br/?p=24384",
    23: "https://plataformaassaad.com.br/?p=24395",
    24: "https://plataformaassaad.com.br/?p=24399",
    25: "https://plataformaassaad.com.br/?p=24402",
    26: "https://plataformaassaad.com.br/?p=24410",
    27: "https://plataformaassaad.com.br/?p=24784",
    28: "https://plataformaassaad.com.br/?p=24790",
    29: "https://plataformaassaad.com.br/?p=24792",
    30: "https://plataformaassaad.com.br/?p=24797",
    31: "https://plataformaassaad.com.br/?p=24109",
    32: "https://plataformaassaad.com.br/?p=24117",
    33: "https://plataformaassaad.com.br/?p=24119",
    34: "https://plataformaassaad.com.br/?p=24121",
    35: "https://plataformaassaad.com.br/?p=24123",
    36: "https://plataformaassaad.com.br/?p=24125",
    37: "https://plataformaassaad.com.br/?p=24127",
    38: "https://plataformaassaad.com.br/?p=24130",
    39: "https://plataformaassaad.com.br/?p=24159",
    40: "https://plataformaassaad.com.br/?p=24161",
    41: "https://plataformaassaad.com.br/?p=24163",
    42: "https://plataformaassaad.com.br/?p=24165",
    43: "https://plataformaassaad.com.br/?p=24167",
    44: "https://plataformaassaad.com.br/?p=24169",
    45: "https://plataformaassaad.com.br/?p=24171",
    46: "https://plataformaassaad.com.br/?p=24177",
    47: "https://plataformaassaad.com.br/?p=24179",
    48: "https://plataformaassaad.com.br/?p=24181",
    49: "https://plataformaassaad.com.br/?p=24183",
    50: "https://plataformaassaad.com.br/?p=24185",
    51: "https://plataformaassaad.com.br/?p=24319",
    52: "https://plataformaassaad.com.br/?p=24321",
    53: "https://plataformaassaad.com.br/?p=24323",
    54: "https://plataformaassaad.com.br/?p=24325",
    55: "https://plataformaassaad.com.br/?p=24327",
    56: "https://plataformaassaad.com.br/?p=24329",
    57: "https://plataformaassaad.com.br/?p=24331",
    58: "https://plataformaassaad.com.br/?p=24333",
    59: "https://plataformaassaad.com.br/questao-59-caderno-branco-9-do-enem-ppl-2016/",
    60: "https://plataformaassaad.com.br/?p=24337",
    61: "https://plataformaassaad.com.br/?p=24576",
    62: "https://plataformaassaad.com.br/?p=24583",
    63: "https://plataformaassaad.com.br/?p=24590",
    64: "https://plataformaassaad.com.br/?p=24592",
    65: "https://plataformaassaad.com.br/?p=24597",
    66: "https://plataformaassaad.com.br/?p=24600",
    67: "https://plataformaassaad.com.br/?p=24603",
    68: "https://plataformaassaad.com.br/?p=24605",
    69: "https://plataformaassaad.com.br/?p=24609",
    70: "https://plataformaassaad.com.br/?p=24615",
    71: "https://plataformaassaad.com.br/?p=24643",
    73: "https://plataformaassaad.com.br/?p=24661",
    74: "https://plataformaassaad.com.br/?p=24664",
    75: "https://plataformaassaad.com.br/?p=24668",
    76: "https://plataformaassaad.com.br/?p=24671",
    77: "https://plataformaassaad.com.br/?p=24676",
    78: "https://plataformaassaad.com.br/?p=24683",
    79: "https://plataformaassaad.com.br/?p=24727",
    80: "https://plataformaassaad.com.br/?p=24731",
    81: "https://plataformaassaad.com.br/?p=24736",
    82: "https://plataformaassaad.com.br/?p=24739",
    83: "https://plataformaassaad.com.br/?p=24743",
    84: "https://plataformaassaad.com.br/?p=24750",
    85: "https://plataformaassaad.com.br/?p=24756",
    86: "https://plataformaassaad.com.br/?p=24760",
    87: "https://plataformaassaad.com.br/?p=24762",
    88: "https://plataformaassaad.com.br/?p=24765",
    89: "https://plataformaassaad.com.br/?p=24770",
    90: "https://plataformaassaad.com.br/?p=24774",
}

# Projeto Agatha ("enem 2016 3 aplicacao"), vistos em busca
AGATHA = {
    38: "https://projetoagathaedu.com.br/resolucao-questoes-enem/historia/moderna-1/20-enem-ppl-2016-a-segunda-revolucao-industrial-no-final-do-seculo-xix-e-inicio-do-seculo-xx-nos.php",
    42: "https://projetoagathaedu.com.br/resolucao-questoes-enem/historia/guerra-fria/04-enem-2016-3-aplicacao-a-guerra-fria-foi-acima-de-tudo-um-produto-da-heterogeneidade-no.php",
    48: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/hidrostatica/06-enem-ppl-2016-um-navio-petroleiro-e-capaz-de-transportar-milhares-de-toneladas-de-carga-neste-caso-uma-grande.php",
    50: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-4/02-enem-2016-3-aplicacao-em-uma-floresta-existiam-duas-populacoes-herbivoras-que-habitavam-o-mesmo-ambiente-a.php",
    55: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletricidade-2/01-enem-2016-3-aplicacao-uma-familia-adquiriu-um-televisor-e-no-manual-do-usuario-constavam-a.php",
    56: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/respiracao-celular-e-fermentacao/02-enem-2016-3-aplicacao-na-preparacao-da-massa-do-pao-presente-na-mesa-do-cafe-da-maioria-dos-brasileiros.php",
    59: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/evolucao/14-enem-2016-3-aplicacao-o-cladograma-representa-relacoes-filogeneticas-entre-os-vertebrados.php",
    60: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/biotecnologia-1/27-enem-2016-3-aplicacao-nem-sempre-e-seguro-colocar-virus-inteiros-numa-vacina-alguns-sao-tao-perigosos-que.php",
    67: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/biotecnologia-1/28-enem-2016-3-aplicacao-apos-a-germinacao-normalmente-os-tomates-produzem-uma-proteina-que-os-faz-amolecer.php",
    68: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletromagnetismo/07-enem-2016-3-aplicacao-em-midias-opticas-como-c-ds-dvds-e-blue-rays-a-informacao-e-representada-na-forma-de.php",
    72: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-4/04-enem-2016-3-aplicacao-na-tirinha-o-processo-mencionado-pelo-molusco-esta-relacionado-a-um-mecanismo-de.php",
    78: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/ondulatoria-1/19-enem-2016-3-aplicacao-em-26-de-dezembro-de-2004-um-tsunami-devastador-originado-a-partir-de-um-terremoto.php",
    80: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/genetica-1/22-enem-2016-3-aplicacao-os-individuos-de-uma-populacao-de-uma-pequena-cidade-fundada-por-uma-familia-de.php",
    82: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletricidade-2/03-enem-2016-3-aplicacao-o-choque-eletrico-e-uma-sensacao-provocada-pela-passagem-de-corrente.php",
    83: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletricidade-2/04-enem-2016-3-aplicacao-em-um-laboratorio-sao-apresentados-aos-alunos-uma-lampada-com.php",
    85: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/genetica-1/23-enem-2016-3-aplicacao-para-verificar-a-eficacia-do-teste-de-dna-na-determinacao-de-paternidade-cinco.php",
    86: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-4/06-enem-2016-3-aplicacao-para-o-consumidor-e-praticamente-impossivel-identificar-a-diferenca-entre-a-sacola.php",
    87: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/fisica-moderna/06-enem-2016-ppl-algumas-criancas-ao-brincarem-de-esconde-esconde-tapam-os-olhos-com-as-maos-acreditando-que-ao.php",
    88: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-4/07-enem-2016-3-aplicacao-o-descarte-do-oleo-de-cozinha-na-rede-de-esgotos-gera-diversos-problemas-ambientais.php",
}
novo("ag16p_quim", "Química: Enem 2016, 3ª aplicação, questões resolvidas (Projeto Agatha)",
     "https://www.projetoagathaedu.com.br/questoes-enem/resolucao-quimica/por-ano/2016-3.php", "comentario")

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
    est, fontes = [], []
    if tem(n):
        k, u = pa(n, desc)
        est.append(k)
        fontes.append(u)
    if n in AGATHA:
        k = f"ag16p{n}"
        novo(k, f"ENEM 2016, 3ª aplicação, questão {n}: {desc} (resolução, Projeto Agatha)", AGATHA[n], "comentario")
        est.append(k)
        fontes.append(AGATHA[n])
    return est, est + [IND, PROVA_PDF], tuple(fontes)


SEM_RES = ("**Sem resolução publicada localizada** nas buscas desta sessão: a questão foi resolvida duas vezes, "
           "por caminhos diferentes, antes de gravar (regra 8). ")


def ficha(n, desc, enun, correta, dist, dica, classif, objetivo, facilita, dificulta, em_sala, atualidades,
          extra_est=(), extra_prof=(), nota=""):
    """Monta a ficha da questão n no padrão dos lotes (sem dados do INEP, que esta aplicação não tem).

    extra_est: recursos de apoio já montados com rec(); extra_prof: chaves de recursos extras do professor;
    nota: observação final da análise (divergência, erro nos dados etc.)."""
    from base import mc, rec, recp
    est, prof, fontes = links(n, desc)
    recursos = [rec(k, "correta", "Projeto Agatha" if k.startswith("ag") else "Plataforma Assaad") for k in est]
    recursos += list(extra_est)
    if not recursos:
        # Sem resolução publicada nem apoio extra: a lista do estudante não fica vazia; entra a prova em PDF
        recursos.append(rec(PROVA_PDF, "enunciado"))
    analise = (f"**Objetivo:** {objetivo}\n\n**O que facilita:** {facilita}\n\n**O que dificulta:** {dificulta}")
    if not est:
        analise += "\n\n" + SEM_RES.strip()
    if nota:
        analise += "\n\n" + nota
    return mc(enun, correta, dist, dica, recursos, classif, analise, em_sala, atualidades,
              recp(*prof, *extra_prof), fontes)

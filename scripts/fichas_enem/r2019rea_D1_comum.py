"""ENEM 2019, reaplicação/PPL, 1º dia (caderno 1, azul): constantes e recursos comuns aos lotes.

Todas as URLs abaixo apareceram em resultados de busca (WebSearch) desta sessão; a lista é
explícita (endereços curtos "?p=" da Plataforma Assaad), nunca montada por fórmula a partir
de um número que não tenha aparecido.
"""
from base import novo

PROVA = "2019_reaplicacao_D1_CD1"
POR, ING, ESP = "Língua Portuguesa", "Língua Inglesa", "Língua Espanhola"
EF, ART = "Educação Física", "Artes"
GEO, HIS, SOC, FIL = "Geografia", "História", "Sociologia", "Filosofia"

# Conteúdos (exatamente como em data/enem/taxonomia.json)
TX = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
ASPD = "Estudo dos aspectos linguísticos em diferentes textos"
DIG = "Estudo dos gêneros digitais"
LE = "Língua estrangeira: leitura e gramática (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
GRA = "Gramática da língua portuguesa (complemento)"
PC = "Estudo das práticas corporais"
PA = "Produção e recepção de textos artísticos"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
REP = "Representação espacial"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"

# Tópicos longos usados com frequência
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
MODOS = "modos de organização da composição textual"
REG = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
       "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
COES = ("uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos "
        "textos ou à construção da micro estrutura do texto")
MACRO = "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)"
GENLIT = ("associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros "
          "(épico/narrativo, lírico e dramático) e formas diversas")
REPLIT = "representação literária: natureza, função, organização e estrutura do texto literário"
PROCLIT = "produção literária e processo social"

A = "https://plataformaassaad.com.br/"
# questão -> caminho da página da Plataforma Assaad (somente endereços que apareceram em busca,
# com título ou trecho que identifica a questão do ENEM 2019 PPL)
ASSAAD = {
    "1-ingles": "questao-01-caderno-azul-do-enem-ppl-2019-ingles/",
    "2-ingles": "?p=21132",
    "3-ingles": "?p=21135",
    "4-ingles": "?p=21138",
    "5-ingles": "?p=21140",
    "1-espanhol": "questao-01-caderno-azul-do-enem-ppl-2019-espanhol/",
    "2-espanhol": "?p=21146",
    "3-espanhol": "?p=21148",
    "4-espanhol": "?p=21151",
    "5-espanhol": "?p=21153",
    "6": "?p=21155", "7": "?p=21157", "8": "questao-08-caderno-azul-do-enem-ppl-2019/", "9": "?p=21164",
    "10": "?p=21166", "11": "?p=21169", "12": "?p=21172", "13": "?p=21175", "14": "?p=21179", "15": "?p=21182",
    "16": "questao-16-caderno-azul-do-enem-ppl-2019/", "17": "?p=21294", "18": "?p=21298", "19": "?p=21303",
    "20": "?p=21305", "21": "?p=21397", "22": "?p=21401", "23": "?p=21405", "24": "?p=21409", "25": "?p=21412",
    "26": "?p=21415", "27": "?p=21418", "28": "?p=21420", "29": "questao-29-caderno-azul-do-enem-ppl-2019/",
    "30": "?p=21427", "31": "?p=21043", "32": "?p=21046", "33": "?p=21048", "34": "?p=21050", "35": "?p=21052",
    "36": "?p=21188", "37": "?p=21190", "38": "?p=21232", "39": "?p=21238", "40": "?p=21240",
    "41": "?p=21308", "42": "?p=21310", "43": "?p=21313", "44": "?p=21316", "45": "?p=21319",
}

INDICE = A + "blog/enem-2019-ppl/"
novo("assaad19_indice", "ENEM 2019 PPL: índice das questões resolvidas (Plataforma Assaad)", INDICE, "comentario")


def pa(q, desc):
    """Registra a resolução da Plataforma Assaad da questão q e devolve (chave, url)."""
    url = A + ASSAAD[q]
    chave = "pa19r" + q
    n, _, lingua = q.partition("-")
    rotulo = f"{n} ({ {'ingles': 'inglês', 'espanhol': 'espanhol'}[lingua]})" if lingua else n
    novo(chave, f"ENEM 2019 PPL, questão {rotulo}: {desc} (resolução comentada, Plataforma Assaad)", url, "comentario")
    return chave, url


def inep(h, nivel, nota, desc=""):
    """Linha padrão com os dados do INEP mostrados por ver.py."""
    d = f" ({desc})" if desc else ""
    return f"**Dados do INEP:** habilidade {h}{d}; {nivel} (cerca de {nota} pontos)."

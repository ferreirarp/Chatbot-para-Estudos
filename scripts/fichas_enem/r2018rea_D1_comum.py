"""ENEM 2018, reaplicação/PPL, 1º dia (caderno 13, azul): constantes e recursos comuns aos lotes.

Todas as URLs abaixo apareceram em resultados de busca (WebSearch) desta sessão, com título
identificando a questão do ENEM PPL 2018; a lista é explícita, nunca montada por fórmula.
"""
from base import novo

PROVA = "2018_reaplicacao_D1_CD13"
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
ARTIC = ("articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado "
         "ao momento de sua produção")

A = "https://plataformaassaad.com.br/"
# questão -> caminho da página da Plataforma Assaad (somente endereços que apareceram em busca,
# com título que identifica a questão do ENEM PPL 2018); preenchido lote a lote
ASSAAD = {
    "1-ingles": "?p=22565", "2-ingles": "?p=22569", "3-ingles": "?p=22571", "4-ingles": "?p=22570",
    "5-ingles": "?p=22572",
    "1-espanhol": "?p=22600", "2-espanhol": "?p=22605", "3-espanhol": "?p=22604", "4-espanhol": "?p=22603",
    "5-espanhol": "?p=22602",
    "6": "?p=22573", "7": "?p=22577", "8": "?p=22574", "9": "?p=22576", "10": "?p=22575",
    "11": "?p=22663", "12": "?p=22664", "13": "?p=22667", "14": "?p=22672", "15": "?p=22673",
}

INDICE = A + "blog/enem-2018-ppl/"
novo("assaad18r_indice", "ENEM 2018 PPL: índice das questões resolvidas (Plataforma Assaad)", INDICE, "comentario")


def pa(q, desc):
    """Registra a resolução da Plataforma Assaad da questão q e devolve (chave, url)."""
    url = A + ASSAAD[q]
    chave = "pa18r" + q
    n, _, lingua = q.partition("-")
    rotulo = f"{n} ({ {'ingles': 'inglês', 'espanhol': 'espanhol'}[lingua]})" if lingua else n
    novo(chave, f"ENEM 2018 PPL, questão {rotulo}: {desc} (resolução comentada, Plataforma Assaad)", url, "comentario")
    return chave, url


def inep(h, nivel, nota, desc=""):
    """Linha padrão com os dados do INEP mostrados por ver.py."""
    d = f" ({desc})" if desc else ""
    return f"**Dados do INEP:** habilidade {h}{d}; {nivel} (cerca de {nota} pontos)."

"""ENEM 2017, reaplicação/PPL (2ª aplicação), 1º dia (caderno 1, azul): constantes e recursos comuns aos lotes.

Todas as URLs abaixo apareceram em resultados de busca (WebSearch) desta sessão, com título
identificando a questão do ENEM 2017 Segunda Aplicação / PPL; a lista é explícita, nunca montada
por fórmula. (A 2ª aplicação e o PPL de 2017 usaram o mesmo caderno, aplicado em 12 e 13/12/2017.)
"""
from base import novo

PROVA = "2017_reaplicacao_D1_CD1"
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

# Descomplica: página de cada questão ("Questão NN da prova azul do primeiro dia do Enem 2017 Segunda Aplicação").
# Somente endereços vistos em resultados de busca desta sessão; preenchido lote a lote.
DCB = "https://descomplica.com.br/gabarito-enem/questoes/2017-segunda-aplicacao/primeiro-dia/"
DESCOMPLICA = {
    "1-ingles": "four-oxen-lion-lion-used-prowl-field-four-oxen-used-live-many/",
    "2-ingles": "furniture-burns-quicker-firefighters-reconsider-tactics/",
    "3-ingles": "proposta-da-capa-da-revista-associando-aspectos-verbais-e-visuais-transmite-seguinte-mensagem/",
    "4-ingles": "synopsis-filmed-nearly-three-years-waste-land/",
    "5-ingles": "youre-hear-message-wherever-stand-im-calling-every-woman/",
    "1-espanhol": "ciudad-de-mexico-jose-rodriguez-camina-junto-su-nieto-frente-al-altar-gigante/",
    "2-espanhol": "e-comum-fazer-trocadilhos-com-ditos-populares-para-recriar-sentidos/",
    "3-espanhol": "en-la-republica-democratica-del-congo-menos-del-29-de-la-poblacion-rural-tiene-acceso/",
    "4-espanhol": "o-texto-publicitario-objetiva-adesao-publico-uma-campanha-ambiental/",
    "5-espanhol": "un-gran-disco-rojo-siluetas-de-manos-y-flguras-animales-que-decoran-las-paredes/",
}

# Plataforma Assaad ("Questão NN, caderno azul do ENEM PPL 2017"): só endereços vistos em busca.
PAB = "https://plataformaassaad.com.br/"
ASSAAD = {
    "1-ingles": "?p=22313", "2-ingles": "?p=22315", "3-ingles": "?p=22317", "4-ingles": "?p=22320",
    "1-espanhol": "?p=22326", "5-espanhol": "?p=22372",
}

# Projeto Agatha (título com "enem ppl 2017"), vistos em busca
AGB = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
AGATHA = {
    "4-ingles": "artes/arte-visual/04-enem-ppl-2017-vik-muniz-e-um-artista-plastico-brasileiro-radicado-em-nova-york.php",
}

INDICE = "https://descomplica.com.br/gabarito-enem/questoes/2017-segunda-aplicacao/primeiro-dia"
novo("dc17r_indice", "Enem 2017 Segunda Aplicação, 1º dia: questões com gabarito comentado (Descomplica)", INDICE,
     "comentario")


def _rotulo(q):
    n, _, lingua = q.partition("-")
    return f"{n} ({ {'ingles': 'inglês', 'espanhol': 'espanhol'}[lingua]})" if lingua else n


def dc(q, desc):
    """Registra a resolução do Descomplica da questão q e devolve (chave, url)."""
    url = DCB + DESCOMPLICA[q]
    chave = "dc17r" + q
    novo(chave, f"Enem 2017 2ª aplicação, questão {_rotulo(q)}: {desc} (gabarito comentado, Descomplica)", url,
         "comentario")
    return chave, url


def pa(q, desc):
    """Registra a resolução da Plataforma Assaad da questão q e devolve (chave, url)."""
    url = PAB + ASSAAD[q]
    chave = "pa17r" + q
    novo(chave, f"ENEM PPL 2017, questão {_rotulo(q)}: {desc} (resolução comentada, Plataforma Assaad)", url,
         "comentario")
    return chave, url


def ag(q, desc):
    """Registra a resolução do Projeto Agatha da questão q e devolve (chave, url)."""
    url = AGB + AGATHA[q]
    chave = "ag17r" + q
    novo(chave, f"ENEM PPL 2017: {desc} (resolução, Projeto Agatha)", url, "comentario")
    return chave, url


def inep(h, nivel=None, nota=None, desc=""):
    """Linha padrão com os dados do INEP mostrados por ver.py (nas questões de Humanas só a habilidade)."""
    d = f" ({desc})" if desc else ""
    if nivel is None:
        return f"**Dados do INEP:** habilidade {h}{d}; o nível de dificuldade desta questão não está no banco."
    return f"**Dados do INEP:** habilidade {h}{d}; {nivel} (cerca de {nota} pontos)."

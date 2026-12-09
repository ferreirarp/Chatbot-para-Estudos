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
    "16": "?p=22671", "17": "?p=22670", "18": "?p=22669", "19": "?p=22666", "20": "?p=22668",
    "21": "?p=22665", "22": "?p=22688", "23": "?p=22687", "24": "?p=22686", "25": "?p=22685",
    "26": "?p=22718", "27": "?p=22720", "28": "?p=22721", "29": "?p=22722", "30": "?p=22723",
    "31": "?p=22782", "32": "?p=22792", "33": "?p=22791", "34": "?p=22790", "35": "?p=22789",
    "36": "?p=22788", "37": "?p=22787", "38": "?p=22786", "39": "?p=22785", "40": "?p=22784",
    "41": "?p=22812", "42": "?p=22811", "43": "?p=22810", "44": "?p=22809", "45": "?p=22808",
    "46": "?p=22807", "47": "?p=22806", "48": "?p=22805", "49": "?p=22804", "50": "?p=22803",
    "51": "?p=23023", "52": "?p=23025", "53": "?p=23026", "54": "?p=23033", "55": "?p=23027",
    "56": "?p=23032", "57": "?p=23031", "58": "?p=23030", "59": "?p=23029", "60": "?p=23028",
    "61": "?p=23052", "62": "?p=23051", "63": "?p=23050", "64": "?p=23049", "65": "?p=23048",
    "66": "?p=23047", "67": "?p=23046", "68": "?p=23045", "69": "?p=23044", "70": "?p=23043",
    "71": "?p=23089", "72": "?p=23094", "73": "?p=23093", "74": "?p=23092",
    "76": "questao-76-caderno-azul-do-enem-ppl-2018/",
    "78": "questao-78-caderno-azul-do-enem-ppl-2018/", "79": "?p=23141",
    "80": "questao-80-caderno-azul-do-enem-ppl-2018/", "81": "?p=23145",
    # rodada de links: nestas, o título do resultado era genérico ("15% off..."), mas o resumo da
    # busca identificava a questão (número, caderno azul, ENEM PPL 2018 e tema do texto)
    "75": "?p=23091", "82": "?p=23147", "83": "?p=23154", "84": "?p=23153", "85": "?p=23152",
    "86": "?p=23151", "87": "?p=23150", "88": "?p=23149", "89": "?p=23148", "90": "?p=23146",
}

# Resoluções do Projeto Agatha (URLs vistas em resultados de busca desta sessão, título com "enem ppl 2018")
AGB = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
AGATHA = {
    "16": "literatura/modernismo/07-enem-ppl-2018-uma-das-funcoes-da-obra-de-arte-e-epresentar-o-contexto-sociocultural-ao-qual-ela-pertence.php",
    "35": "literatura/realismo-e-o-naturalismo/03-enem-ppl-2018-situada-no-contexto-da-modernizacao-da-cidade-de-sao-paulo-na-decada-de-1920-a-narrativa.php",
    "52": "historia/colonia-1/15-enem-2018-ppl-na-africa-os-europeus-morriam-como-moscas-aqui-eram-os-indios-que-morriam-agentes.php",
    "56": "historia/contemporanea-1/14-enem-ppl-2018-quanto-aos-campos-de-batalha-os-nomes-de-ilhas-melanesias-e-assentamentos-nos.php",
    "58": "historia/primeiro-reinado/04-enem-ppl-2018-a-expedicao-que-alcancava-a-foz-do-rio-mucuri-era-liderada-por-teofilo-benedito.php",
    "60": "historia/segundo-reinado/07-enem-ppl-2018-nas-decadas-de-1860-e-1870-as-escolas-criadas-ou-recriadas-em-geral-previam-a.php",
    "63": "historia/contemporanea-1/16-enem-ppl-2018-em-utopia-tudo-e-comum-a-todos-a-distribuicao-dos-bens-la-nao-e-um-problema-nao.php",
    "68": "sociologia/democracia-e-estado/05-enem-ppl-2018-os-niveis-de-desigualdade-construidos-historicamente-nao-se-referem-apenas-a-uma-questao-de.php",
    "73": "historia/contemporanea-1/15-enem-ppl-2018-a-partir-da-segunda-metade-do-seculo-xviii-com-a-primeira-revolucao-industrial-e-o.php",
    "77": "sociologia/democracia-e-estado/06-enem-ppl-2018-a-elaboracao-da-lei-n-11-340-06-lei-maria-da-penha-partiu-em-grande-medida-de-uma.php",
    "82": "sociologia/trabalho-1/03-enem-ppl-2018-num-pais-que-conviveu-com-o-trabalho-escravo-durante-quatro-seculos-o-trabalho-domestico-e.php",
    "90": "filosofia/moderna-1/08-enem-ppl-2018-quando-analisamos-nossos-pensamentos-ou-ideias-por-mais-complexos-e-sublimes-que.php",
}


def ag(q, desc):
    """Registra a resolução do Projeto Agatha da questão q e devolve (chave, url)."""
    url = AGB + AGATHA[q]
    novo("ag18r" + q, f"ENEM PPL 2018: {desc} (resolução, Projeto Agatha)", url, "comentario")
    return "ag18r" + q, url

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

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
    "46": "?p=21321", "47": "?p=21323", "48": "?p=21326", "49": "?p=21330", "50": "?p=21332",
    "51": "?p=21334", "52": "?p=21355", "53": "questao-53-caderno-azul-do-enem-ppl-2019/", "54": "?p=21368",
    "55": "?p=21381",
    # Q56-90: endereços vistos em resultados de busca (título ou resumo identificando a questão do ENEM 2019 PPL)
    "56": "questao-56-caderno-azul-do-enem-ppl-2019/", "57": "questao-57-caderno-azul-do-enem-ppl-2019/", "58": "questao-58-caderno-azul-do-enem-ppl-2019/", "59": "questao-59-caderno-azul-do-enem-ppl-2019/",
    "60": "questao-60-caderno-azul-do-enem-ppl-2019/", "61": "?p=21798", "62": "?p=21800", "63": "?p=21802",
    "64": "?p=21806", "65": "?p=21809", "67": "?p=21813", "68": "?p=21869",
    "69": "questao-69-caderno-azul-do-enem-ppl-2019/", "70": "?p=21874", "71": "?p=21960", "72": "?p=21963",
    "73": "?p=21965", "74": "?p=21967", "75": "?p=21969", "76": "?p=21971",
    "77": "?p=21974", "78": "?p=21976", "79": "?p=21979", "80": "?p=21984",
    "81": "?p=21993", "82": "questao-82-caderno-azul-do-enem-ppl-2019/", "83": "?p=22001", "84": "?p=22004",
    "85": "?p=22006", "86": "?p=22035", "88": "?p=22040", "89": "?p=22042",
    "90": "?p=22045",
}

# Resoluções do Projeto Agatha (URLs vistas em resultados de busca desta sessão)
AGB = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
AGATHA = {
    "46": "filosofia/contemporanea/04-enem-ppl-2019-eis-o-ensinamento-de-minha-doutrina-viva-de-forma-a-ter-de-desejar-reviver-e-o-dever-pois.php",
    "47": "sociologia/cidadania/04-enem-ppl-2019-a-linguagem-e-uma-grande-forca-de-socializacao-provavelmente-a-maior-que-existe-com-isso-nao.php",
    "48": "historia/segundo-reinado/06-enem-ppl-2019-o-instituto-historico-e-geografico-brasileiro-ihgb-reuniu-historiadores.php",
    "51": "historia/pre-historia/02-enem-ppl-2019-os-pesquisadores-que-trabalham-com-sociedades-indigenas-centram-sua-atencao-em-d.php",
    "52": "filosofia/medieval/02-enem-2019-ppl-tomas-de-aquino-filosofo-cristao-que-viveu-no-seculo-xiii-afirma-a-lei-e-uma-regra-ou-um-preceito.php",
    "53": "filosofia/moderna-1/04-enem-ppl-2019-os-textos-de-tolstoi-e-rousseau-retratam-ideais-da-existencia-humana-e-defendem-uma.php",
    "54": "sociologia/cultura/04-enem-ppl-2019-lembro-a-proposito-uma-cerimonia-religiosa-a-que-assisti-na-noite-de-santo-antonio-de-1975.php",
    "55": "sociologia/cultura-e-diversidade-cultural/03-enem-ppl-2019-o-frevo-e-uma-forma-de-expressao-musical-coreografica-e-poetica-enraizada-no-recife-e-em.php",
    "56": "filosofia/filosofia-da-ciencia/02-enem-ppl-2019-a-ciencia-ativa-rompe-com-a-separacao-antiga-entre-a-ciencia.php",
    "59": "historia/era-vargas/05-enem-ppl-2019-a-depressao-que-afetou-a-economia-mundial-entre-1929-e-1934-se-anunciou-ainda-em.php",
    "60": "historia/guerra-fria/01-enem-ppl-2019-produto-do-fim-da-guerra-fria-a-convencao-sobre-a-proibicao-das-armas-quimicas.php",
    "65": "sociologia/cidadania/05-enem-ppl-2019-as-criancas-devem-saudar-as-pessoas-distintas-os-professores-e-senhoras-conhecidas-que.php",
    "66": "sociologia/democracia-e-sociedade/02-enem-ppl-2019-a-ausencia-quase-completa-de-fantasmas-na-biblia-deve-ter-favorecido-tambem-a-vontade-de.php",
    "67": "sociologia/movimentos-sociais/08-enem-ppl-2019-o-feminismo-teve-uma-relacao-direta-com-o-descentramento-conceitual-do-sujeito-cartesiano-e.php",
    "68": "filosofia/filosofia-da-ciencia/03-enem-ppl-2019-o-conhecimento-e-sempre-aproximado-falivel-e-por-isso-mesmo-suscetivel.php",
    "69": "historia/periodo-regencial/01-enem-ppl-2019-uns-viam-na-abdicacao-uma-verdadeira-revolucao-sonhando-com-um-governo-de-conteudo.php",
    "71": "sociologia/cultura/06-enem-ppl-2019-e-amplamente-conhecida-a-grande-diversidade-gastronomica-da-especie-humana-frequentemente.php",
    "73": "sociologia/cultura-e-diversidade-cultural/04-enem-ppl-2019-uma-parte-da-nossa-formacao-cientifica-confunde-se-com-a-atividade-de-uma-policia-de.php",
    "75": "sociologia/trabalho-1/02-enem-ppl-2019-a-estetica-relativamente-estavel-do-modernismo-fordista-cedeu-lugar-a-todo-o-fermento.php",
    "81": "filosofia/contemporanea/05-enem-ppl-2019-a-importancia-do-conhecimento-esta-em-seu-uso-em-nosso-dominio-ativo-sobre-ele-quero-dizer-resi.php",
    "83": "sociologia/politica-e-estado/03-enem-ppl-2019-quando-se-trata-de-competencia-nas-construcoes-e-nas-artes-os-atenienses-acreditam-que-poucos.php",
    "90": "filosofia/antiga/01-enem-ppl-2019-vimos-que-o-homem-sem-lei-e-injusto-e-o-respeitador-da-lei-e-justo-evidentemente.php",
}


def ag(q, desc):
    """Registra a resolução do Projeto Agatha da questão q e devolve (chave, url)."""
    url = AGB + AGATHA[q]
    novo("ag19r" + q, f"ENEM PPL 2019: {desc} (resolução, Projeto Agatha)", url, "comentario")
    return "ag19r" + q, url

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

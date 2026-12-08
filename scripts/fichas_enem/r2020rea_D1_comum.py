"""ENEM 2020, reaplicação/PPL, 1º dia (caderno 1, azul): constantes e recursos comuns aos lotes.

As URLs da Plataforma Assaad abaixo apareceram em resultados de busca desta sessão
(o endereço de cada questão tem formato irregular, com sufixos como "-2"; por isso a
lista é explícita e não montada por fórmula).
"""
from base import novo

PROVA = "2020_reaplicacao_D1_CD1"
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
REG = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
       "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
COES = ("uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos "
        "textos ou à construção da micro estrutura do texto")

A = "https://plataformaassaad.com.br/"
# questão -> caminho da página da Plataforma Assaad (somente as que apareceram em busca)
ASSAAD = {
    "1-ingles": "questao-01-caderno-azul-do-enem-2020-ppl-dia-1-ingles/",
    "2-ingles": "questao-02-caderno-azul-do-enem-2020-ppl-dia-1-ingles/",
    "3-ingles": "questao-03-caderno-azul-do-enem-2020-ppl-dia-1-ingles/",
    "4-ingles": "questao-04-caderno-azul-do-enem-2020-ppl-dia-1-ingles/",
    "5-ingles": "questao-05-caderno-azul-do-enem-2020-ppl-dia-1-ingles/",
    "1-espanhol": "questao-01-caderno-azul-do-enem-2020-ppl-dia-1-espanhol/",
    "2-espanhol": "questao-02-caderno-azul-do-enem-2020-ppl-dia-1-espanhol/",
    "3-espanhol": "questao-03-caderno-azul-do-enem-2020-ppl-dia-1-espanhol/",
    "4-espanhol": "questao-04-caderno-azul-do-enem-2020-ppl-dia-1-espanhol/",
    "5-espanhol": "questao-05-caderno-azul-do-enem-2020-ppl-dia-1-espanhol/",
    "7": "questao-07-caderno-azul-do-enem-2020-ppl-dia-1-2/",
    "8": "questao-08-caderno-azul-do-enem-2020-ppl-dia-1-2/",
    "33": "?p=21091",  # endereço curto que apareceu na busca ("Questão 33 caderno azul do ENEM 2020 PPL – Dia 1")
}
# Questões cujo endereço segue o padrão "questao-NN-caderno-azul-do-enem-2020-ppl-dia-1/" e que
# apareceram, uma a uma, nos resultados de busca desta sessão.
_PADRAO = [6, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32,
           34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 57, 58, 60,
           61, 62, 63, 64, 65, 66, 70, 71, 72, 74, 75, 76, 77, 78, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90]
for _n in _PADRAO:
    ASSAAD[str(_n)] = f"questao-{_n:02d}-caderno-azul-do-enem-2020-ppl-dia-1/"
# Em Ciências Humanas, as páginas por número às vezes se misturam com a prova regular/digital;
# por isso usamos o endereço curto (?p=) que apareceu na busca feita com palavras do próprio
# enunciado, garantindo que a página é desta questão.
for _n, _p in {48: 21207, 56: 21434, 59: 21438, 61: 21440, 67: 21452, 68: 21451, 69: 21450, 73: 21484,
               75: 21482, 79: 21584, 81: 21600, 85: 21611, 86: 21610, 90: 21621}.items():
    ASSAAD[str(_n)] = f"?p={_p}"

# Resoluções do Projeto Agatha (URLs vistas em resultados de busca desta sessão)
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
AGATHA = {
    "61": AG + "historia/colonia-1/07-enem-ppl-2020-a-originalidade-do-absolutismo-portugues-talvez-esteja-no-fato-de-ter-sido-o-regime.php",
    "67": AG + "historia/era-vargas/04-enem-ppl-2020-ha-outras-razoes-fortes-para-promover-a-participacao-da-populacao-em-eleicoes.php",
    "68": AG + "historia/segundo-reinado/02-enem-ppl-2020-nas-cidades-os-agentes-sociais-que-se-rebelavam-contra-o-arbitrio-do-governo-tambem.php",
    "85": AG + "historia/moderna-1/05-enem-ppl-2020-a-inglaterra-nao-so-os-produzia-em-condicoes-tecnicas-mais-avancadas-do-que-o-resto.php",
    "90": AG + "historia/republica-velha/01-enem-ppl-2020-sendo-funcao-social-antes-que-direito-o-voto-era-concedido-aqueles-a-quem-a-sociedade-julgava-poder.php",
}


def ag(q, desc):
    """Registra a resolução do Projeto Agatha da questão q e devolve (chave, url)."""
    novo("ag" + q, f"ENEM PPL 2020: {desc} (resolução, Projeto Agatha)", AGATHA[q], "comentario")
    return "ag" + q, AGATHA[q]

# Página-índice das resoluções do ENEM 2020 PPL na Plataforma Assaad (apareceu em busca)
INDICE = A + "blog/enem-2020-ppl/"
novo("assaad_indice", "ENEM 2020 PPL: índice das questões resolvidas (Plataforma Assaad)", INDICE, "comentario")


def pa(q, desc):
    """Registra a resolução da Plataforma Assaad da questão q e devolve (chave, url)."""
    url = A + ASSAAD[q]
    chave = "pa" + q
    n, _, lingua = q.partition("-")
    rotulo = f"{n} ({ {'ingles': 'inglês', 'espanhol': 'espanhol'}[lingua]})" if lingua else n
    novo(chave, f"ENEM 2020 PPL, questão {rotulo}: {desc} (resolução comentada, Plataforma Assaad)", url, "comentario")
    return chave, url

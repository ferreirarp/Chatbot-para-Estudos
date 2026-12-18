"""ENEM 2015, 2ª aplicação (PPL; no projeto, "reaplicacao"), 2º dia, caderno 13 cinza:
constantes, classificações e registro dos links de resolução.

Em 2015 o 2º dia era Linguagens (Q91-135; línguas estrangeiras em Q91-95) + Matemática (Q136-180).
Todas as URLs abaixo apareceram em resultados de busca (WebSearch) desta sessão. O Descomplica rotula a
prova como "Enem 2015 Segunda Aplicação, caderno cinza" e a Plataforma Assaad como "ENEM PPL 2015,
caderno cinza (13)" (a partir da Q151, "caderno branco (13)"); o texto e a numeração conferem com o
caderno 13 cinza do banco. As listas são explícitas, nunca montadas por fórmula. Esta aplicação não tem
dados do INEP no banco: as fichas não trazem habilidade nem nível de dificuldade.
"""
import json
from pathlib import Path

from base import mc, novo, rec, recp

PROVA = "2015_reaplicacao_D2_CD13"
PREF = "2015-reaplicacao-D2-CD13-Q"


def _gabarito():
    """Lê o gabarito oficial do banco; chave no formato das fichas ("136", "91-ingles")."""
    s = (Path(__file__).resolve().parents[2] / "data/banco_questoes.js").read_text(encoding="utf-8")
    i = s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
    g = {}
    for q in json.JSONDecoder().raw_decode(s[i:].lstrip(" ="))[0]:
        if q["id"].startswith(PREF):
            n, _, lingua = q["id"][len(PREF):].partition("-")
            g[str(int(n)) + ("-" + lingua if lingua else "")] = q["gabarito"]
    return g


GAB = _gabarito()
POR, ING, ESP, EF, ART, MAT = ("Língua Portuguesa", "Língua Inglesa", "Língua Espanhola", "Educação Física",
                               "Artes", "Matemática")

# Conteúdos de Linguagens (exatamente como em data/enem/taxonomia.json)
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
CONT = "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira"
ARTIC = ("articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado "
         "ao momento de sua produção")
FUNCAO = "função sociocomunicativa do gênero"
USOS = "relação entre usos e propósitos comunicativos"
PONTOS = "formas de apresentação de diferentes pontos de vista"
CG, VOC, CULT = "Compreensão global do texto", "Vocabulário e expressões em contexto", "Aspectos culturais e interculturalidade"

# Conteúdos de Matemática
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
AG = "Conhecimentos algébricos/geométricos"

D = "https://descomplica.com.br/gabarito-enem/questoes/2015-segunda-aplicacao/segundo-dia/"
DC = {  # slug da página de cada questão (base D)
    "91-espanhol": "las-lenguas-existen-para-comunicarse-y-para-mantener-la-diversidad-cultural-de-las-sociedades/",
    "91-ingles": "horse-cow-prior-taking-retirement-selling-off-land-farmer-needed-get-rid/",
    "92-espanhol": "soy-madre-de-un-pequeno-de-3-anos-y-partir-del-articulo-desenchufalo-y-jugar-puse/",
    "92-ingles": "first-footing-one-major-hogmanay-customs-first-footing-shortly-bells/",
    "93-espanhol": "desde-luego-que-para-quienes-continuamos-escribiendo-en-quechua-en-aymara-o-en-las-lenguas/",
    "93-ingles": "36-hours-buenos-aires-contemporary-argentine-history-roller-coaster-financial-booms/",
    "94-espanhol": "siete-crisantemos-las-buenas-costumbres-nunca-acostumbrado-del-calor-de-la-lumbre-del/",
    "94-ingles": "emissao-de-gases-toxicos-na-atmosfera-traz-diversas-consequencias-para-nosso-planeta/",
    "95-espanhol": "os-programas-de-prevencao-dengue-nao-estao-restritos-cidades-brasileiras-no-material-elaborado/",
    "95-ingles": "uma-campanha-pode-ter-por-objetivo-conscientizar-populacao-sobre-determinada-questao-social/",
    "96": "o-mundo-das-grandes-inovacoes-tecnologicas-dos-avancos-das-pesquisas-medicas-e-que-ja-presenciou-o/",
    "97": "voluntario-rosa-tecia-redes-e-os-produtos-de-sua-pequena-industria-gozavam-de-boa-fama-nos/",
    "98": "palavra-inglesa-involution-traduz-se-como-involucao-ou-regressao-construcao-da-imagem-com/",
    "99": "da-timidez-ser-um-timido-notorio-e-uma-contradicao-o-timido-tem-horror-ser-notado-quanto-mais/",
    "100": "obra-artista-plastico-leonilson-1953-1993-marca-presenca-no-panorama-da-arte-brasileira/",
    "101": "e-diva-tem-algumas-alguma-experiencia-pessoal-que-voce-passou-e-que-voce-poderia-contar/",
    "102": "ao-interagirmos-socialmente-e-comum-deixarmos-claro-nosso-posicionamento-respeito-assunto/",
    "103": "nao-adianta-isolar-o-fumante-se-quiser-mesmo-combater-o-fumo-o-governo-precisa-ir-alem-das/",
    "104": "esse-texto-trata-de-uma-campanha-sobre-o-transito-e-visa-orientacao-dos-motociclistas-quanto-aoa/",
    "105": "em-1866-tendo-encerrado-seus-estudos-na-escola-de-belas-artes-em-paris-pedro-americo-ofereceu/",
    "106": "como-estamos-na-era-digital-foi-necessario-rever-os-velhos-ditados-existentes-e-adapta-los-nova/",
    "107": "esse-infografico-resume-conclusoes-de-diversas-pesquisas-cientificas-sobre-adolescencia/",
    "108": "sintese-entre-erudito-e-popular-na-regiao-mineira-separacao-entre-cultura-popular-artes/",
    "109": "famigerado-com-arranco-o-sertanejo-calou-se-como-arrependido-de-ter-comecado-assim-de-evidente/",
    "110": "em-primeiro-lugar-gostaria-de-manifestar-os-meus-agradecimentos-pela-honra-de-vir-outra-vez-galiza/",
    "111": "mudanca-linguistica-ataliba-de-castilho-professor-de-lingua-portuguesa-da-usp-explica-que/",
    "112": "nesse-texto-associam-se-recursos-verbais-e-nao-verbais-na-busca-de-mudar-o-comportamento/",
    "113": "telecommuting-redefine-o-tradicional-entendimento-sobre-o-espaco-de-trabalho/",
    "114": "perder-tramontana-expressao-ideal-para-falar-de-desorientados-e-outras-palavras-de-perder/",
    "115": "ai-se-sesse-se-um-dia-nois-se-gostasse-se-um-dia-nois-se-queresse-se-nois-dois-se-empareasse/",
    "116": "alem-da-revolucao-da-informacao-o-impacto-da-revolucao-da-informacao-esta-apenas-comecando/",
    "117": "quem-nao-se-recorda-de-aurelia-camargo-que-atravessou-o-firmamento-da-corte-como-brilhante-meteoro/",
    "118": "o-peru-de-natal-o-nosso-primeiro-natal-de-familia-depois-da-morte-de-meu-pai-acontecida-cinco-meses/",
    "119": "nao-mae-perde-graca-este-ano-senhora-vai-ver-compro-um-barato-barato-admito-que-voce/",
    "120": "versos-de-amor-um-poeta-erotico-oposto-ideal-ao-meu-ideal-conservas-diverso-e-pois-o-p/",
    "121": "charge-retrata-um-comportamento-recorrente-nos-dias-atuais-insatisfacao-das-pessoas-com-o-peso/",
    "122": "o-rap-constitui-se-em-uma-expressao-artistica-por-meio-da-qual-os-mcs-relatam-poeticamente/",
    "123": "vei-sol-ora-o-passaro-careceu-de-fazer-necessidade-fez-e-o-heroi-ficou-escorrendo-sujeira/",
    "124": "anfibio-com-formato-de-cobra-e-descoberto-no-rio-madeira-ro-animal-raro-foi-encontrado-por-biologo/",
    "125": "minha-mae-achava-estudo-coisa-mais-fina-mundo-nao-e-coisa-mais-fina-mundo-e-o-sentimento/",
    "126": "campanhas-educativas-tem-o-proposito-de-provocar-uma-reflexao-em-torno-de-questoes-sociais-de-grande/",
    "127": "redes-sociais-permitem-que-seus-usuarios-facilmente-compartilhem-entre-si-ideias-e-opinioes/",
    "128": "organizados-pelo-comite-intertribal-indigena-com-apoio-ministerio-dos-esportes-os-jogos/",
    "129": "um-relacionamento-de-grupo-saudavel-exige-um-numero-de-individuos-trabalhando-interdependentemente/",
    "130": "danca-moderna-propoe-em-primeiro-lugar-o-conhecimento-de-si-e-o-autodominio-minha-proposta-e-esta/",
    "131": "manter-contas-sob-controle-e-financas-saudaveis-parece-um-objetivo-inatingivel-para-voce/",
    "132": "o-primeiro-contato-dos-suruis-com-o-homem-branco-foi-em-1969-populacao-indigena-foi-dizimada-por/",
    "133": "considerando-que-internet-influencia-os-modos-de-comunicacao-contemporanea-charge-faz-uma/",
    "134": "tendo-em-vista-seus-elementos-constitutivos-e-o-meio-de-divulgacao-esse-texto-identifica-se-como/",
    "135": "quem-sabe-devido-atividades-culinarias-da-esposa-nesses-idilios-vadinho-dizia-lhe-meu/",
    "136": "uma-pesquisa-recente-aponta-que-8-em-cada-10-homens-brasileiros-dizem-cuidar-de-sua-beleza-nao/",
    "137": "em-uma-pesquisa-sobre-pratica-de-atividade-fisica-foi-perguntado-aos-entrevistados-sobre-o-habito/",
    "138": "doencas-relacionadas-ao-saneamento-ambiental-inadequado-drsai-podem-estar-associadas/",
    "139": "em-uma-confeitaria-um-cliente-comprou-um-cupcake-pequeno-bolo-no-formato-de-um-tronco-de-cone/",
    "140": "um-granjeiro-detectou-uma-infeccao-bacteriologica-em-sua-criacao-de-100-coelhos-massa-de-cada/",
    "141": "alguns-brasileiros-tem-o-habito-de-trocar-de-carro-cada-um-ou-dois-anos/",
    "142": "no-proximo-final-de-semana-um-grupo-de-alunos-participara-de-uma-aula-de-campo/",
    "143": "sabe-se-que-o-valor-cobrado-na-conta-de-energia-eletrica-correspondente/",
    "144": "um-promotor-de-eventos-foi-um-supermercado-para-comprar-refrigerantes-para-uma-festa/",
    "145": "uma-pessoa-ao-fazer-uma-pesquisa-com-alguns-alunos-de-um-curso-coletou-idades-dos-entrevistados/",
    "146": "o-banheiro-de-uma-escola-publica-com-paredes-e-piso-em-formato-retangular-medindo-5-metros/",
    "147": "um-protocolo-tem-como-objetivo-firmar-acordos-e-discussoes-internacionais-para-conjuntamente/",
    "148": "ao-se-perfurar-um-poco-no-chao-na-forma-de-um-cilindro-circular-reto-toda-terra-retirada/",
    "149": "os-maias-desenvolveram-um-sistema-de-numeracao-vigesimal-que-podia-representar-qualquer-numero/",
    "150": "no-comercio-e-comumente-utilizado-o-salario-mensal-comissionado/",
    "151": "figura-e-uma-representacao-simplificada-carrossel-de-um-parque-de-diversoes-visto-de-cima/",
    "152": "o-padrao-internacional-iso-216-define-os-tamanhos-de-papel-utilizados-em-quase-todos-os-paises/",
    "153": "uma-barraca-de-tiro-ao-alvo-de-um-parque-de-diversoes-dara-um-premio-de-r-2000-ao-participante/",
    "154": "considere-que-os-quarteiroes-de-um-bairro-tenham-sido-desenhados-no-sistema-cartesiano/",
    "155": "o-fisiologista-frances-jean-poiseuille-estabeleceu-na-primeira-metade-seculo-xix/",
    "156": "um-bairro-residencial-tem-cinco-mil-moradores-dos-quais-mil-sao-classificados-como-vegetarianos/",
    "157": "na-construcao-de-um-conjunto-habitacional-de-casas-populares-todas-serao-feitas-num-mesmo-modelo/",
    "158": "bandeira-de-um-estado-e-formada-por-cinco-faixas-b-c-d-e-e-dispostas-conforme-figura/",
    "159": "um-artesao-fabrica-varios-tipos-de-potes-cilindricos-mostrou-um-cliente-um-pote-de-raio-de-base/",
    "160": "atendendo-encomenda-de-um-mecanico-um-soldador-tera-de-juntar-duas-barras-de-metais-diferentes/",
    "161": "uma-fabrica-brasileira-de-exportacao-de-peixes-vende-para-o-exterior-atum-em-conserva-em-dois-tipos/",
    "162": "durante-um-jogo-de-futebol-foram-anunciados-os-totais-publico-presente-e-publico-pagante/",
    "163": "uma-fabrica-que-trabalha-com-materia-prima-de-fibra-de-vidro-possui-diversos-modelos-e-tamanhos/",
    "164": "uma-fabrica-vende-pizzas-congeladas-de-tamanhos-medio-e-grande-cujos-diametros-sao-respectivamente/",
    "165": "no-jogo-mostrado-na-figura-uma-bolinha-descola-se-somente-de-duas-formas-ao-longo-de-linhas-retas/",
    "166": "uma-empresa-necessita-colorir-parte-de-suas-embalagens-com-formato-de-caixas-cubicas/",
    "167": "o-sindicato-de-trabalhadores-de-uma-empresa-sugere-que-o-piso-salarial-da-classe-seja-de-r-1-80000/",
    "168": "o-modelo-predador-presa-foi-proposto-de-forma-independente-por-alfred-j-lotka-em-1925/",
    "169": "uma-confeccao-possuia-36-funcionarios-alcancando-uma-produtividade-de-5-400-camisetas-por-dia/",
    "170": "na-imagem-personagem-mafalda-mede-circunferencia-globo-que-representa-o-planeta-terra/",
    "171": "o-prefeito-de-uma-cidade-deseja-promover-uma-festa-popular-no-parque-municipal-para-comemorar/",
    "172": "um-meio-de-transporte-coletivo-que-vem-ganhando-espaco-no-brasil-e-van/",
    "173": "o-grafico-mostra-variacao-percentual-valor-produto-interno-bruto-pib-brasil/",
    "174": "organizacao-mundial-da-saude-oms-recomenda-que-o-consumo-diario-de-sal-de-cozinha-nao-exceda-5-g/",
    "175": "um-fornecedor-vendia-caixas-de-leite-um-supermercado-por-r-150-unidade/",
    "176": "cinco-amigos-marcaram-uma-viagem-praia-em-dezembro/",
    "177": "um-paciente-precisa-ser-submetido-um-tratamento-sob-orientacao-medicacom-determinado-medicamento/",
    "178": "uma-empresa-que-embala-seus-produtos-em-caixas-de-papelao-na-forma-de-hexaedro-regular/",
    "179": "um-tecnico-precisa-consertar-o-termostato-aparelho-de-ar-condicionado-de-um-escritorio/",
    "180": "num-campeonato-de-futebol-de-2012-um-time-sagrou-se-campeao-com-um-total-de-77-pontos-p/",
}
ASSAAD = {
    "91-ingles": "26214",
    "92-espanhol": "26231",
    "92-ingles": "26218",
    "93-ingles": "26220",
    "94-ingles": "26222",
    "95-ingles": "26226",
    "109": "26362",
    "114": "26423",
    "120": "26438",
    "126": "26254",
    "128": "26265",
    "129": "26268",
    "135": "26295",
    "136": "26297",
    "139": "26304",
    "140": "26306",
    "142": "26373",
    "143": "26375",
    "144": "26378",
    "145": "26381",
    "149": "26402",
    "150": "26404",
    "151": "26440",
    "157": "26462",
    "158": "26466",
    "159": "26470",
    "160": "26473",
    "166": "26492",
    "169": "26508",
    "172": "26559",
    "173": "26573",
    "174": "26580",
    "179": "26598",
    "180": "26601",
}
A = "https://plataformaassaad.com.br/?p="
AGATHA = {
    "129": "https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/teatro/10-enem-ppl-2015-um-relacionamento-de-grupo-saudavel-exige-um-numero-de-individuos-trabalhando.php",
}


def _rot(q):
    n, _, lingua = q.partition("-")
    return f"{n} ({ {'ingles': 'inglês', 'espanhol': 'espanhol'}[lingua]})" if lingua else n


for _q, _s in DC.items():
    novo(f"dc15r{_q}", f"ENEM 2015, 2ª aplicação, 2º dia, caderno cinza, questão {_rot(_q)}: gabarito comentado (Descomplica)",
         D + _s, "comentario")
for _q, _p in ASSAAD.items():
    novo(f"pa15r{_q}", f"ENEM PPL 2015, caderno 13, questão {_rot(_q)}: resolução comentada (Plataforma Assaad)",
         A + _p, "comentario")
for _q, _u in AGATHA.items():
    novo(f"ag15r{_q}", f"ENEM PPL 2015, questão {_rot(_q)}: resolução (Projeto Agatha)", _u, "comentario")

_FONTES = (("dc15r", DC, D), ("pa15r", ASSAAD, A), ("ag15r", AGATHA, ""))
_CRED = {"dc15r": "Descomplica", "pa15r": "Plataforma Assaad", "ag15r": "Projeto Agatha"}


def chaves(q):
    return [p + q for p, d, _ in _FONTES if q in d]


def recs(q, trecho="correta"):
    """Recursos do estudante: as resoluções publicadas achadas nas buscas."""
    return [rec(k, trecho, _CRED[k[:5]]) for k in chaves(q)]


def rprof(q):
    return recp(*chaves(q))


def fontes(q):
    return tuple(base + d[q] for _, d, base in _FONTES if q in d)


def pub(q, caminhos, letra):
    """Frase da análise sobre resolução publicada (ou regra 8, quando não há)."""
    if chaves(q):
        return (f"**Resolução publicada:** há resolução desta questão (ver recursos); conferi por dois caminhos "
                f"({caminhos}), e ambos levam a {letra}, igual ao gabarito oficial.")
    return ("**Sem resolução publicada localizada:** as buscas desta sessão não acharam página de resolução desta "
            f"questão da 2ª aplicação. Por isso resolvi por dois caminhos ({caminhos}); ambos levam a {letra}, "
            "igual ao gabarito oficial.")


def fx(q, enun, corr, dist, dica, classif, obj, facil, dific, caminhos, em_sala, atual, letra=None, trecho="correta"):
    """Monta a ficha no padrão do projeto (mc), com a análise do professor em quatro partes:
    objetivo, o que facilita, o que dificulta e a nota sobre a resolução publicada."""
    letra = letra or GAB[q]
    assert letra == GAB[q], (q, letra, GAB[q])
    assert set(dist) == set("ABCDE") - {letra}, (q, sorted(dist))
    analise = (f"**Objetivo:** {obj}\n\n**O que facilita:** {facil}\n\n**O que dificulta:** {dific}\n\n"
               + pub(q, caminhos, letra))
    return mc(enun, corr, dist, dica, recs(q, trecho), classif, analise, em_sala, atual, rprof(q), fontes(q))

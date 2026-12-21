#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 1º dia (caderno 3 branco): fichas das questões 31 a 40 (Ciências Humanas).

Texto e figuras conferidos nas páginas 12-15 do PDF do INEP (Q36: gráfico de barras ampliado, 78 460 em 2000 e
163 017 em 2010).
"""
from base import cl, mc, salvar
from r2013rea_D1_comum import GEO, HIS, PROVA, SOC, fontes, prof, recs, recsp, registrar

# Links vistos nos resultados do WebSearch (21/12/2026; Firecrawl sem créditos). Descomplica: "caderno cinza", com
# texto e numeração iguais aos do caderno 3 branco.
# Letra vista no resultado: Q32 C, Q33 B, Q34 B, Q35 B, Q36 E, Q38 B, Q39 B, Q40 A (todas iguais ao gabarito).
# Q31: campo de gabarito vazio no trecho; Q37: só o comentário. Os dois: sem_letra (resposta refeita aqui).
registrar("31", "os-dois-aspectos-ressaltados-pelos-textos-sobre-historia-futebol-na-sociedade-brasileira-sao-re/",
          sem_letra=True)
registrar("32", "decada-de-1970-marcou-o-inicio-das-preocupacoes-com-relacao-entre-atividade-produtiva-no-campo/")
registrar("33", "os-solos-tropicais-sao-naturalmente-acidos-em-razao-da-pobreza-material-de-origem-ou-devido-aos/")
registrar("34", "ha-cerca-de-um-ano-248-familias-de-baixa-renda-que-moravam-em-area-de-deslizamento-morro-prev/")
registrar("35", "6363/")
registrar("36", "brasileiros-de-5-anos-ou-mais-de-idade-que-viviam-no-exterior-entre-31071995-e-31072005-e-retorn/")
registrar("37", "o-trabalho-de-recomposicao-que-nos-espera-nao-admite-medidas-contemporizadoras/", sem_letra=True)
registrar("38", "crise-modelo-de-desenvolvimento-brasileiro-perverso-e-excludente-foi-marcada-especialmente/")
registrar("39", "pense-no-crescimento-tecnologico-de-sua-cidade-nos-ultimos-10-ou-15-anos-e-percebera-que-embora-ela/")
registrar("40", "o-governo-de-cingapura-que-vem-enfrentando-reclamacoes-de-residentes-que-precisam-competir-com-estr/")

ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
CSOC = "Sociologia: conceitos e temas (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
CGEO = "Geografia: conceitos e população (complemento)"
AGR = "Produção e transformação dos espaços agrários"
URB = "Vida urbana"
IND = "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas"
GLOB = ("A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e "
        "sociais")

F = {
    "31": mc(
        "**Texto I** (F. Franzini, 2005): desde a origem, o futebol é um espaço eminentemente **masculino**; como não é só esportivo, mas sociocultural, seus valores estabelecem limites. A entrada das mulheres em campo subverteria essa \"ordem\", e as reações mostram as relações de cada sociedade: quanto mais machista, mais fortes as reações.\n\n**Texto II** (L. C. V. G. Santos, 2010): no Estado Novo, o futebol, nascido na elite e popularizado, foi apropriado pelo Estado como parte do discurso oficial sobre a **nacionalidade**; o Estado o profissionalizou e o promoveu como expressão da nação.\n\nQuais são, respectivamente, os dois aspectos ressaltados pelos textos sobre a história do futebol no Brasil?",
        "**Texto I:** o futebol aparece como espaço masculino, e a reação à presença das mulheres revela o machismo: é a **manifestação de relações de gênero**.\n\n**Texto II:** o Estado Novo usou o futebol como **expressão da nacionalidade**, isto é, com um **papel identitário**.\n\nResposta **D**.",
        {"A": "O Texto II até fala de uso político, mas o Texto I não trata de simbolismo político; trata de gênero.",
         "B": "O Texto I não trata do caráter coletivo do jogo, e o Texto II fala do Estado, não de demandas populares.",
         "C": "Nenhum dos textos destaca o divertimento nem fala em alienação.",
         "E": "Os textos não tratam o futebol como folclore nem falam em dominação de classes."},
        "Que grupo social o Texto I diz que é afastado do futebol? E o Texto II: para que o Estado Novo usou o futebol?",
        recs("31"),
        [cl(SOC, CSOC, "Gênero e sexualidade", "Futebol e relações de gênero"),
         cl(HIS, CHIS, "Era Vargas", "Futebol e identidade nacional no Estado Novo")],
        prof("31",
             "identificar a questão de gênero no primeiro texto e o papel identitário do futebol no segundo.",
             "os textos são explícitos: um fala de machismo, o outro de nacionalidade.",
             "a alternativa A atrai quem lê só o Texto II, que menciona o uso político; é preciso conferir as duas metades."),
        "Peça que os alunos pesquisem a história do futebol feminino no Brasil e os períodos em que ele foi proibido ou desestimulado.",
        "O crescimento do futebol feminino no Brasil reacende o debate sobre igualdade de condições entre homens e mulheres no esporte.",
        recsp("31"),
        fontes("31")),
    "32": mc(
        "Texto de P. S. Silva (2007): a década de 1970 marcou o início das preocupações com a relação entre a atividade produtiva no campo e a preservação do ambiente no Brasil. Essa década também se destaca pelo avanço das tecnologias na agricultura e, em menor dimensão, na agricultura familiar.\n\nO avanço tecnológico e os impactos socioambientais no campo brasileiro após 1970 mostram uma relação de equivalência entre o quê?",
        "Com a **modernização do campo** (a chamada Revolução Verde: máquinas, fertilizantes, sementes melhoradas e correção de solos), a **produtividade cresceu**. Essas técnicas também permitiram levar o cultivo para áreas antes pouco usadas, como o **Cerrado** do Centro-Oeste: houve **redistribuição espacial do cultivo**. Os dois processos andaram juntos. Resposta **C**.",
        {"A": "A mecanização substitui trabalhadores e reduz empregos no campo; não gera empregos na mesma medida.",
         "B": "A modernização ocorreu sem mudar a concentração da terra; não houve distribuição fundiária.",
         "D": "O uso de pesticidas cresceu, e com ele os riscos de contaminação de trabalhadores.",
         "E": "A expansão da agricultura moderna avançou sobre biomas como o Cerrado, sem conservá-los."},
        "Depois de 1970, o que aconteceu com a produção por hectare? E com as regiões onde se planta, como o Cerrado?",
        recs("32"),
        [cl(GEO, PROD, AGR, "Modernização agrícola e expansão para o Cerrado"),
         cl(GEO, AMB, "As questões ambientais contemporâneas", "Impactos socioambientais da agricultura moderna")],
        prof("32",
             "relacionar a modernização agrícola ao aumento da produtividade e à expansão do cultivo para novas áreas.",
             "as alternativas A, B, D e E juntam dois processos que caminharam em direções opostas.",
             "o aluno precisa conhecer a expansão da fronteira agrícola para o Cerrado, que o texto não menciona."),
        "Mostre mapas da área plantada de soja no Brasil em 1970 e em anos recentes e peça que os alunos descrevam o deslocamento.",
        "A expansão da agricultura sobre o Cerrado segue em discussão por causa da perda de vegetação nativa.",
        recsp("32"),
        fontes("32")),
    "33": mc(
        "Texto de H. A. Souza e colegas (2011): os solos tropicais são naturalmente ácidos, por causa da pobreza do material de origem ou dos processos de formação; além disso, o manejo das áreas agrícolas pode acidificar os solos.\n\nEm solos ácidos como os brasileiros, qual é o método mais indicado, com o elemento usado para corrigir o problema?",
        "Para corrigir a **acidez**, é preciso adicionar ao solo um material de caráter **básico** (que neutraliza ácidos). Isso é feito com a **calagem**: a aplicação de **calcário** moído. Resposta **B**.",
        {"A": "O pousio (deixar a terra descansar) não neutraliza a acidez natural do solo.",
         "C": "A aração descompacta o solo, mas não muda sua acidez.",
         "D": "O plantio direto protege o solo da erosão, mas não corrige a acidez.",
         "E": "A rotação de culturas ajuda a manter nutrientes, mas não corrige a acidez."},
        "Para neutralizar uma substância ácida, você precisa adicionar algo ácido ou básico? Que material básico é usado na agricultura?",
        recs("33"),
        [cl(GEO, PROD, AGR, "Correção de solos ácidos (calagem)"),
         cl(GEO, AMB, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Solos tropicais")],
        prof("33",
             "identificar a calagem como o método de correção da acidez dos solos.",
             "o texto fala em acidez, e só a alternativa B traz um método de neutralização.",
             "o aluno precisa saber que as outras técnicas cuidam de outros problemas do solo (compactação, erosão, nutrientes)."),
        "Faça com a turma um experimento com papel indicador (ou repolho roxo) para comparar uma amostra de solo antes e depois de misturar calcário.",
        "A correção de solos ácidos com calcário é prática comum na agricultura brasileira, sobretudo no Cerrado.",
        recsp("33"),
        fontes("33")),
    "34": mc(
        "Texto de C. Spitz (O Globo, 2011): há cerca de um ano, 248 famílias de baixa renda que moravam em área de deslizamento do Morro do Preventório, em Niterói (RJ), ganharam apartamentos num condomínio. Com renda média de dois salários mínimos e um apartamento de padrão de classe média, compraram móveis e eletrodomésticos, mas foram surpreendidas pelas primeiras contas que não pagavam na favela: a maior parte está endividada.\n\nQual política pública se relaciona com a contradição descrita, e qual ação reduziria seus efeitos?",
        "A mudança das famílias para os apartamentos é uma **política habitacional** (moradia). A contradição é que a casa nova trouxe despesas (contas, condomínio) maiores do que a renda das famílias, que se endividaram. Para reduzir esse efeito, é preciso **aumentar a renda** delas: **apoio à geração de emprego e renda entre os mais pobres**. Resposta **B**.",
        {"A": "As famílias são de baixa renda, não de classe média; mais crédito aumentaria o endividamento.",
         "C": "O texto não trata de migração; as famílias já moravam em Niterói.",
         "D": "Preservar encostas resolve o risco de deslizamento, mas não o endividamento das famílias.",
         "E": "Educação é importante, mas não reduz, a curto prazo, o problema das contas que as famílias não conseguem pagar."},
        "Que política tirou as famílias da área de risco? Por que, depois da mudança, elas ficaram endividadas?",
        recs("34"),
        [cl(GEO, ORG, URB, "Habitação popular e áreas de risco"),
         cl(SOC, CSOC, "Desigualdade e estratificação social", "Renda e inclusão social")],
        prof("34",
             "identificar a política habitacional e a necessidade de geração de renda para que ela funcione.",
             "o texto descreve com clareza a mudança de moradia e o endividamento.",
             "a alternativa D atrai pela menção à área de deslizamento; mas a contradição do texto é financeira."),
        "Peça que os alunos montem um orçamento mensal de uma família com dois salários mínimos, incluindo contas de água, luz, condomínio e prestações.",
        "Programas de moradia popular seguem discutindo como garantir que as famílias consigam arcar com os custos da nova casa.",
        recsp("34"),
        fontes("34")),
    "35": mc(
        "Texto de Jaime Benchimol (2008): no alvorecer do século XX, o Rio de Janeiro sofreu uma intervenção que alterou profundamente sua fisionomia e estrutura, e que repercutiu como um terremoto nas condições de vida da população.\n\nO texto se refere à reforma urbanística na capital da República. Em que estão a ação do governo e seu resultado social?",
        "A reforma do prefeito Pereira Passos (1902-1906) abriu avenidas e modernizou o centro do Rio. Para isso, **demoliu cortiços**, onde vivia grande parte da população pobre, que foi expulsa do centro. Somada à vacinação obrigatória, essa situação levou à **revolta da população pobre**: a Revolta da Vacina (1904). Resposta **B**.",
        {"A": "A reforma não se baseou na cobrança de impostos; o deslocamento para a periferia veio das demolições.",
         "C": "A reforma priorizou avenidas e o porto, não um sistema de transporte de massa.",
         "D": "A elite apoiou a reforma, que modernizou a cidade segundo o modelo europeu.",
         "E": "A reforma destruiu moradias populares e dispersou os trabalhadores, em vez de construir novas casas para eles."},
        "O que o governo derrubou no centro do Rio para abrir avenidas? Como reagiu quem morava lá?",
        recs("35"),
        [cl(HIS, CHIS, "Brasil República (1889-1930)", "Reforma Pereira Passos e Revolta da Vacina"),
         cl(GEO, ORG, URB, "Reformas urbanas e segregação")],
        prof("35",
             "relacionar a reforma urbana do Rio no início do século XX à destruição de cortiços e à Revolta da Vacina.",
             "o texto fala de um \"terremoto nas condições de vida\", o que indica o impacto sobre os pobres.",
             "o texto não cita cortiços nem revolta; o aluno precisa conhecer o contexto histórico."),
        "Mostre fotos do centro do Rio antes e depois da reforma de Pereira Passos e peça que os alunos identifiquem o que mudou.",
        "Grandes obras urbanas que removem moradores de baixa renda seguem gerando debate sobre o direito à moradia.",
        recsp("35"),
        fontes("35")),
    "36": mc(
        "Gráfico (IBGE, Censos de 2000 e 2010): brasileiros de 5 anos ou mais que viviam no exterior e retornaram ao Brasil. No Censo de **2000**: **78 460** pessoas; no Censo de **2010**: **163 017** pessoas.\n\nQue fator no Brasil explica a situação social mostrada no gráfico?",
        "O número de brasileiros que voltaram do exterior **mais que dobrou** entre os dois censos. Na década de 2000, a economia brasileira cresceu e passou a **gerar mais empregos**, enquanto países que recebiam emigrantes brasileiros enfrentavam crise. A **expansão da demanda de mão de obra** no Brasil atraiu esses emigrantes de volta. Resposta **E**.",
        {"A": "O trabalho formal cresceu no Brasil na década de 2000; seu declínio afastaria, e não atrairia, os emigrantes.",
         "B": "O gráfico não se explica por um subsídio do governo; a volta acompanha a oferta de trabalho.",
         "C": "Controlar a migração não faria mais brasileiros voltarem ao país.",
         "D": "Uma renda menor desestimularia a volta; o retorno indica oportunidades melhores no Brasil."},
        "O número de retornos subiu ou desceu entre 2000 e 2010? O que faria uma pessoa que mora no exterior decidir voltar?",
        recs("36"),
        [cl(GEO, CGEO, "População e demografia", "Migração de retorno"),
         cl(GEO, PROD, IND, "Mercado de trabalho e migração")],
        prof("36",
             "relacionar o aumento da migração de retorno à expansão da oferta de empregos no Brasil.",
             "o gráfico mostra um aumento grande e simples de ler.",
             "o aluno precisa relacionar a migração a fatores de atração do país de origem, não só a fatores de expulsão do país de destino."),
        "Peça que os alunos listem motivos que levam uma pessoa a emigrar e a voltar, separando fatores de atração e de expulsão.",
        "A emigração e o retorno de brasileiros acompanham as fases de crescimento e de crise da economia.",
        recsp("36"),
        fontes("36")),
    "37": mc(
        "Discurso de posse de Getúlio Vargas como chefe do Governo Provisório (3 nov. 1930): o trabalho de recomposição não admite medidas contemporizadoras; exige o reajustamento social e econômico de todos os rumos até então seguidos. \"Comecemos por desmontar a máquina do favoritismo parasitário, com toda sua descendência espúria.\"\n\nPara legitimar o regime implantado em 1930, Vargas critica o quê?",
        "A \"máquina do favoritismo\" é o sistema da Primeira República, em que as **oligarquias estaduais** (sobretudo de São Paulo e Minas Gerais) controlavam a política com fraudes eleitorais, voto de cabresto e a política dos governadores. A Revolução de 1930 se apresentou como o fim desse **controle oligárquico**. Resposta **B**.",
        {"A": "Os partidos da Primeira República eram estaduais e controlados pelas oligarquias; não havia funcionamento regular a criticar.",
         "C": "A Constituição de 1891 era federalista, dava autonomia aos estados; Vargas criticava o poder das oligarquias, não o centralismo.",
         "D": "Na Primeira República não havia mecanismo eficaz contra as fraudes; a Justiça Eleitoral foi criada depois de 1930.",
         "E": "O discurso não fala da participação popular; ataca o favoritismo das elites."},
        "Quem mandava na política brasileira antes de 1930? O que Vargas quis dizer com \"favoritismo parasitário\"?",
        recs("37"),
        [cl(HIS, CHIS, "Era Vargas", "Revolução de 1930 e Governo Provisório"),
         cl(HIS, CHIS, "Brasil República (1889-1930)", "Oligarquias e política dos governadores")],
        prof("37",
             "identificar no discurso de Vargas a crítica ao domínio das oligarquias da Primeira República.",
             "a expressão \"favoritismo parasitário\" remete às práticas oligárquicas.",
             "a alternativa C confunde federalismo com centralismo; o aluno precisa conhecer a Constituição de 1891."),
        "Peça que os alunos comparem o discurso de Vargas com charges da época sobre a política do café com leite.",
        "A Justiça Eleitoral, criada no início da Era Vargas, segue responsável por organizar as eleições no Brasil.",
        recsp("37"),
        fontes("37")),
    "38": mc(
        "Texto de J. A. Souza e colegas (2010): a crise do modelo de desenvolvimento brasileiro, perverso e excludente, foi marcada sobretudo pela concentração de renda. Suas consequências aparecem em problemas como gastos enormes com segurança pública, vias saturadas e mal planejadas, poluição da água e aglomerados urbanos sem infraestrutura.\n\nNo espaço urbano brasileiro, vêm se agravando problemas socioambientais ligados a um modelo de desenvolvimento excludente. Qual ação pode colaborar para resolvê-los?",
        "Os problemas citados (violência, trânsito, poluição, moradias sem infraestrutura) vêm de um crescimento que **separou economia e questões sociais**. A saída é **planejar as cidades** levando em conta, ao mesmo tempo, as **necessidades econômicas e sociais** da população. Resposta **B**.",
        {"A": "Melhorar a vida no campo é importante, mas não resolve os problemas que já existem nas cidades.",
         "C": "Transferir populações para outros estados é uma remoção forçada, que não ataca a exclusão.",
         "D": "Respeitar a cultura dos grupos é importante, mas não enfrenta, sozinho, problemas de infraestrutura e de renda.",
         "E": "Assentar pessoas nas margens de rios urbanos aumentaria o risco de enchentes e a poluição da água."},
        "Os problemas do texto têm origem só econômica, só social ou nas duas? Que tipo de plano para a cidade levaria as duas em conta?",
        recs("38"),
        [cl(GEO, ORG, URB, "Planejamento urbano e exclusão social"),
         cl(GEO, PROD, IND, "Urbanização e problemas socioambientais")],
        prof("38",
             "propor o planejamento urbano integrado como resposta aos problemas de um modelo de desenvolvimento excludente.",
             "o texto liga a crise à concentração de renda e lista problemas urbanos.",
             "as alternativas A e D parecem razoáveis, mas não respondem aos problemas urbanos já instalados."),
        "Peça que os alunos identifiquem um problema urbano do bairro da escola e proponham uma solução que leve em conta aspectos econômicos e sociais.",
        "Os planos diretores das cidades brasileiras são revistos periodicamente e definem regras para o uso do espaço urbano.",
        recsp("38"),
        fontes("38")),
    "39": mc(
        "Texto de A. J. Souza (1995): pense no crescimento tecnológico de sua cidade nos últimos 10 ou 15 anos; embora ela tenha crescido, a maioria dos novos bairros é moradia de pessoas humildes que foram expulsas do centro pelo progresso técnico-científico ou vieram do campo e de outras regiões em busca de melhores condições de vida, mas agora vivem em lugares **sem serviços básicos**.\n\nCom as transformações tecnológicas, as pessoas buscam novas formas de sobrevivência e ocupam espaços de modo irregular. O poder público deve criar políticas capazes de gerar o quê?",
        "O problema descrito é a falta de **moradia digna** e de **serviços básicos** (água, esgoto, transporte, escola) nos novos bairros. A política adequada é oferecer **locais de moradia dignos e infraestrutura adequada** para esses moradores. Resposta **B**.",
        {"A": "Adaptar as moradias não resolve a falta de serviços básicos no bairro.",
         "C": "Mutirões para melhorar a aparência das casas não levam serviços básicos aos bairros.",
         "D": "Financiar construções não garante infraestrutura para quem já mora nos novos bairros.",
         "E": "Regularizar terrenos em áreas inadequadas manteria as pessoas em situação de risco."},
        "O que falta nos bairros novos descritos no texto? Qual alternativa leva isso até os moradores?",
        recs("39"),
        [cl(GEO, ORG, URB, "Habitação e infraestrutura urbana"),
         cl(GEO, PROD, IND, "Crescimento urbano e periferização")],
        prof("39",
             "identificar a política pública que responde à falta de moradia digna e de serviços básicos.",
             "o texto diz claramente que os novos bairros não têm serviços básicos.",
             "as alternativas tratam de partes do problema; o aluno precisa escolher a que trata da moradia e da infraestrutura ao mesmo tempo."),
        "Peça que os alunos mapeiem os serviços básicos existentes no bairro onde moram e comparem com os de outros bairros da cidade.",
        "O acesso a saneamento básico ainda é desigual entre bairros e cidades brasileiras.",
        recsp("39"),
        fontes("39")),
    "40": mc(
        "Notícia (Estadão, 2011): o governo de Cingapura, diante de reclamações de residentes que precisam competir com estrangeiros por emprego, endureceu as regras para empresas contratarem estrangeiros em cargos de nível médio. A partir de janeiro de 2012, o estrangeiro precisa ganhar 3 000 dólares cingapurianos (2 493 dólares americanos) ou mais por mês para obter o visto de trabalho.\n\nAs medidas do governo de Cingapura buscam favorecer o quê?",
        "A medida dificulta a contratação de estrangeiros com salários médios, para que essas vagas fiquem com os moradores do país, que reclamavam da concorrência. O objetivo é favorecer a **inserção da mão de obra local no mercado de trabalho**. Resposta **A**.",
        {"B": "A medida restringe a contratação de imigrantes; não amplia a participação deles.",
         "C": "A notícia fala de regras para empresas em geral, não da atuação de empresas estatais.",
         "D": "A medida restringe os trabalhadores estrangeiros; e a notícia não fala do setor primário.",
         "E": "A medida trata de vistos de trabalho, não de atração de investimentos financeiros."},
        "Quem estava reclamando, segundo a notícia? A medida amplia ou restringe a contratação de estrangeiros?",
        recs("40"),
        [cl(GEO, PROD, GLOB, "Migração internacional e mercado de trabalho"),
         cl(GEO, CGEO, "População e demografia", "Políticas migratórias")],
        prof("40",
             "identificar o objetivo de uma política migratória restritiva: proteger o emprego da população local.",
             "a notícia explica o motivo (reclamações dos residentes) e a medida.",
             "o aluno precisa ler com atenção que a medida restringe estrangeiros; B e D dizem o contrário."),
        "Organize um debate sobre os efeitos de restringir a imigração, para os moradores e para a economia do país.",
        "Regras para vistos de trabalho seguem em discussão em vários países que recebem imigrantes.",
        recsp("40"),
        fontes("40")),
}

salvar(PROVA, F)

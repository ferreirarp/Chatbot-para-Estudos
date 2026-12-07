#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 66 a 75."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D1_CD1"
GEO, HIS, SOC = "Geografia", "História", "Sociologia"
HISC = "História: períodos e historiografia (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2023/enem-dia-1-prova-azul-05-11-2023-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2023"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/1dia/enem2023_1dia.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2023 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    66: "considerando-realidade-brasileira-os-textos-se-aproximam-ao-apresentarem-uma-reflexao-sobre-oa",
    67: "no-sul-da-bahia-desde-o-seculo-xviii-tem-se-registros-de-um-tipo-de-sistema-agroflorestal",
    68: "aglomeracao-urbana-representada-no-texto-resulta-em",
    69: "o-texto-evidencia-situacao-representativa-de",
    70: "o-acontecimento-descrito-no-texto-ocorrido-em-meados-dos-anos-1970-atesta-seguinte-caracteristic",
    71: "na-visao-autor-o-problema-central-da-situacao-descrita-e-desencadeado-pela",
    72: "os-textos-apresentam-perspectivas-da-nova-corrida-espacial-que-revelam-respectivamente",
    73: "qual-acontecimento-periodo-contribuiu-diretamente-para-o-agravamento-da-situacao-descrita",
    74: "ao-comparar-no-texto-vertente-da-dominacao-territorial-com-os-aspectos-culturais-os-incas-tinha",
    75: "qual-mudanca-no-comportamento-social-proposta-reportada-no-texto-reflete",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in range(66, 76):
    novo(f"pol{n}", f"Questão {n}, caderno azul: gabarito e resolução (Poliedro)", POL.format(n=n), "comentario")
novo("quarto_despejo", "Quarto de Despejo, de Carolina Maria de Jesus", "https://pt.wikipedia.org/wiki/Quarto_de_Despejo", "wikipedia")
novo("favelas_sp", "Favelas na cidade de São Paulo", "https://pt.wikipedia.org/wiki/Favelas_na_cidade_de_S%C3%A3o_Paulo", "wikipedia")
novo("cacauicultura", "Cacauicultura (inclui o sistema cabruca)", "https://pt.wikipedia.org/wiki/Cacauicultura", "wikipedia")
novo("agrofloresta", "Agrofloresta (sistema agroflorestal)", "https://pt.wikipedia.org/wiki/Sistema_agroflorestal", "wikipedia")
novo("problemas_recife", "Problemas do Recife (ocupação de mangues e moradia precária)", "https://pt.wikipedia.org/wiki/Problemas_do_Recife", "wikipedia")
novo("mucambo", "Mocambo (habitação precária)", "https://pt.wikipedia.org/wiki/Mucambo_(cabana)", "wikipedia")
novo("talibã", "Talibã", "https://pt.wikipedia.org/wiki/Talib%C3%A3", "wikipedia")
novo("apartheid_genero", "Apartheid de gênero", "https://pt.wikipedia.org/wiki/Apartheid_de_g%C3%A9nero", "wikipedia")
novo("herzog_foto", "Foto de Vladimir Herzog morto", "https://pt.wikipedia.org/wiki/Foto_de_Vladimir_Herzog_morto", "wikipedia")
novo("ditadura", "Ditadura militar brasileira", "https://pt.wikipedia.org/wiki/Ditadura_militar_brasileira", "wikipedia")
novo("grilagem", "Grilagem de terras", "https://pt.wikipedia.org/wiki/Grilagem_de_terras", "wikipedia")
novo("desmat_br", "Desmatamento no Brasil", "https://pt.wikipedia.org/wiki/Desmatamento_no_Brasil", "wikipedia")
novo("corrida_bilionarios", "Corrida espacial dos bilionários", "https://pt.wikipedia.org/wiki/Corrida_espacial_dos_bilion%C3%A1rios", "wikipedia")
novo("era_descob", "Era dos Descobrimentos", "https://pt.wikipedia.org/wiki/Expans%C3%A3o_maritima", "wikipedia")
novo("pinhal_leiria", "Pinhal de Leiria (madeira para as naus dos Descobrimentos)", "https://pt.wikipedia.org/wiki/Pinhal_de_Leiria", "wikipedia")
novo("inca", "Império Inca", "https://pt.wikipedia.org/wiki/Imp%C3%A9rio_Inca", "wikipedia")
novo("inti", "Apu Inti, deus Sol dos incas", "https://pt.wikipedia.org/wiki/Apu_Inti", "wikipedia")
novo("racismo_futebol", "Racismo no futebol", "https://pt.wikipedia.org/wiki/Racismo_no_futebol", "wikipedia")
novo("racismo_br2", "Racismo no Brasil", "https://pt.wikipedia.org/wiki/Racismo_no_Brasil", "wikipedia")


def fontes(n):
    return (DESC.format(s=SLUG[n]), POL.format(n=n), OBJ)


F = {
    "66": mc(
        "- **Texto I**: trecho do diário de **Carolina Maria de Jesus** (*Quarto de despejo*), escrito numa favela de São Paulo nos anos 1950: \"Como é horrível ver um filho comer e perguntar: 'Tem mais?' [...] uma mãe que olha as panela e não tem mais.\"\n- **Texto II**: reportagem de 2021 com uma moradora de Petrolândia (PE) que perdeu o emprego e o auxílio: \"Tem dias que não tenho nem o leite da minha bebê.\"\n\nA pergunta: considerando a realidade brasileira, em que os textos se aproximam?",
        "Mais de **60 anos** separam os dois relatos, mas a cena é a mesma: uma mãe sem comida para os filhos. Os textos mostram que a fome e a miséria **se repetem** na história do país. É a **recorrência da miséria**. Resposta **A**.",
        {"B": "Não se fala de saúde nem de planejamento; fala-se de falta de comida.",
         "C": "É o oposto: os textos mostram que a escassez **não** foi superada.",
         "D": "A economia não está \"constante\": a moradora perdeu emprego e auxílio. O que se mantém é a fome.",
         "E": "Nenhum dos textos romantiza a pobreza; os dois mostram sofrimento real."},
        "Quando a questão compara textos de **épocas diferentes** que contam a mesma coisa, a resposta costuma falar de **permanência** ou **repetição**.",
        [rec("quarto_despejo", "correta"), rec("favelas_sp", "analise"), rec("desc66", "C", "Descomplica")],
        [cl(SOC, SOCC, "Desigualdade e estratificação social", "Fome no Brasil: de Carolina Maria de Jesus a 2021"),
         cl(HIS, HISC, "República populista (1945-1964)", "Quarto de despejo como testemunho da pobreza urbana nos anos 1950")],
        "**Objetivo:** reconhecer a permanência de problemas sociais ao comparar textos de épocas diferentes.\n\n**O que facilita:** o próprio Texto II faz a ligação com Carolina.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H15 de Ciências Humanas; dificuldade \"para não zerar\" (nota equivalente 432).",
        "Leia trechos de *Quarto de despejo* e reportagens recentes sobre insegurança alimentar. Peça que a turma liste semelhanças e diferenças e discuta políticas públicas de combate à fome (Bolsa Família, merenda escolar, restaurantes populares).",
        "O Brasil voltou ao Mapa da Fome da ONU no período da pandemia e saiu dele de novo em 2025, segundo a FAO. *Quarto de despejo* tornou-se leitura obrigatória de vestibulares e um clássico sobre a desigualdade brasileira.",
        recp("quarto_despejo", "favelas_sp"),
        fontes(66)),
    "67": mc(
        "O texto descreve a **cabruca**, sistema agroflorestal do **sul da Bahia** registrado desde o século XVIII: o **cacau é plantado à sombra das árvores da floresta nativa** (o cacau tolera sombra). Por isso, é considerado \"**amigável para a vida silvestre**\" e conserva mais **biodiversidade** do que monoculturas (dendê, seringa, café), lavouras e pastagens.\n\nA pergunta: essa prática é exemplo de quê?",
        "A cabruca produz (cacau) **sem derrubar a floresta**: as árvores nativas continuam de pé, dando sombra. É produzir conservando: **utilização sustentável dos recursos naturais**. Resposta **B**.",
        {"A": "O cacau é cultura **permanente** (a árvore produz por anos), não temporária. E o texto destaca a conservação, não a difusão comercial.",
         "C": "Não há pecuária no texto; ao contrário, pastagens são citadas como piores para a biodiversidade.",
         "D": "O texto não fala de dieta de povos tradicionais.",
         "E": "A cabruca é tradicional, do século XVIII, e se opõe aos plantios convencionais (monoculturas)."},
        "Produção **+** floresta em pé **+** biodiversidade = **sustentabilidade**. Viu \"amigável para a vida silvestre\", pense nisso.",
        [rec("cacauicultura", "correta"), rec("agrofloresta", "analise"), rec("desc67", "A", "Descomplica")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Cabruca: cacau sob a Mata Atlântica no sul da Bahia"),
         cl(GEO, NAT, "Origem e evolução do conceito de sustentabilidade", "Sistemas agroflorestais e conservação da biodiversidade")],
        "**Objetivo:** reconhecer uma prática agrícola sustentável.\n\n**O que facilita:** o texto compara a cabruca com monoculturas e diz que ela conserva a biodiversidade.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H30 de Ciências Humanas; dificuldade facílima (nota equivalente 516).",
        "Compare com a turma duas fotos de satélite: uma área de cabruca e uma de monocultura. Discuta vantagens e desvantagens de cada sistema (produtividade, biodiversidade, carbono). Apresente outros sistemas agroflorestais (erva-mate sob araucárias, açaí na várzea).",
        "Chocolates finos produzidos com cacau de cabruca ganharam espaço no mercado. Estudos indicam que a cabruca estoca mais carbono que o cacau cultivado a pleno sol, o que a coloca no debate sobre agricultura e clima.",
        recp("cacauicultura", "agrofloresta"),
        fontes(67)),
    "68": mc(
        "No trecho de *O moleque Ricardo*, de José Lins do Rego, uma família de seis pessoas dorme numa **tapera de caixotes coberta de zinco**. Na maré cheia, a **água do mangue entra na casa**; mosquitos (maruins) picam as crianças; o mangue fede; **urubus** rondam; perto, lavam-se couros para um curtume e **peixes morrem envenenados**. São os **mocambos do Recife**.\n\nA pergunta: o que resulta dessa aglomeração urbana?",
        "A ocupação precária do mangue **altera** o ambiente: lixo e resíduos do curtume envenenam os peixes, atraem urubus, poluem a água. A cidade **interfere no espaço geográfico** (no mangue) e o transforma. Resposta **C**.",
        {"A": "O texto se passa no Recife, área urbana. Não há conservação do meio rural.",
         "B": "Não se fala de crescimento de vegetação. O mangue está degradado.",
         "D": "É o oposto: há poluição, mau cheiro e animais doentes. Não há equilíbrio.",
         "E": "Os urubus e maruins **proliferam** justamente por causa da degradação."},
        "Quando um texto literário descreve **poluição, mau cheiro, animais atraídos pelo lixo**, ele está mostrando a ação humana transformando (e degradando) o espaço.",
        [rec("problemas_recife", "correta"), rec("mucambo", "analise"), rec("desc68", "D", "Descomplica")],
        [cl(GEO, ORG, "Vida urbana", "Mocambos no mangue do Recife em José Lins do Rego"),
         cl(GEO, NAT, "As questões ambientais contemporâneas", "Ocupação precária e degradação de manguezais")],
        "**Objetivo:** relacionar a ocupação urbana precária à transformação do ambiente.\n\n**O que facilita:** as imagens de degradação são fortes.\n\n**O que dificulta:** a alternativa correta é formulada de modo abstrato (\"interferência do espaço geográfico\").\n\n**Dados do INEP:** habilidade H26 de Ciências Humanas; dificuldade facílima (nota equivalente 511).",
        "Mostre fotos atuais de palafitas e ocupações em mangues (Recife, Santos, Vitória) e compare com o trecho do romance. Discuta o direito à moradia e a proteção dos manguezais.",
        "Recife foi construída em grande parte sobre manguezais. A ocupação de áreas ambientalmente frágeis por populações de baixa renda continua sendo um problema urbano em várias capitais do litoral brasileiro.",
        recp("problemas_recife", "mucambo"),
        fontes(68)),
    "69": mc(
        "A notícia relata que mais de **220 juízas afegãs** vivem **escondidas** com medo de retaliação sob o **Talibã**. Uma delas condenou centenas de homens por **violência contra mulheres** (estupro, assassinato, tortura). Quando o Talibã tomou a cidade, **criminosos foram libertados** e as **ameaças de morte** começaram. Segundo ONGs, cerca de **87% das mulheres** afegãs serão vítimas de abuso.\n\nA pergunta: o texto evidencia uma situação representativa de quê?",
        "Juízas ameaçadas de morte por terem aplicado a lei, mulheres sem proteção, violência generalizada: é a violação de direitos básicos à vida, à segurança e à igualdade. É **desrespeito à dignidade humana**. Resposta **D**.",
        {"A": "As juízas não afrontaram as estruturas sociais; aplicaram a lei. Quem as ameaça são os que tomaram o poder.",
         "B": "O texto não fala de desprezo a valores religiosos.",
         "C": "\"Normas morais\" é vago. O que está em jogo são direitos humanos básicos.",
         "E": "Não há oposição a hierarquias; há perseguição a mulheres que exerciam a justiça."},
        "Ameaça de morte, violência contra mulheres, perseguição por aplicar a lei: tudo aponta para **direitos humanos** e **dignidade humana**.",
        [rec("talibã", "correta"), rec("apartheid_genero", "analise"), rec("desc69", "A", "Descomplica")],
        [cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Direitos das mulheres sob o Talibã"),
         cl(SOC, SOCC, "Gênero e sexualidade", "Violência de gênero e perseguição a juízas no Afeganistão")],
        "**Objetivo:** reconhecer violações à dignidade humana num contexto internacional.\n\n**O que facilita:** a situação descrita é muito grave e clara.\n\n**O que dificulta:** as erradas usam termos abstratos (\"estruturas sociais\", \"normas morais\").\n\n**Dados do INEP:** habilidade H12 de Ciências Humanas; dificuldade fácil (nota equivalente 531).",
        "Leia com a turma os artigos 1º e 2º da Declaração Universal dos Direitos Humanos e relacione com a situação das mulheres no Afeganistão. Discuta o papel de organismos internacionais.",
        "Desde que voltou ao poder em 2021, o Talibã restringiu o acesso de mulheres e meninas à educação além do ensino fundamental e a vários empregos. Organizações de direitos humanos descrevem a situação como \"apartheid de gênero\".",
        recp("talibã", "apartheid_genero"),
        fontes(69)),
    "70": mc(
        "O trecho de Elio Gaspari descreve o **enterro do jornalista Vladimir Herzog** (1975). A sociedade religiosa, **aterrorizada**, apressou o funeral. Jornalistas que tinham estado **presos no DOI** compareceram; um chorava: \"**Eles matam, eles matam!** Não pergunte nada.\" A atriz Ruth Escobar perguntou: \"Até quando vamos continuar **enterrando nossos mortos em silêncio**?\"\n\nA pergunta: que característica do regime da época o acontecimento atesta?",
        "Herzog foi chamado a depor no **DOI-CODI** (órgão de repressão do Exército) e morreu lá no mesmo dia, sob tortura; o regime apresentou a morte como suicídio. O medo no enterro mostra um Estado que usava órgãos oficiais para **prender, torturar e matar opositores**. É a **institucionalização de mecanismos repressivos para eliminar os focos de resistência**. Resposta **C**.",
        {"A": "Não há nada sobre estética popular nem integração nacional.",
         "B": "O episódio mostra terror e silêncio, não propaganda cívica.",
         "D": "O enterro não foi uma cerimônia do regime; foi apressado por medo.",
         "E": "Havia censura, mas os meios de comunicação não foram estatizados. E o texto trata de repressão, não de mídia."},
        "**DOI** (DOI-CODI) = órgão de repressão política da ditadura. Viu essa sigla, pense em prisão, tortura e morte de opositores.",
        [rec("herzog_foto", "correta"), rec("ditadura", "analise"), rec("desc70", "D", "Descomplica")],
        [cl(HIS, HISC, "Ditadura militar (1964-1985)", "Morte de Vladimir Herzog no DOI-CODI (1975)"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Repressão política e reação da sociedade civil")],
        "**Objetivo:** identificar a natureza repressiva da ditadura a partir de um episódio.\n\n**O que facilita:** frases como \"Eles matam\" e a menção ao DOI.\n\n**O que dificulta:** é preciso conhecer o que era o DOI-CODI.\n\n**Dados do INEP:** habilidade H15 de Ciências Humanas; dificuldade mediana (nota equivalente 588).",
        "Mostre a foto oficial divulgada pelo regime e explique as incoerências apontadas depois (o cinto que o macacão não tinha, os joelhos dobrados). Discuta o papel da imprensa e da sociedade civil na reação à morte de Herzog.",
        "A Corte Interamericana de Direitos Humanos condenou o Brasil em 2018 no caso Herzog, classificando a prisão, tortura e morte como crime contra a humanidade. O Instituto Vladimir Herzog mantém viva a memória do caso.",
        recp("herzog_foto", "ditadura"),
        fontes(70)),
    "71": mc(
        "O geógrafo Ariovaldo Umbelino de Oliveira afirma que a logística (estradas, portos) **ativa a especulação de terras** na Amazônia e que o desmatamento cresce também com a soja, **mas** atribuir a ela o fator principal \"parece não totalmente correto\". Para ele, a lógica do desmatamento está articulada pelo **tripé grileiros, madeireiros e pecuaristas**.\n\nA pergunta: na visão do autor, o que desencadeia o problema central?",
        "O primeiro elemento do tripé é o **grileiro**: quem se apropria **ilegalmente de terras públicas** (devolutas), muitas vezes com documentos falsos. Depois vem o madeireiro, que tira a madeira, e o pecuarista, que ocupa com pasto. Tudo começa com a **apropriação de áreas devolutas**. Resposta **A**.",
        {"B": "Sonegação de impostos não aparece no texto.",
         "C": "Exportação ilegal não é citada; a soja é legal e o autor relativiza o papel dela.",
         "D": "Desoneração (redução de impostos) de setores não é mencionada.",
         "E": "É a armadilha: leis ambientais mais fracas facilitam o desmatamento, mas o autor não fala disso. Ele aponta os agentes (grileiros, madeireiros, pecuaristas), a começar pela tomada ilegal de terras."},
        "Saiba o que é **grilagem**: tomada ilegal de terra pública (devoluta), com documentos falsos. É vocabulário essencial para questões sobre a Amazônia.",
        [rec("grilagem", "correta"), rec("desmat_br", "analise"), rec("desc71", "E", "Descomplica")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Grilagem, madeira e pecuária no desmatamento da Amazônia"),
         cl(GEO, NAT, "As questões ambientais contemporâneas", "Fronteira agropecuária amazônica")],
        "**Objetivo:** identificar a causa do desmatamento segundo o autor do texto.\n\n**O que facilita:** o texto nomeia o \"tripé\".\n\n**O que dificulta:** o aluno precisa saber que grileiro é quem toma terras públicas (devolutas); sem isso, a alternativa A parece não ter relação com o texto. E (legislação ambiental) é a explicação \"de senso comum\" e atrai muito. Isso explica a dificuldade alta.\n\n**Dados do INEP:** habilidade H19 de Ciências Humanas; dificuldade dificílima (nota equivalente 715).",
        "Monte com a turma o \"ciclo do desmatamento\": grilagem → retirada da madeira → pasto → (às vezes) soja. Use mapas do PRODES/INPE e discuta por que a regularização fundiária é central para combater o desmatamento.",
        "A grilagem de terras públicas segue entre as principais causas do desmatamento na Amazônia, segundo estudos de órgãos ambientais e pesquisadores. Grandes áreas de florestas públicas ainda não têm destinação definida.",
        recp("grilagem", "desmat_br"),
        fontes(71)),
    "72": mc(
        "- **Texto I** (reportagem): por enquanto só os ricos poderão viajar ao espaço, mas **toda a população poderá sentir os efeitos** dos avanços: tecnologias criadas para foguetes **podem voltar para a sociedade** (a câmera fotográfica veio de telescópios; o titânio, de foguetes).\n- **Texto II** (charge): \"Bilionários lançam nova era de viagens ao espaço...\". Um astronauta diz a um ET: \"**Viemos em paz!**\". O ET olha um tablet onde um **indígena** avisa: \"**Acredite em mim. Não confie nesse pessoal!**\"\n\nA pergunta: que perspectivas sobre a nova corrida espacial os textos revelam, respectivamente?",
        "O Texto I é **otimista**: espera benefícios para todos (**expectativa**). O Texto II usa a história da **colonização da América** (os europeus \"vieram em paz\" e os povos indígenas sofreram) para alertar o ET: **desconfie** dos bilionários. Resposta **B**: **expectativa e desconfiança**.",
        {"A": "O Texto I fala de progresso, mas não de dependência; e o Texto II não fala de progresso.",
         "C": "Não há angústia no Texto I, nem adaptação no Texto II.",
         "D": "O Texto II não mostra retrocesso; alerta para o risco de exploração.",
         "E": "A ordem está trocada: o receio está no Texto II, não no I. E \"civilidade\" não aparece."},
        "Em \"respectivamente\", confira a **ordem**: a primeira palavra vale para o Texto I e a segunda para o Texto II. Uma alternativa certa em ordem trocada está errada.",
        [rec("corrida_bilionarios", "correta"), rec("desc72", "analise", "Descomplica"), rec("obj", "E", "Curso Objetivo")],
        [cl(SOC, SOCC, "Ciência, tecnologia e sociedade", "Nova corrida espacial: expectativa e desconfiança"),
         cl(HIS, "Diversidade cultural, conflitos e vida em sociedade", "A Conquista da América", "Charge que compara a exploração espacial à colonização")],
        "**Objetivo:** comparar perspectivas de dois textos sobre o mesmo tema.\n\n**O que facilita:** a fala do indígena na charge é clara.\n\n**O que dificulta:** é preciso entender a referência histórica da charge (\"viemos em paz\" = colonizadores).\n\n**Dados do INEP:** habilidade H20 de Ciências Humanas; dificuldade fácil (nota equivalente 542).",
        "Peça que a turma liste prós e contras da exploração espacial privada (avanço tecnológico × desigualdade, lixo espacial, exploração de recursos). Relacione a charge com relatos indígenas sobre a chegada dos europeus.",
        "Em julho de 2021, os bilionários Richard Branson e Jeff Bezos fizeram voos suborbitais em naves das próprias empresas, inaugurando a chamada \"corrida espacial dos bilionários\".",
        recp("corrida_bilionarios"),
        fontes(72)),
    "73": mc(
        "O texto, sobre a história das florestas de Portugal, diz que nos **séculos XV e XVI** começou na Europa Ocidental uma \"**crise florestal**\": a demanda por **madeira** aumentou muito com o crescimento das cidades, da **metalurgia** e da **construção naval**, sobretudo nos países com mais atividade comercial e industrial.\n\nA pergunta: que acontecimento do período agravou diretamente essa situação?",
        "Séculos XV e XVI + construção naval + comércio = **Grandes Navegações**. Portugal e Espanha construíram centenas de caravelas, naus e galeões, todos de madeira. O **processo de expansão marítima** aumentou diretamente o consumo de madeira. Resposta **A**.",
        {"B": "O Renascimento foi um movimento cultural e artístico; não exigia grandes volumes de madeira.",
         "C": "A centralização política foi importante para financiar as navegações, mas não consumia madeira diretamente.",
         "D": "As reformas religiosas não têm ligação com o consumo de madeira.",
         "E": "O texto diz que as estruturas medievais estavam **desmoronando**. O feudalismo estava em crise, não sendo mantido."},
        "A pergunta pede o fator que contribuiu **diretamente**. Ache no texto a atividade que mais consome o recurso (construção naval) e ligue ao grande acontecimento da época.",
        [rec("era_descob", "correta"), rec("pinhal_leiria", "analise"), rec("desc73", "C", "Descomplica")],
        [cl(HIS, HISC, "Idade Moderna", "Expansão marítima e crise florestal na Europa"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Consumo de madeira na construção naval")],
        "**Objetivo:** relacionar um problema ambiental histórico a um processo econômico.\n\n**O que facilita:** a menção explícita à construção naval.\n\n**O que dificulta:** C pode atrair quem lembra que os Estados centralizados financiaram as navegações.\n\n**Dados do INEP:** habilidade H29 de Ciências Humanas; dificuldade fácil (nota equivalente 581).",
        "Estime com a turma quantas árvores eram necessárias para uma nau (dado de pesquisa) e multiplique pelas frotas portuguesas. Relacione com a exploração do pau-brasil e da Mata Atlântica no Brasil colonial.",
        "O Pinhal de Leiria, plantado na Idade Média e usado para fornecer madeira às naus dos Descobrimentos, sofreu um grande incêndio em 2017. A história ambiental tem estudado o impacto das navegações sobre as florestas.",
        recp("era_descob", "pinhal_leiria"),
        fontes(73)),
    "74": mc(
        "O texto descreve o **Império Inca** (Tahuantinsuyu), dividido em quatro partes, com capital em Cuzco. **Oficialmente**, os povos dominados deviam falar **quéchua**, adorar o **Sapa Inca e o Sol** e pagar taxas em **trabalho**. **No entanto**, o império era \"um **mosaico cultural**\": os povos adoravam o Sapa Inca e o Sol **e continuavam** a adorar seus **deuses locais** e a falar suas línguas.\n\nA pergunta: comparando dominação territorial e aspectos culturais, que postura tinham os incas?",
        "No território e no trabalho, o domínio era rígido. Mas na **religião**, os incas aceitavam que os povos mantivessem seus deuses ao lado do culto oficial. Postura **flexível no que diz respeito aos costumes religiosos**. Resposta **D**.",
        {"A": "\"Direitos humanos\" é um conceito moderno; aplicá-lo aos incas é anacronismo. E o texto não trata disso.",
         "B": "Não havia \"crenças coloniais\": o texto é sobre o império antes da chegada dos espanhóis.",
         "C": "Os tributos (em trabalho) eram **obrigatórios**. Não havia tolerância nesse ponto.",
         "E": "O trabalho periódico era uma obrigação imposta. As normas de trabalho não eram flexíveis."},
        "Repare no **\"No entanto\"**: ele separa o que era oficial (imposição) do que acontecia na prática (convivência de crenças). A resposta está depois dele.",
        [rec("inca", "correta"), rec("inti", "analise"), rec("desc74", "C", "Descomplica")],
        [cl(HIS, HISC, "América pré-colombiana", "Império Inca: domínio político e flexibilidade religiosa"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Mosaico cultural no Tahuantinsuyu")],
        "**Objetivo:** distinguir aspectos políticos e culturais da dominação inca.\n\n**O que facilita:** a expressão \"mosaico cultural\" e o \"No entanto\".\n\n**O que dificulta:** as alternativas têm estrutura parecida (adjetivo + área); é preciso checar cada área no texto.\n\n**Dados do INEP:** habilidade H9 de Ciências Humanas; dificuldade fácil (nota equivalente 566).",
        "Compare a postura inca com a de outros impérios (romano, que também incorporava deuses locais; espanhol, que impôs o catolicismo). Discuta o que é tolerância religiosa em diferentes épocas.",
        "O quéchua, língua oficial dos incas, ainda é falado por milhões de pessoas nos Andes e é uma das línguas oficiais do Peru e da Bolívia.",
        recp("inca", "inti"),
        fontes(74)),
    "75": mc(
        "A notícia conta que torcedores do **Fluminense** iniciaram um movimento para **mudar a letra** de um canto que chama o rival Flamengo de \"**mulambo imundo**\". O texto explica que \"mulambo\" é um termo surgido em **Angola, na época da escravidão**: era como os senhores chamavam os escravizados.\n\nA pergunta: que mudança de comportamento social a proposta reflete?",
        "O termo nasceu como forma de **inferiorizar pessoas escravizadas**. Ao pedir sua retirada, os torcedores reconhecem o **racismo** contido na palavra e o rejeitam. É a **condenação do preconceito racial**. Resposta **C**.",
        {"A": "O termo não tem origem em costumes da elite contra os quais se protesta; tem origem na escravidão.",
         "B": "Misoginia é ódio às mulheres; não é o caso.",
         "D": "Não se trata de homofobia.",
         "E": "Não se trata de machismo."},
        "O texto explica a **origem** do termo (escravidão). Essa explicação é a pista da resposta: a mudança tem a ver com raça.",
        [rec("racismo_futebol", "correta"), rec("racismo_br2", "analise"), rec("desc75", "A", "Descomplica")],
        [cl(SOC, SOCC, "Relações étnico-raciais", "Racismo em cantos de torcida e mudança de comportamento"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Palavras de origem escravista no vocabulário cotidiano")],
        "**Objetivo:** reconhecer uma mudança de comportamento social ligada ao combate ao racismo.\n\n**O que facilita:** a origem escravista do termo é explicada no texto.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H10 de Ciências Humanas; dificuldade \"para não zerar\" (nota equivalente 439).",
        "Peça que a turma pesquise a origem de expressões cotidianas ligadas à escravidão (\"a coisa tá preta\", \"mulato\", \"denegrir\") e discuta por que muitas pessoas propõem substituí-las.",
        "Casos de racismo em estádios levaram a punições a clubes e torcedores no Brasil e no exterior. Em 2023, a injúria racial foi equiparada ao crime de racismo pela Lei nº 14.532.",
        recp("racismo_futebol", "racismo_br2"),
        fontes(75)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém, 1º dia (caderno 1, azul): questões 86 a 90 (Ciências Humanas)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D1_CD1"
FIL, HIS, GEO, SOC = "Filosofia", "História", "Geografia", "Sociologia"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2025_PV_impresso_D3_CD1.pdf"
MEMO = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-1-questao-{n}"
HPM = "https://hplusmed.com.br/resolve/enem/2025/belem/questao-{n}/"
HPM_IDX = "https://hplusmed.com.br/resolve/enem/2025/belem/"
PFN88 = "https://profinho.com.br/blog/questao/humanas/enem-2025-para/dia-1-questao-88"

novo("hpm_idx", "Aplicação de Belém resolvida: gabarito e lista de questões", HPM_IDX, "comentario")
for n in (86, 88, 90):
    novo(f"memo{n}", f"Questão {n}: resolução passo a passo", MEMO.format(n=n), "comentario")
for n in (86, 87, 88, 90):
    novo(f"hpm{n}", f"Questão {n} resolvida e comentada", HPM.format(n=n), "comentario")
novo("pfn88", "Questão 88: a atuação do poder público (comentário)", PFN88, "comentario")
novo("milagre", "Milagre econômico brasileiro", "https://pt.wikipedia.org/wiki/Milagre_econ%C3%B4mico_brasileiro", "wikipedia")
novo("divida_al", "Crise da dívida externa latino-americana", "https://pt.wikipedia.org/wiki/Crise_da_d%C3%ADvida_externa_latino-americana", "wikipedia")
novo("des_sust", "Desenvolvimento sustentável (inclui o Princípio responsabilidade de Hans Jonas)", "https://pt.wikipedia.org/wiki/Uso_sustent%C3%A1vel", "wikipedia")
novo("responsabilidade", "Responsabilidade (ética)", "https://pt.wikipedia.org/wiki/Responsabilidade", "wikipedia")
novo("direito_moradia", "Direito à moradia (inclui déficit habitacional)", "https://pt.wikipedia.org/wiki/Direito_%C3%A0_moradia", "wikipedia")
novo("sfh", "Sistema Financeiro da Habitação", "https://pt.wikipedia.org/wiki/Sistema_Financeiro_da_Habita%C3%A7%C3%A3o", "wikipedia")
novo("hist_democracia", "História da democracia", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_da_democracia", "wikipedia")
novo("assembleia", "Assembleia popular", "https://pt.wikipedia.org/wiki/Assembleia_popular", "wikipedia")
novo("enchentes_nl", "Controle de enchentes nos Países Baixos", "https://pt.wikipedia.org/wiki/Controle_de_enchentes_nos_Pa%C3%ADses_Baixos", "wikipedia")
novo("zuiderze", "Golfo de Zuiderzê (e o dique Afsluitdijk)", "https://pt.wikipedia.org/wiki/Golfo_de_Zuiderz%C3%AA", "wikipedia")
novo("projeto_delta", "Obras do Projeto Delta", "https://pt.wikipedia.org/wiki/Obras_do_Projeto_Delta", "wikipedia")

F = {
    "86": mc(
        "O texto, de um economista da FGV, explica o \"**milagre econômico brasileiro**\" (1967-1973, durante a ditadura): crescimento muito alto, inflação em queda e superávits no balanço de pagamentos. Ele atribui o fenômeno em parte à política econômica do ministro Delfim Netto e em parte a uma **conjuntura externa muito favorável**.\n\nA pergunta: qual foi o fator determinante desse crescimento?",
        "A \"conjuntura externa favorável\" significava muito dinheiro disponível no mundo, emprestado a juros baixos. O Brasil recebeu **grandes volumes de empréstimos e investimentos estrangeiros**, que financiaram obras e indústrias. Por isso a dívida externa cresceu muito no período. Resposta **A**: ampliação da entrada de capital estrangeiro.",
        {"B": "O milagre ficou marcado pela **concentração** de renda e pelo arrocho salarial, não pela melhor distribuição.",
         "C": "Houve compra de máquinas, mas não uma transferência de tecnologia de ponta que explique o crescimento.",
         "D": "Os juros internacionais eram **baixos** naquele momento; a alta veio depois (fim dos anos 1970), contribuindo para a crise da dívida.",
         "E": "Os países ricos não reduziram suas barreiras protecionistas de modo a explicar o milagre."},
        "\"Conjuntura externa favorável\" nos anos 1970 = **crédito barato no exterior**. Lembre que o milagre deixou de herança uma grande dívida externa.",
        [rec("memo86", "correta", "Memorize Vestibular"), rec("hpm86", "analise", "Hplusmed"), rec("milagre", "enunciado"), rec("divida_al", "D")],
        [cl(HIS, HISC, "Ditadura militar (1964-1985)", "Milagre econômico e entrada de capital estrangeiro"),
         cl(HIS, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Crescimento com endividamento externo e concentração de renda")],
        "**Objetivo:** identificar o fator externo que sustentou o milagre econômico.\n\n**O que facilita:** o texto cita a \"conjuntura externa muito favorável\".\n\n**O que dificulta:** exige saber que essa conjuntura era de crédito abundante; D inverte a situação dos juros.\n\n**Dados do INEP:** habilidade H15; nível mediano.",
        "Monte uma linha do tempo: milagre (1968-1973), choque do petróleo (1973), alta dos juros (1979), crise da dívida e \"década perdida\" (anos 1980). Discuta o lado bom e o lado ruim do crescimento financiado por empréstimos.",
        "O debate sobre crescer com endividamento externo e sobre quem se beneficia do crescimento (distribuição de renda) segue presente na economia brasileira.",
        recp("milagre", "divida_al"),
        (MEMO.format(n=86), HPM.format(n=86), INEP)),
    "87": mc(
        "O filósofo **Hans Jonas** diz que a **responsabilidade perante o todo** (a humanidade) é o valor principal para o mundo de amanhã. Despertar um sentimento pela humanidade é tarefa educativa urgente. E aponta onde está o risco: na **conduta cotidiana** dentro dos Estados do mundo tecnificado, que pode avançar sem freio.\n\nA pergunta: diante do que esse valor funciona como suporte crítico?",
        "Jonas localiza a ameaça no **dia a dia** da sociedade técnica atual: consumo, uso de tecnologias sem pensar nas consequências para as gerações futuras. A responsabilidade é um freio crítico ao **comportamento da sociedade contemporânea**. Resposta **D**.",
        {"A": "O texto não critica uma elite específica; fala da conduta cotidiana de todos.",
         "B": "Autoridades políticas não são o alvo; Jonas pede porta-vozes da sociedade.",
         "C": "Não há crítica às camadas populares.",
         "E": "Transformar mentalidades é o que Jonas **propõe** (tarefa educativa), não aquilo que ele critica."},
        "Procure no texto **onde está o risco**: aqui, na \"conduta cotidiana\" do mundo tecnificado.",
        [rec("hpm87", "correta", "Hplusmed"), rec("des_sust", "dica"), rec("responsabilidade", "analise")],
        [cl(FIL, FILC, "Ética e moral", "Hans Jonas: princípio responsabilidade e gerações futuras"),
         cl(FIL, FILC, "Filosofia da ciência", "Ética para a civilização tecnológica")],
        "**Objetivo:** reconhecer o alvo da crítica ética de Hans Jonas.\n\n**O que facilita:** o texto cita a \"conduta cotidiana\".\n\n**O que dificulta:** E inverte a relação (o que Jonas propõe × o que critica).\n\n**Dados do INEP:** habilidade H23; nível mediano.",
        "Peça que os alunos escrevam um \"imperativo de responsabilidade\" para a turma, pensando nas consequências dos hábitos de hoje para quem viverá daqui a 50 anos (lixo eletrônico, emissões, consumo de água).",
        "O princípio da precaução e a ideia de responsabilidade com as gerações futuras aparecem em acordos climáticos, como os negociados na COP30, realizada em Belém.",
        recp("des_sust", "responsabilidade"),
        (HPM.format(n=87), HPM_IDX, INEP)),
    "88": mc(
        "O texto, de um livro do Ipea, diz que, mesmo nos países ricos, o mercado de moradias só chega às famílias de baixa renda quando há **crédito** para financiar a compra, garantido por **fundo público**. No Brasil, por causa da desigualdade de renda e da pobreza, esse financiamento precisa contar com **subsídios** amplos.\n\nA pergunta: que problema a atuação do poder público busca mitigar?",
        "Crédito, fundo público e subsídios para que famílias pobres consigam comprar casa: tudo isso serve para enfrentar a **falta de moradia adequada** para quem tem pouca renda, ou seja, o **déficit habitacional**. Resposta **B**.",
        {"A": "Gentrificação é a expulsão de moradores pobres por valorização de bairros; o texto trata de acesso à casa própria.",
         "C": "Desemprego não é o tema do texto.",
         "D": "Concentração fundiária é um problema do campo, ligado à posse da terra rural.",
         "E": "\"Especulação monetária\" refere-se a juros e moeda, não à moradia."},
        "Crédito + subsídio para famílias pobres comprarem casa → política contra o **déficit habitacional**.",
        [rec("hpm88", "correta", "Hplusmed"), rec("memo88", "E", "Memorize Vestibular"), rec("pfn88", "analise", "Profinho"), rec("direito_moradia", "dica"), rec("sfh", "enunciado")],
        [cl(GEO, ORG, "Vida urbana", "Déficit habitacional e financiamento subsidiado"),
         cl(SOC, SOCC, "Desigualdade e estratificação social", "Acesso à moradia e renda")],
        "**Objetivo:** relacionar políticas de financiamento habitacional ao problema do déficit de moradias.\n\n**O que facilita:** o texto fala explicitamente de imóveis residenciais para baixa renda.\n\n**O que dificulta:** A e D são temas próximos (urbano e fundiário) que podem confundir.\n\n**Dados do INEP:** habilidade H25; nível difícil.",
        "Apresente o conceito de déficit habitacional (coabitação, moradias precárias, aluguel excessivo) e peça que os alunos pesquisem programas como o Minha Casa, Minha Vida e seus resultados.",
        "O déficit habitacional brasileiro é estimado em milhões de domicílios, e o peso do aluguel no orçamento das famílias pobres é um dos seus principais componentes.",
        recp("direito_moradia", "sfh"),
        (HPM.format(n=88), MEMO.format(n=88), PFN88, INEP)),
    "89": mc(
        "O filósofo Leandro Konder, num texto para jovens, lembra que antigamente havia duas formas de governar: pelo **rei** (monarquia) ou por um **pequeno grupo de ricos** (aristocracia). Mas em algumas cidades da Grécia experimentou-se outra forma, na qual **os cidadãos decidiam os rumos da sociedade**.\n\nA pergunta: em que se sustenta esse modelo de governo?",
        "A forma de governo em que os próprios cidadãos decidem é a **democracia**, que se sustenta na **participação popular**. Em Atenas, os cidadãos se reuniam em assembleia para votar as leis. Resposta **E**.",
        {"A": "\"Mandato coletivo\" sugere representantes eleitos que dividem um cargo; o texto fala dos próprios cidadãos decidindo.",
         "B": "Autocracia religiosa é o governo de um só, em nome da religião: o oposto do texto.",
         "C": "Ditadura personalista concentra o poder em uma pessoa.",
         "D": "Absolutismo teocrático é o poder absoluto justificado pela religião."},
        "Demo (povo) + cracia (poder): democracia é o governo em que o **povo participa** das decisões.",
        [rec("hist_democracia", "correta"), rec("assembleia", "dica"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(SOC, SOCC, "Poder, Estado e cidadania", "Democracia como governo baseado na participação popular"),
         cl(HIS, ORG, "Cidadania e democracia na Antiguidade", "Democracia grega")],
        "**Objetivo:** reconhecer a democracia pela descrição de seu princípio.\n\n**O que facilita:** B, C e D descrevem governos de um só, opostos ao texto.\n\n**O que dificulta:** quase nada; A é o único distrator plausível.\n\n**Dados do INEP:** habilidade H14; nível fácil. Não foram encontradas resoluções comentadas desta questão; o gabarito E aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Compare a participação direta em Atenas com instrumentos atuais de participação no Brasil: plebiscito, referendo, iniciativa popular de lei, conselhos e orçamento participativo.",
        "Além do voto, a Constituição de 1988 prevê formas de participação direta, como o plebiscito, o referendo e os projetos de lei de iniciativa popular (como a Lei da Ficha Limpa).",
        recp("hist_democracia", "assembleia"),
        (HPM_IDX, INEP)),
    "90": mc(
        "Dois textos sobre os **Países Baixos (Holanda)**:\n- **Texto I:** foto de um **dique** gramado com uma estrada no topo; de um lado, a água; do outro, casas e pastos em terreno mais baixo.\n- **Texto II:** há 80 anos, os holandeses construíram uma barreira de **32 km** contra enchentes, que deu origem a uma rodovia e a novas regiões. O país fica **abaixo do nível do mar** e há séculos enfrenta as águas; os diques são questão de sobrevivência.\n\nA pergunta: o que esse exemplo evidencia sobre a relação humana com o meio físico?",
        "O país continua abaixo do nível do mar: a condição natural não mudou. O que os holandeses fizeram foi criar técnicas (diques, drenagem, pôlderes) para **viver e produzir apesar dessa limitação**. É a capacidade de **adaptar-se às limitações naturais**. Resposta **B**.",
        {"A": "O texto não fala de mineração; fala de proteção contra a água.",
         "C": "A vegetação não é mencionada; as terras ganhas ao mar foram ocupadas por estradas, casas e agricultura.",
         "D": "Os diques foram construídos para defesa contra inundações, não para a atividade portuária.",
         "E": "O desafio principal é o mar e as enchentes, não rios usados como vias de transporte."},
        "Quando a natureza impõe um limite (terra abaixo do mar) e a sociedade cria técnicas para conviver com ele, pense em **adaptação**.",
        [rec("hpm90", "correta", "Hplusmed"), rec("memo90", "A", "Memorize Vestibular"), rec("enchentes_nl", "dica"), rec("zuiderze", "enunciado"), rec("projeto_delta", "analise")],
        [cl(GEO, AMB, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Diques holandeses: adaptação a terras abaixo do nível do mar"),
         cl(GEO, AMB, "As questões ambientais contemporâneas", "Proteção contra enchentes e elevação do nível do mar")],
        "**Objetivo:** reconhecer a adaptação técnica das sociedades a limitações do meio físico.\n\n**O que facilita:** o texto diz que os diques são \"questão de sobrevivência\".\n\n**O que dificulta:** quase nada; é a questão mais fácil desse bloco.\n\n**Dados do INEP:** habilidade H26; nível \"facílima\".",
        "Mostre o mapa dos Países Baixos com as áreas abaixo do nível do mar. Depois compare com cidades brasileiras ameaçadas por enchentes e pela subida do mar (Recife, Belém, Santos) e discuta que soluções seriam possíveis.",
        "Com a elevação do nível do mar causada pelo aquecimento global, a experiência holandesa com diques e barreiras é estudada por cidades costeiras do mundo todo, tema presente na COP30, em Belém.",
        recp("enchentes_nl", "zuiderze", "projeto_delta"),
        (HPM.format(n=90), MEMO.format(n=90), INEP)),
}

salvar(PROVA, F)

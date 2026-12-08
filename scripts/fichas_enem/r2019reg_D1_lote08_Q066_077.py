#!/usr/bin/env python3
"""ENEM 2019, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 66 a 77."""
from base import cl, mc, salvar
from r2019reg_D1_fontes import PROVA, com_fonte, fontes, inep, recs, recsp, registrar

registrar()
GEO, HIS, SOC, FIL, ART = "Geografia", "História", "Sociologia", "Filosofia", "Artes"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
ARV = "Produção e recepção de textos artísticos"


def ficha_fontes(k):
    """Recursos, recursos do professor e fontes de uma questão com resolução publicada achada."""
    return recs(k), recsp(k), fontes(k)


F = {
    "66": mc(
        "Texto da revista *Saúde em Debate*: a criação do **SUS** \"como uma política para todos\" é uma das maiores conquistas da sociedade brasileira no século XX. A democracia envolve um Estado cujas políticas **protegem os cidadãos e reduzem as desigualdades**; o SUS fortalece a cidadania e o exercício de direitos, conforme a Constituição de 1988.\n\nA pergunta: quais são duas características da concepção dessa política pública?",
        "\"Política para todos\" = **universalismo** (atende qualquer pessoa, sem exigir contribuição). \"Reduzem as desigualdades\" = **igualitarismo** (busca de igualdade no acesso). Resposta **C**.",
        {"A": "O SUS é direito do cidadão e dever do Estado, não favor (paternalismo) nem caridade (filantropia).",
         "B": "Liberalismo e meritocracia defendem pouca intervenção do Estado e acesso por mérito, o oposto de um sistema público universal.",
         "D": "O texto fala de política coletiva e redução de desigualdades, não de individualismo.",
         "E": "O SUS nasceu da Constituição, não de uma revolução; e a coparticipação não é destacada no texto."},
        "Procure as expressões-chave: \"para todos\" (universal) e \"reduzem as desigualdades\" (igualitário).",
        *ficha_fontes(66)[:1], [cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "SUS: universalidade e equidade como direitos sociais"),
             cl(SOC, SOCC, "Poder, Estado e cidadania", "Estado de bem-estar e políticas públicas na Constituição de 1988")],
        "**Objetivo:** reconhecer os princípios de uma política pública a partir do texto.\n\n**O que facilita:** as expressões \"para todos\" e \"reduzem as desigualdades\".\n\n**O que dificulta:** os pares de conceitos exigem saber o significado de cada termo."
        + com_fonte("pela leitura: \"política para todos\" corresponde a universalismo e \"reduzem as desigualdades\" a igualitarismo",
                    "pelo conhecimento dos princípios do SUS (universalidade, equidade, integralidade, Lei 8.080/1990), que não combinam com paternalismo, meritocracia, individualismo ou revolucionarismo", "C")
        + inep(66),
        "Peça que a turma liste serviços do SUS que usa sem perceber (vacinação, vigilância sanitária, Samu, transplantes) e discuta o que significa um sistema universal.",
        "O papel do SUS na pandemia de covid-19 e na vacinação em massa reforçou o debate sobre financiamento e universalidade da saúde pública.",
        *ficha_fontes(66)[1:]),
    "67": mc(
        "O Texto I é de **Descartes** (*Meditações*): ele quer contemplar \"este Deus todo perfeito\", ponderar seus atributos e adorar \"a incomparável beleza dessa imensa luz\". O Texto II é de **J. Rachels**: qual a forma mais razoável de entender o mundo? Há **boa razão** para acreditar que foi criado por uma divindade? \"Não podemos dizer que a crença em Deus é 'apenas' uma questão de fé.\"\n\nA pergunta: os textos tratam de um questionamento da modernidade que defende um modelo centrado em quê?",
        "Descartes chega a Deus pela **razão** (as *Meditações* demonstram a existência de Deus por argumentos). Rachels pede **boas razões** para a crença, que não pode ser \"apenas\" fé. Nos dois, a pergunta sobre Deus é submetida ao exame racional: um modelo **centrado na razão humana**. Resposta **A**.",
        {"B": "A modernidade rompe com a explicação mitológica, e os textos buscam razões, não mitos.",
         "C": "Imanentismo (a explicação está no próprio mundo, sem Deus transcendente) não é o que os textos defendem; Descartes fala de um Deus perfeito.",
         "D": "O contratualismo trata da origem do Estado, não da crença em Deus.",
         "E": "Não há discussão sobre etnocentrismo."},
        "\"Boa razão para acreditar\", \"não apenas fé\": a palavra-chave é **razão**.",
        *ficha_fontes(67)[:1], [cl(FIL, FILC, "Filosofia moderna", "Racionalismo cartesiano e a questão de Deus"),
             cl(FIL, FILC, "Teoria do conhecimento", "Fé e razão: exigência de justificação racional da crença")],
        "**Objetivo:** reconhecer o racionalismo como marca da filosofia moderna.\n\n**O que facilita:** o Texto II fala explicitamente em \"boa razão\".\n\n**O que dificulta:** o Texto I parece só religioso, e o aluno precisa saber que Descartes demonstra Deus pela razão. Foi uma questão difícil, segundo os dados do INEP."
        + com_fonte("pela leitura do Texto II, que exige \"boa razão\" e nega que a crença seja só fé",
                    "pelo contexto do Texto I: nas *Meditações*, Descartes chega à existência de Deus por argumentos racionais, depois da dúvida metódica; as outras alternativas (mito, imanência, contrato, etnocentrismo) não aparecem nos textos", "A")
        + inep(67),
        "Apresente o argumento cartesiano da ideia de perfeição e peça que a turma o compare com uma justificativa baseada só na fé.",
        "Debates entre ciência e religião (por exemplo, sobre o ensino da evolução) retomam a exigência moderna de justificar crenças racionalmente.",
        *ficha_fontes(67)[1:]),
    "68": mc(
        "Texto do *Projeto Nova Cartografia Social*: a comunidade quilombola de **Mumbuca** (MG) tem organização coletiva tão expressiva que abastece a cidade de Jequitinhonha, como mostra a feira de sábado. Em **Campinho da Independência** (RJ), o artesanato encanta os turistas do litoral sul, e há um restaurante quilombola.\n\nA pergunta: as estratégias territoriais desses grupos visam garantir o quê?",
        "Abastecer a cidade vizinha com alimentos e vender artesanato e refeições aos turistas são formas de participar da economia da região. As estratégias garantem a **inserção econômica regional**. Resposta **C**.",
        {"A": "Não há menção a dívidas fiscais.",
         "B": "Reserva de mercado é exclusividade garantida por lei; as comunidades competem e vendem livremente.",
         "D": "Tarifas comerciais são instrumentos de Estado, não estratégias de comunidades.",
         "E": "As comunidades geram renda própria; o texto não fala de assistência pública."},
        "Feira que abastece a cidade + artesanato e restaurante para turistas = participação na economia da **região**.",
        *ficha_fontes(68)[:1],
        [cl(SOC, DIV, "História cultural dos povos africanos", "Comunidades quilombolas e estratégias econômicas territoriais"),
         cl(GEO, EST, "Produção e transformação dos espaços agrários", "Agricultura familiar quilombola e turismo de base comunitária")],
        "**Objetivo:** identificar a finalidade das estratégias territoriais de comunidades quilombolas.\n\n**O que facilita:** os exemplos são concretos (feira, artesanato, restaurante).\n\n**O que dificulta:** B e D usam vocabulário econômico que parece técnico e plausível."
        + inep(68),
        "Peça que a turma pesquise uma comunidade quilombola do seu estado: o que produz, onde vende, que desafios enfrenta para titular o território.",
        "O Censo 2022 do IBGE contou pela primeira vez a população quilombola (cerca de 1,3 milhão de pessoas); a titulação de territórios segue lenta.",
        *ficha_fontes(68)[1:]),
    "69": mc(
        "Texto de R. G. C. Silva: o povoado de **União Bandeirantes**, a 160 km de Porto Velho (RO), nos limites da Reserva Extrativista Jaci-Paraná e da Terra Indígena Karipuna, surgiu em 2000 a partir de camponeses, madeireiros, pecuaristas e **grileiros** que, à revelia do ordenamento territorial e diante da passividade do governo, **invadiram terras**. Hoje é a região de maior produção agrícola e leiteira do município.\n\nA pergunta: essa dinâmica de ocupação decorreu de quê?",
        "Grupos que avançam sobre áreas de floresta ainda pouco ocupadas, abrindo terras para madeira, gado e lavoura, formam as **frentes pioneiras** (fronteira agrícola em expansão na Amazônia). Resposta **E**.",
        {"A": "O texto não fala de máquinas; fala de ocupação de terras.",
         "B": "A colonização dirigida é planejada pelo Estado; aqui a ocupação foi espontânea, \"à revelia do ordenamento\" e com \"passividade governamental\".",
         "C": "Reforma agrária é distribuição de terras feita pelo Estado; houve invasão e grilagem.",
         "D": "O povoado está a 160 km da capital, em área rural; não é crescimento da periferia urbana."},
        "Invasão de terras na floresta por madeireiros, pecuaristas e grileiros, sem planejamento do Estado = **frente pioneira**.",
        *ficha_fontes(69)[:1], [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Frentes pioneiras e fronteira agrícola na Amazônia (Rondônia)"),
             cl(GEO, NAT, "As questões ambientais contemporâneas", "Grilagem e pressão sobre unidades de conservação e terras indígenas")],
        "**Objetivo:** identificar o processo de ocupação da fronteira amazônica.\n\n**O que facilita:** a lista de agentes (madeireiros, pecuaristas, grileiros).\n\n**O que dificulta:** B atrai quem lembra que Rondônia teve colonização dirigida nos anos 1970-1980; o texto fala de ocupação espontânea em 2000. Foi uma questão difícil, segundo os dados do INEP."
        + com_fonte("pela leitura: ocupação espontânea por agentes econômicos avançando sobre a floresta, sem planejamento estatal, é o que caracteriza frente pioneira",
                    "por eliminação: B e C exigem ação planejada do Estado (o texto diz o contrário), A e D não aparecem no texto", "E")
        + inep(69),
        "Mostre a evolução do desmatamento em Rondônia em imagens de satélite (padrão \"espinha de peixe\") e relacione com o avanço das frentes pioneiras.",
        "Invasões e desmatamento em terras indígenas e unidades de conservação de Rondônia (como a TI Karipuna) seguem denunciados por órgãos ambientais.",
        *ficha_fontes(69)[1:]),
    "70": mc(
        "Texto de Vasconcelos, Sudo e Sudo: nunca o corpo magro foi tão valorizado como ideal, aparecendo em revistas, jornais e propagandas e virando sonho de consumo. Nessa lógica, o **gordo** é visto como sem controle, sem saúde, um corpo \"estigmatizado pelo desvio\". Mas, segundo Marylin Wann, \"é perfeitamente possível ser gordo e saudável\": muitas vezes os gordos adoecem pelo estresse e pela opressão, não pela gordura.\n\nA pergunta: que crítica o texto faz ao tratamento predominante na mídia sobre saúde e corpo?",
        "O texto **contesta** a ideia, repetida pela mídia, de que gordo é sinônimo de doente: questiona um **estereótipo consolidado** e mostra que a doença pode vir da opressão. A crítica se faz pela **contestação dos estereótipos consolidados**. Resposta **E**.",
        {"A": "O padrão de magreza é atual (\"em nenhuma outra época\"), não uma estética antiga.",
         "B": "O texto não fala de crendices populares.",
         "C": "A mídia não está propagando ciência; o texto usa uma pesquisadora justamente para questionar a mídia.",
         "D": "A mídia de fato repete o discurso dominante, mas a alternativa pede a **crítica** que o texto faz; essa crítica é a contestação do estereótipo do gordo doente."},
        "Leia o \"Entretanto\": é ali que o texto vira crítica, contestando a ideia de que gordo = doente.",
        *ficha_fontes(70)[:1],
        [cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Mídia, padrão de magreza e estigma do corpo gordo"),
         cl(SOC, DIV, "Cultura Material e imaterial", "Estereótipos corporais e gordofobia")],
        "**Objetivo:** identificar a crítica do texto ao discurso midiático sobre o corpo.\n\n**O que facilita:** o \"Entretanto\" marca a virada crítica.\n\n**O que dificulta:** D descreve bem o que a mídia faz e pode atrair; é preciso perceber que o comando pede a **crítica** formulada pelo texto, que é contestar o estereótipo (gabarito oficial: E)."
        + inep(70),
        "Analise com a turma capas de revistas e postagens de influenciadores: que corpos aparecem? Que palavras associam corpo e saúde?",
        "O termo gordofobia entrou no debate público, e campanhas e leis municipais passaram a tratar da discriminação contra pessoas gordas.",
        *ficha_fontes(70)[1:]),
    "71": mc(
        "Texto de David Harvey: no capitalismo, as crises forçam algum tipo de **racionalização**; em geral, expandem a capacidade produtiva e renovam as condições de acumulação. Cada crise é uma mudança para \"um nível novo e superior\" de acumulação.\n\nA pergunta: qual a condição para a inclusão dos trabalhadores nesse novo processo produtivo?",
        "Se cada crise leva a um nível produtivo \"novo e superior\" (novas tecnologias e formas de organização), o trabalhador precisa dominar essas novas exigências para ser incluído: a **qualificação profissional**. Resposta **D**.",
        {"A": "Sindicatos defendem direitos, mas não são condição para entrar num processo produtivo novo.",
         "B": "Votar não está relacionado à inclusão no processo produtivo.",
         "C": "Migrar para outro país não é condição geral para os trabalhadores.",
         "E": "Regulamentação funcional (regras de cargos) não garante, por si, inclusão no novo patamar tecnológico."},
        "\"Nível novo e superior\" de produção exige trabalhadores com **novas habilidades**.",
        *ficha_fontes(71)[:1], [cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Crises do capitalismo, reestruturação produtiva e qualificação do trabalhador"),
             cl(SOC, SOCC, "Trabalho e sociedade", "Exigências de qualificação no mercado de trabalho")],
        "**Objetivo:** relacionar reestruturação produtiva e exigência de qualificação.\n\n**O que facilita:** a ideia de \"nível superior\" sugere novas exigências.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova."
        + com_fonte("pela leitura: se a crise leva a um patamar produtivo superior (mais tecnologia, mais racionalização), a inclusão depende de o trabalhador acompanhar essas exigências",
                    "por eliminação: A, B, C e E tratam de organização política, voto, migração ou regras, sem ligação com o novo nível de produção descrito", "D")
        + inep(71),
        "Peça que a turma pesquise profissões que surgiram e desapareceram nos últimos 30 anos e discuta que qualificações cada mudança exigiu.",
        "A automação e a inteligência artificial reacendem o debate sobre requalificação de trabalhadores e sobre quem fica de fora dessas mudanças.",
        *ficha_fontes(71)[1:]),
    "72": mc(
        "Artigos da **Constituição de 1824**: as nomeações de deputados e senadores são feitas por eleições em que a \"massa dos cidadãos ativos\" escolhe, nas assembleias paroquiais, os **eleitores de província**, e **estes** escolhem os representantes. São excluídos de votar: menores de 25 anos (com exceções), filhos que vivem com os pais, criados, religiosos de clausura e **quem não tiver renda líquida anual de cem mil réis**.\n\nA pergunta: o sistema eleitoral do início do Império é marcado por quê?",
        "Os cidadãos escolhem eleitores, e estes escolhem os deputados: **voto indireto**. Quem não tem renda mínima não vota: **voto censitário** (baseado na renda). Resposta **B**.",
        {"A": "Grande parte da população era excluída; e o voto não era secreto (o sigilo só veio na República, com o Código Eleitoral de 1932).",
         "C": "As exclusões por renda e condição social mostram restrição, não abertura.",
         "D": "O texto não trata de partidos nem de fiscalização estatal.",
         "E": "O parlamentarismo só se estabeleceu no Segundo Reinado (1847); e a Constituição de 1824 criou o Poder Moderador, pouco liberal."},
        "\"Os eleitores de província, e estes, os representantes\" = indireto. \"Renda líquida anual cem mil réis\" = censitário.",
        *ficha_fontes(72)[:1], [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Constituição de 1824: voto indireto e censitário"),
             cl(HIS, HISC, "Brasil Império", "Cidadania restrita no Primeiro Reinado")],
        "**Objetivo:** identificar as características do sistema eleitoral de 1824 a partir do texto legal.\n\n**O que facilita:** os dois traços estão explícitos nos artigos.\n\n**O que dificulta:** E atrai quem associa Império a parlamentarismo."
        + com_fonte("pela leitura dos artigos: o art. 90 descreve eleição em dois graus (indireta) e o art. 92, V, exige renda mínima (censitária)",
                    "pelo conhecimento histórico da Constituição de 1824, conhecida pelo voto indireto e censitário, sem sigilo e com Poder Moderador; as demais alternativas contrariam esses traços", "B")
        + inep(72),
        "Monte com a turma uma linha do tempo do voto no Brasil: 1824 (censitário), 1891 (fim da renda, analfabetos excluídos), 1932 (voto feminino e secreto), 1985/1988 (analfabetos e jovens de 16 anos).",
        "A ampliação do voto (analfabetos em 1985, facultativo aos 16 anos desde 1988) mostra como a cidadania política se expandiu desde o Império.",
        *ficha_fontes(72)[1:]),
    "73": mc(
        "Texto de L. Chianca: o cristianismo incorporou antigas práticas ligadas ao **fogo** para criar uma festa sincrética. A Igreja fixou a data de São João Batista de modo que as festas do **solstício de verão europeu**, com suas fogueiras, viraram \"fogueiras de São João\". Na Baixa Idade Média, práticas dessas festas (banhos, danças, cantos) foram perseguidas; a partir do Concílio de Trento, a Igreja resolveu adotá-las e associá-las à doutrina cristã.\n\nA pergunta: para se fortalecer, a instituição adotou práticas que consistem em quê?",
        "A Igreja pegou festas populares não cristãs (do solstício) e as transformou em festas de santos. Isso é a **apropriação de cerimônias seculares** (aqui, no sentido de não religiosas, profanas). Resposta **C**.",
        {"A": "Atos ecumênicos reúnem diferentes religiões em diálogo; aqui a Igreja absorve uma festa.",
         "B": "As fogueiras não vêm da Bíblia; vêm de festas pagãs.",
         "D": "Não se trata de retomar ensinamentos dos apóstolos, mas de incorporar costumes populares.",
         "E": "As festas do solstício não eram rituais fundamentalistas; eram celebrações populares."},
        "Festa do solstício com fogueiras → \"fogueira de São João\". A Igreja **se apropriou** de uma festa que não era dela.",
        *ficha_fontes(73)[:1], [cl(HIS, DIV, "Cultura Material e imaterial", "Festas juninas: apropriação cristã das festas do solstício"),
             cl(HIS, HISC, "Idade Moderna", "Concílio de Trento e incorporação de festas populares")],
        "**Objetivo:** reconhecer a estratégia de apropriação cultural da Igreja.\n\n**O que facilita:** o texto descreve claramente a transformação das fogueiras do solstício.\n\n**O que dificulta:** o termo \"seculares\" (não religiosas) e a alternativa E, que usa a palavra \"ressignificação\"."
        + com_fonte("pela leitura: o texto mostra a Igreja incorporando práticas anteriores e alheias a ela (fogueiras do solstício) e associando-as à doutrina",
                    "por eliminação: A pressupõe diálogo entre religiões, B e D supõem origem bíblica ou apostólica e E chama de fundamentalistas festas populares, o que o texto não sustenta", "C")
        + inep(73),
        "Peça que a turma compare elementos da festa junina brasileira (fogueira, quadrilha, comidas de milho) e investigue a origem de cada um.",
        "As festas juninas do Nordeste (Campina Grande, Caruaru) e a quadrilha junina são reconhecidas como manifestações da cultura nacional e movimentam o turismo.",
        *ficha_fontes(73)[1:]),
    "74": mc(
        "Texto de Michel **Foucault**: não há um sujeito soberano, fundador, uma forma universal de sujeito encontrada em todos os lugares. O sujeito **se constitui** por práticas de sujeição ou, de modo mais autônomo, por práticas de liberdade, a partir de regras e estilos que se encontram no **meio cultural**.\n\nA pergunta: a subjetivação (a formação do sujeito) se efetiva em que dimensão?",
        "Para Foucault, o sujeito não é algo fixo e universal: ele **se forma** nas práticas, regras e estilos de cada meio cultural, isto é, nas relações sociais concretas, que variam no tempo e no espaço. Essa dimensão é **contingencial** (depende das circunstâncias) e **processada em interações sociais**. Resposta **C**.",
        {"A": "O texto não reduz a formação do sujeito a leis jurídicas.",
         "B": "Foucault não fala de pressupostos lógicos universais; ao contrário, nega uma forma universal de sujeito.",
         "D": "Não há princípios religiosos ou transcendentais no texto; o sujeito se forma no mundo social.",
         "E": "\"Essencial\" e \"substancialista\" supõem uma natureza fixa do sujeito, o que Foucault rejeita."},
        "\"Não há um sujeito universal\" + \"se constitui através das práticas\" = o sujeito é **construído socialmente**, conforme as circunstâncias.",
        *ficha_fontes(74)[:1],
        [cl(FIL, FILC, "Filosofia contemporânea", "Foucault: subjetivação por práticas de sujeição e de liberdade"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Identidade como construção social")],
        "**Objetivo:** compreender a concepção foucaultiana de sujeito.\n\n**O que facilita:** o texto nega explicitamente o sujeito universal, o que elimina B, D e E.\n\n**O que dificulta:** o termo \"contingencial\" é pouco conhecido."
        + inep(74),
        "Peça que cada aluno liste práticas e regras (da escola, da família, das redes) que ajudaram a formar quem ele é hoje.",
        "Debates sobre identidade nas redes sociais (perfis, algoritmos, influenciadores) retomam a ideia de que o sujeito se forma em práticas sociais.",
        *ficha_fontes(74)[1:]),
    "75": mc(
        "O Texto I é de **Francis Bacon** (*Novum Organum*, 1620): \"Os segredos da natureza se revelam mais sob a **tortura dos experimentos** do que no seu curso natural.\" O Texto II (M. Guimarães) diz que o ser humano, \"totalmente desintegrado do todo\", não percebe mais o equilíbrio da natureza e age de forma desarmônica, causando grandes desequilíbrios ambientais.\n\nA pergunta: os textos indicam uma relação da sociedade com a natureza caracterizada por quê?",
        "Bacon trata a natureza como algo a ser forçado (\"tortura\") para revelar segredos; o Texto II mostra a consequência: o ser humano, separado da natureza, a trata como coisa e a desequilibra. Nos dois, a natureza vira **objeto** à disposição humana: **objetificação do espaço físico**. Resposta **A**.",
        {"B": "Nenhum texto fala de criação divina.",
         "C": "Os textos falam de ruptura com a natureza, não de recuperação de saberes ancestrais.",
         "D": "O Texto II critica as consequências dessa postura; não afirma que o método científico é infalível.",
         "E": "A visão holística (do todo) é o que o Texto II diz que se **perdeu**, não o que caracteriza a relação descrita."},
        "\"Tortura dos experimentos\" e \"desintegrado do todo\": a natureza tratada como **coisa** (objeto).",
        *ficha_fontes(75)[:1], [cl(FIL, FILC, "Filosofia da ciência", "Bacon e a natureza como objeto do experimento"),
             cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Separação sociedade-natureza e crise ambiental")],
        "**Objetivo:** relacionar a visão moderna de ciência à crise ambiental.\n\n**O que facilita:** a palavra \"tortura\" no Texto I é muito forte.\n\n**O que dificulta:** E pode atrair porque o Texto II menciona \"o todo\"; mas é justamente o que foi perdido."
        + com_fonte("pela leitura dos dois textos: Bacon trata a natureza como algo a ser submetido pelo experimento, e o Texto II descreve o ser humano separado dela, agindo sobre ela como sobre uma coisa",
                    "por eliminação: B e C não aparecem nos textos, D contraria a crítica do Texto II e E descreve a visão que o Texto II diz ter sido perdida", "A")
        + inep(75),
        "Compare a frase de Bacon com textos de povos indígenas sobre a Terra (por exemplo, de Ailton Krenak) e discuta as duas visões de natureza.",
        "O debate sobre crise climática e sobre os direitos da natureza (reconhecidos em alguns países) questiona a visão da natureza como objeto.",
        *ficha_fontes(75)[1:]),
    "76": mc(
        "Texto de Hannah **Arendt** (*Origens do totalitarismo*): a atmosfera de loucura e irrealidade dos **campos de concentração** é a verdadeira \"cortina de ferro\" que os esconde do mundo. Vistos de fora, parecem algo extraterreno, separado da vida comum. Mais que o arame farpado, é a **irrealidade dos detentos** que leva a uma crueldade incrível e à **aceitação do extermínio como solução normal**.\n\nA pergunta: no encontro das temporalidades históricas, a análise evidencia uma crítica à naturalização de quê?",
        "Os campos separavam pessoas do resto da humanidade, tratando-as como \"irreais\", e isso tornava o extermínio \"normal\". Arendt critica a **naturalização da segregação humana**, que sustenta projetos de controle e eliminação de populações pelo Estado (**biopolíticos**). Resposta **D**.",
        {"A": "O texto não trata de ideário nacional nem de desigualdades sociais em geral.",
         "B": "O foco não é a justificativa de ações individuais, mas um sistema de exclusão.",
         "C": "Não há referência a religião nem a tradições hierárquicas.",
         "E": "O texto não trata de comportamentos punitivos culturais; trata de segregação e extermínio."},
        "Campo de concentração = separar pessoas e tratá-las como menos humanas. A palavra-chave é **segregação**.",
        *ficha_fontes(76)[:1],
        [cl(FIL, FILC, "Filosofia política", "Hannah Arendt: totalitarismo e campos de concentração"),
         cl(HIS, ORG, "Os sistemas totalitários na Europa do século XX", "Segregação e extermínio como política de Estado")],
        "**Objetivo:** compreender a crítica de Arendt à naturalização da segregação nos regimes totalitários.\n\n**O que facilita:** o texto fala explicitamente em aceitação do extermínio como normal.\n\n**O que dificulta:** o termo \"biopolíticos\" e a expressão \"encontro das temporalidades\" tornam o comando abstrato. Foi uma questão difícil, segundo os dados do INEP."
        + inep(76),
        "Leia com a turma depoimentos de sobreviventes (como Primo Levi) e discuta como a desumanização tornava a violência aceitável.",
        "O Dia Internacional em Memória das Vítimas do Holocausto (27 de janeiro) e debates sobre discursos que desumanizam grupos mantêm a análise de Arendt atual.",
        *ficha_fontes(76)[1:]),
    "77": mc(
        "Foto de um muro coberto de **grafite** colorido numa rua de São Paulo, com um canteiro pintado com a palavra \"veracidade\" (o texto-base fala do Beco do Batman). O texto (R. R. H. F. Valverde) descreve \"uma arte criada nas ruas e para as ruas\", marcada pela vida cotidiana, com técnicas, agentes e temas que não se encontram nas instituições tradicionais.\n\nA pergunta: essa manifestação artística integra um movimento contemporâneo de quê?",
        "O grafite ocupa muros, becos e calçadas, transformando a rua em espaço de arte e convivência, fora de museus e galerias. É a **apropriação dos espaços públicos** pelos artistas e pela população. Resposta **B**.",
        {"A": "O grafite não regula relações sociais; muitas vezes questiona regras.",
         "C": "A arte de rua é diversa; não padroniza culturas.",
         "D": "O texto diz que essa arte foge das instituições formais; não valoriza formalismos.",
         "E": "O muro grafitado não é patrimônio histórico sendo restaurado; é intervenção nova no espaço urbano."},
        "\"Arte criada nas ruas e para as ruas\" = a rua vira espaço da arte: **apropriação** do espaço público.",
        *ficha_fontes(77)[:1],
        [cl(ART, ARV, "Artes Visuais", "Grafite e arte urbana (Beco do Batman, São Paulo)"),
         cl(GEO, ORG, "Vida urbana", "Apropriação do espaço público pela arte de rua")],
        "**Objetivo:** relacionar a arte de rua à ocupação do espaço urbano.\n\n**O que facilita:** o texto diz \"nas ruas e para as ruas\".\n\n**O que dificulta:** E pode atrair quem pensa em revitalização urbana."
        + inep(77),
        "Peça que a turma fotografe grafites do bairro e discuta: o que mudou naquele lugar? Quem fez? Com que mensagem?",
        "Festivais de arte urbana e políticas de murais em grandes cidades mostram a disputa entre grafite, pichação e uso do espaço público.",
        *ficha_fontes(77)[1:]),
}

salvar(PROVA, F)

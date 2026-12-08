#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 46 a 57 (Ciências Humanas)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D1_CD1"
FIL, GEO, HIS, SOC = "Filosofia", "Geografia", "História", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GLOB = "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/enem2021_1dia.aspx"
PROVA_PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2021_PV_impresso_D1_CD1.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2021 (Curso Objetivo)", OBJ, "comentario")
SLUG = {
    46: "o-texto-indica-praticas-relacoes-cotidianas-trabalho-que-causam-para-o-individuo",
    47: "considerando-os-principios-que-legitimam-democracias-liberais-logica-economica-descrita-no-tex",
    48: "para-melhorar-producao-agricola-nas-regioes-mencionadas-tecnicas-referidas-no-texto-buscaram",
    49: "escritos-m-temporalidade-historica-aproximada-os-textos-se-distanciam-apresentarem-pontos-de-vist",
    50: "no-contexto-das-discussoes-ambientais-praticas-descritas-nos-textos-refletem-um-padrao-de-relaco",
    51: "considerando-o-debate-sobre-seguranca-hidrica-proposta-apresentada-no-texto-esta-pautada-noa",
    52: "tensoes-diplomaticas-expressas-no-texto-indicam-o-interesse-britanico-em",
    53: "destacar-expressoes-e-vivencias-populares-cotidiano-o-texto-mobiliza-os-seguintes-aspectos-da",
    54: "o-uso-de-novas-tecnologias-relacionado-controle-empresarial-e-criticado-no-texto-em-razao-da",
    55: "condicao-de-transitoriedade-dos-refugiados-no-brasil-conforme-abordada-no-texto-e-provocada-pela",
    56: "no-contexto-seculo-xix-relacao-das-mulheres-com-o-campo-cientifico-descrita-no-texto-e-repre",
    57: "o-texto-indica-que-no-capitalismo-satisfacao-dos-desejos-pessoais-e-influenciada-por",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
novo("piketty", "O Capital no século XXI (livro de Thomas Piketty)", "https://pt.wikipedia.org/wiki/O_Capital_no_s%C3%A9culo_XXI", "wikipedia")
novo("mito_merito", "Mito da meritocracia", "https://pt.wikipedia.org/wiki/Mito_da_meritocracia", "wikipedia")
novo("tombamento", "Tombamento (instrumento de proteção do patrimônio)", "https://pt.wikipedia.org/wiki/Tombamento", "wikipedia")
novo("iphan", "Instituto do Patrimônio Histórico e Artístico Nacional (Iphan)", "https://pt.wikipedia.org/wiki/Instituto_do_Patrim%C3%B4nio_Hist%C3%B3rico_e_Art%C3%ADstico_Nacional", "wikipedia")
novo("dit", "Divisão internacional do trabalho", "https://pt.wikipedia.org/wiki/Divis%C3%A3o_internacional_do_trabalho", "wikipedia")
novo("comercio_residuos", "Comércio global de resíduos (inclui o lixo eletrônico)", "https://pt.wikipedia.org/wiki/Com%C3%A9rcio_global_de_res%C3%ADduos", "wikipedia")
novo("residuo_eletronico", "Resíduo eletrônico", "https://pt.wikipedia.org/wiki/Res%C3%ADduo_eletr%C3%B4nico", "wikipedia")
novo("aberdeen", "Bill Aberdeen (lei britânica de 1845 contra o tráfico de escravizados)", "https://pt.wikipedia.org/wiki/Lei_Bill_Aberdeen", "wikipedia")
novo("refugiado", "Refugiado", "https://pt.wikipedia.org/wiki/Refugiado", "wikipedia")
novo("conare", "Comitê Nacional para os Refugiados (Conare)", "https://pt.wikipedia.org/wiki/Comit%C3%AA_Nacional_para_os_Refugiados", "wikipedia")
novo("marcuse_livro", "Ideologia da Sociedade Industrial (O homem unidimensional, de Herbert Marcuse)", "https://pt.wikipedia.org/wiki/Ideologia_da_Sociedade_Industrial", "wikipedia")
novo("frankfurt", "Escola de Frankfurt", "https://pt.wikipedia.org/wiki/Escola_de_Frankfurt", "wikipedia")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + tuple(extra) + (OBJ, PROVA_PDF)


INEP = "\n\n**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {d} (nota equivalente {n})."

F = {
    "46": mc(
        "O texto, da BBC, descreve uma cena comum: o expediente acabou, você está em casa no jantar com a família, mas começa a pensar se chegou alguma mensagem no e-mail profissional ou no grupo de WhatsApp da empresa. Com alguns toques no celular, você está de volta ao trabalho, e o jantar e a família ficam em segundo plano. O título diz que essa vontade de checar mensagens fora do expediente prejudica a saúde.\n\nA pergunta: o que essas práticas causam para o indivíduo?",
        "O celular e os aplicativos levam o trabalho para dentro de casa, depois do horário. O trabalhador continua trabalhando no tempo que seria de descanso e de família. As práticas causam a **ampliação de atividades extras**. Resposta **B**.",
        {"A": "É o contrário: o trabalho **invade** a vida privada (o jantar em família).",
         "C": "O texto não fala de burocracia, e sim de mensagens e grupos de trabalho.",
         "D": "O lazer diminui; não se diversifica.",
         "E": "O texto não diz que a pessoa deixa de fazer tarefas de casa; diz que ela se afasta da família."},
        "Pense no que a pessoa está fazendo **depois do expediente**: trabalhando. Isso é trabalho a mais.",
        [rec("desc46", "correta", "Descomplica")],
        [cl(SOC, SOCC, "Trabalho e sociedade", "Conexão permanente e trabalho fora do expediente"),
         cl(SOC, PROD, GLOB, "Tecnologias de comunicação e a invasão do tempo livre")],
        "**Objetivo:** reconhecer efeitos das novas tecnologias nas relações de trabalho.\n\n**O que facilita:** a situação é familiar para quase todos.\n\n**O que dificulta:** quase nada; é preciso só ligar \"checar mensagens após o expediente\" a \"atividade extra\"." + INEP.format(h="H16", d="fácil", n=568),
        "Peça que a turma pergunte a adultos da família quantas vezes por semana recebem mensagens de trabalho fora do horário. Depois discutam o \"direito à desconexão\".",
        "Países como França e Portugal criaram regras sobre o direito à desconexão; no Brasil, o tema aparece em projetos de lei e em decisões da Justiça do Trabalho.",
        recp("obj"),
        fontes(46)),
    "47": mc(
        "Thomas Piketty, em *O capital no século XXI*, explica: quando a taxa de remuneração do capital é muito maior que o crescimento da economia, a **riqueza herdada** cresce mais rápido do que a renda e a produção. Basta aos herdeiros poupar um pouco para que seu capital cresça mais que a economia. Assim, é quase inevitável que a riqueza herdada **supere a riqueza construída numa vida de trabalho**, e que o capital fique muito concentrado.\n\nA pergunta: considerando os princípios que legitimam as democracias liberais, o que essa lógica enfraquece?",
        "As democracias liberais justificam as diferenças de riqueza dizendo que elas vêm do **esforço e do talento** de cada um (o mérito). Se a herança rende mais do que uma vida de trabalho, quem nasce rico fica mais rico sem esforço, e esse argumento perde força. A lógica enfraquece a **ideologia do mérito**. Resposta **A**.",
        {"B": "A lógica descrita **fortalece** o peso do nascimento (a herança), não o enfraquece.",
         "C": "O texto não fala de leis nem de sua eficácia.",
         "D": "O ganho de quem tem capital, inclusive financeiras, aumenta; não diminui.",
         "E": "A eficiência dos mercados não é o princípio que legitima a democracia liberal discutido aqui; o texto fala de herança × trabalho."},
        "Compare as duas fontes de riqueza do texto: **herança** e **trabalho**. Se a primeira vence, o que acontece com a ideia de que \"quem se esforça, enriquece\"?",
        [rec("piketty", "enunciado"), rec("mito_merito", "correta"), rec("desc47", "B", "Descomplica")],
        [cl(SOC, SOCC, "Desigualdade e estratificação social", "Herança, concentração de capital e meritocracia (Piketty)"),
         cl(FIL, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Princípio do mérito nas democracias liberais")],
        "**Objetivo:** relacionar uma tese econômica a um princípio político.\n\n**O que facilita:** o contraste herança × trabalho no fim do texto.\n\n**O que dificulta:** a pergunta exige saber que o mérito é um dos princípios que justificam a desigualdade nas democracias liberais; o texto não diz isso." + INEP.format(h="H18", d="mediana", n=652),
        "Faça uma simulação: dois alunos começam com valores diferentes (um herdado, outro de salário) e aplicam taxas de crescimento diferentes. Depois de 30 \"anos\", comparem.",
        "Propostas de taxação de grandes fortunas e de heranças voltaram ao debate no G20 em 2024, presidido pelo Brasil.",
        recp("piketty", "mito_merito", "obj"),
        fontes(47)),
    "48": mc(
        "O texto, da Embrapa, apresenta o Programa de Melhoramento \"Uvas do Brasil\", que há 40 anos usa métodos clássicos (seleção massal, seleção clonal, hibridação) para atender produtores diferentes: uva de mesa para exportação no **semiárido nordestino**, uvas para suco em **regiões tropicais** e vinho artesanal de pequenos produtores da **Serra Gaúcha**.\n\nA pergunta: para melhorar a produção nessas regiões, as técnicas buscaram adaptar o cultivo a quê?",
        "Semiárido, trópico úmido e serra de clima frio têm clima, solo e relevo muito diferentes. O melhoramento genético cria variedades de uva que se adaptam a cada um desses lugares. As técnicas adaptam o cultivo aos **elementos ambientais singulares**. Resposta **D**.",
        {"A": "A uva não é espécie nativa do Brasil, e o texto não fala de espécies ameaçadas.",
         "B": "O texto não fala de cadeias econômicas autônomas; os produtores atendem mercados diversos.",
         "C": "O programa atende de grandes exportadores a pequenos produtores familiares; não se trata de estrutura fundiária.",
         "E": "Parte da produção do semiárido é para **exportação**; o foco não é o mercado interno."},
        "Quando o texto lista **regiões com climas diferentes**, pense em adaptação ao meio natural.",
        [rec("desc48", "correta", "Descomplica")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Melhoramento genético da uva para diferentes ambientes"),
         cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Viticultura no semiárido, no trópico e na Serra Gaúcha")],
        "**Objetivo:** relacionar técnicas agrícolas às condições naturais das regiões.\n\n**O que facilita:** a lista de regiões muito diferentes.\n\n**O que dificulta:** o vocabulário técnico (seleção massal, clonal, hibridação) pode intimidar." + INEP.format(h="H29", d="difícil", n=683),
        "Mostre no mapa o Vale do São Francisco (Petrolina e Juazeiro) e a Serra Gaúcha e peça que a turma compare clima, temperatura e chuva.",
        "O Vale do São Francisco se tornou polo de uvas de mesa e de vinhos tropicais, com mais de uma safra por ano graças à irrigação.",
        recp("obj"),
        fontes(48)),
    "49": mc(
        "O Texto I, a **Carta de Veneza** (1964), diz que as obras monumentais de cada povo são testemunho vivo de suas tradições; a humanidade é responsável por **preservá-las** e transmiti-las na plenitude de sua autenticidade. O Texto II (1977) diz que os sistemas de proteção estão cada vez menos eficientes diante da urbanização; a lei considera o monumento separado da realidade econômica, e o **tombamento**, ao tornar o bem imutável, reduz seu valor de venda e leva ao abandono e à destruição.\n\nA pergunta: os textos se distanciam ao apresentar pontos de vista diferentes sobre o quê?",
        "O Texto I defende a preservação dos monumentos como dever; o Texto II critica o instrumento usado para isso (o tombamento), que pode levar ao abandono. Os dois falam das **políticas de conservação de bens culturais**, com visões diferentes. Resposta **C**.",
        {"A": "Nenhum dos textos fala de comércio de imagens sacras.",
         "B": "Não se discute substituição de materiais.",
         "D": "Ninguém defende a privatização; o Texto II fala de valor de venda, mas não propõe privatizar.",
         "E": "Os textos falam de monumentos e edifícios, não de peças de museu."},
        "Ache o **tema comum** aos dois textos (preservação de monumentos) e depois veja a diferença: um defende, o outro critica o método.",
        [rec("tombamento", "enunciado"), rec("iphan", "analise"), rec("desc49", "correta", "Descomplica")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Preservação do patrimônio: Carta de Veneza e críticas ao tombamento"),
         cl(GEO, ORG, "Vida urbana", "Urbanização e abandono de imóveis tombados")],
        "**Objetivo:** comparar pontos de vista sobre a preservação do patrimônio.\n\n**O que facilita:** as alternativas erradas trazem temas que não aparecem nos textos.\n\n**O que dificulta:** o Texto II é técnico (valor venal, tombamento)." + INEP.format(h="H14", d="fácil", n=545),
        "Peça que a turma localize um imóvel tombado na cidade e verifique seu estado de conservação. O que o Texto II diria dele?",
        "O incêndio do Museu Nacional, em 2018, reacendeu o debate sobre o financiamento da preservação do patrimônio no Brasil.",
        recp("tombamento", "iphan", "obj"),
        fontes(49)),
    "50": mc(
        "O Texto I (ONU) informa que, em 2016, o mundo gerou 44,7 milhões de toneladas de lixo eletrônico, com previsão de 52,2 milhões em 2021. O Texto II (DW) conta que há quem **exporte lixo eletrônico para Gana**, porque reciclar nos países ricos é mais caro; o lixo é vendido como material usado, e jovens desmontam os aparelhos e queimam fios para tirar cobre, poluindo o ar e se intoxicando.\n\nA pergunta: as práticas descritas refletem um padrão de relações derivado do quê?",
        "Os países ricos consomem e produzem o lixo; um país pobre recebe o resíduo e faz o trabalho mais perigoso e mal pago. É a divisão desigual de papéis entre países na economia mundial: a **divisão internacional do trabalho**. Resposta **B**.",
        {"A": "Os jovens de Gana trabalham sem proteção e se intoxicam; não há exercício pleno de cidadania.",
         "C": "O toyotismo é um modelo de produção industrial (estoque mínimo, trabalhador flexível); não explica a exportação de lixo.",
         "D": "A prática é o oposto de sustentável: polui e adoece.",
         "E": "Não há protecionismo; o lixo entra em Gana sem barreiras, disfarçado de material usado."},
        "Quando um texto mostra países ricos e pobres fazendo **papéis diferentes** na mesma cadeia (um consome, outro recebe o resíduo), pense em divisão internacional do trabalho.",
        [rec("dit", "correta"), rec("comercio_residuos", "enunciado"), rec("desc50", "C", "Descomplica")],
        [cl(GEO, PROD, GLOB, "Exportação de lixo eletrônico e divisão internacional do trabalho"),
         cl(GEO, NAT, "As questões ambientais contemporâneas", "Lixo eletrônico e contaminação em Gana")],
        "**Objetivo:** reconhecer a lógica da divisão internacional do trabalho num problema ambiental.\n\n**O que facilita:** o contraste países industrializados × Gana.\n\n**O que dificulta:** o enunciado fala em \"discussões ambientais\", o que pode puxar para D; é preciso perceber que a pergunta quer a **relação entre países**." + INEP.format(h="H28", d="difícil", n=690),
        "Peça que cada aluno descubra onde foi fabricado o próprio celular e para onde vai quando for descartado. Depois montem um mapa da \"vida\" do aparelho.",
        "A Convenção de Basileia regula o envio de resíduos perigosos entre países; a ONU estima que menos de um quarto do lixo eletrônico do mundo é reciclado de forma adequada.",
        recp("dit", "comercio_residuos", "residuo_eletronico", "obj"),
        fontes(50)),
    "51": mc(
        "O texto, do Relatório Mundial da ONU sobre recursos hídricos (Unesco, 2015), diz que preços justos e autorizações de uso da água devem garantir que a retirada de água e o retorno de efluentes sejam eficientes e sustentáveis, adaptáveis às necessidades **da indústria e da irrigação em larga escala** e também **da agricultura em pequena escala e de subsistência**.\n\nA pergunta: no debate sobre segurança hídrica, a proposta se pauta em quê?",
        "A proposta quer que todos os usuários, dos grandes aos pequenos, tenham acesso à água com preços justos. Isso é **distribuição equitativa do abastecimento**. Resposta **A**.",
        {"B": "O texto não fala de abastecimento urbano nem de monitoramento.",
         "C": "Não há proposta de racionamento.",
         "D": "O texto trata de água, não de recuperação de solos.",
         "E": "Não se fala de produtos recicláveis."},
        "Palavras como \"preços justos\" e a lista de usuários grandes **e** pequenos indicam equidade.",
        [rec("desc51", "correta", "Descomplica")],
        [cl(GEO, NAT, "Origem e evolução do conceito de sustentabilidade", "Segurança hídrica e uso equitativo da água"),
         cl(GEO, NAT, "As questões ambientais contemporâneas", "Gestão da água entre indústria, irrigação e agricultura familiar")],
        "**Objetivo:** identificar o princípio de uma proposta de gestão da água.\n\n**O que facilita:** as alternativas erradas trazem temas ausentes do texto.\n\n**O que dificulta:** o vocabulário (efluentes, autorizações de uso)." + INEP.format(h="H29", d="fácil", n=590),
        "Apresente a outorga de uso da água no Brasil (autorização para captar água de rios) e peça que a turma discuta quem deveria ter prioridade numa seca.",
        "O Marco Legal do Saneamento (2020) e as crises hídricas recentes recolocaram em debate o acesso à água e a cobrança pelo uso.",
        recp("obj"),
        fontes(51)),
    "52": mc(
        "O texto de Leslie Bethell conta que, em 1854-1855, o governo brasileiro e os livre-cambistas ingleses pressionaram pela revogação da **Lei Aberdeen**. Mas o governo britânico temia que, sem um tratado anglo-brasileiro que a substituísse, nada impediria os brasileiros de \"um dia voltarem aos seus velhos hábitos\".\n\nA pergunta: as tensões diplomáticas indicam o interesse britânico em quê?",
        "A Lei Aberdeen (1845) permitia à Marinha britânica apreender navios que traficavam escravizados. Os \"velhos hábitos\" são o **tráfico negreiro**. A Inglaterra queria garantir que ele não voltasse: o interesse era **manter a proibição comercial** (do tráfico). Resposta **D**.",
        {"A": "A Lei Aberdeen era unilateral e vista no Brasil como violação da soberania; não havia jurisdição conciliadora.",
         "B": "A Inglaterra não queria dividir negócios marítimos com o Brasil; queria impedir o tráfico.",
         "C": "Políticas higienistas são do fim do século XIX e início do XX e não têm relação com o tema.",
         "E": "Não há negócio familiar em jogo."},
        "\"Voltar aos velhos hábitos\", num texto sobre a Lei Aberdeen, significa voltar a traficar escravizados.",
        [rec("aberdeen", "enunciado"), rec("desc52", "correta", "Descomplica")],
        [cl(HIS, HISC, "Brasil Império", "Lei Aberdeen e a pressão britânica contra o tráfico negreiro"),
         cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Fim do tráfico: Aberdeen (1845) e Eusébio de Queirós (1850)")],
        "**Objetivo:** interpretar tensões diplomáticas sobre o tráfico de escravizados.\n\n**O que facilita:** a expressão \"velhos hábitos\".\n\n**O que dificulta:** é preciso saber o que foi a Lei Aberdeen; o texto não explica." + INEP.format(h="H7", d="mediana", n=656),
        "Monte com a turma uma linha do tempo: Lei Feijó (1831), Bill Aberdeen (1845), Lei Eusébio de Queirós (1850), Lei Áurea (1888). Discuta por que o tráfico demorou tanto a acabar.",
        "Pesquisas recentes sobre o Cais do Valongo (patrimônio mundial da Unesco desde 2017) e os navios negreiros ajudam a dimensionar o tráfico atlântico para o Brasil.",
        recp("aberdeen", "obj"),
        fontes(52)),
    "53": mc(
        "O texto apresenta Zé de Sila, contador de histórias de Cabaceiras (PB), parecido com o Chicó do *Auto da Compadecida*. Ele defende que **a oração da avó fazia a chuva durar mais**: quando criança, ajudava a avó a colocar **pratos emborcados no terreiro** para diminuir o vento, e ela rezava para a chuva continuar.\n\nA pergunta: ao destacar expressões e vivências populares, que aspectos da diversidade regional o texto mobiliza?",
        "A oração e o costume dos pratos virados são crenças e rituais populares do sertão para lidar com a chuva. São **práticas místicas associadas ao patrimônio cultural** da região. Resposta **B**.",
        {"A": "\"Encantador de viúvas\" é um apelido; o texto não fala de casamento.",
         "C": "O *Auto da Compadecida* é só uma comparação; não há teatro nem imaginário político no relato.",
         "D": "O texto não trata de filmes, e a chuva aparece como algo desejado, não como intempérie.",
         "E": "O relato é oral e popular, não literário, e não fala de catástrofes."},
        "Ache o que o personagem **faz** e **acredita**: rezar e virar pratos para a chuva durar. Isso é crença popular.",
        [rec("desc53", "correta", "Descomplica")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Crenças e rituais populares do sertão paraibano"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Saberes populares e religiosidade no Cariri")],
        "**Objetivo:** reconhecer manifestações culturais populares como patrimônio.\n\n**O que facilita:** a descrição da oração e dos pratos.\n\n**O que dificulta:** a menção ao *Auto da Compadecida* pode puxar para C ou D." + INEP.format(h="H5", d="fácil", n=576),
        "Peça que os alunos recolham com a família uma crença ou simpatia ligada ao tempo (chuva, sol, colheita). Monte um mural de \"patrimônio imaterial da turma\".",
        "Cabaceiras, conhecida como \"Roliúde Nordestina\", serviu de cenário para filmes como *O Auto da Compadecida* e sua continuação, lançada em 2024.",
        recp("obj"),
        fontes(53)),
    "54": mc(
        "O texto de Vânia Herédia diz que o uso de novas tecnologias nas empresas não é só técnico: traz uma nova forma de controle do capital, do processo produtivo e da qualificação da mão de obra. Entre os efeitos, aparecem com frequência a **terceirização, a precarização e a flexibilização**, típicas do modelo flexível que substituiu o taylorismo-fordismo.\n\nA pergunta: por que o uso de novas tecnologias ligado ao controle empresarial é criticado?",
        "Terceirizar, precarizar e flexibilizar significam empregos menos estáveis, com menos direitos e salários mais baixos. A crítica é à **fragilização das relações de trabalho**. Resposta **C**.",
        {"A": "Operacionalizar tarefas é neutro; não é o motivo da crítica.",
         "B": "O texto fala de trabalhadores das empresas, não de profissionais liberais.",
         "D": "Não há menção a cargos executivos.",
         "E": "A ciência não é criticada; o problema é o uso empresarial da tecnologia para controlar o trabalho."},
        "As três palavras finais do texto (terceirização, precarização, flexibilização) apontam a crítica.",
        [rec("desc54", "correta", "Descomplica")],
        [cl(SOC, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Reestruturação produtiva e precarização do trabalho"),
         cl(SOC, SOCC, "Trabalho e sociedade", "Do fordismo ao modelo flexível")],
        "**Objetivo:** reconhecer a crítica à reestruturação produtiva.\n\n**O que facilita:** as palavras \"precarização\" e \"terceirização\".\n\n**O que dificulta:** o texto é acadêmico e abstrato." + INEP.format(h="H16", d="mediana", n=623),
        "Compare um emprego com carteira assinada e um trabalho por aplicativo: quem paga as ferramentas, o seguro, as férias? Relacione com o texto.",
        "A regulação do trabalho por aplicativos (motoristas e entregadores) está em discussão no Congresso e no STF desde 2024.",
        recp("obj"),
        fontes(54)),
    "55": mc(
        "O texto de Julia Bertino Moreira diz que a condição de refugiado traz as ideias de **transitoriedade e provisoriedade**. O refugiado fica entre o país de origem e o de destino, em posição marginal: em termos **identitários**, porque não pertence plenamente à nova comunidade e mantém laços com a de origem; e em termos **jurídicos**, porque deixa de exercer a cidadania no país de origem e passa a ter só o status de refugiado no país que o recebe.\n\nA pergunta: a condição de transitoriedade é provocada pela associação entre o quê?",
        "O texto dá duas causas: a identitária (não pertencer a nenhum dos dois lugares) e a jurídica (perder a cidadania de origem e ter um status provisório). Isso é **desenraizamento cultural e insegurança legal**. Resposta **E**.",
        {"A": "Não se fala de ascensão social; e a burocracia não é citada.",
         "B": "O texto não fala de miscigenação nem de fronteiras físicas.",
         "C": "Não há menção a qualificação profissional nem à polícia.",
         "D": "A questão econômica não aparece no texto."},
        "O texto anuncia duas dimensões: \"em termos identitários\" e \"em termos jurídicos\". Procure a alternativa que traz as duas.",
        [rec("refugiado", "enunciado"), rec("conare", "analise"), rec("desc55", "correta", "Descomplica")],
        [cl(SOC, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Refugiados no Brasil: identidade e status jurídico"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Pertencimento e marginalidade do refugiado")],
        "**Objetivo:** identificar as causas da condição transitória do refugiado segundo o texto.\n\n**O que facilita:** o texto organiza as duas dimensões com \"tanto em termos... quanto em termos\".\n\n**O que dificulta:** o vocabulário acadêmico (introjetados, comunidade receptora)." + INEP.format(h="H8", d="mediana", n=629),
        "Apresente o Conare e a Lei 9.474/1997. Peça que a turma liste o que muda na vida de alguém que perde a cidadania de origem.",
        "O Brasil recebeu, nos últimos anos, grande número de pedidos de refúgio de venezuelanos, além de afegãos e ucranianos com vistos humanitários.",
        recp("refugiado", "conare", "obj"),
        fontes(55)),
    "56": mc(
        "O texto diz que mulheres naturalistas raramente participaram das expedições a terras exóticas. No século XIX, mulheres como Lady Charlotte Canning até coletavam plantas, mas **quase sempre como esposas coloniais**, indo aonde os maridos as levavam, e **não em busca de projetos científicos próprios**.\n\nA pergunta: a relação das mulheres com a ciência descrita no texto é representativa de quê?",
        "As mulheres só chegavam à ciência como acompanhantes dos maridos, em posição subordinada. A ciência reproduzia a hierarquia da sociedade (homens à frente, mulheres atrás). É a **incorporação das estratificações sociais** no campo científico. Resposta **D**.",
        {"A": "O texto mostra **desigualdade**: elas não tinham projetos próprios.",
         "B": "As expedições não eram espaços de lazer, e o texto não fala de transformação deles.",
         "C": "O pensamento patriarcal não foi superado; ele aparece no papel de \"esposa\" das naturalistas.",
         "E": "As atividades domésticas não foram substituídas; elas viajavam como esposas."},
        "Quando o texto mostra um grupo em posição **secundária** dentro de uma instituição (ciência, política, trabalho), pense em reprodução de hierarquias sociais.",
        [rec("desc56", "correta", "Descomplica")],
        [cl(SOC, SOCC, "Gênero e sexualidade", "Mulheres e ciência no século XIX"),
         cl(SOC, SOCC, "Ciência, tecnologia e sociedade", "Hierarquias de gênero no campo científico")],
        "**Objetivo:** relacionar a posição das mulheres na ciência à estrutura social.\n\n**O que facilita:** a expressão \"no papel de esposas coloniais\".\n\n**O que dificulta:** a palavra \"estratificações\" é abstrata; A e C são o oposto do texto, o que ajuda a eliminá-las." + INEP.format(h="H27", d="difícil", n=678),
        "Peça que a turma pesquise uma cientista brasileira (como Bertha Lutz, que também era bióloga) e compare sua trajetória com a descrita no texto.",
        "Dados de agências de fomento mostram que as mulheres ainda são minoria nos cargos mais altos da carreira científica no Brasil, apesar de serem maioria entre os estudantes de pós-graduação.",
        recp("obj"),
        fontes(56)),
    "57": mc(
        "Herbert Marcuse, em *A ideologia da sociedade industrial: o homem unidimensional*, escreve que, nas sociedades mais desenvolvidas, as necessidades sociais são \"transplantadas\" para as individuais de forma tão eficaz que a diferença entre elas parece só teórica. \"As criaturas **se reconhecem em suas mercadorias**; encontram sua **alma** em seu automóvel, casa em patamares, utensílios de cozinha.\"\n\nA pergunta: segundo o texto, no capitalismo, a satisfação dos desejos pessoais é influenciada por quê?",
        "As pessoas passam a ver a si mesmas nos objetos que compram (\"encontram sua alma em seu automóvel\"). O desejo de consumir parece individual, mas foi produzido pela sociedade e se instala na subjetividade. São **mecanismos subjetivos de identificação**. Resposta **D**.",
        {"A": "O texto não fala do Estado nem de propaganda oficial.",
         "B": "O consumo está no centro, mas Marcuse não fala de incentivos \"controlados\"; fala de como as pessoas se **identificam** com as mercadorias.",
         "C": "Não há prescrições coletivas explícitas; o efeito é justamente que a necessidade social parece individual.",
         "E": "O texto não trata de narcisismo nem de repressão."},
        "\"Se reconhecem\", \"encontram sua alma\": o texto fala de **identificação** entre pessoa e objeto.",
        [rec("marcuse_livro", "enunciado"), rec("frankfurt", "analise"), rec("desc57", "correta", "Descomplica")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Marcuse e a identificação com as mercadorias"),
         cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Escola de Frankfurt e sociedade de consumo")],
        "**Objetivo:** interpretar a crítica de Marcuse à sociedade de consumo.\n\n**O que facilita:** a frase \"se reconhecem em suas mercadorias\".\n\n**O que dificulta:** B parece uma boa resposta sobre consumo; é preciso perceber que o texto trata do mecanismo psicológico, não de incentivos." + INEP.format(h="H21", d="mediana", n=663),
        "Peça que os alunos analisem três anúncios e identifiquem o que eles prometem além do produto (status, felicidade, identidade).",
        "Influenciadores digitais e o \"consumo de identidade\" (marcas que vendem estilo de vida) são exemplos atuais da tese de Marcuse.",
        recp("marcuse_livro", "frankfurt", "obj"),
        fontes(57)),
}

salvar(PROVA, F)

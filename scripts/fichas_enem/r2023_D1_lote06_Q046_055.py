#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 46 a 55."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_reaplicacao_D1_CD1"
FIL, GEO, HIS, SOC = "Filosofia", "Geografia", "História", "Sociologia"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
AMB = "As questões ambientais contemporâneas"
HN = "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo"
AGR = "Produção e transformação dos espaços agrários"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2023-ppl/dia-1-questao-{n}"
NG = "https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-0{n}"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2023_PV_reaplicacao_PPL_D1_CD1.pdf"

for n in range(46, 56):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2023 PPL)", MEM.format(n=n), "comentario")
for n in (48, 50, 54):
    novo(f"ng{n}", f"Questão {n} do ENEM 2023 PPL, com resolução (No Gabarito)", NG.format(n=n), "comentario")
novo("aristoteles", "Aristóteles", "https://pt.wikipedia.org/wiki/Arist%C3%B3teles", "wikipedia")
novo("polis", "Pólis (inclui a cidade como comunidade para viver bem, em Aristóteles)", "https://pt.wikipedia.org/wiki/P%C3%B3lis", "wikipedia")
novo("formas_gov", "Teoria das formas de governo", "https://pt.wikipedia.org/wiki/Teoria_das_formas_de_governo", "wikipedia")
novo("desmat_br", "Desmatamento no Brasil", "https://pt.wikipedia.org/wiki/Desmatamento_no_Brasil", "wikipedia")
novo("bioma_amazonia", "Bioma Amazônia", "https://pt.wikipedia.org/wiki/Bioma_Amaz%C3%B4nia", "wikipedia")
novo("soja_br", "Produção de soja no Brasil (inclui o Matopiba)", "https://pt.wikipedia.org/wiki/Produ%C3%A7%C3%A3o_de_soja_no_Brasil", "wikipedia")
novo("chaco_py", "Chaco (Paraguai)", "https://pt.wikipedia.org/wiki/Chaco_(Paraguai)", "wikipedia")
novo("noticia_falsa", "Notícia falsa", "https://pt.wikipedia.org/wiki/Not%C3%ADcia_falsa", "wikipedia")
novo("pl2630", "Projeto de Lei 2630/2020 (PL das Fake News)", "https://pt.wikipedia.org/wiki/Projeto_de_Lei_2630/2020", "wikipedia")
novo("verdade_ilusoria", "Efeito de verdade ilusória", "https://pt.wikipedia.org/wiki/Efeito_de_verdade_ilus%C3%B3ria", "wikipedia")
novo("movimento_operario", "Movimento operário", "https://pt.wikipedia.org/wiki/Movimento_oper%C3%A1rio", "wikipedia")
novo("sindicato", "Sindicato", "https://pt.wikipedia.org/wiki/Sindicato", "wikipedia")
novo("rev_industrial", "Revolução Industrial", "https://pt.wikipedia.org/wiki/Revolu%C3%A7%C3%A3o_Industrial", "wikipedia")
novo("cop26", "Conferência das Nações Unidas sobre as Mudanças Climáticas de 2021 (COP26)", "https://pt.wikipedia.org/wiki/Confer%C3%AAncia_das_Na%C3%A7%C3%B5es_Unidas_sobre_as_Mudan%C3%A7as_Clim%C3%A1ticas_de_2021", "wikipedia")
novo("mitigacao", "Mitigação das mudanças climáticas", "https://pt.wikipedia.org/wiki/Mitiga%C3%A7%C3%A3o_das_mudan%C3%A7as_clim%C3%A1ticas", "wikipedia")
novo("greve1917", "Greve geral de 1917", "https://pt.wikipedia.org/wiki/Greve_geral_de_1917", "wikipedia")
novo("crespi", "Cotonifício Rodolfo Crespi", "https://pt.wikipedia.org/wiki/Cotonif%C3%ADcio_Crespi", "wikipedia")
novo("lins_rego", "José Lins do Rego", "https://pt.wikipedia.org/wiki/Jos%C3%A9_Lins_do_R%C3%AAgo", "wikipedia")
novo("menino_engenho", "Menino de Engenho", "https://pt.wikipedia.org/w/index.php?title=Menino_de_Engenho", "wikipedia")

F = {
    "46": mc(
        "Texto de Aristóteles (*A política*). O Estado surge porque **o ser humano é naturalmente social, político**. Primeiro, ele atende às necessidades materiais (defesa, segurança, conservação). **\"Mas o seu fim essencial é espiritual, isto é, deve promover a virtude e, consequentemente, a felicidade\"** dos cidadãos.\n\nA pergunta: segundo o autor, qual é a função do Estado?",
        "Para Aristóteles, o Estado não existe só para proteger: sua **finalidade principal** é ajudar os cidadãos a serem **virtuosos** e, assim, felizes. Formar pessoas virtuosas é garantir uma **vida ética**, com formação moral dos cidadãos. Resposta **D**.",
        {"A": "\"Justiça divina\" e \"salvação eterna\" são ideias cristãs medievais, posteriores a Aristóteles.",
         "B": "A separação em três poderes é uma ideia moderna (Montesquieu), não aristotélica.",
         "C": "A propriedade privada como \"direito natural inalienável\" é uma ideia liberal moderna (Locke).",
         "E": "O direito de resistência a governos também é tema de pensadores modernos; o texto não fala disso."},
        "Em Filosofia, use a **época do autor** para eliminar alternativas: Aristóteles (Grécia antiga) não fala de salvação cristã, três poderes ou direitos naturais liberais. Procure a palavra-chave do texto: **virtude**.",
        [rec("mem46", "correta", "Memorize Vestibular"), rec("aristoteles", "enunciado"), rec("polis", "dica")],
        [cl(FIL, FILC, "Filosofia antiga", "Aristóteles: o Estado tem como fim a virtude e a felicidade"),
         cl(FIL, FILC, "Filosofia política", "O ser humano como animal político")],
        "**Objetivo:** identificar a finalidade ética do Estado em Aristóteles.\n\n**O que facilita:** o texto diz literalmente que o fim do Estado é \"promover a virtude\".\n\n**O que dificulta:** as outras alternativas trazem ideias de filosofia política de outras épocas; quem não situa os autores no tempo pode se confundir.\n\n**Dados do INEP:** habilidade H23 (analisar a importância dos valores éticos na estruturação política das sociedades); fácil (cerca de 542 pontos). Segundo dados divulgados pela Memorize, cerca de 59% acertaram.",
        "Monte uma linha do tempo com os autores ligados a cada alternativa (Aristóteles, Santo Agostinho, Locke, Montesquieu) e peça que os alunos coloquem as ideias no lugar certo. Depois, debata: o Estado deve formar cidadãos virtuosos ou só garantir segurança e direitos?",
        "O debate sobre o papel do Estado na formação dos cidadãos aparece hoje em discussões sobre educação para a cidadania e sobre o que as escolas públicas devem ensinar.",
        recp("aristoteles", "polis", "formas_gov", "mem46"),
        (MEM.format(n=46), INEP)),
    "47": mc(
        "Trecho da canção \"Saga da Amazônia\", de Vital Farias: **\"Mas o dragão continua a floresta devorar. / E quem habita essa mata, pra onde vai se mudar? / Corre índio, seringueiro, preguiça, tamanduá\"**...\n\nA pergunta: que medida do governo seria necessária para resolver o problema?",
        "O \"dragão\" que devora a floresta é o **desmatamento** (exploração predatória de madeira, abertura de pastos e garimpo). Quem sofre são os povos da floresta e os animais. A medida que enfrenta diretamente esse problema é a **fiscalização da exploração dos recursos naturais**. Resposta **E**.",
        {"A": "Terras devolutas (públicas e sem destinação) são justamente alvo frequente de grilagem e desmatamento; ampliá-las não resolve o problema.",
         "B": "O extrativismo sustentável (como o do seringueiro) é uma forma de viver da floresta sem destruí-la; proibi-lo prejudicaria os moradores citados na canção.",
         "C": "Pesquisas estrangeiras não são o \"dragão\" da canção.",
         "D": "O tráfego de barcos não é apontado como causa da destruição da floresta."},
        "Primeiro identifique **o problema** (a metáfora do dragão), depois procure a medida que age **diretamente** sobre ele.",
        [rec("mem47", "correta", "Memorize Vestibular"), rec("desmat_br", "enunciado"), rec("bioma_amazonia", "B")],
        [cl(GEO, DOM, AMB, "Desmatamento da Amazônia em letra de canção"),
         cl(GEO, DOM, HN, "Povos da floresta e extrativismo sustentável")],
        "**Objetivo:** relacionar um problema ambiental a uma política pública adequada.\n\n**O que facilita:** a metáfora do dragão é fácil de entender.\n\n**O que dificulta:** A exige saber o que são terras devolutas.\n\n**Dados do INEP:** habilidade H26 (identificar em fontes diversas o processo de ocupação dos meios físicos e as relações da vida humana com a paisagem); facílima (cerca de 484 pontos). Segundo dados divulgados pela Memorize, cerca de 70% acertaram.",
        "Ouça a canção completa e peça que os alunos listem os \"personagens\" (índio, seringueiro, madeireiro, fazendeiro) e o papel de cada um. Depois, pesquise com a turma os dados de desmatamento do INPE na região amazônica.",
        "O desmatamento da Amazônia é monitorado por satélite pelos sistemas PRODES e DETER, do INPE. Boa parte da destruição acontece em terras públicas sem destinação, alvo de grilagem.",
        recp("desmat_br", "bioma_amazonia", "mem47"),
        (MEM.format(n=47), INEP)),
    "48": mc(
        "Experimento com chimpanzés: um deles fica num quarto vendo comida trancada num armário; outro pode **liberar a comida sem poder comê-la**. Em cerca de **80% das vezes**, o segundo chimpanzé liberou o alimento **para o outro**.\n\nA pergunta: que tipo de comportamento moral humano o experimento ilustra?",
        "O chimpanzé que liberou a comida **não ganhou nada com isso**: ajudou o outro sem receber recompensa. Agir para o bem do outro, sem interesse próprio, é **altruísmo**. Resposta **B**.",
        {"A": "O hedonismo busca o prazer **pessoal**; o chimpanzé não comeu a comida.",
         "C": "Não havia retorno: o chimpanzé não recebeu nada em troca.",
         "D": "A deontologia (como em Kant) é agir por dever, seguindo uma regra moral; um chimpanzé liberando comida não cumpre uma obrigação formal.",
         "E": "Não há avaliação de mérito: a comida foi liberada sem que o outro tivesse feito algo para merecê-la."},
        "Pergunte: **quem se beneficia** da ação? Se é só o outro, e quem age não ganha nada, é altruísmo.",
        [rec("ng48", "correta", "No Gabarito"), rec("mem48", "analise", "Memorize Vestibular")],
        [cl(FIL, FILC, "Ética e moral", "Altruísmo ilustrado por experimento com chimpanzés"),
         cl(FIL, FILC, "Filosofia da ciência", "Pesquisas sobre a origem do comportamento moral")],
        "**Objetivo:** associar um comportamento a uma categoria ética.\n\n**O que facilita:** o texto usa a palavra \"caridosa\".\n\n**O que dificulta:** exige conhecer os termos das alternativas (hedonista, deontológico, retributivo).\n\n**Dados do INEP:** habilidade H23 (analisar a importância dos valores éticos na estruturação política das sociedades); fácil (cerca de 531 pontos). Segundo dados divulgados pela Memorize e pelo No Gabarito, cerca de 56% acertaram.",
        "Monte um quadro com os cinco termos das alternativas e peça que os alunos deem um exemplo do cotidiano para cada um (doar sangue, devolver um favor, cumprir uma regra mesmo sem ninguém ver...).",
        "Pesquisas com primatas e outros animais sobre cooperação e altruísmo alimentam o debate sobre se a moral é só uma construção cultural ou se tem raízes na evolução.",
        recp("ng48", "mem48"),
        (NG.format(n=48), MEM.format(n=48), INEP)),
    "49": mc(
        "Texto sobre uma missão internacional que, em 2017, investigou comunidades do sul do Piauí, na região do **Matopiba** (Maranhão, Tocantins, Piauí e Bahia). Com a expansão do **agronegócio** e a **especulação de terras**, a população sofre com **desmatamento, perda de biodiversidade e contaminação do solo, da água e do gado por agrotóxicos**.\n\nA pergunta: o que esses impactos provocam?",
        "Sem floresta, com água e solo contaminados e o gado envenenado, as comunidades perdem os recursos de que vivem e a própria saúde. Os impactos provocam a **fragilização das comunidades locais**. Resposta **C**.",
        {"A": "Cultivos irrigados podem fazer parte do agronegócio, mas não são uma consequência dos impactos descritos.",
         "B": "É o contrário: a expansão do agronegócio e a especulação de terras pressionam a agricultura familiar.",
         "D": "O texto não fala de diversificação; a expansão do agronegócio costuma trazer monoculturas, como a soja.",
         "E": "Desapropriação de áreas improdutivas é uma política de reforma agrária; não é efeito dos impactos ambientais citados."},
        "A pergunta é sobre **consequência** para as pessoas. Leia o texto procurando **quem sofre** e **o que perde**.",
        [rec("mem49", "correta", "Memorize Vestibular"), rec("soja_br", "enunciado")],
        [cl(GEO, EST, AGR, "Matopiba: expansão do agronegócio e comunidades locais"),
         cl(GEO, DOM, AMB, "Agrotóxicos e desmatamento no Cerrado")],
        "**Objetivo:** analisar criticamente os impactos socioambientais da expansão agrícola.\n\n**O que facilita:** o texto enumera os danos às comunidades.\n\n**O que dificulta:** A e D descrevem características possíveis do agronegócio e podem atrair quem não lê a pergunta com atenção.\n\n**Dados do INEP:** habilidade H27 (analisar de maneira crítica as interações da sociedade com o meio físico); fácil (cerca de 534 pontos). Segundo dados divulgados pela Memorize, cerca de 63% acertaram.",
        "Mostre num mapa a região do Matopiba e peça que os alunos pesquisem a evolução da área plantada de soja nesses estados. Depois, discutam os interesses em conflito: produtores, comunidades tradicionais, investidores.",
        "O Matopiba é apontado como a principal nova fronteira agrícola do Brasil, onde está a maior área de Cerrado ainda preservado e onde a expansão da soja tem gerado conflitos com comunidades tradicionais.",
        recp("soja_br", "mem49"),
        (MEM.format(n=49), INEP)),
    "50": mc(
        "Texto da BBC com um pesquisador alemão que estudou o **Chaco** (mata nativa na fronteira entre Argentina, Paraguai e Bolívia). Ele diz que o impacto se deve a **grandes companhias internacionais que compram áreas para desmatar**, e que **\"tudo está claramente ligado ao consumo de carne na Europa e à importação de soja\"**. A Europa protege sua agricultura, mas compra cada vez mais de regiões onde o impacto ambiental é grande.\n\nA pergunta: que combinação de elementos explica a ação da Europa na América Latina?",
        "O desmatamento abre espaço para **pasto** (gado) e lavoura de soja, e a produção é **vendida para fora**, sobretudo para a Europa. A combinação é **vegetação convertida em pastos e foco na exportação**. Resposta **B**.",
        {"A": "O texto não fala de garimpo.",
         "C": "Não há menção a máquinas ilegais nem a extrativismo; a atividade é agropecuária.",
         "D": "A pesquisa científica aparece só como fonte do texto; as terras não viraram laboratórios.",
         "E": "Trabalho ilegal e financiamento estatal não são citados."},
        "Liste os elementos do texto: **compra de terras → desmatamento → carne e soja → exportação para a Europa**. A alternativa certa reúne esses elementos.",
        [rec("ng50", "correta", "No Gabarito"), rec("mem50", "analise", "Memorize Vestibular"), rec("chaco_py", "enunciado")],
        [cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Demanda europeia por carne e soja e desmatamento no Chaco"),
         cl(GEO, EST, AGR, "Conversão de vegetação nativa em pastagens voltadas à exportação")],
        "**Objetivo:** relacionar o comércio internacional aos impactos ambientais em áreas produtoras.\n\n**O que facilita:** o pesquisador cita explicitamente carne e soja.\n\n**O que dificulta:** quase nada; os distratores trazem elementos ausentes do texto.\n\n**Dados do INEP:** habilidade H28 (relacionar o uso das tecnologias com os impactos socioambientais em diferentes contextos histórico-geográficos); fácil (cerca de 534 pontos). Segundo dados divulgados pela Memorize e pelo No Gabarito, cerca de 56% acertaram.",
        "Peça que os alunos tracem o \"caminho\" de um bife ou de um pacote de ração animal: onde a soja foi plantada, onde o gado foi criado, onde a carne foi consumida. Discuta o conceito de \"desmatamento importado\".",
        "A União Europeia aprovou em 2023 uma lei contra a importação de produtos ligados ao desmatamento (como soja, carne e café), cuja aplicação foi adiada após pressão de países produtores e de empresas.",
        recp("chaco_py", "soja_br", "mem50"),
        (NG.format(n=50), MEM.format(n=50), INEP)),
    "51": mc(
        "Texto acadêmico que trata as **fake news** como uma \"doença informacional\" que se espalhou como pandemia. Os sintomas: **\"perda da capacidade de distinguir a verdade, de lidar adequadamente com fatos e dados e de tomar decisões bem-informadas\"**. O \"portador\" fica \"alérgico a fatos\" e evita informações que contrariem suas crenças.\n\nA pergunta: qual é a consequência do fenômeno para a vida democrática?",
        "Se as pessoas não conseguem mais distinguir verdade de mentira e rejeitam fatos que contrariam suas crenças, elas passam a viver numa versão falsa dos acontecimentos. A consequência é a **distorção da realidade**, que prejudica o debate e as decisões numa democracia. Resposta **B**.",
        {"A": "A censura é uma possível **reação** de governos às fake news, não uma consequência descrita no texto.",
         "C": "Espalhar informação falsa não é manifestação de cidadania; o texto mostra que prejudica as decisões dos cidadãos.",
         "D": "Regulamentação seria uma resposta ao problema, não sua consequência.",
         "E": "É o contrário: a desinformação enfraquece a confiança nas instituições."},
        "Diferencie **consequência** (o que o fenômeno causa) de **resposta** (o que se faz contra ele). Censura e regulamentação são respostas possíveis, não efeitos.",
        [rec("mem51", "correta", "Memorize Vestibular"), rec("noticia_falsa", "enunciado"), rec("verdade_ilusoria", "analise")],
        [cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Fake news e distorção da realidade"),
         cl(SOC, SOCC, "Poder, Estado e cidadania", "Desinformação e qualidade da democracia")],
        "**Objetivo:** identificar o papel dos meios de comunicação (e da desinformação) na vida social.\n\n**O que facilita:** o texto descreve com clareza a \"perda da capacidade de distinguir a verdade\".\n\n**O que dificulta:** A e D atraem quem confunde efeito com reação ao problema.\n\n**Dados do INEP:** habilidade H21 (identificar o papel dos meios de comunicação na construção da vida social); nível \"para não zerar\" na escala divulgada (cerca de 415 pontos), o mais fácil desta prova. Segundo dados divulgados pela Memorize, cerca de 77% acertaram.",
        "Peça que os alunos tragam um boato que circulou em grupos de mensagens e verifiquem-no em agências de checagem. Depois, discutam a ideia de \"dissonância cognitiva\": por que é difícil aceitar informações que contrariam o que acreditamos?",
        "A regulação das plataformas digitais é debatida no Brasil desde o PL 2630/2020, conhecido como PL das Fake News. Também se discute o papel das redes nas eleições e na saúde pública.",
        recp("noticia_falsa", "pl2630", "verdade_ilusoria", "mem51"),
        (MEM.format(n=51), INEP)),
    "52": mc(
        "Texto de Friedrich Engels sobre a Inglaterra. Uma lei aprovada em **1824** anulou as proibições anteriores que impediam os **operários de se associar para defender seus interesses**. Assim, os trabalhadores conquistaram um direito que antes era privilégio da aristocracia e da burguesia: **a liberdade de associação**.\n\nA pergunta: o que essa conquista permitiu aos trabalhadores constituir?",
        "Associar-se \"para a defesa de seus interesses\" como trabalhadores é exatamente o que fazem os **sindicatos** (*trade unions*). Com a revogação das leis que proibiam essas associações, as **organizações sindicais** puderam se formar legalmente. Resposta **D**.",
        {"A": "Instituições culturais não são associações para defender interesses de classe no trabalho.",
         "B": "As corporações de ofício são da Idade Média e reuniam mestres e artesãos; elas declinaram com a industrialização.",
         "C": "Juntas comerciais registram empresas; não são organizações de trabalhadores.",
         "E": "Cooperativas de produção existiram, mas a liberdade de associação \"para a defesa de seus interesses\" diante dos patrões é a base dos sindicatos."},
        "\"Associar-se para defender seus interesses\" + \"operários\" + \"oposição entre proletariado e burguesia\" = **sindicato**.",
        [rec("mem52", "correta", "Memorize Vestibular"), rec("movimento_operario", "enunciado"), rec("sindicato", "B")],
        [cl(HIS, EST, "Revolução Industrial", "Liberdade de associação dos operários ingleses em 1824"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Origem legal dos sindicatos (trade unions)")],
        "**Objetivo:** relacionar uma mudança legal à organização dos trabalhadores.\n\n**O que facilita:** a expressão \"defesa de seus interesses\" aponta para o sindicato.\n\n**O que dificulta:** B (corporações de ofício) atrai quem lembra que trabalhadores se organizavam antes, mas confunde períodos.\n\n**Dados do INEP:** habilidade H22 (analisar as lutas sociais e conquistas obtidas quanto a mudanças nas legislações ou nas políticas públicas); fácil (cerca de 533 pontos). Segundo dados divulgados pela Memorize, cerca de 56% acertaram.",
        "Monte uma linha do tempo das conquistas trabalhistas: proibição das associações (leis de 1799), revogação (1824), primeiras grandes organizações nacionais, até a CLT no Brasil (1943). Discuta por que a liberdade de associação era vista como ameaça.",
        "No Brasil, a reforma trabalhista de 2017 acabou com a contribuição sindical obrigatória, o que reabriu o debate sobre o financiamento e o papel dos sindicatos.",
        recp("movimento_operario", "sindicato", "rev_industrial", "mem52"),
        (MEM.format(n=52), INEP)),
    "53": mc(
        "Notícia sobre a **COP-26** (Conferência da ONU sobre Mudanças Climáticas, na Escócia), que reuniu quase 200 países para buscar ações de **redução das emissões de gases** que aceleram o aquecimento global. O Brasil atualizou sua meta (NDC): **cortar 50% das emissões até 2030** e alcançar a **neutralidade climática até 2050**.\n\nA pergunta: considerando os objetivos da conferência, o que a indústria brasileira deverá fazer?",
        "Para reduzir emissões, a principal mudança é trocar **combustíveis fósseis** (que liberam CO₂) por **fontes renováveis** de energia (solar, eólica, biomassa, hidrelétrica). A indústria deve **priorizar fontes renováveis**. Resposta **A**.",
        {"B": "Aumentar a participação no PIB é objetivo econômico; não tem relação direta com a redução das emissões.",
         "C": "Produzir mais, sem mudar as fontes de energia, tende a **aumentar** as emissões.",
         "D": "Concentrar fábricas poluidoras não reduz a poluição total.",
         "E": "Relações trabalhistas não são tema da conferência climática."},
        "Ligue a **meta** (reduzir emissões) à **causa** das emissões (queima de combustíveis fósseis) e procure a medida que ataca essa causa.",
        [rec("mem53", "correta", "Memorize Vestibular"), rec("cop26", "enunciado"), rec("mitigacao", "dica")],
        [cl(GEO, DOM, AMB, "COP26 e metas de redução de emissões"),
         cl(GEO, GEOC, "Fontes de energia e matriz energética", "Transição para fontes renováveis na indústria")],
        "**Objetivo:** relacionar acordos climáticos a mudanças na produção.\n\n**O que facilita:** a alternativa A é a única ligada à redução de emissões.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H30 (avaliar as relações entre preservação e degradação da vida no planeta nas diferentes escalas); facílima (cerca de 489 pontos). Segundo dados divulgados pela Memorize, cerca de 76% acertaram.",
        "Compare a matriz energética brasileira com a média mundial (participação de renováveis). Depois, peça que os alunos pesquisem que fontes de energia abastecem uma indústria da região.",
        "A COP26 terminou com o Pacto Climático de Glasgow. Em 2025, o Brasil sediou a COP30, em Belém, e as metas de redução de emissões voltaram ao centro do debate nacional.",
        recp("cop26", "mitigacao", "mem53"),
        (MEM.format(n=53), INEP)),
    "54": mc(
        "Texto sobre as **greves operárias de 1917** em São Paulo. As mulheres eram quase 34% da mão de obra e, no setor têxtil, eram maioria. Na Fábrica de Fósforos Pauliceia, **os homens chegavam a receber 4 mil réis por dia**, mas **cem mulheres não recebiam mais que 1.800 réis**. Em outubro de 1917, operárias têxteis de uma fábrica de Matarazzo pararam pedindo **aumento de 20%**.\n\nA pergunta: o que a situação dessas trabalhadoras evidencia?",
        "As mulheres faziam trabalho fabril e recebiam **menos da metade** do que os homens (1.800 ÷ 4.000 = 0,45, ou seja, 45%). A diferença está ligada ao fato de serem **mulheres**. A situação evidencia a **desigualdade de gênero nas relações de trabalho**. Resposta **B**.",
        {"A": "Não há menção a horários noturnos.",
         "C": "O texto não fala de processos de seleção para emprego.",
         "D": "O texto menciona uma reivindicação, mas não compara condições de negociação entre grupos.",
         "E": "A diferença salarial não é explicada por **cargos** diferentes, e sim pelo **gênero**: o texto compara homens e mulheres na mesma fábrica."},
        "Veja **quem** está sendo comparado no texto: homens × mulheres. A desigualdade é de **gênero**, não de cargo ou horário.",
        [rec("ng54", "correta", "No Gabarito"), rec("mem54", "analise", "Memorize Vestibular"), rec("greve1917", "enunciado")],
        [cl(HIS, EST, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Greves de 1917: desigualdade salarial entre operárias e operários"),
         cl(SOC, SOCC, "Gênero e sexualidade", "Desigualdade de gênero no trabalho fabril")],
        "**Objetivo:** identificar a desigualdade de gênero no mundo do trabalho na Primeira República.\n\n**O que facilita:** os números de salário mostram a diferença.\n\n**O que dificulta:** E (\"remuneração\") usa uma palavra ligada ao tema, mas explica a diferença por cargos.\n\n**Dados do INEP:** habilidade H25 (identificar estratégias que promovam formas de inclusão social); facílima (cerca de 497 pontos). Segundo dados divulgados pela Memorize, cerca de 68% acertaram.",
        "Peça que os alunos calculem quanto uma operária precisaria trabalhar para ganhar o mesmo que um operário em uma semana. Depois, comparem com dados atuais do IBGE sobre a diferença salarial entre homens e mulheres.",
        "A Lei nº 14.611/2023 tornou obrigatória a igualdade salarial entre homens e mulheres que exercem a mesma função e exige que empresas publiquem relatórios de transparência salarial.",
        recp("greve1917", "crespi", "mem54"),
        (NG.format(n=54), MEM.format(n=54), INEP)),
    "55": mc(
        "Trecho de *Meus verdes anos*, memórias de José Lins do Rego. O **Rio Paraíba** passava perto do engenho. Antes era mais estreito e fundo, com árvores nas margens; **agora era largo** e assustava nas enchentes. **O tempo era contado pelas cheias** (\"a cheia de 1893\", \"a de 1868\"). No verão, os meninos tomavam banho nos poços, lavavam cavalos, plantavam batata-doce nas vazantes; o \"povo grande\" armava banheiros de palha para as moças.\n\nA pergunta: que mudanças o texto descreve?",
        "O texto mostra duas coisas: a **paisagem natural** que mudou (o rio estreito e fundo virou largo e perigoso) e os **hábitos culturais** ligados ao rio (contar o tempo pelas cheias, banhos, plantio nas vazantes, banheiros de palha). Resposta **C**.",
        {"A": "Não há turismo nem águas termais; os banhos são parte do cotidiano local.",
         "B": "Não há pesquisas científicas; é um relato de memória.",
         "D": "Não há referência a religiosidade nem a roteiros gastronômicos.",
         "E": "Os saberes descritos são populares (plantar nas vazantes), não acadêmicos."},
        "Separe o que é **natureza** (rio, margens, cheias) e o que é **cultura** (banhos, plantio, contagem do tempo). A alternativa certa junta as duas coisas.",
        [rec("mem55", "correta", "Memorize Vestibular"), rec("lins_rego", "enunciado")],
        [cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Paisagem do Rio Paraíba e hábitos culturais nas memórias de José Lins do Rego"),
         cl(GEO, DOM, HN, "Uso das vazantes e convivência com as cheias")],
        "**Objetivo:** reconhecer a relação entre recursos naturais e modos de vida.\n\n**O que facilita:** os distratores trazem elementos claramente ausentes do texto.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H29 (reconhecer a função dos recursos naturais na produção do espaço geográfico); facílima (cerca de 494 pontos). Segundo dados divulgados pela Memorize, cerca de 68% acertaram.",
        "Peça que os alunos entrevistem pessoas mais velhas sobre um rio, praça ou rua da cidade: como era antes, o que se fazia ali, o que mudou. Depois, comparem com o relato de José Lins do Rego.",
        "O Rio Paraíba (na Paraíba) passou a receber águas da transposição do Rio São Francisco pelo Eixo Leste, o que mudou de novo a relação das comunidades com o rio.",
        recp("lins_rego", "menino_engenho", "mem55"),
        (MEM.format(n=55), INEP)),
}

salvar(PROVA, F)

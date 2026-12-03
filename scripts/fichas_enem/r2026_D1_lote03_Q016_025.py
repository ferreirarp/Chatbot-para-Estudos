#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D1_CD1"
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
PRA = "Produção e recepção de textos artísticos"
OT = "https://www.otempo.com.br/enem/2026/questao-{n}-dia-1"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2026/primeiro-dia/{s}/"
ASS = "https://plataformaassaad.com.br/?p={p}"
TM = "https://www.todamateria.com.br/linguagens-enem-2026-as-questoes-resolvidas-comentadas/"

novo("tm_lc", "ENEM 2026: questões de Linguagens resolvidas e comentadas (Toda Matéria)", TM, "comentario")
SLUG = {
    16: "ao-relacionar-informacoes-e-dados-sobre-a-lei-rouanet-esse-infografico-objetiva",
    24: "os-elementos-apresentados-na-obra-diluvio-de-renina-katz-expressam-oa",
    25: "nesse-fragmento-o-relato-da-narradora-revela-uma-singularidade-decorrente-doa",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in (17, 18, 19, 20, 21, 22, 23, 25):
    novo(f"ot{n}", f"Questão {n}: enunciado e resolução (O Tempo)", OT.format(n=n), "comentario")
for n, p in ((16, 85519), (24, 85527), (25, 85528)):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (Plataforma Assaad)", ASS.format(p=p), "comentario")
novo("cm_rouanet", "ENEM 2026 tem questões sobre Lei Rouanet, MST, terras raras e voto feminino (Correio da Manhã)",
     "https://www.correiodamanha.com.br/nacional/brasil/2026/11/333350-enem-2026-tem-questoes-sobre-lei-rouanet-mst-terras-raras-e-importancia-do-voto-feminino.html", "artigo")

F = {
    "16": mc(
        "O infográfico, do site do Ministério da Cultura, reúne números da **Lei Rouanet**: desde 1992, mais de R$ 28,5 bilhões investidos em cerca de 75 mil projetos; orçamento de R$ 3 bilhões em 2024; mais de 4.500 projetos patrocinados por ano, por cerca de 4.600 empresas e 11 mil pessoas. Depois cita uma pesquisa da FGV (2018): a cada R$ 1 investido, **R$ 1,59 retornou para a sociedade**. E termina com o impacto econômico total: **R$ 49,8 bilhões**.\n\nA pergunta: qual é o objetivo do infográfico ao relacionar esses dados?",
        "Todos os números vão numa mesma direção: mostrar que a lei movimenta muito dinheiro, alcança muitos projetos e **dá retorno** à economia. O infográfico termina no dado mais forte (o impacto total). Ou seja, ele quer **evidenciar a amplitude dos efeitos positivos das ações de incentivo à cultura**. Resposta **E**.\n\n*Atenção:* no banco de questões, o texto das alternativas C, D e E aparece deslocado. Na prova, a E é \"evidenciar a amplitude dos efeitos positivos de ações de incentivo à cultura\".",
        {"A": "O infográfico não pede dinheiro a ninguém. Ele mostra resultados.",
         "B": "Fomentar a cultura é o papel da **lei**, não do infográfico. A pergunta é sobre o que o texto faz.",
         "C": "Na prova, C fala em ampliar o acesso à cultura por meio de dispositivos legais. O infográfico não trata de acesso do público nem de regras.",
         "D": "Na prova, D fala em regulamentar o financiamento por edital. Um infográfico informativo não regulamenta nada; quem faz isso são normas legais."},
        "Separe o objetivo **do texto** do objetivo **do assunto do texto**. A lei fomenta a cultura; o infográfico **mostra** os resultados da lei.",
        [rec("ass16", "correta", "Plataforma Assaad"), rec("desc16", "B", "Descomplica"), rec("cm_rouanet", "dica", "Correio da Manhã")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Infográfico institucional sobre a Lei Rouanet"),
         cl(LP, "Funções da linguagem e comunicação (complemento)", "Linguagem verbal e não verbal", "Dados numéricos em progressão como estratégia de convencimento")],
        "**Objetivo:** reconhecer a finalidade de um infográfico institucional.\n\n**O que facilita:** o infográfico termina no dado de impacto total, o que revela sua intenção.\n\n**O que dificulta:** B é o principal distrator: confunde a finalidade da lei com a do infográfico.\n\n**Observação para o banco:** as alternativas C, D e E estão com o texto deslocado (o final de uma aparece no começo da seguinte). A letra E da prova é \"evidenciar a amplitude dos efeitos positivos de ações de incentivo à cultura\".",
        "Peça que a turma refaça o infográfico com a intenção oposta (criticar a lei) usando outros dados, e discuta: um infográfico é neutro? A escolha e a ordem dos números já constroem um argumento.",
        "A Lei Rouanet é alvo frequente de debates políticos e de desinformação nas redes. A questão foi citada na imprensa entre as que geraram discussão no ENEM 2026, o que reforça a importância de ler dados com atenção à fonte.",
        recp("ass16", "cm_rouanet"),
        (ASS.format(p=85519), DESC.format(s=SLUG[16]))),
    "17": mc(
        "O texto, de um livro sobre atividade física e saúde, diz que nas cidades modernas só se mantém uma rotina ativa quando há **motivação contínua**. Essa motivação resulta de uma **interação complexa** de fatores **psicológicos, sociais, ambientais e até genéticos**. Alguns são difíceis de mudar (hereditariedade, escolaridade, nível socioeconômico); outros podem mudar com informação, experiências agradáveis e redução de barreiras.\n\nA pergunta: segundo o texto, de que depende a motivação para um estilo de vida ativo?",
        "O texto não aponta uma causa única. Ele junta fatores do **ambiente e da sociedade** (forças sociais, barreiras, nível socioeconômico), do **corpo** (genética, hereditariedade) e da **mente** (perceber benefícios, motivação). A resposta que reúne tudo isso é a **consideração de fatores de ordem socioambiental, biológica e psíquica**. Resposta **E**.",
        {"A": "Experiências agradáveis aparecem como **um** dos fatores modificáveis, não como aquilo de que a motivação depende.",
         "B": "O texto diz que superar dificuldades ajuda, mas também que as **forças sociais** precisam facilitar. Não é só esforço individual.",
         "C": "A escola não é citada como fator.",
         "D": "O texto não fala em reorganizar o tempo na sociedade."},
        "Quando o texto diz que algo é resultado de uma \"**complexa interação**\" de vários fatores, desconfie de alternativas que escolhem **um só** deles.",
        [rec("ot17", "correta", "O Tempo"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(EF, "Estudo das práticas corporais", "exercício físico e saúde", "Fatores que influenciam a adesão à atividade física"),
         cl(EF, "Estudo das práticas corporais", "práticas corporais e autonomia", "Barreiras e facilitadores para um estilo de vida ativo")],
        "**Objetivo:** identificar, num texto expositivo, os fatores que explicam um comportamento de saúde.\n\n**O que facilita:** o texto lista explicitamente variáveis \"psicológicas, sociais, ambientais e até genéticas\".\n\n**O que dificulta:** B atrai porque o texto cita \"superando as dificuldades\"; A atrai por \"experiências agradáveis\". Os dois pegam só uma parte.",
        "Peça que cada aluno liste o que facilita e o que atrapalha sua prática de atividade física (tempo, dinheiro, lugar seguro, gosto, companhia). Depois, classifique as respostas em fatores sociais/ambientais, biológicos e psicológicos.",
        "Segundo a Organização Mundial da Saúde, a maioria dos adolescentes no mundo não pratica a quantidade recomendada de atividade física. Praças, ciclovias e quadras públicas são exemplos de \"redução de barreiras\" de que o texto fala.",
        recp("ot17", "tm_lc"),
        (OT.format(n=17), TM)),
    "18": mc(
        "O texto apresenta a série de quadrinhos *Confinada*, criada durante a pandemia: Fran é uma influenciadora digital e Ju, uma trabalhadora doméstica obrigada a passar a quarentena na casa dela. Enquanto Fran dá dicas de saúde e fecha contratos, Ju trabalha por três e começa a enfrentar a hipocrisia da patroa. O texto diz que a série revela, \"com **humor ferino**\", as engrenagens racistas e classistas da sociedade.\n\nA pergunta: que trecho mostra uma **avaliação do autor**, típica da resenha?",
        "Uma resenha não só descreve a obra: ela **avalia**. A marca mais clara de opinião está no adjetivo de \"com humor **ferino**\": o autor julga o tipo de humor da série (afiado, mordaz, que fere). Resposta **D**.",
        {"A": "\"Obras surgidas durante a pandemia\" só informa quando a obra surgiu.",
         "B": "\"Fran dá dicas de saúde\" descreve o que a personagem faz no enredo.",
         "C": "\"Seu próprio confinamento\" descreve a situação de Ju.",
         "E": "\"O protagonismo da sua história\" resume o que a geração retratada faz; é mais descrição que julgamento sobre a obra."},
        "Para achar a **opinião** num texto, procure **adjetivos e advérbios avaliativos** (ferino, brilhante, delicado, infelizmente). Eles mostram o julgamento de quem escreve.",
        [rec("ot18", "correta", "O Tempo"), rec("tm_lc", "dica", "Toda Matéria")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Resenha: marcas de avaliação do autor"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Morfologia (classes de palavras)", "Adjetivo avaliativo (ferino)")],
        "**Objetivo:** identificar marcas linguísticas de avaliação que caracterizam o gênero resenha.\n\n**O que facilita:** \"ferino\" é o único adjetivo claramente valorativo entre os trechos.\n\n**O que dificulta:** o vocabulário (\"ferino\" pode ser desconhecido); E pode parecer opinativo por tratar de um tema social.",
        "Dê à turma um parágrafo de resenha de filme e peça que pintem de uma cor o que é **informação** e de outra o que é **avaliação**. Depois, reescrevam o texto tirando todas as avaliações: o que sobra é uma sinopse.",
        "*Confinada*, de Leandro Assis e Triscila Oliveira, começou a ser publicada no Instagram em 2020 e depois virou livro. O trabalho doméstico e seus direitos, garantidos pela chamada PEC das Domésticas (2013), continuam em debate.",
        recp("ot18", "tm_lc"),
        (OT.format(n=18), TM)),
    "19": mc(
        "O poema, de Nicolas Behr, responde a um projeto de lei que tornaria **obrigatório** o ensino de \"literatura brasiliense\" nas escolas do Distrito Federal. Ele imita a linguagem de uma norma: \"Nenhum(a) professor(a) ou aluno(a) [...] será obrigado(a), nem por força da lei, a comprar, ler, interpretar ou mesmo decorar nenhum dos poemas\". E conclui: \"a poesia é necessária, mas não obrigatória. se obrigatória, deixa de ser poesia. passa a ser burocracia\".\n\nA pergunta: sobre o que o poema quer provocar reflexão?",
        "O poeta usa a forma de um texto **legal** (com \"nenhum... será obrigado\") justamente para **criticar a ideia de uma lei** impor a leitura de literatura. Para ele, poesia só vale \"por amor\". O alvo da reflexão é a **imposição da literatura brasiliense nas escolas**. Resposta **B**.",
        {"A": "O poema não julga se a literatura de Brasília é boa ou ruim.",
         "C": "O poeta não nega a importância de ler literatura; ele critica a **obrigação** por lei.",
         "D": "Não se fala da variedade de textos brasilienses.",
         "E": "A palavra \"burocracia\" aparece, mas como efeito da obrigação; o poema não trata de processos burocráticos das escolas."},
        "Quando um poema **imita outro gênero** (lei, bula, receita, anúncio), pergunte: o que ele quer criticar ou ironizar com essa imitação?",
        [rec("ot19", "correta", "O Tempo"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(LP, LIT, GEN, "Poema que imita a forma de um texto legal"),
         cl(LP, "Funções da linguagem e comunicação (complemento)", "Intertextualidade", "Apropriação de gênero do contexto jurídico com fim crítico")],
        "**Objetivo:** reconhecer a apropriação de um gênero (texto legal) com intenção crítica num poema.\n\n**O que facilita:** a nota \"resposta do autor ao projeto de lei\" e o verso final explicitam a crítica.\n\n**O que dificulta:** E atrai pela palavra \"burocracia\"; C atrai quem acha que o poeta é contra o ensino de literatura.",
        "Mostre outros poemas que imitam gêneros do cotidiano (poemas em forma de receita, de classificado, de bula). Peça que os alunos escrevam um poema curto em forma de regulamento escolar, criticando alguma regra.",
        "Nicolas Behr é um dos nomes da chamada poesia marginal dos anos 1970, conhecida pelos livros mimeografados. Projetos de lei sobre conteúdos obrigatórios nas escolas aparecem com frequência nas câmaras e assembleias.",
        recp("ot19", "tm_lc"),
        (OT.format(n=19), TM)),
    "20": mc(
        "Dois textos sobre *A paixão segundo G. H.*, de Clarice Lispector. No **Texto 1**, a própria autora, no prefácio \"A possíveis leitores\", diz que gostaria que o livro fosse lido por pessoas \"de alma já formada\", que entendam que a aproximação de algo se faz **gradualmente e penosamente**, e conta que a personagem lhe deu \"uma **alegria difícil**\". No **Texto 2**, um leitor conta que leu o livro em 1987 e que foi uma leitura \"**avassaladora**\", uma descoberta \"de amplas e incalculáveis proporções\" na sua vida.\n\nA pergunta: o que a aproximação dos dois textos revela?",
        "A autora descreve o leitor que deseja: alguém que se deixa transformar aos poucos e encontra, no fim, uma alegria difícil. O leitor do Texto 2 relata exatamente uma experiência profunda e transformadora. O que Clarice desejava **aconteceu**: houve a **concretização do processo de leitura almejado pela autora**. Resposta **E**.",
        {"A": "Nenhum dos textos critica o universo ficcional do livro.",
         "B": "O leitor não fala de erudição; fala do efeito emocional e existencial da leitura.",
         "C": "Clarice diz que gostaria de certos leitores, mas a aproximação dos textos mostra o encontro com um leitor, não uma literatura \"seletiva\".",
         "D": "O leitor não relata dificuldade para entender; relata uma descoberta."},
        "Com dois textos, a pergunta costuma estar na **ligação** entre eles. Aqui: o que a autora esperava (Texto 1) e o que o leitor viveu (Texto 2).",
        [rec("ot20", "correta", "O Tempo"), rec("tm_lc", "C", "Toda Matéria")],
        [cl(LP, LIT, "produção de textos literários, sua recepção e a constituição do patrimônio literário nacional", "Clarice Lispector: expectativa da autora e experiência do leitor"),
         cl(LP, "Funções da linguagem e comunicação (complemento)", "Intertextualidade", "Prefácio da autora e depoimento de leitor sobre o mesmo livro")],
        "**Objetivo:** relacionar a expectativa de leitura de uma autora com o relato de um leitor real.\n\n**O que facilita:** as palavras \"descoberta\" e \"avassaladora\" no Texto 2 combinam com o percurso descrito no Texto 1.\n\n**O que dificulta:** C atrai quem lê \"pessoas de alma já formada\" como elitismo; D atrai quem associa Clarice à fama de autora \"difícil\".",
        "Leia com a turma o prefácio completo \"A possíveis leitores\" e peça que cada aluno escreva um pequeno depoimento sobre um livro, filme ou música que o tenha transformado. Compare os relatos com o Texto 2.",
        "Clarice Lispector (1920-1977) segue entre as autoras brasileiras mais traduzidas e lidas no exterior. Seu centenário, em 2020, gerou reedições e muitos eventos sobre sua obra.",
        recp("ot20", "tm_lc"),
        (OT.format(n=20), TM)),
    "21": mc(
        "O texto, da Agência Brasil, fala da música *Banzeiro*, da cantora paraense **Dona Onete**, regravada por Daniela Mercury. Explica o que é **banzeiro** (ondas formadas pela pororoca ou por barcos, que quebram com força nas margens) e **pororoca** (grandes ondas perto da foz de rios como o Amazonas). Diz que a letra convida para um banho de chuva e de cheiro e cita duas ervas da região, a **pataqueira** e a **priprioca**, vendidas no mercado Ver-o-Peso, em Belém.\n\nA pergunta: para que contribui o uso desses elementos da cultura do Norte na obra?",
        "A música usa palavras próprias da região (banzeiro, pororoca, pataqueira, priprioca, banho de cheiro), e o texto se esforça para explicá-las. Ao colocar esse vocabulário numa canção de sucesso, Dona Onete **valoriza a identidade linguística paraense**. Resposta **A**.",
        {"B": "O texto não fala da influência indígena no folclore.",
         "C": "Apesar de \"encantarias\" no título, o texto explica fenômenos naturais e ervas, sem tratar de misticismo.",
         "D": "O texto explica palavras, mas não propõe uma reflexão sobre variação linguística (comparar falares, discutir preconceito etc.).",
         "E": "A regravação por Daniela Mercury é um fato citado, não a contribuição dos elementos nortistas na obra de Dona Onete."},
        "Repare no que o texto **faz**: ele para para explicar o sentido de várias palavras regionais. Isso aponta para a valorização do vocabulário (a identidade linguística) da região.",
        [rec("ot21", "correta", "O Tempo"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(ART, PRA, "Música", "Dona Onete e a cultura paraense na canção Banzeiro"),
         cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais", "Vocabulário regional amazônico (banzeiro, pororoca, priprioca)")],
        "**Objetivo:** reconhecer como a incorporação de elementos regionais na música valoriza uma identidade cultural e linguística.\n\n**O que facilita:** o texto se dedica a explicar palavras regionais.\n\n**O que dificulta:** D e A são próximas; a diferença é que o texto valoriza o vocabulário, mas não discute variação linguística. E atrai pela menção à regravação.",
        "Ouça *Banzeiro* com a turma e peça que listem as palavras desconhecidas. Em grupos, procurem o sentido delas e montem um pequeno glossário. Depois, cada grupo traz uma música com palavras típicas da sua própria região.",
        "Dona Onete começou a carreira profissional já idosa e se tornou um dos nomes do carimbó e da música paraense. Belém sediou a COP30 em 2025, o que deu visibilidade internacional à cultura amazônica.",
        recp("ot21", "tm_lc"),
        (OT.format(n=21), TM)),
    "22": mc(
        "O texto é o artigo 4º do **ECA Digital** (Lei nº 15.211, de 2025). Ele lista os **fundamentos** do uso de produtos e serviços de tecnologia por crianças e adolescentes: proteção integral, prioridade absoluta dos seus interesses, condição de pessoa em desenvolvimento, segurança contra violência, promoção da educação digital e transparência no tratamento de dados pessoais.\n\nA pergunta: como o artigo cumpre a **função referencial** da linguagem?",
        "A função referencial é a que **informa** sobre algo, de modo objetivo. O artigo informa quais são os **fundamentos** (as bases, os princípios) que orientam o uso de tecnologia por crianças e adolescentes. Ele **determina princípios legais**. Resposta **B**.",
        {"A": "O artigo não diz quem pode acessar o quê nem em que horário. Não regula acessos.",
         "C": "O artigo não explica em que casos a lei se aplica; lista seus fundamentos.",
         "D": "Disciplinar usos seria dizer como usar a tecnologia. O artigo traz a base, não regras práticas de uso.",
         "E": "Não há regras de comportamento na internet, como \"é proibido...\". Há princípios gerais."},
        "Leia o **caput** do artigo: \"tem como **fundamentos**\". Fundamentos = princípios. A alternativa certa repete essa ideia.",
        [rec("ot22", "correta", "O Tempo"), rec("tm_lc", "dica", "Toda Matéria")],
        [cl(LP, "Funções da linguagem e comunicação (complemento)", "Funções da linguagem", "Função referencial em texto legal"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Artigo de lei: enumeração de fundamentos")],
        "**Objetivo:** relacionar a função referencial ao propósito de um artigo de lei.\n\n**O que facilita:** a palavra \"fundamentos\" no início do artigo.\n\n**O que dificulta:** A, D e E descrevem coisas que outras partes de uma lei poderiam fazer; quem não lê o caput com atenção pode escolher uma delas.",
        "Leve outros artigos da mesma lei ou do ECA e peça que a turma classifique cada um: define princípios, cria obrigações, proíbe condutas ou prevê punições. A diferença entre \"fundamento\" e \"regra\" fica clara na prática.",
        "O ECA Digital foi sancionado em setembro de 2025, depois de grande debate sobre a exposição de crianças nas redes. A lei trata de verificação de idade, controle parental e proteção de dados de menores.",
        recp("ot22", "tm_lc"),
        (OT.format(n=22), TM)),
    "23": mc(
        "O texto está na **quarta capa** (a contracapa) do livro *O Pequeno Príncipe Preto*, de Rodrigo França. Conta que o personagem vive num planeta minúsculo com uma árvore baobá, viaja com as ventanias e conhece o rei, a raposa e as crianças da Terra, espalhando sementes de baobá e amor. Termina dizendo que é uma \"delicada história\" sobre **valorizar quem somos e de onde viemos** e sobre a força do afeto.\n\nA pergunta: o que caracteriza esse texto de quarta capa?",
        "A quarta capa serve para **convencer alguém a ler o livro**. Para isso, apresenta o enredo sem contar tudo e ressalta o que a obra tem de mais importante: aqui, a valorização da identidade e o afeto. Ela **destaca aspectos relevantes da obra**. Resposta **C**.",
        {"A": "O nome do autor está na referência abaixo do texto, não no texto da quarta capa.",
         "B": "O título dialoga com *O Pequeno Príncipe*, mas o texto não faz uma comparação entre as obras.",
         "D": "O texto não analisa a estrutura da narrativa (narrador, tempo, partes).",
         "E": "O personagem é apresentado, mas isso é só uma parte. O texto vai além e destaca os temas do livro."},
        "Pense na **função** do gênero: contracapa, orelha e sinopse existem para **apresentar e valorizar** a obra para o leitor.",
        [rec("ot23", "correta", "O Tempo"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Texto de quarta capa de livro"),
         cl(LP, "Estudo do texto", "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Apresentação de obra literária ao leitor")],
        "**Objetivo:** reconhecer a função social do texto de quarta capa.\n\n**O que facilita:** a última parte do texto (\"O autor criou uma delicada história...\") é claramente de apresentação e valorização.\n\n**O que dificulta:** E e B pegam elementos reais (o personagem, a referência ao clássico), mas parciais.",
        "Traga vários livros da biblioteca e peça que a turma compare as quartas capas: o que todas têm em comum? Depois, cada aluno escreve a quarta capa de um livro que já leu.",
        "*O Pequeno Príncipe Preto* nasceu como peça de teatro e virou livro. Obras infantis com protagonistas negros ganharam espaço nas escolas, em diálogo com a lei que tornou obrigatório o ensino de história e cultura afro-brasileira (Lei 10.639/2003).",
        recp("ot23", "tm_lc"),
        (OT.format(n=23), TM)),
    "24": mc(
        "O **Texto 1** conta que a artista Renina Katz sentiu que sua arte precisava de novos desafios, mas **não aderiu** ao concretismo paulista nem ao neoconcretismo carioca (movimentos dos anos 1950). Seguiu a própria intuição e deixou de lado, \"até certo ponto\", o figurativismo: passou a fazer uma arte \"**relativamente abstrata**\", em que ainda sobrevivem alusões à paisagem. O **Texto 2** é a litografia *Dilúvio* (1998): manchas de cor, linhas e faixas que lembram vagamente uma paisagem com chuva, sem formas definidas.\n\nA pergunta: o que os elementos da obra expressam?",
        "A obra não mostra uma paisagem reconhecível: são cores e gestos que só **aludem** a ela. Isso é a construção \"relativamente abstrata\" descrita no texto, que nasceu quando a artista buscou um caminho próprio, mais **subjetivo** e intuitivo, diferente da abstração geométrica dos concretistas dos anos 1950. Resposta **D**.",
        {"A": "Neoimpressionismo (pontilhismo) é um movimento do fim do século XIX; o texto não o menciona.",
         "B": "A obra não é um desenho de paisagem para contemplação; a paisagem aparece só como alusão em meio à abstração.",
         "C": "O texto não fala de arte acadêmica nem de um dilema entre ela e a criatividade.",
         "E": "O texto não diz que a arte figurativa predominava nos anos 1990, nem que a obra quer provocá-la."},
        "Use o texto verbal como **chave de leitura da imagem**. A expressão \"relativamente abstrata\" e as \"alusões à paisagem\" descrevem o que se vê na litografia.",
        [rec("ass24", "correta", "Plataforma Assaad"), rec("desc24", "analise", "Descomplica")],
        [cl(ART, PRA, "Artes Visuais", "Renina Katz: abstração lírica com alusões à paisagem"),
         cl(ART, PRA, "Conteúdos estruturantes das linguagens artísticas", "Litografia; figurativo × abstrato")],
        "**Objetivo:** relacionar uma obra visual à trajetória e às escolhas estéticas descritas num texto crítico.\n\n**O que facilita:** o texto descreve a obra como \"relativamente abstrata\" com alusões à paisagem.\n\n**O que dificulta:** a obra é de 1998 e a alternativa correta fala da década de 1950; é preciso entender que a alternativa se refere à vertente abstrata que a artista adotou a partir daquele contexto, e não à data da litografia. B atrai quem vê a paisagem e ignora a abstração.",
        "Mostre lado a lado uma obra concretista (formas geométricas, cores chapadas) e *Dilúvio*. Peça que a turma descreva as diferenças. Depois, explique a diferença entre abstração geométrica e abstração mais lírica, gestual.",
        "Renina Katz foi gravadora e professora universitária em São Paulo, com obras em acervos como o do MAC-USP, de onde vem a imagem da questão. A gravura é uma linguagem que permite várias cópias de uma mesma obra, o que ajudou a popularizar a arte no Brasil.",
        recp("ass24", "desc24"),
        (ASS.format(p=85527), DESC.format(s=SLUG[24]))),
    "25": mc(
        "No fragmento do conto \"Herbarium\", de Lygia Fagundes Telles, a narradora está deitada no chão da mata. Ela esmigalha cogumelos macios, rasteja até um vale de sombra sob uma pedra, salva uma abelhinha de uma aranha, vê uma saúva carregar a aranha \"como uma trouxa de roupa esperneando\", recua diante de um besouro em cujos olhos se vê refletida. Debaixo da pedra, encontra uma folha única, em forma de foice, com pintas vermelhas \"como pingos de sangue\", e pergunta: foi nisso que se transformou o besouro?\n\nA pergunta: de onde vem a singularidade do relato?",
        "A narradora olha de pertinho um mundo minúsculo (cogumelos, insetos, uma folha) e o descreve com imagens poéticas: comparações (\"como uma trouxa de roupa\", \"como pingos de sangue\"), detalhes sensoriais (o macio, o frio, a água na boca) e até uma suspeita de transformação. A singularidade está na **descrição poética do microcosmo da floresta**. Resposta **C**.",
        {"A": "Os seres do texto são reais: cogumelos, abelha, aranha, saúva, besouro. A pergunta sobre a transformação do besouro é uma impressão da narradora.",
         "B": "A enumeração não é caótica: os seres aparecem em sequência, conforme a narradora avança pela mata.",
         "D": "A cena da aranha e da saúva existe, mas é só um episódio, não o que torna o relato singular.",
         "E": "A mata não é apresentada como exótica; o que surpreende é o olhar minucioso sobre um ambiente comum."},
        "\"Microcosmo\" = um mundo em miniatura. Quando o narrador presta atenção em detalhes pequenos e os descreve com comparações e imagens, pense em **descrição poética**.",
        [rec("ass25", "correta", "Plataforma Assaad"), rec("ot25", "analise", "O Tempo"), rec("desc25", "A", "Descomplica")],
        [cl(LP, LIT, GEN, "Lygia Fagundes Telles: descrição poética do microcosmo"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Imagens sensoriais e comparações na prosa")],
        "**Objetivo:** reconhecer o procedimento estético que singulariza um relato em prosa.\n\n**O que facilita:** as comparações (\"como uma trouxa de roupa\", \"como pingos de sangue\") mostram o trabalho poético.\n\n**O que dificulta:** A atrai por causa do final enigmático (o besouro que vira folha); D aproveita um episódio real do texto.",
        "Leve a turma para observar por cinco minutos um pedaço pequeno de jardim ou canteiro e peça um parágrafo descritivo com pelo menos duas comparações. Depois, compare com o texto de Lygia.",
        "Lygia Fagundes Telles, morta em 2022, foi uma das maiores contistas brasileiras e integrou a Academia Brasileira de Letras. O conto \"Herbarium\" está no livro *Seminário dos ratos* (1977).",
        recp("ass25", "ot25"),
        (ASS.format(p=85528), OT.format(n=25), DESC.format(s=SLUG[25]))),
}

salvar(PROVA, F)

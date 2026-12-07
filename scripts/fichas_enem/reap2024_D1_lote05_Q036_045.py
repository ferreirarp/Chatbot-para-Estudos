#!/usr/bin/env python3
"""ENEM 2024, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 36 a 45."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_reaplicacao_D1_CD1"
LP, EF, ART = "Língua Portuguesa", "Educação Física", "Artes"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ET = "Estudo do texto"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
PRT = "Produção e recepção de textos artísticos"
PC = "Estudo das práticas corporais"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-1-questao-{n}"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024-ppl-dia-1/"

for n in range(36, 46):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2024 PPL)", MEM.format(n=n), "comentario")
for n in (36, 39, 43, 45):
    novo(f"assaad{n}", f"Questão {n} Enem 2024 PPL: resolução comentada (caderno azul)", ASS.format(n=n), "comentario")
novo("reportagem_be", "Reportagem: o que é, estrutura, tipos (Brasil Escola)", "https://brasilescola.uol.com.br/redacao/a-reportagem.htm", "artigo")
novo("metaling", "A função metalinguística (Ciberdúvidas da Língua Portuguesa)", "https://ciberduvidas.iscte-iul.pt/consultorio/perguntas/a-funcao-metalinguistica/11866", "artigo")
novo("chatgpt_edu", "Inteligência Artificial Generativa e ChatGPT: uma investigação sobre seu potencial na Educação (SciELO)", "https://www.scielo.br/j/tinf/a/L6D4gn3jb7szxS9LjSK5HSn/?lang=pt", "artigo")
novo("prova_cd2", "Caderno amarelo do 1º dia (INEP, reaplicação/PPL 2024), com o infográfico em texto", "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_reaplicacao_PPL_D1_CD2.pdf", "dados")
novo("vitalino", "Mestre Vitalino", "https://pt.wikipedia.org/wiki/Mestre_Vitalino", "wikipedia")
novo("exergames", "Os exergames e a educação física escolar na cultura digital (Revista Brasileira de Ciências do Esporte, SciELO)", "https://www.scielo.br/j/rbce/a/n9NWykWYZf4Tmzk4L7kRJzr/?lang=pt", "artigo")
novo("portunhol", "Portunhol", "https://pt.wikipedia.org/wiki/Portunhol", "wikipedia")
novo("jornalistico_estr", "Interpretação do texto jornalístico (Estratégia Vestibulares)", "https://vestibulares.estrategia.com/portal/materias/portugues/interpretacao-texto-jornalistico-caracteristicas-estrutura-linguagem/", "artigo")
novo("luciola", "Lucíola", "https://pt.wikipedia.org/wiki/Luc%C3%ADola", "wikipedia")
novo("rafael45", "ENEM PPL 2024, questão 45 (Prof. Rafael Teixeira)", "https://profrafaelteixeira.com.br/banco-de-questoes/enem-ppl-linguagens/2024/questao-45/", "comentario")

F = {
    "36": mc(
        "Reportagem do g1 sobre a dificuldade de ler **bulas de remédio** (letras pequenas, termos técnicos). Um **médico endocrinologista** alerta que ler a bula sem orientação pode levar a interpretações erradas. O **presidente do Conselho Regional de Farmácia** explica as regras da Anvisa: bula com perguntas e respostas em linguagem simples, versões em áudio, letra maior ou braile, entregues em até dez dias.\n\nA pergunta: que estratégia dá credibilidade às informações?",
        "As informações técnicas mais importantes vêm **entre aspas**, atribuídas a pessoas com **cargo e formação** na área (um médico, o presidente de um conselho de farmácia). Citar quem entende do assunto é o **argumento de autoridade**, recurso típico da reportagem para dar confiabilidade. Resposta **E**.",
        {"A": "O texto já é formal do começo ao fim; não há marcas de informalidade sendo retiradas, e isso não é o que dá credibilidade.",
         "B": "Não há exemplos ilustrativos (casos de pacientes, por exemplo).",
         "C": "O texto não destaca datas ou fatos recentes como apoio.",
         "D": "O texto não conversa com o leitor (sem \"você\", perguntas ou imperativos)."},
        "Na reportagem, **aspas + cargo da pessoa** = voz de especialista para dar credibilidade. Procure \"segundo...\", \"afirma...\", \"explica...\".",
        [rec("reportagem_be", "correta"), rec("assaad36", "analise", "Plataforma Assaad"), rec("mem36", "analise", "Memorize Vestibular")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Reportagem: citação de especialistas para dar credibilidade"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Discurso direto e argumento de autoridade")],
        "**Objetivo:** reconhecer a estratégia de credibilidade típica da reportagem.\n\n**O que facilita:** as falas entre aspas são longas e bem identificadas.\n\n**O que dificulta:** pouco.\n\n**Dados do INEP:** habilidade H3; fácil (nota 555).",
        "Peça que os alunos reescrevam um parágrafo da reportagem sem as falas dos especialistas e comparem: o texto fica mais ou menos confiável? Depois, peçam a bula de algum remédio de casa e testem a leitura.",
        "A Anvisa vem atualizando as regras de bulas e rótulos, incluindo a possibilidade de bula digital acessível por QR code.",
        recp("reportagem_be", "assaad36"),
        (MEM.format(n=36), ASS.format(n=36), "https://brasilescola.uol.com.br/redacao/a-reportagem.htm")),
    "37": mc(
        "Verbete **\"panela\"** do dicionário Aurélio: origem latina, classe (substantivo feminino) e acepções: vasilha para cozinhar; o conteúdo dela; sentido figurado (panelinha); gíria para nádegas; no Brasil, cavidade onde formigas guardam as larvas.\n\nO enunciado afirma que a função predominante é a **metalinguística** e pergunta: por quê?",
        "Função metalinguística é usar **a língua para falar da própria língua**. O verbete faz exatamente isso: pega a palavra \"panela\" e explica seus significados, origem e classe. Ou seja, **define um conceito**. Resposta **D**.",
        {"A": "Não há discussão nem debate de ideias; o verbete só registra sentidos.",
         "B": "Não há tese nem argumento a defender.",
         "C": "Influenciar o leitor é característica da função conativa (apelativa).",
         "E": "É o distrator mais próximo. Mas o verbete não descreve a panela física (a vasilha); ele explica a **palavra** \"panela\" e seus vários sentidos, até os que nada têm a ver com cozinha."},
        "Metalinguagem = **código explicando o código**: dicionário, gramática, poema sobre poesia, filme sobre cinema.",
        [rec("metaling", "correta"), rec("mem37", "analise", "Memorize Vestibular")],
        [cl(LP, FUN, "Funções da linguagem", "Função metalinguística no verbete de dicionário"),
         cl(LP, ET, "modos de organização da composição textual", "Verbete: estrutura e acepções")],
        "**Objetivo:** associar o gênero verbete à função metalinguística.\n\n**O que facilita:** o enunciado já dá a função; basta justificar.\n\n**O que dificulta:** E pode parecer certa para quem pensa no objeto panela.\n\n**Dados do INEP:** habilidade H19; fácil (nota 543).",
        "Peça que cada aluno escolha uma palavra com vários sentidos (manga, banco, pena) e escreva o verbete dela, com acepções e exemplos. Depois, compare com o dicionário.",
        "Dicionários on-line e o Vocabulário Ortográfico da Academia Brasileira de Letras são atualizados com novas palavras e novos sentidos, muitos vindos da internet.",
        recp("metaling"),
        (MEM.format(n=37), "https://ciberduvidas.iscte-iul.pt/consultorio/perguntas/a-funcao-metalinguistica/11866")),
    "38": mc(
        "Reportagem portuguesa (*Expresso*, 2024) sobre o **ChatGPT** na universidade. Um professor de Letras recebe 50 trabalhos sem **nenhum erro** de ortografia ou gramática, todos com frases curtas e estrutura quase igual, num estilo mais típico do inglês. Especialista em linguística forense, ele conclui que não foram escritos por humanos. Ele tinha permitido usar a ferramenta, mas não para fazer o texto inteiro. O texto diz que muitas escolas adotaram ferramentas para detectar o uso do programa.\n\nA pergunta: que impacto o uso da IA no contexto acadêmico revela?",
        "Tudo no texto gira em torno de **ensino e avaliação**: dúvida sobre quem escreveu os trabalhos, uso indevido da ferramenta, escolas adotando detectores. O ChatGPT cria **novos desafios para a educação**. Resposta **E**: impacto pedagógico.",
        {"A": "Não há intercâmbio entre instituições de países diferentes.",
         "B": "O \"estilo típico do inglês\" é só uma pista que denunciou o texto gerado; não há tradução envolvida.",
         "C": "O texto não fala de custos nem de formação profissional.",
         "D": "É o distrator mais forte: há ferramentas de detecção. Mas elas não são normas, e o texto não fala de checagem de fontes."},
        "Para classificar o \"impacto\", veja **em que área** o problema aparece no texto: aqui, sala de aula, trabalhos e avaliação = educação.",
        [rec("chatgpt_edu", "correta"), rec("mem38", "analise", "Memorize Vestibular")],
        [cl(LP, DIG, "a função social das novas tecnologias", "ChatGPT e autoria de trabalhos acadêmicos"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Reportagem sobre inteligência artificial na educação")],
        "**Objetivo:** reconhecer o efeito de uma tecnologia num campo social específico.\n\n**O que facilita:** o contexto é todo escolar.\n\n**O que dificulta:** D usa a ideia de detecção, presente no texto.\n\n**Dados do INEP:** habilidade H29; fácil (nota 501).",
        "Proponha um debate com regras: em que situações usar IA num trabalho escolar é aceitável? Peça que a turma escreva um \"acordo de uso\" para a própria sala.",
        "Universidades e redes de ensino do Brasil e do mundo têm publicado diretrizes sobre o uso de IA generativa em trabalhos, e a discussão sobre detectores (e seus erros) continua.",
        recp("chatgpt_edu"),
        (MEM.format(n=38), "https://www.scielo.br/j/tinf/a/L6D4gn3jb7szxS9LjSK5HSn/?lang=pt")),
    "39": mc(
        "Infográfico \"Skate em números\" (Observatório do Esporte de Minas Gerais). Traz dados como: mercado mundial do skate; número de skatistas no Brasil, que mais que dobrou entre 2009 e 2015 (chegando a 8,5 milhões), com a observação de que **o número de mulheres aumentou, mas os homens ainda são maioria** (81% homens e 19% mulheres); faixa etária predominante entre 11 e 20 anos; e curiosidades, como a criação do esporte por surfistas norte-americanos nos anos 1950.\n\nA pergunta: o que os dados indicam?",
        "O infográfico traz a resposta quase literalmente: as mulheres aumentaram, **mas os homens ainda são maioria**, e os percentuais confirmam (81% contra 19%). A modalidade **permanece predominantemente masculina**. Resposta **C**.",
        {"A": "O próprio infográfico diz que o skate foi criado por surfistas norte-americanos.",
         "B": "O número de praticantes **cresceu**, e acidentes não são citados.",
         "D": "O infográfico traz dados sobre mulheres e sobre o mercado, mas não liga uma coisa à outra.",
         "E": "Os valores em dinheiro são do mercado mundial; não há dado sobre o preço do equipamento afastando jovens."},
        "Em infográfico, desconfie de alternativas que **ligam dois dados** com uma relação de causa que o infográfico não mostra (D e E).",
        [rec("prova_cd2", "enunciado"), rec("assaad39", "correta", "Plataforma Assaad"), rec("mem39", "analise", "Memorize Vestibular")],
        [cl(EF, PC, "o esporte", "Skate: crescimento e predominância masculina"),
         cl(LP, ET, "modos de organização da composição textual", "Leitura de infográfico")],
        "**Objetivo:** extrair conclusão de dados de um infográfico.\n\n**O que facilita:** a frase sobre homens e mulheres está escrita no infográfico.\n\n**O que dificulta:** pouco; D e E misturam dados verdadeiros com relações inventadas.\n\n**Dados do INEP:** habilidade H11; fácil (nota 528).",
        "Peça que a turma faça uma pesquisa rápida na escola sobre quem pratica skate (ou outro esporte) e monte um infográfico. Depois discuta por que alguns esportes ainda são majoritariamente masculinos.",
        "O skate estreou nos Jogos Olímpicos em Tóquio (2021), e atletas brasileiras como Rayssa Leal ganharam medalhas, o que ampliou a visibilidade do skate feminino. Os dados do infográfico são anteriores a isso.",
        recp("assaad39", "mem39"),
        (MEM.format(n=39), ASS.format(n=39), "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_reaplicacao_PPL_D1_CD2.pdf")),
    "40": mc(
        "Foto da obra *Ceia*, de **Mestre Vitalino**, ceramista popular pernambucano: bonecos de barro pintados, sentados ao redor de uma mesa com toalha branca, cada um com prato, copo e garrafa. O enunciado diz que a peça retrata uma cena típica da cultura nordestina, o horário da refeição.\n\nA pergunta: que características artísticas marcam os bonecos?",
        "Os bonecos mostram **figuras reconhecíveis** (pessoas, mesa, pratos, garrafas) numa **cena do cotidiano**. Isso é **arte figurativa**: representa a realidade de forma que o espectador identifica o que está vendo. Resposta **C**.",
        {"A": "\"Humanas\" descreve só o assunto, não a linguagem artística; e a cena não congela um gesto específico, mostra uma situação.",
         "B": "Não há abstração: as figuras são claramente pessoas e objetos.",
         "D": "A cena é doméstica, sem tema religioso nem figuras divinas alongadas.",
         "E": "A cena é tranquila, não dramática, e as linhas curvas não são o traço que a define."},
        "Figurativo × abstrato: se você **reconhece** o que está representado (pessoas, objetos, lugares), a obra é figurativa.",
        [rec("vitalino", "enunciado"), rec("mem40", "analise", "Memorize Vestibular")],
        [cl(ART, PRT, "Artes Visuais", "Cerâmica figurativa de Mestre Vitalino"),
         cl(ART, PRT, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte popular nordestina e cotidiano")],
        "**Objetivo:** reconhecer a linguagem figurativa na arte popular.\n\n**O que facilita:** a cena é muito clara.\n\n**O que dificulta:** A, por usar uma palavra correta (\"humanas\") de forma insuficiente.\n\n**Dados do INEP:** o banco não traz habilidade nem nota de dificuldade para este item.",
        "Mostre outras peças de Vitalino (o vaqueiro, a banda de pífanos) e peça que os alunos modelem em massinha uma cena do cotidiano da família. Compare com uma obra abstrata para fixar a diferença.",
        "O Alto do Moura, em Caruaru (PE), onde viveu Vitalino, é considerado um dos maiores centros de arte figurativa em barro das Américas e segue produzindo bonecos.",
        recp("vitalino"),
        (MEM.format(n=40), "https://pt.wikipedia.org/wiki/Mestre_Vitalino")),
    "41": mc(
        "Texto sobre **exergames**: jogos de videogame que usam os movimentos do corpo. São usados na Medicina, na Fisioterapia e na Educação Física, para terapia e treino individual. Juntam a diversão dos games com o exercício e permitem praticar habilidades de jogos, esportes, danças, lutas e ginásticas, **proporcionando uma maior vivência da cultura corporal de movimento**.\n\nA pergunta: segundo o texto, o que fazem os exergames?",
        "A última frase do texto responde: eles permitem praticar várias habilidades motoras e dão **maior vivência da cultura corporal**. Em outras palavras, **ampliam as experiências corporais** de quem joga. Resposta **C**.",
        {"A": "O texto fala de treinamento **individualizado**; não trata de interação social entre jogadores.",
         "B": "O uso citado é terapêutico e de treino; não há menção a competições.",
         "D": "A palavra \"Medicina\" aparece, mas o texto não fala de cirurgias.",
         "E": "Personagens e tática não são mencionados."},
        "A resposta muitas vezes está na **frase de conclusão** do texto. Leia-a com atenção e procure a paráfrase.",
        [rec("exergames", "correta"), rec("mem41", "analise", "Memorize Vestibular")],
        [cl(EF, PC, "os jogos", "Exergames e ampliação das experiências corporais"),
         cl(LP, DIG, "a função social das novas tecnologias", "Videogames de movimento na saúde e na escola")],
        "**Objetivo:** localizar a ideia central de um texto expositivo.\n\n**O que facilita:** a última frase é quase a alternativa.\n\n**O que dificulta:** D puxa pela palavra \"Medicina\".\n\n**Dados do INEP:** habilidade H11; facílima (nota 478).",
        "Se a escola tiver acesso, faça uma aula com um jogo de dança ou esporte com sensor de movimento. Depois compare com a prática real: o que o jogo amplia e o que ele não substitui?",
        "Jogos de realidade virtual e aplicativos de exercício com gamificação se popularizaram; pesquisas avaliam seu uso na reabilitação e no combate ao sedentarismo.",
        recp("exergames"),
        (MEM.format(n=41), "https://www.scielo.br/j/rbce/a/n9NWykWYZf4Tmzk4L7kRJzr/?lang=pt")),
    "42": mc(
        "Reportagem da *Gazeta do Povo* sobre cidades de **fronteira seca** entre Paraná, Santa Catarina e Argentina. Muita gente mora numa cidade e trabalha na outra, e há um sotaque que mistura português e espanhol. A palavra **\"camiáu\"** (caminhão) não existe nem no português nem no espanhol, só no **portunhol**. O texto diz que esse **contato linguístico** é muito comum em fronteiras e em comunidades bilíngues.\n\nA pergunta: \"camiáu\" é exemplo de que fenômeno?",
        "\"Camiáu\" nasce do **contato entre duas línguas** na fronteira e é tratado pelo texto como um fenômeno natural e comum nessas regiões. Ele mostra a **riqueza da diversidade linguística em contextos de fronteira**. Resposta **D**.",
        {"A": "O fenômeno é atual e ligado ao lugar (a fronteira), não uma variedade histórica do português.",
         "B": "O comércio aparece só como cenário; a palavra não foi criada para o comércio.",
         "C": "Não se trata de mudar a ortografia do espanhol; é um fenômeno da fala.",
         "E": "O contato é entre **países** (Brasil e Argentina), não uma variação entre estados brasileiros."},
        "Variação linguística não é erro: o ENEM costuma valorizar a **diversidade** e o **contato entre línguas**.",
        [rec("portunhol", "correta"), rec("mem42", "analise", "Memorize Vestibular")],
        [cl(LP, ALP, CTX, "Portunhol e contato linguístico na fronteira"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Palavra híbrida camiáu formada no contato português-espanhol")],
        "**Objetivo:** reconhecer o contato linguístico como fenômeno de diversidade.\n\n**O que facilita:** o texto explica o fenômeno.\n\n**O que dificulta:** quase nada; E confunde variação regional interna com contato entre línguas.\n\n**Dados do INEP:** habilidade H20; facílima (nota 492).",
        "Peça que os alunos pesquisem palavras de contato em outras fronteiras ou comunidades (português e línguas indígenas, alemão e italiano no Sul) e montem um pequeno glossário.",
        "Além do português, são faladas no Brasil dezenas de línguas indígenas e de imigrantes; nas fronteiras, o contato com o espanhol faz parte do dia a dia de muitas cidades gêmeas.",
        recp("portunhol"),
        (MEM.format(n=42), "https://pt.wikipedia.org/wiki/Portunhol")),
    "43": mc(
        "Reportagem da revista *Claudia* sobre **fake news**. Diz que o compartilhamento de notícias falsas cresce, sobretudo em correntes de WhatsApp. O Conselho Nacional de Justiça publicou dicas para evitar boatos: ler a notícia inteira, checar quem publicou, conferir a data, pesquisar em outras fontes, não acreditar em tudo e desconfiar de textos com muitos adjetivos. Conclui que é fundamental checar a veracidade antes de compartilhar.\n\nA pergunta: como a reportagem ajuda a combater o problema?",
        "O centro do texto é a lista de dicas, e todas são **ações** que o leitor pode fazer diante de uma notícia suspeita (ler tudo, checar, conferir, pesquisar). A reportagem orienta quanto a **atitudes em casos de disseminação de notícias falsas**. Resposta **B**.",
        {"A": "Checar quem publicou é só uma das dicas; o texto não trata da multiplicação de sites suspeitos.",
         "C": "Não há consulta popular nem ferramenta digital para isso.",
         "D": "As dicas são de comportamento, não procedimentos técnicos de tecnologia.",
         "E": "\"Boas práticas em situações de comunicação\" é amplo demais; o texto trata especificamente de notícias falsas."},
        "Quando o texto traz uma **lista de dicas**, a resposta costuma resumir **o que todas têm em comum**, não um item isolado.",
        [rec("assaad43", "correta", "Plataforma Assaad"), rec("jornalistico_estr", "dica"), rec("mem43", "analise", "Memorize Vestibular")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Dicas para identificar e não espalhar notícias falsas"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Reportagem com função de orientação ao leitor")],
        "**Objetivo:** reconhecer a função social de um texto que orienta o leitor.\n\n**O que facilita:** a lista de dicas é explícita.\n\n**O que dificulta:** A toma uma dica isolada como eixo, e E é genérica.\n\n**Dados do INEP:** habilidade H2; dificuldade mediana (nota 570).",
        "Distribua notícias (verdadeiras e falsas) e peça que cada grupo aplique as seis dicas do CNJ. Quais dicas foram mais úteis? Falta alguma?",
        "Ferramentas de checagem (agências de fact-checking, busca reversa de imagens) e campanhas da Justiça Eleitoral contra desinformação ganharam força nas eleições recentes.",
        recp("assaad43", "jornalistico_estr"),
        (MEM.format(n=43), ASS.format(n=43))),
    "44": mc(
        "Capítulo XIX de *Lucíola*, de José de Alencar. O narrador (Paulo) sente ciúme de Jacinto, homem de 45 anos, \"feição comum e espírito medíocre\", que vive na casa de Lúcia, uma cortesã. Lúcia explica: \"Esse homem é **quase um criado**.\" A palavra faz efeito: depois que Jacinto \"desceu ao mister de homem assalariado\", o narrador passa a dar a ele tanta atenção quanto ao carroceiro ou ao cozinheiro.\n\nA pergunta: que traço da visão de mundo romântica aparece no fragmento?",
        "O ciúme do narrador **desaparece** quando ele descobre que Jacinto é um empregado. Ou seja, para ele, um homem de **classe inferior** não é rival: só conta quem tem posição social. Isso revela a **importância do prestígio social para a burguesia** do Rio de Janeiro do século XIX, que o romance urbano de Alencar retrata. Resposta **D**.",
        {"A": "O foco está nas reações do narrador, não numa análise psicológica de Lúcia ou das mulheres.",
         "B": "\"Modos refinados\" aparece no enunciado, mas o trecho não trata de moda ou estilo.",
         "C": "A fuga para um tempo idealizado é traço de parte do Romantismo, mas não aparece aqui: o trecho é urbano e contemporâneo à época.",
         "E": "A narração em 1ª pessoa é a **forma** do relato; a questão pede a **visão de mundo** que o trecho revela."},
        "Pergunta sobre \"visão de mundo\" pede **o que o narrador pensa e valoriza**, não a forma do texto. Veja o que muda a atitude dele.",
        [rec("luciola", "enunciado"), rec("mem44", "analise", "Memorize Vestibular")],
        [cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Romance urbano de Alencar: prestígio social e hierarquia de classes em Lucíola"),
         cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Romantismo urbano brasileiro")],
        "**Objetivo:** relacionar o comportamento do narrador à visão de mundo burguesa do Romantismo urbano.\n\n**O que facilita:** a mudança do narrador após a palavra \"criado\" é explícita.\n\n**O que dificulta:** C e E são traços conhecidos do Romantismo (fuga, emotividade), e o aluno que memoriza listas de características pode escolher um deles.\n\n**Dados do INEP:** habilidade H15; difícil (nota 635).",
        "Peça que a turma reescreva a cena trocando o \"criado\" por um \"comerciante rico\": o ciúme sumiria? Discuta o que isso diz sobre a sociedade da época e sobre o lugar dos trabalhadores domésticos.",
        "*Lucíola* (1862) é um dos \"perfis de mulher\" de Alencar. A desvalorização do trabalho doméstico, visível no trecho, continua sendo tema de debate no Brasil, que só ampliou os direitos das empregadas domésticas com a PEC de 2013.",
        recp("luciola"),
        (MEM.format(n=44), "https://pt.wikipedia.org/wiki/Luc%C3%ADola")),
    "45": mc(
        "Cartaz sobre **autismo** (ilustração de Lucas Moura Quaresma, que é autista). Título: \"Tudo depende do olhar\". Pergunta: \"Travessura ou autismo?\". Sobre uma grande **peça de quebra-cabeça** (símbolo ligado ao autismo), aparecem três crianças em situações diferentes: uma de pé num banquinho, outra brincando com uma tesoura, outra se equilibrando na beirada. Uma mulher observa. Frase: \"Autistas podem apresentar falta de consciência do perigo.\" Rodapé: \"**Mude o seu olhar**\".\n\nA pergunta: o que a articulação entre texto e peças de quebra-cabeça reforça?",
        "O cartaz pede que se **mude o olhar**: um comportamento que parece \"travessura\" pode ser uma característica do autismo. As crianças são **diferentes entre si**, mas fazem parte da mesma peça, como num quebra-cabeça em que cada parte é única. A mensagem é **respeitar as singularidades** de cada criança e **não julgar** com preconceito. Resposta **A**.",
        {"B": "O cartaz não pede para proibir brincadeiras; pede para entender o comportamento.",
         "C": "É a armadilha mais forte: a frase sobre \"falta de consciência do perigo\" está no cartaz. Mas ela é uma informação de apoio; o apelo central é mudar o olhar, não proteger contra perigos.",
         "D": "Observar comportamentos é parte do cartaz, mas a alternativa para no \"vigiar\" e não chega ao objetivo: deixar de rotular.",
         "E": "É genérica demais; não aponta nada específico do cartaz (autismo, olhar, preconceito)."},
        "Em cartaz de campanha, procure o **apelo final** (\"Mude o seu olhar\"): ele resume a mensagem. Frases de apoio no meio podem ser armadilhas.",
        [rec("assaad45", "correta", "Plataforma Assaad"), rec("rafael45", "C", "Prof. Rafael Teixeira"), rec("mem45", "analise", "Memorize Vestibular")],
        [cl(LP, FUN, "Linguagem verbal e não verbal", "Cartaz sobre autismo: peças de quebra-cabeça e \"mude o seu olhar\""),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Campanha de conscientização contra o preconceito")],
        "**Objetivo:** articular texto verbal e imagem para identificar a mensagem de uma campanha.\n\n**O que facilita:** o apelo \"Mude o seu olhar\".\n\n**O que dificulta:** C e D se apoiam em elementos reais do cartaz (perigo, observação); a alternativa certa exige interpretar o símbolo do quebra-cabeça e o título.\n\n**Dados do INEP:** habilidade H21; dificílima (nota 670).",
        "Se houver alunos ou familiares autistas dispostos, convide-os a contar o que gostariam que os outros entendessem. Discuta o símbolo do quebra-cabeça e outros símbolos usados pela comunidade (como o infinito colorido).",
        "O número de diagnósticos de autismo cresceu no Brasil, e a Lei Berenice Piana (2012) garante direitos às pessoas com Transtorno do Espectro Autista.",
        recp("assaad45", "rafael45"),
        (MEM.format(n=45), ASS.format(n=45), "https://profrafaelteixeira.com.br/banco-de-questoes/enem-ppl-linguagens/2024/questao-45/")),
}

salvar(PROVA, F)

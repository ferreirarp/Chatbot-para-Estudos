#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D1_CD1"
POR = "Língua Portuguesa"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
TXT = "Estudo do texto"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
GRAM = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
EF = "Estudo das práticas corporais"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-1-03-11-2024-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2024"
PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D1_CD1.pdf"
ASS6 = "https://plataformaassaad.com.br/questao-06-caderno-azul-do-enem-2024/"

for n in range(6, 16):
    novo(f"pol{n}", f"Resolução comentada da questão {n} (caderno azul) - Poliedro Resolve", POL.format(n=n), "comentario")
novo("prova24_d1", "Caderno azul do 1º dia do ENEM 2024 (PDF oficial do INEP)", PDF, "dados")
novo("ass6", "Questão 6 do ENEM 2024: resolução comentada (caderno azul) - Plataforma Assaad", ASS6, "comentario")
novo("variacao", "Variação linguística", "https://pt.wikipedia.org/wiki/Varia%C3%A7%C3%A3o_lingu%C3%ADstica", "wikipedia")
novo("preconceito_ling", "Preconceito linguístico", "https://pt.wikipedia.org/wiki/Preconceito_lingu%C3%ADstico", "wikipedia")
novo("paralimpicos", "Jogos Paralímpicos", "https://pt.wikipedia.org/wiki/Jogos_Paraol%C3%ADmpicos", "wikipedia")
novo("brasil_paralimp", "Brasil nos Jogos Paralímpicos", "https://pt.wikipedia.org/wiki/Brasil_nos_Jogos_Paral%C3%ADmpicos", "wikipedia")
novo("cavaquinho", "Cavaquinho", "https://pt.wikipedia.org/wiki/Cavaquinho", "wikipedia")
novo("ukulele", "Ukulele", "https://pt.wikipedia.org/wiki/Ukulele", "wikipedia")
novo("naomi_osaka", "Naomi Osaka", "https://pt.wikipedia.org/wiki/Naomi_Osaka", "wikipedia")
novo("podcast", "Podcast", "https://pt.wikipedia.org/wiki/Podcast", "wikipedia")
novo("bechara", "Evanildo Bechara", "https://pt.wikipedia.org/wiki/Evanildo_Bechara", "wikipedia")
novo("pobreza_menstrual", "Pobreza menstrual", "https://pt.wikipedia.org/wiki/Pobreza_menstrual", "wikipedia")
novo("telemedicina", "Telemedicina", "https://pt.wikipedia.org/wiki/Telemedicina", "wikipedia")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {nivel} (nota equivalente {nota}).{extra}"


def pol(n):
    return POL.format(n=n)


F = {
    "6": mc(
        "Reportagem sobre duas iniciativas do Amazonas:\n- o livro **Amazonês: expressões e termos usados no Amazonas**, de um linguista da Ufam, com cerca de 1.100 expressões do falar local (o português \"caboco\"), feito em dez anos com o objetivo de **registrar a linguagem**;\n- a coleção de camisetas **Caboquês Ilustrado**, de um designer, com expressões como \"Leseira Baré\" e \"Xibata no Balde\", criada para \"resgatar o **orgulho** do povo manauara, do povo do Norte\".\n\nA pergunta: o que as duas iniciativas têm em comum?",
        "O livro registra o vocabulário regional; as camisetas o estampam com humor e orgulho. As duas tratam o jeito de falar do amazonense como um **patrimônio** que merece ser guardado e mostrado. Elas **valorizam o repertório linguístico do povo do Amazonas**. Resposta **E**.",
        {"A": "As camisetas são um produto, mas o texto não as recomenda como compra; o foco é a linguagem que elas exibem.",
         "B": "O texto cita que o português \"caboco\" difere do \"mineiro\" ou do \"gaúcho\", mas as iniciativas não comparam falares: elas **registram e celebram** o falar local.",
         "C": "Só o livro foi feito por pesquisador; as camisetas são de um designer. O ponto comum não é homenagear pesquisadores.",
         "D": "O bom humor aparece nas camisetas, mas não no livro. O que une os dois é a **linguagem**, não a descontração."},
        "Em questões que pedem o ponto comum entre duas iniciativas, elimine as alternativas que valem para **só uma** delas (humor: só camisetas; pesquisador: só livro).",
        [rec("pol6", "analise", "Poliedro Resolve"), rec("ass6", "correta", "Plataforma Assaad"), rec("variacao", "B")],
        [cl(POR, ASP, CTX, "Variação regional: o falar amazonense como patrimônio"),
         cl(POR, TXT, "modos de organização da composição textual", "Reportagem que apresenta duas iniciativas com tema comum")],
        "**Objetivo:** reconhecer a valorização da variação linguística regional (H20: identidade linguística).\n\n**O que facilita:** as falas dos autores são explícitas (\"registrar a linguagem\", \"resgatar o orgulho\").\n\n**O que dificulta:** B usa um trecho real do texto; é preciso perceber que a comparação com outros falares é secundária.\n\n" + inep("H20", "fácil", 518),
        "Peça que a turma monte um pequeno \"dicionário\" das expressões da própria cidade ou bairro, com exemplos de uso. Depois, compare com o *Amazonês* e discuta por que registrar falares regionais é importante.",
        "Produtos com expressões regionais (camisetas, canecas, perfis em redes sociais) viraram uma forma popular de afirmar identidade local em várias regiões do Brasil.",
        recp("pol6", "ass6", "variacao"),
        (pol(6), ASS6, PDF)),
    "7": mc(
        "O texto, do site do Comitê Paralímpico Brasileiro, traz três minibiografias de atletas que **trocaram de modalidade**:\n- **Jane Karla** (poliomielite na infância): saiu do tênis de mesa para o tiro com arco e ganhou ouro no Parapan de Toronto 2015;\n- **Elizabeth Gomes** (esclerose múltipla): passou do basquete em cadeira de rodas ao atletismo e foi campeã mundial no lançamento de disco em 2019, com recorde mundial;\n- **Silvana Fernandes** (malformação no braço): do lançamento de dardo ao parataekwondo, ouro no Parapan de Lima 2019.\n\nA pergunta: qual o propósito do conjunto de minibiografias?",
        "Cada texto conta de onde a atleta veio, como mudou de esporte e que **conquistas** obteve. O conjunto serve para **destacar a trajetória profissional de atletas paralímpicas brasileiras**. Resposta **C**.",
        {"A": "Não há nada sobre treinos (horários, exercícios); o texto fala de mudanças de modalidade e medalhas.",
         "B": "As atletas são de esportes diferentes; o texto não compara resultados entre elas.",
         "D": "O texto não diz quais esportes são mais adequados à adaptação; mostra só escolhas pessoais.",
         "E": "Pode até inspirar, mas não há convite ou chamada à participação feminina; o gênero é informativo."},
        "Para achar o propósito de um texto, observe o que se **repete** em todas as partes. Aqui: deficiência → troca de esporte → conquista. É a trajetória.",
        [rec("pol7", "analise", "Poliedro Resolve"), rec("brasil_paralimp", "correta"), rec("paralimpicos", "enunciado")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Minibiografias de atletas paralímpicas"),
         cl("Educação Física", EF, "o esporte", "Esporte paralímpico e troca de modalidade")],
        "**Objetivo:** reconhecer a finalidade de um gênero textual (minibiografia) (H3).\n\n**O que facilita:** o título já diz \"conheça histórias de atletas\".\n\n**O que dificulta:** quase nada; questão facílima segundo o INEP.\n\n" + inep("H3", "facílima", 465),
        "Peça que cada aluno escreva a minibiografia de um atleta paralímpico brasileiro, seguindo a mesma estrutura do texto (origem, deficiência, modalidade, conquistas).",
        "O Brasil costuma ficar entre os países com mais medalhas nos Jogos Paralímpicos, o que dá visibilidade ao esporte adaptado e a seus atletas.",
        recp("pol7", "brasil_paralimp"),
        (pol(7), PDF)),
    "8": mc(
        "O texto conta a história de uma família de instrumentos de corda:\n- o **cavaquinho** nasce como instrumento popular no **Minho** (norte de Portugal);\n- chega ao **Brasil**, onde o modelo é **maior** e tem caixa de ressonância mais funda;\n- na **Madeira**, há o **machete** (ou braguinha), parecido com o cavaquinho minhoto;\n- o **ukulele** surge no século XIX no **Havaí**, a partir do braguinha e do rajão levados por imigrantes madeirenses.\n\nA pergunta: o que essas práticas musicais mostram sobre os instrumentos?",
        "O mesmo instrumento de origem viajou e, em cada lugar, ganhou **tamanho, nome e uso diferentes**: virou cavaquinho brasileiro, machete madeirense, ukulele havaiano. Os instrumentos **adaptam suas características a cada cultura, assumindo nova identidade**. Resposta **B**.",
        {"A": "O texto não fala de matéria-prima (madeira, cordas) nem de dependência da Europa.",
         "C": "O texto fala de origens portuguesas desses instrumentos, mas não diz que Portugal \"inventou\" os cordófonos dedilhados nem que domina essa invenção.",
         "D": "Não há dominação nem choque: os instrumentos foram levados por **imigrantes** e incorporados pelas culturas locais.",
         "E": "É o contrário: os nomes **mudam** (cavaquinho, machete, braguinha, ukulele) e as formas também (o modelo brasileiro é maior)."},
        "Quando o texto descreve algo que passa por vários lugares, procure as **mudanças** em cada etapa. Aqui, tamanho e nome mudam: sinal de adaptação.",
        [rec("pol8", "analise", "Poliedro Resolve"), rec("cavaquinho", "enunciado"), rec("ukulele", "correta")],
        [cl("Artes", "Produção e recepção de textos artísticos", "Música", "Cavaquinho, machete e ukulele: circulação de instrumentos"),
         cl("Artes", "Produção e recepção de textos artísticos", "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Adaptação cultural de instrumentos pela migração")],
        "**Objetivo:** reconhecer a música como manifestação cultural que se transforma ao circular (H14).\n\n**O que facilita:** o texto descreve claramente as diferenças entre os instrumentos.\n\n**O que dificulta:** C e D mencionam Portugal e podem atrair quem pensa em colonização sem ler o texto com atenção.\n\n" + inep("H14", "facílima", 499),
        "Leve áudios de cavaquinho (choro, samba), machete e ukulele e peça que a turma compare timbre e repertório. Mostre no mapa o caminho Minho → Madeira → Havaí → Brasil.",
        "O ukulele ficou muito popular entre jovens nas redes sociais e em escolas de música, muitas vezes sem que se saiba de sua origem portuguesa.",
        recp("pol8", "cavaquinho", "ukulele"),
        (pol(8), PDF)),
    "9": mc(
        "O texto fala de **saúde mental no esporte**. Cita três casos: a tenista **Naomi Osaka**, que deixou Roland Garros em 2021 por crises de ansiedade ligadas aos grandes eventos, à fama aos 23 anos e ao \"peso de parte da imprensa\"; o tenista **Nick Kyrgios**, com depressão causada pelo \"ritmo avassalador\" do circuito; e o jogador de basquete **Kevin Love**, com ansiedade e depressão. Conclui que a rotina é desgastante e que a imprensa trata atletas como heróis de corpo indestrutível, mas \"a mente é o ponto fraco\".\n\nA pergunta: a que estão relacionadas as causas do desequilíbrio?",
        "As causas citadas são: grandes eventos, ritmo do circuito, fama e **imprensa**. Ou seja, **pressões constantes dos eventos e da mídia**. Resposta **E**.",
        {"A": "Os atletas são de países diferentes, mas o texto não liga a nacionalidade aos problemas.",
         "B": "As modalidades são diferentes (tênis e basquete), e mesmo assim os problemas são parecidos; a modalidade não é a causa.",
         "C": "A idade é citada (23 e 25 anos), mas o texto não diz que a faixa etária causa os problemas.",
         "D": "A visão heroica do atleta aparece no fim do texto, mas como **parte da pressão da imprensa**. Sozinha, D é mais restrita que E, que reúne eventos e mídia, as causas citadas em todos os casos."},
        "Grife no texto as palavras ligadas a causa (\"porque\", \"provocadas por\", \"causada pelo\"). É ali que estão as respostas para perguntas sobre causas.",
        [rec("pol9", "analise", "Poliedro Resolve"), rec("naomi_osaka", "enunciado"), rec("prova24_d1", "enunciado")],
        [cl("Educação Física", EF, "exercício físico e saúde", "Saúde mental de atletas de alto rendimento"),
         cl("Educação Física", EF, "o esporte", "Pressão da mídia e dos grandes eventos sobre atletas")],
        "**Objetivo:** relacionar a prática esportiva de alto rendimento a efeitos na saúde (H10).\n\n**O que facilita:** as causas estão ditas com todas as letras.\n\n**O que dificulta:** D usa uma ideia presente no texto; o aluno precisa ver que ela é parte de algo maior.\n\n" + inep("H10", "facílima", 452),
        "Debata com a turma: o que muda quando um atleta famoso fala abertamente de ansiedade ou depressão? Relacione com a pressão de provas e redes sociais na vida dos estudantes.",
        "Depois de casos como o de Osaka e o da ginasta Simone Biles nos Jogos de Tóquio, a saúde mental de atletas virou pauta de federações e comitês olímpicos.",
        recp("pol9", "naomi_osaka"),
        (pol(9), PDF)),
    "10": mc(
        "Crônica de **Antonio Prata** (*Folha de S.Paulo*) sobre podcasts. O autor diz que o podcast **não** é o renascimento do rádio: está mais perto do **ensaio literário**. Diz também que podcasts são o oposto (\"antípodas\") das redes sociais: elas dispersam e desinformam; os podcasts permitem **imersão, concentração, aprendizado**. Exemplos com humor: lavando louça ou no trânsito, ele aprende sobre bonobos e gorilas ou chega ao aeroporto \"PhD em reforma tributária\".\n\nA pergunta: segundo o texto, o que o podcast faz?",
        "O argumento central é que o podcast **ensina**: o autor aprende sobre animais e sobre economia enquanto faz outras coisas. O podcast **propicia divulgação de conhecimento para seus usuários**. Resposta **C**.",
        {"A": "É o contrário: quem dispersa são as **redes sociais**; o podcast permite concentração.",
         "B": "O autor diz que o podcast **não** tem a ver com programas de ondas curtas, médias ou longas.",
         "D": "O texto opõe podcasts e redes sociais (\"antípodas\"); eles não são semelhantes.",
         "E": "O autor rejeita a ideia de que o podcast seja o renascimento (ou evolução) do rádio."},
        "Em textos que refutam uma ideia (\"já ouvi gente falando que...\"), cuidado: as alternativas costumam repetir a opinião **rejeitada** pelo autor. Separe o que ele nega do que ele defende.",
        [rec("pol10", "analise", "Poliedro Resolve"), rec("podcast", "enunciado"), rec("prova24_d1", "enunciado")],
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Crônica que opõe podcasts a rádio e redes sociais"),
         cl(POR, DIG, "a função social das novas tecnologias", "Podcast como meio de aprendizado")],
        "**Objetivo:** reconhecer a posição do autor sobre uma tecnologia de comunicação (H29).\n\n**O que facilita:** os contrastes são diretos (\"antípodas\", \"não tem nada a ver\").\n\n**O que dificulta:** A, B, D e E repetem ideias que aparecem no texto, mas que o autor **refuta**.\n\n" + inep("H29", "fácil", 531),
        "Peça que os alunos escutem um episódio curto de podcast de divulgação científica e escrevam uma crônica, como a de Prata, contando o que aprenderam e em que situação.",
        "Os podcasts se consolidaram no Brasil, com programas de notícias, ciência e história entre os mais ouvidos; o debate sobre desinformação nas redes sociais segue atual.",
        recp("pol10", "podcast"),
        (pol(10), PDF)),
    "11": mc(
        "Perfil do filólogo **Evanildo Bechara**, da Academia Brasileira de Letras, aos 95 anos. O texto diz que a idade acentuou seu lado \"cientista\" e professoral e que ele \"adota um **tom técnico** na conversa até mesmo diante das perguntas mais pessoais\". Exemplos: perguntado sobre leitura preferida, responde que sua leitura se divide em \"científica e literária, estabelecendo uma **relação de causa e efeito** entre elas\"; ouvindo o GPS dizer radar \"reportado\", comenta: \"Esse 'reportado' é uma **importação**, né?\".\n\nA pergunta: as falas de Bechara representam que variedade linguística?",
        "As falas trazem termos e raciocínios da **área de trabalho** de Bechara, a filologia: classificar leituras, falar em causa e efeito, identificar um estrangeirismo como \"importação\". O próprio texto diz que ele usa um tom **técnico**. É a variedade **ocupacional**, ligada à profissão. Resposta **E**.",
        {"A": "A variação situacional depende da **situação** (formal ou informal). Aqui, Bechara usa o tom técnico **mesmo em conversas informais** (uma carona, uma pergunta pessoal), o que mostra que o traço vem da profissão, não da situação.",
         "B": "Bechara é pernambucano, mas o texto não mostra nenhuma marca regional (sotaque, vocabulário típico) nas falas.",
         "C": "Ter formação alta não implica linguagem rebuscada; as falas são simples e diretas (\"né?\"), só que técnicas.",
         "D": "A idade é citada, mas as falas não têm gírias ou termos de uma geração; os termos são da área científica."},
        "Variedade **ocupacional** (ou técnica, jargão) = vocabulário de uma profissão. **Situacional** = ajuste à situação. Para separar, pergunte: a pessoa fala assim por causa do **contexto** ou por causa do **ofício**?",
        [rec("pol11", "analise", "Poliedro Resolve"), rec("variacao", "correta"), rec("bechara", "enunciado")],
        [cl(POR, ASP, CTX, "Variação ocupacional (jargão técnico) nas falas de um filólogo"),
         cl(POR, GRAM, "Semântica e sentido das palavras", "Estrangeirismo (\"reportado\") comentado como importação")],
        "**Objetivo:** identificar tipos de variação linguística (H26).\n\n**O que facilita:** o texto diz \"tom técnico\".\n\n**O que dificulta:** A é muito atraente, porque Bechara é da ABL e fala de modo cuidado; o aluno precisa perceber que o tom técnico aparece em **qualquer** situação. Questão dificílima segundo o INEP.\n\n**Armadilha principal:** confundir \"linguagem formal\" (situacional, A) com \"linguagem técnica\" (ocupacional, E).\n\n" + inep("H26", "dificílima", 693),
        "Monte um quadro com os tipos de variação (regional, social, histórica, situacional, ocupacional) e peça exemplos de cada um retirados de séries, músicas e conversas da família. Discuta onde há sobreposição.",
        "Estrangeirismos como \"reportar\" (do inglês *to report*) se espalham com aplicativos e tecnologia, e o debate sobre empréstimos linguísticos aparece com frequência na imprensa.",
        recp("pol11", "variacao", "bechara"),
        (pol(11), PDF)),
    "12": mc(
        "O texto trata da **Língua da Tabatinga**, falada em Bom Despacho (MG). Por muito tempo ela foi **estigmatizada** por ser falada por meninos pobres da periferia (era conhecida como \"língua dos engraxates\"). Na origem, foi usada por **negros escravizados** como \"língua secreta\" para trocar informações e planejar fugas. Segundo documento do Iphan (2011), os falantes têm hoje forte consciência da **descendência africana** e da importância de preservar \"a fala que os identifica\"; ao se identificarem com a origem afro-brasileira, veem a língua como **legado** e a transmitem às novas gerações. A maior parte dos falantes tem entre 21 e 60 anos.\n\nA pergunta: por que a Língua da Tabatinga tem sido preservada?",
        "O texto diz que a mudança de compreensão envolve **pertencimento**: o falante se reconhece afrodescendente, vê a língua como herança e cuida de passá-la adiante. A língua é preservada porque o **sentimento de identidade linguística tem se consolidado**. Resposta **D**.",
        {"A": "O texto não fala em escrita; não há registro da passagem do oral ao escrito.",
         "B": "O texto não diz que os falantes mudaram de classe social; o que mudou foi a **forma como eles veem a própria língua**.",
         "C": "A função **mudou**: de código secreto para fugas, a língua passou a ser marca de identidade.",
         "E": "A faixa de 21 a 60 anos é ampla; o texto informa a concentração de falantes, mas não a apresenta como motivo da preservação."},
        "Procure a frase que explica a **causa**: \"à medida que o falante [...] se identifica com a origem afro-brasileira, ele passa a ver essa língua como um legado\". Identidade é a palavra-chave.",
        [rec("pol12", "analise", "Poliedro Resolve"), rec("preconceito_ling", "enunciado"), rec("variacao", "correta")],
        [cl(POR, ASP, CTX, "Língua da Tabatinga: identidade afro-brasileira e preservação"),
         cl("Sociologia", "Sociologia: conceitos e temas (complemento)", "Relações étnico-raciais", "Herança africana na linguagem")],
        "**Objetivo:** reconhecer a língua como elemento de identidade de um grupo (H20).\n\n**O que facilita:** o trecho \"fala que os identifica\" e a ideia de \"legado\".\n\n**O que dificulta:** C confunde quem não percebe que a função da língua mudou com o tempo.\n\n" + inep("H20", "fácil", 532),
        "Apresente outras falas de origem africana no Brasil (como as de comunidades quilombolas) e o vocabulário de origem banta no português (palavras como *caçula*, *moleque*, *quitanda*). Discuta estigma e valorização.",
        "Registros do Iphan e de universidades sobre línguas e falares de comunidades afro-brasileiras fazem parte do debate sobre patrimônio imaterial e educação das relações étnico-raciais.",
        recp("pol12", "variacao"),
        (pol(12), PDF)),
    "13": mc(
        "Texto do site do Senado sobre a **pobreza menstrual**. As adolescentes são as mais vulneráveis: não sabem da importância da higiene menstrual e dependem da família para comprar absorventes, que viram \"supérfluo\". Isso afeta o desempenho escolar. Traz dados: segundo a PNS/IBGE, 2,88% das meninas de 10 a 19 anos que deixaram de fazer alguma atividade por problemas de saúde citaram problemas menstruais (contra 2,55% por gravidez e parto); segundo a ONU, 1 em cada 10 meninas no mundo falta às aulas na menstruação; no Brasil, 1 em cada 4 estudantes já faltou por falta de absorvente, perdendo até 45 dias de aula por ano.\n\nA pergunta: o texto tem função referencial porque cumpre que propósito?",
        "Função referencial é a que **informa**, com foco no assunto, em linguagem objetiva e com dados. O texto apresenta números de pesquisas para mostrar como a falta de absorvente prejudica estudos e oportunidades. Seu propósito é **informar o leitor sobre o impacto da pobreza menstrual na vida das mulheres**. Resposta **D**.",
        {"A": "O texto descreve o problema, mas não sugere soluções (como distribuição de absorventes).",
         "B": "A gravidez aparece só como termo de comparação estatística (2,55% contra 2,88%); não é o propósito do texto.",
         "C": "O texto fala de desigualdade de oportunidades entre gêneros, mas não compara notas ou desempenho de homens e mulheres.",
         "E": "Orientar o público seria a função **conativa/apelativa** (com verbos no imperativo, por exemplo). O texto não dá instruções de autocuidado."},
        "Funções da linguagem: **referencial** = informar sobre o assunto; **conativa** = convencer ou orientar o leitor; **emotiva** = expressar sentimentos de quem fala. Dados e números são marca forte da referencial.",
        [rec("pol13", "analise", "Poliedro Resolve"), rec("pobreza_menstrual", "enunciado"), rec("prova24_d1", "enunciado")],
        [cl(POR, FUN, "Funções da linguagem", "Função referencial em texto informativo com dados"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Texto informativo sobre pobreza menstrual")],
        "**Objetivo:** reconhecer a função referencial e o propósito do texto (H19).\n\n**O que facilita:** o próprio enunciado já diz que a função é referencial; basta escolher o propósito informativo.\n\n**O que dificulta:** E pode atrair quem associa o tema a cuidado com a saúde.\n\n" + inep("H19", "facílima", 496),
        "Dê à turma o mesmo tema em três textos: uma notícia (referencial), uma campanha (conativa) e um depoimento (emotiva). Peça que identifiquem as marcas linguísticas de cada função.",
        "O Brasil passou a ter política pública de distribuição gratuita de absorventes a estudantes e pessoas em vulnerabilidade, e o tema aparece em debates sobre permanência escolar.",
        recp("pol13", "pobreza_menstrual"),
        (pol(13), PDF)),
    "14": mc(
        "O texto, de um jornal de São Luís, fala do **\"maranhês\"**, o modo de falar do Maranhão, que inspira podcasts, blogs e produtos. Um fotógrafo maranhense que mora há 16 anos no Rio conta: na primeira vez numa padaria carioca, pediu \"3 reais de **pães misturados**\"; as pessoas estranharam, e o atendente explicou que no Rio se diz **pão francês e suíço**. Depois foi a vez dele explicar os pães \"massa grossa e massa fina\".\n\nA pergunta: o que essa vivência evidencia sobre as variedades linguísticas?",
        "O mesmo produto tem **nomes diferentes** no Maranhão e no Rio, e os dois são português do Brasil. O episódio mostra que a língua do país é formada por muitas variedades regionais. As variedades **são constitutivas do português brasileiro**. Resposta **C**.",
        {"A": "Houve um estranhamento, mas o atendente **entendeu e explicou**, e depois o fotógrafo também explicou os termos dele. A comunicação não foi impedida.",
         "B": "O texto mostra o maranhês com carinho, mas a pergunta é sobre as variedades em geral; dizer que elas \"enaltecem\" um falar não descreve o que o episódio mostra.",
         "D": "O \"dicionário\" do perfil é uma brincadeira; o texto não diz que as variedades **exigem** dicionarização.",
         "E": "O episódio acontece numa padaria, mas variedades regionais aparecem em qualquer situação, formal ou informal."},
        "Perguntas sobre variação costumam ter alternativas com palavras absolutas como **impedem**, **exigem**, **restritas**. Desconfie delas: a variação é natural e não bloqueia a comunicação.",
        [rec("pol14", "analise", "Poliedro Resolve"), rec("variacao", "correta"), rec("preconceito_ling", "A")],
        [cl(POR, ASP, CTX, "Variação regional do léxico: \"pão misturado\" × \"pão francês\""),
         cl(POR, GRAM, "Semântica e sentido das palavras", "Nomes regionais diferentes para o mesmo objeto")],
        "**Objetivo:** reconhecer a variação regional como parte da língua (H25).\n\n**O que facilita:** o caso é concreto e bem-humorado.\n\n**O que dificulta:** A atrai quem vê o estranhamento como falha de comunicação; B atrai quem foca no orgulho maranhense.\n\n" + inep("H25", "mediana", 609),
        "Faça um levantamento na turma: como cada família chama o pão francês, a mandioca, o semáforo? Monte um mapa da sala com as variantes e compare com mapas de atlas linguísticos.",
        "Perfis e vídeos sobre \"como se fala em cada estado\" são populares nas redes e ajudam a discutir variação e preconceito linguístico.",
        recp("pol14", "variacao"),
        (pol(14), PDF)),
    "15": mc(
        "Artigo de opinião (*Correio Braziliense*) sobre **telemedicina**. Diz que ela traz benefícios, como ampliar o acesso à assistência e otimizar recursos. Cita a Estratégia de Saúde Digital do governo e um projeto de lei sobre prontuário eletrônico unificado. Depois pondera: nem todos estão preparados. Um dos principais benefícios é **superar barreiras geográficas**, levando atendimento a pacientes de **áreas remotas ou carentes** de especialidades (os \"vazios assistenciais\"). Mas nem todos têm aparelhos, internet confiável ou letramento digital, nem mesmo os profissionais.\n\nA pergunta: que benefício da telemedicina o texto ressalta?",
        "O texto diz com todas as letras: \"um dos principais benefícios [...] é a capacidade de superar barreiras geográficas, proporcionando acesso [...] para pacientes que residem em áreas remotas e/ou carentes\". Ou seja, **oportunizar o acesso a atendimento médico a pacientes de áreas periféricas**. Resposta **B**.",
        {"A": "O prontuário único é um **projeto de lei em discussão**, não um benefício que a telemedicina já oferece.",
         "C": "A telemedicina não fornece aparelhos; a falta deles é justamente apontada como **problema**.",
         "D": "O texto fala em troca de informações entre pontos da rede de saúde, mas não em interação entre especialidades médicas como benefício.",
         "E": "É o contrário: muitos profissionais **não** têm estrutura para o trabalho remoto, segundo o texto."},
        "Quando a pergunta cita uma expressão do texto (\"um dos benefícios\"), procure a mesma expressão no texto. A resposta costuma estar na frase em que ela aparece.",
        [rec("pol15", "analise", "Poliedro Resolve"), rec("telemedicina", "enunciado"), rec("prova24_d1", "enunciado")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Telemedicina e acesso à saúde em áreas remotas"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Benefícios e limites da telemedicina")],
        "**Objetivo:** reconhecer, num texto argumentativo, o benefício social de uma tecnologia (H30).\n\n**O que facilita:** a resposta está quase literal no texto.\n\n**O que dificulta:** A, C e E usam elementos do texto que são projetos ou **problemas**, não benefícios.\n\n" + inep("H30", "fácil", 550),
        "Organize um debate: a telemedicina reduz ou aumenta desigualdades? Use os argumentos do texto (acesso × falta de internet e letramento digital).",
        "A telemedicina ganhou força no Brasil durante a pandemia e foi regulamentada por lei. O acesso desigual à internet de qualidade segue como obstáculo em áreas rurais e periferias.",
        recp("pol15", "telemedicina"),
        (pol(15), PDF)),
}

if __name__ == "__main__":
    salvar(PROVA, F)

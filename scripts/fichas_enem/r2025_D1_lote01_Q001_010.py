#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 1 a 10 (inglês e espanhol 1-5)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D1_CD1"
ING, ESP, POR = "Língua Inglesa", "Língua Espanhola", "Língua Portuguesa"
LE = "Língua estrangeira: leitura e gramática (complemento)"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASS_LE = "https://plataformaassaad.com.br/questao-{n:02d}-{lg}-caderno-azul-enem-2025-dia-1/"
ASS = "https://plataformaassaad.com.br/questao-{n:02d}-caderno-azul-enem-2025-dia-1/"
TM = "https://www.todamateria.com.br/prova-de-linguagens-e-ciencias-humanas-enem-2025-com-gabarito-explicado/"
PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2025_PV_impresso_D1_CD1.pdf"
DESC8 = "https://descomplica.com.br/gabarito-enem/questoes/2025/primeiro-dia/nesse-texto-o-que-caracteriza-escrita-de-proprio-punho-e-letra-manuscrita/"

for lg, nome in (("ingles", "inglês"), ("espanhol", "espanhol")):
    for n in range(1, 6):
        novo(f"ass{n}{lg[:2]}", f"Resolução comentada da questão {n} ({nome}, caderno azul)", ASS_LE.format(n=n, lg=lg), "comentario")
for n in range(6, 11):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (caderno azul)", ASS.format(n=n), "comentario")
novo("tm_d1", "Prova de Linguagens e Ciências Humanas do ENEM 2025 com gabarito explicado (Toda Matéria)", TM, "comentario")
novo("prova_d1", "Caderno azul do 1º dia do ENEM 2025 (PDF oficial do INEP)", PDF, "dados")
novo("desc8", "Comentário da questão 8 (prova azul)", DESC8, "comentario")
novo("apropriacao", "Apropriação cultural", "https://pt.wikipedia.org/wiki/Apropria%C3%A7%C3%A3o_cultural", "wikipedia")
novo("angela_davis", "Angela Davis", "https://pt.wikipedia.org/wiki/Angela_Davis", "wikipedia")
novo("harjo", "Joy Harjo", "https://pt.wikipedia.org/wiki/Joy_Harjo", "wikipedia")
novo("floco_neve", "Geração floco de neve", "https://pt.wikipedia.org/wiki/Gera%C3%A7%C3%A3o_floco_de_neve", "wikipedia")
novo("emprestimo", "Empréstimo (linguística)", "https://pt.wikipedia.org/wiki/Empr%C3%A9stimo_(lingu%C3%ADstica)", "wikipedia")
novo("silvio", "Silvio Rodríguez", "https://pt.wikipedia.org/wiki/Silvio_Rodr%C3%ADguez", "wikipedia")
novo("indicativo", "Modo indicativo (inclui o pretérito imperfeito)", "https://pt.wikipedia.org/wiki/Modo_indicativo", "wikipedia")
novo("andaluz", "Dialeto andaluz", "https://pt.wikipedia.org/wiki/Dialeto_andaluz", "wikipedia")
novo("alfa", "Geração Alfa", "https://pt.wikipedia.org/wiki/Gera%C3%A7%C3%A3o_Alfa", "wikipedia")
novo("cronica", "Crônica (gênero)", "https://pt.wikipedia.org/wiki/Cr%C3%B4nica_(g%C3%AAnero)", "wikipedia")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {nivel} (nota equivalente {nota}).{extra}"


F = {
    "1-ingles": mc(
        "O texto é uma reportagem do jornal *The Washington Post*. Ela conta a reação de **Glory Ames**, uma mulher indígena da reserva White Earth (EUA): as lojas de Halloween da cidade vendem fantasias de \"índio\", como a de \"pow wow princess\". O texto lembra que o debate sobre **racismo e apropriação cultural** já é antigo e cita uma foto no Instagram de uma menina fantasiada de indígena com uma bala na testa.\n\nA pergunta: qual é o **objetivo** do texto?",
        "O texto inteiro gira em torno de uma crítica: transformar elementos de um povo (roupas, rituais como o *pow wow*, símbolos) em **fantasia de festa**, sem respeito por quem vive essa cultura. A fala final de Ames resume: \"usam partes da nossa cultura, raça e religião em proveito próprio e ignoram as pessoas que vivem isso\". É **criticar a exploração indevida** da identidade indígena. Resposta **D**.",
        {"A": "A menina da foto estava **fantasiada**; a \"bala\" fazia parte da fantasia. O texto não relata violência real contra crianças.",
         "B": "O texto não descreve costumes indígenas; ele fala de **fantasias vendidas em lojas** e da reação a elas.",
         "C": "É o contrário: o texto mostra que o uso das vestimentas como fantasia **desrespeita** os povos originários.",
         "E": "Ames denunciou a foto à rede social, mas o texto não propõe ações de combate ao preconceito. Ele relata e critica."},
        "Em questões de \"objetivo do texto\", procure a **voz principal** e o tom. Aqui, palavras como *frustrated*, *even worse* e *racism* mostram crítica, não descrição neutra.",
        [rec("apropriacao", "correta"), rec("ass1in", "analise", "Plataforma Assaad"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(ING, LE, "Compreensão global do texto", "Objetivo de uma reportagem sobre fantasias de Halloween"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Apropriação cultural de elementos indígenas")],
        "**Objetivo:** identificar a finalidade de uma reportagem em inglês.\n\n**O que facilita:** vocabulário transparente (*racism*, *cultural appropriation*, *offensive costumes*) e o tom de indignação.\n\n**O que dificulta:** a imagem forte da menina \"com uma bala na testa\" pode levar à alternativa A para quem lê só pedaços do texto.\n\n" + inep("H7", "fácil", 540),
        "Mostre imagens de fantasias comerciais de \"índio\" e peça que a turma discuta a diferença entre **homenagem** e **apropriação**. Relacione com o Brasil: fantasias de \"índio\" no Carnaval e o debate sobre elas em escolas.",
        "O debate sobre fantasias que usam identidades étnicas aparece todo ano no Halloween (EUA) e no Carnaval (Brasil). Nos dois países, organizações indígenas pedem que símbolos sagrados, como cocares, não sejam usados como enfeite.",
        recp("apropriacao", "ass1in"),
        (ASS_LE.format(n=1, lg="ingles"), TM, PDF)),
    "2-ingles": mc(
        "O trecho é de uma palestra de 1971 da filósofa e ativista **Angela Davis**. Ela diz que, para ela, a filosofia só merece esse nome se for **relevante para os problemas humanos**, se ajudar a acabar com parte da miséria do mundo. Ela cita Sócrates (\"a filosofia deve nos ensinar a viver bem\") e diz que, hoje, viver bem significa se libertar da **pobreza, da necessidade econômica e da opressão mental**.\n\nA pergunta: qual é o objetivo da autora ao falar da filosofia?",
        "Davis quer **aproximar a filosofia dos problemas sociais**: pobreza, opressão, falta de liberdade. Para ela, uma filosofia que não ajuda a resolver isso não serve. Resposta **D**.",
        {"A": "Davis não critica a filosofia por tratar de poucos temas. Ela diz qual deve ser o **compromisso** da filosofia.",
         "B": "A autora quer justamente tirar a filosofia de um lugar só acadêmico e levá-la para a vida real.",
         "C": "Ela **concorda** com Sócrates e usa a frase dele como apoio (*a very profound statement*).",
         "E": "A filosofia não é culpada pela pobreza; para Davis, ela deve ajudar a **combater** a pobreza."},
        "Repare nos conectivos condicionais (*if it is not relevant... then it is not worth*): eles mostram a **condição** que a autora impõe à filosofia. É ali que está a ideia central.",
        [rec("angela_davis", "enunciado"), rec("ass2in", "analise", "Plataforma Assaad"), rec("tm_d1", "C", "Toda Matéria")],
        [cl(ING, LE, "Compreensão global do texto", "Ponto de vista de Angela Davis sobre a função da filosofia"),
         cl(ING, ARG, "formas de apresentação de diferentes pontos de vista", "Argumento por autoridade (Sócrates) a favor de uma filosofia engajada")],
        "**Objetivo:** reconhecer o ponto de vista de um texto opinativo em inglês.\n\n**O que facilita:** a tese aparece logo na primeira frase.\n\n**O que dificulta:** quem não percebe que a citação de Sócrates é usada como **apoio** pode marcar C.\n\n" + inep("H7", "mediana", 565),
        "Peça que os alunos escrevam, em uma frase, \"para que serve a filosofia\" na visão de Davis e comparem com a de outro filósofo estudado em sala. É uma boa ponte entre Inglês e Filosofia.",
        "Angela Davis é uma referência dos movimentos negro e feminista e já esteve no Brasil para palestras. Seu livro *Mulheres, raça e classe* é muito lido no país.",
        recp("angela_davis", "ass2in"),
        (ASS_LE.format(n=2, lg="ingles"), TM)),
    "3-ingles": mc(
        "O poema é de **Joy Harjo**, poeta estadunidense de origem indígena. Ele é construído como uma sequência de pedidos que começam com *Remember* (\"Lembre-se\"): do céu, das estrelas, da lua, do sol, do próprio nascimento, da terra (\"a terra cuja pele você é\"), das plantas e dos animais. No fim: \"você é todas as pessoas\", \"você é este universo e este universo é você\".\n\nA pergunta: o que o eu lírico ressalta?",
        "Os versos misturam o tempo todo o ser humano com a natureza: *the earth whose skin you are*, *we are earth*, *you are this universe and this universe is you*. O poema mostra que **ser humano e natureza estão ligados**, fazem parte do mesmo todo. Resposta **D**.",
        {"A": "Os astros aparecem, mas são só uma parte da lista; o poema não fala do poder deles.",
         "B": "Plantas e animais são citados com suas \"famílias e histórias\", mas o poema não explica a **origem** deles.",
         "C": "*Earth* aqui é a **terra-planeta e o solo** (\"terra vermelha, terra preta...\"), não a terra natal de uma pessoa.",
         "E": "O poema não opõe tempo real e tempo imaginário."},
        "Em poemas com repetição (*Remember...*), olhe para os **últimos versos**: eles costumam resumir a ideia que a lista foi construindo.",
        [rec("harjo", "enunciado"), rec("ass3in", "analise", "Plataforma Assaad"), rec("tm_d1", "C", "Toda Matéria")],
        [cl(ING, "Estudo do texto literário", "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Anáfora e visão integrada ser humano-natureza em poema de Joy Harjo"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Literatura indígena norte-americana")],
        "**Objetivo:** interpretar o tema de um poema em inglês.\n\n**O que facilita:** os versos finais são explícitos (*you are this universe*).\n\n**O que dificulta:** C atrai quem traduz *earth* como \"terra natal\".\n\n" + inep("H6", "mediana", 573),
        "Leia o poema em voz alta e peça que os alunos marquem todas as palavras ligadas à natureza. Depois compare com textos de autores indígenas brasileiros (Ailton Krenak, Daniel Munduruku) que também falam da terra como parte das pessoas.",
        "A visão de que humanidade e natureza não são separadas aparece com força nos debates sobre clima, como nas falas de lideranças indígenas em conferências da ONU sobre o clima.",
        recp("harjo", "ass3in"),
        (ASS_LE.format(n=3, lg="ingles"), TM)),
    "4-ingles": mc(
        "O texto, de um colunista do jornal *The Guardian*, diz que toda criança é especial, mas a maioria dos adultos não é, e a vida pode ser difícil e decepcionante. Esse choque explicaria a chamada **\"snowflake generation\"** (\"geração floco de neve\"): universitários tão **frágeis** que não aguentam ouvir ideias polêmicas em aula. O autor defende que a **resiliência** vem de fortalecer o ego, não de elogiar sem parar.\n\nA pergunta: para que a expressão é usada?",
        "Floco de neve é delicado e derrete com facilidade. A expressão descreve jovens **sensíveis demais**, que têm dificuldade de lidar com contrariedades, críticas e ideias opostas. O próprio texto explica: *so delicate they can't handle controversial ideas*. Resposta **E**.",
        {"A": "O texto não fala de obstáculos impostos **aos** universitários, e sim da dificuldade **deles** de lidar com ideias diferentes.",
         "B": "O autor critica justamente o excesso de mensagens de incentivo (\"você é especial\").",
         "C": "*Confronting catastrophe* aparece, mas o texto não estimula ações em emergências.",
         "D": "O problema descrito não é conflito entre pessoas, e sim fragilidade diante de ideias polêmicas."},
        "Quando o texto usa uma **metáfora** entre aspas, procure logo depois a explicação. Aqui ela vem na mesma frase: *who are so delicate...*",
        [rec("floco_neve", "correta"), rec("ass4in", "analise", "Plataforma Assaad"), rec("tm_d1", "B", "Toda Matéria")],
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Sentido da metáfora \"snowflake generation\""),
         cl(ING, "Estudo do texto", "modos de organização da composição textual", "Artigo de opinião: tese sobre resiliência")],
        "**Objetivo:** associar uma expressão ao sentido que ela tem no texto (H5: associar vocábulos e expressões ao tema).\n\n**O que facilita:** a explicação vem logo depois da expressão.\n\n**O que dificulta:** o texto é longo e opinativo; quem se perde pode marcar B, que reaproveita a ideia de \"mensagens\".\n\n" + inep("H5", "mediana", 577),
        "Peça que a turma pesquise outros rótulos de geração (millennials, geração Z, geração Alfa) e discuta: rótulos ajudam a entender ou criam estereótipos? Isso conversa com a questão 5 de espanhol.",
        "\"Floco de neve\" virou um termo usado como ofensa em debates políticos na internet. Vale discutir com os alunos o peso de rótulos pejorativos e o tema da saúde mental dos jovens.",
        recp("floco_neve", "ass4in"),
        (ASS_LE.format(n=4, lg="ingles"), TM)),
    "5-ingles": mc(
        "A foto mostra três copos de uma cafeteria, com tamanhos diferentes:\n- **16 onças** (o maior): \"What is sleep?\" (\"O que é sono?\");\n- **12 onças**: \"Slept 5-7 hours\" (dormiu de 5 a 7 horas);\n- **8 onças** (o menor): \"Slept 8-10 hours\" (dormiu de 8 a 10 horas).\n\nA pergunta: a que se refere \"What is sleep?\"?",
        "A brincadeira é: **quanto menos você dormiu, maior o copo de café** que vai precisar. Quem pergunta \"o que é sono?\" é alguém que **quase não dormiu** e nem lembra mais o que é isso. Resposta **A**.",
        {"B": "Os copos não incentivam a dormir melhor; eles brincam com quem dormiu pouco.",
         "C": "Não há menção a gastos nem a bebidas contra a insônia. Café, aliás, tira o sono.",
         "D": "O texto não trata de dependência. O humor está na relação \"pouco sono = copo grande\".",
         "E": "Café é uma bebida para **ficar acordado**, não para provocar o sono."},
        "Em textos com imagem, compare os **elementos entre si**: aqui, o tamanho do copo cresce enquanto as horas de sono diminuem. É essa relação que dá sentido à pergunta.",
        [rec("ass5in", "correta", "Plataforma Assaad"), rec("tm_d1", "E", "Toda Matéria"), rec("prova_d1", "enunciado")],
        [cl(ING, LE, "Compreensão global do texto", "Humor em texto verbo-visual: tamanho do copo × horas de sono"),
         cl(ING, ARG, "função sociocomunicativa do gênero", "Embalagem com mensagem publicitária bem-humorada")],
        "**Objetivo:** relacionar texto verbal e imagem para entender o humor.\n\n**O que facilita:** vocabulário simples e números.\n\n**O que dificulta:** quem lê só a pergunta \"What is sleep?\" sem olhar os outros copos pode pensar em E ou B.\n\n" + inep("H6", "fácil", 520),
        "Peça que os alunos criem, em inglês, rótulos para três tamanhos de um produto da cantina usando a mesma lógica de humor. Exercita comparativos e vocabulário do dia a dia.",
        "O sono insuficiente entre adolescentes é tema frequente de pesquisas em saúde. Uso de telas à noite e horários escolares cedo são fatores discutidos.",
        recp("ass5in"),
        (ASS_LE.format(n=5, lg="ingles"), "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2025/enem-dia-1-09-11-2025-dia-1-amarelo/questao-1-ingles-dia-1-amarelo-enem-2025", PDF)),
    "1-espanhol": mc(
        "O trecho é da canção *Polvorado*, do cantor espanhol Nacho Vegas. O eu poético pergunta ao **patrão**: onde está o nosso pão? Onde foi parar todo o dinheiro? Escondeu embaixo do colchão? Depois imita a fala de dois ricos que se gabam de ter quadros de pintores famosos (\"Eu tenho um Tàpies\", \"eu tenho um Antonio López\") e pergunta: qual dos dois sabe dizer **quantos mortos carrega nas costas**?\n\nA pergunta: o que o cantor faz nesse trecho?",
        "As perguntas são acusações: o patrão ficou com o dinheiro (\"nosso pão\"), esconde a riqueza e coleciona arte cara enquanto há \"mortos\" na conta dele. É uma **crítica à postura dos patrões** diante dos direitos e da vida dos trabalhadores. Resposta **B**.",
        {"A": "Os pintores são citados como **objetos de luxo** dos patrões; não há orgulho dos trabalhadores.",
         "C": "A canção denuncia, mas não apresenta propostas.",
         "D": "Não há diálogo horizontal (de igual para igual). O tom é de cobrança e acusação.",
         "E": "O ambiente de trabalho não é descrito; a crítica é à concentração de dinheiro e às mortes."},
        "Perguntas em sequência num poema costumam ser **retóricas**: não esperam resposta, servem para acusar ou fazer pensar.",
        [rec("ass1es", "analise", "Plataforma Assaad"), rec("tm_d1", "A", "Toda Matéria"), rec("prova_d1", "enunciado")],
        [cl(ESP, "Estudo do texto literário", "produção literária e processo social", "Canção de protesto: crítica aos patrões"),
         cl(ESP, LE, "Compreensão global do texto", "Perguntas retóricas como denúncia")],
        "**Objetivo:** interpretar a crítica social em letra de canção.\n\n**O que facilita:** palavras parecidas com o português (*patrón*, *dinero*, *muertos*).\n\n**O que dificulta:** quem não sabe que Tàpies e Antonio López são pintores pode não entender o contraste riqueza × mortes.\n\n" + inep("H6", "fácil", 539),
        "Compare a letra com canções brasileiras de crítica social. Peça que os alunos identifiquem quem fala, com quem fala e qual o tom em cada uma.",
        "Desigualdade de renda e segurança no trabalho seguem no centro do debate público, no Brasil e na Espanha. Acidentes de trabalho e jornadas longas são temas recorrentes no noticiário.",
        recp("ass1es"),
        (ASS_LE.format(n=1, lg="espanhol"), TM)),
    "2-espanhol": mc(
        "O texto conta a história da palavra **guagua**. Nas Ilhas Canárias (Espanha), ela quer dizer **ônibus** e parece ter vindo de **Cuba**, trazida por imigrantes canários que voltaram. Já no sul da América (Colômbia, Argentina, Peru, Chile), *guagua* quer dizer **bebê**, palavra vinda do quéchua (*wáwa*) ou, segundo alguns autores, do mapuche.\n\nA pergunta: o que o texto destaca ao contar essa trajetória?",
        "A palavra passou **de um lugar para outro** e de **línguas indígenas para o espanhol**: de Cuba para as Canárias, do quéchua ou mapuche para o espanhol da América do Sul. Isso é **empréstimo linguístico**: uma língua adota palavras de outra ou de outra variedade. O próprio título já avisa: \"as palavras também migram\". Resposta **A**.",
        {"B": "As autoridades de Lanzarote **pediram** à Real Academia Espanhola que incluísse *guagüismo*. O texto não diz que a palavra foi validada.",
         "C": "As línguas indígenas aparecem como **origem** da palavra, não em disputa com o espanhol.",
         "D": "O texto não valoriza uma língua contra a outra.",
         "E": "A origem é chamada de \"polêmica\", mas não há disputa entre povos."},
        "O **título** muitas vezes resume a ideia central. \"As palavras também migram\" já aponta para palavras que passam de uma língua ou região para outra.",
        [rec("emprestimo", "correta"), rec("ass2es", "analise", "Plataforma Assaad"), rec("tm_d1", "B", "Toda Matéria")],
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Empréstimo linguístico: guagua (ônibus/bebê)"),
         cl(ESP, LE, "Vocabulário e expressões em contexto", "Variação lexical entre Canárias, Caribe e América do Sul")],
        "**Objetivo:** reconhecer a diversidade linguística do espanhol e o fenômeno do empréstimo (H8: importância da produção cultural em língua estrangeira como representação da diversidade cultural e linguística).\n\n**O que facilita:** o título.\n\n**O que dificulta:** o texto é longo e cheio de nomes de lugares; B atrai quem se fixa no pedido à Real Academia.\n\n" + inep("H8", "difícil", 643),
        "Liste com a turma palavras do português vindas do tupi (abacaxi, pipoca, capivara) e de línguas africanas (caçula, moleque). Depois mostre que o espanhol tem o mesmo fenômeno, com o quéchua e o náuatle.",
        "O espanhol é a língua oficial de cerca de 20 países e tem muita variação de vocabulário. O mesmo objeto pode ter nomes diferentes de um país para outro, o que exige atenção de quem aprende a língua.",
        recp("emprestimo", "ass2es"),
        (ASS_LE.format(n=2, lg="espanhol"), TM)),
    "3-espanhol": mc(
        "A canção, do cubano **Silvio Rodríguez**, é um eu poético adulto lembrando a infância: quando era pequeno, tudo ficava perto, bastava uma subidinha para chegar ao céu, o sonho o levava aonde ele quisesse, ele ia ao rio mesmo sendo proibido. (*Vejigo* é uma palavra cubana para \"criança\".)\n\nA pergunta: que recurso marca a letra como **relato de memórias**?",
        "As ações da infância aparecem no **pretérito imperfeito**: *era, quedaba, bastaba, alcanzaba, quería, podía, iba, estaba, soñaba*. Esse tempo verbal indica algo **habitual ou contínuo no passado** (\"eu ia\", \"eu podia\"). É o tempo típico das lembranças. Resposta **D**.",
        {"A": "Os diminutivos (*chiquito, cerquita, subidita*) dão um tom afetivo e infantil, mas não são o que coloca o relato **no passado**.",
         "B": "Há descrição de paisagem (rio, palma, ceiba), mas isso não marca o tempo da lembrança.",
         "C": "As árvores citadas são da flora; e vocabulário regional não indica memória.",
         "E": "*Vejigo* é uma marca caribenha, mas mostra **de onde** o eu poético é, não que ele está lembrando."},
        "\"Memória\", \"lembrança\", \"costume no passado\" → pense em **pretérito imperfeito** (era, ia, podia). É assim em espanhol e em português.",
        [rec("indicativo", "correta"), rec("silvio", "enunciado"), rec("ass3es", "analise", "Plataforma Assaad")],
        [cl(ESP, LE, "Gramática em contexto", "Pretérito imperfeito do indicativo como marca de memória"),
         cl(ESP, "Estudo do texto literário", "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Letra de canção memorialística")],
        "**Objetivo:** relacionar um recurso gramatical ao efeito de sentido no texto.\n\n**O que facilita:** os verbos em *-aba* e *-ía* são parecidos com os do português.\n\n**O que dificulta:** os diminutivos chamam muita atenção e atraem para A; E atrai quem nota a palavra *vejigo*.\n\n" + inep("H7", "mediana", 602),
        "Peça que os alunos escrevam um parágrafo \"Quando eu era criança...\" em português e depois em espanhol. Eles vão perceber que usam naturalmente o imperfeito nas duas línguas.",
        "Silvio Rodríguez é um dos nomes da Nova Trova Cubana, movimento musical surgido após a Revolução Cubana, e suas canções são muito conhecidas na América Latina.",
        recp("silvio", "indicativo"),
        (ASS_LE.format(n=3, lg="espanhol"), TM)),
    "4-espanhol": mc(
        "A charge, publicada num portal do governo das Ilhas Canárias, mostra um diálogo. Alguém pergunta (em espanhol padrão): \"O que vocês vão fazer no colégio para o Dia da Paz?\". O garoto responde: *Vamo a sortá una paloma ahí* (\"vamos soltar uma pomba aí\"). \"E depois?\" *Yoquisé... luego vamo acogehla* (\"sei lá... depois vamos pegá-la\").\n\nA pergunta: como a charge representa a **diversidade linguística**?",
        "O garoto fala como se fala no dia a dia: *vamo* (sem o \"s\" final), *sortá* (\"soltar\", com troca de L por R e sem o R final), *yoquisé* (\"yo qué sé\" tudo junto), *acogehla* (\"a cogerla\", com o R pronunciado como uma aspiração). O desenhista **escreveu a fala do jeito que ela soa**: são **marcas da oralidade**. Resposta **D**.",
        {"A": "\"Vamos a + verbo\" indica futuro próximo, mas existe em qualquer variedade do espanhol; não é isso que marca a diversidade.",
         "B": "Não há expressão idiomática regional na fala; as marcas são de **pronúncia**.",
         "C": "*Luego* e *ahí* são advérbios comuns, usados por pessoas de qualquer idade.",
         "E": "Perguntas para um interlocutor existem em qualquer diálogo; não marcam diversidade linguística."},
        "Viu palavras \"escritas errado\" de propósito numa charge ou tirinha? Normalmente é a **fala** sendo representada na escrita: marcas de oralidade, de região ou de grupo social.",
        [rec("andaluz", "correta"), rec("ass4es", "analise", "Plataforma Assaad"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Variação fonética do espanhol representada na escrita"),
         cl(ESP, "Estudo do texto", "modos de organização da composição textual", "Charge: marcas de oralidade na fala da personagem")],
        "**Objetivo:** reconhecer variação linguística representada na escrita (H8).\n\n**O que facilita:** as grafias estranhas chamam atenção.\n\n**O que dificulta:** quem não conhece o espanhol oral pode achar que são erros de digitação ou gírias e marcar B ou C. É a questão de língua estrangeira **mais difícil** desta prova pela escala do INEP.\n\n**Contexto:** a queda do \"s\" final e a troca de L por R são traços conhecidos de falas do sul da Espanha e das Canárias.\n\n" + inep("H8", "dificílima", 680),
        "Mostre tirinhas brasileiras com fala regional escrita (como as do Chico Bento) e compare com a charge. Discuta: por que o autor escolhe escrever assim? O que isso diz sobre a personagem?",
        "O debate sobre preconceito linguístico também existe no mundo hispânico: falantes andaluzes e canários relatam ser corrigidos por \"falar errado\", embora sua variedade seja tão legítima quanto as outras.",
        recp("andaluz", "ass4es"),
        (ASS_LE.format(n=4, lg="espanhol"), TM)),
    "5-espanhol": mc(
        "O texto, da BBC Mundo, pergunta: o que é a **geração Alfa**? Ele diz que, antes, as gerações eram definidas por grandes fatos históricos; hoje, são definidas pelo **uso de uma tecnologia**. E afirma que a próxima geração vê o mundo **\"a través de una pantalla\"** (\"através de uma tela\"). A geração Alfa será a mais digital de todas e não terá contato com muitos aspectos do mundo analógico.\n\nA pergunta: que relação com o mundo a expressão mostra?",
        "Ver o mundo \"através de uma tela\" significa que tudo passa pelo celular, pelo tablet, pelo computador: informação, diversão, contato com outras pessoas. É uma relação de **dependência de recursos digitais**. Resposta **C**.",
        {"A": "O texto compara gerações, mas não fala de conflito entre idades.",
         "B": "Não se discute se a tecnologia dura pouco; o foco é o uso constante dela.",
         "D": "O texto diz que antes os acontecimentos sociais definiam as gerações; **hoje** isso mudou.",
         "E": "Não há indiferença aos fatos históricos; o texto só diz que eles deixaram de ser o critério para definir gerações."},
        "Traduza a expressão-chave literalmente e pense no que ela sugere: *a través de una pantalla* = o mundo chega **por meio** da tela.",
        [rec("alfa", "enunciado"), rec("ass5es", "analise", "Plataforma Assaad"), rec("tm_d1", "E", "Toda Matéria")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "\"A través de una pantalla\": relação mediada por telas"),
         cl(ESP, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Geração Alfa e tecnologia")],
        "**Objetivo:** associar uma expressão ao tema do texto (H5).\n\n**O que facilita:** *pantalla* e *tecnología* tornam o tema claro.\n\n**O que dificulta:** E atrai quem lê \"antes as gerações se definiam por fatos históricos\" como desinteresse por história.\n\n" + inep("H5", "fácil", 548),
        "Faça uma enquete rápida: quantas horas por dia a turma passa diante de telas? Depois discuta em espanhol frases simples como *Veo el mundo a través de...*",
        "Vários países passaram a restringir o uso de celulares nas escolas; no Brasil, uma lei de 2025 limitou o uso de celulares em escolas de educação básica.",
        recp("alfa", "ass5es"),
        (ASS_LE.format(n=5, lg="espanhol"), TM)),
    "6": mc(
        "As questões 6 a 10 usam a mesma crônica, \"De próprio punho\", de A. E. Ribeiro. A autora conta que escreve cada vez menos à mão, por causa dos teclados e das telas. Mas a letra dela continua aparecendo em lugares específicos: **bilhetes na porta da geladeira** para lembrar os outros moradores da casa e **post-its no escritório** para lembrar a si mesma de tarefas.\n\nA pergunta: o que a autora mostra sobre o **gênero bilhete**?",
        "Ela mostra que o bilhete tem **usos diferentes no dia a dia**: comunicar-se com quem mora com ela (na cozinha) e comunicar-se **consigo mesma** (no escritório), como lembrete de tarefas. Resposta **E**.",
        {"A": "Os bilhetes são informais (\"textinhos em garranchos\"); a autora não fala de formalidade.",
         "B": "A palavra \"ansiogênico\" aparece, mas ligada às **tarefas infinitas**, não à velocidade da comunicação.",
         "C": "A autora diz que é \"lacônica\" (curta) nos bilhetes do escritório, mas como escolha dela, não como uma obrigação.",
         "D": "Ela não questiona a escrita à mão; mostra onde ela continua sendo usada."},
        "Fique com o que a pergunta pede: \"no que diz respeito ao bilhete\". Procure no texto **só os trechos sobre bilhetes** e veja o que eles têm em comum.",
        [rec("ass6", "analise", "Plataforma Assaad"), rec("cronica", "dica"), rec("tm_d1", "C", "Toda Matéria")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Usos do bilhete no cotidiano"),
         cl(POR, "Estudo do texto", "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Escrita manuscrita na esfera privada")],
        "**Objetivo:** reconhecer as funções de um gênero (bilhete) a partir de uma crônica.\n\n**O que facilita:** a autora descreve os dois usos com detalhes.\n\n**O que dificulta:** B e C reaproveitam palavras do texto (\"ansiogênico\", \"lacônica\") fora do contexto.\n\n" + inep("H4", "fácil", 553),
        "Peça que os alunos tragam (ou fotografem) bilhetes e lembretes reais da casa deles. Classifiquem juntos: quem escreve, para quem, com que objetivo.",
        "Mesmo com aplicativos de mensagem, bilhetes e listas de papel continuam comuns. O ENEM, aliás, segue com a redação escrita à mão, como a própria autora lembra.",
        recp("ass6", "cronica"),
        (ASS.format(n=6), TM)),
    "7": mc(
        "Ainda sobre \"De próprio punho\": a autora parte de experiências **dela** (escrever no banco, os bilhetes da geladeira, os post-its) e, a partir delas, **reflete** sobre as mudanças da escrita na sociedade.\n\nA pergunta: o que caracteriza o texto como **crônica**?",
        "A crônica pega um fato do **cotidiano**, muitas vezes da vida do próprio autor, e faz dele ponto de partida para uma **reflexão** mais ampla, num tom leve e pessoal. É o que a autora faz: dos bilhetes dela, chega a uma ideia sobre a escrita hoje. Resposta **C**.",
        {"A": "A defesa de opinião sobre tema coletivo é marca do **artigo de opinião**. A crônica tem opinião, mas o centro é o olhar pessoal sobre o cotidiano.",
         "B": "Expor o uso de tecnologias seria papel de um texto **expositivo** ou reportagem.",
         "D": "Não há conversa direta com o leitor (\"você\", \"caro leitor\").",
         "E": "A ordem cronológica é típica da **narrativa** (conto, relato). A crônica aqui vai e volta entre lembranças e reflexões."},
        "Crônica = **cotidiano + olhar pessoal + reflexão**. Se a alternativa fala só em opinião, ou só em informação, desconfie.",
        [rec("cronica", "correta"), rec("ass7", "analise", "Plataforma Assaad"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Características da crônica"),
         cl(POR, "Estudo do texto", "modos de organização da composição textual", "Relato pessoal com reflexão")],
        "**Objetivo:** reconhecer as marcas do gênero crônica.\n\n**O que facilita:** o texto é claramente pessoal (\"Estranhei muito...\", \"minha letra\").\n\n**O que dificulta:** A é sedutora, porque a crônica também tem opinião.\n\n" + inep("H1", "mediana", 597),
        "Dê aos alunos três textos curtos sobre o mesmo tema (uma notícia, um artigo de opinião e uma crônica) e peça que identifiquem as diferenças. Depois cada um escreve uma crônica a partir de algo que aconteceu na semana.",
        "A crônica é um gênero muito ligado à imprensa brasileira e segue viva em jornais, revistas e blogs. Muitos cronistas publicam hoje em redes sociais.",
        recp("cronica", "ass7"),
        (ASS.format(n=7), TM)),
    "8": mc(
        "A autora diz que as mãos dela continuam escrevendo, só que agora no teclado e nas telas, e que **não expressam mais a letra dela**: no lugar aparecem \"Times New Roman, Arial, Calibri e mais uma centena de 'letras' à minha escolha\".\n\nA pergunta: se a escrita \"de próprio punho\" é marcada pela letra manuscrita, o que marca a escrita digital no texto?",
        "O contraste é **letra pessoal × letras prontas**. Na escrita digital, em vez da caligrafia de cada um, aparecem as **fontes tipográficas** do computador (Times New Roman, Arial, Calibri). Resposta **D**.",
        {"A": "A autora fala de várias tecnologias (lápis, caneta, giz, teclado), mas isso vale para os dois tipos de escrita, não marca só a digital.",
         "B": "O texto não fala de recursos novos sendo desenvolvidos.",
         "C": "As telas aparecem, mas a pergunta pede o que **ocupa o lugar da letra** manuscrita.",
         "E": "A delimitação de espaços (cozinha, escritório) é do **manuscrito**, não da escrita digital."},
        "Questões de comparação pedem o **par**: letra manuscrita ↔ ? Procure no texto o que aparece \"no lugar\" da letra.",
        [rec("desc8", "correta", "Descomplica"), rec("ass8", "analise", "Plataforma Assaad"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(POR, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Fontes tipográficas no lugar da letra manuscrita"),
         cl(POR, "Estudo do texto", "modos de organização da composição textual", "Contraste manuscrito × digital na crônica")],
        "**Objetivo:** identificar como o texto caracteriza a escrita digital (H29, ligada ao papel das tecnologias na comunicação).\n\n**O que facilita:** os nomes das fontes estão no texto.\n\n**O que dificulta:** A e C são verdadeiras sobre o mundo digital em geral, mas não respondem ao contraste pedido.\n\n" + inep("H29", "difícil", 634),
        "Mostre a mesma frase escrita à mão por três alunos e digitada em três fontes. Discuta: o que se perde e o que se ganha em cada caso?",
        "Estudos sobre escrita à mão e aprendizagem são frequentes; alguns países voltaram a valorizar a caligrafia nas escolas depois de anos de foco em telas.",
        recp("desc8", "ass8"),
        (DESC8, ASS.format(n=8), TM)),
    "9": mc(
        "No fim da crônica, a autora diz que as formas de escrever mudam, mas o resultado é um conjunto \"em que **nada dispensa nada**\". Ela tem bilhetes, uma gaveta de post-its e, ao mesmo tempo, quase tudo no cartório já é digital. Por isso, \"Do punho ao pixel\" não seria a frase certa; o certo seria \"**o punho e o pixel**\".\n\nA pergunta: o que ela conclui sobre as novas tecnologias de escrita?",
        "A autora conclui que as novas tecnologias **não substituem** as antigas: elas **convivem**. Cada uma fica com suas funções. \"Não adianta muito pensar sempre como se tudo fosse excludente.\" Resposta **C**.",
        {"A": "O texto não diz que as tecnologias \"evoluem para facilitar\"; fala que elas **se reposicionam**.",
         "B": "A autora lembra que há gente que não sabe escrever, mas não conclui que as tecnologias chegam a todas as realidades.",
         "D": "Agilidade na comunicação não é o ponto da conclusão.",
         "E": "O texto não explica em que contextos as tecnologias surgem."},
        "Para \"a autora conclui\", leia com atenção o **último parágrafo**. Aqui a conclusão está até numa frase de efeito: \"o punho e o pixel\".",
        [rec("ass9", "analise", "Plataforma Assaad"), rec("cronica", "dica"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(POR, "Estudo do texto", "modos de organização da composição textual", "Conclusão da crônica: coexistência de tecnologias de escrita"),
         cl(POR, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Escrita manuscrita e digital convivendo")],
        "**Objetivo:** identificar a conclusão do texto (H30, ligada ao uso das tecnologias e seus impactos).\n\n**O que facilita:** a frase final resume a tese.\n\n**O que dificulta:** A e D trazem ideias comuns sobre tecnologia (\"facilita\", \"mais rápido\"), que o aluno pode marcar sem voltar ao texto.\n\n" + inep("H30", "mediana", 612),
        "Peça que os alunos listem tecnologias \"antigas\" que convivem com as novas (rádio e podcast, livro e e-book, carta e e-mail) e discutam por que umas não acabaram com as outras.",
        "O livro impresso continua sendo vendido ao lado do e-book, e o rádio convive com os podcasts. É um bom exemplo atual da ideia de coexistência.",
        recp("ass9"),
        (ASS.format(n=9), TM)),
    "10": mc(
        "A questão pede o recurso que marca a **síntese da opinião** da autora sobre o tema da crônica, isto é, o trecho em que ela resume o que pensa. As alternativas citam frases de várias partes do texto.",
        "A síntese aparece no final: a autora troca \"**Do** punho **ao** pixel\" por \"o punho **e** o pixel\". A primeira expressão sugere uma **passagem** (de um para o outro, como se o manuscrito tivesse acabado). A segunda, com o \"e\", indica **soma**: os dois convivem. Essa troca resume a tese do texto inteiro. Resposta **E**.",
        {"A": "A primeira pessoa aparece no **início** do texto, contando uma experiência; não resume a opinião.",
         "B": "\"Na verdade\" esclarece um detalhe da situação no banco, não a tese da crônica.",
         "C": "\"Minha letra\" descreve a caligrafia da autora; não é síntese.",
         "D": "\"Comigo mesma\" fala da relação dela com os post-its; também não é a conclusão."},
        "Síntese de opinião costuma estar no **fim** do texto. Compare \"de... a...\" (movimento, troca) com \"... e ...\" (soma, convivência).",
        [rec("ass10", "analise", "Plataforma Assaad"), rec("tm_d1", "A", "Toda Matéria"), rec("prova_d1", "enunciado")],
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Síntese da opinião: \"o punho e o pixel\""),
         cl(POR, "Estudo dos aspectos linguísticos da língua portuguesa", "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto", "Preposições de/a (passagem) × conjunção e (adição)")],
        "**Objetivo:** reconhecer o recurso linguístico que resume a opinião do autor (H22, ligada a estratégias argumentativas).\n\n**O que facilita:** a alternativa E é a única com trecho do final do texto.\n\n**O que dificulta:** perceber o efeito de sentido da troca \"de... a...\" por \"e\" exige leitura fina.\n\n" + inep("H22", "difícil", 617),
        "Escreva no quadro pares como \"do rádio à TV\" × \"o rádio e a TV\" e peça que os alunos expliquem a diferença de sentido. Depois peça uma frase-síntese no mesmo estilo para outro tema.",
        "Debates sobre ensino híbrido e sobre livros impressos × digitais nas escolas costumam cair na mesma questão: substituir ou combinar?",
        recp("ass10"),
        (ASS.format(n=10), TM)),
}

salvar(PROVA, F)

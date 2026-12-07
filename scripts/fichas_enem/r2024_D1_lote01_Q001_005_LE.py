#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 1 a 5 (inglês e espanhol)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D1_CD1"
ING, ESP = "Língua Inglesa", "Língua Espanhola"
LE = "Língua estrangeira: leitura e gramática (complemento)"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
TXT = "Estudo do texto"
LIT = "Estudo do texto literário"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-1-03-11-2024-dia-1-azul/questao-{n}-{lg}-dia-1-azul-enem-2024"
PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D1_CD1.pdf"
GAB = "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_GB_impresso_D1_CD1.pdf"
BER = "https://www.bernoulli.com.br/resolve/provas/enem-2024-1o-dia-caderno-azul/"

for lg, nome in (("ingles", "inglês"), ("espanhol", "espanhol")):
    for n in range(1, 6):
        novo(f"pol{n}{lg[:2]}", f"Resolução comentada da questão {n} ({nome}, caderno azul) - Poliedro Resolve", POL.format(n=n, lg=lg), "comentario")
novo("prova24_d1", "Caderno azul do 1º dia do ENEM 2024 (PDF oficial do INEP)", PDF, "dados")
novo("gab24_d1", "Gabarito oficial do caderno azul, 1º dia do ENEM 2024 (INEP)", GAB, "dados")
novo("ber24_d1", "ENEM 2024, 1º dia, caderno azul: questões resolvidas (Bernoulli Resolve)", BER, "comentario")
novo("bob_marley", "Bob Marley", "https://pt.wikipedia.org/wiki/Bob_Marley", "wikipedia")
novo("alicia_keys_diary", "The Diary of Alicia Keys (álbum da cantora)", "https://pt.wikipedia.org/wiki/The_Diary_of_Alicia_Keys", "wikipedia")
novo("desmat_br", "Desmatamento no Brasil", "https://pt.wikipedia.org/wiki/Desmatamento_no_Brasil", "wikipedia")
novo("chicano", "Chicano", "https://pt.wikipedia.org/wiki/Chicano", "wikipedia")
novo("mov_chicano", "Movimento chicano", "https://pt.wikipedia.org/wiki/Movimento_chicano", "wikipedia")
novo("preconceito_ling", "Preconceito linguístico", "https://pt.wikipedia.org/wiki/Preconceito_lingu%C3%ADstico", "wikipedia")
novo("alice_walker", "Alice Walker", "https://pt.wikipedia.org/wiki/Alice_Walker", "wikipedia")
novo("cancelamento", "Cultura do cancelamento", "https://pt.wikipedia.org/wiki/Cultura_do_cancelamento", "wikipedia")
novo("mixteca", "Língua mixteca de Coatzospan (uma das variedades do mixteco)", "https://pt.wikipedia.org/wiki/L%C3%ADngua_mixteca_de_Coatzospan", "wikipedia")
novo("rosa_montero", "Rosa Montero", "https://pt.wikipedia.org/wiki/Rosa_Montero", "wikipedia")
novo("tenochtitlan", "Cerco de Tenochtitlán", "https://pt.wikipedia.org/wiki/Cerco_de_Tenochtitl%C3%A1n", "wikipedia")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {nivel} (nota equivalente {nota}).{extra}"


def pol(n, lg):
    return POL.format(n=n, lg=lg)


F = {
    "1-ingles": mc(
        "A questão traz dois cartazes de citações (*quotes*):\n- **Albert Einstein:** \"Out of clutter, find simplicity. From discord, find harmony. In the middle of difficulty lies opportunity.\" (Da bagunça, encontre a simplicidade. Da discórdia, a harmonia. No meio da dificuldade está a oportunidade.)\n- **Bob Marley:** \"Some people feel the rain, others just get wet.\" (Algumas pessoas sentem a chuva; outras só se molham.)\n\nA pergunta: que crença as duas frases têm em comum?",
        "As duas frases falam de **ver o lado bom de uma situação ruim**. Einstein diz que a dificuldade esconde uma oportunidade. Marley diz que a chuva (algo que incomoda) pode ser **vivida e aproveitada** por quem sabe senti-la, enquanto outros só reclamam de estar molhados. A ideia comum é **tirar proveito de situações adversas**. Resposta **C**.",
        {"A": "Nenhuma das frases fala de ajudar pessoas necessitadas. O foco é a atitude de quem enfrenta a dificuldade.",
         "B": "As frases não pedem para **identificar perigos**; pedem para mudar o olhar sobre o problema.",
         "D": "É o contrário: Einstein diz para buscar a oportunidade **no meio** da dificuldade, e não para fugir dela.",
         "E": "Não há contestação de situações harmônicas. Einstein fala em achar a harmonia **a partir** da discórdia."},
        "Quando a questão compara dois textos, traduza a ideia central de cada um em poucas palavras (\"dificuldade = oportunidade\"; \"chuva = experiência\") e procure o que se repete.",
        [rec("pol1in", "analise", "Poliedro Resolve"), rec("bob_marley", "enunciado"), rec("prova24_d1", "enunciado")],
        [cl(ING, LE, "Compreensão global do texto", "Ideia comum entre citações de Einstein e Bob Marley"),
         cl(ING, TXT, "modos de organização da composição textual", "Comparação entre dois textos curtos (cartazes de citação)")],
        "**Objetivo:** reconhecer a ideia comum a dois textos curtos (relação intertextual).\n\n**O que facilita:** a frase de Einstein é transparente (*difficulty*, *opportunity*).\n\n**O que dificulta:** a frase de Marley é metafórica; quem a lê ao pé da letra pode achar que se trata de perigo (B) ou de evitar problemas (D).\n\n" + inep("H6", "fácil", 554),
        "Peça que cada aluno traga uma citação famosa (em inglês ou português) e explique a metáfora usada. Depois, agrupe as frases por ideia comum, como na questão.",
        "Cartazes de citação são um gênero muito comum nas redes sociais. Vale discutir com a turma que muitas frases circulam com autoria atribuída sem comprovação, e que a questão fala em citações \"atribuídas\" a Einstein e Marley.",
        recp("pol1in", "bob_marley"),
        (pol(1, "ingles"), PDF)),
    "2-ingles": mc(
        "Trecho da canção *Holy War* (\"Guerra Santa\"), de **Alicia Keys** (2016). A primeira parte descreve o ódio: \"podemos odiar e temer uns aos outros\", \"construir muros\", ficar trancados. A segunda parte muda o tom: \"talvez devêssemos amar alguém\", \"talvez pudéssemos nos importar um pouco mais\", **instead of** (\"em vez de\") \"polir as bombas da guerra santa\".\n\nA pergunta: que ideia o marcador *instead of* introduz?",
        "*Instead of* significa \"em vez de\": ele **troca uma atitude por outra**. A canção propõe amar e cuidar **no lugar de** preparar a guerra (\"polir bombas\"). É a proposta de **mudança de comportamento**. Resposta **A**.",
        {"B": "O panorama de conflitos está na **primeira parte** da letra (ódio, medo, muros); não é o que *instead of* introduz.",
         "C": "O isolamento (\"keep yourself locked in\") aparece antes, como parte do problema, não depois de *instead of*.",
         "D": "\"Polishing the bombs\" vem depois de *instead of*, mas como aquilo que se deve **abandonar**. O marcador não propõe a guerra; propõe trocá-la pelo amor.",
         "E": "\"Holy\" (santa) aparece, mas a letra não descreve um cenário religioso; o centro é a troca de atitude."},
        "Marcadores como *instead of*, *rather than* e *but* indicam **substituição ou contraste**. Leia o que vem antes e depois deles para ver o que está sendo trocado.",
        [rec("pol2in", "analise", "Poliedro Resolve"), rec("alicia_keys_diary", "enunciado"), rec("prova24_d1", "enunciado")],
        [cl(ING, LE, "Gramática em contexto", "Valor de substituição do marcador \"instead of\""),
         cl(ING, "Estudo dos aspectos linguísticos em diferentes textos", "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)", "Contraste entre ódio e amor em letra de canção")],
        "**Objetivo:** reconhecer o valor semântico de um conector em inglês.\n\n**O que facilita:** *instead of* é uma expressão frequente em textos do ENEM.\n\n**O que dificulta:** a palavra \"bombs\" vem logo depois do marcador e pode puxar o aluno para D (perspectiva bélica), sem perceber que a guerra é justamente o que se rejeita.\n\n" + inep("H5", "mediana", 588),
        "Monte uma lista de conectores em inglês (*but, however, instead of, although, because*) e peça que a turma reescreva versos da canção usando cada um, observando a mudança de sentido.",
        "Canções que falam de intolerância e guerra voltam ao debate sempre que há conflitos com motivação religiosa ou étnica no noticiário internacional.",
        recp("pol2in"),
        (pol(2, "ingles"), PDF)),
    "3-ingles": mc(
        "A imagem imita uma **janela de computador** que mostra o progresso de uma exclusão de arquivos: \"**70% Deleted**\" (70% apagado). Em vez de arquivos, o que está sendo apagado são **árvores**, ao lado de um planeta Terra: uma árvore cheia, depois outras cada vez mais secas. Informações da janela: \"Estimated time left: 2 decades\" (tempo restante: duas décadas), \"Removed by: World\" (removido por: Mundo), \"Remove rate: 1000/Sec\" (1.000 por segundo). Há botões como \"Cancel\" (cancelar).\n\nA pergunta: para que o texto une natureza e comandos de computador?",
        "A janela mostra as florestas sendo **apagadas** como arquivos, num ritmo de mil por segundo, pela própria humanidade (\"World\"), com previsão de terminar em duas décadas. O botão \"Cancel\" sugere que ainda dá para interromper. O objetivo é **alertar sobre a rápida destruição da natureza**. Resposta **A**.",
        {"B": "O \"tempo restante\" é o prazo para a natureza acabar, não um alerta sobre o tempo passar rápido na vida das pessoas.",
         "C": "Não há nada sobre agricultura ou avanços técnicos; o computador é só a forma escolhida para fazer a crítica.",
         "D": "O texto não fala de uso de tecnologias; ele usa a **linguagem** do computador como metáfora.",
         "E": "As árvores estão sendo **removidas**, não crescendo. A sequência mostra árvores cada vez mais secas."},
        "Em textos que imitam outro gênero (uma tela de computador, um formulário, um anúncio), pergunte-se: o que está sendo comparado com o quê? Aqui, \"apagar arquivos\" = \"destruir florestas\".",
        [rec("pol3in", "analise", "Poliedro Resolve"), rec("desmat_br", "correta"), rec("prova24_d1", "enunciado")],
        [cl(ING, ARG, "função sociocomunicativa do gênero", "Campanha visual que imita a janela de exclusão de arquivos"),
         cl(ING, LE, "Compreensão global do texto", "Metáfora do desmatamento como exclusão de arquivos")],
        "**Objetivo:** identificar a finalidade de um texto verbo-visual em inglês.\n\n**O que facilita:** a imagem é clara (árvores secando, \"70% Deleted\").\n\n**O que dificulta:** quase nada; quem só lê \"Estimated time left\" pode pensar em B.\n\n" + inep("H7", "fácil", 509),
        "Peça que a turma crie uma peça semelhante usando outra interface digital (barra de bateria, carregamento de vídeo) para falar de outro problema ambiental, como a falta de água ou o derretimento de geleiras.",
        "O desmatamento segue no centro do debate ambiental. No Brasil, dados anuais de satélite sobre a Amazônia e o Cerrado são divulgados e discutidos todo ano, e o tema aparece também nas conferências do clima da ONU.",
        recp("pol3in", "desmat_br"),
        (pol(3, "ingles"), PDF)),
    "4-ingles": mc(
        "Trecho do livro *Borderlands/La Frontera* (1987), de **Gloria Anzaldúa**, escritora chicana (estadunidense de origem mexicana). Ela lembra que foi **castigada por falar espanhol** no recreio e mandada para o canto da sala quando tentou ensinar à professora como pronunciar o próprio nome; ouviu \"se quer ser americana, fale 'americano'; se não gosta, volte para o México\". A própria mãe dizia \"quero que você fale inglês\", envergonhada de que a filha falasse **inglês como uma mexicana**. Na universidade, os estudantes chicanos tinham de fazer duas aulas de fala com um objetivo: **livrar-se do sotaque**.\n\nA pergunta: qual problema o texto aborda?",
        "Todos os episódios mostram a mesma coisa: o **sotaque e os traços do espanhol** são tratados como defeito, na escola, em casa e na universidade (\"to get rid of our accents\"). O prejuízo vem do **repúdio ao sotaque espanhol no uso do inglês**. Resposta **A**.",
        {"B": "A autora não se mostra resignada (conformada); ela **denuncia** o que sofreu. E o foco não é a perda total do espanhol, e sim o preconceito contra o sotaque.",
         "C": "O problema não é falta de aulas de espanhol; é a **punição** a quem fala espanhol ou tem sotaque.",
         "D": "A mãe pede que a filha fale inglês, mas o texto não mostra choque entre gerações; mãe e escola estão do **mesmo lado** da pressão.",
         "E": "Não há disputa entre variedades das duas línguas; há uma imposição do inglês \"sem sotaque\" sobre os falantes de origem mexicana."},
        "Quando um texto lista vários episódios, procure o que eles têm em comum. Aqui, palavras como *accent*, *speak 'American'* e *like a Mexican* apontam para o sotaque como alvo do preconceito.",
        [rec("pol4in", "analise", "Poliedro Resolve"), rec("preconceito_ling", "correta"), rec("chicano", "enunciado")],
        [cl(ING, LE, "Aspectos culturais e interculturalidade", "Preconceito contra o sotaque de imigrantes mexicanos nos EUA"),
         cl(ING, LIT, "produção literária e processo social", "Relato autobiográfico de Gloria Anzaldúa sobre a fronteira")],
        "**Objetivo:** reconhecer, em texto em inglês, uma situação de preconceito linguístico (H8: importância da língua estrangeira como acesso a culturas).\n\n**O que facilita:** frases diretas como *to get rid of our accents*.\n\n**O que dificulta:** B e D usam elementos reais do texto (língua materna, a mãe) e podem atrair quem lê rápido.\n\n" + inep("H8", "fácil", 556),
        "Relacione o texto com o preconceito linguístico no Brasil: sotaques regionais ridicularizados na TV ou na escola. Peça que os alunos relatem situações em que viram alguém ser corrigido pelo jeito de falar.",
        "A imigração latino-americana para os EUA é um tema constante do noticiário e das campanhas eleitorais daquele país, assim como as políticas de língua nas escolas.",
        recp("pol4in", "preconceito_ling", "mov_chicano"),
        (pol(4, "ingles"), PDF)),
    "5-ingles": mc(
        "É uma carta com o timbre da editora **Viking Press**, datada de 9 de março de 1981, assinada por Stephanie Allen-Nichols e dirigida à \"Ms. Walker\" (a escritora **Alice Walker**). A carta elogia a obra *The Color Purple* (\"narrativa envolvente e muito comovente\"), mas diz que a editora se incomodou com a decisão de terminar **toda frase com ponto de exclamação**. Por isso: \"we are forced to make the difficult decision to **pass on** your manuscript\" e \"Best of luck\" (boa sorte).\n\nA pergunta: qual o propósito da carta?",
        "*To pass on* algo, nesse contexto, quer dizer **recusar, deixar passar**. A carta elogia o livro, aponta um problema e anuncia a \"decisão difícil\", fechando com \"boa sorte\", fórmula típica de quem **não vai publicar**. Ela comunica a **recusa da publicação** do romance. Resposta **E**.",
        {"A": "A carta não discute o enredo; ao contrário, elogia a narrativa. A crítica é ao uso da pontuação.",
         "B": "Confirmar o recebimento seria só dizer \"recebemos seu manuscrito\". A carta vai além: dá a **decisão** sobre ele.",
         "C": "Ela não pede revisão; o problema dos pontos de exclamação é dado como **motivo** da recusa, sem convite para corrigir.",
         "D": "Não há menção a outra editora. \"Pass on\" não significa \"passar para outra editora\"."},
        "Cartas de recusa costumam seguir o roteiro **elogio + problema + decisão + votos de boa sorte**. Reconhecer o gênero ajuda a interpretar expressões como *pass on*.",
        [rec("pol5in", "analise", "Poliedro Resolve"), rec("alice_walker", "enunciado"), rec("prova24_d1", "enunciado")],
        [cl(ING, ARG, "função sociocomunicativa do gênero", "Carta de recusa editorial"),
         cl(ING, LE, "Vocabulário e expressões em contexto", "Sentido de \"pass on\" (recusar)")],
        "**Objetivo:** identificar a finalidade de uma carta comercial em inglês.\n\n**O que facilita:** o fecho \"Best of luck\" e a palavra *decision*.\n\n**O que dificulta:** o *phrasal verb* \"pass on\", que pode ser lido como \"passar adiante\" (D) por quem traduz palavra por palavra.\n\n" + inep("H7", "mediana", 596),
        "Mostre o roteiro de uma carta de recusa e peça que a turma escreva, em inglês, uma resposta de aceite para o mesmo livro. Bom momento para apresentar outros *phrasal verbs* com *pass* (*pass away*, *pass out*).",
        "*A Cor Púrpura*, de Alice Walker, foi publicado e se tornou um clássico, com adaptações para o cinema e o teatro musical. O humor da carta está justamente em recusar uma obra que fez enorme sucesso.",
        recp("pol5in", "alice_walker"),
        (pol(5, "ingles"), PDF)),
    "1-espanhol": mc(
        "O texto, da revista argentina *Anfibia*, explica a **cultura do cancelamento**: retirar apoio de figuras públicas e empresas depois de algo considerado ofensivo (deixar de ver, de ouvir, de consumir). Diz que essa estratégia tem história nas lutas anticoloniais, feministas e de direitos humanos e que tem um lado **positivo** (ferramenta crítica contra desigualdades). Mas o uso amplificado, fora dos contextos coletivos, trouxe **efeitos adversos** numa sociedade marcada pelas telas, pela representação *online* como única esfera pública e por uma moral que exige uma vida \"sem desacordos, sem erros e sem dor\".\n\nA pergunta: o que o texto objetiva na argumentação?",
        "O texto até apresenta o conceito e um pouco da história, mas isso é preparação. A pergunta \"¿dónde radica el problema?\" abre a parte central: o uso descontrolado do cancelamento gera **efeitos ruins** na vida mediada pelas redes. O texto **critica o impacto dessa cultura sobre a vida representada nas redes**. Resposta **C**.",
        {"A": "O conceito aparece no início, mas é só o ponto de partida. A questão pergunta pelo objetivo da **argumentação**, que é crítico.",
         "B": "O texto não fala da posição das mídias (empresas de comunicação) sobre o cancelamento.",
         "D": "A \"popularización\" aparece, mas como **causa de problemas**, não como algo a ser exaltado.",
         "E": "A origem nas lutas sociais é citada numa frase; o texto não faz um histórico nem discute causas."},
        "Em textos argumentativos, perguntas retóricas como \"¿dónde radica el problema?\" e conectivos como *pero* marcam a **virada para a tese**. O que vem depois costuma ser o objetivo do autor.",
        [rec("pol1es", "analise", "Poliedro Resolve"), rec("cancelamento", "enunciado"), rec("prova24_d1", "enunciado")],
        [cl(ESP, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica à cultura do cancelamento nas redes"),
         cl(ESP, LE, "Compreensão global do texto", "Tese marcada por pergunta retórica e pelo conectivo \"pero\"")],
        "**Objetivo:** identificar o objetivo argumentativo de um texto de opinião em espanhol.\n\n**O que facilita:** a pergunta \"¿dónde radica el problema?\" sinaliza a crítica.\n\n**O que dificulta:** o texto é longo e o primeiro parágrafo é todo definição, o que atrai para A; o vocabulário (*encierro-consumo*, *imperativo felicista*) é abstrato.\n\n" + inep("H7", "difícil", 632),
        "Divida a turma em grupos: um lista os pontos positivos do cancelamento que o texto reconhece, outro os negativos. Depois, discuta se a tese é contra o cancelamento em si ou contra o seu uso fora de contexto.",
        "Casos de cancelamento de artistas e influenciadores aparecem com frequência nas redes e costumam gerar debate sobre linchamento virtual, liberdade de expressão e responsabilização.",
        recp("pol1es", "cancelamento"),
        (pol(1, "espanhol"), PDF)),
    "2-espanhol": mc(
        "O narrador é **galego** (da Galiza, no noroeste da Espanha, região conhecida pela chuva) e mora em Sevilha (Andaluzia, no sul) com dois amigos também galegos. Ele lembra o ditado galego \"E se chover, que chova\". Num sábado chuvoso, ele e o amigo decidem sair e convidam uma amiga **andaluza**, que recusa: não sairia num dia de chuva. Eles ficam espantados (\"Flipamos\") e comentam que, se os galegos não saíssem com chuva, sairiam pouco no inverno: \"teríamos inventado o confinamento há muito tempo\". Fecho: \"Os galegos não deixamos de sair por causa da chuva\".\n\nA pergunta: o que o comportamento dos personagens destaca?",
        "O texto contrasta dois costumes: para os galegos, acostumados à chuva, ela não impede a saída; para a andaluza, chuva é motivo para ficar em casa. O ditado e a frase final reforçam que isso é um **hábito do grupo** (\"los gallegos\"). O texto destaca a **diferença cultural entre galegos e andaluzes**. Resposta **D**.",
        {"A": "Ninguém abandona a própria identidade; os galegos **reafirmam** o costume da sua terra mesmo morando em Sevilha.",
         "B": "A recusa da amiga é por causa da **chuva**, não por medo da noite.",
         "C": "O grupo não muda a decisão de ninguém: os galegos saem e a andaluza continua não querendo sair.",
         "E": "O texto menciona chuva em Sevilha, mas não compara o clima das duas regiões; o foco é a **reação das pessoas** à chuva."},
        "Repare nas generalizações do tipo \"nosotros, los gallegos...\": elas transformam um caso pessoal em **traço de um grupo**, sinal de que o tema é cultural.",
        [rec("pol2es", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado"), rec("ber24_d1", "analise", "Bernoulli Resolve")],
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Costumes de galegos e andaluzes diante da chuva"),
         cl(ESP, TXT, "modos de organização da composição textual", "Relato pessoal que generaliza um traço cultural")],
        "**Objetivo:** reconhecer diferenças culturais entre regiões de um país de língua espanhola (H8).\n\n**O que facilita:** a frase final é explícita.\n\n**O que dificulta:** é preciso saber, ou deduzir, que Galiza e Andaluzia são regiões da Espanha com climas e hábitos diferentes; E atrai quem só vê a palavra \"lluvia\". Questão considerada difícil pelo INEP.\n\n" + inep("H8", "difícil", 617),
        "Mostre num mapa da Espanha a Galiza e a Andaluzia e compare com o Brasil: como paulistanos, gaúchos ou nordestinos reagem a frio, chuva ou calor? Hábitos ligados ao clima são um bom exemplo de cultura.",
        "O texto cita o confinamento, lembrança direta da pandemia de covid-19. A diversidade regional da Espanha (línguas como o galego, o catalão e o basco) é outro tema que aparece no noticiário daquele país.",
        recp("pol2es"),
        (pol(2, "espanhol"), PDF)),
    "3-espanhol": mc(
        "O texto fala da poeta mexicana **Celerina Patricia Sánchez Santiago**. Ela conheceu a poesia na escola, com livros em espanhol, e percebeu que não havia textos na **sua língua**, o **mixteco**. Contra comentários negativos (diziam que sua língua era \"tão pobre\" que não podia ter conceitos abstratos), decidiu escrever poesia em mixteco. Ela diz que as línguas indígenas estão em desvantagem diante do espanhol: o México tem **68 línguas**, mas o país é monolíngue em espanhol; perguntas como \"se temos várias línguas, por que não aprender?\" fecham o texto.\n\nA pergunta: que desafio ela assume em sua escrita?",
        "Escrever poesia em mixteco é afirmar que essa língua vale tanto quanto o espanhol e que o México é um **país multilíngue**. A autora quer dar visibilidade às línguas indígenas apagadas. O desafio é **representar a pluralidade linguística de seu país**. Resposta **D**.",
        {"A": "A escola aparece só como o lugar onde ela conheceu a poesia; o texto não defende a literatura na formação escolar.",
         "B": "A poeta critica o domínio do **espanhol como língua**, não a literatura escrita em espanhol. Seu foco é valorizar as línguas indígenas.",
         "C": "Os conceitos abstratos aparecem como **preconceito** que ela rebate (\"diziam que minha língua não podia tê-los\"), não como tema da sua poesia.",
         "E": "Ela diz que escrever a ajudou a descobrir sua história, mas esse é um efeito pessoal; o desafio assumido é coletivo e linguístico."},
        "Procure a ideia que **fecha** o texto. Aqui, \"un país con 68 lenguas\" e \"un país multilingüe\" resumem o que a autora defende.",
        [rec("pol3es", "analise", "Poliedro Resolve"), rec("mixteca", "enunciado"), rec("preconceito_ling", "C")],
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Poesia em mixteco e o multilinguismo do México"),
         cl(ESP, LIT, "produção literária e processo social", "Literatura em língua indígena como resistência")],
        "**Objetivo:** reconhecer a valorização da diversidade linguística em texto em espanhol (H8).\n\n**O que facilita:** palavras transparentes (*lenguas*, *diversidad*, *multilingüe*).\n\n**O que dificulta:** B e E pegam partes verdadeiras do texto e mudam o foco.\n\n" + inep("H8", "mediana", 572),
        "Compare o México com o Brasil: o Brasil também tem muitas línguas indígenas (e de imigração). Peça que a turma pesquise uma delas e um autor indígena brasileiro que escreva na própria língua ou sobre ela.",
        "A ONU declarou 2022-2032 a Década Internacional das Línguas Indígenas. No Brasil, a preservação dessas línguas aparece em debates sobre educação escolar indígena.",
        recp("pol3es", "mixteca"),
        (pol(3, "espanhol"), PDF)),
    "4-espanhol": mc(
        "Crônica da escritora espanhola **Rosa Montero** (jornal *El País*) sobre a velhice, intitulada *Morir muy vivos* (\"Morrer muito vivos\"). Ela diz que envelhecer não é só perder: quem se esforça ganha conhecimento, empatia, calma, sabedoria. Mas defende que é preciso ficar alerta e **não se entregar**: \"saldar contas\", dizer o que nunca teve coragem de dizer, cumprir desejos deixados de lado, resgatar sonhos. \"Não se render, essa é a chave\" e \"a velhice não está brigada com a audácia\". Conclusão: \"devemos aspirar a morrer muito vivos\".\n\nA pergunta: o que a expressão \"morir muy vivos\" evidencia?",
        "\"Morrer muito vivo\" é um paradoxo: quer dizer chegar ao fim da vida **ainda ativo, com desejos, sonhos e coragem**. A autora defende viver intensamente também a velhice, sem se deixar levar \"pelo peso dos dias\". É a importância de **desfrutar de todas as fases da vida**. Resposta **D**.",
        {"A": "A sabedoria aparece como um ganho possível, mas é só a abertura do texto; a expressão do título fala de **viver com audácia**, não de acumular saber.",
         "B": "O texto não fala dos efeitos do tempo sobre o corpo.",
         "C": "\"Saldar cuentas\" e dizer o que não foi dito são exemplos de ação, não de revisão de erros e acertos.",
         "E": "Não há crítica a amarras sociais; o obstáculo é a própria acomodação de quem envelhece."},
        "Expressões paradoxais (que juntam ideias opostas, como \"morrer vivo\") costumam resumir a tese do autor. Pergunte: o que \"vivo\" significa aqui, além do sentido literal?",
        [rec("pol4es", "analise", "Poliedro Resolve"), rec("rosa_montero", "enunciado"), rec("prova24_d1", "enunciado")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Paradoxo \"morir muy vivos\""),
         cl(ESP, ARG, "formas de apresentação de diferentes pontos de vista", "Crônica de opinião sobre a velhice ativa")],
        "**Objetivo:** associar uma expressão ao sentido que ela tem no texto (H5).\n\n**O que facilita:** frases-chave claras (*No rendirse, esa es la clave*).\n\n**O que dificulta:** A pega a primeira parte do texto (sabedoria) e pode atrair quem não lê até o fim.\n\n" + inep("H5", "fácil", 535),
        "Peça que os alunos entrevistem uma pessoa idosa da família sobre um sonho que ela ainda quer realizar e escrevam um parágrafo relacionando a resposta com a ideia de \"morir muy vivos\".",
        "O envelhecimento da população é tema recorrente no Brasil e na Espanha, com debates sobre previdência, saúde e participação social dos idosos.",
        recp("pol4es", "rosa_montero"),
        (pol(4, "espanhol"), PDF)),
    "5-espanhol": mc(
        "O poema *Los últimos días del sitio de Tenochtitlán* vem de um **manuscrito anônimo de Tlatelolco (1528)**, escrito poucos anos depois da conquista espanhola da capital asteca. O eu lírico fala em nome de um grupo (\"nós vimos\", \"nos vimos angustiados\") e descreve: dardos quebrados nos caminhos, casas sem teto, muros avermelhados, vermes nas ruas, miolos espalhados nas paredes, águas vermelhas \"como tingidas\" e com gosto de salitre.\n\nA pergunta: o que o sobrevivente asteca testemunha?",
        "O título já fala do **cerco** (sítio) de Tenochtitlán, e as imagens são de uma cidade arrasada pela guerra: armas quebradas, casas destruídas, sangue e mortos. O poema é o testemunho da **destruição da capital do Império Asteca pelos colonizadores espanhóis**. Resposta **A**.",
        {"B": "As águas vermelhas e os vermes não são poluição ambiental comum: são marcas de **sangue e mortes** da guerra.",
         "C": "O eu lírico está **dentro** da cidade, vendo a destruição; o poema não fala em partir para o exílio.",
         "D": "O poema não descreve a chegada dos espanhóis, e sim os **últimos dias** do cerco, já com a cidade destruída.",
         "E": "Não há descrição de resistência a mudanças feitas pelos espanhóis; há o lamento pela cidade arrasada."},
        "O título e a data da fonte (1528) são pistas valiosas: \"sitio\" quer dizer **cerco militar**. Junte isso às imagens de violência do poema.",
        [rec("pol5es", "analise", "Poliedro Resolve"), rec("tenochtitlan", "correta"), rec("prova24_d1", "enunciado")],
        [cl(ESP, LIT, "produção literária e processo social", "Visão dos vencidos: poema náuatle sobre o cerco de Tenochtitlán"),
         cl(ESP, LE, "Compreensão global do texto", "Imagens de destruição como testemunho histórico")],
        "**Objetivo:** interpretar um poema em espanhol relacionando-o ao contexto histórico da conquista da América.\n\n**O que facilita:** o título e a força das imagens.\n\n**O que dificulta:** é preciso saber (ou deduzir) que \"sitio\" é cerco militar; quem não sabe pode ficar entre B e D. Boa questão para integrar com História.\n\n" + inep("H6", "mediana", 605),
        "Trabalhe junto com História: o cerco de Tenochtitlán (1521) e a ideia de \"visão dos vencidos\" (relatos indígenas sobre a conquista). Compare o poema com trechos de crônicas escritas pelos espanhóis.",
        "O debate sobre a memória da conquista continua: o México já pediu à Espanha um reconhecimento pelos abusos da conquista, tema que voltou ao noticiário em anos recentes.",
        recp("pol5es", "tenochtitlan"),
        (pol(5, "espanhol"), PDF)),
}

if __name__ == "__main__":
    salvar(PROVA, F)

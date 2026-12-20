#!/usr/bin/env python3
"""ENEM 2014, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 126 a 135 (Linguagens)."""
from base import cl, mc, salvar
from r2014reg_D2_comum import PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026).
# Assaad: título "Questão NNN, caderno azul do ENEM 2014" na busca (135: resumo da busca descreve a questão).
registrar(126, "fabiana-arrepelando-se-de-raiva-hum-ora-eis-ai-esta/", AS + "30813",
          AG + "artes/teatro/11-enem-2014-fabiana-arrepelando-se-de-raiva-hum-ora-eis-ai-esta-para-que-se-casou-meu-filho-e-trouxe-a.php")
registrar(127, "na-criacao-texto-o-chargista-iotti-usa-criativamente-um-intertexto/", AS + "30818",
          AG + "linguagens/intertextualidade/07-enem-2014-na-criacao-do-texto-o-chargista-iotti-usa-criativamente-um-intertexto-os-tracos-reconstroem-uma-cena-de.php")
registrar(128, "morder-o-fruto-amargo-e-nao-cuspir-mas-avisar-aos-outros/", AS + "30817",
          AG + "linguagens/coesao-textual/12-enem-2014-na-organizacao-do-poema-os-empregos-da-conjuncao-mas-articulam.php")
registrar(129, "oia-eu-aqui-de-novo-xaxando-oia-eu-aqui-de-novo-para-xaxar/", AS + "30816")
registrar(130, "em-uma-escala-de-0-10-o-brasil-esta-entre-3-e-4-no-quesito-seguranca-da-informacao/", AS + "30815")
registrar(131, "opportunity-e-o-nome-de-um-veiculo-explorador-que-aterrissou-em-marte/", AS + "30823")
registrar(132, "o-uso-que-prima-constanca-faz-dos-ditados-populares-no-texto-ii-constitui/", AS + "30827")
registrar(133, "no-brasil-origem-funk-e-hip-hop-remonta-aos-anos-1970/", AS + "30826")
registrar(134, "forte-presenca-de-palavras-indigenas-e-africanas-e-de-termos-trazidos-pelos-imigrantes/", AS + "30825")
registrar(135, "essa-propaganda-defende-transformacao-social-e-diminuicao-da-violencia-por-meio-da-palavra/", AS + "30824")

LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
TXT = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
ADT = "Estudo dos aspectos linguísticos em diferentes textos"
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
ARTE = "Produção e recepção de textos artísticos"
COR = "Estudo das práticas corporais"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
CTX = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, "
       "temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
CONC = ("associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros "
        "(épico/narrativo, lírico e dramático) e formas diversas")
LOGSEM = ("organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- "
          "semânticas)")

F = {
    126: mc(
        "Trecho da comédia \"Quem casa quer casa\", de Martins Pena. A personagem Fabiana fala, \"arrepelando-se de raiva\", contra o filho que se casou e trouxe a mulher para a casa dela: \"Já não posso, não posso, não posso! (Batendo com o pé). Um dia arrebento, e então veremos!\". As indicações entre a fala, como \"arrepelando-se de raiva\" e \"Batendo com o pé\", são as **rubricas**.\n\nA pergunta: numa atuação teatral, o que as rubricas constituem?",
        "**Rubricas** são as indicações do autor sobre gestos, tom de voz, cenário e movimentos. Elas orientam, mas a encenação é uma **criação coletiva**: diretor e atores podem interpretá-las, adaptá-las ou mudá-las, como também podem mudar o próprio texto, o figurino e o cenário. Por isso as rubricas são uma **possibilidade**, não uma obrigação. Resposta **B**.",
        {"A": "As encenações não precisam seguir à risca as indicações do autor; cada montagem faz suas escolhas.",
         "C": "As rubricas não são irrelevantes: ajudam a entender a cena e a construir a personagem.",
         "D": "Elas são típicas do texto teatral, mas não são uma exigência para a atuação.",
         "E": "As rubricas não anulam a autonomia do diretor, que pode reinterpretá-las."},
        "Pense em duas montagens diferentes da mesma peça: os atores fazem tudo igual? Quem decide como a cena vai ficar?",
        recs(126),
        [cl(ART, ARTE, "Teatro", "Rubricas e liberdade de encenação"),
         cl(LP, LIT, CONC, "Gênero dramático: fala das personagens e rubricas em Martins Pena")],
        prof(126,
             "reconhecer o papel das rubricas na encenação: indicações que podem ser seguidas ou modificadas.",
             "quem já viu ou participou de uma peça sabe que montagens diferentes fazem escolhas diferentes.",
             "A e D parecem razoáveis para quem vê o texto do autor como algo intocável; o aluno precisa conhecer a autonomia da encenação.",
             "A H13 pede analisar as diversas produções artísticas como meio de explicar diferentes culturas, padrões de beleza e preconceitos; aqui o passo decisivo é compreender o teatro como produção artística em que o texto escrito é ponto de partida, e não regra fixa, para a criação da cena.",
             "Observação: o INEP descartou esta questão do cálculo da nota (o modelo estatístico da TRI não convergiu para ela). Ela continua valendo como exercício."),
        "Peça que dois grupos encenem o mesmo trecho: um seguindo as rubricas à risca e outro criando gestos próprios. Depois discutam o efeito de cada versão.",
        "Montagens contemporâneas de clássicos costumam mudar época, cenário e até falas, o que mantém viva a discussão sobre fidelidade ao texto e liberdade de criação.",
        recsp(126),
        fontes(126)),
    127: mc(
        "Charge de Iotti (Zero Hora, 2006), publicada no carnaval. Os traços recriam uma cena de \"Guernica\", painel de Picasso que retrata a destruição de uma cidade espanhola bombardeada, com as figuras em desespero. No centro, Iotti acrescenta um carro amassado. Um balão diz: \"O trânsito no feriadão é sempre um quadro dramático!\"\n\nA pergunta: além do carro, como a linguagem verbal estabelece o diálogo entre a obra de Picasso e a charge?",
        "A expressão **\"quadro dramático\"** tem **dois sentidos**: \"quadro\" é uma **pintura** (como \"Guernica\") e também uma **situação** (\"o quadro do trânsito\"); \"dramático\" serve para a tragédia pintada e para o caos das estradas. Uma expressão com vários sentidos é chamada de **polissêmica**. Ela liga a obra pictórica ao contexto do trânsito brasileiro. Resposta **E**.",
        {"A": "\"Trânsito no feriadão\" se refere só à charge; não esclarece o referente da obra de Picasso, que é o bombardeio.",
         "B": "O verbo \"é\" no presente não cria a ligação com o quadro; quem faz isso é \"quadro dramático\".",
         "C": "\"Trânsito\" não é termo pejorativo.",
         "D": "\"Sempre\" diz que o problema se repete a cada feriado, mas não remete à obra de Picasso."},
        "Que palavra do balão pode significar uma pintura? E que outro sentido ela tem na frase?",
        recs(127),
        [cl(LP, FUN, "Intertextualidade", "Charge que recria \"Guernica\", de Picasso"),
         cl(LP, GRA, "Semântica e sentido das palavras", "Polissemia de \"quadro dramático\"")],
        prof(127,
             "reconhecer a polissemia de \"quadro dramático\" como ponte entre a pintura de Picasso e a charge.",
             "o enunciado explica a referência a \"Guernica\", e a palavra \"quadro\" chama a atenção.",
             "D atrai porque \"sempre\" parece ligar as tragédias; o aluno precisa ver que só \"quadro\" remete à pintura.",
             "A H22 pede relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos; aqui o passo decisivo é perceber o recurso linguístico (a expressão de duplo sentido) que relaciona a charge à obra de Picasso."),
        "Mostre \"Guernica\" ao lado da charge e peça que a turma liste as figuras copiadas e o que foi acrescentado. Depois, crie charges que dialoguem com outras obras famosas.",
        "As mortes no trânsito seguem altas no Brasil, e as polícias rodoviárias fazem operações especiais em feriados prolongados por causa do aumento de acidentes.",
        recsp(127),
        fontes(127)),
    128: mc(
        "Poema \"Tarefa\", de Geir Campos: \"Morder o fruto amargo e não cuspir / Mas avisar aos outros quanto é amargo / Cumprir o trato injusto e não falhar / Mas avisar aos outros quanto é injusto / Sofrer o esquema falso e não ceder / Mas avisar aos outros quanto é falso\". O poema segue dizendo que essas coisas são mutáveis e que, quando muitos se cansarem, será a hora de confiar à gente exausta o plano de um mundo novo.\n\nA pergunta: além da função sintática, o que os empregos de \"mas\" articulam?",
        "Cada par de versos tem duas partes: primeiro, **suportar** algo ruim (morder o fruto amargo, cumprir o trato injusto); depois, com **\"mas\"**, **denunciar** (avisar aos outros). O \"mas\" não opõe ações que se excluem: as duas são feitas. Ele dá peso à segunda, a **tarefa** de fato, que prepara a mudança do mundo no fim do poema. O \"mas\" introduz o **argumento mais forte da sequência**. Resposta **C**.",
        {"A": "Os verbos ligados pelo \"mas\" (morder × avisar, cumprir × avisar) não são semanticamente semelhantes.",
         "B": "As ações não são inconciliáveis: o eu lírico propõe fazer as duas, suportar e avisar.",
         "D": "Não há uma causa no enunciado inicial que o \"mas\" reforce.",
         "E": "O \"mas\" não indica intensidade; os problemas aparecem nos adjetivos (amargo, injusto, falso)."},
        "Nos pares de versos, o eu lírico deixa de fazer a primeira ação por causa da segunda? Qual das duas é a verdadeira \"tarefa\"?",
        recs(128),
        [cl(LP, ADT, LOGSEM, "\"Mas\" introduzindo o argumento mais forte"),
         cl(LP, ARG, "organização e progressão textual", "Paralelismo e progressão no poema \"Tarefa\"")],
        prof(128,
             "reconhecer o valor argumentativo do \"mas\": introduzir o argumento mais forte.",
             "a estrutura paralela repete três vezes o mesmo movimento, o que facilita observar a função do \"mas\".",
             "B atrai porque \"mas\" costuma ser ensinado só como oposição; o aluno precisa notar que as duas ações coexistem.",
             "A H24 pede reconhecer no texto estratégias argumentativas empregadas para o convencimento do público; aqui o passo decisivo é reconhecer o \"mas\" como operador argumentativo que coloca a denúncia como o argumento mais forte."),
        "Peça que os alunos escrevam frases do tipo \"Ele é ..., mas ...\" e discutam qual das partes o falante quer destacar. Compare com \"Ele é ..., e ...\".",
        "Campanhas de combate à desinformação usam a mesma lógica do poema: não basta perceber o problema, é preciso avisar os outros.",
        recsp(128),
        fontes(128)),
    129: mc(
        "Trecho da canção \"Óia eu aqui de novo\", de Antônio de Barros, gravada por Luiz Gonzaga: \"Óia eu aqui de novo xaxando / ... / Vou mostrar pr'esses cabras / Que eu ainda dou no couro / Isso é um desaforo / Que eu não posso levar / ... / Vem cá morena linda / Vestida de chita / ... / Vai, chama Maria, chama Luzia / ... / Diz que eu tou aqui com alegria\".\n\nA pergunta: que verso singulariza uma forma característica do falar popular regional?",
        "Em **\"Vou mostrar pr'esses cabras\"**, a palavra **\"cabra\"** tem o sentido de **sujeito, homem, rapaz**, uso típico do **falar nordestino**. A contração \"pr'esses\" reforça o tom oral e popular. É esse verso que marca a variedade regional. Resposta **C**.",
        {"A": "\"Desaforo\" é usado em todo o Brasil; não marca uma região.",
         "B": "\"Tou\" é redução comum na fala informal de todo o país, não uma marca regional.",
         "D": "É um chamado com nomes próprios, sem marca linguística regional.",
         "E": "\"Morena\" e \"chita\" (tecido estampado) são conhecidas em todo o país; não são formas de falar próprias de uma região."},
        "Qual palavra da canção tem um sentido que você ouviria mais no Nordeste do que em outras regiões?",
        recs(129),
        [cl(LP, ALP, CTX, "Variação regional: \"cabra\" no sentido de sujeito, homem"),
         cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Xaxado e a canção nordestina de Luiz Gonzaga")],
        prof(129,
             "identificar a marca de variação regional na letra de uma canção nordestina.",
             "\"cabra\" é um uso bem conhecido do falar nordestino.",
             "B atrai por ter marca de oralidade (\"tou\"); o aluno precisa diferenciar informalidade geral de marca regional.",
             "A H20 pede reconhecer a importância do patrimônio linguístico para a preservação da memória e da identidade nacional; aqui o passo decisivo é reconhecer em \"cabra\" uma marca do falar nordestino, que a canção preserva como parte da identidade cultural da região."),
        "Ouça a canção com a turma e peça que os alunos listem palavras regionais da sua cidade ou de parentes de outros estados, com o significado de cada uma.",
        "O forró tradicional foi reconhecido como Patrimônio Cultural do Brasil pelo Iphan, e Luiz Gonzaga segue como referência central da música nordestina.",
        recsp(129),
        fontes(129)),
    130: mc(
        "Texto da Agência Brasil (EBC, 2013) sobre segurança da informação. Numa escala de 0 a 10, o Brasil estaria entre 3 e 4. Um especialista diz que o país está começando a acordar para o problema da espionagem corporativa e defende canais de denúncia. Um conselheiro do Comitê Gestor da Internet afirma que o Brasil pode desenvolver tecnologia própria, com o conhecimento de universidades e empresas inovadoras, e que o governo deve usar seu poder de compra de softwares e hardwares para fomentar essas empresas e criar uma cadeia de produção nacional.\n\nA pergunta: que necessidade o texto aponta diante da espionagem corporativa?",
        "A proposta concreta do texto está no fim: desenvolver **tecnologia própria**, usar o **poder de compra do governo** para **fomentar empresas** de segurança cibernética e construir uma **cadeia de produção nacional**. Isso é **promover a indústria de segurança da informação**. Resposta **B**.",
        {"A": "O texto diz que a sociedade \"caiu em si\", ou seja, já percebeu o problema; a proposta vai além do alerta.",
         "C": "Fóruns internacionais não são mencionados.",
         "D": "O especialista fala em canais de denúncia, mas isso não é o mesmo que incentivar delatores, e não é a proposta central.",
         "E": "O texto cita a falta de aprendizado, mas a medida proposta é fomentar a indústria nacional, não treinar o país."},
        "O que o conselheiro do Comitê Gestor propõe que o governo faça com seu poder de compra?",
        recs(130),
        [cl(LP, DIG, "a função social das novas tecnologias", "Segurança da informação e espionagem na internet"),
         cl(LP, TXT, LEIT, "Reportagem com citação de especialistas")],
        prof(130,
             "identificar a necessidade apontada pelo texto: fomentar a indústria nacional de segurança da informação.",
             "o último período do texto descreve a proposta de forma detalhada.",
             "A, D e E partem de expressões reais do texto (\"acordar para o problema\", \"canais de denúncia\", \"aprendizado\"); o aluno precisa identificar a proposta principal.",
             "A H28 pede reconhecer a função e o impacto social das diferentes tecnologias da comunicação e informação; aqui o passo decisivo é ligar o impacto da internet (espionagem corporativa) à resposta proposta: desenvolver uma indústria nacional de segurança."),
        "Discuta com a turma quais dados pessoais ela deixa na internet e quais cuidados básicos de segurança usa (senhas, autenticação em dois fatores).",
        "A Lei Geral de Proteção de Dados (LGPD) e os frequentes vazamentos de dados mantêm a segurança da informação em pauta para governos, empresas e cidadãos.",
        recsp(130),
        fontes(130)),
    131: mc(
        "Charge de Will. No alto: \"NASA divulga a primeira foto feita pelo robô Opportunity no solo de Marte. Veja:\". Abaixo, a \"foto\" mostra o próprio robô em primeiro plano, com o braço esticado em direção à câmera, como quem tira uma selfie, e a paisagem de Marte ao fundo.\n\nA pergunta: a charge critica o quê?",
        "A expectativa era ver o **solo de Marte**, mas a \"primeira foto\" é um **autorretrato** do robô, com o braço esticado como numa **selfie**. O humor está em mostrar que até um robô em Marte se comporta como quem fotografa a si mesmo para mostrar nas redes. A crítica é à **circulação digital excessiva de autorretratos**. Resposta **C**.",
        {"A": "A charge não fala de custos.",
         "B": "Não há crítica à exploração de outros planetas.",
         "D": "A charge não trata as descobertas como vulgares; usa a missão para falar das selfies.",
         "E": "O robô é só o personagem da piada; a crítica é a um hábito humano, não à mecanização."},
        "O que se esperava ver na primeira foto de Marte? O que aparece de fato? Que hábito atual isso lembra?",
        recs(131),
        [cl(LP, DIG, "a função social das novas tecnologias", "Cultura da selfie e redes sociais"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Charge: humor pela quebra de expectativa")],
        prof(131,
             "reconhecer a crítica à cultura da selfie numa charge.",
             "a posição do braço do robô é a de quem tira uma selfie, gesto muito conhecido.",
             "E atrai porque o personagem é um robô; o aluno precisa ver que o robô imita um comportamento humano.",
             "A H4 pede reconhecer posições críticas aos usos sociais que são feitos das linguagens e dos sistemas de comunicação e informação; aqui o passo decisivo é reconhecer a crítica da charge ao uso das câmeras e das redes para o autorretrato constante."),
        "Peça que a turma crie charges sobre outros hábitos digitais (vídeos curtos, notificações, filtros) usando a quebra de expectativa como recurso.",
        "Os robôs que exploram Marte de fato fazem autorretratos para registrar o próprio estado, e essas imagens viralizam nas redes; a selfie segue no centro de debates sobre autoimagem e saúde mental.",
        recsp(131),
        fontes(131)),
    132: mc(
        "Dois textos. O Texto I define ditado popular: frase curta, de verdade comprovada pela experiência do povo, que contém uma norma de conduta ou um ensinamento. O Texto II, de Autran Dourado (\"Uma vida em segredo\"), mostra prima Constança aconselhando prima Biela com ditados (\"dorme no assunto, ouça o travesseiro\"); enquanto isso, ela toma suas \"providências\" e repete outros (\"Casamento e mortalha, no céu se talha\", \"Deus escreve direito por linhas tortas\"), \"procurando interpretar os desígnios de Deus, transformar os seus desejos nos desígnios de Deus\".\n\nA pergunta: como prima Constança usa esse tipo de saber?",
        "O narrador revela a intenção: Constança usa os ditados para **transformar os seus desejos nos desígnios de Deus**. Ela já tomou suas providências e recorre aos provérbios, que têm a autoridade da experiência popular, para dar a essas ações a aparência de algo certo e inevitável. Ou seja, ela os **aciona para justificar suas ações**. Resposta **C**.",
        {"A": "Ela não cita os ditados por hábito; escolhe-os com uma intenção.",
         "B": "Ela não se submete aos ditados como verdade; usa-os conforme o seu desejo.",
         "D": "Os ditados não resolvem o problema de Biela; servem aos planos de Constança.",
         "E": "É Constança quem apresenta os ditados como vontade de Deus; o narrador mostra que, na verdade, são os desejos dela."},
        "Leia a última parte do Texto II: o que Constança faz com os próprios desejos usando os ditados?",
        recs(132),
        [cl(LP, LIT, "relações entre literatura, outras artes e outros saberes", "Saber popular (provérbios) na prosa de Autran Dourado"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Ditados como argumento de autoridade")],
        prof(132,
             "perceber o uso estratégico dos ditados pela personagem: justificar ações já decididas.",
             "o narrador explicita a intenção: \"transformar os seus desejos nos desígnios de Deus\".",
             "E atrai porque a personagem fala de Deus; o aluno precisa separar o que ela diz do que o narrador revela.",
             "A H22 pede relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos; aqui o passo decisivo é relacionar a definição de ditado (Texto I) ao uso que a personagem faz dele (Texto II): ela aproveita a autoridade do provérbio para justificar suas escolhas."),
        "Peça que a turma recolha ditados usados em casa e discuta em que situações eles servem para aconselhar e em quais servem para justificar uma decisão.",
        "Frases prontas e citações de autoridade circulam nas redes como justificativa para opiniões, o que mantém atual o uso estratégico de provérbios.",
        recsp(132),
        fontes(132)),
    133: mc(
        "Trecho de Juarez Dayrell sobre o funk e o hip-hop no Brasil. A origem está nos \"bailes black\" dos anos 1970, nas periferias das grandes cidades: jovens embalados pela black music americana encontravam ali uma alternativa de lazer e disseminavam um estilo que valorizava a cultura negra na música, nas roupas e nos penteados (no Rio, o \"Black Rio\"). A indústria fonográfica depois espalhou a moda pelo país.\n\nA pergunta: como se caracteriza a presença da cultura hip-hop no Brasil?",
        "O ponto central do texto é que, nos bailes, os jovens da periferia **valorizavam a cultura negra** na música, nas roupas e nos penteados. Isso é uma forma de dizer **quem eles são**: o hip-hop é uma **afirmação de identidade** dos jovens que o praticam. Resposta **D**.",
        {"A": "O lazer aparece, mas a marca do movimento é a valorização da cultura negra; e ele não nasce da diversidade de práticas, e sim dos bailes black.",
         "B": "A indústria fonográfica só descobriu e difundiu o que já existia nos bailes.",
         "C": "O texto não fala em subversão da proposta original.",
         "E": "A black music americana foi inspiração, mas os jovens criaram um estilo próprio de valorização da cultura negra."},
        "Releia a parte sobre música, roupas e penteados. O que os jovens estavam valorizando? Isso tem a ver com quem eles são?",
        recs(133),
        [cl(EF, COR, "performance corporal e identidades juvenis", "Hip-hop: dança, estilo e identidade da juventude negra periférica"),
         cl(ART, ARTE, "Música", "Bailes black, funk e hip-hop no Brasil")],
        prof(133,
             "reconhecer o hip-hop como afirmação de identidade da juventude da periferia.",
             "o texto destaca a valorização da cultura negra na música, na roupa e no penteado.",
             "A e E usam informações reais (lazer, black music americana); o aluno precisa identificar o sentido mais amplo do movimento.",
             "A H9 pede reconhecer as manifestações corporais de movimento como originárias de necessidades cotidianas de um grupo social; aqui o passo decisivo é ver o hip-hop (dança, estilo, música) como resposta à necessidade dos jovens da periferia de afirmar sua identidade negra."),
        "Peça que a turma pesquise os quatro elementos do hip-hop (rap, DJ, break, grafite) e entreviste alguém da comunidade que participe de algum deles.",
        "O breaking estreou como esporte olímpico em Paris 2024, e o rap e o funk seguem entre os gêneros mais ouvidos pelos jovens brasileiros.",
        recsp(133),
        fontes(133)),
    134: mc(
        "Trecho de Rodolfo Ilari e Renato Basso (\"O português da gente\"). A forte presença de palavras indígenas, africanas e de termos trazidos por imigrantes é um dos traços que distinguem o português do Brasil do de Portugal. Além disso, com a vinda da família real (1808) e a Independência, Portugal deixou de ser o intermediário obrigatório dos empréstimos de outras línguas europeias, e os dois países passaram a divergir, tanto pelas influências recebidas quanto pela maneira de reagir a elas.\n\nA pergunta: por que os empréstimos linguísticos são importantes na constituição do português do Brasil?",
        "Os empréstimos vieram de **povos que fizeram a história do Brasil**: indígenas, africanos escravizados, imigrantes; e mudaram com **acontecimentos históricos**, como a vinda da família real e a Independência. Assim, as palavras emprestadas **guardam marcas da história vivida pela nação**, como a colonização e a imigração. Resposta **A**.",
        {"B": "As línguas africanas, indígenas e europeias não se fundiram num só idioma; o português recebeu palavras delas.",
         "C": "O texto não diz que os empréstimos tornaram a língua mais acessível a falantes de origens distintas.",
         "D": "O texto diz o contrário: os empréstimos ajudaram a afastar o português do Brasil do de Portugal.",
         "E": "Não há comparação de complexidade com outras ex-colônias portuguesas."},
        "De onde vieram as palavras emprestadas citadas no texto? Que fatos da história do Brasil elas lembram?",
        recs(134),
        [cl(LP, ALP, CTX, "Empréstimos linguísticos e formação do português do Brasil"),
         cl(LP, TXT, LEIT, "Texto de divulgação sobre história da língua")],
        prof(134,
             "relacionar os empréstimos linguísticos à história do Brasil.",
             "o texto cita povos (indígenas, africanos, imigrantes) e fatos históricos (1808, Independência).",
             "D atrai quem associa empréstimos à herança portuguesa; o texto diz que eles marcam a divergência entre os dois países.",
             "A H20 pede reconhecer a importância do patrimônio linguístico para a preservação da memória e da identidade nacional; aqui o passo decisivo é ver as palavras emprestadas como registro da memória histórica do país."),
        "Peça que a turma monte uma lista de palavras de origem tupi, de origem africana e trazidas por imigrantes (italianos, japoneses, árabes, alemães) usadas no dia a dia.",
        "Os estrangeirismos do inglês na tecnologia e nas redes sociais são o exemplo atual de como os empréstimos acompanham a história e as relações de um país.",
        recsp(134),
        fontes(134)),
    135: mc(
        "Peça publicitária da campanha \"Voz da Comunidade\". A imagem mostra uma mão segurando um megafone cujo cabo tem o formato de cabo de revólver: o objeto lembra ao mesmo tempo um megafone e uma arma. Ao lado, o slogan \"Paz só se consegue com Voz\".\n\nA pergunta: a propaganda defende a transformação social e a diminuição da violência por meio da palavra. Onde isso se evidencia?",
        "O objeto central é um **megafone com cabo de arma**: na mão de quem o segura, no lugar onde estaria um revólver, há um instrumento para **ampliar a voz**. Essa **associação entre arma de fogo e megafone** mostra a ideia da campanha: trocar a violência pela palavra. Resposta **B**.",
        {"A": "As cores não carregam a mensagem de troca da violência pela palavra.",
         "C": "A maiúscula em \"Voz\" destaca a palavra, mas sozinha não mostra a substituição da violência.",
         "D": "Uma mão com um megafone comum não sugeriria violência; o que importa é o cabo de arma.",
         "E": "As ondas de som reforçam a ideia de voz, mas não a ligam à violência."},
        "Olhe com atenção o cabo do megafone. Com o que ele se parece?",
        recs(135),
        [cl(LP, FUN, "Linguagem verbal e não verbal", "Imagem híbrida megafone-arma"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Campanha social contra a violência")],
        prof(135,
             "identificar o recurso visual que expressa a mensagem da campanha.",
             "a fusão do megafone com o cabo de revólver é o elemento visual mais marcante da peça.",
             "C e D citam elementos verdadeiros da peça; o aluno precisa escolher o que, sozinho, comunica a troca da violência pela palavra.",
             "A H21 pede reconhecer, em textos de diferentes gêneros, recursos verbais e não verbais utilizados com a finalidade de criar e mudar comportamentos e hábitos; aqui o passo decisivo é reconhecer o recurso não verbal (o megafone com cabo de arma) que propõe trocar a violência pela palavra."),
        "Peça que a turma crie uma peça de campanha usando a fusão de dois objetos com sentidos opostos (por exemplo, livro e grade) para comunicar uma ideia.",
        "Projetos de comunicação comunitária, como rádios e jornais de favela, seguem dando voz a moradores de periferias e denunciando a violência.",
        recsp(135),
        fontes(135)),
}

salvar(PROVA, {str(k): v for k, v in F.items()})  # o JSON guarda chaves em texto

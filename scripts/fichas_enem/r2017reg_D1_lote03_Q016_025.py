#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, salvar
from r2017reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
TXT = "Estudo do texto"
DIG = "Estudo dos gêneros digitais"
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
ARV = "Produção e recepção de textos artísticos"
PC = "Estudo das práticas corporais"

F = {
    "16": mc(
        "Texto I: resumo de artigo científico sobre criatividade em publicidade, que conclui que \"a publicidade criativa é essencialmente simples e apresenta uma releitura do cotidiano\". Texto II: peça de um site de publicidade para o Dia das Mães, com a frase \"Ninguém entende melhor de **criação** do que elas.\" (a palavra \"criação\" aparece destacada).\n\nA pergunta: de que maneira o Texto II exemplifica o conceito de criatividade do Texto I?",
        "\"Criação\" tem dois sentidos aqui: criar filhos (o que as mães fazem) e o departamento de **criação** das agências (quem faz os anúncios). A peça relê uma palavra do cotidiano e brinca com os dois significados: **explora a polissemia do termo \"criação\"**. Resposta **C**.",
        {"A": "A peça não fala de dificuldade; elogia as mães usando o duplo sentido.",
         "B": "Não há leitura simplista do papel materno; há um elogio construído por jogo de palavras.",
         "D": "A frase é simples, como o Texto I recomenda, mas a simplicidade sozinha não faz o anúncio criativo; o que faz é a releitura da palavra.",
         "E": "O único recurso gráfico é o destaque em \"criação\", que serve justamente para chamar atenção ao duplo sentido."},
        "Quem trabalha no \"departamento de criação\" de uma agência? E quem \"cria\" os filhos? Junte as duas ideias.",
        recs(16),
        [cl(LP, GRA, "Semântica e sentido das palavras", "Polissemia de criação em peça publicitária"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Criatividade na publicidade: releitura do cotidiano")],
        "**Objetivo:** reconhecer a polissemia como recurso de criatividade publicitária.\n\n**O que facilita:** o destaque visual na palavra \"criação\".\n\n**O que dificulta:** D usa uma característica citada no Texto I (simplicidade) e pode parecer correta; mas o enunciado pergunta como o Texto II **exemplifica** a criatividade, e o que a peça faz é a releitura da palavra."
        + inep(16),
        "Peça que a turma crie frases de homenagem a outras profissões explorando duplo sentido (\"Ninguém tem mais **prato cheio** que a merendeira\").",
        "Trocadilhos continuam muito usados em campanhas de datas comemorativas e em memes de marcas nas redes sociais.",
        recsp(16),
        fontes(16)),
    "17": mc(
        "Texto \"Textos e hipertextos: procurando o equilíbrio\", de Carla Coscarelli: pais e professores temem que as crianças \"desaprendam\" navegando, se viciem, achem informação não confiável e se isolem, medo reforçado pela mídia. A autora responde que ninguém desaprende navegando, mas que \"é preciso ver o que se está aprendendo e algumas vezes interferir nesse processo a fim de **otimizar ou orientar a aprendizagem**\", mostrando outros temas e caminhos, e negociar o uso para que não seja exclusivo. \"É uma questão de equilibrar e não de culpar.\"\n\nA pergunta: por que a autora pondera sobre a necessidade de orientar o uso da internet?",
        "Para a autora, a internet não é vilã: quando alguém orienta, mostrando outros caminhos e temas, o aluno aprende mais. A tecnologia **possibilita maior ampliação do conhecimento de mundo quando a aprendizagem é direcionada**. Resposta **D**.",
        {"A": "Ela não diz que toda informação é confiável nem que a internet é fonte única; ao contrário, lembra que há outros meios.",
         "B": "Ela fala em negociar e equilibrar, não em proibir.",
         "C": "Essa é a visão da mídia que a autora critica.",
         "E": "O isolamento é um dos medos citados; a autora não o afirma como consequência."},
        "A autora concorda ou discorda dos medos do primeiro período? Procure o \"Nós sabemos que...\".",
        recs(17),
        [cl(LP, DIG, "a função social das novas tecnologias", "Uso orientado da internet na aprendizagem"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Contraposição entre o medo dos pais e a posição da autora")],
        "**Objetivo:** identificar a posição da autora diante de opiniões que ela apresenta para contestar.\n\n**O que facilita:** a frase final (\"equilibrar e não culpar\").\n\n**O que dificulta:** C e E repetem ideias do texto, mas são os medos que a autora rebate."
        + inep(17),
        "Organize um debate: metade da turma defende os medos dos pais, metade a posição da autora. Ao fim, escrevam juntos regras de \"uso equilibrado\".",
        "A restrição a celulares nas escolas brasileiras, aprovada por lei federal em 2025, reacendeu o debate sobre proibir ou orientar o uso da tecnologia.",
        recsp(17),
        fontes(17)),
    "18": mc(
        "Poema \"O mundo revivido\", de H. Dobal: \"Sobre esta casa e as árvores que o tempo / esqueceu de levar. Sobre o curral / de pedra e paz e de outras vacas tristes [...] Sobre a parede larga deste açude / onde outras cobras verdes se arrastavam [...] Sob as constelações do sul [...] Sobre este mundo revivido em vão, / a lembrança de primos, de cavalos, / de silêncio perdido para sempre.\"\n\nA pergunta: ao reconstituir o tempo vivido, em que se fundamenta o lirismo das imagens?",
        "O poema é uma enumeração de lembranças (casa, curral, açude, cobras, estrelas, primos, cavalos), carregadas de afeto (\"vacas tristes\", \"silêncio perdido\"). O lirismo vem de um **inventário das memórias evocadas afetivamente**. Resposta **A**.",
        {"B": "Não há desejo de voltar à infância; o próprio eu lírico diz que o mundo é \"revivido em vão\" e perdido \"para sempre\".",
         "C": "O poema não fala do presente nem de inadequação a ele.",
         "D": "Há melancolia, não ressentimento; e as perdas não são tratadas como materiais.",
         "E": "As imagens se encadeiam com clareza, sem lapsos no tempo dos acontecimentos."},
        "Repare na repetição de \"Sobre...\": o poeta vai listando coisas. Que tipo de lista é essa?",
        recs(18),
        [cl(LP, LIT, REP, "Memória e enumeração no poema O mundo revivido, de H. Dobal"),
         cl(LP, LIT, GEN, "Lirismo memorialístico: anáfora e enumeração")],
        "**Objetivo:** reconhecer o procedimento de construção de um poema de memória.\n\n**O que facilita:** a anáfora (\"Sobre...\") deixa visível a enumeração.\n\n**O que dificulta:** B é a leitura mais comum de poemas de memória, mas o poema nega a volta (\"em vão\", \"para sempre\")."
        + inep(18),
        "Peça que cada aluno escreva um poema-inventário de um lugar da infância, começando os versos sempre com a mesma palavra.",
        "O piauiense H. Dobal (1927-2008) é considerado um dos grandes poetas do Nordeste; sua obra trata da paisagem e da memória do sertão.",
        recsp(18),
        fontes(18)),
    "19": mc(
        "Texto da revista *EFDeportes*: a ascensão social pelo futebol mexe com o imaginário; meninos pobres jogam para ajudar a família. Mas **só uma minoria chega ao profissionalismo**; \"esses garotos abandonam a escola pela ilusão de vencer no futebol\". Quem não é selecionado pode acabar em subempregos ou vícios, porque no auge da formação escolar \"eles não se preparam e não são devidamente orientados para buscar alternativas [...] fora e além do futebol\".\n\nA pergunta: ao abordar as esperanças dos jovens no futebol, o que o texto critica?",
        "O problema apontado é o abandono da escola e a falta de preparo para outras ocupações. O texto critica a **despreocupação dos sujeitos com uma formação paralela à esportiva, para habilitá-los a atuar em outros setores**. Resposta **E**.",
        {"A": "O texto não diz que os jogadores não sabem ajudar a família; diz que poucos chegam a ser jogadores.",
         "B": "O texto mostra que **não há** garantia: só uma minoria chega lá. A alternativa trata a garantia como fato.",
         "C": "Investimento dos clubes não é mencionado.",
         "D": "O texto fala de jovens em formação, não de atletas profissionais."},
        "Que conselho o texto daria a um menino que quer ser jogador? Procure a última frase.",
        recs(19),
        [cl(EF, PC, "o esporte", "Futebol, ascensão social e abandono escolar"),
         cl(EF, PC, "performance corporal e identidades juvenis", "Sonho de ser jogador e formação paralela")],
        "**Objetivo:** identificar a crítica central de um texto sobre esporte e sociedade.\n\n**O que facilita:** o texto repete a ideia de falta de preparo fora do futebol.\n\n**O que dificulta:** B pode confundir quem não percebe que o texto nega a garantia de ascensão."
        + inep(19),
        "Peça que a turma pesquise quantos jogadores profissionais no Brasil ganham salários altos e compare com o número total de atletas registrados.",
        "Levantamentos da CBF costumam mostrar que a maioria dos jogadores profissionais do país recebe salários baixos, bem longe da imagem dos craques.",
        recsp(19),
        fontes(19)),
    "20": mc(
        "Crônica \"Declaração de amor\", de Clarice Lispector: \"amo a língua portuguesa\". Ela não é fácil, é um desafio para quem escreve; às vezes reage a um pensamento complicado. \"Um Camões e outros iguais não bastaram para nos dar para sempre uma herança de língua já feita. Todos nós que escrevemos estamos fazendo do túmulo do pensamento alguma coisa que lhe dê vida.\" Se fosse muda, escolheria o inglês, \"preciso e belo\"; mas queria mesmo era escrever em português.\n\nA pergunta: que trecho declara amor à língua acentuando seu **caráter patrimonial** e sua **capacidade de renovação**?",
        "O trecho com Camões junta as duas ideias: \"herança\" (patrimônio deixado pelos grandes escritores) e \"língua **já feita**\" que não basta \"para sempre\" (a língua continua sendo feita, renovada, por quem escreve). Resposta **B**.",
        {"A": "Fala da dificuldade (desafio), não de herança nem de renovação.",
         "C": "Mostra a renovação (dar vida ao pensamento), mas não o caráter de patrimônio.",
         "D": "Fala do encanto de uma língua pouco aprofundada; não menciona herança.",
         "E": "Fala do desejo de uma relação \"virgem\" com o português; não traz patrimônio nem renovação."},
        "Procure no texto a palavra \"herança\". Ela aparece junto de qual outra ideia?",
        recs(20),
        [cl(LP, LIT, "produção de textos literários, sua recepção e a constituição do patrimônio literário nacional", "Clarice Lispector: a língua como herança e criação"),
         cl(LP, TXT, "modos de organização da composição textual", "Localizar trecho que reúne duas ideias pedidas")],
        "**Objetivo:** localizar no texto o trecho que reúne duas ideias ao mesmo tempo.\n\n**O que facilita:** a palavra \"herança\" está só na alternativa B.\n\n**O que dificulta:** C também fala de renovação; o aluno precisa checar se o trecho tem **as duas** ideias."
        + inep(20),
        "Peça que a turma escreva uma \"declaração de amor\" curta a algo que usa todo dia (uma palavra, uma música, uma rua), no estilo de Clarice.",
        "A Unesco celebra o Dia Mundial da Língua Portuguesa em 5 de maio desde 2020.",
        recsp(20),
        fontes(20)),
    "21": mc(
        "Texto I: desenho a bico de pena de Oswaldo Goeldi (c. 1940): rua com casas, urubu, caveira, figuras sombrias e solitárias, traço nervoso. Texto II: \"Goeldi buscou refletir seu caminho pessoal e político, sua melancolia [...] cidades, peixes, urubus, caveiras, abandono, solidão, drama e medo\". As alternativas são imagens de outros artistas, cada uma com o movimento indicado: (A) Alfred Kubin, Expressionismo, *Sonho e desarranjo*; (B) Matisse, Fauvismo; (C) Diego Rivera, Muralismo; (D) Picasso, Cubismo; (E) Magritte, Surrealismo.\n\nA pergunta: Goeldi foi influenciado por um movimento europeu do início do século XX. As características dele aparecem na obra de quem?",
        "Melancolia, solidão, medo e traços distorcidos que expressam emoções interiores são marcas do **Expressionismo**. O desenho de Kubin (alternativa A) tem o mesmo clima sombrio e a mesma técnica de linhas carregadas. Goeldi, aliás, conheceu e se correspondeu com o próprio Kubin. Resposta **A**.",
        {"B": "O Fauvismo valoriza a cor pura e intensa; o desenho de Matisse é leve e decorativo, sem o clima de medo.",
         "C": "O Muralismo é mexicano (não europeu) e trata de temas sociais em grandes painéis.",
         "D": "O Cubismo decompõe as figuras em formas geométricas; não há drama nem melancolia no retrato de Stravinsky.",
         "E": "O Surrealismo explora o sonho e o absurdo; o casal de Magritte é enigmático, não sombrio como Goeldi."},
        "Liste as palavras do Texto II (melancolia, medo, solidão) e pergunte: qual movimento se dedicou a expressar essas emoções?",
        recs(21),
        [cl(ART, ARV, "Artes Visuais", "Oswaldo Goeldi e o Expressionismo (Alfred Kubin)"),
         cl(ART, ARV, "Conteúdos estruturantes das linguagens artísticas", "Vanguardas europeias: comparação de estilos")],
        "**Objetivo:** reconhecer características do Expressionismo e relacioná-las a uma obra brasileira.\n\n**O que facilita:** o Texto II lista os temas, e a imagem de Kubin é a única com clima sombrio. Foi a segunda questão mais fácil da prova, segundo os dados do INEP (só a 34 teve nota menor).\n\n**O que dificulta:** exige saber o que cada vanguarda propunha; C engana quem não percebe que o Muralismo não é europeu."
        + inep(21),
        "Mostre *O grito*, de Munch, ao lado de gravuras de Goeldi e peça que a turma descreva as emoções e os recursos de traço usados.",
        "Exposições de Goeldi em museus brasileiros nos últimos anos reforçaram sua importância como um dos pioneiros da gravura moderna no país.",
        recsp(21),
        fontes(21)),
    "22": mc(
        "Texto I: a língua ticuna é a língua indígena mais falada no Brasil (cerca de 40 mil falantes, no Alto Solimões). É uma língua isolada, sem parentesco com outras. Seu uso intensivo não é ameaçado pela convivência com falantes de outras línguas, porque nas aldeias **esses outros falantes são minoritários e acabam se submetendo à realidade ticuna**. Texto II: o inglês tornou-se **a língua franca da globalização**; no extremo oposto estão línguas de pequenas comunidades, e quase metade das 6 a 7 mil línguas do mundo pode desaparecer em 100 anos.\n\nA pergunta: as realidades das duas línguas se aproximam em função de quê?",
        "Cada uma, no seu espaço, é a língua dominante: o ticuna nas aldeias, onde os outros falantes se adaptam a ele; o inglês no mundo globalizado. O ponto comum é o **predomínio em relação às outras línguas de contato**. Resposta **D**.",
        {"A": "O inglês se expandiu pelo mundo; o ticuna se mantém numa região. O modo de expansão não é igual.",
         "B": "Os textos não comparam fala e escrita.",
         "C": "Só o Texto I fala de sintaxe (complexa); não há comparação de regras.",
         "E": "O Texto II fala de línguas em extinção, mas não atribui isso ao inglês, e o Texto I não diz que o ticuna faz línguas desaparecerem."},
        "No Texto I, quem se submete a quem? No Texto II, qual língua é a mais usada no mundo? O que os dois casos têm em comum?",
        recs(22),
        [cl(LP, TXT, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Línguas dominantes: ticuna nas aldeias e inglês no mundo"),
         cl(LP, "Funções da linguagem e comunicação (complemento)", "Intertextualidade", "Comparação entre dois textos sobre línguas")],
        "**Objetivo:** comparar dois textos e encontrar o ponto em comum.\n\n**O que facilita:** as expressões \"se submeter à realidade ticuna\" e \"língua franca\".\n\n**O que dificulta:** E mistura o tema do Texto II (extinção de línguas) com uma causa que nenhum dos textos afirma."
        + inep(22),
        "Peça que a turma pesquise uma língua indígena falada no próprio estado e onde ela é ensinada.",
        "Escolas indígenas bilíngues, previstas na legislação brasileira, ajudam a manter línguas como o ticuna em uso pelas novas gerações.",
        recsp(22),
        fontes(22)),
    "23": mc(
        "Canção \"As atrizes\", de Chico Buarque: ela sorria \"mas não me dava trela\", trocava de roupa na frente dele e ia dançar com outro; \"surgiram outras\", que \"sem nem olhar a minha cara / tomavam banho na minha frente / para sair com outro cara\". \"Porém nunca me importei / com tais amantes\" [...] \"Com tantos filmes / na minha mente / É natural que toda atriz / Presentemente represente / **Muito para mim**\".\n\nA pergunta: o compositor usa uma função da linguagem para marcar a subjetividade do eu lírico. Onde está marcada a intensidade da admiração?",
        "A função emotiva (foco em quem fala, nos sentimentos dele) aparece com força no fim: toda atriz \"representa muito para mim\". Há ainda um jogo de palavras: \"represente\" é atuar e também significar. Resposta **E**.",
        {"A": "Mostra a indiferença dela (\"não me dava trela\"), não a admiração dele.",
         "B": "Mostra as atrizes saindo com outro; descreve a cena, não o sentimento.",
         "C": "Também mostra a indiferença das atrizes (\"sem nem olhar a minha cara\").",
         "D": "Mostra a atriz escolhendo outros parceiros; é descrição da ação dela."},
        "Procure o verso em que o eu lírico fala de si mesmo e do que sente. Em qual alternativa aparece \"para mim\"?",
        recs(23),
        [cl(LP, FUN, "Funções da linguagem", "Função emotiva na canção As atrizes"),
         cl(LP, LIT, REP, "Jogo de palavras com representar")],
        "**Objetivo:** reconhecer a função emotiva e localizar o trecho em que ela se intensifica.\n\n**O que facilita:** \"muito para mim\" é a única marca clara do sentimento do eu lírico. Foi uma das mais fáceis da prova, segundo os dados do INEP.\n\n**O que dificulta:** as outras alternativas também têm \"minha frente\" e \"minha cara\", o que pode confundir quem procura só a primeira pessoa."
        + inep(23),
        "Ouça a canção com a turma e peça que identifiquem as duas camadas: as atrizes dos filmes e as mulheres da vida do eu lírico.",
        "Chico Buarque recebeu o Prêmio Camões em 2019, o mais importante da literatura em língua portuguesa.",
        recsp(23),
        fontes(23)),
    "24": mc(
        "Trecho da peça *Liberdade, liberdade* (1964), de Millôr Fernandes e Flávio Rangel. O ator avisa à plateia que é fundamental que \"cada um tome uma posição definida\", \"seja para a esquerda, seja para a direita\"; admite até posição neutra, \"de braços cruzados\". \"Mas é preciso que cada um, uma vez tomada sua posição, fique nela! Porque senão, companheiros, **as cadeiras do teatro rangem muito** e ninguém ouve nada.\"\n\nA pergunta: como o fragmento representa o impasse da sociedade diante do regime vigente?",
        "O texto finge falar de política (esquerda, direita, neutralidade) e no fim revela que fala da posição do corpo nas cadeiras. O humor nasce da **correlação entre o alinhamento político e a posição corporal dos espectadores** e, por trás da piada, fica a cobrança de que cada um se posicione diante do regime. Resposta **D**.",
        {"A": "O ranger das cadeiras é a \"virada\" da piada, não o impasse em si.",
         "B": "A neutralidade é apenas tolerada (\"admitimos mesmo\"), não apresentada como a melhor opção.",
         "C": "O trecho não menciona censura.",
         "E": "O espetáculo não é interrompido; o aviso faz parte da própria peça."},
        "Leia o texto duas vezes: primeiro pensando em política, depois pensando em cadeiras. Que relação o autor cria?",
        recs(24),
        [cl(LP, LIT, GEN, "Teatro de resistência: duplo sentido de tomar posição"),
         cl(ART, ARV, "Teatro", "Liberdade, liberdade (1964) e o teatro político")],
        "**Objetivo:** interpretar o duplo sentido num texto dramático de contexto político.\n\n**O que facilita:** a palavra \"companheiros\" e a referência a esquerda e direita.\n\n**O que dificulta:** A e E pegam o sentido literal do final e ignoram o sentido político."
        + inep(24),
        "Peça que a turma encene o trecho, com uma parte da plateia mudando de posição nas cadeiras para mostrar o efeito de humor.",
        "A peça estreou no Rio de Janeiro com o Grupo Opinião, pouco depois do golpe de 1964, e é lembrada como marco do teatro de resistência à ditadura.",
        recsp(24),
        fontes(24)),
    "25": mc(
        "Fragmento de resenha do livro *Uma noite em 67*, de Renato Terra e Ricardo Calil, na *CartaCapital*: aquela noite de outubro de 1967, final do III Festival da Record, \"parou o nosso país\"; Edu Lobo venceu com \"Ponteio\", Chico cantou \"Roda viva\", Caetano \"Alegria, alegria\" e Gil \"Domingo no parque\". O filme de 2010 agora virou livro, com a \"matéria bruta\" das entrevistas. \"Quem viu o filme **vai se deliciar** com as histórias [...] E quem não viu [...] tem diante de si um livro de histórias, pensando bem, de História.\"\n\nA pergunta: considerando os elementos do gênero, o que predomina nesse fragmento de resenha?",
        "A resenha apresenta o livro e o avalia: diz que quem viu o filme \"vai se deliciar\" e que é um livro \"de História\". Predominam **opiniões a respeito de uma obra sobre a cena musical de 1967**. Resposta **E**.",
        {"A": "Há qualificações rápidas (\"charmosa e iniciante\"), mas elas não predominam; servem para contextualizar.",
         "B": "O texto não discute polêmicas da música dos anos 1960.",
         "C": "Os relatos dos artistas estão no livro resenhado; o fragmento não os reproduz.",
         "D": "Não há explicação do quadro cultural da década; só a lembrança de uma noite."},
        "Qual é a função principal de uma resenha? Procure no último parágrafo as frases em que o autor avalia o livro.",
        recs(25),
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Resenha: apresentação e avaliação de obra"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Marcas de opinião em resenha cultural")],
        "**Objetivo:** reconhecer o traço predominante do gênero resenha.\n\n**O que facilita:** a avaliação explícita no fim do texto.\n\n**O que dificulta:** a maior parte do fragmento narra fatos de 1967, o que leva o aluno a marcar A, C ou D. Foi uma das questões difíceis da prova, segundo os dados do INEP."
        + inep(25),
        "Peça que a turma escreva uma resenha curta de um filme ou álbum recente, separando com cores a parte que informa e a parte que avalia.",
        "O documentário *Uma noite em 67* (2010) segue sendo referência para estudar a música popular brasileira dos anos 1960 e os festivais da canção.",
        recsp(25),
        fontes(25)),
}

salvar(PROVA, F)

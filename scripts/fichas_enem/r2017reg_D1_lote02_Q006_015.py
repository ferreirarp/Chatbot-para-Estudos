#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, salvar
from r2017reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
LP = "Língua Portuguesa"
LIT = "Estudo do texto literário"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
COE = "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto"
TXT = "Estudo do texto"
DIG = "Estudo dos gêneros digitais"
GRA = "Gramática da língua portuguesa (complemento)"

F = {
    "6": mc(
        "Reportagem da BBC Brasil: \"Romanos usavam redes sociais há dois mil anos, diz livro\". Segundo o autor Tom Standage, Cícero e outros membros da elite romana mandavam mensagens em rolos de papiro a uma rede de contatos; cada um **copiava o texto, acrescentava seus comentários e repassava adiante**. Também usavam tábuas de cera do tamanho de um tablet, levadas por mensageiro, em que o destinatário respondia embaixo.\n\nA pergunta: comparando tecnologias antigas e atuais, que característica do gênero mensagem perdura ao longo do tempo?",
        "Tanto no papiro romano quanto no Facebook, as pessoas recebem um texto, comentam e repassam. O que permanece é o **compartilhamento de informações**. Resposta **B**.",
        {"A": "Imediatismo é justamente o que mudou: hoje basta um clique; em Roma a mensagem dependia de escravos e mensageiros.",
         "C": "Os romanos acrescentavam comentários ao texto recebido, mas o que o texto destaca como comum às duas épocas é passar a informação adiante, não alterar o original.",
         "D": "Em Roma a troca era da elite; hoje as redes são de uso amplo. Isso não perdurou.",
         "E": "O perfil social dos participantes mudou (de uma elite para milhões de usuários)."},
        "Pense no que o Facebook e a tábua de cera romana têm em comum. O que as pessoas fazem com a mensagem que recebem?",
        recs(6),
        [cl(LP, DIG, "a função social das novas tecnologias", "Redes sociais antigas e atuais: compartilhamento de informações"),
         cl(LP, TXT, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Gênero mensagem ao longo do tempo")],
        "**Objetivo:** comparar práticas de comunicação de épocas diferentes e achar o que permanece.\n\n**O que facilita:** o texto descreve com clareza o \"copiar, comentar e repassar\" dos romanos.\n\n**O que dificulta:** quase nada; foi uma das mais fáceis da prova, segundo os dados do INEP. A e E descrevem justamente o que mudou."
        + inep(6),
        "Peça que a turma monte uma tabela com duas colunas (Roma antiga x hoje) e preencha: suporte, quem escreve, quem lê, velocidade, o que se faz com a mensagem.",
        "O compartilhamento rápido de mensagens também facilita a circulação de notícias falsas, tema frequente de campanhas de educação midiática.",
        recsp(6),
        fontes(6)),
    "7": mc(
        "Trecho do conto \"A causa secreta\", de Machado de Assis. Garcia se aproxima do cadáver de Maria Luísa, mulher de Fortunato, e beija-lhe a testa. Fortunato chega à porta, \"estacou assombrado\": aquilo podia ser o epílogo de um livro adúltero. Garcia tenta beijar de novo, mas cai em soluços, \"lágrimas de amor calado\". Fortunato, à porta, \"**saboreou tranquilo** essa explosão de dor moral que foi longa, muito longa, **deliciosamente longa**\".\n\nA pergunta: o narrador acompanha a perspectiva de Fortunato. O que singulariza esse procedimento?",
        "A última frase mostra o que Fortunato sente ao ver o sofrimento de Garcia: ele \"saboreia\" a dor e a acha \"deliciosamente longa\". O ponto de vista registra o **prazer da personagem em relação ao sofrimento alheio**. Resposta **D**.",
        {"A": "Ele suspeita do adultério, mas não reage com indignação; reage com prazer.",
         "B": "A tristeza é de Garcia; Fortunato não a compartilha.",
         "C": "O espanto aparece só no instante em que ele chega (\"estacou assombrado\"); o que marca o trecho é o prazer que vem depois.",
         "E": "O ciúme não é superado por comoção: Fortunato não se comove com a morte."},
        "Releia a última frase. Que palavras mostram o que Fortunato sente?",
        recs(7),
        [cl(LP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Foco narrativo em A causa secreta: o sadismo de Fortunato"),
         cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Realismo de Machado de Assis: análise psicológica")],
        "**Objetivo:** reconhecer o efeito do foco narrativo e o perfil psicológico de uma personagem machadiana.\n\n**O que facilita:** os termos \"saboreou\" e \"deliciosamente\" são fortes.\n\n**O que dificulta:** C usa uma informação verdadeira do texto (\"assombrado\"), mas secundária; A atrai quem pensa no ciúme comum."
        + inep(7),
        "Leia o conto inteiro com a turma (ele está em domínio público) e discuta: qual é, afinal, a \"causa secreta\" do título?",
        "O conto costuma ser lido como estudo do sadismo; personagens que sentem prazer com a dor alheia seguem presentes em séries e filmes de suspense.",
        recsp(7),
        fontes(7)),
    "8": mc(
        "Trecho de *Cibercultura*, de Pierre Lévy: a web é um imenso \"território\" em expansão, mas também oferece inúmeros \"mapas\", filtros e seleções para orientar o navegante. \"O melhor guia para a web é a própria web\", ainda que seja preciso paciência para explorá-la, arriscar-se a ficar perdido e ceder ao seu aspecto lúdico para descobrir, no desvio de um link, sites ligados aos nossos interesses e paixões, que vão alimentar \"nossa jornada pessoal\".\n\nA pergunta: diante da desorientação do usuário iniciante, que aspecto da internet Lévy destaca?",
        "Lévy diz que a própria web ensina a usar a web: explorando, se perdendo e brincando, o navegante descobre o que lhe interessa. Ele vê a internet como **espaço aberto para a aprendizagem**. Resposta **A**.",
        {"B": "Os \"mapas e filtros\" existem, mas o autor destaca que é preciso explorar por conta própria, não a quantidade de ferramentas.",
         "C": "O texto diz o contrário: a web oferece \"inúmeros mapas\".",
         "D": "A expansão do território aparece, mas não é o aspecto destacado; o foco é como o navegante aprende a se orientar.",
         "E": "O autor não fala em dificuldade de acesso; fala em paciência para explorar."},
        "O texto diz que é preciso \"aceitar a perda de tempo\" e \"arriscar-se a ficar perdido\". Para quê? O que o navegante ganha com isso?",
        recs(8),
        [cl(LP, DIG, "a função social das novas tecnologias", "Pierre Lévy: a web como espaço de aprendizagem autônoma"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Metáfora do território e dos mapas")],
        "**Objetivo:** reconhecer a tese de um texto teórico sobre a internet.\n\n**O que facilita:** a frase \"o melhor guia para a web é a própria web\".\n\n**O que dificulta:** a linguagem metafórica (território, mapas, navegante, jornada) e a alternativa C, que inverte o texto."
        + inep(8),
        "Proponha uma \"navegação livre\" de 10 minutos sobre um tema da aula e peça que cada aluno conte por quais links passou e o que aprendeu.",
        "Com a chegada de assistentes de inteligência artificial, o debate sobre aprender explorando a rede ou recebendo respostas prontas ganhou nova força.",
        recsp(8),
        fontes(8)),
    "9": mc(
        "Texto I: cantiga popular \"Terezinha de Jesus\" (\"de uma queda foi ao chão / acudiu três cavalheiros [...] o primeiro foi seu pai / o segundo, seu irmão / o terceiro foi aquele / a quem Tereza deu a mão\"). Texto II: comentário que diz que, para a ama e a criança, a cantiga falava do **casamento como destino natural da mulher** no Brasil patriarcal do século XIX, estabelecendo uma hierarquia de obediência (pai, irmão mais velho, marido).\n\nA pergunta: o comentário evoca a mobilização da língua oral que, em certos contextos, faz o quê?",
        "Segundo o Texto II, a cantiga, passada de boca em boca, ensinava às meninas o papel esperado delas. A língua oral, nesse caso, **reforça comportamentos e padrões culturais**. Resposta **E**.",
        {"A": "A cantiga mantém a ordem patriarcal; não abre espaço para ideias contrárias a ela.",
         "B": "O comentário mostra uma única hierarquia (pai, irmão, marido), não formas variadas de relação.",
         "C": "O nome \"de Jesus\" não torna a cantiga religiosa; o comentário fala de patriarcado e casamento.",
         "D": "A cantiga transmite um comportamento único esperado da mulher, não a diversidade."},
        "Segundo o Texto II, a cantiga \"prepara a moça para o seu destino\". Isso muda ou mantém os costumes?",
        recs(9),
        [cl(LP, TXT, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Cantiga popular e transmissão de valores patriarcais"),
         cl(LP, "Funções da linguagem e comunicação (complemento)", "Intertextualidade", "Comentário crítico sobre cantiga de roda")],
        "**Objetivo:** perceber a função social de textos orais tradicionais.\n\n**O que facilita:** o Texto II já faz a análise; basta resumi-la.\n\n**O que dificulta:** D (\"preserva a diversidade cultural\") soa positivo e é uma ideia comum sobre cultura popular, mas não é o que o comentário diz."
        + inep(9),
        "Peça que os alunos tragam cantigas de roda e brincadeiras da infância e analisem que papéis de homem e de mulher elas mostram.",
        "Releituras de cantigas infantis com mensagens novas (por exemplo, sem violência contra animais) mostram que essa tradição oral continua se transformando.",
        recsp(9),
        fontes(9)),
    "10": mc(
        "Trecho de *Infância*, de Graciliano Ramos: as moças tinham o costume de dizer o contrário do que queriam e elogiavam o \"paletó cor de macaco\" do narrador. Ele se envaideceu, mas os elogios (\"gabos\") se prolongaram e ele percebeu que zombavam. \"Não me susceptibilizei. **Longe disso**: achei curiosa aquela maneira de falar pelo avesso, diferente das grosserias a que me habituara. Em geral me diziam com franqueza que a roupa não me assentava no corpo.\"\n\nA pergunta: que expressão introduz um novo aspecto do tema, fazendo o texto progredir?",
        "Até \"não me susceptibilizei\", o texto conta a zombaria. \"Longe disso\" abre algo novo: a reação do menino, que achou **curiosa** a ironia das moças. É a expressão **\"Longe disso\"**. Resposta **D**.",
        {"A": "\"A singularidade\" retoma o hábito das moças (\"o vezo de afirmar o contrário\"), já apresentado.",
         "B": "\"Tais vantagens\" retoma as qualidades do paletó, citadas na frase anterior.",
         "C": "\"Os gabos\" retoma os elogios que já vinham sendo descritos.",
         "E": "\"Em geral\" detalha a comparação com as grosserias, que já tinha sido introduzida na frase anterior."},
        "Separe as expressões que **retomam** algo já dito (olhe para trás) da que **abre** algo novo (olha para a frente).",
        recs(10),
        [cl(LP, ASP, COE, "Retomada e progressão temática: expressões anafóricas x novo aspecto"),
         cl(LP, ARG, "organização e progressão textual", "Progressão do tema em fragmento de memórias de Graciliano Ramos")],
        "**Objetivo:** distinguir elementos de retomada (coesão referencial) de elementos que fazem o tema progredir.\n\n**O que facilita:** A, B e C são retomadas claras de palavras anteriores.\n\n**O que dificulta:** E também está no fim do trecho e parece abrir assunto; é preciso ver que ela continua a comparação com as \"grosserias\"."
        + inep(10),
        "Dê à turma um parágrafo e peça que circulem com uma cor as palavras que retomam algo e com outra as que introduzem informação nova.",
        "Ironia e \"falar pelo avesso\" estão em memes e comentários nas redes, onde a falta de tom de voz às vezes faz a ironia ser lida ao pé da letra.",
        recsp(10),
        fontes(10)),
    "11": mc(
        "Diagrama \"Novo consumidor social\" (Cipriani): uma pessoa no centro, cercada de características: usa novos canais *on-line* e ferramentas de comunicação; confia em conselhos de amigos *on-line*, conhecidos e estranhos; tende a comprar mais *on-line* do que *off-line*; quer dar *feedback* sobre o produto e o serviço; deseja uma experiência melhor *on-line* do que *off-line*; lê e cria avaliações, *rankings* e *posts* em *blogs*; quer encontrar pessoas que pensam como ele.\n\nA pergunta: pela associação das características, esse novo consumidor sofre influência de quê?",
        "Quase todos os balões falam de internet: comprar *on-line*, avaliar, dar *feedback*, confiar em conselhos de outros usuários. O novo consumidor é influenciado pela **cultura do comércio eletrônico**. Resposta **A**.",
        {"B": "Nenhum balão fala de preço.",
         "C": "Quem produz e divulga informação aqui é o próprio consumidor (avaliações, *feedback*), não as empresas.",
         "D": "O diagrama descreve **como** ele compra e se informa, não uma necessidade maior de consumir.",
         "E": "O enunciado diz que ele se comporta de modo **diferente** do consumidor tradicional."},
        "Conte quantas vezes aparecem as palavras *on-line*, *feedback*, *blogs* e *rankings*. O que elas têm em comum?",
        recs(11),
        [cl(LP, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Perfil do consumidor no comércio eletrônico"),
         cl(LP, "Funções da linguagem e comunicação (complemento)", "Linguagem verbal e não verbal", "Leitura de diagrama")],
        "**Objetivo:** fazer inferência a partir de informações de um diagrama.\n\n**O que facilita:** a repetição de *on-line*.\n\n**O que dificulta:** quase nada; foi uma das mais fáceis da prova, segundo os dados do INEP."
        + inep(11),
        "Peça que a turma refaça o diagrama com o comportamento dos próprios alunos ao comprar algo e compare com o original.",
        "Avaliações de outros clientes e vídeos de influenciadores pesam cada vez mais nas compras pela internet, e o Procon alerta para avaliações falsas.",
        recsp(11),
        fontes(11)),
    "12": mc(
        "Reportagem da *Superinteressante*: \"A língua tupi no Brasil\". Há 300 anos, em São Paulo de Piratininga, de cada cinco habitantes só dois sabiam português; o governador pediu a Portugal padres que falassem \"a língua geral dos índios\". O tupi paulista se espalhou com as bandeiras; muitos bandeirantes mal falavam português. Eles **batizaram lugares** como Avanhandava (lugar onde o índio corre), Pindamonhangaba (lugar de fazer anzol) e Itu (cachoeira). Misturado com palavras de muitas tribos e do português, o tupi virou a \"língua geral do sul\".\n\nA pergunta: quanto ao papel do tupi na formação do português brasileiro, o que se depreende?",
        "O texto dá exemplos concretos do que ficou do tupi: nomes de lugares que descrevem o próprio lugar (cachoeira, lugar de fazer anzol). O tupi **contribuiu efetivamente para o léxico, com nomes relativos aos traços dos lugares**. Resposta **A**.",
        {"B": "O tupi não originou o português de São Paulo; ele deu origem à \"língua geral\", que convivia com o português.",
         "C": "Os padres tiveram de aprender a língua geral; o texto liga a expansão do tupi ao isolamento e às bandeiras, não à catequese.",
         "D": "Palmares aparece só para identificar Domingos Jorge Velho; o texto não fala de mistura com línguas africanas.",
         "E": "O texto diz que muitos bandeirantes mal falavam português; a língua deles era o tupi paulista, não uma soma das duas."},
        "O texto traduz três nomes de cidades. O que esses nomes mostram sobre a herança do tupi?",
        recs(12),
        [cl(LP, ASP, REG, "Herança tupi no léxico: toponímia"),
         cl(LP, TXT, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Formação histórica do português brasileiro: língua geral paulista")],
        "**Objetivo:** reconhecer a contribuição das línguas indígenas para o português do Brasil.\n\n**O que facilita:** os exemplos de topônimos com tradução.\n\n**O que dificulta:** B e E misturam ideias do texto (língua geral, bandeirantes, português) de forma quase certa; é preciso ler com cuidado o que cada uma afirma."
        + inep(12),
        "Peça que a turma pesquise a origem do nome da própria cidade e de bairros próximos; muitos têm origem tupi.",
        "O IBGE registrou mais de 270 línguas indígenas faladas no Brasil no Censo de 2010; a Unesco lançou a Década Internacional das Línguas Indígenas (2022-2032).",
        recsp(12),
        fontes(12)),
    "13": mc(
        "Poema \"O farrista\", de Murilo Mendes (livro *História do Brasil*): \"Quando o almirante Cabral / **Pôs as patas** no Brasil / O anjo da guarda dos índios / Estava **passeando em Paris**.\" Quando voltou, \"o holandês já está aqui\". O anjo acha que \"é boa gente\", vai \"arejar outra vez\", faz \"barulho, vuco-vuco, / tal e qual o zepelim\", leva um vento, perde a memória \"e não voltou nunca mais\".\n\nA pergunta: que proposta da fase inicial do Modernismo transparece no eu lírico?",
        "O poema conta a chegada dos portugueses e holandeses com deboche: Cabral \"pôs as patas\", o anjo protetor dos índios estava passeando em Paris e sumiu. É uma releitura irreverente da colonização, que derruba a visão heroica da história oficial: o eu lírico **remonta ao colonialismo sob um viés iconoclasta** (que quebra ídolos). Resposta **B**.",
        {"A": "O poema não constrói um ideal de nação nem fala de integração entre regiões.",
         "C": "O \"anjo da guarda dos índios\" é usado com ironia; o poema não trata de mistura de religiões.",
         "D": "O poema não descreve a formação do povo brasileiro; satiriza a colonização.",
         "E": "Há expressões coloquiais (\"vuco-vuco\"), mas a pergunta é sobre o que o eu lírico faz com o tema; inovar no vocabulário é recurso, não a proposta central."},
        "Compare \"pôs as patas no Brasil\" com o modo como os livros escolares antigos falavam da \"descoberta\". Qual é a atitude do poeta?",
        recs(13),
        [cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Primeira fase do Modernismo: releitura irreverente da história do Brasil"),
         cl(LP, LIT, "processos de formação literária e de formação nacional", "Murilo Mendes, História do Brasil: sátira da colonização")],
        "**Objetivo:** relacionar um poema às propostas da primeira geração modernista (humor, paródia, revisão crítica da história).\n\n**O que facilita:** o humor (\"patas\", \"passeando em Paris\") é evidente.\n\n**O que dificulta:** a palavra \"iconoclasta\" pode ser desconhecida, e E (inovação linguística) também é traço modernista. Foi uma das questões difíceis da prova, segundo os dados do INEP."
        + inep(13),
        "Leia o poema ao lado de \"Erro de português\", de Oswald de Andrade, e compare as duas formas de rir da colonização.",
        "Em 2022, o centenário da Semana de Arte Moderna levou a novas leituras críticas do Modernismo e de sua relação com indígenas e negros.",
        recsp(13),
        fontes(13)),
    "14": mc(
        "Verbete \"Propaganda\" do *Dicionário de política* (Bobbio e outros): a propaganda apresenta **posições parciais, que refletem apenas o pensamento de uma minoria, como se exprimissem a convicção de uma população**; busca convencer o leitor de que ele está fora do caminho certo e induzi-lo a aderir às teses apresentadas, pelo \"conformismo induzido por pressões do grupo sobre o indivíduo isolado\".\n\nA pergunta: segundo o texto, as estratégias e a linguagem da propaganda favorecem o quê?",
        "O verbete diz que a propaganda faz a ideia de **uma minoria** parecer opinião de todos, pressionando o indivíduo a aderir. Ela favorece a **imposição das ideias e posições de grupos específicos**. Resposta **C**.",
        {"A": "A propaganda induz ao conformismo, não à reflexão.",
         "B": "É a armadilha: a propaganda **finge** expressar o pensamento das massas, mas reflete o de uma minoria.",
         "D": "Pressão do grupo não leva a decisão consciente; leva a adesão induzida.",
         "E": "A propaganda disfarça os interesses de quem a faz, apresentando-os como convicção geral."},
        "Leia de novo: \"como se exprimissem\". O que essa expressão revela sobre a quem a propaganda realmente serve?",
        recs(14),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Propaganda como imposição de ideias de minorias"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Conformismo induzido pela pressão do grupo")],
        "**Objetivo:** compreender o conceito de propaganda apresentado num verbete.\n\n**O que facilita:** o texto é curto e direto.\n\n**O que dificulta:** B usa a aparência que a propaganda quer criar; quem lê rápido cai nela."
        + inep(14),
        "Analise com a turma uma peça de propaganda política ou comercial e peça que identifiquem: de quem é a ideia e quem ela finge representar.",
        "Disparos em massa de mensagens e perfis automatizados nas redes (\"robôs\") são formas atuais de simular apoio da maioria, tema das discussões sobre regulação de campanhas.",
        recsp(14),
        fontes(14)),
    "15": mc(
        "Versos de um menino de 12 anos, publicados na revista *Língua Portuguesa*: \"Sítio Gerimum / Este é o meu lugar [...] / Meu Gerimum é com g / Você pode ter estranhado / Gerimum em abundância / Aqui era plantado / E com a letra g / Meu lugar foi registrado.\"\n\nA pergunta: qual o objetivo de grafar \"Gerimum\" com g?",
        "Pela norma-padrão, a palavra é \"jerimum\", com j. O menino sabe que o leitor pode estranhar, mas defende o \"g\" porque é assim que seu lugar foi registrado. A grafia serve para **reafirmar a forte relação do falante com seu lugar de origem**. Resposta **E**.",
        {"A": "O \"g\" não é uso informal da norma nacional; é o nome próprio do sítio, como foi registrado.",
         "B": "A norma-padrão é \"jerimum\", com j; o poema se afasta dela, não a confirma.",
         "C": "O poema não fala de mudanças na língua portuguesa ao longo do tempo.",
         "D": "Não há referência à diversidade étnica do país."},
        "O menino escreve \"Meu Gerimum\" e \"meu lugar\". O que o possessivo \"meu\" mostra?",
        recs(15),
        [cl(LP, ASP, REG, "Grafia de nome próprio como marca de identidade"),
         cl(LP, GRA, "Ortografia e acentuação", "Jerimum x Gerimum: norma ortográfica e topônimo")],
        "**Objetivo:** perceber que uma escolha de grafia pode ter sentido afetivo e identitário.\n\n**O que facilita:** o poema explica a própria escolha (\"meu lugar foi registrado\").\n\n**O que dificulta:** o aluno pode não saber que a forma padrão é com j e cair em B."
        + inep(15),
        "Peça que a turma pesquise nomes de cidades ou ruas com grafia antiga ou fora da norma atual (por exemplo, com \"y\" ou \"ph\") e discuta por que não foram mudados.",
        "Nomes de cidades e de pessoas podem manter grafias antigas mesmo depois das reformas ortográficas, como mostram vários municípios brasileiros.",
        recsp(15),
        fontes(15)),
}

salvar(PROVA, F)

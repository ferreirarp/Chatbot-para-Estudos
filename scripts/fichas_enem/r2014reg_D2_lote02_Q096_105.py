#!/usr/bin/env python3
"""ENEM 2014, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 96 a 105 (Linguagens)."""
from base import cl, mc, salvar
from r2014reg_D2_comum import PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026).
# Assaad: ?p= cujo resumo na busca descreve o conteúdo da questão (título genérico da plataforma).
registrar(96, "noticia-e-o-cartaz-abordam-questao-da-doacao-de-orgaos-ao-relacionar-os-dois-textos/", AS + "29441",
          AG + "linguagens/intertextualidade/06-enem-2014-a-noticia-e-o-cartaz-abordam-a-questao-da-doacao-de-orgaos-ao-relacionar-os-dois-textos-observa-se-que-o.php")
registrar(97, "o-boxe-esta-perdendo-cada-vez-mais-espaco-para-um-fenomeno-relativamente-recente-esporte/", AS + "29446")
registrar(98, "uso-de-suplementos-alimentares-por-adolescentes-evidencias-medicas-sugerem-que-suplementacao/", AS + "29445")
registrar(99, "joao-guedes-um-dos-assiduos-frequentadores-boliche-capitao-mudara-se-da-campanha/", AS + "29444")
registrar(100, "o-correr-da-vida-embrulha-tudo-vida-e-assim-esquenta-e-esfria-aperta/", AS + "29443")
registrar(101, "ha-qualquer-coisa-de-especial-nisso-de-botar-cara-na-janela-em-cronica-de-jornal/", AS + "29455",
          AG + "linguagens/coesao-textual/11-enem-2014-ha-qualquer-coisa-de-especial-nisso-de-botar-a-cara-na-janela-em-cronica-de-jornal-eu-nao-fazia-isso-ha.php")
registrar(102, "era-um-dos-meus-primeiros-dias-na-sala-de-musica/", AS + "29454",
          AG + "artes/musica/25-enem-2014-era-um-dos-meus-primeiros-dias-na-sala-de-musica-a-fim-de-descobrimos-o-que-deveriamos-estar.php")
registrar(103, "ha-tempos-que-leitura-esta-em-pauta/", AS + "29453",
          AG + "linguagens/estrategias-argumentativas/18-enem-2014-os-falantes-nos-textos-que-produzem-sejam-orais-ou-escritos-posicionam-se-frente-a-assuntos-que-geram.php")
registrar(104, "ha-uma-saida-para-escola-se-ela-quiser-ser-mais-bem-sucedida/", AS + "29452")
registrar(105, "os-meios-de-comunicacao-podem-contribuir-para-resolucao/", AS + "29451")

LP, EF, ART = "Língua Portuguesa", "Educação Física", "Artes"
TXT = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
COR = "Estudo das práticas corporais"
ARTE = "Produção e recepção de textos artísticos"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
COES = ("uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos "
        "ou à construção da micro estrutura do texto")
CTX = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, "
       "temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")

F = {
    96: mc(
        "Dois textos sobre doação de órgãos. O Texto I é uma notícia: seis estados (Acre, Distrito Federal, Espírito Santo, Paraná, Rio Grande do Norte e São Paulo) zeraram a fila de espera por transplante de córnea em 2012, graças ao aumento de doadores e de transplantes. O Texto II é um cartaz de campanha com o apelo \"Seja um doador de órgãos. Avise a sua família.\"\n\nA pergunta: ao relacionar os dois textos, como se classifica o cartaz?",
        "A notícia mostra um **resultado positivo**: mais doações permitiram zerar a fila **de córnea** em alguns estados. O cartaz **pede novas doações**. Os textos não se contradizem: um mostra que a doação funciona e o outro chama para doar, e a fila de outros órgãos e de outros estados continua. Por isso o cartaz é **complementar**: a notícia diz que a doação cresceu e o cartaz solicita doações. Resposta **B**.",
        {"A": "A notícia não diz que o país superou a necessidade de doação: fala só de córnea e só de seis estados.",
         "C": "A notícia informa; quem tenta convencer a doar é só o cartaz. Os textos têm intenções diferentes, por isso não são redundantes.",
         "D": "A notícia se entende sozinha; o cartaz não é necessário para completá-la.",
         "E": "Os dois textos são favoráveis à doação; não há posições opostas."},
        "Compare a finalidade de cada texto: um informa um resultado, o outro faz um pedido. Eles se opõem ou se somam?",
        recs(96),
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Notícia (informar) e cartaz de campanha (persuadir)"),
         cl(LP, FUN, "Intertextualidade", "Relação de complementaridade entre dois textos")],
        prof(96,
             "relacionar uma notícia e um cartaz sobre o mesmo tema, identificando a função de cada um.",
             "o cartaz traz um pedido explícito (\"Seja um doador\") e a notícia traz dados de aumento de doações.",
             "A atrai quem generaliza \"zerar a fila de córnea\" para \"não precisar mais de doadores\"; C atrai quem vê apenas o tema comum e ignora a diferença de intenção.",
             "A H22 pede relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos; aqui o passo decisivo é perceber que o tema é o mesmo, mas a notícia informa e o cartaz convoca, e por isso os textos se complementam."),
        "Leve outra notícia e outra peça de campanha sobre um mesmo tema (vacinação, doação de sangue) e peça que a turma classifique a relação entre elas: complementar, contraditória ou redundante.",
        "O Brasil mantém um dos maiores programas públicos de transplantes do mundo, e a recusa das famílias ainda é apontada como um dos principais obstáculos à doação; por isso as campanhas insistem em \"avise a sua família\".",
        recsp(96),
        fontes(96)),
    97: mc(
        "Trecho de reportagem da revista Veja (2011) sobre o MMA (Artes Marciais Mistas) e o UFC. O texto diz que o MMA tira espaço do boxe, descreve o ringue de oito cantos e afirma que, embora muitos o chamem de vale-tudo, isso ficou no passado: agora há regras e acompanhamento médico obrigatório para apagar o estigma negativo.\n\nA pergunta: que sentido têm as mudanças de regras incorporadas ao MMA?",
        "O texto aponta duas mudanças: **regras** e **acompanhamento médico obrigatório**. As duas servem para **limitar a violência** e **proteger os lutadores**, sem tirar o caráter de luta. O objetivo declarado é apagar o estigma de vale-tudo para que a modalidade seja aceita como **esporte de espetáculo**: grandes eventos, transmissões e público. Resposta **E**.",
        {"A": "O texto não fala em lazer nem em abrir a prática para diferentes populações; fala de um evento profissional.",
         "B": "É o contrário: as regras e o médico existem para reduzir a violência, não para aumentá-la.",
         "C": "A modalidade fica menos violenta, mas o texto não fala em levá-la às academias de ginástica nem em saúde.",
         "D": "O texto não trata do aperfeiçoamento técnico nem da defesa pessoal."},
        "Leia de novo o final do texto: para que servem as regras e o acompanhamento médico? E o que é o UFC: aula de academia ou evento com público?",
        recs(97),
        [cl(EF, COR, "as lutas", "MMA: de vale-tudo a modalidade regulamentada"),
         cl(EF, COR, "o esporte", "Esportivização e esporte-espetáculo")],
        prof(97,
             "reconhecer o sentido das mudanças de regras do MMA: limitar a violência e enquadrar a luta como esporte de espetáculo.",
             "o texto diz claramente que as regras e o acompanhamento médico vieram para apagar o estigma de vale-tudo.",
             "C atrai porque também fala em tornar a luta menos violenta; o aluno precisa notar que a segunda parte (academias, saúde) não está no texto.",
             "A H11 pede reconhecer a linguagem corporal como meio de interação social, considerando os limites de desempenho; aqui o passo decisivo é ver que as regras impõem limites ao corpo do lutador para preservar sua integridade e tornar a luta aceitável como espetáculo."),
        "Proponha que a turma compare as regras de uma luta tradicional (judô, capoeira) com as do MMA e discuta o que muda quando uma prática corporal vira espetáculo transmitido pela TV.",
        "O MMA segue entre os esportes de combate de maior audiência, e o debate sobre lesões e concussões em lutadores continua presente em várias modalidades de contato.",
        recsp(97),
        fontes(97)),
    98: mc(
        "Trecho de artigo do Jornal de Pediatria (2009) sobre suplementos alimentares e adolescentes. O texto diz que a suplementação pode ser útil para um pequeno grupo, como atletas competitivos com dieta desequilibrada; que adolescentes que praticam atividade física usam cada vez mais suplementos, muitas vezes acima das doses recomendadas; e que a mídia estimula esse uso ao divulgar o mito do corpo ideal, com a indústria investindo bilhões em propaganda.\n\nA pergunta: segundo o texto, a ingestão desses suplementos é o quê?",
        "O segundo parágrafo liga três ideias: a **mídia** veicula o **mito do corpo ideal**; a **indústria de suplementos** investe pesado em **propaganda** para convencer consumidores; e os **adolescentes**, em fase de autoafirmação, não medem esforços para atingir esse corpo. Logo, a ingestão é **estimulada pela indústria voltada para adolescentes que buscam um corpo ideal**. Resposta **B**.",
        {"A": "O texto diz o oposto: a suplementação pode ser benéfica só para um pequeno grupo.",
         "C": "O texto não indica suplementos para musculação nem para promoção da saúde.",
         "D": "Distúrbios metabólicos não são mencionados.",
         "E": "O texto fala de benefício possível para quem tem dieta desequilibrada e é atleta competitivo, não para quem não pratica atividade física."},
        "No segundo parágrafo, quem estimula o uso de suplementos e com que promessa?",
        recs(98),
        [cl(EF, COR, "exercício físico e saúde", "Uso de suplementos alimentares por adolescentes"),
         cl(EF, COR, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Mídia e o mito do corpo ideal")],
        prof(98,
             "identificar, num texto de divulgação médica, o fator que estimula o uso de suplementos por adolescentes.",
             "o texto nomeia diretamente a mídia, a propaganda da indústria e o mito do corpo ideal.",
             "o texto atribui o estímulo à mídia, e a alternativa fala em \"indústria\"; o aluno precisa ligar as duas pela frase sobre o investimento da indústria em propaganda.",
             "A H10 pede reconhecer a necessidade de transformação de hábitos corporais em função das necessidades cinestésicas; aqui o passo decisivo é separar a necessidade real (poucos casos, segundo o texto) da pressão da propaganda pelo corpo ideal, que leva adolescentes a exceder doses."),
        "Peça que os alunos analisem anúncios de suplementos nas redes sociais: que corpo aparece, que promessa é feita e se há alguma orientação de profissional de saúde.",
        "A venda de suplementos cresceu muito com as redes sociais e os influenciadores de academia, e órgãos de saúde alertam para o uso sem orientação, inclusive por adolescentes.",
        recsp(98),
        fontes(98)),
    99: mc(
        "Dois fragmentos de narrativas brasileiras contemporâneas. No Texto I (Cyro Martins, \"Porteira fechada\"), João Guedes deixa o campo e, após três anos de pobreza na cidade, morre sem dinheiro, dois meses depois de sair da cadeia, onde esteve preso por roubar uma ovelha; sua história se confunde com a da maioria dos moradores de uma cidadezinha na fronteira com o Uruguai. No Texto II (Rubem Fonseca, \"Feliz Ano Novo\"), o narrador procura emprego de todo jeito, mas pedem referências, e a única que ele tem é do diretor do presídio.\n\nA pergunta: em que as duas narrativas convergem?",
        "Nos dois textos, alguém sem recursos **não encontra oportunidade** e acaba na **criminalidade** ou preso a ela. No Texto I, o homem vem do **campo pobre** e se degrada na cidade até roubar. No Texto II, o ex-presidiário **não consegue emprego** na cidade. O ponto comum é que **a falta de oportunidades na cidade dialoga com a pobreza do campo rumo à criminalidade**. Resposta **C**.",
        {"A": "Os textos mostram causas sociais (pobreza, desemprego), não uma criminalidade inerente ao ser humano.",
         "B": "O Texto I se passa numa cidadezinha, não numa grande cidade; e o foco é a falta de saída, não a cidade como estímulo à violência.",
         "D": "O êxodo rural aparece só no Texto I, e a escolaridade não é mencionada em nenhum dos dois.",
         "E": "Não se fala de leis brandas; o narrador do Texto II procura emprego ativamente, o que contradiz a inércia."},
        "O que acontece com João Guedes ao sair do campo? E o que impede o narrador do Texto II de conseguir trabalho? O que os dois têm em comum?",
        recs(99),
        [cl(LP, LIT, "produção literária e processo social", "Campo, cidade, pobreza e violência na prosa contemporânea"),
         cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Diálogo entre Cyro Martins e Rubem Fonseca")],
        prof(99,
             "comparar dois fragmentos narrativos e identificar o ponto comum entre pobreza, falta de oportunidade e criminalidade.",
             "o enunciado já anuncia o elemento novo (violência e desemprego), e os dois textos mostram a falta de saída das personagens.",
             "B e D usam palavras do tema (grandes cidades, êxodo rural) e atraem quem lê só o enunciado; é preciso conferir cada parte da alternativa nos dois textos.",
             "A H15 pede estabelecer relações entre o texto literário e o momento de sua produção, situando aspectos do contexto histórico, social e político; aqui o passo decisivo é ler nos dois fragmentos a mesma situação social: o pobre sem oportunidade empurrado para o crime."),
        "Leia o conto \"Feliz Ano Novo\" (ou um trecho maior) com a turma e discuta por que o livro foi censurado em 1976. Compare com o tratamento do êxodo rural em \"Vidas secas\".",
        "A dificuldade de egressos do sistema prisional para conseguir emprego segue como tema de políticas de reinserção social e de debates sobre reincidência criminal.",
        recsp(99),
        fontes(99)),
    100: mc(
        "Trecho de \"Grande sertão: veredas\", de Guimarães Rosa, em que o narrador Riobaldo, ex-jagunço, diz: \"O correr da vida embrulha tudo. A vida é assim: esquenta e esfria, aperta e daí afrouxa, sossega e depois desinquieta. O que ela quer da gente é coragem.\"\n\nA pergunta: o desabafo de Riobaldo se aproxima de que gênero?",
        "**Aforismo** é uma frase curta que resume uma verdade geral sobre a vida, uma máxima. O trecho faz isso: em poucas palavras, define a vida por oposições (esquenta e esfria, aperta e afrouxa) e fecha com uma sentença de valor geral: \"O que ela quer da gente é coragem\". Não conta um fato nem uma história, mas formula uma **máxima**. Resposta **D**.",
        {"A": "Não há lembranças pessoais datadas nem registro do dia; o trecho é uma reflexão geral.",
         "B": "Fábula é uma narrativa, geralmente com animais, que termina em moral; aqui não há história.",
         "C": "Nenhum acontecimento é noticiado.",
         "E": "Crônica parte de fatos do cotidiano; o trecho não relata fato algum."},
        "O trecho conta algum fato ou faz uma afirmação geral sobre a vida? Que gênero reúne uma ideia geral em poucas palavras?",
        recs(100),
        [cl(LP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Aforismo dentro do romance: Guimarães Rosa"),
         cl(LP, TXT, "modos de organização da composição textual", "Características de gêneros: aforismo, fábula, crônica, diário, notícia")],
        prof(100,
             "reconhecer no trecho de Guimarães Rosa as marcas do aforismo.",
             "o trecho é curto, não narra fatos e termina numa sentença de valor geral; cada alternativa traz a justificativa junto do gênero.",
             "B atrai porque o trecho parece \"ensinar\" algo; o aluno precisa lembrar que fábula exige uma narrativa.",
             "A H1 pede identificar as diferentes linguagens e seus recursos expressivos como elementos de caracterização dos sistemas de comunicação; aqui o passo decisivo é reconhecer os recursos do aforismo (concisão, oposições, sentença geral) para caracterizar o gênero do trecho."),
        "Peça que a turma recolha outras frases de \"Grande sertão: veredas\" que circulam como citações (\"Viver é muito perigoso\") e discuta por que funcionam fora do romance.",
        "Frases de Guimarães Rosa circulam muito em redes sociais como citações soltas, muitas vezes sem a fonte; vale conferir a obra antes de compartilhar.",
        recsp(100),
        fontes(100)),
    101: mc(
        "Trecho de crônica de Lya Luft (\"Pensar é transgredir\", 2004): \"Há qualquer coisa de especial nisso de botar a cara na janela em crônica de jornal — eu não fazia isso há muitos anos, enquanto me escondia em poesia e ficção.\" A autora segue falando dos leitores que escrevem, dos recados que recebe (\"Você escreveu exatamente o que eu sinto\") e da \"brincadeira séria\" de escrever crônicas.\n\nA pergunta: quanto aos elementos de coesão do fragmento, qual afirmação está correta?",
        "Em \"Há qualquer coisa de especial **nisso** de botar a cara na janela em crônica de jornal\", o pronome **\"nisso\"** aponta para o que vem **depois**: o próprio trecho \"botar a cara na janela em crônica de jornal\". Um pronome que anuncia algo que ainda vai aparecer é chamado de **catafórico**. Assim, \"nisso\" introduz esse fragmento. Resposta **A**.",
        {"B": "\"Assim\" (\"andava meio assim\") indica um estado de ânimo e é explicado depois por \"é como me botarem no colo\", mas a frase compara, não repete a ideia com outras palavras; não é uma paráfrase.",
         "C": "\"Isso\" (\"eu não fazia isso\") retoma botar a cara na janela em crônica de jornal, não o esconder-se em poesia e ficção.",
         "D": "\"Alguns\" se refere a leitores que discorrem sobre o assunto, não à frase \"É isso que digo para meus pais\".",
         "E": "\"Essa\" acompanha \"brincadeira séria\", ou seja, o próprio ato de escrever crônicas, e não retoma \"janela do jornal\"."},
        "Leia a primeira frase e pergunte: \"nisso\" o quê? A resposta vem antes ou depois da palavra?",
        recs(101),
        [cl(LP, ALP, COES, "Pronomes demonstrativos: referência catafórica e anafórica"),
         cl(LP, GRA, "Morfologia (classes de palavras)", "Pronomes demonstrativos e contrações (nisso, isso, essa)")],
        prof(101,
             "identificar o referente de pronomes e advérbios que articulam as partes de uma crônica.",
             "o referente de \"nisso\" está logo depois dele, na mesma frase.",
             "C e E atraem porque \"isso\" e \"essa\" estão perto das expressões citadas; é preciso testar a substituição do pronome pelo referente proposto.",
             "A H18 pede identificar os elementos que concorrem para a progressão temática e para a organização e estruturação de textos; aqui o passo decisivo é ver que \"nisso\" anuncia o tema da crônica (escrever no jornal) e que \"isso\" o retoma logo depois."),
        "Faça um exercício de substituição: troque cada pronome do trecho pelo referente que a alternativa propõe e veja se a frase mantém o sentido.",
        "A crônica segue viva em colunas de jornal e em newsletters e blogs, e muitos cronistas relatam a relação direta com leitores pelas redes sociais.",
        recsp(101),
        fontes(101)),
    102: mc(
        "Trecho de \"O ouvido pensante\", de Murray Schafer. Numa aula, o autor pergunta à turma \"O que é música?\" e, em dois dias, descobre que as definições costumeiras não bastam. Ele explica que a vanguarda explora as fronteiras do som e cita John Cage, que \"abre a porta da sala de concerto e encoraja os ruídos da rua a atravessar suas composições\".\n\nA pergunta: o que essa frase sobre John Cage representa na proposta de Schafer?",
        "A \"porta aberta\" é uma **imagem** (metáfora): Cage deixa os **ruídos do mundo**, os sons que não são tradicionalmente musicais, entrarem na obra. O que Schafer destaca é a **intenção de tornar os sons extramusicais parte da música**, ampliando o que se chama de música. Resposta **D**.",
        {"A": "A porta é mesmo uma metáfora, mas para a entrada dos ruídos na música, não para a entrada de público numa arte que deixou de ser elitizada.",
         "B": "Lê a frase ao pé da letra; ela não fala da música sendo ouvida do lado de fora.",
         "C": "Cage é um exemplo da vanguarda, que rompe convenções; não é uma postura contra a música moderna nem conformista.",
         "E": "Atrair público não é o tema; o texto trata da definição de música."},
        "A frase deve ser lida ao pé da letra ou como imagem? O que entra pela \"porta\": pessoas ou sons?",
        recs(102),
        [cl(ART, ARTE, "Música", "John Cage e a incorporação de ruídos à música"),
         cl(ART, ARTE, "Conteúdos estruturantes das linguagens artísticas", "O que é música: som, ruído e silêncio")],
        prof(102,
             "interpretar a metáfora usada por Schafer para descrever a proposta musical de John Cage.",
             "o texto diz que Cage encoraja os ruídos da rua a atravessar suas composições, o que aponta para os sons extramusicais.",
             "A e B atraem quem lê a \"porta\" como entrada de pessoas ou saída do som; é preciso notar que o que atravessa a porta são ruídos.",
             "A H13 pede analisar as diversas produções artísticas como meio de explicar diferentes culturas, padrões de beleza e preconceitos; aqui o passo decisivo é perceber que Cage questiona o padrão do que é \"musical\" ao incluir ruídos na obra."),
        "Faça com a turma uma escuta de 4'33\" de Cage ou um minuto de silêncio na sala, anotando todos os sons percebidos, e discuta se aquilo pode ser música.",
        "Artistas contemporâneos e produtores de música eletrônica usam gravações de sons da cidade e da natureza em suas faixas, prática que dialoga com a proposta de Cage e de Schafer.",
        recsp(102),
        fontes(102)),
    103: mc(
        "Trecho de texto de Marisa Lajolo (\"Censura moralista\"). A autora lembra que a leitura está em pauta e, diz-se, em crise: fala-se da precariedade das práticas de leitura, da falta de familiaridade dos jovens com livros, da falta de bibliotecas, do preço dos livros. Mas, de um tempo para cá, pesquisas acadêmicas dizem que talvez não seja assim: os brasileiros leem, sim, só que leem livros que as pesquisas tradicionais não consideram.\n\nA pergunta: que posição a autora assume no texto?",
        "O texto tem duas partes. Primeiro, a autora **apresenta a opinião corrente** (\"diz-se\" que há crise). Depois, com **\"Mas\"**, ela traz o contraponto: **pesquisas acadêmicas** indicam que os brasileiros leem, só que leituras que as pesquisas tradicionais não contam. Assim, ela **questiona a existência de uma crise de leitura com base em dados de pesquisas acadêmicas**. Resposta **D**.",
        {"A": "O papel dos professores não é mencionado.",
         "B": "A crítica às pesquisas tradicionais é que elas não contam certos livros, não que culpem as bibliotecas.",
         "C": "O texto diz que as políticas educacionais passaram a investir em livros; não as critica.",
         "E": "A autora não atribui a crise aos jovens; ela põe em dúvida a própria crise."},
        "Procure o \"Mas\" no texto. O que vem antes dele é a opinião de quem? E o que vem depois?",
        recs(103),
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Contraposição de opinião corrente e dados de pesquisa"),
         cl(LP, TXT, LEIT, "Artigo de opinião sobre leitura no Brasil")],
        prof(103,
             "identificar a posição da autora diante da ideia de crise de leitura.",
             "a conjunção \"Mas\" marca a virada do texto e a autora cita expressamente as pesquisas acadêmicas.",
             "E atrai quem lê só o começo do texto, que lista os argumentos da crise; o aluno precisa perceber que eles são atribuídos a outros (\"diz-se\").",
             "A H4 pede reconhecer posições críticas aos usos sociais que são feitos das linguagens e dos sistemas de comunicação e informação; aqui o passo decisivo é reconhecer a posição crítica da autora frente ao discurso da crise de leitura, sustentada em pesquisas."),
        "Peça que cada aluno liste o que leu na última semana (incluindo fanfics, mangás, posts, livros religiosos) e discuta com a turma o que conta como \"leitura\" nas pesquisas.",
        "A pesquisa Retratos da Leitura no Brasil continua sendo a principal referência nacional sobre hábitos de leitura, e seus resultados reabrem a cada edição o debate sobre o que se considera leitor.",
        recsp(103),
        fontes(103)),
    104: mc(
        "Trecho de texto de Sírio Possenti (\"Gramática na cabeça\", 2011). O autor diz que a escola precisa aceitar a mudança da língua como fato, mas isso não significa aceitar qualquer forma nem deixar de corrigir. No mundo real da escrita não existe um único português correto: o estilo dos contratos não é o dos manuais de instrução, o dos juízes do Supremo não é o dos cordelistas, o dos editoriais não é o dos cadernos de cultura.\n\nA pergunta: se não há um único \"português correto\", o domínio da língua implica saber o quê?",
        "O autor mostra que **cada tipo de texto e cada situação** pedem uma forma de escrever: contrato, manual, sentença judicial, cordel, editorial. Dominar a língua, então, é saber **escolher a forma adequada** a cada caso. Isso é **adequar as formas da língua a diferentes tipos de texto e contexto**. Resposta **D**.",
        {"A": "Descartar a informalidade sempre seria impor um único \"correto\"; o cordel e certos textos de cultura usam outras marcas legitimamente.",
         "B": "O texto não liga a norma padrão ao alcance de circulação do texto.",
         "C": "O jornal aparece como exemplo de variação (editorial diferente do caderno de cultura), não como modelo da norma.",
         "E": "O autor diz que a escola deve continuar corrigindo; não manda desprezar as gramáticas."},
        "Os exemplos do texto (contratos, manuais, cordel, editoriais) mostram o quê sobre a forma de escrever? O que isso exige de quem escreve?",
        recs(104),
        [cl(LP, ALP, CTX, "Variação linguística e adequação ao contexto"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Gêneros diferentes, registros diferentes")],
        prof(104,
             "tirar a consequência da tese de Possenti: dominar a língua é adequar as formas ao texto e ao contexto.",
             "os exemplos do texto mostram, um a um, gêneros com estilos diferentes.",
             "E atrai quem entende \"não há um único português correto\" como \"vale tudo\"; o autor diz expressamente que a escola deve continuar corrigindo.",
             "A H27 pede reconhecer os usos da norma padrão da língua portuguesa nas diferentes situações de comunicação; aqui o passo decisivo é concluir que a norma padrão é uma das formas, usada conforme o gênero e a situação, e que dominar a língua é saber escolher."),
        "Peça que a turma reescreva a mesma informação (um aviso de reunião, por exemplo) em três gêneros: mensagem para amigos, e-mail para a direção e cartaz; depois compare as escolhas.",
        "O debate sobre linguagem neutra, gírias da internet e \"erros\" de português em redes sociais retoma a discussão de Possenti sobre norma, variação e adequação.",
        recsp(104),
        fontes(104)),
    105: mc(
        "Peça de campanha contra a violência sexual infantil. O desenho é uma figura escura, como um monstro de braços abertos, formada pelas letras da frase: \"Para algumas crianças o pesadelo chega antes do sono.\" Abaixo, o texto: \"Denuncie qualquer caso de violência sexual infantil. Ligue 100.\"\n\nA pergunta: a propaganda usa a metáfora do pesadelo para quê?",
        "O pesadelo é um sonho de **medo e angústia**. A frase \"o pesadelo chega antes do sono\" diz que, para a criança abusada, esse medo **é real e acontece acordada**. A metáfora serve para **dar a dimensão do sofrimento** que o abuso causa. Em seguida, a peça pede uma ação: \"Denuncie... Ligue 100\". Assim, ela dá a devida dimensão do abuso e enfatiza a importância da denúncia. Resposta **C**.",
        {"A": "A peça não se dirige às crianças nem explica perigos a elas; ela pede que o público denuncie.",
         "B": "A propaganda não denuncia casos concretos nem fala só de meninas; ela pede denúncias a quem souber de algum caso.",
         "D": "Nada no anúncio diz que a violência predomina à noite; \"antes do sono\" é parte da metáfora.",
         "E": "Lê a metáfora ao pé da letra: o pesadelo é imagem do sofrimento, não algo que a criança confunde com o abuso."},
        "O \"pesadelo\" aqui é um sonho de verdade ou uma comparação? O que a frase seguinte pede ao leitor?",
        recs(105),
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Propaganda de utilidade pública: metáfora e apelo à ação"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Imagem e texto numa campanha social")],
        prof(105,
             "interpretar a metáfora do pesadelo numa campanha contra a violência sexual infantil.",
             "o texto da peça termina com um pedido explícito de denúncia, que confirma a finalidade.",
             "D e E atraem quem lê \"antes do sono\" ao pé da letra; o aluno precisa ver que o pesadelo é uma imagem do sofrimento.",
             "A H2 pede recorrer aos conhecimentos sobre as linguagens dos sistemas de comunicação e informação para resolver problemas sociais; aqui o passo decisivo é perceber que a metáfora sensibiliza o público e prepara o pedido de denúncia, que é a ação proposta para enfrentar o problema."),
        "Peça que a turma crie uma peça de campanha para outro problema social usando uma metáfora e um pedido de ação, como neste anúncio; discuta o tema com cuidado e informe os canais de ajuda.",
        "O Disque 100 continua sendo o canal nacional para denunciar violações de direitos humanos, inclusive a violência sexual contra crianças e adolescentes, e o 18 de maio é o Dia Nacional de Combate ao Abuso e à Exploração Sexual de Crianças e Adolescentes.",
        recsp(105),
        fontes(105)),
}

salvar(PROVA, {str(k): v for k, v in F.items()})  # o JSON guarda chaves em texto

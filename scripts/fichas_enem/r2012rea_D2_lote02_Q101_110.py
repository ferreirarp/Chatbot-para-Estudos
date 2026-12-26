#!/usr/bin/env python3
"""ENEM 2012, 2ª aplicação, 2º dia (caderno 6): fichas das questões 101 a 110 (Linguagens)."""
from base import cl, mc, salvar
from r2012rea_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (finais da lista docs/status/listas/descomplica_2012rea_D2.txt).
# Nas 10, a frase "A resposta correta da questão N do segundo dia do Enem 2012 Segunda Aplicação ... é a alternativa X"
# traz o número da questão e a letra do gabarito oficial.
registrar("101", "segundo-dia/no-brasil-de-hoje-sao-falados-por-volta-de-200-idiomas/")
registrar("102", "segundo-dia/variacoes-e-mudancas-nas-linguas-estao-correlacionadas-fatores-sociais/")
registrar("103", "segundo-dia/nao-temos-o-direito-de-ficar-isolados-soa-contraditorio-mas-mesma-modernidade-que-quase-dizimou/")
registrar("104", "segundo-dia/em-variados-momentos-de-nossa-vida-precisamos-interpretar-diferentes-linguagens-dos-sistemas/")
registrar("105", "segundo-dia/cantora-afirma-que-nao-faz-questao-de-lancar-moda-mas-gosta-de-estar-bonitona-e-de-se-vestir-bem/")
registrar("106", "segundo-dia/e-meu-o-pais-que-trago-dentro-da-alma-entro-nele-sem-passaporte-como-em-minha-casa/")
registrar("107", "segundo-dia/os-conhecimentos-de-fisiologia-sao-aqueles-basicos-para-compreender-alteracoes-que-ocorrem/")
registrar("108", "segundo-dia/os-generos-textuais-nascem-emparelhados-necessidades-e-atividades-da-vida-sociocultural/")
registrar("109", "segundo-dia/eu-quero-ter-um-milhao-de-amigos-e-o-famoso-verso-da-linda-cancao/")
registrar("110", "segundo-dia/nos-terceiro-e-oitavo-versos-da-letra-da-cancao-constatase-que-o-emprego-das-palavras-cowboy/")

EF = "Educação Física"
ARTES = "Artes"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
FUN = "Funções da linguagem e comunicação (complemento)"
COR = "Estudo das práticas corporais"
DIG = "Estudo dos gêneros digitais"
PRT = "Produção e recepção de textos artísticos"
LIT = "Estudo do texto literário"
OUTRAS = "relações entre literatura, outras artes e outros saberes"
GRA = "Gramática da língua portuguesa (complemento)"

F = {
    "101": mc(
        "Texto do Ministério da Cultura sobre as línguas do Brasil. Hoje se falam cerca de 200 idiomas no país: perto de 180 línguas indígenas e cerca de 30 de comunidades de imigrantes, além das variações regionais e sociais do próprio português. Em 1500 eram faladas cerca de 1.078 línguas indígenas. O Estado português e, depois, o brasileiro impuseram o português como única língua legítima, num processo de \"glotocídio\" (eliminação de línguas). Só na primeira metade do século XX desapareceram 67 línguas indígenas; das 1.078, restavam cerca de 180 em 2000 (queda de 85%), e várias estão quase desaparecendo.\n\nO enunciado lembra que as línguas indígenas trouxeram novas palavras ao português do Brasil. A pergunta: o que se infere sobre a redução do número de línguas indígenas?",
        "O texto trata o desaparecimento das línguas como perda: fala em \"glotocídio\", em política de imposição do português e numa queda de 85%. Cada língua que some leva junto parte da cultura e da memória de um povo. Infere-se que a redução **ocasionou graves consequências para a preservação do nosso patrimônio linguístico e cultural, uma vez que a redução dessas línguas significa a perda da herança cultural de um povo**. Resposta **A**.",
        {"B": "O texto não fala de línguas que nascem para compensar as que morrem; mostra só a perda.",
         "C": "O texto mostra que a redução não foi natural, e sim resultado de uma política de imposição do português.",
         "D": "O texto diz que a política do Estado \"sempre foi\" reduzir as línguas; não houve mudança de posição.",
         "E": "A redução não é apresentada como renovação de vocabulário, e sim como eliminação de línguas."},
        "Procure no texto a palavra \"glotocídio\" e o que ela significa. Isso descreve um processo natural ou uma perda provocada?",
        recs("101"),
        [cl(POR, ALP, CONTEXTO, "Patrimônio linguístico e línguas indígenas"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Dados numéricos na argumentação")],
        prof("101",
             "reconhecer que a redução das línguas indígenas é apresentada como perda do patrimônio linguístico e cultural.",
             "o texto usa palavras fortes (\"glotocídio\", \"eliminação\", \"desaparecimento\") e números que mostram a perda.",
             "as alternativas erradas usam ideias da linguística (mudança e renovação das línguas) que soam verdadeiras em outros contextos.",
             "A H20 pede reconhecer a importância do patrimônio linguístico para a preservação da memória e da identidade nacional; aqui o passo decisivo é ler os números e o termo \"glotocídio\" como sinais de que a perda das línguas é uma perda cultural."),
        "Peça que os alunos listem palavras de origem indígena que usam no dia a dia (como \"pipoca\", \"capim\", \"mandioca\"). Depois, discutam o que se perde quando uma língua deixa de ser falada.",
        "A Unesco declarou o período de 2022 a 2032 como a Década Internacional das Línguas Indígenas.",
        recsp("101"),
        fontes("101")),
    "102": mc(
        "Tira em três quadros. Num sofá, um pai e o namorado da filha estão sentados. O pai diz: \"A minha filha só tem 18 aninhos!\". Depois: \"Você deve ser muito mais velho que a minha filha!\". O rapaz, irritado, responde: \"Vosmecê está emitindo uma parvoíce!\" (o senhor está dizendo uma bobagem).\n\nA pergunta: a dedução do pai é confirmada e gera humor porque o rapaz usa que tipo de vocabulário?",
        "O rapaz quer negar que é velho, mas fala \"vosmecê\" (forma antiga de \"você\") e \"parvoíce\" (bobagem), palavras que já quase não se usam. Sem querer, a fala dele confirma o que o pai suspeitava. O humor vem de um vocabulário **conservador, representado por uma fala arcaica para a geração atual**. Resposta **E**.",
        {"A": "\"Vosmecê\" e \"parvoíce\" não são palavras típicas da fala urbana atual.",
         "B": "O vocabulário não é simplesmente formal; é antigo, fora de uso, e é isso que o faz parecer velho.",
         "C": "As palavras não indicam classe social alta; indicam outra época.",
         "D": "É o contrário: são palavras que um jovem de hoje não usaria."},
        "Quem hoje diria \"vosmecê\" e \"parvoíce\"? O que essas palavras revelam sobre quem as usa?",
        recs("102"),
        [cl(POR, ALP, CONTEXTO, "Arcaísmos e variação entre gerações"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Humor em tirinha")],
        prof("102",
             "reconhecer o arcaísmo como marca da fala do rapaz e como fonte do humor da tira.",
             "\"Vosmecê\" é uma palavra que o aluno costuma reconhecer como antiga.",
             "\"parvoíce\" pode ser desconhecida, e B (\"formal\") parece descrever a fala; o aluno precisa ligar o vocabulário à idade, que é o assunto da tira.",
             "A H25 pede identificar, em textos de diferentes gêneros, as marcas linguísticas que singularizam as variedades linguísticas sociais, regionais e de registro; aqui o passo decisivo é perceber que \"vosmecê\" e \"parvoíce\" marcam a fala de outra geração e por isso confirmam a suspeita do pai."),
        "Peça que os alunos perguntem a avós ou pessoas mais velhas por palavras que elas usavam na juventude e que hoje quase não se ouvem. Depois, monte com a turma uma lista e discuta por que as palavras saem de uso.",
        "A cada nova edição, dicionários de língua portuguesa acrescentam palavras novas e marcam outras como antigas ou em desuso.",
        recsp("102"),
        fontes("102")),
    "103": mc(
        "Entrevista da revista Época (2012) com Almir Suruí, líder do povo suruí. A introdução diz que, em 2007, ele fechou uma parceria com o Google e levou a tecnologia às aldeias: os indígenas passaram a valorizar a história dos mais velhos, a guardar as tradições em vídeos e fotos on-line e a usar smartphones e GPS para delimitar suas terras e identificar desmatamentos ilegais. Na entrevista, ele diz: \"Nós, povos indígenas, não temos mais o direito de ficar isolados. Ao usar a tecnologia, valorizamos a floresta e criamos um novo modelo de desenvolvimento.\" E acrescenta que a tecnologia, usada de qualquer jeito, seria um risco, mas que o objetivo é valorizar o povo e buscar autonomia.\n\nA pergunta: Almir Suruí argumenta com base em que pressuposto?",
        "Para Almir Suruí, a tecnologia é aliada: com ela o povo guarda as tradições em vídeos e fotos, valoriza a história dos anciãos e protege o território. O pressuposto é que **as tecnologias da informação trazem novas possibilidades para a preservação de uma cultura**. Resposta **D**.",
        {"A": "A tecnologia ajudou a valorizar a história dos anciãos; não entrou em conflito com a memória oral.",
         "B": "As tradições foram afetadas, sim, mas de forma positiva: passaram a ser registradas em vídeos e fotos.",
         "C": "Ele diz o contrário: a tecnologia ajuda a criar \"um novo modelo de desenvolvimento\" e a combater o desmatamento.",
         "E": "Ele diz que os povos indígenas \"não têm mais o direito de ficar isolados\"."},
        "Liste o que os suruís fizeram com a tecnologia. Essas ações ajudam a manter ou a apagar a cultura deles?",
        recs("103"),
        [cl(POR, DIG, "a função social das novas tecnologias", "Tecnologia e preservação da cultura indígena"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Argumentação em entrevista")],
        prof("103",
             "identificar o pressuposto do entrevistado: a tecnologia pode ajudar a preservar uma cultura.",
             "a introdução e as respostas repetem exemplos positivos do uso da tecnologia.",
             "o texto começa dizendo que a ideia \"soa contraditória\", o que pode levar o aluno a A; ele precisa ver que a contradição é só aparente.",
             "A H30 pede relacionar as tecnologias de comunicação e informação ao desenvolvimento das sociedades e ao conhecimento que elas produzem; aqui o passo decisivo é ligar os usos citados (vídeos, GPS, diálogo) à preservação da cultura e do território suruí."),
        "Pergunte aos alunos como a tecnologia pode ajudar a guardar a memória da própria família ou do bairro (fotos, gravações, mapas). Depois, compare com o caso dos suruís.",
        "Hoje vários povos indígenas usam drones, celulares e mapas digitais para vigiar seus territórios contra o desmatamento e a invasão.",
        recsp("103"),
        fontes("103")),
    "104": mc(
        "Gráfico da revista Época com três linhas que mostram a pontuação em testes de três habilidades (numérica, verbal e capacidade de resolver problemas) em idades de 25 a 88 anos. A faixa de 39 a 67 anos aparece destacada em cinza. A habilidade numérica sobe um pouco até cerca de 46 anos e depois cai, chegando à pontuação mais baixa aos 88. A verbal sobe até cerca de 60 anos e cai depois. A capacidade de resolver problemas fica quase estável, perto de 50 pontos, entre 39 e 60 anos e depois cai.\n\nA pergunta: considerando que as habilidades variam com a idade, o que se constata pelo gráfico?",
        "Entre 40 e 60 anos, a habilidade verbal chega ao ponto mais alto e a capacidade de resolver problemas fica no seu melhor patamar; as duas só caem depois dos 60. Então, **as habilidades verbal e de resolução de problemas destacam-se entre 40 e 60 anos**. Resposta **A**.",
        {"B": "Entre 25 e 39 anos a habilidade numérica sobe um pouco; ela só cai depois dos 46.",
         "C": "A capacidade de resolver problemas sobe dos 25 aos 39 anos e fica estável até perto dos 60.",
         "D": "A queda geral começa por volta dos 60 anos, e não dos 40; a verbal ainda sobe entre 40 e 60.",
         "E": "Entre 60 e 80 anos a habilidade numérica cai bastante."},
        "Olhe a faixa cinza do gráfico. Quais linhas estão no ponto mais alto dentro dela?",
        recs("104"),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Leitura de gráfico de linhas"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Gráfico em reportagem")],
        prof("104",
             "ler um gráfico de linhas e comparar a variação de três habilidades com a idade.",
             "a faixa cinza destaca o intervalo em que as habilidades estão no auge.",
             "as três linhas se cruzam, e o aluno precisa seguir cada uma sem confundi-las; os intervalos das alternativas não coincidem exatamente com as marcas do eixo.",
             "A H2 pede recorrer aos conhecimentos sobre as linguagens dos sistemas de comunicação e informação para resolver problemas sociais; aqui o passo decisivo é seguir cada linha no intervalo pedido e comparar seus valores."),
        "Projete o gráfico e peça que cada grupo siga uma das linhas, descrevendo em uma frase como ela muda com a idade. Depois, junte as frases e confira cada alternativa.",
        "O IBGE projeta forte aumento da população brasileira com 60 anos ou mais nas próximas décadas.",
        recsp("104"),
        fontes("104")),
    "105": mc(
        "Notícia do Jornal do Brasil: \"Cantora afirma que não faz questão de lançar moda, mas gosta de estar 'bonitona' e de se vestir bem\". Numa entrevista a um telejornal, a cantora Adele disse: \"não faço questão de lançar moda. Música é para os ouvidos, não para os olhos. Vocês nunca vão me ver cantando de biquíni\". A notícia conta que o telejornal, com edição rápida e texto cheio de adjetivos, disse que a cantora põe nas músicas o rancor do sofrimento, e que o fim de dois namoros deu origem aos álbuns 19 e 21: \"é o meu jeito de superar a dor... funcionou\".\n\nA pergunta: o que as palavras da cantora sugerem sobre o comportamento dos artistas?",
        "Para Adele, \"música é para os ouvidos, não para os olhos\": o que importa é cantar bem, e não a roupa ou a exposição do corpo (\"nunca vão me ver cantando de biquíni\"). Suas palavras sugerem que **uma cantora competente constrói sua carreira pelo desempenho vocal, sendo pouco relevante o figurino usado em apresentações**. Resposta **B**.",
        {"A": "Quem rejeita a exploração da sensualidade é a cantora, e não a mídia.",
         "C": "É o contrário: ela diz que não faz questão de lançar moda.",
         "D": "A cantora fala do próprio trabalho, e não do que a plateia exige.",
         "E": "Ela não esconde o que sente; põe a dor nas músicas e fala dela na entrevista."},
        "Releia a frase \"Música é para os ouvidos, não para os olhos\". O que, para ela, deve chamar a atenção do público?",
        recs("105"),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Discurso citado em notícia"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Imagem do artista na mídia")],
        prof("105",
             "reconhecer a posição da cantora: o valor do artista está na música, e não na imagem.",
             "a frase \"Música é para os ouvidos, não para os olhos\" resume a opinião.",
             "o texto mistura a fala da cantora com comentários sobre o telejornal, e o aluno pode atribuir a opinião à mídia (A) ou ao público (D).",
             "A H4 pede reconhecer posições críticas aos usos sociais que são feitos das linguagens e dos sistemas de comunicação e informação; aqui o passo decisivo é separar a fala da cantora (entre aspas) do que a notícia diz sobre o telejornal."),
        "Peça que os alunos marquem com uma cor as falas da cantora e com outra as informações do jornal. Depois, perguntem: de quem é a opinião que a questão pede?",
        "Em 2021, Adele lançou o álbum \"30\", também inspirado num fim de relacionamento, desta vez o seu divórcio.",
        recsp("105"),
        fontes("105")),
    "106": mc(
        "Trecho de \"Um poema de Chagall\", tradução de Manuel Bandeira: \"Só é meu / O país que trago dentro da alma. / Entro nele sem passaporte / Como em minha casa. [...] As ruas me pertencem. / Mas não há casas nas ruas. / As casas foram destruídas desde a minha infância. / Os seus habitantes vagueiam no espaço / À procura de um lar. [...] Só é meu / O mundo que trago dentro da alma.\" Ao lado, a pintura \"Eu e a aldeia\" (1911), de Marc Chagall: o rosto de um homem e a cabeça de um animal se olham de perfil; dentro e em volta deles aparecem pequenas cenas da aldeia (casas, um camponês com uma foice, uma mulher ordenhando uma vaca).\n\nA pergunta: relacionando o poema e a pintura, percebe-se a ligação entre quê?",
        "O poema fala de um país e de casas que só existem \"dentro da alma\", porque foram destruídos desde a infância. A pintura mostra a aldeia como lembranças que flutuam em volta do rosto do homem. As duas obras ligam **a memória e a lembrança passadas no íntimo do enunciador**. Resposta **B**.",
        {"A": "O poema fala de perda e de casas destruídas, e não de alegria na produção das obras.",
         "C": "A aldeia aparece como lembrança interior, e não como refúgio na natureza.",
         "D": "Não há rancor no poema, nem referência ao ofício do artista.",
         "E": "Nem o poema nem a pintura tratam de exaustão ou medo do corpo do artista."},
        "No poema, onde fica o país do eu lírico? Na pintura, onde aparece a aldeia?",
        recs("106"),
        [cl(ARTES, PRT, "Artes Visuais", "Chagall e a memória da aldeia"),
         cl(POR, LIT, OUTRAS, "Poema e pintura de Chagall")],
        prof("106",
             "relacionar poema e pintura pelo tema comum da memória íntima da terra de origem.",
             "o verso \"Só é meu / O país que trago dentro da alma\" aponta para a memória.",
             "a pintura é complexa (formas sobrepostas, figuras pequenas) e exige atenção às cenas da aldeia dentro das figuras principais.",
             "A H14 pede reconhecer o valor da diversidade artística e das inter-relações de elementos que se apresentam nas manifestações de vários grupos sociais e étnicos; aqui o passo decisivo é ver que poema e pintura tratam a aldeia como lembrança guardada dentro do artista."),
        "Peça que os alunos desenhem ou descrevam um lugar da infância que só existe na memória deles. Depois, compare com a pintura de Chagall e com os versos de Bandeira.",
        "Marc Chagall nasceu em 1887 perto de Vitebsk, cidade que hoje fica em Belarus; \"Eu e a aldeia\" está no Museu de Arte Moderna de Nova York.",
        recsp("106"),
        fontes("106")),
    "107": mc(
        "Trecho dos Parâmetros Curriculares Nacionais de Educação Física (1997). A fisiologia estuda as alterações que ocorrem durante a atividade física (frequência cardíaca, gasto de calorias, perda de água e sais) e as de longo prazo (melhora cardiorrespiratória, aumento de massa muscular, força e flexibilidade). A bioquímica trata dos processos de produção de energia, eliminação e reposição de nutrientes. A biomecânica, ligada à anatomia, trata da adequação dos hábitos posturais, como levantar um peso ou equilibrar objetos.\n\nA pergunta: quais são exemplos das abordagens fisiológica, bioquímica e biomecânica, nessa ordem?",
        "Pelo texto: o **aumento da frequência cardíaca e da pressão arterial** é uma alteração durante o exercício (fisiologia); a **quebra da glicose na célula para produzir energia no ciclo de Krebs** é um processo de produção de energia (bioquímica); o **tamanho da passada na corrida** é uma questão de movimento e postura (biomecânica). Resposta **D**.",
        {"A": "Os dois primeiros itens estão trocados: a quebra da glicose é bioquímica, e a frequência cardíaca é fisiologia.",
         "B": "Os três estão fora de ordem: a quebra da glicose não é fisiologia, e a passada não é bioquímica.",
         "C": "A passada é biomecânica, e não fisiologia; a ordem pedida começa pela fisiologia.",
         "E": "Os dois últimos estão trocados: a passada é biomecânica, e a quebra da glicose é bioquímica."},
        "Para cada exemplo, pergunte: isso é uma reação do corpo, um processo dentro da célula ou um jeito de se movimentar?",
        recs("107"),
        [cl(EF, COR, "exercício físico e saúde", "Fisiologia, bioquímica e biomecânica do exercício"),
         cl(EF, COR, "condicionamentos e esforços físicos", "Respostas do corpo ao exercício")],
        prof("107",
             "classificar exemplos de um exercício nas abordagens fisiológica, bioquímica e biomecânica.",
             "o texto define cada abordagem e dá exemplos próximos aos das alternativas.",
             "as alternativas usam os mesmos três exemplos em ordens diferentes; um erro de atenção na ordem leva a outra letra.",
             "A H10 pede reconhecer a necessidade de transformação de hábitos corporais em função das necessidades cinestésicas; aqui o passo decisivo é aplicar as definições do texto a cada exemplo e conferir a ordem pedida."),
        "Faça três colunas no quadro (fisiologia, bioquímica, biomecânica) e peça que os alunos classifiquem exemplos do próprio treino: suor, cansaço muscular, postura ao levantar uma mochila.",
        "Relógios e pulseiras inteligentes medem a frequência cardíaca durante o exercício, um dado que antes exigia aparelho de laboratório.",
        recsp("107"),
        fontes("107")),
    "108": mc(
        "Anúncio classificado da Folha de S.Paulo (2012): \"MORUMBI PRÓXIMA AO COL. PIO XII. Linda residência rodeada por maravilhoso jardim com piscina e amplo espaço gourmet. 1 000 m² construídos em 2 000 m² de terreno, 6 suítes. R$ 3 200 000. Rua tranquila: David Pimentel.\" Seguem o código e o telefone.\n\nO enunciado diz que cada gênero textual tem função social, contexto de uso, objetivo e marcas linguísticas próprias. A pergunta: para convencer o leitor a comprar o imóvel, o classificado usa o quê?",
        "O anúncio enche os substantivos de qualidades: \"**linda** residência\", \"**maravilhoso** jardim\", \"**amplo** espaço gourmet\", \"rua **tranquila**\". São esses adjetivos que tornam o imóvel atraente. O classificado usa **uma riqueza de adjetivos que modificam os substantivos, revelando as qualidades do produto**. Resposta **B**.",
        {"A": "Não há verbos no imperativo (como \"compre\" ou \"visite\"); o texto quase não tem verbos.",
         "C": "Os itens listados não servem para dar certeza; o que persuade é a qualificação dada pelos adjetivos.",
         "D": "Os números (área, suítes, preço) informam dados objetivos; as qualidades positivas vêm dos adjetivos.",
         "E": "O anúncio não traz opinião de corretores."},
        "Sublinhe no anúncio as palavras que dizem como é cada coisa (a casa, o jardim, a rua). Que classe de palavras são elas?",
        recs("108"),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Anúncio classificado"),
         cl(POR, GRA, "Morfologia (classes de palavras)", "Adjetivos e qualificação")],
        prof("108",
             "reconhecer o uso de adjetivos como recurso persuasivo no classificado.",
             "os adjetivos (\"linda\", \"maravilhoso\", \"amplo\", \"tranquila\") estão bem visíveis.",
             "os numerais também aparecem bastante, e D parece correta; o aluno precisa ver que eles informam, e não qualificam.",
             "A H1 pede identificar as diferentes linguagens e seus recursos expressivos como elementos de caracterização dos sistemas de comunicação; aqui o passo decisivo é separar o que no anúncio informa (números) do que valoriza (adjetivos)."),
        "Peça que os alunos reescrevam o classificado sem nenhum adjetivo e comparem as duas versões. Qual delas vende melhor a casa, e por quê?",
        "Hoje a maior parte dos anúncios de imóveis está em portais e aplicativos, com fotos e vídeos, mas o texto continua usando adjetivos para valorizar o imóvel.",
        recsp("108"),
        fontes("108")),
    "109": mc(
        "Trecho do artigo \"Complexo de Roberto Carlos\", de Marcia Tiburi (revista Cult, 2011). A autora diz que o verso \"Eu quero ter um milhão de amigos\", da canção \"Eu quero apenas\", de Roberto Carlos, representa o desejo que está na base do sucesso das redes sociais. Na canção, era só metáfora de um desejo \"oceânico e inespecífico\" (desejar é desejar tudo). Mas quem participa de uma rede social \"ultrapassa o limite do desejo e entra na esfera da potencialidade de uma realização\", o que torna problemática a relação entre o real e o imaginário.\n\nA pergunta: para a autora, por que essas redes são eficazes?",
        "Para Tiburi, as redes funcionam porque prometem realizar um desejo que, na canção, era só imaginário: ter \"um milhão de amigos\". Elas alimentam a ideia de que esse desejo enorme pode virar realidade. As redes são eficazes porque **promovem a idealização exacerbada de vontades individuais**. Resposta **B**.",
        {"A": "A autora não diz que as redes resolvem a solidão; ela critica a relação que elas criam entre real e imaginário.",
         "C": "O texto não fala de preservar sentimentos; diz que as redes alteram o sentido das relações.",
         "D": "A autora não fala de vínculos fortes; ela questiona o sentido dessas relações.",
         "E": "O texto diz que as redes tornam \"problemática a relação entre o real e o imaginário\", e não que confirmam relações do mundo real."},
        "Na canção, ter um milhão de amigos era metáfora. O que muda, segundo a autora, quando alguém entra numa rede social?",
        recs("109"),
        [cl(POR, DIG, "a função social das novas tecnologias", "Redes sociais e desejo"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Intertextualidade com canção em artigo")],
        prof("109",
             "reconhecer a crítica da autora: as redes sociais funcionam porque estimulam um desejo idealizado.",
             "o verso de Roberto Carlos é conhecido e ajuda a entender a ideia de desejo exagerado.",
             "o texto é filosófico e abstrato (\"oceânico\", \"esfera da potencialidade\"); as alternativas positivas sobre redes (A, C e D) parecem razoáveis fora do texto.",
             "A H4 pede reconhecer posições críticas aos usos sociais que são feitos das linguagens e dos sistemas de comunicação e informação; aqui o passo decisivo é perceber que a autora critica as redes por transformarem um desejo imaginário em promessa de realização."),
        "Ouça a canção com a turma e pergunte: quantos \"amigos\" cada um tem numa rede social, e quantos são de fato amigos? Use as respostas para discutir a ideia do artigo.",
        "O debate sobre os efeitos das redes sociais na saúde mental, sobretudo de adolescentes, cresceu muito nos últimos anos.",
        recsp("109"),
        fontes("109")),
    "110": mc(
        "Trecho da canção \"João e Maria\" (1977), de Chico Buarque: \"Agora eu era herói / E o meu cavalo só falava inglês. / A noiva do cowboy / Era você, além das outras três. / Eu enfrentava os batalhões, / Os alemães e seus canhões. / Guardava o meu bodoque / E ensaiava o rock para as matinês.\"\n\nO enunciado diz que \"cowboy\" (terceiro verso) e \"rock\" (oitavo verso) mostram a influência de outra cultura na língua portuguesa. A pergunta: essas palavras são evidência de quê?",
        "\"Cowboy\" e \"rock\" são palavras do inglês usadas no português na forma original, sem adaptação. Elas mostram a influência da cultura americana (filmes de faroeste, música). São evidências de **estrangeirismo, que significa a inserção de termos de outras comunidades linguísticas no português**. Resposta **E**.",
        {"A": "Não são palavras de uma região do Brasil; vêm de outra língua.",
         "B": "As palavras não foram aportuguesadas: aparecem com a grafia do inglês (\"cowboy\", e não \"caubói\").",
         "C": "Não são termos de uma profissão ou área técnica.",
         "D": "Não são palavras antigas do português; são termos de outra língua."},
        "De que língua vêm as palavras \"cowboy\" e \"rock\"? Elas aparecem escritas como em português ou como no original?",
        recs("110"),
        [cl(POR, ALP, CONTEXTO, "Estrangeirismos"),
         cl(POR, LIT, OUTRAS, "Canção e influência da cultura americana")],
        prof("110",
             "reconhecer \"cowboy\" e \"rock\" como estrangeirismos.",
             "o próprio enunciado diz que as palavras vêm de \"outra realidade cultural\".",
             "B usa a ideia de palavra estrangeira e pode confundir; o aluno precisa notar que as palavras não foram aportuguesadas.",
             "A H26 pede relacionar as variedades linguísticas a situações específicas de uso social; aqui o passo decisivo é ligar o uso de \"cowboy\" e \"rock\" à brincadeira de infância influenciada pelos filmes e pela música americana."),
        "Peça que os alunos listem palavras estrangeiras que usam no dia a dia e classifiquem cada uma: mantém a grafia original (\"show\", \"mouse\") ou foi aportuguesada (\"futebol\", \"caubói\")?",
        "Palavras como \"delivery\", \"home office\" e \"live\" entraram no uso comum do português nos últimos anos, sobretudo durante a pandemia.",
        recsp("110"),
        fontes("110")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

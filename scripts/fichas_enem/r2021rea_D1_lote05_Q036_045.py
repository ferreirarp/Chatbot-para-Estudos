#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 36 a 45."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D1_CD1"
POR, ART = "Língua Portuguesa", "Artes"
TX = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
PA = "Produção e recepção de textos artísticos"
FUN = "Funções da linguagem e comunicação (complemento)"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
K = "https://old.kuadro.com.br/gabarito/enem%20ppl/2021/portugues/"


def kq(chave, caminho, desc):
    novo(chave, f"ENEM PPL 2021: {desc}, resolução comentada (Kuadro)", K + caminho, "comentario")
    return K + caminho


u36 = kq("k36", "enem-ppl-2021-texto-i-balla-g-voo-de-andorinhas-tm/72358", "Voo de andorinhas, de Giacomo Balla")
u37 = kq("k37", "enem-ppl-2021-vamos-ao-teatro-para-um-encontro-com/72359", "Peter Brook e a vida no teatro")
u38 = kq("k38", "enem-ppl-2021-a-inveno-de-hugo-cabret-o-livro-cont/72360", "resenha de A invenção de Hugo Cabret")
u39 = kq("k39", "enem-ppl-2021-e-c-t-tava-com-um-cara-que-carimba-p/72361", "canção E.C.T.")
u40 = kq("k40", "enem-ppl-2021-os-nmeros-preocupantes-sobre-a-sade-/72366", "rotulagem nutricional de alimentos")
u41 = kq("k41", "enem-ppl-2021-muitos-imigrantes-de-hunsrck-localiz/72368", "o hunsrückisch no Brasil")
u42 = kq("k42", "enem-ppl-2021-texto-i-texto-ii-quem-pensa-na-frent/72370", "campanhas de segurança no trânsito")
u43 = kq("k43", "enem-ppl-2021-texto-i-os-sculos-de-escravido-so-um/72373", "quilombolas e poema de Abdias Nascimento")
u44 = kq("k44", "enem-ppl-2021-espao-e-memria-o-termo-na-minha-casa/72375", "Espaço e memória (intertextualidade)")
u45 = kq("k45", "enem-ppl-2021-partindo-a-p-do-museu-mineiro-pelo-t/72377", "mapa do Circuito Praça da Liberdade")
EH42 = "https://enemhub.com.br/questao/enem-2021-ppl-portugues-024"
novo("eh42", "ENEM PPL 2021: relação entre textos sobre segurança no trânsito (EnemHub)", EH42, "comentario")

F = {
    "36": mc(
        "**Texto I:** pintura *Voo de andorinhas* (1913), do futurista italiano **Giacomo Balla**: as andorinhas aparecem **repetidas várias vezes** em posições ligeiramente diferentes, em faixas e traços que se sobrepõem. **Texto II:** o Futurismo quer representar não o momento da ação, mas **a velocidade** com que ela acontece: como pintar a velocidade das manobras de um pássaro em pleno voo?\n\nA pergunta: como os traços das andorinhas articulam instantaneidade e percepção?",
        "Balla repete a figura do pássaro e os traços do movimento, como numa foto de longa exposição. As **pinceladas repetitivas** criam o rastro do voo e **sugerem velocidade**, que é o tema do Futurismo. Resposta **C**.",
        {"A": "Não há decomposição gradual de **um** pássaro em partes (como no Cubismo); há repetição das figuras para mostrar o movimento.",
         "B": "As andorinhas continuam reconhecíveis; a pintura não é dominada pela abstração.",
         "D": "O recurso central não é a perspectiva nem o contraste de tons, mas a repetição que cria movimento.",
         "E": "Não há simetria nem contornos bem definidos; os contornos se multiplicam e se embaralham para dar a ideia de deslocamento."},
        "**Futurismo** = velocidade, máquina, movimento. Em pintura, o movimento aparece pela **repetição** das formas.",
        [rec("k36", "correta", "Kuadro")],
        [cl(ART, PA, "Artes Visuais", "Futurismo: representação da velocidade em Giacomo Balla"),
         cl(ART, PA, "Conteúdos estruturantes das linguagens artísticas", "Repetição de formas e pinceladas para sugerir movimento")],
        "**Objetivo:** relacionar procedimento pictórico à proposta de uma vanguarda.\n\n**O que facilita:** o Texto II diz que o tema é a velocidade.\n\n**O que dificulta:** A (decomposição) e B (abstração) lembram outras vanguardas, como o Cubismo e o Abstracionismo.\n\n**Dados do INEP:** habilidade H12 (reconhecer diferentes funções da arte, do trabalho da produção dos artistas em seus meios culturais); dificuldade mediana (cerca de 600 pontos).",
        "Mostre a obra *Dinamismo de um cão na coleira*, também de Balla, e fotografias de Muybridge e de longa exposição. Peça que os alunos desenhem um objeto em movimento usando repetição de contornos.",
        "Efeitos de *motion blur* (rastro de movimento) em fotos de celular, vídeos de esporte e animações digitais usam a mesma ideia que Balla explorou em 1913.",
        recp("k36"),
        (u36,)),
    "37": mc(
        "Trecho de Peter Brook, diretor de teatro inglês: vamos ao teatro para um encontro com a vida, mas, se não houver diferença entre a vida lá fora e a vida em cena, o teatro não terá sentido. A vida no teatro é **mais visível, mais vívida**; é a mesma coisa e, ao mesmo tempo, diferente. Ela é **mais compreensível e intensa porque é mais concentrada**: **a limitação do espaço e a compressão do tempo** criam essa concentração.\n\nA pergunta: como resumir a relação entre vida cotidiana e teatro segundo Brook?",
        "Para Brook, o teatro concentra a vida: num **espaço limitado** (o palco) e num **tempo comprimido** (a duração da peça), a vida fica mais intensa e compreensível. A alternativa C traduz isso de forma concreta: uma vida inteira pode acontecer e ser compreendida **em duas horas, num palco de dez metros quadrados**. Resposta **C**.",
        {"A": "A concentração de que Brook fala é da **vida em cena**, não da atenção do espectador.",
         "B": "Brook diz que, se não houver diferença, \"o teatro não terá sentido\"; é o contrário da alternativa.",
         "D": "Falas mais longas e palco mais bonito não aparecem no texto.",
         "E": "\"Mais visível\" no texto é sentido figurado (mais vívido); Brook não fala de volume ou ritmo da voz dos atores."},
        "Procure no texto as **causas** que o autor aponta: \"a limitação do espaço e a compressão do tempo\". A resposta certa as traduz.",
        [rec("k37", "correta", "Kuadro")],
        [cl(ART, PA, "Teatro", "Peter Brook: o teatro como concentração da vida no tempo e no espaço"),
         cl(POR, TX, LEIT, "Paráfrase de texto teórico sobre teatro")],
        "**Objetivo:** reconhecer a paráfrase correta de uma reflexão sobre teatro.\n\n**O que facilita:** a última frase do texto traz a explicação.\n\n**O que dificulta:** A usa a palavra \"concentrado\" em outro sentido (atenção do público), e E lê \"mais visível\" ao pé da letra.\n\n**Dados do INEP:** habilidade H12 (reconhecer diferentes funções da arte, do trabalho da produção dos artistas em seus meios culturais); fácil (cerca de 522 pontos).",
        "Peça que a turma escolha um episódio longo (uma semana de escola) e o transforme numa cena de cinco minutos. O exercício mostra na prática a \"compressão do tempo\" de que fala Brook.",
        "Peter Brook morreu em 2022, aos 97 anos; suas ideias de \"espaço vazio\" seguem influenciando grupos de teatro no Brasil e no mundo.",
        recp("k37"),
        (u37,)),
    "38": mc(
        "Texto do site *Canto dos Clássicos* sobre o livro **A invenção de Hugo Cabret**, de Brian Selznick. Resume o enredo (órfão que vive numa estação de trem em Paris e tenta consertar um autômato deixado pelo pai) e comenta: o **visual** é bonito e simbólico; as ilustrações **substituem as palavras** em vários trechos e simulam a experiência do cinema (páginas pretas como a escuridão da sala). Conclui: **\"Leitura rápida, experimental e muito interessante\"**.\n\nA pergunta: a que função social atendem os elementos do gênero?",
        "O texto é uma **resenha**: combina **síntese** do enredo com **avaliação** pessoal (\"muito bonito\", \"leitura rápida, experimental e muito interessante\"). Sua função é **oferecer ao leitor uma avaliação do livro por meio de uma síntese crítica**. Resposta **D**.",
        {"A": "O texto resume o começo da história, mas não explica os acontecimentos da narrativa.",
         "B": "O texto não é impessoal: há juízos de valor (\"muito bonito\", \"muito interessante\").",
         "C": "Não há uma tese defendida com argumentos ao longo do texto; há uma avaliação da obra.",
         "E": "O texto não diz que o tema interessa a um grande público; recomenda o livro em especial a quem gosta de história do cinema."},
        "**Resenha** = resumo + opinião. Ache no texto as frases que **avaliam** a obra.",
        [rec("k38", "correta", "Kuadro")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Resenha: síntese e avaliação de um livro"),
         cl(POR, TX, "modos de organização da composição textual", "Combinação de resumo e juízo de valor")],
        "**Objetivo:** reconhecer a função social do gênero resenha.\n\n**O que facilita:** as expressões avaliativas no fim do texto.\n\n**O que dificulta:** B (informar de modo impessoal) confunde resenha com resumo; E é atraente porque resenhas costumam divulgar obras.\n\n**Dados do INEP:** habilidade H3 (relacionar informações geradas nos sistemas de comunicação e informação, considerando a função social desses sistemas); dificuldade mediana (cerca de 607 pontos).",
        "Peça que os alunos sublinhem em uma cor o que é **resumo** e em outra o que é **opinião**. Depois, que escrevam uma resenha curta de um filme ou série que viram, seguindo a mesma estrutura.",
        "Resenhas em vídeo e em redes sociais (\"booktubers\" e \"booktokers\") se tornaram uma das principais formas de recomendação de livros entre jovens.",
        recp("k38"),
        (u38,)),
    "39": mc(
        "Letra da canção **\"E.C.T.\"** (Empresa de Correios e Telégrafos), de Carlinhos Brown, Marisa Monte e Nando Reis. O eu lírico estava com um funcionário dos Correios, que **por descuido abriu uma carta** devolvida. Ele diz que recebe de tudo pelo correio (dinheiro, foto 3x4), \"mas isso aqui, meu senhor, é uma **carta de amor**\". Só que o funcionário \"tem a língua solta\": **musicou a carta**, e o eu lírico **ouviu no rádio a sua carta de amor**.\n\nA pergunta: considerando o gênero carta de amor, a que se deve o conflito da canção?",
        "A carta de amor é um gênero **privado**: circula entre remetente e destinatário. O conflito nasce quando ela sai dessa esfera e vai parar **no rádio**, uma esfera pública, transformada em canção. Houve **alteração da esfera de circulação** específica do gênero. Resposta **D**.",
        {"A": "Não se trata de adequação dos interlocutores: o problema é justamente que a carta chegou a quem não devia (o funcionário e os ouvintes do rádio).",
         "B": "A canção se apropriou do **conteúdo** da carta, mas o conflito não está nas formas de expressão, e sim na exposição pública.",
         "C": "O propósito da carta (declarar amor a uma pessoa) **não** se mantém quando ela vira canção no rádio; é por isso que há conflito.",
         "E": "Transpor o amor para a música, em si, não é problema; o problema é a carta íntima ter sido divulgada."},
        "Pense em **onde** cada gênero circula: carta (privado) x rádio (público). O conflito está na mudança de lugar.",
        [rec("k39", "correta", "Kuadro")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Carta de amor e mudança de esfera de circulação"),
         cl(POR, ARG, "aspectos da dimensão espaçotemporal em que se produz o texto", "Do privado ao público: a carta que vira canção no rádio")],
        "**Objetivo:** reconhecer a esfera de circulação como elemento constitutivo do gênero.\n\n**O que facilita:** o verso final (\"Ouvi no rádio a minha carta de amor\").\n\n**O que dificulta:** foi uma das questões mais difíceis da prova. As alternativas usam termos técnicos parecidos (\"apropriação das formas\", \"propósito comunicativo\", \"transposição\"), e o aluno precisa saber o que é \"esfera de circulação\".\n\n**Observação sobre os dados:** no banco, a expressão \"Retrato de 3x4\" aparece como \"3£X£4\" (caractere corrompido); a ficha segue o sentido do texto impresso.\n\n**Dados do INEP:** habilidade H4 (reconhecer posições críticas aos usos sociais que são feitos das linguagens e dos sistemas de comunicação e informação); dificílima (cerca de 693 pontos).",
        "Ouça a canção na voz de Cássia Eller e discuta: o que muda quando uma mensagem privada (um áudio, um print de conversa) é exposta em público? Relacione com o vazamento de conversas nas redes.",
        "Exposição de mensagens privadas e prints de conversas nas redes sociais levanta debates sobre privacidade e sobre crimes previstos no Marco Civil da Internet e na LGPD.",
        recp("k39"),
        (u39,)),
    "40": mc(
        "Texto da *Gazeta do Povo*: dados preocupantes de sobrepeso, obesidade, diabetes e hipertensão mostram que o Brasil precisa reforçar políticas de **alimentação adequada**, e a **rotulagem** dos alimentos industrializados é uma delas. Há o **modelo semafórico** (cores indicando açúcar, gordura e sal) e o modelo chileno de **figuras pretas** com \"alto em açúcar\". Este seria, segundo alguns, o mais eficiente. O texto termina: **\"mais eficiente em informar ou em aterrorizar?\"**.\n\nA pergunta: o texto faz crítica a quê?",
        "A pergunta final é a crítica: o autor questiona se o modelo de **figuras pretas com alertas** informa ou só assusta. Ou seja, critica **a forma de organizar as informações nos rótulos**. Resposta **A**.",
        {"B": "As práticas de consumo e a saúde são o **contexto** que motiva a discussão; o alvo da crítica é o modelo de rótulo.",
         "C": "O texto liga hábitos alimentares a sobrepeso e doenças, mas não critica a relação com epidemias.",
         "D": "Os modelos estrangeiros são citados como alternativas; a crítica é a um modelo específico de rótulo, não às políticas de saúde desses países.",
         "E": "O texto não fala de desconhecimento da população sobre a composição dos alimentos."},
        "Em textos jornalísticos, a **pergunta final** muitas vezes revela a posição do autor. Veja a que ela se refere.",
        [rec("k40", "correta", "Kuadro")],
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica aos modelos de rotulagem nutricional frontal"),
         cl(POR, TX, LEIT, "Pergunta retórica como marca de posicionamento")],
        "**Objetivo:** identificar o alvo da crítica num texto opinativo.\n\n**O que facilita:** a pergunta final é direta.\n\n**O que dificulta:** o primeiro parágrafo fala de saúde e consumo, o que leva a B; é preciso ler até o fim.\n\n**Dados do INEP:** habilidade H4 (reconhecer posições críticas aos usos sociais que são feitos das linguagens e dos sistemas de comunicação e informação); difícil (cerca de 622 pontos).",
        "Leve embalagens de alimentos e compare os rótulos. Peça que os alunos discutam se a lupa de alerta ajuda ou assusta, e quem ganha ou perde com cada modelo de rótulo.",
        "Desde 2022 o Brasil adota a rotulagem nutricional frontal com uma **lupa** preta indicando alto teor de açúcar adicionado, gordura saturada e sódio, modelo inspirado no debate descrito no texto.",
        recp("k40"),
        (u40,)),
    "41": mc(
        "Reportagem da *Deutsche Welle*: imigrantes de **Hunsrück** (Alemanha) trouxeram ao Brasil, no século XIX, o **hunsrückisch**, que, em contato com o português, virou uma língua falada aqui há quase 200 anos. Desde 2007, **línguas de imigração se tornaram cooficiais em 19 municípios**, ensinadas nas escolas; em 2012, o hunsrückisch virou **patrimônio** do Rio Grande do Sul, sendo falado também em SC e ES.\n\nA pergunta: ao informar que o hunsrückisch é falado em regiões do país, o que o texto revela sobre o Brasil?",
        "Se, além do português, há línguas de imigração (e também indígenas) faladas e até cooficiais em vários municípios, o Brasil **não é monolíngue**: é **caracterizado pelo plurilinguismo**. Resposta **B**.",
        {"A": "O texto não fala de subordinação à cultura alemã; mostra uma língua que se misturou ao português.",
         "C": "\"Consagrado\" exagera: o texto mostra a diversidade, mas não diz que o país é reconhecido ou famoso por ela.",
         "D": "O ensino das línguas cooficiais é citado, mas o texto não avalia benefícios do ensino bilíngue.",
         "E": "Não há imposição: a língua veio com imigrantes e foi reconhecida por leis locais."},
        "Cuidado com palavras **fortes** nas alternativas (\"consagrado\", \"subordinado\", \"imposições\"). A resposta costuma dizer só o que o texto sustenta.",
        [rec("k41", "correta", "Kuadro")],
        [cl(POR, ASP, REG, "Plurilinguismo no Brasil: línguas de imigração"),
         cl(POR, TX, LEIT, "Reportagem sobre o hunsrückisch e a cooficialização de línguas")],
        "**Objetivo:** reconhecer o Brasil como país plurilíngue.\n\n**O que facilita:** o texto fala em \"nova língua\" e \"línguas cooficiais\".\n\n**O que dificulta:** C é muito próxima da resposta; a diferença está no exagero de \"consagrado\".\n\n**Dados do INEP:** habilidade H20 (reconhecer na língua portuguesa as manifestações de identidade, a variação e as relações entre culturas); difícil (cerca de 656 pontos).",
        "Mostre o mapa de línguas cooficiais em municípios brasileiros (alemão, italiano, pomerano e línguas indígenas como nheengatu, tukano e baniwa). Pergunte se alguém da turma tem família que fala outra língua.",
        "O Censo 2022 do IBGE registrou centenas de línguas indígenas faladas no Brasil, e municípios seguem aprovando leis de cooficialização de línguas.",
        recp("k41"),
        (u41,)),
    "42": mc(
        "**Texto I:** campanha do Detran-PR com quatro desenhos de **cadeirinhas de segurança** conforme a idade (bebê-conforto, cadeirinha, assento de elevação, cinto) e a recomendação de observar peso e altura, porque o cinto do carro é projetado para adultos. **Texto II:** \"Quem pensa na frente anda com segurança no banco de trás\": usar **SEMPRE** o cinto, **inclusive no banco de trás**; o uso de cinto e assentos infantis é lei, mas a maior razão é o **RESPEITO À VIDA**.\n\nA pergunta: o que os dois textos têm em comum?",
        "Os dois textos orientam sobre o **uso correto** dos itens de segurança: o I sobre o equipamento certo para cada idade da criança, o II sobre usar sempre o cinto e os assentos infantis no banco de trás. Ambos **advertem sobre a importância do uso adequado dos artigos de segurança no trânsito**. Resposta **A**.",
        {"B": "O Texto I explica que o cinto é feito para adultos, mas não critica isso; o Texto II não trata do assunto.",
         "C": "O Texto II fala de \"consequências de uma colisão\" de forma geral; nenhum dos dois dá exemplos de consequências.",
         "D": "Só o Texto II cita multa, e diz que a maior razão não é a multa, mas o respeito à vida.",
         "E": "O Texto II fala a passageiros em geral; não é um texto dirigido apenas aos pais."},
        "Em comparação de textos, a resposta precisa valer para **os dois**. Teste cada alternativa nos dois.",
        [rec("k42", "correta", "Kuadro"), rec("eh42", "enunciado", "EnemHub")],
        [cl(POR, TX, LEIT, "Comparação entre campanhas de segurança no trânsito"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Ilustrações e texto verbal em campanha educativa")],
        "**Objetivo:** identificar o ponto comum entre duas campanhas.\n\n**O que facilita:** o tema é claro e as duas peças são curtas.\n\n**O que dificulta:** quase nada; foi a questão mais fácil da prova (classificada pelo INEP como \"para não zerar\").\n\n**Dados do INEP:** habilidade H21 (reconhecer em textos de diferentes gêneros recursos verbais e não verbais utilizados com a finalidade de criar e mudar comportamentos e hábitos); nível \"para não zerar\" (cerca de 419 pontos).",
        "Peça que os alunos produzam um cartaz de campanha sobre outro item de segurança (capacete, faixa de pedestres), combinando imagem e uma frase de efeito como a do Texto II.",
        "O Código de Trânsito passou a exigir, desde 2021, o transporte de crianças de até 10 anos (ou até 1,45 m) no banco de trás e com dispositivo de retenção adequado.",
        recp("k42", "eh42"),
        (u42, EH42)),
    "43": mc(
        "**Texto I** (revista *Retratos*, do IBGE): a escravidão é tabu e vergonha, mas também motivo de **orgulho quando se evocam as lutas e estratégias de resistência**; histórias **transmitidas de geração em geração**, que dão sentido e identidade. Os **quilombolas** são grupos unidos por esse passado comum, com direitos territoriais reconhecidos pela Constituição de 1988. **Texto II** (poema de Abdias Nascimento): \"nossas costas chicoteadas / ontem / no pelourinho da escravidão / hoje / no pelourinho da discriminação / [...] em cada coração de negro / há um **quilombo pulsando** / em cada barraco / outro **palmares** crepita [...] nossa luta / atual e passada\".\n\nA pergunta: o que os dois textos apresentam em relação à história dos africanos escravizados?",
        "Os dois textos **lembram e honram a luta dos antepassados**: o I fala do orgulho da resistência e das histórias passadas de geração em geração; o II evoca quilombos e Palmares como algo que ainda \"pulsa\" no presente. Há **valorização da memória dos antepassados**. Resposta **C**.",
        {"A": "Nenhum dos textos expressa saudade da África como local de origem.",
         "B": "Os textos não atribuem culpa explicitamente ao europeu; o foco é a resistência dos escravizados.",
         "D": "Xangô aparece no poema como símbolo de luta, mas não há apelo à religiosidade dos mais velhos; e o Texto I não fala de religião.",
         "E": "Os direitos territoriais aparecem no Texto I, mas o poema não trata de direitos reconhecidos."},
        "Ache nos dois textos as palavras ligadas a **passado e transmissão**: \"geração em geração\", \"luta atual e passada\", \"quilombo pulsando\".",
        [rec("k43", "correta", "Kuadro")],
        [cl(POR, TX, LEIT, "Memória da resistência negra em texto informativo e poema"),
         cl(POR, LIT, "produção literária e processo social", "Poesia de Abdias Nascimento: quilombo e luta antirracista")],
        "**Objetivo:** identificar o ponto comum entre texto informativo e poema sobre a escravidão.\n\n**O que facilita:** as palavras \"orgulho\", \"resistência\", \"quilombo\", \"palmares\".\n\n**O que dificulta:** E vale só para o Texto I, e D pega um elemento só do poema.\n\n**Dados do INEP:** habilidade H22 (relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos); fácil (cerca de 533 pontos).",
        "Apresente Abdias Nascimento (criador do Teatro Experimental do Negro) e a história do Quilombo dos Palmares. Proponha uma pesquisa sobre comunidades quilombolas do estado.",
        "O Censo 2022 contou pela primeira vez a população quilombola do Brasil (cerca de 1,3 milhão de pessoas), e a titulação de territórios segue lenta.",
        recp("k43"),
        (u43,)),
    "44": mc(
        "Trecho acadêmico de J. F. P. Barros, **\"Espaço e memória\"**, sobre os terreiros de religiões de matriz africana (\"Na minha casa...\"). O autor afirma que o espaço é fundamental para a história de um povo e, para sustentar isso, **cita Halbwachs** (\"não há memória coletiva que não se desenvolva em um quadro espacial\") e **Muniz Sodré** (o terreiro como \"patrimônio simbólico do negro brasileiro\"), com indicação de ano e página.\n\nA pergunta: quais são as marcas da intertextualidade usada como estratégia argumentativa?",
        "Em textos acadêmicos, a intertextualidade aparece sobretudo como **citação de autores reconhecidos** (com sobrenome, ano e página). Ao trazer Halbwachs e Sodré, o autor apoia sua tese na **autoridade** desses estudiosos. Resposta **B**.",
        {"A": "As aspas marcam citações que o autor **apoia**, não que questiona.",
         "C": "A coordenação temporal de argumentos não é marca de intertextualidade.",
         "D": "Os autores citados concordam com a tese; não há pontos de vista antagônicos.",
         "E": "Os parênteses trazem a referência (autor, ano, página), não digressões do autor."},
        "Citação com **(AUTOR, ano, página)** = argumento de autoridade, marca típica da intertextualidade acadêmica.",
        [rec("k44", "correta", "Kuadro")],
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Argumento de autoridade: citações em texto acadêmico"),
         cl(POR, FUN, "Intertextualidade", "Citação direta como marca de intertextualidade")],
        "**Objetivo:** reconhecer marcas de intertextualidade no gênero acadêmico.\n\n**O que facilita:** as citações estão bem marcadas.\n\n**O que dificulta:** A e E falam de sinais gráficos que **aparecem** no texto (aspas, parênteses), mas lhes atribuem funções erradas.\n\n**Dados do INEP:** habilidade H24 (reconhecer no texto estratégias argumentativas empregadas para o convencimento do público); fácil (cerca de 548 pontos).",
        "Mostre como se faz uma citação em trabalho escolar (direta e indireta, com referência) e peça que os alunos reescrevam um parágrafo de redação acrescentando uma citação de autoridade.",
        "Terreiros de candomblé vêm sendo tombados como patrimônio cultural, e casos de intolerância religiosa contra religiões de matriz africana seguem em debate.",
        recp("k44"),
        (u44,)),
    "45": mc(
        "Mapa do **Circuito Praça da Liberdade**, em Belo Horizonte, com 16 atrações numeradas e ícones de serviços: café, restaurante, **livraria**, lojas, acessibilidade, audioguia e **tradução em Libras**.\n\nA pergunta: saindo a pé do **Museu Mineiro** (9) pelo trajeto mais curto até a **próxima atração com tradução em Libras, alimentação e venda de livros**, em frente a que lugar o leitor passará?",
        "Primeiro, filtrar pela legenda: têm Libras + café/restaurante + livraria o **Espaço do Conhecimento UFMG** (2) e o **Centro Cultural Banco do Brasil** (12); o MM Gerdau (3) tem Libras e alimentação, mas não livraria. O Museu Mineiro fica na Av. João Pinheiro, ao lado do CCBB, que é o mais próximo. No caminho até ele, passa-se em frente à **Casa do Patrimônio Cultural de Minas Gerais** (11). Resposta **E**.",
        {"A": "A Escola de Design (5) fica do outro lado da praça, no caminho para o norte, e não tem os serviços pedidos.",
         "B": "A Academia Mineira de Letras (8) fica na direção oposta, na Rua dos Aimorés.",
         "C": "O Museu das Minas e do Metal (3) tem Libras e alimentação, mas **não tem livraria**, e fica mais longe que o CCBB.",
         "D": "O Espaço do Conhecimento (2) atende aos critérios, mas fica bem mais longe; o trajeto mais curto leva ao CCBB."},
        "Resolva em duas etapas: **1)** filtre pela legenda quem tem os três ícones; **2)** veja qual está mais perto do ponto de partida e o que fica no caminho.",
        [rec("k45", "correta", "Kuadro")],
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Leitura de mapa turístico com legenda de ícones"),
         cl(POR, TX, LEIT, "Localização de informações em infográfico")],
        "**Objetivo:** usar a legenda de um mapa para resolver um problema prático.\n\n**O que facilita:** os ícones são claros.\n\n**O que dificulta:** é preciso cruzar três critérios ao mesmo tempo, e o MM Gerdau (C) atende a dois deles.\n\n**Dados do INEP:** habilidade H2 (recorrer aos conhecimentos sobre as linguagens dos sistemas de comunicação e informação para resolver problemas sociais); fácil (cerca de 553 pontos).",
        "Imprima um mapa do bairro da escola e peça que os alunos criem uma legenda de serviços (farmácia, ponto de ônibus, acessibilidade) e formulem perguntas como a do ENEM para os colegas.",
        "A acessibilidade em museus (Libras, audiodescrição, rampas) é exigida pela Lei Brasileira de Inclusão (2015) e ainda é desigual entre as instituições culturais.",
        recp("k45"),
        (u45,)),
}

salvar(PROVA, F)

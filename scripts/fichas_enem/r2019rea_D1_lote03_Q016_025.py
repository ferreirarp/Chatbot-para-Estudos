#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, novo, rec, recp, salvar
from r2019rea_D1_comum import (ARG, ASP, COES, DIG, FUN, GENLIT, LEIT, LIT, MODOS, POR, PROCLIT, PROVA, REG,
                               REPLIT, TX, inep, pa)

k16, u16 = pa("16", "10 anos de hashtag")
k17, u17 = pa("17", "transgênicos: Greenpeace e OMS")
k18, u18 = pa("18", "Slow Food e o marcador agora")
k19, u19 = pa("19", "Lima Barreto e o folhetim romântico")
k20, u20 = pa("20", "campanha de doação de sangue com caneta")
k21, u21 = pa("21", "cadeirinha infantil Isofix")
k22, u22 = pa("22", "carta de 1807: nem por bem, nem por mar")
k23, u23 = pa("23", "diferença entre publicidade e propaganda")
k24, u24 = pa("24", "A máquina extraviada, de J. J. Veiga")
k25, u25 = pa("25", "Biografia de Pasárgada, de Manuel Bandeira")

AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
U18A = AG + "linguagens/educacao-fisica/20-enem-ppl-2019-algumas-palavras-funcionam-como-marcadores-textuais-atuando-na-organizacao.php"
U19A = AG + "literatura/pre-modernismo/01-enem-ppl-2019-a-nossa-emotividade-literaria-so-se-interessa-pelos-populares-do-sertao-unicamente-porque-sao.php"
U25A = AG + "literatura/modernismo/03-enem-ppl-2019-o-texto-e-um-depoimento-de-manuel-bandeira-a-respeito-da-criacao-de-um-de-seus-poemas-mais.php"
novo("ag19r18", "ENEM PPL 2019: marcadores textuais, o agora no texto Slow Food (resolução, Projeto Agatha)", U18A, "comentario")
novo("ag19r19", "ENEM PPL 2019: Lima Barreto, a nossa emotividade literária (resolução, Projeto Agatha)", U19A, "comentario")
novo("ag19r25", "ENEM PPL 2019: Biografia de Pasárgada, de Manuel Bandeira (resolução, Projeto Agatha)", U25A, "comentario")
U21Q = "https://www.qconcursos.com/questoes-do-enem/questoes/a2af0d14-b6"
novo("qc19r21", "ENEM PPL 2019: cadeirinha Isofix (questão com comentários, Qconcursos)", U21Q, "comentario")

F = {
    "16": mc(
        "Texto da AFP (*Exame*, 2017), **\"10 anos de hashtag: a ferramenta que mobiliza a internet\"**: a hashtag completou dez anos acompanhando grandes eventos, com efeito de mobilização e expressão de emoção e humor. Foi proposta em 2007 por Chris Messina, no Twitter, para **reagrupar mensagens sobre um mesmo assunto** (#barcamp). Hoje as palavras-chave são citadas 125 milhões de vezes por dia e já serviram de **trampolim para mobilizações em massa**, como #BlackLivesMatter e #OccupyWallStreet.\n\nA pergunta: o que o texto evidencia ao contar a história e os usos da hashtag?",
        "A hashtag nasceu com uma função técnica e modesta (agrupar mensagens de um tema). Usada pela sociedade, ganhou outras funções (expressar emoção e humor, mobilizar protestos) e um alcance enorme (125 milhões de citações por dia). Ou seja, a incorporação **flexibilizou** (novos usos) e **potencializou** (mais força) o recurso. Resposta **B**.",
        {"A": "O uso original (agrupar mensagens) continua existindo; os novos usos se somam a ele.",
         "C": "O texto mostra um recurso em transformação; não diz que seu uso ficou fixado de forma definitiva.",
         "D": "O texto diz que a hashtag serviu de trampolim para mobilizações, não que seja o **principal** meio de mobilização.",
         "E": "Os dez anos são só a data comemorada; o texto não diz que a hashtag demorou esse tempo para ficar conhecida."},
        "Compare a **função original** da hashtag (1º e 2º parágrafos) com os **usos atuais** (3º e 4º parágrafos). O que mudou?",
        [rec(k16, "correta", "Plataforma Assaad")],
        [cl(POR, DIG, "os recursos linguísticos e os gêneros digitais", "Hashtag: de agrupador de mensagens a ferramenta de mobilização"),
         cl(POR, DIG, "a função social das novas tecnologias", "Mobilizações sociais pela internet")],
        "**Objetivo:** reconhecer a ampliação de funções de um recurso dos gêneros digitais.\n\n**O que facilita:** o texto apresenta a história em ordem cronológica.\n\n**O que dificulta:** D e E trazem afirmações exageradas a partir de dados reais do texto (mobilização, dez anos).\n\n" + inep("H4", "mediana", 613),
        "Peça que os alunos pesquisem uma hashtag que marcou um movimento social brasileiro e descrevam como ela foi usada além do simples agrupamento de posts.",
        "Hashtags seguem organizando campanhas e protestos, embora o algoritmo das redes tenha mudado a forma como os temas ganham visibilidade.",
        recp(k16, "assaad19_indice"),
        (u16,)),
    "17": mc(
        "**Texto I** (Greenpeace): a introdução de transgênicos expõe a biodiversidade a sérios riscos (perda do patrimônio genético, mais agrotóxicos), torna os agricultores reféns de poucas empresas e **põe em risco a saúde de agricultores e consumidores**. **Texto II** (BBC): segundo OMS, FAO e academias de ciência, os alimentos geneticamente modificados **não representam risco à saúde maior** que os obtidos por cruzamento tradicional; a OMS não encontrou nenhum caso de efeito sobre a saúde.\n\nA pergunta: no que se refere às posições defendidas, o que os dois textos fazem?",
        "O Texto I afirma que os transgênicos põem em risco a saúde de consumidores; o Texto II afirma que eles não oferecem risco maior que os alimentos tradicionais. Os textos **divergem sobre a segurança do consumo** de alimentos geneticamente modificados. Resposta **C**.",
        {"A": "Só o Texto I revela preocupação; o Texto II é tranquilizador.",
         "B": "Só o Texto I destaca riscos à saúde; o Texto II nega esses riscos.",
         "D": "Nenhum dos dois pede mais estudos: um condena, o outro considera seguros.",
         "E": "Os textos não discutem a validade das pesquisas; divergem sobre o resultado (há ou não risco)."},
        "Em questões com dois textos, resuma a posição de cada um em **uma frase** e compare: concordam ou discordam? Em quê?",
        [rec(k17, "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Posições opostas sobre a segurança dos transgênicos"),
         cl(POR, TX, LEIT, "Comparação entre texto de ONG e reportagem")],
        "**Objetivo:** comparar pontos de vista de dois textos sobre o mesmo tema.\n\n**O que facilita:** as posições são opostas e explícitas.\n\n**O que dificulta:** A e B descrevem corretamente o Texto I, e o aluno que lê só o primeiro texto cai nelas.\n\n" + inep("H22", "fácil", 528),
        "Organize um debate regrado sobre transgênicos, com grupos defendendo cada posição a partir dos textos e de fontes confiáveis.",
        "A rotulagem de transgênicos (o \"T\" amarelo nas embalagens) e a liberação de novas variedades seguem em discussão no Brasil.",
        recp(k17, "assaad19_indice"),
        (u17,)),
    "18": mc(
        "Texto **\"Slow Food\"**: o 1º parágrafo apresenta o slow food como movimento contra o ritmo **fast-food**, que valoriza a rapidez e não a qualidade, e critica os produtos artificiais e processados. O 2º parágrafo começa: **\"Agora, vamos deixar de lado o fast e entender melhor o slow food\"**, e apresenta os princípios do movimento: alimento bom, limpo e justo.\n\nA pergunta: qual é o papel do marcador \"agora\" no segundo parágrafo?",
        "\"Agora\" não indica tempo cronológico aqui: funciona como **marcador textual**. O texto vinha falando do fast-food e, a partir dele, passa a tratar do slow food (\"vamos deixar de lado o fast\"). O marcador **sinaliza a mudança de foco no tema**. Resposta **B**.",
        {"A": "\"Agora\" não marca o momento de um fato; marca uma etapa da organização do texto.",
         "C": "A comparação entre fast e slow food percorre o texto; o \"agora\" apenas anuncia a passagem de um para o outro.",
         "D": "\"Agora\" não tem valor de oposição, como teriam \"mas\" ou \"porém\"; ele introduz um novo assunto.",
         "E": "O segundo parágrafo não é resultado de uma ação anterior; é um novo foco do texto."},
        "Substitua o marcador por outro e veja se o sentido se mantém: \"**Passemos ao** slow food\" funciona; \"**Porém**, vamos deixar...\" não.",
        [rec(k18, "correta", "Plataforma Assaad"), rec("ag19r18", "analise", "Projeto Agatha")],
        [cl(POR, ASP, COES, "Marcador textual agora como mudança de foco"),
         cl(POR, ARG, "organização e progressão textual", "Progressão temática em texto sobre alimentação")],
        "**Objetivo:** reconhecer a função de um marcador discursivo na progressão textual.\n\n**O que facilita:** a própria frase (\"vamos deixar de lado o fast e entender melhor o slow food\") explica a mudança.\n\n**O que dificulta:** A é atraente para quem só conhece o valor temporal de \"agora\"; D, para quem vê o contraste entre fast e slow food.\n\n" + inep("H18", "fácil", 544),
        "Liste com os alunos marcadores que organizam o texto (\"em primeiro lugar\", \"agora\", \"por outro lado\", \"enfim\") e peça que reescrevam um texto curto trocando-os.",
        "O Guia Alimentar para a População Brasileira recomenda evitar ultraprocessados, aproximando-se dos princípios do slow food.",
        recp(k18, "ag19r18", "assaad19_indice"),
        (u18, U18A)),
    "19": mc(
        "Trecho de Lima Barreto (*Vida e morte de M. J. Gonzaga de Sá*): \"A nossa emotividade literária só se interessa pelos populares do sertão, unicamente porque são pitorescos\"; o resto é uma retórica sobre o tema de sempre: **Dona Dulce, moça de Botafogo, quer casar com o Dr. Frederico**; o pai comendador não quer, porque o doutor não tem emprego; Dulce pede à superiora do colégio, que escreve à mulher do ministro, que arranja emprego para o rapaz. \"Está acabada a história.\" Frederico é \"moço pobre, isto é, o pai tem dinheiro [...], mas não pode dar uma mesada grande\". \"Está aí o grande drama de amor em nossas letras.\"\n\nA pergunta: em que se fundamenta o viés renovador de Lima Barreto no fragmento?",
        "O narrador resume, com desdém, o enredo típico do romance romântico de folhetim (moça rica, rapaz \"pobre\", pai que se opõe, final feliz arranjado por influência) e o chama ironicamente de \"o grande drama de amor em nossas letras\". O detalhe do \"moço pobre\" cujo pai tem fazenda reforça a ironia. A renovação está na **ironia ao folhetim da tradição romântica**. Resposta **B**.",
        {"A": "O regionalismo é citado de passagem (\"populares do sertão\") e também com crítica; não há releitura de sua importância.",
         "C": "O trecho critica o conteúdo dos enredos românticos, não a forma poética parnasiana.",
         "D": "O próprio fragmento é narrativo convencional; ele zomba de um tipo de enredo, não quebra o gênero narrativo.",
         "E": "O texto não discute classificação de estilos de época."},
        "Quando um narrador resume um enredo com frases curtas e secas (\"Está acabada a história\"), desconfie de **ironia**.",
        [rec(k19, "correta", "Plataforma Assaad"), rec("ag19r19", "analise", "Projeto Agatha")],
        [cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Lima Barreto e a ironia ao romance romântico de folhetim"),
         cl(POR, LIT, PROCLIT, "Pré-Modernismo e crítica à literatura de salão")],
        "**Objetivo:** reconhecer a crítica de Lima Barreto à tradição romântica.\n\n**O que facilita:** o enredo resumido é claramente o de um romance sentimental.\n\n**O que dificulta:** é preciso conhecer o folhetim romântico e perceber a ironia; C atrai quem associa \"renovação\" à reação contra o Parnasianismo.\n\n" + inep("H15", "difícil", 634),
        "Compare o resumo de Lima Barreto com o enredo de *A moreninha* ou de *Senhora* e peça que os alunos identifiquem os clichês do romance romântico que ele satiriza.",
        "Novelas de televisão ainda reaproveitam o enredo do amor impedido pela diferença social, o que mostra a força do modelo que Lima Barreto ironizava.",
        recp(k19, "ag19r19", "assaad19_indice"),
        (u19, U19A)),
    "20": mc(
        "Cartaz da Fundação Hemocentro de Brasília: no alto, **\"NÃO INTERROMPA A LINHA DA VIDA.\"**; no meio, a imagem de uma **caneta esferográfica quase sem tinta** (só um pouco de tinta perto da ponta); embaixo, \"Doe sangue. É simples e faz muito bem à saúde.\"\n\nA pergunta: o que a imagem da caneta de tinta vermelha, associada às frases, mostra ao possível doador?",
        "A tinta vermelha representa o **sangue** do banco; a caneta escreve a \"linha da vida\". Como a carga está quase vazia, a linha está prestes a ser interrompida. A campanha mostra que **a reserva do banco de sangue está chegando ao fim** e precisa de novos doadores. Resposta **E**.",
        {"A": "A frase \"faz muito bem à saúde\" está no cartaz, mas não é o que a **imagem da caneta** comunica.",
         "B": "É uma leitura literal: a espessura do traço não é o ponto; o que importa é a tinta acabando.",
         "C": "A importância de doar está implícita, mas a imagem mostra especificamente o estoque quase vazio.",
         "D": "A caneta representa o estoque de sangue (e a vida), não a atitude do doador."},
        "Olhe com atenção o **nível de tinta** da caneta. O que acontece com uma caneta assim daqui a pouco?",
        [rec(k20, "correta", "Plataforma Assaad")],
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Metáfora visual da caneta sem tinta em campanha de doação de sangue"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Cartaz de campanha de utilidade pública")],
        "**Objetivo:** relacionar imagem e texto verbal num cartaz publicitário.\n\n**O que facilita:** a metáfora é visual e direta.\n\n**O que dificulta:** A e C repetem ideias verdadeiras do cartaz, mas não respondem ao que a **imagem** mostra.\n\n" + inep("H21", "fácil", 538),
        "Peça que os alunos criem um cartaz de doação de sangue com uma metáfora visual própria (bateria fraca, ampulheta etc.).",
        "Hemocentros fazem campanhas periódicas porque os estoques caem em feriados e férias; o Dia Nacional do Doador é 25 de novembro.",
        recp(k20, "assaad19_indice"),
        (u20,)),
    "21": mc(
        "Texto da revista *Quatro Rodas* (2017): a Resolução 518 do Contran obriga novos projetos de carros a ter pontos de ancoragem para cadeirinhas a partir de 2018 e todos os modelos à venda a partir de 2020. A fixação **Isofix** tem travas em forma de garras que se encaixam num ponto fixo da estrutura do carro e **reduz o deslocamento do pescoço, ombros e coluna**. Desde 2008, a Lei da Cadeirinha fez as mortes de menores de 10 anos caírem 23%. A cadeirinha Isofix **não é presa no cinto**, mas em dois pontos soldados à estrutura; há um terceiro ponto (top tether); cada garra se encaixa num ponto e **depois é só apertar o botão para soltá-la**. Uma figura mostra os pontos ISOFIX e TOP TETHER.\n\nA pergunta: que característica tem a cadeirinha Isofix?",
        "O texto diz que o Isofix **reduz o deslocamento** do pescoço e da coluna (mais segurança) e que basta encaixar as garras e **apertar um botão** para soltar (mais simplicidade), diferentemente das cadeirinhas presas pelo cinto. Por isso a característica é ser **mais segura e mais simples de usar** que outros modelos. Resposta **C**.",
        {"A": "O top tether é o terceiro ponto do próprio sistema, não algo a que o Isofix seja superior.",
         "B": "O texto diz o contrário: a cadeirinha Isofix **não** é presa no cinto.",
         "D": "A obrigatoriedade em todos os modelos à venda só valeria **a partir de 2020**; o texto é de 2017.",
         "E": "A queda de 23% nas mortes é atribuída à Lei da Cadeirinha (desde 2008), não ao Isofix, e fala de mortes, não de acidentes."},
        "Cuidado com números e datas: verifique **a que** o texto atribui cada dado (a queda de 23% é da Lei da Cadeirinha, não do Isofix).",
        [rec(k21, "correta", "Plataforma Assaad"), rec("qc19r21", "analise", "comentários de usuários no Qconcursos")],
        [cl(POR, TX, LEIT, "Reportagem sobre cadeirinha infantil Isofix"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Infografia técnica associada ao texto")],
        "**Objetivo:** localizar e relacionar informações em reportagem técnica com figura.\n\n**O que facilita:** B, D e E contradizem diretamente o texto.\n\n**O que dificulta:** o texto não faz uma comparação explícita com outros modelos; a conclusão \"mais segura e mais simples\" é inferida da redução de deslocamento e do encaixe por garras com botão. Um comentário publicado no Qconcursos critica justamente essa falta de comparação explícita; seguimos o gabarito oficial (C).\n\n" + inep("H2", "fácil", 549),
        "Leve o texto da Resolução do Contran e o manual de uma cadeirinha e peça que os alunos comparem a linguagem técnica com a da reportagem.",
        "A legislação de trânsito sobre transporte de crianças foi atualizada em 2021 (Lei 14.071/2020), que tornou a regra de altura e idade para o uso de cadeirinhas parte do Código de Trânsito.",
        recp(k21, "qc19r21", "assaad19_indice"),
        (u21, U21Q)),
    "22": mc(
        "Texto da *Pesquisa Fapesp* (2015): linguistas reconstroem a história do português brasileiro examinando cartas, testamentos, processos e anúncios desde o século XVI. Numa carta de 1807, o soldado Manoel Coelho, pressionado a casar com a filha de um fazendeiro, escreveu: **\"Nem por bem, nem por mar!\"**. O pesquisador estranhou (a história se passava na Vila de São Paulo) e depois entendeu: **\"Ele quis dizer 'nem por bem, nem por mal!'. O soldado escrevia como falava\"**, deixando uma prova de como se falava no início do século XIX.\n\nA pergunta: além de mostrar que a fala aparece na escrita, o que o fato sugere?",
        "Trocar o \"l\" final por \"r\" (\"mal\" → \"mar\") é um fenômeno de fala que ainda existe hoje em variedades do português brasileiro (como o dialeto caipira, \"pranta\", \"Cráudia\"). A carta de 1807 mostra que **formas variantes atuais já apareciam no português escrito antigo**. Resposta **D**.",
        {"A": "É o contrário: a escrita do soldado reflete a fala; os falares não provêm de textos escritos.",
         "B": "O texto não diz como a escrita do soldado era avaliada na época; diz que ela é valiosa para a pesquisa hoje.",
         "C": "O caso mostra uma variação que existiu e persiste, não que as mudanças sejam previsíveis.",
         "E": "\"Mar\" por \"mal\" não é forma da norma-padrão; é marca da fala popular."},
        "Pense na pronúncia do \"l\" em fim de sílaba em variedades populares do interior paulista. O fenômeno ainda existe?",
        [rec(k22, "correta", "Plataforma Assaad")],
        [cl(POR, ASP, REG, "Variação linguística histórica: troca de l por r em carta de 1807"),
         cl(POR, TX, LEIT, "Divulgação científica sobre a história do português brasileiro")],
        "**Objetivo:** relacionar variação linguística atual e documentos históricos.\n\n**O que facilita:** o próprio pesquisador explica que o soldado escrevia como falava.\n\n**O que dificulta:** é preciso saber que a troca de \"l\" por \"r\" é uma variante viva no português brasileiro para chegar a D; E atrai quem associa \"textos antigos\" à norma.\n\n" + inep("H26", "mediana", 591),
        "Apresente o fenômeno do rotacismo e peça que os alunos coletem exemplos na fala da própria região, discutindo o preconceito linguístico associado a ele.",
        "Projetos como o Para uma História do Português Brasileiro continuam digitalizando documentos antigos para estudar a formação da língua.",
        recp(k22, "assaad19_indice"),
        (u22,)),
    "23": mc(
        "Texto da *Mundo Estranho*, **\"Qual a diferença entre publicidade e propaganda?\"**: os termos não são sinônimos, embora sejam usados indistintamente no Brasil. **Propaganda** divulga ideias (políticas, religiosas, partidárias) para influenciar comportamentos (o Tio Sam, imagens nazistas contra judeus, campanhas eleitorais). **Publicidade** é tornar algo público e, desde a Revolução Industrial, tornou-se ferramenta para convencer a consumir produtos, serviços ou marcas (anúncios de carros, bebidas, roupas).\n\nA pergunta: qual é a função sociocomunicativa desse texto?",
        "O texto parte de uma confusão do senso comum (usar os dois termos como sinônimos) e define cada um com exemplos. Sua função é **esclarecer dois conceitos usados no senso comum**. Resposta **D**.",
        {"A": "O Tio Sam é só um exemplo de propaganda, não o objetivo do texto.",
         "B": "Os anúncios de carros são exemplos de publicidade; o texto não explica como ela é feita.",
         "C": "O texto não tenta convencer ninguém a consumir; explica o que é publicidade.",
         "E": "O texto não divulga atividades de propaganda; ele as define."},
        "Títulos em forma de pergunta (\"Qual a diferença entre...?\") costumam anunciar textos **explicativos**.",
        [rec(k23, "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Texto de divulgação que distingue publicidade e propaganda"),
         cl(POR, TX, MODOS, "Sequência expositiva com definição e exemplos")],
        "**Objetivo:** identificar a função sociocomunicativa de um texto expositivo.\n\n**O que facilita:** o título e a primeira frase anunciam a explicação.\n\n**O que dificulta:** as alternativas A, B e E tomam exemplos do texto como se fossem seu objetivo.\n\n" + inep("H3", "facílima", 482),
        "Peça que os alunos classifiquem peças reais (cartazes eleitorais, anúncios, campanhas de vacinação) como propaganda ou publicidade, justificando.",
        "As regras de propaganda eleitoral e de publicidade infantil continuam em debate no Brasil, o que torna útil saber distinguir os termos.",
        recp(k23, "assaad19_indice"),
        (u23,)),
    "24": mc(
        "Trecho do conto **\"A máquina extraviada\"**, de J. J. Veiga: **\"Você sempre pergunta pelas novidades daqui deste sertão\"**; \"Fique **o compadre** sabendo que agora temos aqui uma máquina imponente\". Ninguém lembra quando ela chegou, só se fala dela, há movimento para declará-la monumento municipal, dizem que já fez milagre, \"mas isso — **aqui para nós** — eu acho que é exagero\". Basta que ela fique onde está, \"nos alegrando, nos inspirando, nos consolando\".\n\nA pergunta: que procedimento composicional caracteriza a construção do texto?",
        "O conto é escrito como uma **carta ou conversa** com um interlocutor: o narrador se dirige a \"você\", ao \"compadre\", faz confidências (\"aqui para nós\") e responde a perguntas que o outro costuma fazer. Esse diálogo com o leitor-ouvinte, as **marcas de interlocução**, estrutura todo o texto. Resposta **E**.",
        {"A": "O narrador não explica a máquina; ao contrário, ninguém sabe o que ela é ou de onde veio.",
         "B": "A situação é absurda, mas é narrada como real, não como hipótese.",
         "C": "A crendice (o milagre) aparece só num trecho e o narrador até a desdenha; não é o procedimento que organiza o texto.",
         "D": "O relato é cheio de impressões pessoais e afetivas (\"nos consolando\"), não objetivo."},
        "Procure no texto as palavras dirigidas a **alguém**: pronomes de 2ª pessoa, vocativos, expressões como \"aqui para nós\".",
        [rec(k24, "correta", "Plataforma Assaad")],
        [cl(POR, LIT, GENLIT, "Conto em forma de conversa com o compadre: marcas de interlocução"),
         cl(POR, LIT, REPLIT, "Narrativa insólita de J. J. Veiga")],
        "**Objetivo:** reconhecer o procedimento composicional de um conto.\n\n**O que facilita:** as marcas de interlocução são várias e logo na primeira frase.\n\n**O que dificulta:** o termo \"procedimento composicional\" é abstrato; C e B atraem pelo conteúdo insólito da história.\n\n" + inep("H16", "difícil", 657),
        "Leia o conto completo e discuta a máquina como alegoria (do progresso, do poder, da alienação); depois, peça que os alunos reescrevam um trecho sem as marcas de interlocução e comparem o efeito.",
        "Obras públicas abandonadas ou inauguradas sem uso, frequentes em cidades brasileiras, permitem uma leitura atual da \"máquina\" de Veiga.",
        recp(k24, "assaad19_indice"),
        (u24,)),
    "25": mc(
        "Depoimento de **Manuel Bandeira** (*Itinerário de Pasárgada*): aos 15 anos, traduzindo a *Ciropédia* nas aulas de grego, encantou-se com o nome Pasárgada e \"viveu\" alguns anos nela na imaginação. Mais de vinte anos depois, num momento de desânimo, \"saltou-me do subconsciente este grito de evasão: 'Vou-me embora pra Pasárgada!'\"; sentiu que era a célula de um poema, pegou lápis e papel, **mas o poema não veio**. **Uns cinco anos mais tarde**, o mesmo grito, e o poema saiu \"quase ao correr da pena\". \"**Não construí o poema, ele construiu-se em mim**, nos recessos do subconsciente\", com lembranças da infância.\n\nA pergunta: de acordo com o depoimento, como se deu o fazer poético?",
        "O poema levou décadas para amadurecer (o nome aos 15 anos, o grito vinte anos depois, o poema cinco anos mais tarde): foi **progressivo**. Quando veio, saiu \"ao correr da pena\": **natural**. E Bandeira diz que não o construiu, que ele se construiu no subconsciente: **pouco intencional**. Resposta **A**.",
        {"B": "A primeira tentativa, no momento de emoção, **falhou** (\"o poema não veio\"); não houve inspiração fulminante, e sim um processo de anos.",
         "C": "O depoimento não discute o senso comum sobre Pasárgada como utopia; fala de como o poema nasceu.",
         "D": "A literatura grega deu só o nome; o poema usou sobretudo lembranças da infância (as histórias da ama, a bicicleta), e o centro da questão é o processo, não a origem das lembranças.",
         "E": "O texto não trata de desigualdades sociais e econômicas."},
        "Monte uma **linha do tempo** do depoimento: 15 anos, mais de vinte anos depois, cinco anos mais tarde. O que ela diz sobre o processo?",
        [rec(k25, "correta", "Plataforma Assaad"), rec("ag19r25", "analise", "Projeto Agatha")],
        [cl(POR, LIT, REPLIT, "Bandeira narra a gênese de Vou-me embora pra Pasárgada"),
         cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Criação poética, subconsciente e memória")],
        "**Objetivo:** compreender a concepção de criação poética exposta por Bandeira.\n\n**O que facilita:** as marcas de tempo e a frase \"não construí o poema, ele construiu-se em mim\".\n\n**O que dificulta:** B é a armadilha clássica, porque o texto fala em \"grito\" e \"profundo desânimo\"; quem lê só o segundo parágrafo pode achar que o poema nasceu de um impulso. Atenção: uma das resoluções encontradas na busca registra como resposta a alternativa da \"inspiração fulminante\" (B), o que contraria o gabarito oficial (A) e o próprio texto; aqui seguimos o gabarito oficial.\n\n" + inep("H19", "dificílima", 725),
        "Leia com a turma o poema \"Vou-me embora pra Pasárgada\" depois do depoimento e procure nele as lembranças de infância que Bandeira cita (a ama, a bicicleta).",
        "Escritores contemporâneos costumam relatar em entrevistas e redes sociais seus processos de escrita, mostrando que a criação raramente é instantânea.",
        recp(k25, "ag19r25", "assaad19_indice"),
        (u25, U25A)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2011, 2ª aplicação, 2º dia (caderno 6): fichas das questões 111 a 120 (Linguagens)."""
from base import cl, mc, salvar
from r2011rea_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 30/12/2026 (finais da lista docs/status/listas/descomplica_2011rea_D2.txt).
# Nas 10, a frase "A resposta correta da questão N ... é a alternativa X" traz o mesmo número e a mesma letra do banco.
registrar("111", "quando-rubem-braga-nao-tinha-assunto-ele-abria-janela-e-encontrava-um/")
registrar("112", "nascido-em-1935-jose-francisco-borges-ou-j-borges-como-prefere-ser-chamado/")
registrar("113", "ja-reparei-uma-coisa-bola-de-futebol-seja-nova-seja-velha-e-um-ser-muito-compreensivo/")
registrar("114", "mudanca-na-planicie-avermelhada-os-juazeiros-alargavam-duas-manchas-verdes/")
registrar("115", "uma-luz-na-evolucao-dois-fosseis-descobertos-na-africa-sul-dotados-de-inusitada/")
registrar("116", "o-nascimento-da-cronica-ha-um-meio-certo-de-comecar-cronica-por-uma-trivialidade/")
registrar("117", "um-asteroide-de-cerca-de-um-mil-metros-de-diametro-viajando-288-mil-quilometros-por-hora/")
registrar("118", "lingua-e-um-patrimonio-cultural-indispensavel-para-preservacao-da-memoria-e-da-identidade/")
registrar("119", "na-sociedade-moderna-maioria-das-relacoes-humanas-e-medida-e-mediada-pelo-dinheiro/")
registrar("120", "historia-contato-entre-linguas-no-brasil-no-brasil-o-contato-dos-colonizadores-portugueses/")

ARTES = "Artes"
PRT = "Produção e recepção de textos artísticos"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
FUN = "Funções da linguagem e comunicação (complemento)"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
COESAO = ("uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos "
          "ou à construção da micro estrutura do texto")
SOCIAL = "produção literária e processo social"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"
GEN = ("associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros "
       "(épico/narrativo, lírico e dramático) e formas diversas")

F = {
    "111": mc(
        "Crônica de Carlos Heitor Cony (*Folha de S.Paulo*, 1998): quando Rubem Braga não tinha assunto, **ele** abria a janela e encontrava um; quando não encontrava, **ele** abria a janela e comunicava que não havia assunto. Já Nelson Rodrigues, quando não havia assunto, **ele** inventava: uma tarde, **ele** estava sem assunto e inventou que Cony descia de um Rolls Royce com uma loura suspeita e tentava subornar um guarda.\n\nA pergunta: com os usos do pronome \"ele\", destacados no texto, o que o autor conseguiu?",
        "Na primeira parte, \"ele\" retoma Rubem Braga; na segunda, retoma Nelson Rodrigues. Cada pronome fica perto do nome a que se refere, sem confusão. O autor **se refere aos dois cronistas usando o mesmo recurso de articulação textual**, a retomada pelo pronome, evitando repetir os nomes. Resposta **C**.",
        {"A": "Não há confusão: cada \"ele\" aparece logo depois do nome a que se refere, em parágrafos separados.",
         "B": "O pronome não serve para comparar nem para dar preferência a um dos cronistas.",
         "D": "O pronome não sugere que os dois escrevem sobre assuntos semelhantes; o texto mostra justamente modos diferentes de lidar com a falta de assunto.",
         "E": "O texto é claro; o pronome organiza a leitura, não cria ambiguidade."},
        "Em cada trecho, procure o nome que vem antes do \"ele\". Há algum caso em que você fica sem saber de quem se fala?",
        recs("111"),
        [cl(POR, ALP, COESAO, "Retomada por pronome"),
         cl(POR, ARG, "organização e progressão textual", "Crônica sobre cronistas")],
        prof("111",
             "reconhecer o pronome \"ele\" como recurso de coesão que retoma, sem repetir, os nomes dos dois cronistas.",
             "os nomes aparecem logo antes dos pronomes, e o enunciado já explica o recurso.",
             "A e E atraem quem acha que a repetição do mesmo pronome para duas pessoas causa confusão.",
             "A H18 pede identificar os elementos que concorrem para a progressão temática e para a organização e estruturação de textos de diferentes gêneros e tipos; aqui o passo decisivo é ver o pronome como elemento que faz o texto avançar sem repetir nomes."),
        "Peça que os alunos reescrevam o trecho trocando cada \"ele\" pelo nome do cronista e comparem as duas versões: qual é mais fluente?",
        "Carlos Heitor Cony, membro da Academia Brasileira de Letras, morreu em 2018.",
        recsp("111"),
        fontes("111")),
    "112": mc(
        "Texto sobre J. Borges (José Francisco Borges, nascido em 1935), considerado por Ariano Suassuna o maior gravador popular do Brasil: autodidata, publicou seu primeiro cordel em 1964; nos anos 1970, suas xilogravuras (gravuras feitas com matriz de madeira talhada) passaram a ser encomendadas por artistas e intelectuais e ganharam autonomia em relação ao cordel. Xilogravura *Iemanjá*: duas sereias de cabelos longos, de mãos dadas, com um sol de rosto humano no alto.\n\nA pergunta: retratando que tipo de cena os xilogravadores populares nordestinos conquistaram espaço na cultura do país?",
        "A gravura mostra Iemanjá como sereia, uma figura de crença popular, e um sol com rosto: personagens fantasiosos. A xilogravura de cordel retrata também beatos (como Frei Damião, citado no texto) e cangaceiros. São **personagens fantasiosos, beatos e cangaceiros presentes nas crenças da população nordestina**. Resposta **E**.",
        {"A": "A gravura não mostra pessoas humildes com roupas requintadas.",
         "B": "As crenças populares não são tratadas como futilidades; a alternativa traz um juízo que o texto não sustenta.",
         "C": "Não se trata de valorizar as diferenças sociais; e a gravura apresentada não é histórica nem política.",
         "D": "A xilogravura popular retrata o sertão e o imaginário, e não as grandes cidades com realismo; a sereia não é realista."},
        "Olhe a gravura: Iemanjá é uma pessoa comum ou uma figura de crença? Que outros personagens aparecem nos títulos de cordel do texto?",
        recs("112"),
        [cl(ARTES, PRT, "Artes Visuais", "Xilogravura de J. Borges"),
         cl(ARTES, PRT, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Cordel e imaginário nordestino")],
        prof("112",
             "reconhecer os temas da xilogravura popular nordestina: personagens fantasiosos, beatos e cangaceiros.",
             "a gravura mostra uma figura de crença, e o texto cita Frei Damião.",
             "B e C trazem juízos de valor (\"futilidades\", \"valorizar as diferenças sociais\") que distorcem a arte popular.",
             "A H14 pede reconhecer o valor da diversidade artística e das inter-relações de elementos que se apresentam nas manifestações de vários grupos sociais e étnicos; aqui o passo decisivo é ligar a xilogravura às crenças do povo nordestino."),
        "Peça que os alunos façam uma \"xilogravura\" com isopor e tinta guache, retratando uma crença ou lenda da região onde vivem.",
        "J. Borges morreu em julho de 2024, aos 88 anos, em Bezerros (PE), sua cidade natal.",
        recsp("112"),
        fontes("112")),
    "113": mc(
        "Crônica \"Peladas\", de Armando Nogueira: a bola de futebol \"é um ser muito compreensivo, que dança conforme a música\". No Maracanã, numa final, rola com ar dramático e pose adulta; num racha de menino, \"ninguém é mais sapeca\": corre para cá e para lá, \"lambe a canela de um\", escapa \"rolando, doida, pela calçada. Parece um bichinho.\"\n\nA pergunta: que função da linguagem predomina, segundo a intenção do autor?",
        "O cronista dá à bola qualidades de gente e de bicho (\"compreensivo\", \"sapeca\", \"doida\", \"parece um bichinho\") e começa com \"Já reparei uma coisa\". O texto mostra o olhar afetivo do autor: predomina a **função emotiva**, a intenção de **manifestar o seu sentimento em relação à bola**. Resposta **A**.",
        {"B": "O texto não tenta mudar o comportamento dos torcedores; isso seria a função apelativa.",
         "C": "A descrição não é objetiva: está cheia de personificação e afeto.",
         "D": "Não há explicação de regras; isso seria um texto instrucional.",
         "E": "O texto não busca manter o contato com o leitor (função fática), com perguntas ou chamamentos."},
        "Uma bola pode ser \"compreensiva\" ou \"sapeca\"? De quem é esse olhar sobre a bola?",
        recs("113"),
        [cl(POR, FUN, "Funções da linguagem", "Função emotiva em crônica"),
         cl(POR, LIT, REPR, "Personificação na crônica esportiva")],
        prof("113",
             "reconhecer a função emotiva na crônica que personifica a bola de futebol.",
             "a primeira frase (\"Já reparei uma coisa\") e os adjetivos afetivos mostram o ponto de vista do autor.",
             "C atrai quem vê uma descrição sem notar que ela é subjetiva.",
             "A H19 pede analisar a função da linguagem predominante nos textos em situações específicas de interlocução; aqui o passo decisivo é ligar a personificação da bola à expressão do sentimento do cronista."),
        "Peça que os alunos escrevam um parágrafo personificando um objeto do esporte que praticam (tênis, rede, raquete), mostrando o que sentem por ele.",
        "Armando Nogueira, um dos mais conhecidos cronistas esportivos do Brasil, morreu em 2010.",
        recsp("113"),
        fontes("113")),
    "114": mc(
        "Capítulo \"Mudança\", de *Vidas secas*, de Graciliano Ramos: na planície avermelhada, os juazeiros formavam duas manchas verdes. Os retirantes tinham caminhado o dia inteiro, cansados e famintos. Arrastaram-se para lá: sinhá Vitória com o filho mais novo no quadril e o baú na cabeça, Fabiano \"sombrio, cambaio\". Deixaram o rio, acompanharam a cerca, subiram uma ladeira, chegaram aos juazeiros. \"Fazia tempo que não viam sombra.\"\n\nA pergunta: que recurso da passagem comprova a postura distanciada do narrador?",
        "O narrador usa palavras simples e exatas, sem adjetivos de comoção nem comentários (\"estavam cansados e famintos\", \"Fazia tempo que não viam sombra\"). As ações vêm em ordem, uma depois da outra: \"Deixaram a margem do rio, acompanharam a cerca, subiram uma ladeira, chegaram aos juazeiros\". É a **sobriedade lexical** com **sequência temporal linear**. Resposta **C**.",
        {"A": "A paisagem não é pitoresca, isto é, não é descrita como bonita ou curiosa; é seca e hostil.",
         "B": "Quase não há referências psicológicas; o narrador registra sobretudo o físico (cansaço, fome, ferimentos).",
         "D": "Os personagens não são caricaturas; o narrador não exagera seus traços.",
         "E": "O espaço é descrito de forma direta, sem metáforas; a crítica social vem dos fatos, e não de figuras de linguagem."},
        "Procure no trecho adjetivos que mostrem a emoção do narrador. Há muitos? E as ações, vêm em que ordem?",
        recs("114"),
        [cl(POR, LIT, GEN, "Narrador distanciado em Vidas secas"),
         cl(POR, LIT, SOCIAL, "Graciliano Ramos e a seca")],
        prof("114",
             "reconhecer a sobriedade das palavras e a sequência linear das ações como marcas do narrador distanciado.",
             "o enunciado já fala em distanciamento; basta procurar o recurso que o produz.",
             "o vocabulário das alternativas (pitoresca, caricatura, metaforização) exige conhecer esses termos; E atrai porque a obra tem crítica social.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é ligar a linguagem seca e a ordem dos fatos à postura distanciada do narrador."),
        "Peça que os alunos reescrevam o trecho com um narrador emocionado, cheio de adjetivos e comentários, e comparem o efeito com o original.",
        "*Vidas secas* (1938) foi adaptado para o cinema por Nelson Pereira dos Santos em 1963, um dos filmes marcantes do Cinema Novo.",
        recsp("114"),
        fontes("114")),
    "115": mc(
        "Reportagem \"Uma luz na evolução\" (*Veja*, 2010): dois fósseis descobertos na África do Sul, com combinação de características antigas e modernas, podem ser ancestrais diretos do homem. Cientistas da Universidade de Witwatersrand anunciaram as ossadas quase completas de um menino de 12 anos e de uma mulher de 30, achadas na caverna Malapa, perto de Johannesburgo, região conhecida como Berço da Humanidade.\n\nA pergunta: em que o autor centra seu objetivo, segundo as funções da linguagem?",
        "O texto dá dados: onde foram achados os fósseis, quem anunciou, idade das ossadas, nome da caverna. O foco está **no conteúdo da mensagem**, para **transmitir uma informação ao leitor**: é a **função referencial**, típica da notícia. Resposta **E**.",
        {"A": "O texto não fala sobre a própria escrita (função metalinguística).",
         "B": "O autor não expõe seus sentimentos (função emotiva); \"excepcionais\" é uma avaliação breve, e o resto é informação.",
         "C": "O texto não pede que o leitor faça algo (função apelativa).",
         "D": "O texto não testa o canal de comunicação (função fática)."},
        "O texto traz números, nomes e lugares. Para que servem: para emocionar, convencer ou informar?",
        recs("115"),
        [cl(POR, FUN, "Funções da linguagem", "Função referencial em reportagem"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Notícia de divulgação científica")],
        prof("115",
             "reconhecer a função referencial numa reportagem de divulgação científica.",
             "o texto é cheio de dados objetivos (lugares, idades, instituições).",
             "B atrai quem destaca \"excepcionais\" e \"uma luz\" e esquece o conjunto do texto.",
             "A H19 pede analisar a função da linguagem predominante nos textos em situações específicas de interlocução; aqui o passo decisivo é ver que o foco está na informação sobre a descoberta."),
        "Peça que os alunos transformem a notícia num texto de opinião e depois num anúncio, observando como muda a função da linguagem.",
        "A espécie descrita a partir desses fósseis recebeu o nome de *Australopithecus sediba*; a mesma equipe sul-africana anunciou em 2015 outra espécie, o *Homo naledi*.",
        recsp("115"),
        fontes("115")),
    "116": mc(
        "Crônica \"O nascimento da crônica\", de Machado de Assis: há um meio certo de começar a crônica por uma trivialidade, dizendo \"Que calor! Que desenfreado calor!\"; daí se passa aos fenômenos do tempo, ao sol e à lua, à febre amarela, e está começada a crônica. \"Mas, leitor amigo, esse meio é mais velho ainda do que as crônicas\": antes de Noé, já havia calor e crônicas; e Adão andava nu porque não havia alfaiates.\n\nA pergunta: que características da crônica o escritor, ciente delas, deixa ver?",
        "O texto é curto, parte de um fato banal do dia a dia (o calor), passa de um assunto a outro com humor, e conversa com quem lê (\"leitor amigo\"). Mostra as marcas da crônica: **texto breve, diálogo com o leitor e registro pessoal de fatos do cotidiano**. Resposta **A**.",
        {"B": "A linguagem é figurada e irônica, e não denotativa; e o texto não sintetiza um assunto: passeia por vários.",
         "C": "A crônica não trata de conflitos internos de personagens.",
         "D": "O texto não cria tensões, como num conto; é uma conversa leve.",
         "E": "A linguagem é pessoal e bem-humorada, e não impessoal; a crônica não prioriza a informação."},
        "Procure no texto um vocativo dirigido a quem lê. E qual é o assunto que dá início à crônica: um grande acontecimento ou uma trivialidade?",
        recs("116"),
        [cl(POR, LIT, GEN, "Crônica e suas características"),
         cl(POR, ALP, CONTEXTO, "Interlocução com o leitor")],
        prof("116",
             "reconhecer, na crônica de Machado, as características do gênero: brevidade, diálogo com o leitor e cotidiano.",
             "o vocativo \"leitor amigo\" e a trivialidade do calor aparecem de forma explícita.",
             "C e D trazem traços do conto; o aluno precisa distinguir os dois gêneros.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é ver como Machado mostra, dentro da própria crônica, o modo de fazer uma crônica."),
        "Peça que os alunos escrevam uma crônica curta que comece por uma trivialidade do dia (o calor, a fila, o trânsito) e converse com o leitor.",
        "Machado de Assis foi o primeiro presidente da Academia Brasileira de Letras, fundada em 1897.",
        recsp("116"),
        fontes("116")),
    "117": mc(
        "Texto sobre um asteroide de cerca de mil metros de diâmetro, a 288 mil quilômetros por hora, que passou a pouco mais do dobro da distância entre a Terra e a Lua. Segundo cálculos de astrônomos da Nasa, se colidisse, o impacto equivaleria a 40 bilhões de toneladas de TNT; no continente, abriria uma cratera de pelo menos cinco quilômetros; no oceano, provocaria maremotos. \"Enfim, uma visão do Apocalipse.\"\n\nA pergunta: com que objetivo o texto foi construído?",
        "O texto traz números, cálculos e a fonte (Nasa) sobre um fato do mundo: a passagem do asteroide. Mesmo com a frase final de efeito, o objetivo é **transmitir informações, fazendo referência a acontecimentos observados no mundo exterior**: função referencial. Resposta **C**.",
        {"A": "O texto não fala da própria construção (função metalinguística).",
         "B": "O texto não busca manter o contato com o leitor por meio de mensagens subjetivas (função fática).",
         "D": "O texto não pede ação do leitor; e um asteroide não é um problema ambiental que o leitor possa evitar.",
         "E": "A frase \"uma visão do Apocalipse\" é só um fecho; o texto não é centrado nos receios do autor."},
        "Quantos números há no texto? De onde vêm esses dados?",
        recs("117"),
        [cl(POR, FUN, "Funções da linguagem", "Função referencial em texto científico"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Dados numéricos e informação")],
        prof("117",
             "reconhecer a função referencial num texto que informa sobre a passagem de um asteroide.",
             "os dados numéricos e a referência à Nasa mostram a intenção de informar.",
             "E atrai quem se prende à frase final sobre o Apocalipse.",
             "A H19 pede analisar a função da linguagem predominante nos textos em situações específicas de interlocução; aqui o passo decisivo é distinguir a frase de efeito do objetivo principal do texto."),
        "Peça que os alunos pesquisem notícias recentes sobre asteroides que passaram perto da Terra e identifiquem dados e fontes citados.",
        "Em 2022, a missão Dart, da Nasa, lançou uma nave contra o asteroide Dimorphos e conseguiu alterar a órbita dele, num teste de defesa planetária.",
        recsp("117"),
        fontes("117")),
    "118": mc(
        "Tirinha da Mafalda (Quino) em quatro quadros. Mafalda lê no livro: \"Ema vê a mesa da sala de estar.\" Pergunta: \"Mamãe, o que é sala de estar?\". A mãe responde: \"É living\". Mafalda: \"Ah, bom!\". No último quadro, irritada: \"Afinal, por que eles não escrevem esses livros na língua da gente?\".\n\nA pergunta: considerando a língua como patrimônio cultural, que crítica a tirinha faz?",
        "Mafalda não reconhece \"sala de estar\", expressão da própria língua, mas entende a palavra inglesa \"living\". Ela acha que o livro é que está fora da \"língua da gente\". O humor mostra como o estrangeirismo tomou o lugar da palavra nacional: é uma crítica **à influência dos estrangeirismos na língua, sobretudo os do inglês**. Resposta **D**.",
        {"A": "A mãe responde à filha; não há falta de assistência familiar.",
         "B": "A tirinha não critica as regras gramaticais; critica o uso de palavras estrangeiras no lugar das nacionais.",
         "C": "\"Sala de estar\" não é linguagem rebuscada; é uma expressão comum que foi trocada por \"living\".",
         "E": "Não há crítica ao método de ensino; o problema é a influência do inglês no vocabulário do dia a dia."},
        "Qual palavra Mafalda entendeu: a da língua dela ou a do inglês? O que isso mostra?",
        recs("118"),
        [cl(POR, ALP, CONTEXTO, "Estrangeirismos"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Humor em tirinha")],
        prof("118",
             "reconhecer na tirinha a crítica ao estrangeirismo que substitui palavras da própria língua.",
             "a palavra \"living\" aparece em destaque e é a chave da piada.",
             "C atrai quem interpreta a última fala de Mafalda ao pé da letra, como reclamação de linguagem rebuscada.",
             "A H20 pede reconhecer a importância do patrimônio linguístico para a preservação da memória e da identidade nacional; aqui o passo decisivo é perceber a inversão: a palavra estrangeira parece mais familiar que a nacional."),
        "Peça que os alunos listem palavras em inglês que usam no dia a dia e procurem equivalentes em português, discutindo quando cada uma é mais usada.",
        "Quino, o criador da Mafalda, morreu em 2020, na Argentina.",
        recsp("118"),
        fontes("118")),
    "119": mc(
        "Texto da revista *Vida Simples* (2008): na sociedade moderna, a maioria das relações humanas é medida e mediada pelo dinheiro, que define onde moramos, o que comemos, como nos vestimos e deslocamos, nossa educação e saúde. \"Por isso, ricos e pobres, materialistas e desprendidos, avarentos e perdulários, portadores ou não de cartões de crédito, todos têm de saber lidar com o dinheiro\".\n\nA pergunta: o que a enumeração do último período demonstra?",
        "A enumeração junta pares de opostos (ricos e pobres, avarentos e perdulários, com e sem cartão) e conclui com \"todos têm de saber lidar com o dinheiro\". O recurso mostra que, por mais diferentes que sejam, todos estão na mesma situação: a **igualdade diante da relação pessoal com o dinheiro**. Resposta **C**.",
        {"A": "A enumeração inclui ricos e pobres juntos; não destaca as classes menos favorecidas.",
         "B": "Os desprendidos são só um dos grupos; o texto diz que eles também precisam lidar com o dinheiro.",
         "D": "Os cartões aparecem como mais um item, ao lado de quem não os tem.",
         "E": "O texto não demonstra inquietação com o materialismo; os materialistas são só um dos grupos citados."},
        "Repare que a enumeração junta opostos. O que a palavra \"todos\", no fim, faz com esses grupos tão diferentes?",
        recs("119"),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Enumeração de opostos"),
         cl(POR, ALP, COESAO, "Enumeração e generalização")],
        prof("119",
             "reconhecer que a enumeração de opostos leva à ideia de igualdade de todos diante do dinheiro.",
             "a palavra \"todos\" no fim da enumeração resume a ideia.",
             "B, D e E pegam um único item da lista e o tratam como o sentido da enumeração.",
             "A H24 pede reconhecer no texto estratégias argumentativas empregadas para o convencimento do público, tais como a intimidação, sedução, comoção, chantagem, entre outras; aqui o passo decisivo é ver a enumeração de opostos como estratégia para incluir todos os leitores no argumento."),
        "Peça que os alunos escrevam uma frase com uma enumeração de opostos que leve à mesma conclusão, sobre outro tema (tempo, saúde, internet).",
        "A Base Nacional Comum Curricular inclui a educação financeira entre os temas que as escolas devem trabalhar.",
        recsp("119"),
        fontes("119")),
    "120": mc(
        "Texto \"História do contato entre línguas no Brasil\" (Lucchesi, Baxter e Ribeiro, *O português afro-brasileiro*): o contato dos colonizadores portugueses com milhões de falantes de mais de mil línguas nativas e com cerca de duzentas línguas trazidas por cerca de quatro milhões de africanos escravizados é o principal ponto de partida para entender as mudanças do português brasileiro e suas variedades regionais (diatópicas) e sociais (diastráticas).\n\nA pergunta: segundo o texto, que resultado teve esse processo de contato, iniciado no começo da colonização?",
        "O contato com línguas indígenas e africanas mudou o português falado no Brasil e formou suas variedades regionais e sociais. Essas marcas fazem parte da identidade brasileira: o resultado é **a constituição do patrimônio linguístico, que representa a identidade nacional do povo brasileiro**. Resposta **B**.",
        {"A": "A escravidão é um fato histórico do texto, mas não é o resultado do contato entre línguas.",
         "C": "O texto fala de contato, e não de isolamento dos indígenas.",
         "D": "O texto não trata do acesso a bens de consumo.",
         "E": "O texto não fala de supremacia nem do empenho dos colonizadores; trata das mudanças na língua."},
        "O texto fala do contato entre línguas. O que esse contato produziu na língua portuguesa do Brasil?",
        recs("120"),
        [cl(POR, ALP, CONTEXTO, "Patrimônio linguístico e línguas indígenas"),
         cl(POR, ALP, CONTEXTO, "Contato entre línguas e variação")],
        prof("120",
             "reconhecer o contato com línguas indígenas e africanas como formador do patrimônio linguístico brasileiro.",
             "o tema da questão é a língua, e só B fala de língua e identidade.",
             "A, D e E trazem fatos ou ideias históricas sem relação com a mudança linguística; o glossário ajuda com os termos técnicos.",
             "A H20 pede reconhecer a importância do patrimônio linguístico para a preservação da memória e da identidade nacional; aqui o passo decisivo é ligar a história do contato entre línguas à formação da identidade brasileira."),
        "Peça que os alunos pesquisem palavras do português brasileiro de origem indígena (como mandioca, capim) e africana (como samba, caçula) e montem um mural.",
        "Desde 2002, o município de São Gabriel da Cachoeira (AM) tem línguas indígenas cooficiais, ao lado do português.",
        recsp("120"),
        fontes("120")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

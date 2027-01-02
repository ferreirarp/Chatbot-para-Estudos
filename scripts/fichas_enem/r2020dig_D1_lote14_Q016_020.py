#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Linguagens, questões 16 a 20.

Letras resolvidas às cegas: 16 E, 17 E, 18 C, 19 B, 20 E. Só a 16 divergiu: banco e Descomplica marcam B. Imagem aberta: 18.
"""
from r2020dig_D1_lc import *  # noqa: F401,F403

q("16",
  "Os dois textos tratam dos **nomes das ruas** de Belo Horizonte, e o Texto I elogia o **projeto urbanístico** da capital. Pede-se **os versos** da canção que **contestam** esse projeto. Procure os que falam da cidade construída e do que ela não trouxe de volta.",
  "O Texto I diz que os nomes das ruas eram uma **aula** para a população. A canção responde que **\"A parede das ruas não devolveu / Os abismos que se rolou\"**: a cidade construída, com seus nomes, não repara o que se perdeu no lugar. Esses versos contestam o projeto. Resposta **B**.",
  {"A": "Os versos listam nomes de povos indígenas, sem dizer nada sobre a cidade projetada.",
   "C": "Mostram o movimento de veículos e boiada nas ruas, sem questionar o projeto.",
   "D": "Falam da memória dos nomes guardada no coração da cidade, sem atacar o traçado.",
   "E": "Falam de um arraial que cresceu no meio da selva, imagem do surgimento do lugar, sem dizer que o plano falhou em algo."},
  "Em que versos aparece aquilo que a cidade não conseguiu devolver?",
  [c(LP, TEXTO, "atividades de produção escrita e de leitura", "Comparação entre reportagem e canção"),
   c(LP, LIT, "relações entre literatura, outras artes", "Cidade e memória em canção")],
  "comparar dois textos sobre a mesma cidade e achar a contestação.",
  "os nomes de povos indígenas ligam os dois textos.",
  "E opõe o arraial à capital planejada e também parece contestar.",
  "A H20 pede reconhecer o patrimônio linguístico na preservação da memória e da identidade; aqui o passo decisivo é ver que o nome na parede não devolve o que foi perdido.",
  "Pesquisem a origem do nome da rua da escola, citando a fonte.",
  "Mudanças de nomes de ruas e monumentos seguem em debate em várias cidades.",
  extra="**Observação sobre o item:** na resolução feita sem o gabarito, a leitura apontou E (arraial contra capital planejada). O gabarito é B. Vale discutir em aula os dois pares de versos.")

q("17",
  "Há a letra de uma canção sobre o **Cinema Novo** e um texto de **Glauber Rocha**. Pede-se uma **aspiração** do movimento presente nos dois. Note que a canção lista filmes que **nos formaram** e que Glauber fala em **realidade brasileira**.",
  "A canção diz que as visões do cinema **\"nos formaram e estão a nos formar\"** e cita **\"os jeitos do Brasil\"**; Glauber fala em **superar o subdesenvolvimento** e afrontar a **\"nossa realidade\"**. Os dois buscam uma **identidade brasileira com base na tradição cultural e na crítica social**. Resposta **E**.",
  {"A": "Há citação de filmes, mas os textos não tratam de antropofagia.",
   "B": "Nenhum texto discute o conceito de arte.",
   "C": "Os filmes são lembrados para falar do que ainda forma o país, e o passado como ferramenta não é o centro.",
   "D": "O samba aparece na canção, mas Glauber trata de enfrentar a realidade, não de sintetizar a cultura popular da época."},
  "Que palavras dos dois textos apontam para o Brasil e seus problemas?",
  [c(ARTES, ARTIS, "Inclusão, diversidade e multiculturalidade", "Cinema Novo e identidade nacional")],
  "relacionar uma canção e um ensaio sobre o mesmo movimento artístico.",
  "os dois textos falam do Brasil de modo direto.",
  "A usa um termo que exige saber mais do que o texto traz.",
  "A H14 pede reconhecer as inter-relações entre manifestações artísticas; aqui o passo decisivo é ligar a canção ao texto do cineasta.",
  "Assistam a um trecho de filme citado na canção e discutam que Brasil aparece.",
  "O cinema brasileiro segue discutindo como representar o país.")

q("18",
  "A peça mostra um **mapa em forma de coração** com a tela de um **GPS** e uma frase sobre mudar a rota. Pede-se **para que** se usam as informações do GPS. Leia a legenda e relacione **rota** com a vida.",
  "A tela avisa **\"Recalculando rota\"** sobre um coração, e a legenda diz que **\"podemos mudar a rota a qualquer instante, porque as certezas absolutas não existem\"**. O GPS vira imagem para **estimular a reflexão sobre o poder de controlar os rumos da vida**. Resposta **C**.",
  {"A": "O aparelho é uma imagem; o texto não defende seu uso.",
   "B": "Nada é resolvido por tecnologia; o recálculo é uma metáfora.",
   "D": "Não se trata de trajetos em ruas, e sim de escolhas.",
   "E": "A frase fala em mudar de rota, não em incerteza de sentimentos como tema central."},
  "A rota de que a legenda fala é de carro?",
  [c(LP, FUN, "Linguagem verbal e não verbal", "Metáfora do GPS")],
  "interpretar uma metáfora visual e verbal.",
  "a legenda diz o sentido com clareza.",
  "o coração pode levar a E.",
  "A H3 pede relacionar informações dos sistemas de comunicação considerando sua função; aqui o passo decisivo é ver a linguagem do GPS usada com outra função.",
  "Transformem outra mensagem de aplicativo em frase sobre a vida.",
  "Aplicativos de rota fazem parte do cotidiano e fornecem imagens para campanhas.")

q("19",
  "O texto diz que o **rock** é exemplo de reciclagem do passado cultural, com retomadas e **cover**. Pede-se **o que o alcance global** e a tolerância do rock criam. Veja as palavras **pastiche** e **colagem** e o papel das novas tecnologias.",
  "O texto fala em reciclagens, **\"retomadas e releituras\"** e em evidências do rock **\"desmanteladas e remontadas como pastiche e colagem\"** com ajuda de novas tecnologias. Isso gera a **identificação de pluralidade de estilos e mídias**. Resposta **B**.",
  {"A": "O rock aparece dentro da indústria cultural, sem subverter o sistema.",
   "C": "Colagem e releitura multiplicam combinações; não há homogeneização.",
   "D": "O texto não trata dos hábitos de escuta nem de identidade do ouvinte.",
   "E": "Não há união de métodos e pensamento em torno de uma ideia."},
  "Pastiche e colagem juntam coisas iguais ou diferentes?",
  [c(ARTES, ARTIS, "Música", "Rock e cultura de massa")],
  "compreender uma análise sobre a produção cultural de massa.",
  "a ideia de mistura é repetida.",
  "o vocabulário abstrato torna C e E atraentes.",
  "A H12 pede reconhecer funções da arte e do trabalho dos artistas em seus meios culturais; aqui o passo decisivo é ver o rock reaproveitando o próprio passado em várias mídias.",
  "Comparem uma canção com uma versão cover e listem o que mudou.",
  "Versões e remixes seguem circulando em plataformas digitais.")

q("20",
  "O texto é uma entrevista sobre **migrações** e **tecnologias digitais**. Pede-se **sobre o que** ele apresenta **visão positiva**. Localize a passagem do **celular na mão** e o que os próprios imigrantes passam a fazer.",
  "A pesquisadora diz que, **\"com um celular na mão, os próprios imigrantes possam narrar suas histórias\"**, construindo novos caminhos. A visão positiva é sobre as **tecnologias digitais nas formas de construção da realidade**. Resposta **E**.",
  {"A": "O texto afirma que o imigrante não é só sujeito econômico; a economia não é o ponto positivo.",
   "B": "Fala-se de fluxos e contatos, não de manifestações isoladas.",
   "C": "As narrativas valorizadas são as dos próprios imigrantes, não versões oficiais.",
   "D": "A mídia é descrita como mediadora, e o elogio vai para a possibilidade aberta pelo digital."},
  "Quem passa a contar a história quando tem um celular?",
  [c(LP, DIG, "a função social das novas tecnologias", "Tecnologias digitais e migrações")],
  "identificar a avaliação positiva sobre tecnologias em um texto informativo.",
  "a frase do celular é concreta.",
  "D confunde a mídia tradicional com o digital.",
  "A H4 pede reconhecer posições críticas aos usos sociais dos sistemas de comunicação; aqui o passo decisivo é ver a avaliação sobre quem ganha voz.",
  "Discutam relatos de migrantes publicados por eles mesmos, com atenção à fonte.",
  "Migrações e redes digitais seguem ligadas no debate público.")

gravar()

#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Espanhol, questões 1 a 5.

Letras resolvidas às cegas: 1 D, 2 E, 3 B, 4 D, 5 C; iguais ao banco e ao Descomplica. Imagem aberta: 3.
"""
from r2020dig_D1_lc import *  # noqa: F401,F403

q("1-espanhol",
  "O texto apresenta a **Bienalsur**, uma bienal de arte em várias cidades e países. Pede-se **com que propósito** ela foi criada. Procure as falas do diretor, com as palavras **integración** e **comunicación**.",
  "O diretor diz que a bienal quer ser **\"una herramienta de integración regional\"** (uma ferramenta de integração regional) e criar **\"canales de comunicación\"** (canais de comunicação) para que as pessoas se sintam parte de um mesmo circuito. Isso é **promover a socialização entre artistas e população**. Resposta **D**.",
  {"A": "A bienal se espalha por mais de 30 cidades de 16 países; não serve para indicar obras de Buenos Aires.",
   "B": "A União Europeia é citada como inspiração, e a bienal não busca transformar países europeus.",
   "C": "O dedo que acusa é parte de uma obra de Graciela Sacco, não uma acusação a artistas.",
   "E": "Não há esporte nem Jogos Olímpicos no texto."},
  "O que o diretor quer que as pessoas passem a sentir?",
  [ce(ES, GLOBAL, "Integração cultural por uma bienal")],
  "identificar o propósito de um evento artístico a partir de falas citadas.",
  "as palavras integración e comunicación são parecidas com o português.",
  "a abertura sobre o dedo que acusa pode desviar a leitura para C.",
  "A H6 pede usar a língua estrangeira para ampliar o acesso a culturas; aqui o passo decisivo é entender o projeto cultural descrito em espanhol.",
  "Peçam que a turma planeje um evento que ligue artistas e moradores de bairros diferentes.",
  "Bienais e festivais seguem sendo espaços de encontro entre artistas e público.")

q("2-espanhol",
  "Neruda conta um discurso feito junto com Lorca. Pede-se **a que remete** a expressão **al alimón** nesse episódio. Leia a explicação que o próprio Lorca dá sobre dois toureiros e uma só capa.",
  "Lorca explica que tourear **al alimón** é quando dois toureiros enfrentam o mesmo touro **\"con un único capote\"** (com uma única capa), e diz: **\"esto es lo que haremos en un discurso\"** (é o que faremos em um discurso). Os dois aproveitam essa forma de tourear para falar juntos: **perspicácia ao discursar inspirados nela**. Resposta **E**.",
  {"A": "A tourada é comparação para cooperação; os dois escritores não se enfrentam.",
   "B": "O texto usa a tourada como imagem do discurso, sem elogiar as touradas.",
   "C": "Há surpresa, mas a expressão nomeia o modo de falar em dupla, não a reação.",
   "D": "Neruda diz que nem conhecia a palavra; o foco é o uso no discurso, não o saber sobre tourada."},
  "Na explicação de Lorca, os dois toureiros competem ou trabalham juntos?",
  [ce(ES, VOC, "Expressão al alimón")],
  "compreender uma expressão pelo contexto de um relato.",
  "o próprio texto define a expressão.",
  "a palavra surpresa, na primeira linha, puxa para C.",
  "A H5 pede associar vocábulos e expressões ao tema; aqui o passo decisivo é ligar al alimón ao discurso a duas vozes.",
  "Em duplas, os alunos apresentam um mesmo texto alternando as frases.",
  "Discursos e apresentações em dupla seguem sendo usados em premiações e eventos.")

q("3-espanhol",
  "É uma **campanha** contra o mosquito da zika, da dengue e da chikungunya. Pede-se **como quem fala se dirige** ao leitor. Compare a frase grande, **Hoy tapamos**, com os verbos do texto menor, como **tapalo** e **ponele**.",
  "Em **\"Hoy tapamos los tanques de agua\"** (hoje tampamos as caixas d'água), o verbo inclui quem fala. Depois vêm ordens no tratamento informal do voseo: **\"tapalo\"** (tampe-a), **\"ponele un mosquitero\"** (ponha uma tela) e **\"repetilas\"** (repita-as). Ora se inclui, ora **ordena informalmente**. Resposta **B**.",
  {"A": "A campanha pede cuidados dentro de casa e não exige atividades comunitárias.",
   "C": "Há instruções, mas nenhuma bronca por erros do leitor.",
   "D": "Não aparecem vozes que discordem nem posturas opostas.",
   "E": "O Ministério da Saúde assina, mas a linguagem é próxima e informal, sem tom de autoridade que se impõe."},
  "Quem está incluído no verbo tapamos?",
  [ce(ES, "Gramática em contexto", "Imperativo com voseo e primeira pessoa do plural"), c(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Campanha de saúde")],
  "reconhecer como os verbos constroem a relação com o leitor.",
  "tapamos e tapalo estão destacados no cartaz.",
  "o voseo pode não ser reconhecido como ordem.",
  "A H7 pede relacionar estruturas linguísticas, função e uso social; aqui o passo decisivo é ver a primeira pessoa e o imperativo informal.",
  "Reescrevam as ordens com tú e com usted e comparem o efeito.",
  "Campanhas contra o mosquito costumam ser reforçadas em épocas de chuva.")

q("4-espanhol",
  "O texto discute de onde vem a expressão **che**, muito usada na Argentina. Pede-se **o que essa expressão reflete** no espanhol argentino. Veja quantas **origens** diferentes são apresentadas: valenciana, italiana e indígena.",
  "O texto diz que o **che** **\"es un hijo con varios padres\"** (é um filho com vários pais): pode ter vindo de Valência, de Veneza ou do guarani, e é **\"una palabra errante, que ha cruzado culturas\"** (uma palavra viajante, que cruzou culturas). Isso reflete a **diversidade na formação dessa variedade do castelhano**. Resposta **D**.",
  {"A": "Há números de imigrantes, mas eles não contam quantos usam a palavra.",
   "B": "A filóloga é uma das fontes; a palavra não expressa o ponto de vista dela.",
   "C": "A identificação argentina abre o texto, e em seguida ele mostra que a origem é mais complexa.",
   "E": "A hipótese guarani mostra contribuição indígena, sem falar em imposição do espanhol."},
  "O texto aponta um só pai para a palavra ou vários?",
  [ce(ES, "Aspectos culturais e interculturalidade", "Origem de che e imigração")],
  "reconhecer a diversidade na formação de uma variedade do espanhol.",
  "a metáfora dos vários pais resume o texto.",
  "C repete a primeira frase, que o texto depois relativiza.",
  "A H8 pede reconhecer a produção cultural em língua estrangeira como representação da diversidade cultural e linguística; aqui o passo decisivo é somar as várias origens de che.",
  "Peçam que a turma pesquise em casa uma gíria local e as hipóteses sobre sua origem, indicando a fonte.",
  "Palavras seguem passando de uma língua a outra com a circulação de pessoas.")

q("5-espanhol",
  "O autor comenta um pedido para evitar expressões **andaluzas** em procissões e fala do sotaque na televisão. Pede-se **o que ele defende**. Observe o que diz sobre acentos **bons e maus** e o que pede para a TV pública no final.",
  "O texto critica o preconceito de que os andaluzes falam mal, explica que o prestígio vem do poder e pede **\"todo el abanico de diversidad lingüística\"** (toda a variedade de falares) na televisão, no dia de Andaluzia. Entre as opções, isso corresponde à **luta dos andaluzes pela diversidade linguística**. Resposta **C**.",
  {"A": "O autor é contra um falar mandar sobre o outro.",
   "B": "A ideia de que o andaluz soa estranho é o estereótipo criticado.",
   "D": "A hegemonia pelo prestígio é explicada para ser questionada, não defendida.",
   "E": "O estereótipo é dos outros sobre os andaluzes, e o autor não o defende."},
  "No último parágrafo, o que o autor quer ver na televisão?",
  [ce(ES, GLOBAL, "Preconceito linguístico contra o andaluz")],
  "identificar a posição do autor sobre variação linguística.",
  "o final traz o pedido de diversidade.",
  "D repete palavras do texto, mas descreve o que ele critica.",
  "A H8 pede reconhecer a produção cultural em língua estrangeira como representação da diversidade linguística; aqui o passo decisivo é ver a defesa dos vários sotaques.",
  "Discutam que sotaques aparecem nos telejornais brasileiros.",
  "O preconceito contra sotaques segue sendo debatido na mídia.",
  extra="**Observação sobre o item:** o texto não diz que os andaluzes organizem uma luta; quem reclama a diversidade é o autor. C é a melhor por ser a única a favor da diversidade.")

gravar()

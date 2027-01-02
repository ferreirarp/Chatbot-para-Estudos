#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 2º dia: Linguagens, questões 131 a 135.

Letras resolvidas às cegas: 131 D, 132 A, 133 A, 134 C, 135 D. Nenhuma divergiu do gabarito nem do Descomplica.
Imagens abertas: 131, 133 e 134.
"""
from r2016seg_D2_lc import *  # noqa: F401,F403

q("131", SLUG["131"],
  "O **cartaz** de saúde combina título, imagens de um homem que tosse e depois sorri, e um pedido. Pede-se **para que essa combinação serve**: leia **sinal de alerta** e **procure uma unidade de saúde** e pense no que o cartaz quer do leitor.",
  "O título traz **TUBERCULOSE** e avisa que tosse por mais de três semanas **\"é sinal de alerta\"**; a sequência de fotos vai da tosse ao sorriso; o texto manda **\"Procure uma unidade de saúde\"**. A combinação **alerta a população em relação à tuberculose**. Resposta **D**.",
  {"A": "O cartaz não explica como a doença é transmitida.",
   "B": "Diz que o tratamento não pode ser interrompido, sem mostrar as formas de tratamento.",
   "C": "Não há discussão sobre tipos da doença.",
   "E": "Um cartaz informa e convida; não combate sintomas por si."},
  "O que o cartaz quer que a pessoa faça ao perceber a tosse?",
  [c(LP, ARG, "função sociocomunicativa do gênero", "Cartaz de campanha de saúde"), c(LP, FUN, "Linguagem verbal e não verbal", "Imagens em sequência")],
  "identificar a função de um cartaz de campanha.",
  "o título nomeia a doença e o alerta.",
  "B se apoia na última linha, que é um detalhe.",
  "A H21 pede reconhecer recursos verbais e não verbais usados para mudar comportamentos; aqui o passo decisivo é ver que imagem e texto levam a procurar atendimento.",
  "Peçam que a turma aponte no cartaz o alerta, a ação pedida e o incentivo.",
  "Campanhas sobre tosse persistente seguem sendo feitas na saúde pública.")

q("132", SLUG["132"],
  "O texto lista o que a **educação física** deve garantir a jovens do ensino médio. Pede-se **para que servem as práticas corporais** segundo essa proposta: veja expressões como **articulações coletivas** e **práticas corporais comunitárias** e compare com cada alternativa.",
  "O texto fala de **\"iniciativa pessoal nas articulações coletivas relativas às práticas corporais comunitárias\"** e de intervir em iniciativas públicas de esporte e lazer. As práticas são vistas como meio de **ampliar a interação social**. Resposta **A**.",
  {"B": "Não há menção a padrões de beleza.",
   "C": "Não se fala em desempenho de alto nível.",
   "D": "O texto incentiva criar e planejar as próprias práticas, o contrário de repetir movimentos prontos.",
   "E": "O trabalho aparece para falar do controle do esforço e do descanso, não de produzir mais."},
  "Que parte do texto fala de fazer atividades junto com outras pessoas?",
  [c("Educação Física", "Estudo das práticas corporais", "práticas corporais e autonomia", "Práticas corporais e vida em comunidade")],
  "reconhecer a finalidade das práticas corporais em um documento educacional.",
  "palavras como coletivas e comunitárias apontam o sentido social.",
  "o texto também trata de autonomia e descanso, que não aparecem nas alternativas.",
  "A H10 pede reconhecer a necessidade de transformar hábitos corporais em função das necessidades cinestésicas; aqui o passo decisivo é ver as práticas como atividade que o jovem organiza com os outros.",
  "Peçam que a turma planeje uma atividade de lazer para o bairro.",
  "O acesso a espaços públicos de esporte e lazer continua em debate.",
  extra="**Observação sobre o item:** o texto trata também de autonomia, lazer e políticas públicas; A é a única alternativa que se apoia nele.")

q("133", SLUG["133"],
  "Sobre **Les demoiselles d'Avignon**, o enunciado diz que há influência do **Primitivismo**, ligado à cultura de um grupo étnico. Pede-se **o que caracteriza essa cultura**: observe na imagem os rostos, sobretudo os das figuras da direita.",
  "Na pintura, os rostos das duas figuras da direita têm traços geométricos e marcados que lembram **máscaras**. Essa é a influência da **produção de máscaras ritualísticas africanas**. Resposta **A**.",
  {"B": "Não há nada na obra ligado a rituais celtas de fertilidade.",
   "C": "Não se vê festa nem cena popular mediterrânea.",
   "D": "Há nudez, mas ela por si não identifica uma cultura aborígene; o que marca o Primitivismo aqui são os rostos.",
   "E": "Não há dança nem elementos ciganos."},
  "Os rostos da direita parecem rostos comuns ou outra coisa?",
  [c(ARTES, ARTIS, "Artes Visuais", "Cubismo e arte africana")],
  "reconhecer influências culturais em uma obra de vanguarda.",
  "os rostos da direita são muito diferentes dos outros.",
  "a nudez pode levar a D.",
  "A H14 pede reconhecer o valor da diversidade artística e das inter-relações entre manifestações de grupos; aqui o passo decisivo é ver a máscara africana na pintura europeia.",
  "Comparem a obra com fotos de máscaras de museus e apontem semelhanças e diferenças.",
  "Discute-se hoje a origem de objetos africanos guardados em museus europeus.")

q("134", SLUG["134"],
  "O poema **Anoitecer**, de **A rosa do povo**, é lido no contexto da Segunda Guerra. Pede-se **que atitude** a voz do poema demonstra: repare no verso repetido no fim das estrofes, nas buzinas e sirenes, e na pergunta sobre o mundo.",
  "Cada estrofe termina com **medo** (\"desta hora tenho medo\"); há buzinas, sirenes roucas e apitos \"trágicos\", desejo de \"paz — morte\" e a pergunta **\"Haverá disso no mundo?\"** sobre delicadeza. O olhar é **pessimista** quanto ao mundo em guerra. Resposta **C**.",
  {"A": "Não há esperança como saída: a última estrofe traz corvos e degredo.",
   "B": "A voz confessa medo, sem propor resistência.",
   "D": "Não há convite a reconstruir nem à solidariedade.",
   "E": "Não há contestação que mude a condição de vítima."},
  "Alguma estrofe oferece saída, ou o medo aumenta?",
  [c(LP, LIT, "articulações entre os recursos expressivos", "Guerra e medo em A rosa do povo")],
  "relacionar a expressão lírica ao contexto histórico citado.",
  "o verso do medo se repete em cada estrofe.",
  "quem conhece o livro como engajado pode marcar B.",
  "A H17 pede reconhecer valores e sentimentos humanos presentes no patrimônio literário; aqui o passo decisivo é ver que o medo pessoal traduz a desesperança do tempo de guerra.",
  "Peçam que a turma marque as palavras de som e de medo e discutam o efeito.",
  "Poemas sobre o medo em tempos de guerra seguem sendo lidos em crises.",
  extra="**Observação sobre o item:** C fala em instituições humanas e sociais, que o fragmento não nomeia; é a melhor por ser a única sem esperança nem ação.")

q("135", SLUG["135"],
  "O texto fala de uma cantora e de um rapper que fizeram sucesso pela internet. Pede-se **a afirmação correta sobre a coesão** (ligação entre as partes do texto): teste cada expressão citada, vendo o que ela retoma e que relação cria.",
  "Em **\"ambos garantem que isso se deve à dimensão que suas carreiras tomaram através da internet\"**, **isso** aponta para a ideia já dita (as cenas de tietagem fazerem parte do cotidiano deles). É uma **remissão a ideias do texto**. Resposta **D**.",
  {"A": "Pouco depois indica passagem do tempo, não permanência.",
   "B": "Também soma MV Bill a Emicida como rapper; não retoma a expressão o rapper Emicida.",
   "C": "Se, aqui, introduz um fato que é explicado em seguida; não leva a conclusões contrárias.",
   "E": "A cantora Gaby Amarantos é uma só pessoa; ambos e a dupla falam dela e de Emicida."},
  "Isso se refere a uma palavra ou a tudo o que acabou de ser contado?",
  [c(LP, PORT, "uso dos recursos linguísticos em processo de coesão", "Referência e cadeia coesiva")],
  "analisar como expressões fazem a ligação entre as partes do texto.",
  "isso vem logo depois do trecho que retoma.",
  "E parece correta porque as expressões se referem aos mesmos artistas em parte.",
  "A H18 pede identificar elementos que fazem o tema avançar e organizam o texto; aqui o passo decisivo é achar o que cada expressão retoma.",
  "Sublinhem as cadeias de referência a cada artista em cores diferentes.",
  "Artistas seguem ganhando público pela internet.",
  extra="**Observação sobre o item:** a alternativa D chama isso de pronome indefinido, mas isso é pronome demonstrativo; a ideia de remissão está certa e o restante das alternativas está errado.")

gravar()

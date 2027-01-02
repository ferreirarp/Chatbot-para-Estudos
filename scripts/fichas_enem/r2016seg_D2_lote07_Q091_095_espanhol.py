#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 2º dia: espanhol, questões 91 a 95.

Letras resolvidas às cegas: 91 B, 92 C, 93 A, 94 C, 95 D. Nenhuma divergiu do gabarito nem do Descomplica.
Imagens abertas: 91 e 94.
"""
from r2016seg_D2_lc import *  # noqa: F401,F403

q("91-espanhol", SLUG["91-espanhol"],
  "Pede-se **o que indicam as palavras que formam a imagem** de uma propaganda contra a violência contra a mulher. Leia as palavras dentro da mão, não só a frase **Basta** de baixo, e agrupe-as pelo tipo de ação que nomeiam.",
  "Dentro da mão há palavras como **insultos** e **amenazas** (ameaças), que são agressões com palavras, e **cachetadas** (tapas), **violación** (estupro) e **rotura de huesos** (fratura de ossos), que são agressões ao corpo. A agressão é **física e verbal**. Resposta **B**.",
  {"A": "Não há número, data nem comparação que indique aumento.",
   "C": "As palavras nomeiam os atos, não quem os pratica.",
   "D": "Não há referência a países ou ao mundo.",
   "E": "Nenhuma palavra aponta a casa como o lugar da violência."},
  "Separe as palavras em duas colunas: o que se faz com o corpo e o que se faz com a fala.",
  [ce(ES, VOC, "Vocabulário sobre violência contra a mulher"), c(LP, FUN, "Linguagem verbal e não verbal", "Palavras formando imagem")],
  "reconhecer, pelo vocabulário, os tipos de agressão citados numa campanha.",
  "insultos, feminicidio e acoso sexual são parecidas com o português.",
  "C, D e E são ideias conhecidas sobre o tema, mas não estão nas palavras da mão.",
  "A H5 pede associar vocábulos e expressões ao tema; aqui o passo decisivo é perceber que as palavras reúnem agressões físicas e verbais.",
  "Peçam que a turma monte a mesma classificação e acrescente o que ficou de fora.",
  "Campanhas contra a violência à mulher continuam a nomear agressões que nem sempre são reconhecidas como tal.")

q("92-espanhol", SLUG["92-espanhol"],
  "O texto fala de xenofobia e racismo. Pede-se **para que serve** a menção aos políticos de direita e aos grandes meios de comunicação: observe o que o autor diz que eles fazem e o efeito que isso produz na sociedade.",
  "O texto diz que eles **\"ensalzan lo propio y denigren lo ajeno\" contribuyendo a crear un clima de miedo y odio** (\"exaltam o que é seu e rebaixam o que é do outro, ajudando a criar um clima de medo e ódio\"). A função é **criticar quem favorece o aparecimento do medo**. Resposta **C**.",
  {"A": "Eles não encobrem as diferenças: destacam-nas, rebaixando o que é do outro.",
   "B": "As razões econômicas aparecem ligadas aos fluxos migratórios, não ao papel de políticos e meios.",
   "D": "O texto critica um setor específico, não as atitudes dos países desenvolvidos em geral.",
   "E": "As causas das migrações são citadas antes (economia, ambiente, guerras), em outro trecho."},
  "O que esses políticos e meios ajudam a criar?",
  [ce(ES, GLOBAL, "Xenofobia e crítica a políticos e meios")],
  "reconhecer a função crítica de um trecho em texto em espanhol.",
  "miedo, odio e extraño aparecem juntos no fim.",
  "B e E usam informações reais do texto, mas de outra parte.",
  "A H7 pede relacionar as estruturas do texto à sua função; aqui o passo decisivo é ver que o verbo contribuyendo atribui a esses atores parte da responsabilidade.",
  "Peçam que a turma marque no texto o que é definição, o que é causa e o que é crítica.",
  "A hostilidade a migrantes segue sendo tema de noticiários em vários países.")

q("93-espanhol", SLUG["93-espanhol"],
  "Pede-se **o que os versos expressam sobre a América Latina** nesta canção. Observe quais países e paisagens são reunidos, o uso de **todas** e **toda** no fim e o convite dirigido a um **hermano** (irmão).",
  "A canção reúne Peru, Bolívia, Brasil e Chile, diz **\"Toda la piel de América en mi piel\"** (\"toda a pele da América na minha pele\") e convida: **\"¡Canta conmigo, canta / Hermano americano\"** (\"canta comigo, irmão americano\"). Expressa o **desejo de integração entre os povos**. Resposta **A**.",
  {"B": "Caminhar é o modo de percorrer o continente; o convite final vai além do entusiasmo pelo passeio.",
   "C": "Estanho e cobre ajudam a retratar os países, mas não são o centro dos versos.",
   "D": "Há a palavra libera, ligada à esperança e à voz, mas não se descreve uma luta para libertar oprimidos.",
   "E": "Cantar é o meio de unir; os versos não descrevem tipos humanos."},
  "Quem é chamado a cantar, e com quantas vozes e mãos?",
  [ce(ES, GLOBAL, "Canção latino-americana"), c(LP, LIT, "representação literária", "Integração latino-americana em letra de canção")],
  "interpretar uma letra de canção em espanhol sobre a América Latina.",
  "a repetição de todas e o vocativo hermano aparecem no fim.",
  "os versos citam minérios e paisagens, o que torna C atraente.",
  "A H8 pede reconhecer a produção cultural em língua estrangeira como representação da diversidade; aqui o passo decisivo é ver países diferentes reunidos num só canto.",
  "Ouçam a canção com a turma e localizem no mapa os lugares citados.",
  "A integração entre países da América Latina segue em debate em acordos regionais.")

q("94-espanhol", SLUG["94-espanhol"],
  "A reportagem fala de como as pessoas reagem a adversidades. Pede-se **um objetivo da pesquisa** feita com os alunos de Psicologia: ache o parágrafo dos pesquisadores e o que vem depois de **para**. **Resiliencia** é a capacidade de se recuperar.",
  "O texto diz que os pesquisadores analisaram as respostas **\"para evaluar su nivel de satisfacción con la vida y encontrar relaciones con su resiliencia y con la capacidad de reparación emocional\"** (\"para avaliar a satisfação com a vida e achar relações com a resiliência e a capacidade de reparação emocional\"). É **analisar os vínculos entre as três coisas**. Resposta **C**.",
  {"A": "O estudo não investiga se os traumas ajudam a resolver problemas futuros.",
   "B": "A reparação emocional é parte da inteligência emocional, mas o texto não trata da adaptação das emoções negativas como objetivo.",
   "D": "A fala do coordenador diz que essas características podem ser treinadas; isso não foi o que os questionários mediram.",
   "E": "Dotar pessoas de recursos é uma aplicação possível (\"se podría\"), não o objetivo do estudo."},
  "O que os questionários mediram e o que se quis ligar a essas medidas?",
  [ce(ES, GLOBAL, "Pesquisa sobre resiliência")],
  "distinguir o objetivo de uma pesquisa das aplicações que ela sugere.",
  "o terceiro parágrafo diz o objetivo com a palavra para.",
  "D e E repetem a fala final do coordenador, que trata de aplicações.",
  "A H6 pede usar a língua estrangeira para ter acesso a informações; aqui o passo decisivo é separar, na reportagem, objetivo e aplicação futura.",
  "Peçam que a turma identifique objetivo, participantes e possível uso em outra notícia científica.",
  "O termo resiliência aparece hoje com frequência em conversas sobre saúde emocional.",
  extra="**Observação sobre o item:** a alternativa C usa flexibilidade onde o texto diz resiliencia; vale explicar a correspondência à turma.")

q("95-espanhol", SLUG["95-espanhol"],
  "O texto homenageia o escritor mexicano Carlos Fuentes. Pede-se **o que indica a expressão \"a pulso\"** em **\"se labró a pulso su puesto\"** (\"construiu seu lugar a pulso\"). Pense em como ele chegou ao grupo de autores citado no primeiro parágrafo.",
  "**\"Se labró a pulso su puesto en él\"** quer dizer que Fuentes conquistou seu lugar no quadro de honra **com o próprio esforço**. Por isso, indica que ele **alcançou o reconhecimento por mérito próprio**. Resposta **D**.",
  {"A": "O contexto social do México aparece depois, em outra frase, e não explica a expressão.",
   "B": "A liberdade criativa também vem depois; a pulso não trata de princípio de criação.",
   "C": "Fazer parte do grupo é o que diz su puesto; a pulso diz como o lugar foi obtido.",
   "E": "Os temas da cultura mexicana não têm ligação com a expressão."},
  "A expressão fala de onde ele está ou de como chegou lá?",
  [ce(ES, VOC, "Expressão idiomática a pulso")],
  "entender uma expressão idiomática pelo contexto.",
  "o verbo labrar (construir, trabalhar) ajuda.",
  "A, B, C e E são verdadeiras ou plausíveis sobre o autor, mas não traduzem a expressão.",
  "A H5 pede associar expressões de um texto em língua estrangeira ao seu tema; aqui o passo decisivo é ler a pulso como esforço próprio.",
  "Comparem a expressão com formas do português, como na raça ou com o próprio suor.",
  "Expressões idiomáticas continuam sendo um ponto de confusão entre línguas próximas.")

gravar()

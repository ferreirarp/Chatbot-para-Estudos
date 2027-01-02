#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 2º dia: inglês, questões 91 a 95.

Letras resolvidas às cegas: 91 A, 92 B, 93 C, 94 D, 95 D. Nenhuma divergiu do gabarito nem do Descomplica.
Imagens abertas: 91, 92 e 94.
"""
from r2016seg_D2_lc import *  # noqa: F401,F403

q("91-ingles", SLUG["91-ingles"],
  "Pede-se **o propósito** de uma campanha em pôster dirigida aos croatas. Compare o alto do cartaz, que imita uma placa de trânsito com **female driver** (motorista mulher), com a faixa de baixo e pergunte para que o susto inicial serve.",
  "A faixa diz **\"Stop prejudices! Stop discrimination! The anti-discrimination act is in force in Croatia\"** (\"Chega de preconceitos! Chega de discriminação! A lei antidiscriminação está em vigor na Croácia\"). A placa imita um estereótipo para, em seguida, avisar que a lei vale. Resposta **A**.",
  {"B": "O cartaz não mostra consequências do preconceito; ele manda parar e informa que há uma lei.",
   "C": "Não há nada sobre bebida nem sobre motoristas alcoolizadas.",
   "D": "É o contrário: a ideia de que a mulher dirige mal é o preconceito que o cartaz combate.",
   "E": "A placa de pista escorregadia é só o chamariz; o assunto não é evitar acidentes."},
  "O que a frase final informa que existe na Croácia?",
  [ce(EN, GLOBAL, "Cartaz de campanha contra a discriminação")],
  "reconhecer o propósito de um cartaz que combina imagem e texto em inglês.",
  "prejudices e discrimination são parecidas com o português.",
  "quem para na placa e em female driver pode marcar D ou E.",
  "A H7 pede relacionar texto em língua estrangeira, estrutura e função; aqui o passo decisivo é ver que os imperativos e a menção à lei definem a função do cartaz.",
  "Peçam que a turma crie um cartaz que atraia com um estereótipo e o desfaça na segunda frase, e discutam os riscos dessa estratégia.",
  "Piadas sobre mulheres ao volante ainda circulam e servem para discutir estereótipos de gênero.")

q("92-ingles", SLUG["92-ingles"],
  "Pede-se **contra o que protesta** o grafite, a partir do jogo com a palavra **change**, que em inglês pode ser \"troco, moedas\" ou \"mudança\". Olhe quem segura o cartaz, o copo à frente e a ordem das duas frases.",
  "O cartaz diz **\"Keep your coins, I want change\"** (\"Fique com suas moedas, eu quero mudança\"). Quem pede não quer o troco: quer que a situação mude. O protesto é contra **a condição de vida das pessoas em miséria**. Resposta **B**.",
  {"A": "A frase recusa as moedas; nada apresenta a mendicância como escolha.",
   "C": "O pedido não é por mais doações: as moedas são recusadas em favor de uma mudança.",
   "D": "A marginalização pode ser uma parte do problema, mas o trocadilho pede mudança da situação, não apenas inclusão de quem está sem casa.",
   "E": "O cartaz diz que a pessoa quer mudar; não diz que ela é incapaz."},
  "Se a pessoa recusa moedas, que outro sentido de change ela quer?",
  [ce(EN, VOC, "Trocadilho com a palavra change"), c(ARTES, ARTIS, "Artes Visuais", "Grafite como protesto")],
  "interpretar um trocadilho em inglês num grafite.",
  "coins já anuncia o sentido de dinheiro.",
  "B, C e D tratam da pobreza; é preciso seguir o que a frase pede.",
  "A H5 pede associar vocábulos e expressões ao tema; aqui o passo decisivo é ligar change ao duplo sentido de troco e mudança.",
  "Peçam outros trocadilhos de cartazes ou grafites e o que cada sentido diz.",
  "A discussão sobre dar esmola ou mudar as condições de vida continua presente nas cidades.")

q("93-ingles", SLUG["93-ingles"],
  "O texto descreve a situação de mulheres e homens nas Ilhas Maurício. Pede-se **em torno de que decisão** os valores dessa sociedade se sustentam: procure o que foi transformado em regra, com **Constitution** (Constituição) ou **Act** (lei), e separe do que é apenas descrição.",
  "As decisões citadas são: a Constituição **\"specifically prohibits discrimination based on sex\"** (\"proíbe especificamente a discriminação por sexo\") e a lei contra a violência doméstica deu **\"greater protection and legal authority\"** (\"maior proteção e amparo legal\"). O ponto em comum é **a proteção legal da mulher contra atos discriminatórios**. Resposta **C**.",
  {"A": "O texto diz que as mulheres são as cuidadoras tradicionais, mas não há decisão sobre reconhecer essa presença.",
   "B": "O texto mostra desigualdade histórica e um quarto das gerências com mulheres; não há igualdade no trabalho a manter.",
   "D": "O texto diz que as mulheres são pouco representadas (5 de 70 cadeiras), sem medida para mudar isso.",
   "E": "Abandonar a família ou a cônjuge grávida virou crime; não foi criado auxílio."},
  "Que trechos falam de leis e do que elas proíbem ou punem?",
  [ce(EN, GLOBAL, "Papéis de gênero nas Ilhas Maurício")],
  "localizar, em texto informativo, as medidas legais sobre um tema.",
  "Constitution, discrimination e Act são fáceis de reconhecer.",
  "o texto traz muitos dados, e cada distrator aproveita um deles.",
  "A H8 pede reconhecer a produção em língua estrangeira como representação da diversidade cultural; aqui o passo decisivo é ver como os valores daquela sociedade aparecem nas leis citadas.",
  "Montem uma tabela com os fatos do texto separados em costume, dado e lei.",
  "Leis contra a violência doméstica e a discriminação são debatidas em muitos países, o Brasil entre eles.")

q("94-ingles", SLUG["94-ingles"],
  "Pede-se **a que se referem os números** ao lado do cigarro no pôster. Leia a pergunta que acompanha a imagem, **how long can you live?**, e repare como a escala lembra uma régua junto a um objeto que vai queimando.",
  "O texto pergunta **\"how long can you live?\"** (\"por quanto tempo você consegue viver?\"). A escala de 0 a 60 ao lado do cigarro que queima representa anos de vida: **a expectativa de vida de um fumante**. Resposta **D**.",
  {"A": "A escala parece medir o cigarro, mas a pergunta é sobre viver, não sobre o tamanho dele.",
   "B": "How long fala de duração, mas da vida de quem fuma (live), não da queima.",
   "C": "Não há menção à idade em que se começa a fumar.",
   "E": "Não há contagem de cigarros: há um só."},
  "De quem é a duração que a pergunta quer saber?",
  [ce(EN, GLOBAL, "Campanha contra o tabagismo"), c(LP, FUN, "Linguagem verbal e não verbal", "Imagem e texto em campanha")],
  "relacionar escala, imagem e pergunta num pôster em inglês.",
  "o cigarro mostra que o tema é o tabagismo.",
  "a régua sugere comprimento, o que leva a A.",
  "A H5 pede associar vocábulos e expressões ao tema; aqui o passo decisivo é entender how long can you live e ligar a expressão à escala.",
  "Cubram a frase e peçam hipóteses sobre os números; depois revelem a pergunta e comparem.",
  "Campanhas contra o cigarro continuam usando imagens que ligam o consumo a anos de vida.")

q("95-ingles", SLUG["95-ingles"],
  "O texto trata de uma vacina para quem não consegue largar o cigarro. Pede-se **o que ela faz**: ache o último parágrafo, em que o pesquisador explica a ideia, e note que **antibodies** são anticorpos.",
  "O pesquisador explica que a ideia é **\"to stimulate the smoker's immune system to produce antibodies [...] to destroy the nicotine molecule before it reaches the brain\"** (\"estimular o sistema imune do fumante a produzir anticorpos para destruir a molécula de nicotina antes que ela chegue ao cérebro\"). A vacina **ativa a produção de anticorpos para combater a nicotina**. Resposta **D**.",
  {"A": "A vacina é para quem já fuma e tem dificuldade de parar, não para reduzir o risco de criar dependência.",
   "B": "O texto não diz que a vacina é feita de moléculas de nicotina; diz que os anticorpos as destroem.",
   "C": "Ela não oferece outro prazer no lugar do cigarro.",
   "E": "Os estímulos no cérebro são o modo como a nicotina vicia; a vacina age antes de a molécula chegar lá."},
  "O que o sistema imune passa a produzir e contra o quê?",
  [ce(EN, GLOBAL, "Notícia científica: vacina contra a nicotina")],
  "localizar, em notícia científica em inglês, o mecanismo de uma vacina.",
  "immune, antibodies e nicotine são parecidas com o português.",
  "E usa cérebro e estímulos, que também estão no texto.",
  "A H6 pede usar a língua estrangeira para ter acesso a informações e tecnologias; aqui o passo decisivo é ler, na fala do pesquisador, o caminho da vacina até a nicotina.",
  "Peçam um esquema em três passos: vacina, anticorpos, nicotina barrada antes do cérebro.",
  "O texto, consultado em 2012, apresenta a vacina como algo ainda em desenvolvimento.")

gravar()

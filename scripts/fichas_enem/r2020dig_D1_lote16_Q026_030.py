#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Linguagens, questões 26 a 30.

Letras resolvidas às cegas: 26 C, 27 E, 28 D, 29 A, 30 E; iguais ao banco e ao Descomplica. Imagens abertas: 27 e 29.
"""
from r2020dig_D1_lc import *  # noqa: F401,F403

q("26",
  "O texto discute **masculinidade** e **dança**. Pede-se **o que a dança e suas modalidades expressam** sobre a identidade masculina. Compare o que se diz do **balé** com o que se diz das **danças folclóricas** e do **hip hop**.",
  "O texto diz que as representações de gênero **\"não se manifestam de forma igual em todas as modalidades\"** e que homens que dançam mostram a **\"não existência de um único tipo de masculinidade\"**. Há, portanto, **reconhecimento das diferentes masculinidades**. Resposta **C**.",
  {"A": "A inserção dos homens varia de uma modalidade a outra; não há padronização.",
   "B": "O texto nega que exista uma única masculinidade.",
   "D": "O balé é descrito como ligado à feminilidade na cultura ocidental, sem papel de contestação.",
   "E": "A pergunta é sobre identidade masculina, e o texto mostra pluralidade, não reforço de um modelo feminino."},
  "Os homens aparecem do mesmo jeito em todas as danças?",
  [c(EF, CORPO, "a dança", "Dança e masculinidades")],
  "reconhecer a pluralidade de identidades de gênero na dança.",
  "a frase sobre múltiplas identidades responde à pergunta.",
  "a referência à homossexualidade e ao balé pode desviar para E.",
  "A H9 pede reconhecer manifestações corporais como originárias de necessidades de um grupo social; aqui o passo decisivo é ver que cada modalidade se liga a um grupo e a suas representações.",
  "Peçam que a turma liste danças da região e quem participa delas.",
  "Os papéis de gênero nas práticas corporais seguem em debate.")

q("27",
  "A **publicidade** de um hortifrúti monta um **caça-palavras** com frutas e verduras, e uma palavra formada na vertical é destacada. Pede-se **o efeito** desse recurso. Veja qual palavra aparece e se ela é esperada nesse tipo de loja.",
  "Nas palavras **alface, batata, repolho, melancia, ameixa**, uma coluna destacada forma **CARNE**, e o texto avisa: **\"Agora você encontra carne na Hortifrúti\"**. Carne não é o que se espera de um hortifrúti: o jogo leva à **quebra de expectativa quanto aos itens da loja**. Resposta **E**.",
  {"A": "A peça anuncia um setor novo, sem falar em saúde.",
   "B": "Não há dieta na peça; a carne é um produto à venda.",
   "C": "O caça-palavras é um recurso de anúncio, não uma lista de compras.",
   "D": "Não se compara a carne com os outros itens nem se fala de equilíbrio."},
  "Uma dessas palavras não combina com as outras. Qual?",
  [c(LP, FUN, "Linguagem verbal e não verbal", "Caça-palavras em publicidade")],
  "analisar um recurso inesperado em um anúncio.",
  "o texto ao lado explica a palavra destacada.",
  "a lista de alimentos pode sugerir alimentação saudável.",
  "A H23 pede inferir objetivos e público pelos procedimentos argumentativos; aqui o passo decisivo é ver a surpresa como forma de anunciar o setor novo.",
  "Criem um caça-palavras que esconda uma novidade de outra loja.",
  "Publicidade com jogos visuais segue em outdoors e redes.")

q("28",
  "A banda **Atomic Tom** tocou no metrô com **celulares** no lugar dos instrumentos. Pede-se **o que a apresentação revela**. Observe o que os aplicativos substituíram e o que a banda fez com a música.",
  "O texto conta que cada celular substituiu um instrumento, por **\"quatro aplicativos diferentes\"**, e que a banda tocou **Take me Out** no metrô. A tecnologia abre **possibilidades de fazer música**. Resposta **D**.",
  {"A": "A troca foi uma escolha criativa; não há menção a instrumentos caros.",
   "B": "O texto não fala em música descartável; o vídeo fez sucesso.",
   "C": "A novidade está no modo de tocar, não de ouvir.",
   "E": "O metrô é o lugar da apresentação, e o destaque é o uso dos celulares como instrumentos."},
  "Os celulares serviram para ouvir ou para tocar?",
  [c(ARTES, ARTIS, "Música", "Música feita com celulares"), c(LP, DIG, "a função social das novas tecnologias", "Tecnologia e criação musical")],
  "reconhecer novas formas de produção musical.",
  "o texto nomeia os aplicativos e o que cada um substitui.",
  "E é uma leitura possível do cenário, mas não do ponto principal.",
  "A H12 pede reconhecer funções da arte e do trabalho dos artistas; aqui o passo decisivo é ver a música criada com outros meios.",
  "Experimentem um aplicativo de instrumento e comparem o som.",
  "Aplicativos seguem sendo usados para compor e gravar.")

q("29",
  "É uma **campanha** sobre eleições, com duas fotos de crianças e os botões **CORRIGE** e **CONFIRMA**. O enunciado diz que a função predominante é a **conativa** (voltada a agir sobre o leitor). Pede-se **por quê**. Veja os verbos no imperativo.",
  "O texto manda **\"anule\"** as dúvidas, **\"Confirme seus direitos\"**, **\"informe-se\"** e **\"vote consciente\"**, e diz que **\"você precisa apenas mover um dedo\"**. Quer levar o leitor a escolher com consciência: **atua sobre o interlocutor para convencê-lo**. Resposta **A**.",
  {"B": "Corrige e confirma imitam a urna e não servem para testar o canal.",
   "C": "Há texto informativo, mas as fotos têm papel central.",
   "D": "O texto verbal é parte essencial da peça, e a imagem não está sozinha.",
   "E": "A criança ajuda a comover, mas quem enuncia não expõe emoções próprias."},
  "O texto informa apenas, ou pede que o leitor faça algo?",
  [c(LP, FUN, "Funções da linguagem", "Função conativa em campanha eleitoral")],
  "reconhecer a função conativa em uma campanha.",
  "os imperativos e o pronome você aparecem.",
  "E confunde emoção despertada com função emotiva.",
  "A H19 pede analisar a função da linguagem predominante; aqui o passo decisivo é ver os verbos no imperativo dirigidos ao leitor.",
  "Marquem os verbos no imperativo em outra campanha.",
  "Campanhas pelo voto informado voltam a cada eleição.")

q("30",
  "No poema **O laço de fita**, de **Castro Alves**, o eu lírico fala de amor por **Pepita**. Pede-se **como o lirismo romântico se expressa** no fragmento. Acompanhe o **laço de fita** desde os cabelos até o pedido final sobre a cova.",
  "O eu diz **\"Prendi-me / Num laço de fita\"**, que se enrosca nos cabelos da moça e, ao final, é pedido como coroa no túmulo: **\"dá-me por c'roa... / Teu laço de fita\"**. O objeto representa a união com a amada: **fixação por signos de fusão simbólica com o ser amado**. Resposta **E**.",
  {"A": "Chamar a moça de criança é um vocativo afetuoso, sem ser o centro do poema.",
   "B": "A selva e a serpente são comparações para o cabelo e a fita, e a natureza não é a fonte principal do lirismo.",
   "C": "A morte é imaginada como momento de levar a fita, não como saída para frustração.",
   "D": "Há um pedido para não rir, mas o poema não se centra na indiferença."},
  "O que o eu lírico quer levar consigo até o fim?",
  [c(LP, LIT, "representação literária", "Lirismo amoroso romântico")],
  "reconhecer a construção simbólica do amor em um poema romântico.",
  "o laço volta a cada estrofe.",
  "C se apoia na imagem da cova.",
  "A H15 pede relacionar o texto literário ao momento de produção; aqui o passo decisivo é ver no símbolo da fita a idealização amorosa do Romantismo, citado no enunciado.",
  "Escolham um objeto que represente um afeto e escrevam sobre ele.",
  "Objetos seguem servindo de lembrança afetiva em canções e poemas.")

gravar()

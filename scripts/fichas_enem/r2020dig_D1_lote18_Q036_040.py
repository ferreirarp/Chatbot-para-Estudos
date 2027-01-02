#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Linguagens, questões 36 a 40.

Letras resolvidas às cegas: 36 B, 37 D, 38 C, 39 C, 40 A; iguais ao banco e ao Descomplica. Imagens abertas: 36 e 39.
"""
from r2020dig_D1_lc import *  # noqa: F401,F403

q("36",
  "A obra **Campo relampejante**, de **Walter de Maria**, põe hastes de ferro em um campo, e o enunciado a liga à **Land Art** (arte da terra). Pede-se **do que esse movimento trata**. Observe na foto o lugar onde a obra está e o que ela recebe.",
  "A foto mostra hastes em um campo aberto, sob céu com **raios**, e o enunciado informa que ocupam 1 600 metros quadrados no Novo México. Um espaço sem função específica, com a intervenção, **passa a existir como arte**. Resposta **B**.",
  {"A": "A paisagem é natural, mas não há multimídia na obra.",
   "C": "Hastes de ferro em um campo não são suporte tradicional como tela ou escultura de ateliê.",
   "D": "Os raios fazem parte da cena, mas o objetivo descrito não é divulgar fenômenos científicos.",
   "E": "A obra está em um local natural; a alternativa inclui também locais institucionais, o que não se aplica."},
  "O campo, antes das hastes, era chamado de obra de arte?",
  [c(ARTES, ARTIS, "Artes Visuais", "Land Art e intervenção na paisagem")],
  "compreender a proposta de um movimento artístico a partir de uma obra.",
  "a foto mostra o lugar aberto e as hastes.",
  "D e E se apoiam em elementos reais da cena.",
  "A H12 pede reconhecer funções da arte e do trabalho dos artistas; aqui o passo decisivo é ver a intervenção no espaço como obra.",
  "Proponham uma intervenção no pátio e discutam se é arte.",
  "Obras ao ar livre seguem presentes em parques e cidades.")

q("37",
  "O texto conta a história de uma **carroça sem cavalo** que assusta uma cidade. Pede-se **a função** desse texto. Repare no começo, **Conta-se que**, e no que acontece na narrativa, para decidir se é notícia ou relato de tradição.",
  "O texto começa com **\"Conta-se que\"** e repete **\"Conta-se ainda\"**, marcas de uma história passada de boca em boca, com assombração e nevoeiro. Sua função é **narrar histórias do imaginário social**. Resposta **D**.",
  {"A": "Há cidade real, mas o episódio é fantástico e apresentado como o que se conta.",
   "B": "Não informa um acontecimento comprovado, com data ou fonte.",
   "C": "O texto relata a crença, sem questioná-la.",
   "E": "Não se trata de fatos atuais de interesse público."},
  "Quem garante que isso aconteceu, segundo o texto?",
  [c(LP, ARG, "função sociocomunicativa do gênero", "Lenda urbana")],
  "reconhecer a função de uma narrativa popular.",
  "Conta-se que marca a tradição oral.",
  "a cidade nomeada pode sugerir notícia.",
  "A H3 pede relacionar informações considerando a função social dos sistemas de comunicação; aqui o passo decisivo é ver a lenda como parte do imaginário de um grupo.",
  "Peçam que a turma recolha uma lenda da região e anote quem a contou.",
  "Lendas locais seguem sendo contadas e divulgadas.")

q("38",
  "No soneto de **Cláudio Manuel da Costa**, o eu lírico fala com o **pátrio Rio**, e o enunciado liga o poema ao **contexto histórico**. Pede-se **o que o eu lírico faz**. Compare o que falta nas margens com o **campo da ambição** e o **ouro**.",
  "O rio não tem álamos, ninfas nem gado; banha **\"o vasto campo da ambição\"**, e seu calor **\"brota em ouro\"**. O eu quer despertar o rio do **\"sono vil do esquecimento frio\"**. O poema lamenta os efeitos da **cobiça e da indiferença**. Resposta **C**.",
  {"A": "O eu quer celebrar o nome do rio para a posteridade, mais que o próprio reconhecimento.",
   "B": "A paisagem pastoril é justamente o que falta ali.",
   "D": "O poema não mostra simplicidade nem equilíbrio; há contraste e lamento.",
   "E": "Há ninfa e planeta, mas eles não são símbolos positivos da terra."},
  "O que o eu diz que não se vê nas margens do rio?",
  [c(LP, LIT, "articulações entre os recursos expressivos", "Arcadismo e mineração")],
  "relacionar o poema árcade ao contexto da mineração sugerido pelas imagens.",
  "ouro e ambição aparecem no fim.",
  "A usa a ideia de posteridade do primeiro verso.",
  "A H16 pede relacionar concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é ver a natureza árcade negada para mostrar o efeito do ouro.",
  "Comparem este rio com o cenário bucólico de outro poema árcade.",
  "Os efeitos da mineração sobre rios seguem em debate.")

q("39",
  "O texto diz que brincadeiras como a **estrelinha** e a **bananeira** são os nomes populares da **roda** e da **parada de mãos**. Pede-se **que elementos** cada uma exige. Pense em como o corpo fica em cada movimento, olhando o quadro dos elementos.",
  "Na roda (estrelinha) o corpo passa de lado apoiando as mãos no chão; na parada de mãos (bananeira) ele fica de cabeça para baixo, **equilibrado** sobre as mãos. No quadro, **Apoios** e **Equilíbrios** correspondem a isso: **apoio e equilíbrio**. Resposta **C**.",
  {"A": "Pose e força não descrevem o essencial dos dois movimentos.",
   "B": "A parada de mãos é parada, sem corrida.",
   "D": "Não há saltito na roda nem suspensão em aparelho na parada de mãos.",
   "E": "Reversão e resistência não descrevem a bananeira parada."},
  "Na bananeira, o que mantém o corpo no lugar?",
  [c(EF, CORPO, "performance corporal", "Elementos gímnicos em brincadeiras")],
  "relacionar movimentos populares aos elementos da ginástica.",
  "os nomes populares são dados no texto.",
  "o quadro lista vários elementos e um deles, reversões, pode parecer servir.",
  "A H11 pede reconhecer a linguagem corporal como interação, considerando limites e adaptações; aqui o passo decisivo é analisar o que cada movimento exige do corpo.",
  "Com segurança e apoio, experimentem posições de apoio no chão e conversem sobre adaptações.",
  "Brincadeiras de movimento seguem nas aulas de Educação Física.",
  extra="**Observação sobre o item:** a descrição dos movimentos vem de conteúdo escolar de Educação Física, sem fonte citada.")

q("40",
  "Em **Senhora**, de **Alencar**, o narrador descreve a honestidade de **Seixas** e a moral **fácil e cômoda** da sociedade. Pede-se **que concepção** o narrador romântico repercute. Observe o tom com que ele fala dessa moral.",
  "O narrador diz que a honestidade de Seixas tomou uma têmpera **\"flexível da cera\"** e critica a **\"moral fácil e cômoda\"**, em que o interesse próprio tem liberdade se evitar o escândalo. Ele resiste a essa **relativização dos parâmetros éticos**. Resposta **A**.",
  {"B": "Seixas não é apresentado como exemplo de nobreza; sua honestidade se dobra.",
   "C": "O alvo é a moral permissiva, não a austeridade.",
   "D": "A família não é discutida no fragmento.",
   "E": "O amor é citado como campo onde tudo se permite, sem papel de aperfeiçoamento."},
  "O narrador elogia ou critica a moral que descreve?",
  [c(LP, LIT, "elementos de continuidade e ruptura", "Crítica moral em Senhora")],
  "reconhecer valores éticos na voz de um narrador.",
  "a expressão fácil e cômoda indica julgamento.",
  "B parte da frase inicial, que elogia antes de ressalvar.",
  "A H17 pede reconhecer valores sociais e humanos atualizáveis no patrimônio literário; aqui o passo decisivo é ver a crítica à moral flexível.",
  "Discutam um exemplo atual de honestidade que só se mantém sem escândalo.",
  "A ética diante do interesse próprio segue em discussão.")

gravar()

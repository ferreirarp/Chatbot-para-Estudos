#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 2º dia: Linguagens, questões 96 a 100.

Letras resolvidas às cegas: 96 D, 97 B, 98 D, 99 A, 100 E. Nenhuma divergiu do gabarito nem do Descomplica.
Imagens abertas: 96 e 98.
"""
from r2016seg_D2_lc import *  # noqa: F401,F403

q("96", SLUG["96"],
  "Pede-se **que vanguarda** (movimento artístico inovador do começo do século XX) o quadro e o texto representam. Junte o que o texto II diz sobre a vida moderna, com automóvel e trem, ao título do quadro e às formas repetidas e em movimento.",
  "O texto II fala do homem moderno, que **\"registra cem vezes mais impressões\"** que o artista do século XVIII, e da paisagem rasgada por um automóvel ou trem. O quadro, de 1912, chama-se **hieroglífica dinâmica** e mostra formas repetidas que dão sensação de movimento. É o **Futurismo**, que propunha uma estética baseada na vida moderna. Resposta **D**.",
  {"A": "Há fragmentação no quadro, mas o texto e o título destacam velocidade e vida moderna, não o questionamento da perspectiva.",
   "B": "Não há figuras deformadas para criticar a arte acadêmica, nem o texto trata disso.",
   "C": "Nada no quadro ou no texto nega a própria arte.",
   "E": "O quadro é cheio de curvas e diagonais, sem equilíbrio de linhas horizontais e verticais."},
  "De que experiências da vida moderna o texto II fala?",
  [c(ARTES, ARTIS, "Artes Visuais", "Vanguardas europeias: Futurismo")],
  "relacionar uma obra e um texto a uma vanguarda europeia.",
  "dinâmica no título e automóvel no texto apontam para o movimento.",
  "a fragmentação visível no quadro leva a pensar no Cubismo (A).",
  "A H13 pede analisar produções artísticas como meio de explicar culturas; aqui o passo decisivo é ler quadro e texto como expressão da experiência de velocidade da vida moderna.",
  "Comparem este quadro com um cubista e listem o que indica movimento em cada um.",
  "A ideia de que a tecnologia acelera a percepção continua em debate com as telas.")

q("97", SLUG["97"],
  "Pede-se **a que gênero** pertence o texto sobre a prisão de um falsificador. Olhe o título, quem é citado, as datas, o lugar e o modo de contar: há opinião, enredo inventado ou relato de um fato com suas consequências?",
  "O texto informa quem (M.O.P., 37 anos), o que fazia (falsificava documentos desde 2003), o que aconteceu (foi indiciado pela polícia) e onde (São Paulo). É o relato de fatos que levaram ao indiciamento: uma **notícia**. Resposta **B**.",
  {"A": "Não há personagem inventado nem discussão de problemas existenciais.",
   "C": "Há um toque de humor (\"Atropelara a gramática\"), mas o centro é informar um fato real, não comentar o cotidiano de forma pessoal.",
   "D": "O texto não defende uma posição do veículo sobre os documentos.",
   "E": "O fato tem um lado curioso, mas o texto traz dados e não é construído para fazer rir."},
  "O texto informa um fato ou defende uma opinião?",
  [c(LP, TEXTO, "modos de organização", "Gênero notícia")],
  "identificar o gênero de um texto pelo assunto, pela organização e pela linguagem.",
  "nomes, datas e local mostram o caráter informativo.",
  "o tom bem-humorado pode levar a C ou E.",
  "A H1 pede identificar linguagens e recursos como marcas dos sistemas de comunicação; aqui o passo decisivo é reconhecer os elementos informativos próprios da notícia.",
  "Peçam que a turma reescreva o fato como crônica e compare o que muda.",
  "Falsificação de documentos continua sendo assunto policial.")

q("98", SLUG["98"],
  "Pede-se **o que torna a décollage** (técnica que arranca ou rasga camadas de imagens coladas) representativa dos anos 1960 nesta obra. Observe os pedaços de cartazes, as letras, a fotografia e o que surge da mistura deles.",
  "A obra sobrepõe e rasga pedaços de cartazes de cinema, com texto, fotografia e o nome Marilyn. Com isso, **faz conviver campos de expressão diferentes** (publicidade, cinema, fotografia, artes visuais) e **dá novos significados** ao material. Resposta **D**.",
  {"A": "Rasgar as imagens é o contrário de conservá-las.",
   "B": "Usar cartazes já impressos não mostra uma proposta de sustentabilidade.",
   "C": "Os cartazes antigos continuam à vista; o passado não é encoberto.",
   "E": "Rasgar e compor exigem trabalho manual do artista."},
  "De que meios vêm os pedaços que formam a imagem?",
  [c(ARTES, ARTIS, "Artes Visuais", "Décollage e cultura de massa")],
  "reconhecer a função de uma técnica artística na composição de sentido.",
  "as letras de cartaz e o rosto famoso indicam a origem publicitária.",
  "B soa atual, mas não se apoia na obra.",
  "A H12 pede reconhecer o trabalho dos artistas em seus meios culturais; aqui o passo decisivo é ver que o material vem da comunicação de massa e ganha outro sentido.",
  "Com revistas velhas, colem camadas e rasguem partes; discutam o que aparece.",
  "Reaproveitar imagens da mídia é prática comum na arte e nas redes.")

q("99", SLUG["99"],
  "Pede-se **que oposição** representa a vida na metrópole neste poema. Acompanhe o eu lírico no bonde: note quantas pessoas há em cada estrofe e como ele diz se sentir no começo e no fim.",
  "Primeiro, \"No banco ninguém, / Estou só\". Depois sobe um homem e o eu lírico tem companhia. Por fim, \"O bonde está cheio, / [...] Não sou mais ninguém\": no meio de muitos, ele se perde. A oposição é entre **a solidão e a multidão**. Resposta **A**.",
  {"B": "Não há falta e satisfação de necessidades; o tema é estar só ou entre muitos.",
   "C": "O bonde viaja, mas o poema não compara velocidade.",
   "D": "Há um companheiro, mas não se fala de amizade nem de indiferença entre pessoas.",
   "E": "As coisas mudam a cada estrofe; não há estagnação."},
  "Como o eu lírico se sente com o banco vazio e com o bonde cheio?",
  [c(LP, LIT, "representação literária", "A vida urbana na poesia de Mário de Andrade")],
  "interpretar a representação da cidade em um poema.",
  "as três estrofes aumentam o número de pessoas.",
  "D parece possível por causa da palavra companheiro.",
  "A H15 pede relacionar o texto literário ao momento de sua produção; aqui o passo decisivo é ligar o crescimento das cidades, citado no enunciado, à experiência de estar só na multidão.",
  "Peçam que a turma conte, em três frases, uma viagem de ônibus com o mesmo movimento.",
  "A sensação de anonimato em grandes cidades continua sendo tema de canções e crônicas.")

q("100", SLUG["100"],
  "O texto descreve o **hip hop** como movimento cultural das periferias. Pede-se **outra característica reconhecida** desse mesmo movimento: procure, nas alternativas, a expressão artística que faz parte dele, e não de outra manifestação.",
  "O rap faz parte do hip hop e se caracteriza por **declamações rápidas e ritmadas de um texto, com alturas aproximadas** (a voz fica perto da fala, sem melodia marcada). Resposta **E**.",
  {"A": "Mangá é o nome dado, na alternativa, a um tipo de desenho, sem relação com o hip hop descrito.",
   "B": "A própria alternativa atribui esse visual ao punk, outro movimento.",
   "C": "Rabiscar frases em fachadas é pichação. A arte visual ligada ao hip hop é o grafite, que é outra coisa; por isso a pichação não é a característica pedida.",
   "D": "O moonwalk é um passo específico, que a alternativa não liga ao hip hop."},
  "Qual linguagem musical nasce dentro do hip hop?",
  [c(ARTES, ARTIS, "Música", "Hip hop e rap")],
  "reconhecer características de um movimento cultural urbano.",
  "rap é muito conhecido entre jovens.",
  "a pichação (C) também é associada às periferias e pode confundir.",
  "A H13 pede analisar produções artísticas como meio de explicar culturas; aqui o passo decisivo é ligar o rap à cultura hip hop descrita no texto.",
  "Peçam que a turma ouça um rap e identifique ritmo, rima e tema social.",
  "Letras de rap seguem tratando de problemas vividos nas periferias.")

gravar()

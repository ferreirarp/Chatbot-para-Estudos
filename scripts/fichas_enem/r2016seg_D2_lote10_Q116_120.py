#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 2º dia: Linguagens, questões 116 a 120.

Letras resolvidas às cegas: 116 A, 117 C, 118 A, 119 E, 120 A. Nenhuma divergiu do gabarito nem do Descomplica.
Imagem aberta: 117.
"""
from r2016seg_D2_lc import *  # noqa: F401,F403

q("116", SLUG["116"],
  "O trecho de **Esaú e Jacó** compara a narrativa a um jogo de xadrez e fala de um **par de lunetas** para o leitor. Pede-se **o que a leitura literária deve levar em conta**: veja a quem o narrador se dirige e o que esse leitor precisa fazer.",
  "O narrador oferece ao leitor **\"um par de lunetas para que o leitor do livro penetre o que for menos claro\"** e o convida a aceitar a comparação e distinguir as peças. O sentido depende do trabalho de quem lê: **o leitor é peça fundamental na construção dos sentidos**. Resposta **A**.",
  {"B": "Lunetas é uma metáfora para a ajuda à compreensão, não um objeto para ler melhor.",
   "C": "O narrador pede a participação do leitor e das próprias personagens; não se apresenta como único criador de sentido.",
   "D": "O xadrez é usado como comparação; o trecho não trata a literatura como passatempo.",
   "E": "A solidariedade citada é entre as personagens e o autor, não entre autores."},
  "Quem precisa distinguir o rei e a dama no jogo proposto?",
  [c(LP, LIT, "representação literária", "Narrador e leitor em Machado de Assis")],
  "reconhecer a participação do leitor proposta pelo narrador.",
  "o narrador fala diretamente com o leitor, em se aceitas.",
  "B e E usam palavras do trecho em sentido literal.",
  "A H16 pede relacionar concepções artísticas a procedimentos de construção do texto literário; aqui o passo decisivo é ver, na conversa com o leitor, uma concepção de leitura participativa.",
  "Procurem outros momentos de narradores que falam com o leitor e discutam o efeito.",
  "Jogos e narrativas interativas também pedem que o público complete sentidos.")

q("117", SLUG["117"],
  "A tirinha trata de como as notícias circulam. Pede-se **a que falta se deve a crítica** feita a uma ferramenta de mídia. Compare a pressa do homem com as folhas e o grito **parem as prensas** com o que os outros dois já sabem.",
  "O homem quer parar as prensas (máquinas de imprimir jornal) com uma notícia bombástica, mas os colegas dizem que **\"a notícia já foi divulgada nos blogs, Twitter e todas as redes sociais\"**. A crítica recai sobre o jornal impresso, que não tem a **instantaneidade** das redes. Resposta **C**.",
  {"A": "Não se fala em opinião de leitores.",
   "B": "O problema não é falta de equipamento, e sim que a imprensa impressa chega depois.",
   "D": "Ninguém duvida do que os blogs publicaram; é o homem das folhas que não acredita nas novas tecnologias.",
   "E": "Não há menção à linguagem nem ao público jovem."},
  "Quem publicou primeiro a notícia?",
  [c(LP, DIG, "a função social das novas tecnologias", "Jornal impresso e redes sociais"), c(LP, FUN, "Linguagem verbal e não verbal", "Tirinha")],
  "reconhecer a crítica a um meio de comunicação numa tirinha.",
  "a segunda fala informa que a notícia já circulou.",
  "D é atraente porque a fala final trata de acreditar em tecnologias.",
  "A H4 pede reconhecer posições críticas aos usos das linguagens e das tecnologias; aqui o passo decisivo é ver que o alvo é a lentidão do jornal impresso.",
  "Acompanhem uma mesma notícia numa rede social e num jornal e registrem os horários.",
  "Jornais impressos continuam se adaptando à velocidade das redes.")

q("118", SLUG["118"],
  "O texto é um **rótulo de adoçante**. Pede-se **sobre o que ele informa** o leitor, como objetivo principal. Passe pelos blocos (equivalência, ingredientes, aviso sobre glúten, informação nutricional e orientação) e veja o que a maioria deles trata.",
  "O rótulo lista os **ingredientes**, informa que não contém glúten e traz a **informação nutricional** da porção. O conjunto trata da **composição nutricional do produto**. Resposta **A**.",
  {"B": "O texto diz que é preferível consumir sob orientação, o que não é obrigatório nem o objetivo central.",
   "C": "Os ingredientes são listados, sem a medida de cada um.",
   "D": "A porção informada é uma referência para a tabela, não uma recomendação diária.",
   "E": "A equivalência é de poder adoçante (4 gotas por 1 colher de açúcar), não de calorias."},
  "Que tipo de informação ocupa mais espaço no rótulo?",
  [c(LP, ARG, "função sociocomunicativa do gênero", "Rótulo de alimento")],
  "identificar a finalidade de um rótulo.",
  "ingredientes e informação nutricional dominam o texto.",
  "E mistura equivalência de sabor com equivalência de calorias.",
  "A H3 pede relacionar informações considerando a função social do sistema de informação; aqui o passo decisivo é ligar as partes do rótulo à sua função.",
  "Comparem dois rótulos e identifiquem o que a lei e o fabricante querem que se saiba.",
  "A leitura de rótulos ajuda escolhas de alimentação.")

q("119", SLUG["119"],
  "O poema de Adélia Prado conta uma cena: limpar os peixes pescados pelo marido. **Prosaica** quer dizer comum, do dia a dia. Pede-se **o que a voz do poema reconhece** nessa ação: note como ela descreve a cozinha, os toques e o final.",
  "A mulher diz que **\"é tão bom, só a gente sozinhos na cozinha\"**, os cotovelos se esbarram, e ao final **\"somos noivo e noiva\"**. Limpar peixes juntos vira momento de intimidade, que **consagra a cumplicidade no casamento**. Resposta **E**.",
  {"A": "Não se fala do que o marido espera dela.",
   "B": "Ela se levanta e ajuda porque quer e gosta, sem imposição.",
   "C": "O poema não trata a tarefa como masculina.",
   "D": "As vozes combinam: ele conta a pesca, ela compartilha o momento."},
  "Como ela se sente na cozinha com ele, e o que o último verso diz dos dois?",
  [c(LP, LIT, "representação literária", "Cotidiano na poesia de Adélia Prado")],
  "interpretar o sentido de uma ação cotidiana num poema.",
  "o último verso explicita o clima de namoro.",
  "quem lê só o começo, sobre outras mulheres, pode marcar B.",
  "A H17 pede reconhecer valores humanos presentes no patrimônio literário; aqui o passo decisivo é ver na tarefa partilhada o valor da cumplicidade.",
  "Peçam que a turma escreva sobre uma tarefa comum que aproxima duas pessoas.",
  "A divisão das tarefas de casa continua em debate.")

q("120", SLUG["120"],
  "O trecho de Osman Lins fala de fiar e tecer e está cortado por sequências de palavras em maiúsculas, como **LÃ**, **FUSO** e **TEAR**. Pede-se **em que consiste o procedimento** usado para falar de literatura: observe de que assunto são essas palavras e como voltam.",
  "Os termos destacados (FIANDEIRA, FUSO, TRAMA, URDIDURA, LÃ) são do universo do tecer e voltam várias vezes entre as frases, como fios que cruzam a trama. Assim o texto, ele próprio **tecido**, alude ao trabalho do escritor, que ordena materiais dispersos. Resposta **A**.",
  {"B": "Os termos têm relação clara com o assunto e não mostram desordem: o texto elogia a ordem.",
   "C": "Não há referência ao escultor; o assunto é o tecido.",
   "D": "O narrador não recrimina a natureza; fala do trabalho humano de ordenar.",
   "E": "Alquimia e álgebra são comparações positivas; não há disputa que diminua o escritor."},
  "As palavras em maiúsculas têm relação com o assunto? Por que voltam?",
  [c(LP, LIT, "associações entre concepções artísticas", "Texto como tecido em Osman Lins")],
  "reconhecer um procedimento gráfico que constrói o sentido do texto literário.",
  "as palavras destacadas são todas do campo da tecelagem.",
  "a linguagem densa pode levar a buscar relações que não estão lá.",
  "A H16 pede relacionar concepções artísticas a procedimentos de construção do texto literário; aqui o passo decisivo é ligar o destaque repetido à metáfora do texto como tecido.",
  "Peçam que a turma crie um parágrafo em que palavras repetidas desenhem o tema.",
  "Poetas e designers seguem usando a disposição das palavras como parte do sentido.")

gravar()

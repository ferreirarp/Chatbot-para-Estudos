#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 2º dia: Linguagens, questões 101 a 104 e 115.

Letras resolvidas às cegas: 101 B, 102 E, 103 C, 104 A, 115 E. Nenhuma divergiu do gabarito nem do Descomplica.
Imagens abertas: 103 e 104.
"""
from r2016seg_D2_lc import *  # noqa: F401,F403

q("101", SLUG["101"],
  "O texto explica a **Web Semântica**. Pede-se **em que ela ajudará o usuário**: repare na comparação com minerar a internet e no que se diz sobre o significado das informações, a busca e a organização dos conteúdos.",
  "O texto diz que cada informação virá **\"com um significado bem definido\"** e que **\"você não vai mais precisar minerar a internet em busca daquilo que você procura\"**. Ou seja, ficará mais fácil **localizar informações com mais precisão**. Resposta **B**.",
  {"A": "O texto diz o contrário: a informação deixará de ficar solta e passará a se comportar como um todo.",
   "C": "Fala-se em encontrar melhor, não em captar dados mais depressa.",
   "D": "Os dados passarão a ter significado bem definido.",
   "E": "O projeto organiza o conteúdo, mas não limita a navegação ao que já está organizado."},
  "O que o usuário deixará de precisar fazer?",
  [c(LP, DIG, "a função social das novas tecnologias", "Web Semântica e busca de informações")],
  "inferir o benefício de uma tecnologia descrita em texto informativo.",
  "a metáfora de minerar explica a dificuldade atual.",
  "C confunde precisão com velocidade.",
  "A H28 pede reconhecer a função e o impacto das tecnologias; aqui o passo decisivo é ligar significado definido a busca mais precisa.",
  "Façam a mesma busca com palavras ambíguas e discutam como o significado ajudaria.",
  "Ferramentas de busca e assistentes continuam tentando interpretar o sentido das perguntas.")

q("102", SLUG["102"],
  "A reportagem trata de uma pesquisa com células. Pede-se **o objetivo do autor**, deduzido do gênero e da construção do texto. Observe quem fala, em que pessoa o texto é escrito e o espaço dado a dados e a opiniões.",
  "O texto relata o que um grupo de pesquisadores dos EUA conseguiu fazer, cita a revista Science, explica o método e traz uma fala entre aspas. É uma notícia, escrita sem opinião do autor: o objetivo é **informar os resultados de uma nova pesquisa**. Resposta **E**.",
  {"A": "A fala da diretora é uma citação dentro da notícia, não o objetivo do texto.",
   "B": "O autor não se apresenta como especialista nem dá opinião.",
   "C": "O método é citado, mas os passos do experimento não são descritos.",
   "D": "O texto não defende a pesquisa; relata o que foi feito e o que pode permitir."},
  "O autor opina ou relata?",
  [c(LP, ARG, "função sociocomunicativa do gênero", "Notícia de divulgação científica")],
  "identificar a finalidade de uma notícia científica.",
  "o texto atribui as afirmações a pesquisadores e à revista.",
  "a citação final leva a A ou D.",
  "A H23 pede inferir o objetivo do produtor pelos procedimentos usados; aqui o passo decisivo é ver a impessoalidade e o uso de fontes.",
  "Peçam que marquem no texto o que é fato, o que é citação e se há opinião do autor.",
  "Pesquisas com células-tronco continuam a aparecer no noticiário de saúde.")

q("103", SLUG["103"],
  "Pede-se **um objetivo implícito** (não dito de forma direta) do aviso colocado num hotel, além de informar que há filmagem e evitar atos indesejados. Leia a segunda frase, sobre as imagens, e pense a quem ela tranquiliza.",
  "Depois de dizer que o ambiente é filmado, o aviso acrescenta que as imagens são **confidenciais e protegidas nos termos da lei**. Isso dá ao hóspede a garantia de que sua imagem não será usada de qualquer jeito: o hotel **assegura que resguardará a privacidade dos hóspedes**. Resposta **C**.",
  {"A": "O aviso não fala de danos nem de responsabilidade por eles.",
   "B": "Nada se diz sobre as câmeras serem quebradas ou sobre apagar provas.",
   "D": "O aviso não proíbe a circulação em nenhuma área.",
   "E": "Confidencialidade diz respeito a quem pode ver as imagens; o aviso não trata de pedidos de hóspedes."},
  "Por que um hotel avisaria que as imagens são confidenciais?",
  [c(LP, ARG, "relação entre usos e propósitos comunicativos", "Aviso e intenção implícita")],
  "inferir a intenção não declarada de um aviso.",
  "confidenciais e protegidas apontam para cuidado com o hóspede.",
  "E tem um fundo plausível, porque informar a confidencialidade também pode desanimar pedidos.",
  "A H23 pede inferir objetivos e público pelos procedimentos usados; aqui o passo decisivo é perguntar para que serve a segunda frase, que não é necessária para avisar da filmagem.",
  "Comparem com avisos que dizem só Sorria, você está sendo filmado e discutam o que muda.",
  "A proteção de imagens e dados pessoais é assunto frequente hoje.",
  extra="**Observação sobre o item:** a dúvida razoável fica entre C e E, porque protegidas nos termos da lei também sugere que não serão entregues a qualquer pessoa; C é a leitura mais direta.")

q("104", SLUG["104"],
  "Pede-se **o termo que antecipa** uma informação, isto é, que aponta para algo que ainda vai aparecer (os outros **retomam** o que já foi dito). Em cada trecho, descubra se o referente do termo sublinhado está antes ou depois dele.",
  "Em **\"Gostar daquilo que é gostável é fácil: gentileza, bom humor, inteligência, simpatia\"**, **daquilo** aponta para a frente: o que é gostável só é listado depois dos dois-pontos. Resposta **A**.",
  {"B": "Tudo isso retoma a lista que acabou de ser dita.",
   "C": "Que retoma hora, palavra imediatamente anterior.",
   "D": "La retoma pessoa, citada antes.",
   "E": "Essa retoma a encrenca formada pelos defeitos e diferenças já enumerados."},
  "Antes de daquilo, alguém já disse o que é gostável?",
  [c(LP, PORT, "uso dos recursos linguísticos em processo de coesão", "Catáfora e anáfora")],
  "diferenciar elementos que antecipam dos que retomam informações.",
  "os dois-pontos mostram a lista que vem depois.",
  "B está perto da lista, mas depois dela.",
  "A H18 pede identificar elementos que organizam o texto e fazem o tema avançar; aqui o passo decisivo é localizar o referente de cada termo.",
  "Marquem com setas, para trás ou para a frente, os pronomes de um parágrafo.",
  "Saber a que um pronome se refere evita mal-entendidos em mensagens escritas.")

q("115", SLUG["115"],
  "O texto fala dos **brinquedos cantados** (brincadeiras com canções). Pede-se **onde está seu valor** para a tradição cultural: releia o último parágrafo, que trata do que essas letras e coreografias desenvolvem na criança.",
  "O texto diz que eles desenvolvem **habilidades motoras** (ritmo, equilíbrio e outras) e, no cognitivo, **atenção, imaginação e criatividade**. Juntando os dois, o valor está na **possibilidade de contribuir para o desenvolvimento integral do indivíduo**. Resposta **E**.",
  {"A": "Fala só de força motora, que nem é citada, e deixa de fora o lado cognitivo.",
   "B": "O texto não diz que as brincadeiras não têm regras.",
   "C": "A origem difícil de determinar é informada, mas não é o que dá valor à brincadeira.",
   "D": "Não se fala em técnicas nem em motricidade esportiva."},
  "Que capacidades, além das do corpo, o texto diz que são desenvolvidas?",
  [c("Educação Física", "Estudo das práticas corporais", "as brincadeiras", "Brinquedos cantados e desenvolvimento infantil")],
  "reconhecer o valor de uma manifestação da cultura corporal.",
  "o texto lista habilidades motoras e cognitivas.",
  "C repete uma informação do primeiro parágrafo e atrai quem liga tradição a antiguidade.",
  "A H9 pede reconhecer as manifestações corporais como originárias de necessidades de um grupo; aqui o passo decisivo é ver o papel da brincadeira na formação das crianças do grupo.",
  "Brinquem de uma cantiga e peçam que a turma diga o que precisou fazer com o corpo e a atenção.",
  "Cantigas de roda continuam presentes em escolas de educação infantil.")

gravar()

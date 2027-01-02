#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Linguagens, questões 31 a 35.

Letras resolvidas às cegas: 31 A, 32 B, 33 E, 34 D, 35 C. Só a 34 divergiu: banco e Descomplica marcam E.
A Q34 foi descartada do cálculo da nota pelo Inep (data/enem/oficial/2020_digital_D1_CD1.json).
"""
from r2020dig_D1_lc import *  # noqa: F401,F403

q("31",
  "O texto fala de jovens que buscam a **forma ideal** segundo a mídia. Pede-se **a que** eles ligam essa conquista. Veja as atitudes citadas no fim: dietas, remédios e exercícios, e como são feitas.",
  "O texto cita dietas **\"por conta própria\"**, automedicação e exercícios **\"sem orientação\"**, tudo para emagrecer **\"a qualquer custo\"**. São **hábitos inadequados à saúde no cotidiano**. Resposta **A**.",
  {"B": "A automedicação é o contrário de buscar auxílio médico.",
   "C": "Os exercícios são feitos sem orientação, sem falar em programas de academias.",
   "D": "A preocupação, antes predominantemente feminina, hoje atinge outros adolescentes; a pergunta é sobre o que eles fazem.",
   "E": "As dietas são por conta própria, sem nutricionista."},
  "As atitudes citadas têm acompanhamento de alguém?",
  [c(EF, CORPO, "exercício físico e saúde", "Dieta sem orientação")],
  "identificar riscos à saúde em busca de um padrão de corpo.",
  "as expressões por conta própria e sem orientação são claras.",
  "a menção à mídia pode levar a D.",
  "A H10 pede reconhecer a necessidade de transformar hábitos corporais; aqui o passo decisivo é ver que os hábitos descritos prejudicam a saúde.",
  "Discutam onde buscar orientação antes de mudar alimentação e exercícios.",
  "Dietas divulgadas na internet seguem preocupando profissionais de saúde.")

q("32",
  "O texto é um conto que recria **cartas de Mário de Andrade** a Drummond, falando de um **Carlos dividido**. Pede-se **em que se centra** a expressividade do resultado. Repare no **às vezes** repetido e nos muitos **autores e estilos** citados.",
  "A cada **\"Às vezes\"**, Carlos se aproxima de um modelo: as **\"palmeiras paródicas\"** de Oswald, o **\"cinzel de Bilac\"**, os decadentistas franceses, Tristão de Ataíde, o verso **\"saracoteando\"**. O escritor se forma juntando essas referências: **colagem de estilos e estéticas**. Resposta **B**.",
  {"A": "Carlos oscila, mas o texto não busca um modelo único como ideal; ele acumula vários.",
   "C": "O conto tem um remetente ficcional, mas o efeito pedido recai sobre a mistura de estilos.",
   "D": "O discurso segue uma linha, com repetição de às vezes, sem se fragmentar.",
   "E": "A mistura de popular e erudito aparece em parte, mas o foco são os vários estilos."},
  "Quantos modelos de escrita aparecem no texto?",
  [c(LP, LIT, "associações entre concepções artísticas", "Conto a partir de cartas"), c(LP, FUN, "Intertextualidade", "Referências a poetas e críticos")],
  "reconhecer a intertextualidade como recurso de um conto.",
  "o às vezes organiza a lista.",
  "A também fala de dúvida entre modelos.",
  "A H16 pede relacionar concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é ver a colagem como procedimento.",
  "Escrevam um parágrafo que imite dois estilos diferentes.",
  "Escrever a partir de cartas e outros textos segue comum na literatura.")

q("33",
  "No texto, **Torquato Neto** se dirige ao leitor como **meu chapa** e fala de risco na poesia. Pede-se **o que ele mobiliza** para falar disso. Note as **citações** de outras vozes e a história curta do **homem e o boi**.",
  "O texto retoma frases de canções (**\"como dois e dois são quatro\"**, **\"perigoso, divino, maravilhoso\"**), conta a anedota do **homem e o boi** no matadouro e conclui que **\"quem não se arrisca não pode berrar\"**. Essas referências defendem **uma atitude destemida diante dos riscos da criação**. Resposta **E**.",
  {"A": "Há gíria, mas o alvo não é a linguagem enfeitada da tradição.",
   "B": "O texto não promete felicidade ao leitor; fala de perigo.",
   "C": "Não se ironiza a adequação ao gosto do público como ideia central; cobra-se coragem.",
   "D": "O texto é em prosa, mas o foco não é o senso comum sobre os obstáculos do ofício, e sim o risco."},
  "Para que serve a história do homem e do boi?",
  [c(LP, LIT, "associações entre concepções artísticas", "Poética do risco"), c(LP, FUN, "Intertextualidade", "Citações de canções e anedota")],
  "identificar recursos que sustentam uma concepção de poesia.",
  "a ideia de arriscar-se é repetida.",
  "reconhecer as citações exige repertório de canções.",
  "A H16 pede relacionar concepções artísticas e procedimentos de construção; aqui o passo decisivo é ligar citações e anedota à defesa da coragem.",
  "Conversem sobre o que significa arriscar em uma criação escolar.",
  "Canções e poemas da Tropicália seguem sendo citados.")

q("34",
  "O texto trata das **cartas** como objeto de interesse crescente neste século. Pede-se **por que** o gênero passou a ter função de **material científico**. Leia o que se diz sobre **publicações** e sobre os estudos que tratam as cartas como **protagonistas**.",
  "O texto diz que cresceu o interesse por memórias, diários e cartas, que agora são estudados **\"como objetos de pesquisa\"** e **\"como protagonistas\"**, e cita um livro com a correspondência entre dois escritores, publicado com cuidado. Na leitura do gabarito, a carta passa a **fazer parte do acervo literário do país**. Resposta **E**.",
  {"A": "O texto não fala do estilo de autores famosos como motivo.",
   "B": "As cartas não são vistas como simples fonte sobre os interlocutores; o texto recusa tratá-las como coadjuvantes.",
   "C": "O texto diz o contrário: as cartas são frágeis e desaparecem se não forem preservadas.",
   "D": "O trabalho reconstitui as condições de produção de cada carta; o texto não diz que a função científica venha de registrar um momento social mais amplo."},
  "Quando uma carta é publicada e estudada por si, que lugar ela passa a ter?",
  [c(LP, TEXTO, "atividades de produção escrita e de leitura", "Cartas como objeto de estudo")],
  "identificar a nova função atribuída a um gênero textual.",
  "a palavra protagonistas marca a mudança.",
  "o texto não usa a expressão acervo literário, e D parece próxima da reconstituição das condições de produção.",
  "A H4 pede reconhecer posições críticas aos usos sociais das linguagens; aqui o passo decisivo é perceber a mudança no modo de usar as cartas.",
  "Discutam que mensagens de hoje valeria guardar para pesquisa.",
  "A preservação de mensagens digitais é uma questão atual.",
  extra="**Observação sobre o item:** o Inep descartou esta questão do cálculo da nota (nos microdados, o motivo é \"Anulado pela TRI\", o modelo estatístico da prova); o gabarito oficial segue E. Na resolução feita sem o gabarito, a leitura apontou D, e o apoio do texto a E é indireto.")

q("35",
  "O texto é uma entrevista com o linguista **Ataliba de Castilho**. Pede-se a **intenção** do autor na **conclusão**. Compare as últimas frases, que falam de **linguística** e **descoberta científica**, com o que se diz do **gramático**.",
  "A conclusão diz que **\"a linguística substituiu o cala-boca ao prazer da descoberta científica\"** e que só com ela **\"qualquer assunto é digno de estudo\"**. A intenção é **contrapor o trabalho do linguista às prescrições gramaticais**. Resposta **C**.",
  {"A": "A gramática não é apontada como causa de desvios.",
   "B": "O texto defende uma atitude científica, não política.",
   "D": "O medo de escrever pouco aparece como efeito, não como tema da conclusão.",
   "E": "Dizer que o dono da língua é o falante não o libera de toda norma; a conclusão trata do olhar da ciência."},
  "Quem, na conclusão, trata a fala como objeto de descoberta?",
  [c(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Gramática prescritiva e linguística")],
  "identificar a tese e a intenção em uma entrevista.",
  "o contraste entre gramático e linguista é explícito.",
  "E parece seguir da frase sobre o dono da língua.",
  "A H23 pede inferir objetivos e público pelos procedimentos argumentativos; aqui o passo decisivo é ver a comparação como argumento a favor da ciência.",
  "Comparem uma regra de gramática com o modo como a turma fala.",
  "O debate sobre norma e variação segue na escola.")

gravar()

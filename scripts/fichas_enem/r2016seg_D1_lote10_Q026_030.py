#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 1º dia: Humanas, questões 26 a 30.

Letras resolvidas às cegas: 26 C, 27 E, 28 E, 29 C, 30 C; iguais ao banco e ao Descomplica. Imagem aberta: Q28.
"""
from r2016seg_D1_hum import *  # noqa: F401,F403

lote({"26": "pode-se-admitir-que-experiencia-passada-da-somente-uma-informacao-direta-e-segura",
      "27": "fundamos-como-afirmam-alguns-cientistas-o-antropoceno-uma-nova-era-geologica-com-altissimo-poder",
      "28": "na-imagem-o-autor-procura-representar-diferentes-geracoes-de-uma-familia-associada-uma-nocao",
      "29": "o-mercado-tende-gerir-e-regulamentar-todas-atividades-humanas",
      "30": "quando-corte-chegou-ao-rio-de-janeiro-colonia-tinha-acabado-de-passar-por-uma-explosao"},
     {"lac": ("João Baptista de Lacerda e seu Brasil branco, de Lilia Schwarcz (SciELO)",
              "https://scielo.br/j/hcsm/a/wRVg8H99n65JLwhF9BMbHpF?format=pdf&lang=pt", "artigo"),
      "ouro": ("Imigração portuguesa no Brasil: corrida do ouro e população (Wikipédia)",
               "https://pt.wikipedia.org/wiki/Luso-brasileiro", "wikipedia")})

q("26",
  "Pede-se **a consequência do problema** que Hume levanta. Acompanhe o exemplo do pão: o que a experiência passada garante e o que ela não garante sobre o futuro. Depois pense no que acontece com uma lei científica, que vale para todos os casos.",
  "Hume diz que ter se alimentado com um pão não garante, de modo necessário, que outro pão parecido alimente. A experiência informa só sobre os casos observados. Como as leis científicas valem para **todos** os casos, inclusive futuros, fica **difícil fundamentá-las apenas na experiência**. É o chamado problema da indução. Resposta **C**.",
  {"A": "É o contrário: o texto nega que observações particulares se tornem universais de modo garantido.",
   "B": "Normatividade seria as teorias ditarem regras; o texto questiona justamente a força das conclusões tiradas da experiência.",
   "D": "Hume aponta um limite da experiência, mas não diz que ela deva ser jogada fora na ciência.",
   "E": "O problema é exatamente a falta de correspondência necessária entre o caso singular e a afirmação universal."},
  "Ter visto o sol nascer muitas vezes prova que nascerá amanhã?",
  [c("Filosofia", FILO, "Teoria do conhecimento", "Problema da indução em Hume"),
   c("Filosofia", FILO, "Filosofia da ciência", "Fundamento empírico das leis científicas")],
  "compreender o problema da indução e sua consequência para a ciência.",
  "o exemplo do pão é concreto e a última frase resume a tese.",
  "D exagera a conclusão e atrai quem entende a dúvida como rejeição da experiência.",
  "A H1 pede interpretar fontes documentais sobre a cultura; no banco é essa a habilidade, e aqui o passo decisivo é ler no trecho o limite do que a experiência permite concluir.",
  "Peçam regras que a turma tirou da experiência e que depois falharam.",
  "Previsões feitas a partir de dados passados, como as de programas de inteligência artificial, enfrentam um limite parecido.")

q("27",
  "Pede-se **a máxima** (frase que resume uma regra de conduta) da ética da responsabilidade de Hans Jonas. O texto de Boff fala em destruição do planeta e em cuidado com a natureza: procure a frase voltada para as consequências futuras.",
  "Boff fala de uma era com enorme poder de destruição e pede responsabilidade diante dela. A ética de Jonas pede que se pense nos **efeitos futuros** das ações, de modo que as próximas gerações continuem tendo a possibilidade de viver. Resposta **E**.",
  {"A": "A frase pede que a ação possa valer como regra para todos; não fala dos efeitos sobre o planeta nem sobre quem ainda vai nascer.",
   "B": "Fundar a norma no diálogo entre as pessoas é outra proposta ética, que não é a citada no texto.",
   "C": "Buscar a maior felicidade para a maioria é o critério da ética utilitarista.",
   "D": "Fins que justificam os meios dispensam o cuidado que o texto pede."},
  "Qual das frases fala de quem ainda vai nascer?",
  [c("Filosofia", FILO, "Ética e moral", "Ética da responsabilidade de Hans Jonas")],
  "distinguir a ética da responsabilidade de outras éticas.",
  "o tema ambiental do texto aponta para a frase sobre gerações futuras.",
  "A tem forma muito parecida com uma máxima famosa e pode atrair quem a reconhece.",
  "A H23 pede analisar a importância dos valores éticos; aqui o passo decisivo é escolher o valor que responde ao risco descrito: a responsabilidade pelo futuro.",
  "Apliquem a máxima a uma decisão local, como o destino do lixo, e discutam quem será afetado daqui a décadas.",
  "Mudanças climáticas colocam em debate a responsabilidade com as próximas gerações.",
  )

q("28",
  "Pede-se **a ideia das elites** que o quadro representa. Compare a cor da pele das três gerações, da avó ao bebê, e observe o gesto da avó, de mãos erguidas como quem agradece. A data também conta: poucos anos depois da Abolição.",
  "A avó é negra, a filha é parda e o neto, filho de um homem branco, é branco. A avó ergue as mãos como em agradecimento. O quadro ilustra a tese, defendida por intelectuais da época, de que a mistura levaria a população a **embranquecer** em poucas gerações. Essa tese era racista. Resposta **E**.",
  {"A": "Democracia racial é a ideia de convivência sem desigualdade entre raças; o quadro mostra a cor branca como um ganho, o que é hierarquia.",
   "B": "O cenário é simples, mas o centro da obra é a mudança de cor entre as gerações.",
   "C": "Nada na cena se refere ao regime republicano.",
   "D": "Não há referência ao sertão nem a atraso de sertanejos."},
  "O que muda da avó para a mãe e da mãe para o bebê?",
  [c("Sociologia", SOCC, "Relações étnico-raciais", "Teoria do branqueamento"),
   c("História", HISC, "Brasil República", "Ideias raciais na Primeira República")],
  "interpretar uma obra de arte como expressão das ideias raciais de uma época.",
  "a diferença de cor entre as três gerações é muito visível.",
  "A é um conceito conhecido sobre relações raciais e pode ser escolhido sem olhar a imagem.",
  "A H3 pede associar manifestações culturais aos seus processos históricos; aqui o passo decisivo é ligar a pintura ao pensamento racial do pós-Abolição.",
  "Conduzam a leitura da imagem em silêncio primeiro e depois discutam por que o título fala em redenção.",
  "O debate sobre racismo no Brasil retoma essa tese para explicar preconceitos que permanecem.",
  ("lac",))

q("29",
  "Pede-se **o sistema socioeconômico** cuja característica central aparece no texto. Localize quem passa a administrar as atividades humanas, segundo o autor, e o que os governos fazem em relação a ele.",
  "O texto diz que o **mercado** passa a regular tudo, até cultura, esporte e religião, e que os governos privatizam e se apoiam nele. Transformar atividades em negócios regulados pelo mercado é característica do **capitalismo**. Resposta **C**.",
  {"A": "No socialismo, o Estado ou a coletividade controla os meios de produção; o texto descreve o contrário.",
   "B": "O feudalismo se baseava na terra e em obrigações pessoais entre senhores e servos, e não no mercado.",
   "D": "O anarquismo propõe o fim do Estado e da exploração, e não o domínio do mercado.",
   "E": "O comunitarismo valoriza os laços da comunidade, que não aparecem como reguladores no texto."},
  "Quem manda, segundo o texto: o Estado, a comunidade ou o mercado?",
  [c("Geografia", EST, "Diferentes formas de organização da produção", "Lógica de mercado no capitalismo")],
  "reconhecer a lógica de mercado como marca do capitalismo.",
  "o texto repete a palavra mercado e cita privatizações.",
  "a questão exige apenas conhecer os sistemas citados.",
  "A H18 pede analisar processos de produção e circulação de riquezas; aqui o passo decisivo é ligar a expansão do mercado para novas áreas ao capitalismo.",
  "Listem atividades que eram gratuitas e passaram a ser vendidas e discutam os efeitos.",
  "Plataformas digitais transformaram atenção e dados pessoais em mercadoria.")

q("30",
  "Pede-se **a causa** do grande aumento de habitantes da Colônia. Calcule o período: pouco mais de cem anos antes de 1808, ano da chegada da Corte. Depois pense em qual atividade econômica dominou esse século.",
  "Cem anos antes de 1808 leva ao século XVIII, o século do **ouro**. A corrida do ouro atraiu muitos portugueses e exigiu mais trabalhadores escravizados, o que ampliou o **tráfico africano** e a população. Resposta **C**.",
  {"A": "O café só ganhou peso no século XIX, e a grande imigração europeia ligada a ele veio ainda depois.",
   "B": "Não havia indústria relevante na Colônia nem êxodo rural para fábricas.",
   "D": "A cana foi a grande atividade dos séculos anteriores e se apoiou sobretudo em africanos escravizados; ela não explica o salto desse período.",
   "E": "O trabalho na Colônia era majoritariamente escravo, e não assalariado."},
  "Que riqueza foi encontrada em Minas Gerais no fim do século XVII?",
  [c("História", HISC, "Brasil Colônia", "Mineração e população no século XVIII")],
  "relacionar a mineração ao crescimento da população colonial.",
  "o texto permite calcular o século.",
  "D cita uma atividade colonial muito estudada e pode atrair quem não situa o período.",
  "A H18 pede analisar processos de produção de riquezas e seus efeitos no espaço; aqui o passo decisivo é ligar a mineração ao deslocamento e ao aumento da população.",
  "Localizem no mapa as áreas de mineração e comparem com as áreas açucareiras.",
  "As cidades históricas mineiras guardam marcas desse período.",
  ("ouro",))

gravar()

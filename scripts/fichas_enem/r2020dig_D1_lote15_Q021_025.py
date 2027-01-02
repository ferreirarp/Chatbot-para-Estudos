#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Linguagens, questões 21 a 25.

Letras resolvidas às cegas: 21 A, 22 C, 23 C, 24 B, 25 E; iguais ao banco e ao Descomplica. Imagem aberta: 23.
"""
from r2020dig_D1_lc import *  # noqa: F401,F403

q("21",
  "A **reportagem** liga o aumento de casos de aids entre jovens ao preconceito de **falar sobre sexo**. Pede-se **a estratégia** usada para desconstruir esse preconceito. Veja quem o repórter cita para contestar a ideia de que falar incita os jovens.",
  "O texto traz a fala de **Georgiana Braga-Orillard, diretora do Unaids**, que chama de **\"visão hipócrita\"** a ideia de que falar sobre sexo incita os jovens. Dar a palavra a uma **autoridade na área** é a estratégia. Resposta **A**.",
  {"B": "A visão do portador como merecedor ilustra o estigma, mas não desfaz o preconceito de falar sobre sexo.",
   "C": "Os números mostram o tamanho do problema, sem responder à ideia de que a conversa incita.",
   "D": "O desconhecimento do auge da epidemia é uma explicação que o texto considera insuficiente.",
   "E": "O texto diz que o acesso não é igual para todos, e não que seja inacessível a todos."},
  "Quem, no texto, responde à ideia de que falar sobre sexo incita?",
  [c(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Argumento de autoridade")],
  "reconhecer o argumento de autoridade em uma reportagem.",
  "a citação vem com nome e cargo.",
  "C traz dados e pode parecer o argumento principal.",
  "A H24 pede reconhecer estratégias argumentativas para o convencimento; aqui o passo decisivo é ver a voz de especialista usada contra o preconceito.",
  "Encontrem em uma reportagem uma citação de especialista e digam o que ela sustenta.",
  "A educação sexual e a prevenção ao HIV seguem em debate.",
  extra="**Observação sobre os dados:** números e cargos são os do texto da prova, de 2016 e 2017, não atualizados aqui.")

q("22",
  "O poema de **Drummond** escreve **maria** com minúscula, como se fosse chuva, e cria a palavra **chuvosíssima**. Pede-se **o que esse recurso é**. Observe se essas formas são do uso comum ou inventadas para o efeito do poema.",
  "Em **\"a chuva era maria\"** e **\"maria, chuvosíssima criatura\"**, o poema transforma um nome em coisa e cria um superlativo de **chuvoso** aplicado a uma pessoa. É uma **inovação lexical que singulariza a linguagem literária**. Resposta **C**.",
  {"A": "Não há marca de região específica nessas formas.",
   "B": "Não são formas correntes da fala; são criação do poema.",
   "D": "O efeito não é de informalidade, mas de invenção.",
   "E": "Criar palavras não é exclusivo da poesia; também ocorre em outros usos da língua."},
  "Você já ouviu alguém ser chamado de chuvosíssimo?",
  [c(LP, PORT, "uso dos recursos linguísticos em relação ao contexto", "Neologismo e efeito expressivo"),
   c(LP, LIT, "associações entre concepções artísticas", "Invenção verbal em poema")],
  "reconhecer a criação lexical como recurso literário.",
  "chuvosíssima chama a atenção.",
  "E usa a palavra exclusivo, que amplia demais.",
  "A H25 pede identificar marcas linguísticas que singularizam variedades de registro; aqui o passo decisivo é perceber que a marca é do registro literário e inventivo.",
  "Criem superlativos novos e usem em um verso.",
  "Palavras novas seguem surgindo na internet e na literatura.")

q("23",
  "O texto imita um **verbete de dicionário** para **aniversário**, mas não só explica a palavra. Pede-se **qual outra função da linguagem** marca o texto, com um exemplo correto. Confira se cada **exemplo** combina com a função citada ao lado.",
  "Em **\"é a felicidade fazendo visita\"**, o sentimento vira um visitante: a linguagem cria imagem e chama atenção para o próprio modo de dizer, como no fecho sobre o **\"balão imaginário\"**. É a **função poética**. Resposta **C**.",
  {"A": "Valeu, galera é um agradecimento e não tenta fazer o leitor agir.",
   "B": "Festejar o próprio ser é uma definição em linguagem figurada, sem foco em informar dados.",
   "D": "A frase é pessoal e expressa o eu; a função emotiva aparece no texto, mas a alternativa C traz o recurso que mais se afasta do dicionário.",
   "E": "Falar em ligações no celular é contar um fato, não testar o canal de comunicação."},
  "Qual exemplo usa uma imagem no lugar de uma explicação direta?",
  [c(LP, FUN, "Funções da linguagem", "Função poética em verbete simulado")],
  "identificar a função da linguagem em um gênero subvertido.",
  "a personificação da felicidade é clara.",
  "o texto em primeira pessoa faz D parecer tão boa quanto C.",
  "A H19 pede analisar a função da linguagem predominante; aqui o passo decisivo é ver a imagem poética no lugar da definição objetiva.",
  "Escrevam um verbete afetivo para outra palavra e marquem cada função.",
  "Verbetes afetivos circulam em redes sociais e livros.",
  extra="**Observação sobre o item:** D (função emotiva, com frase em primeira pessoa) também se sustenta. O gabarito é C.")

q("24",
  "**Mário de Andrade** fala do surgimento de uma **linguagem radiofônica** e a compara à dos engenheiros, dos amantes e da mãe com o filho. Pede-se **que reflexão** isso permite. Veja o que, segundo ele, **determina** as características dessa linguagem.",
  "O texto diz que a linguagem do rádio tem características **\"determinadas por exigências ecológicas e técnicas\"**, como outras ligadas a situações e grupos. Isso faz pensar na **relação entre o meio e o contexto social da enunciação** (a situação em que se fala). Resposta **B**.",
  {"A": "Os exemplos servem para comparar linguagens, sem descrever relações sociais daquela época.",
   "C": "O texto fala de uma linguagem dentro do português, não do nascimento de línguas.",
   "D": "A menção às demais línguas diz que o fenômeno pode ocorrer nelas, sem tratar de traços comuns entre elas.",
   "E": "A linguagem do rádio é posta ao lado das outras, sem ser colocada acima."},
  "Por que o autor cita engenheiros e mães ao falar do rádio?",
  [c(LP, PORT, "uso dos recursos linguísticos em relação ao contexto", "Variação ligada ao meio e à situação")],
  "relacionar meio de comunicação e variação da linguagem.",
  "a expressão exigências técnicas aponta o meio.",
  "D repete palavras do texto.",
  "A H30 pede relacionar tecnologias de comunicação ao desenvolvimento das sociedades; aqui o passo decisivo é ver o rádio gerando uma linguagem ajustada ao meio.",
  "Comparem como se dá a mesma notícia no rádio, no texto e em vídeo curto.",
  "Novos meios continuam criando jeitos próprios de falar.")

q("25",
  "O texto lembra que o **ideal de corpo** e de saúde mudou ao longo do tempo. Pede-se **de onde vêm** essas mudanças de representação. Procure a conclusão do autor sobre o **corpo como síntese da cultura**.",
  "O autor afirma que **\"o corpo é uma síntese da cultura\"** e que o ser humano incorpora **\"valores, normas e costumes sociais\"**. As mudanças vêm da **influência da sociedade na construção dos sentidos do corpo**. Resposta **E**.",
  {"A": "O padrão de saúde muda justamente porque a sociedade muda; não há um padrão único buscado sempre.",
   "B": "Pintores são exemplo de outra época, sem ditar os padrões do cotidiano.",
   "C": "Os consertos e reparos são efeito da cobrança social, não a causa da mudança.",
   "D": "A capacidade motora não é discutida."},
  "Qual frase do texto resume a ideia do autor sobre o corpo?",
  [c(EF, CORPO, "o corpo no mundo dos símbolos", "Corpo como construção cultural")],
  "reconhecer o corpo como construção social.",
  "a conclusão está explícita.",
  "B se apoia no primeiro exemplo.",
  "A H10 pede reconhecer a necessidade de transformar hábitos corporais; aqui o passo decisivo é entender que os hábitos acompanham valores sociais.",
  "Comparem imagens de corpos valorizados em épocas diferentes.",
  "Padrões de corpo seguem mudando e sendo discutidos.")

gravar()

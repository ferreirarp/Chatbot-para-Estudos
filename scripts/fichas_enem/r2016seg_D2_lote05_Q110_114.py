#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 2º dia: Linguagens, questões 110 a 114.

Letras resolvidas às cegas: 110 D, 111 C, 112 A, 113 C, 114 E. Q111 divergiu: o gabarito oficial (PDF do Inep aberto,
DIA_2_07_AZUL_2) e o Descomplica marcam D; a ficha segue o oficial e a dúvida fica registrada na análise.
Imagem aberta: Q112.
"""
from r2016seg_D2_lc import *  # noqa: F401,F403

q("110", "da-corrida-de-submarino-festa-de-aniversario-no-trem-leitores-fazem-sugestoes-para-o-museu-das",
  "Pede-se **o que o conjunto de exemplos comprova** sobre o modo de falar do carioca. Note como os leitores apresentam cada expressão e que situações aparecem: surpresa, conversa entre amigos, pedido ao garçom, tratamento de quem se conhece pouco.",
  "Os leitores apresentam as expressões como \"invenção do carioca\" ou \"tipicamente carioca\", cada uma ligada a uma situação de uso. Isso mostra a **identificação de usos linguísticos próprios da tradição cultural carioca**. Resposta **D**.",
  {"A": "O texto não exige a norma-padrão nem trata as expressões como desobediência.",
   "B": "As expressões são mostradas como adequadas às situações em que aparecem.",
   "C": "Não há nenhuma informação sobre o grau de escolaridade de quem fala.",
   "E": "Não há comparação entre idades."},
  "Como os leitores classificam essas expressões: como erros ou como marcas de um lugar?",
  [c(LP, PORT, "uso dos recursos linguísticos em relação ao contexto", "Variação linguística regional")],
  "reconhecer a variação linguística ligada à cultura de um lugar.",
  "as expressões carioca e do carioca se repetem no texto.",
  "quem associa gíria a erro pode marcar A ou B.",
  "A H26 pede relacionar variedades linguísticas a situações de uso; aqui o passo decisivo é ligar cada expressão ao contexto e ao grupo que a usa.",
  "Montem um museu das invenções linguísticas da cidade da turma, com a situação de uso de cada expressão.",
  "Expressões regionais circulam hoje também pelas redes sociais e chegam a falantes de outros lugares.")

q("111", "plataformas-digitais-tem-ganhado-mais-espaco-entre-os-internautas-como-ferramenta-para-exercer",
  "Pede-se **o objetivo principal** do espaço PortoAlegre.cc, e não apenas um exemplo do que já foi feito nele. Veja como o texto descreve o uso das redes sociais pelos moradores e a finalidade da ideia de wikicidade.",
  "Segundo o texto, as plataformas permitem mapear problemas e propor soluções, \"utilizando-se das redes sociais para aproximar os moradores e articular projetos\". O objetivo é **divulgar as redes sociais para que mais pessoas possam interagir e resolver os problemas da cidade**. Resposta **D**.",
  {"A": "Não há contratação; no exemplo, uma participante chamou pessoas para retirar lixo da orla.",
   "B": "A Wikipédia só inspirou o nome e o conceito; o texto não diz que os grupos serão divulgados nela.",
   "C": "Chega perto, mas fala só em manutenção e preservação da cidade; o texto é mais amplo: mapear problemas, propor soluções e articular projetos.",
   "E": "O projeto aproxima moradores de uma mesma cidade, não pessoas de cidades distantes."},
  "O que as redes sociais permitem que os moradores façam juntos?",
  [c(LP, DIG, "a função social das novas tecnologias", "Plataformas colaborativas e cidadania")],
  "identificar a finalidade social de uma plataforma digital.",
  "o texto descreve o que a plataforma permite fazer.",
  "C é uma concorrente forte, porque o exemplo do texto é a retirada de lixo.",
  "A H2 pede recorrer a conhecimentos sobre sistemas de comunicação para resolver problemas sociais; aqui o passo decisivo é ver a rede social como meio de reunir moradores em torno de problemas da cidade.",
  "Peçam que a turma mapeie um problema do bairro e proponha uma ação coletiva.",
  "Ferramentas digitais continuam sendo usadas para registrar problemas urbanos e organizar voluntários.",
  extra="**Observação sobre o item:** C também se sustenta em parte, e a expressão divulgar as redes sociais, de D, não está no texto. Vale discutir com a turma que D é a mais ampla quanto a resolver problemas; o gabarito oficial é D. O INEP descartou esta questão do cálculo da nota (motivo registrado nos microdados: não permitiu a convergência do algoritmo de estimação da TRI); ela **não** foi anulada e tem gabarito oficial.")

q("112", "escultura-artista-construtivista-amilcar-de-castro-e-representativa-da-arte-contemporanea",
  "Pede-se **que procedimentos dão forma** à escultura (traço estrutural é o que organiza a construção da peça). Olhe a imagem: é uma placa de aço circular; observe o que foi feito nessa placa para ela ganhar volume e ficar de pé.",
  "A imagem mostra uma placa circular de aço com uma abertura de quatro lados e uma parte que sai do plano e serve de apoio. A forma nasce de **o corte e a dobra** da chapa. Resposta **A**.",
  {"B": "Força e visualidade são impressões que a obra pode causar, não os procedimentos que a estruturam.",
   "C": "Não há adereços: a peça é uma forma geométrica sem enfeites.",
   "D": "Nada aparece quebrado ou rompido ao acaso, e inércia não é um modo de construir a forma.",
   "E": "A obra não é decomposta em várias peças nem mostra partes articuladas, como dobradiças."},
  "Como uma chapa plana pode passar a ocupar o espaço e se sustentar?",
  [c(ARTES, ARTIS, "Artes Visuais", "Escultura contemporânea brasileira")],
  "reconhecer procedimentos de construção de uma escultura.",
  "a abertura e o apoio são visíveis na imagem.",
  "palavras abstratas como força e expressão podem parecer adequadas a uma obra de arte.",
  "A H12 pede reconhecer o trabalho da produção dos artistas; aqui o passo decisivo é perceber, na imagem, o que o artista fez com a chapa.",
  "Com um círculo de cartolina, cada aluno corta e dobra para criar uma forma que fique de pé.",
  "Esculturas de aço em praças e museus permitem observar de perto esse tipo de construção.")

q("113", "receitas-de-vida-por-um-mundo-mais-doce-pe-de-moleque",
  "Pede-se **como se relacionam os dois gêneros** misturados no texto (hibridismo é essa mistura). Veja qual é a forma do texto, o que aparece no fim, com o endereço do site, e com que intenção ele foi publicado numa revista.",
  "O texto tem ingredientes e modo de preparo, como uma **receita**, mas termina com \"Onde tem doce, tem Naturale\" e o endereço da marca. A **propaganda assume a forma de receita para divulgar um produto alimentício**, o açúcar. Resposta **C**.",
  {"A": "A finalidade não é instruir o leitor, e sim divulgar a marca.",
   "B": "As cenas de família servem para atrair o leitor; o que se divulga é o produto, não exemplos de vida.",
   "D": "O formato de receita torna o anúncio mais atraente; nada indica perda de persuasão.",
   "E": "Os ingredientes incluem filhos, sobrinhos e cachorro: não é um pedido para fazer o doce de verdade."},
  "Quem ganha se o leitor se lembrar de Naturale ao terminar de ler?",
  [c(LP, ARG, "função sociocomunicativa do gênero", "Hibridismo entre receita e propaganda")],
  "reconhecer a finalidade de um texto que mistura gêneros.",
  "o slogan e o site mostram que se trata de propaganda.",
  "o formato de receita pode levar a A ou E.",
  "A H24 pede reconhecer estratégias para convencer o público; aqui o passo decisivo é ver a receita como recurso de sedução usado pelo anúncio.",
  "Peçam que a turma crie um anúncio no formato de outro gênero, como bula ou bilhete.",
  "A publicidade segue usando formatos conhecidos do público para chamar atenção.")

q("114", "poema-tirado-de-uma-noticia-de-jornal-joao-gostoso-era-carregador-de-feira-livre-e-morava-no-morro",
  "Pede-se **de que maneira o poema reaproveita** a função referencial (a que informa sobre fatos), dando-lhe novo sentido (ressignificação). O título anuncia uma notícia: procure nos versos o que uma notícia costuma informar.",
  "O poema traz **quem** (João Gostoso, carregador de feira livre), **onde** (morro da Babilônia, bar, lagoa Rodrigo de Freitas), **quando** (\"Uma noite\") e **o quê** (atirou-se na lagoa e morreu afogado). São os elementos da notícia, reorganizados em versos. Resposta **E**.",
  {"A": "O título anuncia a origem, mas sozinho não mostra como os elementos informativos são retrabalhados no texto.",
   "B": "Há versos curtíssimos (\"Bebeu\", \"Cantou\", \"Dançou\"), mas eles criam ritmo de poema; também há versos longos.",
   "C": "Os nomes de lugares situam a cena, mas um poema não garante que ela seja verdadeira.",
   "D": "A sequência de ações é só uma parte (o quê); a notícia também informa quem, onde e quando."},
  "Que perguntas uma notícia responde? Procure cada resposta no poema.",
  [c(LP, FUN, "Funções da linguagem", "Função referencial em texto poético"),
   c(LP, LIT, "representação literária", "Poema construído a partir de notícia")],
  "analisar a função da linguagem em um poema com forma de notícia.",
  "o título já relaciona o poema ao jornal.",
  "A, B e D apontam traços reais do texto, mas parciais.",
  "A H19 pede analisar a função da linguagem; aqui o passo decisivo é reconhecer no poema os elementos informativos da notícia.",
  "Peçam que a turma transforme uma notícia curta em poema e compare o que mudou.",
  "A distância entre o tom seco da notícia e a vida de quem aparece nela segue sendo discutida.")

gravar()

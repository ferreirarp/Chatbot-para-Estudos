#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 1º dia: Humanas, questões 11 a 15.

Letras resolvidas às cegas: 11 B, 12 D, 13 D, 14 E, 15 B; iguais ao banco e ao Descomplica. Imagem aberta: Q14.
"""
from r2016seg_D1_hum import *  # noqa: F401,F403

lote({"11": "favela-e-vista-como-um-lugar-sem-ordem-capaz-de-ameacar-os-que-nela-nao-se-incluem",
      "12": "historia-nao-corresponde-exatamente-ao-que-foi-realmente-conservado-na-memoria-popular",
      "13": "enquanto-conferencia-oficial-no-riocentro-na-barra-e-restrita-participantes-credenciados",
      "14": "projecao-cartografica-mapa-configura-se-como-hegemonica-desde-sua-elaboracao-no-seculo-xvi",
      "15": "acoes-de-educacao-patrimonial-sao-realizadas-em-diferentes-contextos-e-localidades"},
     {"merc": ("Projeções cartográficas para o ENEM (Blog do Professor Ferretto)",
               "https://blog.professorferretto.com.br/atualidades/projecoes-cartograficas-enem", "artigo")})

q("11",
  "Pede-se a **consequência do estigma**, isto é, da marca negativa colada a quem mora na favela. Repare em onde o texto diz que essa marca aparece: no trabalho de quem acusa ou defende réus. Pense no que isso muda para essas pessoas.",
  "O texto diz que a ideia de que a favela é perigosa entra nos discursos de quem defende e acusa no tribunal. Assim, o morador é julgado também pela imagem que se faz do lugar onde vive, e não só pelo que fez. Tratar alguém de modo desigual diante da Justiça **enfraquece os seus direitos civis**, que incluem a igualdade perante a lei. Resposta **B**.",
  {"A": "O estigma pesa contra o morador da favela; o texto não diz que crimes deixem de ser punidos.",
   "C": "Representação política é quem fala pelos cidadãos no governo e no parlamento; o texto usa \"representações\" no sentido de imagens sobre a favela, dentro do campo do direito.",
   "D": "O texto fala de como o morador é visto e julgado, e não de quantos crimes acontecem.",
   "E": "Medidas socioeducativas são aplicadas a adolescentes; o texto não trata delas."},
  "Se o lugar onde a pessoa mora pesa no julgamento, que garantia dela é atingida?",
  [c("Sociologia", SOCC, "Desigualdade e estratificação social", "Estigma sobre moradores de favelas"),
   c("Sociologia", SOCC, "Poder, Estado e cidadania", "Direitos civis")],
  "relacionar um estigma social à desigualdade no acesso a direitos.",
  "o texto diz com clareza que a imagem da favela marca a identidade dos moradores e entra nos tribunais.",
  "\"representações\" pode levar a C por quem lê a palavra no sentido político.",
  "A H15 pede avaliar criticamente conflitos sociais; aqui o passo decisivo é perceber que o preconceito contra a favela afeta a igualdade perante a lei.",
  "Peçam que a turma diferencie direitos civis, políticos e sociais e diga qual deles o texto mostra ameaçado.",
  "O tratamento desigual de moradores de periferias pela polícia e pela Justiça continua em debate.")

q("12",
  "Pede-se **o que o historiador deve fazer**, já que não consegue ser neutro. O próprio enunciado entrega essa condição como ponto de partida. Procure no texto a ideia de que o passado registrado passou por uma seleção.",
  "O texto explica que a história que chega até nós foi **selecionada, escrita e popularizada** por alguém, e que o historiador participa disso, querendo ou não. Se não dá para evitar escolhas, o honesto é **mostrar quais foram**, para que o leitor possa avaliá-las. Resposta **D**.",
  {"A": "Criticar ideias dominantes é uma posição possível, mas também é uma escolha; o texto não diz que essa seja a tarefa do historiador.",
   "B": "O texto não fala em atender interesses da sociedade; fala do papel do historiador na construção das imagens do passado.",
   "C": "Defender minorias é um objetivo que um historiador pode ter, mas o texto diz \"sejam quais forem seus objetivos\", sem indicar um deles.",
   "E": "Nada no texto trata de financiamento de pesquisas."},
  "Se toda pesquisa seleciona, o que o leitor precisa saber para avaliá-la?",
  [c("História", HISC, "Historiografia e fontes históricas", "Neutralidade e escolhas do historiador")],
  "reconhecer que a história é construída a partir de escolhas.",
  "o enunciado já afirma que a neutralidade é inalcançável.",
  "A e C soam como atitudes elogiáveis e podem atrair, embora o texto não as indique.",
  "A H2 pede analisar a produção da memória; aqui o passo decisivo é entender que o historiador também seleciona e por isso deve deixar as escolhas à vista.",
  "Deem o mesmo acontecimento escolar a dois grupos para contar e comparem o que cada um escolheu incluir.",
  "Disputas sobre o que entra nos livros, museus e monumentos mostram que a memória pública é escolhida.")

q("13",
  "Pede-se o que a **união entre duas agendas**, a ambientalista e a antiglobalização, revela. Compare no texto o formato da conferência oficial com o do evento paralelo: quem entra em cada um e quais temas são discutidos.",
  "A Cúpula dos Povos é aberta ao público, reúne grupos muito diferentes e discute juntos problemas ambientais, econômicos, sociais, políticos e de minorias, com participantes de outros países. Isso é um **espaço de debates transversais** (que atravessam vários temas) e **globais**. Resposta **D**.",
  {"A": "O evento critica os rumos da economia e se liga ao Occupy Wall Street; o texto não fala em tornar o capitalismo financeiro mais humano.",
   "B": "A mobilização reúne muitos grupos e causas, e não apenas trabalhadores organizados num movimento operário.",
   "C": "A Cúpula nasce como contraponto à conferência oficial, e não para buscar consenso com autoridades locais.",
   "E": "O texto não menciona partidos; os painéis são geridos pelos próprios participantes."},
  "Quantos tipos de problema o evento se propõe a discutir, e quem pode participar?",
  [c("Sociologia", SOCC, "Movimentos sociais", "Fóruns paralelos e antiglobalização"),
   c("Geografia", AMB, "As questões ambientais contemporâneas", "Cúpula dos Povos e Rio+20")],
  "caracterizar uma forma de organização política que liga temas e países.",
  "o texto lista os temas e diz que o evento é aberto.",
  "A pode atrair quem entende antiglobalização como reforma do capitalismo.",
  "A H9 pede comparar organizações em escala local e mundial; aqui o passo decisivo é contrastar a conferência oficial, restrita, com um fórum aberto de alcance mundial.",
  "Montem um quadro comparando os dois encontros: local, acesso, organização e temas.",
  "Conferências sobre clima costumam ter, ao lado das negociações oficiais, encontros organizados pela sociedade civil.")

q("14",
  "Pede-se **a novidade** trazida pela projeção do mapa, feita no século XVI, época das grandes navegações. Observe a grade: como são os paralelos (linhas horizontais) e os meridianos (verticais), e que tamanho ganham as terras perto dos polos.",
  "O mapa é a projeção de **Mercator** (1569). Nela, paralelos e meridianos são retas que se cruzam sempre em **ângulo reto**, ou seja, em ângulos constantes. Com isso os ângulos são preservados e uma rota de rumo fixo vira uma linha reta, o que foi muito útil para navegar. O preço é exagerar as áreas perto dos polos. Resposta **E**.",
  {"A": "É o contrário: as terras do norte aparecem ampliadas, como se vê no tamanho da Groenlândia no mapa.",
   "B": "A projeção conserva os ângulos, mas não a proporção das áreas: quanto mais longe do Equador, maior a ampliação.",
   "C": "A contribuição pedida é a inovação; Mercator trouxe um modo matemático de projetar a Terra que permite traçar rumos como retas.",
   "D": "As áreas mais ampliadas são as de altas latitudes; o desenho não foi feito para destacar os continentes recém-descobertos."},
  "Em que ângulo as linhas horizontais cruzam as verticais em todo o mapa?",
  [c("Geografia", REP, "Projeções cartográficas", "Projeção de Mercator")],
  "reconhecer as propriedades da projeção de Mercator.",
  "a figura mostra a grade de linhas retas e o exagero das terras polares.",
  "B atrai quem supõe que um mapa muito usado mantém os tamanhos reais.",
  "A H6 pede interpretar representações cartográficas; aqui o passo decisivo é ler na grade do mapa a propriedade de conservar ângulos.",
  "Comparem no mapa a Groenlândia e a América do Sul e depois confiram as áreas reais num atlas.",
  "Mapas digitais usam uma variação dessa projeção, e há debate sobre trocá-la em mapas-múndi escolares por projeções de áreas equivalentes.",
  ("merc",))

q("15",
  "Pede-se **o que as ações educativas promovem** para que o patrimônio cultural seja valorizado. A pista está nos efeitos citados no texto sobre as comunidades, em especial o que acontece com a autoestima delas.",
  "O texto diz que a educação patrimonial traz à tona a **autoestima das comunidades** e ajuda a reconhecer e proteger o seu patrimônio. Isso fortalece o modo como os grupos se veem e se representam, ou seja, as **representações sociais que formam identidades coletivas**. Resposta **B**.",
  {"A": "O texto fala em reconhecer e salvaguardar o patrimônio, e não em fazer o artesanato herdado evoluir.",
   "C": "Não há referência a mobilização política nem a criação de tradições urbanas.",
   "D": "Hierarquizar seria ordenar festas em mais e menos importantes; o texto não faz isso.",
   "E": "A educação citada é sobre o patrimônio, e não uma formação dos jovens para o trabalho."},
  "O que uma comunidade ganha quando reconhece o próprio patrimônio?",
  [c("História", DIV, "Cultura Material e imaterial", "Educação patrimonial e identidade")],
  "relacionar a valorização do patrimônio à identidade de um grupo.",
  "o texto cita autoestima e reconhecimento, ligados à identidade.",
  "a linguagem das alternativas é abstrata.",
  "A H5 pede identificar manifestações do patrimônio cultural; aqui o passo decisivo é ligar o reconhecimento desses bens à identidade de quem os mantém.",
  "Peçam que cada aluno indique um lugar, festa ou saber da comunidade que considera patrimônio e explique por quê.",
  "Inventários e registros de bens culturais imateriais costumam envolver as próprias comunidades.")

gravar()

#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 1º dia: Humanas, questões 16 a 20.

Letras resolvidas às cegas: 16 B, 17 B, 18 B, 19 A, 20 B; iguais ao banco e ao Descomplica.
"""
from r2016seg_D1_hum import *  # noqa: F401,F403

lote({"16": "o-numero-de-votantes-potenciais-em-1872-era-de-1-097-698-o-que-correspondia-108-da-populacao",
      "17": "justica-e-conformidade-ao-contrato-consistem-em-algo-com-que-maioria-dos-homens",
      "18": "muito-usual-no-estado-novo-de-vargas-composicao-de-ary-barroso-e-um-exemplo-tipico-de",
      "19": "geografia-mundial-da-inovacao-sofreu-uma-reviravolta-que-mobiliza-fatores-humanos-financeiros",
      "20": "demanda-da-comunidade-afro-brasileira-por-reconhecimento-valorizacao-e-afirmacao-de-direitos"},
     {"analf": ("A luta dos analfabetos para garantir o direito ao voto na República (TSE)",
                "https://tse.jus.br/comunicacao/noticias/2013/Abril/serie-inclusao-a-luta-dos-analfabetos-para-garantir-seu-direito-ao-voto-na-republica", "artigo"),
      "titulo": ("Evolução do título de eleitor (TSE)",
                 "https://tse.jus.br/comunicacao/noticias/2017/Janeiro/evolucao-do-titulo-de-eleitor-mostra-o-desenvolvimento-da-democracia-brasileira", "artigo"),
      "ary": ("Artigo sobre Ary Barroso e o samba-exaltação (ARJ, periódicos UFRN)",
              "https://periodicos.ufrn.br/artresearchjournal/article/download/36188/19583/135714", "artigo")})

q("16",
  "Pede-se **por que o número de eleitores despencou** entre 1872 e 1886. O texto indica o marco: uma lei aprovada cinco anos antes de 1886. Pense em qual exigência para votar deixaria a maior parte da população de fora.",
  "Entre as duas datas veio a **Lei Saraiva**, de 1881, que passou a **impedir o voto dos analfabetos**. Como a grande maioria da população não sabia ler, o número de quem podia se alistar caiu muito. Resposta **B**.",
  {"A": "A Justiça Eleitoral só foi criada em 1932, muito depois do período do texto.",
   "C": "O texto trata de regras para se qualificar como eleitor; nada indica uma queda da renda nacional capaz de explicar a mudança.",
   "D": "As mulheres já não votavam em 1872; isso não mudou entre as duas datas e o voto feminino só veio em 1932.",
   "E": "O voto de cabresto é o voto controlado por um chefe local; combatê-lo não reduziria o eleitorado dessa forma, e ele continuou a existir."},
  "O que a maior parte dos brasileiros não sabia fazer no século XIX?",
  [c("História", HISC, "Brasil Império", "Lei Saraiva e exclusão eleitoral"),
   c("História", FOR, "Grupos sociais em conflito no Brasil imperial", "Cidadania no Império")],
  "relacionar uma regra eleitoral ao tamanho do eleitorado.",
  "o texto dá a data e o nome da lei.",
  "D é um fato verdadeiro sobre o período, mas não explica a mudança.",
  "A H24 pede relacionar cidadania e democracia; aqui o passo decisivo é perceber que a exigência de saber ler restringiu quem era reconhecido como cidadão eleitor.",
  "Calculem quantos eleitores haveria em 1886 se a proporção de 1872 fosse mantida e discutam a diferença.",
  "O voto dos analfabetos voltou em 1985, de forma facultativa.",
  ("analf", "titulo"))

q("17",
  "Pede-se **por que a justiça é necessária** até nos grupos mais precários, segundo Locke. O exemplo dado é o de ladrões que, mesmo fora das leis, respeitam acordos entre si. Pergunte-se o que aconteceria ao grupo sem isso.",
  "Locke observa que até ladrões mantêm, entre si, a palavra dada e regras de justiça. Sem um mínimo de confiança, o próprio grupo se desfaz. A noção de justiça, portanto, **ajuda a manter a ordem e o equilíbrio** da convivência. Resposta **B**.",
  {"A": "O texto não usa a justiça para separar quem sabe ou não viver em grupo; ele diz que ela aparece até entre os piores.",
   "C": "O trecho não fala das regras que fundam a sociedade; mostra o papel da justiça em grupos já reunidos.",
   "D": "O foco não é decidir o certo e o errado em disputas, e sim o que permite que o grupo continue junto.",
   "E": "Nada no trecho fala em vontade da maioria como fonte da justiça."},
  "Um bando em que ninguém cumpre o combinado consegue continuar existindo?",
  [c("Filosofia", FILO, "Filosofia política", "Justiça e convivência em Locke")],
  "interpretar a ideia de justiça em um texto filosófico.",
  "o exemplo dos ladrões torna o argumento concreto.",
  "C e D descrevem funções da justiça que soam corretas, mas não são o ponto do trecho.",
  "A H12 pede analisar o papel da justiça na organização das sociedades; aqui o passo decisivo é ver a justiça como condição para o grupo se manter.",
  "Peçam que a turma crie um jogo sem nenhuma regra respeitada e relate o que acontece.",
  "Regras de convivência aparecem em grupos informais, de torcidas a comunidades na internet.")

q("18",
  "Pede-se **o tipo de composição** que a canção exemplifica. Observe o tom da letra: como o Brasil é apresentado, se com crítica ou com elogio, e que elementos são escolhidos para falar do país.",
  "A letra canta o Brasil com orgulho e só com qualidades: o samba, a ginga, as paisagens, as tradições. Esse gênero que engrandece o país é o **samba-exaltação**, muito usado no clima nacionalista do **Estado Novo** (1937-1945). Resposta **B**.",
  {"A": "A sátira critica ridicularizando; a letra só elogia.",
   "C": "A canção não convoca a uma revolução nem propõe mudar a ordem.",
   "D": "Não há candidato, partido nem pedido de voto, e no Estado Novo não havia eleições presidenciais.",
   "E": "Não há queixa nem protesto contra nada."},
  "A letra critica o Brasil ou o engrandece?",
  [c("História", HISC, "Era Vargas", "Estado Novo e samba-exaltação")],
  "reconhecer uma manifestação cultural ligada a um contexto político.",
  "o próprio enunciado situa a canção no Estado Novo e a letra é só elogio.",
  "E pode atrair quem associa música popular do período a protesto.",
  "A H5 pede identificar manifestações do patrimônio cultural; aqui o passo decisivo é reconhecer o tom de exaltação da letra e ligá-lo ao nacionalismo da época.",
  "Comparem um trecho desta letra com uma canção de crítica social e marquem os adjetivos de cada uma.",
  "Canções que celebram o país voltam a ser usadas em eventos esportivos e campanhas.",
  ("ary",))

q("19",
  "Pede-se **qual é o novo fator** para comparar o papel produtivo dos países. O texto usa três tipos de esforço da China e termina com uma troca de expressões em inglês, de \"produzido na China\" para \"projetado na China\".",
  "Pesquisadores, orçamento de pesquisa e patentes mostram a China investindo em **ciência e tecnologia** para criar, e não apenas fabricar. Esse uso do conhecimento na produção **aumenta a capacidade de inventar**. Resposta **A**.",
  {"B": "Indústria de base produz aço, cimento e outros insumos; o texto fala de pesquisa e patentes.",
   "C": "Mão de obra barata é o modelo de que a China quer se afastar ao passar do \"produzido\" para o \"projetado\".",
   "D": "O texto não trata de pesquisas no setor financeiro nem de livre concorrência; o \"esforço financeiro\" é o orçamento de pesquisa.",
   "E": "Não se fala de empresas espalhando produção pelo mundo nem de lucros."},
  "O que pesquisadores e patentes têm em comum?",
  [c("Geografia", EST, "A globalização e as novas tecnologias", "Inovação e divisão internacional do trabalho")],
  "reconhecer a ciência e a tecnologia como fator de posição dos países na economia.",
  "o texto organiza os dados em três esforços ligados à pesquisa.",
  "C atrai quem ainda associa a China apenas a produtos baratos.",
  "A H27 pede analisar interações entre sociedade e meio em perspectiva histórica e geográfica; no banco é essa a habilidade, e na questão o passo decisivo é perceber a mudança do papel produtivo da China pelo investimento em inovação.",
  "Peçam que a turma procure em um aparelho onde ele foi projetado e onde foi montado.",
  "A disputa tecnológica entre China e Estados Unidos aparece com frequência no noticiário.")

q("20",
  "Pede-se **o que levou à mudança na lei**. O próprio trecho começa falando de uma demanda (um pedido insistente) por reconhecimento e direitos. Identifique quem fez essa demanda e o que isso indica sobre a origem da lei.",
  "O texto diz que a **comunidade afro-brasileira** demandava reconhecimento, valorização e direitos, e que a Lei 10.639/2003 passou a apoiar essa demanda. A obrigatoriedade do ensino de história afro-brasileira e africana é fruto da **mobilização do movimento negro**. Resposta **B**.",
  {"A": "O texto não fala de renda, e mais renda não levaria por si a mudar o currículo.",
   "C": "A mudança é no que se ensina, e não em prédios ou equipamentos.",
   "D": "Incluir um conteúdo obrigatório pode ser um efeito da lei, mas a pergunta é de qual processo ela resulta.",
   "E": "A Lei 9.394/1996 é a de diretrizes e bases de toda a educação nacional, não só da básica; a mudança descrita é o ensino de história afro-brasileira, e o texto não fala de politização de universidades."},
  "Quem pedia o reconhecimento de que o texto fala?",
  [c("Sociologia", SOCC, "Relações étnico-raciais", "Movimento negro e Lei 10.639/2003"),
   c("História", DIV, "História cultural dos povos africanos", "Ensino de história e cultura afro-brasileira")],
  "reconhecer uma política de inclusão como resultado de luta social.",
  "a primeira frase do texto nomeia a demanda da comunidade afro-brasileira.",
  "D descreve parte do conteúdo da lei e pode ser confundida com a sua causa.",
  "A H25 pede identificar estratégias de inclusão social; aqui o passo decisivo é ligar a lei à mobilização de quem cobrava reconhecimento.",
  "Perguntem o que a turma já estudou de história africana e afro-brasileira e o que gostaria de conhecer.",
  "A aplicação da lei nas escolas continua sendo acompanhada e discutida.")

gravar()

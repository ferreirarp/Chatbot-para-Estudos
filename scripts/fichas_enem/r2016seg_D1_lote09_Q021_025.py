#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 1º dia: Humanas, questões 21 a 25.

Letras resolvidas às cegas: 21 E, 22 D, 23 D, 24 D, 25 E; iguais ao banco e ao Descomplica. Imagens abertas: Q21 e Q24.
"""
from r2016seg_D1_hum import *  # noqa: F401,F403

lote({"21": "com-seu-manto-real-em-verde-e-amarelo-cores-da-casa-dos-habsburgo-e-braganca",
      "22": "em-virtude-da-importancia-dos-grandes-volumes-de-materias-primas-na-industria-quimica",
      "23": "justica-de-sao-paulo-decidiu-multar-os-supermercados-que-nao-fornecerem-embalagens-de-papel",
      "24": "nos-estados-unidos-durante-o-seculo-xix-tal-como-representada-no-mapa-relacao-entre-territorio",
      "25": "com-base-nos-textos-relacao-entre-trabalho-e-modo-de-producao-capitalista-e"},
     {"remo": ("Indian Removal Act, Lei de Remoção Indígena de 1830 (Wikipédia)",
               "https://pt.wikipedia.org/wiki/Indian_Removal_Act", "wikipedia")})

q("21",
  "Pede-se **para que a Monarquia usava** alegorias (figuras que representam uma ideia). Observe quem coroa o imperador na gravura e que elementos o texto acrescenta ao traje e ao cenário. Pense na imagem que o governante queria transmitir de si.",
  "Um indígena coroa D. Pedro II, cercado de café, tabaco, palmeiras e penas de tucano. A Monarquia vestia o imperador com símbolos do Brasil para que ele parecesse **nacional e tropical**, deixando em segundo plano que a dinastia vinha de Portugal, o antigo colonizador. Resposta **E**.",
  {"A": "Nada na imagem ou no texto defende um poder sem limites; o assunto é a identidade nacional do monarca.",
   "B": "A figura que aparece é o indígena, usado como alegoria; não há valorização da mestiçagem nem referência africana.",
   "C": "A gravura não trata de voto nem de participação política.",
   "D": "O patriotismo está presente, mas um sentimento contra os portugueses não faria sentido: o imperador era da casa de Bragança."},
  "Por que um imperador de família europeia seria mostrado cercado de elementos tropicais?",
  [c("História", HISC, "Brasil Império", "Símbolos do Segundo Reinado")],
  "analisar a construção de símbolos nacionais pela Monarquia.",
  "imagem e texto insistem nos mesmos elementos tropicais.",
  "D tem uma metade aceitável (patriotismo), mas a outra (antilusitano) a invalida.",
  "A H4 pede comparar pontos de vista de diferentes fontes sobre um aspecto da cultura; aqui o passo decisivo é cruzar a gravura com o texto para ver a imagem tropical que se construía do imperador.",
  "Comparem este retrato com um retrato europeu de um rei e listem o que muda nos símbolos.",
  "Governantes continuam escolhendo roupas, cenários e cores para se associar à ideia de nação.")

q("22",
  "Pede-se **o efeito** da relação entre as indústrias químicas e as matérias-primas. Use a proporção citada no texto, de toneladas de ingredientes para uma tonelada de produto, e veja o que o autor diz sobre os lugares das fábricas.",
  "Como eram precisas de dez a doze toneladas de ingredientes para cada tonelada de soda, sairia caro levar tudo para longe. As fábricas se instalaram onde o material chegava com facilidade, e o texto cita apenas três centros: houve **concentração da produção em certas regiões**. Resposta **D**.",
  {"A": "O texto não fala de impostos.",
   "B": "A localização descrita se explica pelo volume das matérias-primas, e não pela formação dos trabalhadores.",
   "C": "O critério citado é a proximidade dos ingredientes, e não a dos compradores.",
   "E": "Comunicação não aparece no texto; o problema era o peso e o volume do que precisava ser transportado."},
  "Se um produto exige dez vezes o seu peso em ingredientes, onde convém fabricá-lo?",
  [c("Geografia", EST, "Revolução Industrial", "Localização industrial e matérias-primas")],
  "explicar a localização industrial pelo custo de transportar matérias-primas.",
  "o texto dá a proporção e nomeia os três centros.",
  "C é um fator de localização real em outros casos, mas não o descrito aqui.",
  "A H17 pede analisar fatores ligados à territorialização da produção; aqui o passo decisivo é ligar o peso das matérias-primas à escolha de poucas regiões.",
  "Peçam exemplos de indústrias atuais que se instalam perto da matéria-prima, como as de cimento ou de açúcar.",
  "Custo de transporte continua pesando na escolha do local de fábricas e centros de distribuição.")

q("23",
  "Pede-se **a ideia que fundamenta** a decisão judicial. Preste atenção no que os supermercados são obrigados a fornecer: a característica das embalagens indica o problema que a norma tenta reduzir.",
  "A decisão exige embalagens de **papel ou material biodegradável**, que se decompõe na natureza. O objetivo é reduzir o impacto do lixo plástico, ou seja, promover a **sustentabilidade ambiental**. Resposta **D**.",
  {"A": "A norma trata do material das embalagens, e não de honestidade nas vendas.",
   "B": "Impor uma obrigação a todos os supermercados não é uma regra sobre concorrência.",
   "C": "Liberdade de expressão não tem relação com sacolas.",
   "E": "Ao exigir embalagens gratuitas e em quantidade suficiente, a decisão protege o consumidor em vez de enfraquecer seus direitos."},
  "O que significa \"biodegradável\"?",
  [c("Geografia", AMB, "Origem e evolução do conceito de sustentabilidade", "Embalagens e resíduos")],
  "reconhecer o princípio ambiental por trás de uma norma.",
  "a expressão \"material biodegradável\" aponta o assunto.",
  "A e E podem atrair quem lê a notícia só como um conflito de consumo.",
  "A H29 pede reconhecer a função dos recursos naturais e as mudanças provocadas pela ação humana; aqui o passo decisivo é ligar a exigência de material biodegradável à redução do impacto no ambiente.",
  "Levantem quantas sacolas uma família usa por semana e discutam alternativas.",
  "Regras sobre sacolas plásticas variam entre cidades e estados e continuam em debate.")

q("24",
  "Pede-se **a política** que mudou a relação entre território e nação. Leia no mapa as datas e os modos de incorporação (compra, tratado, anexação, cessão) e observe em que direção o país foi crescendo a partir das Treze Colônias.",
  "O mapa mostra o país saindo da faixa do Atlântico e chegando ao Pacífico ao longo do século XIX, por compra, anexação e cessão de terras. Esse avanço levou população para o oeste e **redesenhou as fronteiras até formar um país continental**. Resposta **D**.",
  {"A": "Os indígenas foram de fato removidos para oeste (por exemplo, pela lei de remoção de 1830), mas isso os expulsou de suas terras; não foi uma política de proteção da cultura de ninguém representada no mapa.",
   "B": "O mapa não trata de escravidão nem de doação de terras a escravizados.",
   "C": "Não há acordos de ajuda econômica: o mapa mostra, inclusive, terras cedidas pelo México.",
   "E": "O mapa não indica fábricas nem uso de mão de obra."},
  "Para que lado o território cresceu e até onde chegou?",
  [c("História", HISC, "Idade Moderna", "Expansão para o oeste nos Estados Unidos"),
   c("Geografia", REP, "Projeções cartográficas", "Leitura de mapa histórico")],
  "interpretar um mapa sobre a expansão territorial dos Estados Unidos.",
  "o mapa traz as datas e as legendas de cada aquisição.",
  "A mistura um fato conhecido, a remoção indígena, com uma justificativa falsa.",
  "A H8 pede analisar a ação dos Estados nos fluxos populacionais; aqui o passo decisivo é ligar a incorporação de terras ao deslocamento de população para o oeste.",
  "Ordenem as aquisições do mapa pela data e pintem a sequência.",
  "A formação das fronteiras dos Estados Unidos ajuda a entender debates atuais com o México sobre a região.",
  ("remo",))

q("25",
  "Pede-se **a relação entre trabalho e capitalismo** apontada pelos dois textos juntos. Na canção, compare o que o trabalhador fez com o que ele pode usufruir. No texto de Marx, observe o que acontece com o trabalhador quando a riqueza cresce.",
  "Na canção, o operário ajuda a levantar o prédio e depois é tratado como suspeito só por olhá-lo. Marx diz que o trabalhador fica mais pobre quanto mais riqueza produz. Nos dois casos, **a riqueza aumenta junto com a exploração** de quem a produz. Resposta **E**.",
  {"A": "Os textos não falam de trabalho especializado nem de procura por novos empregos.",
   "B": "O que se discute é quem fica com a riqueza, e não a proporção entre número de trabalhadores e produção.",
   "C": "É o contrário de uma distribuição igualitária: quem produz fica sem acesso ao que fez.",
   "D": "Marx trata da luta de classes em sua obra, mas nenhum dos trechos fala dela como resultado, nem de economia solidária."},
  "Quem construiu o prédio pode usá-lo?",
  [c("Sociologia", SOCC, "Trabalho e sociedade", "Alienação do trabalho em Marx")],
  "relacionar uma canção a uma análise sociológica do trabalho.",
  "os dois textos apresentam a mesma situação, um em forma de história e outro de conceito.",
  "D usa uma expressão ligada a Marx e pode atrair sem apoio nos trechos.",
  "A H20 pede selecionar argumentos sobre as modificações no mundo do trabalho; no banco é essa a habilidade, e aqui o passo decisivo é usar os dois textos como argumento de que produzir mais não melhora a vida de quem produz.",
  "Peçam que a turma aponte, na canção, o verso que melhor ilustra a frase de Marx e explique.",
  "A distância entre o que se produz e o que se pode comprar segue presente em debates sobre salário.")

gravar()

#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 1º dia: Humanas, questões 41 a 45.

Letras resolvidas às cegas: 41 E, 42 B, 43 D, 44 D, 45 A; iguais ao banco e ao Descomplica. Imagens abertas: Q41 e Q44.
Para a revisão: Q41, o mapa sozinho não prova a causa (baixo investimento); a letra E sai por eliminação.
"""
from r2016seg_D1_hum import *  # noqa: F401,F403

lote({"41": "relacionando-informacoes-mapa-com-o-processo-de-ocupacao-brasileiro",
      "42": "simples-saborosa-e-acima-de-tudo-exotica-se-culinaria-brasileira-tem-o-tempero",
      "43": "durante-tres-ultimas-decadas-algumas-regioes-centro-sul-brasil-mudaram-ponto-de-vista",
      "44": "segundo-charge-os-ultimos-anos-da-monarquia-foram-marcados-por",
      "45": "quando-surgiram-primeiras-noticias-sobre-presenca-de-seres-estranhos-chegados-em-barcos"})

q("41",
  "Pede-se **a que se ligam** as áreas com mais domicílios precários (moradias sem condições adequadas). Use a legenda para achar os estados com maiores percentuais e depois pergunte o que falta, historicamente, nessas áreas para melhorar a moradia.",
  "Os maiores percentuais estão no Maranhão e em grande parte do Norte. Moradia precária se relaciona à falta de ação do poder público nas cidades e povoados: **baixos investimentos em equipamentos urbanos** (obras e serviços para a população). Resposta **E**.",
  {"A": "A marcha para o oeste ligou-se sobretudo ao Centro-Oeste, que no mapa tem percentuais menores que os do Norte e do Maranhão.",
   "B": "O mapa não dá nenhuma informação sobre disputas entre políticos locais.",
   "C": "O Maranhão, com o maior índice, é área de ocupação antiga, desde o período colonial; ocupação imigratória tardia não explica o padrão.",
   "D": "Áreas como a Amazônia e o Maranhão têm muitos recursos e atividades produtivas; a precariedade não vem de falta de potencial."},
  "Quem é responsável por levar obras e serviços a um lugar?",
  [c("Geografia", EST, "A industrialização brasileira, a urbanização", "Déficit habitacional e desigualdade regional"),
   c("Geografia", REP, "Projeções cartográficas", "Leitura de mapa temático")],
  "relacionar um indicador de moradia à desigualdade regional.",
  "a legenda permite localizar de imediato os maiores valores.",
  "o mapa mostra onde está o problema, mas não a causa, que precisa vir do conhecimento e da eliminação; C e A podem parecer ligadas à ocupação.",
  "A H8 pede analisar a ação dos Estados no enfrentamento de problemas econômico-sociais; aqui o passo decisivo é ligar a precariedade à falta de investimento público.",
  "Comparem o mapa com um mapa de saneamento básico e vejam se os padrões se parecem.",
  "O déficit de moradia e de saneamento segue desigual entre as regiões brasileiras.")

q("42",
  "Pede-se **o processo** pelo qual se formou a identidade da cozinha brasileira. Procure no texto o que, segundo o autor, torna essa culinária autêntica, e de quem vêm os ingredientes e as técnicas citados.",
  "O texto diz que o segredo da cozinha brasileira é a **mistura** com ingredientes e técnicas indígenas. Incorporar práticas de um povo é **assimilar tradições culturais**. Resposta **B**.",
  {"A": "Não há rituais sagrados nem imposição no texto.",
   "C": "Tipificar seria classificar hábitos em tipos; o texto fala de mistura.",
   "D": "O texto valoriza o saber indígena, sem colocar conhecimentos em ordem de importância.",
   "E": "A mistura na cozinha não significa que as diferenças entre grupos tenham sido superadas."},
  "Que palavra do texto indica que saberes diferentes se juntaram?",
  [c("História", DIV, "História dos povos indígenas", "Herança indígena na culinária")],
  "reconhecer a culinária como expressão de identidade cultural.",
  "o texto usa a palavra mistura e nomeia a origem indígena.",
  "E pode atrair quem entende mistura como fim do preconceito.",
  "A H5 pede identificar manifestações do patrimônio cultural; aqui o passo decisivo é ver na comida a incorporação de tradições indígenas.",
  "Peçam pratos da região com ingredientes de origem indígena e registrem num mural.",
  "Cozinheiros têm valorizado ingredientes nativos, o que reacende o interesse por esses saberes.")

q("43",
  "Pede-se **o processo** típico desse espaço rural que explica a transformação. O texto indica duas causas: novas infraestruturas (estradas e energia) e o uso de solos antes pouco aproveitados para uma agricultura rentável.",
  "Estradas, energia e solos aproveitados para atividades lucrativas, substituindo estruturas antigas, indicam a **modernização dos métodos produtivos** no campo do Centro-Sul. Resposta **D**.",
  {"A": "O mercado interno pode ter crescido, mas o texto trata de infraestrutura e de novos usos do solo.",
   "B": "As mudanças substituem estruturas anteriores; não há valorização do trabalho familiar.",
   "C": "Não se fala em explorar plantas nativas, e sim em atividades agrárias rentáveis.",
   "E": "O texto não menciona muita mão de obra, e a agricultura modernizada costuma depender de máquinas."},
  "Estradas, energia e novo uso do solo apontam para tradição ou modernização?",
  [c("Geografia", EST, "Produção e transformação dos espaços agrários", "Modernização agrícola no Centro-Sul")],
  "identificar a modernização do campo e seus efeitos no espaço.",
  "o texto cita causas diretamente ligadas à modernização.",
  "A e E podem parecer consequências possíveis, mas não estão no texto.",
  "A H26 pede identificar processos de ocupação dos meios físicos; aqui o passo decisivo é ligar infraestrutura e novos usos do solo à modernização agrícola.",
  "Comparem imagens de uma mesma área rural em duas épocas e listem as mudanças.",
  "A expansão da agricultura moderna continua transformando áreas do interior do país.")

q("44",
  "Pede-se **o que marcou os últimos anos da Monarquia**, segundo a charge. Observe como o imperador aparece na cena, o que a legenda aconselha ao genro e onde o desenho foi publicado: uma revista ilustrada.",
  "Na charge, o Conde D'Eu tem uma **rolha na boca** e D. Pedro II aparece **dormindo** numa escola. A piada é essa: de boca tapada ou dormindo como o sogro, ninguém da família real contesta o que se ensina. É uma **crítica da imprensa** ao imperador e à família real, que punha em dúvida o futuro do regime. Resposta **D**.",
  {"A": "Não há debate público: o imperador aparece dormindo, e o texto é uma ironia.",
   "B": "A legenda não mostra o Conde D'Eu agindo para salvar a Monarquia; dá um conselho irônico sobre as visitas.",
   "C": "Os estudantes ao fundo riem, mas não há revolta nem tentativa de coroar o genro.",
   "E": "Nada indica que o Conde D'Eu tenha assumido o governo."},
  "O que há na boca do Conde D'Eu? E o que o imperador está fazendo?",
  [c("História", HISC, "Brasil Império", "Crise da Monarquia e imprensa ilustrada")],
  "interpretar uma charge como crítica política.",
  "a rolha na boca do Conde e o imperador dormindo deixam a ironia evidente.",
  "A pode atrair quem lê a legenda sem notar o tom irônico.",
  "A H21 pede identificar o papel dos meios de comunicação; aqui o passo decisivo é ver a revista como voz crítica que desgastava a imagem do regime.",
  "Comparem a charge com uma charge política atual e identifiquem os recursos de humor.",
  "O humor gráfico continua sendo usado pela imprensa para criticar governantes.")

q("45",
  "Pede-se **de onde vinha a dúvida** de Montezuma. Ele e seus conselheiros não sabiam se os recém-chegados eram ou não Quetzalcóatl, cujo regresso consideravam possível. Pense no tipo de explicação que usavam para entender o desconhecido.",
  "Diante de homens nunca vistos, os astecas tentaram entendê-los com o que conheciam: a possibilidade de volta de Quetzalcóatl, uma figura sagrada. A dúvida vinha do **domínio da religião e do mito** sobre a explicação do mundo. Resposta **A**.",
  {"B": "Montezuma era governante, mas a dúvida não era sobre como exercer o poder, e sim sobre quem eram os visitantes.",
   "C": "Os instrumentos de guerra são descritos, mas a dúvida não era sobre controlar uma guerra.",
   "D": "O texto não fala em filosofia nem em busca de explicação apenas racional.",
   "E": "Ciência e técnica não aparecem como origem da dúvida."},
  "Quem os astecas achavam que poderia estar voltando?",
  [c("História", DIV, "A Conquista da América", "Visão asteca sobre a chegada dos europeus")],
  "compreender como um povo interpretou o contato a partir da própria cultura.",
  "o nome Quetzalcóatl e a ideia de regresso indicam o campo do mito.",
  "B e C usam palavras ligadas à conquista e podem desviar do que se pergunta.",
  "A H11 pede identificar registros de práticas de grupos sociais; aqui o passo decisivo é ler no relato o papel do mito na interpretação dos fatos.",
  "Peçam que a turma descreva um objeto atual como o veria alguém que nunca o tivesse visto.",
  "Interpretar o desconhecido a partir das próprias referências acontece ainda hoje diante de tecnologias novas.")

gravar()

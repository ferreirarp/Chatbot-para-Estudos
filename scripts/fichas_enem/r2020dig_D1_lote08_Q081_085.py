#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Humanas, questões 81 a 85.

Letras resolvidas às cegas: 81 B, 82 D, 83 B, 84 C, 85 B; iguais ao banco e ao Descomplica.
"""
from r2020dig_D1_hum import *  # noqa: F401,F403

lote({"81": "na-primeira-bica-abasteciam-os-negros-forros-e-cativos-os-mulatos-e-os-indios-na-segunda-os-moir",
      "82": "trilha-de-expansao-tracada-pela-soja-brasileira-nas-ultimas-duas-decadas-comeca-ser-seguida-pelo",
      "83": "maior-que-os-espacos-metropolitanos-tradicionais-incorporando-areas-menores-em-vizinhanca-e-formand",
      "84": "sempre-que-se-evoca-o-tema-renascimento-imagem-que-imediatamente-nos-vem-mente-e-dos-grand",
      "85": "num-mundo-como-o-nosso-por-um-lado-marcado-pela-fluidez-espaco-questoes-ligadas-circulacao"})

q("81",
  "Pede-se **o que a ordem de uso das bicas expressava**. Veja como cada bica é reservada a um grupo definido por cor, condição de escravo ou livre e sexo, e como a punição para quem desobedecia também mudava conforme a pessoa.",
  "A água era a mesma, mas o acesso seguia quem cada pessoa era: escravizados, libertos, indígenas, mouros, brancos, mulheres. Até o castigo diferia. O chafariz **repetia as distinções sociais** daquela sociedade. Resposta **B**.",
  {"A": "Havia várias bicas com regras de quem usava cada uma; o texto não diz que faltava água.",
   "C": "A divisão é por grupos sociais, e não por medida contra doenças.",
   "D": "Nada se diz sobre técnicas antigas ou ultrapassadas de fornecimento.",
   "E": "O texto descreve regras de uso e punições, e não falta de atendimento pelo Estado."},
  "O que decidia em qual bica cada pessoa podia encher?",
  [c("História", HISC, "Idade Moderna", "Hierarquias sociais em Lisboa"),
   c("Sociologia", SOCC, "Desigualdade e estratificação social", "Segregação no espaço público")],
  "identificar a hierarquia social expressa em uma regra de uso de serviço público.",
  "a descrição detalha os grupos de cada bica e os castigos.",
  "o vocabulário antigo (forros, moiros das galés, baraço e pregão) exige atenção.",
  "A H8 pede analisar a ação do Estado diante da população; aqui o passo decisivo é ver que a norma pública reforçava a separação entre grupos.",
  "Comparem com regras de segregação em outros tempos e lugares.",
  "Desigualdade no acesso à água e ao saneamento continua presente no Brasil.")

q("82",
  "Pede-se **o que explica o trigo avançar** para outra região. O texto diz que o cultivo se concentra no Sul e que agora o cereal se ampara na pesquisa para conquistar o Centro-Oeste. Pense no que a pesquisa precisa criar para uma planta crescer em outro clima.",
  "Levar uma cultura do Sul para o Centro-Oeste exige plantas que suportem o novo clima e solo. A pesquisa permite isso principalmente com **sementes adaptadas**. Resposta **D**.",
  {"A": "Agricultura orgânica é produzir sem insumos químicos; o texto não trata disso.",
   "B": "O texto fala de investimento e inovação, e não de trabalho em família.",
   "C": "Irrigação tradicional não é o que a pesquisa traz como novidade no trecho.",
   "E": "Culturas itinerantes mudam de área após esgotar o solo; o trigo descrito se expande com inovação."},
  "O que precisa mudar na planta para ela produzir em um lugar mais quente?",
  [c("Geografia", EST, "Produção e transformação dos espaços agrários", "Expansão do trigo e pesquisa agrícola"),
   c("Geografia", AMB, "Relação homem-natureza", "Adaptação de cultivos")],
  "relacionar pesquisa agrícola à expansão territorial de uma cultura.",
  "o texto menciona pesquisa e inovação.",
  "a palavra sementes não aparece no trecho.",
  "A H27 pede analisar criticamente interações entre sociedade e meio físico; aqui o passo decisivo é ver a tecnologia permitindo cultivar em outro ambiente.",
  "Comparem o clima do Sul e do Centro-Oeste e listem o que o trigo precisaria suportar.",
  "Pesquisa agrícola é discutida hoje como forma de adaptar cultivos às mudanças do clima.")

q("83",
  "Pede-se **o nome da configuração** descrita: uma aglomeração maior que a metrópole tradicional, que inclui cidades menores vizinhas e concentra atividades da economia global, funcionando como um nó de uma rede. Junte a ideia de cidade com a de área ampla.",
  "O texto descreve uma aglomeração em escala mais ampla que a metrópole, articulando cidades próximas e concentrando fluxos globais. Esse conceito é o de **cidade-região**. Resposta **B**.",
  {"A": "Meio técnico é o espaço marcado pelo uso de técnicas; é um conceito mais geral e não nomeia essa aglomeração.",
   "C": "Zona de transição é uma faixa entre áreas diferentes, sem o papel de nó econômico.",
   "D": "Polo de tecnologia concentra pesquisa e empresas de tecnologia; o texto fala de muitos setores.",
   "E": "Paisagem urbana é o que se vê de uma cidade, e não uma forma de organização regional."},
  "O texto fala de uma só cidade ou de um conjunto integrado delas?",
  [c("Geografia", EST, "A industrialização brasileira, a urbanização", "Cidade-região"),
   c("Geografia", GEOC, "Conceitos geográficos", "Redes urbanas globais")],
  "reconhecer o conceito de cidade-região.",
  "o texto fala em aglomeração mais ampla que a metrópole.",
  "o conceito é específico e menos conhecido que metrópole ou megalópole.",
  "A H19 pede reconhecer transformações que determinam formas de uso do espaço urbano; aqui o passo decisivo é ver a economia global criando novas aglomerações.",
  "Identifiquem no estado cidades que funcionem juntas, com gente que mora em uma e trabalha em outra.",
  "O planejamento de transporte entre cidades vizinhas é um desafio atual.")

q("84",
  "Pede-se **uma característica do Renascimento**. O texto cita artistas e obras e diz que as artes reuniram as principais tendências da cultura. Pense na corrente de pensamento que colocou o ser humano e seu conhecimento no centro.",
  "O Renascimento valorizou o ser humano, a razão, a observação da natureza e a herança da Antiguidade. Esse conjunto de ideias é o **humanismo**, visível também nas artes. Resposta **C**.",
  {"A": "A teoria geocêntrica, com a Terra no centro, foi contestada por estudiosos do período, e não validada.",
   "B": "O Renascimento não se define pela integração religiosa, mesmo com obras de tema religioso.",
   "D": "O movimento não se caracteriza por legitimar tradições da nobreza.",
   "E": "O estilo gótico é anterior; os renascentistas buscaram inspiração na Antiguidade clássica."},
  "O que o Renascimento colocou no centro do interesse?",
  [c("História", HISC, "Idade Moderna", "Renascimento e humanismo"),
   c("História", DIV, "Movimentos culturais no mundo ocidental", "Renascimento artístico")],
  "caracterizar o Renascimento como movimento humanista.",
  "o nome do movimento e as obras famosas são citados.",
  "a presença de temas religiosos nas obras citadas pede atenção para a alternativa religiosa.",
  "A H5 pede identificar manifestações do patrimônio cultural; aqui o passo decisivo é ligar as obras citadas aos valores que expressam.",
  "Observem uma das obras citadas e apontem sinais de estudo do corpo humano.",
  "Obras renascentistas continuam sendo reproduzidas em publicidade e na cultura popular.")

q("85",
  "Pede-se **que oposição** forma o paradoxo. O texto contrasta dois movimentos: de um lado, a fluidez globalizada, isto é, a facilidade de circular; do outro, os fechamentos e o controle sobre a passagem de pessoas. Procure o par equivalente.",
  "A globalização abre caminho para a circulação de mercadorias e capitais, mas ao mesmo tempo crescem muros e controles contra pessoas. A oposição é entre **livre mercado e construção de barreiras nas fronteiras**. Resposta **B**.",
  {"A": "O texto não fala de ineficiência dos transportes.",
   "C": "Desemprego não é citado.",
   "D": "O tema não é a localização da indústria nem a concentração de capital.",
   "E": "Não há referência a pobreza ou desigualdade."},
  "O que circula com facilidade e o que é barrado?",
  [c("Geografia", EST, "A globalização e as novas tecnologias", "Fluidez e fronteiras"),
   c("Geografia", GEOC, "Conceitos geográficos", "Território e limites")],
  "identificar o paradoxo entre fluidez global e controle de fronteiras.",
  "o texto marca a oposição com \"ao lado da fluidez\" e \"fechamentos\".",
  "o vocabulário é abstrato.",
  "A H18 pede analisar a circulação de riquezas e suas implicações no espaço; aqui o passo decisivo é ver que a abertura econômica convive com o fechamento a pessoas.",
  "Comparem o que precisa para um produto importado e uma pessoa atravessarem uma fronteira.",
  "Muros e controles migratórios seguem no noticiário internacional.")

gravar()

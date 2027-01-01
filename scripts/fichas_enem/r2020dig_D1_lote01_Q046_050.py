#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Humanas, questões 46 a 50.

Letras resolvidas às cegas: 46 E, 47 A, 48 A, 49 A, 50 D; iguais ao banco e ao Descomplica. Imagem aberta: Q48.
"""
from r2020dig_D1_hum import *  # noqa: F401,F403

lote({"46": "lei-n-3-353-de-13-de-maio-de-1888-princesa-imperial-regente-em-nome-de-sua-majestade-o-imperado",
      "47": "sem-negar-que-deus-preve-todos-os-acontecimentos-futuros-entretanto-nos-queremos-livremente-aquilo",
      "48": "o-gesto-representado-no-quadro-simboliza-uma-diferenca-entre-o-imperio-napoleonico-e-monarquia-abs",
      "49": "depois-da-independencia-em-1822-o-pais-enfrentaria-problemas-que-com-frequencia-emergiram-durante",
      "50": "os-fundamentos-da-meteorologia-tropical-como-mostrou-richard-grove-foram-estabelecidos-durante-o-g"})

q("46",
  "Pede-se **um dos fatores** que levaram à lei que extinguiu a escravidão. A lei é curta e não explica os próprios motivos: é preciso trazer o que você sabe sobre a pressão feita na sociedade brasileira antes de 1888.",
  "A lei de 13 de maio de 1888, conhecida como Lei Áurea, não surgiu de um gesto isolado. Antes dela houve uma **campanha abolicionista** prolongada, com imprensa, associações, parlamentares e pessoas escravizadas que fugiam e resistiam. Essa pressão persistente ajudou a tornar a lei inevitável. Resposta **E**.",
  {"A": "O texto da lei trata só do fim da escravidão; não fala de propostas de imigração nem indica que tenham sido abandonadas.",
   "B": "O trecho não faz nenhum balanço econômico do trabalho forçado. A pergunta pede o que levou à mudança na lei, e a pressão direta por ela veio da luta contra a escravidão.",
   "C": "Altruísmo é ajudar sem interesse próprio. A lei é uma decisão brasileira, e o texto não cita a Inglaterra.",
   "D": "O preâmbulo diz que a Assembleia-Geral decretou e a Princesa sancionou: foi um processo político, e não um simples favor da Corte."},
  "Quem lutava para acabar com a escravidão antes de a lei ser assinada?",
  [c("História", FOR, "A luta pela conquista de direitos", "Abolição da escravidão"),
   c("História", HISC, "Brasil Império", "Campanha abolicionista e Lei Áurea")],
  "relacionar uma mudança na lei à luta social que a precedeu.",
  "a lei é nomeada pelo número e pela data, ligados a um fato muito estudado.",
  "o documento não traz os motivos; é preciso usar conhecimento de fora do texto.",
  "A H22 pede analisar lutas sociais e mudanças nas legislações; aqui o passo decisivo é ligar o texto da lei à campanha que pressionou por ela.",
  "Comparem o texto curto da lei com o que ele deixou de prever para as pessoas libertadas.",
  "O debate sobre as consequências da escravidão e sobre o racismo continua presente no Brasil.")

q("47",
  "Pede-se **como é a liberdade humana** segundo Agostinho. O ponto é juntar duas afirmações do trecho: Deus vê antes o que vai acontecer, e mesmo assim queremos livremente. Pense em como as duas convivem.",
  "Agostinho sustenta que a vontade continua **livre**, mas dentro de uma realidade que Deus já conhece por inteiro. A liberdade não está solta de tudo: ela se exerce dentro da ordem divina, e por isso é **condicionada**. Resposta **A**.",
  {"B": "Competência absoluta seria uma liberdade sem nenhum limite; o trecho a coloca ao lado da presciência de Deus.",
   "C": "Subsidiária quer dizer secundária, auxiliar. Para o texto, é a própria vontade que se realiza, e não um apoio para outra coisa.",
   "D": "O trecho não discute usar ou deixar de usar a liberdade; discute se ela existe diante do que Deus prevê.",
   "E": "Autonomia irrestrita seria agir sem depender de nada; o texto não separa a vontade humana do conhecimento divino."},
  "A liberdade descrita age sozinha no mundo ou dentro de algo maior?",
  [c("Filosofia", FILO, "Filosofia medieval", "Livre-arbítrio e presciência em Agostinho")],
  "compreender como Agostinho concilia presciência divina e livre-arbítrio.",
  "o trecho afirma com clareza que queremos livremente.",
  "a palavra \"condicionada\" não está no texto, e o autor insiste na liberdade da vontade.",
  "A H2 pede analisar a produção da memória pelas sociedades humanas; aqui o passo decisivo é ler um texto do pensamento medieval e entender a relação que ele faz entre vontade e Deus.",
  "Perguntem à turma se saber antes o que alguém fará é o mesmo que obrigar essa pessoa a fazê-lo.",
  "A discussão sobre até onde nossas escolhas são livres continua na filosofia e nas ciências.",
  extra_prof="**Ponto para discutir:** o trecho nega que a presciência retire a liberdade; \"condicionada\" deve ser lido como liberdade situada na ordem divina, e não como vontade forçada por Deus.")

q("48",
  "Pede-se **o que o gesto significa** para diferenciar o império de Napoleão da monarquia absolutista. Observe quem segura a coroa e quem está em volta. Lembre o que justificava o poder dos reis absolutistas.",
  "No quadro, é o próprio Napoleão quem ergue a coroa, cercado de religiosos. Na monarquia absolutista, o poder do rei se apoiava na religião, como vontade de Deus. Segurar a coroa com as próprias mãos indica um poder que não vem da Igreja e **reduz a autoridade do clero**. Resposta **A**.",
  {"B": "Censurar a imprensa é controlar o que se publica; não há jornais nem escritos na cena, só a coroação.",
   "C": "Nada na imagem se refere a juízes ou tribunais.",
   "D": "Pensões são pagamentos; a cena não mostra dinheiro nem a nobreza perdendo benefícios.",
   "E": "O gesto é sobre a origem do poder, e não sobre tomar bens de alguém."},
  "Quem, na cena, está pondo a coroa em destaque: um religioso ou o próprio governante?",
  [c("História", FOR, "Revoluções sociais e políticas na Europa Moderna", "Império Napoleônico e Igreja"),
   c("História", HISC, "Idade Moderna", "Absolutismo e direito divino")],
  "ler um gesto em uma pintura como símbolo de uma relação de poder.",
  "o quadro é conhecido e o gesto de erguer a coroa fica no centro.",
  "a pergunta exige saber que o absolutismo se justificava pela religião, o que a imagem não diz.",
  "A H15 pede avaliar criticamente conflitos políticos ao longo da história; aqui o passo decisivo é ver no gesto a disputa entre o poder do imperador e o da Igreja.",
  "Comparem esta imagem com um retrato de rei absolutista e procurem símbolos religiosos nos dois.",
  "A separação entre Igreja e Estado segue como tema de debate em vários países.")

q("49",
  "Pede-se **a causa da instabilidade** entre a Independência e a Regência. O texto fala em divergências e revoltas durante a formação do Estado, como em outros países da América Latina. Pense no que se disputava sobre a distribuição do poder.",
  "Ao organizar o novo país, discutia-se quanto poder ficaria no governo central e quanto nas províncias. Essas **disputas entre unitaristas (favoráveis a concentrar o poder) e federalistas (favoráveis a dar autonomia às províncias)** alimentaram revoltas no Primeiro Reinado e na Regência. Resposta **A**.",
  {"B": "O texto não cita conflito entre Exército e Marinha.",
   "C": "Nada no trecho fala de mudanças de população nas fronteiras da Amazônia ou do Prata.",
   "D": "O trecho não trata de direito de voto, de estrangeiros nem de libertos.",
   "E": "Não há referência a exigências de Portugal sobre comércio ou diplomacia."},
  "Quem deveria mandar mais: a capital ou as províncias?",
  [c("História", FOR, "Grupos sociais em conflito no Brasil imperial", "Centralização e autonomia provincial"),
   c("História", HISC, "Brasil Império", "Primeiro Reinado e Regência")],
  "relacionar a instabilidade do início do Império à disputa sobre a organização do poder.",
  "a comparação com outros países latino-americanos aponta para a formação do Estado.",
  "o trecho não nomeia a disputa; é preciso conhecer o debate entre centralização e autonomia.",
  "A H11 pede identificar registros de práticas de grupos sociais no tempo e no espaço; aqui o passo decisivo é ligar as revoltas citadas pelo historiador às posições em disputa.",
  "Localizem no mapa revoltas do período regencial e verifiquem o que cada uma pedia.",
  "A divisão de poder e de recursos entre União e estados continua sendo discutida no Brasil.")

q("50",
  "Pede-se **a causa** do fenômeno citado no texto, o El Niño. A pergunta é sobre o mecanismo natural, e não sobre as secas e a fome que ele provocou. Lembre em que oceano o fenômeno começa e o que muda nele.",
  "O El Niño é o **aquecimento anormal das águas do Oceano Pacífico** equatorial, que ocorre de tempos em tempos. Essa mudança altera a circulação da atmosfera e o regime de chuvas em várias partes do mundo. Resposta **D**.",
  {"A": "A Massa Equatorial Continental é uma massa de ar quente e úmida da Amazônia; ela não é a causa de um fenômeno que começa no oceano.",
   "B": "O El Niño está ligado ao enfraquecimento dos ventos alísios no Pacífico, e não a ventos mais velozes no Hemisfério Sul.",
   "C": "O Círculo do Fogo é uma área de vulcões e terremotos; o El Niño resulta da interação entre oceano e atmosfera.",
   "E": "O derretimento de geleiras é associado ao aquecimento global e não é o que desencadeia o El Niño."},
  "Que parte do oceano fica mais quente em anos de El Niño?",
  [c("Geografia", AMB, "Situação geral da atmosfera", "El Niño")],
  "reconhecer a origem oceânica do El Niño.",
  "o nome do fenômeno é dado no texto.",
  "o texto fala das consequências em vários continentes, mas não da causa.",
  "A H29 pede reconhecer a função dos recursos naturais na produção do espaço; aqui o passo decisivo é ligar a temperatura das águas aos efeitos sobre a agricultura e as sociedades.",
  "Peçam que a turma desenhe a sequência água mais quente, mudança nos ventos, mudança nas chuvas.",
  "Anos de El Niño costumam alterar chuvas e safras e aparecem nos noticiários.")

gravar()

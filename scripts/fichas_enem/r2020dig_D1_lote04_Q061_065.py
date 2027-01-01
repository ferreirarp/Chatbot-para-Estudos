#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Humanas, questões 61 a 65.

Letras resolvidas às cegas: 61 C, 62 C, 63 D, 64 E, 65 B; iguais ao banco e ao Descomplica.
Q65: página do Ministério do Meio Ambiente aberta em 01/01/2027 (adoção em 1991 e proibição mineral do Protocolo).
"""
from r2020dig_D1_hum import *  # noqa: F401,F403

lote({"61": "o-processo-de-modernizacao-da-agricultura-brasileira-resultou-em-profundas-modificacoes-nas-relacoes",
      "62": "no-contexto-mencionado-florestan-fernandes-tematiza-um-efeito-inesperado-exercicio-dopoder-polit",
      "63": "vive-se-revolucao-verde-trata-se-da-disseminacao-de-novas-praticas-permitindo-um-vasto-aumento-n",
      "64": "o-fim-ultimo-causa-final-e-designio-dos-homens-ao-introduzir-uma-restricao-sobre-si-mesmos-sob-q",
      "65": "em-1991-foi-criado-no-tratado-da-antartica-o-protocolo-de-madri-e-partir-desse-protocolo-deixou-s"},
     {"mma65": ("Antártica e o Protocolo de Madri (Ministério do Meio Ambiente e Mudança do Clima)",
                "https://www.gov.br/mma/pt-br/composicao/smc/doceano/antartica", "artigo")})

q("61",
  "Pede-se **que expansão** está por trás das contradições no campo. O texto lista concentração de terra, êxodo rural, assalariamento e uma agricultura voltada ao capital nacional e internacional. Pense no tipo de produção que atende a esse capital.",
  "A modernização descrita produz para o mercado, com capital concentrado e agricultura industrializada. É a expansão da **lavoura comercial**, voltada à venda em grande escala, que convive com concentração de terra e expulsão de trabalhadores. Resposta **C**.",
  {"A": "Produção familiar é feita por famílias em propriedades menores; o texto descreve concentração e trabalho assalariado.",
   "B": "Reforma fundiária redistribuiria a terra; o texto diz que a concentração permaneceu.",
   "D": "Pastagem extensiva é criação de gado em grandes áreas; o trecho não fala de pecuária.",
   "E": "Segurança alimentar é garantir comida para a população; o texto fala em atender às demandas do capital."},
  "Para quem se produz quando a agricultura segue o interesse do capital?",
  [c("Geografia", EST, "Produção e transformação dos espaços agrários", "Modernização conservadora no campo")],
  "reconhecer efeitos sociais da expansão da agricultura comercial.",
  "o texto enumera as consequências do processo.",
  "o termo \"lavoura comercial\" não aparece; é preciso reconhecê-lo pela descrição.",
  "A H28 pede relacionar tecnologias a impactos socioambientais; aqui o passo decisivo é ligar a modernização agrícola a concentração de terra e êxodo.",
  "Comparem uma grande propriedade de exportação com uma pequena propriedade que abastece a feira local.",
  "A convivência entre grande produção e agricultura familiar continua em debate no Brasil.")

q("62",
  "Pede-se **de que decorre o efeito inesperado** do poder exercido pela ditadura. O autor diz que quem viveu a opressão ficou preparado para combatê-la. Pense no que o regime pretendia e não conseguiu fazer com essas pessoas.",
  "A ditadura tentou controlar a vida dos jovens, mas a própria repressão ensinou o que é opressão e gerou inconformismo. Isso mostra que nenhum poder consegue dominar tudo: há **impossibilidade de realizar o controle total**. Resposta **C**.",
  {"A": "O texto cita a juventude e a família, mas o efeito vem da repressão, e não de uma evolução do conflito entre gerações.",
   "B": "O autor fala em repressão institucional como odiosa, sem discutir a fragilidade moral das instituições públicas.",
   "D": "Não há menção a nacionalismo nem à sua legitimação.",
   "E": "O trecho não trata de vagas ou acesso ao ensino."},
  "A repressão fez os jovens aceitarem o regime ou se voltarem contra ele?",
  [c("História", HISC, "Ditadura militar", "Resistência e juventude"),
   c("Sociologia", SOCC, "Poder, Estado e cidadania", "Poder e resistência")],
  "perceber que a repressão pode produzir resistência.",
  "o trecho afirma que o jovem se torna um agente inconformista.",
  "a ideia de controle total precisa ser inferida do texto.",
  "A H15 pede avaliar criticamente conflitos políticos ao longo da história; aqui o passo decisivo é ver o efeito contrário ao que o poder autoritário buscava.",
  "Perguntem que formas de resistência a turma conhece de períodos autoritários.",
  "Movimentos de jovens continuam a reagir a restrições de direitos em vários países.")

q("63",
  "Pede-se **uma desvantagem para o pequeno produtor** com a Revolução Verde. O texto lista o que o modelo exige: sementes melhoradas, fertilizantes, agrotóxicos, irrigação e máquinas. Pense no que tudo isso representa para quem tem pouco dinheiro.",
  "O modelo aumenta a produção, mas depende de insumos e equipamentos comprados. Para quem produz pouco, isso significa **custo de cultivo mais alto**, com risco de dívidas e de perder espaço. Resposta **D**.",
  {"A": "O texto descreve expansão e aumento da produção, e não estagnação da indústria ligada ao campo.",
   "B": "O modelo não foi descrito como forma de diminuir monoculturas, e isso não seria o prejuízo perguntado.",
   "C": "Os agrotóxicos citados servem justamente ao controle de pragas.",
   "E": "A mecanização pode reduzir empregos, mas a pergunta é sobre o pequeno produtor, que arca com os gastos da nova forma de produzir."},
  "Quem paga por sementes, adubos e máquinas?",
  [c("Geografia", EST, "Produção e transformação dos espaços agrários", "Revolução Verde e pequeno produtor")],
  "avaliar o impacto de um modelo tecnológico sobre pequenos produtores.",
  "o texto enumera os itens que precisam ser comprados.",
  "a alternativa do emprego também trata de um efeito da mecanização.",
  "A H17 pede analisar o impacto das novas tecnologias na territorialização da produção; aqui o passo decisivo é ver que o pacote tecnológico custa caro e favorece quem tem capital.",
  "Façam uma lista dos gastos de um pequeno agricultor antes e depois do modelo descrito.",
  "O custo de insumos agrícolas continua a pesar sobre pequenos produtores.")

q("64",
  "Pede-se **o que o estado civil permite** ao ser humano, segundo Hobbes. O texto diz que os homens aceitam limites para sair da guerra, conservar-se e viver melhor, sob um poder que faz respeitar leis e pactos.",
  "Para Hobbes, sem um poder comum há guerra. Os homens criam o Estado para se conservar e ter uma vida mais satisfeita, e o poder garante leis e pactos. Assim se obtém **paz com garantia legal do bem-estar**. Resposta **E**.",
  {"A": "O texto diz que o respeito é imposto pelo medo do castigo, e não por princípios interiorizados para satisfazer vontades.",
   "B": "O objetivo é a conservação e uma vida melhor; a forte autoridade é o meio, e não um despotismo desejado.",
   "C": "Não há menção a religião ou Igreja.",
   "D": "Os homens aceitam uma restrição sobre si mesmos, em vez de recuperar autonomia."},
  "De que os homens querem sair quando criam o Estado?",
  [c("Filosofia", FILO, "Filosofia política", "Contrato social em Hobbes")],
  "explicar a finalidade do Estado segundo Hobbes.",
  "o texto diz o fim buscado pelos homens logo no início.",
  "o vocabulário do século XVII é denso.",
  "A H3 pede associar manifestações culturais do presente a seus processos históricos; aqui o passo decisivo é entender a origem de uma justificativa do Estado que ainda é discutida.",
  "Imaginem uma escola sem nenhuma regra e discutam o que aconteceria.",
  "O equilíbrio entre segurança e liberdade continua em debate nas políticas públicas.")

q("65",
  "Pede-se **o que o Protocolo de Madri instituiu** sobre os recursos da Antártica. O texto contrasta o antes, quando se discutia dividir o continente, com o depois: preservá-lo como reserva natural dedicada à paz e à ciência.",
  "Se a Antártica passa a ser tratada como reserva natural para a paz e a ciência, seus recursos deixam de ser repartidos para exploração. O protocolo, adotado em 1991, proíbe atividades ligadas a recursos minerais, salvo para pesquisa científica: são **impedimentos legais à exploração mineral**. Resposta **B**.",
  {"A": "Reserva natural aponta para proteger os animais, e não para organizar a caça.",
   "C": "Áreas reservadas à extração contradizem a preservação descrita.",
   "D": "O texto não fala de créditos nem de compensação financeira.",
   "E": "O trecho não impõe restrições à entrada de países periféricos."},
  "Uma reserva natural combina com mineração?",
  [c("Geografia", AMB, "As questões ambientais contemporâneas", "Protocolo de Madri e Antártica")],
  "entender o efeito de um acordo internacional de proteção ambiental.",
  "o texto afirma que se passou a estudar como preservar o continente.",
  "é preciso saber que a proteção inclui proibir a mineração, o que o trecho não diz.",
  "A H30 pede avaliar relações entre preservação e degradação da vida em diferentes escalas; aqui o passo decisivo é ver a regra internacional que limita a exploração.",
  "Comparem a Antártica com uma unidade de conservação brasileira quanto ao que é permitido.",
  "O interesse por recursos em regiões polares volta ao debate quando a tecnologia de exploração avança.",
  ("mma65",))

gravar()

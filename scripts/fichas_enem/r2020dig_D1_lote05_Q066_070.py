#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Humanas, questões 66 a 70.

Letras resolvidas às cegas: 66 D, 67 B, 68 B, 69 C, 70 B; iguais ao banco.
Q66: o Descomplica marca A; o gabarito oficial (PDF do Inep, caderno 1 azul, aberto em 01/01/2027) é D. Sem link de
resolução. 67 a 70: letras iguais também ao Descomplica.
"""
from r2020dig_D1_hum import *  # noqa: F401,F403
from r2020dig_D1_comum import nota

GAB = "https://download.inep.gov.br/enem/provas_e_gabaritos/2020_GB_digital_D1_CD1_espanhol.pdf"

lote({"67": "o-tenentismo-veio-preencher-um-espaco-o-vazio-deixado-pela-falta-de-liderancas-civis-aptas-conduz",
      "68": "e-certo-que-entramos-na-era-das-sociedades-de-controle-elas-ja-nao-sao-exatamente-sociedades-disc",
      "69": "reducao-valor-da-aposentadoria-se-deve-ao-fator-previdenciario-mecanismo-utilizado-pelo-inss-p",
      "70": "mesmo-com-instalacao-da-quarta-emissora-no-rio-de-janeiro-radio-educadora-em-janeiro-de-1927"},
     {"gab66": ("Gabarito oficial do ENEM 2020 digital, 1º dia, caderno 1 azul (Inep)", GAB, "dados")})

q("66",
  "Pede-se **em que tipo de relevo** os canais com curvas sinuosas se formam. Use as condições que o texto lista, principalmente a inclinação moderadamente baixa do terreno, o fluxo regular e a presença de sedimentos móveis.",
  "Meandros surgem onde o terreno tem **pouca inclinação**, o rio corre com fluxo regular e há material solto que ele consegue erodir e depositar. Essas condições são típicas das **planícies sedimentares**. Resposta **D**.",
  {"A": "Vales encaixados são estreitos e de paredes íngremes; neles o rio fica confinado e não tem espaço para fazer curvas amplas.",
   "B": "Escarpas íngremes têm forte inclinação, o oposto do gradiente moderadamente baixo pedido.",
   "C": "Depressão absoluta é a área abaixo do nível do mar; o texto não exige essa condição.",
   "E": "Cordilheiras têm grandes inclinações, em que a água corre com força e escava em vez de serpentear."},
  "Em que terreno o rio tem espaço para serpentear: íngreme ou quase plano?",
  [c("Geografia", AMB, "Estrutura interna da terra", "Relevo e drenagem meândrica"),
   c("Geografia", GEOC, "Conceitos geográficos", "Planícies sedimentares")],
  "relacionar a forma do canal fluvial ao relevo.",
  "o texto informa o gradiente moderadamente baixo.",
  "é preciso saber que relevo corresponde a pouca inclinação.",
  "A H26 pede identificar a ocupação dos meios físicos em fontes diversas; aqui o passo decisivo é ligar as condições descritas ao relevo plano.",
  "Observem imagens de satélite de um rio de planície e comparem com um rio de serra.",
  "Ocupar as margens de rios de planície aumenta o risco de perdas em épocas de cheia.",
  ("gab66",))
# fonte com letra diferente: fora dos recursos; troca o parágrafo automático de fonte por uma nota ao professor
_a = F["66"]["professor"]["analise"]
assert nota("66") in _a
F["66"]["professor"]["analise"] = _a.replace(
    nota("66"), "\n\n**Fonte:** o gabarito oficial do Inep é D. Encontramos uma resolução publicada que indica A "
    "(vales encaixados), o que não combina com o gradiente moderadamente baixo do texto; por isso ela não está nos recursos.")

q("67",
  "Pede-se **um objetivo do tenentismo**. O texto diz que os tenentes ocuparam o lugar de uma oposição que faltava, contra os governos e as instituições da República Velha. Pense no que havia de errado na política e nas eleições daquele tempo.",
  "A República Velha era dominada por oligarquias estaduais, com voto aberto e fraudes. O tenentismo se opunha a esse arranjo e queria moralizar a política, o que inclui **combater a corrupção eleitoral das oligarquias**. Resposta **B**.",
  {"A": "O texto fala dos tenentes como oposição política, e não de um plano de unificar as Forças Armadas.",
   "C": "Não há menção a fronteiras nem a falhas na defesa do território.",
   "D": "O trecho não fala de camponeses nem de reforma agrária.",
   "E": "Não há referência a operários ou a anarco-sindicalismo."},
  "Quem controlava as eleições na República Velha, e como?",
  [c("História", HISC, "Brasil República", "Tenentismo e oligarquias"),
   c("História", FOR, "A luta pela conquista de direitos", "Reforma política")],
  "identificar as críticas do tenentismo à República Velha.",
  "o texto fala em instituições caducas e oposição aos governos.",
  "o objetivo não está escrito e vem do conhecimento sobre o período.",
  "A H13 pede analisar movimentos que buscaram rupturas nas disputas pelo poder; aqui o passo decisivo é ver o tenentismo como oposição às oligarquias.",
  "Comparem o voto aberto da época com o voto secreto de hoje.",
  "A integridade das eleições continua a ser tema central nas democracias.")

q("68",
  "Pede-se **o que falta** nas sociedades contemporâneas segundo Deleuze. Compare os dois modelos do trecho: antes o confinamento em instituições, agora o controle contínuo por comunicação instantânea. Pense no efeito disso sobre as escolhas pessoais.",
  "Na sociedade de controle não é preciso trancar as pessoas: elas são acompanhadas o tempo todo, em qualquer lugar. Um controle permanente assim reduz o espaço para decidir livremente: falta **autonomia nas ações individuais**. Resposta **B**.",
  {"A": "O texto não discute se as redes de informação são legítimas.",
   "C": "Não se fala em leis sem punição; o tema é a forma de controlar.",
   "D": "O trecho não trata de consumo.",
   "E": "A crise das instituições, escola inclusive, é citada, mas não como falta de inovação no ensino."},
  "Se você é acompanhado o tempo todo, o que perde?",
  [c("Filosofia", FILO, "Filosofia contemporânea", "Sociedade de controle em Deleuze"),
   c("Sociologia", SOCC, "Ciência, tecnologia e sociedade", "Vigilância")],
  "compreender a diferença entre sociedade disciplinar e sociedade de controle.",
  "o texto contrasta os dois modelos com exemplos.",
  "a alternativa certa não repete palavras do trecho.",
  "A H12 pede analisar o papel das instituições na organização das sociedades; aqui o passo decisivo é ver que o controle passa a ir além das instituições de confinamento.",
  "Listem formas de acompanhamento presentes no celular e discutam quais foram autorizadas.",
  "O rastreamento de dados por aplicativos torna essa análise muito atual.")

q("69",
  "Pede-se **que mudança na população** justifica regras como o fator previdenciário. O texto diz que ele penaliza quem se aposenta cedo porque essa pessoa tende a receber o benefício por mais tempo. Pense no que faz o tempo de recebimento crescer.",
  "Se as pessoas vivem mais, quem se aposenta recebe por mais anos e o custo da previdência sobe. Por isso essas regras são justificadas pelo aumento da **expectativa de vida**. Resposta **C**.",
  {"A": "Fuga de cérebros é a saída de profissionais qualificados; não explica o maior tempo de recebimento.",
   "B": "Nascimentos a mais aumentariam, no futuro, o número de trabalhadores; não alongam o tempo de aposentadoria.",
   "D": "O texto trata da duração do benefício, e não da fatia de adultos na população.",
   "E": "A chegada de refugiados não é citada nem muda quanto tempo o aposentado recebe."},
  "O que faz uma aposentadoria durar mais anos?",
  [c("Geografia", GEOC, "População e demografia", "Envelhecimento e previdência")],
  "relacionar o envelhecimento populacional às regras de previdência.",
  "o texto explica que o segurado tende a receber por mais tempo.",
  "a sigla INSS e o nome do mecanismo podem ser desconhecidos.",
  "A H8 pede analisar a ação dos Estados diante de problemas econômico-sociais e da dinâmica da população; aqui o passo decisivo é ligar a regra ao envelhecimento.",
  "Perguntem em casa com que idade os familiares se aposentaram ou pretendem se aposentar.",
  "Reformas da previdência voltam ao debate à medida que a população envelhece.")

q("70",
  "Pede-se **para que o rádio foi usado** no Estado Novo, o que mudou a situação descrita. O texto conta que, antes, as emissoras quase só transmitiam música erudita e palestras. Pense no interesse de um governo autoritário em um meio de grande alcance.",
  "O Estado Novo, um regime ditatorial, usou o rádio para falar com o povo e difundir as ideias do governo. Para alcançar muita gente, valia a programação popular: o meio serviu para **ampliar o alcance da propaganda político-ideológica**. Resposta **B**.",
  {"A": "O objetivo principal não era levar o folclore para fora do país.",
   "C": "O texto não fala de comemorações, e o uso do rádio pelo regime não se explica como troca de festas espontâneas.",
   "D": "A programação para as elites é justamente a que o texto descreve antes da mudança.",
   "E": "Uma ditadura não buscava abrir espaço para mobilização social livre."},
  "Que vantagem um governo tem em falar diretamente com muita gente?",
  [c("História", HISC, "Era Vargas", "Rádio e propaganda no Estado Novo")],
  "relacionar o uso de um meio de comunicação a um projeto político.",
  "o texto nomeia o rádio e o período é dado no enunciado.",
  "é preciso conhecer o caráter autoritário do Estado Novo, que o trecho não descreve.",
  "A H3 pede associar manifestações culturais a seus processos históricos; aqui o passo decisivo é ligar a popularização da música no rádio à política do período.",
  "Ouçam um samba da época e discutam que imagem do país ele passa.",
  "Governos e candidatos continuam disputando atenção nos meios de massa e nas redes.")

gravar()

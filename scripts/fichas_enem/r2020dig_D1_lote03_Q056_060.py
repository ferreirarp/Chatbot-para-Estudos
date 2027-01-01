#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Humanas, questões 56 a 60.

Letras resolvidas às cegas: 56 D, 57 A, 58 C, 59 D, 60 B; iguais ao banco e ao Descomplica.
"""
from r2020dig_D1_hum import *  # noqa: F401,F403

lote({"56": "decada-que-se-segue-ao-fim-da-guerra-constitui-praticamente-uma-continuacao-desta-com-acomodacao",
      "57": "principios-praticos-sao-subjetivos-ou-maximas-quando-condicao-e-considerada-pelo-sujeito-como-ve",
      "58": "associados-atividades-importantes-e-variadas-na-evolucao-das-sociedades-americanas-modernas-os-af",
      "59": "entenda-crise-na-ucrania-o-presidente-da-russia-vladimir-putin-e-dois-lideres-da-crimeia-assinar",
      "60": "equacao-desenvolvida-pelo-economista-robert-klitgaard-descreve-corrupcao-traduzindo-em-pala"})

q("56",
  "Pede-se **por que os eventos citados ajudaram regimes favoráveis à guerra** a subir ao poder. O texto fala em pessimismo, ruptura e crise de 1929. Pense no que essa sequência fez com a confiança no modo de governar então vigente.",
  "Depois da guerra vieram instabilidade, revolução, contestação colonial e, em 1929, uma grave crise econômica. Governos liberais pareceram incapazes de resolver os problemas, e muitas pessoas passaram a aceitar saídas autoritárias. Houve **perda de confiança nas democracias liberais**. Resposta **D**.",
  {"A": "O texto não trata de nascimentos, mortes ou distribuição da população.",
   "B": "A Revolução Soviética é citada como ruptura; nada indica que o período tenha dificultado a adesão ao socialismo.",
   "C": "Os regimes que levaram a um novo conflito não eram anarquistas: o anarquismo rejeita o próprio Estado.",
   "E": "O trecho não fala de exércitos nacionais como salvadores nem de perda de confiança neles."},
  "Quando um governo não resolve uma crise grave, o que as pessoas passam a questionar?",
  [c("História", FOR, "Os sistemas totalitários na Europa", "Crise do liberalismo entre as guerras"),
   c("História", FOR, "Geopolítica e conflitos entre os séculos", "Período entre guerras")],
  "relacionar a crise do entreguerras à ascensão de regimes autoritários.",
  "o texto liga a crise de 1929 ao começo da preparação para nova guerra.",
  "a relação com a crise das democracias não está escrita e precisa ser deduzida.",
  "A H13 pede analisar mudanças em processos de disputa pelo poder; aqui o passo decisivo é ligar a crise à perda de legitimidade do regime liberal.",
  "Montem uma linha do tempo com os eventos do texto e apontem o que cada um abalou.",
  "Crises econômicas continuam a ser acompanhadas de desconfiança nas instituições.")

q("57",
  "Pede-se **que ética o texto defende**. Compare os dois tipos de princípio: um vale só para a vontade de quem o adota, e o outro vale para a vontade de todo ser racional. Pense em qual deles serve de base moral.",
  "Kant separa a máxima, que é um princípio pessoal, do princípio objetivo, válido para **todo ser racional**. A moral se apoia no que pode valer para todos, como dever: é a **universalidade do dever**. Resposta **A**.",
  {"B": "Maximizar a utilidade é buscar o maior benefício possível; o texto não fala em resultados nem em benefícios.",
   "C": "O critério do trecho é a validade para a vontade de todos, e não o sentimento de cada um.",
   "D": "A justa medida é o equilíbrio entre excessos; nada no texto trata de equilíbrio.",
   "E": "Não há referência a Deus nem a mandamentos."},
  "Uma regra moral vale só para você ou para qualquer pessoa no seu lugar?",
  [c("Filosofia", FILO, "Ética e moral", "Imperativo moral em Kant")],
  "distinguir máximas de princípios universais na ética kantiana.",
  "o contraste entre os dois tipos de princípio está explícito.",
  "o vocabulário (subjetivo, objetivo, vontade) é abstrato.",
  "A H23 pede analisar a importância dos valores éticos; aqui o passo decisivo é reconhecer que o valor moral está no dever que vale para todos.",
  "Testem regras do cotidiano com a pergunta: daria certo se todos fizessem o mesmo?",
  "Discussões sobre direitos iguais para todos partem da ideia de princípios universais.",
  extra_prof="**Observação:** o trecho do banco diz \"ser natural\"; a ficha lê como ser dotado de razão, que é o sentido da distinção apresentada.")

q("58",
  "Pede-se **uma contribuição** dos africanos trazidos à força para o continente americano. O texto diz que eles participaram de atividades importantes e variadas e marcaram línguas, culturas e economias, sobretudo nas áreas de grande lavoura.",
  "O autor afirma que os africanos deixaram marca nas **economias** e estiveram em atividades importantes e variadas. Além da força de trabalho, trouxeram saberes de produção, como em lavouras e no trabalho com metais: a **introdução de técnicas produtivas**. Resposta **C**.",
  {"A": "O texto não fala dos povos indígenas nem do fim de sua escravização.",
   "B": "A influência africana foi forte justamente nas áreas de grande lavoura; o texto não aponta queda das monoculturas.",
   "D": "Sociedade estamental é a dividida em ordens fixas; o texto não diz que a diáspora tenha criado isso.",
   "E": "Capitanias hereditárias não são mencionadas no trecho."},
  "Que conhecimentos uma pessoa leva consigo quando é forçada a mudar de lugar?",
  [c("História", DIV, "História cultural dos povos africanos", "Diáspora africana nas Américas")],
  "reconhecer contribuições africanas para as economias americanas.",
  "o texto cita atividades importantes e marca nas economias.",
  "a palavra \"técnicas\" não aparece no trecho.",
  "A H26 pede identificar o processo de ocupação do meio físico; aqui o passo decisivo é ligar o trabalho e os saberes africanos à ocupação das áreas atlânticas.",
  "Pesquisem palavras, alimentos e técnicas de origem africana presentes na região da escola.",
  "O reconhecimento da contribuição africana é parte do ensino de história afro-brasileira.")

q("59",
  "Pede-se **a ideia que justificava** o acordo entre Rússia e Crimeia. O texto fala em referendo popular para separar-se da Ucrânia e em \"reunificação\" com a Rússia. Pense no que essa palavra supõe sobre a ligação entre os dois lados.",
  "Falar em **reunificação** supõe que a população da Crimeia se reconhece como parte do mesmo grupo que os russos, por laços como a língua e a história. O argumento apresentado é o da **identificação cultural**. Kiev e a comunidade internacional não aceitaram a votação. Resposta **D**.",
  {"A": "Espaço vital é a ideia de que um povo precisa conquistar mais território para sobreviver; o texto fala em votação e reunificação.",
   "B": "O acordo muda uma fronteira, mas não se apoia na ideia de respeitar um limite já existente.",
   "C": "Estrutura bipolar é um mundo dividido entre duas potências; não é a justificativa citada.",
   "E": "Autonomia econômica seria governar a própria economia; o texto não trata de economia."},
  "O que quer dizer \"reunificar\" dois povos?",
  [c("Geografia", FOR, "Conflitos político-culturais pós-Guerra Fria", "Anexação da Crimeia"),
   c("Geografia", GEOC, "Conceitos geográficos", "Território e identidade")],
  "identificar o argumento cultural usado em uma disputa territorial.",
  "a palavra reunificação aponta para um vínculo anterior.",
  "a alternativa sobre fronteira também se relaciona ao caso, mas não é uma justificativa.",
  "A H10 pede reconhecer a importância da participação da coletividade; aqui o passo decisivo é ver o referendo e a identidade alegada como base do acordo.",
  "Discutam a diferença entre a justificativa apresentada e o reconhecimento internacional do resultado.",
  "Disputas entre a Rússia e a Ucrânia continuam a afetar a política internacional.")

q("60",
  "Pede-se **o que o Texto II acrescenta** ao Texto I. O primeiro trata da corrupção no serviço público. O segundo define a corrupção como uma troca entre duas partes. Veja quem pode ser cada uma dessas partes.",
  "A fórmula do Texto I olha para dentro do Estado: monopólio, poder de decisão e controle no serviço público. O Texto II lembra que há **quem corrompe**, com interesses próprios, que pode estar **fora do Estado**. Resposta **B**.",
  {"A": "O Texto II não avalia se as leis brasileiras são suficientes.",
   "C": "Nada se diz sobre a honestidade do setor empresarial.",
   "D": "O texto cita a cultura de elites e massas como fator, sem diminuir a capacidade de mobilização da sociedade.",
   "E": "O Judiciário não é mencionado."},
  "Quantos lados uma troca precisa ter?",
  [c("Sociologia", SOCC, "Poder, Estado e cidadania", "Corrupção")],
  "comparar duas abordagens da corrupção e identificar o complemento.",
  "o Texto II começa definindo a corrupção como troca entre duas partes.",
  "o Texto II trata também de cultura e percepção, que não aparecem nas alternativas.",
  "A H4 pede comparar pontos de vista de diferentes fontes; aqui o passo decisivo é ver o que a definição de Bobbio e colaboradores soma à fórmula.",
  "Peçam exemplos de situações em que há quem oferece e quem aceita vantagem, dentro e fora do governo.",
  "O combate à corrupção envolve controlar tanto agentes públicos quanto privados.")

gravar()

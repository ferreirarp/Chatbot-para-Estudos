#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão
ASS = {
    111: "https://plataformaassaad.com.br/questao-111-caderno-azul-enem-2021-ppl/",
    113: "https://plataformaassaad.com.br/?p=19761",
    115: "https://plataformaassaad.com.br/?p=19766",
    116: "https://plataformaassaad.com.br/questao-116-caderno-azul-enem-2021-ppl/",
    117: "https://plataformaassaad.com.br/questao-117-caderno-azul-enem-2021-ppl/",
    120: "https://plataformaassaad.com.br/questao-120-caderno-azul-enem-2021-ppl/",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2021 PPL, caderno azul: resolução comentada (Plataforma Assaad)", u, "comentario")
AGF = "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2021-2.php"
AGQ = "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2021-2.php"
novo("agf21", "Física no ENEM PPL 2021: questões com resolução (Projeto Agatha Edu)", AGF, "comentario")
novo("agq21", "Química no ENEM PPL 2021: lista de questões (Projeto Agatha Edu)", AGQ, "comentario")
novo("ag_estq", "Questões sobre cálculo estequiométrico para o Enem (Projeto Agatha Edu)", "https://www.projetoagathaedu.com.br/questoes-enem/quimica/estequiometria.php", "comentario")
novo("ag_agua", "Questões sobre água e sais minerais (Projeto Agatha Edu)", "https://www.projetoagathaedu.com.br/questoes-enem/biologia/bioquimica/agua-e-sais-minerais.php", "comentario")

SEM = ("\n\n**Resolução publicada:** não encontrei resolução específica desta questão da reaplicação nas buscas; "
       "a resposta foi conferida por dois caminhos (descritos acima) e bate com o gabarito oficial.")


def fontes(n, *extra):
    return ((ASS[n],) if n in ASS else ()) + extra


F = {
    "111": mc(
        "A plaqueta de um **ferro elétrico** informa: **115 VCA** e **750 W**. Ele é usado, em média, **30 minutos por dia**, durante **30 dias**.\n\nA pergunta: qual o consumo mensal aproximado, em **kWh**?",
        "**1. Tempo de uso no mês:** 0,5 h/dia × 30 dias = **15 h**.\n\n**2. Energia = potência × tempo:** 750 W × 15 h = 11.250 Wh = **11,25 kWh** ≈ **11,3 kWh**. Resposta **D**.\n\nA tensão (115 V) não entra na conta: a potência já está dada.",
        {"A": "0,87 kWh fica perto de 115 × 0,25 h × 30 ÷ 1.000 = 0,86 kWh (tensão no lugar da potência e um quarto de hora por dia), mas não reproduzi exatamente o valor; de todo modo, é dez vezes menor que o consumo real.",
         "B": "1,73 kWh = 115 × 0,5 × 30 ÷ 1.000: usou a **tensão** (115) como se fosse a potência (conta conferida).",
         "C": "3,45 kWh = 115 × 30 ÷ 1.000: usou a tensão como potência e 1 hora por dia (conferido).",
         "E": "22,5 kWh = 750 × 30 ÷ 1.000: usou 1 hora por dia em vez de meia hora (conferido)."},
        "Energia (kWh) = potência (kW) × tempo (h). Converta 30 minutos para **0,5 h** e 750 W para **0,75 kW**.",
        [rec("ass111", "correta", "Plataforma Assaad"), rec("agf21", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Consumo mensal em kWh de um ferro elétrico")],
        "**Objetivo:** calcular consumo de energia a partir da potência nominal.\n\n**O que facilita:** conta direta.\n\n**O que dificulta:** a tensão na plaqueta (115 V) distrai: B e C saem de usá-la como potência; E esquece que são só 30 minutos (contas conferidas em Python). A origem de A (0,87) não foi reproduzida exatamente.\n\n**Dados do INEP:** H5 (dimensionar circuitos ou dispositivos elétricos de uso cotidiano); mediana (nota 610).",
        "Peça que cada aluno leia a plaqueta de um aparelho de casa, estime o tempo de uso e calcule o consumo mensal e o custo com a tarifa da conta de luz.",
        "Aparelhos que geram calor por efeito Joule (ferro, chuveiro, secador) estão entre os de maior consumo nas residências, como mostram as tabelas do Procel.",
        recp("agf21"),
        fontes(111, AGF)),
    "112": mc(
        "Uma bateria real tem **tensão nominal ℰ** e **resistência interna r**; ligada a um circuito, ela fornece uma **tensão efetiva V** menor. Para avaliar a carga, é preciso conhecer a **corrente i** que passa por uma resistência-teste **R** e a **tensão V** nos terminais.\n\nA pergunta: com um voltímetro, um amperímetro e a resistência R, qual é a montagem adequada?",
        "Regras de ligação dos medidores:\n\n- **amperímetro** em **série** com o elemento cuja corrente se quer medir (a corrente tem de passar por dentro dele);\n- **voltímetro** em **paralelo** com o trecho cuja tensão se quer medir.\n\nNa alternativa **A**, o voltímetro está em paralelo com os terminais da bateria (mede V) e o amperímetro está em série com R (mede i). Resposta **A**.",
        {"B": "R fica direto nos terminais e o amperímetro está em série com o voltímetro: como o voltímetro tem resistência muito alta, quase não passa corrente por esse ramo, e o amperímetro não mede a corrente de R.",
         "C": "Os medidores estão trocados: o amperímetro em paralelo com a bateria praticamente a põe em **curto-circuito**, e o voltímetro em série bloqueia a corrente em R.",
         "D": "Voltímetro em série com R e o amperímetro: a resistência enorme do voltímetro impede a corrente de circular; nada é medido corretamente.",
         "E": "O amperímetro está em paralelo com a bateria e com R: vira um caminho de resistência quase nula (curto-circuito)."},
        "Amperímetro: **em série** (a corrente passa por ele). Voltímetro: **em paralelo** (ele \"olha\" os dois lados).",
        [rec("agf21", "correta", "Projeto Agatha Edu")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Medidores elétricos", "Ligação de amperímetro em série e voltímetro em paralelo para testar bateria"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Bateria real com resistência interna")],
        "**Objetivo:** reconhecer a ligação correta de amperímetro e voltímetro.\n\n**O que facilita:** é uma regra fixa.\n\n**O que dificulta:** ler cinco desenhos de circuito com atenção a onde cada medidor está. Conferi por dois caminhos: pelas regras de ligação e pela análise de cada circuito errado (curto-circuito do amperímetro em paralelo em C e E; voltímetro em série bloqueando a corrente em B e D).\n\n**Dados do INEP:** H5; mediana (nota 650)." + SEM,
        "Com um multímetro barato, uma pilha e um resistor, monte as ligações certas na frente da turma (nunca o amperímetro em paralelo com a pilha). Mostre que a tensão medida cai quando a pilha está fraca.",
        "Testadores de bateria de carro fazem justamente isso: medem a tensão nos terminais enquanto a bateria fornece corrente a uma carga.",
        recp("agf21"),
        fontes(112, AGF)),
    "113": mc(
        "Um conjunto de **30 lâmpadas iguais** de enfeite é ligado em **120 V** e consome **4,5 A** no total. Ao retirar qualquer lâmpada, **um terço das demais** não acende.\n\nA pergunta: qual a potência nominal de **cada** lâmpada?",
        "**1. Como estão ligadas:** se tirar uma lâmpada apaga um terço do conjunto, as lâmpadas formam **3 ramos em paralelo**, cada um com **10 lâmpadas em série** (tirando uma, o ramo dela, com as outras 9, apaga: 9 de 29, cerca de um terço).\n\n**2. Cada lâmpada:** tensão = 120 ÷ 10 = **12 V**; corrente do ramo = 4,5 ÷ 3 = **1,5 A**. Potência = 12 × 1,5 = **18 W**.\n\n**Outro caminho:** potência total = 120 × 4,5 = 540 W; dividida entre 30 lâmpadas iguais = **18 W**. Resposta **B**.",
        {"A": "4 é 120 ÷ 30: a tensão por lâmpada se as 30 estivessem em série (em volts, não em watts). Conta conferida.",
         "C": "55 W fica perto de 540 ÷ 10 = 54 W (potência total dividida só pelas lâmpadas de um ramo), mas não é igual; não reproduzi exatamente esse valor.",
         "D": "180 W = 540 ÷ 3 é a potência de um **ramo inteiro** (10 lâmpadas), não de uma lâmpada (conferido).",
         "E": "540 W = 120 × 4,5 é a potência do **conjunto todo** (conferido)."},
        "Atalho: potência total = U × i. Se as 30 lâmpadas são iguais, cada uma fica com 1/30 do total.",
        [rec("ass113", "correta", "Plataforma Assaad"), rec("agf21", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Potência de cada lâmpada num pisca-pisca com ramos em série e paralelo"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Associação mista de lâmpadas")],
        "**Objetivo:** deduzir a associação a partir do comportamento do circuito e calcular potência.\n\n**O que facilita:** o atalho da potência total ÷ 30 dispensa entender a associação.\n\n**O que dificulta:** quem não usa o atalho precisa interpretar \"um terço das demais\". Distratores conferidos em Python: 540 (total), 180 (ramo), 4 (=120/30). C (55) não foi reproduzido exatamente.\n\n**Dados do INEP:** H6 (relacionar informações para compreender manuais de instalação ou utilização de aparelhos); difícil (nota 683).",
        "Leve um pisca-pisca de Natal velho, retire uma lâmpada e mostre quantas apagam. Peça que a turma desenhe o circuito a partir do que vê.",
        "Os cordões de luz de LED atuais seguem a mesma lógica de ramos em série, o que explica por que um trecho inteiro apaga quando um LED queima.",
        recp("agf21"),
        fontes(113, AGF)),
    "114": mc(
        "Para fazer **vinho de laranja**: mistura-se caldo de açúcar com suco de laranja; a mistura é **passada em panos** para reter impurezas; o líquido fica em garrafões tampados, em **repouso por semanas** (com troca de rolhas por cilindros de bambu).\n\nA pergunta: quais são o processo **físico** e o processo **químico** dessa fabricação?",
        "- **Processo físico:** passar a mistura em panos para reter as partículas sólidas é uma **filtração** (separa sólido de líquido sem criar substância nova).\n- **Processo químico:** no repouso, leveduras transformam o açúcar em **álcool (etanol) e gás carbônico**: é a **fermentação alcoólica**, que cria substâncias novas. (As rolhas trocadas por bambu deixam o CO₂ escapar.)\n\nResposta **C**.",
        {"A": "Não há fervura no processo, e decantação não é o que o pano faz.",
         "B": "Filtração está certa, mas decantação é um processo físico, não químico; o vinho só existe por causa da fermentação.",
         "D": "Os dois são processos de separação (físicos ou de sólido formado), e nenhum produz o álcool.",
         "E": "Fermentação está certa, mas passar em pano não é precipitação (formação de sólido numa solução); é filtração."},
        "Separar com pano = **filtrar**. Açúcar virando álcool = **fermentar**.",
        [rec("fermentacao", "correta"), rec("agq21", "enunciado", "Projeto Agatha Edu")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Filtração em pano na produção de vinho de laranja"),
         cl(QUI, "Compostos de Carbono", "Fermentação", "Fermentação alcoólica do açúcar")],
        "**Objetivo:** distinguir processo físico (separação) de processo químico (transformação).\n\n**O que facilita:** \"vinho\" lembra fermentação.\n\n**O que dificulta:** quase nada; a pergunta pede a ordem físico e químico. Conferi por dois caminhos: identificando cada etapa no texto e eliminando as alternativas em que o segundo termo não é transformação química.\n\n**Dados do INEP:** H25; facílima (nota 467)." + SEM,
        "Produza com a turma um fermento de pão ou um balão inflado por fermento com açúcar: o CO₂ que enche o balão é o mesmo gás que as rolhas de bambu deixam escapar.",
        "O vinho de laranja é uma bebida artesanal tradicional em partes de Minas Gerais e do Nordeste; o artigo da Química Nova na Escola usa esse saber popular para ensinar química.",
        recp("fermentacao", "cerveja"),
        fontes(114, AGQ)),
    "115": mc(
        "Os **sambaquis** são sítios arqueológicos formados principalmente por restos de **moluscos** (conchas). Aquecidos a altas temperaturas, sua substância principal se decompõe em **dois óxidos**: um sólido, que com água forma **Ca(OH)₂**, e um gasoso, que com água forma **H₂CO₃**.\n\nA pergunta: qual é a fórmula dessa substância principal?",
        "Trabalhe de trás para frente:\n\n- óxido sólido + água → Ca(OH)₂: o óxido é **CaO** (cal viva);\n- óxido gasoso + água → H₂CO₃: o óxido é **CO₂**.\n\nEntão a substância original é CaO + CO₂ = **CaCO₃** (carbonato de cálcio, o material das conchas): CaCO₃ → CaO + CO₂. Resposta **C**.",
        {"A": "CaO é o **produto** sólido da decomposição, não a substância de partida.",
         "B": "CaC₂ (carbeto de cálcio) não tem oxigênio; não poderia formar dois óxidos sozinho.",
         "D": "O bicarbonato de cálcio, Ca(HCO₃)₂, ao se decompor forma também **água**, ou seja, mais de dois compostos.",
         "E": "Ca(OH)HCO₃ também liberaria água na decomposição, além dos dois óxidos."},
        "Some os produtos: **CaO + CO₂ = ?** É o mesmo material do calcário e das conchas.",
        [rec("ass115", "correta", "Plataforma Assaad"), rec("agq21", "enunciado", "Projeto Agatha Edu")],
        [cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Decomposição térmica do CaCO₃ em CaO e CO₂"),
         cl(QUI, "Transformações Químicas", "Reações químicas", "Calcinação de conchas para obter cal")],
        "**Objetivo:** deduzir um reagente a partir dos produtos e de suas reações com água.\n\n**O que facilita:** a palavra \"conchas\" e o Ca(OH)₂ apontam para o cálcio.\n\n**O que dificulta:** CaO (A) é o óxido que o aluno reconhece primeiro e marca sem terminar o raciocínio; D e E pegam quem não confere a regra \"apenas dois compostos\".\n\n**Dados do INEP:** H10; mediana (nota 610).",
        "Mostre conchas, giz (CaCO₃) e cal. Pingue vinagre no giz e nas conchas: a efervescência é o CO₂ saindo, o mesmo gás da decomposição térmica.",
        "Os sambaquis do litoral de Santa Catarina e do Paraná estão entre os mais antigos registros humanos do Brasil, e muitos foram destruídos no passado justamente para produzir cal.",
        recp("ass115", "agq21"),
        fontes(115, AGQ)),
    "116": mc(
        "Pregos de ferro de **5,6 g** cada enferrujaram. A ferrugem é **Fe₂O₃·H₂O**, formada por:\n\n2 Fe + 3/2 O₂ + H₂O → Fe₂O₃·H₂O\n\nMassas molares: H = 1; O = 16; Fe = 56.\n\nA pergunta: que massa de ferrugem se forma quando **metade (50%)** de um prego se oxida?",
        "**1. Ferro oxidado:** metade de 5,6 g = **2,8 g** = 2,8 ÷ 56 = **0,05 mol de Fe**.\n\n**2. Proporção:** 2 mol de Fe → 1 mol de ferrugem; então 0,05 mol Fe → **0,025 mol** de ferrugem.\n\n**3. Massa molar da ferrugem:** 2·56 + 3·16 + 18 = **178 g/mol**.\n\n**4. Massa:** 0,025 × 178 = **4,45 g**. Resposta **A**.",
        {"B": "8,90 g é a ferrugem do prego **inteiro** (0,1 mol Fe → 0,05 mol × 178). Faltou usar só a metade (conta conferida).",
         "C": "17,80 g = 0,1 mol × 178: usou o prego inteiro e ainda a proporção 1:1, esquecendo o 2 na frente do Fe (conferido).",
         "D": "Não reproduzi a origem de 72 g. O valor é impossível: o prego inteiro (5,6 g de Fe) gera no máximo 8,9 g de ferrugem.",
         "E": "Também sem origem reproduzida (144 = 2 × 72); como em D, é muito mais que o máximo possível de 8,9 g."},
        "Use a **metade** do prego e não esqueça a proporção **2 Fe : 1 ferrugem**.",
        [rec("ass116", "correta", "Plataforma Assaad"), rec("ag_estq", "analise", "Projeto Agatha Edu")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Massa de ferrugem formada na oxidação de metade de um prego")],
        "**Objetivo:** fazer estequiometria com proporção 2:1 e massa molar de composto hidratado.\n\n**O que facilita:** números redondos (5,6/56 = 0,1).\n\n**O que dificulta:** três passos que o aluno pode esquecer: a metade, o coeficiente 2 e a água na massa molar. B e C conferidos em Python; 72 g e 144 g não têm origem reproduzida e são incompatíveis com o máximo de 8,9 g.\n\n**Dados do INEP:** H26 (avaliar implicações sociais, ambientais e econômicas da produção ou consumo de recursos); mediana (nota 657).",
        "Pergunte antes da conta: a ferrugem pesa mais ou menos que o ferro que a formou? (Mais, porque ganhou oxigênio e água.) Use isso para descartar alternativas impossíveis.",
        "A corrosão do aço custa ao Brasil bilhões de reais por ano em manutenção de pontes, navios e tubulações; galvanização e pintura são as defesas mais comuns.",
        recp("ass116", "ag_estq"),
        fontes(116, "https://www.projetoagathaedu.com.br/questoes-enem/quimica/estequiometria.php")),
    "117": mc(
        "Uma figura mostra as etapas de uma estação de tratamento de água: 1 captação; 2 floculação; 3 decantação; 4 filtração; 5 desinfecção; 6 alcalinização; 7 fluoretação; 8 distribuição. Propôs-se **eliminar a adição de hipoclorito de sódio** para economizar.\n\nA pergunta: qual seria a principal mudança na água que chega às casas?",
        "O **hipoclorito de sódio** (NaClO) é usado na etapa de **desinfecção**: ele libera cloro ativo que mata bactérias e outros microrganismos. Sem ele, a água sai limpa visualmente (a sujeira foi removida na floculação, decantação e filtração), mas com **mais bactérias**, inclusive causadoras de doenças. Resposta **E**.",
        {"A": "O cloro até costuma **dar** gosto à água; retirá-lo não faria aparecer gosto.",
         "B": "O mesmo vale para o cheiro: o cheiro de cloro é que deixaria de existir.",
         "C": "A turbidez é removida antes, na floculação, decantação e filtração, que continuariam acontecendo.",
         "D": "O pH é ajustado na alcalinização (etapa 6), que não foi retirada."},
        "Hipoclorito = **cloro** = etapa de **desinfecção**. O que a desinfecção elimina?",
        [rec("ass117", "correta", "Plataforma Assaad"), rec("ag_agua", "analise", "Projeto Agatha Edu")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição e tratamento de água", "Desinfecção com hipoclorito na estação de tratamento"),
         cl(BIO, "Ecologia e ciências ambientais", "Noções de saneamento básico", "Água sem cloração e contaminação bacteriana")],
        "**Objetivo:** relacionar cada etapa do tratamento de água à sua função.\n\n**O que facilita:** a figura numera as etapas.\n\n**O que dificulta:** saber que o hipoclorito é o agente da desinfecção (o nome não aparece na figura). Gosto e cheiro (A, B) atraem quem associa cloro ao sabor da água.\n\n**Dados do INEP:** H27; difícil (nota 719).",
        "Monte um quadro \"etapa × o que remove\" e peça à turma para dizer o que aconteceria sem cada etapa. Ligue a cloração à queda das doenças de veiculação hídrica no século XX.",
        "O Marco Legal do Saneamento prevê água tratada para 99% da população até 2033; hoje milhões de brasileiros ainda não recebem água tratada.",
        recp("ass117", "marco_saneamento", "fecal_oral"),
        fontes(117, "https://www.projetoagathaedu.com.br/questoes-enem/biologia/bioquimica/agua-e-sais-minerais.php")),
    "118": mc(
        "Um laboratório precisa **neutralizar** um resíduo de **ácido sulfúrico** antes do descarte. O técnico tem: CaO, K₂SO₄, NaHSO₄, CH₃CH₂OH e C₅H₉CONH₂.\n\nA pergunta: qual substância é adequada?",
        "Para neutralizar um **ácido**, é preciso uma substância de caráter **básico**. O **CaO** (cal viva, óxido de cálcio) é um **óxido básico**: reage com o ácido formando sal e água:\n\nCaO + H₂SO₄ → CaSO₄ + H₂O\n\nResposta **A**.",
        {"B": "K₂SO₄ é um sal neutro (de ácido forte e base forte): não consome o ácido.",
         "C": "NaHSO₄ (bissulfato de sódio) é um sal **ácido**: deixaria o resíduo ainda mais ácido.",
         "D": "O etanol não tem caráter básico relevante; só diluiria o ácido.",
         "E": "A amida tem caráter básico muito fraco, praticamente neutro; não é usada para neutralizar ácidos."},
        "Ácido se neutraliza com **base** ou **óxido básico** (óxido de metal alcalino ou alcalino-terroso).",
        [rec("agq21", "enunciado", "Projeto Agatha Edu")],
        [cl(QUI, "Água", "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Neutralização de ácido sulfúrico com óxido de cálcio"),
         cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Óxido básico, sal neutro e sal ácido")],
        "**Objetivo:** escolher um neutralizante pela classificação ácido-base das substâncias.\n\n**O que facilita:** CaO é o único óxido de metal da lista.\n\n**O que dificulta:** o NaHSO₄ tem sódio e pode parecer \"básico\" para quem não nota o H ionizável. Conferi por dois caminhos: classificando cada substância e escrevendo a reação de neutralização, que só fecha para o CaO.\n\n**Dados do INEP:** H19 (avaliar métodos, processos ou procedimentos das ciências naturais); mediana (nota 662)." + SEM,
        "Mostre a reação CaO + água → Ca(OH)₂ com indicador (fenolftaleína fica rosa) e depois adicione vinagre até descolorir. Discuta por que a cal é usada para corrigir solos ácidos.",
        "A cal e o calcário são usados para neutralizar efluentes ácidos industriais e para corrigir a acidez dos solos do Cerrado.",
        recp("agq21"),
        fontes(118, AGQ)),
    "119": mc(
        "Duas balanças: a **A** (de braços iguais) compara o corpo com **massas de referência**; a **B** (de plataforma) mede a **força de compressão** do corpo sobre ela. Calibradas na Terra, ambas marcam **5,0 kg** para um corpo.\n\nSituação 1: na **Lua** (g = 1,6 m/s²): A marca m₁ e B marca m₂.\nSituação 2: num **elevador subindo com aceleração** de 2 m/s²: A marca m₃ e B marca m₄.\n\nA pergunta: comparados a 5,0 kg, quais são os resultados?",
        "**Balança A (braços iguais):** a gravidade atua igualmente no corpo e nas massas de referência; se ela muda, muda nos dois pratos e o equilíbrio continua. Por isso **m₁ = 5,0 kg** e **m₃ = 5,0 kg**.\n\n**Balança B (plataforma):** mede a força normal e a converte em \"massa\" usando o g da Terra.\n- Na Lua, o peso é menor → **m₂ < 5,0 kg**.\n- No elevador acelerando para cima, a normal é N = m(g + a), maior que o peso → **m₄ > 5,0 kg**.\n\nResposta **A**.",
        {"B": "Supõe que nenhuma balança muda; mas a de plataforma mede força, que muda com a gravidade e com a aceleração.",
         "C": "Erra a balança A na Lua (ela compara massas e não muda) e erra a B no elevador (a normal aumenta).",
         "D": "Inverte as situações: na Lua a B muda; no elevador subindo acelerado a B marca **mais**, não menos, e a A não muda.",
         "E": "Troca o comportamento das balanças: quem muda é a de plataforma (B), não a de braços iguais (A)."},
        "A balança de pratos compara **massa com massa**; a de plataforma mede **força**. Qual delas \"sente\" a gravidade e a aceleração?",
        [rec("agf21", "correta", "Projeto Agatha Edu")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Leis de Newton", "Força normal num elevador acelerado e na Lua"),
         cl(FIS, "A Mecânica e o funcionamento do Universo", "Força peso", "Diferença entre massa e peso nas balanças de pratos e de plataforma")],
        "**Objetivo:** distinguir massa de peso e aplicar a 2ª lei de Newton no elevador.\n\n**O que facilita:** a descrição do funcionamento das balanças está no texto.\n\n**O que dificulta:** quatro comparações de uma vez; um erro em qualquer uma leva a outra alternativa. Conferi por dois caminhos: pelo raciocínio qualitativo acima e pelos números (na Lua, B marcaria 5 × 1,6/9,8 ≈ 0,8 kg; no elevador, 5 × (9,8 + 2)/9,8 ≈ 6,0 kg).\n\n**Dados do INEP:** H19; mediana (nota 648)." + SEM,
        "Leve uma balança de banheiro para um elevador (ou filme alguém fazendo isso) e observe a leitura na partida para cima e na parada. Compare com uma balança de pratos, que não mudaria.",
        "Astronautas na Estação Espacial não conseguem usar balanças comuns; usam aparelhos que medem a massa pela oscilação de uma mola, que depende só da inércia.",
        recp("agf21"),
        fontes(119, AGF)),
    "120": mc(
        "Num cruzamento a 90°, um **carro** colide com uma **van** de massa **duas vezes maior**. Depois do choque os dois seguem **grudados** a **45°** com as direções iniciais. A van vinha a **40 km/h**.\n\nA pergunta: qual era a velocidade do carro antes da colisão?",
        "Na colisão, a **quantidade de movimento (momento linear)** se conserva: p = massa × velocidade.\n\n- Antes: carro na horizontal, p = m·v; van na vertical, p = 2m·40 = 80m.\n- Depois: o conjunto segue a **45°**, o que significa que as componentes horizontal e vertical do momento são **iguais**.\n\nEntão m·v = 80m → **v = 80 km/h**. Resposta **E**.",
        {"A": "20 km/h sai de inverter a relação de massas (achar que o carro é o mais pesado): 2m·v = m·40 → v = 20.",
         "B": "20√2 ≈ 28 km/h não corresponde à conservação do momento; não reproduzi a origem desse valor.",
         "C": "40 km/h ignora as massas: seria o caso de veículos de mesma massa (aí o ângulo de 45° exigiria velocidades iguais).",
         "D": "40√2 ≈ 57 km/h é o módulo da soma de dois vetores de 40 perpendiculares; não reproduzi um raciocínio que leve a esse valor como velocidade do carro. A conservação do momento dá 80 km/h."},
        "45° significa que os momentos nas duas direções são **iguais**: (massa × velocidade) do carro = (massa × velocidade) da van.",
        [rec("ass120", "correta", "Plataforma Assaad"), rec("agf21", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Lei da conservação da quantidade de movimento (momento linear) e teorema do impulso", "Colisão perfeitamente inelástica em duas dimensões"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Operações básicas com vetores", "Componentes iguais de um vetor a 45°")],
        "**Objetivo:** aplicar a conservação do momento linear em duas dimensões.\n\n**O que facilita:** o ângulo de 45° evita trigonometria.\n\n**O que dificulta:** lembrar que o momento é vetor e usar as massas. Conferi A (20, massas invertidas) e C (40, massas ignoradas); B (20√2) e D (40√2) não tiveram origem reproduzida. A velocidade final do conjunto seria √(80² + 80²) ÷ 3 ≈ 37,7 km/h, que não está entre as opções.\n\n**Dados do INEP:** H20; difícil (nota 727).",
        "Desenhe os vetores de momento do carro e da van em escala (80m e 80m) e mostre que a soma aponta a 45°. Depois mude a massa da van e veja o ângulo mudar.",
        "Peritos de trânsito usam a conservação do momento linear, com as marcas de frenagem no asfalto, para estimar velocidades antes de colisões.",
        recp("agf21"),
        fontes(120, AGF)),
}

salvar(PROVA, F)

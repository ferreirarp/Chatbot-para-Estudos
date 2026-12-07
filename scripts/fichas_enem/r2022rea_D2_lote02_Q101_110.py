#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
ASS = "https://plataformaassaad.com.br/?p={p}"
AGQ = "https://projetoagathaedu.com.br/questoes-enem/resolucao-quimica/por-ano/2022-2.php"
AGF = "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2022-2.php"
AG104 = "https://projetoagathaedu.com.br/resolucao-fisica-2/corrente-eletrica/11-enem-ppl-carregadores-eletricos-sao-projetados-para-fornecerem-energia.php"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão (questão -> id do post)
PID = {101: 19210, 102: 19214, 103: 19213, 104: 19212, 105: 19211, 106: 19221, 107: 19222, 108: 19223, 109: 19225, 110: 19224}
for n, p in PID.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2022 PPL, dia 2: resolução comentada (Plataforma Assaad)", ASS.format(p=p), "comentario")
novo("agq22", "Química no ENEM PPL 2022: questões resolvidas (Projeto Agatha Edu)", AGQ, "comentario")
novo("agf22", "Física no ENEM PPL 2022: questões resolvidas (Projeto Agatha Edu)", AGF, "comentario")
novo("ag104", "ENEM PPL: carregadores elétricos, resolução (Projeto Agatha Edu)", AG104, "comentario")
novo("ag_celulas", "Processos celulares: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/citologia/processos-celulares.php", "comentario")
novo("ag_refr", "Refração e reflexão da luz: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/optica/reflexao-refracao.php", "comentario")
# leitura de apoio
novo("sel_sexual", "Seleção sexual (Prepara Enem)", "https://www.preparaenem.com/biologia/selecao-sexual.htm", "artigo")
novo("sel_sexual_ie", "Seleção sexual (InfoEscola)", "https://www.infoescola.com/biologia/selecao-sexual/", "artigo")
novo("ind_refr", "Índice de refração (Prepara Enem)", "https://www.preparaenem.com/fisica/indice-refracao.htm", "artigo")
novo("pops_leite", "Monitoramento de poluentes orgânicos persistentes em leite humano (Ministério do Meio Ambiente, PDF)", "https://www.gov.br/mma/pt-br/assuntos/meio-ambiente-urbano-recursos-hidricos-qualidade-ambiental/seguranca-quimica/repositorio/11-6-monitoramento-de-pops-em-leite-humano.pdf", "dados")
novo("fragmentacao_ex", "Fragmentação de hábitat: exercícios (InfoEscola)", "https://www.infoescola.com/biologia/fragmentacao-de-habitat/exercicios/", "artigo")


def fontes(n, *extra):
    return (ASS.format(p=PID[n]),) + extra


F = {
    "101": mc(
        "A **colchicina**, usada contra o câncer, bloqueia a divisão celular: ela atrapalha a montagem (polimerização) dos **microtúbulos**, que formam as **fibras do fuso**.\n\nA pergunta: como ela age no tratamento?",
        "Na mitose, as **fibras do fuso** (feitas de microtúbulos) prendem os cromossomos e os **puxam para os polos** da célula. Sem fuso, os cromossomos não se separam e a divisão para na metáfase. Células de tumor se dividem muito, então são as mais atingidas. A colchicina **desfaz/impede as fibras do fuso**, e por isso os cromossomos não se separam. Resposta **E**.",
        {"A": "A colchicina não age nas mitocôndrias nem na produção de ATP; o texto fala de microtúbulos.",
         "B": "Ela não bloqueia a síntese de proteínas; atua diretamente na montagem dos microtúbulos já formados por tubulina.",
         "C": "A condensação da cromatina não depende do fuso; acontece antes, na prófase.",
         "D": "Separar as **células-filhas** é a citocinese, que vem depois. O que o fuso faz é separar os **cromossomos**; essa é a etapa bloqueada."},
        "Fuso = \"cordas\" que puxam os **cromossomos**. Sem as cordas, os cromossomos ficam parados no meio da célula.",
        [rec("ass101", "correta", "Plataforma Assaad"), rec("ag_celulas", "analise", "Projeto Agatha Edu")],
        [cl(BIO, "Moléculas, células e tecidos", "Divisão celular", "Fuso mitótico e separação dos cromossomos; ação da colchicina"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Neoplasias e a influência de fatores ambientais", "Quimioterápicos que bloqueiam a mitose")],
        "**Objetivo:** relacionar a função do fuso mitótico ao efeito de um fármaco antimitótico.\n\n**O que facilita:** o texto já diz que a colchicina atua nos microtúbulos do fuso.\n\n**O que dificulta:** D é muito parecida com E; a diferença está em \"separação das células-filhas\" (citocinese) × \"separação dos cromossomos\". Essa sutileza explica o baixo acerto.\n\n**Dados do INEP:** H7 (selecionar testes de controle, parâmetros ou critérios para a comparação de materiais e produtos); dificílima.",
        "Monte as fases da mitose com barbante (fuso) e massinha (cromossomos). Depois \"aplique colchicina\" tirando os barbantes e pergunte em que fase a célula trava.",
        "A colchicina também é usada há séculos contra crises de gota e, em laboratório, para obter cariótipos: ela trava as células na metáfase, quando os cromossomos estão mais visíveis.",
        recp("ag_celulas"),
        fontes(101, "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/citologia/processos-celulares.php")),
    "102": mc(
        "A tabela traz a **entalpia de combustão** (energia liberada por mol queimado) de cinco combustíveis: carbono C (−394 kJ/mol), etino C₂H₂ (−1.300), propano C₃H₈ (−2.220), butano C₄H₁₀ (−2.878) e octano C₈H₁₈ (−5.471). Na queima completa, cada carbono vira um CO₂.\n\nA pergunta: qual libera **mais energia com menos CO₂**?",
        "O que importa é a **energia por mol de CO₂** produzido. Cada carbono da fórmula gera 1 mol de CO₂:\n- C: 394 ÷ 1 = 394 kJ por mol de CO₂;\n- C₂H₂: 1.300 ÷ 2 = 650;\n- C₃H₈: 2.220 ÷ 3 = **740**;\n- C₄H₁₀: 2.878 ÷ 4 ≈ 719,5;\n- C₈H₁₈: 5.471 ÷ 8 ≈ 683,9.\n\nO **propano** dá mais energia para cada CO₂ emitido. Resposta **C**.",
        {"A": "O carbono puro é o pior: só 394 kJ por mol de CO₂, porque não tem hidrogênio, que libera energia sem gerar CO₂.",
         "B": "O etino tem pouco hidrogênio por carbono: 650 kJ por mol de CO₂.",
         "D": "O butano chega perto (≈ 719,5 kJ por mol de CO₂), mas fica abaixo do propano (740).",
         "E": "O octano libera **mais energia por mol de combustível** (5.471 kJ), e é aí que muitos param. Mas ele gera 8 CO₂: ≈ 684 kJ por mol de CO₂."},
        "Quando a pergunta junta \"mais energia\" e \"menos CO₂\", divida uma pela outra: **energia ÷ número de carbonos**.",
        [rec("ass102", "correta", "Plataforma Assaad"), rec("agq22", "E", "Projeto Agatha Edu"), rec("efeito_estufa", "analise")],
        [cl(QUI, "Transformações Químicas e Energia", "Entalpia", "Energia de combustão por mol de CO₂ emitido"),
         cl(QUI, "Energias Químicas no Cotidiano", "Impactos ambientais de combustíveis fosseis", "Comparação de combustíveis pela emissão de CO₂")],
        "**Objetivo:** criar um critério (energia por CO₂) a partir de uma tabela de entalpias.\n\n**O que facilita:** as fórmulas mostram direto o número de carbonos.\n\n**O que dificulta:** a armadilha do maior valor absoluto (octano, E) e a proximidade entre propano (740) e butano (719,5), que exige fazer as contas (conferidas em Python).\n\n**Dados do INEP:** H26 (avaliar implicações sociais, ambientais e/ou econômicas na produção ou no consumo de recursos energéticos); difícil.",
        "Peça que os alunos calculem também a energia por **grama** de combustível. Compare as duas classificações e discuta qual critério interessa a quem paga o combustível e qual interessa ao clima.",
        "O gás de cozinha (GLP) é uma mistura de propano e butano; o gás natural (metano, com 1 carbono e 4 hidrogênios) emite ainda menos CO₂ por energia, por isso é chamado de combustível fóssil \"de transição\".",
        recp("efeito_estufa"),
        fontes(102, AGQ)),
    "103": mc(
        "Em muitas espécies, machos e fêmeas são bem diferentes (**dimorfismo sexual**). Exemplos: o pavão macho tem cauda vistosa; em outras espécies, os machos têm chifres, garras ou dentes maiores, usados em brigas por território e por fêmeas.\n\nA pergunta: por que esse padrão evolui?",
        "Essas características às vezes até atrapalham a sobrevivência (uma cauda enorme chama a atenção de predadores), mas aumentam as chances de o macho **se reproduzir**: ou porque as fêmeas preferem machos vistosos, ou porque o macho vence os rivais. Essa é a **seleção sexual**: favorece o **sucesso reprodutivo** dos machos com essas características, que as passam aos filhos. Resposta **D**.",
        {"A": "Deriva genética é mudança **ao acaso** nas frequências dos genes; não é direcional e não explica características ligadas à disputa por parceiros.",
         "B": "Não há base para dizer que as fêmeas sofrem menos pressão do ambiente; o texto fala de disputa por parceiros.",
         "C": "Isso apenas **repete** o que é dimorfismo (machos e fêmeas diferentes), sem explicar por que evoluiu.",
         "E": "Não há indicação de que o DNA dos machos sofra mais mutações; a seleção atua sobre a variação que existe."},
        "Característica que atrapalha a sobrevivência mas ajuda a conquistar parceiros → **seleção sexual**.",
        [rec("sel_sexual", "correta"), rec("deriva", "A"), rec("sel_sexual_ie", "dica"), rec("ass103", "analise", "Plataforma Assaad")],
        [cl(BIO, "Origem e evolução da vida", "A teoria evolutiva de Charles Darwin", "Seleção sexual e dimorfismo sexual"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Fundamentos genéticos da evolução", "Sucesso reprodutivo diferencial")],
        "**Objetivo:** explicar o dimorfismo sexual pela seleção sexual.\n\n**O que facilita:** o texto descreve disputa por fêmeas.\n\n**O que dificulta:** C parece correta por ser verdadeira, mas é só a definição, não a explicação; muitos alunos marcam a frase verdadeira sem checar se ela responde ao \"porque\".\n\n**Dados do INEP:** H16 (compreender o papel da evolução na produção de padrões e processos biológicos); difícil.",
        "Liste exemplos (pavão, leão, alce, ave-do-paraíso, besouro-rinoceronte) e peça que os alunos classifiquem: escolha pela fêmea ou combate entre machos? Discuta por que em cavalos-marinhos os papéis se invertem.",
        "Estudos com aves mostram que poluição sonora e luminosa nas cidades pode alterar o canto e as cores usados na corte, afetando a seleção sexual.",
        recp("sel_sexual", "selecao_natural", "deriva"),
        fontes(103)),
    "104": mc(
        "Um carregador tem **saída DC 5,0 V / 1.000 mA**. A bateria é de **1,5 V / 4.000 mAh** e está totalmente descarregada.\n\nA pergunta: usando a corrente máxima do carregador, quanto tempo leva a recarga, em horas?",
        "A unidade **mAh** (miliampère-hora) mede a **carga** da bateria: 4.000 mAh significa que ela fornece 4.000 mA durante 1 hora (ou 1.000 mA durante 4 horas).\n\nO carregador entrega **1.000 mA**. Então:\n\nt = carga ÷ corrente = 4.000 mAh ÷ 1.000 mA = **4 h**. Resposta **C**.\n\n(A corrente de **entrada**, 200 mA, é a que o carregador puxa da tomada; não é a que chega à bateria.)",
        {"A": "1/6 h sai de dividir a corrente pela energia da bateria (1 A ÷ 6 Wh): a razão está invertida e mistura grandezas.",
         "B": "5/6 h = 5 W ÷ 6 Wh: compara potência do carregador (5 V × 1 A) com energia da bateria (1,5 V × 4 Ah), mas com a divisão invertida.",
         "D": "6 sai de multiplicar 1,5 V × 4 Ah = 6 Wh e tratar esse número como horas (ou dividir por 1 A); mistura energia com carga.",
         "E": "8 h seria o tempo com corrente de 500 mA, metade da saída. Não identificamos um erro comum, com os dados do enunciado, que leve exatamente a 8."},
        "**mAh ÷ mA = h.** Quando a bateria vem em mAh, basta dividir pela corrente que o carregador fornece.",
        [rec("ass104", "correta", "Plataforma Assaad"), rec("ag104", "B", "Projeto Agatha Edu")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Carga elétrica e corrente elétrica", "Carga em mAh e tempo de recarga: t = Q/i"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Leitura das especificações de carregador e bateria")],
        "**Objetivo:** interpretar mAh como carga e calcular tempo pela definição de corrente (i = Q/t).\n\n**O que facilita:** a conta final é uma divisão simples.\n\n**O que dificulta:** o excesso de dados (tensões, frequência, corrente de entrada). Quem tenta usar energia (Wh) chega a 1,2 h, que não está nas alternativas, e se perde; B, D e A saem de misturar energia e carga (contas conferidas).\n\n**Observação:** o gabarito considera a carga (mAh), sem perdas no carregamento; na prática, recargas levam um pouco mais.\n\n**Dados do INEP:** H6 (relacionar informações para compreender manuais de instalação ou utilização de aparelhos); difícil.",
        "Peça que os alunos tragam a etiqueta do carregador e a capacidade da bateria do celular (em mAh) e estimem o tempo de carga. Comparem com o tempo real e discutam por que demora mais (perdas, carga mais lenta no fim).",
        "Carregadores rápidos aumentam a corrente (e às vezes a tensão) para encher a bateria em menos tempo; por isso trazem especificações como 3 A ou 20 W na etiqueta.",
        recp("ag104"),
        fontes(104, AG104)),
    "105": mc(
        "Uma lâmpada de **40 Ω** é ligada a quatro pilhas de 1,5 V em série. Dois multímetros aparecem na foto: o **multímetro 2** está ligado **nas duas pontas da lâmpada** e marca **5,62**; o **multímetro 1** está **no meio do fio**, entre as pilhas e a lâmpada, mas desligado.\n\nA pergunta: ao ligar o multímetro 1, que grandeza e que valor ele mostra?",
        "**Qual grandeza:** pela foto, o multímetro 1 está **em série** (a corrente passa por dentro dele), então funciona como **amperímetro** e mede corrente. O multímetro 2 está **em paralelo** com a lâmpada, então mede a **tensão** nela: 5,62 V.\n\n**Qual valor:** pela lei de Ohm, i = U ÷ R = 5,62 ÷ 40 ≈ **0,14 A**. Resposta **A**.\n\n(A tensão na lâmpada é menor que 4 × 1,5 = 6 V porque as pilhas reais têm resistência interna.)",
        {"B": "0,15 A = 6 V ÷ 40 Ω: usa a tensão **nominal** das pilhas em vez da tensão medida na lâmpada (5,62 V).",
         "C": "0,29 é cerca do dobro da corrente real; com os dados do circuito não há como chegar a esse valor por um erro simples (seria preciso uma resistência de uns 20 Ω).",
         "D": "O valor 0,14 está certo, mas o multímetro 1 está em série: ele mede **corrente**, não tensão.",
         "E": "225 ≈ 5,62 × 40: multiplica tensão por resistência (a lei de Ohm invertida) e ainda erra a grandeza."},
        "Amperímetro vai **em série** (no caminho da corrente); voltímetro vai **em paralelo** (nas duas pontas do componente).",
        [rec("ass105", "correta", "Plataforma Assaad"), rec("agf22", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Medidores elétricos", "Amperímetro em série e voltímetro em paralelo num circuito real"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Corrente pela tensão medida na lâmpada: i = U/R")],
        "**Objetivo:** reconhecer, numa foto, a ligação de medidores e aplicar a lei de Ohm.\n\n**O que facilita:** a conta é uma divisão.\n\n**O que dificulta:** ler a foto para ver quem está em série e quem está em paralelo; usar 6 V em vez de 5,62 V (B, conferido) é tentador.\n\n**Dados do INEP:** H6 (relacionar informações para compreender manuais de instalação ou utilização de aparelhos); dificílima.",
        "Se a escola tiver multímetro, monte o circuito da foto. Meça a tensão das pilhas soltas e depois ligadas à lâmpada: a queda mostra a resistência interna, ideia que explica os 5,62 V.",
        "Multímetros baratos são ferramentas comuns de eletricistas e técnicos; saber ligar como amperímetro (em série) evita queimar o fusível do aparelho, erro frequente de iniciantes.",
        recp("agf22"),
        fontes(105, AGF)),
    "106": mc(
        "Solo ácido tem pH baixo e prejudica a lavoura. Para corrigir, usa-se uma substância que, na água, libere íons **OH⁻**. O agricultor tem: I – KCl; II – MgO; III – NH₄Br; IV – AlCl₃; V – P₂O₅.\n\nA pergunta: qual delas ele deve usar?",
        "O **MgO** é um **óxido básico** (óxido de metal). Com água, forma hidróxido:\n\nMgO + H₂O → Mg(OH)₂ → Mg²⁺ + 2 OH⁻\n\nOs OH⁻ neutralizam os H₃O⁺ do solo e o pH sobe. Resposta **II**, letra **B**.",
        {"A": "KCl vem de ácido forte (HCl) e base forte (KOH): é um sal **neutro**, não muda o pH (é usado como adubo de potássio).",
         "C": "NH₄Br vem de base fraca (NH₃) e ácido forte (HBr): o NH₄⁺ libera H⁺ e o sal é **ácido**; pioraria o solo.",
         "D": "AlCl₃ é um sal de caráter **ácido** (o Al³⁺ hidrolisa liberando H⁺); além disso, o alumínio é tóxico às raízes em solo ácido.",
         "E": "P₂O₅ é um **óxido ácido** (de não metal): com água forma ácido fosfórico e baixa ainda mais o pH."},
        "Óxido de **metal** → básico; óxido de **não metal** → ácido. Para sal, pense de quais ácido e base ele \"veio\": manda o mais forte.",
        [rec("ass106", "correta", "Plataforma Assaad"), rec("agq22", "analise", "Projeto Agatha Edu")],
        [cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Óxido básico (MgO) na correção da acidez do solo"),
         cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Caráter ácido, básico ou neutro de sais por hidrólise")],
        "**Objetivo:** classificar óxidos e sais pelo efeito no pH.\n\n**O que facilita:** o enunciado explica que se quer liberar OH⁻.\n\n**O que dificulta:** exige saber hidrólise de sais (NH₄Br, AlCl₃) e o caráter dos óxidos; quem não domina pode escolher KCl (adubo conhecido).\n\n**Dados do INEP:** H2 (associar a solução de problemas de comunicação, transporte, saúde ou outro com o correspondente desenvolvimento científico e tecnológico); difícil.",
        "Teste com papel indicador ou extrato de repolho roxo soluções de sal de cozinha, bicarbonato, vinagre e leite de magnésia (Mg(OH)₂). Relacione com a calagem do solo.",
        "No Brasil, a correção de solos ácidos (calagem) com calcário é prática comum, especialmente no Cerrado; foi uma das bases da expansão agrícola na região.",
        recp("agq22"),
        fontes(106, AGQ)),
    "107": mc(
        "Um laser atravessa uma **janela de vidro** de faces paralelas, entrando de forma inclinada. O vidro tem índice de refração **maior** que o do ar. Nas figuras, a linha tracejada mostra o caminho sem refração e a linha cheia, o caminho real.\n\nA pergunta: qual figura mostra a trajetória correta?",
        "**1. Entrando no vidro (ar → vidro):** o raio passa para um meio de índice **maior**, fica mais lento e se **aproxima da normal** (a normal aqui é horizontal, perpendicular à face). Ou seja, dentro do vidro o raio fica **menos inclinado** que a linha tracejada.\n\n**2. Saindo do vidro (vidro → ar):** acontece o contrário: o raio se **afasta da normal** e volta à inclinação original.\n\n**3. Resultado:** como as faces são paralelas, o raio sai **paralelo à linha tracejada**, só deslocado para o lado. A figura **A** mostra exatamente isso.",
        {"B": "Desvia certo na entrada, mas não desvia na saída: o raio sai do vidro com a inclinação de dentro, o que não acontece.",
         "C": "Na saída, o raio se inclina demais e cruza a direção original; com faces paralelas, ele deveria sair paralelo ao raio de entrada.",
         "D": "Dentro do vidro o raio fica **mais** inclinado que a tracejada, como se se afastasse da normal ao entrar no meio mais refringente.",
         "E": "Também se afasta da normal ao entrar no vidro (o contrário do correto), e a saída não fica paralela à entrada."},
        "Entrou em meio de índice maior → **aproxima** da normal. Lâmina de faces paralelas → raio sai **paralelo** ao que entrou.",
        [rec("ind_refr", "correta"), rec("ass107", "analise", "Plataforma Assaad"), rec("ag_refr", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Reflexão e refração", "Lâmina de faces paralelas: desvio lateral sem mudança de direção")],
        "**Objetivo:** aplicar a lei da refração qualitativamente a uma lâmina de faces paralelas.\n\n**O que facilita:** as figuras trazem a referência tracejada.\n\n**O que dificulta:** lembrar que a normal é perpendicular à **face** (aqui, horizontal) e analisar as duas interfaces; B e C acertam a entrada e erram a saída.\n\n**Dados do INEP:** H22 (compreender fenômenos decorrentes da interação entre a radiação e a matéria); difícil.",
        "Use um laser de apontador e um bloco de acrílico ou um copo de vidro grosso com faces planas. Marque no papel o raio de entrada e o de saída e mostre que são paralelos.",
        "O deslocamento lateral causado por vidros grossos é levado em conta em instrumentos ópticos e em vitrines; janelas de vidro duplo podem gerar pequenas distorções e reflexos duplos pelo mesmo motivo.",
        recp("ind_refr"),
        fontes(107, AGF)),
    "108": mc(
        "O leite materno (após sete meses do parto) é rico em **lipídeos** (gorduras). Uma mãe ingere alimentos contaminados com cinco pesticidas. A tabela dá a **solubilidade em água**: atrazina 35-70 ppm; DDT 0,0034 ppm; HCB 0,0062 ppm; malation 145 ppm; paration 24 ppm.\n\nA pergunta: qual pesticida passa ao bebê em **maior proporção**?",
        "Gordura é **apolar**; uma substância que se mistura pouco com água (muito apolar) tende a se dissolver bem em gordura (\"semelhante dissolve semelhante\"). Então o pesticida que mais vai para o leite gorduroso é o **menos solúvel em água**: o **DDT** (0,0034 ppm), menor valor da tabela. A estrutura confirma: anéis aromáticos e cloros, sem grupos polares. Resposta **B**.",
        {"A": "A atrazina é bem mais solúvel em água (35-70 ppm) e tem átomos de N e um grupo N–H que interagem com a água.",
         "C": "O HCB também é muito apolar (0,0062 ppm) e é a armadilha: mas sua solubilidade em água é quase o **dobro** da do DDT, então o DDT é o mais lipossolúvel.",
         "D": "O malation é o mais solúvel em água da tabela (145 ppm): é o que **menos** iria para a gordura.",
         "E": "O paration (24 ppm) tem grupos polares (nitro, fosfato) e é bem mais solúvel em água que o DDT."},
        "Meio gorduroso → ganha o **mais apolar**. Na tabela, procure a **menor** solubilidade em água.",
        [rec("ass108", "correta", "Plataforma Assaad"), rec("bioacumulacao", "analise"), rec("pops_leite", "dica")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Pesticidas apolares se acumulam em meio lipídico (leite materno)"),
         cl(QUI, "Água", "Solubilidade", "Solubilidade em água como indicador de lipossolubilidade")],
        "**Objetivo:** usar dados de solubilidade para prever onde uma substância se acumula.\n\n**O que facilita:** a tabela traz o critério pronto.\n\n**O que dificulta:** relacionar \"leite rico em lipídeos\" a \"menos solúvel em água\" e comparar números pequenos em notação decimal (0,0034 × 0,0062).\n\n**Dados do INEP:** H24 (utilizar códigos e nomenclatura da química para caracterizar materiais, substâncias ou transformações químicas); difícil.",
        "Misture água, óleo e um pouco de corante solúvel em óleo (como urucum ou páprica). O corante vai para o óleo: é o mesmo comportamento do DDT no leite.",
        "O DDT é proibido no Brasil desde 2009, mas, por ser persistente e lipossolúvel, ainda é encontrado em amostras de leite humano; o Ministério do Meio Ambiente mantém monitoramento desses poluentes.",
        recp("bioacumulacao", "magnificacao", "pops_leite", "lei_ddt"),
        fontes(108)),
    "109": mc(
        "Estradas, cidades e lavouras dividem as florestas em pedaços (**fragmentação**). Nas bordas desses pedaços, o ar fica mais **seco**, e aumentam **luz, temperatura e vento**: é o **efeito de borda**.\n\nA pergunta: quais espécies de plantas são diretamente prejudicadas?",
        "O interior da floresta madura é sombreado, úmido e estável. As espécies que vivem ali, típicas da **comunidade clímax** (estágio final da sucessão), são adaptadas a essas condições e toleram mal sol forte, calor e secura. Já as espécies **pioneiras** gostam de luz e até se beneficiam da borda. Resposta **D**.",
        {"A": "Espécies exóticas, muitas vezes oportunistas, costumam **se beneficiar** das bordas abertas e perturbadas.",
         "B": "Plantas polinizadas pelo vento não dependem de condições de sombra; o vento maior na borda nem as prejudica.",
         "C": "Baixa dispersão é um problema para a fragmentação em geral (as sementes não chegam a outros fragmentos), mas não é o efeito **direto** das mudanças de luz, umidade e temperatura.",
         "E": "\"Grande área de vida\" é conceito usado para **animais** que precisam percorrer grandes territórios, não para plantas."},
        "Borda = mais sol, calor, vento e secura. Quem sofre é quem precisa de **sombra e umidade**: as espécies do interior, de comunidade clímax.",
        [rec("climax", "correta"), rec("sucessao", "dica"), rec("ass109", "analise", "Plataforma Assaad"), rec("fragmentacao_ex", "analise", "InfoEscola")],
        [cl(BIO, "Ecologia e ciências ambientais", "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Efeito de borda prejudica espécies de comunidade clímax"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Fragmentação de hábitat e efeito de borda")],
        "**Objetivo:** relacionar as mudanças microclimáticas da borda às espécies de clímax.\n\n**O que facilita:** o texto descreve o efeito de borda.\n\n**O que dificulta:** ligar o efeito de borda ao conceito de sucessão (pioneiras × clímax), que não aparece no texto; C e E são ideias reais de fragmentação e confundem.\n\n**Dados do INEP:** H12 (avaliar impactos em ambientes naturais decorrentes de atividades sociais ou econômicas); dificílima.",
        "Se houver uma mata perto da escola, meça com um termômetro a temperatura e observe a umidade na borda e alguns metros para dentro. Sem mata, use imagens de satélite para mostrar fragmentos e calcular quanto da área é \"borda\".",
        "Estudos na Amazônia e na Mata Atlântica mostram que fragmentos pequenos perdem árvores grandes nas bordas; corredores ecológicos e unidades de conservação maiores reduzem esse efeito.",
        recp("climax", "sucessao", "corredor_serra_mar"),
        fontes(109)),
    "110": mc(
        "Um resíduo industrial contém **fenol, ácido acético, anilina e acetona**, dissolvidos em éter. Ele passa por três extrações seguidas: com **NaHCO₃** (base fraca), depois **NaOH** (base forte) e depois **HCl** (ácido). A cada etapa, uma fração aquosa é separada.\n\nA pergunta: o que está nas frações aquosas **II** e **III**?",
        "A ideia é transformar cada componente em **sal** (íon), que passa da camada de éter para a água:\n- **NaHCO₃**: só reage com ácido relativamente forte → o **ácido acético** vai para a fração aquosa I;\n- **NaOH**: base forte, reage com o ácido fraco que sobrou, o **fenol** (vira fenóxido) → fração aquosa **II**;\n- **HCl**: reage com a base que sobrou, a **anilina** (amina, vira sal de anilínio) → fração aquosa **III**;\n- a **acetona**, que não é ácida nem básica, fica na fração etérea final.\n\nResposta: fenol e anilina, **A**.",
        {"B": "A acetona não reage com HCl (não é básica), então não seria levada para a fração aquosa III.",
         "C": "A anilina é **base**: não reage com NaOH, então não vai para a fração II.",
         "D": "O ácido acético já saiu na primeira extração, com NaHCO₃; não sobra para a fração II.",
         "E": "Ácido acético sai na fração I, e a acetona não é extraída pelo HCl."},
        "Ácido carboxílico reage até com bicarbonato; fenol só com base forte; amina com ácido. Cetona é \"neutra\" e fica no solvente orgânico.",
        [rec("ass110", "correta", "Plataforma Assaad"), rec("agq22", "analise", "Projeto Agatha Edu")],
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Acidez e basicidade de ácido carboxílico, fenol e amina"),
         cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Extração ácido-base com funil de separação")],
        "**Objetivo:** prever o comportamento ácido-base de funções orgânicas numa extração.\n\n**O que facilita:** as estruturas estão desenhadas.\n\n**O que dificulta:** é preciso saber a ordem de acidez (ácido carboxílico > fenol) e que o NaHCO₃ não reage com fenol; a questão teve um dos menores índices de acerto da prova.\n\n**Dados do INEP:** H8 (identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais); classificada como \"impossível\", o nível mais difícil da escala.",
        "Desenhe o fluxograma no quadro e peça que os alunos \"sigam\" cada substância com uma cor diferente. Depois troque a ordem dos reagentes e pergunte o que muda.",
        "A extração ácido-base é usada na indústria farmacêutica para purificar princípios ativos e em laboratórios forenses para separar drogas de outras substâncias de uma amostra.",
        recp("agq22"),
        fontes(110, AGQ)),
}

salvar(PROVA, F)

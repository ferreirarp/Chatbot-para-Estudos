#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 1º dia (caderno 3): fichas das questões 81 a 90 (Natureza)."""
from base import cl, mc, salvar
from r2014rea_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
# 89: a página do Descomplica apareceu com a letra A, embora a explicação aponte o nitrato de amônio
# (C no gabarito oficial); por isso fica só a Assaad, que indica C.
registrar("81", "determinado-bioma-brasileiro-apresenta-vegetacao-conhecida-por-perder-folhas-e-ficar-apenas/", AS + "27501")
registrar("82", "figura-apresenta-comparacao-dos-gastos-de-tres-tipos-de-lampadas-residenciais-de-mesmo-brilho/", AS + "27546")
registrar("83", "o-bisfenol-e-um-composto-que-serve-de-materia-prima-para-fabricacao-de-polimeros-utilizados/", AS + "27548")
registrar("84", "o-cobre-muito-utilizado-em-fios-da-rede-eletrica-e-com-consideravel-valor-de-mercado/", AS + "27552")
registrar("85", "formacao-de-estalactites-depende-da-reversibilidade-de-uma-reacao-quimica-o-carbonato-de-calcio/", AS + "27556")
registrar("86", "em-um-experimento-foram-separados-tres-recipientes-b-e-c-contendo-200-ml-de-liquidos-distintos/", AS + "27566")
registrar("87", "os-efeitos-exercicio-fisico-na-reducao-de-doencas-cardiovasculares-sao-bem-conhecidos-aumentando/", AS + "27575")
registrar("88", "escolha-de-uma-determinada-substancia-para-ser-utilizada-como-combustivel-passa-pela-analise/", AS + "27581")
registrar("89", None, AS + "27585")
registrar("90", "eutrofizacao-e-um-dos-fenomenos-responsaveis-pela-mortalidade-de-parte-das-especies-aquaticas/", AS + "27587")

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
ELE = "Fenômenos Elétricos e Magnéticos"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
MAT = "Materiais, suas propriedades e usos"
REPR = "Representação das transformações químicas"
EQ = "Transformação Química e Equilíbrio"
TQE = "Transformações Químicas e Energia"
QAMB = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
ECO = "Ecologia e ciências ambientais"
QV = "Qualidade de vida das populações humanas"
PROB = "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar"

F = {
    "81": mc(
        "Um bioma brasileiro tem vegetação que **perde as folhas** e fica só com galhos esbranquiçados durante até **nove meses de seca**. As plantas acumulam água no caule e na raiz e têm folhas pequenas, que em algumas espécies viram **espinhos**.\n\nA pergunta: que região fitogeográfica brasileira tem plantas assim?",
        "Seca longa, plantas que **perdem as folhas** (caducifólias), caules que **guardam água** (como nos cactos) e folhas transformadas em **espinhos**, que reduzem a perda de água: tudo isso descreve a **Caatinga**, do semiárido nordestino. O nome vem do tupi e costuma ser traduzido como \"mata branca\", pelo aspecto dos galhos na seca. Resposta **C**.",
        {"A": "O Cerrado tem seca de alguns meses e árvores de casca grossa e galhos tortos, mas não a seca de até nove meses descrita.",
         "B": "O Pantanal é uma planície que alaga em parte do ano; suas plantas não são adaptadas a seca longa.",
         "D": "A Mata Atlântica é úmida o ano todo na maior parte de sua área.",
         "E": "A Floresta Amazônica é quente e chuvosa, com árvores de folhas largas e sempre verdes."},
        "Qual região do Brasil tem a seca mais longa? Que planta com espinhos e caule que guarda água é típica de lá?",
        recs("81"),
        [cl(BIO, ECO, "Biomas brasileiros", "Caatinga: adaptações das plantas à seca")],
        prof("81",
             "reconhecer a Caatinga pelas adaptações da vegetação à seca prolongada.",
             "espinhos, caule que guarda água e seca longa são marcas clássicas da Caatinga.",
             "A atrai quem associa o Cerrado à seca e à vegetação de aspecto seco."),
        "Mostre fotos da Caatinga na seca e na chuva e peça que a turma explique a mudança usando as adaptações citadas no texto.",
        "A Caatinga é o único bioma exclusivamente brasileiro e tem áreas em processo de desertificação.",
        recsp("81"),
        fontes("81")),
    "82": mc(
        "Tabela com os gastos de três lâmpadas de mesmo brilho em cinco anos (dez lâmpadas acesas 6 h por dia, R$ 0,30 por kWh):\n\n- **Incandescente:** compra R$ 60,00; 60 W; 6 480 kWh; 110 trocas; energia R$ 1 944,00; trocas R$ 330,00.\n- **Fluorescente compacta:** compra R$ 360,00; 16 W; 1 728 kWh; 20 trocas; energia R$ 518,40; trocas R$ 360,00.\n- **LED:** compra R$ 2 800,00; 8 W; 864 kWh; zero trocas; energia R$ 259,20; trocas zero.\n\nA pergunta: quais são, respectivamente, a lâmpada mais eficiente em energia, a mais viável economicamente e a de maior vida útil?",
        "1) **Mais eficiente em energia:** com o mesmo brilho, a que usa **menor potência**, a **LED** (8 W).\n2) **Mais viável economicamente:** somando compra, energia e trocas nos cinco anos:\n- incandescente: 60 + 1 944 + 330 = R$ 2 334,00;\n- fluorescente: 360 + 518,40 + 360 = **R$ 1 238,40**;\n- LED: 2 800 + 259,20 = R$ 3 059,20.\nA mais barata é a **fluorescente compacta**.\n3) **Maior vida útil:** a **LED**, que não precisou de nenhuma troca.\nResposta **B**.",
        {"A": "A fluorescente gasta o dobro de potência da LED (16 W contra 8 W), então não é a mais eficiente; e a LED não é a mais barata no total.",
         "C": "A incandescente é a mais cara no total por causa do consumo de energia.",
         "D": "A incandescente não é a mais viável, e a fluorescente não tem a maior vida útil (foi trocada 20 vezes).",
         "E": "A fluorescente não é a mais eficiente em energia; a LED usa metade da potência."},
        "Para \"viável economicamente\", some todos os gastos de cada lâmpada nos cinco anos, inclusive o preço de compra.",
        recs("82"),
        [cl(FIS, ELE, "Potência e consumo de energia em dispositivos elétricos", "Comparação de lâmpadas incandescente, fluorescente e LED")],
        prof("82",
             "comparar lâmpadas por potência, custo total e número de trocas a partir de uma tabela.",
             "a tabela já traz os gastos; basta somar e comparar.",
             "A atrai quem acha que a LED é a melhor em tudo, sem somar o preço de compra."),
        "Peça que a turma refaça a tabela com preços atuais de lâmpadas e da energia na sua cidade e veja se a conclusão muda.",
        "O preço das lâmpadas LED caiu muito depois de 2014, e a venda de incandescentes comuns foi proibida no Brasil a partir de 2016 por regras de eficiência energética.",
        recsp("82"),
        fontes("82")),
    "83": mc(
        "O **bisfenol-A** (228 g/mol) é feito pela reação de **propanona** (58 g/mol) com **fenol** (94 g/mol): **2 fenol + 1 propanona → 1 bisfenol-A + água**. Reagiram **580 g de propanona** com **3 760 g de fenol**, e se obtiveram **1,14 kg de bisfenol-A**.\n\nA pergunta: qual foi o rendimento real do processo?",
        "1) Quantidades: propanona 580 ÷ 58 = **10 mol**; fenol 3 760 ÷ 94 = **40 mol**.\n2) Reagente limitante: 10 mol de propanona precisam de só 20 mol de fenol, então sobra fenol. A **propanona limita**.\n3) Máximo teórico: 10 mol de bisfenol-A = 10 × 228 = **2 280 g**.\n4) Rendimento: 1 140 ÷ 2 280 = 0,5 = **50%**. Resposta **E**.",
        {"A": "0,025% junta dois erros: toma o fenol como limitante (25%) e mistura kg com g no rendimento.",
         "B": "0,05% sai de dividir 1,14 (em kg) por 2 280 (em g), sem converter as unidades.",
         "C": "12,5% sai de supor 1 mol de bisfenol-A para cada mol de fenol (40 mol, ou 9 120 g).",
         "D": "25% toma o fenol como limitante (40 ÷ 2 = 20 mol, ou 4 560 g), mas quem limita é a propanona."},
        "Quantos mols de cada reagente há? Com a proporção 2 fenol : 1 propanona, qual deles acaba primeiro?",
        recs("83"),
        [cl(QUI, REPR, "Cálculos estequiométricos", "Reagente limitante e rendimento na síntese do bisfenol-A"),
         cl(QUI, QAMB, "Química na agricultura e na saúde", "Bisfenol-A em embalagens e saúde")],
        prof("83",
             "identificar o reagente limitante e calcular o rendimento da síntese do bisfenol-A.",
             "as massas foram escolhidas para dar números inteiros de mols.",
             "D atrai quem não verifica qual reagente limita e usa o fenol."),
        "Peça que a turma refaça a conta supondo 2 320 g de fenol e veja quando o fenol passa a ser o limitante.",
        "A Anvisa proibiu as mamadeiras com bisfenol-A em 2011, como cita o texto da questão.",
        recsp("83"),
        fontes("83")),
    "84": mc(
        "O cobre pode ser obtido da **calcocita**, Cu₂S (159 g/mol), pela reação **Cu₂S + O₂ → 2 Cu + SO₂**.\n\nA pergunta: que quantidade de matéria (em mol) de cobre se obtém de **uma tonelada** de calcocita com **7,95%** de pureza (em massa)?",
        "1) Massa de Cu₂S puro: 7,95% de 1 t = 0,0795 × 1 000 000 g = **79 500 g**.\n2) Mols de Cu₂S: 79 500 ÷ 159 = **500 mol**.\n3) Cada Cu₂S dá **2 Cu**: 500 × 2 = **1 000 mol = 1,0 × 10³ mol**. Resposta **A**.",
        {"B": "5,0 × 10² mol é a quantidade de Cu₂S; faltou multiplicar por 2 (cada Cu₂S tem 2 Cu).",
         "C": "1,0 mol sai de usar 79,5 (a massa em kg) como se fosse em gramas: 79,5 ÷ 159 × 2.",
         "D": "0,5 mol junta o erro de unidade (79,5 em vez de 79 500 g) com o esquecimento do fator 2.",
         "E": SEMORIGEM},
        "Passe 1 tonelada para gramas, aplique os 7,95% e divida pela massa molar. Quantos Cu há em cada Cu₂S?",
        recs("84"),
        [cl(QUI, REPR, "Cálculos estequiométricos", "Pureza do minério e quantidade de cobre obtida"),
         cl(QUI, QAMB, "Mineração e Metalurgia", "Obtenção do cobre a partir da calcocita")],
        prof("84",
             "calcular a quantidade de cobre obtida de um minério com pureza conhecida.",
             "os números se dividem de forma exata (79 500 ÷ 159 = 500).",
             "as alternativas erradas vêm de esquecer o fator 2 ou de errar a conversão de tonelada para grama."),
        "Peça que a turma calcule quantos quilogramas de cobre (63,5 g/mol) saem dessa tonelada de minério e compare com a massa de rocha que sobra.",
        "O Brasil tem produção de cobre concentrada no Pará, na região de Carajás.",
        recsp("84"),
        fontes("84")),
    "85": mc(
        "Formação de estalactites: a água com CO₂ dissolve o calcário (CaCO₃), formando Ca²⁺ e HCO₃⁻. Na caverna, ocorre a reação inversa:\n\nCa²⁺ (aq) + 2 HCO₃⁻ (aq) ⇌ CaCO₃ (s) + CO₂ (g) + H₂O (l)   **ΔH = +40,94 kJ/mol**\n\nA pergunta: o que favorece a formação de carbonato nesse equilíbrio?",
        "O ΔH é **positivo**: a reação que forma CaCO₃ (para a direita) é **endotérmica**, ou seja, absorve calor. Pelo princípio de Le Chatelier, **aumentar a temperatura** desloca o equilíbrio no sentido que absorve calor, que é o da formação de CaCO₃. Resposta **D**.",
        {"A": "Diminuir OH⁻ deixa o meio mais ácido; o ácido dissolve carbonato, não favorece sua formação.",
         "B": "Aumentar a pressão favorece o lado com menos gás; o CO₂ (gás) está do lado do CaCO₃, então o equilíbrio vai para a esquerda.",
         "C": "O HCO₃⁻ é reagente; diminuir sua concentração desloca o equilíbrio para a esquerda.",
         "E": "O CO₂ é produto; aumentar sua concentração desloca o equilíbrio para a esquerda."},
        "O ΔH é positivo ou negativo? Se a reação absorve calor, o que acontece quando se fornece mais calor?",
        recs("85"),
        [cl(QUI, EQ, "Fatores que alteram o sistema em equilíbrio", "Formação de estalactites e temperatura"),
         cl(QUI, TQE, "Entalpia", "Reação endotérmica de deposição do carbonato de cálcio")],
        prof("85",
             "aplicar o princípio de Le Chatelier a um equilíbrio endotérmico com reagentes e produtos em fases diferentes.",
             "o ΔH positivo aparece na própria equação.",
             "é preciso analisar cada alternativa (concentração, pressão, temperatura) separadamente, e B e E pedem atenção ao CO₂ gasoso."),
        "Monte com a turma uma tabela \"perturbação → para onde o equilíbrio vai\" para as cinco alternativas.",
        "Grutas calcárias brasileiras, como as de Minas Gerais e da Bahia, têm estalactites formadas por esse mesmo equilíbrio.",
        recsp("85"),
        fontes("85")),
    "86": mc(
        "Três recipientes com 200 mL de líquidos: **A** água (1,00 g/mL), **B** álcool etílico (0,79 g/mL) e **C** clorofórmio (1,48 g/mL). Em cada um foi colocada uma pedra de **gelo** (cerca de **0,90 g/mL**).\n\nA pergunta: o que aconteceu com o gelo em cada recipiente?",
        "Um sólido **flutua** num líquido mais denso que ele e **afunda** num líquido menos denso.\n- Água (1,00) > gelo (0,90): **flutua**.\n- Álcool (0,79) < gelo (0,90): **afunda**.\n- Clorofórmio (1,48) > gelo (0,90): **flutua**.\nResposta **B**.",
        {"A": "No álcool (0,79 g/mL), menos denso que o gelo, o gelo afunda.",
         "C": "Na água (1,00 g/mL), mais densa que o gelo, o gelo flutua.",
         "D": "Inverte tudo: o gelo flutua na água e no clorofórmio e afunda no álcool.",
         "E": "No clorofórmio (1,48 g/mL), o mais denso dos três, o gelo flutua."},
        "Compare a densidade do gelo com a de cada líquido. Quem é menos denso fica em cima ou embaixo?",
        recs("86"),
        [cl(QUI, MAT, "Propriedades de materiais", "Densidade e flutuação do gelo"),
         cl(FIS, MOV, "Empuxo", "Flutuação de sólidos em líquidos de densidades diferentes")],
        prof("86",
             "prever a flutuação do gelo comparando sua densidade com a de cada líquido.",
             "basta comparar 0,90 com cada valor.",
             "o aluno que acha que gelo sempre flutua marca A."),
        "Faça o experimento com água e álcool 70% (cuidado com a chama) e peça que a turma explique o resultado com as densidades.",
        "A menor densidade do gelo em relação à água faz lagos congelarem só na superfície, o que protege a vida embaixo.",
        recsp("86"),
        fontes("86")),
    "87": mc(
        "Estudo com ratos: o **exercício físico** melhora a condição do coração e reduz a área afetada por infarto. Mas o uso do anabolizante **decanoato de nandrolona** prejudica esse benefício e **aumenta a área do infarto**. Cada alternativa é um gráfico de barras com a área de infarto (%) em quatro grupos: sedentário sem anabolizante, sedentário com anabolizante, exercício sem anabolizante e exercício com anabolizante.\n\nA pergunta: qual gráfico representa os resultados?",
        "O gráfico precisa mostrar duas coisas:\n1) o **exercício reduz** a área de infarto (o grupo \"exercício sem anabolizante\" tem a menor barra);\n2) o **anabolizante aumenta** a área de infarto, tanto nos sedentários quanto nos que se exercitam.\nNo gráfico **B**, as barras ficam em cerca de 45% (sedentário sem), 53% (sedentário com), 15% (exercício sem) e 35% (exercício com). É o único com as duas tendências. Resposta **B**.",
        {"A": "Mostra o sedentário sem anabolizante igual ao grupo que se exercita, como se o exercício não trouxesse benefício.",
         "C": "Mostra o grupo de exercício com anabolizante com a menor área, como se o anabolizante ajudasse quem se exercita.",
         "D": "Mostra o sedentário com anabolizante com a menor área, o contrário do estudo.",
         "E": "Mostra o exercício com anabolizante com a menor área e o exercício sem efeito nos que não usam anabolizante."},
        "Qual grupo deve ter a menor área de infarto? E o que deve acontecer com a barra quando se acrescenta o anabolizante?",
        recs("87"),
        [cl(BIO, QV, "Exercícios físicos e vida saudável", "Exercício e proteção do coração"),
         cl(BIO, QV, "Aspectos sociais da biologia: uso indevido de drogas; gravidez na adolescência; obesidade", "Anabolizantes e risco cardíaco")],
        prof("87",
             "transformar as conclusões de um estudo em um gráfico de barras com quatro grupos.",
             "o texto diz com clareza o efeito do exercício e o do anabolizante.",
             "é preciso conferir as duas tendências em cada gráfico, e algumas alternativas acertam uma e erram a outra."),
        "Antes de mostrar as alternativas, peça que a turma desenhe o gráfico que espera a partir do texto e depois compare.",
        "O uso de anabolizantes sem prescrição é tratado como problema de saúde pública, ligado a infarto e outros danos ao coração.",
        recsp("87"),
        fontes("87")),
    "88": mc(
        "Quadro com a entalpia de combustão (kJ/mol): acetileno C₂H₂ **−1 298**; etano C₂H₆ **−1 558**; etanol C₂H₅OH **−1 366**; hidrogênio H₂ **−242**; metanol CH₃OH **−558**. Massas molares: H = 1, C = 12, O = 16 g/mol.\n\nA pergunta: considerando só o aspecto energético, qual é a substância mais eficiente na combustão de **1 kg** de combustível?",
        "A comparação deve ser por **massa**, não por mol. Dividindo a energia pela massa molar:\n- acetileno: 1 298 ÷ 26 ≈ 50 kJ/g;\n- etano: 1 558 ÷ 30 ≈ 52 kJ/g;\n- etanol: 1 366 ÷ 46 ≈ 30 kJ/g;\n- **hidrogênio: 242 ÷ 2 = 121 kJ/g**;\n- metanol: 558 ÷ 32 ≈ 17 kJ/g.\nO hidrogênio libera mais energia por quilograma. Resposta **E**.",
        {"A": "O etano tem a maior entalpia **por mol**, mas a pergunta é por quilograma; por massa, ele libera menos da metade do hidrogênio.",
         "B": "O etanol libera cerca de 30 kJ/g, bem menos que o hidrogênio.",
         "C": "O metanol é o que libera menos energia por grama (cerca de 17 kJ/g).",
         "D": "O acetileno libera cerca de 50 kJ/g, menos da metade do hidrogênio."},
        "A tabela está em kJ por mol. Quantos gramas tem 1 mol de cada substância? Divida para obter kJ por grama.",
        recs("88"),
        [cl(QUI, TQE, "Entalpia", "Entalpia de combustão por massa de combustível"),
         cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Comparação energética entre combustíveis")],
        prof("88",
             "comparar combustíveis pela energia liberada por massa, convertendo entalpia molar.",
             "a massa molar do hidrogênio (2 g/mol) é muito pequena, o que salta aos olhos depois de dividir.",
             "A é a armadilha de quem compara só o valor por mol."),
        "Peça que a turma calcule também a energia por litro (usando densidades) e discuta por que o hidrogênio é difícil de armazenar, apesar de liberar muita energia por massa.",
        "O hidrogênio de baixa emissão (\"hidrogênio verde\", produzido com eletricidade renovável) é estudado como combustível e matéria-prima industrial no Brasil e no mundo.",
        recsp("88"),
        fontes("88")),
    "89": mc(
        "Um adubo **NPK** contém nitrato de amônio (NH₄NO₃), ureia (CO(NH₂)₂), nitrato de potássio (KNO₃), fosfato de sódio (Na₃PO₄) e cloreto de potássio (KCl). Ao ser adicionado, o adubo **diminuiu o pH** do solo.\n\nA pergunta: considerando o caráter ácido ou básico das substâncias, a que se deve a diminuição do pH?",
        "Um sal tem caráter ácido quando vem de **ácido forte e base fraca**. O **nitrato de amônio** vem do HNO₃ (forte) e da amônia, NH₃ (fraca). O íon **NH₄⁺** reage com a água e libera H⁺:\nNH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺\nMais H⁺ no solo significa **pH menor**. Resposta **C**.",
        {"A": "A ureia é uma substância molecular, praticamente neutra quando dissolvida.",
         "B": "O fosfato de sódio vem de ácido fraco (H₃PO₄) e base forte (NaOH): é básico e **aumentaria** o pH.",
         "D": "O nitrato de potássio vem de ácido forte (HNO₃) e base forte (KOH): é neutro.",
         "E": "O cloreto de potássio vem de ácido forte (HCl) e base forte (KOH): é neutro."},
        "Para cada sal, identifique o ácido e a base de origem. Qual deles vem de ácido forte com base fraca?",
        recs("89"),
        [cl(QUI, EQ, "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Hidrólise do íon amônio e acidificação do solo"),
         cl(QUI, QAMB, "Química na agricultura e na saúde", "Fertilizantes NPK")],
        prof("89",
             "identificar pela hidrólise salina qual componente do adubo acidifica o solo.",
             "só um dos sais tem cátion que vem de base fraca.",
             "o aluno precisa classificar cinco substâncias, e B atrai quem não percebe que o fosfato é básico."),
        "Meça com papel indicador o pH de soluções de sal de cozinha, bicarbonato e um adubo nitrogenado de jardinagem e compare com a previsão da turma.",
        "A acidificação do solo pelo uso contínuo de adubos nitrogenados é corrigida com calcário (calagem), prática comum na agricultura brasileira.",
        recsp("89"),
        fontes("89")),
    "90": mc(
        "A **eutrofização** mata parte das espécies aquáticas e, perto das cidades, piora a qualidade de vida. Exemplo: a **Lagoa da Pampulha**, em Belo Horizonte, onde a pesca e o nado não são mais permitidos.\n\nA pergunta: o que se deve fazer para evitar esse fenômeno em lagos?",
        "A eutrofização começa com **excesso de nutrientes** (fósforo e nitrogênio, vindos de esgoto e adubos) na água. As algas se multiplicam muito, cobrem a superfície e depois morrem. Bactérias decompõem essa massa e **consomem o oxigênio** da água, e peixes e outros animais morrem. Para evitar, é preciso **diminuir os nutrientes despejados**, sobretudo tratando o esgoto. Resposta **C**.",
        {"A": "Manter o volume de água não impede a entrada de nutrientes.",
         "B": "Mais algas é justamente o efeito da eutrofização, não a solução.",
         "D": "Impedir a fotossíntese das algas reduziria ainda mais o oxigênio da água.",
         "E": "Acrescentar predadores do topo da cadeia não remove os nutrientes que alimentam as algas."},
        "Qual é a primeira etapa da eutrofização? O que chega à água e alimenta as algas?",
        recs("90"),
        [cl(BIO, ECO, PROB, "Eutrofização da Lagoa da Pampulha"),
         cl(BIO, ECO, "Noções de saneamento básico", "Tratamento de esgoto e prevenção da eutrofização")],
        prof("90",
             "identificar a redução de nutrientes como forma de prevenir a eutrofização.",
             "a eutrofização é definida nos livros como excesso de nutrientes.",
             "B atrai quem associa algas a oxigênio sem lembrar que o excesso delas leva à falta de oxigênio."),
        "Desenhe com a turma a sequência da eutrofização (nutrientes → algas → morte das algas → bactérias → falta de oxigênio → morte dos peixes) e marque onde cada alternativa atuaria.",
        "A Lagoa da Pampulha passa por programas de despoluição e tratamento da água há anos, e a eutrofização segue um problema em represas de várias cidades brasileiras.",
        recsp("90"),
        fontes("90")),
}

salvar(PROVA, F)

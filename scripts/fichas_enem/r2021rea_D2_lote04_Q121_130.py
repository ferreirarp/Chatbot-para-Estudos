#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão
ASS = {n: f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-ppl-2021/" for n in (121, 122, 123, 124, 126, 129, 130)}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2021 PPL, caderno azul: resolução comentada (Plataforma Assaad)", u, "comentario")
AGF = "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2021-2.php"
AGQ = "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2021-2.php"
novo("agf21", "Física no ENEM PPL 2021: questões com resolução (Projeto Agatha Edu)", AGF, "comentario")
novo("agq21", "Química no ENEM PPL 2021: lista de questões (Projeto Agatha Edu)", AGQ, "comentario")
novo("ag_endo", "Questões sobre sistema endócrino com resolução (Projeto Agatha Edu)", "https://www.projetoagathaedu.com.br/questoes-enem/resolucao-biologia/fisiologia/sistema-endocrino.php", "comentario")

SEM = ("\n\n**Resolução publicada:** não encontrei resolução específica desta questão da reaplicação nas buscas; "
       "a resposta foi conferida por dois caminhos (descritos acima) e bate com o gabarito oficial.")


def fontes(n, *extra):
    return ((ASS[n],) if n in ASS else ()) + extra


F = {
    "121": mc(
        "O quadro de um **micro-ondas** informa: consumo 127 V ~ 60 Hz, **1.200 W**; **potência máxima 700 W** (a entregue ao alimento); **frequência operacional 2.450 MHz**.\n\nO forno descongela um alimento por **15 minutos** na potência máxima.\n\nA pergunta: qual a frequência da onda que aquece o alimento e quanta energia ele recebe?",
        "**Frequência:** a onda que aquece o alimento é a **micro-onda**, de **2.450 MHz**. Os 60 Hz são a frequência da **rede elétrica**, não da onda no forno.\n\n**Energia fornecida ao alimento:** usa a potência entregue ao alimento (**700 W**), não a consumida da tomada.\nE = P·t = 700 W × 900 s (15 min) = 630.000 J = **630 kJ**.\n\nResposta **A**.",
        {"B": "114 kJ = 127 × 900 ÷ 1.000: usou a **tensão** (127 V) como se fosse potência (conta conferida). A frequência está certa.",
         "C": "A energia está certa, mas 2.390 MHz não é dado do aparelho; coincide com 2.450 − 60, conta sem sentido físico.",
         "D": "60 Hz é a frequência da rede elétrica, e 114 kJ vem de usar a tensão como potência (conferido).",
         "E": "60 Hz é a frequência da rede; 127 é o valor da tensão. Não reproduzi uma conta que leve a 127 kJ."},
        "Separe os dados da **tomada** (127 V, 60 Hz, 1.200 W) dos dados do **forno por dentro** (2.450 MHz, 700 W). E converta minutos em segundos.",
        [rec("ass121", "correta", "Plataforma Assaad"), rec("agf21", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Energia entregue ao alimento pela potência útil do micro-ondas"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Frequência das micro-ondas e da rede elétrica")],
        "**Objetivo:** distinguir potência consumida de potência útil e a frequência da rede da frequência da onda.\n\n**O que facilita:** os dados estão no quadro.\n\n**O que dificulta:** o quadro traz duas potências e duas frequências. Conferi em Python: 127 × 900 = 114,3 kJ (B e D). Usar 1.200 W daria 1.080 kJ, que não está nas opções. A origem de 127 kJ (E) não foi reproduzida.\n\n**Dados do INEP:** H6; mediana (nota 662).",
        "Calcule com a turma o **rendimento** do forno (700/1.200 ≈ 58%) e discuta para onde vai o resto da energia (calor no magnetron, ventilador, luz).",
        "A frequência de 2,45 GHz também é usada por redes Wi-Fi; por isso, micro-ondas mal blindados podem atrapalhar o sinal da internet sem fio.",
        recp("agf21"),
        fontes(121, AGF)),
    "122": mc(
        "O **sal rosa** tem cerca de **230 mg de sódio por grama**; o sal comum, cerca de **400 mg por grama**. No Brasil, consome-se em média **12 g de sal por dia**. Massa molar do sódio: 23 g/mol.\n\nA pergunta: trocando o sal comum pelo rosa, qual a **redução** de sódio ingerido em **30 dias**, em mol?",
        "**1. Diferença por grama:** 400 − 230 = **170 mg** de sódio a menos.\n\n**2. Por dia:** 170 mg × 12 g = 2.040 mg = **2,04 g**.\n\n**3. Em 30 dias:** 2,04 × 30 = **61,2 g** de sódio.\n\n**4. Em mol:** 61,2 ÷ 23 ≈ **2,66 mol** ≈ **2,7**. Resposta **B**.",
        {"A": "1,1 mol = 170 mg × 5 g × 30 ÷ 23: usou a dose **recomendada** (5 g) em vez do consumo estimado de 12 g (conta conferida).",
         "C": "3,6 mol = 230 mg × 12 × 30 ÷ 23: é todo o sódio ingerido com o sal rosa, não a redução (conferido).",
         "D": "6,3 mol = 400 mg × 12 × 30 ÷ 23: é todo o sódio ingerido com o sal comum (conferido).",
         "E": "9,9 mol = (400 + 230) × 12 × 30 ÷ 23: **somou** os teores em vez de subtrair (conferido)."},
        "Redução = **diferença**. Calcule a diferença de sódio por grama primeiro e só depois multiplique por 12 g e por 30 dias.",
        [rec("ass122", "correta", "Plataforma Assaad"), rec("hipertensao", "dica")],
        [cl(QUI, "Representação das transformações químicas", "Grandezas Químicas: massa, volume, mol, massa molar, constante de Avogadro", "Redução de sódio em mol ao trocar sal comum por sal rosa"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Consumo de sódio e hipertensão")],
        "**Objetivo:** converter massa em quantidade de matéria num contexto de saúde.\n\n**O que facilita:** dados claros e uma só massa molar.\n\n**O que dificulta:** cada distrator usa um dado diferente do texto (todos conferidos em Python: 1,1 com 5 g; 3,6 e 6,3 com cada sal sozinho; 9,9 somando).\n\n**Dados do INEP:** H7 (selecionar testes de controle, parâmetros ou critérios para comparar materiais); mediana (nota 665).",
        "Peça aos alunos que leiam o teor de sódio em rótulos de salgadinhos e temperos prontos e comparem com o limite recomendado. Mostre que trocar o tipo de sal ajuda menos que reduzir a quantidade.",
        "A Anvisa e a indústria firmaram acordos de redução de sódio em alimentos processados; a rotulagem nutricional frontal (lupa) passou a destacar alto teor de sódio.",
        recp("ass122", "hipertensao", "anvisa_rotulagem"),
        fontes(122)),
    "123": mc(
        "O **biodiesel** é feito do óleo de soja em **meio básico (alcalino)**. Óleos de fritura usados seriam uma alternativa, mas, ao se degradarem, desenvolvem **acidez de Brönsted** (liberam H⁺). Um esquema mostra a rancidez hidrolítica (com água) e a oxidativa (com O₂) de um triglicerídeo, formando ácidos, aldeídos, cetonas, hidrocarbonetos e diglicerídeos.\n\nA pergunta: que grupamento gera essa dificuldade?",
        "**Ácido de Brönsted** é a espécie que **doa H⁺**. Entre os produtos, só o **ácido carboxílico** (R–COOH, com a **carboxila**) tem um H ionizável que é doado com facilidade. Esses ácidos graxos livres reagem com a base do processo (formando sabão) e atrapalham a produção. Resposta **A** (R–COOH).",
        {"B": "A **cetona** (R–CO–R) não tem H ácido para doar.",
         "C": "O **aldeído** (R–CHO) também não é ácido de Brönsted relevante; vem da rancidez oxidativa.",
         "D": "O **hidrocarboneto** (cadeia só de C e H) não doa H⁺.",
         "E": "O **diglicerídeo** (éster com uma hidroxila) tem um –OH de álcool, que é ácido fraquíssimo; não explica a acidez do óleo."},
        "Procure o grupo que **solta H⁺**: é o –COOH.",
        [rec("ass123", "correta", "Plataforma Assaad")],
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Ácido carboxílico (ácido graxo livre) na degradação de óleo de fritura"),
         cl(QUI, "Compostos de Carbono", "Óleos e gorduras, sabões e detergentes sintéticos", "Rancidez hidrolítica e oxidativa e biodiesel")],
        "**Objetivo:** reconhecer funções orgânicas e qual delas tem caráter ácido.\n\n**O que facilita:** o próprio esquema mostra o R–COOH entre os produtos.\n\n**O que dificulta:** o esquema é carregado; o aluno precisa ligar \"acidez de Brönsted\" a \"doar H⁺\" e daí à carboxila.\n\n**Dados do INEP:** H8 (identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais); mediana (nota 607).",
        "Mostre as cinco estruturas das alternativas e peça que a turma nomeie cada função orgânica e marque o H que poderia ser doado. Só uma tem.",
        "Programas de coleta de óleo de cozinha usado alimentam a produção de biodiesel e de sabão, e evitam que o óleo seja jogado na pia, onde polui rios.",
        recp("ass123", "polimero"),
        fontes(123)),
    "124": mc(
        "Um professor separou uma mistura de feijão, limalha de ferro, areia, sal (cloreto de sódio) e bolinhas de isopor nesta ordem: 1 feijão (catação); 2 limalha de ferro (imantação); 3 bolinhas de isopor (flotação); 4 areia (filtração); 5 cloreto de sódio (evaporação).\n\nA pergunta: em qual etapa foi preciso **adicionar água**?",
        "Na **flotação** (etapa 3), separam-se sólidos pela diferença de densidade **num líquido**: ao pôr água, o isopor (menos denso) **flutua** e a areia afunda. A mesma água dissolve o sal, e por isso as etapas seguintes funcionam: a filtração (4) retém a areia e deixa passar a água salgada, e a evaporação (5) recupera o sal. Resposta **C**.",
        {"A": "A catação do feijão é feita à mão, a seco.",
         "B": "A imantação da limalha de ferro é feita com ímã, a seco.",
         "D": "A filtração já usa a água colocada na etapa 3; não é ali que ela é adicionada.",
         "E": "Na evaporação a água é **retirada**, não adicionada."},
        "Qual método só funciona se os sólidos estiverem num **líquido**?",
        [rec("ass124", "correta", "Plataforma Assaad"), rec("agq21", "enunciado", "Projeto Agatha Edu")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Flotação com água para separar isopor de areia e sal")],
        "**Objetivo:** reconhecer as condições de cada método de separação.\n\n**O que facilita:** o quadro dá os métodos.\n\n**O que dificulta:** a filtração (D) também envolve água, e o aluno pode marcá-la sem notar que a água já estava lá desde a etapa 3.\n\n**Dados do INEP:** H8; fácil (nota 594).",
        "Faça a separação na sala com os mesmos materiais. A turma vai notar que, sem água na etapa 3, o isopor não sai da areia.",
        "A flotação com bolhas de ar é usada em larga escala na mineração (para concentrar minérios) e no tratamento de esgoto.",
        recp("ass124", "agq21"),
        fontes(124, AGQ)),
    "125": mc(
        "Em 2013, a Alemanha gerou **30.000 GWh** com células solares de **15% de eficiência** numa área de **170 km²**. No cinturão solar brasileiro, a irradiação chega a **2.200 kWh/m² por ano**. Uma residência brasileira consome cerca de **2.000 kWh por ano**.\n\nA pergunta: se o Brasil instalasse painéis com a mesma área e eficiência, quantos milhões de residências poderiam ser abastecidas?",
        "**1. Área em m²:** 170 km² = 170 × 10⁶ m².\n\n**2. Energia solar recebida por ano:** 2.200 kWh/m² × 170 × 10⁶ m² = 3,74 × 10¹¹ kWh.\n\n**3. Energia elétrica gerada (15%):** 0,15 × 3,74 × 10¹¹ = **5,61 × 10¹⁰ kWh**.\n\n**4. Residências:** 5,61 × 10¹⁰ ÷ 2.000 = **2,8 × 10⁷** = **28 milhões**. Resposta **C**.",
        {"A": "2,3 ≈ 15 × 0,15: aplicou de novo a eficiência sobre o número de casas que a produção alemã abasteceria (conta conferida: 2,25).",
         "B": "15 milhões = 30.000 GWh ÷ 2.000 kWh: é quantas casas a **produção alemã** abasteceria, não a brasileira (conferido).",
         "D": "56,1 é a energia gerada em milhares de GWh (56.100 GWh); como número de casas, sairia de dividir por 1.000 kWh em vez de 2.000 (conferido).",
         "E": "187 milhões = 2.200 × 170 × 10⁶ ÷ 2.000: esqueceu a eficiência de 15% (conferido)."},
        "Energia elétrica = irradiação × área × **eficiência**. Depois divida pelo consumo de uma casa.",
        [rec("agf21", "correta", "Projeto Agatha Edu")],
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Energia solar fotovoltaica: irradiação, área e eficiência"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Notação Científica", "Conversão de km² para m² e contas com potências de 10")],
        "**Objetivo:** estimar energia gerada por painéis solares a partir de irradiação, área e eficiência.\n\n**O que facilita:** os dados da Alemanha mostram que a conta é proporcional.\n\n**O que dificulta:** conversões (km² → m²) e o uso da eficiência. Distratores conferidos em Python (2,25; 15; 56,1; 187). Conferi a correta por um segundo caminho: a Alemanha tira 30.000 GWh ÷ 0,15 ÷ 170 × 10⁶ m² ≈ 1.176 kWh/m² de irradiação; o Brasil recebe 2.200 kWh/m², então geraria 30.000 × 2.200/1.176 ≈ 56.100 GWh, o mesmo resultado.\n\n**Dados do INEP:** H23 (avaliar possibilidades de geração, uso ou transformação de energia); difícil (nota 739)." + SEM,
        "Peça que a turma estime a área de telhado necessária para abastecer a própria casa com painéis de 15%, usando a irradiação da cidade.",
        "A energia solar se tornou a segunda maior fonte da matriz elétrica brasileira em capacidade instalada, puxada pela geração distribuída em telhados.",
        recp("agf21"),
        fontes(125, AGF)),
    "126": mc(
        "Num banheiro serão instalados **dois chuveiros de 5,5 kW** que podem funcionar juntos, em **220 V**. Deve-se escolher o cabo de **menor seção** que suporte a corrente. Quadro (seção em mm² e corrente máxima): 0,5 – 12 A; 1,5 – 23 A; 2,5 – 31 A; 6,0 – 54 A; 16,0 – 100 A.\n\nA pergunta: qual cabo escolher?",
        "**1. Potência total:** 2 × 5.500 W = **11.000 W**.\n\n**2. Corrente total:** i = P ÷ U = 11.000 ÷ 220 = **50 A**.\n\n**3. Cabo:** o menor que suporta 50 A é o de **6,0 mm²** (até 54 A). Resposta **D**.",
        {"A": "0,5 mm² aguenta só 12 A: o cabo esquentaria demais e poderia pegar fogo.",
         "B": "1,5 mm² (23 A) não suporta nem um chuveiro sozinho (25 A).",
         "C": "2,5 mm² (31 A) serviria para **um** chuveiro (5.500 ÷ 220 = 25 A), mas os dois juntos puxam 50 A (conta conferida).",
         "E": "16 mm² suporta a corrente, mas é mais caro que o necessário."},
        "Some as potências, calcule i = P/U e escolha o **primeiro** cabo da tabela que aguenta essa corrente.",
        [rec("ass126", "correta", "Plataforma Assaad"), rec("agf21", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Dimensionamento de cabo para dois chuveiros em 220 V"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Resistência elétrica e resistividade", "Seção do fio e corrente máxima")],
        "**Objetivo:** dimensionar um condutor a partir da potência dos aparelhos.\n\n**O que facilita:** conta curta.\n\n**O que dificulta:** lembrar que os chuveiros funcionam **juntos** (C sai de calcular só um: 25 A, conferido) e escolher o menor cabo adequado, não o maior (E).\n\n**Dados do INEP:** H5; difícil (nota 761).",
        "Mostre cabos de 2,5, 4 e 6 mm² e a tabela da norma. Discuta por que um fio fino demais esquenta (efeito Joule) e é causa comum de incêndios residenciais.",
        "Sobrecarga de fiação está entre as principais causas de incêndios em residências no Brasil, segundo levantamentos da Abracopel.",
        recp("agf21"),
        fontes(126, AGF)),
    "127": mc(
        "Hidrelétricas podem ser de **acumulação** (grandes reservatórios em quedas altas) ou **a fio-d'água** (geram com o **fluxo do rio**, quase sem acumular água).\n\nA pergunta: para construir uma usina a fio-d'água, qual grandeza física dos rios deve ser observada?",
        "Sem reservatório nem grande queda, a usina a fio-d'água aproveita principalmente a **energia cinética da água corrente**, que depende da **velocidade da correnteza** (e da vazão). Quanto maior a velocidade, mais energia por segundo chega às turbinas. Resposta **A**.",
        {"B": "Grande desnível (queda) é a característica das usinas de **acumulação**, não das a fio-d'água.",
         "C": "Área do leito menor, sozinha, não garante energia: a vazão depende também da velocidade.",
         "D": "Vazão **menor** significa menos água passando por segundo: menos energia.",
         "E": "Massa de água por segundo **menor** também reduz a energia disponível."},
        "Fio-d'água = usa a água **correndo**. Que grandeza mede a água correndo?",
        [rec("agf21", "correta", "Projeto Agatha Edu"), rec("usina_hidro", "dica")],
        [cl(FIS, "Energia, trabalho e potência", "Conceito de energia potencial e de energia cinética", "Energia cinética da correnteza em usina a fio-d'água"),
         cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Usinas hidrelétricas de acumulação e a fio-d'água")],
        "**Objetivo:** relacionar o tipo de usina à forma de energia aproveitada.\n\n**O que facilita:** o texto descreve bem os dois tipos.\n\n**O que dificulta:** B (desnível) atrai quem associa toda hidrelétrica a queda-d'água; D e E têm a grandeza certa (vazão) mas com \"menor\". Conferi por dois caminhos: pela definição do texto (\"geram com o fluxo de água\") e pela energia cinética, ½mv², que cresce com a velocidade.\n\n**Dados do INEP:** H23; difícil (nota 724)." + SEM,
        "Compare Itaipu (acumulação) com Belo Monte e Jirau (a fio-d'água). Discuta vantagens (menos área alagada) e desvantagens (geração cai muito na seca).",
        "As usinas a fio-d'água da Amazônia produzem bem menos na estiagem; as secas recentes na região reduziram fortemente a geração dessas usinas.",
        recp("usina_hidro", "agf21"),
        fontes(127, AGF)),
    "128": mc(
        "O **CaCO₃** (mármore) é quase insolúvel em água; o **NaCl** é muito solúvel. A solubilidade depende do balanço entre a **energia de rede** (necessária para separar os íons do cristal) e a energia de hidratação dos íons.\n\nA pergunta: em relação à energia de rede, por que o CaCO₃ é menos solúvel?",
        "A energia de rede cresce com a **força de atração entre os íons**, que aumenta com as **cargas** (lei de Coulomb). No CaCO₃, os íons são **Ca²⁺** e **CO₃²⁻** (cargas 2+ e 2−); no NaCl, **Na⁺** e **Cl⁻** (1+ e 1−). O produto das cargas é 4 vezes maior no CaCO₃: a **atração entre os íons é maior**, o cristal é mais difícil de desmontar e o sal se dissolve menos. Resposta **A**.",
        {"B": "Densidade do sólido não define a energia necessária para separar os íons.",
         "C": "Energia de ionização é a energia para arrancar elétrons do átomo isolado; não é o que se mede na energia de rede.",
         "D": "Eletronegatividade é propriedade dos átomos em ligações; a energia de rede depende das cargas e das distâncias dos íons.",
         "E": "Polarizabilidade do carbonato tende a enfraquecer o caráter iônico; não explica uma rede mais forte."},
        "Compare as **cargas** dos íons: 2+ e 2− no carbonato de cálcio; 1+ e 1− no sal de cozinha.",
        [rec("agq21", "enunciado", "Projeto Agatha Edu")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Substâncias iônicas: características e propriedades", "Energia de rede e solubilidade de CaCO₃ e NaCl"),
         cl(QUI, "Materiais, suas propriedades e usos", "Ligação iônica", "Atração eletrostática e cargas dos íons")],
        "**Objetivo:** explicar diferença de solubilidade pela intensidade da ligação iônica.\n\n**O que facilita:** o texto define energia de rede.\n\n**O que dificulta:** as alternativas usam termos técnicos parecidos (energia de ionização, eletronegatividade, polarizabilidade). Conferi por dois caminhos: pela lei de Coulomb (produto das cargas 4 vs. 1) e pela eliminação dos termos que não se referem à rede cristalina.\n\n**Dados do INEP:** H24; difícil (nota 692)." + SEM,
        "Ponha uma colher de sal e uma de giz (CaCO₃) em copos com água. Depois compare as cargas dos íons e calcule o produto das cargas de cada sal.",
        "Mármores e calcários são pouco solúveis em água pura, mas a chuva ácida os dissolve lentamente, o que desgasta monumentos e fachadas históricas.",
        recp("agq21"),
        fontes(128, AGQ)),
    "129": mc(
        "No Cerrado, cupinzeiros brilham à noite por causa de **larvas de vaga-lume** que vivem neles. A luz esverdeada das larvas **atrai insetos alados**, dos quais elas **se alimentam**.\n\nA pergunta: qual a relação ecológica entre as larvas e os insetos alados?",
        "As larvas **capturam e comem** os insetos atraídos pela luz: um organismo mata outro para se alimentar. É **predação** (a larva é a predadora, o inseto alado a presa). Resposta **A**.",
        {"B": "Inquilinismo é a relação em que uma espécie mora em outra sem prejudicá-la; aqui caberia, no máximo, entre larva e cupinzeiro, não entre larva e inseto alado.",
         "C": "Mutualismo exige benefício para os dois; o inseto alado morre.",
         "D": "Parasitismo é viver às custas de um hospedeiro **sem matá-lo** de imediato; a larva come o inseto.",
         "E": "Competição é disputa por um mesmo recurso; a larva não disputa nada com o inseto, ela o come."},
        "A pergunta é sobre larva × **inseto alado**, não larva × cupinzeiro. Quem come quem?",
        [rec("ass129", "correta", "Plataforma Assaad"), rec("cerrado", "dica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Predação: larvas bioluminescentes de vaga-lume e insetos alados")],
        "**Objetivo:** identificar uma relação ecológica a partir da descrição.\n\n**O que facilita:** o texto diz \"dos quais se alimentam\".\n\n**O que dificulta:** o cupinzeiro como moradia leva ao inquilinismo (B), que responde a outra pergunta.\n\n**Dados do INEP:** H14 (identificar padrões em fenômenos e processos vitais dos organismos); facílima (nota 497).",
        "Peça que a turma classifique **duas** relações do texto: larva × inseto alado (predação) e larva × cupinzeiro (uso do abrigo). Isso treina ler a pergunta com cuidado.",
        "Os cupinzeiros luminosos do Parque Nacional das Emas (GO) são uma atração do ecoturismo, ameaçada pelo avanço da agricultura no entorno.",
        recp("ass129", "cerrado"),
        fontes(129)),
    "130": mc(
        "Um estudo mostrou que o **bisfenol A** (usado em plásticos) impediu a ação das **desiodases**, enzimas que transformam o hormônio **T4 em T3**.\n\nA pergunta: que glândula produz esses hormônios?",
        "**T4 (tiroxina)** e **T3 (tri-iodotironina)** são os **hormônios da tireoide**, feitos com iodo; eles regulam o metabolismo. A glândula produz principalmente T4, que é convertido em T3 (a forma mais ativa) pelas desiodases em vários tecidos. Resposta **C**.",
        {"A": "As paratireoides produzem o **paratormônio**, que regula o cálcio no sangue.",
         "B": "O pâncreas produz **insulina** e **glucagon**.",
         "D": "A hipófise produz o **TSH**, que estimula a tireoide, mas não fabrica T3 e T4.",
         "E": "As adrenais produzem **adrenalina** e **cortisol**."},
        "T3 e T4 têm iodo. Qual glândula depende de iodo?",
        [rec("ass130", "correta", "Plataforma Assaad"), rec("ag_endo", "analise", "Projeto Agatha Edu")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Hormônios T3 e T4 da tireoide e desregulador endócrino")],
        "**Objetivo:** associar hormônios à glândula produtora.\n\n**O que facilita:** T3 e T4 são clássicos.\n\n**O que dificulta:** a hipófise (D), que controla a tireoide, pode confundir.\n\n**Dados do INEP:** H10; fácil (nota 588).",
        "Monte um quadro glândula × hormônio × função e inclua a relação hipófise (TSH) → tireoide (T3, T4). Comente a adição de iodo ao sal para prevenir o bócio.",
        "O bisfenol A teve uso proibido em mamadeiras no Brasil pela Anvisa desde 2012 por ser um desregulador endócrino.",
        recp("ass130", "ag_endo"),
        fontes(130, "https://www.projetoagathaedu.com.br/questoes-enem/resolucao-biologia/fisiologia/sistema-endocrino.php")),
}

salvar(PROVA, F)

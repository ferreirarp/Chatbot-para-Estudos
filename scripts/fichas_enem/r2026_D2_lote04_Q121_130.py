#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2026/dia-2-questao-{n}"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2026-dia-2/"
ASSP = "https://plataformaassaad.com.br/?p={p}"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2026/segundo-dia/"
TM = "https://www.todamateria.com.br/gabarito-enem-2026-prova-ciencias-da-natureza-correcao-extraoficial/"
WP = "https://pt.wikipedia.org/wiki/"

novo("tm_cn", "Resolução comentada de Ciências da Natureza do ENEM 2026 (Toda Matéria)", TM, "comentario")
for n in (121, 124, 125, 126, 129):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (caderno azul)", MEM.format(n=n), "comentario")
for n in (121, 122):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASS.format(n=n), "comentario")
for n, p in ((123, 86355), (127, 86359), (128, 86360), (130, 86362)):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASSP.format(p=p), "comentario")
novo("des121", "Questão 121 do caderno azul (Descomplica)", DES + "qual-e-o-combustivel-mais-eficiente-em-relacao-a-quantidade/", "comentario")
novo("des123", "Questão 123 do caderno azul (Descomplica)", DES + "um-dos-possiveis-genotipos-de-uma-planta-rosa-e/", "comentario")
novo("des126", "Questão 126 do caderno azul (Descomplica)", DES + "caso-esse-clone-apresentasse-uma-caracteristica-indesejada-r/", "comentario")
novo("des127", "Questão 127 do caderno azul (Descomplica)", DES + "a-adicao-desse-adulterante-tem-como-objetivo-mascarar-qual-t/", "comentario")
novo("des128", "Questão 128 do caderno azul (Descomplica)", DES + "qual-estrategia-de-conservacao-esta-sendo-utilizada-nessa-re/", "comentario")
novo("des130", "Questão 130 do caderno azul (Descomplica)", DES + "a-eliminacao-dessas-plantas-foi-justificada-para-o-combate-a/", "comentario")
novo("vw127", "Questão de química do ENEM 2026: amido como adulterante do leite (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/questao-de-quimica-do-enem-2026-amido-como-adulterante-do-leite/", "comentario")
novo("vw128", "ENEM 2026 aborda pirarucu e preservação da Amazônia (Vestibulando Web)", "https://www.vestibulandoweb.com.br/enem/enem-2026-aborda-pirarucu-e-preservacao-da-amazonia-em-questao-de-biologia/amp/", "comentario")
novo("vw130", "Questão de biologia do ENEM 2026: bromélias no controle da dengue (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/questao-de-biologia-do-enem-2026-bromelias-no-controle-da-dengue/amp/", "comentario")
novo("ent_comb", "Entalpia de combustão", WP + "Entalpia_de_combust%C3%A3o", "wikipedia")
novo("poder_cal", "Poder calorífico", WP + "Poder_calor%C3%ADfico", "wikipedia")
novo("epistasia", "Epistasia (interação gênica)", WP + "Intera%C3%A7%C3%A3o_g%C3%AAnica", "wikipedia")
novo("dom_apical", "Dominância apical", WP + "Domin%C3%A2ncia_apical", "wikipedia")
novo("gema_axilar", "Gema axilar", WP + "Gema_axilar", "wikipedia")
novo("auxina", "Auxina", WP + "Auxina", "wikipedia")
novo("clorofila", "Clorofila (espectro de absorção)", WP + "Clorofila", "wikipedia")
novo("inv_quad", "Lei do inverso do quadrado", WP + "Lei_do_Inverso_do_Quadrado", "wikipedia")
novo("tncs", "Transferência nuclear de células somáticas", WP + "Transfer%C3%AAncia_nuclear_de_c%C3%A9lulas_som%C3%A1ticas", "wikipedia")
novo("dolly", "Ovelha Dolly", WP + "Ovelha_Dolly", "wikipedia")
novo("mamiraua", "Instituto de Desenvolvimento Sustentável Mamirauá", WP + "Instituto_de_Desenvolvimento_Sustent%C3%A1vel_Mamirau%C3%A1", "wikipedia")
novo("bromelia", "Bromeliaceae (bromélias)", WP + "Bromeli%C3%A1cea", "wikipedia")

F = {
    "121": mc(
        "O quadro dá a entalpia de combustão (energia liberada por **mol de combustível**) de cinco combustíveis: etanol (C₂H₆O, −1.368 kJ), metano (CH₄, −890 kJ), metanol (CH₄O, −726 kJ), acetileno (C₂H₂, −1.301 kJ) e carvão (C, −355 kJ).\n\nA pergunta: qual é o mais eficiente em energia **por mol de carbono** queimado?",
        "Atenção: a pergunta não é \"qual libera mais energia por mol de combustível\", e sim **por mol de carbono**. Divida a energia pelo número de átomos de C da fórmula:\n- etanol: 1.368 ÷ 2 = **684** kJ por mol de C;\n- metano: 890 ÷ 1 = **890**;\n- metanol: 726 ÷ 1 = **726**;\n- acetileno: 1.301 ÷ 2 ≈ **651**;\n- carvão: 355 ÷ 1 = **355**.\n\nO maior valor é o do **metano**. Na prática: para a mesma quantidade de CO₂ emitida, ele entrega mais energia. Resposta **B**.",
        {"A": "O etanol libera mais energia **por mol de etanol** (1.368 kJ), mas tem 2 carbonos: por mol de C são só 684 kJ.",
         "C": "O metanol tem 1 carbono, mas parte da molécula já está oxidada (tem O), então libera menos que o metano: 726 kJ.",
         "D": "O acetileno tem 2 carbonos: 1.301 ÷ 2 ≈ 651 kJ por mol de C.",
         "E": "O carvão é praticamente só carbono e libera o menor valor: 355 kJ por mol de C."},
        "Leia o **denominador** da pergunta: \"por mol de **carbono**\". Divida a entalpia pelo número de carbonos da fórmula antes de comparar.",
        [rec("ent_comb", "correta"), rec("poder_cal", "dica"), rec("mem121", "analise", "Memorize Vestibular"), rec("ass121", "A", "Plataforma Assaad")],
        [cl(QUI, "Transformações Químicas e Energia", "Entalpia", "Energia liberada por mol de carbono na combustão"),
         cl(QUI, "Energias Químicas no Cotidiano", "Impactos ambientais de combustíveis fosseis", "Combustível com menos CO₂ por unidade de energia")],
        "**Objetivo:** comparar combustíveis usando uma razão (energia por mol de C) em vez do valor bruto da tabela.\n\n**O que facilita:** as contas são divisões simples.\n\n**O que dificulta:** a tentação de escolher o maior número da tabela (etanol, −1.368 kJ). A pergunta exige normalizar pelo número de carbonos.\n\n**Contexto:** a razão energia/carbono é a base do argumento de que o gás natural emite menos CO₂ por energia que o carvão.",
        "Peça que os alunos calculem também a energia por **grama** de combustível e comparem os rankings. Discuta por que cada critério (por mol, por grama, por carbono) serve a um objetivo diferente.",
        "Usinas termelétricas a gás natural emitem menos CO₂ por kWh que as a carvão, o que explica a troca do carvão pelo gás em vários países. Ainda assim, o gás é fóssil e o metano que vaza é um gás de efeito estufa potente.",
        recp("ent_comb", "poder_cal"),
        (MEM.format(n=121), ASS.format(n=121), DES + "qual-e-o-combustivel-mais-eficiente-em-relacao-a-quantidade/")),
    "122": mc(
        "Um protótipo de carro elétrico gasta **1 kWh a cada 10 km** levando **4 pessoas**. Um gráfico mostra o gasto de energia de vários transportes em **joule por metro por passageiro** (quanto menor, mais eficiente).\n\nA pergunta: quantos meios de transporte do gráfico são **mais eficientes** que o protótipo?",
        "Converta o dado do protótipo para a unidade do gráfico.\n\n**1. Energia:** 1 kWh = 1.000 W × 3.600 s = **3.600.000 J**.\n\n**2. Por metro:** 10 km = 10.000 m → 3.600.000 ÷ 10.000 = **360 J/m**.\n\n**3. Por passageiro:** 360 ÷ 4 = **90 J por metro por passageiro**.\n\nNo gráfico, só têm valor **menor que 90**: velomóvel (18) e bicicleta (60). São **2** meios. Resposta **B**.",
        {"A": "Contar só o velomóvel esquece a bicicleta (60 J/m, também abaixo de 90).",
         "C": "4 meios aparece para quem usa 360 J/m (sem dividir pelos 4 passageiros) e conta até a ferrovia eletrificada (200), ou erra a conversão de outra forma.",
         "D": "5 meios inclui o bonde (432), o que corresponde a usar um valor perto de 500 J/m para o protótipo.",
         "E": "7 meios inclui os dois carros elétricos do gráfico; vem de conversões erradas de kWh para joule."},
        "Antes de comparar com um gráfico, **converta o seu dado para a mesma unidade do eixo**: aqui, joule por metro por passageiro. Lembre: 1 kWh = 3,6 milhões de J.",
        [rec("ass122", "analise", "Plataforma Assaad"), rec("tm_cn", "C", "Toda Matéria")],
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Conversão de kWh para joule e eficiência por passageiro"),
         cl("Matemática", "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de barras com unidade composta")],
        "**Objetivo:** converter unidades de energia e comparar com dados de um gráfico.\n\n**O que facilita:** o gráfico é ordenado do mais ao menos eficiente.\n\n**O que dificulta:** a cadeia de conversões (kWh → J, km → m, por passageiro). Esquecer a divisão por 4 leva a 360 J/m e a uma contagem maior.\n\n**Observação:** as explicações para os distratores C, D e E são reconstruções prováveis.",
        "Peça que os alunos calculem a eficiência do ônibus da cidade (consumo de diesel por km, lotação média) e comparem com o carro da família. Discuta por que transporte coletivo cheio é mais eficiente.",
        "A eletrificação da frota é uma das estratégias de descarbonização dos transportes, mas o gráfico mostra que bicicleta e transporte sobre trilhos eletrificado continuam sendo muito mais eficientes por passageiro.",
        [],
        (ASS.format(n=122), TM)),
    "123": mc(
        "A cor das flores depende de uma via com duas enzimas:\n**precursor branco → (enzima X, gene A) → pigmento rosa → (enzima Y, gene B) → pigmento vermelho**.\n- **aa** (recessivo): sem enzima X, sem pigmento → flor **branca**, seja qual for o gene B (A é epistático sobre B);\n- **bb** (recessivo): sem enzima Y, a via para no rosa.\n\nA pergunta: qual genótipo pode ser de uma planta **rosa**?",
        "Para a flor ser rosa:\n1. a via precisa **começar**: pelo menos um alelo **A** (A_);\n2. a via precisa **parar no rosa**: **bb**.\n\nGenótipo de planta rosa: **A_bb** (AAbb ou Aabb). Nas alternativas, só **Aabb** serve. Resposta **D**.",
        {"A": "AaBb tem A (faz rosa) e B (transforma rosa em vermelho): flor **vermelha**.",
         "B": "aabb não produz a enzima X: não há pigmento nenhum, flor **branca**.",
         "C": "AABB faz as duas enzimas: flor **vermelha**.",
         "E": "aaBb é **branca**: com aa, a via nem começa, e o gene B não tem o que transformar."},
        "Em vias metabólicas em sequência, leia o esquema **da esquerda para a direita**: a cor final é a do último pigmento que a planta **consegue** fabricar.",
        [rec("epistasia", "correta"), rec("ass123", "analise", "Plataforma Assaad"), rec("des123", "E", "Descomplica")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Epistasia recessiva em via metabólica de pigmentos"),
         cl(BIO, "Moléculas, células e tecidos", "Síntese proteica", "Um gene, uma enzima: genes controlando etapas de uma via")],
        "**Objetivo:** interpretar uma via metabólica controlada por dois genes e deduzir genótipos a partir do fenótipo.\n\n**O que facilita:** o esquema deixa claro qual gene atua em cada etapa.\n\n**O que dificulta:** a alternativa E (aaBb) atrai quem pensa que o gene B sozinho decide a cor. A epistasia faz o aa \"mandar\" sobre B.",
        "Peça que os alunos montem a tabela com os 9 genótipos possíveis (AABB até aabb) e pintem cada um com a cor resultante. Depois, cruzem AaBb × AaBb e vejam a proporção 9 vermelhas : 3 rosas : 4 brancas.",
        "Vias metabólicas em sequência explicam muitas doenças genéticas humanas: se uma enzima falta, a substância anterior se acumula (como na fenilcetonúria, detectada no teste do pezinho).",
        recp("epistasia", "teste_pezinho"),
        (ASSP.format(p=86355), DES + "um-dos-possiveis-genotipos-de-uma-planta-rosa-e/")),
    "124": mc(
        "Um agricultor plantou feijão em solo bom. As plantas cresceram saudáveis e, quando tinham quatro pares de folhas, ele colocou lagartas que comeram **apenas a gema apical** (o broto da ponta do caule).\n\nA pergunta: como as plantas estavam sete dias depois?",
        "A gema apical produz o hormônio **auxina**, que desce pelo caule e **inibe as gemas laterais** (é a **dominância apical**). Sem a gema apical, a inibição acaba e as **gemas laterais começam a brotar**. É o mesmo que acontece quando um jardineiro poda a ponta de uma planta para deixá-la mais \"cheia\". Resposta **C**.",
        {"A": "A planta perdeu só o broto da ponta; as folhas, o caule e as raízes continuam funcionando. Ela não morre.",
         "B": "Murchar depende de falta de água; o solo estava úmido e as raízes intactas.",
         "D": "A gema apical não se regenera. O crescimento continua pelas gemas laterais.",
         "E": "Pelo contrário: sem a dominância apical, as gemas laterais crescem."},
        "Gema apical removida = **fim da dominância apical** = **brotos laterais**. É a lógica da poda.",
        [rec("dom_apical", "correta"), rec("auxina", "dica"), rec("gema_axilar", "D"), rec("mem124", "analise", "Memorize Vestibular")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Dominância apical e brotação lateral após perda da gema apical"),
         cl(BIO, "Moléculas, células e tecidos", "Principais tecidos animais e vegetais", "Meristemas e gemas do caule")],
        "**Objetivo:** prever o efeito da remoção da gema apical com base na ação da auxina.\n\n**O que facilita:** é um fenômeno conhecido de quem cuida de plantas.\n\n**O que dificulta:** o contexto (lagartas, cultivo orgânico) pode levar o aluno a pensar em dano grave à planta (mortas, murchas).",
        "Experimento simples: plante feijão em dois copos e, quando crescerem, corte a ponta de uma das plantas. Em uma semana, compare a ramificação. Relacione com a poda de árvores frutíferas e de cercas vivas.",
        "Produtores usam a poda apical (\"capação\") em culturas como tomate, café e algodão para controlar a forma da planta e aumentar a produção.",
        recp("dom_apical", "auxina"),
        (MEM.format(n=124), TM)),
    "125": mc(
        "Uma lâmpada de **6 W** de luz **vermelha (650 nm)** está a **1,0 m** de uma planta cujas folhas têm **4,0 cm²**. Um gráfico mostra quanto da luz a planta **absorve** em cada comprimento de onda. A intensidade de uma fonte pontual é **potência ÷ área da esfera** (4πr²), com π = 3.\n\nA pergunta: quanta energia cada folha absorve por segundo?",
        "**1. Intensidade a 1 m:** I = 6 ÷ (4 × 3 × 1²) = 6 ÷ 12 = **0,5 W/m²**.\n\n**2. Área da folha em m²:** 4,0 cm² = 4,0 × 10⁻⁴ m².\n\n**3. Potência que chega na folha:** 0,5 × 4,0 × 10⁻⁴ = **2,0 × 10⁻⁴ W**.\n\n**4. Quanto é absorvido:** no gráfico, em 650 nm a absorção é cerca de **60%**. 0,6 × 2,0 × 10⁻⁴ = **1,2 × 10⁻⁴ W**, ou seja, **1,2 × 10⁻⁴ J por segundo**. Resposta **E**.",
        {"A": "3,8 × 10⁻⁴ J não sai de uma leitura correta; pode vir de esquecer o fator 4 da área da esfera e aplicar outra porcentagem.",
         "B": "4,8 × 10⁻⁴ J corresponde a esquecer o fator 4 na área (I = 6 ÷ 3) e aplicar os 60%.",
         "C": "2,0 × 10⁻⁴ J é a energia que **chega** à folha. Faltou aplicar os 60% de absorção do gráfico.",
         "D": "1,8 × 10⁻⁴ J usaria uma absorção de 90%, que é o pico do gráfico na região do **azul** (perto de 480 nm), não do vermelho."},
        "Três passos: **intensidade** (P ÷ 4πr²) → **potência na área** (I × A) → **parte absorvida** (% do gráfico no comprimento de onda certo).",
        [rec("inv_quad", "correta"), rec("clorofila", "D"), rec("mem125", "analise", "Memorize Vestibular")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação", "Intensidade de fonte pontual (P/4πr²)"),
         cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Potência recebida e absorvida por uma superfície"),
         cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Espectro de absorção dos pigmentos fotossintéticos")],
        "**Objetivo:** calcular intensidade de uma fonte pontual, a potência sobre uma área e usar um gráfico de absorção.\n\n**O que facilita:** os números são escolhidos para contas simples.\n\n**O que dificulta:** são várias etapas, com conversão de cm² para m² e leitura do gráfico no comprimento de onda certo. Cada etapa esquecida leva a um distrator (C sem a absorção; D com o pico errado).\n\n**Observação:** as explicações para A e B são reconstruções prováveis.",
        "Mostre o espectro de absorção da clorofila e pergunte por que as folhas são verdes. Depois, discuta por que estufas e cultivos internos usam LEDs vermelhos e azuis.",
        "Fazendas verticais e cultivos com iluminação artificial usam LEDs nas faixas que a clorofila mais absorve, economizando energia ao não emitir luz verde, que a planta reflete.",
        recp("inv_quad", "clorofila"),
        (MEM.format(n=125),)),
    "126": mc(
        "Uma clonagem envolveu três ovelhas:\n1. tirou-se o **núcleo do óvulo** da ovelha **A**;\n2. colocou-se nesse óvulo vazio o **núcleo de uma célula do corpo** da ovelha **B**;\n3. o \"zigoto\" foi implantado no **útero** da ovelha **C**.\n\nA pergunta: se o clone tiver uma característica causada por **dois alelos recessivos** (homozigose), de onde vieram esses alelos?",
        "Os genes (alelos) ficam no **núcleo**. O núcleo do clone é o núcleo **diploide** da ovelha **B**, com os dois conjuntos de cromossomos dela. Então os dois alelos recessivos vieram **de B**: a ovelha B também é homozigota para essa característica. A ovelha A só forneceu o citoplasma (sem núcleo) e a C só gestou o embrião. Resposta **B**.",
        {"A": "O óvulo da ovelha A teve o núcleo **retirado**. Ela contribui só com o citoplasma (e o DNA das mitocôndrias), não com alelos nucleares.",
         "C": "A ovelha C é a \"barriga de aluguel\": fornece o útero, mas nenhum material genético.",
         "D": "Nem A (sem núcleo) nem C (só gestação) passam alelos nucleares.",
         "E": "A não contribui com alelos nucleares; não há \"ou\". Os dois alelos vêm de B."},
        "Em clonagem por transferência nuclear, o clone é geneticamente igual a **quem doou o núcleo**. Óvulo sem núcleo e útero não passam genes do núcleo.",
        [rec("tncs", "correta"), rec("dolly", "enunciado"), rec("mem126", "analise", "Memorize Vestibular"), rec("des126", "E", "Descomplica")],
        [cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Clonagem reprodutiva por transferência nuclear"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Origem dos alelos em homozigose num clone")],
        "**Objetivo:** identificar a origem do material genético nuclear num clone.\n\n**O que facilita:** o enunciado descreve as três etapas com clareza.\n\n**O que dificulta:** a ideia de que \"homozigose\" exige dois pais (um alelo de cada) leva à alternativa E. No clone, os dois alelos vêm juntos no núcleo diploide de B.\n\n**Detalhe para o professor:** o DNA mitocondrial do clone vem da ovelha A, mas a questão trata de alelos que geram homozigose (genes nucleares).",
        "Use o caso da ovelha Dolly (as três ovelhas tinham raças diferentes, e a cor da cara de Dolly mostrou de quem era o núcleo). Peça que os alunos desenhem o esquema e pintem cada contribuição.",
        "A clonagem é usada hoje em pecuária de elite e em projetos de conservação de espécies ameaçadas, e o debate ético continua, sobretudo em relação a seres humanos.",
        recp("tncs", "dolly"),
        (MEM.format(n=126), DES + "caso-esse-clone-apresentasse-uma-caracteristica-indesejada-r/")),
    "127": mc(
        "O leite passa por vários testes de qualidade (densidade, gordura, acidez etc.). Uma fraude comum é **acrescentar água** ao leite; para esconder isso, o adulterante mais usado é o **amido**.\n\nA pergunta: qual teste o amido tenta enganar?",
        "Água tem densidade menor que a do leite. Acrescentar água **diminui a densidade** do leite, e o teste de densidade denuncia a fraude. O amido se dispersa no leite como um **soluto** e **aumenta a densidade** de volta, \"compensando\" a água. Assim, o leite aguado passa no teste de densidade. Resposta **A**.\n\nO amido pode ser detectado com **iodo** (a mistura fica azul-escura), um teste simples feito em laboratório.",
        {"B": "O amido é um **carboidrato** (polissacarídeo), não um lipídeo; não aumenta o teor de gordura.",
         "C": "O amido não é uma base e não neutraliza ácidos.",
         "D": "O amido não tem ação antimicrobiana; ao contrário, pode servir de alimento para microrganismos.",
         "E": "O amido não é antioxidante nem conservante."},
        "Pense no efeito da fraude: **água a mais** → **densidade menor**. O adulterante serve para **devolver a densidade** ao valor normal.",
        [rec("ass127", "correta", "Plataforma Assaad"), rec("vw127", "B", "Vestibulando Web"), rec("des127", "analise", "Descomplica")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Propriedades de materiais", "Densidade como teste de qualidade do leite"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química nos alimentos", "Adulteração do leite com água e amido"),
         cl(QUI, "Compostos de Carbono", "Amido, glicogênio e celulose", "Amido como carboidrato (não lipídeo)")],
        "**Objetivo:** relacionar uma fraude à propriedade física que ela tenta mascarar.\n\n**O que facilita:** as alternativas B a E têm erros conceituais claros sobre o amido.\n\n**O que dificulta:** é preciso raciocinar que a água diminui a densidade; o texto não diz isso explicitamente.",
        "Experimento: compare a densidade (com um densímetro ou pesando 100 mL) de leite puro, leite com água e leite com água e amido. Depois faça o teste do iodo nas três amostras.",
        "Fraudes em alimentos prejudicam o consumidor e a saúde pública. Testes simples, como densidade e iodo, são a primeira barreira do controle de qualidade do leite.",
        [],
        (ASSP.format(p=86359), DES + "a-adicao-desse-adulterante-tem-como-objetivo-mascarar-qual-t/", "https://www.vestibulandoweb.com.br/questoes/questao-de-quimica-do-enem-2026-amido-como-adulterante-do-leite/")),
    "128": mc(
        "O **pirarucu** é um peixe gigante da Amazônia, ameaçado de extinção. No Médio Solimões, com a assistência do Instituto Mamirauá, a população de pirarucus **aumentou 620%** e o tamanho médio dos peixes cresceu. A pesca continua, mas **só em um período do ano**; de dezembro a maio é o **defeso** (proibido pescar, época de reprodução).\n\nA pergunta: que estratégia de conservação está sendo usada?",
        "As comunidades **continuam pescando** o pirarucu (é fonte de renda e alimento), mas com regras: pesca só na época permitida, respeito ao período de reprodução, contagem e cotas. Usar um recurso natural sem esgotá-lo, para que ele se renove, é o **extrativismo sustentável** (manejo). O aumento da população mostra que funcionou. Resposta **A**.",
        {"B": "Nenhum ambiente novo foi criado; o manejo acontece nos lagos e rios naturais.",
         "C": "Não há escolha de indivíduos para reprodução (isso seria seleção artificial, como em criações).",
         "D": "O texto não fala em eliminar predadores; isso desequilibraria o ecossistema.",
         "E": "Os peixes vivem e se reproduzem na natureza, não em cativeiro."},
        "Se o recurso **continua sendo usado**, mas com **regras** que permitem sua renovação (defeso, cotas, tamanho mínimo), a resposta é **manejo / extrativismo sustentável**.",
        [rec("mamiraua", "correta"), rec("des_sust", "dica"), rec("ass128", "analise", "Plataforma Assaad"), rec("vw128", "E", "Vestibulando Web")],
        [cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Manejo comunitário do pirarucu no Médio Solimões"),
         cl(BIO, "Ecologia e ciências ambientais", "Exploração e uso de recursos naturais", "Extrativismo sustentável e defeso"),
         cl(BIO, "Ecologia e ciências ambientais", "Dinâmica de populações", "Recuperação de estoque pesqueiro")],
        "**Objetivo:** reconhecer o extrativismo sustentável como estratégia de conservação que concilia uso e preservação.\n\n**O que facilita:** o texto deixa claro que a pesca continua com regras.\n\n**O que dificulta:** a alternativa E (cativeiro) pode atrair quem associa \"conservação\" a criação de animais.",
        "Apresente o caso como estudo: o que as comunidades ganham, o que o pirarucu ganha. Compare com o defeso de outras espécies (camarão, lagosta, caranguejo) da sua região.",
        "O manejo do pirarucu na Amazônia é citado como exemplo de conservação com participação de comunidades ribeirinhas e indígenas, gerando renda e recuperando populações antes ameaçadas.",
        recp("mamiraua", "des_sust", "snuc"),
        (ASSP.format(p=86360), DES + "qual-estrategia-de-conservacao-esta-sendo-utilizada-nessa-re/", "https://www.vestibulandoweb.com.br/enem/enem-2026-aborda-pirarucu-e-preservacao-da-amazonia-em-questao-de-biologia/amp/")),
    "129": mc(
        "Hidrelétricas são consideradas fontes de energia limpa e renovável, mas o **alagamento** de grandes áreas afeta a flora e a fauna, e pode até levar **espécies endêmicas** (que só existem naquele lugar) à extinção.\n\nA pergunta: para o manejo depois do impacto, o que os estudos feitos **antes** da obra devem fazer?",
        "Para saber o que foi perdido e o que precisa ser protegido ou recuperado depois, é preciso conhecer **o que existia antes**: quais espécies vivem ali, quantas são endêmicas, onde estão. Esses estudos de **monitoramento da biodiversidade** servem de base de comparação e orientam ações como resgate de fauna e criação de áreas protegidas. Resposta **B**.",
        {"A": "A potabilidade da água é importante para o abastecimento humano, mas não ajuda a proteger espécies endêmicas.",
         "C": "Introduzir espécies exóticas **piora** o impacto: elas competem com as nativas.",
         "D": "O lago da represa já favorece espécies de água parada; promover isso não protege as espécies que viviam no rio e na mata alagada.",
         "E": "Estimular a saída dos animais não resolve: muitos não conseguem se estabelecer em outro lugar, e espécies endêmicas não têm para onde ir."},
        "Para avaliar e reduzir um impacto ambiental, o primeiro passo é sempre **conhecer a situação inicial** (diagnóstico e monitoramento).",
        [rec("usina_hidro", "correta"), rec("mem129", "analise", "Memorize Vestibular"), rec("tm_cn", "C", "Toda Matéria")],
        [cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Monitoramento da biodiversidade antes de hidrelétricas"),
         cl(BIO, "Ecologia e ciências ambientais", "Noções de legislação ambiental: água, florestas, unidades de conservação; biodiversidade", "Estudos de impacto ambiental")],
        "**Objetivo:** reconhecer a importância do diagnóstico da biodiversidade no licenciamento e manejo de grandes obras.\n\n**O que facilita:** as alternativas C, D e E propõem ações que pioram o problema.\n\n**O que dificulta:** quase nada; exige ler o foco do texto (espécies endêmicas).",
        "Discuta o caso de uma hidrelétrica brasileira (Belo Monte, Balbina, Itaipu). Peça que os alunos listem que dados precisariam ser coletados antes da obra e quem deveria acompanhá-los depois.",
        "O licenciamento de hidrelétricas no Brasil exige estudo e relatório de impacto ambiental (EIA/Rima), com levantamento de fauna e flora e programas de monitoramento.",
        recp("usina_hidro", "snuc"),
        (MEM.format(n=129), TM)),
    "130": mc(
        "Em campanhas contra a dengue em 2012, uma das ações foi **eliminar bromélias**, plantas cujas folhas sobrepostas **acumulam água parada**.\n\nA pergunta: por que isso ajudaria a combater a dengue?",
        "O mosquito *Aedes aegypti* põe os ovos perto da superfície de **água parada e limpa**. Dos ovos saem as **larvas**, que vivem na água até virarem adultos. A água acumulada nas bromélias é um pequeno criadouro, um ambiente favorável ao **desenvolvimento das larvas**. Eliminar criadouros interrompe o ciclo de vida do mosquito. Resposta **C**.",
        {"A": "O mosquito adulto se abriga em lugares escuros e úmidos de várias formas; o problema da bromélia é a **água** para as larvas.",
         "B": "O acasalamento ocorre no ar ou em superfícies variadas; não depende das folhas da bromélia.",
         "D": "Os mosquitos adultos se alimentam de néctar e seiva (machos e fêmeas) e de sangue (fêmeas); não da água da bromélia.",
         "E": "O vírus não se espalha pela água. Ele passa ao mosquito quando a fêmea pica uma pessoa infectada."},
        "No combate à dengue, quase tudo gira em torno de **água parada** = **criadouro de larvas**. O vírus não está na água.",
        [rec("aedes", "correta"), rec("bromelia", "enunciado"), rec("dengue", "E"), rec("ass130", "analise", "Plataforma Assaad"), rec("vw130", "A", "Vestibulando Web")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Eliminação de criadouros do Aedes aegypti"),
         cl(BIO, "Identidade dos seres vivos", "Tipos de ciclo de vida", "Fase larval aquática do mosquito")],
        "**Objetivo:** relacionar o ciclo de vida do vetor à medida de controle.\n\n**O que facilita:** o texto já fala em \"água parada\".\n\n**O que dificulta:** a alternativa E mistura transmissão do vírus com criadouro do mosquito, confusão frequente.\n\n**Para discutir:** a questão apresenta a eliminação das bromélias como uma ação das campanhas de 2012; vale discutir com a turma se há alternativas que preservem as plantas (como evitar o acúmulo de água).",
        "Faça uma \"caça aos criadouros\" na escola: os alunos registram com fotos locais com água parada e propõem soluções. Discuta por que eliminar plantas nem sempre é a melhor estratégia.",
        "O Brasil teve recordes de casos de dengue nos últimos anos, e a vacina contra a dengue passou a fazer parte do SUS para alguns grupos. Eliminar criadouros continua sendo a medida principal.",
        recp("aedes", "dengue", "bromelia"),
        (ASSP.format(p=86362), DES + "a-eliminacao-dessas-plantas-foi-justificada-para-o-combate-a/", "https://www.vestibulandoweb.com.br/questoes/questao-de-biologia-do-enem-2026-bromelias-no-controle-da-dengue/amp/")),
}

salvar(PROVA, F)

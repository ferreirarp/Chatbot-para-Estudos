#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém (COP 30), 2º dia (caderno 7, azul): fichas das questões 131 a 140."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-2-questao-{n}"

for n in range(131, 141):
    novo(f"mem{n}", f"Resolução da questão {n} do ENEM 2025 Belém (caderno azul)", MEM.format(n=n), "comentario")
W = "https://pt.wikipedia.org/wiki/"
novo("trichoderma_bagaco", "Estudo sobre celulases de Trichoderma harzianum do Cerrado produzidas com bagaço de cana (artigo científico, em inglês)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3862859/", "artigo")
novo("rumen", "Rúmen", W + "R%C3%BAmen", "wikipedia")
novo("glandula_endocrina", "Glândula endócrina", W + "Gl%C3%A2ndulas_end%C3%B3crinas", "wikipedia")
novo("ocitocina", "Ocitocina", W + "Ocitocina", "wikipedia")
novo("dilatacao", "Dilatação térmica", W + "Dilata%C3%A7%C3%A3o_t%C3%A9rmica", "wikipedia")
novo("placa_bimetal", "Placa bimetal", W + "Placa_bimetal", "wikipedia")
novo("excrecao_n", "Excreção de nitrogênio", W + "Excre%C3%A7%C3%A3o_de_nitrog%C3%AAnio", "wikipedia")
novo("infravermelho", "Radiação infravermelha", W + "Radia%C3%A7%C3%A3o_infravermelha", "wikipedia")
novo("radiacao_em", "Radiação eletromagnética", W + "Radia%C3%A7%C3%A3o_eletromagn%C3%A9tica", "wikipedia")
novo("cilindro", "Cilindro circular reto", W + "Cilindro_circular_reto", "wikipedia")
novo("notacao_posicional", "Notação posicional", W + "Nota%C3%A7%C3%A3o_posicional", "wikipedia")
novo("num_decimal", "Sistema de numeração decimal", W + "Sistema_de_numera%C3%A7%C3%A3o_decimal", "wikipedia")
novo("poligono_regular", "Polígono regular", W + "Pol%C3%ADgono_regular", "wikipedia")
novo("octogono", "Octógono", W + "Oct%C3%B3gono", "wikipedia")
novo("si", "Sistema Internacional de Unidades", W + "Sistema_Internacional_de_Unidades", "wikipedia")
novo("comprimento", "Comprimento", W + "Comprimento", "wikipedia")
novo("coloracao_grafos", "Coloração de grafos", W + "Colora%C3%A7%C3%A3o_de_grafos", "wikipedia")

F = {
    "131": mc(
        "O texto conta a história da calça jeans e diz que as técnicas de amaciamento físico-químicas (lavar com pedra, com ácido) vêm sendo trocadas por **métodos biotecnológicos**: **celulases** produzidas por fungos *Trichoderma* digerem parte da celulose do algodão.\n\nA pergunta: por que esse método é considerado ambientalmente seguro?",
        "Enzimas são **proteínas** que aceleram reações em condições brandas (temperatura e pH moderados). Ao trocar ácidos e outros produtos agressivos por enzimas produzidas por fungos, o processo gera **menos resíduos tóxicos**: as enzimas são biodegradáveis e não deixam substâncias perigosas no efluente. Resposta **E**.",
        {"A": "Enzimas são catalisadores **orgânicos** (proteínas), não inorgânicos.",
         "B": "A celulase **quebra** parte da celulose, deixando o tecido mais macio, e não mais resistente.",
         "C": "Enzimas funcionam numa **faixa estreita** de temperatura; e, de qualquer forma, isso não explica a segurança ambiental.",
         "D": "Também funcionam numa faixa limitada de pH; a alternativa não explica por que o método é mais seguro para o ambiente."},
        "\"Ambientalmente seguro\" na questão = **menos poluição/resíduos**. Procure a alternativa que fala do **impacto**, não de propriedades técnicas.",
        [rec("rumen", "dica"), rec("trichoderma_bagaco", "enunciado"), rec("mem131", "analise", "Memorize Vestibular")],
        [cl(BIO, "Moléculas, células e tecidos", "Biotecnologia e sustentabilidade", "Celulases de fungos no amaciamento de jeans"),
         cl(QUI, "Compostos de Carbono", "Proteínas e enzimas", "Enzimas como catalisadores biológicos")],
        "**Objetivo:** reconhecer a vantagem ambiental de um processo biotecnológico.\n\n**O que facilita:** só uma alternativa fala de impacto ambiental.\n\n**O que dificulta:** quase nada; é uma das questões mais acessíveis da prova.\n\n**Dados do INEP:** habilidade H4; facílima.",
        "Compare, numa tabela, o processo com ácido e o processo com enzimas: o que entra, o que sai, temperatura, resíduos. Discuta outros usos industriais de enzimas (sabão em pó, produção de pães, sucos).",
        "A indústria têxtil é uma das que mais consomem água e geram efluentes coloridos e tóxicos; trocar produtos químicos por enzimas é uma das estratégias para reduzir esse impacto.",
        recp("rumen", "trichoderma_bagaco")),
    "132": mc(
        "A expressão \"rolou uma química\" tem base científica: a afetividade está ligada a substâncias que são **produzidas no corpo, circulam pelo sangue e provocam reações e emoções**.\n\nA pergunta: como se chamam essas substâncias?",
        "Substâncias produzidas por glândulas, **lançadas no sangue** e que agem em outras partes do corpo são os **hormônios**. Exemplos ligados a vínculos afetivos: a **ocitocina**; ligados a emoções fortes: a **adrenalina**. Resposta **B**.",
        {"A": "Vitaminas são obtidas principalmente da alimentação e ajudam no metabolismo; não são produzidas pelo corpo para provocar emoções.",
         "C": "Catalisadores aceleram reações (como as enzimas), mas o termo não descreve substâncias que circulam pelo sangue causando emoções.",
         "D": "Ácidos nucleicos (DNA e RNA) guardam e transmitem a informação genética.",
         "E": "\"Fluidos corporais\" é um termo genérico (sangue, saliva, suor), não um grupo de substâncias com essa função."},
        "Produzido por glândula + **transportado pelo sangue** + age em outro lugar = **hormônio**.",
        [rec("glandula_endocrina", "correta"), rec("ocitocina", "dica"), rec("mem132", "analise", "Memorize Vestibular")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Hormônios: produção, transporte pelo sangue e ação")],
        "**Objetivo:** reconhecer o conceito de hormônio.\n\n**O que facilita:** a definição está praticamente no enunciado.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H3; facílima.",
        "Peça que os alunos listem situações do dia a dia (susto, paixão, fome, sono) e associem um hormônio a cada uma, com a glândula que o produz.",
        "A ocitocina, às vezes chamada popularmente de \"hormônio do amor\" (uma simplificação), também atua no parto e na amamentação.",
        recp("glandula_endocrina", "ocitocina")),
    "133": mc(
        "O termostato do ferro de passar tem uma **lâmina bimetálica** de **aço (em cima)** e **latão (embaixo)**. Ao esquentar, a lâmina **se curva para cima** e abre o contato, desligando o ferro (veja a figura).\n\nA pergunta: por que a lâmina se curva?",
        "Os dois metais estão colados e esquentam juntos. Se eles **dilatassem igual**, a lâmina só aumentaria de tamanho, sem curvar. Ela curva porque um metal **dilata mais** que o outro: o que dilata mais fica do **lado de fora** da curva (mais comprido).\n\nNa figura, a lâmina curva para cima, com o latão (embaixo) do lado de fora. Então o **latão tem maior coeficiente de dilatação** que o aço. Resposta **B**.",
        {"A": "Se o latão dilatasse menos, ele ficaria do lado de dentro da curva e a lâmina se curvaria para baixo.",
         "C": "Condutividade térmica é a rapidez com que o calor atravessa o material; não explica a curvatura.",
         "D": "Mesmo que o latão conduza melhor o calor, a curvatura vem da diferença de **dilatação**.",
         "E": "Calor específico indica quanto calor é preciso para aquecer o material, não quanto ele cresce."},
        "Lâmina bimetálica: o metal que **dilata mais** fica do lado **de fora** (convexo) da curva.",
        [rec("placa_bimetal", "correta"), rec("dilatacao", "dica"), rec("mem133", "analise", "Memorize Vestibular")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Dilatação térmica", "Lâmina bimetálica: diferença entre coeficientes de dilatação"),
         cl(FIS, "O calor e os fenômenos térmicos", "Aplicações e fenômenos térmicos de uso cotidiano", "Termostato de ferro de passar")],
        "**Objetivo:** explicar a curvatura de uma lâmina bimetálica pela diferença de dilatação.\n\n**O que facilita:** C, D e E citam grandezas que não tratam de aumento de tamanho.\n\n**O que dificulta:** decidir **qual** metal dilata mais exige ler a figura: para que lado a lâmina curvou e qual metal está do lado de fora.\n\n**Dados do INEP:** habilidade H21; difícil.",
        "Monte uma lâmina com papel-alumínio colado em papel comum e aproxime de uma fonte de calor (com cuidado): ela se curva. Peça que os alunos expliquem por que e para que lado. Mostre também o disjuntor, que usa o mesmo princípio.",
        "Lâminas bimetálicas estão em ferros de passar, cafeteiras, pisca-piscas de Natal e disjuntores térmicos que protegem a instalação elétrica de casa contra sobrecarga.",
        recp("placa_bimetal", "dilatacao")),
    "134": mc(
        "Os animais podem ser classificados pelo principal resíduo nitrogenado que eliminam: **amônia** (amoniotélicos), **ureia** (ureotélicos) ou **ácido úrico** (uricotélicos). O texto diz que isso tem relação com o ambiente.\n\nA pergunta: que fator ambiental determina o tipo de resíduo?",
        "Os três resíduos diferem em **toxicidade** e na **quantidade de água** necessária para eliminá-los:\n- **amônia**: muito tóxica, precisa de **muita água** para ser diluída → animais **aquáticos** (peixes ósseos, girinos);\n- **ureia**: menos tóxica, precisa de **menos água** → mamíferos, anfíbios adultos;\n- **ácido úrico**: pouco tóxico e pouco solúvel, eliminado quase **sem água** → aves, répteis, insetos (ambientes secos e ovos com casca).\n\nO fator decisivo é a **disponibilidade de água**. Resposta **E**.",
        {"A": "A temperatura influencia o metabolismo, mas não explica a escolha entre amônia, ureia e ácido úrico.",
         "B": "A fonte de energia não define o tipo de resíduo nitrogenado; ele vem da quebra de proteínas em todos os casos.",
         "C": "A quantidade de oxigênio afeta a respiração, não o tipo de excreta nitrogenada.",
         "D": "A quantidade de alimento pode mudar o **volume** de resíduo, mas não seu **tipo**."},
        "Amônia ↔ água à vontade; ureia ↔ água moderada; ácido úrico ↔ economia de água.",
        [rec("excrecao_n", "correta"), rec("mem134", "analise", "Memorize Vestibular")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Excretas nitrogenadas e disponibilidade de água"),
         cl(BIO, "Identidade dos seres vivos", "Evolução e padrões anatômicos e fisiológicos observados nos seres vivos", "Amoniotélicos, ureotélicos e uricotélicos")],
        "**Objetivo:** relacionar o tipo de excreta nitrogenada ao ambiente.\n\n**O que facilita:** é um conteúdo clássico de fisiologia comparada.\n\n**O que dificulta:** o enunciado não cita os animais nem a toxicidade; o aluno precisa lembrar a relação toxicidade-água por conta própria.\n\n**Dados do INEP:** habilidade H28; difícil.",
        "Monte um quadro com exemplos (peixe, sapo adulto, girino, cachorro, galinha, lagarto, inseto) e peça que os alunos classifiquem cada um. Pergunte por que o girino e o sapo adulto excretam substâncias diferentes.",
        "A urina concentrada e esbranquiçada das aves (o \"cocô branco\" de pombos) é principalmente ácido úrico, uma adaptação para economizar água e reduzir peso para o voo.",
        recp("excrecao_n")),
    "135": mc(
        "Dois tipos de controle remoto:\n- o da **TV** precisa estar **perto** e **sem obstáculos** entre ele e o receptor;\n- o do **drone** funciona a **quilômetros** de distância.\n\nA pergunta: em que regiões do espectro eletromagnético estão as ondas usadas, respectivamente?",
        "O controle da TV usa **infravermelho**: um LED emite luz invisível, que se comporta parecido com a luz visível, não atravessa paredes e precisa de \"linha de visada\" (por isso tem de apontar para a TV).\n\nO drone usa **ondas de rádio**: têm comprimento de onda muito maior, contornam obstáculos e alcançam longas distâncias (como o sinal de rádio FM ou do Wi-Fi). Resposta **D**.",
        {"A": "Luz visível não é usada no controle da TV (você não vê o LED acender), e raios X são radiação ionizante perigosa, não usada em controles.",
         "B": "Rádio não exigiria apontar para a TV; e ultravioleta não é usado para controlar drones.",
         "C": "Ultravioleta e luz visível não são as faixas usadas em nenhum dos dois controles.",
         "E": "Raios X nunca seriam usados num controle remoto doméstico."},
        "Pista: \"precisa apontar e não pode haver obstáculo\" → **infravermelho**. \"Longas distâncias\" → **rádio**.",
        [rec("infravermelho", "correta"), rec("radiacao_em", "dica"), rec("mem135", "analise", "Memorize Vestibular")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação", "Infravermelho no controle da TV e ondas de rádio no drone"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e comprimento de onda", "Faixas do espectro eletromagnético e suas aplicações")],
        "**Objetivo:** associar aplicações tecnológicas às faixas do espectro eletromagnético.\n\n**O que facilita:** raios X e ultravioleta são facilmente descartados.\n\n**O que dificulta:** pouco; é preciso saber que o controle da TV usa infravermelho.\n\n**Dados do INEP:** habilidade H22; fácil.",
        "Aponte o controle remoto para a câmera do celular e aperte um botão: muitas câmeras mostram o LED infravermelho piscando. Depois, monte com a turma uma régua do espectro com exemplos de uso de cada faixa.",
        "Drones são usados no monitoramento ambiental da Amazônia, na agricultura e em resgates; o alcance do controle depende da potência e da frequência das ondas de rádio.",
        recp("infravermelho", "radiacao_em")),
    "136": mc(
        "Uma pessoa tem um cilindro de raio **r** que só comporta **4/9** do volume V de que ela precisa. Ela compra outro cilindro de raio **R**, com a **mesma área lateral** do primeiro, que comporta **exatamente V**.\n\nA pergunta: quanto vale R/r?",
        "Chame de h e H as alturas dos cilindros.\n\n**1. Mesma área lateral:** 2πrh = 2πRH → **rh = RH**.\n\n**2. Razão dos volumes:**\nV₂ / V₁ = (πR²H) / (πr²h) = (R · RH) / (r · rh).\nComo RH = rh, sobra **V₂ / V₁ = R / r**.\n\n**3. Valores:** V₁ = (4/9)V e V₂ = V → V₂/V₁ = **9/4**.\n\nLogo, R/r = **9/4**. Resposta **E**.",
        {"A": "4/9 é a razão V₁/V₂, invertida.",
         "B": "5/9 é a fração que **faltava** de volume (1 − 4/9); não tem relação com os raios.",
         "C": "5/4 não sai das relações do problema.",
         "D": "3/2 é a raiz de 9/4: resultado de quem supõe que as alturas são iguais (aí a razão de volumes seria (R/r)²). Mas as alturas mudam, porque a área lateral é que se mantém."},
        "Escreva **todas** as condições como equações (área lateral igual, razão de volumes) e substitua uma na outra. Não suponha que as alturas são iguais.",
        [rec("cilindro", "correta"), rec("mem136", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Cilindros com mesma área lateral: razão de volumes igual à razão dos raios"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Razão entre volumes e entre raios")],
        "**Objetivo:** relacionar área lateral e volume de cilindros para obter a razão entre os raios.\n\n**O que facilita:** as fórmulas do cilindro são conhecidas.\n\n**O que dificulta:** é preciso manipular as expressões de forma algébrica, sem números; muitos alunos supõem alturas iguais e marcam D (3/2). A questão ficou entre as mais difíceis da prova pela escala do INEP.\n\n**Dados do INEP:** habilidade H12; dificílima.",
        "Enrole duas folhas de papel iguais, uma no sentido do comprimento e outra no da largura, formando dois cilindros com a mesma área lateral. Encha com arroz e compare os volumes. Depois prove algebricamente que a razão dos volumes é a razão dos raios.",
        "Embalagens cilíndricas (latas, potes) são projetadas pensando na relação entre material gasto (área) e volume armazenado.",
        recp("cilindro")),
    "137": mc(
        "Um matemático brasileiro recebeu a Medalha Fields em 2014 e um prêmio de cerca de **R$ 31,3 mil**.\n\nA pergunta: qual é o valor, em reais, representado pelo algarismo **1** nesse número?",
        "\"31,3 mil\" = 31,3 × 1.000 = **31.300** reais.\n\nNo número 31.300, da direita para a esquerda: 0 unidades, 0 dezenas, 3 centenas, **1 unidade de milhar**, 3 dezenas de milhar. O algarismo 1 está na casa do **milhar** e vale **1.000** reais. Resposta **D**.",
        {"A": "1 seria o valor se o algarismo estivesse na casa das unidades.",
         "B": "10 corresponde à casa das dezenas.",
         "C": "100 corresponde à casa das centenas (onde está o 3 depois da vírgula em \"31,3 mil\").",
         "E": "10.000 corresponde à casa das dezenas de milhar, onde está o primeiro 3."},
        "Quando aparecer \"mil\", \"milhão\" etc., **escreva o número por extenso em algarismos** antes de procurar as casas.",
        [rec("notacao_posicional", "correta"), rec("num_decimal", "dica"), rec("mem137", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Valor posicional de um algarismo em número escrito com \"mil\"")],
        "**Objetivo:** identificar o valor posicional de um algarismo num número escrito de forma abreviada.\n\n**O que facilita:** é um conteúdo do ensino fundamental.\n\n**O que dificulta:** a escrita \"31,3 mil\" com vírgula confunde quem não converte para 31.300.\n\n**Dados do INEP:** habilidade H1; facílima.",
        "Leve manchetes de jornal com valores como \"R$ 2,5 bilhões\" e \"1,2 mil pessoas\" e peça que os alunos reescrevam os números com todos os algarismos e identifiquem o valor de cada um.",
        "O matemático premiado foi Artur Avila, primeiro latino-americano a receber a Medalha Fields, considerada o maior prêmio da matemática.",
        recp("notacao_posicional", "num_decimal")),
    "138": mc(
        "O mosaico na malha quadriculada é formado por um **quadrado amarelo** no centro, **quatro triângulos lilás** ao redor dele e **quatro hexágonos verdes** por fora. O contorno externo do desenho é um octógono.\n\nA pergunta: quantos **polígonos regulares** contornados por linhas contínuas aparecem no desenho?",
        "Polígono regular tem **todos os lados iguais e todos os ângulos iguais**. Conferindo na malha:\n- **quadrado amarelo**: regular ✔.\n- **losango lilás** (o contorno formado pelos quatro triângulos juntos): seus lados são diagonais de quadradinhos da malha, todos iguais, com ângulos retos. É um **quadrado** girado ✔.\n- **triângulos lilás**: são triângulos retângulos, não equiláteros ✘.\n- **hexágonos verdes**: têm lados de tamanhos diferentes ✘.\n- **octógono externo**: tem lados retos de 2 unidades e lados diagonais de √2 unidades; os lados não são iguais ✘.\n\nTotal: **2** polígonos regulares. Resposta **A**.",
        {"B": "3 aparece quando se conta o octógono externo como regular. Ele não é: os lados inclinados são menores que os horizontais e verticais.",
         "C": "4 aparece quando se contam os quatro triângulos lilás como regulares; eles são retângulos isósceles, não equiláteros.",
         "D": "6 soma o quadrado aos quatro triângulos e ao octógono, mas nenhum destes é regular.",
         "E": "7 conta praticamente todas as figuras; os hexágonos e os triângulos não têm lados iguais."},
        "Use a malha para **medir** os lados: lado horizontal/vertical de n quadradinhos mede n; lado na diagonal de n quadradinhos mede n√2. Não confie só no \"jeitão\" da figura.",
        [rec("poligono_regular", "correta"), rec("octogono", "B"), rec("mem138", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Identificação de polígonos regulares numa malha quadriculada"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Comparação de lados retos e diagonais na malha")],
        "**Objetivo:** reconhecer polígonos regulares numa composição de figuras.\n\n**O que facilita:** a malha quadriculada permite conferir as medidas.\n\n**O que dificulta:** o octógono **parece** regular à primeira vista, e o quadrado lilás (formado pelos quatro triângulos) é fácil de não perceber por estar \"escondido\". O INEP classificou a questão como dificílima.\n\n**Dados do INEP:** habilidade H7; dificílima.",
        "Dê a figura impressa e peça que os alunos meçam os lados com régua e comparem com a malha. Depois desafie: como desenhar um octógono **regular** numa malha quadriculada? (Não é possível com vértices só nos cruzamentos; vale discutir por quê.)",
        "Mosaicos com octógonos e quadrados aparecem em pisos e azulejos; nos pisos reais, o octógono costuma ser regular, diferente do desenho da questão.",
        recp("poligono_regular", "octogono")),
    "139": mc(
        "Na tirinha, Caco e Tuca usam um mapa do tesouro que diz: \"ande **100 passos** ao norte e **50 passos** para leste\". Tuca reclama que o **passo** não é uma unidade do **Sistema Internacional (SI)**.\n\nA pergunta: qual é a unidade padrão no SI da grandeza medida em passos?",
        "\"Andar 100 passos\" mede uma **distância**, ou seja, um **comprimento**. A unidade de comprimento no SI é o **metro**. Resposta **A**.",
        {"B": "Grama mede **massa** (e a unidade de massa do SI é, na verdade, o quilograma).",
         "C": "Segundo mede **tempo**.",
         "D": "Metro cúbico mede **volume**.",
         "E": "Metro por segundo mede **velocidade**."},
        "Antes de escolher a unidade, descubra **qual grandeza** está sendo medida (comprimento, massa, tempo, volume...).",
        [rec("si", "correta"), rec("comprimento", "dica"), rec("mem139", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Unidade de comprimento no SI: metro")],
        "**Objetivo:** identificar a grandeza e sua unidade no SI.\n\n**O que facilita:** é um conceito básico.\n\n**O que dificulta:** praticamente nada.\n\n**Dados do INEP:** habilidade H10; \"para não zerar\" (a categoria mais fácil).",
        "Peça que cada aluno meça o próprio passo em metros e calcule quantos metros seriam os \"100 passos\" do mapa. Compare os resultados para mostrar por que unidades padronizadas são necessárias.",
        "O SI é revisado periodicamente; desde 2019, todas as suas unidades de base são definidas a partir de constantes da natureza, como a velocidade da luz no caso do metro.",
        recp("si", "comprimento")),
    "140": mc(
        "Cada escudo tem **4 regiões**. Há **3 cores**; cada região recebe uma cor, **regiões com lado em comum não podem ter a mesma cor**, e não pode haver dois escudos iguais. São **16 equipes**. Cinco pessoas deram argumentos sobre quantos escudos diferentes existem (18, 72, 81, 6 ou 12).\n\nA pergunta: qual argumento está correto?",
        "Olhando a Figura 1, chame as regiões de **T** (topo), **E1** (esquerda de cima), **E2** (esquerda de baixo) e **D** (direita). As vizinhanças (lado em comum) formam um **ciclo**: T–E1, E1–E2, E2–D, D–T. Os pares **T e E2** e **E1 e D** só se tocam num ponto, então **podem** ter a mesma cor.\n\nConte separando dois casos:\n\n**Caso 1: E1 e D com a mesma cor.** Escolha essa cor (3 opções). T é vizinho de E1 e D: 2 opções. E2 é vizinho de E1 e D: 2 opções. Total: 3 × 2 × 2 = **12**.\n\n**Caso 2: E1 e D com cores diferentes.** Escolha E1 (3) e D (2). T e E2 são vizinhos de ambos: cada um tem 1 opção (a terceira cor). Total: 3 × 2 × 1 × 1 = **6**.\n\nSoma: 12 + 6 = **18** escudos. Como 18 ≥ 16, **é viável**. Resposta **A** (argumento I).",
        {"B": "72 não corresponde à contagem com a regra de vizinhança; é um valor muito acima do possível.",
         "C": "81 = 3⁴ conta todas as pinturas possíveis, **sem** a regra de que vizinhas têm cores diferentes.",
         "D": "6 conta só os escudos com **exatamente duas** cores (E1 e D com uma cor, T e E2 com outra); esquece os que usam as três cores.",
         "E": "12 conta só os escudos com **exatamente três** cores; esquece os de duas cores, que também são permitidos (\"até três cores\")."},
        "Em contagem com restrições de vizinhança, **divida em casos** conforme as regiões não vizinhas tenham cores iguais ou diferentes. Depois some os casos.",
        [rec("coloracao_grafos", "correta"), rec("mem140", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Coloração de regiões vizinhas com restrição: divisão em casos"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Identificação de regiões com lado em comum")],
        "**Objetivo:** contar configurações com restrição de vizinhança e comparar com a quantidade necessária.\n\n**O que facilita:** a Figura 2 mostra exemplos válidos, inclusive com duas cores.\n\n**O que dificulta:** é preciso perceber quais regiões são vizinhas (algumas só se tocam num ponto) e dividir em casos. Os distratores D e E correspondem a contar só uma parte dos casos, e C a ignorar a restrição. O INEP classificou a questão como dificílima.\n\n**Dados do INEP:** habilidade H4; dificílima.",
        "Dê o escudo impresso e três lápis de cor e peça que os grupos encontrem todos os escudos possíveis. Compare a lista com a contagem por casos. Pode-se ligar ao problema das quatro cores de mapas.",
        "Problemas de coloração aparecem na montagem de horários escolares e na distribuição de frequências de rádio entre antenas vizinhas, para evitar conflitos.",
        recp("coloracao_grafos")),
}

salvar(PROVA, F)

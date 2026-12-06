#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 161 a 170."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D2_CD7"
MAT, BIO = "Matemática", "Biologia"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2026/dia-2-questao-{n}"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2026-dia-2/"
ASSP = "https://plataformaassaad.com.br/?p={p}"
MTX = "https://matrix.chapeudomago.com.br/enem/2026/regular/matematica/questao-{n}"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2026/segundo-dia/"
TMM = "https://www.todamateria.com.br/gabarito-extraoficial-enem-2026-prova-de-matematica-questoes-comentadas/"
WP = "https://pt.wikipedia.org/wiki/"

novo("tm_mt", "Gabarito comentado de Matemática do ENEM 2026 (Toda Matéria)", TMM, "comentario")
for n in (163, 167, 169, 170):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (caderno azul)", MEM.format(n=n), "comentario")
for n in (162, 165, 167, 170):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASS.format(n=n), "comentario")
for n, p in ((161, 86393), (168, 86400)):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASSP.format(p=p), "comentario")
for n in (163, 166, 167, 169, 170):
    novo(f"mtx{n}", f"Resolução comentada da questão {n} (MaTRIx)", MTX.format(n=n), "comentario")
novo("des161", "Questão 161 do caderno azul (Descomplica)", DES + "qual-expressao-algebrica-relaciona-o-valor-v-desse-carro-em/", "comentario")
novo("des165", "Questão 165 do caderno azul (Descomplica)", DES + "se-x-e-a-quantidade-de-blusas-vendidas-a-expressao-que-repre/", "comentario")
novo("des166", "Questão 166 do caderno azul (Descomplica)", DES + "apos-essa-reforma-as-medidas-das-areas-em-metro-quadrado-da/", "comentario")
novo("des168", "Questão 168 do caderno azul (Descomplica)", DES + "quantos-giros-completos-a-roda-traseira-deu-a-mais-que-a-dia/", "comentario")
novo("vw161", "ENEM 2026: modelo exponencial para depreciação (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/enem-2026-2o-dia-matematica-modelo-exponencial-para-depreciacao/amp/", "comentario")
novo("vw165", "ENEM 2026: resolução de porcentagem e lucro (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/enem-2026-2o-dia-matematica-resolucao-de-porcentagem-e-lucro/amp/", "comentario")
novo("bv168", "Comprimento da circunferência: cálculo passo a passo (Blog do Vestibular)", "https://www.blogdovestibular.com/questoes/comprimento-da-circunferencia-calculo-passo-a-passo-no-enem-2026-2o-dia.html", "comentario")
novo("depreciacao", "Depreciação", WP + "Deprecia%C3%A7%C3%A3o", "wikipedia")
novo("custos_auto", "Custos do automóvel (inclui desvalorização)", WP + "Custos_do_autom%C3%B3vel", "wikipedia")
novo("micrometro", "Micrômetro (unidade de medida)", WP + "Micr%C3%B3metro_(unidade_de_medida)", "wikipedia")
novo("escalas_num", "Escalas curta e longa (bilhão, trilhão)", WP + "Escalas_curta_e_longa", "wikipedia")
novo("matriz", "Matriz (matemática)", WP + "Matriz_(matem%C3%A1tica)", "wikipedia")
novo("porcentagem", "Porcentagem", WP + "%25", "wikipedia")
novo("planta_baixa", "Planta baixa", WP + "Planta_baixa", "wikipedia")
novo("escala", "Escala (medidas)", WP + "Escala_(medidas)", "wikipedia")
novo("antropofagico", "Movimento antropofágico (Abaporu)", WP + "Movimento_antropof%C3%A1gico", "wikipedia")
novo("semelhanca", "Semelhança (geometria)", WP + "Semelhan%C3%A7a_(geometria)", "wikipedia")
novo("circunferencia", "Circunferência", WP + "Circunfer%C3%AAncia", "wikipedia")
novo("desvio", "Desvio padrão", WP + "Desvio_padr%C3%A3o", "wikipedia")

F = {
    "161": mc(
        "Um carro novo custa **R$ 80.000**. Ao sair da loja, já perde **10%** do valor. Depois disso, perde **12% ao ano**.\n\nA pergunta: qual expressão dá o valor V do carro depois de t anos de uso?",
        "**1. Perda inicial:** 80.000 × (1 − 0,10) = 80.000 × 0,90 = **72.000**. Esse é o valor no início da contagem (t = 0).\n\n**2. Perda anual de 12%:** a cada ano, o carro mantém **88%** do valor que tinha. Multiplica-se por **0,88** a cada ano.\n\n**3. Depois de t anos:** **V = 72.000 · 0,88ᵗ**. Resposta **A**.",
        {"B": "0,12 é a parte que o carro **perde** por ano. Multiplicar por 0,12 deixaria só 12% do valor a cada ano.",
         "C": "0,78 = 1 − 0,10 − 0,12: soma as duas perdas como se acontecessem todo ano, e esquece que os 10% ocorrem uma só vez.",
         "D": "0,22 soma as duas taxas de perda e usa o resultado como fator: duplo erro.",
         "E": "Usa 0,12 como fator e ainda ignora a perda inicial de 10%."},
        "Perda de p% ao período → multiplique por **(1 − p/100)** a cada período. Uma perda que acontece **uma vez só** entra no valor inicial, não no expoente.",
        [rec("depreciacao", "enunciado"), rec("custos_auto", "dica"), rec("ass161", "analise", "Plataforma Assaad"), rec("vw161", "C", "Vestibulando Web")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função exponencial de depreciação"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Desconto percentual sucessivo")],
        "**Objetivo:** modelar depreciação com uma função exponencial.\n\n**O que facilita:** as alternativas mostram claramente as duas decisões (valor inicial e fator).\n\n**O que dificulta:** confundir taxa (0,12) com fator (0,88) e tratar a perda inicial como anual.",
        "Peça que os alunos montem uma tabela com o valor do carro em t = 0, 1, 2, 3 anos e comparem com uma depreciação linear (perder sempre o mesmo valor). Discuta qual modelo é mais realista.",
        "Tabelas de preços de carros usados mostram que a desvalorização é maior nos primeiros anos, o que combina com o modelo exponencial.",
        recp("depreciacao", "custos_auto"),
        (ASSP.format(p=86393), DES + "qual-expressao-algebrica-relaciona-o-valor-v-desse-carro-em/", "https://www.vestibulandoweb.com.br/questoes/enem-2026-2o-dia-matematica-modelo-exponencial-para-depreciacao/amp/")),
    "162": mc(
        "O diâmetro médio de uma mitocôndria é **0,75 micrômetro** (1 micrômetro = 1 milionésimo do metro = 10⁻⁶ m).\n\nA pergunta: quanto mede esse diâmetro em **milímetros**?",
        "1 mm = 10⁻³ m e 1 µm = 10⁻⁶ m. Então **1 µm = 10⁻³ mm** (o micrômetro é a milésima parte do milímetro).\n\n0,75 µm = 0,75 × 10⁻³ mm = **7,5 × 10⁻⁴ mm**. Resposta **C**.",
        {"A": "7,5 × 10⁻¹ é só reescrever 0,75, sem converter a unidade.",
         "B": "7,5 × 10⁻² erra a quantidade de casas: dividiria por 10, não por 1.000.",
         "D": "7,5 × 10⁻⁵ divide por 10.000 em vez de 1.000.",
         "E": "7,5 × 10⁻⁷ é a medida em **metros** (0,75 × 10⁻⁶ m), não em milímetros."},
        "Escreva as duas unidades em potências de 10 do metro e divida: µm/mm = 10⁻⁶/10⁻³ = 10⁻³.",
        [rec("micrometro", "correta"), rec("ass162", "analise", "Plataforma Assaad"), rec("tm_mt", "E", "Toda Matéria")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de micrômetro para milímetro"),
         cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Ordem de grandeza das organelas")],
        "**Objetivo:** converter unidades de comprimento usando notação científica.\n\n**O que facilita:** o texto dá a definição do micrômetro.\n\n**O que dificulta:** o sentido da conversão e a contagem das potências. A alternativa E é o valor em metros.",
        "Monte uma \"régua de potências de 10\" com objetos: célula (~10 µm), mitocôndria (~1 µm), vírus (~0,1 µm), fio de cabelo (~0,1 mm). Peça que os alunos convertam tudo para milímetros.",
        "Microscópios ópticos comuns mal conseguem mostrar mitocôndrias; para ver seus detalhes internos é preciso microscopia eletrônica.",
        recp("micrometro"),
        (ASS.format(n=162),)),
    "163": mc(
        "O texto diz que a expansão inicial do Universo, no Big Bang, durou menos de **um trilionésimo de segundo**. Um trilionésimo é a fração **1 / (1 seguido de zeros)**.\n\nA pergunta: quantos zeros tem esse denominador?",
        "No Brasil (escala curta), cada nome novo é **mil vezes** o anterior:\n- mil = 10³;\n- milhão = 10⁶;\n- bilhão = 10⁹;\n- **trilhão = 10¹²**.\n\nUm trilionésimo = 1/10¹² = 1/1.000.000.000.000: **12 zeros**. Resposta **C**.",
        {"A": "9 zeros é um **bilionésimo** (10⁹).",
         "B": "11 zeros não corresponde a nenhum nome da escala (seriam cem bilhões).",
         "D": "14 zeros seria cem trilhões.",
         "E": "15 zeros é um **quatrilhão** (10¹⁵)."},
        "Some 3 zeros a cada nome: mil (3), milhão (6), bilhão (9), trilhão (12), quatrilhão (15).",
        [rec("escalas_num", "correta"), rec("mem163", "analise", "Memorize Vestibular"), rec("mtx163", "A", "MaTRIx")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Potências de 10 e nomes dos números grandes"),
         cl("Física", "Conhecimentos básicos e fundamentais", "Notação Científica", "Trilionésimo como 10⁻¹²")],
        "**Objetivo:** relacionar o nome de um número grande à potência de 10 correspondente.\n\n**O que facilita:** é questão direta.\n\n**O que dificulta:** confundir bilhão e trilhão. Vale lembrar que em Portugal (escala longa) \"bilião\" é 10¹², o que pode confundir quem lê textos portugueses.",
        "Peça que os alunos escrevam por extenso e em potência de 10 valores de notícias (PIB, população mundial, distância ao Sol) e identifiquem o nome correto de cada um.",
        "Números enormes e minúsculos aparecem em notícias de economia e de ciência; a notação científica evita erros de leitura.",
        recp("escalas_num"),
        (MEM.format(n=163), MTX.format(n=163))),
    "164": mc(
        "Cinco diretores (D₁ a D₅) deram notas de 0 a 5 a cinco candidatos (C₁ a C₅). Na tabela, a **linha i** é o candidato Cᵢ e a **coluna j** é o diretor Dⱼ:\n\n- C₁: 3, 4, 0, 5, 1\n- C₂: 2, 3, 2, 4, 3\n- C₃: 4, 3, 1, 0, 2\n- C₄: 1, 2, 2, 2, 4\n- C₅: 0, 2, 3, 3, 5\n\nD₁ escolhe primeiro o candidato com sua maior nota; depois D₂ escolhe entre os restantes; e assim por diante. Quem fica para D₅?",
        "Leia **colunas** (as notas de cada diretor) e vá eliminando quem já foi escolhido:\n- **D₁** (coluna 1: 3, 2, 4, 1, 0): maior nota 4 → **C₃**;\n- **D₂** (coluna 2, sem C₃: C₁ = 4, C₂ = 3, C₄ = 2, C₅ = 2) → **C₁**;\n- **D₃** (coluna 3, restam C₂ = 2, C₄ = 2, C₅ = 3) → **C₅**;\n- **D₄** (coluna 4, restam C₂ = 4, C₄ = 2) → **C₂**;\n- **D₅** fica com quem sobrou: **C₄**. Resposta **D**.",
        {"A": "C₁ é escolhido por D₂. Quem marca A pode ter lido a coluna 5 sem eliminar ninguém (C₁ tem nota baixa ali, mas isso não importa).",
         "B": "C₂ é escolhido por D₄.",
         "C": "C₃ é o primeiro escolhido, por D₁.",
         "E": "C₅ tem a maior nota de D₅ (5), mas já foi escolhido por D₃. É o erro de não eliminar os já escolhidos."},
        "Em escolhas em sequência, **risque** cada candidato escolhido antes de passar ao próximo diretor.",
        [rec("matriz", "correta"), rec("tm_mt", "analise", "Toda Matéria")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela em linhas e colunas (matriz de notas)"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de valores com eliminação sucessiva")],
        "**Objetivo:** ler uma tabela organizada como matriz e aplicar um procedimento de escolha em etapas.\n\n**O que facilita:** não há contas.\n\n**O que dificulta:** ler **colunas** (diretores) e não linhas, e lembrar de eliminar os escolhidos. A alternativa E é a armadilha principal.",
        "Encene a escolha com cinco alunos \"diretores\" e cinco \"candidatos\". Depois mude a ordem dos diretores e veja se o resultado muda (muda), discutindo justiça em processos de seleção.",
        "Algoritmos de alocação (vagas em universidades pelo Sisu, residência médica) usam ideias parecidas de escolha em ordem e eliminação.",
        recp("matriz"),
        (TMM,)),
    "165": mc(
        "Uma loja vende blusas (lucro R$ 10) e vestidos (lucro R$ 30), pagos em dinheiro. No **cartão**, o lucro de cada peça é **10% menor**. No mês: **1.800 peças**, x blusas (todas em dinheiro) e, dos vestidos, só **1/3 em dinheiro**.\n\nA pergunta: qual expressão dá o lucro total?",
        "**Blusas:** x peças × R$ 10 = **10x**.\n\n**Vestidos:** 1.800 − x peças.\n- 1/3 em dinheiro: lucro R$ 30;\n- 2/3 no cartão: lucro 30 × 0,9 = R$ 27.\n\nLucro médio por vestido: (1/3)·30 + (2/3)·27 = 10 + 18 = **R$ 28**.\n\nLucro dos vestidos: 28(1.800 − x) = 50.400 − 28x.\n\n**Total:** 10x + 50.400 − 28x = **50.400 − 18x**. Resposta **C**.",
        {"A": "21.600 − 2x não corresponde a lucros coerentes com os dados.",
         "B": "48.600 − 18x usa R$ 27 para os vestidos como se todos fossem no cartão (27 × 1.800 = 48.600), mas não acerta o coeficiente de x de forma coerente.",
         "D": "52.200 − 19x mistura as proporções de dinheiro e cartão de forma errada.",
         "E": "54.000 − 20x trata todos os vestidos como pagos em dinheiro (30 × 1.800), ignorando o desconto do cartão."},
        "Quando um grupo se divide em partes com valores diferentes, calcule o **valor médio por peça** daquele grupo antes de montar a expressão.",
        [rec("porcentagem", "dica"), rec("ass165", "analise", "Plataforma Assaad"), rec("vw165", "E", "Vestibulando Web"), rec("des165", "B", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Expressão algébrica do lucro com duas formas de pagamento"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Redução percentual do lucro")],
        "**Objetivo:** montar uma expressão algébrica com porcentagens e frações de um total.\n\n**O que facilita:** os números dão um lucro médio inteiro (R$ 28).\n\n**O que dificulta:** aplicar o 1/3 só aos vestidos e o desconto só ao cartão. As justificativas de A, B e D são reconstruções prováveis.",
        "Peça que os alunos testem a expressão com um valor de x (por exemplo, 300 blusas) e confirmem o lucro calculando tudo à mão. Testar valores é uma boa forma de conferir alternativas algébricas.",
        "Lojas pagam taxas às operadoras de cartão, por isso muitas oferecem desconto para pagamento em dinheiro ou Pix.",
        recp("porcentagem"),
        (ASS.format(n=165), DES + "se-x-e-a-quantidade-de-blusas-vendidas-a-expressao-que-repre/", "https://www.vestibulandoweb.com.br/questoes/enem-2026-2o-dia-matematica-resolucao-de-porcentagem-e-lucro/amp/")),
    "166": mc(
        "Um engenheiro tem um móvel de cozinha em **L**, que ocupa um quadrado de **3,5 m × 3,5 m** e não pode ser desmontado. No novo apartamento:\n- a **cozinha** (2 m × 2 m) fica no canto superior direito;\n- a **sala** (6,5 m × 4 m, sem o canto ocupado pelo quarto) fica à esquerda;\n- o **quarto** (4 m × 4 m) fica abaixo da cozinha, avançando 2 m para a esquerda.\n\nEle vai aumentar a cozinha avançando sobre a sala e o quarto, só o necessário, mantendo **cozinha e quarto retangulares**. Quais serão as áreas da sala e do quarto?",
        "**1. Cozinha nova:** precisa ter 3,5 m × 3,5 m: cresce **1,5 m para a esquerda** (sobre a sala) e **1,5 m para baixo** (sobre o quarto).\n\n**2. Quarto:** perde uma faixa de 1,5 m no topo. Para continuar retangular, a faixa precisa ocupar **toda a largura** do quarto (4 m): quarto novo = 4 × (4 − 1,5) = 4 × 2,5 = **10 m²**.\n\n**3. Sala:**\n- área original: 6,5 × 4 = 26, menos o canto do quarto (2 × 2 = 4) → **22 m²**;\n- perde para a cozinha 1,5 × 2 = **3 m²** (parte acima do quarto);\n- ganha o pedaço do quarto que sobrou à esquerda da cozinha: 0,5 × 1,5 = **0,75 m²**.\n\nSala nova = 22 − 3 + 0,75 = **19,75 m²**. Resposta **D**.",
        {"A": "9,75 e 37,50 misturam áreas de cômodos diferentes; 37,5 é maior que o apartamento permite para um quarto.",
         "B": "9,75 para a sala esquece que a sala original já tinha 22 m².",
         "C": "19,00 para a sala esquece os 0,75 m² que a sala ganha; 10,75 para o quarto deixa o quarto em forma de L (não retangular).",
         "E": "2,00 e 3,75 parecem ser **pedaços** transferidos, não as áreas finais."},
        "Desenhe a planta nova antes de calcular. A condição \"quarto retangular\" obriga o corte a atravessar o quarto de lado a lado.",
        [rec("planta_baixa", "enunciado"), rec("mtx166", "analise", "MaTRIx"), rec("des166", "C", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Áreas de cômodos após reforma em planta baixa")],
        "**Objetivo:** interpretar uma planta baixa e recalcular áreas após uma modificação.\n\n**O que facilita:** todas as medidas são múltiplos de 0,5 m.\n\n**O que dificulta:** muito: visualizar o novo desenho, perceber que o quarto perde uma faixa inteira (por ser retangular) e que a sala ganha um pequeno retângulo de 0,75 m². A alternativa C é o resultado de quem esquece esse detalhe.\n\n**Observação:** as justificativas de A, B e E são reconstruções prováveis.",
        "Dê a planta em papel quadriculado (cada quadrado = 0,5 m) e peça que os alunos recortem o móvel em escala e tentem encaixá-lo, redesenhando as paredes.",
        "Reformas de apartamentos pequenos costumam integrar cozinha e sala; o cálculo de áreas define custos de piso, pintura e o valor do imóvel.",
        recp("planta_baixa"),
        (MTX.format(n=166), DES + "apos-essa-reforma-as-medidas-das-areas-em-metro-quadrado-da/")),
    "167": mc(
        "O quadro **Abaporu**, de Tarsila do Amaral, mede **85 cm × 73 cm**. Uma figurinha retangular, **proporcional** ao quadro, deve ter área de **62,05 cm²**.\n\nA pergunta: qual é a escala da figurinha?",
        "**1. Área do quadro:** 85 × 73 = **6.205 cm²**.\n\n**2. Razão das áreas:** 62,05 ÷ 6.205 = **1/100**.\n\n**3. Razão dos comprimentos:** em figuras semelhantes, a razão das áreas é o **quadrado** da razão dos comprimentos. √(1/100) = **1/10**.\n\nEscala **1 : 10** (a figurinha mede 8,5 cm × 7,3 cm). Resposta **D**.",
        {"A": "1 : 2,5 não corresponde à razão entre as áreas dadas.",
         "B": "1 : 3,9 não corresponde à razão correta.",
         "C": "1 : 5 daria figurinha de 17 cm × 14,6 cm, com área de 248,2 cm².",
         "E": "1 : 100 é a razão entre as **áreas**. A escala é a razão entre **comprimentos**: a raiz quadrada."},
        "Escala é razão de **comprimentos**. Se você tem razão de **áreas**, tire a **raiz quadrada**.",
        [rec("semelhanca", "correta"), rec("escala", "dica"), rec("antropofagico", "enunciado"), rec("mem167", "analise", "Memorize Vestibular"), rec("ass167", "E", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala a partir da razão entre áreas"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Razão de semelhança e razão de áreas")],
        "**Objetivo:** relacionar razão de áreas e escala (razão linear).\n\n**O que facilita:** a razão de áreas dá exatamente 1/100.\n\n**O que dificulta:** a alternativa E (1:100) é a armadilha de quem usa a razão das áreas como escala. As justificativas de A, B e C são reconstruções prováveis.",
        "Peça que os alunos façam miniaturas de uma obra de arte em escalas 1:5 e 1:10 e comparem as áreas. A relação \"escala ao quadrado\" aparece na prática.",
        "O Abaporu (1928) é símbolo do modernismo brasileiro e inspirou o Manifesto Antropófago de Oswald de Andrade; hoje está no MALBA, em Buenos Aires.",
        recp("semelhanca", "escala", "antropofagico"),
        (MEM.format(n=167), ASS.format(n=167), MTX.format(n=167))),
    "168": mc(
        "Uma moto tem roda **dianteira** com diâmetro de **0,8 m** e roda **traseira** com **0,6 m**. Ela percorre **3.600 m** em linha reta. Use π = 3.\n\nA pergunta: quantas voltas completas a roda traseira dá **a mais** que a dianteira?",
        "Em cada volta, a roda avança o comprimento da sua circunferência: **C = π · d**.\n- dianteira: 3 × 0,8 = **2,4 m** por volta → 3.600 ÷ 2,4 = **1.500 voltas**;\n- traseira: 3 × 0,6 = **1,8 m** por volta → 3.600 ÷ 1,8 = **2.000 voltas**.\n\nDiferença: 2.000 − 1.500 = **500**. Resposta **A**.",
        {"B": "1.000 aparece de quem usa o raio no lugar do diâmetro numa das rodas ou erra o comprimento da circunferência.",
         "C": "1.500 é o número de voltas da **dianteira**, não a diferença.",
         "D": "2.917 não corresponde a um cálculo coerente (pode vir de usar fórmulas de área em vez de comprimento).",
         "E": "5.833 também vem de usar a fórmula errada (área do círculo ou raio trocado)."},
        "Uma volta da roda = **π × diâmetro**. Roda menor dá **mais** voltas para a mesma distância.",
        [rec("circunferencia", "correta"), rec("ass168", "analise", "Plataforma Assaad"), rec("bv168", "dica", "Blog do Vestibular"), rec("des168", "C", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Comprimento da circunferência e número de voltas de uma roda")],
        "**Objetivo:** usar o comprimento da circunferência para contar voltas.\n\n**O que facilita:** π = 3 e divisões exatas.\n\n**O que dificulta:** quase nada; a C (voltas da dianteira) pega quem para no meio. As justificativas de B, D e E são reconstruções prováveis.",
        "Meça com barbante a circunferência de uma roda de bicicleta e conte quantas voltas ela dá num trecho do pátio. Compare com o cálculo.",
        "O velocímetro e o hodômetro de veículos funcionam contando voltas das rodas; trocar o tamanho do pneu altera a medição.",
        recp("circunferencia"),
        (ASSP.format(p=86400), DES + "quantos-giros-completos-a-roda-traseira-deu-a-mais-que-a-dia/", "https://www.blogdovestibular.com/questoes/comprimento-da-circunferencia-calculo-passo-a-passo-no-enem-2026-2o-dia.html")),
    "169": mc(
        "Segundo a matemática Hannah Fry, num site de relacionamentos, a popularidade depende do **desvio padrão** das notas de atratividade: **quanto mais espalhadas** as notas, mais popular. As notas vão de −1 a 1, e os gráficos mostram as frequências de cada nota para 5 usuários:\n- **1:** todas as notas 0;\n- **2:** metade −1 e metade 1;\n- **3:** 20% em cada nota (−1, −0,5, 0, 0,5, 1);\n- **4:** concentradas no 0 (40%), menos nas pontas;\n- **5:** 30% em −1 e em 1, 15% em −0,5 e 0,5, 10% em 0.",
        "Todos os usuários têm **média 0** (os gráficos são simétricos). O desvio padrão mede o quanto as notas se **afastam da média**.\n- usuário 1: nenhuma dispersão (desvio 0);\n- usuário 2: **todas** as notas estão no ponto mais distante possível da média (−1 ou 1): desvio padrão = **1**, o maior possível nessa escala;\n- usuários 3, 4 e 5: parte das notas está perto do centro, o que reduz o desvio.\n\nMaior desvio padrão: **usuário 2**. Resposta **B**.",
        {"A": "O usuário 1 tem desvio padrão zero: todas as notas iguais. É o **menos** popular pelo critério.",
         "C": "O usuário 3 tem notas espalhadas por todos os valores, mas parte delas está perto de 0; o desvio é menor que o do 2.",
         "D": "O usuário 4 tem notas concentradas no centro: desvio pequeno.",
         "E": "O usuário 5 tem muitas notas nas pontas, mas ainda 40% fora delas; o desvio é menor que 1."},
        "Desvio padrão grande = valores **longe da média**. Procure o gráfico com as barras mais \"nas pontas\".",
        [rec("desvio", "correta"), rec("mem169", "analise", "Memorize Vestibular"), rec("mtx169", "E", "MaTRIx")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "desvios e variância", "Comparação de desvios padrão por gráficos de frequência")],
        "**Objetivo:** comparar dispersões a partir de distribuições de frequência, sem necessariamente calcular.\n\n**O que facilita:** dá para resolver visualmente.\n\n**O que dificulta:** a intuição de que \"mais notas diferentes\" (usuário 3) significa mais dispersão; o que importa é a **distância à média**.",
        "Peça que os alunos calculem a variância dos usuários 2 e 3 (1 e 0,5) e comparem. Depois discutam: por que notas polarizadas aumentariam a popularidade, segundo Fry?",
        "A palestra de Hannah Fry sobre matemática do amor é um exemplo de como a estatística ajuda a interpretar comportamentos em aplicativos.",
        recp("desvio"),
        (MEM.format(n=169), MTX.format(n=169))),
    "170": mc(
        "A planta de uma escola está numa malha quadriculada em que **cada quadrado tem 10 cm** e a **escala é 1:80**. O **refeitório** (em amarelo) ocupa **1 quadrado de largura por 2 de altura** na planta. Ele será reduzido em **25%** da área real.\n\nA pergunta: qual será a nova área real do refeitório?",
        "**1. Medidas no desenho:** 10 cm × 20 cm.\n\n**2. Medidas reais (escala 1:80):** 10 × 80 = 800 cm = **8 m**; 20 × 80 = 1.600 cm = **16 m**.\n\n**3. Área real:** 8 × 16 = **128 m²**.\n\n**4. Redução de 25%:** 128 × 0,75 = **96 m²**. Resposta **D**.",
        {"A": "160 m² = 128 × 1,25: **aumenta** 25% em vez de reduzir.",
         "B": "150 m² não corresponde a uma leitura correta da planta.",
         "C": "120 m² sai de contagem de quadrados ou de escala errada.",
         "E": "72 m² aplica a redução duas vezes (128 × 0,75 × 0,75) ou usa medidas trocadas."},
        "Converta **comprimentos** pela escala e só depois calcule a área. (Se converter a área, multiplique pelo **quadrado** da escala.)",
        [rec("escala", "correta"), rec("mem170", "analise", "Memorize Vestibular"), rec("ass170", "A", "Plataforma Assaad"), rec("mtx170", "dica", "MaTRIx")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Área real a partir de planta em escala"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Redução percentual de área")],
        "**Objetivo:** usar escala para obter medidas reais, calcular área e aplicar redução percentual.\n\n**O que facilita:** o refeitório ocupa quadrados inteiros da malha.\n\n**O que dificulta:** aplicar a escala às medidas lineares e lembrar que reduzir 25% é multiplicar por 0,75. As justificativas de B, C e E são reconstruções prováveis.",
        "Peça que os alunos desenhem a planta da sala de aula em escala 1:50 em papel quadriculado e calculem a área real a partir do desenho.",
        "Projetos de escolas públicas seguem normas de área mínima por aluno para refeitórios e salas; cortes de orçamento costumam afetar exatamente esses espaços.",
        recp("escala", "planta_baixa"),
        (MEM.format(n=170), ASS.format(n=170), MTX.format(n=170))),
}

salvar(PROVA, F)

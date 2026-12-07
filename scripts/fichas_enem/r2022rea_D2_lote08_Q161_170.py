#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 161 a 170.

A cota de buscas da sessão acabou antes deste lote: só entram links que já tinham
aparecido em buscas anteriores. Cada questão foi resolvida duas vezes, por caminhos
diferentes (regra 8 de docs/comentarios_enem.md).
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG, AG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                          "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos",
                          "Conhecimentos algébricos/geométricos")
CAT = "https://plataformaassaad.com.br/category/questoes/enem-2022-ppl/"
A164 = "https://plataformaassaad.com.br/?p=20835"
SEM = ("\n\n**Fontes:** não localizamos nesta sessão uma resolução publicada desta questão específica; "
       "ela foi resolvida duas vezes, por caminhos diferentes, e as contas dos distratores foram conferidas em Python.")

novo("ass_cat", "Questões do ENEM 2022 PPL resolvidas, lista por questão (Plataforma Assaad)", CAT, "comentario")
novo("ass164", "Questão 164 do ENEM 2022 PPL, dia 2: resolução comentada (Plataforma Assaad)", A164, "comentario")
novo("ag_prismas", "Prismas: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/espacial/prismas.php", "comentario")
novo("ag_desconto", "Porcentagem e desconto: questões do ENEM (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/matematica-3/matematica-financeira/desconto.php", "comentario")
novo("ag_eq1", "Equação do primeiro grau: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/basica/equacao-do-primeiro-grau.php", "comentario")


F = {
    "161": mc(
        "O diâmetro médio de uma hemácia é **7,8 × 10⁻⁶ m**. Esse número pode ser escrito como a fração **78/d**.\n\nA pergunta: quanto vale d?",
        "Escreva 7,8 como 78/10:\n\n7,8 × 10⁻⁶ = (78/10) × (1/10⁶) = 78/10⁷.\n\nLogo, d = 10⁷ = **10.000.000**. Resposta **D**.\n\n(Conferindo: 78 ÷ 10.000.000 = 0,0000078 = 7,8 × 10⁻⁶.)",
        {"A": "10.000 = 10⁴ daria 78/10⁴ = 7,8 × 10⁻³ (mil vezes maior que o certo).",
         "B": "100.000 = 10⁵ daria 7,8 × 10⁻⁴.",
         "C": "1.000.000 = 10⁶ é o erro mais comum: usa o 10⁶ do enunciado e esquece que 78 é **10 vezes** 7,8. Daria 7,8 × 10⁻⁵.",
         "E": "100.000.000 = 10⁸ daria 7,8 × 10⁻⁷ (dez vezes menor)."},
        "Ao trocar 7,8 por 78, você **multiplicou por 10**; compense dividindo por mais um 10 (10⁶ vira 10⁷).",
        [rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Notação científica e potências de 10 negativas")],
        "**Objetivo:** converter notação científica em fração com potência de 10.\n\n**O que facilita:** a conta é curta.\n\n**O que dificulta:** o deslocamento da vírgula; C atrai quem copia o 10⁶ do enunciado." + SEM + " Caminho 2: 7,8 × 10⁻⁶ = 0,0000078; contando as casas decimais até o 78, são 7 casas → 78/10⁷.\n\n**Dados do INEP:** H1 (reconhecer, no contexto social, diferentes significados e representações dos números e operações); dificuldade mediana.",
        "Peça que os alunos expressem em notação científica tamanhos de bactérias, vírus e células, e comparem quantas hemácias caberiam enfileiradas em 1 cm (cerca de 1.280).",
        "O hemograma informa o volume médio das hemácias (VCM); valores fora do normal ajudam a diagnosticar tipos de anemia.",
        recp("ass_cat"),
        (CAT,)),
    "162": mc(
        "Uma doceira tem **2 kg de chocolate** e **1 L de creme de leite**. Cada bombom leva **34 g de chocolate** e **12 mL de creme**.\n\nA pergunta: quantos bombons completos ela consegue fazer?",
        "**1. Pelo chocolate:** 2 kg = 2.000 g → 2.000 ÷ 34 ≈ 58,8 → **58 bombons**.\n\n**2. Pelo creme:** 1 L = 1.000 mL → 1.000 ÷ 12 ≈ 83,3 → **83 bombons**.\n\n**3. Quem limita:** o ingrediente que acaba primeiro, o chocolate. Ela faz **58** bombons (sobra creme). Resposta **C**.",
        {"A": "5 sai de tratar 2 kg como 200 g (200 ÷ 34 ≈ 5,9): erro de conversão de unidade.",
         "B": "8 sai de tratar 1 L como 100 mL (100 ÷ 12 ≈ 8,3): erro de conversão de unidade.",
         "D": "71 ≈ (58,8 + 83,3) ÷ 2: média das duas quantidades, que não tem sentido aqui.",
         "E": "83 é o limite do creme; mas o chocolate acaba antes, no 58º bombom."},
        "Com dois ingredientes, calcule quantas porções cada um rende e fique com o **menor** (o ingrediente limitante).",
        [rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, NUM, "razões e proporções", "Ingrediente limitante numa receita"),
         cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Conversão kg → g e L → mL")],
        "**Objetivo:** converter unidades e identificar o fator limitante.\n\n**O que facilita:** divisões simples.\n\n**O que dificulta:** lembrar de arredondar para baixo e escolher o menor valor; E atrai quem calcula só o creme." + SEM + " Caminho 2: 58 bombons usam 1.972 g de chocolate (sobram 28 g, menos que 34) e 696 mL de creme (cabe).\n\n**Dados do INEP:** H12 (resolver situação-problema que envolva medidas de grandezas); fácil.",
        "Use uma receita real de bolo ou pão e peça que os alunos calculem quantas receitas dá para fazer com os ingredientes de um pacote de cada. Ligue ao conceito de reagente limitante na Química.",
        "Pequenos produtores de doces calculam rendimento e custo por unidade para precificar; o cálculo do ingrediente limitante evita desperdício na compra.",
        recp("ass_cat"),
        (CAT,)),
    "163": mc(
        "Um clube vai pintar **560 m² de parede** e **260 m² de teto**, gastando o mínimo. Paredes: tinta I (lata de R$ 180, rende 220 m²), II (R$ 350, 450 m²) ou III (R$ 650, 550 m²). Teto: X (R$ 70, 80 m²) ou Y (R$ 85, 90 m²). Só se compram latas inteiras.\n\nA pergunta: quais tintas escolher?",
        "**Paredes (560 m²):**\n- I: 560 ÷ 220 = 2,5 → **3 latas** → R$ 540;\n- II: 560 ÷ 450 = 1,2 → 2 latas → R$ 700;\n- III: 560 ÷ 550 = 1,02 → 2 latas → R$ 1.300.\nMais barata: **I**.\n\n**Teto (260 m²):**\n- X: 260 ÷ 80 = 3,25 → 4 latas → R$ 280;\n- Y: 260 ÷ 90 = 2,9 → **3 latas** → R$ 255.\nMais barata: **Y**.\n\nResposta: I e Y, **B**.",
        {"A": "Acerta a parede (I), mas no teto escolhe X, que é mais barato **por m²** (R$ 0,875 contra R$ 0,944). Com latas inteiras, X exige 4 latas (R$ 280) e Y, 3 (R$ 255).",
         "C": "II e X são as mais baratas **por m²** (R$ 0,78 e R$ 0,875), sem considerar que só se compram latas inteiras.",
         "D": "II e Y são as mais baratas **por litro** (R$ 17,50 e R$ 17,00); mas o que importa é a área pintada e o número de latas.",
         "E": "III e Y são as embalagens que pintam a **maior área por lata** (550 m² e 90 m²): é a escolha de quem compara só o rendimento de cada lata, sem olhar o preço. A tinta III sai a R$ 1.300 (2 latas), a mais cara para as paredes."},
        "Quando só se compram embalagens inteiras, **arredonde para cima** e compare o **gasto total**, não o preço por m².",
        [rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, NUM, "razões e proporções", "Rendimento de tinta e número de latas"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Arredondamento para cima e comparação de custos")],
        "**Objetivo:** comparar custos considerando embalagens inteiras.\n\n**O que facilita:** são poucos produtos.\n\n**O que dificulta:** a armadilha do custo por m² (C) e por litro (D), que mudam a escolha. Contas conferidas em Python." + SEM + " Caminho 2: custo por m² efetivamente comprado (I: 540/660; Y: 255/270) e comparação direta dos totais R$ 540 + R$ 255 = R$ 795, o menor entre as combinações.\n\n**Dados do INEP:** H17 (analisar informações envolvendo a variação de grandezas como recurso para a construção de argumentação); dificuldade mediana.",
        "Leve folhetos de lojas de tinta e peça um orçamento para pintar a sala de aula, considerando duas demãos e latas inteiras.",
        "Fabricantes informam o rendimento por demão na lata; na prática, o rendimento varia com a superfície, e é comum comprar uma margem extra.",
        recp("ass_cat"),
        (CAT,)),
    "164": mc(
        "Um escritório tem **40 lâmpadas de 600 lúmens**. O gerente quer trocar por lâmpadas fluorescentes de **1.600 lúmens** e **aumentar a luz em 50%**.\n\nA pergunta: qual a quantidade mínima de lâmpadas novas?",
        "**1. Luz atual:** 40 × 600 = **24.000 lúmens**.\n\n**2. Meta (+50%):** 24.000 × 1,5 = **36.000 lúmens**.\n\n**3. Lâmpadas:** 36.000 ÷ 1.600 = 22,5 → como não existe meia lâmpada, **23**. Resposta **E**.",
        {"A": "10 = 24.000 ÷ (1.600 × 1,5): **divide** pelo aumento de 50% em vez de multiplicar.",
         "B": "Não identificamos um erro comum que leve a 14.",
         "C": "15 = 24.000 ÷ 1.600: só mantém a luz atual, sem o aumento de 50%.",
         "D": "Não identificamos um erro comum que leve a 16."},
        "Calcule o **total desejado** primeiro (atual × 1,5), depois divida pela luz de cada lâmpada e **arredonde para cima**.",
        [rec("ass164", "correta", "Plataforma Assaad"), rec("ag_desconto", "dica", "Projeto Agatha Edu")],
        [cl(MAT, NUM, "porcentagem e juros", "Aumento de 50% na energia luminosa"),
         cl(MAT, NUM, "razões e proporções", "Número de lâmpadas para atingir uma meta")],
        "**Objetivo:** aplicar acréscimo percentual e divisão com arredondamento para cima.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** lembrar do aumento de 50% (C) e arredondar 22,5 para cima. Resolvemos também por proporção: cada fluorescente vale 1.600/600 ≈ 2,67 incandescentes; 60 incandescentes (40 × 1,5) ÷ 2,67 = 22,5 → 23.\n\n**Observação:** o enunciado chama o lúmen de \"unidade de energia luminosa\"; a rigor, lúmen mede fluxo luminoso (quantidade de luz emitida por segundo). Não muda a conta.\n\n**Dados do INEP:** H5 (avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos); dificuldade mediana.",
        "Peça que os alunos olhem a embalagem de lâmpadas LED, que informa os lúmens, e comparem com a potência em watts. Calculem lúmens por watt de diferentes tipos.",
        "Hoje as fluorescentes também estão sendo substituídas por LED, que dá mais lúmens por watt e não contém mercúrio.",
        recp("ass164"),
        (A164,)),
    "165": mc(
        "Numa escola, **três em cada dez** estudantes fazem curso de língua estrangeira.\n\nA pergunta: que porcentagem do total isso representa?",
        "Três em cada dez = 3/10 = 0,3 = **30%** (porcentagem = \"em cada cem\": 3/10 = 30/100). Resposta **D**.",
        {"A": "0,3% esquece de multiplicar por 100: 0,3 é a fração decimal, não a porcentagem.",
         "B": "0,33% confunde com 1/3 e ainda esquece de multiplicar por 100.",
         "C": "3% lê \"três em cada dez\" como \"três em cada cem\".",
         "E": "33% corresponde a 1/3 (três em cada nove, ou um em cada três), não a três em cada dez."},
        "\"x em cada 10\" → multiplique por 10 para ter \"em cada 100\": 3 em 10 = 30 em 100 = 30%.",
        [rec("ag_desconto", "dica", "Projeto Agatha Edu")],
        [cl(MAT, NUM, "porcentagem e juros", "Fração 3/10 como porcentagem")],
        "**Objetivo:** converter uma razão em porcentagem.\n\n**O que facilita:** é uma das conversões mais simples.\n\n**O que dificulta:** quase nada; A e C são erros de casa decimal." + SEM + " Caminho 2: numa escola de 1.000 alunos, 300 fazem curso; 300/1.000 = 30%.\n\n**Dados do INEP:** H1 (reconhecer, no contexto social, diferentes significados e representações dos números e operações); fácil.",
        "Faça uma pesquisa rápida na turma (quem pratica esporte, quem tem irmãos) e peça que os alunos expressem o resultado como fração, decimal e porcentagem.",
        "Pesquisas educacionais mostram que poucos brasileiros falam inglês com fluência; cursos de idiomas e o ensino na escola pública são temas de políticas educacionais.",
        recp("ag_desconto"),
        (CAT,)),
    "166": mc(
        "A trajetória de uma pessoa que pula de um andaime é uma parábola y = f(x) = ax² + bx + c. O pulo começa em x = 0 (na beira do andaime, a cerca de 0,8 m de altura) e termina quando ela chega ao chão, na raiz positiva x₂ (perto de 1,8 m).\n\nA pergunta: qual deve ser o domínio da função para a situação ser real?",
        "A função só descreve o pulo **enquanto ele acontece**: começa em **x = 0** (saída do andaime) e termina em **x = x₂** (quando y = 0, a pessoa toca o chão). Antes de 0 a pessoa ainda não pulou; depois de x₂, a parábola daria altura negativa (abaixo do chão), o que não existe.\n\nDomínio: **{x ∈ ℝ | 0 ≤ x ≤ x₂}**. Resposta **B**.",
        {"A": "{x₂} é só o ponto de chegada; o domínio precisa conter **todo** o trajeto.",
         "C": "A raiz negativa x₁ fica atrás do andaime, onde a pessoa nunca esteve; o pulo começa em x = 0.",
         "D": "x ≥ 0 inclui pontos depois da chegada ao chão, onde a parábola daria alturas negativas.",
         "E": "ℝ inteiro é o domínio da expressão matemática, não o da situação real."},
        "Em problemas reais, o domínio é onde a situação **acontece de fato**: do início (x = 0) até o fim (chegada ao chão).",
        [rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Domínio de uma função quadrática num contexto real"),
         cl(MAT, ALG, "gráficos e funções", "Restrição do domínio pela situação física")],
        "**Objetivo:** interpretar domínio de função num modelo real.\n\n**O que facilita:** o gráfico mostra início e fim do pulo.\n\n**O que dificulta:** separar o domínio \"matemático\" (ℝ) do domínio \"da situação\"; C atrai quem lembra das duas raízes da parábola. Teve baixo índice de acerto." + SEM + " Caminho 2: os pontos do gráfico que representam a pessoa estão entre (0; 0,8) e (x₂; 0); projetando no eixo x, obtém-se [0, x₂].\n\n**Dados do INEP:** H22 (utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação); difícil.",
        "Use o gráfico de um chute de futebol ou lançamento de bola e peça que os alunos digam o domínio e a imagem que fazem sentido. Compare com o domínio da fórmula sem contexto.",
        "Simuladores de física em jogos e animações usam funções quadráticas para trajetórias, mas \"cortam\" o domínio quando o objeto toca o chão, como na questão.",
        recp("ass_cat"),
        (CAT,)),
    "167": mc(
        "Em 30 dias, a companhia de energia registrou: 0 interrupções em 5 dias; 1 em 6 dias; 2 em 6 dias; **3 em 10 dias**; 4 em 3 dias.\n\nA pergunta: quais são a **moda** e a **média diária** de interrupções?",
        "**Moda:** o número de interrupções que **mais se repete** (aparece em mais dias): **3** (10 dias).\n\n**Média:** total de interrupções ÷ total de dias:\n(0 × 5 + 1 × 6 + 2 × 6 + 3 × 10 + 4 × 3) ÷ 30 = (0 + 6 + 12 + 30 + 12) ÷ 30 = 60 ÷ 30 = **2,0**.\n\nResposta: 3 e 2,0, **A**.",
        {"B": "2,4 = 60 ÷ 25: deixa de fora os 5 dias sem interrupção, que também contam na média.",
         "C": "6,0 = 30 ÷ 5: é a média da coluna \"número de dias\", não a média de interrupções.",
         "D": "A moda não é 10: 10 é a **frequência** (número de dias) do valor mais comum, que é 3.",
         "E": "Erra as duas coisas: toma a frequência (10) como moda e exclui os dias sem interrupção da média (2,4)."},
        "Moda = **o valor** que mais aparece (não quantas vezes aparece). Média ponderada = Σ(valor × frequência) ÷ Σ(frequências).",
        [rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Moda e média ponderada em tabela de frequências")],
        "**Objetivo:** calcular moda e média a partir de tabela de frequências.\n\n**O que facilita:** os números são pequenos e a média dá exata.\n\n**O que dificulta:** confundir o valor com a frequência (D, E) e esquecer os dias com zero interrupções (B). Contas conferidas em Python." + SEM + " Caminho 2: lista os 30 valores (cinco 0, seis 1, seis 2, dez 3, três 4) e soma: 60; 60/30 = 2.\n\n**Dados do INEP:** H27 (calcular medidas de tendência central ou de dispersão de um conjunto de dados); dificuldade mediana.",
        "Peça que os alunos registrem, por duas semanas, quantas mensagens recebem por hora de aula, montem a tabela de frequências e calculem moda, média e mediana.",
        "As distribuidoras de energia têm metas de duração e frequência de interrupções fixadas pela ANEEL (indicadores DEC e FEC), divulgadas para cada município.",
        recp("ass_cat"),
        (CAT,)),
    "168": mc(
        "Num logotipo, um **círculo menor** está inscrito num quadrado ABCD e um **círculo maior** passa pelos vértices desse quadrado (circunscrito).\n\nA pergunta: qual é a razão entre a área do círculo maior e a do menor?",
        "Seja L o lado do quadrado.\n- **Círculo menor** (inscrito): o diâmetro é o lado → raio r = L/2.\n- **Círculo maior** (circunscrito): o diâmetro é a **diagonal** L√2 → raio R = L√2/2.\n\nRazão dos raios: R/r = √2. Áreas são proporcionais ao **quadrado** dos raios:\n\nS₂/S₁ = (R/r)² = (√2)² = **2**. Resposta **C**.",
        {"A": "√2 é a razão entre os **raios**; para as áreas, é preciso elevar ao quadrado.",
         "B": "1/2 é a razão invertida (menor ÷ maior).",
         "D": "8 sai de usar a **diagonal inteira** (L√2) como raio do círculo maior, em vez de metade dela: (L√2 ÷ L/2)² = (2√2)² = 8.",
         "E": "Não identificamos um erro comum que leve a 16."},
        "Figuras semelhantes: se o comprimento é multiplicado por k, a **área** é multiplicada por **k²**.",
        [rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, GEO, "circunferências", "Círculos inscrito e circunscrito a um quadrado"),
         cl(MAT, GEO, "congruência e semelhança de triângulos", "Razão de áreas igual ao quadrado da razão de semelhança")],
        "**Objetivo:** relacionar raios de círculos inscrito e circunscrito e comparar áreas.\n\n**O que facilita:** a figura mostra a diagonal como diâmetro do círculo maior.\n\n**O que dificulta:** lembrar de elevar ao quadrado (A)." + SEM + " Caminho 2, com números: lado 2 → r = 1 (área π) e R = √2 (área 2π); razão 2.\n\n**Dados do INEP:** H8 (resolver situação-problema que envolva conhecimentos geométricos de espaço e forma); dificuldade mediana.",
        "Recorte quadrados e círculos de papel e peça que os alunos verifiquem, pesando ou quadriculando, que o círculo maior tem o dobro da área do menor.",
        "Logotipos com formas geométricas simples são comuns por serem fáceis de reproduzir em qualquer tamanho; designers usam proporções como essa para equilibrar o desenho.",
        recp("ass_cat"),
        (CAT,)),
    "169": mc(
        "Uma embalagem é um prisma de base quadrada (aresta **a**, altura **h**). A nova embalagem terá o **triplo da capacidade** e altura igual a **4/3 de h**. A aresta da nova base é **x**.\n\nA pergunta: qual a relação entre x e a?",
        "**Volume atual:** a²·h. **Volume novo:** x²·(4/3)h.\n\nCondição: x²·(4/3)h = 3·a²·h → x² = 3a² × 3/4 = **9a²/4** → **x = 3a/2**. Resposta **D**.\n\n(Conferindo: (3a/2)² × (4/3)h = (9a²/4) × (4/3)h = 3a²h. ✔)",
        {"A": "x = a manteria a base; com altura 4/3 h, o volume só ficaria 4/3 maior, não 3 vezes.",
         "B": "x = 3a triplicaria a **aresta**, e o volume ficaria 9 × 4/3 = 12 vezes maior.",
         "C": "x = 9a usa o valor de x² (que tem o 9) como se fosse x; o volume ficaria 108 vezes maior.",
         "E": "x = a√3 ignora a mudança da altura: seria o certo se a altura não mudasse (x² = 3a²)."},
        "Monte a equação dos volumes (novo = 3 × antigo), simplifique h e isole x. Não esqueça a **raiz**.",
        [rec("ag_prismas", "dica", "Projeto Agatha Edu"), rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Volume de prisma de base quadrada"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Aresta da base em função do volume e da altura")],
        "**Objetivo:** relacionar dimensões e volume de prismas.\n\n**O que facilita:** a altura aparece dos dois lados e se cancela.\n\n**O que dificulta:** lidar com a fração 4/3 e lembrar da raiz; E atrai quem esquece a nova altura." + SEM + " Caminho 2, com números: a = 2 e h = 3 → volume 12; novo volume 36 com altura 4 → base 9 → x = 3 = 3 × 2/2. ✔\n\n**Dados do INEP:** H15 (identificar a relação de dependência entre grandezas); dificuldade mediana.",
        "Peça que os alunos construam com papel duas caixas (a atual e a nova, com a = 6 cm e h = 9 cm) e confiram com arroz que a nova cabe o triplo.",
        "Indústrias de embalagem buscam formatos que guardem mais com menos material; caixas longa vida e garrafas são redesenhadas para economizar papelão e plástico.",
        recp("ag_prismas"),
        (CAT,)),
    "170": mc(
        "No Dia da Solidariedade, as gorjetas são divididas **igualmente entre os garçons que trabalharam**. A tabela mostra 10 garçons: A 17, B 24, C folga, D 17, E 20, F folga, G 16, H 27, I 18, J 21 (em reais).\n\nA pergunta: quanto cada garçom recebeu?",
        "**1. Quem trabalhou:** 10 garçons menos 2 de folga (C e F) = **8**.\n\n**2. Total arrecadado:** 17 + 24 + 17 + 20 + 16 + 27 + 18 + 21 = **R$ 160,00**.\n\n**3. Divisão:** 160 ÷ 8 = **R$ 20,00**. Resposta **E**.",
        {"A": "16,00 = 160 ÷ 10: divide também pelos dois garçons de folga.",
         "B": "17,00 é a **moda** da tabela (aparece duas vezes), não a divisão do total.",
         "C": "18,00 ≈ 160 ÷ 9 (17,78): parece contar só um dos garçons de folga; não é uma leitura coerente da regra.",
         "D": "19,00 = (18 + 20) ÷ 2 é a **mediana** dos 8 valores, não a divisão igual."},
        "\"Dividir igualmente\" = **média** entre os que **participaram**. Tire da conta quem estava de folga.",
        [rec("ass_cat", "analise", "Plataforma Assaad")],
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média aritmética como divisão igualitária"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de tabela com valores ausentes (folga)")],
        "**Objetivo:** calcular uma média excluindo quem não participou.\n\n**O que facilita:** soma simples.\n\n**O que dificulta:** lembrar de excluir os dois de folga (A). B e D são outras medidas de tendência central (moda e mediana), conferidas." + SEM + " Caminho 2: desvios em relação a 20 (−3, +4, −3, 0, −4, +7, −2, +1) somam zero, confirmando a média 20.\n\n**Dados do INEP:** H27 (calcular medidas de tendência central ou de dispersão de um conjunto de dados); fácil.",
        "Peça que os alunos calculem média, moda e mediana da tabela e discutam qual delas representa a \"divisão justa\" das gorjetas.",
        "A Lei nº 13.419/2017 regulamenta a gorjeta no Brasil e determina que ela pertence aos empregados, com critérios de rateio definidos em acordo ou convenção coletiva.",
        recp("ass_cat"),
        (CAT,)),
}

salvar(PROVA, F)

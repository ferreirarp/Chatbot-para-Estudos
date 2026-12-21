#!/usr/bin/env python3
"""ENEM 2014, 3ª aplicação, 2º dia (caderno 6): fichas das questões 166 a 175 (Matemática).

Números e gráficos conferidos nas páginas 28-31 do PDF do INEP renderizadas como imagem. Contas refeitas antes de gravar.
"""
from base import cl, mc, salvar
from r2014ter_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 21/12/2026). Chaves em texto.
# Letra vista nos resumos da Assaad, igual ao gabarito oficial: 166 A, 167 B, 168 B, 171 D, 172 B, 173 E, 174 B, 175 D.
# 169 e 170: os resumos citam o valor da alternativa correta (8 e 8,3; cerca de 878 bilhões).
for k, u in [("166", "?p=42047"), ("167", "?p=42049"), ("168", "?p=42051"), ("169", "?p=42054"),
             ("170", "?p=42059"), ("171", "?p=42192"), ("172", "?p=42205"), ("173", "?p=42220"),
             ("174", "?p=42229"), ("175", "?p=42233")]:
    registrar(k, AS + u)

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
PCT = "porcentagem e juros"
RP = "razões e proporções"
OPS = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
VOL = "comprimentos, áreas e volumes"
UNI = "grandezas, unidades de medida e escalas"
DADOS = "representação e análise de dados"
MTC = "medidas de tendência central (médias, moda e mediana)"
GF = "gráficos e funções"
FUN1 = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"

F = {
    "166": mc(
        "Um paciente deve tomar um remédio **a cada 2 horas**. Cada dose **aumenta na hora em 2 unidades** a quantidade Q da substância no organismo; nas 2 horas seguintes, Q **cai de forma linear** até o valor que tinha logo antes da dose. Antes da primeira dose, Q = **1**. Por descuido, ele tomou a **segunda dose 1 hora depois** da primeira; depois disso, tomou a cada 2 horas.\n\nOs cinco gráficos mostram Q nas sete primeiras horas: **A)** começa em 3, cai até 2 em t = 1, sobe para 4 e cai até 2 em t = 3, e repete (4 → 2) em t = 3–5 e 5–7; **B)** começa em 2, cai até 1 e depois oscila entre 3 e 1; **C)** começa em 3, cai até 1 em t = 1 e depois oscila entre 3 e 1; **D)** começa em 2, cai até 0 em t = 1 e depois oscila entre 2 e 0; **E)** começa em 1, cai até 0 e depois oscila entre 2 e 0.\n\nA pergunta: qual gráfico representa a situação?",
        "**t = 0:** Q = 1 + 2 = **3**. Ela cairia até 1 em 2 horas (1 unidade por hora).\n**t = 1:** Q = 2, e ele toma a segunda dose → Q = **4**. Agora Q cai até 2 (o valor antes dessa dose) em 2 horas.\n**t = 3:** Q = 2, nova dose → **4**; **t = 5:** 2 → **4**; **t = 7:** Q = 2.\n\nSó o gráfico **A** mostra 3 → 2, e depois 4 → 2 a cada duas horas. Resposta **A**.",
        {"B": "Começa em 2; mas antes da primeira dose havia 1 unidade, e a dose soma 2: o começo é 3.",
         "C": "Começa certo em 3, mas cai até 1 em só uma hora; a queda até o valor anterior leva duas horas, então em t = 1 a quantidade é 2. Também não mostra o acúmulo da dose antecipada.",
         "D": "Começa em 2 e cai até zero; ignora a unidade que já havia antes da primeira dose.",
         "E": "Começa em 1, como se a primeira dose não tivesse sido tomada."},
        "Quanto vale Q logo depois da primeira dose? Quanto já caiu depois de 1 hora, quando ele tomou a segunda?",
        recs("166"),
        [cl(MAT, ALG, GF, "Gráfico de função definida por partes"),
         cl(MAT, ALG, FUN1, "Decrescimento linear entre as doses")],
        prof("166",
             "construir o gráfico de uma situação com saltos e quedas lineares.",
             "basta conferir o valor inicial (3) e o valor em t = 1 (2) para eliminar quatro alternativas.",
             "o enunciado é longo; o aluno precisa notar que a dose antecipada faz a quantidade acumular (4 → 2, e não 3 → 1)."),
        "Peça que a turma monte uma tabela (t, Q antes e depois de cada dose) antes de olhar os gráficos.",
        "Bulas de remédio indicam o intervalo entre as doses; tomar antes da hora faz a quantidade do medicamento no corpo se acumular.",
        recsp("166"),
        fontes("166")),
    "167": mc(
        "Segundo a revista Veja, as mortes nas ruas e estradas do Brasil foram **35 100 em 2004** e **38 300 em 2008**. Suponha um **crescimento anual constante** nesse período.\n\nA pergunta: que expressão dá o número de mortes N no ano x (2004 ≤ x ≤ 2008)?",
        "**Aumento total:** 38 300 − 35 100 = 3 200 em 4 anos → **800 por ano**.\nComeçando em 35 100 no ano 2004, depois de (x − 2004) anos: **N = 800(x − 2004) + 35 100**.\nConferindo: x = 2008 → 800 × 4 + 35 100 = 38 300 ✔. Resposta **B**.",
        {"A": "Sem o \"− 2004\", em x = 2004 daria 800 × 2004 + 35 100, mais de 1,6 milhão de mortes.",
         "C": "Esquece o valor inicial: em 2004 daria zero mortes.",
         "D": "Usa 3 200 (o aumento dos 4 anos) como se fosse o aumento de cada ano.",
         "E": "Usa 3 200 por ano e também esquece o \"− 2004\"."},
        "Quanto o número de mortes aumentou por ano? Quantos anos se passaram de 2004 até o ano x?",
        recs("167"),
        [cl(MAT, ALG, FUN1, "Função afim com origem deslocada (x − 2004)"),
         cl(MAT, ALG, GF, "Taxa de variação constante")],
        prof("167",
             "montar uma função afim com taxa constante a partir de dois pontos.",
             "dá para testar as alternativas com x = 2004 e x = 2008.",
             "o \"− 2004\" é o detalhe que separa A de B; D e E confundem o aumento total com o anual."),
        "Peça que a turma substitua x = 2004, 2006 e 2008 em cada alternativa e veja qual dá valores coerentes.",
        "O trânsito segue entre as principais causas de morte de jovens no Brasil; a Lei Seca, de 2008, endureceu as regras sobre álcool ao volante.",
        recsp("167"),
        fontes("167")),
    "168": mc(
        "Gráfico do IBGE: taxa de desemprego em julho, nas seis principais regiões metropolitanas: 2006: 10,8; 2007: 9,5; 2008: 8,1; 2009: 8; **2010: 6,9**; **2011: 6**.\n\nSuponha que a razão entre as taxas de julho de 2010 e julho de 2011 seja igual à razão entre as de julho de 2011 e julho de 2012.\n\nA pergunta: a taxa de julho de 2012 estará entre que valores?",
        "6,9 ÷ 6 = 6 ÷ x → x = 6 × 6 ÷ 6,9 = 36 ÷ 6,9 ≈ **5,22**. Está entre 5,0 e 5,5. Resposta **B**.",
        {"A": SEMORIGEM,
         "C": SEMORIGEM,
         "D": SEMORIGEM,
         "E": "6,9 sai de inverter a proporção (6 ÷ 6,9 = x ÷ 6), o que repetiria a taxa de 2010."},
        "Monte a proporção: 6,9 está para 6 assim como 6 está para x. Quanto vale x?",
        recs("168"),
        [cl(MAT, NUM, RP, "Proporção contínua: 6,9/6 = 6/x"),
         cl(MAT, EST, DADOS, "Leitura de gráfico de barras")],
        prof("168",
             "montar e resolver uma proporção com dados de um gráfico.",
             "os valores de 2010 e 2011 estão escritos sobre as barras.",
             "a ordem dos termos na proporção é o ponto delicado; invertê-la leva a E."),
        "Peça que a turma calcule, pela mesma regra, a taxa de 2013 e discuta se a previsão faz sentido.",
        "O IBGE passou a medir o desemprego pela PNAD Contínua, que cobre todo o país, no lugar da antiga pesquisa das seis regiões metropolitanas.",
        recsp("168"),
        fontes("168")),
    "169": mc(
        "Medalhas do Brasil nos Jogos Olímpicos: 1976: 2; 1980: 4; 1984: 8; 1988: 6; 1992: 3; 1996: 15; 2000: 12; 2004: 10; 2008: 15.\n\nA pergunta: quais são a mediana e a média do número de medalhas?",
        "**Mediana:** em ordem, 2, 3, 4, 6, **8**, 10, 12, 15, 15. São 9 valores; o do meio (5º) é **8**.\n**Média:** soma = 75; 75 ÷ 9 ≈ **8,3**. Resposta **D**.",
        {"A": SEMORIGEM,
         "B": "A média 8,3 está certa, mas a mediana não é 7: com os valores em ordem, o do meio é 8.",
         "C": "A mediana 8 está certa, mas a média é 75 ÷ 9 ≈ 8,3, e não 7,5.",
         "E": "15 é a moda (o valor que mais se repete), não a mediana."},
        "Coloque os números em ordem crescente. Qual fica no meio? E quanto dá a soma dividida por 9?",
        recs("169"),
        [cl(MAT, EST, MTC, "Mediana e média de uma lista"),
         cl(MAT, EST, DADOS, "Leitura de quadro")],
        prof("169",
             "calcular mediana (com os dados ordenados) e média.",
             "a lista é curta e tem número ímpar de valores.",
             "esquecer de ordenar os valores antes de achar a mediana; E confunde mediana com moda."),
        "Peça que a turma acrescente os resultados de Olimpíadas mais recentes e recalcule a mediana e a média.",
        "Nos Jogos de Paris 2024, o Brasil conquistou 20 medalhas.",
        recsp("169"),
        fontes("169")),
    "170": mc(
        "Em 2005, a arrecadação de impostos no Brasil foi de cerca de **R$ 700 bilhões**. Crescimento em relação ao ano anterior (IBPT): **2006: 12,0%**; **2007: 12,0%**; 2008: 14,4%; 2009: 3,7%; 2010: 17,8%.\n\nA pergunta: qual foi, aproximadamente, a arrecadação de 2007, em bilhões de reais?",
        "Cada aumento incide sobre o valor do ano anterior:\n**2006:** 700 × 1,12 = **784**.\n**2007:** 784 × 1,12 ≈ **878** bilhões. Resposta **E**.",
        {"A": SEMORIGEM,
         "B": SEMORIGEM,
         "C": "784 é a arrecadação de 2006, não a de 2007.",
         "D": "868 soma as duas porcentagens (12% + 12% = 24%) e aplica ao valor de 2005; mas o aumento de 2007 incide sobre o valor de 2006, que já cresceu."},
        "Quanto foi arrecadado em 2006? Os 12% de 2007 são calculados sobre qual valor?",
        recs("170"),
        [cl(MAT, NUM, PCT, "Aumentos percentuais sucessivos"),
         cl(MAT, EST, DADOS, "Leitura de tabela")],
        prof("170",
             "aplicar aumentos percentuais sucessivos.",
             "as duas taxas são iguais (12%), o que simplifica a conta.",
             "D é a armadilha clássica de somar porcentagens em vez de multiplicar os fatores (1,12 × 1,12)."),
        "Peça que a turma calcule a arrecadação até 2010 numa planilha, ano a ano.",
        "A reforma tributária aprovada em 2023 (Emenda Constitucional 132) prevê substituir vários impostos sobre o consumo por dois novos tributos, o IBS e a CBS.",
        recsp("170"),
        fontes("170")),
    "171": mc(
        "Em Economia, o consumo mensal de uma família é C = c₀ + c₁Y (c₀: consumo que não depende da renda; c₁: propensão ao consumo; Y: renda). Uma família tem **C = 500 + 0,8Y**. A renda vem só dos salários do pai (**R$ 3 000,00**) e da mãe (**R$ 4 000,00**).\n\nA pergunta: qual é o consumo mensal da família?",
        "Renda da família: Y = 3 000 + 4 000 = **7 000**.\nC = 500 + 0,8 × 7 000 = 500 + 5 600 = **R$ 6 100,00**. Resposta **D**.",
        {"A": "R$ 2 900,00 usa só o salário do pai (500 + 0,8 × 3 000).",
         "B": "R$ 3 300,00 usa a média dos salários (500 + 0,8 × 3 500), e não a soma.",
         "C": "R$ 3 700,00 usa só o salário da mãe (500 + 0,8 × 4 000).",
         "E": SEMORIGEM},
        "Qual é a renda total da família? Substitua esse valor no lugar de Y.",
        recs("171"),
        [cl(MAT, ALG, FUN1, "Função afim: consumo em função da renda"),
         cl(MAT, NUM, OPS, "Substituição numérica")],
        prof("171",
             "substituir um valor numa função afim dada.",
             "o enunciado explica o significado de cada termo.",
             "A, B e C usam rendas erradas (só um salário ou a média)."),
        "Peça que a turma calcule quanto essa família consegue poupar por mês (renda − consumo).",
        "Economistas usam a propensão ao consumo para prever quanto de um aumento de renda, como o do salário mínimo, volta para o comércio.",
        recsp("171"),
        fontes("171")),
    "172": mc(
        "IPCA mensal de 2011 (em %): jan. 0,83; fev. 0,80; mar. 0,79; abr. 0,77; maio 0,47; jun. 0,15; jul. 0,16; ago. 0,37; set. 0,53; out. 0,43.\n\nA pergunta: quais são a mediana e a média aritmética do IPCA de janeiro a outubro de 2011?",
        "**Mediana:** em ordem: 0,15; 0,16; 0,37; 0,43; **0,47; 0,53**; 0,77; 0,79; 0,80; 0,83. São 10 valores; a mediana é a média dos dois do meio: (0,47 + 0,53) ÷ 2 = **0,50**.\n**Média:** soma = 5,30; 5,30 ÷ 10 = **0,53**. Resposta **B**.",
        {"A": "Troca a ordem: 0,53 é a média e 0,50 é a mediana.",
         "C": "A mediana 0,50 está certa, mas a média é 0,53.",
         "D": "Nem a mediana (0,50) nem a média (0,53) valem 0,49.",
         "E": "A média 0,53 está certa, mas a mediana é 0,50."},
        "Com 10 valores, quais ficam no meio depois de ordenar? Qual é a soma dos 10?",
        recs("172"),
        [cl(MAT, EST, MTC, "Mediana com número par de valores e média"),
         cl(MAT, EST, DADOS, "Leitura de quadro do IPCA")],
        prof("172",
             "calcular mediana (número par de dados) e média.",
             "os valores têm duas casas decimais e somam um número redondo (5,30).",
             "com número par de dados, a mediana é a média dos dois centrais; A inverte as medidas."),
        "Peça que a turma pesquise o IPCA dos últimos meses e calcule a mediana e a média.",
        "O IPCA é o índice oficial de inflação do Brasil e é usado pelo Banco Central para a meta de inflação.",
        recsp("172"),
        fontes("172")),
    "173": mc(
        "Uma casa mede **1 500 cm de comprimento** e **900 cm de largura**. Um arquiteto fez a planta na **escala 1 : 30**, deixando **6 cm de margem** em cada lado da folha (direita, esquerda, de cima e de baixo).\n\nA pergunta: quais são o comprimento e a largura da folha, em centímetros?",
        "**Desenho da casa:** 1 500 ÷ 30 = **50 cm**; 900 ÷ 30 = **30 cm**.\n**Margens:** 6 cm de cada lado → mais 12 cm em cada direção.\n**Folha:** 50 + 12 = **62 cm** por 30 + 12 = **42 cm**. Resposta **E**.",
        {"A": "50 e 30 é o tamanho do desenho da casa, sem as margens.",
         "B": "Soma as margens só na largura (42), esquecendo as do comprimento.",
         "C": "Soma só uma margem de 6 cm em cada direção (56 e 36); são duas margens por direção.",
         "D": "Soma as margens só no comprimento (62), esquecendo as da largura."},
        "Quanto mede a casa no desenho? Quantas margens de 6 cm há no comprimento da folha? E na largura?",
        recs("173"),
        [cl(MAT, GEO, UNI, "Escala 1 : 30"),
         cl(MAT, GEO, VOL, "Dimensões de um retângulo com margens")],
        prof("173",
             "aplicar uma escala e somar margens dos dois lados.",
             "as divisões são exatas.",
             "C atrai quem soma uma só margem por direção."),
        "Peça que a turma desenhe a planta da sala de aula numa escala escolhida, com margens, e confira se cabe numa folha A4.",
        "Arquitetos fazem as plantas em programas de computador, mas a escala continua necessária na hora de imprimir.",
        recsp("173"),
        fontes("173")),
    "174": mc(
        "Dois reservatórios são enchidos com a **mesma vazão**: um **cilindro** de raio R (volume = π·R²·H) e um **prisma de base quadrada** de lado 2R (volume = 4·R²·H). Os gráficos mostram as alturas da água h₁ (cilindro) e h₂ (prisma) em função do volume V: **A)** duas retas pela origem, com h₂ acima de h₁; **B)** duas retas pela origem, com **h₁ acima** de h₂; **C)** e **D)** duas curvas que sobem cada vez mais devagar; **E)** duas curvas que sobem cada vez mais rápido.\n\nA pergunta: que gráfico representa h₁ e h₂ em função de V?",
        "Nos dois reservatórios, altura = volume ÷ área da base:\n**Cilindro:** h₁ = V ÷ (πR²); **prisma:** h₂ = V ÷ (4R²).\nAs duas são **retas pela origem** (h é proporcional a V). Como πR² ≈ 3,14R² é **menor** que 4R², a água sobe mais rápido no cilindro: **h₁ fica acima de h₂**. Resposta **B**.",
        {"A": "Inverte as retas: a base do prisma (4R²) é maior, então h₂ sobe mais devagar e fica abaixo de h₁.",
         "C": "As paredes são retas e a vazão é constante: a altura cresce em linha reta, não em curva.",
         "D": "A altura não cresce em curva; para paredes retas, h é proporcional a V.",
         "E": "Curvas que sobem cada vez mais rápido valeriam para recipientes que se estreitam para cima, o que não é o caso."},
        "Se você colocar 1 litro em cada reservatório, em qual a água sobe mais? A altura dobra quando o volume dobra?",
        recs("174"),
        [cl(MAT, ALG, GF, "Gráfico de função linear: altura × volume"),
         cl(MAT, GEO, VOL, "Volume de cilindro e de prisma")],
        prof("174",
             "relacionar volume e altura em sólidos de paredes retas e comparar inclinações.",
             "as fórmulas de volume estão no enunciado.",
             "o aluno precisa comparar π com 4 para saber qual reta é mais inclinada (A inverte); C e D atraem quem imagina o nível subindo cada vez mais devagar."),
        "Peça que a turma encha dois recipientes de bases diferentes com o mesmo copo e marque a altura da água a cada copo.",
        "Sensores de nível em caixas d'água usam a relação entre volume e altura para indicar quanto falta para encher.",
        recsp("174"),
        fontes("174")),
    "175": mc(
        "Num município do Sul, em 2011, um caminhão-pipa de **32 mil litros** fez **3 abastecimentos** com o tanque cheio. No primeiro, distribuiu **1/4 da capacidade**; no segundo, **1/3 do restante**; no terceiro, todo o que sobrou.\n\nA pergunta: que fração da capacidade foi distribuída no terceiro abastecimento?",
        "**1º:** 1/4 → sobram **3/4**.\n**2º:** 1/3 de 3/4 = **1/4** → sobram 3/4 − 1/4 = **1/2**.\n**3º:** o restante, **1/2** da capacidade (16 mil litros). Resposta **D**.",
        {"A": SEMORIGEM,
         "B": "1/3 é a fração do restante usada no segundo abastecimento, não a do terceiro.",
         "C": "5/12 sai de 1 − 1/4 − 1/3, tomando o 1/3 sobre o total, e não sobre o restante.",
         "E": "7/12 é a soma 1/4 + 1/3, e não o que sobrou."},
        "Depois do primeiro abastecimento, quanto sobrou? Quanto é 1/3 disso?",
        recs("175"),
        [cl(MAT, NUM, OPS, "Frações de frações"),
         cl(MAT, NUM, RP, "Fração do restante")],
        prof("175",
             "operar com frações sucessivas sobre o restante.",
             "os 32 mil litros permitem conferir a resposta em litros (8, 8 e 16 mil).",
             "a palavra \"restante\" é a armadilha: C e E aplicam o 1/3 ao total."),
        "Peça que a turma resolva também em litros (32 mil) e compare com a resolução em frações.",
        "Em períodos de seca, prefeituras ainda usam caminhões-pipa como solução de emergência para abastecer comunidades.",
        recsp("175"),
        fontes("175")),
}

salvar(PROVA, F)

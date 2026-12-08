#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 151 a 160."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D2_CD7"
MAT = "Matemática"

# páginas que apareceram nas buscas desta sessão
ASS = {n: f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-enem-2021-ppl/" for n in (151, 152, 160)}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2021 PPL, caderno azul: resolução comentada (Plataforma Assaad)", u, "comentario")
XQ151 = "https://paginas.xequematenem.com.br/blog/questao-151-enem-ppl-2021"
novo("xq151", "Questão 151 do ENEM PPL 2021: gabarito e resolução (Xequemat)", XQ151, "comentario")

SEM = ("\n\n**Resolução publicada:** não encontrei resolução específica desta questão da reaplicação nas buscas; "
       "a resposta foi conferida por dois caminhos (descritos acima) e bate com o gabarito oficial.")


def fontes(n, *extra):
    return ((ASS[n],) if n in ASS else ()) + extra


F = {
    "151": mc(
        "Um professor gasta **10%** do salário com transporte e **30%** com alimentação. No mês seguinte, esses gastos sobem **10%** e **20%**, respectivamente, sem reajuste de salário. Com isso, as despesas aumentam **R$ 252,00**.\n\nA pergunta: qual é o salário?",
        "Chame o salário de S.\n\n- Aumento do transporte: 10% de 0,10S = **0,01S**.\n- Aumento da alimentação: 20% de 0,30S = **0,06S**.\n- Aumento total: **0,07S = 252** → S = 252 ÷ 0,07 = **R$ 3.600,00**. Resposta **D**.\n\n**Conferência:** transporte 360 → 396 (+36); alimentação 1.080 → 1.296 (+216); 36 + 216 = 252.",
        {"A": "R$ 840 = 252 ÷ 0,30: somou os aumentos (10% + 20% = 30%) e aplicou sobre o salário inteiro (conta conferida).",
         "B": "R$ 1.680 = 252 ÷ 0,15; não reproduzi um raciocínio natural que leve a 15% do salário.",
         "C": "R$ 2.100 = 252 ÷ 0,12: aplicou 30% de aumento sobre os 40% de gastos (conferido).",
         "E": "R$ 5.200 não sai de nenhum erro que reproduzi; trocar os aumentos (20% no transporte e 10% na alimentação) daria 252 ÷ 0,05 = R$ 5.040."},
        "Porcentagem de porcentagem: 10% **de** 10% do salário = 1% do salário.",
        [rec("ass151", "correta", "Plataforma Assaad"), rec("xq151", "analise", "Xequemat")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumento percentual sobre parcelas do salário"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação do 1º grau para achar o salário")],
        "**Objetivo:** compor porcentagens e montar uma equação.\n\n**O que facilita:** conferência simples no fim.\n\n**O que dificulta:** somar porcentagens que incidem sobre bases diferentes (A, C; contas conferidas em Python). B e E sem origem reproduzida.\n\n**Dados do INEP:** H3 (resolver situação-problema envolvendo conhecimentos numéricos); mediana (nota 748).",
        "Peça que os alunos testem cada alternativa: calcule os aumentos para cada salário e veja qual dá R$ 252. É uma boa estratégia de prova.",
        "Transporte e alimentação são os itens que mais pesam no orçamento das famílias brasileiras, segundo a Pesquisa de Orçamentos Familiares do IBGE.",
        recp("ass151", "xq151"),
        fontes(151, XQ151)),
    "152": mc(
        "Um cliente comprou **7 litros** de tinta, mistura de **verde e branco na proporção 5 para 2**. Agora quer mais **3,5 litros** com a mesma tonalidade.\n\nA pergunta: quantos litros de tinta **verde** são necessários?",
        "Na proporção 5 : 2, de cada **7 partes**, **5** são verdes. Para 3,5 L: verde = 3,5 × 5/7 = **2,5 L** (e branco = 1,0 L). Resposta **E**.\n\n**Outro caminho:** os 7 L originais tinham 5 L de verde e 2 L de branco; 3,5 L é a **metade**, então 2,5 L de verde.",
        {"A": "1,4 L = 3,5 × 2/5: usou a razão invertida (branco/verde) como fração do total (conta conferida).",
         "B": "1,5 L = 3,5 − 2: descontou os 2 L de branco da primeira compra (conferido).",
         "C": "1,7 L fica perto da metade de 3,5 L (1,75), como se a mistura fosse meio a meio, mas não é igual; não reproduzi exatamente.",
         "D": "2,3 L não corresponde a nenhum erro comum que reproduzi; está entre o branco e o verde corretos."},
        "Proporção 5 para 2 → em **7** partes, 5 são verdes.",
        [rec("ass152", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Divisão proporcional de mistura de tintas")],
        "**Objetivo:** aplicar uma razão parte : parte a um total.\n\n**O que facilita:** 3,5 é metade de 7.\n\n**O que dificulta:** converter 5 : 2 (parte para parte) em 5/7 (parte do total). A e B conferidos em Python; C e D sem origem exata.\n\n**Dados do INEP:** H18 (avaliar a razoabilidade de um resultado numérico); fácil (nota 670).",
        "Faça misturas com água e corante em copos medidores e mostre que 5 : 2 não é a mesma coisa que 5/2 do total.",
        "Máquinas de tingimento das lojas usam fórmulas com razões fixas; um erro na proporção muda visivelmente a cor.",
        recp("ass152"),
        fontes(152)),
    "153": mc(
        "Um balanço tem duas estruturas laterais em forma de **triângulo isósceles** com lados de **3 m** e base de **2 m** no chão. A barra de cima fica no topo dos triângulos. O assento fica a **0,5 m do chão**, preso por correntes de comprimento **x**.\n\nA pergunta: quanto vale x?",
        "**1. Altura da barra (altura do triângulo isósceles):** a altura divide a base de 2 m em duas metades de 1 m. Por Pitágoras: h² + 1² = 3² → h² = 8 → **h = √8 m**.\n\n**2. Corrente:** vai da barra até o assento, que está a 0,5 m do chão: **x = √8 − 0,5**. Resposta **C**.",
        {"A": "√2 − 0,5 sai de usar h² = 3 − 1 = 2 (subtraiu os lados sem elevar ao quadrado).",
         "B": "1,5 não usa Pitágoras; seria, por exemplo, 2 − 0,5, tomando a base como altura.",
         "D": "√10 − 0,5 vem de somar os quadrados (3² + 1² = 10), tratando o lado de 3 m como cateto (conta conferida).",
         "E": "√8 é a altura da barra, mas esquece de descontar os 0,5 m do assento."},
        "Desenhe só o triângulo lateral: a altura cai no **meio** da base. Depois desconte a altura do assento.",
        [],
        [cl(MAT, "Conhecimentos geométricos", "relações métricas nos triângulos", "Teorema de Pitágoras na altura de um triângulo isósceles")],
        "**Objetivo:** aplicar Pitágoras num contexto espacial.\n\n**O que facilita:** números pequenos.\n\n**O que dificulta:** perceber que o cateto da base é **1 m** (metade de 2 m) e lembrar de descontar 0,5 m. Conferi por dois caminhos: Pitágoras direto e o cálculo numérico (√8 − 0,5 ≈ 2,33 m, coerente com uma barra a cerca de 2,8 m do chão).\n\n**Dados do INEP:** H8 (resolver situação-problema que envolva conhecimentos geométricos de espaço e forma); mediana (nota 735)." + SEM,
        "Monte um modelo com palitos (3, 3 e 2 unidades) e meça a altura com régua para comparar com √8 ≈ 2,83.",
        "Normas de segurança de playgrounds definem alturas mínimas e máximas de assentos de balanço, justamente para evitar quedas e batidas no chão.",
        [],
        fontes(153)),
    "154": mc(
        "Uma placa triangular ABC tem lados **18, 14 e 12 cm**. Sabe-se que o ângulo **C < A < B**. A placa é dobrada de modo que o vértice **B** caia sobre o lado **AC** e a dobra **DE** fique **paralela** a AC (D em AB, E em BC).\n\nA pergunta: quanto vale DB + BE + EC?",
        "**1. Quem é cada lado:** o maior ângulo fica oposto ao maior lado. B é o maior ângulo → **AC = 18**; A é o do meio → **BC = 14**; C é o menor → **AB = 12**.\n\n**2. A dobra:** se B cai sobre AC e a dobra é paralela a AC, a dobra fica a **meia altura**: D e E são **pontos médios** de AB e BC (DE é base média).\n\n**3. Medidas:** DB = 12 ÷ 2 = **6**; BE = EC = 14 ÷ 2 = **7**.\n\n**Soma:** 6 + 7 + 7 = **20 cm**. Resposta **B**.",
        {"A": "19 = 7 + 6 + 6: trocou AB e BC (AB = 14 e BC = 12) (conta conferida).",
         "C": "21 = 9 + 6 + 6: tomou AB = 18 e BC = 12 (conferido).",
         "D": "23 = 9 + 7 + 7: tomou AB = 18 e BC = 14, ou seja, errou qual lado é o maior (conferido).",
         "E": "24 = 6 + 9 + 9: tomou BC = 18 (conferido)."},
        "**Maior ângulo ↔ maior lado oposto.** E a dobra paralela que leva B até AC passa pelos **pontos médios**.",
        [],
        [cl(MAT, "Conhecimentos geométricos", "congruência e semelhança de triângulos", "Base média por dobradura paralela à base"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Relação entre ângulos e lados opostos")],
        "**Objetivo:** usar a relação entre ângulos e lados opostos e o teorema da base média.\n\n**O que facilita:** depois de identificar os lados, a conta é curta.\n\n**O que dificulta:** atribuir corretamente 18, 14 e 12. Conferi em Python que **cada distrator corresponde a uma atribuição errada dos lados** (19, 21, 23, 24). Conferi a correta por dois caminhos: pela base média e pela semelhança DBE ~ ABC com razão 1/2 (a altura de B até DE é metade da altura de B até AC).\n\n**Dados do INEP:** H8; mediana (nota 788)." + SEM,
        "Recorte um triângulo de papel e dobre o vértice até a base com a dobra paralela: a turma verá que a dobra passa pelos pontos médios.",
        "Dobraduras (origami) são usadas em engenharia para projetar painéis solares de satélites e airbags, que precisam abrir de forma precisa.",
        [],
        fontes(154)),
    "155": mc(
        "A escala de temperatura **Delisle** (°D) se relaciona com a Celsius (°C) por uma reta que passa por **A (0 °C; 150 °D)** e **B (100 °C; 0 °D)**.\n\nA pergunta: qual é a relação algébrica entre D e C?",
        "**1. Inclinação:** (0 − 150) ÷ (100 − 0) = **−1,5**.\n\n**2. Reta:** D = 150 − 1,5C.\n\n**3. Multiplicando por 2:** 2D = 300 − 3C → **2D + 3C = 300**. Resposta **D**.\n\n**Conferência:** A: 2·150 + 0 = 300 ✓; B: 0 + 3·100 = 300 ✓.",
        {"A": "2D + C = 100: em A dá 300 e em B dá 100; não passa por A.",
         "B": "2D + 3C = 150: coeficientes certos, mas constante errada (em A dá 300).",
         "C": "3D + 2C = 300: coeficientes trocados; em A dá 450 e em B dá 200.",
         "E": "3D + 2C = 450: passa por A (450), mas não por B (200); trocou os coeficientes."},
        "Teste os dois pontos do gráfico em cada equação: a certa precisa funcionar para **A e B**.",
        [],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "retas", "Equação da reta por dois pontos: escalas Celsius e Delisle"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim decrescente")],
        "**Objetivo:** achar a equação de uma reta a partir de dois pontos.\n\n**O que facilita:** os pontos estão sobre os eixos.\n\n**O que dificulta:** a escala Delisle é decrescente, o que estranha; o aluno pode trocar os coeficientes (C, E). Conferi por dois caminhos: pela inclinação e pela substituição dos dois pontos em cada alternativa (só D satisfaz ambos).\n\n**Dados do INEP:** H19 (identificar representações algébricas que expressem a relação entre grandezas); mediana (nota 749)." + SEM,
        "Peça que a turma converta a temperatura do corpo (37 °C) para Delisle e discuta por que a escala \"anda ao contrário\".",
        "A escala Delisle caiu em desuso, mas a lógica da conversão linear vale para Fahrenheit, usada ainda hoje nos Estados Unidos.",
        [],
        fontes(155)),
    "156": mc(
        "Uma nova fórmula de IMC é descrita assim: **a soma do triplo da massa (M) com o quádruplo do percentual de gordura (G), tudo dividido pela altura (H)**.\n\nA pergunta: qual expressão algébrica representa essa fórmula?",
        "Traduza por partes:\n\n- triplo da massa: **3M**;\n- quádruplo do percentual de gordura: **4G**;\n- soma: **3M + 4G**;\n- **tudo** dividido por H: **(3M + 4G)/H**.\n\nResposta **B**.",
        {"A": "3M + 4G/H divide só o 4G por H; \"tudo dividido\" exige a soma inteira no numerador.",
         "C": "Usa 1/3 e 1/4 (terço e quarto) no lugar de triplo e quádruplo.",
         "D": "3·(M + 4G)/H multiplica também o 4G por 3, dando 3M + 12G.",
         "E": "4·(3M + G)/H dá 12M + 4G: troca quem é multiplicado por quem."},
        "\"Tudo dividido por H\" → a **soma inteira** fica em cima da fração.",
        [],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Tradução de texto para expressão algébrica")],
        "**Objetivo:** traduzir uma descrição verbal em expressão algébrica.\n\n**O que facilita:** linguagem direta.\n\n**O que dificulta:** a posição dos parênteses (A, D, E). Conferi expandindo cada alternativa: só B dá exatamente 3M + 4G no numerador.\n\n**Dados do INEP:** H19; facílima (nota 563)." + SEM,
        "Escreva no quadro várias frases (\"o dobro da soma\", \"a soma do dobro\") e peça que a turma traduza cada uma. A diferença entre elas é o centro da questão.",
        "O IMC tradicional (massa ÷ altura²) não distingue músculo de gordura, por isso pesquisadores buscam índices complementares.",
        [],
        fontes(156)),
    "157": mc(
        "Num campeonato em **turno e returno**, cada time joga **duas vezes** com cada um dos outros, num total de **380 partidas**.\n\nA pergunta: qual equação dá o número de times x?",
        "Cada time joga com os outros **x − 1** times, e em turno e returno cada par se enfrenta duas vezes (uma em cada casa). Então o número de partidas é x·(x − 1) (como um arranjo: ordem importa = mandante e visitante).\n\nx(x − 1) = 380 → **x² − x = 380**. Resposta **B**. (Solução: x = 20 times.)",
        {"A": "x = 380 − x² não representa a contagem de jogos; reorganizada, daria x² + x = 380.",
         "C": "x² = 380 conta cada time jogando também contra si mesmo.",
         "D": "2x − x = 380 simplifica para x = 380: seriam 380 times.",
         "E": "2x = 380 daria 190 times, ignorando que cada time joga com vários adversários."},
        "Cada time enfrenta os **outros** x − 1 times, duas vezes. Quantos jogos isso dá ao todo?",
        [],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Número de jogos em turno e returno"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação do 2º grau x² − x = 380")],
        "**Objetivo:** modelar uma contagem com equação do 2º grau.\n\n**O que facilita:** o Brasileirão tem 20 times e 380 jogos, dado conhecido.\n\n**O que dificulta:** entender por que não é x² (C). Conferi por dois caminhos: a fórmula 2·C(x, 2) = x(x − 1) e a substituição x = 20 (20 × 19 = 380).\n\n**Dados do INEP:** H19; mediana (nota 758)." + SEM,
        "Faça a tabela de jogos de um campeonato com 4 times (12 jogos) e mostre que 4 × 3 = 12. Depois generalize.",
        "O Campeonato Brasileiro da Série A, com 20 clubes em pontos corridos, tem exatamente 380 jogos por temporada.",
        [],
        fontes(157)),
    "158": mc(
        "Um laboratório quer fazer entregas próprias na cidade de **menor gasto diário**. O quadro mostra, por cidade: litros de combustível por dia, preço da limpeza do carro e preço do litro.\n\n| Cidade | Litros/dia | Limpeza | Preço/L |\n|---|---|---|---|\n| São Paulo | 7,5 | 20,00 | 2,50 |\n| Curitiba | 9,5 | 15,50 | 2,40 |\n| Belo Horizonte | 8,0 | 16,50 | 2,24 |\n| Rio de Janeiro | 14,5 | 18,00 | 2,10 |\n| Brasília | 13,0 | 15,00 | 3,00 |\n\nA pergunta: em qual cidade o gasto diário é menor?",
        "Gasto diário = litros × preço do litro + limpeza:\n\n- São Paulo: 7,5 × 2,50 + 20,00 = **38,75**\n- Curitiba: 9,5 × 2,40 + 15,50 = **38,30**\n- **Belo Horizonte: 8,0 × 2,24 + 16,50 = 34,42**\n- Rio de Janeiro: 14,5 × 2,10 + 18,00 = **48,45**\n- Brasília: 13,0 × 3,00 + 15,00 = **54,00**\n\nResposta **A**.",
        {"B": "Brasília tem a limpeza mais barata, mas o combustível mais caro e muito consumo: R$ 54,00, o maior gasto.",
         "C": "Curitiba fica em R$ 38,30, mais que Belo Horizonte.",
         "D": "O Rio tem o litro mais barato, mas gasta 14,5 L por dia: R$ 48,45.",
         "E": "São Paulo gasta menos litros, mas tem a limpeza mais cara: R$ 38,75."},
        "Não escolha pelo menor valor de **uma** linha: calcule o gasto total de cada cidade.",
        [],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de custo diário com decimais"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de quadro de dados")],
        "**Objetivo:** combinar dados de uma tabela para tomar decisão.\n\n**O que facilita:** contas diretas.\n\n**O que dificulta:** cada cidade \"ganha\" em um item (SP em litros, RJ no preço, Brasília na limpeza). Valores conferidos em Python; conferi também ordenando os totais (34,42 < 38,30 < 38,75 < 48,45 < 54,00).\n\n**Dados do INEP:** H26 (analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos); facílima (nota 556)." + SEM,
        "Peça que a turma calcule quanto mudaria a escolha se o preço do combustível em BH subisse 10%. Bom exercício de sensibilidade.",
        "Empresas de logística usam cálculos de custo por rota exatamente assim, com combustível, manutenção e limpeza.",
        [],
        fontes(158)),
    "159": mc(
        "Cinco dietas têm as calorias (kcal) de proteínas, carboidratos e suplementos:\n\n| Dieta | Proteínas | Carboidratos | Suplementos |\n|---|---|---|---|\n| I | 66 | 42 | 87 |\n| II | 57 | 42 | 105 |\n| III | 63 | 39 | 96 |\n| IV | 66 | 48 | 84 |\n| V | 69 | 36 | 93 |\n\nO cliente vai **quadruplicar** as proteínas, **triplicar** os carboidratos e **duplicar** os suplementos.\n\nA pergunta: qual dieta dará o **menor total** de calorias?",
        "Total = 4 × proteínas + 3 × carboidratos + 2 × suplementos:\n\n- I: 264 + 126 + 174 = **564**\n- II: 228 + 126 + 210 = **564**\n- **III: 252 + 117 + 192 = 561**\n- IV: 264 + 144 + 168 = **576**\n- V: 276 + 108 + 186 = **570**\n\nResposta **C**.",
        {"A": "A dieta I tem o menor total **sem** os multiplicadores (195 kcal), mas com eles soma 564 (conta conferida).",
         "B": "A dieta II soma 564, empatada com a I e acima da III.",
         "D": "A dieta IV soma 576, o maior total.",
         "E": "A dieta V soma 570."},
        "Aplique os multiplicadores **antes** de somar: 4×, 3× e 2×.",
        [],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Soma ponderada de calorias com multiplicadores"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Comparação de opções num quadro")],
        "**Objetivo:** calcular somas ponderadas e comparar.\n\n**O que facilita:** números inteiros.\n\n**O que dificulta:** os totais ficam muito próximos (561 a 576), e quem soma sem multiplicadores escolhe a I (A). Conferido em Python; conferi também pela diferença em relação à dieta I (III tem −3 proteínas, −3 carboidratos e +9 suplementos: −12 − 9 + 18 = −3).\n\n**Dados do INEP:** H26; mediana (nota 769)." + SEM,
        "Mostre o atalho do segundo caminho: comparar as dietas pelas **diferenças** em relação a uma delas evita contas grandes.",
        "Aplicativos de nutrição fazem essas somas automaticamente, mas entender a conta ajuda a ler rótulos e cardápios.",
        [],
        fontes(159)),
    "160": mc(
        "Três frascos cilíndricos de **raio 3 cm** (diâmetro 6 cm) devem ficar inteiramente sobre a base de um suporte. Bases disponíveis (cm): I trapézio retângulo (bases 6 e 12, altura 9); II quadrado 12 × 12; III quadrado 6 × 6; IV retângulo 3 × 9; V quarto de círculo de raio 13. Use π = 3,14.\n\nA pergunta: qual suporte tem a **menor área** entre os que **cabem** os três frascos?",
        "**1. Áreas:** I = (6 + 12) × 9 ÷ 2 = 81; II = 144; III = 36; IV = 27; V = 3,14 × 13² ÷ 4 ≈ **132,7 cm²**.\n\n**2. Quais cabem três círculos de diâmetro 6?**\n- IV: largura 3 < 6, não cabe nem um.\n- III: 6 × 6 cabe só um.\n- I: a parte de cima tem só 6 cm e o lado inclinado estreita o resto; não cabem os três (na verdade, nem dois).\n- V: cabem, por exemplo, com centros em (3, 3), (9, 3) e (3, 9): todos a pelo menos 6 cm um do outro e a no máximo 10 cm do centro do arco (√90 ≈ 9,5 cm).\n- II: cabem com folga.\n\n**3. Entre os que servem (II e V), o de menor área é o V** (132,7 < 144). Resposta **E**.",
        {"A": "O trapézio I tem área pequena (81 cm²), mas o lado inclinado impede que os três frascos fiquem inteiros sobre ele.",
         "B": "O quadrado II serve, mas tem área maior (144 cm²) que o quarto de círculo V.",
         "C": "O quadrado 6 × 6 só comporta **um** frasco.",
         "D": "Com 3 cm de largura, não cabe nem um frasco de 6 cm de diâmetro."},
        "Primeiro elimine os suportes onde os **três** círculos não cabem; só depois compare áreas.",
        [rec("ass160", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Áreas de trapézio, quadrado, retângulo e setor circular"),
         cl(MAT, "Conhecimentos geométricos", "circunferências", "Disposição de círculos dentro de figuras planas")],
        "**Objetivo:** combinar cálculo de área com uma condição geométrica (caber três círculos).\n\n**O que facilita:** as áreas são simples.\n\n**O que dificulta:** verificar o trapézio I. Conferi em Python: os centros possíveis de um círculo de raio 3 dentro do trapézio formam uma região cuja maior distância interna é cerca de 4,5 cm, menor que os 6 cm necessários entre dois centros; logo não cabem nem dois frascos. A área de V (132,67) foi conferida.\n\n**Dados do INEP:** H9 (utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos); mediana (nota 806).",
        "Recorte as cinco bases em papel quadriculado e três círculos de 6 cm. Deixe a turma tentar encaixar: a prática resolve a dúvida do trapézio.",
        "Problemas de \"empacotamento\" de círculos em regiões são estudados na indústria para cortar chapas com menor desperdício.",
        recp("ass160"),
        fontes(160)),
}

salvar(PROVA, F)

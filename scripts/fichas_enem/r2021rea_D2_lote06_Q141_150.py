#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 141 a 150."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D2_CD7"
MAT = "Matemática"

# páginas que apareceram nas buscas desta sessão
ASS = {n: f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-ppl-2021/" for n in (141, 142, 143, 150)}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2021 PPL, caderno azul: resolução comentada (Plataforma Assaad)", u, "comentario")
XQ146 = "https://paginas.xequematenem.com.br/blog/questao-146-enem-ppl-2021"
novo("xq146", "Questão 146 do ENEM PPL 2021: gabarito e resolução (Xequemat)", XQ146, "comentario")

SEM = ("\n\n**Resolução publicada:** não encontrei resolução específica desta questão da reaplicação nas buscas; "
       "a resposta foi conferida por dois caminhos (descritos acima) e bate com o gabarito oficial.")


def fontes(n, *extra):
    return ((ASS[n],) if n in ASS else ()) + extra


F = {
    "141": mc(
        "Um refrigerante tem **85 kcal a cada 200 mL**; a lata tem **350 mL**. Um paciente com dieta de **2.800 kcal/dia** trocou **2 latas** de refrigerante por **2 latas de suco** de **25 kcal** cada.\n\nA pergunta: de quantos por cento, aproximadamente, diminuiu o consumo energético diário?",
        "**1. Uma lata de refrigerante:** 350 mL = 1,75 × 200 mL → 1,75 × 85 = **148,75 kcal**.\n\n**2. Duas latas:** 297,5 kcal. **Duas de suco:** 50 kcal.\n\n**3. Redução:** 297,5 − 50 = **247,5 kcal**.\n\n**4. Em porcentagem da dieta original:** 247,5 ÷ 2.800 ≈ 0,0884 = **8,8%**. Resposta **D**.",
        {"A": "2,1% = (85 − 25) ÷ 2.800: comparou os 85 kcal (que são de 200 mL, não de uma lata) com uma lata de suco (conta conferida).",
         "B": "4,2% fica perto de 2 × (85 − 25) ÷ 2.800 = 4,29%, mas esse valor arredonda para 4,3; não reproduzi exatamente 4,2.",
         "C": "4,4% = (148,75 − 25) ÷ 2.800: considerou só **uma** lata de cada (conferido).",
         "E": "10,6% = 297,5 ÷ 2.800: tirou o refrigerante, mas esqueceu de somar as calorias do suco (conferido)."},
        "Primeiro ache as calorias de **uma lata** (350 mL, não 200 mL). Depois: redução = refrigerante − suco.",
        [rec("ass141", "correta", "Plataforma Assaad"), rec("anvisa_rotulagem", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Redução percentual de calorias na dieta"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Calorias proporcionais ao volume")],
        "**Objetivo:** usar proporção e porcentagem com dados de rótulo.\n\n**O que facilita:** contexto familiar.\n\n**O que dificulta:** o rótulo dá o valor por 200 mL, e a lata tem 350 mL. A, C e E conferidos em Python; B (4,2) não foi reproduzido exatamente.\n\n**Dados do INEP:** H16 (resolver situação-problema que envolva a variação de grandezas proporcionais); mediana (nota 755).",
        "Peça que os alunos tragam rótulos e calculem as calorias da embalagem inteira, não só da porção indicada.",
        "A rotulagem nutricional brasileira passou a exigir informação por 100 mL e por porção, justamente para facilitar comparações como esta.",
        recp("ass141", "anvisa_rotulagem"),
        fontes(141)),
    "142": mc(
        "Uma operadora tem cinco planos. Cada um tem valor fixo **V** com **M** minutos para a mesma operadora, tarifa **T1** por minuto excedente e **T2** por minuto para outras operadoras.\n\n| Plano | V | M | T1 | T2 |\n|---|---|---|---|---|\n| A | 25 | 20 | 1,50 | 2,00 |\n| B | 60 | 65 | 1,00 | 1,20 |\n| C | 60 | 75 | 1,00 | 1,50 |\n| D | 120 | 160 | 0,80 | 0,90 |\n| E | 120 | 180 | 0,80 | 1,20 |\n\nO cliente fará **75 min** para a mesma operadora e **50 min** para outras.\n\nA pergunta: qual plano sai mais barato?",
        "Custo = V + (minutos excedentes × T1) + 50 × T2:\n\n- A: 25 + 55 × 1,50 + 50 × 2,00 = **207,50**\n- B: 60 + 10 × 1,00 + 50 × 1,20 = **130,00**\n- C: 60 + 0 + 50 × 1,50 = **135,00**\n- D: 120 + 0 + 50 × 0,90 = **165,00**\n- E: 120 + 0 + 50 × 1,20 = **180,00**\n\nO menor é o **plano B**. Resposta **B**.",
        {"A": "O plano A parece barato pelo valor fixo, mas custa R$ 207,50 por causa dos 55 minutos excedentes e da tarifa alta para outras operadoras.",
         "C": "O plano C não cobra excedente, mas a tarifa T2 maior faz o total ficar em R$ 135,00, R$ 5 a mais que o B.",
         "D": "Tem a menor T2, mas o valor fixo de R$ 120 leva a R$ 165,00.",
         "E": "R$ 180,00: valor fixo alto e T2 igual à do B."},
        "Calcule o custo **total** de cada plano com os mesmos 75 + 50 minutos. Não decida só pelo valor fixo.",
        [rec("ass142", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Comparação de planos com tarifa fixa e por minuto excedente"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Cálculo do custo total de cada plano")],
        "**Objetivo:** modelar e comparar custos de planos.\n\n**O que facilita:** basta fazer as cinco contas.\n\n**O que dificulta:** B e C ficam próximos (130 × 135), e o aluno precisa lembrar que T2 é cobrada sempre. Valores conferidos em Python.\n\n**Dados do INEP:** H16; fácil (nota 684).",
        "Peça que a turma descubra, para cada plano, a partir de quantos minutos ele passa a valer a pena (gráfico de custo × minutos).",
        "Planos de celular hoje cobram por dados (GB) e não por minuto, mas a lógica de franquia mais excedente é a mesma.",
        recp("ass142"),
        fontes(142)),
    "143": mc(
        "Um cinema cobra **R$ 30** (inteira) e **R$ 15** (meia). Em média vão **100 pessoas**: **60 meias** e **40 inteiras**. A cada **R$ 2 de desconto na inteira**, os pagantes de inteira aumentam **20%**; a cada **R$ 1 de desconto na meia**, os de meia aumentam **10%** (sobre as quantidades iniciais). A promoção dará **R$ 8** de desconto na inteira e **R$ 4** na meia. O sucesso é classificado pelo **aumento** da arrecadação: fraco (até R$ 500), regular (até R$ 800), bom (até R$ 1.200), muito bom (até R$ 2.000), ótimo (acima de R$ 2.000).\n\nA pergunta: como será classificada a promoção?",
        "**Antes:** 40 × 30 + 60 × 15 = 1.200 + 900 = **R$ 2.100**.\n\n**Inteira:** R$ 8 = 4 × R$ 2 → aumento de 4 × 20% = **80%**: 40 × 1,8 = **72 pessoas** a R$ 22 = **R$ 1.584**.\n\n**Meia:** R$ 4 = 4 × R$ 1 → aumento de 4 × 10% = **40%**: 60 × 1,4 = **84 pessoas** a R$ 11 = **R$ 924**.\n\n**Depois:** 1.584 + 924 = **R$ 2.508**. **Aumento:** 2.508 − 2.100 = **R$ 408** → **fraco**. Resposta **A**.\n\n(Confere a capacidade: 72 + 84 = 156 pessoas, abaixo de 180.)",
        {"B": "\"Regular\" exigiria aumento acima de R$ 500; o aumento é de R$ 408.",
         "C": "\"Bom\" exigiria mais de R$ 800 de aumento.",
         "D": "\"Muito bom\" exigiria mais de R$ 1.200 de aumento.",
         "E": "\"Ótimo\" pega quem compara a arrecadação **total** (R$ 2.508) com a tabela, que mede o **aumento** (conta conferida)."},
        "A tabela de sucesso fala de **aumento**: calcule a arrecadação antes e depois e faça a diferença.",
        [rec("ass143", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumento percentual de público com desconto no ingresso"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Arrecadação antes e depois da promoção")],
        "**Objetivo:** modelar receita com variação percentual de público e de preço.\n\n**O que facilita:** os aumentos são proporcionais (o texto diz para duplicar).\n\n**O que dificulta:** muitos passos e a classificação pelo aumento, não pelo total (E, conta conferida em Python: total 2.508 > 2.000).\n\n**Dados do INEP:** H17 (analisar informações envolvidas em problemas de grandezas para tomar decisões); difícil (nota 809).",
        "Monte uma planilha com descontos de R$ 2, 4, 6, 8 e 10 na inteira e veja a arrecadação em cada caso. Discuta por que dar desconto nem sempre aumenta muito a receita.",
        "Promoções como \"dia do cinema\" com ingresso mais barato usam exatamente esse cálculo de elasticidade: o público aumenta, mas cada ingresso rende menos.",
        recp("ass143"),
        fontes(143)),
    "144": mc(
        "Três estacionamentos cobram assim:\n\n- **X:** R$ 4,00 pela 1ª hora ou fração; R$ 2,50 por hora seguinte ou fração.\n- **Y:** R$ 3,70 por hora ou fração.\n- **Z:** R$ 5,00 pela 1ª hora ou fração; R$ 2,00 por hora seguinte ou fração.\n\nUma pessoa vai estacionar **1 h 50 min**; outra, **4 horas**.\n\nA pergunta: qual estacionamento cada uma deve escolher para pagar menos?",
        "**1 h 50 min** conta como **2 horas** (a fração é cobrada como hora inteira):\n- X: 4,00 + 2,50 = **6,50**; Y: 2 × 3,70 = 7,40; Z: 5,00 + 2,00 = 7,00 → **X**.\n\n**4 horas:**\n- X: 4,00 + 3 × 2,50 = 11,50; Y: 4 × 3,70 = 14,80; Z: 5,00 + 3 × 2,00 = **11,00** → **Z**.\n\nResposta **A**: X e Z.",
        {"B": "Y é o mais caro nos dois casos (7,40 e 14,80).",
         "C": "Para 1 h 50 min, Y (7,40) é mais caro que X (6,50).",
         "D": "Para 1 h 50 min, Z custa 7,00 e X custa 6,50; para 4 h, X custa 11,50 e Z, 11,00: é a ordem trocada.",
         "E": "Z é o melhor só para 4 h; para 1 h 50 min, X sai mais barato."},
        "\"Fração de hora\" se paga como hora inteira: 1 h 50 min vira **2 horas**.",
        [],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de tarifas de estacionamento com fração de hora"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Função de custo por hora ou fração")],
        "**Objetivo:** comparar regras de cobrança com arredondamento de fração de hora para cima.\n\n**O que facilita:** contas pequenas.\n\n**O que dificulta:** lembrar que 1 h 50 min cobra 2 horas. Conferi por dois caminhos: calculando os seis valores e comparando o custo das horas seguintes (Z é R$ 0,50 mais barato por hora que X depois da primeira, mas começa R$ 1,00 mais caro; só compensa a partir da 3ª hora adicional).\n\n**Dados do INEP:** H22 (utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação); fácil (nota 610)." + SEM,
        "Peça à turma que descubra a partir de quantas horas Z passa a ser melhor que X, montando uma tabela hora a hora.",
        "Estacionamentos em shoppings e aeroportos usam regras parecidas de fração; alguns municípios têm leis que obrigam a cobrança proporcional ao tempo.",
        [],
        fontes(144)),
    "145": mc(
        "Um casal aplica **R$ 100.000** a **0,8% ao mês** em juros compostos: F = C(1 + x)ⁿ. Quer saber em quantos meses o capital **dobra**. Tabela: log 1,008 = 0,003; log 1,08 = 0,03; log 1,8 = 0,20; log 2 = 0,30; log 3 = 0,47.\n\nA pergunta: qual é o número de meses?",
        "**1. Dobrar:** 200.000 = 100.000 × 1,008ⁿ → **1,008ⁿ = 2**.\n\n**2. Aplicar log:** n × log 1,008 = log 2 → n × 0,003 = 0,30.\n\n**3. Resolver:** n = 0,30 ÷ 0,003 = **100 meses**. Resposta **C**.",
        {"A": "156 ≈ 0,47 ÷ 0,003: usou log 3, como se o capital triplicasse (conta conferida: 156,7).",
         "B": "125 coincide com 100 ÷ 0,8, mas não reproduzi um raciocínio natural que leve a esse valor.",
         "D": "10 = 0,30 ÷ 0,03: usou log 1,08 (taxa de 8%) em vez de log 1,008 (0,8%) (conferido).",
         "E": "1,5 = 0,30 ÷ 0,20: usou log 1,8 (conferido)."},
        "0,8% ao mês → fator **1,008**. Dobrar → igualar a **2**. Depois é só dividir logaritmos.",
        [],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Equação exponencial resolvida com logaritmos"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Juros compostos: tempo para dobrar o capital")],
        "**Objetivo:** resolver equação exponencial de juros compostos com logaritmos.\n\n**O que facilita:** a tabela já traz log 1,008.\n\n**O que dificulta:** escolher a linha certa da tabela (1,008, não 1,08 nem 1,8). A, D e E conferidos em Python; B (125) sem origem reproduzida. Conferi a correta por um segundo caminho: 1,008¹⁰⁰ ≈ 2,22 (calculado), próximo de 2; a diferença vem do arredondamento de log 1,008 (0,00346) para 0,003 na tabela.\n\n**Dados do INEP:** H23 (avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos); difícil (nota 817)." + SEM,
        "Apresente a \"regra do 72\" (tempo para dobrar ≈ 72 ÷ taxa em %): 72 ÷ 0,8 = 90 meses. Compare com o cálculo exato e com o valor da tabela.",
        "A poupança e muitos fundos de renda fixa rendem perto de 0,5% a 1% ao mês; com essas taxas, dobrar o dinheiro leva de 6 a 12 anos.",
        [],
        fontes(145)),
    "146": mc(
        "Uma confeiteira recebeu o número de acessos semanais de um site nas últimas 5 semanas: **152, 154, 156, 158, 160**. Ela investirá na divulgação se o crescimento semanal continuar igual nas **próximas 5 semanas**.\n\nA pergunta: quantos acessos ela espera ao final desse período?",
        "Os acessos crescem **2 por semana** (uma progressão aritmética de razão 2). Daqui a 5 semanas: 160 + 5 × 2 = **170**. Resposta **B**.",
        {"A": "162 é o valor de **uma** semana depois (160 + 2).",
         "C": "172 = 160 + 6 × 2: contou uma semana a mais.",
         "D": "312 = 152 + 160: somou o primeiro e o último valores do gráfico; não faz sentido para a pergunta.",
         "E": "320 = 2 × 160: supôs que os acessos dobrariam."},
        "Descubra quanto cresce **por semana** e some isso 5 vezes ao último valor.",
        [rec("xq146", "correta", "Xequemat")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão aritmética de acessos semanais"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de barras")],
        "**Objetivo:** reconhecer uma PA num gráfico e projetar o termo futuro.\n\n**O que facilita:** razão constante e pequena.\n\n**O que dificulta:** o eixo vertical começa em 148, o que exagera visualmente o crescimento; também é preciso contar exatamente 5 semanas.\n\n**Dados do INEP:** H24 (utilizar informações expressas em gráficos ou tabelas para fazer inferências); fácil (nota 648).",
        "Mostre o mesmo gráfico com o eixo começando em zero e discuta como a escala muda a impressão de crescimento.",
        "Gráficos com eixo vertical cortado são comuns em propagandas e redes sociais e podem exagerar variações pequenas.",
        recp("xq146"),
        fontes(146, XQ146)),
    "147": mc(
        "Um quadro mostra os jogadores que marcaram 8 ou mais gols numa mesma Copa até 2010: Stábile (1930) 8; Ademir (1950) 9; Kocsis (1954) 11; Fontaine (1958) 13; Eusébio (1966) 9; Müller (1970) 10; Ronaldo (2002) 8.\n\nA pergunta: qual é a **mediana** do número de gols?",
        "**1. Ordene os valores:** 8, 8, 9, **9**, 10, 11, 13.\n\n**2. Sete valores:** a mediana é o **4º**, que é **9**. Resposta **A** (9,0).",
        {"B": "9,7 é a **média** (68 ÷ 7 ≈ 9,71), não a mediana (conta conferida).",
         "C": "10 não corresponde a nenhum cálculo de mediana; seria o 5º valor ordenado. Não reproduzi um erro natural que dê 10.",
         "D": "10,2 também não sai de um cálculo comum; não reproduzi a origem.",
         "E": "13 é o valor do **meio da tabela sem ordenar** (4º da lista, Fontaine): faltou colocar em ordem."},
        "Mediana: **primeiro ordene**, depois pegue o valor do meio.",
        [],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Mediana de um conjunto ímpar de dados")],
        "**Objetivo:** calcular a mediana de um conjunto pequeno.\n\n**O que facilita:** sete valores inteiros.\n\n**O que dificulta:** esquecer de ordenar (E) ou calcular a média (B). Ambos conferidos em Python; C e D sem origem reproduzida. Conferi a resposta por dois caminhos: ordenando e contando três valores de cada lado do 9.\n\n**Dados do INEP:** H27 (calcular medidas de tendência central ou de dispersão); mediana (nota 713)." + SEM,
        "Peça que a turma calcule média, moda e mediana dos gols e discuta qual descreve melhor \"o artilheiro típico\". O 13 de Fontaine puxa a média para cima.",
        "O recorde de Just Fontaine (13 gols em 1958) segue sem ser batido numa única edição de Copa do Mundo.",
        [],
        fontes(147)),
    "148": mc(
        "Uma empresa anuncia **90%** de germinação. Dez cooperados anotaram suas porcentagens: 90, 65, 70, 75, 95, 95, 90, 80, 80, 90. Eles querem escolher a frase correta entre: I média > 90%; II mediana > 90%; III média = 90%; IV moda = 90%; V mediana = 90%.\n\nA pergunta: qual frase está correta?",
        "**Ordene:** 65, 70, 75, 80, 80, 90, 90, 90, 95, 95.\n\n- **Média:** 830 ÷ 10 = **83%** (menor que 90): I e III erradas.\n- **Mediana:** (80 + 90) ÷ 2 = **85%** (menor que 90): II e V erradas.\n- **Moda:** o valor mais frequente é **90%** (aparece 3 vezes): **IV certa**.\n\nResposta **D**.",
        {"A": "A média é 83%, **menor** que 90% (conta conferida).",
         "B": "A mediana é 85%, menor que 90% (conferido).",
         "C": "A média é 83%, não 90% (conferido).",
         "E": "A mediana é a média dos dois valores centrais (80 e 90) = 85%; quem pega só o 6º valor ordenado (90) cai aqui."},
        "Calcule as três medidas. Com 10 valores, a mediana é a **média dos dois do meio**.",
        [],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média, mediana e moda de taxas de germinação")],
        "**Objetivo:** calcular e comparar média, mediana e moda.\n\n**O que facilita:** dez valores redondos.\n\n**O que dificulta:** a mediana com número par de valores (E). Valores conferidos em Python (média 83, mediana 85, moda 90). Conferi também contando: 90 aparece 3 vezes, 95 e 80 duas, os demais uma.\n\n**Dados do INEP:** H27; mediana (nota 739)." + SEM,
        "Discuta qual medida a cooperativa \"escolheu\" para parecer melhor e se isso é honesto. Bom gancho para falar de uso enganoso de estatística.",
        "Relatórios de empresas e propagandas costumam escolher a medida de tendência central mais favorável; ler qual medida foi usada é parte da educação estatística.",
        [],
        fontes(148)),
    "149": mc(
        "Três máquinas produzem peças: **M1** 25% (com 2% de defeito), **M2** 30% (3% de defeito) e **M3** 45% (4% de defeito).\n\nA pergunta: sabendo que uma peça é **defeituosa**, qual a probabilidade de ter vindo de **M2**?",
        "**1. Peças defeituosas de cada máquina (em fração do total):**\n- M1: 0,25 × 0,02 = 0,005\n- M2: 0,30 × 0,03 = **0,009**\n- M3: 0,45 × 0,04 = 0,018\n- Total de defeituosas: **0,032**\n\n**2. Probabilidade condicional:** 0,009 ÷ 0,032 ≈ **0,281 = 28,1%**. Resposta **B**.",
        {"A": "15,6% = 0,005 ÷ 0,032 é a chance de a defeituosa ter vindo de **M1** (conta conferida).",
         "C": "43,7% = (0,005 + 0,009) ÷ 0,032 é a chance de ter vindo de M1 **ou** M2 (conferido).",
         "D": "56,2% = 0,018 ÷ 0,032 é a chance de ter vindo de **M3** (conferido).",
         "E": "71,8% = (0,005 + 0,018) ÷ 0,032 é a chance de **não** ter vindo de M2 (conferido)."},
        "Calcule a fração de peças **defeituosas** de cada máquina e veja quanto M2 representa **dentro das defeituosas**.",
        [],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade condicional (teorema de Bayes) com máquinas e defeitos")],
        "**Objetivo:** calcular probabilidade condicional.\n\n**O que facilita:** números simples.\n\n**O que dificulta:** o aluno pode responder 3% ou 30%, que não estão nas opções, ou confundir as máquinas. Todos os distratores conferidos em Python. Conferi a correta por outro caminho: em 10.000 peças, há 50 defeituosas de M1, 90 de M2 e 180 de M3; 90 ÷ 320 = 28,1%.\n\n**Dados do INEP:** H28 (resolver situação-problema que envolva conhecimentos de estatística e probabilidade); mediana (nota 716)." + SEM,
        "Use a tabela de 10.000 peças (segundo caminho acima): é a forma mais intuitiva de ensinar Bayes sem fórmula.",
        "O mesmo raciocínio é usado para interpretar exames médicos: um teste positivo não significa 100% de chance de doença.",
        [],
        fontes(149)),
    "150": mc(
        "A senha de um cofre tem 8 dígitos (0 a 9). O usuário esqueceu os **dois últimos**, mas lembra que são **diferentes**.\n\nA pergunta: digitando ao acaso, qual a probabilidade de acertar na primeira tentativa?",
        "**Possibilidades para os dois últimos dígitos:** 10 opções para o 7º e **9** para o 8º (tem de ser diferente): 10 × 9 = **90** senhas possíveis.\n\nSó uma é a certa: probabilidade = **1/90**. Resposta **B**.",
        {"A": "2/8 não tem relação com a contagem: mistura \"2 dígitos\" com \"8 dígitos\".",
         "C": "2/90 conta a senha certa duas vezes, como se a ordem dos dígitos não importasse; mas trocar a ordem dá outra senha.",
         "D": "1/100 ignora que os dígitos são diferentes (10 × 10).",
         "E": "2/100 ignora a restrição e ainda conta a senha duas vezes."},
        "Conte as possibilidades com o **princípio multiplicativo** e lembre: os dois dígitos são **distintos**.",
        [rec("ass150", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade de acertar senha com dígitos distintos"),
         cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Arranjo de dois dígitos distintos")],
        "**Objetivo:** usar princípio multiplicativo e probabilidade.\n\n**O que facilita:** apenas dois dígitos.\n\n**O que dificulta:** a restrição \"distintos\" (D) e a ordem importar (C).\n\n**Dados do INEP:** H28; mediana (nota 740).",
        "Liste com a turma todos os pares possíveis para dois dígitos de 0 a 2 (sem repetição) e mostre que (1,2) e (2,1) são senhas diferentes.",
        "Senhas numéricas curtas são fáceis de adivinhar; por isso bancos bloqueiam a conta depois de poucas tentativas erradas.",
        recp("ass150"),
        fontes(150)),
}

salvar(PROVA, F)

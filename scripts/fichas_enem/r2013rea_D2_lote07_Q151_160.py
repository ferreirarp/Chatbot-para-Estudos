#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 2º dia (caderno 6 cinza): fichas das questões 151 a 160 (Matemática).

Figuras conferidas nos blocos do banco: praça circular com os locais ao redor (153); terreno 10 m × 31,5 m com A, C,
D, B (158); gráfico da frota, 30 milhões em 2000 e 66 milhões em 2010 (160). Contas dos distratores refeitas nesta
sessão.
"""
from base import cl, mc, salvar
from r2013rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas nesta sessão (job do firecrawl, 22/12/2026): em todas a letra publicada ("caderno
# cinza") aparece e coincide com o gabarito oficial do banco.
registrar("151", "cotacao-de-uma-moeda-em-relacao-uma-segunda-moeda-e-o-valor-que-custa-para-comprar-uma-unidade/")
registrar("152", "certa-empresa-de-telefonia-oferece-seus-clientes-dois-pacotes-de-servico/")
registrar("153", "camile-gosta-de-caminhar-em-uma-calcada-em-torno-de-uma-praca-circular-que-possui-500-metros/")
registrar("154", "todos-os-anos-receita-federal-alerta-os-contribuintes-para-nao-deixarem-o-envio-de-seus-dados/")
registrar("155", "o-turismo-brasileiro-atravessa-um-periodo-de-franca-expansao/")
registrar("156", "no-filme-o-colecionador-de-ossos-produzido-pela-columbia-pictures-corporation/")
registrar("157", "uma-fabrica-utiliza-sua-frota-particular-de-caminhoes-para-distribuir-90-toneladas/")
registrar("158", "o-proprietario-de-um-terreno-retangular-medindo-10-m-por-315-m-deseja-instalar-lampadas-nos-pontos/")
registrar("159", "uma-fabrica-possui-duas-maquinas-que-produzem-o-mesmo-tipo-de-peca-diariamente-maquina-m-produz-2/")
registrar("160", "nos-ultimos-anos-frota-de-veiculos-no-brasil-tem-crescido-de-forma-acentuada/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
RP = "razões e proporções"
PJ = "porcentagem e juros"
EQ = "equações e inequações"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
SEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "151": mc(
        "Cotação de uma moeda em outra é quanto custa comprar uma unidade da primeira usando a segunda. Suponha: 1 dólar = **1,6 real**; 1 euro = **2,4 reais**; 1 libra = **1,1 euro**.\n\nA pergunta: qual é a cotação da libra, em dólares?",
        "1. Libra em reais: 1 libra = 1,1 euro = 1,1 × 2,4 = **2,64 reais**.\n2. Libra em dólares: quantos dólares cabem em 2,64 reais? 2,64 ÷ 1,6 = **1,65 dólar**. Resposta **C**.",
        {"A": "4,224 é 1,1 × 2,4 × 1,6: multiplica pela cotação do dólar em vez de dividir.",
         "B": "2,64 é a cotação da libra em reais, não em dólares.",
         "D": "1,50 é o euro em dólares (2,4 ÷ 1,6); esquece que a libra vale 1,1 euro.",
         "E": "1,36 é 2,4 ÷ 1,6 ÷ 1,1: divide por 1,1 em vez de multiplicar."},
        "Passe tudo para reais primeiro. Quanto vale 1 libra em reais? Depois, quantos dólares compram esse valor?",
        recs("151"),
        [cl(MAT, NUM, RP, "Conversão de moedas (câmbio)"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Multiplicação e divisão com decimais")],
        prof("151",
             "converter valores usando cotações encadeadas (libra → euro → real → dólar).",
             "o enunciado dá um exemplo do que é cotação, e as contas são uma multiplicação e uma divisão.",
             "decidir quando multiplicar e quando dividir; A e E são exatamente as trocas entre multiplicar e dividir."),
        "Peça que os alunos montem uma tabela de conversão entre três moedas e confiram as contas fazendo o caminho de volta.",
        "As cotações de moedas mudam todos os dias; os valores da questão servem só de exemplo.",
        recsp("151"),
        fontes("151")),
    "152": mc(
        "Dois pacotes de telefonia: **laranja**, R$ 143,00 por mês com 300 minutos, e R$ 0,40 por minuto a mais; **azul**, R$ 80,00 por mês com 100 minutos, e R$ 0,90 por minuto a mais.\n\nA pergunta: qual é o número mínimo de minutos para o pacote laranja ser mais vantajoso que o azul?",
        "1. Até 300 minutos, o laranja custa sempre R$ 143,00.\n2. O azul custa 80 + 0,90 × (minutos − 100) acima de 100 minutos. Ele empata com o laranja quando 80 + 0,90 × (m − 100) = 143 → 0,90 × (m − 100) = 63 → m − 100 = 70 → **m = 170**.\n3. Com 170 minutos os dois custam R$ 143,00; a partir de **171 minutos** o azul fica mais caro. Resposta **C**.",
        {"A": "70 são só os minutos excedentes do azul no empate; falta somar os 100 minutos da franquia.",
         "B": "126 é 63 ÷ 0,5: usa a diferença entre as tarifas extras (0,90 − 0,40), mas o laranja ainda não cobra minuto extra nessa faixa.",
         "D": "300 é a franquia do laranja; o laranja já é mais vantajoso bem antes disso.",
         "E": SEM},
        "Até 300 minutos, quanto custa o laranja? Com quantos minutos o azul chega a esse mesmo valor?",
        recs("152"),
        [cl(MAT, ALG, FUNC, "Funções do 1º grau por partes (planos de tarifa)"),
         cl(MAT, ALG, EQ, "Equação do 1º grau e comparação de custos")],
        prof("152",
             "comparar dois planos de preço montando e resolvendo uma equação do 1º grau.",
             "o laranja tem preço fixo até 300 minutos, o que simplifica a comparação.",
             "é preciso somar os 100 minutos da franquia ao resultado e entender que \"mais vantajoso\" pede um minuto a mais que o empate; A e B atraem quem para no meio da conta."),
        "Peça que os alunos façam o gráfico do custo dos dois pacotes num mesmo plano e localizem o ponto de empate.",
        "Muitos planos de celular hoje cobram principalmente pelo pacote de dados de internet.",
        recsp("152"),
        fontes("152")),
    "153": mc(
        "Camile caminha numa calçada em volta de uma praça circular de **500 m** de extensão. A figura mostra o ponto de partida embaixo e, em volta da praça: Centro cultural (embaixo, à direita), Padaria (à direita), Sorveteria (em cima, à direita), Academia (em cima, à esquerda), Drogaria (à esquerda) e Lan house (embaixo, à esquerda). Ela andou **4 125 m** no sentido anti-horário.\n\nA pergunta: qual local é o mais próximo de onde ela parou?",
        "1. Número de voltas: 4 125 ÷ 500 = **8,25**, ou seja, 8 voltas completas e mais **1/4 de volta**.\n2. As 8 voltas completas a deixam no ponto de partida.\n3. Do ponto de partida (embaixo), 1/4 de volta no sentido anti-horário leva ao lado direito da praça: a **Padaria**. Resposta **E**.",
        {"A": "O Centro cultural fica a 1/8 de volta da partida; ela andou 1/4.",
         "B": "A Drogaria fica a 1/4 de volta no sentido horário; o enunciado diz anti-horário.",
         "C": "A Lan house fica a 1/8 de volta no sentido horário.",
         "D": "O ponto de partida seria a resposta se ela tivesse dado só voltas completas; sobram 125 m."},
        "Quantas voltas inteiras cabem em 4 125 m? Quantos metros sobram, e que fração da volta é isso?",
        recs("153"),
        [cl(MAT, GEO, "circunferências", "Voltas e frações da circunferência"),
         cl(MAT, NUM, "divisibilidade", "Divisão com resto")],
        prof("153",
             "usar divisão com resto para localizar um ponto após várias voltas numa circunferência.",
             "4 125 ÷ 500 dá um número decimal simples (8,25).",
             "o aluno precisa saber o sentido anti-horário a partir de um ponto embaixo; B é o mesmo 1/4 de volta no sentido contrário."),
        "Peça que os alunos marquem no chão um círculo e testem caminhar frações de volta nos dois sentidos.",
        "Aplicativos de corrida e caminhada medem a distância percorrida por GPS.",
        recsp("153"),
        fontes("153")),
    "154": mc(
        "A quatro dias do fim do prazo, a Receita Federal tinha recebido **16,2 milhões** de declarações, cerca de **60%** do total estimado. A média de chegada era de **90 000 declarações por hora**, 24 horas por dia.\n\nA pergunta: mantida essa média, quantas pessoas terão de pagar multa por atraso?",
        "1. Total estimado: 16,2 ÷ 0,6 = **27 milhões**.\n2. Faltam: 27 − 16,2 = **10,8 milhões**.\n3. Nos 4 dias restantes chegam: 90 000 × 24 × 4 = **8,64 milhões**.\n4. Ficam de fora: 10,8 − 8,64 = **2,16 milhões** de pessoas. Resposta **A**.",
        {"B": SEM,
         "C": SEM,
         "D": SEM,
         "E": "8,64 milhões é o número de declarações que chegam nos 4 dias, não o das que ficam de fora."},
        "Primeiro descubra o total esperado. Depois, quantas declarações ainda faltam e quantas chegam em 4 dias?",
        recs("154"),
        [cl(MAT, NUM, PJ, "Cálculo do total a partir de uma porcentagem"),
         cl(MAT, NUM, RP, "Taxa por hora e tempo total")],
        prof("154",
             "resolver um problema de várias etapas com porcentagem e taxa por unidade de tempo.",
             "cada etapa é uma conta simples, e os resultados são números exatos.",
             "são quatro etapas encadeadas; quem para em uma delas encontra valores intermediários, como E."),
        "Peça que os alunos escrevam cada etapa numa linha, com o que foi calculado e a unidade, antes de responder.",
        "A declaração do Imposto de Renda é enviada pela internet, e quem entrega depois do prazo paga multa.",
        recsp("154"),
        fontes("154")),
    "155": mc(
        "Entre 2002 e 2006, o número de pessoas que trabalham no turismo aumentou 15% e chegou a **1,8 milhão**. Cerca de **60%** desses trabalhadores estão no mercado informal, sem carteira assinada.\n\nA pergunta: quantos trabalhadores terão de ter a carteira assinada para regularizar os informais?",
        "Os informais são 60% de 1,8 milhão: 0,6 × 1,8 = **1,08 milhão**. Resposta **D**.",
        {"A": "270 mil é 15% de 1,8 milhão: usa a porcentagem do aumento, que não serve para a pergunta.",
         "B": "720 mil é 40% de 1,8 milhão: são os trabalhadores formais, que já têm carteira.",
         "C": SEM,
         "E": SEM},
        "Qual das duas porcentagens do texto fala dos trabalhadores sem carteira assinada?",
        recs("155"),
        [cl(MAT, NUM, PJ, "Porcentagem de um total"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Milhão e milhar")],
        prof("155",
             "calcular a porcentagem de um total escolhendo o dado certo do texto.",
             "é uma multiplicação só (0,6 × 1,8).",
             "o texto traz duas porcentagens (15% e 60%); A usa a errada, e B calcula o grupo complementar."),
        "Peça que os alunos sublinhem no texto o que cada número representa antes de calcular.",
        "A informalidade no trabalho continua sendo tema de pesquisas e políticas públicas no Brasil.",
        recsp("155"),
        fontes("155")),
    "156": mc(
        "No filme O colecionador de ossos, uma personagem fotografa a marca de uma pegada ao lado de uma nota de dólar, que mede cerca de **15 cm**. Na foto revelada, a nota mede **3 cm** e a pegada mede **6 cm**.\n\nA pergunta: qual é a relação entre a marca no chão e a marca na foto?",
        "1. A nota real tem 15 cm e na foto tem 3 cm: 15 ÷ 3 = **5**. Tudo na foto está 5 vezes menor que na realidade.\n2. A pegada na foto mede 6 cm, então no chão mede 6 × 5 = 30 cm.\n3. A marca no chão é **5 vezes maior** que a da foto. Resposta **A**.",
        {"B": "5 é um fator de multiplicação (vezes), não uma diferença em centímetros: no chão a pegada tem 30 cm, 24 cm a mais que na foto.",
         "C": "9 cm sai de 15 − 6: compara a nota real com a pegada na foto.",
         "D": "12 cm é 15 − 3, a diferença de tamanho da nota, não da pegada.",
         "E": SEM},
        "Quantas vezes a nota real é maior que a nota na foto? A pegada segue a mesma proporção?",
        recs("156"),
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Escala em fotografia"),
         cl(MAT, NUM, RP, "Razão entre medidas reais e na imagem")],
        prof("156",
             "usar um objeto de tamanho conhecido para descobrir a escala de uma imagem.",
             "a conta é 15 ÷ 3 = 5.",
             "o aluno precisa distinguir relação multiplicativa (vezes) de diferença (centímetros a mais); B usa o 5 como diferença."),
        "Peça que os alunos fotografem objetos ao lado de uma régua ou moeda e calculem o tamanho real a partir da foto.",
        "Fotografias de perícia costumam incluir uma régua ou outro objeto de tamanho conhecido como escala.",
        recsp("156"),
        fontes("156")),
    "157": mc(
        "Uma fábrica distribui **90 toneladas** por semana em caminhões iguais. Para aumentar a vida útil da frota, reduziu a carga máxima de cada caminhão em **meia tonelada**; com isso, precisa de **6 caminhões a mais** do que precisaria usando a carga máxima.\n\nA pergunta: quantos caminhões a fábrica usa hoje, com a redução de carga?",
        "Seja x o número de caminhões com a carga máxima c: x · c = 90.\nCom a redução: (x + 6) · (c − 0,5) = 90.\n1. Testando as alternativas (número atual = x + 6): se forem **36** caminhões, cada um leva 90 ÷ 36 = 2,5 t. Antes seriam 30 caminhões com 90 ÷ 30 = **3 t**. De fato, 3 − 2,5 = 0,5 t. ✓\n2. Pela álgebra: x² + 6x − 1 080 = 0, cuja raiz positiva é x = 30; hoje são 30 + 6 = **36**. Resposta **A**.",
        {"B": "30 é o número de caminhões com a carga máxima, antes da redução; a pergunta pede o número atual.",
         "C": SEM,
         "D": SEM,
         "E": SEM},
        "Teste as alternativas: se hoje são N caminhões, quanto cada um leva? E com N − 6 caminhões, quanto cada um levaria?",
        recs("157"),
        [cl(MAT, ALG, EQ, "Equação do 2º grau em problema"),
         cl(MAT, NUM, RP, "Grandezas inversamente proporcionais")],
        prof("157",
             "montar um sistema com duas incógnitas que leva a uma equação do 2º grau, ou testar as alternativas com divisões.",
             "testar as alternativas resolve rápido: 90 ÷ 36 = 2,5 e 90 ÷ 30 = 3.",
             "montar a equação exige duas incógnitas; e B (30) é o número antes da redução, que aparece no meio da conta."),
        "Mostre as duas estratégias (álgebra e teste das alternativas) e discuta quando cada uma é mais rápida.",
        "Empresas de transporte planejam a frota considerando carga, desgaste e custos de manutenção.",
        recsp("157"),
        fontes("157")),
    "158": mc(
        "Um terreno retangular mede **10 m por 31,5 m**. Lâmpadas nos pontos C e D (C no lado de baixo, a 2,5 m do canto A; D no lado de cima, a 2,5 m do canto B, no outro extremo) iluminam regiões circulares de **5 m de raio**. Use √3 = 1,7 e π = 3.\n\nA pergunta: qual é a área aproximada do terreno iluminada pelas lâmpadas?",
        "Cada lâmpada está numa borda, então ilumina no máximo meio círculo; e, como está a 2,5 m da lateral, parte desse meio círculo fica fora do terreno.\n1. O círculo corta a lateral num ponto P a uma altura h: h² = 5² − 2,5² → h = 5√3/2 ≈ 4,25 m.\n2. A parte iluminada de cada lâmpada = triângulo (C, A, P) + setor circular.\n- Triângulo: 2,5 × 4,25 ÷ 2 ≈ **5,3 m²**.\n- O ângulo entre o lado do terreno e CP é 60° (cos = 2,5/5 = 1/2), então o setor tem 180° − 60° = **120°**: área = π · 5² / 3 = 3 × 25 ÷ 3 = **25 m²**.\n3. Por lâmpada: 5,3 + 25 ≈ 30,3 m². Duas lâmpadas (longe uma da outra, sem sobreposição): ≈ **60,6 m²** ≈ 61. Resposta **D**.",
        {"A": "30 m² é a área iluminada por uma lâmpada só; são duas.",
         "B": SEM,
         "C": "50 m² é a soma dos dois setores de 120° (25 + 25), sem os dois triângulos.",
         "E": SEM},
        "Desenhe o círculo de uma lâmpada. Ele fica inteiro dentro do terreno? Que partes da figura são triângulo e que partes são setor?",
        recs("158"),
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Área de setor circular e de triângulo"),
         cl(MAT, GEO, "trigonometria do ângulo agudo", "Cosseno de 60° e teorema de Pitágoras")],
        prof("158",
             "decompor uma região circular cortada por retas em triângulo e setor, usando Pitágoras e trigonometria.",
             "o enunciado dá as aproximações de √3 e π, e as lâmpadas estão longe uma da outra (não há sobreposição).",
             "é preciso enxergar a decomposição em triângulo e setor de 120°; muitos alunos usam meio círculo inteiro e esquecem o corte da lateral."),
        "Peça que os alunos desenhem a situação em escala no papel quadriculado e comparem a área contada com a calculada.",
        "Projetos de iluminação pública calculam a área atendida por cada poste para decidir a distância entre eles.",
        recsp("158"),
        fontes("158")),
    "159": mc(
        "A máquina M produz 2 000 peças por dia, das quais **60** têm defeito. A máquina N produz 3 000, das quais **120** têm defeito. Um trabalhador escolhe ao acaso uma peça, e ela é defeituosa.\n\nA pergunta: qual é a probabilidade de que ela tenha sido produzida pela máquina M?",
        "Já se sabe que a peça é defeituosa, então o grupo de possibilidades são só as **peças defeituosas**: 60 + 120 = **180**.\nDessas, 60 são da máquina M: 60 ÷ 180 = **1/3**. Resposta **C**.",
        {"A": "3/100 é 60 ÷ 2 000: a chance de uma peça de M ter defeito, não a chance de uma peça defeituosa ser de M.",
         "B": "1/25 é 120 ÷ 3 000: a taxa de defeitos da máquina N.",
         "D": "3/7 compara as taxas de defeito (3% e 4%) em vez das quantidades: 3 ÷ (3 + 4). As máquinas produzem quantidades diferentes.",
         "E": "2/3 é a probabilidade de a peça defeituosa ser da máquina N (120 ÷ 180)."},
        "Se você já sabe que a peça tem defeito, de quantas peças ela pode ter vindo?",
        recs("159"),
        [cl(MAT, EST, "noções de probabilidade", "Probabilidade condicional"),
         cl(MAT, NUM, RP, "Razão entre casos favoráveis e possíveis")],
        prof("159",
             "calcular uma probabilidade condicional, restringindo o espaço amostral às peças defeituosas.",
             "as quantidades de peças defeituosas são dadas diretamente (60 e 120).",
             "o aluno tende a usar o total produzido (A e B) ou as taxas de defeito (D) em vez de restringir às defeituosas."),
        "Monte com a turma uma tabela de dupla entrada (máquina × com/sem defeito) e calcule probabilidades lendo linhas e colunas.",
        "O controle de qualidade nas indústrias usa amostragem e estatística para acompanhar a taxa de defeitos.",
        recsp("159"),
        fontes("159")),
    "160": mc(
        "Gráfico da frota de veículos no Brasil: **30 milhões** em 2000 e **66 milhões** em 2010. Supõe-se que a taxa de crescimento relativo da década 2000-2010 se mantenha na década seguinte.\n\nA pergunta: qual será o número de veículos em 2020?",
        "1. Crescimento relativo da década: 66 ÷ 30 = **2,2** (a frota foi multiplicada por 2,2, um aumento de 120%).\n2. Mantida a taxa: 66 × 2,2 = **145,2 milhões**. Resposta **E**.",
        {"A": "79,2 é 66 × 1,2: usa só o aumento de 120% como multiplicador, esquecendo de somar a frota que já existia.",
         "B": "102,0 é 66 + 36: repete o aumento absoluto (36 milhões), não a taxa relativa.",
         "C": "132,0 é 66 × 2: arredonda a taxa para o dobro.",
         "D": SEM},
        "Quantas vezes a frota cresceu de 2000 para 2010? Aplique esse mesmo fator de 2010 para 2020.",
        recs("160"),
        [cl(MAT, NUM, PJ, "Taxa de crescimento relativo"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de linha")],
        prof("160",
             "calcular uma taxa de crescimento relativo e projetá-la para o período seguinte.",
             "o gráfico destaca os dois valores necessários (30 e 66 milhões).",
             "o aluno precisa distinguir crescimento relativo (multiplicar) de absoluto (somar); B repete o aumento absoluto."),
        "Compare com a turma as projeções absoluta e relativa e discuta qual é mais realista para a frota de veículos.",
        "Projeções como a da questão supõem que a taxa se mantém; na prática, o crescimento pode mudar com a economia e as políticas de transporte.",
        recsp("160"),
        fontes("160")),
}

salvar(PROVA, F)

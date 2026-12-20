#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 2º dia (caderno 6): fichas das questões 146 a 155 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2014rea_D2_comum import PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("146", "um-homem-determinado-melhorar-sua-saude-resolveu-andar-diariamente-numa-praca-circular/", AS + "27842")
registrar("147", "enquanto-lampadas-comuns-tem-8-mil-horas-de-vida-util-lampadas-led-tem-50-mil-horas/", AS + "27844")
registrar("148", "um-construtor-pretende-murar-um-terreno-e-para-isso-precisa-calcular-o-seu-perimetro/", AS + "27848")
registrar("149", "probabilidade-de-um-empregado-permanecer-em-uma-dada-empresa-particular-por-10-anos-ou-mais/", AS + "27851")
registrar("150", "o-criador-de-uma-especie-de-peixe-tem-sete-tanques-sendo-que-cada-tanque-contem-14-600-litros/", AS + "27853")
registrar("151", "um-agricultor-possui-em-sua-fazenda-um-silo-para-armazenar-sua-producao-de-milho/", AS + "27858")
registrar("152", "um-construtor-precisa-revestir-o-piso-de-uma-sala-retangular-para-essa-tarefa-ele-dispoe-de-dois/", AS + "27861")
registrar("153", "tabela-apresenta-uma-estimativa-da-evolucao-da-populacao-brasileira-por-faixa-etaria-em-milhoes/", AS + "27863")
registrar("154", "um-artista-deseja-pintar-em-um-quadro-uma-figura-na-forma-de-triangulo-equilatero-abc-de-lado/", AS + "27866")
registrar("155", "caixa-dagua-de-uma-casa-tem-forma-de-um-paralelepipedo-reto-retangulo-e-possui-dimensoes/", AS + "27869")

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
MAT = "Matemática"
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
AGE = "Conhecimentos algébricos/geométricos"
VOL = "comprimentos, áreas e volumes"
UNI = "grandezas, unidades de medida e escalas"

F = {
    "146": mc(
        "Um homem caminha todo dia em volta de uma **praça circular de 50 m de raio**, dando exatamente **15 voltas**. Use **π = 3**.\n\nA pergunta: que distância ele percorre por dia?",
        "1) Comprimento de uma volta: C = 2πr = 2 × 3 × 50 = **300 m**.\n2) Em 15 voltas: 15 × 300 = **4 500 m = 4,5 km**. Resposta **E**.",
        {"A": "0,30 km é o comprimento de uma volta só (300 m); faltou multiplicar por 15.",
         "B": "0,75 km sai de 15 × 50 m: usa o raio no lugar do comprimento da circunferência.",
         "C": "1,50 km sai de 15 × 100 m: usa o diâmetro, sem multiplicar por π.",
         "D": "2,25 km sai de 15 × 3 × 50: usa πr, esquecendo o 2 da fórmula 2πr."},
        "Qual é a fórmula do comprimento da circunferência? Quanto mede uma volta? E quinze?",
        recs("146"),
        [cl(MAT, GEO, VOL, "Comprimento da circunferência"),
         cl(MAT, GEO, UNI, "Conversão de metros para quilômetros")],
        prof("146",
             "calcular a distância percorrida em várias voltas de uma circunferência.",
             "π = 3 deixa a conta inteira e simples.",
             "cada alternativa errada corresponde a um erro na fórmula 2πr ou a esquecer as 15 voltas."),
        "Peça que a turma meça com barbante o contorno de objetos redondos e divida pelo diâmetro, para encontrar um valor próximo de π.",
        "Pistas de caminhada em praças costumam ter placas com a distância de uma volta, calculada da mesma forma.",
        recsp("146"),
        fontes("146")),
    "147": mc(
        "Lâmpadas comuns duram **8 mil horas**; lâmpadas LED, **50 mil horas**.\n\nA pergunta: desprezando a parte decimal, quantos dias a mais dura a lâmpada LED?",
        "1) Diferença em horas: 50 000 − 8 000 = **42 000 horas**.\n2) Em dias: 42 000 ÷ 24 = **1 750 dias**. Resposta **A**.",
        {"B": SEMORIGEM,
         "C": "2 083 dias é a duração total da LED (50 000 ÷ 24), sem descontar a da lâmpada comum.",
         "D": "42 000 é a diferença em horas, não em dias.",
         "E": "1 008 000 multiplica as 42 000 horas por 24, quando deveria dividir."},
        "Primeiro calcule quantas horas a mais a LED dura. Depois, transforme horas em dias.",
        recs("147"),
        [cl(MAT, GEO, UNI, "Conversão de horas em dias"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Diferença e divisão")],
        prof("147",
             "calcular a diferença de durabilidade e convertê-la de horas para dias.",
             "as contas são diretas.",
             "D e E atraem quem esquece de converter ou converte no sentido errado."),
        "Peça que a turma estime quantos anos dura cada lâmpada se ficar acesa 6 horas por dia.",
        "A substituição das lâmpadas comuns por LED reduziu o consumo de energia na iluminação de casas e ruas no Brasil.",
        recsp("147"),
        fontes("147")),
    "148": mc(
        "Um terreno está desenhado no plano cartesiano, em escala **1 : 500** (medidas do desenho em cm). Os vértices são (1, 1), (1, 6), (7, 6), (9, 4) e (9, 1). Use **√8 = 2,8**.\n\nA pergunta: qual é o perímetro do terreno, em metros?",
        "1) Lados no desenho: esquerdo 6 − 1 = **5**; de cima 7 − 1 = **6**; direito 4 − 1 = **3**; de baixo 9 − 1 = **8**; lado inclinado, de (7, 6) a (9, 4): √(2² + 2²) = √8 = **2,8** cm.\n2) Perímetro no desenho: 5 + 6 + 2,8 + 3 + 8 = **24,8 cm**.\n3) Na realidade: 24,8 × 500 = 12 400 cm = **124 m**. Resposta **C**.",
        {"A": "110 m sai de somar só os lados horizontais e verticais (22 cm), esquecendo o lado inclinado.",
         "B": "120 m sai de tomar o lado inclinado como 2 cm (24 cm no desenho), em vez de √8.",
         "D": "130 m sai de somar os dois catetos (2 + 2 = 4 cm) no lugar do lado inclinado (26 cm no desenho).",
         "E": SEMORIGEM},
        "Quanto mede no desenho cada lado reto? E o lado inclinado (use Pitágoras)? Depois aplique a escala.",
        recs("148"),
        [cl(MAT, AGE, "plano cartesiano", "Distância entre pontos e perímetro de polígono"),
         cl(MAT, GEO, UNI, "Escala 1 : 500")],
        prof("148",
             "calcular o perímetro de um polígono no plano cartesiano e convertê-lo pela escala.",
             "os lados horizontais e verticais são lidos direto nos eixos.",
             "é preciso usar Pitágoras no lado inclinado e converter cm para m na escala."),
        "Peça que a turma desenhe a planta da sala de aula em escala e calcule o perímetro real a partir do desenho.",
        "Plantas de terrenos e de imóveis usam escalas como 1 : 100 e 1 : 500, e a medida real se obtém multiplicando pela escala.",
        recsp("148"),
        fontes("148")),
    "149": mc(
        "A probabilidade de um empregado ficar numa empresa por **10 anos ou mais** é **1/6**. Um homem e uma mulher começam a trabalhar no mesmo dia, e seus tempos de permanência são **independentes**.\n\nA pergunta: qual é a probabilidade de **ambos** ficarem **menos de 10 anos**?",
        "1) Probabilidade de cada um ficar menos de 10 anos (evento complementar): 1 − 1/6 = **5/6**.\n2) Como os eventos são independentes, multiplica-se: 5/6 × 5/6 = **25/36**. Resposta **B**.",
        {"A": "60/36 soma as probabilidades (5/6 + 5/6), e uma probabilidade nunca passa de 1.",
         "C": SEMORIGEM,
         "D": "12/36 soma as probabilidades de ficar 10 anos ou mais (1/6 + 1/6).",
         "E": "1/36 é a probabilidade de os dois ficarem 10 anos ou mais (1/6 × 1/6)."},
        "Qual é a chance de uma pessoa ficar menos de 10 anos? Para os dois ao mesmo tempo, soma-se ou multiplica-se?",
        recs("149"),
        [cl(MAT, EST, "noções de probabilidade", "Evento complementar e eventos independentes")],
        prof("149",
             "calcular a probabilidade de dois eventos independentes a partir do evento complementar.",
             "a pergunta é direta, e 1/6 gera um complementar simples.",
             "A e D atraem quem soma em vez de multiplicar; E, quem esquece o complementar."),
        "Peça que a turma simule a situação com dois dados (sair 6 = ficar 10 anos) e conte quantas vezes nenhum dos dois dá 6 em 36 jogadas.",
        "Estatísticas de permanência no emprego são acompanhadas pelo IBGE e pelo Ministério do Trabalho.",
        recsp("149"),
        fontes("149")),
    "150": mc(
        "Um criador tem **7 tanques**, cada um com **14 600 litros** de água. Há em média **5 peixes por m³**, e cada peixe come **1 litro de ração por semana**.\n\nA pergunta: qual é a capacidade mínima do silo, em litros, para a ração de uma semana?",
        "1) Volume de cada tanque em m³: 14 600 L ÷ 1 000 = **14,6 m³**.\n2) Peixes por tanque: 14,6 × 5 = **73**.\n3) Total de peixes: 73 × 7 = **511**.\n4) Ração por semana: 511 × 1 L = **511 litros**. Resposta **A**.",
        {"B": "5 110 sai de converter litros em m³ dividindo por 100, em vez de 1 000.",
         "C": "51 100 sai de converter litros em m³ dividindo por 10, em vez de 1 000.",
         "D": "511 000 trata os litros como se fossem m³ (7 × 14 600 × 5), sem converter.",
         "E": SEMORIGEM},
        "Quantos litros há em 1 m³? Converta o volume dos tanques antes de contar os peixes.",
        recs("150"),
        [cl(MAT, GEO, UNI, "Conversão de litros em metros cúbicos"),
         cl(MAT, NUM, "razões e proporções", "Densidade de peixes por metro cúbico")],
        prof("150",
             "converter litros em m³ e usar a densidade de peixes para calcular a ração semanal.",
             "depois da conversão, as contas são multiplicações simples.",
             "as alternativas erradas vêm de converter litros em m³ com o fator errado."),
        "Peça que a turma descubra quantos litros cabem na caixa-d'água da escola a partir das medidas em metros.",
        "O Brasil tem a tilápia como principal peixe de criação, e a piscicultura em tanques cresceu nos últimos anos.",
        recsp("150"),
        fontes("150")),
    "151": mc(
        "Um silo tem forma de paralelepípedo, com base quadrada de lado **L** e altura **h**. O agricultor quer um silo novo, do mesmo formato, com o **dobro da capacidade**. Tipos disponíveis (lado; altura): I (L; 2h), II (2L; h), III (2L; 2h), IV (4L; h), V (L; 4h).\n\nA pergunta: que tipo de silo ele deve escolher?",
        "Volume do silo atual: V = L × L × h = **L²h**. O novo precisa de **2L²h**.\n- I: L² × 2h = **2L²h** (dobro).\n- II: (2L)² × h = 4L²h.\n- III: (2L)² × 2h = 8L²h.\n- IV: (4L)² × h = 16L²h.\n- V: L² × 4h = 4L²h.\nSó o tipo **I** dobra a capacidade. Resposta **A**.",
        {"B": "Dobrar o lado da base multiplica o volume por 4 (o lado entra ao quadrado): 4L²h.",
         "C": "Dobrar lado e altura multiplica o volume por 8: 8L²h.",
         "D": "Lado 4L multiplica o volume por 16: 16L²h.",
         "E": "Altura 4h multiplica o volume por 4: 4L²h."},
        "Escreva o volume de cada silo em função de L e h. Qual deles é exatamente 2L²h?",
        recs("151"),
        [cl(MAT, GEO, VOL, "Volume de paralelepípedo e efeito de mudar as dimensões"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Volume proporcional ao quadrado do lado e à altura")],
        prof("151",
             "relacionar mudanças nas dimensões de um paralelepípedo à variação do volume.",
             "basta escrever o volume de cada tipo com L e h.",
             "B atrai quem acha que dobrar o lado dobra o volume, esquecendo que a base tem dois lados."),
        "Peça que a turma monte dois cubos de papel, um com o dobro da aresta do outro, e conte quantos cubos pequenos cabem no grande.",
        "Silos de grãos são essenciais para a armazenagem da safra, e a falta de armazéns é um gargalo conhecido da agricultura brasileira.",
        recsp("151"),
        fontes("151")),
    "152": mc(
        "Para revestir uma sala de **5 m × 6 m**, há dois tipos de cerâmica: **quadrada** de lado 20 cm, a **R$ 8,00** a peça, e **triangular** (triângulo retângulo isósceles de catetos de 20 cm), a **R$ 6,00** a peça. Sejam x o número de peças quadradas e y o de triangulares. É preciso ter 0,04x + 0,02y ≥ 30 e gastar o mínimo possível.\n\nA pergunta: que expressão deve ser a menor possível?",
        "A restrição já trata da área: cada quadrada cobre 0,2 × 0,2 = 0,04 m², cada triangular cobre metade disso (0,02 m²), e a sala tem 30 m². O que se quer minimizar é o **gasto**: x peças a R$ 8,00 e y peças a R$ 6,00 custam **8x + 6y**. Resposta **A**.",
        {"B": "6x + 8y troca os preços: a quadrada custa R$ 8,00 e a triangular, R$ 6,00.",
         "C": "0,32x + 0,12y multiplica cada preço pela área da peça; isso não é o gasto em reais.",
         "D": "0,32x + 0,02y mistura preço vezes área para a quadrada com só a área para a triangular.",
         "E": "0,04x + 0,12y mistura área da quadrada com preço vezes área da triangular."},
        "O que o construtor quer gastar pouco: área ou dinheiro? Quanto custa cada peça?",
        recs("152"),
        [cl(MAT, ALG, "equações e inequações", "Função custo e restrição de área"),
         cl(MAT, GEO, VOL, "Área de quadrado e de triângulo retângulo")],
        prof("152",
             "montar a função custo a ser minimizada num problema com restrição de área.",
             "os preços das peças são dados diretamente.",
             "C, D e E misturam a área das peças com o preço, e B troca os preços."),
        "Peça que a turma calcule o custo de revestir a sala só com quadradas e só com triangulares e compare.",
        "Problemas de minimizar custo com restrições, como este, são a base da programação linear, usada na logística e na indústria.",
        recsp("152"),
        fontes("152")),
    "153": mc(
        "Tabela da estimativa da população brasileira (milhões) por faixa etária: **até 14 anos**: 49 (2020), 48 (2030), 48 (2045). **Total**: 210 (2020), 223 (2030), 236 (2045).\n\nA pergunta: qual valor mais se aproxima da **média dos percentuais** da população até 14 anos nesses três anos?",
        "1) Percentual em cada ano:\n- 2020: 49 ÷ 210 ≈ **23,3%**;\n- 2030: 48 ÷ 223 ≈ **21,5%**;\n- 2045: 48 ÷ 236 ≈ **20,3%**.\n2) Média dos percentuais: (23,3 + 21,5 + 20,3) ÷ 3 ≈ **21,7%**. Resposta **B**.",
        {"A": "21,5% é o percentual de um ano só (2030), não a média dos três.",
         "C": "48,0 é a mediana dos números absolutos (49, 48, 48), em milhões, e não um percentual.",
         "D": "48,3 é a média dos números absolutos (49 + 48 + 48) ÷ 3, em milhões, e não um percentual.",
         "E": SEMORIGEM},
        "A pergunta pede percentuais. Divida a população até 14 anos pelo total de cada ano antes de tirar a média.",
        recs("153"),
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média de percentuais"),
         cl(MAT, NUM, "porcentagem e juros", "Percentual de uma faixa etária no total")],
        prof("153",
             "calcular percentuais a partir de uma tabela e tirar a média deles.",
             "a tabela traz os totais de cada ano.",
             "C e D atraem quem tira a média dos valores absolutos, sem calcular os percentuais."),
        "Peça que a turma calcule também o percentual da faixa de 50 anos ou mais e discuta o envelhecimento da população.",
        "O Censo de 2022 confirmou o envelhecimento da população brasileira, com queda da proporção de crianças e aumento da de idosos.",
        recsp("153"),
        fontes("153")),
    "154": mc(
        "Um artista pinta um **triângulo equilátero ABC de lado 1 m**. Ele liga os pontos médios D, E e F dos lados, formando quatro triângulos menores, e pinta o do meio, **DEF**.\n\nA pergunta: qual é a área pintada, em m²?",
        "Ligando os pontos médios, o triângulo fica dividido em **4 triângulos equiláteros iguais**, de lado 1/2.\n- Área de ABC: (√3/4) × 1² = **√3/4**.\n- Área de DEF: um quarto disso, ou (√3/4) × (1/2)² = **√3/16** m². Resposta **B**.",
        {"A": "1/16 esquece o √3 da fórmula da área do triângulo equilátero.",
         "C": "1/8 esquece o √3 e divide a área por 2, em vez de por 4.",
         "D": "√3/8 é a metade da área do triângulo grande, mas o triângulo do meio é um quarto dela.",
         "E": "√3/4 é a área do triângulo inteiro ABC."},
        "Em quantos triângulos iguais o grande fica dividido? Qual é a fórmula da área de um triângulo equilátero?",
        recs("154"),
        [cl(MAT, GEO, VOL, "Área do triângulo equilátero"),
         cl(MAT, GEO, "congruência e semelhança de triângulos", "Triângulo formado pelos pontos médios")],
        prof("154",
             "calcular a área do triângulo formado pelos pontos médios de um triângulo equilátero.",
             "a figura mostra os quatro triângulos iguais.",
             "o aluno precisa lembrar a fórmula com √3, e D atrai quem divide por 2 em vez de por 4."),
        "Peça que a turma recorte um triângulo equilátero de papel, dobre nos pontos médios e confira que os quatro triângulos menores se sobrepõem.",
        "Repetir esse processo em cada triângulo menor gera o triângulo de Sierpinski, um exemplo famoso de fractal.",
        recsp("154"),
        fontes("154")),
    "155": mc(
        "Uma caixa-d'água tem forma de paralelepípedo, com dimensões externas **4,0 m × 3,0 m × 2,5 m**. Todas as faces externas, incluindo a tampa, serão impermeabilizadas. Cada **litro** cobre **17 700 cm²**; são necessárias **3 demãos**; o produto vem em **galões de 4 litros**.\n\nA pergunta: qual é o número mínimo de galões?",
        "1) Área das 6 faces: 2 × (4 × 3 + 4 × 2,5 + 3 × 2,5) = 2 × (12 + 10 + 7,5) = **59 m²** = 590 000 cm².\n2) Litros por demão: 590 000 ÷ 17 700 ≈ **33,3 L**.\n3) Três demãos: 33,3 × 3 = **100 L**.\n4) Galões: 100 ÷ 4 = **25**. Resposta **D**.",
        {"A": "9 galões cobrem só uma demão (33,3 ÷ 4 ≈ 8,3, arredondado para 9).",
         "B": SEMORIGEM,
         "C": SEMORIGEM,
         "E": SEMORIGEM},
        "Calcule a área das seis faces. Quantos litros cobrem essa área uma vez? E três vezes?",
        recs("155"),
        [cl(MAT, GEO, VOL, "Área total de paralelepípedo"),
         cl(MAT, GEO, UNI, "Conversão de m² para cm² e cálculo de quantidade de produto")],
        prof("155",
             "calcular a área total de um paralelepípedo e a quantidade de produto para três demãos.",
             "o resultado final dá um número inteiro de galões.",
             "são várias etapas, com conversão de unidades (m² para cm²), e A atrai quem esquece as três demãos."),
        "Peça que a turma calcule quanta tinta seria necessária para pintar as paredes da sala de aula, com duas demãos.",
        "A Lei 14.026/2020 (novo marco do saneamento) estabeleceu metas de acesso à água tratada até 2033.",
        recsp("155"),
        fontes("155")),
}

salvar(PROVA, F)

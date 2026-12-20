#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 2º dia (caderno 6): fichas das questões 156 a 165 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2014rea_D2_comum import PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("156", "em-uma-cidade-os-impostos-que-incidem-sobre-o-consumo-de-energia-eletrica-residencial-sao-de-30/", AS + "27871")
registrar("157", "um-cliente-fez-um-orcamento-com-uma-cozinheira-para-comprar-10-centos-de-quibe-e-15-centos/", AS + "27874")
# 158: o título da página do Descomplica diz "Questão 157", mas o endereço e o texto são os desta questão.
registrar("158", "uma-pessoa-usa-um-programa-de-computador-que-descreve-o-desenho-da-onda-sonora-correspondente/", AS + "27876")
registrar("159", "os-sistemas-de-cobranca-dos-servicos-de-taxi-nas-cidades-e-b-sao-distintos/", AS + "27879")
registrar("160", "figura-mostra-os-precos-da-gasolina-no-brasil-e-nos-estados-unidos-eua-feita-conversao-para/", AS + "27881")
registrar("161", "uma-revista-publicara-os-dados-apresentados-no-grafico-sobre-como-os-tipos-sanguineos/", AS + "27884")
registrar("162", "vazao-de-agua-em-m3-h-em-tubulacoes-pode-ser-medida-pelo-produto-da-area-da-secao-transversal/", AS + "27887")
registrar("163", "pesquisas-indicam-que-o-numero-de-bacterias-x-e-duplicado-cada-quarto-de-hora-um-aluno-resolveu/", AS + "27889")
registrar("164", "os-salarios-em-reais-dos-funcionarios-de-uma-empresa-sao-distribuidos-conforme-o-quadro/", AS + "27891")
registrar("165", "um-ciclista-participara-de-uma-competicao-e-treinara-alguns-dias-da-seguinte-maneira-no-primeiro/", AS + "27894")

FIS = "Física"
SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
MAT = "Matemática"
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
AGE = "Conhecimentos algébricos/geométricos"
VOL = "comprimentos, áreas e volumes"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"

F = {
    "156": mc(
        "Numa cidade, os impostos sobre a conta de luz são de **30% sobre o custo do consumo**. O valor total da conta é o consumo **mais** os impostos. Seja **x** o valor total da conta e **y** o valor dos impostos.\n\nA pergunta: que expressão relaciona x e y?",
        "Chame de c o custo do consumo.\n- Impostos: y = 0,3c.\n- Conta total: x = c + 0,3c = 1,3c, ou seja, c = x/1,3.\nSubstituindo: **y = 0,3 · x/1,3**. Resposta **A**.",
        {"B": "y = 0,3x calcula 30% sobre o total da conta, mas o imposto incide sobre o consumo, que é menor que o total.",
         "C": "x/1,3 é o custo do consumo (sem impostos), e não o valor dos impostos.",
         "D": "y = 1,3x/0,3 daria um imposto maior que a própria conta.",
         "E": "y = 0,7x seria o consumo se o imposto fosse 30% do total; e nem isso é o valor do imposto."},
        "Chame o custo do consumo de c. Escreva x e y em função de c e depois elimine c.",
        recs("156"),
        [cl(MAT, NUM, "porcentagem e juros", "Imposto sobre o valor sem imposto (\"por fora\")"),
         cl(MAT, ALG, "equações e inequações", "Relação algébrica entre total e imposto")],
        prof("156",
             "relacionar algebricamente o total de uma conta e o imposto calculado sobre o consumo.",
             "o caminho é curto com uma variável auxiliar para o consumo.",
             "B atrai quem aplica os 30% sobre o total, e não sobre o consumo."),
        "Peça que a turma pegue uma conta de luz real e identifique o valor do consumo, dos impostos e do total.",
        "As contas de luz no Brasil trazem impostos como ICMS, PIS e Cofins, além da bandeira tarifária, discriminados na fatura.",
        recsp("156"),
        fontes("156")),
    "157": mc(
        "Um cliente orçou **10 centos de quibe e 15 de coxinha** por **R$ 680,00**. Depois comprou **20 centos de quibe e 30 de coxinha**, com **10% de desconto** no cento de quibe e **15%** no de coxinha, pagando **R$ 1 182,00**.\n\nA pergunta: quanto o cliente pagou pelo cento de coxinha?",
        "Seja q o preço do cento de quibe e c o da coxinha (sem desconto).\n- 1ª compra: 10q + 15c = 680.\n- 2ª compra: 20 × 0,9q + 30 × 0,85c = 1 182 → 18q + 25,5c = 1 182.\nMultiplicando a 1ª por 1,8: 18q + 27c = 1 224. Subtraindo: 1,5c = 42 → **c = 28** (e q = 26).\nCom o desconto de 15%: 28 × 0,85 = **R$ 23,80**. Resposta **B**.",
        {"A": "R$ 23,40 é o preço do cento de **quibe** com desconto (26 × 0,9).",
         "C": SEMORIGEM,
         "D": SEMORIGEM,
         "E": SEMORIGEM},
        "Monte duas equações, uma para cada compra. Lembre que a pergunta é o preço pago, já com desconto.",
        recs("157"),
        [cl(MAT, AGE, "paralelismo e perpendicularidade, sistemas de equações", "Sistema de equações do 1º grau"),
         cl(MAT, NUM, "porcentagem e juros", "Descontos de 10% e 15%")],
        prof("157",
             "montar e resolver um sistema de equações com descontos percentuais.",
             "o sistema tem números que se eliminam com uma multiplicação simples.",
             "é preciso lembrar que a pergunta é o preço com desconto, e A atrai quem confunde quibe com coxinha."),
        "Peça que a turma confira a solução substituindo q = 26 e c = 28 nas duas compras.",
        "Descontos por quantidade, como no atacado, são comuns na compra de salgados para festas.",
        recsp("157"),
        fontes("157")),
    "158": mc(
        "Um programa desenha uma onda sonora com a equação **y = a · sen[b(x + c)]**, com a, b e c positivos. A pessoa quer tornar o som **mais agudo**, e para isso precisa **diminuir o período** da onda.\n\nA pergunta: que parâmetro(s) precisa(m) ser alterado(s)?",
        "Em y = a · sen[b(x + c)]:\n- **a** muda a **amplitude** (a altura da onda, ligada ao volume);\n- **c** desloca a onda para os lados (fase), sem mudar seu formato;\n- **b** muda o **período**: T = 2π/b.\nPara diminuir o período, basta **aumentar b**. Resposta **B**.",
        {"A": "a muda só a amplitude, não o período.",
         "C": "c só desloca a onda horizontalmente, sem mudar o período.",
         "D": "Só b altera o período; mudar a não é necessário.",
         "E": "Só b altera o período; mudar c não é necessário."},
        "Qual é a fórmula do período da função seno? Que parâmetro aparece nela?",
        recs("158"),
        [cl(MAT, ALG, "relações no ciclo trigonométrico e funções trigonométricas", "Período da função seno: T = 2π/b"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Som agudo: frequência maior, período menor")],
        prof("158",
             "identificar o parâmetro que altera o período de uma função seno.",
             "a pergunta já diz que é preciso mudar o período.",
             "o aluno precisa conhecer o papel de cada parâmetro da função trigonométrica."),
        "Use um aplicativo de gráficos para mostrar à turma o efeito de mudar a, b e c em y = a · sen[b(x + c)].",
        "Aplicativos de afinação de instrumentos medem a frequência do som, que é o inverso do período.",
        recsp("158"),
        fontes("158")),
    "159": mc(
        "Táxi na cidade **A**: bandeirada R$ 3,45 + R$ 2,05 por km. Na cidade **B**: bandeirada R$ 3,60 + R$ 1,90 por km. Uma pessoa percorreu **6 km** em cada cidade.\n\nA pergunta: qual valor mais se aproxima da diferença entre as **médias do custo por quilômetro** das duas corridas?",
        "1) Corrida em A: 3,45 + 6 × 2,05 = **R$ 15,75**; média por km: 15,75 ÷ 6 = **R$ 2,625**.\n2) Corrida em B: 3,60 + 6 × 1,90 = **R$ 15,00**; média por km: 15,00 ÷ 6 = **R$ 2,50**.\n3) Diferença: 2,625 − 2,50 = **0,125 ≈ 0,13**. Resposta **E**.",
        {"A": "0,75 é a diferença entre os valores totais das corridas (15,75 − 15,00), sem dividir por 6 km.",
         "B": SEMORIGEM,
         "C": SEMORIGEM,
         "D": SEMORIGEM},
        "Calcule o valor total de cada corrida. Depois divida cada total pelos 6 km e compare.",
        recs("159"),
        [cl(MAT, ALG, "gráficos e funções", "Função afim: bandeirada mais valor por quilômetro"),
         cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Custo médio por quilômetro")],
        prof("159",
             "calcular o custo médio por quilômetro de duas corridas e compará-los.",
             "as contas usam multiplicação e divisão simples.",
             "A atrai quem para na diferença dos totais, sem dividir pelos quilômetros."),
        "Peça que a turma descubra a partir de quantos quilômetros a corrida da cidade B fica mais barata que a da A.",
        "Aplicativos de transporte cobram por distância e por tempo, e a comparação de preços segue a mesma lógica da função afim.",
        recsp("159"),
        fontes("159")),
    "160": mc(
        "Preço da gasolina (em reais, por litro): **Brasil R$ 2,80** = refinaria 1,37 + tributos 1,00 + distribuição e revenda 0,43. **EUA R$ 2,00** = refinaria 1,52 + tributos 0,26 + distribuição e revenda 0,22. Suponha que o Brasil reduza tributos, distribuição e revenda, **sem mudar a refinaria**, até o preço final ficar igual ao dos EUA.\n\nA pergunta: qual seria, aproximadamente, o percentual de redução de tributos, distribuição e revenda?",
        "1) Hoje, no Brasil, tributos + distribuição e revenda = 1,00 + 0,43 = **R$ 1,43**.\n2) Para o preço final ser R$ 2,00 com a refinaria em R$ 1,37, essa parte tem de cair para 2,00 − 1,37 = **R$ 0,63**.\n3) Redução: 1,43 − 0,63 = **R$ 0,80**, que em relação a 1,43 é 0,80 ÷ 1,43 ≈ **56%**. Resposta **C**.",
        {"A": "29% é a redução de 0,80 calculada sobre o preço total (2,80), e não sobre a parte que seria reduzida.",
         "B": "44% é a fração que **sobra** (0,63 ÷ 1,43), e não a que é reduzida.",
         "D": "63 é o valor que deveria sobrar (R$ 0,63), lido como se fosse porcentagem.",
         "E": "80 é a redução em centavos (R$ 0,80), lida como se fosse porcentagem."},
        "Qual parte do preço brasileiro pode mudar? Quanto ela vale hoje e quanto deveria valer?",
        recs("160"),
        [cl(MAT, NUM, "porcentagem e juros", "Percentual de redução sobre uma parcela do preço"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de composição de preço")],
        prof("160",
             "calcular o percentual de redução de uma parcela do preço a partir de um gráfico.",
             "o gráfico traz todos os valores escritos.",
             "o percentual precisa ser calculado sobre a parcela certa (1,43), e cada distrator usa uma base ou valor errado."),
        "Peça que a turma pesquise a composição atual do preço da gasolina no site da Petrobras ou da ANP e refaça a conta.",
        "A Petrobras e a ANP divulgam a composição do preço dos combustíveis, que inclui refinaria, tributos federais e estaduais, etanol anidro e margens de distribuição e revenda.",
        recsp("160"),
        fontes("160")),
    "161": mc(
        "Gráfico dos tipos sanguíneos na população brasileira (%): **grupo A**: Rh+ 36, Rh− 6; **AB**: Rh+ 3, Rh− 2; **B**: Rh+ 8, Rh− 2; **O**: Rh+ 34, Rh− 9. O editor quer um gráfico de setores em que **cada grupo** (A, AB, B, O) seja um setor.\n\nA pergunta: quanto medirá, em graus, o ângulo do maior setor?",
        "1) Percentual de cada grupo (somando Rh+ e Rh−): A = 42%; AB = 5%; B = 10%; **O = 43%**.\n2) O maior é o grupo O: 43% de 360° = 0,43 × 360 = **154,8°**. Resposta **E**.",
        {"A": SEMORIGEM,
         "B": "122,4° corresponde a 34% (só O Rh+), sem somar o O Rh−.",
         "C": "129,6° corresponde a 36% (só A Rh+), a maior barra do gráfico, sem somar por grupo.",
         "D": "151,2° corresponde ao grupo A (42%), que é o segundo maior, e não o maior."},
        "Os setores são por grupo (A, AB, B, O). Some Rh+ e Rh− de cada grupo antes de comparar.",
        recs("161"),
        [cl(MAT, EST, "representação e análise de dados", "Conversão de gráfico de barras em gráfico de setores"),
         cl(MAT, GEO, "ângulos", "Ângulo central proporcional ao percentual")],
        prof("161",
             "converter percentuais de um gráfico de barras em ângulos de um gráfico de setores.",
             "a conta (percentual × 360) é direta.",
             "é preciso somar Rh+ e Rh− de cada grupo, e C atrai quem pega a maior barra isolada."),
        "Peça que a turma desenhe o gráfico de setores completo, com transferidor, a partir dos percentuais dos quatro grupos.",
        "Os hemocentros divulgam campanhas quando os estoques de certos tipos sanguíneos, como O negativo, ficam baixos.",
        recsp("161"),
        fontes("161")),
    "162": mc(
        "A vazão de água (m³/h) numa tubulação é o produto da **área da seção transversal** (m²) pela **velocidade** da água (m/h). Uma tubulação cilíndrica de raio r enche um reservatório em **4 horas**. A companhia vai **dobrar o raio**, mantendo a velocidade.\n\nA pergunta: em quanto tempo o reservatório passa a encher?",
        "A seção é um círculo: área = πr². Com raio 2r, a área passa a π(2r)² = **4πr²**, ou seja, **4 vezes maior**. Com a mesma velocidade, a vazão também fica **4 vezes maior**, e o tempo para encher o mesmo reservatório fica **4 vezes menor**: 4 ÷ 4 = **1 hora**. Resposta **A**.",
        {"B": "2 horas supõe que dobrar o raio dobra a vazão, mas a área depende do quadrado do raio.",
         "C": "4 horas supõe que nada muda, mas a vazão aumenta.",
         "D": "8 horas inverte o raciocínio: mais vazão diminui o tempo, não aumenta.",
         "E": "16 horas multiplica o tempo por 4, quando deveria dividir."},
        "Qual é a área de um círculo? O que acontece com ela quando o raio dobra?",
        recs("162"),
        [cl(MAT, GEO, VOL, "Área do círculo e efeito de dobrar o raio"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Tempo inversamente proporcional à vazão")],
        prof("162",
             "relacionar a variação do raio à variação da área, da vazão e do tempo.",
             "a fórmula da vazão é dada no enunciado.",
             "B atrai quem acha que dobrar o raio dobra a área; D e E, quem inverte a proporção."),
        "Encha uma garrafa com dois canudos de grossuras diferentes e compare o tempo para a turma verificar a relação.",
        "O dimensionamento de tubulações de água e esgoto segue esse cálculo, e as normas técnicas definem diâmetros mínimos.",
        recsp("162"),
        fontes("162")),
    "163": mc(
        "O número de bactérias X **dobra a cada quarto de hora** (15 minutos). Um aluno começou com **10⁵ bactérias** e observou por **uma hora**, confirmando a duplicação.\n\nA pergunta: quantas bactérias havia ao final de uma hora?",
        "Uma hora tem **4 quartos de hora**, então a população dobrou **4 vezes**:\n10⁵ → 2 · 10⁵ → 2² · 10⁵ → 2³ · 10⁵ → **2⁴ · 10⁵**. Resposta **E**.",
        {"A": "2⁻² · 10⁵ seria a população reduzida à quarta parte; a população aumentou.",
         "B": "2⁻¹ · 10⁵ seria a metade da população inicial; ela aumentou.",
         "C": "2² · 10⁵ corresponde a só duas duplicações (meia hora).",
         "D": "2³ · 10⁵ corresponde a três duplicações; em uma hora são quatro."},
        "Quantos quartos de hora há em uma hora? Cada um multiplica a população por quanto?",
        recs("163"),
        [cl(MAT, ALG, FUNC, "Crescimento exponencial: duplicação a cada período"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Potências de 2 e de 10")],
        prof("163",
             "aplicar o crescimento exponencial com duplicação em intervalos fixos.",
             "basta contar as duplicações em uma hora.",
             "D atrai quem conta três intervalos em vez de quatro."),
        "Peça que a turma faça uma tabela com o número de bactérias a cada 15 minutos durante duas horas e observe o crescimento.",
        "O crescimento exponencial de bactérias explica por que alimentos fora da geladeira estragam rapidamente.",
        recsp("163"),
        fontes("163")),
    "164": mc(
        "Salários de uma empresa: **R$ 622,00** — 24 funcionários; **R$ 1 244,00** — 1 funcionário; **R$ 3 110,00** — 20 funcionários; **R$ 6 220,00** — 3 funcionários.\n\nA pergunta: qual é a mediana dos salários?",
        "1) Total de funcionários: 24 + 1 + 20 + 3 = **48** (número par).\n2) A mediana é a média dos dois valores centrais, o **24º e o 25º** em ordem crescente.\n3) Do 1º ao 24º, o salário é R$ 622,00; o 25º é R$ 1 244,00.\n4) Mediana: (622 + 1 244) ÷ 2 = **R$ 933,00**. Resposta **B**.",
        {"A": "R$ 622,00 é o 24º valor, só um dos dois centrais.",
         "C": "R$ 1 244,00 é o 25º valor, só um dos dois centrais.",
         "D": "R$ 2 021,50 é a média ponderada dos salários, e não a mediana.",
         "E": "R$ 2 799,00 é a média simples dos quatro valores de salário, sem considerar quantos recebem cada um."},
        "Quantos funcionários há ao todo? Quais posições ficam no meio da lista em ordem crescente?",
        recs("164"),
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Mediana em tabela de frequências com número par de dados")],
        prof("164",
             "calcular a mediana de dados agrupados em tabela de frequências.",
             "os salários já estão em ordem crescente.",
             "com 48 dados, a mediana é a média de dois valores diferentes, e D e E atraem quem confunde mediana com média."),
        "Peça que a turma calcule também a média e discuta por que, nessa empresa, média e mediana ficam tão diferentes.",
        "Pesquisas de renda do IBGE divulgam a mediana além da média, porque ela é menos afetada pelos salários muito altos.",
        recsp("164"),
        fontes("164")),
    "165": mc(
        "Um ciclista pedala **60 km** no primeiro dia e, a cada dia, a distância do dia anterior **mais r km**. No último dia, pedala **180 km**, e o total do treino é **1 560 km**.\n\nA pergunta: quanto vale r?",
        "As distâncias formam uma **progressão aritmética** de razão r.\n1) Soma: Sₙ = n(a₁ + aₙ)/2 → 1 560 = n(60 + 180)/2 → **n = 13 dias**.\n2) Termo geral: aₙ = a₁ + (n − 1)r → 180 = 60 + 12r → **r = 10 km**. Resposta **C**.",
        {"A": SEMORIGEM,
         "B": SEMORIGEM,
         "D": "13 é o número de dias de treino (n), não a razão r.",
         "E": SEMORIGEM},
        "Use a soma da PA para achar o número de dias. Depois use o termo geral para achar r.",
        recs("165"),
        [cl(MAT, NUM, "sequências e progressões", "Progressão aritmética: soma e termo geral")],
        prof("165",
             "usar a soma e o termo geral da progressão aritmética para encontrar a razão.",
             "os números se dividem exatamente (n = 13, r = 10).",
             "são duas fórmulas em sequência, e D atrai quem para no número de dias."),
        "Peça que a turma escreva a lista dos 13 dias de treino e confira que a soma dá 1 560 km.",
        "Planilhas de treino de corrida e ciclismo costumam aumentar a distância de forma gradual, como numa progressão aritmética.",
        recsp("165"),
        fontes("165")),
}

salvar(PROVA, F)

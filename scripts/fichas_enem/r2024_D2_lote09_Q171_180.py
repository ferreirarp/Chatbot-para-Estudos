#!/usr/bin/env python3
"""ENEM 2024, reaplicação (PPL), 2º dia (caderno 7, azul): fichas das questões 171 a 180."""
import base
from base import cl, mc, novo, rec, recp, salvar

base.DATA = "2026-12-07"
PROVA = "2024_reaplicacao_D2_CD7"
MAT = "Matemática"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024-ppl-dia-2/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-2-questao-{n}"
WP = "https://pt.wikipedia.org/wiki/"

for n in (171, 172, 174, 175, 177, 178, 179, 180):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("ass173", "Resolução comentada da questão 173 (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=18337", "comentario")
novo("ass176", "Resolução comentada da questão 176 (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=18334", "comentario")
for n in (174, 178):
    novo(f"mem{n}", f"Questão {n} resolvida passo a passo (Memorize Vestibular)", MEM.format(n=n), "comentario")
novo("cilindro", "Cilindro", WP + "Cilindro", "wikipedia")
novo("piramide", "Pirâmide", WP + "Pir%C3%A2mides", "wikipedia")
novo("semelhanca", "Semelhança (geometria)", WP + "Semelhan%C3%A7a_(geometria)", "wikipedia")
novo("proxemica", "Comunicação proxêmica", WP + "Comunica%C3%A7%C3%A3o_prox%C3%AAmica", "wikipedia")
novo("guernica", "Guernica (quadro)", WP + "Guernica_(quadro)", "wikipedia")
novo("pa", "Progressão aritmética", WP + "Progress%C3%A3o_aritm%C3%A9tica", "wikipedia")
novo("porcentagem", "Porcentagem", WP + "Porcento", "wikipedia")

F = {
    "171": mc(
        "As embalagens atuais são **cilindros** com **16 cm de diâmetro** e **20 cm de altura**. As novas serão **prismas de base quadrada** com lado de **16 cm**, e devem ter capacidade **pelo menos 400 mL maior**. Use π = 3.\n\nA pergunta: qual a altura aproximada das novas embalagens?",
        "**1. Volume atual:** raio = 8 cm → V = π·r²·h = 3 × 64 × 20 = **3.840 cm³** (= 3.840 mL).\n\n**2. Volume mínimo novo:** 3.840 + 400 = **4.240 cm³**.\n\n**3. Altura do prisma:** área da base = 16 × 16 = 256 cm² → h = 4.240 ÷ 256 ≈ **16,6 cm**. Como a capacidade deve ser **pelo menos** 4.240 mL, arredonda-se para cima: **≈ 17 cm**. Resposta **C**.",
        {"A": "11 cm daria um volume de 256 × 11 = 2.816 cm³, **menor** que o atual. Não encontramos uma conta natural que leve a esse valor.",
         "B": "15 cm é a altura que dá o **mesmo** volume atual (3.840 ÷ 256). Faltou somar os 400 mL.",
         "D": "≈ 62 cm sai de usar **16 cm como raio** (em vez de diâmetro): 3 × 256 × 20 = 15.360; (15.360 + 400) ÷ 256 ≈ 61,6.",
         "E": "66 cm também é incompatível: daria cerca de 16,9 litros (256 × 66 cm³), quase quatro vezes o volume necessário. Não encontramos a origem desse valor."},
        "Cuidado com **diâmetro × raio** (raio = metade). E 1 mL = 1 cm³.",
        [rec("cilindro", "correta"), rec("ass171", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume do cilindro e do prisma de base quadrada"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Equivalência mL = cm³")],
        "**Objetivo:** comparar volumes de cilindro e prisma e calcular uma altura.\n\n**O que facilita:** π = 3 simplifica a conta.\n\n**O que dificulta:** usar o raio (não o diâmetro), converter mL em cm³ e arredondar para cima por causa do \"pelo menos\".\n\n**Dados do INEP:** habilidade H14; dificuldade classificada como difícil.",
        "Com uma lata cilíndrica e uma caixa de leite, os alunos medem as dimensões, calculam os volumes e conferem enchendo com água e um copo medidor.",
        "Embalagens em forma de prisma aproveitam melhor o espaço em caixas e prateleiras do que as cilíndricas, o que reduz custos de transporte.",
        recp("cilindro"),
        (ASS.format(n=171),)),
    "172": mc(
        "Uma fábrica precisa de latas cilíndricas com **no mínimo o triplo** do volume atual e com o **menor custo** (o preço é proporcional ao volume). Opções:\n- I: raio × 6, altura igual\n- II: área da base × 3 e altura × 3\n- III: raio × 3, altura igual\n- IV: raio igual, altura × 3\n- V: raio × 3 e altura × 3\n\nA pergunta: qual opção atende às exigências?",
        "Volume do cilindro: **V = π·r²·h**. Veja o fator de cada opção:\n- I: 6² = **36 ×**\n- II: 3 × 3 = **9 ×**\n- III: 3² = **9 ×**\n- **IV: 3 ×**\n- V: 3² × 3 = **27 ×**\n\nTodas têm pelo menos o triplo, mas o menor custo é o do menor volume que atende: **exatamente 3 vezes**, na opção **IV**. Resposta **D**.",
        {"A": "Multiplicar o raio por 6 multiplica o volume por **36**: atende, mas custa 12 vezes mais que o necessário.",
         "B": "Triplicar a área da base e a altura multiplica o volume por **9**: mais caro que o necessário.",
         "C": "Triplicar o raio multiplica o volume por **9** (o raio entra ao quadrado), não por 3. É a armadilha mais comum.",
         "E": "Triplicar raio e altura multiplica o volume por **27**."},
        "No volume do cilindro, o **raio entra ao quadrado** e a altura entra uma vez. Para triplicar o volume do jeito mais simples, triplique só a altura.",
        [rec("cilindro", "correta"), rec("semelhanca", "C"), rec("ass172", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Efeito de mudanças no raio e na altura sobre o volume do cilindro"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Volume proporcional ao quadrado do raio")],
        "**Objetivo:** analisar como o volume do cilindro depende do raio e da altura.\n\n**O que facilita:** não é preciso calcular volumes, só fatores.\n\n**O que dificulta:** achar que triplicar o raio triplica o volume (C).\n\n**Dados do INEP:** habilidade H9; dificuldade classificada como difícil.",
        "Use copos cilíndricos de tamanhos diferentes e água para mostrar que dobrar o diâmetro quadruplica o volume. Depois, generalize para fatores 3 e 6.",
        "Embalagens \"família\" muitas vezes mudam só a altura do recipiente; mudar o diâmetro altera também máquinas, tampas e caixas de transporte.",
        recp("cilindro", "semelhanca"),
        (ASS.format(n=172),)),
    "173": mc(
        "Numa viagem de **560 km**, uma pessoa sai com **50 L** no tanque e para num posto a **80 km do destino**. Até ali, o carro fez **12 km/L**. No trecho final, ela vai dirigir para fazer **16 km/L** e quer chegar com **pelo menos 25 L** no tanque.\n\nA pergunta: quantos litros, no mínimo, deve abastecer no posto?",
        "**1. Trecho até o posto:** 560 − 80 = 480 km. Consumo: 480 ÷ 12 = **40 L**. Sobram 50 − 40 = **10 L**.\n\n**2. Trecho final:** 80 ÷ 16 = **5 L**.\n\n**3. Quanto precisa ter no posto:** 5 (para andar) + 25 (para sobrar) = **30 L**.\n\n**4. Abastecer:** 30 − 10 = **20 L**. Resposta **D**.",
        {"A": "5 L é só o combustível do **trecho final**. Esquece os 25 L que devem sobrar.",
         "B": "10 L é o que **já sobrou** no tanque ao chegar ao posto, não o que falta abastecer.",
         "C": "15 L sai de 25 − 10: garante os 25 L mas esquece de gastar os 5 L no trecho final.",
         "E": "55 L é muito mais que o necessário: com 10 L no tanque, o carro chegaria com 60 L. Não encontramos uma conta natural que leve a esse valor."},
        "Monte o \"balanço\" do tanque: **tem** (sobra) + **abastece** − **gasta** ≥ **meta**.",
        [rec("ass173", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Consumo de combustível com rendimentos diferentes"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação para abastecimento mínimo")],
        "**Objetivo:** resolver um problema de proporção em etapas, com uma condição mínima.\n\n**O que facilita:** as divisões são exatas.\n\n**O que dificulta:** organizar as etapas (combustível restante, consumo final e reserva).\n\n**Dados do INEP:** habilidade H5; dificuldade mediana.",
        "Peça que os alunos planejem uma viagem real (de sua cidade a outra) usando o consumo de um carro popular, decidindo onde abastecer e quanto.",
        "Dirigir em velocidade moderada e constante reduz o consumo de combustível; o Inmetro divulga o consumo dos carros no Programa Brasileiro de Etiquetagem Veicular.",
        recp("ass173"),
        ("https://plataformaassaad.com.br/?p=18337",)),
    "174": mc(
        "Um gráfico de radar mostra a **distância média preferida** (em cm) entre pessoas **estranhas** (linha vermelha), **conhecidas** (laranja) e **amigas** (azul), em vários países. Quanto mais perto do centro, menor a distância.\n\nA pergunta: quais países têm as **menores** distâncias para estranhos, conhecidos e amigos, respectivamente?",
        "Para cada linha, procure o ponto **mais próximo do centro**:\n- **estranhos** (vermelho): **Argentina**;\n- **conhecidos** (laranja): **Argentina**;\n- **amigos** (azul): **Noruega**.\n\nResposta **B**.",
        {"A": "China e Índia ficam entre as **maiores** distâncias (pontos mais afastados do centro), não as menores.",
         "C": "Troca a ordem: a Noruega é a menor para **amigos**, não para estranhos.",
         "D": "A Nigéria tem pontos afastados do centro nas linhas de estranhos e conhecidos.",
         "E": "Escolhe os pontos **mais externos**, que são as maiores distâncias."},
        "Em gráfico de radar, o valor cresce **do centro para fora**. Menor valor = ponto **mais perto do centro**.",
        [rec("proxemica", "correta"), rec("ass174", "analise", "Plataforma Assaad"), rec("mem174", "A", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de radar")],
        "**Objetivo:** ler valores mínimos num gráfico de radar com três séries.\n\n**O que facilita:** as séries têm cores distintas.\n\n**O que dificulta:** o formato pouco comum do gráfico; quem não percebe que o valor cresce para fora escolhe os pontos externos.\n\n**Dados do INEP:** habilidade H26; dificuldade fácil.",
        "Faça a turma medir, com fita métrica, a distância em que se sente confortável conversando com um colega e com alguém desconhecido (pode ser simulado). Monte um gráfico de radar com os resultados.",
        "O estudo citado comparou cerca de 40 países e mostrou que a distância preferida varia com a cultura, a idade e o gênero. Essa área de estudo se chama proxêmica.",
        recp("proxemica"),
        (ASS.format(n=174), MEM.format(n=174))),
    "175": mc(
        "Uma imobiliária tem **R$ 1.000.000** para comprar apartamentos e revendê-los em 12 meses com o **maior lucro**:\n- 2 quartos (com varanda): R$ 220.000; valorização de **5%**;\n- 3 quartos sem varanda: R$ 300.000; com varanda: 15% a mais (R$ 345.000); valorização de **4%**.\n\nA pergunta: qual compra dá o maior lucro?",
        "Calcule custo e lucro de cada opção (lucro = valorização):\n- A) 4 de 2q: custo 880.000; lucro 4 × 11.000 = **44.000**\n- B) 3 de 3q sem varanda: custo 900.000; lucro 3 × 12.000 = 36.000\n- C) 3 de 3q com varanda: custo **1.035.000** (passa do orçamento)\n- **D) 3 de 2q + 1 de 3q sem varanda:** custo 960.000; lucro 33.000 + 12.000 = **45.000**\n- E) 1 + 1 + 1: custo 865.000; lucro 11.000 + 12.000 + 13.800 = 36.800\n\nO maior lucro dentro do orçamento é o da opção **D**. Resposta **D**.",
        {"A": "Quatro de 2 quartos rendem R$ 44.000: bom, mas R$ 1.000 abaixo da opção D, que usa melhor o dinheiro.",
         "B": "Três de 3 quartos sem varanda rendem só R$ 36.000, porque a valorização de 4% é menor que a de 5%.",
         "C": "Três de 3 quartos com varanda custam R$ 1.035.000, **acima** do valor disponível.",
         "E": "A combinação rende R$ 36.800, bem abaixo de D."},
        "Em decisões de investimento, confira **duas coisas** em cada opção: se cabe no orçamento e quanto rende. Faça uma tabela.",
        [rec("porcentagem", "dica"), rec("ass175", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Lucro por valorização percentual"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Restrição de orçamento")],
        "**Objetivo:** comparar combinações de compra sob restrição de orçamento.\n\n**O que facilita:** as alternativas já listam as combinações.\n\n**O que dificulta:** são vários cálculos de porcentagem e é preciso verificar o orçamento (C o ultrapassa). Uma das questões com nota de dificuldade mais alta da prova.\n\n**Dados do INEP:** habilidade H17; dificuldade classificada como difícil.",
        "Proponha que os alunos procurem outras combinações possíveis (por exemplo, 2 de 2q + 1 de 3q com varanda) e verifiquem se alguma supera a opção D.",
        "Previsões de valorização imobiliária são incertas; investidores comparam o retorno esperado com o de aplicações financeiras e com os custos de compra e venda (impostos e taxas).",
        recp("porcentagem"),
        (ASS.format(n=175),)),
    "176": mc(
        "Uma tabela mostra a equivalência entre a idade de um gato na fase **geriátrica** e a idade humana: 15 → 76, 16 → 80, 17 → 84, … , 25 → 116. O gato mais velho do mundo morreu aos **38 anos**. Considere que o padrão continua.\n\nA pergunta: a que idade humana corresponde?",
        "Na tabela, cada ano de gato soma **4 anos humanos** (76, 80, 84…): é uma **progressão aritmética** de razão 4.\n\nDe 15 para 38 anos são 38 − 15 = **23 anos** de gato. Então: 76 + 23 × 4 = 76 + 92 = **168 anos humanos**. Resposta **D**.\n\n(Partindo de 25 → 116: 116 + 13 × 4 = 168.)",
        {"A": "129 fica muito abaixo: só 3 anos humanos por ano de gato além dos 25. Não encontramos a origem desse valor.",
         "B": "133 = 38 × 3,5: multiplica a idade do gato por uma constante, mas a tabela não segue essa regra (15 × 3,5 = 52,5, não 76).",
         "C": "158 fica 10 anos abaixo do correto; não identificamos uma conta natural com os dados que leve a ele.",
         "E": "176 = 168 + 8: corresponde a contar **dois anos de gato a mais** na sequência (por exemplo, 116 + 15 × 4)."},
        "Identifique o **padrão** da tabela (aqui, +4 por linha) e conte quantos passos faltam. Fórmula da PA: aₙ = a₁ + (n − 1)·r.",
        [rec("pa", "correta"), rec("ass176", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Extrapolação de PA a partir de tabela")],
        "**Objetivo:** reconhecer uma PA numa tabela e extrapolar.\n\n**O que facilita:** o padrão +4 é evidente.\n\n**O que dificulta:** contar os anos corretamente (de 15 a 38 são 23 passos). Foi a questão de menor nota de dificuldade da prova.\n\n**Dados do INEP:** habilidade H24; dificuldade na faixa \"para não zerar\".",
        "Discuta a ideia de que \"1 ano de cachorro = 7 anos humanos\" e mostre que as tabelas veterinárias não são lineares desde o início (o primeiro ano vale muito mais que os seguintes).",
        "Gatos domésticos vivem em média de 12 a 18 anos; o recorde citado (38 anos) é excepcional. Cuidados veterinários e alimentação adequada aumentaram a longevidade dos animais de estimação.",
        recp("pa"),
        ("https://plataformaassaad.com.br/?p=18334",)),
    "177": mc(
        "Numa planta baixa, um quarto retangular de **24 m²** é representado por um retângulo de **0,10 m × 0,15 m**.\n\nA pergunta: qual é a escala da planta?",
        "**1. Área no desenho:** 0,10 × 0,15 = **0,015 m²**.\n\n**2. Razão das áreas:** 24 ÷ 0,015 = **1.600**.\n\n**3. Escala (razão de comprimentos):** a razão das áreas é o **quadrado** da escala. √1.600 = **40**. Escala **1 : 40**. Resposta **B**.\n\n(Conferência: 0,10 m × 40 = 4 m e 0,15 m × 40 = 6 m; 4 × 6 = 24 m².)",
        {"A": "1 : 24 usa o valor da **área** real como se fosse a escala.",
         "C": "1 : 60 daria um quarto de 6 m × 9 m = 54 m², não 24 m².",
         "D": "1 : 1.600 é a razão entre as **áreas**. A escala compara **comprimentos**: é a raiz quadrada (40).",
         "E": "1 : 16.000 é dez vezes a razão das áreas; seria um erro de unidade somado ao uso da área. Com essa escala, o quarto teria 1.600 m × 2.400 m."},
        "Escala é razão entre **comprimentos**. Se você comparou áreas, tire a **raiz quadrada**.",
        [rec("semelhanca", "correta"), rec("ass177", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala a partir da razão de áreas"),
         cl(MAT, "Conhecimentos geométricos", "congruência e semelhança de triângulos", "Razão de áreas = quadrado da razão de semelhança")],
        "**Objetivo:** determinar uma escala a partir de áreas.\n\n**O que facilita:** os números são simples.\n\n**O que dificulta:** lembrar que a razão das áreas é o quadrado da escala; quem não tira a raiz marca D. Uma das questões com nota de dificuldade mais alta da prova.\n\n**Dados do INEP:** habilidade H11; dificuldade classificada como difícil.",
        "Peça que os alunos façam a planta da sala de aula em escala 1 : 50 e comparem as áreas no papel e reais. Mostre que a razão das áreas é 2.500, e não 50.",
        "Plantas de imóveis à venda costumam vir em escala; conferir as medidas ajuda o comprador a verificar a área anunciada.",
        recp("semelhanca"),
        (ASS.format(n=177),)),
    "178": mc(
        "O dono de um shitzu e de um poodle quer dar banho nos dois **no mesmo petshop**, pelo menor preço total. A tabela traz os preços e promoções:\n- I: shitzu 29, poodle 18; promoção: banho de poodle por R$ 15\n- II: 23 e 20; 10% de desconto no poodle\n- III: 25 e 20; R$ 5 de desconto no total para dois cães\n- IV: 22 e 28; 10% de desconto no total para dois cães\n- V: 30 e 24; 20% de desconto no shitzu\n\nA pergunta: qual petshop é o mais barato para os dois?",
        "Calcule o total com a promoção:\n- I: 29 + 15 = R$ 44\n- II: 23 + 18 = R$ 41\n- **III: 25 + 20 − 5 = R$ 40**\n- IV: (22 + 28) × 0,9 = R$ 45\n- V: 24 + 24 = R$ 48\n\nO mais barato é o **III**. Resposta **C**.",
        {"A": "O I tem a promoção mais chamativa para o poodle, mas o shitzu é caro: total R$ 44.",
         "B": "O II fica perto (R$ 41), mas R$ 1 acima do III.",
         "D": "O IV tem o shitzu mais barato, mas o poodle caro: mesmo com 10%, total R$ 45.",
         "E": "O V dá 20% no shitzu (R$ 24), mas o total fica em R$ 48, o mais caro."},
        "Aplique cada promoção **exatamente** como escrita (sobre um cão ou sobre o total) e compare os **totais**.",
        [rec("porcentagem", "correta"), rec("ass178", "analise", "Plataforma Assaad"), rec("mem178", "B", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Comparação de promoções com descontos fixos e percentuais")],
        "**Objetivo:** aplicar descontos percentuais e fixos e comparar totais.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** aplicar cada desconto sobre a base certa (um cão ou o total).\n\n**Dados do INEP:** habilidade H26; dificuldade fácil.",
        "Peça que os alunos criem promoções diferentes para a mesma tabela e desafiem os colegas a descobrir qual é a melhor. Discuta quando um desconto fixo vale mais que um percentual.",
        "Comparar o preço final de promoções é uma habilidade de educação financeira; propagandas costumam destacar o desconto, não o preço total.",
        recp("porcentagem"),
        (ASS.format(n=178), MEM.format(n=178))),
    "179": mc(
        "Um tanque tem forma de **pirâmide de base quadrada** com o vértice para baixo, **2 m de altura** e capacidade de **240 L**. Ele começa vazio e recebe líquido com vazão constante de **0,015 m³/s**.\n\nA pergunta: qual expressão dá a altura h (em m) do líquido em função do tempo t (em s)?",
        "**1. Capacidade em m³:** 240 L = **0,24 m³**.\n\n**2. Volume do líquido com altura h:** o líquido forma uma pirâmide **semelhante** ao tanque, com razão h/2. Volumes de sólidos semelhantes variam com o **cubo** da razão:\nV(h) = 0,24 · (h/2)³ = 0,03·h³.\n\n**3. Volume despejado:** V = 0,015·t.\n\n**4. Igualando:** 0,03·h³ = 0,015·t → h³ = t/2 → **h = ∛(t/2)**. Resposta **A**.\n\n(Conferência: o tanque enche em 0,24 ÷ 0,015 = 16 s; ∛(16/2) = ∛8 = 2 m. ✔)",
        {"B": "∛t/2 equivale a h³ = t/8: daria o tanque cheio só em t = 64 s, o que contradiz 0,24 ÷ 0,015 = 16 s.",
         "C": "(1/10)·∛(t/2) aparece se a vazão for tomada como 0,015 **litro** por segundo (1.000 vezes menor): h³ = t/2.000. A vazão do texto está em m³/s.",
         "D": "(1/10)·∛(t/8) combina o erro de unidade de C com o fator errado de B. Daria h muito pequeno: em 16 s (tanque cheio), só cerca de 0,13 m.",
         "E": "(3/10)·∛(t/2) daria, em t = 16 s (tanque cheio), h = 0,6 m, e não os 2 m da altura do tanque."},
        "Em recipientes que são **sólidos semelhantes** (cone, pirâmide com vértice para baixo), o volume varia com o **cubo** da altura: V(h) = V_total · (h/H)³.",
        [rec("piramide", "correta"), rec("semelhanca", "dica"), rec("ass179", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume de pirâmide semelhante: V ∝ h³"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Altura em função do tempo com vazão constante (raiz cúbica)")],
        "**Objetivo:** modelar o enchimento de um recipiente piramidal por semelhança de sólidos.\n\n**O que facilita:** os números dão uma expressão simples (h³ = t/2).\n\n**O que dificulta:** usar a semelhança (razão ao cubo), converter litros em m³ e manipular raiz cúbica. Uma das questões com nota de dificuldade mais alta da prova.\n\n**Dados do INEP:** habilidade H19; dificuldade muito difícil (dificílima).",
        "Mostre a verificação pelo \"tanque cheio\" (t = 16 s deve dar h = 2 m) como estratégia para eliminar alternativas em questões de fórmula. Depois, encha um cone de papel com areia e meça a altura para volumes iguais.",
        "Taças e copos cônicos parecem enganar: um copo cônico cheio até a metade da altura contém só 1/8 do volume total, efeito usado (e criticado) em algumas embalagens.",
        recp("piramide", "semelhanca"),
        (ASS.format(n=179),)),
    "180": mc(
        "Um pintor vai reproduzir o quadro **Guernica** (3,6 m de altura e 7,8 m de comprimento, segundo o enunciado) numa tela de **20 cm × 30 cm**, mantendo as proporções e ocupando a **maior área possível**.\n\nA pergunta: qual escala deve usar?",
        "Passe as medidas do quadro para centímetros: altura 360 cm; comprimento 780 cm.\n\n**1. Escala pela altura:** 360 ÷ 20 = 18 → 1 : 18.\n\n**2. Escala pelo comprimento:** 780 ÷ 30 = 26 → 1 : 26.\n\nA reprodução precisa **caber nas duas direções**, então vale a **maior redução**: **1 : 26**. Com ela, a cópia fica com 360/26 ≈ 13,8 cm × 30 cm, dentro da tela. Resposta **E**.",
        {"A": "1 : 12 sai de dividir 360 por **30** (altura do quadro pelo lado maior da tela). Com essa escala, a cópia teria 30 cm × 65 cm e não caberia.",
         "B": "1 : 18 ajusta só a **altura** (20 cm). O comprimento ficaria 780/18 ≈ 43 cm, maior que os 30 cm da tela.",
         "C": "1 : 21 deixaria o comprimento com 780/21 ≈ 37 cm: não cabe na tela.",
         "D": "1 : 23 deixaria o comprimento com 780/23 ≈ 34 cm: também não cabe."},
        "Para fazer uma figura caber num espaço mantendo a proporção, calcule a escala de **cada dimensão** e escolha a de **maior redução**.",
        [rec("guernica", "dica"), rec("ass180", "analise", "Plataforma Assaad"), rec("semelhanca", "correta")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala de reprodução que cabe nas duas dimensões"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Redução proporcional de um retângulo")],
        "**Objetivo:** escolher a escala de redução que respeita duas dimensões ao mesmo tempo.\n\n**O que facilita:** as contas são divisões simples.\n\n**O que dificulta:** perceber que é preciso testar as duas dimensões e escolher a mais restritiva; quem ajusta só a altura marca B. Uma das questões com nota de dificuldade mais alta da prova.\n\n**Observação:** a Wikipédia registra o quadro com cerca de 3,49 m × 7,76 m; o enunciado arredonda para 3,6 m × 7,8 m, o que não altera o raciocínio.\n\n**Dados do INEP:** habilidade H11; dificuldade muito difícil (dificílima).",
        "Peça que os alunos reproduzam uma imagem retangular (por exemplo, a capa de um livro) numa folha de tamanho dado, escolhendo a escala. Ligue ao ajuste de fotos em tela de celular (\"ajustar\" × \"preencher\").",
        "Guernica, pintado por Picasso em 1937 em reação ao bombardeio da cidade basca, está no Museu Reina Sofía, em Madri, e é uma das obras mais reproduzidas do século XX.",
        recp("guernica", "semelhanca"),
        (ASS.format(n=180),)),
}

salvar(PROVA, F)

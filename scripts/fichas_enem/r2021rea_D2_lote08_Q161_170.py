#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 161 a 170."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D2_CD7"
MAT = "Matemática"

# páginas que apareceram nas buscas desta sessão
ASS = {n: f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-enem-2021-ppl/" for n in (161, 163, 166, 167, 168, 170)}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2021 PPL, caderno azul: resolução comentada (Plataforma Assaad)", u, "comentario")
XQ = {n: f"https://paginas.xequematenem.com.br/blog/questao-{n}-enem-ppl-2021" for n in (163, 167, 169)}
for n, u in XQ.items():
    novo(f"xq{n}", f"Questão {n} do ENEM PPL 2021: gabarito e resolução (Xequemat)", u, "comentario")

SEM = ("\n\n**Resolução publicada:** não encontrei resolução específica desta questão da reaplicação nas buscas; "
       "a resposta foi conferida por dois caminhos (descritos acima) e bate com o gabarito oficial.")


def fontes(n, *extra):
    return ((ASS[n],) if n in ASS else ()) + ((XQ[n],) if n in XQ else ()) + extra


F = {
    "161": mc(
        "Uma folha A0 mede **595 mm × 840 mm**. Um técnico cria uma nova folha somando **1 polegada** à largura e **16 polegadas** ao comprimento. Considere **1 polegada = 2,5 cm**.\n\nA pergunta: qual a razão largura : comprimento da nova folha?",
        "**1. Converta a polegada para mm:** 2,5 cm = **25 mm**.\n\n**2. Largura nova:** 595 + 25 = **620 mm**.\n\n**3. Comprimento novo:** 840 + 16 × 25 = 840 + 400 = **1.240 mm**.\n\n**Razão:** **620/1.240** (que vale 1/2). Resposta **B**.",
        {"A": "1/16 é a razão entre os **acréscimos** (1 e 16 polegadas), não entre as medidas da folha.",
         "C": "596/856: somou 1 e 16 diretamente em milímetros, sem converter as polegadas (conta conferida).",
         "D": "598/880: usou 1 polegada = 2,5 **mm** (595 + 2,5 ≈ 598; 840 + 40 = 880) (conferido).",
         "E": "845/4.840: usou 1 polegada = 250 mm (25 cm em vez de 2,5 cm): 595 + 250 e 840 + 4.000 (conferido)."},
        "Converta **2,5 cm = 25 mm** antes de somar. As medidas da folha estão em milímetros.",
        [rec("ass161", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de polegada para milímetro"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Razão entre largura e comprimento de uma folha")],
        "**Objetivo:** converter unidades e montar uma razão.\n\n**O que facilita:** contas inteiras depois da conversão.\n\n**O que dificulta:** a conversão cm → mm; cada distrator usa uma conversão errada diferente (todos conferidos em Python).\n\n**Dados do INEP:** H10 (identificar relações entre grandezas e unidades de medida); mediana (nota 740).",
        "Mostre uma régua com centímetros e polegadas e peça que a turma meça objetos nas duas unidades.",
        "Telas de TV e celular ainda são vendidas em polegadas no Brasil (medida da diagonal), uma herança do sistema inglês.",
        recp("ass161"),
        fontes(161)),
    "162": mc(
        "Um gráfico mostra a produção de uma indústria (em milhares de unidades): **janeiro 120**, **março 480**, **abril 960**. Fevereiro não foi medido. A curva de tendência sugere **crescimento exponencial**.\n\nA pergunta: qual foi a produção de fevereiro?",
        "Crescimento exponencial: cada mês é o anterior **multiplicado** por uma mesma razão q.\n\n- De março para abril: 960 ÷ 480 = **2**.\n- De janeiro a março são dois passos: 120 × q² = 480 → q² = 4 → **q = 2**.\n\nFevereiro = 120 × 2 = **240**. Resposta **C**.",
        {"A": "Zero ignora o crescimento: fevereiro está entre janeiro (120) e março (480).",
         "B": "120 repete o valor de janeiro, como se não houvesse crescimento em fevereiro.",
         "D": "300 = (120 + 480) ÷ 2: é a **média aritmética**, que valeria para crescimento linear, não exponencial (conta conferida).",
         "E": "400 não corresponde a crescimento exponencial nem linear; não reproduzi a origem."},
        "Exponencial = **multiplicar** pela mesma razão a cada mês. Veja quanto se multiplica de março para abril.",
        [],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Crescimento exponencial: termo intermediário"),
         cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão geométrica de razão 2")],
        "**Objetivo:** reconhecer crescimento exponencial e calcular um termo intermediário.\n\n**O que facilita:** razão 2, bem visível.\n\n**O que dificulta:** a tentação da média aritmética (D, conferida). Conferi por dois caminhos: pela razão março/abril e pela média geométrica √(120 × 480) = 240.\n\n**Dados do INEP:** H24; facílima (nota 536)." + SEM,
        "Compare duas sequências no quadro: 120, 300, 480 (soma 180) e 120, 240, 480 (multiplica por 2). Peça que a turma diga qual continua para 960.",
        "Na pandemia de covid-19, o termo \"crescimento exponencial\" ficou popular justamente por casos que dobravam em intervalos fixos.",
        [],
        fontes(162)),
    "163": mc(
        "Um pintor cobra **R$ 25,00 fixos** mais um valor proporcional à área. Quadro: 5 m² → 35; 10 m² → 45; 20 m² → 65; 40 m² → 105; 80 m² → 185.\n\nA pergunta: quanto ele cobra por **150 m²**?",
        "**1. Preço por m²:** desconte a taxa fixa: 35 − 25 = 10 por 5 m² → **R$ 2,00 por m²** (confere: 45 − 25 = 20 por 10 m²).\n\n**2. Fórmula:** P = 25 + 2·A.\n\n**3. Para 150 m²:** 25 + 2 × 150 = **R$ 325,00**. Resposta **B**.",
        {"A": "R$ 300 = 2 × 150: esqueceu a taxa fixa (conta conferida).",
         "C": "R$ 400 não sai de um erro que reproduzi exatamente (seria, por exemplo, 2 × 150 + 100).",
         "D": "R$ 1.050 = 150 × 7: dividiu 35 por 5 (R$ 7/m²) sem descontar a taxa fixa (conferido).",
         "E": "R$ 3.750 = 150 × 25: multiplicou a área pela taxa fixa (conferido)."},
        "Tire a **taxa fixa** antes de calcular o preço por m².",
        [rec("ass163", "correta", "Plataforma Assaad"), rec("xq163", "analise", "Xequemat")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim: taxa fixa mais valor por m²")],
        "**Objetivo:** modelar uma função afim a partir de uma tabela.\n\n**O que facilita:** a taxa fixa é dada no enunciado.\n\n**O que dificulta:** quem divide 35 por 5 sem tirar a taxa acha R$ 7/m² (D). A, D e E conferidos em Python; C sem origem reproduzida.\n\n**Dados do INEP:** H25 (resolver problema com dados apresentados em tabelas ou gráficos); fácil (nota 673).",
        "Peça que a turma faça o gráfico da tabela: os pontos ficam alinhados, e a reta corta o eixo vertical em 25 (a taxa fixa).",
        "Corridas de táxi e de aplicativo usam a mesma estrutura: bandeirada fixa mais valor por quilômetro.",
        recp("ass163", "xq163"),
        fontes(163)),
    "164": mc(
        "Uma população de microrganismos cresce segundo **K(t) = 81 · 3^(t/3) + 2**. O gráfico mostra que, no instante **t = m**, K vale **6.563**.\n\nA pergunta: quanto vale m?\n\n*(No PDF original o expoente aparece como t/3; no texto extraído do banco o expoente saiu deformado.)*",
        "**1. Substitua:** 81 · 3^(m/3) + 2 = 6.563 → 81 · 3^(m/3) = 6.561.\n\n**2. Escreva em potências de 3:** 81 = 3⁴ e 6.561 = 3⁸. Então 3⁴ · 3^(m/3) = 3⁸ → 3^(m/3) = 3⁴.\n\n**3. Iguale os expoentes:** m/3 = 4 → **m = 12**. Resposta **D**.",
        {"A": "4/3 sai de ler o expoente como 3t (3m = 4) em vez de t/3 (conta conferida).",
         "B": "7/5 não corresponde a um erro que reproduzi.",
         "C": "24/5 também não corresponde a um erro que reproduzi.",
         "E": "81 é o valor de 3^(m/3) (6.561 ÷ 81 = 81): parou antes de resolver a exponencial (conferido)."},
        "Isole a potência e escreva tudo como **potência de 3**: 81 = 3⁴ e 6.561 = 3⁸.",
        [],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Equação exponencial com base 3")],
        "**Objetivo:** resolver uma equação exponencial a partir de um ponto do gráfico.\n\n**O que facilita:** os números são potências exatas de 3.\n\n**O que dificulta:** reconhecer 6.561 = 3⁸ e não parar em 3^(m/3) = 81 (E). A e E conferidos em Python; B e C sem origem reproduzida. Conferi a correta substituindo: K(12) = 81 · 3⁴ + 2 = 6.563.\n\n**Dados do INEP:** H25; mediana (nota 782).\n\n**Problema nos dados:** no banco, o expoente aparece como \"(1/3)t\" após a decodificação, e o recorte da imagem da fórmula (Q164_f1) corta o expoente; a ficha usa t/3, coerente com o gabarito." + SEM,
        "Monte com a turma a tabela das potências de 3 até 3⁸. Ter essa tabela à mão resolve a questão em segundos.",
        "O crescimento de bactérias em laboratório é modelado por funções exponenciais; por isso alimentos fora da geladeira estragam tão rápido.",
        [],
        fontes(164)),
    "165": mc(
        "Um clube vai contratar o atacante com **maior média de gols** e o meio-campista com **maior média de assistências** em 2013–2015.\n\nAtacantes (gols): I 13, 13, 24; II 13, 16, 22; III 17, 11, 20.\nMeias (assistências): IV 11, 17, 20; V 7, 16, 23.\n\nA pergunta: quem foi escolhido?",
        "**Atacantes (soma ÷ 3):** I = 50/3 ≈ 16,7; **II = 51/3 = 17**; III = 48/3 = 16 → **II**.\n\n**Meias:** **IV = 48/3 = 16**; V = 46/3 ≈ 15,3 → **IV**.\n\nResposta **C**: II e IV.",
        {"A": "O atacante I tem o melhor ano (24 gols em 2015), mas média menor (16,7) que a do II.",
         "B": "I e V são os que tiveram os maiores números em 2015 (24 e 23); a escolha é pela média das três temporadas.",
         "D": "O meia V teve 23 em 2015, mas média 15,3, menor que a do IV.",
         "E": "O atacante III tem a maior marca de 2013 (17), mas a menor média (16)."},
        "Some as três temporadas de cada jogador e compare (dividir por 3 nem é necessário, pois todos têm 3 temporadas).",
        [],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Comparação de médias aritméticas de desempenho")],
        "**Objetivo:** calcular e comparar médias.\n\n**O que facilita:** como todos têm três temporadas, basta comparar as somas.\n\n**O que dificulta:** quase nada; I e V atraem quem olha só o último ano. Conferi por dois caminhos: pelas médias e pelas somas (51 > 50 > 48; 48 > 46).\n\n**Dados do INEP:** H29 (utilizar conhecimentos de estatística como recurso para a construção de argumentação); facílima (nota 551)." + SEM,
        "Discuta com a turma: a média é o melhor critério? Um jogador em ascensão (V) pode valer mais que um estável. Bom gancho para tendência × média.",
        "Clubes de futebol usam cada vez mais análise de dados (scout) para contratar, comparando médias por jogo e não só totais.",
        [],
        fontes(165)),
    "166": mc(
        "Cinco atletas percorreram no último treino: **42,8; 41,6; 41,8; 43,4; 43,4 km**. Um sexto atleta quer correr a **média** dessas distâncias.\n\nA pergunta: quanto ele deve correr?",
        "**Soma:** 42,8 + 41,6 + 41,8 + 43,4 + 43,4 = **213,0 km**.\n\n**Média:** 213,0 ÷ 5 = **42,6 km**. Resposta **C**.",
        {"A": "41,8 é um dos valores do quadro, não a média.",
         "B": "42,4 = (42,8 + 41,6 + 41,8 + 43,4) ÷ 4: contou o 43,4 só uma vez (conta conferida).",
         "D": "42,8 é a **mediana** (valor do meio após ordenar: 41,6; 41,8; **42,8**; 43,4; 43,4) (conferido).",
         "E": "43,4 é a **moda** (aparece duas vezes) (conferido)."},
        "Média = soma de **todos** os valores (inclusive os repetidos) ÷ quantidade.",
        [rec("ass166", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média aritmética de distâncias")],
        "**Objetivo:** calcular média aritmética com decimais.\n\n**O que facilita:** cinco valores.\n\n**O que dificulta:** confundir com mediana (D) ou moda (E), ou desconsiderar a repetição (B). Todos conferidos em Python.\n\n**Dados do INEP:** H29; facílima (nota 555).",
        "Peça que a turma calcule média, mediana e moda do mesmo quadro e veja que cada medida cai numa alternativa diferente.",
        "A distância oficial da maratona, 42,195 km, foi fixada nos Jogos de Londres de 1908.",
        recp("ass166"),
        fontes(166)),
    "167": mc(
        "Uma loja com **5 vendedores** quer vender no mínimo **605 computadores** na Black Friday. Nos últimos 5 anos, as vendas da equipe foram: 525, 480, 430, 440, 400. O gerente supõe que a média se mantém e que cada vendedor contribui igualmente.\n\nA pergunta: de quanto deve aumentar, no mínimo, a média de vendas **de cada vendedor**?",
        "**1. Média anual da equipe:** (525 + 480 + 430 + 440 + 400) ÷ 5 = 2.275 ÷ 5 = **455**.\n\n**2. Falta para a meta:** 605 − 455 = **150** computadores.\n\n**3. Por vendedor:** 150 ÷ 5 = **30**. Resposta **E**.",
        {"A": "150 é o aumento da **equipe toda**; faltou dividir pelos 5 vendedores (conta conferida).",
         "B": "121 = 605 ÷ 5 é a meta de **cada** vendedor, não o aumento (conferido).",
         "C": "91 = 455 ÷ 5 é a média atual de cada vendedor, não o aumento (conferido).",
         "D": "35 = (605 − 430) ÷ 5 usa o valor de 2018 no lugar da média; não reproduzi um raciocínio natural que leve a ele."},
        "Média da equipe → quanto falta para 605 → divida pelos **5** vendedores.",
        [rec("ass167", "correta", "Plataforma Assaad"), rec("xq167", "analise", "Xequemat")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média de vendas e meta por vendedor"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de linha")],
        "**Objetivo:** usar a média para planejar uma meta e dividi-la.\n\n**O que facilita:** valores redondos.\n\n**O que dificulta:** cada etapa intermediária é uma alternativa (150, 121, 91; todas conferidas em Python). D (35) não tem origem natural reproduzida.\n\n**Dados do INEP:** H30 (avaliar propostas de intervenção na realidade utilizando conhecimentos de estatística); difícil (nota 816).",
        "Mostre que dá para chegar ao mesmo resultado por outro caminho: meta por vendedor (121) menos média por vendedor (91) = 30.",
        "A Black Friday no Brasil movimenta bilhões de reais e virou um \"mês de ofertas\" em muitas lojas, como diz o texto.",
        recp("ass167", "xq167"),
        fontes(167)),
    "168": mc(
        "Um pack com 12 latas custa **R$ 21,60**. Comprando **dois packs**, o segundo tem **40% de desconto**. O preço unitário é o total gasto dividido pelo número de latas. Cinco lojas informaram, para dois packs: I 1,08; II 1,40; III 1,44; IV 1,76; V 1,78.\n\nA pergunta: qual loja informou o valor correto?",
        "**1. Segundo pack:** 21,60 × 0,60 = **R$ 12,96**.\n\n**2. Total:** 21,60 + 12,96 = **R$ 34,56**.\n\n**3. Por lata:** 34,56 ÷ 24 = **R$ 1,44**. Resposta **C** (loja III).",
        {"A": "1,08 = 12,96 ÷ 12: preço da lata só no pack com desconto (conta conferida).",
         "B": "1,40 = 1,80 − 0,40: tirou R$ 0,40 do preço unitário de R$ 1,80, confundindo 40% com 40 centavos (conferido).",
         "D": "1,76 não corresponde a um erro que reproduzi.",
         "E": "1,78 ≈ (43,20 − 0,40) ÷ 24: descontou R$ 0,40 do total em vez de 40% do segundo pack (conferido: 1,783)."},
        "O desconto é só no **segundo** pack. Some os dois packs e divida por **24** latas.",
        [rec("ass168", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Desconto de 40% no segundo pack e preço médio por lata")],
        "**Objetivo:** aplicar desconto percentual e calcular preço médio.\n\n**O que facilita:** números que dão contas exatas.\n\n**O que dificulta:** aplicar o desconto só a um dos packs. A, B e E conferidos em Python; D sem origem reproduzida.\n\n**Dados do INEP:** H4 (avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas); mediana (nota 750).",
        "Mostre que \"40% no segundo\" equivale a 20% de desconto no total de dois packs (1,80 × 0,8 = 1,44). Discuta por que esse tipo de promoção é tão usado.",
        "Promoções \"leve 2, pague menos no segundo\" são reguladas pelo Código de Defesa do Consumidor, que exige preço claro e por unidade.",
        recp("ass168"),
        fontes(168)),
    "169": mc(
        "Um fabricante tem cinco tipos de enfeites. Quadro (por unidade, em R$: matéria-prima, mão de obra, venda; e quantidade vendida):\n\n| Tipo | Matéria-prima | Mão de obra | Venda | Quantidade |\n|---|---|---|---|---|\n| I | 1,30 | 1,50 | 5,00 | 5.000 |\n| II | 1,00 | 2,00 | 5,50 | 4.800 |\n| III | 1,10 | 1,40 | 5,00 | 4.750 |\n| IV | 1,50 | 2,00 | 7,00 | 4.600 |\n| V | 1,20 | 2,50 | 7,50 | 4.200 |\n\nA pergunta: qual tipo gera o **maior lucro líquido**?",
        "Lucro = (venda − matéria-prima − mão de obra) × quantidade:\n\n- I: 2,20 × 5.000 = **11.000**\n- II: 2,50 × 4.800 = **12.000**\n- III: 2,50 × 4.750 = **11.875**\n- **IV: 3,50 × 4.600 = 16.100**\n- V: 3,80 × 4.200 = **15.960**\n\nResposta **D**.",
        {"A": "O tipo I vende mais unidades (5.000), mas tem o menor lucro por unidade: R$ 11.000.",
         "B": "R$ 12.000, bem abaixo do IV.",
         "C": "R$ 11.875.",
         "E": "O tipo V tem o **maior lucro por unidade** (R$ 3,80), mas vende menos: R$ 15.960, R$ 140 a menos que o IV (conta conferida)."},
        "Lucro total = lucro **por unidade** × **quantidade**. Não pare no lucro unitário.",
        [rec("xq169", "correta", "Xequemat")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Lucro total a partir de custo, preço e quantidade")],
        "**Objetivo:** calcular lucro com dados de uma tabela.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** IV e V ficam muito próximos (16.100 × 15.960), e V tem maior lucro unitário. Valores conferidos em Python.\n\n**Dados do INEP:** H4; fácil (nota 670).",
        "Peça que a turma calcule o lucro unitário e o total de cada tipo e discuta por que o mais lucrativo por unidade não é o mais lucrativo no total.",
        "A produção de enfeites natalinos no Brasil tem forte sazonalidade; pequenos fabricantes precisam calcular margem e volume para decidir o que produzir.",
        recp("xq169"),
        fontes(169)),
    "170": mc(
        "Uma família consumiu **400 kWh** num mês e quer reduzir **40%**. Já fez: troca da geladeira (90 → 54 kWh), banhos mais curtos (−30 kWh), menos tempo de ferro (−14 kWh) e menos lâmpadas acesas (−10 kWh).\n\nA pergunta: quanto o consumo ainda precisa diminuir para atingir a meta?",
        "**1. Meta de redução:** 40% de 400 = **160 kWh**.\n\n**2. Já reduzido:** geladeira 90 − 54 = 36; mais 30 + 14 + 10 → 36 + 30 + 14 + 10 = **90 kWh**.\n\n**3. Falta:** 160 − 90 = **70 kWh**. Resposta **E**.",
        {"A": "250 kWh não corresponde a um erro que reproduzi.",
         "B": "150 = 400 − 90 − 160: subtraiu do consumo atual a economia já feita e a meta, misturando consumo com redução (conta conferida).",
         "C": "126 kWh não corresponde a um erro que reproduzi.",
         "D": "90 kWh é o que **já foi** reduzido, não o que falta (conferido)."},
        "Compare **reduções com reduções**: meta (40% de 400) menos o que já economizou.",
        [rec("ass170", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Meta de redução de 40% no consumo de energia")],
        "**Objetivo:** aplicar porcentagem e somar economias.\n\n**O que facilita:** contas pequenas.\n\n**O que dificulta:** lembrar que a geladeira economiza a **diferença** (36), não 90 nem 54. B e D conferidos em Python; A e C sem origem reproduzida.\n\n**Dados do INEP:** H5 (avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos); fácil (nota 686).",
        "Peça que a turma liste aparelhos de casa e estime quanto economizaria com mudanças de hábito, usando a conta de luz como referência.",
        "O selo Procel e a etiqueta do Inmetro ajudam a comparar o consumo de geladeiras, como a troca feita pela família da questão.",
        recp("ass170"),
        fontes(170)),
}

salvar(PROVA, F)

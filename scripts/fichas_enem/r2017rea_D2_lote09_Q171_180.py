#!/usr/bin/env python3
"""ENEM 2017, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 171 a 180.

Todas as fichas têm página de resolução publicada. As que ficaram sem link na sessão original
ganharam o link numa rodada posterior de buscas só para links (DES_L, ASS_L, AG_L); as análises
mantêm a conferência por dois caminhos feita antes."""
from base import cl, mc, novo, rec, recp, salvar
from r2017rea_D2_comum import PROVA, inep, registrar

MAT = "Matemática"

D = "https://descomplica.com.br/gabarito-enem/questoes/2017-segunda-aplicacao/segundo-dia/"
# Links da rodada de buscas só de links: páginas cujo título ou resumo identifica a questão
# do ENEM 2017 2ª aplicação/PPL, caderno azul, vistas em resultados de busca.
DES_L = {
    172: D + "numa-turma-de-inclusao-de-jovens-e-adultos-na-educacao-formal-profissional-proeja-aritmetica/",
    173: D + "cinco-regioes-de-um-pais-estao-buscando-recursos-no-governo-federal-para-diminuir-taxa/",
    174: D + "em-certa-loja-de-roupas-o-lucro-na-venda-de-uma-camiseta-e-de-25-preco-de-custo-da-camiseta/",
    176: D + "estimativas-ibge-para-safra-nacional-de-cereais-leguminosas-e-oleaginosas-em-2012-apontavam/",
    177: D + "um-fabricante-recomenda-que-para-cada-m2-ambiente-ser-climatizado/",
    178: D + "os-consumidores-x-y-e-z-desejam-trocar-seus-planos-de-internet-movel-na-tentativa-de-obterem/",
    179: D + "uma-lagartixa-esta-no-interior-de-um-quarto-e-comeca-se-deslocar/",
    180: D + "em-um-mes-uma-loja-de-eletronicos-comeca-obter-lucro-ja-na-primeira-semana/",
}
ASS_L = {
}
AG_L = {
}
fontes = registrar({
    171: D + "0-governo-decidiu-reduzir-de-25-para-20-o-teor-de-alcool-anidro-misturado-gasolina-vendida/",
    175: D + "um-marceneiro-recebeu-encomenda-de-uma-passarela-de-14935-m-sobre-um-pequeno-lago/",
} | DES_L, ASS_L, AG_L)


def sem(caminhos, letra):
    """Frase da análise: há resolução publicada (ver recursos) e a conferência por dois caminhos."""
    return ("**Resolução publicada:** há resolução desta questão (ver recursos); além disso, "
            f"resolvi por dois caminhos ({caminhos}), e ambos levam a {letra}, "
            "igual ao gabarito oficial.\n\n")


F = {
    "171": mc(
        "O governo reduziu de **25% para 20%** o álcool anidro na gasolina. O desempenho (km/L) é **diretamente proporcional à porcentagem de gasolina** no combustível. Antes, o carro fazia **13,5 km/L**.\n\nA pergunta: qual será o novo desempenho estimado?",
        "Atenção: o desempenho depende da porcentagem de **gasolina**, não de álcool.\n\n- antes: 100% − 25% = **75%** de gasolina → 13,5 km/L;\n- depois: 100% − 20% = **80%** de gasolina.\n\nProporção direta: d = 13,5 × 80/75 = **14,40 km/L**. Resposta **E**. (Conferido em Python.)",
        {"A": "10,80 = 13,5 × 20/25: fez a proporção com as porcentagens de **álcool** (conferido); o texto liga o desempenho à gasolina.",
         "B": "12,65 vem de 13,5 × 75/80 = 12,656 (com as casas além da segunda cortadas): montou a proporção invertida (conferido em Python); com mais gasolina o desempenho deve aumentar.",
         "C": "12,82 vem de 13,5 × 0,95 = 12,825 (casas além da segunda cortadas): tirou 5% do desempenho (conferido em Python); a mudança aumenta a gasolina, então o desempenho sobe.",
         "D": "14,15 não foi reproduzido exatamente por nenhum erro comum; somar 5% daria 14,175 (≈ 14,18), não 14,15."},
        "Quanto de gasolina havia antes e quanto há depois?",
        [rec("des171", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Proporcionalidade direta com porcentagens complementares"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Complemento percentual (100% − x%)")],
        "**Objetivo:** aplicar proporção direta usando a grandeza correta.\n\n**O que facilita:** a regra de três é simples.\n\n**O que dificulta:** o texto fala do teor de **álcool**, mas a proporção é com a **gasolina**; usar o álcool dá 10,80 (A), conferido.\n\n" + inep(171),
        "Peça que os alunos calculem o desempenho com os teores de etanol que já vigoraram no Brasil (20%, 25%, 27%, 30%) usando o modelo da questão.",
        "Desde 2025 a gasolina brasileira tem 30% de etanol anidro (E30); o modelo da questão é uma simplificação, pois o etanol também gera energia.",
        recp("des171", "etanol_br"),
        fontes(171)),
    "172": mc(
        "Numa turma do Proeja, a média de idade dos **10 alunos** é **32 anos**. Num dia em que o aluno mais velho faltou, a média dos **9 presentes** foi **30 anos**.\n\nA pergunta: qual é a idade do aluno que faltou?",
        "**Caminho 1 (somas):** soma das 10 idades = 10 × 32 = 320. Soma das 9 = 9 × 30 = 270. Idade do ausente = 320 − 270 = **50 anos**.\n\n**Caminho 2 (desvios):** o ausente \"puxava\" a média de 30 para 32. Com ele, os 10 alunos ficaram 2 anos acima de 30 em média, o que soma 10 × 2 = 20 anos de excesso, todos vindos dele: 30 + 20 = **50**.\n\nResposta **D**.",
        {"A": "18 anos não foi reproduzido por nenhum erro comum que eu tenha testado; além disso, o mais velho não poderia ter menos que a média (32).",
         "B": "20 = 320 − 300: usou 10 × 30 em vez de 9 × 30 (conferido).",
         "C": "31 = (32 + 30) ÷ 2: fez a média das médias (conferido); é menor que a média da turma, impossível para o mais velho.",
         "E": "62 = 32 + 30: somou as duas médias (conferido)."},
        "Calcule a soma das idades com e sem o aluno que faltou.",
        [rec("des172", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média aritmética e soma dos valores")],
        "**Objetivo:** usar a relação média × quantidade = soma.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** quem não pensa em somas tenta combinar as médias diretamente (31 ou 62, conferidos).\n\n" + sem("diferença das somas e raciocínio pelos desvios em relação a 30", "D") + inep(172),
        "Peça que os alunos calculem a média de idade da turma, depois retirem o mais velho e o mais novo e observem o efeito na média.",
        "O Proeja integra a educação de jovens e adultos à formação profissional nos institutos federais; as turmas reúnem idades muito diferentes, o que torna a média pouco representativa.",
        recp("des172"),
        fontes(172)),
    "173": mc(
        "Taxas de desemprego (%) em três anos:\n\n| | A | B | C | D | E |\n|---|---|---|---|---|---|\n| Ano I | 12,1 | 12,5 | 11,9 | 11,6 | 8,2 |\n| Ano II | 11,7 | 10,5 | 12,7 | 9,5 | 12,6 |\n| Ano III | 12,0 | 11,6 | 10,9 | 12,8 | 12,7 |\n\nO recurso vai para a região com a **maior mediana** das três taxas.\n\nA pergunta: qual região recebe a maior parte?",
        "A mediana de três valores é o **do meio**, depois de ordenados:\n\n- A: 11,7; 12,0; 12,1 → **12,0**\n- B: 10,5; 11,6; 12,5 → **11,6**\n- C: 10,9; 11,9; 12,7 → **11,9**\n- D: 9,5; 11,6; 12,8 → **11,6**\n- E: 8,2; 12,6; 12,7 → **12,6**\n\nMaior mediana: **E**. Resposta **E**. (Conferido em Python.)",
        {"A": "A região A tem a maior **média** (≈ 11,93), mas mediana 12,0, abaixo da de E (conferido).",
         "B": "B tem mediana 11,6; ela se destaca só no Ano I.",
         "C": "C tem mediana 11,9; sua maior taxa (12,7) não é a do meio.",
         "D": "D tem a maior taxa isolada (12,8), mas mediana 11,6 (conferido)."},
        "Para cada região, ordene as três taxas e pegue a do meio.",
        [rec("des173", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Mediana de três valores para decisão")],
        "**Objetivo:** calcular e comparar medianas.\n\n**O que facilita:** com três valores, a mediana é o valor central.\n\n**O que dificulta:** E tem a menor taxa da tabela (8,2) e média baixa, o que faz o aluno descartá-la sem calcular; e quem usa a média escolhe A (conferido).\n\n" + sem("ordenação dos três valores de cada região e comparação da média com a mediana para mostrar a diferença", "E") + inep(173),
        "Peça que os alunos refaçam a decisão usando a média e o maior valor, e discutam qual critério é mais justo para distribuir recursos.",
        "O IBGE divulga a taxa de desocupação pela PNAD Contínua; a desigualdade regional é grande, com taxas no Nordeste historicamente maiores que no Sul.",
        recp("des173"),
        fontes(173)),
    "174": mc(
        "Lucro da loja: camiseta **25%** do custo, bermuda **30%**, calça **20%**. Um cliente comprou 2 camisetas (custo R$ 40 cada), 1 bermuda (custo R$ 60) e 2 calças de mesmo custo. O lucro total foi **R$ 78,00**.\n\nA pergunta: qual o preço de custo de uma calça?",
        "**Lucros conhecidos:** camisetas: 2 × 0,25 × 40 = R$ 20; bermuda: 0,30 × 60 = R$ 18. Soma: R$ 38.\n\n**Calças:** 78 − 38 = R$ 40 de lucro nas duas → 2 × 0,20 × c = 40 → 0,4c = 40 → **c = R$ 100**.\n\n**Conferência:** 20 + 18 + 2 × 0,2 × 100 = 20 + 18 + 40 = 78. Resposta **B**.",
        {"A": "R$ 90 não foi reproduzido por nenhum erro comum que eu tenha testado; com ele o lucro total seria R$ 74.",
         "C": "R$ 125 também não foi reproduzido; o lucro total seria R$ 88.",
         "D": "195 = 78 ÷ 0,4: atribuiu todo o lucro de R$ 78 às calças, esquecendo camisetas e bermuda (conferido).",
         "E": "200 = 40 ÷ 0,2: é o custo das **duas** calças juntas, não de uma (conferido)."},
        "Desconte do lucro total o que veio das camisetas e da bermuda; o resto veio das duas calças.",
        [rec("des174", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Lucro percentual sobre o custo"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação do 1º grau com porcentagens")],
        "**Objetivo:** montar uma equação com porcentagens de lucro.\n\n**O que facilita:** os lucros das camisetas e da bermuda são contas diretas.\n\n**O que dificulta:** lembrar que são **duas** calças (quem esquece chega a 200, E, conferido).\n\n" + sem("subtração dos lucros conhecidos e conferência substituindo c = 100 no lucro total", "B") + inep(174),
        "Peça que os alunos calculem o preço de venda de cada peça e a margem de lucro sobre o preço de venda, comparando com a margem sobre o custo.",
        "No varejo de roupas, a margem sobre o custo (markup) costuma ser bem maior que a da questão, para cobrir aluguel, salários e impostos.",
        recp("des174"),
        fontes(174)),
    "175": mc(
        "Uma passarela de **14,935 m** será feita com tábuas de **10 cm** de largura, com **15 mm** de espaço entre tábuas consecutivas (a primeira e a última tábua ficam nas pontas).\n\nA pergunta: quantas tábuas, no mínimo, serão necessárias?",
        "Com n tábuas há **n − 1** espaços. Em milímetros: 100n + 15(n − 1) = 14 935.\n\n115n − 15 = 14 935 → 115n = 14 950 → **n = 130**.\n\n**Conferência:** 130 tábuas × 100 mm = 13 000 mm; 129 espaços × 15 mm = 1 935 mm; total = 14 935 mm. Resposta **C**. (Conferido em Python.)",
        {"A": "60 tábuas cobririam só cerca de 6,9 m; não reproduzi um erro comum que leve a esse número.",
         "B": "100 tábuas cobririam cerca de 11,5 m; também não reproduzi a origem desse valor.",
         "D": "150 ≈ 14 935 ÷ 100: ignorou os espaços entre as tábuas (149,35, arredondado para cima), conferido.",
         "E": "598 sai de esquecer de converter a largura da tábua: tratou 10 cm como 10 mm. Aí 10n + 15(n − 1) = 14 935 → 25n = 14 950 → n = 598 (conferido em Python). Em milímetros, a tábua tem 100 mm."},
        "Cada tábua \"ocupa\" 10 cm + 1,5 cm de espaço, menos o último espaço. Monte a equação com n tábuas e n − 1 espaços.",
        [rec("des175", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão m, cm e mm em problema de distribuição"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação com n objetos e n − 1 intervalos")],
        "**Objetivo:** modelar uma distribuição com objetos e intervalos.\n\n**O que facilita:** o resultado é exato (130).\n\n**O que dificulta:** converter tudo para a mesma unidade e lembrar que há um espaço a menos que tábuas; ignorar os espaços leva a 150 (D), conferido.\n\n" + inep(175),
        "Peça que os alunos calculem quantos postes, com 20 m de distância entre si, cabem numa rua de 200 m, discutindo o \"problema da cerca\".",
        "Decks e passarelas de madeira deixam frestas entre as tábuas para escoar a água e permitir a dilatação da madeira com a umidade.",
        recp("des175"),
        fontes(175)),
    "176": mc(
        "Um gráfico de setores mostra a participação das regiões na safra de grãos de 2012: Centro-Oeste 38,3%; Sul 37,2%; **Sudeste 11,4%**; Nordeste 10,4%; Norte 2,7%. As duas maiores (Centro-Oeste e Sul) produziriam juntas **119,9 milhões de toneladas**.\n\nA pergunta: qual seria a produção do Sudeste?",
        "**Caminho 1 (total):** Centro-Oeste + Sul = 38,3% + 37,2% = 75,5% do total. Total = 119,9 ÷ 0,755 ≈ **158,8 milhões de t**. Sudeste = 11,4% × 158,8 ≈ **18,1 milhões de t**.\n\n**Caminho 2 (proporção direta):** Sudeste / (CO + Sul) = 11,4/75,5. Sudeste = 119,9 × 11,4/75,5 ≈ **18,1**.\n\nResposta **E**. (Conferido em Python.)",
        {"A": "10,3 não foi reproduzido por nenhum erro comum que eu tenha testado.",
         "B": "11,4 é a **porcentagem** do Sudeste, não a produção em milhões de toneladas.",
         "C": "13,6 ≈ 11,4% de 119,9: tratou os 119,9 milhões como se fossem o total nacional (conferido); eles são só a soma das duas maiores regiões.",
         "D": "16,5 não foi reproduzido por nenhum erro comum; fica abaixo do valor obtido pelos dois caminhos (18,1)."},
        "Os 119,9 milhões correspondem a quantos por cento do total?",
        [rec("des176", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Cálculo do total a partir de uma parte percentual"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de setores")],
        "**Objetivo:** usar porcentagens de um gráfico de setores para achar um valor absoluto.\n\n**O que facilita:** as porcentagens estão no gráfico.\n\n**O que dificulta:** perceber que 119,9 milhões não é o total; aplicar 11,4% direto dá 13,6 (C), conferido.\n\n" + sem("cálculo do total nacional e proporção direta entre Sudeste e as duas maiores regiões", "E") + inep(176),
        "Peça que os alunos calculem a produção de todas as regiões e confiram se a soma dá o total; depois busquem dados de safra mais recentes no IBGE ou na Conab.",
        "A safra brasileira de grãos passou de 300 milhões de toneladas nos anos 2020, quase o dobro da de 2012; o Centro-Oeste, liderado por Mato Grosso, segue como principal produtor.",
        recp("des176"),
        fontes(176)),
    "177": mc(
        "Recomendação: **800 BTUh por m²** (com até duas pessoas), mais **600 BTUh** por pessoa extra e por **aparelho que emite calor**. O laboratório é um trapézio retângulo com bases **3,8 m** e **3 m** e altura **4 m**; nele ficam **duas pessoas e uma centrífuga**. Aparelhos: I 10 500; II 11 000; III 11 500; IV 12 000; V 12 500 BTUh.\n\nA pergunta: qual o aparelho de menor capacidade que atende?",
        "**Área:** (3,8 + 3) × 4 ÷ 2 = **13,6 m²**.\n\n**Carga:** 13,6 × 800 = 10 880 BTUh (duas pessoas já incluídas) + 600 da centrífuga = **11 480 BTUh**.\n\nO menor aparelho com pelo menos 11 480 BTUh é o de **11 500** (tipo III). Resposta **C**. (Conferido em Python.)",
        {"A": "10 500 BTUh: daria certo se a sala fosse um retângulo de 3 m × 4 m (12 m² × 800 + 600 = 10 200, conferido); mas o ambiente é um trapézio de 13,6 m².",
         "B": "11 000 atende os 10 880 BTUh da área, mas esquece os 600 BTUh da centrífuga (conferido).",
         "D": "12 000 BTUh atende, mas não é o menor que atende; nenhum erro comum que eu tenha testado leva exatamente a essa escolha.",
         "E": "12 500 seria escolhido por quem soma 600 BTUh para cada uma das duas pessoas (10 880 + 1 200 = 12 080, conferido); elas já estão incluídas nos 800 BTUh/m²."},
        "Calcule a área do trapézio e some 600 BTUh só pelo que excede duas pessoas.",
        [rec("des177", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área do trapézio aplicada ao dimensionamento de ar-condicionado"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Escolha do menor valor que atende a um mínimo")],
        "**Objetivo:** calcular área de trapézio e aplicar uma regra de dimensionamento.\n\n**O que facilita:** a fórmula do trapézio é direta.\n\n**O que dificulta:** entender que as duas pessoas já estão incluídas e que só a centrífuga acrescenta 600 BTUh; errar isso leva a B ou E (conferidos).\n\n" + sem("área pela fórmula do trapézio e área como retângulo 3 × 4 mais triângulo 0,8 × 4 ÷ 2", "C") + inep(177),
        "Peça que os alunos meçam a sala de aula e calculem a capacidade de ar-condicionado necessária com a regra da questão, considerando os alunos e os equipamentos.",
        "O Inmetro classifica aparelhos de ar-condicionado por eficiência energética; os modelos inverter consomem menos por ajustarem a potência à carga térmica.",
        recp("des177"),
        fontes(177)),
    "178": mc(
        "Planos de internet (franquia, mensalidade, preço por MB excedente): **A** 150 MB, R$ 29,90, R$ 0,40; **B** 250 MB, R$ 34,90, R$ 0,10; **C** 500 MB, R$ 59,90, R$ 0,10; **D** 2 GB, R$ 89,90, R$ 0,10; **E** 5 GB, R$ 119,90, R$ 0,10 (1 GB = 1 024 MB). Consumos: **X = 190 MB**, **Y = 450 MB**, **Z = 890 MB**.\n\nA pergunta: quais planos dão o menor custo para X, Y e Z?",
        "**X (190 MB):** A = 29,90 + 40 × 0,40 = R$ 45,90; **B** = R$ 34,90 (dentro da franquia). → **B**.\n\n**Y (450 MB):** **B** = 34,90 + 200 × 0,10 = **R$ 54,90**; C = R$ 59,90. → **B**.\n\n**Z (890 MB):** B = 34,90 + 640 × 0,10 = R$ 98,90; C = 59,90 + 390 × 0,10 = R$ 98,90; **D** = **R$ 89,90**. → **D**.\n\nResposta **C** (B, B e D). (Conferido em Python.)",
        {"A": "Para X, o plano A sai R$ 45,90 com o excedente, mais caro que o B (R$ 34,90); e para Y e Z o C não é o mais barato (conferido).",
         "B": "Erra X (o A custa R$ 45,90 contra R$ 34,90 do B), conferido.",
         "D": "Para Y, o C custa R$ 59,90, mais que o B com excedente (R$ 54,90); para Z, o C custa R$ 98,90 contra R$ 89,90 do D (conferido).",
         "E": "Acerta X e Z, mas para Y o C (R$ 59,90) perde para o B com excedente (R$ 54,90), conferido."},
        "Para cada consumidor, calcule o custo em cada plano, somando o excedente quando passar da franquia.",
        [rec("des178", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função definida por partes: plano com franquia e excedente"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de custos")],
        "**Objetivo:** comparar planos com franquia e cobrança por excedente.\n\n**O que facilita:** os excedentes de R$ 0,10/MB geram contas simples.\n\n**O que dificulta:** a intuição de escolher o plano cuja franquia \"cobre\" o consumo (C para Y) falha: pagar o excedente no B sai mais barato (conferido).\n\n" + sem("cálculo de todos os custos e comparação pelo ponto de empate entre planos (B empata com C em 500 MB e com D em 800 MB de consumo)", "C") + inep(178),
        "Peça que os alunos construam o gráfico de custo × consumo dos planos B, C e D e localizem os pontos de empate.",
        "Hoje os planos móveis oferecem franquias de dezenas de GB e, ao final da franquia, costumam reduzir a velocidade em vez de cobrar por MB excedente.",
        recp("des178"),
        fontes(178)),
    "179": mc(
        "Um quarto tem forma de paralelepípedo: chão ABCD e teto EFGH (E acima de A, F acima de B, H acima de D). M é o ponto médio de EF. Uma lagartixa vai de **B a A** (pelo chão), de **A a M** (pela parede ABFE) e de **M a H** (pelo teto), sempre pelo menor caminho.\n\nA pergunta: qual é a projeção ortogonal desse trajeto no plano do chão?",
        "Projetando cada ponto no chão (\"olhando de cima\"):\n\n- B e A ficam onde estão; M (meio de EF) projeta-se no **meio de AB** (vamos chamá-lo de M'); H projeta-se em **D**.\n\nTrechos:\n\n1. **B → A:** o segmento AB inteiro.\n2. **A → M:** está na parede vertical ABFE; sua projeção cai **sobre AB**, de A até M' (sobrepõe-se ao trecho anterior).\n3. **M → H:** reta no teto; projeta-se no segmento **M'D**, que sai do meio de AB até o canto D.\n\nFigura: um segmento (AB) com outro segmento saindo do seu **ponto médio** até um canto oposto. É a alternativa **B**.",
        {"A": "Mostra só o segmento AB: esquece o trecho M → H pelo teto, que não é vertical e tem projeção M'D.",
         "C": "Um único segmento diagonal: corresponderia a ir direto de um canto a outro (como B → D), não ao trajeto descrito.",
         "D": "O ziguezague sugere que a ida pela parede (A → M) teria projeção fora de AB; mas a parede é vertical e sua projeção cai sobre AB.",
         "E": "O segmento inclinado chega à **ponta** do segmento horizontal, como se o trecho do teto partisse de E ou F; ele parte de M, o ponto médio."},
        "Uma parede vertical, vista de cima, vira só uma linha. Onde fica a projeção do ponto M?",
        [rec("des179", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Projeção ortogonal de trajetória em paralelepípedo"),
         cl(MAT, "Conhecimentos geométricos", "posições de retas", "Retas e planos perpendiculares ao chão")],
        "**Objetivo:** visualizar projeções ortogonais de segmentos no espaço.\n\n**O que facilita:** dois dos três trechos se projetam sobre a mesma reta AB.\n\n**O que dificulta:** perceber que o trecho na parede \"desaparece\" sobre AB e que o trecho do teto começa no meio de AB.\n\n" + sem("projeção ponto a ponto (B, A, M', D) e análise de cada trecho pela posição do plano em que está", "B") + inep(179),
        "Use uma caixa de sapato com a tampa transparente: marque o trajeto com barbante e fotografe de cima para obter a projeção.",
        "Arquitetos usam projeções ortogonais (planta, cortes e fachadas) para representar edificações; o desenho da questão é uma \"planta\" do caminho da lagartixa.",
        recp("des179"),
        fontes(179)),
    "180": mc(
        "O gráfico do lucro L (em reais) em função do tempo t (em dias) é uma reta que passa por **(0, −1 000)**, corta o eixo do tempo em **t = 5** e chega a **(20, 3 000)**.\n\nA pergunta: qual é a expressão algébrica de L(t)?",
        "**Caminho 1 (coeficientes):** coeficiente linear = valor em t = 0 = **−1 000**. Inclinação = (3 000 − (−1 000)) ÷ (20 − 0) = 4 000 ÷ 20 = **200**. Logo L(t) = **200t − 1 000**.\n\n**Caminho 2 (conferência por pontos):** L(5) = 1 000 − 1 000 = 0 ✓ (corta o eixo em 5); L(20) = 4 000 − 1 000 = 3 000 ✓.\n\nResposta **D**.",
        {"A": "20t + 3 000 dá L(0) = 3 000 e L(20) = 3 400: nenhum dos pontos do gráfico confere.",
         "B": "20t + 4 000 dá L(0) = 4 000 e L(20) = 4 400: nenhum ponto confere; 4 000 é a variação total do lucro, não o valor inicial.",
         "C": "200t tem a inclinação certa, mas passa pela origem; o gráfico começa em −1 000.",
         "E": "200t + 3 000 dá L(0) = 3 000; trocou o valor inicial pelo valor final do gráfico."},
        "Qual é o lucro no dia 0? Quanto o lucro aumenta por dia?",
        [rec("des180", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Lei da função afim a partir do gráfico"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Coeficiente angular e linear")],
        "**Objetivo:** obter a lei de uma função afim pelo gráfico.\n\n**O que facilita:** o gráfico mostra o ponto inicial e a raiz.\n\n**O que dificulta:** o coeficiente linear negativo; quem lê o 3 000 como valor inicial marca E.\n\n" + sem("inclinação e coeficiente linear, e conferência pelos pontos (5, 0) e (20, 3 000)", "D") + inep(180),
        "Peça que os alunos calculem o lucro previsto para o dia 30 com a lei obtida e expliquem o que significa o lucro negativo no início do mês.",
        "Empresas chamam o ponto em que o lucro passa de negativo a positivo de \"ponto de equilíbrio\" (break-even); no gráfico, é o dia 5.",
        recp("des180"),
        fontes(180)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 141 a 150."""
from base import cl, mc, novo, rec, recp, salvar
from reap2023_D2_comum import MEM, PROVA

MAT = "Matemática"
novo("probabilidade", "Probabilidade (inclui evento e complemento)", "https://pt.wikipedia.org/wiki/Prov%C3%A1vel", "wikipedia")
novo("conjunto_prob", "Conjunto (união = \"pelo menos um\"; complemento)", "https://pt.wikipedia.org/wiki/Conjunto", "wikipedia")
novo("func_trig", "Função trigonométrica", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_trigonom%C3%A9trica", "wikipedia")
novo("func_periodica", "Função periódica", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_peri%C3%B3dica", "wikipedia")
novo("senoide", "Senoide", "https://pt.wikipedia.org/wiki/Sinusoide", "wikipedia")
novo("media_arit_ref", "Média aritmética", "https://pt.wikipedia.org/wiki/M%C3%A9dia_aritm%C3%A9tica", "wikipedia")
novo("mediana", "Mediana (estatística)", "https://pt.wikipedia.org/wiki/Mediana_(estat%C3%ADstica)", "wikipedia")
novo("moda", "Moda (estatística)", "https://pt.wikipedia.org/wiki/Moda_(estat%C3%ADstica)", "wikipedia")
novo("tronco", "Tronco (geometria)", "https://pt.wikipedia.org/wiki/Tronco_(geometria)", "wikipedia")
novo("apotema", "Apótema (inclui o tronco de pirâmide)", "https://pt.wikipedia.org/wiki/Ap%C3%B3tema", "wikipedia")
novo("produto_matrizes", "Produto de matrizes", "https://pt.wikipedia.org/wiki/Produto_de_matrizes", "wikipedia")
novo("hadamard", "Produto de Hadamard (multiplicação elemento a elemento)", "https://pt.wikipedia.org/wiki/Produto_de_Hadamard_(matrizes)", "wikipedia")
novo("corda", "Corda (geometria)", "https://pt.wikipedia.org/wiki/Corda_(geometria)", "wikipedia")
novo("pitagoras", "Teorema de Pitágoras", "https://pt.wikipedia.org/wiki/Teorema_de_Pit%C3%A1goras", "wikipedia")
novo("lucro", "Lucro", "https://pt.wikipedia.org/wiki/Lucro", "wikipedia")
novo("ponto_equilibrio", "Ponto de equilíbrio (receita = custo)", "https://pt.wikipedia.org/wiki/Ponto_de_Equil%C3%ADbrio", "wikipedia")
novo("dispersao", "Dispersão estatística", "https://pt.wikipedia.org/wiki/Dispers%C3%A3o_estat%C3%ADstica", "wikipedia")
novo("estat_descritiva", "Estatística descritiva (amplitude, variância, desvio padrão)", "https://pt.wikipedia.org/wiki/Estat%C3%ADstica_descritiva", "wikipedia")
novo("regra3_comp", "Regra de três composta", "https://pt.wikipedia.org/wiki/Regra_de_tr%C3%AAs_composta", "wikipedia")
novo("prop_inversa", "Proporção inversa", "https://pt.wikipedia.org/wiki/Propor%C3%A7%C3%A3o_inversa", "wikipedia")

F = {
    "141": mc(
        "Cada ducha tem probabilidade **1/10** de funcionar **irregularmente**. O clube quer que a probabilidade de **pelo menos uma** ducha funcionar **regularmente** seja de, no mínimo, **99/100**.\n\nA pergunta: qual a quantidade mínima de duchas?",
        "\"Pelo menos uma regular\" é o **contrário** de \"todas irregulares\". Com n duchas (independentes):\n\nP(todas irregulares) = (1/10)ⁿ\nP(pelo menos uma regular) = 1 − (1/10)ⁿ\n\nQueremos 1 − (1/10)ⁿ ≥ 99/100, ou seja, (1/10)ⁿ ≤ 1/100.\n- n = 1: 1/10 = 0,1 > 0,01 (não serve);\n- n = 2: 1/100 = 0,01 (serve).\n\nBastam **2 duchas**. Resposta **A**.",
        {"B": "Com 8 duchas a condição é atendida (1 − 10⁻⁸ ≥ 0,99), mas 8 não é o **mínimo**: 2 já bastam. Não identificamos o raciocínio que leva a 8.",
         "C": "Com 9 duchas a condição também é atendida, mas não é o mínimo. Não identificamos o raciocínio que leva a 9.",
         "D": "10 é o inverso de 1/10, mas não há relação entre esse número e a quantidade mínima pedida. Com 10 duchas a condição vale, mas 2 já bastam.",
         "E": "Com 11 duchas a condição vale, mas não é o mínimo. Não identificamos o raciocínio que leva a 11."},
        "\"Pelo menos um\" quase sempre se resolve pelo **complemento**: 1 − P(nenhum). Aqui, \"nenhuma regular\" = \"todas irregulares\".",
        [rec("probabilidade", "correta"), rec("conjunto_prob", "dica"), rec("mem141", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Evento complementar: pelo menos uma ducha regular"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação (1/10)ⁿ ≤ 1/100")],
        "**Objetivo:** usar o evento complementar para resolver uma probabilidade do tipo \"pelo menos um\".\n\n**O que facilita:** com o complemento, a conta é imediata.\n\n**O que dificulta:** o enunciado mistura \"irregular\" e \"regular\" e o aluno pode montar a probabilidade ao contrário; a resposta pequena (2) parece \"fácil demais\" e assusta. Para B, C e E não identificamos erros típicos; todas atendem à condição, mas não são o mínimo.\n\n**Dados do INEP:** H30; dificílima.",
        "Pergunte primeiro \"com 1 ducha, qual a chance de ter água regular?\" (90%) e \"com 2?\" (99%). A turma vê que a probabilidade sobe muito rápido. Depois generalize com 1 − (1/10)ⁿ.",
        "O mesmo raciocínio é usado em engenharia de redundância: hospitais, aviões e data centers têm equipamentos duplicados para que pelo menos um funcione.",
        recp("probabilidade", "conjunto_prob"),
        (MEM.format(n=141),)),
    "142": mc(
        "A temperatura de uma estufa, ao longo de 24 horas, segue T(x) = 20 − 10·sen(π·x/4), com x em horas (0 ≤ x ≤ 24).\n\nA pergunta: quantas vezes a temperatura atingiu o valor mínimo?",
        "T é **mínima** quando se subtrai o máximo possível, ou seja, quando **sen(πx/4) = 1** (T = 20 − 10 = 10 °C).\n\nsen(θ) = 1 quando θ = π/2 + 2kπ. Então:\n\nπx/4 = π/2 + 2kπ → x = 2 + 8k.\n\nNo intervalo de 0 a 24: x = **2, 10 e 18** horas (o próximo seria 26, fora do intervalo). São **3 vezes**. Resposta **B**.\n\n**Conferindo pelo período:** o período é 2π ÷ (π/4) = 8 h; em 24 h cabem 3 períodos completos, cada um com um mínimo.",
        {"A": "Uma vez só aconteceria se o período fosse maior que 16 h. Aqui o período é de 8 h.",
         "C": "Não encontramos um erro comum que dê 4. Os mínimos acontecem a cada 8 h, começando em x = 2; um quarto mínimo seria em x = 26, fora do intervalo.",
         "D": "Não encontramos um erro comum que dê 5. Em 24 h, com período de 8 h, só cabem 3 mínimos.",
         "E": "7 é o número de vezes em que o seno vale **zero** no intervalo (x = 0, 4, 8, 12, 16, 20, 24), quando a temperatura passa pelo valor médio de 20 °C. Não são os mínimos."},
        "Em T = A − B·sen(...), o **mínimo** acontece quando o seno vale **+1** (por causa do sinal de menos). Depois, liste os x dentro do intervalo.",
        [rec("func_trig", "correta"), rec("func_periodica", "dica"), rec("senoide", "dica"), rec("mem142", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos algébricos", "relações no ciclo trigonométrico e funções trigonométricas", "Mínimos de T(x) = 20 − 10·sen(πx/4) em 24 h"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Período de uma função senoidal")],
        "**Objetivo:** encontrar os pontos de mínimo de uma função trigonométrica num intervalo.\n\n**O que facilita:** o cálculo do período (8 h) resolve rapidamente.\n\n**O que dificulta:** o sinal de menos (o mínimo ocorre com seno máximo) e contar corretamente as soluções dentro do intervalo. E (7) corresponde a contar os zeros do seno (conferido).\n\n**Dados do INEP:** H21; dificílima.",
        "Faça o gráfico de T(x) no quadro ou num software (GeoGebra): marque os vales e conte. Depois mude o coeficiente π/4 e veja como o número de mínimos muda.",
        "Estufas e câmaras de cultivo controlam temperatura e luz em ciclos para simular dia e noite, base de pesquisas sobre plantas e produção de mudas.",
        recp("func_trig", "func_periodica", "senoide"),
        (MEM.format(n=142),)),
    "143": mc(
        "A nota final é a **mediana** das quatro provas. As notas:\n- I: 85, 45, 90, 45\n- II: 80, 70, 70, 75\n- III: 75, 75, 75, 55\n- IV: 85, 35, 35, 90\n- V: 60, 70, 70, 75\n\nOs alunos informaram: I = 77; II = 70; III = 70; IV = 60; V = 70.\n\nA pergunta: quem acertou?",
        "Com 4 notas, a mediana é a **média das duas do meio**, depois de ordenar:\n- I: 45, 45, 85, 90 → (45 + 85)/2 = **65** (informou 77: errado);\n- II: 70, 70, 75, 80 → (70 + 75)/2 = **72,5** (informou 70: errado);\n- III: 55, 75, 75, 75 → (75 + 75)/2 = **75** (informou 70: errado);\n- IV: 35, 35, 85, 90 → (35 + 85)/2 = **60** (informou 60: **certo**);\n- V: 60, 70, 70, 75 → (70 + 70)/2 = **70** (informou 70: **certo**).\n\nAcertaram **IV e V**. Resposta **E**.",
        {"A": "A mediana de I é 65, não 77.",
         "B": "O aluno III informou 70, que é a **média** das suas notas (280/4), não a mediana (75).",
         "C": "II informou 70, que é a **moda** das suas notas (70 aparece duas vezes); a mediana é 72,5. E III também errou.",
         "D": "V acertou, mas II não (a mediana de II é 72,5)."},
        "Mediana: **ordene primeiro**. Com quantidade par de dados, faça a média dos dois centrais. Não confunda com média (soma ÷ quantidade) nem com moda (valor mais frequente).",
        [rec("mediana", "correta"), rec("moda", "C"), rec("media_arit_ref", "B"), rec("mem143", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Mediana de quatro notas: média dos dois valores centrais"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Comparação entre mediana, média e moda")],
        "**Objetivo:** calcular a mediana de uma quantidade par de dados.\n\n**O que facilita:** dados pequenos e organizados num quadro.\n\n**O que dificulta:** esquecer de ordenar (nas notas de I e IV a ordem original engana) e confundir mediana com média ou moda (os valores errados de II e III correspondem a moda e média, conferido).\n\n**Dados do INEP:** H29; mediana.",
        "Peça que cada aluno calcule média, mediana e moda das notas da questão e discuta qual delas \"protege\" o estudante de uma prova muito ruim (a mediana).",
        "Indicadores como a renda mediana são usados pelo IBGE justamente porque a média é puxada por poucos valores muito altos.",
        recp("mediana", "moda"),
        (MEM.format(n=143),)),
    "144": mc(
        "O tachão (\"tartaruga\") de trânsito é modelado por um sólido com **duas faces retangulares paralelas** e **quatro faces trapezoidais**. As **arestas laterais, prolongadas, se encontram num mesmo ponto**.\n\nA pergunta: que sólido é esse?",
        "Arestas laterais que se encontram num ponto são a marca de uma **pirâmide** (o ponto seria o vértice). Como o sólido tem **duas bases paralelas** (uma maior e uma menor) e faces laterais **trapezoidais**, é uma pirâmide com a ponta cortada: um **tronco de pirâmide**. As bases são retângulos (**quadriláteros**), então é um **tronco de pirâmide quadrangular**. Resposta **E**.",
        {"A": "No paralelepípedo, as arestas laterais são **paralelas** (não se encontram) e as faces laterais são retângulos ou paralelogramos, não trapézios.",
         "B": "O paralelepípedo oblíquo também tem arestas laterais paralelas e faces laterais em forma de paralelogramo.",
         "C": "Uma pirâmide tem uma base e um vértice, com faces laterais **triangulares**. O sólido descrito tem duas bases e faces trapezoidais.",
         "D": "Hexagonal teria bases com **seis** lados e seis faces laterais. As bases aqui são retângulos (quatro lados)."},
        "Faces laterais trapezoidais + duas bases paralelas de tamanhos diferentes = **tronco de pirâmide**. O nome vem do polígono da base.",
        [rec("tronco", "correta"), rec("apotema", "dica"), rec("mem144", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Tronco de pirâmide quadrangular (tachão de trânsito)")],
        "**Objetivo:** identificar um sólido geométrico pelas suas faces e arestas.\n\n**O que facilita:** o texto descreve as faces e a propriedade das arestas.\n\n**O que dificulta:** \"quatro faces trapezoidais\" pode levar a pensar em seis faces e escolher \"hexagonal\"; e a forma achatada lembra um paralelepípedo.\n\n**Dados do INEP:** H7; mediana.",
        "Recorte uma pirâmide de papel e corte a ponta paralelamente à base: os alunos veem aparecer o tronco. Peça exemplos de troncos no cotidiano (balde, abajur, tachão).",
        "Tachões e tartarugas são elementos de sinalização previstos no Código de Trânsito Brasileiro para separar faixas e reduzir velocidade.",
        recp("tronco", "apotema"),
        (MEM.format(n=144),)),
    "145": mc(
        "Três candidatos fizeram provas com pesos diferentes.\n\n**Notas** (Matemática, Português, Geografia): A = (9, 6, 7); B = (8, 7, 8); C = (9, 5, 6).\n**Pesos:** Matemática 3; Português 2; Geografia 1.\n\nA nota final é a soma de nota × peso, obtida multiplicando a matriz das notas pela matriz dos pesos.\n\nAlternativas: (A) linha (52 37 43); (B) coluna (46, 46, 43); (C) coluna (66, 46, 20); (D) matriz 3×3 com linhas (27 12 7), (24 14 8), (27 10 6); (E) matriz 3×3 com linhas (27 18 21), (16 14 16), (9 5 6).\n\nA pergunta: qual é a matriz das notas finais?",
        "A matriz das notas é 3×3 (candidatos × provas) e a dos pesos é 3×1 (uma coluna). O produto é **3×1**: uma nota por candidato.\n- A: 9·3 + 6·2 + 7·1 = 27 + 12 + 7 = **46**;\n- B: 8·3 + 7·2 + 8·1 = 24 + 14 + 8 = **46**;\n- C: 9·3 + 5·2 + 6·1 = 27 + 10 + 6 = **43**.\n\nResultado: a coluna (46, 46, 43). Resposta **B**.",
        {"A": "(52, 37, 43) sai de aplicar os pesos aos **candidatos** em vez das provas (a matriz transposta): Matemática 9·3 + 8·2 + 9·1 = 52; Português 6·3 + 7·2 + 5·1 = 37; Geografia 7·3 + 8·2 + 6·1 = 43. Não é a nota de ninguém.",
         "C": "Não encontramos um erro comum que dê (66, 46, 20). O primeiro valor (66) é maior que a maior nota final possível com essas notas e pesos (10·3 + 10·2 + 10·1 = 60).",
         "D": "Multiplica cada nota pelo peso, mas **não soma** os produtos: é a multiplicação elemento a elemento. A nota final exige a soma de cada linha (27 + 12 + 7 = 46...).",
         "E": "Multiplica toda a linha de cada candidato por um único peso (A por 3, B por 2, C por 1), como se o peso fosse do candidato, não da prova."},
        "No produto de matrizes, cada elemento = **linha da 1ª × coluna da 2ª**, somando os produtos. Confira o formato: (3×3)·(3×1) = 3×1.",
        [rec("produto_matrizes", "correta"), rec("hadamard", "D"), rec("mem145", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "paralelismo e perpendicularidade, sistemas de equações", "Produto de matrizes: notas × pesos"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Nota final ponderada")],
        "**Objetivo:** usar o produto de matrizes para calcular notas ponderadas.\n\n**O que facilita:** dá para calcular as notas sem pensar em matriz, só com soma de produtos.\n\n**O que dificulta:** reconhecer o formato do resultado (coluna 3×1) e não confundir com a multiplicação elemento a elemento (D) ou com a transposta (A), ambas conferidas.\n\n**Observação:** a taxonomia usada no projeto não tem tópico próprio para matrizes; a classificação usa o tópico de sistemas de equações, o mais próximo.\n\n**Dados do INEP:** H25; difícil.",
        "Monte uma planilha com as notas e os pesos e use a função de soma de produtos. Mostre que a planilha está fazendo exatamente a multiplicação de matrizes.",
        "Vestibulares e concursos públicos usam pesos diferentes por prova; o SISU, por exemplo, permite que cada curso defina pesos para as áreas do ENEM.",
        recp("produto_matrizes", "hadamard"),
        (MEM.format(n=145),)),
    "146": mc(
        "Cinco apartamentos (área em m²; preço em milhares de reais): I = 80 m², 350; II = 90 m², 450; III = 120 m², 480; IV = 130 m², 580; V = 135 m², 620.\n\nA pergunta: qual tem o **menor preço por metro quadrado**?",
        "Divida o preço pela área (em milhares de reais por m²):\n- I: 350 ÷ 80 ≈ 4,38;\n- II: 450 ÷ 90 = 5,00;\n- III: 480 ÷ 120 = **4,00**;\n- IV: 580 ÷ 130 ≈ 4,46;\n- V: 620 ÷ 135 ≈ 4,59.\n\nO menor é o **III** (R$ 4.000 por m²). Resposta **C**.",
        {"A": "O I é o mais **barato no total** (350 mil), mas por metro quadrado custa cerca de R$ 4.375, mais que o III.",
         "B": "O II tem o **maior** preço por m² (R$ 5.000).",
         "D": "O IV custa cerca de R$ 4.460 por m², mais que o III.",
         "E": "O V é o **maior** apartamento, mas custa cerca de R$ 4.590 por m², mais que o III."},
        "\"Preço por m²\" = **preço ÷ área**. Não escolha pelo menor preço total nem pela maior área.",
        [rec("mem146", "correta", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Preço por metro quadrado: razão preço/área")],
        "**Objetivo:** comparar razões (preço por unidade de área).\n\n**O que facilita:** as divisões são simples.\n\n**O que dificulta:** quem olha só o preço total escolhe I.\n\n**Dados do INEP:** H26; fácil.",
        "Leve anúncios reais de imóveis ou de produtos no supermercado (preço por kg, por litro) e peça que os alunos descubram a melhor compra. É o mesmo raciocínio.",
        "O preço do metro quadrado é o principal indicador do mercado imobiliário e é divulgado periodicamente por índices do setor.",
        recp("mem146"),
        (MEM.format(n=146),)),
    "147": mc(
        "Na área penal (retângulo ABCD), o lado AB mede cerca de **16 m**. O ponto penal **P** fica a **11 m** do lado AD (a linha do gol) e no meio entre AB e CD. Um arco de circunferência com centro em P e raio **9 m** fica **fora** da área, cortando o lado BC nos pontos E e F.\n\nA pergunta: em que faixa está a distância EF?",
        "**1. Distância de P até a linha BC:** BC fica a 16 m da linha AD; P está a 11 m dela. Então P está a 16 − 11 = **5 m** de BC.\n\n**2. EF é uma corda** da circunferência de raio 9, a 5 m do centro. A perpendicular de P a BC corta EF ao meio. Pelo teorema de Pitágoras, metade da corda:\n\n(EF/2)² + 5² = 9² → (EF/2)² = 81 − 25 = 56 → EF/2 ≈ 7,48 m.\n\n**3. EF** ≈ 2 × 7,48 ≈ **14,97 m**: entre 14 e 19 m. Resposta **C**.",
        {"A": "Para a corda ser menor que 7 m, o centro P teria de estar a mais de cerca de 8,3 m de BC (√(81 − 12,25) ≈ 8,3). Ele está a 5 m.",
         "B": "≈ 7,5 m é só **metade** da corda (EF/2). Faltou dobrar.",
         "D": "Uma corda nunca pode ser maior que o **diâmetro** (18 m). Valores acima de 19 m são impossíveis.",
         "E": "Também maior que o diâmetro de 18 m: impossível para uma corda dessa circunferência."},
        "Corda a uma distância d do centro: **metade da corda = √(r² − d²)**. Desenhe o triângulo retângulo com o raio como hipotenusa.",
        [rec("corda", "correta"), rec("pitagoras", "dica"), rec("mem147", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Corda EF do arco da área penal"),
         cl(MAT, "Conhecimentos geométricos", "relações métricas nos triângulos", "Teorema de Pitágoras: (EF/2)² + 5² = 9²")],
        "**Objetivo:** calcular o comprimento de uma corda usando a distância ao centro e o teorema de Pitágoras.\n\n**O que facilita:** as faixas de resposta permitem estimar √56 sem calculadora (entre 7 e 8).\n\n**O que dificulta:** perceber que a distância de P até BC é 16 − 11 = 5 m e lembrar de dobrar a metade da corda (quem não dobra cai em B, conferido).\n\n**Dados do INEP:** H9; difícil.",
        "Leve a turma à quadra ou desenhe em escala o campo no papel quadriculado e meça EF. Depois compare com o cálculo.",
        "As medidas oficiais do campo de futebol (área penal de 16,5 m, marca do pênalti a 11 m e arco de raio 9,15 m) são definidas pelas regras do jogo; a questão usa valores aproximados.",
        recp("corda", "pitagoras"),
        (MEM.format(n=147),)),
    "148": mc(
        "Uma empresa investiu **45 milhões de reais em cada uma das 5 regiões** no 1º semestre e colocou à venda **30 mil aparelhos por região**. Vendeu tudo e teve **lucro total de 30 milhões**. No 2º semestre, fará o mesmo investimento, venderá a mesma quantidade e quer lucro **10% maior**.\n\nA pergunta: qual deve ser o preço de cada aparelho no 2º semestre?",
        "**1. Investimento total:** 5 × 45 = **225 milhões**.\n\n**2. Aparelhos vendidos:** 5 × 30 mil = **150 mil**.\n\n**3. Lucro desejado:** 30 milhões × 1,10 = **33 milhões**.\n\n**4. Receita necessária** (lucro = receita − investimento): 225 + 33 = **258 milhões**.\n\n**5. Preço:** 258.000.000 ÷ 150.000 = **R$ 1.720**. Resposta **B**.\n\n**Conferindo:** no 1º semestre o preço era (225 + 30) milhões ÷ 150 mil = R$ 1.700; o aumento de 20 reais por aparelho, × 150 mil, dá exatamente os 3 milhões a mais de lucro.",
        {"A": "R$ 1.650 sai de aplicar os 10% sobre o **investimento** (225 × 1,1 = 247,5 milhões) e dividir por 150 mil, esquecendo o lucro.",
         "C": "R$ 1.870 é o preço do 1º semestre (R$ 1.700) aumentado em 10%. Mas os 10% são sobre o **lucro**, não sobre o preço; isso daria lucro de 280,5 − 225 = 55,5 milhões.",
         "D": "R$ 2.500 = (45 + 30) milhões ÷ 30 mil: junta o investimento de **uma** região com o lucro **total** da empresa.",
         "E": "R$ 2.600 = (45 + 33) milhões ÷ 30 mil: mesmo erro de D, já com o lucro de 33 milhões: mistura uma região com o total."},
        "Escreva a equação **lucro = receita − custo** com os valores **totais** (todas as regiões). Depois divida a receita pelo total de aparelhos.",
        [rec("lucro", "correta"), rec("ponto_equilibrio", "dica"), rec("mem148", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Lucro 10% maior: receita = custo + lucro"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Preço unitário = receita total ÷ quantidade")],
        "**Objetivo:** modelar uma situação de lucro com porcentagem e calcular preço unitário.\n\n**O que facilita:** as contas são exatas.\n\n**O que dificulta:** o enunciado mistura valores por região e totais; cada mistura leva a um distrator (D e E, conferidos). C atrai quem aplica os 10% ao preço. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H5; dificílima (nota 912).",
        "Monte com a turma uma tabela com duas colunas (\"por região\" e \"total\") para investimento, aparelhos, receita e lucro. Mostre que os distratores D e E surgem de pegar números de colunas diferentes.",
        "O lançamento de celulares envolve grandes investimentos em produção e marketing; o preço final considera custos, impostos e a margem de lucro desejada.",
        recp("lucro", "ponto_equilibrio"),
        (MEM.format(n=148),)),
    "149": mc(
        "A **amplitude** (maior valor − menor valor) mede a variabilidade dos dados. A fábrica descartará o lote com **maior amplitude**. Medidas (cm):\n- I: 9,80; 10,30; 10,30; 10,30; 10,30\n- II: 10,55; 10,58; 10,58; 10,60; 10,60\n- III: 9,80; 9,80; 10,00; 10,00; 10,20\n- IV: 9,90; 9,90; 9,90; 10,20; 10,20\n- V: 9,30; 9,30; 9,50; 9,50; 9,50\n\nA pergunta: qual lote será descartado?",
        "Amplitude de cada lote:\n- I: 10,30 − 9,80 = **0,50**;\n- II: 10,60 − 10,55 = 0,05;\n- III: 10,20 − 9,80 = 0,40;\n- IV: 10,20 − 9,90 = 0,30;\n- V: 9,50 − 9,30 = 0,20.\n\nA maior é a do lote **I**. Resposta **A**.",
        {"B": "O lote II tem as peças mais **distantes de 10 cm** (todas perto de 10,6), mas tem a **menor** amplitude (0,05). O critério da fábrica é a amplitude, não a distância ao valor de projeto.",
         "C": "Amplitude 0,40, menor que a do lote I (0,50).",
         "D": "Amplitude 0,30.",
         "E": "O lote V tem todas as peças abaixo de 10 cm, mas sua amplitude (0,20) é pequena. Ser \"curto\" não é o critério."},
        "Use **só o critério do enunciado** (amplitude = máximo − mínimo), mesmo que outro lote pareça \"pior\" por outro motivo.",
        [rec("estat_descritiva", "correta"), rec("dispersao", "dica"), rec("mem149", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "desvios e variância", "Amplitude como medida de dispersão em controle de qualidade"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Comparação da variabilidade de cinco lotes")],
        "**Objetivo:** calcular e comparar amplitudes.\n\n**O que facilita:** as contas são subtrações simples.\n\n**O que dificulta:** o lote II e o lote V \"parecem\" defeituosos (longe de 10 cm) e atraem quem não aplica o critério dado. Isso pode explicar o desempenho baixo numa conta tão simples.\n\n**Dados do INEP:** H29; dificílima (nota 904).",
        "Discuta a diferença entre **precisão** (pouca variação: lote II) e **exatidão** (perto do valor certo: lote III). Use a imagem do alvo de dardos. Depois pergunte: qual critério seria melhor para a fábrica?",
        "Indústrias usam o controle estatístico de processo, com medidas de dispersão como amplitude e desvio padrão, para decidir quando ajustar máquinas ou descartar lotes.",
        recp("estat_descritiva", "dispersao"),
        (MEM.format(n=149),)),
    "150": mc(
        "**10 funcionários** fazem **200 calças em 5 dias**. Foram demitidos **4** (ficam **6**). A produção de 200 calças deve ser mantida.\n\nA pergunta: em quantos dias os 6 funcionários farão as 200 calças?",
        "Com a mesma quantidade de calças, **menos funcionários levam mais dias**: as grandezas são **inversamente proporcionais**.\n\nO trabalho total é 10 funcionários × 5 dias = **50 funcionário-dias**. Com 6 funcionários: 50 ÷ 6 ≈ **8,3 dias**. Resposta **D**.",
        {"A": "2,0 = 5 × 4/10: usa os 4 **demitidos** numa proporção direta, como se a equipe fosse de 4 pessoas trabalhando menos dias.",
         "B": "3,0 = 5 × 6/10: trata como proporção **direta** (menos funcionários, menos dias). Com menos gente, o prazo aumenta.",
         "C": "3,3 ≈ 5 × 4/6: mistura os 4 demitidos com os 6 restantes. O resultado ainda diminui o prazo, o que não faz sentido com menos gente.",
         "E": "Não encontramos um erro comum que dê 12 dias. O valor é incompatível: 6 funcionários × 12 dias = 72 funcionário-dias, bem mais que os 50 necessários."},
        "Antes de montar a regra de três, pergunte: **se uma grandeza diminui, a outra aumenta ou diminui?** Menos gente → mais dias = inversa.",
        [rec("regra3_comp", "correta"), rec("prop_inversa", "B"), rec("mem150", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Grandezas inversamente proporcionais: funcionários × dias"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Produção constante com equipe reduzida")],
        "**Objetivo:** resolver um problema de proporcionalidade inversa.\n\n**O que facilita:** os números são pequenos.\n\n**O que dificulta:** montar a regra de três como direta (B) ou usar o número de demitidos no lugar dos que ficaram (A, C), origens conferidas.\n\n**Dados do INEP:** H16; fácil.",
        "Use o conceito de \"funcionário-dia\" (homem-hora) para evitar a regra de três: calcule o trabalho total e divida pela nova equipe. Depois resolva pela regra de três e compare.",
        "O conceito de horas de trabalho (homem-hora) é usado em orçamentos de obras e em planejamento de produção.",
        recp("regra3_comp", "prop_inversa"),
        (MEM.format(n=150),)),
}

salvar(PROVA, F)

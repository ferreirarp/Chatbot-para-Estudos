#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 151 a 160."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
FUN = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/segundo-dia/{s}/"

# Endereços que apareceram nas buscas desta sessão
SLUG = {
    151: "com-base-no-grafico-obtido-o-menor-preco-p-em-mil-reais-para-o-qual-pelo-menos-50-dos-apartame",
    152: "dessa-forma-o-valor-recebido-pelo-navio-receptor-sera",
    153: "escala-utilizada-para-fazer-replica-e",
    154: "o-numero-com-duas-casas-na-parte-decimal-mais-proximo-numero-de-medicos-por-mil-habitantes-no",
    155: "qual-deve-ser-reducao-percentual-da-quantidade-de-frango-para-que-o-atleta-alcance-seu-objetivo",
    156: "expressao-algebrica-que-representa-posicoes-pt-da-massa-m-ao-longo-tempo-no-grafico-e",
    157: "qual-regiao-foi-selecionada-para-o-investimento-da-construtora",
    158: "quantidade-de-combustivel-consumida-pelo-modelo-de-aeronave-b-em-relacao-modelo-de-aeronave",
    159: "nessa-parada-especifica-com-um-dos-grupos-reduzido-qual-foi-o-tempo-gasto-em-segundo-para-trocar",
    160: "nessas-condicoes-o-cliente-devera-comprar-saches-suplemento",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} da prova azul do 2º dia do ENEM 2021 (Descomplica)", DESC.format(s=s), "comentario")
for n in (151, 154):
    novo(f"ass{n}", f"Questão {n}, caderno azul do ENEM 2021, dia 2 (Plataforma Assaad)",
         f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2021-dia-2/", "comentario")
novo("qc152", "Questão do ENEM 2021 sobre as operações triângulo e estrela (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/323a6055-57", "comentario")
novo("profez153", "Réplica do castelo de Liechtenstein: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/matematica/um-parque-tematico-brasileiro-construiu-uma-replica-em-miniatura-do-castelo-de-liechtenstein-o-castelo-2", "comentario")
novo("agatha_escala", "Escala: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/basica/escala.php", "comentario")
novo("demog2020", "Demografia Médica no Brasil 2020 (Fiocruz/EPSJV)",
     "https://www.epsjv.fiocruz.br/sites/default/files/files/DemografiaMedica2020_9DEZ.pdf", "dados")
novo("agatha_porc", "Porcentagem I: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/simulados/porcentagem-1.php", "comentario")
novo("agatha_trig", "Funções trigonométricas: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/trigonometria/funcoes-trigonometricas.php", "comentario")
novo("qc156", "Questão do ENEM 2021 sobre a função da posição da mola (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/3237362e-57", "comentario")
novo("bv156", "Questão resolvida: funções trigonométricas, ENEM 2021 (Blog do Vestibular)",
     "https://www.blogdovestibular.com/questoes/questao-resolvida-funcoes-trigonometricas-enem-2021.html", "comentario")
novo("qc158", "Questão do ENEM 2021 sobre consumo das aeronaves A e B (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/3227969c-57", "comentario")
novo("qc159", "Questão do ENEM 2021 sobre a troca de pneus nos boxes (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/322b3582-57", "comentario")


def fontes(n, *extra):
    f = [DESC.format(s=SLUG[n])]
    if n in (151, 154):
        f.append(f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2021-dia-2/")
    return tuple(f) + extra


F = {
    "151": mc(
        "Um casal achou **105 apartamentos** de dois quartos à venda. O histograma de preços (em mil reais), por faixas de 100 mil, mostra: ]300,400]: 5; ]400,500]: 10; ]500,600]: 5; ]600,700]: 15; ]700,800]: 20; ]800,900]: 15; ]900,1 000]: 15; ]1 000,1 100]: 10; ]1 100,1 200]: 5; ]1 200,1 300]: 5. A corretora diz que cerca de 50% custam menos de 550 mil, mas o casal desconfiou.\n\nA pergunta: qual é o **menor preço p** tal que **pelo menos 50%** dos apartamentos custam menos que p?",
        "50% de 105 = **52,5** apartamentos. Some as faixas da esquerda para a direita (frequência acumulada):\n- até 400: 5\n- até 500: 15\n- até 600: 20\n- até 700: 35\n- até **800: 55** ← passou de 52,5\n\nO menor limite de faixa que garante pelo menos metade é **800 mil**. Resposta **C**.\n\n(De fato, abaixo de 550 mil há no máximo 20 apartamentos, menos de 20% do total: a propaganda não bate com o gráfico.)",
        {"A": "Até 600 mil há só 20 apartamentos (cerca de 19%), bem menos que a metade.",
         "B": "Até 700 mil há 35 apartamentos (cerca de 33%), ainda menos que 52,5.",
         "D": "Até 900 mil há 70 apartamentos (67%): passa da metade, mas 800 já bastava, e a pergunta pede o **menor** p.",
         "E": "Até 1 000 mil há 85 apartamentos: também passa da metade, mas não é o menor valor."},
        "\"Pelo menos 50%\" → some as barras da esquerda até passar da **metade do total**.",
        [rec("desc151", "correta", "Descomplica"), rec("ass151", "analise", "Plataforma Assaad")],
        [cl(MAT, EST, "representação e análise de dados", "Frequência acumulada em histograma"),
         cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Classe da mediana em dados agrupados")],
        "**Objetivo:** usar frequências acumuladas para localizar a mediana em dados agrupados.\n\n**O que facilita:** as alturas das barras são múltiplos de 5.\n\n**O que dificulta:** o enunciado é longo, e a informação dos 550 mil é distração; é preciso ler bem \"menor p\" e \"pelo menos 50%\".\n\n**Dados do INEP:** H26 (analisar informações em gráficos ou tabelas como recurso para construir argumentos); mediana.",
        "Faça a turma construir a tabela de frequência acumulada do histograma e marcar no gráfico onde está o 53º apartamento. Discuta propaganda enganosa com estatística.",
        "Portais de imóveis usam \"preço mediano\" para comparar bairros; um anúncio como o da corretora seria facilmente desmentido por quem sabe ler um histograma.",
        recp("desc151", "ass151"),
        fontes(151)),
    "152": mc(
        "Duas operações nos reais: **xΔy = x² + xy − y²** e **x * y = xy + x**. Um navio envia um valor de entrada b; o valor de saída é a **soma das duas maiores soluções** (em a) da equação **(aΔb) * (bΔa) = 0**. Para a mensagem \"ATENÇÃO!\", b = 1.\n\nA pergunta: que valor o navio receptor recebe? (Alternativas: A) √5; B) √3; C) √1; D) (−1 + √5)/2; E) (3 + √5)/2.)",
        "**1. Com b = 1:**\n- X = aΔ1 = a² + a − 1\n- Y = 1Δa = 1 + a − a²\n\n**2. Operação estrela:** X * Y = XY + X = **X(Y + 1)** = 0. Então X = 0 **ou** Y + 1 = 0.\n- X = 0: a² + a − 1 = 0 → a = (−1 ± √5)/2 ≈ 0,618 ou −1,618.\n- Y + 1 = 0: 2 + a − a² = 0 → a² − a − 2 = 0 → a = **2** ou −1.\n\n**3. Duas maiores soluções:** 2 e (−1 + √5)/2. Soma: 2 + (−1 + √5)/2 = **(3 + √5)/2** ≈ 2,618. Resposta **E**.\n\n(Conferido por dois caminhos: fatoração X(Y + 1) e cálculo numérico das quatro raízes.)",
        {"A": "√5 aparece se a operação estrela for usada como **produto simples** (X·Y = 0, esquecendo o \"+ x\"): as raízes de Y = 0 são (1 ± √5)/2, e as duas maiores, (1 + √5)/2 e (−1 + √5)/2, somam √5.",
         "B": "√3 não aparece em nenhuma das equações envolvidas; não encontramos um erro comum que leve a esse valor.",
         "C": "√1 = 1 é a soma das raízes de a² − a − 2 = 0 (2 + (−1)), como se só essa equação contasse.",
         "D": "(−1 + √5)/2 é apenas **uma** das soluções (a maior de X = 0); falta somar a solução 2."},
        "Na operação x * y = xy + x, **ponha x em evidência**: x(y + 1). Produto zero → um dos fatores é zero.",
        [rec("desc152", "correta", "Descomplica"), rec("qc152", "analise", "QConcursos")],
        [cl(MAT, ALG, "equações e inequações", "Equações do 2.º grau a partir de operações definidas"),
         cl(MAT, ALG, FUN, "Fatoração e produto nulo")],
        "**Objetivo:** aplicar operações definidas no enunciado e resolver equações do 2.º grau.\n\n**O que facilita:** com b = 1, as contas ficam pequenas.\n\n**O que dificulta:** a linguagem abstrata (operações inventadas) e a necessidade de perceber a fatoração X(Y + 1). Pelos dados do INEP, foi a questão mais difícil de Matemática desta prova (nota 1144). Tratar * como produto simples leva a √5 (A, conta conferida).\n\n**Dados do INEP:** H21 (resolver situação-problema cuja modelagem envolva conhecimentos algébricos); nível \"impossível\".\n\n**Fontes:** o gabarito oficial é E; os trechos de busca não mostraram com clareza a letra nas páginas de resolução, então a resolução foi refeita por dois caminhos.",
        "Crie com a turma operações inventadas (x ⊕ y = 2x + y, por exemplo) e peça cálculos simples antes de equações. O objetivo é perder o medo de símbolos novos: eles só dizem o que fazer com os números.",
        "A ideia de transformar mensagens em números e aplicar operações matemáticas é a base da criptografia usada em comunicações seguras, de navios a aplicativos de mensagem.",
        recp("desc152", "qc152"),
        fontes(152, "https://www.qconcursos.com/questoes-do-enem/questoes/323a6055-57")),
    "153": mc(
        "A ponte do castelo de Liechtenstein tem **38,4 m** de comprimento e **1,68 m** de largura. Na réplica, a ponte tem **160 cm** e **7 cm**.\n\nA pergunta: qual é a escala da réplica?",
        "Escala = medida da réplica ÷ medida real, **na mesma unidade**.\n\n- Comprimento: 38,4 m = 3 840 cm → 160 ÷ 3 840 = **1/24**.\n- Largura (conferência): 1,68 m = 168 cm → 7 ÷ 168 = **1/24**.\n\nEscala **1 : 24**. Resposta **C**.",
        {"A": "1 : 576 é 24² = 576: a razão entre **áreas**, não entre comprimentos.",
         "B": "1 : 240 é um erro de conversão de unidades (por um fator de 10), por exemplo usar 38,4 m como 38 400 cm.",
         "D": "1 : 4,2 aparece ao comparar 7 cm com 1,68 **sem converter** metros em centímetros (7 ÷ 1,68 ≈ 4,2), e ainda invertendo a ordem.",
         "E": "1 : 2,4 é também erro de unidade por um fator de 10 (por exemplo, 38,4 ÷ 16)."},
        "Escala: **converta tudo para a mesma unidade** antes de dividir. Escala de comprimento ≠ escala de área.",
        [rec("desc153", "correta", "Descomplica"), rec("agatha_escala", "analise", "Projeto Agatha"), rec("profez153", "A", "Profez")],
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Escala de maquete com conversão de unidades")],
        "**Objetivo:** calcular escala com conversão de unidades.\n\n**O que facilita:** a largura confirma o resultado do comprimento.\n\n**O que dificulta:** a conversão m → cm; erros de um fator 10 levam a B e E.\n\n**Dados do INEP:** H11 (utilizar a noção de escalas na leitura de representação de situação do cotidiano); mediana.",
        "Peça que os alunos meçam um objeto da sala e façam um desenho em escala 1:10 e 1:20. Depois comparem as áreas dos desenhos: a área cai 100 e 400 vezes, não 10 e 20.",
        "Parques temáticos e museus de miniaturas usam escalas como 1:24 ou 1:25; modelismo ferroviário tem escalas padronizadas (H0 é 1:87).",
        recp("desc153", "agatha_escala", "profez153"),
        fontes(153)),
    "154": mc(
        "Um quadro traz o número de médicos e a população brasileira (em milhares):\n- 1990: 219 000 médicos; 147 000 mil habitantes\n- 2000: 292 000; 170 000\n- 2010: 365 000; 191 000\n\nProjeção: de 2010 para 2020, a variação de cada grandeza será a **média** das variações 1990→2000 e 2000→2010.\n\nA pergunta: quantos médicos por mil habitantes haveria em 2020 (duas casas decimais)?",
        "**Médicos:** variações de 73 000 e 73 000 → média 73 000 → 2020: 365 000 + 73 000 = **438 000**.\n\n**População (em milhares):** variações de 23 000 e 21 000 → média 22 000 → 2020: 191 000 + 22 000 = **213 000 mil** = 213 milhões.\n\n**Médicos por mil habitantes:** 438 000 ÷ 213 000 (a população já está em milhares) ≈ **2,06**. Resposta **D**.",
        {"A": "0,17 é cerca de um décimo de 1,71 (valor da alternativa C); não encontramos um erro comum que leve exatamente a esse número, que é pequeno demais para a ordem de grandeza (centenas de milhares de médicos para centenas de milhões de pessoas).",
         "B": "0,49 é a razão **invertida**: 213 000 ÷ 438 000 ≈ 0,49 (milhares de habitantes por médico, não médicos por mil habitantes).",
         "C": "1,71 sai de dividir os médicos de **2010** (365 000) pela população **projetada** de 2020 (213 000).",
         "E": "3,32 é a razão entre as variações (73 000 ÷ 22 000), e não entre os totais de 2020."},
        "Projete cada grandeza separadamente; só no fim divida médicos por população. Cuidado com \"em milhar\" no cabeçalho.",
        [rec("desc154", "correta", "Descomplica"), rec("ass154", "analise", "Plataforma Assaad"), rec("demog2020", "dica", "Demografia Médica 2020")],
        [cl(MAT, NUM, "razões e proporções", "Taxa de médicos por mil habitantes"),
         cl(MAT, NUM, "sequências e progressões", "Projeção linear pela média das variações")],
        "**Objetivo:** fazer uma projeção simples e calcular uma taxa.\n\n**O que facilita:** a variação de médicos é constante (73 000).\n\n**O que dificulta:** a unidade \"em milhar\" da população e as várias etapas; os distratores B, C e E correspondem a erros conferidos.\n\n**Dados do INEP:** H24 (utilizar informações de gráficos/tabelas para fazer inferências); difícil.",
        "Peça aos alunos que pesquisem o número de médicos e a população do seu estado e calculem a taxa por mil habitantes. Compare com a média nacional e discuta a distribuição desigual.",
        "Segundo a Demografia Médica no Brasil 2020, o país tinha mais de 2 médicos por mil habitantes, mas com forte concentração nas capitais e no Sudeste.",
        recp("desc154", "ass154", "demog2020"),
        fontes(154)),
    "155": mc(
        "A refeição de um atleta custa **R$ 10,00**: 400 g de frango (R$ 12,50/kg), 600 g de batata-doce (R$ 5,00/kg) e uma hortaliça (R$ 2,00). O preço da batata-doce vai subir **50%**. O atleta quer manter o custo, a batata e a hortaliça, reduzindo o frango.\n\nA pergunta: de quantos por cento deve ser a redução do frango?",
        "**Hoje:** frango 0,4 × 12,50 = 5,00; batata 0,6 × 5,00 = 3,00; hortaliça 2,00. Total 10,00.\n\n**Depois:** batata a 7,50/kg → 0,6 × 7,50 = **4,50**. Sobra para o frango: 10 − 4,50 − 2 = **3,50**.\n\nQuantidade de frango: 3,50 ÷ 12,50 = 0,28 kg = **280 g**.\n\nRedução: (400 − 280) ÷ 400 = 120 ÷ 400 = **30%**. Resposta **C**.",
        {"A": "12,5 é o preço do quilo de frango, não uma porcentagem de redução.",
         "B": "28 vem de 0,28 kg (280 g), a **nova quantidade** de frango, e não da redução.",
         "D": "50% repete o aumento da batata, como se a redução do frango tivesse de ser igual.",
         "E": "70% é quanto **sobra** do frango (280 ÷ 400 = 0,70), não quanto foi reduzido."},
        "Calcule o **dinheiro que sobra** para o frango, depois a nova quantidade, e só então a porcentagem de redução sobre a quantidade antiga.",
        [rec("desc155", "correta", "Descomplica"), rec("agatha_porc", "analise", "Projeto Agatha")],
        [cl(MAT, NUM, "porcentagem e juros", "Aumento percentual e redução compensatória"),
         cl(MAT, NUM, "razões e proporções", "Preço por quilograma e quantidade")],
        "**Objetivo:** encadear cálculos de custo e porcentagem.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** várias etapas; os distratores B e E (28 e 70) aparecem no meio da conta certa (conferidos).\n\n**Dados do INEP:** H18 (avaliar a razoabilidade de um resultado numérico); mediana.",
        "Use um cupom fiscal real: simule o aumento de um item e peça que os alunos ajustem as quantidades dos outros para manter o total. Compare \"o que sobra\" com \"o que foi cortado\".",
        "A inflação de alimentos leva muitas famílias a trocar ou reduzir itens para manter o gasto; o IBGE acompanha essas variações no IPCA.",
        recp("desc155", "agatha_porc"),
        fontes(155)),
    "156": mc(
        "Uma massa presa a uma mola é solta a partir da posição **distendida** (abaixo do equilíbrio). O gráfico da posição P (cm) × tempo t (s) começa em **P = −3** em t = 0, sobe até **3** em t = π/2, volta a −3 em t = π, e assim por diante. O movimento é do tipo P(t) = ±A cos(ωt) ou ±A sen(ωt), com ω = 2π/T.\n\nA pergunta: qual expressão representa P(t)? (Alternativas: A) −3 cos(2t); B) −3 sen(2t); C) 3 cos(2t); D) −6 cos(2t); E) 6 sen(2t).)",
        "**Amplitude:** o gráfico oscila entre −3 e 3 → **A = 3**.\n\n**Período:** de um mínimo (t = 0) ao próximo (t = π) → T = π → ω = 2π/π = **2**.\n\n**Início:** em t = 0, P = −3 (o mínimo). Cosseno vale 1 em t = 0, então −3 cos(0) = −3 ✓. Seno valeria 0.\n\nP(t) = **−3 cos(2t)**. Resposta **A**.\n\nConferência: em t = π/2, −3 cos(π) = 3 ✓.",
        {"B": "−3 sen(2t) vale **0** em t = 0, mas o gráfico começa em −3.",
         "C": "3 cos(2t) começa em **+3**; o gráfico começa em −3 (a mola foi solta da posição distendida, para baixo).",
         "D": "−6 cos(2t) usa como amplitude a distância de pico a pico (6); a amplitude é a metade, 3.",
         "E": "6 sen(2t) erra a amplitude (6) e começa em 0."},
        "Para escolher entre seno e cosseno, olhe **t = 0**: cosseno começa no extremo, seno começa no zero. Amplitude é **metade** da distância entre máximo e mínimo.",
        [rec("desc156", "correta", "Descomplica"), rec("qc156", "analise", "QConcursos"), rec("agatha_trig", "dica", "Projeto Agatha")],
        [cl(MAT, ALG, "relações no ciclo trigonométrico e funções trigonométricas", "Função cosseno: amplitude, período e sinal"),
         cl("Física", "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Movimento harmônico simples de massa-mola")],
        "**Objetivo:** identificar amplitude, período e fase numa função trigonométrica.\n\n**O que facilita:** o gráfico tem marcas em múltiplos de π/2.\n\n**O que dificulta:** decidir entre seno e cosseno e o sinal; quem toma pico a pico como amplitude cai em D.\n\n**Dados do INEP:** H20 (interpretar gráfico cartesiano que represente relações entre grandezas); mediana.",
        "No GeoGebra, peça que os alunos variem A, ω e o sinal em P(t) = A cos(ωt) até o gráfico coincidir com o da questão. Depois pendure uma mola com peso e filme a oscilação.",
        "Amortecedores de carros, sismógrafos e relógios de pêndulo usam oscilações descritas por funções seno e cosseno.",
        recp("desc156", "qc156", "agatha_trig", "bv156"),
        fontes(156)),
    "157": mc(
        "Uma construtora quer investir na região que foi **destino do maior fluxo de famílias** (sem descontar as que saíram). A matriz A = [aᵢⱼ] dá, em dezenas, as famílias que se mudaram da região **i** para a região **j** (aᵢᵢ = 0):\n\n| | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|\n| 1 | 0 | 4 | 2 | 2 | 5 |\n| 2 | 0 | 0 | 6 | 2 | 3 |\n| 3 | 2 | 2 | 0 | 3 | 0 |\n| 4 | 1 | 0 | 2 | 0 | 4 |\n| 5 | 1 | 2 | 0 | 4 | 0 |\n\nA pergunta: qual região foi escolhida?",
        "A linha i diz **de onde** as famílias saíram; a coluna j diz **para onde** foram. O destino é a **coluna**: some cada coluna.\n- Coluna 1: 0 + 0 + 2 + 1 + 1 = 4\n- Coluna 2: 4 + 0 + 2 + 0 + 2 = 8\n- Coluna 3: 2 + 6 + 0 + 2 + 0 = 10\n- Coluna 4: 2 + 2 + 3 + 0 + 4 = 11\n- Coluna 5: 5 + 3 + 0 + 4 + 0 = **12**\n\nMaior chegada: **região 5**. Resposta **E**.",
        {"A": "A região 1 tem a maior soma de **linha** (13): é de onde mais famílias **saíram**, não para onde foram.",
         "B": "A região 2 recebeu 8 dezenas de famílias, menos que a 5.",
         "C": "A região 3 tem o **maior elemento isolado** da matriz (a₂₃ = 6), mas o total que recebeu é 10.",
         "D": "A região 4 recebeu 11, perto da 5, mas ainda menos."},
        "Em aᵢⱼ = \"de i para j\", **chegadas = soma da coluna j**; saídas = soma da linha i.",
        [rec("desc157", "correta", "Descomplica")],
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Leitura de matriz: soma de colunas como fluxo de chegada"),
         cl(MAT, EST, "representação e análise de dados", "Dados organizados em tabela de dupla entrada")],
        "**Objetivo:** interpretar o significado de linhas e colunas numa matriz.\n\n**O que facilita:** as somas são pequenas.\n\n**O que dificulta:** saber se o destino é a linha ou a coluna; somar linhas leva à região 1 (A, conferido).\n\n**Dados do INEP:** H4 (avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas); difícil.\n\n(Questão feita pela imagem da matriz; o texto do banco tem o subscrito de aᵢᵢ quebrado em linha separada, sem prejuízo do conteúdo.)",
        "Monte com a turma uma matriz de \"quem mandou mensagem para quem\" num grupo de cinco alunos e pergunte quem mais recebeu e quem mais enviou. Relacione com linhas e colunas.",
        "O IBGE estuda migrações internas com matrizes de origem e destino; elas mostram, por exemplo, quais regiões metropolitanas atraem mais moradores.",
        recp("desc157"),
        fontes(157)),
    "158": mc(
        "Num voo de 2 000 km, a aeronave A leva até **200 passageiros** e, lotada, consome **0,02 L por km por passageiro**. A aeronave B leva **10% mais passageiros** e consome **10% menos combustível por km e por passageiro**.\n\nA pergunta: lotada, quanto combustível B consome em relação a A?",
        "**A:** 200 × 0,02 × 2 000 = **8 000 L**.\n\n**B:** 220 passageiros × 0,018 L × 2 000 km = **7 920 L**.\n\n7 920 ÷ 8 000 = 0,99 → B consome **1% menos**. Resposta **B**.\n\nAtalho: 1,10 × 0,90 = 0,99.",
        {"A": "10% menor considera só a redução do consumo por passageiro e esquece que B leva **mais** passageiros.",
         "C": "\"Igual\" supõe que +10% e −10% se anulam; mas porcentagens se **multiplicam**: 1,1 × 0,9 = 0,99.",
         "D": "1% maior inverte o resultado: o produto 1,1 × 0,9 é **menor** que 1.",
         "E": "11% maior não corresponde a nenhuma combinação natural dos dados; não encontramos um erro comum que leve exatamente a esse valor."},
        "Aumentos e reduções percentuais sucessivos se **multiplicam** (fatores 1,1 e 0,9), não se somam.",
        [rec("desc158", "correta", "Descomplica"), rec("qc158", "analise", "QConcursos")],
        [cl(MAT, NUM, "porcentagem e juros", "Variações percentuais sucessivas (1,1 × 0,9)"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Consumo proporcional a passageiros e distância")],
        "**Objetivo:** compor variações percentuais.\n\n**O que facilita:** dá para calcular os litros diretamente.\n\n**O que dificulta:** a intuição de que +10% e −10% se cancelam leva a C.\n\n**Dados do INEP:** H16 (resolver situação-problema que envolva a variação de grandezas direta ou inversamente proporcionais); difícil.",
        "Pergunte: um produto sobe 10% e depois cai 10%; voltou ao preço original? Os alunos testam com R$ 100 e descobrem que fica R$ 99.",
        "Companhias aéreas renovam a frota buscando menor consumo por passageiro; a aviação responde por uma parcela crescente das emissões de CO₂ e a ANAC acompanha esses dados.",
        recp("desc158", "qc158"),
        fontes(158)),
    "159": mc(
        "Numa parada nos boxes, **4 grupos de 3 pessoas** trocam os 4 pneus ao mesmo tempo, em **4 s**. O tempo de um grupo é **inversamente proporcional** ao número de pessoas. Numa parada, um trabalhador passou mal e um grupo ficou com **2 pessoas**.\n\nA pergunta: quanto tempo levou a troca dos quatro pneus?",
        "Inversamente proporcional: tempo × pessoas = constante.\n\n3 pessoas × 4 s = 12 → com 2 pessoas: t = 12 ÷ 2 = **6 s**.\n\nOs outros três grupos terminam em 4 s, mas a troca só acaba quando **o último pneu** fica pronto: **6,0 s**. Resposta **A**.",
        {"B": "5,7 s não corresponde a nenhuma das contas naturais do problema; não encontramos um erro comum que leve exatamente a esse valor.",
         "C": "5,0 s seria somar 1 s pela pessoa a menos, como se a relação fosse aditiva. Não é o que diz \"inversamente proporcional\".",
         "D": "4,5 s é a **média** dos tempos dos quatro grupos ((4 + 4 + 4 + 6) ÷ 4). Mas o carro só sai quando todos terminam.",
         "E": "4,4 s sai de tratar as 11 pessoas como uma equipe única dividindo os 4 pneus: 4 × 12 ÷ 11 ≈ 4,36. Cada grupo trabalha só no seu pneu."},
        "Inversamente proporcional: **produto constante**. E tarefas em paralelo terminam quando a **mais lenta** termina.",
        [rec("desc159", "correta", "Descomplica"), rec("qc159", "analise", "QConcursos")],
        [cl(MAT, NUM, "relações de dependência entre grandezas", "Grandezas inversamente proporcionais"),
         cl(MAT, NUM, "razões e proporções", "Regra de três inversa")],
        "**Objetivo:** aplicar proporcionalidade inversa e interpretar o tempo total de tarefas paralelas.\n\n**O que facilita:** a conta é curta (12 ÷ 2).\n\n**O que dificulta:** perceber que o tempo total é o do grupo mais lento; a média (D) e a equipe única (E) são armadilhas (contas conferidas).\n\n**Dados do INEP:** H16 (resolver situação-problema com grandezas direta ou inversamente proporcionais); mediana.",
        "Simule em sala: quatro grupos montam um quebra-cabeça simples, um deles com menos gente. Cronometre e discuta por que o tempo do conjunto é o do grupo mais lento.",
        "Na Fórmula 1, as paradas nos boxes duram cerca de 2 a 3 segundos, com cerca de 20 mecânicos; qualquer falha num pneu atrasa o carro inteiro.",
        recp("desc159", "qc159"),
        fontes(159)),
    "160": mc(
        "Faltam na dieta de um cliente **800 mg** do mineral A, **1 000 mg** do B e **1 200 mg** do C. Ele vai comprar sachês de **um único** suplemento, gastando o mínimo, podendo exceder as quantidades. Suplementos (A, B, C em mg; preço por sachê):\n- I: 50, 100, 200; R$ 2,00\n- II: 800, 250, 200; R$ 3,00\n- III: 250, 1 000, 300; R$ 5,00\n- IV: 600, 500, 1 000; R$ 6,00\n- V: 400, 800, 1 200; R$ 8,00\n\nA pergunta: qual suplemento ele deve comprar?",
        "Para cada suplemento, o número de sachês é o **maior** entre os necessários para A, B e C:\n- I: 800/50 = 16; 1 000/100 = 10; 1 200/200 = 6 → **16 sachês** → R$ 32\n- II: 1; 4; 6 → **6** → R$ 18\n- III: 4 (250×4 = 1 000); 1; 4 → **4** → R$ 20\n- IV: 2 (1 200); 2 (1 000); 2 (2 000) → **2** → **R$ 12**\n- V: 2 (800); 2 (1 600); 1 → **2** → R$ 16\n\nMais barato: **IV**. Resposta **D**.",
        {"A": "O I tem o sachê mais barato (R$ 2), mas precisa de 16 sachês para o mineral A: R$ 32.",
         "B": "O II resolve o mineral A com um sachê, mas precisa de 6 para o C: R$ 18.",
         "C": "O III resolve o B com um sachê, mas precisa de 4 para A e C: R$ 20.",
         "E": "O V tem as maiores quantidades e precisa de só 2 sachês, mas cada um custa R$ 8: R$ 16, mais caro que o IV."},
        "Para cada opção, ache o mineral que exige **mais sachês** (arredondando para cima); esse número define o custo.",
        [rec("desc160", "correta", "Descomplica")],
        [cl(MAT, NUM, "divisibilidade", "Arredondamento para cima na divisão (número de sachês)"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de custos totais")],
        "**Objetivo:** organizar dados e otimizar custo com restrições.\n\n**O que facilita:** cada conta é uma divisão simples.\n\n**O que dificulta:** são 15 divisões; o preço unitário baixo (I e II) é armadilha.\n\n**Dados do INEP:** H17 (analisar informações envolvendo variação de grandezas como recurso para construir argumentação); fácil.",
        "Monte uma tabela no quadro (suplemento × mineral) e peça que os alunos preencham o número de sachês. Depois discuta: o mais barato por unidade nem sempre é o mais barato no total.",
        "A Anvisa regula suplementos alimentares e exige que o rótulo informe a quantidade de cada nutriente por porção; comparar \"custo por necessidade atendida\" é uma habilidade útil de consumidor.",
        recp("desc160"),
        fontes(160)),
}

salvar(PROVA, F)

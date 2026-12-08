#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 171 a 180."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
CAV = "comprimentos, áreas e volumes"
OPS = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/segundo-dia/{s}/"

# Endereços que apareceram nas buscas desta sessão (a Q180 não teve página do Descomplica nos resultados)
SLUG = {
    171: "nessas-condicoes-o-modelo-que-devera-ser-escolhido-tem-como-face-util-para-impressao-um",
    172: "os-trechos-percurso-nos-quais-esse-ciclista-se-mantem-dentro-de-sua-faixa-aerobica-ideal-para-o",
    173: "para-nao-ter-prejuizo-o-menor-numero-de-lavagens-diarias-que-o-lava-rapido-deve-efetuar-e",
    174: "de-acordo-com-informacoes-fornecidas-o-paciente-deve-comprar-os-medicamentos-da-seguinte-forma",
    175: "com-base-na-proposta-apresentada-quantas-figuras-geometricas-planas-de-cada-tipo-sao-formadas-pela",
    176: "quantos-anos-de-fundacao-essa-cidade-comemorara-em-2050",
    177: "considerando-informacoes-texto-o-resultado-da-adicao-912-sera-representado-na-base-binaria",
    178: "nas-condicoes-estabelecidas-o-valor-total-em-real-obtido-pelo-fazendeiro-com-venda-de-todos-os",
    179: "quantidade-de-fantasias-com-materiais-diferentes-que-podem-ser-produzidas-e-representada-pela-expr",
}
ASS = (173, 178, 179, 180)
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} da prova azul do 2º dia do ENEM 2021 (Descomplica)", DESC.format(s=s), "comentario")
for n in ASS:
    novo(f"ass{n}", f"Questão {n}, caderno azul do ENEM 2021, dia 2 (Plataforma Assaad)",
         f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2021-dia-2/", "comentario")
novo("agatha_ineq", "Inequação: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/basica/inequacao.php", "comentario")
novo("qc174", "Questão do ENEM 2021 sobre a compra de medicamentos em três farmácias (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/31f2b622-57", "comentario")
novo("profez175", "Brinquedo de hastes metálicas: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/matematica/muitos-brinquedos-que-frequentemente-sao-encontrados-em-pracas-e-parques-publicos-apresentam-formatos-de-figuras-2", "comentario")
novo("tm_romanos", "Exercícios de números romanos (Toda Matéria)", "https://www.todamateria.com.br/exercicios-de-numeros-romanos/", "artigo")
novo("qc176", "Questão do ENEM 2021 sobre o ano em algarismos romanos (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/31d58809-57", "comentario")
novo("agatha_bin", "Sistema binário ou de base 2: questões resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-vestibular/resolucao-matematica/aritmetica/sistema-binario-ou-de-base-2.php", "comentario")
novo("qc177", "Questão do ENEM 2021 sobre adição na base binária (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/31d871ab-57", "comentario")
novo("qc178", "Questão do ENEM 2021 sobre loteamento em hectares (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/31db7f5f-57", "comentario")


def fontes(n, *extra):
    f = []
    if n in SLUG:
        f.append(DESC.format(s=SLUG[n]))
    if n in ASS:
        f.append(f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2021-dia-2/")
    return tuple(f) + extra


F = {
    "171": mc(
        "Cartões imantados custam **R$ 0,01 por cm²**. Modelos: triângulo equilátero de lado 12 cm; quadrado de lado 8 cm; retângulo 11 cm × 8 cm; hexágono regular de lado 6 cm; círculo de diâmetro 10 cm. O dono paga **no máximo R$ 0,80** por cartão (ou seja, até 80 cm²) e quer a **maior área** dentro desse limite. Use π = 3 e √3 = 1,7.\n\nA pergunta: qual modelo ele escolhe?",
        "Áreas:\n- Triângulo: ℓ²√3/4 = 144 × 1,7 ÷ 4 = **61,2 cm²** (R$ 0,61)\n- Quadrado: 8² = **64 cm²** (R$ 0,64)\n- Retângulo: 11 × 8 = **88 cm²** (R$ 0,88) → passa do limite\n- Hexágono: 6 × (36 × 1,7 ÷ 4) = **91,8 cm²** (R$ 0,92) → passa do limite\n- Círculo: π·r² = 3 × 25 = **75 cm²** (R$ 0,75)\n\nDentro de 80 cm², a maior área é a do **círculo** (75). Resposta **E**.",
        {"A": "O triângulo cabe no orçamento (61,2 cm²), mas tem área menor que a do círculo e a do quadrado.",
         "B": "O quadrado (64 cm²) cabe no orçamento, mas o círculo tem área maior (75 cm²).",
         "C": "O retângulo tem 88 cm²: custaria R$ 0,88, acima do limite de R$ 0,80.",
         "D": "O hexágono tem a **maior área** de todas (91,8 cm²), mas custaria cerca de R$ 0,92, acima do limite."},
        "Primeiro elimine o que passa do **limite** (80 cm²); depois escolha a **maior área** entre os que sobram.",
        [rec("desc171", "correta", "Descomplica")],
        [cl(MAT, GEO, CAV, "Áreas de triângulo equilátero, hexágono regular e círculo"),
         cl(MAT, NUM, "desigualdades", "Restrição de custo máximo")],
        "**Objetivo:** calcular áreas de figuras planas e otimizar com restrição.\n\n**O que facilita:** as aproximações de π e √3 são dadas.\n\n**O que dificulta:** são cinco áreas, duas com fórmulas menos usadas (triângulo equilátero e hexágono); o hexágono (maior área) e o retângulo são armadilhas de quem esquece o limite.\n\n**Dados do INEP:** H13 (avaliar o resultado de uma medição na construção de um argumento consistente); mediana.\n\n**Fontes:** uma das resoluções consultadas (Plataforma Assaad) aparecia associada a outra letra no trecho de busca; seguimos o gabarito oficial (E), que confere com a conta.",
        "Recorte as cinco figuras em papel quadriculado com as medidas da questão e peça que os alunos estimem a área contando quadradinhos antes de calcular. Depois discuta por que o hexágono, mesmo com lado menor, tem a maior área.",
        "Gráficas cobram impressão por área; escolher o formato que aproveita melhor o orçamento é cálculo do dia a dia de quem faz material de divulgação.",
        recp("desc171"),
        fontes(171)),
    "172": mc(
        "Um ciclista de **61 anos** mediu a frequência cardíaca máxima em quatro trechos: leve no plano 90 bpm; forte no plano 120; subida moderada 130; subida forte 140. A faixa aeróbica ideal é de **65% a 85%** da **Fc máx. = 220 − idade**.\n\nA pergunta: em quais trechos ele fica dentro da faixa ideal?",
        "**Fc máx.:** 220 − 61 = **159 bpm**.\n\n**Faixa ideal:** 0,65 × 159 ≈ **103,4** até 0,85 × 159 ≈ **135,2** bpm.\n\n- Leve no plano (90): abaixo.\n- **Forte no plano (120): dentro.**\n- **Subida moderada (130): dentro.**\n- Subida forte (140): acima.\n\nResposta **D**.",
        {"A": "Inclui os quatro trechos, mas 90 bpm está abaixo de 103,4 e 140 bpm está acima de 135,2.",
         "B": "Inclui o trecho leve no plano (90 bpm), que fica abaixo do limite inferior.",
         "C": "Inclui a subida forte (140 bpm), que passa do limite superior.",
         "E": "Escolhe justamente os dois trechos que ficam **fora** da faixa."},
        "Calcule primeiro a Fc máx. e depois os **dois limites** (65% e 85%); compare cada trecho com o intervalo.",
        [rec("desc172", "correta", "Descomplica"), rec("agatha_ineq", "analise", "Projeto Agatha")],
        [cl(MAT, NUM, "porcentagem e juros", "Faixa percentual da frequência cardíaca máxima"),
         cl(MAT, NUM, "desigualdades", "Intervalo entre 65% e 85%")],
        "**Objetivo:** calcular porcentagens e verificar pertinência a um intervalo.\n\n**O que facilita:** contas diretas.\n\n**O que dificulta:** lembrar de usar a Fc máx. da idade (159), e não 220.\n\n**Dados do INEP:** H4 (avaliar a razoabilidade de um resultado numérico); fácil.",
        "Peça que os alunos calculem a própria faixa aeróbica, meçam a frequência após subir escadas e verifiquem se ficaram dentro dela. Comente que a fórmula 220 − idade é só uma estimativa.",
        "Relógios esportivos usam zonas de frequência cardíaca calculadas a partir de fórmulas como 220 − idade para orientar treinos de corrida e ciclismo.",
        recp("desc172", "agatha_ineq"),
        fontes(172)),
    "173": mc(
        "Um lava-rápido cobra **R$ 20** pela lavagem simples e **R$ 35** pela completa. Para não ter prejuízo, precisa faturar **pelo menos R$ 300 por dia**.\n\nA pergunta: qual é o **menor número** de lavagens diárias que garante isso?",
        "Para usar o menor número de lavagens, todas devem ser as **mais caras** (completas):\n\n35·n ≥ 300 → n ≥ 8,57…\n\nComo não existe fração de lavagem, n = **9** (9 × 35 = 315 ≥ 300; com 8, seriam só 280). Resposta **C**.",
        {"A": "6 aparece ao dividir 300 pelo preço de um \"par\" de lavagens (20 + 35 = 55 → 5,45, arredondado para 6) e contar cada par como uma lavagem. Seis lavagens completas dão só R$ 210.",
         "B": "8 é o resultado de 300 ÷ 35 **arredondado para baixo**: 8 × 35 = 280, menos que 300.",
         "D": "15 é o número necessário se todas forem **simples** (300 ÷ 20); atinge a meta, mas não é o mínimo.",
         "E": "20 aparece ao dividir 300 pela **diferença** de preço (35 − 20 = 15); atinge a meta com folga, mas não é o mínimo."},
        "Para **minimizar a quantidade**, use o item de **maior valor**; e arredonde **para cima** quando precisa atingir uma meta.",
        [rec("desc173", "correta", "Descomplica"), rec("ass173", "analise", "Plataforma Assaad")],
        [cl(MAT, ALG, "equações e inequações", "Inequação linear com solução inteira (arredondar para cima)"),
         cl(MAT, NUM, OPS, "Divisão com resto em problema de mínimo")],
        "**Objetivo:** resolver inequação com solução inteira.\n\n**O que facilita:** basta testar a lavagem mais cara.\n\n**O que dificulta:** arredondar para baixo (B) é o erro mais comum.\n\n**Dados do INEP:** H4 (avaliar a razoabilidade de um resultado numérico); fácil.",
        "Proponha problemas de \"quantos ônibus de 40 lugares para 130 alunos?\" para treinar o arredondamento para cima. Discuta quando se arredonda para baixo (quantos kits completos dá para montar?).",
        "Pequenos negócios calculam o ponto de equilíbrio (receita mínima para cobrir custos) exatamente assim; o Sebrae oferece ferramentas para esse cálculo.",
        recp("desc173", "ass173"),
        fontes(173)),
    "174": mc(
        "Preços (X, Y, Z): Farmácia 1: 45, 40, 50; Farmácia 2: 50, 50, 40; Farmácia 3: 65, 45, 35. Descontos: na **Farmácia 2**, comprando **X e Y**, 20% nos dois (Z sem desconto); na **Farmácia 3**, comprando **os três**, 20% no total.\n\nA pergunta: como o paciente gasta menos?",
        "Calcule cada opção:\n- A) Tudo na F1: 45 + 40 + 50 = 135\n- B) X e Y na F1 + Z na F3: 85 + 35 = 120\n- **C) X e Y na F2 (com 20%) + Z na F3: 0,8 × 100 + 35 = 80 + 35 = 115**\n- D) X na F2 + Y e Z na F3: 50 + 45 + 35 = 130 (sem desconto: X sozinho na F2 e só dois itens na F3)\n- E) Tudo na F3 (com 20%): 0,8 × 145 = 116\n\nMenor gasto: **R$ 115**. Resposta **C**.",
        {"A": "Comprar tudo na Farmácia 1 custa R$ 135, sem nenhum desconto.",
         "B": "X e Y na F1 + Z na F3 custa R$ 120: a F1 tem os menores preços de X e Y sem desconto, mas a F2 com desconto sai mais barata (80 contra 85).",
         "D": "Separar X e Y perde o desconto da F2, e comprar só dois itens na F3 perde o desconto dela: R$ 130.",
         "E": "Tudo na F3 com 20% dá R$ 116, **apenas R$ 1** a mais que a melhor opção; é a armadilha mais forte."},
        "Liste **todas** as combinações das alternativas e aplique o desconto só quando a condição for cumprida.",
        [rec("desc174", "correta", "Descomplica"), rec("qc174", "analise", "QConcursos")],
        [cl(MAT, NUM, "porcentagem e juros", "Desconto percentual condicionado"),
         cl(MAT, NUM, OPS, "Comparação de custos totais")],
        "**Objetivo:** comparar custos com descontos condicionais.\n\n**O que facilita:** as alternativas já listam as combinações.\n\n**O que dificulta:** a diferença entre C (115) e E (116) é de R$ 1; quem não calcula tudo erra.\n\n**Dados do INEP:** H5 (avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos); fácil.",
        "Traga folhetos de farmácias ou supermercados com promoções do tipo \"leve 3, pague 2\" e peça que os alunos montem a compra mais barata de uma lista. Discuta o tempo e o deslocamento como custos escondidos.",
        "O Programa Farmácia Popular e as diferenças de preço entre redes fazem a comparação de orçamentos valer a pena; a CMED (Anvisa) define o preço máximo de cada medicamento.",
        recp("desc174", "qc174"),
        fontes(174)),
    "175": mc(
        "Um brinquedo é feito só de hastes metálicas: um **cubo grande** (externo), um **cubo pequeno** (interno) e **8 hastes** ligando cada vértice do cubo grande ao vértice correspondente do pequeno. Hastes de mesma tonalidade e espessura são congruentes.\n\nA pergunta: quantas figuras planas de cada tipo as hastes formam?",
        "**Quadrados:** as faces dos dois cubos: 6 + 6 = **12 quadrados**.\n\n**Trapézios:** cada aresta do cubo grande, a aresta correspondente do cubo pequeno (paralela e menor) e as duas hastes de ligação (iguais) formam um **trapézio isósceles**. Há uma para cada aresta do cubo: **12 trapézios isósceles**.\n\nResposta **A**.",
        {"B": "24 trapézios conta cada trapézio duas vezes (por exemplo, uma vez por face de cada cubo que o toca).",
         "C": "As figuras laterais têm um par de lados paralelos de **tamanhos diferentes** (aresta grande e aresta pequena): são trapézios, não paralelogramos.",
         "D": "8 trapézios parece contar pelo número de **vértices** (8 hastes de ligação), mas os trapézios correspondem às 12 **arestas**.",
         "E": "As hastes de ligação são congruentes, então os trapézios são **isósceles**, não escalenos; e as faces dos cubos são quadrados."},
        "Conte por **arestas**: cada aresta do cubo externo gera um trapézio com a aresta correspondente do cubo interno.",
        [rec("desc175", "correta", "Descomplica"), rec("profez175", "analise", "Profez")],
        [cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Contagem de quadriláteros numa estrutura de dois cubos"),
         cl(MAT, GEO, "posições de retas", "Lados paralelos e trapézio isósceles")],
        "**Objetivo:** identificar e contar figuras planas numa estrutura espacial.\n\n**O que facilita:** a figura é clara e o cubo tem 12 arestas e 6 faces.\n\n**O que dificulta:** organizar a contagem para não repetir nem esquecer; classificar o quadrilátero lateral.\n\n**Dados do INEP:** H7 (identificar características de figuras planas ou espaciais); mediana.\n\n(Questão feita pela imagem da estrutura.)",
        "Monte a estrutura com canudos e massinha (cubo de canudos inteiros dentro de cubo de canudos cortados). Peça que os alunos pintem cada trapézio de uma cor e contem.",
        "A figura lembra um hipercubo (tesserato) projetado no espaço, objeto usado em matemática e em obras de arte para representar a quarta dimensão.",
        recp("desc175", "profez175"),
        fontes(175)),
    "176": mc(
        "Regras dos algarismos romanos: I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1 000; letra menor **à esquerda** de uma maior **subtrai**; à direita **soma**. Uma placa indica a fundação de uma cidade: **MCDLXIX**.\n\nA pergunta: quantos anos a cidade completará em 2050?",
        "Separe em blocos:\n- M = 1 000\n- CD = 500 − 100 = **400**\n- LX = 50 + 10 = **60**\n- IX = 10 − 1 = **9**\n\nAno: 1 000 + 400 + 60 + 9 = **1469**.\n\n2050 − 1469 = **581 anos**. Resposta **D**.",
        {"A": "379 sai de dois erros juntos: ler CD como 600 (somando) e IX como 11 → 1671; 2050 − 1671 = 379.",
         "B": "381 sai de ler CD como **600** (C + D) → 1669; 2050 − 1669 = 381.",
         "C": "579 sai de ler IX como **11** (somando) → 1471; 2050 − 1471 = 579.",
         "E": "601 corresponde a 1449, que seria MCDXLIX (XL = 40); é o que se obtém ao ler LX como 40."},
        "Leia o número romano em **blocos**: quando uma letra menor vem antes de uma maior, o par vale a **diferença**.",
        [rec("desc176", "correta", "Descomplica"), rec("qc176", "analise", "QConcursos"), rec("tm_romanos", "dica", "Toda Matéria")],
        [cl(MAT, NUM, OPS, "Sistema de numeração romano e subtração de anos")],
        "**Objetivo:** converter número romano e calcular uma diferença.\n\n**O que facilita:** as regras são dadas no texto.\n\n**O que dificulta:** a ordem CD (e não DC) e o IX; cada distrator corresponde a um erro de leitura conferido.\n\n**Dados do INEP:** H1 (reconhecer, no contexto social, diferentes significados e representações dos números); fácil.",
        "Peça que os alunos escrevam o ano de nascimento e o ano atual em romanos e calculem a idade. Mostre relógios, capítulos de livros e nomes de papas/reis como usos atuais.",
        "Algarismos romanos ainda aparecem em créditos de filmes, mostradores de relógios, séculos e em eventos como o Super Bowl, que é numerado assim.",
        recp("desc176", "qc176", "tm_romanos"),
        fontes(176)),
    "177": mc(
        "Na base binária só existem os algarismos 0 e 1: 9 = **1001** e 12 = **1100**. A soma segue a regra: 0 + 0 = 0; 0 + 1 = 1; 1 + 1 = **10** (fica 0 e \"vai um\"). Exemplo: 10 + 10 = 100.\n\nA pergunta: como se escreve 9 + 12 em binário?",
        "Caminho 1 (decimal): 9 + 12 = **21** = 16 + 4 + 1 = 1·2⁴ + 0·2³ + 1·2² + 0·2¹ + 1·2⁰ = **10101**.\n\nCaminho 2 (soma binária):\n  1001\n+ 1100\n= 10101 (na última coluna da esquerda, 1 + 1 = 10).\n\nResposta **D**.",
        {"A": "101 aparece ao somar coluna a coluna e **descartar o vai-um** (1 + 1 = 0): 1001 + 1100 → 0101.",
         "B": "1101 aparece ao tratar 1 + 1 como **1** (como um \"ou\" lógico): é 13, não 21.",
         "C": "1111 vale 15 em decimal; não encontramos um erro comum que leve exatamente a esse resultado.",
         "E": "11001 vale 25 em decimal; não encontramos um erro comum que leve exatamente a esse resultado."},
        "Em binário, **1 + 1 = 10**: escreve 0 e vai 1. Para conferir, converta a resposta de volta para decimal.",
        [rec("desc177", "correta", "Descomplica"), rec("qc177", "analise", "QConcursos"), rec("agatha_bin", "dica", "Projeto Agatha")],
        [cl(MAT, NUM, OPS, "Adição no sistema binário"),
         cl(MAT, NUM, "sequências e progressões", "Potências de 2 na representação binária")],
        "**Objetivo:** operar no sistema binário seguindo um algoritmo dado.\n\n**O que facilita:** dá para converter 21 direto.\n\n**O que dificulta:** quem esquece o \"vai um\" chega a 101 (A, conferido).\n\n**Dados do INEP:** H1 (reconhecer diferentes significados e representações dos números); fácil.",
        "Use cartões com bolinhas (1, 2, 4, 8, 16) virados para cima ou para baixo para representar números em binário. Os alunos montam 9, 12 e 21 e veem a soma acontecer.",
        "Todo dado num computador ou celular é guardado em bits (0 e 1); somas binárias como a da questão são feitas bilhões de vezes por segundo nos processadores.",
        recp("desc177", "qc177", "agatha_bin"),
        fontes(177)),
    "178": mc(
        "Um hectare (ha) = **10 000 m²**. Um fazendeiro lotea **3 ha**: **0,9 ha** vira ruas e calçadas e o resto é dividido em terrenos de **300 m²**. Os **20 primeiros** saem por **R$ 20 000** cada; os demais, por **R$ 30 000**.\n\nA pergunta: quanto ele arrecada vendendo todos?",
        "**Área dos terrenos:** 3 − 0,9 = 2,1 ha = **21 000 m²**.\n\n**Número de terrenos:** 21 000 ÷ 300 = **70**.\n\n**Receita:** 20 × 20 000 + 50 × 30 000 = 400 000 + 1 500 000 = **R$ 1 900 000**. Resposta **C**.",
        {"A": "700 000 sai de usar os **0,9 ha** como área dos terrenos (9 000 ÷ 300 = 30 lotes: 20 × 20 000 + 10 × 30 000).",
         "B": "1 600 000 corresponderia a 60 terrenos; não encontramos um erro comum que leve exatamente a esse número de lotes.",
         "D": "2 200 000 corresponderia a 80 terrenos; não encontramos um erro comum que leve exatamente a esse número.",
         "E": "2 800 000 sai de **não descontar as ruas**: 30 000 ÷ 300 = 100 lotes (20 × 20 000 + 80 × 30 000)."},
        "Converta hectares em m² (× 10 000), **desconte** a área que não vira lote e só então divida pela área de cada terreno.",
        [rec("desc178", "correta", "Descomplica"), rec("ass178", "analise", "Plataforma Assaad"), rec("qc178", "E", "QConcursos")],
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Conversão de hectare para metro quadrado"),
         cl(MAT, NUM, OPS, "Receita com dois preços (promocional e normal)")],
        "**Objetivo:** converter unidades de área e calcular receita por etapas.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** esquecer de descontar as ruas (E) ou trocar a área dos lotes pela das ruas (A); contas conferidas.\n\n**Dados do INEP:** H3 (resolver situação-problema envolvendo conhecimentos numéricos); fácil.",
        "Use a quadra da escola para estimar quantos m² ela tem e quantas quadras cabem num hectare. Depois simule um loteamento no papel quadriculado, reservando área para ruas.",
        "A Lei 6.766/1979 regula o parcelamento do solo urbano no Brasil e exige que parte da área seja destinada a ruas, praças e equipamentos públicos.",
        recp("desc178", "ass178", "qc178"),
        fontes(178)),
    "179": mc(
        "Uma fantasia usa **2 tecidos diferentes** e **5 pedras ornamentais distintas**, escolhidos entre **6 tecidos** e **15 pedras**.\n\nA pergunta: que expressão dá o número de fantasias diferentes? (A) 6!/(4!·2!) · 15!/(10!·5!); B) 6!/(4!·2!) + 15!/(10!·5!); C) 6!/2! + 15!/5!; D) 6!/2! · 15!/5!; E) 21!/(7!·14!).)",
        "A ordem de escolha não importa (os mesmos tecidos e pedras formam a mesma fantasia): use **combinações**.\n- Tecidos: C(6, 2) = 6!/(4!·2!)\n- Pedras: C(15, 5) = 15!/(10!·5!)\n\nCada fantasia precisa dos **dois** (tecidos **e** pedras): pelo princípio multiplicativo, **multiplica**:\n\nC(6,2) · C(15,5) = **6!/(4!·2!) · 15!/(10!·5!)**. Resposta **A**.",
        {"B": "**Soma** as combinações; isso contaria escolher tecidos **ou** pedras, mas a fantasia usa os dois ao mesmo tempo.",
         "C": "Usa 6!/2! e 15!/5!, que não são nem combinações nem arranjos dessas escolhas (falta dividir por 4! e 10!), e ainda soma.",
         "D": "Multiplica corretamente, mas 6!/2! e 15!/5! não contam as escolhas certas (faltam os fatores 4! e 10!).",
         "E": "21!/(7!·14!) escolhe 7 itens entre 21 misturando tecidos e pedras; permitiria, por exemplo, 7 pedras e nenhum tecido."},
        "Ordem não importa → **combinação**. Escolhas que acontecem **juntas** → **multiplica**.",
        [rec("desc179", "correta", "Descomplica"), rec("ass179", "analise", "Plataforma Assaad")],
        [cl(MAT, NUM, "princípios de contagem", "Produto de combinações (princípio multiplicativo)")],
        "**Objetivo:** usar combinações e o princípio multiplicativo.\n\n**O que facilita:** as alternativas mostram as fórmulas prontas.\n\n**O que dificulta:** decidir entre soma e produto e reconhecer a forma n!/(p!(n − p)!).\n\n**Dados do INEP:** H2 (identificar padrões numéricos ou princípios de contagem); mediana.\n\n**Dado do banco:** no texto extraído, a alternativa E aparece corrompida (\"_2_1_!_ 7!14!\"); a ficha a lê como 21!/(7!·14!), forma compatível com os caracteres e com a alternativa \"juntar tudo\".",
        "Faça a turma montar \"lanches\" com 2 de 4 molhos e 1 de 3 pães, listando todos à mão. Compare a lista com C(4,2) × C(3,1) = 18 e com a soma 6 + 3 = 9.",
        "Fantasias de carnaval e figurinos de escolas de samba combinam tecidos e adereços; a contagem de combinações ajuda a planejar a variedade com materiais limitados.",
        recp("desc179", "ass179"),
        fontes(179)),
    "180": mc(
        "Uma escola escolhe entre dois laboratórios, usados sempre na capacidade total:\n- **Tipo A:** 100 usuários; custo de **180 mil**; manutenção de **60 mil por ano**.\n- **Tipo B:** 80 usuários; custo de **120 mil**; manutenção de **16 mil por ano**.\n\nA pergunta: em 4 anos, quanto a escola economiza **por usuário** escolhendo B em vez de A?",
        "**Custo em 4 anos:**\n- A: 180 + 4 × 60 = **420 mil** → por usuário: 420 ÷ 100 = **4,20 mil**\n- B: 120 + 4 × 16 = **184 mil** → por usuário: 184 ÷ 80 = **2,30 mil**\n\n**Economia por usuário:** 4,20 − 2,30 = **1,90 mil reais**. Resposta **B**.",
        {"A": "1,31 mil sai de dividir a diferença total (420 − 184 = 236 mil) pela **soma** dos usuários dos dois laboratórios (180).",
         "C": "2,30 mil é o custo **por usuário do tipo B**, não a economia.",
         "D": "2,36 mil sai de dividir a diferença total (236 mil) pelos 100 usuários do tipo A, como se os dois atendessem o mesmo número de pessoas.",
         "E": "2,95 mil sai de dividir a diferença total (236 mil) pelos 80 usuários do tipo B."},
        "Quando as capacidades são diferentes, compare o **custo por usuário** de cada opção e só depois subtraia.",
        [rec("ass180", "correta", "Plataforma Assaad")],
        [cl(MAT, NUM, "razões e proporções", "Custo por usuário em comparação de projetos"),
         cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Custo total = fixo + manutenção × anos")],
        "**Objetivo:** comparar custos totais normalizados por usuário.\n\n**O que facilita:** contas inteiras.\n\n**O que dificulta:** a ordem das operações: dividir antes de subtrair. Os distratores A, D e E dividem a diferença total por bases erradas (contas conferidas).\n\n**Dados do INEP:** H3 (resolver situação-problema envolvendo conhecimentos numéricos); mediana.\n\n**Fontes:** a página do Descomplica desta questão não apareceu nas buscas; a resolução publicada consultada foi a da Plataforma Assaad.",
        "Compare dois planos de celular com franquias diferentes calculando o custo por GB, ou dois tamanhos de embalagem pelo preço por quilo. A ideia de normalizar é a mesma.",
        "Gestores públicos comparam projetos pelo custo por aluno atendido; o Censo Escolar e o FNDE divulgam dados que permitem esse tipo de conta.",
        recp("ass180"),
        fontes(180)),
}

salvar(PROVA, F)

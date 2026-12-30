#!/usr/bin/env python3
"""ENEM 2011, 2ª aplicação, 2º dia (caderno 6): fichas das questões 141 a 150 (Matemática)."""
from base import cl, mc, salvar
from r2011rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 30/12/2026 (finais da lista docs/status/listas/descomplica_2011rea_D2.txt).
# Em 9 delas a frase "A resposta correta da questão N ... é a alternativa X" traz a mesma letra do banco.
# Q149: o Descomplica marca A, mas a conta (1 ha = 100 ares = 10 000 m²) dá E, a letra do banco. O link não entra
# na ficha, porque ela o apresentaria como resolução que chega à resposta correta.
registrar("141", "os-alunos-da-3a-serie-ensino-medio-da-escola-z-fizeram-dois-simulados-de-matematica-cada-um-com/")
registrar("142", "atualmente-existem-muitos-aplicativos-de-fazendas-virtuais-que-apesar-de-criticas-possuem/")
registrar("143", "um-programador-visual-deseja-modificar-uma-imagem-aumentando-seu-comprimento-e-mantendo-sua-largura/")
registrar("144", "figura-que-segue-e-formada-por-5-quadrados-congruentes-cuja-medida-lado-e-l-e-um-quadrado-abc/")
registrar("145", "pedro-ganhou-r-360-00000-em-uma-loteria-federal-e-resolveu-dividir-integralmente-o-premio-entre/")
registrar("146", "uma-empresa-responsavel-por-produzir-arranjos-de-parafina-recebeu-uma-encomenda-de-arranjos-em-forma/")
registrar("147", "por-falta-de-tratamentos-simples-mais-de-1-bilhao-de-pessoas-pobres-no-mundo-acordam-doentes-todos/")
registrar("148", "uma-agencia-de-viagens-de-sao-paulo-sp-esta-organizando-um-pacote-turistico-com-destino-cidade/")
registrar("150", "em-uma-sala-de-aula-tres-alunos-resolveram-fazer-uma-brincadeira-de-medicao-cada-um-escolheu/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
AG = "Conhecimentos algébricos/geométricos"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
RAZ = "razões e proporções"
PORC = "porcentagem e juros"
DEP = "relações de dependência entre grandezas"
SEQ = "sequências e progressões"
MEDIAS = "medidas de tendência central (médias, moda e mediana)"
DADOS = "representação e análise de dados"
FIG = "características das figuras geométricas planas e espaciais"
ESC = "grandezas, unidades de medida e escalas"
AREAS = "comprimentos, áreas e volumes"
SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "141": mc(
        "Os alunos de uma turma fizeram dois simulados de matemática, cada um com 8 questões de 0,5 ponto. O quadro mostra o percentual de alunos que acertaram cada questão:\n\n| | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 |\n|---|---|---|---|---|---|---|---|---|\n| Simulado A | 60% | 50% | 80% | 30% | 20% | 60% | 30% | 10% |\n| Simulado B | 80% | 30% | 60% | 30% | 40% | 90% | 10% | 10% |\n\nO número de alunos foi o mesmo nos dois simulados.\n\nA pergunta: qual é, aproximadamente, a média geral da turma, considerando as notas dos dois simulados?",
        "Se 60% dos alunos acertam uma questão de 0,5 ponto, ela contribui com 0,6 × 0,5 = 0,3 ponto na média. Então a média de cada simulado é 0,5 × (soma das porcentagens):\n- Simulado A: 60 + 50 + 80 + 30 + 20 + 60 + 30 + 10 = 340% → 3,4 × 0,5 = **1,70**;\n- Simulado B: 80 + 30 + 60 + 30 + 40 + 90 + 10 + 10 = 350% → 3,5 × 0,5 = **1,75**.\n\nMédia geral = (1,70 + 1,75) ÷ 2 ≈ **1,7**. Resposta **E**.",
        {"A": SEM_CONTA,
         "B": SEM_CONTA,
         "C": "É a soma das médias dos dois simulados (1,70 + 1,75 = 3,45), e não a média entre eles.",
         "D": SEM_CONTA},
        "Uma questão de 0,5 ponto acertada por 60% da turma vale quanto, em média, por aluno? Faça isso para todas e some.",
        recs("141"),
        [cl(MAT, EST, MEDIAS, "Média a partir de percentuais de acerto"),
         cl(MAT, NUM, PORC, "Porcentagem de um valor")],
        prof("141",
             "calcular a média da turma a partir dos percentuais de acerto de cada questão.",
             "os percentuais são números redondos.",
             "o aluno precisa perceber que a média de cada simulado é a soma dos percentuais vezes 0,5 ponto; somar as duas médias leva a C.",
             "A H27 pede calcular medidas de tendência central ou de dispersão de um conjunto de dados expressos em uma tabela de frequências de dados agrupados (não em classes) ou em gráficos; aqui o passo decisivo é transformar cada percentual de acerto em pontos médios por aluno."),
        "Peça que os alunos calculem a média de uma prova da turma pelos percentuais de acerto de cada questão e comparem com a média das notas individuais.",
        "Escolas usam relatórios com o percentual de acerto por questão para saber quais conteúdos precisam ser retomados.",
        recsp("141"),
        fontes("141")),
    "142": mc(
        "Num aplicativo de fazenda virtual, o usuário precisa de 1 000 pontos para atingir o nível 1. Acumulando mais 1 200 pontos, atinge o nível 2; mais 1 400, o nível 3, e assim por diante, sempre com esse padrão.\n\nA pergunta: quantos pontos acumulou um usuário que está no nível 15?",
        "Os pontos de cada nível formam uma progressão aritmética: 1 000, 1 200, 1 400, ..., com razão 200. O 15º termo é 1 000 + 14 × 200 = 3 800.\n\nTotal acumulado = (1 000 + 3 800) × 15 ÷ 2 = 4 800 × 7,5 = **36 000 pontos**. Resposta **E**.",
        {"A": "É 3 800: só os pontos necessários para passar do nível 14 ao 15, e não o total acumulado.",
         "B": SEM_CONTA,
         "C": "É 36 000 − 3 800 = 32 200: o total acumulado até o nível 14.",
         "D": SEM_CONTA},
        "Escreva os pontos de cada nível: 1 000, 1 200, 1 400... Quanto vale o 15º? Depois some todos.",
        recs("142"),
        [cl(MAT, NUM, SEQ, "Soma de progressão aritmética"),
         cl(MAT, NUM, SEQ, "Termo geral da progressão aritmética")],
        prof("142",
             "achar o 15º termo de uma progressão aritmética e somar os 15 primeiros termos.",
             "o padrão de crescimento (mais 200 a cada nível) é dado no texto.",
             "o aluno precisa distinguir os pontos de um nível (A) do total acumulado; errar a contagem de termos leva a C.",
             "A H2 pede identificar padrões numéricos ou princípios de contagem; aqui o passo decisivo é reconhecer a progressão aritmética e somar seus termos."),
        "Peça que os alunos montem uma tabela com os pontos de cada nível até o 15 e confiram a soma com a fórmula.",
        "Muitos jogos e aplicativos usam níveis que exigem cada vez mais pontos para manter o usuário jogando.",
        recsp("142"),
        fontes("142")),
    "143": mc(
        "Um programador visual quer aumentar o comprimento (horizontal) de uma imagem, mantendo a largura (vertical). Na figura 1 (original), o segmento A₁B₁ do contorno da boca está na reta r₁, que passa por A₁(1, 2) e B₁(2, 1). Na figura 2, com o comprimento dobrado, ele virou A₂B₂, na reta r₂, que passa por A₂(2, 2) e B₂(4, 1). Se o comprimento for multiplicado por um inteiro positivo n, o segmento ficará na reta rₙ.\n\nA pergunta: qual equação descreve rₙ no plano cartesiano?",
        "A reta r₁ passa por (1, 2) e (2, 1): x + y = 3.\n\nMultiplicar o comprimento por n leva cada ponto (x, y) para (n·x, y). Então um ponto (X, Y) da nova reta veio de (X/n, Y), que estava em r₁:\n\nX/n + Y = 3 → **X + nY = 3n**.\n\nConferindo com n = 2: x + 2y = 6 passa por A₂(2, 2) e B₂(4, 1). Resposta **A**.",
        {"B": SEM_CONTA,
         "C": SEM_CONTA,
         "D": "É x + y = 3 com os dois lados multiplicados por n: continua sendo a reta r₁, sem a transformação.",
         "E": "É x + 2y = 6 (a reta r₂) com os dois lados multiplicados por n: continua sendo a reta da figura 2, qualquer que seja n."},
        "Ache a equação de r₁ com os pontos A₁ e B₁. Se o x de cada ponto é multiplicado por n, o que muda na equação?",
        recs("143"),
        [cl(MAT, AG, "retas", "Equação da reta por dois pontos"),
         cl(MAT, ALG, "gráficos e funções", "Transformação de figura no plano cartesiano")],
        prof("143",
             "obter a equação da reta transformada quando a coordenada x é multiplicada por n.",
             "a figura 2 permite conferir o caso n = 2.",
             "o aluno precisa generalizar a transformação; D e E multiplicam a equação inteira por n, o que não muda a reta.",
             "A H19 pede identificar representações algébricas que expressem a relação entre grandezas; aqui o passo decisivo é trocar x por x/n na equação de r₁."),
        "Peça que os alunos desenhem a figura 1 em papel quadriculado, multipliquem as coordenadas x por 3 e confiram a equação x + 3y = 9.",
        "Programas de edição de imagem esticam fotos multiplicando as coordenadas de cada ponto, como na questão.",
        recsp("143"),
        fontes("143")),
    "144": mc(
        "Uma figura é formada por 5 quadrados iguais, de lado L, em forma de cruz (um no centro e um de cada lado). O quadrado ABCD tem cada vértice num vértice de um dos quatro quadrados externos.\n\nA pergunta: a área do quadrado ABCD é equivalente à de um retângulo de que lados?",
        "Coloque o quadrado central com vértices em (0, 0) e (L, L). Os vértices do quadrado ABCD ficam em A(L, 2L), B(−L, L), C(0, −L) e D(2L, 0).\n\nO lado AB vai de B a A: 2L na horizontal e L na vertical. Pelo teorema de Pitágoras, AB² = (2L)² + L² = 5L².\n\nA área de ABCD é o lado ao quadrado: **5L²**, a mesma de um retângulo de lados **5L e 1L**. Resposta **E**.",
        {"A": "Esse retângulo tem área 6L², e não 5L².",
         "B": "Esse retângulo tem área 3L², e não 5L².",
         "C": "Esse retângulo tem área 9L², e não 5L².",
         "D": "Esse retângulo tem área 4L², e não 5L²."},
        "Cada lado de ABCD é a diagonal de um retângulo de 2L por L. Quanto mede esse lado ao quadrado?",
        recs("144"),
        [cl(MAT, GEO, AREAS, "Área de quadrado inclinado"),
         cl(MAT, GEO, "relações métricas nos triângulos", "Teorema de Pitágoras")],
        prof("144",
             "calcular a área do quadrado inclinado usando o teorema de Pitágoras ou a decomposição da figura.",
             "a malha de quadrados ajuda a ver os catetos 2L e L.",
             "o aluno precisa enxergar o lado de ABCD como hipotenusa; quem tenta contar quadrados inteiros se perde nas partes recortadas.",
             "A H7 pede identificar características de figuras planas ou espaciais; aqui o passo decisivo é reconhecer o triângulo retângulo de catetos 2L e L em cada lado de ABCD.",
             extra="Outro caminho: os quatro triângulos que sobram fora de ABCD encaixam-se nos quatro que faltam, e a área de ABCD é a dos 5 quadrados, 5L²."),
        "Peça que os alunos recortem os 5 quadrados em papel, montem a cruz e verifiquem, recortando o quadrado ABCD, que as partes formam os 5 quadrados.",
        "Essa figura é usada em demonstrações visuais do teorema de Pitágoras.",
        recsp("144"),
        fontes("144")),
    "145": mc(
        "Pedro ganhou R$ 360 000,00 numa loteria e vai dividir todo o prêmio entre os três filhos, de modo que cada um receba uma quantia inversamente proporcional à sua idade. Ana tem 4 anos, Renato 5 e Carlos 20.\n\nA pergunta: quanto cada um receberá, respectivamente?",
        "Inversamente proporcional às idades quer dizer proporcional a 1/4, 1/5 e 1/20. Com denominador 20: 5/20, 4/20 e 1/20, ou seja, partes **5, 4 e 1** (total de 10 partes).\n\nCada parte vale 360 000 ÷ 10 = 36 000.\n- Ana: 5 × 36 000 = **R$ 180 000,00**;\n- Renato: 4 × 36 000 = **R$ 144 000,00**;\n- Carlos: 1 × 36 000 = **R$ 36 000,00**.\n\nResposta **D**.",
        {"A": SEM_CONTA,
         "B": SEM_CONTA,
         "C": SEM_CONTA,
         "E": "A soma dá 360 000, mas as partes estão na razão 3 : 2 : 1, e não 5 : 4 : 1 (o inverso das idades 4, 5 e 20)."},
        "Quem é mais novo recebe mais. Escreva 1/4, 1/5 e 1/20 com o mesmo denominador. Quantas partes cada um recebe?",
        recs("145"),
        [cl(MAT, NUM, RAZ, "Divisão inversamente proporcional"),
         cl(MAT, NUM, DEP, "Grandezas inversamente proporcionais")],
        prof("145",
             "dividir uma quantia em partes inversamente proporcionais às idades.",
             "o denominador comum de 4, 5 e 20 é o próprio 20.",
             "o aluno precisa transformar \"inversamente proporcional\" em partes 5, 4 e 1.",
             "A H16 pede resolver situação-problema envolvendo a variação de grandezas, direta ou inversamente proporcionais; aqui o passo decisivo é usar os inversos das idades como pesos da divisão."),
        "Peça que os alunos dividam R$ 1 200,00 entre três pessoas de forma direta e inversamente proporcional às idades delas e comparem os resultados.",
        "Prêmios de loteria acima de certo valor sofrem desconto de imposto de renda na fonte, antes de chegarem ao ganhador.",
        recsp("145"),
        fontes("145")),
    "146": mc(
        "Uma empresa faria arranjos de parafina em forma de cone reto, mas não recebeu o molde e combinou com o cliente usar um prisma reto de base quadrada de 5 cm × 5 cm. O arranjo em cone usava 500 mL de parafina.\n\nA pergunta: qual deve ser a altura do prisma, em cm, para gastar a mesma quantidade de parafina?",
        "1 mL = 1 cm³, então o volume deve ser 500 cm³.\n\nVolume do prisma = área da base × altura = 5 × 5 × h = 25h.\n\n25h = 500 → h = **20 cm**. Resposta **C**.",
        {"A": SEM_CONTA,
         "B": SEM_CONTA,
         "D": "É 3 × 20 = 60: usa o fator 1/3 do volume do cone, que não vale para o prisma.",
         "E": SEM_CONTA},
        "Qual é o volume do prisma em função da altura? Lembre que 1 mL equivale a 1 cm³.",
        recs("146"),
        [cl(MAT, GEO, AREAS, "Volume do prisma"),
         cl(MAT, GEO, ESC, "Mililitro e centímetro cúbico")],
        prof("146",
             "calcular a altura de um prisma de base quadrada a partir do volume.",
             "o volume é dado diretamente e a base é simples.",
             "o cone só aparece como contexto; quem tenta usar a fórmula do cone erra. O aluno também precisa saber que 1 mL = 1 cm³.",
             "A H8 pede resolver situação-problema que envolva conhecimentos geométricos de espaço e forma; aqui o passo decisivo é igualar o volume do prisma a 500 cm³."),
        "Peça que os alunos meçam uma caixa de leite e confiram se o volume calculado bate com o que está escrito na embalagem.",
        "Embalagens longa vida de 1 litro têm volume de cerca de 1 000 cm³, como um prisma.",
        recsp("146"),
        fontes("146")),
    "147": mc(
        "Mais de 1 bilhão de pessoas pobres no mundo acordam doentes todos os dias por falta de tratamentos simples. A ancilostomose aflige 600 milhões de pessoas; o tratamento custa cerca de 50 centavos de dólar por paciente por ano (*Scientific American Brasil*). Uma organização quer arrecadar o suficiente para tratar todos por um ano, com média de US$ 3,00 por doador.\n\nA pergunta: qual é o número mínimo de contribuintes necessários?",
        "Custo total: 600 milhões × US$ 0,50 = US$ 300 milhões.\n\nNúmero de doadores: 300 milhões ÷ 3 = **100 milhões**. Resposta **E**.",
        {"A": "É 600 milhões ÷ 3 = 200 milhões: esquece que cada tratamento custa só 0,50 dólar.",
         "B": SEM_CONTA,
         "C": SEM_CONTA,
         "D": SEM_CONTA},
        "Primeiro calcule quanto custa tratar todos por um ano. Depois veja quantas doações de 3 dólares cobrem esse valor.",
        recs("147"),
        [cl(MAT, NUM, OPER, "Multiplicação e divisão com números grandes"),
         cl(MAT, NUM, RAZ, "Custo por pessoa")],
        prof("147",
             "calcular o custo total do tratamento e o número de doadores necessários.",
             "as contas são diretas e os números são redondos.",
             "esquecer o custo de 0,50 dólar por paciente leva a A.",
             "A H5 pede avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos; aqui o passo decisivo é calcular o custo total antes de dividir pelo valor de cada doação."),
        "Peça que os alunos planejem uma campanha da escola: quanto arrecadar e quantas doações de um valor médio seriam necessárias.",
        "A Organização Mundial da Saúde mantém uma lista de doenças tropicais negligenciadas, que inclui as causadas por vermes como o ancilóstomo.",
        recsp("147"),
        fontes("147")),
    "148": mc(
        "Uma agência de viagens de São Paulo fretou um avião com 120 lugares para Foz do Iguaçu. Reservou 2/5 das vagas para moradores da capital paulista, 3/8 para moradores do interior do estado e o restante para quem mora fora do estado.\n\nA pergunta: quantas vagas ficaram para quem mora fora do estado de São Paulo?",
        "- Capital: 2/5 de 120 = 48 vagas;\n- interior: 3/8 de 120 = 45 vagas.\n\nVagas para quem mora fora do estado: 120 − 48 − 45 = **27**. Resposta **A**.",
        {"B": SEM_CONTA,
         "C": "É o número de vagas do interior (3/8 de 120), e não o das pessoas de fora do estado.",
         "D": SEM_CONTA,
         "E": SEM_CONTA},
        "Calcule as vagas da capital e do interior. Quanto sobra das 120?",
        recs("148"),
        [cl(MAT, NUM, OPER, "Fração de uma quantidade"),
         cl(MAT, NUM, RAZ, "Parte restante de um total")],
        prof("148",
             "calcular frações de um total e encontrar a parte restante.",
             "120 é divisível por 5 e por 8, e as contas dão números inteiros.",
             "C atrai quem para no cálculo do interior.",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos; aqui o passo decisivo é subtrair as duas frações do total."),
        "Peça que os alunos dividam as vagas de uma excursão da escola entre turmas usando frações e confiram se a soma dá o total.",
        "As Cataratas do Iguaçu, em Foz do Iguaçu, ficam num parque nacional reconhecido pela UNESCO como Patrimônio Natural da Humanidade.",
        recsp("148"),
        fontes("148")),
    "149": mc(
        "Em 2009, o estado de São Paulo perdeu 3 205,7 hectares de cobertura vegetal, área 30% menor que a desmatada em 2008 (*Agência FAPESP*). Um hectare equivale a 100 ares, e um are equivale a 100 m².\n\nA pergunta: a área de 3 205,7 hectares corresponde a quanto, em m²?",
        "1 hectare = 100 ares = 100 × 100 m² = 10 000 m² = 10⁴ m².\n\nEntão 3 205,7 hectares = **3 205,7 × 10⁴ m²**. Resposta **E**.",
        {"A": "Multiplicar por 10⁻¹ diminui o número; mas a conversão de hectare para m² aumenta o valor.",
         "B": SEM_CONTA,
         "C": "Faz só uma das conversões (× 100, de are para m²) e esquece a de hectare para are.",
         "D": SEM_CONTA},
        "Um hectare tem 100 ares, e cada are tem 100 m². Quantos m² há em um hectare?",
        [],
        [cl(MAT, GEO, ESC, "Conversão de hectare em metro quadrado"),
         cl(MAT, NUM, OPER, "Potências de 10")],
        prof("149",
             "converter hectares em metros quadrados usando potências de 10.",
             "o próprio enunciado dá as equivalências.",
             "o aluno precisa fazer as duas conversões em sequência (× 100 × 100); fazer só uma leva a C.",
             "A H1 pede reconhecer, no contexto social, diferentes significados e representações dos números e operações - naturais, inteiros, racionais ou reais; aqui o passo decisivo é representar a conversão como multiplicação por 10⁴.",
             extra="A página de resolução do Descomplica para esta questão indica a alternativa A, mas as equivalências do enunciado levam a E, que é o gabarito usado no banco. Por isso a ficha não traz esse link."),
        "Peça que os alunos meçam a quadra da escola, calculem a área em m² e convertam para hectares.",
        "Um campo de futebol oficial tem cerca de 0,7 hectare, e o hectare é muito usado para medir áreas rurais e de desmatamento.",
        recsp("149"),
        fontes("149")),
    "150": mc(
        "Três alunos mediram o comprimento da lousa. O primeiro usou um livro: cabem 13 livros enfileirados e ainda sobra um espaço igual à metade do livro. O segundo usou um lápis: a lousa mede 20 lápis. O terceiro mediu o livro com uma régua: 28 cm.\n\nA pergunta: qual é a medida mais aproximada do comprimento do lápis?",
        "A lousa mede 13,5 livros: 13,5 × 28 = 378 cm.\n\nComo ela mede 20 lápis, cada lápis tem 378 ÷ 20 = 18,9 cm ≈ **19 cm**. Resposta **C**.",
        {"A": SEM_CONTA,
         "B": "É 13 × 28 ÷ 20 = 18,2 ≈ 18: esquece a metade de livro que sobrou.",
         "D": SEM_CONTA,
         "E": SEM_CONTA},
        "Quantos livros cabem na lousa, contando a metade que sobra? Quanto isso dá em centímetros?",
        recs("150"),
        [cl(MAT, GEO, ESC, "Medida com unidade não padronizada"),
         cl(MAT, NUM, RAZ, "Comparação entre unidades de medida")],
        prof("150",
             "usar a medida do livro para encontrar o comprimento da lousa e, com ela, o do lápis.",
             "as contas são simples e o contexto é concreto.",
             "esquecer a metade do livro leva a B, valor muito próximo da resposta.",
             "A H12 pede resolver situação-problema que envolva medidas de grandezas; aqui o passo decisivo é converter a medida em livros para centímetros antes de dividir por 20."),
        "Peça que os alunos meçam a lousa da sala com objetos diferentes (palmo, caderno, lápis) e convertam tudo para centímetros.",
        "O metro é definido hoje pela distância que a luz percorre no vácuo numa fração de segundo.",
        recsp("150"),
        fontes("150")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

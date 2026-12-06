#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 173 a 180."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D2_CD7"
MAT, FIS = "Matemática", "Física"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2025/enem-dia-2-16-11-2025-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2025"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2025/segundo-dia/{s}/"
APR = "https://aprovatotal.com.br/?p={p}"
W = "https://pt.wikipedia.org/wiki/"

for n in (173, 174, 177, 180):
    novo(f"pol{n}", f"Resolução da questão {n} (caderno azul, Poliedro)", POL.format(n=n), "comentario")
D = {
    173: "o-projeto-ser-aprovado-e",
    174: "qual-e-quantidade-n-de-parcelas-contidas-na-opcao-1-de-pagamento",
    175: "de-quantas-maneiras-distintas-distribuicao-dos-presentes-pode-ser-feita",
    176: "distancia-percorrida-por-esse-jogador-durante-sua-participacao-na-partida",
    177: "qual-e-o-volume-de-ouro-em-centimetro-cubico-necessario",
    179: "unidade-de-medida-da-luminancia-de-um-objeto-e",
}
for n, s in D.items():
    novo(f"des{n}", f"Questão {n} comentada (Descomplica)", DES.format(s=s), "comentario")
A = {173: 61419, 175: 61421, 179: 61412}
for n, p in A.items():
    novo(f"apr{n}", f"Questão {n} resolvida (Aprova Total)", APR.format(p=p), "comentario")
novo("mem178", "Resolução passo a passo da questão 178 (caderno azul)", "https://www.memorizevestibular.com/blog/questoes/enem-2025/dia-2-questao-178", "comentario")
novo("blog_faceis", "As questões mais fáceis do segundo dia do Enem 2025 (Blog do Enem)", "https://blogdoenem.com.br/as-questoes-mais-faceis-do-segundo-dia-do-enem-2025/", "artigo")
novo("cnn_anuladas", "Saiba quais são as três questões anuladas no Enem 2025 (CNN Brasil)", "https://www.cnnbrasil.com.br/educacao/saiba-quais-sao-as-tres-questoes-anuladas-no-enem-2025/", "artigo")
novo("cnn_relembre", "Enem: relembre as três questões anuladas na prova de 2025 (CNN Brasil)", "https://www.cnnbrasil.com.br/educacao/enem-relembre-as-tres-questoes-anuladas-na-prova-de-2025/", "artigo")
novo("area_circulo", "Área de um círculo", W + "%C3%81rea_de_um_c%C3%ADrculo", "wikipedia")
novo("circunferencia", "Circunferência", W + "Circunfer%C3%AAncia", "wikipedia")
novo("pfc", "Princípio fundamental da contagem", W + "Princ%C3%ADpio_fundamental_da_contagem", "wikipedia")
novo("prob_cond", "Probabilidade condicionada", W + "Probabilidade_condicionada", "wikipedia")
novo("rapidez", "Rapidez (velocidade escalar média)", W + "Rapidez", "wikipedia")
novo("si", "Sistema Internacional de Unidades", W + "S.I.", "wikipedia")
novo("soma_pa", "Soma de uma progressão aritmética", W + "Soma_de_uma_progress%C3%A3o_aritm%C3%A9tica", "wikipedia")

ANUL = ("**Questão anulada.** O INEP anulou este item. Segundo a CNN Brasil e o jornal O Povo, as anuladas do caderno azul do 2º dia "
        "foram a 123, a 132 e a 174; a imprensa relatou que o motivo informado foi a semelhança com itens que já tinham aparecido "
        "antes da prova. Questão anulada não conta na nota de ninguém, mas o conteúdo continua bom para estudo.")

F = {
    "173": mc(
        "Dois projetos de túnel, todos em forma de **semicilindro** (a seção é um **semicírculo**):\n- **Projeto 1:** dois túneis, um para carros com **12 m** de largura (diâmetro) e outro para bicicletas com **6 m**;\n- **Projeto 2:** um só túnel misto com 3 + 6 + 6 + 3 = **18 m** de largura.\n\nSerá aprovado o projeto com **menor área de seção transversal**. Use π = 3.\n\nA pergunta: qual projeto e qual área?",
        "Área do semicírculo = π·r² ÷ 2.\n\n**Projeto 1:**\n- carros: r = 6 → 3 × 36 ÷ 2 = **54 m²**;\n- bicicletas: r = 3 → 3 × 9 ÷ 2 = **13,5 m²**;\n- total: **67,5 m²**.\n\n**Projeto 2:** r = 9 → 3 × 81 ÷ 2 = **121,5 m²**.\n\nO Projeto 1 retira menos material: resposta **A** (Projeto 1, 67,5 m²).",
        {"B": "121,5 m² é a área do Projeto 2, que é **maior**; ele não seria aprovado.",
         "C": "135 m² é o dobro do correto: usa o **círculo inteiro** em vez do semicírculo.",
         "D": "243 m² é a área do círculo inteiro de raio 9; além de errar a forma, o Projeto 2 é o maior.",
         "E": "As áreas não são iguais: o raio entra **ao quadrado**, então um túnel de 18 m tem muito mais área que um de 12 m mais um de 6 m."},
        "Área cresce com o **quadrado** do raio: juntar dois túneis num só, mais largo, aumenta a área mais do que a soma das partes. E túnel em semicilindro = **metade** do círculo.",
        [rec("area_circulo", "correta"), rec("des173", "analise", "Descomplica"), rec("apr173", "E", "Aprova Total"), rec("pol173", "C", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área de semicírculos: um túnel largo × dois túneis menores"),
         cl(MAT, "Conhecimentos geométricos", "circunferências", "Raio a partir do diâmetro")],
        "**Objetivo:** calcular e comparar áreas de semicírculos.\n\n**O que facilita:** π = 3 e raios inteiros.\n\n**O que dificulta:** a intuição de que \"a largura total é a mesma\" (12 + 6 = 18) leva à alternativa E; e esquecer a metade leva a C e D.\n\n**Dados do INEP:** MT H13; difícil.",
        "Peça que os alunos recortem semicírculos de papel com diâmetros 6, 12 e 18 cm e comparem as áreas colocando um sobre o outro. A surpresa (o de 18 é bem maior que os outros dois juntos) fixa a ideia do r².",
        "Projetos de túneis e viadutos avaliam o volume de escavação, que é um dos maiores custos da obra. Separar fluxos (carros e bicicletas) pode ser mais barato e mais seguro.",
        recp("area_circulo", "circunferencia"),
        (DES.format(s=D[173]), APR.format(p=61419), POL.format(n=173))),
    "174": mc(
        "Um carro de **R$ 60 000** pode ser pago sem juros e sem entrada:\n- opção 1: **n parcelas** iguais;\n- opção 2: **n + 6 parcelas**, cada uma **R$ 500 menor**.\n\nO total é o mesmo nas duas.\n\nA pergunta: quanto vale n?",
        ANUL + "\n\n**Raciocínio esperado:** a diferença entre as parcelas é 500:\n\n60 000/n − 60 000/(n + 6) = 500 → 60 000 · 6 = 500 · n(n + 6) → n(n + 6) = 720.\n\nProcurando dois números que diferem de 6 e cujo produto é 720: 24 × 30 = 720. Então **n = 24** (parcelas de R$ 2 500 contra 30 parcelas de R$ 2 000). Os sites de resolução apontaram a alternativa **B**.",
        {"A": "Com 18 parcelas (R$ 3 333,33) e 24 parcelas (R$ 2 500), a diferença seria de cerca de R$ 833, não de R$ 500.",
         "B": "Esta é a resposta esperada: 24 parcelas de R$ 2 500 ou 30 de R$ 2 000.",
         "C": "30 é o número de parcelas da **opção 2**, não da opção 1.",
         "D": "Com 42 e 48 parcelas, a diferença entre as parcelas seria de cerca de R$ 179.",
         "E": "Com 48 e 54 parcelas, a diferença seria ainda menor (cerca de R$ 139)."},
        "Em questões com alternativas numéricas, **teste as alternativas** na condição do problema: é mais rápido que resolver a equação do 2º grau.",
        [rec("des174", "correta", "Descomplica"), rec("pol174", "analise", "Poliedro"), rec("cnn_relembre", "enunciado", "CNN Brasil")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação do 2º grau a partir de diferença de parcelas"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Parcelamento sem juros")],
        ANUL + "\n\n**Objetivo do item:** modelar uma situação de parcelamento com uma equação do 2º grau.\n\n**O que dificultaria:** montar a equação com frações e resolver n² + 6n − 720 = 0; testar as alternativas resolve mais rápido.\n\n**Dados do INEP:** habilidade H21 informada; sem nível de dificuldade (item anulado).",
        "Mesmo anulada, a questão é ótima para mostrar duas estratégias: resolver a equação e testar alternativas. Divida a turma em dois grupos, um para cada estratégia, e compare o tempo gasto.",
        "Parcelamentos \"sem juros\" são comuns no comércio brasileiro, mas muitas vezes o preço à vista com desconto é menor. Comparar o total pago é sempre o primeiro passo.",
        (),
        (DES.format(s=D[174]), POL.format(n=174), "https://www.cnnbrasil.com.br/educacao/saiba-quais-sao-as-tres-questoes-anuladas-no-enem-2025/")),
    "175": mc(
        "Um pai tem **8 presentes diferentes** (entre eles, uma **bicicleta** e um **celular**) para três filhos: o **mais velho** e o **mais novo** recebem **3** presentes cada; o **do meio** recebe **2**. O mais velho deve ganhar a bicicleta **ou** o celular, **mas não os dois**.\n\nA pergunta: de quantas maneiras dá para distribuir os presentes?",
        "**1. Presentes do mais velho:** ele recebe **exatamente um** dos dois especiais (2 escolhas) e mais **2 presentes comuns** entre os 6 que não são nem bicicleta nem celular: C(6,2) = **15**. Total: 2 × 15 = **30** formas.\n\n**2. Sobram 5 presentes** (incluindo o especial que ele não pegou). O mais novo escolhe 3 deles: C(5,3) = **10** formas; os 2 restantes vão para o do meio (1 forma).\n\n**3. Total:** 30 × 10 = **300**. Resposta **C**.",
        {"A": "36 considera só uma parte da distribuição (por exemplo, apenas as escolhas do mais velho com erros na contagem).",
         "B": "53 não vem de um produto de escolhas; somar casos em vez de multiplicar costuma levar a valores assim.",
         "D": "360 aparece quando se conta a ordem dos presentes dentro de um mesmo filho ou se repete alguma escolha.",
         "E": "560 = C(8,3) × C(5,3) ignora a restrição sobre a bicicleta e o celular."},
        "Distribuição em grupos **sem ordem** dentro do grupo: use **combinações**. Comece pela pessoa que tem **restrição**.",
        [rec("pfc", "correta"), rec("des175", "analise", "Descomplica"), rec("apr175", "E", "Aprova Total")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Combinações com restrição: distribuição de presentes")],
        "**Objetivo:** contar distribuições em grupos com uma restrição do tipo \"um ou outro, mas não ambos\".\n\n**O que facilita:** os números são pequenos.\n\n**O que dificulta:** a restrição exige separar casos, e é preciso usar combinações (a ordem dos presentes de cada filho não importa). Pelos dados do INEP, foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** MT H3; dificílima.",
        "Reduza o problema (4 presentes, 2 filhos) e peça que os alunos listem todas as distribuições. Depois conte com combinações e confira. Discuta a diferença entre \"ou\" exclusivo e \"ou\" inclusivo.",
        "Problemas de distribuição aparecem na formação de equipes, escalas de trabalho e sorteios de grupos. Restrições como \"não colocar duas pessoas na mesma equipe\" mudam muito a contagem.",
        recp("pfc"),
        (DES.format(s=D[175]), APR.format(p=61421))),
    "176": mc(
        "Uma final teve 2 tempos de **45 min** e prorrogação de **30 min**. Um jogador entrou **no início do 2º tempo** e, ao fim dele, tinha corrido **4,5 km**. Na prorrogação, manteve a mesma velocidade média.\n\nA pergunta: quanto ele correu no total?",
        "**1. Velocidade média no 2º tempo:** 4,5 km em 45 min = **0,1 km por minuto**.\n\n**2. Prorrogação:** 30 min × 0,1 = **3 km**.\n\n**3. Total:** 4,5 + 3 = **7,5 km**. Resposta **C**.",
        {"A": "4,5 km é só o 2º tempo; falta a prorrogação.",
         "B": "6,0 km soma só 1,5 km na prorrogação (como se a velocidade caísse pela metade).",
         "D": "9,0 km considera que ele jogou os dois tempos regulamentares (90 min); ele entrou só no 2º.",
         "E": "12,0 km soma o jogo inteiro (120 min) à velocidade do 2º tempo; ele não jogou o 1º tempo."},
        "Leia **quando** o jogador entrou. Depois use velocidade = distância ÷ tempo e aplique ao tempo que falta.",
        [rec("rapidez", "dica"), rec("des176", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Velocidade média e distância proporcional ao tempo"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Velocidade média constante")],
        "**Objetivo:** usar a velocidade média para calcular a distância em outro intervalo de tempo.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** atenção ao momento em que o jogador entrou (D e E consideram o jogo inteiro).\n\n**Dados do INEP:** MT H16; fácil.",
        "Use dados reais: transmissões de futebol mostram a distância percorrida pelos jogadores. Peça que os alunos calculem a velocidade média em km/h e comparem com a de uma caminhada.",
        "Equipes profissionais usam coletes com GPS para medir distância e intensidade de corrida dos atletas e ajustar treinos e substituições.",
        recp("rapidez"),
        (DES.format(s=D[176]),)),
    "177": mc(
        "Uma medalha é um **cilindro** de **6 cm de diâmetro** e **3 mm de espessura**. Um quadrado **ABCD**, com os vértices na borda do círculo, é a base de um **prisma** que atravessa a medalha (a parte cinza). A parte **fora do prisma** será de **ouro**. Serão feitas **100 medalhas**. Use π = 3,1.\n\nA pergunta: quanto ouro é necessário, em cm³?",
        "**1. Área do círculo:** r = 3 cm → 3,1 × 9 = **27,9 cm²**.\n\n**2. Área do quadrado:** as diagonais são diâmetros (6 cm). Área = d²/2 = 36/2 = **18 cm²**.\n\n**3. Área de ouro:** 27,9 − 18 = **9,9 cm²**.\n\n**4. Volume por medalha:** espessura 3 mm = **0,3 cm** → 9,9 × 0,3 = **2,97 cm³**.\n\n**5. 100 medalhas:** **297 cm³**. Resposta **B**.",
        {"A": "288 cm³ não corresponde à área de ouro calculada com π = 3,1; confira as áreas do círculo e do quadrado.",
         "C": "567 cm³ é um valor maior que o correto; aparece quando se erra a área do quadrado (por exemplo, usando 6 cm como lado).",
         "D": "990 cm³ esquece de converter a espessura: usa 1 cm em vez de 0,3 cm.",
         "E": "1 134 cm³ é bem maior que o volume total das medalhas inteiras; houve erro de unidade ou de área."},
        "Quadrado inscrito num círculo: a **diagonal é o diâmetro** e a área é **d²/2**. E converta **mm → cm** antes de multiplicar.",
        [rec("area_circulo", "correta"), rec("des177", "analise", "Descomplica"), rec("pol177", "D", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume de cilindro menos prisma de base quadrada inscrita"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão mm → cm")],
        "**Objetivo:** calcular um volume por diferença de áreas e espessura.\n\n**O que facilita:** π = 3,1 dado e figura clara.\n\n**O que dificulta:** a área do quadrado pela diagonal e a conversão de 3 mm para 0,3 cm.\n\n**Dados do INEP:** MT H12; difícil.",
        "Recorte um círculo de papel com 6 cm de diâmetro, dobre para marcar o quadrado inscrito e meça o lado (cerca de 4,24 cm). Os alunos comparam a área medida com d²/2.",
        "Medalhas olímpicas de \"ouro\" são, na verdade, de prata com uma camada de ouro. Calcular volumes e massas de metais preciosos é rotina em joalherias e casas da moeda.",
        recp("area_circulo"),
        (DES.format(s=D[177]), POL.format(n=177))),
    "178": mc(
        "Três dados comuns: **Artur** fica com **dois** e **João** com **um**. Cada um lança; compara-se o **maior** número de Artur com o número de João. Vence quem tiver o maior; **empate é vitória de João**.\n\nA pergunta: quem tem mais chance de vencer, e qual é ela?",
        "Calcule a chance de **João** vencer: ele vence quando **os dois dados de Artur** dão no máximo o número dele.\n\nSe João tira j, a chance de cada dado de Artur ser ≤ j é j/6; para os dois, (j/6)². Somando para j = 1 a 6, cada um com chance 1/6:\n\nP(João) = (1 + 4 + 9 + 16 + 25 + 36) ÷ 216 = **91/216**.\n\nP(Artur) = 1 − 91/216 = **125/216** (≈ 58%). Artur tem mais chance. Resposta **E**.",
        {"A": "2/3 não leva em conta que o empate favorece João.",
         "B": "4/9 não é a probabilidade de João; a conta correta dá 91/216 (≈ 42%).",
         "C": "91/216 é a probabilidade de **João**, atribuída a Artur por engano.",
         "D": "91/216 é mesmo a chance de João, mas ela é **menor** que a de Artur; João não é o favorito."},
        "Quando o evento é \"**todos** os dados ≤ j\", multiplique as chances: (j/6)². Muitas vezes é mais fácil calcular a chance do **adversário** e subtrair de 1.",
        [rec("prob_cond", "correta"), rec("mem178", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade do máximo de dois dados ≤ valor do terceiro"),
         cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "216 resultados possíveis para três dados")],
        "**Objetivo:** calcular probabilidades com o máximo de dois dados e comparar com um terceiro.\n\n**O que facilita:** as alternativas mostram 91/216 e 125/216, sugerindo o caminho.\n\n**O que dificulta:** organizar o raciocínio (condicionar ao valor de João) e lidar com o empate. Pelos dados do INEP, foi uma das mais difíceis da prova.\n\n**Dados do INEP:** MT H29; dificílima.",
        "Simule com a turma: cada trio lança os dados 20 vezes e anota quem venceu. Some os resultados da sala e compare com 58% × 42%. Depois mostre o cálculo exato com a tabela de j de 1 a 6.",
        "Jogos de dados como o War usam regras parecidas (comparar maiores valores, empate para a defesa). Entender essas probabilidades ajuda a decidir quando vale a pena atacar.",
        recp("prob_cond"),
        ("https://www.memorizevestibular.com/blog/questoes/enem-2025/dia-2-questao-178",)),
    "179": mc(
        "A **luminância** de um objeto é definida como a razão entre a **intensidade luminosa** (em **candela, cd**) e o **quadrado da distância** (em **metro, m**).\n\nA pergunta: qual é a unidade da luminância?",
        "Siga a definição com as unidades:\n\nluminância = intensidade ÷ distância² → **cd ÷ m² = cd/m²**. Resposta **A**.",
        {"B": "m²/cd inverte a razão (distância² dividida por intensidade).",
         "C": "cd/m esquece o **quadrado** da distância.",
         "D": "m/cd inverte a razão e ainda esquece o quadrado.",
         "E": "m/cd² inverte a razão e eleva ao quadrado a grandeza errada."},
        "Para achar a unidade de uma grandeza, **substitua cada grandeza da definição pela sua unidade** e faça as mesmas operações.",
        [rec("si", "correta"), rec("des179", "analise", "Descomplica"), rec("apr179", "B", "Aprova Total"), rec("blog_faceis", "dica", "Blog do Enem")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Unidade de uma grandeza definida por razão"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Sistema Internacional de Unidades", "Candela e unidades derivadas")],
        "**Objetivo:** obter a unidade de uma grandeza a partir da sua definição.\n\n**O que facilita:** a definição está toda no enunciado.\n\n**O que dificulta:** apenas a atenção à ordem da razão e ao quadrado.\n\n**Dados do INEP:** MT H10; fácil.",
        "Faça um \"jogo das unidades\": dê definições (velocidade = distância ÷ tempo; densidade = massa ÷ volume; pressão = força ÷ área) e peça que os alunos montem as unidades. Mostre que a análise de unidades ajuda a conferir fórmulas.",
        "Telas de celulares e TVs informam o brilho em **nits**, que é exatamente cd/m². Telas mais brilhantes são melhores para usar ao sol, mas gastam mais bateria.",
        recp("si"),
        (DES.format(s=D[179]), APR.format(p=61412), "https://blogdoenem.com.br/as-questoes-mais-faceis-do-segundo-dia-do-enem-2025/")),
    "180": mc(
        "Quatro amigos começam com **100 moedas** cada, nas posições 1, 2, 3 e 4 de um círculo. Em cada rodada: 1 dá **1** moeda para 2; 2 dá **2** para 3; 3 dá **3** para 4; e 4 dá **4** para 1.\n\nA pergunta: quantas moedas o jogador 1 tem ao fim da rodada n?",
        "Veja o saldo do jogador 1 **em uma rodada**: ele **dá 1** moeda (para o 2) e **recebe 4** (do 4). Saldo: −1 + 4 = **+3 por rodada**.\n\nComeçando com 100, após n rodadas: **100 + 3n**. Resposta **D**.\n\nConferência: após 1 rodada, 103; após 2, 106 — uma progressão aritmética de razão 3.",
        {"A": "103 + 4n conta a 1ª rodada duas vezes e usa só o que ele recebe (4), esquecendo a moeda que ele dá.",
         "B": "103 + 3n tem a razão certa, mas começa em 103: em n = 0 daria 103, e ele começa com 100.",
         "C": "100 + 4n esquece que ele também **dá** 1 moeda por rodada.",
         "E": "99 + 4n trata a moeda dada como se fosse só na primeira rodada; na verdade ele dá 1 moeda em **toda** rodada."},
        "Calcule o **saldo de uma rodada** (recebe − dá) e monte **inicial + saldo × n**. Teste n = 0 e n = 1 para conferir.",
        [rec("soma_pa", "dica"), rec("pol180", "correta", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão aritmética: saldo constante por rodada"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim 100 + 3n")],
        "**Objetivo:** modelar uma situação de variação constante com uma expressão algébrica.\n\n**O que facilita:** o saldo por rodada é simples.\n\n**O que dificulta:** as alternativas misturam valor inicial (100, 103, 99) e razão (3 ou 4); testar n = 0 e n = 1 elimina todas as erradas.\n\n**Dados do INEP:** MT H2; difícil.",
        "Faça o jogo em sala com quatro voluntários e feijões ou clipes. Anotem a quantidade de cada um a cada rodada e descubram as quatro expressões (100 + 3n, 100 + n, 100 + n, 100 − 5n... confiram!).",
        "Modelos de \"saldo por período\" aparecem em finanças pessoais (salário menos gastos fixos por mês), em estoques e em populações. Testar valores pequenos é um jeito simples de conferir qualquer fórmula.",
        recp("soma_pa"),
        (POL.format(n=180),)),
}

salvar(PROVA, F)

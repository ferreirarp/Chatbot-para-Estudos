#!/usr/bin/env python3
"""ENEM 2011, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 151 a 160 (Matemática)."""
from base import cl, mc, salvar
from r2011reg_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 27/12/2026 (endereços da lista docs/status/listas/descomplica_2011_D2.txt).
# Em todas as 10, a frase "A resposta correta da questão N ... é a alternativa X" traz o número certo da questão
# e a letra do gabarito oficial.
registrar("151", "o-poligono-que-da-forma-essa-calcada-e-invariante-por-rotacoes-em-torno-de-seu-centro/")
registrar("152", "frutas-que-antes-se-compravam-por-duzias-hoje-em-dia-podem-ser-compradas-por-quilogramas/")
registrar("153", "observe-dicas-para-calcular-quantidade-certa-de-alimentos-e-bebidas-para-festas-de-fim-de/")
registrar("154", "participacao-dos-estudantes-na-olimpiada-brasileira-de-matematica-das-escolas-publicas-obmep/")
registrar("155", "para-determinar-distancia-de-um-barco-ate-praia-um-navegante-utilizou-o-seguinte-procedimento/")
registrar("156", "o-saldo-de-contratacoes-no-mercado-formal-no-setor-varejista-da-regiao-metropolitana-de-sao-paulo/")
registrar("157", "um-jovem-investidor-precisa-escolher-qual-investimento-lhe-trara-maior-retorno-financeiro-em-uma/")
registrar("158", "tabela-compara-o-consumo-mensal-em-kwh-dos-consumidores-residenciais-e-dos-de-baixa-renda/")
registrar("159", "o-prefeito-de-um-cidade-deseja-construir-uma-rodovia-para-dar-acesso-outro-municipio/")
registrar("160", "uma-pessoa-aplicou-certa-quantia-em-acoes-no-primeiro-mes-ela-perdeu-30-total-investimento/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
RAZ = "razões e proporções"
DEP = "relações de dependência entre grandezas"
POT = "porcentagem e juros"
ESC = "grandezas, unidades de medida e escalas"
FIG = "características das figuras geométricas planas e espaciais"
SIM = "simetrias de figuras planas ou espaciais"
TRIG = "trigonometria do ângulo agudo"
TRI = "relações métricas nos triângulos"
TEND = "medidas de tendência central (médias, moda e mediana)"
DADOS = "representação e análise de dados"
GRAF = "gráficos e funções"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
EQ = "equações e inequações"

F = {
    "151": mc(
        "Foto de uma calçada coberta por blocos de concreto iguais, encaixados sem deixar espaços. Cada bloco tem a forma de um polígono com **três \"braços\" iguais**, distribuídos de modo uniforme em volta do centro.\n\nA pergunta: esse polígono fica igual (é invariante) quando girado em torno do centro por qual ângulo?\n\nA) 45°\nB) 60°\nC) 90°\nD) 120°\nE) 180°",
        "Uma figura é invariante por uma rotação quando, depois de girada, ocupa exatamente o mesmo lugar. O bloco tem **três partes iguais** em volta do centro. Para que uma parte vá parar exatamente onde estava a seguinte, é preciso girar uma volta inteira dividida por 3:\n360° ÷ 3 = **120°**.\n\nResposta **D**.",
        {"A": "Girar 45° (360° ÷ 8) só funcionaria para uma figura com oito partes iguais.",
         "B": "Girar 60° (360° ÷ 6) funcionaria para um hexágono regular, mas o bloco tem só três partes iguais.",
         "C": "Girar 90° (360° ÷ 4) funcionaria para uma figura com quatro partes iguais, como o quadrado.",
         "E": "Girar 180° levaria um braço para o meio do espaço entre dois outros; a figura não coincide consigo mesma."},
        "Quantas partes iguais o bloco tem em volta do centro? Divida a volta completa (360°) por esse número.",
        recs("151"),
        [cl(MAT, GEO, SIM, "Simetria de rotação"),
         cl(MAT, GEO, FIG, "Polígonos em pavimentação")],
        prof("151",
             "identificar o ângulo de rotação que deixa uma figura invariante.",
             "a regra (360° dividido pelo número de partes iguais) é simples.",
             "o aluno precisa enxergar as três partes iguais na foto; o contorno lembra um hexágono e pode levar a 60°.",
             "A H8 pede resolver situação-problema que envolva conhecimentos geométricos de espaço e forma; aqui o passo decisivo é contar as partes iguais em volta do centro."),
        "Peça que os alunos recortem a forma de um bloco de calçada em papel, prendam o centro com um alfinete e girem até a figura coincidir com o contorno desenhado.",
        "Esse tipo de bloco intertravado de concreto é muito usado em calçadas e pátios porque as peças se travam umas nas outras e podem ser retiradas e recolocadas.",
        recsp("151"),
        fontes("151")),
    "152": mc(
        "Uma fruta custa sempre **R$ 1,75 o quilograma**, qualquer que seja a época.\n\nA pergunta: qual gráfico representa o preço m, em reais, pago por n quilogramas?\n\nAs alternativas trazem cinco gráficos com n no eixo horizontal, m no vertical e o ponto (1; 1,75) marcado:\n(A) uma curva que sai da origem e cresce cada vez mais devagar;\n(B) uma reta que já começa acima de zero quando n = 0;\n(C) uma curva que sai da origem e cresce cada vez mais rápido;\n(D) uma reta que só começa em n = 1, com m = 0 nesse ponto;\n(E) uma reta que sai da origem e passa por (1; 1,75).",
        "Com preço fixo por quilo, o valor pago é m = **1,75 · n**:\n- 0 kg custa R$ 0 → o gráfico passa pela **origem**;\n- cada quilo a mais aumenta o preço sempre em R$ 1,75 → o gráfico é uma **reta**;\n- 1 kg custa R$ 1,75 → a reta passa por (1; 1,75).\n\nO único gráfico assim é o da alternativa **E**.",
        {"A": "É uma curva: cada quilo a mais custaria menos que o anterior, o que contradiz o preço fixo.",
         "B": "A reta começa acima de zero: seria pagar algo mesmo sem comprar fruta nenhuma.",
         "C": "É uma curva: cada quilo a mais custaria mais que o anterior.",
         "D": "A reta começa em n = 1 com m = 0: 1 kg sairia de graça."},
        "Quanto custam 0 kg? E 2 kg? Os preços sobem sempre do mesmo tanto a cada quilo?",
        recs("152"),
        [cl(MAT, ALG, GRAF, "Gráfico de grandezas proporcionais"),
         cl(MAT, NUM, DEP, "Preço proporcional à massa")],
        prof("152",
             "reconhecer o gráfico de uma relação de proporcionalidade direta.",
             "a situação é do cotidiano e a regra é simples (preço vezes quilos).",
             "todos os gráficos passam por (1; 1,75); o aluno precisa olhar também a forma (reta ou curva) e o ponto de partida (origem).",
             "A H15 pede identificar a relação de dependência entre grandezas; aqui o passo decisivo é ligar o preço fixo por quilo a uma reta que sai da origem."),
        "Peça que os alunos montem uma tabela com o preço de 0, 1, 2, 3 e 4 kg dessa fruta, marquem os pontos num plano cartesiano e liguem-nos.",
        "Muitas feiras e supermercados vendem frutas por quilo, com balanças que calculam o preço a partir do valor do quilo.",
        recsp("152"),
        fontes("152")),
    "153": mc(
        "Dicas do Jornal Hoje (2010) para calcular comida e bebida em festas:\n- 250 g de carne por pessoa;\n- um copo americano de arroz rende para 4 pessoas;\n- 4 colheres de sopa de farofa por convidado;\n- uma garrafa de vinho serve 6 pessoas;\n- uma de cerveja serve 2;\n- uma de espumante serve 3.\nUm anfitrião vai receber **30 convidados**.\n\nA pergunta: de quanto ele deve dispor?\n\nA) 120 kg de carne, 7,5 copos de arroz, 120 colheres de farofa, 5 garrafas de vinho, 15 de cerveja e 10 de espumante\nB) 120 kg de carne, 7,5 copos de arroz, 120 colheres de farofa, 5 de vinho, 30 de cerveja e 10 de espumante\nC) 75 kg de carne, 7,5 copos de arroz, 120 colheres de farofa, 5 de vinho, 15 de cerveja e 10 de espumante\nD) 7,5 kg de carne, 7 copos de arroz, 120 colheres de farofa, 5 de vinho, 30 de cerveja e 10 de espumante\nE) 7,5 kg de carne, 7,5 copos de arroz, 120 colheres de farofa, 5 de vinho, 15 de cerveja e 10 de espumante",
        "Para 30 pessoas:\n- carne: 30 × 250 g = 7 500 g = **7,5 kg**\n- arroz: 30 ÷ 4 = **7,5 copos**\n- farofa: 30 × 4 = **120 colheres**\n- vinho: 30 ÷ 6 = **5 garrafas**\n- cerveja: 30 ÷ 2 = **15 garrafas**\n- espumante: 30 ÷ 3 = **10 garrafas**\n\nResposta **E**.",
        {"A": "Erra a carne: 120 kg seria 4 kg por pessoa.",
         "B": "Erra a carne (120 kg) e a cerveja (30 garrafas seria uma por pessoa).",
         "C": "Erra a conversão da carne: 7 500 g são 7,5 kg, não 75 kg.",
         "D": "Arredonda o arroz para 7 copos (falta meio) e conta uma garrafa de cerveja por pessoa."},
        "Faça uma conta por item. Lembre que 1 kg tem 1 000 g e que algumas dicas são \"por pessoa\" e outras \"para várias pessoas\".",
        recs("153"),
        [cl(MAT, NUM, RAZ, "Quantidades proporcionais ao número de pessoas"),
         cl(MAT, GEO, ESC, "Conversão de gramas em quilogramas")],
        prof("153",
             "calcular quantidades proporcionais ao número de convidados.",
             "as contas são simples multiplicações e divisões por números pequenos.",
             "há muitos itens; o aluno precisa converter gramas em quilos e distinguir \"por pessoa\" de \"serve tantas pessoas\".",
             "A H18 pede avaliar propostas de intervenção na realidade envolvendo variação de grandezas; aqui o passo decisivo é aplicar cada dica com a operação certa (multiplicar ou dividir)."),
        "Peça que os alunos planejem o lanche de uma festa da turma, criando as próprias regras de quantidade por pessoa e calculando o total.",
        "Segundo estimativas da FAO (agência da ONU para alimentação), cerca de um terço dos alimentos produzidos no mundo é perdido ou desperdiçado.",
        recsp("153"),
        fontes("153")),
    "154": mc(
        "O quadro mostra o percentual de medalhistas de ouro da OBMEP (Olimpíada Brasileira de Matemática das Escolas Públicas), por região, de 2005 a 2009. Na linha do Nordeste: 18% (2005), 19% (2006), 21% (2007), 15% (2008) e 19% (2009).\n\nA pergunta: qual o percentual médio de medalhistas de ouro do Nordeste nessas edições?\n\nA) 14,6%\nB) 18,2%\nC) 18,4%\nD) 19,0%\nE) 21,0%",
        "A média é a soma dividida pela quantidade de valores:\n18 + 19 + 21 + 15 + 19 = 92\n92 ÷ 5 = **18,4%**.\n\nResposta **C**.",
        {"A": "Não corresponde à média dos valores do Nordeste.",
         "B": "Fica perto, mas resulta de um erro na soma (91 ÷ 5 = 18,2).",
         "D": "É o valor que mais se repete (19%, a moda), não a média.",
         "E": "É o maior valor do Nordeste (2007), não a média."},
        "Some os cinco percentuais da linha do Nordeste e divida por 5.",
        recs("154"),
        [cl(MAT, EST, TEND, "Média aritmética"),
         cl(MAT, EST, DADOS, "Leitura de quadro")],
        prof("154",
             "calcular a média aritmética de cinco valores de uma linha do quadro.",
             "a conta é curta e os números são inteiros.",
             "o aluno precisa ler a linha certa do quadro; quem confunde a média com o valor que mais se repete marca D.",
             "A H27 pede calcular medidas de tendência central ou de dispersão de um conjunto de dados expressos em uma tabela de frequências de dados agrupados (não em classes) ou em gráficos; aqui o passo decisivo é somar os valores do Nordeste e dividir pela quantidade de anos."),
        "Peça que os alunos calculem a média de outra região do quadro e comparem as regiões: qual tem a maior média? E a maior variação?",
        "A OBMEP é realizada desde 2005 e é uma das maiores olimpíadas de matemática do mundo em número de participantes.",
        recsp("154"),
        fontes("154")),
    "155": mc(
        "Um navegante quer saber a distância do barco até a praia. Do ponto A, ele mira um ponto fixo P da praia sob um ângulo **α = 30°** com a trajetória. Seguindo em linha reta, chega ao ponto B, de onde vê P sob um ângulo **2α = 60°**. A distância percorrida foi **AB = 2 000 m**. A figura mostra o triângulo ABP, com a trajetória seguindo além de B.\n\nA pergunta: mantendo a mesma trajetória, qual será a menor distância do barco até P?\n\nA) 1 000 m\nB) 1 000√3 m\nC) 2 000·√3/3 m\nD) 2 000 m\nE) 2 000√3 m",
        "**1. O triângulo ABP é isósceles.** O ângulo de 60° em B é externo ao triângulo, e um ângulo externo é a soma dos dois internos não vizinhos: 60° = 30° + ângulo em P. Logo, o ângulo em P mede **30°**, igual ao de A. Então BP = AB = **2 000 m**.\n\n**2. A menor distância** de P à trajetória é a perpendicular PH baixada de P sobre a reta do barco. No triângulo retângulo BHP, com ângulo de 60° em B:\nPH = BP · sen 60° = 2 000 · √3/2 = **1 000√3 m** (cerca de 1 732 m).\n\nResposta **B**.",
        {"A": "Resulta de usar sen 30° em vez de sen 60°: 2 000 · 1/2 = 1 000.",
         "C": "Resulta de usar a tangente de 30° com AB: 2 000 · √3/3.",
         "D": "É a distância BP, do ponto B até P, não a menor distância da trajetória até P.",
         "E": "Resulta de multiplicar 2 000 por √3 em vez de por √3/2."},
        "Descubra primeiro o ângulo em P no triângulo ABP. Que tipo de triângulo ele é? Depois, a menor distância é a perpendicular de P até a trajetória.",
        recs("155"),
        [cl(MAT, GEO, TRIG, "Seno de 60° no triângulo retângulo"),
         cl(MAT, GEO, TRI, "Triângulo isósceles e ângulo externo")],
        prof("155",
             "calcular a menor distância do barco até P usando ângulo externo, triângulo isósceles e seno.",
             "os ângulos são notáveis (30° e 60°), com seno conhecido.",
             "a questão exige duas descobertas encadeadas: perceber que o triângulo ABP é isósceles (BP = 2 000 m) e que a menor distância é a perpendicular, não BP.",
             "A H8 pede resolver situação-problema que envolva conhecimentos geométricos de espaço e forma; aqui o passo decisivo é usar o ângulo externo para concluir que BP = AB."),
        "Peça que os alunos desenhem a situação em escala no caderno (por exemplo, 1 cm para 200 m), meçam a perpendicular com a régua e comparem com o valor calculado.",
        "Antes dos aparelhos de GPS, a navegação perto da costa usava medidas de ângulos até pontos fixos, como faróis, para calcular distâncias.",
        recsp("155"),
        fontes("155")),
    "156": mc(
        "Notícia (2010): comparando fevereiro com janeiro, o setor varejista da região metropolitana de São Paulo teve **aumento de 4 300 vagas**, totalizando **880 605 trabalhadores** com carteira assinada (em fevereiro). Suponha que o aumento seja sempre o mesmo nos seis primeiros meses. Sejam y o número de trabalhadores e x o mês (janeiro = 1, fevereiro = 2, e assim por diante).\n\nA pergunta: que expressão relaciona y e x?\n\nA) y = 4 300x\nB) y = 884 905x\nC) y = 872 005 + 4 300x\nD) y = 876 305 + 4 300x\nE) y = 880 605 + 4 300x",
        "O aumento é constante (4 300 por mês), então a relação é do tipo **y = b + 4 300x**.\n\nEm fevereiro (x = 2), y = 880 605:\n880 605 = b + 4 300 · 2\n880 605 = b + 8 600\nb = **872 005**\n\nA expressão é **y = 872 005 + 4 300x**. Confira com janeiro (x = 1): 872 005 + 4 300 = 876 305, que é 880 605 − 4 300. Resposta **C**.",
        {"A": "Ignora os trabalhadores que já existiam; daria só 8 600 em fevereiro.",
         "B": "Multiplica o total de março (884 905) pelo mês; os valores cresceriam muito rápido.",
         "D": "Usa o total de janeiro (876 305) como valor fixo; para x = 2, daria 884 905, e não 880 605.",
         "E": "Usa o total de fevereiro como valor fixo; para x = 2, daria 889 205."},
        "Teste cada expressão com x = 2: qual dá 880 605?",
        recs("156"),
        [cl(MAT, ALG, FUNC, "Função do 1º grau: taxa constante"),
         cl(MAT, ALG, GRAF, "Representação algébrica de uma situação")],
        prof("156",
             "obter a lei de uma função do 1º grau a partir de um valor e da taxa de variação.",
             "a taxa (4 300) aparece pronta no texto, e testar as alternativas com x = 2 resolve.",
             "o valor dado é o de fevereiro (x = 2), não o de janeiro; quem usa 880 605 ou 876 305 como termo fixo erra (D e E são as armadilhas).",
             "A H19 pede identificar representações algébricas que expressem a relação entre grandezas; aqui o passo decisivo é perceber que o termo fixo corresponde a x = 0, um mês antes de janeiro."),
        "Peça que os alunos montem a tabela de janeiro a junho com a expressão encontrada e marquem os pontos num gráfico.",
        "O Caged (Cadastro Geral de Empregados e Desempregados), do governo federal, divulga todo mês o saldo de contratações com carteira assinada no Brasil.",
        recsp("156"),
        fontes("156")),
    "157": mc(
        "Um jovem quer aplicar **R$ 500,00** por um mês e compara dois investimentos, conforme o quadro:\n- poupança: rendimento mensal de **0,560%**, isenta de imposto de renda;\n- CDB: rendimento mensal de **0,876%**, com imposto de renda de **4% sobre o ganho**.\n\nA pergunta: ao final de um mês, qual aplicação é mais vantajosa?\n\nA) a poupança, com montante de R$ 502,80\nB) a poupança, com montante de R$ 500,56\nC) o CDB, com montante de R$ 504,38\nD) o CDB, com montante de R$ 504,21\nE) o CDB, com montante de R$ 500,87",
        "**Poupança:** 0,560% de 500 = 500 × 0,0056 = R$ 2,80 → montante de **R$ 502,80**.\n\n**CDB:** 0,876% de 500 = 500 × 0,00876 = R$ 4,38 de ganho bruto.\nImposto: 4% de 4,38 = R$ 0,1752.\nGanho líquido: 4,38 − 0,1752 ≈ R$ 4,20 → montante de cerca de **R$ 504,20**.\n\nO CDB rende mais. A conta exata dá R$ 504,2048; a alternativa D traz R$ 504,21, um centavo de diferença por arredondamento. Resposta **D**.",
        {"A": "O montante da poupança está certo (R$ 502,80), mas é menor que o do CDB.",
         "B": "Soma 0,56 real em vez de 0,56% de 500.",
         "C": "É o montante do CDB sem descontar o imposto de renda.",
         "E": "Soma 0,876 real em vez de 0,876% de 500."},
        "Calcule o ganho de cada aplicação em reais. No CDB, desconte 4% do ganho antes de somar aos R$ 500,00.",
        recs("157"),
        [cl(MAT, NUM, POT, "Rendimento e imposto sobre o ganho"),
         cl(MAT, NUM, OPER, "Cálculo com decimais")],
        prof("157",
             "comparar duas aplicações calculando rendimento e desconto de imposto.",
             "as contas envolvem só um mês, sem juros compostos.",
             "o aluno precisa aplicar o imposto sobre o ganho, não sobre o total, e transformar percentuais com três casas decimais; quem esquece o imposto marca C.",
             "A H4 pede avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas; aqui o passo decisivo é descontar o imposto do ganho do CDB antes de comparar."),
        "Peça que os alunos pesquisem o rendimento atual da poupança e de um CDB e repitam a comparação com uma aplicação de R$ 1 000,00 por um ano.",
        "Desde 2012, a poupança rende 70% da taxa Selic mais a taxa referencial (TR) quando a Selic está em 8,5% ao ano ou menos; acima disso, rende 0,5% ao mês mais a TR.",
        recsp("157"),
        fontes("157")),
    "158": mc(
        "Tabela do Diário de Pernambuco (2010) com o valor da conta de luz antes e depois de uma redução da tarifa. Para consumidores **residenciais**, 185 kWh passaram a custar **R$ 85,56**. Para consumidores de **baixa renda**, 100 kWh passaram a custar **R$ 16,73**. Considere um consumidor de baixa renda que gastou 100 kWh e um residencial que gastou 185 kWh.\n\nA pergunta: depois da redução, qual a diferença aproximada entre o gasto desses consumidores com 1 kWh?\n\nA) R$ 0,27\nB) R$ 0,29\nC) R$ 0,32\nD) R$ 0,34\nE) R$ 0,61",
        "Preço de 1 kWh para cada um, com os valores de depois:\n- residencial: 85,56 ÷ 185 ≈ **R$ 0,46**\n- baixa renda: 16,73 ÷ 100 ≈ **R$ 0,17**\n\nDiferença: 0,4625 − 0,1673 ≈ **R$ 0,30**, mais perto de **R$ 0,29** (0,295) entre as alternativas. Resposta **B**.",
        {"A": "Fica longe da diferença calculada (cerca de R$ 0,295).",
         "C": "Fica acima da diferença calculada; com os valores de antes da redução, a diferença daria cerca de R$ 0,31.",
         "D": "Não corresponde à diferença entre os preços do kWh.",
         "E": "Não corresponde à diferença entre os preços do kWh; é mais que o próprio preço do kWh residencial."},
        "Divida o valor da conta pelo consumo de cada um, usando a coluna \"Depois\". Depois subtraia.",
        recs("158"),
        [cl(MAT, EST, DADOS, "Leitura de tabela de tarifas"),
         cl(MAT, NUM, RAZ, "Preço por unidade")],
        prof("158",
             "calcular o preço do kWh para dois tipos de consumidor a partir de uma tabela e comparar.",
             "as linhas necessárias estão destacadas no enunciado (100 kWh e 185 kWh).",
             "a tabela tem muitos dados (antes, depois, economia); o aluno precisa usar a coluna certa e fazer duas divisões com decimais.",
             "A H25 pede resolver problema com dados apresentados em tabelas ou gráficos; aqui o passo decisivo é transformar o valor da conta em preço por kWh antes de comparar."),
        "Peça que os alunos tragam uma conta de luz de casa e calculem o preço médio do kWh, comparando com os valores da tabela.",
        "A Tarifa Social de Energia Elétrica dá descontos na conta de luz de famílias de baixa renda inscritas no Cadastro Único.",
        recsp("158"),
        fontes("158")),
    "159": mc(
        "Duas empresas disputam a construção de uma rodovia:\n- a primeira cobra **R$ 100 000,00 por km** (n) mais um valor fixo de **R$ 350 000,00**;\n- a segunda cobra **R$ 120 000,00 por km** mais um valor fixo de **R$ 150 000,00**.\nAs duas têm a mesma qualidade.\n\nA pergunta: que equação permite achar a extensão da rodovia que torna indiferente escolher qualquer uma das propostas?\n\nA) 100n + 350 = 120n + 150\nB) 100n + 150 = 120n + 350\nC) 100(n + 350) = 120(n + 150)\nD) 100(n + 350 000) = 120(n + 150 000)\nE) 350(n + 100 000) = 150(n + 120 000)",
        "O custo de cada proposta é o preço por km vezes n, mais o valor fixo:\n- 1ª: 100 000n + 350 000\n- 2ª: 120 000n + 150 000\n\nÉ indiferente escolher quando os custos são iguais:\n100 000n + 350 000 = 120 000n + 150 000.\n\nDividindo tudo por 1 000 (valores em milhares de reais):\n**100n + 350 = 120n + 150**. Resposta **A**.\n\n(Resolvendo: 200 = 20n, n = 10 km.)",
        {"B": "Troca os valores fixos das duas empresas.",
         "C": "Soma o valor fixo aos quilômetros antes de multiplicar, como se cada km custasse também o valor fixo.",
         "D": "Mesmo erro da C, sem dividir por 1 000.",
         "E": "Troca os papéis: multiplica pelo valor fixo e soma o preço por km aos quilômetros."},
        "Escreva o custo total de cada empresa: preço por km vezes n, mais o valor fixo. Quando os dois custos são iguais?",
        recs("159"),
        [cl(MAT, ALG, EQ, "Equação do 1º grau: igualar custos"),
         cl(MAT, ALG, FUNC, "Função afim: parte fixa e parte variável")],
        prof("159",
             "montar a equação que iguala os custos de duas propostas com parte fixa e parte variável.",
             "a estrutura (preço por km vezes n, mais o fixo) é comum em problemas de comparação de planos.",
             "a alternativa certa está em milhares de reais, sem os zeros; o aluno precisa reconhecer que dividir tudo por 1 000 não muda a equação.",
             "A H23 pede avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos; aqui o passo decisivo é escrever cada custo como função de n e igualar."),
        "Peça que os alunos comparem dois planos de celular (com mensalidade fixa e preço por gigabyte extra) e calculem a partir de que uso um fica mais vantajoso que o outro.",
        "Obras públicas no Brasil são contratadas por licitação, regida desde 2021 pela Lei 14.133, a nova Lei de Licitações e Contratos.",
        recsp("159"),
        fontes("159")),
    "160": mc(
        "Uma pessoa aplicou certa quantia em ações. No primeiro mês, perdeu **30% do total**. No segundo mês, recuperou **20% do que havia perdido**. Depois disso, retirou o montante de **R$ 3 800,00**.\n\nA pergunta: qual era a quantia inicial?\n\nA) R$ 4 222,22\nB) R$ 4 523,80\nC) R$ 5 000,00\nD) R$ 13 300,00\nE) R$ 17 100,00",
        "Chame a quantia inicial de x.\n- 1º mês: perde 30% → perde 0,3x e fica com **0,7x**.\n- 2º mês: recupera 20% **do que perdeu** → 0,2 × 0,3x = 0,06x. Fica com 0,7x + 0,06x = **0,76x**.\n\nEntão 0,76x = 3 800 → x = 3 800 ÷ 0,76 = **R$ 5 000,00**.\n\nConfira: perdeu 1 500, ficou com 3 500, recuperou 20% de 1 500 = 300, ficou com 3 800. Resposta **C**.",
        {"A": "Resulta de tratar a recuperação como 20% do total inicial: perde 30% e recupera 20% → 0,9x = 3 800.",
         "B": "Resulta de aplicar os 20% sobre o que sobrou: 0,7x × 1,2 = 0,84x = 3 800.",
         "D": "Não corresponde a nenhuma leitura coerente das porcentagens; é muito maior que o valor retirado.",
         "E": "Não corresponde a nenhuma leitura coerente das porcentagens; é muito maior que o valor retirado."},
        "Atenção: os 20% são do que a pessoa perdeu, não do total. Teste a alternativa C de trás para a frente.",
        recs("160"),
        [cl(MAT, NUM, POT, "Perdas e ganhos percentuais sucessivos"),
         cl(MAT, ALG, EQ, "Equação do 1º grau")],
        prof("160",
             "calcular um valor inicial a partir de perdas e ganhos percentuais sucessivos.",
             "testar as alternativas de trás para a frente é rápido, e C dá números redondos.",
             "o aluno precisa notar que os 20% incidem sobre o valor perdido, e não sobre o total ou sobre o que sobrou (A e B são essas armadilhas).",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos; aqui o passo decisivo é calcular os 20% sobre a perda (0,3x) e montar 0,76x = 3 800."),
        "Peça que os alunos simulem uma aplicação de R$ 1 000,00 que cai 10% num mês e sobe 10% no seguinte e discutam por que o valor final não volta a R$ 1 000,00.",
        "O Ibovespa, principal índice da bolsa de valores brasileira, mede o desempenho médio das ações mais negociadas na B3.",
        recsp("160"),
        fontes("160")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

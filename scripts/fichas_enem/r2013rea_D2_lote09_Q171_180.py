#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 2º dia (caderno 6 cinza): fichas das questões 171 a 180 (Matemática).

Figuras conferidas nos blocos do banco e na página 30 do PDF do INEP: tabela de afastamentos por acidente de trabalho
(175); sequência de barcos (177: no bloco e no PDF renderizado aqui, as fichas aparecem como o sinal "¿"; a contagem
continua possível); gráfico do saldo devedor, de R$ 500 a cerca de R$ 1 040 em 6 meses (179). Contas refeitas nesta
sessão.
"""
from base import cl, mc, salvar
from r2013rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Firecrawl com só 4 créditos: abertas nesta sessão as páginas do Descomplica das Q173, Q175, Q178 e Q179 (letra
# publicada igual ao gabarito). As outras seis ficam com sem_letra (endereços da lista do índice,
# docs/status/listas/descomplica_2013rea_D2.txt; letra não vista).
registrar("171", "o-conselho-monetario-nacional-cmn-determinou-novas-regras-sobre-o-pagamento-minimo-da-fatura/", sem_letra=True)
registrar("172", "em-um-folheto-de-propaganda-foi-desenhada-uma-planta-de-um-apartamento-medindo-6-m-x-8-m-na-escala/", sem_letra=True)
registrar("173", "o-proprietario-de-uma-casa-de-espetaculos-observou-que-colocando-o-valor-da-entrada-r-1000/")
registrar("174", "uma-dona-de-casa-faz-um-comparativo-de-custos-para-decidir-se-ira-adquirir-uma-maquina-lavadora/", sem_letra=True)
registrar("175", "tabela-apresenta-os-registros-de-ocorrencia-de-acidentes-de-trabalho-por-categorias-economicas-no/")
registrar("176", "em-um-experimento-uma-cultura-de-bacterias-tem-sua-populacao-reduzida-pela-metade-cada-hora/", sem_letra=True)
registrar("177", "uma-fabrica-de-brinquedos-educativos-vende-uma-caixa-com-fichas-pretas-e-fichas-brancas-para-compor/", sem_letra=True)
registrar("178", "uma-caracteristica-interessante-som-e-sua-frequencia-quando-uma-fonte-sonora-se-aproxima/")
registrar("179", "um-trabalhador-possui-um-cartao-de-credito-que-em-determinado-mes-apresenta-o-saldo-devedor/")
registrar("180", "estimativa-numero-de-individuos-de-uma-populacao-de-animais-frequentemente-envolve-captura/", sem_letra=True)

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
RP = "razões e proporções"
PJ = "porcentagem e juros"
GUE = "grandezas, unidades de medida e escalas"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
SEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "171": mc(
        "O Conselho Monetário Nacional mudou as regras do pagamento mínimo da fatura do cartão: 15% a partir de agosto de 2011 e **20%** a partir de dezembro daquele ano. Um consumidor tinha, no vencimento de 01/03/2012, uma dívida de **R$ 1 000,00**. Sem pagamento total, são cobrados juros de **10%** sobre o saldo para a fatura seguinte. Ele paga sempre o mínimo e não faz novas compras.\n\nA pergunta: qual será a dívida em 01/05/2012?",
        "Em 2012 vale o mínimo de **20%**.\n1. Março: paga 20% de 1 000 = 200; sobram 800. Com juros de 10%: 800 × 1,1 = **880** (fatura de abril).\n2. Abril: paga 20% de 880 = 176; sobram 704. Com juros: 704 × 1,1 = **774,40** (fatura de maio).\nResposta **D**.",
        {"A": "600 é 1 000 − 2 × 200: tira 20% do valor inicial duas vezes e esquece os juros.",
         "B": "640 é 1 000 × 0,8 × 0,8: aplica os pagamentos de 20%, mas esquece os juros de 10%.",
         "C": "722,50 é 1 000 × 0,85 × 0,85: usa o mínimo antigo de 15% e esquece os juros.",
         "E": "874,22 é 1 000 × (0,85 × 1,1)²: aplica os juros, mas usa o mínimo antigo de 15%, que não vale mais em 2012."},
        "Qual porcentagem mínima vale em março de 2012? Faça mês a mês: pagar o mínimo, depois aplicar os juros sobre o que sobrou.",
        recs("171"),
        [cl(MAT, NUM, PJ, "Juros compostos e pagamento mínimo do cartão"),
         cl(MAT, NUM, PJ, "Porcentagens sucessivas")],
        prof("171",
             "aplicar porcentagens sucessivas (pagamento e juros) mês a mês.",
             "são só dois meses, e as contas dão valores exatos.",
             "o aluno precisa escolher a regra certa pela data (20% em 2012) e aplicar o pagamento antes dos juros; cada distrator troca uma dessas escolhas."),
        "Peça que os alunos simulem numa tabela a dívida de R$ 1 000 por 12 meses pagando só o mínimo e discutam o resultado.",
        "Os juros do rotativo do cartão de crédito costumam ser altos; pagar só o mínimo faz a dívida durar muito mais.",
        recsp("171"),
        fontes("171")),
    "172": mc(
        "A planta de um apartamento de **6 m × 8 m** foi desenhada num folheto na escala **1 : 50**. Como sobrou espaço, decidiram aumentar o desenho para a escala **1 : 40**.\n\nA pergunta: quanto aumentou, em cm², a área do desenho?",
        "1. Escala 1 : 50: 600 cm ÷ 50 = 12 cm e 800 cm ÷ 50 = 16 cm. Área: 12 × 16 = **192 cm²**.\n2. Escala 1 : 40: 600 ÷ 40 = 15 cm e 800 ÷ 40 = 20 cm. Área: 15 × 20 = **300 cm²**.\n3. Aumento: 300 − 192 = **108 cm²**. Resposta **B**.",
        {"A": "0,0108 é o mesmo aumento em m² (108 cm² = 0,0108 m²); a pergunta pede cm².",
         "C": SEM,
         "D": "300 cm² é a área nova do desenho, não o aumento.",
         "E": SEM},
        "Calcule as medidas do desenho em cada escala, em centímetros. Depois compare as duas áreas.",
        recs("172"),
        [cl(MAT, GEO, GUE, "Escala de plantas"),
         cl(MAT, GEO, "comprimentos, áreas e volumes", "Área de retângulo")],
        prof("172",
             "aplicar escalas em comprimentos e comparar as áreas resultantes.",
             "as divisões dão números inteiros (12, 16, 15, 20).",
             "é preciso converter metros para centímetros e calcular as duas áreas antes de subtrair; D atrai quem para na área nova."),
        "Peça que os alunos desenhem a planta da sala em duas escalas e comparem as áreas no papel.",
        "Anúncios de imóveis costumam trazer plantas desenhadas em escala.",
        recsp("172"),
        fontes("172")),
    "173": mc(
        "Com a entrada a **R$ 10,00**, uma casa de espetáculos sempre recebe **1 000 pessoas** e fatura R$ 10 000,00. A partir daí, a cada **R$ 2,00** de aumento no ingresso, vêm **40 pessoas a menos**. P é o número de pessoas e F, o faturamento.\n\nA pergunta: qual expressão dá F em função de P?",
        "1. Com n aumentos de R$ 2,00: preço v = 10 + 2n e público P = 1 000 − 40n.\n2. Da segunda: n = (1 000 − P) ÷ 40. Substituindo: v = 10 + 2 × (1 000 − P)/40 = 10 + 50 − P/20 = **60 − P/20**.\n3. Faturamento = preço × pessoas: F = (60 − P/20) · P = **−P²/20 + 60P**.\nConferindo com P = 1 000: F = −50 000 + 60 000 = 10 000. ✓ Resposta **A**.",
        {"B": "Tem os sinais trocados: com P = 1 000 daria F = −10 000, um faturamento negativo.",
         "C": "Esquece de dividir P² por 20: com P = 1 000 daria F = 200 000, e não 10 000.",
         "D": "O segundo termo perdeu o P: 60 não é faturamento; com P = 1 000 daria F = −49 940.",
         "E": "Esquece a divisão por 20 e troca os sinais."},
        "Escreva o preço em função do número de aumentos e depois em função de P. Teste cada alternativa com P = 1 000: deve dar F = 10 000.",
        recs("173"),
        [cl(MAT, ALG, FUNC, "Função do 2º grau: faturamento = preço × quantidade"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Preço e público em relação linear")],
        prof("173",
             "modelar uma situação com duas grandezas ligadas linearmente e obter uma função do 2º grau.",
             "testar as alternativas com P = 1 000 (F = 10 000) elimina todas menos A.",
             "montar a expressão exige escrever o preço em função de P, passo que muitos alunos não sabem fazer.",
             "No comentário publicado pelo Descomplica há um passo escrito como \"v = 60 – (P/2)\"; o resultado final (P/20) está certo."),
        "Mostre as duas estratégias: montar a expressão e testar as alternativas com um valor conhecido.",
        "Empresas de shows e eventos ajustam o preço dos ingressos conforme a procura esperada.",
        recsp("173"),
        fontes("173")),
    "174": mc(
        "Uma dona de casa compara, em 30 dias com **2 lavagens por dia**, a lavagem manual de louça e a máquina. À mão: **90 L** de água por lavagem. Na máquina: **16 L** de água e **0,9 kWh** por lavagem. A água custa **R$ 6,25 por m³** e a energia, **R$ 0,45 por kWh**. O detergente não entra na conta.\n\nA pergunta: em 30 dias, quanto a lavagem manual fica mais cara que a da máquina?",
        "São 30 × 2 = **60 lavagens**.\n1. Manual: 60 × 90 = 5 400 L = 5,4 m³ → 5,4 × 6,25 = **R$ 33,75**.\n2. Máquina, água: 60 × 16 = 960 L = 0,96 m³ → 0,96 × 6,25 = **R$ 6,00**.\n3. Máquina, energia: 60 × 0,9 = 54 kWh → 54 × 0,45 = **R$ 24,30**.\n4. Máquina total: 6,00 + 24,30 = R$ 30,30. Diferença: 33,75 − 30,30 = **R$ 3,45**. Resposta **B**.",
        {"A": "1,72 é a metade da diferença: considera só uma lavagem por dia (30 lavagens).",
         "C": SEM,
         "D": "9,45 é 33,75 − 24,30: esquece a água gasta pela máquina.",
         "E": "27,75 é 33,75 − 6,00: esquece a energia gasta pela máquina."},
        "Quantas lavagens há em 30 dias? Lembre que a máquina gasta água e energia. Quantos litros há em 1 m³?",
        recs("174"),
        [cl(MAT, GEO, GUE, "Conversão de litros em metros cúbicos"),
         cl(MAT, NUM, RP, "Custo por unidade (m³ e kWh)")],
        prof("174",
             "calcular e comparar custos com várias grandezas (água em m³, energia em kWh).",
             "cada conta é simples e o resultado é exato.",
             "é preciso lembrar das duas lavagens por dia, converter litros em m³ e somar água e energia da máquina; cada distrator esquece uma dessas etapas."),
        "Peça que os alunos leiam contas reais de água e luz e calculem o custo de uma atividade doméstica.",
        "As contas de água costumam cobrar pelo consumo em metros cúbicos, e as de luz, em quilowatts-hora.",
        recsp("174"),
        fontes("174")),
    "175": mc(
        "Tabela de afastamentos por acidente de trabalho em julho de 2001 (valores aproximados), com o número de empregados e de afastamentos por atividade. Entre elas: crédito, **524 000** empregados e **6 000** afastamentos; administração pública, **1 138 000** e **2 000**; serviços, 6 241 000 e 34 000; indústria pesada, 2 455 000 e 33 000; não classificado, 33 000 e 30.\n\nA pergunta: o grau de risco é a probabilidade de acidente na atividade. Qual atividade tem o menor risco?",
        "Risco = afastamentos ÷ empregados.\n- Administração pública: 2 000 ÷ 1 138 000 ≈ **0,18%**.\n- Crédito: 6 000 ÷ 524 000 ≈ 1,15%.\n- As demais atividades da tabela ficam entre cerca de 0,5% e 1,3%.\nA atividade de menor risco é a **administração pública**, com cerca de 0,18%. Resposta **D**.",
        {"A": "1,15% é de fato o risco do crédito, mas não é o menor.",
         "B": SEM,
         "C": "O número de empregados não mede o risco; o que importa é a proporção de afastamentos.",
         "E": "A conclusão está certa, mas o motivo não: o número absoluto de afastamentos não mede risco, e sim a proporção."},
        "Grau de risco é uma probabilidade. Divida os afastamentos pelos empregados em cada atividade e compare.",
        recs("175"),
        [cl(MAT, EST, "noções de probabilidade", "Probabilidade como frequência relativa"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de tabela")],
        prof("175",
             "comparar riscos usando frequências relativas, e não valores absolutos.",
             "a administração pública tem poucos afastamentos e muitos empregados, o que se percebe sem fazer todas as contas.",
             "E chega à atividade certa com o argumento errado (valor absoluto); o aluno precisa avaliar também a justificativa.",
             "A linha \"Não classificado\" (30 em 33 000, cerca de 0,09%) tem proporção menor, mas não é uma atividade em que se possa trabalhar; a resolução do Descomplica também a deixa de fora."),
        "Peça que os alunos calculem o risco de todas as atividades e as ordenem, discutindo a diferença entre número absoluto e proporção.",
        "Normas de segurança do trabalho e equipamentos de proteção individual ajudam a reduzir acidentes.",
        recsp("175"),
        fontes("175")),
    "176": mc(
        "Num experimento, a população de uma cultura de bactérias cai **pela metade a cada hora**, por causa de um bactericida.\n\nA pergunta: que tipo de função modela o número de bactérias em função do tempo?",
        "Cair pela metade a cada hora é multiplicar sempre por 1/2: N(t) = N₀ · (1/2)ᵗ. A variável t está no expoente, por isso é uma função **exponencial** (decrescente). Resposta **E**.",
        {"A": "Na função afim a população diminuiria sempre a mesma quantidade por hora; aqui ela diminui sempre na mesma proporção.",
         "B": "Seno é uma função periódica, que sobe e desce; a população só diminui.",
         "C": "Cosseno também é periódica, como o seno.",
         "D": "A população diminui com o tempo; uma função crescente não serve. E a logarítmica não tem a variável no expoente."},
        "Se a população cai pela metade a cada hora, quanto sobra depois de 1, 2 e 3 horas? Onde aparece o tempo nessa conta?",
        recs("176"),
        [cl(MAT, ALG, FUNC, "Função exponencial decrescente"),
         cl(MAT, ALG, "gráficos e funções", "Escolha do modelo de função")],
        prof("176",
             "reconhecer uma situação de crescimento ou decrescimento exponencial.",
             "a expressão \"pela metade a cada hora\" é um caso clássico de exponencial.",
             "A atrai quem confunde diminuir \"a mesma quantidade\" (afim) com diminuir \"na mesma proporção\" (exponencial)."),
        "Peça que os alunos façam a tabela e o gráfico da população por 6 horas, partindo de 6 400 bactérias.",
        "Modelos exponenciais também descrevem o decaimento de substâncias radioativas e a eliminação de medicamentos pelo corpo.",
        recsp("176"),
        fontes("176")),
    "177": mc(
        "Uma caixa de fichas pretas e brancas ensina a montar uma sequência de barcos. Cada figura tem uma vela em forma de triângulo e um casco em forma de retângulo. Na 1ª figura: vela com 1 ficha, casco com 1 fileira de 2. Na 2ª: vela com 1 + 2 = 3, casco com 2 fileiras de 3. Na 3ª: vela com 1 + 2 + 3 = 6, casco com 3 fileiras de 4. Na 4ª: vela com 10, casco com 4 fileiras de 5.\n\nA pergunta: quantas fichas são necessárias para formar a 15ª figura?",
        "Na figura n:\n- **Vela:** 1 + 2 + ... + n = n(n + 1)/2.\n- **Casco:** n fileiras de (n + 1) fichas = n(n + 1).\nPara n = 15: vela = 15 × 16 ÷ 2 = **120**; casco = 15 × 16 = **240**. Total: 120 + 240 = **360**. Resposta **E**.",
        {"A": SEM,
         "B": SEM,
         "C": "120 é só a vela da 15ª figura; falta o casco.",
         "D": "240 é só o casco da 15ª figura; falta a vela."},
        "Conte separadamente a vela e o casco nas quatro figuras. Que padrão cada parte segue?",
        recs("177"),
        [cl(MAT, NUM, "sequências e progressões", "Padrão de figuras e números triangulares"),
         cl(MAT, ALG, "equações e inequações", "Generalização com expressão algébrica")],
        prof("177",
             "generalizar um padrão de figuras dividindo-o em partes (triângulo e retângulo).",
             "separar vela e casco deixa cada padrão simples.",
             "o aluno precisa ver duas regras diferentes, uma para cada parte do barco; C e D são cada uma das partes sozinha.",
             "Na figura do banco, as fichas aparecem como o sinal \"¿\" no lugar de círculos; a contagem não muda, mas vale avisar a turma."),
        "Peça que os alunos montem as quatro primeiras figuras com tampinhas e registrem numa tabela as fichas da vela, do casco e o total.",
        "Atividades com padrões de figuras são usadas para introduzir a álgebra nas escolas.",
        recsp("177"),
        fontes("177")),
    "178": mc(
        "Efeito Doppler: quando a fonte de som se aproxima do ouvinte, ele ouve uma frequência maior que a da fonte parada (ƒ); quando ela se afasta, uma frequência menor. Em quatro experimentos, as frequências ouvidas foram: ƒ₁ = 1,1ƒ; ƒ₂ = 0,99ƒ₁; ƒ₁ = 0,9ƒ₃; ƒ₄ = 0,9ƒ.\n\nA pergunta: em quais experimentos a fonte se afastou do ouvinte?",
        "Basta comparar cada frequência com ƒ (fonte parada): menor que ƒ = afastou.\n1. ƒ₁ = **1,1ƒ** > ƒ → aproximou.\n2. ƒ₂ = 0,99 × 1,1ƒ = **1,089ƒ** > ƒ → aproximou.\n3. ƒ₃ = ƒ₁ ÷ 0,9 = 1,1ƒ ÷ 0,9 ≈ **1,22ƒ** > ƒ → aproximou.\n4. ƒ₄ = **0,9ƒ** < ƒ → afastou.\nSó no experimento 4. Resposta **E**.",
        {"A": "Nos experimentos 1, 2 e 3 a frequência ouvida é maior que ƒ: a fonte se aproximou.",
         "B": "ƒ₂ e ƒ₃ são maiores que ƒ; o fator 0,99 e o 0,9 comparam com ƒ₁, não com ƒ.",
         "C": "ƒ₂ é menor que ƒ₁, mas ainda é maior que ƒ (1,089ƒ); a comparação deve ser feita com ƒ.",
         "D": "ƒ₁ = 0,9ƒ₃ quer dizer que ƒ₃ é maior que ƒ₁, e não menor."},
        "Escreva cada frequência como um número vezes ƒ. Quais ficaram menores que 1 vez ƒ?",
        recs("178"),
        [cl(MAT, NUM, RP, "Comparação de grandezas por fatores multiplicativos"),
         cl(MAT, NUM, "desigualdades", "Comparação com um valor de referência")],
        prof("178",
             "comparar grandezas escritas em relação umas às outras, reduzindo todas a uma mesma referência (ƒ).",
             "o enunciado explica o efeito Doppler, e as contas são multiplicações e uma divisão.",
             "as relações estão encadeadas (ƒ₂ depende de ƒ₁; ƒ₁ é escrita a partir de ƒ₃); quem compara com a frequência errada cai em B, C ou D."),
        "Peça que os alunos escrevam todas as frequências na forma k · ƒ e as ordenem numa reta.",
        "O efeito Doppler é usado em radares de velocidade e em exames de ultrassom que medem o fluxo do sangue.",
        recsp("178"),
        fontes("178")),
    "179": mc(
        "Um trabalhador ficou 6 meses sem pagar a fatura do cartão, sem fazer novas compras, com juros e encargos a cada mês. O gráfico mostra o saldo devedor: começa em **R$ 500** (mês 0), passa por cerca de R$ 560 (mês 1), R$ 635, R$ 725, R$ 825, R$ 930 e chega a cerca de **R$ 1 040** no mês 6. Os pontos formam uma curva que sobe cada vez mais rápido.\n\nA pergunta: como são o saldo devedor inicial, a parcela mensal de juros e a taxa de juros?",
        "1. **Saldo inicial:** o gráfico começa em **R$ 500,00**.\n2. **Parcela de juros:** os aumentos mensais crescem (cerca de 60, 75, 90, 100...), então a parcela é **variável** (juros compostos).\n3. **Taxa:** com 10% ao mês, a dívida seria 500 × 1,1⁶ ≈ R$ 886 em 6 meses. Como chegou a cerca de R$ 1 040, a taxa é **superior a 10%** ao mês.\nResposta **C**.",
        {"A": "Os aumentos mensais crescem, então a parcela não é constante; e a taxa passa de 10%.",
         "B": "R$ 560,00 é o saldo depois do 1º mês, não o inicial.",
         "D": "R$ 560,00 é o saldo do 1º mês, e a parcela não é constante.",
         "E": "Com 10% ao mês a dívida chegaria a cerca de R$ 886, abaixo dos cerca de R$ 1 040 do gráfico; a taxa é maior que 10%."},
        "Onde o gráfico começa? Os aumentos de um mês para outro são iguais ou crescem? Quanto seria a dívida com 10% ao mês?",
        recs("179"),
        [cl(MAT, NUM, PJ, "Juros compostos"),
         cl(MAT, ALG, "gráficos e funções", "Leitura de gráfico de crescimento")],
        prof("179",
             "interpretar o gráfico de uma dívida com juros compostos e estimar a taxa comparando com um valor de referência.",
             "o saldo inicial e o crescimento cada vez maior se veem no gráfico.",
             "para saber se a taxa passa de 10%, é preciso calcular 1,1⁶ (ou testar mês a mês); E atrai quem acerta as duas primeiras partes e chuta a taxa."),
        "Peça que os alunos simulem a dívida de R$ 500 com taxas de 10% e 15% ao mês e comparem com o gráfico.",
        "Programas de renegociação de dívidas costumam oferecer descontos nos juros acumulados por atraso.",
        recsp("179"),
        fontes("179")),
    "180": mc(
        "Para estimar o tamanho de uma população de animais, captura-se e marca-se um grupo, que é solto. Depois, faz-se uma segunda captura e vê-se quantos já estavam marcados. A fórmula é **m₂/n₂ = n₁/N**: n₁ = marcados na 1ª amostragem; n₂ = capturados na 2ª amostragem (o texto diz \"marcados na segunda amostragem\"); m₂ = indivíduos da 2ª amostragem que já tinham marca; N = população estimada. Na contagem: n₁ = **120**; n₂ = **150**; m₂ = **100**.\n\nA pergunta: qual é o número estimado de indivíduos da população?",
        "Substituindo na fórmula: 100/150 = 120/N.\nN = 120 × 150 ÷ 100 = 18 000 ÷ 100 = **180**. Resposta **B**.\n(Ideia: na 2ª captura, 2/3 já tinham marca; então os 120 marcados devem ser cerca de 2/3 da população.)",
        {"A": SEM,
         "C": "125 é 100 × 150 ÷ 120: troca n₁ por m₂ na fórmula.",
         "D": SEM,
         "E": "80 é 120 × 100 ÷ 150: inverte a fração da fórmula."},
        "Que fração da segunda captura já tinha marca? Se os 120 marcados representam essa mesma fração da população, quanto é a população?",
        recs("180"),
        [cl(MAT, NUM, RP, "Proporção e regra de três"),
         cl(MAT, EST, "noções de probabilidade", "Estimativa por amostragem (captura e recaptura)")],
        prof("180",
             "aplicar uma fórmula de proporção dada no enunciado a um contexto de biologia.",
             "a fórmula já vem pronta, e a conta é uma regra de três.",
             "as definições de n₂ e m₂ são parecidas (e o texto chama n₂ de \"marcados\" na 2ª amostragem); quem troca os valores de lugar chega a C ou E.",
             "O enunciado define n₂ como \"número de indivíduos marcados na segunda amostragem\"; pelo método, é o número de indivíduos capturados nela. Vale explicar à turma."),
        "Simule a captura e recaptura com feijões num pote: marque alguns, misture, retire uma amostra e estime o total.",
        "O método de captura e recaptura é usado em estudos de fauna para estimar o tamanho de populações de animais.",
        recsp("180"),
        fontes("180")),
}

salvar(PROVA, F)

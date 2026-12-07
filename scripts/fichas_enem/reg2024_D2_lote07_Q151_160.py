#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 151 a 160."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D2_CD7"
MAT = "Matemática"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-2-10-11-2024-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2024"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/segundo-dia/{s}/"
DS = {
    151: "medida-da-area-vao-aberto-nessa-maquete-em-centimetro-quadrado-e",
    153: "qual-e-representacao-decimal-da-taxa-percentual-desse-crescimento-populacional",
    154: "o-tempo-medio-em-minuto-necessario-para-leitura-completa-de-um-contrato-de-servico-dentre-os",
    155: "o-proprietario-imovel-devera-adquirir-o-sensor-tipo-2",
    158: "o-valor-minimo-em-real-ser-gasto-pelo-agricultor-e",
}
for n, s in DS.items():
    novo(f"desc{n}", f"Questão {n}: resolução (Descomplica)", DESC.format(s=s), "comentario")
for n in (151, 152, 153, 154, 156, 157, 158, 159, 160):
    novo(f"ass{n}", f"Questão {n}: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
for n in (151, 152, 156, 160):
    novo(f"pol{n}", f"Questão {n}: resolução (Poliedro Resolve)", POL.format(n=n), "comentario")
novo("profez155", "Questão 155: resolução (Profez)", "https://profez.com.br/questoes-enem/2024/matematica/um-proprietario-pretende-instalar-um-sensor-de-presenca-para-a-protecao-de-seu-imovel-o-2", "comentario")

novo("escala", "Escala (medidas)", "https://pt.wikipedia.org/wiki/Escala_(medidas)", "wikipedia")
novo("maquete", "Maquete", "https://pt.wikipedia.org/wiki/Maquete", "wikipedia")
novo("balanca", "Balança comercial", "https://pt.wikipedia.org/wiki/Balan%C3%A7a_comercial", "wikipedia")
novo("porcentagem", "Porcentagem", "https://pt.wikipedia.org/wiki/Porcento", "wikipedia")
novo("tend_central", "Tendência central (média, mediana e moda)", "https://pt.wikipedia.org/wiki/Tend%C3%AAncia_central", "wikipedia")
novo("moda", "Moda (estatística)", "https://pt.wikipedia.org/wiki/Moda_(estat%C3%ADstica)", "wikipedia")
novo("mediana", "Mediana (estatística)", "https://pt.wikipedia.org/wiki/Mediana_(estat%C3%ADstica)", "wikipedia")
novo("area_circulo", "Área de um círculo (inclui o setor circular)", "https://pt.wikipedia.org/wiki/%C3%81rea_de_um_c%C3%ADrculo", "wikipedia")
novo("funcao_afim", "Função afim", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_afim", "wikipedia")
novo("vazao", "Vazão", "https://pt.wikipedia.org/wiki/Vaz%C3%A3o", "wikipedia")
novo("fluxo_vol", "Fluxo volumétrico (volume por área e por tempo)", "https://pt.wikipedia.org/wiki/Fluxo_volum%C3%A9trico", "wikipedia")
novo("fluxo_fis", "Fluxo (física)", "https://pt.wikipedia.org/wiki/Fluxo_(f%C3%ADsica)", "wikipedia")

F = {
    "151": mc(
        "O vão aberto da nova sede do Museu Whitney tem **1.672 m²** de área real. A maquete está na escala **1 : 200**.\n\nA pergunta: qual a área desse vão na maquete, em **centímetros quadrados**?",
        "A escala 1 : 200 vale para **comprimentos**. Para **áreas**, a razão é o quadrado: 1 : 200² = **1 : 40.000**.\n\n**1. Área na maquete em m²:** 1.672 ÷ 40.000 = **0,0418 m²**.\n\n**2. Converter para cm²:** 1 m² = 100 cm × 100 cm = 10.000 cm². Então 0,0418 × 10.000 = **418 cm²**. Resposta **E**.",
        {"A": "4,18 sai de converter 0,0418 m² multiplicando por 100 (como se 1 m² valesse 100 cm²). O fator certo é 10.000.",
         "B": "8,36 é 1.672 ÷ 200: usa a escala **linear** na área, sem elevar ao quadrado (e sem converter a unidade).",
         "C": "Não encontramos uma conta com os dados que leve a 41,80. Ele é 1/10 do valor correto.",
         "D": "Não encontramos uma conta com os dados que leve a 83,60. Ele é dez vezes 1.672 ÷ 200, mas não identificamos o erro que produziria esse fator."},
        "Escala de comprimento **k** → escala de área **k²** (e de volume **k³**). E lembre: 1 m² = **10.000 cm²**.",
        [rec("escala", "correta"), rec("maquete", "enunciado"), rec("ass151", "analise", "Plataforma Assaad"), rec("desc151", "B", "Descomplica"), rec("pol151", "A", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala de áreas (quadrado da escala linear) e conversão m² → cm²"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Razão de semelhança e razão entre áreas")],
        "**Objetivo:** aplicar escala a uma área e converter unidades de área.\n\n**O que facilita:** a escala é um número redondo.\n\n**O que dificulta:** são dois \"quadrados\" a lembrar (escala ao quadrado e 1 m² = 10.000 cm²). Esquecer o primeiro leva a B; errar o segundo leva a A. Conferimos em Python as origens de A e B.\n\n**Dados do INEP:** H11 (utilizar a noção de escalas na leitura de representação de situação do cotidiano); dificuldade alta (nota 825, na escala de Matemática).",
        "Desenhe um quadrado de 2 cm e outro de 4 cm (escala 1 : 2). Conte quantos quadradinhos de 1 cm² cabem em cada: 4 e 16. A área quadruplicou, não dobrou. Depois volte à maquete do museu.",
        "Maquetes físicas e digitais continuam sendo usadas por arquitetos para apresentar projetos; impressoras 3D tornaram mais fácil produzir modelos em escala.",
        recp("escala", "maquete"),
        (DESC.format(s=DS[151]), ASS.format(n=151), POL.format(n=151))),
    "152": mc(
        "O gráfico mostra exportações e importações do Brasil, em bilhões de dólares, de junho de 2009 a junho de 2010. O **saldo** da balança comercial é **exportações − importações**. Três meses foram destacados: S₁ (jun/2009), S₂ (jan/2010) e S₃ (jun/2010).\n\nA pergunta: qual a ordem dos saldos, do maior para o menor?",
        "Leia as duas curvas em cada mês e faça a diferença:\n- **S₁ (jun/2009):** exportações ≈ 14,5; importações ≈ 10,1 → saldo ≈ **+4,4**.\n- **S₂ (jan/2010):** exportações ≈ 11,3; importações ≈ 11,6 → as importações superam as exportações → saldo **negativo** (≈ −0,3).\n- **S₃ (jun/2010):** 17,1 − 14,8 = **+2,3**.\n\nDo maior para o menor: **S₁, S₃, S₂**. Resposta **A**.\n\nDica visual: o saldo é a **distância vertical** entre as curvas (a faixa sombreada). Ela é mais larga em jun/2009, e em jan/2010 a linha de exportações fica abaixo da de importações.",
        {"B": "Coloca S₂ em primeiro, mas em jan/2010 as importações superaram as exportações: é o único saldo negativo, portanto o menor.",
         "C": "Também coloca S₂ como maior, quando ele é o único negativo.",
         "D": "S₃, S₁, S₂ é a ordem dos valores de **exportação** (17,1; 14,5; 11,3), não dos saldos.",
         "E": "S₃, S₂, S₁ é a ordem dos valores de **importação** (14,8; 11,6; 10), não dos saldos."},
        "Saldo é **diferença** entre as curvas, não a altura de uma delas. Procure no gráfico onde a faixa entre as linhas é mais larga.",
        [rec("balanca", "correta"), rec("ass152", "analise", "Plataforma Assaad"), rec("pol152", "D", "Poliedro")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de linhas: diferença entre duas séries (saldo comercial)")],
        "**Objetivo:** extrair diferenças entre duas séries num gráfico de linhas.\n\n**O que facilita:** o último ponto tem os valores escritos e a faixa sombreada ajuda.\n\n**O que dificulta:** ordenar pela altura de uma das curvas em vez da diferença (D e E) e perceber o saldo negativo em janeiro de 2010.\n\n**Dados do INEP:** H25 (resolver problema com dados apresentados em tabelas ou gráficos); dificuldade fácil (nota 635, na escala de Matemática).",
        "Projete o gráfico e peça que os alunos meçam com uma régua a distância entre as curvas nos três meses. Depois discuta o que significa saldo negativo (déficit) para um país.",
        "O Ministério do Desenvolvimento, Indústria, Comércio e Serviços divulga mensalmente o saldo da balança comercial brasileira, que tem sido positivo nos últimos anos, puxado por exportações de commodities.",
        recp("balanca"),
        (ASS.format(n=152), POL.format(n=152))),
    "153": mc(
        "Uma cidade teve crescimento populacional de **135,25%** em dez anos.\n\nA pergunta: qual a representação **decimal** dessa taxa percentual?",
        "\"Por cento\" significa \"dividido por 100\". Então:\n135,25% = 135,25 ÷ 100 = **1,3525**.\n\n(Uma taxa acima de 100% dá decimal maior que 1: a população mais que dobrou.) Resposta **D**.",
        {"A": "13.525 multiplica por 100 em vez de dividir.",
         "B": "135,25 é o próprio número da porcentagem, sem a divisão por 100.",
         "C": "13,525 divide por 10, não por 100.",
         "E": "0,13525 divide por 1.000. Esse valor representaria 13,525%."},
        "Para passar de porcentagem para decimal, **divida por 100** (ande duas casas com a vírgula para a esquerda): 135,25% → 1,3525.",
        [rec("porcentagem", "correta"), rec("ass153", "analise", "Plataforma Assaad"), rec("desc153", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Conversão de taxa percentual em número decimal")],
        "**Objetivo:** converter uma porcentagem em decimal.\n\n**O que facilita:** é um procedimento básico.\n\n**O que dificulta:** porcentagem maior que 100% causa estranhamento, e o aluno pode duvidar de que o decimal seja maior que 1.\n\n**Observação:** uma das resoluções consultadas (Plataforma Assaad) faz a conta certa (1,3525), mas no comentário chega a indicar a alternativa B; o gabarito oficial é D.\n\n**Dados do INEP:** H1 (reconhecer, no contexto social, diferentes significados e representações dos números e operações); dificuldade mediana (nota 659, na escala de Matemática).",
        "Peça que os alunos convertam 50%, 100%, 135,25% e 250% em decimal e interpretem cada um com uma população de 1.000 pessoas. Fica claro que 135,25% de crescimento significa somar 1.352,5 pessoas a cada 1.000.",
        "Taxas de crescimento acima de 100% aparecem em notícias sobre cidades que se expandiram rápido, preços de alimentos e uso de tecnologias novas; lê-las corretamente evita interpretações erradas.",
        recp("porcentagem"),
        (DESC.format(s=DS[153]), ASS.format(n=153))),
    "154": mc(
        "Um quadro mostra o tempo, em minutos, para ler os contratos de seis serviços digitais: **36, 17, 27, 13, 13 e 13**.\n\nA pergunta: qual o tempo **médio**, com uma casa decimal?",
        "Média aritmética = soma ÷ quantidade:\n36 + 17 + 27 + 13 + 13 + 13 = **119** minutos.\n119 ÷ 6 ≈ **19,8** minutos. Resposta **C**.",
        {"A": "13,0 é a **moda** (o valor que mais se repete), não a média.",
         "B": "15,0 é a **mediana** (média dos dois valores centrais, 13 e 17, com os dados em ordem).",
         "D": "20,0 é uma aproximação grosseira de 19,8; o enunciado pede uma casa decimal.",
         "E": "23,3 é a média dos valores **sem repetição** (36, 17, 27 e 13): 93 ÷ 4 ≈ 23,3. O valor 13 aparece três vezes e precisa ser contado três vezes."},
        "Na média, **todo valor entra**, inclusive os repetidos. E não confunda as três medidas: média (soma ÷ n), mediana (o do meio) e moda (o que mais aparece).",
        [rec("tend_central", "correta"), rec("moda", "A"), rec("mediana", "B"), rec("ass154", "E", "Plataforma Assaad"), rec("desc154", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média aritmética de dados com valores repetidos; distinção entre média, mediana e moda")],
        "**Objetivo:** calcular a média aritmética de dados em tabela.\n\n**O que facilita:** são só seis valores.\n\n**O que dificulta:** as alternativas trazem as outras medidas (moda, mediana) e a média sem repetição, todas conferidas em Python.\n\n**Dados do INEP:** H27 (calcular medidas de tendência central ou de dispersão de um conjunto de dados expressos em uma tabela de frequências de dados agrupados (não em classes) ou em gráficos); dificuldade fácil (nota 584, na escala de Matemática).",
        "Peça que cada aluno cronometre a leitura de um mesmo parágrafo; calculem média, mediana e moda da turma e discutam qual representa melhor o \"tempo típico\".",
        "Leis de proteção de dados e defesa do consumidor exigem que termos de uso sejam claros; pesquisas mostram que a maioria das pessoas aceita contratos digitais sem ler, justamente pelo tempo necessário.",
        recp("tend_central", "moda", "mediana"),
        (DESC.format(s=DS[154]), ASS.format(n=154))),
    "155": mc(
        "A área coberta por um sensor de presença é um **setor circular** de ângulo α e raio R. Quanto maior a área, maior o preço. Há cinco tipos:\nI (15°, 20 m), II (30°, 22 m), III (40°, 12 m), IV (60°, 16 m), V (90°, 10 m). Use π = 3.\n\nA pergunta: qual sensor cobre **pelo menos 70 m²** com o **menor preço**?",
        "Área do setor = (α ÷ 360) × π × R².\n- I: (15/360) × 3 × 400 = **50 m²**;\n- II: (30/360) × 3 × 484 = **121 m²**;\n- III: (40/360) × 3 × 144 = **48 m²**;\n- IV: (60/360) × 3 × 256 = **128 m²**;\n- V: (90/360) × 3 × 100 = **75 m²**.\n\nCobrem 70 m² ou mais: II, IV e V. Como preço maior acompanha área maior, o mais barato entre eles é o de **menor área**: o tipo **V** (75 m²). Resposta **E**.",
        {"A": "O tipo I cobre só 50 m², menos que os 70 m² exigidos.",
         "B": "O tipo II cobre 121 m² (atende), mas é mais caro que o V, que também atende com área menor.",
         "C": "O tipo III cobre só 48 m², a menor área de todas.",
         "D": "O tipo IV tem a **maior** área (128 m²): atende, mas é o mais caro."},
        "\"Menor preço que atende ao mínimo\" = calcule todas as opções, **descarte** as que não atingem 70 m² e escolha a **menor** entre as que sobram.",
        [rec("area_circulo", "correta"), rec("desc155", "analise", "Descomplica"), rec("profez155", "D", "Profez")],
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Área de setor circular proporcional ao ângulo"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Comparação de áreas com restrição mínima")],
        "**Objetivo:** calcular áreas de setores circulares e escolher a opção que cumpre um mínimo com menor custo.\n\n**O que facilita:** π = 3 e ângulos que são frações simples de 360°.\n\n**O que dificulta:** são cinco cálculos e uma decisão com duas condições (pelo menos 70 m² e menor preço). Quem escolhe a maior área marca D.\n\n**Dados do INEP:** H9 (utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano); dificuldade alta (nota 790, na escala de Matemática).",
        "Recorte setores de papel com ângulos de 30°, 60° e 90° e raios diferentes. Os alunos estimam qual tem mais área antes de calcular; o setor \"comprido e fino\" (tipo I) costuma enganar.",
        "Sensores de presença são usados em iluminação automática de corredores e garagens para economizar energia; o ângulo e o alcance indicados na embalagem definem a área coberta.",
        recp("area_circulo"),
        (DESC.format(s=DS[155]), "https://profez.com.br/questoes-enem/2024/matematica/um-proprietario-pretende-instalar-um-sensor-de-presenca-para-a-protecao-de-seu-imovel-o-2")),
    "156": mc(
        "Um aplicativo de transporte cobra **R$ 2,00 fixos**, mais **R$ 0,26 por minuto** (T) e **R$ 1,40 por quilômetro** (D).\n\nA pergunta: qual expressão dá o valor V da viagem?",
        "Some as três partes:\n- valor fixo: **2,00** (não depende de nada, entra sozinho);\n- tempo: 0,26 por minuto → **0,26T**;\n- distância: 1,40 por km → **1,40D**.\n\n**V = 2,00 + 0,26T + 1,40D**. Resposta **B**.",
        {"A": "Multiplica o valor fixo por F, como se a tarifa base fosse uma variável. A tarifa já é o próprio R$ 2,00.",
         "C": "Esquece o preço por quilômetro: cada km custa R$ 1,40, não R$ 1,00.",
         "D": "Esquece a tarifa fixa de R$ 2,00.",
         "E": "É só a forma geral (fixo + tempo + distância), sem os preços do aplicativo; T e D precisam ser multiplicados pelas tarifas."},
        "Em expressões de preço: **valor fixo** entra sozinho; cada **variável** aparece multiplicada pelo seu preço unitário.",
        [rec("funcao_afim", "correta"), rec("ass156", "analise", "Plataforma Assaad"), rec("pol156", "A", "Poliedro")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Expressão algébrica de preço com parte fixa e partes variáveis (função afim de duas variáveis)")],
        "**Objetivo:** traduzir uma regra de cobrança em expressão algébrica.\n\n**O que facilita:** os valores estão todos no texto.\n\n**O que dificulta:** a letra F do texto (tarifa base) atrai a alternativa A.\n\n**Dados do INEP:** H19 (identificar representações algébricas que expressem a relação entre grandezas); dificuldade fácil (nota 618, na escala de Matemática).",
        "Peça que os alunos calculem o preço de uma corrida de 20 minutos e 8 km, e depois comparem dois aplicativos com tarifas diferentes: qual compensa para viagens curtas e qual para longas?",
        "Aplicativos de transporte usam tarifas dinâmicas que mudam o preço por minuto e por quilômetro conforme a demanda; a estrutura da expressão, porém, continua a mesma.",
        recp("funcao_afim"),
        (ASS.format(n=156), POL.format(n=156))),
    "157": mc(
        "Uma doceira cobra **R$ 10,00 de entrega** e **R$ 25,00 por porção**. A entrega vai passar a **R$ 15,00**, e o preço da porção vai mudar de modo que **5 porções** continuem custando o mesmo total.\n\nA pergunta: qual será o novo preço da porção?",
        "**1. Total atual para 5 porções:** 10 + 5 × 25 = **R$ 135,00**.\n\n**2. Novo total igual:** 15 + 5p = 135 → 5p = 120 → **p = R$ 24,00**. Resposta **C**.\n\nRaciocínio rápido: a entrega subiu R$ 5,00; esses R$ 5,00 são \"devolvidos\" nas 5 porções, R$ 1,00 em cada.",
        {"A": "Não encontramos uma conta com os dados que leve a R$ 12,50. Com esse preço, 5 porções mais a entrega custariam R$ 77,50, muito abaixo de R$ 135,00.",
         "B": "R$ 20,00 desconta os R$ 5,00 do aumento da entrega de **cada** porção (25 − 5). O desconto deve ser dividido pelas 5 porções.",
         "D": "R$ 30,00 **soma** os R$ 5,00 ao preço da porção, aumentando o total em vez de mantê-lo.",
         "E": "R$ 37,50 aumenta a porção em 50%, a mesma porcentagem de aumento da entrega (de 10 para 15). Isso não mantém o total."},
        "Escreva o **total** antes e depois e iguale. A diferença na taxa fixa se divide entre as unidades.",
        [rec("funcao_afim", "dica"), rec("ass157", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação do 1º grau para manter o valor total"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Redistribuição de um custo fixo entre unidades")],
        "**Objetivo:** montar e resolver uma equação simples a partir de uma situação de preços.\n\n**O que facilita:** números pequenos e redondos.\n\n**O que dificulta:** descontar o aumento inteiro de uma porção (B). Conferimos em Python as origens de B, D e E; não encontramos a de A.\n\n**Fontes:** só encontramos a resolução da Plataforma Assaad para esta questão; a conta foi refeita por dois caminhos (equação e redistribuição dos R$ 5,00).\n\n**Dados do INEP:** H23 (avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos); dificuldade fácil (nota 645, na escala de Matemática).",
        "Proponha a situação inversa: a entrega fica grátis; qual o novo preço da porção para manter o total de 5 porções? E de 10 porções? Os alunos percebem que a resposta depende da quantidade.",
        "Lojas virtuais fazem esse tipo de conta ao anunciar \"frete grátis\": o custo da entrega costuma ser embutido no preço dos produtos.",
        recp("funcao_afim"),
        (ASS.format(n=157),)),
    "158": mc(
        "Um agricultor precisa de defensivo para **20 hectares** e de uma máscara. Preços: **Tipo A R$ 4,20/L** (1 L cobre 0,5 ha), **Tipo B R$ 3,00/L** (1 L cobre 0,4 ha), **máscara R$ 12,50**. Promoção: quem compra **pelo menos 35 L do Tipo A** ganha a máscara.\n\nA pergunta: qual o gasto mínimo?",
        "Compare as opções:\n\n**1. Só Tipo B + máscara:** 20 ÷ 0,4 = 50 L × 3,00 = R$ 150,00; + 12,50 = **R$ 162,50**.\n\n**2. Só Tipo A (ganha a máscara):** 20 ÷ 0,5 = 40 L × 4,20 = **R$ 168,00**.\n\n**3. Mistura com 35 L de A (mínimo da promoção):** 35 L cobrem 17,5 ha; faltam 2,5 ha → 2,5 ÷ 0,4 = 6,25 → **7 L** de B (comprando litros inteiros). Total: 147,00 + 21,00 = **R$ 168,00**.\n\nO custo por hectare do B (3,00 ÷ 0,4 = R$ 7,50) é menor que o do A (4,20 ÷ 0,5 = R$ 8,40), e a economia com a máscara não compensa. O mínimo é **R$ 162,50**. Resposta **C**.",
        {"A": "R$ 147,00 é o preço de 35 L do Tipo A, que cobrem só 17,5 ha. Falta defensivo para 2,5 ha.",
         "B": "R$ 150,00 é o defensivo B suficiente, mas **sem a máscara**, que o agricultor precisa levar.",
         "D": "R$ 165,75 = 35 L de A (R$ 147,00) + 6,25 L de B (R$ 18,75), com a máscara grátis. É a mistura da promoção comprando fração de litro; mesmo assim sai mais cara que R$ 162,50 (e, com litros inteiros, 7 L de B elevam o total a R$ 168,00).",
         "E": "R$ 168,00 é o custo de usar só o Tipo A (40 L), ou de 35 L de A mais 7 L de B. Ganha a máscara, mas sai mais caro."},
        "Em promoções do tipo \"compre X e ganhe Y\", **calcule com e sem a promoção**. Compare o custo **por unidade de serviço** (aqui, por hectare), não só o preço por litro.",
        [rec("porcentagem", "dica"), rec("ass158", "analise", "Plataforma Assaad"), rec("desc158", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Custo por hectare de dois produtos com rendimentos diferentes"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de orçamentos com promoção condicionada")],
        "**Objetivo:** comparar alternativas de compra com rendimento diferente e uma promoção condicionada.\n\n**O que facilita:** são poucas combinações a testar.\n\n**O que dificulta:** a promoção atrai, mas não compensa. Esquecer a máscara leva a B; parar nos 35 L da promoção leva a A.\n\n**Observação:** conferimos em Python as combinações de A, B, D e E.\n\n**Dados do INEP:** H4 (avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas); dificuldade mediana (nota 686, na escala de Matemática).",
        "Monte com os alunos uma tabela com três colunas (só A, só B, mistura) e as linhas litros, área, preço e máscara. Depois pergunte: a partir de quantos hectares a promoção passaria a compensar?",
        "O uso de defensivos agrícolas no Brasil é regulado pela Lei nº 14.785/2023; o equipamento de proteção individual, como a máscara, é obrigatório na aplicação.",
        recp("porcentagem", "lei_agrotoxicos"),
        (DESC.format(s=DS[158]), ASS.format(n=158))),
    "159": mc(
        "Uma tubulação tem **vazão** constante (medida em **mL/s**). Uma membrana de filtragem, de área medida em **cm²**, recebe essa água. O **fluxo φ** é **diretamente proporcional à vazão** e **inversamente proporcional à área** da membrana.\n\nA pergunta: qual unidade é adequada para o fluxo?",
        "Diretamente proporcional à vazão → a vazão vai no **numerador**. Inversamente proporcional à área → a área vai no **denominador**:\n\nφ = vazão ÷ área → (mL/s) ÷ cm² = **mL/(cm² · s)**.\n\nOu seja: mililitros que atravessam cada centímetro quadrado da membrana a cada segundo. Resposta **C**.",
        {"A": "mL · s · cm² multiplica tudo; o tempo e a área deveriam estar dividindo.",
         "B": "Escrita como mL/s · cm², a área fica **multiplicando** a vazão. Mas o fluxo é inversamente proporcional à área: ela deve dividir.",
         "D": "(cm² · s)/mL é o **inverso** da unidade correta: vazão no denominador e área no numerador.",
         "E": "cm²/(mL · s) também inverte a relação com a vazão e com a área."},
        "\"Diretamente proporcional\" → **numerador**; \"inversamente proporcional\" → **denominador**. Monte a fórmula primeiro e depois substitua as unidades.",
        [rec("fluxo_vol", "correta"), rec("vazao", "enunciado"), rec("fluxo_fis", "dica"), rec("ass159", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Unidade composta de grandeza direta e inversamente proporcional (fluxo = vazão ÷ área)"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Proporcionalidade direta e inversa na construção de uma grandeza")],
        "**Objetivo:** construir a unidade de uma grandeza a partir de relações de proporcionalidade.\n\n**O que facilita:** o texto informa as unidades da vazão e da área.\n\n**O que dificulta:** a notação: B parece igual a C para quem não presta atenção à posição do cm².\n\n**Fontes:** usamos a resolução da Plataforma Assaad; a página do Descomplica desta questão tem caractere especial no endereço (φ) e não foi incluída. A resolução foi refeita por análise dimensional.\n\n**Dados do INEP:** H10 (identificar relações entre grandezas e unidades de medida); dificuldade mediana (nota 731, na escala de Matemática).",
        "Liste com a turma grandezas compostas do dia a dia (km/h, R$/kg, habitantes/km², L/min) e pergunte o que está \"em cima\" e \"embaixo\" e por quê. Depois peça que inventem a unidade de \"chuva por área por hora\".",
        "Filtros domésticos e membranas de dessalinização são especificados pelo fluxo por área; equipamentos de tratamento de água informam essa grandeza para dimensionar o sistema.",
        recp("fluxo_vol", "vazao"),
        (ASS.format(n=159),)),
    "160": mc(
        "A piscina 1 tem **2.500.000 L** e enche com vazão de **6.000 L/min**. A piscina 2 tem **2.750.000 L** e deve encher num tempo **20% maior** que o da piscina 1.\n\nA pergunta: qual deve ser a vazão da segunda piscina?",
        "**1. Tempo da piscina 1:** 2.500.000 ÷ 6.000 ≈ **416,7 min**.\n\n**2. Tempo da piscina 2:** 20% maior → 416,7 × 1,2 = **500 min**.\n\n**3. Vazão da piscina 2:** 2.750.000 ÷ 500 = **5.500 L/min**. Resposta **D**.\n\nVerificação por proporção: volume 10% maior (×1,1) em tempo 20% maior (×1,2) → vazão × 1,1/1,2: 6.000 × 1,1 ÷ 1,2 = 5.500. ✓",
        {"A": "8.250 L/min é o que sai usando um tempo **20% menor** (416,7 × 0,8 ≈ 333,3 min): 2.750.000 ÷ 333,3 ≈ 8.250.",
         "B": "7.920 = 6.600 × 1,2: calcula a vazão para encher a piscina 2 no mesmo tempo (6.600 L/min) e **multiplica** por 1,2. Mas tempo maior exige vazão **menor**: deveria dividir.",
         "C": "Não encontramos uma conta com os dados que leve a 6.545 L/min. Ele é maior que 6.000, o que já não combina com encher uma piscina só 10% maior em um tempo 20% maior.",
         "E": "5.280 = 6.600 × 0,8: reduz a vazão em 20%, como se vazão e tempo variassem na mesma porcentagem. A relação é inversa: divide-se por 1,2 (o que dá 5.500), não se multiplica por 0,8."},
        "Vazão = volume ÷ tempo. Se o tempo aumenta 20%, **divida por 1,2**, e não multiplique por 0,8: são coisas diferentes.",
        [rec("vazao", "correta"), rec("ass160", "analise", "Plataforma Assaad"), rec("pol160", "E", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Vazão, volume e tempo: grandezas inversamente proporcionais"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumento de 20% no tempo e efeito na vazão")],
        "**Objetivo:** relacionar vazão, volume e tempo com variação percentual.\n\n**O que facilita:** os números dão resultado exato.\n\n**O que dificulta:** a relação inversa entre tempo e vazão. Os erros de multiplicar por 1,2 (B) ou por 0,8 (E) e de usar tempo 20% menor (A) foram conferidos em Python; para C não encontramos origem.\n\n**Dados do INEP:** H16 (resolver situação-problema envolvendo a variação de grandezas, direta ou inversamente proporcionais); dificuldade mediana (nota 739, na escala de Matemática).",
        "Use duas garrafas e um funil: com a mesma torneira (vazão), a garrafa maior demora mais. Pergunte: para encher a garrafa maior no mesmo tempo, a torneira deve abrir mais ou menos? E se pudermos demorar um pouco mais?",
        "Em períodos de escassez hídrica, o controle de vazão em redes de abastecimento e piscinas públicas é uma das medidas de economia de água.",
        recp("vazao"),
        (ASS.format(n=160), POL.format(n=160))),
}

if __name__ == "__main__":
    salvar(PROVA, F)

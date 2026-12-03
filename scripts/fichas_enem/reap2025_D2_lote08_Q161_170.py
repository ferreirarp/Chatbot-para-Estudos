#!/usr/bin/env python3
"""ENEM 2025, reaplicação, 2º dia (caderno 7): fichas das questões 161 a 170."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D2_CD7"
MAT = "Matemática"
SEM_RES = ("**Resoluções publicadas:** não foram encontradas resoluções publicadas desta questão da reaplicação "
           "nas buscas desta sessão; a resolução acima foi feita e conferida aqui.")

novo("inverso_quadrado", "Lei do inverso do quadrado", "https://pt.wikipedia.org/wiki/Lei_do_Inverso_do_Quadrado", "wikipedia")
novo("prop_inversa", "Proporção inversa", "https://pt.wikipedia.org/wiki/Propor%C3%A7%C3%A3o_inversa", "wikipedia")
novo("planificacao", "Planificação de um poliedro", "https://pt.wikipedia.org/wiki/Planifica%C3%A7%C3%A3o_de_um_poliedro", "wikipedia")
novo("paralelepipedo", "Paralelepípedo", "https://pt.wikipedia.org/wiki/Paralelep%C3%ADpedo", "wikipedia")
novo("regra3_composta", "Regra de três composta", "https://pt.wikipedia.org/wiki/Regra_de_tr%C3%AAs_composta", "wikipedia")
novo("rotatoria", "Rotatória", "https://pt.wikipedia.org/wiki/Rotat%C3%B3ria", "wikipedia")
novo("sentido_trafego", "Sentido de circulação de tráfego", "https://pt.wikipedia.org/wiki/Sentido_de_circula%C3%A7%C3%A3o_de_tr%C3%A1fego", "wikipedia")
novo("media_pond", "Média aritmética ponderada", "https://pt.wikipedia.org/wiki/M%C3%A9dia_aritm%C3%A9tica_ponderada", "wikipedia")
novo("porcentagem", "Porcentagem", "https://pt.wikipedia.org/wiki/%25", "wikipedia")
novo("funcao_afim", "Função afim (taxa de variação)", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_afim", "wikipedia")
novo("prisma", "Prisma (volume)", "https://pt.wikipedia.org/wiki/Prisma", "wikipedia")
novo("cilindro", "Cilindro (volume)", "https://pt.wikipedia.org/wiki/Cilindro", "wikipedia")
novo("analise_tendencias", "Análise de tendências", "https://pt.wikipedia.org/wiki/An%C3%A1lise_de_tend%C3%AAncias", "wikipedia")
novo("regressao", "Regressão linear", "https://pt.wikipedia.org/wiki/Regress%C3%A3o_linear", "wikipedia")
novo("formula_percentual", "Fórmula percentual (aumentos e fator multiplicativo)", "https://pt.wikipedia.org/wiki/F%C3%B3rmula_percentual", "wikipedia")
novo("snt", "Sistema Nacional de Transplantes", "https://pt.wikipedia.org/wiki/Sistema_Nacional_de_Transplantes", "wikipedia")

F = {
    "161": mc(
        "A intensidade I de um sinal é **inversamente proporcional ao quadrado da distância** até o gerador. O receptor 2 está ao **dobro da distância** do receptor 1.\n\nA pergunta: que relação existe entre I₁ e I₂?",
        "\"Inversamente proporcional ao quadrado da distância\" quer dizer I = k / d².\n- Receptor 1: I₁ = k / d²\n- Receptor 2: I₂ = k / (2d)² = k / 4d² = **I₁ / 4**\n\nOu seja, o receptor 1 recebe **4 vezes** mais sinal: **I₁ = 4I₂**. Resposta **A**.",
        {"B": "I₁ = 2I₂ seria verdade se a intensidade fosse inversamente proporcional à distância (sem o quadrado).",
         "C": "As intensidades só seriam iguais se as distâncias fossem iguais.",
         "D": "I₁ = I₂/2 inverte a relação: quem está mais perto recebe **mais**, não menos.",
         "E": "I₁ = I₂/4 tem o fator certo (4), mas inverte quem recebe mais: o receptor 1, mais perto, recebe mais."},
        "Dobrou a distância → divide por 2² = **4**. Triplicou → divide por 9. E confira o bom senso: **mais perto = sinal mais forte**.",
        [rec("inverso_quadrado", "correta"), rec("prop_inversa", "B")],
        [cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Proporcionalidade inversa ao quadrado da distância"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função I = k/d²")],
        "**Objetivo:** aplicar uma relação de proporcionalidade inversa ao quadrado.\n\n**O que facilita:** não há números, só a relação entre as distâncias.\n\n**O que dificulta:** esquecer o quadrado (B) ou inverter o sentido da relação (D, E). Pelos dados do INEP, uma das mais difíceis da prova.\n\n**Dados do INEP:** habilidade H15; difícil.\n\n" + SEM_RES,
        "Com o sensor de luz de um celular (há aplicativos gratuitos), meça a intensidade de uma lanterna a 20 cm, 40 cm e 80 cm. Os alunos verificam que, ao dobrar a distância, a leitura cai para cerca de um quarto.",
        "A mesma lei explica por que o sinal de Wi-Fi cai rápido longe do roteador e por que a radiação de uma fonte diminui muito com a distância, princípio usado na proteção de quem trabalha com raios X.",
        recp("inverso_quadrado", "prop_inversa")),
    "162": mc(
        "Uma caixa (paralelepípedo) deve guardar **exatamente 48 potes cilíndricos** de diâmetro **d** e altura **2d**. A figura mostra **24 potes por camada** (6 × 4). A caixa tem laterais e fundo fechados e, em cima, **quatro abas**: duas grandes, cada uma com **metade** da face de cima, e duas pequenas, cada uma com **um terço**.\n\nA pergunta: qual expressão dá a quantidade de papelão de cada caixa?",
        "**1. Dimensões:** 6 potes × 4 potes por camada → base de **6d × 4d**. Como 48 = 2 × 24, são **2 camadas** de altura 2d → altura **4d**.\n\n**2. Fundo:** 6d × 4d = **24d²**.\n\n**3. Laterais:** 2 × (6d × 4d) + 2 × (4d × 4d) = 48d² + 32d² = **80d²**.\n\n**4. Abas (a face de cima tem 24d²):** grandes: 2 × (24d²/2) = **24d²**; pequenas: 2 × (24d²/3) = **16d²**.\n\n**Total:** 24 + 80 + 24 + 16 = **144d²**. Resposta **D**.",
        {"A": "80d² é só a área das **quatro laterais**.",
         "B": "104d² = laterais + fundo: esqueceu as abas.",
         "C": "128d² = laterais + fundo + abas grandes: esqueceu as duas abas pequenas.",
         "E": "152d² trata as abas pequenas como se também ocupassem metade da face de cima."},
        "Faça a **planificação**: desenhe cada parte da caixa separada (fundo, 4 laterais, 4 abas) e some. Abas que se sobrepõem gastam papelão **cada uma**.",
        [rec("planificacao", "correta"), rec("paralelepipedo", "dica")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área de superfície de caixa com abas sobrepostas"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Dimensões da caixa a partir do arranjo dos cilindros")],
        "**Objetivo:** calcular a área de papelão de uma caixa, deduzindo suas dimensões do arranjo dos potes.\n\n**O que facilita:** a figura mostra o arranjo 6 × 4.\n\n**O que dificulta:** perceber que são 2 camadas (altura 4d), lembrar que a altura do pote é 2d e contar as abas pela fração da tampa. Pelos dados do INEP, uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H22; dificílima.\n\n" + SEM_RES,
        "Desmonte uma caixa de papelão real e meça cada parte. Os alunos comparam a área total com a área \"ideal\" (só as seis faces) e calculam quanto papelão a sobreposição das abas consome.",
        "Indústrias de embalagem estudam o formato das caixas para gastar menos papelão por produto transportado; pequenas economias por caixa viram toneladas de material em grandes volumes.",
        recp("planificacao", "paralelepipedo")),
    "163": mc(
        "Uma ponte seria feita por **24 profissionais** de rendimento r, num prazo fixo. **18 abandonaram** a obra; ficaram 6. O RH oferece opções de contratação, com **menos** profissionais e rendimento maior:\n- I: 6 com 2r\n- II: 8 com 2,2r\n- III: 9 com 1,5r\n- IV: 12 com 1,5r\n- V: 15 com 2r\n\nA pergunta: qual opção termina no prazo com o **menor número** de profissionais?",
        "Para manter o prazo, a equipe precisa ter o mesmo rendimento total do início: 24 × r = **24r**.\n\nOs 6 que ficaram rendem **6r**; faltam **18r**. Testando:\n- I: 6 × 2r = 12r ✘\n- II: 8 × 2,2r = 17,6r ✘ (quase, mas não basta)\n- III: 9 × 1,5r = 13,5r ✘\n- IV: 12 × 1,5r = **18r** ✔\n- V: 15 × 2r = 30r ✔ (mas com mais gente)\n\nA menor opção que resolve é a **IV**. Resposta **D**.",
        {"A": "A opção I repõe só 12r dos 18r que faltam.",
         "B": "A opção II chega a 17,6r: fica 0,4r abaixo do necessário e a obra atrasaria.",
         "C": "A opção III repõe 13,5r, insuficiente.",
         "E": "A opção V resolve, mas com 15 profissionais; a IV resolve com 12."},
        "Transforme pessoas em **rendimento total** (quantidade × rendimento de cada uma). Compare com o que falta e, entre as que bastam, escolha a menor equipe.",
        [rec("regra3_composta", "correta")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Rendimento total de equipes: quantidade × rendimento"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Escolha da menor opção que atinge o mínimo")],
        "**Objetivo:** comparar opções de equipes pelo rendimento total.\n\n**O que facilita:** as contas são multiplicações simples.\n\n**O que dificulta:** a opção II chega muito perto (17,6r) e atrai quem arredonda.\n\n**Dados do INEP:** H17; dificuldade mediana.\n\n" + SEM_RES,
        "Proponha uma variação: e se os 6 que ficaram também passassem a render 1,5r? Que opção bastaria? Os alunos percebem como cada dado muda a decisão.",
        "Gestão de obras envolve exatamente esse tipo de cálculo: produtividade das equipes, prazo e custo. Atrasos em obras públicas costumam estar ligados a falhas de planejamento de mão de obra.",
        recp("regra3_composta")),
    "164": mc(
        "Um aplicativo indica um trajeto com **três rotatórias**; em cada uma, pegar a **segunda saída**, girando no sentido **anti-horário**. A distância entre a 2ª e a 3ª rotatória é o **dobro** da distância entre a 1ª e a 2ª. Distâncias: 1-2: 200 m; 2-3: 100 m; 2-4: 400 m; 2-5: 200 m; 2-6: 200 m.\n\nA pergunta: em que loja a pessoa vai retirar a mercadoria?",
        "**1. Quais rotatórias?** Todas as distâncias da tabela envolvem a rotatória **2**, então ela é a do meio. Precisamos de um par x e 2x: só **200 m e 400 m** servem. Logo, a 3ª rotatória é a **4** (2-4 = 400 m) e a 1ª está a 200 m da 2 (1, 5 ou 6).\n\n**2. Conferindo as saídas:** vindo da rotatória **5** pela Rua 3 e girando no sentido anti-horário na rotatória 2, a 1ª saída é a Rua 7 e a 2ª é a **Rua 8**, que leva à rotatória 4. (Vindo de 1 ou de 6, a 2ª saída não seria a Rua 8.)\n\n**3. Na rotatória 4:** entrando pela Rua 8, no sentido anti-horário, a 1ª saída é a Rua 9 e a 2ª é a **Rua 10**, onde fica a **Loja I**. Resposta **A**.",
        {"B": "A Loja II fica na Rua 9, que é a **1ª** saída da rotatória 4 para quem chega pela Rua 8.",
         "C": "A Loja III fica perto da rotatória 1 (Rua 13); o trajeto termina na rotatória 4.",
         "D": "A Loja IV fica junto à rotatória 3; mas 2-3 mede 100 m, e não há trecho de 50 m para formar o par \"x e 2x\".",
         "E": "A Loja V fica na Rua 15, também ligada à rotatória 3, que não entra no trajeto."},
        "Use primeiro a **pista numérica** (x e 2x) para descobrir as rotatórias. Depois, siga as saídas no sentido **anti-horário**, contando a partir da rua por onde você entrou.",
        [rec("rotatoria", "correta"), rec("sentido_trafego", "dica")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Leitura de mapa e localização com instruções de trajeto"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Relação de dobro entre distâncias")],
        "**Objetivo:** localizar um destino num mapa combinando uma condição numérica e instruções de orientação.\n\n**O que facilita:** a condição \"o dobro\" reduz as opções a um único par.\n\n**O que dificulta:** contar as saídas no sentido anti-horário no mapa, sem se perder na rua de entrada.\n\n**Dados do INEP:** H6; dificuldade mediana.\n\n" + SEM_RES,
        "Imprima um mapa do bairro da escola e dê instruções no estilo do aplicativo (\"na rotatória, segunda saída\"). Em duplas, um dá as instruções e o outro descobre o destino.",
        "Aplicativos de navegação usam grafos (pontos e ligações) para calcular rotas. No Brasil, as rotatórias são percorridas no sentido anti-horário porque o trânsito circula pela direita.",
        recp("rotatoria", "sentido_trafego")),
    "165": mc(
        "O nível de investimento de cada cidade depende da **idade média (M) da população obesa**:\n- I: M ≥ 50\n- II: 42 < M < 50\n- III: 37 < M ≤ 42\n- IV: 30 < M ≤ 37\n- V: M ≤ 30\n\nNuma cidade, **70%** dos obesos são homens, com média de **50 anos**, e **30%** são mulheres, com média de **30 anos**.\n\nA pergunta: qual nível a cidade recebeu?",
        "Como os grupos têm tamanhos diferentes, use a **média ponderada**:\n\nM = 0,7 × 50 + 0,3 × 30 = 35 + 9 = **44 anos**.\n\n44 está entre 42 e 50 → nível **II**. Resposta **B**.",
        {"A": "O nível I exige M ≥ 50; só os homens têm média 50.",
         "C": "O nível III vem da **média simples** (50 + 30) / 2 = 40, que ignora que há mais homens que mulheres.",
         "D": "30 < M ≤ 37 daria peso maior às mulheres, que são minoria.",
         "E": "M ≤ 30 é a média só das mulheres."},
        "Grupos de **tamanhos diferentes** → média **ponderada**: cada média vezes a sua participação (70% e 30%).",
        [rec("media_pond", "correta"), rec("porcentagem", "dica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média ponderada por porcentagens de grupos"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Enquadramento em faixa com desigualdades estritas e não estritas")],
        "**Objetivo:** calcular a média de uma população formada por dois grupos de tamanhos diferentes.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** a tentação da média simples (40 → nível III).\n\n**Dados do INEP:** H29; dificuldade mediana.\n\n" + SEM_RES,
        "Pergunte à turma: se uma sala tem 30 alunos com média 6 e outra tem 10 com média 9, qual a média geral? Compare a resposta intuitiva (7,5) com a correta (6,75).",
        "A obesidade cresce no Brasil em todas as faixas etárias; pesquisas como a Vigitel, do Ministério da Saúde, acompanham esse indicador nas capitais.",
        recp("media_pond", "porcentagem")),
    "166": mc(
        "Um exame custa **R$ 150,00**. No último mês, **2/3** dos clientes tinham convênio e pagaram com **30% de desconto**; os demais pagaram o preço cheio.\n\nA pergunta: que expressão relaciona o valor arrecadado V com o número n de exames?",
        "**1. Preço com convênio:** 150 × 0,7 = **R$ 105,00**.\n\n**2. Valor médio por exame:** (2/3) × 105 + (1/3) × 150 = 70 + 50 = **R$ 120,00**.\n\n**3. Expressão:** V = **120n**. Resposta **A**.",
        {"B": "135n aplica o desconto de 30% só a um terço dos clientes (ou desconta 10% de todos).",
         "C": "150n ignora o desconto.",
         "D": "155n é maior que o preço cheio: impossível com descontos.",
         "E": "180n também passa do preço cheio; soma o desconto em vez de subtrair."},
        "Calcule o **valor médio por cliente** (média ponderada pelas frações 2/3 e 1/3). Depois é só multiplicar por n.",
        [rec("media_pond", "correta"), rec("porcentagem", "dica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função linear V = 120n"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Desconto de 30% para uma fração dos clientes")],
        "**Objetivo:** montar uma expressão algébrica que combina frações e porcentagem.\n\n**O que facilita:** as frações dão valores inteiros (70 e 50).\n\n**O que dificulta:** aplicar o desconto à fração errada de clientes (B).\n\n**Dados do INEP:** H19; dificuldade mediana.\n\n" + SEM_RES,
        "Peça que os alunos simulem com n = 3 clientes (2 com convênio, 1 sem) e calculem o total à mão (105 + 105 + 150 = 360 = 120 × 3). Isso valida a expressão antes de generalizar.",
        "Laboratórios e clínicas têm preços diferentes para convênios e particulares. Entender o valor médio recebido ajuda a avaliar se uma parceria com convênio compensa.",
        recp("media_pond", "porcentagem")),
    "167": mc(
        "Cinco modelos de piscina, todos com **2 m de profundidade**:\n- I: prisma com base triangular de lados 5, 12 e 13 m;\n- II: prisma triangular regular de aresta 10 m;\n- III: prisma quadrangular regular de aresta 6 m;\n- IV: prisma hexagonal regular de aresta 6 m;\n- V: cilindro de raio 5 m.\n\nA pergunta: qual tem o **menor volume**?",
        "Com a mesma profundidade, basta comparar as **áreas das bases**:\n- I: 5, 12 e 13 formam um **triângulo retângulo** (5² + 12² = 13²) → área = 5 × 12 / 2 = **30 m²**.\n- II: triângulo equilátero de lado 10 → 10²·√3/4 ≈ **43,3 m²**.\n- III: quadrado de lado 6 → **36 m²**.\n- IV: hexágono regular de lado 6 → 6 triângulos equiláteros: 6 × 36·√3/4 ≈ **93,5 m²**.\n- V: círculo de raio 5 → π × 25 ≈ **78,5 m²**.\n\nMenor base → menor volume: modelo **I** (60 m³). Resposta **A**.",
        {"B": "O triângulo equilátero de lado 10 tem área ≈ 43,3 m², maior que a do triângulo 5-12-13.",
         "C": "O quadrado de lado 6 tem 36 m², ainda maior que 30 m². É a alternativa mais tentadora.",
         "D": "O hexágono regular de lado 6 tem a maior base de todas (≈ 93,5 m²).",
         "E": "O círculo de raio 5 tem ≈ 78,5 m²."},
        "Mesma altura → compare **só as bases**. E reconheça triângulos retângulos famosos: **3-4-5** e **5-12-13**.",
        [rec("prisma", "correta"), rec("cilindro", "E")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Comparação de volumes de prismas e cilindro com mesma altura"),
         cl(MAT, "Conhecimentos geométricos", "relações métricas nos triângulos", "Triângulo retângulo 5-12-13 e área do triângulo equilátero")],
        "**Objetivo:** comparar volumes calculando áreas de bases variadas.\n\n**O que facilita:** a profundidade igual permite comparar só as bases.\n\n**O que dificulta:** reconhecer o triângulo retângulo 5-12-13 (sem isso, é preciso usar a fórmula de Heron) e calcular as áreas do triângulo equilátero e do hexágono. Pelos dados do INEP, uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H14; dificílima.\n\n" + SEM_RES,
        "Recorte as cinco bases em papel quadriculado na mesma escala e peça que os alunos ordenem pelo tamanho \"no olho\" antes de calcular. A intuição costuma errar o triângulo 5-12-13.",
        "No projeto de piscinas, reservatórios e caixas-d'água, o volume define o custo de enchimento e de tratamento da água. O formato também influencia o gasto de material nas paredes.",
        recp("prisma", "cilindro")),
    "168": mc(
        "O gráfico mostra as vendas de ventiladores na 1ª semana do verão (domingo a sábado) e uma **reta de tendência**. Na reta, o domingo vale **11** e o valor sobe **1 por dia** (sábado = 17).\n\nA pergunta: segundo a reta, quantos ventiladores serão vendidos na **2ª semana**?",
        "**1. Continue a reta:** depois do sábado (17), a 2ª semana vai de domingo = **18** até sábado = **24**.\n\n**2. Some:** 18 + 19 + 20 + 21 + 22 + 23 + 24 = **147**. (Atalho: 7 dias × média 21 = 147.)\n\nResposta **C**.",
        {"A": "104 não corresponde à soma dos valores da reta na 2ª semana.",
         "B": "140 = 7 × 20: usa um valor constante, sem o crescimento diário.",
         "D": "168 = 7 × 24: usa o valor do último dia para todos os dias.",
         "E": "175 = 7 × 25: começa a contagem um dia adiantada."},
        "Use a **reta**, não os pontos verdes: a pergunta manda seguir a tendência. Para somar uma PA, use **número de termos × média** (primeiro + último ÷ 2).",
        [rec("analise_tendencias", "correta"), rec("regressao", "dica")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Extrapolação de reta de tendência"),
         cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Soma de progressão aritmética de 7 termos")],
        "**Objetivo:** extrapolar uma reta de tendência e somar os valores previstos.\n\n**O que facilita:** a reta passa por pontos da grade com valores inteiros.\n\n**O que dificulta:** confundir os pontos (vendas reais) com a reta (tendência) e somar corretamente a sequência.\n\n**Dados do INEP:** H24; dificuldade mediana.\n\n" + SEM_RES,
        "Use uma planilha para inserir as vendas reais e pedir a \"linha de tendência\". Os alunos comparam a reta da planilha com a do enunciado e discutem os limites de prever o futuro com poucos dados.",
        "Lojas usam previsões de demanda para planejar estoques; em ondas de calor, a procura por ventiladores e aparelhos de ar-condicionado pode crescer muito em poucos dias.",
        recp("analise_tendencias", "regressao")),
    "169": mc(
        "Uma fábrica vendia **200 000 garrafas de 2 L** de suco. Decidiu **aumentar a produção em 20%** e, usando garrafas menores, **aumentou em 60%** o número de garrafas.\n\nA pergunta: no máximo, quantos litros a nova garrafa terá a menos que a de 2 L?",
        "**1. Suco inicial:** 200 000 × 2 = **400 000 L**.\n\n**2. Suco novo (+20%):** 400 000 × 1,2 = **480 000 L**.\n\n**3. Garrafas novas (+60%):** 200 000 × 1,6 = **320 000**.\n\n**4. Capacidade de cada garrafa nova** (para caber todo o suco): 480 000 / 320 000 = **1,5 L**.\n\n**5. Redução:** 2 − 1,5 = **0,5 L**. Resposta **B**.",
        {"A": "0,4 L corresponde a 20% de 2 L: usa só o aumento de produção.",
         "C": "0,6 L não corresponde às contas; com essa redução (1,4 L) as 320 000 garrafas não comportariam todo o suco.",
         "D": "0,8 L não corresponde às proporções do problema.",
         "E": "1,2 L corresponde a 60% de 2 L: usa só o aumento de garrafas."},
        "Calcule **o total de suco** e **o total de garrafas** na situação nova; a capacidade é a divisão de um pelo outro. Não some ou subtraia porcentagens.",
        [rec("formula_percentual", "correta"), rec("porcentagem", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumentos percentuais na produção e no número de embalagens"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Capacidade da embalagem: volume total ÷ número de garrafas")],
        "**Objetivo:** combinar dois aumentos percentuais para descobrir a nova capacidade de uma embalagem.\n\n**O que facilita:** os números dão divisão exata (1,5 L).\n\n**O que dificulta:** a tentação de usar as porcentagens diretamente sobre os 2 L (A e E).\n\n**Dados do INEP:** H13; dificuldade mediana.\n\n" + SEM_RES,
        "Relacione com a \"reduflação\": peça que os alunos pesquisem produtos que diminuíram de tamanho mantendo o preço e calculem o aumento real do preço por litro ou por quilo.",
        "A mudança de tamanho de embalagens sem redução de preço (\"reduflação\") é acompanhada por órgãos de defesa do consumidor, que cobram das empresas aviso claro na embalagem quando a quantidade do produto muda.",
        recp("formula_percentual", "porcentagem")),
    "170": mc(
        "O gráfico mostra os investimentos no **Sistema Nacional de Transplantes** (em **milhares de reais**): 2007: 713; 2008: 824; 2009: 990; 2010: 1 100; 2011: 1 300; 2012: 1 400. A ideia: em 2013, aplicar um aumento igual ao **maior aumento percentual entre dois anos consecutivos** do período.\n\nA pergunta: qual teria sido, aproximadamente, o investimento de 2013?",
        "**1. Aumentos ano a ano:**\n- 2007→2008: 824/713 ≈ 1,156 (**15,6%**)\n- 2008→2009: 990/824 ≈ 1,201 (**20,1%**) ← maior\n- 2009→2010: 1 100/990 ≈ 1,111 (11,1%)\n- 2010→2011: 1 300/1 100 ≈ 1,182 (18,2%)\n- 2011→2012: 1 400/1 300 ≈ 1,077 (7,7%)\n\n**2. 2013:** 1 400 × 1,201 ≈ **1 682** → o mais próximo é **1 680**. Resposta **C**.",
        {"A": "1 498 ≈ 1 400 × 1,07: usa o **menor** aumento (2011→2012), não o maior.",
         "B": "1 600 = 1 400 + 200: repete o maior aumento em **reais** (de 1 100 para 1 300), não em porcentagem.",
         "D": "2 087 não corresponde a nenhum aumento do período aplicado a 1 400.",
         "E": "2 744 ≈ 1 400 × 1,96: quase dobra o valor, muito acima de qualquer aumento anual do período."},
        "\"Maior aumento **percentual**\" ≠ \"maior aumento em **valor**\". Divida cada ano pelo anterior e compare os fatores.",
        [rec("formula_percentual", "correta"), rec("snt", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Maior variação percentual entre anos consecutivos"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de barras de investimentos")],
        "**Objetivo:** comparar variações percentuais e aplicar a maior delas a um valor.\n\n**O que facilita:** os valores estão escritos sobre as barras.\n\n**O que dificulta:** o maior aumento absoluto (+200, de 2010 para 2011) não é o maior percentual (B); são cinco divisões a comparar. Pelos dados do INEP, uma das mais difíceis da prova.\n\n**Observação:** o gráfico está em milhares de reais, e as alternativas aparecem \"em real\"; o valor correto seria cerca de R$ 1 680 mil. A diferença de unidade não muda a escolha da alternativa.\n\n**Dados do INEP:** H26; difícil.\n\n" + SEM_RES,
        "Peça que os alunos montem uma tabela com aumento absoluto e aumento percentual de cada ano e encontrem os anos em que as duas medidas \"discordam\". É uma boa porta para discutir manchetes que usam números enganosos.",
        "O Brasil tem um dos maiores sistemas públicos de transplantes do mundo, quase todo pelo SUS. Mesmo assim, dezenas de milhares de pessoas esperam por um órgão, e a recusa familiar à doação ainda é alta.",
        recp("formula_percentual", "snt")),
}

salvar(PROVA, F)

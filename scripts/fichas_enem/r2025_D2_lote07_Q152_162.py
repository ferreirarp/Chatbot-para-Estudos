#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 152 a 162 (a 160 já estava feita)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D2_CD7"
MAT = "Matemática"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2025/enem-dia-2-16-11-2025-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2025"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2025/segundo-dia/{s}/"
APR = "https://aprovatotal.com.br/?p={p}"
W = "https://pt.wikipedia.org/wiki/"

for n in (152, 154, 155):
    novo(f"pol{n}", f"Resolução da questão {n} (caderno azul, Poliedro)", POL.format(n=n), "comentario")
D = {
    153: "qual-e-equacao-da-trajetoria-em-que-o-heroi-podera-se-movimentar",
    156: "em-qual-escala-esse-desenho-representa-obra-de-arte",
    157: "nesse-estudo-relacao-obtida-entre-t-e-f-foi",
    158: "o-valor-em-real-da-mensalidade-reajustada-sera",
    159: "quantidade-de-tacas-que-ele-consegue-servir-partir",
    161: "o-quarteirao-onde-se-encontra-casa-de-joao-e-representado-pelo-quadrado-com-letra",
    162: "para-que-no-mes-seguinte-empresa-atinja-meta-quantidade-minima-de-toneladas-de-plastico",
}
for n, s in D.items():
    novo(f"des{n}", f"Questão {n} comentada (Descomplica)", DES.format(s=s), "comentario")
A = {156: 61405, 157: 61406, 158: 61407, 159: 61408, 161: 61402, 162: 61403}
for n, p in A.items():
    novo(f"apr{n}", f"Questão {n} resolvida (Aprova Total)", APR.format(p=p), "comentario")
novo("mem152", "Resolução passo a passo da questão 152 (caderno azul)", "https://www.memorizevestibular.com/blog/questoes/enem-2025/dia-2-questao-152", "comentario")
novo("assaad158", "Questão do estacionamento resolvida (Plataforma Assaad; nº 165 no caderno amarelo)", "https://plataformaassaad.com.br/questao-165-caderno-amarelo-enem-2025-dia-2/", "comentario")
novo("permutacao", "Permutação", W + "Permuta%C3%A7%C3%A3o", "wikipedia")
novo("pfc", "Princípio fundamental da contagem", W + "Princ%C3%ADpio_fundamental_da_contagem", "wikipedia")
novo("desarranjo", "Desarranjo (permutações sem ponto fixo)", W + "Desarranjo", "wikipedia")
novo("escala", "Escala cartográfica", W + "Escala_cartogr%C3%A1fica", "wikipedia")
novo("proporcionalidade", "Proporcionalidade", W + "Proporcionalidade", "wikipedia")
novo("litro", "Litro", W + "Centilitro", "wikipedia")
novo("metro_cubico", "Metro cúbico", W + "Metro_c%C3%BAbico", "wikipedia")
novo("ponto_cardeal", "Ponto cardeal", W + "Ponto_cardeal", "wikipedia")
novo("rosa_ventos", "Rosa dos ventos", W + "Rosa_dos_ventos", "wikipedia")

F = {
    "152": mc(
        "Quatro candidatos entregaram os celulares, que foram guardados em **envelopes pretos iguais**, sem identificação. No fim, os quatro envelopes foram devolvidos **ao acaso**.\n\nA pergunta: qual a probabilidade de **todos** receberem o próprio celular?",
        "**1. Quantas formas de devolver?** São as maneiras de distribuir 4 envelopes para 4 pessoas: 4 × 3 × 2 × 1 = **4! = 24**.\n\n**2. Quantas dão certo?** Só **uma**: cada um com o seu.\n\n**3. Probabilidade:** **1/24**. Resposta **D**.\n\nOutra forma: o 1º candidato acerta com chance 1/4; dado isso, o 2º acerta com 1/3; o 3º com 1/2; o 4º recebe o que sobrou (1). 1/4 × 1/3 × 1/2 × 1 = 1/24.",
        {"A": "1/2 seria a chance para **dois** candidatos (2 formas de devolver).",
         "B": "1/10 não corresponde ao número de distribuições possíveis (24).",
         "C": "1/16 = (1/2)⁴ trata cada candidato como se tivesse chance 1/2, independentemente dos outros.",
         "E": "1/256 = (1/4)⁴ trata as quatro entregas como independentes, como se o mesmo envelope pudesse ir para mais de uma pessoa."},
        "Devolver objetos a pessoas, um para cada, é uma **permutação**: n! formas. \"Todos certos\" é só 1 delas.",
        [rec("permutacao", "correta"), rec("pfc", "dica"), rec("desarranjo", "C"), rec("mem152", "analise", "Memorize Vestibular"), rec("pol152", "E", "Poliedro")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade de todos receberem o próprio objeto: 1/4!"),
         cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Permutação de 4 elementos")],
        "**Objetivo:** usar a contagem de permutações para calcular uma probabilidade.\n\n**O que facilita:** o espaço amostral é pequeno (24 casos), dá até para listar.\n\n**O que dificulta:** tratar as devoluções como eventos independentes (C, E) é um erro comum; as devoluções dependem umas das outras (cada envelope só vai para uma pessoa).\n\n**Dados do INEP:** MT H28; difícil.",
        "Faça a experiência com 3 alunos e 3 papéis com nomes: liste as 6 formas de devolver e conte quantas dão \"todos certos\". Depois peça que estimem para 4 e confiram com 4!.",
        "O problema dos envelopes trocados é um clássico da probabilidade (problema dos \"desarranjos\"). Ele mostra por que identificar objetos (etiquetas, códigos) é tão importante em provas, hospitais e laboratórios.",
        recp("permutacao", "pfc", "desarranjo"),
        ("https://www.memorizevestibular.com/blog/questoes/enem-2025/dia-2-questao-152", POL.format(n=152))),
    "153": mc(
        "Num jogo, o herói é atacado pelo vilão **mais próximo**. Para escapar, ele deve andar sempre **à mesma distância** dos dois vilões. No plano cartesiano, o quadrado **STUV** é a região do jogo: os vilões estão nos vértices **V(8; 6)** e **T**; o herói começa em **S(6; 2)**.\n\nA pergunta: qual a equação da trajetória segura?",
        "**1. Achar T.** No quadrado STUV, S é vizinho de T e de V. De S para V o vetor é (2; 4). O lado ST é perpendicular e do mesmo tamanho: (−4; 2). Então T = (6 − 4; 2 + 2) = **(2; 4)**.\n\n**2. Pontos equidistantes de T e V** formam a **mediatriz** do segmento TV: a reta que passa pelo ponto médio e é perpendicular a TV.\n- Ponto médio: ((2 + 8)/2; (4 + 6)/2) = **(5; 5)**.\n- Inclinação de TV: (6 − 4)/(8 − 2) = 1/3 → a perpendicular tem inclinação **−3**.\n\n**3. Equação:** y − 5 = −3(x − 5) → **y = −3x + 20**. Resposta **A**.\n\nConferência: o ponto S(6; 2) está na reta (−18 + 20 = 2). Faz sentido: num quadrado, a diagonal SU é a mediatriz da outra diagonal, TV.",
        {"B": "y = −3x + 16 tem a inclinação certa, mas não passa pelo ponto médio (5; 5) nem por S.",
         "C": "y = −3x − 20 tem coeficiente linear com sinal trocado; a reta nem passaria pelo quadrado.",
         "D": "Inclinação +3 não é perpendicular a TV (inclinação 1/3); o produto das inclinações deveria ser −1.",
         "E": "Mesmo erro de sinal na inclinação: y = 3x − 16 não é perpendicular a TV."},
        "\"Equidistante de dois pontos\" = **mediatriz**: passa pelo **ponto médio** e tem inclinação **−1/m** (m = inclinação do segmento).",
        [rec("des153", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "retas", "Mediatriz de um segmento: equação da reta"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "paralelismo e perpendicularidade, sistemas de equações", "Retas perpendiculares: m₁·m₂ = −1")],
        "**Objetivo:** reconhecer o lugar geométrico dos pontos equidistantes de dois pontos e obter sua equação.\n\n**O que facilita:** S, o ponto inicial do herói, já está na resposta, o que permite testar as alternativas.\n\n**O que dificulta:** é preciso descobrir T (não informado) usando as propriedades do quadrado, e reconhecer a mediatriz. Quem testa S nas alternativas elimina B, C e D rapidamente.\n\n**Dados do INEP:** MT H22; difícil.",
        "Peça que os alunos marquem dois pontos no papel quadriculado e encontrem vários pontos equidistantes deles com régua ou barbante; percebem que formam uma reta. Depois deduzam a equação. Mostre o atalho de testar um ponto conhecido nas alternativas.",
        "A mediatriz é a base dos diagramas de Voronoi, usados para definir a área de atendimento de hospitais, antenas de celular e escolas: cada ponto do mapa fica com o serviço mais próximo.",
        (),
        (DES.format(s=D[153]),)),
    "154": mc(
        "O gráfico mostra, para quatro gêneros de livros, o **estoque** (autores brasileiros + estrangeiros) e a **demanda** da enquete:\n- ficção: 80 + 120 = 200; demanda 160;\n- autoajuda: 50 + 80 = 130; demanda cerca de 136;\n- romance: 40 + 106 = 146; demanda 140;\n- biografia: 46 + 50 = 96; demanda 80.\n\nO gerente só vai encomendar o gênero cujo estoque **não atende** a demanda.\n\nA pergunta: qual gênero e por quê?",
        "Compare, gênero por gênero, **estoque total** com **demanda**:\n- ficção: 200 ≥ 160 ✔;\n- **autoajuda: 130 < ~136** ✘;\n- romance: 146 ≥ 140 ✔;\n- biografia: 96 ≥ 80 ✔.\n\nSó a **autoajuda** tem estoque menor que a demanda. Resposta **C**.",
        {"A": "Ficção tem a maior demanda, mas também o maior estoque (200), que sobra.",
         "B": "Ter a menor demanda não é motivo para encomendar; o critério é estoque insuficiente.",
         "D": "Biografia tem o menor estoque, mas a demanda também é pequena (80) e o estoque (96) dá conta.",
         "E": "O critério não separa brasileiros e estrangeiros; o romance tem estoque total suficiente."},
        "Em gráficos de barras agrupadas, **some as barras** de cada categoria antes de comparar com a linha.",
        [rec("pol154", "correta", "Poliedro")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Comparar soma de barras com linha de demanda")],
        "**Objetivo:** interpretar um gráfico combinado (barras e linha) para tomar uma decisão.\n\n**O que facilita:** a diferença na autoajuda é visível no gráfico.\n\n**O que dificulta:** as alternativas trazem justificativas \"plausíveis\" com critérios diferentes (maior demanda, menor estoque); é preciso usar o critério do enunciado.\n\n**Dados do INEP:** MT H26; fácil.",
        "Use a questão para treinar a leitura do critério: peça que os alunos reescrevam a regra do gerente com as próprias palavras e só então olhem o gráfico. Depois invente outro critério (encomendar o gênero com maior diferença) e veja se a resposta muda.",
        "Livrarias e supermercados usam dados de vendas e estoque para decidir compras. Errar a previsão gera falta de produto ou encalhe, os dois com custo.",
        (),
        (POL.format(n=154),)),
    "155": mc(
        "**Dez casais** fundaram um grupo de dança e vão formar uma diretoria com **presidente, secretário e tesoureiro**. Regra: **no máximo uma pessoa de cada casal** pode ter um cargo.\n\nA pergunta: quantas diretorias diferentes são possíveis?",
        "Escolha cargo por cargo (a ordem importa, porque os cargos são diferentes):\n- **presidente:** qualquer uma das **20** pessoas;\n- **secretário:** não pode ser o presidente nem seu cônjuge → 20 − 2 = **18**;\n- **tesoureiro:** tiram-se os dois casais já usados → 20 − 4 = **16**.\n\nTotal: **20 × 18 × 16**. Resposta **B**.\n\nConferindo por outro caminho: escolher os casais para cada cargo (10 × 9 × 8) e, em cada casal, qual pessoa (2 × 2 × 2) dá 10 × 9 × 8 × 8 = 20 × 18 × 16.",
        {"A": "10 × 9 × 8 escolhe os casais, mas esquece que, em cada casal, há 2 pessoas possíveis.",
         "C": "20 × 19 × 18 ignora a regra: permitiria marido e mulher na mesma diretoria.",
         "D": "10 × 9 × 8 × 2 considera a escolha da pessoa só em um dos casais; são três casais, cada um com 2 opções (× 8).",
         "E": "20 × 18 × 16 já conta tudo; multiplicar por 2 conta cada diretoria duas vezes."},
        "No princípio multiplicativo, a cada escolha **tire as opções proibidas** pela regra. Aqui, cada escolha elimina **duas** pessoas (a escolhida e o cônjuge).",
        [rec("pfc", "correta"), rec("permutacao", "dica"), rec("pol155", "analise", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Princípio multiplicativo com restrição (um por casal)")],
        "**Objetivo:** aplicar o princípio fundamental da contagem com uma restrição.\n\n**O que facilita:** as alternativas estão em forma de produto, sem precisar calcular.\n\n**O que dificulta:** perceber que cada escolha elimina duas pessoas; C (sem restrição) e A (esquecendo as duas pessoas por casal) são tentadoras.\n\n**Dados do INEP:** MT H2; difícil.",
        "Reduza o problema: 3 casais e 2 cargos. Os alunos listam todas as possibilidades (6 × 4 = 24) e conferem com a fórmula. Depois voltam aos 10 casais.",
        "Regras de representatividade (como limitar parentes na mesma diretoria) são comuns em estatutos de associações, condomínios e órgãos públicos, para evitar concentração de poder.",
        recp("pfc", "permutacao"),
        (POL.format(n=155),)),
    "156": mc(
        "Um banhista fez um **esboço** de um sol que mede **20 cm** de largura e 20 cm de altura. O artista ampliou o desenho na areia, mantendo as proporções, e essas medidas passaram a **30 m**.\n\nA pergunta: em que escala o esboço representa a obra?",
        "Escala = medida no desenho ÷ medida real, **na mesma unidade**.\n\n30 m = **3 000 cm**. Escala = 20 ÷ 3 000 = **1 ÷ 150**, ou seja, **1 : 150**. Resposta **E**.",
        {"A": "1 : 1,5 vem de dividir 30 por 20 sem converter metros em centímetros.",
         "B": "1 : 2,25 é (1,5)²: uma razão de áreas, e ainda sem converter as unidades.",
         "C": "1 : 10 não corresponde à razão entre 20 cm e 3 000 cm.",
         "D": "1 : 100 corresponderia a uma obra de 20 m, não de 30 m."},
        "Escala só faz sentido com **unidades iguais**: converta tudo para centímetros antes de dividir.",
        [rec("escala", "correta"), rec("des156", "analise", "Descomplica"), rec("apr156", "B", "Aprova Total")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala de ampliação: 20 cm para 30 m")],
        "**Objetivo:** determinar uma escala a partir de medidas em unidades diferentes.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** a conversão de metros para centímetros (A) e a confusão entre escala linear e de área (B).\n\n**Dados do INEP:** MT H11; dificuldade mediana.",
        "Peça que os alunos façam um desenho pequeno e calculem o tamanho que ele teria na quadra da escola em escalas 1 : 50 e 1 : 100. Se possível, desenhem com giz na quadra.",
        "Artistas de areia e de murais grandes usam grades e escalas para ampliar esboços. A mesma técnica é usada em plantas de casas, maquetes e mapas.",
        recp("escala"),
        (DES.format(s=D[156]), APR.format(p=61405))),
    "157": mc(
        "Num estudo com enfermeiros, a concentração de **cortisol** (hormônio ligado ao estresse) na saliva **num dia de trabalho (T)** foi, em média, **1,59 vezes** a de **um dia de folga (F)**.\n\nA pergunta: qual relação entre T e F foi obtida?",
        "\"T é 1,59 **vezes** F\" significa T = 1,59 · F. Dividindo os dois lados por F:\n\n**T/F = 1,59**. Resposta **C**.",
        {"A": "T = 1,59 + F seria \"1,59 **a mais**\", uma soma; o texto fala em \"vezes\".",
         "B": "Além de usar soma, inverte os papéis: diz que F é maior que T.",
         "D": "F/T = 1,59 inverte a razão: diria que no dia de folga o cortisol é maior.",
         "E": "O produto F · T não tem significado no texto."},
        "\"**A é k vezes B**\" → A = k·B → **A/B = k**. Cuidado com a ordem da divisão.",
        [rec("proporcionalidade", "dica"), rec("des157", "correta", "Descomplica"), rec("apr157", "analise", "Aprova Total")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Tradução de \"k vezes\" em razão T/F = k"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Modelar uma relação verbal com equação")],
        "**Objetivo:** traduzir uma relação verbal multiplicativa em linguagem algébrica.\n\n**O que facilita:** é uma única relação.\n\n**O que dificulta:** confundir \"vezes\" com \"a mais\" (A) e inverter a razão (D).\n\n**Dados do INEP:** MT H19; dificuldade mediana.",
        "Faça uma lista de frases do cotidiano (\"o preço dobrou\", \"custa 10 reais a mais\", \"tem um terço da altura\") e peça que os alunos escrevam cada uma como equação. Discuta a diferença entre relações aditivas e multiplicativas.",
        "O estudo citado (Revista da Escola de Enfermagem da USP, 2013) mostra como o estresse no trabalho de profissionais de saúde pode ser medido por marcadores biológicos, tema que ganhou destaque depois da pandemia.",
        recp("proporcionalidade"),
        (DES.format(s=D[157]), APR.format(p=61406))),
    "158": mc(
        "Um estacionamento tem **120 vagas, todas ocupadas**. Despesas: **R$ 14 240,00** de manutenção + **R$ 36,00 de seguro por veículo**. O seguro vai **subir 20%**; a manutenção não muda. O dono quer **lucro de R$ 10 000,00** por mês.\n\nA pergunta: qual será a nova mensalidade?",
        "**1. Novo seguro por veículo:** 36 × 1,20 = **R$ 43,20**; para 120 vagas: 43,20 × 120 = **R$ 5 184,00**.\n\n**2. Despesas totais:** 14 240 + 5 184 = **R$ 19 424,00**.\n\n**3. Arrecadação necessária:** despesas + lucro = 19 424 + 10 000 = **R$ 29 424,00**.\n\n**4. Mensalidade:** 29 424 ÷ 120 = **R$ 245,20**. Resposta **C**.",
        {"A": "R$ 185,60 é menor que o necessário: com esse valor, as 120 mensalidades não cobrem despesas + lucro (R$ 29 424,00).",
         "B": "R$ 226,09 não corresponde à divisão do total necessário pelas 120 vagas.",
         "D": "R$ 268,93 é mais do que o necessário; aparece quando o aumento de 20% é aplicado sobre uma base errada.",
         "E": "R$ 285,60 também passa do valor necessário; confira se cada despesa foi contada uma única vez."},
        "Monte a conta em blocos: **despesas novas + lucro = arrecadação**; depois divida pelo número de clientes.",
        [rec("des158", "correta", "Descomplica"), rec("apr158", "analise", "Aprova Total"), rec("assaad158", "D", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumento de 20% no seguro por veículo"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Receita = despesas + lucro")],
        "**Objetivo:** calcular um preço a partir de custos fixos, custos por unidade e lucro desejado.\n\n**O que facilita:** os números fecham bem.\n\n**O que dificulta:** aplicar os 20% só ao seguro (não à manutenção) e lembrar de incluir o lucro.\n\n**Dados do INEP:** MT H18; dificuldade mediana.",
        "Proponha que os alunos montem a \"planilha\" de um negócio simples (cantina, rifa da turma): custos fixos, custos por unidade, lucro desejado e preço. Depois simulem um aumento de custo e recalculem.",
        "Reajustes de mensalidades, aluguéis e planos costumam repassar aumentos de custos. Entender a composição do preço ajuda o consumidor a avaliar se um reajuste é razoável.",
        (),
        (DES.format(s=D[158]), APR.format(p=61407), "https://plataformaassaad.com.br/questao-165-caderno-amarelo-enem-2025-dia-2/")),
    "159": mc(
        "Uma sorveteria guarda sorvete em potes de **20 000 cm³** e serve porções de **250 mL** por taça.\n\nA pergunta: quantas taças saem de um pote cheio?",
        "Use a equivalência **1 cm³ = 1 mL**. Então o pote tem **20 000 mL** (20 litros).\n\n20 000 ÷ 250 = **80 taças**. Resposta **D**.",
        {"A": "5 taças viria de dividir 20 por 4 sem converter corretamente as unidades.",
         "B": "8 taças erra a conversão por um fator 10.",
         "C": "50 taças aparece com erros de conversão ou divisão (por exemplo, usar 400 mL por taça).",
         "E": "800 taças erra a conversão para mais (dez vezes o correto)."},
        "Guarde: **1 mL = 1 cm³** e **1 L = 1 000 cm³ = 1 dm³**.",
        [rec("litro", "correta"), rec("metro_cubico", "dica"), rec("des159", "analise", "Descomplica"), rec("apr159", "B", "Aprova Total")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão cm³ ↔ mL e divisão em porções")],
        "**Objetivo:** converter unidades de volume e calcular quantas porções cabem num recipiente.\n\n**O que facilita:** a conversão é direta (1 cm³ = 1 mL).\n\n**O que dificulta:** quem não lembra a equivalência erra por fatores de 10.\n\n**Dados do INEP:** MT H12; dificuldade mediana.",
        "Traga um copo medidor e um cubinho de 1 cm³ (ou de 1 dm³ de papelão) para mostrar que um cubo de 10 cm de aresta tem 1 litro. Depois os alunos estimam quantos copos de 250 mL cabem numa garrafa de 2 L.",
        "Embalagens de sorvete e de bebidas trazem o volume em litros ou mililitros; potes de \"2 litros\" de sorvete têm 2 000 cm³. Comparar preço por litro ajuda a escolher a embalagem mais vantajosa.",
        recp("litro", "metro_cubico"),
        (DES.format(s=D[159]), APR.format(p=61408))),
    "161": mc(
        "A figura mostra quarteirões (quadrados cinza) e uma rosa dos ventos. A casa do amigo é o quadradinho **A**, no canto **superior esquerdo** (noroeste) de um quarteirão. João mora numa casa de esquina no canto **nordeste** do seu quarteirão. O caminho dele: anda **para oeste** ao longo do próprio quarteirão, vira à direita (**norte**), anda **3 quarteirões**, vira à esquerda (**oeste**), e a casa do amigo fica no **segundo quarteirão** a oeste.\n\nA pergunta: qual é o quarteirão de João?",
        "Resolva **de trás para frente**, partindo do quarteirão de A (3ª coluna, 4ª linha de cima para baixo):\n- no último trecho, João anda para **oeste** e encontra A no **2º quarteirão**: então ele virou à esquerda numa esquina **duas colunas a leste** de A → coluna **5**;\n- a casa de A fica no canto de cima do quarteirão, então João anda pela rua **acima da 4ª linha**;\n- antes disso, ele subiu **3 quarteirões**: começou na rua acima da **7ª linha** (a última), na coluna 5;\n- e ele saiu do canto **nordeste** do seu quarteirão andando para oeste ao longo dele: seu quarteirão é o da **coluna 5, 7ª linha**: o **P**.\n\nResposta **A**.",
        {"B": "Q fica no alto do mapa; de lá, andar 3 quarteirões para o norte sairia da figura.",
         "C": "R está na 1ª coluna, a oeste de A; o caminho termina andando para oeste até A, então João começa a leste dela.",
         "D": "S está na mesma linha de A; de S não seria preciso subir 3 quarteirões.",
         "E": "T está na 6ª coluna: andando para oeste ao longo de T e subindo, A ficaria no 3º quarteirão, não no 2º."},
        "Em trajetos com várias viradas, comece pelo **destino** e faça o caminho **ao contrário**, invertendo as direções.",
        [rec("ponto_cardeal", "dica"), rec("rosa_ventos", "B"), rec("des161", "correta", "Descomplica"), rec("apr161", "analise", "Aprova Total")],
        [cl(MAT, "Conhecimentos geométricos", "posições de retas", "Localização e deslocamento em malha com pontos cardeais"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Deslocamentos em malha quadriculada")],
        "**Objetivo:** interpretar instruções de deslocamento com pontos cardeais e localizar um ponto de partida.\n\n**O que facilita:** a malha é regular e há rosa dos ventos.\n\n**O que dificulta:** \"virar à direita\" depende do sentido de quem anda; e o detalhe dos cantos (nordeste do quarteirão de João, noroeste do quarteirão de A) muda a contagem. Uma das resoluções consultadas troca letras ao descrever o caminho, mas o gabarito oficial (P) confere com o raciocínio acima.\n\n**Dados do INEP:** MT H6; dificuldade mediana.",
        "Faça a atividade no pátio: desenhe a malha com giz e peça que um aluno siga as instruções de olhos no papel enquanto outro confere. Depois, os alunos criam instruções para colegas acharem um \"tesouro\".",
        "Aplicativos de navegação dão instruções como \"vire à direita em 200 m\". Saber se orientar sem o celular, usando mapas e pontos cardeais, ainda é útil em trilhas, provas e emergências.",
        recp("ponto_cardeal", "rosa_ventos"),
        (DES.format(s=D[161]), APR.format(p=61402))),
    "162": mc(
        "Uma empresa produziu, num mês, **110 t de plástico de petróleo** e **80 t de plástico reciclado** (total 190 t). Reciclar 1 t custa **R$ 500,00**, que é **5%** do custo de produzir 1 t a partir de petróleo. No mês seguinte, ela quer produzir as mesmas **190 t** com **custo pelo menos 50% menor**.\n\nA pergunta: quantas toneladas, no mínimo, devem vir da reciclagem?",
        "**1. Custo do plástico de petróleo:** 500 é 5% de x → x = 500 ÷ 0,05 = **R$ 10 000 por tonelada**.\n\n**2. Custo atual:** 110 × 10 000 + 80 × 500 = 1 100 000 + 40 000 = **R$ 1 140 000**.\n\n**3. Meta:** no máximo a metade: **R$ 570 000**.\n\n**4. Inequação** (r = toneladas recicladas):\n500r + 10 000(190 − r) ≤ 570 000\n1 900 000 − 9 500r ≤ 570 000\n9 500r ≥ 1 330 000 → **r ≥ 140**.\n\nResposta **B**.",
        {"A": "Com 135 t recicladas, o custo fica acima de R$ 570 000 (a meta não é atingida).",
         "C": "155 t atinge a meta, mas não é o **mínimo**.",
         "D": "160 t é o dobro das 80 t atuais: \"dobrar a reciclagem\" não é o que a meta pede.",
         "E": "175 t também cumpre a meta, mas está longe do mínimo."},
        "\"Pelo menos 50% de redução\" vira **inequação**: custo novo ≤ metade do custo atual. Resolva e pegue o **menor** valor que satisfaz.",
        [rec("des162", "correta", "Descomplica"), rec("apr162", "analise", "Aprova Total")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação do 1º grau para custo de produção"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Custo por tonelada a partir de 5%")],
        "**Objetivo:** modelar uma meta de redução de custos com uma inequação do 1º grau.\n\n**O que facilita:** os números redondos depois de achar o custo de R$ 10 000.\n\n**O que dificulta:** interpretar \"5% do custo\" no sentido certo e montar a inequação com a produção total fixa (190 t).\n\n**Dados do INEP:** MT H23; difícil.",
        "Peça que os alunos testem as alternativas na expressão do custo (montando uma tabela) antes de resolver a inequação. Discuta por que a reciclagem é mais barata nesse exemplo e quando isso não acontece na vida real.",
        "No Brasil, a reciclagem de plástico ainda é baixa em comparação com a de latas de alumínio. Leis de logística reversa obrigam empresas a recolher parte das embalagens que colocam no mercado.",
        (),
        (DES.format(s=D[162]), APR.format(p=61403))),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 161 a 170."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D2_CD7"
MAT = "Matemática"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-2-10-11-2024-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2024"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/segundo-dia/{s}/"
DS = {
    161: "o-grafico-que-descreve-em-cada-instante-maior-altura-de-coluna-de-agua-dentre-aquelas-que-vao",
    162: "qual-e-o-mes-que-esse-cliente-devera-escolher-para-realizar-compra-apartamento",
    163: "medida-comprimento-dessa-correia-em-centimetro-e",
    164: "distancia-em-quilometro-entre-o-hospital-e-cada-um-dos-postos-de-saude-e-um-valor-entre",
    165: "para-isso-reducao-tempo-em-que-o-sinal-ficara-vermelho",
    166: "expressao-que-relaciona-dq-e-dr-e",
    168: "o-tipo-de-grafico-que-descreve-o-comportamento-oscilatorio",
    169: "probabilidade-de-se-descobrir-o-padrao-dessa-cifra-de-cesar-apenas-na-terceira-tentativa-e-dada",
    170: "o-valor-aproximado-da-magnitude-m2-segundo-terremoto-expresso-com-uma-casa-decimal-e-igual",
}
for n, s in DS.items():
    novo(f"desc{n}", f"Questão {n}: resolução (Descomplica)", DESC.format(s=s), "comentario")
for n in (161, 162, 166, 168):
    novo(f"ass{n}", f"Questão {n}: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
for n in (164, 167, 169, 170):
    novo(f"pol{n}", f"Questão {n}: resolução (Poliedro Resolve)", POL.format(n=n), "comentario")
novo("profez164", "Questão 164: resolução (Profez)", "https://profez.com.br/questoes-enem/2024/matematica/a-prefeitura-de-uma-cidade-planeja-construir-tres-postos-de-saude-esses-postos-devem-ser", "comentario")
novo("qb_dens", "Densidade demográfica (Quero Bolsa)", "https://querobolsa.com.br/enem/geografia/densidade-demografica", "artigo")

novo("vazao", "Vazão", "https://pt.wikipedia.org/wiki/Vaz%C3%A3o", "wikipedia")
novo("pg", "Progressão geométrica", "https://pt.wikipedia.org/wiki/Progress%C3%A3o_geom%C3%A9trica", "wikipedia")
novo("correia", "Correia (mecânica)", "https://pt.wikipedia.org/wiki/Correia_(mec%C3%A2nica)", "wikipedia")
novo("circunferencia", "Circunferência (comprimento e arcos)", "https://pt.wikipedia.org/wiki/Circunfer%C3%AAncia", "wikipedia")
novo("circuncentro", "Circuncentro", "https://pt.wikipedia.org/wiki/Circuncentro", "wikipedia")
novo("tri_equilatero", "Triângulo equilátero", "https://pt.wikipedia.org/wiki/Tri%C3%A2ngulo_equil%C3%A1tero", "wikipedia")
novo("probabilidade", "Probabilidade", "https://pt.wikipedia.org/wiki/Probabilidade", "wikipedia")
novo("prob_cond", "Probabilidade condicionada (eventos independentes)", "https://pt.wikipedia.org/wiki/Probabilidade_condicionada", "wikipedia")
novo("racional", "Número racional (frações, números mistos e decimais)", "https://pt.wikipedia.org/wiki/N%C3%BAmero_racional", "wikipedia")
novo("oscilacao", "Oscilação (amplitude e período)", "https://pt.wikipedia.org/wiki/Oscila%C3%A7%C3%A3o", "wikipedia")
novo("oscilador", "Oscilador harmônico", "https://pt.wikipedia.org/wiki/Oscilador_harm%C3%B4nico", "wikipedia")
novo("cesar", "Cifra de César", "https://pt.wikipedia.org/wiki/Cifra_de_C%C3%A9sar", "wikipedia")
novo("richter", "Escala de Richter", "https://pt.wikipedia.org/wiki/Escala_de_Richter", "wikipedia")
novo("magnitude", "Magnitude sísmica", "https://pt.wikipedia.org/wiki/Magnitude_s%C3%ADsmica", "wikipedia")

F = {
    "161": mc(
        "Um tanque retangular tem dois anteparos verticais que dividem a base em **três partes iguais**. Da esquerda para a direita: compartimento 1 | anteparo de altura **H/4** | compartimento 2 | anteparo de altura **H/2** | compartimento 3. A água entra pelo teto, sobre o **compartimento 3**, com vazão constante, e o tanque enche em **12 horas**.\n\nA pergunta: qual gráfico mostra, a cada instante, a **maior altura** de água entre as colunas formadas?",
        "Cada compartimento tem 1/3 da base. Encher a altura h num compartimento leva o mesmo tempo que encher h/3 no tanque todo. Como o tanque inteiro leva 12 h:\n\n1. **Compartimento 3 até H/2:** volume = (1/3) × (1/2) = 1/6 do tanque → **2 h**. A maior altura sobe de 0 a H/2.\n2. A água transborda para o **compartimento 2** e o enche até H/4: 1/12 do tanque → 1 h. Depois transborda para o **compartimento 1** até H/4: mais 1 h. Em seguida, 1 e 2 sobem juntos de H/4 a H/2: 2 × (1/3) × (1/4) = 1/6 → 2 h. Nesse tempo todo (de 2 h a 6 h), o compartimento 3 está parado em H/2: a **maior altura fica constante**.\n3. **De 6 h a 12 h:** os três compartimentos sobem juntos de H/2 até H (metade do tanque, 6 h).\n\nGráfico: subida de 0 a 2 h, patamar de 2 h a 6 h, subida mais lenta de 6 h a 12 h. É o gráfico **B**.",
        {"A": "O patamar termina em 4 h, como se bastasse encher o compartimento 2 até H/2. Esquece que o compartimento 1 também precisa ser preenchido (de 4 h a 6 h a maior altura continua H/2).",
         "C": "O patamar vai até 10 h, e o final fica rápido demais. Depois de 6 h os três compartimentos sobem juntos, e isso leva 6 h, não 2 h.",
         "D": "Mostra degraus e quedas da maior altura. Mas a maior altura nunca diminui: a água do compartimento 3 não desce, só transborda.",
         "E": "Também mostra a maior altura caindo entre 2 h e 4 h, o que não acontece; além disso, os saltos verticais indicariam mudanças instantâneas de altura."},
        "Divida o enchimento em **etapas** (quem está enchendo em cada momento) e calcule o tempo de cada uma pela fração do volume total. A \"maior altura\" só pode ficar **parada ou subir**.",
        [rec("vazao", "dica"), rec("ass161", "analise", "Plataforma Assaad"), rec("desc161", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Gráfico de altura × tempo no enchimento de recipiente com compartimentos"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Frações do volume de um paralelepípedo e tempo de enchimento com vazão constante")],
        "**Objetivo:** modelar o enchimento por etapas e associar a um gráfico.\n\n**O que facilita:** a vazão é constante e os compartimentos são iguais.\n\n**O que dificulta:** acompanhar a ordem dos transbordamentos e perceber que a \"maior altura\" fica parada enquanto os outros compartimentos enchem. Os tempos de cada etapa foram conferidos em Python.\n\n**Dados do INEP:** H15 (identificar a relação de dependência entre grandezas); dificuldade alta (nota 810, na escala de Matemática).",
        "Monte o tanque com uma caixa de sapato forrada com plástico e dois pedaços de papelão de alturas diferentes. Despeje água com um copo a cada \"minuto\" e marque a maior altura numa tabela. O patamar aparece na prática.",
        "Reservatórios com compartimentos e vertedouros (como caixas separadoras de água e óleo em postos) funcionam pela mesma lógica de transbordamento em etapas.",
        recp("vazao"),
        (DESC.format(s=DS[161]), ASS.format(n=161))),
    "162": mc(
        "Um apartamento é pago em **100 parcelas mensais**; a 1ª é paga na compra e cada parcela seguinte é a anterior com um **acréscimo percentual fixo** (as parcelas só aumentam). A imobiliária paga as parcelas que caem no **mês de aniversário** do comprador. O cliente faz aniversário em **maio**.\n\nA pergunta: em que mês ele deve comprar para pagar o menor total?",
        "Ele quer que a imobiliária pague **as parcelas mais caras** e **o maior número delas**.\n\n**1. Quantos maios cabem em 100 meses?** 100 = 8 × 12 + 4. Em 8 anos e 4 meses, um mês do ano aparece **9 vezes** se estiver entre os 4 primeiros meses do financiamento; caso contrário, aparece 8 vezes.\n\n**2. Quais parcelas devem cair em maio?** As mais caras são as últimas. O ideal é que a **100ª** parcela caia em maio. Voltando: se a 100ª é em maio, as parcelas de maio são a 100ª, 88ª, 76ª, …, 16ª e **4ª**: nove parcelas, as mais caras possíveis.\n\n**3. Mês da compra:** se a 4ª parcela é em maio, a 1ª é em **fevereiro**. Resposta **A**.",
        {"B": "Comprando em abril, maio é a 2ª, 14ª, …, 98ª parcela: também 9 parcelas, mas cada uma é mais barata que no caso de fevereiro (a última de maio seria a 98ª, não a 100ª).",
         "C": "Comprando em maio, as parcelas de maio são a 1ª, 13ª, …, 97ª: nove, mas as mais baratas de cada ano.",
         "D": "Comprando em junho, maio só aparece 8 vezes (12ª, 24ª, …, 96ª): uma parcela a menos paga pela imobiliária.",
         "E": "Comprando em agosto, maio é a 10ª, 22ª, …, 94ª parcela: só 8 vezes e nenhuma das mais caras."},
        "Em parcelas crescentes, o benefício vale mais **no fim**. Faça a última parcela coincidir com o mês do benefício e conte para trás.",
        [rec("pg", "dica"), rec("ass162", "analise", "Plataforma Assaad"), rec("desc162", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Parcelas com acréscimo percentual fixo (crescentes)"),
         cl(MAT, "Conhecimentos numéricos", "divisibilidade", "Contagem de meses: 100 = 8 × 12 + 4 e posição das parcelas de maio")],
        "**Objetivo:** usar a ideia de parcelas crescentes e contagem de meses para tomar uma decisão.\n\n**O que facilita:** não há contas com juros; o raciocínio é qualitativo.\n\n**O que dificulta:** perceber que importam **duas** coisas: o número de maios (9 ou 8) e a posição deles (mais no fim = parcelas mais caras). Quem pensa só na quantidade fica entre fevereiro, março, abril e maio; quem compra no próprio mês de aniversário marca C.\n\n**Dados do INEP:** H5 (avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos); dificuldade alta (nota 838, na escala de Matemática).",
        "Faça uma \"linha do tempo\" de 100 casinhas e peça que os alunos pintem os maios para compras em meses diferentes. Fica visível quem ganha 9 parcelas e quem ganha as últimas.",
        "Financiamentos imobiliários costumam ter parcelas corrigidas por índices de inflação; campanhas com \"parcela grátis\" exigem atenção a qual parcela é perdoada.",
        recp("pg"),
        (DESC.format(s=DS[162]), ASS.format(n=162))),
    "163": mc(
        "Duas polias são ligadas por uma correia esticada: polia pequena de raio **r = 4 cm** e grande de raio **R = 8 cm**. Os trechos retos da correia medem **15 cm** cada. Na polia pequena, a correia cobre um arco de **150°**. Use π = 3.\n\nA pergunta: qual o comprimento da correia?",
        "A correia é formada por dois trechos retos e dois arcos.\n\n**1. Trechos retos:** 2 × 15 = **30 cm**.\n\n**2. Arco na polia pequena:** 150° de 360°: (150/360) × 2 × 3 × 4 = (5/12) × 24 = **10 cm**.\n\n**3. Arco na polia grande:** como os trechos retos são tangentes às duas polias, o ângulo que sobra na grande é 360° − 150° = **210°**: (210/360) × 2 × 3 × 8 = (7/12) × 48 = **28 cm**.\n\n**Total:** 30 + 10 + 28 = **68 cm**. Resposta **D**.",
        {"A": "Não encontramos uma conta com os dados que leve a 54 cm. Ele é 14 cm menor que o correto.",
         "B": "Não encontramos uma conta com os dados que leve a 60 cm.",
         "C": "66 cm sai de supor que a correia cobre **meia volta** em cada polia: 30 + 3 × 4 + 3 × 8 = 66. Isso só vale para polias iguais; aqui a grande é envolvida por 210°.",
         "E": "Não encontramos uma conta com os dados que leve a 72 cm. Trocar os ângulos (210° na pequena e 150° na grande) daria 64 cm, também diferente."},
        "Comprimento de arco = (ângulo ÷ 360°) × 2πr. Em sistemas de duas polias com correia aberta, os ângulos de contato nas duas polias **somam 360°**.",
        [rec("correia", "enunciado"), rec("circunferencia", "correta"), rec("desc163", "C", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Comprimento de arcos de 150° e 210° em polias"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Comprimento total de correia: arcos + segmentos tangentes")],
        "**Objetivo:** calcular comprimentos de arco e somar com segmentos tangentes.\n\n**O que facilita:** os trechos retos e o ângulo de uma polia são dados.\n\n**O que dificulta:** deduzir o ângulo de contato na polia grande (210°). Usar meia volta em cada polia leva a C (conferido em Python); para A, B e E não encontramos origem.\n\n**Fontes:** só encontramos a página do Descomplica desta questão; a conta foi refeita por dois caminhos (frações de volta e comprimento de arco em cada polia).\n\n**Dados do INEP:** H12 (resolver situação-problema que envolva medidas de grandezas); dificuldade alta (nota 798, na escala de Matemática).",
        "Use duas tampas de tamanhos diferentes e um elástico ou barbante: meça o comprimento do barbante e compare com a conta. Mostre com um transferidor que os dois ângulos de contato somam 360°.",
        "Correias de motores de carro (correia dentada, correia do alternador) têm comprimento especificado pelo fabricante; a troca na quilometragem indicada evita quebras.",
        recp("correia", "circunferencia"),
        (DESC.format(s=DS[163]),)),
    "164": mc(
        "Três postos de saúde, P₁, P₂ e P₃, ficam a **10 km uns dos outros** (formam um triângulo equilátero). O hospital H fica à **mesma distância** dos três postos.\n\nA pergunta: essa distância, em km, está entre quais valores?",
        "O ponto que fica à mesma distância dos três vértices de um triângulo é o **circuncentro** (centro da circunferência que passa pelos vértices). No triângulo equilátero ele coincide com o baricentro, que fica a **2/3 da altura** a partir de cada vértice.\n\n**1. Altura:** h = 10√3 ÷ 2 ≈ 8,66 km.\n**2. Distância H → posto:** (2/3) × 8,66 ≈ **5,77 km** (ou 10 ÷ √3).\n\n5,77 está **entre 5 e 6**. Resposta **C**.",
        {"A": "Entre 2 e 3 está a distância do hospital até os **lados** do triângulo (1/3 da altura ≈ 2,89 km), não até os postos (vértices).",
         "B": "Entre 4 e 5 está a **metade da altura** (≈ 4,33 km). O centro não fica no meio da altura, mas a 2/3 dela a partir do vértice.",
         "D": "Entre 7 e 8 está 10 ÷ √2 ≈ 7,07, mas essa conta não tem relação com o triângulo equilátero. Não encontramos um erro típico que leve a esse intervalo.",
         "E": "Entre 8 e 9 está a **altura inteira** (≈ 8,66 km). O hospital está dentro do triângulo, a 2/3 dessa altura do vértice."},
        "No triângulo equilátero, o centro fica a **2/3 da altura** a partir do vértice e a **1/3** a partir do lado. Altura = lado × √3 ÷ 2.",
        [rec("circuncentro", "correta"), rec("tri_equilatero", "dica"), rec("desc164", "A", "Descomplica"), rec("pol164", "correta", "Poliedro"), rec("profez164", "B", "Profez")],
        [cl(MAT, "Conhecimentos geométricos", "relações métricas nos triângulos", "Circuncentro do triângulo equilátero: 2/3 da altura"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Ponto equidistante de três pontos (centro da circunferência circunscrita)")],
        "**Objetivo:** identificar o ponto equidistante dos vértices e calcular sua distância.\n\n**O que facilita:** o triângulo é equilátero, e o resultado só precisa de uma faixa.\n\n**O que dificulta:** confundir distância ao vértice com distância ao lado (A) ou usar a altura inteira ou a metade dela (E, B). Conferimos em Python os valores 2,89; 4,33; 5,77 e 8,66.\n\n**Dados do INEP:** H8 (resolver situação-problema que envolva conhecimentos geométricos de espaço e forma); dificuldade alta (nota 775, na escala de Matemática).",
        "Recorte um triângulo equilátero de papel, dobre as três medianas e marque o centro. Meça com régua a distância do centro ao vértice e ao lado e compare com 2/3 e 1/3 da altura.",
        "Escolher locais equidistantes é um problema real de planejamento urbano: unidades de saúde, escolas e bases de ambulâncias são posicionadas para reduzir o tempo de deslocamento da população.",
        recp("circuncentro", "tri_equilatero"),
        (DESC.format(s=DS[164]), POL.format(n=164), "https://profez.com.br/questoes-enem/2024/matematica/a-prefeitura-de-uma-cidade-planeja-construir-tres-postos-de-saude-esses-postos-devem-ser")),
    "165": mc(
        "Cada um dos dois semáforos fica vermelho **15 s a cada 60 s**; a chance de um ônibus pegar um deles vermelho é 15/60. A prefeitura vai reduzir o tempo de vermelho **igualmente** nos dois, para que a probabilidade de pegar **os dois vermelhos** numa viagem seja **4/100** (eventos independentes).\n\nA pergunta: de quantos segundos é a redução?",
        "**1. Probabilidade dos dois vermelhos:** para eventos independentes, multiplica-se: p × p = p² = 4/100.\n**2. Probabilidade de cada um:** p = √(4/100) = **2/10 = 0,2**.\n**3. Novo tempo de vermelho:** 0,2 × 60 = **12 s**.\n**4. Redução:** 15 − 12 = **3 s**. Resposta **B**.",
        {"A": "Não encontramos uma conta com os dados que leve a 1,35 s. Com essa redução, o vermelho duraria 13,65 s e a probabilidade de pegar os dois seria cerca de 5,2/100.",
         "C": "Não encontramos uma conta com os dados que leve a 9 s. Com essa redução, o vermelho duraria 6 s e a probabilidade de pegar os dois seria só 1/100.",
         "D": "12,60 s é a redução obtida quando se usa 4/100 como a probabilidade de **cada** semáforo (sem tirar a raiz): vermelho de 0,04 × 60 = 2,4 s, redução 15 − 2,4 = 12,6.",
         "E": "13,80 s sai de **dividir** 4/100 por 2 em vez de tirar a raiz: cada semáforo com 2/100 → 1,2 s de vermelho → redução 13,8 s."},
        "Para dois eventos independentes **iguais**, P(ambos) = p². O caminho de volta é a **raiz quadrada**, não a divisão por 2.",
        [rec("probabilidade", "correta"), rec("prob_cond", "dica"), rec("desc165", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade de dois eventos independentes: p² = 4/100"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Probabilidade como fração do tempo de vermelho no ciclo de 60 s")],
        "**Objetivo:** usar a regra do produto para eventos independentes e voltar ao tempo de semáforo.\n\n**O que facilita:** 4/100 tem raiz exata (2/10).\n\n**O que dificulta:** lembrar que \"ambos\" é produto e que, para voltar, tira-se a raiz. Os erros de D e E foram conferidos em Python; para A e C não encontramos origem.\n\n**Fontes:** só encontramos a página do Descomplica desta questão (com gabarito B, sem o cálculo aberto); a resolução foi refeita por dois caminhos (probabilidade e conferência com 12/60 × 12/60 = 4/100).\n\n**Dados do INEP:** H30 (avaliar propostas de intervenção na realidade utilizando conhecimentos de estatística e probabilidade); dificuldade muito alta (nota 872, na escala de Matemática).",
        "Simule com dois dados de 6 faces: \"vermelho\" se sair 1 ou 2. Os alunos lançam muitas vezes e contam quantas vezes os dois saem vermelhos (perto de 1/9). Depois troquem a regra e vejam como a probabilidade conjunta muda.",
        "Semáforos inteligentes, com tempos ajustados pelo fluxo, e \"ondas verdes\" em corredores de ônibus são usados para reduzir paradas e o tempo de viagem do transporte coletivo.",
        recp("probabilidade", "prob_cond"),
        (DESC.format(s=DS[165]),)),
    "166": mc(
        "A **densidade demográfica** é habitantes ÷ área. A região Q faz parte da região R: a **área** de Q é **3/4** da área de R, e a **população** de Q é **metade** da população de R.\n\nA pergunta: qual a relação entre d(Q) e d(R)?",
        "Chame de N a população de R e de A sua área. Então d(R) = N/A.\n\nPara Q: d(Q) = (N/2) ÷ (3A/4) = (N/2) × (4/(3A)) = (4/6) × N/A = **(2/3) × d(R)**.\n\nResposta **E**. (Q tem metade das pessoas em 3/4 da área: fica menos densa que R.)",
        {"A": "Não encontramos uma conta com os dados que leve a 1/4. Multiplicar as duas frações (1/2 × 3/4) daria 3/8, e não 1/4.",
         "B": "1/2 considera só a população (metade) e esquece que a área também diminuiu.",
         "C": "3/4 considera só a área e esquece que a população mudou.",
         "D": "3/2 inverte a divisão: (3/4) ÷ (1/2). A população vai no numerador e a área no denominador."},
        "Densidade = **população ÷ área**. Quando as duas mudam, divida as frações: (fração da população) ÷ (fração da área).",
        [rec("qb_dens", "enunciado"), rec("ass166", "analise", "Plataforma Assaad"), rec("desc166", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Densidade demográfica como razão; divisão de frações"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Expressão algébrica relacionando d(Q) e d(R)")],
        "**Objetivo:** manipular uma razão quando numerador e denominador mudam por frações diferentes.\n\n**O que facilita:** frações simples.\n\n**O que dificulta:** usar só uma das informações (B ou C) ou inverter a divisão (D). Conferimos em Python as alternativas B, C e D.\n\n**Dados do INEP:** H19 (identificar representações algébricas que expressem a relação entre grandezas); dificuldade mediana (nota 725, na escala de Matemática).",
        "Use dados reais do IBGE de um estado e de um município dele: calcule as duas densidades e a razão entre elas. Depois proponha frações hipotéticas, como na questão.",
        "O Censo 2022 do IBGE mostrou grandes diferenças de densidade demográfica entre as regiões brasileiras; a densidade é usada para planejar transporte, saúde e escolas.",
        recp("qb_dens"),
        (DESC.format(s=DS[166]), ASS.format(n=166))),
    "167": mc(
        "Um celular tem tela de **3 1/2 polegadas** e outro, de **4 5/6 polegadas** (números mistos).\n\nA pergunta: qual a diferença entre as telas, com uma casa decimal?",
        "Transforme os números mistos em frações (ou decimais):\n- 3 1/2 = 7/2 = **3,5**;\n- 4 5/6 = 29/6 ≈ **4,833…**.\n\nDiferença: 29/6 − 21/6 = 8/6 = 4/3 ≈ **1,3**. Resposta **D**.",
        {"A": "Não encontramos uma conta com os dados que leve a 0,1.",
         "B": "Não encontramos uma conta com os dados que leve a 0,5. A diferença só das partes fracionárias (5/6 − 1/2) daria 1/3 ≈ 0,3, e não 0,5.",
         "C": "1,0 é a diferença só das partes inteiras (4 − 3), esquecendo as frações.",
         "E": "1,8 aparece lendo o número misto como **multiplicação**: 4 × 5/6 − 3 × 1/2 = 3,33 − 1,5 ≈ 1,8. Mas 4 5/6 significa 4 + 5/6."},
        "Número misto é **soma**: 4 5/6 = 4 + 5/6. Converta para fração imprópria ou decimal antes de subtrair.",
        [rec("racional", "correta"), rec("pol167", "E", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Subtração de números mistos e aproximação decimal")],
        "**Objetivo:** operar com números mistos e arredondar.\n\n**O que facilita:** as frações são simples.\n\n**O que dificulta:** interpretar o número misto como produto (E) ou ignorar as frações (C). Conferimos em Python as origens de C e E; para A e B não encontramos.\n\n**Fontes:** só encontramos a resolução do Poliedro desta questão; a conta foi refeita por dois caminhos (frações impróprias e decimais).\n\n**Dados do INEP:** H3 (resolver situação-problema envolvendo conhecimentos numéricos); dificuldade alta (nota 762, na escala de Matemática).",
        "Peça que os alunos meçam a diagonal da tela do próprio celular com régua (em cm) e convertam para polegadas (1 pol ≈ 2,54 cm). Depois comparem com o anúncio do fabricante.",
        "O tamanho de telas de celulares e TVs é anunciado em polegadas pela medida da diagonal; telas de 6 polegadas ou mais tornaram-se comuns nos celulares atuais.",
        recp("racional"),
        (POL.format(n=167),)),
    "168": mc(
        "Amortecedores são testados por 20 minutos: os 9 primeiros simulam **asfalto** e os 11 restantes, **estrada de chão**. Para aprovação, as amplitudes das oscilações (senoides) devem ser **constantes em cada trecho** e a amplitude no **asfalto** deve ser **menor** que na estrada de chão.\n\nA pergunta: qual gráfico corresponde a um amortecedor aprovado?",
        "Confira as duas exigências em cada gráfico:\n1. **Amplitude constante em cada trecho:** as \"alturas\" dos picos não podem crescer nem diminuir dentro do mesmo trecho.\n2. **Asfalto menor que chão:** os picos dos primeiros 9 minutos devem ser **mais baixos** que os dos últimos 11.\n\nNo gráfico **A**, os picos até 9 min têm altura constante e menor; depois, todos os picos têm a mesma altura, maior. As duas condições são satisfeitas. Resposta **A**.",
        {"B": "No trecho de chão a amplitude **diminui** ao longo do tempo (os picos vão baixando): não é constante.",
         "C": "A amplitude vai **diminuindo** no trecho final, e não é maior que a do asfalto.",
         "D": "A amplitude é a **mesma** nos dois trechos (só a frequência muda). A exigência é que a do asfalto seja menor.",
         "E": "Também tem a mesma amplitude nos dois trechos; muda só a frequência (oscilações mais rápidas no início)."},
        "**Amplitude** é a altura do pico (o quanto a curva se afasta do eixo); **frequência** é quantas oscilações cabem num intervalo. Não confunda as duas.",
        [rec("oscilacao", "correta"), rec("oscilador", "B"), rec("ass168", "analise", "Plataforma Assaad"), rec("desc168", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "relações no ciclo trigonométrico e funções trigonométricas", "Amplitude e frequência em gráficos senoidais"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de gráfico por trechos com condições")],
        "**Objetivo:** distinguir amplitude e frequência em gráficos de senoides.\n\n**O que facilita:** basta comparar as alturas dos picos.\n\n**O que dificulta:** D e E mudam a frequência (o que \"parece\" mudança no gráfico) mas não a amplitude.\n\n**Dados do INEP:** H15 (identificar a relação de dependência entre grandezas); dificuldade mediana (nota 663, na escala de Matemática).",
        "Com uma corda presa numa ponta, os alunos produzem ondas: primeiro pequenas e lentas, depois grandes e rápidas. Discuta o que muda (amplitude, frequência) e relacione com os gráficos.",
        "Amortecedores gastos aumentam a oscilação da carroceria, a distância de frenagem e o desgaste dos pneus; a inspeção periódica é recomendada por fabricantes.",
        recp("oscilacao", "oscilador"),
        (DESC.format(s=DS[168]), ASS.format(n=168))),
    "169": mc(
        "Numa **Cifra de César**, cada letra é trocada pela que está um número fixo de posições à frente. Num alfabeto de 26 letras, basta descobrir em que letra o \"A\" foi transformado. Tentativas erradas são **eliminadas**.\n\nA pergunta: qual a probabilidade de descobrir o padrão **só na terceira tentativa**?",
        "**1. Quantos padrões possíveis?** O \"A\" pode virar qualquer uma das outras **25 letras** (se virasse o próprio A, não haveria código).\n\n**2. Errar, errar, acertar (sem repetir tentativas):**\n- 1ª tentativa errada: **24/25**;\n- 2ª errada (sobram 24 padrões, 23 errados): **23/24**;\n- 3ª certa (sobram 23, 1 certo): **1/23**.\n\nComo as três coisas precisam acontecer, multiplica-se: **24/25 × 23/24 × 1/23**. Resposta **E**. (O resultado simplifica para 1/25.)",
        {"A": "Soma probabilidades de acertar, como se fossem três chances \"ou\". Além disso, não considera os erros nas duas primeiras tentativas.",
         "B": "Usa as frações certas, mas **soma** em vez de multiplicar. Para \"errar **e** errar **e** acertar\", multiplica-se.",
         "C": "Multiplica três probabilidades de **acerto**; mas as duas primeiras tentativas precisam ser erradas.",
         "D": "Não elimina as tentativas erradas: mantém o denominador 25 em todas, o que vale para sorteio com reposição."},
        "\"Só na 3ª tentativa\" = **erra, erra, acerta**. Multiplique as probabilidades e, **sem reposição**, diminua o total a cada tentativa.",
        [rec("cesar", "enunciado"), rec("probabilidade", "dica"), rec("desc169", "analise", "Descomplica"), rec("pol169", "D", "Poliedro")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade de sucesso só na 3ª tentativa, sem reposição")],
        "**Objetivo:** montar uma probabilidade de eventos sucessivos sem reposição.\n\n**O que facilita:** as alternativas mostram as expressões; não é preciso calcular o valor.\n\n**O que dificulta:** perceber que são 25 padrões (não 26) e diferenciar soma de produto e com/sem reposição.\n\n**Dados do INEP:** H28 (resolver situação-problema que envolva conhecimentos de estatística e probabilidade); dificuldade muito alta (nota 854, na escala de Matemática).",
        "Os alunos codificam uma palavra com uma Cifra de César e trocam com um colega, que tenta descobrir o deslocamento. Contem quantas tentativas cada um precisou e relacionem com a probabilidade (1/25 em cada posição).",
        "A Cifra de César é hoje só um exemplo histórico; a criptografia moderna (como a usada em aplicativos de mensagem e bancos) tem tantas chaves possíveis que tentar todas é inviável.",
        recp("cesar", "probabilidade"),
        (DESC.format(s=DS[169]), POL.format(n=169))),
    "170": mc(
        "A relação entre magnitudes e energias de dois terremotos é **M₂ − M₁ = (2/3) · log(E₂/E₁)**. O primeiro teve **M₁ = 6,9**, e a energia dele foi **um décimo** da energia do segundo.\n\nA pergunta: qual a magnitude M₂, com uma casa decimal?",
        "\"A energia do primeiro foi um décimo da do segundo\": E₁ = E₂/10, ou seja, **E₂/E₁ = 10**.\n\nSubstituindo: M₂ − 6,9 = (2/3) · log 10 = (2/3) · 1 ≈ 0,67.\n\nM₂ ≈ 6,9 + 0,67 = 7,57 ≈ **7,6**. Resposta **C**.",
        {"A": "5,4 = 6,9 − 1,5: inverte a razão das energias (usa 1/10, dando log = −1) **e** troca 2/3 por 3/2.",
         "B": "6,2 sai de inverter a razão: E₂/E₁ = 1/10 → log = −1 → M₂ = 6,9 − 0,67 ≈ 6,2. Mas o segundo terremoto liberou mais energia, então tem magnitude maior.",
         "D": "Não encontramos uma conta típica que leve a 8,2 (ele corresponderia a somar 2 × 2/3 a 6,9, sem justificativa no enunciado).",
         "E": "8,4 = 6,9 + 1,5: troca o fator 2/3 por 3/2."},
        "Traduza a frase em razão **antes** de usar a fórmula: \"E₁ é um décimo de E₂\" → E₂/E₁ = 10. Confira o sentido: mais energia → magnitude maior.",
        [rec("richter", "correta"), rec("magnitude", "dica"), rec("desc170", "B", "Descomplica"), rec("pol170", "correta", "Poliedro")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Uso de logaritmo decimal na relação entre magnitude e energia (escala Richter)")],
        "**Objetivo:** aplicar uma fórmula logarítmica a partir de uma razão descrita em palavras.\n\n**O que facilita:** log 10 = 1 dispensa calculadora.\n\n**O que dificulta:** interpretar \"um décimo\" no sentido certo (inverter leva a B). Conferimos em Python as alternativas A, B e E; para D não encontramos origem verificável.\n\n**Dados do INEP:** H21 (resolver situação-problema cuja modelagem envolva conhecimentos algébricos); dificuldade alta (nota 797, na escala de Matemática).",
        "Monte uma tabela: se a energia for 10, 100, 1.000 vezes maior, quanto aumenta a magnitude? (0,67; 1,33; 2). Os alunos percebem como escalas logarítmicas \"comprimem\" grandes diferenças.",
        "Terremotos fortes, como os que atingiram a Turquia e a Síria em fevereiro de 2023 (magnitudes 7,8 e 7,7), liberam energia milhares de vezes maior que sismos de magnitude 5; por isso pequenas diferenças na escala significam grandes diferenças de destruição.",
        recp("richter", "magnitude"),
        (DESC.format(s=DS[170]), POL.format(n=170))),
}

if __name__ == "__main__":
    salvar(PROVA, F)

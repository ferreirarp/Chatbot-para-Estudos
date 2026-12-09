#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 141 a 150.

Resoluções publicadas de cada questão vistas em buscas (WebSearch, dez. 2026); a resposta foi refeita antes de gravar.
"""
from base import cl, mc, recp, salvar
from r2017reg_D2_comum import MAT, PROVA, DESC_IDX, fontes, inep, FONTE, recs_pub, chaves, desc, ass

# Resoluções publicadas vistas nas buscas (WebSearch, dez. 2026; endereços copiados dos resultados)
desc(141, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/em-uma-cantina-o-sucesso-de-venda-no-verao-sao-sucos-preparados-base-de-polpa-de-frutas/")
desc(142, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/um-casal-realiza-sua-mudanca-de-domicilio-e-necessita-colocar-numa-caixa-de-papelao-um-objeto-cubico/")
desc(143, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/um-brinquedo-infantil-caminhao-cegonha-e-formado-por-uma-carreta-e-dez-carrinhos-nela-transportados/")
desc(144, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/uma-empresa-especializada-em-conservacao-de-piscinas-utiliza-um-produto-para-tratamento-de-agua-cuja/")
desc(145, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/um-instituto-de-pesquisa-eleitorais-recebe-uma-encomenda-na-qual-margem-de-erro-devera-ser-de-no/")
desc(146, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/em-um-teleferico-turistico-bondinhos-saem-de-estacoes-ao-nivel-mar-e-topo-de-uma-montanha/")
desc(147, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/num-dia-de-tempestade-alteracao-na-profundidade-de-um-rio-num-determinado-local-foi-registrada/")
desc(148, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/uma-rede-hoteleira-dispoe-de-cabanas-simples-na-ilha-de-gotland-na-suecia-conforme-figura-1-est/")
ass(148, "https://plataformaassaad.com.br/questao-148-caderno-azul-do-enem-2017-dia-2/")
desc(149, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/figura-ilustra-uma-partida-de-campo-minado-o-jogo-presente-em-praticamente-todo-computador-pessoa/")
ass(149, "https://plataformaassaad.com.br/questao-149-caderno-azul-do-enem-2017-dia-2/")
desc(150, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/imagem-apresentada-na-figura-e-uma-copia-em-preto-e-branco-da-tela-quadrada-intitulada-o-peixe-de/")
ass(150, "https://plataformaassaad.com.br/questao-150-caderno-azul-do-enem-2017-dia-2/")



F = {
    "141": mc(
        "Um suco leva **2/3 de polpa de morango** e **1/3 de polpa de acerola** (embalagens de mesmo volume). Hoje a embalagem de morango custa **R$ 18,00** e a de acerola **R$ 14,70**; a de acerola vai subir para **R$ 15,30**.\n\nA pergunta: quanto deve baixar a embalagem de morango para o custo do suco não mudar?",
        "1. Custo atual (por \"embalagem de suco\"): 2/3 × 18,00 + 1/3 × 14,70 = 12,00 + 4,90 = **R$ 16,90**.\n2. Com a acerola nova: 1/3 × 15,30 = **5,10**. Para manter 16,90, o morango deve contribuir 16,90 − 5,10 = **11,80**.\n3. Preço do morango: 11,80 ÷ (2/3) = **R$ 17,70** → redução de 18,00 − 17,70 = **R$ 0,30**.\n\nConferência rápida: a acerola sobe R$ 0,60, mas entra com peso 1/3 (aumento de 0,20 no suco); o morango tem peso 2/3, então precisa cair 0,20 ÷ (2/3) = **0,30**. Resposta **E**.",
        {"A": "R$ 1,20 é o dobro do aumento da acerola (2 × 0,60): aplica a proporção 2 : 1 ao contrário.",
         "B": "R$ 0,90 = 0,60 × 3/2: divide o aumento inteiro pelo peso do morango, sem considerar que a acerola só pesa 1/3.",
         "C": "R$ 0,60 é o aumento da acerola: compensa real por real, ignorando que as polpas entram em proporções diferentes.",
         "D": "R$ 0,40 = 0,60 × 2/3: multiplica pelo peso do morango em vez de dividir."},
        "Calcule quanto o aumento da acerola pesa no suco (ela é só 1/3) e veja quanto o morango (2/3 do suco) precisa baixar para compensar.",
        recs_pub(141),
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Média ponderada de preços"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Operações com frações")],
        "**Objetivo:** usar proporções para manter um custo ponderado.\n\n**O que facilita:** os números foram escolhidos para dar valores exatos.\n\n**O que dificulta:** lidar com os pesos 2/3 e 1/3; C atrai quem compensa real por real. Os valores de A, B, C e D foram reproduzidos em Python a partir desses erros.\n\n" + FONTE + "\n\n" + inep(141),
        "Peça que os alunos calculem o custo de uma receita da cantina da escola e simulem o efeito do aumento de um ingrediente.",
        "Restaurantes e lanchonetes refazem a \"ficha técnica\" de custos sempre que um insumo sobe, para decidir entre reajustar o preço ou trocar fornecedores.",
        recp(*chaves(141), "obj17"),
        fontes(141, DESC_IDX)),
    "142": mc(
        "Um objeto **cúbico de 80 cm** de aresta precisa ir numa caixa. Opções (cm): 1) 86 × 86 × 86; 2) 75 × 82 × 90; 3) 85 × 82 × 90; 4) 82 × 95 × 82; 5) 80 × 95 × 85.\n\nA pergunta: em qual caixa o objeto **cabe** deixando o **menor espaço livre**?",
        "1. **Cabe?** Todas as dimensões precisam ser ≥ 80 cm. A caixa **2** tem 75 cm: **não cabe**. As outras cabem (a 5 fica justa em 80 cm).\n2. **Espaço livre** = volume da caixa − 80³ (512 000 cm³). Volumes: caixa 1 = 636 056; caixa 3 = 627 300; caixa 4 = 638 780; caixa 5 = 646 000.\n3. Menor volume entre as que servem: **caixa 3** (sobra 115 300 cm³). Resposta **C**.",
        {"A": "A caixa 1 (86 cm de aresta) tem volume 636 056 cm³: sobra mais espaço que na caixa 3.",
         "B": "A caixa 2 tem o **menor volume** de todas, mas uma dimensão de 75 cm: o cubo de 80 cm **não cabe**.",
         "D": "A caixa 4 tem 638 780 cm³: sobra mais espaço que na 3.",
         "E": "A caixa 5 tem uma medida exatamente igual a 80 cm, mas o maior volume (646 000 cm³): é a que deixa **mais** espaço livre."},
        "Primeiro elimine as caixas em que o cubo não cabe (alguma medida menor que 80). Depois compare os volumes das restantes.",
        recs_pub(142),
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume de paralelepípedo"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Cubo dentro de caixa")],
        "**Objetivo:** combinar uma condição (caber) com uma otimização (menor volume).\n\n**O que facilita:** as contas de volume são diretas.\n\n**O que dificulta:** a caixa 2 tem o menor volume e atrai quem esquece a condição de caber. Volumes conferidos em Python.\n\n" + FONTE + "\n\n" + inep(142),
        "Dê caixas reais e um objeto; peça que os alunos meçam, calculem os volumes e escolham a melhor caixa.",
        "Empresas de comércio eletrônico usam algoritmos para escolher a menor caixa possível para cada pedido e reduzir o custo do frete.",
        recp(*chaves(142), "obj17"),
        fontes(142, DESC_IDX)),
    "143": mc(
        "Um caminhão-cegonha de brinquedo leva **10 carrinhos**, cada um pintado de **uma** de 4 cores (amarelo, branco, laranja, verde). Deve haver **pelo menos um carrinho de cada cor**, e a **posição** dos carrinhos não importa (só quantos de cada cor).\n\nA pergunta: quantos modelos diferentes são possíveis?",
        "1. Garanta um carrinho de cada cor: sobram **6 carrinhos** para distribuir livremente entre as **4 cores**.\n2. Como a posição não importa, conta-se só quantos carrinhos de cada cor: soluções de a + b + c + d = 6 com a, b, c, d ≥ 0.\n3. Pelo método de **bolas e barras**: 6 bolas e 3 barras → C(9, 3) = **84** modelos.\n\nConferência pelo outro caminho: soluções de x₁ + x₂ + x₃ + x₄ = 10 com todos ≥ 1 são C(10 − 1, 4 − 1) = C(9, 3). Resposta **B**.",
        {"A": "C(6, 4) = 15 escolheria 4 dos 6 carrinhos restantes, o que não corresponde a distribuí-los entre cores.",
         "C": "C(10, 4) = 210 escolhe 4 carrinhos entre 10, como se a pergunta fosse quais carrinhos recebem cada cor (e ignora as repetições).",
         "D": "6⁴ = 1 296 trata as 4 cores como escolhendo entre 6 opções cada, sem sentido nesta contagem.",
         "E": "4⁶ = 4 096 pinta os 6 carrinhos restantes **um a um**, como se a posição importasse; o enunciado diz que não importa."},
        "Garanta um de cada cor e distribua os 6 restantes entre as 4 cores. Use **bolas e barras**: 6 bolas, 3 barras.",
        recs_pub(143),
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Combinação com repetição (bolas e barras)")],
        "**Objetivo:** contar distribuições de objetos idênticos com restrição mínima.\n\n**O que facilita:** as alternativas sugerem fórmulas de combinação.\n\n**O que dificulta:** combinação com repetição costuma ser pouco trabalhada; E atrai quem pensa em sequências ordenadas. Valores conferidos em Python.\n\n" + FONTE + "\n\n" + inep(143),
        "Com 10 tampinhas e 3 palitos (as barras), mostre fisicamente como cada arranjo de palitos corresponde a uma distribuição de cores.",
        "Contagens desse tipo aparecem no planejamento de estoques: de quantas formas montar kits com quantidades de produtos de cada tipo.",
        recp(*chaves(143), "obj17"),
        fontes(143, DESC_IDX)),
    "144": mc(
        "Um produto para piscina deve ser usado na dose de **1,5 mL para cada 1 000 L** de água. A piscina é retangular, **3 m × 5 m**, com **1,7 m** de profundidade, e a água fica **50 cm abaixo da borda**.\n\nA pergunta: quantos mL do produto usar?",
        "1. Altura da água: 1,7 − 0,5 = **1,2 m**.\n2. Volume de água: 3 × 5 × 1,2 = **18 m³** = **18 000 L** (1 m³ = 1 000 L).\n3. Produto: 18 × 1,5 = **27 mL**.\n\nConferência por regra de três: 1,5 mL — 1 000 L; x — 18 000 L → x = 27 mL. Resposta **B**.",
        {"A": "11,25 mL = 3 × 5 × 0,5 × 1,5: calcula o volume dos **50 cm vazios**, não o da água.",
         "C": "28,80 mL não corresponde a nenhum erro que identificamos com esses dados.",
         "D": "32,25 mL também não corresponde a um erro identificado; o volume total da piscina cheia daria 38,25 mL.",
         "E": "49,50 mL = 3 × 5 × (1,7 + 0,5) × 1,5: **soma** os 50 cm à profundidade em vez de subtrair."},
        "A água não enche a piscina: desconte os 50 cm da profundidade. Depois converta m³ em litros (× 1 000).",
        recs_pub(144),
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume de paralelepípedo"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Dosagem proporcional ao volume"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão m³ → L")],
        "**Objetivo:** calcular volume e aplicar uma dosagem proporcional.\n\n**O que facilita:** contas pequenas.\n\n**O que dificulta:** usar a altura da água (1,2 m) e converter m³ em L. Valores de A, E e da piscina cheia conferidos em Python; para C e D não identificamos a origem.\n\n" + FONTE + "\n\n" + inep(144),
        "Calcule com a turma o volume da caixa-d'água da escola e a dose de cloro recomendada no rótulo.",
        "Dosar cloro corretamente em piscinas evita tanto a proliferação de microrganismos quanto irritação na pele e nos olhos.",
        recp(*chaves(144), "obj17"),
        fontes(144, DESC_IDX)),
    "145": mc(
        "Uma pesquisa eleitoral deve ter **margem de erro de no máximo 0,02**. O erro é dado por **|e| < 1,96 · σ/√N**. As cinco pesquisas disponíveis têm (σ; √N): P1 (0,5; 42), P2 (0,4; 28), P3 (0,3; 24), P4 (0,2; 21), P5 (0,1; 8).\n\nA pergunta: qual pesquisa tem erro menor que o pedido?",
        "Calcule 1,96 · σ/√N para cada uma:\n- P1: 1,96 × 0,5/42 ≈ **0,0233**\n- P2: 1,96 × 0,4/28 = **0,028**\n- P3: 1,96 × 0,3/24 ≈ **0,0245**\n- **P4**: 1,96 × 0,2/21 ≈ **0,0187**\n- P5: 1,96 × 0,1/8 ≈ **0,0245**\n\nSó a **P4** fica abaixo de 0,02. Resposta **D**.\n\nConferência sem o 1,96: a condição equivale a σ/√N < 0,02/1,96 ≈ 0,0102; só P4 (0,2/21 ≈ 0,0095) atende.",
        {"A": "P1 tem o **maior N** (1 764 pessoas), mas também o maior σ: erro ≈ 0,0233, acima de 0,02.",
         "B": "P2 tem erro de 0,028, o maior de todos.",
         "C": "P3 tem erro ≈ 0,0245.",
         "E": "P5 tem o **menor σ**, mas só 64 entrevistados: erro ≈ 0,0245."},
        "Calcule σ/√N (a tabela já dá √N) e multiplique por 1,96. Compare com 0,02.",
        recs_pub(145),
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "desvios e variância", "Margem de erro de pesquisa"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de quocientes decimais")],
        "**Objetivo:** aplicar uma fórmula dada a uma tabela e comparar resultados.\n\n**O que facilita:** a tabela já traz √N.\n\n**O que dificulta:** A (maior amostra) e E (menor σ) atraem quem olha um só critério. Erros conferidos em Python.\n\n" + FONTE + "\n\n" + inep(145),
        "Mostre como a margem de erro diminui quando N quadruplica (o erro cai pela metade) e discuta o custo de pesquisas maiores.",
        "Pesquisas eleitorais registradas no TSE informam a margem de erro e o nível de confiança (em geral 95%, que corresponde ao fator 1,96).",
        recp(*chaves(145), "obj17"),
        fontes(145, DESC_IDX)),
    "146": mc(
        "Num teleférico, dois bondinhos saem de estações opostas (A no nível do mar, B no topo). A travessia dura **1,5 min (90 s)** e os dois têm a **mesma velocidade**. **40 s** depois de A partir, ele cruza com B.\n\nA pergunta: quantos segundos depois de B o bondinho A partiu?",
        "1. Em 40 s, A percorreu 40/90 do cabo; o resto, 50/90, foi percorrido por B.\n2. Com a mesma velocidade, B precisou de **50 s** para percorrer sua parte.\n3. B já viajava havia 50 s quando A tinha 40 s: A partiu **10 s** depois. Resposta **B**.\n\nConferência com distâncias: com o cabo de 90 unidades e velocidade 1 unidade/s, A está na posição 40; B, que começou em 90, está em 90 − 50 = 40. Os dois se encontram.",
        {"A": "5 s não satisfaz o encontro: com essa diferença, B teria viajado 45 s e estaria na posição 45, não 40.",
         "C": "15 s também não: B teria 55 s de viagem e estaria na posição 35.",
         "D": "20 s: B estaria na posição 30.",
         "E": "25 s: B estaria na posição 25."},
        "No encontro, as distâncias percorridas por A e por B somam o percurso todo (90 s de viagem).",
        recs_pub(146),
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Problema de encontro com velocidades iguais"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Conversão de minutos em segundos")],
        "**Objetivo:** modelar um encontro de móveis com velocidades iguais.\n\n**O que facilita:** como as velocidades são iguais, basta trabalhar com tempos.\n\n**O que dificulta:** converter 1,5 min em 90 s e entender que os tempos somam 90 s no encontro. Posições de B em cada alternativa conferidas.\n\n" + FONTE + "\n\n" + inep(146),
        "Represente o cabo numa linha numerada de 0 a 90 e peça que dois alunos andem um passo por segundo, saindo em momentos diferentes.",
        "O bondinho do Pão de Açúcar, no Rio de Janeiro, funciona com cabinas que se cruzam no meio do percurso.",
        recp(*chaves(146), "obj17"),
        fontes(146, DESC_IDX)),
    "147": mc(
        "O gráfico mostra a **profundidade** de um rio das 13 h às 17 h. A profundidade às 13 h (**h**) não foi anotada; acima de h, **cada linha da grade vale 1 m**. Lendo o gráfico: 13 h → h; 14 h → h + 2; **15 h → h + 6**; **16 h → h + 4**; 17 h → h + 1. Sabe-se que entre 15 h e 16 h a profundidade **diminuiu 10%**.\n\nA pergunta: qual a profundidade às 16 h?",
        "1. Das 15 h às 16 h a profundidade cai **2 m** (de h + 6 para h + 4).\n2. Esses 2 m são **10%** da profundidade às 15 h: h + 6 = 2 ÷ 0,10 = **20 m** → h = 14 m.\n3. Às 16 h: h + 4 = **18 m**.\n\nConferência: 20 m − 10% de 20 m = 20 − 2 = 18 m. Resposta **A**.",
        {"B": "20 m é a profundidade às **15 h**, antes da queda de 10%.",
         "C": "24 m não corresponde a uma leitura que identificamos.",
         "D": "36 m seria a profundidade às 16 h se a queda das 15 h às 16 h fosse lida como **4 m** (aí 15 h = 40 m e 16 h = 36 m).",
         "E": "40 m seria a profundidade às 15 h com a mesma leitura errada (queda de 4 m)."},
        "Conte as linhas entre os pontos das 15 h e das 16 h: essa diferença em metros é **10%** da profundidade às 15 h.",
        recs_pub(147),
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Variação percentual"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de linhas sem escala completa")],
        "**Objetivo:** combinar a leitura de um gráfico com uma porcentagem para descobrir um valor desconhecido.\n\n**O que facilita:** a queda de 2 m é fácil de contar na grade.\n\n**O que dificulta:** o eixo vertical não começa no zero e não tem números; B atrai quem para no valor das 15 h. D e E correspondem a ler a queda como 4 m (conferido); para C não identificamos a origem.\n\n" + FONTE + "\n\n" + inep(147),
        "Discuta gráficos com eixo interrompido: peça que os alunos refaçam o gráfico com o eixo começando em zero e comparem a impressão visual.",
        "A Defesa Civil e o Serviço Geológico do Brasil monitoram o nível dos rios em tempo real para emitir alertas de enchente.",
        recp(*chaves(147), "obj17"),
        fontes(147, DESC_IDX)),
    "148": mc(
        "Cabanas na ilha de Gotland (Suécia) têm a forma mostrada na foto (Figura 1); a Figura 2 representa as **arestas** da estrutura: um sólido apoiado numa face **retangular**, com duas faces **triangulares** paralelas nas pontas e faces laterais retangulares.\n\nA pergunta: que sólido é esse?",
        "As duas faces das pontas são **triângulos iguais e paralelos** (as \"bases\"), ligados por faces **retangulares** (a base no chão e as duas paredes inclinadas). Um sólido com duas bases poligonais iguais e paralelas e faces laterais retangulares é um **prisma**; com bases triangulares, **prisma triangular**. As arestas laterais são perpendiculares às bases (os cantos marcados com ângulo reto): prisma **reto**.\n\nConferência pela contagem: 6 vértices, 9 arestas e 5 faces (2 triângulos + 3 retângulos), como num prisma triangular. Resposta **E**.",
        {"A": "Um tetraedro tem 4 faces triangulares e 4 vértices; a cabana tem 5 faces e 6 vértices.",
         "B": "Uma pirâmide de base retangular termina num **único vértice**; a cabana termina numa **aresta** (a cumeeira).",
         "C": "Um tronco de pirâmide tem duas bases de mesmo tipo e tamanhos diferentes, e faces laterais trapezoidais; a cumeeira da cabana é uma aresta, não uma face.",
         "D": "Um prisma quadrangular tem bases de 4 lados (como uma caixa); as bases da cabana são triângulos."},
        "Procure as duas faces **iguais e paralelas** (as bases): que polígono são? O resto das faces é retangular?",
        recs_pub(148),
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Prisma triangular reto")],
        "**Objetivo:** identificar um sólido a partir de uma representação de suas arestas.\n\n**O que facilita:** a foto ajuda a visualizar o sólido.\n\n**O que dificulta:** a foto em perspectiva lembra uma pirâmide ou um tronco (B e C).\n\n" + FONTE + "\n\n" + inep(148),
        "Construa com palitos e massinha os cinco sólidos das alternativas e compare com a Figura 2.",
        "Cabanas em forma de \"A\" (A-frame) são populares em regiões frias: o telhado inclinado deixa a neve escorrer.",
        recp(*chaves(148), "obj17"),
        fontes(148, DESC_IDX)),
    "149": mc(
        "No **Campo Minado** (tabuleiro 16 × 16, **40 minas** ao acaso), quatro quadrados já foram abertos, com os números **2**, **1**, **3** e **4** (quantas das 8 casas vizinhas têm mina). P é vizinho do 2, Q do 1, T do 3, S do 4; **R não é vizinho** de nenhum quadrado aberto.\n\nA pergunta: qual quadrado tem a **menor probabilidade** de ter mina?",
        "Vizinhos dos números (cada um tem 8 vizinhos):\n- P: 2 minas em 8 → **2/8 = 0,25**\n- Q: 1 mina em 8 → **1/8 = 0,125**\n- T: 3/8 = 0,375\n- S: 4/8 = 0,5\n- R: está entre as casas \"livres\". Sobram 40 − (2 + 1 + 3 + 4) = **30 minas** para 256 − 4 abertos − 32 vizinhos = **220 casas** → 30/220 ≈ **0,136**.\n\nO menor valor é o de **Q** (0,125). Resposta **B**.",
        {"A": "P tem probabilidade 2/8 = 0,25.",
         "C": "R tem probabilidade ≈ 30/220 ≈ 0,136, pouco **maior** que a de Q (0,125). Quem calcula 40/256 ≈ 0,156 também chega a um valor maior que 0,125.",
         "D": "S tem 4/8 = 0,5: a mais arriscada.",
         "E": "T tem 3/8 = 0,375."},
        "Para os vizinhos de um número: probabilidade = número ÷ 8. Para R, divida as minas que sobram pelas casas que não são vizinhas de nenhum número.",
        recs_pub(149),
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade com informação parcial (Campo Minado)")],
        "**Objetivo:** comparar probabilidades em situações com informações diferentes.\n\n**O que facilita:** os vizinhos dos números dão frações simples.\n\n**O que dificulta:** calcular a probabilidade de R (casas sem informação) e perceber que ela é próxima, mas maior, que a de Q. Valores conferidos em Python (supondo minas distribuídas de modo uniforme nas casas sem informação, a aproximação usada nas resoluções).\n\n" + FONTE + "\n\n" + inep(149),
        "Jogue Campo Minado projetado na sala e peça que os alunos calculem a probabilidade antes de cada jogada.",
        "Jogos de lógica e probabilidade como o Campo Minado são usados em pesquisas sobre tomada de decisão sob incerteza.",
        recp(*chaves(149), "obj17"),
        fontes(149, DESC_IDX)),
    "150": mc(
        "Uma tela quadrada estava presa pelos cantos **A** (superior esquerdo) e **B** (inferior direito). O ponto A se soltou e a tela **girou em torno de B**, rente à parede, ficando como um losango pendurado em B, com o lado formando **45°** com a horizontal (a diagonal que sai de B aponta para baixo).\n\nA pergunta: que giro (o menor possível, abaixo de 360°) devolve a tela à posição original?",
        "Acompanhe a **diagonal que sai de B**:\n- Na posição original, ela ia de B até A: para **cima e para a esquerda** (direção de 135°, medida a partir da horizontal para a direita, no sentido anti-horário).\n- Agora ela aponta **para baixo** (direção de 270°).\n\nA tela girou de 135° para 270°: **135° no sentido anti-horário**. Para voltar, gira-se **135° no sentido horário** (o outro caminho seria 225° anti-horário, maior). Resposta **B**.\n\nConferência por outro caminho: os lados da tela, que eram horizontais e verticais, agora estão a 45°, então a tela girou 45°, 135°, 225° ou 315° (anti-horário). Girando a tela original em torno de B: 45° deixaria B como vértice da direita; **135°**, como vértice **de cima** (a situação da figura); 225°, da esquerda; 315°, de baixo. Logo o giro foi de 135° anti-horário, e a volta é 135° horário.",
        {"A": "90° horário não basta: a diagonal de B iria de 270° para 180° (horizontal, para a esquerda), e a tela ficaria com A ao lado de B, não acima.",
         "C": "180° deixaria a tela de cabeça para baixo em relação à original (a diagonal apontaria de 270° para 90°, para cima, mas os lados ficariam a 45°).",
         "D": "270° anti-horário equivale a 90° horário: mesmo problema da A.",
         "E": "315° horário equivale a 45° anti-horário: afasta ainda mais a tela da posição original."},
        "Escolha uma linha da tela que passa por B (a diagonal BA) e compare sua direção antes e depois. O giro de volta é o mesmo ângulo no sentido contrário.",
        recs_pub(150),
        [cl(MAT, "Conhecimentos geométricos", "ângulos", "Rotação de figura em torno de um ponto"),
         cl(MAT, "Conhecimentos geométricos", "simetrias de figuras planas ou espaciais", "Rotação e sentido horário/anti-horário")],
        "**Objetivo:** identificar o ângulo e o sentido de uma rotação.\n\n**O que facilita:** o ângulo de 45° indicado na figura.\n\n**O que dificulta:** visualizar o giro em torno de B e escolher o sentido; quem usa só o 45° da figura tende a errar o ângulo total.\n\n" + FONTE + "\n\n" + inep(150),
        "Prenda um quadrado de papel com um alfinete num canto e peça que os alunos girem e meçam os ângulos com transferidor.",
        "Softwares de edição de imagem pedem o ângulo e o sentido da rotação, exatamente como na questão.",
        recp(*chaves(150), "obj17"),
        fontes(150, DESC_IDX)),
}

salvar(PROVA, F)

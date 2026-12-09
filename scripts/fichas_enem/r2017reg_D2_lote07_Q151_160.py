#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 151 a 160.

Resoluções publicadas de cada questão vistas em buscas (WebSearch, dez. 2026); a resposta foi refeita antes de gravar.
"""
from base import cl, mc, recp, salvar
from r2017reg_D2_comum import MAT, PROVA, DESC_IDX, fontes, inep, FONTE, recs_pub, chaves, desc, ass

# Resoluções publicadas vistas nas buscas (WebSearch, dez. 2026; endereços copiados dos resultados)
desc(151, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/avaliacao-de-rendimento-de-alunos-de-um-curso-universitario-baseia-se-na-media-ponderada-das-notas/")
desc(152, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/agua-para-o-abastecimento-de-um-predio-e-armazenada-em-um-sistema-formado-por-dois-reservatorios/")
ass(152, "https://plataformaassaad.com.br/questao-152-caderno-azul-do-enem-2017-dia-2/")
desc(153, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/manchete-demonstra-que-o-transporte-de-grandes-cargas-representa-cada-vez-mais-preocupacao/")
ass(153, "https://plataformaassaad.com.br/questao-153-caderno-azul-do-enem-2017-dia-2/")
desc(154, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/um-menino-acaba-de-se-mudar-para-um-novo-bairro-e-deseja-ir-padaria-pediu-ajuda-um-amigo-que/")
ass(154, "https://plataformaassaad.com.br/questao-154-caderno-azul-do-enem-2017-dia-2/")
desc(155, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/tres-alunos-x-y-e-z-estao-matriculados-em-um-curso-de-ingles-para-avaliar-esses-alunos/")
ass(155, "https://plataformaassaad.com.br/questao-155-caderno-azul-do-enem-2017-dia-2/")
desc(156, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/uma-desenhista-projetista-devera-desenhar-uma-tampa-de-panela-em-forma-circular-para-realizar-esse-2/")
desc(157, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/uma-pessoa-ganhou-uma-pulseira-formada-por-perolas-esfericas-na-qual-faltava-uma-das-perolas-2/")
ass(157, "https://plataformaassaad.com.br/questao-157-caderno-azul-do-enem-2017-dia-2/")
desc(158, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/em-uma-de-suas-viagens-um-turista-comprou-uma-lembranca-de-um-dos-monumentos-que-visitou-na-base/")
desc(159, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/uma-bicicleta-tipo-mountain-bike-tem-uma-coroa-com-3-engrenagens-e-uma-catraca-com-6-engrenagens-2/")
desc(160, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/o-comite-organizador-da-copa-mundo-2014-criou-logomarca-da-copa-composta-de-uma-figura-plana-e-2/")



F = {
    "151": mc(
        "A avaliação de um aluno é a **média ponderada** das notas pelos **créditos**: \"Bom\" se 7 ≤ M ≤ 9 e \"Excelente\" se 9 < M ≤ 10. Notas já obtidas: II = 8,00 (4 créditos), III = 6,00 (8), IV = 5,00 (8), V = 7,50 (10). Falta a disciplina **I** (12 créditos).\n\nA pergunta: qual a nota mínima em I para a avaliação ser pelo menos \"Bom\" (M ≥ 7)?",
        "1. Total de créditos: 12 + 4 + 8 + 8 + 10 = **42**.\n2. Pontos já garantidos: 8·4 + 6·8 + 5·8 + 7,5·10 = 32 + 48 + 40 + 75 = **195**.\n3. Condição: (12x + 195)/42 ≥ 7 → 12x + 195 ≥ 294 → 12x ≥ 99 → **x ≥ 8,25**.\n\nConferência: com x = 8,25, M = (99 + 195)/42 = 294/42 = **7,00** exatamente. Resposta **D**.",
        {"A": "7,00 é o limite inferior do conceito \"Bom\" para a **média**, não a nota necessária em I; as outras notas puxam a média para baixo.",
         "B": "Com 7,38 em I, a média seria (88,56 + 195)/42 ≈ 6,75: abaixo de 7. Não identificamos a conta que leva a esse valor.",
         "C": "Com 7,50 em I, a média seria (90 + 195)/42 ≈ 6,79: ainda abaixo de 7.",
         "E": "9,00 é o limite do conceito \"Excelente\"; daria média ≈ 7,21, mais que o necessário (não é o mínimo)."},
        "Some nota × crédito do que já existe, monte (12x + soma)/42 ≥ 7 e isole x.",
        recs_pub(151),
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média ponderada com nota desconhecida"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação do 1º grau")],
        "**Objetivo:** usar média ponderada para achar um valor mínimo.\n\n**O que facilita:** as contas são pequenas.\n\n**O que dificulta:** lembrar que o peso de I (12 créditos) é o maior e montar a inequação. Médias resultantes de cada alternativa conferidas em Python; para B e C não identificamos a origem.\n\n" + FONTE + "\n\n" + inep(151),
        "Peça que os alunos calculem a nota mínima que precisam no próximo bimestre com os pesos usados pela escola.",
        "O SiSU usa média ponderada das notas do ENEM, com pesos definidos por curso; saber calcular ajuda a escolher a opção.",
        recp(*chaves(151), "obj17"),
        fontes(151, DESC_IDX)),
    "152": mc(
        "Dois **reservatórios iguais** (blocos retangulares) estão ligados por um cano a certa altura. A água entra no Reservatório 1 com **vazão constante**; quando chega ao nível do cano de ligação, passa a encher o Reservatório 2. No início os dois estão vazios.\n\nA pergunta: qual gráfico mostra a altura h da água no **Reservatório 1** em função do volume V de água no sistema?",
        "Três fases:\n1. **Só o R1 enche** até o nível do cano: h cresce **proporcionalmente** a V (bloco retangular: área da base constante) → segmento de reta subindo.\n2. **R2 enche** até o nível do cano: toda a água que entra passa para R2; h no R1 fica **parado** → trecho horizontal.\n3. **Os dois sobem juntos**: cada litro se divide entre duas bases iguais, então h sobe com **metade da inclinação** da fase 1.\n\nO gráfico **D** tem: subida, patamar e subida menos inclinada. Resposta **D**.\n\nConferência pelas durações: o patamar (fase 2) gasta o mesmo volume que a fase 1, porque o R2 enche até a mesma altura.",
        {"A": "Uma reta única ignora o período em que a água vai para o R2 e o nível do R1 fica parado.",
         "B": "Usa curvas; em reservatórios de base retangular a altura cresce **linearmente** com o volume.",
         "C": "Depois do patamar, a inclinação volta a ser a mesma do início; mas com dois reservatórios enchendo juntos ela deveria cair pela metade.",
         "E": "A curva que se achata lembra um reservatório que se alarga para cima; não descreve as três fases do sistema."},
        "Separe em fases: só R1 enche; só R2 enche (R1 parado); os dois enchem juntos (sobe mais devagar).",
        recs_pub(152),
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Função definida por partes (altura × volume)"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume de bloco retangular: V = área da base × h")],
        "**Objetivo:** modelar um processo em etapas por uma função definida por partes.\n\n**O que facilita:** o enunciado descreve a ordem do enchimento.\n\n**O que dificulta:** perceber a mudança de inclinação na fase 3 (que separa C de D).\n\n" + FONTE + "\n\n" + inep(152),
        "Monte o sistema com duas garrafas PET cortadas ligadas por um canudo e registre a altura em R1 a cada copo de água adicionado.",
        "Caixas-d'água ligadas em série são comuns em prédios e escolas; o nível de cada uma segue o mesmo raciocínio.",
        recp(*chaves(152), "obj17"),
        fontes(152, DESC_IDX)),
    "153": mc(
        "Um caminhão leva **três canos** empilhados (dois embaixo, um em cima, encostados), cada um com **raio externo 0,60 m**, sobre uma carroceria a **1,30 m** do solo. A altura total deve ficar pelo menos **0,50 m abaixo** do vão do viaduto. Use √3 ≈ 1,7.\n\nA pergunta: qual a altura mínima do viaduto?",
        "1. Os centros dos três canos formam um **triângulo equilátero** de lado 2 × 0,60 = **1,20 m**. Sua altura: 1,20 × √3/2 = 0,60 × 1,7 = **1,02 m**.\n2. Altura do topo da carga: carroceria (1,30) + raio do cano de baixo (0,60) + altura do triângulo (1,02) + raio do cano de cima (0,60) = **3,52 m**.\n3. Com a margem: 3,52 + 0,50 = **4,02 m**.\n\nConferência: a carga tem 0,60 + 1,02 + 0,60 = 2,22 m de altura, menos que 2,40 m (dois diâmetros), porque o cano de cima se encaixa entre os de baixo. Resposta **D**.",
        {"A": "2,82 m = 1,30 + 1,02 + 0,50: soma só a altura do triângulo dos centros, esquecendo os dois raios.",
         "B": "3,52 m é a altura do caminhão com a carga, **sem** a margem de 0,50 m.",
         "C": "3,70 m = 1,30 + 2 × 1,20: empilha os canos como se o de cima ficasse **diretamente sobre** um de baixo, e ainda esquece a margem.",
         "E": "4,20 m = 1,30 + 2 × 1,20 + 0,50: inclui a margem, mas também empilha os canos sem considerar o encaixe."},
        "Ligue os centros dos três canos: forma-se um triângulo **equilátero** de lado igual a 2 raios. A altura dele é lado × √3/2.",
        recs_pub(153),
        [cl(MAT, "Conhecimentos geométricos", "relações métricas nos triângulos", "Altura do triângulo equilátero"),
         cl(MAT, "Conhecimentos geométricos", "circunferências", "Circunferências tangentes")],
        "**Objetivo:** usar a altura do triângulo equilátero num problema com circunferências tangentes.\n\n**O que facilita:** o desenho da vista traseira.\n\n**O que dificulta:** ver o triângulo dos centros e lembrar de somar os raios e a margem. Todos os distratores foram reproduzidos em Python.\n\n" + FONTE + "\n\n" + inep(153),
        "Empilhe três latas iguais e meça a altura da pilha; compare com 2 diâmetros e com a fórmula r + r√3 + r.",
        "Viadutos têm placas de altura máxima; caminhões entalados são frequentes em cidades, e o cálculo da altura da carga é obrigação do transportador.",
        recp(*chaves(153), "obj17"),
        fontes(153, DESC_IDX)),
    "154": mc(
        "Um mapa mostra quadras, ruas e cinco pontos numerados. O menino está em **X**, na Rua C, entre as quadras 7 e 11. Instruções: **andar para oeste**, **virar à direita** na primeira rua, seguir em frente e **virar à esquerda** na próxima rua; a padaria estará logo a seguir.\n\nA pergunta: qual ponto é a padaria?",
        "1. De X, andando para **oeste** (esquerda do mapa) pela Rua C, a primeira rua transversal é a **Rua 3**.\n2. Quem anda para oeste e vira à **direita** passa a ir para o **norte** (subindo no mapa) pela Rua 3.\n3. A próxima rua é a **Rua B**. Quem anda para o norte e vira à **esquerda** passa a ir para o **oeste**.\n4. Logo em seguida, na Rua B entre as quadras 2 e 6, está o ponto **1**.\n\nConferência: refazendo de trás para frente a partir do ponto 1 (leste pela Rua B, direita = sul pela Rua 3, esquerda = leste pela Rua C) chega-se a X. Resposta **A**.",
        {"B": "O ponto 2 seria alcançado virando à **direita** (para leste) na Rua B, em vez de à esquerda.",
         "C": "O ponto 3 seria alcançado saindo para **leste**, virando à esquerda (norte) na Rua 4 e à direita (leste) na Rua B: inverte o sentido inicial e as duas viradas.",
         "D": "O ponto 4 seria alcançado virando à **esquerda** (para o sul) na Rua 3 e depois à esquerda (leste) na Rua D.",
         "E": "O ponto 5 seria alcançado saindo para **leste** em vez de oeste (direita = sul na Rua 4, esquerda = leste na Rua D)."},
        "Use a rosa dos ventos: oeste é para a esquerda do mapa. Ao virar, pense \"para que lado fica a minha direita se estou indo nessa direção?\".",
        recs_pub(154),
        [cl(MAT, "Conhecimentos geométricos", "posições de retas", "Localização e orientação em mapas"),
         cl(MAT, "Conhecimentos geométricos", "ângulos", "Direita e esquerda relativas ao sentido de deslocamento")],
        "**Objetivo:** seguir instruções de deslocamento num mapa com pontos cardeais.\n\n**O que facilita:** o mapa é uma malha regular.\n\n**O que dificulta:** \"direita\" e \"esquerda\" dependem do sentido em que se anda. As trajetórias que levam a cada distrator foram traçadas no mapa da prova.\n\n" + FONTE + "\n\n" + inep(154),
        "Desenhe a planta do bairro da escola e peça instruções de caminho entre dois pontos usando só norte/sul/leste/oeste e direita/esquerda.",
        "Aplicativos de navegação dão instruções do tipo \"vire à direita\" relativas ao sentido do carro, como no problema.",
        recp(*chaves(154), "obj17"),
        fontes(154, DESC_IDX)),
    "155": mc(
        "Três alunos fizeram 5 provas; é aprovado quem tem **média aritmética ≥ 6**. Notas: X = 5, 5, 5, 10, 6; Y = 4, 9, 3, 9, 5; Z = 5, 5, 8, 5, 6.\n\nA pergunta: quem será reprovado?",
        "Médias:\n- X: (5 + 5 + 5 + 10 + 6)/5 = 31/5 = **6,2** → aprovado;\n- Y: (4 + 9 + 3 + 9 + 5)/5 = 30/5 = **6,0** → aprovado (média **igual** a 6 basta);\n- Z: (5 + 5 + 8 + 5 + 6)/5 = 29/5 = **5,8** → **reprovado**.\n\nConferência pelos totais: é preciso somar pelo menos 30 pontos; X tem 31, Y tem 30, Z tem 29. Resposta **B**.",
        {"A": "Y tem média exatamente 6,0; o critério é **maior ou igual** a 6, então Y é aprovado.",
         "C": "X tem média 6,2 (aprovado) e Y tem 6,0 (aprovado); talvez a nota 3 de Y e as três notas 5 de X impressionem, mas o que conta é a média.",
         "D": "X é aprovado (6,2); só Z fica abaixo de 6.",
         "E": "X e Y são aprovados; só Z é reprovado."},
        "Some as cinco notas: para média ≥ 6, a soma precisa ser **pelo menos 30**.",
        recs_pub(155),
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média aritmética e critério de aprovação")],
        "**Objetivo:** calcular médias e aplicar um critério com \"maior ou igual\".\n\n**O que facilita:** contas pequenas.\n\n**O que dificulta:** o caso de Y, com média exatamente 6. Médias conferidas em Python.\n\n" + FONTE + "\n\n" + inep(155),
        "Discuta outras medidas (mediana, moda) para as notas dos três alunos e se elas mudariam o resultado.",
        "Escolas e universidades usam médias com critérios de aprovação e recuperação definidos em regimento.",
        recp(*chaves(155), "obj17"),
        fontes(155, DESC_IDX)),
    "156": mc(
        "Um **compasso** tem hastes de **10 cm**, abertas formando **120°** no ponto A (cabeça). A ponta seca fica em C e o grafite em B; o raio desenhado é a distância **CB**. A tabela classifica o material pelo raio: I (0 < R ≤ 5), II (5 < R ≤ 10), III (10 < R ≤ 15), **IV (15 < R ≤ 21)**, V (21 < R ≤ 40). Use √3 ≈ 1,7.\n\nA pergunta: qual material usar?",
        "No triângulo isósceles ABC (AC = AB = 10 cm, ângulo A = 120°):\n\n**Caminho 1 (altura):** a altura por A divide o triângulo em dois triângulos retângulos com ângulo de 60° em A. Metade de CB = 10 × sen 60° = 10 × √3/2 ≈ 8,5 cm → CB ≈ **17 cm**.\n\n**Caminho 2 (lei dos cossenos):** CB² = 10² + 10² − 2·10·10·cos 120° = 100 + 100 + 100 = 300 → CB = 10√3 ≈ **17 cm**.\n\n15 < 17 ≤ 21: material **IV**. Resposta **D**.",
        {"A": "Raio até 5 cm não corresponde a nenhuma leitura do compasso.",
         "B": "Material II supõe raio de 10 cm: confunde o raio com o comprimento da **haste**.",
         "C": "Material III corresponderia, por exemplo, a 10√2 ≈ 14,1 cm (abertura de 90°), não de 120°.",
         "E": "Raio acima de 21 cm é impossível: mesmo com as hastes totalmente abertas (180°), a distância máxima seria 20 cm."},
        "O raio é a distância entre as **pontas** do compasso (C e B), não o tamanho da haste. Use a lei dos cossenos ou a altura do triângulo isósceles.",
        recs_pub(156),
        [cl(MAT, "Conhecimentos geométricos", "relações métricas nos triângulos", "Lei dos cossenos / triângulo isósceles de 120°"),
         cl(MAT, "Conhecimentos geométricos", "trigonometria do ângulo agudo", "Seno de 60°")],
        "**Objetivo:** calcular o lado oposto a um ângulo de 120° num triângulo isósceles.\n\n**O que facilita:** o plano cartesiano não é necessário; os dados do compasso bastam.\n\n**O que dificulta:** perceber que o raio é a distância entre as pontas e lidar com o ângulo obtuso. Cálculo feito pelos dois caminhos (≈ 17 cm com √3 ≈ 1,7).\n\n" + FONTE + "\n\n" + inep(156),
        "Abra um compasso em ângulos diferentes, meça a distância entre as pontas e compare com a fórmula 2·L·sen(ângulo/2).",
        "Compassos e transferidores digitais em programas de desenho técnico (CAD) fazem essa mesma conta automaticamente.",
        recp(*chaves(156), "obj17"),
        fontes(156, DESC_IDX)),
    "157": mc(
        "Falta uma pérola numa pulseira; as originais têm **4 mm** de diâmetro. O joalheiro tem pérolas de **4,025**, **4,100**, **3,970**, **4,080** e **3,099 mm** e escolhe a de diâmetro **mais próximo** de 4 mm.\n\nA pergunta: qual ele escolheu?",
        "Calcule a **distância** de cada valor até 4,000:\n- 4,025 → **0,025**\n- 4,100 → 0,100\n- 3,970 → 0,030\n- 4,080 → 0,080\n- 3,099 → 0,901\n\nA menor diferença é **0,025 mm**: pérola de **4,025 mm**. Resposta **C**.\n\nConferência na reta numérica: 3,970 está 30 milésimos abaixo de 4; 4,025 está 25 milésimos acima, mais perto.",
        {"A": "3,099 mm está quase 1 mm abaixo (0,901 mm de diferença); talvez atraia quem lê 3,099 como \"3,99\".",
         "B": "3,970 mm está 0,030 mm abaixo: perto, mas um pouco mais distante que 4,025 (0,025 mm acima).",
         "D": "4,080 mm está 0,080 mm acima.",
         "E": "4,100 mm está 0,100 mm acima."},
        "Escreva todos com três casas decimais (4,000) e calcule a diferença de cada um para 4,000.",
        recs_pub(157),
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de números decimais")],
        "**Objetivo:** comparar decimais com várias casas.\n\n**O que facilita:** basta subtrair.\n\n**O que dificulta:** comparar diferenças acima e abaixo de 4 (0,025 × 0,030) e não se confundir com 3,099. Diferenças conferidas em Python.\n\n" + FONTE + "\n\n" + inep(157),
        "Meça com paquímetro objetos pequenos (moedas, contas) e peça para ordenar as medidas pela diferença em relação a um valor de referência.",
        "Na indústria, peças são aceitas ou rejeitadas comparando a medida com a especificação e uma tolerância, como na escolha da pérola.",
        recp(*chaves(157), "obj17"),
        fontes(157, DESC_IDX)),
    "158": mc(
        "Uma miniatura de monumento está na **escala 1 : 400** e tem **25 cm³** de volume.\n\nA pergunta: qual o volume do monumento real, em m³?",
        "Na escala 1 : 400, cada **comprimento** real é 400 vezes maior. O **volume** envolve três dimensões, então fica 400³ = **64 000 000** vezes maior.\n\n1. Volume real: 25 × 64 000 000 = 1 600 000 000 cm³.\n2. Em m³ (1 m³ = 1 000 000 cm³): 1 600 000 000 ÷ 1 000 000 = **1 600 m³**.\n\nConferência por comprimentos: 1 cm na miniatura = 400 cm = 4 m no real; 1 cm³ na miniatura = 4 × 4 × 4 = 64 m³; 25 × 64 = **1 600 m³**. Resposta **C**.",
        {"A": "100 m³ = 25 × 4: usa a correspondência \"1 cm da miniatura = 4 m reais\", que vale para **comprimentos**, direto no volume, sem elevar 4 ao cubo.",
         "B": "400 é só o **fator de escala** linear, não um volume.",
         "D": "6 250 m³ não corresponde a um erro identificado (o fator ao quadrado daria 4 m³).",
         "E": "10 000 = 25 × 400: multiplica o volume pelo fator **linear** e não converte as unidades."},
        "Escala de volume = (escala de comprimento)³. Ou: 1 cm da miniatura = 4 m reais, então 1 cm³ = 4³ m³.",
        recs_pub(158),
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala e volume (fator ao cubo)"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Razão entre volumes de figuras semelhantes")],
        "**Objetivo:** aplicar a razão de semelhança ao volume e converter unidades.\n\n**O que facilita:** o caminho \"1 cm = 4 m\" deixa a conta simples.\n\n**O que dificulta:** lembrar de elevar ao cubo e converter cm³ em m³. Conta refeita pelos dois caminhos em Python; A (25 × 4) e E (25 × 400) reproduzidos a partir dos erros descritos; para D não identificamos a origem.\n\n" + FONTE + "\n\n" + inep(158),
        "Compare dois cubos de papel com arestas 1 e 2 cm: quantos cubos pequenos cabem no grande? Generalize para a escala 1 : 400.",
        "Maquetes de arquitetura e miniaturas de monumentos são feitas em escala; o volume de concreto da obra real se calcula com o fator ao cubo.",
        recp(*chaves(158), "obj17"),
        fontes(158, DESC_IDX)),
    "159": mc(
        "Uma mountain bike tem 3 **coroas** (46, 36 e 26 dentes) e 6 **catracas** (24, 22, 20, 18, 16 e 14 dentes). O número de voltas da roda por pedalada é **dentes da coroa ÷ dentes da catraca**. Combinações: I = 1ª × 1ª; II = 1ª × 6ª; III = 2ª × 4ª; IV = 3ª × 1ª; V = 3ª × 6ª.\n\nA pergunta: qual combinação faz o percurso **mais devagar** (menos voltas por pedalada)?",
        "Calcule coroa ÷ catraca:\n- I: 46/24 ≈ 1,92\n- II: 46/14 ≈ 3,29\n- III: 36/18 = 2,00\n- **IV: 26/24 ≈ 1,08**\n- V: 26/14 ≈ 1,86\n\nO menor valor é o de **IV** (menor coroa com a maior catraca). Resposta **D**.\n\nConferência por raciocínio: para a razão ser mínima, o numerador (coroa) deve ser o menor (26) e o denominador (catraca) o maior (24): exatamente a combinação IV.",
        {"A": "I usa a **maior** coroa (46): 1,92 volta por pedalada.",
         "B": "II é a combinação **mais rápida** (maior coroa com menor catraca): 3,29 voltas por pedalada.",
         "C": "III dá 2 voltas por pedalada.",
         "E": "V usa a menor coroa, mas também a **menor** catraca: 1,86 volta por pedalada."},
        "Para andar devagar, a razão coroa/catraca deve ser a **menor** possível: menor coroa e maior catraca.",
        recs_pub(159),
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Relação de transmissão em engrenagens"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Grandezas inversamente proporcionais (dentes × voltas)")],
        "**Objetivo:** comparar razões em uma situação de engrenagens.\n\n**O que facilita:** basta dividir e comparar.\n\n**O que dificulta:** entender que \"mais devagar\" significa menos voltas da roda por pedalada (menor razão). Razões conferidas em Python.\n\n" + FONTE + "\n\n" + inep(159),
        "Leve uma bicicleta de marchas para a sala, conte os dentes e meça quantas voltas a roda dá por pedalada em cada marcha.",
        "Ciclistas usam marchas \"leves\" (coroa pequena, catraca grande) em subidas, exatamente a combinação IV.",
        recp(*chaves(159), "obj17"),
        fontes(159, DESC_IDX)),
    "160": mc(
        "A logomarca da Copa de 2014 (mãos formando a taça) será pintada com as **4 cores da bandeira** (verde, amarelo, azul e branco), de modo que **regiões vizinhas tenham cores diferentes**.\n\nA pergunta: de quantas maneiras se pode pintar a logomarca?",
        "Pelo **princípio multiplicativo**, pintando as regiões numa ordem em que cada nova região faz fronteira com **uma única** região já pintada:\n- a 1ª região pode receber qualquer uma das **4** cores;\n- cada uma das outras **5** regiões só não pode repetir a cor da vizinha já pintada: **3** opções cada.\n\nTotal: 4 × 3 × 3 × 3 × 3 × 3 = 4 × 3⁵ = **972**. Resposta **E**.\n\n**Quais são as 6 regiões?** Contando só as áreas grandes da figura: o centro da \"bola\", a mão de cima à esquerda, a mão da direita, o braço que desce e forma a haste, e as duas partes da base. Pintando nessa ordem, cada uma encosta em **uma só** já pintada (as duas mãos de cima e a haste encostam no centro; a parte maior da base, na haste; a menor, na maior). Os dedos desenhados dentro das mãos não entram na contagem.\n\nConferência: 972 ÷ 4 = 243 = 3⁵, exatamente uma região com 4 opções e cinco com 3.",
        {"A": "15 não corresponde a uma contagem com 4 cores e regiões vizinhas diferentes que tenhamos identificado.",
         "B": "30 também não corresponde a um erro que identificamos.",
         "C": "108 = 4 × 3³ corresponderia a uma figura com apenas **4** regiões.",
         "D": "360 não corresponde a um erro que identificamos; é menor que 972 e não segue a estrutura 4 × 3ⁿ do princípio multiplicativo aplicado à figura."},
        "Pinte uma região de cada vez: a primeira tem 4 opções; cada próxima só não pode repetir a cor da(s) vizinha(s) já pintada(s).",
        recs_pub(160),
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Coloração de mapas pelo princípio multiplicativo")],
        "**Objetivo:** aplicar o princípio multiplicativo com restrição de vizinhança.\n\n**O que facilita:** a fórmula 4 × 3ⁿ⁻¹ quando cada região só toca uma anterior.\n\n**O que dificulta:** identificar as regiões e as vizinhanças numa figura pequena. **Contagem na figura:** ampliando a imagem da prova, há seis áreas grandes (centro da bola, duas mãos de cima, braço/haste e duas partes da base), ligadas como uma \"árvore\" (sem ciclos de vizinhança), o que dá 4 × 3⁵ = 972. Além delas, os contornos dos dedos formam cerca de dez faixas fechadas; o gabarito não as conta como regiões a pintar. Se fossem contadas, cada faixa (vizinha só da mão em que está) multiplicaria o total por mais 3, e nenhuma alternativa serviria. Ou seja, 972 é coerente com a figura lendo-se só as áreas grandes; vale comentar isso com a turma. Observação ao professor: a frase \"utilizar todas as cores\" foi lida pelo gabarito como \"ter as 4 cores à disposição\"; se fosse obrigatório usar as quatro em toda pintura, o número seria menor (para uma cadeia de 6 regiões, 600, valor que não está entre as alternativas). Cálculos conferidos em Python; para A, B e D não identificamos a origem.\n\n" + FONTE + "\n\n" + inep(160),
        "Dê um mapa simples (estados de uma região do Brasil) e peça que os alunos contem as colorações possíveis com 3 e com 4 cores.",
        "O teorema das quatro cores (todo mapa plano pode ser colorido com 4 cores sem vizinhos iguais) foi provado em 1976 com ajuda de computador.",
        recp(*chaves(160), "obj17"),
        fontes(160, DESC_IDX)),
}

salvar(PROVA, F)

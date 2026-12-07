#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 141 a 150."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D2_CD7"
MAT = "Matemática"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-2-10-11-2024-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2024"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/segundo-dia/{s}/"
DS = {
    141: "o-valor-maximo-assumido-pela-grandeza-iii-quando-grandeza-varia-de-1-3-e",
    143: "para-que-se-alcance-o-lucro-esperado-o-gasto-medio-por-pessoa-com-bebidas-e-petiscos-em-real",
    144: "o-solido-obtido-foi-uma",
    145: "em-quantos-metros-quadrados-area-campo-maracana-foi-reduzida",
    146: "qual-sera-medida-em-metro-maior-lado-galinheiro",
    147: "posicoes-indicadas-pelo-estudante-foram",
    148: "os-valores-das-constantes-e-b-sao",
    149: "medida-da-aresta-da-nova-embalagem-em-centimetro-deve-ser",
    150: "compra-sera-realizada-na-loja",
}
for n, s in DS.items():
    novo(f"desc{n}", f"Questão {n}: resolução (Descomplica)", DESC.format(s=s), "comentario")
for n in (141, 142, 143, 146, 147, 148, 149, 150):
    novo(f"ass{n}", f"Questão {n}: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
for n in (141, 142, 143, 149):
    novo(f"pol{n}", f"Questão {n}: resolução (Poliedro Resolve)", POL.format(n=n), "comentario")
novo("profez144", "Questão 144: resolução (Profez)", "https://profez.com.br/questoes-enem/2024/matematica/para-obter-um-solido-de-revolucao-rotacao-de-360-em-torno-de-um-eixo-fixo", "comentario")
novo("profez148", "Questão 148: resolução (Profez)", "https://profez.com.br/questoes-enem/2024/matematica/uma-caneca-com-agua-fervendo-e-retirada-de-um-forno-de-microondas-a-temperatura-t", "comentario")

novo("func_partes", "Funções definidas em trechos", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%B5es_definidas_em_trechos", "wikipedia")
novo("funcao", "Função (matemática), inclui composição de funções", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_(matem%C3%A1tica)", "wikipedia")
novo("pg", "Progressão geométrica", "https://pt.wikipedia.org/wiki/Progress%C3%A3o_geom%C3%A9trica", "wikipedia")
novo("serie_geom", "Série geométrica (soma de termos de uma PG)", "https://pt.wikipedia.org/wiki/S%C3%A9rie_geom%C3%A9trica", "wikipedia")
novo("porcentagem", "Porcentagem", "https://pt.wikipedia.org/wiki/Porcento", "wikipedia")
novo("solido_rev", "Sólido de revolução", "https://pt.wikipedia.org/wiki/S%C3%B3lido_de_revolu%C3%A7%C3%A3o", "wikipedia")
novo("cone", "Cone", "https://pt.wikipedia.org/wiki/Cone_(geometria)", "wikipedia")
novo("maracana", "Estádio do Maracanã (inclui as dimensões do campo antes e depois de 2014)", "https://pt.wikipedia.org/wiki/Est%C3%A1dio_do_Maracan%C3%A3", "wikipedia")
novo("quadratica", "Função quadrática (vértice e valor máximo)", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_quadr%C3%A1tica", "wikipedia")
novo("racional", "Número racional (frações, números mistos e decimais)", "https://pt.wikipedia.org/wiki/N%C3%BAmero_racional", "wikipedia")
novo("fracao", "Fração", "https://pt.wikipedia.org/wiki/Fra%C3%A7%C3%B5es", "wikipedia")
novo("resfriamento", "Lei do resfriamento de Newton", "https://pt.wikipedia.org/wiki/Lei_do_resfriamento_de_Newton", "wikipedia")
novo("decaimento", "Decaimento exponencial", "https://pt.wikipedia.org/wiki/Decaimento_exponencial", "wikipedia")
novo("cilindro", "Cilindro circular reto (volume)", "https://pt.wikipedia.org/wiki/Cilindro_circular_reto", "wikipedia")
novo("cubo_ar", "Cubo (aritmética) e raiz cúbica", "https://pt.wikipedia.org/wiki/Cubo_(aritm%C3%A9tica)", "wikipedia")

F = {
    "141": mc(
        "Dois gráficos de segmentos de reta ligam três grandezas:\n- **I → II:** de (0, 0) a (2, 3) e de (2, 3) a (4, 4);\n- **II → III:** de (0, 4) a (3, 1) e de (3, 1) a (4, 3).\n\nA pergunta: quando a grandeza I varia de **1 a 3**, qual o maior valor que a grandeza III assume?",
        "É preciso passar por dois gráficos (como uma composição de funções).\n\n**1. Que valores II assume para I entre 1 e 3?**\n- I = 1 → II = 1,5 (no meio do primeiro segmento);\n- I = 2 → II = 3;\n- I = 3 → II = 3,5.\nComo II só cresce, ela varia de **1,5 a 3,5**.\n\n**2. Que valores III assume para II entre 1,5 e 3,5?**\n- No trecho de 0 a 3, III cai de 4 para 1 (diminui 1 para cada unidade de II): em II = 1,5, III = **2,5**; em II = 3, III = 1.\n- No trecho de 3 a 4, III sobe de 1 para 3 (aumenta 2 por unidade): em II = 3,5, III = **2**.\n\nO maior valor é **2,5** (em II = 1,5, ou seja, I = 1). Resposta **B**.",
        {"A": "1,0 é o **menor** valor de III no intervalo (quando II = 3), não o maior.",
         "C": "3,0 é o valor de III quando II = 4, mas II não chega a 4 com I entre 1 e 3 (vai só até 3,5). Também é o valor de II quando I = 2, uma confusão entre as grandezas.",
         "D": "3,5 é o valor de **II** quando I = 3. Faltou passar pelo segundo gráfico para chegar à grandeza III.",
         "E": "4,0 é o maior valor de III no gráfico inteiro (quando II = 0), mas II = 0 só acontece com I = 0, fora do intervalo pedido."},
        "Em gráficos encadeados, siga o caminho **I → II → III**: descubra primeiro o intervalo de II e só então olhe o segundo gráfico **apenas nesse intervalo**.",
        [rec("func_partes", "enunciado"), rec("funcao", "dica"), rec("ass141", "analise", "Plataforma Assaad"), rec("desc141", "correta", "Descomplica"), rec("pol141", "D", "Poliedro")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Composição de duas funções definidas por segmentos de reta"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Interpolação linear em funções afins por partes")],
        "**Objetivo:** ler dois gráficos encadeados e determinar o máximo de uma grandeza num intervalo.\n\n**O que facilita:** os segmentos têm inclinações simples.\n\n**O que dificulta:** é preciso perceber que III **decresce** e depois **cresce**, e que o máximo fica numa das pontas do intervalo de II. Quem para no primeiro gráfico marca D; quem olha o segundo gráfico inteiro marca E.\n\n**Dados do INEP:** H20 (interpretar gráfico cartesiano que represente relações entre grandezas); dificuldade alta (nota 762, na escala de Matemática).",
        "Monte uma tabela com três colunas (I, II, III) e preencha para I = 1; 1,5; 2; 2,5; 3. Os alunos visualizam como III desce e sobe e onde está o máximo.",
        "Encadear relações é comum no dia a dia: o consumo de combustível depende da velocidade, e o custo depende do consumo; ler um gráfico de cada vez é o caminho.",
        recp("func_partes", "funcao"),
        (DESC.format(s=DS[141]), ASS.format(n=141), POL.format(n=141))),
    "142": mc(
        "Uma criança coloca **3 figuras** na 1ª etapa. Em cada etapa seguinte, copia tudo o que está no visor e cola ao lado: 3 → 6 → 12 → … Ela faz isso até a **20ª etapa** e envia a mensagem.\n\nA pergunta: quantas figuras tem a mensagem enviada?",
        "Copiar e colar tudo **dobra** a quantidade a cada etapa:\n- 1ª etapa: 3\n- 2ª etapa: 3 × 2\n- 3ª etapa: 3 × 2²\n- …\n- n-ésima etapa: **3 × 2ⁿ⁻¹**\n\nÉ uma progressão geométrica de razão 2. Na 20ª etapa: 3 × 2²⁰⁻¹ = **3 × 2¹⁹**. Resposta **A**.",
        {"B": "3 × 2²⁰ seria a 21ª etapa: é o erro de usar o expoente igual ao número da etapa (esquecendo que a 1ª etapa tem 2⁰).",
         "C": "3 × 2²¹ corresponderia à 22ª etapa, dois passos além do pedido.",
         "D": "Não encontramos uma conta que leve a 3 × 2²⁰ − 1. O número de figuras é sempre múltiplo de 3, e esse valor não é.",
         "E": "3 × 2²⁰ − 3 é a **soma** das figuras de todas as etapas (3 + 6 + 12 + … + 3 × 2¹⁹). Mas o visor da 20ª etapa já contém tudo: não se somam as etapas."},
        "Monte a tabela das primeiras etapas e descubra a regra antes de ir à etapa 20. Confira o expoente com a 1ª etapa (deve dar 3 × 2⁰ = 3).",
        [rec("pg", "correta"), rec("serie_geom", "E"), rec("ass142", "analise", "Plataforma Assaad"), rec("pol142", "B", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão geométrica de razão 2: termo geral 3 × 2ⁿ⁻¹")],
        "**Objetivo:** reconhecer uma progressão geométrica e usar o termo geral.\n\n**O que facilita:** a tabela do enunciado mostra as três primeiras etapas.\n\n**O que dificulta:** o expoente \"defasado\" (n − 1) e a tentação de somar as etapas (E).\n\n**Fontes:** não encontramos a página do Descomplica desta questão; usamos as resoluções da Plataforma Assaad e do Poliedro.\n\n**Dados do INEP:** H2 (identificar padrões numéricos ou princípios de contagem); dificuldade mediana (nota 710, na escala de Matemática).",
        "Faça a atividade com papel: dobre uma folha ao meio várias vezes e conte as camadas (1, 2, 4, 8...). Pergunte quantas camadas haveria após 20 dobras e discuta o crescimento exponencial.",
        "Correntes de mensagens e o compartilhamento de vídeos virais crescem de forma parecida: cada pessoa repassa para outras, e os números explodem em poucos passos.",
        recp("pg", "serie_geom"),
        (ASS.format(n=142), POL.format(n=142))),
    "143": mc(
        "Um show custa **R$ 34.350,00** para produzir e tem **500** ingressos de R$ 130,00; esperava-se que **60%** fossem meia-entrada (R$ 65,00). Na venda, as meias-entradas foram **50% acima** do previsto. A casa também lucra **60%** sobre o que vende de bebidas e petiscos. Todos os 500 compareceram, e o lucro desejado é **R$ 17.000,00**.\n\nA pergunta: quanto cada pessoa deve gastar, em média, com bebidas e petiscos?",
        "**1. Ingressos vendidos:** previsto 60% de 500 = 300 meias; vendeu 50% a mais: 300 × 1,5 = **450 meias** e **50 inteiras**.\nFaturamento: 450 × 65 + 50 × 130 = 29.250 + 6.500 = **R$ 35.750,00**.\n\n**2. Lucro que falta:** lucro dos ingressos = 35.750 − 34.350 = R$ 1.400,00. Faltam 17.000 − 1.400 = **R$ 15.600,00**, que precisam vir do lucro com bebidas.\n\n**3. Vendas de bebidas:** o lucro é 60% do que se vende. Vendas = 15.600 ÷ 0,6 = **R$ 26.000,00**.\n\n**4. Por pessoa:** 26.000 ÷ 500 = **R$ 52,00**. Resposta **D**.",
        {"A": "R$ 19,50 é o gasto por pessoa que seria necessário **com a previsão original** de 60% de meias (faturamento de R$ 45.500,00). Ignora o aumento de meias-entradas.",
         "B": "Não encontramos uma conta com os dados que leve a R$ 28,80. Com esse gasto, as vendas de bebidas seriam R$ 14.400,00 e o lucro delas R$ 8.640,00, insuficiente para chegar aos R$ 17.000,00.",
         "C": "R$ 34,00 é o lucro desejado dividido pelo público (17.000 ÷ 500). Ignora o custo, o faturamento dos ingressos e a margem de 60%.",
         "E": "R$ 68,70 é o **custo** de produção dividido pelo público (34.350 ÷ 500). Não usa o lucro desejado nem os ingressos."},
        "Organize em etapas: **receita dos ingressos → lucro que falta → vendas necessárias (lucro ÷ margem) → por pessoa**. E use a quantidade de meias **realizada**, não a prevista.",
        [rec("porcentagem", "dica"), rec("ass143", "analise", "Plataforma Assaad"), rec("desc143", "A", "Descomplica"), rec("pol143", "correta", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumento percentual de meias-entradas e margem de lucro de 60%"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Cálculo de faturamento, lucro e gasto médio por pessoa")],
        "**Objetivo:** encadear porcentagens (aumento das meias, margem de lucro) num problema de lucro.\n\n**O que facilita:** os números fecham exatamente (R$ 52,00).\n\n**O que dificulta:** é um texto longo, com uma informação que muda no meio (as meias superaram a previsão). Usar a previsão leva a A. O lucro de 60% é sobre as vendas: é preciso dividir por 0,6. Conferimos em Python as origens de A, C e E; para B não encontramos.\n\n**Dados do INEP:** H18 (avaliar propostas de intervenção na realidade envolvendo variação de grandezas); dificuldade muito alta (nota 879, na escala de Matemática).",
        "Peça que os alunos montem uma planilha simples (custo, ingressos, bebidas, lucro) e testem cenários: e se as meias fossem 70%? E se a margem fosse 50%? Assim veem como cada informação pesa no resultado.",
        "A Lei nº 12.933/2013 garante meia-entrada a estudantes, pessoas com deficiência e jovens de baixa renda (limitada a 40% dos ingressos), e o Estatuto do Idoso a garante aos idosos; produtores de eventos consideram essa proporção no cálculo dos preços.",
        recp("porcentagem"),
        (DESC.format(s=DS[143]), ASS.format(n=143), POL.format(n=143))),
    "144": mc(
        "Uma professora recorta um **trapézio retângulo** PQRS, prende o lado **PS** (o lado perpendicular às bases) numa vareta e gira o trapézio **360°** em torno dela.\n\nA pergunta: que sólido se forma?",
        "Ao girar, cada lado desenha uma parte do sólido:\n- PQ (base menor, perpendicular à vareta) gira e forma um **círculo pequeno**;\n- SR (base maior) forma um **círculo grande**;\n- QR (o lado inclinado) forma uma **superfície lateral curva** inclinada, ligando os dois círculos.\n\nDuas bases circulares paralelas de tamanhos diferentes e lateral curva: é um **tronco de cone** (um cone com a ponta cortada). Resposta **D**.",
        {"A": "O cone completo surge ao girar um **triângulo retângulo** em torno de um cateto. O trapézio tem o lado PQ, que gera um círculo no topo: o cone fica \"sem ponta\".",
         "B": "O cilindro surge ao girar um **retângulo** em torno de um lado: as duas bases teriam o mesmo raio. Aqui PQ é menor que SR.",
         "C": "Pirâmide tem base poligonal e faces planas; não é obtida por rotação de uma figura em torno de um eixo.",
         "E": "Tronco de pirâmide também tem bases poligonais e faces planas. Rotação sempre gera superfícies curvas e bases circulares."},
        "Sólido de revolução: **retângulo → cilindro**, **triângulo retângulo → cone**, **trapézio retângulo → tronco de cone**, **semicírculo → esfera**. Pirâmides nunca aparecem por rotação.",
        [rec("solido_rev", "correta"), rec("cone", "A"), rec("desc144", "analise", "Descomplica"), rec("profez144", "correta", "Profez")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Sólido de revolução gerado por um trapézio retângulo: tronco de cone")],
        "**Objetivo:** visualizar o sólido gerado pela rotação de uma figura plana.\n\n**O que facilita:** a figura mostra o eixo e o sentido do giro.\n\n**O que dificulta:** quem não percebe que a base menor também gera um círculo marca \"cone\".\n\n**Dados do INEP:** H7 (identificar características de figuras planas ou espaciais); dificuldade mediana (nota 677, na escala de Matemática).",
        "Cole figuras de papel (retângulo, triângulo retângulo, trapézio retângulo, semicírculo) em palitos de churrasco e gire rapidamente entre as mãos: o \"fantasma\" do sólido aparece. Os alunos associam cada figura ao sólido.",
        "Baldes, copos descartáveis e abajures têm formato de tronco de cone; na indústria, peças com esse formato são produzidas em tornos, que giram o material em torno de um eixo.",
        recp("solido_rev", "cone"),
        (DESC.format(s=DS[144]), "https://profez.com.br/questoes-enem/2024/matematica/para-obter-um-solido-de-revolucao-rotacao-de-360-em-torno-de-um-eixo-fixo")),
    "145": mc(
        "Para a Copa do Mundo de 2014, o campo do Maracanã foi reduzido de **110 m × 75 m** para **105 m × 68 m**.\n\nA pergunta: quantos metros quadrados de área o campo perdeu?",
        "Calcule as duas áreas e subtraia:\n- antes: 110 × 75 = **8.250 m²**;\n- depois: 105 × 68 = **7.140 m²**;\n- redução: 8.250 − 7.140 = **1.110 m²**. Resposta **D**.",
        {"A": "24 é a redução do **perímetro** (2 × 5 + 2 × 7 = 24 m), não da área.",
         "B": "35 é o produto das reduções dos lados (5 × 7). Área não diminui assim: a redução não é um retângulo de 5 por 7.",
         "C": "555 é metade da resposta correta (1.110 ÷ 2). Não há motivo para dividir por 2.",
         "E": "1.145 aparece ao somar as \"faixas\" retiradas usando as medidas erradas: 5 × 75 + 7 × 110 = 375 + 770. A conta certa das faixas é 5 × 75 + 7 × 105 = 1.110 (ou simplesmente subtrair as áreas)."},
        "Para \"quanto a área diminuiu\", calcule **área antes − área depois**. Não faça operações só com as diferenças dos lados.",
        [rec("maracana", "enunciado"), rec("desc145", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Diferença de áreas de retângulos (campo do Maracanã)")],
        "**Objetivo:** calcular e comparar áreas de retângulos.\n\n**O que facilita:** contas diretas, foi uma das mais fáceis de Matemática.\n\n**O que dificulta:** atalhos errados com as diferenças dos lados (B, E) e a confusão entre perímetro e área (A). Conferimos em Python as origens de A, B, C e E.\n\n**Fontes:** só encontramos a página do Descomplica desta questão; a conta foi refeita por dois caminhos (diferença de áreas e soma das faixas retiradas).\n\n**Dados do INEP:** H8 (resolver situação-problema que envolva conhecimentos geométricos de espaço e forma); dificuldade fácil (nota 647, na escala de Matemática).",
        "Desenhe o campo antigo em papel quadriculado e recorte o novo dentro dele. As \"tiras\" que sobram mostram por que 5 × 7 não basta. Compare com a quadra da escola.",
        "A FIFA recomenda campos de 105 m × 68 m para jogos internacionais; vários estádios brasileiros ajustaram suas medidas para a Copa de 2014.",
        recp("maracana"),
        (DESC.format(s=DS[145]),)),
    "146": mc(
        "Um galinheiro retangular tem lados **L** e **C**. A tela dos lados L custa **R$ 20,00/m** e a dos lados C, **R$ 15,00/m**. O fazendeiro pode gastar no máximo **R$ 6.000,00** e quer a **maior área** possível.\n\nA pergunta: quanto mede o **maior lado**?",
        "**1. Custo:** dois lados L e dois lados C: 2L × 20 + 2C × 15 = **40L + 30C ≤ 6.000**. Para área máxima, gasta-se tudo: 40L + 30C = 6.000, ou seja, **C = (600 − 4L) ÷ 3**.\n\n**2. Área:** A = L × C = L(600 − 4L) ÷ 3 = (600L − 4L²) ÷ 3. É uma parábola com concavidade para baixo; o máximo está no vértice:\nL = 600 ÷ (2 × 4) = **75 m**.\n\n**3. O outro lado:** C = (600 − 300) ÷ 3 = **100 m**.\n\nO maior lado mede **100 m**. Resposta **B**.\n\nAtalho: no ótimo, gasta-se metade do dinheiro em cada tipo de tela: 40L = 30C = 3.000.",
        {"A": "Não encontramos uma conta com os dados que leve a 85 m. Com L = 85, sobraria C = 86,7 m e a área (cerca de 7.367 m²) seria menor que a máxima (7.500 m²).",
         "C": "175 m é a soma dos dois lados (75 + 100), não a medida do maior lado.",
         "D": "200 m é o dobro do lado C (2 × 100), ou seja, o total de tela do tipo mais barato. A pergunta pede um lado.",
         "E": "350 m é o **perímetro** do galinheiro ideal (2 × 75 + 2 × 100)."},
        "Problemas de \"maior área com orçamento\" viram **função do 2º grau**: escreva um lado em função do outro, monte a área e use o **vértice**.",
        [rec("quadratica", "correta"), rec("ass146", "analise", "Plataforma Assaad"), rec("desc146", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Máximo de função quadrática: área de retângulo com restrição de custo"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação de orçamento 40L + 30C ≤ 6.000")],
        "**Objetivo:** modelar uma otimização com função quadrática.\n\n**O que facilita:** o vértice sai de conta simples.\n\n**O que dificulta:** montar a restrição com preços diferentes e perceber que o \"maior lado\" é C, não L. As alternativas C, D e E são somas e múltiplos dos lados (conferidos em Python); para A não achamos origem.\n\n**Dados do INEP:** H22 (utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação); dificuldade muito alta (nota 902, na escala de Matemática).",
        "Dê uma tabela para os alunos preencherem: L = 25, 50, 75, 100, 125, o C correspondente e a área. O máximo aparece no meio e a parábola surge sozinha ao marcar os pontos.",
        "Otimizar com orçamento limitado é o problema de quem compra material de construção ou planeja hortas e cercados: nem sempre o formato \"quadrado\" é o melhor quando os preços dos lados são diferentes.",
        recp("quadratica"),
        (DESC.format(s=DS[146]), ASS.format(n=146))),
    "147": mc(
        "A \"máquina caça-números\" mostra seis números em posições I a VI, e o estudante deve achar **três que representam a mesma quantidade**:\nI: 4^(1/2); II: 4½ (número misto); III: 10/45; IV: 18/4; V: 4,5; VI: 4/5.\n\nA pergunta: quais posições o estudante indicou?",
        "Escreva todos como decimal:\n- I: 4^(1/2) = √4 = **2**;\n- II: 4½ = 4 + 0,5 = **4,5**;\n- III: 10/45 = 2/9 ≈ **0,22**;\n- IV: 18/4 = **4,5**;\n- V: **4,5**;\n- VI: 4/5 = **0,8**.\n\nAs três iguais são **II, IV e V**. Resposta **B**.",
        {"A": "Inclui a posição I, mas 4^(1/2) é uma **potência** (raiz quadrada de 4 = 2), não o número misto 4½.",
         "C": "Inclui III: 10/45 ≈ 0,22. O valor 4,5 seria 45/10, com numerador e denominador trocados.",
         "D": "Inclui III (≈ 0,22) e VI (0,8). 4/5 é quatro quintos, não \"4,5\".",
         "E": "Inclui III (≈ 0,22) e VI (0,8), além de IV (4,5): só uma das três está certa."},
        "Diante de representações diferentes, **converta tudo para decimal**. Atenção: 4^(1/2) (expoente) ≠ 4½ (número misto); 4/5 ≠ 4,5.",
        [rec("racional", "correta"), rec("fracao", "dica"), rec("ass147", "analise", "Plataforma Assaad"), rec("desc147", "A", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Representações equivalentes de números racionais: fração, número misto, decimal e potência")],
        "**Objetivo:** reconhecer diferentes representações de um mesmo número racional.\n\n**O que facilita:** basta converter para decimal.\n\n**O que dificulta:** as \"armadilhas visuais\": potência com expoente fracionário parecendo número misto, e 4/5 parecendo 4,5.\n\n**Dados do INEP:** H1 (reconhecer, no contexto social, diferentes significados e representações dos números e operações); dificuldade fácil (nota 632, na escala de Matemática).",
        "Faça um bingo de representações: cartelas com decimais e o professor sorteia frações, números mistos e potências. Os alunos marcam o equivalente.",
        "Receitas (1½ xícara), medidas de tubos (½ polegada) e preços (R$ 4,50) usam representações diferentes do mesmo tipo de número.",
        recp("racional", "fracao"),
        (DESC.format(s=DS[147]), ASS.format(n=147))),
    "148": mc(
        "Uma caneca com água fervendo esfria segundo **T(t) = a + 80·bᵗ** (T em °C, t em minutos). O gráfico mostra T = **100 °C em t = 0**, cerca de **60 °C em t = 10** e **40 °C em t = 20**.\n\nA pergunta: quais os valores de a e b?",
        "**1. Ponto (0, 100):** b⁰ = 1, então a + 80 = 100 → **a = 20** (é a temperatura do ambiente, para a qual a caneca tende).\n\n**2. Ponto (20, 40):** 20 + 80·b²⁰ = 40 → 80·b²⁰ = 20 → b²⁰ = 1/4.\nTirando a raiz: b¹⁰ = 1/2 → **b = (0,5)^(1/10)**.\n\nConferindo com (10, 60): 20 + 80 × 0,5 = 60. ✓ Resposta **C**.",
        {"A": "a = 20 está certo, mas b = log(0,5) é negativo (cerca de −0,3), e uma base negativa não descreve uma curva de resfriamento. Não encontramos a conta que leve a essa forma.",
         "B": "a = 100 é a temperatura **inicial**, não o valor de a (que é T(0) − 80). E b = 0,5 seria a redução pela metade a cada minuto; a metade da diferença ocorre a cada **10** minutos (b¹⁰ = 0,5).",
         "D": "a = 20 está certo, mas b = (40)^(1/10)/80 não satisfaz o gráfico. Não encontramos a manipulação que leve a essa expressão.",
         "E": "a = 20 está certo, mas b = 40 é a temperatura no instante 20 min, não a base da exponencial. Com b = 40 a função cresceria."},
        "Em funções do tipo T = a + k·bᵗ, use **t = 0** primeiro (bᵗ = 1) para achar a. Depois use outro ponto do gráfico e isole bᵗ.",
        [rec("resfriamento", "enunciado"), rec("decaimento", "correta"), rec("ass148", "analise", "Plataforma Assaad"), rec("desc148", "correta", "Descomplica"), rec("profez148", "B", "Profez")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Determinação dos parâmetros de função exponencial a partir do gráfico"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de pontos de um gráfico de resfriamento")],
        "**Objetivo:** encontrar parâmetros de uma função exponencial a partir de pontos do gráfico.\n\n**O que facilita:** o ponto (0, 100) dá a diretamente.\n\n**O que dificulta:** a expressão de b com expoente fracionário assusta; B atrai quem vê \"metade\" no gráfico sem considerar que isso acontece em 10 minutos.\n\n**Observação:** no banco de questões, parte do enunciado (a fórmula T(t) = a + 80bᵗ) está só na imagem.\n\n**Dados do INEP:** H21 (resolver situação-problema cuja modelagem envolva conhecimentos algébricos); dificuldade muito alta (nota 858, na escala de Matemática).",
        "Meça com um termômetro de cozinha a temperatura de uma xícara de água quente a cada 2 minutos. Os alunos marcam os pontos, percebem que a diferença para o ambiente cai pela metade em tempos iguais e ajustam a fórmula.",
        "A lei do resfriamento de Newton é usada na perícia criminal para estimar a hora da morte e no controle de qualidade de alimentos que precisam esfriar em tempo seguro.",
        recp("resfriamento", "decaimento"),
        (DESC.format(s=DS[148]), ASS.format(n=148), "https://profez.com.br/questoes-enem/2024/matematica/uma-caneca-com-agua-fervendo-e-retirada-de-um-forno-de-microondas-a-temperatura-t")),
    "149": mc(
        "Uma embalagem cilíndrica tem **raio 3 cm** e **altura 15 cm**. A nova embalagem será um **cubo** com **80%** da capacidade da atual. Use π = 3.\n\nA pergunta: quanto deve medir a aresta do cubo?",
        "**1. Volume do cilindro:** V = π r² h = 3 × 3² × 15 = **405 cm³**.\n\n**2. Volume do cubo:** 80% de 405 = 0,8 × 405 = **324 cm³**.\n\n**3. Aresta:** a³ = 324 → a = ∛324. Fatorando: 324 = 27 × 12, e ∛27 = 3. Logo **a = 3∛12** (cerca de 6,87 cm). Resposta **E**.",
        {"A": "6 cm daria um cubo de 216 cm³, bem menos que 324 cm³. O número 216 coincide com 80% de 270 = 3 × 6 × 15 (usar o diâmetro 6 sem elevar ao quadrado), mas não confirmamos que esse seja o erro que leva a 6.",
         "B": "18 cm é a **raiz quadrada** de 324 (18 × 18 = 324). Para o cubo, a aresta é a **raiz cúbica** do volume.",
         "C": "6√6 = √216: é uma raiz quadrada, e o cubo pede raiz cúbica. O 216 coincide com 80% de 3 × 6 × 15 (diâmetro no lugar de r²), mas não confirmamos essa origem.",
         "D": "6∛6 = ∛1.296, e 1.296 é 80% do volume calculado com **raio 6** (o diâmetro): 3 × 6² × 15 = 1.620. O raio é 3 cm."},
        "Volume de cubo = **a³**, então aresta = **raiz cúbica** do volume. Para simplificar ∛324, procure um cubo perfeito que divida 324 (27).",
        [rec("cilindro", "enunciado"), rec("cubo_ar", "correta"), rec("ass149", "analise", "Plataforma Assaad"), rec("desc149", "correta", "Descomplica"), rec("pol149", "B", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume do cilindro e do cubo; aresta pela raiz cúbica"),
         cl(MAT, "Conhecimentos numéricos", "fatoração", "Simplificação de radical: ∛324 = 3∛12")],
        "**Objetivo:** comparar volumes de sólidos diferentes e extrair raiz cúbica.\n\n**O que facilita:** π = 3 deixa as contas inteiras.\n\n**O que dificulta:** simplificar o radical e não confundir raiz cúbica com quadrada (B). Conferimos em Python que B = √324 e D = ∛(0,8 × 3 × 6² × 15); para A e C, 216 coincide com 0,8 × 3 × 6 × 15, mas não confirmamos essa origem.\n\n**Dados do INEP:** H14 (avaliar proposta de intervenção na realidade utilizando conhecimentos geométricos relacionados a grandezas e medidas); dificuldade alta (nota 764, na escala de Matemática).",
        "Encha um copo cilíndrico de água e despeje numa caixinha cúbica (de papel plastificado) para comparar volumes. Depois calculem a aresta de cubos com volumes 27, 64, 125 e, por fim, 324.",
        "Embalagens são redesenhadas para economizar material e espaço de transporte; a troca de formatos exige justamente comparar volumes.",
        recp("cilindro", "cubo_ar"),
        (DESC.format(s=DS[149]), ASS.format(n=149), POL.format(n=149))),
    "150": mc(
        "Uma sala de **3 m × 6 m** será dividida por uma fila de colunas cilíndricas, de parede a parede, paralela ao lado de **3 m**. Os vãos (entre colunas e entre coluna e parede) **não podem passar de 15 cm**. Cinco lojas vendem colunas: I (raio 5 cm, R$ 60), II (10 cm, R$ 70), III (12 cm, R$ 75), IV (15 cm, R$ 90), V (20 cm, R$ 120).\n\nA pergunta: em qual loja o custo total é menor?",
        "Com **n** colunas há **n + 1** vãos. A fila cobre os 300 cm se: n × (diâmetro) + (n + 1) × 15 ≥ 300.\n\n| Loja | Diâmetro | Colunas | Custo |\n|---|---|---|---|\n| I | 10 cm | 12 | 12 × 60 = R$ 720 |\n| II | 20 cm | 9 | 9 × 70 = R$ 630 |\n| III | 24 cm | 8 | 8 × 75 = **R$ 600** |\n| IV | 30 cm | 7 | 7 × 90 = R$ 630 |\n| V | 40 cm | 6 | 6 × 120 = R$ 720 |\n\n(Ex.: loja III: 8 × 24 + 9 × 15 = 327 ≥ 300; com 7 colunas, 7 × 24 + 8 × 15 = 288 < 300, não fecha.)\n\nO menor custo é na loja **III**. Resposta **C**.",
        {"A": "A loja I tem a coluna mais barata, mas, com raio de 5 cm, são necessárias **12** colunas: R$ 720, empatada com a mais cara.",
         "B": "A loja II precisa de 9 colunas: R$ 630, R$ 30 a mais que a III.",
         "D": "A loja IV precisa de 7 colunas: R$ 630, também mais cara que a III.",
         "E": "A loja V tem colunas grandes (só 6), mas o preço unitário alto leva o total a R$ 720."},
        "Calcule **quantas peças** cada opção exige antes de comparar preços. Em fileiras, n objetos deixam **n + 1** vãos quando há parede dos dois lados.",
        [rec("cilindro", "dica"), rec("ass150", "analise", "Plataforma Assaad"), rec("desc150", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Quantidade mínima de colunas com vãos máximos de 15 cm (m → cm)"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Inequação n·d + (n + 1)·15 ≥ 300 e escolha do menor custo")],
        "**Objetivo:** modelar a quantidade de colunas com uma desigualdade e comparar custos.\n\n**O que facilita:** a tabela de lojas é curta.\n\n**O que dificulta:** contar corretamente os vãos (n + 1) e usar o **diâmetro**, não o raio; a coluna mais barata (loja I) atrai quem não calcula a quantidade. Conferimos em Python a quantidade mínima de colunas e o custo de cada loja.\n\n**Dados do INEP:** H13 (avaliar o resultado de uma medição na construção de um argumento consistente); dificuldade muito alta (nota 936, na escala de Matemática).",
        "Use moedas de tamanhos diferentes numa régua de 30 cm com \"vão máximo\" de 1,5 cm: quantas moedas de cada tipo são necessárias? Depois dê preços fictícios às moedas e peça a opção mais barata.",
        "Projetos de grades, cercas e guarda-corpos seguem normas de vão máximo (por segurança de crianças, por exemplo); o cálculo da quantidade de peças é o mesmo da questão.",
        recp("cilindro"),
        (DESC.format(s=DS[150]), ASS.format(n=150))),
}

if __name__ == "__main__":
    salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2014, 3ª aplicação, 2º dia (caderno 6): fichas das questões 146 a 155 (Matemática), exceto a 148.

Números conferidos nas páginas 22-26 do PDF do INEP renderizadas como imagem. Contas refeitas antes de gravar.
Q148 fica pendente: o gabarito oficial (A) não bate com a conta (a malha certa seria a E); aguarda decisão da
Roberta (ver docs/status/fichas.md).
"""
from base import cl, mc, salvar
from r2014ter_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 21/12/2026). Chaves em texto.
# Letra vista nos resumos da Assaad, igual ao gabarito oficial: 146 B, 147 A, 149 E, 150 E, 152 C, 153 C, 154 C,
# 155 D. 151: o resumo cita o valor da alternativa correta (5,34 × 10¹² m²).
for k, u in [("146", "?p=41722"), ("147", "?p=41854"), ("149", "?p=41858"), ("150", "?p=41862"),
             ("151", "?p=41974"), ("152", "?p=41975"), ("153", "?p=41976"), ("154", "?p=41980"),
             ("155", "?p=41987")]:
    registrar(k, AS + u)

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
PCT = "porcentagem e juros"
RP = "razões e proporções"
FIG = "características das figuras geométricas planas e espaciais"
VOL = "comprimentos, áreas e volumes"
UNI = "grandezas, unidades de medida e escalas"
DADOS = "representação e análise de dados"

F = {
    "146": mc(
        "Um comerciante quer aplicar **R$ 60 000,00** em ações. Quadro (retorno em 12 meses; taxa de administração):\n\n- WWWW: 27,5%; 12%\n- BBBT: 24,7%; 15%\n- BGT Capital: 29,5%; 13%\n- JGPF: 25,9%; 14%\n- IKPQ: 23,9%; 11%\n\nA pergunta: qual é a melhor aplicação para esse dinheiro?",
        "O que sobra para o comerciante é o **retorno menos a taxa de administração** (o que o gestor cobra):\n\n- WWWW: 27,5 − 12 = 15,5%\n- BBBT: 24,7 − 15 = 9,7%\n- **BGT Capital: 29,5 − 13 = 16,5%**\n- JGPF: 25,9 − 14 = 11,9%\n- IKPQ: 23,9 − 11 = 12,9%\n\nO maior ganho líquido é o da **BGT Capital** (16,5% de R$ 60 000,00 = R$ 9 900,00). Resposta **B**.",
        {"A": "BBBT tem a maior taxa de administração e o menor ganho líquido (9,7%).",
         "C": "IKPQ tem a menor taxa (11%), mas também um dos menores retornos; o líquido fica em 12,9%.",
         "D": "JGPF rende 11,9% líquidos.",
         "E": "WWWW rende 15,5% líquidos, menos que a BGT Capital (16,5%)."},
        "Do retorno de cada fundo, quanto sobra depois de pagar a taxa de administração?",
        recs("146"),
        [cl(MAT, NUM, PCT, "Rendimento líquido: retorno menos taxa"),
         cl(MAT, EST, DADOS, "Comparação de opções num quadro")],
        prof("146",
             "comparar rendimentos líquidos subtraindo a taxa do retorno.",
             "a conta é uma subtração por linha.",
             "C atrai quem olha só a menor taxa; o aluno precisa combinar as duas colunas."),
        "Peça que a turma calcule o valor em reais que cada fundo renderia com R$ 60 000,00 e monte um ranking.",
        "Fundos de investimento continuam cobrando taxas de administração, e comparar o rendimento já descontado das taxas é a forma certa de escolher.",
        recsp("146"),
        fontes("146")),
    "147": mc(
        "Promoções de uma marca de creme dental:\n\n- Embalagem nº 1: leve 3, pague 2\n- Embalagem nº 2: leve 4, pague 3\n- Embalagem nº 3: leve 5, pague 4\n- Embalagem nº 4: leve 7, pague 5\n- Embalagem nº 5: leve 10, pague 7\n\nA pergunta: para economizar, qual embalagem o consumidor deve levar?",
        "O que importa é a **fração que se paga** por unidade levada (quanto menor, melhor):\n\n- nº 1: 2/3 ≈ **0,667**\n- nº 2: 3/4 = 0,75\n- nº 3: 4/5 = 0,80\n- nº 4: 5/7 ≈ 0,714\n- nº 5: 7/10 = 0,70\n\nNa embalagem nº 1, paga-se só cerca de 66,7% do preço por unidade (desconto de cerca de 33%). Resposta **A**.",
        {"B": "Na nº 2 paga-se 3/4 = 75% por unidade (desconto de 25%).",
         "C": "Na nº 3 paga-se 4/5 = 80% (desconto de 20%), a pior das promoções.",
         "D": "Na nº 4 paga-se 5/7 ≈ 71,4% (desconto de cerca de 28,6%).",
         "E": "Na nº 5 ganham-se mais unidades de graça (3), mas paga-se 70% por unidade (desconto de 30%), menos vantajoso que na nº 1."},
        "Em cada promoção, que fração das unidades você realmente paga?",
        recs("147"),
        [cl(MAT, NUM, RP, "Comparação de frações: leve x, pague y"),
         cl(MAT, NUM, PCT, "Desconto em promoções")],
        prof("147",
             "comparar razões (unidades pagas ÷ unidades levadas).",
             "as frações são simples e podem virar decimais.",
             "E atrai porque dá o maior número de unidades grátis (3); o aluno precisa comparar proporções, não quantidades."),
        "Peça que a turma traga promoções reais do tipo \"leve x, pague y\" e calcule o desconto de cada uma.",
        "Promoções do tipo \"leve 3, pague 2\" continuam comuns em supermercados; calcular o desconto real ajuda a comparar com o preço de outras marcas.",
        recsp("147"),
        fontes("147")),
    "149": mc(
        "Uma formiga está no vértice **J** de uma caixa plástica **destampada** (em forma de paralelepípedo) e vê um torrão de açúcar no vértice **P**. Ela anda sobre a superfície da caixa (faces e arestas). **R** é o ponto médio da aresta NQ. As alternativas mostram cinco caminhos: A) J → um ponto da borda de cima → P, atravessando o topo; B) J → N → P (aresta e diagonal do fundo); C) J → N → O → P (só arestas); D) J → O → P (diagonal da face lateral e aresta); E) J → R → P.\n\nA pergunta: que caminho tem o menor comprimento possível?",
        "Numa superfície, o caminho mais curto é o que vira uma **linha reta** quando a caixa é **planificada** (aberta no plano). Abrindo a face lateral JMQN para o lado do fundo, o caminho **J → R → P** forma um segmento reto passando pela aresta NQ no ponto R. Os caminhos B, C e D \"dobram\" num vértice e são mais longos (num triângulo, um lado é sempre menor que a soma dos outros dois). Resposta **E**.",
        {"A": "A caixa está destampada: não há tampa para a formiga atravessar o topo.",
         "B": "J → N → P faz uma curva no vértice N; na planificação, ir direto de J a P pela face e pelo fundo é mais curto.",
         "C": "Andar só pelas arestas (J → N → O → P) é o caminho mais longo das opções.",
         "D": "J → O → P também faz uma curva no vértice O e é mais longo que o caminho em linha reta da planificação."},
        "Se você abrir a caixa e deixá-la achatada no papel, como fica o caminho mais curto entre J e P?",
        recs("149"),
        [cl(MAT, GEO, FIG, "Caminho mínimo na superfície de um paralelepípedo"),
         cl(MAT, GEO, VOL, "Planificação e comparação de comprimentos")],
        prof("149",
             "usar a planificação para achar o caminho mínimo sobre a superfície de um sólido.",
             "a observação sobre o ponto médio R destaca o caminho especial.",
             "a figura não dá medidas; o aluno precisa aceitar que R é o ponto em que a linha reta da planificação cruza a aresta NQ. A palavra \"destampada\" elimina a alternativa A e passa despercebida."),
        "Peça que a turma monte uma caixa de papel, marque J e P, abra a caixa e trace com régua o caminho mais curto.",
        "Algoritmos de rota de aplicativos de mapas também procuram o caminho mais curto, só que sobre uma rede de ruas.",
        recsp("149"),
        fontes("149")),
    "150": mc(
        "Num programa de moradia, cada casa popular tem **45 m²** de área interna, toda com piso de cerâmica. Serão construídas **100 mil casas**. Desprezando paredes e portas, as peças medem **20 cm × 20 cm**.\n\nA pergunta: quantas peças de cerâmica serão usadas?",
        "**Área de uma peça:** 0,20 m × 0,20 m = **0,04 m²**.\n**Peças por casa:** 45 ÷ 0,04 = **1 125**.\n**Total:** 1 125 × 100 000 = 112 500 000 = **112 500 mil** peças. Resposta **E**.",
        {"A": SEMORIGEM,
         "B": SEMORIGEM,
         "C": "225 vem de 45 ÷ 0,2, dividindo a área por um só lado da peça; além disso, 225 mil não considera as 100 mil casas.",
         "D": "22 500 mil vem de 45 ÷ 0,2 = 225 por casa (dividindo por um só lado da peça, e não pela área de 0,04 m²) vezes 100 mil casas."},
        "Qual é a área de uma peça em metros quadrados? Quantas peças cabem em 45 m²?",
        recs("150"),
        [cl(MAT, GEO, VOL, "Área do piso e área da peça"),
         cl(MAT, GEO, UNI, "Conversão de centímetros para metros")],
        prof("150",
             "calcular quantas peças cobrem uma área, com conversão de unidades.",
             "as contas são diretas depois da conversão.",
             "o aluno precisa converter cm em m e usar a área da peça (0,04 m²), não o lado; e lidar com a unidade \"mil\" nas alternativas."),
        "Peça que a turma calcule quantas peças de 20 cm × 20 cm cobririam o piso da sala de aula.",
        "Programas habitacionais seguem usando modelos padronizados de casa, o que permite calcular materiais em grande escala como na questão.",
        recsp("150"),
        fontes("150")),
    "151": mc(
        "Notícia da Folha (2011): o gelo marinho do Ártico estava na sua segunda menor extensão já registrada, **5,56 milhões de km²**, medida por satélite em 14 de agosto de 2011, apenas **220 mil km² maior** que a baixa recorde de **2007**.\n\nA pergunta: qual foi a menor extensão de gelo marinho registrada em 2007, em **metros quadrados**?",
        "**Em km²:** 5 560 000 − 220 000 = **5 340 000 km²** = 5,34 × 10⁶ km².\n**Em m²:** 1 km = 10³ m, então 1 km² = 10³ × 10³ = **10⁶ m²**. Logo, 5,34 × 10⁶ × 10⁶ = **5,34 × 10¹² m²**. Resposta **D**.",
        {"A": "214,44 vem de 220 − 5,56, subtraindo números em unidades diferentes (mil e milhões).",
         "B": "5,34 × 10⁶ é o valor em km²; falta converter para m².",
         "C": "5,34 × 10⁹ multiplica por 10³, como se 1 km² valesse 1 000 m²; mas a área converte com 10⁶.",
         "E": "214,44 × 10¹² repete a subtração errada (220 − 5,56) e só depois converte."},
        "Quantos metros quadrados cabem em 1 km²? Lembre que é um quadrado de 1 000 m por 1 000 m.",
        recs("151"),
        [cl(MAT, GEO, UNI, "Conversão de km² para m²"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Notação científica")],
        prof("151",
             "subtrair grandezas em escalas diferentes e converter área com notação científica.",
             "a subtração é simples quando os números são escritos por extenso.",
             "a conversão de área (10⁶, e não 10³) é o erro mais comum; e \"milhões\" e \"mil\" precisam ser alinhados antes de subtrair."),
        "Peça que a turma desenhe um quadrado de 1 km de lado dividido em metros e conte quantos quadradinhos de 1 m² cabem nele.",
        "A extensão mínima do gelo marinho do Ártico continua sendo monitorada por satélite todo mês de setembro e é um dos indicadores do aquecimento global.",
        recsp("151"),
        fontes("151")),
    "152": mc(
        "Segundo a Polícia Rodoviária Federal, os acidentes nas rodovias no carnaval caíram de 4 312 (2011) para 3 345 (2012). Quadro por estado (2011 → 2012):\n\n- Santa Catarina: 388 → 395\n- Rio de Janeiro: 378 → 302\n- Pernambuco: 178 → 129\n- Pará: 107 → 78\n- Mato Grosso: 71 → 85\n\nA pergunta: que estado teve a maior **queda percentual** no número de acidentes?",
        "Queda percentual = (antes − depois) ÷ antes:\n\n- Rio de Janeiro: 76 ÷ 378 ≈ 20,1%\n- **Pernambuco: 49 ÷ 178 ≈ 27,5%**\n- Pará: 29 ÷ 107 ≈ 27,1%\n- Santa Catarina e Mato Grosso **aumentaram**.\n\nA maior queda percentual é a de **Pernambuco**. Resposta **C**.",
        {"A": "Santa Catarina teve aumento (388 para 395), não queda.",
         "B": "O Rio de Janeiro teve a maior queda em número de acidentes (76), mas em porcentagem foi cerca de 20,1%.",
         "D": "O Pará caiu cerca de 27,1%, um pouco menos que Pernambuco (27,5%).",
         "E": "Mato Grosso teve aumento (71 para 85)."},
        "Qual estado teve mais acidentes a menos? E qual teve a maior queda em relação ao que tinha antes?",
        recs("152"),
        [cl(MAT, NUM, PCT, "Variação percentual"),
         cl(MAT, EST, DADOS, "Leitura de quadro com dados de dois anos")],
        prof("152",
             "calcular e comparar variações percentuais.",
             "dois estados (SC e MT) são eliminados de cara, pois aumentaram.",
             "B atrai pela maior queda absoluta; D exige conta cuidadosa, pois fica muito perto de Pernambuco (27,1% contra 27,5%)."),
        "Peça que a turma calcule a queda absoluta e a percentual de cada estado e discuta por que os rankings são diferentes.",
        "A Polícia Rodoviária Federal continua divulgando balanços de acidentes nos feriados, como carnaval e fim de ano.",
        recsp("152"),
        fontes("152")),
    "153": mc(
        "Hotéis de uma cidade turística deram descontos nas diárias em abril de 2011 e compararam a ocupação com abril de 2010:\n\n- Hotel 1: desconto de 10%; ocupação de 70% para 80%\n- Hotel 2: desconto de 15%; de 60% para 100%\n- Hotel 3: desconto de 20%; de 10% para 60%\n- Hotel 4: desconto de 25%; de 30% para 90%\n- Hotel 5: desconto de 30%; de 40% para 60%\n\nA pergunta: que hotel apresentou a maior diferença na **taxa de arrecadação** de 2010 para 2011?",
        "A arrecadação é proporcional a **diária × ocupação**. Tomando a diária cheia como 1 (100%):\n\n- Hotel 1: 0,90 × 80 = 72 (antes 70) → **+2**\n- Hotel 2: 0,85 × 100 = 85 (antes 60) → **+25**\n- **Hotel 3: 0,80 × 60 = 48 (antes 10) → +38**\n- Hotel 4: 0,75 × 90 = 67,5 (antes 30) → **+37,5**\n- Hotel 5: 0,70 × 60 = 42 (antes 40) → **+2**\n\nA maior diferença é a do **hotel 3**: 38 pontos percentuais. Resposta **C**.",
        {"A": "A maior ocupação antes dos descontos não garante maior aumento; o hotel 1 cresceu só 2 pontos.",
         "B": "O hotel 2 chegou a 100% de ocupação, mas com desconto sua arrecadação subiu 25 pontos.",
         "D": "O hotel 4 subiu 37,5 pontos, muito perto, mas um pouco menos que o hotel 3 (38).",
         "E": "Dar o maior desconto não garante o maior aumento; o hotel 5 subiu só 2 pontos."},
        "Se a diária cai 20% e a ocupação vai de 10% para 60%, quanto o hotel arrecada em relação ao que arrecadaria cheio?",
        recs("153"),
        [cl(MAT, NUM, PCT, "Desconto e variação de arrecadação"),
         cl(MAT, NUM, RP, "Produto de taxas: diária × ocupação")],
        prof("153",
             "combinar desconto e taxa de ocupação para comparar arrecadações.",
             "a conta (diária com desconto × ocupação) é a mesma para os cinco hotéis.",
             "o hotel 4 (37,5) fica muito perto do 3 (38). A alternativa C fala em \"aumento de 38%\", mas são 38 pontos percentuais (de 10 para 48, um aumento relativo de 380%). O enunciado também diz \"três hotéis\", embora liste cinco."),
        "Peça que a turma calcule a arrecadação de um hotel com 100 quartos e diária de R$ 200,00 nos dois anos, para ver os números em reais.",
        "Hotéis e companhias aéreas usam preços dinâmicos: mudam o valor da diária ou da passagem conforme a procura, buscando a maior arrecadação.",
        recsp("153"),
        fontes("153")),
    "154": mc(
        "Num jogo, um jogador desenha parte de uma forma e dá uma dica para o outro completar. Alberto desenhou **um pentágono** e disse: \"a forma em que pensei é a **planificação de um prisma reto**\".\n\nA pergunta: com que figuras Dora completou o desenho?",
        "Um prisma reto de base pentagonal tem **2 bases** (dois pentágonos) e **5 faces laterais** retangulares (uma para cada lado da base). Alberto já desenhou um pentágono; falta **um pentágono e cinco retângulos**. Resposta **C**.",
        {"A": "Um só retângulo não forma as faces laterais; são cinco, uma para cada lado do pentágono.",
         "B": "Quatro retângulos deixariam um lado da base sem face lateral.",
         "D": "Faltaria um retângulo; e com dois pentágonos novos o prisma teria três bases.",
         "E": "Dois pentágonos e cinco retângulos é a planificação inteira; um pentágono Alberto já desenhou."},
        "Quantas bases tem um prisma? Quantas faces laterais tem um prisma cuja base tem 5 lados?",
        recs("154"),
        [cl(MAT, GEO, FIG, "Prisma pentagonal e sua planificação"),
         cl(MAT, GEO, VOL, "Faces, bases e faces laterais de um prisma")],
        prof("154",
             "identificar as faces de um prisma reto a partir da base.",
             "o pentágono desenhado mostra o número de lados da base.",
             "E atrai quem esquece que um pentágono já está desenhado."),
        "Peça que a turma desenhe e recorte a planificação de um prisma pentagonal e monte o sólido.",
        "Embalagens de presente e caixas de chocolate em forma de prisma são feitas a partir de planificações recortadas em papelão.",
        recsp("154"),
        fontes("154")),
    "155": mc(
        "Um estudo em cidades brasileiras analisou dados de **3 580 pessoas** com diabetes, entre 2008 e 2010, e concluiu que apenas **15%** dos diabéticos do país fazem bom controle da doença.\n\nA pergunta: entre os participantes da pesquisa, quantas pessoas fazem bom controle do diabetes?",
        "15% de 3 580 = 0,15 × 3 580 = **537**. Resposta **D**.",
        {"A": SEMORIGEM,
         "B": "Cerca de 53 (53,7) é 1,5% de 3 580, e não 15%.",
         "C": "Cerca de 239 (238,7) é 3 580 ÷ 15, que divide pelo número da porcentagem em vez de calcular 15%.",
         "E": "1 074 é 30% de 3 580, o dobro da resposta."},
        "Quanto é 10% de 3 580? E 5%? Some os dois.",
        recs("155"),
        [cl(MAT, NUM, PCT, "Porcentagem de um total"),
         cl(MAT, EST, DADOS, "Interpretação de dado de pesquisa")],
        prof("155",
             "calcular uma porcentagem de um total.",
             "a conta é direta (10% + 5%).",
             "C atrai quem divide por 15 em vez de multiplicar por 0,15."),
        "Peça que a turma calcule 15% de outros totais usando a decomposição 10% + 5%, sem calculadora.",
        "O diabetes segue entre as doenças crônicas mais comuns no Brasil, e o SUS distribui medicamentos e insulina para o tratamento.",
        recsp("155"),
        fontes("155")),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém (COP 30), 2º dia (caderno 7, azul): fichas das questões 141 a 150."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = "Conhecimentos numéricos", "Conhecimentos geométricos", "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-2-questao-{n}"

for n in range(141, 151):
    novo(f"mem{n}", f"Resolução da questão {n} do ENEM 2025 Belém (caderno azul)", MEM.format(n=n), "comentario")
W = "https://pt.wikipedia.org/wiki/"
novo("cilindro", "Cilindro circular reto", W + "Cilindro_circular_reto", "wikipedia")
novo("esfera", "Esfera", W + "Esfera", "wikipedia")
novo("calota", "Calota esférica", W + "Calota_esf%C3%A9rica", "wikipedia")
novo("media_arit", "Média aritmética", W + "M%C3%A9dia_aritm%C3%A9tica", "wikipedia")
novo("cresc_exp", "Crescimento exponencial", W + "Crescimento_exponencial", "wikipedia")
novo("ponto_percentual", "Ponto percentual", W + "Ponto_percentual", "wikipedia")
novo("arco", "Arco (matemática)", W + "Arco_(matem%C3%A1tica)", "wikipedia")
novo("comp_circ", "Comprimento da circunferência", W + "Comprimento_da_circunfer%C3%AAncia", "wikipedia")
novo("grafico_linha", "Gráfico de linha", W + "Gr%C3%A1fico_de_linha", "wikipedia")
novo("escala", "Escala (medidas)", W + "Escala_(medidas)", "wikipedia")
novo("semelhanca", "Semelhança (geometria)", W + "Semelhan%C3%A7a_(geometria)", "wikipedia")
novo("rapidez", "Rapidez (velocidade escalar média)", W + "Rapidez", "wikipedia")
novo("media_harm", "Média harmônica", W + "M%C3%A9dia_harm%C3%B4nica", "wikipedia")

F = {
    "141": mc(
        "Um vendedor comprou gás hélio. O recipiente é um **cilindro** de **40 cm de diâmetro** (raio 20 cm) e **1 m (100 cm) de altura**. O gás, em condições normais, ocupa **12 vezes** o volume do recipiente. Os balões são **esferas de 30 cm de diâmetro** (raio 15 cm) e vêm em **pacotes de 5**.\n\nA pergunta: qual é o número mínimo de pacotes para usar todo o gás?",
        "**1. Volume do recipiente:** V = π · 20² · 100 = **40.000π cm³**.\n\n**2. Volume de gás:** 12 × 40.000π = **480.000π cm³**.\n\n**3. Volume de um balão:** (4/3) · π · 15³ = (4/3) · π · 3.375 = **4.500π cm³**.\n\n**4. Número de balões:** 480.000π ÷ 4.500π ≈ **106,7**. Com 106 balões sobra gás; para usar todo o gás são necessários **107 balões**.\n\n**5. Pacotes:** 107 ÷ 5 = 21,4 → como só se compram pacotes fechados, são **22 pacotes**. Resposta **C**.",
        {"A": "11 pacotes dariam só 55 balões; é cerca de metade do necessário, como se o volume de gás tivesse sido calculado pela metade.",
         "B": "12 pacotes (60 balões) também ficam muito abaixo dos 107 balões necessários.",
         "D": "24 pacotes (120 balões) são mais que o necessário; o problema pede o número **mínimo**.",
         "E": "25 pacotes (125 balões) também passam do necessário."},
        "Dois cuidados: use o **raio** (metade do diâmetro) nas fórmulas e, no fim, **arredonde para cima** quando só se pode comprar unidades inteiras.",
        [rec("esfera", "correta"), rec("cilindro", "enunciado"), rec("mem141", "analise", "Memorize Vestibular")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Volume do cilindro e da esfera; quantos balões cabem no gás"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Arredondamento para cima na divisão em pacotes")],
        "**Objetivo:** calcular volumes de cilindro e esfera e interpretar o resultado de uma divisão num contexto de compra.\n\n**O que facilita:** os números se simplificam bem (o π cancela).\n\n**O que dificulta:** são várias etapas (diâmetro → raio, unidades em cm, fator 12, divisão, arredondamento duplo). O enunciado é longo e há quem pare em 21 pacotes, arredondando para baixo, ou erre o raio. O INEP classificou a questão como dificílima.\n\n**Dados do INEP:** habilidade H9; dificílima.",
        "Peça que os alunos refaçam o problema com outros tamanhos de balão e discutam: quando se arredonda para cima e quando para baixo? (Ônibus para levar alunos, caixas para guardar objetos, quantos bolos dá para fazer com a farinha disponível.)",
        "O hélio é um recurso não renovável e cada vez mais caro; ele é usado em balões, mas também em aparelhos de ressonância magnética e em pesquisas científicas.",
        recp("esfera", "cilindro")),
    "142": mc(
        "Um rapaz vai rodar **60.000 km** em um ano com gasolina a **R$ 5,00/L**. O quadro mostra, para cinco carros, o **rendimento (km/L)** e o **custo anual de manutenção**:\n- I: 10 km/L; R$ 22.000\n- II: 12 km/L; R$ 16.000\n- III: 15 km/L; R$ 18.000\n- IV: 15 km/L; R$ 19.000\n- V: 20 km/L; R$ 24.500\n\nA pergunta: qual carro dá a **menor despesa total** (combustível + manutenção)?",
        "Para cada carro: litros = 60.000 ÷ rendimento; combustível = litros × 5; total = combustível + manutenção.\n\n- **I:** 6.000 L → R$ 30.000 + 22.000 = **R$ 52.000**\n- **II:** 5.000 L → R$ 25.000 + 16.000 = **R$ 41.000**\n- **III:** 4.000 L → R$ 20.000 + 18.000 = **R$ 38.000**\n- **IV:** 4.000 L → R$ 20.000 + 19.000 = **R$ 39.000**\n- **V:** 3.000 L → R$ 15.000 + 24.500 = **R$ 39.500**\n\nO menor é o **III**. Resposta **C**.",
        {"A": "O carro I tem o pior rendimento e a segunda maior manutenção: é o mais caro (R$ 52.000).",
         "B": "O II tem a menor manutenção, mas gasta muito combustível: total de R$ 41.000.",
         "D": "O IV tem o mesmo rendimento do III, mas manutenção R$ 1.000 maior.",
         "E": "O V tem o melhor rendimento, mas a manutenção alta faz o total (R$ 39.500) passar o do III."},
        "Não escolha pelo **melhor item isolado** (maior km/L ou menor manutenção): some **tudo** que entra na despesa e compare os totais.",
        [rec("mem142", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "razões e proporções", "Rendimento em km/L e consumo de combustível"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de custos totais")],
        "**Objetivo:** calcular e comparar custos totais combinando razão (km/L) e soma de despesas.\n\n**O que facilita:** as divisões são exatas.\n\n**O que dificulta:** há duas armadilhas \"intuitivas\": escolher o carro mais econômico (V) ou o de menor manutenção (II). Os totais de III, IV e V são próximos, o que exige atenção nas contas.\n\n**Dados do INEP:** habilidade H26; fácil.",
        "Peça que os alunos pesquisem o rendimento de dois carros reais e calculem a despesa anual de combustível para a quilometragem da família. Discuta também o custo da compra e da revenda, que a questão deixa de fora.",
        "Programas de etiquetagem de veículos informam o consumo dos carros vendidos no Brasil, o que ajuda o consumidor a fazer esse tipo de comparação.",
        recp("mem142")),
    "143": mc(
        "Um jogo tem quatro personagens com níveis (0 a 10) em cinco habilidades. Para avançar, é preciso um personagem com **média das habilidades igual ou maior que 6**:\n- I: 10, 8, 7, 3, 4\n- II: 3, 6, 10, 6, 4\n- III: 5, 5, 5, 6, 9\n- IV: 7, 7, 7, 7, 1\n\nA pergunta: quais personagens servem?",
        "Média = soma ÷ 5.\n- **I:** 10 + 8 + 7 + 3 + 4 = 32 → 32 ÷ 5 = **6,4** ✔\n- **II:** 3 + 6 + 10 + 6 + 4 = 29 → **5,8** ✘\n- **III:** 5 + 5 + 5 + 6 + 9 = 30 → **6,0** ✔ (igual a 6 vale)\n- **IV:** 7 + 7 + 7 + 7 + 1 = 29 → **5,8** ✘\n\nServem **I e III**. Resposta **B**.",
        {"A": "O II tem média 5,8, abaixo de 6; o nível 10 em Poder engana.",
         "C": "O IV tem quatro notas 7, mas o 1 em Sabedoria derruba a média para 5,8.",
         "D": "II e IV ficam com média 5,8.",
         "E": "Só dois personagens atingem a média mínima."},
        "Média sempre pela **soma**: valores altos ou baixos isolados enganam. E atenção a \"igual ou superior\": média exatamente 6 também vale.",
        [rec("media_arit", "correta"), rec("mem143", "analise", "Memorize Vestibular")],
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média aritmética de cinco valores e comparação com um mínimo")],
        "**Objetivo:** calcular médias aritméticas e compará-las com um valor de referência.\n\n**O que facilita:** contas pequenas.\n\n**O que dificulta:** quase nada; o personagem III, com média exatamente 6, testa a leitura de \"igual ou superior\".\n\n**Dados do INEP:** habilidade H29; facílima.",
        "Use as próprias notas dos alunos (ou de um time de futebol num campeonato) para calcular médias e discutir como um valor muito baixo puxa a média para baixo. Compare com a mediana.",
        "Jogos eletrônicos usam médias e outras estatísticas para equilibrar personagens; muitos alunos já fazem esse tipo de comparação ao escolher um personagem.",
        recp("media_arit")),
    "144": mc(
        "A prefeitura dá descontos na conta de água conforme o consumo C (em litros), com faixas de I (29.000 a 30.000 L) até V (menos de 24.000 L); acima de 30.000 L não há desconto. Um consumidor:\n- no **1º mês** não teve desconto; se consumisse **40% a menos**, chegaria exatamente a **30.000 L**;\n- no **2º mês**, reduziu **20%** em relação ao 1º;\n- no **3º mês**, reduziu **30%** em relação ao 2º.\n\nA pergunta: que tipo de desconto ele recebe no 3º mês?",
        "**1. Consumo do 1º mês:** 40% a menos = 60% do consumo. 0,6 · C₁ = 30.000 → **C₁ = 50.000 L**.\n\n**2. 2º mês:** 20% a menos → 0,8 × 50.000 = **40.000 L**.\n\n**3. 3º mês:** 30% a menos que o 2º → 0,7 × 40.000 = **28.000 L**.\n\n**4. Faixa:** 27.500 ≤ 28.000 < 29.000 → desconto **tipo II**. Resposta **B**.",
        {"A": "O tipo I exige consumo entre 29.000 e 30.000 L; 28.000 L fica abaixo.",
         "C": "O tipo III vai até 27.500 L (sem incluir); 28.000 L está acima.",
         "D": "Quem soma as reduções (20% + 30% = 50%) calcula 25.000 L e cai no tipo IV. Mas a segunda redução incide sobre o consumo do 2º mês, e não sobre o do 1º.",
         "E": "O tipo V exige menos de 24.000 L."},
        "Reduções sucessivas **não se somam**: multiplique os fatores (0,8 × 0,7 = 0,56, ou seja, 44% de redução total, e não 50%).",
        [rec("ponto_percentual", "dica"), rec("mem144", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "porcentagem e juros", "Reduções percentuais sucessivas e valor inicial a partir de uma porcentagem"),
         cl(MAT, NUM, "desigualdades", "Enquadramento do consumo em faixas")],
        "**Objetivo:** aplicar porcentagens sucessivas e enquadrar o resultado em intervalos.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** encontrar o consumo inicial a partir de \"40% a menos\" (é preciso dividir 30.000 por 0,6) e não somar as reduções de 20% e 30% (erro que leva a D). Também é preciso ler com cuidado os sinais ≤ e < das faixas.\n\n**Dados do INEP:** habilidade H4; difícil.",
        "Proponha que os alunos verifiquem, com o valor de 100, a diferença entre \"desconto de 20% e depois 30%\" e \"desconto de 50%\". Depois, discutam se a ordem das reduções muda o resultado.",
        "Tarifas por faixa de consumo são usadas por companhias de água e energia para incentivar a economia; em períodos de crise hídrica, algumas cidades criaram bônus para quem reduzisse o consumo.",
        recp("ponto_percentual")),
    "145": mc(
        "O número de estrangeiros com carteira assinada no Brasil passou de **80.000 (2011)** para **96.000 (2012)** e para **120.000 (2013)**. Estimou-se que, de 2013 para 2014 e de 2014 para 2015, o aumento percentual seria a **média** dos dois aumentos anteriores.\n\nA pergunta: quantos eram em 2015?",
        "**1. Aumentos anteriores:**\n- 2011 → 2012: 96.000 ÷ 80.000 = 1,20 → **20%**;\n- 2012 → 2013: 120.000 ÷ 96.000 = 1,25 → **25%**.\n\n**2. Média:** (20% + 25%) ÷ 2 = **22,5%** ao ano.\n\n**3. Dois aumentos sucessivos de 22,5%:**\n- 2014: 120.000 × 1,225 = **147.000**;\n- 2015: 147.000 × 1,225 = **180.075**.\n\nResposta **D**.",
        {"A": "147.000 é o valor de **2014**; faltou aplicar o aumento de 2014 para 2015.",
         "B": "174.000 sai de somar os dois aumentos (22,5% + 22,5% = 45%) sobre 120.000. Mas o segundo aumento incide sobre o valor de 2014, não sobre o de 2013.",
         "C": "180.000 corresponde a um aumento total de 50% sobre 120.000 (o mesmo que repetir os aumentos antigos: 120.000 × 1,25 × 1,2). A estimativa manda usar a média, 22,5%, nos dois anos.",
         "E": "228.000 está muito acima; não corresponde a dois aumentos de 22,5%."},
        "Aumentos percentuais sucessivos: **multiplique** pelo fator (1 + taxa) uma vez para cada período.",
        [rec("cresc_exp", "correta"), rec("mem145", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "porcentagem e juros", "Taxa percentual de aumento e aumentos sucessivos"),
         cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média de duas taxas percentuais")],
        "**Objetivo:** calcular taxas de crescimento, sua média e aplicá-las de forma sucessiva.\n\n**O que facilita:** as razões 96/80 e 120/96 dão números exatos.\n\n**O que dificulta:** a diferença entre 180.000 (C) e 180.075 (D) só aparece para quem faz a multiplicação sucessiva com cuidado; somar as taxas leva a B.\n\n**Dados do INEP:** habilidade H24; difícil.",
        "Compare na lousa: aplicar 22,5% duas vezes × aplicar 45% uma vez. Mostre que a diferença (o \"juro sobre juro\") é 22,5% de 22,5% = 0,050625, ou 5,0625% de 120.000 = 6.075.",
        "A imigração para o Brasil cresceu na década de 2010 com a chegada de haitianos e, depois, de venezuelanos; o mercado formal de trabalho é um dos indicadores usados para acompanhar a integração desses trabalhadores.",
        recp("cresc_exp")),
    "146": mc(
        "Um ciclista deu **duas voltas** numa pista formada por **três retas** (560 m, 800 m e 370 m) e **cinco arcos de circunferência**: um arco de **90° com raio 90 m** e quatro arcos de **raio 260 m** com ângulos de **150°, 80°, 100° e 60°**. Use π = 3.\n\nA pergunta: que distância ele percorreu?",
        "Comprimento de um arco: (ângulo ÷ 360°) × 2πr.\n\n**1. Arco de 90°, raio 90 m:** (90/360) × 2 × 3 × 90 = 0,25 × 540 = **135 m**.\n\n**2. Arcos de raio 260 m:** os ângulos somam 150 + 80 + 100 + 60 = **390°**. Comprimento: (390/360) × 2 × 3 × 260 = (390/360) × 1.560 = **1.690 m**.\n\n**3. Retas:** 560 + 800 + 370 = **1.730 m**.\n\n**4. Uma volta:** 135 + 1.690 + 1.730 = **3.555 m**.\n\n**5. Duas voltas:** 2 × 3.555 = **7.110 m**. Resposta **B**.",
        {"A": "7.620 m aparece quando se usa o raio de 260 m também no arco de 90° (que tem raio 90 m).",
         "C": "5.540 m não corresponde às duas voltas da pista.",
         "D": "5.285 m não corresponde às duas voltas da pista.",
         "E": "4.900 m é menor até que uma volta e meia; faltam trechos na soma."},
        "Agrupe os arcos de **mesmo raio** e some seus ângulos antes de calcular: fica uma conta só. E confira no fim se a pergunta é sobre **uma** ou **duas** voltas.",
        [rec("arco", "correta"), rec("comp_circ", "dica"), rec("mem146", "analise", "Memorize Vestibular")],
        [cl(MAT, GEO, "circunferências", "Comprimento de arcos de circunferência pelo ângulo central"),
         cl(MAT, GEO, "comprimentos, áreas e volumes", "Perímetro de pista com retas e arcos")],
        "**Objetivo:** calcular comprimentos de arcos a partir do ângulo central e somar com segmentos retos.\n\n**O que facilita:** π = 3 e a possibilidade de somar os ângulos dos arcos de mesmo raio.\n\n**O que dificulta:** ler a figura (qual arco tem qual raio e ângulo; o arco de 80° é uma curva \"para dentro\", mas conta do mesmo jeito) e não esquecer que são duas voltas.\n\n**Dados do INEP:** habilidade H8; difícil.",
        "Desenhe a pista na quadra com giz e barbante, em escala, e peça que os alunos meçam os arcos com o barbante para conferir a fórmula.",
        "Circuitos de automobilismo e ciclovias usam curvas de raios diferentes: curvas fechadas (raio pequeno) exigem velocidade menor, o que liga a geometria à segurança no trânsito.",
        recp("arco", "comp_circ")),
    "147": mc(
        "O gráfico mostra os preços de dois produtos em datas de janeiro a julho de 2021.\n- **Produto 1:** 127 → 149 → **171** (2 fev) → **158** (14 fev) → 174 → 225 → 230 → 238 (2 maio) → **304** (16 maio) → 233 → 191 → 153.\n- **Produto 2:** 140 → 145 → 147 (2 fev) → 158 (14 fev) → 162 → 188 → 201 → **214** (2 maio) → **205** (16 maio) → 177 → 181 → 153.\n\nA pergunta: em que períodos **os dois** preços subiram ao mesmo tempo?",
        "Marque onde cada um sobe:\n- **Produto 1** sobe de 17/jan a 2/fev, **cai** de 2/fev a 14/fev, sobe de 14/fev a 16/maio, depois cai.\n- **Produto 2** sobe de 17/jan até 2/maio, **cai** de 2/maio a 16/maio, cai até 30/maio e sobe um pouco até 20/jun.\n\nOs dois sobem juntos de **17/jan a 2/fev** e de **14/fev a 2/maio**. Resposta **D**.",
        {"A": "Inclui o trecho de 2/fev a 14/fev, quando o Produto 1 **caiu** (171 → 158).",
         "B": "Inclui a queda do Produto 1 em fevereiro e a do Produto 2 entre 2/maio e 16/maio (214 → 205).",
         "C": "Inclui várias quedas dos dois produtos depois de maio.",
         "E": "Acerta o primeiro período, mas estende o segundo até 16/maio, quando o Produto 2 já estava caindo."},
        "Em gráficos com duas linhas, analise **cada linha separadamente** e depois procure a **interseção** dos períodos de subida.",
        [rec("grafico_linha", "correta"), rec("mem147", "analise", "Memorize Vestibular")],
        [cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de linhas: intervalos de crescimento simultâneo"),
         cl(MAT, ALG, "gráficos e funções", "Intervalos de crescimento e decrescimento")],
        "**Objetivo:** identificar intervalos de crescimento simultâneo em duas séries de um gráfico de linhas.\n\n**O que facilita:** o gráfico traz os valores em cada ponto.\n\n**O que dificulta:** a pequena queda do Produto 1 em fevereiro e a do Produto 2 em maio, ofuscadas pelo pico de 304, são fáceis de não ver (levam a A, B e E).\n\n**Dados do INEP:** habilidade H20; fácil.",
        "Dê o gráfico impresso e peça que os alunos pintem de verde os trechos de subida e de vermelho os de descida, em cada linha. A resposta aparece onde as duas linhas estão verdes.",
        "Gráficos de preços de produtos ao longo do tempo aparecem diariamente no noticiário econômico (inflação, combustíveis, alimentos); interpretar períodos de alta e de queda é uma habilidade útil para o consumidor.",
        recp("grafico_linha")),
    "148": mc(
        "Uma bola de basquete (esfera de **30 cm de diâmetro**, raio 15 cm) está numa caixa de **base quadrada** e **27 cm de altura**. A bola toca as **faces laterais** e o **fundo**; parte dela fica para fora. A tampa tem uma **abertura circular** que se ajusta perfeitamente à bola.\n\nA pergunta: qual é a área da tampa?",
        "**1. Lado da base:** a bola toca as quatro faces laterais, então o lado do quadrado é igual ao diâmetro: **30 cm**. Área do quadrado: **30²**.\n\n**2. Raio da abertura:** o centro da bola está a 15 cm do fundo. A tampa está a 27 cm, ou seja, **12 cm acima do centro**. A abertura é o círculo em que a esfera corta o plano da tampa. Pelo teorema de Pitágoras (raio da esfera, distância ao centro e raio do círculo):\n15² = 12² + a² → a² = 225 − 144 = 81 → **a = 9 cm**.\n\n**3. Área da tampa (quadrado menos o furo):** **30² − π · 9²**. Resposta **D**.",
        {"A": "π · 9² é só a área do **furo**, não da tampa.",
         "B": "π · 15² é a área de um círculo com o raio da **bola**; o furo é menor, porque a tampa não passa pelo centro.",
         "C": "Usa raio 3 para o furo, talvez a diferença 30 − 27; o raio do furo sai de Pitágoras, e vale 9.",
         "E": "Desconta um círculo de raio 15, como se a tampa cortasse a bola pelo meio; ela está 12 cm acima do centro."},
        "Plano cortando esfera: **raio da esfera² = distância ao centro² + raio do corte²**. Desenhe o corte lateral e ache o triângulo retângulo.",
        [rec("calota", "correta"), rec("esfera", "dica"), rec("mem148", "analise", "Memorize Vestibular")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Seção plana de esfera e área de quadrado com furo circular"),
         cl(MAT, GEO, "relações métricas nos triângulos", "Teorema de Pitágoras no corte da esfera")],
        "**Objetivo:** visualizar a interseção entre um plano e uma esfera e calcular a área resultante.\n\n**O que facilita:** as medidas formam o trio pitagórico 9-12-15.\n\n**O que dificulta:** perceber que a abertura **não** tem o raio da bola e montar o triângulo retângulo no espaço. Foi uma das questões mais difíceis da prova na escala do INEP.\n\n**Dados do INEP:** habilidade H12; dificílima.",
        "Corte uma laranja com uma faca a diferentes distâncias do centro e meça o raio do círculo de cada corte. Depois desenhe o corte lateral na lousa e mostre o triângulo retângulo.",
        "Embalagens de produtos esféricos (bolas, frutas, luminárias) usam esse tipo de encaixe; calcular o furo certo evita que o produto escorregue ou fique preso.",
        recp("calota", "esfera")),
    "149": mc(
        "O maior pneu do mundo tem **148 cm de largura** e **403 cm de diâmetro externo**. Uma miniatura proporcional tem pneu com **7,4 cm de largura**.\n\nA pergunta: qual é o diâmetro externo do pneu da miniatura?",
        "**1. Escala:** 7,4 ÷ 148 = **0,05** (a miniatura tem 5% do tamanho real, ou escala 1:20).\n\n**2. Diâmetro da miniatura:** 403 × 0,05 = **20,15 cm**. Resposta **D**.\n\n(Conferindo pela proporção: 7,4 / 148 = d / 403 → d = 403 × 7,4 / 148 = 20,15.)",
        {"A": "2,72 cm é a razão 403 ÷ 148 (diâmetro sobre largura do pneu real), não uma medida da miniatura.",
         "B": "4,29 cm não corresponde à escala; o diâmetro da miniatura precisa ser maior que a largura (7,4 cm), como no pneu real.",
         "C": "12,75 cm não mantém a proporção entre largura e diâmetro.",
         "E": "27,55 cm é maior do que o correto; não respeita a escala 1:20."},
        "Ache a **escala** com o par de medidas conhecidas (real e miniatura) e aplique a mesma escala em todas as outras medidas.",
        [rec("escala", "correta"), rec("semelhanca", "dica"), rec("mem149", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "razões e proporções", "Escala de miniatura e proporcionalidade entre medidas"),
         cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Escala 1:20 em modelo reduzido")],
        "**Objetivo:** usar proporcionalidade (escala) para obter uma medida de um modelo reduzido.\n\n**O que facilita:** a escala dá um número exato (0,05).\n\n**O que dificulta:** pouco; é preciso montar a proporção corretamente, sem inverter as razões.\n\n**Dados do INEP:** habilidade H16; fácil.",
        "Leve miniaturas de carros (escala impressa na caixa, como 1:43 ou 1:64) e peça que os alunos meçam e calculem o tamanho real. Compare com os dados de fábrica.",
        "Caminhões fora de estrada usados na mineração, como os do Pará e de Minas Gerais, têm pneus maiores que a altura de uma pessoa adulta.",
        recp("escala", "semelhanca")),
    "150": mc(
        "Há cinco caminhos entre dois pontos turísticos. O quadro mostra o **comprimento** de cada um e a **velocidade máxima** em cada parte:\n- I: 90 km; 50% a 100 km/h e 50% a 120 km/h\n- II: 90 km; 100% a 70 km/h\n- III: 100 km; 30% a 130 km/h e 70% a 90 km/h\n- IV: 80 km; 40% a 100 km/h e 60% a 90 km/h\n- V: 120 km; 100% a 120 km/h\n\nA pergunta: andando sempre na velocidade máxima, qual caminho leva **menos tempo**?",
        "Tempo = distância ÷ velocidade, trecho por trecho.\n- **I:** 45/100 + 45/120 = 0,45 + 0,375 = **0,825 h** (49,5 min)\n- **II:** 90/70 ≈ **1,286 h**\n- **III:** 30/130 + 70/90 ≈ 0,231 + 0,778 = **1,009 h**\n- **IV:** 32/100 + 48/90 ≈ 0,32 + 0,533 = **0,853 h** (cerca de 51 min)\n- **V:** 120/120 = **1 h**\n\nO menor tempo é o do caminho **I**. Resposta **A**.",
        {"B": "O II é curto (90 km), mas a velocidade de 70 km/h faz ele ser o mais demorado.",
         "C": "O III tem o trecho mais rápido (130 km/h), mas só em 30% de um caminho longo; total de cerca de 1 h.",
         "D": "O IV é o mais curto (80 km) e fica perto, mas leva cerca de 51 min, um pouco mais que o I.",
         "E": "O V tem velocidade alta o tempo todo, mas é o mais longo: 1 h."},
        "Não use a média simples das velocidades: calcule o **tempo de cada trecho** e some. Distâncias e velocidades diferentes mudam o resultado.",
        [rec("rapidez", "correta"), rec("media_harm", "dica"), rec("mem150", "analise", "Memorize Vestibular")],
        [cl(MAT, NUM, "relações de dependência entre grandezas", "Tempo = distância ÷ velocidade em trechos com velocidades diferentes"),
         cl(MAT, NUM, "porcentagem e juros", "Porcentagem de um percurso")],
        "**Objetivo:** comparar tempos de percurso compostos por trechos com velocidades diferentes.\n\n**O que facilita:** as frações de cada caminho são simples.\n\n**O que dificulta:** o caminho IV (o mais curto) e o I têm tempos próximos; quem escolhe só pela distância ou só pela velocidade erra. O cálculo com frações (45/120, 48/90) exige atenção.\n\n**Dados do INEP:** habilidade H17; dificuldade mediana.",
        "Use um aplicativo de mapas para comparar duas rotas reais entre dois pontos da cidade: uma mais curta e lenta, outra mais longa e rápida. Peça que os alunos calculem os tempos com os limites de velocidade de cada via.",
        "Aplicativos de navegação fazem exatamente esse cálculo, somando o tempo de cada trecho com base na velocidade permitida e no trânsito.",
        recp("rapidez", "media_harm")),
}

salvar(PROVA, F)

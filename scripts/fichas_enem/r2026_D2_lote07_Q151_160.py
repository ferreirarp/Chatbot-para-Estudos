#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 151 a 160.

A questão 159 foi anulada e está sem gabarito no banco; por instrução da coordenação,
não recebe ficha (ver relatório da sessão).
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D2_CD7"
MAT, FIS = "Matemática", "Física"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2026/dia-2-questao-{n}"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2026-dia-2/"
ASSP = "https://plataformaassaad.com.br/?p={p}"
MTX = "https://matrix.chapeudomago.com.br/enem/2026/regular/matematica/questao-{n}"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2026/enem-dia-2-15-11-2026-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2026"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2026/segundo-dia/"
TMM = "https://www.todamateria.com.br/gabarito-extraoficial-enem-2026-prova-de-matematica-questoes-comentadas/"
WP = "https://pt.wikipedia.org/wiki/"

novo("tm_mt", "Gabarito comentado de Matemática do ENEM 2026 (Toda Matéria)", TMM, "comentario")
for n in (154, 155):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (caderno azul)", MEM.format(n=n), "comentario")
for n in (151, 152, 160):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASS.format(n=n), "comentario")
for n, p in ((153, 86385), (156, 86388), (157, 86389)):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASSP.format(p=p), "comentario")
for n in (151, 153, 154, 158, 160):
    novo(f"mtx{n}", f"Resolução comentada da questão {n} (MaTRIx)", MTX.format(n=n), "comentario")
novo("pol155", "Resolução da questão 155 (caderno azul, Poliedro)", POL.format(n=155), "comentario")
novo("des152", "Questão 152 do caderno azul (Descomplica)", DES + "qual-a-quantidade-total-de-pizzas-que-jose-vendeu-nesse-saba/", "comentario")
novo("des153", "Questão 153 do caderno azul (Descomplica)", DES + "qual-deve-ser-a-distancia-d-em-centimetro-indicada-na-figura/", "comentario")
novo("des156", "Questão 156 do caderno azul (Descomplica)", DES + "a-caderneta-que-contem-os-dados-a-serem-escolhidos-pela-dire/", "comentario")
novo("des157", "Questão 157 do caderno azul (Descomplica)", DES + "o-valor-percentual-da-ctb-estimado-para-2026-obtido-por-essa/", "comentario")
novo("des158", "Questão 158 do caderno azul (Descomplica)", DES + "de-acordo-com-essa-classificacao-o-nivel-de-seguranca-desse/", "comentario")
novo("vw152", "Questão de matemática do ENEM 2026: pizzas, preços e sistema linear (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/questao-de-matematica-do-enem-2026-pizzas-precos-e-sistema-linear/amp/", "comentario")
novo("vw156", "ENEM 2026: resolução de média aritmética (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/enem-2026-2o-dia-matematica-resolucao-de-media-aritmetica/amp/", "comentario")
novo("circunferencia", "Circunferência (equação no plano cartesiano)", WP + "Circunfer%C3%AAncia", "wikipedia")
novo("sist_lin", "Sistema de equações lineares", WP + "Sistema_de_equa%C3%A7%C3%B5es_lineares", "wikipedia")
novo("bilhar", "Bilhar dinâmico (reflexões em uma mesa)", WP + "Bilhar_din%C3%A2mico", "wikipedia")
novo("reflexao", "Reflexão (física)", WP + "Reflex%C3%A3o_(f%C3%ADsica)", "wikipedia")
novo("cilindro", "Cilindro circular reto", WP + "Cilindro_circular_reto", "wikipedia")
novo("pitagoras", "Teorema de Pitágoras", WP + "Teorema_de_Pit%C3%A1goras", "wikipedia")
novo("semelhanca", "Semelhança (geometria)", WP + "Semelhan%C3%A7a_(geometria)", "wikipedia")
novo("media", "Média aritmética", WP + "M%C3%A9dia_aritm%C3%A9tica", "wikipedia")
novo("quadratica", "Função quadrática", WP + "Fun%C3%A7%C3%A3o_quadr%C3%A1tica", "wikipedia")
novo("parabola", "Parábola", WP + "Par%C3%A1bola", "wikipedia")
novo("juro", "Juro (juros simples e compostos)", WP + "Juro", "wikipedia")

F = {
    "151": mc(
        "Um jardim quadrado ABCD será trocado por um jardim **circular** que **contenha o quadrado** e tenha a **menor área possível**. No plano cartesiano (em metros), dois vértices **vizinhos** do quadrado são **C(7, 3)** e **D(5, 7)**.\n\nA pergunta: qual é a equação da circunferência do novo jardim?",
        "O menor círculo que contém um quadrado é o que **passa pelos quatro vértices** (circunscrito): o **centro** é o centro do quadrado e o **raio** vai do centro até um vértice.\n\n**1. Achar os outros vértices.** De C para D o vetor é (−2, +4). O lado perpendicular, de mesmo tamanho, apontando para A e B (para a esquerda e para baixo), é (−4, −2). Então A = D + (−4, −2) = **(1, 5)** e B = C + (−4, −2) = **(3, 1)**.\n\n**2. Centro:** ponto médio da diagonal AC: ((1 + 7)/2, (5 + 3)/2) = **(4, 4)**.\n\n**3. Raio²:** distância do centro a C: (7 − 4)² + (3 − 4)² = 9 + 1 = **10**.\n\n**4. Equação:** (x − 4)² + (y − 4)² = 10 → x² − 8x + 16 + y² − 8y + 16 − 10 = 0 → **x² + y² − 8x − 8y + 22 = 0**. Resposta **B**.",
        {"A": "x² + y² = 10 tem o raio certo, mas o **centro na origem** (0, 0), longe do jardim.",
         "C": "Corresponde ao centro (8, 6) com raio² = 10: centro errado (fora do quadrado).",
         "D": "Corresponde ao centro (6, 5), ponto médio de CD, com raio² = 5: é o círculo que tem **CD como diâmetro**, que não cobre o quadrado inteiro.",
         "E": "Tem centro (−4, −4), com os sinais trocados, e um termo com √10 que mistura raio e raio²."},
        "Menor círculo que contém um quadrado = **círculo circunscrito**: centro no cruzamento das diagonais, raio = metade da diagonal. Equação: (x − a)² + (y − b)² = r².",
        [rec("circunferencia", "correta"), rec("ass151", "analise", "Plataforma Assaad"), rec("mtx151", "D", "MaTRIx")],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "circunferências", "Equação da circunferência circunscrita a um quadrado"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Vértices de quadrado a partir de dois vértices consecutivos")],
        "**Objetivo:** determinar centro e raio de uma circunferência a partir de dados geométricos e escrever sua equação na forma geral.\n\n**O que facilita:** os números dão raio² inteiro (10).\n\n**O que dificulta:** é preciso perceber que C e D são **vizinhos** (não opostos) e construir os outros vértices com o vetor perpendicular. Quem usa CD como diâmetro cai na D.\n\n**Observação:** as justificativas de C e E são reconstruções a partir dos coeficientes.",
        "Desenhe o quadrado em papel quadriculado e peça que os alunos achem A e B \"andando\" na malha (2 para a esquerda e 4 para cima vira 4 para a esquerda e 2 para baixo). Depois trace o círculo com compasso e confira a equação.",
        "Projetos de paisagismo e de construção usam coordenadas para marcar pontos no terreno, hoje com GPS e softwares de desenho técnico.",
        recp("circunferencia"),
        (ASS.format(n=151), MTX.format(n=151))),
    "152": mc(
        "Uma padaria vende pizzas de calabresa (preço c) e de frango (preço f):\n- **Ana:** 6 de calabresa + 15 de frango = **R$ 780**;\n- **Carla:** 5 de calabresa + 8 de frango = **R$ 470**;\n- **José:** 4 de calabresa + um número desconhecido de frango = **R$ 520**.\n\nA pergunta: quantas pizzas José vendeu no total?",
        "**1. Sistema com Ana e Carla:**\n6c + 15f = 780 → dividindo por 3: **2c + 5f = 260**\n5c + 8f = 470\n\n**2. Eliminar c:** multiplique a 1ª por 5 e a 2ª por 2:\n10c + 25f = 1.300\n10c + 16f = 940\nSubtraindo: 9f = 360 → **f = 40**. Então 2c = 260 − 200 → **c = 30**.\n\n**3. José:** 4 × 30 = 120 reais de calabresa; faltam 520 − 120 = 400 reais de frango → 400 ÷ 40 = **10 pizzas de frango**.\n\n**4. Total:** 4 + 10 = **14**. Resposta **D**.",
        {"A": "4 é só o número de pizzas de calabresa de José.",
         "B": "5 não corresponde a nenhuma etapa correta do cálculo.",
         "C": "13 aparece com preços calculados errados (por exemplo, trocando c e f).",
         "E": "18 também vem de preços errados; com c = 30 e f = 40 o total é 14."},
        "Leia a pergunta: ela quer o **total** de pizzas de José (calabresa + frango), não só as de frango.",
        [rec("sist_lin", "correta"), rec("ass152", "analise", "Plataforma Assaad"), rec("vw152", "A", "Vestibulando Web"), rec("des152", "dica", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "paralelismo e perpendicularidade, sistemas de equações", "Sistema linear 2 × 2 com preços de produtos"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação do 1º grau para a quantidade desconhecida")],
        "**Objetivo:** montar e resolver um sistema linear e usar a solução numa nova equação.\n\n**O que facilita:** os preços dão números inteiros.\n\n**O que dificulta:** a conta da eliminação e a leitura final (total de pizzas). As justificativas de B, C e E são reconstruções prováveis.",
        "Peça que os alunos resolvam o sistema pelos dois métodos (substituição e adição) e comparem. Depois, que inventem um terceiro funcionário e verifiquem se os dados dele são compatíveis com os preços.",
        "Sistemas lineares estão por trás de planilhas de custos e de controle de estoque usadas por pequenos comércios.",
        recp("sist_lin"),
        (ASS.format(n=152), DES + "qual-a-quantidade-total-de-pizzas-que-jose-vendeu-nesse-saba/", "https://www.vestibulandoweb.com.br/questoes/questao-de-matematica-do-enem-2026-pizzas-precos-e-sistema-linear/amp/")),
    "153": mc(
        "Uma mesa de bilhar quadrada tem **206 cm** de lado (por dentro) e as bolas têm **3 cm de raio**. A bola **amarela** encosta na tabela de cima, a **103 cm** da tabela direita. A bola **branca** está na mesma vertical da amarela, **63 cm** mais abaixo. A branca vai bater em **três tabelas** (direita, de baixo e esquerda) e depois acertar a amarela, com ângulos de ida e volta iguais em cada batida.\n\nA pergunta: qual a distância **d** entre a tabela de baixo e o ponto onde a branca bate na tabela direita?",
        "**Ideia-chave:** trabalhe com o **centro** da bola. Como ela tem raio 3 cm, o centro nunca chega mais perto que 3 cm de uma tabela: ele se move num quadrado de 200 cm (de 3 a 203, medindo da borda).\n\n**Coordenadas (em cm, a partir do canto inferior esquerdo):** branca B(103, 143); amarela A(103, 203).\n\n**Reflexões:** num choque com ângulos iguais, a trajetória é uma reta se \"desdobrarmos\" a mesa refletindo o alvo em cada tabela (na ordem inversa): reflete-se A na tabela esquerda (x = 3) → (−97, 203); depois na de baixo (y = 3) → (−97, −197); depois na direita (x = 203) → (503, −197).\n\n**Reta de B até (503, −197):** inclinação = (−197 − 143) ÷ (503 − 103) = −340 ÷ 400 = **−0,85**. Até a tabela direita (x = 203) a bola anda 100 cm na horizontal e desce 0,85 × 100 = **85 cm**: altura do centro = 143 − 85 = **58 cm**.\n\nd = **58 cm**. Resposta **C**.",
        {"A": "40 cm não corresponde ao ponto de batida na tabela direita para essa trajetória.",
         "B": "55 cm aparece se o raio das bolas for ignorado em parte das medidas (usar a borda em vez do centro).",
         "D": "61 cm é 58 + 3: soma o raio da bola em vez de medir até o centro dela.",
         "E": "70 cm também vem de medidas trocadas ou do raio ignorado."},
        "Em problemas de reflexão (bilhar, espelhos), **desdobre** a figura: refletir o alvo transforma o caminho com rebatidas em uma **linha reta**.",
        [rec("bilhar", "dica"), rec("reflexao", "enunciado"), rec("ass153", "analise", "Plataforma Assaad"), rec("des153", "correta", "Descomplica"), rec("mtx153", "D", "MaTRIx")],
        [cl(MAT, "Conhecimentos geométricos", "congruência e semelhança de triângulos", "Trajetória de bilhar com reflexões e triângulos semelhantes"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "retas", "Inclinação de reta e reflexões no plano cartesiano"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Reflexão e refração", "Ângulo de incidência igual ao de reflexão")],
        "**Objetivo:** modelar uma trajetória com reflexões e calcular uma distância.\n\n**O que facilita:** os números são escolhidos para dar uma inclinação simples (0,85).\n\n**O que dificulta:** muito: interpretar a figura fora de escala, lembrar do raio das bolas (o centro se move num quadrado de 200 cm) e organizar as três reflexões. Também pode ser resolvida por semelhança de triângulos, trecho a trecho.\n\n**Observação:** as justificativas dos distratores são reconstruções prováveis.",
        "Monte uma \"mesa\" em papel e trace a trajetória com régua e transferidor. Depois mostre o truque do desdobramento com espelhos: o ponto refletido aparece \"atrás\" do espelho, alinhado com o observador.",
        "O mesmo raciocínio de reflexões é usado em óptica (periscópios, fibras), em acústica de salas e em jogos de computador que simulam colisões.",
        recp("bilhar", "reflexao"),
        (ASSP.format(p=86385), DES + "qual-deve-ser-a-distancia-d-em-centimetro-indicada-na-figura/", MTX.format(n=153))),
    "154": mc(
        "Um compartimento cilíndrico de foguete tem **raio 10 cm** e **altura 100 cm**. Ele será envolvido por uma **manta**, formando um cilindro maior de mesma altura. Há dois materiais:\n- **I:** espessura **1 cm**, R$ 26,00 a cada 1.000 cm³;\n- **II:** espessura **2 cm**, R$ 12,00 a cada 1.000 cm³.\n\nCom π = 3, qual material sai mais barato, e por quanto?",
        "O volume da manta é o **cilindro de fora menos o de dentro**: V = π(R² − r²)·h.\n\n**Material I** (R = 11 cm): V = 3 × (121 − 100) × 100 = **6.300 cm³** → 6,3 × 26 = **R$ 163,80**.\n\n**Material II** (R = 12 cm): V = 3 × (144 − 100) × 100 = **13.200 cm³** → 13,2 × 12 = **R$ 158,40**.\n\nO material II é mais barato, em 163,80 − 158,40 = **R$ 5,40**. Resposta **E**.",
        {"A": "Menor espessura não significa menor custo: o material I tem preço por volume mais que o dobro do II.",
         "B": "Inverte o resultado: o I custa **mais**, não menos.",
         "C": "A escolha está certa, mas o motivo não: o II também usa mais que o dobro do volume. É preciso fazer a conta completa.",
         "D": "R$ 2,00 aparece com volumes calculados de forma errada (por exemplo, multiplicando a área lateral pela espessura)."},
        "Volume de uma \"casca\" cilíndrica = π(R² − r²)·h. Compare **custos totais**, não só o preço unitário ou a espessura.",
        [rec("cilindro", "correta"), rec("mem154", "analise", "Memorize Vestibular"), rec("mtx154", "D", "MaTRIx")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume de casca cilíndrica e comparação de custos"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Preço por 1.000 cm³")],
        "**Objetivo:** calcular o volume entre dois cilindros e comparar custos.\n\n**O que facilita:** π = 3 e números redondos.\n\n**O que dificulta:** lembrar que o volume da manta é a **diferença** entre dois cilindros e que o material mais grosso gasta mais volume. As alternativas A e C oferecem justificativas \"de atalho\".\n\n**Observação:** a origem exata de D é uma reconstrução provável.",
        "Use dois copos de diâmetros diferentes, um dentro do outro, e peça que os alunos estimem e meçam (com água) o volume do espaço entre eles.",
        "Isolamento térmico de tubulações, caixas-d'água e equipamentos usa mantas cilíndricas; o cálculo de volume define a quantidade de material e o custo.",
        recp("cilindro"),
        (MEM.format(n=154), MTX.format(n=154))),
    "155": mc(
        "Um terreno tem um **triângulo retângulo** no meio e três canteiros **retangulares semelhantes**, um sobre cada lado do triângulo. O canteiro I fica na hipotenusa (maior lado **10 m**, área **80 m²**); o II fica num cateto (maior lado **8 m**); o III, no outro cateto.\n\nA pergunta: qual a diferença entre as áreas dos canteiros II e III?",
        "**1. Forma dos canteiros:** I tem lados 10 m e 80 ÷ 10 = **8 m**. Razão menor/maior = 0,8.\n\n**2. Canteiro II:** maior lado 8 m → menor lado 0,8 × 8 = 6,4 m → área = 8 × 6,4 = **51,2 m²**.\n\n**3. Outro cateto (Pitágoras):** 10² = 8² + x² → x = **6 m**.\n\n**4. Canteiro III:** maior lado 6 m → menor lado 4,8 m → área = 6 × 4,8 = **28,8 m²**.\n\n**5. Diferença:** 51,2 − 28,8 = **22,4 m²**. Resposta **D**.\n\n**Atalho:** em figuras semelhantes, a área é proporcional ao **quadrado** do lado: 80 × (8/10)² = 51,2 e 80 × (6/10)² = 28,8. (E, como nos quadrados de Pitágoras, II + III = I.)",
        {"A": "16 aparece se a diferença for feita com razão linear (80 × 0,8 − 80 × 0,6) e não quadrática.",
         "B": "17,92 não corresponde ao cálculo correto das áreas semelhantes.",
         "C": "20 aparece de contas com lados trocados entre os canteiros.",
         "E": "28 = 8² − 6²: usa as áreas de **quadrados** sobre os catetos, ignorando que os canteiros são retângulos com razão 0,8."},
        "Em figuras **semelhantes**, áreas crescem com o **quadrado** da razão dos lados.",
        [rec("pitagoras", "correta"), rec("semelhanca", "dica"), rec("mem155", "analise", "Memorize Vestibular"), rec("pol155", "E", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "relações métricas nos triângulos", "Teorema de Pitágoras com figuras semelhantes sobre os lados"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Razão entre áreas de retângulos semelhantes")],
        "**Objetivo:** aplicar Pitágoras e semelhança para calcular áreas.\n\n**O que facilita:** o triângulo 6-8-10 é conhecido.\n\n**O que dificulta:** perceber que os retângulos são semelhantes (mesma razão entre lados) e que a área varia com o quadrado da razão. As justificativas de A, B e C são reconstruções prováveis.",
        "Mostre a generalização do teorema de Pitágoras: sobre os lados de um triângulo retângulo, qualquer trio de figuras semelhantes (quadrados, semicírculos, retângulos) satisfaz área da hipotenusa = soma das áreas dos catetos.",
        "Agricultores e arquitetos usam proporções e Pitágoras para dividir terrenos e marcar ângulos retos no campo (o \"truque\" da corda com 3, 4 e 5 nós).",
        recp("pitagoras", "semelhanca"),
        (MEM.format(n=155), POL.format(n=155))),
    "156": mc(
        "Cinco crianças receberam estas doses de vacina nos quatro primeiros semestres de vida:\n- I: 10, 5, 5, 5;\n- II: 12, 3, 5, 5;\n- III: 13, 4, 5, 4;\n- IV: 11, 5, 5, 3;\n- V: 13, 3, 7, 3.\n\nA diretora vai mostrar a caderneta com a **menor média semestral**. Qual é?",
        "Todas as crianças têm 4 semestres, então a menor média é a do **menor total**:\n- I: 10 + 5 + 5 + 5 = **25**;\n- II: 12 + 3 + 5 + 5 = **25**;\n- III: 13 + 4 + 5 + 4 = **26**;\n- IV: 11 + 5 + 5 + 3 = **24**;\n- V: 13 + 3 + 7 + 3 = **26**.\n\nMenor total: **IV** (média 24 ÷ 4 = 6). Resposta **D**.",
        {"A": "A criança I tem o **menor primeiro valor** (10), mas o total é 25, maior que o da IV.",
         "B": "A criança II tem o menor valor isolado (3) empatado com outras, mas total 25.",
         "C": "A criança III tem total 26.",
         "E": "A criança V tem um 3 em dois semestres, mas o total é 26, um dos maiores."},
        "Para comparar médias com o **mesmo número de dados**, basta comparar as **somas**.",
        [rec("media", "correta"), rec("ass156", "analise", "Plataforma Assaad"), rec("vw156", "A", "Vestibulando Web"), rec("des156", "E", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Comparação de médias aritméticas")],
        "**Objetivo:** calcular e comparar médias aritméticas.\n\n**O que facilita:** contas pequenas.\n\n**O que dificulta:** olhar só para o menor número isolado de cada caderneta em vez da média. O contexto (vacinação) é apenas cenário.",
        "Peça que os alunos tragam (sem identificação) quantas doses de vacina constam em suas cadernetas por faixa etária e calculem médias da turma.",
        "O Ministério da Saúde promove campanhas de atualização das cadernetas de vacinação de crianças e adolescentes; doses atrasadas são uma preocupação de saúde pública.",
        recp("media", "vacina"),
        (ASSP.format(p=86388), DES + "a-caderneta-que-contem-os-dados-a-serem-escolhidos-pela-dire/", "https://www.vestibulandoweb.com.br/questoes/enem-2026-2o-dia-matematica-resolucao-de-media-aritmetica/amp/")),
    "157": mc(
        "O gráfico mostra a **Carga Tributária Bruta** (CTB) de um país: t = 0 (2021) → **30,0%**; t = 1 (2022) → **31,5%**; t = 2 (2023) → **32,0%**. Uma agência supõe que a CTB segue uma **função quadrática** e estima o valor para **2026**.\n\nA pergunta: que valor ela obtém?",
        "**1. Função:** f(t) = at² + bt + c.\n- f(0) = 30 → **c = 30**;\n- f(1) = 31,5 → a + b = 1,5;\n- f(2) = 32 → 4a + 2b = 2 → 2a + b = 1.\n\nSubtraindo: a = −0,5 e b = 2. Então **f(t) = −0,5t² + 2t + 30**.\n\n**2. 2026 corresponde a t = 5:** f(5) = −0,5 × 25 + 2 × 5 + 30 = −12,5 + 10 + 30 = **27,5**. Resposta **B**.\n\nA parábola tem concavidade para baixo e vértice em t = 2: depois de 2023, a CTB estimada **cai**.",
        {"A": "25,5 não corresponde a f(5); pode vir de erro de sinal num dos coeficientes.",
         "C": "30,0 é f(4) (2025) ou o valor inicial: erro no t de 2026.",
         "D": "33,5 é uma extrapolação **linear** com os dois últimos pontos (+0,5 por ano): 32 + 3 × 0,5.",
         "E": "35,0 é uma extrapolação **linear** do primeiro ao último ponto (+1 por ano): 30 + 5."},
        "Três pontos definem uma parábola. Monte o sistema com f(0), f(1) e f(2), e confira o valor de t pedido (2026 → t = 5).",
        [rec("quadratica", "correta"), rec("ass157", "analise", "Plataforma Assaad"), rec("des157", "D", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função quadrática por três pontos e extrapolação"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de pontos de um gráfico")],
        "**Objetivo:** determinar uma função quadrática a partir de três pontos e calcular um valor futuro.\n\n**O que facilita:** c sai direto de f(0).\n\n**O que dificulta:** montar e resolver o sistema; e não usar extrapolação linear, que produz D e E. A justificativa de A é uma reconstrução provável.",
        "Mostre que três modelos diferentes (linear com dois pontos, linear com extremos, quadrático) dão previsões muito diferentes para 2026. Discuta os riscos de extrapolar dados para longe.",
        "A carga tributária brasileira é acompanhada pelo Tesouro e pela Receita; previsões econômicas usam modelos, e a escolha do modelo muda bastante o resultado.",
        recp("quadratica"),
        (ASSP.format(p=86389), DES + "o-valor-percentual-da-ctb-estimado-para-2026-obtido-por-essa/")),
    "158": mc(
        "A trajetória de um sinalizador é **y = −0,24x² + 4,8x** (em metros), lançado da origem. Medem-se:\n- **D₁:** distância da origem ao **ponto mais alto**;\n- **D₂:** distância da origem ao **ponto de explosão**, que ocorre em **x = k = 15**.\n\nA tabela dá o nível de segurança: nível 4 se **D₁ ≥ 25** e **23 ≤ D₂ < 25**; nível 5 se D₁ ≥ 25 e D₂ ≥ 25; etc. Qual o nível desse sinalizador?",
        "**1. Vértice:** x = −b ÷ 2a = −4,8 ÷ (−0,48) = **10**; y = −0,24 × 100 + 4,8 × 10 = −24 + 48 = **24**. Ponto (10, 24).\n\n**D₁** = √(10² + 24²) = √(100 + 576) = √676 = **26 m** → D₁ ≥ 25.\n\n**2. Explosão (x = 15):** y = −0,24 × 225 + 4,8 × 15 = −54 + 72 = **18**. Ponto (15, 18).\n\n**D₂** = √(15² + 18²) = √(225 + 324) = √549 ≈ **23,4 m** → 23 ≤ D₂ < 25.\n\nPela tabela: **nível 4**. Resposta **D**.",
        {"A": "Nível 1 exigiria D₁ < 23; mas D₁ = 26.",
         "B": "Nível 2 exigiria D₁ entre 23 e 25; D₁ é 26.",
         "C": "Nível 3 também exige D₁ < 25. Quem marca 3 pode ter usado só a altura (24) como D₁, esquecendo a distância horizontal.",
         "E": "Nível 5 exigiria D₂ ≥ 25; mas D₂ ≈ 23,4. Usar só o x da explosão (15) ou somar coordenadas leva a erro."},
        "D₁ e D₂ são **distâncias entre pontos** (Pitágoras), não a altura nem o x. Ache as coordenadas de cada ponto primeiro.",
        [rec("parabola", "correta"), rec("pitagoras", "dica"), rec("mtx158", "analise", "MaTRIx"), rec("des158", "C", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Vértice da parábola de uma trajetória"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Distância entre pontos"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela de critérios")],
        "**Objetivo:** calcular vértice e ponto de uma parábola, distâncias no plano e aplicar critérios de uma tabela.\n\n**O que facilita:** √676 = 26 é exata.\n\n**O que dificulta:** a cadeia de etapas e a raiz não exata de 549 (basta saber que está entre 23² = 529 e 25² = 625). As justificativas dos distratores são reconstruções prováveis.",
        "Peça que os alunos plotem a parábola em papel milimetrado ou num software de gráficos e meçam D₁ e D₂ com régua, comparando com o cálculo.",
        "Testes de segurança de fogos de artifício e sinalizadores definem distâncias mínimas para o público; trajetórias parabólicas são o modelo básico desses cálculos.",
        recp("parabola", "pitagoras"),
        (MTX.format(n=158), DES + "de-acordo-com-essa-classificacao-o-nivel-de-seguranca-desse/")),
    "160": mc(
        "Marcos tem uma aplicação que rende **1% ao mês** (juros compostos). Quando o saldo chegar a **R$ 90.000**, ele compra um carro, com duas opções:\n- **à vista:** R$ 89.000 no ato;\n- **parcelado:** 3 parcelas de R$ 30.000, a 1ª no ato.\n\nEle escolhe a opção que deixa o **maior saldo 2 meses após a compra**. Qual é esse saldo?",
        "**À vista:** sobra 90.000 − 89.000 = **1.000**. Depois de 2 meses: 1.000 × 1,01² = 1.000 × 1,0201 = **R$ 1.020,10**.\n\n**Parcelado:**\n- no ato: 90.000 − 30.000 = 60.000;\n- após 1 mês: 60.000 × 1,01 = 60.600; paga 30.000 → **30.600**;\n- após 2 meses: 30.600 × 1,01 = 30.906; paga 30.000 → **R$ 906,00**.\n\nComo 1.020,10 > 906, ele paga à vista, e o saldo é **R$ 1.020,10**. Resposta **C**.",
        {"A": "R$ 1.000,00 é o saldo **logo após** a compra à vista, sem os 2 meses de rendimento.",
         "B": "R$ 1.010,00 é o saldo após apenas 1 mês, ou com juros simples errados.",
         "D": "R$ 1.509,00 não corresponde a nenhuma das opções calculadas corretamente.",
         "E": "R$ 1.824,09 vem de calcular o parcelado com erro (por exemplo, rendendo juros sobre valores já pagos)."},
        "Em comparações de pagamento, simule **mês a mês**: rende, paga, rende, paga. E compare tudo **na mesma data**.",
        [rec("juro", "correta"), rec("ass160", "analise", "Plataforma Assaad"), rec("mtx160", "B", "MaTRIx")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Juros compostos e comparação de formas de pagamento")],
        "**Objetivo:** comparar pagamento à vista e parcelado com uma aplicação rendendo juros compostos.\n\n**O que facilita:** 1% ao mês dá contas simples.\n\n**O que dificulta:** a ordem das operações no parcelado (render antes de pagar) e comparar na mesma data. As justificativas de D e E são reconstruções prováveis.",
        "Peça que os alunos descubram a taxa de rendimento a partir da qual o parcelado passaria a valer mais a pena. É uma boa introdução à ideia de valor do dinheiro no tempo.",
        "Comparar desconto à vista com parcelamento \"sem juros\" é uma decisão comum de consumo; a educação financeira na escola trata exatamente disso.",
        recp("juro"),
        (ASS.format(n=160), MTX.format(n=160))),
}

salvar(PROVA, F)

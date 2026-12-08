#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 151 a 160.

As fichas foram resolvidas por dois caminhos (regra 8), com contas refeitas em Python. Numa sessão
posterior, a resolução publicada de cada questão (Plataforma Assaad; Q149 no Estratégia Vestibulares)
apareceu em busca e foi acrescentada aos recursos; o gabarito delas coincide com o oficial.
"""
from base import cl, mc, novo, rec, recp, salvar
from r2019rea_D2_comum import inep

PROVA = "2019_reaplicacao_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

novo("ag_mat_razao19ppl", "Razão, proporção e porcentagem: ENEM PPL 2019 (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/matematica/razao-proporcao-e-porcentagem-2019-ppl.php", "apostila")
novo("ag_mat_geo19ppl", "Geometria: questões do ENEM PPL 2019 (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/matematica/geometria-2019-ppl.php", "apostila")


# resoluções comentadas da Plataforma Assaad: cada URL apareceu num resultado de busca com título
# "Questão N ... ENEM 2019 PPL" e resumo batendo com o enunciado e o gabarito desta questão
ASS = {
    151: "https://plataformaassaad.com.br/questao-151-caderno-azul-do-enem-ppl-2019/",
    152: "https://plataformaassaad.com.br/questao-152-caderno-azul-do-enem-ppl-2019/",
    153: "https://plataformaassaad.com.br/questao-153-caderno-azul-do-enem-ppl-2019/",
    154: "https://plataformaassaad.com.br/questao-154-caderno-azul-do-enem-ppl-2019/",
    155: "https://plataformaassaad.com.br/questao-155-caderno-azul-do-enem-ppl-2019/",
    156: "https://plataformaassaad.com.br/questao-156-caderno-azul-do-enem-ppl-2019/",
    157: "https://plataformaassaad.com.br/questao-157-caderno-azul-do-enem-ppl-2019/",
    158: "https://plataformaassaad.com.br/questao-158-caderno-azul-do-enem-ppl-2019/",
    159: "https://plataformaassaad.com.br/questao-159-caderno-azul-do-enem-ppl-2019/",
    160: "https://plataformaassaad.com.br/questao-160-caderno-azul-do-enem-ppl-2019/",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2019 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

# frase da análise quando há resolução publicada (substitui a antiga frase de "sem resolução")
RES = ("\n\n**Resolução publicada:** a resolução comentada desta questão (link nos recursos) apareceu numa busca, "
       "e o gabarito que ela indica coincide com o oficial; mesmo assim resolvi por dois caminhos diferentes, "
       "descritos acima, e refiz as contas em Python.")

F = {
    "151": mc(
        "A constante elástica de certas molas é **C = G·d⁴ / (8·D³·N)**. A mola nova M₂ terá: **D₂ = D₁/3**, **d₂ = 3d₁**, **N₂ = 9N₁** e **G₂ = 4G₁**.\n\nA pergunta: quanto vale C₂ em função de C₁?",
        "Substitua cada mudança e veja o fator que ela aplica:\n- G multiplica por **4**;\n- d⁴: (3)⁴ = **81** (no numerador);\n- D³: (1/3)³ = 1/27 no denominador → multiplica por **27**;\n- N: 9 vezes maior no denominador → divide por **9**.\n\nC₂/C₁ = 4 × 81 × 27 ÷ 9 = **972**. Resposta **A**.\n\nConferência por substituição direta: C₂ = 4G₁·(3d₁)⁴ / [8·(D₁/3)³·9N₁] = 4·81·27/9 · G₁d₁⁴/(8D₁³N₁) = 972·C₁.",
        {"B": "108 = 4 × 81 × 3 ÷ 9: trata D como se estivesse elevado a **1**, não ao cubo (conferido).",
         "C": "4: considera só a troca de material (G), como se as mudanças geométricas se anulassem; não se anulam (conferido o fator 4 = só G).",
         "D": "4/3 = 4 × 81 ÷ (27 × 9): inverte a mudança do diâmetro D, usando D₂ = 3D₁ em vez de D₁/3 (conferido).",
         "E": "4/9: considera só G (×4) e N (÷9), ignorando as mudanças de d e D (conferido)."},
        "Faça um fator por vez: G, d⁴, D³ (no denominador!) e N (no denominador).",
        [rec("ass151", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Grandezas diretamente e inversamente proporcionais a potências"),
         cl(FIS, "Energia, trabalho e potência", "Conceito de energia potencial e de energia cinética", "Constante elástica de molas helicoidais")],
        "**Objetivo:** analisar como uma grandeza muda quando várias variáveis de uma fórmula mudam.\n\n**O que facilita:** os fatores são potências de 3.\n\n**O que dificulta:** o diâmetro D está no **denominador** e ao **cubo**: diminuí-lo 3 vezes **aumenta** C em 27 vezes. Resolvi por fatores e por substituição direta; conferi todos os distratores em Python." + RES + "\n\n" + inep(151),
        "Compare molas de caneta de espessuras diferentes, pendurando a mesma massa, e discuta qual variável da fórmula mudou.",
        "Molas são projetadas com essa fórmula em suspensões de carros e em colchões; o diâmetro do fio é o fator que mais pesa (quarta potência).",
        [],
        ("https://plataformaassaad.com.br/questao-151-caderno-azul-do-enem-ppl-2019/",)),
    "152": mc(
        "Alturas (m) dos 12 jogadores da seleção masculina de vôlei em 2012: 1,90; 2,01; 1,92; 2,11; 2,09; 1,90; 1,91; 2,05; 1,84; 2,03; 1,94; 1,98.\n\nA pergunta: qual é a mediana?",
        "**1. Ordenar:** 1,84; 1,90; 1,90; 1,91; 1,92; **1,94**; **1,98**; 2,01; 2,03; 2,05; 2,09; 2,11.\n\n**2. Número par (12):** a mediana é a média dos dois do meio (6º e 7º): (1,94 + 1,98) ÷ 2 = **1,96 m**. Resposta **C**.\n\nConferência: há 6 valores abaixo de 1,96 e 6 acima.",
        {"A": "1,90 é a **moda** (o único valor que aparece duas vezes), não a mediana.",
         "B": "1,91 é o 7º valor da lista **sem ordenar** (Ricardinho); a mediana exige ordenar antes.",
         "D": "1,97 ≈ 1,973 é a **média aritmética** das alturas (conferido).",
         "E": "1,98 é só o 7º valor ordenado; com quantidade par de dados, é preciso fazer a média do 6º e do 7º."},
        "Ordene as alturas. Com 12 valores, a mediana é a média do 6º e do 7º.",
        [rec("ass152", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Mediana de um conjunto par de dados")],
        "**Objetivo:** calcular a mediana com número par de dados.\n\n**O que facilita:** são só 12 valores.\n\n**O que dificulta:** lembrar de ordenar e de fazer a média dos dois centrais; os distratores trazem moda (A), média (D) e o 7º valor (B e E). Resolvi ordenando e contando quantos ficam acima e abaixo de 1,96." + RES + "\n\n" + inep(152),
        "Faça a turma medir a própria altura, ordenar os dados e calcular moda, média e mediana; discuta quando cada uma representa melhor o grupo.",
        "A altura média de jogadores de vôlei de elite passa de 1,95 m; levantadores e líberos costumam ser os mais baixos do time.",
        [],
        ("https://plataformaassaad.com.br/questao-152-caderno-azul-do-enem-ppl-2019/",)),
    "153": mc(
        "O tamanho de uma TV em **polegadas** é a medida da **diagonal** da tela (1 polegada = 2,54 cm). Uma TV de **20 polegadas** tem comprimento C e altura A na proporção **4 : 3**.\n\nA pergunta: quanto mede o comprimento C, em cm?",
        "Com C = 4k e A = 3k, a diagonal pelo teorema de Pitágoras é √(16k² + 9k²) = **5k** (triângulo 3-4-5).\n\n5k = 20 polegadas → k = 4 → C = 4 × 4 = **16 polegadas**.\n\nEm cm: 16 × 2,54 = **40,64 cm**. Resposta **D**.\n\nConferência: A = 12 pol = 30,48 cm; √(40,64² + 30,48²) = 50,80 cm = 20 × 2,54. ✔",
        {"A": "12,00 é a **altura** em polegadas (3 × 4), não o comprimento em cm.",
         "B": "16,00 é o comprimento em **polegadas**; faltou converter para cm.",
         "C": "30,48 é a **altura** em cm (12 × 2,54) (conferido).",
         "E": "50,80 é a **diagonal** em cm (20 × 2,54), não o comprimento (conferido)."},
        "Proporção 4 : 3 com diagonal → triângulo 3-4-5. Depois converta polegadas em cm.",
        [rec("ass153", "correta", "Plataforma Assaad"), rec("ag_mat_geo19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "relações métricas nos triângulos", "Teorema de Pitágoras: diagonal da tela (3-4-5)"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de polegadas em centímetros")],
        "**Objetivo:** usar Pitágoras com proporção e converter unidades.\n\n**O que facilita:** o triângulo 3-4-5 dá contas exatas.\n\n**O que dificulta:** cada distrator para numa etapa (altura, unidade errada, diagonal). Resolvi por Pitágoras e conferi recompondo a diagonal a partir de C e A." + RES + "\n\n" + inep(153),
        "Meça com fita métrica a tela de um celular ou monitor e confira se a diagonal corresponde às polegadas anunciadas.",
        "As TVs atuais usam proporção 16 : 9; por isso uma TV de 20 polegadas moderna é mais larga e mais baixa que a antiga 4 : 3.",
        recp("ag_mat_geo19ppl"),
        ("https://plataformaassaad.com.br/questao-153-caderno-azul-do-enem-ppl-2019/",)),
    "154": mc(
        "Uma locadora tem **120 veículos**: 20% brancos, 40% cinza, **16 vermelhos** e o restante de outras cores. O cliente fica contente com **qualquer cor, exceto vermelho**. O carro é sorteado ao acaso.\n\nA pergunta: qual a probabilidade de o cliente ficar contente?",
        "Casos favoráveis = todos os carros não vermelhos = 120 − 16 = **104**.\n\nP = **104/120**. Resposta **E**.\n\nConferência somando as cores: brancos 24 + cinza 48 + outras cores 32 = 104 (e 104 + 16 = 120).",
        {"A": "16/120 é a probabilidade de sair **vermelho**, justamente a cor que o cliente não quer.",
         "B": "32/120 é a probabilidade só das \"outras cores\" (120 − 24 − 48 − 16 = 32), esquecendo branco e cinza (conferido).",
         "C": "72/120 conta só branco e cinza (24 + 48), esquecendo as outras cores (conferido).",
         "D": "101/120 não corresponde a nenhuma contagem das cores dadas; não reproduzi a origem. A diferença para 104 seria de 3 carros que não aparecem em nenhum grupo do enunciado."},
        "Contente = **não vermelho**. Quantos carros não são vermelhos?",
        [rec("ass154", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade do evento complementar"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem de um total de veículos")],
        "**Objetivo:** calcular probabilidade usando o complementar.\n\n**O que facilita:** basta tirar os 16 vermelhos.\n\n**O que dificulta:** quem calcula cor por cor pode esquecer um grupo (B, C). Resolvi pelo complementar e somando as cores." + RES + "\n\n" + inep(154),
        "Use uma urna com bolinhas coloridas e peça que a turma calcule a probabilidade de \"não sair vermelho\" de dois jeitos (complementar e soma).",
        "Branco, preto, cinza e prata são as cores de carro mais vendidas no Brasil há anos.",
        [],
        ("https://plataformaassaad.com.br/questao-154-caderno-azul-do-enem-ppl-2019/",)),
    "155": mc(
        "Uma porta de vidro desliza numa canaleta de **1,45 cm** de largura interna. A folga total deve ser de **pelo menos 0,2 cm** e **no máximo 0,5 cm**. Espessuras disponíveis: 0,75; 0,95; 1,05; 1,20; 1,40 cm.\n\nA pergunta: qual placa, a mais grossa possível, atende às restrições?",
        "Folga = 1,45 − espessura. Condições: 0,2 ≤ 1,45 − e ≤ 0,5 → **0,95 ≤ e ≤ 1,25**.\n\nPlacas nesse intervalo: 0,95; 1,05; 1,20. A de **maior** espessura é **1,20 cm** (folga de 0,25 cm). Resposta **D**.\n\nConferência testando cada placa: folgas 0,70; 0,50; 0,40; 0,25; 0,05. Só 0,50, 0,40 e 0,25 estão entre 0,2 e 0,5; a mais grossa é a de folga 0,25.",
        {"A": "0,75 cm deixa folga de 0,70 cm, acima do máximo (0,5): o vidro bateria com o vento.",
         "B": "0,95 cm atende (folga 0,50, no limite), mas não é a **mais grossa** possível.",
         "C": "1,05 cm atende (folga 0,40), mas há uma mais grossa que também atende.",
         "E": "1,40 cm deixa folga de 0,05 cm, abaixo do mínimo (0,2): o vidro não escorregaria."},
        "Escreva a folga como 1,45 − espessura e monte a desigualdade 0,2 ≤ folga ≤ 0,5.",
        [rec("ass155", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "desigualdades", "Intervalo de espessura a partir de folga mínima e máxima"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Subtração de decimais")],
        "**Objetivo:** traduzir restrições em desigualdades e escolher o maior valor permitido.\n\n**O que facilita:** dá para testar as cinco placas.\n\n**O que dificulta:** ler \"maior espessura possível\" (B e C atendem, mas não são as maiores). Resolvi pela desigualdade e testando cada placa." + RES + "\n\n" + inep(155),
        "Leve trilhos de cortina ou de box e peça que a turma meça a largura interna e calcule a espessura ideal do vidro ou da placa.",
        "Tolerâncias de encaixe (folgas mínimas e máximas) são especificadas em normas técnicas de construção e de fabricação de peças.",
        [],
        ("https://plataformaassaad.com.br/questao-155-caderno-azul-do-enem-ppl-2019/",)),
    "156": mc(
        "Num boliche escolar, as garrafas têm rótulos: 6,8; 9/12; 34%; 0,75; 3/4; 6/8; 75%; 3,4; 4/3; 4,3. Os pontos são a soma dos rótulos derrubados, mas **rótulos com a mesma quantidade contam uma vez só**. Um aluno fez **7,55 pontos** e derrubou a garrafa **6,8**.\n\nA pergunta: qual o número **máximo** de garrafas que ele pode ter derrubado?",
        "**1. O que falta:** 7,55 − 6,8 = **0,75**.\n\n**2. Rótulos que valem 0,75:** 9/12 = 0,75; 0,75; 3/4 = 0,75; 6/8 = 0,75; 75% = 0,75. São **5 garrafas** com a mesma quantidade, que contam **uma vez só** (0,75).\n\n**3. Máximo:** 6,8 + as 5 garrafas de 0,75 = **6 garrafas**, somando 6,8 + 0,75 = 7,55. Resposta **E**.\n\nConferência: nenhuma outra combinação dá 0,75 (34% = 0,34; 3,4; 4/3 ≈ 1,33; 4,3 são diferentes), então o máximo é derrubar a 6,8 e todas as equivalentes a 0,75.",
        {"A": "2 garrafas (6,8 + uma de 0,75) é o **mínimo**, não o máximo.",
         "B": "3 garrafas conta só parte das garrafas que valem 0,75.",
         "C": "4 garrafas: provavelmente reconhece só as frações (9/12, 3/4, 6/8) como iguais a 0,75, esquecendo o decimal e a porcentagem.",
         "D": "5 garrafas: esquece uma das representações de 0,75 (por exemplo, 75% ou 9/12)."},
        "Quanto falta além de 6,8? Quais rótulos, escritos de formas diferentes, valem exatamente isso?",
        [rec("ass156", "correta", "Plataforma Assaad"), rec("ag_mat_razao19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Representações equivalentes: fração, decimal e porcentagem"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem como número decimal")],
        "**Objetivo:** reconhecer a mesma quantidade em fração, decimal e porcentagem.\n\n**O que facilita:** a diferença 0,75 é fácil de achar.\n\n**O que dificulta:** identificar **todas** as cinco formas de 0,75 e não confundir 34% com 3,4 ou 4/3 com 4,3. Resolvi pela diferença e conferi listando os valores decimais de todos os rótulos." + RES + "\n\n" + inep(156),
        "Monte o boliche em sala com garrafas PET e rótulos equivalentes (frações, decimais e porcentagens) e deixe os alunos jogarem e somarem.",
        "Promoções de loja (\"25% off\", \"1/4 do preço\", \"pague 0,75\") usam representações diferentes da mesma quantidade; reconhecê-las ajuda a comparar ofertas.",
        recp("ag_mat_razao19ppl"),
        ("https://plataformaassaad.com.br/questao-156-caderno-azul-do-enem-ppl-2019/",)),
    "157": mc(
        "A Terra é tratada como esfera. A **semicircunferência** de um meridiano, do Polo Norte ao Polo Sul, mede **20 016 km**. A latitude φ de um ponto P é o ângulo entre o raio CP e o plano do Equador. Um navio parte do Equador e sobe por um meridiano até a latitude **30°**.\n\nA pergunta: quantos km ele percorre?",
        "Do Polo Norte ao Polo Sul (pelo meridiano) há **180°** de arco, que medem 20 016 km. Do Equador até 30° de latitude, o navio percorre um arco de **30°**.\n\nRegra de três: 20 016 × 30/180 = 20 016 ÷ 6 = **3 336 km**. Resposta **B**.\n\nConferência: 1° de meridiano ≈ 20 016 ÷ 180 ≈ 111,2 km; 30 × 111,2 = 3 336 km.",
        {"A": "1 668 = 20 016 × 30/360: usa a circunferência inteira (360°) como se medisse 20 016 km; mas 20 016 km é só a **metade** (conferido).",
         "C": "5 004 = 20 016 ÷ 4 corresponde a um arco de 45°, não de 30° (conferido).",
         "D": "6 672 = 20 016 × 30/90: usa 90° (Equador ao polo) como se fosse o arco de 20 016 km (conferido).",
         "E": "10 008 = 20 016 ÷ 2 é a distância do Equador até o **polo** (90°) (conferido)."},
        "20 016 km correspondem a 180° (polo a polo). Quantos km correspondem a 30°?",
        [rec("ass157", "correta", "Plataforma Assaad"), rec("ag_mat_geo19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Comprimento de arco proporcional ao ângulo central"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Latitude e distância ao longo de um meridiano")],
        "**Objetivo:** calcular comprimento de arco por proporção com o ângulo central.\n\n**O que facilita:** 30/180 = 1/6.\n\n**O que dificulta:** perceber que 20 016 km é a **semicircunferência** (180°), não a volta inteira nem o quarto. Resolvi por regra de três e pelo valor de 1° de meridiano; conferi todos os distratores em Python." + RES + "\n\n" + inep(157),
        "Use um globo e um barbante para medir a distância entre duas cidades com a mesma longitude e diferentes latitudes; compare com o cálculo.",
        "O metro foi definido originalmente como 1/10 000 000 da distância do Polo Norte ao Equador; por isso esse quarto de meridiano mede cerca de 10 000 km.",
        recp("ag_mat_geo19ppl"),
        ("https://plataformaassaad.com.br/questao-157-caderno-azul-do-enem-ppl-2019/",)),
    "158": mc(
        "O gráfico mostra a posição P(t) (cm) da cabeça de um pistão: começa em **0** na origem, **sobe** até **4** em t = π/4, volta a 0 em π/2, desce a **−4** em 3π/4 e volta a 0 em **π**, repetindo. Movimentos assim são do tipo ±A·sen(wt + θ), com w = 2π/T.\n\nA pergunta: qual expressão representa P(t)? (A) 4 sen(2t); (B) −4 sen(2t); (C) −4 sen(4t); (D) 4 sen(2t + π/4); (E) 4 sen(4t + π/4).",
        "**Amplitude:** o gráfico vai de −4 a 4 → **A = 4**.\n\n**Período:** um ciclo completo de 0 a **π** → T = π → **w = 2π/π = 2**.\n\n**Fase e sinal:** em t = 0, P = 0 e a curva **sobe** → começa como o seno comum, sem defasagem (θ = 0) e com sinal **positivo**.\n\nP(t) = **4 sen(2t)**. Resposta **A**.\n\nConferência: P(π/4) = 4 sen(π/2) = 4 ✔; P(3π/4) = 4 sen(3π/2) = −4 ✔.",
        {"B": "−4 sen(2t) tem a mesma amplitude e período, mas começa **descendo**; o gráfico começa subindo.",
         "C": "−4 sen(4t) tem período π/2 (metade do observado) e começa descendo.",
         "D": "4 sen(2t + π/4) daria P(0) = 4·sen(π/4) ≈ 2,8; o gráfico passa pela origem.",
         "E": "4 sen(4t + π/4) tem período π/2 e também não passa pela origem."},
        "Leia três coisas no gráfico: altura máxima (A), duração de um ciclo (T) e o que acontece em t = 0 (sobe ou desce?).",
        [rec("ass158", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "relações no ciclo trigonométrico e funções trigonométricas", "Amplitude, período e fase de uma função seno"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Movimento periódico do pistão")],
        "**Objetivo:** obter a lei de uma função senoidal a partir do gráfico.\n\n**O que facilita:** a curva passa pela origem subindo, como o seno básico.\n\n**O que dificulta:** relacionar período e w (T = π → w = 2). Resolvi pela leitura de A, T e fase, e conferi calculando P em π/4 e 3π/4 para cada alternativa." + RES + "\n\n" + inep(158),
        "No GeoGebra, crie controles deslizantes para A, w e θ em P(t) = A sen(wt + θ) e peça que a turma ajuste até coincidir com o gráfico da questão.",
        "Motores a combustão funcionam com milhares de ciclos por minuto; a rotação (rpm) do conta-giros é a frequência do movimento do pistão.",
        [],
        ("https://plataformaassaad.com.br/questao-158-caderno-azul-do-enem-ppl-2019/",)),
    "159": mc(
        "A conta de telefone foi de **R$ 200,00**, com **R$ 40,00** de assinatura (ligações para fixos ilimitadas); o resto é de ligações para **celulares**. O gerente quer que a próxima conta seja **R$ 80,00**.\n\nA pergunta: qual deve ser a redução percentual dos gastos com celulares?",
        "**1. Gasto atual com celulares:** 200 − 40 = **R$ 160**.\n\n**2. Gasto planejado com celulares:** 80 − 40 = **R$ 40** (a assinatura não muda).\n\n**3. Redução:** 160 − 40 = 120 → 120 ÷ 160 = **75%**. Resposta **E**.\n\nConferência: reduzir 75% de 160 deixa 40; 40 + 40 = 80. ✔",
        {"A": "25% = 40/160: é a fração que **sobra** do gasto com celulares, não a redução (conferido).",
         "B": "40% = 80/200: compara as contas totais (nova sobre antiga), não os gastos com celular (conferido).",
         "C": "50% = 80/160: divide a conta nova total pelo gasto antigo com celulares, misturando grandezas (conferido o número).",
         "D": "60% = 120/200: calcula a redução sobre a conta **total**, incluindo a assinatura que não muda (conferido)."},
        "A assinatura de R$ 40 é fixa. Quanto se gasta com celular hoje e quanto se poderá gastar?",
        [rec("ass159", "correta", "Plataforma Assaad"), rec("ag_mat_razao19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Redução percentual de uma parcela variável"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Conta = parte fixa + parte variável")],
        "**Objetivo:** calcular redução percentual separando parte fixa e parte variável.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** aplicar a porcentagem só sobre a parte variável (D usa a conta toda). Resolvi pelas diferenças e conferi aplicando a redução; todos os distratores conferidos em Python." + RES + "\n\n" + inep(159),
        "Peça que a turma analise uma conta real de celular ou internet, separando a parte fixa da variável, e simule uma meta de economia.",
        "Planos de telefonia com ligações ilimitadas tornaram esse tipo de cálculo menos comum, mas a lógica de \"parte fixa + parte variável\" vale para água, luz e gás.",
        recp("ag_mat_razao19ppl"),
        ("https://plataformaassaad.com.br/questao-159-caderno-azul-do-enem-ppl-2019/",)),
    "160": mc(
        "Uma cultura de bactérias ocupa um **círculo** cujo raio **aumenta 10% a cada dia**; a concentração é de **1 000 bactérias/mm²**, constante. Seja r o raio no **primeiro dia** e d o número de dias.\n\nA pergunta: qual expressão dá a quantidade Q de bactérias? (A) Q = (10³·(1,1)^(d−1)·r)²·π; (B) Q = 10³·((1,1)^(d−1)·r)²·π; (C) Q = 10³·(1,1(d − 1)r)²·π; (D) Q = 2 × 10³·(1,1)^(d−1)·r·π; (E) Q = 2 × 10³·(1,1(d − 1)r)·π.",
        "**1. Raio no dia d:** aumentar 10% é multiplicar por 1,1. No dia 1 o raio é r; no dia 2, 1,1r; no dia d, **R = (1,1)^(d−1)·r** (crescimento exponencial).\n\n**2. Área:** π·R² = π·((1,1)^(d−1)·r)².\n\n**3. Quantidade:** concentração × área = **10³·((1,1)^(d−1)·r)²·π**. Resposta **B**.\n\nConferência: no dia 1 (d = 1), Q = 1 000·π·r², a área inicial vezes a concentração. ✔",
        {"A": "Coloca o 10³ **dentro** do quadrado, multiplicando a concentração por 1 000 de novo (fica 10⁶).",
         "C": "Usa 1,1·(d − 1): crescimento **linear**; no dia 1 daria Q = 0, absurdo. Aumento de 10% ao dia é exponencial.",
         "D": "Usa 2πR (o **perímetro**) no lugar da área πR².",
         "E": "Combina perímetro com crescimento linear: dois erros."},
        "Aumentar 10% ao dia → multiplicar por 1,1 a cada dia. E a quantidade é concentração × **área** (πR²).",
        [rec("ass160", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Crescimento exponencial do raio (fator 1,1 ao dia)"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área do círculo e densidade superficial")],
        "**Objetivo:** modelar crescimento percentual composto e combiná-lo com a área do círculo.\n\n**O que facilita:** a concentração constante simplifica (Q = 1 000 × área).\n\n**O que dificulta:** distinguir crescimento exponencial de linear (C, E) e área de perímetro (D, E). Resolvi montando a expressão e conferi com d = 1 e d = 2 (Q₂ = 1 000·π·1,21r²)." + RES + "\n\n" + inep(160),
        "Simule numa planilha o raio e a área da cultura dia a dia e mostre que a área cresce 21% ao dia quando o raio cresce 10%.",
        "Microbiologistas medem o crescimento de colônias pela área ocupada em placas de Petri; o mesmo raciocínio estima a velocidade de expansão de manchas de óleo.",
        [],
        ("https://plataformaassaad.com.br/questao-160-caderno-azul-do-enem-ppl-2019/",)),
}

salvar(PROVA, F)

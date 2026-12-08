#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 161 a 170.

As fichas foram resolvidas por dois caminhos (regra 8), com contas refeitas em Python. Numa sessão
posterior, a resolução publicada de cada questão (Plataforma Assaad; Q149 no Estratégia Vestibulares)
apareceu em busca e foi acrescentada aos recursos; o gabarito delas coincide com o oficial.
"""
from base import cl, mc, novo, rec, recp, salvar
from r2019rea_D2_comum import inep

PROVA = "2019_reaplicacao_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# URL que apareceu em resultado de busca desta sessão, com título da questão 170 do ENEM PPL 2019
novo("ass170", "Questão 170 do ENEM 2019 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/questao-170-caderno-azul-do-enem-ppl-2019/", "comentario")
novo("ag_mat_razao19ppl", "Razão, proporção e porcentagem: ENEM PPL 2019 (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/matematica/razao-proporcao-e-porcentagem-2019-ppl.php", "apostila")
novo("ag_mat_geo19ppl", "Geometria: questões do ENEM PPL 2019 (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/matematica/geometria-2019-ppl.php", "apostila")


# resoluções comentadas da Plataforma Assaad: cada URL apareceu num resultado de busca com título
# "Questão N ... ENEM 2019 PPL" e resumo batendo com o enunciado e o gabarito desta questão
ASS = {
    161: "https://plataformaassaad.com.br/questao-161-caderno-azul-do-enem-ppl-2019/",
    162: "https://plataformaassaad.com.br/questao-162-caderno-azul-do-enem-ppl-2019/",
    163: "https://plataformaassaad.com.br/questao-163-caderno-azul-do-enem-ppl-2019/",
    164: "https://plataformaassaad.com.br/questao-164-caderno-azul-do-enem-ppl-2019/",
    165: "https://plataformaassaad.com.br/questao-165-caderno-azul-do-enem-ppl-2019/",
    166: "https://plataformaassaad.com.br/questao-166-caderno-azul-do-enem-ppl-2019/",
    167: "https://plataformaassaad.com.br/questao-167-caderno-azul-do-enem-ppl-2019/",
    168: "https://plataformaassaad.com.br/questao-168-caderno-azul-do-enem-ppl-2019/",
    169: "https://plataformaassaad.com.br/questao-169-caderno-azul-do-enem-ppl-2019/",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2019 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

# frase da análise quando há resolução publicada (substitui a antiga frase de "sem resolução")
RES = ("\n\n**Resolução publicada:** a resolução comentada desta questão (link nos recursos) apareceu numa busca, "
       "e o gabarito que ela indica coincide com o oficial; mesmo assim resolvi por dois caminhos diferentes, "
       "descritos acima, e refiz as contas em Python.")

SEM = ("\n\n**Sem resolução publicada consultada:** o limite de buscas desta sessão acabou antes desta questão; "
       "resolvi por dois caminhos diferentes, descritos acima, e refiz as contas em Python.")

F = {
    "161": mc(
        "Tabela de 20 empregados por tempo de serviço (anos): 25 → 4; 27 → 1; 29 → 2; 30 → 2; 32 → 3; **34 → 5**; 35 → 3. Dois deles são sorteados ao acaso.\n\nA pergunta: qual a probabilidade de **ambos** terem 34 anos de trabalho?",
        "**Caminho 1 (sorteios sucessivos):** o 1º sorteado tem 34 anos com probabilidade 5/20; depois sobram 4 em 19: 4/19.\nP = 5/20 × 4/19 = 20/380 = **1/19**.\n\n**Caminho 2 (combinações):** pares possíveis C(20,2) = 190; pares com os dois de 34 anos C(5,2) = 10. P = 10/190 = **1/19**.\n\nResposta **B**.",
        {"A": "1/20 = 5/20 × 4/20: esquece que, após o primeiro sorteio, restam **19** pessoas (conferido).",
         "C": "1/16 = (5/20)²: trata os sorteios como **com reposição**, como se a mesma pessoa pudesse sair duas vezes (conferido).",
         "D": "2/20 não corresponde a uma conta de probabilidade dos dois sorteios; não reproduzi a origem. Seria o dobro de 1/20, bem maior que o valor correto (≈ 0,053).",
         "E": "5/20 é a probabilidade de **um** sorteado ter 34 anos, não de ambos (conferido)."},
        "Sorteio de duas pessoas **diferentes**: multiplique 5/20 pela chance do segundo, com uma pessoa a menos no total e uma a menos no grupo.",
        [rec("ass161", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade de dois eventos sucessivos sem reposição"),
         cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Combinações C(20,2) e C(5,2)")],
        "**Objetivo:** calcular probabilidade de dois sorteios sem reposição.\n\n**O que facilita:** a tabela dá o 5 diretamente.\n\n**O que dificulta:** atualizar o denominador para 19 (A) e não tratar como com reposição (C). Resolvi por sorteios sucessivos e por combinações." + RES + "\n\n" + inep(161),
        "Faça um sorteio real com 20 papéis (5 marcados) e repita várias vezes para estimar a probabilidade; compare com 1/19.",
        "Sorteios de prêmios em empresas e escolas seguem as mesmas regras; quanto mais pessoas, menor a chance de duas de um mesmo grupo saírem juntas.",
        [],
        ("https://plataformaassaad.com.br/questao-161-caderno-azul-do-enem-ppl-2019/",)),
    "162": mc(
        "Um vaso tem medidas internas **40 cm × 35 cm × 60 cm** (altura). Deve ficar com **metade do volume** de água; depois serão colocadas pedrinhas de **100 cm³** cada, totalmente imersas, até a água ficar **a 10 cm do topo**.\n\nA pergunta: quantas pedrinhas, no mínimo, serão compradas?",
        "**1. Água:** metade do vaso → altura de 30 cm.\n\n**2. Nível final:** 10 cm do topo → 60 − 10 = **50 cm**. A água deve subir **20 cm**.\n\n**3. Volume deslocado:** 40 × 35 × 20 = **28 000 cm³**, que é o volume das pedrinhas.\n\n**4. Quantidade:** 28 000 ÷ 100 = **280 pedrinhas**. Resposta **B**.\n\nConferência por volumes: até 50 cm cabem 40·35·50 = 70 000 cm³; água = 42 000 cm³; pedras = 70 000 − 42 000 = 28 000 cm³.",
        {"A": "140 = 40·35·10 ÷ 100: usa uma subida de só 10 cm (confunde \"10 cm do topo\" com a subida) (conferido).",
         "C": "350 = 35 000 ÷ 100: corresponde a uma subida de 25 cm (até 55 cm, ou seja, 5 cm do topo); não reproduzi um erro natural que leve a isso além de usar a metade de 70 000 (conferido o número).",
         "D": "420 = 42 000 ÷ 100: divide o **volume de água** pelo volume de uma pedrinha (conferido).",
         "E": "700 = 70 000 ÷ 100: usa todo o volume até 50 cm, esquecendo de descontar a água (conferido)."},
        "A água sobe de 30 cm para 50 cm. O volume dessa \"fatia\" é o volume das pedrinhas.",
        [rec("ass162", "correta", "Plataforma Assaad"), rec("ag_mat_geo19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume deslocado num paralelepípedo (princípio de Arquimedes)"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão do volume total pelo volume de cada pedrinha")],
        "**Objetivo:** relacionar subida do nível da água ao volume dos objetos imersos.\n\n**O que facilita:** o vaso é um paralelepípedo (área da base constante).\n\n**O que dificulta:** interpretar \"10 cm do topo\" (nível final 50 cm) e calcular só a subida. Resolvi pela subida e pela diferença de volumes." + RES + "\n\n" + inep(162),
        "Coloque bolinhas de gude numa jarra medidora com água e meça quanto o nível sobe por bolinha; calcule o volume de cada uma.",
        "A medição de volume por deslocamento de água é usada para medir objetos irregulares, como joias e peças, desde Arquimedes.",
        recp("ag_mat_geo19ppl"),
        ("https://plataformaassaad.com.br/questao-162-caderno-azul-do-enem-ppl-2019/",)),
    "163": mc(
        "O contêiner padrão tem altura 2,4 m, largura **3,0 m** e comprimento **7,0 m**. O cliente quer altura padrão, **largura 40% maior** e **comprimento 20% menor**. Modelos (largura × comprimento): I 4,2 × 8,4; II 4,2 × 5,6; III 4,2 × 5,8; IV 5,0 × 5,6; V 5,0 × 8,4.\n\nA pergunta: qual modelo atende?",
        "**Largura:** 3,0 × 1,40 = **4,2 m**.\n\n**Comprimento:** 7,0 × 0,80 = **5,6 m**.\n\nO modelo com 4,2 × 5,6 é o **II**. Resposta **B**.\n\nConferência: 4,2 ÷ 3,0 = 1,4 (+40%) e 5,6 ÷ 7,0 = 0,8 (−20%).",
        {"A": "8,4 m = 7,0 × 1,2: **aumenta** o comprimento em 20% em vez de diminuir (conferido).",
         "C": "5,8 m não corresponde a 20% a menos de 7,0 (seria 5,6); a largura está certa.",
         "D": "5,0 m de largura = 3,0 + 2,0: não corresponde a 40% a mais (seria 4,2).",
         "E": "Erra as duas medidas: largura 5,0 e comprimento aumentado (8,4)."},
        "Aumentar 40% é multiplicar por 1,4; diminuir 20% é multiplicar por 0,8.",
        [rec("ass163", "correta", "Plataforma Assaad"), rec("ag_mat_razao19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumento e redução percentuais de medidas"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Dimensões de um paralelepípedo (contêiner)")],
        "**Objetivo:** aplicar aumentos e reduções percentuais.\n\n**O que facilita:** os resultados aparecem exatos na tabela.\n\n**O que dificulta:** não inverter aumento e redução (A). Resolvi pelos fatores multiplicativos e conferi dividindo as novas medidas pelas antigas." + RES + "\n\n" + inep(163),
        "Peça que a turma calcule a nova área de piso do contêiner (4,2 × 5,6) e compare com a do padrão: aumentou ou diminuiu? Em quantos por cento?",
        "Contêineres reaproveitados viraram lojas, cafés e até moradias; a padronização das medidas facilita o transporte e a reutilização.",
        recp("ag_mat_razao19ppl"),
        ("https://plataformaassaad.com.br/questao-163-caderno-azul-do-enem-ppl-2019/",)),
    "164": mc(
        "Numa corrida de regularidade, o tempo previsto entre postos consecutivos é sempre **5 min 15 s**. Tempos obtidos por um corredor nos quatro primeiros postos: 5 min 27 s; 10 min 54 s; 16 min 21 s; **21 min 48 s**. O tempo previsto no último posto é **1 h 55 min 30 s**.\n\nA pergunta: mantendo o ritmo, qual será seu tempo total?",
        "**1. Número de trechos:** 1 h 55 min 30 s = 6 930 s; 6 930 ÷ 315 s (5 min 15 s) = **22 trechos**.\n\n**2. Ritmo do corredor:** 5 min 27 s = **327 s** por trecho (12 s a mais que o previsto em cada um).\n\n**3. Total:** 22 × 327 = 7 194 s = **1 h 59 min 54 s**. Resposta **C**.\n\nConferência pelo atraso: 22 trechos × 12 s = 264 s = 4 min 24 s; 1 h 55 min 30 s + 4 min 24 s = 1 h 59 min 54 s.",
        {"A": "1 h 55 min 42 s soma só **12 s** de atraso, como se ele atrasasse num trecho só (conferido).",
         "B": "1 h 56 min 30 s seria um atraso total de 60 s (cerca de 2,7 s por trecho), bem menor que os 12 s por trecho observados; não reproduzi a origem.",
         "D": "2 h 05 min 09 s = 7 509 s não reproduzi por um erro natural (numericamente, é o tempo correto mais um trecho previsto de 315 s).",
         "E": "2 h 05 min 21 s = 23 × 327 s: conta **23** trechos em vez de 22 (conferido)."},
        "Descubra quantos trechos de 5 min 15 s cabem no tempo previsto total e multiplique pelo tempo que o corredor leva em cada trecho.",
        [rec("ass164", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Operações com horas, minutos e segundos"),
         cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Tempos acumulados em progressão aritmética")],
        "**Objetivo:** trabalhar com unidades de tempo e progressão aritmética.\n\n**O que facilita:** o atraso é constante (12 s por trecho).\n\n**O que dificulta:** converter horas e minutos em segundos e achar o número de trechos (22). Resolvi multiplicando o tempo por trecho e somando o atraso acumulado; os dois caminhos dão 1 h 59 min 54 s." + RES + "\n\n" + inep(164),
        "Proponha uma caminhada de regularidade no pátio, com tempos previstos entre cones, e peça que os alunos calculem o atraso acumulado.",
        "Ralis de regularidade, de carro ou a pé, premiam quem chega mais perto do tempo previsto, não quem é mais rápido.",
        [],
        ("https://plataformaassaad.com.br/questao-164-caderno-azul-do-enem-ppl-2019/",)),
    "165": mc(
        "Um pintor cobra **R$ 240 por dia** (8 h); no último dia, se trabalhar **até 4 h**, cobra **metade**; se mais de 4 h, o dia inteiro. Ele pinta **40 m² em 8 h** (uma demão). A casa tem **260 m²**, e o cliente quer o maior número de demãos possível com orçamento de **R$ 4 600**.\n\nA pergunta: quantas vezes, no máximo, as paredes poderão ser pintadas?",
        "**1. Uma demão:** 260 ÷ 40 = 6,5 dias = **52 h**.\n\n**2. Custo por número de demãos:**\n- 2 demãos: 104 h = 13 dias completos → 13 × 240 = **R$ 3 120** (cabe).\n- 3 demãos: 156 h = 19 dias + 4 h → 19 × 240 + 120 = **R$ 4 680** (passa de 4 600).\n\nMáximo: **2 demãos**. Resposta **B**.\n\nConferência pelo orçamento: R$ 4 600 pagam 19 dias completos (R$ 4 560) e sobram R$ 40, insuficiente para o meio dia (R$ 120); 19 dias = 152 h < 156 h necessárias para 3 demãos.",
        {"A": "Com 1 demão o custo é R$ 1 560; sobra dinheiro para mais uma (2 demãos custam R$ 3 120).",
         "C": "3 demãos custariam R$ 4 680, R$ 80 acima do orçamento. Quem divide 4 600 ÷ 240 ≈ 19,2 dias → 153 h → 2,95 demãos e **arredonda para cima** chega a 3 (conferido).",
         "D": "5 demãos custariam R$ 7 800; não reproduzi um erro natural que leve a 5.",
         "E": "6 demãos custariam R$ 9 360; o 6 pode vir de confundir com 260 ÷ 40 = 6,5 (dias por demão), mas não reproduzi uma conta que dê exatamente 6 demãos."},
        "Calcule o custo de 2 e de 3 demãos, aplicando a regra do último dia, e compare com R$ 4 600.",
        [rec("ass165", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Custo com regra de cobrança por dia e meio dia"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Rendimento: área pintada por hora")],
        "**Objetivo:** aplicar uma regra de cobrança com arredondamento e comparar com um orçamento.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** a regra do último dia e o arredondamento: 2,95 demãos **não** permite 3. Resolvi calculando o custo de cada número de demãos e pelo número de horas que o orçamento paga." + RES + "\n\n" + inep(165),
        "Peça que a turma faça o orçamento de pintura da sala de aula: medir paredes, estimar rendimento e calcular o custo por demão.",
        "Pintores costumam cobrar por diária ou por metro quadrado; normalmente são necessárias duas demãos para uma boa cobertura.",
        [],
        ("https://plataformaassaad.com.br/questao-165-caderno-azul-do-enem-ppl-2019/",)),
    "166": mc(
        "Um rádio exige um código de 4 algarismos. Após o **1º erro**, espera-se **60 s**; a cada novo erro, a espera **dobra**. Cada digitação leva **30 s**. Uma pessoa acertou só na **4ª tentativa**, recomeçando logo após cada espera.\n\nA pergunta: qual o tempo total, em segundos?",
        "**Digitações:** 4 tentativas × 30 s = **120 s**.\n\n**Esperas:** houve 3 erros → 60 + 120 + 240 = **420 s** (não há espera depois do acerto).\n\n**Total:** 120 + 420 = **540 s**. Resposta **C**.\n\nConferência pela linha do tempo: 30 (erro) + 60 + 30 (erro) + 120 + 30 (erro) + 240 + 30 (acerto) = 540 s.\n\n**Item descartado da nota:** o INEP retirou esta questão do cálculo da nota de 2019 (o algoritmo da TRI não convergiu para ela, segundo os microdados). Isso não indica erro de conteúdo: o gabarito oficial (C) continua valendo para estudo.",
        {"A": "300 = 120 + 3 × 60: esquece que a espera **dobra** a cada erro (conferido).",
         "B": "420 é só a soma das **esperas**; faltou somar o tempo das 4 digitações (conferido).",
         "D": "660 s não reproduzi por um erro natural; seria 120 s a mais que o correto (por exemplo, contar 60 s por digitação: 4 × 60 + 420 = 660, mas o texto diz 30 s).",
         "E": "1 020 = 540 + 480: acrescenta uma **quarta espera** (480 s) depois do acerto, que não existe (conferido)."},
        "Faça a linha do tempo: digita, espera, digita, espera... Quantas esperas há se o acerto foi na 4ª tentativa?",
        [rec("ass166", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão geométrica de tempos de espera (razão 2)"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Soma de tempos")],
        "**Objetivo:** modelar uma situação com progressão geométrica e somar tempos.\n\n**O que facilita:** são poucos termos.\n\n**O que dificulta:** contar 3 esperas (não 4) e incluir as digitações. Resolvi pela soma de PG e pela linha do tempo." + RES + "\n\n" + inep(166) + " A ficha mantém o gabarito oficial (C).",
        "Peça que a turma calcule quanto tempo levaria para acertar na 10ª tentativa e discuta por que esse sistema protege contra tentativas aleatórias.",
        "Celulares e caixas eletrônicos usam esperas crescentes ou bloqueios após erros de senha, a mesma ideia de segurança do rádio.",
        [],
        ("https://plataformaassaad.com.br/questao-166-caderno-azul-do-enem-ppl-2019/",)),
    "167": mc(
        "Uma população de bactérias segue **N(t) = N₀·e^(kt)** (t em horas). Após **1 hora**, o número **triplicou**.\n\nA pergunta: quanto é N(5), em relação a N₀?",
        "**1. Da 1ª hora:** N(1) = N₀·e^k = 3N₀ → **e^k = 3**.\n\n**2. Em 5 horas:** N(5) = N₀·e^(5k) = N₀·(e^k)⁵ = **3⁵·N₀ = 243N₀**. Resposta **C**.\n\nConferência hora a hora: 3N₀ → 9N₀ → 27N₀ → 81N₀ → 243N₀ (triplica a cada hora).",
        {"A": "3N₀ é o valor após **1 hora**, não após 5.",
         "B": "15N₀ = 3 × 5: trata o crescimento como **linear** (multiplica o fator pelo tempo) (conferido).",
         "D": "360N₀ não reproduzi por um erro natural de exponencial; numericamente é 3 × 5! = 360, uma conta sem relação com o modelo.",
         "E": "729N₀ = 3⁶: conta **6** períodos em vez de 5 (conferido)."},
        "Se triplica em 1 hora, o que acontece a cada hora seguinte? Use (e^k)⁵.",
        [rec("ass167", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Crescimento exponencial: fator 3 por hora"),
         cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão geométrica de razão 3")],
        "**Objetivo:** usar propriedades de potência numa função exponencial.\n\n**O que facilita:** não é preciso calcular k (basta e^k = 3).\n\n**O que dificulta:** quem pensa linearmente marca 15N₀. Resolvi pela propriedade (e^k)⁵ e multiplicando hora a hora." + RES + "\n\n" + inep(167),
        "Simule numa planilha uma população que triplica a cada hora e mostre o gráfico; compare com uma que cresce 3N₀ por hora (linear).",
        "O texto lembra uma pesquisa de 2010 sobre bactérias que usariam arsênico no lugar de fósforo; estudos posteriores contestaram essa conclusão, um bom exemplo de como a ciência se corrige.",
        [],
        ("https://plataformaassaad.com.br/questao-167-caderno-azul-do-enem-ppl-2019/",)),
    "168": mc(
        "A relação de Euler **V + F = A + 2** vale para poliedros convexos. A figura mostra um poliedro **não convexo**: um bloco retangular com um **buraco retangular** (um \"rebaixo\") na face de cima, que não atravessa o bloco; as faces escondidas são retangulares.\n\nA pergunta: qual relação vale para esse poliedro?",
        "Contando (o rebaixo tem 4 paredes e um fundo):\n- **Vértices:** 8 do bloco + 8 do rebaixo (4 na borda de cima e 4 no fundo) = **16**.\n- **Arestas:** 12 do bloco + 12 do rebaixo (4 na borda, 4 verticais, 4 no fundo) = **24**.\n- **Faces:** 5 do bloco (fundo e 4 laterais) + 1 face de cima (a moldura em volta do buraco) + 4 paredes do rebaixo + 1 fundo do rebaixo = **11**.\n\nV + F = 16 + 11 = 27 = 24 + 3 → **V + F = A + 3**. Resposta **E**.\n\nConferência: a diferença em relação a Euler vem da face de cima, que tem um \"furo\" (é uma moldura, não um polígono simples); por isso a soma passa de A + 2 para A + 3.",
        {"A": "V + F = A daria 27 = 24, falso pela contagem.",
         "B": "V + F = A − 1 daria 27 = 23, falso.",
         "C": "V + F = A + 1 daria 27 = 25, falso pela contagem.",
         "D": "V + F = A + 2 é a relação de Euler para convexos; este poliedro não convexo não a satisfaz (27 ≠ 26)."},
        "Conte com cuidado: vértices e arestas do bloco **e** do rebaixo; a face de cima é uma só (uma moldura).",
        [rec("ass168", "correta", "Plataforma Assaad"), rec("ag_mat_geo19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Relação de Euler em poliedro não convexo"),
         cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Contagem de vértices, arestas e faces")],
        "**Objetivo:** contar elementos de um poliedro e testar a relação de Euler.\n\n**O que facilita:** a figura é simples e simétrica.\n\n**O que dificulta:** tratar a face de cima como **uma** face (com buraco) e não esquecer as arestas do fundo do rebaixo. Contei elementos por partes (bloco + rebaixo) e conferi a diferença pela característica da face com furo." + RES + "\n\n" + inep(168),
        "Construa o poliedro com cartolina ou massinha e palitos e conte V, F e A em grupo; depois compare com um cubo comum.",
        "A característica de Euler (V − A + F) é usada em topologia e em computação gráfica para verificar se malhas 3D estão corretas.",
        recp("ag_mat_geo19ppl"),
        ("https://plataformaassaad.com.br/questao-168-caderno-azul-do-enem-ppl-2019/",)),
    "169": mc(
        "R$ 200 aplicados a **5% ao mês, juros compostos**. Planos de carência: A 10 meses; B 15; C 20; D 28; E 40. Objetivo: o valor **duplicar** dentro do período de carência, com a **menor carência possível**. Use log 2 = 0,30 e log 1,05 = 0,02.\n\nA pergunta: qual plano escolher?",
        "Montante: 200·(1,05)ⁿ = 400 → (1,05)ⁿ = 2.\n\nAplicando log: n·log 1,05 = log 2 → n = 0,30 ÷ 0,02 = **15 meses**.\n\nA menor carência que permite dobrar é a de **15 meses**: plano **B**.\n\nConferência numérica: 1,05¹⁵ ≈ 2,08 (com os logs exatos, n ≈ 14,2 meses), então em 15 meses o valor já dobrou; em 10 meses (1,05¹⁰ ≈ 1,63) ainda não.",
        {"A": "Em 10 meses: 1,05¹⁰ ≈ 1,63; o valor ainda não dobrou (R$ 325,78).",
         "C": "20 meses também permite dobrar, mas não é a **menor** carência.",
         "D": "28 meses: dobra, mas é bem mais longa que o necessário.",
         "E": "40 meses: o valor fica cerca de **7 vezes** maior (1,05⁴⁰ ≈ 7,04); muito mais tempo que o necessário. (Quem usa juros simples erra o raciocínio: 5% × n = 100% dá 20 meses, o plano C.)"},
        "Monte (1,05)ⁿ = 2 e use os logaritmos dados para achar n.",
        [rec("ass169", "correta", "Plataforma Assaad"), rec("ag_mat_razao19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Juros compostos: tempo para dobrar o capital"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Equação exponencial resolvida com logaritmos")],
        "**Objetivo:** resolver equação exponencial com logaritmos num contexto financeiro.\n\n**O que facilita:** os logs dados tornam a divisão exata (15).\n\n**O que dificulta:** usar juros compostos e não simples (com juros simples, 5% × 20 = 100% levaria ao plano C). Resolvi pelos logaritmos e conferi calculando 1,05¹⁰ e 1,05¹⁵ em Python." + RES + "\n\n" + inep(169),
        "Apresente a \"regra do 72\" (72 ÷ taxa ≈ tempo para dobrar) e compare com o cálculo por logaritmos: 72 ÷ 5 ≈ 14,4 meses.",
        "Aplicações reais rendem bem menos que 5% ao mês; com a Selic em torno de 1% ao mês, o dinheiro leva cerca de 6 anos para dobrar.",
        recp("ag_mat_razao19ppl"),
        ("https://plataformaassaad.com.br/questao-169-caderno-azul-do-enem-ppl-2019/",)),
    "170": mc(
        "Um copo cilíndrico tem **diâmetro 6 cm** e **altura 15 cm**. Dentro há **3 cubos de gelo** de aresta 2 cm e **2 rodelas de limão** cilíndricas de **diâmetro 4 cm** e **espessura 0,5 cm**, todos imersos. Use π = 3.\n\nA pergunta: qual o volume máximo de refrigerante, em cm³?",
        "**Copo:** π·r²·h = 3 × 3² × 15 = **405 cm³**.\n\n**Gelo:** 3 × 2³ = **24 cm³**.\n\n**Limão:** 2 × (3 × 2² × 0,5) = **12 cm³**.\n\n**Refrigerante:** 405 − 24 − 12 = **369 cm³**. Resposta **C**.\n\nConferência: os sólidos ocupam 36 cm³, menos de 10% do copo, então a resposta deve ficar um pouco abaixo de 405, como 369.",
        {"A": "107 cm³ não reproduzi por um erro natural; seria pouco mais de um quarto do copo, enquanto gelo e limão ocupam só 36 cm³.",
         "B": "234 = 270 − 24 − 12: calcula o copo como 3 × 6 × 15 = 270 cm³, multiplicando pelo **diâmetro** (6) em vez do raio ao quadrado (3² = 9) (o mesmo número da área lateral 2πrh), e desconta gelo e limão corretamente (conferido).",
         "D": "391 = 405 − 8 − 6: desconta só **um** cubo de gelo e **uma** rodela de limão (conferido o número).",
         "E": "405 cm³ é o volume do copo vazio, sem descontar gelo e limão."},
        "Volume do copo (cilindro) menos o volume dos 3 cubos e das 2 rodelas (cilindros finos). Use o **raio** (metade do diâmetro).",
        [rec("ass170", "correta", "Plataforma Assaad"), rec("ag_mat_geo19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume do cilindro e do cubo; volume disponível"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Sólidos imersos num recipiente cilíndrico")],
        "**Objetivo:** calcular volumes de cilindros e cubos e fazer a diferença.\n\n**O que facilita:** π = 3 e medidas pequenas.\n\n**O que dificulta:** usar o raio (3 cm e 2 cm), não o diâmetro, e multiplicar pelas quantidades (3 cubos, 2 rodelas). Resolvi por subtração de volumes e conferi a ordem de grandeza." + SEM.replace("o limite de buscas desta sessão acabou antes desta questão", "o limite de buscas desta sessão acabou antes de eu poder ler a resolução da Plataforma Assaad (só o endereço apareceu numa busca)") + "\n\n" + inep(170),
        "Encha um copo com água, coloque cubos de gelo e meça com uma seringa quanto líquido transborda; compare com o volume calculado.",
        "Bebidas servidas com muito gelo trazem menos líquido; órgãos de defesa do consumidor já discutiram a informação de volume em copos de bares e lanchonetes.",
        recp("ass170", "ag_mat_geo19ppl"),
        ("https://plataformaassaad.com.br/questao-170-caderno-azul-do-enem-ppl-2019/",)),
}

salvar(PROVA, F)

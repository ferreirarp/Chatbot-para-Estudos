#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 171 a 180."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D2_CD7"
MAT = "Matemática"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-2-10-11-2024-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2024"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/segundo-dia/{s}/"
DS = {
    172: "qual-camera-registra-o-momento-em-que-os-onibus-e-b-se-encontram",
    173: "maior-probabilidade-e-que-o-funcionario-sorteado-esteja-na-faixa-etaria",
    177: "o-custo-total-em-real-para-producao-de-80-mochilas-sera",
    178: "nessa-cidade-mediana-desses-dados-em-porcentagem-da-umidade-relativa-ar-no-periodo-considera",
    179: "qual-maior-diferenca-em-real-entre-os-valores-recebidos-por-esse-servico-entre-dois-desses-engen",
}
for n, s in DS.items():
    novo(f"desc{n}", f"Questão {n}: resolução (Descomplica)", DESC.format(s=s), "comentario")
for n in (171, 172, 173, 176, 179, 180):
    novo(f"ass{n}", f"Questão {n}: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
for n in (172, 173, 174, 176, 178, 179, 180):
    novo(f"pol{n}", f"Questão {n}: resolução (Poliedro Resolve)", POL.format(n=n), "comentario")
novo("profez175", "Questão 175: resolução (Profez)", "https://profez.com.br/questoes-enem/2024/matematica/uma-industria-faz-uma-parceria-com-uma-distribuidora-de-sucos-para-lancar-no-mercado-dois", "comentario")

novo("isoperimetrica", "Desigualdade isoperimétrica (mesmo perímetro, mais lados, mais área)", "https://pt.wikipedia.org/wiki/Desigualdade_isoperim%C3%A9trica", "wikipedia")
novo("pol_regular", "Polígono regular", "https://pt.wikipedia.org/wiki/Pol%C3%ADgono_regular", "wikipedia")
novo("mru", "Movimento retilíneo uniforme", "https://pt.wikipedia.org/wiki/Movimento_retil%C3%ADneo_uniforme", "wikipedia")
novo("probabilidade", "Probabilidade", "https://pt.wikipedia.org/wiki/Probabilidade", "wikipedia")
novo("proj_paralela", "Projeção paralela (inclui a projeção ortogonal)", "https://pt.wikipedia.org/wiki/Proje%C3%A7%C3%A3o_paralela", "wikipedia")
novo("planta", "Planta (geometria descritiva): vista de cima", "https://pt.wikipedia.org/wiki/Planta_(geometria_descritiva)", "wikipedia")
novo("cilindro", "Cilindro circular reto (volume)", "https://pt.wikipedia.org/wiki/Cilindro_circular_reto", "wikipedia")
novo("circunferencia", "Circunferência (comprimento 2πr)", "https://pt.wikipedia.org/wiki/Circunfer%C3%AAncia", "wikipedia")
novo("regressao", "Regressão linear (reta de tendência)", "https://pt.wikipedia.org/wiki/Regress%C3%A3o_linear", "wikipedia")
novo("dispersao", "Gráfico de dispersão", "https://pt.wikipedia.org/wiki/Gr%C3%A1fico_de_dispers%C3%A3o", "wikipedia")
novo("funcao_afim", "Função afim", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_afim", "wikipedia")
novo("custo_fixo", "Custo fixo", "https://pt.wikipedia.org/wiki/Custo_fixo", "wikipedia")
novo("mediana", "Mediana (estatística)", "https://pt.wikipedia.org/wiki/Mediana_(estat%C3%ADstica)", "wikipedia")
novo("tend_central", "Tendência central (média, mediana e moda)", "https://pt.wikipedia.org/wiki/Tend%C3%AAncia_central", "wikipedia")
novo("combinatoria", "Combinatória (arranjos e combinações)", "https://pt.wikipedia.org/wiki/An%C3%A1lise_combinat%C3%B3ria", "wikipedia")
novo("porcentagem", "Porcentagem", "https://pt.wikipedia.org/wiki/Porcento", "wikipedia")
novo("pfc", "Princípio fundamental da contagem", "https://pt.wikipedia.org/wiki/Princ%C3%ADpio_fundamental_da_contagem", "wikipedia")

F = {
    "171": mc(
        "Um jardineiro tem **k metros** de cerca e quer cercar um jardim com a **maior área** possível. As formas permitidas: triângulo equilátero, quadrado ou hexágono regular (todas com perímetro k).\n\nA pergunta: qual forma ele escolhe e qual é a área?",
        "Calcule a área de cada forma com perímetro k:\n- **Triângulo equilátero:** lado k/3 → área = (√3/4)(k/3)² = **k²√3/36** ≈ 0,048k².\n- **Quadrado:** lado k/4 → área = (k/4)² = **k²/16** = 0,0625k².\n- **Hexágono regular:** lado k/6; é formado por 6 triângulos equiláteros de lado k/6 → área = 6 × (√3/4)(k/6)² = **k²√3/24** ≈ 0,072k².\n\nO hexágono tem a maior área: **k²√3/24**. Resposta **A**.\n\n(Regra geral: com o mesmo perímetro, o polígono regular com **mais lados** tem maior área; o limite é o círculo.)",
        {"B": "3k²√3/2 é a área de um hexágono de **lado k**, como se cada lado tivesse o comprimento total da cerca. O lado é k/6.",
         "C": "k²/16 é a área correta do quadrado, mas é menor que a do hexágono (0,0625k² contra cerca de 0,072k²).",
         "D": "k²√3/36 é a área correta do triângulo, mas é a **menor** das três.",
         "E": "k²√3/4 é a área de um triângulo de **lado k** (usa o perímetro todo como lado). Com lado k/3, a área é nove vezes menor."},
        "Com perímetro fixo, primeiro ache o **lado** de cada figura (perímetro ÷ número de lados) e só depois calcule a área. Hexágono regular = **6 triângulos equiláteros**.",
        [rec("isoperimetrica", "correta"), rec("pol_regular", "dica"), rec("ass171", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Áreas de triângulo, quadrado e hexágono regulares de mesmo perímetro"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Hexágono regular decomposto em seis triângulos equiláteros")],
        "**Objetivo:** comparar áreas de polígonos regulares com o mesmo perímetro.\n\n**O que facilita:** as alternativas já trazem as áreas; basta conferir.\n\n**O que dificulta:** usar o perímetro como lado (B, E) e comparar expressões com √3 e sem √3. As áreas foram conferidas em Python.\n\n**Fontes:** só encontramos a resolução da Plataforma Assaad desta questão; as três áreas foram calculadas e comparadas numericamente.\n\n**Dados do INEP:** H22 (utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação); dificuldade muito alta (nota 872, na escala de Matemática).",
        "Dê a cada grupo um barbante de 60 cm para formar, sobre papel quadriculado, um triângulo, um quadrado e um hexágono. Contando os quadradinhos, a turma descobre que a área cresce com o número de lados.",
        "Abelhas constroem favos hexagonais: entre as formas que cobrem um plano sem deixar buracos, o hexágono é a que delimita mais área com menos parede, economizando cera.",
        recp("isoperimetrica", "pol_regular"),
        (ASS.format(n=171),)),
    "172": mc(
        "Dois ônibus saem ao mesmo tempo de terminais opostos, a **9.000 m** de distância: A (do terminal 1) a **250 m/min** e B (do terminal 2) a **150 m/min**. Cinco câmeras cobrem o trajeto, a partir do terminal 1: I (1/5), II (3/10), III (1/10), IV (1/10) e V (3/10).\n\nA pergunta: que câmera registra o encontro dos ônibus?",
        "**1. Tempo até o encontro:** eles se aproximam a 250 + 150 = 400 m/min → 9.000 ÷ 400 = **22,5 min**.\n\n**2. Onde se encontram:** A percorre 250 × 22,5 = **5.625 m** a partir do terminal 1.\n\n**3. Trechos das câmeras (a partir do terminal 1):**\n- I: 0 a 1.800 m; II: 1.800 a 4.500 m; III: 4.500 a 5.400 m; **IV: 5.400 a 6.300 m**; V: 6.300 a 9.000 m.\n\n5.625 m está no trecho da câmera **IV**. Resposta **D**.",
        {"A": "A câmera I cobre só os primeiros 1.800 m. O encontro acontece depois da metade do percurso, porque A é mais rápido.",
         "B": "A câmera II cobre de 1.800 a 4.500 m. O ponto 3.375 m (que é a distância do encontro medida a partir do terminal 2) cai nela: é o erro de medir a posição do lado errado.",
         "C": "A câmera III vai de 4.500 a 5.400 m; o encontro (5.625 m) fica pouco depois do fim dela.",
         "E": "A câmera V cobre de 6.300 m ao terminal 2; o encontro acontece antes."},
        "Em encontro de móveis em sentidos opostos, **some as velocidades** para achar o tempo. Depois calcule a posição a partir de **um mesmo terminal** e transforme as frações em metros.",
        [rec("mru", "correta"), rec("ass172", "analise", "Plataforma Assaad"), rec("desc172", "B", "Descomplica"), rec("pol172", "correta", "Poliedro")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Encontro de dois móveis com velocidades constantes"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Frações do percurso convertidas em trechos (em metros)")],
        "**Objetivo:** calcular o ponto de encontro de dois móveis e localizá-lo em trechos dados por frações.\n\n**O que facilita:** números que dão resultado exato (22,5 min).\n\n**O que dificulta:** converter as frações acumuladas em posições e medir a partir do terminal certo. A posição a partir do terminal 2 (3.375 m) cai na câmera II, conferido em Python.\n\n**Dados do INEP:** H17 (analisar informações envolvendo a variação de grandezas como recurso para a construção de argumentação); dificuldade mediana (nota 725, na escala de Matemática).",
        "Dois alunos caminham um em direção ao outro num corredor marcado com fita a cada metro, um rápido e um lento. Antes, a turma calcula onde vão se encontrar; depois confere.",
        "Sistemas de monitoramento de transporte usam câmeras e GPS para acompanhar ônibus em tempo real e informar previsões de chegada aos passageiros.",
        recp("mru"),
        (DESC.format(s=DS[172]), ASS.format(n=172), POL.format(n=172))),
    "173": mc(
        "Uma empresa tem 400 funcionários: administrativo (80), logística (120) e produção (200). O gráfico mostra a porcentagem de cada faixa etária em cada setor. Um funcionário será sorteado.\n\nA pergunta: em que faixa etária é mais provável que esteja o sorteado, e por quê?",
        "A faixa mais provável é a que tem **mais funcionários no total**. Transforme as porcentagens em pessoas:\n- **Até 25 anos:** 20% de 80 + 25% de 120 + 40% de 200 = 16 + 30 + 80 = **126**.\n- **Entre 25 e 45:** 30% de 80 + 40% de 120 + 35% de 200 = 24 + 48 + 70 = **142**.\n- **A partir de 45:** 50% de 80 + 35% de 120 + 25% de 200 = 40 + 42 + 50 = **132**.\n\nA maior quantidade está **entre 25 e 45 anos** (142 de 400). Resposta **A**.",
        {"B": "A faixa está certa, mas a justificativa não: comparar porcentagens com \"mínimos de cada setor\" não define a probabilidade. O que importa é o número total de pessoas da faixa.",
         "C": "Porcentagens que crescem com o tamanho do setor não garantem o maior total. A faixa até 25 anos tem 126 pessoas, menos que as outras duas.",
         "D": "É verdade que a produção tem metade dos funcionários e que lá predominam os de até 25 anos (80), mas no total essa faixa soma 126, menos que 142.",
         "E": "Somar porcentagens de setores com tamanhos diferentes não faz sentido: 50% de 80 é bem menos gente que 50% de 200. A faixa a partir de 45 anos tem 132 pessoas."},
        "Porcentagens de **grupos de tamanhos diferentes** não se somam. Converta em **quantidades** antes de comparar.",
        [rec("probabilidade", "correta"), rec("ass173", "E", "Plataforma Assaad"), rec("desc173", "analise", "Descomplica"), rec("pol173", "D", "Poliedro")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade proporcional à quantidade de casos em cada faixa"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Gráfico de barras empilhadas com porcentagens por setor")],
        "**Objetivo:** converter porcentagens de grupos diferentes em quantidades para comparar probabilidades.\n\n**O que facilita:** as contas são simples.\n\n**O que dificulta:** a alternativa E soma porcentagens (erro clássico), e D usa um argumento parcialmente verdadeiro (o maior setor). Os totais por faixa foram conferidos em Python.\n\n**Dados do INEP:** H29 (utilizar conhecimentos de estatística e probabilidade como recurso para a construção de argumentação); dificuldade mediana (nota 691, na escala de Matemática).",
        "Mostre manchetes que somam porcentagens de bases diferentes (\"50% aqui e 30% ali\") e peça que os alunos refaçam com números absolutos. Depois aplique ao gráfico da questão.",
        "Pesquisas do IBGE apresentam dados por faixa etária e por setor; comparar porcentagens sem olhar o tamanho de cada grupo é uma fonte comum de conclusões erradas.",
        recp("probabilidade"),
        (DESC.format(s=DS[173]), ASS.format(n=173), POL.format(n=173))),
    "174": mc(
        "Num jogo, um personagem percorre ABCDEF entre duas paredes paralelas e o chão: **A, D e E** estão no plano de uma parede (a da direita); **B e C** no plano da outra (a da esquerda); **F** no chão. O trecho **BC é vertical**, e **D e E** estão em profundidades diferentes na parede direita.\n\nA pergunta: qual é a **projeção ortogonal** da trajetória no chão (vista de cima)?",
        "Projetar no chão é \"olhar de cima\": a altura desaparece e só ficam a posição lateral e a profundidade.\n- Pontos da parede **direita** (A, D, E) caem na **borda direita** do desenho; pontos da parede **esquerda** (B, C), na **borda esquerda**.\n- **BC é vertical:** B e C caem **no mesmo ponto** (o trecho vira um ponto).\n- **DE fica na parede direita, mas muda de profundidade:** vira um **segmento sobre a borda direita**.\n- **F** está no chão, na frente: fica como está.\n\nO desenho certo: de A (direita, ao fundo) até B = C (esquerda), daí até D (direita), um trecho ao longo da borda direita até E, e então até F (frente, no meio). É o desenho **C**.",
        {"A": "Não mostra o trecho DE ao longo da borda direita (como se D e E estivessem na mesma posição vista de cima), e o trecho até D aparece paralelo à frente.",
         "B": "Liga D diretamente a F, sem o segmento DE sobre a borda direita. Mas D e E estão em profundidades diferentes, então DE aparece na vista de cima.",
         "D": "Mostra um segmento sobre a borda **esquerda**, como se B e C tivessem profundidades diferentes. Como BC é vertical, B e C se projetam no mesmo ponto.",
         "E": "O trecho que sai da borda esquerda vai reto, paralelo à frente, até a borda direita, o que não corresponde à mudança de profundidade entre C e D mostrada na figura."},
        "Na projeção sobre o chão, **segmentos verticais viram pontos** e pontos de uma parede ficam sobre a linha dessa parede. Confira primeiro esses dois detalhes.",
        [rec("proj_paralela", "correta"), rec("planta", "dica"), rec("pol174", "D", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Projeção ortogonal de uma trajetória espacial sobre um plano (vista superior)")],
        "**Objetivo:** visualizar a projeção ortogonal de uma linha poligonal no espaço.\n\n**O que facilita:** as paredes têm malha quadriculada que ajuda a localizar os pontos.\n\n**O que dificulta:** lembrar que segmentos verticais se tornam pontos (elimina D) e que DE, oblíquo na parede, vira segmento (elimina B).\n\n**Fontes:** só encontramos a resolução do Poliedro desta questão; a ficha foi feita pela imagem da prova, verificando ponto a ponto a projeção.\n\n**Dados do INEP:** H6 (interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no espaço bidimensional); dificuldade mediana (nota 711, na escala de Matemática).",
        "Monte o cenário com uma caixa de sapato aberta e um arame dobrado no formato da trajetória. Ilumine de cima com a lanterna do celular e desenhe a sombra no fundo: é a projeção.",
        "Plantas baixas de arquitetura e mapas são projeções ortogonais: mostram a posição dos elementos vistos de cima, sem a altura.",
        recp("proj_paralela", "planta"),
        (POL.format(n=174),)),
    "175": mc(
        "Uma folha retangular de alumínio de **10 cm × 20 cm** vira a lateral de um cilindro. Há duas opções: enrolar de forma que a **altura seja 20 cm** (e a circunferência da base, 10 cm) ou que a **altura seja 10 cm** (e a circunferência, 20 cm).\n\nA pergunta: qual o volume da embalagem de maior capacidade?",
        "O lado que contorna a base é o **comprimento da circunferência**: 2πr = C → r = C ÷ (2π).\n\n**Embalagem 1** (C = 10, h = 20): r = 5/π → V = π × (25/π²) × 20 = **500/π** cm³.\n**Embalagem 2** (C = 20, h = 10): r = 10/π → V = π × (100/π²) × 10 = **1.000/π** cm³.\n\nA maior é a segunda: **1.000/π cm³** (cerca de 318 cm³). Resposta **D**.",
        {"A": "4.000π aparece usando **20 como raio** e 10 como altura (π × 20² × 10). Mas 20 cm é a circunferência, não o raio.",
         "B": "2.000π aparece usando **10 como raio** e 20 como altura (π × 10² × 20). Também confunde circunferência com raio.",
         "C": "4.000/π aparece usando r = 20/π (como se a circunferência fosse πr, sem o 2): π × (20/π)² × 10. O comprimento da circunferência é 2πr.",
         "E": "500/π é o volume da **outra** embalagem (altura 20 cm), que é a menor."},
        "Ao enrolar uma folha num cilindro, um lado vira a **altura** e o outro vira o **comprimento da circunferência (2πr)**. Encontre r a partir disso.",
        [rec("cilindro", "correta"), rec("circunferencia", "dica"), rec("profez175", "analise", "Profez")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume de cilindro formado por uma folha retangular enrolada"),
         cl(MAT, "Conhecimentos geométricos", "circunferências", "Raio a partir do comprimento da circunferência (r = C/2π)")],
        "**Objetivo:** relacionar a planificação lateral do cilindro com o raio e calcular volumes.\n\n**O que facilita:** só há duas possibilidades.\n\n**O que dificulta:** usar as medidas da folha como raio (A, B) ou esquecer o 2 de 2πr (C). As origens de A, B, C e E foram conferidas em Python.\n\n**Fontes:** usamos a resolução do Profez; a página do Descomplica encontrada para \"questão 175\" tem endereço de outra questão e não foi usada. A conta foi refeita para as duas embalagens.\n\n**Dados do INEP:** H12 (resolver situação-problema que envolva medidas de grandezas); dificuldade mediana (nota 751, na escala de Matemática).",
        "Enrole duas folhas A4 iguais, uma \"em pé\" e outra \"deitada\", feche com fita e encha de arroz. A mais baixa e larga guarda mais: o raio pesa ao quadrado no volume.",
        "Fabricantes de latas e embalagens escolhem proporções entre altura e raio levando em conta material gasto, volume e facilidade de empilhar.",
        recp("cilindro", "circunferencia"),
        ("https://profez.com.br/questoes-enem/2024/matematica/uma-industria-faz-uma-parceria-com-uma-distribuidora-de-sucos-para-lancar-no-mercado-dois",)),
    "176": mc(
        "Um gráfico mostra as receitas anuais de uma indústria de 2014 a 2021 (pontos) e uma **reta de tendência**. A reta passa, por exemplo, por cerca de **4 milhões em 2014**, **5 milhões em 2017** e **6 milhões em 2020**.\n\nA pergunta: qual a estimativa de receita para **2026** pela reta?",
        "**1. Inclinação da reta:** de 2014 a 2020 (6 anos) a reta sobe de 4 para 6 milhões: 2 milhões em 6 anos → **1 milhão a cada 3 anos** (1/3 por ano).\n\n**2. Até 2026:** de 2020 a 2026 são 6 anos → mais 2 milhões.\n\nEstimativa: 6 + 2 = **8 milhões de reais**. Resposta **B**.",
        {"A": "7 milhões é o valor da reta em **2023** (3 anos depois de 2020), não em 2026.",
         "C": "Não encontramos uma conta com a reta que leve a 9 milhões; ele corresponderia a 2029 pela mesma reta.",
         "D": "Não encontramos uma conta com a reta que leve a 10 milhões. Usar os pontos (e não a reta) também não leva a esse valor de forma direta.",
         "E": "Não encontramos uma conta com a reta que leve a 11 milhões."},
        "Use a **reta** (não os pontos) e escolha dois pontos dela que caiam em valores \"redondos\" da malha. Calcule quanto ela sobe por ano e prolongue.",
        [rec("regressao", "correta"), rec("dispersao", "dica"), rec("ass176", "analise", "Plataforma Assaad"), rec("pol176", "A", "Poliedro")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Extrapolação de reta de tendência"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Gráfico de dispersão com reta de tendência")],
        "**Objetivo:** ler a inclinação de uma reta num gráfico e extrapolar.\n\n**O que facilita:** a reta passa por pontos da malha (2017, 5) e (2020, 6).\n\n**O que dificulta:** o eixo horizontal termina em 2021; é preciso prolongar a reta mentalmente. Usar os pontos (que oscilam) em vez da reta leva a estimativas erradas.\n\n**Dados do INEP:** H24 (utilizar informações expressas em gráficos ou tabelas para fazer inferências); dificuldade mediana (nota 688, na escala de Matemática).",
        "Peça que os alunos coloquem uma régua sobre a reta impressa e prolonguem até 2026. Depois façam a conta e comparem. Discuta por que previsões de longo prazo com tendências são arriscadas.",
        "Empresas e governos usam linhas de tendência para projetar receitas, população e demanda de energia; as projeções são revisadas quando surgem dados novos.",
        recp("regressao", "dispersao"),
        (ASS.format(n=176), POL.format(n=176))),
    "177": mc(
        "O custo de produzir mochilas é **custo fixo + custo por mochila** (cresce de forma linear). A tabela dá: 30 mochilas → R$ 1.050,00; 50 → R$ 1.650,00; 100 → R$ 3.150,00.\n\nA pergunta: quanto custa produzir **80** mochilas?",
        "**1. Custo por mochila:** de 30 para 50 mochilas (+20), o custo sobe 1.650 − 1.050 = 600 → **R$ 30,00 por mochila**.\n\n**2. Custo fixo:** 1.050 − 30 × 30 = **R$ 150,00**. (Confere com 100: 150 + 3.000 = 3.150.)\n\n**3. Para 80:** 150 + 80 × 30 = **R$ 2.550,00**. Resposta **C**.",
        {"A": "R$ 2.400,00 = 80 × 30: só o custo variável. Faltou o custo fixo de R$ 150,00.",
         "B": "R$ 2.520,00 = 80% de 3.150 (regra de três a partir de 100 mochilas). Como há custo fixo, o custo **não** é proporcional à quantidade.",
         "D": "Não encontramos uma conta com os dados que leve a R$ 2.700,00.",
         "E": "R$ 2.800,00 = 1.050 × 80/30 (regra de três a partir de 30 mochilas). O custo fixo seria \"multiplicado\" junto, o que é errado."},
        "Custo **linear com parte fixa** não é proporcional: use a diferença entre dois valores para achar o custo unitário e depois descubra o fixo.",
        [rec("funcao_afim", "correta"), rec("custo_fixo", "dica"), rec("desc177", "analise", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim de custo: coeficiente angular e parte fixa a partir de uma tabela")],
        "**Objetivo:** determinar uma função afim a partir de pontos de uma tabela.\n\n**O que facilita:** os números dão valores inteiros.\n\n**O que dificulta:** a tentação da regra de três (B, E), que ignora o custo fixo. As origens de A, B e E foram conferidas em Python; para D não encontramos.\n\n**Dados do INEP:** H25 (resolver problema com dados apresentados em tabelas ou gráficos); dificuldade mediana (nota 725, na escala de Matemática).",
        "Compare a conta de luz (com taxa mínima) com uma tabela de preços proporcional. Os alunos mostram, com exemplos, por que dobrar o consumo não dobra a conta quando há parte fixa.",
        "Pequenos produtores usam esse raciocínio para formar preços: diluir o custo fixo em mais unidades reduz o custo médio de cada produto.",
        recp("funcao_afim", "custo_fixo"),
        (DESC.format(s=DS[177]),)),
    "178": mc(
        "As médias mensais de umidade relativa do ar de maio a outubro foram: **66, 64, 54, 46, 60, 64** (%).\n\nA pergunta: qual é a **mediana**?",
        "**1. Ordenar:** 46, 54, 60, 64, 64, 66.\n**2. Número par de dados (6):** a mediana é a média dos dois do meio: (60 + 64) ÷ 2 = **62%**. Resposta **E**.",
        {"A": "Não encontramos uma conta com os dados que leve a 56%. Sem ordenar, os dois valores do meio seriam 54 e 46 (média 50), e não 56.",
         "B": "Não encontramos uma conta com os dados que leve a 58%.",
         "C": "59% é a **média** aritmética (354 ÷ 6), não a mediana.",
         "D": "60% é o 3º valor da lista ordenada; com seis dados, a mediana é a média do 3º e do 4º (60 e 64)."},
        "Mediana: **ordene primeiro**. Com quantidade **par** de dados, tire a média dos dois centrais.",
        [rec("mediana", "correta"), rec("tend_central", "C"), rec("desc178", "analise", "Descomplica"), rec("pol178", "D", "Poliedro")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Mediana de seis valores (média dos dois centrais)")],
        "**Objetivo:** calcular a mediana de um conjunto com quantidade par de dados.\n\n**O que facilita:** são só seis valores.\n\n**O que dificulta:** esquecer de ordenar ou de tirar a média dos dois centrais (D), ou calcular a média (C). Conferimos em Python C e D; para A e B não encontramos origem.\n\n**Dados do INEP:** H27 (calcular medidas de tendência central ou de dispersão de um conjunto de dados expressos em uma tabela de frequências de dados agrupados (não em classes) ou em gráficos); dificuldade fácil (nota 595, na escala de Matemática).",
        "Peça que os alunos anotem a umidade do ar da cidade por uma semana (aplicativo de previsão do tempo) e calculem média e mediana. Discuta qual representa melhor a semana se houver um dia muito chuvoso.",
        "Em períodos secos, a umidade relativa no Centro-Oeste pode cair abaixo de 20%, nível considerado de alerta pela Defesa Civil; a mediana mensal ajuda a caracterizar essas estações.",
        recp("mediana", "tend_central"),
        (DESC.format(s=DS[178]), POL.format(n=178))),
    "179": mc(
        "Um serviço de **R$ 71.250,00** destina **40%** a três engenheiros, divididos **proporcionalmente às horas** trabalhadas:\n- I: 4 dias × 5,5 h;\n- II: 5 dias × 4 h;\n- III: 6 dias × 2,5 h.\n\nA pergunta: qual a **maior diferença** entre os valores recebidos por dois engenheiros?",
        "**1. Total a dividir:** 40% de 71.250 = **R$ 28.500,00**.\n\n**2. Horas:** I = 22 h; II = 20 h; III = 15 h. Total = **57 h**.\n\n**3. Valor por hora:** 28.500 ÷ 57 = **R$ 500,00**.\n\n**4. Pagamentos:** I = 11.000; II = 10.000; III = 7.500.\n\n**5. Maior diferença:** entre I e III: 11.000 − 7.500 = **R$ 3.500,00**. Resposta **C**.",
        {"A": "R$ 1.000,00 é a diferença entre I e II, que é a **menor**, não a maior.",
         "B": "Não encontramos uma conta com os dados que leve a R$ 1.500,00. A diferença entre II e III é R$ 2.500,00.",
         "D": "Não encontramos uma conta com os dados que leve a R$ 3.800,00.",
         "E": "Não encontramos uma conta com os dados que leve a R$ 5.250,00. Ele é maior que qualquer diferença possível com os 40% divididos (máximo de R$ 3.500,00)."},
        "Em divisão proporcional, ache o **valor por unidade** (aqui, por hora): total a dividir ÷ total de horas. Cuidado com \"5 horas e meia\" = 5,5 h.",
        [rec("porcentagem", "dica"), rec("ass179", "analise", "Plataforma Assaad"), rec("desc179", "correta", "Descomplica"), rec("pol179", "A", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Divisão em partes diretamente proporcionais às horas trabalhadas"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "40% de um valor total")],
        "**Objetivo:** fazer uma divisão proporcional com porcentagem e horas fracionárias.\n\n**O que facilita:** o valor por hora dá exato (R$ 500,00).\n\n**O que dificulta:** são várias etapas e a pergunta é sobre a **maior diferença**, não sobre um pagamento. A diferença I − II (A) e os pagamentos foram conferidos em Python; para B, D e E não encontramos origem.\n\n**Dados do INEP:** H16 (resolver situação-problema envolvendo a variação de grandezas, direta ou inversamente proporcionais); dificuldade alta (nota 768, na escala de Matemática).",
        "Simule a divisão de um prêmio de gincana entre equipes proporcionalmente aos pontos. Depois troque para divisão por horas de trabalho e compare com dividir igualmente.",
        "Divisões proporcionais aparecem em rateios de despesas de condomínio (por fração ideal) e na distribuição de lucros entre sócios.",
        recp("porcentagem"),
        (DESC.format(s=DS[179]), ASS.format(n=179), POL.format(n=179))),
    "180": mc(
        "Um hospital tem **7 cardiologistas** e **6 neurologistas**. A equipe terá **5 médicos**, com **pelo menos 3 cardiologistas**.\n\nA pergunta: qual expressão dá o número de equipes possíveis?",
        "\"Pelo menos 3 cardiologistas\" significa três casos (a ordem não importa: usam-se **combinações**):\n- **3 cardio + 2 neuro:** C(7,3) × C(6,2) = 7!/(3!·4!) × 6!/(2!·4!);\n- **4 cardio + 1 neuro:** C(7,4) × C(6,1) = 7!/(4!·3!) × 6!/(1!·5!);\n- **5 cardio + 0 neuro:** C(7,5) × C(6,0) = 7!/(5!·2!) × 6!/(0!·6!).\n\nEm cada caso **multiplica-se** (escolher cardiologistas **e** neurologistas) e os casos se **somam** (um **ou** outro). É a expressão **E** (total: 525 + 210 + 21 = 756 equipes).",
        {"A": "7!/4! × 6!/4! são **arranjos** (a ordem importaria) e cobrem só um caso. Numa equipe a ordem não importa.",
         "B": "C(7,3) × C(6,2) é apenas o caso de **exatamente** 3 cardiologistas. Faltam os casos com 4 e 5.",
         "C": "Soma combinações soltas: não multiplica as escolhas de cardiologistas pelas de neurologistas dentro de cada caso.",
         "D": "Troca as operações: soma dentro de cada caso e multiplica os casos entre si. O correto é multiplicar dentro e somar entre os casos."},
        "\"Pelo menos\" → separe em **casos** e **some**. Dentro de cada caso, escolhas simultâneas se **multiplicam**. Grupo sem ordem → **combinação**.",
        [rec("combinatoria", "correta"), rec("pfc", "dica"), rec("ass180", "analise", "Plataforma Assaad"), rec("pol180", "B", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Combinações com condição \"pelo menos\": soma de casos e produto dentro de cada caso")],
        "**Objetivo:** montar a contagem de comissões com restrição \"pelo menos\".\n\n**O que facilita:** as alternativas mostram as expressões; não é preciso calcular.\n\n**O que dificulta:** organizar os três casos e usar soma × produto no lugar certo (D inverte). O total (756) foi conferido em Python.\n\n**Dados do INEP:** H2 (identificar padrões numéricos ou princípios de contagem); dificuldade alta (nota 814, na escala de Matemática).",
        "Com fichas de duas cores (7 vermelhas e 6 azuis), os alunos montam equipes de 5 com pelo menos 3 vermelhas e listam os tipos possíveis (3+2, 4+1, 5+0). Depois calculem cada caso.",
        "Escalas de plantão em hospitais combinam profissionais de especialidades diferentes com exigências mínimas de cada uma, um problema de contagem e de organização real.",
        recp("combinatoria", "pfc"),
        (ASS.format(n=180), POL.format(n=180))),
}

if __name__ == "__main__":
    salvar(PROVA, F)

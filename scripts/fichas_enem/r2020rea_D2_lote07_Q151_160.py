#!/usr/bin/env python3
"""ENEM 2020, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 151 a 160."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_reaplicacao_D2_CD7"
MAT = "Matemática"

# Na 1ª sessão a cota de buscas acabou antes deste lote; cada questão foi resolvida por dois
# caminhos (regra 8). Os links abaixo foram achados depois, na revisão.
# Resoluções publicadas que apareceram nos resultados do WebSearch (revisão de links)
ASS = {
    151: "https://plataformaassaad.com.br/?p=22337",
    152: "https://plataformaassaad.com.br/?p=22339",
    153: "https://plataformaassaad.com.br/?p=22349",
    154: "https://plataformaassaad.com.br/?p=22348",
    155: "https://plataformaassaad.com.br/?p=22347",
    156: "https://plataformaassaad.com.br/?p=22346",
    157: "https://plataformaassaad.com.br/?p=22345",
    158: "https://plataformaassaad.com.br/?p=22344",
    159: "https://plataformaassaad.com.br/?p=22343",
    160: "https://plataformaassaad.com.br/?p=22342",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2020 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")
AG = {
    155: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/notacao-cientifica/04-enem-ppl-2020-se-a-tartaruga-a-lesma-e-o-caramujo-apostassem-uma-corrida-a-lesma-chegaria-em-ultimo-lugar-o.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM PPL 2020, questão {n} (caderno azul): resolução (Projeto Agatha)", u, "comentario")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra

SEM = ("\n\n**Resolução publicada:** a resolução comentada da Plataforma Assaad está nos recursos; "
       "a resposta desta ficha foi conferida aqui por dois caminhos (descritos acima) e bate com o gabarito oficial.")


F = {
    "151": mc(
        "Um síndico precisa de **3 galões de T1**, **1 de T2** e **2 de T3**. Preços (R$) em cinco lojas:\n- Loja 1: T1 82; T2 134; T3 202\n- Loja 2: 80; 122; 214\n- Loja 3: 85; 115; 209\n- Loja 4: 88; 132; 199\n- Loja 5: 90; 116; 202\n\nEle compra tudo numa loja só, a de **menor preço médio por galão** da compra.\n\nA pergunta: que loja ele escolhe?",
        "Como são sempre **6 galões**, o menor preço médio por galão é o da loja com **menor total**.\n\n- Loja 1: 3×82 + 134 + 2×202 = 246 + 134 + 404 = **784**\n- Loja 2: 240 + 122 + 428 = 790\n- Loja 3: 255 + 115 + 418 = 788\n- Loja 4: 264 + 132 + 398 = 794\n- Loja 5: 270 + 116 + 404 = 790\n\nMenor total: **loja 1** (média 784 ÷ 6 ≈ R$ 130,67 por galão). Resposta **A**.",
        {"B": "A loja 2 tem o T1 mais barato (R$ 80), mas o T3 caro (R$ 214) pesa nos 2 galões: total R$ 790.",
         "C": "A loja 3 tem o T2 mais barato, mas total R$ 788. Pela média **simples** dos três preços (sem pesos), ela fica em 2º lugar (136,33).",
         "D": "A loja 4 tem o T3 mais barato, mas o maior total: R$ 794.",
         "E": "A loja 5 tem a menor média **simples** dos três preços ((90 + 116 + 202) ÷ 3 = 136), mas a compra tem 3 galões de T1, o mais caro nela; total R$ 790 (conta conferida)."},
        "É uma **média ponderada**: multiplique cada preço pela quantidade de galões antes de somar.",
        [rec("ass151", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média ponderada do preço por galão"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela de preços")],
        "**Objetivo:** comparar custos com pesos diferentes (média ponderada).\n\n**O que facilita:** o número de galões é o mesmo em todas as lojas.\n\n**O que dificulta:** quem faz a média simples dos três preços escolhe a loja 5 (E). Conferi por dois caminhos: totais ponderados (784 é o menor) e diferenças em relação à loja 1 (todas as outras ficam R$ 4 a R$ 10 acima).\n\n**Dados do INEP:** H29 (utilizar informações expressas em gráficos ou tabelas para fazer inferências); mediana (nota 712)." + SEM,
        "Peça que a turma calcule as médias simples e ponderadas e discuta por que dão lojas diferentes.",
        "Aplicativos de comparação de preços fazem essa conta automaticamente para uma lista de compras inteira.",
        recp("ass151"),
        fontes(151)),
    "152": mc(
        "Cada receita de doce usa **4/5 kg de amendoim** (R$ 10,00/kg) e **1/5 kg de açúcar** (R$ 2,00/kg). O açúcar subiu para **R$ 2,20/kg**. Para manter o **mesmo custo** por receita, a doceira negocia desconto no amendoim.\n\nA pergunta: qual deve ser o novo preço do kg de amendoim?",
        "**1. Custo original:** 0,8 × 10 + 0,2 × 2 = 8 + 0,40 = **R$ 8,40**.\n\n**2. Novo custo do açúcar:** 0,2 × 2,20 = R$ 0,44 (subiu R$ 0,04 por receita).\n\n**3. Amendoim:** 0,8·x + 0,44 = 8,40 → 0,8·x = 7,96 → **x = R$ 9,95**. Resposta **E**.\n\n*Outro caminho:* o aumento de R$ 0,04 por receita deve sair do amendoim: 0,04 ÷ 0,8 = R$ 0,05 a menos por kg → 10 − 0,05 = 9,95.",
        {"A": "R$ 9,20 = 10 − 4 × 0,20: usa a proporção 4 : 1 (amendoim : açúcar) ao contrário, **multiplicando** o aumento de R$ 0,20/kg por 4 em vez de dividir (o certo é 0,20 ÷ 4 = 0,05) (conta conferida). Com esse preço a receita ficaria R$ 0,60 mais barata.",
         "B": "R$ 9,75 = 10 − 0,20 ÷ 0,8: usa o aumento por **kg** de açúcar (R$ 0,20) em vez do aumento por receita (R$ 0,04) (conta conferida).",
         "C": "R$ 9,80 = 10 − 0,20: tira do amendoim o mesmo valor por kg que o açúcar subiu, ignorando as quantidades (conferido).",
         "D": "R$ 9,84 = 10 − 0,8 × 0,20: multiplica o aumento pela quantidade de **amendoim** em vez da de açúcar (conferido)."},
        "Calcule quanto a receita ficou **mais cara** (só 1/5 kg de açúcar subiu) e tire isso dos 4/5 kg de amendoim.",
        [rec("ass152", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação do 1º grau para manter o custo de uma receita"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Operações com frações e decimais")],
        "**Objetivo:** montar uma equação de custo com frações.\n\n**O que facilita:** o contexto é simples.\n\n**O que dificulta:** considerar as quantidades (1/5 e 4/5 kg). Todos os distratores (A, B, C e D) foram reproduzidos em Python. Conferi por dois caminhos (equação completa e compensação do aumento).\n\n**Dados do INEP:** H5 (avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos); mediana (nota 713)." + SEM,
        "Peça que a turma calcule o custo de uma receita caseira com preços atuais e simule o aumento de um ingrediente.",
        "Pequenos produtores de alimentos precisam recalcular custos sempre que um insumo sobe; é a base da formação de preço.",
        recp("ass152"),
        fontes(152)),
    "153": mc(
        "Produtos concentrados de duas marcas, A e B, com preço de 1 L e rendimento (litros prontos):\n- Sabão líquido: A R$ 6,00 (3 L); B R$ 5,10 (2,5 L)\n- Alvejante: A R$ 4,50 (12 L); B R$ 3,00 (9 L)\n- Amaciante: A R$ 4,50 (7 L); B R$ 5,00 (6 L)\n- Detergente: A R$ 1,60 (3 L); B R$ 2,20 (4 L)\n\nO consumidor escolhe, para cada produto, a marca de **menor custo por litro rendido**.\n\nA pergunta: que marcas ele compra, na ordem?",
        "Custo por litro rendido = preço ÷ rendimento:\n- Sabão: A 6,00/3 = **2,00**; B 5,10/2,5 = 2,04 → **A**\n- Alvejante: A 4,50/12 = 0,375; B 3,00/9 ≈ **0,333** → **B**\n- Amaciante: A 4,50/7 ≈ **0,643**; B 5,00/6 ≈ 0,833 → **A**\n- Detergente: A 1,60/3 ≈ **0,533**; B 2,20/4 = 0,55 → **A**\n\nOrdem: **A, B, A, A**. Resposta **B**.",
        {"A": "A, A, A, B escolhe pelo **maior rendimento** só, sem olhar o preço (conferido: A rende mais nos três primeiros e B no detergente).",
         "C": "B, B, B, A não segue nenhum critério consistente; erra o sabão e o amaciante.",
         "D": "Escolher sempre B ignora as contas: B só é melhor no alvejante.",
         "E": "B, B, A, A escolhe pelo **menor preço** de embalagem, sem considerar o rendimento (conferido)."},
        "Divida o **preço pelo rendimento** em cada linha e escolha o menor resultado.",
        [rec("ass153", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Custo por litro rendido de produtos concentrados")],
        "**Objetivo:** comparar razões preço/rendimento.\n\n**O que facilita:** são só quatro comparações.\n\n**O que dificulta:** casos muito próximos (sabão: 2,00 × 2,04; detergente: 0,533 × 0,55). Conferi por dois caminhos: dividindo preço por rendimento e calculando quanto rende cada real (rendimento ÷ preço), que dá a mesma escolha.\n\n**Dados do INEP:** H26 (analisar informações envolvendo a variação de grandezas como recurso para a construção de argumentação); mediana (nota 770)." + SEM,
        "Leve embalagens de produtos concentrados e calcule com a turma o custo por litro pronto.",
        "Produtos concentrados reduzem plástico e transporte; o rótulo informa a diluição, que muda o custo real.",
        recp("ass153"),
        fontes(153)),
    "154": mc(
        "A cúpula do MAC de Niterói é modelada como um **tronco de cone** invertido: **base maior com diâmetro 50 m** (em cima), **12 m** entre as bases, e a lateral faz **60°** com o piso. O piso do **pátio** é a base menor. Use √3 ≈ 1,7 e π = 3.\n\nA pergunta: em que intervalo está a área do pátio (m²)?",
        "**1. Recuo horizontal da parede:** num corte, a parede forma um triângulo retângulo com altura 12 m e ângulo de 60° com o chão. Cateto horizontal: x = 12 ÷ tg 60° = 12 ÷ 1,7 ≈ **7,06 m**.\n\n**2. Raio do pátio:** 25 − 7,06 ≈ **17,94 m**.\n\n**3. Área:** 3 × 17,94² ≈ **966 m²**, no intervalo **[900, 1 000]**. Resposta **D**.\n\n*Conferência:* com √3 = 1,732 o raio dá 18,07 m e a área ≈ 980 m², ainda no mesmo intervalo.",
        {"A": "[100, 200] contém o **comprimento** da borda do pátio (2 × 3 × 17,94 ≈ 108 m), não a área (conferido).",
         "B": "[300, 400]: usa a **geratriz** 12 ÷ sen 60° ≈ 14,1 m como recuo → raio 10,9 m → área ≈ 355 m² (conferido).",
         "C": "[600, 700]: usa 12 × sen 60° ≈ 10,2 m como recuo → raio 14,8 m → área ≈ 657 m² (conferido).",
         "E": "[1 000, 1 100]: usa 12 × cos 60° = 6 m como recuo → raio 19 m → área 1 083 m² (conferido)."},
        "No corte do tronco de cone, a altura (12 m) é o cateto **oposto** ao ângulo de 60°. O recuo é o cateto **adjacente**: use a tangente.",
        [rec("ass154", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "trigonometria do ângulo agudo", "Tangente de 60° no corte de um tronco de cone"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área do círculo da base menor")],
        "**Objetivo:** usar trigonometria no triângulo retângulo para achar o raio da base menor e calcular a área.\n\n**O que facilita:** π = 3 e √3 = 1,7.\n\n**O que dificulta:** escolher a razão trigonométrica certa; cada escolha errada cai num intervalo diferente (B, C e E, todos reproduzidos em Python). Conferi por dois caminhos: tg 60° e semelhança com o triângulo 30-60-90 (catetos na razão 1 : √3).\n\n**Dados do INEP:** H8 (resolver situação-problema que envolva conhecimentos geométricos de espaço e forma); difícil (nota 838)." + SEM,
        "Desenhe o corte vertical do tronco no quadro e marque cateto oposto, adjacente e hipotenusa em relação ao ângulo de 60°.",
        "O MAC de Niterói, de Oscar Niemeyer (1996), é um dos edifícios mais conhecidos da arquitetura moderna brasileira.",
        recp("ass154"),
        fontes(154)),
    "155": mc(
        "A lesma mais rápida registrada fez **16,5 cm por minuto**. Para comparar com outros animais em **metro por segundo**, é preciso um fator de conversão.\n\nA pergunta: qual é esse fator? (A 10⁻² × 60⁻²; B 10⁻² × 60⁻¹; C 10⁻² × 60; D 10⁻³ × 60⁻¹; E 10⁻³ × 60)",
        "**1. cm → m:** 1 cm = 10⁻² m.\n\n**2. por minuto → por segundo:** 1 min = 60 s, então \"por minuto\" = \"por 60 segundos\": divide-se por 60 (multiplica por 60⁻¹).\n\nFator: **10⁻² × 60⁻¹**. Ex.: 16,5 cm/min = 16,5 × 10⁻² ÷ 60 ≈ 0,00275 m/s. Resposta **B**.",
        {"A": "60⁻² divide por 3 600, como se fosse converter minutos em horas ou elevar ao quadrado; o tempo aparece só uma vez (por minuto).",
         "C": "Multiplica por 60: confunde o sentido da conversão. Andar 16,5 cm num minuto é andar **menos** em um segundo.",
         "D": "10⁻³ seria para converter **milímetro** em metro, não centímetro.",
         "E": "Erra as duas partes: usa 10⁻³ (milímetro) e multiplica por 60."},
        "Pergunte-se: em **1 segundo** a lesma anda mais ou menos que em 1 minuto? E 1 cm é que fração do metro?",
        [rec("ass155", "correta", "Plataforma Assaad"), rec("ag155", "analise", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de cm/min para m/s"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Potências de expoente negativo")],
        "**Objetivo:** montar um fator de conversão de velocidade com potências.\n\n**O que facilita:** as alternativas isolam as duas partes (comprimento e tempo).\n\n**O que dificulta:** o sentido da conversão do tempo (dividir, não multiplicar). Conferi por dois caminhos: análise dimensional e conta numérica (16,5 cm/min ≈ 0,00275 m/s = 16,5 × 10⁻²/60).\n\n**Dados do INEP:** H10 (identificar relações entre grandezas e unidades de medida); mediana (nota 740)." + SEM,
        "Peça que a turma converta a própria velocidade de caminhada de km/h para m/s e depois para cm/min.",
        "Comparar velocidades em unidades diferentes é comum em reportagens de ciência; erros de conversão geram números absurdos.",
        recp("ass155", "ag155"),
        fontes(155)),
    "156": mc(
        "Diplomas validados de **402** docentes estrangeiros, por estado e país de origem:\n- São Paulo: Argentina 112; **Espanha 60**; Cuba 28; Portugal 9; Venezuela 30; **total 239**\n- Rio de Janeiro: 29; 40; 46; 36; 12; total 163\n- Total: 141; 100; 74; 45; 42; 402\n\nA pergunta: qual a probabilidade de um docente ser **espanhol**, **sabendo que trabalha em São Paulo**?",
        "\"Sabendo que trabalha em SP\" restringe o universo aos **239** docentes de São Paulo. Desses, **60** são espanhóis.\n\nP = **60/239**. Resposta **B**.",
        {"A": "60/402 usa o total geral: seria a probabilidade de sorteado ser \"espanhol **e** de SP\" entre todos.",
         "C": "60/100 inverte a condição: é a probabilidade de trabalhar em SP **sabendo que é espanhol**.",
         "D": "100/239 mistura todos os espanhóis (inclusive os do RJ) com o total de SP.",
         "E": "279/402 = (239 + 100 − 60)/402 é a probabilidade de ser de SP **ou** espanhol (conta conferida)."},
        "Na probabilidade condicional, o **denominador** é o grupo da condição (\"sabendo que...\").",
        [rec("ass156", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade condicional em tabela de dupla entrada")],
        "**Objetivo:** calcular probabilidade condicional a partir de tabela.\n\n**O que facilita:** os totais estão na tabela.\n\n**O que dificulta:** escolher o denominador certo (A e C). Conferi por dois caminhos: contagem direta (60 em 239) e fórmula P(E∩SP)/P(SP) = (60/402)/(239/402) = 60/239.\n\n**Dados do INEP:** H28 (resolver situação-problema que envolva conhecimentos de estatística e probabilidade); fácil (nota 661)." + SEM,
        "Monte uma tabela de dupla entrada com dados da turma (gosta de futebol × gosta de música) e faça perguntas condicionais.",
        "O Ministério da Educação mantém a plataforma Carolina Bori para revalidação de diplomas estrangeiros.",
        recp("ass156"),
        fontes(156)),
    "157": mc(
        "Um vidraceiro quer um tampo **circular** de raio R com a **mesma área** de um tampo **quadrado** de lado L.\n\nA pergunta: qual fórmula dá R? (A R = L/√π; B R = L/√(2π); C R = L²/(2π); D R = √(2L/π); E R = 2√(L/π))",
        "Iguale as áreas: **πR² = L²** → R² = L²/π → **R = L/√π**. Resposta **A**.\n\n*Conferência numérica:* com L = 1 m, a área é 1 m²; R = 1/√π ≈ 0,564 m e π × 0,564² ≈ 1,00 m².",
        {"B": "L/√(2π) sairia de igualar 2πR² a L², usando a fórmula errada da área do círculo.",
         "C": "L²/(2π) iguala o **comprimento** da circunferência (2πR) à **área** do quadrado (L²): grandezas diferentes.",
         "D": "√(2L/π) sairia de πR² = 2L, igualando a área do círculo a metade do perímetro do quadrado.",
         "E": "2√(L/π) sai de πR² = 4L: iguala a área do círculo ao **perímetro** do quadrado (4L) (conta conferida)."},
        "Áreas iguais: **πR² = L²**. Isole R.",
        [rec("ass157", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Círculo e quadrado de mesma área"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Isolar uma variável em fórmula com raiz")],
        "**Objetivo:** igualar áreas e isolar o raio.\n\n**O que facilita:** as fórmulas de área são básicas.\n\n**O que dificulta:** não confundir área com perímetro (C, D e E). Conferi por dois caminhos: álgebra e teste numérico com L = 1.\n\n**Dados do INEP:** H8 (resolver situação-problema que envolva conhecimentos geométricos de espaço e forma); mediana (nota 773)." + SEM,
        "Peça que a turma recorte um quadrado de 10 cm e calcule o raio do círculo de mesma área (≈ 5,64 cm); depois recorte e compare pesando os dois papéis.",
        "A \"quadratura do círculo\" com régua e compasso foi provada impossível em 1882, por causa de π; com álgebra, porém, a fórmula é simples.",
        recp("ass157"),
        fontes(157)),
    "158": mc(
        "Táxi: **bandeirada R$ 4,50**. Até **200 m**, paga-se só a bandeirada; acima disso, **R$ 0,02 por metro adicional**. A empresa fez um gráfico simulando até **600 m**.\n\nA pergunta: qual gráfico representa o valor em função da distância?",
        "**1. De 0 a 200 m:** valor constante R$ 4,50 → trecho **horizontal**.\n\n**2. Acima de 200 m:** V = 4,50 + 0,02 × (d − 200).\n\n**3. Em 600 m:** 4,50 + 0,02 × 400 = 4,50 + 8,00 = **R$ 12,50**.\n\nO gráfico com trecho horizontal até 200 m e reta subindo até R$ 12,50 em 600 m é o **D**.",
        {"A": "Marca R$ 12,50 em 600 m, mas começa a subir desde 0 m, sem o trecho constante até 200 m.",
         "B": "Cobra R$ 0,02 desde o primeiro metro: 4,50 + 0,02 × 600 = 16,50 (conta conferida); não tem o trecho constante.",
         "C": "Marca R$ 8,00 em 600 m: é só a parte variável (0,02 × 400), esquecendo a bandeirada (conferido).",
         "E": "Tem o trecho constante, mas chega a R$ 16,50: cobra os 600 m inteiros, e não só os 400 m adicionais (conferido)."},
        "Até 200 m o valor **não muda**. Depois, só os metros **além de 200** são cobrados.",
        [rec("ass158", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Função definida por partes (constante e afim)"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim da tarifa de táxi")],
        "**Objetivo:** reconhecer o gráfico de uma função definida por partes.\n\n**O que facilita:** os valores aparecem marcados nos gráficos.\n\n**O que dificulta:** calcular o valor em 600 m contando só os metros adicionais. Conferi por dois caminhos: pela fórmula (12,50) e pela inclinação do gráfico D ((12,50 − 4,50) ÷ 400 = 0,02 por metro).\n\n**Dados do INEP:** H15 (identificar a relação de dependência entre grandezas); mediana (nota 744)." + SEM,
        "Peça que a turma esboce o gráfico da tarifa de táxi ou de aplicativo da cidade e compare com o da questão.",
        "Aplicativos de transporte usam fórmulas parecidas (tarifa base + preço por km + preço por minuto), às vezes com multiplicador dinâmico.",
        recp("ass158"),
        fontes(158)),
    "159": mc(
        "Alunos fizeram gráficos da conversão de **metro cúbico (m³) para litro (L)**, marcando 0, 2 e 4 m³:\n- I: curva tipo raiz cúbica (∛2, ∛4)\n- II: curva crescente até 1 600 L em 4 m³\n- III: reta até 4 L em 4 m³\n- IV: reta até 400 L em 4 m³\n- V: reta até **4 000 L** em 4 m³ (2 000 L em 2 m³)\n\nA pergunta: qual gráfico está certo?",
        "**1 m³ = 1 000 L** (um cubo de 1 m tem 10 × 10 × 10 = 1 000 cubos de 1 dm, e 1 dm³ = 1 L).\n\nA relação é **proporcional**: L = 1 000 × m³ → gráfico **reta pela origem**: 2 m³ → 2 000 L; 4 m³ → 4 000 L. Esse é o gráfico **V**. Resposta **E**.",
        {"A": "O gráfico I usa raiz cúbica, como se o \"cúbico\" exigisse extrair raiz; a conversão é linear.",
         "B": "O gráfico II é curvo (quadrático); além disso, 1 600 L em 4 m³ não corresponde ao fator 1 000.",
         "C": "O gráfico III trata 1 m³ como 1 L.",
         "D": "O gráfico IV usa 1 m³ = 100 L: esquece que o fator de volume é 10³, não 10²."},
        "1 m = 10 dm, então 1 m³ = 10³ dm³ = **1 000 L**. E conversão de unidade é sempre uma **reta pela origem**.",
        [rec("ass159", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de m³ para litros"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Proporcionalidade direta como reta pela origem")],
        "**Objetivo:** relacionar unidades de volume e reconhecer o gráfico de uma proporção direta.\n\n**O que facilita:** três alternativas são retas; basta checar o fator.\n\n**O que dificulta:** lembrar que o fator é 1 000 (10³), não 100 (IV). Conferi por dois caminhos: pela definição (1 dm³ = 1 L) e pela conta do cubo 10 × 10 × 10.\n\n**Dados do INEP:** H10 (identificar relações entre grandezas e unidades de medida); mediana (nota 720)." + SEM,
        "Mostre uma caixa-d'água de 1 000 L e meça suas dimensões: o volume interno é próximo de 1 m³.",
        "Contas de água no Brasil são cobradas em m³; 1 m³ equivale a 1 000 L, ou cerca de 50 garrafões de 20 L.",
        recp("ass159"),
        fontes(159)),
    "160": mc(
        "Um **nanofio** tem diâmetro de **10⁻⁹ m**; um **fio de cabelo**, **6 × 10⁻⁵ m**.\n\nA pergunta: qual a razão **diâmetro do cabelo ÷ diâmetro do nanofio**? (A 6 × 10⁻¹⁴; B 6 × 10^(−5/9); C 6 × 10^(5/9); D 6 × 10⁴; E 6 × 10⁴⁵)",
        "Divisão de potências de mesma base: **subtraem-se os expoentes**.\n\n(6 × 10⁻⁵) ÷ 10⁻⁹ = 6 × 10^(−5 − (−9)) = 6 × 10^(−5 + 9) = **6 × 10⁴**.\n\nO cabelo é 60 000 vezes mais grosso que o nanofio. Resposta **D**.",
        {"A": "6 × 10⁻¹⁴ **multiplica** os diâmetros (soma os expoentes: −5 + (−9)).",
         "B": "6 × 10^(−5/9) **divide** os expoentes e ainda erra o sinal.",
         "C": "6 × 10^(5/9) **divide** os expoentes (−5 ÷ −9) em vez de subtraí-los.",
         "E": "6 × 10⁴⁵ **multiplica** os expoentes ((−5) × (−9))."},
        "Na divisão de potências de mesma base: **conserve a base e subtraia os expoentes**.",
        [rec("ass160", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão de potências de base 10 com expoentes negativos"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Razão entre diâmetros em notação científica")],
        "**Objetivo:** dividir números em notação científica.\n\n**O que facilita:** mesma base 10.\n\n**O que dificulta:** subtrair expoente negativo (−5 − (−9) = +4). Os distratores correspondem a somar, dividir e multiplicar expoentes. Conferi por dois caminhos: propriedade das potências e conta decimal (0,00006 ÷ 0,000000001 = 60 000).\n\n**Dados do INEP:** H1 (reconhecer, no contexto social, diferentes significados e representações dos números e operações); mediana (nota 725)." + SEM,
        "Monte com a turma uma régua de potências de 10, de 1 m até 1 nm, situando cabelo, célula, vírus e nanofio.",
        "Nanotecnologia trabalha na escala de 10⁻⁹ m; nanofios e nanotubos são estudados para eletrônica e sensores.",
        recp("ass160"),
        fontes(160)),
}

salvar(PROVA, F)

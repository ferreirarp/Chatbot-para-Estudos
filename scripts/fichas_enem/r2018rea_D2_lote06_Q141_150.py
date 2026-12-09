#!/usr/bin/env python3
"""ENEM 2018, reaplicação/PPL, 2º dia (caderno 19, azul): fichas das questões 141 a 150."""
from base import cl, mc, novo, rec, recp, salvar
from r2018rea_D2_comum import inep

PROVA = "2018_reaplicacao_D2_CD19"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad com título "Questão N, caderno azul do ENEM PPL 2018" nas buscas desta sessão
ASS = {141: 23729, 142: 23728, 143: 23727, 144: 23726, 146: 23724,
       147: 23720, 148: 23722, 149: 23723, 150: 23721}
ASS = {n: f"https://plataformaassaad.com.br/?p={p}" for n, p in ASS.items()}
ASS[145] = "https://plataformaassaad.com.br/questao-145-caderno-azul-do-enem-ppl-2018/"
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

# resoluções do Projeto Agatha cujo título traz "enem 2018 ppl" e o início do enunciado
AG = {
    144: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/cinematica-3/06-enem-2018-ppl-para-garantir-seguranca-ao-dirigir-alguns-motoristas-instalam-dispositivos-em-seus-carros-que.php",
    147: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/cinematica/13-enem-2018-ppl-em-uma-corrida-de-dez-voltas-disputada-por-dois-carros-antigos-a-e-b-o-carro-a-completou-as-dez.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM 2018 PPL, questão {n} (caderno azul): resolução do Projeto Agatha", u, "comentario")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra


F = {
    "141": mc(
        "Uma foto de um vaso está na escala **1 : 5** em relação ao vaso real. O artista pede uma cópia com as dimensões da foto **triplicadas**. Na cópia, o vaso mede **30 cm** de altura.\n\nA pergunta: qual é a altura real do vaso?",
        "Volte passo a passo:\n\n1. A cópia é 3 vezes a foto: altura na foto = 30 ÷ 3 = **10 cm**.\n2. A foto está na escala 1 : 5 (cada 1 cm da foto vale 5 cm reais): altura real = 10 × 5 = **50 cm**.\n\nResposta **C**. (Ou: a cópia está na escala 3 : 5, então real = 30 × 5/3 = 50.)",
        {"A": "2 = 30 ÷ 3 ÷ 5: dividiu também pela escala, como se o vaso real fosse menor que a foto (conferido).",
         "B": "18 = 30 × 3 ÷ 5: inverteu as duas operações, multiplicando pela ampliação e dividindo pela escala (conferido).",
         "D": "60 cm não foi reproduzido por um erro comum testado; corresponderia a uma cópia na escala 1 : 2, o que não sai de 1 : 5 com ampliação de 3 vezes.",
         "E": "90 = 30 × 3: multiplicou pela ampliação em vez de dividir e esqueceu a escala 1 : 5 (conferido)."},
        "Primeiro desfaça a ampliação (volte à foto); depois use a escala para chegar ao vaso real.",
        [rec("ass141", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala e ampliação sucessivas"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Composição de razões")],
        "**Objetivo:** compor uma escala com uma ampliação.\n\n**O que facilita:** os números são pequenos e redondos.\n\n**O que dificulta:** decidir quando multiplicar e quando dividir; os distratores A, B e E correspondem a inversões, conferidas em Python.\n\n" + inep(141),
        "Peça aos alunos que fotografem um objeto, imprimam a foto e calculem a escala; depois ampliem a impressão e calculem a nova escala.",
        "Mapas digitais mudam de escala a cada zoom; a barra de escala no canto da tela se ajusta automaticamente.",
        recp("ass141"),
        fontes(141)),
    "142": mc(
        "Um ringue de MMA é um **octógono regular** ABCDEFGH. Os lutadores estão nos vértices **G** e **F**; o juiz está no ponto **I**, dentro do octógono, de modo que o triângulo **IGH é equilátero**.\n\nA pergunta: quanto mede o ângulo **GÎF** (no juiz, entre as direções dos lutadores)?",
        "**1. Ângulo interno do octógono:** (8 − 2) × 180° ÷ 8 = **135°** (é o ângulo FĜH).\n\n**2. No vértice G:** o triângulo equilátero ocupa 60° (IĜH), então IĜF = 135° − 60° = **75°**.\n\n**3. Triângulo IGF:** GI = GH (lados do equilátero) e GH = GF (lados do octógono), logo **GI = GF**: o triângulo é isósceles com vértice em G. Os ângulos da base são iguais: GÎF = (180° − 75°) ÷ 2 = **52,5°**. Resposta **E**.",
        {"A": "120° é o ângulo externo do triângulo equilátero (180° − 60°), não o ângulo pedido.",
         "B": "75° é o ângulo **em G** (IĜF), não o ângulo no juiz; faltou usar o triângulo isósceles IGF.",
         "C": "67,5° é a metade de 135° (ângulo interno do octógono); não corresponde a nenhum ângulo da construção.",
         "D": "60° é o ângulo do triângulo equilátero, não o ângulo entre as direções dos dois lutadores."},
        "Calcule o ângulo interno do octógono e perceba que GI = GH = GF. Que tipo de triângulo é IGF?",
        [rec("ass142", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "ângulos", "Ângulo interno de polígono regular e triângulo isósceles"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Octógono regular e triângulo equilátero")],
        "**Objetivo:** combinar ângulo interno de polígono regular, triângulo equilátero e triângulo isósceles.\n\n**O que facilita:** a figura mostra bem o triângulo equilátero.\n\n**O que dificulta:** perceber que GI = GF (o isósceles escondido) e não parar em 75° (B), que é o ângulo em G. Uma das resoluções consultadas mostra o 75° como passo intermediário antes de chegar a 52,5°; refiz as contas (135 − 60 = 75; (180 − 75)/2 = 52,5) e o resultado bate com o gabarito.\n\n" + inep(142),
        "Desenhe um octógono regular com transferidor e régua, construa o triângulo equilátero sobre um lado e meça o ângulo pedido.",
        "Ringues octogonais são usados porque não têm cantos de 90°, onde um lutador ficaria mais facilmente encurralado.",
        recp("ass142"),
        fontes(142)),
    "143": mc(
        "Uma empresa quer o carro mais econômico (maior **km por litro**). Os testes deram:\n- I: 195 km com 20 L\n- II: 96 km com 12 L\n- III: 145 km com 16 L\n- IV: 225 km com 24 L\n- V: 65 km com 8 L\n\nA pergunta: que modelo deve ser comprado?",
        "Calcule km ÷ L de cada um:\n\n- I: 195 ÷ 20 = **9,75**\n- II: 96 ÷ 12 = 8,0\n- III: 145 ÷ 16 ≈ 9,06\n- IV: 225 ÷ 24 = 9,375\n- V: 65 ÷ 8 = 8,125\n\nO maior rendimento é o do carro **I**. Resposta **A**. (Conferido em Python.)",
        {"B": "O II faz só 8 km/L, o pior dos cinco; quem escolhe o menor consumo absoluto (12 L) sem dividir pelos km pode errar aqui.",
         "C": "O III faz cerca de 9,06 km/L, menos que o I.",
         "D": "O IV percorreu a maior distância (225 km), mas gastou 24 L: 9,375 km/L, menos que o I.",
         "E": "O V gastou menos litros (8 L), mas também andou pouco: 8,125 km/L."},
        "Não compare só km nem só litros: divida um pelo outro.",
        [rec("ass143", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Comparação de razões km/L")],
        "**Objetivo:** comparar razões.\n\n**O que facilita:** as divisões são simples.\n\n**O que dificulta:** quem compara só a distância marca D; quem compara só o consumo marca E.\n\n" + inep(143),
        "Use as tabelas do Programa Brasileiro de Etiquetagem Veicular (Inmetro) para comparar o km/L de carros reais.",
        "O Inmetro publica todo ano a tabela de eficiência energética dos veículos vendidos no Brasil, com o consumo em km/L na cidade e na estrada.",
        recp("ass143"),
        fontes(143)),
    "144": mc(
        "Um dispositivo alerta quando o carro **ultrapassa** a velocidade máxima programada (v_máx). O gráfico velocidade × tempo da viagem mostra a linha tracejada de v_máx e uma curva com três picos: o primeiro passa acima da linha; o segundo, menor, só chega até a linha; o terceiro passa bem acima.\n\nA pergunta: quantas vezes o dispositivo alertou o motorista?",
        "Cada alerta corresponde a um momento em que a curva **cruza a linha de v_máx subindo** (passa a ficar acima dela).\n\n- 1º pico: a curva passa acima → **1 alerta**.\n- 2º pico: a curva só toca a linha, sem ultrapassar → nenhum alerta.\n- 3º pico: a curva passa acima → **2º alerta**.\n\nTotal: **2 alertas**. Resposta **B**.",
        {"A": "Conta só um dos picos que ultrapassam a linha; os dois maiores passam acima de v_máx.",
         "C": "Conta também o pico do meio, que só alcança a linha; o alerta é para quando a velocidade é **ultrapassada**.",
         "D": "4 é o número de vezes em que a curva cruza a linha nos dois picos altos (subindo e descendo); o alerta ocorre só ao ultrapassar.",
         "E": "5 conta todos os contatos com a linha (cruzamentos e o toque do pico do meio)."},
        "Conte quantas vezes a curva **sobe** acima da linha tracejada.",
        [rec("ass144", "correta", "Plataforma Assaad"), rec("ag144", "analise", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de gráfico velocidade × tempo e comparação com um valor limite"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Interpretação de gráfico de linhas")],
        "**Objetivo:** interpretar um gráfico de função e contar os intervalos acima de um limiar.\n\n**O que facilita:** os dois picos altos são evidentes.\n\n**O que dificulta:** decidir sobre o pico do meio (que só encosta na linha) e não confundir cruzamentos (subindo e descendo) com alertas.\n\n" + inep(144),
        "Peça aos alunos que desenhem o gráfico de velocidade de um trajeto de ônibus e marquem os trechos acima do limite da via.",
        "Aplicativos de navegação e radares móveis avisam o motorista ao ultrapassar o limite; o excesso de velocidade é uma das infrações mais registradas no Brasil.",
        recp("ass144", "ag144"),
        fontes(144)),
    "145": mc(
        "Um rapaz dá o carro usado como parte do pagamento e financia o resto, com **juros simples por 1 ano**. O quadro mostra:\n- Loja A: paga R$ 13 500 pelo usado; carro novo R$ 28 500; juros de 18% ao ano\n- Loja B: R$ 13 000; R$ 27 000; 20% ao ano\n- Loja C: R$ 12 000; R$ 26 500; 19% ao ano\n\nA pergunta: quanto ele vai desembolsar na loja de menor custo total?",
        "Em cada loja, financia-se (novo − usado) e pagam-se juros sobre isso:\n\n- A: 28 500 − 13 500 = 15 000 → 15 000 × 1,18 = **17 700**\n- B: 27 000 − 13 000 = 14 000 → 14 000 × 1,20 = **16 800**\n- C: 26 500 − 12 000 = 14 500 → 14 500 × 1,19 = **17 255**\n\nO menor desembolso é **R$ 16 800** (loja B). Resposta **C**. (Contas conferidas em Python.)",
        {"A": "14 000 é o valor financiado na loja B, sem os juros (conferido).",
         "B": "15 000 é o valor financiado na loja A, sem os juros (conferido).",
         "D": "17 255 é o total da loja C, que não é o menor (conferido).",
         "E": "17 700 é o total da loja A, o maior dos três (conferido); escolher a loja que paga mais pelo usado ou a de menor juro não garante o menor total."},
        "Em cada loja: valor a financiar = novo − usado; total = financiado × (1 + taxa). Escolha o menor.",
        [rec("ass145", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Juros simples em financiamento: comparação de propostas")],
        "**Objetivo:** calcular e comparar montantes com juros simples.\n\n**O que facilita:** um ano de juros simples é só multiplicar por (1 + taxa).\n\n**O que dificulta:** comparar a loja de menor taxa (A, 18%) com a de menor valor financiado (B); quem escolhe pela taxa erra. Todas as alternativas são valores intermediários ou finais das três lojas, conferidos.\n\n" + inep(145),
        "Simule com a turma uma compra real usando anúncios de concessionárias, comparando juros simples e compostos.",
        "O Banco Central disponibiliza a Calculadora do Cidadão, que mostra o custo de financiamentos com diferentes taxas.",
        recp("ass145"),
        fontes(145)),
    "146": mc(
        "O quadro traz, para cinco lagos, o número de barcos (B), as horas de pesca (H) e a captura (C, em kg):\n- I: B 5, H 5, C 250\n- II: B 6, H 10, C 300\n- III: B 4, H 5, C 180\n- IV: B 3, H 7, C 215\n- V: B 3, H 10, C 220\n\nO esforço de pesca é **E = 2·10⁻⁷·B·H** e a captura é **C = E·P(L)**, sendo P(L) a população inicial do lago.\n\nA pergunta: em qual lago a população era maior no início do dia?",
        "Isolando a população: **P = C ÷ E = C ÷ (2·10⁻⁷·B·H)**. Como o fator 2·10⁻⁷ é igual para todos, basta comparar **C ÷ (B·H)**:\n\n- I: 250 ÷ 25 = 10\n- II: 300 ÷ 60 = 5\n- III: 180 ÷ 20 = 9\n- IV: 215 ÷ 21 ≈ **10,24**\n- V: 220 ÷ 30 ≈ 7,33\n\nO maior é o lago **IV** (P ≈ 5,1·10⁷). Resposta **D**. (Conferido em Python.)",
        {"A": "O lago I tem a segunda maior razão (10, contra 10,24 do IV). Também é o escolhido por quem **soma** B e H em vez de multiplicar: 250 ÷ 10 = 25, o maior valor nesse caso (conferido).",
         "B": "O II tem a maior captura (300 kg), mas com o maior esforço (60 barco-horas): a menor população estimada. Quem multiplica C por E em vez de dividir também chega ao II (conferido).",
         "C": "O III dá razão 9, menor que a do IV.",
         "E": "O V dá razão 7,3; muitas horas de pesca para pouca captura."},
        "P = C ÷ E. Como 2·10⁻⁷ é comum a todos, compare C ÷ (B·H).",
        [rec("ass146", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Isolar variável numa fórmula e comparar valores"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Grandeza inversamente proporcional ao esforço")],
        "**Objetivo:** manipular uma fórmula e comparar resultados de uma tabela.\n\n**O que facilita:** o fator 2·10⁻⁷ pode ser ignorado na comparação.\n\n**O que dificulta:** I e IV ficam muito próximos (10 e 10,24); é preciso fazer a divisão com cuidado. Escolher pela maior captura leva a B.\n\n" + inep(146),
        "Discuta a ideia de \"captura por unidade de esforço\", usada por biólogos pesqueiros para estimar populações sem contar todos os peixes.",
        "O Ministério da Pesca e o Ibama usam índices de captura por esforço para definir períodos de defeso e cotas de pesca.",
        recp("ass146"),
        fontes(146)),
    "147": mc(
        "Numa corrida de 10 voltas, o carro **A** (18 m/s) terminou antes de o carro **B** (14 m/s) completar a 8ª volta. O carro B levaria **288 s** para completar 8 voltas.\n\nA pergunta: que distância B percorreu até o momento em que A completou a 10ª volta?",
        "**1. Comprimento da volta:** B faz 8 voltas em 288 s a 14 m/s: 14 × 288 = 4 032 m → 1 volta = **504 m**.\n\n**2. Tempo de A:** 10 voltas = 5 040 m; 5 040 ÷ 18 = **280 s**.\n\n**3. Distância de B em 280 s:** 14 × 280 = **3 920 m**. Resposta **E**. (Conferido em Python.)",
        {"A": "6 480 = 18 × 360: multiplicou a velocidade de A pelo tempo que B levaria para 10 voltas (5 040 ÷ 14 = 360 s) (conferido); mistura dados dos dois carros.",
         "B": "5 184 = 18 × 288: usou a velocidade de A com o tempo de 8 voltas de B (conferido).",
         "C": "5 040 m são as 10 voltas completas, a distância de A, não a de B (conferido).",
         "D": "4 032 m são as 8 voltas de B; mas A termina antes disso (em 280 s, não 288 s) (conferido)."},
        "Ache o tamanho da volta, depois o tempo que A leva para 10 voltas, e use esse tempo para B.",
        [rec("ass147", "correta", "Plataforma Assaad"), rec("ag147", "analise", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Velocidade constante: distância = velocidade × tempo"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Movimento uniforme de dois móveis")],
        "**Objetivo:** encadear três cálculos de movimento uniforme.\n\n**O que facilita:** os números fecham exatamente (504 m; 280 s).\n\n**O que dificulta:** usar o tempo certo (280 s de A, não 288 s) e a velocidade certa (de B). Todos os distratores foram reproduzidos por combinações erradas de dados.\n\n" + inep(147),
        "Peça aos alunos que montem uma tabela tempo × posição para os dois carros (a cada 40 s) e identifiquem o instante em que A termina.",
        "Corridas de carros antigos (regularidade) premiam quem mantém a velocidade mais constante, não quem chega primeiro.",
        recp("ass147", "ag147"),
        fontes(147)),
    "148": mc(
        "Numa promoção: televisão + sofá = **R$ 3 800**; sofá + estante = **R$ 3 400**; televisão + estante = **R$ 4 200**. Um cliente levou **duas televisões e um sofá** e ganhou mais **5% de desconto** à vista.\n\nA pergunta: quanto ele pagou?",
        "Some as três equações: 2(T + S + E) = 11 400 → T + S + E = **5 700**.\n\n- E = 5 700 − 3 800 = **1 900**\n- T = 5 700 − 3 400 = **2 300**\n- S = 5 700 − 4 200 = **1 500**\n\nDuas TVs e um sofá: 2 × 2 300 + 1 500 = **6 100**. Com 5% de desconto: 6 100 × 0,95 = **R$ 5 795,00**. Resposta **D**. (Conferido em Python.)",
        {"A": "3 610 = 3 800 × 0,95: aplicou o desconto a uma TV e um sofá só, esquecendo a segunda TV (conferido).",
         "B": "5 035 = 5 300 × 0,95, e 5 300 = 2 × 1 900 + 1 500: trocou o preço da TV pelo da estante (conferido).",
         "C": "5 415 = 5 700 × 0,95: aplicou o desconto à soma dos três produtos (TV + sofá + estante), não ao que foi comprado (conferido).",
         "E": "6 100 é o valor sem o desconto de 5% (conferido)."},
        "Some as três equações para achar T + S + E. Depois ache cada preço por subtração.",
        [rec("ass148", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "paralelismo e perpendicularidade, sistemas de equações", "Sistema linear de três equações (soma das equações)"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Desconto percentual")],
        "**Objetivo:** resolver um sistema linear simétrico e aplicar desconto.\n\n**O que facilita:** o truque de somar as três equações resolve tudo rapidamente.\n\n**O que dificulta:** são muitos passos; esquecer o desconto dá E e aplicar o desconto ao conjunto errado dá A ou C, todos conferidos.\n\n" + inep(148),
        "Proponha que os alunos criem um problema de \"combos\" de lanchonete com três preços e troquem com os colegas para resolver.",
        "O Código de Defesa do Consumidor e a Lei 13.455/2017 permitem diferenciar o preço à vista do preço a prazo, como no desconto da questão.",
        recp("ass148"),
        fontes(148)),
    "149": mc(
        "Uma senhora está grávida de **quadrigêmeos**.\n\nA pergunta: qual é a probabilidade de nascerem **dois meninos e duas meninas**?",
        "Considere cada bebê com chance 1/2 de ser menino ou menina, de forma independente.\n\n- Total de sequências possíveis: 2⁴ = **16**.\n- Sequências com exatamente 2 meninos: escolher quais 2 dos 4 bebês são meninos: C(4,2) = **6** (MMFF, MFMF, MFFM, FMMF, FMFM, FFMM).\n\nProbabilidade = 6/16 = **3/8**. Resposta **D**.",
        {"A": "1/16 é a probabilidade de **uma** ordem específica (por exemplo, MMFF); esqueceu as 6 ordens possíveis.",
         "B": "3/16 é a metade da resposta; não reproduzi um erro comum que leve a esse valor (contar 3 ordens em vez de 6 seria um engano de contagem sem regra clara).",
         "C": "1/4 = 4/16 corresponde a contar só 4 casos favoráveis; não há regra de contagem que dê 4 arranjos para 2 meninos e 2 meninas.",
         "E": "1/2 é a intuição de que \"metade menino, metade menina\" seria o caso mais provável com chance 50%; é o mais provável, mas sua chance é 3/8."},
        "Liste as 16 sequências possíveis (M ou F para cada bebê) e conte quantas têm 2 M e 2 F.",
        [rec("ass149", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade binomial: 2 sucessos em 4 tentativas"),
         cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Combinação C(4,2) e permutação com repetição")],
        "**Objetivo:** calcular probabilidade com contagem de arranjos (distribuição binomial).\n\n**O que facilita:** o número de casos é pequeno, dá para listar.\n\n**O que dificulta:** lembrar que a ordem dos nascimentos gera 6 casos favoráveis; a intuição leva a A (1/16) ou a E (1/2). B (3/16) e C (1/4) não tiveram origem reproduzida.\n\n" + inep(149),
        "Peça que cada aluno lance 4 moedas 20 vezes e registre quantas vezes saíram 2 caras e 2 coroas; compare a frequência da turma com 3/8.",
        "Na realidade, a proporção de meninos ao nascer é ligeiramente maior que 50% (cerca de 105 meninos para 100 meninas), segundo dados demográficos.",
        recp("ass149"),
        fontes(149)),
    "150": mc(
        "Dois gráficos em função das horas trabalhadas t: a produção **x** (em milhares de peças) é uma reta pela origem que passa por (1; 20) e (3; 60); o faturamento **y** (em milhares de reais) é uma reta pela origem que passa por (1; 4) e (2; 8).\n\nA pergunta: quantas peças devem ser produzidas para um faturamento de **R$ 10 000,00**?",
        "Das retas: **x = 20t** e **y = 4t** (em milhares).\n\n1. Faturamento de R$ 10 000 → y = 10 → 4t = 10 → **t = 2,5 h**.\n2. Produção em 2,5 h: x = 20 × 2,5 = **50** mil peças = **50 000**. Resposta **D**.\n\n(Ou: x/y = 20/4 = 5 peças por real; 10 000 × 5 = 50 000.)",
        {"A": "2 000 = 10 000 × 0,2: multiplicou pela razão y/x (4/20) em vez de dividir, como se cada peça rendesse R$ 5 (conferido).",
         "B": "2 500 vem de t = 2,5: confundiu o tempo (2,5 h) com a quantidade de peças.",
         "C": "40 000 = 20 × 2: usou t = 2 h (o ponto marcado no gráfico do faturamento, onde y = 8 mil) (conferido).",
         "E": "200 000 = 20 × 10: usou o faturamento 10 como se fosse o tempo t (conferido)."},
        "Ache o tempo que dá faturamento de 10 mil no 2º gráfico e leve esse tempo para o 1º.",
        [rec("ass150", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Funções lineares encadeadas por uma variável comum"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de gráficos de funções lineares")],
        "**Objetivo:** relacionar duas funções lineares por meio da variável comum t.\n\n**O que facilita:** as retas passam pela origem e os pontos são inteiros.\n\n**O que dificulta:** prestar atenção às unidades (milhar de peças e milhar de reais) e não confundir t com x ou y.\n\n" + inep(150),
        "Monte com a turma uma tabela t × peças × faturamento e peça que eles encontrem diretamente a relação faturamento × peças.",
        "Indicadores de produtividade (peças por hora, receita por hora) são usados por indústrias para planejar turnos e metas de produção.",
        recp("ass150"),
        fontes(150)),
}

salvar(PROVA, F)

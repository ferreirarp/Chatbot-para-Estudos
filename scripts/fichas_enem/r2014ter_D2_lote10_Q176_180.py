#!/usr/bin/env python3
"""ENEM 2014, 3ª aplicação, 2º dia (caderno 6): fichas das questões 176 a 180 (Matemática; fim da prova).

Números e figuras conferidos nas páginas 32-33 do PDF do INEP renderizadas como imagem. Contas refeitas antes de gravar.
"""
from base import cl, mc, salvar
from r2014ter_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 21/12/2026). Chaves em texto.
# 176: o resumo cita o valor da alternativa correta (1 230 702); 178: letra D vista. Ambas = gabarito oficial.
# 179 e 180: página achada, letra não vista. 177: duas buscas não acharam resolução desta aplicação
# (a página da Assaad que aparece é a Q177 do caderno branco do PPL 2014, outra questão).
registrar("176", AS + "?p=42236")
registrar("178", AS + "?p=42243")
for k, u in [("179", "?p=42247"), ("180", "?p=42249")]:
    registrar(k, AS + u, sem_letra=True)

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
OPS = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
VOL = "comprimentos, áreas e volumes"
MTC = "medidas de tendência central (médias, moda e mediana)"
TRIG = "relações no ciclo trigonométrico e funções trigonométricas"

F = {
    "176": mc(
        "Os egípcios antigos escreviam números somando símbolos: bastão = **1**; arco = **10**; espiral = **100**; flor de lótus = **1 000**; dedo dobrado = **10 000**; peixe (girino) = **100 000**; homem de braços erguidos = **1 000 000**. Os maiores ficam à esquerda (exemplo: 3 espirais, 2 arcos e 1 bastão = 321). O número da questão tem **1 homem, 2 peixes, 3 dedos, 7 espirais e 2 bastões**.\n\nA pergunta: a que número ele equivale?",
        "Somando os valores:\n1 × 1 000 000 + 2 × 100 000 + 3 × 10 000 + 7 × 100 + 2 × 1 = 1 000 000 + 200 000 + 30 000 + 700 + 2 = **1 230 702**.\nNão há flores de lótus (milhares) nem arcos (dezenas): no nosso sistema, essas casas ficam com **zero**. Resposta **D**.",
        {"A": "12 372 só escreve lado a lado as quantidades de cada símbolo (1, 2, 3, 7, 2), sem os zeros das casas que não aparecem.",
         "B": "1 230 072 põe o 7 nas dezenas; mas os 7 símbolos são espirais, que valem 100 cada.",
         "C": "1 203 702 põe o 3 nos milhares; mas os 3 símbolos são dedos, que valem 10 000 cada.",
         "E": "1 237 200 coloca o 7 e o 2 em casas erradas; as espirais valem 100 e os bastões valem 1."},
        "Quanto vale cada símbolo? Que casas do nosso número ficam vazias (sem símbolo)?",
        recs("176"),
        [cl(MAT, NUM, OPS, "Sistema de numeração egípcio (aditivo)"),
         cl(MAT, NUM, OPS, "Valor posicional e o papel do zero")],
        prof("176",
             "converter um número de um sistema aditivo para o sistema decimal posicional.",
             "o enunciado traz a tabela e um exemplo resolvido.",
             "o aluno precisa reconhecer cada símbolo na figura e lembrar de pôr zero nas casas sem símbolo (A, B e C erram aí)."),
        "Peça que a turma escreva o ano atual e a própria data de nascimento em numeração egípcia.",
        "O zero e a numeração posicional, que usamos hoje, chegaram à Europa vindos da Índia por meio dos árabes, por isso falamos em algarismos indo-arábicos.",
        recsp("176"),
        fontes("176")),
    "177": mc(
        "A cada dia, um aluno resolve **2 exercícios a mais** que no dia anterior. No **11º dia** ele resolveu **22 exercícios**. Sua meta é resolver, no total, **pelo menos 272 exercícios**.\n\nA pergunta: mantendo o padrão, quantos dias ele **ainda** precisa para atingir a meta?",
        "**1º dia:** 22 = a₁ + 2 × 10 → a₁ = **2**. Então ele resolve 2, 4, 6, ..., 2n exercícios.\n**Total em n dias:** 2 + 4 + ... + 2n = n(n + 1).\n**Meta:** n(n + 1) ≥ 272. Para n = 16: 16 × 17 = **272** ✔ (para n = 15: 240, não basta).\nEle já completou 11 dias (11 × 12 = 132 exercícios), então faltam 16 − 11 = **5 dias**. Resposta **A**.",
        {"B": SEMORIGEM,
         "C": SEMORIGEM,
         "D": "16 é o número total de dias para chegar a 272, contando os 11 já feitos; a pergunta é quantos dias faltam.",
         "E": SEMORIGEM},
        "Quantos exercícios ele resolveu no 1º dia? Quanto já somou em 11 dias? Em quantos dias, no total, chega a 272?",
        recs("177"),
        [cl(MAT, NUM, "sequências e progressões", "Soma dos termos de uma PA"),
         cl(MAT, ALG, "equações e inequações", "Inequação n(n + 1) ≥ 272")],
        prof("177",
             "usar termo geral e soma de uma progressão aritmética.",
             "a sequência (números pares) tem uma soma simples, n(n + 1).",
             "a pergunta é sobre os dias que faltam, não o total (D); e é preciso descobrir o primeiro termo a partir do 11º."),
        "Peça que a turma monte uma tabela dia a dia com os exercícios e o total acumulado até passar de 272.",
        "Aplicativos de estudo usam metas progressivas, como a da questão, para manter a constância do estudante.",
        recsp("177"),
        fontes("177")),
    "178": mc(
        "A quantidade de crustáceos num trecho de mangue, em toneladas, foi modelada por **Q(t) = 600 ÷ (6 + 4·sen(wt))**, em que t é o tempo em meses e w é uma constante.\n\nA pergunta: quais são o máximo e o mínimo de toneladas observados?",
        "O seno varia de **−1 a 1**, então o denominador varia de 6 − 4 = **2** a 6 + 4 = **10**.\nUma fração com numerador fixo é **maior quando o denominador é menor**:\n**Máximo:** 600 ÷ 2 = **300**; **mínimo:** 600 ÷ 10 = **60**. Resposta **D**.",
        {"A": "600 é só o numerador e 100 é o valor quando o seno vale zero (600 ÷ 6); nenhum dos dois é máximo ou mínimo.",
         "B": SEMORIGEM,
         "C": "O máximo 300 está certo, mas 100 (seno igual a zero) não é o mínimo; o mínimo ocorre com seno igual a 1 (600 ÷ 10 = 60).",
         "E": "O mínimo 60 está certo, mas 100 não é o máximo; o máximo ocorre com seno igual a −1 (600 ÷ 2 = 300)."},
        "Entre que valores o seno varia? Quando o denominador é menor, a fração fica maior ou menor?",
        recs("178"),
        [cl(MAT, ALG, TRIG, "Valores extremos com seno no denominador"),
         cl(MAT, ALG, "gráficos e funções", "Máximo e mínimo de uma função")],
        prof("178",
             "usar a imagem do seno (−1 a 1) para achar máximo e mínimo de uma função.",
             "basta trocar o seno por −1 e por 1.",
             "o seno está no denominador: o máximo de Q acontece com o menor valor do seno (−1), o que inverte a intuição."),
        "Peça que a turma calcule Q para sen(wt) = −1; −0,5; 0; 0,5; 1 e observe como Q muda.",
        "Os manguezais são berçários de caranguejos e outros crustáceos, e a pesca desses animais sustenta muitas comunidades do litoral brasileiro.",
        recsp("178"),
        fontes("178")),
    "179": mc(
        "O Ibope entrevistou **100 pessoas** que assistiram à estreia do Rock in Rio 2011; cada uma deu nota de 0 a 10. A **média** foi **9,3**, e **64 pessoas deram nota 10**.\n\nA pergunta: qual é a melhor aproximação para a média das **demais notas** (diferentes de 10)?",
        "**Soma de todas as notas:** 100 × 9,3 = **930**.\n**Soma das notas 10:** 64 × 10 = **640**.\n**Soma das demais:** 930 − 640 = **290**, dadas por 100 − 64 = **36** pessoas.\n**Média das demais:** 290 ÷ 36 ≈ **8,05**. Resposta **A**.",
        {"B": SEMORIGEM,
         "C": "9,30 é a média de todos os entrevistados, não só dos que deram nota diferente de 10.",
         "D": "9,65 é a média entre 9,3 e 10, uma conta que não leva em conta quantas pessoas há em cada grupo.",
         "E": SEMORIGEM},
        "Qual é a soma de todas as notas? Quanto dessa soma vem das 64 notas 10? Quantas pessoas sobram?",
        recs("179"),
        [cl(MAT, EST, MTC, "Média a partir da soma total"),
         cl(MAT, NUM, OPS, "Média de um subgrupo")],
        prof("179",
             "usar a média para obter a soma total e calcular a média de um subgrupo.",
             "as contas (930, 640, 290) são simples.",
             "o aluno precisa entender que média × quantidade = soma; quem tenta \"descontar\" a nota 10 direto da média erra (D)."),
        "Peça que a turma calcule a média da sala numa prova e depois a média só de quem tirou menos de 10.",
        "O Rock in Rio continua acontecendo no Rio de Janeiro e segue entre os maiores festivais de música do mundo.",
        recsp("179"),
        fontes("179")),
    "180": mc(
        "Pelas Regras do Jogo, o campo de futebol oficial é retangular, com **comprimento de 90 a 120 m** e **largura de 75 a 90 m**. Na irrigação do gramado gastam-se **6 litros de água por m² por dia**.\n\nA pergunta: qual é a **economia semanal** de água de um campo com as dimensões **mínimas**, em relação a um com as **máximas**?",
        "**Área máxima:** 120 × 90 = **10 800 m²**. **Área mínima:** 90 × 75 = **6 750 m²**.\n**Diferença:** 10 800 − 6 750 = **4 050 m²**.\n**Economia por dia:** 4 050 × 6 = 24 300 L; **por semana:** 24 300 × 7 = **170 100 L**. Resposta **C**.",
        {"A": "24 300 L é a economia de um dia; falta multiplicar por 7.",
         "B": "64 800 L é o gasto diário do campo máximo (10 800 × 6), não a economia.",
         "D": "283 500 L é o gasto semanal do campo mínimo (6 750 × 6 × 7), não a economia.",
         "E": "453 600 L é o gasto semanal do campo máximo (10 800 × 6 × 7), não a economia."},
        "Qual é a área de cada campo? Quanto de área o campo mínimo tem a menos? Quanta água isso poupa em 7 dias?",
        recs("180"),
        [cl(MAT, GEO, VOL, "Área de retângulos"),
         cl(MAT, NUM, OPS, "Consumo por área e por dia")],
        prof("180",
             "calcular diferença de áreas e transformá-la em consumo semanal.",
             "as dimensões estão na figura e as contas são diretas.",
             "as alternativas erradas são etapas do caminho (um dia, gasto de um campo só); o aluno precisa ler com atenção \"economia\" e \"semanal\"."),
        "Peça que a turma meça a quadra da escola e calcule quanto de água gastaria por semana com a mesma taxa.",
        "Estádios e clubes vêm adotando o reúso de água da chuva para irrigar os gramados.",
        recsp("180"),
        fontes("180")),
}

salvar(PROVA, F)

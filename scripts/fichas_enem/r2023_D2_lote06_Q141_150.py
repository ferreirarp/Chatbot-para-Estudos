#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 141 a 150."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/2dia/enem2023_2dia.pdf"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/segundo-dia/{s}/"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2023-dia-2/"

novo("obj23", "Resolução comentada do 2º dia do ENEM 2023 (Curso Objetivo, PDF; numeração de outro caderno)", OBJ, "comentario")
SLUG = {
    141: "qual-probabilidade-de-o-vencedor-sorteio-ser-um-estudante-terceiro-ano",
    142: "qual-e-quantidade-minima-de-agua-em-litro-que-cada-morador-em-media-devera-economizar-por-dia",
    143: "o-numero-minimo-de-salas-que-deverao-ser-construidas-e",
    144: "foto-mostra-construcao-de-uma-cisterna-destinada-ao-armazenamento-de-agua",
    145: "num-certo-momento-de-um-jogo-digital-tela-apresenta-imagem-representada-na-figura",
    146: "nas-condicoes-propostas-quais-possiveis-solucoes-para-somas-dos-numeros-que-formam-os-lados",
    147: "quantidade-minima-de-pacotes-de-pao-de-forma-necessarios-para-prover-o-suprimento-esse-casal-e",
    148: "qual-sera-medida-em-metro-de-cada-um-dos-cabos-serem-instalados",
    149: "escala-em-que-essa-tela-representa-medidas-reais-e",
    150: "nessas-condicoes-ao-final-da-primeira-hora-apos-ingestao-da-quantidade-q-de-alcool-concentraca",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
    novo(f"ass{n}", f"Questão {n} do ENEM 2023: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("blog147", "Questão resolvida sobre consumo de pão de fôrma, ENEM (Blog do Vestibular)", "https://www.blogdovestibular.com/vestibular/questao-resolvida-sobre-consumo-de-pao-de-forma-do-enem.html", "comentario")
novo("blog148", "Questão resolvida: sustentação de mastro de bandeira, ENEM (Blog do Vestibular)", "https://www.blogdovestibular.com/questoes/questao-resolvida-envolvendo-sustentacao-de-mastro-de-bandeira-do-enem.html", "comentario")
novo("blog149", "Questão resolvida de Matemática: controlador de voo, ENEM (Blog do Vestibular)", "https://www.blogdovestibular.com/questoes/questao-resolvida-de-matematica-envolvendo-controlador-de-voo-do-enem.html", "comentario")
novo("estr_arco", "Arco capaz: teoria, casos especiais e aplicações (Estratégia Vestibulares)", "https://vestibulares.estrategia.com/portal/materias/matematica/arco-capaz-teoria-casos-especiais-e-aplicacoes/", "artigo")
# leitura de apoio
novo("prob_teoria", "Teoria das probabilidades", "https://pt.wikipedia.org/wiki/Teoria_da_probabilidade", "wikipedia")
novo("cilindro", "Cilindro", "https://pt.wikipedia.org/wiki/Cilindro", "wikipedia")
novo("porcentagem", "Porcentagem", "https://pt.wikipedia.org/wiki/%25", "wikipedia")
novo("angulo_inscrito", "Ângulo inscrito", "https://pt.wikipedia.org/wiki/%C3%82ngulo_inscrito", "wikipedia")
novo("arcos_capazes", "Par de arcos capazes", "https://pt.wikipedia.org/wiki/Par_de_arcos_capazes", "wikipedia")
novo("pa", "Progressão aritmética", "https://pt.wikipedia.org/wiki/Progress%C3%A3o_aritm%C3%A9tica", "wikipedia")
novo("razao", "Razão (matemática)", "https://pt.wikipedia.org/wiki/Raz%C3%A3o_(matem%C3%A1tica)", "wikipedia")
novo("tri_retangulo", "Triângulo retângulo", "https://pt.wikipedia.org/wiki/Tri%C3%A2ngulo_ret%C3%A2ngulo", "wikipedia")
novo("funcao_trig", "Função trigonométrica", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_trigonom%C3%A9trica", "wikipedia")
novo("escala", "Escala (medidas)", "https://pt.wikipedia.org/wiki/Escala_(medidas)", "wikipedia")
novo("escala_cart", "Escala cartográfica", "https://pt.wikipedia.org/wiki/Escala_cartogr%C3%A1fica", "wikipedia")
novo("funcao_afim", "Função afim", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_polinomial_de_primeiro_grau", "wikipedia")


def fontes(n, *extra):
    return (ASS.format(n=n), DESC.format(s=SLUG[n])) + extra


F = {
    "141": mc(
        "Um quarto melhor será sorteado entre estudantes. Cada aluno do **1º ano** põe **1 cartão** na urna; do **2º ano**, **2 cartões**; do **3º ano**, **3 cartões**. Inscritos: 200 do 1º ano, 150 do 2º e 100 do 3º. Todos os cartões têm a mesma chance.\n\nA pergunta: qual a probabilidade de o vencedor ser do 3º ano?",
        "O sorteio é de **cartões**, não de pessoas. Conte os cartões:\n- 1º ano: 200 × 1 = 200\n- 2º ano: 150 × 2 = 300\n- 3º ano: 100 × 3 = **300**\n- Total: **800**\n\nP(3º ano) = 300 ÷ 800 = **3/8**. Resposta **E**.",
        {"A": "1/2 sai de 3 ÷ (1 + 2 + 3): usa só os pesos e esquece quantos alunos há em cada ano.",
         "B": "1/3 é a fração de **alunos** do 2º ano (150 de 450); não corresponde à chance do 3º ano.",
         "C": "1/8 sai de 100 ÷ 800: põe no numerador o número de **alunos** do 3º ano e no denominador o número de **cartões**.",
         "D": "2/9 sai de 100 ÷ 450: conta pessoas e esquece que cada aluno do 3º ano tem 3 cartões."},
        "Pergunte sempre: **o que está sendo sorteado?** Aqui são cartões. Conte cartões no numerador e no denominador.",
        [rec("prob_teoria", "correta"), rec("ass141", "D", "Plataforma Assaad"), rec("desc141", "analise", "Descomplica")],
        [cl(MAT, EST, "noções de probabilidade", "Sorteio com pesos: probabilidade pela contagem de cartões")],
        "**Objetivo:** calcular uma probabilidade em que os elementos sorteados têm pesos diferentes.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** separar \"alunos\" de \"cartões\". Os distratores C e D misturam as duas contagens (conferidos).\n\n**Dados do INEP:** H28 (resolver situação-problema que envolva conhecimentos de estatística e probabilidade); dificuldade mediana.",
        "Monte uma urna real com papéis coloridos (uma cor por ano, com os pesos) para uma turma pequena e peça que os alunos calculem a chance antes de sortear. Discuta se esse critério de pesos é justo e que outros critérios seriam possíveis.",
        "Sorteios com pesos aparecem em programas habitacionais e em vagas escolares, em que grupos prioritários recebem mais chances; entender a conta ajuda a avaliar a regra.",
        recp("prob_teoria"),
        fontes(141)),
    "142": mc(
        "Um vilarejo de **75 moradores** usa um reservatório **cilíndrico** de **raio 5 m**. Cada morador gasta em média **200 L por dia**. Depois de 20 dias de festa, o nível da água estava em **1,5 m**, e faltam **10 dias** até o próximo abastecimento. Use π = 3.\n\nA pergunta: quanto cada morador precisa economizar por dia, no mínimo, para a água durar os 10 dias?",
        "**1. Água que sobrou:** V = π·r²·h = 3 × 25 × 1,5 = **112,5 m³ = 112.500 L** (1 m³ = 1.000 L).\n\n**2. Quanto cada um pode gastar por dia:** 112.500 ÷ (75 pessoas × 10 dias) = **150 L** por pessoa por dia.\n\n**3. Economia:** 200 − 150 = **50 L** por pessoa por dia. Resposta **A**.",
        {"B": "Não identificamos um erro comum que leve a 60 L. Com essa economia, cada morador gastaria 140 L/dia, o que é possível mas não é o **mínimo** pedido: 50 L já bastam.",
         "C": "Não identificamos a origem de 80 L. Economizar 80 L também \"funciona\", mas não é o mínimo.",
         "D": "Não identificamos a origem de 140 L; seria uma economia muito maior que a necessária (sobraria só 60 L por pessoa por dia).",
         "E": "150 L é quanto cada morador **pode gastar** por dia, não quanto deve **economizar**."},
        "Leia o que é pedido: **economia** = consumo normal − consumo possível. E converta m³ em litros (× 1.000).",
        [rec("cilindro", "correta"), rec("ass142", "analise", "Plataforma Assaad"), rec("desc142", "analise", "Descomplica")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Volume de cilindro e racionamento de água por morador"),
         cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Conversão de m³ para litros")],
        "**Objetivo:** usar o volume do cilindro para avaliar uma medida de racionamento.\n\n**O que facilita:** π = 3 e números redondos.\n\n**O que dificulta:** muitos dados (20 dias de festa, consumo médio) e a conversão de unidades; quem para no consumo permitido marca E (conferido). Para B, C e D não encontramos um erro de conta que gere esses valores.\n\n**Dados do INEP:** H14 (avaliar proposta de intervenção na realidade usando conhecimentos geométricos); difícil.",
        "Peça que os alunos calculem o consumo de água da própria casa pela conta de água (em m³) e comparem com os 200 L/pessoa/dia da questão. Discuta medidas reais de economia.",
        "Abastecimento por caminhão-pipa ainda é realidade em muitas comunidades do semiárido brasileiro; programas de cisternas buscam reduzir essa dependência.",
        recp("cilindro"),
        fontes(142)),
    "143": mc(
        "Uma creche de fábrica tem **10 salas** com **10 crianças** cada. A lista de espera do ano passado tinha **400** nomes e, neste ano, cresceu **10%**. A previsão é que a lista do próximo ano seja do mesmo tamanho da deste ano. A fábrica quer construir salas novas (10 crianças cada) para que a lista do próximo ano seja **25% menor** que a deste ano.\n\nA pergunta: quantas salas novas, no mínimo?",
        "**1. Lista deste ano:** 400 + 10% = **440**.\n\n**2. Meta:** 25% menor → 440 × 0,75 = **330** nomes. Ou seja, **110 crianças** precisam sair da lista.\n\n**3. Salas novas:** 110 ÷ 10 = **11**. Resposta **B**.",
        {"A": "10 salas sai de calcular 25% de **400** (100 crianças), usando a lista do ano passado em vez da deste ano.",
         "C": "Não identificamos um erro comum que leve a 13 salas; seriam 130 vagas, mais do que as 110 necessárias, então não é o mínimo.",
         "D": "30 salas sai de 300 ÷ 10: usa a lista do ano passado reduzida em 25% (400 × 0,75) como se fosse o número de vagas.",
         "E": "33 salas sai de 330 ÷ 10: confunde o tamanho da lista que **continuará esperando** com as vagas novas."},
        "Ache **quantas crianças precisam sair da lista**; só elas precisam de salas novas.",
        [rec("porcentagem", "correta"), rec("ass143", "E", "Plataforma Assaad"), rec("desc143", "analise", "Descomplica")],
        [cl(MAT, NUM, "porcentagem e juros", "Aumento de 10% e redução de 25% numa lista de espera"),
         cl(MAT, NUM, "razões e proporções", "Número de salas a partir das vagas necessárias")],
        "**Objetivo:** encadear aumentos e reduções percentuais e transformar o resultado em número de salas.\n\n**O que facilita:** contas diretas.\n\n**O que dificulta:** saber sobre qual valor aplicar cada porcentagem e o que o número final representa. A, D e E saem de confusões conferidas.\n\n**Dados do INEP:** H5 (avaliar propostas de intervenção na realidade usando conhecimentos numéricos); dificuldade mediana.",
        "Peça que os alunos façam um esquema com caixas: lista do ano passado → +10% → lista deste ano → −25% → meta. Cada seta com o cálculo. Depois pergunte o que acontece se a lista continuar crescendo 10% ao ano.",
        "A falta de vagas em creches é um problema conhecido no Brasil; listas de espera municipais são acompanhadas por conselhos tutelares e pelo Ministério Público.",
        recp("porcentagem"),
        fontes(143)),
    "144": mc(
        "Uma cisterna cilíndrica com **3 m² de área da base** é enchida por um curso-d'água de **vazão constante**. O dono anotou o nível: 6h → 0,5 m; 8h → 1,1 m; 12h → 2,3 m; 15h → 3,2 m.\n\nA pergunta: qual a vazão, em m³ por hora?",
        "**1. Quanto o nível sobe por hora:** de 6h a 8h, subiu 0,6 m em 2 h → **0,3 m/h** (confira: 8h–12h, 1,2 m em 4 h; 12h–15h, 0,9 m em 3 h; sempre 0,3 m/h).\n\n**2. Volume por hora:** área da base × subida por hora = 3 × 0,3 = **0,9 m³/h**. Resposta **C**.",
        {"A": "0,3 é a subida do **nível** por hora (m/h), não o volume. Faltou multiplicar pela área da base.",
         "B": "0,5 m é o nível às 6h, lido direto da tabela; não é uma vazão.",
         "D": "1,8 m³ é o volume que entrou em **2 horas** (3 × 0,6); faltou dividir pelo tempo.",
         "E": "2,7 m³ é o volume que entrou em **3 horas** (de 12h a 15h: 3 × 0,9); também faltou dividir pelo tempo."},
        "Vazão = **volume ÷ tempo**. Num cilindro, volume = área da base × altura; então vazão = área × (subida do nível por hora).",
        [rec("cilindro", "correta"), rec("ass144", "D", "Plataforma Assaad"), rec("desc144", "analise", "Descomplica")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Vazão em cisterna cilíndrica: área da base × variação do nível por hora"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Taxa constante de variação a partir de tabela")],
        "**Objetivo:** calcular vazão a partir de dados de nível em uma tabela.\n\n**O que facilita:** a taxa é constante em todos os intervalos.\n\n**O que dificulta:** lembrar de multiplicar pela área e dividir pelo tempo. D e E (volume sem dividir pelo tempo) e A (sem multiplicar pela área) foram conferidos.\n\n**Dados do INEP:** H12 (resolver situação-problema que envolva medidas de grandezas); difícil.",
        "Encha um balde cilíndrico com uma torneira e meça o nível a cada 30 segundos. Os alunos calculam a vazão de dois jeitos: pelo volume final e pela taxa de subida. Depois comparam com a vazão marcada no hidrômetro, se houver.",
        "Cisternas de placas, como a da foto, foram difundidas no semiárido brasileiro por programas de convivência com a seca para guardar água de chuva.",
        recp("cilindro"),
        fontes(144)),
    "145": mc(
        "Num jogo de futebol digital, o jogador **Q₁** tem a bola. A e B são os pés da trave. Ele vai passar para o colega Qₙ (n de 2 a 6) que vê a trave **sob o mesmo ângulo** que ele: ângulo AQₙB = ângulo AQ₁B = α. A figura mostra várias circunferências tracejadas passando por A e B e os jogadores espalhados.\n\nA pergunta: quem recebe a bola?",
        "Um resultado de geometria: **todos os pontos de um mesmo arco de circunferência** que passa por A e B enxergam o segmento AB **sob o mesmo ângulo** (ângulos inscritos que \"olham\" o mesmo arco são iguais). Esse arco é o **arco capaz** do ângulo α.\n\nEntão basta achar o jogador que está na **mesma circunferência tracejada** que Q₁. Pela figura, é **Q₃**. Resposta **B**.",
        {"A": "Q₂ está mais perto da trave, numa circunferência menor: vê AB sob um ângulo **maior** que α.",
         "C": "Q₄ também está numa circunferência menor (mais perto da trave): ângulo maior que α.",
         "D": "Q₅ fica em outra circunferência, mais afastada: vê a trave sob ângulo **menor** que α.",
         "E": "Q₆ também está em outra circunferência, mais distante: ângulo menor que α."},
        "Mesmo ângulo para o mesmo segmento AB → **mesma circunferência** (arco capaz). Siga com o dedo a circunferência que passa por Q₁.",
        [rec("angulo_inscrito", "correta"), rec("arcos_capazes", "dica"), rec("estr_arco", "analise", "Estratégia Vestibulares"), rec("desc145", "analise", "Descomplica")],
        [cl(MAT, GEO, "circunferências", "Arco capaz: pontos que enxergam a trave sob o mesmo ângulo"),
         cl(MAT, GEO, "ângulos", "Ângulos inscritos que subtendem o mesmo arco")],
        "**Objetivo:** aplicar a propriedade dos ângulos inscritos (arco capaz) num contexto visual.\n\n**O que facilita:** as circunferências já estão desenhadas.\n\n**O que dificulta:** o aluno que não conhece o arco capaz tenta medir ângulos \"no olho\" ou escolhe o jogador mais próximo de Q₁.\n\n**Dados do INEP:** H9 (utilizar conhecimentos geométricos na seleção de argumentos para problemas do cotidiano); difícil.",
        "Com um transferidor, peça que os alunos marquem dois pontos A e B, tracem uma circunferência por eles e meçam o ângulo AQB para vários pontos Q do mesmo arco. Depois, para pontos dentro e fora da circunferência. A regra aparece sozinha.",
        "No futebol, o ângulo sob o qual o atacante vê o gol é usado em análises de desempenho para estimar a chance de um chute virar gol.",
        recp("angulo_inscrito", "arcos_capazes", "estr_arco"),
        fontes(145, "https://vestibulares.estrategia.com/portal/materias/matematica/arco-capaz-teoria-casos-especiais-e-aplicacoes/")),
    "146": mc(
        "Num **triângulo mágico**, os números de **1 a 6** são colocados nos seis círculos (três nos vértices e três no meio dos lados), sem repetir, de modo que **a soma de cada lado seja a mesma**. Os números dos **vértices** formam uma **PA de razão 2**.\n\nA pergunta: quais são as soluções possíveis para a soma de cada lado?",
        "**1. Vértices em PA de razão 2, com números de 1 a 6:** só {1, 3, 5} ou {2, 4, 6}.\n\n**2. Soma dos três lados:** cada vértice entra em **dois** lados; cada número do meio, em **um**. Então 3S = (1 + 2 + ... + 6) + (soma dos vértices) = 21 + soma dos vértices.\n- Vértices {1, 3, 5}: 3S = 21 + 9 = 30 → **S = 10** (ex.: lados 1-6-3, 3-2-5, 5-4-1).\n- Vértices {2, 4, 6}: 3S = 21 + 12 = 33 → **S = 11** (ex.: lados 2-5-4, 4-1-6, 6-3-2).\n\nDuas soluções: somas **10** e **11**. Resposta **E**.",
        {"A": "Soma 7 é impossível: a menor soma possível dos vértices é 9, o que já dá S = 10.",
         "B": "Soma 9 também é impossível pelo mesmo motivo (exigiria vértices somando 6, que não formam PA de razão 2 com números distintos de 1 a 6).",
         "C": "Junta duas somas impossíveis (7 e 9).",
         "D": "9 e 12 são as **somas dos vértices** ({1,3,5} e {2,4,6}), não as somas dos lados."},
        "Conte quantas vezes cada círculo entra nas somas dos lados: vértice entra **duas** vezes. Isso dá uma equação para a soma de cada lado.",
        [rec("pa", "correta"), rec("ass146", "analise", "Plataforma Assaad"), rec("desc146", "analise", "Descomplica")],
        [cl(MAT, NUM, "sequências e progressões", "Triângulo mágico com vértices em PA de razão 2"),
         cl(MAT, ALG, "equações e inequações", "Equação 3S = 21 + soma dos vértices")],
        "**Objetivo:** combinar uma restrição (PA) com raciocínio de contagem para achar todas as soluções.\n\n**O que facilita:** só há dois conjuntos de vértices possíveis.\n\n**O que dificulta:** montar a equação da soma (vértice conta duas vezes). Quem confunde soma dos vértices com soma dos lados marca D (conferido).\n\n**Dados do INEP:** H4 (avaliar a razoabilidade de um resultado numérico na construção de argumentos); dificuldade mediana.",
        "Distribua triângulos impressos e fichas de 1 a 6 e deixe os alunos tentarem por tentativa e erro. Depois apresente a equação 3S = 21 + vértices e mostre como ela prevê todas as somas possíveis (9, 10, 11 e 12 sem a restrição da PA).",
        "Quadrados e triângulos mágicos são usados em jogos de lógica e no ensino de álgebra; a técnica de \"contar quantas vezes cada termo aparece\" é a mesma usada em problemas de olimpíadas.",
        recp("pa"),
        fontes(146)),
    "147": mc(
        "Recomenda-se **1 g de carboidrato por minuto** de caminhada. Um **casal** caminha **30 min por dia** e quer obter esse carboidrato só com pão de fôrma integral, durante **30 dias**. Cada pacote tem **18 fatias** de **15 g** de carboidrato.\n\nA pergunta: qual o número mínimo de pacotes?",
        "**1. Por dia:** 2 pessoas × 30 g = **60 g**.\n\n**2. Em 30 dias:** 60 × 30 = **1.800 g**.\n\n**3. Por pacote:** 18 × 15 = **270 g**.\n\n**4. Pacotes:** 1.800 ÷ 270 ≈ **6,67** → como não dá para comprar fração de pacote, são **7**. Resposta **D**.",
        {"A": "1 pacote sai de calcular só um dia do casal (60 g) e arredondar para cima.",
         "B": "4 pacotes sai de calcular para **uma pessoa** (900 g ÷ 270 ≈ 3,33 → 4), esquecendo que é um casal.",
         "C": "6 é o arredondamento **para baixo** de 6,67: faltaria carboidrato no fim do mês.",
         "E": "Não identificamos um erro comum que leve a 8; com 8 pacotes sobraria mais de um pacote, então não é o mínimo."},
        "\"Quantidade **mínima** que **garante** o suprimento\" → arredonde **para cima**.",
        [rec("razao", "correta"), rec("blog147", "analise", "Blog do Vestibular"), rec("ass147", "C", "Plataforma Assaad"), rec("desc147", "analise", "Descomplica")],
        [cl(MAT, NUM, "razões e proporções", "Consumo de carboidratos: proporção e arredondamento para cima"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão com resto e número mínimo de pacotes")],
        "**Objetivo:** encadear proporções simples e interpretar o arredondamento.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** lembrar do casal (B, conferido) e arredondar para cima (C).\n\n**Dados do INEP:** H16 (resolver situação-problema envolvendo grandezas direta ou inversamente proporcionais); difícil.",
        "Leia com a turma a tabela nutricional de um pacote de pão e refaça a conta com os números reais. Depois discuta quando se arredonda para cima (comprar, garantir) e quando para baixo (quantos itens cabem).",
        "A recomendação de carboidrato antes do exercício é discutida em nutrição esportiva; a quantidade adequada depende da intensidade e da duração da atividade.",
        recp("razao", "blog147"),
        fontes(147, "https://www.blogdovestibular.com/vestibular/questao-resolvida-sobre-consumo-de-pao-de-forma-do-enem.html")),
    "148": mc(
        "Três cabos iguais prendem um mastro: cada cabo vai de um ponto P do mastro, a uma altura **h**, até o chão, formando um ângulo **α** com o chão. Opções: **I**: h = 11 m e α = 30°; **II**: h = 12 m e α = 45°; **III**: h = 18 m e α = 60°. Escolhe-se a opção com **cabo mais curto**.\n\nA pergunta: qual a medida de cada cabo?",
        "O cabo, o mastro e o chão formam um **triângulo retângulo**: o cabo é a **hipotenusa** e h é o cateto **oposto** a α. Então sen α = h ÷ cabo → **cabo = h ÷ sen α**.\n\n- I: 11 ÷ (1/2) = **22 m**\n- II: 12 ÷ (√2/2) = **12√2 ≈ 16,97 m**\n- III: 18 ÷ (√3/2) = 36/√3 = **12√3 ≈ 20,78 m**\n\nO menor é o da opção II: **12√2 m**. Resposta **C**.",
        {"A": "22√3/3 sai de usar o **cosseno** em vez do seno na opção I (11 ÷ cos 30°); a relação certa com o cateto oposto é o seno.",
         "B": "11√2 sai de misturar a altura da opção I (11 m) com o ângulo da opção II (45°).",
         "D": "12√3 é o cabo da opção III, mais longo que o da opção II.",
         "E": "22 é o cabo da opção I, também mais longo."},
        "Identifique o lado conhecido em relação ao ângulo: **oposto** e hipotenusa → **seno**. Depois compare os valores aproximados (√2 ≈ 1,41; √3 ≈ 1,73).",
        [rec("funcao_trig", "correta"), rec("tri_retangulo", "dica"), rec("blog148", "analise", "Blog do Vestibular"), rec("ass148", "analise", "Plataforma Assaad")],
        [cl(MAT, GEO, "trigonometria do ângulo agudo", "Seno: comprimento do cabo como hipotenusa (cabo = h/sen α)"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de números com radicais")],
        "**Objetivo:** usar o seno para calcular hipotenusas e comparar resultados com radicais.\n\n**O que facilita:** ângulos notáveis.\n\n**O que dificulta:** escolher a razão certa (seno × cosseno) e comparar 22, 12√2 e 12√3 sem calculadora. A (cosseno) e B (mistura de opções) foram conferidos.\n\n**Dados do INEP:** H9 (utilizar conhecimentos geométricos na seleção de argumentos para problemas do cotidiano); difícil.",
        "Monte uma tabela de seno, cosseno e tangente de 30°, 45° e 60° e peça que os alunos calculem os três cabos. Depois perguntem: para uma altura fixa, o cabo fica maior ou menor quando o ângulo aumenta?",
        "Estais (cabos de sustentação) são usados em antenas, torres de telecomunicação e pontes estaiadas; o ângulo de instalação afeta o comprimento do cabo e a força que ele suporta.",
        recp("funcao_trig", "tri_retangulo"),
        fontes(148, "https://www.blogdovestibular.com/questoes/questao-resolvida-envolvendo-sustentacao-de-mastro-de-bandeira-do-enem.html")),
    "149": mc(
        "A tela de um instrumento mostra a altitude de um avião em função da distância em solo, em escala, numa malha de quadradinhos de **1 cm**. No gráfico, a altitude máxima corresponde a **1 quadradinho** de altura. Sabe-se que a **maior altitude foi 5 km**.\n\nA pergunta: qual a escala da tela?",
        "**1 cm na tela** representa **5 km** reais. Para a escala, as duas medidas devem estar na **mesma unidade**:\n\n5 km = 5.000 m = **500.000 cm**.\n\nEscala = 1 : 500.000. Resposta **E**.",
        {"A": "1 : 5 compara 1 cm com 5 km sem converter unidades; uma escala precisa das duas medidas na mesma unidade.",
         "B": "Não identificamos de onde vem 1 : 11; de qualquer modo, sem conversão de unidades não há escala válida.",
         "C": "Não identificamos a origem de 1 : 55; o valor não corresponde a nenhuma conversão de 5 km para centímetros.",
         "D": "1 : 5.000 sai de converter 5 km só para **metros** (5.000 m) e tratar como se fossem centímetros."},
        "Escala = desenho : real, **na mesma unidade**. 1 km = 100.000 cm.",
        [rec("escala", "correta"), rec("escala_cart", "dica"), rec("blog149", "analise", "Blog do Vestibular"), rec("desc149", "analise", "Descomplica")],
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Escala 1:500 000 a partir de 1 cm ↔ 5 km"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico altitude × distância em malha quadriculada")],
        "**Objetivo:** determinar uma escala a partir de uma medida no gráfico e uma medida real.\n\n**O que facilita:** a altitude máxima ocupa exatamente um quadradinho.\n\n**O que dificulta:** a conversão km → cm. D (parar em metros) foi conferido.\n\n**Dados do INEP:** H11 (utilizar a noção de escalas na leitura de representação de situação do cotidiano); dificuldade mediana.",
        "Use mapas impressos com escalas diferentes e peça que os alunos convertam 1 cm do mapa em km. Depois inverta: qual a escala de um mapa em que 2 cm são 10 km?",
        "Altitudes de cruzeiro de aviões comerciais costumam ficar por volta de 10 a 12 km; o gráfico da questão é uma simplificação com altitude máxima de 5 km.",
        recp("escala", "escala_cart"),
        fontes(149, "https://www.blogdovestibular.com/questoes/questao-resolvida-de-matematica-envolvendo-controlador-de-voo-do-enem.html")),
    "150": mc(
        "Ao final da primeira hora depois de beber, a **concentração de álcool no sangue (C)** corresponde a aproximadamente **90% da quantidade ingerida (q)**.\n\nA pergunta: qual expressão algébrica representa C?",
        "\"90% de q\" = **90/100 × q** = **0,9·q**. Então **C = 0,9q**. Resposta **A**.",
        {"B": "0,1q seria 10% de q, a parte que **não** está no sangue ao fim da primeira hora; é o complemento.",
         "C": "1 − 0,1q não é uma porcentagem de q; além disso, subtrai de 1 uma quantidade com unidade.",
         "D": "1 − 0,9q também não representa \"90% de q\": a expressão diminuiria quando q aumenta.",
         "E": "q − 10 tira 10 **unidades** de q, não 10%; só coincidiria com 90% se q valesse 100."},
        "\"x% **de** q\" = (x/100)·q. O \"de\" vira multiplicação.",
        [rec("porcentagem", "correta"), rec("funcao_afim", "dica"), rec("ass150", "analise", "Plataforma Assaad"), rec("desc150", "analise", "Descomplica")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função linear C = 0,9q a partir de uma porcentagem"),
         cl(MAT, NUM, "porcentagem e juros", "Tradução de \"90% de q\" para linguagem algébrica")],
        "**Objetivo:** traduzir uma porcentagem para linguagem algébrica.\n\n**O que facilita:** é uma tradução direta.\n\n**O que dificulta:** quase nada; B atrai quem pensa no que foi eliminado.\n\n**Dados do INEP:** H19 (identificar representações algébricas que expressem a relação entre grandezas); dificuldade mediana.",
        "Treine traduções curtas: \"30% de x\", \"x aumentado de 20%\", \"x reduzido de 15%\". Depois discuta o tema do texto: por que não existe quantidade \"segura\" de álcool para dirigir.",
        "No Brasil, a Lei Seca prevê tolerância zero para álcool ao volante, com multa e suspensão da habilitação, e crime de trânsito a partir de certos níveis de concentração.",
        recp("porcentagem", "funcao_afim"),
        fontes(150)),
}

salvar(PROVA, F)

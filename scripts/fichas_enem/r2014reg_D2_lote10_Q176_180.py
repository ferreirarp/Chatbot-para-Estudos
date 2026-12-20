#!/usr/bin/env python3
"""ENEM 2014, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 176 a 180 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2014reg_D2_comum import PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026).
# Assaad: 176 com o número no endereço; 177-180 com resumo da busca descrevendo a questão.
registrar(176, "um-cientista-trabalha-com-as-especies-i-e-ii-de-bacterias-em-um-ambiente-de-cultura/", AS + "questao-176-caderno-azul-do-enem-2014/")
registrar(177, "um-fazendeiro-tem-um-deposito-para-armazenar-leite-formado-por-duas-partes-cubicas-que-se-comunicam/", AS + "?p=31844")
registrar(178, "diariamente-uma-residencia-consome-20-160-wh-essa-residencia-possui-100-celulas-solares-retangular/", AS + "?p=31843")
registrar(179, "uma-pessoa-compra-semanalmente-numa-mesma-loja-sempre-a-mesma-quantidade-de-um-produto-que-custa/", AS + "?p=31842")
registrar(180, "um-executivo-sempre-viaja-entre-as-cidades-a-e-b-que-estao-localizadas-em-fusos-horarios-distintos/", AS + "?p=31841")

MAT = "Matemática"
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
VOL = "comprimentos, áreas e volumes"
SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    176: mc(
        "Um gráfico de linhas mostra, de segunda a domingo, a quantidade de bactérias de duas espécies:\n- Espécie I: 350 (seg), 800 (ter), 1 450 (qua), 650 (qui), 300 (sex), 290 (sáb), 0 (dom).\n- Espécie II: 1 250 (seg), 1 100 (ter), 300 (qua), 850 (qui), 1 400 (sex), 1 000 (sáb), 1 350 (dom).\n\nA pergunta: em que dia a quantidade **total** de bactérias foi máxima?",
        "Some as duas espécies em cada dia:\n- seg: 350 + 1 250 = 1 600\n- **ter: 800 + 1 100 = 1 900**\n- qua: 1 450 + 300 = 1 750\n- qui: 650 + 850 = 1 500\n- sex: 300 + 1 400 = 1 700\n- sáb: 290 + 1 000 = 1 290\n- dom: 0 + 1 350 = 1 350\n\nO maior total é na **terça-feira**. Resposta **A**.",
        {"B": "Quarta-feira é o pico da espécie I (1 450), mas a espécie II cai para 300: total 1 750.",
         "C": "Quinta-feira é quando as linhas se cruzam; o total (1 500) não é o maior.",
         "D": "Sexta-feira é o pico da espécie II (1 400), mas a espécie I está em 300: total 1 700.",
         "E": "Domingo tem só a espécie II (1 350); a espécie I chega a zero."},
        "Não procure o ponto mais alto de uma linha só: some os dois valores de cada dia.\n\nO máximo de uma soma não precisa coincidir com o máximo de cada parcela.",
        recs(176),
        [cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de linhas com duas séries"),
         cl(MAT, ALG, "gráficos e funções", "Soma de duas funções lidas no gráfico")],
        prof(176,
             "somar duas séries de um gráfico de linhas e achar o maior total.",
             "os valores estão escritos no gráfico.",
             "não confundir o pico de uma espécie (B ou D) com o maior total.",
             "A H20 pede interpretar gráfico cartesiano que represente relações entre grandezas; aqui o passo decisivo é interpretar o gráfico somando as duas séries dia a dia, em vez de olhar o pico de cada linha."),
        "Peça que a turma desenhe a linha do total no mesmo gráfico e observe onde ela atinge o máximo.",
        "Laboratórios e vigilâncias sanitárias acompanham populações de microrganismos com gráficos como esse, por exemplo no controle de qualidade da água.",
        recsp(176),
        fontes(176)),
    177: mc(
        "Um depósito de leite é formado por **dois cubos** que se comunicam: a aresta do cubo de baixo é o **dobro** da aresta do cubo de cima. Uma torneira de vazão constante levou **8 minutos** para encher **metade** do cubo de baixo.\n\nA pergunta: quantos minutos a torneira levará para encher o **restante** do depósito?",
        "Chame de **a** a aresta do cubo de cima; a de baixo é **2a**.\n1. Volumes: cubo de cima = **a³**; cubo de baixo = (2a)³ = **8a³**.\n2. Metade do cubo de baixo = **4a³**, em 8 min → a torneira enche **a³ a cada 2 min**.\n3. Falta encher: a outra metade de baixo (4a³) + o cubo de cima (a³) = **5a³**.\n4. Tempo: 5 × 2 = **10 min**.\n\nResposta **B**.",
        {"A": "8 minutos encheria só a outra metade do cubo de baixo; falta também o cubo de cima.",
         "C": "16 aparece se o cubo de cima tiver metade do volume do de baixo (como se dobrar a aresta dobrasse o volume); na verdade, ele tem 1/8.",
         "D": "18 = 8 + 10 é o tempo **total** para encher o depósito; a pergunta pede só o restante.",
         "E": "24 aparece se o cubo de cima tiver o mesmo volume do de baixo; como a aresta é a metade, o volume é 1/8."},
        "Se a aresta dobra, o volume do cubo é multiplicado por quanto? Compare o volume que falta com o que já foi enchido em 8 minutos.\n\nVolume do cubo = aresta³: dobrar a aresta multiplica o volume por 8.",
        recs(177),
        [cl(MAT, GEO, VOL, "Volume do cubo e razão entre volumes"),
         cl(MAT, NUM, "razões e proporções", "Vazão constante: tempo proporcional ao volume")],
        prof(177,
             "comparar volumes de cubos semelhantes e usar a proporção entre volume e tempo.",
             "o enunciado dá a relação entre as arestas.",
             "lembrar que o volume vai ao cubo (8 vezes) e responder só o tempo restante; D atrai quem calcula o tempo total.",
             "A H16 pede resolver situação-problema envolvendo a variação de grandezas, direta ou inversamente proporcionais; aqui o passo decisivo é usar a proporção direta entre volume e tempo (4a³ em 8 min, logo 5a³ em 10 min)."),
        "Use cubinhos de montar para construir um cubo de aresta 1 e outro de aresta 2 e conte quantos cubinhos cada um tem.",
        "Reservatórios de água e silos são dimensionados assim: dobrar as medidas aumenta muito a capacidade, o que é levado em conta no projeto.",
        recsp(177),
        fontes(177)),
    178: mc(
        "Uma casa consome **20 160 Wh** por dia. Ela tem **100 células solares** retangulares de **6 cm × 8 cm**, e cada célula produz **24 Wh por centímetro de diagonal** por dia. O dono quer produzir **exatamente** o que consome.\n\nA pergunta: o que ele deve fazer?",
        "1. Diagonal de cada célula: √(6² + 8²) = √100 = **10 cm**.\n2. Produção de cada célula: 10 × 24 = **240 Wh** por dia.\n3. Células necessárias: 20 160 ÷ 240 = **84**.\n4. Ele tem 100, então deve **retirar 16** células.\n\nConferindo: 84 × 240 = 20 160 ✔. Resposta **A**.",
        {"B": "Retirar 40 corresponde a usar a soma dos lados (6 + 8 = 14 cm) como diagonal: 14 × 24 = 336 Wh e 20 160 ÷ 336 = 60 células.",
         "C": "Acrescentar 5 corresponde a usar o lado de 8 cm como diagonal: 8 × 24 = 192 Wh e 20 160 ÷ 192 = 105 células.",
         "D": "Acrescentar 20 corresponde a usar 7 cm (média dos lados) como diagonal: 7 × 24 = 168 Wh e 20 160 ÷ 168 = 120 células.",
         "E": "Acrescentar 40 corresponde a usar o lado de 6 cm como diagonal: 6 × 24 = 144 Wh e 20 160 ÷ 144 = 140 células."},
        "A diagonal de um retângulo 6 × 8 forma um triângulo retângulo com os lados. Use o teorema de Pitágoras. Depois calcule quantas células bastam.\n\n6, 8 e 10 é um trio pitagórico (como 3, 4 e 5).",
        recs(178),
        [cl(MAT, GEO, "relações métricas nos triângulos", "Teorema de Pitágoras: diagonal do retângulo"),
         cl(MAT, NUM, "razões e proporções", "Produção de energia proporcional à diagonal")],
        prof(178,
             "calcular a diagonal do retângulo e o número de células que produz exatamente o consumo.",
             "6-8-10 é um trio pitagórico conhecido.",
             "calcular a diagonal (e não usar um lado ou a soma dos lados); cada erro leva a uma das alternativas erradas.",
             "A H14 pede avaliar proposta de intervenção na realidade utilizando conhecimentos geométricos relacionados a grandezas e medidas; aqui o passo decisivo é avaliar a quantidade de células a partir da diagonal (10 cm) e concluir que 84 bastam."),
        "Peça que os alunos meçam a diagonal de cadernos e telas e confiram com o teorema de Pitágoras.",
        "A energia solar em residências cresceu muito no Brasil, e o dimensionamento dos painéis parte do consumo mensal informado na conta de luz.",
        recsp(178),
        fontes(178)),
    179: mc(
        "Uma pessoa compra toda semana a mesma quantidade de um produto que custa **R$ 10,00** e leva sempre **R$ 6,00 a mais** do que precisa. Um dia, o preço subiu **20%**, e o dinheiro levado deu exatamente para comprar **duas unidades a menos** do que o habitual.\n\nA pergunta: quanto ela levava por semana?",
        "Seja **n** a quantidade habitual.\n1. Dinheiro levado: **10n + 6**.\n2. Novo preço: 10 + 20% de 10 = **R$ 12,00**.\n3. O dinheiro dá exatamente para n − 2 unidades: 12(n − 2) = 10n + 6 → 12n − 24 = 10n + 6 → 2n = 30 → **n = 15**.\n4. Dinheiro levado: 10 × 15 + 6 = **R$ 156,00**.\n\nConferindo: 12 × 13 = 156 ✔. Resposta **B**.",
        {"A": SEMORIGEM,
         "C": SEMORIGEM,
         "D": SEMORIGEM,
         "E": "R$ 24,00 é o valor das duas unidades a menos ao novo preço (2 × 12), uma parte da equação, não a quantia levada."},
        "Chame de n a quantidade habitual. Escreva quanto ela leva (10n + 6) e quanto custam n − 2 unidades com o novo preço. Iguale.\n\nConfira a resposta voltando ao enunciado.",
        recs(179),
        [cl(MAT, ALG, "equações e inequações", "Equação do 1.º grau a partir de um problema"),
         cl(MAT, NUM, "porcentagem e juros", "Aumento de 20% no preço")],
        prof(179,
             "modelar o problema com uma equação do 1.º grau.",
             "o aumento de 20% sobre R$ 10 dá um valor inteiro (R$ 12).",
             "montar a equação certa (12(n − 2) = 10n + 6) e responder a quantia, não o número de unidades.",
             "A H21 pede resolver situação-problema cuja modelagem envolva conhecimentos algébricos; aqui o passo decisivo é traduzir o enunciado na equação 12(n − 2) = 10n + 6."),
        "Peça que a turma crie um problema parecido com outros valores e troque com um colega para resolver.",
        "A inflação de alimentos faz muitas famílias reduzirem a quantidade comprada para manter o mesmo gasto, como na situação do problema.",
        recsp(179),
        fontes(179)),
    180: mc(
        "Um executivo viaja entre as cidades A e B, em fusos diferentes. O voo dura **6 horas**. Ele sempre sai de A às **15h** e chega a B às **18h** (horários locais). Um dia, precisa estar de volta em A até, no máximo, **13h do dia seguinte** (horário de A).\n\nA pergunta: até que horário (local de B) ele deve sair de B?",
        "1. **Diferença de fuso:** sai de A às 15h e voa 6 h, ou seja, chega às 21h no horário de A. Em B, são 18h. Então **B está 3 h atrás de A**.\n2. **Chegada em A:** até 13h (horário de A).\n3. **Saída:** 6 h antes, às **7h no horário de A**.\n4. **Convertendo para B:** 7h − 3h = **4h**, horário de B.\n\nResposta **D**.",
        {"A": "16h = 13h + 3h: soma a diferença de fuso no sentido errado e não desconta as 6 h de voo.",
         "B": "10h é o horário de B no momento da chegada a A (13h em A = 10h em B), não o da partida.",
         "C": "7h é o horário de partida no fuso de **A**; a pergunta pede o horário local de B.",
         "E": "1h aplica a diferença de fuso no sentido errado ou duas vezes (4h − 3h)."},
        "Primeiro descubra a diferença de fuso usando o voo de ida (15h + 6 h de voo = 21h em A, mas são 18h em B). Depois calcule a volta.\n\nTrabalhe sempre num fuso só e converta no final.",
        recs(180),
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Operações com horas e fusos horários"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Adição e subtração de horas")],
        prof(180,
             "calcular a diferença de fuso e o horário de partida, convertendo entre os dois fusos.",
             "os números são pequenos e inteiros.",
             "não misturar os fusos; B e C atraem quem para no horário de A ou no de chegada.",
             "A H23 pede avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos; aqui o passo decisivo é avaliar o horário de partida trabalhando num fuso só (chegada 13h em A, partida 7h em A) e convertendo para B (4h)."),
        "Peça que a turma planeje uma viagem real entre duas cidades de fusos diferentes, calculando horários de saída e chegada em cada fuso.",
        "O Brasil tem quatro fusos horários; o fim do horário de verão, em 2019, mudou a diferença de horário entre várias capitais durante parte do ano.",
        recsp(180),
        fontes(180)),
}

salvar(PROVA, {str(k): v for k, v in F.items()})  # o JSON guarda chaves em texto

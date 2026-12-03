#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 163 a 172."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D2_CD7"
MAT = "Matemática"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2025/enem-dia-2-16-11-2025-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2025"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2025/segundo-dia/{s}/"
APR = "https://aprovatotal.com.br/?p={p}"
W = "https://pt.wikipedia.org/wiki/"

for n in (164, 166, 171, 172):
    novo(f"pol{n}", f"Resolução da questão {n} (caderno azul, Poliedro)", POL.format(n=n), "comentario")
D = {
    163: "qual-e-quantidade-de-estudantes-no-ensino-medio-dessa-escola",
    164: "direcao-e-o-tempo-aproximado-de-navegacao-que-o-dono-da-embarcacao",
    165: "mesmo-com-o-quadro-incompleto-foi-possivel-selecionar-um-desses-grupos",
    168: "autoescola-que-sera-contratada-e",
    169: "o-grafico-de-linhas-que-representa-producao-de-soja-dessa-propriedade",
    170: "quantidade-maxima-de-garrafas-que-serao-colocadas-nessa-caixa",
    171: "aresta-da-base-das-novas-caixas-deve-ser",
    172: "o-maior-valor-ser-escolhido-para-k-e",
}
for n, s in D.items():
    novo(f"des{n}", f"Questão {n} comentada (Descomplica)", DES.format(s=s), "comentario")
novo("des167", "Questão 167 comentada (Descomplica)", "https://descomplica.com.br/gabarito-enem/questoes/?p=15226", "comentario")
A = {163: 61397, 165: 61399, 168: 61415, 169: 61409, 172: 61418}
for n, p in A.items():
    novo(f"apr{n}", f"Questão {n} resolvida (Aprova Total)", APR.format(p=p), "comentario")
novo("assaad172", "Questão da pressão interna resolvida (Plataforma Assaad; nº 176 no caderno amarelo)", "https://plataformaassaad.com.br/questao-176-caderno-amarelo-enem-2025-dia-2/", "comentario")
novo("desvio_padrao", "Desvio padrão", W + "Desvio_padr%C3%A3o", "wikipedia")
novo("lei_cossenos", "Lei dos cossenos", W + "Lei_dos_cossenos", "wikipedia")
novo("rumo", "Rumo (náutica)", W + "Rumo_(n%C3%A1utica)", "wikipedia")
novo("funcao_quadratica", "Função quadrática", W + "Fun%C3%A7%C3%A3o_quadr%C3%A1tica", "wikipedia")
novo("proporcionalidade", "Proporcionalidade", W + "Proporcionalidade", "wikipedia")
novo("litro", "Litro", W + "Centilitro", "wikipedia")
novo("rapidez", "Rapidez (velocidade escalar média)", W + "Rapidez", "wikipedia")

F = {
    "163": mc(
        "Todos os alunos do ensino médio praticam **um** esporte: futebol, vôlei ou basquete. Há dois gráficos:\n- **barras** (sem números no eixo): quantos alunos de cada série praticam cada esporte;\n- **setores**: futebol ocupa **metade** do círculo e o basquete tem **80 alunos**.\n\nA pergunta: quantos alunos há no ensino médio?",
        "**1. Use as barras como \"tijolinhos\".** Contando as divisões da grade, o basquete tem 1 (1ª série) + 3 (2ª) + 4 (3ª) = **8 divisões**. Como são 80 alunos, **cada divisão vale 10**.\n\n**2. Futebol:** 7 + 6 + 5 = 18 divisões = **180 alunos**. Vôlei: 3 + 3 + 4 = 10 divisões = **100**.\n\n**3. Total:** 180 + 100 + 80 = **360**. Confere com o setor: futebol (180) é metade de 360. Resposta **B**.",
        {"A": "720 é o dobro do total; confira: o futebol (180) teria de ser só um quarto do círculo, mas ocupa metade.",
         "C": "320 resulta de errar a contagem de divisões de algum esporte.",
         "D": "288 não corresponde à soma das três modalidades com 10 alunos por divisão.",
         "E": "240 não soma corretamente as três modalidades; com 10 alunos por divisão, só o futebol já tem 180."},
        "Gráfico **sem números no eixo**? Ache uma barra (ou soma de barras) com valor conhecido e descubra **quanto vale cada divisão**.",
        [rec("proporcionalidade", "dica"), rec("des163", "correta", "Descomplica"), rec("apr163", "analise", "Aprova Total")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Combinar gráfico de barras sem escala com gráfico de setores"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Valor de cada divisão do gráfico")],
        "**Objetivo:** extrair a escala de um gráfico a partir de outro gráfico.\n\n**O que facilita:** o setor do futebol é exatamente metade, o que permite conferir o resultado.\n\n**O que dificulta:** o eixo das barras não tem números; é preciso perceber que os 80 do basquete dão a escala.\n\n**Dados do INEP:** MT H25; facílima.",
        "Mostre um gráfico de barras sem escala e pergunte o que dá para concluir (só comparações). Depois dê um único valor e peça que os alunos descubram todos os outros.",
        "Gráficos sem escala no eixo aparecem em propagandas e redes sociais e podem exagerar diferenças. Conferir de onde vêm os números é parte da leitura crítica.",
        recp("proporcionalidade"),
        (DES.format(s=D[163]), APR.format(p=61397))),
    "164": mc(
        "Na bússola, as direções vão de 0 (norte) a 360, no sentido horário (90 = leste). O barco deveria ir de P até R assim: **4 h na direção 110** (até Q) e **2 h na direção 90** (até R). Por engano, foi **4 h na direção 340** (até S) e **2 h na direção 90** (até T). A velocidade é constante. Use cos 50° ≈ 0,64.\n\nA pergunta: em que direção e por quanto tempo ele deve navegar de T até R, em linha reta?",
        "**1. O segundo trecho é igual nos dois casos** (2 h para leste). Então o caminho de T até R é igual ao caminho de **S até Q**.\n\n**2. Triângulo PSQ:** PS = PQ = 4 h de viagem. O ângulo entre as direções 340 e 110 é 130° (de 340 até 360 são 20°, mais 110°).\n\n**3. Lei dos cossenos:**\nSQ² = 4² + 4² − 2·4·4·cos 130° = 32 + 32·cos 50° = 32 × 1,64 = 52,48 → SQ ≈ **7,24 h ≈ 7 h 15 min**.\n\n**4. Direção:** o triângulo é isósceles; os ângulos da base valem (180° − 130°)/2 = 25°. De S, a direção para P é 160 (o contrário de 340); girando 25° em direção a Q, chega-se a **135** (sudeste).\n\nResposta **A**: 135 e 7 h 15 min.",
        {"B": "45 é nordeste; R fica a sudeste de T (o barco foi para o norte por engano e precisa descer).",
         "C": "12 h soma os trechos (4 + 4 + ... ) em vez de calcular a distância em linha reta.",
         "D": "6 h não leva em conta o ângulo de 130° entre as rotas; a distância SQ, pela lei dos cossenos, é cerca de 7,24 h.",
         "E": "Erra a direção (45, nordeste) e o tempo."},
        "Se dois caminhos terminam com o **mesmo deslocamento**, ele se cancela: compare só as partes diferentes. Ângulo entre dois lados conhecidos → **lei dos cossenos**.",
        [rec("lei_cossenos", "correta"), rec("rumo", "dica"), rec("des164", "analise", "Descomplica"), rec("pol164", "C", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "trigonometria do ângulo agudo", "Lei dos cossenos em triângulo de rotas"),
         cl(MAT, "Conhecimentos geométricos", "ângulos", "Direções de bússola (azimutes) e ângulo entre rotas")],
        "**Objetivo:** usar ângulos de bússola e a lei dos cossenos para corrigir uma rota.\n\n**O que facilita:** o desenho mostra as duas rotas, e o cosseno de 50° é dado.\n\n**O que dificulta:** perceber que TR = SQ, calcular o ângulo de 130° e converter 7,24 h em horas e minutos.\n\n**Dados do INEP:** MT H8; dificuldade mediana.",
        "Use um transferidor sobre papel quadriculado: os alunos desenham as rotas em escala (1 h = 1 cm) e medem TR com régua. Depois comparam com a lei dos cossenos.",
        "Navegadores e pilotos usam rumos em graus (de 000 a 360). Um erro de direção no início, mesmo pequeno, gera desvios grandes ao longo do caminho.",
        recp("lei_cossenos", "rumo"),
        (DES.format(s=D[164]), POL.format(n=164))),
    "165": mc(
        "Em um estudo clínico, 55 mulheres foram divididas em **5 grupos de 11**. A nova medicação irá para um grupo em que a **maioria** tenha **entre 20 e 30 anos**. O quadro está incompleto:\n- grupo 1: média 25, desvio padrão 10;\n- grupo 2: mediana 25, desvio padrão 9;\n- grupo 3: moda 25;\n- grupo 4: **média 25, desvio padrão 1**;\n- grupo 5: menor idade 20, maior idade 35.\n\nA pergunta: qual grupo **certamente** atende ao critério?",
        "O **desvio padrão** mede o quanto as idades se espalham em torno da média. No grupo 4, a média é 25 e o desvio padrão é só **1 ano**: as idades estão muito concentradas perto de 25.\n\nPara uma mulher ter menos de 20 ou mais de 30, ela estaria a mais de 5 anos da média. Se isso acontecesse com várias delas, o desvio padrão seria bem maior que 1. (Uma única mulher a 5 anos já daria desvio de cerca de 1,5.) Então, no grupo 4, praticamente todas estão entre 20 e 30. Resposta **D**.",
        {"A": "Média 25 com desvio padrão 10 permite idades muito espalhadas (por exemplo, várias com 15 e várias com 35).",
         "B": "Mediana 25 só garante que metade está abaixo e metade acima de 25; com desvio 9, muitas podem estar fora da faixa.",
         "C": "Moda 25 diz apenas que 25 é a idade mais repetida; pode ser que só duas mulheres tenham 25.",
         "E": "Idades entre 20 e 35 permitem que a maioria tenha, por exemplo, mais de 30."},
        "\"**Certamente**\" pede uma medida que controle **todos** os dados: um **desvio padrão pequeno** junto com a média garante concentração.",
        [rec("desvio_padrao", "correta"), rec("des165", "analise", "Descomplica"), rec("apr165", "B", "Aprova Total")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "desvios e variância", "Desvio padrão pequeno garante concentração em torno da média"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "O que média, mediana e moda não garantem")],
        "**Objetivo:** interpretar média e desvio padrão para tirar uma conclusão segura.\n\n**O que facilita:** o grupo 4 tem um desvio muito menor que os outros.\n\n**O que dificulta:** é preciso entender que média, mediana e moda sozinhas não dizem nada sobre o espalhamento, e que \"certamente\" exige garantia.\n\n**Dados do INEP:** MT H29; difícil.",
        "Monte dois conjuntos de 11 idades com média 25: um concentrado (24, 25, 26...) e um espalhado (15, 35...). Calcule o desvio padrão de cada um com a turma e mostre como ele \"denuncia\" o espalhamento.",
        "Estudos clínicos comparam grupos parecidos para que a diferença no resultado venha do remédio, e não de diferenças de idade ou saúde. O sorteio dos grupos e a descrição estatística de cada um são parte do método.",
        recp("desvio_padrao"),
        (DES.format(s=D[165]), APR.format(p=61399))),
    "166": mc(
        "**Pace** é o tempo médio, em segundos, para correr 1 km. Num percurso de 5 km, o corredor passou pelo 4º km com **1 132 s**; o 4º trecho levou **288 s**. O melhor pace dele em 5 km é **281 s/km**.\n\nA pergunta: para repetir esse pace, o 5º trecho deve ser quantos segundos **mais rápido** que o 4º?",
        "**1. Tempo total para pace 281 em 5 km:** 5 × 281 = **1 405 s**.\n\n**2. Tempo que sobra para o 5º km:** 1 405 − 1 132 = **273 s**.\n\n**3. Comparação com o 4º trecho:** 288 − 273 = **15 s a menos**. Resposta **E**.",
        {"A": "1 s seria a diferença se o 5º trecho tivesse 287 s; isso não leva ao pace de 281 s/km.",
         "B": "2 s não sai do tempo total necessário (1 405 s).",
         "C": "8 s aparece quando se compara 281 com o tempo de outro trecho (por exemplo, 289 − 281), sem usar o tempo total.",
         "D": "9 s vem de comparar 281 com 272 (o 1º trecho), sem relação com o que se pede."},
        "Pace é uma **média**: transforme em **tempo total** (pace × distância) e veja quanto falta.",
        [rec("rapidez", "dica"), rec("pol166", "correta", "Poliedro")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média de tempo por km (pace) e tempo restante"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Tempo por quilômetro")],
        "**Objetivo:** usar a definição de média para descobrir o valor que falta.\n\n**O que facilita:** o esquema já traz o tempo acumulado até o 4º km.\n\n**O que dificulta:** quem tenta comparar o pace diretamente com os trechos (sem calcular o total) erra.\n\n**Dados do INEP:** MT H30; dificuldade mediana.",
        "Use notas de provas: \"você tirou 6, 7 e 8; quanto precisa na 4ª para ter média 7,5?\". É o mesmo raciocínio do pace. Corredores da turma podem trazer dados de aplicativos de corrida.",
        "Aplicativos e relógios de corrida mostram o pace em tempo real. A ideia de \"ritmo médio\" aparece também em velocidade média de viagens e consumo médio de carros.",
        recp("rapidez"),
        (POL.format(n=166),)),
    "167": mc(
        "Um carro funciona a **GNV** e a **gasolina**. Os gráficos mostram o rendimento em função da velocidade. Numa viagem de **240 km** a **60 km/h**, metade foi com GNV e metade com gasolina. Preços: **R$ 2,00/m³** de GNV e **R$ 3,00/L** de gasolina.\n\nA pergunta: qual a diferença entre o gasto com gasolina e com GNV?",
        "**1. Leia os gráficos em 60 km/h:** GNV rende **10 km/m³**; gasolina rende **8 km/L**.\n\n**2. Cada combustível fez 120 km:**\n- GNV: 120 ÷ 10 = 12 m³ → 12 × 2 = **R$ 24,00**;\n- gasolina: 120 ÷ 8 = 15 L → 15 × 3 = **R$ 45,00**.\n\n**3. Diferença:** 45 − 24 = **R$ 21,00**. Resposta **D**.",
        {"A": "R$ 4,00 é bem menor que a diferença real; é preciso calcular o gasto completo de cada combustível.",
         "B": "R$ 8,00 não corresponde aos rendimentos lidos em 60 km/h.",
         "C": "R$ 14,00 não corresponde aos rendimentos de 60 km/h; confira a leitura dos dois gráficos.",
         "E": "R$ 30,00 não sai da conta com metade do percurso (120 km) para cada combustível."},
        "Rendimento (km por unidade) → **quantidade = distância ÷ rendimento** → **gasto = quantidade × preço**. Leia o gráfico na velocidade certa.",
        [rec("des167", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de rendimento em função da velocidade"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Consumo e gasto com dois combustíveis")],
        "**Objetivo:** combinar leitura de gráfico com cálculo de consumo e custo.\n\n**O que facilita:** os valores em 60 km/h caem em linhas da grade.\n\n**O que dificulta:** são vários passos, com unidades diferentes (m³ e L) e metade da distância para cada combustível.\n\n**Dados do INEP:** MT H25; dificuldade mediana.",
        "Peça que os alunos calculem o custo por km de cada combustível (R$ 0,20 para GNV e R$ 0,375 para gasolina, em 60 km/h) e expliquem por que o GNV compensa para quem roda muito.",
        "O rendimento de um carro muda com a velocidade: em geral é melhor em velocidade moderada e constante. Programas de etiquetagem veicular informam o consumo de cada modelo na cidade e na estrada.",
        (),
        ("https://descomplica.com.br/gabarito-enem/questoes/?p=15226",)),
    "168": mc(
        "Para tirar a carteira, é preciso contratar, na **mesma** autoescola: **20 aulas teóricas**, **10 aulas práticas** e o **aluguel do veículo**. Preços:\n- I: teórica R$ 10, prática R$ 80, aluguel R$ 400;\n- II: teórica R$ 30, prática R$ 50, aluguel R$ 200;\n- III: teórica R$ 20, prática R$ 40, aluguel R$ 400.\n\nA pergunta: qual autoescola sai mais barata, e por quanto?",
        "Custo total = 20 × teórica + 10 × prática + aluguel:\n- I: 200 + 800 + 400 = **R$ 1 400**;\n- II: 600 + 500 + 200 = **R$ 1 300**;\n- III: 400 + 400 + 400 = **R$ 1 200**.\n\nA mais barata é a **III**, com R$ 1 200. Resposta **E**.",
        {"A": "R$ 1 400 é o total da autoescola I, a mais cara.",
         "B": "R$ 280 é só a soma dos preços **unitários** da II (30 + 50 + 200), sem multiplicar pelas quantidades de aulas.",
         "C": "R$ 1 300 é o total correto da II, mas ela não é a mais barata.",
         "D": "R$ 460 é a soma dos preços unitários da III (20 + 40 + 400), sem multiplicar pelas aulas."},
        "Antes de comparar, multiplique cada preço pela **quantidade** contratada. Preço unitário baixo não garante total baixo.",
        [rec("des168", "correta", "Descomplica"), rec("apr168", "analise", "Aprova Total")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Custo total = quantidades × preços + valor fixo")],
        "**Objetivo:** comparar custos totais com parcelas variáveis e fixas.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** B e D somam só os preços unitários. Foi uma das questões mais fáceis da prova.\n\n**Dados do INEP:** MT H4; facílima.",
        "Peça que os alunos pesquisem preços reais de um serviço com taxa fixa + valor por uso (plano de celular, academia, aplicativo de transporte) e comparem duas opções para diferentes quantidades de uso.",
        "Em 2025, o governo federal mudou regras para a primeira habilitação, deixando de exigir aulas em autoescola para todos os candidatos; o tema gerou debate sobre custo e segurança no trânsito.",
        (),
        (DES.format(s=D[168]), APR.format(p=61415))),
    "169": mc(
        "A **produtividade** de soja é o número médio de **sacas de 50 kg por hectare**. O quadro traz, para cinco safras, a área (em hectare) e a produtividade:\n- 11-12: 200 ha, 40 sacas/ha;\n- 12-13: 220 ha, 30;\n- 13-14: 250 ha, 45;\n- 14-15: 250 ha, 45;\n- 15-16: 200 ha, 50.\n\nA pergunta: qual gráfico mostra a **produção em toneladas**?",
        "Produção = área × sacas por hectare × 50 kg. Depois divida por 1 000 para ter toneladas (ou seja, multiplique por 0,05):\n- 11-12: 200 × 40 × 0,05 = **400 t**;\n- 12-13: 220 × 30 × 0,05 = **330 t**;\n- 13-14 e 14-15: 250 × 45 × 0,05 = **562,5 t**;\n- 15-16: 200 × 50 × 0,05 = **500 t**.\n\nO gráfico com 400, 330, 562,5, 562,5 e 500 é o da alternativa **A**.",
        {"B": "Mostra só a **produtividade** (40, 30, 45, 45, 50), sem multiplicar pela área.",
         "C": "Mostra só a **área cultivada** (200, 220, 250, 250, 200).",
         "D": "Os valores não correspondem a área × produtividade × 50 kg; vêm de uma combinação errada dos dados.",
         "E": "Tem o formato certo, mas os valores estão 50 vezes menores: esqueceu que cada saca tem 50 kg (calculou milhares de sacas, não toneladas)."},
        "Monte a **cadeia de unidades**: hectare × (sacas/hectare) × (kg/saca) = kg → ÷ 1 000 = toneladas.",
        [rec("des169", "correta", "Descomplica"), rec("apr169", "analise", "Aprova Total")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Gráfico de linhas a partir de tabela calculada"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão sacas → kg → toneladas")],
        "**Objetivo:** calcular uma grandeza a partir de duas outras e reconhecer o gráfico correspondente.\n\n**O que facilita:** basta calcular o primeiro valor (400 t) para eliminar quase todas as alternativas.\n\n**O que dificulta:** lembrar do peso da saca e converter para toneladas; os gráficos B, C e E foram construídos com esses esquecimentos.\n\n**Dados do INEP:** MT H15; difícil.",
        "Mostre o atalho de \"calcular só o primeiro ponto\" para eliminar alternativas. Depois discuta por que a produção cai em 15-16 mesmo com a maior produtividade (a área diminuiu).",
        "O Brasil é o maior produtor mundial de soja. Os boletins de safra da Conab trazem exatamente essas grandezas: área plantada, produtividade e produção.",
        (),
        (DES.format(s=D[169]), APR.format(p=61409))),
    "170": mc(
        "Uma caixa de descarga tem base interna de **2,5 dm × 1,5 dm** e a água para de entrar quando atinge **2 dm** de altura. Para economizar água, uma pessoa vai colocar **garrafas de 300 mL** cheias de areia, que ficarão submersas. Cada descarga deve liberar **pelo menos 5 L**.\n\nA pergunta: quantas garrafas, no máximo, podem ser colocadas?",
        "**1. Volume de água sem garrafas:** 2,5 × 1,5 × 2 = **7,5 dm³ = 7,5 L**.\n\n**2. Quanto se pode \"ocupar\" com garrafas:** 7,5 − 5 = **2,5 L** (2 500 mL).\n\n**3. Garrafas:** 2 500 ÷ 300 ≈ 8,3 → no máximo **8 garrafas** (com 9, sobrariam só 4,8 L de água). Resposta **B**.",
        {"A": "Com 10 garrafas (3 L), sobrariam 4,5 L de água por descarga, menos que os 5 L mínimos.",
         "C": "4 garrafas funcionam, mas não é o **máximo** possível.",
         "D": "3 garrafas também cumprem a regra, mas ainda cabem mais.",
         "E": "2 garrafas economizam bem menos do que é possível."},
        "Lembre: **1 dm³ = 1 L**. E quando a divisão não é exata e há um limite, arredonde **para baixo** (a 9ª garrafa já passaria do limite).",
        [rec("litro", "dica"), rec("des170", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume do paralelepípedo e deslocamento de água por garrafas"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "dm³ ↔ L ↔ mL")],
        "**Objetivo:** calcular volume e determinar o máximo de objetos que cabem respeitando um limite.\n\n**O que facilita:** as medidas já estão em dm (1 dm³ = 1 L).\n\n**O que dificulta:** perceber que as garrafas **tiram** espaço da água e arredondar no sentido certo.\n\n**Dados do INEP:** MT H14; difícil.",
        "Faça o experimento com uma caixa e garrafas pequenas: meça a água com e sem as garrafas. Discuta por que as garrafas precisam estar cheias de areia (para não boiar).",
        "Colocar garrafas na caixa acoplada é uma dica antiga de economia de água em casa. Hoje, muitas descargas já têm acionamento duplo (meia carga e carga total).",
        recp("litro"),
        (DES.format(s=D[170]),)),
    "171": mc(
        "Um confeiteiro faz tortas **cilíndricas** com raio de **12 cm a 16 cm** e 6 cm de altura. Elas vão em caixas de **base quadrada**, com folga de **pelo menos 1 cm** entre a torta e as paredes laterais e o tampo. As caixas antigas têm lado **14 cm** e altura 7 cm.\n\nA pergunta: o lado da nova caixa deve ser, no mínimo, quantos centímetros maior que 14 cm?",
        "A caixa precisa servir para **todas** as tortas, então use a **maior**: raio 16 cm → diâmetro **32 cm**.\n\nCom 1 cm de folga de cada lado: 32 + 1 + 1 = **34 cm** de lado.\n\nAumento: 34 − 14 = **20 cm**. Resposta **E**.\n\n(A altura de 7 cm já serve: 6 cm da torta + 1 cm de folga.)",
        {"A": "4 cm vem de usar o **raio** como se fosse o lado (16 + 2 = 18 → 18 − 14).",
         "B": "12 cm vem de usar a **menor** torta (diâmetro 24 + 2 = 26 → 26 − 14); a maior não caberia.",
         "C": "16 cm não leva em conta o diâmetro da maior torta somado às folgas.",
         "D": "18 cm esquece a folga de 1 cm de cada lado (32 − 14)."},
        "Para caber **todas**, dimensione pela **maior**. E a folga conta **dos dois lados**: diâmetro + 2 × folga.",
        [rec("des171", "correta", "Descomplica"), rec("pol171", "analise", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Cilindro dentro de prisma de base quadrada com folga"),
         cl(MAT, "Conhecimentos geométricos", "circunferências", "Diâmetro = 2 × raio")],
        "**Objetivo:** dimensionar uma embalagem para o maior caso, considerando folgas.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** várias armadilhas juntas (raio × diâmetro, menor × maior torta, folga de um ou dois lados).\n\n**Dados do INEP:** MT H9; difícil.",
        "Leve um prato e uma caixa: peça que os alunos meçam e decidam qual o menor lado de caixa que serve, com 1 cm de folga. Depois varie o tamanho do prato.",
        "Dimensionar embalagens é um problema real de logística: caixas grandes demais gastam material e espaço no transporte; pequenas demais danificam o produto.",
        (),
        (DES.format(s=D[171]), POL.format(n=171))),
    "172": mc(
        "A pressão interna de uma máquina é **P = 4 · log[−K · (t + 1) · (t − 19)]**, com t em horas e K > 0. A pressão **não pode passar de 10 atm**. As máquinas vão funcionar **10 horas seguidas** (t de 0 a 10).\n\nA pergunta: qual o **maior** K possível?",
        "**1. Quando a pressão é máxima?** O log cresce junto com o que está dentro dele. A expressão −(t + 1)(t − 19) é uma parábola com a \"boca\" para baixo, raízes −1 e 19, e **vértice no meio: t = 9**. Como t = 9 está dentro das 10 horas, o pior momento é **t = 9**, quando −(10)(−10) = **100**.\n\n**2. Impor o limite nesse momento:**\n4 · log(100K) ≤ 10 → log(100K) ≤ 2,5 → 100K ≤ 10^2,5 → K ≤ 10^0,5.\n\nO maior K é **10^0,5**. Resposta **A**.",
        {"B": "10⁸ é enorme; a pressão passaria muito de 10 atm.",
         "C": "10^2,5/84 impõe o limite em t = 5 (quando (t + 1)(19 − t) = 84), que não é o momento de pressão máxima.",
         "D": "10^2,5/99 impõe o limite só no fim das 10 horas (t = 10, quando o produto vale 99). Mas em t = 9 a pressão é maior e passaria de 10 atm.",
         "E": "25 × 10⁻² é menor que o necessário: atende o limite, mas não é o **maior** K."},
        "Para garantir um limite **o tempo todo**, procure o **pior momento** (o máximo da função) dentro do intervalo. Parábola: vértice no meio das raízes.",
        [rec("funcao_quadratica", "correta"), rec("apr172", "analise", "Aprova Total"), rec("assaad172", "D", "Plataforma Assaad"), rec("des172", "dica", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Máximo de função logarítmica composta com quadrática"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação logarítmica: log(100K) ≤ 2,5")],
        "**Objetivo:** combinar o vértice de uma parábola com uma inequação logarítmica.\n\n**O que facilita:** as raízes −1 e 19 aparecem prontas na fórmula.\n\n**O que dificulta:** perceber que o pior momento é t = 9, e não t = 10 (alternativa D).\n\n**Divergência entre fontes:** uma das resoluções consultadas (Descomplica) indicou a alternativa D, que corresponde a impor o limite só em t = 10. O gabarito oficial é **A**, e o raciocínio acima mostra por quê: em t = 9 a pressão seria maior que em t = 10. Outra resolução (Plataforma Assaad) discute as duas rotas.\n\n**Dados do INEP:** MT H22; o cartão do INEP não traz nível de dificuldade para este item.",
        "Peça que os alunos calculem o valor de −(t + 1)(t − 19) para t = 0, 5, 9 e 10 numa tabela, antes de qualquer log. Eles mesmos descobrem o máximo em t = 9. Depois resolvam a inequação.",
        "Normas de segurança de equipamentos (caldeiras, compressores, panelas de pressão) definem limites máximos que não podem ser ultrapassados em nenhum momento, não só \"em média\" ou \"no fim\" do uso.",
        recp("funcao_quadratica"),
        (DES.format(s=D[172]), APR.format(p=61418), "https://plataformaassaad.com.br/questao-176-caderno-amarelo-enem-2025-dia-2/", POL.format(n=172))),
}

salvar(PROVA, F)

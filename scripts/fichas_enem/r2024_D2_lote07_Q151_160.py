#!/usr/bin/env python3
"""ENEM 2024, reaplicação (PPL), 2º dia (caderno 7, azul): fichas das questões 151 a 160."""
import base
from base import cl, mc, novo, rec, recp, salvar

base.DATA = "2026-12-07"
PROVA = "2024_reaplicacao_D2_CD7"
MAT = "Matemática"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024-ppl-dia-2/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-2-questao-{n}"
WP = "https://pt.wikipedia.org/wiki/"

for n in (152, 153, 154, 156, 159, 160):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("ass151", "Resolução comentada da questão 151 (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=17907", "comentario")
for n in (155, 157, 158, 159, 160):
    novo(f"mem{n}", f"Questão {n} resolvida passo a passo (Memorize Vestibular)", MEM.format(n=n), "comentario")
novo("deltoide", "Deltoide (pipa)", WP + "Deltoide", "wikipedia")
novo("pressao_sonora", "Pressão sonora", WP + "Press%C3%A3o_sonora", "wikipedia")
novo("logaritmo", "Logaritmo", WP + "Logaritmos", "wikipedia")
novo("ano_luz", "Ano-luz", WP + "Ano-luz", "wikipedia")
novo("ua", "Unidade astronômica", WP + "Unidade_astron%C3%B4mica", "wikipedia")
novo("arquimedes", "Sólido de Arquimedes (inclui o octaedro truncado)", WP + "S%C3%B3lido_de_Arquimedes", "wikipedia")
novo("truncatura", "Truncatura de um sólido", WP + "Truncatura_de_um_s%C3%B3lido", "wikipedia")
novo("evento_prob", "Evento (teoria das probabilidades)", WP + "Evento_(teoria_das_probabilidades)", "wikipedia")
novo("bayes", "Teorema de Bayes (probabilidade condicional)", WP + "Teorema_de_Bayes", "wikipedia")
novo("media", "Média aritmética", WP + "M%C3%A9dia_aritm%C3%A9tica", "wikipedia")
novo("quadrilatero", "Quadrilátero", WP + "Quadril%C3%A1tero", "wikipedia")

F = {
    "151": mc(
        "Uma criança dobra uma folha retangular ao meio e obtém o retângulo DCNM. Depois, mantendo o vértice **N fixo**, dobra o lado CN até ele ficar **sobre** o segmento MN. Essa dobra marca um ponto P em MN e um ponto Q em DC, formando o triângulo NPQ.\n\nA pergunta: como se classifica o triângulo NPQ quanto aos ângulos e aos lados?",
        "Ao levar o lado CN (vertical) até ficar sobre MN (horizontal), a dobra passa por N e **divide ao meio o ângulo reto** em N: o ângulo QNP mede **45°**.\n\nNo ponto P, o segmento PQ é a nova posição do lado CN e fica **perpendicular** a MN: o ângulo em P mede **90°**. O terceiro ângulo mede 180° − 90° − 45° = **45°**.\n\nCom dois ângulos de 45°, os lados opostos a eles são iguais (NP = PQ, ambos com a medida de CN), e a hipotenusa NQ é maior. O triângulo é **retângulo e isósceles não equilátero**. Resposta **E**.",
        {"A": "O triângulo tem um ângulo de 90° em P, então não é acutângulo. E tem dois lados iguais.",
         "B": "Acerta \"isósceles\", mas tem um ângulo reto: é retângulo, não acutângulo.",
         "C": "Equilátero exigiria três ângulos de 60°. Aqui os ângulos são 90°, 45° e 45°.",
         "D": "Acerta \"retângulo\", mas os catetos NP e PQ são iguais (ângulos de 45° opostos a eles), então não é escaleno."},
        "Dobrar uma folha levando um lado sobre o lado vizinho faz a dobra **bissetriz** do ângulo reto: aparecem ângulos de **45°**.",
        [rec("ass151", "analise", "Plataforma Assaad"), rec("quadrilatero", "dica")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Classificação de triângulos obtidos por dobradura"),
         cl(MAT, "Conhecimentos geométricos", "ângulos", "Bissetriz do ângulo reto (45°) numa dobradura")],
        "**Objetivo:** classificar um triângulo a partir de uma construção por dobradura.\n\n**O que facilita:** a figura 2 já mostra o triângulo com ângulo reto em P.\n\n**O que dificulta:** visualizar que a dobra é uma bissetriz e que os catetos ficam iguais.\n\n**Dados do INEP:** habilidade H7; dificuldade mediana.\n\n**Fontes:** só encontramos a resolução da Plataforma Assaad, sem a letra visível no trecho lido; a resposta foi conferida por dois caminhos (ângulos 90°-45°-45° e igualdade NP = PQ = CN), de acordo com o gabarito oficial.",
        "Faça a dobradura com folhas A4 em sala. Os alunos medem com transferidor os ângulos e com régua os lados do triângulo NPQ. Depois, peça que construam um quadrado a partir de uma folha retangular usando a mesma dobra.",
        "A matemática das dobraduras (origami) é usada em engenharia, por exemplo para dobrar painéis solares de satélites e stents médicos em tamanho pequeno e abri-los depois.",
        recp("quadrilatero"),
        ("https://plataformaassaad.com.br/?p=17907",)),
    "152": mc(
        "O nível de pressão sonora n (em dB) e a pressão sonora P (em N/m²) se relacionam por **n = 20 · log(P/P₀)**, com **P₀ = 2 × 10⁻⁵ N/m²** (limiar de percepção). O som de um carro atingiu **80 dB**.\n\nA pergunta: qual foi a pressão sonora?",
        "**1. Substituir:** 80 = 20 · log(P/P₀) → log(P/P₀) = **4**.\n\n**2. Tirar o logaritmo:** P/P₀ = 10⁴.\n\n**3. Calcular P:** P = 2 × 10⁻⁵ × 10⁴ = 2 × 10⁻¹ N/m² = **0,2 N/m²**. Resposta **C**.",
        {"A": "8 × 10⁻⁵ sai de multiplicar P₀ por 4 (80 ÷ 20), esquecendo que 4 é o **logaritmo** da razão: a razão é 10⁴, não 4.",
         "B": "Com 5 × 10⁻², o nível seria 20 · log(2.500) ≈ 68 dB, não 80 dB. Não encontramos um erro de conta natural que leve a esse valor.",
         "D": "Com 1 × 10³ N/m², o nível seria cerca de 154 dB, bem acima do limiar de dor. Incompatível com 80 dB. (Usar 10 no lugar de 20 daria 2 × 10³, que também não é essa alternativa.)",
         "E": "2 × 10⁹ N/m² corresponderia a cerca de 280 dB, um valor fisicamente absurdo para o som de um carro."},
        "log(x) = k significa x = 10ᵏ. Isole o log primeiro (aqui, divida por 20) e só depois \"desfaça\" o logaritmo.",
        [rec("pressao_sonora", "correta"), rec("logaritmo", "dica"), rec("ass152", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Equação logarítmica do nível de pressão sonora")],
        "**Objetivo:** resolver uma equação logarítmica num contexto de acústica.\n\n**O que facilita:** a conta dá um expoente inteiro (4).\n\n**O que dificulta:** passar de log(P/P₀) = 4 para P/P₀ = 10⁴; quem confunde log com divisão marca A.\n\n**Dados do INEP:** habilidade H21; dificuldade classificada como difícil.",
        "Use um aplicativo de decibelímetro no celular para medir sons da escola (sala em silêncio, intervalo, rua). Peça que os alunos convertam cada medida em pressão sonora com a fórmula e comparem as ordens de grandeza.",
        "Leis municipais e o Código de Trânsito limitam o volume de som automotivo. Exposição frequente a níveis acima de 85 dB pode causar perda auditiva.",
        recp("pressao_sonora", "logaritmo"),
        (ASS.format(n=152),)),
    "153": mc(
        "Uma pipa tem a forma do quadrilátero ABCD, com diagonais AC e BD **perpendiculares** em E, e **E é o ponto médio de BD**. Medidas: **AB = 20 cm**, **BC = 34 cm** e **CE = 30 cm**.\n\nA pergunta: qual é a área da pipa?",
        "**1. BE (triângulo retângulo BEC):** BE² = 34² − 30² = 1.156 − 900 = 256 → **BE = 16 cm**.\n\n**2. AE (triângulo retângulo AEB):** AE² = 20² − 16² = 400 − 256 = 144 → **AE = 12 cm**.\n\n**3. Diagonais:** BD = 2 × 16 = **32 cm**; AC = 12 + 30 = **42 cm**.\n\n**4. Área** (diagonais perpendiculares): (42 × 32) ÷ 2 = **672 cm²**. Resposta **E**.",
        {"A": "58 é a soma AE + BE + CE (12 + 16 + 30): soma de comprimentos, não área.",
         "B": "96 é a área de **um** dos quatro triângulos (ABE = 12 × 16 ÷ 2). A pipa tem quatro triângulos.",
         "C": "108 é o **perímetro** da pipa (2 × 20 + 2 × 34), em centímetros, não a área.",
         "D": "184 cm² não pode ser a área: só o triângulo BCD já tem 32 × 30 ÷ 2 = 480 cm². Não encontramos um erro natural que leve a esse valor."},
        "Em quadrilátero com **diagonais perpendiculares** (pipa, losango), área = (d₁ × d₂) ÷ 2. Use Pitágoras para achar as partes que faltam.",
        [rec("deltoide", "correta"), rec("ass153", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "relações métricas nos triângulos", "Teorema de Pitágoras nos triângulos da pipa"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área do deltoide pelas diagonais")],
        "**Objetivo:** usar o teorema de Pitágoras e a área de quadrilátero com diagonais perpendiculares.\n\n**O que facilita:** os triângulos são pitagóricos conhecidos (8-15-17 dobrado e 3-4-5 multiplicado por 4).\n\n**O que dificulta:** várias etapas; quem para no meio marca a área de um triângulo (B).\n\n**Dados do INEP:** habilidade H8; dificuldade mediana.",
        "Peça que os alunos construam pipas de papel com diagonais de medidas dadas e calculem a área de papel usada. Compare com a área do retângulo que envolve a pipa (o dobro).",
        "Pipas (papagaios) são brinquedo tradicional no Brasil; linhas com cerol ou \"linha chilena\" são proibidas em muitos estados por causarem acidentes graves.",
        recp("deltoide"),
        (ASS.format(n=153),)),
    "154": mc(
        "Astrônomos medem distâncias em \"tempo-luz\": **1 segundo-luz = 300.000 km**. A distância entre o Sol e a Terra é de **8 minutos-luz**.\n\nA pergunta: quanto é essa distância em km, como potência de base 10?",
        "**1. Converter minutos em segundos:** 8 min = 8 × 60 = **480 s**.\n\n**2. Multiplicar pela distância de 1 segundo-luz:** 480 × 300.000 = 144.000.000 km.\n\n**3. Escrever com potência de 10:** 144.000.000 = **144 × 10⁶** km. Resposta **E**.",
        {"A": "24 × 10⁵ = 2.400.000 km é 8 × 300.000: tratou 8 **minutos** como 8 **segundos**.",
         "B": "144 × 10⁵ acerta os algarismos (480 × 3 = 1.440), mas erra a potência: o resultado tem 9 algarismos (144.000.000), ou seja, 144 × 10⁶.",
         "C": "18 × 10⁶ = 60 × 300.000 é a distância de **1 minuto**-luz. Faltou multiplicar por 8.",
         "D": "24 × 10⁶ = 24.000.000 km não corresponde a 8 minutos-luz; é dez vezes o erro de A. Não encontramos uma conta natural que leve a esse valor."},
        "Antes de multiplicar, coloque tudo na **mesma unidade de tempo** (aqui, segundos). Depois, conte os zeros com cuidado.",
        [rec("ano_luz", "correta"), rec("ua", "dica"), rec("ass154", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Potências de 10 e conversão de unidades de tempo"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Distâncias astronômicas em minutos-luz")],
        "**Objetivo:** converter unidades e expressar um número grande com potência de 10.\n\n**O que facilita:** o texto dá o valor do segundo-luz.\n\n**O que dificulta:** esquecer a conversão minutos → segundos (A) ou errar a contagem de zeros (B).\n\n**Dados do INEP:** habilidade H12; dificuldade fácil.",
        "Peça que os alunos calculem a distância da Lua (cerca de 1,3 segundo-luz) e do Sol (8 minutos-luz) e construam uma escala do Sistema Solar no pátio.",
        "A distância média Terra-Sol (cerca de 150 milhões de km) é a unidade astronômica. A luz que vemos do Sol saiu de lá há cerca de 8 minutos.",
        recp("ano_luz", "ua"),
        (ASS.format(n=154),)),
    "155": mc(
        "Uma empresa tem 425 funcionários: 68 sem filhos, 153 com um filho, 119 com dois filhos e o restante com mais de dois. Só quem tem **pelo menos um filho** recebe um cartão para o sorteio de uma bicicleta (um cartão por pessoa).\n\nA pergunta: qual a probabilidade de a bicicleta sair para alguém com **exatamente dois filhos**?",
        "**1. Quem concorre:** só quem tem filhos: 425 − 68 = **357** cartões.\n\n**2. Casos favoráveis:** funcionários com exatamente dois filhos: **119**.\n\n**3. Probabilidade:** 119/357 (= 1/3). Resposta **D**.",
        {"A": "357/425 é a probabilidade de um funcionário **qualquer** ter pelo menos um filho, não a pedida.",
         "B": "238/425: 238 é o número de quem tem 1 filho ou mais de 2 (357 − 119), dividido pelo total da empresa. Não é o evento pedido nem o espaço amostral certo.",
         "C": "119/425 usa o total da empresa como espaço amostral. Mas quem não tem filhos **não recebe cartão** e não concorre.",
         "E": "1/119 é a chance de **uma pessoa específica** ser sorteada entre as 119 com dois filhos, e mesmo assim só se elas fossem as únicas concorrentes."},
        "Antes de dividir, defina o **espaço amostral**: só entram os casos que podem realmente acontecer (aqui, quem tem cartão).",
        [rec("evento_prob", "correta"), rec("bayes", "dica"), rec("mem155", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Espaço amostral restrito (probabilidade condicional)")],
        "**Objetivo:** calcular uma probabilidade com espaço amostral restrito.\n\n**O que facilita:** os números estão prontos.\n\n**O que dificulta:** usar 425 (todos) em vez de 357 (só quem concorre), erro que leva a C.\n\n**Dados do INEP:** habilidade H28; dificuldade fácil.",
        "Faça um sorteio em sala só entre quem tem irmãos, por exemplo. Peça que os alunos calculem antes a probabilidade de sair alguém com exatamente um irmão e comparem com a frequência em vários sorteios.",
        "Sorteios e promoções comerciais no Brasil precisam de autorização e regulamento, que define quem pode participar, ou seja, o espaço amostral.",
        recp("evento_prob"),
        (MEM.format(n=155),)),
    "156": mc(
        "O **truncamento** de um octaedro regular consiste em cortar, em cada vértice, uma pequena pirâmide por um plano. As seções não se cruzam.\n\nA pergunta: quantos vértices tem o octaedro truncado?",
        "O octaedro regular tem **6 vértices**, e em cada um chegam **4 arestas**. Ao cortar um vértice, ele desaparece e no lugar aparece uma face **quadrada**, com **4 novos vértices** (um em cada aresta cortada).\n\nTotal: 6 × 4 = **24 vértices**. Resposta **D**.\n\nConferência pela relação de Euler: o sólido tem 14 faces (8 hexágonos + 6 quadrados) e 36 arestas; V = A − F + 2 = 36 − 14 + 2 = 24.",
        {"A": "6 é o número de vértices do octaedro **original**. Eles são removidos pelos cortes.",
         "B": "8 é o número de **faces** do octaedro original.",
         "C": "14 é o número de **faces** do octaedro truncado (8 hexágonos + 6 quadrados).",
         "E": "30 soma os 6 vértices originais aos 24 novos. Mas os originais são cortados fora e deixam de existir."},
        "Truncar um vértice onde chegam **k** arestas troca 1 vértice por **k** vértices novos. Confira com a relação de Euler (V − A + F = 2).",
        [rec("arquimedes", "correta"), rec("truncatura", "dica"), rec("ass156", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Vértices do octaedro truncado e relação de Euler")],
        "**Objetivo:** contar elementos de um poliedro obtido por truncamento.\n\n**O que facilita:** a figura mostra as seções em cada vértice.\n\n**O que dificulta:** visualizar quantos vértices cada corte cria; quem conta faces ou soma os vértices originais erra.\n\n**Dados do INEP:** habilidade H7; dificuldade mediana.",
        "Monte um octaedro de papel ou massinha e corte os vértices com os alunos. Depois, peça que verifiquem a relação de Euler antes e depois do truncamento.",
        "O octaedro truncado preenche o espaço sem deixar buracos e aparece em estruturas de cristais e em espumas. É um dos 13 sólidos de Arquimedes.",
        recp("arquimedes", "truncatura"),
        (ASS.format(n=156),)),
    "157": mc(
        "Recipientes cilíndricos com **1 m de altura** e **raio externo de 25 cm** serão colocados, cada um, numa caixa em forma de paralelepípedo de **base quadrada**, com a mesma altura. A caixa deve ser a **menor possível**.\n\nA pergunta: qual a medida interna do lado da base da caixa?",
        "A menor caixa de base quadrada que contém o cilindro é aquela em que o círculo da base **encosta nos quatro lados** do quadrado (círculo inscrito no quadrado). Então o lado do quadrado é igual ao **diâmetro**: 2 × 25 = **50 cm**. Resposta **D**.",
        {"A": "25 cm é o **raio**. Uma caixa com esse lado só comportaria metade do diâmetro.",
         "B": "≈ 35 cm é 25 × √2 ≈ 35,4: é o lado do quadrado **inscrito** no círculo (o quadrado dentro do cilindro), o contrário do pedido.",
         "C": "≈ 39 cm é a circunferência da base dividida por 4 (2π × 25 ÷ 4 ≈ 39,3), como se o quadrado tivesse o mesmo perímetro do círculo. Com esse lado, o cilindro não caberia.",
         "E": "≈ 157 cm é o **comprimento da circunferência** da base (2π × 25), não o lado da caixa."},
        "Círculo dentro de quadrado, encostando nos lados: **lado = diâmetro**.",
        [rec("mem157", "correta", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Circunferência inscrita no quadrado: lado = diâmetro"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Cilindro dentro de prisma de base quadrada")],
        "**Objetivo:** relacionar círculo inscrito e quadrado circunscrito.\n\n**O que facilita:** a conta é uma multiplicação por 2.\n\n**O que dificulta:** confundir raio, diâmetro e circunferência, ou o quadrado inscrito com o circunscrito (B).\n\n**Dados do INEP:** habilidade H8; dificuldade mediana.",
        "Peça que os alunos coloquem uma lata (de leite em pó, por exemplo) dentro de uma caixa quadrada desenhada em papel e meçam. Depois calcule a fração de espaço desperdiçado (1 − π/4 ≈ 21%).",
        "O desperdício de espaço ao embalar objetos redondos em caixas quadradas é um problema real de logística; por isso latas costumam ser transportadas em fardos com arranjos especiais.",
        recp("mem157"),
        (MEM.format(n=157),)),
    "158": mc(
        "A conta de luz = consumo × tarifa + **Cosip**. Tarifas por faixa: até 100 kWh, R$ 0,90/kWh; de 101 a 200 kWh, R$ 1,00/kWh; acima de 200 kWh, R$ 1,20/kWh. Cosip: **R$ 10** (até 200 kWh) ou **R$ 12** (acima de 200 kWh). A pessoa já consumiu **180 kWh** e quer que a conta não passe de **R$ 220,00**.\n\nA pergunta: quantos kWh ela ainda pode consumir?",
        "**1. Custo até 200 kWh:** 100 × 0,90 + 100 × 1,00 = **R$ 190**, com Cosip de R$ 10 → **R$ 200**. Ainda dá para passar de 200 kWh.\n\n**2. Acima de 200 kWh:** a Cosip passa a R$ 12. Conta = 190 + 1,20·x + 12 ≤ 220 → 1,20·x ≤ 18 → **x ≤ 15 kWh** acima de 200.\n\n**3. Consumo total máximo:** 200 + 15 = 215 kWh. Como ela já gastou 180, o limite **a partir de agora** é 215 − 180 = **35 kWh**. Resposta **B**.",
        {"A": "Com 30 kWh (total de 210), a conta seria 190 + 12 + 12 = R$ 214: cabe, mas não é o **limite**. Não identificamos um erro natural que leve exatamente a 30.",
         "C": "40 sai de manter a tarifa de R$ 1,00 e a Cosip de R$ 10 acima de 200 kWh: 190 + x + 10 ≤ 220 → x = 20 além dos 200 (total 220 → 40 a partir de 180). A tarifa e a Cosip mudam depois de 200 kWh.",
         "D": "Com 42 kWh (total de 222), a conta seria 190 + 1,2 × 22 + 12 = R$ 228,40, acima da meta. Não identificamos a origem desse valor.",
         "E": "50 sai de ignorar a Cosip e usar tarifa de R$ 1,00 acima de 200 kWh (190 + x ≤ 220 → x = 30 além dos 200)."},
        "Em tarifas por faixa, calcule **o custo acumulado até o fim de cada faixa** e veja em qual faixa o limite cai. Não esqueça que taxas fixas também podem mudar de faixa.",
        [rec("mem158", "correta", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Função definida por partes (tarifa por faixas)"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação para limite de consumo")],
        "**Objetivo:** trabalhar com uma função definida por faixas e uma inequação.\n\n**O que facilita:** os valores das faixas são redondos.\n\n**O que dificulta:** lembrar que a Cosip muda acima de 200 kWh e que a resposta é o consumo **a partir de 180 kWh**, não o total.\n\n**Dados do INEP:** habilidade H23; dificuldade mediana.",
        "Leve contas de luz reais (sem dados pessoais) e peça que os alunos identifiquem consumo, tarifa, tributos e a contribuição de iluminação pública. Depois simulem quanto a conta mudaria com 10% menos consumo.",
        "A Contribuição de Iluminação Pública é cobrada na conta de luz e definida por cada município. As tarifas residenciais variam entre as distribuidoras do país.",
        recp("mem158"),
        (MEM.format(n=158),)),
    "159": mc(
        "Cinco reservatórios tiveram estes volumes de chuva e dias de precipitação:\n- I: 350 mm em 29 dias\n- II: 382 mm em 30 dias\n- III: 390 mm em 31 dias\n- IV: 389 mm em 33 dias\n- V: 338 mm em 29 dias\n\nA pergunta: em qual reservatório é **maior a razão** milímetros/dias?",
        "Divida o volume pelos dias:\n- I: 350/29 ≈ 12,07\n- **II: 382/30 ≈ 12,73**\n- III: 390/31 ≈ 12,58\n- IV: 389/33 ≈ 11,79\n- V: 338/29 ≈ 11,66\n\nA maior razão é a do reservatório **II**. Resposta **B**.",
        {"A": "I tem razão ≈ 12,07, menor que a de II.",
         "C": "III tem o **maior volume** (390 mm) e a maior diferença volume − dias, mas choveu em mais dias: razão ≈ 12,58.",
         "D": "IV tem muitos milímetros, mas também o **maior número de dias** (33): razão ≈ 11,79.",
         "E": "V tem a **menor** razão (≈ 11,66)."},
        "Para comparar razões próximas, faça as divisões com uma casa decimal ou compare frações cruzando (a/b > c/d se a·d > c·b).",
        [rec("ass159", "correta", "Plataforma Assaad"), rec("mem159", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Comparação de razões (chuva por dia)")],
        "**Objetivo:** comparar razões com valores próximos.\n\n**O que facilita:** as contas são diretas.\n\n**O que dificulta:** as razões são muito próximas (entre 11,7 e 12,7), e o maior volume (III) atrai quem não divide.\n\n**Dados do INEP:** habilidade H4; dificuldade mediana.",
        "Mostre a técnica de comparar frações por produto cruzado (382 × 31 com 390 × 30) e compare com o uso da calculadora. Discuta o que a razão mm/dia significa (intensidade média da chuva nos dias chuvosos).",
        "Crises hídricas recentes em várias regiões do Brasil tornaram comuns as notícias sobre volumes de chuva e níveis de reservatórios. A forma como a chuva se distribui ao longo dos dias afeta a recarga dos mananciais.",
        recp("ass159", "mem159"),
        (ASS.format(n=159), MEM.format(n=159))),
    "160": mc(
        "O gráfico mostra os salários médios de contratação de homens e mulheres, de dois em dois anos, de 2003 a 2015:\n- Homens: 883; 957; 1.048; 1.107; 1.201; 1.292; 1.306\n- Mulheres: 826; 874; 953; 987; 1.043; 1.117; 1.142\n\nA pergunta: qual valor mais se aproxima da **diferença salarial média** entre homens e mulheres nesse período?",
        "**1. Diferença em cada ano:** 57; 83; 95; 120; 158; 175; 164.\n\n**2. Soma:** 57 + 83 + 95 + 120 + 158 + 175 + 164 = **852**.\n\n**3. Média:** 852 ÷ 7 ≈ **121,7**. Resposta **A**.\n\n(Mesmo resultado fazendo média dos homens menos média das mulheres: ≈ 1.113,4 − 991,7 ≈ 121,7.)",
        {"B": "120 é a diferença de 2009, que é a **mediana** das sete diferenças, não a média.",
         "C": "110,5 é a média só entre a **primeira e a última** diferença ((57 + 164) ÷ 2), ignorando os outros anos.",
         "D": "Não encontramos uma conta natural que dê 82. Com sete diferenças cuja soma é 852, uma média de 82 exigiria soma de apenas 574.",
         "E": "Também não encontramos a origem de 65,5. Exigiria soma de 458,5, quase metade da soma real; só a diferença de 2003 (57) fica abaixo desse valor."},
        "Média de diferenças = soma das diferenças ÷ número de anos. Não confunda com mediana (valor do meio) nem com a média dos extremos.",
        [rec("media", "correta"), rec("ass160", "analise", "Plataforma Assaad"), rec("mem160", "C", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média das diferenças salariais"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de linhas com duas séries")],
        "**Objetivo:** ler dados de um gráfico e calcular uma média.\n\n**O que facilita:** os valores estão escritos no gráfico.\n\n**O que dificulta:** são 14 números para ler e 7 subtrações; a mediana (B) fica muito perto da média e exige conta cuidadosa.\n\n**Dados do INEP:** habilidade H27; dificuldade mediana.",
        "Peça que os alunos calculem também a diferença **percentual** em cada ano (diferença ÷ salário das mulheres) e discutam se a desigualdade aumentou ou diminuiu em termos relativos.",
        "A Lei 14.611/2023 estabeleceu regras de igualdade salarial entre mulheres e homens e obriga empresas maiores a publicar relatórios de transparência salarial.",
        recp("media"),
        (ASS.format(n=160), MEM.format(n=160))),
}

salvar(PROVA, F)

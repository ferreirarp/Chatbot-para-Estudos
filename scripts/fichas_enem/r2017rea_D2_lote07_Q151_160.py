#!/usr/bin/env python3
"""ENEM 2017, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 151 a 160.

Todas as fichas têm página de resolução publicada. As que ficaram sem link na sessão original
ganharam o link numa rodada posterior de buscas só para links (DES_L, ASS_L, AG_L); as análises
mantêm a conferência por dois caminhos feita antes."""
from base import cl, mc, novo, rec, recp, salvar
from r2017rea_D2_comum import PROVA, inep, registrar

MAT, FIS = "Matemática", "Física"

D = "https://descomplica.com.br/gabarito-enem/questoes/2017-segunda-aplicacao/segundo-dia/"
# Links da rodada de buscas só de links: páginas cujo título ou resumo identifica a questão
# do ENEM 2017 2ª aplicação/PPL, caderno azul, vistas em resultados de busca.
DES_L = {
    151: D + "uma-escola-organizou-uma-corrida-de-revezamento-4-x-400-metros-que-consiste-em-uma-prova-esportiva/",
    152: D + "uma-fabrica-de-papel-higienico-produz-embalagens-com-quatro-rolos-de-30-m-cada-cujo-preco/",
    153: D + "0-habito-cristalino-e-um-termo-utilizado-por-mineralogistas-para-descrever-aparencia-tipica-de-um/",
    154: D + "um-sistema-de-depreciacao-linear-estabelecendo-que-apos-10-anos-o-valor-monetario-de-um-bem-sera/",
    155: D + "um-programa-de-televisao-criou-um-perfil-em-uma-rede-social-e-ideia-era-que-esse-perfil-fosse/",
    156: D + "o-grafico-mostra-expansao-da-base-de-assinantes-de-telefonia-celular-no-brasil-em-milhoes/",
    157: D + "0-estado-de-qualquer-substancia-gasosa-e-determinado-pela-medida-de-tres-grandezas-o-volume-v/",
    158: D + "uma-reparticao-publica-possui-um-sistema-que-armazena-em-seu-banco-de-dados-todos-os-oficios/",
    159: D + "baixa-procura-por-carne-bovina-e-o-aumento-de-oferta-de-animais-para-abate-fizeram-com-que-o-preco/",
}
ASS_L = {
}
AG_L = {
}
fontes = registrar({160: D + "uma-televisao-pode-ser-posicionada-de-modo-que-se-consiga-enxergar-os-detalhes-de-uma-imagem-em-alta/"} | DES_L, ASS_L, AG_L)


def sem(caminhos, letra):
    """Frase da análise: há resolução publicada (ver recursos) e a conferência por dois caminhos."""
    return ("**Resolução publicada:** há resolução desta questão (ver recursos); além disso, "
            f"resolvi por dois caminhos ({caminhos}), e ambos levam a {letra}, "
            "igual ao gabarito oficial.\n\n")


F = {
    "151": mc(
        "Num revezamento 4 × 400 m, a equipe fez **325 s**. O 2º corredor foi **15 s mais rápido** que o 1º; o 3º, **5 s mais rápido** que o 2º; o 4º fez **3/4 do tempo** do 1º.\n\nA pergunta: em quanto tempo o último atleta fez seus 400 m?",
        "Chame de t o tempo do 1º corredor:\n\n- 2º: t − 15;\n- 3º: t − 20;\n- 4º: 0,75t.\n\nSoma: t + (t − 15) + (t − 20) + 0,75t = 325 → 3,75t = 360 → **t = 96 s**.\n\nÚltimo atleta: 0,75 × 96 = **72 s**.\n\n**Conferência:** 96 + 81 + 76 + 72 = 325 s. Resposta **D**.",
        {"A": "58 s sai de ler \"mais rápido\" como \"mais tempo\": t + (t + 15) + (t + 20) + 0,75t = 325 → 3,75t = 290 → t ≈ 77,3 s e 0,75t = 58 s (conferido em Python). Mais rápido significa **menos** tempo.",
         "B": "61 ≈ 0,75 × 81,25: dividiu 325 por 4 como se todos tivessem o mesmo tempo (conferido).",
         "C": "69 s sai de tomar o 3º corredor como 5 s mais rápido que o **primeiro** (t − 5), e não que o segundo: 3,75t = 345 → t = 92 s e 0,75 × 92 = 69 s (conferido em Python).",
         "E": "96 s é o tempo do **primeiro** corredor; faltou calcular os 3/4 (conferido)."},
        "Escreva o tempo de cada corredor em função do tempo do primeiro e some tudo.",
        [rec("des151", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação do 1º grau: tempos de um revezamento")],
        "**Objetivo:** traduzir relações verbais em uma equação do 1º grau.\n\n**O que facilita:** todas as relações dependem do 1º corredor.\n\n**O que dificulta:** \"5 s mais rápido que o segundo\" exige subtrair em cadeia (t − 15 − 5); e o aluno precisa lembrar que a pergunta é sobre o 4º, não o 1º (96, E, conferido).\n\n" + sem("equação em função do 1º tempo e conferência pela soma 96 + 81 + 76 + 72", "D") + inep(151),
        "Peça que os alunos inventem um revezamento com regras parecidas e troquem os problemas entre si para resolver.",
        "O recorde mundial masculino do revezamento 4 × 400 m está abaixo de 2 min 55 s, cerca de 44 s por atleta, bem menos que os tempos da corrida escolar da questão.",
        recp("des151"),
        fontes(151)),
    "152": mc(
        "A embalagem atual tem **4 rolos de 30 m** por **R$ 3,60**. A nova terá **10 rolos de 50 m**, com preço equivalente, mas com **10% de desconto** no lançamento.\n\nA pergunta: qual será o preço de venda da nova embalagem?",
        "**Caminho 1 (preço por metro):** embalagem atual = 4 × 30 = 120 m por R$ 3,60 → R$ 0,03 por metro. Nova = 10 × 50 = 500 m → 500 × 0,03 = R$ 15,00. Com 10% de desconto: 15 × 0,9 = **R$ 13,50**.\n\n**Caminho 2 (proporção):** 500 m ÷ 120 m = 25/6 da embalagem atual → 3,60 × 25/6 = 15,00 → × 0,9 = **R$ 13,50**.\n\nResposta **D**. (Conferido em Python.)",
        {"A": "8,10 = 3,60 × 10/4 × 0,9: comparou só o número de rolos, esquecendo que os novos rolos são maiores (conferido).",
         "B": "9,00 = 3,60 × 10/4: além de comparar só rolos, esqueceu o desconto (conferido).",
         "C": "9,90 = 9,00 × 1,1: comparou só rolos e **somou** 10% em vez de descontar (conferido).",
         "E": "15,00 é o preço equivalente **sem** o desconto de 10% (conferido)."},
        "Compare pelo comprimento total de papel, não pelo número de rolos.",
        [rec("des152", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Preço por unidade de medida (R$/m)"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Desconto percentual")],
        "**Objetivo:** comparar preços por unidade e aplicar desconto.\n\n**O que facilita:** o preço por metro dá número redondo (R$ 0,03).\n\n**O que dificulta:** comparar só o número de rolos é a armadilha principal (8,10, 9,00 e 9,90 vêm daí, todos conferidos).\n\n" + sem("preço por metro e proporção entre comprimentos", "D") + inep(152),
        "Leve embalagens de papel higiênico de marcas e tamanhos diferentes e peça que os alunos calculem o preço por metro para descobrir qual compensa.",
        "Desde 2022 o Inmetro exige que embalagens de papel higiênico informem com destaque o comprimento total; mudanças silenciosas no tamanho do rolo (\"reduflação\") são alvo do Procon.",
        recp("des152"),
        fontes(152)),
    "153": mc(
        "O cristal de **granada** tem a forma de um poliedro convexo com **30 arestas** e **20 vértices**.\n\nA pergunta: quantas faces tem esse poliedro?",
        "**Caminho 1 (relação de Euler):** para poliedros convexos, V − A + F = 2.\n\n20 − 30 + F = 2 → **F = 12**.\n\n**Caminho 2 (conferência pela forma):** o **dodecaedro regular** (12 pentágonos) tem 12 × 5 ÷ 2 = **30 arestas** e 12 × 5 ÷ 3 = **20 vértices**, exatamente os dados. Confirma **12 faces**.\n\nResposta **B**.",
        {"A": "10 = 30 − 20: esqueceu o \"+ 2\" da relação de Euler (conferido).",
         "C": "25 não sai de nenhum erro comum que eu tenha reproduzido; um poliedro com 25 faces, 20 vértices e 30 arestas violaria a relação de Euler.",
         "D": "42 também não foi reproduzido por erro comum; seria impossível com os dados (Euler daria V − A + F = 32).",
         "E": "50 = 30 + 20: somou arestas e vértices (conferido)."},
        "Use V − A + F = 2.",
        [rec("des153", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Relação de Euler em poliedros convexos")],
        "**Objetivo:** aplicar a relação de Euler.\n\n**O que facilita:** é aplicação direta da fórmula.\n\n**O que dificulta:** lembrar a fórmula com o sinal correto; sem o \"+ 2\" chega-se a 10 (A), conferido.\n\n" + sem("relação de Euler e conferência com o dodecaedro regular, que tem exatamente 30 arestas e 20 vértices", "B") + inep(153),
        "Monte poliedros com canudos e massinha e peça que os alunos contem V, A e F, verificando a relação de Euler em cada um.",
        "A granada é a pedra de janeiro e é extraída em Minas Gerais e na Bahia; seus cristais costumam ter 12 ou 24 faces bem formadas.",
        recp("des153"),
        fontes(153)),
    "154": mc(
        "Na depreciação linear, o valor de um bem cai em linha reta até **zero após 10 anos**. Uma pessoa comprou os bens A (**US$ 1 200**) e B (**US$ 900**).\n\nA pergunta: após **8 anos**, qual será a diferença entre os valores dos dois bens?",
        "**Caminho 1 (valor de cada bem):** em 8 anos o bem perde 8/10 do valor; sobra **20%**.\n\n- A: 0,2 × 1 200 = 240;\n- B: 0,2 × 900 = 180.\n\nDiferença: 240 − 180 = **60 dólares**.\n\n**Caminho 2 (diferença direta):** a diferença inicial (300) também se deprecia linearmente: 0,2 × 300 = **60**.\n\nResposta **B**.",
        {"A": "30 = 300 ÷ 10: é quanto a diferença diminui **por ano**, não o que sobra após 8 anos (conferido).",
         "C": "75 = 300 ÷ 4 não corresponde a nenhum passo lógico que eu tenha reproduzido; a fração restante após 8 anos é 1/5, não 1/4.",
         "D": "240 é o valor do bem A após 8 anos (ou o quanto a diferença caiu, 0,8 × 300); não é a diferença final (conferido).",
         "E": "300 é a diferença **inicial**; ignorou a depreciação."},
        "Após 8 de 10 anos, que fração do valor ainda resta?",
        [rec("des154", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim decrescente: depreciação linear"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de gráfico de reta")],
        "**Objetivo:** usar função afim para modelar depreciação.\n\n**O que facilita:** o gráfico mostra que o valor zera em 10 anos.\n\n**O que dificulta:** confundir o que **sobra** (20%) com o que **foi perdido** (80%) leva a 240 (D), conferido.\n\n" + sem("valor de cada bem após 8 anos e depreciação da diferença inicial", "B") + inep(154),
        "Peça que os alunos escrevam a lei de formação do valor de cada bem (V = 1 200 − 120t e V = 900 − 90t) e tracem as duas retas no mesmo plano.",
        "Empresas brasileiras usam taxas de depreciação definidas pela Receita Federal: computadores em 5 anos, veículos em 5 anos, edificações em 25 anos.",
        recp("des154"),
        fontes(154)),
    "155": mc(
        "Um perfil será sorteado entre seguidores aprovados num teste. Dos **um milhão** de seguidores, **80% são fãs**. O teste aprova **90% dos fãs** e **15% dos não fãs**.\n\nA pergunta: qual a razão entre a probabilidade de o sorteado ser fã e a de ser não fã?",
        "**Caminho 1 (frações):**\n\n- fãs aprovados: 0,8 × 0,9 = **0,72** do total;\n- não fãs aprovados: 0,2 × 0,15 = **0,03** do total.\n\nRazão = 0,72 ÷ 0,03 = **24**.\n\n**Caminho 2 (números absolutos):** fãs aprovados = 800 000 × 0,9 = 720 000; não fãs aprovados = 200 000 × 0,15 = 30 000. Razão = 720 000 ÷ 30 000 = **24**.\n\nResposta **D**. (Conferido em Python.)",
        {"A": "1 não foi reproduzido por nenhum erro comum; as duas probabilidades são muito diferentes.",
         "B": "4 = 80% ÷ 20%: comparou só a proporção de fãs, sem o teste (conferido).",
         "C": "6 = 90% ÷ 15%: comparou só as taxas de aprovação, sem considerar que há 4 vezes mais fãs (conferido).",
         "E": "96 = 24 × 4: multiplicou de novo pela proporção 80/20, contando duas vezes a vantagem dos fãs (conferido)."},
        "Quantos fãs passam no teste? E quantos não fãs?",
        [rec("des155", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade com duas etapas e razão entre probabilidades"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem de porcentagem")],
        "**Objetivo:** combinar duas porcentagens sucessivas e comparar probabilidades.\n\n**O que facilita:** o total de um milhão permite trabalhar com números absolutos.\n\n**O que dificulta:** usar só uma das informações (80/20 ou 90/15) leva a B ou C, ambos conferidos.\n\n" + sem("frações do total e números absolutos", "D") + inep(155),
        "Desenhe uma árvore de probabilidades com os ramos fã/não fã e aprovado/reprovado e peça que os alunos preencham cada ramo.",
        "Sorteios em redes sociais precisam de autorização da Secretaria de Prêmios e Apostas do Ministério da Fazenda quando envolvem prêmios; exigir teste ou compra muda as regras.",
        recp("des155"),
        fontes(155)),
    "156": mc(
        "O gráfico mostra os assinantes de celular no Brasil (em milhões): 2006: 99,92; **2007: 120,98**; 2008: 150,64; 2009: 173,96; 2010: 202,94; **2011: 224,02**.\n\nA pergunta: qual foi a taxa de crescimento de 2007 para 2011?",
        "Taxa de crescimento = (valor final − valor inicial) ÷ valor inicial:\n\n(224,02 − 120,98) ÷ 120,98 = 103,04 ÷ 120,98 ≈ 0,8517 = **85,17%**.\n\n**Conferência:** 224,02 ÷ 120,98 ≈ 1,8517, ou seja, o valor de 2011 é 185,17% do de 2007; o **aumento** é 185,17% − 100% = 85,17%. Resposta **B**. (Conferido em Python.)",
        {"A": "8,53% é cerca de 10 vezes menor que o correto (85,17%); parece um erro de vírgula, mas o valor exato desse deslocamento seria 8,52%.",
         "C": "103,04 é o aumento em **milhões** de assinantes (224,02 − 120,98), não uma porcentagem (conferido).",
         "D": "185,17% é a razão 2011/2007; esqueceu de subtrair os 100% iniciais (conferido).",
         "E": "345,00 = 120,98 + 224,02: somou os valores de 2007 e 2011 em vez de subtrair (conta conferida em Python); uma soma de assinantes nem é uma taxa de crescimento."},
        "Taxa de crescimento = aumento ÷ valor inicial. Qual é o valor inicial, o de 2007?",
        [rec("des156", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Taxa de crescimento percentual entre dois anos"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de colunas")],
        "**Objetivo:** calcular variação percentual a partir de um gráfico.\n\n**O que facilita:** os valores estão escritos sobre as colunas.\n\n**O que dificulta:** escolher o ano correto (2007, não 2006) e não confundir razão (185,17%) com aumento (85,17%), ambos conferidos.\n\n" + sem("variação dividida pelo valor inicial e razão final/inicial menos 100%", "B") + inep(156),
        "Peça que os alunos calculem a taxa de crescimento ano a ano e verifiquem se o crescimento acelerou ou desacelerou.",
        "O número de linhas de celular no Brasil passou de 250 milhões em meados dos anos 2010 e depois caiu, com o fim dos vários chips pré-pagos por pessoa e a migração para o pós-pago.",
        recp("des156"),
        fontes(156)),
    "157": mc(
        "Para um gás ideal, (P·V)/T é constante. Um reservatório de gás é comprimido até **metade do volume** e, ao mesmo tempo, a **temperatura quadruplica**. P₀ e P₁ são as pressões antes e depois.\n\nA pergunta: qual é a relação entre P₀ e P₁?",
        "**Caminho 1 (igualdade):** P₀·V₀/T₀ = P₁·(V₀/2)/(4T₀).\n\nCancelando V₀ e T₀: P₀ = P₁/8 → **P₁ = 8P₀**.\n\n**Caminho 2 (efeitos separados):** reduzir o volume à metade dobra a pressão (× 2); quadruplicar a temperatura multiplica a pressão por 4 (× 4). Total: × 8.\n\nResposta **E**.",
        {"A": "P₀/8 é a relação invertida: a pressão **aumenta**, porque volume menor e temperatura maior aumentam a pressão.",
         "B": "P₀/2: inverteu o efeito do volume e ignorou a temperatura.",
         "C": "Pressão constante exigiria que os efeitos se anulassem; aqui os dois efeitos aumentam a pressão.",
         "D": "2P₀ considera só a redução do volume e esquece que a temperatura quadruplicou."},
        "O que acontece com a pressão quando o volume cai pela metade? E quando a temperatura quadruplica?",
        [rec("des157", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Manipulação algébrica da relação PV/T = constante"),
         cl(FIS, "O calor e os fenômenos térmicos", "Comportamento de Gases ideais", "Lei geral dos gases")],
        "**Objetivo:** manipular uma relação de proporcionalidade com três variáveis.\n\n**O que facilita:** os fatores (1/2 e 4) são simples.\n\n**O que dificulta:** é fácil inverter a relação (P₀/8) ao isolar P₁.\n\n" + sem("igualdade algébrica e efeitos multiplicativos separados", "E") + inep(157),
        "Mostre a lei com uma seringa tampada: empurrar o êmbolo aumenta a pressão (o dedo sente); aquecer o ar com as mãos também.",
        "Panelas de pressão e pneus de carro seguem essa lei: por isso a calibragem deve ser feita com o pneu frio.",
        recp("des157"),
        fontes(157)),
    "158": mc(
        "Cada documento recebe um código: **8 dígitos da data (DDMMAAAA)** + **2 dígitos do tipo** (ofício 01, memorando 02, carta 03) + **3 dígitos da ordem**. Exemplo: 0703201201003 = ofício de 07/03/2012, ordem 003.\n\nA pergunta: qual é o código do **memorando de ordem 012** emitido em **27 de janeiro de 2001**?",
        "Montando parte por parte:\n\n- data 27/01/2001 → **27012001**;\n- memorando → **02**;\n- ordem 12 → **012**.\n\nCódigo: **2701200102012**. Resposta **E**.\n\n**Conferência:** o código tem 13 dígitos, como o exemplo, e lido de volta dá dia 27, mês 01, ano 2001, tipo 02, ordem 012.",
        {"A": "Começa com 012 (a ordem) e escreve a data fora do padrão DDMMAAAA.",
         "B": "Começa com 02 (o tipo) antes da data; a data deve vir primeiro.",
         "C": "Põe o tipo (02) antes da data; a ordem dos blocos está trocada.",
         "D": "Data certa, mas troca tipo e ordem: 01 (que seria ofício) e 202 no fim."},
        "Escreva primeiro a data no formato DDMMAAAA, depois o tipo e por fim a ordem com três dígitos.",
        [rec("des158", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Codificação numérica por blocos (sistema posicional)")],
        "**Objetivo:** interpretar e aplicar uma regra de codificação.\n\n**O que facilita:** há um exemplo completo no texto.\n\n**O que dificulta:** as alternativas usam os mesmos algarismos em ordens diferentes; um bloco fora do lugar muda tudo.\n\n" + sem("montagem bloco a bloco e leitura de volta do código obtido", "E") + inep(158),
        "Peça que os alunos decodifiquem o próprio CPF (o dígito que indica a região fiscal) ou um código de barras de boleto, identificando o que cada bloco significa.",
        "Sistemas públicos como o SEI usam códigos com data e tipo de documento para rastrear processos; a padronização facilita buscas e auditorias.",
        recp("des158"),
        fontes(158)),
    "159": mc(
        "Em 2012, o preço da arroba do boi caiu de **R$ 100,00 para R$ 93,00**.\n\nA pergunta: com o mesmo dinheiro destinado à carne, quanto o consumidor ganhou ou perdeu em poder de compra?",
        "**Caminho 1 (dinheiro fixo de R$ 100):** antes comprava 100 ÷ 100 = 1 arroba; agora compra 100 ÷ 93 ≈ **1,0753 arroba**. Ganho de cerca de **7,5%**.\n\n**Caminho 2 (razão):** o poder de compra é inversamente proporcional ao preço: 100/93 − 1 = 7/93 ≈ 0,0753 = **7,5%**.\n\nResposta **C**: ganhou 7,5% em poder aquisitivo. (Conferido em Python: 7,53%.)",
        {"A": "6,5% não foi reproduzido por nenhum erro comum que eu tenha testado; fica abaixo até da queda de preço (7%).",
         "B": "7% é a queda do **preço** (7 em 100); o ganho em quantidade é 7 em 93, ou seja, maior (conferido).",
         "D": "O preço caiu: com o mesmo dinheiro compra-se **mais**, então houve ganho, não perda.",
         "E": "Tem o número certo (7,5%), mas o sentido errado: o consumidor ganhou."},
        "Com R$ 100, quantas arrobas se compravam antes e quantas agora?",
        [rec("des159", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Variação percentual do poder de compra quando o preço cai"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Grandezas inversamente proporcionais: preço e quantidade")],
        "**Objetivo:** perceber que queda de preço e ganho de poder de compra têm porcentagens diferentes.\n\n**O que facilita:** os valores são simples.\n\n**O que dificulta:** a resposta \"intuitiva\" é 7% (B), igual à queda do preço; o ganho real é 7/93 (conferido).\n\n" + sem("quantidade comprada com R$ 100 antes e depois e razão inversa dos preços", "C") + inep(159),
        "Compare com um aumento: se o preço sobe de 100 para 107, a perda de poder de compra é 7%? Peça que os alunos calculem (7/107 ≈ 6,5%) e discutam a assimetria.",
        "O preço da arroba do boi é acompanhado diariamente pelo Cepea/Esalq-USP; ciclos de oferta de gado fazem o preço da carne subir e cair ao longo dos anos.",
        recp("des159"),
        fontes(159)),
    "160": mc(
        "Para uma TV de **32 polegadas**, a distância ideal é **1,8 m**. Suponha que distância e tamanho de tela sejam **diretamente proporcionais**.\n\nA pergunta: a que distância, aproximadamente, deve ficar quem tem uma TV de **60 polegadas**?",
        "Proporção direta: d/60 = 1,8/32 → d = 1,8 × 60 ÷ 32 = **3,375 m** ≈ **3,37 m**.\n\n**Conferência:** 60 polegadas é 60/32 = 1,875 vez 32; 1,8 × 1,875 = 3,375. Resposta **D**. (Conferido em Python.)",
        {"A": "0,33 não foi reproduzido por nenhum erro comum que eu tenha testado; distância menor para tela maior contraria a proporção direta.",
         "B": "0,96 = 1,8 × 32 ÷ 60: tratou as grandezas como **inversamente** proporcionais (conferido).",
         "C": "1,57 não foi reproduzido por um erro comum; é menor que 1,8 m, o que já contraria a proporção direta (tela maior, distância maior).",
         "E": "3,60 = 1,8 × 2: arredondou 60 para o dobro de 32 (64) (conferido); a razão exata é 1,875."},
        "Monte a regra de três: 32 está para 1,8 assim como 60 está para d.",
        [rec("des160", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Regra de três direta: tamanho da tela × distância ideal")],
        "**Objetivo:** aplicar proporcionalidade direta.\n\n**O que facilita:** o texto diz que a proporção é direta.\n\n**O que dificulta:** montar a regra de três invertida dá 0,96 (B), conferido.\n\n" + inep(160),
        "Peça que os alunos meçam a diagonal da TV de casa e a distância do sofá e comparem com a regra da questão.",
        "Fabricantes recomendam distâncias menores para TVs 4K que para as de alta definição comum, porque a maior resolução permite ficar mais perto sem ver os pixels.",
        recp("des160"),
        fontes(160)),
}

salvar(PROVA, F)

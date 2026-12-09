#!/usr/bin/env python3
"""ENEM 2018, reaplicação/PPL, 2º dia (caderno 19, azul): fichas das questões 151 a 160.

Todas as fichas têm resolução publicada (Plataforma Assaad; Q158 também Projeto Agatha). As das Q154 e
Q155 vieram da sessão original; as demais, de uma rodada de buscas posterior só para links. As
análises mantêm a conferência por dois caminhos feita antes.
"""
from base import cl, mc, novo, rec, recp, salvar
from r2018rea_D2_comum import inep

PROVA = "2018_reaplicacao_D2_CD19"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad com título "Questão N, caderno azul do ENEM PPL 2018" vistas em resultados de busca
ASS = {154: "https://plataformaassaad.com.br/?p=23848", 155: "https://plataformaassaad.com.br/?p=23847"}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

SEM = ("Há resolução publicada desta questão (ver recursos); além disso, "
       "resolvi duas vezes por caminhos diferentes, ")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS,) if n in d) + extra


# páginas cujo título (ou resumo) identifica a questão do ENEM PPL 2018, caderno azul,
# vistas em resultados de busca na rodada de links
novo("ass151", "Questão 151 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23837", "comentario")
novo("ass152", "Questão 152 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23850", "comentario")
novo("ass153", "Questão 153 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23849", "comentario")
novo("ass156", "Questão 156 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23846", "comentario")
novo("ass157", "Questão 157 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23845", "comentario")
novo("ass158", "Questão 158 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23844", "comentario")
novo("ass159", "Questão 159 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23843", "comentario")
novo("ass160", "Questão 160 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23842", "comentario")
novo("ag158", "ENEM 2018 PPL, questão 158 (caderno azul): resolução do Projeto Agatha",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/cinematica-3/05-enem-2018-ppl-um-projetil-e-lancado-por-um-canhao-e-atinge-o-solo-a-uma-distancia-de-150-metros-do-ponto-de.php", "comentario")

F = {
    "151": mc(
        "Uma pessoa de **167 kg** faz um regime em que a perda mensal deve ser **inferior a 5 kg**. Perdeu **4 kg/mês nos 3 primeiros meses** e **3 kg/mês nos 4 meses seguintes**. Depois, deve perder uma quantidade **fixa** por mês até chegar a **71 kg**.\n\nA pergunta: qual é a duração mínima do regime, em meses?",
        "**1. Massa após 7 meses:** 167 − 3 × 4 − 4 × 3 = 167 − 24 = **143 kg**.\n\n**2. Falta perder:** 143 − 71 = **72 kg**.\n\n**3. Perda mensal fixa menor que 5 kg:** com n meses, a perda mensal é 72/n < 5 → n > 14,4 → **n = 15** no mínimo (perdendo 4,8 kg por mês).\n\n**4. Total:** 7 + 15 = **22 meses**. Resposta **D**. (Conferido em Python.)",
        {"A": "15 são só os meses da última fase; faltou somar os 7 meses iniciais.",
         "B": "20 ≈ 96 ÷ 5 = 19,2 arredondado para cima: tratou a perda total (167 − 71 = 96 kg) toda a menos de 5 kg/mês, ignorando as fases já cumpridas (conferido).",
         "C": "21 = 7 + 14: arredondou 14,4 para baixo; com 14 meses a perda seria 72 ÷ 14 ≈ 5,14 kg/mês, acima do limite (conferido).",
         "E": "25 = 7 + 72 ÷ 4: supôs perda mensal inteira de 4 kg; o enunciado só exige menos de 5 kg, e 4,8 kg/mês é permitido (conferido)."},
        "Ache quanto falta perder depois dos 7 primeiros meses e divida por um valor **menor que 5**. Quantos meses inteiros, no mínimo?",
        [rec("ass151", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "desigualdades", "Inequação com número inteiro mínimo de meses"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Problema em etapas com subtrações e divisão")],
        "**Objetivo:** organizar um problema em fases e resolver uma inequação com solução inteira.\n\n**O que facilita:** as contas são pequenas.\n\n**O que dificulta:** interpretar \"inferior a 5 kg\" (a perda pode ser 4,8 kg, não precisa ser inteira) e arredondar **para cima** (n > 14,4). Os distratores B, C e E foram reproduzidos em Python. " + SEM + "pela inequação 72/n < 5 e testando n = 14 (5,14 kg/mês, proibido) e n = 15 (4,8 kg/mês, permitido).\n\n" + inep(151),
        "Peça aos alunos que montem a tabela mês a mês da massa corporal e marquem quando o objetivo é atingido em cada estratégia de perda.",
        "Nutricionistas costumam recomendar perdas graduais de peso, porque perdas rápidas aumentam o risco de perda de massa muscular e de efeito sanfona.",
        recp("ass151"),
        ("https://plataformaassaad.com.br/?p=23837",)),
    "152": mc(
        "O quadro traz o IDHM de cinco cidades em 1990, 2000 e 2010:\n- São Caetano do Sul: 0,77; 0,77; 0,92\n- Águas de São Pedro: 0,67; 0,76; 0,85\n- Florianópolis: 0,65; 0,80; 0,80\n- Balneário Camboriú: 0,79; 0,79; 0,79\n- Vitória: 0,73; 0,78; 0,77\n\nA pergunta: qual cidade tem a **menor média aritmética** dos três IDHM?",
        "Some os três valores de cada cidade (é o mesmo que comparar médias, pois todas têm 3 valores):\n\n- São Caetano: 2,46 → média 0,82\n- Águas de São Pedro: 2,28 → 0,76\n- **Florianópolis: 2,25 → 0,75**\n- Balneário Camboriú: 2,37 → 0,79\n- Vitória: 2,28 → 0,76\n\nA menor média é a de **Florianópolis**. Resposta **A**. (Conferido em Python.)",
        {"B": "Águas de São Pedro tem o menor IDHM de 1990 entre as que cresceram muito, mas sua média (0,76) é maior que a de Florianópolis.",
         "C": "Balneário Camboriú tem o IDHM constante (0,79); quem acha que \"não melhorar\" é o critério pode escolhê-la, mas a média é alta.",
         "D": "São Caetano do Sul tem a **maior** média (0,82).",
         "E": "Vitória tem o menor IDHM em 2010 (0,77), mas a pergunta pede a média das três décadas, que dá 0,76."},
        "Some as três colunas de cada cidade e compare as somas.",
        [rec("ass152", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Comparação de médias aritméticas de uma tabela"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela de indicadores")],
        "**Objetivo:** calcular e comparar médias aritméticas.\n\n**O que facilita:** como todas têm três valores, basta comparar as somas.\n\n**O que dificulta:** Florianópolis tem IDHM alto em 2000 e 2010; o valor baixo de 1990 é que puxa a média para baixo. Quem olha só o último ano escolhe E. " + SEM + "comparando as somas e conferindo as médias uma a uma.\n\n" + inep(152),
        "Use o Atlas do Desenvolvimento Humano no Brasil para que cada aluno consulte o IDHM do próprio município e calcule a média das três décadas.",
        "O IDHM combina três dimensões (longevidade, educação e renda) e é calculado a partir dos dados do Censo Demográfico; por isso, só muda de década em década.",
        recp("ass152"),
        ("https://plataformaassaad.com.br/?p=23850",)),
    "153": mc(
        "Num teste de revista, as notas de **sorte** foram 1, 3, 9, 7, 7 e as de **azar** foram 8, 5, 5, 5, 9. O resultado **x** é a média da sorte **menos** a média do azar, e a classificação é:\n- x ≤ −4: muito azarado\n- −4 < x < −1: azarado\n- **−1 ≤ x ≤ 1: na média**\n- 1 < x < 4: sortudo\n- x ≥ 4: muito sortudo\n\nA pergunta: qual é a classificação desse leitor?",
        "- Média da sorte: (1 + 3 + 9 + 7 + 7) ÷ 5 = 27 ÷ 5 = **5,4**\n- Média do azar: (8 + 5 + 5 + 5 + 9) ÷ 5 = 32 ÷ 5 = **6,4**\n- x = 5,4 − 6,4 = **−1**\n\nComo −1 ≤ x ≤ 1 inclui o −1, o leitor **está na média**. Resposta **E**.",
        {"A": "\"Azarado\" exige −4 < x < −1, com o −1 **fora** do intervalo (desigualdade estrita). Quem não presta atenção ao sinal ≤ cai aqui.",
         "B": "\"Sortudo\" seria x entre 1 e 4; vem de fazer a diferença na ordem inversa (azar − sorte = +1) e ainda errar o limite.",
         "C": "\"Muito azarado\" exige x ≤ −4; a diferença é só −1.",
         "D": "\"Muito sortudo\" exige x ≥ 4; o resultado é negativo."},
        "Calcule as duas médias e a diferença. Depois olhe com cuidado se o −1 está incluído em qual faixa.",
        [rec("ass153", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Diferença de médias e classificação por intervalos"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Leitura de intervalos com extremos fechados e abertos")],
        "**Objetivo:** calcular médias e localizar o resultado em intervalos.\n\n**O que facilita:** as médias dão valores exatos.\n\n**O que dificulta:** o resultado cai exatamente no extremo −1; a armadilha é A (\"azarado\"). " + SEM + "pelas médias e pela soma das diferenças tema a tema ((1−8)+(3−5)+(9−5)+(7−5)+(7−9) = −5; −5 ÷ 5 = −1).\n\n" + inep(153),
        "Crie com a turma um \"teste de revista\" com faixas de classificação e discuta a importância de definir se os extremos pertencem ou não a cada faixa.",
        "Testes de personalidade em revistas e redes sociais não têm validação científica; servem como exercício de leitura de regras e intervalos.",
        recp("ass153"),
        ("https://plataformaassaad.com.br/?p=23849",)),
    "154": mc(
        "Uma TV mede **67,5 cm** (largura) × **49,5 cm** (altura) × **18 cm** (profundidade da base). A caixa deve deixar **5 cm de folga** em cada dimensão (para o isopor), e o papelão tem **0,5 cm** de espessura. As caixas disponíveis (medidas **externas**, comprimento × altura × largura) são:\n- 1: 68,0 × 50,0 × 18,5\n- 2: 68,5 × 50,5 × 19,0\n- 3: 72,5 × 54,5 × 23,0\n- 4: 73,0 × 55,0 × 23,5\n- 5: 73,5 × 55,5 × 24,0\n\nA pergunta: qual caixa atende exatamente às medidas?",
        "**1. Medidas internas** (TV + 5 cm de folga): 72,5 × 54,5 × 23,0.\n\n**2. Medidas externas:** cada dimensão tem duas paredes de papelão (uma de cada lado), 2 × 0,5 = **1 cm** a mais: 73,5 × 55,5 × 24,0.\n\nÉ a **caixa 5**. Resposta **E**.",
        {"A": "Caixa 1 = TV + 0,5 cm: só uma espessura de papelão, sem folga.",
         "B": "Caixa 2 = TV + 1 cm: as duas paredes de papelão, mas sem a folga de 5 cm.",
         "C": "Caixa 3 = TV + 5 cm: são as medidas **internas** corretas; esqueceu a espessura do papelão para chegar às medidas externas.",
         "D": "Caixa 4 = TV + 5,5 cm: contou só **uma** parede de papelão por dimensão; cada dimensão tem duas."},
        "Some a folga; depois lembre que o papelão fica dos **dois** lados de cada dimensão.",
        [rec("ass154", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Medidas internas e externas de uma caixa com espessura"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Paralelepípedo reto-retângulo")],
        "**Objetivo:** calcular dimensões externas de uma embalagem considerando folga e espessura.\n\n**O que facilita:** as contas são somas.\n\n**O que dificulta:** lembrar que a espessura conta **duas vezes** por dimensão; cada distrator corresponde a esquecer uma parte (folga, uma ou as duas paredes).\n\n" + inep(154),
        "Peça aos alunos que meçam uma caixa de sapato por dentro e por fora e calculem a espessura do papelão.",
        "Empresas de comércio eletrônico otimizam o tamanho das caixas para reduzir custos de frete e o uso de material de enchimento.",
        recp("ass154"),
        fontes(154)),
    "155": mc(
        "O pH da água é dado por **pH = log₁₀(1/H)**, e a água é **neutra** se **6 ≤ pH < 7,5**. A distribuidora calcula **H = A/B**; numa fonte, **A = 10⁻⁷** e a água é neutra. As alternativas são intervalos para B: (A) (−10¹⁴·⁵, −10¹³]; (B) [10^(−6/7), 10⁻¹); (C) [10⁻¹, 10^(1/2)); (D) [10¹³, 10¹⁴·⁵); (E) [10^(6×10⁷), 10^(7,5×10⁷)).\n\nA pergunta: em que intervalo está B?",
        "**1. Escreva o pH em função de B:** pH = log(1/H) = log(B/A) = log B − log 10⁻⁷ = **log B + 7**.\n\n**2. Use a condição de neutra:** 6 ≤ log B + 7 < 7,5 → **−1 ≤ log B < 0,5**.\n\n**3. Volte para B:** 10⁻¹ ≤ B < 10^(1/2). Resposta **C**.",
        {"A": "B negativo é impossível (H = A/B tem de ser positiva para existir o logaritmo). Os expoentes 13 e 14,5 aparecem se o aluno usar pH = log H (sem o 1/H): −7 − log B entre 6 e 7,5 → log B entre −14,5 e −13; aqui ainda se trocou 10^(−x) por −10^x.",
         "B": "Não reproduzi esse intervalo por um erro comum; ele corresponderia a log B entre −1 e −6/7, como se a faixa de pH tivesse sido dividida por 7 em vez de deslocada em 7.",
         "D": "Erro de sinal no log de A: escreveu log(1/A) = log(1/10⁻⁷) como −7 em vez de +7. Fica pH = log B − 7, e 6 ≤ log B − 7 < 7,5 → 13 ≤ log B < 14,5, exatamente o intervalo [10¹³, 10¹⁴·⁵) (conferido em Python). Teste: com B = 10¹³, H = A/B = 10⁻²⁰ e o pH seria 20, nada neutro.",
         "E": "Multiplica os limites de pH por 10⁷ no expoente, como se A tivesse de ser dividido no pH; com B tão grande, o pH seria enorme, nada perto de neutro."},
        "Troque H por A/B dentro do log e use log(B/A) = log B − log A.",
        [rec("ass155", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Propriedades do logaritmo e inequação logarítmica"),
         cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Definição de pH e faixa de neutralidade")],
        "**Objetivo:** usar propriedades do logaritmo para transformar uma faixa de pH em uma faixa para B.\n\n**O que facilita:** A = 10⁻⁷ simplifica o log (log A = −7).\n\n**O que dificulta:** aplicar log(1/H) = log B − log A corretamente e voltar dos expoentes para o intervalo de B.\n\n" + inep(155),
        "Mostre o rótulo de águas minerais (pH entre 6 e 9) e peça que os alunos calculem a concentração de H⁺ correspondente a cada valor.",
        "A norma brasileira de potabilidade da água, do Ministério da Saúde, recomenda que a água distribuída para consumo tenha pH entre 6,0 e 9,0.",
        recp("ass155"),
        fontes(155)),
    "156": mc(
        "Um rádio pede um código de 4 dígitos. Cada digitação leva **30 s**. Depois do 1º erro, espera-se **60 s**; a cada novo erro, o tempo de espera **dobra**. A pessoa acertou na **4ª tentativa** e sempre recomeçou assim que a espera acabou.\n\nA pergunta: qual foi o tempo total?",
        "Linha do tempo:\n\n- tentativa 1 (30 s), erro → espera 60 s\n- tentativa 2 (30 s), erro → espera 120 s\n- tentativa 3 (30 s), erro → espera 240 s\n- tentativa 4 (30 s), acerto\n\nDigitação: 4 × 30 = 120 s. Esperas: 60 + 120 + 240 = 420 s. Total = **540 s**. Resposta **C**. (Conferido em Python.)",
        {"A": "300 = 4 × 30 + 60 + 120: contou só duas esperas (conferido); são três erros, portanto três esperas.",
         "B": "420 s são só as esperas; faltaram os 120 s de digitação (conferido).",
         "D": "660 = 420 + 4 × 60: como se cada digitação levasse 60 s, confundindo com a primeira espera (conferido aritmeticamente); o enunciado diz 30 s.",
         "E": "1 020 = 4 × 30 + 60 + 120 + 240 + 480: contou uma quarta espera depois do acerto (conferido)."},
        "Desenhe a linha do tempo: digita, espera, digita, espera... Quantas esperas há se o acerto vem na 4ª tentativa?",
        [rec("ass156", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão geométrica de razão 2 (tempos de espera)"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Soma de tempos em etapas")],
        "**Objetivo:** modelar uma situação com PG e somar os termos certos.\n\n**O que facilita:** são poucos termos.\n\n**O que dificulta:** contar o número certo de esperas (3, não 4) e incluir as digitações. " + SEM + "pela linha do tempo e pela fórmula da soma da PG (60·(2³ − 1) = 420) mais 4 × 30.\n\n" + inep(156),
        "Discuta como o bloqueio progressivo de senhas (celular, banco) dificulta ataques de \"força bruta\", calculando o tempo para testar 10 000 códigos.",
        "Celulares e aplicativos bancários usam esperas crescentes após senhas erradas para impedir que alguém teste todas as combinações.",
        recp("ass156"),
        ("https://plataformaassaad.com.br/?p=23846",)),
    "157": mc(
        "Uma caixa de madeira tem a forma de paralelepípedo com medidas **externas** 20 cm × 20 cm × 8 cm, e a madeira tem **0,5 cm** de espessura em **todas** as faces.\n\nA pergunta: qual é o volume de madeira usado na caixa?",
        "Volume de madeira = volume externo − volume interno (o \"oco\").\n\n- Externo: 20 × 20 × 8 = **3 200 cm³**.\n- Interno: cada dimensão perde 2 × 0,5 = 1 cm → 19 × 19 × 7 = **2 527 cm³**.\n\nMadeira: 3 200 − 2 527 = **673 cm³**. Resposta **C**. (Conferido em Python; também pela soma das placas: 2 × (20 × 20 × 0,5) + 2 × (20 × 7 × 0,5) + 2 × (19 × 7 × 0,5) = 400 + 140 + 133 = 673.)",
        {"A": "654 não foi reproduzido por nenhum erro comum testado (descontar só uma espessura, esquecer a tampa ou o fundo, usar a área externa vezes a espessura). Fica cerca de 3% abaixo do correto.",
         "B": "666 = 2 × (20 × 20 × 0,5) + 4 × (19 × 7 × 0,5) = 400 + 266: somando placas, encurtou as **quatro** paredes laterais para 19 cm; assim faltam as quatro quinas verticais (4 × 0,5 × 0,5 × 7 = 7 cm³) (conferido em Python).",
         "D": "681 = 2 × (19 × 19 × 0,5) + 4 × (20 × 8 × 0,5) = 361 + 320: somando placas, usou as quatro paredes inteiras (20 × 8); elas se sobrepõem nas quinas, que são contadas duas vezes (4 × 0,5 × 0,5 × 8 = 8 cm³ a mais) (conferido em Python).",
         "E": "693 não foi reproduzido exatamente por um erro comum testado. Erros como usar 19 × 19 × 7,5 (descontar a espessura só uma vez na altura, que dá 492,5) ou área externa × 0,5 (que dá 720) não aparecem nas alternativas."},
        "Calcule o volume de fora e o volume do espaço de dentro. A espessura tira 1 cm de cada dimensão (0,5 de cada lado).",
        [rec("ass157", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume de material de uma caixa (externo − interno)")],
        "**Objetivo:** calcular o volume de um sólido oco.\n\n**O que facilita:** a ideia de \"de fora menos de dentro\".\n\n**O que dificulta:** descontar a espessura dos **dois lados** de cada dimensão, incluindo altura (tampa e fundo). Os distratores ficam todos perto de 673; B (666) e D (681) vêm de erros na soma das placas (quinas descontadas ou contadas duas vezes), conferidos em Python; A (654) e E (693) não tiveram origem reproduzida." + SEM + "pela diferença de volumes e pela soma das seis placas, ambos dando 673.\n\n" + inep(157),
        "Leve uma caixa de madeira ou de papelão grosso, meça por fora e por dentro e calcule o volume de material.",
        "Na indústria moveleira, o cálculo do volume de madeira das peças é usado para estimar custo e peso do produto.",
        recp("ass157"),
        ("https://plataformaassaad.com.br/?p=23845",)),
    "158": mc(
        "Um projétil sai do canhão no ponto **(150; 0)** e cai no ponto **(0; 0)**, numa trajetória parabólica com **altura máxima de 25 m**.\n\nA pergunta: qual é a equação da parábola?",
        "As raízes são x = 0 e x = 150, então y = a·x·(x − 150). O vértice fica no meio, em x = 75, com y = 25:\n\n25 = a · 75 · (75 − 150) = −5 625·a → **a = −1/225**.\n\ny = −(1/225)·x·(x − 150) = (150x − x²)/225 → **225y = 150x − x²**. Resposta **E**.",
        {"A": "y = 150x − x² tem as raízes certas, mas em x = 75 dá y = 5 625 m: esqueceu o coeficiente a (conferido).",
         "B": "y = 3 750x − 25x² = 25x(150 − x): usou a = −25 (a altura) como coeficiente; no vértice daria 140 625 m (conferido).",
         "C": "75y = 300x − 2x² tem as raízes certas, mas no vértice dá y = 150 m, não 25 (conferido).",
         "D": "125y = 450x − 3x² também tem as raízes certas, mas no vértice dá y = 135 m (conferido)."},
        "Use a forma fatorada y = a·x·(x − 150) e descubra a pelo vértice (75; 25).",
        [rec("ass158", "correta", "Plataforma Assaad"), rec("ag158", "analise", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função quadrática pelas raízes e pelo vértice"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Parábola como trajetória")],
        "**Objetivo:** obter a lei de uma função quadrática a partir das raízes e da altura máxima.\n\n**O que facilita:** todas as alternativas têm raízes 0 e 150; basta testar o vértice (x = 75 deve dar y = 25).\n\n**O que dificulta:** quem não testa o vértice não diferencia as alternativas. " + SEM + "pela forma fatorada e substituindo x = 75 em cada alternativa (só E dá 25).\n\n" + inep(158),
        "Peça que os alunos testem x = 75 em cada alternativa com calculadora: é um bom exemplo de \"verificar em vez de deduzir\".",
        "Na física, a trajetória parabólica de projéteis só vale sem resistência do ar; em balística real o alcance é menor e a curva é assimétrica.",
        recp("ass158", "ag158"),
        ("https://plataformaassaad.com.br/?p=23844", "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/cinematica-3/05-enem-2018-ppl-um-projetil-e-lancado-por-um-canhao-e-atinge-o-solo-a-uma-distancia-de-150-metros-do-ponto-de.php")),
    "159": mc(
        "Uma cama elástica tem contorno de **hexágono regular**. A área do **círculo inscrito** é **3π m²**. A figura mostra o raio r do círculo indo do centro O até o meio do lado AB, de medida L.\n\nA pergunta: qual é a área do hexágono?",
        "**1. Raio do círculo inscrito:** π·r² = 3π → r² = 3 → **r = √3**. Esse raio é o **apótema** do hexágono.\n\n**2. Lado:** o hexágono é formado por 6 triângulos equiláteros de lado L, cuja altura é o apótema: L·√3/2 = √3 → **L = 2**.\n\n**3. Área:** 6 × (L²·√3/4) = 6 × (4√3/4) = **6√3 m²**. Resposta **B**. (Conferido: perímetro × apótema ÷ 2 = 12 × √3 ÷ 2 = 6√3.)",
        {"A": "9 = 6 × (√3 × √3 ÷ 2): tomou o lado igual ao raio do círculo (L = r = √3), confundindo apótema com lado (conferido).",
         "C": "9√2 não foi reproduzido por erro comum testado; √2 não aparece em nenhuma relação do hexágono regular, o que torna o valor incompatível com a figura.",
         "D": "12 é o **perímetro** do hexágono (6 × 2), não a área (conferido).",
         "E": "12√3 = perímetro × apótema = 12 × √3: esqueceu de dividir por 2 (conferido)."},
        "O raio do círculo inscrito é a altura de cada um dos 6 triângulos equiláteros. Ache o lado e some as 6 áreas.",
        [rec("ass159", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área do hexágono regular a partir do círculo inscrito"),
         cl(MAT, "Conhecimentos geométricos", "circunferências", "Apótema e raio do círculo inscrito")],
        "**Objetivo:** relacionar círculo inscrito, apótema, lado e área do hexágono regular.\n\n**O que facilita:** a figura destaca o raio perpendicular ao lado.\n\n**O que dificulta:** perceber que r é o apótema (não o lado nem o raio circunscrito). A, D e E foram reproduzidos; C não. " + SEM + "pelos 6 triângulos equiláteros e pela fórmula perímetro × apótema ÷ 2.\n\n" + inep(159),
        "Monte um hexágono com 6 triângulos equiláteros de cartolina e desenhe o círculo inscrito, mostrando que o raio é a altura de cada triângulo.",
        "O hexágono aparece em colmeias, parafusos e pisos porque preenche o plano sem sobras e aproveita bem o material.",
        recp("ass159"),
        ("https://plataformaassaad.com.br/?p=23843",)),
    "160": mc(
        "A soma dos quadrados de três números de página (a página da senha **n**, a anterior e a posterior) é igual a **k**.\n\nA pergunta: que expressão relaciona n e k?",
        "As páginas são **n − 1**, **n** e **n + 1**:\n\n(n − 1)² + n² + (n + 1)² = (n² − 2n + 1) + n² + (n² + 2n + 1) = **3n² + 2**.\n\nComo isso vale k: 3n² + 2 = k → **3n² = k − 2**. Resposta **D**.",
        {"A": "3n² − 4n = k − 2 aparece se o aluno desenvolver os **dois** quadrados com −2n, como se (n + 1)² fosse n² − 2n + 1 (conferido algebricamente).",
         "B": "3n² + 4n = k − 2 aparece se desenvolver os dois quadrados com +2n, como se (n − 1)² fosse n² + 2n + 1 (conferido).",
         "C": "3n² = k + 2 troca o sinal ao passar o 2 para o outro lado.",
         "E": "3n² = k esquece os termos 1 dos dois quadrados, como se (n ± 1)² fosse n² ± 2n (ou n² ± 1 cancelando)."},
        "Escreva as três páginas como n − 1, n, n + 1 e desenvolva os quadrados com cuidado: os termos com n se cancelam?",
        [rec("ass160", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação a partir de números consecutivos"),
         cl(MAT, "Conhecimentos numéricos", "fatoração", "Produtos notáveis (n ± 1)²")],
        "**Objetivo:** traduzir um enunciado para uma equação e usar produtos notáveis.\n\n**O que facilita:** os termos −2n e +2n se cancelam, deixando a expressão simples.\n\n**O que dificulta:** desenvolver (n − 1)² e (n + 1)² corretamente; erros de sinal geram A e B. " + SEM + "desenvolvendo os quadrados e testando n = 10 (81 + 100 + 121 = 302 e 3 × 100 = 300 = 302 − 2).\n\n" + inep(160),
        "Peça que os alunos testem a fórmula com páginas reais de um livro (por exemplo, n = 25) antes de deduzi-la algebricamente.",
        "Problemas de \"números consecutivos\" são clássicos em olimpíadas de matemática como a OBMEP, que publica provas e soluções gratuitamente.",
        recp("ass160"),
        ("https://plataformaassaad.com.br/?p=23842",)),
}

salvar(PROVA, F)

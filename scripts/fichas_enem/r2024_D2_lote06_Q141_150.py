#!/usr/bin/env python3
"""ENEM 2024, reaplicação (PPL), 2º dia (caderno 7, azul): fichas das questões 141 a 150."""
import base
from base import cl, mc, novo, rec, recp, salvar

base.DATA = "2026-12-07"
PROVA = "2024_reaplicacao_D2_CD7"
MAT = "Matemática"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024-ppl-dia-2/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-2-questao-{n}"
WP = "https://pt.wikipedia.org/wiki/"

for n in (141, 142, 143, 144, 146, 147, 149):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("ass145", "Resolução comentada da questão 145 (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=17694", "comentario")
for n in (141, 148, 150):
    novo(f"mem{n}", f"Questão {n} resolvida passo a passo (Memorize Vestibular)", MEM.format(n=n), "comentario")
novo("agatha_termo", "Questões de termometria resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/termologia/termometria.php", "comentario")
novo("porcentagem", "Porcentagem", WP + "Porcento", "wikipedia")
novo("projecao_paralela", "Projeção paralela (projeção ortogonal)", WP + "Proje%C3%A7%C3%A3o_paralela", "wikipedia")
novo("mhs", "Movimento harmônico simples (pêndulo em arco de círculo)", WP + "Movimento_harm%C3%B4nico_simples", "wikipedia")
novo("pixel", "Pixel", WP + "P%C3%ADxeis", "wikipedia")
novo("ppi", "Pixel por polegada", WP + "Pixel_por_polegada", "wikipedia")
novo("escalas", "Escalas termométricas", WP + "Escalas_termom%C3%A9tricas", "wikipedia")
novo("celsius", "Grau Celsius", WP + "Grau_Celsius", "wikipedia")
novo("media", "Média aritmética", WP + "M%C3%A9dia_aritm%C3%A9tica", "wikipedia")

F = {
    "141": mc(
        "Uma pessoa comprou **20 caixas** de refrigerante a **R$ 18,00** cada, com **12 latas** por caixa. Vendendo todas as latas, teve **R$ 600,00 de lucro**. No mês seguinte, compra a mesma quantidade pelo mesmo preço e quer **aumentar o lucro em R$ 360,00**.\n\nA pergunta: qual deve ser o novo preço de cada lata?",
        "**1. Custo:** 20 × 18 = **R$ 360,00**. Latas: 20 × 12 = **240**.\n\n**2. Novo lucro desejado:** 600 + 360 = **R$ 960,00**.\n\n**3. Receita necessária:** lucro + custo = 960 + 360 = **R$ 1.320,00**.\n\n**4. Preço por lata:** 1.320 ÷ 240 = **R$ 5,50**. Resposta **E**.\n\n(No 1º mês, o preço era (600 + 360) ÷ 240 = R$ 4,00.)",
        {"A": "R$ 1,50 é o **custo** de cada lata (360 ÷ 240), não o preço de venda.",
         "B": "R$ 2,40 é menor que o preço antigo (R$ 4,00): com ele o lucro **cairia**, em vez de aumentar. Não encontramos uma conta natural do problema que dê esse valor.",
         "C": "R$ 3,00 sai de dividir 720 por 240, somando custo e aumento de lucro (360 + 360) e esquecendo o lucro original de R$ 600.",
         "D": "R$ 4,00 é o preço de venda do **primeiro** mês."},
        "Lucro = receita − custo. Quer um lucro maior? Some o lucro desejado ao custo para achar a receita, e só então divida pela quantidade.",
        [rec("ass141", "correta", "Plataforma Assaad"), rec("mem141", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Custo, receita e lucro em revenda"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Preço unitário a partir da receita total")],
        "**Objetivo:** usar a relação lucro = receita − custo num problema de várias etapas.\n\n**O que facilita:** os números são inteiros.\n\n**O que dificulta:** organizar as etapas; quem para no meio marca o custo unitário (A) ou o preço antigo (D).\n\n**Dados do INEP:** habilidade H18; dificuldade mediana.",
        "Simule uma \"cantina da turma\": os alunos escolhem um produto, pesquisam o preço de atacado e calculam o preço de venda para atingir uma meta de lucro.",
        "Pequenos negócios familiares são uma fonte de renda importante no Brasil. Calcular corretamente custos e margem é uma das principais dificuldades de quem empreende sem formação.",
        recp("ass141"),
        (ASS.format(n=141), MEM.format(n=141))),
    "142": mc(
        "Um balanço tem o assento preso por cordas a uma haste horizontal (paralela ao eixo y). O ponto M está no centro do assento. O balanço oscila com as cordas sempre esticadas e **perpendiculares à haste**. O estudante I olha de **frente** (vista no plano yOz) e a estudante II olha de **lado** (vista no plano xOz).\n\nA pergunta: que trajetórias de M cada um vê?",
        "Como as cordas têm comprimento fixo e giram em torno da haste, o ponto M descreve um **arco de circunferência** num plano perpendicular à haste (o plano xOz): M vai e volta no sentido x e sobe e desce em z.\n- **Vista lateral (xOz, estudante II):** esse plano mostra o arco inteiro → **arco de circunferência**.\n- **Vista frontal (yOz, estudante I):** quem olha de frente não percebe o deslocamento em x; vê só M **subindo e descendo** no mesmo y → **segmento de reta vertical**.\n\nResposta **E**.",
        {"A": "Acerta a vista frontal, mas na lateral o ponto não se move só na horizontal: ele também sobe nas extremidades do balanço.",
         "B": "Acerta a vista frontal, mas a curva lateral é um **arco de circunferência** (o raio é o comprimento da corda, constante), não uma parábola.",
         "C": "Troca as vistas e ainda usa parábola. Parábola seria a trajetória de um objeto lançado livremente, não preso a uma corda.",
         "D": "Troca as vistas: o arco aparece no plano xOz (vista lateral), e o segmento vertical no plano yOz (vista frontal)."},
        "Ponto preso a uma corda de comprimento fixo descreve **arco de circunferência**. Numa projeção \"de perfil\", o arco vira um segmento.",
        [rec("mhs", "correta"), rec("projecao_paralela", "dica"), rec("ass142", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Projeções ortogonais de uma trajetória em arco"),
         cl(MAT, "Conhecimentos geométricos", "circunferências", "Trajetória circular de ponto preso a corda")],
        "**Objetivo:** visualizar uma trajetória no espaço e suas projeções em dois planos.\n\n**O que facilita:** o balanço é um objeto conhecido.\n\n**O que dificulta:** imaginar as projeções e decidir qual plano mostra o arco; além disso, \"parábola\" atrai quem associa curva de movimento a lançamento. Questão com nota de dificuldade alta neste lote.\n\n**Dados do INEP:** habilidade H6; dificuldade classificada como difícil.",
        "Pendure uma borracha num barbante e faça-a balançar. Um aluno observa de frente (na direção do movimento) e outro de lado. Depois, use uma lanterna para projetar a sombra na parede nas duas posições.",
        "Projeções ortogonais (vista frontal, lateral, superior) são a base do desenho técnico usado em engenharia, arquitetura e design de produtos.",
        recp("mhs", "projecao_paralela"),
        (ASS.format(n=142),)),
    "143": mc(
        "Uma confecção vai investir **R$ 2.520.000,00** em treinamento de funcionários. Opções:\n- **treinar por conta própria**: custa R$ 9.000 por funcionário, mas as roupas feitas no treino são vendidas por R$ 1.500, valor abatido do custo;\n- **contratar uma empresa**: R$ 4.000 por funcionário, sem venda das peças.\n\nA pergunta: quantos funcionários **a mais** podem ser treinados com a empresa?",
        "**1. Custo líquido por funcionário (por conta própria):** 9.000 − 1.500 = **R$ 7.500**.\n- Funcionários: 2.520.000 ÷ 7.500 = **336**.\n\n**2. Com a empresa:** 2.520.000 ÷ 4.000 = **630**.\n\n**3. Diferença:** 630 − 336 = **294**. Resposta **A**.",
        {"B": "336 é o número de funcionários treinados **por conta própria**, não a diferença pedida.",
         "C": "390 sai de **somar** os R$ 1.500 ao custo (9.000 + 1.500 = 10.500 → 240 funcionários) e fazer 630 − 240. O valor das peças é abatido, não acrescentado.",
         "D": "504 sai de dividir o investimento pela **diferença** de custo entre as opções (9.000 − 4.000 = 5.000). Essa conta não tem significado no problema.",
         "E": "630 é o total treinado pela **empresa**, não quantos a mais."},
        "Quando há receita que \"abate\" o custo, calcule o **custo líquido** (custo − receita) antes de dividir o orçamento.",
        [rec("ass143", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de custos líquidos por unidade")],
        "**Objetivo:** comparar duas opções de custo com abatimento e calcular a diferença de quantidades.\n\n**O que facilita:** as divisões dão resultados exatos.\n\n**O que dificulta:** o abatimento de R$ 1.500 e o pedido de \"a mais\"; cada passo esquecido leva a uma alternativa (B e E são resultados intermediários; C e D vêm de contas erradas, conferidas).\n\n**Dados do INEP:** habilidade H18; dificuldade classificada como difícil.",
        "Peça que os alunos montem uma planilha com as duas opções e variem o valor das peças vendidas. A partir de que valor treinar por conta própria passaria a compensar?",
        "Empresas avaliam com frequência se é melhor fazer um serviço internamente ou contratar fora (terceirizar). A decisão depende de custos diretos e de receitas indiretas, como na questão.",
        recp("ass143"),
        (ASS.format(n=143),)),
    "144": mc(
        "Uma pessoa pesquisou o que define a qualidade de uma imagem impressa e descobriu que a resolução pode ser medida pela **quantidade de pixels** que há **em cada quadradinho de 1 cm de lado**.\n\nA pergunta: qual é a unidade desse parâmetro?",
        "O parâmetro é \"quantos pixels **por** quadradinho de 1 cm × 1 cm\". Um quadrado de 1 cm de lado tem área de **1 cm²**. Então a medida é **pixels por centímetro quadrado**: **pixel/cm²**. Resposta **E**.\n\n(É uma densidade por área. Na prática, também se usa a densidade linear em ppi, pixels por polegada.)",
        {"A": "\"Por\" indica **divisão**, não multiplicação. cm² · pixel não representa quantidade por área.",
         "B": "Além de multiplicar, usa cm (comprimento), e o texto fala de um quadradinho (área).",
         "C": "cm/(pixel)² inverte a razão e troca área por comprimento: daria \"centímetros por pixel ao quadrado\".",
         "D": "pixel/cm seria pixels **por centímetro de comprimento** (densidade linear). O texto fala em pixels num **quadradinho**, ou seja, por área."},
        "\"Quantidade **por** unidade\" = divisão. Viu \"quadradinho de 1 cm de lado\"? A unidade é de **área** (cm²).",
        [rec("pixel", "correta"), rec("ppi", "D"), rec("ass144", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Unidade de densidade de pixels por área")],
        "**Objetivo:** construir a unidade de uma grandeza a partir da sua definição.\n\n**O que facilita:** a definição está no texto.\n\n**O que dificulta:** a palavra \"lado\" leva alguns alunos a pensar em cm (D), em vez de área.\n\n**Dados do INEP:** habilidade H10; dificuldade mediana.",
        "Use papel quadriculado: cada aluno conta quantos quadradinhos há em 1 cm² e em 1 cm de linha. Relacione com densidade populacional (habitantes/km²) e outras grandezas \"por área\".",
        "Celulares e monitores anunciam densidade de pixels em ppi (pixels por polegada). Telas com mais de cerca de 300 ppi já não deixam ver os pixels a uma distância normal.",
        recp("pixel", "ppi"),
        (ASS.format(n=144),)),
    "145": mc(
        "Um quadro mostra os preços (R$/litro) do etanol e da gasolina em cinco locais:\n- DF: etanol 2,28; gasolina 3,18\n- Goiás: 1,95; 2,93\n- Mato Grosso: 2,17; 3,17\n- Rio de Janeiro: 2,35; 3,14\n- São Paulo: 1,90; 2,70\n\nA pergunta: onde é **maior a razão** gasolina/etanol?",
        "Divida o preço da gasolina pelo do etanol:\n- DF: 3,18/2,28 ≈ 1,39\n- **GO: 2,93/1,95 ≈ 1,50**\n- MT: 3,17/2,17 ≈ 1,46\n- RJ: 3,14/2,35 ≈ 1,34\n- SP: 2,70/1,90 ≈ 1,42\n\nA maior razão é a de **Goiás**. Resposta **B**.",
        {"A": "O DF tem a gasolina **mais cara** (3,18), mas o etanol também é caro: razão ≈ 1,39.",
         "C": "Mato Grosso tem a maior **diferença** de preço (3,17 − 2,17 = R$ 1,00), mas a pergunta pede a **razão**: ≈ 1,46, menor que a de Goiás.",
         "D": "O Rio de Janeiro tem o etanol mais caro, o que dá a **menor** razão (≈ 1,34).",
         "E": "São Paulo tem os menores preços dos dois combustíveis, mas a razão é ≈ 1,42."},
        "\"Razão entre A e B\" = A ÷ B. Não confunda com **diferença** (A − B) nem com o maior valor isolado.",
        [rec("ass145", "correta", "Plataforma Assaad"), rec("porcentagem", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Comparação de razões entre preços de combustíveis")],
        "**Objetivo:** calcular e comparar razões com números decimais.\n\n**O que facilita:** são cinco divisões diretas.\n\n**O que dificulta:** as divisões com decimais são trabalhosas sem calculadora; a diferença em MT (exatamente R$ 1,00) é a armadilha mais forte.\n\n**Dados do INEP:** habilidade H4; dificuldade classificada como difícil.",
        "Explique a \"regra dos 70%\": o etanol compensa quando custa até cerca de 70% do preço da gasolina. Peça que os alunos calculem etanol/gasolina para cada local e decidam onde vale abastecer com etanol.",
        "A relação de preço entre etanol e gasolina muda o comportamento dos donos de carros flex. Órgãos como a ANP publicam semanalmente os preços médios por estado.",
        recp("ass145"),
        ("https://plataformaassaad.com.br/?p=17694",)),
    "146": mc(
        "Três amigos gastaram **R$ 16,50 em sucos** e cada um pediu **um prato** (todos com o mesmo preço). A conta total foi **R$ 82,50**, já com **10% de taxa de serviço** sobre todos os gastos.\n\nA pergunta: qual é o preço de cada prato?",
        "**1. Tirar a taxa:** a conta com 10% é 1,10 × (gastos). Gastos = 82,50 ÷ 1,10 = **R$ 75,00**.\n\n**2. Tirar os sucos:** 75,00 − 16,50 = **R$ 58,50** em pratos.\n\n**3. Preço de cada prato:** 58,50 ÷ 3 = **R$ 19,50**. Resposta **B**.",
        {"A": "19,25 sai de tirar a taxa **multiplicando por 0,9** (82,50 × 0,9 = 74,25). Mas 10% foi somado sobre o valor original; para desfazer, divide-se por 1,1.",
         "C": "19,80 sai de tirar os sucos antes (82,50 − 16,50 = 66; 66 ÷ 3 = 22) e depois multiplicar por 0,9. A taxa incide sobre sucos **e** pratos, e o jeito certo de desfazê-la é dividir por 1,1.",
         "D": "20,00 sai de 66 ÷ 1,1 ÷ 3: trata a taxa como se incidisse só sobre os pratos (ou como se o valor dos sucos já viesse com taxa). A taxa foi sobre **todos** os gastos.",
         "E": "24,20 sai de 22 × 1,1: **acrescentou** a taxa de novo, em vez de retirá-la."},
        "Para \"tirar\" um acréscimo de 10%, **divida por 1,10**. Multiplicar por 0,90 não desfaz o acréscimo.",
        [rec("porcentagem", "correta"), rec("ass146", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Retirar acréscimo percentual (divisão por 1,1)")],
        "**Objetivo:** desfazer um acréscimo percentual e resolver uma equação simples.\n\n**O que facilita:** os números dão resultados exatos.\n\n**O que dificulta:** o erro clássico de \"tirar 10%\" multiplicando por 0,9 (A, C), além da ordem das operações. Cada alternativa errada corresponde a um desses erros (conferido nas contas).\n\n**Dados do INEP:** habilidade H3; dificuldade classificada como difícil.",
        "Mostre que aumentar 10% e depois diminuir 10% não volta ao valor inicial (100 → 110 → 99). Use contas de restaurante reais para praticar.",
        "A taxa de serviço (os \"10% do garçom\") é opcional no Brasil. O consumidor pode pedir para retirá-la, mas o valor costuma ser repassado aos funcionários.",
        recp("porcentagem"),
        (ASS.format(n=146),)),
    "147": mc(
        "Todos os pedreiros têm o mesmo rendimento por hora. A equipe I (**3 pedreiros**, **6 h/dia**, **2 dias**) construiu **36 m²** de muro. A equipe II tem **5 pedreiros**, trabalhando **8 h/dia** durante **6 dias**.\n\nA pergunta: quantos m² a equipe II construiu **a mais** que a equipe I?",
        "**1. Rendimento:** a equipe I trabalhou 3 × 6 × 2 = **36 pedreiro-horas** e fez 36 m² → **1 m² por pedreiro-hora**.\n\n**2. Equipe II:** 5 × 8 × 6 = **240 pedreiro-horas** → **240 m²**.\n\n**3. A mais:** 240 − 36 = **204 m²**. Resposta **C**.",
        {"A": "144 sai de esquecer as **horas por dia** (usar só pedreiros e dias: 36 × 5/3 × 6/2 = 180) e depois subtrair os 36.",
         "B": "180 é o mesmo cálculo sem as horas por dia, sem subtrair: nem considera as 8 h da equipe II, nem responde \"a mais\".",
         "D": "240 m² é o **total** da equipe II. A pergunta pede a diferença.",
         "E": "276 sai de **somar** os 36 m² ao total da equipe II (240 + 36), em vez de subtrair."},
        "Em problemas de \"trabalho\", calcule a **produção por unidade** (por pedreiro por hora) e multiplique por todas as grandezas da outra situação.",
        [rec("ass147", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Regra de três composta: pedreiros, horas e dias")],
        "**Objetivo:** resolver uma proporção com várias grandezas diretamente proporcionais.\n\n**O que facilita:** a equipe I dá exatamente 1 m² por pedreiro-hora.\n\n**O que dificulta:** usar as três grandezas e lembrar de subtrair no final. Cada erro corresponde a uma alternativa (conferido nas contas).\n\n**Dados do INEP:** habilidade H16; dificuldade mediana.",
        "Proponha que os alunos resolvam pelo método da regra de três composta e pelo método da \"unidade\" (pedreiro-hora) e comparem. A segunda forma costuma evitar erros de inversão.",
        "Orçamentos de obras usam índices de produtividade (por exemplo, m² de alvenaria por hora de pedreiro) muito parecidos com o raciocínio da questão.",
        recp("ass147"),
        (ASS.format(n=147),)),
    "148": mc(
        "Na 1ª edição de uma feira, **10 voluntários** montaram **5 estandes** em **1 semana**. Na 2ª edição, haverá **2 semanas**, com voluntários de mesma produtividade. Duas situações:\n- **I:** o número de voluntários fica o mesmo;\n- **II:** o número de estandes fica o mesmo.\n\nA pergunta: comparado à 1ª edição, o número de estandes na situação I e o número de voluntários na situação II serão, respectivamente…",
        "Estandes = (produtividade) × voluntários × tempo.\n- **Situação I:** mesmos voluntários, **dobro do tempo** → dá para montar **mais** estandes (o dobro: 10). → **maior**.\n- **Situação II:** mesmos estandes, **dobro do tempo** → bastam **menos** voluntários (a metade: 5). → **menor**.\n\nResposta **B** (maior e menor).",
        {"A": "Na situação II, com mais tempo para o mesmo trabalho, não são necessários mais voluntários; são necessários menos.",
         "C": "Ignora o aumento do tempo, que muda as outras grandezas.",
         "D": "Na situação I, mais tempo com os mesmos voluntários permite montar **mais** estandes.",
         "E": "Na situação I o número de estandes aumenta; não diminui."},
        "Pergunte-se em cada caso: as grandezas são **diretamente** (aumenta → aumenta) ou **inversamente** (aumenta → diminui) proporcionais?",
        [rec("mem148", "correta", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Grandezas diretamente e inversamente proporcionais")],
        "**Objetivo:** identificar relações de proporcionalidade direta e inversa sem fazer contas.\n\n**O que facilita:** o raciocínio é qualitativo.\n\n**O que dificulta:** o texto longo e a ordem \"respectivamente\" pedem atenção.\n\n**Dados do INEP:** habilidade H15; dificuldade mediana.",
        "Monte com a turma uma tabela de três colunas (voluntários, tempo, estandes) e preencha casos variando uma grandeza de cada vez. Os alunos marcam setas ↑↓ para direta ou inversa.",
        "Organizadores de eventos e mutirões planejam a quantidade de voluntários exatamente com esse tipo de raciocínio: mais tempo de preparação permite equipes menores.",
        recp("mem148"),
        (MEM.format(n=148),)),
    "149": mc(
        "Uma escala termométrica X marca **−10 °X** na fusão da água e **140 °X** na ebulição (na Celsius: 0 °C e 100 °C). A relação entre as escalas é uma reta. A figura mostra cinco retas (I a V) num plano com T (°C) no eixo horizontal e T (°X) no vertical.\n\nA pergunta: qual reta representa a relação?",
        "A reta tem de passar pelos pontos **(0 °C; −10 °X)** e **(100 °C; 140 °X)**. A equação é X = 1,5·C − 10 (crescente, pois as duas escalas sobem juntas). Na figura, a única reta que passa pelo ponto −10 do eixo vertical (em C = 0) e por 140 quando C = 100 é a **II**. Resposta **B**.",
        {"A": "A reta I passa por (−10; 0) e por (140; 100): é a relação com os **eixos trocados** (Celsius como função de X).",
         "C": "A reta III é **decrescente**. Quando a temperatura sobe em Celsius, também sobe na escala X.",
         "D": "A reta IV também é decrescente e passa por (100; 0) e (140; −10), invertendo a correspondência.",
         "E": "A reta V passa por (100; 100) e (140; 140), como se X e Celsius tivessem a mesma graduação; não passa por (0; −10)."},
        "Em conversão de escalas, marque **os dois pontos fixos** (fusão e ebulição) no gráfico e veja qual reta passa pelos dois, com os eixos na ordem certa.",
        [rec("escalas", "correta"), rec("celsius", "dica"), rec("ass149", "analise", "Plataforma Assaad"), rec("agatha_termo", "A", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Função afim na conversão entre escalas termométricas"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Reta determinada por dois pontos")],
        "**Objetivo:** reconhecer o gráfico de uma função afim a partir de dois pontos.\n\n**O que facilita:** os pontos estão marcados com linhas tracejadas.\n\n**O que dificulta:** a figura tem cinco retas que se cruzam no mesmo ponto e várias marcações de −10, 100 e 140 nos dois eixos; quem troca os eixos marca I.\n\n**Dados do INEP:** habilidade H20; dificuldade mediana.",
        "Peça que os alunos inventem uma escala própria (com outros valores para fusão e ebulição), escrevam a função de conversão e desenhem o gráfico. Compare com a conversão Celsius–Fahrenheit.",
        "A escala Fahrenheit, usada nos Estados Unidos, também se relaciona com a Celsius por uma reta (F = 1,8C + 32). Aplicativos de previsão do tempo fazem essa conversão automaticamente.",
        recp("escalas", "celsius"),
        (ASS.format(n=149), "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/termologia/termometria.php")),
    "150": mc(
        "Um garrafão de água, de cabeça para baixo num bebedouro, é formado (de cima para baixo) por: um **cilindro estreito**, um **cilindro largo**, uma **zona esférica** que vai se estreitando e um **cilindro estreito** no gargalo, por onde a água sai com **vazão constante**.\n\nA pergunta: qual gráfico mostra a altura h da água em função do tempo?",
        "Com vazão constante, a altura cai **mais depressa onde o recipiente é estreito** e mais devagar onde é largo:\n1. cilindro estreito do topo → reta **íngreme**;\n2. cilindro largo → reta **suave** (h cai devagar);\n3. zona esférica, que se estreita para baixo → curva que vai ficando **cada vez mais íngreme**;\n4. gargalo estreito → reta **muito íngreme** até zerar.\n\nO gráfico com essa sequência (íngreme, suave, curva acelerando, íngreme no final) é o da alternativa **A**.",
        {"B": "Na zona esférica, a curva fica **menos** íngreme no fim, como se o recipiente se alargasse para baixo. Ele se estreita.",
         "C": "Termina com um trecho **suave**, como se o gargalo fosse largo. O gargalo é estreito, então a altura deve cair rápido no fim.",
         "D": "Também termina com trecho suave no gargalo, além de começar com trecho pouco inclinado no cilindro estreito do topo.",
         "E": "Começa com uma descida longa e íngreme, como se a parte de cima fosse a maior em altura e estreita; não mostra o trecho lento do cilindro largo."},
        "Vazão constante: **largo = altura cai devagar** (reta suave); **estreito = altura cai rápido** (reta íngreme). Parede curva = gráfico curvo.",
        [rec("mem150", "correta", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Altura × tempo no esvaziamento de recipiente com seções variáveis"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Cilindros e zona esférica: área da seção e taxa de variação")],
        "**Objetivo:** relacionar a forma de um recipiente com a taxa de variação da altura do líquido.\n\n**O que facilita:** os gráficos têm trechos claramente distintos.\n\n**O que dificulta:** interpretar a curvatura do trecho esférico (acelerando ou desacelerando) e lembrar que a água sai por baixo, começando pelo topo. Nota de dificuldade alta.\n\n**Dados do INEP:** habilidade H15; dificuldade classificada como difícil.",
        "Com garrafas PET de formatos diferentes, um copo medidor e uma régua, os alunos despejam volumes iguais e medem a altura a cada etapa. Depois fazem o gráfico h × volume e comparam com as formas.",
        "Garrafões de 20 litros são usados em bebedouros de escritórios e casas. O mesmo raciocínio (forma do reservatório × variação do nível) aparece no projeto de caixas-d'água e de tanques industriais.",
        recp("mem150"),
        (MEM.format(n=150),)),
}

salvar(PROVA, F)

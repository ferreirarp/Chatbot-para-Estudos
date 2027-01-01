#!/usr/bin/env python3
"""ENEM 2009, aplicação regular, 2º dia (CD7 no banco): fichas das questões 136 a 145 (Matemática).
Letras lidas nas páginas do Descomplica por curl (01/01/2027), todas iguais ao banco. Contas refeitas em Python.
Figuras vistas: Q136, Q137, Q139 (texto T138), Q140, Q142, Q143 e Q144 (a E aparece também em recorte próprio).
Atenção: a página do Descomplica da Q138 marca E, mas a frase final cita a faixa 810-860 (alternativa D)."""
from base import cl, mc, salvar
from r2009reg_D2_comum import MAT, PROVA, SLUG, fontes, prof, recs, recsp, registrar, topico

for _k in range(136, 146):
    registrar(str(_k), SLUG[str(_k)])

# Fontes das atualidades (vistas em resultado de busca, 01/01/2027)
F_NTU = "https://diariodotransporte.com.br/2026/08/11/especial-onibus-urbanos-perdem-passageiros-tarifa-zero-chega-a-146-cidades-e-frota-envelhecida-tem-media-de-638-anos-mostra-anuario-ntu/"
F_CENSO = "https://revistapesquisa.fapesp.br/pessoas-idosas-representam-109-da-populacao-brasileira/"
F_B15 = "https://agenciagov.ebc.com.br/noticias/202508/e30-e-b15-entram-em-vigor-em-todo-o-brasil"
F_INCA = "https://rbc.inca.gov.br/index.php/revista/article/download/4864/3800/42587"
F_PME = "https://www.gazetadopovo.com.br/economia/ibge-comunica-fim-da-pesquisa-mensal-de-emprego-para-fevereiro-de-2016-c3tr7l3vig966nv0xmminey1t"

SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."


def T(prefixo):
    """Tópico de Matemática pelo começo do nome."""
    return topico("MT", prefixo)


NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")

IDOSOS = ("Texto e gráfico da ONU (2009) sobre pessoas com 60 anos ou mais. Em milhões: nos países desenvolvidos, 95 em "
          "1950, 269 em 2010 e 461 em 2050; nos países em desenvolvimento, 110 em 1950, 490 em 2010 e 1 592 em 2050. A "
          "escala da direita mostra o percentual da população total: a curva dos desenvolvidos chega a pouco mais de 30% "
          "em 2050, e a dos países em desenvolvimento, a cerca de 20%.")

F = {
    "136": mc(
        "Segundo o enunciado, os ônibus urbanos das principais regiões metropolitanas levaram 321,9 milhões de passageiros em abril de 2001. Um gráfico mostra o índice de produtividade (passageiros por veículo por dia), que era **400** em abril de 2001 e **441** em outubro de 2008.\n\nA pergunta: supondo a mesma frota nas duas datas, quantos passageiros foram transportados em outubro de 2008?",
        "Com a frota igual, o total de passageiros é **proporcional** ao índice do gráfico: se o índice sobe, o total sobe na mesma proporção.\n\n321,9 milhões × 441 ÷ 400 ≈ 354,9 milhões, ou seja, cerca de **355 milhões**. Resposta **A**.",
        {"B": "400 é o índice de abril de 2001 (passageiros por veículo por dia), não um total de passageiros em milhões.",
         "C": SEM_CONTA + " Pela proporção, o total cresce só cerca de 10% (de 400 para 441), e 426 milhões seria um aumento de mais de 30%.",
         "D": "441 é o índice de outubro de 2008, lido direto do gráfico; ele não é o total de passageiros em milhões.",
         "E": "476,7 milhões (arredondado para 477) é o total de 1995, citado no enunciado, e não o de outubro de 2008."},
        "Se a frota não mudou, o que acontece com o total de passageiros quando o índice do gráfico sobe 10%?",
        recs("136"),
        [cl(MAT, NUM, T("razões e proporções"), "Regra de três com índice lido em gráfico")],
        prof("136",
             "usar a proporcionalidade entre o índice lido no gráfico e o total de passageiros, com a frota constante.",
             "os valores de abril de 2001 (400) e outubro de 2008 (441) aparecem escritos no gráfico.",
             "o enunciado traz números que não entram na conta (476,7 milhões e o ano de 1995), e o índice pode ser confundido com o total.",
             "A H24 pede utilizar informações expressas em gráficos para fazer inferências; aqui o passo decisivo é ler no gráfico os índices 400 e 441 e deduzir, com a frota constante, o total de outubro de 2008."),
        "Peça aos alunos que digam, antes de calcular, quais dados do enunciado não serão usados e por quê.",
        "Segundo o Anuário NTU 2025-2026, a demanda de passageiros de ônibus em 2025 ficou 22,5% abaixo da de 2019, o que mantém atual o tema da queda de usuários do transporte coletivo.",
        recsp("136"),
        fontes("136") + (F_NTU,)),
    "137": mc(
        "O mapa de um bairro mostra quadras quadradas de **200 m** de lado, com flechas indicando a mão das ruas. O ponto X fica num cruzamento, e o ponto Y fica duas quadras à direita e uma acima dele. Um ônibus anda a **40 km/h** e a largura das ruas é desprezada.\n\nA pergunta: quantos minutos o ônibus leva de X até Y?",
        "O ônibus precisa respeitar as mãos. O caminho mais curto permitido é: descer 1 quadra, ir 1 para a direita, subir 2 e ir mais 1 para a direita. São **5 quadras**, ou 5 × 200 m = 1 000 m = 1 km.\n\nTempo = 1 km ÷ 40 km/h = 1/40 h = 60 ÷ 40 min = **1,5 min**. Resposta **D**.",
        {"A": "25 é o resultado de 1 000 ÷ 40, dividindo a distância em metros pela velocidade em km/h sem converter as unidades.",
         "B": SEM_CONTA + " Em 15 minutos, a 40 km/h, o ônibus andaria 10 km.",
         "C": "1 ÷ 40 = 0,025 h. Ler 0,025 h como 2,5 min é erro de conversão: para passar de horas a minutos, multiplica-se por 60.",
         "E": SEM_CONTA + " Em 0,15 minuto (9 segundos), a 40 km/h, o ônibus andaria só 100 m, menos que uma quadra."},
        "Trace o caminho seguindo as flechas e conte as quadras. Depois confira as unidades: metros, quilômetros, horas e minutos.",
        recs("137"),
        [cl(MAT, GEO, T("grandezas, unidades"), "Percurso em mapa, velocidade média e conversão de unidades")],
        prof("137",
             "determinar o percurso permitido num mapa e calcular o tempo de viagem com conversão de unidades.",
             "as quadras são iguais e a velocidade é constante.",
             "é preciso respeitar o sentido das ruas: o caminho reto de 3 quadras é proibido, e a conversão de horas em minutos costuma gerar erro.",
             "A H12 pede resolver situação-problema que envolva medidas de grandezas; aqui o passo decisivo é transformar as 5 quadras em 1 km e o tempo de 1/40 h em 1,5 min."),
        "Reproduza o mapa no quadro e peça que os alunos proponham rotas; discutam por que algumas não valem.",
        "Aplicativos de rotas fazem esse mesmo tipo de conta: escolhem um caminho que respeita o sentido das ruas e estimam o tempo a partir da distância e da velocidade.",
        recsp("137"),
        fontes("137")),
    "138": mc(
        IDOSOS + "\n\nUm modelo exponencial, y = 363·e^(0,03x), estima em milhões a população com 60 anos ou mais nos países em desenvolvimento, com x = 0 no ano 2000. Considere e^(0,3) = 1,35.\n\nA pergunta: em 2030, essa população estará em qual faixa?",
        "O ano 2030 corresponde a x = 30. O expoente é 0,03 × 30 = 0,9 = 3 × 0,3. Então e^(0,9) = (e^(0,3))³ = 1,35³ ≈ 2,46.\n\ny = 363 × 2,46 ≈ **893 milhões**, dentro da faixa de 870 a 910 milhões. Resposta **E**.",
        {"A": "363 × 1,35 ≈ 490 é o valor para x = 10, isto é, o ano 2010, e não 2030.",
         "B": SEM_CONTA + " A faixa de 550 a 620 milhões fica muito abaixo dos 893 milhões do modelo em 2030.",
         "C": SEM_CONTA + " A faixa de 780 a 800 milhões fica abaixo dos 893 milhões do modelo.",
         "D": SEM_CONTA + " A faixa de 810 a 860 milhões fica abaixo dos 893 milhões do modelo."},
        "Que valor de x representa 2030? Como escrever e^(0,9) usando só e^(0,3)?",
        recs("138"),
        [cl(MAT, ALG, T("funções algébricas"), "Função exponencial e propriedade de potências")],
        prof("138",
             "avaliar um modelo exponencial num ano dado, usando a propriedade de potência de potência.",
             "o valor de e^(0,3) é fornecido.",
             "é preciso perceber que e^(0,9) é (e^(0,3))³, e não 3 × e^(0,3).",
             "A H24 pede utilizar informações expressas em gráficos ou tabelas para fazer inferências; aqui o modelo que estende a série do gráfico permite inferir a população de 2030, ano que o gráfico só mostra como estimativa.",
             extra="Atenção: a página do Descomplica desta questão marca E e calcula 893 milhões, mas a frase final cita a faixa de 810 a 860 milhões, que é a da alternativa D. A faixa correta para 893 é a da E (870 a 910)."),
        "Compare o valor do modelo em 2010 (cerca de 490 milhões) e em 2050 com o gráfico e discuta o quanto um modelo se ajusta aos dados.",
        "No Brasil, o Censo 2022 registrou que as pessoas com 65 anos ou mais eram 10,9% da população, um crescimento de 57,4% em relação a 2010.",
        recsp("138"),
        fontes("138") + (F_CENSO,)),
    "139": mc(
        IDOSOS + "\n\nA pergunta: em 2050, qual é, aproximadamente, a probabilidade de uma pessoa escolhida ao acaso nos países **desenvolvidos** ter 60 anos ou mais?",
        "A probabilidade é o percentual de idosos na população. No gráfico, em 2050, a curva dos países desenvolvidos está pouco acima de 30 na escala da direita, cerca de **32%**.\n\n32% = 32/100 = **8/25**. Resposta **C**.",
        {"A": "1/2 seria 50%, valor que a escala do gráfico, que vai até 35%, nem alcança.",
         "B": "7/20 é 35%, o topo da escala; a curva dos países desenvolvidos termina abaixo dele.",
         "D": "1/5 é 20%, o percentual dos países em desenvolvimento em 2050 (curva tracejada), e não o dos desenvolvidos.",
         "E": "3/25 é 12%, próximo do percentual dos países desenvolvidos em 1950, e não em 2050."},
        "Qual das duas curvas é a dos países desenvolvidos? Ela se lê na escala da direita (percentual), não nos números em milhões.",
        recs("139"),
        [cl(MAT, EST, T("noções de probabilidade"), "Probabilidade como percentual lido em gráfico")],
        prof("139",
             "interpretar o percentual lido num gráfico como probabilidade e escrevê-lo como fração.",
             "o enunciado pede um valor aproximado, e só uma alternativa está perto da leitura do gráfico.",
             "há duas curvas e dois tipos de número (milhões e percentual); 461 milhões não dá a probabilidade sem a população total.",
             "A H28 pede resolver situação-problema que envolva conhecimentos de estatística e probabilidade; aqui o passo decisivo é ver que a probabilidade pedida é o percentual de idosos lido na escala da direita."),
        "Peça que os alunos estimem a população total dos países desenvolvidos em 2050 a partir de 461 milhões e 32%.",
        "O envelhecimento também aparece no Brasil: no Censo 2022, as pessoas com 65 anos ou mais eram 10,9% da população.",
        recsp("139"),
        fontes("139") + (F_CENSO,)),
    "140": mc(
        "O governo exige que ao menos **94%** de cada terreno seja preservado. Antônio recebeu um terreno retangular ABCD em que AB é metade de BC. No canto A, ele marcou um quadrado para a casa, de lado AE = AB ÷ 5.\n\nA pergunta: com qual mudança a área do quadrado chega exatamente ao limite permitido?",
        "Chame o lado do quadrado de x. Então AB = 5x e BC = 10x, e a área do terreno é 5x × 10x = 50x². O quadrado (x²) ocupa x² ÷ 50x² = **2%**.\n\nCom 94% preservados, a casa pode ocupar no máximo **6%**, o triplo de 2%. Basta **triplicar a área do quadrado**. Resposta **C**.",
        {"A": "Dobrar o lado multiplica a área por 4: o quadrado passaria a ocupar 8%, acima do limite de 6%.",
         "B": "Triplicar o lado multiplica a área por 9: o quadrado ocuparia 18%, muito acima do limite. Triplicar o lado não é triplicar a área.",
         "D": "Aumentar o lado em 4% faz a área ocupar cerca de 2,16%, bem abaixo dos 6%.",
         "E": "Aumentar a área em 4% leva de 2% para 2,08%, bem abaixo dos 6%. Confunde-se 4 pontos percentuais com 4% da área do quadrado."},
        "Que porcentagem do terreno o quadrado ocupa hoje? Qual é a maior porcentagem permitida?",
        recs("140"),
        [cl(MAT, GEO, T("comprimentos, áreas"), "Áreas de quadrado e retângulo em porcentagem")],
        prof("140",
             "comparar áreas em porcentagem e avaliar o efeito de mudanças no lado ou na área.",
             "as medidas se escrevem todas em função do lado do quadrado.",
             "a área cresce com o quadrado do lado, o que leva a confundir triplicar o lado com triplicar a área.",
             "A H18 pede avaliar propostas de intervenção na realidade envolvendo variação de grandezas; aqui cada alternativa é uma proposta de ampliação, e o passo decisivo é calcular a área que cada uma produz e compará-la com o limite de 6%."),
        "Peça que os alunos desenhem em papel quadriculado o terreno 5 × 10 e o quadrado 1 × 1, e depois um quadrado de lado 3.",
        "Regras que fixam um percentual mínimo de área preservada aparecem em discussões ambientais e urbanas; o cálculo de porcentagem de área permite conferir se um projeto as respeita.",
        recsp("140"),
        fontes("140")),
    "141": mc(
        "A partir de julho de 2009, o dísel vendido nos postos passou a ter **4%** de biodísel na mistura final (antes, 3%). Estima-se que, com 4%, sejam consumidos **925 milhões de litros** de biodísel no segundo semestre.\n\nA pergunta: para o mesmo volume de mistura, quanto biodísel seria consumido com 3%?",
        "Os 925 milhões são 4% do volume da mistura. O volume total é 925 ÷ 0,04 = 23 125 milhões de litros. Com 3%, o biodísel é 0,03 × 23 125 = **693,75 milhões de litros**.\n\nOutro jeito: como o volume é o mesmo, 3% é 3/4 de 4%, e 925 × 3/4 = 693,75. Resposta **D**.",
        {"A": "27,75 é 3% de 925. Mas 925 milhões já é o biodísel, e não o volume total da mistura.",
         "B": "37 é 4% de 925, o mesmo engano de tratar o biodísel como se fosse a mistura.",
         "C": "231,25 é 925 ÷ 4, o volume correspondente a 1% da mistura, e não a 3%.",
         "E": "888 é 925 − 4% de 925: tirar 4% do valor não é o mesmo que passar de 4% para 3% da mistura."},
        "925 milhões de litros correspondem a que percentual da mistura? E o que muda quando o percentual passa a 3%?",
        recs("141"),
        [cl(MAT, NUM, T("porcentagem"), "Porcentagem de uma mistura e proporção")],
        prof("141",
             "calcular o consumo de um componente quando muda seu percentual numa mistura de volume fixo.",
             "a proporção 3/4 resolve sem calcular o volume total.",
             "o aluno pode aplicar a porcentagem ao próprio valor do biodísel (A e B).",
             "A H23 pede avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos; aqui a medida de mudar o percentual é avaliada por uma relação de proporção entre biodísel e mistura."),
        "Peça que os alunos expliquem por que 925 × 3 ÷ 4 dá o mesmo resultado que calcular primeiro o volume total.",
        "A mistura obrigatória de biodiesel no diesel continuou subindo: passou a 15% (B15) em 1º de agosto de 2025.",
        recsp("141"),
        fontes("141") + (F_B15,)),
    "142": mc(
        "Um gráfico do CDC (1992) relaciona o número de cigarros consumidos por dia (de 0 a 25) com o número de casos de câncer de pulmão. Sem cigarros, há poucos casos; de 1 a 14 cigarros, o número fica em torno de 22; de 15 a 24, sobe para cerca de 54; com 25, é um pouco maior.\n\nA pergunta: o que o gráfico permite concluir?",
        "Quem fuma mais tem mais casos, então as grandezas **estão relacionadas**. Mas elas não são proporcionais: de 1 a 14 cigarros o número de casos fica igual, e depois dá um salto. Não há uma razão nem um produto constante. Resposta **E**.",
        {"A": "Em grandezas inversamente proporcionais, uma aumentaria quando a outra diminuísse; no gráfico os casos não diminuem.",
         "B": "O número de casos muda com o consumo (passa de poucos para cerca de 22 e depois cerca de 54), então há relação.",
         "C": "Em grandezas diretamente proporcionais, dobrar o consumo dobraria os casos; o gráfico tem trechos constantes e saltos.",
         "D": "No ponto zero o gráfico mostra alguns casos, então não fumantes também podem ter câncer de pulmão."},
        "Compare os casos para 2 e para 10 cigarros por dia. Eles crescem na mesma proporção que o consumo?",
        recs("142"),
        [cl(MAT, NUM, T("relações de dependência"), "Relação entre grandezas sem proporcionalidade")],
        prof("142",
             "distinguir relação entre grandezas de proporcionalidade, a partir de um gráfico.",
             "os trechos horizontais mostram que não há proporção.",
             "o aluno pode achar que \"se aumenta junto, é diretamente proporcional\" e escolher C.",
             "A H26 pede analisar informações expressas em gráficos como recurso para a construção de argumentos; aqui o passo decisivo é usar o formato em degraus para argumentar que há relação, mas não proporcionalidade."),
        "Peça que os alunos esbocem um gráfico de grandezas diretamente proporcionais e comparem com o desta questão.",
        "O tabagismo segue como principal fator de risco do câncer de pulmão: estudo publicado na Revista Brasileira de Cancerologia aponta que ele responde por cerca de 80% das mortes por esse câncer no Brasil.",
        recsp("142"),
        fontes("142") + (F_INCA,)),
    "143": mc(
        "Um gráfico do IBGE mostra a população economicamente ativa de seis regiões metropolitanas, **em mil pessoas**, de abril de 2008 a maio de 2009. Em maio de 2009 o valor é **23 020**.\n\nA pergunta: se ela crescer 4% de maio para junho de 2009, quantas pessoas economicamente ativas haverá em junho?",
        "Aumentar 4% é multiplicar por 1,04: 23 020 × 1,04 = 23 940,8. Como o gráfico está em **mil pessoas**, isso são 23 940,8 × 1 000 = **23 940 800 pessoas**. Resposta **D**.",
        {"A": "23 940 é o valor de junho ainda em milhares de pessoas: falta multiplicar por 1 000.",
         "B": "32 228 é 23 020 × 1,4, um aumento de 40% (e não de 4%), ainda em milhares.",
         "C": "920 800 é só o aumento (4% de 23 020 000), sem somar a população que já existia.",
         "E": "32 228 000 é 23 020 000 × 1,4: o aumento foi calculado como 40% em vez de 4%."},
        "Em que unidade está o gráfico? E o que significa aumentar 4%?",
        recs("143"),
        [cl(MAT, NUM, T("porcentagem"), "Aumento percentual com dado em milhares")],
        prof("143",
             "ler o valor num gráfico, aplicar um aumento percentual e converter milhares em unidades.",
             "o valor de maio de 2009 aparece escrito no gráfico.",
             "a unidade \"em mil pessoas\" está só no título do gráfico, e A é o valor certo sem a conversão.",
             "A H24 pede utilizar informações expressas em gráficos para fazer inferências; aqui o passo decisivo é ler o valor de maio e a unidade do gráfico para projetar o mês seguinte."),
        "Peça que os alunos sublinhem a unidade de todo gráfico antes de começar a conta.",
        "A pesquisa usada no gráfico, a Pesquisa Mensal de Emprego, foi encerrada em 2016; o IBGE passou a acompanhar o mercado de trabalho pela PNAD Contínua, que abrange todo o país.",
        recsp("143"),
        fontes("143") + (F_PME,)),
    "144": mc(
        "Uma tabela mostra a duração de cada figura musical: semibreve 1, mínima 1/2, semínima 1/4, colcheia 1/8, semicolcheia 1/16, fusa 1/32 e semifusa 1/64. Em um **compasso**, a soma das durações é igual à fórmula do compasso.\n\nA pergunta: um trecho de **oito compassos** com fórmula **3/4** poderia ser preenchido com qual conjunto de notas?",
        "Oito compassos de 3/4 somam 8 × 3/4 = **6**. Testando: 24 colcheias = 24 × 1/8 = 3, e 12 semínimas = 12 × 1/4 = 3. Total 6. Resposta **D**.",
        {"A": "24 fusas somam 24 × 1/32 = 3/4, que preenche só um compasso, e não oito.",
         "B": "3 semínimas somam 3/4, que preenche só um compasso, e não oito.",
         "C": "8 semínimas somam 8 × 1/4 = 2, menos que os 6 necessários.",
         "E": "16 semínimas somam 4 e 8 semicolcheias somam 1/2: total 4,5, menos que 6."},
        "Quanto vale, somados, o trecho inteiro de oito compassos? Depois calcule a soma de cada alternativa.",
        recs("144"),
        [cl(MAT, NUM, T("operações em conjuntos"), "Soma de frações nas durações musicais")],
        prof("144",
             "representar as durações como frações e somá-las para preencher um número de compassos.",
             "basta calcular o total (6) e testar as alternativas.",
             "o aluno pode comparar com um único compasso (3/4) e escolher A ou B.",
             "A H1 pede reconhecer, no contexto social, significados e representações dos números racionais; aqui o passo decisivo é ler cada figura musical como uma fração e somá-las."),
        "Se houver um instrumento ou aplicativo de ritmo, peça que os alunos batam um compasso 3/4 com figuras diferentes.",
        "Programas de edição de partituras usam essa mesma soma de frações para verificar se um compasso está completo.",
        recsp("144"),
        fontes("144")),
    "145": mc(
        "A probabilidade de um celular de certo modelo ter defeito de fabricação é de **0,2%**. Um cliente comprou **4** aparelhos.\n\nA pergunta: qual é a probabilidade de **exatamente dois** deles serem defeituosos?",
        "Cada aparelho defeituoso tem probabilidade 0,2%, e cada aparelho bom, 100% − 0,2% = 99,8%. Dois defeituosos e dois bons: (0,2%)² × (99,8%)². Os dois defeituosos podem ser quaisquer dois entre os 4: são C(4,2) = **6** escolhas.\n\nProbabilidade = **6 × (0,2%)² × (99,8%)²**. Resposta **C**.",
        {"A": "(0,2%)⁴ seria a probabilidade de os quatro serem defeituosos, e o fator 2 não conta as formas de escolher dois entre quatro.",
         "B": "Há 6 formas de escolher os dois defeituosos, e não 4; além disso faltam os dois aparelhos bons, (99,8%)².",
         "D": "4 × 0,2% não considera que são dois defeituosos ao mesmo tempo nem os dois aparelhos bons.",
         "E": "Faltam os expoentes: são dois defeituosos, (0,2%)², e dois bons, (99,8%)²."},
        "Escreva um caso: defeituoso, defeituoso, bom, bom. Qual é a probabilidade dele? Quantos casos parecidos existem?",
        recs("145"),
        [cl(MAT, EST, T("noções de probabilidade"), "Distribuição binomial: exatamente dois em quatro"),
         cl(MAT, NUM, T("princípios de contagem"), "Combinação de 4 tomados 2 a 2")],
        prof("145",
             "montar a expressão da probabilidade de exatamente k sucessos em n tentativas independentes.",
             "as alternativas trazem a expressão pronta, sem precisar calcular o número.",
             "é preciso lembrar dos dois aparelhos sem defeito e contar as 6 posições possíveis.",
             "A H29 pede utilizar conhecimentos de estatística e probabilidade como recurso para a construção de argumentação; aqui o passo decisivo é justificar cada fator da expressão: as escolhas, os defeituosos e os bons."),
        "Liste com os alunos as seis posições dos dois defeituosos (12, 13, 14, 23, 24, 34) para mostrar de onde vem o fator 6.",
        "Fábricas usam cálculos de probabilidade como esse no controle de qualidade, para estimar quantas unidades de um lote podem sair com defeito.",
        recsp("145"),
        fontes("145")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

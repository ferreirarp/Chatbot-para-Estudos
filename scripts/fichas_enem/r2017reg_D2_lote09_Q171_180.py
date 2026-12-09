#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 171 a 180.

Resoluções publicadas de cada questão vistas em buscas (WebSearch, dez. 2026); a resposta foi refeita antes de gravar.
A Q176 já tinha a página do Descomplica (apareceu nos resultados da busca feita para a Q105) e não foi alterada.
"""
from base import cl, mc, rec, recp, salvar
from r2017reg_D2_comum import MAT, PROVA, DESC_IDX, GERAL, SO_TITULO, chaves, desc, fontes, inep, FONTE, FONTE_SO, recs_pub

# Resoluções publicadas vistas nas buscas (WebSearch, dez. 2026; endereços copiados dos resultados)
desc(171, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/pivo-central-e-um-sistema-de-irrigacao-muito-usado-na-agricultura-em-que-uma-area-circular-e-projet/")
desc(172, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/dois-reservatorios-e-b-sao-alimentados-por-bombas-distintas-por-um-periodo-de-20-horas/")
desc(173, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/para-uma-temporada-das-corridas-de-formula-1-capacidade-tanque-de-combustivel-de-cada-carro/")
desc(174, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/o-grafico-apresenta-taxa-de-desemprego-em-para-o-periodo-de-marco-de-2008/")
desc(175, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/numa-avenida-existem-10-semaforos-por-causa-de-uma-pane-no-sistema-os-semaforos-ficaram/")
desc(177, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/uma-empresa-construira-sua-pagina-na-internet-e-espera-atrair-um-publico-de-aproximadamente/")
desc(178, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/como-nao-sao-adeptos-da-pratica-de-esportes-um-grupo-de-amigos-resolveu-fazer-um-torneio-de-futebol/")
desc(179, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/um-morador-de-uma-regiao-metropolitana-tem-50-de-probabilidade-de-atrasar-se-para-o-trabalho-quando/")
desc(180, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/17h15-min-comeca-uma-forte-chuva-que-cai-com-intensidade-constante-uma-piscina-em-forma-de-para/")

desc(176, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/energia-solar-vai-abastecer-parte-da-demanda-de-energia-campus-de-uma-universidade-brasileira/")


def recs(n=None):
    r = [rec(k, "correta", "Descomplica") for k in chaves(n)] if n else []
    r.append(rec("obj17", "analise" if r else "correta", "Curso Objetivo"))
    r.append(rec("desc17", "dica", "Descomplica"))
    return r


F = {
    "171": mc(
        "Um **pivô central** de irrigação tem três torres, T₁, T₂ e T₃, a **50 m**, **100 m** e **150 m** do centro (distâncias de 50 m entre torres consecutivas e da base a T₁). O pivô deve dar **uma volta completa em 25 horas**. Use π ≈ 3.\n\nA pergunta: quais as velocidades das torres, em m/h?",
        "Cada torre percorre uma circunferência de raio r em 25 h: v = 2πr/25.\n- T₁: 2 · 3 · 50 = 300 m → 300/25 = **12 m/h**\n- T₂: 2 · 3 · 100 = 600 m → **24 m/h**\n- T₃: 2 · 3 · 150 = 900 m → **36 m/h**\n\nConferência: as três giram com o mesmo ângulo por hora, então a velocidade é proporcional ao raio (1 : 2 : 3), como em 12, 24, 36. Resposta **A**.",
        {"B": "6, 12 e 18 = π·r/25: usa **meia** circunferência (esquece o fator 2).",
         "C": "2, 4 e 6 = r/25: divide só o raio pelo tempo, sem calcular a circunferência.",
         "D": "300, 1 200 e 2 700 = π·r²/25: usa a **área** do círculo no lugar do comprimento da circunferência.",
         "E": "600, 2 400 e 5 400 = 2·π·r²/25: também mistura área com comprimento."},
        "Cada torre anda uma **circunferência** (2πr) em 25 h. Velocidade = distância ÷ tempo.",
        recs_pub(171),
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Comprimento da circunferência"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Velocidade proporcional ao raio")],
        "**Objetivo:** calcular comprimentos de circunferências e velocidades.\n\n**O que facilita:** π ≈ 3 e raios múltiplos de 50.\n\n**O que dificulta:** perceber que T₂ e T₃ estão a 100 e 150 m do centro (não a 50 m). Todos os distratores foram reproduzidos em Python.\n\n" + FONTE + "\n\n" + inep(171),
        "Gire uma régua presa pelo centro e marque o caminho de pontos a distâncias diferentes: quem anda mais no mesmo tempo?",
        "Os pivôs centrais formam os círculos verdes vistos de avião ou em imagens de satélite em regiões agrícolas do Cerrado.",
        recp(*chaves(171), "obj17"),
        fontes(171, DESC_IDX)),
    "172": mc(
        "Um gráfico mostra o volume de água de dois reservatórios, A e B, ao longo de 20 h. **Atenção às escalas:** o volume de A é lido no eixo da **esquerda** (0 a 180 000 L) e o de B no eixo da **direita** (0 a 90 000 L, metade).\n\nA pergunta: durante quantas horas os dois reservatórios têm a **mesma quantidade** de água?",
        "Como as escalas são diferentes, **curvas sobrepostas não significam volumes iguais**. É preciso ler cada um no seu eixo.\n\n- Das 0 h às 4 h, as curvas coincidem no desenho, mas A vai a 60 000 L e B a 30 000 L: diferentes (exceto no instante 0).\n- Das **8 h às 9 h**, A fica parado em **30 000 L** (eixo esquerdo) e B está parado em **30 000 L** (eixo direito): **iguais durante 1 hora**.\n- Fora desse intervalo, os valores não coincidem por um período (só em instantes isolados).\n\nResposta **A**.",
        {"B": "2 conta os **instantes** 8 h e 9 h como se fossem duas horas; o período em que os volumes são iguais vai das 8 h às 9 h: 1 hora.",
         "C": "4 h é o trecho de 0 a 4 h em que as curvas **se sobrepõem no desenho**; lendo cada eixo, A tem o dobro de B.",
         "D": "5 h não corresponde a uma leitura que identificamos; seria, por exemplo, somar a sobreposição visual (4 h) com o intervalo correto (1 h).",
         "E": "6 h é o tempo em que **B** fica com volume constante (4 h às 10 h), não o tempo em que os volumes são iguais."},
        "Leia A no eixo da **esquerda** e B no da **direita**. Procure o intervalo em que os dois **números** são iguais, não em que as linhas se cruzam.",
        recs_pub(172),
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Gráfico com dois eixos verticais de escalas diferentes"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura cuidadosa de escalas")],
        "**Objetivo:** ler um gráfico com dois eixos verticais de escalas diferentes.\n\n**O que facilita:** os volumes nos patamares são números redondos.\n\n**O que dificulta:** a sobreposição visual das curvas engana (C). B, C e E foram associados a leituras específicas do gráfico; para D a origem é só uma hipótese.\n\n" + FONTE + "\n\n" + inep(172),
        "Mostre gráficos de jornal com dois eixos verticais e discuta como eles podem sugerir relações que não existem.",
        "Gráficos com dois eixos verticais são comuns em relatórios econômicos e climáticos e exigem atenção redobrada na leitura.",
        recp(*chaves(172), "obj17"),
        fontes(172, DESC_IDX)),
    "173": mc(
        "Um carro de F1 começa com **100 kg** de gasolina (densidade **750 g/L**). Na parada, já consumiu **4/10** do que havia. A equipe reabastece com **1/3 do que restou**.\n\nA pergunta: quantos **litros** foram colocados?",
        "1. Consumido: 0,4 × 100 = 40 kg → restam **60 kg**.\n2. Reabastecimento: 60 ÷ 3 = **20 kg**.\n3. Em litros: densidade 750 g/L = **0,75 kg/L** → V = m/d = 20/0,75 L (≈ 26,7 L).\n\nConferência pela unidade: kg ÷ (kg/L) = L. Resposta **B**.",
        {"A": "20/0,075 usa 75 g/L (ou 0,075 kg/L): erra a conversão de g para kg por um fator 10.",
         "C": "20/7,5 usa 7,5 kg/L: densidade dez vezes maior que a real.",
         "D": "20 × 0,075 multiplica pela densidade (e com a conversão errada): kg × kg/L não dá litros.",
         "E": "20 × 0,75 multiplica pela densidade: daria 15, em kg²/L, unidade sem sentido; volume é massa **dividida** pela densidade."},
        "Calcule a massa de reabastecimento (1/3 de 60 kg) e converta em volume: V = massa ÷ densidade, com a densidade em kg/L.",
        recs_pub(173),
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Frações de quantidades"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Densidade e conversão g → kg")],
        "**Objetivo:** encadear frações e converter massa em volume pela densidade.\n\n**O que facilita:** as alternativas já mostram a estrutura 20 ÷ ou × densidade.\n\n**O que dificulta:** dividir (e não multiplicar) pela densidade e converter 750 g/L em 0,75 kg/L.\n\n" + FONTE + "\n\n" + inep(173),
        "Pese 1 L de água e 1 L de óleo de cozinha para mostrar densidades diferentes e calcular volumes a partir de massas.",
        "A Fórmula 1 proibiu o reabastecimento durante as corridas a partir de 2010; os carros largam com todo o combustível da prova.",
        recp(*chaves(173), "obj17"),
        fontes(173, DESC_IDX)),
    "174": mc(
        "Um gráfico mostra a taxa de desemprego mensal de **março/2008 a abril/2009** (14 meses): 8,6; 8,5; 7,9; 7,9; 8,1; 7,6; 7,7; 7,5; 7,6; 6,8; 8,2; 8,5; 9,0; 8,9.\n\nA pergunta: qual a **mediana** dessas taxas?",
        "1. Ordene os 14 valores: 6,8; 7,5; 7,6; 7,6; 7,7; 7,9; **7,9**; **8,1**; 8,2; 8,5; 8,5; 8,6; 8,9; 9,0.\n2. Com 14 valores (número par), a mediana é a média do **7º** e do **8º**: (7,9 + 8,1)/2 = **8,0%**.\n\nConferência: há 7 valores ≤ 7,9 e 7 valores ≥ 8,1, e 8,0 fica exatamente entre os dois grupos. Resposta **B**.",
        {"A": "8,1% é só o **8º valor** da lista ordenada; com número par de dados, a mediana é a média do 7º e do 8º.",
         "C": "7,9% é só o **7º valor** da lista ordenada.",
         "D": "7,7% é o 7º valor na **ordem cronológica** (setembro/2008), sem ordenar os dados.",
         "E": "7,6% é a média do 7º e do 8º valores na ordem cronológica (7,7 e 7,5), ou seja, a \"mediana\" calculada **sem ordenar** os dados."},
        "Mediana exige **ordenar** os dados. Com quantidade par, faça a média dos dois do meio.",
        recs_pub(174),
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Mediana de quantidade par de dados"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de linhas")],
        "**Objetivo:** calcular a mediana de dados lidos num gráfico.\n\n**O que facilita:** os valores estão escritos no gráfico.\n\n**O que dificulta:** ordenar 14 valores e lembrar da média dos dois centrais; D e E atraem quem não ordena. Valores conferidos em Python (média ≈ 8,06).\n\n" + FONTE + "\n\n" + inep(174),
        "Use dados atuais da taxa de desocupação (PNAD Contínua do IBGE) e peça a mediana e a média de um ano.",
        "A Pesquisa Mensal de Emprego do IBGE, citada na questão, foi substituída pela PNAD Contínua, que hoje divulga a taxa de desocupação do país.",
        recp(*chaves(174), "obj17"),
        fontes(174, DESC_IDX)),
    "175": mc(
        "Numa avenida há **10 semáforos** que travaram em verde (probabilidade **2/3**) ou vermelho (**1/3**), de forma **independente**.\n\nA pergunta: qual a probabilidade de uma pessoa ver **exatamente um** sinal verde?",
        "1. Uma sequência específica com 1 verde e 9 vermelhos: (2/3) × (1/3)⁹ = 2/3¹⁰.\n2. O verde pode ser **qualquer um** dos 10 semáforos: 10 posições.\n3. Total: **10 × 2 / 3¹⁰**.\n\nConferência pela distribuição binomial: P = C(10, 1) · (2/3)¹ · (1/3)⁹ = 10 · 2/3¹⁰. Resposta **A**.",
        {"B": "10 × 2⁹/3¹⁰ é a probabilidade de exatamente **um vermelho** (nove verdes).",
         "C": "2¹⁰/3¹⁰⁰ usa expoentes sem sentido (seria como 100 semáforos); não corresponde à situação.",
         "D": "2⁹⁰/3¹⁰⁰ também não corresponde a nenhuma contagem com 10 semáforos.",
         "E": "2/3¹⁰ é a probabilidade de **uma** sequência específica (por exemplo, só o primeiro verde); falta multiplicar pelas 10 posições possíveis do verde."},
        "Calcule a probabilidade de uma sequência (1 verde e 9 vermelhos) e multiplique pelo número de posições em que o verde pode estar.",
        recs_pub(175),
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade binomial (exatamente um sucesso)"),
         cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Posições do único sucesso")],
        "**Objetivo:** usar eventos independentes e contagem de posições.\n\n**O que facilita:** as alternativas já trazem 3¹⁰ no denominador.\n\n**O que dificulta:** lembrar do fator 10 (E) e não trocar verde por vermelho (B).\n\n" + FONTE + "\n\n" + inep(175),
        "Simule com 10 dados (verde = 1 a 4, vermelho = 5 e 6) e compare a frequência de \"exatamente um verde\" com o valor teórico, muito pequeno.",
        "A distribuição binomial é usada em controle de qualidade, por exemplo para estimar quantas peças defeituosas aparecem num lote.",
        recp(*chaves(175), "obj17"),
        fontes(175, DESC_IDX)),
    "176": mc(
        "Uma universidade instala painéis solares: **100 m²** nos estacionamentos (energia **elétrica**), e no hospital **100 m²** de painéis elétricos e **200 m²** de painéis **térmicos**. Cada m² elétrico economiza **1 kWh/dia**; cada m² térmico, **0,7 kWh/dia**. Na 2ª fase, a área de painéis **elétricos** aumenta **75%** e a de térmicos também será ampliada.\n\nA pergunta: para **dobrar** a economia diária da 1ª fase, qual deve ser a área **total** de painéis térmicos?",
        "1. **1ª fase:** elétricos 100 + 100 = 200 m² → 200 kWh; térmicos 200 × 0,7 = 140 kWh. Total: **340 kWh/dia**.\n2. **Meta:** o dobro, **680 kWh/dia**.\n3. **2ª fase, elétricos:** 200 × 1,75 = 350 m² → **350 kWh**.\n4. Os térmicos devem dar 680 − 350 = **330 kWh** → área = 330 ÷ 0,7 ≈ **471,4 m²** ≈ **472 m²**.\n\nConferência: 350 + 471,4 × 0,7 = 350 + 330 = 680. Resposta **C**.",
        {"A": "231 = 330 × 0,7: **multiplica** pela economia por m² em vez de dividir.",
         "B": "431 = 231 + 200: comete o erro de A (multiplica por 0,7) e ainda **soma os 200 m²** de térmicos que já existiam, como se 231 fosse só a área a acrescentar.",
         "D": "523 não corresponde a um erro que identificamos com esses dados.",
         "E": "672 ≈ 471,4 + 200 = 671,4: faz a conta certa, mas acha que 471,4 m² é só a área **a acrescentar** e soma os 200 m² que já existiam. A pergunta pede a área **total**, que já é 471,4 m²."},
        "Calcule a economia da 1ª fase (não esqueça os 100 m² do estacionamento), dobre, desconte a parte elétrica da 2ª fase e divida o que falta por 0,7.",
        recs(176),
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumento percentual de área"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação do 1º grau para atingir uma meta")],
        "**Objetivo:** montar uma equação com dados de um texto longo.\n\n**O que facilita:** as contas são simples depois de organizado o problema.\n\n**O que dificulta:** juntar as duas áreas de painéis elétricos (200 m²) e entender que a pergunta é a área **total** de térmicos. As alternativas formam pares: A (231) e C (471) são \"área total\" com o erro e com a conta certa, e B (431) e E (672) são os mesmos valores somados aos 200 m² já existentes. A, B e E foram reproduzidos em Python; para D não identificamos a origem.\n\n" + SO_TITULO + "\n\n" + inep(176),
        "Peça uma tabela \"fase × tipo de painel × área × economia\" antes de qualquer conta.",
        "Universidades e hospitais têm instalado usinas solares para reduzir a conta de energia; o Brasil tem crescido rapidamente em geração solar distribuída.",
        recp(*chaves(176), *GERAL),
        fontes(176, DESC_IDX)),
    "177": mc(
        "Uma empresa espera **1 milhão** de clientes e quer um formato de senha cujo número de senhas possíveis seja **maior que 1 milhão**, mas **não maior que 2 milhões**. L = letra (26 opções) e D = dígito (10 opções), com repetição. Opções: I LDDDDD; II DDDDDD; III LLDDDD; IV DDDDD; V LLLDD.\n\nA pergunta: qual opção atende?",
        "Pelo princípio multiplicativo:\n- I: 26 × 10⁵ = **2 600 000** (passa de 2 milhões)\n- II: 10⁶ = **1 000 000** (não é **maior** que 1 milhão)\n- III: 26² × 10⁴ = **6 760 000** (passa de 2 milhões)\n- IV: 10⁵ = **100 000** (pouco)\n- **V**: 26³ × 10² = 17 576 × 100 = **1 757 600** (entre 1 e 2 milhões)\n\nResposta **E**.",
        {"A": "I dá 2 600 000 senhas: mais que o **dobro** do número de clientes.",
         "B": "II dá exatamente 1 000 000: a empresa quer um número **superior** a 1 milhão.",
         "C": "III dá 6 760 000: muito acima de 2 milhões.",
         "D": "IV dá só 100 000 senhas: menos que o número de clientes."},
        "Multiplique 26 para cada L e 10 para cada D. Procure o resultado entre 1 000 000 (exclusive) e 2 000 000.",
        recs_pub(177),
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Princípio multiplicativo com repetição"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Valor dentro de um intervalo")],
        "**Objetivo:** contar senhas pelo princípio multiplicativo e comparar com um intervalo.\n\n**O que facilita:** cálculos diretos.\n\n**O que dificulta:** calcular 26³ e interpretar \"superior\" (estritamente maior) no caso II. Contagens conferidas em Python.\n\n" + FONTE + "\n\n" + inep(177),
        "Compare quantas senhas existem com 4 dígitos, 4 letras e 4 caracteres mistos e discuta segurança de senhas.",
        "Recomendações de segurança digital pedem senhas longas e com tipos variados de caracteres justamente para aumentar o número de combinações.",
        recp(*chaves(177), "obj17"),
        fontes(177, DESC_IDX)),
    "178": mc(
        "Num torneio de videogame, **cada jogador joga uma vez com cada um dos outros**. O quadro mostra: 2 jogadores → 1 partida; 3 → 3; 4 → 6; 5 → 10; 6 → 15; 7 → 21.\n\nA pergunta: com **8 jogadores**, quantas partidas?",
        "Cada partida é um **par** de jogadores, sem importar a ordem: C(8, 2) = 8 × 7 / 2 = **28**.\n\nConferência pelo padrão do quadro: os aumentos são 2, 3, 4, 5, 6; o próximo é 7 → 21 + 7 = **28**. Resposta **E**.",
        {"A": "64 = 8 × 8: conta cada jogador contra todos, inclusive contra si mesmo, e em dobro.",
         "B": "56 = 8 × 7: conta cada partida **duas vezes** (A contra B e B contra A).",
         "C": "49 = 7 × 7: não corresponde à contagem de pares.",
         "D": "36 = C(9, 2): é o número de partidas para **9** jogadores."},
        "Cada partida é um par de jogadores: escolha 2 entre 8, sem ordem (n(n − 1)/2). Ou continue o padrão do quadro.",
        recs_pub(178),
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Combinação simples C(n, 2)"),
         cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Padrão de números triangulares")],
        "**Objetivo:** reconhecer combinação simples (pares sem ordem) ou continuar um padrão.\n\n**O que facilita:** o quadro permite chegar à resposta por padrão.\n\n**O que dificulta:** B atrai quem conta pares ordenados. Valores conferidos em Python.\n\n" + FONTE + "\n\n" + inep(178),
        "Peça que os alunos desenhem pontos (jogadores) e liguem todos com segmentos (partidas) para 3, 4 e 5 pontos e descubram a fórmula.",
        "Campeonatos de pontos corridos em turno único (como uma fase de grupos) usam essa mesma conta para definir o número de jogos.",
        recp(*chaves(178), "obj17"),
        fontes(178, DESC_IDX)),
    "179": mc(
        "Um morador se atrasa com probabilidade **50%** se chove e **25%** se não chove. A previsão dá **30%** de chance de chuva.\n\nA pergunta: qual a probabilidade de ele se atrasar?",
        "Some os dois cenários (**probabilidade total**):\n- chove **e** atrasa: 0,30 × 0,50 = **0,150**;\n- não chove **e** atrasa: 0,70 × 0,25 = **0,175**.\n\nTotal: 0,150 + 0,175 = **0,325**. Resposta **C**.\n\nConferência com 1 000 dias: 300 chuvosos → 150 atrasos; 700 secos → 175 atrasos; 325 atrasos em 1 000 dias = 0,325.",
        {"A": "0,075 = 0,30 × 0,25: combina a chuva com a probabilidade de atraso **sem** chuva.",
         "B": "0,150 considera só o cenário com chuva; falta somar o atraso nos dias sem chuva.",
         "D": "0,600 = 0,30 ÷ 0,50: uma divisão sem sentido nesse problema.",
         "E": "0,800 = 0,30 + 0,50: soma probabilidades de eventos diferentes sem multiplicar."},
        "Faça uma **árvore**: chove (0,3) ou não chove (0,7); em cada ramo, multiplique pela chance de atraso e some os ramos.",
        recs_pub(179),
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade total (árvore de probabilidades)")],
        "**Objetivo:** aplicar o teorema da probabilidade total.\n\n**O que facilita:** números simples.\n\n**O que dificulta:** lembrar do ramo \"não chove\" (B). Valores conferidos em Python; D (0,30/0,50) e E (0,30 + 0,50) são hipóteses de origem.\n\n" + FONTE + "\n\n" + inep(179),
        "Construa a árvore de probabilidades no quadro e depois simule 100 dias com sorteios para conferir.",
        "Previsões do tempo dão probabilidades de chuva; aplicativos de trânsito combinam esse dado com o histórico de congestionamentos.",
        recp(*chaves(179), "obj17"),
        fontes(179, DESC_IDX)),
    "180": mc(
        "Às **17 h 15 min** começa uma chuva de intensidade constante sobre uma piscina vazia (paralelepípedo). Às **18 h** a água está com **20 cm**. Nesse instante abre-se um ralo de **vazão constante**. Às **18 h 40 min** a chuva para e o nível está em **15 cm**.\n\nA pergunta: entre que horários a piscina termina de esvaziar?",
        "1. **Chuva:** 20 cm em 45 min → 4/9 cm/min (≈ 0,444 cm/min).\n2. **De 18 h a 18 h 40** (40 min), com chuva e ralo, o nível cai 5 cm. A chuva acrescentou 40 × 4/9 ≈ 17,8 cm; então o ralo retirou 17,8 + 5 ≈ **22,8 cm** em 40 min → ≈ **0,569 cm/min**.\n3. **Depois das 18 h 40**, só o ralo: 15 ÷ 0,569 ≈ **26,3 min** → termina por volta de **19 h 06 min**.\n\nEntre 19 h e 19 h 10 min. Resposta **D**.\n\nConferência em frações: ralo = (40·4/9 + 5)/40 = 205/360 = 41/72 cm/min; tempo = 15 ÷ 41/72 = 1 080/41 ≈ 26,3 min.",
        {"A": "19 h 30 a 20 h 10 exigiria 50 a 90 min de escoamento (ralo de 0,17 a 0,30 cm/min), bem mais lento que o calculado; não identificamos um erro que caia exatamente nesse intervalo.",
         "B": "19 h 20 a 19 h 30 exigiria 40 a 50 min de escoamento; não identificamos o erro que leva a esse intervalo.",
         "C": "19 h 10 a 19 h 20 exigiria 30 a 40 min de escoamento; também não identificamos a origem.",
         "E": "Antes das 19 h exigiria escoar 15 cm em menos de 20 min (mais de 0,75 cm/min), mais rápido do que o ralo consegue."},
        "Ache a taxa da chuva (20 cm em 45 min). No período com chuva e ralo, o ralo tira o que a chuva pôs **mais** os 5 cm que baixaram. Depois, só o ralo esvazia os 15 cm.",
        recs_pub(180),
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Taxas de enchimento e esvaziamento"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Funções afins por partes (nível × tempo)")],
        "**Objetivo:** combinar taxas de entrada e saída para prever um instante.\n\n**O que facilita:** as vazões são constantes (relações lineares).\n\n**O que dificulta:** perceber que, entre 18 h e 18 h 40, o ralo retira também a água que a chuva continua trazendo. Cálculo refeito em frações e em decimais (Python); para os distratores não identificamos erros que caiam exatamente nos intervalos.\n\n" + FONTE_SO + "\n\n" + inep(180),
        "Encha uma garrafa furada com uma torneira em vazão fixa e registre o nível a cada minuto, antes e depois de fechar a torneira.",
        "Reservatórios urbanos de contenção de chuva (os \"piscinões\") são operados com o mesmo raciocínio de entrada e saída de água.",
        recp(*chaves(180), "obj17"),
        fontes(180, DESC_IDX)),
}

salvar(PROVA, F)

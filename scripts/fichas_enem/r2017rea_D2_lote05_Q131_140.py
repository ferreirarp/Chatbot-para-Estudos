#!/usr/bin/env python3
"""ENEM 2017, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 131 a 140.

Todas as fichas têm página de resolução publicada. As que ficaram sem link na sessão original
ganharam o link numa rodada posterior de buscas só para links (DES_L, ASS_L, AG_L); as análises
mantêm a conferência por dois caminhos feita antes."""
from base import cl, mc, novo, rec, recp, salvar
from r2017rea_D2_comum import PROVA, inep, registrar

BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

D = "https://descomplica.com.br/gabarito-enem/questoes/2017-segunda-aplicacao/segundo-dia/"
P = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
# Links da rodada de buscas só de links: páginas cujo título ou resumo identifica a questão
# do ENEM 2017 2ª aplicação/PPL, caderno azul, vistas em resultados de busca.
DES_L = {
    131: D + "o-hidrocarboneto-representado-pela-estrutura-quimica-a-seguir-pode-ser-isolado-a-partir-das-folhas-ou-das-flores-de-determinadas-plantas-alem-d/",
    132: D + "figura-mostra-bateria-de-um-computador-portatil-qual-necessita-de-uma-corrente-eletrica-de-2/",
    133: D + "dados-compilados-por-jeremy-jackson-instituto-scripps-de-oceanografia-eua/",
    134: D + "sabendo-se-que-enzimas-podem-ter-sua-atividade-regulada-por-diferentes-condicoes-de-temperatura/",
    135: D + "faixa-espectral-da-radiacao-solar-que-contribui-fortemente-para-o-efeito-mostrado-na-tirinha-e/",
    136: D + "uma-pessoa-encheu-o-cartao-de-memoria-de-sua-camera-duas-vezes-somente-com-videos-e-fotos/",
    137: D + "empresas-que-possuem-servico-de-atendimento-ao-cliente-sac-em-geral-informam-ao-cliente/",
    138: D + "nas-informacoes-veiculadas-nos-orgaos-de-comunicacao-quando-da-ocorrencia-de-um-terremoto/",
    139: D + "um-motorista-de-um-carro-flex-bicombustivel-calcula-que-abastecido-com-45-litros-de-gasolina/",
    140: D + "gh-e-sigla-que-denomina-o-hormonio-crescimento-ingles-growth-hormone-indispensavel-para/",
}
ASS_L = {
    133: "https://plataformaassaad.com.br/?p=23405",
    134: "https://plataformaassaad.com.br/?p=23407",
}
AG_L = {
    135: P + "fisica/ondulatoria-1/18-enem-2017-ppl-a-faixa-espectral-da-radiacao-solar-que-contribui-fortemente-para-o-efeito-mostrado-na-tirinha.php",
}
fontes = registrar(DES_L, ASS_L, AG_L)


def sem(caminhos, letra):
    """Frase da análise: há resolução publicada (ver recursos) e a conferência por dois caminhos."""
    return ("**Resolução publicada:** há resolução desta questão (ver recursos); além disso, "
            f"resolvi por dois caminhos ({caminhos}), e ambos levam a {letra}, "
            "igual ao gabarito oficial.\n\n")


F = {
    "131": mc(
        "A estrutura mostra um hidrocarboneto com um **anel de seis carbonos com uma ligação dupla**, ligado a uma cadeia aberta que tem **uma ligação dupla** e, mais adiante, **uma ligação tripla**.\n\nA pergunta: quantas **ligações pi (π)** a molécula contém?",
        "Regra: ligação simples = 1 sigma; **dupla = 1 sigma + 1 pi**; **tripla = 1 sigma + 2 pi**.\n\n- dupla do anel: **1 π**;\n- dupla da cadeia: **1 π**;\n- tripla da cadeia: **2 π**.\n\nTotal: 1 + 1 + 2 = **4 ligações π**. Resposta **C**.",
        {"A": "1 π corresponderia a uma única ligação dupla; a molécula tem três insaturações (duas duplas e uma tripla).",
         "B": "2 π: contou só as duas ligações duplas e esqueceu a tripla (ou contou cada insaturação como 1 π, o que daria 3, valor que nem está entre as opções).",
         "D": "6 π não foi reproduzido por nenhum erro comum: mesmo contando as três ligações da tripla como π, chega-se a 1 + 1 + 3 = 5.",
         "E": "7 π também não sai de nenhuma contagem plausível; seria preciso mais insaturações do que a estrutura tem."},
        "Conte as duplas e a tripla. Quantas ligações π há em cada tipo?",
        [rec("des131", "correta", "Descomplica")],
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de Hidrocarbonetos", "Contagem de ligações pi em hidrocarboneto com duplas e tripla"),
         cl(QUI, "Materiais, suas propriedades e usos", "Ligação Covalente", "Ligações sigma e pi")],
        "**Objetivo:** contar ligações π numa fórmula em bastão.\n\n**O que facilita:** as insaturações aparecem bem marcadas no desenho.\n\n**O que dificulta:** lembrar que a tripla tem **duas** ligações π; quem conta \"uma por insaturação\" chega a 3, que nem é alternativa, e tende a chutar B.\n\n" + sem("contagem por tipo de ligação e contagem pela fórmula: C₁₃H₁₈, cujo grau de insaturação é 5 = 1 anel + 4 ligações π", "C") + inep(131),
        "Dê fórmulas em bastão de vários terpenos e peça que os alunos contem sigma e pi; depois calculem o grau de insaturação pela fórmula molecular e comparem.",
        "Muitos aromas de plantas (limoneno, mirceno) são hidrocarbonetos insaturados; as duplas ligações os tornam reativos com o ozônio do ar, formando partículas finas em ambientes fechados.",
        recp("des131"),
        fontes(131)),
    "132": mc(
        "A etiqueta da bateria de um notebook traz: **11,1 V – 4 400 mAh – 48,84 Wh**. O notebook precisa de uma corrente de **2 A**.\n\nA pergunta: com a bateria cheia, por quantos **minutos** ele pode ser usado, no máximo?",
        "**Caminho 1 (carga):** capacidade = 4 400 mAh = **4,4 Ah**. Com 2 A: t = 4,4 ÷ 2 = **2,2 h** = 2,2 × 60 = **132 min**.\n\n**Caminho 2 (energia):** potência = 11,1 V × 2 A = 22,2 W. t = 48,84 Wh ÷ 22,2 W = 2,2 h = **132 min**.\n\nResposta **C**. (Conferido em Python.)",
        {"A": "24,4 ≈ 48,84 ÷ 2: dividiu a energia (Wh) pela corrente (A), mistura de unidades que não dá tempo (conferido).",
         "B": "36,7 = 4 400 ÷ (2 × 60): dividiu por 60 em vez de multiplicar ao passar de hora para minuto, e sem converter mAh (conferido).",
         "D": "333 = 11,1 × 60 ÷ 2: usou a tensão no lugar da capacidade (conferido); volt não mede carga.",
         "E": "528 = 4,4 × 2 × 60: **multiplicou** pela corrente em vez de dividir (conferido)."},
        "mAh é carga (corrente × tempo). Quantas horas a bateria aguenta entregando 2 A?",
        [rec("des132", "correta", "Descomplica")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Carga elétrica e corrente elétrica", "Capacidade de bateria (mAh) e autonomia: t = Q/i"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Energia em Wh e potência")],
        "**Objetivo:** ler a etiqueta e calcular autonomia.\n\n**O que facilita:** a etiqueta traz dados redundantes, que permitem conferir a conta.\n\n**O que dificulta:** excesso de números (V, mAh, Wh) e conversões de mili e de hora para minuto; cada distrator corresponde a uma troca (todas conferidas).\n\n" + sem("carga ÷ corrente e energia ÷ potência", "C") + inep(132),
        "Peça que os alunos copiem a etiqueta da bateria do próprio celular e calculem a autonomia para uma corrente média de 0,5 A, conferindo também pela energia em Wh.",
        "Companhias aéreas limitam baterias de lítio na bagagem pela energia em Wh (em geral até 100 Wh sem autorização); por isso as etiquetas passaram a trazer esse valor.",
        recp("des132"),
        fontes(132)),
    "133": mc(
        "A pesca excessiva reduziu em 90% os **tubarões** do Atlântico Norte; as **arraias**, que eles comiam, explodiram em número e passaram a devorar os **moluscos**, derrubando a pesca de mariscos.\n\nA pergunta: qual gráfico mostra a variação das três populações a partir do início da pesca de tubarões?",
        "Cadeia: tubarão → arraia → molusco.\n\n- **Tubarões:** caem (pesca).\n- **Arraias:** com menos predadores, **aumentam**.\n- **Moluscos:** com mais arraias comendo, **diminuem**.\n\nO gráfico com tubarões ↓, arraias ↑ e moluscos ↓ é o da alternativa **C**.",
        {"A": "Mostra as três populações caindo; as arraias deveriam aumentar com a saída do predador.",
         "B": "Mostra as três subindo, incluindo os tubarões, que foram pescados, e os moluscos, que passaram a ser mais consumidos.",
         "D": "Acerta arraias ↑ e moluscos ↓, mas mostra os tubarões subindo, o contrário do texto.",
         "E": "Mostra tubarões subindo e arraias caindo: é a situação inversa à descrita."},
        "Siga a cadeia: o que acontece com a presa quando o predador some? E com a presa dessa presa?",
        [rec("des133", "correta", "Descomplica"), rec("ass133", "correta", "Plataforma Assaad")],
        [cl(BIO, "Ecologia e ciências ambientais", "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Efeito cascata da remoção de predadores de topo"),
         cl(BIO, "Ecologia e ciências ambientais", "Dinâmica de populações", "Leitura de gráficos de tamanho populacional")],
        "**Objetivo:** prever efeitos em cascata numa cadeia alimentar e reconhecê-los em gráficos.\n\n**O que facilita:** o texto descreve todas as tendências.\n\n**O que dificulta:** os cinco gráficos são parecidos; é preciso conferir as três curvas em cada um.\n\n" + sem("leitura direta das tendências descritas no texto e raciocínio de cascata trófica predador → presa → recurso", "C") + inep(133),
        "Monte uma cadeia com cartões e peça que os alunos simulem a retirada de um nível (tubarões, lobos, onças) e prevejam o efeito nos demais.",
        "A reintrodução de lobos no Parque Yellowstone (EUA) é o exemplo mais citado de cascata trófica; no Brasil, a redução de grandes predadores também altera populações de herbívoros em fragmentos de mata.",
        recp("des133", "ass133", "din_pop"),
        fontes(133)),
    "134": mc(
        "Um gráfico de barras mostra a atividade de uma enzima em seis condições: 10, 20 e 30 °C, cada uma com **pH < 7** e com **pH > 8**. Em pH < 7 as barras são altas e crescem com a temperatura; em pH > 8 todas são bem mais baixas, também crescendo com a temperatura.\n\nA pergunta: o que os resultados indicam?",
        "Comparando barras de mesma temperatura, a atividade em **pH > 8 (básico)** é sempre bem menor que em pH < 7. Menor atividade significa que a enzima transforma **menos substrato** no mesmo tempo.\n\nResposta **D**: o ambiente básico reduz a quantidade de substrato metabolizado.",
        {"A": "É o oposto: quando o pH passa de ácido para básico, a atividade **cai**.",
         "B": "A 10 °C a atividade é a menor de cada grupo, mas em pH < 7 ela ainda supera qualquer condição em pH > 8; o fator que mais reduz a atividade é o pH básico, não a temperatura baixa.",
         "C": "O experimento mede atividade, não a quantidade de enzima usada; nada no gráfico indica isso.",
         "E": "30 °C foi a melhor entre as temperaturas **testadas**, mas a atividade ainda está subindo; não dá para afirmar que é a ótima (poderia ser maior acima de 30 °C). E o pH muda muito a atividade."},
        "Compare as barras de mesma temperatura em pH < 7 e pH > 8. O que significa uma atividade menor?",
        [rec("des134", "correta", "Descomplica"), rec("ass134", "correta", "Plataforma Assaad")],
        [cl(BIO, "Moléculas, células e tecidos", "Aspectos bioquímicos das estruturas celulares", "Efeito de pH e temperatura na atividade enzimática"),
         cl(QUI, "Compostos de Carbono", "Proteínas e enzimas", "Enzimas como catalisadores sensíveis ao meio")],
        "**Objetivo:** interpretar um gráfico de atividade enzimática com duas variáveis.\n\n**O que facilita:** a diferença entre os dois grupos de pH é grande e visível.\n\n**O que dificulta:** E parece correta porque 30 °C tem as maiores barras; o aluno precisa perceber que só três temperaturas foram testadas.\n\n" + sem("comparação das barras de mesma temperatura e eliminação das alternativas que extrapolam o gráfico", "D") + inep(134),
        "Teste a catalase da batata crua (com água oxigenada) em vinagre, água e solução de bicarbonato, medindo a altura da espuma em cada caso.",
        "Sabões em pó usam enzimas (proteases, lipases) escolhidas para funcionar em pH básico e água morna; é um exemplo industrial da dependência do pH vista na questão.",
        recp("des134", "ass134"),
        fontes(134)),
    "135": mc(
        "Na tirinha do **Garfield**, o gato dorme ao sol e, depois, se contorce de dor ao tocar no sofá: ele se **queimou** no sol.\n\nA pergunta: qual faixa da radiação solar contribui fortemente para esse efeito?",
        "A queimadura solar (eritema) é causada principalmente pela radiação **ultravioleta**, sobretudo a UVB. Os fótons de UV têm energia suficiente para danificar o DNA e as células da pele, provocando a inflamação, a vermelhidão e a dor.\n\nResposta **D**.",
        {"A": "A luz visível tem fótons de energia menor e não causa a queimadura da pele.",
         "B": "Amarelo é uma cor dentro da faixa visível; também não causa queimadura.",
         "C": "Vermelho é a parte do visível de menor energia: não queima a pele.",
         "E": "O infravermelho aquece (é a sensação de calor ao sol), mas a lesão da pele típica da queimadura solar vem do UV."},
        "Qual radiação o protetor solar bloqueia?",
        [rec("des135", "correta", "Descomplica"), rec("ag135", "correta", "Projeto Agatha"), rec("fps", "dica", "Wikipédia")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e comprimento de onda", "Espectro solar: ultravioleta e queimadura"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Neoplasias e a influência de fatores ambientais", "Radiação UV e danos à pele")],
        "**Objetivo:** associar a queimadura solar à radiação ultravioleta.\n\n**O que facilita:** o FPS dos protetores é um tema conhecido.\n\n**O que dificulta:** a sensação de calor (infravermelho, E) pode parecer a causa da queimadura.\n\n" + sem("energia dos fótons em cada faixa do espectro e a função do protetor solar, que filtra UV", "D") + inep(135),
        "Use papel fotossensível ou miçangas que mudam de cor com UV atrás de vidro, de plástico e de protetor solar para mostrar o que bloqueia o ultravioleta.",
        "O índice UV, divulgado diariamente pelo INPE, costuma atingir níveis \"extremos\" no verão brasileiro; o câncer de pele é o tipo mais frequente no país.",
        recp("des135", "ag135", "fps", "rad_em"),
        fontes(135)),
    "136": mc(
        "Um cartão de memória foi enchido duas vezes: **10 min de vídeo + 190 fotos** e **15 min de vídeo + 150 fotos**. Vídeos e fotos têm sempre a mesma qualidade.\n\nA pergunta: quantas fotos cabem no cartão se ele for usado só para fotos?",
        "**Caminho 1 (sistema):** seja v o espaço de 1 min de vídeo e p o de 1 foto. Como as duas cargas enchem o cartão:\n\n10v + 190p = 15v + 150p → 5v = 40p → **v = 8p** (1 min de vídeo = 8 fotos).\n\nCartão = 10 × 8p + 190p = **270p**.\n\n**Caminho 2 (conferência com a segunda carga):** 15 × 8 + 150 = 120 + 150 = **270** fotos.\n\nResposta **C**. (Conferido em Python.)",
        {"A": "200 = 190 + 10: tratou cada minuto de vídeo como se ocupasse o espaço de 1 foto (conferido); na verdade 1 min equivale a 8 fotos.",
         "B": "209 não foi reproduzido por nenhum erro comum que eu tenha testado; fica abaixo das 270 fotos que as duas cargas confirmam.",
         "D": "340 = 190 + 150: somou as fotos das duas cargas, como se fossem um único cartão (conferido).",
         "E": "475 = 190 × 25/10 (conta conferida em Python): seria uma regra de três direta entre fotos e minutos, levando as 190 fotos de 10 min aos 25 min das duas cargas somadas. Fotos e minutos de vídeo não são proporcionais aqui: eles disputam o mesmo espaço do cartão."},
        "As duas cargas ocupam o mesmo espaço. Que troca (minutos por fotos) faz uma virar a outra?",
        [rec("des136", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Sistema linear com duas incógnitas: capacidade de cartão de memória"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Equivalência entre minutos de vídeo e fotos")],
        "**Objetivo:** montar e resolver um sistema simples a partir de uma situação real.\n\n**O que facilita:** comparar as duas cargas dá a troca direta (5 min ↔ 40 fotos).\n\n**O que dificulta:** quem não monta a igualdade tende a somar ou fazer regra de três direta (340 ou 475, ambos conferidos).\n\n" + sem("sistema com a primeira carga e conferência com a segunda", "C") + inep(136),
        "Peça que os alunos olhem o espaço ocupado por 1 minuto de vídeo e por 1 foto no próprio celular e calculem quantas fotos \"vale\" um minuto.",
        "Câmeras de celular atuais gravam vídeo em 4K, que ocupa várias centenas de megabytes por minuto; por isso a troca vídeo ↔ fotos hoje é bem maior que a da questão.",
        recp("des136"),
        fontes(136)),
    "137": mc(
        "O último protocolo de janeiro de 2012 foi **390 978 467**. De fevereiro a dezembro foram abertos **22 580** novos números, em sequência.\n\nA pergunta: qual algarismo está na **dezena de milhar** do último protocolo de 2012?",
        "**Caminho 1 (soma):** 390 978 467 + 22 580 = **391 001 047**.\n\nPosições, da direita para a esquerda: 7 (unidade), 4 (dezena), 0 (centena), 1 (unidade de milhar), **0 (dezena de milhar)**, 0 (centena de milhar)...\n\n**Caminho 2 (só o que importa):** 978 467 + 22 580 = 1 001 047; o vai-um de 978 + 22 = 1 000 zera as casas de milhar. A dezena de milhar fica **0**.\n\nResposta **A**. (Conferido em Python.)",
        {"B": "2 é a dezena de milhar de 22 580, a quantidade somada, não do resultado.",
         "C": "4 é o algarismo das **dezenas** do resultado (391 001 0**4**7); trocou dezena por dezena de milhar.",
         "D": "6 é a dezena do número **original** (390 978 4**6**7): esqueceu de somar e ainda errou a posição.",
         "E": "8 é a unidade de milhar do número original (390 97**8** 467): não fez a soma."},
        "Faça a soma com cuidado com o vai-um e depois conte as posições a partir da unidade.",
        [rec("des137", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Sistema de numeração decimal: valor posicional e adição com reagrupamento")],
        "**Objetivo:** somar números grandes e identificar o valor posicional.\n\n**O que facilita:** é uma conta de adição.\n\n**O que dificulta:** o vai-um em cascata (978 + 22 = 1 000) zera várias casas, e é fácil errar a posição \"dezena de milhar\"; os distratores são algarismos dos números envolvidos (conferidos).\n\n" + sem("adição completa e adição apenas das seis últimas casas", "A") + inep(137),
        "Use um quadro de valor de lugar (classes e ordens) e peça que os alunos posicionem o resultado e nomeiem cada ordem.",
        "Números de protocolo do SAC são obrigatórios por decreto federal; o consumidor pode exigir o registro e a gravação do atendimento.",
        recp("des137"),
        fontes(137)),
    "138": mc(
        "A magnitude de um terremoto é M = log(A × f) + 3,3, com A em micrômetros e f em hertz. Um quadro classifica os efeitos: M ≤ 3,5 (não percebido); 3,5 < M ≤ 5,4 (pequenos tremores); 5,4 < M ≤ 6,0 (destrutivo em edificações pouco estruturadas); 6,0 < M ≤ 6,9 (destrutivo para todo tipo de edificação); 6,9 < M ≤ 7,9 (fundações, fendas, tubulações).\n\nCom **A = 1 000 µm** e **f = 0,2 Hz** (use log 0,2 = −0,7), como foi o terremoto?",
        "**Caminho 1 (propriedade do log):** log(1 000 × 0,2) = log 1 000 + log 0,2 = 3 + (−0,7) = 2,3.\n\nM = 2,3 + 3,3 = **5,6**.\n\n**Caminho 2 (direto):** A × f = 200 e log 200 ≈ 2,301 → M ≈ 5,6 (conferido em Python).\n\n5,4 < 5,6 ≤ 6,0: **destrutivo, com consequências significativas em edificações pouco estruturadas**. Resposta **C**.",
        {"A": "M = 2,3 (≤ 3,5) sai de esquecer o + 3,3 da fórmula (conferido).",
         "B": "M = 3,9 sai de ler a fórmula como (log A) × f + 3,3: 3 × 0,2 + 3,3 = 3,9, na faixa 3,5 < M ≤ 5,4 (conferido em Python). O log vale para o produto A × f inteiro, e a conta correta dá 5,6.",
         "D": "M = 6,3 sai de ignorar a frequência: log 1 000 + 3,3 (conferido).",
         "E": "M = 7,0 sai de trocar o sinal do log: 3 + 0,7 + 3,3 (conferido)."},
        "log(a × b) = log a + log b. Quanto é log 1 000?",
        [rec("des138", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Propriedades dos logaritmos na escala Richter"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de quadro por faixas de valores")],
        "**Objetivo:** aplicar a propriedade do logaritmo do produto e ler uma tabela de faixas.\n\n**O que facilita:** o log de 0,2 é dado.\n\n**O que dificulta:** o sinal negativo de log 0,2; quem o troca chega a 7,0 (E), conferido.\n\n" + sem("propriedade do produto com log 0,2 = −0,7 e cálculo direto de log 200", "C") + inep(138),
        "Mostre que cada grau a mais na escala Richter corresponde a amplitude 10 vezes maior, e peça que os alunos comparem terremotos famosos.",
        "O Brasil registra tremores de baixa magnitude com frequência; o Centro de Sismologia da USP mantém uma rede de estações que divulga os eventos em tempo real.",
        recp("des138"),
        fontes(138)),
    "139": mc(
        "Um carro flex percorre a mesma distância com **45 L de gasolina** ou **60 L de etanol**. O litro da gasolina custa x e o do etanol, y.\n\nA pergunta: em que situação abastecer com gasolina é **mais vantajoso**?",
        "Para a mesma distância, o gasto é 45x (gasolina) ou 60y (etanol). A gasolina compensa quando custa **menos**:\n\n45x < 60y → x/y < 60/45 → **x/y < 4/3**.\n\n**Conferência por outro caminho:** se x/y = 4/3 exatamente (por exemplo, x = 4 e y = 3), os gastos empatam: 45 × 4 = 180 = 60 × 3. Gasolina mais barata que isso (x/y menor) favorece a gasolina. Resposta **E**.",
        {"A": "x/y = 4/3 é o ponto de **empate**: os dois combustíveis custam o mesmo para a distância.",
         "B": "x/y = 3/4 é uma igualdade com a razão invertida; também não descreve vantagem.",
         "C": "x/y > 4/3 é quando a gasolina está cara demais: aí o **etanol** é mais vantajoso.",
         "D": "x/y > 3/4 inverteu a razão 45/60 e o sentido; inclui, por exemplo, x/y = 1,5, situação em que a gasolina sai mais cara."},
        "Escreva quanto custa a mesma viagem com cada combustível e exija que a gasolina custe menos.",
        [rec("des139", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação com razão: comparação gasolina × etanol"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Razão de consumo 45:60 = 3:4")],
        "**Objetivo:** traduzir uma comparação de custos em inequação.\n\n**O que facilita:** a conta é curta.\n\n**O que dificulta:** é fácil inverter a razão (3/4 em vez de 4/3) ou o sinal da desigualdade.\n\n" + sem("inequação 45x < 60y e teste com valores no ponto de empate", "E") + inep(139),
        "Leve preços atuais de gasolina e etanol da cidade e peça que os alunos decidam qual compensa usando a razão do carro da questão e a regra popular dos 70%.",
        "A regra prática de que o etanol compensa quando custa até 70% da gasolina vem justamente dessa razão de consumo; nos carros atuais ela varia entre cerca de 70% e 75%.",
        recp("des139"),
        fontes(139)),
    "140": mc(
        "O gráfico mostra a dosagem de **hormônio do crescimento (GH)** antes, logo após, 1 h após e 2 h após corridas de 30 min em quatro intensidades. Na intensidade **máxima** o GH chega a cerca de 14 µg/L logo após (contra cerca de 9 na moderada) e a cerca de 5 após 1 h (contra cerca de 3,7 na moderada e na leve e cerca de 2,2 na muito leve). Após 2 h, todas ficam em torno de 1,3 a 1,5.\n\nA pergunta: em quais medições o GH da intensidade máxima foi **maior** que o das demais?",
        "**Caminho 1 (leitura ponto a ponto):**\n\n- **Antes:** todos praticamente iguais (cerca de 1).\n- **Logo após:** máxima ≈ 14, bem acima das outras: **maior**.\n- **1 h após:** máxima ≈ 5, acima de moderada e leve (≈ 3,7): **maior**.\n- **2 h após:** todas as curvas se encontram em ≈ 1,3-1,5: não há diferença.\n\n**Caminho 2 (eliminação):** A, B e C excluem alguma medição em que a máxima claramente se destaca; E inclui as 2 h, quando as curvas se sobrepõem.\n\nResposta **D**: logo após e 1 h após.",
        {"A": "Esquece a medição de 1 h após, em que a curva máxima (≈ 5) ainda está acima das outras.",
         "B": "Esquece a medição logo após, justamente a de maior diferença.",
         "C": "Após 2 h as quatro curvas praticamente coincidem; não há destaque da intensidade máxima.",
         "E": "Inclui as 2 h após, quando os valores são praticamente iguais."},
        "Em cada momento, o \"X\" da curva máxima está acima de todos os outros marcadores?",
        [rec("des140", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura e comparação de séries em gráfico de linhas"),
         cl(BIO, "Qualidade de vida das populações humanas", "Exercícios físicos e vida saudável", "Hormônio do crescimento e intensidade do exercício")],
        "**Objetivo:** comparar séries num gráfico de linhas em cada instante.\n\n**O que facilita:** a curva máxima se destaca muito logo após o exercício.\n\n**O que dificulta:** em 1 h a diferença é pequena (5 contra 3,7), e em 2 h as curvas se sobrepõem, o que exige leitura atenta.\n\n" + sem("leitura ponto a ponto e eliminação das alternativas", "D") + inep(140),
        "Peça que os alunos montem uma tabela com os valores lidos do gráfico (estimados) e calculem a diferença entre a máxima e a segunda maior em cada instante.",
        "A liberação de GH também aumenta durante o sono profundo; dormir pouco e treinar sem descanso adequado prejudica a recuperação muscular.",
        recp("des140"),
        fontes(140)),
}

salvar(PROVA, F)

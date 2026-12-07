#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 131 a 140."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
PE = "https://www.preparaenem.com/enem/enem-2022-questao-{n}-prova-azul.htm"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2022-d2/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/segundo-dia/{s}/"
OBJ = "https://curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/2dia/enem2022_2dia.pdf"
ELITE = "https://elitecampinas.com.br/wp-content/uploads/2023/11/enem_2022_dia_2.pdf"

SLUG = {
    132: "essa-tecnologia-utilizada-no-combate-dengue-consiste-na",
    134: "distancia-l-em-metro-entre-o-barco-e-geleira-e-mais-proxima-de",
    135: "que-fenomeno-optico-explica-o-funcionamento-da-luz-engarrafada",
    136: "quantas-vezes-velocidade-pistao-se-anulou-durante-10-horas-de-funcionamento",
    137: "qual-e-probabilidade-de-o-time-campeao-ser-aquele-que-venceu-primeira-partida-da-world-series",
    140: "o-numero-minimo-de-dias-necessarios-para-realizacao-desse-torneio-e",
}
PEN = (137, 138, 139)
ASN = (134, 137, 140)
for n in PEN:
    novo(f"pe{n}", f"Questão {n} do ENEM 2022, prova azul: resolução (Prepara Enem / Sistema Poliedro)", PE.format(n=n), "comentario")
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
for n in ASN:
    novo(f"ass{n}", f"Questão {n}, caderno azul do ENEM 2022 (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("obj22", "Resolução comentada do 2º dia do ENEM 2022 (Curso Objetivo, PDF; confira a numeração do caderno)", OBJ, "comentario")
novo("elite22", "Resolução do 2º dia do ENEM 2022 (Elite Pré-Vestibular, PDF)", ELITE, "comentario")
novo("agatha_fis22", "Física no ENEM 2022: questões resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2022.php", "comentario")
novo("agatha_acust", "Acústica: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/ondulatoria/acustica.php", "comentario")
novo("agatha_qui22", "Química no ENEM 2022: questões (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2022.php", "comentario")
novo("agatha_bio22", "Biologia no ENEM 2022: questões resolvidas (Projeto Agatha)", "https://www.projetoagathaedu.com.br/questoes-enem/resolucao-biologia/por-ano/2022.php", "comentario")
novo("agatha_prob", "Probabilidade: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/simulados/probabilidade-1.php", "comentario")
novo("agatha_expr", "Expressões numéricas: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/basica/expressao-numerica.php", "comentario")
novo("todamat_som", "Exercícios sobre a velocidade do som (Toda Matéria)", "https://www.todamateria.com.br/exercicios-sobre-a-velocidade-do-som/", "artigo")


def fontes(n, *extra):
    f = []
    if n in PEN:
        f.append(PE.format(n=n))
    if n in SLUG:
        f.append(DESC.format(s=SLUG[n]))
    if n in ASN:
        f.append(ASS.format(n=n))
    return tuple(f) + extra


F = {
    "131": mc(
        "Antigamente, \"aromático\" queria dizer \"de cheiro agradável\". Com o tempo, viu-se que muitos desses compostos tinham uma **mesma unidade estrutural**, e a família passou a ser definida pela estrutura, não pelo cheiro. O texto mostra seis exemplos de óleos vegetais: benzaldeído, salicilato de metila, anetol, vanilina, eugenol e cinamaldeído.\n\nA pergunta: que característica estrutural é comum a essa família?",
        "Olhe as seis estruturas: todas têm um **hexágono com três ligações duplas alternadas**, o **anel benzênico**. É ele que define os compostos aromáticos (seus elétrons ficam espalhados pelo anel, o que dá estabilidade especial). Resposta **C**.",
        {"A": "Ramificações aparecem em várias moléculas orgânicas, aromáticas ou não; o benzaldeído, por exemplo, tem só um grupo ligado ao anel.",
         "B": "Todas têm insaturações (ligações duplas), mas qualquer alceno também tem. A característica específica da família é o **anel** com duplas alternadas.",
         "D": "Átomos de oxigênio aparecem por causa dos grupos funcionais (aldeído, éster, éter, fenol); o benzeno, aromático típico, não tem oxigênio.",
         "E": "Nenhuma das seis estruturas tem carbono ligado a quatro grupos diferentes (carbono assimétrico)."},
        "Procure o que **todas** as estruturas têm e que **define** a família. Aromático = **anel benzênico**.",
        [rec("obj22", "correta", "Curso Objetivo"), rec("agatha_qui22", "analise", "Projeto Agatha")],
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de Hidrocarbonetos", "Compostos aromáticos: o anel benzênico"),
         cl(QUI, "Compostos de Carbono", "Características gerais dos compostos orgânicos", "Aromas de óleos vegetais (vanilina, eugenol, cinamaldeído)")],
        "**Objetivo:** reconhecer o anel benzênico como característica dos compostos aromáticos.\n\n**O que facilita:** o hexágono aparece nas seis estruturas.\n\n**O que dificulta:** B (insaturações) é verdade para todas, mas não é a característica que define a família.\n\n**Dados do INEP:** H3 (confrontar interpretações científicas com as baseadas no senso comum); fácil.",
        "Traga cravo, canela, baunilha e erva-doce. Os alunos cheiram e depois identificam, nas estruturas, o anel comum e o grupo que muda. Discuta por que \"aromático\" na química não quer dizer cheiroso (o benzeno é tóxico).",
        "Aromatizantes sintéticos, como a vanilina produzida em laboratório, substituem extratos naturais caros; o rótulo de alimentos diferencia aroma \"natural\" e \"idêntico ao natural\".",
        recp("obj22", "agatha_qui22"),
        fontes(131, OBJ)),
    "132": mc(
        "O **Método Wolbachia**, usado pela Fiocruz no Brasil, solta mosquitos *Aedes aegypti* com a bactéria **Wolbachia**. Na Indonésia, isso reduziu em 77% os casos de dengue. A bactéria é passada de geração a geração pelo cruzamento e **reduz a carga viral** no mosquito. O texto destaca: bactéria e vírus vivem **dentro das células** e precisam de **recursos comuns**.\n\nA pergunta: em que consiste essa tecnologia?",
        "Se a bactéria e o vírus estão dentro das mesmas células do mosquito e **disputam os mesmos recursos**, a relação entre eles é de **competição**. Com a Wolbachia ocupando a célula, o vírus da dengue se multiplica menos, e o mosquito transmite menos. Resposta **D**.",
        {"A": "Predação seria a bactéria **comer** o vírus. O texto fala em disputa por recursos, não em uma destruindo a outra diretamente.",
         "B": "O método não esteriliza os mosquitos: eles se reproduzem e passam a bactéria aos filhotes. (Esterilização é outra técnica, a dos mosquitos irradiados ou transgênicos.)",
         "C": "A Wolbachia é uma bactéria que vive dentro das células; ela não altera o DNA do mosquito.",
         "E": "Não há inserção de material genético do vírus na bactéria; os dois só convivem nas células."},
        "Dois organismos que usam os **mesmos recursos** no mesmo lugar → **competição**.",
        [rec("desc132", "correta", "Descomplica"), rec("wolbachia_fiocruz", "analise"), rec("dengue", "dica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Competição entre Wolbachia e vírus da dengue no mosquito"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Controle biológico da dengue: Método Wolbachia")],
        "**Objetivo:** identificar a relação ecológica em que se baseia uma tecnologia de saúde.\n\n**O que facilita:** o texto diz \"recursos comuns\".\n\n**O que dificulta:** B e C misturam o método com outras técnicas de controle do mosquito (estéreis, transgênicos).\n\n**Dados do INEP:** H4 (avaliar propostas de intervenção no ambiente, considerando a qualidade da vida humana ou medidas de conservação, recuperação ou utilização sustentável da biodiversidade); mediana.",
        "Compare três estratégias contra o *Aedes*: Wolbachia (competição na célula), mosquitos estéreis (reduzir a população) e larvicidas (químico). Peça que os alunos avaliem vantagens e riscos de cada uma.",
        "O Método Wolbachia foi ampliado para várias cidades brasileiras, e a Fiocruz inaugurou em 2025 uma grande biofábrica de mosquitos com Wolbachia; a vacina da dengue do Butantan também foi aprovada.",
        recp("wolbachia_fiocruz", "dengue", "vacina_dengue"),
        fontes(132)),
    "133": mc(
        "Pesquisadores brasileiros modificaram geneticamente um *Trypanosoma cruzi* **não patogênico** (que não causa a doença de Chagas) para que ele produzisse também **moléculas típicas de células tumorais**. Ao combater o protozoário, o sistema imune aprende a reconhecer essas moléculas e passa a **destruir as células do tumor** que as têm.\n\nA pergunta: que mecanismo engana as defesas?",
        "As moléculas do tumor funcionam como **antígenos**: são o \"rosto\" que o sistema imune aprende a reconhecer. O protozoário modificado **apresenta esse antígeno específico** ao sistema imune junto com os seus próprios. Os linfócitos passam a reconhecê-lo e atacam qualquer célula que o tenha, inclusive as tumorais. É uma **resposta adaptativa a um antígeno específico**, o princípio das vacinas. Resposta **D**.",
        {"A": "Autoimunidade é o sistema imune atacar o próprio corpo **por erro**, sem controle. Aqui o ataque é dirigido de propósito a um alvo específico (o tumor).",
         "B": "Hipersensibilidade é uma reação exagerada (como alergia). O experimento busca uma resposta específica, não exagerada.",
         "C": "A resposta inata é genérica: não aprende a reconhecer moléculas específicas. Para atacar só as células com a molécula tumoral, é preciso a resposta específica (adaptativa).",
         "E": "Um processo anti-inflamatório **reduziria** a resposta imune, o contrário do que se quer."},
        "Vacina = mostrar ao sistema imune um **antígeno específico** para ele aprender a atacar tudo o que o carregar.",
        [rec("obj22", "correta", "Curso Objetivo"), rec("vacina", "analise"), rec("sistema_imune", "dica")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Antígenos e anticorpos", "Vacina antitumoral com T. cruzi modificado apresentando antígeno de tumor"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Neoplasias e a influência de fatores ambientais", "Imunoterapia contra o câncer")],
        "**Objetivo:** reconhecer o mecanismo de uma vacina: apresentação de antígeno específico.\n\n**O que facilita:** o texto descreve o raciocínio da vacina.\n\n**O que dificulta:** \"enganar as células de defesa\" pode sugerir autoimunidade (A).\n\n**Dados do INEP:** H2 (associar a solução de problemas de comunicação, transporte, saúde ou outro com o correspondente desenvolvimento científico e tecnológico); difícil.",
        "Faça um esquema de \"cartaz de procurado\": o protozoário modificado carrega o retrato (antígeno) do tumor; os linfócitos memorizam o retrato e passam a caçar quem o tiver. Compare com as vacinas comuns.",
        "Imunoterapias contra o câncer (vacinas terapêuticas e células CAR-T) avançam no Brasil; o SUS já começou a oferecer terapias celulares em centros de pesquisa.",
        recp("vacina", "sistema_imune"),
        fontes(133, OBJ)),
    "134": mc(
        "Um bloco de gelo cai de uma geleira. O som chega a um barco por dois caminhos: um detector **dentro da água (A)** e outro **no ar (B)**. Velocidade do som: **1 540 m/s na água** e **340 m/s no ar**. Os gráficos mostram o mesmo sinal: em A, o pico principal está em cerca de **220 s**; em B, em cerca de **232 s**.\n\nA pergunta: qual é a distância L entre o barco e a geleira?",
        "Os aparelhos foram ligados **antes** da queda, então os tempos absolutos (220 s e 232 s) não são os tempos de viagem. O que vale é a **diferença**: o som pelo ar chega **12 s depois**.\n\nt(ar) − t(água) = 12 → L/340 − L/1 540 = 12\n\nL × (1/340 − 1/1 540) = 12 → L × (1 200 ÷ 523 600) = 12 → L = 12 × 523 600 ÷ 1 200 ≈ **5 236 m**.\n\nO mais próximo é **5 240 m**. Resposta **D**.",
        {"A": "339 000 m ≈ 220 × 1 540: usa o tempo **absoluto** do gráfico como se fosse o tempo de viagem na água. Os detectores foram ligados antes da queda, então esse tempo não é o da viagem.",
         "B": "78 900 m ≈ 232 × 340: o mesmo erro, com o tempo absoluto do detector no ar.",
         "C": "14 400 m = 12 × 1 200: multiplica a diferença de tempo pela **diferença das velocidades** (1 540 − 340). Velocidades não se subtraem assim nesse problema.",
         "E": "100 = 1 200 ÷ 12: divide a diferença das velocidades pela diferença de tempo, conta sem sentido físico."},
        "Quando o instante de partida é desconhecido, use a **diferença** entre as chegadas: L/v₁ − L/v₂ = Δt.",
        [rec("desc134", "correta", "Descomplica"), rec("ass134", "analise", "Plataforma Assaad"), rec("agatha_acust", "dica", "Projeto Agatha")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação", "Som na água e no ar: diferença de tempo de chegada"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Distância a partir de dois tempos de percurso")],
        "**Objetivo:** usar a diferença de tempo entre dois meios para calcular a distância.\n\n**O que facilita:** os picos do sinal estão em linhas de grade (220 e 232 s).\n\n**O que dificulta:** perceber que os tempos absolutos não são tempos de viagem (A e B, conferidos) e montar a equação com dois tempos.\n\n**Dados do INEP:** H1 (reconhecer características ou propriedades de fenômenos ondulatórios ou oscilatórios).",
        "Relacione com o relâmpago e o trovão: conte os segundos entre o clarão e o som e divida por 3 para ter a distância em km. Depois mostre que, aqui, os dois \"sinais\" são sons em meios diferentes, mas a ideia é a mesma.",
        "O desprendimento de blocos de gelo das geleiras, que tem aumentado com o aquecimento global, é monitorado também por sensores acústicos submarinos (hidrofones).",
        recp("desc134", "agatha_acust", "todamat_som"),
        fontes(134, OBJ)),
    "135": mc(
        "Em 2002, um mecânico de Uberaba (MG) inventou a **\"luz engarrafada\"**: uma garrafa PET com água (e um pouco de cloro) encaixada num furo do telhado. Durante o dia, ela ilumina o cômodo. O furo é muito maior que o comprimento de onda da luz.\n\nA pergunta: que fenômeno óptico explica o funcionamento?",
        "A luz do Sol chega à parte de fora da garrafa e **passa do ar para a água**, mudando de direção: isso é **refração**. Dentro da garrafa, a luz é desviada e sai pela parte de baixo **espalhada em várias direções**, iluminando o cômodo como uma lâmpada, em vez de formar só um feixe estreito como um furo aberto. Resposta **E**.",
        {"A": "Difração só é importante quando a abertura é comparável ao comprimento de onda; o enunciado diz que o furo é **muito maior**, justamente para descartar isso.",
         "B": "Se a água absorvesse a luz, a garrafa **escureceria** o cômodo. O cloro serve só para evitar algas, que deixariam a água turva.",
         "C": "Polarização é a orientação da vibração da luz; não muda a quantidade nem a direção da luz que entra.",
         "D": "Parte da luz é refletida nas paredes da garrafa, mas o que faz a luz entrar e se espalhar pelo cômodo é a passagem pela água, com mudança de direção."},
        "Luz mudando de direção ao **passar de um meio para outro** (ar → água → ar) = **refração**.",
        [rec("desc135", "correta", "Descomplica"), rec("agatha_fis22", "analise", "Projeto Agatha")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Reflexão e refração", "Refração da luz na garrafa PET com água (luz engarrafada)"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Difração desprezível em aberturas grandes")],
        "**Objetivo:** identificar o fenômeno óptico numa tecnologia social simples.\n\n**O que facilita:** água é exemplo clássico de meio que refrata a luz.\n\n**O que dificulta:** reflexão (D) também acontece; e a frase sobre o comprimento de onda pode confundir quem não sabe que ela descarta a difração.\n\n**Dados do INEP:** H1 (reconhecer características ou propriedades de fenômenos ondulatórios ou oscilatórios); mediana.",
        "Monte uma \"luz engarrafada\" numa caixa de papelão escura com um furo no topo: compare o cômodo com o furo aberto, com garrafa vazia e com garrafa cheia de água. Os alunos descrevem a diferença no espalhamento da luz.",
        "A ideia de Alfredo Moser foi espalhada pelo projeto Litro de Luz e usada em milhões de casas em comunidades sem energia elétrica pelo mundo.",
        recp("desc135", "agatha_fis22"),
        fontes(135)),
    "136": mc(
        "Uma máquina tem um pistão cuja velocidade depende da temperatura: **V = T² − 4**. A máquina falha quando **V = 0**. O gráfico mostra T (em °C) durante 10 horas: começa perto de 3, sobe a 4, desce cruzando 2 e 0, encosta em −2, sobe até 0, encosta em −2, sobe até 0, encosta em −2, sobe cruzando 0 e 2 e termina perto de 3.\n\nA pergunta: quantas vezes a velocidade se anulou?",
        "**1. Quando V = 0:** T² − 4 = 0 → T² = 4 → **T = 2 ou T = −2**.\n\n**2. Conte no gráfico os instantes em que T vale 2 ou −2:**\n- T = 2: na descida (1) e na subida final (2) → **2 vezes**;\n- T = −2: nos três vales que encostam na linha −2 → **3 vezes**.\n\nTotal: **5 vezes**. Resposta **E**.",
        {"A": "1 não corresponde a nenhuma contagem que identificamos: há pelo menos dois instantes só com T = 2.",
         "B": "2 conta só **T = 2**, esquecendo a raiz negativa T = −2.",
         "C": "3 conta só **T = −2** (os três vales), esquecendo T = 2.",
         "D": "4 é o número de vezes em que **T = 0** (dois cruzamentos e dois picos que encostam no zero): confunde velocidade nula com temperatura nula."},
        "Equação do tipo x² = 4 tem **duas** raízes: +2 e −2. Conte as duas no gráfico, incluindo os pontos em que a curva só **encosta** na linha.",
        [rec("desc136", "correta", "Descomplica"), rec("elite22", "analise", "Elite")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Raízes de T² − 4 = 0 (T = ±2)"),
         cl(MAT, ALG, "gráficos e funções", "Contar no gráfico os instantes em que a função atinge um valor")],
        "**Objetivo:** resolver uma equação do 2º grau e interpretar as raízes num gráfico.\n\n**O que facilita:** as linhas tracejadas em 2 e −2 estão desenhadas.\n\n**O que dificulta:** esquecer a raiz negativa (B) ou não contar os pontos em que a curva só encosta em −2. A questão teve dificuldade alta.\n\n**Dados do INEP:** H25 (resolver problema com dados apresentados em tabelas ou gráficos); difícil.",
        "Projete o gráfico e peça aos alunos que tracem as retas T = 2 e T = −2 com régua e marquem cada encontro. Discuta: tocar a linha (sem cruzar) também conta?",
        "Sensores de temperatura em máquinas industriais alimentam sistemas que disparam alarmes quando uma grandeza atinge um valor crítico, como no exemplo do pistão.",
        recp("desc136", "elite22"),
        fontes(136, ELITE)),
    "137": mc(
        "Na World Series de beisebol, dois times jogam até que um complete **4 vitórias** (no máximo 7 jogos). Em cada jogo, cada time tem chance **1/2** de vencer.\n\nA pergunta: qual é a probabilidade de o campeão ser o time que **venceu o primeiro jogo**?",
        "Depois do 1º jogo, o time A já tem 1 vitória e precisa de **mais 3** antes que B faça 4.\n\n**Truque:** imagine que os 6 jogos restantes sempre são disputados (os jogos \"a mais\" não mudam quem chegou primeiro a 4). A é campeão se ganhar **3 ou mais** desses 6:\n\nC(6,3) + C(6,4) + C(6,5) + C(6,6) = 20 + 15 + 6 + 1 = **42** casos em 2⁶ = **64**.\n\nProbabilidade = **42/64**. Resposta **C**.\n\n(Por casos, somando quando a série termina: em 4 jogos, 8/64; em 5, 12/64; em 6, 12/64; em 7, 10/64; total 42/64.)",
        {"A": "35/64 ≈ 55%: menor que o valor correto. Não identificamos um erro comum que leve exatamente a esse valor.",
         "B": "40/64 = 62,5%: próximo do correto, mas não identificamos uma contagem comum que dê exatamente 40 casos.",
         "D": "44/64: sairia de contar 12/64 também para a série terminar em 7 jogos (8 + 12 + 12 + 12); na verdade, o caso de 7 jogos tem 10/64 (C(5,2) = 10 sequências). Não confirmamos que seja esse o erro pretendido.",
         "E": "52/64 ≈ 81% é alto demais: com apenas uma vitória de vantagem numa série de até 7 jogos, a chance não chega a tanto. Não identificamos o cálculo que leva a esse valor."},
        "Em séries \"melhor de N\", é mais fácil imaginar que **todos os jogos** acontecem e contar em quantos o time faz o número de vitórias necessário.",
        [rec("desc137", "correta", "Descomplica"), rec("ass137", "analise", "Plataforma Assaad"), rec("pe137", "dica", "Prepara Enem / Sistema Poliedro"), rec("agatha_prob", "D", "Projeto Agatha")],
        [cl(MAT, EST, "noções de probabilidade", "Probabilidade condicional numa série melhor de sete"),
         cl(MAT, NUM, "princípios de contagem", "Combinações C(6,k) para contar sequências de vitórias")],
        "**Objetivo:** calcular a probabilidade de vencer uma série dado que se venceu o primeiro jogo.\n\n**O que facilita:** com p = 1/2, todas as sequências têm a mesma chance.\n\n**O que dificulta:** as séries têm tamanhos diferentes (4 a 7 jogos), e somar os casos exige cuidado. A questão foi a mais difícil da prova pela escala do INEP.\n\n**Dados do INEP:** H28 (resolver situação-problema que envolva conhecimentos de estatística e probabilidade); classificada como \"impossível\" na escala de dificuldade.",
        "Simule com moedas: em duplas, um aluno começa com 1 vitória e jogam a moeda até alguém fazer 4. Junte os resultados da turma e compare a frequência com 42/64 ≈ 66%. Depois mostre o truque de \"jogar os 7 jogos\".",
        "Análises estatísticas de esportes calculam probabilidades de título em tempo real, inclusive em séries melhor de sete da NBA e da MLB; ganhar o jogo 1 aumenta a chance, mas está longe de garantir o título.",
        recp("agatha_prob", "ass137"),
        fontes(137)),
    "138": mc(
        "Um gráfico de barras mostra **receitas** e **despesas** (em milhões de reais) de uma empresa, mês a mês. Há **lucro** quando receita − despesa é positiva e **prejuízo** quando é negativa.\n\nA pergunta: qual é a **mediana dos lucros** do ano?",
        "**1. Diferença em cada mês** (receita − despesa):\nJan 6−3 = 3; Fev 4−5 = −1; Mar 3−2 = 1; Abr 5−6 = −1; Mai 6−1 = 5; Jun 5−2 = 3; Jul 6−4 = 2; Ago 2−4 = −2; Set 7−3 = 4; Out 2−4 = −2; Nov 8−7 = 1; Dez 6−2 = 4.\n\n**2. Só os lucros (positivos):** 3, 1, 5, 3, 2, 4, 1, 4 → em ordem: 1, 1, 2, **3, 3**, 4, 4, 5.\n\n**3. Mediana** (8 valores, média dos dois do meio): (3 + 3) ÷ 2 = **3,0**. Resposta **D**.",
        {"A": "1,5 é a mediana dos **12 meses**, incluindo os prejuízos como números negativos: (1 + 2) ÷ 2. A pergunta é sobre os lucros.",
         "B": "2,0 é a mediana dos 12 meses tomando os prejuízos como se fossem positivos (valores absolutos): (2 + 2) ÷ 2.",
         "C": "2,9 é a **média** dos lucros (23 ÷ 8 ≈ 2,9), não a mediana.",
         "E": "5,5 é a mediana das **receitas** (5 e 6 no meio), sem descontar as despesas."},
        "Mediana: **ordene** os valores e pegue o do meio (ou a média dos dois do meio). Antes, filtre só o que a pergunta pede (aqui, os lucros).",
        [rec("pe138", "correta", "Prepara Enem / Sistema Poliedro"), rec("elite22", "analise", "Elite")],
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Mediana dos lucros mensais"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de barras duplas (receita × despesa)")],
        "**Objetivo:** calcular a mediana de um subconjunto de dados obtido de um gráfico.\n\n**O que facilita:** as barras estão em valores inteiros.\n\n**O que dificulta:** cada etapa tem uma armadilha com alternativa própria (incluir prejuízos, usar módulo, usar média, usar receita); todas conferidas.\n\n**Dados do INEP:** H27 (calcular medidas de tendência central ou de dispersão de um conjunto de dados); difícil.",
        "Peça que os alunos montem uma tabela mês, receita, despesa, diferença. Depois calcule com eles média e mediana dos lucros e discuta por que as duas são diferentes.",
        "Relatórios financeiros de empresas e governos usam médias e medianas; a mediana é preferida quando há valores muito altos ou muito baixos que distorcem a média.",
        recp("pe138", "elite22"),
        fontes(138, ELITE)),
    "139": mc(
        "Na planta da cozinha, em **escala 1 : 50**, o espaço da geladeira tem **3,8 cm de altura** e **1,6 cm de largura**. O fabricante pede pelo menos **10 cm de folga** em cima e **dos dois lados**.\n\nA pergunta: quais são a altura e a largura máximas da geladeira, em metros?",
        "**1. Medidas reais do espaço:** 3,8 × 50 = **190 cm**; 1,6 × 50 = **80 cm**.\n\n**2. Altura:** só há folga **em cima**: 190 − 10 = **180 cm = 1,80 m**.\n\n**3. Largura:** há folga dos **dois lados**: 80 − 10 − 10 = **60 cm = 0,60 m**.\n\nResposta **A**.",
        {"B": "0,70 m desconta a folga de **um lado só** (80 − 10). O texto pede folga nas laterais, ou seja, dos dois lados.",
         "C": "1,90 e 0,80 são as medidas do **espaço** inteiro, sem nenhuma folga.",
         "D": "2,00 e 0,90 **somam** 10 cm ao espaço, em vez de subtrair: a geladeira ficaria maior que o lugar.",
         "E": "2,00 e 1,00 somam a folga (10 em cima e 20 nos lados) em vez de subtrair."},
        "Escala 1 : 50 → multiplique por 50. Folga é espaço **livre**: **subtraia**, e conte **quantos lados** têm folga.",
        [rec("pe139", "correta", "Prepara Enem / Sistema Poliedro"), rec("elite22", "analise", "Elite")],
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Escala 1:50 em planta de cozinha"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Descontar folgas em cima e nas duas laterais")],
        "**Objetivo:** converter medidas de planta pela escala e aplicar restrições de espaço.\n\n**O que facilita:** a conta da escala é simples.\n\n**O que dificulta:** a folga lateral vale para os **dois lados**, detalhe que leva a B; a questão teve dificuldade alta para um conteúdo básico.\n\n**Dados do INEP:** H11 (utilizar a noção de escalas na leitura de representação de situação do cotidiano); difícil.",
        "Peça aos alunos que desenhem em escala 1 : 50 a planta da sala de aula e um móvel, com as folgas. Depois meçam o móvel real e confiram.",
        "Projetos de reforma e de cozinhas planejadas são feitos em escala; manuais de eletrodomésticos indicam distâncias mínimas para ventilação e segurança.",
        recp("pe139", "elite22"),
        fontes(139, ELITE)),
    "140": mc(
        "Um torneio tem **32 equipes** em **8 grupos de 4**: cada equipe joga uma vez contra cada outra do grupo. Os dois primeiros de cada grupo vão às oitavas; depois quartas, semifinais e final. Cada equipe precisa de **pelo menos 3 dias de descanso** entre dois jogos (jogou domingo, só joga de novo a partir de quinta).\n\nA pergunta: qual é o número **mínimo** de dias do torneio?",
        "**1. Quantos jogos faz o campeão:** 3 na fase de grupos + oitavas + quartas + semifinal + final = **7 jogos**.\n\n**2. Intervalo mínimo:** jogo num dia + 3 dias de descanso → o próximo jogo é **4 dias depois**.\n\n**3. Dias:** os jogos de cada rodada podem ser no mesmo dia. Jogos nos dias 1, 5, 9, 13, 17, 21 e **25**. Entre 7 jogos há 6 intervalos de 4 dias: 6 × 4 + 1 = **25 dias**. Resposta **B**.",
        {"A": "22 = 7 × 3 + 1: conta só os 3 dias de descanso de cada rodada mais um dia, esquecendo os dias dos próprios jogos.",
         "C": "28 = 7 × 4: conta 4 dias para cada um dos 7 jogos, mas depois da final não há descanso; são só 6 intervalos.",
         "D": "48 é o número de **jogos da fase de grupos** (8 grupos × 6 jogos), como se houvesse um jogo por dia. Jogos de equipes diferentes podem acontecer no mesmo dia.",
         "E": "64 é o dobro do número de equipes; não corresponde ao total de jogos (63) nem a uma contagem de dias que identificamos."},
        "Ache o caminho do **campeão** (quantos jogos ele faz) e conte os **intervalos** entre os jogos, não os jogos.",
        [rec("desc140", "correta", "Descomplica"), rec("ass140", "C", "Plataforma Assaad"), rec("agatha_expr", "dica", "Projeto Agatha")],
        [cl(MAT, NUM, "sequências e progressões", "Dias dos jogos em progressão aritmética de razão 4"),
         cl(MAT, NUM, "princípios de contagem", "Número de jogos do campeão e intervalos entre eles")],
        "**Objetivo:** modelar um calendário com intervalos mínimos.\n\n**O que facilita:** o exemplo do domingo-quinta define o intervalo de 4 dias.\n\n**O que dificulta:** perceber que vários jogos acontecem no mesmo dia e que se contam **intervalos** (6), não jogos (7). Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H3 (resolver situação-problema envolvendo conhecimentos numéricos); dificílima.",
        "Monte com a turma o calendário num quadro de dias, marcando as rodadas. Depois proponha variações: e se o descanso fosse de 2 dias? E se fossem 16 grupos?",
        "Calendários de Copas do Mundo e de campeonatos nacionais respeitam intervalos mínimos entre jogos; sindicatos de atletas pedem mais descanso por causa do excesso de partidas.",
        recp("desc140", "agatha_expr"),
        fontes(140)),
}

salvar(PROVA, F)

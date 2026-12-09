#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 111 a 120.

Resoluções publicadas de cada questão vistas em buscas (WebSearch, dez. 2026); a resposta foi refeita antes de gravar.
A Q113 já tinha a página do Descomplica (apareceu nos resultados da busca feita para a Q106) e não foi alterada.
"""
from base import cl, mc, rec, recp, salvar
from r2017reg_D2_comum import BIO, FIS, QUI, PROVA, DESC_IDX, GERAL, SO_TITULO, chaves, desc, fontes, inep, FONTE, recs_pub, ass, link

# Resoluções publicadas vistas nas buscas (WebSearch, dez. 2026; endereços copiados dos resultados)
desc(111, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/os-botos-cinza-sotalia-guianensis-mamiferos-da-familia-dos-golfinhos-sao-excelentes-indicadores/")
link(111, "ag111", "ENEM 2017: botos-cinza e biomagnificação do mercúrio (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-3/04-enem-2017-os-botos-cinza-sotalia-guianensis-mamiferos-da-familia-dos-golfinhos-sao-excelentes-indicadores.php")
link(111, "pz111", "ENEM 2017: botos-cinza como indicadores de poluição (Profez)",
     "https://profez.com.br/questoes-enem/2017/biologia/os-botoscinza-sotalia-guianensis-mamiferos-da-familia-dos-golfinhos-sao-excelentes-indicadores-da-poluicao-das-2")
desc(112, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/o-trombone-de-quincke-e-um-dispositivo-experimental-utilizado-para-demonstrar-o-fenomeno-da-interfer/")
link(112, "ag112", "ENEM 2017: trombone de Quincke e interferência (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/acustica/02-enem-2017-o-trombone-de-quincke-e-um-dispositivo-experimental-utilizado-para-demonstrar-o-fenomeno-da.php")
desc(114, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/o-biodiesel-e-um-biocombustivel-obtido-partir-de-fontes-renovaveis-que-surgiu-como-alternativa-ao/")
desc(115, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/centrifugas-sao-equipamentos-utilizados-em-laboratorios-clinicas-e-industrias-seu-funcionamento/")
ass(115, "https://plataformaassaad.com.br/questao-115-caderno-azul-do-enem-2017-dia-2/")
link(115, "ag115", "ENEM 2017: centrífugas e diferença de densidade (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/quimica/separacao-de-misturas/02-enem-2017-as-centrifugas-sao-equipamentos-utilizados-em-laboratorios-clinicas-e-industrias-seu.php")
desc(116, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/visando-explicar-uma-das-propriedades-da-membrana-plasmatica-fusionou-se-uma-celular-de-camundongo/")
ass(116, "https://plataformaassaad.com.br/questao-116-caderno-azul-do-enem-2017-dia-2/")
link(116, "pz116", "ENEM 2017: fusão de células e mosaico fluido (Profez)",
     "https://profez.com.br/questoes-enem/2017/biologia/visando-explicar-uma-das-propriedades-da-membrana-plasmatica-fusionouse-uma-celula-de-camundongo-com-uma")
desc(117, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/distrofia-muscular-duchenne-dmd-e-uma-doenca-causada-por-uma-mutacao-em-um-gene-localizado-no-cr/")
link(117, "ag117", "ENEM 2017: distrofia de Duchenne em gêmeas e inativação do X (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/genetica-1/15-enem-2017-a-distrofia-muscular-duchenne-dmd-e-uma-doenca-causada-por-uma-mutacao-em-um-gene-localizado-no.php")
link(117, "pz117", "ENEM 2017: distrofia muscular de Duchenne (Profez)",
     "https://profez.com.br/questoes-enem/2017/biologia/a-distrofia-muscular-duchenne-dmd-e-uma-doenca-causada-por-uma-mutacao-em-um-gene-2")
desc(118, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/para-se-adequar-normas-ambientais-atuais-construtoras-precisam-prever-em-suas-obras-questao/")
desc(119, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/diversos-produtos-naturais-podem-ser-obtidos-de-plantas-por-processo-de-extracao-o-lapachol-e-da-cl/")
link(119, "ag119", "ENEM 2017: extração do lapachol com base (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/quimica/ph/01-enem-2017-diversos-produtos-naturais-podem-ser-obtidos-de-plantas-por-processo-de-extracao-o-lapachol-e-da.php")
desc(120, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/alguns-tipos-de-dessalinizadores-usam-o-processo-de-osmose-reversa-para-obtencao-de-agua-potavel-p/")
link(120, "ag120", "ENEM 2017: osmose reversa em dessalinizadores (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/citologia-1/22-enem-2017-alguns-tipos-de-dessalinizadores-usam-o-processo-de-osmose-reversa-para-obtencao-de-agua-potavel-a.php")

# Página do Descomplica da Q113: apareceu nos resultados da busca feita para a Q106
desc(113, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/farinha-de-linhaca-dourada-e-um-produto-natural-que-oferece-grandes-beneficios-para-o-nosso/")


def recs(n, trecho_obj="correta"):
    """Recursos do estudante: página própria (se houver), prova resolvida do Objetivo e índice do Descomplica."""
    r = [rec(k, "correta", "Descomplica") for k in chaves(n)]
    r.append(rec("obj17", "analise" if r else trecho_obj, "Curso Objetivo"))
    r.append(rec("desc17", "dica", "Descomplica"))
    return r


F = {
    "111": mc(
        "Os **botos-cinza** vivem cerca de 30 anos na mesma região e acumulam **mais mercúrio** no corpo do que outros animais da sua cadeia alimentar; por isso servem de indicadores de poluição.\n\nA pergunta: por que acumulam mais?",
        "O mercúrio não é eliminado com facilidade: fica guardado nos tecidos (**bioacumulação**). Cada nível da cadeia come muitos organismos do nível anterior e acumula o mercúrio de todos eles; a concentração **aumenta a cada nível** (**biomagnificação**).\n\nO boto come peixes, que comeram peixes menores, que comeram plâncton: ele está no **topo da cadeia**, onde a concentração é maior. Resposta **E**.\n\nConferência pelo outro lado: se o boto fosse herbívoro (A) ou detritívoro (B), estaria na base da cadeia e acumularia **menos** que os predadores.",
        {"A": "Botos não são herbívoros: comem peixes e lulas. E herbívoros, por estarem no início da cadeia, acumulam **menos** mercúrio.",
         "B": "Detritívoros se alimentam de restos orgânicos; não é o caso do boto, que é predador.",
         "C": "O tamanho do corpo não explica a concentração (que é por massa); o que pesa é a posição na cadeia e o tempo de vida.",
         "D": "A velocidade da digestão não determina o acúmulo; o mercúrio se acumula porque não é eliminado, e se concentra a cada nível trófico."},
        "Substância que **não é eliminada** se concentra a cada nível da cadeia: quem está **no topo** acumula mais (biomagnificação).",
        recs_pub(111),
        [cl(BIO, "Ecologia e ciências ambientais", "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Biomagnificação do mercúrio"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Bioindicadores de poluição marinha")],
        "**Objetivo:** explicar a biomagnificação pela posição na cadeia alimentar.\n\n**O que facilita:** o texto diz que o boto acumula mais que outros animais da sua cadeia.\n\n**O que dificulta:** C (\"grande porte\") parece intuitivo.\n\n" + FONTE + "\n\n" + inep(111),
        "Monte uma cadeia alimentar com números: 1 000 g de plâncton com 0,01 mg de Hg → peixe pequeno → peixe grande → boto, e calcule a concentração em cada nível.",
        "O consumo de peixes predadores contaminados por mercúrio do garimpo é um problema de saúde em comunidades da Amazônia, como os Yanomami e Munduruku.",
        recp(*chaves(111), "obj17"),
        fontes(111, DESC_IDX)),
    "112": mc(
        "No **trombone de Quincke**, o som entra em A, divide-se pelos caminhos ADC e AEC e se junta em C. Com caminhos iguais, o som em C é intenso. Alonga-se o ramo ADC até que o som em C fique **praticamente nulo** pela primeira vez; na figura, o lado de D mede **40 cm** de largura e o lado de E, **30 cm**. A velocidade do som no tubo é **320 m/s**.\n\nA pergunta: qual a frequência do som?",
        "1. Diferença de caminho: o ramo ADC tem 40 − 30 = 10 cm a mais **na ida** e 10 cm a mais **na volta** (a parte deslocável tem dois tubos): Δ = **20 cm**.\n2. O som some pela **primeira vez** quando as ondas chegam em oposição de fase (interferência destrutiva): Δ = **λ/2** → λ = 40 cm = 0,40 m.\n3. f = v/λ = 320 ÷ 0,40 = **800 Hz**.\n\nConferência: com Δ = 20 cm e f = 800 Hz, o atraso entre as ondas é 0,20/320 = 0,625 ms, metade do período (1/800 = 1,25 ms): oposição de fase. Resposta **C**.",
        {"A": "3 200 Hz sai de λ = 10 cm, usando a diferença 40 − 30 como se fosse o comprimento de onda inteiro (esquece a ida e a volta e o meio comprimento de onda).",
         "B": "1 600 Hz sai de λ = 20 cm: usa Δ = λ, que é a condição de interferência **construtiva** (som forte), não de silêncio.",
         "D": "640 Hz corresponde a λ = 50 cm; não identificamos uma leitura da figura que leve a esse valor.",
         "E": "400 Hz sai de λ = 80 cm, tomando o 40 cm (largura do ramo D) como se fosse meio comprimento de onda."},
        "Diferença de caminho = 2 × (40 − 30). Primeiro silêncio = **meio** comprimento de onda de diferença. Depois use v = λ·f.",
        recs_pub(112),
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Interferência destrutiva de ondas sonoras"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e comprimento de onda", "v = λ·f")],
        "**Objetivo:** usar a condição de interferência destrutiva para obter λ e a frequência.\n\n**O que facilita:** números redondos (Δ = 20 cm, λ = 40 cm).\n\n**O que dificulta:** perceber que o deslocamento conta duas vezes (ida e volta) e que o primeiro silêncio é Δ = λ/2. Valores dos distratores conferidos em Python; para D não há erro identificado.\n\n" + FONTE + "\n\n" + inep(112),
        "Com dois alto-falantes ligados ao mesmo gerador de tom (há aplicativos de celular), ande pela sala e encontre os pontos de silêncio.",
        "Fones com cancelamento de ruído usam interferência destrutiva: geram uma onda oposta ao ruído externo.",
        recp(*chaves(112), "obj17"),
        fontes(112, DESC_IDX)),
    "113": mc(
        "A farinha de **linhaça** tem **óleo** (substâncias lipossolúveis de massa molecular alta), fibras e celulose insolúveis em água, vitaminas lipossolúveis e sais minerais hidrossolúveis. O esquema: adiciona-se **éter**, filtra-se (Resíduo 1 e extrato etéreo); o **extrato etéreo** é destilado (Destilado 1 e **Resíduo 4**). O Resíduo 1 recebe **água**, é filtrado (Resíduo 2 e extrato aquoso), e o extrato aquoso é destilado (Destilado 2 e Resíduo 3).\n\nA pergunta: em qual fração fica o óleo?",
        "1. O óleo é **lipossolúvel** (apolar): dissolve-se no **éter** e vai para o **extrato etéreo**.\n2. Na destilação do extrato etéreo, sai o que ferve mais fácil: o **éter** (muito volátil) vai para o **Destilado 1**.\n3. O óleo, de massa molecular alta e pouco volátil, **fica para trás** no **Resíduo 4**.\n\nConferência pelo outro ramo: a água leva os sais minerais (Resíduo 3 após destilar a água, que vira o Destilado 2) e o que não se dissolve em nada (fibras, celulose) fica no Resíduo 2. Resposta **E**.",
        {"A": "O Destilado 1 é o **éter** recuperado: é o líquido volátil que evapora na destilação.",
         "B": "O Destilado 2 é a **água** evaporada do extrato aquoso.",
         "C": "O Resíduo 2 contém o que não se dissolve nem em éter nem em água: **fibras e celulose**.",
         "D": "O Resíduo 3 contém o que se dissolveu na água: os **sais minerais** hidrossolúveis."},
        "Siga o óleo: ele se dissolve no **éter**; na destilação o éter (volátil) sai, e o óleo **fica** no resíduo.",
        recs(113),
        [cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Extração com solvente, filtração e destilação"),
         cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Solubilidade de óleos em solvente apolar")],
        "**Objetivo:** acompanhar um fluxograma de separação usando solubilidade e volatilidade.\n\n**O que facilita:** o texto informa quais componentes são lipossolúveis e hidrossolúveis.\n\n**O que dificulta:** confundir o que **sai** na destilação (o solvente) com o que **fica** (o soluto pouco volátil).\n\n" + SO_TITULO + "\n\n" + inep(113),
        "Peça aos alunos que completem o fluxograma escrevendo o conteúdo de cada fração (éter, óleo, água, sais, fibras).",
        "A extração de óleos vegetais em escala industrial usa hexano como solvente, recuperado por destilação, como o éter da questão.",
        recp(*chaves(113), *GERAL),
        fontes(113, DESC_IDX)),
    "114": mc(
        "O **biodiesel** é obtido pela reação de **triglicerídeos** (óleos e gorduras) com **metanol**, com catalisador (transesterificação). A equação mostra os produtos: três moléculas do tipo **CH₃–O–CO–R** e o glicerol (com três –OH).\n\nA pergunta: qual a função química do biodiesel?",
        "O biodiesel é CH₃–O–C(=O)–R: um carbono ligado a um **O por dupla ligação** e a **outro O** que está ligado a um grupo carbônico (CH₃). Esse grupo –COO– entre dois carbonos é o grupo **éster** (aqui, ésteres metílicos de ácidos graxos).\n\nConferência: a reação é uma **transesterificação**: um éster (o triglicerídeo) troca o álcool (glicerol) por outro (metanol) e continua éster. Resposta **B**.",
        {"A": "Éter tem um O **entre dois carbonos** (C–O–C) **sem** a carbonila C=O; no biodiesel há a carbonila ao lado do O.",
         "C": "Álcool (–OH ligado a carbono saturado) é o **glicerol**, o outro produto da reação, não o biodiesel.",
         "D": "Cetona tem C=O entre **dois carbonos**; no biodiesel o carbono da carbonila está ligado a um oxigênio.",
         "E": "Ácido carboxílico seria –COOH (com H no oxigênio); no biodiesel o H foi substituído por CH₃."},
        "Procure no produto o grupo **–COO–** ligado a carbonos dos dois lados: é **éster**.",
        recs_pub(114),
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Éster no biodiesel"),
         cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Transesterificação de óleos")],
        "**Objetivo:** reconhecer a função éster na estrutura do biodiesel.\n\n**O que facilita:** a fórmula está desenhada na equação.\n\n**O que dificulta:** confundir éster com éter (nomes parecidos) e com o glicerol, que também é produto.\n\n" + FONTE + "\n\n" + inep(114),
        "Monte um quadro com as funções oxigenadas (álcool, éter, aldeído, cetona, ácido, éster) e peça aos alunos para circular o grupo funcional em moléculas do cotidiano.",
        "No Brasil, o diesel vendido nos postos tem uma porcentagem obrigatória de biodiesel (mistura B), elevada gradualmente pela legislação; o glicerol é aproveitado em cosméticos.",
        recp(*chaves(114), "obj17"),
        fontes(114, DESC_IDX)),
    "115": mc(
        "Uma **centrífuga** gira um recipiente rapidamente para separar **sólidos em suspensão** de líquidos, ou líquidos misturados.\n\nA pergunta: a separação ocorre em função de quê?",
        "No referencial do tubo que gira, tudo sente um \"peso aumentado\" para fora (aceleração centrífuga). Como na decantação comum, o material **mais denso** vai para o fundo (para fora) e o **menos denso** fica mais perto do eixo; a centrífuga só torna isso muito mais rápido.\n\nConferência: o sangue centrifugado separa hemácias (mais densas, no fundo) do plasma (menos denso, em cima). A separação depende das **diferentes densidades**. Resposta **A**.",
        {"B": "Todos os materiais do mesmo tubo começam no mesmo raio; a diferença de raio é **resultado** da separação, não sua causa.",
         "C": "Tudo o que está no tubo gira com a **mesma** velocidade angular do rotor.",
         "D": "A quantidade de cada componente muda a altura de cada camada, mas não quem vai para o fundo.",
         "E": "Coesão molecular não é o critério; dois líquidos imiscíveis ou um sólido em suspensão se separam por densidade."},
        "A centrífuga é uma **decantação acelerada**: o que vai para o fundo na decantação comum?",
        recs_pub(115),
        [cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Centrifugação"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Noção de força centrípeta e sua quantificação", "Aceleração centrífuga e separação por densidade")],
        "**Objetivo:** identificar a propriedade que fundamenta a centrifugação.\n\n**O que facilita:** é a mesma lógica da decantação.\n\n**O que dificulta:** B e C usam termos do movimento circular que parecem técnicos.\n\n" + FONTE + "\n\n" + inep(115),
        "Mostre a separação de uma mistura de água e areia fina parada e girando num pote preso a um barbante (com cuidado) e compare os tempos.",
        "Centrífugas separam o plasma do sangue em hemocentros, a nata do leite em laticínios e enriquecem urânio (gases de densidades levemente diferentes).",
        recp(*chaves(115), "obj17"),
        fontes(115, DESC_IDX)),
    "116": mc(
        "Fundiram-se uma célula de **camundongo** e uma **humana**. Dois anticorpos fluorescentes de cores diferentes marcaram as proteínas de membrana de cada espécie. Na **etapa 3** (tempo 0) as proteínas de cada espécie estão em **metades separadas** da membrana; na **etapa 4** (40 min a 37 °C) estão **misturadas** por toda a membrana.\n\nA pergunta: por que houve essa mudança?",
        "A membrana plasmática segue o **modelo do mosaico fluido**: uma bicamada de fosfolipídios em que muitas proteínas **se deslocam lateralmente**, como peças flutuando.\n\nEm 40 minutos, sem nenhuma ação externa além da temperatura do corpo, as proteínas das duas espécies se espalharam e se misturaram. Elas se **movimentam livremente no plano da bicamada**. Resposta **A**.\n\nConferência: em temperatura baixa esse experimento (de Frye e Edidin, 1970) mostra pouca mistura, o que indica que é a fluidez da membrana que permite o movimento.",
        {"B": "Se ficassem confinadas, a etapa 4 seria igual à 3, com metades separadas; o experimento mostra o contrário.",
         "C": "O experimento acompanha as **proteínas**; nada nele indica que elas empurram os fosfolipídios.",
         "D": "Os anticorpos só **marcam** as proteínas (para que fiquem visíveis); eles não causam o movimento.",
         "E": "Se os anticorpos bloqueassem as proteínas, elas não se misturariam."},
        "Compare as etapas 3 e 4: as cores começam separadas e terminam misturadas. O que isso diz sobre a membrana?",
        recs_pub(116),
        [cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Modelo do mosaico fluido")],
        "**Objetivo:** interpretar um experimento clássico que sustenta o modelo do mosaico fluido.\n\n**O que facilita:** a figura mostra claramente a mistura das proteínas.\n\n**O que dificulta:** D e E atribuem o efeito aos anticorpos, que são só marcadores.\n\n" + FONTE + "\n\n" + inep(116),
        "Represente a membrana com bolinhas de isopor (fosfolipídios) boiando em água e tampinhas coloridas (proteínas): mexa levemente e observe a mistura.",
        "Muitos vírus, como o SARS-CoV-2, entram na célula por fusão de seu envelope com a membrana, um processo que depende da fluidez das membranas.",
        recp(*chaves(116), "obj17"),
        fontes(116, DESC_IDX)),
    "117": mc(
        "A **distrofia muscular de Duchenne** é causada por um alelo **recessivo** no **cromossomo X**. Duas **gêmeas idênticas** (monozigóticas) são **heterozigotas** (XᴰXᵈ), mas uma tem a doença e a outra é normal.\n\nA pergunta: o que explica essa diferença?",
        "Nas fêmeas de mamíferos, em cada célula do embrião **um dos dois cromossomos X é inativado ao acaso** (vira o corpúsculo de Barr) e essa escolha passa para as células-filhas.\n\nSe a inativação ocorre **depois** da separação dos embriões, cada gêmea faz suas próprias escolhas aleatórias. Numa delas, por acaso, o X com o alelo **normal** foi inativado na maioria das células musculares: prevalece o X mutante e a doença aparece. Na outra, a maioria das células usa o X normal.\n\nConferência: as gêmeas têm o **mesmo genótipo** (vieram do mesmo zigoto); a diferença precisa vir de algo que aconteceu depois da separação. Resposta **D**.",
        {"A": "A dominância incompleta afetaria **as duas** gêmeas do mesmo modo, porque o genótipo é o mesmo.",
         "B": "Uma falha na separação dos cromossomos X mudaria o número de cromossomos; o enunciado diz que as duas são heterozigotas.",
         "C": "Se o evento ocorresse **antes** da separação dos embriões, as duas gêmeas o herdariam igualmente.",
         "E": "Gêmeas monozigóticas vêm do **mesmo** zigoto: o X mutante tem a mesma origem (paterna ou materna) nas duas."},
        "Gêmeas idênticas = mesmo genótipo. Procure um mecanismo **aleatório** que atua **depois** que os embriões se separaram.",
        recs_pub(117),
        [cl(BIO, "Hereditariedade e diversidade da vida", "Aspectos genéticos do funcionamento do corpo humano", "Inativação do cromossomo X (lyonização)"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Herança recessiva ligada ao X")],
        "**Objetivo:** explicar fenótipos diferentes em gêmeas monozigóticas pela inativação aleatória do X.\n\n**O que facilita:** o enunciado já informa que são heterozigotas e monozigóticas.\n\n**O que dificulta:** o conceito de inativação do X raramente é aprofundado no ensino médio; C e D diferem só no momento do evento.\n\n" + FONTE + "\n\n" + inep(117),
        "Mostre a pelagem das gatas tricolores (cálico), que são o exemplo visível de inativação aleatória do X, e peça para os alunos explicarem por que quase só fêmeas têm essa pelagem.",
        "Novas terapias gênicas para a distrofia de Duchenne foram aprovadas em alguns países nos últimos anos, com debate sobre custo e eficácia.",
        recp(*chaves(117), "obj17"),
        fontes(117, DESC_IDX)),
    "118": mc(
        "O **concregrama** (pisograma) é um piso de peças de **concreto vazadas**, com os espaços preenchidos por **terra e grama**. As figuras comparam esse piso com o piso de concreto comum.\n\nA pergunta: o uso desse piso evita o quê, no solo?",
        "O concreto comum cobre todo o solo e **impede a infiltração** da água da chuva: o solo fica **impermeabilizado**, a água escorre pela superfície e aumenta enxurradas e enchentes.\n\nAs áreas vazadas com grama deixam a água **infiltrar** no solo. O objetivo é evitar a **impermeabilização**. Resposta **A**.",
        {"B": "A grama pode até deixar o local menos quente, mas o texto trata do solo sob a obra; o problema principal do concreto é bloquear a água.",
         "C": "Acúmulo de matéria orgânica não é um problema que o piso de concreto comum cause; ele, ao contrário, cobre o solo.",
         "D": "Nenhum dos dois pisos é usado para controlar o pH do solo.",
         "E": "Salinização está ligada à irrigação em clima seco, não ao tipo de piso numa construção."},
        "Pense na chuva: no concreto comum, para onde vai a água? E no piso com grama?",
        recs_pub(118),
        [cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Pisos drenantes e infiltração da água"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Impermeabilização do solo urbano")],
        "**Objetivo:** relacionar uma solução de engenharia ao problema ambiental que ela evita.\n\n**O que facilita:** as áreas com grama sugerem a passagem de água.\n\n**O que dificulta:** B (temperatura) é um efeito real, mas secundário.\n\n" + FONTE + "\n\n" + inep(118),
        "Despeje a mesma quantidade de água sobre um bloco de cimento e sobre um vaso com terra e grama e compare a água que escorre.",
        "Cidades que sofrem com alagamentos adotam \"cidades-esponja\": pisos drenantes, jardins de chuva e parques alagáveis.",
        recp(*chaves(118), "obj17"),
        fontes(118, DESC_IDX)),
    "119": mc(
        "O **lapachol**, extraído da serragem do ipê, tem uma **hidroxila enólica** ácida com **pKa = 6,0**. Ele é isolado por extração com uma solução adequada, seguida de filtração.\n\nA pergunta: que solução extrai o lapachol com mais eficiência?",
        "O lapachol é um **ácido fraco** (pKa 6) e, na forma neutra, é pouco solúvel em água. Em meio **básico**, ele perde o H⁺ e vira um **ânion** (forma de sal), bem solúvel em água, e passa para a solução; a serragem fica no filtro.\n\nO **Na₂CO₃** é um sal **básico** (o carbonato capta H⁺; pH bem acima de 6), então forma o sal de lapachol. Resposta **A**.\n\nConferência pela relação pH × pKa: quando pH > pKa, predomina a forma ionizada. Com Na₂CO₃ (pH perto de 11) praticamente todo o lapachol fica ionizado; com o tampão de pH 4,5, pH < pKa, ele fica neutro.",
        {"B": "No tampão de pH 4,5, o pH é **menor** que o pKa (6): o lapachol fica na forma neutra, pouco solúvel em água.",
         "C": "O NaCl é neutro: não reage com o lapachol nem o ioniza.",
         "D": "O Na₂SO₄ também é praticamente neutro e não ioniza o lapachol; \"par iônico\" exige que ele já esteja ionizado.",
         "E": "O HCl é um **ácido**: deixa o lapachol na forma neutra. Uma reação ácido-base com o lapachol (ácido) precisaria de uma **base**."},
        "Para dissolver um **ácido** pouco solúvel em água, transforme-o em **sal** usando uma **base** (pH maior que o pKa).",
        recs_pub(119),
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Extração ácido-base: pH × pKa"),
         cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Carbonato de sódio como sal básico")],
        "**Objetivo:** escolher um reagente de extração pela comparação entre pH e pKa.\n\n**O que facilita:** o enunciado destaca o pKa e a hidroxila ácida.\n\n**O que dificulta:** reconhecer que Na₂CO₃ é básico (hidrólise do carbonato) e que E fala em \"reação ácido-base\" com o reagente errado.\n\n" + FONTE + "\n\n" + inep(119),
        "Demonstre com ácido acetilsalicílico (aspirina) moído: ele dissolve pouco em água e bem em solução de bicarbonato.",
        "O lapachol, do ipê, foi estudado no Brasil como possível antitumoral; a extração ácido-base é comum na obtenção de princípios ativos de plantas.",
        recp(*chaves(119), "obj17"),
        fontes(119, DESC_IDX)),
    "120": mc(
        "Na **osmose reversa**, água salgada e água potável ficam separadas por uma **membrana semipermeável**. Uma **pressão mecânica** aplicada faz a água passar do lado salgado para o lado da água pura. O movimento depende da **pressão osmótica** e da **pressão mecânica**.\n\nA pergunta: como devem ser essas duas pressões para o processo ocorrer?",
        "Na **osmose** natural, a água passa do lado **diluído** (água pura) para o **concentrado** (água salgada); a pressão osmótica representa essa tendência.\n\nPara inverter o fluxo (água saindo do salgado para o puro), aplica-se uma pressão mecânica **no sentido oposto** e **maior** que a pressão osmótica: a resultante passa a empurrar a água para o lado puro.\n\nConferência: com pressões iguais e opostas (B), o fluxo líquido seria zero (equilíbrio); com pressão osmótica maior (C), ocorreria osmose comum. Resposta **E**.",
        {"A": "Se as duas atuassem no mesmo sentido, empurrariam a água para o lado salgado: seria osmose comum, mais rápida.",
         "B": "Pressões opostas e iguais se anulam: não há fluxo resultante de água.",
         "C": "Se a pressão osmótica fosse maior, a água continuaria indo para o lado salgado (osmose comum).",
         "D": "Mesmo sentido e osmótica maior também resultaria em água indo para o lado salgado."},
        "Osmose \"normal\" leva água para o lado **salgado**. Para fazê-la sair do salgado, a pressão mecânica precisa **vencer** a osmótica, empurrando no sentido contrário.",
        recs_pub(120),
        [cl(QUI, "Água", "Aspectos qualitativos das propriedades coligativas das soluções", "Pressão osmótica e osmose reversa"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição e tratamento de água", "Dessalinização")],
        "**Objetivo:** comparar as pressões osmótica e mecânica na osmose reversa.\n\n**O que facilita:** o nome \"reversa\" sugere inverter o sentido natural.\n\n**O que dificulta:** lembrar o sentido da osmose natural e entender que \"vencer\" exige intensidade maior.\n\n" + FONTE + "\n\n" + inep(120),
        "Coloque fatias de batata em água pura e em água muito salgada e compare a rigidez depois de 30 min: é a osmose natural; depois discuta o que seria preciso para invertê-la.",
        "Usinas de dessalinização por osmose reversa abastecem cidades do Oriente Médio e já operam em pequena escala no semiárido brasileiro (programa Água Doce).",
        recp(*chaves(120), "obj17"),
        fontes(120, DESC_IDX)),
}

salvar(PROVA, F)

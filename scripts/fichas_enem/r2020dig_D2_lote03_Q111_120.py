#!/usr/bin/env python3
"""ENEM 2020 digital, 2º dia (caderno 7, azul): fichas das questões 111 a 120 (Ciências da Natureza).

Contas conferidas antes de gravar:
- Q115: sequência só de área de conservação: TCC AAA TTT CAC (B1 e B2) = amostra 5 (E). Amostras 1 (A1/B2) e
  3 (A2/B1): ambíguas; 2 (só A1) e 4 (só A2): legais.
- Q117: Q = C·V = 70e-6 x 2500 = 0,175 C (C); conferência: Q = 2E/V = 440/2500 = 0,176. 70e-6 x 220 = 0,0154 (A);
  E/V = 220/2500 = 0,088 (B); 220/70 = 3,14 (D); 2500/220 = 11,4 (E).
"""
from base import cl, mc, salvar
from r2020dig_D2_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar, topico

# Firecrawl sem créditos em 31/12/2026: endereços das páginas do Descomplica vistos no WebSearch (31/12; 4 buscas).
# Mesma numeração do caderno azul. Letra só em resumo automático da busca (Q111 C, Q114 C, Q115 E, Q116 C, Q117 C):
# todas ficaram com sem_letra=True. Q111: o mesmo resumo falou em "ácido nucleico" (E); página lida em 31/12: a
# resposta é a C, igual ao gabarito. Letras lidas nas páginas em 31/12: ver LETRA_LIDA no comum.
for _k, _f in (("111", "analise-o-esquema-de-uma-metodologia-utilizada-na-producao-de-vacinas-contra-hepatite-b/"),
               ("112", "de-acordo-com-termodinamica-esse-procedimento-se-justifica-pois-e-necessario-que/"),
               ("113", "quais-das-etapas-citadas-processo-de-reciclagem-sao-classificadas-como-metodos-quimicos/"),
               ("114", "em-uma-inspecao-sanitaria-lote-adulterado-qual-sera-cor-apresentada-pelo-leite-apos-adicao/"),
               ("115", "considere-um-banco-de-dados-quadro-1-que-apresenta-sequencias-hipoteticas-de-dna-de-duas-areas-de/"),
               ("116", "limitacao-dessa-tecnica-no-que-se-refere-conservacao-de-especies-e-que-ela/"),
               ("117", "10517/"),
               ("118", "o-que-ocorre-com-fcem-e-com-energia-fornecida-pelas-pilhas-que-ocasiona-danos-ao-motor-quando/"),
               ("119", "esses-fenomenos-atuam-na/"),
               ("120", "acao-acido-ascorbico-ocorre-por-meio-de-uma-reacao-de/")):
    registrar(_k, _f, sem_letra=True)

# Conteúdos (exatamente como em data/enem/taxonomia.json)
MOL = "Moléculas, células e tecidos"
HERED = "Hereditariedade e diversidade da vida"
ECO = "Ecologia e ciências ambientais"
CAL = "O calor e os fenômenos térmicos"
ELE = "Fenômenos Elétricos e Magnéticos"
CARB = "Compostos de Carbono"
AGUA = "Água"
QTEC = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
QENER = "Transformações Químicas e Energia"

SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."


def T(prefixo):
    return topico("CN", prefixo)


F = {
    "111": mc(
        "Um esquema mostra como se produz a vacina contra a hepatite B: o **gene da proteína HB** é retirado do vírus e inserido num plasmídeo de bactéria; o plasmídeo recombinante é colocado em **leveduras**, que se multiplicam e produzem a proteína HB; a proteína é **purificada e extraída** e vai para a vacina.\n\nA pergunta: nessa vacina, o que induz a resposta imune?",
        "A vacina só contém o que sai da última etapa: a **proteína HB purificada**. Essa proteína é um pedaço do envoltório do vírus e funciona como **antígeno**: o sistema imune a reconhece e produz anticorpos e células de memória contra ela, sem contato com o vírus inteiro. Resposta **C**.",
        {"A": "O vírus só serve de fonte do gene; ele não entra na vacina, o que a torna segura.",
         "B": "A bactéria só fornece o plasmídeo usado como vetor; não faz parte da vacina.",
         "D": "A levedura é a \"fábrica\" da proteína; depois da purificação, ela não está na vacina.",
         "E": "O gene (ácido nucleico) é usado para produzir a proteína, mas o que vai para a vacina é a proteína já extraída, e não o DNA."},
        "Siga o esquema até o frasco da vacina. O que é purificado e extraído logo antes?",
        recs("111"),
        [cl(BIO, MOL, T("Noções sobre células-tronco"), "DNA recombinante na produção de vacina"),
         cl(BIO, HERED, T("Antígenos e anticorpos"), "Proteína viral como antígeno")],
        prof("111",
             "interpretar o esquema de produção de uma vacina recombinante e identificar o antígeno presente nela.",
             "o esquema termina com a \"purificação e extração de HB\", que leva direto à resposta.",
             "o esquema tem muitos organismos (vírus, bactéria, levedura) e moléculas (DNA, plasmídeo); E atrai quem pensa que o gene vai para a vacina.",
             "A H29 pede interpretar experimentos ou técnicas que utilizam seres vivos, analisando implicações para o ambiente, a saúde, a produção de alimentos, matérias primas ou produtos industriais; aqui o passo decisivo é interpretar a técnica que usa leveduras para produzir a proteína da vacina."),
        "Compare com a turma três tipos de vacina (vírus atenuado, vírus inativado e proteína recombinante) e discuta as vantagens de segurança de cada uma.",
        "A vacina contra a hepatite B faz parte do calendário do SUS e é aplicada logo após o nascimento.",
        recsp("111"),
        fontes("111")),
    "112": mc(
        "O manual de um termômetro de mercúrio orienta que ele fique **três minutos** em contato com o corpo para medir a temperatura.\n\nA pergunta: segundo a termodinâmica, por que esse procedimento é necessário?",
        "O termômetro mede a **sua própria** temperatura. Para que ela seja igual à do corpo, o calor precisa passar do corpo (mais quente) para o termômetro até que os dois fiquem **à mesma temperatura**: é o **equilíbrio térmico**. Esses minutos são o tempo para isso acontecer. Resposta **C**.",
        {"A": "Corpo e termômetro não ficam com a mesma energia interna: ela depende da massa e do material; o que se iguala é a temperatura.",
         "B": "Temperatura não \"passa\" de um corpo para outro; o que se transfere é energia, na forma de calor.",
         "D": "Calor não é algo que o corpo \"tem\" guardado: é energia em trânsito; não faz sentido igualar \"quantidades de calor\".",
         "E": "O calor vai do corpo, mais quente, para o termômetro, e não o contrário; e calor não é algo contido no termômetro."},
        "O termômetro mede a temperatura de quem? Quando ela fica igual à do corpo?",
        recs("112"),
        [cl(FIS, CAL, T("Transferência de calor e equilíbrio térmico"), "Equilíbrio térmico na medição de temperatura"),
         cl(FIS, CAL, T("Conceitos de calor e de temperatura"), "Diferença entre calor e temperatura")],
        prof("112",
             "justificar o tempo de contato do termômetro pela necessidade de equilíbrio térmico, distinguindo calor de temperatura.",
             "o procedimento é conhecido do dia a dia e \"equilíbrio térmico\" é o termo central do tema.",
             "as alternativas erradas usam frases do senso comum (\"a temperatura passa\", \"o calor do corpo\"), que parecem corretas para quem não separa calor de temperatura.",
             "A H3 pede confrontar interpretações científicas com interpretações baseadas no senso comum, ao longo do tempo ou em diferentes culturas; aqui o passo decisivo é separar a explicação científica (equilíbrio térmico) das expressões do senso comum sobre calor e temperatura."),
        "Peça que a turma reescreva as alternativas B, D e E em linguagem científica correta, usando \"energia\", \"calor\" e \"temperatura\" no sentido certo.",
        "Desde 2019, a fabricação, a importação e a venda de termômetros e medidores de pressão com mercúrio para uso em saúde estão proibidas no Brasil, por resolução da Anvisa, em linha com a Convenção de Minamata.",
        recsp("112"),
        fontes("112")),
    "113": mc(
        "Os plásticos são formados por polímeros, e seu uso gera resíduos que precisam de destino adequado. Uma alternativa é a reciclagem, com etapas como separação (catação), moagem, hidrólise, lavagem, secagem, pirólise e aquecimento (fusão).\n\nA pergunta: quais dessas etapas são métodos **químicos**?",
        "Um método é químico quando **muda as substâncias**, quebrando ou formando ligações:\n- na **hidrólise**, a água quebra ligações das cadeias do polímero, formando moléculas menores (os monômeros, por exemplo);\n- na **pirólise**, o calor intenso, sem oxigênio, quebra as cadeias em moléculas menores (gases e óleos).\n\nAs outras etapas só mudam a forma, o tamanho, a limpeza ou o estado físico do material. Resposta **A**.",
        {"B": "A pirólise é química, mas a secagem só tira água por evaporação, uma mudança física.",
         "C": "Moer muda o tamanho dos pedaços e lavar tira a sujeira: as duas são mudanças físicas.",
         "D": "A hidrólise é química, mas separar (catar) os resíduos é uma operação física, manual ou mecânica.",
         "E": "Secar e aquecer até fundir mudam o estado físico do plástico, sem formar substâncias novas."},
        "Em quais etapas as moléculas do plástico são quebradas em outras substâncias?",
        recs("113"),
        [cl(QUI, CARB, T("Noções básicas sobre polímeros"), "Reciclagem química de polímeros"),
         cl(QUI, QTEC, T("Contaminação e proteção"), "Destino dos resíduos plásticos")],
        prof("113",
             "classificar etapas da reciclagem de polímeros em métodos físicos e químicos.",
             "o critério (formação de novas substâncias) é básico e as etapas físicas são operações conhecidas.",
             "a pirólise e o aquecimento (fusão) envolvem calor, e o aluno precisa distinguir fundir de decompor; os termos hidrólise e pirólise podem ser pouco familiares.",
             "A H25 pede caracterizar materiais ou substâncias, identificando etapas, rendimentos ou implicações biológicas, sociais, econômicas ou ambientais de sua obtenção ou produção; aqui o passo decisivo é caracterizar as etapas da reciclagem dos plásticos pelo tipo de transformação que causam."),
        "Explique as três formas de reciclagem de plásticos (mecânica, química e energética) e peça que a turma classifique as etapas do texto em cada uma.",
        "A Política Nacional de Resíduos Sólidos (Lei 12.305/2010) prevê a reciclagem e a logística reversa de embalagens, incluindo as de plástico.",
        recsp("113"),
        fontes("113")),
    "114": mc(
        "O indicador **azul de bromofenol** ajuda a identificar adulterações do leite: com agentes **oxidantes**, o leite fica branco; com substâncias **redutoras**, verde; com pH mais **baixo**, amarelo; com pH mais **elevado**, **violeta**; em meio **neutro**, azul. Um lote de leite longa vida foi adulterado com excesso de **soda cáustica**.\n\nA pergunta: que cor o leite adulterado vai apresentar com o indicador?",
        "A soda cáustica é o **hidróxido de sódio (NaOH)**, uma base forte. Em excesso, ela **aumenta o pH** do leite. Pelo texto, em pH mais elevado o indicador fica **violeta**. Resposta **C**.",
        {"A": "Azul é a cor em meio neutro; com excesso de base, o meio deixa de ser neutro.",
         "B": "Verde indica substâncias redutoras; a soda cáustica atua como base, aumentando o pH.",
         "D": "Branco indica agentes oxidantes, que descoram o indicador; não é o caso da soda cáustica.",
         "E": "Amarelo indica pH mais baixo (meio ácido), o contrário do efeito de uma base."},
        "O que é a soda cáustica: ácido ou base? O que ela faz com o pH do leite?",
        recs("114"),
        [cl(QUI, AGUA, T("Principais propriedades dos ácidos"), "Indicador ácido-base na detecção de adulteração"),
         cl(QUI, QTEC, T("Química nos alimentos"), "Adulteração do leite")],
        prof("114",
             "usar as informações sobre um indicador para prever a cor do leite adulterado com uma base forte.",
             "todas as cores e condições estão no texto; basta reconhecer a soda cáustica como base.",
             "o texto traz cinco condições (oxidante, redutor, ácido, básico, neutro) e o aluno precisa saber que soda cáustica é NaOH, uma base.",
             "A H19 pede avaliar métodos, processos ou procedimentos das ciências naturais que contribuam para diagnosticar ou solucionar problemas de ordem social, econômica ou ambiental; aqui o passo decisivo é aplicar o teste com o indicador para diagnosticar a adulteração do leite."),
        "Faça o teste com extrato de repolho roxo em leite puro, leite com bicarbonato e leite com vinagre, e discuta por que a fiscalização usa indicadores.",
        "Operações de fiscalização já flagraram no Brasil leite adulterado com soda cáustica, água oxigenada e outras substâncias, como numa série de operações do Ministério Público do Rio Grande do Sul iniciada em 2013.",
        recsp("114"),
        fontes("114")),
    "115": mc(
        "Um banco de dados (Quadro 1) traz sequências de DNA de árvores de duas áreas de **extrativismo permitido** (A1 e A2) e de duas áreas de **conservação** (B1 e B2), cada uma com duas sequências. Algumas sequências aparecem nos dois tipos de área. Foram apreendidas amostras de madeira de cinco lojas de móveis, e suas sequências estão no Quadro 2.\n\nA pergunta: que loja vende madeira **exclusivamente** de forma ilegal?",
        "Compare cada amostra com o banco de dados:\n- loja 1 (TCC TAA CTG AGA): aparece em A1 e em B2, então pode ser legal;\n- loja 2 (TCC TAA TTG AAA): só em A1, legal;\n- loja 3 (TCC TAA TGT CAC): em A2 e em B1, pode ser legal;\n- loja 4 (TCC AAA TTG CAC): só em A2, legal;\n- loja 5 (TCC AAA TTT CAC): aparece **só em B1 e B2**, as duas áreas de conservação.\n\nSó a madeira da loja 5 não pode ter vindo de área permitida. Resposta **E**.",
        {"A": "A sequência da loja 1 também existe em A1, uma área de extrativismo permitido; não dá para afirmar que é ilegal.",
         "B": "A sequência da loja 2 só aparece em A1: a madeira vem de área permitida.",
         "C": "A sequência da loja 3 também existe em A2, área de extrativismo permitido.",
         "D": "A sequência da loja 4 só aparece em A2: a madeira vem de área permitida."},
        "Para cada amostra, procure a sequência no Quadro 1. Qual delas aparece apenas em áreas de conservação?",
        recs("115"),
        [cl(BIO, MOL, T("Aplicações de tecnologias relacionadas ao DNA"), "Identificação da origem da madeira por DNA"),
         cl(BIO, ECO, T("Noções de legislação ambiental"), "Extração ilegal de madeira em unidades de conservação")],
        prof("115",
             "comparar sequências de DNA para identificar a origem da madeira e reconhecer a amostra que só pode ter vindo de área protegida.",
             "as sequências são curtas e podem ser comparadas letra por letra.",
             "várias sequências aparecem em áreas dos dois tipos, e a palavra \"exclusivamente\" exige procurar a amostra que só existe nas áreas de conservação; 1 e 3 atraem quem para na primeira coincidência com B1 ou B2.",
             "A H30 pede avaliar propostas de alcance individual ou coletivo, identificando aquelas que visam à preservação e a implementação da saúde individual, coletiva ou do ambiente; aqui o passo decisivo é avaliar a análise de DNA como ferramenta de fiscalização para a preservação das áreas de conservação."),
        "Monte com a turma uma tabela de dupla entrada (amostras × áreas) marcando onde cada sequência aparece, e discuta por que algumas lojas não podem ser acusadas só com esses dados.",
        "O Brasil usa sistemas de controle da origem da madeira, como o Documento de Origem Florestal (DOF) do Ibama, que acompanha a madeira desde a extração até a venda.",
        recsp("115"),
        fontes("115")),
    "116": mc(
        "Em 2012, a Embrapa anunciou a intenção de clonar espécies ameaçadas, como o lobo-guará, a onça-pintada e o veado-catingueiro. Os núcleos de células guardadas em bancos de germoplasma seriam colocados em óvulos sem núcleo; os embriões seriam transferidos para o útero de fêmeas da mesma espécie. A ideia é ajudar a conservar a fauna do Cerrado.\n\nA pergunta: qual é a limitação dessa técnica para a conservação das espécies?",
        "Um clone tem o **mesmo material genético** do animal que doou o núcleo. Produzir muitos clones de poucos animais aumenta o número de indivíduos, mas **não cria combinações genéticas novas**: a população fica geneticamente mais uniforme. Uma população com **pouca variabilidade genética** tem menos chance de se adaptar a doenças e a mudanças do ambiente. Resposta **C**.",
        {"A": "Os clones recebem o núcleo de uma célula do corpo, que é **diploide**; eles não são haploides, e a clonagem não os torna inférteis por isso.",
         "B": "A clonagem copia o DNA do doador; ela não aumenta a taxa de mutação.",
         "D": "Os clones podem ter diferenças de fenótipo causadas pelo ambiente, e a população não é formada só de clones; não há perda completa da variabilidade fenotípica.",
         "E": "O embrião clonado se desenvolve e suas células se diferenciam normalmente; se não fosse assim, não haveria animal."},
        "Os clones são geneticamente iguais a quem? O que acontece com a diversidade de uma população formada por cópias?",
        recs("116"),
        [cl(BIO, MOL, T("Noções sobre células-tronco"), "Clonagem por transferência nuclear"),
         cl(BIO, ECO, T("Conservação da biodiversidade"), "Variabilidade genética e conservação de espécies")],
        prof("116",
             "reconhecer a perda de variabilidade genética como limitação da clonagem para a conservação.",
             "a descrição da técnica deixa claro que todos os clones de um doador têm o mesmo núcleo.",
             "D usa a ideia certa de forma exagerada (\"perda completa\" e \"fenotípica\"); A e E trazem termos de genética e de biologia celular em afirmações erradas.",
             "A H11 pede reconhecer benefícios, limitações e aspectos éticos da biotecnologia, considerando estruturas e processos biológicos envolvidos em produtos biotecnológicos; aqui o passo decisivo é reconhecer a limitação da clonagem ligada à herança do mesmo núcleo pelos clones."),
        "Discuta com a turma por que bancos de germoplasma procuram guardar células de muitos indivíduos diferentes da mesma espécie.",
        "A ovelha Dolly, de 1996, foi o primeiro mamífero clonado a partir de uma célula adulta; no Brasil, a Embrapa clonou a vaca Vitória, em 2001.",
        recsp("116"),
        fontes("116")),
    "117": mc(
        "O desfibrilador dá um choque elétrico que pode fazer o coração voltar ao ritmo normal. Ele tem um **capacitor**, carregado por uma fonte de alta tensão. Um socorrista usa um desfibrilador com capacitor de **70 µF**, que armazena cerca de **220 J** quando ligado a **2 500 V**.\n\nA pergunta: qual é a carga armazenada, em coulomb?",
        "A carga de um capacitor é dada por **Q = C · V**:\n\nQ = 70 × 10⁻⁶ F × 2 500 V = **0,175 C**.\n\nConferência pela energia: E = Q·V/2, então Q = 2E/V = 2 × 220 ÷ 2 500 ≈ 0,176 C, o mesmo valor (os 220 J são aproximados). Resposta **C**.",
        {"A": "É 70 × 10⁻⁶ × 220 ≈ 0,015: multiplica a capacitância pela energia em vez da tensão.",
         "B": "É 220 ÷ 2 500 = 0,088: esquece o fator 2 da fórmula da energia (E = Q·V/2).",
         "D": "É 220 ÷ 70 ≈ 3,14: divide a energia pela capacitância em microfarads, sem sentido físico.",
         "E": "É 2 500 ÷ 220 ≈ 11,4: divide a tensão pela energia."},
        "Qual fórmula liga carga, capacitância e tensão? Lembre que micro vale 10⁻⁶.",
        recs("117"),
        [cl(FIS, ELE, T("Capacitores"), "Carga e energia num capacitor (desfibrilador)")],
        prof("117",
             "calcular a carga de um capacitor a partir da capacitância e da tensão.",
             "a conta é direta (Q = C·V), e a energia dada permite conferir o resultado.",
             "o enunciado traz um dado a mais (a energia), que pode confundir; é preciso converter microfarads para farads.",
             "A H2 pede associar a solução de problemas de comunicação, transporte, saúde ou outro, com o correspondente desenvolvimento científico e tecnológico; aqui o passo decisivo é associar o funcionamento do desfibrilador, usado na saúde, ao armazenamento de carga num capacitor."),
        "Peça que os alunos calculem também a energia com E = C·V²/2 e comparem com os 220 J do texto, discutindo por que o valor é aproximado.",
        "Desfibriladores externos automáticos (DEA) estão cada vez mais presentes em locais de grande circulação, como aeroportos, estádios e shoppings, e há leis estaduais e municipais no Brasil que exigem o equipamento em certos lugares.",
        recsp("117"),
        fontes("117")),
    "118": mc(
        "Em muitos brinquedos, uma pilha (FEM **ε**, resistência interna **r**) alimenta um motor elétrico (força contraeletromotriz, FCEM, **ε'**, e resistência interna **r'**). Um problema comum que danifica o brinquedo é o **travamento do eixo** do motor.\n\nA pergunta: o que acontece com a FCEM e com a energia fornecida pela pilha quando o eixo trava?",
        "A FCEM do motor existe **porque ele gira**: é a tensão que aparece no motor em rotação, e ela corresponde à energia transformada em movimento. Com o eixo travado, o motor não gira, e a **FCEM cai a zero**.\n\nA corrente passa a ser i = ε ÷ (r + r'), bem **maior** que antes. Como não há mais trabalho mecânico, a energia que chega ao motor é toda **dissipada como calor na sua resistência interna** (efeito Joule). O motor esquenta e pode queimar. Resposta **D**.",
        {"A": "Se a FCEM se igualasse à FEM, a corrente seria zero e o motor não seria danificado; além disso, o circuito não armazena energia.",
         "B": "A FCEM não aumenta com o eixo travado; se aumentasse, a corrente diminuiria e haveria menos aquecimento.",
         "C": "A FCEM não inverte a polaridade, e a energia não volta para a pilha.",
         "E": "Com o eixo parado, não há transformação de energia em movimento; a FCEM não se mantém."},
        "A FCEM depende de o motor estar girando? O que acontece com a corrente quando ela desaparece?",
        recs("118"),
        [cl(FIS, ELE, T("Relações entre grandezas elétricas"), "Força contraeletromotriz de um motor"),
         cl(FIS, ELE, T("Efeito Joule"), "Aquecimento de motor travado")],
        prof("118",
             "explicar por que um motor travado se danifica, relacionando a FCEM à rotação e a corrente ao aquecimento.",
             "o enunciado dá o circuito com todas as grandezas e a situação é comum no dia a dia.",
             "o conceito de FCEM é pouco intuitivo; o aluno precisa ligar a FCEM ao movimento e prever o aumento da corrente.",
             "A H23 pede avaliar possibilidades de geração, uso ou transformação de energia em ambientes específicos, considerando implicações éticas, ambientais, sociais e/ou econômicas; aqui o passo decisivo é avaliar como a energia da pilha deixa de virar movimento e passa a virar calor no motor travado."),
        "Dê valores (ε = 3 V, r = 0,5 Ω, ε' = 2 V, r' = 1 Ω) e peça que a turma calcule a corrente e a potência dissipada em r' com o motor girando e travado.",
        "O mesmo efeito explica por que motores de liquidificadores e de máquinas de lavar costumam ter protetores térmicos, que desligam o aparelho quando o motor trava e esquenta.",
        recsp("118"),
        fontes("118")),
    "119": mc(
        "Fenômenos **epigenéticos** modificam o DNA e as histonas (proteínas em que o DNA se enrola), mudando a forma como a cromatina se organiza. Com isso, os genes ficam disponíveis ou não para a transcrição.\n\nA pergunta: em que esses fenômenos atuam?",
        "Se um gene fica disponível para a transcrição, ele pode ser **expresso** (produzir RNA e proteína); se fica indisponível, é \"desligado\". Os fenômenos epigenéticos (como a metilação do DNA e a modificação das histonas) atuam, portanto, na **regulação da expressão gênica**, sem mudar a sequência de bases do DNA. Resposta **A**.",
        {"B": "Na epigenética, a sequência de bases **não muda**; mudam marcas químicas no DNA e nas histonas.",
         "C": "Corrigir mutações é papel dos sistemas de reparo do DNA, não dos fenômenos epigenéticos.",
         "D": "A associação dos ribossomos ao RNA mensageiro é uma etapa da tradução; o texto fala da transcrição.",
         "E": "As histonas recebem marcas químicas, mas a sequência de aminoácidos delas não é alterada."},
        "O texto diz que os genes ficam disponíveis ou não para a transcrição. Isso é ligar e desligar o quê?",
        recs("119"),
        [cl(BIO, MOL, T("Codificação da informação genética"), "Epigenética e regulação da expressão gênica")],
        prof("119",
             "reconhecer que a epigenética regula a expressão gênica sem alterar a sequência do DNA.",
             "o texto descreve o efeito final (genes disponíveis ou não para a transcrição), o que leva à regulação.",
             "o termo \"epigenética\" é pouco conhecido, e as alternativas B e E falam de \"alteração\" em moléculas citadas no texto.",
             "A H13 pede reconhecer mecanismos de transmissão da vida, prevendo ou explicando a manifestação de características dos seres vivos; aqui o passo decisivo é reconhecer a regulação da expressão gênica como mecanismo que explica a manifestação ou não de características."),
        "Use o exemplo de gêmeos idênticos que, com o tempo, apresentam diferenças de saúde, para discutir a influência do ambiente sobre a expressão dos genes.",
        "Pesquisas em epigenética estudam como a alimentação, o fumo e o estresse podem alterar marcas químicas do DNA e influenciar o risco de doenças.",
        recsp("119"),
        fontes("119")),
    "120": mc(
        "O ferro ajuda a prevenir a anemia. Nos alimentos, ele costuma estar na forma **Fe³⁺**, e o **ácido ascórbico** (vitamina C) ajuda na sua absorção. Uma equação mostra: ácido ascórbico + 2 Fe³⁺ → ácido desidroascórbico (com duas C=O no lugar de dois C–OH) + **2 Fe²⁺** + 2 H⁺.\n\nA pergunta: por meio de que tipo de reação o ácido ascórbico age?",
        "Compare os dois lados:\n- o ferro passa de **Fe³⁺ para Fe²⁺**: ganha elétrons, sofre **redução**;\n- o ácido ascórbico perde dois hidrogênios (2 H⁺ e 2 elétrons) e seus grupos C–OH viram C=O: sofre **oxidação**.\n\nHá transferência de elétrons do ácido ascórbico para o ferro: é uma reação de **oxirredução**. Resposta **C**.",
        {"A": "Na reação de eliminação, sai um grupo de uma molécula e se forma uma dupla ligação; aqui o que define a reação é a troca de elétrons com o ferro.",
         "B": "Numa substituição, um átomo ou grupo troca de lugar com outro; não há troca de grupos na molécula.",
         "D": "Neutralização é a reação de um ácido com uma base formando sal e água; aqui se liberam H⁺, mas não há base reagindo.",
         "E": "Hidrogenação é a adição de hidrogênio; o ácido ascórbico perde hidrogênios, que é o contrário."},
        "Compare a carga do ferro antes e depois da reação. Ele ganhou ou perdeu elétrons?",
        recs("120"),
        [cl(QUI, QENER, T("Reação de oxirredução"), "Ácido ascórbico como agente redutor do ferro"),
         cl(QUI, QTEC, T("Química na agricultura e na saúde"), "Absorção de ferro e prevenção da anemia")],
        prof("120",
             "identificar uma reação de oxirredução pela variação do número de oxidação do ferro.",
             "a mudança Fe³⁺ → Fe²⁺ está escrita na equação e já indica transferência de elétrons.",
             "as fórmulas estruturais do ácido ascórbico podem assustar; a liberação de H⁺ pode levar o aluno a pensar em neutralização (D).",
             "A H24 pede utilizar códigos e nomenclatura da química para caracterizar materiais, substâncias ou transformações químicas; aqui o passo decisivo é usar as cargas dos íons na equação para caracterizar a transformação como oxirredução."),
        "Peça que a turma indique, na equação, o agente redutor e o agente oxidante e explique por que se recomenda comer frutas cítricas junto com alimentos ricos em ferro.",
        "A anemia por falta de ferro é uma das deficiências nutricionais mais comuns no mundo; no Brasil, as farinhas de trigo e de milho são obrigatoriamente enriquecidas com ferro e ácido fólico desde 2004.",
        recsp("120"),
        fontes("120")),
}

salvar(PROVA, F)

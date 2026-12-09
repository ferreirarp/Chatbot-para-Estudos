#!/usr/bin/env python3
"""ENEM 2016, 3ª aplicação (PPL), 1º dia (caderno 9, branco): fichas das questões 56 a 65 (Ciências da Natureza).

Contas conferidas em Python antes de gravar:
- Q58: 2 000 W x 1 800 s = 3,6 MJ/dia -> 3,6 m²; 2 000 W x 900 s = 1,8 MJ (metade do tempo).
- Q61: 80 x 10 x 3 = 2 400 J em 60 s = 40 W; 40/200 = 20%; sem g: 80 x 3 / 60 / 200 = 2%.
- Q62: kJ/g = 286/2 = 143 (H2); 1368/46 = 29,7; 890/16 = 55,6; 726/32 = 22,7; 5471/114 = 48,0.
"""
from base import cl, salvar
from r2016rea_D1_comum import BIO, FIS, PROVA, QUI, ficha

F = {
    "56": ficha(
        56, "fermento biológico e fermentação alcoólica",
        "No preparo da massa do pão usa-se o fungo **Saccharomyces cerevisiae** vivo, contido no fermento, para "
        "fazer a massa crescer pela **produção de gás carbônico**.\n\n"
        "A pergunta: que processo libera esse gás?",
        "A levedura quebra a glicose sem oxigênio: glicose → 2 etanol + 2 CO₂. É a **fermentação alcoólica**. O CO₂ "
        "forma bolhas que fazem a massa crescer; o álcool evapora no forno. Resposta **B**.",
        {"A": "\"Glicogênese\" é a síntese de glicogênio; não libera gás.",
         "C": "A fermentação lática (de bactérias do iogurte e dos músculos) não produz CO₂.",
         "D": "Lactobacilos são bactérias, não um processo; e não estão no fermento de pão.",
         "E": "O ácido pirúvico é etapa intermediária (glicólise), comum a vários processos; não é ele que libera o gás."},
        "Qual fermentação produz gás carbônico: a lática ou a alcoólica?",
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração",
            "Fermentação alcoólica pela levedura"),
         cl(QUI, "Compostos de Carbono", "Fermentação", "Produção de CO₂ no pão")],
        "identificar a fermentação alcoólica como fonte do CO₂ no pão.",
        "o enunciado cita o fungo e o gás carbônico.",
        "C atrai quem lembra só da palavra \"fermentação\" ligada ao ácido lático.",
        "Coloque fermento, açúcar e água morna numa garrafa com um balão na boca e observe o balão encher.",
        "A mesma levedura produz o etanol combustível no Brasil a partir da cana.",
        extra_prof=("fermentacao", "cerveja")),
    "57": ficha(
        57, "aquecedor químico com magnésio e água",
        "Soldados aquecem refeições com aquecedores químicos: magnésio em pó reage com água: **Mg (s) + 2 H₂O (l) → "
        "Mg(OH)₂ (s) + H₂ (g) + 350 kJ**.\n\n"
        "A pergunta: o aquecimento ocorre por causa de quê?",
        "O magnésio passa de **0** (Mg metálico) a **+2** (Mg(OH)₂): perde elétrons, sofre **oxidação**. A equação "
        "mostra **350 kJ como produto**: a reação libera calor, é **exotérmica**. Resposta **B**.",
        {"A": "O oxigênio tem número de oxidação -2 na água e no hidróxido: não muda.",
         "C": "O magnésio é oxidado (0 → +2), não reduzido; e a reação libera calor.",
         "D": "O hidrogênio é reduzido (+1 na água → 0 no H₂), não oxidado.",
         "E": "O hidrogênio de fato é reduzido, mas a reação é exotérmica (libera 350 kJ), não endotérmica."},
        "Calcule o número de oxidação do Mg antes e depois. E veja de que lado da equação está a energia.",
        [cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Oxidação do magnésio pela água"),
         cl(QUI, "Transformações Químicas e Energia", "Transformações químicas e energia calorífica",
            "Reação exotérmica")],
        "identificar a espécie oxidada e o caráter exotérmico de uma reação.",
        "a energia aparece como produto na equação.",
        "E é a armadilha: o hidrogênio realmente é reduzido, mas a reação não é endotérmica.",
        "Monte uma tabela com os números de oxidação de cada elemento antes e depois da reação.",
        "Compressas e marmitas autoaquecíveis usam reações exotérmicas parecidas."),
    "58": ficha(
        58, "área de placa solar para um chuveiro",
        "Um sistema de **aquecimento solar** gera **1,0 MJ/dia por m²** de placa e deve aquecer a água de um "
        "chuveiro elétrico de **2 kW**, usado **meia hora por dia**.\n\n"
        "A pergunta: qual a área mínima da placa?",
        "Energia do chuveiro por dia: E = P x t = 2 000 W x 1 800 s = 3 600 000 J = **3,6 MJ**. Cada m² dá 1,0 MJ por "
        "dia, então a área é 3,6 / 1,0 = **3,6 m²**. Resposta **D**.",
        {"A": "1,0 m² vale para 1 MJ; 1 kWh (2 kW x 0,5 h) não é 1 MJ, e sim 3,6 MJ.",
         "B": "1,8 m² sai de usar 15 minutos (2 000 W x 900 s = 1,8 MJ), metade do tempo de banho.",
         "C": "2,0 m² sai de usar o número da potência (2 kW) como se fosse a energia em MJ.",
         "E": "6,0 m² não sai de nenhuma conta simples que conferimos; corresponderia a 6 MJ por dia, mais que o "
              "chuveiro gasta."},
        "Converta meia hora em segundos e calcule a energia em joules: E = P x t.",
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência",
            "Energia de um chuveiro e área de coletor solar"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos",
            "Consumo diário do chuveiro")],
        "calcular energia a partir de potência e tempo e dimensionar um coletor solar.",
        "a conta é direta depois da conversão.",
        "a conversão de unidades (kWh para MJ, minutos para segundos).",
        "Peça aos alunos que calculem a energia do banho de casa e o custo mensal na conta de luz.",
        "Programas habitacionais passaram a incluir aquecimento solar para reduzir o pico de consumo dos chuveiros."),
    "59": ficha(
        59, "cladograma dos vertebrados",
        "Cladograma com **peixes, anfíbios, répteis, aves e mamíferos**. Marcas numéricas: **I** na base, antes "
        "do ramo dos peixes; **II** depois dos peixes e antes dos anfíbios; **III** depois dos anfíbios e antes do "
        "ramo répteis-aves; **IV** no ramo das aves; **V** no ramo dos mamíferos.\n\n"
        "A pergunta: qual a correspondência correta entre número e característica?",
        "A marca **III** é a novidade comum a répteis, aves e mamíferos, que falta em peixes e anfíbios: o **ovo "
        "amniótico** (com âmnio, que permite pôr ovos fora da água). Resposta **C**.",
        {"A": "I é comum a todos os vertebrados (coluna vertebral, crânio); endotermia não existe em peixes.",
         "B": "II separa os tetrápodes dos peixes (membros locomotores, pulmões); a coluna já está em I.",
         "D": "IV é exclusivo das aves (penas, por exemplo); a respiração pulmonar já existe nos anfíbios.",
         "E": "V é exclusivo dos mamíferos (pelos, glândulas mamárias); membros locomotores surgem em II."},
        "Uma marca vale para todos os grupos acima dela. Qual característica répteis, aves e mamíferos têm e os anfíbios não?",
        [cl(BIO, "Identidade dos seres vivos", "Sistemática e as grandes linhas da evolução dos seres vivos",
            "Cladograma dos vertebrados e ovo amniótico")],
        "ler um cladograma e associar novidades evolutivas aos nós.",
        "só há uma característica para cada alternativa; basta testar se ela vale para todos os grupos acima do ponto.",
        "A e D trazem características verdadeiras (endotermia, pulmão) no lugar errado.",
        "Construa um cladograma com a turma usando objetos do dia a dia (talheres, ferramentas) antes dos animais.",
        "Fósseis brasileiros, como os do Rio Grande do Sul, ajudam a entender a origem dos amniotas e dos mamíferos.",
        extra_prof=("arvore_vida",)),
    "60": ficha(
        60, "vacina recombinante contra hepatite B",
        "Reportagem da Superinteressante: alguns vírus são perigosos demais para irem inteiros numa vacina; usa-se só "
        "o gene que fabrica o **antígeno** (proteína reconhecida pelas células de defesa). Na vacina **anti-hepatite "
        "B**, esse gene é inserido no DNA de um **fungo inofensivo**, que passa a produzir a substância injetada.\n\n"
        "A pergunta: qual a função dessa substância no organismo humano?",
        "O fungo produz o **antígeno** viral. Injetado, ele é reconhecido pelo sistema imune, que **produz "
        "anticorpos** e células de memória, sem risco de infecção. Resposta **E**.",
        {"A": "Neutralizar proteínas virais é função do anticorpo, que é produzido pelo corpo depois.",
         "B": "Interromper toxinas é papel de antitoxinas (como num soro), não do antígeno.",
         "C": "Ligar-se ao patógeno instalado também é função do anticorpo; a vacina previne, não trata.",
         "D": "Quem reconhece substâncias estranhas são as células de defesa; o antígeno é o que é reconhecido."},
        "A substância é o antígeno. O antígeno reconhece ou é reconhecido? O que o corpo faz depois?",
        [cl(BIO, "Hereditariedade e diversidade da vida", "Antígenos e anticorpos", "Vacina de subunidade"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e "
            "componentes biológicos", "Antígeno produzido por levedura transgênica")],
        "distinguir antígeno de anticorpo e entender a vacina recombinante.",
        "o texto define antígeno como a proteína reconhecida pelas células de defesa.",
        "A, C e D descrevem funções do anticorpo ou das células de defesa, trocando os papéis.",
        "Faça um esquema \"chave e fechadura\" com antígeno e anticorpo e compare vacina e soro.",
        "A vacina contra hepatite B faz parte do calendário do SUS desde o nascimento.",
        extra_prof=("vacina", "sistema_imune")),
    "61": ficha(
        61, "eficiência de um motor que ergue uma carga",
        "Um motor de **200 W** foi usado num elevador que ergueu **80 kg** a **3 m** de altura em **1 minuto**, com "
        "g = 10 m/s².\n\n"
        "A pergunta: qual a eficiência aproximada?",
        "Trabalho útil = m g h = 80 x 10 x 3 = 2 400 J. Potência útil = 2 400 J / 60 s = 40 W. Eficiência = 40 / 200 "
        "= 0,2 = **20%**. Resposta **B**.",
        {"A": "10% não sai de nenhum erro simples que conferimos; seria uma potência útil de 20 W, metade da real.",
         "C": "40% confunde a potência útil (40 W) com a eficiência.",
         "D": "50% não corresponde a nenhuma conta simples com os dados; exigiria 100 W de potência útil.",
         "E": "100% significaria nenhuma perda, impossível num motor real."},
        "Calcule a potência útil (energia potencial ganha dividida pelo tempo) e compare com 200 W.",
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Rendimento de um motor"),
         cl(FIS, "Energia, trabalho e potência", "Trabalho da força gravitacional e energia potencial gravitacional",
            "Trabalho para erguer uma carga")],
        "calcular rendimento a partir do trabalho útil e da potência total.",
        "os dados são redondos e g é dado.",
        "esquecer de dividir pelo tempo (60 s) ou confundir 40 W com 40%.",
        "Meça com a turma a potência de um aluno subindo uma escada (massa, altura, tempo).",
        "Motores de alto rendimento são exigidos por normas de eficiência energética na indústria."),
    "62": ficha(
        62, "energia de combustão por grama",
        "Quadro de entalpia de combustão (kJ/mol): **hidrogênio** -286; **etanol** -1 368; **metano** -890; "
        "**metanol** -726; **octano** -5 471. Massas molares: H 1, C 12, O 16 g/mol.\n\n"
        "A pergunta: qual combustível libera mais energia **por grama**?",
        "Divida a energia por mol pela massa molar: H₂ 286/2 = **143 kJ/g**; metano 890/16 ≈ 55,6; octano 5 471/114 "
        "≈ 48,0; etanol 1 368/46 ≈ 29,7; metanol 726/32 ≈ 22,7. O **hidrogênio** vence com folga. Resposta **A**.",
        {"B": "Etanol libera cerca de 29,7 kJ/g, menos que hidrogênio, metano e octano.",
         "C": "Metano libera cerca de 55,6 kJ/g, o segundo maior, mas bem abaixo de 143.",
         "D": "Metanol é o menor: cerca de 22,7 kJ/g.",
         "E": "Octano tem o maior valor **por mol** (5 471 kJ), mas sua molécula é pesada (114 g/mol): dá só 48 kJ/g."},
        "A tabela está em kJ por mol. Para comparar por grama, divida cada valor pela massa molar.",
        [cl(QUI, "Transformações Químicas e Energia", "Calor de reação", "Poder calorífico por massa"),
         cl(QUI, "Representação das transformações químicas", "Grandezas Químicas: massa, volume, mol, massa molar, "
            "constante de Avogadro", "Conversão de kJ/mol para kJ/g")],
        "comparar combustíveis pela energia por massa, convertendo de kJ/mol.",
        "o hidrogênio tem massa molar muito pequena.",
        "E é a armadilha: quem compara por mol escolhe o octano, que tem o maior número da tabela.",
        "Monte a tabela de kJ/g com a turma e discuta por que foguetes usam hidrogênio líquido.",
        "O hidrogênio verde é apontado como combustível do futuro; o desafio é armazená-lo, porque ocupa muito volume.",
        extra_prof=("ag16p_quim",)),
    "63": ficha(
        63, "adaptações das plantas da Caatinga",
        "Texto de Sadava: a **Caatinga** tem índices pluviométricos muito baixos e plantas **xerófitas**, como as "
        "**cactáceas**, adaptadas à escassez de água.\n\n"
        "A pergunta: que característica permite a sobrevivência dessas plantas?",
        "Nos cactos, as folhas viraram **espinhos**: com quase nenhuma superfície foliar, a planta **perde muito "
        "menos água** por transpiração; a fotossíntese passa para o caule verde, que armazena água. Resposta **C**.",
        {"A": "Caule subterrâneo (como na batata) armazena reservas, mas não é a adaptação típica das cactáceas citadas.",
         "B": "Raiz fasciculada é típica de gramíneas; não é a adaptação-chave à seca descrita.",
         "D": "Parênquima amilífero guarda amido; para a seca, o importante é o parênquima **aquífero**, que guarda água.",
         "E": "Toda planta precisa de estômatos para trocar gases; nos cactos eles existem e abrem à noite."},
        "Por onde a planta perde mais água? O que acontece se essa estrutura ficar minúscula?",
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses "
            "organismos a diferentes ambientes", "Xerofitismo: folhas em espinhos"),
         cl(BIO, "Ecologia e ciências ambientais", "Biomas brasileiros", "Caatinga")],
        "relacionar adaptações morfológicas das xerófitas à economia de água.",
        "o texto cita cactáceas, conhecidas pelos espinhos.",
        "D troca parênquima aquífero por amilífero; E ignora que estômatos são indispensáveis.",
        "Compare uma folha de cacto (espinho) com uma folha de planta de sombra e discuta a perda de água.",
        "A Caatinga é o único bioma exclusivamente brasileiro e enfrenta núcleos de desertificação.",
        extra_prof=("caatinga", "cam")),
    "64": ficha(
        64, "floculação no tratamento de água",
        "No tratamento de água, após peneirar e sedimentar, dissolvem-se **carbonato de sódio** e depois **sulfato "
        "de alumínio**. Precipita **hidróxido de alumínio**, pouco solúvel, que arrasta as partículas menores.\n\n"
        "A pergunta: por que a precipitação do hidróxido de alumínio é possível?",
        "O carbonato sofre **hidrólise**: CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻. Esse **equilíbrio libera OH⁻** e torna o meio "
        "**alcalino**. Os íons Al³⁺ do sulfato encontram o OH⁻ e formam Al(OH)₃, que precipita em flocos. "
        "Resposta **E**.",
        {"A": "A precipitação não depende de resfriamento; depende do OH⁻ no meio.",
         "B": "O sódio forma sais solúveis; ele não impede a solubilização do hidróxido de alumínio.",
         "C": "O sulfato não oxida nada nem produz hidroxilas; quem fornece OH⁻ é o carbonato.",
         "D": "Os flocos é que arrastam as partículas; as partículas não causam a precipitação."},
        "Para formar Al(OH)₃ é preciso OH⁻. Qual das substâncias adicionadas fornece OH⁻ à água?",
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. "
            "Solubilidade dos sais e hidrólise", "Hidrólise do carbonato"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição e tratamento de "
            "água", "Coagulação e floculação")],
        "explicar a floculação pela hidrólise básica do carbonato.",
        "a fórmula do produto (hidróxido) aponta para a necessidade de OH⁻.",
        "C inventa uma origem para as hidroxilas; exige saber que o sulfato não é oxidante aqui.",
        "Faça a floculação em sala com água barrenta, barrilha (carbonato de sódio) e sulfato de alumínio.",
        "O Marco Legal do Saneamento prevê universalizar água tratada até 2033.",
        extra_prof=("ag16p_quim", "marco_saneamento")),
    "65": ficha(
        65, "Jeca Tatu e o amarelão",
        "Anúncio do Almanaque do Biotônico (1935): Monteiro Lobato pergunta \"Jeca, por que não trabalhas?\". Jeca: "
        "\"Não é preguiça, 'seu' Lobato. É uma dor na cacunda, palpitação, uma canseira que não acaba nunca!\". "
        "Lobato: \"Sofres de **AMARELÃO** (ou opilação). Tens no sangue e nas tripas um jardim zoológico [...]\". O "
        "remédio anunciado é a **Ankilostomina**.\n\n"
        "A pergunta: a doença descrita pode ser prevenida com o quê?",
        "Amarelão é a **ancilostomíase**: as larvas do verme vivem no solo contaminado por fezes e **penetram pela "
        "pele dos pés descalços**. Chegam ao intestino e sugam sangue, causando anemia, fraqueza e pele amarelada. "
        "Prevenção: **usar calçados** (e saneamento). Resposta **A**.",
        {"B": "Inseticida combate insetos vetores (dengue, malária, doença de Chagas); o amarelão não tem inseto vetor.",
         "C": "Mosquiteiro protege de mosquitos (malária, leishmaniose).",
         "D": "Eliminar água parada previne dengue, zika e chikungunya (Aedes aegypti).",
         "E": "Trocar casa de barro por alvenaria previne a doença de Chagas (barbeiro)."},
        "O nome do remédio (Ankilostomina) dá a pista do verme. Por onde ele entra no corpo?",
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: "
            "caracterização, prevenção e profilaxia", "Ancilostomíase (amarelão)")],
        "associar a ancilostomíase à forma de transmissão e à prevenção.",
        "o anúncio dá o nome da doença e do remédio.",
        "as alternativas erradas são medidas certas para outras doenças; é preciso saber qual vale para qual.",
        "Leia o conto \"Jeca Tatuzinho\" e discuta por que Lobato mudou de opinião sobre o caipira.",
        "A ancilostomíase ainda atinge áreas sem saneamento no Brasil e no mundo.",
        extra_prof=("ancilostomiase", "jeca_tatu")),
}

salvar(PROVA, F)

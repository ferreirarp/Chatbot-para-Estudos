#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 1º dia (caderno 3 branco): fichas das questões 61 a 70 (Ciências da Natureza).

Texto e figuras conferidos nas páginas 22-25 do PDF do INEP (Q63: tabela de toques; Q66: três chaves de roda, em
cruz com braço de 20 cm, em L com 30 cm e em T com haste deslizante de 25 cm; Q67: fórmulas de cinco ácidos
graxos; Q69: tirinha de quatro quadros).
"""
from base import cl, mc, salvar
from r2013rea_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

# Links vistos nos resultados do WebSearch (22/12/2026; Firecrawl sem créditos). Descomplica: "caderno cinza", com
# texto e numeração iguais aos do caderno 3 branco.
# Letra vista no resultado: Q61 B, Q64 A, Q65 C, Q67 B ("alternativa 2", linolênico e linoleico), Q68 D, Q70 D
# (todas iguais ao gabarito). Q62, Q63, Q66, Q69: só o comentário, sem a letra: sem_letra (resposta refeita aqui).
registrar("61", "os-densimetros-instalados-nas-bombas-de-combustivel-permitem-averiguar-se-quantidade-de-agua-prese/")
registrar("62", "ha-processos-industriais-que-envolvem-reacoes-quimicas-na-obtencao-de-diversos-produtos-ou-bens-cons/",
          sem_letra=True)
registrar("63", "o-sistema-somatossensorial-nos-informa-o-que-ocorre-tanto-na-superficie-corpo-como-em-seu-interio/",
          sem_letra=True)
registrar("64", "medida-que-se-expira-sobre-uma-solucao-de-azul-de-bromotimol-e-hidroxido-de-sodio-naoh-sua-colo/")
registrar("65", "transferencia-de-genes-que-poderiam-melhorar-o-desempenho-esportivo-de-atletas-saudaveis-foi-denom/")
registrar("66", "retirar-roda-de-um-carro-e-uma-tarefa-facilitada-por-algumas-caracteristicas-da-ferramenta-utiliza/",
          sem_letra=True)
registrar("67", "qualidade-de-oleos-de-cozinha-compostos-principalmente-por-moleculas-de-acidos-graxos-pode-ser-m/")
registrar("68", "garrafas-pet-politereftalato-de-etileno-tem-sido-utilizadas-em-mangues-onde-larvas-de-ostras-e/")
registrar("69", "quais-sao-os-processos-de-propagacao-de-calor-relacionados-fala-de-cada-personagem/", sem_letra=True)
registrar("70", "o-marmore-e-um-material-empregado-para-revestimento-de-pisos-e-um-de-seus-principais-constituintes-e/")

MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
CALOR = "O calor e os fenômenos térmicos"
MAT = "Materiais, suas propriedades e usos"
AGUA = "Água"
CARB = "Compostos de Carbono"
QAMB = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
MOL = "Moléculas, células e tecidos"
IDENT = "Identidade dos seres vivos"

F = {
    "61": mc(
        "Texto (ANP, 2011): os densímetros das bombas de combustível permitem verificar se a quantidade de água no álcool hidratado está dentro do permitido pela Agência Nacional do Petróleo. O volume máximo de água no álcool é de **4,9%**. A densidade da água é **1,00 g/cm³** e a do álcool anidro (sem água), **0,80 g/cm³**.\n\nQue leitura do densímetro corresponderia à fração máxima permitida de água?",
        "Pense em 100 cm³ de álcool hidratado: **4,9 cm³ de água** e **95,1 cm³ de álcool**.\n\n- Massa de água: 4,9 × 1,00 = 4,9 g.\n- Massa de álcool: 95,1 × 0,80 = 76,08 g.\n- Massa total: cerca de 81,0 g em 100 cm³.\n\nDensidade = 81,0 / 100 ≈ **0,81 g/cm³**. Resposta **B**.",
        {"A": "0,20 é a diferença entre as duas densidades, não a densidade da mistura.",
         "C": "0,90 seria a média simples das duas densidades, como se a mistura tivesse metade de água.",
         "D": "0,99 seria a densidade de uma mistura com quase só água.",
         "E": "1,80 é a soma das duas densidades; a mistura não pode ser mais densa que a água pura."},
        "Em 100 cm³ da mistura, quantos cm³ são de água e quantos de álcool? Qual é a massa de cada parte?",
        recs("61"),
        [cl(QUI, MAT, "Propriedades de materiais", "Densidade de misturas"),
         cl(QUI, AGUA, "Concentração das soluções", "Porcentagem em volume no álcool hidratado")],
        prof("61",
             "calcular a densidade de uma mistura a partir das porcentagens e das densidades dos componentes.",
             "a resposta tem de ficar entre 0,80 e 1,00, perto de 0,80, o que elimina A, C, D e E.",
             "o aluno precisa fazer a média ponderada, e não a média simples das densidades."),
        "Peça que os alunos calculem a densidade de misturas de álcool e água com 10%, 30% e 50% de água e façam um gráfico.",
        "A fiscalização da qualidade dos combustíveis nos postos segue a cargo da ANP.",
        recsp("61"),
        fontes("61")),
    "62": mc(
        "Há processos industriais que usam reações químicas para obter produtos. Em algumas etapas, os catalisadores químicos tradicionais têm sido substituídos, quando possível, por **enzimas**.\n\nEm processos industriais, uma vantagem de trocar catalisadores químicos tradicionais por enzimas vem do fato de as enzimas serem o quê?",
        "Enzimas são **proteínas**, ou seja, **compostos orgânicos**, produzidos por seres vivos. Ao fim do uso, elas podem ser decompostas por microrganismos: são **biodegradáveis**. Isso reduz o impacto dos resíduos industriais. Resposta **B**.",
        {"A": "Enzimas, como todo catalisador, não são consumidas na reação; são recuperadas ao final.",
         "C": "Enzimas são muito específicas: cada uma atua sobre determinados substratos.",
         "D": "Enzimas são sensíveis à temperatura: o calor excessivo as desnatura.",
         "E": "Enzimas não são substratos; elas atuam sobre os substratos."},
        "De que tipo de molécula as enzimas são feitas? O que acontece com elas quando são descartadas no ambiente?",
        recs("62"),
        [cl(QUI, CARB, "Proteínas e enzimas", "Enzimas como catalisadores biodegradáveis"),
         cl(QUI, "Dinâmica das Transformações Químicas", "Fatores que alteram a velocidade de reação: concentração, pressão, temperatura e catalisador", "Catálise enzimática na indústria")],
        prof("62",
             "identificar o caráter orgânico e biodegradável das enzimas como vantagem ambiental na indústria.",
             "as alternativas A, C, D e E contrariam propriedades conhecidas das enzimas.",
             "o aluno precisa lembrar várias propriedades das enzimas (especificidade, sensibilidade ao calor, não consumo) para eliminar as erradas."),
        "Mostre rótulos de sabão em pó \"com enzimas\" e discuta por que elas ajudam a remover manchas de gordura e proteína.",
        "Enzimas são usadas na produção de detergentes, alimentos e biocombustíveis.",
        recsp("62"),
        fontes("62")),
    "63": mc(
        "Experiência (C. W. P. Diniz, 2004): com os olhos vendados, uma pessoa recebeu toques das **duas pontas de um compasso** em várias partes do corpo e a diferentes distâncias entre as pontas. Anotou-se se ela sentia **um ou dois toques**.\n\n| Distância (cm) | 6 | 5 | 3,5 | 2,5 | 1 | 0,5 | < 0,5 |\n|---|---|---|---|---|---|---|---|\n| Costas | 2 | 2 | 1 | 1 | 1 | 1 | 1 |\n| Panturrilha | 2 | 1 | 1 | 1 | 1 | 1 | 1 |\n| Antebraço | 2 | 2 | 1 | 1 | 1 | 1 | 1 |\n| Polegar | 2 | 2 | 2 | 2 | 2 | 2 | 2 |\n| Indicador | 2 | 2 | 2 | 2 | 2 | 2 | 2 |\n\nAs diferenças entre as regiões do corpo mostram o que sobre a densidade dos receptores?",
        "No **polegar e no indicador**, a pessoa sente **dois toques** mesmo com as pontas a menos de 0,5 cm. Nas costas, na panturrilha e no antebraço, a partir de 3,5 cm (ou 5 cm, na panturrilha) ela já sente só um toque. Isso mostra que a densidade de receptores **não é a mesma** no corpo: os dedos têm **mais receptores** e, por isso, **maior capacidade de discriminação**. Resposta **A**.",
        {"B": "A tabela mostra grande diferença entre as regiões, e o indicador tem a maior sensibilidade, não a menor.",
         "C": "A diferença entre as regiões é grande, e costas e antebraço são das regiões menos sensíveis.",
         "D": "Panturrilha e costas estão entre as regiões menos sensíveis da tabela.",
         "E": "A densidade não se equivale, e costas e antebraço não são as regiões mais sensíveis."},
        "Em qual parte do corpo a pessoa ainda sente dois toques com as pontas bem próximas? O que isso indica sobre a quantidade de receptores ali?",
        recs("63"),
        [cl(BIO, IDENT, "Embriologia, anatomia e fisiologia humana", "Receptores do tato e discriminação de dois pontos"),
         cl(BIO, IDENT, "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Sistema sensorial")],
        prof("63",
             "interpretar a tabela para concluir que a densidade de receptores táteis varia no corpo e é maior nos dedos.",
             "a tabela mostra com clareza que polegar e indicador sentem dois toques em todas as distâncias.",
             "as alternativas combinam duas afirmações (densidade igual ou diferente; regiões mais sensíveis), e é preciso conferir as duas."),
        "Repita a experiência em duplas com um clipe aberto em U e régua, testando dedos, palma, antebraço e costas, e montem uma tabela da turma.",
        "O sistema Braille de leitura usa a alta sensibilidade das pontas dos dedos.",
        recsp("63"),
        fontes("63")),
    "64": mc(
        "Texto (A. Arroio e colegas, Química Nova na Escola, 2006): ao expirar sobre uma solução de **azul de bromotimol** e **hidróxido de sódio** (NaOH), a cor azul vai mudando. O azul de bromotimol é um indicador: **azul** em meio básico, **verde** em meio neutro e **amarelo** em meio ácido. O CO₂ expirado reage com a água e forma ácido carbônico, que reage com o NaOH formando bicarbonato de sódio:\n\nCO₂ + H₂O → H₂CO₃\nH₂CO₃ + NaOH → NaHCO₃ + H₂O\n\nO que a pessoa vai observar enquanto expira na solução?",
        "No início, a solução é **básica** (NaOH): cor **azul**. O ácido carbônico vai **neutralizando** o NaOH, e o pH cai até ficar **neutro**: cor **verde**. Continuando a expirar, sobra **ácido carbônico em excesso**, e o meio fica **ácido**: cor **amarela**. Resposta **A**.",
        {"B": "A mudança não é brusca: antes de ficar amarela, a solução passa pelo verde, quando o meio fica neutro.",
         "C": "O meio começa básico (tem NaOH), não neutro, e o ácido carbônico muda o pH.",
         "D": "Adicionar ácido diminui o pH; a solução não volta ao azul.",
         "E": "A solução fica verde antes de ficar amarela, e o NaOH é consumido, não neutraliza o ácido depois."},
        "Qual é a cor no início, quando há NaOH? O que acontece com o pH à medida que o ácido carbônico se forma?",
        recs("64"),
        [cl(QUI, AGUA, "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Indicador azul de bromotimol e neutralização"),
         cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Variação do pH com o CO₂")],
        prof("64",
             "acompanhar a variação de pH e de cor do indicador durante a neutralização e o excesso de ácido.",
             "o texto dá as cores do indicador para cada faixa de pH.",
             "o aluno precisa perceber que o meio passa pelo neutro antes de ficar ácido."),
        "Faça o experimento com extrato de repolho roxo e água com um pouco de bicarbonato: soprando com um canudo, a cor muda.",
        "O aumento do CO₂ dissolvido nos oceanos diminui o pH da água do mar, um processo chamado acidificação dos oceanos.",
        recsp("64"),
        fontes("64")),
    "65": mc(
        "Texto (G. G. Artoli e colegas, Revista Brasileira de Medicina Esportiva, 2007): a transferência de genes que poderiam melhorar o desempenho de atletas saudáveis foi chamada de **doping genético**. Inserido no genoma do atleta, o gene se expressaria, gerando um produto do próprio organismo capaz de melhorar o desempenho.\n\nQual é um risco do uso dessa biotecnologia?",
        "Ao inserir um gene no genoma, **não se sabe ao certo** onde ele vai se encaixar, quanto vai ser expresso nem que efeitos vai ter em outras funções do corpo. Há **falta de controle sobre a expressão fenotípica** do atleta, com riscos à saúde. Resposta **C**.",
        {"A": "O objetivo do doping genético é melhorar o condicionamento; o risco não é piorá-lo.",
         "B": "O doping genético é uma alternativa aos anabolizantes; o texto não fala de estímulo ao uso deles.",
         "D": "Lesões da prática esportiva habitual não são um risco específico do doping genético.",
         "E": "O texto não menciona limitação das adaptações do treino."},
        "Depois que um gene é inserido no genoma, é possível controlar exatamente quanto ele será expresso e que efeitos terá?",
        recs("65"),
        [cl(BIO, MOL, "Aspectos éticos relacionados ao desenvolvimento biotecnológico", "Doping genético"),
         cl(BIO, MOL, "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Terapia gênica e expressão de genes inseridos")],
        prof("65",
             "reconhecer a imprevisibilidade da expressão gênica como risco do doping genético.",
             "a alternativa C é a única ligada à genética.",
             "o aluno precisa entender a diferença entre inserir um gene e controlar seus efeitos."),
        "Organize um debate sobre limites éticos da manipulação genética no esporte e na medicina.",
        "A Agência Mundial Antidopagem proíbe o doping genético, e o tema segue em discussão no esporte.",
        recsp("65"),
        fontes("65")),
    "66": mc(
        "Retirar a roda de um carro depende de algumas características da ferramenta, a **chave de roda**. A figura mostra três modelos:\n\n- **Modelo 1:** chave em cruz, com quatro braços; cada braço mede **20 cm** a partir do centro.\n- **Modelo 2:** chave em L, com cabo de **30 cm**.\n- **Modelo 3:** chave em T, com haste de **25 cm** que desliza.\n\nEm condições usuais, qual modelo permite retirar a roda com menos esforço?",
        "Girar o parafuso depende do **momento (torque)** da força: força × distância ao eixo.\n\n- **Modelo 1:** a pessoa usa as duas mãos em braços opostos, empurrando um para cima e o outro para baixo. Essas duas forças formam um **binário**, com distância de 20 + 20 = **40 cm** entre elas: torque = 40·F.\n- **Modelo 2:** uma força na ponta do cabo: torque = 30·F.\n- **Modelo 3:** a haste tem 25 cm no total; o torque é no máximo 25·F.\n\nO modelo 1 dá o maior torque com a mesma força. Resposta **B**.",
        {"A": "O modelo 1 é o mais vantajoso, mas porque o momento é maior, não menor.",
         "C": "O braço de 30 cm do modelo 2 é menor que a distância de 40 cm entre as mãos no modelo 1.",
         "D": "Mesmo deslizando, a haste de 25 cm não supera o binário do modelo 1.",
         "E": "O momento produzido no modelo 3 é o menor dos três."},
        "Com quantas mãos se usa a chave em cruz? Qual é a distância entre as duas mãos?",
        recs("66"),
        [cl(FIS, MOV, "Momento de uma força (torque)", "Binário de forças na chave de roda"),
         cl(FIS, MOV, "Condições de equilíbrio estático de ponto material e de corpos rígidos", "Alavancas e braço de força")],
        prof("66",
             "comparar os momentos produzidos pelas três chaves, reconhecendo o binário na chave em cruz.",
             "as medidas estão na figura, e as contas são simples.",
             "o aluno tende a escolher o maior cabo (30 cm) se não perceber que, na chave em cruz, as duas mãos agem a 40 cm uma da outra."),
        "Peça que os alunos tentem abrir uma porta empurrando perto da dobradiça e longe dela, e expliquem a diferença com o conceito de torque.",
        "Ferramentas como chaves de boca, alicates e maçanetas usam o mesmo princípio do torque.",
        recsp("66"),
        fontes("66")),
    "67": mc(
        "A qualidade de óleos de cozinha, formados principalmente por ácidos graxos, pode ser medida pelo **índice de iodo**: quanto **maior o grau de insaturação** da molécula, maior o índice de iodo e **melhor a qualidade** do óleo. A figura mostra as fórmulas de cinco ácidos graxos:\n\n- **ácido palmítico:** cadeia sem ligações duplas;\n- **ácido esteárico:** cadeia sem ligações duplas;\n- **ácido oleico:** cadeia com **1** ligação dupla;\n- **ácido linoleico:** cadeia com **2** ligações duplas;\n- **ácido linolênico:** cadeia com **3** ligações duplas.\n\nQuais dois compostos dão melhor qualidade aos óleos?",
        "Insaturação é a presença de **ligações duplas** entre carbonos na cadeia. Os mais insaturados são o **linolênico (3 duplas)** e o **linoleico (2 duplas)**. Eles têm o maior índice de iodo e, segundo o texto, dão a melhor qualidade. Resposta **B**.",
        {"A": "O esteárico não tem ligações duplas (é saturado), e o oleico tem só uma.",
         "C": "Palmítico e esteárico são saturados: são os de pior qualidade pelo critério do texto.",
         "D": "O linolênico é o mais insaturado, mas o palmítico é saturado.",
         "E": "O linolênico é o mais insaturado, mas o esteárico é saturado."},
        "Conte as ligações duplas em cada fórmula. Quais dois ácidos têm mais?",
        recs("67"),
        [cl(QUI, CARB, "Óleos e gorduras, sabões e detergentes sintéticos", "Ácidos graxos saturados e insaturados"),
         cl(QUI, CARB, "Características gerais dos compostos orgânicos", "Ligações duplas e insaturação da cadeia")],
        prof("67",
             "identificar os ácidos graxos mais insaturados contando as ligações duplas nas fórmulas.",
             "o texto explica o critério (mais insaturação, melhor qualidade).",
             "o aluno precisa reconhecer as ligações duplas nas fórmulas em linha (zigue-zague)."),
        "Mostre rótulos de óleos (soja, canola, oliva) e manteiga e compare as quantidades de gorduras saturadas e insaturadas.",
        "Rótulos de alimentos no Brasil informam as quantidades de gorduras saturadas, o que ajuda a comparar produtos.",
        recsp("67"),
        fontes("67")),
    "68": mc(
        "Texto de F. Galembeck (Ciência Hoje, 2011): **garrafas PET** (politereftalato de etileno) têm sido usadas em **mangues**, onde larvas de ostras e mariscos se prendem ao plástico. As garrafas são retiradas, limpas e levadas para \"fazendas\" de criação no mar.\n\nPor que o uso do PET é vantajoso nessa aplicação?",
        "As garrafas ficam muito tempo no mangue e depois no mar, expostas ao **sol**, à **água salobra** (mistura de água doce e salgada) e a **microrganismos**. O PET **resiste** a tudo isso sem se desfazer, então serve de suporte duradouro para as larvas. Resposta **D**.",
        {"A": "O uso das garrafas no mangue não diminui o consumo de plástico; reaproveita garrafas já usadas.",
         "B": "O PET resiste bem, mas tem densidade baixa, não alta.",
         "C": "O PET não se decompõe em petróleo.",
         "E": "O PET não é biodegradável; se fosse, se desfaria no mangue."},
        "A que condições as garrafas ficam expostas no mangue e no mar? O que o material precisa aguentar?",
        recs("68"),
        [cl(QUI, CARB, "Noções básicas sobre polímeros", "PET: resistência e durabilidade"),
         cl(QUI, QAMB, "Contaminação e proteção do ambiente", "Reaproveitamento de garrafas PET na maricultura")],
        prof("68",
             "relacionar as propriedades do PET (resistência ao sol, à água e a microrganismos) ao seu uso no mangue.",
             "o texto descreve as condições do ambiente onde a garrafa fica.",
             "a alternativa E atrai pela ideia de aderência; o aluno precisa saber que o PET não é biodegradável."),
        "Peça que os alunos pesquisem o tempo de decomposição de diferentes materiais (papel, PET, vidro, metal) e montem uma linha do tempo.",
        "A durabilidade do PET, vantajosa nesse uso, é também o que torna o descarte de garrafas um problema nos oceanos.",
        recsp("68"),
        fontes("68")),
    "69": mc(
        "Tirinha em quatro quadros com dois personagens. No primeiro, um deles diz: \"Então veja, é o **calor do Sol** que nos mantém aquecidos\". No segundo, o outro responde: \"Não completamente...\". No terceiro, o primeiro pergunta: \"Como assim, não completamente?!\". No quarto, o segundo responde: \"**Luvas!**\".\n\nQue processos de propagação de calor estão relacionados à fala de cada personagem?",
        "**Primeira fala (Sol):** o calor do Sol chega à Terra atravessando o espaço vazio, por **ondas eletromagnéticas**: é a **irradiação**.\n\n**Segunda fala (luvas):** as luvas são feitas de materiais **isolantes**, que dificultam a passagem de calor por **contato** entre a mão e o ar frio: é a **condução**.\n\nResposta **E**.",
        {"A": "O calor do Sol não chega por convecção, que precisa de um fluido em movimento; no espaço não há ar.",
         "B": "O calor do Sol não chega por convecção; e a luva tem a ver com condução, não com irradiação.",
         "C": "O calor do Sol não chega por condução, que precisa de contato entre materiais.",
         "D": "A irradiação está certa para o Sol, mas as luvas reduzem a condução, não a convecção."},
        "Entre o Sol e a Terra existe ar ou matéria? Então como o calor viaja até aqui? E as luvas dificultam a passagem de calor por qual processo?",
        recs("69"),
        [cl(FIS, CALOR, "Transferência de calor e equilíbrio térmico", "Irradiação e condução"),
         cl(FIS, CALOR, "Condução do calor", "Isolantes térmicos em roupas")],
        prof("69",
             "associar o calor do Sol à irradiação e o uso de luvas à redução da condução.",
             "a irradiação do Sol é um exemplo muito trabalhado em sala.",
             "o aluno precisa interpretar a fala \"Luvas!\" e ligá-la a um processo de propagação."),
        "Peça que os alunos classifiquem situações do dia a dia (panela no fogo, ventilador, sol na pele, cobertor) pelo processo de propagação de calor.",
        "Roupas de inverno usam materiais que prendem ar, um bom isolante térmico.",
        recsp("69"),
        fontes("69")),
    "70": mc(
        "O **mármore** é usado para revestir pisos, e um de seus principais componentes é o **carbonato de cálcio** (CaCO₃). Na limpeza desses pisos com solução **ácida**, ocorre **efervescência** (formação de bolhas).\n\nQual gás é liberado nessa efervescência?",
        "O carbonato reage com o ácido formando **ácido carbônico** (H₂CO₃), que se decompõe em água e **gás carbônico**:\n\nCaCO₃ + 2 H⁺ → Ca²⁺ + H₂O + **CO₂**\n\nAs bolhas são de **dióxido de carbono**. Resposta **D**.",
        {"A": "A reação não libera oxigênio.",
         "B": "Hidrogênio se forma na reação de ácidos com metais, não com carbonatos.",
         "C": "O cloro não faz parte dos reagentes de carbonato e ácido em geral.",
         "E": "O monóxido de carbono vem da queima incompleta de combustíveis, não dessa reação."},
        "Que elementos tem o carbonato de cálcio? Que gás pode se formar com o carbono e o oxigênio do carbonato?",
        recs("70"),
        [cl(QUI, "Transformações Químicas", "Evidências de transformações químicas", "Efervescência na reação de carbonato com ácido"),
         cl(QUI, AGUA, "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Reação de ácidos com carbonatos")],
        prof("70",
             "identificar o CO₂ como o gás liberado na reação de carbonato com ácido.",
             "a mesma reação aparece no vinagre com bicarbonato, já conhecida dos alunos.",
             "o aluno pode confundir com a reação de ácidos com metais, que libera hidrogênio."),
        "Pingue vinagre sobre um pedaço de giz de calcário, casca de ovo ou mármore e observe as bolhas.",
        "Produtos de limpeza ácidos podem danificar pisos de mármore e granito, por isso os fabricantes recomendam produtos neutros.",
        recsp("70"),
        fontes("70")),
}

salvar(PROVA, F)

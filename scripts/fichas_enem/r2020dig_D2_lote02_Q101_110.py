#!/usr/bin/env python3
"""ENEM 2020 digital, 2º dia (caderno 7, azul): fichas das questões 101 a 110 (Ciências da Natureza).

Contas conferidas antes de gravar:
- Q101: propanal C3H6O; enol (prop-1-en-1-ol) C3H6O (C). Ciclopropanona C3H4O (A); propanona C3H6O, isômero de função
  sem ser tautômero (B); but-2-en-1-ol C4H8O (D); butanal C4H8O (E).
- Q102: algas -> moluscos -> aves: aves como consumidores de 2ª ordem (menor nível); maior: algas -> insetos ->
  copépodes -> peixes -> aves (4ª ordem).
- Q104: 10 km/L -> 0,1 L/km = 70 g de octano = 0,614 mol; 8 CO2 por octano: 4,91 mol x 44 = 216 g/km;
  216/130 = 1,66 -> 66% maior (E). 130/216 = 0,60 (B, razão invertida); 70 g de octano / 130 = 0,54 -> 46% menor (C);
  sem o 8: 27 g/km, 27/130 = 0,21 -> 79% menor (A); 1 L (700 g) sem o 8: 270 g, 270/130 = 2,08 -> 108% maior (D).
- Q106: ramo mais curto a partir do ancestral mais próximo é o da vaca (figura).
"""
from base import cl, mc, salvar
from r2020dig_D2_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar, topico

# Firecrawl sem créditos em 31/12/2026: endereços das páginas do Descomplica vistos no WebSearch (31/12; 6 buscas).
# Mesma numeração do caderno azul. Letra só em resumo automático da busca (Q101 C, Q102 B, Q106 E, Q107 E, Q108 B,
# Q109 D, Q110 B): todas ficam com sem_letra=True.
for _k, _f in (("101", "os-feromonios-de-insetos-sao-substancias-responsaveis-pela-comunicacao-quimica-entre-esses-individuo/"),
               ("102", "o-menor-nivel-trofico-ocupado-pelas-aves-e-aquele-qual-elas-participam-como-consumidores-de/"),
               ("103", "consequencia-vazamento-dessa-mistura-na-produtividade-primaria-ecossistema-e-oa/"),
               ("104", "diferenca-de-emissao-de-co2-dos-carros-desse-fabricante-em-relacao-ao-limite-estabelecido-na-uniao/"),
               ("105", "quais-sao-direcao-e-o-sentido-da-aceleracao-carro/"),
               ("106", "alteracoes-no-genoma-podem-ser-ocasionadas-por-falhas-nos-mecanismos-de-copia-e-manutencao-dna/"),
               ("107", "qual-dos-materiais-e-o-recomendado-para-manter-um-alimento-aquecido-por-um-maior-intervalo-de-tempo/"),
               ("108", "nas-ultimas-decadas-varios-paises-inclusive-o-brasil-tem-testemunhado-uma-grande-proliferacao-de/"),
               ("109", "qual-estrutura-vegetal-carregada-pelos-insetos-esta-diretamente-relacionada-ao-incremento/"),
               ("110", "reflorestamento-e-uma-acao-ambiental-que-visa-repovoar-areas-que-tiveram-vegetacao-removida/")):
    registrar(_k, _f, sem_letra=True)

# Conteúdos (exatamente como em data/enem/taxonomia.json)
CARB = "Compostos de Carbono"
REP = "Representação das transformações químicas"
QCOT = "Energias Químicas no Cotidiano"
QTEC = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
EQ = "Transformação Química e Equilíbrio"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
CAL = "O calor e os fenômenos térmicos"
ECO = "Ecologia e ciências ambientais"
IDENT = "Identidade dos seres vivos"
EVO = "Origem e evolução da vida"
HERED = "Hereditariedade e diversidade da vida"
QV = "Qualidade de vida das populações humanas"

SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."


def T(prefixo):
    return topico("CN", prefixo)


F = {
    "101": mc(
        "Os feromônios são substâncias de comunicação química entre insetos. Extraí-los para usar na lavoura no lugar de pesticidas é inviável, porque eles existem em concentração muito baixa; uma saída é sintetizar em laboratório o feromônio ou um isômero com a mesma atividade. O feromônio do enunciado é o **propanal** (CH₃–CH₂–CHO, um aldeído de três carbonos), e o substituto deve ser o seu **tautômero**.\n\nA pergunta: que substância representa esse substituto?",
        "**Tautomeria** é um tipo de isomeria em que um átomo de hidrogênio muda de lugar e a ligação dupla se desloca, num equilíbrio entre duas formas. Num aldeído, o H do carbono vizinho ao C=O passa para o oxigênio, e a dupla vai para entre os dois carbonos: forma-se um **enol** (OH ligado a um carbono de dupla ligação).\n\nPara o propanal, o tautômero é o **CH₃–CH=CH–OH** (prop-1-en-1-ol), com a mesma fórmula C₃H₆O. É a estrutura da alternativa **C**.",
        {"A": "A ciclopropanona tem fórmula C₃H₄O (dois hidrogênios a menos): não é isômero do propanal.",
         "B": "A propanona (acetona) tem a mesma fórmula C₃H₆O e é isômero de função do propanal, mas não é seu tautômero: o enol do propanal não se converte em acetona.",
         "D": "Essa estrutura é um álcool com quatro carbonos (C₄H₈O); o OH não está no carbono da dupla, então não é enol, e nem é isômero do propanal.",
         "E": "O butanal tem quatro carbonos (C₄H₈O): é outro aldeído da mesma família, não um isômero."},
        "Conte os carbonos e os hidrogênios de cada estrutura. Qual delas tem a mesma fórmula do propanal e um OH ligado ao carbono de uma dupla?",
        recs("101"),
        [cl(QUI, CARB, T("Estrutura e propriedades de compostos orgânicos oxigenados"), "Tautomeria aldeído-enol"),
         cl(QUI, QTEC, T("Química na agricultura"), "Feromônios sintéticos no controle de pragas")],
        prof("101",
             "reconhecer o enol tautômero de um aldeído a partir da estrutura em bastão.",
             "a fórmula molecular elimina logo A, D e E; só sobram duas estruturas com C₃H₆O.",
             "B (acetona) tem a mesma fórmula e também é isômero; é preciso saber que tautomeria envolve um enol, não qualquer isômero de função.",
             "A H27 pede avaliar propostas de intervenção no meio ambiente aplicando conhecimentos químicos, observando riscos ou benefícios; aqui o passo decisivo é aplicar o conceito de tautomeria para escolher o substituto sintético do feromônio."),
        "Desenhe no quadro o equilíbrio aldeído ⇌ enol e o equilíbrio cetona ⇌ enol para a acetona, mostrando que os dois enóis são diferentes.",
        "Armadilhas com feromônios sintéticos são usadas no Brasil no monitoramento de pragas, como a mosca-das-frutas e a broca-da-cana, para reduzir o uso de inseticidas.",
        recsp("101"),
        fontes("101")),
    "102": mc(
        "Uma teia alimentar tem algas na base; insetos, copépodes e moluscos comem algas; insetos também servem de alimento a copépodes; peixes comem insetos, copépodes e moluscos; e as aves comem peixes e moluscos. Fungos e bactérias decompõem todos.\n\nA pergunta: no **menor** nível trófico em que aparecem, as aves são consumidoras de que ordem?",
        "Procure a cadeia **mais curta** que chega às aves:\n- algas (produtores) → moluscos (consumidores de 1ª ordem) → aves (**consumidores de 2ª ordem**).\n\nEm cadeias mais longas, as aves ocupam níveis mais altos (por exemplo, algas → insetos → copépodes → peixes → aves, como consumidoras de 4ª ordem). Mas a pergunta pede o menor nível. Resposta **B**.",
        {"A": "Para ser consumidora de 1ª ordem, a ave teria de comer algas diretamente; na teia não há seta das algas para as aves.",
         "C": "As aves são consumidoras de 3ª ordem em cadeias como algas → moluscos → peixes → aves, mas esse não é o menor nível que ocupam.",
         "D": "A 4ª ordem aparece na cadeia mais longa (algas → insetos → copépodes → peixes → aves): é o maior nível das aves, não o menor.",
         "E": "Nenhuma cadeia da teia é longa o suficiente para colocar as aves como consumidoras de 5ª ordem."},
        "Comece pelas algas e siga as setas pelo caminho mais curto até as aves. Quantos passos você deu?",
        recs("102"),
        [cl(BIO, ECO, T("A comunidade biológica"), "Níveis tróficos numa teia alimentar")],
        prof("102",
             "identificar o nível trófico mínimo de um organismo que ocupa vários níveis numa teia alimentar.",
             "a teia é pequena e as setas mostram claramente quem come quem.",
             "as aves aparecem em várias cadeias, e o aluno pode responder pelo caminho mais visível (via peixes, C) em vez do mais curto; é preciso ainda contar os produtores fora das ordens de consumidores.",
             "A H14 pede identificar padrões em fenômenos e processos vitais dos organismos, como manutenção do equilíbrio interno, defesa, relações com o ambiente, sexualidade, entre outros; aqui o passo decisivo é identificar as relações alimentares das aves com o ambiente e o nível trófico que elas ocupam."),
        "Peça que a turma escreva todas as cadeias possíveis da teia que terminam nas aves e indique, em cada uma, a ordem de consumo delas.",
        "Garças e biguás são aves comuns em rios, lagoas e manguezais do Brasil e se alimentam principalmente de peixes.",
        recsp("102"),
        fontes("102")),
    "103": mc(
        "A perfuração de poços de petróleo no mar soterra o leito, contamina a água e aumenta a turbidez. Os vazamentos prejudicam o metabolismo dos organismos aquáticos e as cadeias alimentares. O petróleo é uma mistura oleosa, escura e **menos densa que a água**.\n\nA pergunta: qual é a consequência do vazamento para a **produtividade primária** do ecossistema?",
        "Produtividade primária é a produção de matéria orgânica pelos **produtores**, no mar sobretudo o **fitoplâncton**, por meio da fotossíntese. Como o petróleo é menos denso que a água, ele **flutua** e forma uma camada escura na superfície, que **bloqueia a passagem de luz**. A zona fótica (camada iluminada, onde há fotossíntese) fica reduzida, e a atividade do fitoplâncton cai. Resposta **A**.",
        {"B": "A intoxicação de animais filtradores acontece, mas eles são consumidores; o efeito não é sobre a produtividade primária.",
         "C": "O zooplâncton também é consumidor; acúmulo de óleo nele não mede a produção dos produtores.",
         "D": "A morte de peixes por obstrução das brânquias atinge consumidores, não os produtores.",
         "E": "O soterramento dos organismos bentônicos vem da perfuração, não do vazamento; e esses organismos não são os principais produtores do mar aberto."},
        "Quem faz a produtividade primária no mar? Do que esses organismos precisam, e o que a mancha de óleo faz com isso?",
        recs("103"),
        [cl(BIO, ECO, T("Fluxo de energia"), "Produtividade primária e fitoplâncton"),
         cl(QUI, QTEC, T("Contaminação e proteção"), "Vazamento de petróleo no mar")],
        prof("103",
             "relacionar a densidade e a cor do petróleo à redução da luz e, com ela, da fotossíntese do fitoplâncton.",
             "o texto dá as duas pistas físicas (escuro e menos denso que a água) e a pergunta usa o termo \"produtividade primária\".",
             "todas as alternativas descrevem efeitos reais da poluição por petróleo; o aluno precisa saber que produtividade primária se refere só aos produtores.",
             "A H10 pede analisar perturbações ambientais, identificando fontes, transporte e(ou) destino dos poluentes ou prevendo efeitos em sistemas naturais, produtivos ou sociais; aqui o passo decisivo é prever o efeito do óleo flutuante sobre os produtores do sistema marinho."),
        "Coloque óleo escuro sobre água num recipiente transparente e ilumine por cima: peça que a turma observe a luz que chega ao fundo, com e sem a camada de óleo.",
        "Em 2019, manchas de óleo atingiram centenas de praias do litoral do Nordeste brasileiro, num dos maiores desastres ambientais da costa do país.",
        recsp("103"),
        fontes("103")),
    "104": mc(
        "A combustão completa de combustíveis fósseis produz água e CO₂ (44 g/mol). Desde 2012, a União Europeia limita a emissão média dos carros de cada fabricante a **130 g de CO₂ por quilômetro**. Considere que os carros de um fabricante fazem, em média, **10 km por litro** de gasolina, formada só por octano (C₈H₁₈, 114 g/mol), com densidade de **0,70 kg/L**.\n\nA pergunta: qual é a diferença entre a emissão desses carros e o limite europeu?",
        "1. Gasolina gasta em 1 km: 1 ÷ 10 = 0,1 L, que pesa 0,1 × 700 g = **70 g de octano**.\n2. Combustão: C₈H₁₈ + 25/2 O₂ → **8 CO₂** + 9 H₂O. Então 114 g de octano dão 8 × 44 = 352 g de CO₂.\n3. Para 70 g: 70 × 352 ÷ 114 ≈ **216 g de CO₂ por km**.\n4. Comparação: 216 ÷ 130 ≈ 1,66, ou seja, a emissão é **66% maior** que o limite. Resposta **E**.",
        {"A": "Sai de esquecer que cada octano forma 8 CO₂: 70 × 44 ÷ 114 ≈ 27 g/km, cerca de 21% do limite (79% menor).",
         "B": "É a razão invertida: 130 ÷ 216 ≈ 0,60. A emissão não é \"60% menor\"; o limite é que corresponde a 60% da emissão.",
         "C": "Compara a massa de octano queimada (70 g) com o limite de CO₂: 70 ÷ 130 ≈ 0,54, ou 46% menor. Mas o limite é para o CO₂, não para o combustível.",
         "D": "Sai de usar a massa de 1 L de gasolina (700 g) em vez de 0,1 L e, ao mesmo tempo, esquecer o 8 da equação: 700 × 44 ÷ 114 ≈ 270 g, 108% acima de 130."},
        "Quanto octano o carro queima por quilômetro? E quantas moléculas de CO₂ cada molécula de octano forma?",
        recs("104"),
        [cl(QUI, REP, T("Cálculos estequiométricos"), "Massa de CO₂ emitida por quilômetro"),
         cl(QUI, QCOT, T("Impactos ambientais de combustíveis"), "Limite de emissão veicular de CO₂")],
        prof("104",
             "calcular, por estequiometria, a massa de CO₂ emitida por quilômetro e compará-la, em porcentagem, com um limite legal.",
             "todos os dados vêm no enunciado (consumo, densidade, massas molares) e a equação de combustão é conhecida.",
             "a conta tem várias etapas (volume, massa, mol, proporção 1 : 8, porcentagem); cada distrator corresponde a pular uma delas ou a inverter a razão final.",
             "A H26 pede avaliar implicações sociais, ambientais e/ou econômicas na produção ou no consumo de recursos energéticos ou minerais, identificando transformações químicas ou de energia envolvidas nesses processos; aqui o passo decisivo é quantificar a emissão de CO₂ da combustão para avaliar o cumprimento do limite ambiental."),
        "Peça que a turma refaça a conta com etanol (C₂H₆O, 46 g/mol, 0,79 kg/L) e um consumo de 7 km/L, e compare as emissões por quilômetro.",
        "A União Europeia endureceu a meta depois de 2012: para os carros novos a partir de 2021, o limite médio passou a 95 g de CO₂ por quilômetro.",
        recsp("104"),
        fontes("104")),
    "105": mc(
        "No Autódromo de Interlagos, um carro de Fórmula 1 faz a curva S do Senna numa trajetória curva, e o velocímetro marca **velocidade constante** durante todo o trecho.\n\nA pergunta: quais são a direção e o sentido da aceleração do carro?",
        "O velocímetro mostra o **módulo** da velocidade, que não muda. Mas a velocidade é um vetor, e na curva a sua **direção muda** o tempo todo. Toda mudança de velocidade exige aceleração.\n\nQuando só a direção muda, a aceleração é **centrípeta**: perpendicular à velocidade, na direção do raio (**radial**) e apontada **para o centro da curva** (para dentro). Resposta **B**.",
        {"A": "Não há aceleração para fora da curva; a sensação de ser jogado para fora vem da inércia de quem está dentro do carro.",
         "C": "A aceleração só seria nula se a velocidade não mudasse em nada; na curva, a direção da velocidade muda.",
         "D": "Uma aceleração tangencial no sentido da velocidade aumentaria o módulo da velocidade, e o velocímetro mostraria o carro mais rápido.",
         "E": "Uma aceleração tangencial contrária à velocidade faria o carro frear, e o velocímetro mostraria a velocidade caindo."},
        "O velocímetro mostra só o valor da velocidade. O que muda na velocidade quando o carro faz a curva?",
        recs("105"),
        [cl(FIS, MOV, T("Noção de força centrípeta"), "Aceleração centrípeta numa curva com velocidade constante"),
         cl(FIS, MOV, T("Casos especiais de movimentos"), "Movimento circular uniforme")],
        prof("105",
             "reconhecer que um movimento curvo com velocidade de módulo constante tem aceleração centrípeta.",
             "o enunciado diz que o velocímetro marca velocidade constante, o que elimina as acelerações tangenciais.",
             "C atrai quem confunde velocidade constante em módulo com velocidade vetorial constante; A atrai quem pensa na \"força centrífuga\" sentida pelo piloto.",
             "A H20 pede caracterizar causas ou efeitos dos movimentos de partículas, substâncias, objetos ou corpos celestes; aqui o passo decisivo é caracterizar a aceleração que causa a mudança de direção do carro na curva."),
        "Gire uma borracha presa a um barbante e solte o barbante: mostre que ela sai pela tangente, o que evidencia que era o barbante que a puxava para o centro.",
        "A curva S do Senna, em Interlagos, recebeu esse nome em homenagem ao piloto Ayrton Senna.",
        recsp("105"),
        fontes("105")),
    "106": mc(
        "As alterações no genoma surgem de falhas aleatórias na cópia e na manutenção do DNA, com uma taxa de erro mais ou menos constante a cada replicação, em qualquer espécie. Com base nisso, foi montada uma árvore filogenética de cavalo, vaca, ovelha, veado e porco, em que o **comprimento da linha horizontal** é proporcional ao tempo desde o surgimento da espécie a partir do seu ancestral mais próximo.\n\nA pergunta: que espécie é geneticamente mais parecida com o seu ancestral mais próximo?",
        "Se as mutações se acumulam num ritmo constante, **menos tempo** desde a separação significa **menos mutações** e, portanto, mais semelhança com o ancestral. Na árvore, o tempo é o comprimento do ramo de cada espécie a partir do último ponto de ramificação.\n\nO ramo mais curto é o da **vaca**, que se separou da ovelha há pouco tempo. Resposta **E**.",
        {"A": "O ramo do cavalo é o mais longo da figura: ele se separou dos outros há muito tempo e acumulou mais mutações.",
         "B": "A ovelha divide o mesmo ancestral com a vaca, mas o ramo dela é mais longo que o da vaca.",
         "C": "O ramo do veado, a partir do ancestral que divide com vaca e ovelha, é mais longo que o da vaca.",
         "D": "O porco tem um ramo longo a partir do ancestral que divide com os ruminantes."},
        "Na figura, o comprimento do traço horizontal mede tempo. Qual espécie tem o traço mais curto desde a última bifurcação?",
        recs("106"),
        [cl(BIO, IDENT, T("Sistemática e as grandes linhas"), "Leitura de árvore filogenética"),
         cl(BIO, HERED, T("Mutações gênicas"), "Relógio molecular")],
        prof("106",
             "interpretar uma árvore filogenética usando a ideia de relógio molecular (mutações acumuladas proporcionais ao tempo).",
             "o enunciado explica o que significa o comprimento dos ramos; basta comparar os traços na figura.",
             "o aluno precisa medir o ramo a partir do ancestral mais próximo de cada espécie, e não da raiz da árvore; vaca e ovelha partem do mesmo ponto, com comprimentos diferentes.",
             "A H16 pede compreender o papel da evolução na produção de padrões, processos biológicos ou na organização taxonômica dos seres vivos; aqui o passo decisivo é ler a organização das espécies na árvore e relacionar o tempo de separação ao acúmulo de mudanças no DNA."),
        "Dê à turma sequências curtas de DNA inventadas para quatro espécies e peça que contem as diferenças e montem uma árvore simples a partir delas.",
        "Técnicas de sequenciamento barato de DNA tornaram comum a reconstrução de árvores filogenéticas, usadas inclusive para acompanhar a evolução de vírus, como se fez com o SARS-CoV-2.",
        recsp("106"),
        fontes("106")),
    "107": mc(
        "Os materiais de panelas e recipientes têm condutibilidade térmica (K) diferente, e isso importa para manter o alimento quente depois de pronto. Uma tabela dá K, em kcal·h⁻¹·m⁻¹·°C⁻¹: I cobre 332,0; II alumínio 175,0; III ferro 40,0; IV vidro 0,65; V cerâmica 0,40.\n\nA pergunta: que material é o recomendado para manter um alimento aquecido por mais tempo?",
        "Para manter o alimento quente, o recipiente deve **deixar sair calor devagar**, ou seja, ser um **mau condutor térmico** (bom isolante). Quanto menor a condutibilidade térmica, mais lenta é a perda de calor. O menor valor da tabela é o da **cerâmica** (0,40). Resposta **E**.",
        {"A": "O cobre tem a maior condutibilidade da tabela: é o que perderia calor mais depressa.",
         "B": "O alumínio também é ótimo condutor; esquenta e esfria rápido.",
         "C": "O ferro conduz menos que o cobre e o alumínio, mas ainda conduz cerca de cem vezes mais que a cerâmica.",
         "D": "O vidro é mau condutor, mas sua condutibilidade (0,65) é maior que a da cerâmica (0,40)."},
        "Para guardar o calor, o material deve conduzir calor bem ou mal?",
        recs("107"),
        [cl(FIS, CAL, T("Condução do calor"), "Condutibilidade térmica de materiais de panelas")],
        prof("107",
             "usar a tabela de condutibilidade térmica para escolher o material que conserva o calor por mais tempo.",
             "a tabela já ordena os materiais e basta achar o menor valor.",
             "o aluno pode achar que \"panela boa\" é a que conduz bem e escolher o cobre, sem perceber que a função aqui é manter o calor, não esquentar rápido.",
             "A H17 pede relacionar informações apresentadas em diferentes formas de linguagem e representação usadas nas ciências físicas, químicas ou biológicas, como texto discursivo, gráficos, tabelas, relações matemáticas ou linguagem simbólica; aqui o passo decisivo é relacionar o valor de K da tabela com a função pedida no texto."),
        "Discuta com a turma por que as panelas de cozinhar costumam ser de metal e as travessas de servir, de cerâmica ou vidro, e por que o cabo das panelas é de material isolante.",
        "Panelas de barro, como as de Goiabeiras, em Vitória (ES), são usadas para servir a moqueca capixaba justamente porque mantêm o alimento quente por bastante tempo; o ofício das paneleiras é patrimônio imaterial registrado pelo Iphan.",
        recsp("107"),
        fontes("107")),
    "108": mc(
        "Nas últimas décadas, vários países, inclusive o Brasil, têm visto a proliferação de bactérias patogênicas resistentes a vários antibióticos. Hoje se destacam as **superbactérias**, que acumularam tantos genes de resistência que resistem a quase todos os antimicrobianos.\n\nA pergunta: por que essa resistência tem ocorrido?",
        "Numa população de bactérias, algumas já têm, por mutação ou por genes recebidos de outras bactérias, a capacidade de resistir a um antibiótico. Quando o antibiótico é usado, as sensíveis morrem e as **resistentes sobrevivem e se multiplicam**: o antibiótico **seleciona** as resistentes.\n\nO uso **indiscriminado** (sem receita, por tempo errado, para infecções virais, em criações de animais) aumenta muito essa seleção e espalha os genes de resistência. Resposta **B**.",
        {"A": "Bactérias sempre se multiplicaram depressa; isso acelera a seleção, mas não explica por que a resistência aumentou nas últimas décadas.",
         "C": "Plasmídeos podem carregar genes de resistência, mas a alternativa fala em genes de **virulência**, que tornam a bactéria mais agressiva, não resistente ao antibiótico.",
         "D": "As formas de transmissão explicam como a bactéria chega a uma pessoa, não por que ela resiste ao antibiótico.",
         "E": "Serviços de saúde precários podem ser focos de infecção, mas isso fala da disseminação, não da origem da resistência."},
        "O antibiótico mata todas as bactérias? Quais sobram, e o que acontece se ele for usado o tempo todo?",
        recs("108"),
        [cl(BIO, EVO, T("Teoria sintética"), "Seleção de bactérias resistentes a antibióticos"),
         cl(BIO, QV, T("Principais doenças"), "Uso racional de antibióticos")],
        prof("108",
             "explicar a resistência bacteriana como seleção favorecida pelo uso indiscriminado de antibióticos.",
             "só uma alternativa fala do uso dos antibióticos, que é o fator que seleciona as bactérias.",
             "C usa vocabulário correto da genética bacteriana (plasmídeos) e confunde virulência com resistência; A e E descrevem fatores reais de espalhamento das infecções.",
             "A H30 pede avaliar propostas de alcance individual ou coletivo, identificando aquelas que visam à preservação e a implementação da saúde individual, coletiva ou do ambiente; aqui o passo decisivo é identificar o uso indiscriminado de antibióticos como a prática que ameaça a saúde coletiva."),
        "Simule a seleção com feijões de duas cores (sensíveis e resistentes): a cada \"dose\", retire a maioria dos sensíveis, duplique os que sobraram e observe a proporção de resistentes depois de várias rodadas.",
        "Desde 2010, a Anvisa exige a retenção da receita na venda de antibióticos nas farmácias, para reduzir a automedicação.",
        recsp("108"),
        fontes("108")),
    "109": mc(
        "As plantas **fanerógamas** (com sementes: gimnospermas e angiospermas) têm grande diversidade genética, ligada às suas estruturas reprodutivas. Os insetos ajudam a manter e a aumentar essa variabilidade quando levam diretamente ao órgão reprodutivo da flor uma estrutura importante desse grupo.\n\nA pergunta: que estrutura os insetos carregam, ligada ao aumento da variabilidade genética?",
        "Os insetos levam o **grão de pólen**, que contém o gameta masculino, de uma flor para outra (**polinização**). Assim, o pólen de uma planta pode fecundar o óvulo de outra: é a **fecundação cruzada**, que mistura os genes de indivíduos diferentes e aumenta a variabilidade genética. Resposta **D**.",
        {"A": "O arquegônio é a estrutura reprodutora feminina de musgos, samambaias e gimnospermas; ele não é carregado pelos insetos.",
         "B": "O broto propaga a planta de forma vegetativa (assexuada), sem misturar genes; os descendentes são cópias da planta-mãe.",
         "C": "O fruto ajuda a dispersar as sementes depois da fecundação; não é levado ao órgão reprodutivo da flor.",
         "E": "A semente alada é dispersa pelo vento, não pelos insetos, e também já é resultado da fecundação."},
        "O que a abelha leva de uma flor para outra quando visita várias flores?",
        recs("109"),
        [cl(BIO, IDENT, T("Tipos de ciclo de vida"), "Polinização por insetos nas fanerógamas"),
         cl(BIO, HERED, T("Aspectos genéticos da formação"), "Fecundação cruzada e variabilidade genética")],
        prof("109",
             "relacionar a polinização por insetos à fecundação cruzada e à variabilidade genética das fanerógamas.",
             "a alternativa certa já traz a justificativa (\"favorece a fecundação cruzada\").",
             "as outras alternativas trazem estruturas reprodutivas reais com funções corretas, mas que não são levadas pelos insetos à flor.",
             "A H28 pede associar características adaptativas dos organismos com seu modo de vida ou com seus limites de distribuição em diferentes ambientes, em especial em ambientes brasileiros; aqui o passo decisivo é associar a polinização por insetos, uma característica adaptativa das fanerógamas, ao seu sucesso reprodutivo."),
        "Leve flores e uma lupa para que os alunos localizem anteras, pólen, estigma e ovário, e discuta como cores e néctar atraem os polinizadores.",
        "O declínio das abelhas, ligado ao uso de agrotóxicos e à perda de habitat, preocupa a agricultura brasileira, porque muitas culturas, como café, maçã e maracujá, dependem de polinizadores.",
        recsp("109"),
        fontes("109")),
    "110": mc(
        "Uma empresa vai reflorestar uma área cujo solo está **básico** e quer corrigir o pH. Tem cinco produtos: CH₃COONa, NH₄Cl, NaBr, NaOH e KCl.\n\nA pergunta: qual substância deve ser adicionada para neutralizar o solo?",
        "Para baixar o pH de um solo básico, é preciso uma substância de caráter **ácido**. Entre sais, o caráter depende da **hidrólise** dos íons:\n- o **NH₄Cl** vem de base fraca (NH₃) e ácido forte (HCl); o íon NH₄⁺ reage com a água e libera H⁺: NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺. É um **sal ácido**.\n\nEle neutraliza o excesso de OH⁻ do solo. Resposta **B**.",
        {"A": "O CH₃COONa vem de ácido fraco e base forte: o acetato capta H⁺ da água e libera OH⁻, deixando o solo ainda mais básico.",
         "C": "O NaBr vem de ácido forte e base forte: não sofre hidrólise e não muda o pH.",
         "D": "O NaOH é uma base forte: aumentaria ainda mais o pH.",
         "E": "O KCl também vem de ácido forte e base forte: é neutro e não corrige o pH."},
        "Para um solo básico, precisa-se de algo ácido. Qual desses sais vem de uma base fraca e de um ácido forte?",
        recs("110"),
        [cl(QUI, EQ, T("Produto iônico da água"), "Hidrólise de sais e correção do pH do solo")],
        prof("110",
             "prever o caráter ácido, básico ou neutro de sais pela hidrólise e escolher o que corrige um solo básico.",
             "NaOH é reconhecido logo como base; os sais de ácido e base fortes (NaBr, KCl) podem ser eliminados juntos.",
             "nenhum dos produtos é um ácido \"clássico\"; o aluno precisa saber analisar a origem de cada sal para achar o caráter ácido do NH₄Cl.",
             "A H4 pede avaliar propostas de intervenção no ambiente, considerando a qualidade da vida humana ou medidas de conservação, recuperação ou utilização sustentável da biodiversidade; aqui o passo decisivo é avaliar qual produto torna viável a recuperação da vegetação ao corrigir o pH do solo."),
        "Teste com indicador (como extrato de repolho roxo) soluções de cloreto de amônio, acetato de sódio e cloreto de sódio, e peça que a turma explique as cores pela hidrólise.",
        "No Brasil é mais comum o problema oposto: muitos solos do Cerrado são ácidos e recebem calcário (calagem) para elevar o pH antes do plantio.",
        recsp("110"),
        fontes("110")),
}

salvar(PROVA, F)

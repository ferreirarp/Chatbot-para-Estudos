#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 1º dia (caderno 3): fichas das questões 71 a 80 (Natureza)."""
from base import cl, mc, salvar
from r2014rea_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AGB = "https://projetoagathaedu.com.br/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("71", "o-brasil-tem-investido-em-inovacoes-tecnologicas-para-producao-e-comercializacao-de-macas/", AS + "27437")
registrar("72", "surtsey-e-uma-ilha-vulcanica-situada-perto-da-costa-sul-da-islandia-erupcao-vulcanica/", AS + "27442",
          AGB + "resolucao-biologia/musgos/07-enem-ppl-surtsey-e-uma-ilha-vulcanica-situada-perto-da-costa-sul-da-islandia-a-erupcao-vulcanica-que-lhe-deu.php")
registrar("73", "recentemente-foram-obtidos-os-fios-de-cobre-mais-finos-possiveis-contendo-apenas-um-atomo/", AS + "27445")
registrar("74", "os-manuais-dos-fornos-micro-ondas-desaconselham-sob-pena-de-perda-da-garantia-que-eles-sejam/", AS + "27450")
registrar("75", "um-metodo-para-determinacao-teor-de-etanol-na-gasolina-consiste-em-misturar-volumes-conhecidos/", AS + "27454")
registrar("76", "no-brasil-e-no-mundo-tem-surgido-movimentos-e-leis-para-banir-o-uso-de-sacolas-plasticas/", AS + "27460",
          AGB + "resolucao-questoes-enem/quimica/polimeros/05-enem-ppl-2014-no-brasil-e-no-mundo-tem-surgido-movimentos-e-leis-para-banir-o-uso-de-sacolas-plasticas-em.php")
registrar("77", "fusiveis-sao-dispositivos-de-protecao-de-um-circuito-eletrico-sensiveis-ao-excesso-de-corrente/", AS + "27463")
registrar("78", "tabela-lista-os-valores-de-ph-de-algumas-bebidas-consumidas-pela-populacao/", AS + "27466")
registrar("79", "durante-um-reparo-na-estacao-espacial-internacional-um-cosmonauta-de-massa-90-kg/", AS + "27468")
registrar("80", "o-arroz-dourado-e-uma-planta-transgenica-capaz-de-produzir-quantidades-significativas/", AS + "27473")

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
ELE = "Fenômenos Elétricos e Magnéticos"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
MAT = "Materiais, suas propriedades e usos"
CARB = "Compostos de Carbono"
EQ = "Transformação Química e Equilíbrio"
QAMB = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
ECO = "Ecologia e ciências ambientais"
IDENT = "Identidade dos seres vivos"
MOL = "Moléculas, células e tecidos"
QV = "Qualidade de vida das populações humanas"
BIOTEC = "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos"

F = {
    "71": mc(
        "Texto: o Brasil tem investido em tecnologia para produzir e vender maçãs. Um exemplo é o composto volátil **1-metilciclopropeno**, que **compete pelos sítios de ligação do hormônio vegetal etileno** nas células do fruto.\n\nA pergunta: com base no efeito do etileno, o 1-metilciclopropeno retarda o quê?",
        "O **etileno** é o hormônio vegetal (um gás) que desencadeia o **amadurecimento dos frutos**. Se o 1-metilciclopropeno ocupa os lugares onde o etileno se ligaria, o etileno não age e o fruto **demora mais para amadurecer**. Isso aumenta o tempo de armazenamento e transporte das maçãs. Resposta **C**.",
        {"A": "A formação do fruto depende da fecundação da flor e de outros hormônios (como as auxinas), não do etileno.",
         "B": "O crescimento do fruto é estimulado principalmente por auxinas e giberelinas.",
         "D": "A germinação das sementes não é o efeito típico do etileno, e a maçã colhida não está germinando.",
         "E": "As sementes se formam antes, com a fecundação; o etileno não regula essa etapa."},
        "Qual hormônio vegetal faz a banana amadurecer mais rápido quando fica embrulhada em jornal? O que acontece se ele não conseguir agir?",
        recs("71"),
        [cl(BIO, IDENT, "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Hormônios vegetais: etileno e amadurecimento"),
         cl(BIO, MOL, BIOTEC, "Retardo do amadurecimento de frutos na pós-colheita")],
        prof("71",
             "relacionar o bloqueio do etileno ao retardo do amadurecimento do fruto.",
             "o etileno é lembrado como \"hormônio do amadurecimento\".",
             "o aluno que não lembra a função do etileno fica entre alternativas parecidas sobre fruto e semente."),
        "Coloque bananas verdes em dois sacos, um com uma maçã madura e outro sem, e peça que a turma acompanhe o amadurecimento durante a semana.",
        "O 1-metilciclopropeno é usado comercialmente no armazenamento de maçãs, o que permite vender a fruta durante o ano todo.",
        recsp("71"),
        fontes("71")),
    "72": mc(
        "Texto: **Surtsey** é uma ilha vulcânica perto da Islândia, formada por uma erupção na década de 1960. As primeiras espécies que se fixaram foram **musgos e liquens**. Com a chegada das aves, o solo melhorou e plantas mais complexas começaram a colonizar o território. Em 1988 apareceu o primeiro arbusto.\n\nA pergunta: o conjunto dessas mudanças é exemplo de quê?",
        "A ilha começou como rocha nua. Espécies **pioneiras** (liquens e musgos) chegaram primeiro e começaram a formar solo. Com o solo melhor, chegaram espécies mais exigentes, e a comunidade foi mudando aos poucos. Essa sequência de mudanças numa comunidade ao longo do tempo é a **sucessão ecológica** (no caso, sucessão primária, porque começou sem solo). Resposta **C**.",
        {"A": "Nicho ecológico é o papel de uma espécie no ambiente, não a sequência de mudanças de uma comunidade.",
         "B": "Eficiência ecológica é a fração de energia que passa de um nível da cadeia alimentar para o seguinte.",
         "D": "Irradiação adaptativa é a origem de muitas espécies a partir de um ancestral comum, o que leva muito mais tempo.",
         "E": "Resistência ambiental é o conjunto de fatores que limitam o crescimento de uma população."},
        "O texto descreve uma espécie, uma população ou uma comunidade inteira mudando ao longo do tempo?",
        recs("72"),
        [cl(BIO, ECO, "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Sucessão primária na ilha de Surtsey"),
         cl(BIO, ECO, "Ecossistemas", "Espécies pioneiras: liquens e musgos")],
        prof("72",
             "reconhecer a sucessão ecológica a partir da colonização de uma ilha vulcânica.",
             "o texto descreve passo a passo a chegada das espécies pioneiras e depois das mais complexas.",
             "os outros termos são conceitos de ecologia e evolução que o aluno pode confundir."),
        "Peça que a turma desenhe uma linha do tempo de Surtsey (rocha nua, liquens, musgos, aves, arbusto) e compare com uma área desmatada que se recupera (sucessão secundária).",
        "Surtsey é protegida e só pode ser visitada por pesquisadores, o que a tornou um laboratório natural para estudar a sucessão ecológica.",
        recsp("72"),
        fontes("72")),
    "73": mc(
        "Foram obtidos **nanofios de cobre** com um átomo de espessura. O nanofio pode ser tratado como um cilindro de comprimento **0,5 nm** (1 nm = 10⁻⁹ m), com seção reta de **0,05 nm²**. A resistividade do cobre é **17 Ω·nm**.\n\nA pergunta: qual é a resistência elétrica desse nanofio?",
        "Pela segunda lei de Ohm: R = ρ·L / A.\nR = 17 Ω·nm × 0,5 nm ÷ 0,05 nm² = 8,5 ÷ 0,05 = **170 Ω**.\nAs unidades em nm se cancelam (nm × nm ÷ nm²), e o resultado sai direto em ohms. Resposta **E**.",
        {"A": "170 nΩ trata as unidades como se o resultado ainda estivesse em nanômetros; mas nm·nm/nm² se cancela, e o resultado é em Ω.",
         "B": SEMORIGEM,
         "C": "1,7 Ω sai de inverter comprimento e área (17 × 0,05 ÷ 0,5).",
         "D": "17 Ω é só o valor da resistividade, sem multiplicar pelo comprimento nem dividir pela área."},
        "Escreva R = ρ·L/A e substitua os três números do enunciado. O que acontece com as unidades nm?",
        recs("73"),
        [cl(FIS, ELE, "Resistência elétrica e resistividade", "Segunda lei de Ohm em um nanofio de cobre")],
        prof("73",
             "aplicar a segunda lei de Ohm para calcular a resistência de um nanofio.",
             "todos os dados estão em nm, e as unidades se cancelam sem conversão.",
             "a presença de \"nano\" leva alguns alunos a A, achando que a resistência também é \"nano\"."),
        "Peça que a turma calcule a resistência de 1 m de fio de cobre comum (ρ ≈ 1,7 × 10⁻⁸ Ω·m, seção de 1,5 mm²) e compare com o nanofio.",
        "Fios em escala atômica são estudados para a eletrônica do futuro, e a resistência alta é um dos desafios para usá-los em chips.",
        recsp("73"),
        fontes("73")),
    "74": mc(
        "Os manuais de **micro-ondas** desaconselham ligá-los em paralelo com outros aparelhos usando tomadas múltiplas (\"benjamins\" ou \"tês\"), por causa do alto risco de **incêndio e derretimento** das tomadas.\n\nA pergunta: esses riscos vêm de quê?",
        "Aparelhos ligados em **paralelo** recebem a mesma tensão, e a corrente total é a **soma** das correntes de cada aparelho. O micro-ondas já puxa uma corrente alta; somado a outros aparelhos, o total passa do **máximo que a tomada múltipla suporta**. O excesso de corrente aquece os contatos (efeito Joule), e o plástico pode derreter ou pegar fogo. Resposta **B**.",
        {"A": "A resistividade dos metais aumenta com a temperatura, não diminui; e não é ela a causa do risco.",
         "C": "Em paralelo, quanto mais aparelhos, **menor** a resistência equivalente, e por isso a corrente total aumenta.",
         "D": "Em paralelo, todos os aparelhos recebem a mesma tensão da rede; a tensão não fica insuficiente.",
         "E": "A tensão doméstica não produz campo capaz de romper a rigidez dielétrica do plástico da tomada."},
        "Em paralelo, o que acontece com a corrente total quando se liga mais um aparelho no mesmo benjamim?",
        recs("74"),
        [cl(FIS, ELE, "Circuitos elétricos simples", "Associação em paralelo e corrente total em tomadas múltiplas"),
         cl(FIS, ELE, "Efeito Joule", "Aquecimento de tomadas sobrecarregadas")],
        prof("74",
             "relacionar a ligação de vários aparelhos em paralelo ao aumento da corrente total na tomada.",
             "a alternativa certa fala de corrente acima do máximo, ideia ligada a sobrecarga.",
             "C atrai quem acha que mais aparelhos significa mais resistência; em paralelo é o contrário."),
        "Peça que a turma leia a potência nas etiquetas de três aparelhos de casa, calcule as correntes (I = P/U) e some para ver quanto passaria num único benjamim.",
        "Desde 2011 o Brasil adota o padrão de tomadas NBR 14136, com versões de 10 A e 20 A; sobrecarga em extensões e benjamins está entre as causas de incêndios residenciais.",
        recsp("74"),
        fontes("74")),
    "75": mc(
        "Para medir o teor de etanol na gasolina, mistura-se água e gasolina num frasco, agita-se e espera-se. Formam-se **duas fases**: uma orgânica e uma aquosa. O etanol, que antes estava misturado à gasolina, passa a ficar **misturado à água**.\n\nA pergunta: o que é preciso conhecer para explicar esse comportamento do etanol?",
        "O etanol (CH₃CH₂OH) tem uma parte apolar e um grupo **–OH polar**. Na gasolina (apolar), ele faz interações fracas (dipolo induzido). Com água, o –OH do etanol forma **ligações de hidrogênio**, bem mais fortes. Por isso o etanol \"troca\" de fase. Para explicar isso é preciso conhecer **o tipo de interação entre as moléculas**. Resposta **E**.",
        {"A": "A densidade explica qual fase fica em cima e qual fica embaixo, mas não por que o etanol muda de fase.",
         "B": "O tamanho das moléculas não é o que decide com quem o etanol se mistura.",
         "C": "O ponto de ebulição não tem papel numa mistura feita à temperatura ambiente.",
         "D": "Saber que átomos há nas moléculas não basta; é preciso saber como as moléculas se atraem."},
        "O que o etanol tem que a gasolina não tem e a água tem? Que tipo de atração isso permite?",
        recs("75"),
        [cl(QUI, MAT, "Forças intermoleculares", "Ligação de hidrogênio entre etanol e água"),
         cl(QUI, MAT, "Polaridade de moléculas", "Teste do teor de etanol na gasolina")],
        prof("75",
             "explicar a migração do etanol para a água pelo tipo de interação intermolecular.",
             "a palavra \"miscível\" aponta para interações entre moléculas.",
             "A atrai quem vê duas fases separadas e pensa logo em densidade."),
        "Faça o teste da proveta com gasolina e água salgada (como nos postos) e peça que a turma calcule o teor de etanol pelo aumento do volume da fase aquosa.",
        "Esse teste é feito nos postos de combustível a pedido do consumidor, e o teor de etanol na gasolina é fixado pelo governo federal no Brasil.",
        recsp("75"),
        fontes("75")),
    "76": mc(
        "Leis e movimentos tentam banir as **sacolas plásticas de polietileno** nos supermercados. O polietileno vem do petróleo: o gás etileno é polimerizado e forma um plástico com a repetição de grupos **–CH₂–**. Estima-se que as sacolas levem cerca de **300 anos** para se degradar, sendo resistentes a ataques químicos, à radiação e a microrganismos.\n\nA pergunta: por que essas sacolas demoram tanto para se degradar?",
        "O polietileno é um **polímero**: cada molécula é uma cadeia **muito longa**, com milhares de grupos –CH₂– ligados por **ligações covalentes simples C–C e C–H**, que são fortes e pouco reativas. Os microrganismos não têm enzimas que quebrem bem essas cadeias, e os reagentes do ambiente quase não as atacam. Resposta **D**.",
        {"A": "O polietileno é saturado (só ligações simples). Insaturações tornariam a molécula **mais** reativa.",
         "B": "Todos os compostos orgânicos têm carbono, inclusive os que se degradam rápido, como o papel e os alimentos.",
         "C": "Carbono e hidrogênio são elementos leves, de baixa massa atômica.",
         "E": "A origem no petróleo não explica a resistência; há plásticos de origem vegetal que também demoram a se degradar."},
        "O que significa \"polímero\"? Como são as ligações entre os grupos –CH₂–?",
        recs("76"),
        [cl(QUI, CARB, "Polietileno, poliestireno, PVC, Teflon, náilon", "Estrutura do polietileno e resistência à degradação"),
         cl(QUI, QAMB, "Contaminação e proteção do ambiente", "Sacolas plásticas e poluição")],
        prof("76",
             "relacionar a lenta degradação do polietileno ao tamanho das cadeias e à força das ligações.",
             "o próprio enunciado mostra a estrutura (repetição de –CH₂–) e cita a resistência química.",
             "E atrai quem confunde o problema ambiental (petróleo não renovável) com a causa química da durabilidade."),
        "Peça que a turma monte com clipes uma cadeia longa de polietileno e discuta por que é difícil um microrganismo \"desmontar\" essa corrente.",
        "Várias cidades brasileiras restringiram as sacolas plásticas descartáveis nos supermercados, e os microplásticos se tornaram tema de pesquisa e de negociação internacional.",
        recsp("76"),
        fontes("76")),
    "77": mc(
        "Um fusível **F** protege um circuito alimentado por **12 V** com três ramos em paralelo: resistor **R de 12 Ω**, lâmpada **L de 6 W** e um alto-falante que conduz **1 A**. O fusível foi projetado para aguentar uma corrente até **20% maior** que a corrente nominal do circuito.\n\nA pergunta: qual é a corrente máxima, em ampères, que o fusível permite passar?",
        "Os três ramos estão em **paralelo**, todos com 12 V.\n- Resistor: I = U/R = 12 ÷ 12 = **1 A**.\n- Lâmpada: I = P/U = 6 ÷ 12 = **0,5 A**.\n- Alto-falante: **1 A**.\nCorrente nominal: 1 + 0,5 + 1 = **2,5 A**. Com 20% a mais: 2,5 × 1,2 = **3,0 A**. Resposta **E**.",
        {"A": "1,0 A é a corrente de um ramo só (do resistor ou do alto-falante).",
         "B": "1,5 A soma só o resistor e a lâmpada, deixando o alto-falante de fora.",
         "C": "2,0 A soma só o resistor e o alto-falante, deixando a lâmpada de fora.",
         "D": "2,5 A é a corrente nominal; faltou acrescentar os 20%."},
        "O fusível está antes da divisão dos ramos. Qual corrente passa por ele: a de um ramo ou a soma de todos?",
        recs("77"),
        [cl(FIS, ELE, "Circuitos elétricos simples", "Associação em paralelo e corrente no fusível"),
         cl(FIS, ELE, "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Corrente na lâmpada a partir da potência")],
        prof("77",
             "calcular a corrente total de um circuito em paralelo e aplicar a margem de 20% do fusível.",
             "os ramos têm números simples, e cada corrente sai de uma conta curta.",
             "cada alternativa errada corresponde a esquecer um ramo ou os 20%."),
        "Peça que a turma refaça a conta para uma margem de 50% e discuta por que o fusível não pode ter margem grande demais.",
        "Nas casas, os fusíveis foram em grande parte substituídos por disjuntores, que fazem a mesma proteção e podem ser religados.",
        recsp("77"),
        fontes("77")),
    "78": mc(
        "Tabela de pH de bebidas: refrigerante **5,0**; café **3,0**; vinho **4,5**; suco de limão **2,5**; chá **6,0**. O esmalte dos dentes é de **hidroxiapatita**, que se desmineraliza em meio ácido:\n\nCa₅(PO₄)₃OH (s) ⇌ 5 Ca²⁺ (aq) + 3 PO₄³⁻ (aq) + OH⁻ (aq)\n\nA pergunta: qual bebida tem o **menor** potencial de desmineralizar os dentes?",
        "Em meio ácido, os íons H⁺ reagem com o **OH⁻** (formando água) e consomem esse produto. O equilíbrio se desloca para a direita (princípio de Le Chatelier), e a hidroxiapatita se dissolve. Quanto **menos ácida** a bebida (pH **maior**), menos H⁺ e menos desmineralização. O maior pH da tabela é o do **chá (6,0)**. Resposta **A**.",
        {"B": "O café, com pH 3,0, é bem ácido e desmineraliza mais que o chá.",
         "C": "O vinho, com pH 4,5, é mais ácido que o chá.",
         "D": "O refrigerante, com pH 5,0, é o segundo menos ácido, mas ainda mais ácido que o chá.",
         "E": "O suco de limão, com pH 2,5, é o mais ácido da tabela e tem o **maior** potencial de desmineralização."},
        "O pH menor indica mais ou menos ácido? Qual bebida da tabela é a menos ácida?",
        recs("78"),
        [cl(QUI, EQ, "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Escala de pH e acidez de bebidas"),
         cl(QUI, EQ, "Fatores que alteram o sistema em equilíbrio", "Desmineralização do esmalte dentário em meio ácido")],
        prof("78",
             "relacionar o pH das bebidas ao deslocamento do equilíbrio de desmineralização do esmalte.",
             "basta escolher o maior pH da tabela.",
             "E atrai quem inverte a escala de pH e pensa que pH baixo é pouco ácido."),
        "Coloque casca de ovo (carbonato de cálcio) em copos com vinagre, refrigerante e chá e peça que a turma compare o efeito depois de um dia.",
        "Dentistas recomendam esperar um pouco antes de escovar os dentes depois de bebidas muito ácidas, porque o esmalte fica temporariamente mais frágil.",
        recsp("78"),
        fontes("78")),
    "79": mc(
        "Na estação espacial, um cosmonauta de **90 kg** empurra uma bomba de **360 kg**. No início, os dois estão em repouso em relação à estação. Depois do empurrão, a bomba sai a **0,2 m/s** e o cosmonauta é empurrado no sentido oposto.\n\nA pergunta: qual é a velocidade do cosmonauta em relação à estação?",
        "Não há forças externas relevantes no empurrão, então a **quantidade de movimento** do sistema se conserva. Antes era zero; depois, as quantidades da bomba e do cosmonauta têm mesmo valor e sentidos opostos:\n90 · v = 360 · 0,2 → 90 · v = 72 → v = **0,8 m/s**. Resposta **E**.",
        {"A": "0,05 m/s sai de inverter a proporção das massas (0,2 × 90 ÷ 360).",
         "B": "0,20 m/s supõe que os dois saem com a mesma velocidade, ignorando a diferença de massas.",
         "C": SEMORIGEM,
         "D": SEMORIGEM},
        "Quem tem menos massa sai mais rápido ou mais devagar? Quantas vezes a bomba é mais pesada que o cosmonauta?",
        recs("79"),
        [cl(FIS, MOV, "Lei da conservação da quantidade de movimento (momento linear) e teorema do impulso", "Conservação do momento no empurrão entre cosmonauta e bomba")],
        prof("79",
             "aplicar a conservação da quantidade de movimento a um sistema inicialmente em repouso.",
             "a bomba tem exatamente 4 vezes a massa do cosmonauta, o que torna a conta direta.",
             "A atrai quem inverte a razão das massas."),
        "Peça que dois alunos, sentados em cadeiras com rodinhas, se empurrem pelas mãos e observem quem se afasta mais rápido.",
        "O mesmo princípio explica o recuo de armas de fogo e o funcionamento dos motores de foguete.",
        recsp("79"),
        fontes("79")),
    "80": mc(
        "O **arroz-dourado** é uma planta transgênica que produz bastante **betacaroteno**, ausente no arroz branco. Essa substância deixa os grãos amarelados.\n\nA pergunta: comer essa variedade está ligado à redução de quê?",
        "O **betacaroteno** é convertido pelo organismo em **vitamina A**. A falta de vitamina A causa **problemas de visão**, como a cegueira noturna e lesões no olho que podem levar à cegueira, sobretudo em crianças de populações pobres que comem pouco além de arroz. Resposta **C**.",
        {"A": "Fragilidade óssea está ligada à falta de cálcio e de vitamina D.",
         "B": "Fraqueza muscular pode ter várias causas (falta de potássio, de vitaminas do complexo B), mas não é a carência típica de vitamina A.",
         "D": "Alterações na tireoide (como o bócio) estão ligadas à falta de iodo.",
         "E": "Sangramento gengival é sinal de escorbuto, ligado à falta de vitamina C."},
        "Em que vitamina o betacaroteno se transforma no corpo? Por que dizem que cenoura \"faz bem para os olhos\"?",
        recs("80"),
        [cl(BIO, MOL, BIOTEC, "Arroz-dourado: transgênico enriquecido com betacaroteno"),
         cl(BIO, QV, "Aspectos biológicos da pobreza e do desenvolvimento humano", "Carência de vitamina A e problemas de visão")],
        prof("80",
             "relacionar o betacaroteno à vitamina A e esta à saúde da visão.",
             "a relação entre cenoura (betacaroteno) e visão é bem conhecida.",
             "as outras alternativas são carências de outras vitaminas e minerais, que o aluno pode confundir."),
        "Monte com a turma um quadro com vitaminas e minerais, os alimentos que os fornecem e o sintoma da falta de cada um.",
        "As Filipinas foram o primeiro país a aprovar o cultivo comercial do arroz-dourado, em 2021.",
        recsp("80"),
        fontes("80")),
}

salvar(PROVA, F)

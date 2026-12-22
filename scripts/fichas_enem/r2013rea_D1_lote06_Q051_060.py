#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 1º dia (caderno 3 branco): fichas das questões 51 a 60 (Ciências da Natureza).

Texto conferido nas páginas 19-22 do PDF do INEP (questões só de texto, sem figuras).
"""
from base import cl, mc, salvar
from r2013rea_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

# Links vistos nos resultados do WebSearch (21/12/2026; Firecrawl sem créditos). Descomplica: "caderno cinza", com
# texto e numeração iguais aos do caderno 3 branco.
# Letra vista no resultado: Q52 E (num resultado de outra busca), Q53 D, Q54 A, Q55 A, Q56 C, Q57 B, Q58 A, Q59 B
# (o texto da página diz B; um dado estruturado da mesma página traz 288, que é a alternativa A: conta refeita aqui,
# 9/16 de 288 = 162 = B), Q60 D. Q51: só o comentário, sem a letra: sem_letra (resposta refeita aqui).
registrar("51", "um-grupo-de-amigos-foi-passar-o-fim-de-semana-em-um-acampamento-rural-onde-nao-ha-eletricidade/",
          sem_letra=True)
registrar("52", "conta-se-que-um-curioso-incidente-aconteceu-durante-primeira-guerra-mundial/")
registrar("53", "caatinga-e-o-unico-bioma-exclusivamente-brasileiro-ocupando-cerca-de-7-10-territorio-nacio/")
registrar("54", "apos-o-desmonte-da-bateria-automotiva-e-obtida-uma-pasta-residual-de-6-kg-em-que-19-em-massa-e/")
registrar("55", "palha-de-aco-um-material-de-baixo-custo-e-vida-util-pequena-utilizada-para-lavar-loucas/")
registrar("56", "dupla-humilhacao-destas-lombrigas-humilhacao-de-confessa-las-dr-alexandre-serio-perante-irmaos/")
registrar("57", "banda-larga-brasileira-e-lenta-no-japao-ja-existem-redes-de-fibras-opticas-que-permitem-acessos/")
registrar("58", "se-dermos-uma-mordida-em-um-pedaco-de-papel-aluminio-colocado-em-cima-de-uma-obturacao-de-amalgama/")
registrar("59", "mosca-drosophila-conhecida-como-mosca-dasfrutas-e-bastante-estudada-no-meio-academico-pelos/")
registrar("60", "para-producao-de-etanol-combustivel-usinas-retiram-agua-leito-de-rios-proximos-reutilizand/")

ELET = "Fenômenos Elétricos e Magnéticos"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
ONDAS = "Oscilações, ondas, óptica e radiação"
TQE = "Transformações Químicas e Energia"
MAT = "Materiais, suas propriedades e usos"
QAMB = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
ECO = "Ecologia e ciências ambientais"
IDENT = "Identidade dos seres vivos"
HERED = "Hereditariedade e diversidade da vida"
QV = "Qualidade de vida das populações humanas"
PROB = ("Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e "
        "do ar")

F = {
    "51": mc(
        "Um grupo de amigos foi acampar num lugar sem eletricidade. Uma pessoa levou um gerador a diesel; outra, duas lâmpadas, fios e bocais. As lâmpadas eram de **60 W – 110 V**, e o gerador produzia **220 V**.\n\nPara as duas lâmpadas funcionarem de acordo com suas especificações e o circuito ter a menor perda possível, como deve ser o circuito?",
        "**Ligação:** cada lâmpada precisa de 110 V, mas o gerador fornece 220 V. Ligando as duas lâmpadas iguais **em série**, a tensão se divide: 110 V para cada uma.\n\n**Fios:** a perda de energia nos fios vem da resistência deles. Pela 2ª lei de Ohm, fios **mais grossos** (maior área) têm **menor resistência** e perdem menos energia.\n\nResposta **A**.",
        {"B": "A série está certa, mas fios mais compridos têm maior resistência e perdem mais energia.",
         "C": "Em paralelo, cada lâmpada receberia 220 V e queimaria; e fios finos perdem mais energia.",
         "D": "Os fios grossos estão certos, mas em paralelo cada lâmpada receberia 220 V, o dobro do especificado.",
         "E": "Em paralelo as lâmpadas receberiam 220 V, e fios compridos aumentam a perda."},
        "Se as duas lâmpadas forem ligadas uma depois da outra, quanto da tensão de 220 V cada uma recebe? Fio grosso ou fino tem menos resistência?",
        recs("51"),
        [cl(FIS, ELET, "Circuitos elétricos simples", "Associação de lâmpadas em série e divisão da tensão"),
         cl(FIS, ELET, "Resistência elétrica e resistividade", "Espessura do fio e perdas por efeito Joule")],
        prof("51",
             "escolher a associação em série para dividir a tensão e fios grossos para reduzir a resistência.",
             "a relação 220 V = 2 × 110 V aponta para a série.",
             "o aluno precisa juntar duas ideias (tipo de ligação e espessura do fio) e costuma associar instalações de casa sempre à ligação em paralelo."),
        "Monte com a turma, em simulador on-line de circuitos, duas lâmpadas em série e em paralelo e compare a tensão em cada uma.",
        "A bitola (espessura) dos fios das instalações elétricas é definida por normas técnicas, para evitar aquecimento e perdas.",
        recsp("51"),
        fontes("51")),
    "52": mc(
        "Texto de J. Perelman (*Aprenda física brincando*): conta-se que, na Primeira Guerra Mundial, um piloto francês, voando a dois mil metros de altitude, viu o que achava ser uma mosca parada perto do rosto. Ao apanhá-la, ficou surpreso: era um **projétil alemão**.\n\nO piloto conseguiu apanhar o projétil. Por quê?",
        "O projétil parecia **parado** para o piloto. Isso acontece quando os dois se movem **no mesmo sentido** e com a **mesma velocidade**: a velocidade de um em relação ao outro é zero. É a ideia de **velocidade relativa**. Resposta **E**.",
        {"A": "Um projétil freado pelo ar e parado no ar cairia por causa da gravidade; ele não ficaria parado em relação ao chão.",
         "B": "Se o projétil fosse mais rápido que o avião, passaria pelo piloto e não pareceria parado.",
         "C": "Um projétil subindo com velocidade constante teria velocidade diferente da do avião, que se move na horizontal.",
         "D": "Em sentidos opostos, a velocidade relativa seria a soma das duas, muito grande."},
        "Para o piloto, o projétil parecia parado. O que precisa acontecer com as velocidades do avião e do projétil para isso?",
        recs("52"),
        [cl(FIS, MOV, "Noção de sistemas de referência inerciais e não inerciais", "Velocidade relativa"),
         cl(FIS, MOV, "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Movimento depende do referencial")],
        prof("52",
             "explicar o episódio com a ideia de velocidade relativa nula entre o avião e o projétil.",
             "a palavra \"parada\" no texto indica que o projétil estava em repouso em relação ao piloto.",
             "o aluno pode achar que o projétil estava parado em relação ao chão (alternativa A)."),
        "Peça que os alunos descrevam o movimento de um passageiro sentado num ônibus em relação ao motorista e em relação a quem está no ponto.",
        "Manobras de reabastecimento de aviões no ar e de acoplagem de naves espaciais dependem de velocidade relativa quase nula.",
        recsp("52"),
        fontes("52")),
    "53": mc(
        "Texto (Ambiente Brasil, 2010): a **Caatinga** é o único bioma exclusivamente brasileiro, com cerca de 7% a 10% do território. Nesse ambiente seco, mesmo quando chove não há acúmulo de água, pois o solo é raso e pedregoso. As plantas têm modificações em raízes, caules e folhas contra a perda de água e de nutrientes: caules suculentos, folhas em forma de espinhos e cutículas muito impermeáveis, que caem na estação seca.\n\nConsiderando os órgãos vegetativos, qual é a principal característica das raízes dessas plantas que as adapta à Caatinga?",
        "Na Caatinga a água é escassa e não se acumula na superfície. Plantas com **raízes desenvolvidas e profundas** alcançam a água das camadas mais fundas do solo e conseguem absorvê-la mesmo na seca. Resposta **D**.",
        {"A": "Raízes aéreas ficam expostas ao ar; não são típicas de ambiente seco e não buscam água no solo.",
         "B": "Raízes tuberosas armazenam reservas; a função de fixação não é a adaptação principal ao ambiente seco.",
         "C": "Raízes sugadoras são de plantas parasitas, que retiram seiva de outras plantas.",
         "E": "Raízes respiratórias são típicas de solos encharcados, como os manguezais, e não armazenam água."},
        "Onde está a água num solo seco e raso? Que tipo de raiz consegue chegar até ela?",
        recs("53"),
        [cl(BIO, IDENT, "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Adaptações das raízes à seca"),
         cl(BIO, ECO, "Biomas brasileiros", "Caatinga e vegetação xerófita")],
        prof("53",
             "relacionar raízes profundas à obtenção de água no ambiente seco da Caatinga.",
             "o texto descreve o ambiente seco, e só a alternativa D fala de absorção de água.",
             "o aluno precisa conhecer os tipos de raiz (aérea, tuberosa, sugadora, respiratória) citados nas alternativas."),
        "Mostre fotos de raízes de diferentes ambientes (mangue, Caatinga, epífitas) e peça que os alunos relacionem cada uma ao ambiente.",
        "A Caatinga sofre com desmatamento e risco de desertificação em várias áreas do Semiárido.",
        recsp("53"),
        fontes("53")),
    "54": mc(
        "Texto de R. V. V. Araújo e colegas: após desmontar uma bateria de carro, obtém-se uma pasta de 6 kg com 19% de dióxido de chumbo(IV), 60% de **sulfato de chumbo(II)** e 21% de chumbo metálico. O processo mais comum de obtenção do chumbo produz muito **dióxido de enxofre** (SO₂), poluente. Para evitar isso, usa-se o processo **hidrometalúrgico**, em três etapas:\n\n1. o sulfato de chumbo(II) reage com **carbonato de sódio** a 1,0 mol/L e 45 °C, formando um sal insolúvel;\n2. esse sal, tratado com **ácido nítrico**, produz um sal de chumbo solúvel;\n3. por **eletrólise**, obtém-se chumbo metálico de alta pureza.\n\nAs etapas 1, 2 e 3 têm, respectivamente, que objetivos?",
        "- **Etapa 1:** o carbonato de sódio é **básico**. Ele troca o sulfato pelo carbonato (forma carbonato de chumbo) e **retira o enxofre** do material: é uma **lixiviação básica e dessulfuração**.\n- **Etapa 2:** o ácido nítrico **dissolve** o carbonato de chumbo, formando nitrato de chumbo solúvel: **lixiviação ácida e solubilização**.\n- **Etapa 3:** na eletrólise, o íon chumbo do sal (**Pb²⁺**) recebe elétrons e vira chumbo metálico (**Pb⁰**): é uma **redução**.\n\nResposta **A**.",
        {"B": "A etapa 1 usa carbonato de sódio, que é básico (não ácido); e o chumbo do sulfato é Pb²⁺, não Pb⁴⁺.",
         "C": "Passar de Pb⁰ para Pb²⁺ seria uma oxidação; a eletrólise faz o contrário.",
         "D": "A etapa 1 é básica (carbonato de sódio) e a etapa 2 é ácida (ácido nítrico); a alternativa inverte.",
         "E": "No sulfato de chumbo(II) e nos sais formados depois, o chumbo é Pb²⁺, não Pb⁴⁺."},
        "O carbonato de sódio é ácido ou básico? E o ácido nítrico? No sulfato de chumbo(II), qual é a carga do chumbo?",
        recs("54"),
        [cl(QUI, TQE, "Eletrólise", "Redução do Pb²⁺ a chumbo metálico"),
         cl(QUI, QAMB, "Mineração e Metalurgia", "Reciclagem do chumbo de baterias sem emissão de SO₂")],
        prof("54",
             "identificar a função de cada etapa da reciclagem hidrometalúrgica do chumbo.",
             "o nome dos reagentes (carbonato de sódio, ácido nítrico) indica o caráter básico e ácido de cada etapa.",
             "o aluno precisa saber o número de oxidação do chumbo no sulfato de chumbo(II) e o que é redução."),
        "Peça que os alunos pesquisem como as baterias de carro usadas devem ser descartadas na sua cidade.",
        "A reciclagem de baterias de chumbo-ácido evita a contaminação do solo e da água por chumbo.",
        recsp("54"),
        fontes("54")),
    "55": mc(
        "A **palha de aço**, material barato e de vida útil curta, usada para lavar louças, é um emaranhado de **fios leves e finos** que removem por atrito os resíduos grudados nos objetos.\n\nQue propriedade do aço justifica esse aspecto físico?",
        "**Ductilidade** é a capacidade de um material de ser **esticado em fios** sem se romper. É por ser dúctil que o aço pode ser transformado nos fios finos da palha de aço. Resposta **A**.",
        {"B": "Maleabilidade é a capacidade de ser transformado em lâminas (chapas), não em fios.",
         "C": "O aço não tem densidade baixa; os fios são leves por serem finos.",
         "D": "A condutividade elétrica não explica o formato de fios da palha.",
         "E": "A condutividade térmica não explica o formato de fios da palha."},
        "A palha de aço é feita de fios ou de lâminas? Qual propriedade permite transformar um metal em fios?",
        recs("55"),
        [cl(QUI, MAT, "Metais e Ligas metálicas", "Ductilidade e maleabilidade"),
         cl(QUI, MAT, "Propriedades de materiais", "Relação entre propriedade e uso do material")],
        prof("55",
             "relacionar o formato de fios finos à ductilidade do aço.",
             "o texto descreve fios, o que aponta para a ductilidade.",
             "o aluno pode confundir ductilidade (fios) com maleabilidade (lâminas)."),
        "Mostre objetos metálicos (fios de cobre, papel alumínio, palha de aço) e peça que os alunos digam se cada um depende da ductilidade ou da maleabilidade.",
        "A palha de aço usada pode ser descartada no lixo comum ou na reciclagem de metais, conforme a coleta da cidade.",
        recsp("55"),
        fontes("55")),
    "56": mc(
        "Trecho de Carlos Drummond de Andrade (*Boitempo*): o narrador sente a \"dupla humilhação\" de ter **lombrigas** — confessá-las ao médico e aguentar as brincadeiras dos irmãos. Pior ainda: seu verme é pequeno (quinze centímetros), enquanto o rival Zé mostra num vidro, orgulhoso, a **\"formidável tênia porcina: a solitária de três metros\"**.\n\nO texto aborda duas parasitoses intestinais. A tênia *Taenia solium* pode parasitar o ser humano quando ele come que tipo de carne mal-assada?",
        "O próprio texto dá a pista: \"tênia **porcina**\". A *Taenia solium* tem o **porco** como hospedeiro intermediário: as larvas (cisticercos) ficam na carne do animal. Quem come **carne de porco mal-assada** ingere essas larvas, que viram a tênia adulta (solitária) no intestino. Resposta **C**.",
        {"A": "A carne de peixe crua ou mal cozida transmite outros parasitas, não a *Taenia solium*.",
         "B": "O frango não é hospedeiro intermediário da *Taenia solium*.",
         "D": "A carne de boi mal-assada transmite outra espécie de tênia, a *Taenia saginata*.",
         "E": "O carneiro não é hospedeiro intermediário da *Taenia solium*."},
        "Que adjetivo o poema usa para a tênia de três metros? De que animal ele fala?",
        recs("56"),
        [cl(BIO, QV, "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Teníase e consumo de carne de porco mal cozida"),
         cl(BIO, IDENT, "Tipos de ciclo de vida", "Ciclo de vida da Taenia solium")],
        prof("56",
             "relacionar a Taenia solium ao consumo de carne de porco mal cozida.",
             "o texto chama a tênia de \"porcina\".",
             "o aluno precisa diferenciar a Taenia solium (porco) da Taenia saginata (boi)."),
        "Peça que os alunos desenhem o ciclo de vida da tênia e marquem os pontos em que cozinhar bem a carne e ter saneamento básico interrompem o ciclo.",
        "A inspeção sanitária de carnes e o saneamento básico seguem como medidas importantes contra a teníase e a cisticercose.",
        recsp("56"),
        fontes("56")),
    "57": mc(
        "Texto: a banda larga brasileira é lenta. No Japão, redes de **fibra óptica** permitem acessar a internet a 1 gigabit por segundo; no Brasil, a maioria das conexões ainda é de 1 megabit por segundo. A fibra óptica é feita de material dielétrico (sílica ou plástico), cilíndrica, transparente e flexível, com uma região central (**núcleo**) envolta por uma camada (**revestimento**) de índice de refração diferente.\n\nA transmissão na fibra acontece corretamente se o índice de refração do núcleo, em relação ao revestimento, for como, e se ocorrer qual fenômeno?",
        "A luz precisa ficar presa dentro do núcleo, batendo na fronteira com o revestimento e voltando. Isso é a **reflexão interna total**, que só acontece quando a luz vai de um meio **mais refringente** para um **menos refringente**. Então o índice de refração do núcleo deve ser **superior** ao do revestimento. Resposta **B**.",
        {"A": "O índice do núcleo deve ser maior, mas o fenômeno que guia a luz é a reflexão total, não a difração.",
         "C": "Com índice inferior não ocorre reflexão total; com reflexão parcial, parte da luz escaparia.",
         "D": "Com índice inferior não ocorre reflexão total, e a interferência não guia a luz na fibra.",
         "E": "Com índice inferior não ocorre reflexão total, e a interferência não guia a luz na fibra."},
        "Para a luz não sair do núcleo, o que deve acontecer quando ela chega à borda? Em que condição isso ocorre?",
        recs("57"),
        [cl(FIS, ONDAS, "Reflexão e refração", "Reflexão interna total na fibra óptica"),
         cl(FIS, ONDAS, "Ondas em diferentes meios de propagação", "Índice de refração e ângulo limite")],
        prof("57",
             "explicar o funcionamento da fibra óptica pela reflexão interna total, com núcleo de índice maior.",
             "o termo \"reflexão interna total\" aparece só na alternativa B.",
             "o aluno precisa saber em que sentido (do meio mais para o menos refringente) ocorre a reflexão total."),
        "Faça o experimento do jato d'água iluminado por laser: a luz acompanha a curva do jato por reflexão total.",
        "A expansão das redes de fibra óptica tem aumentado a velocidade da internet em muitas cidades brasileiras.",
        recsp("57"),
        fontes("57")),
    "58": mc(
        "Texto (Química Nova na Escola, 2001): se mordermos um pedaço de **papel alumínio** colocado sobre uma **obturação de amálgama** (mercúrio combinado com outros metais), sentimos uma dor causada por uma **corrente** que pode chegar a 30 μA.\n\nO contato desses materiais metálicos produz o quê?",
        "Dois metais diferentes (alumínio e amálgama) em contato com a **saliva**, que conduz eletricidade, formam uma **pilha**. O alumínio, mais reativo, perde elétrons, e eles fluem para o amálgama **espontaneamente**, sem precisar de fonte externa. Essa corrente estimula o nervo do dente e causa a dor. Resposta **A**.",
        {"B": "Eletrólise precisa de uma fonte externa de energia; aqui a corrente surge sozinha.",
         "C": "A saliva é a solução eletrolítica, mas o sistema todo (metais + saliva) é uma pilha.",
         "D": "Sistema galvânico é o mesmo que pilha, mas nele o fluxo de elétrons é espontâneo.",
         "E": "Sistema eletrolítico depende de energia externa; o fluxo não é espontâneo."},
        "Alguém ligou uma bateria na boca da pessoa? Se a corrente surge sozinha, de que tipo de sistema se trata?",
        recs("58"),
        [cl(QUI, TQE, "Pilha", "Pilha formada por alumínio e amálgama na saliva"),
         cl(QUI, TQE, "Potenciais padrão de redução", "Fluxo espontâneo de elétrons entre metais diferentes")],
        prof("58",
             "reconhecer uma pilha, com fluxo espontâneo de elétrons, no contato do alumínio com o amálgama.",
             "a corrente surge sem fonte externa, o que aponta para a pilha.",
             "as alternativas misturam termos parecidos (galvânico, eletrolítico, eletrólise); o aluno precisa saber qual é espontâneo."),
        "Monte com a turma uma pilha de limão com uma placa de cobre e outra de zinco ou um prego galvanizado e meça a tensão com um multímetro.",
        "O uso de amálgama em obturações vem sendo substituído por resinas, também por causa do mercúrio.",
        recsp("58"),
        fontes("58")),
    "59": mc(
        "A mosca *Drosophila* é muito estudada por geneticistas. Dois caracteres, cada um determinado por um gene autossômico, são estudados:\n\n- **asa:** asa vestigial é recessiva; asa longa é dominante;\n- **cor do corpo:** cinza é recessiva; preta é dominante.\n\nNum experimento, cruzaram-se indivíduos **heterozigotos para os dois caracteres**, gerando **288 moscas**. Quantas devem ter o **mesmo fenótipo dos pais**?",
        "Os pais são heterozigotos nas duas características (AaBb), então têm fenótipo **dominante** nas duas: **asa longa e corpo preto**.\n\nNo cruzamento AaBb × AaBb, a proporção de fenótipos é **9 : 3 : 3 : 1**. Os que têm as duas características dominantes são **9/16** do total:\n\n9/16 × 288 = **162** moscas. Resposta **B**.",
        {"A": "288 é o total; só parte dos filhotes tem o fenótipo dos pais.",
         "C": "108 = 6/16 de 288; corresponde à soma das duas classes com uma característica dominante e outra recessiva (3/16 + 3/16).",
         "D": "72 = 1/4 de 288; seria a proporção de um único caráter recessivo, não dos dois dominantes.",
         "E": "54 = 3/16 de 288; corresponde a só uma das classes com uma característica dominante e outra recessiva."},
        "Qual é o fenótipo de um indivíduo heterozigoto quando há dominância? No cruzamento de dois di-híbridos, que fração tem as duas características dominantes?",
        recs("59"),
        [cl(BIO, HERED, "Princípios básicos que regem a transmissão de características hereditárias", "Segunda lei de Mendel: proporção 9:3:3:1"),
         cl(BIO, HERED, "Aspectos genéticos da formação e manutenção da diversidade biológica", "Segregação independente de dois genes")],
        prof("59",
             "aplicar a segunda lei de Mendel para calcular a frequência do fenótipo duplo dominante.",
             "os dados (dominância e heterozigose) são dados com clareza.",
             "o aluno precisa saber que o fenótipo dos pais é o duplo dominante e lembrar a proporção 9:3:3:1."),
        "Faça com a turma o cruzamento di-híbrido com sementes ou fichas coloridas sorteadas de dois sacos e compare os resultados com 9:3:3:1.",
        "A *Drosophila* segue sendo usada em pesquisas de genética por ter ciclo de vida curto e muitos descendentes.",
        recsp("59"),
        fontes("59")),
    "60": mc(
        "Texto: para produzir etanol combustível, as usinas retiram água de rios próximos e a reutilizam. A **vinhaça**, resíduo líquido do processo, é diluída e adicionada ao solo pela técnica da **fertirrigação**. Assim, o **fósforo** e o **potássio**, essenciais à cana-de-açúcar, voltam ao solo, reduzindo o uso de fertilizantes sintéticos.\n\nEssa destinação da vinhaça diminui qual impacto ambiental?",
        "A vinhaça é rica em matéria orgânica e em nutrientes como o **fósforo**. Se fosse jogada em rios e lagos, esse excesso de nutrientes faria **algas** se multiplicarem; quando morrem, sua decomposição consome o oxigênio da água e os peixes morrem. Isso é a **eutrofização**. Usar a vinhaça no solo evita esse destino. Resposta **D**.",
        {"A": "A fertirrigação não tem como objetivo conter a erosão do solo.",
         "B": "A chuva ácida vem de gases como óxidos de enxofre e de nitrogênio, não da vinhaça.",
         "C": "O texto não trata de gases do efeito estufa nem da temperatura global.",
         "E": "A vinhaça é resíduo da produção de etanol, não um pesticida."},
        "O que aconteceria se a vinhaça, rica em fósforo, fosse jogada num lago? O que o excesso de nutrientes provoca nas algas?",
        recs("60"),
        [cl(BIO, ECO, PROB, "Eutrofização de lagos e represas"),
         cl(QUI, QAMB, "Aspectos científico-tecnológicos, socioeconômicos e ambientais associados à obtenção ou produção de substâncias químicas", "Aproveitamento da vinhaça na fertirrigação")],
        prof("60",
             "relacionar o descarte da vinhaça rica em fósforo à eutrofização e entender como a fertirrigação a evita.",
             "o texto destaca o fósforo e o potássio, nutrientes ligados à eutrofização.",
             "o texto não fala de rios recebendo vinhaça; o aluno precisa inferir o impacto evitado."),
        "Mostre fotos de lagos eutrofizados (água verde, peixes mortos) e peça que os alunos expliquem a sequência de eventos.",
        "O destino correto da vinhaça segue sendo um tema ambiental importante nas regiões produtoras de cana.",
        recsp("60"),
        fontes("60")),
}

salvar(PROVA, F)

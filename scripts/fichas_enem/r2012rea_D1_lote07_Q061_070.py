#!/usr/bin/env python3
"""ENEM 2012, 2ª aplicação, 1º dia (caderno 3, branco): fichas das questões 61 a 70 (Ciências da Natureza)."""
from base import cl, mc, salvar
from r2012rea_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (endereços da lista docs/status/listas/descomplica_2012rea_D1.txt).
# Em todas as 10, a frase "A resposta correta da questão N do primeiro dia do Enem 2012 Segunda Aplicação (caderno cinza)
# é a alternativa X" traz a letra do gabarito oficial; número e texto coincidem com os do caderno 3 nas questões 61 a 70.
registrar("61", "com-o-aumento-da-demanda-por-alimentos-e-abertura-de-novas-fronteiras-agricolas-no-brasil/")
registrar("62", "os-tecidos-animais-descritos-no-quadro-sao-formados-por-um-conjunto-de-celulas-especializadas/")
registrar("63", "o-quadro-oferece-os-coeficientes-de-dilatacao-linear-de-alguns-metais-e-ligas-metalicas/")
registrar("64", "o-freio-abs-e-um-sistema-que-evita-que-rodas-de-um-automovel-sejam-bloqueadas-durante/")
registrar("65", "alem-risco-de-acidentes-como-o-referenciado-na-charge-o-principal-problema/")
registrar("66", "vesicula-biliar-e-um-orgao-muscular-onde-bile-e-armazenada-os-calculos-biliares-que-algumas-vez/")
registrar("67", "em-1543-nicolau-copernico-publicou-um-livro-revolucionario-em-que-propunha-terra-girando-em-torno/")
registrar("68", "apos-redescoberta-trabalho-de-gregor-mendel-varios-experimentos-buscaram-testar/")
registrar("69", "usina-termeletrica-carvao-e-um-dos-tipos-de-unidades-geradoras-de-energia-eletrica-no-brasil/")
registrar("70", "os-fornos-domesticos-de-micro-ondas-trabalham-com-uma-frequencia-de-ondas-eletromagneticas/")

MOL = "Moléculas, células e tecidos"
HERED = "Hereditariedade e diversidade da vida"
IDENT = "Identidade dos seres vivos"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
ENER = "Energia, trabalho e potência"
TERM = "O calor e os fenômenos térmicos"
ONDAS = "Oscilações, ondas, óptica e radiação"
ELET = "Fenômenos Elétricos e Magnéticos"
MAT = "Materiais, suas propriedades e usos"
QEQ = "Transformação Química e Equilíbrio"
QAMB = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
QFON = "Energias Químicas no Cotidiano"
QCAR = "Compostos de Carbono"

F = {
    "61": mc(
        "Com a abertura de novas fronteiras agrícolas no Brasil, é cada vez mais necessário corrigir a acidez do solo. Para diminuir a acidez (aumentar o pH) do solo de sua plantação, um fazendeiro foi comprar os insumos de costume, mas estavam em falta. Só havia alguns sais, e um engenheiro agrônomo indicou qual comprar.\n\nA pergunta: qual sal o engenheiro indicou?",
        "Para diminuir a acidez, o sal precisa ter **caráter básico**: em água, deve consumir os íons H⁺ do solo. O **carbonato de cálcio** (CaCO₃, o calcário) faz isso: o íon carbonato reage com o H⁺ e forma gás carbônico e água, e o pH sobe. É o que os agricultores fazem na **calagem**. Resposta **B**.",
        {"A": "O KCl vem de ácido forte (HCl) e base forte (KOH): é um sal neutro e não muda o pH.",
         "C": "O NH₄Cl vem de ácido forte e base fraca: é um sal ácido e deixaria o solo ainda mais ácido.",
         "D": "O Na₂SO₄ vem de ácido forte e base forte: é neutro.",
         "E": "O Ba(NO₃)₂ vem de ácido forte e base forte: é neutro; além disso, sais de bário são tóxicos."},
        "Para tirar a acidez, o sal precisa ser ácido, neutro ou básico? Qual dos sais vem de um ácido fraco?",
        recs("61"),
        [cl(QUI, QEQ, "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Hidrólise de sais e pH"),
         cl(QUI, QAMB, "Química na agricultura e na saúde", "Calagem do solo")],
        prof("61",
             "identificar o sal de caráter básico capaz de corrigir a acidez do solo.",
             "o calcário é conhecido do dia a dia do campo.",
             "o aluno precisa classificar cada sal pela força do ácido e da base que o formam; o NH₄Cl, ácido, pode confundir.",
             "A H27 pede avaliar propostas de intervenção no meio ambiente aplicando conhecimentos químicos, observando riscos ou benefícios; aqui o passo decisivo é prever o efeito de cada sal no pH do solo."),
        "Pingue vinagre sobre um pedaço de giz de calcário (ou casca de ovo) e mostre a efervescência. Relacione com a calagem.",
        "A calagem segue entre as práticas mais comuns nos solos ácidos do Cerrado, onde a fronteira agrícola mais avançou.",
        recsp("61"),
        fontes("61")),
    "62": mc(
        "Quadro de tecidos animais e sua organização estrutural. Ósseo: células encerradas numa matriz extracelular rica em fibras colágenas e fosfato de cálcio. Conjuntivo denso: grande quantidade de fibras colágenas. Conjuntivo frouxo: fibras proteicas frouxamente entrelaçadas. Epitelial de revestimento: células intimamente unidas entre si, podendo formar uma ou mais camadas. Muscular estriado esquelético: longas fibras musculares ricas em proteínas filamentosas.\n\nA pergunta: qual tecido pode formar barreiras contra agentes invasores e evitar a perda de líquidos corporais?",
        "Para ser uma **barreira**, o tecido precisa ter **células bem juntas**, sem espaço entre elas por onde passem micróbios ou água. É o caso do **epitélio de revestimento**: as células ficam intimamente unidas, em uma ou mais camadas, como na pele e nas mucosas. Resposta **D**.",
        {"A": "O tecido ósseo dá sustentação; suas células ficam separadas por matriz, e não formam barreira.",
         "B": "O conjuntivo denso, rico em colágeno, dá resistência, como nos tendões; não reveste o corpo.",
         "C": "O conjuntivo frouxo tem fibras soltas e muito espaço entre as células; preenche e une outros tecidos.",
         "E": "O músculo esquelético serve para o movimento, não para revestir."},
        "Para impedir a passagem de micróbios e de água, as células precisam estar separadas ou bem juntas?",
        recs("62"),
        [cl(BIO, MOL, "Principais tecidos animais e vegetais", "Epitélio de revestimento"),
         cl(BIO, IDENT, "Embriologia, anatomia e fisiologia humana", "A pele como barreira")],
        prof("62",
             "relacionar a estrutura do epitélio (células unidas) à função de barreira.",
             "o próprio quadro descreve as células \"intimamente unidas\".",
             "o aluno precisa ligar estrutura e função, e não só decorar nomes de tecidos.",
             "A H14 pede identificar padrões em fenômenos e processos vitais dos organismos, como manutenção do equilíbrio interno, defesa, relações com o ambiente, sexualidade, entre outros; aqui o passo decisivo é ver a relação entre a organização das células e a defesa do corpo."),
        "Mostre ao microscópio (ou em fotos) a pele e um tecido conjuntivo frouxo, e peça que os alunos comparem o espaço entre as células.",
        "Queimaduras extensas destroem o epitélio e expõem o corpo a infecções e à perda de líquidos; por isso há bancos de pele para enxertos.",
        recsp("62"),
        fontes("62")),
    "63": mc(
        "Tirinha em três quadros. No primeiro, um homem diz: \"Não consigo desatarraxar esta porca.\" No segundo, outro homem diz \"Eu consigo\" e aquece a porca na chama de uma vela. No terceiro, ele solta a porca com facilidade, e o primeiro fica espantado. O quadro dá os coeficientes de dilatação linear (×10⁻⁵ °C⁻¹): aço 1,2; alumínio 2,4; bronze 1,8; chumbo 2,9; níquel 1,3; latão 1,8; ouro 1,4; platina 0,9; prata 2,4; cobre 1,7.\n\nA pergunta: para que a porca se solte com o menor aquecimento possível, de que materiais devem ser o parafuso e a porca, respectivamente?",
        "Ao aquecer, a porca precisa **se dilatar mais que o parafuso**, para ficar folgada. Quanto maior a diferença entre os coeficientes, menor o aquecimento necessário. Então o parafuso deve ter o **menor** coeficiente e a porca, o **maior**. No quadro, o menor é o da **platina** (0,9) e o maior é o do **chumbo** (2,9). Resposta **C**.",
        {"A": "Aço (1,2) e níquel (1,3) quase não diferem; seria preciso aquecer muito.",
         "B": "A porca de chumbo está certa, mas o alumínio (2,4) dilata muito; a diferença é só de 0,5.",
         "D": "A porca de latão (1,8) dilata mais que o parafuso de ouro (1,4), mas a diferença (0,4) é bem menor que a de platina e chumbo (2,0).",
         "E": "Cobre (1,7) e bronze (1,8) quase não diferem."},
        "Para a porca ficar folgada, quem deve dilatar mais: a porca ou o parafuso? Procure no quadro a maior diferença possível.",
        recs("63"),
        [cl(FIS, TERM, "Dilatação térmica", "Coeficiente de dilatação linear"),
         cl(QUI, MAT, "Metais e Ligas metálicas", "Dilatação de metais e ligas")],
        prof("63",
             "escolher o par de materiais com maior diferença de coeficiente de dilatação, na ordem certa.",
             "a tirinha mostra a situação e o quadro traz todos os valores.",
             "a ordem pesa: o parafuso precisa do menor coeficiente e a porca do maior; B acerta a porca, mas não o parafuso.",
             "A H21 pede utilizar leis físicas e (ou) químicas para interpretar processos naturais ou tecnológicos inseridos no contexto da termodinâmica e(ou) do eletromagnetismo; aqui o passo decisivo é aplicar a dilatação diferente de dois materiais."),
        "Mostre o truque de abrir um pote de vidro com tampa de metal emperrada passando água quente na tampa e peça que os alunos expliquem com a tabela.",
        "Trilhos de trem e pontes têm juntas de dilatação para que o metal possa se expandir no calor sem entortar.",
        recsp("63"),
        fontes("63")),
    "64": mc(
        "O freio ABS evita que as rodas de um carro travem numa frenagem forte e o carro derrape. Testes mostram que, a partir de certa velocidade, o carro para em menos distância se as rodas não travarem.\n\nA pergunta: de onde vem esse ganho de eficiência na frenagem sem bloqueio das rodas?",
        "Com a roda **girando**, o ponto do pneu que toca o chão não escorrega: age o **atrito estático**. Com a roda **travada**, o pneu desliza sobre o asfalto: age o **atrito dinâmico** (ou cinético). O coeficiente de atrito estático é **maior** que o dinâmico, então a força que freia o carro é maior sem bloqueio. Resposta **B**.",
        {"A": "Os coeficientes não se igualam antes da derrapagem; é justamente a diferença entre eles que explica o ganho.",
         "C": "É o contrário: o coeficiente estático é maior que o dinâmico.",
         "D": "A força de atrito não depende da área de contato; depende do coeficiente e da força normal.",
         "E": "A segunda parte está certa, mas a área de contato não muda o atrito nem é maior com a roda livre."},
        "Com a roda girando, o pneu escorrega no chão ou não? E com a roda travada? Qual dos dois atritos é maior?",
        recs("64"),
        [cl(FIS, MOV, "Força de atrito, força peso, força normal de contato e tração", "Atrito estático e dinâmico"),
         cl(FIS, ENER, "Conservação de energia mecânica e dissipação de energia", "Frenagem e dissipação de energia")],
        prof("64",
             "relacionar o freio ABS ao atrito estático, maior que o dinâmico.",
             "a ideia de que travar a roda faz o carro derrapar é conhecida.",
             "o aluno precisa saber que, na roda que gira sem deslizar, o atrito é estático; D e E exploram a ideia errada de que a área de contato muda o atrito.",
             "A H6 pede relacionar informações para compreender manuais de instalação ou utilização de aparelhos, ou sistemas tecnológicos de uso comum; aqui o passo decisivo é explicar o funcionamento do ABS pela física do atrito."),
        "Puxe com um dinamômetro (ou elástico) um livro sobre a mesa: meça a força para ele começar a se mover e a força para mantê-lo em movimento. Compare.",
        "Desde 2014, o freio ABS é obrigatório em todos os carros novos vendidos no Brasil.",
        recsp("64"),
        fontes("64")),
    "65": mc(
        "Charge: duas sereias nadam no mar. Uma delas lê um jornal com a manchete \"Água do mar do Japão contaminada com radiação\" e diz à outra: \"Não se esqueça de fazer o exame de toque nas mamas\". A outra leva as mãos ao peito, assustada.\n\nA pergunta: além do risco de acidentes, como o da charge, qual é o principal problema dos países que dominam a tecnologia das usinas nucleares?",
        "A charge se refere ao acidente da usina de **Fukushima**, no Japão, em 2011, que contaminou o mar. Mesmo sem acidentes, toda usina nuclear produz **lixo atômico**: os subprodutos da fissão no reator continuam radioativos por milhares de anos. Ainda não há solução definitiva para **onde guardar esse material** com segurança. Resposta **C**.",
        {"A": "Os minérios de urânio não são o principal problema para esses países; há reservas conhecidas em vários lugares.",
         "B": "Quem já domina a tecnologia já produz os equipamentos; isso não é o principal problema.",
         "D": "A formação de técnicos é um desafio comum a qualquer indústria; não é o problema típico da energia nuclear.",
         "E": "A fiscalização internacional existe para dar segurança; não é o grande problema das usinas."},
        "O que sobra no reator depois que o urânio é usado? Esse material deixa de ser radioativo logo?",
        recs("65"),
        [cl(QUI, QFON, "Lixo atômico", "Destino dos rejeitos radioativos"),
         cl(QUI, QFON, "Vantagens e desvantagens do uso de energia nuclear", "Acidente de Fukushima")],
        prof("65",
             "reconhecer o lixo atômico como o principal problema da energia nuclear além dos acidentes.",
             "a charge e o tema são muito conhecidos.",
             "as alternativas erradas trazem desafios reais, mas secundários; o aluno precisa escolher o principal.",
             "A H26 pede avaliar implicações sociais, ambientais e/ou econômicas na produção ou no consumo de recursos energéticos ou minerais, identificando transformações químicas ou de energia envolvidas nesses processos; aqui o passo decisivo é avaliar o impacto ambiental duradouro dos rejeitos radioativos."),
        "Peça que os alunos pesquisem onde são guardados os rejeitos das usinas de Angra dos Reis e discutam se a solução é definitiva.",
        "A Finlândia construiu um dos primeiros depósitos subterrâneos definitivos para combustível nuclear usado, escavado na rocha.",
        recsp("65"),
        fontes("65")),
    "66": mc(
        "A vesícula biliar é um órgão muscular onde a bile fica armazenada. Os cálculos (pedras) que às vezes se formam nela podem precisar ser removidos por cirurgia. Mesmo sem a vesícula, a pessoa pode ter uma vida relativamente normal.\n\nA pergunta: a remoção da vesícula biliar retardará o quê?",
        "A bile é **produzida pelo fígado** e só **armazenada** na vesícula, que a libera de uma vez no intestino quando comemos alimentos gordurosos. A bile age como um detergente: **emulsifica as gorduras**, quebrando-as em gotinhas, o que facilita a ação das enzimas. Sem a vesícula, a bile pinga aos poucos no intestino, e a **digestão das gorduras fica mais lenta**. Resposta **E**.",
        {"A": "O glicogênio é produzido no fígado e nos músculos, sem relação com a vesícula.",
         "B": "A bile é produzida pelo fígado, e não pela vesícula; a produção continua.",
         "C": "O suco gástrico é produzido pelo estômago, sem relação com a vesícula.",
         "D": "A bile não tem enzimas digestivas; as enzimas vêm do pâncreas, do estômago e do intestino."},
        "Quem produz a bile: o fígado ou a vesícula? E para que serve a bile na digestão?",
        recs("66"),
        [cl(BIO, IDENT, "Embriologia, anatomia e fisiologia humana", "Bile e vesícula biliar"),
         cl(QUI, QCAR, "Óleos e gorduras, sabões e detergentes sintéticos", "Emulsificação das gorduras")],
        prof("66",
             "relacionar a função da vesícula (armazenar bile) à digestão das gorduras.",
             "o papel da bile na digestão das gorduras é bastante ensinado.",
             "B atrai quem pensa que a vesícula produz a bile.",
             "A H15 pede interpretar modelos e experimentos para explicar fenômenos ou processos biológicos em qualquer nível de organização dos sistemas biológicos; aqui o passo decisivo é prever o efeito da retirada de um órgão no processo digestivo."),
        "Misture óleo e água num copo; depois acrescente detergente e agite. Compare com a ação da bile sobre as gorduras.",
        "A retirada da vesícula (colecistectomia) está entre as cirurgias mais realizadas no SUS, em geral por videolaparoscopia.",
        recsp("66"),
        fontes("66")),
    "67": mc(
        "Em 1543, Copérnico propôs que a Terra gira em torno de si e do Sol, contrariando a ideia aristotélica da Terra no centro. Os aristotélicos argumentavam: se a Terra girasse de oeste para leste, nuvens e pássaros pareceriam sempre se mover de leste para oeste. Galileu, em 1632, rebateu essa crítica. Seu argumento, adaptado: num vagão de trem parado, uma bola solta cai junto aos pés da pessoa; com o vagão em velocidade constante, a bola também cai junto aos pés, porque continua a compartilhar o movimento do vagão.\n\nA pergunta: que princípio físico Galileu usou para rebater o argumento aristotélico?",
        "A bola, enquanto cai, **continua com a mesma velocidade horizontal do vagão**, porque nenhuma força a freia nessa direção. Um corpo tende a **manter seu estado de movimento** se nada o obrigar a mudar: é a **lei da inércia**. Do mesmo modo, nuvens e pássaros acompanham o giro da Terra. Resposta **A**.",
        {"B": "Ação e reação trata de forças entre dois corpos; não explica por que a bola acompanha o vagão.",
         "C": "A segunda lei relaciona força e aceleração; o argumento é justamente que não há força horizontal mudando o movimento da bola.",
         "D": "A conservação da energia não é o princípio usado no argumento.",
         "E": "O princípio da equivalência, de Einstein, trata da igualdade entre gravidade e aceleração; é bem posterior a Galileu."},
        "Por que a bola não fica para trás enquanto o vagão anda? Ela precisa de uma força para continuar se movendo para a frente?",
        recs("67"),
        [cl(FIS, MOV, "Conceito de inércia", "Argumento do vagão de Galileu"),
         cl(FIS, MOV, "Noção de sistemas de referência inerciais e não inerciais", "Movimento relativo e referencial")],
        prof("67",
             "reconhecer no argumento de Galileu a ideia de inércia.",
             "a frase \"continua a compartilhar do movimento do vagão\" aponta para a inércia.",
             "o aluno precisa diferenciar as leis de Newton, e o princípio da equivalência pode impressionar por soar sofisticado.",
             "A H3 pede confrontar interpretações científicas com interpretações baseadas no senso comum, ao longo do tempo ou em diferentes culturas; aqui o passo decisivo é ver como a inércia desmonta a intuição aristotélica."),
        "Num ônibus ou carro em velocidade constante, jogue uma bolinha para cima (ou peça que os alunos lembrem dessa experiência). Discuta por que ela cai na mão.",
        "A Estação Espacial Internacional e os satélites só continuam em órbita sem gastar combustível o tempo todo por causa da inércia.",
        recsp("67"),
        fontes("67")),
    "68": mc(
        "Após a redescoberta do trabalho de Mendel, vários experimentos testaram suas leis. Num deles, uma planta pura de baixa estatura (0,6 m) foi cruzada com uma planta pura alta (1,0 m). Na F1, todas tiveram 0,8 m. Na F2 (F1 × F1), de 1 000 plantas: 1,0 m, 63; 0,9 m, 245; 0,8 m, 375; 0,7 m, 255; 0,6 m, 62.\n\nA pergunta: a que conclusão os pesquisadores chegaram sobre a altura dessa planta?",
        "Se fosse um único gene, a F2 teria só 2 ou 3 classes. Aqui há **5 classes**, na proporção aproximada de **1 : 4 : 6 : 4 : 1** (cerca de 62, 250, 375, 250 e 62 em 1 000). Esse é o padrão de **dois pares de genes com efeito somado** (herança quantitativa ou poligênica): cada alelo \"aditivo\" acrescenta 0,1 m à altura. Com 0 alelos, 0,6 m; com 4 alelos, 1,0 m. Resposta **D**.",
        {"A": "A herança poligênica segue as leis de Mendel: cada um dos genes se separa e se distribui como Mendel descreveu.",
         "B": "O experimento foi feito num mesmo ambiente, e as proporções seguem um padrão genético; a altura é herdada.",
         "C": "A herança mitocondrial passa só pela mãe e não produziria essa distribuição em F2.",
         "E": "Um gene com vários alelos, num único indivíduo, ainda tem só dois alelos; não geraria cinco classes nessa proporção."},
        "Quantas classes de altura aparecem na F2? Com um só gene, quantas classes seriam possíveis?",
        recs("68"),
        [cl(BIO, HERED, "Princípios básicos que regem a transmissão de características hereditárias", "Herança quantitativa"),
         cl(BIO, HERED, "Aspectos genéticos da formação e manutenção da diversidade biológica", "Variação contínua de características")],
        prof("68",
             "reconhecer, pela proporção 1:4:6:4:1, uma herança determinada por dois pares de genes.",
             "o número de classes na F2 já indica que há mais de um gene.",
             "o aluno precisa conhecer a proporção da herança quantitativa e não confundir com polialelia (E).",
             "A H15 pede interpretar modelos e experimentos para explicar fenômenos ou processos biológicos em qualquer nível de organização dos sistemas biológicos; aqui o passo decisivo é interpretar os números da F2."),
        "Monte o quadro de cruzamento de AaBb × AaBb no quadro e conte quantos alelos aditivos há em cada combinação. Compare com a tabela.",
        "Altura, cor da pele e muitas características humanas são poligênicas; estudos genéticos modernos já identificaram centenas de variantes ligadas à altura.",
        recsp("68"),
        fontes("68")),
    "69": mc(
        "A usina termelétrica a carvão é um dos tipos de usina que geram energia elétrica no Brasil. Ela transforma a energia contida no carvão mineral em energia elétrica.\n\nA pergunta: em que sequência ocorrem os processos dessa transformação?",
        "Na termelétrica: **1.** o carvão é queimado e libera **energia térmica**; **2.** esse calor ferve água numa caldeira e produz **vapor** em alta pressão; **3.** o vapor gira as pás de uma **turbina** (**energia mecânica**); **4.** a turbina gira o **gerador**, que produz **energia elétrica**. Resposta **C**.",
        {"A": "Fissão nuclear ocorre em usinas nucleares, e não na queima de carvão; e não há transformação direta de toda a energia.",
         "B": "Transformadores só mudam a tensão da eletricidade; não transformam calor em energia elétrica.",
         "D": "A torre da usina não armazena energia potencial; e células eletrolíticas consomem eletricidade, em vez de gerá-la.",
         "E": "A água não é decomposta em hidrogênio e oxigênio na usina; ela vira vapor para girar a turbina."},
        "O que gira dentro de uma usina para produzir eletricidade? O que faz essa peça girar numa termelétrica?",
        recs("69"),
        [cl(FIS, ENER, "Conceituação de trabalho, energia e potência", "Transformações de energia na termelétrica"),
         cl(QUI, QFON, "Petróleo, gás natural e carvão", "Carvão mineral como combustível")],
        prof("69",
             "ordenar as transformações de energia numa usina termelétrica.",
             "as alternativas erradas trazem dispositivos que não geram eletricidade.",
             "B e D usam termos técnicos reais (transformadores, células eletrolíticas) fora de lugar e podem confundir.",
             "A H26 pede avaliar implicações sociais, ambientais e/ou econômicas na produção ou no consumo de recursos energéticos ou minerais, identificando transformações químicas ou de energia envolvidas nesses processos; aqui o passo decisivo é identificar cada transformação de energia da usina."),
        "Mostre um cata-vento girando sobre o vapor de uma chaleira e compare com a turbina da usina. Depois peça que os alunos desenhem a sequência de energias.",
        "As termelétricas, inclusive as a carvão, são acionadas no Brasil sobretudo quando os reservatórios das hidrelétricas estão baixos, o que encarece a conta de luz.",
        recsp("69"),
        fontes("69")),
    "70": mc(
        "Fornos de micro-ondas usam ondas eletromagnéticas que fazem girar as moléculas de água, gordura e açúcar e assim aquecem os alimentos. Telefones sem fio também usam ondas eletromagnéticas. Quadro 1, telefone: frequência de operação de 2 409,60 MHz a 2 420,70 MHz; modulação FM; frequência (da alimentação) 60 Hz; potência máxima 1,35 W. Quadro 2, forno de micro-ondas: capacidade 31 litros; frequência (da alimentação) 60 Hz; potência de saída 1 000 W; frequência das micro-ondas 2 450 MHz.\n\nA pergunta: por que a radiação do telefone não aquece como a do micro-ondas?",
        "As frequências das ondas são quase iguais (cerca de 2 400 MHz no telefone e 2 450 MHz no forno). A grande diferença está na **potência**: o forno emite 1 000 W e o telefone, no máximo 1,35 W, cerca de 740 vezes menos. A potência mede quanta energia é entregue por segundo; com tão pouca energia, o telefone não consegue aquecer. Resposta **C**.",
        {"A": "O aquecimento depende da energia entregue, e não de o ambiente ser aberto ou fechado.",
         "B": "Os 60 Hz são a frequência da rede elétrica que alimenta os dois aparelhos; isso não explica a diferença.",
         "D": "As paredes do forno de fato refletem as micro-ondas, mas os quadros mostram que a diferença decisiva é a potência, centenas de vezes maior.",
         "E": "A modulação serve para transmitir o sinal do telefone; não há comparação de modulação nos quadros, e ela não determina o aquecimento."},
        "Compare as linhas dos dois quadros. As frequências das ondas são muito diferentes? E as potências?",
        recs("70"),
        [cl(FIS, ELET, "Potência e consumo de energia em dispositivos elétricos", "Potência do forno e do telefone"),
         cl(FIS, ONDAS, "Período, frequência, ciclo", "Micro-ondas e frequência")],
        prof("70",
             "comparar as especificações dos manuais e identificar a potência como causa da diferença.",
             "a diferença entre 1,35 W e 1 000 W salta aos olhos.",
             "D traz um fato verdadeiro sobre o forno e pode atrair; o aluno precisa escolher o que os quadros mostram como decisivo.",
             "A H6 pede relacionar informações para compreender manuais de instalação ou utilização de aparelhos, ou sistemas tecnológicos de uso comum; aqui o passo decisivo é comparar os dados técnicos dos dois manuais."),
        "Peça que os alunos tragam a etiqueta de um forno de micro-ondas e de um roteador de internet e comparem frequência e potência.",
        "Roteadores de internet sem fio também operam na faixa de 2,4 GHz, próxima à do forno, e por isso podem sofrer interferência quando o micro-ondas está ligado.",
        recsp("70"),
        fontes("70")),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2016, 3ª aplicação (PPL), 1º dia (caderno 9, branco): fichas das questões 76 a 90 (Ciências da Natureza).

Contas conferidas em Python antes de gravar:
- Q78: v = raiz(10 x 4 000) = 200 m/s; T = 200 000 m / 200 m/s = 1 000 s ≈ 16,7 min; usando d em km: 527 min.
- Q82: 120/1 000 = 0,12 A; 120/100 000 = 1,2 mA; 1 000/120 = 8,3; 100 000/120 = 833; 120 x 1 000 = 120 000.
- Q84: 600/15 = 40 L; 40 x 0,6 = 24 kg de C; 24 x 44/12 = 88 kg de CO2; 24 x 44/32 = 33; 40 x 44/12 = 146,7.
- Q90: 8e10 J/g x 1 000 g / 5e4 J/g = 1,6e9 g; sem converter kg em g: 1,6e6 g.
"""
from base import cl, salvar
from r2016rea_D1_comum import BIO, FIS, PROVA, QUI, ficha

F = {
    "76": ficha(
        76, "propriedades para detectar óleo vegetal no diesel",
        "O diesel comercial deve conter certa quantidade de **biodiesel**; o **óleo vegetal** é usado como "
        "adulterante. Quadro (diesel / biodiesel / óleo vegetal): **densidade** 0,884 / 0,880 / 0,922 g/cm³; **poder "
        "calorífico** 38,3 / 33,3 / 36,9 MJ/L; **viscosidade** 3,9 / 4,7 / 37,0 mm²/s; **teor de enxofre** 1,3 / "
        "< 0,001 / < 0,001 %.\n\n"
        "A pergunta: que duas propriedades permitem verificar se o diesel está adulterado com óleo vegetal?",
        "A propriedade útil é aquela em que o óleo vegetal é diferente **tanto do diesel quanto do biodiesel**. "
        "**Viscosidade**: 37,0 contra 3,9 e 4,7 (quase dez vezes maior). **Densidade**: 0,922 contra 0,884 e 0,880 "
        "(maior que os dois). Resposta **A**.",
        {"B": "O teor de enxofre do óleo vegetal é igual ao do biodiesel (< 0,001%): não distingue óleo de biodiesel.",
         "C": "A viscosidade serve, mas o enxofre não, pelo mesmo motivo de B.",
         "D": "O poder calorífico do óleo (36,9) fica entre o do diesel (38,3) e o do biodiesel (33,3): uma mistura "
              "de diesel com biodiesel pode ter o mesmo valor.",
         "E": "Nenhuma das duas distingue o óleo vegetal da mistura legal diesel + biodiesel."},
        "Procure as linhas em que o valor do óleo vegetal fica fora da faixa entre diesel e biodiesel.",
        [cl(QUI, "Materiais, suas propriedades e usos", "Propriedades de materiais",
            "Densidade e viscosidade na detecção de adulteração"),
         cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Diesel e biodiesel")],
        "usar propriedades físicas para identificar um adulterante numa mistura.",
        "a viscosidade do óleo vegetal salta aos olhos (37 contra cerca de 4).",
        "B e C: o enxofre separa diesel de biodiesel, mas não biodiesel de óleo vegetal; é preciso comparar as três colunas.",
        "Compare a viscosidade de água, óleo de cozinha e detergente escorrendo numa rampa.",
        "O teor obrigatório de biodiesel no diesel brasileiro vem subindo (B14, B15) e a fiscalização da ANP usa esses testes.",
        extra_prof=("ag16p_quim",)),
    "77": ficha(
        77, "fases do ciclo celular ao microscópio confocal",
        "Figura com seis fotos (A a F) de uma célula somática em diferentes fases do ciclo, ao microscópio confocal; "
        "as partes claras são o DNA. **A**: núcleo arredondado (interfase); **B**: núcleo pequeno com fibras "
        "radiando (início da divisão); **C**: DNA numa faixa central (cromossomos alinhados); **D**: blocos de DNA "
        "se afastando do centro; **E**: DNA concentrado nos dois polos; **F**: célula se dividindo em duas.\n\n"
        "A pergunta: na fase D, os cromossomos estão em quê?",
        "Depois do alinhamento no centro (C), as cromátides-irmãs se separam e são puxadas pelas fibras do fuso para "
        "os polos (E). D é esse momento intermediário: os cromossomos estão em **migração** (anáfase). Resposta **A** "
        "(gabarito oficial).",
        {"B": "A duplicação do DNA ocorre na interfase (fase S), antes de a divisão começar; na foto A.",
         "C": "A condensação acontece no início da divisão (prófase); em D os cromossomos já estão condensados e se "
              "movendo.",
         "D": "Recombinação (crossing-over) acontece na meiose, e a célula é somática (mitose).",
         "E": "\"Reestruturação\" não é etapa da mitose; a reorganização dos núcleos ocorre na telófase (F)."},
        "Ordene as fotos: núcleo, fibras, faixa no meio, ..., DNA nos polos, duas células. O que acontece entre a faixa no meio e os polos?",
        [cl(BIO, "Moléculas, células e tecidos", "Divisão celular", "Mitose: anáfase e migração dos cromossomos")],
        "identificar fases da mitose em imagens de microscopia.",
        "as fotos C e E mostram os extremos (faixa central e polos); D está entre elas.",
        "C (condensação) atrai porque os cromossomos estão visíveis e condensados; mas o que caracteriza D é o "
        "movimento. A leitura da foto depende da sequência; por isso é bom conferir C e E antes.",
        "Use massinha e barbante para encenar a mitose e peça aos alunos que fotografem cada fase.",
        "A microscopia confocal e de fluorescência permite filmar a divisão celular em tempo real.",
        nota="Algumas leituras da imagem confundem D com a condensação (prófase); a ficha segue o gabarito oficial "
             "(migração), coerente com a sequência das fotos C (alinhamento) e E (DNA nos polos)."),
    "78": ficha(
        78, "período das ondas de um tsunami",
        "O tsunami de 2004 no Oceano Índico tinha ondas com **comprimento de onda de cerca de 200 km**, muito maior "
        "que a profundidade d ≈ **4 km**. Nesse caso, a velocidade é **v = √(g d)**, com g = 10 m/s².\n\n"
        "A pergunta: qual o intervalo de tempo entre duas ondas consecutivas?",
        "Velocidade: v = √(10 x 4 000) = √40 000 = **200 m/s**. O intervalo entre ondas é o **período**: T = λ / v = "
        "200 000 m / 200 m/s = 1 000 s ≈ **17 min**. Resposta **C**.",
        {"A": "1 min aparece se dividir 200 (km) por 200 (m/s) sem converter unidades e chamar o resultado \"1\" de minuto.",
         "B": "3,6 min não sai de nenhuma conta simples que conferimos (3,6 lembra o fator de conversão km/h-m/s).",
         "D": "60 min seria um período de 3 600 s, mais que o triplo do correto; não achamos erro simples que leve a ele.",
         "E": "216 min (= 3,6 x 60) não sai de nenhuma conta simples conferida; usar d em km (v ≈ 6,3 m/s) daria "
              "cerca de 527 min."},
        "Converta tudo para metros, calcule v e depois use T = λ / v.",
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e "
            "comprimento de onda", "Ondas em águas rasas: tsunami")],
        "calcular velocidade e período de uma onda a partir de uma fórmula dada.",
        "a raiz é exata (√40 000 = 200).",
        "as unidades: d e λ estão em km e g em m/s².",
        "Mostre vídeos de tsunamis e discuta por que, perto da costa, a onda desacelera e cresce em altura.",
        "Sistemas de alerta de tsunami no Índico foram criados depois de 2004 e usam boias que medem a passagem das ondas."),
    "79": ficha(
        79, "origem das descargas atmosféricas",
        "Durante uma tempestade há descargas elétricas (raios) das nuvens para o solo, do solo para as nuvens ou "
        "entre nuvens. Elas ocorrem por causa do **acúmulo de cargas** positivas ou negativas, que **induz "
        "polarização oposta no solo**.\n\n"
        "A pergunta: as descargas ocorrem devido ao aumento da intensidade de quê?",
        "Cargas acumuladas na nuvem e cargas opostas induzidas no solo criam um **campo elétrico** entre eles. Quando "
        "o campo fica forte demais, supera a rigidez dielétrica do ar, que vira condutor, e salta o raio. "
        "Resposta **D**.",
        {"A": "O campo magnético da Terra não é causa dos raios.",
         "B": "A corrente é a própria descarga (consequência), não sua causa.",
         "C": "Se a resistividade do ar aumentasse, ficaria mais difícil haver descarga, não mais fácil.",
         "E": "Força eletromotriz induzida está ligada à variação de campo magnético; não é o mecanismo do raio."},
        "Cargas opostas separadas por uma distância (nuvem e solo) formam o quê entre elas?",
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Campo elétrico e potencial elétrico", "Raios e rigidez dielétrica"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Poder das pontas", "Descargas atmosféricas")],
        "relacionar a formação de raios ao aumento do campo elétrico entre nuvem e solo.",
        "o texto descreve cargas separadas, situação típica de campo elétrico.",
        "B confunde causa com efeito.",
        "Mostre a faísca de um gerador de Van de Graaff (ou de um isqueiro piezoelétrico) como \"raio em miniatura\".",
        "O Brasil é um dos países com mais raios no mundo, monitorados pelo grupo ELAT, do INPE."),
    "80": ficha(
        80, "herança recessiva ligada ao X",
        "Numa cidade pequena, fundada por uma família, há muitos **casamentos consanguíneos** e uma doença rara de "
        "**fraqueza muscular progressiva** (início aos 30 anos). Quando os pais são saudáveis, **só filhos homens** "
        "podem ser afetados. Quando o **pai é afetado e a mãe é portadora**, **50% da descendência**, de ambos os "
        "sexos, é afetada.\n\n"
        "A pergunta: qual o tipo de herança?",
        "Pais saudáveis com filhos homens afetados: a mãe portadora (XᴬXᵃ) passa o Xᵃ ao filho, que só tem um X. Pai "
        "afetado (XᵃY) com mãe portadora (XᴬXᵃ): filhas XᴬXᵃ ou XᵃXᵃ (50% afetadas) e filhos XᴬY ou XᵃY (50% "
        "afetados). É herança **recessiva ligada ao X**. Resposta **A**.",
        {"B": "Se fosse dominante ligada ao X, pais saudáveis não teriam filhos afetados.",
         "C": "Herança ligada ao Y passa de pai para todos os filhos homens e nunca afeta mulheres.",
         "D": "Na autossômica, homens e mulheres seriam afetados igualmente quando os pais são saudáveis.",
         "E": "Na dominante autossômica, pais saudáveis não teriam filhos afetados."},
        "Monte o cruzamento XᵃY x XᴬXᵃ e confira se dá 50% de afetados nos dois sexos.",
        [cl(BIO, "Hereditariedade e diversidade da vida", "Aspectos genéticos do funcionamento do corpo humano",
            "Herança recessiva ligada ao X"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de "
            "características hereditárias", "Consanguinidade e doenças raras")],
        "identificar o padrão de herança a partir da distribuição de afetados por sexo.",
        "o texto dá dois cruzamentos que só se explicam juntos pela herança ligada ao X.",
        "D atrai por causa dos casamentos consanguíneos, que lembram herança autossômica recessiva.",
        "Monte heredogramas com a turma usando o caso da hemofilia na família da rainha Vitória.",
        "Distrofias musculares ligadas ao X (como a de Duchenne) têm novos tratamentos com terapia gênica.",
        extra_prof=("hemofilia",)),
    "81": ficha(
        81, "processo Claus e chuva ácida",
        "A **dessulfurização** do diesel oxida o enxofre do **H₂S** a enxofre sólido, que é removido. No **processo "
        "Claus**, parte do H₂S vira **SO₂**, que oxida o resto do H₂S. Os compostos de enxofre restantes e as demais "
        "moléculas do diesel queimam no motor.\n\n"
        "A pergunta: na combustão do diesel, que emissão o processo Claus minimiza?",
        "Enxofre queimado no motor vira **SO₂** e depois SO₃, que com a água da chuva forma ácidos (H₂SO₃, H₂SO₄): é a "
        "**chuva ácida**. Retirar o enxofre antes reduz esses gases. Resposta **D**.",
        {"A": "Hidrocarbonetos vêm do próprio combustível, não do enxofre.",
         "B": "Os óxidos de nitrogênio vêm do N₂ do ar queimado em alta temperatura, não do enxofre.",
         "C": "O monóxido de carbono vem da combustão incompleta do carbono.",
         "E": "O principal gás de efeito estufa da combustão é o CO₂, que não depende do enxofre."},
        "O processo retira enxofre. Que gás o enxofre formaria ao queimar, e o que esse gás causa?",
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica",
            "SO₂ e chuva ácida"),
         cl(QUI, "Energias Químicas no Cotidiano", "Petróleo, gás natural e carvão", "Dessulfurização do diesel")],
        "relacionar a remoção do enxofre dos combustíveis à redução da chuva ácida.",
        "o texto fala só de compostos de enxofre.",
        "B: NOx também causa chuva ácida, mas não depende do enxofre; é preciso ligar a causa ao processo.",
        "Faça a experiência de queimar um palito de fósforo (enxofre) num frasco com água e indicador e veja o pH cair.",
        "O diesel S10 (10 ppm de enxofre) substituiu versões com muito mais enxofre nas grandes cidades brasileiras.",
        extra_prof=("ag16p_quim", "poluicao_atm")),
    "82": ficha(
        82, "corrente de choque com a pele molhada",
        "A resistência do corpo humano vai de **1 000 Ω (pele molhada)** a **100 000 Ω (pele seca)**. Uma pessoa "
        "descalça, com os pés molhados, pisou num fio desencapado sob **120 V**.\n\n"
        "A pergunta: qual a intensidade máxima da corrente que passou pelo corpo?",
        "Corrente máxima ocorre com a **menor resistência** (pele molhada): i = U / R = 120 / 1 000 = 0,12 A = "
        "**120 mA**. Resposta **B**.",
        {"A": "1,2 mA usa a resistência da pele seca (120 / 100 000): é a corrente **mínima**.",
         "C": "8,3 sai de inverter a conta (1 000 / 120).",
         "D": "833 sai de inverter a conta com a pele seca (100 000 / 120).",
         "E": "120 kA sai de multiplicar em vez de dividir (120 x 1 000)."},
        "Corrente máxima com resistência mínima. Use i = U / R.",
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Choque elétrico e resistência da pele")],
        "aplicar a lei de Ohm e reconhecer que a menor resistência dá a maior corrente.",
        "a conta é uma divisão.",
        "escolher a resistência certa (molhada) e não inverter a fórmula; cada erro tem sua alternativa.",
        "Discuta por que é perigoso mexer em aparelhos elétricos com as mãos molhadas e para que serve o DR.",
        "O dispositivo DR (diferencial residual), obrigatório em áreas molhadas, desliga o circuito com cerca de 30 mA de fuga."),
    "83": ficha(
        83, "associação de pilhas para uma lâmpada de 6 V",
        "Há uma lâmpada de **6 V e 12 W** e **4 pilhas de 1,5 V**. As alternativas mostram montagens: **A** três "
        "pilhas em paralelo ligadas em série a uma quarta; **B** dois ramos em paralelo, cada um com duas pilhas em "
        "série; **C** as quatro pilhas **em série**; **D** dois pares em paralelo ligados em série; **E** as quatro "
        "em paralelo.\n\n"
        "A pergunta: qual associação faz a lâmpada brilhar mais?",
        "Em série, as tensões se somam; em paralelo, a tensão é a de uma pilha. **C**: 4 x 1,5 = **6 V**, a tensão "
        "nominal da lâmpada, que brilha com sua potência máxima (12 W). As outras dão 3 V ou 1,5 V. Resposta **C**.",
        {"A": "Paralelo de três (1,5 V) em série com uma (1,5 V): 3 V.",
         "B": "Cada ramo tem 2 em série (3 V); os ramos em paralelo continuam dando 3 V.",
         "D": "Cada par em paralelo dá 1,5 V; dois pares em série dão 3 V.",
         "E": "Quatro em paralelo: só 1,5 V."},
        "Calcule a tensão de cada montagem: série soma, paralelo não soma.",
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Associação de geradores"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Representação gráfica de circuitos", "Leitura de esquemas")],
        "calcular a tensão de associações de pilhas em série e em paralelo.",
        "só uma montagem soma as quatro tensões.",
        "B e D misturam série e paralelo; é preciso analisar por partes.",
        "Monte as associações com pilhas e uma lampadinha de lanterna e compare o brilho.",
        "Baterias de carros elétricos são milhares de células combinadas em série (tensão) e paralelo (capacidade)."),
    "84": ficha(
        84, "massa de CO₂ emitida numa viagem",
        "Um carro percorreu **600 km** consumindo **1 L de gasolina a cada 15 km**. Cada litro contém **0,6 kg de "
        "carbono**. Massas molares: C = 12, O = 16 g/mol.\n\n"
        "A pergunta: qual a massa de CO₂ emitida?",
        "Litros: 600 / 15 = 40 L. Carbono: 40 x 0,6 = 24 kg. Cada 12 g de C vira 44 g de CO₂ (C + O₂ → CO₂): "
        "24 x 44/12 = **88 kg**. Resposta **D**.",
        {"A": "24 kg é só a massa de carbono; falta transformar em CO₂.",
         "B": "33 kg sai de multiplicar por 44/32 (usando a massa do O₂ em vez da do C).",
         "C": "40 é o número de litros, não uma massa de CO₂.",
         "E": "147 kg sai de tratar os 40 litros como 40 kg de carbono (40 x 44/12 ≈ 146,7)."},
        "Calcule litros, depois kg de carbono, e por fim use a proporção 12 g de C para 44 g de CO₂.",
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Emissão de CO₂ por combustão"),
         cl(QUI, "Energias Químicas no Cotidiano", "Impactos ambientais de combustíveis fosseis",
            "Pegada de carbono do transporte")],
        "calcular a massa de CO₂ produzida a partir do carbono do combustível.",
        "a sequência de contas é curta e os números são redondos.",
        "parar no carbono (A) ou usar a massa molar errada (B).",
        "Peça aos alunos que calculem a pegada de carbono de uma viagem da família e comparem carro, ônibus e avião.",
        "Inventários de emissões e créditos de carbono usam exatamente essa conta (fator de emissão do combustível).",
        extra_prof=("ag16p_quim", "efeito_estufa")),
    "85": ficha(
        85, "teste de paternidade por bandas de DNA",
        "Figura com as bandas de DNA do **garoto**, da **mãe** e de **cinco voluntários**. O garoto tem seis bandas; "
        "três delas aparecem também na mãe. As outras três (a segunda, a terceira e a última de cima para baixo) "
        "precisam ter vindo do pai.\n\n"
        "A pergunta: quem é o pai biológico?",
        "Toda banda do filho que **não veio da mãe** tem de estar no pai. Só o **4º voluntário** tem as três bandas "
        "paternas do garoto (na segunda, terceira e última posições). Resposta **D**.",
        {"A": "O 1º voluntário não tem nenhuma das três bandas paternas do garoto.",
         "B": "O 2º voluntário coincide com o garoto na banda de cima (que veio da mãe) e na última, mas não tem a "
              "segunda nem a terceira banda paterna.",
         "C": "O 3º voluntário pode coincidir na última banda, mas não tem a segunda nem a terceira banda paterna.",
         "E": "O 5º voluntário não tem nenhuma das três bandas paternas do garoto."},
        "Risque as bandas do garoto que coincidem com as da mãe. Quem tem todas as que sobraram?",
        [cl(BIO, "Moléculas, células e tecidos", "Aplicações de tecnologias relacionadas ao DNA a investigações "
            "científicas, determinação da paternidade, investigação criminal e identificação de indivíduos",
            "Teste de paternidade por eletroforese")],
        "interpretar um padrão de bandas de DNA para identificar o pai biológico.",
        "a mãe está no gel; basta eliminar as bandas maternas.",
        "B e C: o 2º e o 3º voluntários dividem uma ou duas bandas com o garoto; o pai precisa ter **todas** as "
        "bandas que não vieram da mãe.",
        "Recorte \"bandas\" de papel e faça a atividade de paternidade em grupos.",
        "Exames de DNA são usados em programas de identificação de desaparecidos e em ações de reconhecimento de paternidade."),
    "86": ficha(
        86, "sacolas biodegradáveis",
        "Reportagem: é quase impossível ao consumidor distinguir a sacola **biodegradável** da comum, de "
        "**polietileno**. Alguns governos municipais exigem que supermercados ofereçam sacolas biodegradáveis.\n\n"
        "A pergunta: por que os governos tomaram essa atitude?",
        "O polietileno demora centenas de anos para se decompor; a sacola biodegradável é **decomposta rapidamente por "
        "bactérias** e outros microrganismos, reduzindo o acúmulo de lixo. Resposta **E**.",
        {"A": "As sacolas biodegradáveis costumam ser **menos** resistentes.",
         "B": "Não há escassez de derivados de petróleo para sacolas.",
         "C": "Em geral as biodegradáveis são **mais caras**.",
         "D": "A capacidade de produção não é o motivo; a vantagem ambiental é a decomposição."},
        "Qual é o problema ambiental das sacolas comuns? Qual alternativa o resolve?",
        [cl(QUI, "Compostos de Carbono", "Polietileno, poliestireno, PVC, Teflon, náilon", "Polímeros biodegradáveis"),
         cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Decomposição por microrganismos")],
        "relacionar biodegradabilidade à decomposição por microrganismos.",
        "o próprio nome \"biodegradável\".",
        "D cita fonte renovável, vantagem real de alguns bioplásticos, mas não é o motivo da exigência.",
        "Enterre pedaços de sacola comum, sacola biodegradável e papel e observe por algumas semanas.",
        "Leis municipais e estaduais sobre sacolas plásticas se multiplicaram; algumas cobram pelas sacolas.",
        extra_prof=("polimero", "decomposicao")),
    "87": ficha(
        87, "por que vemos os objetos",
        "Crianças, ao brincar de esconde-esconde, tapam os olhos acreditando que assim não serão vistas.\n\n"
        "A pergunta: por que essa percepção contraria o conhecimento científico?",
        "Os objetos são vistos porque **refletem a luz** (fótons) de uma fonte, e essa luz **chega aos olhos** de quem "
        "olha. Os olhos não emitem nada: tapar os próprios olhos só impede a criança de ver, não de ser vista. "
        "Resposta **A**.",
        {"B": "A maioria dos objetos não gera luz; eles refletem a luz de uma fonte.",
         "C": "Os olhos não emitem fótons (essa era uma ideia antiga, a teoria da emissão visual).",
         "D": "Também supõe fótons emitidos pelos olhos.",
         "E": "Também supõe que os olhos emitem fótons."},
        "Os olhos emitem ou recebem luz?",
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Reflexão e refração", "Visão por reflexão da luz")],
        "explicar a visão pela luz refletida que chega aos olhos.",
        "três alternativas falam em olhos que emitem luz, o que é fácil de descartar.",
        "pouca; a dúvida é só entre A e B (o objeto reflete, não gera, a luz).",
        "Em sala escura, mostre que nada é visto sem fonte de luz, mesmo com os olhos abertos.",
        "Pesquisas mostram que concepções como a dos olhos que emitem raios persistem até em adultos."),
    "88": ficha(
        88, "película de óleo de cozinha na água",
        "O descarte de **óleo de cozinha** no esgoto contamina rios; forma-se uma **película de óleo na superfície** "
        "que dificulta as trocas gasosas e reduz a entrada de luz.\n\n"
        "A pergunta: que propriedade do óleo está relacionada a esses problemas?",
        "O óleo não se mistura com a água (é apolar) e é **menos denso** que ela, por isso **flutua** e forma a "
        "película na superfície. Resposta **C**.",
        {"A": "É o contrário: o óleo é imiscível em água.",
         "B": "O óleo não reage com a água; apenas fica por cima.",
         "D": "O óleo é **mais** viscoso que a água; e viscosidade não explica a película na superfície.",
         "E": "O ponto de ebulição não tem relação com a película."},
        "Por que a película fica **em cima** da água, e não no fundo?",
        [cl(QUI, "Materiais, suas propriedades e usos", "Propriedades de materiais", "Densidade e imiscibilidade do óleo"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição e tratamento de "
            "água", "Óleo de cozinha no esgoto")],
        "relacionar a película de óleo à menor densidade e à imiscibilidade.",
        "a palavra \"superfície\" no texto.",
        "A inverte a propriedade; D usa \"baixa viscosidade\", que é falso para o óleo.",
        "Coloque óleo num copo d'água com um pouco de corante e observe a separação e a película.",
        "Pontos de coleta transformam óleo usado em sabão e biodiesel, evitando o descarte no esgoto.",
        extra_prof=("ag16p_quim",)),
    "89": ficha(
        89, "nitrificação no ciclo do nitrogênio",
        "Um produtor de arroz teve queda de produtividade. O solo tinha **muito íon amônio (NH₄⁺)** e **pouco nitrito "
        "(NO₂⁻) e nitrato (NO₃⁻)**, compostos que participam do ciclo do nitrogênio.\n\n"
        "A pergunta: em que etapa do ciclo se formam os compostos em baixa concentração?",
        "Bactérias **nitrificantes** transformam amônio em nitrito (Nitrosomonas) e nitrito em nitrato (Nitrobacter): "
        "é a **nitrificação**. Se há amônio sobrando e pouco nitrito e nitrato, é essa etapa que está falhando "
        "(por exemplo, em solo alagado, sem oxigênio). Resposta **A**.",
        {"B": "Assimilação é a absorção do nitrato pelas plantas; consome nitrato, não forma.",
         "C": "Amonização forma amônio a partir da matéria orgânica; o amônio está alto.",
         "D": "Desnitrificação transforma nitrato em N₂; consome nitrato, não forma.",
         "E": "Fixação transforma N₂ em amônia; não forma nitrito nem nitrato."},
        "Que etapa transforma amônio em nitrito e nitrato?",
        [cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Ciclo do nitrogênio: nitrificação")],
        "identificar a etapa do ciclo do nitrogênio que produz nitrito e nitrato.",
        "o texto dá os compostos em falta.",
        "D atrai quem lembra que a desnitrificação envolve nitrato, sem lembrar se ela forma ou consome.",
        "Monte um esquema do ciclo com setas e peça que os alunos indiquem quais bactérias atuam em cada seta.",
        "Fertilizantes nitrogenados e o uso de inibidores de nitrificação são debatidos por causa das emissões de óxido nitroso."),
    "90": ficha(
        90, "fissão do urânio-235 comparada à gasolina",
        "A fissão do ²³⁵U libera **8 x 10¹⁰ J/g**; a combustão da gasolina, **5 x 10⁴ J/g**.\n\n"
        "A pergunta: qual a ordem de grandeza da massa de gasolina que dá a mesma energia que a fissão de **1 kg** "
        "de ²³⁵U?",
        "Energia de 1 kg (1 000 g) de urânio: 8 x 10¹⁰ x 10³ = 8 x 10¹³ J. Massa de gasolina: 8 x 10¹³ / 5 x 10⁴ = "
        "**1,6 x 10⁹ g** (1 600 toneladas): ordem de **10⁹ g**. Resposta **E**.",
        {"A": "10³ g é a massa de urânio (1 kg), não a de gasolina.",
         "B": "10⁴ g não sai de nenhuma conta simples que conferimos; é 100 mil vezes menor que o resultado.",
         "C": "10⁵ g também não sai de erro simples conferido; é 10 mil vezes menor que o resultado.",
         "D": "10⁶ g sai de esquecer de converter 1 kg em 1 000 g (8 x 10¹⁰ / 5 x 10⁴ = 1,6 x 10⁶)."},
        "Converta 1 kg em gramas antes de multiplicar.",
        [cl(QUI, "Energias Químicas no Cotidiano", "Energia nuclear", "Fissão nuclear x combustão"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Notação Científica", "Ordem de grandeza")],
        "comparar energias por massa com notação científica.",
        "a conta é uma divisão de potências de 10.",
        "D é a armadilha: esquecer a conversão de kg para g.",
        "Peça aos alunos que estimem quantos caminhões-tanque de gasolina equivalem a 1 kg de urânio-235.",
        "O debate sobre energia nuclear voltou com reatores modulares pequenos e com Angra 3.",
        extra_prof=("ag16p_quim",)),
}

salvar(PROVA, F)

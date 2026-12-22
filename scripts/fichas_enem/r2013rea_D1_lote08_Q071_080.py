#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 1º dia (caderno 3 branco): fichas das questões 71 a 80 (Ciências da Natureza).

Texto e figuras conferidos nas páginas 26-29 do PDF do INEP (Q77: ilustração em cinco etapas, da extração de
células da pele à revitalização dos neurônios).
"""
from base import cl, mc, salvar
from r2013rea_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

# Links vistos nos resultados do WebSearch (22/12/2026; Firecrawl sem créditos). Descomplica: "caderno cinza", com
# texto e numeração iguais aos do caderno 3 branco.
# Letra vista no resultado: Q71 D, Q72 B, Q73 C, Q74 B, Q75 D, Q76 E, Q77 E, Q78 B, Q80 E (todas iguais ao gabarito).
# Q79: duas buscas só trouxeram o início do enunciado na lista geral do Descomplica, sem a página da questão:
# fica sem link de resolução (a ficha diz "sem resolução publicada localizada"; resposta refeita aqui).
registrar("71", "algas-marinhas-podem-ser-utilizadas-para-reduzir-contaminacao-por-metais-pesados-em-ambientes/")
registrar("72", "em-um-violao-afinado-quando-se-toca-corda-la-com-seu-comprimento-efetivo-harmonico-fundamental/")
registrar("73", "um-enfeite-para-berco-e-constituido-de-um-aro-metalico-com-um-ursinho-pendurado-que-gira-com-veloci/")
registrar("74", "hematita-fe2o3-alem-de-ser-utilizada-para-obtencao-aco-tambem-e-utilizada-como-um-catalis/")
registrar("75", "6523/")
registrar("76", "o-instituto-luiz-coimbra-ufrj-lancou-o-primeiro-onibus-urbano-movido-hidrogenio-hemisferio-su/")
registrar("77", "o-estudo-comportamento-dos-neuronios-ao-longo-de-nossa-vida-pode-aumentar-possibilidade-de-cura/")
registrar("78", "visando-reduzir-poluicao-sonora-de-uma-cidade-camara-de-vereadores-aprovou-uma-lei-que-impoe-o/")
registrar("80", "o-manguezal-e-um-dos-mais-ricos-ambientes-planeta-possui-uma-grande-concentracao-de-vida-susten/")

MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
ONDAS = "Oscilações, ondas, óptica e radiação"
TQE = "Transformações Químicas e Energia"
DIN = "Dinâmica das Transformações Químicas"
MAT = "Materiais, suas propriedades e usos"
ECO = "Ecologia e ciências ambientais"
MOL = "Moléculas, células e tecidos"
IDENT = "Identidade dos seres vivos"

F = {
    "71": mc(
        "Texto (Revista Pesquisa Fapesp, 2011): **algas marinhas** podem ser usadas para reduzir a contaminação por **metais pesados** em ambientes aquáticos. Funcionam como uma \"esponja biológica\", absorvendo esses poluentes, que ficam imobilizados no vacúolo das células.\n\nNesse processo, as algas atuam como agentes de quê?",
        "Usar **seres vivos** para retirar ou neutralizar poluentes do ambiente se chama **biorremediação**. As algas absorvem os metais pesados e os prendem dentro das células, limpando a água. Resposta **D**.",
        {"A": "Biodigestão é a decomposição de matéria orgânica por microrganismos, como num biodigestor; não remove metais.",
         "B": "Eutrofização é o excesso de nutrientes na água; é um problema ambiental, não uma forma de limpeza.",
         "C": "Desnitrificação é a transformação de compostos nitrogenados em gás nitrogênio por bactérias.",
         "E": "Biomonitoração usa seres vivos para indicar a poluição, não para removê-la."},
        "As algas apenas indicam a poluição ou retiram os metais da água? Qual é o nome do uso de seres vivos para limpar o ambiente?",
        recs("71"),
        [cl(BIO, ECO, "Tecnologias ambientais", "Biorremediação com algas"),
         cl(BIO, ECO, "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Contaminação da água por metais pesados")],
        prof("71",
             "nomear como biorremediação o uso de algas para retirar metais pesados da água.",
             "o texto diz que as algas absorvem e imobilizam os poluentes.",
             "o aluno pode confundir biorremediação com biomonitoração, que só indica a poluição."),
        "Peça que os alunos pesquisem outros exemplos de biorremediação, como bactérias que degradam petróleo em vazamentos.",
        "A biorremediação é estudada para recuperar áreas contaminadas por mineração e vazamentos de óleo.",
        recsp("71"),
        fontes("71")),
    "72": mc(
        "Num violão afinado, a corda Lá tocada com seu comprimento efetivo (harmônico fundamental) produz som de **440 Hz**.\n\nSe a mesma corda for pressionada na **metade do seu comprimento**, o que acontece com a frequência do novo harmônico?",
        "No harmônico fundamental, o **comprimento de onda** é o dobro do comprimento da corda que vibra. Se a parte que vibra cai para a metade, o comprimento de onda também **cai para a metade**.\n\nA velocidade da onda na corda não muda (mesma corda, mesma tensão). Como v = λ·f, se λ cai à metade, a **frequência dobra**: 880 Hz. Resposta **B**.",
        {"A": "Encurtar a corda diminui o comprimento de onda; a frequência aumenta, não diminui.",
         "C": "Com o comprimento de onda reduzido à metade e a velocidade constante, a frequência dobra, não quadruplica.",
         "D": "O comprimento de onda cai à metade, não à quarta parte, e a frequência dobra.",
         "E": "A frequência depende do comprimento da corda que vibra; é por isso que se pressionam as cordas para tocar notas diferentes."},
        "Quando a parte da corda que vibra fica menor, o som fica mais grave ou mais agudo? Que equação liga velocidade, comprimento de onda e frequência?",
        recs("72"),
        [cl(FIS, ONDAS, "Propagação: relação entre velocidade, frequência e comprimento de onda", "Frequência e comprimento da corda"),
         cl(FIS, ONDAS, "Fenômenos ondulatórios", "Ondas estacionárias e harmônico fundamental")],
        prof("72",
             "relacionar a redução do comprimento da corda à redução do comprimento de onda e ao aumento da frequência.",
             "a experiência de tocar um violão ou de ouvir as notas ficarem mais agudas ajuda.",
             "o aluno precisa saber que a velocidade da onda na corda não muda e aplicar v = λ·f."),
        "Leve um violão ou um elástico esticado e mostre que, ao encurtar a parte que vibra, o som fica mais agudo.",
        "Afinadores eletrônicos e aplicativos medem a frequência das notas para afinar instrumentos.",
        recsp("72"),
        fontes("72")),
    "73": mc(
        "Um enfeite de berço tem um aro metálico com um ursinho pendurado, que gira com **velocidade angular constante**. O aro fica na **horizontal**, e o movimento do ursinho é projetado na parede pela sua **sombra**.\n\nEnquanto o ursinho gira, que movimento a sombra descreve?",
        "O ursinho faz um **movimento circular uniforme** num plano horizontal. A parede é vertical, então a sombra só mostra o movimento de um lado para o outro: ela vai e volta numa **linha reta**. Nas pontas, a sombra para e volta; no meio, é mais rápida. Esse vaivém é o **movimento harmônico simples (MHS)**: a projeção de um movimento circular uniforme sobre uma reta. Resposta **C**.",
        {"A": "A sombra na parede não faz um círculo; ela só se move de um lado para o outro.",
         "B": "A sombra muda de velocidade (para nas pontas e é mais rápida no meio); não é uniforme.",
         "D": "A sombra não faz trajetória circular, e o ursinho gira com velocidade constante.",
         "E": "A aceleração da sombra muda de sentido a cada vaivém; não é uniformemente variada."},
        "O que a sombra faz quando o ursinho está mais perto e mais longe da parede? Ela anda em círculo ou vai e volta?",
        recs("73"),
        [cl(FIS, MOV, "Casos especiais de movimentos e suas regularidades observáveis", "Movimento harmônico simples como projeção do circular uniforme"),
         cl(FIS, ONDAS, "Período, frequência, ciclo", "Movimento periódico")],
        prof("73",
             "reconhecer a projeção de um movimento circular uniforme como movimento harmônico simples.",
             "imaginar a sombra indo e voltando na parede leva à ideia de vaivém.",
             "o aluno precisa perceber que a velocidade da sombra varia (para nas extremidades)."),
        "Projete na parede, com uma lanterna, a sombra de uma bolinha presa à borda de um disco girando e peça que os alunos descrevam o movimento.",
        "Pêndulos de relógio e molas em amortecedores de carros fazem movimentos semelhantes ao harmônico simples.",
        recsp("73"),
        fontes("73")),
    "74": mc(
        "Texto de M. A. F. Medeiros (Química Nova na Escola, 2010): a **hematita** (α-Fe₂O₃), além de ser usada para obter aço, também é usada como **catalisador** de processos químicos, como a síntese da **amônia**, importante matéria-prima da indústria agroquímica.\n\nPor que o uso da hematita torna a produção de amônia economicamente viável?",
        "Um **catalisador** oferece um caminho de reação com **menor energia de ativação**. Assim, a reação fica **mais rápida** e a amônia é produzida em menos tempo, com menor gasto. O catalisador não é consumido. Resposta **B**.",
        {"A": "O catalisador aumenta a rapidez da reação, não a diminui.",
         "C": "O catalisador não muda a variação de entalpia da reação.",
         "D": "O catalisador não muda a quantidade de produto no equilíbrio; só faz a reação chegar mais rápido a ele.",
         "E": "O catalisador diminui o tempo de processamento, não aumenta."},
        "O que um catalisador faz com a energia necessária para a reação começar? E com a velocidade da reação?",
        recs("74"),
        [cl(QUI, DIN, "Energia de ativação", "Ação do catalisador"),
         cl(QUI, DIN, "Fatores que alteram a velocidade de reação: concentração, pressão, temperatura e catalisador", "Catalisador de ferro na síntese da amônia")],
        prof("74",
             "explicar a ação do catalisador pela diminuição da energia de ativação.",
             "as alternativas A e E contrariam a ideia, conhecida, de que o catalisador acelera a reação.",
             "o aluno pode achar que o catalisador aumenta a quantidade de produto (alternativa D)."),
        "Desenhe com a turma o gráfico de energia de uma reação com e sem catalisador e compare as duas \"montanhas\".",
        "A amônia é usada na fabricação de fertilizantes nitrogenados, essenciais para a agricultura.",
        recsp("74"),
        fontes("74")),
    "75": mc(
        "Por sua resistência mecânica, baixa condutividade térmica e **transparência** à luz, o vidro é cada vez mais usado na construção civil, em portas, janelas e telhados. A transparência economiza energia elétrica de iluminação. Microscopicamente, ela depende de como a luz interage com os **elétrons** dos átomos do vidro.\n\nComo a transparência pode ser explicada?",
        "Um material é transparente quando a luz **atravessa** sem ser absorvida e **sem mudar de direção de forma desordenada**: dá para ver através dele. No vidro, a luz visível **não é absorvida pelos elétrons** e segue seu caminho em **trajetórias regulares**. Resposta **D**.",
        {"A": "Se a luz fosse absorvida e virasse calor, o vidro seria opaco e esquentaria muito.",
         "B": "Reemitir a luz em todas as direções espalharia a luz; o vidro seria translúcido, não transparente.",
         "C": "Luz espalhada em várias direções deixa o material translúcido, como o vidro jateado.",
         "E": "Reemitir a luz de volta pela mesma trajetória é reflexão, como num espelho."},
        "Ao olhar através de uma janela, a imagem do outro lado fica nítida. O que isso diz sobre o caminho da luz dentro do vidro?",
        recs("75"),
        [cl(FIS, ONDAS, "Ondas em diferentes meios de propagação", "Materiais transparentes, translúcidos e opacos"),
         cl(QUI, MAT, "Relação entre estruturas, propriedade e aplicação das substâncias", "Transparência do vidro")],
        prof("75",
             "explicar a transparência do vidro pela passagem da luz sem absorção e sem espalhamento.",
             "a experiência cotidiana de ver nitidamente através de uma janela ajuda.",
             "o aluno precisa diferenciar transparente (luz passa em ordem), translúcido (luz espalhada) e opaco (luz absorvida)."),
        "Mostre à turma vidro liso, vidro jateado e papelão e peça que classifiquem cada um como transparente, translúcido ou opaco.",
        "Projetos de arquitetura usam vidro para aproveitar a luz natural e reduzir o gasto com iluminação.",
        recsp("75"),
        fontes("75")),
    "76": mc(
        "Notícia (I. Fraga, Ciência Hoje, 2010): o Instituto Luiz Coimbra (UFRJ) lançou o primeiro ônibus urbano movido a **hidrogênio** do Hemisfério Sul, com tecnologia nacional. Uma de suas fontes de energia é a **pilha de combustível**, em que o hidrogênio reage com o oxigênio do ar, formando água.\n\nNa pilha de combustível, de onde vem a energia cinética que move o ônibus?",
        "Na pilha de combustível, o hidrogênio **perde elétrons** (oxidação) e o oxigênio **ganha elétrons** (redução). Esses elétrons passam por um circuito externo: é uma **corrente elétrica**. Essa **eletricidade, gerada pela reação de oxirredução**, alimenta o motor elétrico que move o ônibus. Resposta **E**.",
        {"A": "A formação de água libera energia; não absorve calor.",
         "B": "Na pilha a água forma-se em reação controlada; o ônibus não é movido por expansão de gás.",
         "C": "Na pilha de combustível a energia sai como eletricidade, e não como calor de uma queima.",
         "D": "A reação não move o ônibus por contração dos gases; a energia vem da corrente elétrica."},
        "Uma pilha produz que tipo de energia? Como essa energia faz o ônibus andar?",
        recs("76"),
        [cl(QUI, TQE, "Pilha", "Pilha (célula) de combustível de hidrogênio"),
         cl(QUI, TQE, "Reação de oxirredução", "Oxidação do hidrogênio e redução do oxigênio")],
        prof("76",
             "identificar a eletricidade gerada pela oxirredução como a fonte de energia da pilha de combustível.",
             "a palavra \"pilha\" lembra a geração de eletricidade.",
             "a alternativa C atrai quem pensa na combustão do hidrogênio, que libera calor."),
        "Monte uma pilha simples (limão, cobre e zinco) e acenda um LED para mostrar a conversão de energia química em elétrica.",
        "Veículos com célula de combustível de hidrogênio são testados como alternativa de baixa emissão de poluentes.",
        recsp("76"),
        fontes("76")),
    "77": mc(
        "Texto (G. Heidrich, Revista Galileu, 2011): estudar os neurônios pode ajudar no tratamento do **autismo**. A ilustração mostra cinco etapas de um experimento:\n\n1. **Extração:** células de pele retiradas de pacientes autistas e saudáveis.\n2. **Regressão:** essas células voltaram a ser células-tronco, capazes de virar vários tipos de célula.\n3. **Redes neurais:** num **ambiente que imita o cérebro**, com **vitaminas e sais**, as células-tronco viram neurônios.\n4. **Defeito:** os neurônios vindos de autistas atrofiam e fazem menos sinapses.\n5. **Revitalização:** em teste, o hormônio IGF1 e o antibiótico gentamicina revertem a atrofia.\n\nPelo experimento, o que estimula a diferenciação das células-tronco em neurônios?",
        "A **diferenciação** (célula-tronco virando neurônio) acontece na **etapa 3**: as células são colocadas num **meio de cultura que imita o cérebro**, com **vitaminas e sais**. Resposta **E**.",
        {"A": "A extração (etapa 1) só fornece as células; não as transforma em neurônios.",
         "B": "A regressão (etapa 2) transforma células de pele em células-tronco, o caminho contrário da diferenciação.",
         "C": "O neurônio autista é resultado da diferenciação, não a causa dela.",
         "D": "O IGF1 e a gentamicina (etapa 5) revertem a atrofia de neurônios já formados."},
        "Em qual etapa as células-tronco viram neurônios? O que foi feito nessa etapa?",
        recs("77"),
        [cl(BIO, MOL, "Diferenciação celular", "Células-tronco e diferenciação em neurônios"),
         cl(BIO, MOL, "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Reprogramação de células da pele")],
        prof("77",
             "localizar na ilustração a etapa de diferenciação e o fator que a estimula.",
             "a etapa 3 diz literalmente que, no ambiente que imita o cérebro, as células-tronco viram neurônios.",
             "o aluno precisa diferenciar regressão (etapa 2), diferenciação (etapa 3) e revitalização (etapa 5)."),
        "Peça que os alunos ordenem as etapas do experimento em cartões e expliquem o que acontece com a célula em cada uma.",
        "Pesquisas com células reprogramadas a partir da pele seguem sendo usadas para estudar doenças do sistema nervoso.",
        recsp("77"),
        fontes("77")),
    "78": mc(
        "Para reduzir a poluição sonora, a Câmara de Vereadores de uma cidade aprovou uma lei que limita a **40 dB** (decibéis) o nível sonoro permitido após as 22 horas.\n\nQue característica da onda sonora os vereadores estão limitando?",
        "O **decibel** mede o **nível de intensidade sonora**, isto é, o quanto o som é forte (o \"volume\"). A intensidade depende da **amplitude** da onda: quanto maior a amplitude, mais forte o som. Limitar os decibéis é limitar a amplitude. Resposta **B**.",
        {"A": "Altura é o que diferencia som grave de agudo; depende da frequência, não do volume.",
         "C": "A frequência define se o som é grave ou agudo, não se é forte ou fraco.",
         "D": "A velocidade do som depende do meio (ar), não do volume.",
         "E": "O timbre é o que diferencia instrumentos tocando a mesma nota."},
        "O decibel mede se o som é forte ou fraco, grave ou agudo? Qual característica da onda define se um som é forte?",
        recs("78"),
        [cl(FIS, ONDAS, "Pulsos e ondas", "Amplitude e intensidade sonora"),
         cl(FIS, ONDAS, "Ondas em diferentes meios de propagação", "Qualidades do som: intensidade, altura e timbre")],
        prof("78",
             "relacionar o nível sonoro em decibéis à amplitude da onda.",
             "a ideia de \"volume\" do som é conhecida.",
             "na linguagem do dia a dia, \"som alto\" quer dizer som forte, mas na física \"altura\" é outra coisa (grave ou agudo)."),
        "Use um aplicativo de decibelímetro no celular para medir o nível sonoro na sala em silêncio, conversando e com música.",
        "Leis municipais sobre barulho noturno e normas sobre ruído no trabalho usam o decibel como medida.",
        recsp("78"),
        fontes("78")),
    "79": mc(
        "Na indústria, os componentes do ar podem ser separados numa **coluna de fracionamento**, obtendo-se gases como oxigênio (O₂), nitrogênio (N₂) e argônio (Ar). O ar é comprimido e **se liquefaz**; depois é **expandido**, volta ao estado gasoso e seus componentes se separam um a um.\n\nEm que propriedade da matéria se baseia a ordem de separação dos gases?",
        "Quando o ar líquido volta a aquecer, cada componente **ferve** (vira gás) numa temperatura diferente. O primeiro a sair é o de **menor temperatura de ebulição**, o nitrogênio (cerca de −196 °C); depois vêm o argônio e o oxigênio. A separação se baseia na **temperatura de ebulição**. Resposta **E**.",
        {"A": "A separação de líquidos por fervura depende da temperatura de ebulição, não da densidade.",
         "B": "A pressão parcial indica a proporção de cada gás no ar; não define a ordem de separação.",
         "C": "A capacidade térmica não define em que temperatura cada substância ferve.",
         "D": "A condutividade térmica não define em que temperatura cada substância ferve."},
        "O ar líquido volta a virar gás aos poucos. O que faz um componente virar gás antes do outro?",
        recs("79"),
        [cl(QUI, MAT, "Misturas: tipos e métodos de separação", "Destilação fracionada do ar liquefeito"),
         cl(QUI, MAT, "Mudanças de estado", "Temperatura de ebulição dos componentes do ar")],
        prof("79",
             "reconhecer a temperatura de ebulição como base da separação fracionada dos componentes do ar.",
             "o texto descreve mudanças de estado (liquefação e volta ao gás).",
             "as alternativas usam propriedades físicas reais, e o aluno precisa ligar a separação à mudança de estado."),
        "Compare com a turma a destilação fracionada do petróleo e a do ar: nas duas, cada fração sai numa temperatura de ebulição.",
        "O oxigênio usado em hospitais e o nitrogênio líquido usado na conservação de material biológico são obtidos pela separação do ar.",
        recsp("79"),
        fontes("79")),
    "80": mc(
        "Texto de M. S. V. Nascimento (Ciência Hoje das Crianças): o **manguezal** é um dos ambientes mais ricos do planeta, com vida sustentada por nutrientes trazidos dos rios e pelas folhas que caem. Por causa dos sedimentos misturados à água salgada, o solo parece **lama**, mas dele resulta uma floresta capaz de sobreviver naquele **solo lodoso e salgado**.\n\nQue adaptações as plantas do manguezal apresentam para viver nesse ambiente?",
        "O solo do mangue é **encharcado** e tem **pouco oxigênio**. Algumas plantas têm **raízes respiratórias (pneumatóforos)**, que **saem do solo** e captam oxigênio **diretamente do ar**. Resposta **E**.",
        {"A": "Folhas em espinhos reduzem a perda de água em ambientes secos, como a Caatinga; o mangue é encharcado.",
         "B": "O mangue é um ambiente tropical; a queda de folhas em períodos frios não é uma adaptação típica dele.",
         "C": "Caules que armazenam água são adaptações a períodos de seca, que não é o problema do mangue.",
         "D": "No mangue a água é abundante; raízes profundas em busca de água são adaptações de ambientes secos."},
        "No solo do mangue falta água ou falta oxigênio? Que tipo de raiz resolve esse problema?",
        recs("80"),
        [cl(BIO, IDENT, "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Pneumatóforos das plantas do mangue"),
         cl(BIO, ECO, "Biomas brasileiros", "Manguezal")],
        prof("80",
             "relacionar os pneumatóforos à falta de oxigênio no solo encharcado do manguezal.",
             "o texto fala de solo lodoso, o que afasta as adaptações à seca.",
             "o aluno precisa saber que o problema do solo encharcado é a falta de oxigênio, não de água."),
        "Compare com a turma as raízes das plantas da Caatinga e do mangue: um ambiente tem falta de água e o outro, de oxigênio no solo.",
        "Os manguezais são áreas de preservação permanente e servem de berçário para muitas espécies de peixes e crustáceos.",
        recsp("80"),
        fontes("80")),
}

salvar(PROVA, F)

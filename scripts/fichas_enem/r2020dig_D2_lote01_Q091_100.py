#!/usr/bin/env python3
"""ENEM 2020 digital, 2º dia (caderno 7, azul): fichas das questões 91 a 100 (Ciências da Natureza).

Contas conferidas antes de gravar:
- Q91: Figura 2A: R_eq = r + R; Figura 2B: R_eq = r + R/3 (menor), logo a corrente entre C e D aumenta e o adaptador
  (r) dissipa mais (P = I² r). Tensão em cada R cai: V·(R/3)/(r + R/3) < V·R/(r + R).
- Q99: leituras possíveis são múltiplos da resolução: 11,04 = 552 × 0,02; 12,55 = 251 × 0,05 (C).
  11,01, 11,05: não são múltiplos de 0,02; 12,51 e 12,54: não são múltiplos de 0,05.
"""
from base import cl, mc, salvar
from r2020dig_D2_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar, topico

# Firecrawl sem créditos em 31/12/2026: endereços das páginas do Descomplica vistos no WebSearch (31/12; 5 buscas).
# Mesma numeração do caderno azul (conferida pelo texto). A letra apareceu só em resumo automático da busca (Q93 A,
# Q94 A, Q95 E, Q96 C, Q97 B, Q99 C), não no texto da página aberta: todas ficam com sem_letra=True.
for _k, _f in (("91", "comparando-se-figura-2b-com-figura-2a-verifica-se-que-o-possivel-superaquecimento-adaptador/"),
               ("92", "na-situacao-apresentada-concentracoes-relativas-de-mercurio-encontradas-nos-organismos-serao/"),
               ("93", "o-fenomeno-ondulatorio-que-permite-o-uso-dessa-capacidade-biologica-e/"),
               ("94", "na-superficie-dos-metais-sequencia-de-eventos-que-caracteriza-esse-efeito-de-forma-simplificada/"),
               ("95", "comparacao-dos-olhos-mencionada-representa-que-tipo-de-evolucao/"),
               ("96", "qual-componente-garante-o-suprimento-energetico-para-essas-celulas/"),
               ("97", "que-processo-aplicado-pilha-moida-permite-obter-essa-separacao/"),
               ("98", "esses-efeitos-sao-minimizados-na-terra-pela-acao-de-seusua/"),
               ("99", "quais-sao-possiveis-leituras-obtidas-com-o-uso-dos-paquimetros-e-b-em-milimetro-respectivamen/"),
               ("100", "os-frutos-da-pupunha-tem-cerca-de-1g-em-populacoes-silvestres-no-acre-mas-chegam-70-g-em-plantas/")):
    registrar(_k, _f, sem_letra=True)

# Conteúdos (exatamente como em data/enem/taxonomia.json)
ELE = "Fenômenos Elétricos e Magnéticos"
OND = "Oscilações, ondas, óptica e radiação"
ENER = "Energia, trabalho e potência"
BASE = "Conhecimentos básicos e fundamentais"
ECO = "Ecologia e ciências ambientais"
IDENT = "Identidade dos seres vivos"
MOL = "Moléculas, células e tecidos"
EVO = "Origem e evolução da vida"
HERED = "Hereditariedade e diversidade da vida"
MAT = "Materiais, suas propriedades e usos"
QTEC = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
QENER = "Transformações Químicas e Energia"

SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."


def T(prefixo):
    return topico("CN", prefixo)


F = {
    "91": mc(
        "Um adaptador de tomada tipo T permite ligar vários aparelhos numa só tomada, mas três aparelhos de alta potência no mesmo adaptador podem superaquecê-lo. Na Figura 2A, um aparelho de resistência **R** está ligado ao adaptador, de resistência **r**. Na Figura 2B, três aparelhos de resistência R, **em paralelo**, estão ligados ao mesmo adaptador. C e D são os terminais da tomada.\n\nA pergunta: comparando 2B com 2A, o superaquecimento do adaptador acontece por causa do aumento de quê?",
        "A tomada mantém a mesma tensão entre C e D. O que muda é a resistência equivalente do circuito:\n- na Figura 2A, **r + R**;\n- na Figura 2B, os três R em paralelo valem **R/3**, e o total fica **r + R/3**, que é menor.\n\nCom a mesma tensão e uma resistência menor, a **corrente entre C e D aumenta**. Toda essa corrente passa pelo adaptador, que esquenta mais (efeito Joule, P = I²·r). Resposta **D**.",
        {"A": "A tensão em cada aparelho até diminui na Figura 2B, porque o adaptador fica com uma parte maior da tensão da tomada.",
         "B": "A corrente total aumenta, mas ela se divide entre os três aparelhos; em cada R a corrente é menor que na Figura 2A.",
         "C": "A tensão entre C e D é a da tomada e não muda quando se ligam mais aparelhos.",
         "E": "A resistência equivalente entre C e D **diminui** (de r + R para r + R/3); é justamente isso que faz a corrente subir."},
        "A tomada fornece sempre a mesma tensão. O que acontece com a resistência total quando se ligam aparelhos em paralelo? E com a corrente?",
        recs("91"),
        [cl(FIS, ELE, T("Circuitos elétricos simples"), "Resistores em série e em paralelo num adaptador de tomada"),
         cl(FIS, ELE, T("Efeito Joule"), "Aquecimento do adaptador pela corrente")],
        prof("91",
             "relacionar a ligação de aparelhos em paralelo à queda da resistência equivalente e ao aumento da corrente que atravessa o adaptador.",
             "o enunciado traz os dois circuitos desenhados e lembra que C e D são a mesma tomada.",
             "é preciso perceber que a corrente total sobe enquanto a corrente em cada aparelho cai; B e E atraem quem não separa as duas coisas ou confunde o sentido da mudança da resistência.",
             "A H5 pede dimensionar circuitos ou dispositivos elétricos de uso cotidiano; aqui o passo decisivo é calcular como a resistência equivalente e a corrente mudam quando se ligam mais aparelhos ao mesmo adaptador."),
        "Dê valores (por exemplo, tomada de 127 V, r = 1 Ω e R = 30 Ω) e peça que a turma calcule a corrente e a potência dissipada no adaptador nos dois circuitos.",
        "Desde 2011, as tomadas e plugues novos no Brasil seguem o padrão de três pinos da norma NBR 14136; os adaptadores tipo T continuam à venda e são uma causa conhecida de aquecimento em instalações domésticas.",
        recsp("91"),
        fontes("91")),
    "92": mc(
        "O mercúrio (Hg) é o metal mais tóxico entre os contaminantes de efluentes, e o único que reconhecidamente causou mortes humanas por contaminação ambiental, sobretudo pela ingestão de organismos aquáticos contaminados. Num ecossistema aquático contaminado, o mercúrio é incorporado pelos organismos de todos os níveis tróficos.\n\nA pergunta: como serão as concentrações relativas de mercúrio nesses organismos?",
        "O mercúrio é absorvido com facilidade e **eliminado muito lentamente** pelo organismo, por isso se acumula nos tecidos. Cada consumidor come muitos organismos do nível abaixo e acumula o mercúrio de todos eles.\n\nAssim, a concentração **aumenta a cada nível trófico**: é a **biomagnificação** (ou magnificação trófica). Os níveis mais baixos têm menos mercúrio que os mais altos. Resposta **E**.",
        {"A": "Os decompositores se alimentam de restos de organismos de todos os níveis, inclusive dos topos da cadeia; não há razão para os produtores terem mais mercúrio que eles.",
         "B": "Se o mercúrio não se acumulasse, as concentrações seriam iguais; mas ele se acumula e aumenta ao longo da cadeia.",
         "C": "É o contrário: os consumidores secundários e terciários têm concentrações **mais altas** que os produtores.",
         "D": "Também é o contrário: os consumidores de maior ordem acumulam mais mercúrio que os primários."},
        "Um peixe grande come muitos peixes pequenos ao longo da vida. O que acontece com o mercúrio de todos eles?",
        recs("92"),
        [cl(BIO, ECO, T("A comunidade biológica"), "Biomagnificação do mercúrio"),
         cl(BIO, ECO, T("Problemas ambientais"), "Contaminação da água por mercúrio")],
        prof("92",
             "aplicar o conceito de biomagnificação a uma cadeia alimentar aquática contaminada por mercúrio.",
             "o texto já diz que o mercúrio é incorporado em todos os níveis tróficos e que a contaminação humana vem da ingestão de organismos aquáticos.",
             "as alternativas descrevem a mesma relação em sentidos diferentes (C e D invertem a ordem); A desvia para os decompositores.",
             "A H10 pede analisar perturbações ambientais, identificando fontes, transporte e(ou) destino dos poluentes ou prevendo efeitos em sistemas naturais, produtivos ou sociais; aqui o passo decisivo é prever o destino do mercúrio ao longo da cadeia alimentar."),
        "Desenhe uma pirâmide de biomassa e marque, em cada nível, pontos que representam o mercúrio; mostre que o número de pontos por quilo cresce do fundo para o topo.",
        "A Convenção de Minamata sobre Mercúrio, que leva o nome da cidade japonesa onde a contaminação de peixes causou mortes nos anos 1950, foi assinada em 2013; o garimpo de ouro na Amazônia é hoje uma das principais fontes de mercúrio nos rios brasileiros.",
        recsp("92"),
        fontes("92")),
    "93": mc(
        "Morcegos e golfinhos detectam a posição de objetos e de outros animais emitindo e recebendo **ondas ultrassônicas**, o que os ajuda a se deslocar e a encontrar alimento.\n\nA pergunta: que fenômeno ondulatório permite essa capacidade?",
        "O animal emite o ultrassom, a onda bate no objeto e **volta** até ele. Pelo tempo de ida e volta e pela direção de onde o eco chega, o animal localiza o objeto. Essa volta da onda ao bater num obstáculo é a **reflexão** (a ecolocalização é um eco). Resposta **A**.",
        {"B": "Difração é a onda contornar obstáculos ou passar por aberturas; ela não traz a onda de volta ao emissor.",
         "C": "Refração é a mudança de velocidade e de direção ao passar de um meio para outro; não produz o eco.",
         "D": "Dispersão é a separação de uma onda em frequências diferentes (como a luz branca num prisma); não tem papel na localização.",
         "E": "Polarização só acontece em ondas transversais; o som é uma onda longitudinal e não se polariza."},
        "Pense no eco: o que acontece com o som quando ele bate numa parede?",
        recs("93"),
        [cl(FIS, OND, T("Reflexão e refração"), "Ecolocalização por reflexão do ultrassom")],
        prof("93",
             "identificar a reflexão como o fenômeno que permite a ecolocalização.",
             "a palavra \"recepção\" no enunciado já sugere que a onda volta ao animal; as alternativas são só nomes de fenômenos.",
             "difração e refração são nomes parecidos e podem confundir quem não lembra a definição de cada uma.",
             "A H1 pede reconhecer características ou propriedades de fenômenos ondulatórios ou oscilatórios, relacionando-os a seus usos em diferentes contextos; aqui o passo decisivo é ligar a ecolocalização à reflexão das ondas."),
        "Mostre que o sonar dos navios e o ultrassom dos exames médicos usam o mesmo princípio e peça que os alunos calculem a distância de um objeto a partir do tempo do eco (d = v·t/2).",
        "O mesmo princípio do eco é usado no sonar de navios e submarinos e nos exames de ultrassonografia.",
        recsp("93"),
        fontes("93")),
    "94": mc(
        "As células fotovoltaicas dos painéis solares (placas de silício) convertem parte da energia da luz do Sol em energia elétrica. Essa conversão se deve ao **efeito fotoelétrico**, que também ocorre em metais.\n\nA pergunta: na superfície dos metais, qual é a sequência de eventos que caracteriza esse efeito?",
        "A luz é formada por **fótons**. No efeito fotoelétrico, um fóton atinge o metal e é **absorvido** por um elétron. Se a energia do fóton for suficiente, o elétron escapa da superfície: o metal **emite elétrons** (os fotoelétrons). A sequência é: absorção de fótons e emissão de elétrons. Resposta **A**.",
        {"B": "Inverte o processo: absorver elétrons e emitir fótons é o que acontece num LED, não no efeito fotoelétrico.",
         "C": "Também inverte a ordem e os papéis: no efeito fotoelétrico, a luz entra (é absorvida) e os elétrons saem.",
         "D": "Não é o elétron que chega ao metal; o que chega é a luz (fótons).",
         "E": "Absorver e emitir fótons descreve reflexão ou fluorescência, sem a saída de elétrons que gera a corrente."},
        "O que chega ao painel vindo do Sol? E o que precisa se movimentar para haver corrente elétrica?",
        recs("94"),
        [cl(FIS, ENER, T("Conceito de energia potencial"), "Efeito fotoelétrico: energia da luz em energia cinética dos elétrons"),
         cl(FIS, OND, T("Feixes e frentes de ondas"), "Luz como fótons no efeito fotoelétrico")],
        prof("94",
             "descrever o efeito fotoelétrico como absorção de fótons seguida de emissão de elétrons.",
             "o texto relaciona o efeito à produção de energia elétrica, o que lembra que elétrons precisam sair e circular.",
             "as alternativas trocam a ordem e os papéis de fótons e elétrons; quem decorou só as palavras do conceito pode confundir as posições.",
             "A H8 pede identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais, energéticos ou matérias-primas, considerando processos biológicos, químicos ou físicos neles envolvidos; aqui o passo decisivo é identificar as etapas físicas da conversão de luz em eletricidade."),
        "Conte que Einstein recebeu o Prêmio Nobel de 1921 pela explicação do efeito fotoelétrico e compare o painel solar com o LED, que faz o processo inverso.",
        "A energia solar fotovoltaica cresceu muito no Brasil desde a regulamentação da micro e minigeração distribuída pela Aneel, em 2012, com painéis em telhados de casas e comércios.",
        recsp("94"),
        fontes("94")),
    "95": mc(
        "Acredita-se que os olhos evoluíram de órgãos que só detectavam luz para órgãos que formam imagens. O olho humano funciona como uma câmera, com a retina detectando a luz. Moluscos cefalópodes, como as lulas, têm olhos semelhantes aos humanos, apesar da grande **distância filogenética** entre os dois grupos.\n\nA pergunta: essa comparação representa que tipo de evolução?",
        "Humanos e lulas pertencem a linhagens muito distantes, e o ancestral comum dos dois não tinha esse tipo de olho. Os olhos parecidos surgiram **de forma independente** nas duas linhagens, porque a seleção natural favoreceu soluções semelhantes para a mesma função (formar imagens). Órgãos assim são **análogos**, e o processo é a **evolução convergente**. Resposta **E**.",
        {"A": "A evolução não é chamada de \"aleatória\": as mutações surgem ao acaso, mas a seleção natural não é aleatória, e é ela que explica a semelhança.",
         "B": "Homologia é semelhança por **origem comum** (como o braço humano e a asa do morcego); o texto destaca justamente a distância filogenética.",
         "C": "Evolução divergente é quando espécies de um mesmo ancestral ficam **diferentes**; aqui, grupos distantes ficaram parecidos.",
         "D": "\"Evolução progressiva\" não é um tipo de evolução: a evolução não segue um caminho de progresso rumo a formas melhores."},
        "Os olhos de lulas e de humanos vieram de um ancestral comum com esse olho? Se não, como ficaram parecidos?",
        recs("95"),
        [cl(BIO, IDENT, T("Evolução e padrões anatômicos"), "Evolução convergente e órgãos análogos"),
         cl(BIO, EVO, T("Teoria sintética"), "Seleção natural de soluções semelhantes")],
        prof("95",
             "reconhecer a evolução convergente na semelhança entre os olhos de grupos distantes.",
             "o texto diz \"apesar da distância filogenética\", que é a chave para descartar a homologia.",
             "B (homóloga) atrai quem associa qualquer semelhança anatômica à homologia; C (divergente) usa um termo de evolução real, mas com o sentido invertido.",
             "A H16 pede compreender o papel da evolução na produção de padrões, processos biológicos ou na organização taxonômica dos seres vivos; aqui o passo decisivo é explicar a semelhança entre os olhos como um padrão produzido pela seleção natural em linhagens separadas."),
        "Monte um quadro com pares de estruturas (asa de ave e asa de inseto; braço humano e nadadeira de baleia; olho humano e olho de lula) e peça que a turma classifique cada par como homólogo ou análogo.",
        "Estudos do gene Pax6, que participa da formação dos olhos em animais tão diferentes quanto humanos, lulas e moscas, mostram que olhos de estrutura independente podem usar genes muito antigos em comum.",
        recsp("95"),
        fontes("95")),
    "96": mc(
        "O cultivo de células animais é usado, por exemplo, para testar fármacos. Ele deu certo na década de 1950, quando Harry Eagle definiu os nutrientes necessários para o crescimento das células. Uma tabela lista os componentes básicos do meio de cultura: H₂O, fonte de carbono, elementos inorgânicos, aminoácidos, vitaminas, antibióticos, indicadores de pH e soro.\n\nA pergunta: qual componente garante o suprimento de energia para essas células?",
        "As células obtêm energia (ATP) **quebrando moléculas orgânicas** na respiração celular. No meio de cultura, essa matéria-prima é a **fonte de carbono**, em geral a glicose (às vezes também a glutamina). Resposta **C**.",
        {"A": "A água é o solvente do meio e participa de reações, mas não fornece energia.",
         "B": "Vitaminas funcionam como coenzimas: ajudam as enzimas do metabolismo a trabalhar, mas não são quebradas para gerar energia.",
         "D": "Indicadores de pH só mostram, pela cor, se o meio está ácido ou básico; servem para acompanhar o cultivo.",
         "E": "Elementos inorgânicos (íons como sódio, potássio e cálcio) mantêm o equilíbrio osmótico e participam de reações, mas não fornecem energia."},
        "De qual molécula as células tiram energia na respiração celular?",
        recs("96"),
        [cl(BIO, MOL, T("Metabolismo energético"), "Glicose como fonte de energia"),
         cl(BIO, MOL, T("Aplicações de biotecnologia"), "Meio de cultura de células animais")],
        prof("96",
             "identificar a fonte de carbono como o componente que fornece energia às células em cultura.",
             "basta lembrar que a energia vem da quebra de moléculas orgânicas, como a glicose.",
             "o nome \"fonte de carbono\" não diz explicitamente \"glicose\" ou \"açúcar\"; B (vitaminas) atrai quem associa vitamina a \"energia\" pelo uso no dia a dia.",
             "A H11 pede reconhecer benefícios, limitações e aspectos éticos da biotecnologia, considerando estruturas e processos biológicos envolvidos em produtos biotecnológicos; aqui o passo decisivo é reconhecer o processo biológico (respiração celular) que o meio de cultura precisa sustentar."),
        "Peça que os alunos expliquem a função de cada componente da tabela no meio de cultura e discutam por que se usam antibióticos nele.",
        "O cultivo de células animais é a base da produção de várias vacinas e de pesquisas com a chamada carne cultivada, feita a partir de células em biorreatores.",
        recsp("96"),
        fontes("96")),
    "97": mc(
        "As pilhas zinco-carbono (alcalinas e de Leclanché) têm um invólucro externo de **aço** (liga de ferro e carbono), um ânodo de zinco, um cátodo de grafita e uma pasta eletrolítica (MnO₂ com NH₄Cl ou KOH). Na reciclagem, as pilhas usadas são primeiro moídas; depois, o aço do invólucro é separado dos outros componentes.\n\nA pergunta: que processo aplicado à pilha moída permite essa separação?",
        "O aço é uma liga de **ferro**, que é atraído por ímãs. Os outros componentes (zinco, grafita, MnO₂, sais) não são atraídos de forma importante. Um **eletroímã** passado sobre o material moído puxa só os pedaços de aço: é a **separação magnética**. Resposta **B**.",
        {"A": "Catar à mão os pedaços de aço num material triturado seria lento e pouco eficiente; não é um processo de reciclagem em escala.",
         "C": "Calcinar (aquecer em forno) queima a grafita e decompõe parte dos componentes, mas não separa o aço.",
         "D": "O aço e o zinco têm densidades próximas (cerca de 7,9 e 7,1 g/cm³), por isso a separação por densidade não seria eficaz para isolar o aço.",
         "E": "Dissolver o eletrólito em água tira só os sais solúveis; aço, zinco e grafita continuariam misturados."},
        "Qual propriedade o aço tem e os outros componentes da pilha não têm?",
        recs("97"),
        [cl(QUI, MAT, T("Misturas: tipos"), "Separação magnética na reciclagem de pilhas"),
         cl(QUI, QTEC, T("Contaminação e proteção"), "Reciclagem de pilhas usadas")],
        prof("97",
             "escolher o método de separação adequado com base na propriedade magnética do aço.",
             "o texto destaca que o invólucro é de aço, uma liga de ferro.",
             "o texto descreve muitos componentes químicos, o que pode fazer o aluno pensar em processos químicos (calcinação, dissolução) em vez de uma propriedade física.",
             "A H8 pede identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais, energéticos ou matérias-primas, considerando processos biológicos, químicos ou físicos neles envolvidos; aqui o passo decisivo é identificar a etapa física de separação do aço na reciclagem."),
        "Leve um ímã e uma mistura de limalha de ferro, areia e pó de grafite e faça a separação na frente da turma; depois, compare com outros métodos (peneiração, decantação, dissolução).",
        "A Política Nacional de Resíduos Sólidos (Lei 12.305/2010) inclui pilhas e baterias na logística reversa: fabricantes e comerciantes devem receber as usadas de volta.",
        recsp("97"),
        fontes("97")),
    "98": mc(
        "Os ventos solares são feixes de **partículas carregadas** lançadas pelo Sol em alta velocidade. Só uma pequena fração chega à atmosfera nos polos, provocando as auroras. Se essas partículas chegassem à superfície, poderiam interferir nas telecomunicações, no tráfego aéreo e nas linhas de transmissão de energia.\n\nA pergunta: o que minimiza esses efeitos na Terra?",
        "Uma partícula com carga que se move dentro de um campo magnético sofre uma **força magnética** que desvia sua trajetória. O **campo magnético da Terra** (campo geomagnético) desvia a maior parte das partículas do vento solar para longe do planeta. Perto dos polos, as linhas de campo se dirigem à superfície e guiam algumas partículas até a atmosfera: é aí que surgem as auroras. Resposta **B**.",
        {"A": "A ionosfera é a camada da atmosfera com gases ionizados; ela é afetada pelo vento solar (por isso as interferências no rádio), mas não é ela que desvia as partículas.",
         "C": "A camada de ozônio absorve a radiação ultravioleta do Sol, que é luz, não partícula com carga.",
         "D": "O campo gravitacional atrai as partículas para a Terra, em vez de afastá-las, e não depende da carga elétrica.",
         "E": "A atmosfera barra parte das partículas que conseguem entrar, mas o que desvia a maior parte delas, antes de chegar, é o campo magnético; o texto indica isso ao dizer que elas só entram pelos polos."},
        "Por que as auroras só aparecem perto dos polos? O que guia as partículas com carga até lá?",
        recs("98"),
        [cl(FIS, ELE, T("Campo magnético terrestre"), "Desvio do vento solar e auroras")],
        prof("98",
             "relacionar o desvio das partículas carregadas do vento solar à ação do campo magnético da Terra.",
             "o texto diz que as partículas têm carga e que só chegam pelos polos, o que aponta para o campo magnético.",
             "ionosfera, ozônio e atmosfera são camadas que o aluno associa à proteção contra o Sol; é preciso separar a proteção contra radiação da proteção contra partículas com carga.",
             "A H21 pede utilizar leis físicas e (ou) químicas para interpretar processos naturais ou tecnológicos inseridos no contexto da termodinâmica e(ou) do eletromagnetismo; aqui o passo decisivo é usar a força magnética sobre cargas em movimento para explicar o desvio das partículas."),
        "Use uma bússola e um ímã para mostrar as linhas de campo e compare o desenho com o campo da Terra, destacando que as linhas entram e saem perto dos polos.",
        "Tempestades geomagnéticas fortes podem danificar satélites e redes elétricas; em 1989, uma delas causou um apagão em Quebec, no Canadá.",
        recsp("98"),
        fontes("98")),
    "99": mc(
        "A **resolução** de um instrumento de medição é a menor variação de grandeza que ele consegue medir. Uma empresa tem dois paquímetros: o **A**, com resolução de **0,02 mm**, e o **B**, com resolução de **0,05 mm**. Um funcionário mediu um eixo de diâmetro nominal 11,0 mm com o paquímetro A e outro, de 12,5 mm, com o paquímetro B.\n\nA pergunta: quais são as leituras possíveis com A e com B, em milímetro?",
        "Cada instrumento só mostra valores que sejam **múltiplos da sua resolução**:\n- o paquímetro A avança de 0,02 em 0,02 mm, então a casa dos centésimos precisa ser **par** (…,00; …,02; …,04 …);\n- o paquímetro B avança de 0,05 em 0,05 mm, então a casa dos centésimos precisa ser **0 ou 5**.\n\nSó a alternativa C cumpre as duas condições: **11,04** (múltiplo de 0,02) e **12,55** (múltiplo de 0,05). Resposta **C**.",
        {"A": "12,50 serve para o paquímetro B, mas 11,01 não é múltiplo de 0,02 (centésimo ímpar).",
         "B": "11,02 serve para o paquímetro A, mas 12,51 não é múltiplo de 0,05.",
         "D": "12,50 serve para B, mas 11,05 não é múltiplo de 0,02.",
         "E": "11,06 serve para A, mas 12,54 não é múltiplo de 0,05."},
        "Conte de 0,02 em 0,02 e de 0,05 em 0,05. Que finais de número cada paquímetro consegue mostrar?",
        recs("99"),
        [cl(FIS, BASE, T("Observações e mensurações"), "Resolução de instrumentos de medição (paquímetro)")],
        prof("99",
             "aplicar o conceito de resolução para decidir quais leituras um instrumento pode fornecer.",
             "a definição de resolução vem no próprio enunciado, e o teste pode ser feito pela última casa decimal.",
             "o aluno pode pensar que a leitura precisa ficar perto do valor nominal e não perceber que a pergunta é sobre a forma do número; cada distrator acerta um dos dois valores.",
             "A H7 pede selecionar testes de controle, parâmetros ou critérios para a comparação de materiais e produtos, tendo em vista a defesa do consumidor, a saúde do trabalhador ou a qualidade de vida; aqui o passo decisivo é usar a resolução como critério para validar as medidas do controle de qualidade."),
        "Leve uma régua milimetrada e um paquímetro (ou imagens deles) e peça que os alunos digam quais leituras cada um pode dar para o mesmo objeto.",
        "No Brasil, o Inmetro é o órgão responsável pela metrologia legal: fiscaliza instrumentos de medição usados no comércio, como balanças e bombas de combustível.",
        recsp("99"),
        fontes("99")),
    "100": mc(
        "Os frutos da **pupunha** pesam cerca de 1 g em populações silvestres no Acre, mas chegam a 70 g em plantas domesticadas por povos indígenas. No começo, a domesticação não era intencional: as pessoas só identificavam as plantas mais saborosas ou úteis, e as sementes descartadas perto das aldeias germinavam.\n\nA pergunta: por que mudou o fenótipo (tamanho dos frutos) nas populações domesticadas?",
        "As plantas com frutos maiores e mais saborosos eram as mais consumidas, e as sementes delas eram as que germinavam perto das aldeias. Ao longo de muitas gerações, essas plantas deixaram mais descendentes. Isso é **seleção artificial**: ela não cria genes novos, mas **aumenta a frequência dos alelos** ligados às características escolhidas (frutos grandes). Resposta **D**.",
        {"A": "A domesticação não introduziu genes novos; escolheu entre as variantes que já existiam na população.",
         "B": "A seleção não muda a taxa de mutação; ela age sobre a variação que já existe.",
         "C": "A seleção dirigida tende a **aumentar** a uniformidade genética, porque favorece sempre os mesmos alelos.",
         "E": "O texto fala do tamanho e do sabor dos frutos, não de resistência a doenças."},
        "As plantas com frutos maiores tinham mais ou menos chance de deixar descendentes perto das aldeias?",
        recs("100"),
        [cl(BIO, EVO, T("Seleção artificial"), "Domesticação da pupunha"),
         cl(BIO, HERED, T("Fundamentos genéticos da evolução"), "Mudança da frequência de alelos")],
        prof("100",
             "explicar a domesticação como seleção artificial que aumenta a frequência de alelos de interesse.",
             "o texto descreve a escolha de plantas mais saborosas e a propagação das sementes delas.",
             "A (novos genes) atrai quem pensa que a mudança de fenótipo exige genes novos; C usa o vocabulário certo da genética, mas com o sentido invertido.",
             "A H16 pede compreender o papel da evolução na produção de padrões, processos biológicos ou na organização taxonômica dos seres vivos; aqui o passo decisivo é explicar a mudança de fenótipo como resultado da seleção, que muda a frequência dos alelos."),
        "Compare a domesticação da pupunha com a do milho a partir do teosinto e peça que a turma explique, em termos de alelos, como uma planta silvestre vira uma planta cultivada.",
        "Hoje a pupunha é cultivada também para a produção de palmito, como alternativa à extração do palmito-juçara, ameaçado na Mata Atlântica.",
        recsp("100"),
        fontes("100")),
}

salvar(PROVA, F)

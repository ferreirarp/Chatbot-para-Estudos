#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 1º dia (caderno 3 branco): fichas das questões 81 a 90 (Ciências da Natureza).

Texto e figuras conferidos nas páginas 29-31 do PDF do INEP (Q83: tirinha da Mafalda, de Quino, em quatro quadros).
"""
from base import cl, mc, salvar
from r2013rea_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

# Links vistos nos resultados do WebSearch (22/12/2026; Firecrawl sem créditos). Descomplica: "caderno cinza", com
# texto e numeração iguais aos do caderno 3 branco. Letra vista nos resultados de Q81 a Q90, todas iguais ao gabarito.
registrar("81", "em-uma-experiencia-didatica-cinco-esferas-de-metal-foram-presas-em-um-barbante/")
registrar("82", "poluicao-termica-provocada-principalmente-pela-ma-utilizacao-da-agua-na-refrigeracao-das-turbinas/")
registrar("83", "posicao-ocupada-pela-vaca-na-interacao-apresentada-na-tirinha-caracteriza-como/")
registrar("84", "e-comum-nos-referirmos-dias-quentes-como-dias-de-calor-muitas-vezes-ouvimos-expressoes-como-ho/")
registrar("85", "antes-das-lombadas-eletronicas-eram-pintadas-faixas-nas-ruas-para-controle-da-velocidade-dos-automo/")
registrar("86", "mitocondrias-sao-organelas-citoplasmaticas-em-que-ocorrem-etapas-processo-de-respiracao-celular/")
registrar("87", "moleculas-de-agua-sao-dipolos-eletricos-que-podem-se-alinhar-com-o-campo-eletrico-da-mesma-forma/")
registrar("88", "em-1861-foi-anunciada-existencia-de-um-fossil-denominado-arqueopterix-que-revolucionou-o-debate/")
registrar("89", "quando-luz-branca-incide-em-uma-superficie-metalica-sao-removidos-eletrons-desse-material-esse-e/")
registrar("90", "algumas-estimativas-apontam-que-nos-ultimos-cem-anos-concentracao-de-gas-carbonico-na-atmosfera/")

MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
ONDAS = "Oscilações, ondas, óptica e radiação"
CALOR = "O calor e os fenômenos térmicos"
ENERG = "Energia, trabalho e potência"
BASE = "Conhecimentos básicos e fundamentais"
ECO = "Ecologia e ciências ambientais"
MOL = "Moléculas, células e tecidos"
IDENT = "Identidade dos seres vivos"
EVO = "Origem e evolução da vida"
REL = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"

F = {
    "81": mc(
        "Numa experiência didática, cinco esferas de metal foram presas num barbante, com distâncias entre esferas consecutivas aumentando em **progressão aritmética**. O barbante foi suspenso com a primeira esfera tocando o chão; de baixo para cima, as distâncias ficavam cada vez maiores. Quando o barbante foi solto, o som das batidas das esferas no solo saiu em **intervalos de tempo exatamente iguais**.\n\nPor que os intervalos de tempo são iguais?",
        "Solto o barbante, cada esfera cai em **queda livre**: a única força relevante é o **peso**, que é constante. Força resultante constante significa **aceleração constante** (g), e a velocidade cresce com o tempo.\n\nNesse movimento, a distância percorrida cresce com o **quadrado do tempo**. Em tempos 1, 2, 3, 4 (em alguma unidade), as alturas de queda ficam proporcionais a 1, 4, 9, 16; as distâncias entre esferas vizinhas ficam 1, 3, 5, 7: uma progressão aritmética, como no enunciado. Por isso as batidas saem em ritmo regular. Resposta **B**.",
        {"A": "As esferas caem cada vez mais rápido; a velocidade não é constante.",
         "C": "Em queda livre a aceleração é constante (a da gravidade), não aumenta.",
         "D": "Solto o barbante, ele não puxa as esferas para cima; não há tensão que aumente.",
         "E": "Sem atrito relevante, a energia mecânica de cada esfera se conserva; não aumenta."},
        "Depois de soltas, que força age em cada esfera? Ela muda durante a queda? O que isso diz sobre a aceleração?",
        recs("81"),
        [cl(FIS, MOV, "Casos especiais de movimentos e suas regularidades observáveis", "Queda livre com aceleração constante"),
         cl(FIS, MOV, "Leis de Newton", "Força resultante constante e aceleração constante")],
        prof("81",
             "relacionar os intervalos iguais da experiência à aceleração constante da queda livre, causada por uma força resultante constante.",
             "várias alternativas contrariam a ideia, conhecida, de que um corpo em queda ganha velocidade.",
             "o aluno precisa ligar as distâncias em progressão aritmética à distância que cresce com o quadrado do tempo."),
        "Monte o barbante com porcas de metal (uma com distâncias iguais e outra com distâncias 1, 3, 5, 7) e compare o ritmo das batidas.",
        "A queda dos corpos com aceleração constante é a base do cálculo do tempo de queda usado em engenharia e em perícias de acidentes.",
        recsp("81"),
        fontes("81")),
    "82": mc(
        "Texto (Brasil Escola, 2010): a **poluição térmica**, causada pela má utilização da água na refrigeração de turbinas e caldeiras de usinas, afeta os rios e lagos. A água aquecida deveria ser resfriada antes de voltar ao ambiente; despejada sem controle, causa sérios danos à vida aquática, reduzindo o tempo de vida de algumas espécies e afetando sua reprodução.\n\nQue efeito nocivo da poluição térmica pode ser identificado?",
        "A **solubilidade de um gás** na água **diminui** quando a temperatura sobe. Água mais quente guarda **menos oxigênio dissolvido** (menor pressão parcial de O₂ na água). Com menos oxigênio, os peixes e outros seres aquáticos respiram com prejuízo. Resposta **B**.",
        {"A": "A eutrofização vem do excesso de nutrientes (como esgoto e fertilizantes), não do aquecimento da água.",
         "C": "O texto não fala de sedimentos; a poluição térmica é água quente, não água turva.",
         "D": "O aquecimento tende a acelerar as reações, não a diminuir a velocidade de degradação.",
         "E": "Água mais quente dissolve menos gás, inclusive gás carbônico; não há aumento de CO₂ dissolvido."},
        "Quando a água esquenta, ela consegue guardar mais ou menos gás dissolvido? Que gás faz falta aos peixes?",
        recs("82"),
        [cl(BIO, ECO, "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Poluição térmica"),
         cl(QUI, "Água", "Solubilidade", "Solubilidade do oxigênio e temperatura")],
        prof("82",
             "relacionar o aquecimento da água à menor solubilidade do oxigênio e ao prejuízo à respiração.",
             "o texto menciona danos à vida aquática, o que aponta para a respiração dos organismos.",
             "o aluno precisa saber que a solubilidade dos gases diminui com o aumento da temperatura."),
        "Mostre à turma um refrigerante gelado e outro quente abertos ao mesmo tempo e peça que comparem a saída de gás.",
        "Usinas termelétricas e nucleares usam torres de resfriamento para reduzir a temperatura da água antes de devolvê-la.",
        recsp("82"),
        fontes("82")),
    "83": mc(
        "Tirinha da Mafalda (Quino), em quatro quadros:\n\n1. Mafalda: \"Tenho que fazer uma redação sobre a vaca! O que será que eu escrevo, Miguelito?\"\n2. Miguelito: \"A vaca vive no campo. Ela come pasto. Pasto e mais pasto. Muito pasto!\"\n3. Miguelito: \"Depois a vaca vem para a cidade e a gente come ela. Pronto!\"\n4. Mafalda: \"Quer dizer que pra você a vaca é um intermediário entre o pasto e nós?\"\n\nQue posição a vaca ocupa na interação apresentada na tirinha?",
        "Na cadeia da tirinha: **pasto → vaca → ser humano**. O pasto é o **produtor** (faz fotossíntese). A vaca come o produtor: é **consumidora primária**. O ser humano, ao comer a vaca, é consumidor secundário. Resposta **B**.",
        {"A": "Produtor é o pasto, que produz o próprio alimento pela fotossíntese; a vaca não faz fotossíntese.",
         "C": "Consumidor secundário come um consumidor primário; nessa cadeia, é o ser humano.",
         "D": "Consumidor terciário come um consumidor secundário; não há esse nível na tirinha.",
         "E": "Decompositores, como fungos e bactérias, decompõem matéria morta; a vaca come planta viva."},
        "Monte a cadeia alimentar da tirinha com setas: quem come quem? Em que posição fica a vaca?",
        recs("83"),
        [cl(BIO, ECO, "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Níveis tróficos numa cadeia alimentar"),
         cl(BIO, ECO, "Fluxo de energia no ecossistema", "Produtor, consumidor primário e consumidor secundário")],
        prof("83",
             "identificar o nível trófico da vaca numa cadeia alimentar descrita numa tirinha.",
             "a fala de Mafalda (\"intermediário entre o pasto e nós\") já monta a cadeia.",
             "o aluno pode confundir a posição da vaca com a do ser humano (consumidor secundário)."),
        "Peça que os alunos montem cadeias alimentares com alimentos do próprio almoço e classifiquem cada nível.",
        "A pecuária ocupa grandes áreas de pastagem no Brasil e é tema frequente em discussões sobre uso da terra.",
        recsp("83"),
        fontes("83")),
    "84": mc(
        "É comum chamar dias quentes de dias \"de calor\", com expressões como \"hoje está calor\" ou \"hoje o calor está muito forte\" quando a temperatura ambiente está alta.\n\nNo contexto científico, é correto o significado de \"calor\" usado nessas expressões?",
        "Na física, **temperatura** mede o grau de agitação das partículas de um corpo, e **calor** é a **energia térmica que passa** de um corpo mais quente para um mais frio. Calor é **energia em trânsito**: um corpo não \"tem\" calor. Dizer \"está calor\" para falar de temperatura alta mistura os dois conceitos. Resposta **C**.",
        {"A": "Um corpo não possui calor; calor só existe enquanto a energia passa de um corpo para outro.",
         "B": "Calor e temperatura são conceitos diferentes; calor é energia transferida, não temperatura alta.",
         "D": "A energia contida num corpo é a energia interna (térmica); calor é a parte que é transferida.",
         "E": "Calor não é proporcional à temperatura de um corpo; ele depende da diferença de temperatura entre os corpos."},
        "Na física, um corpo \"tem\" calor? O que acontece quando dois corpos com temperaturas diferentes se tocam?",
        recs("84"),
        [cl(FIS, CALOR, "Conceitos de calor e de temperatura", "Calor como energia em trânsito"),
         cl(FIS, CALOR, "Transferência de calor e equilíbrio térmico", "Diferença de temperatura e fluxo de energia")],
        prof("84",
             "distinguir calor (energia em trânsito) de temperatura, separando o uso científico do uso cotidiano.",
             "a ideia de energia que passa de um corpo quente para um frio é trabalhada desde o ensino fundamental.",
             "o uso cotidiano da palavra \"calor\" é forte, e as alternativas D e E usam termos científicos com sentido errado."),
        "Faça uma lista de frases do dia a dia com \"calor\" e \"quente\" e peça que os alunos reescrevam cada uma em linguagem científica.",
        "Rótulos de roupas e de garrafas térmicas falam em \"isolamento térmico\": o objetivo é dificultar a passagem de calor.",
        recsp("84"),
        fontes("84")),
    "85": mc(
        "Antes das lombadas eletrônicas, a velocidade dos carros era estimada com binóculos e cronômetros: media-se o tempo que um veículo levava para percorrer a distância conhecida entre duas faixas pintadas na rua. A lombada eletrônica é mais precisa: os sensores ficam a **2 metros** um do outro, e o tempo é medido por um circuito eletrônico.\n\nQual é o tempo mínimo, em segundos, que o motorista deve gastar para passar pela lombada, cujo limite é **40 km/h**, sem ser multado?",
        "Primeiro, converta a velocidade para metros por segundo: 40 km/h ÷ 3,6 ≈ **11,1 m/s**.\n\nO tempo para percorrer 2 m nessa velocidade é: t = d ÷ v = 2 ÷ 11,1 ≈ **0,18 s**. Se passar em menos tempo, a velocidade terá sido maior que 40 km/h. Resposta **C**.",
        {"A": "0,05 s corresponde a dividir 2 por 40 sem converter km/h em m/s.",
         "B": "11,1 é a velocidade em m/s, não o tempo.",
         "D": "22,2 é o dobro da velocidade em m/s; não é o tempo.",
         "E": "0,50 s corresponderia a uma velocidade de 4 m/s, cerca de 14 km/h."},
        "Qual é a velocidade de 40 km/h em metros por segundo? Quanto tempo leva para percorrer 2 m nessa velocidade?",
        recs("85"),
        [cl(FIS, MOV, "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Velocidade média e tempo"),
         cl(FIS, BASE, "Sistema Internacional de Unidades", "Conversão de km/h para m/s")],
        prof("85",
             "calcular o tempo mínimo de passagem pela lombada a partir da velocidade máxima e da distância entre os sensores.",
             "a relação velocidade = distância ÷ tempo é conhecida.",
             "o aluno precisa converter km/h para m/s; quem esquece a conversão chega a 0,05 s (alternativa A)."),
        "Meça com a turma uma distância de 10 m no pátio, cronometre alunos andando e correndo e calcule a velocidade em m/s e km/h.",
        "Radares e lombadas eletrônicas usam sensores no asfalto e medem o tempo de passagem entre eles para calcular a velocidade.",
        recsp("85"),
        fontes("85")),
    "86": mc(
        "As **mitocôndrias** são organelas em que ocorrem etapas da **respiração celular**: moléculas orgânicas, junto com o O₂, produzem CO₂ e H₂O, liberando energia que fica armazenada na célula na forma de **ATP**.\n\nNo ser humano, o espermatozoide tem, em sua **peça intermediária**, um conjunto de mitocôndrias. Qual é a função delas?",
        "As mitocôndrias produzem **ATP**, a \"moeda de energia\" da célula. No espermatozoide, ficam na peça intermediária, logo antes da **cauda (flagelo)**. A energia que produzem faz a cauda se mover: elas **fornecem energia para a locomoção** do espermatozoide até o ovócito. Resposta **E**.",
        {"A": "A ruptura da membrana do ovócito depende de enzimas do acrossomo, na cabeça do espermatozoide.",
         "B": "A maturação acontece na espermatogênese, antes; as mitocôndrias da peça intermediária servem ao espermatozoide já formado.",
         "C": "As mitocôndrias não localizam a tuba uterina; elas fornecem energia.",
         "D": "Os hormônios sexuais masculinos são produzidos nos testículos, não pelo espermatozoide."},
        "O que as mitocôndrias produzem? O espermatozoide precisa dessa energia para fazer o quê?",
        recs("86"),
        [cl(BIO, MOL, "Metabolismo energético: fotossíntese e respiração", "Mitocôndrias e produção de ATP"),
         cl(BIO, IDENT, "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Locomoção do espermatozoide")],
        prof("86",
             "relacionar as mitocôndrias da peça intermediária à energia para o movimento do espermatozoide.",
             "o próprio texto diz que as mitocôndrias liberam energia armazenada como ATP.",
             "o aluno precisa saber a estrutura do espermatozoide (cabeça com acrossomo, peça intermediária e cauda)."),
        "Mostre um esquema do espermatozoide e peça que os alunos liguem cada parte à sua função.",
        "Exames de espermograma avaliam a quantidade e a mobilidade dos espermatozoides na investigação da fertilidade.",
        recsp("86"),
        fontes("86")),
    "87": mc(
        "Texto (P. Hewitt, Física conceitual, 2002): as moléculas de água são **dipolos elétricos** que se alinham com o campo elétrico, como uma bússola com o campo magnético. Quando o campo oscila, as moléculas acompanham. No forno de micro-ondas, a **frequência de oscilação do campo é igual à frequência natural de rotação** das moléculas de água. A comida cozinha quando o giro das moléculas de água transfere energia às moléculas vizinhas.\n\nQue propriedade das ondas permite, nesse caso, aumentar a energia de rotação das moléculas de água?",
        "Quando uma onda tem a **mesma frequência natural** de vibração de um sistema, o sistema **absorve energia** dela com muita eficiência e oscila cada vez mais. Esse fenômeno é a **ressonância**. No forno, a frequência das micro-ondas coincide com a rotação natural das moléculas de água. Resposta **C**.",
        {"A": "Reflexão é a onda voltar ao bater numa superfície; não explica o ganho de energia pelas moléculas.",
         "B": "Refração é a mudança de direção e de velocidade ao passar de um meio para outro.",
         "D": "Superposição é a soma de ondas que se encontram; o texto fala de frequências iguais.",
         "E": "Difração é a onda contornar obstáculos ou passar por fendas."},
        "O texto diz que duas frequências são iguais. Que fenômeno acontece quando uma onda tem a frequência natural de um sistema?",
        recs("87"),
        [cl(FIS, ONDAS, "Fenômenos ondulatórios", "Ressonância no forno de micro-ondas"),
         cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Polaridade da molécula de água")],
        prof("87",
             "reconhecer a ressonância quando a frequência da onda coincide com a frequência natural do sistema.",
             "o texto descreve a condição da ressonância (frequências iguais).",
             "o aluno precisa associar \"frequência igual à frequência natural\" ao nome do fenômeno."),
        "Mostre a ressonância empurrando um balanço (ou um pêndulo) sempre no mesmo ritmo do seu vaivém.",
        "Engenheiros evitam a ressonância em pontes e prédios, para que vento ou passos não aumentem as oscilações.",
        recsp("87"),
        fontes("87")),
    "88": mc(
        "Em 1861 foi anunciada a descoberta do fóssil de **Arqueopterix**, que revolucionou o debate sobre a evolução dos animais: era um **dinossauro com penas** no corpo. A partir dessa descoberta, a árvore filogenética dos animais mudou quanto ao ancestral direto das aves.\n\nNessa nova árvore filogenética, de que grupo as aves se originaram?",
        "Os **dinossauros** fazem parte dos **répteis**. Um dinossauro com penas mostra uma forma de transição entre répteis e aves. Por isso, as aves passaram a ser vistas como descendentes de um grupo de **répteis** (os dinossauros). Resposta **B**.",
        {"A": "Os peixes ósseos são ancestrais mais distantes de todos os vertebrados terrestres, não o ancestral direto das aves.",
         "C": "Mamíferos e aves são grupos que se originaram separadamente de ancestrais diferentes; as aves não vêm dos mamíferos.",
         "D": "Os peixes cartilaginosos formam um ramo separado, sem relação de ancestralidade direta com as aves.",
         "E": "Os anfíbios são ancestrais mais antigos; o fóssil liga as aves a um dinossauro, que é réptil."},
        "O Arqueopterix era um dinossauro com penas. A que grupo de vertebrados pertencem os dinossauros?",
        recs("88"),
        [cl(BIO, IDENT, "Sistemática e as grandes linhas da evolução dos seres vivos", "Origem das aves a partir de répteis"),
         cl(BIO, IDENT, "Evolução e padrões anatômicos e fisiológicos observados nos seres vivos", "Fósseis de transição")],
        prof("88",
             "identificar os répteis como ancestrais das aves a partir de um fóssil de transição.",
             "o texto diz que o fóssil era um dinossauro, e dinossauros são répteis.",
             "o aluno pode achar que penas e sangue quente aproximam as aves dos mamíferos."),
        "Mostre imagens do Arqueopterix e de uma ave atual e peça que os alunos listem características de réptil e de ave em cada um.",
        "Fósseis de transição são usados como evidência da evolução dos seres vivos.",
        recsp("88"),
        fontes("88")),
    "89": mc(
        "Quando a luz branca incide numa superfície metálica, **elétrons são removidos** do material. Esse efeito é usado no acendimento automático das luzes dos postes, na abertura automática de portas, no fotômetro de câmeras e em sistemas de alarme.\n\nEsse efeito pode ser usado para transformar que energia em qual?",
        "Esse é o **efeito fotoelétrico**. A luz (**energia radiante**) chega ao metal e arranca elétrons, que saem em **movimento**: ganham **energia cinética**. O movimento desses elétrons forma a corrente que aciona os sensores. Resposta **D**.",
        {"A": "Não há reação nuclear: a luz interage com os elétrons, não com o núcleo dos átomos.",
         "B": "É o contrário: a luz (radiante) é a energia que entra, não a que sai.",
         "C": "A energia que entra é luz, não calor, e não há reação química.",
         "E": "A energia que entra é a da luz, não uma energia potencial."},
        "Qual é a energia que chega ao metal? O que acontece com os elétrons arrancados?",
        recs("89"),
        [cl(FIS, ENERG, "Conceito de energia potencial e de energia cinética", "Efeito fotoelétrico: energia radiante em cinética"),
         cl(QUI, "Transformações Químicas", "Átomos e sua estrutura", "Elétrons arrancados de um metal pela luz")],
        prof("89",
             "identificar a transformação de energia radiante em cinética no efeito fotoelétrico.",
             "o texto diz que a luz remove elétrons, o que leva à ideia de luz gerando movimento.",
             "o aluno precisa nomear a energia da luz como radiante e a dos elétrons em movimento como cinética."),
        "Mostre um sensor de presença ou uma calculadora solar e peça que os alunos descrevam a cadeia de energia, da luz ao funcionamento.",
        "Sensores de luz dos postes, portas automáticas e células fotoelétricas usam a interação da luz com os elétrons.",
        recsp("89"),
        fontes("89")),
    "90": mc(
        "Algumas estimativas apontam que, nos últimos cem anos, a concentração de **gás carbônico** na atmosfera aumentou cerca de **40%**, principalmente pelo uso de combustíveis fósseis. Estudos mostram que esse uso em larga escala aumenta o **efeito estufa**.\n\nQue outros fatores de origem humana aumentam o efeito estufa?",
        "**Queimadas** liberam gás carbônico ao queimar a vegetação. O **desmatamento** remove plantas que retirariam CO₂ do ar pela fotossíntese e, muitas vezes, vem junto com a queima. Os dois aumentam o CO₂ na atmosfera e intensificam o efeito estufa. Resposta **E**.",
        {"A": "Chuva ácida e destruição da camada de ozônio são problemas ambientais diferentes do aumento do efeito estufa.",
         "B": "Alagamento e inversão térmica são fenômenos locais; não aumentam o efeito estufa.",
         "C": "Erosão e extinção de espécies são consequências de impactos ambientais, não causas do efeito estufa.",
         "D": "A poluição das águas e do solo não aumenta, por si, os gases de efeito estufa na atmosfera."},
        "Que atividades humanas jogam gás carbônico no ar ou diminuem a retirada desse gás da atmosfera?",
        recs("90"),
        [cl(BIO, ECO, "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Queimadas, desmatamento e efeito estufa"),
         cl(QUI, REL, "Poluição atmosférica", "Emissão de gás carbônico")],
        prof("90",
             "identificar queimadas e desmatamento como fatores humanos que aumentam o efeito estufa.",
             "as queimadas liberam gás carbônico, o mesmo gás citado no texto.",
             "o aluno pode confundir o efeito estufa com outros problemas atmosféricos, como a destruição da camada de ozônio."),
        "Peça que os alunos montem um quadro com problemas ambientais (efeito estufa, camada de ozônio, chuva ácida), suas causas e seus gases.",
        "O controle das queimadas e do desmatamento faz parte das discussões sobre a redução das emissões de gás carbônico.",
        recsp("90"),
        fontes("90")),
}

salvar(PROVA, F)

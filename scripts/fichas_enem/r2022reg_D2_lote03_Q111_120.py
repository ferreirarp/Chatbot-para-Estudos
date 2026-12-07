#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
PE = "https://www.preparaenem.com/enem/enem-2022-questao-{n}-prova-azul.htm"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2022-d2/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/segundo-dia/{s}/"
OBJ = "https://curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/2dia/enem2022_2dia.pdf"

SLUG = {
    111: "proximo-que-regiao-se-situa-residencia-onde-placas-foram-instaladas",
    112: "qual-e-tensao-de-ruptura-da-corda-escolhida",
    115: "razao-entre-variacoes-de-temperatura-nas-areas-concretada-e-alagada-e-mais-proxima-de",
    116: "o-disjuntor-adequado-para-protecao-dessa-ducha-e-especificado-por",
    117: "o-gas-obtido-no-experimento-e-o",
    118: "com-base-nas-informacoes-texto-qual-e-o-hormonio-cujas-concentracoes-estao-representadas-na-figu",
    119: "com-esse-equivoco-qual-e-intensidade-de-corrente-que-passa-pela-lampada-ao-se-ligar-lanterna",
    120: "os-diferentes-resultados-dos-ensaios-justificam-se-peloa",
}
PEN = (111, 114, 115)
ASN = (111, 115, 119)
for n in PEN:
    novo(f"pe{n}", f"Questão {n} do ENEM 2022, prova azul: resolução (Prepara Enem / Sistema Poliedro)", PE.format(n=n), "comentario")
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
for n in ASN:
    novo(f"ass{n}", f"Questão {n}, caderno azul do ENEM 2022 (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("obj22", "Resolução comentada do 2º dia do ENEM 2022 (Curso Objetivo, PDF; confira a numeração do caderno)", OBJ, "comentario")
novo("agatha_fis22", "Física no ENEM 2022: questões resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2022.php", "comentario")
novo("agatha_termo", "Termologia: questões do ENEM (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/fisica/simulado/termologia-1.php", "comentario")
novo("agatha_eletrodin", "Eletrodinâmica: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/eletricidade/eletrodinamica.php", "comentario")
novo("agatha_qui22", "Química no ENEM 2022: questões (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2022.php", "comentario")
novo("agatha_bio22", "Biologia no ENEM 2022: questões resolvidas (Projeto Agatha)", "https://www.projetoagathaedu.com.br/questoes-enem/resolucao-biologia/por-ano/2022.php", "comentario")
novo("agatha_endo", "Sistema endócrino: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/fisiologia/sistema-endocrino.php", "comentario")
novo("agatha_bioq", "Bioquímica: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/simulado/bioquimica-1.php", "comentario")
novo("profez118", "Questão sobre atrazina e hormônio de sapos, ENEM 2022 (Profez)", "https://profez.com.br/questoes-enem/2022/biologia/em-2002-foi-publicado-um-artigo-cientifico-que-relacionava-alteracoes-na-producao-de-hormonios-sexuais-2", "comentario")
novo("profez120", "Questão sobre a catalase e a temperatura, ENEM 2022 (Profez)", "https://profez.com.br/questoes-enem/2022/biologia/em-uma-aula-pratica-de-bioquimica-para-medir-a-atividade-catalitica-da-enzima-catalase-foram", "comentario")


def fontes(n, *extra):
    f = []
    if n in PEN:
        f.append(PE.format(n=n))
    if n in SLUG:
        f.append(DESC.format(s=SLUG[n]))
    if n in ASN:
        f.append(ASS.format(n=n))
    return tuple(f) + extra


F = {
    "111": mc(
        "O eixo da Terra é inclinado em relação à órbita, e isso muda a duração do dia e a altura do Sol ao longo do ano. Uma pessoa mediu a energia produzida por uma placa solar em quatro dias de céu limpo: **10/01 (maior)**, 10/04 e 10/10 (parecidas, intermediárias) e **10/07 (menor)**.\n\nA pergunta: perto de que região fica a casa?",
        "A placa produz mais quando o dia é longo e o Sol está alto: isso é **verão**. Aqui o máximo é em **janeiro** e o mínimo em **julho**, então o verão é em janeiro: a casa está no **Hemisfério Sul**.\n\nAlém disso, há diferença clara entre as estações, mas a placa ainda produz bastante em julho. Isso combina com uma latitude **média**, como a do **Trópico de Capricórnio** (que passa por São Paulo, por exemplo). Resposta **A**.",
        {"B": "No Trópico de Câncer (Hemisfério Norte), o verão é em junho-julho: a produção seria **máxima em julho**, o contrário do gráfico.",
         "C": "No Polo Norte, julho é o período de Sol o dia inteiro e janeiro é noite polar: a produção de janeiro seria praticamente zero.",
         "D": "No Polo Sul, janeiro tem Sol o dia todo, mas julho é **noite polar**: a placa não produziria quase nada em 10/07. O gráfico mostra produção razoável nesse dia.",
         "E": "No Equador, a duração do dia e a altura do Sol quase não mudam no ano; as quatro barras seriam parecidas, sem o máximo em janeiro e o mínimo em julho."},
        "Máximo de energia solar = **verão** do lugar. Verão em janeiro → Hemisfério Sul. Quanto maior a diferença entre as estações, mais longe do Equador.",
        [rec("desc111", "correta", "Descomplica"), rec("ass111", "analise", "Plataforma Assaad"), rec("pe111", "dica", "Prepara Enem / Sistema Poliedro")],
        [cl(FIS, "A Mecânica e o funcionamento do Universo", "Influência na Terra: marés e variações climáticas", "Inclinação do eixo terrestre, estações e energia solar captada"),
         cl(FIS, "A Mecânica e o funcionamento do Universo", "Movimentos de corpos celestes", "Translação e estações nos hemisférios Norte e Sul")],
        "**Objetivo:** relacionar a variação anual de energia solar com o hemisfério e a latitude.\n\n**O que facilita:** o gráfico tem um padrão claro (máximo em janeiro, mínimo em julho).\n\n**O que dificulta:** separar \"Hemisfério Sul\" de \"Polo Sul\": é preciso perceber que no polo a produção de julho seria nula.\n\n**Dados do INEP:** H17 (relacionar informações apresentadas em diferentes formas de linguagem); mediana.",
        "Com uma lanterna e um globo (ou uma bola) inclinado, mostre como a mesma luz se espalha por áreas diferentes em janeiro e em julho. Peça aos alunos que desenhem o gráfico esperado para o Equador, para o Trópico de Câncer e para o Polo Sul.",
        "A geração solar no Sul e Sudeste do Brasil cai no inverno, enquanto no Nordeste varia menos ao longo do ano; isso influencia onde se instalam os grandes parques solares.",
        recp("desc111", "agatha_fis22"),
        fontes(111)),
    "112": mc(
        "Um balanço é preso por **duas cordas iguais e paralelas**. O pai quer uma corda com **tensão de ruptura 25% acima** da tensão máxima prevista. Condições: o balanço chega a **90° com a vertical** (sai da horizontal), a criança tem até **24 kg**, g = 10 m/s², sem atrito.\n\nA pergunta: qual tensão de ruptura ele deve escolher?",
        "A tensão é máxima no **ponto mais baixo**, onde a velocidade é máxima.\n\n**1. Velocidade no ponto mais baixo** (conservação de energia, descendo uma altura igual ao comprimento L da corda): v² = 2·g·L.\n\n**2. Forças no ponto mais baixo:** T − m·g = m·v²/L = m·2gL/L = 2·m·g → **T = 3·m·g** = 3 × 24 × 10 = **720 N** (nas duas cordas juntas).\n\n**3. Cada corda:** 720 ÷ 2 = **360 N**.\n\n**4. Margem de 25%:** 360 × 1,25 = **450 N**. Resposta **D**.",
        {"A": "120 N é o peso dividido pelas duas cordas (240 ÷ 2), sem a força centrípeta do movimento e sem a margem de segurança.",
         "B": "300 N é o peso (240 N) com a margem de 25%: esquece que, em movimento, a corda precisa também fazer a força centrípeta, e não divide pelas duas cordas.",
         "C": "360 N é a tensão máxima em cada corda, **sem** a margem de 25% pedida.",
         "E": "900 N é 720 × 1,25: aplica a margem, mas esquece que são **duas** cordas dividindo a carga."},
        "Pêndulo solto da horizontal: no ponto mais baixo, **T = 3·m·g**. Depois, divida pelo número de cordas e aplique a margem.",
        [rec("desc112", "correta", "Descomplica"), rec("agatha_fis22", "analise", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Noção de força centrípeta e sua quantificação", "Tensão máxima num balanço (pêndulo) no ponto mais baixo"),
         cl(FIS, "Energia, trabalho e potência", "Conservação de energia mecânica e dissipação de energia", "Velocidade no ponto mais baixo: v² = 2gL")],
        "**Objetivo:** combinar conservação de energia e força centrípeta para achar a tensão máxima.\n\n**O que facilita:** g e a massa são números redondos, e o comprimento da corda se cancela.\n\n**O que dificulta:** são vários passos (energia, centrípeta, duas cordas, margem); cada passo esquecido tem sua alternativa (A, B, C e E, todas conferidas). O enunciado fala em \"movimento circular uniforme\", o que pode confundir, já que a velocidade do balanço varia.\n\n**Dados do INEP:** H7 (selecionar testes de controle, parâmetros ou critérios para a comparação de materiais e produtos).",
        "Pendure um peso num dinamômetro (ou balança de mão) por um barbante e solte-o da horizontal: a leitura no ponto mais baixo chega perto de 3 vezes o peso. Discuta por que brinquedos de parque têm cabos dimensionados com folga.",
        "Normas de segurança de playgrounds exigem fatores de segurança em correntes e cordas de balanços; acidentes costumam envolver peças desgastadas, que perdem resistência com o tempo.",
        recp("desc112", "agatha_fis22"),
        fontes(112)),
    "113": mc(
        "O ferro enferruja (sofre **corrosão**) ao reagir com **oxigênio e água**. Uma forma moderna de proteger estruturas metálicas é cobri-las com **filmes finos nanocerâmicos** de zircônia (ZrO₂) e alumina (Al₂O₃).\n\nA pergunta: em que princípio essa proteção se baseia?",
        "ZrO₂ e Al₂O₃ são **óxidos cerâmicos**: não são metais, não conduzem bem eletricidade e não reagem com o ferro. Uma camada deles sobre a peça funciona como uma **capa** que separa o ferro do oxigênio e da água. Sem contato com o agente oxidante, não há corrosão. É o **efeito de barreira**, o mesmo princípio de uma pintura. Resposta **D**.",
        {"A": "Proteção catódica usa um metal mais reativo (ou uma corrente elétrica) ligado ao ferro. O filme é cerâmico, não metálico.",
         "B": "Metal de sacrifício é um metal (como zinco ou magnésio) que se oxida no lugar do ferro. ZrO₂ e Al₂O₃ já são óxidos: não têm o que \"sacrificar\".",
         "C": "Passivação é quando o **próprio metal** forma uma camada de óxido protetora (como o alumínio e o aço inox). Aqui a camada é de outros óxidos, depositados de fora, e a ferrugem do ferro não protege, pois é porosa.",
         "E": "Galvanização é cobrir o ferro com **zinco metálico**. O zinco tem **menor** potencial de redução que o ferro (é mais fácil de oxidar), mas o processo envolve um metal, não um filme cerâmico."},
        "Filme que **não reage** e só cobre a peça = **barreira**. Metal mais reativo ligado ao ferro = **sacrifício / proteção catódica**.",
        [rec("obj22", "correta", "Curso Objetivo"), rec("agatha_qui22", "analise", "Projeto Agatha")],
        [cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Corrosão do ferro e proteção por revestimento de barreira"),
         cl(QUI, "Materiais, suas propriedades e usos", "Relação entre estruturas, propriedade e aplicação das substâncias", "Filmes nanocerâmicos (ZrO₂, Al₂O₃) como revestimento")],
        "**Objetivo:** distinguir os métodos de proteção contra a corrosão.\n\n**O que facilita:** o texto diz que o filme é cerâmico (óxidos), o que elimina os métodos com metal.\n\n**O que dificulta:** os nomes (passivação, galvanização, proteção catódica) são parecidos para quem decorou sem entender o mecanismo.\n\n**Dados do INEP:** H19 (avaliar métodos, processos ou procedimentos das ciências naturais que contribuam para diagnosticar ou solucionar problemas de ordem social, econômica ou ambiental).",
        "Experimento de uma semana: pregos em água salgada — um sem proteção, um pintado com esmalte (barreira), um enrolado em fita de magnésio ou zinco (sacrifício), um enrolado em cobre. Compare a ferrugem e classifique cada proteção.",
        "A corrosão custa caro em pontes, navios, plataformas de petróleo e torres de transmissão; revestimentos nanoestruturados estão entre as linhas de pesquisa para aumentar a vida útil dessas estruturas.",
        recp("obj22", "agatha_qui22"),
        fontes(113, OBJ)),
    "114": mc(
        "As células da folha da **trapoeraba-roxa** têm um vacúolo grande com **pigmento roxo**. Um pedaço da epiderme foi colocado em **meio hipotônico** (com menos soluto que a célula, como água pura) e observado ao microscópio.\n\nA pergunta: o que se vê?",
        "Em meio **hipotônico**, a água entra na célula por **osmose** (vai do meio com menos soluto para o com mais soluto). Ela entra principalmente no **vacúolo**, que **aumenta de volume**. Com mais água, o pigmento fica **mais diluído** (a cor fica mais clara). A célula fica túrgida, mas **não estoura**, porque a **parede celular** resiste. Resposta **C**.",
        {"A": "O vacúolo acumula água e incha, mas não se fragmenta.",
         "B": "A célula vegetal não estoura em meio hipotônico: a parede celular segura a pressão. Isso aconteceria com uma hemácia, que não tem parede.",
         "D": "A parede celular é justamente o que **impede** o rompimento; ela não se quebra.",
         "E": "Murchar (plasmólise) acontece em meio **hipertônico**, quando a célula perde água."},
        "**Hipo**tônico = água **entra** (célula incha, fica túrgida). **Hiper**tônico = água **sai** (plasmólise). Célula vegetal não estoura por causa da parede.",
        [rec("pe114", "correta", "Prepara Enem / Sistema Poliedro"), rec("agatha_bio22", "analise", "Projeto Agatha")],
        [cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Osmose em célula vegetal: turgência e vacúolo em meio hipotônico"),
         cl(BIO, "Moléculas, células e tecidos", "Principais tecidos animais e vegetais", "Epiderme foliar de Tradescantia ao microscópio")],
        "**Objetivo:** prever o efeito de um meio hipotônico numa célula vegetal.\n\n**O que facilita:** é um experimento clássico de aula prática.\n\n**O que dificulta:** confundir hipotônico com hipertônico (E) e esquecer o papel da parede celular (B e D).\n\n**Dados do INEP:** H15 (interpretar modelos e experimentos para explicar fenômenos ou processos biológicos); difícil.",
        "Faça a prática com trapoeraba-roxa ou casca de cebola roxa: uma lâmina com água e outra com água bem salgada. Os alunos desenham o vacúolo nos dois casos e comparam a cor.",
        "Plantas murcham em solos salinizados porque o meio fica hipertônico; a salinização por irrigação mal manejada é um problema no semiárido brasileiro.",
        recp("pe114", "agatha_bio22"),
        fontes(114)),
    "115": mc(
        "Áreas urbanas esquentam e esfriam mais que áreas naturais, em parte porque o **concreto** tem calor específico menor que a **água**. Uma forma de avaliar isso é comparar um volume de concreto com o **mesmo volume de água**, recebendo a **mesma energia** do Sol.\n\n| | densidade (kg/m³) | calor específico (J/g·°C) |\n|---|---|---|\n| água | 1 000 | 4,2 |\n| concreto | 2 500 | 0,8 |\n\nA pergunta: quanto vale ΔT(concreto) ÷ ΔT(água)?",
        "Calor recebido: Q = m·c·ΔT, com m = densidade × volume. Mesmo Q e mesmo volume:\n\nΔT = Q ÷ (densidade × c × V)\n\nEntão a razão é o **inverso** dos produtos densidade × calor específico:\n\nΔT(concreto) ÷ ΔT(água) = (1 000 × 4,2) ÷ (2 500 × 0,8) = 4 200 ÷ 2 000 = **2,1**. Resposta **B**.\n\nO concreto esquenta cerca de duas vezes mais que a água com a mesma energia.",
        {"A": "1,0 seria o resultado se os dois materiais tivessem o mesmo produto densidade × calor específico; não é o caso.",
         "C": "2,5 é só a razão entre as **densidades** (2 500 ÷ 1 000), ignorando os calores específicos.",
         "D": "5,3 (≈ 5,25) é só a razão entre os **calores específicos** (4,2 ÷ 0,8): seria a resposta para massas iguais, mas o enunciado compara **volumes** iguais.",
         "E": "13,1 sai de inverter o papel da densidade: (2 500 × 4,2) ÷ (1 000 × 0,8) ≈ 13,1. A densidade maior do concreto **aumenta** sua massa e reduz o aquecimento, não o contrário."},
        "Com **volume** igual, a massa muda com a densidade. Compare **densidade × calor específico**: quem tem o produto menor esquenta mais.",
        [rec("desc115", "correta", "Descomplica"), rec("ass115", "analise", "Plataforma Assaad"), rec("agatha_termo", "dica", "Projeto Agatha")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Capacidade calorífica e calor específico", "Aquecimento de volumes iguais de concreto e água"),
         cl(FIS, "O calor e os fenômenos térmicos", "Compreensão de fenômenos climáticos relacionados ao ciclo da água", "Ilhas de calor urbanas e amplitude térmica")],
        "**Objetivo:** aplicar Q = m·c·ΔT com volumes iguais (massas diferentes).\n\n**O que facilita:** a tabela traz tudo.\n\n**O que dificulta:** lembrar que a massa depende da densidade; quem compara só calores específicos cai em D, e só densidades, em C (conferidos).\n\n**Dados do INEP:** H12 (avaliar impactos em ambientes naturais decorrentes de atividades sociais ou econômicas); difícil.",
        "Coloque ao sol dois potes iguais, um com água e outro com areia ou brita, com termômetros. Meça a temperatura a cada 15 minutos e depois à sombra. Ligue os resultados às ilhas de calor e ao papel de parques e lagos nas cidades.",
        "Ondas de calor recordes nas capitais brasileiras reforçaram projetos de arborização, telhados verdes e pavimentos claros para reduzir as ilhas de calor.",
        recp("desc115", "agatha_termo"),
        fontes(115)),
    "116": mc(
        "O manual de uma ducha mostra o aumento de temperatura da água (ΔT) em cada nível:\n\n| vazão | morno | quente | superquente |\n|---|---|---|---|\n| 3 L/min | 10 °C | 20 °C | 30 °C |\n| 6 L/min | 5 °C | 10 °C | 15 °C |\n\nA ducha funciona em **220 V**; toda a energia vai para a água (c = 4,2 J/g·°C; 1 000 g por litro). O disjuntor deve ser o **múltiplo de 5 A logo acima** da corrente máxima.\n\nA pergunta: qual disjuntor usar?",
        "A corrente máxima é no **superquente**. A potência é o calor por segundo dado à água:\n\n**1. Massa por segundo:** 3 L/min = 3 000 g por 60 s = **50 g/s**.\n\n**2. Potência:** P = 50 × 4,2 × 30 = **6 300 W**. (Com 6 L/min e 15 °C dá o mesmo: 100 × 4,2 × 15 = 6 300 W.)\n\n**3. Corrente:** i = P ÷ U = 6 300 ÷ 220 ≈ **28,6 A**.\n\nO múltiplo de 5 A logo acima é **30 A**. Resposta **B**.",
        {"A": "60 A sai de combinar a vazão de 6 L/min com o ΔT de 30 °C, que pertencem a linhas diferentes da tabela: 12 600 W ÷ 220 ≈ 57 A.",
         "C": "20 A corresponde ao nível **quente** (4 200 W ÷ 220 ≈ 19 A). O disjuntor tem de proteger também o superquente.",
         "D": "10 A corresponde ao nível **morno** (2 100 W ÷ 220 ≈ 9,5 A).",
         "E": "5 A corresponderia a uma potência de no máximo 1 100 W, muito abaixo de qualquer nível da ducha. Um erro que leva a ele é **esquecer a densidade** e tratar 3 L/min (0,05 L/s) como se fossem 0,05 g/s: 0,05 × 4,2 × 30 = 6,3 W, corrente de cerca de 0,03 A, e o múltiplo de 5 A logo acima é 5 A. Qualquer conta que dê corrente abaixo de 5 A cai aqui."},
        "Chuveiro: potência = (massa de água por segundo) × c × ΔT. Use o **nível mais forte** para dimensionar o disjuntor e **converta minuto em segundo**.",
        [rec("desc116", "correta", "Descomplica"), rec("agatha_fis22", "analise", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Potência de chuveiro pela vazão e aumento de temperatura"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Corrente máxima e escolha de disjuntor"),
         cl(FIS, "O calor e os fenômenos térmicos", "Capacidade calorífica e calor específico", "Calor sensível na água do chuveiro")],
        "**Objetivo:** ligar calorimetria e eletricidade para dimensionar um disjuntor.\n\n**O que facilita:** as duas linhas da tabela dão a mesma potência, o que serve de conferência.\n\n**O que dificulta:** converter L/min em g/s e lembrar de escolher o nível mais forte. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H6 (relacionar informações para compreender manuais de instalação ou utilização de aparelhos, ou sistemas tecnológicos de uso comum); dificílima.",
        "Leve a embalagem ou o manual de um chuveiro real: os alunos conferem a potência, calculam a corrente em 127 V e em 220 V e verificam o disjuntor e a bitola de fio recomendados. Discuta por que o chuveiro é o maior consumo de muitas casas.",
        "Disjuntores mal dimensionados e fios finos demais são causa comum de incêndios em residências; a escolha correta segue normas técnicas de instalação elétrica.",
        recp("desc116", "agatha_fis22"),
        fontes(116)),
    "117": mc(
        "Alunos colocaram um pedaço de **mármore (CaCO₃)** numa solução de **ácido clorídrico (HCl)** e observaram a **liberação de um gás** e aumento de temperatura.\n\nA pergunta: que gás é esse?",
        "Ácido + **carbonato** sempre libera **gás carbônico**:\n\nCaCO₃ + 2 HCl → CaCl₂ + H₂O + **CO₂**\n\nO ácido forma ácido carbônico (H₂CO₃), que é instável e se decompõe em água e CO₂, que borbulha. Resposta **C**.",
        {"A": "H₂ se forma quando um ácido reage com um **metal** (como zinco ou ferro). O mármore é um carbonato, não um metal.",
         "B": "O carbonato não libera O₂ nessa reação; o oxigênio do CaCO₃ fica na água e no CO₂.",
         "D": "CO (monóxido de carbono) vem de combustão incompleta, não da reação de ácido com carbonato.",
         "E": "Cl₂ exigiria oxidar o íon cloreto (por exemplo, com hipoclorito ou por eletrólise). Aqui o cloro termina como cloreto de cálcio dissolvido."},
        "**Ácido + carbonato → sal + água + CO₂.** É a mesma reação do vinagre com bicarbonato.",
        [rec("desc117", "correta", "Descomplica"), rec("agatha_qui22", "analise", "Projeto Agatha")],
        [cl(QUI, "Água", "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Ácido clorídrico com carbonato de cálcio libera CO₂"),
         cl(QUI, "Transformações Químicas", "Evidências de transformações químicas", "Liberação de gás e aquecimento como evidências de reação")],
        "**Objetivo:** prever o gás formado na reação de ácido com carbonato.\n\n**O que facilita:** é uma reação muito conhecida.\n\n**O que dificulta:** A (H₂) atrai quem generaliza \"ácido + sólido libera hidrogênio\".\n\n**Dados do INEP:** H17 (relacionar informações apresentadas em diferentes formas de linguagem); mediana.",
        "Faça a reação com vinagre e um pedaço de giz de quadro antigo, casca de ovo ou bicarbonato. Recolha o gás num balão e mostre que ele apaga um palito de fósforo aceso (CO₂ não alimenta a combustão).",
        "A chuva ácida desgasta monumentos e esculturas de mármore pela mesma reação; o tema aparece em estudos de conservação de patrimônio histórico.",
        recp("desc117", "agatha_qui22"),
        fontes(117)),
    "118": mc(
        "Um estudo de 2002 mostrou que **sapos machos** expostos ao herbicida **atrazina** tiveram desenvolvimento anormal dos caracteres sexuais: hermafroditismo e **desmasculinização** da laringe. O gráfico compara um hormônio no sangue de: **machos controle (~4 ng/mL)**, **machos expostos (~0,4 ng/mL)** e **fêmeas controle (~0,6 ng/mL)**.\n\nA pergunta: que hormônio é esse?",
        "O hormônio é **alto nos machos normais** e **baixo nas fêmeas**: é um hormônio tipicamente **masculino**. Nos machos expostos, ele caiu ao nível das fêmeas, o que explica a perda das características masculinas (desmasculinização). Esse hormônio é a **testosterona**. Resposta **C**.",
        {"A": "O estrogênio é o hormônio sexual feminino: seria **mais alto nas fêmeas** do que nos machos controle, o inverso do gráfico.",
         "B": "Feromônios são substâncias liberadas para fora do corpo, para comunicação entre indivíduos; não são medidos no sangue como hormônio sexual.",
         "D": "A somatotrofina (hormônio do crescimento) não difere tanto entre machos e fêmeas nem explicaria a desmasculinização.",
         "E": "O FSH é produzido pela hipófise nos dois sexos e não teria o padrão \"alto nos machos, baixo nas fêmeas\" do gráfico."},
        "Leia o gráfico pelos **controles**: alto nos machos e baixo nas fêmeas → hormônio masculino.",
        [rec("desc118", "correta", "Descomplica"), rec("profez118", "analise", "Profez"), rec("agatha_endo", "dica", "Projeto Agatha")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Testosterona e caracteres sexuais masculinos"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Atrazina como desregulador endócrino em anfíbios")],
        "**Objetivo:** identificar um hormônio pela comparação entre grupos experimentais e controles.\n\n**O que facilita:** o contraste machos × fêmeas no gráfico.\n\n**O que dificulta:** quem pensa \"a atrazina feminiza\" pode procurar um hormônio feminino (A) sem olhar os controles.\n\n**Dados do INEP:** H14 (identificar padrões em fenômenos e processos vitais dos organismos); fácil.",
        "Use o gráfico para ensinar o papel do **grupo controle**: sem os machos e as fêmeas não expostos, não daria para saber se a queda é anormal nem que hormônio é. Depois discuta o que são desreguladores endócrinos.",
        "A atrazina é um dos herbicidas mais vendidos no Brasil, mas é proibida na União Europeia desde 2004; o debate sobre agrotóxicos que afetam hormônios continua na regulação brasileira.",
        recp("desc118", "agatha_endo", "lei_agrotoxicos"),
        fontes(118)),
    "119": mc(
        "Uma lanterna usa **3 pilhas em série**, cada uma com **1,5 V** e resistência interna de **0,5 Ω**. A lâmpada é de **4,5 W e 4,5 V**. Alguém coloca **uma pilha invertida**.\n\nA pergunta: qual corrente passa pela lâmpada?",
        "**1. Resistência da lâmpada:** R = U² ÷ P = 4,5² ÷ 4,5 = **4,5 Ω**.\n\n**2. Força eletromotriz total:** duas pilhas a favor e uma contra: 1,5 + 1,5 − 1,5 = **1,5 V**.\n\n**3. Resistência total:** a pilha invertida continua no circuito com sua resistência interna: 4,5 + 3 × 0,5 = **6,0 Ω**.\n\n**4. Corrente:** i = 1,5 ÷ 6,0 = **0,25 A**. Resposta **A**.",
        {"B": "0,33 A é 1,5 ÷ 4,5: acerta a f.e.m., mas **esquece as resistências internas** das pilhas.",
         "C": "0,75 A é 4,5 ÷ 6,0: é a corrente com as três pilhas **na posição certa**, ignorando a inversão.",
         "D": "1,00 A é 4,5 ÷ 4,5: ignora a inversão **e** as resistências internas (seria a lanterna ideal funcionando normalmente).",
         "E": "1,33 A é 6,0 ÷ 4,5, uma divisão sem sentido físico (resistência ÷ tensão). Não identificamos outro erro comum que leve a esse valor."},
        "Pilha invertida **subtrai** sua f.e.m., mas sua resistência interna **continua somando**.",
        [rec("desc119", "correta", "Descomplica"), rec("ass119", "C", "Plataforma Assaad"), rec("agatha_eletrodin", "dica", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Pilhas em série com uma invertida e resistência interna"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Lei de Ohm-Pouillet: i = ε ÷ (R + r)")],
        "**Objetivo:** calcular a corrente num circuito com geradores em oposição e resistências internas.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** lembrar que a pilha invertida ainda tem resistência e que a f.e.m. dela subtrai. Cada esquecimento tem sua alternativa (B, C e D conferidas).\n\n**Dados do INEP:** H5 (dimensionar circuitos ou dispositivos elétricos de uso cotidiano).",
        "Com uma lanterna de 3 pilhas, compare o brilho com todas certas e com uma invertida. Meça com multímetro a tensão nos terminais em cada caso.",
        "Inverter pilhas pode fazer uma delas ser forçada a \"carregar\" ao contrário, esquentar e vazar; por isso os aparelhos indicam a polaridade com + e −.",
        recp("desc119", "agatha_eletrodin"),
        fontes(119)),
    "120": mc(
        "Numa aula prática, mediu-se a atividade da enzima **catalase** (que decompõe água oxigenada em água e oxigênio) em seis temperaturas, com tudo o mais igual:\n\n| °C | 10 | 15 | 20 | 25 | 30 | 35 |\n|---|---|---|---|---|---|---|\n| decomposição | 8,0 | **10,5** | 9,5 | 5,0 | 3,6 | 3,1 |\n\nA pergunta: o que explica os resultados diferentes?",
        "A atividade sobe até cerca de **15 °C** (temperatura ótima) e depois cai. Enzimas são **proteínas**, e sua função depende da **forma tridimensional**, sobretudo do sítio ativo onde o substrato se encaixa. A temperatura afeta essa forma: acima da ótima, as ligações que mantêm a estrutura vão se desfazendo (**desnaturação**), e o encaixe piora. Assim, os resultados se explicam pela **modificação da estrutura tridimensional da enzima**. Resposta **E**.",
        {"A": "O enunciado diz que só a temperatura variou; o pH foi mantido.",
         "B": "Enzimas **diminuem** a energia de ativação. A queda de atividade vem da enzima perder a forma, não de a energia de ativação aumentar.",
         "C": "Enzimas são catalisadores: não são consumidas na reação. Além disso, os ensaios foram independentes.",
         "D": "A concentração inicial de substrato era a mesma em todos os ensaios (\"mesmas condições\")."},
        "Enzima = proteína com **forma** certa. Temperatura e pH mudam a forma; mudou a forma, muda a atividade.",
        [rec("desc120", "correta", "Descomplica"), rec("profez120", "analise", "Profez"), rec("agatha_bioq", "dica", "Projeto Agatha")],
        [cl(BIO, "Moléculas, células e tecidos", "Aspectos bioquímicos das estruturas celulares", "Temperatura ótima e desnaturação da catalase"),
         cl(QUI, "Compostos de Carbono", "Proteínas e enzimas", "Estrutura tridimensional e atividade enzimática")],
        "**Objetivo:** explicar a variação da atividade enzimática com a temperatura.\n\n**O que facilita:** o enunciado diz que só a temperatura mudou, o que elimina A e D.\n\n**O que dificulta:** a temperatura ótima é baixa (15 °C), o que surpreende quem espera algo perto de 37 °C; B usa um termo correto num sentido errado.\n\n**Dados do INEP:** H15 (interpretar modelos e experimentos para explicar fenômenos ou processos biológicos); difícil.",
        "Repita o experimento: água oxigenada com pedaços de batata crua, batata cozida e batata gelada. A batata cozida (enzima desnaturada) quase não produz bolhas. Peça que os alunos expliquem usando a ideia de \"forma\" da enzima.",
        "Enzimas são usadas em detergentes, na indústria de alimentos e em testes de laboratório; cada uma tem temperatura e pH ideais, por isso o rótulo de sabão em pó indica a temperatura da água.",
        recp("desc120", "agatha_bioq"),
        fontes(120)),
}

salvar(PROVA, F)

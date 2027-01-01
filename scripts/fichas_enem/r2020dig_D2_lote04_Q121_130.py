#!/usr/bin/env python3
"""ENEM 2020 digital, 2º dia (caderno 7, azul): fichas das questões 121 a 130 (Ciências da Natureza).

Leituras conferidas antes de gravar:
- Q121: só o gráfico D tem dois patamares (1 600 °C e 2 230 °C).
- Q126 (quadro): na área 4, Anfíbio UES4, Ave UES3, Lagarto UES3, Morcego UES2, Roedor UES3. A UES4 do anfíbio só
  aparece na área 4; Ave UES3 também nas áreas 5 e 6; Lagarto UES3 na 8; Morcego UES2 nas 5 e 6; Roedor UES3 nas 1 e 8.
- Q127: proteínas: leite em pó 26,5%; aveia 12,7%; fubá 2,0%; alface 0,9%; manteiga 0,6%.
"""
from base import cl, mc, salvar
from r2020dig_D2_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar, topico

# Firecrawl sem créditos em 31/12/2026: endereços das páginas do Descomplica vistos no WebSearch (31/12; 8 buscas).
# Mesma numeração do caderno azul. Letra só em resumo automático da busca (Q121 D, Q124 D, Q125 D, Q127 A, Q128 D,
# Q130 E): todas ficam com sem_letra=True. Q126: nenhuma página apareceu nas buscas.
for _k, _f in (("121", "qual-foi-o-grafico-obtido-pelo-analista/"),
               ("122", "rotacao-de-culturas-juntamente-com-cobertura-permanente-e-o-minimo-revolvimento-solo-compoe/"),
               ("123", "dessa-forma-o-grafico-que-representa-qualitativamente-os-custos-uso-de-energia-solar-fotovoltaic/"),
               ("124", "restauracao-objeto-de-prata-ocorre-por-causa-doa/"),
               ("125", "o-reagente-conhecido-como-kastle-meyer-e-muito-utilizado-por-investigadores-criminais-para-detectar/"),
               ("127", "um-pesquisador-colocou-mesma-quantidade-de-solucao-aquosa-da-enzima-digestiva-pepsina-em-cinco/"),
               ("128", "substancia-presente-nesse-refrigerante-responsavel-pelo-seu-acentuado-carater-acido-e/"),
               ("129", "no-final-seculo-xix-muitos-cientistas-estavam-interessados-nos-intrigantes-fenomenos-observados/"),
               ("130", "nesse-contexto-uma-aplicacao-biotecnologica-dessa-tecnica-envolveria-oa/")):
    registrar(_k, _f, sem_letra=True)

# Conteúdos (exatamente como em data/enem/taxonomia.json)
MAT = "Materiais, suas propriedades e usos"
TQ = "Transformações Químicas"
AGUA = "Água"
QENER = "Transformações Químicas e Energia"
CARB = "Compostos de Carbono"
QTEC = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
ELE = "Fenômenos Elétricos e Magnéticos"
BASE = "Conhecimentos básicos e fundamentais"
ECO = "Ecologia e ciências ambientais"
MOL = "Moléculas, células e tecidos"
HERED = "Hereditariedade e diversidade da vida"

SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."


def T(prefixo):
    return topico("CN", prefixo)


F = {
    "121": mc(
        "Uma indústria de vidro analisou um lote de óxido de silício (SiO₂), aquecendo uma amostra até a fusão completa e a ebulição, e registrou um gráfico de temperatura × tempo. O analista concluiu que a amostra era **pura**. Dados do SiO₂: fusão a **1 600 °C** e ebulição a **2 230 °C**.\n\nA pergunta: qual foi o gráfico obtido?",
        "Numa **substância pura**, a temperatura fica **constante** durante cada mudança de estado: todo o calor recebido vai para mudar o estado, e não para aquecer. Por isso o gráfico deve ter **dois patamares** horizontais:\n- um a **1 600 °C** (fusão);\n- outro a **2 230 °C** (ebulição).\n\nSó o gráfico **D** tem os dois patamares nessas temperaturas.",
        {"A": "Não há nenhum patamar: a temperatura sobe sem parar durante as mudanças de estado, o que é típico de uma mistura comum.",
         "B": "O gráfico começa a 1 600 °C e só tem o patamar da ebulição; a fusão, que deveria aparecer como patamar, não está representada.",
         "C": "Durante a fusão a temperatura sobe (não há patamar); isso indica uma mistura, que funde numa faixa de temperatura.",
         "E": "A fusão tem patamar, mas na ebulição a temperatura continua subindo, o que indica que a amostra não é pura."},
        "O que acontece com a temperatura de uma substância pura enquanto ela muda de estado?",
        recs("121"),
        [cl(QUI, MAT, T("Propriedades de materiais"), "Curva de aquecimento de uma substância pura"),
         cl(QUI, MAT, T("Substâncias químicas: classificação"), "Substância pura e mistura")],
        prof("121",
             "reconhecer a curva de aquecimento de uma substância pura, com patamares na fusão e na ebulição.",
             "as duas temperaturas estão marcadas nos eixos dos gráficos; basta procurar os dois patamares.",
             "os gráficos são parecidos, e C e E têm um só patamar cada, o que pode passar despercebido numa leitura rápida.",
             "A H17 pede relacionar informações apresentadas em diferentes formas de linguagem e representação usadas nas ciências físicas, químicas ou biológicas, como texto discursivo, gráficos, tabelas, relações matemáticas ou linguagem simbólica; aqui o passo decisivo é relacionar a conclusão do texto (amostra pura) com a forma do gráfico."),
        "Desenhe no quadro as curvas de aquecimento da água pura, de uma mistura comum e de uma mistura eutética, e peça que a turma explique cada patamar.",
        "O vidro comum não é SiO₂ puro: leva também carbonato de sódio e calcário, que baixam a temperatura de fusão e reduzem o gasto de energia na fabricação.",
        recsp("121"),
        fontes("121")),
    "122": mc(
        "O sistema de plantio direto se baseia na rotação de culturas, na cobertura permanente e no mínimo revolvimento do solo. O aumento da diversidade biológica do solo ajuda a estabilizar a produção, entre outros motivos, pela **fixação biológica de nitrogênio**, feita por bactérias.\n\nA pergunta: que transformação ocorre nesse processo?",
        "O nitrogênio do ar está na forma de **N₂**, que plantas e animais não conseguem usar. Na fixação biológica, bactérias (como as do gênero *Rhizobium*, nas raízes de leguminosas) usam a enzima nitrogenase para transformar o N₂ em **amônia (NH₃)**, que pode ser usada para produzir aminoácidos. Resposta **A**.",
        {"B": "A passagem de nitrato (NO₃⁻) a N₂ é a **desnitrificação**, que devolve nitrogênio ao ar: o contrário da fixação.",
         "C": "A passagem de NH₃ a NH₄⁺ é só a reação da amônia com água ou ácidos (ganho de H⁺); não é a fixação.",
         "D": "A passagem de nitrito (NO₂⁻) a nitrato (NO₃⁻) é a segunda etapa da **nitrificação**.",
         "E": "A passagem de amônio (NH₄⁺) a nitrito (NO₂⁻) é a primeira etapa da **nitrificação**."},
        "Fixar é tirar o nitrogênio de onde? Em que forma ele está no ar?",
        recs("122"),
        [cl(BIO, ECO, T("Ciclos biogeoquímicos"), "Fixação biológica do nitrogênio")],
        prof("122",
             "identificar a transformação química da fixação biológica de nitrogênio no ciclo do nitrogênio.",
             "a ideia de \"fixar\" o nitrogênio do ar leva ao N₂ como reagente; só uma alternativa parte do N₂.",
             "todas as alternativas são etapas reais do ciclo do nitrogênio, o que exige saber o nome de cada uma.",
             "A H9 pede compreender a importância dos ciclos biogeoquímicos ou do fluxo energia para a vida, ou da ação de agentes ou fenômenos que podem causar alterações nesses processos; aqui o passo decisivo é reconhecer a etapa do ciclo do nitrogênio feita pelas bactérias fixadoras."),
        "Monte o ciclo do nitrogênio no quadro com a turma, colocando em cada seta o nome do processo e o grupo de bactérias envolvido.",
        "Graças a inoculantes com bactérias fixadoras desenvolvidos pela Embrapa, a soja brasileira dispensa quase totalmente o adubo nitrogenado, o que economiza bilhões de reais por ano.",
        recsp("122"),
        fontes("122")),
    "123": mc(
        "O custo de implantar redes de transmissão (RT) de energia **cresce linearmente com a distância** da hidrelétrica. Já o custo da energia solar fotovoltaica (ESF) **não depende da distância**. Por isso, a partir de certa distância, a ESF passa a ser mais vantajosa, como em regiões isoladas da Amazônia.\n\nA pergunta: que gráfico representa qualitativamente os custos da ESF e da RT em função da distância?",
        "Traduza cada frase do texto em forma de gráfico:\n- RT cresce linearmente com a distância: **reta crescente**;\n- ESF não depende da distância: **reta horizontal**;\n- a partir de certa distância, a ESF fica mais barata: as retas se **cruzam**, e depois do cruzamento a RT fica acima da ESF.\n\nO gráfico **B** mostra exatamente isso.",
        {"A": "Os rótulos estão trocados: é a ESF que aparece crescendo e a RT constante.",
         "C": "A ESF aparece com custo diminuindo com a distância, mas o texto diz que ela não depende da distância.",
         "D": "A RT fica sempre acima da ESF, sem cruzamento; nesse caso a ESF seria mais barata a qualquer distância, e o texto diz que só a partir de certa distância.",
         "E": "Mostra a ESF crescendo e a RT diminuindo com a distância, o contrário do texto."},
        "Qual dos custos é uma reta horizontal? Qual sobe com a distância? Onde elas devem se cruzar?",
        recs("123"),
        [cl(FIS, BASE, T("Ferramentas básicas: gráficos"), "Gráfico de custo × distância"),
         cl(FIS, ELE, T("Potência e consumo"), "Energia solar fotovoltaica e redes de transmissão")],
        prof("123",
             "traduzir as informações do texto sobre custos de transmissão e de energia solar em um gráfico qualitativo.",
             "o texto descreve claramente o comportamento de cada custo (linear e constante).",
             "é preciso combinar três informações (forma de cada reta e o cruzamento); D atrai quem não percebe que as retas precisam se cruzar.",
             "A H23 pede avaliar possibilidades de geração, uso ou transformação de energia em ambientes específicos, considerando implicações éticas, ambientais, sociais e/ou econômicas; aqui o passo decisivo é avaliar, num gráfico, em que distâncias a energia solar se torna a opção mais viável para regiões isoladas."),
        "Peça que a turma invente valores (custo fixo da ESF e custo por quilômetro da RT) e calcule a distância em que as duas opções custam o mesmo.",
        "O programa federal Luz para Todos, criado em 2003, passou a levar energia a comunidades isoladas da Amazônia também por meio de sistemas solares, em vez de redes de transmissão.",
        recsp("123"),
        fontes("123")),
    "124": mc(
        "Objetos de prata escurecem com o tempo por causa de uma película de **sulfeto de prata (Ag₂S)**. Para restaurá-los, basta mergulhá-los numa solução diluída e quente de NaOH dentro de uma **panela de alumínio**. A equação é:\n\n3 Ag₂S + 2 Al + 8 NaOH → 6 Ag + 3 Na₂S + 2 NaAlO₂ + 4 H₂O\n\nA pergunta: a restauração do objeto ocorre por causa de quê?",
        "Veja os números de oxidação que mudam:\n- a prata passa de **+1** (no Ag₂S) para **0** (Ag metálica): ganha elétrons, sofre **redução**;\n- o alumínio passa de **0** (Al) para **+3** (no NaAlO₂): perde elétrons, sofre **oxidação**.\n\nQuem cede os elétrons que transformam o Ag₂S escuro em prata metálica é o **alumínio**, que atua como **agente redutor**. Resposta **D**.",
        {"A": "A prata é **reduzida** (de +1 para 0); ela não reduz o enxofre.",
         "B": "O enxofre continua como sulfeto (−2) no Na₂S: o íon sulfeto não muda o número de oxidação.",
         "C": "O hidróxido não muda o número de oxidação; ele não é agente oxidante, só participa da formação do aluminato.",
         "E": "O NaOH é consumido na reação; o pH tende a diminuir, e não a aumentar, e a variação de pH não é a causa da restauração."},
        "Compare o número de oxidação da prata e do alumínio antes e depois. Quem ganha e quem perde elétrons?",
        recs("124"),
        [cl(QUI, QENER, T("Reação de oxirredução"), "Recuperação de prata escurecida com alumínio"),
         cl(QUI, MAT, T("Ferro, cobre e alumínio"), "Alumínio como redutor")],
        prof("124",
             "identificar o agente redutor numa reação de oxirredução a partir da equação.",
             "a equação é dada inteira; o alumínio é a única substância que passa do estado elementar para composto.",
             "a equação tem muitas espécies, e o NaOH parece ter papel principal; A troca os papéis da prata, e C e E usam termos corretos em afirmações erradas.",
             "A H18 pede relacionar propriedades físicas, químicas ou biológicas de produtos, sistemas ou procedimentos tecnológicos às finalidades a que se destinam; aqui o passo decisivo é relacionar a propriedade redutora do alumínio à finalidade de restaurar a prata."),
        "Faça a demonstração com uma colher de prata escurecida, papel-alumínio e água quente com bicarbonato, e peça que a turma escreva as semirreações.",
        "O mesmo princípio de um metal mais reativo se oxidar no lugar de outro é usado na proteção de cascos de navios e tubulações com metais de sacrifício, como zinco e magnésio.",
        recsp("124"),
        fontes("124")),
    "125": mc(
        "O reagente **Kastle-Meyer** é usado na perícia para detectar sangue. É uma solução incolor preparada com zinco, hidróxido de sódio (Reação 1, que produz H₂) e um indicador (Reação 2: a forma **reduzida** do indicador é incolor e a forma **oxidada** é vermelha). Em contato com a hemoglobina e com água oxigenada (Reação 3: 2 H₂O₂ → 2 H₂O + O₂, com a hemoglobina sobre a seta), a solução fica vermelha.\n\nA pergunta: a mudança de cor ocorre pela reação do indicador com o quê?",
        "1. O zinco com NaOH produz H₂, que deixa o indicador na forma **reduzida**, incolor.\n2. Na Reação 3, a hemoglobina age como **catalisadora** da decomposição da água oxigenada, que libera **gás oxigênio (O₂)**.\n3. O O₂ **oxida** o indicador, que volta à forma vermelha (seta [O] da Reação 2).\n\nA cor vermelha aparece pela reação do indicador com o **oxigênio** da decomposição da água oxigenada. Resposta **D**.",
        {"A": "O sal Na₂[Zn(OH)₄] é só produto da Reação 1; ele não oxida o indicador.",
         "B": "A água não é oxidante; ela não leva o indicador à forma vermelha.",
         "C": "A hemoglobina aparece sobre a seta da Reação 3: é catalisadora da decomposição da água oxigenada, e não reage diretamente com o indicador.",
         "E": "O hidrogênio da Reação 1 é redutor: ele deixa o indicador na forma incolor, não na vermelha."},
        "Na Reação 2, a forma vermelha é a oxidada. Qual das substâncias produzidas é capaz de oxidar o indicador?",
        recs("125"),
        [cl(QUI, QENER, T("Reação de oxirredução"), "Teste de Kastle-Meyer para detectar sangue"),
         cl(QUI, "Dinâmica das Transformações Químicas", T("Fatores que alteram a velocidade"), "Hemoglobina como catalisadora")],
        prof("125",
             "interpretar um conjunto de reações e identificar o oxidante responsável pela mudança de cor do indicador.",
             "a Reação 2 indica qual forma é vermelha (oxidada) e a Reação 3 mostra a produção de O₂.",
             "são três reações encadeadas com estruturas grandes; C atrai quem pensa que a hemoglobina reage com o indicador, sem ver que ela está sobre a seta como catalisadora.",
             "A H19 pede avaliar métodos, processos ou procedimentos das ciências naturais que contribuam para diagnosticar ou solucionar problemas de ordem social, econômica ou ambiental; aqui o passo decisivo é avaliar o método químico usado na perícia criminal para diagnosticar a presença de sangue."),
        "Peça que os alunos montem um fluxograma das três reações, indicando em cada etapa a forma do indicador e a cor da solução.",
        "Testes presuntivos como o de Kastle-Meyer e o do luminol indicam a possível presença de sangue; a confirmação e a identificação da pessoa são feitas depois por exames de DNA.",
        recsp("125"),
        fontes("125")),
    "126": mc(
        "Pesquisadores delimitaram **Unidades Evolutivas Significativas (UES)** de cinco espécies de vertebrados (anfíbio, ave, lagarto, morcego e roedor) em oito áreas. Cada UES é uma população isolada, histórica e geneticamente diferenciada, com prioridade de conservação. Na área 4, o quadro mostra: anfíbio UES4, ave UES3, lagarto UES3, morcego UES2 e roedor UES3.\n\nA pergunta: na área 4, a espécie com prioridade de conservação pertence a que grupo?",
        "A prioridade vai para a população que **só existe ali**: se ela desaparecer da área, aquela linhagem genética se perde.\n- Anfíbio: a **UES4** só aparece na área 4.\n- Ave UES3: também nas áreas 5 e 6.\n- Lagarto UES3: também na área 8.\n- Morcego UES2: também nas áreas 5 e 6.\n- Roedor UES3: também nas áreas 1 e 8.\n\nSó a UES do **anfíbio** é exclusiva da área 4. Resposta **B**.",
        {"A": "A UES3 da ave também existe nas áreas 5 e 6; ela não depende só da área 4.",
         "C": "A UES3 do roedor também está nas áreas 1 e 8.",
         "D": "A UES3 do lagarto também está na área 8.",
         "E": "A UES2 do morcego também está nas áreas 5 e 6."},
        "Para cada espécie, procure a UES da área 4 nas outras linhas do quadro. Qual delas não aparece em nenhuma outra área?",
        recs("126"),
        [cl(BIO, ECO, T("Conservação da biodiversidade"), "Unidades evolutivas e prioridade de conservação"),
         cl(BIO, HERED, T("Aspectos genéticos da formação"), "Populações geneticamente diferenciadas")],
        prof("126",
             "usar a exclusividade de uma unidade evolutiva como critério de prioridade de conservação.",
             "o quadro é organizado e basta comparar a coluna de cada espécie entre as áreas.",
             "o critério (exclusividade) não está escrito explicitamente e precisa ser deduzido da definição de UES; o aluno pode escolher pelo número mais alto da UES ou por outro critério sem base.",
             "A H30 pede avaliar propostas de alcance individual ou coletivo, identificando aquelas que visam à preservação e a implementação da saúde individual, coletiva ou do ambiente; aqui o passo decisivo é avaliar qual população deve ser priorizada para preservar a diversidade genética da área."),
        "Peça que a turma repita a análise para as outras áreas e discuta quais áreas teriam maior prioridade de proteção por concentrarem UES exclusivas.",
        "Os anfíbios estão entre os vertebrados mais ameaçados do mundo, e o Brasil tem uma das maiores diversidades de anfíbios do planeta.",
        recsp("126"),
        fontes("126")),
    "127": mc(
        "Um pesquisador colocou a mesma quantidade de solução da enzima digestiva **pepsina** em cinco tubos e adicionou massas iguais de alimentos, deixados o mesmo tempo. Uma tabela traz a composição: I leite em pó (proteínas 26,5%); II manteiga (0,6%); III aveia em flocos (12,7%); IV alface (0,9%); V fubá de milho cozido (2,0%), além de água, lipídios e carboidratos.\n\nA pergunta: em que tubo se obteve a maior quantidade de produtos metabolizados?",
        "A **pepsina** é a enzima do estômago que digere **proteínas** (quebra-as em peptídeos menores); ela não age sobre lipídios nem sobre carboidratos. Por isso, o tubo com mais produtos é o do alimento com **maior porcentagem de proteínas**: o **leite em pó** (26,5%). Resposta **A**.",
        {"B": "A manteiga é quase só lipídio (82,3%) e tem pouquíssima proteína; a pepsina não digere gorduras.",
         "C": "A aveia tem bastante carboidrato (68,4%), mas a pepsina não digere carboidratos; em proteína (12,7%), perde para o leite em pó.",
         "D": "A alface é quase toda água (96,3%) e tem só 0,9% de proteína.",
         "E": "O fubá cozido tem muita água e pouca proteína (2,0%)."},
        "Que tipo de molécula a pepsina digere? Qual coluna da tabela importa?",
        recs("127"),
        [cl(BIO, MOL, T("Aspectos bioquímicos"), "Especificidade da pepsina"),
         cl(QUI, CARB, T("Proteínas e enzimas"), "Digestão de proteínas")],
        prof("127",
             "relacionar a especificidade da pepsina à composição dos alimentos para prever onde haverá mais digestão.",
             "a tabela traz a porcentagem de proteínas, e basta achar o maior valor.",
             "o aluno precisa saber qual nutriente a pepsina digere; C atrai quem olha a maior porcentagem de qualquer nutriente.",
             "A H15 pede interpretar modelos e experimentos para explicar fenômenos ou processos biológicos em qualquer nível de organização dos sistemas biológicos; aqui o passo decisivo é interpretar o experimento com base na especificidade da enzima digestiva."),
        "Monte com a turma um quadro com as principais enzimas digestivas (amilase salivar, pepsina, lipase, tripsina), o local onde agem e o que digerem.",
        "A tabela nutricional obrigatória nos rótulos brasileiros informa a quantidade de proteínas, carboidratos e gorduras por porção, o que permite fazer o mesmo tipo de comparação com alimentos do dia a dia.",
        recsp("127"),
        fontes("127")),
    "128": mc(
        "A fórmula de um dos refrigerantes mais ácidos do mundo é segredo, e especula-se que ele contenha algumas destas substâncias: I vanilina (aldeído com fenol), II teobromina (3,7-dimetilxantina), III glicose, IV **ácido fosfórico (H₃PO₄)** e V geraniol (um álcool).\n\nA pergunta: qual substância é responsável pelo acentuado caráter ácido do refrigerante?",
        "Das cinco, só o **ácido fosfórico** (estrutura IV, com três grupos P–OH) é um ácido inorgânico moderadamente forte, capaz de liberar íons H⁺ em quantidade na água e baixar muito o pH. Ele é usado como acidulante em refrigerantes do tipo cola. Resposta **D**.",
        {"A": "A vanilina tem um OH fenólico, de acidez muito fraca; ela entra como aromatizante.",
         "B": "A teobromina (estrutura II, com duas metilas e um N–H; a cafeína tem três metilas) tem nitrogênios de caráter básico muito fraco e um N–H de acidez muito fraca; não é ela que deixa a bebida tão ácida.",
         "C": "A glicose é um açúcar; seus grupos OH são de álcool e não deixam a solução ácida.",
         "E": "O geraniol é um álcool, de caráter praticamente neutro; entra como aroma."},
        "Qual das estruturas é um ácido inorgânico, capaz de liberar vários H⁺?",
        recs("128"),
        [cl(QUI, AGUA, T("Ácidos, Bases, Sais e Óxidos"), "Ácido fosfórico como acidulante"),
         cl(QUI, QTEC, T("Química nos alimentos"), "Composição de refrigerantes")],
        prof("128",
             "reconhecer o ácido fosfórico entre outras estruturas como responsável pela acidez do refrigerante.",
             "a estrutura IV é a única inorgânica e tem três grupos OH ligados ao fósforo.",
             "as outras estruturas também têm grupos OH, o que pode levar o aluno a pensar que qualquer OH é ácido; a teobromina (II) tem estrutura complexa e pode ser confundida com a cafeína.",
             "A H24 pede utilizar códigos e nomenclatura da química para caracterizar materiais, substâncias ou transformações químicas; aqui o passo decisivo é usar as fórmulas estruturais para caracterizar qual substância tem caráter ácido."),
        "Meça com indicador universal (ou papel de pH) o pH de um refrigerante de cola, de um refrigerante de limão e de água com gás, e discuta a origem da acidez de cada um.",
        "O consumo frequente de refrigerantes ácidos está associado à erosão do esmalte dos dentes, e o Brasil adotou em 2022 a rotulagem frontal que alerta para o alto teor de açúcar.",
        recsp("128"),
        fontes("128")),
    "129": mc(
        "No fim do século XIX, cientistas estudavam as **ampolas de raios catódicos**: tubos a vácuo com duas placas ligadas a uma fonte de alta tensão. Os raios catódicos saem do cátodo, passam por um orifício no ânodo e produzem fluorescência ao bater num revestimento especial. As medidas da razão carga/massa mostram que a identidade desses raios **não depende** do material do cátodo nem do gás da ampola.\n\nA pergunta: de que é constituída essa radiação invisível?",
        "Os raios saem do **cátodo** (polo negativo) e são atraídos pelo ânodo (positivo): são partículas **negativas**. Como a razão carga/massa é sempre a mesma, seja qual for o material, essas partículas existem em **toda a matéria**. Foi assim que J. J. Thomson identificou, em 1897, os **elétrons**. Resposta **D**.",
        {"A": "Ânions são átomos com elétrons a mais; sua massa e sua razão carga/massa dependeriam do gás ou do material, o que o texto descarta.",
         "B": "Cátions são positivos e seriam atraídos para o cátodo, não lançados a partir dele; formam os raios canais, que dependem do gás.",
         "C": "Prótons são positivos e não saem do cátodo; além disso, foram identificados depois, nos raios canais.",
         "E": "Partículas alfa vêm do núcleo de átomos radioativos, não da descarga elétrica entre as placas."},
        "Os raios saem de qual polo? Que partícula negativa existe em qualquer material?",
        recs("129"),
        [cl(QUI, TQ, T("Natureza elétrica da matéria"), "Raios catódicos e a descoberta do elétron")],
        prof("129",
             "identificar os elétrons como constituintes dos raios catódicos com base na origem e na razão carga/massa constante.",
             "o nome \"raios catódicos\" indica que saem do cátodo, ou seja, que são negativos.",
             "o aluno precisa interpretar o significado de a razão carga/massa não depender do material; ânions também são negativos e podem confundir.",
             "A H22 pede compreender fenômenos decorrentes da interação entre a radiação e a matéria em suas manifestações em processos naturais ou tecnológicos, ou em suas implicações biológicas, sociais, econômicas ou ambientais; aqui o passo decisivo é compreender a natureza da radiação produzida no tubo e sua interação com o revestimento fluorescente."),
        "Mostre a linha do tempo dos modelos atômicos (Dalton, Thomson, Rutherford, Bohr) e destaque o experimento que levou a cada mudança.",
        "Os tubos de raios catódicos foram a base das televisões e dos monitores de computador até os anos 2000, quando foram substituídos pelas telas de LCD e LED.",
        recsp("129"),
        fontes("129")),
    "130": mc(
        "Uma técnica revolucionária de edição de genomas combina um sistema que reconhece o local do gene a ser mudado com um mecanismo de corte e reparo: uma nuclease corta as duas fitas de DNA e, ao juntar as fitas de novo, um pedaço de DNA pode ser removido, adicionado ou trocado.\n\nA pergunta: que aplicação biotecnológica essa técnica teria?",
        "A técnica descrita (como o sistema CRISPR-Cas9) permite **mudar trechos precisos do DNA**: tirar, acrescentar ou trocar um pedaço. Se um distúrbio é causado por um gene defeituoso, ela pode, em princípio, **corrigir** esse trecho. Resposta **E**.",
        {"A": "Diagnosticar doenças é identificar se há uma alteração, sem mudá-la; a técnica descrita é de edição.",
         "B": "Identificar proteínas é tarefa de outras técnicas de análise; a técnica atua no DNA.",
         "C": "A técnica muda pequenos trechos de um gene, num local reconhecido; não é feita para reorganizar cromossomos inteiros.",
         "D": "O **código genético** é a correspondência entre trincas de bases e aminoácidos, a mesma em quase todos os seres vivos; a técnica muda a **sequência** de um gene, não o código."},
        "A técnica corta e troca pedaços de DNA. Para que serve trocar um pedaço de um gene defeituoso?",
        recs("130"),
        [cl(BIO, MOL, T("Noções sobre células-tronco"), "Edição de genomas (CRISPR)"),
         cl(BIO, MOL, T("Aspectos éticos"), "Terapia gênica e seus limites")],
        prof("130",
             "reconhecer a correção de distúrbios genéticos como aplicação de uma técnica de edição de genomas.",
             "o texto descreve a remoção, a adição ou a troca de pedaços de DNA, o que leva à ideia de corrigir genes.",
             "D atrai quem confunde \"código genético\" com \"sequência de DNA\"; C usa vocabulário de genética (cromossomos) que parece próximo.",
             "A H11 pede reconhecer benefícios, limitações e aspectos éticos da biotecnologia, considerando estruturas e processos biológicos envolvidos em produtos biotecnológicos; aqui o passo decisivo é reconhecer o benefício da edição de genomas a partir do processo de corte e reparo do DNA."),
        "Discuta com a turma a diferença entre editar células do corpo e editar embriões, e por que a segunda opção levanta questões éticas.",
        "As cientistas Emmanuelle Charpentier e Jennifer Doudna receberam o Prêmio Nobel de Química de 2020 pelo desenvolvimento do método CRISPR-Cas9, e em 2023 foi aprovada no Reino Unido e nos Estados Unidos a primeira terapia baseada nessa técnica, para a anemia falciforme.",
        recsp("130"),
        fontes("130")),
}

salvar(PROVA, F)

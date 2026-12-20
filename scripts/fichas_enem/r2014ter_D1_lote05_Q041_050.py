#!/usr/bin/env python3
"""ENEM 2014, 3ª aplicação, 1º dia (caderno 3): fichas das questões 41 a 50
(41-45 Ciências Humanas; 46-50 Ciências da Natureza)."""
from base import cl, mc, salvar
from r2014ter_D1_comum import BIO, FIS, GEO, HIS, PROVA, QUI, SOC, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("41", AS + "40919")
registrar("42", AS + "40920")
registrar("43", AS + "40924")
registrar("44", AS + "40925")
# 45: dois resumos da mesma página da Assaad se contradizem sobre a alternativa C; letra não confirmada.
registrar("45", AS + "40926", sem_letra=True)
registrar("46", AS + "41378")
registrar("47", AS + "41381")
registrar("48", AS + "41755")
registrar("49", AS + "41759")
registrar("50", AS + "41758")

ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
CSOC = "Sociologia: conceitos e temas (complemento)"
ELE = "Fenômenos Elétricos e Magnéticos"
OND = "Oscilações, ondas, óptica e radiação"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"

F = {
    "41": mc(
        "Texto I (B. Rambo, 1942): os **imigrantes** tornaram-se donos de terra, mas \"escravizados a ela\": cada um era \"escravo da floresta virgem\" e do duro trabalho de **vencer a mata**, pois, se não a vencessem, \"seriam vencidos por ela\".\nTexto II (P. Gressler, 1949): a expansão das colônias virou uma **corrida para a mata virgem**; quase todos os terrenos da encosta da serra **perderam a cobertura florestal**, restando só trechos íngremes e matas secundárias.\n\nA pergunta: como era a relação dos colonos com os ecossistemas na ocupação do Sul do país?",
        "Para os colonos, a floresta era um obstáculo a ser vencido para plantar e sobreviver. O texto II mostra o resultado: a mata da encosta foi quase toda derrubada. A relação era de **ocupação e exploração da natureza, sem levar em conta os danos ambientais**. Resposta **A**.",
        {"B": "O texto II descreve devastação, o que contradiz a ideia de uso sustentável da terra.",
         "C": "Os textos não citam a mata de araucária nem imigrantes poloneses; tratam da floresta da encosta da serra.",
         "D": "O texto II fala de \"agricultura de exploração\", e não de pecuária.",
         "E": "O texto II mostra danos duradouros: a mata foi substituída por capoeiras e matos secundários."},
        "Para o colono, a floresta era um recurso a preservar ou um obstáculo a vencer? O que restou dela, segundo o texto II?",
        recs("41"),
        [cl(GEO, AMB, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Colonização do Sul e desmatamento"),
         cl(HIS, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Imigração europeia no Sul do Brasil")],
        prof("41",
             "relacionar a colonização do Sul à exploração da floresta sem preocupação ambiental.",
             "o texto II descreve claramente o desmatamento.",
             "C atrai porque cita elementos reais da história do Sul, mas que não estão nos textos."),
        "Peça que a turma compare mapas da cobertura de Mata Atlântica no Sul do Brasil em diferentes épocas.",
        "A Mata Atlântica é um dos biomas mais devastados do Brasil, e o monitoramento do desmatamento é feito anualmente pela SOS Mata Atlântica e pelo Inpe.",
        recsp("41"),
        fontes("41")),
    "42": mc(
        "Texto (P. F. Vizentini): segundo o **PNUD**, **82,7% da renda mundial** estava nas mãos dos **20% mais ricos**, enquanto os 20% mais pobres tinham só **1,4%**; quatro anos depois, a parcela dos mais ricos subiu para **85%**.\n\nA pergunta: que característica socioeconômica o texto evidencia?",
        "Um quinto da população concentra mais de 80% da renda, e essa parcela ainda aumentou. Isso é **concentração de renda**. Resposta **B**.",
        {"A": "Os números mostram desigualdade extrema, o oposto de homogeneidade.",
         "C": "O texto não fala de emprego.",
         "D": "O texto mostra como a renda é dividida, não se a economia cresceu.",
         "E": "O texto não trata do tamanho da população."},
        "Quanto da renda fica com os 20% mais ricos? E com os 20% mais pobres?",
        recs("42"),
        [cl(SOC, CSOC, "Desigualdade e estratificação social", "Concentração de renda no mundo"),
         cl(SOC, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Desigualdade na economia global")],
        prof("42",
             "interpretar dados de distribuição de renda como concentração.",
             "os números são diretos e a palavra \"concentração\" resume a situação.",
             "praticamente nenhuma; as alternativas erradas não se relacionam aos dados."),
        "Peça que a turma represente os dados do texto num gráfico de pizza e compare com dados de desigualdade do Brasil (índice de Gini).",
        "Relatórios anuais da Oxfam e do PNUD continuam mostrando alta concentração da riqueza no mundo.",
        recsp("42"),
        fontes("42")),
    "43": mc(
        "Texto (Branco e Murgel): quem mora em grandes cidades convive com a **poluição do ar**: olhos irritados, odores desagradáveis, fuligem das chaminés das indústrias.\n\nA pergunta: entre os problemas ambientais, qual caracteriza o **aumento da temperatura nas áreas urbanas**?",
        "Nas cidades, o asfalto e o concreto absorvem e guardam calor, há pouca vegetação e muita emissão de calor por veículos e indústrias. Por isso o centro urbano fica mais quente que as áreas rurais em volta. Esse fenômeno é a **ilha de calor**. Resposta **A**.",
        {"B": "A inversão térmica prende a poluição perto do solo, sobretudo no inverno; ela não é o aquecimento da cidade.",
         "C": "O efeito estufa é um fenômeno de escala global, não específico das áreas urbanas.",
         "D": "A rarefação da camada de ozônio aumenta a radiação ultravioleta, não a temperatura das cidades.",
         "E": "A chuva ácida resulta de poluentes como óxidos de enxofre e nitrogênio, não do aumento da temperatura."},
        "Qual fenômeno deixa o centro da cidade mais quente que a zona rural ao redor?",
        recs("43"),
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Ilha de calor urbana"),
         cl(GEO, ORG, "Vida urbana", "Problemas ambientais urbanos")],
        prof("43",
             "identificar a ilha de calor como o fenômeno de aquecimento das áreas urbanas.",
             "o comando pede diretamente o problema ligado ao aumento de temperatura nas cidades.",
             "B atrai porque a inversão térmica também é um problema urbano ligado à poluição."),
        "Peça que a turma meça a temperatura em pontos diferentes do bairro (praça arborizada, rua asfaltada) e compare.",
        "Cidades brasileiras e de outros países investem em arborização e telhados verdes para reduzir as ilhas de calor.",
        recsp("43"),
        fontes("43")),
    "44": mc(
        "Texto de Câmara Cascudo: a **feijoada** tem origem no Norte de Portugal, onde se faz com feijão branco ou vermelho, legumes e carnes. **No Brasil, os negros faziam uma mistura de feijões pretos e de vários tipos de carne de porco e de boi**. Hoje o prato vem com farofa, arroz, couve e laranja.\n\nA pergunta: no texto, a criação da feijoada brasileira está relacionada a qual atividade?",
        "O texto liga a versão brasileira do prato aos **negros escravizados**, que preparavam a mistura de feijão preto com vários tipos de carne. Entre as alternativas, a que corresponde a isso é a da **atividade culinária exercida na senzala**. Resposta **D**. A ideia de que o prato nasceu das \"sobras\" da casa-grande é muito difundida, mas é discutida por historiadores da alimentação.",
        {"A": "O texto não fala de comerciantes nem de transporte de gado.",
         "B": "O texto não liga a feijoada ao trabalho no campo em geral.",
         "C": "O texto não menciona a mineração.",
         "E": "O texto não fala de cavaleiros do Sul."},
        "Quem, segundo o texto, fazia a mistura de feijão preto com carnes no Brasil?",
        recs("44"),
        [cl(HIS, DIV, "História cultural dos povos africanos", "Influência africana na culinária brasileira"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Feijoada e formação cultural brasileira")],
        prof("44",
             "relacionar a feijoada brasileira à população negra escravizada, conforme o texto.",
             "o texto menciona diretamente os negros.",
             "C atrai quem associa a feijoada a Minas Gerais."),
        "Peça que a turma pesquise pratos brasileiros de influência africana, indígena e portuguesa e monte um mapa da culinária nacional.",
        "Pesquisadores da história da alimentação continuam debatendo as origens da feijoada e de outros pratos considerados nacionais.",
        recsp("44"),
        fontes("44")),
    "45": mc(
        "Gráfico (INMET, 1961-1990): climograma com a **precipitação** mensal (barras) e a **temperatura** média (linha). As chuvas vão de cerca de 60 mm (agosto, o mês mais seco) a cerca de 320 mm (março); **chove em todos os meses**. A temperatura fica entre cerca de **26 °C e 27,5 °C** o ano inteiro.\n\nA pergunta: que clima o gráfico indica?",
        "A temperatura é alta o ano inteiro e quase não varia (amplitude térmica anual de cerca de 1,5 °C), e chove em todos os meses, com totais elevados. Essas são características do **clima equatorial**. Resposta **C**.",
        {"A": "O clima tropical tem amplitude térmica maior e uma estação seca bem marcada; aqui a temperatura quase não varia.",
         "B": "No clima temperado os invernos são frios; aqui a temperatura fica acima de 26 °C o ano todo.",
         "D": "No clima subtropical o inverno tem médias baixas; aqui não há inverno frio.",
         "E": "No tropical de altitude as temperaturas médias são mais baixas, por causa da altitude."},
        "Quanto a temperatura varia entre o mês mais quente e o mais frio? Há algum mês sem chuva?",
        recs("45"),
        [cl(GEO, AMB, "Situação geral da atmosfera e classificação climática", "Climograma do clima equatorial")],
        prof("45",
             "ler o climograma e identificar o clima equatorial pela temperatura alta e estável e pela chuva em todos os meses.",
             "a linha da temperatura quase reta é um sinal claro.",
             "A atrai porque o gráfico mostra meses menos chuvosos; o aluno precisa notar a baixa amplitude térmica."),
        "Dê à turma climogramas de cidades brasileiras sem identificação e peça que classifiquem o clima de cada uma.",
        "As secas severas na Amazônia, como as de 2023 e 2024, chamaram atenção para mudanças no regime de chuvas da região.",
        recsp("45"),
        fontes("45")),
    "46": mc(
        "Texto: a cada 28 dias, em média, o corpo da mulher passa por mudanças do ciclo reprodutivo. No início do ciclo, o **GnRH** estimula a liberação de um **hormônio X**, que promove o **crescimento do ovócito primário**, a proliferação das **células foliculares**, a formação da zona pelúcida e da teca folicular.\n\nA pergunta: qual é o hormônio X?",
        "O GnRH, produzido pelo hipotálamo, estimula a hipófise a liberar dois hormônios: FSH e LH. O que faz o **folículo** ovariano crescer e se desenvolver no início do ciclo é o **hormônio folículo-estimulante (FSH)**, como o próprio nome indica. Resposta **D**.",
        {"A": "O estrogênio é produzido pelo próprio folículo em crescimento; é consequência da ação do FSH.",
         "B": "A progesterona é produzida principalmente pelo corpo lúteo, depois da ovulação.",
         "C": "O LH provoca a ovulação e a formação do corpo lúteo, mais adiante no ciclo.",
         "E": "O HCG é produzido pelo embrião e pela placenta, só na gravidez."},
        "Qual hormônio tem \"folículo\" no nome? Em que momento do ciclo ele age?",
        recs("46"),
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Hormônios do ciclo menstrual")],
        prof("46",
             "identificar o FSH como o hormônio que promove o desenvolvimento do folículo ovariano.",
             "o nome do hormônio descreve sua função.",
             "C atrai porque o LH também é liberado por estímulo do GnRH."),
        "Monte com a turma um gráfico dos níveis de FSH, LH, estrogênio e progesterona ao longo do ciclo e marque a ovulação.",
        "Testes de ovulação vendidos em farmácia detectam o pico de LH na urina, e testes de gravidez detectam o HCG.",
        recsp("46"),
        fontes("46")),
    "47": mc(
        "Texto: as **cercas elétricas** devem, no máximo, assustar quem toca a fiação. A lei exige um aparelho com **transformador** e capacitor, com corrente **pulsante**. O transformador tem um enrolamento primário e um secundário, ligado indiretamente à fiação.\n\nA pergunta: qual é a função do transformador na cerca elétrica?",
        "O transformador **eleva a tensão** no secundário, o que causa o choque doloroso. Num transformador ideal, a potência se conserva: P = U · i. Se a tensão aumenta, a **corrente diminui** na mesma proporção. Corrente baixa é o que torna o choque não letal. A função é **reduzir a intensidade da corrente** no secundário. Resposta **A**.",
        {"B": "O transformador não aumenta a potência; no caso ideal ela se conserva, e no real há pequenas perdas.",
         "C": "Nenhum transformador amplifica a energia; isso violaria a conservação da energia.",
         "D": "As perdas de energia existem, mas são um efeito indesejado, não a função do aparelho.",
         "E": "Uma grande perda de potência seria um defeito, não a função do transformador."},
        "Se a potência se conserva (P = U · i) e a tensão sobe, o que acontece com a corrente?",
        recs("47"),
        [cl(FIS, ELE, "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Transformador: tensão e corrente no secundário"),
         cl(FIS, ELE, "Correntes contínua e alternada", "Transformadores e corrente variável")],
        prof("47",
             "aplicar a conservação da potência no transformador para concluir que a corrente no secundário diminui.",
             "o texto diz que a cerca deve apenas assustar, o que sugere corrente baixa.",
             "B e C atraem quem pensa que o transformador \"amplifica\" a eletricidade."),
        "Mostre um transformador de carregador de celular e discuta por que ele reduz a tensão da tomada.",
        "As cercas elétricas seguem normas técnicas de segurança, e muitas leis municipais exigem placas de aviso.",
        recsp("47"),
        fontes("47")),
    "48": mc(
        "Texto: para fiscalizar artefatos, pode-se **decompor o polímero** e identificar os monômeros que o formaram. A decomposição de um artefato gerou a **diamina** H₂N(CH₂)₆NH₂ e o **diácido** HO₂C(CH₂)₄CO₂H.\n\nA pergunta: de que o artefato era feito?",
        "Uma **diamina** (dois grupos –NH₂) reage com um **diácido** (dois grupos –COOH) formando ligações **amida** (–CO–NH–) repetidas, com saída de água. O polímero formado é uma **poliamida**; com esses dois monômeros (hexametilenodiamina e ácido adípico), é o **náilon 6,6**. Resposta **B**.",
        {"A": "Um poliéster se forma de um diácido com um diálcool (diol), não com uma diamina.",
         "C": "O polietileno se forma a partir do eteno, sem nitrogênio nem grupos ácidos.",
         "D": "Os poliacrilatos se formam a partir do ácido acrílico ou de seus ésteres.",
         "E": "O polipropileno se forma a partir do propeno."},
        "Que grupo funcional se forma quando um grupo –NH₂ reage com um grupo –COOH?",
        recs("48"),
        [cl(QUI, "Compostos de Carbono", "Polietileno, poliestireno, PVC, Teflon, náilon", "Náilon 6,6 a partir de diamina e diácido"),
         cl(QUI, "Compostos de Carbono", "Noções básicas sobre polímeros", "Polímeros de condensação")],
        prof("48",
             "identificar uma poliamida a partir de seus monômeros (diamina e diácido).",
             "o nome \"diamina\" já aponta para a função amida.",
             "A atrai quem só nota o diácido, que também aparece nos poliésteres."),
        "Monte com a turma, com modelos ou desenhos, a reação entre um grupo amina e um grupo ácido, mostrando a saída de água.",
        "O náilon é usado em roupas, cordas e peças técnicas; sua reciclagem é um desafio da indústria têxtil.",
        recsp("48"),
        fontes("48")),
    "49": mc(
        "Texto: na **levitação acústica**, o som faz objetos pairarem no ar. O levitador tem um **transdutor** (superfície que vibra e emite o som) e um **refletor**, ambos côncavos para focalizar o som. A figura mostra o refletor em cima, o transdutor embaixo e o objeto parado entre eles, com a gravidade apontando para baixo.\n\nA pergunta: de onde vem a força que equilibra o peso do objeto?",
        "O som emitido pelo transdutor e o som refletido se sobrepõem e formam uma **onda estacionária**, com regiões de pressão diferentes. O objeto fica numa posição em que a pressão média embaixo dele é maior que em cima. Essa **diferença de pressão entre os sons emitido e refletido** gera a força para cima que equilibra o peso. Resposta **E**.",
        {"A": "O transdutor não toca o objeto; a força vem do som.",
         "B": "A levitação não depende de o objeto vibrar em ressonância com a onda.",
         "C": "A força não vem só do som emitido; ela depende da combinação do som emitido com o refletido.",
         "D": "A interferência forma a onda estacionária, mas não \"anula o movimento\"; a força vem da diferença de pressão."},
        "Por que o levitador precisa de um refletor? O que acontece quando o som emitido e o refletido se encontram?",
        recs("49"),
        [cl(FIS, OND, "Fenômenos ondulatórios", "Ondas estacionárias e levitação acústica"),
         cl(FIS, MOV, "Condições de equilíbrio estático de ponto material e de corpos rígidos", "Equilíbrio entre peso e força acústica")],
        prof("49",
             "reconhecer que a levitação acústica resulta da diferença de pressão criada pela superposição das ondas emitida e refletida.",
             "a figura mostra os dois elementos (transdutor e refletor), o que sugere a combinação das ondas.",
             "C atrai quem ignora o papel do refletor; B usa a palavra \"ressonância\", comum em questões de ondas."),
        "Mostre um vídeo de levitação acústica e peça que a turma identifique onde ficam as bolinhas em relação aos nós da onda estacionária.",
        "Pesquisadores usam a levitação acústica para manipular gotas e pequenas amostras sem contato, inclusive em laboratórios brasileiros.",
        recsp("49"),
        fontes("49")),
    "50": mc(
        "Gravura de **M. C. Escher**: uma mão segura uma **esfera espelhada**; nela se vê o reflexo do próprio artista e de toda a sala, com as imagens **direitas, menores** e curvadas.\n\nA pergunta: que tipo de espelho esférico o artista representou?",
        "A superfície refletora é a parte **externa** da esfera: é um **espelho convexo**. Esse espelho forma sempre imagens **virtuais, direitas e menores**, e tem **amplo campo de visão** (aparece a sala inteira). Resposta **A**.",
        {"B": "Um espelho côncavo com o objeto entre o foco e o espelho forma imagem direita, mas maior; aqui as imagens são menores.",
         "C": "O espelho da gravura mostra um campo de visão amplo, característica do espelho convexo.",
         "D": "O espelho é convexo, mas a justificativa está errada: imagens virtuais se formam pelo prolongamento dos raios, não pelo cruzamento.",
         "E": "Imagens reais de espelhos côncavos seriam invertidas; as da gravura são direitas."},
        "As imagens na esfera estão direitas ou de cabeça para baixo? Maiores ou menores? A luz reflete na parte de fora ou de dentro da esfera?",
        recs("50"),
        [cl(FIS, OND, "Óptica geométrica: lentes e espelhos", "Espelho esférico convexo"),
         cl(FIS, OND, "Formação de imagens", "Imagens virtuais, direitas e menores")],
        prof("50",
             "identificar o espelho convexo pelas características da imagem.",
             "a esfera é vista por fora, e as imagens são claramente menores e direitas.",
             "D tem a classificação certa e a justificativa errada; o aluno precisa avaliar as duas partes."),
        "Peça que a turma observe o reflexo numa colher (lado de dentro e lado de fora) e compare as imagens.",
        "Espelhos convexos são usados em saídas de garagem, ônibus e retrovisores de carros por mostrarem um campo de visão maior.",
        recsp("50"),
        fontes("50")),
}

salvar(PROVA, F)

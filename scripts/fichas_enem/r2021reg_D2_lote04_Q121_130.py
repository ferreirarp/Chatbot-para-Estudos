#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/segundo-dia/{s}/"
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/{s}.php"
OBJ = "https://curso-objetivo.br/vestibular/resolucao_comentada/enem/2021/2dia/enem2021_2dia.pdf"

# Endereços que apareceram nas buscas desta sessão
SLUG = {
    121: "segundo-informacoes-texto-e-aplicando-principios-de-evolucao-biologica-relacoes-tipo-pat",
    122: "em-qual-etapa-decanta-se-o-lodo-ser-separado-esgoto-residencial",
    123: "utilizacao-de-auxinas-no-metodo-de-estaquia-das-roseiras-contribui-para",
    124: "tecnologia-testada-mais-adequada-para-o-emprego-em-veiculos-automotivos",
    125: "o-incomodo-mencionado-pelo-personagem-da-tirinha-deve-se-ao-fato-de-que-em-dias-umidos",
    126: "o-garoto-fez-cinco-circuitos-eletricos-usando-os-dois-interruptores",
    127: "o-evento-descrito-com-flora-ocorreu-em-razao-da-reducao",
    128: "quantas-horas-sao-necessarias-para-recarregar-energia-utilizadas-nesse-percurso",
    129: "essa-segunda-fertilizacao-foi-importante-evolutivamente-pois-viabilizou-formacao-de-um-tecido-de",
    130: "o-aroma-flavorizante-derivado-acido-etanoico-e-que-apresenta-cadeia-carbonica-saturada-e-de",
}
AGS = {
    121: "evolucao/01-enem-2021-entre-2014-e-2016-as-regioes-central-e-oeste-da-africa-sofreram-um-grave-epidemia-de-febre",
    123: "botanica/02-enem-2021-o-plantio-por-estaquia-e-um-metodo-de-propagacao-de-plantas-no-qual-partes-de-um-especime-sao",
    127: "ecologia-1/04-enem-2021-estudo-aponta-que-a-extincao-de-preguicas-gigantes-cuja-base-da-dieta-eram-frutos-e",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} da prova azul do 2º dia do ENEM 2021 (Descomplica)", DESC.format(s=s), "comentario")
for n, s in AGS.items():
    novo(f"ag{n}", f"Questão {n} do ENEM 2021 resolvida (Projeto Agatha)", AG.format(s=s), "comentario")
for n in (125, 128):
    novo(f"ass{n}", f"Questão {n}, caderno azul do ENEM 2021, dia 2 (Plataforma Assaad)",
         f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2021-dia-2/", "comentario")
novo("obj21", "Resolução comentada do 2º dia do ENEM 2021 (Curso Objetivo)", OBJ, "comentario")
novo("profez122", "Estação individual de tratamento de esgoto: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/biologia/a-imagem-apresenta-as-etapas-do-funcionamento-de-uma-estacao-individual-para-tratamento-do-esgoto", "comentario")
novo("profez123", "Estaquia de roseiras: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/biologia/o-plantio-por-estaquia-e-um-metodo-de-propagacao-de-plantas-no-qual-partes-de-2", "comentario")
novo("profez121", "Ebola e dengue: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/biologia/entre-2014-e-2016-as-regioes-central-e-oeste-da-africa-sofreram-uma-grave-epidemia-2", "comentario")
novo("mme_celula", "Relatório do grupo de trabalho sobre célula a combustível (Programa Combustível do Futuro, MME)",
     "https://www.gov.br/mme/pt-br/programa-combustivel-do-futuro/relatorio_final_gt___celula_combustivel___roadmap.pdf", "artigo")
novo("agatha_termodin", "Termodinâmica: questões do ENEM (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/fisica/termologia/termodinamica.php", "comentario")
novo("agatha_eletrodin", "Eletrodinâmica I: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/eletricidade/eletrodinamica.php", "comentario")
novo("pe_dupla", "Dupla fecundação nas angiospermas (Prepara Enem)", "https://www.preparaenem.com/biologia/dupla-fecundacao-nas-angiospermas.htm", "artigo")
novo("infoescola_angio", "Angiospermas (InfoEscola)", "https://www.infoescola.com/botanica/angiospermas/", "artigo")
novo("agatha_esteres", "Éteres e ésteres: questões do ENEM (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/quimica-3/funcoes-organicas/eteres-e-esteres.php", "comentario")
novo("wwf_pantanal", "Ciência no Pantanal (WWF-Brasil)", "https://wwfbrnew.awsassets.panda.org/downloads/ciencia_pantanal___es.pdf", "artigo")


def fontes(n, *extra):
    f = [DESC.format(s=SLUG[n])]
    if n in AGS:
        f.append(AG.format(s=AGS[n]))
    return tuple(f) + extra


F = {
    "121": mc(
        "Entre 2014 e 2016, a África teve uma epidemia de **ebola**: incubação de até 21 dias e letalidade de até **90%**. O vírus da **dengue** também pode causar febre hemorrágica, mas tem incubação menor (até 10 dias) e letalidade **abaixo de 1%**.\n\nA pergunta: aplicando princípios de evolução às relações patógeno-hospedeiro, qual vírus infecta humanos há mais tempo?",
        "Para um parasita, matar o hospedeiro rápido é **ruim**: ele perde a \"casa\" e tem menos chance de se espalhar. Ao longo de muitas gerações (**coevolução**), tendem a ser favorecidas variantes do patógeno que deixam o hospedeiro vivo por mais tempo, e hospedeiros mais resistentes.\n\nPor isso, **baixa letalidade** costuma indicar uma relação **antiga** e bem ajustada. A dengue (letalidade < 1%) seria a mais antiga em humanos; o ebola, tão letal, indicaria um contato mais recente. Resposta **E**.",
        {"A": "O período de incubação não é o indicador usado no raciocínio de coevolução; e a conclusão (ebola mais antigo) contraria o princípio de que a relação antiga tende a ser menos letal.",
         "B": "Acerta o vírus (dengue), mas pela razão errada: o critério evolutivo é a **letalidade**, não o tempo de incubação.",
         "C": "Matar o hospedeiro não é \"eficiência\" para o parasita: reduz a transmissão. Alta letalidade sugere relação **recente**.",
         "D": "O local onde os surtos acontecem não diz há quanto tempo o vírus infecta humanos; a origem africana da humanidade não tem relação com isso."},
        "Coevolução parasita-hospedeiro: relação **antiga** tende a ser **menos letal**. Parasita bem-sucedido é o que se espalha, não o que mata.",
        [rec("desc121", "correta", "Descomplica"), rec("ag121", "analise", "Projeto Agatha"), rec("profez121", "C", "Profez")],
        [cl(BIO, "Origem e evolução da vida", "Teoria sintética da evolução", "Coevolução patógeno-hospedeiro e virulência"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Dengue e ebola: incubação e letalidade")],
        "**Objetivo:** aplicar a ideia de coevolução para inferir a antiguidade de uma relação parasita-hospedeiro.\n\n**O que facilita:** o texto dá a letalidade das duas doenças.\n\n**O que dificulta:** a intuição de que o vírus \"mais forte\" é o \"mais evoluído\" leva a C; B acerta o vírus, mas usa o critério errado.\n\n**Dados do INEP:** H16 (compreender o papel da evolução na produção de padrões e processos biológicos); difícil.",
        "Discuta o caso da mixomatose na Austrália: o vírus introduzido para controlar coelhos ficou menos letal com o tempo, e os coelhos mais resistentes. Use-o como exemplo concreto de coevolução.",
        "O ebola teve novos surtos na África Central depois de 2016, e há vacinas aprovadas; já a dengue bate recordes de casos no Brasil, com letalidade baixa mas grande número de óbitos pelo volume de infectados.",
        recp("desc121", "ag121", "profez121", "dengue"),
        fontes(121)),
    "122": mc(
        "A figura mostra uma estação individual de tratamento de esgoto de uma casa, em seis etapas: (1) caixa de gordura; (2) caixa de passagem, que junta todo o esgoto; (3) **tanque séptico**, onde o esgoto \"deve ficar em repouso por um período relativamente maior que nas outras etapas\"; (4) caixa de inspeção; (5) filtro biológico, com bactérias que consomem matéria orgânica; (6) cisternas, onde se aplica cloro.\n\nA pergunta: em qual etapa o lodo decanta e é separado?",
        "**Decantação** é a separação de sólidos que afundam pela ação da gravidade quando o líquido fica **parado**. A etapa em que o esgoto fica em **repouso por mais tempo** é o **tanque séptico (3)**: ali o lodo se acumula no fundo. Resposta **C**.",
        {"A": "A caixa de gordura retém principalmente a **gordura**, que é menos densa e **flutua**; não é o lugar de acúmulo do lodo.",
         "B": "A caixa de passagem só reúne o esgoto que vem de banheiros e lavanderia; o fluxo é contínuo, sem tempo de repouso.",
         "D": "A caixa de inspeção (etapa 4) nem está entre as alternativas; ela só facilita a distribuição dos efluentes.",
         "E": "Na cisterna (6) ocorre a desinfecção com cloro, depois que o lodo já foi separado."},
        "Decantação exige **repouso**: procure a etapa em que o líquido fica parado por mais tempo.",
        [rec("desc122", "correta", "Descomplica"), rec("profez122", "analise", "Profez")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Decantação do lodo em tanque séptico"),
         cl(BIO, "Ecologia e ciências ambientais", "Noções de saneamento básico", "Tratamento individual de esgoto residencial")],
        "**Objetivo:** reconhecer a decantação numa etapa de tratamento de esgoto.\n\n**O que facilita:** o próprio texto da etapa 3 fala em repouso prolongado.\n\n**O que dificulta:** pouco; a caixa de gordura (A) pode atrair quem acha que \"reter detritos\" é decantar.\n\n**Dados do INEP:** H8 (identificar etapas de obtenção, transformação, utilização ou reciclagem de recursos naturais); fácil.",
        "Misture terra e água num pote transparente, agite e deixe em repouso: em poucos minutos o \"lodo\" se deposita. Compare com a gordura (óleo), que sobe. Depois associe cada etapa da figura a um processo físico, químico ou biológico.",
        "Fossas sépticas e estações individuais ainda atendem grande parte das casas sem rede de esgoto no Brasil; o Marco Legal do Saneamento fixou metas de universalização até 2033.",
        recp("desc122", "profez122", "marco_saneamento"),
        fontes(122)),
    "123": mc(
        "Na **estaquia**, um pedaço da planta (a estaca, geralmente um trecho do caule) é posto no solo para gerar uma nova planta. Em roseiras, aplica-se **auxina** na parte de baixo do caule para que a propagação dê certo.\n\nA pergunta: para que serve a auxina nesse método?",
        "A estaca é só um pedaço de caule: para sobreviver, ela precisa **formar raízes**. Raízes que nascem fora do lugar habitual (do caule, por exemplo) se chamam **raízes adventícias**.\n\nA auxina, em concentração adequada, estimula as células da base do caule a se diferenciarem e formarem essas raízes. É por isso que viveiros usam \"hormônio de enraizamento\". Resposta **D**.",
        {"A": "A floração é controlada sobretudo pelo fotoperíodo e por outros hormônios; a auxina na base da estaca não tem esse papel.",
         "B": "A auxina produzida no ápice do caule **inibe** as gemas laterais (dominância apical); ela não é usada para produzir gemas.",
         "C": "O tamanho das folhas não é o objetivo; sem raízes a estaca nem sobrevive.",
         "E": "Compostos energéticos vêm da fotossíntese; a auxina é um sinal hormonal, não fonte de energia."},
        "Estaca precisa de **raiz**. Auxina na base do caule = **enraizamento** (raízes adventícias).",
        [rec("desc123", "correta", "Descomplica"), rec("ag123", "analise", "Projeto Agatha"), rec("profez123", "B", "Profez")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Auxinas e formação de raízes adventícias na estaquia"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Propagação vegetativa na floricultura")],
        "**Objetivo:** relacionar o hormônio auxina ao enraizamento.\n\n**O que facilita:** o texto diz que a auxina é aplicada na porção **inferior** do caule.\n\n**O que dificulta:** é preciso conhecer o termo \"raiz adventícia\"; B atrai quem lembra que a auxina mexe com gemas laterais.\n\n**Dados do INEP:** H29 (interpretar experimentos ou técnicas que utilizam seres vivos); difícil.",
        "Faça estacas de coleus, manjericão ou roseira em água: metade com um pouco de \"hormônio de enraizamento\" comercial (ou água de salgueiro), metade sem. Compare a formação de raízes em duas semanas.",
        "A estaquia é a base da produção comercial de mudas de rosas, de eucalipto clonal e de várias frutíferas; garante plantas idênticas à planta-mãe.",
        recp("desc123", "ag123", "profez123"),
        fontes(123)),
    "124": mc(
        "Um quadro compara cinco tipos de **células de combustível a hidrogênio**:\n- AFC: 90–100 °C; KOH aquoso (meio básico)\n- MSFC: 600–1 000 °C; carbonatos fundidos\n- **PEM: 60–100 °C; ácido poliperfluorossulfônico sólido (membrana polimérica); meio ácido**\n- PAFC: 175–200 °C; ácido fosfórico líquido\n- SOFC: 600–1 000 °C; óxido de zircônio sólido\n\nPara veículos, são melhores as que operam a **baixa temperatura**, com **membrana de eletrólito polimérico** e em **meio ácido**.\n\nA pergunta: qual tecnologia é mais adequada?",
        "Basta cruzar os três critérios com o quadro:\n- Baixa temperatura: AFC (90–100) e **PEM (60–100)**.\n- Membrana de **polímero**: só a **PEM** (ácido poliperfluorossulfônico sólido, um polímero).\n- Meio **ácido**: a PEM produz H⁺ no ânodo (H₂ → 2 H⁺ + 2 e⁻).\n\nResposta **C** (PEM).",
        {"A": "A AFC opera em baixa temperatura, mas o eletrólito é KOH aquoso: meio **básico** e sem membrana polimérica.",
         "B": "A MSFC opera a 600–1 000 °C e usa carbonatos fundidos: temperatura alta demais para um carro.",
         "D": "A PAFC é ácida, mas usa ácido fosfórico **líquido** e opera a 175–200 °C.",
         "E": "A SOFC usa óxido sólido e opera a 600–1 000 °C."},
        "Quando o texto dá vários critérios, elimine as alternativas **um critério de cada vez**.",
        [rec("desc124", "correta", "Descomplica"), rec("mme_celula", "analise", "Ministério de Minas e Energia")],
        [cl(QUI, "Transformações Químicas e Energia", "Pilha", "Células de combustível a hidrogênio (PEM)"),
         cl(QUI, "Energias Químicas no Cotidiano", "Impactos ambientais de combustíveis fosseis", "Hidrogênio como alternativa no transporte")],
        "**Objetivo:** ler um quadro técnico e aplicar critérios dados no texto.\n\n**O que facilita:** os critérios estão explícitos; não é preciso conhecimento prévio sobre células de combustível.\n\n**O que dificulta:** o quadro é denso e a AFC também opera em baixa temperatura.\n\n**Dados do INEP:** H2 (associar a solução de problemas de comunicação, transporte, saúde ou outro com o correspondente desenvolvimento científico e tecnológico); fácil.",
        "Monte com a turma uma tabela de eliminação (critério × célula, com ✓ e ✗). Depois compare célula de combustível, bateria e motor a combustão: o que cada uma converte em quê e o que sai do escapamento.",
        "Ônibus e carros a hidrogênio com células PEM já circulam em alguns países; o Brasil discute o hidrogênio verde (produzido com energia renovável) como aposta para a transição energética.",
        recp("desc124", "mme_celula"),
        fontes(124)),
    "125": mc(
        "Na tirinha, Calvin e Haroldo comentam o calor, e Haroldo diz que o que o incomoda mesmo é a **umidade**. Considere que o ambiente está **mais frio** que o corpo dos personagens.\n\nA pergunta: por que a umidade causa incômodo?",
        "O corpo perde calor de várias formas, e uma das mais importantes no calor é a **evaporação do suor**: ao evaporar, a água retira energia (calor latente) da pele.\n\nQuando o ar já está **cheio de vapor-d'água** (alta umidade relativa), a evaporação fica mais lenta. O suor escorre sem evaporar, o corpo perde menos calor e a sensação é de abafamento. Resposta **B**.",
        {"A": "A temperatura do vapor é a mesma do ar; o problema não é o vapor estar \"quente\", e sim o ar estar perto da saturação.",
         "C": "A umidade não faz o corpo absorver mais radiação de forma significativa; o efeito principal é na evaporação.",
         "D": "O ar úmido não fica pior condutor de calor; a diferença relevante está na evaporação do suor.",
         "E": "Com o ambiente mais frio que o corpo, não há condensação na pele (a pele está mais quente). Condensação acontece em superfícies frias."},
        "Suar só refresca quando o suor **evapora**. Ar úmido = evaporação lenta = sensação de calor.",
        [rec("desc125", "correta", "Descomplica"), rec("ass125", "analise", "Plataforma Assaad"), rec("agatha_termodin", "dica", "Projeto Agatha")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Mudanças de estado físico e calor latente de transformação", "Evaporação do suor e umidade relativa do ar"),
         cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Termorregulação pela transpiração")],
        "**Objetivo:** explicar a sensação térmica em dias úmidos pela evaporação.\n\n**O que facilita:** é uma experiência cotidiana.\n\n**O que dificulta:** as alternativas usam termos físicos (condução, radiação, condensação) que parecem plausíveis. A informação de que o ambiente está mais frio que o corpo elimina a condensação (E).\n\n**Dados do INEP:** H21 (utilizar leis físicas e/ou químicas para interpretar processos naturais ou tecnológicos); difícil.",
        "Use dois termômetros, um com a ponta enrolada em algodão molhado (psicrômetro caseiro): a diferença entre eles mostra o resfriamento por evaporação. Repita perto de uma chaleira fervendo (ar úmido) e veja a diferença diminuir.",
        "Índices de calor usados em alertas meteorológicos combinam temperatura e umidade justamente porque a umidade alta reduz o resfriamento do corpo; ondas de calor úmido são perigosas para idosos e trabalhadores ao ar livre.",
        recp("desc125", "ass125", "agatha_termodin"),
        fontes(125, "https://plataformaassaad.com.br/questao-125-caderno-azul-do-enem-2021-dia-2/")),
    "126": mc(
        "Um garoto quer acender **três lâmpadas (verde, vermelha e azul), uma de cada vez**, com uma bateria e **dois interruptores de três pontos** (A, B, C): quando o interruptor fecha AB, abre BC, e vice-versa. Os cinco circuitos das alternativas usam os dois interruptores de maneiras diferentes.\n\nA pergunta: qual circuito faz o que ele quer?",
        "O ponto **B** de cada interruptor é o \"comum\": a corrente entra por B e sai por A **ou** por C. Para uma lâmpada de cada vez, os interruptores devem formar uma **árvore de escolhas**:\n\n- Bateria → B do interruptor 1.\n- Interruptor 1 em AB → acende a **verde**.\n- Interruptor 1 em BC → leva a corrente ao **B do interruptor 2**.\n- Interruptor 2 em AB → **vermelha**; em BC → **azul**.\n\nAssim, sempre há **um único caminho fechado**, por uma única lâmpada. É o circuito **D**.",
        {"A": "O C do interruptor 1 está ligado ao **A** do interruptor 2, que também vai direto à vermelha. Com o interruptor 1 em BC, a vermelha acende, e se o interruptor 2 estiver em AB a azul acende junto.",
         "B": "Os pontos C dos dois interruptores estão ligados entre si. Com o interruptor 1 em BC, só se acende a azul (interruptor 2 em BC); com o interruptor 2 em AB, a corrente não chega a ele. A vermelha nunca acende sozinha.",
         "C": "Os dois pontos B estão ligados à bateria, e a azul está ligada direto a essa linha: ela fica **sempre acesa**, e a verde e a vermelha podem acender ao mesmo tempo.",
         "E": "Os pontos A dos dois interruptores estão ligados e levam à verde e à vermelha: com o interruptor 1 em AB, as duas acendem **juntas**."},
        "Interruptor de três pontos = chave que escolhe **um de dois caminhos**. Encadeie as chaves para que cada combinação feche só um caminho.",
        [rec("desc126", "correta", "Descomplica"), rec("agatha_eletrodin", "dica", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Interruptores de três vias (paralelo/three-way) comandando lâmpadas"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Representação gráfica de circuitos", "Leitura de esquemas com chaves")],
        "**Objetivo:** analisar caminhos de corrente em circuitos com chaves.\n\n**O que facilita:** basta testar as quatro combinações de posições das chaves em cada circuito.\n\n**O que dificulta:** é trabalhoso; são 5 circuitos × 4 combinações, e fios cruzados confundem a leitura.\n\n**Dados do INEP:** H5 (dimensionar circuitos ou dispositivos elétricos de uso cotidiano); difícil.\n\n(Resolução conferida pela imagem da questão, analisando caminho a caminho; o Descomplica confirma o gabarito D.)",
        "Monte o circuito com pilhas, LEDs e chaves de três terminais (ou simule no PhET \"Kit de construção de circuitos\"). Peça que os alunos preencham uma tabela verdade: posição da chave 1, posição da chave 2, lâmpada acesa.",
        "O interruptor de três vias (\"paralelo\") é o mesmo usado em escadas e corredores, para acender e apagar uma lâmpada de dois lugares diferentes.",
        recp("desc126", "agatha_eletrodin"),
        fontes(126)),
    "127": mc(
        "Um estudo mostrou que a **extinção das preguiças-gigantes**, que comiam frutos e sementes, afetou a vegetação do Pantanal: as plantas não desapareceram, mas ficaram **menos abundantes** e em **áreas mais restritas**.\n\nA pergunta: por que isso aconteceu?",
        "Animais que comem frutos engolem as sementes e as eliminam nas fezes **longe da planta-mãe**: são **dispersores de sementes**. Animais grandes como as preguiças-gigantes levavam sementes grandes a longas distâncias.\n\nCom a extinção desses dispersores, as sementes passaram a cair perto da planta-mãe, e as plantas deixaram de colonizar novas áreas. Resposta **C**: redução dos fatores de disseminação das sementes.",
        {"A": "As preguiças comiam frutos, não polinizavam flores; não há motivo para a produção de flores diminuir.",
         "B": "O tamanho das plantas não depende de quem come seus frutos.",
         "D": "O número de sementes em cada fruto é característica da planta; não muda com a extinção de um animal.",
         "E": "Os ambientes continuaram existindo; o que faltou foi quem levasse as sementes até eles."},
        "Animal que come **fruto** costuma ser **dispersor de sementes**. Sumiu o dispersor, a planta fica restrita a onde já estava.",
        [rec("desc127", "correta", "Descomplica"), rec("ag127", "analise", "Projeto Agatha"), rec("wwf_pantanal", "dica", "WWF-Brasil")],
        [cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Dispersão de sementes pela megafauna (zoocoria)"),
         cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Efeitos da extinção da megafauna sobre a flora do Pantanal")],
        "**Objetivo:** reconhecer a dispersão de sementes como interação ecológica.\n\n**O que facilita:** o texto diz que a dieta era de frutos e sementes.\n\n**O que dificulta:** quase nada; pelos dados do INEP, foi a segunda questão mais fácil de Ciências da Natureza nesta prova (nota 475).\n\n**Dados do INEP:** H16 (compreender o papel da evolução na produção de padrões e processos biológicos); facílima.",
        "Pergunte que animais atuais dispersam sementes no Brasil (antas, macacos, aves, morcegos) e o que aconteceria se fossem caçados até sumir. Relacione com o conceito de \"florestas vazias\".",
        "Pesquisadores relacionam a perda de grandes animais dispersores (como a anta e o muriqui) à redução de árvores de sementes grandes na Mata Atlântica, efeito parecido ao das preguiças-gigantes.",
        recp("desc127", "ag127", "wwf_pantanal"),
        fontes(127)),
    "128": mc(
        "Depois de rodar **110 km**, um motorista quer recarregar o carro elétrico, que faz **5,0 km/kWh**. O carregador ideal opera a **220 V** com corrente de **20 A**.\n\nA pergunta: quantas horas leva a recarga da energia gasta?",
        "**1. Energia gasta:** 110 km ÷ 5,0 km/kWh = **22 kWh**.\n\n**2. Potência do carregador:** P = U·i = 220 × 20 = 4 400 W = **4,4 kW**.\n\n**3. Tempo:** t = E ÷ P = 22 ÷ 4,4 = **5,0 h**. Resposta **D**.",
        {"A": "0,005 sai de dividir 22 kWh por 4 400 **sem converter W em kW**: 22 ÷ 4 400 = 0,005.",
         "B": "0,125 aparece ao **multiplicar** distância por desempenho (110 × 5 = 550) e dividir por 4 400 W sem converter unidades. Erro duplo.",
         "C": "2,5 aparece ao multiplicar 110 × 5 = 550 e dividir só pela tensão (550 ÷ 220), esquecendo a corrente.",
         "E": "8,0 é a conta invertida 4 400 ÷ 550 (potência em W dividida por 110 × 5); não tem sentido físico."},
        "Energia (kWh) = distância ÷ desempenho. Potência (kW) = V × A ÷ 1 000. Tempo (h) = energia ÷ potência.",
        [rec("desc128", "correta", "Descomplica"), rec("ass128", "analise", "Plataforma Assaad"), rec("obj21", "dica", "Curso Objetivo")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Tempo de recarga de carro elétrico: E = P·t"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "P = U·i")],
        "**Objetivo:** encadear consumo, potência elétrica e tempo.\n\n**O que facilita:** os números dão contas exatas.\n\n**O que dificulta:** a unidade kWh e a conversão W → kW; esquecer a conversão dá 0,005 (A, conferido).\n\n**Dados do INEP:** H23 (avaliar possibilidades de geração, uso ou transformação de energia); difícil.",
        "Calcule com os alunos quanto custaria a recarga (22 kWh × tarifa local) e compare com a gasolina para os mesmos 110 km. Depois veja quanto tempo levaria numa tomada comum de 127 V e 10 A.",
        "A frota de carros elétricos cresce no Brasil e a rede de carregadores rápidos (que operam com dezenas de kW) é o principal gargalo; em casa, a recarga leva várias horas, como mostra a questão.",
        recp("desc128", "ass128", "obj21"),
        fontes(128, "https://plataformaassaad.com.br/questao-128-caderno-azul-do-enem-2021-dia-2/", OBJ)),
    "129": mc(
        "Nas angiospermas, além da fecundação da oosfera (que forma o embrião), há uma **segunda fecundação** que forma um **tecido triploide** (3n).\n\nA pergunta: por que essa segunda fecundação foi importante na evolução?",
        "Na **dupla fecundação**, um núcleo espermático fecunda a oosfera (→ zigoto 2n, o embrião) e o outro se une aos dois núcleos polares (→ tecido **3n**). Esse tecido triploide é o **endosperma** (albúmen), que acumula **reservas nutritivas** (amido, proteínas, óleos) usadas pelo embrião na germinação.\n\nResposta **B**: reserva para o embrião.",
        {"A": "O fruto se forma a partir do **ovário** da flor, não do endosperma; o endosperma está dentro da semente.",
         "C": "O revestimento da semente (tegumento) vem das paredes do óvulo, que são tecido materno (2n).",
         "D": "O megagametófito (saco embrionário) existe antes da fecundação; o endosperma não serve para protegê-lo.",
         "E": "Os tecidos de condução (xilema e floema) da planta jovem se formam a partir do próprio embrião."},
        "Dupla fecundação: um núcleo forma o **embrião (2n)**; o outro forma o **endosperma (3n)**, a \"marmita\" do embrião.",
        [rec("desc129", "correta", "Descomplica"), rec("obj21", "analise", "Curso Objetivo"), rec("pe_dupla", "dica", "Prepara Enem")],
        [cl(BIO, "Identidade dos seres vivos", "Tipos de ciclo de vida", "Dupla fecundação e endosperma triploide nas angiospermas"),
         cl(BIO, "Identidade dos seres vivos", "Sistemática e as grandes linhas da evolução dos seres vivos", "Novidades evolutivas das angiospermas")],
        "**Objetivo:** reconhecer a função do endosperma.\n\n**O que facilita:** é conteúdo clássico de botânica.\n\n**O que dificulta:** A (fruto) atrai quem associa angiosperma a fruto e confunde as estruturas.\n\n**Dados do INEP:** H16 (compreender o papel da evolução na produção de padrões e processos biológicos); difícil.",
        "Abra um grão de milho ou de feijão germinando e mostre o embrião e a reserva (endosperma no milho, cotilédones no feijão). Use a pipoca: o que estoura é o endosperma rico em amido.",
        "Boa parte das calorias que a humanidade consome vem de endosperma: arroz, trigo e milho são basicamente esse tecido triploide.",
        recp("desc129", "pe_dupla", "infoescola_angio"),
        fontes(129, OBJ)),
    "130": mc(
        "A indústria usa ésteres como flavorizantes. O quadro traz cinco:\n- Benzoato de metila, C₆H₅CO₂CH₃: kiwi\n- **Acetato de isoamila**, CH₃CO₂(CH₂)₂CH(CH₃)₂: **banana**\n- Acetato de benzila, CH₃CO₂CH₂C₆H₅: pêssego\n- Propanoato de isobutila, CH₃CH₂CO₂CH₂CH(CH₃)₂: rum\n- Antranilato de metila, C₆H₄NH₂CO₂CH₃: uva\n\nA pergunta: qual aroma é de um éster **derivado do ácido etanoico** (acético) e com **cadeia saturada**?",
        "**1. Derivado do ácido etanoico:** os ésteres desse ácido se chamam **acetatos** (parte CH₃CO₂–). Restam o acetato de isoamila e o acetato de benzila.\n\n**2. Cadeia saturada:** só ligações simples entre carbonos. O acetato de benzila tem um **anel aromático** (C₆H₅), que conta como insaturado. O acetato de isoamila tem só carbonos com ligações simples.\n\nResposta **B** (banana).",
        {"A": "O benzoato de metila deriva do **ácido benzoico** e tem anel aromático (insaturado).",
         "C": "O acetato de benzila deriva do ácido etanoico, mas o anel benzênico torna a cadeia **insaturada**.",
         "D": "O propanoato de isobutila tem cadeia saturada, mas deriva do ácido **propanoico**, não do etanoico.",
         "E": "O antranilato de metila deriva do ácido antranílico (aromático, com grupo amino); não é acetato e tem anel insaturado."},
        "\"Acetato de...\" = éster do ácido **etanoico** (acético). Anel benzênico = cadeia **insaturada**.",
        [rec("desc130", "correta", "Descomplica"), rec("agatha_esteres", "analise", "Projeto Agatha")],
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos oxigenados", "Ésteres flavorizantes: nomenclatura e origem do ácido"),
         cl(QUI, "Compostos de Carbono", "Características gerais dos compostos orgânicos", "Classificação de cadeias: saturada, insaturada, aromática"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química nos alimentos", "Aromatizantes artificiais")],
        "**Objetivo:** aplicar nomenclatura de ésteres e classificação de cadeias.\n\n**O que facilita:** o nome \"acetato\" aponta direto o ácido de origem.\n\n**O que dificulta:** lembrar que anel aromático é insaturação (C) e notar que o propanoato (D) também é saturado, mas vem de outro ácido.\n\n**Dados do INEP:** H24 (utilizar códigos e nomenclatura da química); difícil.",
        "Faça a turma \"desmontar\" cada éster em ácido + álcool no quadro. Se possível, mostre (só para cheirar, com cuidado) essências artificiais de banana e compare com a fruta.",
        "Aromatizantes idênticos aos naturais, como o acetato de isoamila, aparecem em balas, refrigerantes e sorvetes; a rotulagem de alimentos deve informar o uso de aromatizantes.",
        recp("desc130", "agatha_esteres"),
        fontes(130)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2019, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 56 a 65."""
from base import cl, mc, salvar
from r2019reg_D1_fontes import PROVA, com_fonte, fontes, inep, recs, recsp, registrar

registrar()
GEO, HIS, SOC, FIL = "Geografia", "História", "Sociologia", "Filosofia"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"

F = {
    "56": mc(
        "Texto de Sarti e Hiratuka: a reestruturação global da indústria, comandada pelas estratégias dos grandes grupos **transnacionais**, deslocou o processo produtivo (até fábricas inteiras) e redirecionou fluxos de produção e investimento. Mas o aumento da participação dos países em desenvolvimento no produto global foi **assimétrico**: o Leste Asiático cresceu muito mais que a América Latina entre 1980 e 2000.\n\nA pergunta: a dinâmica descrita expõe a complementaridade entre dispersão espacial e o quê?",
        "As fábricas se **espalham** pelo mundo, mas o comando, os lucros e os ganhos ficam **concentrados**: nas sedes das transnacionais e em poucas regiões (o Leste Asiático). Dispersão da produção e **concentração econômica** andam juntas. Resposta **D**.",
        {"A": "Os países que recebem fábricas não ganham autonomia tecnológica; a tecnologia segue controlada pelas transnacionais.",
         "B": "O texto não fala de falta de produtos.",
         "C": "Quem decide são os grupos transnacionais, não governos locais; não há descentralização política.",
         "E": "O texto destaca a assimetria; os lucros não são compartilhados igualmente."},
        "\"Assimétrico\" e \"grandes grupos transnacionais\" = poucos ganham muito. A produção se espalha, o poder se concentra.",
        recs(56),
        [cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Dispersão industrial e concentração econômica nas cadeias globais de valor"),
         cl(GEO, EST, "Diferentes formas de organização da produção", "Transnacionais e deslocamento de plantas industriais")],
        "**Objetivo:** entender a lógica espacial da indústria globalizada.\n\n**O que facilita:** a palavra \"assimétrica\" no texto.\n\n**O que dificulta:** C e E soam como consequências positivas de espalhar fábricas."
        + inep(56),
        "Peça que a turma investigue onde são projetados, fabricados e montados os componentes de um celular, e onde fica a sede da empresa.",
        "A disputa entre EUA e China por semicondutores e a volta de fábricas para países ricos (*reshoring*) mostram que a geografia industrial segue em mudança.",
        recsp(56),
        fontes(56)),
    "57": mc(
        "Mapa \"Regiões áridas e semiáridas do mundo\": os desertos se concentram perto dos trópicos (cerca de 30° N e 30° S). No Hemisfério Sul aparecem no oeste da América do Sul (Atacama), no sudoeste da África (Namíbia/Kalahari) e na Austrália; na faixa correspondente do Brasil (Centro-Sul), não há deserto.\n\nA pergunta: por que a sequência latitudinal de desertos se interrompe no Brasil?",
        "A umidade da **Floresta Amazônica** (evapotranspiração) é levada pelos ventos (os chamados \"rios voadores\") para o Centro-Oeste, o Sudeste e o Sul, alimentando chuvas. Somam-se a isso as massas de ar úmidas vindas do Atlântico. Resposta **C**.",
        {"A": "Superfícies muito refletoras (como areia clara) caracterizam desertos; não explicam sua ausência.",
         "B": "Altas pressões dificultam chuvas e **favorecem** desertos (é o que ocorre nos trópicos).",
         "D": "Correntes marinhas frias **criam** desertos costeiros (Atacama, Namíbia); a costa brasileira tem correntes quentes.",
         "E": "Massas continentais existem no Brasil (a Equatorial continental, por exemplo, é úmida); não é a ausência delas que impede o deserto."},
        "Pense nos \"rios voadores\": umidade que sai da Amazônia e chove no Centro-Sul.",
        recs(57),
        [cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Faixas de desertos tropicais e a exceção brasileira"),
         cl(GEO, NAT, "Os grandes domínios da vegetação no Brasil e no mundo", "Floresta Amazônica e transporte de umidade (rios voadores)")],
        "**Objetivo:** explicar uma anomalia na distribuição dos desertos.\n\n**O que facilita:** o mapa mostra a lacuna no Brasil.\n\n**O que dificulta:** B e D descrevem fatores que **formam** desertos, o que confunde quem não lê a pergunta com cuidado."
        + inep(57),
        "Mostre imagens do projeto Rios Voadores e peça que a turma desenhe o caminho da umidade da Amazônia até a sua cidade.",
        "Pesquisadores alertam que o desmatamento da Amazônia pode reduzir as chuvas no Centro-Sul, afetando agricultura e reservatórios.",
        recsp(57),
        fontes(57)),
    "58": mc(
        "Texto de Agostinho (*O livre-arbítrio*): não se deve supor que Deus deu a vontade livre ao homem para que ele pecasse; ela foi dada para que pudesse \"viver e agir corretamente\". Por isso, quem a usa para pecar recebe punição. Se a vontade livre tivesse sido dada também para pecar, seria injusto punir quem a usasse para esse fim.\n\nA pergunta: para Agostinho, a punição divina tem como fundamento o quê?",
        "A vontade livre é um dom para o bem. Quem peca **usa mal** essa liberdade: falha em governar a si mesmo segundo o bem. A punição decorre dessa falha no uso da liberdade, isto é, da **insuficiência da autonomia moral**. Resposta **B**.",
        {"A": "O texto não fala de celibato.",
         "C": "O texto não trata de desapego aos bens.",
         "D": "O texto não menciona práticas de sacrifício.",
         "E": "O texto não cita o Velho Testamento; o fundamento da punição é o mau uso da vontade livre."},
        "O texto inteiro gira em torno da **vontade livre** e de seu uso. Procure a alternativa que fala de liberdade/autonomia.",
        recs(58),
        [cl(FIL, FILC, "Filosofia medieval", "Livre-arbítrio e pecado em Agostinho de Hipona"),
         cl(FIL, FILC, "Ética e moral", "Responsabilidade moral e punição")],
        "**Objetivo:** identificar o fundamento da punição divina no argumento de Agostinho.\n\n**O que facilita:** A, C, D e E trazem temas que não aparecem no texto.\n\n**O que dificulta:** a expressão \"insuficiência da autonomia moral\" é abstrata; o aluno precisa ligá-la ao mau uso da vontade livre."
        + inep(58),
        "Proponha o dilema: se alguém recebe uma ferramenta para construir e a usa para destruir, a culpa é de quem deu a ferramenta? Ligue ao argumento de Agostinho.",
        "Debates sobre responsabilidade individual (por exemplo, no uso de tecnologias e redes) retomam a ideia de que liberdade implica responder pelo seu uso.",
        recsp(58),
        fontes(58)),
    "59": mc(
        "Imagem do site *Hypescience*: um mapa da **Pangeia** (o supercontinente que existiu há cerca de 200 milhões de anos) com as fronteiras dos países atuais desenhadas sobre ele, como se o mundo de hoje estivesse todo junto.\n\nA pergunta: essa divisão política seria possível caso o planeta fosse marcado pela estabilidade de quê?",
        "Os continentes se separaram porque as **placas tectônicas** se movem, impulsionadas por forças internas da Terra. Se a **estrutura geológica** fosse estável (sem tectonismo), a Pangeia não teria se fragmentado, e os países estariam todos num só bloco. Resposta **C**.",
        {"A": "O ciclo da água atua na superfície; não separa continentes.",
         "B": "A erosão desgasta o relevo, mas não move continentes.",
         "D": "A quantidade de chuva não tem relação com a deriva continental.",
         "E": "A pressão atmosférica afeta o clima, não a posição dos continentes."},
        "O que separa continentes? O movimento das placas, ou seja, a dinâmica da **estrutura geológica**.",
        recs(59),
        [cl(GEO, NAT, "Estrutura interna da terra", "Deriva continental, Pangeia e tectônica de placas"),
         cl(GEO, "Representação espacial", "Projeções cartográficas", "Mapa hipotético com fronteiras atuais sobre a Pangeia")],
        "**Objetivo:** relacionar a configuração dos continentes à tectônica de placas.\n\n**O que facilita:** só uma alternativa é geológica; as outras são climáticas ou superficiais.\n\n**O que dificulta:** é preciso reconhecer a Pangeia na imagem."
        + inep(59),
        "Recorte os continentes de um mapa e peça que a turma monte a Pangeia, observando o encaixe entre América do Sul e África.",
        "Terremotos recentes (Turquia e Síria em 2023, Mianmar em 2025) lembram que as placas continuam em movimento.",
        recsp(59),
        fontes(59)),
    "60": mc(
        "Texto de Le Goff e Schmitt: a cidade medieval é uma sociedade da abundância concentrada num pequeno espaço; lugar de produção e trocas (artesanato e comércio, economia monetária); centro de valores como o trabalho, o gosto pelo negócio e pelo dinheiro, o luxo e a beleza. É ainda um espaço \"**fechado com muralhas**, onde se penetra por portas [...] e que é guarnecido por torres\".\n\nA pergunta: o espaço descrito associa a ampliação das atividades urbanas a quê?",
        "Ao mesmo tempo em que a cidade se abre ao comércio e ao dinheiro, ela continua cercada por **muralhas, portas e torres**, herança da necessidade de defesa medieval. Resposta **E**.",
        {"A": "O texto não fala de emancipação em relação aos reis; muitas cidades, aliás, se aliaram à realeza.",
         "B": "A Igreja condenava a usura; o texto não fala em aceitação dessas práticas pelos religiosos.",
         "C": "As cidades dependiam dos alimentos do campo; o texto as descreve cercadas por regiões pouco povoadas, não autossuficientes.",
         "D": "As corporações de ofício eram típicas das cidades medievais; não foram superadas nesse período."},
        "A última frase do texto descreve muralhas, portas e torres: elementos de **proteção**.",
        recs(60),
        [cl(HIS, HISC, "Idade Média", "Renascimento urbano e comercial na Baixa Idade Média"),
         cl(HIS, EST, "Diferentes formas de organização da produção", "Artesanato, comércio e economia monetária nas cidades medievais")],
        "**Objetivo:** caracterizar a cidade medieval a partir de um texto historiográfico.\n\n**O que facilita:** as muralhas aparecem explicitamente no fim do texto.\n\n**O que dificulta:** A e D trazem temas do período (burgos, corporações) que exigem conhecimento para descartar."
        + inep(60),
        "Mostre plantas de cidades medievais (Carcassonne, Ávila) e peça que a turma localize muralhas, portas, praça do mercado e igreja.",
        "Centros históricos murados, como os de Ávila e Carcassonne, são patrimônio mundial da UNESCO e mostram como a defesa moldou as cidades.",
        recsp(60),
        fontes(60)),
    "61": mc(
        "O Texto I é a letra de \"O rio\" (Marisa Monte e outros): \"Ouve o barulho do rio, meu filho / Deixa esse som te embalar [...] Lembra do som dessas águas de lá / Faz desse rio a sua oração.\" O Texto II (P. V. Santana) diz que o atrativo do **ecoturismo** é conhecer a biodiversidade: observar baleias, nadar com golfinhos, ver jacarés no hábitat; \"a natureza é transformada em **espetáculo**\".\n\nA pergunta: que posturas em relação à natureza aparecem, respectivamente, nos textos?",
        "Na canção, o rio é fonte de calma, consolo e até oração: uma visão poética e **idealizada** da natureza. No texto sobre ecoturismo, a natureza vira espetáculo vendido aos turistas: **mercantilização**. Resposta **E**.",
        {"A": "A canção não explora a natureza; e o ecoturismo, no texto, não é romantização, e sim mercado.",
         "B": "A canção chega perto da sacralização (\"oração\"), mas o ecoturismo não é descrito como profanação; é comércio.",
         "C": "Nenhum dos textos trata de preservação ou degradação diretamente.",
         "D": "Não há ideia de segregar ou democratizar o acesso à natureza."},
        "Texto I = poesia, sentimento (natureza **idealizada**). Texto II = turismo, espetáculo (natureza **vendida**).",
        recs(61, "C"),
        [cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Natureza idealizada x natureza mercadoria (ecoturismo)"),
         cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Natureza transformada em espetáculo de consumo")],
        "**Objetivo:** comparar visões de natureza em dois textos.\n\n**O que facilita:** os textos são bem diferentes no tom.\n\n**O que dificulta:** C atrai quem associa ecoturismo a preservação."
        + inep(61),
        "Mostre anúncios de pacotes de ecoturismo e peça que a turma identifique palavras que transformam a natureza em produto.",
        "O turismo em áreas naturais (como Fernando de Noronha e Bonito) adota limites de visitantes e taxas, mostrando a tensão entre negócio e conservação.",
        recsp(61),
        fontes(61)),
    "62": mc(
        "Texto do livro *Cartografia social de terreiros no Rio de Janeiro*: a maior parte das agressões e manifestações discriminatórias contra **religiões de matrizes africanas** ocorre em locais públicos (57%); mais de 2/3 das agressões aconteceram na rua, em geral perto das casas de culto. O transporte público também é local de discriminação, sobretudo quando os fiéis estão paramentados (com roupas e adereços religiosos).\n\nA pergunta: por que essas práticas são incompatíveis com uma sociedade laica e democrática?",
        "Num Estado laico e democrático, todas as pessoas podem seguir (ou não seguir) a religião que quiserem e manifestá-la em público. Agredir alguém por estar com roupas de candomblé ou umbanda impede essa manifestação. As práticas **restringem a liberdade de credo**. Resposta **E**.",
        {"A": "Agressões não asseguram nada; elas **atacam** a diversidade cultural.",
         "B": "Discriminação não promove diversidade, ao contrário.",
         "C": "O problema não é teológico (de dogmas falsos ou verdadeiros), mas de direitos.",
         "D": "As agressões não estimulam rituais; reprimem as práticas religiosas."},
        "Laico = o Estado não tem religião oficial e garante a **liberdade de crença** de todos.",
        recs(62),
        [cl(SOC, SOCC, "Relações étnico-raciais", "Intolerância religiosa contra religiões de matriz africana"),
         cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Estado laico e liberdade de crença")],
        "**Objetivo:** relacionar intolerância religiosa à violação de direitos num Estado laico.\n\n**O que facilita:** A, B e D descrevem efeitos positivos, incompatíveis com agressões.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova."
        + com_fonte("pela leitura: agressões a quem está paramentado em público impedem a manifestação da fé, o que fere a liberdade de credo",
                    "por eliminação: A, B e D atribuem efeitos positivos às agressões e C desloca o problema para a teologia; só E aponta a violação de um direito", "E")
        + inep(62),
        "Leia com a turma o artigo 5º, inciso VI, da Constituição (\"é inviolável a liberdade de consciência e de crença\") e discuta casos de intolerância religiosa noticiados.",
        "Denúncias de intolerância religiosa no Disque 100 aumentaram nos últimos anos, e a maior parte atinge religiões de matriz africana; 21 de janeiro é o Dia Nacional de Combate à Intolerância Religiosa.",
        recsp(62),
        fontes(62)),
    "63": mc(
        "O Texto I (Perry Anderson) diz que a **centralização econômica, o protecionismo e a expansão ultramarina** engrandeceram o Estado, embora também beneficiassem a burguesia nascente (o **mercantilismo**). O Texto II (Adam Smith) diz que \"as interferências da legislação e das práticas **exclusivistas** restringem a operação benéfica da lei natural\" na economia (o **liberalismo**).\n\nA pergunta: as concepções associadas a cada texto se opõem, respectivamente, em quais práticas?",
        "O mercantilismo defendia **monopólios** concedidos pelo rei e controle estatal da economia (Texto I). Adam Smith critica justamente esses exclusivismos e defende a **livre concorrência** (Texto II). Resposta **B**.",
        {"A": "A primeira parte (pacto colonial) combina com o Texto I, mas Smith defende a livre-iniciativa, não a combate.",
         "C": "Smith não critica a livre navegação; ele critica as restrições ao comércio.",
         "D": "O mercantilismo **valorizava** o acúmulo de metais (metalismo); não o abandonava.",
         "E": "O mercantilismo **criava** tarifas alfandegárias (protecionismo); não as eliminava."},
        "Texto I = Estado forte na economia (mercantilismo: monopólio). Texto II = contra exclusivismos (liberalismo: concorrência).",
        recs(63),
        [cl(HIS, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Mercantilismo x liberalismo econômico de Adam Smith"),
         cl(HIS, HISC, "Idade Moderna", "Monopólios régios e protecionismo no Estado absolutista")],
        "**Objetivo:** contrapor mercantilismo e liberalismo econômico.\n\n**O que facilita:** o nome de Adam Smith é pista para o liberalismo.\n\n**O que dificulta:** cada alternativa tem duas partes; várias acertam uma e erram a outra (A, D, E)."
        + com_fonte("pela leitura dos textos: \"protecionismo\" e \"centralização\" (Texto I) apontam para monopólios régios, e a crítica às \"práticas exclusivistas\" (Texto II) aponta para a livre concorrência",
                    "testando as duas metades de cada alternativa: A falha na segunda (Smith não combate a livre-iniciativa), C na segunda, D e E na primeira (o mercantilismo valorizava metais e criava tarifas); só B acerta as duas", "B")
        + inep(63),
        "Monte com a turma um quadro com duas colunas (mercantilismo x liberalismo): papel do Estado, comércio, colônias, riqueza.",
        "Guerras tarifárias recentes entre grandes economias reacendem o debate entre protecionismo e livre comércio.",
        recsp(63),
        fontes(63)),
    "64": mc(
        "Texto de Silva e Martins narrando a **lenda** de Newton: ele cochilava sob uma macieira quando uma maçã caiu em sua cabeça. Supôs que um pássaro ou esquilo a derrubara, mas não havia nenhum por perto. Então pensou: \"Nenhuma força externa fez ela cair. **Deve haver alguma força subjacente** que causa a queda das coisas para a terra.\"\n\nA pergunta: em contraponto a uma interpretação idealizada (a ideia de uma descoberta repentina e genial), que dimensão fundamental da ciência moderna o texto aponta?",
        "No relato, Newton não recebe a resposta pronta: ele **levanta uma hipótese** (um animal derrubou a maçã), testa-a pela observação (não havia animais), descarta e **propõe outra** (uma força invisível atrai as coisas para a Terra). O texto destaca a **proposição de hipóteses**. Resposta **C**.",
        {"A": "Newton descarta uma suposição, mas a dimensão destacada é formular explicações; a falsificação como critério (Popper) não é o foco.",
         "B": "Newton **usa** a observação (olha para a árvore); não a nega.",
         "D": "Ele não apenas contempla a natureza; formula explicações sobre ela.",
         "E": "Não há generalização final de leis no trecho, só uma suposição sobre uma força."},
        "Note os verbos do texto: \"supôs\", \"pensou\", \"deve haver\". São formas de propor **hipóteses**.",
        recs(64),
        [cl(FIL, FILC, "Filosofia da ciência", "Hipóteses e método científico na história de Newton"),
         cl(FIL, FILC, "Filosofia moderna", "Revolução científica e crítica à visão idealizada da descoberta")],
        "**Objetivo:** reconhecer a formulação de hipóteses como parte do método científico.\n\n**O que facilita:** as suposições do personagem estão explícitas.\n\n**O que dificulta:** A e E usam termos da filosofia da ciência que podem confundir; mesmo assim, foi uma das questões mais fáceis da prova."
        + com_fonte("pela leitura: o texto mostra Newton supondo uma causa, testando-a pela observação e formulando outra (\"deve haver alguma força\")",
                    "por eliminação: B e D contradizem o texto (ele observa e raciocina), A e E descrevem etapas que não aparecem no trecho (refutação sistemática de teses e generalização de leis)", "C")
        + inep(64),
        "Proponha um mistério simples em sala (por exemplo, por que uma planta murchou) e peça que a turma levante hipóteses e diga como testaria cada uma.",
        "A divulgação científica tem combatido a imagem do \"gênio solitário\" e mostrado a ciência como processo coletivo de hipóteses, testes e revisões.",
        recsp(64),
        fontes(64)),
    "65": mc(
        "Texto de M. L. Aranha sobre **Maquiavel**: quando uma pessoa decide dizer a verdade arriscando a própria integridade, isso diz respeito só a ela. Mas, se for chefe de Estado, critérios pessoais não bastam, porque o prejuízo seria coletivo. Conforme as circunstâncias e os fins, \"pode-se decidir que o melhor para o bem comum seja **mentir**\".\n\nA pergunta: o texto aponta uma inovação da teoria política moderna expressa na distinção entre o quê?",
        "Maquiavel separa a moral **ideal** (o que se deve fazer como pessoa: dizer a verdade) da ação política **efetiva** (o que o governante precisa fazer, de fato, para preservar o Estado e o bem comum). É a distinção entre **idealidade e efetividade da moral**. Resposta **A**.",
        {"B": "O texto não trata de liberdade nula ou preservada.",
         "C": "Não se discute se o governante é legal ou legítimo.",
         "D": "O texto não discute se a verdade pode ser verificada; discute se convém dizê-la.",
         "E": "Não há discussão sobre conhecimento objetivo ou subjetivo."},
        "Maquiavel: a \"verdade efetiva das coisas\" na política é diferente do ideal moral pessoal.",
        recs(65),
        [cl(FIL, FILC, "Filosofia política", "Maquiavel: separação entre moral privada e ação política"),
         cl(FIL, FILC, "Filosofia moderna", "Realismo político e razão de Estado")],
        "**Objetivo:** identificar a inovação de Maquiavel na teoria política.\n\n**O que facilita:** o contraste entre o homem comum e o chefe de Estado.\n\n**O que dificulta:** as alternativas são pares abstratos; é preciso conhecer a ideia de \"verdade efetiva\"."
        + com_fonte("pelo conteúdo do texto: a mesma ação (mentir) é condenável como conduta pessoal ideal e aceitável na política efetiva, conforme as circunstâncias",
                    "pelo conhecimento de Maquiavel (*O príncipe*, cap. XV), que propõe tratar da \"verdade efetiva das coisas\" e não de repúblicas imaginadas; os pares das outras alternativas não aparecem no texto", "A")
        + inep(65),
        "Debata com a turma: um governante pode esconder informações da população numa crise para evitar pânico? Compare as respostas com a ideia de Maquiavel.",
        "Discussões sobre transparência pública, sigilo de documentos e desinformação política mostram a atualidade da tensão entre ética e política.",
        recsp(65),
        fontes(65)),
}

salvar(PROVA, F)

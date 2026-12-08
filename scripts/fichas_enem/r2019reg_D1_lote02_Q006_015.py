#!/usr/bin/env python3
"""ENEM 2019, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, salvar
from r2019reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
COES = "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto"
FUN = "Funções da linguagem e comunicação (complemento)"
PC = "Estudo das práticas corporais"
DIG = "Estudo dos gêneros digitais"
ARV = "Produção e recepção de textos artísticos"

F = {
    "6": mc(
        "Cartaz da campanha \"Palavras têm poder\", do Ministério Público de Pernambuco: \"Palavras informam, libertam, destroem preconceitos. Palavras desinformam, aprisionam e criam preconceitos. Liberdade de expressão. A escolha é sua. **A responsabilidade, também.**\" O texto diz que a liberdade de expressão é conquista inquestionável, mas \"traz responsabilidades\": publicar mensagens sensacionalistas, explorar imagens mórbidas, desrespeitar direitos humanos e estimular preconceito e violência são atos de desrespeito à lei. Pede que o leitor denuncie e traz um telefone 0800.\n\nA pergunta: qual é a função social dessa campanha?",
        "O eixo do cartaz é o par **liberdade / responsabilidade**: você tem o direito de se expressar, mas responde pelo que diz. A campanha quer **conscientizar a população de que direitos implicam deveres**. Resposta **B**.",
        {"A": "O Ministério Público assina a campanha, mas o objetivo não é promover a própria imagem; é educar o público.",
         "C": "\"Coibir\" é reprimir; um cartaz educativo não tem esse poder. Além disso, o foco é o cidadão comum que publica mensagens, não só os meios de comunicação.",
         "D": "A campanha não divulga políticas sociais; fala de uso responsável da palavra.",
         "E": "Não ensina uma \"forma correta\" de escrever nas redes; fala de responsabilidade pelo conteúdo."},
        "Procure a frase de efeito do cartaz: \"A escolha é sua. A responsabilidade, também.\" Liberdade (direito) + responsabilidade (dever).",
        recs(6, "C"),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Campanha institucional: liberdade de expressão com responsabilidade"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Cartaz de campanha de conscientização")],
        "**Objetivo:** identificar a função social de uma campanha institucional.\n\n**O que facilita:** o slogan resume a ideia.\n\n**O que dificulta:** C usa palavras do texto (direitos humanos) e D/E parecem plausíveis; é preciso enxergar o eixo direito/dever. Foi uma questão difícil, segundo os dados do INEP."
        + inep(6),
        "Mostre manchetes e postagens reais (sem identificar pessoas) e peça que a turma classifique: o que é liberdade de expressão e o que é discurso de ódio ou desinformação?",
        "O debate sobre desinformação, discurso de ódio e responsabilidade nas redes sociais segue intenso no Brasil, inclusive no STF e no Congresso.",
        recsp(6),
        fontes(6)),
    "7": mc(
        "Letra da canção \"Coração pede socorro\", composta para uma campanha de combate à violência contra a mulher. À primeira vista é uma canção de amor intenso: \"24 horas lado a lado\", \"um radar na pele\", \"coração batia acelerado\", \"esse amor deixou marcas no meu corpo\", \"só de pensar, eu grito, eu quase morro\".\n\nA pergunta: para conscientizar as mulheres sobre o limite entre amor e relacionamento abusivo, qual estratégia a letra usa?",
        "As expressões têm **duplo sentido**: \"24 horas lado a lado\" e \"radar na pele\" podem ser paixão ou **controle**; \"marcas no meu corpo\" pode ser lembrança ou **agressão**; \"eu grito, eu quase morro\" pode ser emoção ou **violência**. A letra obriga a ouvinte a perceber que atos de dominação e violência não são amor. Resposta **C**.",
        {"A": "A letra não mostra submissão que leva à morte; \"quase morro\" é justamente ambíguo.",
         "B": "O título fala em socorro, mas a letra não apela para que outras pessoas ouçam os pedidos da mulher.",
         "D": "Não há menção a denúncia nem a números da violência.",
         "E": "A letra não naturaliza a opressão; ela a expõe por meio da ambiguidade."},
        "Leia de novo cada verso pensando em **violência** em vez de paixão. Se faz sentido dos dois jeitos, é duplo sentido.",
        recs(7),
        [cl(LP, LIT, REP, "Duplo sentido em letra de canção sobre relacionamento abusivo"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Canção de campanha contra a violência doméstica")],
        "**Objetivo:** reconhecer a ambiguidade como estratégia argumentativa numa letra de canção.\n\n**O que facilita:** o enunciado já informa que a canção é de uma campanha contra a violência.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova."
        + inep(7),
        "Toque a canção e peça que a turma marque os versos de duplo sentido; depois discuta sinais de relacionamento abusivo (controle, ciúme excessivo, isolamento).",
        "A Lei Maria da Penha (Lei 11.340/2006) e o canal Ligue 180 seguem centrais no combate à violência contra a mulher; campanhas de conscientização são lançadas todo ano.",
        recsp(7),
        fontes(7)),
    "8": mc(
        "Carta de Tobias Gregson a Sherlock Holmes (de *Um estudo em vermelho*, de Conan Doyle): um corpo foi achado numa casa vazia. \"**Não houve** assalto\", o vigia \"**não conseguiu** encontrar algo que indicasse como ele morreu\", \"**não havia** marcas de sangue, **nem** feridas\", \"**não sabemos** como ele entrou\". Gregson pede a opinião de Holmes.\n\nA pergunta: considerando o objetivo da carta, para que serve a sequência de enunciados negativos?",
        "Gregson quer a ajuda de Holmes. As negativas **descartam** hipóteses óbvias (roubo, ferimento, sangramento) e mostram que o caso é um mistério. Ou seja, servem para **refutar possíveis causas da morte**, ajudando a investigação. Resposta **B**.",
        {"A": "Gregson faz o contrário: pede a Holmes que venha ajudar, ampliando a investigação.",
         "C": "O local (Jardim Lauriston) é informado numa frase afirmativa, não pelas negações.",
         "D": "A carta não caracteriza a personalidade de Holmes.",
         "E": "O vigia é quem encontrou o corpo; nada o coloca como suspeito."},
        "Liste as frases com \"não\": o que cada uma elimina? Todas tiram uma causa possível da morte.",
        recs(8, "A"),
        [cl(LP, ASP, COES, "Sequência de enunciados negativos para descartar hipóteses"),
         cl(LP, ARG, "organização e progressão textual", "Carta de pedido de ajuda em romance policial")],
        "**Objetivo:** identificar a função de um recurso linguístico (negação) no texto.\n\n**O que facilita:** o enunciado aponta o recurso e lembra o objetivo da carta.\n\n**O que dificulta:** muito pouco; questão facílima."
        + inep(8),
        "Peça que os alunos escrevam um pequeno relatório de \"cena do crime\" usando só frases negativas e vejam como isso já direciona a investigação.",
        "Séries e podcasts de investigação (*true crime*) usam a mesma técnica de eliminar hipóteses.",
        recsp(8),
        fontes(8)),
    "9": mc(
        "Texto de Mauro Betti sobre o **esporte telespetáculo**: a câmera de TV cria uma nova forma de consumir esporte, \"relativamente autônoma\" em relação à prática real, construída por enquadramento, edição e comentários. Valoriza a forma, propõe uma visão hegemônica (esforço máximo, vitória, dinheiro) e **fragmenta** o esporte: a socialização e a ludicidade do atleta somem da tela, enquanto cenas de violência são reprisadas no mundo todo.\n\nA pergunta: em que se fundamenta a reflexão do texto?",
        "Para Betti, o que chega ao espectador é uma versão editada: \"a experiência global do ser-atleta é modificada\". O público vê vitória, dinheiro e violência, mas não vê a convivência e o prazer do jogo. A reflexão se baseia na **distorção da experiência do ser-atleta para os espectadores**. Resposta **A**.",
        {"B": "Quem interpreta é a TV (\"interpretando para o espectador o que ele está vendo\"), não o espectador.",
         "C": "A tecnologia é citada como meio, mas a crítica é ao recorte que a mídia faz, não aos equipamentos.",
         "D": "O texto diz o contrário: a mídia impõe uma visão **restrita** e hegemônica do esporte.",
         "E": "O texto diz que a mídia **valoriza a forma em relação ao conteúdo**, não que os iguala."},
        "Procure a frase central: \"A experiência global do ser-atleta é modificada\". Modificar para quem assiste = distorcer.",
        recs(9, "D"),
        [cl(EF, PC, "o esporte", "Esporte telespetáculo e fragmentação do fenômeno esportivo pela mídia"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Texto acadêmico crítico sobre mídia e esporte")],
        "**Objetivo:** compreender a crítica à mediação do esporte pela televisão.\n\n**O que facilita:** a frase sobre o ser-atleta é explícita.\n\n**O que dificulta:** o vocabulário acadêmico (\"realidade textual relativamente autônoma\", \"hegemônica\"); E inverte uma ideia do texto."
        + inep(9),
        "Assista com a turma a um trecho de transmissão esportiva e anote: que imagens são repetidas? O que fica de fora (aquecimento, convivência, erros)?",
        "Os direitos de transmissão de grandes eventos e o crescimento do streaming esportivo mudam o que o público vê do esporte.",
        recsp(9),
        fontes(9)),
    "10": mc(
        "Cartaz português \"Faz com que o BULLYING passe à história!\", com a mão de \"STOP Bullying\". Traz instruções para três grupos: \"És vítima:\" (fica calmo, não dês troco, conta a uma pessoa de confiança...), \"Conheces alguma vítima:\" (nunca deixes o teu amigo sozinho, ajuda-o a contar...) e \"Conheces o(a) agressor(a):\" (tenta convencê-lo a mudar; se não conseguir, denuncia às autoridades).\n\nA pergunta: a estratégia de linguagem da campanha está centrada em quê?",
        "O cartaz fala com **vários atores sociais** (vítima, amigo da vítima, quem conhece o agressor) e usa sem parar verbos no **imperativo** (fica, conta, ajuda, denuncia), que são estruturas injuntivas (que dão instruções). Resposta **A**.",
        {"B": "O português europeu (\"és\", \"conheces\", \"lembra-te\") aparece, mas não é isso que conscientiza; é só a variedade do país de origem do cartaz.",
         "C": "\"o(a)\" serve justamente para **incluir** meninos e meninas, não para restringir a um grupo.",
         "D": "\"Bullying\" e \"stop\" são palavras inglesas usadas no português, mas a estratégia não está nessa combinação.",
         "E": "O título é um apelo, mas o cartaz se apoia sobretudo nas instruções aos diferentes públicos."},
        "Olhe os verbos: fica, conta, ajuda, denuncia. Verbos no imperativo dando ordens/conselhos = texto **injuntivo**.",
        recs(10),
        [cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Cartaz que se dirige a vítima, testemunha e conhecido do agressor"),
         cl(LP, ASP, REG, "Imperativo e estruturas injuntivas no português europeu")],
        "**Objetivo:** identificar a estratégia linguística de uma campanha.\n\n**O que facilita:** os três subtítulos mostram os diferentes públicos.\n\n**O que dificulta:** B e D apontam traços reais do cartaz (português europeu, palavras inglesas) que não são a estratégia central."
        + inep(10),
        "Peça que a turma reescreva o cartaz em português brasileiro (\"Você é vítima: fique calmo...\") e compare as formas do imperativo.",
        "A Lei 13.185/2015 instituiu o Programa de Combate à Intimidação Sistemática (bullying), e a Lei 14.811/2024 tornou crime o bullying e o cyberbullying no Brasil.",
        recsp(10),
        fontes(10)),
    "11": mc(
        "Texto sobre os Jogos dos Povos Indígenas: as práticas corporais misturam elementos **tradicionais** (pinturas, adornos) e **modernos** (regulamentação, fiscalização, padronização). Arco e flecha e lança, usados para caça e defesa na aldeia, foram produzidos pelas próprias etnias, mas sua estruturação como \"modalidade esportiva\" aproximou as técnicas, com o sentido único da competição.\n\nA pergunta: o que a relação entre elementos tradicionais e modernos desencadeou?",
        "Ao ganhar regras, fiscalização e padronização, o arco e flecha deixa de ser só instrumento de caça e passa a ser reconhecido como **esporte**. É a **legitimação das práticas corporais indígenas como modalidade esportiva** (a chamada esportivização). Resposta **D**.",
        {"A": "O que foi padronizado foram as técnicas e regras, não as pinturas e adornos, que continuam tradicionais.",
         "B": "Ocorreu o contrário: os elementos modernos (regras, competição) se impuseram sobre os tradicionais.",
         "C": "O texto diz que houve **semelhança** entre as técnicas, não individuação.",
         "E": "A esportivização deu às práticas o \"sentido único da competição\", ou seja, os significados próprios de cada cultura não foram preservados."},
        "Esportivização = transformar uma prática corporal em esporte, com regras, fiscalização e competição.",
        recs(11, "C"),
        [cl(EF, PC, "o esporte", "Esportivização das práticas corporais indígenas"),
         cl(EF, PC, "o corpo no mundo dos símbolos e como produção da cultura", "Jogos dos Povos Indígenas: tradição e modernidade")],
        "**Objetivo:** compreender o processo de esportivização de práticas tradicionais.\n\n**O que facilita:** o texto descreve o arco e flecha virando \"modalidade esportiva\".\n\n**O que dificulta:** E pode parecer politicamente correto, mas contraria o texto (\"sentido único da competição\")."
        + inep(11),
        "Peça que a turma pesquise uma prática tradicional (capoeira, peteca, corrida de tora) e discuta o que muda quando ela vira esporte com regras oficiais.",
        "Os Jogos Mundiais dos Povos Indígenas (Palmas, 2015) e os jogos nacionais seguem como espaço de visibilidade e debate sobre a esportivização das tradições.",
        recsp(11),
        fontes(11)),
    "12": mc(
        "O Texto I é a HQ \"A promessa da felicidade\", de Ju Loyola, contada **sem nenhuma palavra**: uma menina de chapéu de palha recebe um ramo de flores de um menino tímido. O Texto II é uma reportagem sobre a quadrinista surda Ju Loyola, que fez sucesso na CCXP com suas \"narrativas silenciosas\": histórias compreendidas por crianças, adultos e pessoas de qualquer nacionalidade, por não terem uma única palavra.\n\nA pergunta: independentemente de seus objetivos, o que os dois textos fazem?",
        "A HQ sem palavras pode ser lida por pessoas surdas, crianças que ainda não leem e estrangeiros; a reportagem divulga esse tipo de obra. Os dois **contribuem com o processo de acessibilidade**. Resposta **D**.",
        {"A": "Nenhum dos textos incentiva outras pessoas a produzir roteiros de imagens; um exemplifica e o outro informa.",
         "B": "O enredo do Texto I é romântico, mas isso não vale para o Texto II nem é o ponto comum.",
         "C": "O sucesso da CCXP aparece só no Texto II.",
         "E": "A reportagem diz que as HQs \"ganharam uma nova perspectiva\", mas nenhum dos textos questiona o padrão tradicional das HQs."},
        "A pergunta pede algo **comum aos dois textos**. Elimine tudo o que só vale para um deles.",
        recs(12),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "HQ sem palavras e reportagem: acessibilidade na leitura"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Narrativa visual (quadrinhos silenciosos)")],
        "**Objetivo:** identificar o ponto comum entre um texto não verbal e uma reportagem.\n\n**O que facilita:** a reportagem destaca que as histórias são para \"pessoas de qualquer nacionalidade\".\n\n**O que dificulta:** B, C e E valem só para um dos textos."
        + inep(12),
        "Mostre a HQ e peça que cada aluno escreva a história em palavras; compare as versões e discuta o que a imagem comunica sozinha.",
        "A Lei Brasileira de Inclusão (Lei 13.146/2015) prevê acessibilidade na cultura; eventos como a CCXP passaram a oferecer intérpretes de Libras.",
        recsp(12),
        fontes(12)),
    "13": mc(
        "Fragmento de *O rei da vela*, de Oswald de Andrade. Heloísa pergunta a Pinote se ele faz versos \"futuristas\". Ele responde: \"Não senhora! Eu já fui futurista.\" Conta que, por isso, começaram a tratá-lo de maluco, a não recebê-lo, o jornal não pagava; então \"reneguei tudo\" e \"fiquei passadista\".\n\nA pergunta: a peça ironiza a reação da sociedade brasileira dos anos 1930 a uma vanguarda europeia (o futurismo). Que postura é atribuída ao público leitor?",
        "Pinote só abandona o futurismo porque o público o rejeitou e o deixou sem sustento. O público prefere o \"passadismo\", isto é, as formas antigas e consagradas. Isso é uma postura **conservadora, ao optar por modelos consagrados**. Resposta **B**.",
        {"A": "O futurismo não é apresentado como forma \"simplificada\"; e o que o público evita é o novo, não o simples.",
         "C": "O texto não fala em preferência por modelos eruditos, mas em rejeição ao novo; Pinote, aliás, lista formas populares (quadrinhas, reclames).",
         "D": "O passadismo rejeitado pelo futurismo também era de origem europeia (como o parnasianismo); não há defesa de algo nacional.",
         "E": "Um público eclético aceitaria o futurismo também; aqui ele é rejeitado."},
        "\"Passadista\" era o apelido que os modernistas davam a quem só aceitava a arte do passado: **conservador**.",
        recs(13),
        [cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Modernismo: a recepção das vanguardas e o passadismo em O rei da vela"),
         cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Ironia de Oswald de Andrade ao público conservador")],
        "**Objetivo:** reconhecer a crítica de Oswald de Andrade à recepção conservadora das vanguardas.\n\n**O que facilita:** a oposição futurista x passadista está explícita.\n\n**O que dificulta:** é preciso entender o termo \"passadista\" e perceber a ironia (Pinote não muda por convicção)."
        + inep(13),
        "Leia com a turma a reação de Monteiro Lobato à exposição de Anita Malfatti (1917, \"Paranoia ou mistificação?\") e compare com a rejeição que Pinote sofre.",
        "Toda novidade artística (funk, trap, arte digital) costuma enfrentar a mesma reação conservadora antes de ser aceita.",
        recsp(13),
        fontes(13)),
    "14": mc(
        "Poema \"A viagem\", de Ana Martins Marques. O eu lírico fala com alguém que parte: \"As cartas de navegação só servem / a quem fica\"; pergunta com que mapas desvendar \"um continente / que falta\". Depois afirma: \"Também quem fica / procura / um oriente. / Também / a quem fica / cabe uma paisagem nova / e a travessia insone do desconhecido / e a alegria difícil da descoberta.\"\n\nA pergunta: a viagem e a ausência são temas poéticos tradicionais. O poema dialoga com essa tradição repercutindo o quê?",
        "Na tradição, quem fica apenas sofre a saudade. Aqui, quem fica **também viaja**: procura \"um oriente\" (um rumo), ganha \"uma paisagem nova\", vive a \"alegria difícil da descoberta\". A solidão causada pela partida do outro abre **novos rumos**. É a **revelação de rumos projetada pela vivência da solidão**. Resposta **E**.",
        {"A": "Não há apatia (indiferença): o eu lírico se movimenta, procura e descobre.",
         "B": "\"Estrangeira do teu corpo\" mostra estranhamento, mas o poema não trata de uma identidade fragmentada; trata de quem fica e se reinventa.",
         "C": "Não há culpa nem negação do desejo no poema.",
         "D": "O poema olha para a frente (rumo, paisagem nova, descoberta), não para o passado."},
        "Repare na palavra \"também\", repetida: **também quem fica** procura um oriente. É aí que o poema muda a tradição.",
        recs(14),
        [cl(LP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Lírica contemporânea: viagem, ausência e descoberta em Ana Martins Marques"),
         cl(LP, LIT, REP, "Releitura do tema tradicional da partida e da saudade")],
        "**Objetivo:** perceber como um poema contemporâneo renova um tema tradicional.\n\n**O que facilita:** as imagens de rumo e descoberta na segunda metade.\n\n**O que dificulta:** a linguagem metafórica (\"oriente\" como rumo, \"continente que falta\"); D atrai quem associa saudade a memória. Foi uma questão difícil, segundo os dados do INEP."
        + inep(14),
        "Compare com uma cantiga de amigo medieval ou com \"Canção do exílio\": nelas, quem fica ou quem parte só sofre. O que muda no poema de Ana Martins Marques?",
        "Ana Martins Marques é uma das poetas brasileiras contemporâneas mais premiadas; seus livros têm aparecido em listas de vestibulares.",
        recsp(14),
        fontes(14)),
    "15": mc(
        "Texto da *Revista Bula*: o Instituto de Arte de Chicago liberou 44 mil imagens de obras em alta resolução (licença Creative Commons). O historiador Bendor Grosvenor acha que coleções abertas democratizam a arte e formam novo público. O texto informa as seis categorias, como pesquisar por obra, estilo ou autor, como usar o zoom e como baixar, usando a seta no canto inferior direito.\n\nA pergunta: como se caracteriza a função da linguagem que predomina no texto?",
        "O texto é uma notícia que **informa** (função referencial): o que foi liberado, como está organizado e **como acessar** as imagens. Resposta **C**.",
        {"A": "A opinião do historiador aparece, mas é citação dentro de uma notícia; a subjetividade não predomina.",
         "B": "Não há tentativa de convencer o leitor (função apelativa); o texto descreve o acervo.",
         "D": "As orientações de download aparecem em forma impessoal (\"é preciso utilizar a seta\"), sem verbos dirigidos ao leitor; não predominam a interlocução e o apelo.",
         "E": "Enaltecer a arte seria uma marca emotiva ou poética; o texto é factual."},
        "Função referencial: foco na informação, linguagem objetiva, terceira pessoa. Pergunte-se: o texto quer **informar**, **convencer** ou **emocionar**?",
        recs(15, "E"),
        [cl(LP, FUN, "Funções da linguagem", "Função referencial em notícia sobre acervo digital"),
         cl(LP, DIG, "a função social das novas tecnologias", "Acesso aberto a acervos de museus na internet")],
        "**Objetivo:** identificar a função da linguagem predominante.\n\n**O que facilita:** o texto é claramente informativo.\n\n**O que dificulta:** D atrai por causa das instruções de download, que lembram a função apelativa."
        + inep(15),
        "Peça que a turma reescreva o último parágrafo com a função apelativa (\"Clique, baixe, explore!\") e compare os dois efeitos.",
        "Museus de todo o mundo (como o Rijksmuseum e o Met) liberaram acervos em domínio público na internet; o Google Arts & Culture reúne milhares deles.",
        recsp(15),
        fontes(15)),
}

salvar(PROVA, F)

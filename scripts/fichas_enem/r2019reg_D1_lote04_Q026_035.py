#!/usr/bin/env python3
"""ENEM 2019, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 26 a 35."""
from base import cl, mc, salvar
from r2019reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
MAC = "Estudo dos aspectos linguísticos em diferentes textos"
MACT = "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)"
FUN = "Funções da linguagem e comunicação (complemento)"
GRA = "Gramática da língua portuguesa (complemento)"
PC = "Estudo das práticas corporais"
DIG = "Estudo dos gêneros digitais"
ARV = "Produção e recepção de textos artísticos"

F = {
    "26": mc(
        "O Texto I (*Folha de Londrina*) diz que o Estatuto do Idoso fez 15 anos em 2018 e, só no primeiro semestre, o Disque 100 recebeu **16 mil denúncias** de violação de direitos de idosos; afirma que o Brasil \"está ficando para trás\" e envelhece sem estar preparado (rede de proteção, saúde pública, apoio às famílias). O Texto II é um infográfico do governo, \"Direito dos idosos\", listando o que o Estatuto e a Constituição asseguram: atendimento preferencial no SUS, prioridade em processos, vagas em estacionamentos, meia-entrada, viagem gratuita, um salário mínimo de assistência, acesso a programas sociais.\n\nA pergunta: comparando os textos, o que se conclui sobre as regras do Estatuto do Idoso?",
        "O Texto II mostra os direitos **no papel**; o Texto I mostra a **realidade**: milhares de denúncias de violação e um país despreparado. Há um descompasso: as regras **contrastam com as condições de vida proporcionadas pelo País**. Resposta **E**.",
        {"A": "Nenhum dos textos compara o Brasil com outros países nesse ponto; o Texto I só cita o envelhecimento como tendência mundial.",
         "B": "O Texto I menciona violência dentro das famílias, mas não diz que as famílias ignoram as regras de modo geral; e o problema apontado é sobretudo a falta de políticas públicas.",
         "C": "O Texto I mostra justamente que, na prática, a qualidade de vida não foi garantida.",
         "D": "O Texto I pede políticas públicas mais eficazes, não a revisão das regras do Estatuto."},
        "Em questões com dois textos, ache a **relação** entre eles: um mostra a lei; o outro, a realidade. Lei x realidade = contraste.",
        recs(26),
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Comparação entre infográfico de direitos e reportagem sobre violações (Estatuto do Idoso)"),
         cl(LP, FUN, "Intertextualidade", "Leitura comparada de texto verbal e infográfico")],
        "**Objetivo:** estabelecer relação de contraste entre dois textos.\n\n**O que facilita:** o número de denúncias (16 mil) já sugere desrespeito aos direitos.\n\n**O que dificulta:** D é sedutora para quem lê \"o País envelhece\" e conclui que a lei precisa mudar. Foi uma questão difícil, segundo os dados do INEP."
        + inep(26),
        "Peça que a turma escolha um direito do infográfico e investigue se ele é respeitado no bairro (filas preferenciais, vagas, transporte).",
        "Em 2022, a lei passou a se chamar Estatuto da Pessoa Idosa (Lei 14.423/2022); o Disque 100 segue recebendo denúncias de violência contra idosos.",
        recsp(26),
        fontes(26)),
    "27": mc(
        "Texto de D. P. Guedes: a educação para a saúde depende da interação de ações que envolvem as atitudes da pessoa diante de **hábitos alimentares, estresse, opções de lazer, atividade física, agressões climáticas** etc. Ser saudável não é algo estático: é preciso construir isso ao longo da vida; a saúde é \"educável\" e deve ser tratada também num contexto pedagógico, não só biológico e higienista.\n\nA pergunta: a educação para a saúde pressupõe comportamentos baseados na interação de fatores relacionados a quê?",
        "O texto lista **vários** fatores (alimentação, estresse, lazer, atividade física) que, juntos, formam o modo de vida da pessoa. O que os une é a **constituição de hábitos saudáveis**, construídos ao longo da vida. Resposta **C**.",
        {"A": "Lazer é só um dos fatores citados.",
         "B": "Alimentação é só um dos fatores citados.",
         "D": "O texto fala em lidar com o estresse, não em fugir de ambientes estressores; e é só um fator.",
         "E": "É a armadilha da disciplina (Educação Física): a atividade física é importante, mas o texto a coloca ao lado de outros fatores."},
        "Quando o texto lista vários itens, procure a alternativa que **englobe todos**, não a que repete um só.",
        recs(27, "E"),
        [cl(EF, PC, "exercício físico e saúde", "Saúde como construção de hábitos ao longo da vida"),
         cl(LP, MAC, MACT, "Generalização: termo que engloba os itens de uma enumeração")],
        "**Objetivo:** identificar a ideia que engloba os fatores citados no texto.\n\n**O que facilita:** a enumeração e a frase \"saúde é educável\".\n\n**O que dificulta:** A, B, D e E são todos fatores do texto; o aluno precisa escolher o que os reúne."
        + inep(27),
        "Peça que cada aluno faça um diário de 3 dias com alimentação, sono, lazer e atividade física, e discuta quais hábitos poderiam mudar.",
        "O Guia de Atividade Física para a População Brasileira (Ministério da Saúde, 2021) segue a mesma ideia: saúde depende de um conjunto de hábitos.",
        recsp(27),
        fontes(27)),
    "28": mc(
        "Trecho de *O amor dos homens avulsos*, de Victor Heringer. O narrador conta, como num mito de criação, que os subúrbios do Rio \"foram a primeira coisa a aparecer no mundo, antes mesmo dos vulcões e dos cachalotes\". O bairro do Queím foi feito \"daquela argila primordial\" que formou cães soltos, moscas, morros, estação de trem, barracos, botecos, bancas de jogo do bicho, um terreno para o cemitério. Faltava gente; as ruas juntaram tanta poeira que \"o homem não teve escolha a não ser passar a existir, para varrê-las\". À tardinha, reclamam da pobreza e olham as calçadas encardidas.\n\nA pergunta: traçando a gênese simbólica da cidade, o narrador dá ao texto um sentido estético fundamentado em quê?",
        "O narrador imita a linguagem dos mitos de criação (argila primordial, \"antes dos vulcões\"), mas o que é criado é uma paisagem pobre e gasta: moscas, barracos, poeira, calçadas encardidas; o homem existe só para varrer. O exagero cômico sobre uma paisagem degradada é uma **perspectiva caricata da paisagem de traços deteriorados**. Resposta **B**.",
        {"A": "O bairro não é apresentado como excêntrico (exótico), e sim como comum e pobre.",
         "C": "Os fatos históricos (Portugal, Getúlio) aparecem só como referência de tempo, em tom de brincadeira; o texto não destaca sua importância.",
         "D": "Os tipos humanos aparecem pouco, no fim; o foco é a paisagem.",
         "E": "O cotidiano aparece no fim, mas o sentido estético está no exagero mítico sobre a paisagem degradada, não em necessidades e urgências."},
        "Note o contraste: linguagem de **mito de criação** + elementos **pobres e sujos** = caricatura (exagero com humor).",
        recs(28),
        [cl(LP, LIT, GEN, "Gênese mítica e caricatura do subúrbio carioca em Victor Heringer"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Paródia do mito de criação na prosa contemporânea")],
        "**Objetivo:** reconhecer o efeito estético de uma narrativa que parodia o mito de criação.\n\n**O que facilita:** a enumeração de elementos degradados (moscas, barracos, poeira).\n\n**O que dificulta:** a palavra \"caricata\" exige perceber o humor do exagero; E e D usam elementos reais do texto."
        + inep(28),
        "Leia com a turma o começo do Gênesis e o trecho de Heringer; peça que listem semelhanças de estrutura e diferenças de tom.",
        "Victor Heringer (1988-2018) ganhou o Prêmio Jabuti; *O amor dos homens avulsos* é ambientado no subúrbio carioca, tema que segue em debate sobre periferias urbanas.",
        recsp(28),
        fontes(28)),
    "29": mc(
        "Trecho de Pierre Lévy: a rede é \"antes de tudo, um instrumento de comunicação entre pessoas, um laço virtual em que as comunidades auxiliam seus membros a aprender\". Os dados são só matéria-prima; a inteligência coletiva nunca dispensará a inteligência pessoal e o esforço individual. \"A rede jamais pensará em seu lugar.\"\n\nA pergunta: no contexto das novas tecnologias, a circulação de saberes depende de quê?",
        "Para Lévy, quem faz o conhecimento circular são **as pessoas**: as comunidades ajudam seus membros, e cada um precisa se esforçar para aprender e integrar-se. A circulação depende da **contribuição dos usuários**. Resposta **C**.",
        {"A": "O texto diz que aprender exige tempo; não fala em otimizá-lo.",
         "B": "A confiabilidade dos sites não é mencionada.",
         "D": "O texto diz que os dados são só \"matéria-prima\"; quantidade não basta.",
         "E": "O texto fala de comunidades e de usuários em geral, não de intelectuais."},
        "Releia a primeira frase: a rede é comunicação **entre pessoas**. Pessoas que participam = usuários que contribuem.",
        recs(29),
        [cl(LP, DIG, "a função social das novas tecnologias", "Inteligência coletiva e participação dos usuários (Pierre Lévy)"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Tese sobre o papel humano na rede")],
        "**Objetivo:** identificar a tese de um texto sobre tecnologia e conhecimento.\n\n**O que facilita:** a definição da rede logo na primeira frase.\n\n**O que dificulta:** D e E parecem plausíveis para quem pensa em \"informação\" e \"saber\" de modo genérico."
        + inep(29),
        "Mostre o histórico de edições de um verbete da Wikipédia e discuta como o conhecimento ali é construído por usuários.",
        "Ferramentas de inteligência artificial reacenderam o debate de Lévy: a tecnologia pode \"pensar no seu lugar\"? O texto responde que o esforço individual continua indispensável.",
        recsp(29),
        fontes(29)),
    "30": mc(
        "O Texto I (Heller-Roazen) diz que, na passagem de uma língua para outra, \"algo sempre permanece\": o idioma guarda memórias como \"uma chapa mineral marcada por camadas\", e estudá-lo é como fazer \"um estudo geológico de uma sedimentação\" sem começo ou fim definidos. O Texto II (M. P. Souza) diz que, nos séculos XVI e XVII, a influência árabe no português e no castelhano era usada pelos críticos para acusar esses idiomas de **rudeza**: parecer com o árabe era ser diferente do latim.\n\nA pergunta: relacionando os textos, o que se constata sobre a formação da língua portuguesa?",
        "O Texto I traz a imagem das **camadas** (estratos) que cada língua deixa; o Texto II mostra que o português tem marcas do latim e do árabe. Juntando: o português **resulta da influência de outras línguas e carrega marcas delas em múltiplas camadas**. Resposta **C**.",
        {"A": "O Texto II diz o oposto: a influência árabe era vista como sinal de **rudeza**, não de riqueza.",
         "B": "O Texto I diz que a língua só pode ser \"consultada em parte\", sem registros completos; não há precisão.",
         "D": "Os textos não falam de formação escolar nem da memória dos falantes brasileiros; o Texto I diz até que a língua guarda mais memórias que seus falantes.",
         "E": "A imagem das camadas (estratos) sugere sedimentação em épocas diferentes, não uniformidade."},
        "Título do Texto I: \"Estratos\" (camadas). Guarde essa imagem e procure a alternativa que fale de **camadas**.",
        recs(30, "A"),
        [cl(LP, ASP, REG, "Formação histórica do português: latim, árabe e outras camadas"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Leitura comparada de textos sobre história das línguas")],
        "**Objetivo:** relacionar dois textos sobre história e memória das línguas.\n\n**O que facilita:** a metáfora das camadas e a alternativa C que a retoma.\n\n**O que dificulta:** o vocabulário abstrato do Texto I e a armadilha de A, que inverte o Texto II."
        + inep(30),
        "Peça que a turma pesquise a origem de dez palavras do cotidiano (alface, açúcar, almofada, xícara, abacaxi, futebol...) e monte as \"camadas\" do português no quadro.",
        "O português continua recebendo palavras de outras línguas, sobretudo do inglês digital (*print*, *story*, *live*), uma nova camada em formação.",
        recsp(30),
        fontes(30)),
    "31": mc(
        "Imagem da escultura *Cabeça de touro*, de Pablo Picasso (bronze, Museu Picasso de Paris): um **selim** de bicicleta (a cara do touro) e um **guidão** (os chifres) montados juntos.\n\nA pergunta: na obra, o material descartado torna-se objeto de arte por meio de quê?",
        "Picasso não transforma a matéria do selim e do guidão: ele os **junta** e muda seu sentido. Peças de bicicleta deixam de servir para pedalar e passam a representar um touro. É a **mudança da funcionalidade pela integração dos objetos** (técnica de *assemblage*). Resposta **D**.",
        {"A": "Reciclar seria transformar a matéria-prima (derreter, triturar); aqui os objetos continuam reconhecíveis.",
         "B": "A combinação é simples (duas peças) e a forma é figurativa (um touro), não abstrata.",
         "C": "A durabilidade do material não é o que transforma os objetos em arte.",
         "E": "Não há fragmentação da imagem em muitos elementos (como no cubismo); há duas peças inteiras formando uma figura."},
        "Selim + guidão = touro. Os objetos ganham **nova função** (representar) quando são **juntados**.",
        recs(31),
        [cl(ART, ARV, "Artes Visuais", "Assemblage e ready-made: Cabeça de touro, de Picasso"),
         cl(ART, ARV, "Conteúdos estruturantes das linguagens artísticas", "Ressignificação de objetos do cotidiano na escultura")],
        "**Objetivo:** reconhecer o procedimento artístico de ressignificar objetos.\n\n**O que facilita:** a imagem deixa claras as peças de bicicleta.\n\n**O que dificulta:** A (reciclagem) atrai quem associa \"material descartado\" a reciclagem; E atrai quem lembra que Picasso é cubista."
        + inep(31),
        "Peça que a turma traga dois objetos do cotidiano e monte uma figura com eles, dando um título à \"obra\". Depois compare com Marcel Duchamp (*A fonte*).",
        "Artistas contemporâneos como Vik Muniz trabalham com materiais descartados e reacendem a discussão entre arte e reaproveitamento.",
        recsp(31),
        fontes(31)),
    "32": mc(
        "Reportagem da *Galileu*: pesquisadores de Harvard isolaram a **irisina**, hormônio produzido pelos músculos durante exercícios aeróbicos; aplicada em ratos, ela converteu gordura branca em marrom (que gasta energia) e protegeu contra diabetes. Pode surgir um remédio para emagrecer, \"mas ele estaria longe de substituir por completo os benefícios da atividade física\": \"possivelmente existem muitos outros hormônios musculares liberados durante o exercício\", e a irisina não fortalece os músculos.\n\nA pergunta: para convencer o leitor de que o exercício físico é importante, que estratégia o autor usa?",
        "No último parágrafo, o autor mostra que a pílula não substitui o exercício, porque o exercício libera **outros hormônios** ainda desconhecidos e traz **outros benefícios** (como fortalecer os músculos). Resposta **E**.",
        {"A": "O texto não diz que a falta de exercício desenvolve doenças.",
         "B": "Converter gordura branca em marrom é o efeito da irisina; isso seria argumento para a pílula, não para o exercício.",
         "C": "O texto diz que o hormônio é produzido no exercício, mas também que foi isolado em laboratório; e não é isso que convence da importância do exercício.",
         "D": "Afinar a silhueta é efeito colateral da conversão de gordura pela irisina; o argumento a favor do exercício está nos outros benefícios."},
        "Vá ao trecho com \"Mas\": \"Mas ele estaria longe de substituir...\". É ali que o autor defende o exercício.",
        recs(32),
        [cl(EF, PC, "exercício físico e saúde", "Benefícios do exercício além do emagrecimento (irisina)"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Contra-argumento em reportagem de divulgação científica")],
        "**Objetivo:** identificar a estratégia argumentativa de uma reportagem.\n\n**O que facilita:** o \"mas\" do último parágrafo marca a virada.\n\n**O que dificulta:** B e D repetem informações reais sobre a irisina."
        + inep(32),
        "Discuta com a turma os remédios para emagrecer que viraram notícia e peça que listem benefícios do exercício que nenhum remédio substitui (força, humor, sono, convivência).",
        "Medicamentos como a semaglutida popularizaram o emagrecimento por remédio; médicos reforçam que eles não substituem atividade física e alimentação.",
        recsp(32),
        fontes(32)),
    "33": mc(
        "Prosa poética \"Inverno! inverno! inverno!\", de Raul Pompeia (*Canções sem metro*): \"Tristes nevoeiros, frios negrumes da longa treva boreal, descampados de gelo [...] onde apenas se ouve a voz do vento que passa uivando como uma legião de lobos [...] tudo isto: decepções, obscuridade, solidão, desespero [...] é o frio inverno da vida.\"\n\nA pergunta: na prosa poética de linguagem impressionista de Pompeia, o que se observa?",
        "O texto pinta imagens com palavras (nevoeiro, treva, gelo, vento uivando: **plasticidade verbal**) e tem ritmo de poesia, com repetições, enumerações e sons (\"inverno! inverno! inverno!\", \"frios negrumes\": **cadência melódica**). É prosa que soa como poema. Resposta **E**.",
        {"A": "As palavras são escolhidas com precisão para criar imagens; não há imprecisão de sentido.",
         "B": "Há emoção, mas não dramaticidade (conflito, ação); é uma descrição lírica.",
         "C": "O texto é subjetivo, mas não se opõe à verossimilhança; as imagens do inverno são reconhecíveis.",
         "D": "As imagens não têm efeito persuasivo; o texto não quer convencer ninguém."},
        "Impressionismo literário = escrever como quem **pinta** (imagens, sensações). Prosa poética = prosa com **ritmo** de verso.",
        recs(33),
        [cl(LP, LIT, GEN, "Prosa poética impressionista de Raul Pompeia (Canções sem metro)"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Sinestesia, imagens e ritmo na prosa")],
        "**Objetivo:** reconhecer traços do impressionismo literário numa prosa poética.\n\n**O que facilita:** o próprio título do livro (\"canções sem metro\") sugere música.\n\n**O que dificulta:** termos técnicos como \"plasticidade\" e \"cadência\"; C pode atrair pela subjetividade evidente."
        + inep(33),
        "Peça que a turma leia o texto em voz alta e marque repetições e sons; depois compare com um quadro impressionista de Monet (paisagem de neve).",
        "*O Ateneu*, o romance mais conhecido de Pompeia, continua nas listas de leituras de vestibulares.",
        recsp(33),
        fontes(33)),
    "34": mc(
        "Texto do site *Aventuras na História*: os romanos tinham um ano de dez meses que começava em *Martius*; Numa Pompílio acrescentou dois. Os meses eram lunares, o que exigia um mês extra (*Intercalaris*). Júlio César, com matemáticos egípcios emprestados por Cleópatra, criou um calendário solar: *Januarius, Februarius, Martius, Aprilis, Maius, Junius, Quinctilis, Sextilis, September, October, November, December*; *Quinctilis* e *Sextilis* deram origem a julho e agosto.\n\nA pergunta: considerando o texto e a formação da língua, a atual escrita dos meses em português reflete o quê?",
        "Os nomes latinos dos meses viraram os nossos: *Januarius* → janeiro, *Martius* → março, *September* → setembro. Isso acontece porque o português veio do latim. A escrita dos meses **reflete a origem latina de nossa língua**. Resposta **A**.",
        {"B": "Os matemáticos egípcios ajudaram a calcular o calendário, mas os nomes dos meses são latinos.",
         "C": "Cleópatra só emprestou os matemáticos; quem estabeleceu o calendário foi Júlio César.",
         "D": "Júlio César reformou o **calendário**, não a norma da língua.",
         "E": "O calendário de antes da fundação de Roma era o das tribos latinas, que foi adaptado e reformado depois."},
        "Compare *Januarius*, *Martius*, *September* com janeiro, março, setembro. A semelhança mostra a herança latina.",
        recs(34, "D"),
        [cl(LP, ASP, REG, "Origem latina do português: nomes dos meses"),
         cl(LP, MAC, MACT, "Relação entre informação histórica e conhecimento sobre a língua")],
        "**Objetivo:** relacionar informações históricas à formação da língua portuguesa.\n\n**O que facilita:** os nomes latinos são muito parecidos com os atuais.\n\n**O que dificulta:** B, C e D usam personagens do texto (Egito, Cleópatra, Júlio César) para confundir."
        + inep(34),
        "Peça que a turma descubra por que setembro, outubro, novembro e dezembro significam 7, 8, 9 e 10, se hoje são os meses 9 a 12.",
        "O calendário gregoriano, reforma de 1582 do calendário juliano, é o usado hoje em quase todo o mundo.",
        recsp(34),
        fontes(34)),
    "35": mc(
        "Texto de A. M. Silva: no Brasil, a expectativa de um corpo magro é muito difundida; numa pesquisa em São Paulo, **90%** das mulheres disseram se preocupar com o peso e **95%** se sentiam insatisfeitas com o próprio corpo.\n\nA pergunta: a preocupação excessiva com o peso pode provocar quais distúrbios ligados diretamente à imagem do corpo?",
        "A obsessão pela magreza está ligada a transtornos alimentares: **anorexia** (restrição extrema de comida e medo de engordar) e **bulimia** (episódios de compulsão seguidos de vômito ou outras compensações). Resposta **A**.",
        {"B": "Ortorexia (obsessão por comer \"saudável\") e vigorexia (obsessão por músculos) são distúrbios de imagem, mas não estão ligados diretamente à preocupação com o **peso** e a magreza.",
         "C": "Ansiedade e depressão podem acompanhar, mas não são distúrbios diretamente associados à imagem do corpo.",
         "D": "Sobrepeso não é distúrbio de imagem, e fobia social não está ligada diretamente ao peso.",
         "E": "Sedentarismo e obesidade não decorrem da preocupação excessiva com a magreza."},
        "Preocupação com **peso** + desejo de **magreza** = transtornos alimentares mais conhecidos.",
        recs(35),
        [cl(EF, PC, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Padrão de magreza e transtornos alimentares (anorexia e bulimia)"),
         cl(EF, PC, "exercício físico e saúde", "Imagem corporal e saúde")],
        "**Objetivo:** relacionar o padrão estético de magreza a distúrbios de imagem corporal.\n\n**O que facilita:** conhecimento comum sobre anorexia e bulimia.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova. B pode confundir quem conhece os termos sem saber diferenciá-los."
        + inep(35),
        "Mostre fotos editadas e não editadas de propagandas e discuta como filtros e retoques reforçam padrões de corpo.",
        "Filtros de beleza nas redes sociais e tendências de corpo magro voltaram a preocupar especialistas em saúde mental de adolescentes.",
        recsp(35),
        fontes(35)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2019, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 78 a 90."""
from base import cl, mc, salvar
from r2019reg_D1_fontes import PROVA, com_fonte, fontes, inep, recs, recsp, registrar

registrar()
GEO, HIS, SOC, FIL, ART = "Geografia", "História", "Sociologia", "Filosofia", "Artes"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
POS = "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI"


def ff(k):
    """Recursos do estudante, do professor e fontes de uma questão com resolução publicada achada."""
    return recs(k), recsp(k), fontes(k)


F = {
    "78": mc(
        "O Texto I é de **Kant** (*Crítica da razão prática*): \"Duas coisas enchem o ânimo de admiração [...]: o **céu estrelado sobre mim** e a **lei moral em mim**.\" O Texto II é o poema \"Kant (relido)\", de Orides Fontela: \"Duas coisas admiro: a **dura lei cobrindo-me** e o **estrelado céu dentro de mim**.\"\n\nA pergunta: que ideias centrais do pensamento kantiano a releitura inverte?",
        "Em Kant, a **lei moral está dentro** do sujeito (ele a dá a si mesmo pela razão: **interioridade da norma**) e o céu estrelado está **fora**, como mundo que se apresenta aos sentidos (**fenomenalidade do mundo**). A poeta troca as posições: a lei fica fora (\"cobrindo-me\", imposta) e o céu fica dentro. Resposta **E**.",
        {"A": "Liberdade e dever são temas kantianos, mas o poema não os inverte; inverte **onde** ficam a lei e o céu.",
         "B": "A natureza aparece, mas o poema não discute juízos *a priori*.",
         "C": "Boa vontade e crítica da metafísica não estão em jogo no par de versos.",
         "D": "O poema não trata de dispensar a experiência nem da autoridade da razão; troca dentro e fora."},
        "Compare as preposições: \"sobre mim\" / \"em mim\" (Kant) x \"cobrindo-me\" / \"dentro de mim\" (Orides). O que estava dentro foi para fora, e vice-versa.",
        *ff(78)[:1],
        [cl(FIL, FILC, "Filosofia moderna", "Kant: autonomia da lei moral e mundo fenomênico"),
         cl(FIL, FILC, "Ética e moral", "Releitura poética de Kant por Orides Fontela")],
        "**Objetivo:** identificar as ideias kantianas invertidas numa releitura poética.\n\n**O que facilita:** a comparação verso a verso mostra a troca de posições.\n\n**O que dificulta:** os termos técnicos das alternativas (interioridade, fenomenalidade, aprioridade). Foi uma questão difícil, segundo os dados do INEP."
        + inep(78),
        "Escreva os dois textos lado a lado no quadro e peça que a turma desenhe setas mostrando o que \"mudou de lugar\".",
        "A ideia de autonomia moral (dar a si mesmo a lei) aparece em debates atuais sobre ética e responsabilidade pessoal.",
        *ff(78)[1:]),
    "79": mc(
        "Texto de C. F. Cardoso: a soberania dos cidadãos com plenos direitos era essencial na cidade-estado. Conforme o regime, a proporção desses cidadãos entre os homens livres variava muito: **pequena nas aristocracias e oligarquias**, maior nas democracias.\n\nA pergunta: nas cidades-estado clássicas, essa proporção é explicada por qual critério de participação política?",
        "Nas aristocracias e oligarquias gregas e em Roma, os direitos políticos plenos ficavam com quem possuía **terra** (os grandes proprietários). Quanto mais o regime exigia propriedade fundiária, menor o número de cidadãos plenos. O critério era o **controle da terra**. Resposta **A**.",
        {"B": "A religião cívica era obrigatória para todos; liberdade de culto não era critério político.",
         "C": "As mulheres eram excluídas da cidadania em todos os regimes; não havia igualdade de gênero.",
         "D": "Ao contrário: ser soldado-cidadão estava ligado à cidadania; os militares não eram excluídos.",
         "E": "A alfabetização não era critério de participação política."},
        "Aristocracia = governo dos \"melhores\", que eram as famílias **proprietárias de terras**.",
        *ff(79)[:1],
        [cl(HIS, ORG, "Cidadania e democracia na Antiguidade", "Cidadania e propriedade da terra nas cidades-estado clássicas"),
         cl(HIS, HISC, "Grécia e Roma antigas", "Aristocracias, oligarquias e democracias")],
        "**Objetivo:** relacionar cidadania antiga à propriedade fundiária.\n\n**O que facilita:** B, C, D e E são anacronismos ou contradizem o que se sabe da Antiguidade.\n\n**O que dificulta:** o texto não menciona a terra; é preciso conhecimento histórico."
        + com_fonte("pelo conhecimento histórico: nas cidades-estado gregas e em Roma, os plenos direitos políticos estavam ligados à posse da terra, sobretudo nos regimes aristocráticos e oligárquicos",
                    "por eliminação: liberdade de culto, igualdade de gênero e exigência de alfabetização são critérios estranhos à Antiguidade, e os militares (cidadãos-soldados) não eram excluídos", "A")
        + inep(79),
        "Compare a cidadania ateniense (homens livres, filhos de atenienses) com a brasileira atual: quem ficava de fora e quem fica hoje?",
        "O debate sobre quem tem direito de votar (imigrantes, jovens de 16 anos, presos provisórios) mostra que a definição de cidadão continua em disputa.",
        *ff(79)[1:]),
    "80": mc(
        "Texto de José Murilo de Carvalho (*Os bestializados*): a **Revolta da Vacina** (1904) mostrou o caráter defensivo, desorganizado e fragmentado da ação popular. \"Não se negava o Estado, não se reivindicava participação nas decisões políticas; defendiam-se valores e direitos considerados **acima da intervenção do Estado**.\"\n\nA pergunta: a mobilização foi um alerta porque a ação popular questionava o quê?",
        "A vacinação obrigatória foi imposta sem diálogo, com invasão de casas e remoções. A população reagiu contra o Estado que passava por cima de valores e direitos (o corpo, a casa, a honra). Questionava-se o **arbítrio governamental**. Resposta **D**.",
        {"A": "A revolta não foi motivada pela alta de preços.",
         "B": "O texto não fala de clientelismo.",
         "C": "As reformas urbanas (bota-abaixo) fazem parte do contexto, mas o texto destaca a defesa de direitos contra a intervenção do Estado, não as reformas em si.",
         "E": "O texto diz que **não** se reivindicava participação política; eleições não estavam em questão."},
        "\"Direitos considerados acima da intervenção do Estado\": o povo reagia ao Estado que **ultrapassava limites** (arbítrio).",
        *ff(80)[:1],
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Revolta da Vacina (1904) e arbítrio do Estado"),
         cl(HIS, HISC, "Brasil República (1889-1930)", "Reformas de Pereira Passos e Oswaldo Cruz no Rio de Janeiro")],
        "**Objetivo:** interpretar a Revolta da Vacina segundo a análise de José Murilo de Carvalho.\n\n**O que facilita:** o texto fala de direitos \"acima da intervenção do Estado\".\n\n**O que dificulta:** C é atraente para quem lembra do contexto das reformas urbanas."
        + inep(80),
        "Compare a Revolta da Vacina com debates recentes sobre vacinação obrigatória: o que mudou na forma como o Estado se comunica com a população?",
        "A queda das coberturas vacinais e a desinformação sobre vacinas, intensificadas depois da pandemia, mostram a importância de confiança e diálogo nas políticas de saúde.",
        *ff(80)[1:]),
    "81": mc(
        "Texto de *O Globo*: a partir da segunda metade do século XVIII, o número de escravizados recém-chegados **cresce no Rio** e se estabiliza na Bahia. \"Nenhum lugar servia tão bem à recepção de escravos quanto o Rio de Janeiro.\"\n\nA pergunta: essa mudança na dinâmica do tráfico atlântico está relacionada a qual atividade?",
        "No século XVIII, a **mineração de ouro e diamantes** em Minas Gerais exigiu enorme quantidade de mão de obra escravizada. O Rio de Janeiro, porto mais próximo das minas (Caminho Novo), virou a principal porta de entrada de africanos e, em 1763, capital da colônia. Resposta **B**.",
        {"A": "As drogas do sertão eram coletadas na Amazônia, com mão de obra sobretudo indígena.",
         "C": "A pecuária extensiva usava pouca mão de obra e se expandiu pelo interior, não explicando o crescimento do Rio.",
         "D": "A extração do pau-brasil no litoral foi mais forte no século XVI e usou trabalho indígena.",
         "E": "O tabaco era produzido principalmente na Bahia, que se estabilizou; não explica o crescimento do Rio."},
        "Século XVIII + Rio de Janeiro em alta = **ouro de Minas** saindo pelo porto do Rio.",
        *ff(81)[:1],
        [cl(HIS, EST, "Economia agro-exportadora brasileira", "Mineração no século XVIII e o porto do Rio de Janeiro no tráfico atlântico"),
         cl(HIS, HISC, "Brasil Colônia", "Deslocamento do eixo econômico para o Centro-Sul")],
        "**Objetivo:** relacionar a mudança no tráfico de escravizados ao ciclo da mineração.\n\n**O que facilita:** a data (segunda metade do século XVIII) aponta para o ouro.\n\n**O que dificulta:** E pode confundir quem lembra do tabaco como moeda no tráfico (mas na Bahia)."
        + inep(81),
        "Mostre num mapa o Caminho Novo (Minas–Rio) e peça que a turma explique por que o Rio superou Salvador como principal porto do Brasil.",
        "Pesquisas sobre o Cais do Valongo (patrimônio mundial da UNESCO desde 2017) revelam a dimensão do tráfico pelo porto do Rio.",
        *ff(81)[1:]),
    "82": mc(
        "Texto da *Brasília, sinfonia da alvorada* (Vinicius de Moraes e Tom Jobim), parte \"A chegada dos candangos\": era preciso \"construir um ritmo novo\", convocar \"todas as forças vivas da Nação\" para erguer \"um novo Tempo\". E chegaram trabalhadores \"de todos os cantos da imensa pátria\", em carro de boi, lombo de burro, paus-de-arara, deixando mulheres e filhos à espera de melhores dias.\n\nA pergunta: a narrativa articula quais elementos políticos e socioeconômicos, respectivamente?",
        "**Político:** a convocação da \"Nação\" para um \"novo Tempo\" é um **apelo simbólico** (Brasília como símbolo de um país novo). **Socioeconômico:** trabalhadores vindos de várias regiões, sobretudo do Nordeste, em paus-de-arara: **migração inter-regional**. Resposta **A**.",
        {"B": "O texto não fala de sindicatos.",
         "C": "Não há menção a defesa do território nem a estabilidade financeira.",
         "D": "Não há consenso partidário no texto; e os transportes descritos são precários (carro de boi, pau-de-arara), não rodovias modernas.",
         "E": "Os transportes citados são justamente precários; e não se discute democracia."},
        "Político = o **chamado** à Nação (símbolo). Socioeconômico = a **chegada** dos trabalhadores de outras regiões (migração).",
        *ff(82)[:1],
        [cl(HIS, HISC, "República populista (1945-1964)", "Construção de Brasília e o discurso desenvolvimentista de JK"),
         cl(GEO, GEOC, "População e demografia", "Migração inter-regional: os candangos")],
        "**Objetivo:** identificar dimensões política e socioeconômica num texto artístico sobre Brasília.\n\n**O que facilita:** a descrição dos trabalhadores chegando de todo o país.\n\n**O que dificulta:** a ordem \"respectivamente\" exige atenção aos pares."
        + com_fonte("pela leitura: a convocação da Nação para \"um novo Tempo\" é apelo simbólico, e a chegada de trabalhadores de todos os cantos do país é migração inter-regional",
                    "testando as duas partes de cada alternativa: sindicatos, segurança territorial, consenso partidário e perspectiva democrática não aparecem no texto, e os transportes descritos são precários", "A")
        + inep(82),
        "Ouça trechos da *Sinfonia da alvorada* e mostre fotos dos candangos; discuta o contraste entre o discurso do \"novo tempo\" e as condições dos trabalhadores.",
        "Brasília completou 65 anos em 2025; a história dos candangos e das cidades-satélite é retomada em museus e documentários.",
        *ff(82)[1:]),
    "83": mc(
        "Notícia da *Carta Maior*: no encerramento do 2º Encontro Mundial dos Movimentos Populares (Bolívia, 2015), o papa Francisco disse que a \"globalização da esperança, que nasce dos povos e cresce entre os pobres, deve substituir esta **globalização da exclusão e da indiferença**\".\n\nA pergunta: que aspecto do mundo globalizado é criticado?",
        "\"Exclusão\" e \"pobres\" apontam para a desigualdade: a globalização concentra riqueza e deixa muitos de fora. A crítica é à **disparidade econômica**. Resposta **D**.",
        {"A": "O discurso não critica a liberdade política.",
         "B": "A mobilidade de pessoas não é criticada no trecho.",
         "C": "A conexão entre culturas não é o alvo; o alvo é a exclusão.",
         "E": "O comércio entre países não é mencionado."},
        "\"Exclusão\" + \"pobres\" = **desigualdade econômica**.",
        *ff(83)[:1],
        [cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Crítica à globalização excludente"),
         cl(SOC, SOCC, "Desigualdade e estratificação social", "Desigualdade econômica e movimentos populares")],
        "**Objetivo:** identificar a crítica à globalização num discurso.\n\n**O que facilita:** a palavra \"exclusão\".\n\n**O que dificulta:** muito pouco; questão fácil."
        + com_fonte("pela leitura: \"globalização da exclusão\" e a esperança que \"cresce entre os pobres\" indicam crítica à desigualdade econômica",
                    "por eliminação: liberdade política, mobilidade, conectividade e complementaridade comercial não são mencionadas nem criticadas no trecho", "D")
        + inep(83),
        "Mostre dados de concentração de renda mundial (relatórios da Oxfam) e peça que a turma relacione com a frase do papa.",
        "Relatórios anuais sobre desigualdade (como os da Oxfam) mostram que a riqueza dos mais ricos cresceu muito mais que a do restante da população mundial.",
        *ff(83)[1:]),
    "84": mc(
        "Texto de Celso Lafer: a **Declaração Universal dos Direitos Humanos**, de 10 de dezembro de 1948, afirmou \"pela primeira vez em escala planetária\" o papel dos direitos humanos na convivência coletiva e inaugurou uma nova concepção de vida internacional.\n\nA pergunta: que nova concepção a declaração introduziu nas relações internacionais?",
        "Depois do Holocausto e da Segunda Guerra, a Declaração afirmou que **todo ser humano** tem direitos, independentemente do Estado em que vive. Com isso, a comunidade internacional passou a poder cobrar a **proteção de pessoas e grupos vulneráveis**, inclusive contra seus próprios governos. Resposta **B**.",
        {"A": "A soberania dos Estados continuou existindo; a Declaração não a superou, só criou parâmetros comuns.",
         "C": "Guerras continuaram (Guerra Fria, Coreia, Vietnã); a Declaração não reduziu diretamente a violência bélica.",
         "D": "A Declaração combate a impunidade, não a possibilita.",
         "E": "Não trata de choques entre civilizações."},
        "Direitos humanos universais = proteção a **todas as pessoas**, sobretudo as mais expostas a violações.",
        *ff(84)[:1],
        [cl(HIS, ORG, POS, "Declaração Universal dos Direitos Humanos (1948) e a ONU"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Proteção internacional de grupos vulneráveis")],
        "**Objetivo:** reconhecer o significado da Declaração de 1948.\n\n**O que facilita:** foi uma das questões mais fáceis da prova.\n\n**O que dificulta:** A pode atrair quem associa direitos humanos a limites à soberania."
        + inep(84),
        "Leia com a turma alguns artigos da Declaração e peça que identifiquem situações atuais em que esses direitos são violados.",
        "A Declaração completou 75 anos em 2023; conflitos e crises de refugiados mantêm a discussão sobre sua efetividade.",
        *ff(84)[1:]),
    "85": mc(
        "Imagem: um muro pintado no Chile, no fim dos anos 1970, com a frase \"**Nuestra cultura no cabe en sus museos**\" (nossa cultura não cabe nos seus museus), entre fotos emolduradas de pessoas indígenas.\n\nA pergunta: a imagem expressa um conflito entre culturas e sua presença em museus decorrente de quê?",
        "Quem decide o que entra num museu define qual cultura é guardada e exibida. A frase denuncia que os museus (\"seus\", de outros) não representam os povos indígenas como eles querem: o conflito decorre da **definição dos critérios de criação de acervos**. Resposta **B**.",
        {"A": "O mercado de arte não é o tema; a frase fala de quem é representado nos museus.",
         "C": "A crítica não é à falta ou ao excesso de museus, mas a quem os define.",
         "D": "O problema não é o acesso do público às exposições, mas quem escolhe o que é exposto.",
         "E": "A fragmentação de territórios não aparece na imagem nem na frase."},
        "\"**Sus** museos\" = museus dos outros. Quem escolhe o que entra no acervo?",
        *ff(85)[:1],
        [cl(ART, "Produção e recepção de textos artísticos", "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte de rua indígena e crítica aos museus no Chile"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Patrimônio cultural, museus e representação dos povos indígenas")],
        "**Objetivo:** interpretar a crítica à representação de culturas em museus.\n\n**O que facilita:** a frase do muro é direta.\n\n**O que dificulta:** o comando é abstrato e várias alternativas tratam de museus; foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(85),
        "Visite (presencial ou virtualmente) um museu e peça que a turma observe: que povos aparecem? Quem fala sobre eles? Eles próprios participam?",
        "Museus de vários países devolvem peças indígenas e africanas (no Brasil, o manto tupinambá voltou da Dinamarca em 2024), debate ligado à frase do muro.",
        *ff(85)[1:]),
    "86": mc(
        "Texto de Marc Ferro: o inglês **Francis Drake**, em guerra de pirataria contra a Espanha, roubou tropas de mulas que levavam o **ouro do Peru** ao Panamá. Com a cumplicidade da rainha Elizabeth I, voltou a saquear as costas do Chile e do Peru e, em Ternate, ofereceu proteção a um sultão contra os portugueses, criando o primeiro entreposto inglês ultramarino.\n\nA pergunta: a tática adotada pela Inglaterra no século XVI foi o meio encontrado para quê?",
        "Sem colônias na América, a Inglaterra apoiou corsários que **saqueavam o ouro e a prata** levados pela Espanha das Américas. A pirataria oficial foi o meio de **conquistar as riquezas dos territórios americanos**. Resposta **B**.",
        {"A": "A economia mercantil inglesa não estava em queda para ser \"restabelecida\"; a pirataria visava riquezas alheias.",
         "C": "A pirataria não legalizava nada; atacava as possessões ibéricas.",
         "D": "Ao contrário, a pirataria criava conflito com a Espanha, uma potência europeia.",
         "E": "O entreposto em Ternate é consequência ocasional; a tática central do texto é o saque do ouro americano."},
        "\"Roubou\", \"saqueia\", \"ouro do Peru\": a pirataria buscava as **riquezas da América** controladas pela Espanha.",
        *ff(86)[:1],
        [cl(HIS, HISC, "Idade Moderna", "Pirataria inglesa (corsários) contra o império espanhol no século XVI"),
         cl(HIS, EST, "Diferentes formas de organização da produção", "Disputa pelos metais preciosos americanos no mercantilismo")],
        "**Objetivo:** compreender a pirataria como estratégia da Inglaterra para acessar as riquezas americanas.\n\n**O que facilita:** o texto cita o roubo do ouro do Peru.\n\n**O que dificulta:** E pode atrair por causa do entreposto em Ternate. Foi uma questão difícil, segundo os dados do INEP."
        + com_fonte("pela leitura: as ações descritas (roubo do ouro do Peru, saque das costas do Chile e do Peru) têm como alvo as riquezas americanas sob domínio espanhol",
                    "pelo contexto histórico: sem colônias próprias na América no século XVI, a Inglaterra usou corsários com apoio da Coroa para desviar metais preciosos espanhóis; as outras alternativas não descrevem esse objetivo", "B")
        + inep(86),
        "Mostre num mapa a viagem de circum-navegação de Drake (1577-1580) e marque os pontos de saque e o entreposto em Ternate.",
        "A pirataria moderna (no Golfo de Áden e no Golfo da Guiné) e a pirataria digital mantêm o termo vivo, agora sem apoio oficial de Estados.",
        *ff(86)[1:]),
    "87": mc(
        "Texto do Ministério do Trabalho e Emprego: em 2014, o MTE fez 248 ações fiscais e resgatou 1 590 trabalhadores em situação **análoga à de escravo**. O enfrentamento envolveu **parcerias inéditas**, com ações fiscais junto ao Ministério da Defesa, ao Exército, ao Ibama e ao ICMBio.\n\nA pergunta: qual estratégia o texto defende para reduzir o problema?",
        "O texto destaca as parcerias entre o MTE e outros órgãos (Defesa, Exército, Ibama, ICMBio). A estratégia é **articular os órgãos públicos**. Resposta **A**.",
        {"B": "O texto não fala do Legislativo.",
         "C": "Multas não são mencionadas como estratégia.",
         "D": "O texto não trata de limitar a autonomia das empresas.",
         "E": "Pesquisas acadêmicas não são citadas."},
        "\"Parcerias inéditas\" entre ministérios e institutos = **articulação** de órgãos públicos.",
        *ff(87)[:1],
        [cl(SOC, SOCC, "Trabalho e sociedade", "Trabalho análogo ao de escravo e fiscalização do Estado"),
         cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Ação integrada de órgãos públicos na defesa de direitos")],
        "**Objetivo:** identificar a estratégia institucional descrita no texto.\n\n**O que facilita:** a lista de órgãos parceiros.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova."
        + com_fonte("pela leitura: o texto enfatiza as \"parcerias inéditas\" entre MTE, Defesa, Exército, Ibama e ICMBio",
                    "por eliminação: Legislativo, multas, limitação de empresas e pesquisas acadêmicas não aparecem no texto", "A")
        + inep(87),
        "Peça que a turma pesquise a \"Lista Suja\" do trabalho escravo e discuta por que órgãos ambientais participam das fiscalizações (desmatamento e carvoarias).",
        "O Brasil continua resgatando milhares de pessoas em condições análogas à escravidão por ano, inclusive em vinícolas, fazendas e oficinas de costura.",
        *ff(87)[1:]),
    "88": mc(
        "Texto de *O Globo*: o **bônus demográfico** é o período em que, com a queda do número de filhos por mulher, a estrutura da população favorece o crescimento econômico: há proporcionalmente **menos crianças** e o percentual de **idosos ainda não é alto** (ou seja, muitos em idade de trabalhar).\n\nA pergunta: que ação do Estado contribui para aproveitar o bônus demográfico?",
        "O bônus é ter muita gente em idade ativa. Para que isso vire crescimento, essas pessoas precisam ser produtivas: educação e **qualificação da mão de obra**. Resposta **C**.",
        {"A": "Atrair imigrantes aumenta a população ativa, mas o bônus já oferece essa população; o desafio é torná-la produtiva.",
         "B": "Mais impostos não tornam a população ativa mais produtiva.",
         "D": "Receber exilados políticos é questão humanitária, não estratégia econômica para o bônus.",
         "E": "Conceder aposentadorias tira pessoas da população ativa, o contrário do aproveitamento do bônus."},
        "Bônus demográfico = muita gente em idade de trabalhar. Aproveitar = **preparar** essas pessoas para trabalhar bem.",
        *ff(88)[:1],
        [cl(GEO, GEOC, "População e demografia", "Bônus demográfico e transição demográfica no Brasil"),
         cl(GEO, EST, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Qualificação da força de trabalho e crescimento econômico")],
        "**Objetivo:** relacionar estrutura etária e políticas públicas.\n\n**O que facilita:** o texto define bem o bônus.\n\n**O que dificulta:** A pode atrair quem pensa só em aumentar a população ativa."
        + com_fonte("pela leitura: se a vantagem é ter muitas pessoas em idade ativa, o aproveitamento depende de torná-las produtivas, o que exige qualificação",
                    "pela lógica econômica de cada alternativa: impostos, exilados e aposentadorias não aumentam a produtividade da população ativa, e imigrantes só somam pessoas a um grupo que já é grande", "C")
        + inep(88),
        "Mostre pirâmides etárias do Brasil de 1980, 2020 e a projeção para 2060 e discuta: até quando dura o bônus?",
        "O Censo 2022 mostrou o envelhecimento acelerado da população brasileira, sinal de que a janela do bônus demográfico está se fechando.",
        *ff(88)[1:]),
    "89": mc(
        "Notícia da BBC: os moradores de **Utqiagvik**, pequena cidade no extremo norte do **Alasca**, viram o último pôr do sol de 2018 em 18 de novembro e só voltaram a ver o Sol em 23 de janeiro de 2019, passando cerca de dois meses quase no escuro.\n\nA pergunta: o fenômeno está relacionado à posição geográfica condicionada por qual fator?",
        "Utqiagvik fica acima do **Círculo Polar Ártico**. Por causa da inclinação do eixo da Terra, regiões de **latitude** muito alta passam parte do inverno sem o Sol nascer (noite polar). Resposta **D**.",
        {"A": "Continentalidade (distância do mar) afeta a amplitude térmica, não a duração do dia.",
         "B": "Maritimidade (proximidade do mar) também afeta temperatura e umidade, não a luz do dia.",
         "C": "Longitude define o fuso horário, não a duração do dia e da noite.",
         "E": "Altitude afeta temperatura e pressão, não a ocorrência da noite polar."},
        "Dias e noites de duração extrema = regiões **polares** = alta **latitude**.",
        *ff(89)[:1],
        [cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Latitude, inclinação do eixo terrestre e noite polar"),
         cl(GEO, "Representação espacial", "Projeções cartográficas", "Coordenadas geográficas: latitude e longitude")],
        "**Objetivo:** relacionar a noite polar à latitude.\n\n**O que facilita:** o Alasca é conhecido como região polar.\n\n**O que dificulta:** C pode confundir quem troca latitude por longitude."
        + com_fonte("pela posição: Utqiagvik está acima do Círculo Polar Ártico, onde ocorre a noite polar no inverno",
                    "pelo funcionamento dos fatores: continentalidade, maritimidade e altitude alteram temperatura, e a longitude define fusos; só a latitude, combinada com a inclinação do eixo, muda a duração do dia", "D")
        + inep(89),
        "Use uma lanterna e um globo inclinado para simular a iluminação no solstício de dezembro e localizar onde não amanhece.",
        "O aquecimento do Ártico, que esquenta mais rápido que o resto do planeta, afeta diretamente comunidades como Utqiagvik.",
        *ff(89)[1:]),
    "90": mc(
        "Texto de C. W. Porto-Gonçalves: \"A fome não é um problema técnico, pois ela não se deve à falta de alimentos, isso porque a fome convive hoje com as condições materiais para resolvê-la.\"\n\nA pergunta: o problema alimentar tem dimensão política por estar associado a quê?",
        "Se há comida suficiente e mesmo assim há fome, o problema é **quem consegue comprar** os alimentos. A fome depende de como a riqueza é distribuída: do **padrão de distribuição de renda**. Resposta **B**.",
        {"A": "Produtividade é questão técnica; o texto diz que a fome não é problema técnico.",
         "C": "Armazenamento também é questão técnica.",
         "D": "O argumento do crescimento populacional (malthusiano) é negado pelo texto: há condições para alimentar todos.",
         "E": "Custo de escoamento é questão técnica e logística."},
        "\"Não é um problema técnico\": elimine tudo o que é técnico (produtividade, armazenamento, transporte, população). Sobra a **renda**.",
        *ff(90)[:1],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Fome como problema de acesso e distribuição de renda"),
         cl(SOC, SOCC, "Desigualdade e estratificação social", "Insegurança alimentar e desigualdade")],
        "**Objetivo:** reconhecer a dimensão política da fome.\n\n**O que facilita:** o texto nega a explicação técnica.\n\n**O que dificulta:** D atrai quem conhece a teoria malthusiana."
        + inep(90),
        "Mostre dados de produção de alimentos no Brasil e de insegurança alimentar e peça que a turma explique como os dois coexistem.",
        "O Brasil saiu do Mapa da Fome da ONU em 2025, depois de voltar a ele em 2022, o que mostra como políticas de renda afetam a fome.",
        *ff(90)[1:]),
}

salvar(PROVA, F)

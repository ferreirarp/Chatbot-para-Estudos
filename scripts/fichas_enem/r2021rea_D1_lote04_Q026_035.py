#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 26 a 35 (a 34 foi anulada)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D1_CD1"
POR, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
TX = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
PA = "Produção e recepção de textos artísticos"
PC = "Estudo das práticas corporais"
DIG = "Estudo dos gêneros digitais"
GRA = "Gramática da língua portuguesa (complemento)"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
K = "https://old.kuadro.com.br/gabarito/enem%20ppl/2021/portugues/"


def kq(chave, caminho, desc):
    novo(chave, f"ENEM PPL 2021: {desc}, resolução comentada (Kuadro)", K + caminho, "comentario")
    return K + caminho


u26 = kq("k26", "enem-ppl-2021-no-cobra-assinatura-no-cobra-para-fa/72342", "como o WhatsApp ganha dinheiro")
u27 = kq("k27", "enem-ppl-2021-seja-por-meio-de-uma-conversa-uma-me/72344", "inclusão digital")
u28 = kq("k28", "enem-ppl-2021-bola-na-rede-futebol-de-vrzea-pelada/72346", "Bola na rede (nomes da pelada)")
u29 = kq("k29", "enem-ppl-2021-piquititim-se-eu-fosse-um-passarim-d/72348", "canção Piquititim")
u30 = kq("k30", "enem-ppl-2021-agora-sei-que-a-minha-lngua-a-lngua-/72349", "Libras e língua portuguesa")
u31 = kq("k31", "enem-ppl-2021-amor-na-escola-duas-da-madrugada-o-c/72350", "crônica Amor na escola")
u32 = kq("k32", "enem-ppl-2021-uma-coisa-ningum-discute-se-zacarias/72352", "O pirotécnico Zacarias, de Murilo Rubião")
u33 = kq("k33", "enem-ppl-2021-o-bom-crioulo-com-efeito-bom-crioulo/72354", "O Bom-Crioulo, de Adolfo Caminha")
u34 = kq("k34", "enem-ppl-2021-anulado-nesse-sentido-que-se-defende/72355", "questão anulada sobre educação física e grupos oprimidos")
u35 = kq("k35", "enem-ppl-2021-hausmann-r-o-crtico-de-arte-litograf/72356", "O crítico de arte, de Raoul Hausmann")
AS34 = "https://plataformaassaad.com.br/?p=19096"
novo("as34", "Questão 34, caderno azul do ENEM PPL 2021 (Plataforma Assaad)", AS34, "comentario")
EST = "https://vestibulares.estrategia.com/portal/noticias/questao-anulada-enem-2021-reaplicacao/"
novo("est34", "Enem 2021: Inep anula questão da reaplicação (Estratégia Vestibulares)", EST, "artigo")
RUB = "https://en.wikipedia.org/wiki/Murilo_Rubi%C3%A3o"
novo("rubiao", "Murilo Rubião (Wikipédia, em inglês)", RUB, "wikipedia")
BRI = "https://www.britannica.com:443/topic/Art-Critic-photomontage-by-Hausmann"
novo("hausmann", "Art Critic, fotomontagem de Raoul Hausmann (Encyclopaedia Britannica, em inglês)", BRI, "artigo")

F = {
    "26": mc(
        "Reportagem do UOL: o WhatsApp **não cobra assinatura, download nem tem anúncios**. Então, como ganha dinheiro, e por que o Facebook pagou R$ 19 bilhões por ele em 2014? Especialistas apontam o **big data** (grandes volumes de dados digitais): com mais informações, a empresa analisa melhor o comportamento dos usuários. Desde 2016 o WhatsApp **compartilha dados** com o Facebook, sobretudo para **otimizar a recomendação de publicidade**, a maior fonte de receita do grupo.\n\nA pergunta: em que se fundamentam essas estratégias de lucro indireto?",
        "O lucro não vem do app em si, mas dos **dados dos usuários**, que permitem direcionar anúncios em outras plataformas do grupo. O texto mostra que, hoje, **informação vale dinheiro**. Resposta **D**.",
        {"A": "Analisar o comportamento dos usuários é um meio; o texto não fala de reconhecer uma **mudança** desse comportamento.",
         "B": "O texto não fala em monopolizar o mercado; explica o valor dos dados.",
         "C": "A compra não é apresentada como aposta arriscada em concorrente, e sim como forma de obter dados.",
         "E": "A gratuidade é o ponto de partida do mistério, não o fundamento do lucro; o texto não discute impacto social."},
        "Quando um serviço é **gratuito**, pergunte: o que a empresa ganha com isso? Muitas vezes, **seus dados**.",
        [rec("k26", "correta", "Kuadro")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Big data e o modelo de negócio de aplicativos gratuitos"),
         cl(POR, TX, LEIT, "Reportagem sobre a compra do WhatsApp pelo Facebook")],
        "**Objetivo:** compreender o papel dos dados na economia digital.\n\n**O que facilita:** o texto explica \"big data\" e diz onde está o faturamento (publicidade).\n\n**O que dificulta:** E pega a gratuidade, que é real, mas é o problema e não a explicação.\n\n**Dados do INEP:** habilidade H28 (reconhecer a função e o impacto social das diferentes tecnologias da comunicação e informação); dificuldade mediana (cerca de 567 pontos).",
        "Peça que os alunos abram as configurações de privacidade de um aplicativo que usam e listem que dados ele coleta. Discuta a frase \"se o produto é de graça, o produto é você\".",
        "A Lei Geral de Proteção de Dados (LGPD) e as multas aplicadas a grandes plataformas por uso indevido de dados mostram a atualidade do tema.",
        recp("k26"),
        (u26,)),
    "27": mc(
        "Texto do Instituto de Referência em Internet e Sociedade sobre **inclusão digital**. Ter computador e acesso à internet é o primeiro passo, mas **saber usá-la e se comunicar** é questão social mais profunda. Estar conectado é **estabelecer comunicação com o outro**, que pode viver em contextos muito diferentes. Por isso, é preciso considerar, na linguagem e nos conteúdos, **todas as diferenças**, e **pensar no lugar do outro**: nem sempre o modo como fazemos posts e vídeos é acessível a todos.\n\nA pergunta: como o texto amplia o conceito de inclusão digital?",
        "O conceito comum de inclusão digital é ter acesso ao aparelho e à rede. O texto vai além: incluir é produzir linguagem e conteúdo pensando em **quem vai receber**, reconhecendo que a perspectiva do outro é diferente. Ou seja, **vincula o uso da linguagem e do conteúdo ao reconhecimento do interlocutor**. Resposta **A**.",
        {"B": "O acesso aos aparelhos é o conceito tradicional, que o texto chama de \"primeiro passo\"; não é a ampliação.",
         "C": "A infraestrutura é citada, mas o foco da ampliação é a comunicação com o outro.",
         "D": "O texto cita posts, imagens e vídeos, mas não descreve o aspecto multimídia como tema.",
         "E": "O texto até questiona a distinção entre on-line e off-line (\"se é que podemos fazer essa distinção\"); não as compara."},
        "\"Ampliar um conceito\" = ir **além** do sentido comum. Ache no texto o \"mas\" que marca essa passagem.",
        [rec("k27", "correta", "Kuadro")],
        [cl(POR, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Inclusão digital e acessibilidade da linguagem"),
         cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "Pensar no interlocutor ao produzir conteúdo na internet")],
        "**Objetivo:** reconhecer a ampliação de um conceito num texto expositivo-argumentativo.\n\n**O que facilita:** o texto repete a ideia de \"pensar no lugar do outro\".\n\n**O que dificulta:** B e C estão no texto, mas como o conceito **antigo**.\n\n**Dados do INEP:** habilidade H29 (identificar pela análise de suas linguagens as tecnologias da comunicação e informação); fácil (cerca de 556 pontos).",
        "Mostre recursos de acessibilidade (legenda em vídeos, descrição de imagens com #PraCegoVer, contraste de cores) e peça que os alunos refaçam um post da escola tornando-o acessível.",
        "Recursos de acessibilidade digital, como audiodescrição e legendas automáticas, viraram exigência legal em muitos serviços e tema de campanhas nas redes.",
        recp("k27"),
        (u27,)),
    "28": mc(
        "Texto da revista *Retratos*, do IBGE: **\"Futebol de várzea, pelada, baba, racha, rachão. Os nomes podem ser diferentes em cada pedaço do Brasil, mas bater uma bolinha é mesmo uma paixão nacional\"**. A PNAD 2015 mostrou o futebol como a modalidade mais praticada, com 15,3 milhões de adeptos, a maioria sem pretensão profissional.\n\nA pergunta: o que fica evidente com os diferentes nomes para a partida?",
        "Se cada região tem seu próprio nome para a partida informal de futebol, é porque **o futebol é praticado em todo o país**. A própria frase do texto liga os nomes regionais à \"paixão nacional\". Resposta **B**.",
        {"A": "O texto não fala de torcedores exaltando times; fala de quem joga por diversão.",
         "C": "Reaproximar amigos aparece no fim do texto, mas não é o que os nomes diferentes mostram.",
         "D": "O texto não fala de campeonatos; fala de jogo informal.",
         "E": "Os nomes variam, mas o texto não diz que cada região joga com um estilo próprio."},
        "**Variação regional** de vocabulário mostra que a prática existe em várias regiões.",
        [rec("k28", "correta", "Kuadro")],
        [cl(POR, ASP, REG, "Variação regional do vocabulário: pelada, baba, racha"),
         cl(EF, PC, "o esporte", "Futebol como prática de lazer em todo o Brasil")],
        "**Objetivo:** relacionar variação lexical regional a um fenômeno cultural.\n\n**O que facilita:** a frase do texto já faz a ligação (\"nomes diferentes... paixão nacional\").\n\n**O que dificulta:** E confunde variação de **nome** com variação de **estilo de jogo**.\n\n**Dados do INEP:** habilidade H25 (identificar, em textos de diferentes gêneros, as marcas linguísticas que singularizam as variedades linguísticas sociais, regionais e de registro); fácil (cerca de 561 pontos).",
        "Faça um mapa da turma: como cada família chama a pelada, o pão francês, a mandioca? Depois, relacione a variação de vocabulário com a extensão do território brasileiro.",
        "O futebol de várzea segue vivo nas periferias e ganhou documentários e campeonatos com grande público; o futebol feminino amador também cresceu nos últimos anos.",
        recp("k28"),
        (u28,)),
    "29": mc(
        "Letra da canção **\"Piquititim\"**: \"Se eu fosse um **passarim** / Destes bem avoadô / Destes bem **piquititim** / Assim que nem beija-flor / Avoava do **gaim** [...] / Mode beijá seus **beicim** / [...] Com um fio do seu **cabelim** / [...] Eu fazia nosso **nin** / [...] Em **poquim** tempo dispoiz / Nóis largava de ser dois / Pra ser quatro, cinco ou seis\".\n\nA pergunta: qual estratégia linguística predomina na marca regional da letra?",
        "O traço mais repetido é a **redução da sílaba final** dos diminutivos: passarinho → passarim, pequenininho → piquititim, galhinho → gaim, beicinho → beicim, cabelinho → cabelim, ninho → nin, pouquinho → poquim. Esse traço, típico do falar caipira/mineiro, aparece em quase todos os versos e organiza as rimas. Resposta **B**.",
        {"A": "Há um caso sem concordância nominal (\"nas grimpinha\"), mas é pontual; \"seus beicim\" e outros seguem a forma da letra.",
         "C": "Beija-flor e passarinho aparecem, mas o vocabulário de fauna não é a marca regional do texto.",
         "D": "\"Nóis largava\" mostra concordância verbal variável, mas é um caso isolado.",
         "E": "A queda do R final aparece (avoadô, beijá), mas em poucas palavras; a redução de \"-inho\" é muito mais frequente."},
        "\"Predominante\" = o traço que **mais se repete**. Conte as ocorrências de cada fenômeno.",
        [rec("k29", "correta", "Kuadro")],
        [cl(POR, ASP, REG, "Variedade regional caipira/mineira em letra de canção"),
         cl(POR, GRA, "Morfologia (classes de palavras)", "Redução do sufixo diminutivo -inho em -im")],
        "**Objetivo:** identificar o traço linguístico predominante numa variedade regional.\n\n**O que facilita:** as rimas em \"-im\" chamam atenção.\n\n**O que dificulta:** os distratores A, D e E descrevem fenômenos **que existem** na letra, mas são menos frequentes. É preciso comparar quantidades.\n\n**Dados do INEP:** habilidade H25 (identificar as marcas linguísticas que singularizam as variedades linguísticas sociais, regionais e de registro); dificuldade mediana (cerca de 590 pontos).",
        "Peça que os alunos montem uma tabela com três colunas (palavra na canção / forma padrão / fenômeno) e contem quantas vezes cada fenômeno aparece. A contagem mostra o que é \"predominante\".",
        "A música sertaneja e caipira, que usa essas marcas regionais, está entre os gêneros mais ouvidos do país, o que leva variedades regionais para todo o Brasil.",
        recp("k29"),
        (u29,)),
    "30": mc(
        "Depoimentos de surdos reunidos por Ronice Quadros. Um diz: **\"Agora sei que a minha língua é a língua de sinais. Agora sei também que o português me convém\"**: quer ensinar português a alunos surdos para terem **mais poder de negociação com os ouvintes**. Outro: **\"Eu me sinto bilíngue\"**: conversa com surdos em Libras e com ouvintes em português; se não o entendem, escreve.\n\nA pergunta: o que os depoimentos revelam sobre o contato entre Libras e português?",
        "Os surdos usam **cada língua para uma função**: a Libras é a língua própria, de identidade e de conversa com outros surdos; o português serve para interagir com os ouvintes e ganhar \"poder de negociação\". As duas línguas **se complementam** nos efeitos sociais e interativos. Resposta **A**.",
        {"B": "A comunicação não é conduzida só pelas regras do português; com outros surdos, vale a Libras.",
         "C": "A dificuldade de articulação (\"voz de surdo\") é do português falado, não ameaça a Libras.",
         "D": "A Libras é reconhecida como \"minha língua\", mas os depoimentos valorizam também o português; não há preferência exclusiva.",
         "E": "O \"poder de negociação\" é interacional e social; o texto não fala em distinção econômica."},
        "Quando o texto mostra **cada língua com uma função**, a ideia é de **complementaridade**, não de disputa.",
        [rec("k30", "correta", "Kuadro")],
        [cl(POR, ASP, REG, "Bilinguismo Libras-português e funções sociais de cada língua"),
         cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "Interação entre surdos e ouvintes")],
        "**Objetivo:** compreender a relação entre Libras e português na vida de pessoas surdas.\n\n**O que facilita:** \"Eu me sinto bilíngue\" e \"o português me convém\".\n\n**O que dificulta:** D é sedutora, porque o primeiro depoimento começa afirmando a Libras como \"minha língua\".\n\n**Dados do INEP:** habilidade H26 (relacionar as variedades linguísticas a situações específicas de uso social); fácil (cerca de 507 pontos).",
        "Convide um intérprete ou uma pessoa surda para conversar com a turma, ou ensine alguns sinais básicos de Libras. Explique que a Libras é língua oficial reconhecida pela Lei 10.436/2002, com gramática própria.",
        "A Libras ganhou espaço em transmissões oficiais e em campanhas, e a educação bilíngue de surdos passou a ser modalidade de ensino própria na LDB a partir de 2021.",
        recp("k30"),
        (u30,)),
    "31": mc(
        "Texto **\"Amor na escola\"**, de C. Guerra: \"Duas da madrugada. O casal que discute no andar de baixo está tentando aprender. Eles pensavam que era só vestir branco, caprichar na decoração e fazer os convites chegarem a tempo. Mas não. Na escola, até logaritmo nos foi ensinado. [...] Mas **nada nos foi dito sobre o amor**.\"\n\nA pergunta: que recurso identifica o texto como crônica?",
        "A crônica parte de um **fato do cotidiano** (aqui, a briga de um casal de vizinhos ouvida de madrugada) para fazer uma reflexão (a escola ensina tudo, menos o amor). Esse ponto de partida banal é o traço do gênero. Resposta **A**.",
        {"B": "Marcar o horário é recurso de muitos gêneros (conto, notícia, diário); não identifica a crônica.",
         "C": "Localizar o espaço também existe em qualquer narrativa.",
         "D": "A enumeração de conteúdos escolares é um recurso de estilo do texto, não um traço do gênero.",
         "E": "O uso de \"mas\" organiza a argumentação, mas não define o gênero."},
        "**Crônica** = texto curto que parte de um **fato do dia a dia** para comentar a vida, com tom leve ou reflexivo.",
        [rec("k31", "correta", "Kuadro")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Características da crônica: o cotidiano como ponto de partida"),
         cl(POR, TX, "modos de organização da composição textual", "Narração e reflexão na crônica")],
        "**Objetivo:** reconhecer o traço definidor do gênero crônica.\n\n**O que facilita:** o fato cotidiano é evidente.\n\n**O que dificulta:** os distratores são recursos verdadeiros do texto, mas não exclusivos da crônica.\n\n**Dados do INEP:** habilidade H1 (identificar as diferentes linguagens e seus recursos expressivos como elementos de caracterização dos sistemas de comunicação); fácil (cerca de 514 pontos).",
        "Peça que cada aluno observe uma cena banal do dia (fila, ônibus, intervalo) e escreva uma crônica de dez linhas que termine numa reflexão.",
        "Discussões sobre educação socioemocional nas escolas retomam a provocação do texto: a escola deve ensinar a lidar com relações e sentimentos?",
        recp("k31"),
        (u31,)),
    "32": mc(
        "Início do conto **\"O pirotécnico Zacarias\"**, de Murilo Rubião. O narrador diz: \"se Zacarias morreu, o seu corpo não foi enterrado\". Ele é o único que poderia informar, mas os companheiros fogem quando o veem. E conclui, com toda a calma: **\"Em verdade morri [...]. Por outro lado, também não estou morto, pois faço tudo o que antes fazia e, devo dizer, com mais agrado\"**.\n\nA pergunta: em que se manifesta a singularidade com que o autor explora o absurdo?",
        "O absurdo é enorme (o narrador é um morto que continua vivendo), mas ele o conta com **naturalidade**, sem espanto, num tom quase banal (\"devo dizer, com mais agrado\"). Essa **expressão direta e natural de uma situação insólita** é a marca do fantástico de Rubião. Resposta **A**.",
        {"B": "O relato não é denso nem introspectivo; é leve, quase irônico.",
         "C": "O trecho segue uma ordem simples; o paradoxo é morto-vivo, não de organização temporal.",
         "D": "A falta de emoção existe, mas o evento não é tratado como angustiante pelo narrador; o que marca o trecho é a naturalidade do relato.",
         "E": "Narrador e personagem são a mesma pessoa (Zacarias narra em 1ª pessoa); não há alternância de pontos de vista."},
        "No **realismo fantástico** de Rubião, o estranho é contado como se fosse **normal**. Repare no tom calmo do narrador.",
        [rec("k32", "correta", "Kuadro"), rec("rubiao", "analise", "Wikipédia")],
        [cl(POR, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Narrativa fantástica: naturalidade diante do insólito em Murilo Rubião"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Narrador-personagem morto em primeira pessoa")],
        "**Objetivo:** reconhecer o procedimento típico do fantástico de Murilo Rubião.\n\n**O que facilita:** o tom tranquilo do narrador é perceptível.\n\n**O que dificulta:** D descreve parte do efeito (falta de emotividade), e quem acha o evento \"angustiante\" cai nela. Mas o narrador não vive o fato como angústia; ele o relata com naturalidade.\n\n**Dados do INEP:** habilidade H16 (relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário); difícil (cerca de 640 pontos).",
        "Compare com o início de *A metamorfose*, de Kafka (\"Gregor Samsa acordou transformado num inseto\") e com *Memórias póstumas de Brás Cubas*. Peça que os alunos escrevam um parágrafo narrando algo impossível em tom natural.",
        "O realismo fantástico latino-americano segue popular em adaptações para séries e filmes, como a de *Cem anos de solidão*, de García Márquez.",
        recp("k32", "rubiao"),
        (u32, RUB)),
    "33": mc(
        "Trecho de **O Bom-Crioulo** (1895), de Adolfo Caminha. Bom-Crioulo, marinheiro negro, é descrito como homem robusto, com a \"resistência do bronze\". **A chibata não lhe fazia mossa**; tinha \"costas de ferro\". Já iam **cinquenta chibatadas** e ninguém ouvira um gemido; nas costas negras, as marcas se cruzavam como teia de aranha. Marinheiros e oficiais olhavam \"cheios de interesse\". Só aos **cento e cinquenta** golpes apareceu o sangue.\n\nA pergunta: como a cena de tortura reproduz as concepções cientificistas e deterministas do Naturalismo?",
        "O narrador apresenta a resistência de Bom-Crioulo como algo **do corpo** (bronze, ferro, hércules), quase uma característica natural de sua raça. Essa \"resistência inata\" faz a violência parecer suportável e normal: é a visão determinista da época, que naturalizava a **exploração e o castigo de pessoas negras**. Resposta **A**.",
        {"B": "Não há defesa de uma atitude moral de superação; a resistência é descrita como física, quase de máquina.",
         "C": "O trecho não apresenta o ser humano como predador; a plateia olha com interesse, mas o foco é o corpo que resiste.",
         "D": "Há descrição detalhada do corpo, mas o objetivo não é \"identificar\" a raça, que já é conhecida; é mostrar a resistência atribuída a ela.",
         "E": "O texto não fala de sobrevivência da espécie nem de organismos saudáveis versus doentes."},
        "No Naturalismo, o comportamento é explicado por **raça, meio e momento**. Veja a que o narrador atribui a resistência do personagem.",
        [rec("k33", "correta", "Kuadro")],
        [cl(POR, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Naturalismo e determinismo racial em O Bom-Crioulo"),
         cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Cientificismo na prosa naturalista")],
        "**Objetivo:** reconhecer as concepções deterministas do Naturalismo na construção de uma cena.\n\n**O que facilita:** as metáforas de bronze e ferro.\n\n**O que dificulta:** D também fala de raça e de observação do corpo, e B pode parecer elogio à força do personagem. O gabarito oficial é A, que destaca a **naturalização da violência** a partir de uma suposta resistência inata.\n\n**Dados do INEP:** habilidade H17 (reconhecer a presença de valores sociais e humanos no patrimônio literário nacional); dificuldade mediana (cerca de 600 pontos).",
        "Relacione o trecho à Revolta da Chibata (1910), liderada pelo marinheiro João Cândido contra os castigos físicos na Marinha. Discuta como teorias raciais do século XIX justificavam a violência.",
        "A Revolta da Chibata e a figura de João Cândido, o \"Almirante Negro\", seguem lembradas em debates sobre reparação histórica e racismo nas instituições, inclusive nas Forças Armadas.",
        recp("k33"),
        (u33,)),
    "34": mc(
        "Trecho de livro organizado por Neira, Nunes e Lima: defende-se **valorizar e incluir as vozes dos grupos oprimidos**, que deixam de ser silenciadas e ganham espaço no currículo, **superando visões etnocêntricas e homogeneizantes**. Na educação física, isso significa estudar as **manifestações corporais de diversos grupos culturais**, sem hierarquizá-las.\n\nO comando pedia uma atividade que (pelo sentido do texto) supere a visão homogeneizante e dê voz aos grupos oprimidos. Alternativas: A) fundamentos do futebol; B) rotina de ginástica; C) técnicas do voleibol; D) estudo da inserção do **skate** na cultura brasileira; E) olimpíadas escolares.\n\n**Atenção: esta questão foi ANULADA pelo INEP.**",
        "A questão foi **anulada** e não tem gabarito oficial. Pelo texto, a atividade que mais se aproxima da proposta é a **D**: estudar como o **skate**, prática nascida em grupos jovens e urbanos por muito tempo marginalizados, se inseriu na cultura brasileira. É a leitura apontada por resoluções (como a da Plataforma Assaad), **não um gabarito**. Fundamentos de futebol, ginástica, vôlei e olimpíadas escolares reforçam esportes já hegemônicos e a lógica do rendimento.",
        {"A": "Treinar fundamentos de futebol trabalha o esporte mais hegemônico do país pela técnica, sem dar voz a grupos silenciados.",
         "B": "Uma rotina de ginástica foca o condicionamento, não a diversidade cultural das práticas corporais.",
         "C": "Desenvolver técnicas do vôlei é ensino esportivo tradicional, centrado no gesto técnico.",
         "D": "É a alternativa que as resoluções indicam como mais coerente com o texto (estudo cultural de uma prática antes marginalizada); como a questão foi anulada, não há gabarito oficial.",
         "E": "Olimpíadas escolares seguem a lógica competitiva dos esportes institucionalizados, o oposto da não hierarquização."},
        "Mesmo anulada, a questão treina uma ideia cobrada no ENEM: na educação física, **valorizar práticas de grupos culturais diversos** sem colocar umas acima das outras.",
        [rec("k34", "analise", "Kuadro"), rec("as34", "correta", "Plataforma Assaad"), rec("est34", "analise", "Estratégia Vestibulares")],
        [cl(EF, PC, "o corpo no mundo dos símbolos e como produção da cultura", "Currículo multicultural: práticas corporais de grupos silenciados"),
         cl(EF, PC, "performance corporal e identidades juvenis", "O skate como prática da cultura juvenil urbana")],
        "**Questão anulada.** O microdado do INEP registra a questão 34 como anulada, e o banco não traz gabarito. Segundo noticiou o Estratégia Vestibulares, durante a correção ao vivo da reaplicação a professora Celina Gil apontou que o **enunciado era falho** (o comando \"não faz sentido\" como foi impresso), e o Inep **não informou o motivo** da anulação. No banco desta prova, o comando aparece corrompido (\"uma atividade£visão homogeneizante\"); a ficha reconstrói o sentido pelo texto-base, sem afirmar a redação exata impressa.\n\n**Resposta pretendida segundo resoluções:** D (skate), indicada por comentários como o da Plataforma Assaad; não é gabarito oficial.\n\n**Uso em sala:** a questão serve para discutir o conceito de currículo multicultural na educação física, mas não deve ser usada como item de avaliação.\n\n**Dados do INEP:** habilidade H11 (reconhecer a linguagem corporal como meio de interação social); sem dificuldade calculada, por ter sido anulada.",
        "Use o texto-base (não a questão) para uma pesquisa: cada grupo escolhe uma prática corporal pouco presente na escola (skate, capoeira, jogos indígenas, *breaking*, *slackline*), investiga sua origem e quem a pratica, e apresenta à turma.",
        "O skate estreou nas Olimpíadas de Tóquio (2020, disputada em 2021), com medalhas de Rayssa Leal e Kelvin Hoefler, e o *breaking* estreou em Paris 2024: práticas antes marginalizadas que chegaram ao esporte olímpico.",
        recp("k34", "as34", "est34"),
        (u34, AS34, EST)),
    "35": mc(
        "Obra **O crítico de arte** (1919), de **Raoul Hausmann**: litografia e **fotocolagem**. Uma figura de terno com cabeça grande e rosto deformado (olhos e boca recortados e desenhados de forma grotesca), segurando um lápis enorme, sobre letras gigantes de um cartaz e recortes de jornal e fotos.\n\nA pergunta: o que revelam os procedimentos de composição da obra?",
        "Hausmann foi um dos criadores do **dadaísmo** de Berlim. A colagem de recortes, o rosto grotesco e o título \"O crítico de arte\" **ridicularizam** a figura do crítico, que representava o gosto da arte tradicional e burguesa. É a **visão satírica do artista em relação às convenções da arte burguesa**. Resposta **A**.",
        {"B": "O dadaísmo não buscava reconhecimento social; zombava justamente das instituições que dão esse reconhecimento.",
         "C": "A obra ataca o mundo da crítica e do mercado de arte; não mostra o mercado valorizando a vanguarda.",
         "D": "A obra é deliberadamente feia e grotesca; não busca mostrar beleza.",
         "E": "O alvo da sátira é o crítico (a instituição da arte), não a formação dos novos artistas."},
        "**Dadaísmo** = anti-arte: colagem, deboche, ataque às convenções e à arte \"séria\" e burguesa.",
        [rec("k35", "correta", "Kuadro"), rec("hausmann", "analise", "Encyclopaedia Britannica")],
        [cl(ART, PA, "Artes Visuais", "Dadaísmo: fotomontagem satírica de Raoul Hausmann"),
         cl(ART, PA, "Conteúdos estruturantes das linguagens artísticas", "Colagem e deformação como recursos de crítica")],
        "**Objetivo:** relacionar procedimentos de vanguarda (colagem, deformação) a uma intenção crítica.\n\n**O que facilita:** o rosto grotesco e o título deixam claro o deboche.\n\n**O que dificulta:** é preciso saber um pouco de dadaísmo para ligar a sátira à arte burguesa.\n\n**Dados do INEP:** habilidade H13 (analisar as diversas produções artísticas como meio de explicar diferentes culturas, padrões de beleza e preconceitos); fácil (cerca de 534 pontos).",
        "Apresente o contexto do pós-Primeira Guerra e a *Fonte* de Duchamp. Depois, proponha que os alunos façam uma fotomontagem com revistas velhas satirizando algum padrão atual (de beleza, de sucesso, de consumo).",
        "Memes e montagens satíricas nas redes sociais usam o mesmo princípio da colagem dadaísta: recortar e recombinar imagens para debochar de algo.",
        recp("k35", "hausmann"),
        (u35, BRI)),
}

salvar(PROVA, F)

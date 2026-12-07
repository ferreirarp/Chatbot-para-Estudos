#!/usr/bin/env python3
"""ENEM 2024, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 26 a 35."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_reaplicacao_D1_CD1"
LP = "Língua Portuguesa"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ET = "Estudo do texto"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
COES = "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
GRA = "Gramática da língua portuguesa (complemento)"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-1-questao-{n}"

for n in range(26, 36):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2024 PPL)", MEM.format(n=n), "comentario")
novo("assaad26", "Questão 26 Enem 2024 PPL: resolução comentada (caderno azul)", "https://plataformaassaad.com.br/questao-26-caderno-azul-do-enem-2024-ppl-dia-1/", "comentario")
novo("noticia_be", "Gênero textual notícia (Brasil Escola)", "https://brasilescola.uol.com.br/redacao/genero-textual-noticia.htm", "artigo")
novo("noticia_tm", "Gênero textual notícia (Toda Matéria)", "https://www.todamateria.com.br/genero-textual-noticia/", "artigo")
novo("bandeira", "Manuel Bandeira", "https://pt.wikipedia.org/wiki/Manuel_Bandeira", "wikipedia")
novo("poetica_bandeira", "Poética, de Manuel Bandeira (texto do poema, blog Livros e Saltos)", "https://livrosesaltos.wordpress.com/2020/08/15/poetica-manuel-bandeira-poema-da-semana/", "artigo")
novo("coesao_seu", "Coesão e o possessivo seu (Ciberdúvidas da Língua Portuguesa)", "https://ciberduvidas.iscte-iul.pt/consultorio/perguntas/coesao-e-o-possessivo-seus/38756", "artigo")
novo("vigilancia_usp", "A análise da vigilância de Foucault e sua aplicação na sociedade contemporânea (Revista USP)", "https://revistas.usp.br/pbcib/article/view/256972", "artigo")
novo("adverbiais_tm", "Orações subordinadas adverbiais (Toda Matéria)", "https://www.todamateria.com.br/oracoes-subordinadas-adverbiais/", "artigo")
novo("cronica_hexag", "O que é crônica? Definição, exemplos e principais autores (Hexag)", "https://hexag.online/literatura/o-que-e-cronica-definicao/", "artigo")
novo("ctia", "CTIA - Comissão Temporária Interna sobre Inteligência Artificial no Brasil (Senado Federal)", "https://legis.senado.leg.br/atividade/comissoes/comissao/2629/", "dados")
novo("publica_ia", "Entrevista: inteligência artificial deve afetar próximas eleições e a democracia (Agência Pública)", "https://apublica.org/2023/11/entrevista-inteligencia-artificial-deve-afetar-proximas-eleicoes-e-a-democracia/", "artigo")
novo("ironia_be", "Ironia (Brasil Escola)", "https://brasilescola.uol.com.br/gramatica/ironia.htm", "artigo")
novo("ironia_tm", "Ironia (Toda Matéria)", "https://www.todamateria.com.br/ironia/", "artigo")

F = {
    "26": mc(
        "Cartaz verde da campanha \"Junho Verde\" (Conselho Federal de Nutricionistas). No alto: \"Não fique de fora. Vista esta causa.\" No centro, **centenas de pessoas em miniatura formam o contorno de uma camiseta**; no meio dela, como estampa, o selo \"Diga não à desnutrição\". Embaixo: \"6 de junho, Dia de Combate à Desnutrição. Convidamos todos os nossos amigos e parceiros para **vestirem a camisa**.\"\n\nA pergunta: que recurso o cartaz usa **ao mesmo tempo** na parte verbal e na não verbal?",
        "A expressão **\"vestir a camisa\"** (aderir a uma causa) aparece escrita (\"Vista esta causa\", \"vestirem a camisa\") e **desenhada**: a multidão literalmente forma uma camiseta com o selo da campanha. É o único recurso presente nas duas linguagens. Resposta **C**.",
        {"A": "A data (6 de junho) só aparece no texto; a imagem não a representa.",
         "B": "A desnutrição é nomeada em palavras, mas a imagem mostra mobilização de pessoas, não o problema em si.",
         "D": "É a armadilha do \"Convidamos todos os nossos amigos\". Mas o convite é para aderir à causa, não para uma festa, e a imagem não mostra confraternização.",
         "E": "O cartaz não explica como contribuir (doação, site, telefone)."},
        "Quando o comando diz \"de forma verbal e também não verbal\", confira se o recurso está **nas palavras e na imagem**. Se só está em um, elimine.",
        [rec("assaad26", "correta", "Plataforma Assaad"), rec("mem26", "analise", "Memorize Vestibular")],
        [cl(LP, FUN, "Linguagem verbal e não verbal", "Cartaz de campanha: expressão \"vestir a camisa\" em texto e imagem"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Cartaz de campanha de saúde pública")],
        "**Objetivo:** reconhecer a articulação entre linguagem verbal e não verbal num cartaz de campanha.\n\n**O que facilita:** a camiseta formada pela multidão é bem visível.\n\n**O que dificulta:** D se apoia em palavras do cartaz (\"amigos\").\n\n**Dados do INEP:** habilidade H21; dificuldade mediana (nota 563).",
        "Peça que grupos criem um cartaz para uma causa da escola usando uma expressão idiomática que possa ser desenhada (\"dar uma mão\", \"abraçar a causa\"). Depois, a turma avalia se texto e imagem conversam.",
        "Campanhas por cores e meses (Junho Verde, Setembro Amarelo, Outubro Rosa) se multiplicaram no Brasil para chamar atenção para temas de saúde pública.",
        recp("assaad26", "mem26"),
        (MEM.format(n=26), "https://plataformaassaad.com.br/questao-26-caderno-azul-do-enem-2024-ppl-dia-1/")),
    "27": mc(
        "Notícia (*Metrópoles*, 2024) sobre o aplicativo **Celular Seguro**, lançado pelo governo federal para bloquear com mais rapidez celulares furtados ou roubados. Explica o passo a passo: instalar, cadastrar-se pelo gov.br, informar o aparelho e uma pessoa de confiança; em caso de roubo, acionar a plataforma e o celular é bloqueado. Cita o apoio da Anatel, da Febraban e de bancos.\n\nA pergunta: qual a importância social da notícia?",
        "A notícia não opina nem vende nada: ela **informa** a população sobre um serviço público gratuito que aumenta a **segurança** de quem tem o celular roubado e explica como usá-lo. É informação de utilidade pública. Resposta **B**.",
        {"A": "O texto não avalia se a iniciativa é boa ou ruim; só relata.",
         "C": "As instituições já apoiam a ação; o texto não pede apoio a ninguém.",
         "D": "A explicação é simples, para leigos, e serve para o leitor usar o app; não é descrição técnica.",
         "E": "O app é instalado pela loja de aplicativos e não há menção a compra."},
        "Para avaliar a \"importância social\" de uma notícia, pergunte: **o que o leitor ganha** ao lê-la?",
        [rec("noticia_be", "correta"), rec("noticia_tm", "A"), rec("mem27", "analise", "Memorize Vestibular")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Notícia de utilidade pública sobre app de segurança"),
         cl(LP, DIG, "a função social das novas tecnologias", "Aplicativo Celular Seguro")],
        "**Objetivo:** reconhecer a função social de uma notícia.\n\n**O que facilita:** o texto é claro e informativo.\n\n**O que dificulta:** D pode atrair porque há um passo a passo; mas ele é simples, não técnico.\n\n**Dados do INEP:** habilidade H2; fácil (nota 505).",
        "Peça que os alunos transformem a notícia num tutorial curto para redes sociais (até 5 passos) e discutam a diferença entre informar e instruir.",
        "O roubo de celulares é um dos crimes mais registrados nas grandes cidades brasileiras, e o programa Celular Seguro foi lançado em dezembro de 2023.",
        recp("noticia_be", "noticia_tm"),
        (MEM.format(n=27), "https://brasilescola.uol.com.br/redacao/genero-textual-noticia.htm")),
    "28": mc(
        "Poema \"33ª poética\", de Ana Cristina Cesar. A voz (feminina: \"estou **farta**\") recusa a poesia que fala de si mesma (\"metalinguagem narcísica\"), a \"falta enxuta\", a \"hora quieta da palavra\" e os clichês poéticos entre aspas (\"duro ofício\", \"espaço em branco\"...). Depois declara: \"quero antes\" uma página entulhada de abajures, \"o zoológico inteiro caindo pelas tabelas\", \"ratas devorando ninhadas úmidas\", \"multidões mostrando as dentinas\", bandos excessivos e bastardos.\n\nO enunciado diz que o poema dialoga com a \"Poética\" de Manuel Bandeira (\"Estou farto do lirismo comedido...\") e pergunta: como ele amplia os referentes daquele poema?",
        "O poema **copia a moldura** do de Bandeira: primeiro \"estou farta de...\", depois \"quero antes...\". Mas preenche o \"quero\" com **imagens chocantes**, corporais, excessivas: ratas devorando filhotes, dentes à mostra, multidões desejantes. Ou seja, coloca **imagens desconcertantes** dentro de um repertório já tradicional (o poema-manifesto modernista). Resposta **E**.",
        {"A": "O poema não apenas repete a tradição modernista: ele a tensiona e a leva para outro lugar.",
         "B": "As imagens são concretas e fortes, não vagas. O poema provoca o leitor, não se afasta dele.",
         "C": "Os termos entre aspas (\"supersignos\" e os clichês) são criticados, não criados pela autora como neologismos.",
         "D": "A marca de gênero existe (\"farta\", \"feminil\"), mas a \"hora quieta\" feminil aparece entre as coisas **rejeitadas**. O eixo do poema é a proposta estética, não a identidade."},
        "Em intertextualidade, compare **estrutura** e **conteúdo**: o que o novo texto mantém do original e o que muda?",
        [rec("bandeira", "enunciado"), rec("poetica_bandeira", "correta"), rec("mem28", "analise", "Memorize Vestibular")],
        [cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "\"33ª poética\", de Ana Cristina Cesar, em diálogo com a \"Poética\" de Bandeira"),
         cl(LP, FUN, "Intertextualidade", "Paródia de poema-manifesto modernista")],
        "**Objetivo:** reconhecer como um poema contemporâneo retoma e transforma um texto da tradição.\n\n**O que facilita:** o enunciado já indica o diálogo com Bandeira.\n\n**O que dificulta:** muito. O poema é denso, cheio de imagens estranhas e referências metalinguísticas; o aluno precisa conhecer a \"Poética\" de Bandeira para perceber a moldura. D atrai pela marca feminina.\n\n**Dados do INEP:** habilidade H15; dificílima (nota 689).",
        "Leia primeiro a \"Poética\" de Bandeira, depois a de Ana Cristina Cesar. Monte com a turma uma tabela em duas colunas: \"estou farto/farta de...\" e \"quero...\". Desafie os alunos a escrever a \"34ª poética\", com o que eles recusam e o que querem na poesia de hoje.",
        "Ana Cristina Cesar (1952-1983), da chamada geração mimeógrafo, foi homenageada na Flip de 2016 e é cada vez mais lida e estudada.",
        recp("bandeira", "poetica_bandeira"),
        (MEM.format(n=28), "https://pt.wikipedia.org/wiki/Manuel_Bandeira", "https://livrosesaltos.wordpress.com/2020/08/15/poetica-manuel-bandeira-poema-da-semana/")),
    "29": mc(
        "\"Uma carta para Freud\", texto bem-humorado em que o narrador escreve ao \"Caro Freud\" contando que seguiu seus conselhos (e outros do Facebook): espalhou chocolate pelo trabalho para ter prazer nele, comenta a vida amorosa e termina: \"Pela expressão fechada em seu rosto, o senhor deve me entender.\"\n\nA pergunta: qual trecho retoma o vocativo inicial \"Caro Freud\"?",
        "O vocativo nomeia o destinatário: Freud. No texto ele é retomado por \"o senhor\", \"lhe\" e pelo possessivo **\"seu\"**. Em \"Pela expressão fechada em **seu** rosto\", o rosto é o de Freud. Os outros trechos falam do próprio narrador ou não têm referência a pessoa. Resposta **E**.",
        {"A": "\"Me\" se refere ao narrador, não a Freud.",
         "B": "O sujeito de \"resolvi\" é \"eu\", o narrador.",
         "C": "Frase sem referência a pessoa; fala da história amorosa.",
         "D": "\"Mim\" é o narrador. O conselho é de Freud, mas o trecho não o retoma."},
        "Para achar quem um pronome retoma, pergunte: **de quem** é? (\"seu rosto\" = o rosto de quem?) Diferencie a 1ª pessoa (eu, me, mim) da pessoa com quem se fala (o senhor, lhe, seu).",
        [rec("coesao_seu", "correta"), rec("mem29", "analise", "Memorize Vestibular")],
        [cl(LP, ALP, COES, "Coesão referencial: possessivo seu retomando o vocativo Caro Freud"),
         cl(LP, GRA, "Morfologia (classes de palavras)", "Pronomes de tratamento e possessivos na carta")],
        "**Objetivo:** identificar a retomada de um referente por pronome.\n\n**O que facilita:** o texto tem poucos trechos que se referem a Freud.\n\n**O que dificulta:** D cita o conselho de Freud, mas com o pronome do narrador (\"mim\").\n\n**Dados do INEP:** habilidade H18; dificuldade mediana (nota 597).",
        "Peça que os alunos sublinhem de uma cor tudo que se refere a Freud e de outra tudo que se refere ao narrador. Depois, que escrevam uma carta bem-humorada a um pensador ou cientista estudado em aula.",
        "Cartas abertas a personalidades se tornaram um formato comum em blogs e redes sociais, misturando humor e confissão.",
        recp("coesao_seu"),
        (MEM.format(n=29), "https://ciberduvidas.iscte-iul.pt/consultorio/perguntas/coesao-e-o-possessivo-seus/38756")),
    "30": mc(
        "Reportagem da BBC (2021) sobre **aplicativos de rastreamento familiar**. Abre com uma pergunta: até onde eles podem ir sem afetar a tranquilidade das famílias? Conta o caso de uma mãe nos EUA que, em vez de esperar o filho ligar, espera um \"plim\" no celular avisando que ele chegou. O app, usado por 32 milhões de pessoas, **controla permanentemente o paradeiro** dos três filhos e avisa até se estão \"em algum lugar onde não deveriam estar\".\n\nA pergunta: que condições sociais e configurações de família o app reflete?",
        "O texto mostra uma família em que os pais **vigiam o tempo todo** onde os filhos estão, inclusive avaliando se estão em lugares \"indevidos\". Isso interfere na **autonomia** dos filhos, mesmo adultos (um deles mora em outro estado). A pergunta inicial do texto já questiona esse limite. Resposta **E**: a marca da vigilância na construção da autonomia dos indivíduos.",
        {"A": "Segurança é o argumento da mãe, mas a alternativa ignora a pergunta crítica do texto sobre os limites do controle.",
         "B": "A tecnologia de localização é só o meio; o texto não trata do avanço técnico.",
         "C": "O app substitui o contato tradicional (ligar, mandar mensagem); não amplia redes de proteção. E um dos filhos é adulto.",
         "D": "O \"plim\" é um aviso automático para um lado só; não é comunicação entre várias pessoas."},
        "Quando o texto **abre com uma pergunta crítica**, ela costuma indicar o problema que a questão quer que você veja.",
        [rec("vigilancia_usp", "correta"), rec("mem30", "analise", "Memorize Vestibular")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Aplicativos de rastreamento e vigilância na família"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Reportagem que questiona o controle parental")],
        "**Objetivo:** relacionar o uso de uma tecnologia a configurações sociais e familiares.\n\n**O que facilita:** \"controla permanentemente\" é uma pista forte.\n\n**O que dificulta:** A descreve a visão da mãe, e o texto não condena o app abertamente; o aluno precisa perceber a crítica na pergunta inicial.\n\n**Dados do INEP:** habilidade H30; difícil (nota 656).",
        "Faça um debate: \"Pais devem rastrear o celular dos filhos?\". Divida a turma em grupos com papéis (pais, filhos adolescentes, filhos adultos, especialista em privacidade). Ligue ao conceito de vigilância de Foucault.",
        "A Lei Geral de Proteção de Dados (LGPD) e o Estatuto da Criança e do Adolescente tratam de privacidade; o debate sobre vigilância digital na família cresceu com a popularização desses aplicativos.",
        recp("vigilancia_usp"),
        (MEM.format(n=30), "https://revistas.usp.br/pbcib/article/view/256972")),
    "31": mc(
        "Letra de \"Recado\", de Gonzaguinha (1978). O eu lírico avisa: \"**Se** me der um beijo eu gosto / **Se** me der um tapa eu brigo / **Se** me der um grito não calo / **Se** mandar calar, mais eu falo\". E continua: \"preste bem atenção seu moço / não engulo a fruta e o caroço\".\n\nA pergunta: que recurso, repetido, mostra o tom de ameaça?",
        "A canção é um \"recado\": avisa como o eu lírico vai **reagir** a cada atitude do outro. Isso se faz com **orações condicionais** (\"Se você fizer X, eu faço Y\"). A condição deixa claro que a resposta virá, à altura do que for recebido. Isso soa como **ameaça**. Resposta **A**.",
        {"B": "É o distrator mais forte: os versos são paralelos. Mas o paralelismo é só a forma repetida; o que carrega a ameaça é o **conteúdo condicional** (\"se... então eu...\").",
         "C": "Os verbos principais estão no presente (\"gosto\", \"brigo\"); infinitivos aparecem só no fim, sem tom de ameaça.",
         "D": "Versos curtos dão ritmo, mas não criam ameaça sozinhos.",
         "E": "O vocativo (\"seu moço\") aparece uma vez só; não é recorrente."},
        "Repetição de \"**se**\" no começo dos versos = oração condicional. Ela serve para avisar, negociar ou ameaçar.",
        [rec("adverbiais_tm", "correta"), rec("mem31", "analise", "Memorize Vestibular")],
        [cl(LP, ALP, COES, "Orações condicionais como recurso de ameaça em \"Recado\", de Gonzaguinha"),
         cl(LP, GRA, "Sintaxe e pontuação", "Oração subordinada adverbial condicional")],
        "**Objetivo:** relacionar um recurso sintático ao efeito de sentido.\n\n**O que facilita:** o \"se\" se repete no início de vários versos.\n\n**O que dificulta:** B (paralelismo) também é verdadeiro sobre a letra; o aluno precisa perceber que a ameaça vem da condição.\n\n**Dados do INEP:** habilidade H18; dificuldade mediana (nota 613).",
        "Ouça a canção e discuta o contexto (1978, ditadura militar): a quem o \"recado\" pode ser dirigido? Depois, peça que os alunos escrevam um \"recado\" em versos condicionais sobre algo que os incomoda.",
        "Gonzaguinha compôs várias canções de resistência nos anos 1970; \"Recado\" pode ser lida como aviso a quem tenta calar o outro.",
        recp("adverbiais_tm"),
        (MEM.format(n=31), "https://www.todamateria.com.br/oracoes-subordinadas-adverbiais/")),
    "32": mc(
        "Poema \"Como dois e dois são quatro\", de Ferreira Gullar (livro *Dentro da noite veloz*, 1975). O eu lírico afirma: \"Sei que a vida vale a pena / embora o pão seja caro / e a liberdade pequena\". Compara essa certeza a coisas óbvias (os olhos claros, o oceano azul, \"dois e dois são quatro\"), diz que \"um tempo de alegria / por trás do terror me acena\" e que \"a noite carrega o dia / no seu colo\".\n\nO enunciado liga o poema a um fato importante da história política do Brasil (a ditadura militar). A pergunta: que olhar o poema instaura?",
        "O poema mantém **duas coisas em tensão**: o presente é duro (pão caro, liberdade pequena, \"terror\"), mas há uma **certeza firme**, comparada à aritmética, de que a vida vale a pena e de que um tempo de alegria virá (\"a noite carrega o dia\"). É um olhar de **esperança renovada sobre o futuro** político do país, apesar da repressão. Resposta **A**: revigorado acerca do futuro sociopolítico.",
        {"B": "Reconhecer que a liberdade é pequena não é conformar-se. O poema afirma que a vida vale a pena **apesar** disso, olhando para frente.",
         "C": "O poema não olha para um passado de paz; olha para um futuro (\"me acena\").",
         "D": "O pão caro é só uma das imagens; o poema fala também de liberdade e terror. A esperança não é sobre política econômica.",
         "E": "\"Dois e dois são quatro\" é imagem de **certeza**, não uma solução matemática para a política."},
        "Em poemas de resistência, preste atenção às conjunções concessivas (\"embora\", \"mesmo que\"): elas mostram a esperança **apesar de** algo ruim.",
        [rec("mem32", "analise", "Memorize Vestibular")],
        [cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Poesia de resistência de Ferreira Gullar durante a ditadura"),
         cl(LP, LIT, "produção literária e processo social", "Esperança e repressão em \"Como dois e dois são quatro\"")],
        "**Objetivo:** relacionar o poema ao contexto político e identificar a postura do eu lírico.\n\n**O que facilita:** o refrão \"a vida vale a pena\" é claro.\n\n**O que dificulta:** muito. O enunciado não nomeia o fato histórico; o aluno precisa saber que Gullar escreveu sob a ditadura (o livro é de 1975, e o poeta esteve exilado). A palavra \"revigorado\" é pouco comum, e B pode atrair quem lê \"liberdade pequena\" como resignação.\n\n**Dados do INEP:** habilidade H16; classificada como \"impossível\" (nota 753), a mais difícil desta parte da prova.",
        "Leia o poema e peça que a turma separe as imagens de \"noite\" (o que é ruim) e de \"dia\" (o que é esperança). Apresente a biografia de Gullar (prisão, exílio) e discuta: como alguém sob repressão escreve sobre esperança sem ser censurado?",
        "Ferreira Gullar (1930-2016) foi um dos principais poetas brasileiros; *Dentro da noite veloz* reúne poemas escritos durante a ditadura.",
        recp("mem32"),
        (MEM.format(n=32),)),
    "33": mc(
        "Trecho de crônica de Antonio Prata (*Trinta e poucos*). Num mundo ideal, o cronista viveria sua rotina até **surgir uma ideia** e então escreveria na hora, \"com todos os ingredientes colhidos na hora\". Já o romancista não precisa disso: **suas ideias amadurecem antes** de ir para o papel, porque ele conta uma longa história e precisa saber para onde vai. O cronista, quanto mais \"cego\" ao começar, mais chance de descobrir lugares novos.\n\nA pergunta: em que se baseia a reflexão sobre como se fazem crônica e romance?",
        "A comparação gira em torno de **quando e como o tema vira texto**: na crônica, ele nasce **durante** a escrita, colhido no cotidiano; no romance, é **planejado antes**. É a forma como as temáticas **ganham corpo na obra**. Resposta **C**.",
        {"A": "O texto mostra **diferenças** entre crônica e romance, não semelhanças formais.",
         "B": "\"Paciente de Lacan\" é uma metáfora de deixar as ideias surgirem livremente; não se trata de impacto psicológico sobre o cronista.",
         "D": "O texto não compara com estilos de outros escritores.",
         "E": "Organização prévia vale só para o romance; para a crônica, o texto diz o contrário."},
        "Em textos que comparam duas coisas, encontre o **critério** da comparação: o que está sendo comparado em cada uma?",
        [rec("cronica_hexag", "enunciado"), rec("mem33", "analise", "Memorize Vestibular")],
        [cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Crônica metalinguística: processo de criação da crônica e do romance"),
         cl(LP, ET, "modos de organização da composição textual", "Comparação entre gêneros literários")],
        "**Objetivo:** reconhecer o critério de comparação entre dois gêneros literários.\n\n**O que facilita:** o contraste \"na hora\" × \"amadurecem antes\" é explícito.\n\n**O que dificulta:** a referência a Lacan pode confundir (B), e a alternativa certa é abstrata.\n\n**Dados do INEP:** habilidade H4; dificuldade mediana (nota 574).",
        "Proponha que cada aluno ande pela escola durante 10 minutos, \"cego\" de tema, e escreva uma crônica com o que encontrar. Depois discutam: o texto saiu do jeito que imaginavam?",
        "A crônica é um gênero muito ligado aos jornais brasileiros, e muitos cronistas hoje publicam também em redes sociais e newsletters.",
        recp("cronica_hexag"),
        (MEM.format(n=33), "https://hexag.online/literatura/o-que-e-cronica-definicao/")),
    "34": mc(
        "Notícia (*CartaCapital*, 2024) sobre a Comissão Temporária de Inteligência Artificial (CTIA) do Senado. A IA serve para otimizar o setor público (tribunais, aposentadorias), mas também preocupa a democracia, porque é usada para **desinformação** (imagens de fatos que não aconteceram). A comissão já discutiu IA na agricultura, na academia, na indústria, no jornalismo e nas eleições. Uma advogada e professora afirma: **não existe hoje nenhum mecanismo capaz de identificar se um conteúdo foi produzido por IA**.\n\nA pergunta: ao tratar da segurança da IA, o que o texto evidencia?",
        "O desafio de segurança está na fala final: ninguém consegue saber, com certeza, **se um conteúdo foi feito por IA**. Isso dificulta combater imagens falsas e desinformação. Resposta **B**: a problemática da identificação da origem de conteúdos publicados.",
        {"A": "A utilidade da IA em vários setores é só contexto; o foco é a segurança.",
         "C": "O texto trata a IA como **preocupação** para a democracia, não como contribuição.",
         "D": "O meio acadêmico é só um dos setores citados; não há tema de trabalhos acadêmicos.",
         "E": "O texto diz que a comissão discute projetos de lei, mas não afirma que as leis sejam precárias; a limitação apontada é técnica."},
        "Quando a pergunta cita um aspecto específico (\"a questão da segurança\"), procure no texto **onde esse aspecto é tratado** e ignore o contexto geral.",
        [rec("ctia", "enunciado"), rec("publica_ia", "correta"), rec("mem34", "analise", "Memorize Vestibular")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Inteligência artificial, deepfakes e identificação da origem de conteúdos"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Notícia sobre debate legislativo da IA")],
        "**Objetivo:** localizar a informação central sobre um aspecto específico do texto.\n\n**O que facilita:** a citação final é direta.\n\n**O que dificulta:** pouco; A e E se apoiam em informações de contexto.\n\n**Dados do INEP:** habilidade H28; fácil (nota 520).",
        "Mostre à turma duas imagens (uma real e uma gerada por IA) e peça que identifiquem qual é qual. Discuta como checar a origem de uma imagem.",
        "O Senado aprovou em dezembro de 2024 um projeto de regulação da IA, que seguiu para a Câmara; o uso de IA em campanhas eleitorais também passou a ser regulado pelo TSE.",
        recp("ctia", "publica_ia"),
        (MEM.format(n=34), "https://legis.senado.leg.br/atividade/comissoes/comissao/2629/", "https://apublica.org/2023/11/entrevista-inteligencia-artificial-deve-afetar-proximas-eleicoes-e-a-democracia/")),
    "35": mc(
        "Crônica \"Irmãos em livros\", de Ruy Castro. Um taxista diz ao narrador que gosta de ler e \"gosta de todas\" as livrarias, mas só compra livros pela internet. O narrador responde que também \"gosta de todos os táxis\", mas a partir dali vai andar só de aplicativo. O taxista pensa e diz: \"Entendi. O senhor tem razão.\"\n\nA pergunta: qual o objetivo da ironia?",
        "O narrador **devolve ao taxista a mesma lógica**: se ele deixa de comprar em livrarias e prefere a internet, por que o passageiro não deixaria o táxi pelo aplicativo? O espelhamento expõe a contradição de quem diz gostar do comércio físico, mas migrou para o digital, e faz o taxista sentir na pele o efeito disso. A crônica **critica a mudança no padrão de consumo dos leitores**. Resposta **A**.",
        {"B": "A ironia não elogia o taxista; mostra uma contradição dele.",
         "C": "Táxi e aplicativo servem só como analogia; não há crítica ao transporte público.",
         "D": "O alvo é o **canal de compra** (livraria × internet), não a qualidade dos livros.",
         "E": "O efeito é o oposto: a crônica lamenta o fechamento de livrarias, não estimula o comércio eletrônico."},
        "Ironia por **espelhamento**: o personagem repete a lógica do outro em outra situação para mostrar a contradição. Pergunte: o que está sendo criticado?",
        [rec("ironia_be", "correta"), rec("ironia_tm", "dica"), rec("mem35", "analise", "Memorize Vestibular")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Ironia por espelhamento em crônica de Ruy Castro"),
         cl(LP, GRA, "Semântica e sentido das palavras", "Ironia como figura de pensamento")],
        "**Objetivo:** identificar a crítica construída pela ironia.\n\n**O que facilita:** o espelhamento é evidente e o taxista \"entende\".\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H23; classificada como \"para não zerar\" (nota 433), a mais fácil desta parte da prova.",
        "Peça que os alunos escrevam um diálogo curto com ironia por espelhamento sobre outro hábito de consumo (streaming × cinema, delivery × restaurante).",
        "O fechamento de livrarias físicas no Brasil, com a crise de grandes redes, e a concorrência de plataformas on-line são temas recorrentes no debate sobre o mercado do livro.",
        recp("ironia_be", "ironia_tm"),
        (MEM.format(n=35), "https://brasilescola.uol.com.br/gramatica/ironia.htm")),
}

salvar(PROVA, F)

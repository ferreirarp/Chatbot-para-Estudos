#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 1 a 5 (inglês e espanhol)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D1_CD1"
ING, ESP = "Língua Inglesa", "Língua Espanhola"
LE = "Língua estrangeira: leitura e gramática (complemento)"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/enem2021_1dia.aspx"
ELITE = "https://sisq.elitecampinas.com.br/GabaritoVestibulares/VisualizarProvaVestibularCompleta?vestibular=enem&ano=2021&sem_layout=&pagina=1&prova_vestibular_id=385189&fase="
PROVA_PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2021_PV_impresso_D1_CD1.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2021 (Curso Objetivo)", OBJ, "comentario")
novo("elite", "Resolução da prova de Linguagens do ENEM 2021 (Elite Pré-Vestibular)", ELITE, "comentario")
novo("prova", "Prova do 1º dia do ENEM 2021, caderno azul (INEP, PDF)", PROVA_PDF, "dados")
SLUG = {
    "1i": "o-texto-que-aborda-questoes-referentes-ao-tema-culto-cebebridade-tem-o-objetivo-de",
    "2i": "ao-descrever-o-processo-de-formacao-da-inglaterra-o-autor-recorre-caracteristicas-de-outro-genero",
    "3i": "critica-livro-de-memorias-de-michelle-obama-ex-primeira-dama-dos-eua-aborda-historia-das-re",
    "4i": "presenca-de-odds-na-fala-personagem-cartum-revela-oa",
    "5i": "considerando-se-o-olhar-dos-personagens-esse-trecho-roteiro-de-um-filme-permite-reconhecer-que",
    "1e": "esse-trecho-da-resenha-de-um-livro-de-entrevistas-concedidas-por-federico-garcia-lorca-tem-por-final",
    "2e": "no-fragmento-romance-uruguaia-auxilio-narra-experiencia-que-viveu-no-mexico-ao-trabalhar-vol",
    "3e": "o-texto-trata-da-evolucao-inerente-funcionalidades-de-recursos-tecnologicos-expressao-la-guil",
    "4e": "no-ambito-literario-sao-mobilizados-diferentes-recursos-que-visam-expressividade-no-texto-ana",
    "5e": "charge-evoca-uma-situacao-de-assombro-frente-uma-realidade-que-assola-sociedades-contemporane",
}
for k, s in SLUG.items():
    lingua = "inglês" if k.endswith("i") else "espanhol"
    novo(f"desc{k}", f"Resolução da questão {k[:-1]} de {lingua} (Descomplica)", DESC.format(s=s), "comentario")
novo("ass1i", "Questão 1 de inglês: resolução comentada (Plataforma Assaad)", "https://plataformaassaad.com.br/questao-01-caderno-azul-do-enem-2021-dia-1-ingles/", "comentario")
novo("poli1i", "Questão 1 de inglês: resolução (Poliedro Resolve)", "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2021/enem-dia-1-azul-21-11-2021-dia-1-azul/questao-1-ingles-dia-1-azul-enem-2021", "comentario")
novo("zephaniah", "Benjamin Zephaniah (poeta britânico)", "https://pt.wikipedia.org/wiki/Benjamin_Zephaniah", "wikipedia")
novo("michelle", "Michelle Obama (inclui o livro de memórias Becoming, 2018)", "https://pt.wikipedia.org/wiki/Michelle_Obama", "wikipedia")
novo("antes_amanhecer", "Antes do Amanhecer (Before Sunrise, filme de 1995)", "https://pt.wikipedia.org/wiki/Antes_do_Amanhecer", "wikipedia")
novo("linklater", "Richard Linklater (diretor)", "https://pt.wikipedia.org/wiki/Richard_Linklater", "wikipedia")
novo("lorca", "Federico García Lorca", "https://pt.wikipedia.org/wiki/Federico_Garc%C3%ADa_Lorca", "wikipedia")
novo("bolano", "Roberto Bolaño", "https://pt.wikipedia.org/wiki/Roberto_Bola%C3%B1o", "wikipedia")
novo("borges", "Jorge Luis Borges", "https://pt.wikipedia.org/wiki/Jorge_Luis_Borges", "wikipedia")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + tuple(extra) + (OBJ, ELITE)


F = {
    "1-ingles": mc(
        "O texto diz que vivemos obcecados pelo **culto à celebridade**: as celebridades tomaram o lugar do herói, mas são respeitadas por dinheiro, estilo e imagem, não por talento ou coragem. A imagem delas é construída por consultores, e as empresas sabem que o público compra o que a celebridade usa. No fim, o autor muda o foco: as celebridades **não podem ser culpadas** por tudo; **a sociedade é a culpada**, porque perdeu a capacidade de **pensar por conta própria** e prefere que lhe digam o que pensar.\n\nA pergunta: qual é o objetivo do texto?",
        "A virada do texto está em \"In reality society is to blame. We are the people who seemed to have lost the ability to think for ourselves\". O autor chama o público (os fãs) a pensar por si mesmo em vez de seguir as celebridades. O objetivo é **ressaltar a necessidade de reflexão dos fãs**. Resposta **C**.",
        {"A": "O texto diz o contrário: as celebridades não são respeitadas por talento, coragem ou inteligência, e sim por dinheiro e imagem.",
         "B": "O consumismo criticado é o do **público**, que compra produtos porque a celebridade usa. O texto não fala do consumo das próprias celebridades.",
         "D": "É a armadilha. O autor escreve que as celebridades **não podem ser culpadas** (\"cannot be blamed\") por todos os aspectos negativos; a culpa é da sociedade.",
         "E": "O marketing aparece como crítica (\"um esquema de marketing sofisticado\"), não como algo a valorizar."},
        "Em textos de opinião, procure a **virada** (palavras como *though*, *in reality*, *but*). Muitas vezes a tese do autor está depois dela.",
        [rec("ass1i", "correta", "Plataforma Assaad"), rec("desc1i", "D", "Descomplica"), rec("poli1i", "analise", "Poliedro")],
        [cl(ING, LE, "Compreensão global do texto", "Culto às celebridades e responsabilidade do público"),
         cl(ING, ARG, "formas de apresentação de diferentes pontos de vista", "Deslocamento da culpa das celebridades para a sociedade")],
        "**Objetivo:** identificar a finalidade de um texto de opinião.\n\n**O que facilita:** a frase \"society is to blame\" e o convite a pensar por conta própria.\n\n**O que dificulta:** o texto passa a maior parte do tempo criticando celebridades e marketing, o que atrai para B e D; só no fim a crítica se volta para o público.\n\n**Dados do INEP:** habilidade H7 de Linguagens; dificuldade mediana (nota equivalente 577).",
        "Divida o texto em duas partes (antes e depois de \"Celebrities though cannot be blamed\") e peça que a turma resuma cada uma numa frase. Depois discuta: quem o autor quer convencer?",
        "Influenciadores digitais assumiram o papel que o texto dá às celebridades: publicidade em redes sociais e debates sobre regras para anúncios feitos por influenciadores.",
        recp("ass1i", "obj"),
        fontes("1i", "https://plataformaassaad.com.br/questao-01-caderno-azul-do-enem-2021-dia-1-ingles/")),
    "2-ingles": mc(
        "O poema \"The British (serves 60 million)\", de Benjamin Zephaniah, conta a formação do povo britânico como se fosse uma **receita**: pegue pictos, celtas e silures, deixe assentar, cubra com conquistadores romanos, acrescente normandos, anglos, saxões, vikings, depois indianos, malaios, bósnios, iraquianos, afegãos, turcos, japoneses, palestinos... Misture, deixe as línguas florescerem, ligadas pelo inglês, e sirva com **justiça**. A nota final avisa: todos os ingredientes são igualmente importantes.\n\nA pergunta: ao usar características de outro gênero textual, o autor quer evidenciar o quê?",
        "O outro gênero é a **receita culinária** (rendimento \"serve 60 milhões\", ingredientes, modo de preparo, \"misture\", \"deixe cozinhar\"). Os ingredientes são povos de muitas origens que se misturam no *melting pot*, e o poema pede que todos sejam tratados igualmente. O recurso destaca **a riqueza da mistura cultural**. Resposta **A**.",
        {"B": "O poema não fala de **um** legado de uma origem só: ele soma dezenas de povos de lugares diferentes.",
         "C": "As invasões históricas aparecem (romanos, normandos, vikings), mas como ingredientes da mistura. O foco não é o impacto de um fato histórico.",
         "D": "A advertência final fala de justiça desigual, mas como cuidado para a receita dar certo. O poema não descreve camadas sociais.",
         "E": "As línguas \"florescem\" e são unidas pelo inglês. Não há intolerância linguística no texto; há convivência."},
        "Quando a questão fala em \"outro gênero textual\", identifique qual é (aqui, a receita) e pergunte: o que esse formato ajuda a mostrar?",
        [rec("zephaniah", "enunciado"), rec("desc2i", "correta", "Descomplica")],
        [cl(ING, LE, "Aspectos culturais e interculturalidade", "Formação multicultural do povo britânico"),
         cl(ING, LIT, GEN, "Poema que imita o gênero receita (intergenericidade)")],
        "**Objetivo:** reconhecer o efeito de sentido da mistura de gêneros (poema em forma de receita).\n\n**O que facilita:** o vocabulário de cozinha é transparente (*stir*, *sprinkle*, *simmer*, *serve*) e a lista de povos é longa.\n\n**O que dificulta:** o primeiro trecho é cheio de fatos históricos (romanos, normandos), o que pode puxar para C.\n\n**Dados do INEP:** habilidade H8 de Linguagens; dificuldade fácil (nota equivalente 538).",
        "Peça que os alunos escrevam uma \"receita\" do Brasil no mesmo formato: ingredientes (povos), modo de preparo, rendimento e uma advertência final.",
        "Benjamin Zephaniah morreu em dezembro de 2023. O debate sobre imigração e identidade nacional segue forte no Reino Unido desde o Brexit.",
        recp("zephaniah", "obj"),
        fontes("2i")),
    "3-ingles": mc(
        "A crítica do livro de memórias de Michelle Obama (*Becoming*) lembra que, na terra de seus antepassados (o Sul dos Estados Unidos), as mulheres negras quase nunca eram tratadas por \"Miss\" ou \"Mrs.\", mas pelo primeiro nome, por \"gal\", \"auntie\" ou coisa pior. Um casal do Texas chegou a batizar a filha de \"Miss\" para obrigar os brancos a chamá-la assim. As mulheres negras eram vistas como destinadas ao campo ou à cozinha; por definição, não eram \"damas\". A ideia de uma mulher negra como **primeira-dama** do país \"would have been **unthinkable**\".\n\nA pergunta: o que o uso de *unthinkable* ressalta?",
        "*Unthinkable* significa **impensável**. Num passado em que mulheres negras eram tratadas como serviçais e não podiam nem ser chamadas de \"senhora\", imaginar uma delas na posição de primeira-dama era impossível. A palavra ressalta que **a ascensão social era improvável**. Resposta **A**.",
        {"B": "A troca de nome (a menina batizada de \"Miss\") **aconteceu** de fato; não era impensável. *Unthinkable* se refere à primeira-dama negra.",
         "C": "É o contrário: a origem racial determinava o tratamento das pessoas.",
         "D": "O trabalho das mulheres negras era real (no campo, na cozinha). O impensável era o cargo de primeira-dama.",
         "E": "Os pais que deram o nome \"Miss\" agiram para proteger a filha. O texto não os chama de irresponsáveis."},
        "Para perguntas sobre uma palavra, leia a frase inteira em que ela aparece: \"The very idea of a black woman as first lady of the land... would have been unthinkable\".",
        [rec("michelle", "enunciado"), rec("desc3i", "correta", "Descomplica")],
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Unthinkable: o impensável como medida da exclusão racial"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Racismo no Sul dos Estados Unidos e formas de tratamento")],
        "**Objetivo:** atribuir sentido a uma palavra a partir do contexto.\n\n**O que facilita:** o prefixo *un-* e a raiz *think* tornam a palavra transparente.\n\n**O que dificulta:** o episódio do nome \"Miss\" é marcante e atrai para B.\n\n**Dados do INEP:** habilidade H5 de Linguagens; dificuldade mediana (nota equivalente 562).",
        "Liste com a turma as formas de tratamento citadas (Miss, Mrs., gal, auntie) e discuta por que negar o \"senhora\" a alguém é uma forma de humilhação. Compare com o uso de \"você\" e \"senhor(a)\" no Brasil.",
        "Michelle Obama lançou *The Light We Carry* em 2022. O tema das formas de tratamento e do racismo cotidiano aparece em debates sobre racismo estrutural.",
        recp("michelle", "obj"),
        fontes("3i")),
    "4-ingles": mc(
        "No cartum de Sipress (revista *The New Yorker*), um casal caminha pela rua e a mulher diz: \"My desire to be well-informed is currently **at odds with** my desire to remain sane\" (meu desejo de estar bem informada está, no momento, em conflito com meu desejo de continuar sã).\n\nA pergunta: o que a expressão *at odds with* revela?",
        "*To be at odds with* quer dizer **estar em desacordo, em conflito com**. A personagem quer duas coisas ao mesmo tempo: acompanhar as notícias e manter a saúde mental. Uma atrapalha a outra. A expressão revela a **dificuldade de conciliar diferentes anseios**. Resposta **B**.",
        {"A": "A personagem não questiona se as informações são confiáveis; o problema é o efeito das notícias sobre ela.",
         "C": "Não há menção a tecnologia no cartum.",
         "D": "Imparcialidade não está em jogo: ela fala de dois desejos pessoais.",
         "E": "Pode-se supor que as notícias sejam ruins, mas a expressão *at odds with* indica conflito entre dois desejos, não vontade de ler notícias boas."},
        "Expressões como *at odds with*, *torn between* e *conflicting* indicam **conflito entre duas coisas**. Ache as duas na frase.",
        [rec("desc4i", "correta", "Descomplica")],
        [cl(ING, LE, "Vocabulário e expressões em contexto", "At odds with: conflito entre desejos"),
         cl(ING, LE, "Compreensão global do texto", "Humor em cartum sobre excesso de notícias e saúde mental")],
        "**Objetivo:** atribuir sentido a uma expressão idiomática no contexto de um cartum.\n\n**O que facilita:** a frase tem estrutura clara, com dois \"desires\" contrapostos.\n\n**O que dificulta:** quem não conhece *at odds* pode se apoiar só em *well-informed* e cair em A.\n\n**Dados do INEP:** habilidade H5 de Linguagens; dificuldade mediana (nota equivalente 591).",
        "Peça que os alunos completem: \"Meu desejo de ___ está em conflito com meu desejo de ___\". Depois discuta como o excesso de notícias afeta o humor das pessoas.",
        "O termo *doomscrolling* (rolar notícias ruins sem parar) ganhou força na pandemia e é citado em pesquisas sobre ansiedade e consumo de notícias.",
        recp("obj"),
        fontes("4i")),
    "5-ingles": mc(
        "No roteiro do filme *Before Sunrise* (Antes do Amanhecer), Celine diz que os americanos acham a Europa perfeita, mas que tanta beleza e história **oprimem** e fazem a pessoa se sentir um grão de poeira; já nos Estados Unidos a pessoa sente que pode fazer história. Por isso ela gosta de Los Angeles. Jesse sugere: \"Feia?\". Ela responde: não, \"neutra\", como uma tela em branco. Depois brinca que Veneza é boa para lua de mel só porque a beleza distrai os casais das brigas, e que um bom destino seria Nova Jersey.\n\nA pergunta: considerando o olhar dos personagens, a avaliação de um lugar depende do quê?",
        "Os dois veem os mesmos lugares de jeitos opostos: os americanos acham a Europa perfeita, Celine a acha opressiva; Jesse vê Los Angeles como feia, Celine como neutra. A avaliação muda conforme quem olha. Ela depende da **perspectiva do visitante**. Resposta **B**.",
        {"A": "Celine mostra que a mesma beleza pode ser vista como opressiva. A beleza do lugar não decide sozinha a avaliação.",
         "C": "A história da Europa aparece no argumento de Celine, mas é ela quem decide se essa história é positiva ou negativa.",
         "D": "O texto não fala de quanto tempo se fica no lugar.",
         "E": "A lua de mel é um exemplo dentro da fala de Celine, mas o contraste principal (Los Angeles feia × neutra) não tem nada a ver com a finalidade da viagem."},
        "Quando dois personagens avaliam a mesma coisa de forma diferente (\"Ugly?\" / \"No... neutral\"), a resposta costuma estar no **ponto de vista**.",
        [rec("antes_amanhecer", "enunciado"), rec("desc5i", "correta", "Descomplica")],
        [cl(ING, LE, "Compreensão global do texto", "Avaliação de lugares segundo o ponto de vista dos personagens"),
         cl(ING, LIT, GEN, "Roteiro cinematográfico: diálogo e caracterização de personagens")],
        "**Objetivo:** inferir uma ideia geral a partir do diálogo de um roteiro.\n\n**O que facilita:** a troca \"Ugly?\" / \"No, neutral\" mostra o contraste de olhares.\n\n**O que dificulta:** o texto é longo e as alternativas A, C e E retomam elementos que aparecem nele (beleza, história, lua de mel). Foi a questão mais difícil do bloco de inglês.\n\n**Dados do INEP:** habilidade H6 de Linguagens; dificuldade difícil (nota equivalente 668).",
        "Peça que cada aluno descreva a própria cidade com um adjetivo e compare: a mesma cidade recebe adjetivos opostos? O que isso diz sobre quem descreve?",
        "O filme faz parte da trilogia de Richard Linklater com Ethan Hawke e Julie Delpy (1995, 2004 e 2013).",
        recp("antes_amanhecer", "linklater", "obj"),
        fontes("5i")),
    "1-espanhol": mc(
        "A resenha anuncia um livro que reúne as **133 entrevistas** de Federico García Lorca. Em uma delas, o poeta diz que nunca foi \"poeta de minoria\" e que \"o humano\" é o elemento fundamental da arte. Em outra: \"Hoje só interessa uma problemática: **o social**. A obra que não seguir essa direção está condenada ao fracasso\". Na última entrevista (junho de 1936), diz que a dor do homem e a injustiça do mundo o impedem de \"mudar sua casa para as estrelas\".\n\nA pergunta: qual a finalidade desse trecho da resenha?",
        "Os trechos escolhidos pelo resenhista têm um ponto em comum: a arte ligada ao humano, ao social e à **injustiça do mundo**. O texto quer **salientar o compromisso do entrevistado com as questões sociais**. Resposta **C**.",
        {"A": "Lorca fala em \"um más allá\", mas para dizer que a dor e a injustiça do mundo o mantêm **na terra**. Não há atração por questões místicas.",
         "B": "Ele diz que nunca foi \"poeta de minoria\"; o texto não fala de comoção das elites.",
         "D": "O texto não discute se as obras continuam atuais; mostra o que ele pensava sobre a arte.",
         "E": "A resenha não critica o poeta; mostra a valorização que ele dava ao humano."},
        "Numa resenha que cita várias falas, procure a ideia que **se repete** nelas. Aqui: lo humano, lo social, la injusticia.",
        [rec("lorca", "enunciado"), rec("desc1e", "correta", "Descomplica")],
        [cl(ESP, LE, "Compreensão global do texto", "Resenha de livro de entrevistas de García Lorca"),
         cl(ESP, LIT, "produção literária e processo social", "Compromisso social do poeta")],
        "**Objetivo:** identificar a finalidade de um trecho de resenha.\n\n**O que facilita:** a frase \"Hoy no interesa más que una problemática: lo social\".\n\n**O que dificulta:** a menção ao \"más allá\" pode puxar para A.\n\n**Dados do INEP:** habilidade H7 de Linguagens; dificuldade fácil (nota equivalente 529).",
        "Conte que Lorca foi assassinado em agosto de 1936, no início da Guerra Civil Espanhola, dois meses depois da última entrevista. Peça que a turma releia a última fala sabendo disso.",
        "Os restos mortais de Lorca nunca foram encontrados; a busca pelas vítimas da Guerra Civil segue em debate na Espanha com a Lei de Memória Democrática (2022).",
        recp("lorca", "obj"),
        fontes("1e")),
    "2-espanhol": mc(
        "No trecho do romance *Amuleto*, de Roberto Bolaño, a narradora Auxilio (uruguaia) conta que chegou ao México em 1965 e se ofereceu para ajudar os escritores espanhóis León Felipe e Pedro Garfias: varria a casa, limpava janelas, fazia compras. Eles lhe falavam \"com esse tom espanhol tão peculiar, essa **musiquinha diferente** que nunca os abandonou, como se encircularan las **zetas** y las **ces** y dejaran a las **eses** más huérfanas\": \"Auxilio, deixa de mexer na casa, o pó sempre se deu bem com a literatura\".\n\nA pergunta: com base na relação com os escritores, sobre o que ela reflete?",
        "A narradora comenta o **jeito de falar** dos espanhóis: a \"musiquinha\" diferente e a pronúncia do z e do c (o som que não existe no espanhol da América) e do s. É uma reflexão sobre a **variação linguística do espanhol**. Resposta **A**.",
        {"B": "A frase \"o pó sempre se deu bem com a literatura\" é uma brincadeira dos escritores, não uma reflexão sobre sujeira dos livros.",
         "C": "Os escritores que a recebem são **espanhóis** exilados no México, não mexicanos.",
         "D": "Os escritores não orientam a limpeza; ao contrário, pedem que ela pare.",
         "E": "Não há dificuldade de comunicação: ela entende tudo e gosta deles. A diferença está no sotaque."},
        "Quando o narrador descreve **como** alguém fala (sons, letras, \"musiquinha\"), o tema é variação linguística.",
        [rec("bolano", "enunciado"), rec("desc2e", "correta", "Descomplica")],
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Variação do espanhol: pronúncia peninsular do z e do c"),
         cl(ESP, LIT, REP, "Narradora que comenta a fala de outros personagens")],
        "**Objetivo:** reconhecer a variação linguística representada num texto literário.\n\n**O que facilita:** a menção explícita a zetas, ces e eses.\n\n**O que dificulta:** a frase é longa e cheia de imagens (\"eses más huérfanas y libidinosas\"); muitos alunos se prendem ao cenário de faxina (D) ou ao pó (B).\n\n**Dados do INEP:** habilidade H8 de Linguagens; dificuldade difícil (nota equivalente 622).",
        "Mostre áudios de falantes de Madri e da Cidade do México pronunciando \"cerveza\" e \"zapato\". Peça que a turma diga qual \"musiquinha\" a narradora estava ouvindo.",
        "O espanhol tem mais de 500 milhões de falantes, e a maioria vive na América, onde o z e o c soam como s (o *seseo*).",
        recp("bolano", "obj"),
        fontes("2e")),
    "3-espanhol": mc(
        "O texto diz que hoje se conhece a vida de alguém em segundos, sem contato pessoal, e que as redes sociais reúnem pessoas com ideias comuns (como na Primavera Árabe). Qualquer incidente pode ser gravado ou filmado; por isso os celulares deveriam ser chamados de \"**a guilhotina do século XXI**\". Eles revelaram conversas, acordos, chantagens e fatos que deram origem a **processos legais e investigações**, derrubaram governos, empresas e políticos e até ajudaram um **inocente a recuperar a liberdade** depois de quatro anos preso.\n\nA pergunta: o que a expressão \"la guillotina del siglo XXI\" destaca?",
        "A guilhotina era instrumento de execução de sentenças. O texto usa a imagem porque as gravações de celular viraram **provas**: abriram processos, derrubaram poderosos e libertaram um inocente. A expressão destaca que os celulares podem **assumir utilidade jurídica**. Resposta **E**.",
        {"A": "O texto diz que os celulares vão além da conversa, mas a metáfora da guilhotina aponta uma função específica: servir de prova e \"julgar\".",
         "B": "Reunir pessoas com ideias comuns é função das **redes sociais**, no primeiro parágrafo, antes da metáfora.",
         "C": "A rapidez da informação é o ponto de partida, mas a guilhotina remete a **consequências legais**, não à velocidade.",
         "D": "A Primavera Árabe é citada como exemplo de mobilização pelas redes, não como explicação da metáfora."},
        "Para explicar uma metáfora, pense no que o objeto faz (a guilhotina executa sentenças) e procure no texto o que tem função parecida.",
        [rec("desc3e", "correta", "Descomplica")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Metáfora: o celular como guilhotina do século XXI"),
         cl(ESP, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Gravações de celular como prova em processos")],
        "**Objetivo:** interpretar uma metáfora no contexto do texto.\n\n**O que facilita:** o último parágrafo explica a metáfora (processos legais, governos derrubados, inocente libertado).\n\n**O que dificulta:** o primeiro parágrafo traz várias funções (B, C, D) que são verdadeiras no texto, mas não explicam a expressão.\n\n**Dados do INEP:** habilidade H5 de Linguagens; dificuldade mediana (nota equivalente 614).",
        "Peça que a turma pense em casos noticiados em que um vídeo de celular serviu de prova. Depois discuta os riscos: vídeos editados e *deepfakes*.",
        "O uso de vídeos gravados por cidadãos como prova e o problema dos vídeos falsos feitos com inteligência artificial estão no centro do debate sobre provas digitais.",
        recp("obj"),
        fontes("3e")),
    "4-espanhol": mc(
        "No trecho de Jorge Luis Borges, um homem muito velho está encolhido no chão, imóvel \"como uma coisa\". \"Os muitos anos o haviam reduzido e polido **como as águas a uma pedra** ou as gerações dos homens a uma sentença.\" Ele era escuro, pequeno e ressecado, e estava como **fora do tempo**, numa eternidade.\n\nA pergunta: qual a função da analogia \"como las aguas a una piedra\"?",
        "A água desgasta a pedra devagar, ao longo de muito tempo, até deixá-la pequena e lisa. Do mesmo modo, \"os muitos anos\" reduziram e poliram o velho. A comparação serve para **enfatizar a ação do tempo sobre a personagem**. Resposta **A**.",
        {"B": "O homem é comparado a uma coisa, mas a analogia fala do **personagem**, não do ambiente.",
         "C": "\"Fora do tempo\" aparece depois, mas a analogia da água trata do **desgaste** causado pelos anos, não de estar fora da época.",
         "D": "A comparação descreve o velho, não o espaço do conto.",
         "E": "A \"eternidade\" é citada no fim, mas a analogia mostra transformação (redução, polimento), não algo que permanece igual."},
        "Numa comparação, ache os dois lados: a água está para a pedra assim como os anos estão para o velho.",
        [rec("borges", "enunciado"), rec("desc4e", "correta", "Descomplica")],
        [cl(ESP, LIT, REP, "Analogia na caracterização de personagem em Borges"),
         cl(ESP, LE, "Vocabulário e expressões em contexto", "Comparação com como: o tempo que desgasta")],
        "**Objetivo:** reconhecer o efeito expressivo de uma analogia.\n\n**O que facilita:** o sujeito da frase é \"los muchos años\", o que já aponta o tempo.\n\n**O que dificulta:** \"fuera del tiempo\" e \"eternidad\" aparecem logo depois e atraem para C e E.\n\n**Dados do INEP:** habilidade H5 de Linguagens; dificuldade fácil (nota equivalente 520).",
        "Mostre fotos de seixos de rio e pergunte como ficaram redondos. Depois peça que os alunos criem uma comparação parecida para descrever outra coisa desgastada pelo tempo.",
        "Borges (1899-1986) é um dos autores mais estudados da literatura argentina; sua obra costuma tratar do tempo, da eternidade e da memória.",
        recp("borges", "obj"),
        fontes("4e")),
    "5-espanhol": mc(
        "Na charge de Erlich, dois homens de terno estão numa mesa. A TV mostra: guerra, crise, insegurança, miséria, violência, \"luxo obsceno\". Um deles exclama: \"¡Por Dios! ¿Qué le ha pasado al mundo?\" (Meu Deus! O que aconteceu com o mundo?). O outro, lendo jornal, responde: \"**Nosotros**\" (Nós).\n\nA pergunta: o efeito humorístico da charge está na crítica diante de quê?",
        "A pergunta \"o que aconteceu com o mundo?\" espera um acontecimento; a resposta \"nós\" diz que os problemas mostrados na TV foram causados **pelos próprios seres humanos**. O humor vem dessa resposta inesperada. Resposta **A**: a **constatação do ser humano como responsável pela condição caótica do mundo**.",
        {"B": "\"¡Por Dios!\" é só uma exclamação de espanto, não um apelo religioso.",
         "C": "Os personagens não são apresentados como trabalhadores indignados, e a crítica não é sobre injustiças trabalhistas.",
         "D": "A TV mostra notícias trágicas, mas a crítica não é ao telejornal: é a quem causa os fatos.",
         "E": "Nada indica que as notícias estejam manipuladas; a charge as trata como verdadeiras."},
        "Em charges, o humor costuma estar na **última fala**. Pergunte: o que essa resposta revela que a pergunta não esperava?",
        [rec("desc5e", "correta", "Descomplica")],
        [cl(ESP, LE, "Compreensão global do texto", "Humor em charge: o ser humano como causa dos problemas do mundo"),
         cl(ESP, LE, "Vocabulário e expressões em contexto", "Nosotros: resposta curta como efeito de humor")],
        "**Objetivo:** compreender o efeito de humor e a crítica de uma charge.\n\n**O que facilita:** a palavra \"Nosotros\" é transparente para falantes de português.\n\n**O que dificulta:** quase nada; foi a questão mais fácil do bloco de espanhol.\n\n**Dados do INEP:** habilidade H6 de Linguagens; dificuldade facílima (nota equivalente 459).",
        "Peça que os alunos, em grupos, escolham uma das palavras da TV (guerra, miséria, violência) e expliquem em que sentido \"nós\" somos responsáveis por ela.",
        "Relatórios da ONU sobre mudança climática atribuem o aquecimento global à ação humana, uma versão científica do \"Nosotros\" da charge.",
        recp("obj"),
        fontes("5e")),
}

salvar(PROVA, F)

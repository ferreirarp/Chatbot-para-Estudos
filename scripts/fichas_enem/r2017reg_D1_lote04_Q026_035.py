#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 26 a 35."""
from base import cl, mc, salvar
from r2017reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar, sem_fonte

registrar()
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
ARV = "Produção e recepção de textos artísticos"
PC = "Estudo das práticas corporais"

F = {
    "26": mc(
        "Texto do site de *O Globo*: um infográfico mostrou que, se uma mulher tivesse as medidas da Barbie, nem estaria viva. **Pescoço** duas vezes mais longo e 15 cm mais fino: não sustentaria a cabeça. **Cintura** de 40 cm, menor que a cabeça: só caberia meio rim e alguns centímetros de intestino. **Quadril**: a relação cintura/quadril da Barbie é 0,56; numa mulher americana média, 0,8. Ativistas e pesquisadores apontam há anos a influência de modelos como a Barbie na distorção da imagem do corpo feminino.\n\nA pergunta: ao abordar a influência dos brinquedos na representação do corpo feminino, o que o texto analisa?",
        "O texto compara, parte por parte, as medidas da boneca com as de uma mulher real (pescoço, cintura, quadril, índice 0,56 x 0,8). Ele analisa a **proporcionalidade entre a representação do corpo da boneca e a do corpo humano**. Resposta **D**.",
        {"A": "A beleza difundida pela indústria cultural é o pano de fundo, mas o que o texto efetivamente analisa são as medidas.",
         "B": "O texto não fala de estilo de vida saudável incentivado pela mídia.",
         "C": "Distúrbios alimentares são citados de passagem; não há relação entre alimentação e o padrão da boneca.",
         "E": "É o contrário: o texto mostra que o modelo da Barbie contribui para uma autoimagem distorcida, não positiva."},
        "Repare nos subtítulos do texto (Pescoço, Cintura, Quadril) e nos números. O que está sendo comparado?",
        recs(26),
        [cl(EF, PC, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Padrão de corpo da Barbie x corpo real"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Uso de dados comparativos num texto jornalístico")],
        "**Objetivo:** identificar o procedimento de análise usado num texto informativo.\n\n**O que facilita:** os subtítulos e os números deixam clara a comparação.\n\n**O que dificulta:** A e E falam do tema geral (padrão de beleza); a pergunta, porém, é sobre o que o texto **analisa**."
        + inep(26),
        "Peça que a turma calcule a relação cintura/quadril de bonecos e bonecas de brinquedo e compare com medidas reais médias.",
        "Desde 2016 a fabricante lançou versões da Barbie com tipos de corpo diferentes, em resposta às críticas sobre o padrão irreal.",
        recsp(26),
        fontes(26)),
    "27": mc(
        "Crônica \"Nuances\", de Gregório Duvivier: \"Euforia: alegria barulhenta. Felicidade: alegria silenciosa. Gravar: quando o ator é de televisão. Filmar: quando ele quer deixar claro que não é de televisão. Grávida: em qualquer ocasião. Gestante: em filas e assentos preferenciais. Guardar: na gaveta. Salvar: no computador. Salvaguardar: no Exército. Menta: no sorvete [...]. Hortelã: na horta [...]. Peça: quando você vai assistir. Espetáculo: quando você está em cartaz com ele.\"\n\nA pergunta: a diferença de sentido entre vocábulos próximos é apresentada considerando o quê?",
        "Cada par é explicado por **onde, quando e por quem** a palavra é usada: \"gestante\" nas filas, \"salvar\" no computador, \"espetáculo\" quando é você que está em cartaz. A diferença é mostrada pela **adequação às situações de uso**. Resposta **B**.",
        {"A": "Não se compara o som das palavras.",
         "C": "Não se trata de flexão (gênero, número, tempo); as palavras de cada par têm a mesma forma gramatical.",
         "D": "Todas as palavras estão escritas na norma-padrão; a grafia não é o critério.",
         "E": "As palavras de cada par são da mesma classe (substantivo com substantivo, verbo com verbo)."},
        "Leia só a segunda parte de cada definição (\"em filas\", \"no computador\", \"no Exército\"). O que elas indicam?",
        recs(27),
        [cl(LP, GRA, "Semântica e sentido das palavras", "Sinônimos e nuances de sentido conforme o contexto"),
         cl(LP, ASP, REG, "Seleção lexical adequada à situação de uso")],
        "**Objetivo:** perceber que palavras quase sinônimas se distinguem pelo contexto de uso.\n\n**O que facilita:** o texto é curto, divertido e explícito. Foi a terceira questão mais fácil da prova, segundo os dados do INEP.\n\n**O que dificulta:** quase nada; E pode atrair quem associa \"diferença entre palavras\" a classes gramaticais."
        + inep(27),
        "Peça que cada aluno crie três pares de \"nuances\" no estilo de Duvivier com palavras do seu dia a dia (\"celular/telefone\", \"almoço/rango\").",
        "Dicionários on-line costumam trazer notas de uso (\"informal\", \"regional\", \"técnico\") justamente para orientar essas escolhas.",
        recsp(27),
        fontes(27)),
    "28": mc(
        "Cartaz de campanha (Agência Patrícia Galvão): título \"Quem bate na mulher machuca a família inteira.\" Abaixo, um desenho infantil: \"eu\" e \"Aninha\" (crianças tristes), \"mamãe\" com um bebê no colo e cara de choro, e \"papai\" desenhado como um monstro peludo com dentes à mostra. No canto: \"**Ligue 180.** Não se cale diante da violência doméstica.\"\n\nA pergunta: qual é a finalidade do cartaz?",
        "O apelo final (\"Ligue 180\", \"Não se cale\") é dirigido a todos que veem o cartaz, e o desenho mostra que a violência atinge também os filhos. A finalidade é **conscientizar a população sobre a necessidade de denunciar a violência doméstica**. Resposta **B**.",
        {"A": "O cartaz não fala com o agressor; ele aparece como monstro no desenho, e a mensagem pede denúncia.",
         "C": "O \"não se cale\" vale para qualquer pessoa, não só para a mulher agredida; não há instruções específicas para ela.",
         "D": "O desenho infantil é um recurso para emocionar o adulto, não um material para crianças.",
         "E": "O cartaz não cobra as autoridades; ele indica um serviço que já existe (o 180)."},
        "Quem deve ligar para o 180, segundo o cartaz? Leia a frase final.",
        recs(28),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Campanha contra a violência doméstica: Ligue 180"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Desenho infantil como recurso de sensibilização")],
        "**Objetivo:** reconhecer a finalidade de uma campanha de utilidade pública.\n\n**O que facilita:** a chamada \"Ligue 180. Não se cale\". Foi uma das mais fáceis da prova, segundo os dados do INEP.\n\n**O que dificulta:** A e C parecem possíveis porque o cartaz fala de agressor e de mulher; o público-alvo, porém, é toda a população."
        + inep(28),
        "Analise com a turma o desenho: por que o pai é um monstro? O que muda quando a violência é vista pelos olhos da criança?",
        "A Central de Atendimento à Mulher (Ligue 180) funciona 24 horas, de graça, e também recebe denúncias pelo WhatsApp.",
        recsp(28),
        fontes(28)),
    "29": mc(
        "Texto I (gramática normativa de Rocha Lima): as regras da gramática se fundamentam nas obras dos grandes escritores, em cuja linguagem se espelha o que o uso estabilizou e consagrou. Texto II (Fernando Pessoa, *Livro do desassossego*): \"Gosto de dizer. Direi melhor: gosto de **palavrar**. As palavras são para mim corpos tocáveis, sereias visíveis [...]\"; certas páginas de Vieira, \"na sua fria perfeição de engenharia sintáctica\", o fazem tremer.\n\nA pergunta: que função da linguagem predomina nos dois textos?",
        "Os dois textos falam **da própria língua**: o primeiro, de onde vêm as regras da gramática; o segundo, do prazer com as palavras e com a sintaxe de bons escritores. É a função metalinguística, que coloca o foco no **código**, sendo ele o próprio objeto da mensagem. Resposta **B**.",
        {"A": "Essa é a função poética, presente no Texto II (\"sereias visíveis\"), mas não no Texto I, que é técnico.",
         "C": "Essa é a função emotiva, forte no Texto II, mas ausente no Texto I.",
         "D": "Essa é a função conativa (apelativa); nenhum dos textos tenta mudar o comportamento do leitor.",
         "E": "Essa é a função referencial; o Texto I é objetivo, mas o assunto de ambos é a língua."},
        "Qual é o assunto dos dois textos? Quando a língua fala da própria língua, que função é essa?",
        recs(29),
        [cl(LP, FUN, "Funções da linguagem", "Função metalinguística em gramática e em Fernando Pessoa"),
         cl(LP, FUN, "Intertextualidade", "Comparação de textos de gêneros diferentes sobre a língua")],
        "**Objetivo:** identificar a função da linguagem comum a dois textos bem diferentes.\n\n**O que facilita:** a palavra \"gramática\" no Texto I e \"palavrar\" no Texto II.\n\n**O que dificulta:** o Texto II é muito expressivo e puxa para as funções poética (A) e emotiva (C); é preciso achar o que vale para **os dois**."
        + inep(29),
        "Monte com a turma uma tabela das seis funções da linguagem com o \"foco\" de cada uma (emissor, receptor, mensagem, código, canal, referente) e classifiquem trechos curtos.",
        "Vídeos e perfis que explicam a origem e o uso das palavras (\"de onde vem essa expressão?\") são exemplos atuais de metalinguagem nas redes.",
        recsp(29),
        fontes(29)),
    "30": mc(
        "Poema \"Contranarciso\", de Paulo Leminski: \"em mim / eu vejo o outro / e outro / e outro / enfim dezenas / trens passando / vagões cheios de gente / centenas / o outro / que há em mim / é você / você / e você / assim como / eu estou em você / eu estou nele / em nós / e só quando / estamos em nós / estamos em paz / mesmo que estejamos a sós\".\n\nA pergunta: que nova dimensão da busca pela identidade o poema revela?",
        "Narciso via só a si mesmo no espelho; o \"Contranarciso\" se vê nos outros e se reconhece nos outros (\"eu estou em você\"). Só quando estamos \"em nós\" há paz. O poema revela a **percepção da empatia como fator de autoconhecimento**. Resposta **D**.",
        {"A": "O eu tem identidade: ele se reconhece nos outros e diz \"eu estou em você\".",
         "B": "\"Mesmo que estejamos a sós\" mostra paz, não angústia.",
         "C": "O eu não busca um \"eu autêntico\" isolado; o título nega a visão de Narciso, voltada só para si.",
         "E": "O poema mostra justamente o pertencimento (\"em nós\")."},
        "Lembre o mito de Narciso, que se apaixonou pela própria imagem. O que um \"contra-Narciso\" faria?",
        recs(30),
        [cl(LP, LIT, REP, "Identidade e alteridade em Contranarciso, de Leminski"),
         cl(LP, LIT, "relações entre literatura, outras artes e outros saberes", "Releitura do mito de Narciso")],
        "**Objetivo:** interpretar como um poema contemporâneo redimensiona o tema da identidade.\n\n**O que facilita:** o título e o verso \"eu estou em você\".\n\n**O que dificulta:** quem não conhece o mito de Narciso pode cair em C (descoberta do eu)."
        + inep(30),
        "Conte o mito de Narciso e peça que a turma escreva um poema curto chamado \"Contra-[algo]\", invertendo outro mito ou ditado.",
        "Pesquisas sobre empatia e saúde mental mostram que vínculos com outras pessoas são fator de proteção contra o isolamento.",
        recsp(30),
        fontes(30)),
    "31": mc(
        "Texto da *EFDeportes* sobre o **esporte-participação** (ou esporte popular): baseia-se no prazer lúdico, visa o bem-estar social, está ligado ao lazer e ao tempo livre, e tem como propósitos descontração, diversão, desenvolvimento pessoal e relacionamento. É a dimensão mais democrática do esporte: enquanto o esporte-performance só permite sucesso aos talentos, o esporte-participação \"favorece o prazer a todos que dele desejarem tomar parte\".\n\nA pergunta: onde está fundamentalmente presente esse sentido de esporte-participação?",
        "O esporte-participação é aberto a todos e busca inclusão e bem-estar. Entre as opções, só uma fala em ampliar quem participa: **as modalidades esportivas adaptadas, cujo objetivo é o maior engajamento dos cidadãos**. Resposta **E**.",
        {"A": "Jogos Olímpicos são o auge do esporte-performance, com atletas de alto rendimento.",
         "B": "Competições buscam vencedores; o texto diz que isso é do esporte-performance.",
         "C": "Campeonatos oficiais são esporte de rendimento, mesmo sendo o futebol popular.",
         "D": "Formar e descobrir talentos é exatamente a lógica do esporte-performance."},
        "Quatro alternativas falam de competição. Qual fala de participação de todos?",
        recs(31),
        [cl(EF, PC, "o esporte", "Esporte-participação x esporte-performance"),
         cl(EF, PC, "possibilidades de vivência crítica e emancipada do lazer", "Modalidades adaptadas e inclusão")],
        "**Objetivo:** aplicar um conceito do texto a situações concretas.\n\n**O que facilita:** as alternativas A a D falam todas de competição e talento. Foi uma das mais fáceis da prova, segundo os dados do INEP.\n\n**O que dificulta:** C usa a palavra \"popular\", que também aparece no texto, mas no sentido de modalidade conhecida, não de participação aberta."
        + inep(31),
        "Proponha que a turma adapte as regras de um esporte conhecido para que todos possam jogar juntos (por exemplo, vôlei sentado ou futebol com regras de rodízio).",
        "O Brasil ficou entre os dez primeiros no quadro de medalhas das Paralimpíadas de Paris 2024, o que ampliou a visibilidade das modalidades adaptadas.",
        recsp(31),
        fontes(31)),
    "32": mc(
        "Trecho da peça *O bem amado*, de Dias Gomes. Odorico, recém-empossado prefeito de Sucupira, discursa da janela: \"Povo sucupirano! **Agoramente** já investido no cargo de Prefeito, aqui estou para receber a confirmação, a ratificação, a autenticação e por que não dizer a sagração do povo que me elegeu.\" Promete construir o cemitério: \"Botando de lado os **entretantos** e partindo pros **finalmente**, [...] **prafrentemente** vocês já poderão morrer descansados [...] E quem votou em mim [...] tem enterro e cova de graça.\"\n\nA pergunta: além de entreter, que outra função do gênero fica explícita no trecho?",
        "Odorico fala difícil e errado (neologismos como \"agoramente\" e \"prafrentemente\"), troca voto por favor (cova de graça para quem votou nele) e transforma um cemitério em grande obra. O texto ri disso para **criticar satiricamente o comportamento de pessoas públicas**. Resposta **A**.",
        {"B": "A peça não fala de falta de verbas; Odorico promete e realiza a obra.",
         "C": "Os neologismos de Odorico servem para ridicularizar o político demagogo, não para censurar quem não domina a norma em eventos.",
         "D": "A \"morte descansada\" é ironia sobre a obra eleitoreira, não preocupação com expectativa de vida.",
         "E": "O trecho não trata de agentes públicos apoiando governantes; trata do próprio prefeito e de sua relação com os eleitores."},
        "O que há de engraçado e de errado no discurso e na promessa de Odorico? A quem essa crítica se aplica na vida real?",
        recs(32),
        [cl(LP, LIT, GEN, "Comédia e sátira política em O bem amado"),
         cl(ART, ARV, "Teatro", "Função crítica do teatro: Dias Gomes")],
        "**Objetivo:** reconhecer a função crítica (sátira) de um texto teatral.\n\n**O que facilita:** o exagero cômico do discurso e a troca de voto por cova.\n\n**O que dificulta:** C atrai quem nota os neologismos, mas eles são recurso de sátira, não alvo da crítica."
        + inep(32),
        "Peça que a turma reescreva o discurso de Odorico como notícia de jornal e discuta o que se perde e o que se ganha sem o humor.",
        "Odorico Paraguaçu virou símbolo do político demagogo; a novela (1973) e o filme (2010) mantiveram a peça conhecida de várias gerações.",
        recsp(32),
        fontes(32)),
    "33": mc(
        "Resenha do filme *O homem do futuro* (site Adoro Cinema): João/Zero (Wagner Moura) é um cientista genial mas infeliz, porque \"há 20 anos atrás foi humilhado\" numa festa e perdeu Helena. Uma experiência \"permite que ele **faça** uma viagem no tempo\"; \"quando ele **retorna**, **descobre** que sua vida mudou totalmente e agora **precisa** encontrar um jeito de mudar essa história\". \"Será que ele conseguirá acertar as coisas?\"\n\nA pergunta: que aspecto da organização gramatical atualiza os eventos e ajuda a despertar o interesse do leitor?",
        "Os fatos do filme são contados no presente do indicativo (\"é\", \"permite\", \"retorna\", \"descobre\", \"precisa\"), como se acontecessem agora, diante do leitor. Isso **atualiza** a história. Resposta **B**.",
        {"A": "\"Há 20 anos atrás\" é uma redundância (\"há\" já indica passado); não atualiza nada.",
         "C": "\"Mas\" marca contraste entre ideias; não traz os fatos para o presente.",
         "D": "A pergunta final desperta curiosidade, mas não \"atualiza os eventos\", que é o que o enunciado pede.",
         "E": "O pronome \"ele\" faz a coesão (retoma o protagonista); não tem relação com o tempo dos fatos."},
        "O enunciado pede o que **atualiza** os eventos, ou seja, o que os traz para o \"agora\". Que tempo verbal faz isso?",
        recs(33),
        [cl(LP, ASP, REG, "Presente do indicativo com valor de atualização em sinopse"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Resenha/sinopse de filme")],
        "**Objetivo:** reconhecer o efeito do presente do indicativo na narração.\n\n**O que facilita:** os verbos no presente estão citados na própria alternativa.\n\n**O que dificulta:** D também fala em \"despertar o interesse\" e é muito atraente; o aluno precisa notar a palavra \"atualiza\". Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(33),
        "Peça que a turma reescreva a sinopse no pretérito (\"retornou\", \"descobriu\") e compare o efeito das duas versões.",
        "Sinopses de filmes e séries em plataformas de streaming continuam usando o presente para contar o enredo e prender quem está escolhendo o que assistir.",
        recsp(33),
        fontes(33)),
    "34": mc(
        "Cartaz publicado na revista *Época*: um menino sorridente abraça um livro (*Adivinha quanto*). Título: \"**Leia para uma criança.**\" Subtítulo: \"A cada livro, o Brasil inteiro vira a página.\" Texto: \"Gostar de ler é o início de uma história cheia de descobertas e aprendizados na vida da criança. E tudo começa quando você abre um livro para ela.\"\n\nA pergunta: os objetivos do cartaz se voltam para a conscientização sobre a necessidade de quê?",
        "O cartaz pede que adultos leiam para crianças, porque \"gostar de ler é o início\" e \"tudo começa\" quando alguém abre um livro para ela. O objetivo é que **a formação leitora comece na infância**. Resposta **B**.",
        {"A": "O cartaz não fala de escola nem de frequência escolar.",
         "C": "Alfabetização é aprender a ler; o cartaz fala de criar o gosto pela leitura ouvindo histórias, mesmo antes de a criança saber ler.",
         "D": "Os livros aparecem como exemplos, mas o cartaz não busca vender livros nem ampliar o mercado.",
         "E": "O apelo é feito a \"você\" (pais, adultos), não às escolas."},
        "A quem o cartaz se dirige quando diz \"você abre um livro para ela\"? E o que essa pessoa deve fazer?",
        recs(34),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Campanha de incentivo à leitura na infância"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Texto e imagem em cartaz publicitário")],
        "**Objetivo:** identificar a finalidade de uma campanha.\n\n**O que facilita:** o imperativo \"Leia para uma criança\". Foi a questão mais fácil da prova, segundo os dados do INEP.\n\n**O que dificulta:** C confunde formação do leitor com alfabetização."
        + inep(34),
        "Organize uma \"hora do conto\" em que os alunos do ensino médio leiam para crianças de uma escola próxima ou da família.",
        "A pesquisa Retratos da Leitura no Brasil aponta a influência de quem lê para a criança (mãe, pai, professor) na formação do gosto pela leitura.",
        recsp(34),
        fontes(34)),
    "35": mc(
        "Texto \"Aí pelas três da tarde\", de Raduan Nassar (*Menina a caminho*). O texto se dirige diretamente ao leitor: \"Nesta sala atulhada de mesas, máquinas e papéis, onde invejáveis escreventes dividiram entre si o bom-senso do mundo [...] (espécie da qual **você, milenarmente cansado**, talvez se sinta um tanto excluído), **largue tudo** de repente [...], componha uma cara de louco quieto [...], dê um largo \"ciao\" ao trabalho do dia [...]. Mas não exagere na medida e suba sem demora ao quarto [...], tirando a roupa do corpo como se retirasse a importância das coisas\".\n\nA pergunta: que estratégia de envolvimento do leitor caracteriza o texto?",
        "O texto chama o leitor de \"você\" e já lhe atribui um estado (\"milenarmente cansado\", \"talvez se sinta excluído\"). O leitor se reconhece nesse retrato e entra na cena. A estratégia é a **explicitação do interlocutor**. Resposta **C**.",
        {"A": "Os imperativos (\"largue\", \"componha\", \"suba\") organizam o texto como uma série de instruções; mas quem se envolve com elas é o \"você\" que o texto nomeia e descreve. É a alternativa que mais atrai.",
         "B": "\"Mas\" introduz uma ressalva ao conselho anterior; contraposição não é o recurso de envolvimento.",
         "D": "A descrição da sala situa a cena, mas não chama o leitor para dentro dela.",
         "E": "A comparação (\"como se retirasse a importância das coisas\") cria uma imagem; não se dirige ao leitor."},
        "Em qual trecho o texto fala diretamente com quem está lendo e diz como essa pessoa se sente?",
        recs(35),
        [cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Interlocução direta com o leitor em Raduan Nassar"),
         cl(LP, LIT, GEN, "Narrativa em segunda pessoa e imperativo")],
        "**Objetivo:** identificar recursos linguísticos que envolvem o leitor.\n\n**O que facilita:** o \"você\" aparece explícito em C.\n\n**O que dificulta:** o texto inteiro está no imperativo, o que torna A muito atraente; o aluno precisa ver que o envolvimento se apoia em quem é chamado (\"você, milenarmente cansado\"), e não só nas ordens."
        + inep(35)
        + "\n\n**Atenção às fontes:** encontramos a página da Descomplica desta questão, mas o resumo exibido na busca sugeria a letra D (descrição do espaço) e não conseguimos abri-la para conferir. Pelo texto, D não se sustenta: a descrição da sala apenas situa a cena e não interpela o leitor; a única alternativa que disputa com C é A, porque o texto inteiro está no imperativo. Seguimos o gabarito oficial (C) e deixamos essa página só nas fontes consultadas."
        + sem_fonte("pelo que cada exemplo faz com o leitor: só o de C o nomeia (\"você\") e lhe atribui sentimentos, o que o põe dentro da cena",
                    "por eliminação: contraposição (B), descrição (D) e comparação (E) não se dirigem ao leitor; a prescrição (A) depende de haver um interlocutor explícito, que é o recurso pedido",
                    "C", abre="como a única resolução vista não pôde ser conferida, não a usamos como apoio."),
        "Peça que a turma reescreva o trecho trocando \"você\" por \"ele\" e discuta o que muda no efeito sobre o leitor.",
        "Textos em segunda pessoa são comuns em publicidade e em posts de redes sociais (\"Você também se sente cansado?\") justamente para criar identificação.",
        recsp(35),
        fontes(35)),
}

salvar(PROVA, F)

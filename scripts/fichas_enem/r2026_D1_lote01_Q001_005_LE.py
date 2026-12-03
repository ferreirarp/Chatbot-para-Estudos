#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 1 a 5 (inglês e espanhol)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D1_CD1"
ING, ESP = "Língua Inglesa", "Língua Espanhola"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
LE = "Língua estrangeira: leitura e gramática (complemento)"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
OT = "https://www.otempo.com.br/enem/2026/questao-{n}-{l}-dia-1"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2026/primeiro-dia/{s}/"
TM = "https://www.todamateria.com.br/linguagens-enem-2026-as-questoes-resolvidas-comentadas/"

novo("tm_lc", "ENEM 2026: questões de Linguagens resolvidas e comentadas (Toda Matéria)", TM, "comentario")
SLUG = {
    "1i": "nesse-texto-o-sentido-de-teach-cumpre-o-objetivo-de-destacar-o-desafio-de",
    "2i": "nesse-poema-ao-abordar-sua-experiencia-de-interacao-com-o-livro-o-eu-lirico-ressalta-oa",
    "3i": "nesse-texto-de-alice-walker-a-repeticao-do-vocabulo-one-enfatiza-o",
    "1e": "nesse-texto-o-vocabulo-envase-reforca-uma-critica-aoa",
    "2e": "nesse-texto-propoe-se-uma-reflexao-sobre",
    "3e": "nessa-letra-de-cancao-a-pluralidade-etnica-e-cultural-das-americas-e-invocada-pelo-eu-lirico-na",
    "4e": "a-estrutura-desse-microconto-evidencia-que-oa",
    "5e": "nessa-sinopse-do-romance-do-escritor-guatemalteco-javier-payeras-tanto-a-expressao-dias-amarillos-que-intitula-a-obra-quanto-a-expressao-ictericia-social-referem",
}
for k, s in SLUG.items():
    lingua = "inglês" if k.endswith("i") else "espanhol"
    novo(f"desc{k}", f"Resolução da questão {k[:-1]} de {lingua} (Descomplica)", DESC.format(s=s), "comentario")
for n, l in ((1, "ingles"), (2, "ingles"), (3, "ingles"), (4, "ingles"), (5, "ingles"), (2, "espanhol"), (3, "espanhol"), (4, "espanhol"), (5, "espanhol")):
    lingua = "inglês" if l == "ingles" else "espanhol"
    novo(f"ot{n}{l[0]}", f"Questão {n} de {lingua}: enunciado e resolução (O Tempo)", OT.format(n=n, l=l), "comentario")
novo("guadalupe", "Tratado de Guadalupe Hidalgo", "https://pt.wikipedia.org/wiki/Tratado_de_Guadalupe_Hidalgo", "wikipedia")
novo("anafora", "Anáfora (figura de linguagem)", "https://pt.wikipedia.org/wiki/An%C3%A1fora", "wikipedia")
novo("aliteracao", "Aliteração (definição no Wikcionário)", "https://pt.wiktionary.org/wiki/alitera%C3%A7%C3%A3o", "wikipedia")
novo("spanglish", "O que é spanglish? (Superinteressante)", "https://super.abril.com.br/cultura/o-que-e-spanglish/", "artigo")
novo("galeano", "Eduardo Galeano (Wikipedia em espanhol)", "https://es.wikipedia.org/wiki/Eduardo_Galeano", "wikipedia")

F = {
    "1-ingles": mc(
        "O trecho é do romance *A Little Life*, de Hanya Yanagihara. O narrador diz qual é o \"segredo\" da amizade: procurar pessoas **melhores do que você**. Ele explica que \"melhores\" não quer dizer mais espertas nem mais descoladas, e sim **mais gentis, generosas e capazes de perdoar**. Depois, é preciso **valorizá-las pelo que podem ensinar** (*teach*), ouvir o que dizem sobre você e confiar nelas.\n\nA pergunta: que desafio o verbo *teach* ajuda a destacar?",
        "Se os amigos são \"melhores\" em bondade e generosidade, eles têm algo a **ensinar**. O texto pede que você os aprecie por isso e escute o que dizem, mesmo quando dói. O desafio, então, é **reconhecer e valorizar a sabedoria dos amigos**. Resposta **B**.",
        {"A": "O texto não fala de amizades falsas. Fala de como cultivar boas amizades.",
         "C": "É quase o contrário: o conselho é procurar quem é **melhor** que você, não quem é parecido com você.",
         "D": "Ninguém precisa \"vencer\" os amigos. A ideia é aprender com eles, não superá-los.",
         "E": "Não há amigos autoritários no texto. Os amigos descritos são gentis e generosos."},
        "Numa questão sobre o sentido de uma palavra, leia a **frase inteira** em que ela aparece. *Teach* (ensinar) faz par com *listen* (ouvir) e *appreciate* (valorizar): é sobre aprender com o outro.",
        [rec("ot1i", "correta", "O Tempo"), rec("desc1i", "analise", "Descomplica"), rec("tm_lc", "dica", "Toda Matéria")],
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Sentido do verbo teach no trecho sobre amizade"),
         cl(ING, LIT, GEN, "Fragmento de romance: reflexão sobre amizade")],
        "**Objetivo:** reconhecer o efeito de sentido de um vocábulo dentro do argumento do texto.\n\n**O que facilita:** o vocabulário é simples e a ideia de \"aprender com os amigos\" está explícita.\n\n**O que dificulta:** a palavra *better* pode levar o aluno a D (\"superar\") ou a C (comparar semelhanças). Quem traduz só *teach* sem olhar o contexto tem pouco apoio para decidir.",
        "Peça que os alunos sublinhem, no trecho, os adjetivos que descrevem o amigo ideal (*kinder*, *more generous*, *more forgiving*) e os verbos do que se deve fazer (*appreciate*, *listen*, *trust*). Com esses dois grupos no quadro, a alternativa correta aparece sem tradução palavra por palavra.",
        "*A Little Life* (2015) foi finalista do Booker Prize e ganhou nova popularidade nas redes sociais de leitores, como o BookTok. É um bom gancho para conversar sobre como os jovens escolhem o que ler hoje.",
        recp("ot1i", "desc1i"),
        (OT.format(n=1, l="ingles"), DESC.format(s=SLUG["1i"]), TM)),
    "2-ingles": mc(
        "No poema \"I Opened a Book\", de Julia Donaldson, o eu lírico conta o que viveu ao ler: **entrou no livro**, deixou a casa e a cidade para trás, vestiu uma capa mágica, lutou com um dragão, jantou com um rei e fez amigos. No fim, **sai do livro**: a cadeira e a casa continuam iguais, mas agora ele tem **\"um livro dentro de si\"**.\n\nA pergunta: o que o eu lírico ressalta sobre essa experiência?",
        "O mundo de fora não muda (\"my chair and my house are just the same\"), mas **quem leu mudou**: carrega o livro por dentro. A leitura é apresentada como uma viagem que **transforma** o leitor. Resposta **A**.",
        {"B": "A leitura do poema é **individual**: o tempo todo é \"I\" (eu). Não há grupo lendo junto.",
         "C": "O poema não fala de ensinar conteúdos nem da poesia como ferramenta escolar. Fala do efeito da leitura sobre quem lê.",
         "D": "Não há menção a obras clássicas. As imagens (capa, anel, dragão, \"felizes para sempre\") lembram contos de fadas e fantasia em geral.",
         "E": "É o contrário: a experiência descrita é **imaginativa e pessoal**, cheia de emoções (\"tears and laughter\")."},
        "Em poemas, preste atenção no **último verso**: muitas vezes é ali que o sentido se fecha. Aqui, a virada vem com *But*: \"But I have a book inside me\".",
        [rec("ot2i", "correta", "O Tempo"), rec("desc2i", "analise", "Descomplica"), rec("tm_lc", "dica", "Toda Matéria")],
        [cl(ING, LIT, GEN, "Poema: a leitura como viagem que transforma o leitor"),
         cl(ING, LE, "Compreensão global do texto", "Contraste entre o mundo exterior inalterado e o leitor modificado")],
        "**Objetivo:** identificar o tema central de um poema a partir da sua estrutura (entrada no livro, aventura, saída).\n\n**O que facilita:** o poema é narrativo, com vocabulário concreto e imagens conhecidas.\n\n**O que dificulta:** D pode atrair quem associa dragões e reis a \"clássicos\". E pode atrair quem confunde o fato de o mundo exterior não mudar com uma leitura \"objetiva\".",
        "Leia o poema em voz alta e peça que a turma divida o texto em três momentos: entrar, viver, sair. Depois, cada aluno escreve uma frase em português completando: \"Saí do livro, mas...\". A ideia de transformação aparece nas respostas.",
        "Julia Donaldson é autora de livros infantis muito conhecidos, como *O Grúfalo*. Vale discutir com a turma o que faz alguém gostar de ler e quais livros \"ficaram dentro\" de cada um.",
        recp("ot2i", "desc2i"),
        (OT.format(n=2, l="ingles"), DESC.format(s=SLUG["2i"]), TM)),
    "3-ingles": mc(
        "O texto é de Alice Walker, escritora estadunidense, em um livro sobre suas viagens a regiões em guerra (Ruanda, leste do Congo, Palestina e Israel). Ela diz que o que acontece à humanidade **acontece a todos nós**: \"we live in one world\", \"we are one people\". No fim, repete *one* várias vezes: só existe **uma** filha, **um** pai, **uma** mãe... e até **um** cachorro, gato ou burro: **o que está bem na sua frente**.\n\nA pergunta: o que a repetição de *one* enfatiza?",
        "A repetição (uma **anáfora**) insiste que todos fazem parte de **um só mundo e um só povo**. Por isso, a dor de uma mãe que perdeu a filha \"pertence a todos nós\", e cabe a nós ajudar. Pôr-se no lugar do outro e agir por ele é o **princípio da empatia**. Resposta **E**.",
        {"A": "As palavras de família (filha, pai, mãe) aparecem como **exemplos**, mas a lista inclui animais e a ideia vai além da família: vale para qualquer ser \"à sua frente\".",
         "B": "O texto não olha para o passado com saudade. Ele fala do que está acontecendo agora e do que devemos fazer.",
         "C": "A violência é citada (\"cruelty\", \"screams\"), mas o foco é a responsabilidade de todos, não o medo.",
         "D": "Não há conflito entre gerações. Pais, filhos e tios aparecem juntos, como parte do mesmo todo."},
        "Quando o enunciado pergunta pelo efeito de uma **repetição**, procure a ideia que se repete junto com a palavra. Aqui, *one* sempre vem ligado a \"todos nós\", \"um mundo\", \"um povo\".",
        [rec("ot3i", "correta", "O Tempo"), rec("anafora", "dica"), rec("desc3i", "analise", "Descomplica")],
        [cl(ING, "Estudo do texto", "modos de organização da composição textual", "Repetição de one como recurso de ênfase"),
         cl(ING, LE, "Compreensão global do texto", "Empatia e humanidade comum no ensaio de Alice Walker")],
        "**Objetivo:** reconhecer o efeito de sentido de um recurso de repetição.\n\n**O que facilita:** as expressões \"one world\" e \"one people\" aparecem antes da lista e já indicam a ideia de unidade.\n\n**O que dificulta:** a enumeração de membros da família pode levar a A; as referências a guerras podem levar a C.",
        "Mostre outros textos com repetição intencional (um trecho de discurso, uma letra de música em português) e pergunte o que a palavra repetida \"martela\" na cabeça do leitor. Depois, volte ao texto de Alice Walker.",
        "Alice Walker é autora de *A Cor Púrpura*, romance premiado com o Pulitzer. Conflitos citados no livro, como o da Palestina e Israel, continuam no noticiário e permitem discutir ajuda humanitária e solidariedade internacional.",
        recp("ot3i", "anafora"),
        (OT.format(n=3, l="ingles"), DESC.format(s=SLUG["3i"]))),
    "4-ingles": mc(
        "No poema de Aurora Levins Morales, o eu lírico se apresenta: é \"filha das Américas\", **mestiça** do Caribe, **judia porto-riquenha** dos Estados Unidos, imigrante, filha e neta de imigrantes. Fala inglês com paixão, mas o espanhol está \"na carne\"; diz que não é europeia, embora \"a Europa viva\" nela; e termina: \"minha primeira língua foi o **Spanglish**\".\n\nA pergunta: o que o eu lírico evidencia ao falar de imigração?",
        "O eu lírico junta várias origens (caribenha, judaica, estadunidense, porto-riquenha, europeia) e várias línguas (inglês, espanhol e a mistura das duas). Ele não escolhe uma só: **é feito de todas**. Isso é uma **formação intercultural**. Resposta **D**.",
        {"A": "Ele diz o contrário: \"I am not European\". A Europa vive nele, mas ele não tem casa lá.",
         "B": "Os guetos de Nova York aparecem como algo que ele **nunca conheceu**. Não há elogio a uma cultura de guetos.",
         "C": "\"Garlic and mangoes\" (alho e mangas) é uma imagem para descrever a **língua espanhola**, não um elogio à culinária.",
         "E": "Não há prioridade. O inglês é a língua da consciência; o espanhol é a do corpo e da poesia. As duas convivem."},
        "Cuidado com alternativas que pegam **uma palavra do texto** (gueto, gastronomia, Europa) e dão a ela um sentido que o texto não tem. Confira se a frase original confirma ou nega.",
        [rec("ot4i", "correta", "O Tempo"), rec("spanglish", "dica", "Superinteressante")],
        [cl(ING, LIT, GEN, "Poema sobre identidade de imigrantes latinos nos EUA"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Identidade múltipla: mestiçagem, línguas e Spanglish")],
        "**Objetivo:** identificar como o eu lírico constrói uma identidade múltipla.\n\n**O que facilita:** a repetição de \"I am\" organiza o poema como uma autodescrição.\n\n**O que dificulta:** os distratores aproveitam palavras do texto (Europe, ghettos, garlic and mangoes) com sentido distorcido; exige atenção às negações (\"I have never known\", \"I am not European\").",
        "Proponha que cada aluno escreva um pequeno poema \"Eu sou...\" com as origens da sua família (cidade dos avós, comidas, jeitos de falar). Compare com o poema e discuta a ideia de identidade como mistura.",
        "Os latinos são o maior grupo minoritário dos Estados Unidos, e as políticas de imigração do país são tema frequente no noticiário. O Spanglish é estudado por linguistas como fenômeno legítimo de contato entre línguas.",
        recp("ot4i", "spanglish"),
        (OT.format(n=4, l="ingles"), "https://canetinha.com/questao/81031")),
    "5-ingles": mc(
        "O texto é da revista *Teen Vogue*, num guia para quem vai votar pela primeira vez nos EUA. A autora diz que **deixar de votar não tira você do sistema político**: leis e políticos continuam afetando sua vida. Usa uma comparação: se a cantina serve cachorro-quente ou hambúrguer e você não escolhe, **vai comer um dos dois do mesmo jeito**. E pergunta: por que deixar outra pessoa decidir seu futuro? Termina indicando onde buscar informações para se registrar e votar.\n\nA pergunta: com que finalidade o texto conversa diretamente com o leitor?",
        "O texto usa \"you\", perguntas e uma comparação do dia a dia para **convencer** o leitor jovem de que votar vale a pena, e ainda mostra o caminho prático para isso. A finalidade é **incentivar o exercício do voto**. Resposta **C**.",
        {"A": "O texto não explica regras eleitorais. Ele só indica **onde** procurar prazos e informações.",
         "B": "Não há nada sobre empreendedorismo. A cantina é só uma comparação para falar de escolha.",
         "D": "O texto não discute se as leis eleitorais são boas ou ruins. O assunto é a importância de participar.",
         "E": "As faculdades aparecem como lugar para achar **informação** sobre o voto (\"voter resources page\"), não como locais de votação."},
        "Em textos que falam com \"você\", pergunte: **o que o autor quer que eu faça?** A resposta costuma ser a finalidade do texto.",
        [rec("ot5i", "correta", "O Tempo"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(ING, ARG, "relação entre usos e propósitos comunicativos", "Texto de revista que incentiva jovens a votar"),
         cl(ING, ARG, "papéis sociais e comunicativos dos interlocutores", "Interlocução direta com o leitor (you, perguntas)")],
        "**Objetivo:** reconhecer a finalidade de um texto de orientação com apelo ao leitor.\n\n**O que facilita:** a pergunta retórica \"why would you let anyone else decide your future?\" deixa clara a intenção de convencer.\n\n**O que dificulta:** E pode atrair quem lê *colleges* e *ballot* na mesma frase sem perceber que as faculdades são citadas como fonte de informação.",
        "Compare o texto com campanhas brasileiras de incentivo ao título de eleitor para jovens de 16 e 17 anos. Peça que a turma identifique, nos dois, os recursos usados para convencer (perguntas, \"você\", exemplos do cotidiano).",
        "No Brasil, o voto é facultativo para quem tem 16 ou 17 anos, e a Justiça Eleitoral costuma fazer campanhas para jovens tirarem o título. Nos EUA, o voto não é obrigatório e o eleitor precisa se registrar antes.",
        recp("ot5i", "tm_lc"),
        (OT.format(n=5, l="ingles"), "https://www.terra.com.br/noticias/educacao/enem/enem-2026-voce-conseguiria-responder-as-perguntas-do-1-dia-faca-a-prova-azul,cdb8bfa488186533a430799d9dee3300oesh79as.html", TM)),
    "1-espanhol": mc(
        "Na tirinha de Gaturro (do cartunista argentino Nik), várias pessoas fazem de tudo **\"para parecer\"**: compram o celular mais novo, fazem cirurgias e botox, compram carro e roupas de marca, redecoram a casa, fazem pilates. No último quadro, todas vão ao shopping comprar um livro de autoajuda que diz: \"o importante não é o ***envase***, é o que levamos dentro\".\n\nA pergunta: que crítica a palavra *envase* reforça?",
        "*Envase* significa **embalagem, recipiente**. Na frase do livro, é a aparência: o \"lado de fora\" das pessoas. A graça está na contradição: todo mundo vive para a aparência e, ao mesmo tempo, compra um livro que diz que aparência não importa. A crítica é à **hipocrisia** de quem diz valorizar o interior, mas se preocupa só com a imagem. Resposta **A**.",
        {"B": "Pilates e cirurgias aparecem como meios de **parecer** mais jovem ou mais magro, não como cuidado com a saúde.",
         "C": "O envelhecimento aparece em um quadro só. A crítica central é a contradição entre discurso e prática.",
         "D": "Os bens de luxo fazem parte da lista, mas a palavra *envase* aponta para a aparência em geral, não para o consumo de luxo.",
         "E": "O celular aparece só no primeiro quadro. Tecnologia não é o foco da tirinha."},
        "*Envase* é um **falso amigo**: não é \"envio\". Em espanhol, quer dizer embalagem. Em tirinhas, o humor costuma estar no **último quadro**, que contradiz os anteriores.",
        [rec("desc1e", "correta", "Descomplica")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Envase (embalagem) como metáfora da aparência"),
         cl(ESP, "Estudo do texto", "modos de organização da composição textual", "Tirinha: ironia entre a fala final e os quadros anteriores")],
        "**Objetivo:** relacionar o sentido de uma palavra ao efeito crítico e irônico da tirinha.\n\n**O que facilita:** a repetição de \"para parecer\" em todos os quadros prepara a ironia final.\n\n**O que dificulta:** cada distrator pega um quadro isolado (celular, cirurgia, roupas de marca, pilates). Quem não lê a tirinha como um todo pode escolher um deles. Saber o sentido de *envase* ajuda muito.",
        "Mostre a tirinha sem o último quadro e peça que a turma descreva o que as pessoas têm em comum. Depois revele o final e pergunte onde está a contradição. Aproveite para montar uma lista de falsos amigos do espanhol (*envase*, *exquisito*, *polvo*, *oficina*).",
        "A pressão estética nas redes sociais, com filtros e procedimentos estéticos cada vez mais comuns entre jovens, é tema atual e se liga diretamente à crítica da tirinha.",
        recp("desc1e"),
        (DESC.format(s=SLUG["1e"]),)),
    "2-espanhol": mc(
        "No microconto \"El miedo\" (O medo), de Eduardo Galeano, alguém ganha um **porquinho-da-índia** (*conejo de Indias*) que chega numa gaiola. Ao meio-dia, o narrador abre a porta da gaiola. À noite, encontra o animal **do mesmo jeito**: lá dentro, grudado nas grades, \"tremendo de susto da liberdade\".\n\nA pergunta: sobre o que o texto propõe uma reflexão?",
        "O bicho tem a porta aberta e não sai: **tem medo da liberdade**, porque ela é algo novo e desconhecido. O texto usa o animal para falar de algo humano: às vezes preferimos ficar \"presos\" ao que conhecemos a enfrentar o novo. É o **receio diante de mudanças**. Resposta **A**.",
        {"B": "O porquinho-da-índia é um animal doméstico, e ninguém o maltrata. O narrador até abre a gaiola.",
         "C": "O texto começa com um presente, mas não fala de dificuldade para escolhê-lo.",
         "D": "Não há descuido: o narrador dá ao animal a chance de sair.",
         "E": "Não se fala de solidão. O foco é o medo de sair da situação conhecida."},
        "Em microcontos, o **título** costuma ser a chave. Aqui, \"El miedo\" + \"susto de la libertad\" apontam a resposta.",
        [rec("ot2e", "correta", "O Tempo"), rec("desc2e", "analise", "Descomplica"), rec("galeano", "dica")],
        [cl(ESP, LIT, GEN, "Microconto: o medo da liberdade como metáfora"),
         cl(ESP, LE, "Compreensão global do texto", "Reflexão sobre a mudança a partir de uma situação cotidiana")],
        "**Objetivo:** interpretar o sentido figurado de uma narrativa curta.\n\n**O que facilita:** o título e a expressão final explicitam o tema.\n\n**O que dificulta:** o tema \"animal na gaiola\" pode puxar para B ou D, que leem o texto de forma literal.",
        "Peça que a turma reescreva o microconto trocando o animal por uma pessoa numa situação real (mudar de escola, sair de casa, terminar um namoro). A metáfora fica clara quando o aluno a aplica.",
        "Eduardo Galeano (1940-2015), uruguaio, é autor de *As Veias Abertas da América Latina* e de muitos textos curtos, como os de *O Livro dos Abraços*, de onde costumam sair questões de vestibular.",
        recp("ot2e", "galeano"),
        (OT.format(n=2, l="espanhol"), DESC.format(s=SLUG["2e"]), "https://canetinha.com/questao/81028")),
    "3-espanhol": mc(
        "Na canção \"Somos más americanos\" (gravada pela banda mexicana Maná), o eu lírico responde a quem manda ele \"voltar para a sua terra\". Ele diz: \"eu não cruzei a fronteira, **a fronteira me cruzou**\"; lembra que \"tiraram oito estados\" do México; e afirma que, se voltarmos alguns séculos, os povos formados por **indígenas de dois continentes misturados com o espanhol** são \"mais americanos que o filho de anglo-saxão\".\n\nA pergunta: em que momento a pluralidade étnica e cultural das Américas é invocada?",
        "A mistura de povos (\"indios de dos continentes, mezclados con el español\") aparece para mostrar que os hispânicos estão na América **há muito mais tempo** do que os descendentes de anglo-saxões. Ou seja, a diversidade é usada para **reafirmar a presença histórica do povo hispânico na formação da América**. Resposta **C**.\n\n*Atenção:* no banco de questões, o texto das alternativas B, C e D aparece deslocado. Na prova, a C é \"reafirmação da presença histórica do povo hispânico na formação da América\".",
        {"A": "O eu lírico diz que não vem \"dar guerra\", mas não faz uma súplica pelo fim de um conflito.",
         "B": "O texto não fala de direito de ir e vir. Fala de quem chegou primeiro à terra.",
         "D": "A crítica à fronteira existe (\"Ellos pintaron la raya\"), mas não é ali que se invoca a **mistura étnica**. A pergunta é sobre a pluralidade de povos.",
         "E": "A perda dos \"ocho estados\" é lembrada, mas o eu lírico não exige a devolução."},
        "Leia o **comando** com cuidado: ele não pergunta o tema geral, e sim **onde** a diversidade étnica aparece. Procure no texto o verso que fala de mistura de povos e veja para que ele serve.",
        [rec("ot3e", "correta", "O Tempo"), rec("guadalupe", "E"), rec("desc3e", "analise", "Descomplica")],
        [cl(ESP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Canção sobre a fronteira EUA-México e a identidade hispânica"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Mestiçagem e presença histórica hispânica nas Américas")],
        "**Objetivo:** identificar a função argumentativa de um elemento do texto (a mestiçagem) dentro da canção.\n\n**O que facilita:** o refrão \"Somos más americanos\" resume a tese.\n\n**O que dificulta:** D e E também dizem coisas que estão na letra; é preciso ligar a pergunta (pluralidade étnica) ao verso certo.\n\n**Observação para o banco:** o texto das alternativas B, C e D está com quebras de linha deslocadas (o final de uma alternativa aparece no começo da seguinte). A letra C da prova é \"reafirmação da presença histórica do povo hispânico na formação da América\", conforme o caderno publicado.",
        "Mostre um mapa do México antes e depois de 1848 e explique a guerra entre México e Estados Unidos. Depois, ouça a canção e peça que a turma relacione \"la frontera me cruzó\" com o mapa.",
        "Pelo Tratado de Guadalupe Hidalgo (1848), que encerrou a guerra entre os dois países, o México cedeu aos EUA territórios onde hoje ficam estados como Califórnia e Arizona. A política migratória na fronteira continua sendo tema central da política estadunidense.",
        recp("ot3e", "guadalupe"),
        (OT.format(n=3, l="espanhol"), DESC.format(s=SLUG["3e"]), "https://download.inep.gov.br/enem/provas_e_gabaritos/2026_PV_impresso_D1_CD2.pdf")),
    "4-espanhol": mc(
        "O microconto \"Palabras parcas\" (palavras escassas), de Luisa Valenzuela, é escrito quase só com palavras que **começam com a letra A**. Primeiro, descreve Abelardo Arsaín: advogado argentino, astuto, elegante, amável, mas também ambicioso e autoritário. Depois, a história avança: abraços sufocantes, ele fica agressivo, pega uma arma, **ataca, assassina**, é preso e... **absolvido por legítima defesa**. Termina com \"¡Ay!\".\n\nA pergunta: o que a estrutura do texto evidencia?",
        "Não há frases longas: a história é contada por uma **corrente de palavras** soltas, todas ligadas pelo som do A. Mesmo assim, há começo (quem ele é), meio (a violência cresce) e fim (crime e absolvição). É o **encadeamento das palavras** que garante a sequência da narrativa. Resposta **B**.",
        {"A": "A mudança do personagem (de amável a assassino) é feita por adjetivos, substantivos e verbos, não por advérbios. Quase não há advérbios no texto.",
         "C": "Há verbos (*arremete*, *ataca*, *asesina*), e a história é compreensível. A escassez de palavras é o recurso do texto, não um problema.",
         "D": "O \"¡Ay!\" fecha o conto com um lamento, mas não muda o que foi contado.",
         "E": "Os adjetivos não exaltam Abelardo: começam elogiosos, mas logo mostram um homem autoritário e violento."},
        "Em textos experimentais, pergunte: **como** a história é contada? Aqui, a aliteração (repetição do som A) é a \"cola\" que liga as palavras e faz a narrativa andar.",
        [rec("ot4e", "correta", "O Tempo"), rec("aliteracao", "dica"), rec("desc4e", "analise", "Descomplica")],
        [cl(ESP, LIT, GEN, "Microconto construído por encadeamento de palavras com a letra A"),
         cl(ESP, "Estudo do texto", "modos de organização da composição textual", "Progressão narrativa sem frases completas")],
        "**Objetivo:** perceber como a forma (sequência de palavras com aliteração) sustenta a narrativa.\n\n**O que facilita:** a ordem das palavras acompanha a ordem dos fatos, do retrato ao crime.\n\n**O que dificulta:** o vocabulário é difícil (*acicalado*, *arrecho*, *artero*, *arrabiado*), e o aluno pode se perder tentando traduzir tudo. Não é preciso: basta seguir a mudança de tom.",
        "Desafie os grupos a escrever um microconto em português com palavras que comecem todas com a mesma letra. Depois, discuta o que é preciso para que uma lista de palavras vire uma **história** (ordem, conflito, desfecho).",
        "O conto, com o advogado absolvido por \"autodefesa\" depois de matar, pode ser lido como crítica à violência e à impunidade. Luisa Valenzuela é uma escritora argentina conhecida por textos curtos e críticos.",
        recp("ot4e", "aliteracao"),
        (OT.format(n=4, l="espanhol"), DESC.format(s=SLUG["4e"]))),
    "5-espanhol": mc(
        "O texto é uma sinopse do romance *Días amarillos* (Dias amarelos), do guatemalteco Javier Payeras. O protagonista é um repórter de um semanário que quer ser escritor, numa cidade da Guatemala cada vez mais absurda. O resenhista explica que a **icterícia** (pele amarelada) é mais sintoma que doença, e que o título pode ter vários sentidos: o sensacionalismo do jornal (*amarillismo*), a icterícia do próprio protagonista, que bebe muito, ou a \"icterícia\" que **a sociedade sofre por tanta violência**, porque \"nem o Sol nos ilumina\".\n\nA pergunta: a que se referem o título e a expressão \"ictericia social\"?",
        "A icterícia funciona como **metáfora**: assim como a pele amarela é um sinal de que algo vai mal por dentro, a sociedade mostra sinais de um **deterioro social**, que as pessoas nem notam. O texto liga isso à violência e à falta de perspectiva (\"no nos alumbra ni el Sol\"). Resposta **D**.",
        {"A": "A trajetória do protagonista é o enredo, mas as duas expressões ampliam o sentido para a sociedade.",
         "B": "A crônica da cidade é o pano de fundo; não é o que \"icterícia social\" significa.",
         "C": "*Amarillismo* quer dizer **sensacionalismo** na imprensa, não uma tendência política. E não é o sentido de \"icterícia social\".",
         "E": "Leitura literal: o texto não fala de uma doença real da população. A doença é uma metáfora."},
        "Quando o enunciado junta duas expressões (título e \"ictericia social\"), procure o sentido que serve **para as duas**. A palavra *social* já indica que se trata da sociedade.",
        [rec("ot5e", "correta", "O Tempo"), rec("desc5e", "analise", "Descomplica")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Icterícia como metáfora do deterioro social"),
         cl(ESP, LIT, "produção literária e processo social", "Romance guatemalteco e violência na América Central")],
        "**Objetivo:** reconhecer o sentido metafórico de expressões num texto de resenha.\n\n**O que facilita:** o próprio texto avisa que fala \"metafóricamente\" e cita a violência.\n\n**O que dificulta:** o texto lista vários sentidos possíveis (jornal, alcoolismo, sociedade); quem para nos primeiros escolhe A, B ou C. E atrai a leitura literal de \"doença\".",
        "Explique a icterícia (sinal de problema no fígado) e peça que a turma crie metáforas médicas para problemas sociais (\"febre\", \"cicatriz\", \"anemia\"). Depois, releia a sinopse e localize as pistas de que o sentido é figurado.",
        "A América Central tem alguns dos maiores índices de violência do continente, um dos fatores que levam muitas pessoas a migrar para o norte. Aproveite para conectar com a questão 3 de espanhol, sobre a fronteira dos EUA.",
        recp("ot5e", "desc5e"),
        (OT.format(n=5, l="espanhol"), DESC.format(s=SLUG["5e"]))),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 11 a 20."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D1_CD1"
POR, EF, ART = "Língua Portuguesa", "Educação Física", "Artes"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
LIT = "Estudo do texto literário"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
PRAT = "Estudo das práticas corporais"
ASS = "https://plataformaassaad.com.br/questao-{n:02d}-caderno-azul-enem-2025-dia-1/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2025/primeiro-dia/{s}/"
TM = "https://www.todamateria.com.br/prova-de-linguagens-e-ciencias-humanas-enem-2025-com-gabarito-explicado/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2025/1dia/enem2025_1dia.pdf"

for n in (13, 14, 16, 17, 18, 20):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (caderno azul)", ASS.format(n=n), "comentario")
for n, s in ((11, "nesse-trecho-ao-se-referir-sua-filha-o-pai-de-inocencia-reproduz"),
             (12, "de-acordo-com-esse-texto-o-programa-voltado"),
             (15, "ao-dar-protagonismo-zeferina-e-joao-de-deus-nascimento"),
             (16, "nesse-soneto-os-tracos-da-estetica-simbolista")):
    novo(f"desc{n}", f"Comentário da questão {n} (prova azul)", DESC.format(s=s), "comentario")
novo("tm_d1", "Prova de Linguagens e Ciências Humanas do ENEM 2025 com gabarito explicado (Toda Matéria)", TM, "comentario")
novo("obj_d1", "Resolução comentada do 1º dia do ENEM 2025 (Curso Objetivo, PDF)", OBJ, "comentario")
novo("inocencia", "Inocência (romance)", "https://pt.wikipedia.org/wiki/Inoc%C3%AAncia_(romance)", "wikipedia")
novo("romantismo_br", "Romantismo no Brasil", "https://pt.wikipedia.org/wiki/Romantismo_no_Brasil", "wikipedia")
novo("simbolismo_br", "Simbolismo no Brasil", "https://pt.wikipedia.org/wiki/Simbolismo_no_Brasil", "wikipedia")
novo("simbolismo", "Simbolismo", "https://pt.wikipedia.org/wiki/Simbolismo", "wikipedia")
novo("lei10639", "Lei 10.639/2003", "https://pt.wikipedia.org/wiki/Lei_Federal_do_Brasil_10639_de_2003", "wikipedia")
novo("afro_atlanticas", "Histórias Afro-Atlânticas (exposição do Masp)", "https://pt.wikipedia.org/wiki/Hist%C3%B3rias_Afro-Atl%C3%A2nticas_(exposi%C3%A7%C3%A3o)", "wikipedia")
novo("enc_negra", "Enciclopédia Negra", "https://pt.wikipedia.org/wiki/Enciclop%C3%A9dia_Negra", "wikipedia")
novo("bienal_sp", "Bienal Internacional do Livro de São Paulo", "https://pt.wikipedia.org/wiki/Bienal_Internacional_do_Livro_de_S%C3%A3o_Paulo", "wikipedia")
novo("ioruba", "Língua iorubá", "https://pt.wikipedia.org/wiki/L%C3%ADngua_iorub%C3%A1", "wikipedia")
novo("queto", "Candomblé Queto", "https://pt.wikipedia.org/wiki/Candombl%C3%A9_Queto", "wikipedia")
novo("cultura_afro", "Cultura afro-brasileira", "https://pt.wikipedia.org/wiki/Cultura_afro-brasileira", "wikipedia")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {nivel} (nota equivalente {nota}).{extra}"


F = {
    "11": mc(
        "O trecho é do romance **Inocência** (1872), do Visconde de Taunay, passado no sertão do atual Mato Grosso do Sul. Pereira, o pai, conversa com Cirino (que se apresenta como \"doutor\"). Ele descreve a filha **pela aparência e pelos modos** (\"bonita e boa\", \"ariscazinha\") e conta que, quando ela \"tomou corpo\", tratou logo de **casá-la**: já deixou o casamento \"apalavrado\" com Manecão, um boiadeiro que ele elogia bastante. Cirino concorda: era dever do pai.\n\nA pergunta: que ideal romântico aparece na fala do pai sobre a filha?",
        "Inocência **não fala** no trecho. Quem decide o futuro dela são os homens: o pai escolhe o marido, o pretendente ganha elogios pelo trabalho e pelo dinheiro, e o visitante aprova. Ela aparece só como **moça bonita e casadoura**, um enfeite da conversa. É a **mulher como figura decorativa diante do protagonismo masculino**, um ideal comum no Romantismo. Resposta **B**.",
        {"A": "O pai até diz que ela foi criada \"nestes fundões\", mas sem valorizar o meio rural na formação moral; ele diz que ela parece \"moça de cidade\".",
         "C": "O trecho não discute se os noivos têm a mesma origem social.",
         "D": "Não se fala em dote. O dinheiro citado é o do **noivo** (\"ajuntado cobre grosso\").",
         "E": "Não há mistério sobre quem é a moça; o pai a apresenta com detalhes."},
        "Em textos literários sobre personagens femininas, pergunte: **quem fala e quem decide?** Se a mulher só é descrita pelos outros, a questão costuma tratar do papel passivo dela.",
        [rec("inocencia", "enunciado"), rec("desc11", "correta", "Descomplica"), rec("romantismo_br", "dica"), rec("tm_d1", "D", "Toda Matéria")],
        [cl(POR, LIT, "produção literária e processo social", "Inocência (Taunay): papel passivo da mulher no casamento arranjado"),
         cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Romantismo regionalista")],
        "**Objetivo:** reconhecer, num trecho de romance romântico, a representação da mulher.\n\n**O que facilita:** a conversa é toda entre homens, e a moça só é descrita.\n\n**O que dificulta:** o vocabulário regional (\"apalavrada\", \"trabucador\", \"cobre grosso\") e o fato de Inocência ser a protagonista do livro, o que pode confundir quem conhece a obra.\n\n" + inep("H15", "mediana", 600),
        "Peça que os alunos reescrevam a cena do ponto de vista de Inocência. O exercício mostra, pela ausência, como a personagem foi silenciada no trecho.",
        "Casamento infantil e arranjado ainda é um problema no Brasil e no mundo. A lei brasileira proíbe o casamento de menores de 16 anos desde 2019.",
        recp("inocencia", "romantismo_br"),
        (DESC.format(s="nesse-trecho-ao-se-referir-sua-filha-o-pai-de-inocencia-reproduz"), TM, OBJ)),
    "12": mc(
        "O texto, do site do Ministério do Esporte, apresenta o programa **Maré Inclusiva**, lançado em 2024 para ampliar as oportunidades de pessoas com deficiência praticarem o **parasurf** (o surfe adaptado). A Secretaria Nacional do Paradesporto diz que a iniciativa é \"mais do que um programa de esporte\": busca **promover a inclusão** e deixar um legado de igualdade.\n\nA pergunta: o que o programa evidencia?",
        "Um programa criado pelo **governo** para resolver um problema da sociedade é uma **política pública**. Aqui, o objetivo declarado é a **inclusão** de pessoas com deficiência por meio do esporte. Resposta **C**.",
        {"A": "O texto fala só do Brasil; não há outros países aderindo.",
         "B": "O texto cita os Jogos Paralímpicos só para situar o ano. O foco é a **inclusão** de quem quer praticar, não a demanda de atletas de competição.",
         "D": "Não há avaliação de eficiência nem relação com megaeventos.",
         "E": "O texto mostra o contrário: um **investimento** novo numa prática na natureza."},
        "Ação do governo + objetivo social = **política pública**. Depois veja **para quê**: o próprio texto repete \"inclusão\".",
        [rec("desc12", "correta", "Descomplica"), rec("tm_d1", "B", "Toda Matéria"), rec("obj_d1", "analise", "Curso Objetivo")],
        [cl(EF, PRAT, "o esporte", "Parasurf e paradesporto como inclusão"),
         cl(EF, PRAT, "possibilidades de vivência crítica e emancipada do lazer", "Política pública de acesso ao esporte para pessoas com deficiência")],
        "**Objetivo:** reconhecer o papel de uma política pública esportiva na inclusão (H11, ligada ao direito às práticas corporais).\n\n**O que facilita:** a palavra \"inclusão\" aparece várias vezes.\n\n**O que dificulta:** B atrai quem associa \"para\" a \"paralímpico\".\n\n" + inep("H11", "fácil", 520),
        "Proponha que a turma mapeie, no bairro ou na cidade, espaços e programas de esporte acessíveis a pessoas com deficiência. O que existe? O que falta?",
        "O Brasil costuma ficar entre os países com mais medalhas nos Jogos Paralímpicos. Ainda assim, o acesso ao esporte adaptado fora do alto rendimento continua limitado em muitas cidades.",
        recp("desc12"),
        (DESC.format(s="de-acordo-com-esse-texto-o-programa-voltado"), TM, OBJ)),
    "13": mc(
        "O texto é o **artigo 26-A** da Lei de Diretrizes e Bases da Educação, incluído pela **Lei 10.639/2003**. Ele torna obrigatório, nas escolas de ensino fundamental e médio, o ensino de **História e Cultura Afro-Brasileira**, e diz o que esse conteúdo deve incluir.\n\nA pergunta: por que o texto usa a **norma-padrão**?",
        "O texto é uma **lei**. Textos legais precisam ser claros, precisos e valer para todo o país, por isso seguem a **norma-padrão** e uma linguagem formal e técnica (\"torna-se obrigatório\", \"caput\", \"§ 1º\"). É uma exigência do **gênero** a que o texto pertence. Resposta **E**.",
        {"A": "A lei vale para **todos** (escolas, professores, cidadãos), não para um público especializado.",
         "B": "O conteúdo é muito relevante, mas não é isso que define a linguagem. Uma lei sobre trânsito também usaria a norma-padrão.",
         "C": "A lei trata de escolas, mas não circula só em contexto pedagógico; e não é isso que determina a forma.",
         "D": "A importância para os grupos étnico-raciais é o **tema**, não o motivo da escolha da linguagem."},
        "Quando a pergunta é \"por que essa linguagem?\", pense primeiro no **gênero** do texto: lei, receita, notícia, meme. Cada gênero tem uma forma esperada.",
        [rec("lei10639", "enunciado"), rec("ass13", "analise", "Plataforma Assaad"), rec("tm_d1", "B", "Toda Matéria")],
        [cl(POR, ASP, "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais", "Norma-padrão exigida pelo gênero texto legal"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Lei: características do gênero")],
        "**Objetivo:** relacionar o uso da norma-padrão ao gênero textual (H27, ligada à adequação da variedade linguística à situação).\n\n**O que facilita:** é fácil reconhecer o texto como uma lei.\n\n**O que dificulta:** B e D falam do conteúdo, que é importante, e atraem quem confunde **tema** com **forma**.\n\n" + inep("H27", "mediana", 587),
        "Mostre o mesmo conteúdo em três gêneros: o artigo da lei, uma notícia sobre ela e um post de rede social. Peça que os alunos comparem a linguagem de cada um.",
        "A Lei 10.639 completou mais de 20 anos, e pesquisas apontam que sua aplicação nas escolas ainda é desigual. Em 2008, outra lei incluiu também a história e cultura indígena.",
        recp("lei10639", "ass13"),
        ("https://descomplica.com.br/gabarito-enem/questoes/2025/primeiro-dia/o-emprego-da-norma-padrao-e-justificado-nesse-texto/", ASS.format(n=13), TM)),
    "14": mc(
        "O cartaz anuncia a **26ª Bienal Internacional do Livro de São Paulo**. Mostra o rosto de um homem com imagens ligadas a **Fernando Pessoa** e a Lisboa (o poeta de chapéu, o bonde, a torre, barcos). Ao lado, a frase: \"**Você entra Fernando. E sai Pessoa.**\" Embaixo: \"Todo mundo sai melhor do que entrou\".\n\nA pergunta: qual é o objetivo do argumento do cartaz?",
        "O cartaz faz um **jogo de palavras** com o nome do poeta: você entra como \"Fernando\" (só um nome) e sai \"Pessoa\" (uma pessoa transformada, mais completa). O slogan confirma: \"todo mundo sai melhor do que entrou\". A ideia é que a **leitura muda a vida das pessoas**. Resposta **C**.",
        {"A": "Pessoa é usado como recurso criativo, mas o cartaz divulga a **Bienal**, não a obra do poeta.",
         "B": "O cartaz anuncia **um** evento; não valoriza eventos literários em geral.",
         "D": "Não há apelo ao turismo em São Paulo; as imagens são de Lisboa e servem ao jogo com Pessoa.",
         "E": "A influência de Pessoa na literatura brasileira não é mencionada."},
        "Em cartazes com trocadilho, descubra os **dois sentidos** da palavra (Pessoa = sobrenome; pessoa = ser humano) e procure o slogan: ele costuma explicar o argumento.",
        [rec("ass14", "correta", "Plataforma Assaad"), rec("bienal_sp", "enunciado"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Cartaz publicitário: trocadilho com Fernando Pessoa"),
         cl(POR, "Funções da linguagem e comunicação (complemento)", "Linguagem verbal e não verbal", "Imagem e texto constroem o argumento")],
        "**Objetivo:** reconhecer o argumento de um texto publicitário verbo-visual (H21, ligada a recursos persuasivos).\n\n**O que facilita:** o slogan explica o trocadilho.\n\n**O que dificulta:** A e E atraem quem fica só no nome do poeta.\n\n" + inep("H21", "fácil", 534),
        "Peça que a turma crie um cartaz para a feira de livros da escola com um trocadilho parecido usando o nome de um autor brasileiro (\"Entre Machado, saia...\").",
        "As bienais do livro de São Paulo e do Rio atraem grande público jovem, em parte por causa de autores populares nas redes sociais. É um bom gancho para discutir hábitos de leitura.",
        recp("ass14", "bienal_sp"),
        (ASS.format(n=14), TM)),
    "15": mc(
        "O texto, do Masp, diz que o **retrato** na pintura ocidental foi ligado às **elites**. No Brasil, pouquíssimas pessoas negras e indígenas foram retratadas, e menos ainda com seus **nomes**. Por isso, os retratos de **Dalton Paula** são importantes. As imagens mostram dois deles: **Zeferina** e **João de Deus Nascimento** (2018), pessoas negras em pose de retrato formal, com fundo liso e roupas cuidadas.\n\nA pergunta: o que o artista mostra ao dar protagonismo a essas pessoas?",
        "Dalton Paula usa o gênero que sempre foi das elites, o retrato formal, para pintar pessoas negras **com nome**, figuras históricas que foram esquecidas. (Zeferina liderou um quilombo na Bahia no século XIX; João de Deus Nascimento foi um dos líderes da Conjuração Baiana, de 1798.) Assim, a arte **afirma a identidade e a dignidade** de quem foi apagado. Resposta **A**.",
        {"B": "Não se trata de comunidades \"comprando\" retratos; é um artista recolocando essas pessoas na história da arte.",
         "C": "Os retratados são indivíduos com nome, não símbolos de \"toda a sociedade\".",
         "D": "A pintura não promove ascensão social de ninguém; ela dá **visibilidade e memória**.",
         "E": "As imagens não são tradicionais; elas **rompem** com a tradição de só retratar elites."},
        "Quando o texto fala de \"invisibilidade\" e a obra faz o oposto (dá nome e rosto), a resposta tende a envolver **afirmação de identidade** ou **representatividade**.",
        [rec("desc15", "correta", "Descomplica"), rec("afro_atlanticas", "enunciado"), rec("enc_negra", "dica"), rec("tm_d1", "B", "Toda Matéria")],
        [cl(ART, "Produção e recepção de textos artísticos", "Artes Visuais", "Retratos de Dalton Paula: protagonismo de personagens negros"),
         cl(ART, "Produção e recepção de textos artísticos", "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte como afirmação de identidade social")],
        "**Objetivo:** relacionar uma obra de arte contemporânea ao seu sentido social (H13, ligada à arte como expressão de identidades).\n\n**O que facilita:** o texto do museu já explica o problema (invisibilidade).\n\n**O que dificulta:** C e E soam genéricas e corretas; é preciso notar que a obra **rompe** com a tradição.\n\n" + inep("H13", "mediana", 580),
        "Peça que os alunos pesquisem uma pessoa negra ou indígena da história local cujo rosto não se conhece e criem um \"retrato\" (desenho, colagem ou texto). Relacione com o projeto da Enciclopédia Negra, que fez o mesmo em escala nacional.",
        "Museus brasileiros têm ampliado exposições sobre histórias afro-atlânticas e indígenas. A discussão sobre quem aparece nos acervos e nos livros didáticos segue atual.",
        recp("afro_atlanticas", "enc_negra"),
        (DESC.format(s="ao-dar-protagonismo-zeferina-e-joao-de-deus-nascimento"), TM, OBJ)),
    "16": mc(
        "O soneto \"Símbolos\" é de **Gilka Machado**. O eu lírico olha, à noite, o mar batendo violentamente numa rocha e descobre ali um **símbolo**: \"esta rocha, este mar... a minha vida e a tua\". O mar vem e vai, maltrata e se arrepende, tem \"carinhos de amor e fúrias de demência\": é o **tu**. A rocha é o **eu**: \"a dor estanque\", imóvel e muda.\n\nA pergunta: como o eu lírico retoma traços do **Simbolismo**?",
        "O Simbolismo gosta de **sugerir** sentimentos por meio de imagens, em vez de dizê-los direto. O poema faz isso: o **mar** (instável, ora carinhoso, ora violento) representa o outro, e a **rocha** (dura, parada, ferida) representa o eu. O **conflito amoroso** é contado como uma cena da natureza. Resposta **E**.",
        {"A": "O eu lírico **não rejeita** as emoções; ele fala de mágoa e de amor o tempo todo.",
         "B": "A dubiedade (\"dúbio mar\") é do **outro**, não do olhar do eu lírico.",
         "C": "Só o \"tu\" é volúvel. O \"eu\" é justamente o contrário: rocha imóvel.",
         "D": "A \"inconsciência\" é atribuída ao mar, ou seja, ao **tu**, não ao eu lírico."},
        "No Simbolismo, procure a **imagem** que \"está no lugar\" de um sentimento. O título do poema (\"Símbolos\") já dá a pista.",
        [rec("simbolismo_br", "correta"), rec("desc16", "analise", "Descomplica"), rec("ass16", "C", "Plataforma Assaad")],
        [cl(POR, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Simbolismo: metáforas do mar e da rocha num soneto de Gilka Machado"),
         cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Estética simbolista")],
        "**Objetivo:** reconhecer traços de uma estética literária num poema (H15).\n\n**O que facilita:** o poema explica as próprias metáforas (\"tu és dúbio mar\", \"sou rocha\").\n\n**O que dificulta:** B, C e D usam palavras do poema (\"dúbio\", \"inconsciência\") aplicadas ao sujeito errado.\n\n" + inep("H15", "mediana", 604),
        "Monte com a turma um quadro de duas colunas (mar × rocha) com todas as características de cada um no poema, e depois a coluna \"quem é\". O exercício treina a leitura de metáforas e mostra por que B, C e D erram.",
        "Gilka Machado foi uma das primeiras brasileiras a escrever poesia erótica e participou da luta pelo voto feminino. Sua obra vem sendo redescoberta em estudos e reedições.",
        recp("simbolismo_br", "simbolismo"),
        (DESC.format(s="nesse-soneto-os-tracos-da-estetica-simbolista"), ASS.format(n=16), TM)),
    "17": mc(
        "O texto é uma crônica curta em que a narradora lembra da **avó**. Cada parágrafo repete a ideia de **\"antes\"**: os olhinhos brilhantes de antes da fome, das mudanças de cidade, dos filhos; o jeito de menina de antes do cansaço; as histórias de antes de as lembranças \"se bagunçarem\". No fim, descobrimos o motivo: \"Antes do **Alzheimer** chegar, eu era sua neta. Mas ela é e sempre será minha avó.\"\n\nA pergunta: como a locução \"antes de\" ajuda a **progressão** do texto?",
        "Cada \"antes\" traz um fato do passado da avó, mas sempre **em relação ao agora**: a doença que apagou as lembranças. A repetição prepara o final, quando o leitor entende que o presente mudou tudo. Os fatos de antes ganham **novo sentido** diante do momento atual (a avó não reconhece mais a neta). Resposta **C**.",
        {"A": "Os fatos não acontecem ao mesmo tempo; o \"antes\" justamente separa tempos diferentes.",
         "B": "Não há comparação entre uma lembrança e outra; cada lembrança é comparada com o **presente**.",
         "D": "O texto não segue uma sequência de ações uma depois da outra; ele vai e volta na vida da avó.",
         "E": "O \"antes\" não explica as memórias; ele as situa no tempo."},
        "Repetição em texto literário quase sempre prepara algo. Leia o **final** e volte: o que a repetição ganhou de sentido depois do desfecho?",
        [rec("ass17", "correta", "Plataforma Assaad"), rec("tm_d1", "D", "Toda Matéria"), rec("obj_d1", "analise", "Curso Objetivo")],
        [cl(POR, ASP, "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto", "Repetição de \"antes de\" e progressão temática"),
         cl(POR, ARG, "organização e progressão textual", "Anáfora que prepara o desfecho")],
        "**Objetivo:** analisar como um elemento coesivo repetido organiza o texto (H18).\n\n**O que facilita:** o texto é curto e emocionante.\n\n**O que dificulta:** o vocabulário das alternativas é abstrato (\"ressignificam\", \"progressão temática\"), e D parece correta para quem pensa que \"antes\" sempre indica sequência. É a questão de Língua Portuguesa mais difícil desse trecho da prova pela escala do INEP.\n\n" + inep("H18", "dificílima", 711),
        "Peça que os alunos escrevam um texto curto sobre alguém da família usando a mesma estrutura (\"Antes de...\" ou \"Depois de...\") e guardando a revelação para o fim.",
        "O Alzheimer é a causa mais comum de demência, e o número de casos cresce com o envelhecimento da população. O tema das famílias que cuidam de idosos com demência está cada vez mais presente na mídia.",
        recp("ass17"),
        (ASS.format(n=17), TM, OBJ)),
    "18": mc(
        "Marina, ex-jogadora da seleção brasileira de futebol, diz que, por trás do espetáculo da mídia, com mensagens de superação, o esporte **não é tão inclusivo**. Ela critica a \"ideia romântica\" que a TV passa: os atletas treinam muito (duas vezes por dia, de duas a quatro horas) e a realidade é **mais dura** do que as imagens mostram. Crianças e jovens veem só o sucesso de poucos.\n\nA pergunta: o que a visão crítica dela revela?",
        "A ex-atleta diz que a mídia mostra só as **conquistas** e esconde o esforço, os limites e as dificuldades. Ou seja, os meios de comunicação **tornam invisíveis** as dificuldades do esporte. Resposta **A**.",
        {"B": "Ela não diz que o treino desanima; diz que ele é duro e **pouco mostrado**.",
         "C": "O texto valoriza o trabalho contínuo; o problema é que a mídia **não o mostra**.",
         "D": "Incentivo financeiro a jovens atletas não é discutido.",
         "E": "Não se fala em rótulos para atletas iniciantes."},
        "Ache a **crítica central**: aqui, \"ideia romântica que a mídia passa\" e \"apenas as conquistas são mostradas\". A resposta é a alternativa que resume isso.",
        [rec("ass18", "correta", "Plataforma Assaad"), rec("tm_d1", "B", "Toda Matéria"), rec("obj_d1", "analise", "Curso Objetivo")],
        [cl(EF, PRAT, "o esporte", "Esporte de alto rendimento e espetacularização pela mídia"),
         cl(EF, PRAT, "condicionamentos e esforços físicos", "Rotina de treinamento invisível ao público")],
        "**Objetivo:** reconhecer uma visão crítica sobre o esporte e a mídia (H9, ligada às práticas corporais como fenômeno social).\n\n**O que facilita:** a crítica é repetida várias vezes no texto.\n\n**O que dificulta:** quase nada; é uma das questões mais fáceis da prova pela escala do INEP.\n\n" + inep("H9", "facílima", 497),
        "Analise com a turma uma reportagem de TV sobre uma vitória esportiva: quanto tempo mostra o treino e quanto mostra a comemoração? Depois compare com um documentário sobre a rotina de um atleta.",
        "Muitas atletas brasileiras têm falado publicamente sobre falta de patrocínio, lesões e pressão psicológica, um lado do esporte que pouco aparece nas transmissões.",
        recp("ass18"),
        (ASS.format(n=18), TM)),
    "19": mc(
        "O texto, sobre os Jogos Olímpicos de 2024, diz que as medalhistas brasileiras **pretas** valorizaram a **parte psicológica**. Beatriz Souza (judô) e Rebeca Andrade (ginástica) falaram da importância da **saúde mental**. Rebeca disse: \"A minha briga está na minha cabeça, não está com outras pessoas\". Rayssa Leal (skate) defendeu a terapia, e a seleção feminina de futebol tem apoio psicológico.\n\nA pergunta: o que as atletas defendem?",
        "Todas as falas apontam para o mesmo ponto: cuidar da **cabeça** é tão importante quanto treinar o corpo. É a **importância da saúde emocional**. Resposta **E**.",
        {"A": "Equipamentos não são mencionados.",
         "B": "As atletas não dizem que o treino físico deve ficar **abaixo** do mental; dizem que os dois precisam andar juntos.",
         "C": "Rebeca diz o contrário: a briga dela **não é** com as adversárias.",
         "D": "Expressão corporal não é o tema do texto."},
        "Se várias falas do texto repetem a mesma ideia (saúde mental, terapia, apoio psicológico), essa ideia é a resposta. Cuidado com alternativas que **exageram** (B).",
        [rec("tm_d1", "correta", "Toda Matéria"), rec("obj_d1", "analise", "Curso Objetivo")],
        [cl(EF, PRAT, "exercício físico e saúde", "Saúde mental de atletas olímpicas"),
         cl(EF, PRAT, "o esporte", "Preparação psicológica no esporte de alto rendimento")],
        "**Objetivo:** identificar o ponto defendido num texto sobre esporte e saúde (H10, ligada à relação entre práticas corporais e saúde).\n\n**O que facilita:** a ideia é repetida em todas as falas.\n\n**O que dificulta:** B exagera a ideia e pode atrair quem lê rápido. Foi a questão **mais fácil** deste trecho da prova pela escala do INEP.\n\n" + inep("H10", "facílima", 468),
        "Converse com a turma sobre ansiedade em provas (inclusive no ENEM). Que estratégias as atletas usam (terapia, controle da respiração, foco em si mesmas) que também servem para estudantes?",
        "Desde que grandes atletas passaram a falar abertamente de saúde mental, o apoio psicológico se tornou parte da preparação de muitas equipes olímpicas.",
        recp("tm_d1"),
        (TM, OBJ)),
    "20": mc(
        "O texto, de um periódico da UFBA, explica que, no **candomblé**, o iniciado aprende um conjunto de símbolos, gestos e um **repertório linguístico** próprio dos rituais. Esse repertório, chamado na Bahia de \"**língua de santo**\", parece português, mas se apoia no vocabulário de **diferentes línguas africanas** que provavelmente foram faladas no Brasil durante a escravidão.\n\nA pergunta: por que a \"língua de santo\" é importante para o patrimônio linguístico brasileiro?",
        "Ela **guarda palavras** de línguas africanas trazidas pelas pessoas escravizadas. Muitas dessas línguas deixaram de ser faladas no dia a dia no Brasil, mas sobrevivem nos rituais. É uma forma de **conservar elementos dos falares dos escravizados**. Resposta **B**.",
        {"A": "A carga mágica e religiosa existe, mas a pergunta é sobre o **patrimônio linguístico**, isto é, a memória das línguas.",
         "C": "A forma é \"aparentemente portuguesa\", mas o vocabulário vem de línguas **africanas**.",
         "D": "A língua de santo faz parte do ritual; ela não serve para \"decodificar\" o ritual dos antepassados.",
         "E": "O texto diz que a língua pertence à nação religiosa, **não** a uma nação africana atual."},
        "Note o que a pergunta pede: importância para o **patrimônio linguístico**. Procure a alternativa que fala de **línguas** e de **memória**.",
        [rec("queto", "correta"), rec("ioruba", "dica"), rec("ass20", "analise", "Plataforma Assaad"), rec("cultura_afro", "E")],
        [cl(POR, ASP, "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais", "Língua de santo: léxico africano em contexto ritual"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Patrimônio linguístico de origem africana")],
        "**Objetivo:** reconhecer a contribuição de línguas africanas ao patrimônio linguístico brasileiro (H20, ligada à variação e ao patrimônio linguístico).\n\n**O que facilita:** o texto fala explicitamente de \"línguas africanas faladas no Brasil escravocrata\".\n\n**O que dificulta:** o texto é técnico (\"mágico-semântico\", \"inquice\", \"vodum\"); A e E reaproveitam trechos dele.\n\n" + inep("H20", "mediana", 567),
        "Peça que os alunos pesquisem palavras do português do Brasil de origem africana (axé, cafuné, quitanda, moleque) e discutam por que elas existem. Faça a ponte com a Lei 10.639 (questão 13).",
        "Terreiros de candomblé vêm sendo reconhecidos como patrimônio cultural em vários estados, ao mesmo tempo em que sofrem com casos de intolerância religiosa.",
        recp("queto", "ioruba", "cultura_afro"),
        (ASS.format(n=20), TM)),
}

salvar(PROVA, F)

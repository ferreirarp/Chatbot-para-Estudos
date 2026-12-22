#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 2º dia (caderno 6 cinza): fichas das questões 121 a 130 (Linguagens).

Figuras conferidas: tirinha do vestibular (122, bloco do banco); página 16 do PDF do INEP renderizada (Q125, Q126,
Q127, Q128). Q125: no banco, o texto das alternativas está deslocado (os versos de Cacaso aparecem no enunciado e
cada alternativa traz o fim de um bloco e o começo do seguinte); a ficha segue o PDF: A = Cacaso, B = Ziraldo,
C = Paulo Leminski, D = Chacal, E = Henriqueta Lisboa. Defeito registrado em docs/status/problemas-front-back.md (Back).
"""
from base import cl, mc, salvar
from r2013rea_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas nesta sessão (job do firecrawl, 22/12/2026): em todas a letra publicada ("caderno
# cinza") aparece e coincide com o gabarito oficial do banco. Endereços de docs/status/listas/descomplica_2013rea_D2.txt.
registrar("121", "o-conto-e-letra-de-cancao-abordam-o-mesmo-tema-inveja/")
registrar("122", "tirinha-faz-referencia-uma-situacao-muito-comum-nas-familias-brasileiras/")
registrar("123", "o-avanco-das-tecnologias-de-comunicacao-e-informacao-fez-nas-ultimas-decadas/")
registrar("124", "o-advento-da-internet-produziu-mudancas-no-comportamento-dos-consumidores-e-nas-relacoes-de-compra/")
registrar("125", "uma-lingua-e-um-sistema-social-reconhecivel-em-diferentes-variedades-e-nos-muitos-usos/")
registrar("126", "foto-mostra-integrantes-de-um-grupo-de-choro-tocando-instrumentos-de-diferentes-classificacoes/")
registrar("127", "os-textos-relativos-ao-mundo-trabalho-geralmente-sao-elaborados-no-padrao-normativo-da-lingua/")
registrar("128", "literatura-de-cordel-e-uma-criacao-popular-em-verso-cuja-linguagem-privilegia-tematicamente/")
registrar("129", "o-fragmento-retirado-de-uma-revista-de-divulgacao-cientifica-constroi-se-em-tom-de-humor/")
registrar("130", "reconhecer-os-diversos-generos-textuais-que-circulam-na-sociedade-constitui-se-uma-caracteristica/")

ARTES = "Artes"
TXT = "Estudo do texto"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
MOD = "modos de organização da composição textual"
LIT = "Estudo do texto literário"
PLS = "produção literária e processo social"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
PRT = "Produção e recepção de textos artísticos"

F = {
    "121": mc(
        "Texto I: trecho do conto \"O caçador\", de R. Fernandes. Um casal muito apaixonado se beija no elevador e nos corredores, e o vizinho solteirão \"guardava por eles uma vermelha inveja\". Um dia o casal se mata; enquanto a rua se enche de polícia e curiosos, o solteirão, na janela, \"mordia com sabor a carne acesa de uma enorme goiaba\". Texto II: letra da canção \"Invejoso\", de A. Antunes: \"O carro do vizinho é muito mais possante / E aquela mulher dele é tão interessante (...) Invejoso / Querer o que é dos outros é o seu gozo\".\n\nA pergunta: os dois textos tratam da inveja. Que mecanismo eles têm em comum?",
        "Nos dois textos, o invejoso é **\"ele\"**, alguém de quem se fala: no conto, o narrador fala do \"vizinho solteirão\"; na canção, a voz fala de um \"invejoso\" (\"seu gozo\", \"seu desgosto\"). Ambos se referem, **em terceira pessoa, a um indivíduo qualificado como invejoso**. Resposta **A**.",
        {"B": "A inveja não vira personagem nos textos; os personagens são pessoas invejosas.",
         "C": "O invejoso não fala em nenhum dos dois textos; quem fala são o narrador e a voz da canção.",
         "D": "Nenhum dos textos é dissertativo; não há argumentos a favor ou contra a inveja.",
         "E": "A canção descreve o que o invejoso pensa, mas o conto só mostra ações do vizinho, sem descrever sua psicologia."},
        "Quem fala em cada texto? E o invejoso é \"eu\", \"você\" ou \"ele\"?",
        recs("121"),
        [cl(POR, LIT, REP, "Narração em terceira pessoa em conto e canção"),
         cl(POR, TXT, LEIT, "Comparação entre conto e letra de canção")],
        prof("121",
             "comparar dois gêneros (conto e canção) a partir de um recurso comum: a referência ao invejoso em terceira pessoa.",
             "nos dois textos o invejoso é sempre tratado como \"ele\" (\"o vizinho\", \"invejoso\").",
             "a alternativa E parece adequada à canção, e o aluno precisa testar cada alternativa nos dois textos."),
        "Peça que os alunos reescrevam um trecho da canção em primeira pessoa (\"eu, invejoso...\") e comparem o efeito.",
        "Pesquisas e debates sobre redes sociais discutem como ver recortes da vida dos outros pode alimentar comparação e inveja.",
        recsp("121"),
        fontes("121")),
    "122": mc(
        "Tirinha em três quadros. O filho grita: \"Vou falar em alto e bom tom: não vou estudar para o vestibular!\". O pai responde: \"Então vou falar em alto e bom tom: tua mesada está suspensa por três anos!!!\". No último quadro, o filho grita: \"Vou falar em alto e bom tom: onde enfiei essas malditas apostilas???\".\n\nA pergunta: que estratégias argumentativas os personagens usam para convencer o outro?",
        "O filho tenta impor sua decisão **gritando**, em tom de enfrentamento: é **intimidação**. O pai responde com uma ameaça: se o filho não estudar, perde a mesada. Isso é **chantagem**. E funciona: no último quadro, o filho procura as apostilas. Resposta **C**.",
        {"A": "Ninguém tenta comover o outro com emoção ou pena; o tom é de enfrentamento.",
         "B": "Não há comoção, e a frase do pai é uma ameaça direta, não ironia.",
         "D": "O pai não seduz o filho com promessas agradáveis; ele ameaça tirar algo.",
         "E": "Não há sedução nem ironia; há gritos e ameaça."},
        "O que o pai ameaça tirar do filho? Como se chama a estratégia de ameaçar para obter algo?",
        recs("122"),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Estratégias argumentativas: intimidação e chantagem"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Humor e repetição em tirinha")],
        prof("122",
             "reconhecer estratégias argumentativas (intimidação, chantagem) num diálogo de tirinha.",
             "a ameaça de suspender a mesada é clara e conhecida do cotidiano dos alunos.",
             "o aluno precisa conhecer os nomes das estratégias (comoção, sedução, intimidação, chantagem) e ligar a do filho à intimidação."),
        "Peça que os alunos reescrevam o diálogo usando sedução em vez de chantagem e comparem os efeitos.",
        "O ENEM passou a ser usado como forma de acesso a muitas universidades públicas e privadas, ao lado ou no lugar dos vestibulares próprios.",
        recsp("122"),
        fontes("122")),
    "123": mc(
        "Trecho de L. A. Marcuschi: os gêneros textuais são históricos e ligados às tecnologias, e por isso surgem novidades, \"mas são novidades com algum gosto do conhecido\" (telegrama, telefonema, entrevista televisiva, roteiro de cinema). A computação, por oferecer um uso novo e maleável da escrita, traz ainda mais possibilidades de inovação.\n\nA pergunta: os novos gêneros inovam, mas lembram gêneros que já existiam. Em qual caso isso ocorre?",
        "O **e-mail** é um gênero novo, da era da internet, mas guarda muito da **carta** (destinatário, saudação, assunto, despedida) e do **bilhete** (mensagens curtas e rápidas). É o \"gosto do conhecido\" de que fala o autor. Resposta **A**.",
        {"B": "A aula virtual retoma a aula presencial, não a reunião de grupo.",
         "C": "O bate-papo virtual retoma a conversa informal, não a conferência, que é uma fala formal para um público.",
         "D": "A videoconferência retoma a reunião ou a conferência; a aula virtual é que retomaria a aula presencial.",
         "E": "A lista de discussão retoma a troca de cartas ou o debate, não a palestra, em que só uma pessoa fala."},
        "Que gênero antigo tem destinatário, saudação, mensagem e despedida, como o e-mail?",
        recs("123"),
        [cl(POR, DIG, "os recursos linguísticos e os gêneros digitais", "Gêneros digitais e gêneros anteriores"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Continuidade entre gêneros")],
        prof("123",
             "relacionar um gênero digital ao gênero anterior do qual ele herda características.",
             "a relação entre e-mail e carta é muito conhecida, e o próprio nome em inglês (mail = correio) ajuda.",
             "as outras alternativas juntam pares que parecem próximos (aula, reunião, conferência); é preciso comparar a função de cada gênero."),
        "Peça que os alunos montem uma tabela de pares \"gênero novo / gênero antigo\" (e-mail/carta, post/mural, mensagem de áudio/recado) e justifiquem cada par.",
        "Novos gêneros digitais, como a mensagem de áudio e o vídeo curto, também retomam gêneros mais antigos, como o recado falado e o programa de TV.",
        recsp("123"),
        fontes("123")),
    "124": mc(
        "Texto de site de notícias sobre o Grandescompras, um site de compras coletivas. Ele diz que essa modalidade de comércio eletrônico cresce no mundo e no Brasil e que o site tem ofertas de 50% a 90% \"de acordo com a quantidade de pessoas interessadas em adquirir o produto/serviço\", em bares, restaurantes, salões de beleza e outros lugares.\n\nA pergunta: segundo o texto, a adesão dos consumidores às compras coletivas está ligada a quê?",
        "O texto explica o funcionamento: o desconto varia **de acordo com a quantidade de pessoas interessadas**. Quanto mais gente quer o produto, maior o desconto. Ou seja, **a diminuição do preço está ligada ao aumento da procura**. Resposta **C**.",
        {"A": "O texto diz que as compras coletivas \"são a moda da vez\", mas a razão da adesão é o desconto.",
         "B": "O texto não fala em segurança nem em praticidade do meio.",
         "D": "O texto não fala em produtos exclusivos nem em prestígio social.",
         "E": "O texto cita os Estados Unidos só para dizer onde o sistema começou."},
        "Releia a frase com os números (50% a 90%). Do que depende o tamanho do desconto?",
        recs("124"),
        [cl(POR, DIG, "a função social das novas tecnologias", "Comércio eletrônico e compras coletivas"),
         cl(POR, TXT, LEIT, "Localização de informação em texto informativo")],
        prof("124",
             "localizar a relação entre preço e procura explicada num texto sobre compras coletivas.",
             "o texto traz a explicação numa única frase, com números.",
             "A repete uma expressão do texto (\"moda da vez\") e atrai quem não percebe que a pergunta é sobre o motivo da adesão."),
        "Discuta com a turma outras formas de comprar em grupo (vaquinhas, cooperativas) e por que elas baixam o preço.",
        "Comprar pela internet faz parte do dia a dia de muitos brasileiros, em lojas virtuais, aplicativos e redes sociais.",
        recsp("124"),
        fontes("124")),
    "125": mc(
        "O enunciado diz que a língua tem diferentes variedades e usos, e pergunta qual texto está na **variedade padrão formal**. As alternativas, como estão na prova impressa, são: A) versos de Cacaso: \"Quando você quis eu não quis / Qdo eu quis você ñ quis / Pensando mal quase q fui / Feliz\"; B) diálogo de Ziraldo: \"— Aonde é que você vai, rapaz?! — Tá louco, bicho, vou cair fora! — Mas, qual é, rapaz?! Uma simples operação de apendicite!\"; C) versos de Paulo Leminski: \"Eu, hoje, acordei mais cedo / e, azul, tive uma ideia clara. / Só existe um segredo. / Tudo está na cara.\"; D) versos de Chacal: \"Com deus mi deito com deus mi levanto / comigo eu calo comigo eu canto / eu bato um papo eu bato um ponto / eu tomo um drink eu fico tonto.\"; E) versos de Henriqueta Lisboa: \"O tempo é um fio / por entre os dedos. / Escapa o fio, / perdeu-se o tempo.\"",
        "Os versos de Henriqueta Lisboa seguem a norma padrão em tudo: grafia, concordância, vocabulário formal e até a colocação do pronome depois do verbo (\"perdeu-se\"), como pede a norma no começo da oração. Não há gíria nem abreviação. Resposta **E**.",
        {"A": "Tem abreviações típicas de mensagens (\"Qdo\", \"ñ\", \"q\").",
         "B": "Tem gírias e fala informal (\"Tá louco, bicho\", \"cair fora\", \"qual é\").",
         "C": "Termina com uma expressão coloquial (\"Tudo está na cara\").",
         "D": "Imita a fala popular (\"mi deito\") e usa expressões informais (\"bato um papo\", \"tomo um drink\")."},
        "Procure, em cada alternativa, gírias, abreviações ou grafias da fala. Em qual delas não aparece nenhuma?",
        recs("125"),
        [cl(POR, ALP, CONTEXTO, "Variedade padrão formal e variedades informais"),
         cl(POR, LIT, REP, "Poesia contemporânea e linguagem coloquial")],
        prof("125",
             "distinguir a variedade padrão formal de variedades informais em textos literários curtos.",
             "as marcas informais de A, B e D saltam aos olhos (abreviações, gírias, \"mi deito\").",
             "a alternativa C tem gramática padrão e só uma expressão coloquial no fim (\"Tudo está na cara\"), o que confunde quem procura apenas erros de gramática.",
             "Atenção: no banco de questões, o texto das alternativas desta questão está deslocado em relação à prova impressa (os versos de Cacaso aparecem no enunciado). Esta ficha segue a prova impressa do INEP (caderno 6, página 16)."),
        "Peça que os alunos reescrevam a alternativa B na variedade padrão formal e discutam o que se perde de expressividade.",
        "O ensino de língua portuguesa trata hoje a variação linguística em termos de adequação ao contexto, e não só de certo e errado.",
        recsp("125"),
        fontes("125")),
    "126": mc(
        "Foto de um grupo de choro (do livro Choro: do quintal ao Municipal, de H. Cazes). Na foto se veem uma flauta transversal, violões e instrumentos de corda menores.\n\nA pergunta: nessa formação, qual instrumento representa corretamente a sua família?",
        "Os instrumentos de sopro se dividem em **madeiras** e **metais**. A **flauta transversal** pertence às madeiras, mesmo quando é feita de metal, porque a classificação depende do modo de produzir o som (o sopro passa por uma aresta, sem vibrar os lábios num bocal). Resposta **A**.",
        {"B": "O bandolim tem cordas dedilhadas (tocadas com palheta); cordas friccionadas são as tocadas com arco, como o violino.",
         "C": "O pandeiro é de percussão; metais são instrumentos de sopro como trompete e trombone.",
         "D": "O afoxé é um chocalho de contas, sem membrana; o pandeiro é que tem membrana.",
         "E": "O cavaquinho tem cordas dedilhadas; cordas percutidas são as tocadas por martelos, como no piano."},
        "Qual é o único instrumento de sopro na foto? Em que família de sopros ele fica?",
        recs("126"),
        [cl(ARTES, PRT, "Música", "Famílias de instrumentos (madeiras, metais, cordas, percussão)"),
         cl(ARTES, PRT, "Música", "Formação de um grupo de choro")],
        prof("126",
             "classificar instrumentos musicais por família a partir de uma formação de choro.",
             "a foto mostra os instrumentos com clareza, e só a flauta é de sopro.",
             "a flauta transversal costuma ser de metal, o que leva o aluno a duvidar de que pertença às madeiras; os termos \"friccionadas\" e \"percutidas\" também precisam ser conhecidos."),
        "Faça com a turma uma audição de choro e peça que os alunos identifiquem cada instrumento pelo som e classifiquem sua família.",
        "Rodas de choro reúnem músicos em bares, praças e escolas de música de várias cidades brasileiras.",
        recsp("126"),
        fontes("126")),
    "127": mc(
        "Foto de uma parede de casa simples com um anúncio pintado à mão: \"Auta mecânica disel Cruzeiro do Norte. Cerviso de tratoris em geral. Motagem de motoris. Asistencia tênica. Reforma de coledeira e plementos\" (e \"Do Gordo\", \"Fazindas\").\n\nA pergunta: o anúncio usa uma variedade não padrão, mas atinge seu propósito. Por quê?",
        "Mesmo com a grafia fora da norma (\"cerviso\", \"tratoris\", \"tênica\", \"coledeira\"), o leitor reconhece as palavras (serviço, tratores, técnica, colheitadeira, implementos) porque elas pertencem ao **vocabulário da mecânica rural** e o anúncio está no **contexto da zona rural**. O contexto e a seleção de palavras garantem o sentido. Resposta **E**.",
        {"A": "Atender nas fazendas pode ser vantagem, mas não explica por que a mensagem é entendida apesar da grafia.",
         "B": "A parede é o suporte, mas o que a questão pergunta é por que a mensagem é compreendida.",
         "C": "As letras grandes ajudam a ler, mas não explicam como palavras com grafia fora da norma são entendidas.",
         "D": "O texto não diz que mecânicos são raros; isso é uma suposição."},
        "Leia o anúncio em voz alta. Você entendeu as palavras mesmo com a grafia diferente? O que ajudou?",
        recs("127"),
        [cl(POR, ALP, CONTEXTO, "Variedade não padrão e eficácia comunicativa"),
         cl(POR, TXT, LEIT, "Anúncio em contexto rural")],
        prof("127",
             "compreender que o contexto e a seleção de palavras garantem a comunicação mesmo fora da norma padrão.",
             "lido em voz alta, o anúncio é entendido sem esforço, o que mostra o papel do contexto.",
             "A, B e C trazem vantagens reais do anúncio, mas que não respondem à pergunta sobre a variedade linguística."),
        "Peça que os alunos fotografem placas e anúncios do bairro com grafias não padrão e expliquem por que mesmo assim eles são compreendidos.",
        "Placas e anúncios pintados à mão continuam comuns no comércio de pequenas cidades e da zona rural.",
        recsp("127"),
        fontes("127")),
    "128": mc(
        "Trecho do cordel \"O cordelista por ele mesmo\", de J. F. Borges: \"Aos doze anos eu era / forte, esperto e nutrido. / Vinha do Sítio de Piroca / (...) vender cestos e balaios / que eu mesmo havia tecido. / Passava o dia na feira / e à tarde regressava / levando umas panelas / que minha mãe comprava / e bebendo água salgada / nas cacimbas onde passava.\"\n\nA pergunta: qual verso permite reconhecer uma região brasileira?",
        "**\"Cacimba\"** é o nome dado, no Nordeste, ao poço ou buraco cavado para juntar água. É uma palavra regional, que localiza o poema. Junto com a \"água salgada\" das cacimbas, ela remete ao interior nordestino. Resposta **E**.",
        {"A": "\"Muito alegre e divertido\" é uma expressão usada em todo o país.",
         "B": "Feiras existem em todas as regiões; o verso não tem palavra regional.",
         "C": "\"Panelas\" é palavra comum em todo o Brasil.",
         "D": "O verso não tem nenhuma palavra típica de uma região."},
        "Qual palavra do trecho você não usaria no seu dia a dia? Ela é comum em todo o Brasil?",
        recs("128"),
        [cl(POR, ALP, CONTEXTO, "Regionalismo no vocabulário (cacimba)"),
         cl(POR, LIT, PLS, "Literatura de cordel")],
        prof("128",
             "reconhecer uma marca de variação regional (vocabulário) num poema de cordel.",
             "\"cacimba\" é a única palavra pouco comum do trecho.",
             "\"Sítio de Piroca\" e \"feira\" também parecem dar pistas de lugar, mas estão em versos que não são alternativas ou que usam palavras gerais.",
             "O comentário publicado pelo Descomplica justifica a resposta pela locução adverbial de lugar; a razão que a questão cobra é a palavra regional \"cacimba\"."),
        "Peça que os alunos façam um pequeno glossário de palavras regionais da própria cidade e comparem com as de outras regiões.",
        "A xilogravura é a técnica tradicional usada nas capas dos folhetos de cordel.",
        recsp("128"),
        fontes("128")),
    "129": mc(
        "Trecho de L. Narloch na revista Superinteressante: \"Como ganhar qualquer discussão\". O texto diz que a verdade é \"empacotada com táticas perversas e milenares\" e lista dicas em tom brincalhão: adular o interlocutor, exagerar o argumento do adversário (\"técnica do espantalho\"), concordar em parte para depois virar o jogo, manter a calma, desqualificar o adversário, e outras \"dicas do mal\".\n\nA pergunta: o tom de humor e a linguagem descontraída são adequados a essa situação porque...",
        "A revista é de **divulgação científica para o grande público**, não para especialistas. O humor e a linguagem leve atraem esse leitor amplo e **confirmam a revista como meio de comunicação de massa**. Resposta **C**.",
        {"A": "A revista trata de conhecimento (retórica, filosofia); a subjetividade não é a marca desse tipo de publicação.",
         "B": "Publicações científicas usam linguagem formal e técnica, não humor.",
         "D": "O texto é para quem quer se informar de forma leve, não para quem busca teoria aprofundada.",
         "E": "Usar linguagem informal numa revista popular não \"contraria\" nada: é uma escolha adequada ao público."},
        "Para quem uma revista de divulgação científica escreve: para cientistas ou para o público em geral?",
        recs("129"),
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Linguagem lúdica em revista de divulgação"),
         cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "Público leitor e registro")],
        prof("129",
             "relacionar o registro (humor, linguagem leve) ao público de uma revista de divulgação científica.",
             "o próprio enunciado diz que a revista é de divulgação e que o tom é de humor.",
             "as alternativas usam termos abstratos (\"subjetividade\", \"parâmetros textuais\", \"comunicação de massa\"); o aluno precisa saber que divulgação científica se dirige ao grande público."),
        "Compare o trecho com um resumo de artigo científico sobre retórica e peça que os alunos apontem as diferenças de linguagem e de público.",
        "Agências de checagem de fatos analisam discursos públicos e boatos que circulam nas redes, muitas vezes apontando falácias como as citadas no texto.",
        recsp("129"),
        fontes("129")),
    "130": mc(
        "Fragmento de \"Um gramático contra a gramática\", de Gilberto Scarton. O texto apresenta a formação e as obras do gramático Celso Pedro Luft e comenta o livro Língua e liberdade, que \"subverte a ordem estabelecida no ensino da língua materna\" ao combater o ensino da gramática em sala de aula; nos seis capítulos, o autor \"bate, intencionalmente, sempre na mesma tecla\": a maneira tradicional e errada de ensinar a língua.\n\nA pergunta: a que gênero textual pertence o fragmento?",
        "O texto **apresenta o autor e a obra** (formação, livros, capítulos) e também traz a **avaliação de quem escreve** (\"subverte a ordem estabelecida\", \"bate, intencionalmente, sempre na mesma tecla\"). Apresentação da obra com posicionamento crítico é o que caracteriza a **resenha**. Resposta **C**.",
        {"A": "Artigo científico apresenta pesquisa, método e resultados; o texto comenta um livro.",
         "B": "Relatório registra atividades ou resultados de um trabalho; o texto não faz isso.",
         "D": "O texto não tenta vender o livro; ele avalia as ideias do autor.",
         "E": "Resumo apenas condensa o conteúdo, sem opinião; o fragmento traz a avaliação de quem escreve."},
        "Procure no texto expressões que mostram a opinião de quem escreve. Que gênero apresenta uma obra e também a avalia?",
        recs("130"),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Resenha crítica"),
         cl(POR, TXT, MOD, "Partes da resenha: apresentação e avaliação")],
        prof("130",
             "identificar o gênero resenha pela combinação de apresentação da obra e posicionamento crítico.",
             "a alternativa C define o gênero corretamente e o texto tem marcas claras de opinião.",
             "resumo (E) e resenha são confundidos com frequência; o aluno precisa notar as expressões avaliativas do fragmento."),
        "Peça que os alunos escrevam o resumo e a resenha de um mesmo filme e comparem os dois textos.",
        "Resenhas de livros, filmes e jogos circulam hoje também em vídeos e redes sociais, além de jornais e revistas.",
        recsp("130"),
        fontes("130")),
}

salvar(PROVA, F)

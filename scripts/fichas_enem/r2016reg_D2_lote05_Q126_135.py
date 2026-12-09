#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 126 a 135 (Linguagens)."""
from base import cl, mc, salvar
from r2016reg_D2_comum import ART, EDF, POR, PROVA, fontes, inep, nota, recs, recsp, sem_fonte

GRA = "Gramática da língua portuguesa (complemento)"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
LIT = "Estudo do texto literário"
CORP = "Estudo das práticas corporais"
ARTS = "Produção e recepção de textos artísticos"
ASSOC = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"

F = {
    "126": mc(
        "Foto do espetáculo *Romeu e Julieta*, do Grupo Galpão: os atores, com figurinos coloridos, perna de pau, guarda-chuva e escada, se apresentam **num gramado ao ar livre**, com a plateia sentada no chão ao redor.\n\nA pergunta: por que se infere que é teatro de rua?",
        "O que define o **teatro de rua** é acontecer em espaços públicos abertos (praças, parques, ruas), fora do prédio do teatro. A foto mostra a cena num gramado, com o público no chão. A principal razão é **dispensar o edifício teatral para a sua realização**. Resposta **A**.",
        {"B": "Figurinos cômicos podem existir em qualquer teatro, inclusive no de palco.",
         "C": "Elementos circenses (perna de pau) também aparecem em teatro de palco; não definem o teatro de rua.",
         "D": "Há elementos de cena (escada, banquinho); o cenário não foi excluído.",
         "E": "Um espetáculo de rua pode usar luz artificial à noite; a foto não mostra isso como característica."},
        "O que é preciso para ser \"teatro de rua\"? Olhe onde estão os atores e o público.",
        recs(126),
        [cl(ART, ARTS, "Teatro", "Teatro de rua: Grupo Galpão"),
         cl(ART, ARTS, "Conteúdos estruturantes das linguagens artísticas", "Espaço cênico fora do edifício teatral")],
        "**Objetivo:** identificar a característica essencial do teatro de rua.\n\n**O que facilita:** a foto mostra claramente o espaço aberto.\n\n**O que dificulta:** B e C descrevem o que se vê na foto, mas não definem o teatro de rua."
        + sem_fonte("a foto mostra atores e plateia num gramado, fora de um prédio, que é o traço que define o teatro de rua",
                    "B, C, D e E descrevem elementos que podem existir também no teatro de palco, ou que nem aparecem na foto (D e E)", "A")
        + inep(126),
        "Proponha uma cena curta para ser apresentada no pátio da escola e discuta o que muda em relação ao palco.",
        "O Grupo Galpão, de Belo Horizonte, é uma das companhias de teatro de rua mais conhecidas do Brasil, com montagens apresentadas no país e no exterior.",
        recsp(126),
        fontes(126)),
    "127": mc(
        "Texto de Sírio Possenti, *O humor e a língua*: as piadas são \"um dos melhores retratos dos valores e problemas de uma sociedade\" e \"uma coleção de fatos e dados impressionantes para quem quer saber o que é e como funciona uma língua\". Uma coleção de piadas mostra os problemas de uma sociedade (sexualidade, etnia, instituições, morte); os antropólogos deveriam estudá-las; \"Saberemos mais a quantas andam o machismo e o racismo [...] se pesquisarmos uma coleção de piadas do que qualquer outro corpus\".\n\nA pergunta: por que a piada é enfatizada nessa reflexão?",
        "O autor apresenta a piada como **material de estudo** para linguistas e antropólogos: ela revela como a língua funciona e quais são os valores e preconceitos de uma sociedade. A piada é enfatizada por **seu potencial como objeto de investigação**. Resposta **E**.",
        {"A": "O texto não trata da graça das piadas, e sim do que elas revelam.",
         "B": "O texto diz que as piadas circulam \"em todo o mundo\", mas isso não é o foco.",
         "C": "A variedade de temas aparece, mas como prova de que as piadas servem para estudar a sociedade.",
         "D": "O texto diz que as piadas **revelam** machismo e racismo; o foco é estudá-los, não o fato de as piadas os transmitirem."},
        "O autor diz que estuda piadas e que os antropólogos também deveriam. Para quê?",
        recs(127),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Piada como objeto de estudo da língua e da sociedade"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Gênero piada e seus usos")],
        "**Objetivo:** identificar a tese de um texto de divulgação científica.\n\n**O que facilita:** o autor diz explicitamente que estuda piadas.\n\n**O que dificulta:** D é tentadora porque o texto cita machismo e racismo."
        + nota(127) + inep(127),
        "Peça que os alunos analisem uma piada conhecida: que jogo de linguagem a faz funcionar e que valor social ela revela?",
        "O humor que reforça preconceitos tem sido debatido em casos judiciais e nas redes sociais.",
        recsp(127),
        fontes(127)),
    "128": mc(
        "Artigo sobre o filme *Menina de ouro*: Maggie, garçonete de 31 anos, quer ser boxeadora e pede ao treinador Frankie que a treine. Ele responde: \"Eu não treino garotas\". O texto diz que Frankie age segundo a ideia de que **boxe é esporte de homem**, e Maggie representa a **superação** dessa ideia. A feminilidade dominante atribui submissão e fragilidade à mulher, mas algumas mulheres, \"indiferentes às convenções sociais\", aderem a modalidades consideradas masculinas.\n\nA pergunta: a inserção de Maggie no boxe indica uma feminilidade marcada por quê?",
        "Maggie entra num esporte visto como masculino e insiste, mesmo recusada. Ela atravessa a barreira de um espaço dominado por homens: é a **transposição de limites impostos à mulher num espaço de predomínio masculino**. Resposta **C**.",
        {"A": "O boxe é visto como **não alinhado** ao gênero feminino; Maggie vai contra isso.",
         "B": "Ela adota atitudes associadas aos homens (luta, força), não às mulheres.",
         "D": "Ela não aceita os padrões; os desafia.",
         "E": "Ela não naturaliza as barreiras; as enfrenta."},
        "O texto usa a palavra \"superação\". O que Maggie supera?",
        recs(128),
        [cl(EDF, CORP, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Mulheres no boxe: Menina de ouro"),
         cl(EDF, CORP, "as lutas", "Gênero e modalidades de luta")],
        "**Objetivo:** relacionar prática corporal e construção de gênero.\n\n**O que facilita:** o texto já interpreta o filme (\"superação\").\n\n**O que dificulta:** as alternativas erradas dizem o oposto do texto com palavras parecidas (adequação, aceitação, naturalização)."
        + nota(128) + inep(128),
        "Pesquise com a turma atletas brasileiras de lutas (boxe, judô, MMA) e as barreiras que enfrentaram.",
        "O boxe feminino entrou nos Jogos Olímpicos em 2012, e atletas brasileiras já conquistaram medalhas olímpicas na modalidade.",
        recsp(128),
        fontes(128)),
    "129": mc(
        "Entrevista com **Terezinha Guilhermina**, atleta paralímpica cega, a mais rápida do mundo segundo o Guinness. Principal desafio: a falta de recursos financeiros nos três primeiros anos; sem atleta-guia, treinava sozinha e sofria trombadas e quedas. Sobre a preparação para 2016: \"posso me dedicar a treinos diários, trabalhos preventivos de lesões e acompanhamento psicológico e nutricional\".\n\nA pergunta: que fator permite identificar uma **visão ampliada de saúde** ligada à prática corporal?",
        "Na **visão ampliada de saúde**, a saúde não depende só do corpo e dos hábitos da pessoa, mas também das **condições sociais e econômicas** em que ela vive. A atleta conta que, sem dinheiro, não tinha atleta-guia, treinava sozinha e sofria trombadas e quedas; hoje, pode se dedicar a treino diário, prevenção de lesões e acompanhamento psicológico e nutricional, condições que antes lhe faltavam. O fator que separa os dois momentos e que a própria atleta aponta como seu principal desafio é a **condição financeira**. Resposta **B**.",
        {"A": "A nutrição é um dos cuidados que só se tornaram possíveis quando a atleta teve recursos; sozinha, é cuidado com o corpo.",
         "C": "A prevenção de lesões também depende dos recursos; é um cuidado físico, não o fator que amplia a visão de saúde.",
         "D": "O treinamento é a própria prática esportiva; ele também mudou quando houve dinheiro (atleta-guia).",
         "E": "O acompanhamento psicológico amplia o cuidado para a mente, mas, no texto, ele aparece como consequência das novas condições, junto com os outros cuidados; o fator que o texto destaca é a falta e depois a presença de recursos."},
        "Compare os dois momentos da carreira contados pela atleta. O que mudou de um para o outro e permitiu todo o resto?",
        recs(129),
        [cl(EDF, CORP, "exercício físico e saúde", "Visão ampliada de saúde: condições socioeconômicas no esporte"),
         cl(EDF, CORP, "o esporte", "Esporte paralímpico: Terezinha Guilhermina")],
        "**Objetivo:** relacionar prática esportiva e conceito ampliado de saúde (que inclui fatores sociais e econômicos).\n\n**O que facilita:** a atleta diz que a falta de recursos foi seu \"principal desafio\".\n\n**O que dificulta:** A, C e E são cuidados de saúde citados no fim do texto e parecem respostas naturais; E é a armadilha mais forte, porque saúde mental também amplia o conceito de saúde. É preciso ver que o texto contrapõe a carreira sem recursos e com recursos.\n\n"
        "**Aviso:** a questão foi descartada da nota pelo INEP (ver Dados do INEP), sem ser anulada; o gabarito oficial é **B**, e o banco não traz o nível de dificuldade."
        + nota(129) + inep(129),
        "Discuta com a turma a ideia de determinantes sociais da saúde (renda, moradia, acesso a serviços) a partir de exemplos de atletas.",
        "Programas como o Bolsa Atleta buscam garantir condições financeiras mínimas para atletas olímpicos e paralímpicos treinarem.",
        recsp(129),
        fontes(129)),
    "130": mc(
        "Texto de Jocimar Daolio: os esportes coletivos têm seis **princípios operacionais**, três de ataque — **conservação** da bola, **progressão** da equipe com a bola em direção ao alvo adversário e **finalização** — e três de defesa — **recuperação** da bola, **impedimento do avanço** do adversário e **proteção do alvo**.\n\nA pergunta: que princípio o **drible no handebol** caracteriza?",
        "No handebol, o drible (quicar a bola enquanto se desloca) é feito por quem **tem a posse** e quer **avançar em direção ao gol adversário**. É um princípio de ataque: a **progressão da equipe**. Resposta **B**.",
        {"A": "Recuperar a bola é princípio de defesa; quem dribla já está com a bola.",
         "C": "Finalizar é arremessar ao gol; o drible vem antes.",
         "D": "Proteger o próprio alvo é princípio de defesa.",
         "E": "Impedir o avanço do adversário é princípio de defesa."},
        "Quem está com a bola faz o drible. Então é ataque ou defesa? E, no ataque, para que serve?",
        recs(130),
        [cl(EDF, CORP, "o esporte", "Princípios operacionais dos esportes coletivos: drible no handebol"),
         cl(EDF, CORP, "os jogos", "Ataque e defesa em jogos coletivos")],
        "**Objetivo:** aplicar uma classificação teórica a um gesto esportivo.\n\n**O que facilita:** o texto define os seis princípios.\n\n**O que dificulta:** A (conservação × recuperação) pode confundir quem lê rápido; o drible também conserva a bola, mas essa opção não aparece, e o deslocamento em direção ao gol é progressão."
        + nota(130) + inep(130),
        "Numa aula prática, peça que os alunos identifiquem, durante um jogo de handebol, exemplos de cada um dos seis princípios.",
        "O handebol é um dos esportes coletivos mais praticados nas escolas brasileiras.",
        recsp(130),
        fontes(130)),
    "131": mc(
        "Crônica de Machado de Assis (*Bons dias!*, 1889): \"Ó doce, ó longa, ó inexprimível melancolia dos jornais velhos! Conhece-se um homem diante de um deles. [...] Não é a saudade piegas, mas a **recomposição do extinto, a revivescência do passado**.\"\n\nA pergunta: como o jornal é reconhecido no texto?",
        "Machado diz que ler jornais velhos faz \"recompor o extinto\" e \"reviver o passado\", como ver as ruínas de uma civilização. O jornal é um **instrumento de reconstrução da memória**. Resposta **C**.",
        {"A": "Há emoção (\"melancolia\"), mas não devoção; o autor fala do efeito do jornal sobre qualquer leitor.",
         "B": "A cultura não é o foco; o foco é o passado que o jornal permite recompor.",
         "D": "\"Conhece-se um homem diante de um deles\" fala da reação do leitor, mas o jornal não é apresentado como ferramenta de investigação.",
         "E": "O jornal não produz os fatos; registra-os."},
        "Releia a última frase: \"a recomposição do extinto, a revivescência do passado\".",
        recs(131),
        [cl(POR, DIG, "a função social das novas tecnologias", "Jornal como tecnologia de memória"),
         cl(POR, LIT, REPR, "Crônica de Machado de Assis")],
        "**Objetivo:** reconhecer a função atribuída a uma tecnologia de comunicação.\n\n**O que facilita:** a frase final é explícita.\n\n**O que dificulta:** linguagem do século XIX; D pega a frase \"Conhece-se um homem\" fora do contexto."
        + nota(131) + inep(131),
        "Leve jornais antigos (ou acervos digitais) e peça que os alunos descubram como era a cidade na época.",
        "Acervos digitais de jornais históricos, como a Hemeroteca Digital da Biblioteca Nacional, permitem consultar jornais do século XIX.",
        recsp(131),
        fontes(131)),
    "132": mc(
        "**Texto I**: *Três estudos para um autorretrato* (1974), de Francis Bacon: três rostos do pintor com traços borrados, torcidos, manchados, como se estivessem se desfazendo.\n**Texto II**: Marguerite Duras, *O amante*: \"Tenho um rosto lacerado por rugas secas e profundas [...] o contorno é o mesmo mas a matéria foi destruída. Tenho um rosto destruído.\"\n\nA pergunta: por que, na arte moderna, o rosto humano se deforma, destrói ou fragmenta?",
        "No século XX, as **catástrofes** (guerras mundiais, genocídios) abalaram a confiança no ser humano, e a **psicanálise** de Freud mostrou que há uma realidade psíquica, inconsciente, por trás da aparência. A arte passou a representar um sujeito dividido e ferido, não mais um rosto harmonioso. Resposta **B**.",
        {"A": "O grotesco existia no Romantismo, mas a deformação moderna se explica por fatores do próprio século XX.",
         "C": "Os artistas modernos aderiram às rupturas da arte moderna; não se opuseram a elas.",
         "D": "O artista moderno, em geral, **negava** o passado; a alternativa inverte a relação.",
         "E": "Os dois autorretratos partem justamente da história pessoal (o rosto do próprio autor)."},
        "O que aconteceu no século XX que poderia fazer o ser humano se ver \"destruído\"? Pense na história e na ciência da mente.",
        recs(132),
        [cl(ART, ARTS, "Artes Visuais", "Francis Bacon: autorretrato deformado"),
         cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Subjetividade moderna na pintura e no romance")],
        "**Objetivo:** relacionar obras modernas ao seu contexto histórico e cultural.\n\n**O que facilita:** as imagens deixam clara a deformação.\n\n**O que dificulta:** exige conhecimento de história da arte; C e D confundem a posição dos artistas modernos em relação ao passado."
        + nota(132) + inep(132),
        "Compare um autorretrato renascentista com o de Bacon e peça que a turma liste as diferenças e possíveis razões.",
        "Obras de Francis Bacon estão entre as mais caras já vendidas em leilão, o que mostra o peso do pintor na arte do século XX.",
        recsp(132),
        fontes(132)),
    "133": mc(
        "Trecho de *Lições de motim*, de Hugo Zorzetti: Dona Cotinha fala sobre a solidão (\"Só gosta de solidão quem nasceu pra ser solitário\"; \"temos de ser proprietários dela e não inquilinos\"). O texto traz indicações entre parênteses, como \"(A reflexão escorrega lá pro fundo da alma.)\", \"(De súbito, pedagógica, volta-se para o homem.)\", \"(FAZ UMA PAUSA.)\", \"(O HOMEM TORNA A SE DEBATER. A VELHA INTERROMPE O DISCURSO E VOLTA A LHE DAR AS COSTAS...)\".\n\nA pergunta: o que caracteriza o trecho como texto teatral?",
        "As indicações entre parênteses são **rubricas**: orientam atores e diretor sobre gestos, pausas, movimentos e o estado das personagens. Elas são típicas do texto dramático. O que caracteriza o trecho como teatral é **o uso de rubricas para construir a ação dramática**. Resposta **D**.",
        {"A": "Tom melancólico pode existir em qualquer gênero.",
         "B": "Perguntas retóricas aparecem também em poemas, crônicas, discursos.",
         "C": "No teatro não há narrador; as rubricas não são falas de um narrador.",
         "E": "Analogias aparecem em vários gêneros."},
        "O que aparece entre parênteses e em maiúsculas? Para quem essas indicações são escritas?",
        recs(133),
        [cl(POR, LIT, ASSOC, "Texto dramático: rubricas"),
         cl(ART, ARTS, "Teatro", "Elementos do texto teatral")],
        "**Objetivo:** reconhecer marcas do gênero dramático.\n\n**O que facilita:** as rubricas aparecem destacadas no texto.\n\n**O que dificulta:** C pode atrair quem confunde rubrica com fala de narrador."
        + nota(133) + inep(133),
        "Peça que os alunos transformem um trecho de conto em cena teatral, escrevendo as rubricas.",
        "Plataformas de streaming popularizaram roteiros, que também usam rubricas para indicar ações e emoções.",
        recsp(133),
        fontes(133)),
    "134": mc(
        "Crítica musical sobre **Túlio Piva**: sua obra poderia ser estudada ao lado de Noel, Ataulfo e Lupicínio; seu maior samba é *Tem que ter mulata*. \"E o **paradoxo**: misto de gaúcho e italiano, nascido na fronteira com a Argentina, falando de samba, morro e mulata, com categoria. [...] O tango transmudado em samba.\"\n\nA pergunta: que recurso argumentativo enfatiza a qualidade do artista?",
        "O crítico destaca um \"paradoxo\": alguém nascido no extremo sul, na fronteira com a Argentina (terra do tango), faz samba \"com categoria\". O mérito parece maior justamente por esse contraste. O recurso é o **contraste entre o local de nascimento e a escolha pelo gênero samba**. Resposta **A**.",
        {"B": "O texto não cita temas gaúchos nas letras; cita samba, morro e mulata.",
         "C": "O tango aparece só como origem transformada em samba; não há alusão a vários gêneros argentinos.",
         "D": "Noel, Ataulfo e Lupicínio aparecem como referência de qualidade, não para comparar regiões.",
         "E": "O texto não aproxima as culturas; destaca o contraste."},
        "O próprio texto usa a palavra \"paradoxo\". Entre quais coisas está o paradoxo?",
        recs(134),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica musical: argumento por contraste"),
         cl(ART, ARTS, "Música", "Samba fora do eixo Rio-Bahia: Túlio Piva")],
        "**Objetivo:** reconhecer um recurso argumentativo.\n\n**O que facilita:** a palavra \"paradoxo\" no texto.\n\n**O que dificulta:** D cita nomes presentes no texto com outra função."
        + nota(134) + inep(134),
        "Ouça com a turma um samba de Túlio Piva e um de Lupicínio Rodrigues e discuta o samba feito no Rio Grande do Sul.",
        "O samba foi registrado como patrimônio cultural imaterial do Brasil, com variações regionais em todo o país.",
        recsp(134),
        fontes(134)),
    "135": mc(
        "Miniconto *L.J.C.*, de M. Coelho (da antologia *Os cem menores contos brasileiros do século*, organizada por Marcelino Freire):\n\"— 5 tiros?\n— É.\n— Brincando de pegador?\n— É. O PM pensou que…\n— Hoje?\n— Cedinho.\"\n\nA pergunta: para que foram usadas as reticências?",
        "\"O PM pensou que…\" fica incompleto, mas o leitor entende o resto: o policial achou que quem corria brincando de pega-pega (o título traz iniciais, como as de uma vítima em notícia policial) era suspeito e atirou cinco vezes. As reticências deixam **uma informação implícita**, que o leitor completa, tornando o miniconto mais forte. Resposta **B**.",
        {"A": "Não há hesitação de quem fala; o diálogo é seco e direto.",
         "C": "A situação é trágica, mas coerente dentro da história.",
         "D": "A ideia não é eliminada; ela fica subentendida e o leitor a reconstrói.",
         "E": "Nenhuma ação é interrompida pelas reticências; quem para é a frase."},
        "Complete mentalmente a frase \"O PM pensou que...\". Você consegue? Então a informação está implícita.",
        recs(135),
        [cl(POR, GRA, "Sintaxe e pontuação", "Reticências e informação implícita"),
         cl(POR, LIT, REPR, "Miniconto: concisão e não dito")],
        "**Objetivo:** reconhecer o efeito de sentido da pontuação.\n\n**O que facilita:** o contexto (tiros, PM, brincadeira) permite completar a frase.\n\n**O que dificulta:** A é a função mais conhecida das reticências; aqui o efeito é o subentendido."
        + sem_fonte("a frase \"O PM pensou que…\" pode ser completada pelo leitor (pensou que o menino era suspeito), logo a informação está implícita",
                    "eliminamos A (o diálogo é seco, sem hesitação), C (a história é coerente), D (a ideia não some, fica subentendida) e E (nenhuma ação é cortada)", "B")
        + inep(135),
        "Peça que os alunos escrevam um miniconto de até 50 palavras usando reticências para deixar algo subentendido.",
        "Relatórios de segurança pública seguem registrando mortes de crianças e adolescentes por intervenção policial no Brasil.",
        recsp(135),
        fontes(135)),
}

salvar(PROVA, F)

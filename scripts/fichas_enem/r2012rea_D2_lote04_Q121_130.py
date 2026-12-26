#!/usr/bin/env python3
"""ENEM 2012, 2ª aplicação, 2º dia (caderno 6): fichas das questões 121 a 130 (Linguagens)."""
from base import cl, mc, salvar
from r2012rea_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (finais da lista docs/status/listas/descomplica_2012rea_D2.txt).
# Nas 10, a frase "A resposta correta da questão N do segundo dia do Enem 2012 Segunda Aplicação (caderno cinza) é a
# alternativa X" traz o número da questão e a letra do gabarito oficial (E B C E B B B A C C).
registrar("121", "segundo-dia/cancao-africano-la-na-umida-senzala-sentado-na-estreita-sala-junto-ao-braseiro/")
registrar("122", "segundo-dia/noticias-alem-aquele-que-morrer-primeiro-e-para-o-ceu-devera-voltar-terra-para-contar/")
registrar("123", "segundo-dia/o-que-internet-esconde-de-voce-para-cada-site-que-voce-pode-visitar-existem-pelo-menos-400-outros/")
registrar("124", "segundo-dia/pode-chegar-de-mansinho-como-e-costume-por-ali-e-observar-sem-pressa-cada-detalhe-da-estacao/")
registrar("125", "segundo-dia/confl-itos-de-interacao-ajudam-promover-o-efeito-de-humor-no-cartum-o-recurso-empregado/")
registrar("126", "segundo-dia/sambinha-vem-duas-costureirinhas-pela-rua-das-palmeiras-afobadas-bracos-dados-depressinha-bonitas/")
registrar("127", "segundo-dia/rompendo-com-paredes-retas-e-com-geometrizacao-classica-academica-os-arquitetos-modernistas/")
registrar("128", "segundo-dia/escolha-de-uma-forma-teatral-implica-escolha-de-um-tipo-de-teatralidade-de-um-estatuto/")
registrar("129", "segundo-dia/e-o-diabo-praguejava-entre-dentes-o-brutalhao-enquanto-atravessava-o-corredor-ao-lado/")
registrar("130", "segundo-dia/poema-de-sete-faces-mundo-mundo-vasto-mundo-se-eu-chamasse-raimundo-seria-uma-rima/")

ARTES = "Artes"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
FUN = "Funções da linguagem e comunicação (complemento)"
PRT = "Produção e recepção de textos artísticos"
LIT = "Estudo do texto literário"
PROC = "produção literária e processo social"
RUPT = "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira"
ASSOC = ("associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros "
         "(épico/narrativo, lírico e dramático) e formas diversas")
ARTIC = ("articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao "
         "momento de sua produção")

F = {
    "121": mc(
        "Texto I: trecho de \"A canção do africano\", de Castro Alves. Na \"úmida senzala\", junto ao braseiro, um escravo canta e chora de \"saudades do seu torrão\"; ao lado, uma escrava embala o filho e o esconde, \"talvez p'ra não o escutar\". O canto diz: \"Minha terra é lá bem longe, / Das bandas de onde o sol vem; / Esta terra é mais bonita, / Mas à outra eu quero bem.\" Texto II: João Cabral de Melo Neto afirma que a poesia de Castro Alves, em relação à de Gonçalves Dias, não é de \"negação radical, mas de superação, dentro do mesmo espírito romântico\".\n\nA pergunta: por que o fragmento de Castro Alves exemplifica a afirmação de João Cabral?",
        "Castro Alves mantém um traço da primeira geração romântica: a saudade da terra natal, que lembra a \"Canção do exílio\" de Gonçalves Dias (\"Minha terra tem palmeiras...\"). Mas quem sente essa saudade agora é um escravizado, numa senzala: o poema leva para dentro do Romantismo a denúncia da escravidão. É a superação sem ruptura de que fala João Cabral: o poema **inova na abordagem de aspecto social, mas mantém a visão lírica da terra pátria**. Resposta **E**.",
        {"A": "O poema não exalta a nação brasileira; a terra amada pelo escravo é a africana, \"lá bem longe\".",
         "B": "O poema não canta a paisagem local; o canto fala da saudade de outra terra, e a cena é a da senzala.",
         "C": "O tema do fragmento não é amoroso; a novidade está no tema social, a escravidão.",
         "D": "O fragmento não explora a subjetividade do eu lírico; ele descreve uma cena e dá voz ao escravo."},
        "Os versos \"Minha terra é lá bem longe\" lembram que poema famoso de Gonçalves Dias? E quem está cantando aqui?",
        recs("121"),
        [cl(POR, LIT, RUPT, "Romantismo: de Gonçalves Dias a Castro Alves"),
         cl(POR, LIT, PROC, "Poesia abolicionista")],
        prof("121",
             "reconhecer que Castro Alves mantém a saudade da terra natal da primeira geração romântica e a renova com a denúncia da escravidão.",
             "o canto do escravo lembra de perto a \"Canção do exílio\", conhecida dos alunos.",
             "o aluno precisa saber que a novidade de Castro Alves é o tema social; as distratoras trocam o que muda pelo que permanece.",
             "A H15 pede estabelecer relações entre o texto literário e o momento de sua produção, situando aspectos do contexto histórico, social e político; aqui o passo decisivo é ligar o tema da escravidão ao momento da campanha abolicionista, dentro da tradição romântica."),
        "Leia com a turma a \"Canção do exílio\" ao lado de \"A canção do africano\". Peça que os alunos listem o que se repete e o que muda entre os dois poemas.",
        "A escravidão foi abolida no Brasil em 1888, com a Lei Áurea, dezessete anos depois da morte de Castro Alves.",
        recsp("121"),
        fontes("121")),
    "122": mc(
        "Piada \"Notícias do além\". Francisco e Sebastião, amigos apaixonados por futebol, combinam que quem morrer primeiro voltará para contar como é o céu. Francisco morre e aparece a Sebastião com duas notícias: \"O céu é uma maravilha [...]. Tem futebol todo dia.\" E a outra: \"você está escalado para jogar no meu time amanhã cedo.\"\n\nO enunciado propõe duas situações de interlocução: a do autor com seus leitores e a de Francisco com Sebastião. A pergunta: quais verbos resumem os objetivos do produtor nas duas situações, nessa ordem?",
        "Para os leitores, o texto é uma piada: o objetivo é **divertir**, e o humor vem do duplo sentido da segunda notícia (estar escalado para jogar no céu quer dizer que Sebastião vai morrer). Para Sebastião, dentro da história, Francisco cumpre a promessa de trazer notícias: o objetivo é **informar**. Resposta **B**.",
        {"A": "\"Entreter\" serve para o leitor, mas Francisco não tenta seduzir Sebastião; ele traz notícias.",
         "C": "\"Distrair\" até serve para o leitor, mas a fala de Francisco não busca comover; é um aviso.",
         "D": "\"Recrear\" serve para o leitor, mas a fala de Francisco não tem a intenção de assustar, embora a notícia seja assustadora para Sebastião.",
         "E": "\"Alegrar\" serve para o leitor, mas Francisco não ameaça Sebastião; ele só conta o que vai acontecer."},
        "O que Francisco prometeu fazer quando voltasse? E o que o autor quer que o leitor sinta ao chegar à última fala?",
        recs("122"),
        [cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "Dois níveis de interlocução na piada"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Objetivo do produtor: divertir e informar")],
        prof("122",
             "identificar os objetivos do texto nas duas situações de interlocução: divertir o leitor e informar o personagem.",
             "a própria piada diz que Francisco traz \"duas notícias\".",
             "todas as alternativas trazem um primeiro verbo aceitável (divertir, entreter, distrair, recrear, alegrar); a escolha depende só do segundo verbo, e a reação de susto de Sebastião pode levar a D ou E.",
             "A H23 pede inferir em um texto quais são os objetivos de seu produtor e quem é seu público alvo, pela análise dos procedimentos argumentativos utilizados; aqui o passo decisivo é separar o objetivo do autor (para o leitor) do objetivo do personagem que fala (para o amigo)."),
        "Peça que os alunos recontem a piada como se fosse uma notícia de jornal. O que se perde? Use a comparação para mostrar como o gênero define o objetivo do texto.",
        "O humor com duplo sentido é muito usado em memes e vídeos curtos nas redes sociais.",
        recsp("122"),
        fontes("122")),
    "123": mc(
        "Trecho de reportagem da revista Superinteressante (2011), \"O que a internet esconde de você\": \"Para cada site que você pode visitar, existem pelo menos 400 outros que não consegue acessar.\" O texto diz que, quando \"você\" interage com um amigo nas redes sociais, outros são ignorados, e que a pesquisa no Google entrega uma versão \"maquiada\" dos resultados. Termina: \"Pegue seu chapéu de Indiana Jones e vamos explorar a web perdida.\"\n\nO enunciado lembra que, nos gêneros jornalísticos, o repórter em geral não diz \"eu\" nem se refere ao leitor diretamente. A pergunta: o que faz o emprego recorrente de \"você\" no trecho?",
        "O \"você\" do texto é sempre alguém que visita sites, conversa com amigos nas redes sociais e faz pesquisas no Google. Ao falar com esse leitor, a reportagem mostra para quem foi escrita: **deixa claro o leitor esperado para o texto, aquele que visita redes sociais e sites de busca no dia a dia**. Resposta **C**.",
        {"A": "\"Você\" não remete a um \"eu\"; remete ao leitor.",
         "B": "O texto não fala de si mesmo (metalinguagem); fala da internet e de quem a usa.",
         "D": "O trecho continua sendo reportagem; o \"você\" aproxima o leitor, sem descaracterizar o gênero.",
         "E": "O texto até tem vocabulário simples, mas a pergunta é sobre o \"você\", que define o leitor, e não sobre o vocabulário."},
        "Em cada frase com \"você\", o que essa pessoa está fazendo? Que tipo de leitor é esse?",
        recs("123"),
        [cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "O leitor marcado pelo \"você\""),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Reportagem de divulgação")],
        prof("123",
             "reconhecer que o \"você\" do texto define o leitor esperado: o usuário comum da internet.",
             "as ações atribuídas ao \"você\" (visitar sites, usar redes sociais, pesquisar no Google) aparecem nas primeiras linhas.",
             "D parte de uma ideia do enunciado (o \"você\" foge da norma jornalística) e pode parecer correta; o aluno precisa ver que o gênero não muda por isso.",
             "A H24 pede reconhecer no texto estratégias argumentativas empregadas para o convencimento do público, tais como a intimidação, sedução, comoção, chantagem, entre outras; aqui o passo decisivo é ver no \"você\" uma estratégia de aproximação com o leitor que a reportagem quer envolver."),
        "Peça que os alunos reescrevam o primeiro parágrafo sem \"você\" (\"Para cada site que um usuário pode visitar...\") e comparem o efeito das duas versões.",
        "Hoje os algoritmos das redes sociais escolhem o que cada pessoa vê, o que pode fechar o usuário numa \"bolha\" de conteúdos parecidos.",
        recsp("123"),
        fontes("123")),
    "124": mc(
        "Trecho de \"Raízes mineiras\", texto de viagem publicado no site do Estadão (2011): \"Pode chegar de mansinho, como é costume por ali, e observar sem pressa cada detalhe da estação ferroviária de Mariana. Repare na arquitetura recém-revitalizada do casarão [...]\". O texto descreve as arandelas, a torre barroca, o apito do trem que chega e termina: \"Arrancando sorrisos e deixando boquiaberto até o mais desconfiado dos mineiros.\"\n\nA pergunta: para envolver o leitor no retrato que faz da cidade, o que a autora faz?",
        "O texto começa falando com o leitor, com verbos no imperativo: \"Pode chegar\", \"observar\", \"Repare\". É como se a autora levasse o leitor pela mão até a estação. Ela **dirige-se a ele por meio de verbos e expressões verbais, convidando-o a partilhar das belezas do local**. Resposta **E**.",
        {"A": "O texto não começa pela informação mais importante, como uma notícia; começa com um convite (\"Pode chegar de mansinho\").",
         "B": "A descrição não é objetiva: é cheia de impressões (\"delicadas arandelas\", \"gostinho da viagem\").",
         "C": "O trecho não fala da infraestrutura da cidade; concentra-se na estação e no trem.",
         "D": "A frase sobre \"o mais desconfiado dos mineiros\" é um elogio ao trem, e não uma crítica aos mineiros."},
        "Como o texto começa? A quem a autora está se dirigindo com \"Pode chegar\" e \"Repare\"?",
        recs("124"),
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Texto de viagem e envolvimento do leitor"),
         cl(POR, ALP, CONTEXTO, "Imperativo e interlocução")],
        prof("124",
             "reconhecer que a autora envolve o leitor falando diretamente com ele por meio de verbos no imperativo.",
             "os verbos \"Pode chegar\" e \"Repare\" estão logo no início.",
             "B mistura \"parcial\" e \"objetiva\" e pode confundir; A usa a ideia de lide, que o aluno conhece da notícia.",
             "A H24 pede reconhecer no texto estratégias argumentativas empregadas para o convencimento do público, tais como a intimidação, sedução, comoção, chantagem, entre outras; aqui o passo decisivo é ver no convite ao leitor uma forma de sedução que o leva a querer conhecer o lugar."),
        "Peça que os alunos escrevam um parágrafo convidando um visitante a conhecer um lugar da sua cidade, usando pelo menos três verbos no imperativo.",
        "Em 2015, o rompimento da barragem de Fundão, em Mariana, causou um dos maiores desastres ambientais do Brasil.",
        recsp("124"),
        fontes("124")),
    "125": mc(
        "Cartum: numa estrada de terra, um motorista de óculos escuros, dentro do carro, aponta para a frente e pergunta a um homem do campo, de chapéu de palha e descalço, sentado numa pedra: \"Essa estrada vai pra São Paulo?\". O homem responde: \"Sei não, dotô... Mais si ela fô vai fazê uma falta danada pra nóis!\"\n\nA pergunta: no cartum, que recurso promove o efeito de humor?",
        "O motorista quer saber se a estrada leva a São Paulo. O homem do campo entende \"ir\" no sentido de \"partir, ir embora\", como se a própria estrada fosse se mudar para São Paulo, e lamenta a falta que ela faria. O humor nasce da **ambiguidade, produzida pela interpretação da fala do locutor a partir da variedade do interlocutor**. Resposta **B**.",
        {"A": "Os traços do homem urbano e do rural aparecem no desenho, mas não há referência a outro texto (intertextualidade).",
         "C": "O motorista usa as palavras no sentido literal; a graça está na outra leitura do verbo \"ir\", e não em sentido figurado.",
         "D": "\"Sei não\" não é uma negação enfática, e a estrada ainda não foi perdida; o lamento é hipotético (\"si ela fô\").",
         "E": "A pergunta do motorista é real: ele quer uma informação. Pergunta retórica é a que não espera resposta."},
        "O motorista e o homem do campo entendem o verbo \"ir\" do mesmo jeito? O que o homem acha que a estrada vai fazer?",
        recs("125"),
        [cl(POR, ALP, CONTEXTO, "Variedade regional e ambiguidade no humor"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Cartum")],
        prof("125",
             "reconhecer que o humor vem da ambiguidade criada pela forma como o homem do campo interpreta a pergunta.",
             "a resposta do homem (\"vai fazê uma falta danada\") só faz sentido se a estrada \"partir\", o que revela o mal-entendido.",
             "A descreve bem o desenho (homem urbano e rural), mas dá nome errado ao recurso; o aluno precisa saber o que é intertextualidade.",
             "A H25 pede identificar, em textos de diferentes gêneros, as marcas linguísticas que singularizam as variedades linguísticas sociais, regionais e de registro; aqui o passo decisivo é perceber que as marcas da fala do homem (\"dotô\", \"fô\", \"nóis\") acompanham uma leitura diferente da pergunta."),
        "Peça que os alunos expliquem o cartum para alguém que não riu. Depois, discuta se a graça do cartum reforça algum estereótipo sobre o homem do campo.",
        "O preconceito linguístico, que desvaloriza falares regionais e populares, é tema frequente de debates na escola e na mídia.",
        recsp("125"),
        fontes("125")),
    "126": mc(
        "Poema \"Sambinha\", de Mário de Andrade. Duas costureirinhas passam pela rua das Palmeiras, \"Afobadas braços dados depressinha\", \"Falando conversas fiadas\" (\"— Você vai? / — Não vou não!\"). O eu poético se encanta: \"Tão bonitas, tão modernas, tão brasileiras! / Isto é... / Uma era ítalo-brasileira. / Outra era áfrico-brasileira. / Uma era branca. / Outra era preta.\"\n\nO enunciado lembra que os modernistas da primeira fase quiseram incorporar a oralidade à poesia, como parte de um projeto de identidade linguística e nacional. A pergunta: como esse projeto se revela no poema?",
        "O poema imita o ritmo apressado das moças (\"depressinha\", versos sem pontuação), usa a fala do dia a dia (\"Você vai? / Não vou não!\", \"pros homens\") e termina mostrando que as duas, uma de origem italiana e outra de origem africana, são igualmente \"brasileiras\". **A sensibilidade do eu poético parece captar o movimento dançante das costureirinhas — depressinha — que, em última instância, representam um Brasil de \"todas as cores\"**. Resposta **B**.",
        {"A": "O andamento truncado imita a pressa das moças e torna a cena mais viva, e não menos natural.",
         "C": "A liberdade com a pontuação é um recurso do Modernismo e não impede a compreensão do poema.",
         "D": "A pergunta é sobre o projeto de oralidade e de identidade nacional; o verso citado é um exemplo de linguagem oral, e o poema não se resume a ele.",
         "E": "Não há ironia: ao dizer as origens das moças, o poema confirma que elas são \"tão brasileiras\"."},
        "Leia em voz alta o terceiro verso. Que ritmo ele tem? E o que os últimos versos dizem sobre quem é \"brasileiro\"?",
        recs("126"),
        [cl(POR, LIT, RUPT, "Modernismo: oralidade e identidade nacional"),
         cl(POR, LIT, PROC, "Mário de Andrade e o Brasil mestiço")],
        prof("126",
             "reconhecer no ritmo, na fala cotidiana e na diversidade das moças o projeto modernista de identidade nacional.",
             "o enunciado explica o projeto modernista, e os últimos versos falam das origens das moças.",
             "D e E fazem leituras críticas do poema que podem parecer sofisticadas; o aluno precisa voltar ao que o enunciado pergunta (oralidade e identidade).",
             "A H15 pede estabelecer relações entre o texto literário e o momento de sua produção, situando aspectos do contexto histórico, social e político; aqui o passo decisivo é ligar o retrato das costureirinhas, filhas de imigrantes e de africanos, ao projeto modernista de pensar o Brasil."),
        "Peça que os alunos marquem no poema três trechos que imitam a fala do dia a dia e expliquem o efeito de cada um.",
        "A Semana de Arte Moderna, marco do Modernismo de que Mário de Andrade participou, completou cem anos em 2022.",
        recsp("126"),
        fontes("126")),
    "127": mc(
        "Foto do Palácio da Alvorada, em Brasília, projeto de Oscar Niemeyer: um prédio baixo e comprido, com uma fachada de vidro protegida por uma fileira de colunas brancas curvas, que se afinam até tocar o chão; à frente, um espelho d'água reflete o prédio; ao fundo, palmeiras e um horizonte aberto. O enunciado diz que os arquitetos modernistas romperam com as paredes retas e a geometria clássica.\n\nA pergunta: o que se pode analisar a partir da imagem?",
        "O palácio é horizontal e baixo: acompanha a linha do horizonte e a paisagem plana do cerrado. O espelho d'água repete a imagem do prédio e o liga ao céu e à vegetação. **O Palácio da Alvorada, em Brasília, na posição horizontal permite fazer uma integração do edifício com a paisagem do cerrado e o horizonte, um conceito de vanguarda para a arquitetura da época**. Resposta **B**.",
        {"A": "A imagem mostra o contrário: o prédio se integra à paisagem, em vez de se impor a ela.",
         "C": "As colunas do Alvorada são curvas, e não de linhas quebradas e rígidas.",
         "D": "Na foto, o palácio não aparece elevado sobre colunas com um vão livre embaixo; e as colunas não separam o dentro do fora: a fachada de vidro liga os dois.",
         "E": "Não há grades na imagem; a fachada é aberta para o espelho d'água e a paisagem."},
        "Observe a forma do prédio e o que está à sua volta. Ele parece \"brigar\" com a paisagem ou acompanhar a linha do horizonte?",
        recs("127"),
        [cl(ARTES, PRT, "Artes Visuais", "Arquitetura modernista: Palácio da Alvorada"),
         cl(ARTES, PRT, "Conteúdos estruturantes das linguagens artísticas", "Forma, linha e espaço na arquitetura")],
        prof("127",
             "reconhecer, na imagem, a integração do Palácio da Alvorada com a paisagem como conceito da arquitetura moderna.",
             "a foto mostra com clareza o prédio horizontal, o espelho d'água e o horizonte.",
             "as distratoras trazem termos técnicos (colunas, vão livre, espaços amplos) que parecem descrever a arquitetura de Niemeyer; o aluno precisa conferir cada um na imagem.",
             "A H12 pede reconhecer diferentes funções da arte, do trabalho da produção dos artistas em seus meios culturais; aqui o passo decisivo é ver como o arquiteto pensou o prédio em relação ao lugar e ao momento de modernização do país."),
        "Mostre fotos de um prédio clássico (com colunas retas e frontão) e do Alvorada. Peça que os alunos comparem as linhas e a relação de cada um com o espaço em volta.",
        "Brasília foi inaugurada em 1960; Oscar Niemeyer morreu em 2012, aos 104 anos.",
        recsp("127"),
        fontes("127")),
    "128": mc(
        "Trecho de Patrice Pavis, \"O teatro no cruzamento de culturas\": \"A escolha de uma forma teatral implica a escolha de um tipo de teatralidade [...]. A teatralidade dispõe de meios específicos para transmitir uma cultura-fonte a um público-alvo; é sob esta única condição que temos o direito de falar em interculturalidade teatral.\"\n\nA pergunta: a partir do texto, o que implica o meio especificamente cênico usado para transmitir uma cultura estrangeira?",
        "Os meios \"específicos\" do teatro são os da cena: o corpo, a voz, os gestos dos atores. É por eles que o espetáculo traduz para o público os conceitos e os comportamentos de outra cultura. O meio cênico implica **buscar nos gestos, compreender e explicitar conceitos ou comportamentos**. Resposta **A**.",
        {"B": "A filosofia não é um meio cênico; o texto fala dos meios próprios do teatro.",
         "C": "Um vídeo exibido no espetáculo é um meio do cinema, e não especificamente da cena teatral.",
         "D": "O texto não fala em eliminar a distância; fala em transmitir a cultura-fonte por meios teatrais.",
         "E": "O texto não exige atores da cultura-fonte; a transmissão vem da teatralidade, e não da origem do elenco."},
        "Qual destas alternativas descreve algo que só o teatro tem, que acontece no palco, com os atores?",
        recs("128"),
        [cl(ARTES, PRT, "Teatro", "Interculturalidade teatral"),
         cl(ARTES, PRT, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "O teatro entre culturas")],
        prof("128",
             "reconhecer que o meio especificamente cênico de transmitir outra cultura é o trabalho dos atores, como o gesto.",
             "a palavra \"especificamente cênico\" ajuda a eliminar o que não é próprio do teatro (filosofia, vídeo).",
             "o texto de Pavis é abstrato (\"teatralidade\", \"estatuto de ficção\"); o aluno precisa traduzir a ideia de \"meios específicos\".",
             "A H13 pede analisar as diversas produções artísticas como meio de explicar diferentes culturas, padrões de beleza e preconceitos; aqui o passo decisivo é perceber que o teatro explica outra cultura pelos próprios meios da cena."),
        "Peça que grupos de alunos apresentem, só com gestos, um costume de outra cultura (um cumprimento, uma refeição). A turma tenta adivinhar o que é.",
        "Festivais internacionais de teatro reúnem companhias de vários países e costumam levar espetáculos em outras línguas, compreendidos em boa parte pelos gestos.",
        recsp("128"),
        fontes("128")),
    "129": mc(
        "Trecho do romance \"O homem\", de Aluísio Azevedo. O médico, Dr. Lobão, sai da casa do Conselheiro praguejando: \"Esta menina já devia ter casado!\" E continua: \"Faz lástima que um organismo tão rico e tão bom para procriar, se sacrifique desse modo! [...] se ela não se casar quanto antes — hum... hum!... Não respondo pelo resto!\" Diz ainda que \"aqueles temperamentozinhos impressionáveis\" são \"terríveis\" e \"violentos\" quando contrariados.\n\nO enunciado lembra que o romance pertence ao Naturalismo, marcado pela visão do cientificismo. A pergunta: como essa concepção, aplicada à mulher, se define no fragmento?",
        "O médico fala da moça como de um corpo: \"um organismo tão rico e tão bom para procriar\". Para ele, a saúde dela depende de casar e ter filhos; se isso não acontecer, ele não \"responde pelo resto\". É a visão naturalista que explica o comportamento pela biologia: **a convicção de que a mulher é um organismo frágil e condicionado por seu ciclo reprodutivo**. Resposta **C**.",
        {"A": "Não há conivência com uma recusa ao casamento; ao contrário, o médico insiste que ela case logo.",
         "B": "O fragmento não apresenta a moça como sensual e misteriosa; o médico a descreve como um organismo.",
         "D": "O fragmento não trata de limitação intelectual; o foco é o corpo e a reprodução.",
         "E": "O texto não fala de pressões sociais que a moça não consegue resistir; fala de um corpo que, segundo o médico, precisa procriar."},
        "Que palavra o médico usa para falar da moça? Ele fala dela como pessoa ou como corpo?",
        recs("129"),
        [cl(POR, LIT, ARTIC, "Naturalismo e cientificismo"),
         cl(POR, LIT, PROC, "A representação da mulher no romance naturalista")],
        prof("129",
             "reconhecer, na fala do médico, a visão naturalista que reduz a mulher a um organismo condicionado pela reprodução.",
             "a expressão \"organismo tão rico e tão bom para procriar\" quase traduz a alternativa correta.",
             "D e E também falam de opressão da mulher e podem parecer leituras críticas corretas; o aluno precisa ligar a resposta ao cientificismo citado no enunciado.",
             "A H17 pede reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional; aqui o passo decisivo é identificar o valor da época (a mulher vista como corpo para a reprodução) e perceber que ele pode ser discutido hoje."),
        "Peça que os alunos sublinhem as palavras que o médico usa para falar da moça e discutam que ideia de mulher elas revelam. Compare com o modo como a medicina fala das mulheres hoje.",
        "A \"histeria\", diagnóstico muito atribuído a mulheres no século XIX, foi retirada das classificações médicas no século XX.",
        recsp("129"),
        fontes("129")),
    "130": mc(
        "Texto I: trecho do \"Poema de sete faces\", de Carlos Drummond de Andrade: \"Mundo mundo vasto mundo, / Se eu me chamasse Raimundo / seria uma rima, não seria uma solução. / Mundo mundo vasto mundo, / mais vasto é meu coração.\" Texto II: poema de Orides Fontela, intitulado \"CDA (imitado)\": \"Ó vida, triste vida! / Se eu me chamasse Aparecida / dava na mesma.\"\n\nA pergunta: por que Orides Fontela diz que seu poema é \"imitado\" de CDA (Carlos Drummond de Andrade)?",
        "Drummond diz que, se se chamasse Raimundo, \"seria uma rima, não seria uma solução\": rimar com \"mundo\" não resolveria nada. Orides repete o mesmo jogo, com \"vida\" e \"Aparecida\", e conclui que \"dava na mesma\". Nos dois poemas, a rima (a poesia) não muda a vida: eles **apontam a insuficiência da poesia para solucionar os problemas da vida**. Resposta **C**.",
        {"A": "Nenhum dos dois poemas fala de receio de mostrar os dramas pessoais.",
         "B": "O coração \"mais vasto\" que o mundo está só no poema de Drummond; Orides não imita essa parte.",
         "D": "O tom de Drummond é irônico, e não melancólico; só o poema de Orides fala em \"triste vida\".",
         "E": "Orides não usa a tristeza para reforçar a ineficácia da rima, e Drummond nem fala de tristeza; o que os dois têm em comum é a ideia de que rimar não resolve."},
        "Compare \"não seria uma solução\" com \"dava na mesma\". O que as duas expressões dizem sobre a rima?",
        recs("130"),
        [cl(POR, LIT, ASSOC, "Paródia e diálogo entre poemas"),
         cl(POR, FUN, "Intertextualidade", "Drummond e Orides Fontela")],
        prof("130",
             "reconhecer que os dois poemas têm em comum a ideia de que a rima, ou a poesia, não resolve os problemas da vida.",
             "a estrutura imitada (\"Se eu me chamasse...\") aparece logo, e \"dava na mesma\" ecoa \"não seria uma solução\".",
             "B e D descrevem traços que estão só em um dos poemas; o aluno precisa procurar o que está nos dois.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é ligar a imitação de Orides (o mesmo jogo de rima) à ideia, comum aos dois poemas, de que a poesia não é solução."),
        "Peça que os alunos escrevam a sua própria versão do poema (\"Se eu me chamasse...\"), com outra rima, e expliquem se ela mantém a ideia de Drummond.",
        "O \"Poema de sete faces\" abre o primeiro livro de Drummond, \"Alguma poesia\", de 1930.",
        recsp("130"),
        fontes("130")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

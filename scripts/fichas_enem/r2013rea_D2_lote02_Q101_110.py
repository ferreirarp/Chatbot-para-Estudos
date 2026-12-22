#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 2º dia (caderno 6 cinza): fichas das questões 101 a 110 (Linguagens).

Figuras conferidas nos blocos do banco (data/enem/2013/img/blocos/): charge do mosquito levantando halteres, de
Ivan Cabral (101); placa com duas bicicletas e setas uma contra a outra (102); cadeira e poltronas de Sérgio
Rodrigues, com o título "Tronos" (105); biscoito de gengibre chorando, com "Açúcar: acharam o culpado" (108).
"""
from base import cl, mc, salvar
from r2013rea_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas nesta sessão (job do firecrawl, 22/12/2026): em todas a letra publicada ("caderno
# cinza") aparece e coincide com o gabarito oficial do banco. Endereços de docs/status/listas/descomplica_2013rea_D2.txt.
registrar("101", "cada-verao-o-aedes-aegypti-mosquito-transmissor-da-dengue-traz-preocupacao-para-os-brasileiros/")
registrar("102", "dois-ciclistas-profissionais-chocaram-se-em-um-parque-publico-e-culparam-ineficiencia-da-sinalizac/")
registrar("103", "nona-edicao-simposio-internacional-de-contadores-de-historia-promove-concurso-de-microcontos-ba/")
registrar("104", "logo-todos-na-cidade-souberam-halim-se-embeicara-por-zana-cristas-maronitas-de-manaus-velhas-e/")
registrar("105", "revolucao-estetica-brasiliense-empurrou-os-designers-de-moveis-dos-anos-1950-e-inicio-dos-60-para/")
registrar("106", "o-brasil-reduziu-sua-taxa-de-desmatamento-em-vinte-anos-mas-continua-lider-entre-os-paises-que-mais/")
registrar("107", "ora-dizeis-nao-e-verdade-pois-o-sr-lucio-queria-esse-cravo-mas-vos-lho-nao-podieis-dar-porque/")
registrar("108", "o-texto-apresentado-emprega-uma-estrategia-de-argumentacao-baseada-em-recursos-verbais-e-nao-verbais/")
registrar("109", "os-textos-e-ii-sao-de-autoria-escritor-nordestino-patativa-assare-que-em-sua-obra-retrata/")
registrar("110", "ao-comentar-o-ressurgimento-debate-sobre-linguagem-de-televisao-e-linguagem-de-cinema-o-auto/")

ARTES = "Artes"
TXT = "Estudo do texto"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
LIT = "Estudo do texto literário"
PLS = "produção literária e processo social"
ART_LIT = ("articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado "
           "ao momento de sua produção")
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
COESAO = ("uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos "
          "textos ou à construção da micro estrutura do texto")
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
PRT = "Produção e recepção de textos artísticos"

F = {
    "101": mc(
        "Charge de Ivan Cabral: um mosquito, com as listras do Aedes aegypti, levanta sem esforço um haltere enorme, com uma pata só e a outra na cintura. O enunciado lembra que, a cada verão, o mosquito transmissor da dengue preocupa os brasileiros.\n\nA pergunta: considerando os objetivos da charge, em que está a sua posição crítica?",
        "O mosquito aparece como um halterofilista que ergue um peso gigante sem esforço, numa pose de quem não se cansa. A imagem exagera a **força e a resistência do inseto**: ele volta todo verão e resiste às tentativas de combatê-lo. A crítica está em **enfatizar o poder de resistência do inseto**. Resposta **B**.",
        {"A": "O mosquito aparece como esportista, mas essa comparação é o recurso da charge, não a crítica que ela faz.",
         "C": "O mosquito já é conhecido como transmissor; a charge não o \"elege\" vilão, ela mostra a força dele.",
         "D": "Dar traços humanos ao mosquito (a pose, o halterofilismo) é outro recurso, não a posição crítica.",
         "E": "O humor serve para destacar o problema, não para ignorá-lo."},
        "Separe o recurso da charge (o que o desenho faz com o mosquito) da mensagem dela (o que esse desenho quer dizer sobre a dengue).",
        recs("101"),
        [cl(POR, TXT, LEIT, "Charge e crítica social"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Exagero visual como argumento")],
        prof("101",
             "distinguir os recursos de uma charge (comparação, personificação) da crítica que eles constroem.",
             "a imagem é simples e o peso enorme chama a atenção logo de cara.",
             "A e D descrevem corretamente o desenho, e quem não separa recurso de mensagem escolhe uma delas.",
             "O comentário do Descomplica fala em \"resistência do vírus\"; a charge mostra o mosquito, e a alternativa correta fala do inseto. Vale corrigir essa diferença ao usar a resolução com a turma."),
        "Mostre outras charges e peça que os alunos preencham duas colunas: \"recurso usado\" e \"crítica feita\".",
        "O Aedes aegypti também transmite zika e chikungunya, e o combate a ele depende sobretudo de eliminar água parada onde o mosquito se reproduz.",
        recsp("101"),
        fontes("101")),
    "102": mc(
        "Placa com duas bicicletas, uma de frente para a outra, e embaixo duas setas que apontam uma para a outra. O enunciado conta que dois ciclistas profissionais se chocaram num parque e culparam a sinalização, porque ambos leram e respeitaram a placa.\n\nA pergunta: o que os fatos e a leitura da placa revelam?",
        "A placa quer dizer que a via tem mão dupla, mas as setas apontadas uma contra a outra podem ser lidas como uma ordem para os dois ciclistas seguirem um em direção ao outro. Foi o que eles fizeram, e bateram. A placa tem um **erro de elaboração que prejudica a interpretação**. Resposta **C**.",
        {"A": "Os ciclistas obedeceram à placa e mesmo assim bateram; o problema está na placa, não na obediência.",
         "B": "O texto não diz que o esporte tirou a atenção dos ciclistas; eles leram e seguiram a placa.",
         "D": "Ler a placa não tem relação com o desempenho físico dos atletas.",
         "E": "Quem produz a placa é o responsável pela informação dela, não quem usa a via; o caso mostra justamente o erro de quem a fez."},
        "Imagine-se seguindo as setas da placa ao pé da letra. Para onde cada ciclista iria?",
        recs("102"),
        [cl(POR, TXT, LEIT, "Ambiguidade em placa de sinalização"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Leitura de símbolos e setas")],
        prof("102",
             "perceber que um texto não verbal mal elaborado pode levar a uma interpretação errada.",
             "a placa é simples e o enunciado conta o resultado (a batida), o que leva o aluno a procurar a falha.",
             "a alternativa A traz uma frase verdadeira sobre segurança no esporte, mas não explica o caso, em que os ciclistas obedeceram à regra."),
        "Peça que os alunos redesenhem a placa de um jeito que não deixe dúvida sobre a mão dupla e expliquem a mudança.",
        "Ciclovias e ciclofaixas se espalharam por várias cidades brasileiras, e a sinalização clara é parte da segurança de quem pedala.",
        recsp("102"),
        fontes("102")),
    "103": mc(
        "Notícia: \"Concurso de microcontos no Twitter\". O Simpósio Internacional de Contadores de História promove um concurso em que o participante deve seguir o perfil do simpósio e escrever um microconto de suspense, com tema livre, seguindo a regra do Twitter da época: apenas 140 caracteres.\n\nA pergunta: o texto mostra que essa rede social pode ser uma inovação tecnológica que...",
        "O limite de 140 caracteres obriga o autor a **condensar as ideias principais**, mas o concurso continua pedindo um conto de suspense, ou seja, **criatividade**. É uma forma diferente de construir o texto, sem abrir mão da invenção. Resposta **A**.",
        {"B": "O concurso exige suspense e enredo; a rapidez não supera as características do conto.",
         "C": "O texto não compara a rede com caneta e papel nem chama a escrita à mão de primitiva.",
         "D": "O número de caracteres é uma regra, mas o concurso premia o conto; a criatividade continua sendo o centro.",
         "E": "O texto não diz que a rede garante a eficiência da comunicação."},
        "O concurso tem duas exigências: o limite de caracteres e o gênero suspense. Qual alternativa leva em conta as duas?",
        recs("103"),
        [cl(POR, DIG, "os recursos linguísticos e os gêneros digitais", "Microconto em rede social"),
         cl(POR, DIG, "a função social das novas tecnologias", "Redes sociais e criação literária")],
        prof("103",
             "relacionar as regras de uma rede social à produção de um gênero literário curto.",
             "a notícia é curta e lista as regras do concurso com clareza.",
             "D parece razoável para quem só presta atenção no limite de caracteres e esquece que o concurso é de contos."),
        "Proponha que os alunos escrevam um microconto de suspense com no máximo 140 caracteres e comparem as soluções da turma.",
        "O limite de 140 caracteres citado no texto foi depois dobrado para 280 pela própria rede.",
        recsp("103"),
        fontes("103")),
    "104": mc(
        "Trecho do romance Dois irmãos (HATOUM, M., 2006). Na Manaus do romance, todos souberam que Halim se apaixonara por Zana. As cristãs maronitas da cidade não aceitavam ver Zana casar-se com um muçulmano: faziam vigília na calçada do Biblos, o estabelecimento da família de Zana,, encomendavam novenas e diziam que ele era um mascate rude, \"um maometano das montanhas do sul do Líbano\". Galib, pai de Zana, expulsou as beatas, e Zana se trancou no quarto.\n\nA pergunta: considerando o perfil das personagens e os valores da época, o que a oposição ao casamento evidencia?",
        "Quem se opõe são as **cristãs maronitas**, e o motivo apontado é que Halim é **muçulmano** (\"maometano\"). As novenas e a vigília mostram que a religião pesa na escolha de com quem Zana pode se casar. É **o impacto dos preceitos religiosos no campo das escolhas afetivas**. Resposta **B**.",
        {"A": "As beatas chamam Halim de mascate e pé rapado, mas o centro da oposição é ele ser muçulmano, não a diferença de dinheiro.",
         "C": "Halim e Zana têm a mesma origem libanesa; não há castas por origem geográfica no trecho.",
         "D": "As novenas são um meio usado pelas beatas, não algo que alguém condena.",
         "E": "A ocupação de mascate aparece entre os fuxicos, mas a razão principal é a religião."},
        "Quem se opõe ao casamento e como o texto chama Halim? O que essas duas informações têm em comum?",
        recs("104"),
        [cl(POR, LIT, PLS, "Religião e escolhas afetivas em Dois irmãos"),
         cl(POR, LIT, ART_LIT, "Imigração libanesa em Manaus no romance de Hatoum")],
        prof("104",
             "relacionar o conflito de um trecho de romance aos valores sociais e religiosos das personagens.",
             "o trecho nomeia as duas religiões (\"cristãs maronitas\" e \"muçulmano\").",
             "os fuxicos citam também a pobreza e a profissão de Halim, o que dá força aos distratores A e E."),
        "Peça que os alunos listem todos os \"defeitos\" que as beatas atribuem a Halim e discutam qual deles é a verdadeira razão da oposição.",
        "A imigração árabe, sobretudo libanesa e síria, deixou marcas no comércio e na culinária de várias cidades brasileiras.",
        recsp("104"),
        fontes("104")),
    "105": mc(
        "Reportagem da revista Veja com foto de uma cadeira e duas poltronas de Sérgio Rodrigues, sob o título \"Tronos\". O texto diz que a revolução estética de Brasília empurrou os designers de móveis dos anos 1950 e início dos 60 para o novo: abandonaram o gosto rebuscado pelo colonial e criaram um mobiliário contemporâneo, feito de madeiras nobres, couro e palhinha, com linhas retas e curvas suaves, \"nos moldes da capital no Cerrado\".\n\nA pergunta: o estilo de Sérgio Rodrigues desafiou a arte a quê?",
        "O texto fala em \"revolução estética\", em trocar o colonial (Ouro Preto) pelo novo (Brasília) e em linhas retas e curvas suaves com materiais como couro e palhinha. Os móveis **mostram um novo conceito estético com formas e texturas inovadoras**. Resposta **A**.",
        {"B": "O texto não fala de escolas europeias; o modelo citado é a própria Brasília.",
         "C": "O texto não diz que os móveis decoraram os palácios nem fala de perspectiva.",
         "D": "É o contrário: os designers abandonaram o estilo colonial, ligado a Minas Gerais (Ouro Preto).",
         "E": "O texto não fala de luxo; fala de simplicidade e de linhas retas."},
        "O texto opõe duas cidades: Ouro Preto e Brasília. Qual delas representa o velho e qual representa o novo para esses designers?",
        recs("105"),
        [cl(ARTES, PRT, "Artes Visuais", "Design de móveis modernista brasileiro"),
         cl(ARTES, PRT, "Conteúdos estruturantes das linguagens artísticas", "Forma, linha e textura no mobiliário")],
        prof("105",
             "relacionar o design de móveis ao projeto estético modernista de Brasília.",
             "o texto descreve as características dos móveis (linhas, materiais) e diz que eles são novos.",
             "C, D e E falam da nova capital e de palácios, o que parece combinar com o tema; o aluno precisa notar que o texto trata de estética, não de decoração de prédios públicos."),
        "Mostre fotos de uma cadeira colonial e de uma cadeira modernista e peça que os alunos descrevam as diferenças de forma e material.",
        "Brasília, com sua arquitetura modernista, é Patrimônio Cultural da Humanidade reconhecido pela Unesco.",
        recsp("105"),
        fontes("105")),
    "106": mc(
        "Notícia do jornal O Estado de S. Paulo sobre um estudo da FAO (órgão da ONU): o Brasil reduziu a taxa de desmatamento, mas continua líder entre os países que mais desmatam. Entre 1990 e 1999, sumiam 16 milhões de hectares por ano; entre 2000 e 2009, 13 milhões. \"Mas o número é considerado alto.\"\n\nA pergunta: o \"mas\" opõe \"Entre 2000 e 2009, esse número caiu para 13 milhões de hectares\" e \"o número é considerado alto\". Qual reescrita mantém o sentido?",
        "\"Mas\" liga duas ideias que se opõem: o número caiu, e mesmo assim é alto. O conectivo que mantém essa oposição, só que no começo da frase, é **\"embora\"** (concessão): \"Embora o número tenha caído, ele é considerado alto\". Resposta **D**.",
        {"A": "\"Porque\" indica causa: diria que o número é alto por ter caído, o que não faz sentido.",
         "B": "\"Por isso\" indica conclusão: diria que a queda levou a considerar o número alto.",
         "C": "\"Uma vez que\" indica causa: diria que o número caiu porque é considerado alto.",
         "E": "\"Visto que\" também indica causa, com o mesmo problema da alternativa A."},
        "Troque o \"mas\" por cada conectivo das alternativas e leia em voz alta. Em qual delas a queda continua sendo \"apesar de\"?",
        recs("106"),
        [cl(POR, ALP, COESAO, "Conectivos de oposição e concessão (mas, embora)"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Sintaxe e pontuação", "Orações concessivas e adversativas")],
        prof("106",
             "reconhecer a equivalência entre a relação adversativa (\"mas\") e a concessiva (\"embora\").",
             "só uma alternativa traz um conectivo de oposição; as outras quatro são de causa ou conclusão.",
             "a reescrita com \"embora\" exige mudar o verbo para o subjuntivo (\"tenha caído\"), o que pode estranhar o aluno."),
        "Dê frases com \"mas\" e peça que os alunos as reescrevam começando com \"embora\" e com \"apesar de\", ajustando o verbo.",
        "O desmatamento na Amazônia brasileira é acompanhado por satélite pelo Instituto Nacional de Pesquisas Espaciais (Inpe).",
        recsp("106"),
        fontes("106")),
    "107": mc(
        "Trecho do romance A moreninha, de Joaquim Manuel de Macedo: \"— Ora dizeis, não é verdade? Pois o Sr. Lúcio queria esse cravo, mas vós lho não podíeis dar, porque o velho militar não tirava os olhos de vós; ora, conversando com o Sr. Lúcio, acordastes ambos que ele iria esperar um instante no jardim...\"\n\nA pergunta: que tipo de linguagem a fala revela?",
        "A fala usa o pronome **\"vós\"** com os verbos concordando (\"dizeis\", \"podíeis\", \"acordastes\"), o tratamento \"Sr.\" e a combinação de pronomes **\"lho\"** (lhe + o) antes do verbo. São marcas da **norma padrão**, usadas com correção. É uma linguagem **culta**. Resposta **D**.",
        {"A": "Não há gírias nem estruturas da fala do dia a dia; \"vós\" e \"lho\" são formais.",
         "B": "Não há palavras típicas de uma região.",
         "C": "Não há termos técnicos de nenhuma área.",
         "E": "As palavras são usadas no sentido próprio; a fala conta um fato, sem linguagem figurada."},
        "Que pronome a personagem usa para falar com a outra pessoa? Você usaria esse pronome numa conversa com amigos?",
        recs("107"),
        [cl(POR, ALP, CONTEXTO, "Registro culto e norma padrão no Romantismo"),
         cl(POR, LIT, PLS, "A moreninha, de Joaquim Manuel de Macedo")],
        prof("107",
             "identificar a variedade linguística (culta, norma padrão) de uma fala em romance do século XIX.",
             "as formas com \"vós\" e o \"lho\" chamam a atenção e são claramente formais.",
             "o aluno pode achar a linguagem \"lírica\" (E) por ser de um romance romântico; é preciso olhar para a gramática da fala, não para o gênero do livro."),
        "Peça que os alunos reescrevam a fala com \"você\" e com o português de hoje, e comparem o que mudou nos verbos e nos pronomes.",
        "A moreninha está em domínio público e pode ser lida gratuitamente no portal Domínio Público, citado como fonte na prova.",
        recsp("107"),
        fontes("107")),
    "108": mc(
        "Página da revista Veja: um biscoito de gengibre em forma de boneco, com cara triste, uma lágrima e um braço mordido. Ao lado: \"Açúcar. Acharam o culpado. Ele é o vilão da 'globesidade', a epidemia mundial de obesidade mórbida, o maior desafio da saúde no século XXI\".\n\nA pergunta: com recursos verbais e não verbais, qual é a intenção do texto?",
        "A palavra inventada **\"globesidade\"** junta \"globo\" e \"obesidade\": a obesidade é um problema **mundial**. O texto aponta o **açúcar como vilão**, e o biscoito doce, com cara de quem foi pego, representa esse culpado. A intenção é **alertar para um problema mundial, ligando o açúcar a um vilão**. Resposta **C**.",
        {"A": "O vilão é o açúcar, não os biscoitos em si; o biscoito só representa o doce.",
         "B": "\"Desafio\" se refere à obesidade como problema de saúde, não à guloseima.",
         "D": "O tom dramático serve para alertar, não para ironizar ou diminuir o problema.",
         "E": "O texto não fala de redução de consumo nem de pesquisas recentes."},
        "Divida a palavra \"globesidade\" em duas. O que cada parte quer dizer, e o que o texto diz sobre o açúcar?",
        recs("108"),
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Persuasão em capa de revista"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Neologismo (globesidade) e imagem")],
        prof("108",
             "reconhecer a intenção de um texto que combina palavra inventada e imagem para alertar o leitor.",
             "o texto é curto e a palavra \"globesidade\" é explicada logo em seguida (\"epidemia mundial\").",
             "as alternativas repetem palavras do texto (\"vilões\", \"desafio\", \"culpado\") com sentido trocado; é preciso ver a quem cada palavra se refere."),
        "Peça que os alunos criem uma palavra-valise (junção de duas palavras) para outro problema de saúde e montem uma capa de revista com ela.",
        "A Organização Mundial da Saúde recomenda reduzir o consumo de açúcares livres, adicionados a alimentos e bebidas.",
        recsp("108"),
        fontes("108")),
    "109": mc(
        "Dois textos de Patativa do Assaré. No Texto I, \"Dois quadros\", a seca castiga o Nordeste, e o povo, \"sem pão e sem veste\", \"viaja à procura das terras do Sul\". No Texto II, \"ABC do Nordeste flagelado\", um retirante decide não ir para o Sul, mas para o Maranhão, \"onde nunca falta inverno\" (chuva); outro deixa o casebre e leva a família para trabalhar numa \"construção do governo\".\n\nA pergunta: o que os dois textos têm em comum?",
        "Nos dois textos, as pessoas **saem de onde vivem** por causa da seca: no Texto I, para o Sul; no Texto II, para o Maranhão ou para uma obra do governo. O destino muda, mas o tema é o mesmo: **o êxodo do nordestino em busca de melhores condições de vida**. Resposta **C**.",
        {"A": "O povo perde a esperança na chuva, mas não se deixa vencer: ele parte em busca de outro lugar.",
         "B": "O Texto II cita uma obra do governo como destino, não uma dúvida sobre a ajuda oficial; o Texto I nem fala do governo.",
         "D": "A tristeza pela falta de chuva aparece no Texto I, mas o Texto II trata das decisões de partir.",
         "E": "Os animais aparecem só na imagem da lagoa do sapo, no Texto I; não são o tema dos dois textos."},
        "O que as pessoas fazem nos dois poemas? Para onde vão em cada um?",
        recs("109"),
        [cl(POR, LIT, PLS, "Seca e migração na poesia de Patativa do Assaré"),
         cl(POR, LIT, ART_LIT, "Comparação entre dois poemas do mesmo autor")],
        prof("109",
             "comparar dois poemas e identificar o tema que eles compartilham.",
             "os dois textos falam claramente de partida (\"viaja\", \"deixa o casebre\", \"leva a sua família\").",
             "o Texto II diz \"para o Sul não vai\", o que pode fazer o aluno achar que os textos se opõem; a diferença está no destino, não no fato de partir."),
        "Peça que os alunos façam uma tabela com as duas colunas (Texto I e Texto II) e preencham: motivo da partida, destino, quem parte.",
        "A transposição do rio São Francisco foi construída para levar água a áreas do semiárido nordestino.",
        recsp("109"),
        fontes("109")),
    "110": mc(
        "Artigo de J. Monjardim no jornal O Globo: \"Televisão x cinema\". O autor diz que se reacende o \"desgastante debate\" sobre \"linguagem de televisão\" e \"linguagem de cinema\": num país em que pagar ingresso ainda é luxo para milhões, alguns críticos usam \"televisivo\" para depreciar uma obra e \"cinematográfico\" para enaltecê-la, \"como se houvesse um juiz onipotente a permitir ou não que se sinta uma história da maneira que se pretende senti-la\".\n\nA pergunta: ao comentar o debate, o que o autor mostra?",
        "O autor critica os críticos: eles agem como um \"juiz onipotente\" que decide o que o público pode sentir, e usam \"televisivo\" como ofensa num país em que a maioria não pode pagar cinema. Ele mostra a **atitude prepotente dos críticos ao julgar com preconceito as escolhas do público**. Resposta **B**.",
        {"A": "O autor chama o debate de \"desgastante\"; não o considera importante.",
         "C": "O autor não vê validade no debate; para ele, o que interessa é o encontro do espectador com a obra.",
         "D": "Os críticos não são neutros: usam uma palavra para depreciar e outra para enaltecer.",
         "E": "O autor diz que a análise dos críticos deixa os sentidos do espectador de fora."},
        "Que imagem o autor usa para falar dos críticos (\"como se houvesse...\")? Ela é um elogio ou uma crítica?",
        recs("110"),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica aos críticos em artigo de opinião"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Valor depreciativo de \"televisivo\"")],
        prof("110",
             "reconhecer a posição do autor num artigo de opinião e a crítica que ele faz a outro grupo.",
             "a expressão \"juiz onipotente\" e o adjetivo \"desgastante\" deixam clara a posição do autor.",
             "A e C falam bem do debate e podem atrair quem lê só o título; o aluno precisa perceber o tom crítico desde a primeira frase."),
        "Peça que os alunos sublinhem no texto as palavras que mostram a opinião do autor e escrevam, em uma frase, o que ele pensa dos críticos.",
        "Com as plataformas de streaming, séries e filmes passaram a ser feitos pelas mesmas empresas, e a fronteira entre cinema e televisão ficou menos nítida.",
        recsp("110"),
        fontes("110")),
}

salvar(PROVA, F)

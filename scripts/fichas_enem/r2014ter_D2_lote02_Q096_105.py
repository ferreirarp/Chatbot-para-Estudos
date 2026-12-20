#!/usr/bin/env python3
"""ENEM 2014, 3ª aplicação, 2º dia (caderno 6): fichas das questões 96 a 105 (Linguagens)."""
from base import cl, mc, salvar
from r2014ter_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
# 96 e 98: os resumos citam o texto da alternativa correta (E em 96, B em 98).
# No Agatha os títulos trazem número próprio do site (07); o texto é o mesmo da questão.
registrar("96", "https://plataformaassaad.com.br/questao-96-caderno-cinza-enem-2014-terceira-aplicacao-2-dia/",
          AG + "literatura/realismo-e-o-naturalismo/07-enem-2014-3-aplicacao-nunca-tinha-ido-ao-teatro-e-mais-de-uma-vez-ouvindo-dizer-ao-meneses-que-ia-ao.php")
registrar("98", AS + "41505",
          AG + "artes/dadaismo-surrealismo-e-o-futurismo/07-enem-2014-3-aplicacao-a-perplexidade-causada-pela-catastrofe-da-primeira-guerra-mundial-fez-surgir-um-movimento-de.php")
registrar("100", AS + "41507")
registrar("103", AS + "41520")
registrar("105", AS + "41523")
# Letra não vista nos resumos das páginas da Assaad.
for k, p in [("97", "41504"), ("99", "41506"), ("101", "41508"), ("102", "41509"), ("104", "41522")]:
    registrar(k, AS + p, sem_letra=True)

TXT = "Estudo do texto"
ESFERAS = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
ART = "Produção e recepção de textos artísticos"
ARTES = "Artes"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
       "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"

F = {
    "96": mc(
        "Trecho do conto \"Missa do galo\", de Machado de Assis: o narrador pedia a Meneses que o levasse ao teatro; a sogra fazia careta e as escravas riam. Mais tarde ele soube que \"o teatro era um **eufemismo** em ação\": Meneses tinha uma amante e dormia fora uma vez por semana. No conto, \"ir ao teatro\" significa \"ir encontrar-se com a amante\".\n\nA pergunta: o que significa usar o eufemismo como estratégia argumentativa nesse caso?",
        "**Eufemismo** é trocar uma expressão chocante ou desagradável por outra mais leve. Em vez de dizer que Meneses ia encontrar a amante, diz-se que ele \"ia ao teatro\". O efeito é **suavizar uma transgressão matrimonial** (o adultério). Resposta **E**.",
        {"A": "Exagerar é próprio da hipérbole, o contrário do eufemismo.",
         "B": "Não há personificação: \"ir ao teatro\" não atribui características humanas a algo.",
         "C": "O eufemismo esconde o sentido literal (denotativo); não o esclarece.",
         "D": "A expressão esconde uma traição; não reforça o compromisso com o casamento."},
        "O que Meneses realmente fazia quando dizia que ia ao teatro? Por que não dizer isso diretamente?",
        recs("96"),
        [cl(POR, GRA, "Semântica e sentido das palavras", "Eufemismo"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Machado de Assis, \"Missa do galo\"")],
        prof("96",
             "reconhecer o eufemismo como recurso para suavizar uma informação incômoda.",
             "o próprio enunciado explica o sentido de \"ir ao teatro\".",
             "A e B usam nomes de outras figuras de linguagem, que o aluno precisa distinguir."),
        "Peça que a turma liste eufemismos do cotidiano (\"passou desta para melhor\", \"faltar com a verdade\") e o que eles suavizam.",
        "\"Missa do galo\" é um dos contos mais estudados de Machado de Assis e já foi reescrito por vários autores, como no livro de onde vem o trecho.",
        recsp("96"),
        fontes("96")),
    "97": mc(
        "Texto I: anúncio \"**Garoto propaganda**\": foto de um bebê com o corpo todo coberto de logotipos de marcas famosas.\nTexto II: poema \"**Eu etiqueta**\", de Carlos Drummond de Andrade: \"Meu lenço, meu relógio, meu chaveiro, / Minha gravata e cinto e escova e pente\"; os objetos são \"mensagens, / Letras falantes, / Gritos visuais\" e \"fazem de mim **homem-anúncio itinerante, / Escravo da matéria anunciada**\".\n\nA pergunta: com que objetivo os dois textos, de gêneros diferentes, abordam o mesmo tema?",
        "Os dois mostram a pessoa transformada em **anúncio ambulante**, coberta de marcas: o bebê, desde o início da vida, e o eu lírico, que se diz \"escravo da matéria anunciada\". O objetivo é levar o leitor a **criticar a sujeição** das pessoas ao **mercado** e ao consumo. Resposta **A**.",
        {"B": "Os textos não se limitam a expressar desagrado: levam o leitor a refletir sobre a dependência do consumo.",
         "C": "Só a imagem mostra um bebê; o poema não descreve o cotidiano de alguém desde o nascimento.",
         "D": "Os textos criticam o mercado, em vez de apresentá-lo como forma de inserção social.",
         "E": "Os textos não comparam tipos de etiquetas e modas."},
        "O que o bebê do anúncio e o \"homem-anúncio itinerante\" do poema têm em comum?",
        recs("97"),
        [cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Poema e imagem sobre consumo"),
         cl(POR, FUN, "Intertextualidade", "Diálogo entre anúncio e poema")],
        prof("97",
             "identificar a crítica ao consumismo comum à imagem e ao poema.",
             "a expressão \"escravo da matéria anunciada\" deixa clara a crítica.",
             "B parece correta, mas reduz a crítica a uma reação pessoal."),
        "Peça que cada aluno conte quantas marcas aparecem em suas roupas e objetos naquele dia e discuta o resultado com o poema.",
        "A publicidade dirigida a crianças é limitada no Brasil por uma resolução do Conanda de 2014.",
        recsp("97"),
        fontes("97")),
    "98": mc(
        "Texto e imagem: a perplexidade diante da **Primeira Guerra Mundial** fez surgir o **Dadaísmo**, que rejeitava os valores tradicionais e rompia com a estética clássica. A imagem mostra a obra \"O gigante acéfalo\" (Max Ernst): uma figura enorme, arredondada, parecida com uma máquina ou caldeira, com uma tromba e chifres, ao lado de uma mulher sem cabeça.\n\nA pergunta: o que a imagem da obra faz?",
        "A obra junta elementos sem relação lógica (máquina, animal, corpo humano) e cria uma **realidade nova e absurda**. Com isso, **recria a realidade para combater os padrões estéticos** tradicionais, como queria o Dadaísmo. Resposta **B**.",
        {"A": "O Dadaísmo rejeitava a racionalidade; a obra não busca explicá-la.",
         "C": "A organização de formas geométricas é característica do Cubismo, não do Dadaísmo.",
         "D": "A obra não representa experiências de exaltação.",
         "E": "Retratar o drama humano pela sensibilidade é mais próprio do Expressionismo."},
        "A imagem mostra algo que existe no mundo real? O que o Dadaísmo queria fazer com os padrões da arte?",
        recs("98"),
        [cl(ARTES, ART, "Artes Visuais", "Dadaísmo"),
         cl(ARTES, ART, "Conteúdos estruturantes das linguagens artísticas", "Vanguardas europeias")],
        prof("98",
             "relacionar a obra às propostas do Dadaísmo.",
             "o enunciado já explica o que o Dadaísmo rejeitava.",
             "C e E descrevem outras vanguardas, o que exige conhecer as diferenças entre elas."),
        "Peça que a turma faça colagens juntando imagens sem relação entre si, à maneira dadaísta, e discuta o efeito.",
        "Obras de vanguarda do começo do século XX continuam influenciando a arte contemporânea, a publicidade e os memes.",
        recsp("98"),
        fontes("98")),
    "99": mc(
        "Texto de L. B. Brickmann: o **cordel** ainda é visto por muitos como \"literatura menor\", mas exprime a história, a ideologia e os sentimentos do povo nordestino e continua vivo. Cordéis e cantorias foram \"o professor que ensinava as primeiras letras e o médico\" que ensinava comportamentos sanitários, e até ajudaram a eleger deputados. Assim foi-se formando a **memória coletiva** desse povo.\n\nA pergunta: o que a leitura do texto permite?",
        "O texto defende o cordel contra a ideia de \"literatura menor\" e mostra suas muitas funções (ensinar, informar, divertir, fazer política). Ele **ressalta sua importância** e mostra seu papel na **memória cultural** do povo. Resposta **C**.",
        {"A": "O texto cita o uso político, mas também a educação e a saúde; não diz que o cordel é só instrumento político.",
         "B": "O texto não diz que o cordel é a única forma de expressão do povo nordestino.",
         "D": "O texto não trata do custo dos folhetos.",
         "E": "O texto contesta a ideia de que o cordel tem pouco valor literário."},
        "O texto concorda ou discorda de quem chama o cordel de \"literatura menor\"? Que funções ele atribui ao cordel?",
        recs("99"),
        [cl(POR, LIT, "produção de textos literários, sua recepção e a constituição do patrimônio literário nacional", "Literatura de cordel"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Defesa do valor do cordel")],
        prof("99",
             "identificar a valorização do cordel e de seu papel na memória cultural.",
             "o texto é claramente favorável ao cordel.",
             "A e B usam palavras absolutas (\"exclusivamente\", \"única\") que o aluno precisa notar."),
        "Peça que a turma leia um folheto de cordel e identifique o tema, a rima e a métrica.",
        "A literatura de cordel foi registrada como patrimônio cultural imaterial do Brasil pelo IPHAN em 2018.",
        recsp("99"),
        fontes("99")),
    "100": mc(
        "Introdução de matéria da Superinteressante: \"**O seu cérebro** é capaz de quase qualquer coisa\"; os neurocientistas descobriram façanhas do cérebro; a revolução pode mudar \"a maneira como **entendemos** o cérebro\" e \"de **quem somos nós**\". O texto termina: \"**Siga** adiante e entenda o que está acontecendo (e **aproveite** que [...] nenhum exercício para o seu cérebro é tão bom quanto a leitura)\".\n\nA pergunta: qual recurso caracteriza de forma mais incisiva a persuasão pretendida?",
        "Os verbos no **imperativo** (\"siga\", \"aproveite\", \"entenda\") se dirigem diretamente ao leitor e o **convidam a continuar lendo**. É o recurso mais direto (incisivo) de persuasão do trecho. Resposta **D**.",
        {"A": "O possessivo \"seu\" aproxima o leitor, mas não o chama à ação como o imperativo.",
         "B": "Os verbos na 1ª pessoa do plural incluem o leitor num grupo, mas não dão uma ordem ou um convite direto.",
         "C": "Os pronomes \"nossa\" e \"nós\" criam proximidade, mas não pedem uma ação ao leitor.",
         "E": "A comparação \"tão bom quanto a leitura\" avalia, mas não chama o leitor a agir."},
        "Qual frase do texto pede diretamente ao leitor que faça alguma coisa?",
        recs("100"),
        [cl(POR, ALP, CTX, "Modo imperativo e persuasão"),
         cl(POR, FUN, "Funções da linguagem", "Função conativa (apelativa)")],
        prof("100",
             "identificar o imperativo como o recurso de persuasão mais direto.",
             "os verbos \"siga\" e \"aproveite\" estão no fim do texto.",
             "todas as alternativas citam recursos reais de interação; o aluno precisa escolher o mais incisivo."),
        "Peça que a turma reescreva a frase final do texto sem imperativo e compare o efeito sobre o leitor.",
        "Textos de divulgação científica na internet usam chamadas no imperativo (\"descubra\", \"entenda\") para atrair leitores.",
        recsp("100"),
        fontes("100")),
    "101": mc(
        "Texto (Galileu): **sites** ajudam a achar médicos por perto e a ver se aceitam seu plano de saúde; tudo é **prático e de graça**. \"**O problema é que eles não garantem os dados fornecidos pelos médicos**\": nenhum dos médicos consultados disse ter enviado diploma na inscrição, e os sites só conseguem confirmar especializações e processos nos conselhos de medicina.\n\nA pergunta: qual é uma desvantagem desses sites?",
        "O texto diz claramente que \"o problema\" é que os sites **não garantem os dados** fornecidos pelos médicos. A desvantagem é a **veracidade das informações**. Resposta **C**.",
        {"A": "O texto não diz que falta acesso a alguma especialidade.",
         "B": "O texto não aponta problemas para selecionar informações relevantes.",
         "D": "O texto não reclama do uso do mapa.",
         "E": "O texto diz que alguns sites têm poucos dados sobre os médicos, não excesso de informações."},
        "Que frase do texto começa com \"O problema é que...\"?",
        recs("101"),
        [cl(POR, TXT, ESFERAS, "Reportagem sobre sites de busca de médicos"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Vantagens e desvantagens")],
        prof("101",
             "localizar no texto a desvantagem apontada.",
             "o texto usa a expressão \"o problema é que\".",
             "praticamente nenhuma; as alternativas erradas não aparecem no texto."),
        "Peça que a turma pesquise como verificar o registro de um médico no site do conselho regional de medicina.",
        "Hoje é possível consultar o registro de qualquer médico no site do Conselho Federal de Medicina.",
        recsp("101"),
        fontes("101")),
    "102": mc(
        "Charge de Caco Galhardo: uma família está largada no sofá diante de um aparelho de TV que tem a forma de uma **lata de lixo** tombada, despejando **lixo** na sala.\n\nA pergunta: que posicionamento crítico a charge assume?",
        "A TV desenhada como lata de lixo despejando sujeira sobre a família é uma metáfora visual: o que a televisão oferece é \"lixo\". A charge critica a **qualidade dos programas televisivos** oferecidos à população. Resposta **D**.",
        {"A": "A família está reunida, mas a crítica é ao conteúdo oferecido, não ao fato de a TV reunir as pessoas.",
         "B": "A família continua diante da TV; a charge não mostra desinteresse pela programação.",
         "C": "A charge critica a TV; não mostra contentamento com bens de consumo.",
         "E": "A família não demonstra intolerância; ao contrário, recebe passivamente o que a TV oferece."},
        "Com o que a TV foi desenhada? O que está saindo dela?",
        recs("102"),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Metáfora visual na charge"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Charge como crítica")],
        prof("102",
             "interpretar a metáfora visual da TV como lata de lixo.",
             "a imagem é direta e muito expressiva.",
             "A atrai quem vê apenas a família reunida, sem notar a crítica."),
        "Peça que a turma escolha um programa de TV ou de internet e discuta critérios para avaliar sua qualidade.",
        "Com o streaming e as redes sociais, o debate sobre a qualidade do conteúdo passou a incluir vídeos e plataformas digitais.",
        recsp("102"),
        fontes("102")),
    "103": mc(
        "Anúncio de pacotes de viagem: **Orlando** — \"Aéreo, 6 noites, traslados e seguro\"; **New York** — \"Aéreo, 5 noites, traslados privativos e seguro\"; **Hawaii 4 Ilhas** — \"11 noites com café [...], colar de flores, passeios, traslados e seguro\", com o selo \"**CONSULTE AÉREO**\".\n\nA pergunta: qual o objetivo do trecho \"Consulte aéreo\"?",
        "Os pacotes de Orlando e New York citam \"Aéreo\" entre os itens incluídos. O do Havaí **não cita** a passagem aérea na lista e traz o aviso \"Consulte aéreo\". O trecho serve para **alertar que as passagens aéreas não estão incluídas** nesse roteiro. Resposta **C**.",
        {"A": "O anúncio não fala em variação de preço por data.",
         "B": "O aviso não incentiva o turista a pesquisar sozinho; informa que o aéreo deve ser consultado à parte.",
         "D": "O anúncio não diz que os turistas só devem comprar pacotes com passagem.",
         "E": "O anúncio não recomenda outra companhia aérea."},
        "Compare a lista de itens do Havaí com a de Orlando e New York. O que falta?",
        recs("103"),
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Informação em anúncio de viagem"),
         cl(POR, TXT, ESFERAS, "Leitura de texto publicitário")],
        prof("103",
             "identificar a função do aviso \"Consulte aéreo\" comparando os pacotes.",
             "a comparação entre os três pacotes revela a diferença.",
             "o aluno precisa comparar as três listas, e não ler só o pacote do Havaí."),
        "Peça que a turma analise anúncios reais de pacotes de viagem e identifique o que está e o que não está incluído.",
        "O Código de Defesa do Consumidor exige que a publicidade informe com clareza o que está incluído no preço.",
        recsp("103"),
        fontes("103")),
    "104": mc(
        "Texto \"**Seu nome define seu destino**\": James Bruning (Universidade de Ohio) diz que \"o nome pode ter uma **força determinante** sobre o seu destino\", pela expectativa que cria nos outros. Francisco Martins (UnB, autor do livro *Nome próprio*) diz que o nome marca a identidade, \"**mas não dá para dizer que ele conduz a um destino específico**. É você quem constrói a sua identidade [...]. Então, ele **pesa, mas não é decisivo**.\"\n\nA pergunta: onde está a relativização do valor dado ao nome próprio?",
        "Bruning defende que o nome tem força determinante. Martins **relativiza** essa ideia: o nome pesa, mas **não é decisivo**, porque a pessoa constrói sua identidade. A relativização está na **tese do autor do livro *Nome próprio***, Francisco Martins. Resposta **B**.",
        {"A": "Bruning defende a força determinante do nome; não a relativiza.",
         "C": "Os dois professores não refutam juntos uma mesma ideia; têm posições diferentes.",
         "D": "Martins não endossa Bruning; ele relativiza a posição dele.",
         "E": "Martins não confirma a hipótese de Bruning; diz que o nome não é decisivo."},
        "Qual dos dois especialistas diz \"pesa, mas não é decisivo\"?",
        recs("104"),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Opiniões de especialistas"),
         cl(POR, "Estudo dos aspectos linguísticos em diferentes textos", "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)", "Relativização com \"mas\"")],
        prof("104",
             "identificar qual especialista relativiza o poder do nome.",
             "a frase \"pesa, mas não é decisivo\" resume a relativização.",
             "D e E misturam os dois especialistas e exigem atenção a quem diz o quê."),
        "Peça que a turma pesquise a origem e o significado do próprio nome e discuta se ele influencia sua vida.",
        "Desde 2022, uma lei permite que maiores de 18 anos mudem o prenome no cartório sem precisar de processo judicial.",
        recsp("104"),
        fontes("104")),
    "105": mc(
        "Letra de \"Antiga viola\" (Tonico e Tinoco): \"A minha antiga viola / Feita de pau de **pinhero** / É minha eterna lembrança / Do meu tempo de **violero**\"; \"O recortado e catira / **Faiz lembrá** dos mutirão / O xote **alembro** as gaúchas\"; \"**As moda** de viola é triste / **Faiz chorá** quem tem paixão\"; \"Hoje só canto a saudade / Do folclore **brasilero**\".\n\nA pergunta: o que caracteriza linguisticamente a identidade sertaneja na letra?",
        "A letra reproduz o jeito de falar do homem do interior: \"pinhero\", \"violero\", \"faiz\", \"lembrá\", \"alembro\", \"as moda\", \"brasilero\". São **escolhas lexicais** (de vocabulário e pronúncia) que **caracterizam a fala coloquial** sertaneja. Resposta **C**.",
        {"A": "Os adjetivos (antiga, eterna, triste) não são o que marca a identidade sertaneja na letra.",
         "B": "A letra não trata da destruição da natureza.",
         "D": "A letra tem saudade e lembranças, mas a pergunta é sobre a marca linguística da identidade.",
         "E": "O pronome \"você\" aparece uma vez e não caracteriza a identidade sertaneja."},
        "Como está escrita a palavra \"pinheiro\" na letra? E \"faz lembrar\"? Por que foram escritas assim?",
        recs("105"),
        [cl(POR, ALP, CTX, "Variedade linguística sertaneja"),
         cl(ARTES, ART, "Música", "Música caipira e identidade cultural")],
        prof("105",
             "reconhecer as marcas da fala coloquial sertaneja na letra.",
             "as grafias diferentes da norma-padrão chamam a atenção.",
             "D atrai porque a letra é saudosa; o aluno precisa focar no aspecto linguístico."),
        "Peça que a turma reescreva uma estrofe na norma-padrão e discuta o que se perde da identidade da canção.",
        "A música caipira de raiz, com a viola, continua presente em festivais e em programas de rádio e TV dedicados à cultura do interior.",
        recsp("105"),
        fontes("105")),
}

salvar(PROVA, F)

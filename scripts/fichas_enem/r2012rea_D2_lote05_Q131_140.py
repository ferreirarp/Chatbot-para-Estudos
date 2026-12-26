#!/usr/bin/env python3
"""ENEM 2012, 2ª aplicação, 2º dia (caderno 6): fichas das questões 131 a 140 (fim de Linguagens e início de
Matemática)."""
from base import cl, mc, salvar
from r2012rea_D2_comum import MAT, POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (finais da lista docs/status/listas/descomplica_2012rea_D2.txt).
# Nas 10, a frase "A resposta correta da questão N do segundo dia do Enem 2012 Segunda Aplicação (caderno cinza) é a
# alternativa X" traz o número da questão e a letra do gabarito oficial (E C D A C C C C B C).
# Q133: o banco perdeu o negrito do texto; a página do Descomplica mostra em negrito "Nelson Leirner", "iconoclasta" e
# "pelo artista" (registrado em docs/status/problemas-front-back.md, seção Back).
registrar("131", "segundo-dia/rua-bem-sei-que-muitas-vezes-o-unico-remedio-e-adiar-tudo-e-adiar-sede-fome-viagem/")
registrar("132", "segundo-dia/todo-bom-escritor-tem-o-seu-instante-de-graca-possui-sua-obra-prima-aquela-que-congrega-numa/")
registrar("133", "segundo-dia/nao-ha-crencas-que-nelson-leirner-nao-destrua-dinheiro-religiao-esporte-fe-na-arte/")
registrar("134", "segundo-dia/o-bonde-abre-viagem-no-banco-ninguem-estou-stou-sem-depois-sobe-um-homem-no-banco-sentou/")
registrar("135", "segundo-dia/pessoas-e-sociedades-pessoa-no-seu-conceito-juridico-e-todo-ente-capaz-de-direitos/")
registrar("136", "segundo-dia/tabela-seguinte-apresenta-media-em-kg-de-residuos-domiciliares-produzidos-anualmente/")
registrar("137", "segundo-dia/cinco-times-de-futebol-b-c-d-e-e-ocuparam-primeiras-colocacoes-em-um-campeonato-realizado/")
registrar("138", "segundo-dia/fi-gura-apresenta-efi-ciencia-vida-util-mil-horas-e-o-preco-medio-r-dos-modelos/")
registrar("139", "segundo-dia/o-consumo-de-energia-eletrica-nos-ultimos-meses-na-casa-de-uma-familia-e-mostrado-nas-seguintes/")
registrar("140", "segundo-dia/noz-e-uma-especiaria-muito-apreciada-nas-festas-de-fim-de-ano-uma-pesquisa-de-precos-feita/")

ARTES = "Artes"
PRT = "Produção e recepção de textos artísticos"
LIT = "Estudo do texto literário"
PROC = "produção literária e processo social"
RUPT = "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira"
LOCAL = "relações entre a dialética cosmopolitismo/localismo e a produção literária nacional"
ASSOC = ("associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros "
         "(épico/narrativo, lírico e dramático) e formas diversas")
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
COESAO = ("uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos "
          "textos ou à construção da micro estrutura do texto")
FUN = "Funções da linguagem e comunicação (complemento)"

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
RAZ = "razões e proporções"
ESC = "grandezas, unidades de medida e escalas"
DADOS = "representação e análise de dados"
MEDIAS = "medidas de tendência central (médias, moda e mediana)"

F = {
    "131": mc(
        "Poema \"A rua\", de Cassiano Ricardo. O eu lírico reconhece que, muitas vezes, \"o único remédio / É adiar tudo\": a sede, a fome, a viagem, o pedido de emprego, \"ou a própria alegria\". Diz que a esperança é \"uma forma / De contínuo adiamento\", mas que \"espera significa luta e não, apenas, / Esperança sentada\". E termina: a esperança \"Nunca é a forma burguesa, sentada e tranquila da espera. / Nunca é figura de mulher / Do quadro antigo. / Sentada, dando milho aos pombos.\"\n\nA pergunta: o poema, do Modernismo brasileiro, metaforiza a crença do eu lírico numa relação entre o homem e seu tempo marcada por quê?",
        "O poema começa pelo adiamento: num tempo em que tudo precisa esperar, a esperança parece só uma \"sala de espera\". Mas o eu lírico corrige essa ideia: esperar \"significa luta\", e não \"esperança sentada\" nem \"abdicação diante da vida\". A imagem final, a mulher do quadro antigo dando milho aos pombos, é o que a esperança **não** é. O poema mostra **uma atitude de perseverança e coragem no contexto de estagnação histórica e social**. Resposta **E**.",
        {"A": "O eu lírico recusa a resignação: para ele, esperar \"significa luta\".",
         "B": "O poema não liga a esperança ao sofrimento do povo brasileiro; fala de uma atitude diante da vida.",
         "C": "É o contrário: o poema rejeita a esperança passiva, \"sentada e tranquila\".",
         "D": "A \"sala de espera\" aparece, mas o eu lírico diz que esperar não é ficar parado; não há inércia nem melancolia."},
        "Leia os versos \"espera significa luta e não, apenas, / Esperança sentada\". A esperança do poema é parada ou ativa?",
        recs("131"),
        [cl(POR, LIT, PROC, "Cassiano Ricardo: esperança e luta"),
         cl(POR, LIT, RUPT, "Poesia modernista e reflexão social")],
        prof("131",
             "reconhecer que o poema defende uma esperança ativa, de luta, num tempo de adiamentos.",
             "o próprio poema explica o que a esperança é (\"luta\") e o que não é (\"sentada\").",
             "o começo do poema fala de adiar tudo, o que pode levar a A e D; o aluno precisa ler até a virada (\"Mas sei também\").",
             "A H15 pede estabelecer relações entre o texto literário e o momento de sua produção, situando aspectos do contexto histórico, social e político; aqui o passo decisivo é ligar a imagem do adiamento a um tempo de estagnação e ver que o eu lírico responde a ele com luta."),
        "Peça que os alunos desenhem as duas imagens de esperança do poema (a \"sentada\" e a \"de luta\") e escrevam, abaixo de cada uma, os versos que a descrevem.",
        "Cassiano Ricardo participou, nos anos 1920, do grupo Verde-Amarelo, uma das correntes do Modernismo brasileiro.",
        recsp("131"),
        fontes("131")),
    "132": mc(
        "Trecho de \"O teatro brasileiro moderno\", do crítico Décio de Almeida Prado, sobre \"O pagador de promessas\", de Dias Gomes. Zé-do-Burro é um \"herói ideal, por unir o máximo de caráter ao mínimo de inteligência, naquela zona fronteiriça entre o idiota e o santo\". O enredo espalha \"a malícia e a maldade\" de Salvador, \"mitificada pela música popular e pela literatura\", com personagens como Bonitão, Dedé Cospe-Rima e Manuelzinho Sua Mãe. O colorido do quadro contrasta com a ação, que vai em linha reta até a entrada \"trágica e triunfal\" de Zé-do-Burro na igreja, sobre a cruz, \"como um crucifixado\".\n\nA pergunta: com base nas ideias do crítico, o que uma boa obra teatral deve fazer?",
        "O crítico elogia duas coisas ao mesmo tempo. De um lado, a cor local: a Salvador da música popular, com seus tipos (o explorador de mulheres, o poeta popular, o capoeirista). De outro, elementos que qualquer público reconhece: um herói entre o idiota e o santo, uma ação simples que termina em tragédia, a imagem de Cristo crucificado. Para ele, a obra-prima junta as duas coisas: deve **dialogar a tradição local com elementos universais**. Resposta **C**.",
        {"A": "A cultura local está na peça, mas o crítico não a põe como base de tudo; ele destaca o contraste dela com a ação e o herói, que são universais.",
         "B": "O crítico não fala de opressão por uma forma religiosa; Zé-do-Burro quer cumprir uma promessa.",
         "D": "O crítico elogia a ação \"numa linha reta\", que é uma estrutura clássica; não fala em ruptura.",
         "E": "O final é \"trágico e triunfal\", mas o crítico não diz que a boa obra deve ser pessimista."},
        "Faça duas listas com o que o crítico elogia: o que é da Bahia e o que poderia estar numa peça de qualquer lugar. A resposta junta as duas.",
        recs("132"),
        [cl(ARTES, PRT, "Teatro", "Dias Gomes e \"O pagador de promessas\""),
         cl(POR, LIT, LOCAL, "Local e universal no teatro brasileiro")],
        prof("132",
             "reconhecer que, para o crítico, a boa obra une a cor local a elementos universais.",
             "o texto separa com clareza o \"colorido do quadro\" (Salvador) e a \"simplicidade da ação\" com o herói.",
             "A é atraente porque a cultura local tem muito espaço no texto; o aluno precisa notar que o crítico elogia o contraste, e não só o local.",
             "A H14 pede reconhecer o valor da diversidade artística e das inter-relações de elementos que se apresentam nas manifestações de vários grupos sociais e étnicos; aqui o passo decisivo é ver como a peça articula a cultura popular baiana com temas universais."),
        "Mostre uma cena do filme \"O pagador de promessas\" e peça que os alunos apontem o que é típico da Bahia e o que poderia acontecer em qualquer lugar do mundo.",
        "O filme \"O pagador de promessas\", de Anselmo Duarte, ganhou a Palma de Ouro no Festival de Cannes em 1962.",
        recsp("132"),
        fontes("132")),
    "133": mc(
        "Trecho de artigo da revista Bravo (2011): \"Não há crenças que **Nelson Leirner** não destrua. Do dinheiro à religião, do esporte à fé na arte, nada resiste ao deboche desse **iconoclasta**. O principal mérito da retrospectiva aberta em setembro na Galeria do SESI-SP é justamente demonstrar que as provocações arquitetadas durante as últimas cinco décadas **pelo artista** quase octogenário continuam vigorosas.\" (Os termos em negrito são os destacados na prova.)\n\nO enunciado lembra que o tema se desenvolve pelo encadeamento de palavras no texto. A pergunta: o que fazem os termos em negrito?",
        "Os três termos falam da mesma pessoa. \"Nelson Leirner\" apresenta o tema; \"desse iconoclasta\" retoma o artista e acrescenta uma característica (alguém que destrói crenças e imagens); \"pelo artista\" retoma de novo e diz qual é a sua atividade. Cada nova forma mantém o assunto e acrescenta informação, fazendo o texto avançar: os termos **garantem a progressão temática do texto pelo uso de formas nominais diferentes**. Resposta **D**.",
        {"A": "Os termos evitam a repetição, mas não são sinônimos de \"Nelson Leirner\": cada um acrescenta uma informação nova sobre ele.",
         "B": "Os três termos se referem ao mesmo artista, e não a outros artistas.",
         "C": "Só \"iconoclasta\" fala da personalidade do artista; os termos não relacionam personalidade e obra.",
         "E": "Os termos retomam o mesmo referente; não introduzem assunto novo nem mudam a direção do texto."},
        "Os três termos falam de pessoas diferentes ou da mesma pessoa? O que cada um acrescenta sobre ela?",
        recs("133"),
        [cl(POR, ARG, "organização e progressão textual", "Progressão temática"),
         cl(POR, ALP, COESAO, "Coesão referencial por formas nominais")],
        prof("133",
             "reconhecer que as formas nominais retomam o mesmo referente e fazem o tema avançar.",
             "os três termos estão destacados e se referem claramente a Nelson Leirner.",
             "A é muito atraente, porque os termos de fato evitam a repetição; o aluno precisa ver que \"iconoclasta\" e \"o artista\" não são sinônimos de um nome próprio, e sim formas que acrescentam informação.",
             "A H18 pede identificar os elementos que concorrem para a progressão temática e para a organização e estruturação de textos de diferentes gêneros e tipos; aqui o passo decisivo é perceber que cada retomada mantém o referente e acrescenta um atributo."),
        "Peça que os alunos escrevam um parágrafo sobre um artista ou atleta de que gostam, retomando o nome dele duas vezes com expressões diferentes que digam algo novo sobre a pessoa.",
        "A palavra \"iconoclasta\" vem do grego e quer dizer \"quebrador de imagens\"; hoje é usada para quem ataca crenças e tradições.",
        recsp("133"),
        fontes("133")),
    "134": mc(
        "Poema de Mário de Andrade: \"O bonde abre a viagem, / No banco ninguém, / Estou só, stou sem. // Depois sobe um homem, / No banco sentou, / Companheiro vou. // O bonde está cheio, / De novo porém / Não sou mais ninguém.\"\n\nO enunciado lembra que, no texto literário, forma e conteúdo se relacionam. A pergunta: qual é a correlação entre um recurso formal e um aspecto da significação do poema?",
        "Cada estrofe é feita de orações curtas, uma depois da outra, ligadas sem conectivos de subordinação: o bonde abre a viagem, ninguém no banco, estou só; sobe um homem, sentou, vou acompanhado; o bonde enche, não sou mais ninguém. Essa sucessão acompanha as cenas da viagem e o que o eu lírico sente em cada uma (solidão, companhia, de novo solidão, agora no meio da multidão). É **a sucessão de orações coordenadas, que remete à sucessão de cenas e emoções sentidas pelo eu lírico ao longo da viagem**. Resposta **A**.",
        {"B": "Os verbos não são omitidos: há verbo em quase todos os versos (abre, estou, sobe, sentou, vou, está, sou).",
         "C": "Os versos são curtos, mas o poema não marca no ritmo as paradas do bonde; o que muda de uma estrofe para outra é o sentimento do eu lírico.",
         "D": "Há sons nasais (\"ninguém\", \"sem\", \"porém\"), mas a tristeza não dura a viagem toda: na segunda estrofe o eu lírico tem companhia.",
         "E": "O poema tem rimas: \"ninguém\", \"sem\", \"porém\" e \"ninguém\"; \"sentou\" e \"vou\"."},
        "Resuma cada estrofe em uma frase: o que acontece no bonde e como o eu lírico se sente?",
        recs("134"),
        [cl(POR, LIT, ASSOC, "Forma e sentido no poema"),
         cl(POR, LIT, REPR, "Mário de Andrade: o eu lírico na cidade")],
        prof("134",
             "relacionar a sucessão de orações coordenadas às cenas e emoções da viagem.",
             "as três estrofes têm a mesma estrutura e mostram três momentos da viagem.",
             "C e D partem de traços reais do poema (versos curtos, sons nasais) e pedem que o aluno verifique se a relação com o sentido proposta se sustenta; E exige notar as rimas.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é ligar um procedimento formal (as orações coordenadas em sequência) ao sentido do poema (os momentos da viagem)."),
        "Peça que os alunos escrevam um poema curto em três estrofes sobre uma viagem de ônibus ou metrô, mostrando em cada estrofe um momento e um sentimento.",
        "No Rio de Janeiro, o bonde de Santa Teresa ainda circula e é uma atração turística da cidade.",
        recsp("134"),
        fontes("134")),
    "135": mc(
        "Texto I: trecho de um artigo de Antonio S. Poloni que define pessoa física (todo ser humano, cuja personalidade começa com o nascimento) e pessoa jurídica (sociedade, associação ou instituição registrada, com existência legal própria, distinta da dos seus membros). Texto II: cartum. Um homem de terno e gravata diz: \"Eu sou advogado, logo eu sou uma pessoa jurídica!\". Um homem musculoso, de camiseta regata e short, responde: \"Eu sou atleta. Logo eu sou uma pessoa física!\".\n\nA pergunta: considerando sua função social, por que o cartum faz uma paródia do artigo?",
        "No artigo, \"física\" quer dizer natural, ser humano, e \"jurídica\" quer dizer criada pela lei. No cartum, cada personagem toma a palavra em outro sentido: o advogado acha que é \"jurídica\" porque trabalha com o Direito; o atleta acha que é \"física\" porque cuida do corpo, como na educação física. O humor vem dessa troca de sentido: o cartum **subverte o conceito de pessoa física com uma escolha lexical equivocada**. Resposta **C**.",
        {"A": "O cartum não explica o conceito; ele usa as palavras num sentido errado para fazer humor.",
         "B": "O cartum mostra duas profissões, mas não compara pessoa física e jurídica; os dois personagens são pessoas físicas.",
         "D": "O cartum não acrescenta conhecimento jurídico; ele brinca com o sentido das palavras.",
         "E": "O cartum não completa as definições do artigo; ele as desvia de propósito."},
        "Pelo artigo, o advogado é pessoa física ou jurídica? E por que ele acha que é \"jurídica\"?",
        recs("135"),
        [cl(POR, FUN, "Intertextualidade", "Paródia: do artigo ao cartum"),
         cl(POR, ALP, CONTEXTO, "Seleção lexical e humor")],
        prof("135",
             "reconhecer que o cartum faz humor ao usar \"física\" e \"jurídica\" fora do sentido do texto jurídico.",
             "o artigo explica com clareza os dois conceitos, e o cartum é curto.",
             "B descreve o que se vê no desenho (duas profissões) e pode atrair; o aluno precisa perceber que a graça está no sentido equivocado das palavras.",
             "A H4 pede reconhecer posições críticas aos usos sociais que são feitos das linguagens e dos sistemas de comunicação e informação; aqui o passo decisivo é ver no cartum um comentário bem-humorado sobre o uso das palavras técnicas do Direito."),
        "Peça que os alunos procurem outras palavras que têm um sentido técnico e um sentido comum (como \"crédito\", \"carga\", \"física\") e criem uma fala de cartum com o mal-entendido.",
        "No Código Civil em vigor, de 2002, a regra de que a personalidade começa com o nascimento está no artigo 2º; o artigo 4º citado no texto é do código anterior, de 1916.",
        recsp("135"),
        fontes("135")),
    "136": mc(
        "A tabela mostra a média de resíduos domiciliares produzidos por habitante, por ano, em um país:\n\n| Ano | kg |\n|---|---|\n| 1995 | 460 |\n| 2000 | 500 |\n| 2005 | 540 |\n\nA pergunta: se a produção continuar aumentando no mesmo padrão, qual será a previsão, em kg por habitante, para 2020?\n\nA) 610\nB) 640\nC) 660\nD) 700\nE) 710",
        "A cada 5 anos, a produção aumenta **40 kg** (460 → 500 → 540). Basta continuar o padrão:\n\n- 2010: 540 + 40 = 580\n- 2015: 580 + 40 = 620\n- 2020: 620 + 40 = **660**\n\nOu, de uma vez: de 2005 a 2020 são 15 anos, ou 3 períodos de 5 anos; 540 + 3 × 40 = **660**. Resposta **C**.",
        {"A": "Fica abaixo do valor de 2015 (620 kg); não segue o aumento de 40 kg a cada 5 anos.",
         "B": "Fica entre 2015 (620 kg) e 2020; somaria só 100 kg aos 540 de 2005, menos que os três aumentos de 40 kg.",
         "D": "É o valor de 2025 (540 + 4 × 40); conta um período de 5 anos a mais.",
         "E": "Passa até do valor de 2025; não segue o padrão da tabela."},
        "Quanto a produção aumenta de uma linha para a outra da tabela? Quantos períodos de 5 anos há entre 2005 e 2020?",
        recs("136"),
        [cl(MAT, EST, DADOS, "Leitura de tabela e previsão"),
         cl(MAT, NUM, "sequências e progressões", "Progressão aritmética")],
        prof("136",
             "usar o padrão de crescimento da tabela para prever um valor futuro.",
             "o aumento é sempre o mesmo (40 kg) e os anos vão de 5 em 5.",
             "o aluno erra se contar mal os períodos de 5 anos entre 2005 e 2020 (D tem um a mais).",
             "A H24 pede utilizar informações expressas em gráficos ou tabelas para fazer inferências; aqui o passo decisivo é reconhecer o aumento constante e prolongá-lo até 2020."),
        "Peça que os alunos marquem os pontos da tabela num gráfico, liguem-nos com uma reta e prolonguem a reta até 2020 para conferir a previsão.",
        "O Brasil tem, desde 2010, a Política Nacional de Resíduos Sólidos (Lei 12.305), que trata da coleta, da reciclagem e do destino do lixo.",
        recsp("136"),
        fontes("136")),
    "137": mc(
        "Cinco times (A, B, C, D e E) ocuparam as cinco primeiras colocações de um campeonato. Sabe-se que:\n\n- o time A ficou à frente do time C;\n- o time C ficou imediatamente à frente do time E;\n- o time B não ficou entre os 3 últimos;\n- o time D ficou à frente do time A.\n\nA pergunta: quais foram os dois times mais bem classificados?\n\nA) A e B\nB) A e C\nC) B e D\nD) B e E\nE) C e D",
        "Junte as informações sobre D, A, C e E: D está à frente de A, A à frente de C, e C logo à frente de E. A ordem entre eles é **D, A, C, E**.\n\nO time B não está entre os 3 últimos, então está em 1º ou 2º lugar. Há duas possibilidades:\n\n- B, D, A, C, E\n- D, B, A, C, E\n\nNas duas, os dois primeiros são **B e D**. Resposta **C**.",
        {"A": "A tem D à sua frente e B também está nos dois primeiros, então A fica em 3º.",
         "B": "A fica em 3º, e C está atrás de A.",
         "D": "E está atrás de C, de A e de D; fica em último.",
         "E": "C está atrás de A, que já está atrás de D; C fica em 4º."},
        "Escreva em fila os times D, A, C e E, seguindo as pistas. Depois veja onde B pode entrar.",
        recs("137"),
        [cl(MAT, NUM, "desigualdades", "Relações de ordem na classificação"),
         cl(MAT, NUM, "princípios de contagem", "Organização dos casos possíveis")],
        prof("137",
             "organizar as pistas para descobrir os dois primeiros colocados.",
             "três pistas formam uma fila direta (D, A, C, E).",
             "o aluno pode achar que precisa saber a ordem exata de todos; basta ver que, nos dois casos possíveis, os dois primeiros são os mesmos.",
             "A H2 pede identificar padrões numéricos ou princípios de contagem; aqui o passo decisivo é organizar as condições em sequência e examinar os casos possíveis para B."),
        "Escreva as letras dos times em cartões e peça que os alunos, em duplas, montem a fila seguindo as pistas uma de cada vez.",
        "Desde 2003, o Campeonato Brasileiro de futebol é disputado em pontos corridos: fica com o título quem soma mais pontos ao longo do campeonato.",
        recsp("137"),
        fontes("137")),
    "138": mc(
        "A figura mostra os modelos de lâmpada mais usados em residências:\n\n| Modelo | Eficiência (lúmens por watt) | Vida útil (mil horas) | Preço médio (R$) |\n|---|---|---|---|\n| Incandescente | 12 | 1 | 3 |\n| Halógena | 20 | 4 | 10 |\n| Fluorescente | 80 | 8 | 6 |\n| Fluorescente compacta | 60 | 6 | 13 |\n| LED | 80 | 40 | 130 |\n\nO enunciado diz que, para dois ambientes terem a mesma eficiência, devem ter a mesma quantidade de lúmens por watt, independentemente da quantidade de lâmpadas, e que a relação custo/benefício é a razão entre o preço médio e a vida útil. Augusto quer uma eficiência de exatamente **240 lúmens por watt** em um ambiente.\n\nA pergunta: qual modelo atende Augusto com a menor relação custo/benefício?\n\nA) LED\nB) halógena\nC) fluorescente\nD) incandescente\nE) fluorescente compacta",
        "Nenhum modelo tem 240 lúmens por watt sozinho, então a questão soma a eficiência das lâmpadas usadas. 240 é múltiplo das cinco eficiências: 20 incandescentes (20 × 12), 12 halógenas (12 × 20), 3 fluorescentes (3 × 80), 4 compactas (4 × 60) ou 3 LEDs (3 × 80). Todos os modelos atendem; decide a relação custo/benefício (preço ÷ vida útil):\n\n- Incandescente: 3 ÷ 1 = 3\n- Halógena: 10 ÷ 4 = 2,5\n- Fluorescente: 6 ÷ 8 = **0,75**\n- Fluorescente compacta: 13 ÷ 6 ≈ 2,17\n- LED: 130 ÷ 40 = 3,25\n\nA menor relação é a da **fluorescente**. Resposta **C**.",
        {"A": "O LED tem a maior relação: 130 ÷ 40 = 3,25.",
         "B": "A halógena tem relação 10 ÷ 4 = 2,5, maior que a da fluorescente.",
         "D": "A incandescente é a mais barata, mas dura só mil horas: 3 ÷ 1 = 3.",
         "E": "A compacta tem relação 13 ÷ 6 ≈ 2,17, maior que a da fluorescente."},
        "Calcule, para cada lâmpada, o preço dividido pela vida útil. Qual dá o menor número?",
        recs("138"),
        [cl(MAT, NUM, RAZ, "Relação custo/benefício como razão"),
         cl(MAT, NUM, "divisibilidade", "240 como múltiplo das eficiências")],
        prof("138",
             "calcular a razão entre preço e vida útil de cada modelo e escolher a menor.",
             "a razão custo/benefício é definida no enunciado, e as contas são simples.",
             "a condição da eficiência é confusa: o enunciado diz que ela não depende da quantidade de lâmpadas, mas pede 240 lúmens por watt, que nenhum modelo tem sozinho. Como 240 é múltiplo das cinco eficiências, a condição não elimina nenhum modelo, e o aluno pode perder tempo com ela. D atrai pelo menor preço.",
             "A H18 pede avaliar propostas de intervenção na realidade envolvendo variação de grandezas; aqui o passo decisivo é comparar os modelos pela razão entre preço e vida útil, e não só pelo preço."),
        "Peça que os alunos pesquisem o preço e a vida útil das lâmpadas vendidas hoje num mercado perto de casa e calculem a relação custo/benefício de cada uma.",
        "No Brasil, a venda de lâmpadas incandescentes comuns foi proibida aos poucos, por potência, até 2016.",
        recsp("138"),
        fontes("138")),
    "139": mc(
        "As tabelas mostram o consumo de energia elétrica, em kWh, na casa de uma família:\n\n| Mês | set./2011 | out./2011 | nov./2011 | dez./2011 | jan./2012 | fev./2012 |\n|---|---|---|---|---|---|---|\n| Consumo (kWh) | 292 | 284 | 301 | 292 | 281 | 242 |\n\nA pergunta: qual é a média do consumo mensal de setembro de 2011 a fevereiro de 2012?\n\nA) 280\nB) 282\nC) 284\nD) 288\nE) 292",
        "A média é a soma dos consumos dividida pelo número de meses:\n\n292 + 284 + 301 + 292 + 281 + 242 = **1 692**\n\n1 692 ÷ 6 = **282**. Resposta **B**.",
        {"A": "Fica abaixo da média: 6 × 280 = 1 680, e a soma dos seis meses é 1 692.",
         "C": "É o consumo de outubro, e não a média.",
         "D": "É a mediana (a média dos dois valores do meio, 284 e 292, com os dados em ordem), e não a média.",
         "E": "É a moda (o valor que aparece duas vezes, em setembro e dezembro), e não a média."},
        "Some os seis consumos. Depois divida pelo número de meses.",
        recs("139"),
        [cl(MAT, EST, MEDIAS, "Média aritmética"),
         cl(MAT, EST, DADOS, "Leitura de tabelas")],
        prof("139",
             "calcular a média aritmética de seis valores de uma tabela.",
             "os dados estão todos na tabela e a conta é direta.",
             "a moda (E) e a mediana (D) estão entre as alternativas; o aluno que confunde as três medidas pode errar. Os dados estão em duas tabelas, e é preciso usar as duas.",
             "A H27 pede calcular medidas de tendência central ou de dispersão de um conjunto de dados expressos em uma tabela de frequências de dados agrupados (não em classes) ou em gráficos; aqui o passo decisivo é somar os seis valores das duas tabelas e dividir por 6."),
        "Peça que os alunos tragam contas de luz de casa (só os valores de consumo) e calculem a média, a moda e a mediana dos últimos meses.",
        "Desde 2015, a conta de luz no Brasil tem bandeiras tarifárias (verde, amarela e vermelha), que indicam quando a energia está mais cara.",
        recsp("139"),
        fontes("139")),
    "140": mc(
        "Uma pesquisa de preços de nozes em três supermercados encontrou:\n\n- Supermercado A: a granel, R$ 24,00 o quilograma.\n- Supermercado B: embalagens de 250 gramas a R$ 3,00.\n- Supermercado C: a granel, R$ 1,50 cada 100 gramas.\n\nA pergunta: qual é a sequência dos supermercados, em ordem crescente do valor da noz?\n\nA) A, B, C\nB) B, A, C\nC) B, C, A\nD) C, A, B\nE) C, B, A",
        "Para comparar, calcule o preço de **1 kg** (1 000 g) em cada supermercado:\n\n- A: R$ 24,00 por kg.\n- B: 1 000 g são 4 embalagens de 250 g; 4 × 3,00 = **R$ 12,00** por kg.\n- C: 1 000 g são 10 vezes 100 g; 10 × 1,50 = **R$ 15,00** por kg.\n\nEm ordem crescente: B (12), C (15), A (24). Resposta **C**.",
        {"A": "É a ordem em que os supermercados aparecem no texto, e não a dos preços.",
         "B": "B é o mais barato, mas A (R$ 24 o kg) é o mais caro, e não o segundo.",
         "D": "C (R$ 15 o kg) é mais caro que B (R$ 12 o kg).",
         "E": "Resulta de comparar os preços sem converter para a mesma quantidade: R$ 1,50, R$ 3,00 e R$ 24,00."},
        "Quanto custa 1 kg de nozes em cada supermercado? Quantas embalagens de 250 g formam 1 kg?",
        recs("140"),
        [cl(MAT, NUM, RAZ, "Preço por quilograma"),
         cl(MAT, GEO, ESC, "Conversão de gramas em quilogramas")],
        prof("140",
             "comparar preços colocando todos na mesma unidade (preço por quilograma).",
             "as quantidades (250 g e 100 g) cabem um número exato de vezes em 1 kg.",
             "E atrai quem compara os preços como aparecem, sem converter para a mesma quantidade.",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos; aqui o passo decisivo é calcular o preço de 1 kg em cada supermercado antes de comparar."),
        "Peça que os alunos tragam fotos de etiquetas de um mesmo produto em embalagens de tamanhos diferentes e calculem o preço por quilo de cada uma.",
        "Nos últimos anos, com a inflação, ficou conhecida a \"reduflação\": a embalagem diminui e o preço continua o mesmo, o que encarece o produto por quilo.",
        recsp("140"),
        fontes("140")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

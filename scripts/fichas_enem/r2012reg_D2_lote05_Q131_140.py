#!/usr/bin/env python3
"""ENEM 2012, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 131 a 140 (fim de Linguagens e início
de Matemática)."""
from base import cl, mc, salvar
from r2012reg_D2_comum import MAT, POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (endereços da lista docs/status/listas/descomplica_2012_D2.txt).
# Em todas as 10, a frase "A resposta correta da questão N do segundo dia do Enem 2012 ... é a alternativa X"
# traz o número certo da questão e a letra do gabarito oficial.
registrar("131", "com-contornos-assimetricos-riqueza-de-detalhes-nas-vestes-e-nas-feicoes-escultura-barroca/")
registrar("132", "lugar-de-mulher-tambem-e-na-oficina-pelo-menos-nas-oficinas-dos-cursos-da-area-automotiva-fornecido/")
registrar("133", "publicidade-de-uma-forma-geral-alia-elementos-verbais-e-imageticos-na-constituicao-de-seus-texto/")
registrar("134", "aquele-bebado-juro-nunca-mais-beber-e-fez-o-sinal-da-cruz-com-os-indicadores-acrescentou/")
registrar("135", "o-trovador-sentimentos-em-mim-asperamente-dos-homens-das-primeiras-eras/")
registrar("136", "o-esporte-de-alta-competicao-da-atualidade-produziu-uma-questao-ainda-sem-resposta-qual-e-o-limite/")
registrar("137", "o-losango-representado-na-figura-1-foi-formado-pela-uniao-dos-centros-das-quatro-circunferencias/")
registrar("138", "jose-carlos-e-paulo-devem-transportar-em-suas-bicicletas-uma-certa-quantidade-de-laranjas/")
registrar("139", "em-um-blog-de-variedades-musicas-mantras-e-informacoes-diversas-foram-postados-contos/")
registrar("140", "arthur-deseja-comprar-um-terreno-de-cleber-que-lhe-oferece-seguintes-possibilidades-de-pagamento/")

ARTES = "Artes"
PRT = "Produção e recepção de textos artísticos"
LIT = "Estudo do texto literário"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"
FORM = "processos de formação literária e de formação nacional"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
FUN = "Funções da linguagem e comunicação (complemento)"
GRA = "Gramática da língua portuguesa (complemento)"

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
ESC = "grandezas, unidades de medida e escalas"
VOL = "comprimentos, áreas e volumes"
RAZ = "razões e proporções"
DADOS = "representação e análise de dados"
PROB = "noções de probabilidade"

F = {
    "131": mc(
        "Foto de um dos profetas esculpidos em pedra-sabão por Aleijadinho no adro (pátio) do Santuário do Bom Jesus de Matosinhos, em Congonhas (MG). A estátua mostra um homem barbado, de turbante, com o corpo levemente torcido, vestes cheias de dobras e um rolo de pergaminho com inscrições. Ao fundo, a fachada da igreja barroca. O enunciado diz que a escultura barroca no Brasil tem contornos assimétricos, riqueza de detalhes nas vestes e feições, e forte influência do rococó europeu.\n\nA pergunta: o que a obra de Aleijadinho, profundamente religiosa, revela?",
        "Aleijadinho seguiu o modelo europeu, mas deu a ele um **jeito próprio**. Seus profetas, figuras bíblicas, têm **rostos e traços de gente comum** da Minas Gerais do século XVIII, e não a beleza idealizada da arte europeia. A obra mostra a **personalidade** do artista ao criar uma imagem sacra com **feições populares**. Resposta **D**.",
        {"A": "As esculturas representam profetas bíblicos, e não a vida dos mineiros.",
         "B": "As obras foram encomendadas por irmandades religiosas; e \"credibilidade\" não descreve uma característica artística.",
         "C": "A escultura é cheia de detalhes, dobras e movimento; não é simples.",
         "E": "Os profetas são figuras bíblicas, e não pessoas do reinado."},
        "Observe o rosto do profeta. Ele parece um modelo de beleza ideal ou alguém que o artista poderia ter visto na rua?",
        recs("131"),
        [cl(ARTES, PRT, "Artes Visuais", "Aleijadinho e o Barroco mineiro"),
         cl(ARTES, PRT, "Conteúdos estruturantes das linguagens artísticas", "Escultura em pedra-sabão")],
        prof("131",
             "reconhecer na obra de Aleijadinho a marca pessoal de dar feições populares a figuras sagradas.",
             "a foto permite ver o rosto e os detalhes da escultura.",
             "o aluno precisa conhecer um pouco da obra de Aleijadinho; C atrai por causa da palavra \"religiosa\", mas a escultura é cheia de detalhes.",
             "A H12 pede reconhecer diferentes funções da arte, do trabalho da produção dos artistas em seus meios culturais; aqui o passo decisivo é ver como o artista adaptou o modelo europeu ao seu meio."),
        "Mostre fotos dos doze profetas de Congonhas e de uma escultura barroca europeia, e peça que os alunos comparem os rostos.",
        "O Santuário do Bom Jesus de Matosinhos, em Congonhas, é Patrimônio Mundial da Unesco desde 1985.",
        recsp("131"),
        fontes("131")),
    "132": mc(
        "Notícia do *Correio de Uberlândia* (2012): \"Lugar de mulher também é na oficina. Pelo menos nas oficinas dos cursos da área automotiva fornecidos pela Prefeitura, a presença feminina tem aumentado ano a ano.\" O texto informa que de 5 alunas em 2005 passou-se a 79, nos cursos de mecânica, eletricidade veicular, injeção eletrônica, repintura e funilaria: um crescimento de 1 480% em sete anos.\n\nA pergunta: que objetivo do texto a frase \"Lugar de mulher também é na oficina\" reforça?",
        "A frase retoma o ditado machista \"lugar de mulher é na cozinha\" e o muda com a palavra \"**também**\". Os números da notícia (de 5 para 79 alunas) mostram que **as mulheres estão ocupando espaços antes vistos como masculinos**. A frase reforça o objetivo de **mostrar que a situação das mulheres mudou** na sociedade atual. Resposta **A**.",
        {"B": "O texto é uma notícia: mostra dados sobre uma mudança, e não defende uma tese sobre a participação da mulher.",
         "C": "A frase lembra o ditado, mas o objetivo do texto não é comparar as duas frases.",
         "D": "O texto não critica a presença das mulheres; ele a mostra como algo que cresce.",
         "E": "A frase retoma o ditado para mostrar a mudança, e não para distorcer o sentido dele."},
        "Que ditado popular a frase retoma? O que a palavra \"também\" muda? E o que os números da notícia mostram?",
        recs("132"),
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Título de notícia e objetivo do texto"),
         cl(POR, FUN, "Intertextualidade", "Retomada de ditado popular")],
        prof("132",
             "inferir que a frase de abertura reforça o objetivo de mostrar a mudança na situação das mulheres.",
             "os números da notícia confirmam a ideia de mudança.",
             "B e C parecem corretas à primeira vista; o aluno precisa notar que a notícia informa uma mudança, sem defender tese nem comparar frases.",
             "A H23 pede inferir em um texto quais são os objetivos de seu produtor e quem é seu público alvo, pela análise dos procedimentos argumentativos utilizados; aqui o passo decisivo é ligar a frase de abertura aos dados que a notícia apresenta."),
        "Peça que os alunos criem títulos parecidos, retomando outros ditados (\"homem não chora\", \"futebol é coisa de menino\"), para notícias reais que mostrem mudanças.",
        "Segundo o IBGE, as mulheres são maioria entre as pessoas com ensino superior completo no Brasil.",
        recsp("132"),
        fontes("132")),
    "133": mc(
        "Cartaz publicitário de um centro comercial. No alto: \"Garanta sua sacola retornável! Sem sua ajuda o mundo é inSUSTENTÁVEL\" (a sílaba \"in\" aparece pequena e \"SUSTENTÁVEL\" em letras grandes). No centro, uma mão segura uma esfera que parece o planeta, com continentes feitos de musgo. Embaixo, a foto de uma sacola de pano e o texto: \"Até 11/03, a cada R$ 70,00 em compras, apresente seu cupom fiscal e garanta uma sacola retornável.\"\n\nA pergunta: a peça tem como tema a sustentabilidade. A que ela procura convencer o leitor?",
        "O cartaz liga o planeta à **sacola retornável**, que substitui as sacolas plásticas, e mostra que \"sem sua ajuda\" o mundo não se sustenta. Ao mesmo tempo, a sacola é ganha **a cada R$ 70,00 em compras**. A peça convence o leitor a **consumir, mas de modo responsável e ecológico**, usando a sacola retornável. Resposta **E**.",
        {"A": "O cartaz não fala de fenômenos naturais; pede uma ação concreta: usar a sacola.",
         "B": "A sacola retornável é um produto reutilizável que o cartaz quer que o leitor use.",
         "C": "O cartaz não pede que o leitor evite o consumo; a sacola é dada a quem compra.",
         "D": "O leitor não é chamado a desenvolver projetos; só a usar a sacola."},
        "Como o leitor ganha a sacola? O cartaz quer que ele compre menos ou que compre de outro jeito?",
        recs("133"),
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Publicidade e consumo responsável"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Imagem e jogo gráfico em cartaz")],
        prof("133",
             "reconhecer que a peça convence o leitor a consumir de modo responsável e ecológico.",
             "a imagem do planeta e a sacola deixam clara a ligação com o meio ambiente.",
             "C atrai porque fala em sustentabilidade, mas o cartaz incentiva compras; o aluno precisa ler a parte de baixo da peça.",
             "A H21 pede reconhecer em textos de diferentes gêneros recursos verbais e não verbais utilizados com a finalidade de criar e mudar comportamentos e hábitos; aqui o passo decisivo é juntar o texto e a imagem para identificar o hábito que a peça quer criar."),
        "Peça que os alunos analisem o jogo gráfico \"inSUSTENTÁVEL\" e criem um cartaz com outro jogo de letras para uma campanha da escola.",
        "Várias cidades brasileiras têm leis que restringem a distribuição de sacolas plásticas nos supermercados.",
        recsp("133"),
        fontes("133")),
    "134": mc(
        "Conto \"Aquele bêbado\", de Carlos Drummond de Andrade: \"— Juro nunca mais beber — e fez o sinal da cruz com os indicadores. Acrescentou: — Álcool. O mais ele achou que podia beber. Bebia paisagens, músicas de Tom Jobim, versos de Mário Quintana. Tomou um pileque de Segall. Nos fins de semana, embebedava-se de *Índia Reclinada*, de Celso Antônio. — Curou-se 100% do vício — comentavam os amigos. Só ele sabia que andava mais bêbado que um gambá. Morreu de etilismo abstrato, no meio de uma carraspana de pôr do sol no Leblon [...]\"\n\nA pergunta: por que a causa da morte do personagem tem efeito irônico?",
        "O personagem deixa de beber **álcool** (sentido literal) e passa a \"beber\" paisagens, música, poesia e pintura: o verbo ganha **sentido figurado**, de aproveitar intensamente. Por isso a morte por \"etilismo abstrato\" numa \"carraspana de pôr do sol\" é irônica: ele morre do vício, mas de um vício metafórico. Ao longo do conto, há uma **metaforização do sentido literal do verbo \"beber\"**. Resposta **A**.",
        {"B": "\"Abstrato\" se refere ao vício figurado, e não à arte abstrata.",
         "C": "A linguagem não fica cada vez mais coloquial; o efeito vem do sentido do verbo.",
         "D": "As \"coroas de ex-alcoólatras\" aparecem só no fim; não explicam a ironia.",
         "E": "Os artistas citados não são aleatórios: são o que o personagem passa a \"beber\"."},
        "O personagem jura parar de beber o quê? E o que ele passa a \"beber\" depois? É o mesmo sentido do verbo?",
        recs("134"),
        [cl(POR, LIT, REPR, "Ironia e metáfora no conto"),
         cl(POR, GRA, "Semântica e sentido das palavras", "Sentido literal e figurado de \"beber\"")],
        prof("134",
             "reconhecer que a ironia nasce da passagem do sentido literal ao figurado do verbo \"beber\".",
             "o próprio texto mostra a troca: \"Juro nunca mais beber [...] Álcool\".",
             "B atrai por causa da palavra \"abstrato\"; o aluno precisa ver que ela qualifica o vício.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é identificar o procedimento (a metáfora) que produz a ironia."),
        "Peça que os alunos escrevam um parágrafo curto com outro verbo usado no sentido figurado (\"devorar livros\", \"respirar música\") e leiam para a turma.",
        "Tom Jobim, citado no conto, é um dos criadores da bossa nova; \"Garota de Ipanema\" é uma das canções mais gravadas do mundo.",
        recsp("134"),
        fontes("134")),
    "135": mc(
        "Poema \"O trovador\", de Mário de Andrade (*Pauliceia desvairada*, 1922): \"Sentimentos em mim do asperamente / dos homens das primeiras eras... / As primaveras do sarcasmo / intermitentemente no meu coração arlequinal... / Intermitentemente... / Outras vezes é um doente, um frio / na minha alma doente como um longo som redondo... / Cantabona! Cantabona! / Dlorom... / Sou um tupi tangendo um alaúde!\"\n\nA pergunta: a identidade nacional é um tema do Modernismo. Como ela aparece no poema?",
        "O último verso junta dois mundos: o **tupi**, símbolo do indígena brasileiro, do \"primitivo\", e o **alaúde**, instrumento da tradição europeia, do \"civilizado\". O eu lírico se vê como as duas coisas ao mesmo tempo. Essa **oposição** problematiza a identidade brasileira, feita da mistura de culturas, ideia que Oswald de Andrade desenvolveria no **Manifesto Antropófago** (1928). Resposta **D**.",
        {"A": "O \"coração arlequinal\" fala de um eu dividido, de muitas cores; não é uma referência ao carnaval.",
         "B": "O trovador do título remete aos poetas medievais europeus, e não aos repentistas nordestinos.",
         "C": "As palavras tristes mostram o estado do eu lírico, mas a identidade nacional não é lamentada.",
         "E": "O poema não exalta as raízes indígenas; mostra a mistura com a tradição europeia."},
        "No último verso, de onde vem o tupi? E de onde vem o alaúde? O que significa juntar os dois numa só pessoa?",
        recs("135"),
        [cl(POR, LIT, FORM, "Modernismo e identidade nacional"),
         cl(POR, LIT, REPR, "Antítese tupi × alaúde")],
        prof("135",
             "reconhecer a oposição tupi x alaúde como problematização da identidade nacional.",
             "o verso \"Sou um tupi tangendo um alaúde!\" é marcante e resume o poema.",
             "o poema tem palavras e sons inventados que confundem a leitura; o aluno precisa focar no último verso e saber o que é um alaúde.",
             "A H15 pede estabelecer relações entre o texto literário e o momento de sua produção; aqui o passo decisivo é ligar a imagem do poema ao debate modernista sobre a identidade brasileira."),
        "Mostre a imagem de um alaúde e trechos do Manifesto Antropófago (\"Tupi or not tupi, that is the question\"). Peça que os alunos expliquem a relação com o último verso do poema.",
        "A Semana de Arte Moderna, de que Mário de Andrade participou, completou 100 anos em 2022.",
        recsp("135"),
        fontes("135")),
    "136": mc(
        "Texto da revista *Veja*: o maratonista grego da lenda morreu de cansaço depois de correr 42 km; o americano Dean Karnazes correu **dez vezes mais** em 75 horas. Um professor desenhou na lousa uma pista reta de **60 cm** para representar o percurso de Karnazes.\n\nA pergunta: se o percurso fosse uma pista reta, qual seria a escala entre o desenho e a pista real?\n\nA) 1:700\nB) 1:7 000\nC) 1:70 000\nD) 1:700 000\nE) 1:7 000 000",
        "O percurso real é 10 × 42 km = **420 km**. Para comparar, as duas medidas precisam estar na mesma unidade: 1 km = 100 000 cm, então 420 km = **42 000 000 cm**.\n\nA escala é desenho : real = 60 : 42 000 000. Dividindo os dois por 60: 42 000 000 ÷ 60 = **700 000**. A escala é **1:700 000**. Resposta **D**.",
        {"A": "Resulta de esquecer o \"dez vezes mais\" e ainda usar metros: 42 000 m ÷ 60 = 700.",
         "B": "Resulta de usar metros em vez de centímetros: 420 000 m ÷ 60 = 7 000.",
         "C": "Resulta de esquecer o \"dez vezes mais\": 4 200 000 cm ÷ 60 = 70 000.",
         "E": "Resulta de converter para milímetros em vez de centímetros: 420 000 000 mm ÷ 60 = 7 000 000."},
        "Primeiro calcule a distância real (dez vezes 42 km). Depois passe para centímetros, a mesma unidade do desenho.",
        recs("136"),
        [cl(MAT, GEO, ESC, "Escala e conversão de km em cm"),
         cl(MAT, NUM, RAZ, "Razão entre comprimentos")],
        prof("136",
             "calcular a escala entre o desenho e o percurso real, com conversão de unidades.",
             "o cálculo é direto depois de multiplicar 42 por 10.",
             "o aluno erra se esquecer o \"dez vezes mais\" (C) ou se errar a conversão de quilômetros para centímetros (B, E).",
             "A H11 pede utilizar a noção de escalas na leitura de representação de situação do cotidiano; aqui o passo decisivo é colocar as duas medidas na mesma unidade antes de dividir."),
        "Peça que os alunos meçam o corredor da escola e desenhem-no no caderno, calculando a escala usada.",
        "A maratona tem oficialmente 42,195 km desde os Jogos Olímpicos de Londres de 1908.",
        recsp("136"),
        fontes("136")),
    "137": mc(
        "**Figura 1:** quatro circunferências de mesmo raio, tangentes (que se tocam em um ponto), formam um losango ao unir seus centros. **Figura 2:** o raio de duas circunferências em vértices opostos do losango é **dobrado**, mantendo as tangências. As duas maiores ficam à esquerda e à direita; as duas menores, em cima e embaixo, e o losango fica maior.\n\nA pergunta: em quanto aumentou o perímetro do losango da Figura 2 em relação ao da Figura 1?\n\nA) 300%\nB) 200%\nC) 150%\nD) 100%\nE) 50%",
        "Chame o raio de **r**. Cada lado do losango liga os centros de duas circunferências tangentes, então mede a **soma dos dois raios**.\n\n- Figura 1: lado = r + r = 2r; perímetro = 4 × 2r = **8r**.\n- Figura 2: cada lado liga uma circunferência de raio 2r a uma de raio r, então mede 2r + r = 3r; perímetro = 4 × 3r = **12r**.\n\nO aumento foi de 12r − 8r = 4r, e 4r ÷ 8r = 0,5 = **50%**. Resposta **E**.",
        {"A": "Seria o aumento se o perímetro passasse a ser 4 vezes o original.",
         "B": "Seria o aumento se o perímetro triplicasse.",
         "C": "Resulta de comparar o perímetro novo com o antigo (12r ÷ 8r = 1,5) e tomar 150% como aumento, em vez de 50%.",
         "D": "Seria o aumento se todos os raios dobrassem; aqui só dois raios mudaram."},
        "Quanto mede o lado do losango quando duas circunferências tangentes se tocam? Some os dois raios.",
        recs("137"),
        [cl(MAT, GEO, "circunferências", "Circunferências tangentes"),
         cl(MAT, GEO, VOL, "Perímetro do losango")],
        prof("137",
             "calcular o perímetro do losango usando a distância entre centros de circunferências tangentes.",
             "basta somar raios e multiplicar por 4.",
             "o aluno erra se achar que dobrar dois raios dobra o perímetro (D), ou se confundir \"1,5 vez\" com \"aumento de 150%\" (C).",
             "A H7 pede identificar características de figuras planas ou espaciais; aqui o passo decisivo é reconhecer que a distância entre os centros de duas circunferências tangentes é a soma dos raios."),
        "Recorte círculos de papel de dois tamanhos e peça que os alunos montem as duas figuras na mesa e meçam os lados do losango com régua.",
        "Engrenagens de bicicleta e de relógio usam a mesma ideia: a distância entre os eixos de duas rodas que se tocam é a soma dos raios.",
        recsp("137"),
        fontes("137")),
    "138": mc(
        "José, Carlos e Paulo levam laranjas de bicicleta num trajeto dividido em duas partes. Na primeira, dividem as laranjas na proporção **6 : 5 : 4**. Na segunda, na proporção **4 : 4 : 2**. Um deles levou **50 laranjas a mais** na segunda parte.\n\nA pergunta: quantas laranjas José, Carlos e Paulo levaram, nessa ordem, na segunda parte?\n\nA) 600, 550, 350\nB) 300, 300, 150\nC) 300, 250, 200\nD) 200, 200, 100\nE) 100, 100, 50",
        "Chame de **T** o total de laranjas, que é o mesmo nas duas partes.\n\n- 1ª parte (soma 15): José 6T/15, Carlos 5T/15, Paulo 4T/15.\n- 2ª parte (soma 10): José 4T/10, Carlos 4T/10, Paulo 2T/10.\n\nCompare cada um, com denominador 30: José 12T/30 → 12T/30 (igual); Carlos 10T/30 → 12T/30 (**aumentou 2T/30 = T/15**); Paulo 8T/30 → 6T/30 (diminuiu).\n\nSó Carlos levou mais: T/15 = 50, então **T = 750**. Na 2ª parte: José 4 × 750/10 = **300**, Carlos **300**, Paulo 2 × 750/10 = **150**. Resposta **B**.",
        {"A": "A soma é 1 500 e as quantidades não seguem a proporção 4 : 4 : 2.",
         "C": "Essas quantidades não seguem a proporção 4 : 4 : 2 da segunda parte.",
         "D": "Segue a proporção 4 : 4 : 2, mas o total seria 500, e Carlos teria levado só cerca de 33 laranjas a mais.",
         "E": "Segue a proporção, mas o total seria 250, e Carlos teria levado só cerca de 17 laranjas a mais."},
        "O total de laranjas não muda. Escreva quanto cada um leva em cada parte, como fração do total. Quem levou mais na segunda parte?",
        recs("138"),
        [cl(MAT, NUM, RAZ, "Divisão em partes proporcionais"),
         cl(MAT, ALG, "equações e inequações", "Equação do 1º grau para achar o total")],
        prof("138",
             "usar a divisão proporcional para descobrir o total e as quantidades da segunda parte.",
             "as alternativas B, D e E seguem a proporção 4 : 4 : 2, o que já descarta A e C.",
             "o aluno precisa perceber que só Carlos aumentou e que as duas proporções têm somas diferentes (15 e 10).",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos; aqui o passo decisivo é escrever as partes de cada um como fração do mesmo total e comparar."),
        "Dê aos alunos 30 grãos de feijão e peça que os dividam nas duas proporções. Depois, que descubram quem ganhou e quem perdeu grãos.",
        "A divisão proporcional é usada, por exemplo, para repartir o lucro de uma empresa entre sócios de acordo com quanto cada um investiu.",
        recsp("138"),
        fontes("138")),
    "139": mc(
        "Um blog postou \"Contos de Halloween\", e 500 visitantes diferentes acessaram a postagem. O gráfico de barras mostra o resultado da enquete: **Divertido 52%**, **Assustador 15%**, **Chato 12%** e **Não opinaram 21%**. Nenhum visitante votou mais de uma vez. O administrador vai sortear um livro **entre os que opinaram**.\n\nA pergunta: qual é, aproximadamente, a probabilidade de a pessoa sorteada ter votado \"Chato\"?\n\nA) 0,09\nB) 0,12\nC) 0,14\nD) 0,15\nE) 0,18",
        "O sorteio é **só entre quem opinou**, então os que não opinaram ficam de fora.\n\n- Opinaram: 100% − 21% = 79% de 500 = **395 pessoas**.\n- Votaram \"Chato\": 12% de 500 = **60 pessoas**.\n\nProbabilidade = 60 ÷ 395 ≈ **0,15**. Resposta **D**.",
        {"A": "Fica bem abaixo do valor correto: 60 ÷ 395 dá cerca de 0,152.",
         "B": "É 12% do total de visitantes, incluindo quem não opinou; o sorteio é só entre os que opinaram.",
         "C": "Fica abaixo do valor correto: 60 ÷ 395 ≈ 0,152, que se aproxima por 0,15.",
         "E": "Seria a probabilidade se o grupo dos que opinaram tivesse cerca de 333 pessoas; ele tem 395."},
        "O sorteio é entre todos os 500 visitantes ou só entre os que opinaram? Quantos são esses?",
        recs("139"),
        [cl(MAT, EST, PROB, "Probabilidade com espaço amostral reduzido"),
         cl(MAT, EST, DADOS, "Leitura de gráfico de barras com porcentagens")],
        prof("139",
             "calcular a probabilidade considerando só os visitantes que opinaram.",
             "o gráfico mostra todas as porcentagens e o total de visitantes é dado.",
             "B atrai quem lê direto o 12% do gráfico; o aluno precisa perceber que o espaço amostral é só quem opinou.",
             "A H28 pede resolver situação-problema que envolva conhecimentos de estatística e probabilidade; aqui o passo decisivo é definir corretamente o espaço amostral."),
        "Faça uma enquete rápida na turma com a opção \"não opinei\" e calcule com os alunos a probabilidade de sortear alguém de cada grupo, com e sem os que não opinaram.",
        "Pesquisas eleitorais também costumam divulgar os votos válidos, sem brancos e nulos, que é a mesma ideia de reduzir o espaço amostral.",
        recsp("139"),
        fontes("139")),
    "140": mc(
        "Arthur quer comprar um terreno e tem cinco opções de pagamento:\n\n1. À vista: R$ 55 000.\n2. Entrada de R$ 30 000 e mais R$ 26 000 em 6 meses.\n3. Entrada de R$ 20 000, mais R$ 20 000 em 6 meses e R$ 18 000 em 12 meses.\n4. Entrada de R$ 15 000 e mais R$ 39 000 em 1 ano.\n5. R$ 60 000 em 1 ano.\n\nEle tem o dinheiro à vista, mas pode aplicá-lo num investimento que rende **10% ao semestre** e ir resgatando conforme as prestações vencem.\n\nA pergunta: qual opção é a mais vantajosa?\n\nA) 1\nB) 2\nC) 3\nD) 4\nE) 5",
        "Para comparar, calcule quanto Arthur precisa ter **hoje** para pagar cada opção. Com 10% ao semestre, um valor pago em 6 meses equivale hoje a ele ÷ 1,1, e um valor pago em 12 meses, a ele ÷ 1,21 (1,1 × 1,1).\n\n- Opção 1: **55 000**.\n- Opção 2: 30 000 + 26 000 ÷ 1,1 ≈ 30 000 + 23 636 = **53 636**.\n- Opção 3: 20 000 + 20 000 ÷ 1,1 + 18 000 ÷ 1,21 ≈ 20 000 + 18 182 + 14 876 = **53 058**.\n- Opção 4: 15 000 + 39 000 ÷ 1,21 ≈ 15 000 + 32 231 = **47 231**.\n- Opção 5: 60 000 ÷ 1,21 ≈ **49 587**.\n\nA opção 4 exige o menor valor hoje. Resposta **D**.",
        {"A": "Pagar à vista exige R$ 55 000 hoje, mais do que as opções a prazo com o dinheiro aplicado.",
         "B": "Exige cerca de R$ 53 636 hoje.",
         "C": "Exige cerca de R$ 53 058 hoje.",
         "E": "Tem o maior valor nominal, mas, aplicado, exige cerca de R$ 49 587 hoje; ainda é mais que a opção 4."},
        "Quanto Arthur precisa aplicar hoje para ter R$ 39 000 daqui a um ano, rendendo 10% a cada seis meses?",
        recs("140"),
        [cl(MAT, NUM, "porcentagem e juros", "Valor presente com juros compostos"),
         cl(MAT, ALG, "equações e inequações", "Comparação de propostas de pagamento")],
        prof("140",
             "comparar as opções de pagamento trazendo cada prestação para o valor de hoje.",
             "as contas usam só dois fatores (1,1 e 1,21).",
             "o aluno tende a comparar só os totais nominais, sem considerar o rendimento; com isso, escolheria a opção 1 ou erraria a ordem.",
             "A H23 pede avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos; aqui o passo decisivo é calcular o valor presente de cada opção."),
        "Leve um anúncio real de loja com preço à vista e parcelado e peça que os alunos calculem se compensa parcelar, supondo um rendimento da poupança.",
        "A taxa básica de juros da economia brasileira, a Selic, é definida pelo Comitê de Política Monetária (Copom) do Banco Central.",
        recsp("140"),
        fontes("140")),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D1_CD1"
POR, ART = "Língua Portuguesa", "Artes"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ARTE = "Produção e recepção de textos artísticos"
DIG = "Estudo dos gêneros digitais"
AS = "https://plataformaassaad.com.br/"
GAB = "https://www.educamaisbrasil.com.br/educacao/enem/estao-disponiveis-os-gabaritos-do-enem-ppl-e-da-reaplicacao-2022"

# URLs que apareceram nas buscas desta sessão (Plataforma Assaad, caderno azul do PPL 2022, dia 1)
for n in range(16, 26):
    novo(f"as{n}", f"Questão {n} do caderno azul do ENEM 2022 PPL (dia 1), resolução comentada (Plataforma Assaad)",
         AS + f"questao-{n}-caderno-azul-do-enem-2022-ppl-dia-1/", "comentario")


def fx(n):
    return (AS + f"questao-{n}-caderno-azul-do-enem-2022-ppl-dia-1/", GAB)


F = {
    "16": mc(
        "Trecho do romance *Memorial do fim: a morte de Machado de Assis*, de Haroldo Maranhão. O Conselheiro (Machado), no leito de morte, recebe a visita do Barão do Rio Branco, ministro. Ele pensa, com ironia, que **ministro não visita funcionário público nem escritor doente** só por isso; que o tempo de um ministro não se gasta à toa, e que até os suspiros dos ministros são evitados, porque desperdiçam minutos e permitem \"ilações perigosas\" sobre o governo. Depois conclui que seus dias acabaram e que logo o encerrariam na urna \"como um voto eleitoral frio\".\n\nA pergunta: como o narrador obtém expressividade ao criar a cena?",
        "O texto imita o jeito de escrever de Machado: frases cerimoniosas, vocabulário antigo (\"cousas\", \"cauto\", \"in extremis\") e, principalmente, **ironia** sobre os poderosos (ministro que nem suspira para não perder tempo) e sobre a própria morte (a urna comparada a um voto). O narrador **assume a perspectiva irônica e o estilo narrativo do personagem**. Resposta **D**.",
        {"A": "O livro é ficção: o narrador inventa os pensamentos de Machado. Não há preocupação em reproduzir fatos com fidelidade.",
         "B": "O momento é dramático (a morte), mas o tratamento é irônico e contido, não de \"profundidade dramática\".",
         "C": "Os pensamentos são de cálculo e de crítica social, não de sensibilidade ou emoção.",
         "E": "Há uma comparação (urna/voto), mas ela é irônica, não filosófica; e o recurso central é a ironia machadiana."},
        "Quando um autor escreve **sobre** Machado de Assis, verifique se ele também escreve **como** Machado: ironia, digressão, tom cerimonioso. É o que se chama pastiche.",
        [rec("as16", "correta", "Plataforma Assaad")],
        [cl(POR, LIT, GEN, "Pastiche do estilo de Machado de Assis em Memorial do fim"),
         cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Ironia sobre o poder e a morte")],
        "**Objetivo:** reconhecer procedimentos de construção de um texto literário que imita o estilo de outro autor.\n\n**O que facilita:** a ironia é forte (ministro que não suspira para não gastar minutos).\n\n**O que dificulta:** é preciso conhecer o estilo de Machado para perceber o pastiche; B e C atraem quem lê a cena só como morte comovente. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H16 (relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário); impossível (cerca de 737 pontos).",
        "Leia com a turma um trecho de *Memórias póstumas de Brás Cubas* e depois o de Haroldo Maranhão. Peça que os alunos marquem as semelhanças de estilo (ironia, palavras antigas, comentários sobre a sociedade).",
        "Machado de Assis voltou a ser muito lido fora do Brasil depois que uma nova tradução de *Memórias póstumas* virou sucesso nas redes sociais em 2024.",
        recp("as16"), fx(16)),
    "17": mc(
        "Trecho do conto \"Fatalidade\", de *Primeiras estórias*, de Guimarães Rosa. O narrador apresenta \"Meu Amigo\": de vasto saber, poeta, professor, ex-sargento de cavalaria e delegado. Ele dizia que \"a vida de um ser humano, entre outros seres humanos, é impossível\" e que \"só quem entendia de tudo eram os gregos\". Enquanto filosofava, **treinava tiro no quintal**, gastando caixas de balas por dia. O narrador comenta: **\"Fatalista como uma louça, o Meu Amigo\"**.\n\nA pergunta: em que se apoia o efeito de sentido do fragmento?",
        "O narrador junta, no mesmo personagem, o filósofo erudito (gregos, fatalismo, \"salvo melhor raciocínio\") e o atirador que gasta caixas de balas por dia. A comparação estranha \"fatalista como uma louça\" e a lista de títulos (poeta, professor, sargento, delegado) criam uma **nota irônica sobre o perfil intelectual** do personagem. Resposta **C**.",
        {"A": "O personagem fala da vida, mas o fragmento não desenvolve uma reflexão sobre sua brevidade; as frases filosóficas são tratadas com ironia.",
         "B": "A chegada do homenzinho só é anunciada no fim; não há tensão crescente no trecho.",
         "D": "O homenzinho não é anônimo por mistério; o texto não explora curiosidade sobre ele.",
         "E": "A menção aos gregos existe, mas o efeito não é de erudição sutil: é de ironia, porque vem misturada ao treino de tiro."},
        "Em Guimarães Rosa, preste atenção a **comparações inesperadas** (\"fatalista como uma louça\"): elas quase sempre têm efeito irônico ou poético.",
        [rec("as17", "correta", "Plataforma Assaad")],
        [cl(POR, LIT, GEN, "Conto Fatalidade, de Guimarães Rosa: ironia na caracterização do personagem"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Comparações inusitadas e estilo de Guimarães Rosa")],
        "**Objetivo:** reconhecer efeitos de sentido produzidos pelos procedimentos de estilo de um autor.\n\n**O que facilita:** a frase \"Fatalista como uma louça\" é incomum e chama atenção.\n\n**O que dificulta:** A e E levam as falas filosóficas a sério; B usa a chegada do estranho. Exige perceber o contraste entre erudição e tiro ao alvo. Foi uma das questões mais difíceis da prova.\n\n**Fontes:** nas buscas, apareceu também indicação de B numa página de resolução do mesmo site; a ficha segue o gabarito oficial (C).\n\n**Dados do INEP:** habilidade H16 (relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário); impossível (cerca de 740 pontos).",
        "Peça que os alunos listem as características do \"Meu Amigo\" em duas colunas: \"intelectual\" e \"homem de armas\". Depois, discutam o efeito de pôr as duas coisas lado a lado.",
        "*Primeiras estórias* (1962) tem contos adaptados para o cinema, como \"A terceira margem do rio\"; Guimarães Rosa segue entre os autores mais cobrados em vestibulares.",
        recp("as17"), fx(17)),
    "18": mc(
        "Artigo \"Reciclagem de hábitos ajuda a enfrentar a crise\". O autor propõe \"reciclar\": reaproveitar roupas e objetos, evitar desperdícios de luz e água, caminhar em parques em vez de pagar academia, controlar os gastos e poupar (R$ 10 por semana viram quase R$ 500 no ano). Diz que essa \"consciência ecológica\" **beneficia o meio ambiente e também o bolso**.\n\nA pergunta: que estratégia o autor usa para convencer o leitor?",
        "O texto todo liga dois ganhos: o **ambiental** (menos desperdício) e o **financeiro** (menos gasto, mais poupança). A frase-chave é \"acaba por beneficiar o meio ambiente e também o bolso\". Resposta **E**.",
        {"A": "O autor diz que \"as compras passam por gestão\", mas a gestão é feita pela própria pessoa; ele não sugere contratar um gestor.",
         "B": "O autor diz o contrário: poupar acontece \"sem sofrimento\". Ele admite que mudar hábitos é difícil, mas não fala em sofrimento.",
         "C": "Há perguntas retóricas (\"Quantos se lembram de apagar a luz?\"), mas o público é o leitor comum em crise, não um público engajado em causas ambientais.",
         "D": "O texto não fala da indústria da reciclagem; \"reciclar\" é usado em sentido amplo, de mudar hábitos."},
        "Em texto argumentativo, procure a frase que **resume a vantagem** prometida ao leitor. Aqui: \"o meio ambiente e também o bolso\".",
        [rec("as18", "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "organização e progressão textual", "Artigo de opinião: reciclagem de hábitos como economia doméstica"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Estratégia argumentativa: ganho ambiental e financeiro")],
        "**Objetivo:** identificar estratégias argumentativas de um artigo de opinião.\n\n**O que facilita:** a ideia do duplo benefício aparece de forma explícita.\n\n**O que dificulta:** C atrai porque o texto realmente usa perguntas retóricas; o erro está no público indicado.\n\n**Dados do INEP:** habilidade H24 (reconhecer no texto estratégias argumentativas empregadas para o convencimento do público); fácil (cerca de 525 pontos).",
        "Peça que os alunos sublinhem, em uma cor, as vantagens ambientais e, em outra, as financeiras. Depois, cada um escreve um parágrafo com uma \"reciclagem de hábito\" que poderia fazer em casa, com uma conta de economia.",
        "Campanhas de educação financeira e de redução de desperdício de energia e água ganham força em períodos de inflação alta e bandeiras tarifárias mais caras na conta de luz.",
        recp("as18"), fx(18)),
    "19": mc(
        "Texto sobre o **boato** como \"gênero da comunicação\". O primeiro impulso é acreditar, porque confiamos em quem transmite, não dá para verificar tudo e os próprios meios de comunicação descuidam da checagem. O boato \"não informa, mas ensina\": mostra como a sociedade toma posição. Conclui: **a comunicação atual depende cada vez mais de como vamos lidar com os rumores**.\n\nA pergunta: que posição do internauta o texto valoriza?",
        "Se acreditar de imediato é o problema e a comunicação depende de \"como vamos lidar com os rumores\", a atitude valorizada é **checar**: pesquisar em diferentes mídias se a notícia é verdadeira. Resposta **E**.",
        {"A": "Confiar em quem transmite é apresentado como **causa** de acreditar em boatos, não como solução.",
         "B": "O texto critica os meios de comunicação, \"sistematicamente relapsos\"; imitá-los não resolve.",
         "C": "O texto não fala de seguir jornalistas nas redes; até critica equipes que chamam de informação o \"copia e cola\".",
         "D": "Excluir contatos não aparece no texto; a atitude proposta é verificar, não cortar pessoas."},
        "Quando o texto lista **por que** caímos em boatos, a resposta costuma ser a atitude **contrária** a esses motivos.",
        [rec("as19", "correta", "Plataforma Assaad")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Boatos na internet e checagem de informações"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Responsabilidade do leitor diante dos rumores")],
        "**Objetivo:** reconhecer o papel do leitor diante da circulação de boatos na internet.\n\n**O que facilita:** o tema da checagem é muito discutido na escola.\n\n**O que dificulta:** A usa uma das razões listadas no texto como se fosse solução.\n\n**Dados do INEP:** habilidade H28 (reconhecer a função e o impacto social das diferentes tecnologias da comunicação e informação); fácil (cerca de 507 pontos).",
        "Traga uma notícia falsa já desmentida por agências de checagem e peça que os alunos refaçam o caminho: quem publicou, quando, se outros veículos confirmam, se a imagem é antiga (busca reversa).",
        "Agências de checagem e a discussão sobre regulação de plataformas digitais seguem em pauta, sobretudo em períodos eleitorais e com o uso de inteligência artificial para criar vídeos falsos.",
        recp("as19"), fx(19)),
    "20": mc(
        "Cartum de Penett. Um **macaco**, sentado sobre um **gasoduto**, fala com raiva (no balão, o desenho de uma árvore) para três homens de terno sentados em **tocos de árvores cortadas**. Os homens repetem a imagem dos três macacos sábios: um **tapa os ouvidos**, outro **a boca**, outro **os olhos** (não ouço, não falo, não vejo).\n\nA pergunta: a que função social se liga o humor do confronto entre primatas?",
        "Há uma inversão: os \"três macaquinhos\" agora são homens, e o macaco de verdade é quem reclama da floresta destruída. Os homens, sentados sobre árvores derrubadas, fingem não ver, não ouvir e não falar. O cartum **questiona a indiferença humana em relação ao meio ambiente**. Resposta **C**.",
        {"A": "Os homens não fazem piada; eles se calam e se omitem.",
         "B": "O cartum não trata de respeito entre espécies em geral; trata da destruição da floresta.",
         "D": "O gasoduto é mostrado como parte do problema, não como algo conveniente.",
         "E": "Os homens não têm limitação para perceber: eles **escolhem** tapar olhos, ouvidos e boca. A crítica é à omissão, não à incapacidade."},
        "Repare em **inversões** nos cartuns: aqui, o macaco é o sensato e os homens fazem o papel dos \"três macaquinhos\".",
        [rec("as20", "correta", "Plataforma Assaad")],
        [cl(POR, "Funções da linguagem e comunicação (complemento)", "Linguagem verbal e não verbal", "Cartum com os três macacos sábios e o desmatamento"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Humor crítico em cartum ambiental")],
        "**Objetivo:** relacionar o humor de um cartum à sua função social.\n\n**O que facilita:** os tocos de árvore, o gasoduto e o balão com a árvore.\n\n**O que dificulta:** E atrai quem lê os gestos como incapacidade, e não como omissão; exige conhecer a imagem dos três macacos sábios.\n\n**Dados do INEP:** habilidade H3 (relacionar informações geradas nos sistemas de comunicação e informação, considerando a função social desses sistemas); fácil (cerca de 519 pontos).",
        "Mostre a imagem original dos três macacos sábios (\"não vejo, não ouço, não falo\") e pergunte o que mudou no cartum. Depois, peça que cada aluno desenhe uma inversão parecida para outro problema ambiental.",
        "O desmatamento e a construção de dutos e estradas em áreas de floresta seguem como tema de debates sobre licenciamento ambiental e metas climáticas do Brasil.",
        recp("as20"), fx(20)),
    "21": mc(
        "Sinopse crítica do filme *Domésticas* (2001), de Fernando Meirelles e Nando Olival. Mostra o dia a dia de cinco empregadas domésticas em São Paulo, com sonhos diferentes e a mesma realidade de trabalho; é conduzido com humor e trilha de músicas bregas dos anos 1970; nenhum patrão aparece. O autor nota que não há situações de luta por direitos, o que expressa a fragmentação das trajetórias \"quase como um destino\". E acrescenta: **\"Do mesmo modo, ao retratar Zé Pequeno (em *Cidade de Deus*), Meirelles tratou sua sina de bandido quase como destino\"**.\n\nA pergunta: que estratégia a sinopse usa para convencer o leitor a ver o filme?",
        "Ao aproximar *Domésticas* de *Cidade de Deus*, filme muito premiado e conhecido do mesmo diretor, o texto **valoriza** o filme de forma indireta: se ele trata o destino das personagens como o outro tratou Zé Pequeno, merece a mesma atenção. É uma **avaliação positiva disfarçada de comparação**. Resposta **B**.",
        {"A": "O texto não comenta a língua falada pelas personagens.",
         "C": "Falar em cinema é inevitável numa sinopse de filme; isso não é a estratégia de convencimento.",
         "D": "O texto apresenta as personagens e seus sonhos, mas não descreve cenas específicas.",
         "E": "Não há apelo direto ao leitor (imperativos, \"você precisa ver\")."},
        "Quando um texto compara uma obra a outra **famosa e elogiada**, pergunte: essa comparação valoriza ou desvaloriza a obra?",
        [rec("as21", "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Sinopse crítica de Domésticas comparada a Cidade de Deus"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Avaliação implícita por meio de comparação")],
        "**Objetivo:** reconhecer estratégias argumentativas implícitas numa sinopse.\n\n**O que facilita:** a comparação com *Cidade de Deus* está no fim e chama atenção.\n\n**O que dificulta:** o texto é crítico (fala em \"epiderme da consciência de classe\"), o que confunde quem procura elogios diretos; C e D são características genéricas de qualquer sinopse.\n\n**Dados do INEP:** habilidade H24 (reconhecer no texto estratégias argumentativas empregadas para o convencimento do público); difícil (cerca de 648 pontos).",
        "Peça que os alunos escrevam uma sinopse de um filme que viram comparando-o com outro mais famoso. Depois, discutam se a comparação ajudou a convencer ou não.",
        "A PEC das Domésticas (2013) e a lei complementar de 2015 ampliaram os direitos trabalhistas da categoria; o trabalho doméstico continua em debate em filmes como *Que horas ela volta?*.",
        recp("as21"), fx(21)),
    "22": mc(
        "**Texto I** (revista *Época*): há uma geração sem emprego, que sonha com concurso e aceita qualquer área (\"em crise, vocação é ter salário\"); muitos continuam ou **voltam a morar com os pais**, e pais aposentados sustentam os filhos.\n\n**Texto II** (CNTE): para muitos, a casa da avó virou **casa principal** dos netos, porque o mercado de trabalho, o divórcio e a emancipação da mulher fizeram muitas mães delegarem aos avós a criação dos filhos.\n\nA pergunta: em que os textos se aproximam?",
        "No Texto I, a causa é o **desemprego** (crise). No Texto II, uma das causas é o **mercado de trabalho** (a correria das mães que trabalham). Nos dois casos, o **fator econômico** explica por que filhos e netos ficam na casa dos mais velhos. Resposta **B**.",
        {"A": "O aconchego aparece só no começo do Texto II, como lembrança de infância; não é o ponto comum.",
         "C": "Nenhum dos textos fala em brigas ou problemas de convivência.",
         "D": "O divórcio aparece só no Texto II.",
         "E": "A emancipação feminina aparece só no Texto II, e não como culpa das mães."},
        "Em comparação de textos, descarte primeiro tudo o que aparece **só em um** deles (aqui: divórcio, emancipação, aconchego).",
        [rec("as22", "correta", "Plataforma Assaad")],
        [cl(POR, "Funções da linguagem e comunicação (complemento)", "Intertextualidade", "Filhos e netos na casa de pais e avós por razões econômicas"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Ponto comum entre dois textos de temas próximos")],
        "**Objetivo:** relacionar dois textos e achar o ponto em comum.\n\n**O que facilita:** o próprio enunciado já explica a diferença de tema.\n\n**O que dificulta:** D e E são verdadeiras para o Texto II, mas não valem para os dois.\n\n**Dados do INEP:** habilidade H22 (relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos); fácil (cerca de 549 pontos).",
        "Faça um diagrama de Venn no quadro: o que é só do Texto I, só do Texto II e o que é dos dois. Depois, peça dados do IBGE sobre jovens que moram com os pais.",
        "Pesquisas do IBGE mostram aumento de jovens adultos que moram com os pais e de avós que ajudam na criação dos netos, fenômeno ligado ao custo da moradia e ao mercado de trabalho.",
        recp("as22"), fx(22)),
    "23": mc(
        "Imagem da obra *Thing* (Coisa), do artista indiano **Subodh Gupta**: uma grande forma arredondada feita de aço inoxidável e ferro, exposta na Feira de Arte Frieze em 2005. O texto diz que 2005 foi importante para a arte indiana, porque a globalização, mudanças geopolíticas e os novos meios de comunicação intensificaram as trocas artísticas e a projeção dessa cultura.\n\nA pergunta: o que essa cultura pôde fazer?",
        "Com a globalização e a circulação em feiras internacionais, artistas indianos passaram a usar as linguagens da **arte contemporânea global**: **novas mídias, instalações e performances**, para além da pintura e da escultura tradicionais. Resposta **A**.",
        {"B": "É a armadilha principal: Gupta usa materiais do cotidiano. Mas usar objetos do dia a dia na arte não foi uma novidade trazida pela Índia; isso já existia desde os *ready-mades* de Marcel Duchamp (início do século XX). A arte indiana não \"modificou\" a arte contemporânea com isso; ela passou a dialogar com essas linguagens.",
         "C": "Contraditório: \"desmaterialização do objeto\" (arte conceitual) não combina com dar ênfase à pintura e à escultura tradicionais.",
         "D": "A obra é de aço inoxidável e ferro, materiais industriais, não naturais.",
         "E": "A obra não retrata imagens múltiplas da agitação moderna (proposta ligada a vanguardas do início do século XX, como o Futurismo)."},
        "Quando o enunciado fala em **globalização e trocas artísticas**, pense no que a arte local **ganhou acesso**: linguagens contemporâneas como instalação, performance e novas mídias.",
        [rec("as23", "correta", "Plataforma Assaad")],
        [cl(ART, ARTE, "Artes Visuais", "Arte contemporânea indiana: Subodh Gupta e a globalização"),
         cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Trocas artísticas e circulação internacional")],
        "**Objetivo:** relacionar uma produção artística ao contexto de globalização.\n\n**O que facilita:** o texto aponta a intensificação das trocas e dos meios de comunicação.\n\n**O que dificulta:** B descreve bem o tipo de material que Gupta usa, o que leva muita gente a marcá-la; é preciso ler o verbo \"modificar\" e saber que o uso de objetos cotidianos é anterior. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H14 (reconhecer o valor da diversidade artística e das inter-relações de elementos que se apresentam nas manifestações de vários grupos sociais e étnicos); impossível (cerca de 743 pontos).",
        "Mostre a *Fonte* de Duchamp (1917) e uma obra de Subodh Gupta com panelas de aço. Pergunte o que há de parecido e o que há de novo. Depois, discuta o que é instalação e performance com exemplos brasileiros.",
        "Feiras e bienais internacionais, como a Bienal de São Paulo, têm dado cada vez mais espaço a artistas do Sul global, da Ásia, da África e da América Latina.",
        recp("as23"), fx(23)),
    "24": mc(
        "Texto sobre **Claude Monet**, influenciado por Turner. Ele fragmentava a imagem com pinceladas de **cor pura** e pintava a **impressão** captada diante do modelo (pôr do sol, feno, jardim). As tintas **não eram misturadas na paleta**: a luz das manchas coloridas **impressionava a retina, formando novas cores**.\n\nA pergunta: nessa nova concepção artística, o que é a cor?",
        "Para os impressionistas, a cor não é uma qualidade fixa do objeto: ela muda com a luz e só se forma **no olho de quem vê**. É uma **sensação** provocada pela luz na retina, algo \"imaterial\" que só se pode sentir. Resposta **C**.",
        {"A": "Descreve como um **pigmento** absorve e reflete luz (aqui, o vermelho). É uma explicação física da cor do objeto, não a concepção impressionista.",
         "B": "Magenta, ciano e amarelo são as primárias da **impressão gráfica** (síntese subtrativa). O texto fala de luz na retina, não de tintas de gráfica.",
         "D": "\"Mistura de duas outras\" é a definição de cor secundária. O texto fala em cores puras lado a lado, e o resultado é sensação, não um \"equilíbrio\" entre duas cores de origem.",
         "E": "Erra ao dizer que é impossível perceber a cor pela decomposição da luz: o prisma de Newton decompõe a luz branca justamente nas cores."},
        "No Impressionismo, guarde a ideia: **a cor acontece no olho**, por causa da luz. Por isso os pintores saíam ao ar livre e pintavam a mesma cena em horários diferentes.",
        [rec("as24", "correta", "Plataforma Assaad")],
        [cl(ART, ARTE, "Artes Visuais", "Impressionismo de Monet: a cor como sensação luminosa"),
         cl(ART, ARTE, "Conteúdos estruturantes das linguagens artísticas", "Cor, luz e mistura óptica")],
        "**Objetivo:** relacionar uma concepção artística (Impressionismo) a uma ideia de cor.\n\n**O que facilita:** o texto diz que a luz \"impressionava a retina, formando novas cores\".\n\n**O que dificulta:** as alternativas usam termos técnicos de física e de artes gráficas (pigmento, CMY, cor secundária), e D lembra a ideia de mistura óptica do texto. Foi uma questão muito difícil.\n\n**Dados do INEP:** habilidade H13 (analisar as diversas produções artísticas como meio de explicar diferentes culturas, padrões de beleza e preconceitos); dificílima (cerca de 710 pontos).",
        "Mostre a série das *Catedrais de Rouen* ou dos *Montes de feno* de Monet, pintados em horários diferentes. Peça que os alunos descrevam como a cor do mesmo objeto muda. Em parceria com Física, demonstre a decomposição da luz num prisma.",
        "Exposições imersivas de impressionistas, com projeções de luz em grandes salas, viraram sucesso de público em várias capitais, inclusive no Brasil.",
        recp("as24"), fx(24)),
    "25": mc(
        "Texto: a partir dos anos 1970, a **diversidade étnica e cultural** ganha reconhecimento com movimentos como o Tropicalismo, os blocos afro baianos, as referências afro-brasileiras na Bossa Nova e o Teatro do Oprimido; tudo isso foi antecipado pelo Movimento de Cultura Popular de Paulo Freire, nos anos 1960.\n\nA pergunta: essa ideia nacionalista nasceu dos sonhos de Mário de Andrade e da Semana de 1922, que visava o quê?",
        "Os modernistas de 1922 queriam uma arte **brasileira**, que valorizasse as várias matrizes do país (indígena, negra, europeia, popular). Mário de Andrade viajou pelo Brasil registrando a cultura popular. A ideia era usar a **diversidade cultural como base da identidade nacional**. Resposta **D**.",
        {"A": "Restringe a duas culturas (negra e portuguesa) e esquece a indígena e a popular, centrais para Mário de Andrade.",
         "B": "Representar a realidade social e econômica não era o eixo da Semana de 1922; o foco era a identidade cultural e a ruptura estética.",
         "C": "\"Igualdade mestiça\" e \"patrimonialização\" não descrevem o projeto da Semana; o texto fala em diversidade, não em igualdade.",
         "E": "Formulação vaga, que não menciona o centro do projeto: a identidade nacional."},
        "Ligue **Semana de 22** a **identidade nacional** e **Mário de Andrade** à pesquisa da cultura popular brasileira (*Macunaíma*, viagens etnográficas).",
        [rec("as25", "correta", "Plataforma Assaad")],
        [cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Diversidade cultural como identidade nacional desde 1922"),
         cl(POR, LIT, "processos de formação literária e de formação nacional", "Mário de Andrade e o projeto nacionalista do Modernismo")],
        "**Objetivo:** reconhecer o projeto de identidade nacional do Modernismo e sua continuidade em movimentos posteriores.\n\n**O que facilita:** o texto fala em diversidade étnica e cultural.\n\n**O que dificulta:** A e C usam palavras próximas (culturas, mestiçagem, patrimônio), mas distorcem o projeto.\n\n**Dados do INEP:** habilidade H14 (reconhecer o valor da diversidade artística e das inter-relações de elementos que se apresentam nas manifestações de vários grupos sociais e étnicos); fácil (cerca de 548 pontos).",
        "Monte uma linha do tempo com a turma: Semana de 1922, Movimento de Cultura Popular (anos 1960), Tropicalismo, blocos afro, Teatro do Oprimido. Para cada um, peça um exemplo de obra e a cultura que ele valoriza.",
        "O centenário da Semana de Arte Moderna, em 2022, reabriu o debate sobre quem ficou de fora do Modernismo paulista e sobre o papel de artistas negros e indígenas na cultura brasileira.",
        recp("as25"), fx(25)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 36 a 45."""
from base import cl, mc, salvar
from r2017reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
ARV = "Produção e recepção de textos artísticos"
PC = "Estudo das práticas corporais"

F = {
    "36": mc(
        "Pintura *Emblema 78* (1978), de Rubem Valentim: composição geométrica, quase simétrica, em tons de cinza, com um grande círculo, um triângulo invertido, uma meia-lua e formas que lembram ferramentas e machados estilizados. O enunciado informa que os emblemas de Valentim se baseiam em **signos de religiões afro-brasileiras** e os transformam em produção artística.\n\nA pergunta: por que *Emblema 78* se relaciona com o Modernismo?",
        "Valentim pega símbolos do candomblé e da umbanda (cultura brasileira de matriz africana) e os desenha com a linguagem da arte abstrata geométrica, vinda das vanguardas europeias. Essa mistura é a mesma proposta dos modernistas, que buscavam unir o nacional às novidades da Europa: a **fusão de elementos da cultura brasileira com a arte europeia**. Resposta **C**.",
        {"A": "A obra não representa paisagens; parte de símbolos religiosos.",
         "B": "Nada na obra remete à cidade ou à urbanização.",
         "D": "As formas não aludem à bandeira nacional; o enunciado diz que vêm de signos afro-brasileiros.",
         "E": "A composição é simétrica, mas não trata de miscigenação racial; o tema é religioso."},
        "Pense nas duas metades da obra: de onde vêm os símbolos? E de onde vem o jeito geométrico de pintá-los?",
        recs(36),
        [cl(ART, ARV, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Rubem Valentim: signos afro-brasileiros na arte geométrica"),
         cl(ART, ARV, "Artes Visuais", "Modernismo brasileiro: fusão do nacional com as vanguardas europeias")],
        "**Objetivo:** relacionar uma obra a uma proposta do Modernismo.\n\n**O que facilita:** o enunciado já informa a origem afro-brasileira dos signos.\n\n**O que dificulta:** a obra é de 1978, muito depois da Semana de 1922, e o aluno precisa entender o Modernismo como projeto estético (unir o local e a vanguarda), não como data. E também atrai porque a obra é simétrica. Segundo os dados do INEP, foi a questão mais difícil da prova inteira (nível \"impossível\")."
        + inep(36),
        "Mostre a obra ao lado de ferramentas de orixás (como o oxé de Xangô) e de uma pintura abstrata geométrica europeia, e peça que a turma identifique o que Valentim tomou de cada lado.",
        "A obra de Rubem Valentim tem sido revista em grandes exposições no Brasil e no exterior, dentro do esforço de valorizar artistas negros na história da arte brasileira.",
        recsp(36),
        fontes(36)),
    "37": mc(
        "Foto da instalação *Dengo* (2010), de Ernesto Neto, no MAM-SP: grandes formas de malha (como redes de crochê) penduradas do teto até o chão, em forma de gotas e colunas; o público, inclusive crianças, caminha entre elas e por baixo delas.\n\nA pergunta: que característica artística principal a instalação explora?",
        "A instalação transforma a sala num ambiente para ser percorrido e tocado; a foto mostra pessoas andando entre as formas. A proposta é a **participação do público na interação lúdica com a obra**. Resposta **A**.",
        {"B": "As formas ocupam o espaço para serem atravessadas e experimentadas, não como obstáculos.",
         "C": "As formas lembram gotas e corpos, mas a obra não representa objetos de sonho; ela convida a uma experiência física.",
         "D": "As formas pendem pelo próprio peso, mas a obra não é uma interpretação da gravidade.",
         "E": "A malha lembra crochê, mas a técnica é meio, não o centro da proposta."},
        "Olhe para as pessoas na foto. O que elas estão fazendo com a obra?",
        recs(37),
        [cl(ART, ARV, "Artes Visuais", "Instalação e participação do público: Dengo, de Ernesto Neto"),
         cl(ART, ARV, "Conteúdos estruturantes das linguagens artísticas", "Arte contemporânea: obra como experiência")],
        "**Objetivo:** reconhecer a interação do público como traço da arte contemporânea.\n\n**O que facilita:** a foto mostra o público dentro da obra. Foi uma das mais fáceis da prova, segundo os dados do INEP.\n\n**O que dificulta:** E atrai quem repara na trama de malha."
        + inep(37),
        "Peça que a turma planeje uma \"instalação\" na sala de aula com materiais simples (barbante, tecidos) em que os colegas precisem entrar ou interagir.",
        "Instalações interativas e \"imersivas\" viraram atração em museus e exposições, muitas vezes pensadas também para fotos nas redes sociais.",
        recsp(37),
        fontes(37)),
    "38": mc(
        "Trecho de crônica (*Revista Ecológico*): \"Naquela manhã de céu limpo [...] saí a caminhar [...] para **tomar tenência** dos primeiros movimentos da vida na roça. **Num demorou nem um tiquinho** e o cheiro intenso do café passado por Dona Linda me invadiu as narinas [...]. Já aceso, entrei na cozinha **na buscação** de derrubar a fome e me acercar do aconchego do calor do fogão à lenha. Foi quando **dei reparo** da figura esguia [...] de uma senhora acompanhada de um garoto [...] já **aboletada** na ponta da mesa em **proseio** íntimo com a dona da casa.\"\n\nA pergunta: as palavras e expressões escolhidas estão a serviço de quê?",
        "As expressões típicas da fala do interior (tomar tenência, num demorou nem um tiquinho, buscação, dar reparo, proseio) combinam com a roça, o café passado e o fogão à lenha. Elas tornam o ambiente rural crível: servem à **composição da verossimilhança do ambiente retratado**. Resposta **B**.",
        {"A": "O tempo é marcado por \"naquela manhã\", \"já aceso\"; as expressões regionais não servem para situar falas no tempo.",
         "C": "O narrador participa da cena (sai, lava o rosto, entra na cozinha); não é mero observador.",
         "D": "Não há nada místico nas personagens femininas; Dona Linda e Dona Flor de Maio são descritas de forma simples.",
         "E": "Quem usa as expressões é o narrador; a escolha serve para caracterizar o ambiente, não gostos linguísticos de uma personagem."},
        "Imagine o mesmo texto com palavras bem formais. Ele ainda pareceria se passar na roça?",
        recs(38),
        [cl(LP, ASP, REG, "Variedade linguística regional e verossimilhança"),
         cl(LP, LIT, REP, "Linguagem regional na construção do ambiente rural")],
        "**Objetivo:** relacionar a variedade linguística ao efeito de sentido no texto.\n\n**O que facilita:** o contraste entre as expressões regionais e o cenário de roça.\n\n**O que dificulta:** \"verossimilhança\" pode ser palavra desconhecida (quer dizer \"parecer verdadeiro\")."
        + inep(38),
        "Peça que a turma reescreva o trecho em linguagem urbana e formal e discuta o que se perde.",
        "Escritores e influenciadores do interior têm usado o falar regional como marca de identidade em livros, podcasts e vídeos.",
        recsp(38),
        fontes(38)),
    "39": mc(
        "Trecho do romance *As pelejas de Ojuara*, de Nei Leandro de Castro. Zé Araújo canta para os curiosos uma canção triste e depois \"emendou com uma valsa mais arretada ainda, **cheia de palavras difíceis, mas bonita que só a gota serena**\". A valsa: \"Seus cabelos tinham a cor / Do sol a irradiar / **Fulvos** raios de amor. / Seus olhos eram **circúnvagos** / Do romantismo azul dos lagos / Mãos **liriais**, uns braços divinais [...] Uma perfeita Vênus.\"\n\nA pergunta: o comentário do narrador relaciona-se ao fato de que a valsa representa que tipo de variedade linguística?",
        "O narrador usa uma fala regional e popular (\"arretada\", \"bonita que só a gota serena\") e estranha as \"palavras difíceis\" da valsa (fulvos, circúnvagos, liriais, Vênus). Esse vocabulário rebuscado é próprio da norma culta e literária, a variedade **detentora de grande prestígio social**. Resposta **A**.",
        {"B": "A valsa é cantada, mas seu vocabulário é erudito, típico da escrita literária, não da fala do dia a dia.",
         "C": "É o contrário: a valsa destoa do ambiente popular da narrativa, e por isso o narrador comenta.",
         "D": "O que chama atenção são as palavras raras, não a sintaxe; as frases da valsa são simples.",
         "E": "A valsa valoriza a forma (palavras raras, sonoridade); o narrador acha bonita mesmo sem entender tudo."},
        "Quem acha as palavras \"difíceis\" é alguém do povo. Que variedade da língua costuma usar palavras como \"fulvos\" e \"liriais\"?",
        recs(39),
        [cl(LP, ASP, REG, "Variedade de prestígio x variedade popular no romance"),
         cl(LP, LIT, REP, "Contraste de registros em As pelejas de Ojuara")],
        "**Objetivo:** reconhecer a variedade linguística de prestígio por contraste com a fala popular.\n\n**O que facilita:** o próprio narrador chama as palavras de \"difíceis\".\n\n**O que dificulta:** B atrai porque a valsa é cantada; D atrai quem confunde vocabulário raro com sintaxe complexa. Foi uma das questões difíceis da prova, segundo os dados do INEP."
        + inep(39),
        "Peça que a turma procure no dicionário as palavras da valsa e reescreva a letra em linguagem do dia a dia.",
        "Letras de valsas e serestas antigas, cheias de palavras raras, continuam vivas nas rodas de seresta do interior do Nordeste.",
        recsp(39),
        fontes(39)),
    "40": mc(
        "Trecho de *Relato de um certo Oriente*, de Milton Hatoum. A lavadeira, uma índia, passa a viver como serviçal respeitada, não mais como escrava, por decisão de Emilie, a matriarca. Mas os irmãos do narrador \"nunca suportaram de bom grado que **uma índia** passasse a comer na mesa da sala, usando os mesmos talheres e pratos\"; \"uma espécie de **asco e repulsa** tingia-lhes o rosto\", recusavam-se a elogiar a comida e sentiam que a presença silenciosa daquela mulher \"impedisse o outro de viver\".\n\nA pergunta: que percepção das relações humanas e sociais o narrador destila nesse fragmento?",
        "Os irmãos sentem nojo de dividir a mesa e os talheres com uma índia que trabalha para a família. O narrador mostra que o preconceito de classe (ela é empregada) e de raça (ela é índia) fala mais alto que a convivência dentro de casa: **predomínio dos estigmas de classe e de raça sobre a intimidade da convivência**. Resposta **A**.",
        {"B": "Quem quebra a regra antiga é Emilie, e o narrador não defende a ética dos irmãos; ele expõe o preconceito deles.",
         "C": "A fartura da mesa aparece na descrição dos pratos, mas não há passado de escassez a superar.",
         "D": "Os irmãos resistem à decisão de Emilie, mas o foco do trecho é o asco deles pela índia, não a revolta contra a mãe.",
         "E": "Não há rancor por ingratidão nem hipocrisia ligada às novas regras."},
        "Por que os irmãos sentem \"asco e repulsa\"? Que palavras do texto mostram quem é a mulher que senta à mesa?",
        recs(40),
        [cl(LP, LIT, "produção literária e processo social", "Preconceito de classe e raça em Relato de um certo Oriente"),
         cl(LP, LIT, REP, "Narrador e tensão familiar em Milton Hatoum")],
        "**Objetivo:** interpretar a crítica social presente num romance contemporâneo.\n\n**O que facilita:** \"escrava\", \"uma índia\", \"asco e repulsa\" deixam claro o preconceito.\n\n**O que dificulta:** D atrai porque os irmãos contrariam a mãe; é preciso ver o motivo da contrariedade."
        + inep(40),
        "Relacione o trecho com a lei que ampliou os direitos das trabalhadoras domésticas (PEC das Domésticas, 2013) e discuta heranças da escravidão no trabalho doméstico.",
        "Casos de trabalho doméstico análogo à escravidão continuam sendo resgatados no Brasil, segundo o Ministério do Trabalho.",
        recsp(40),
        fontes(40)),
    "41": mc(
        "Cartaz publicitário de uma empresa de papel e celulose (*Revista Bolsa*, 1986): foto, de baixo para cima, de uma floresta de árvores altas, finas e retas, com aparência de floresta plantada (como as de eucalipto usadas para celulose). Texto: \"**É DESSA FLORESTA QUE SAI** O CHAPEUZINHO VERMELHO, JOÃO E MARIA, OS IRMÃOS KARAMAZOV, A DAMA DAS CAMÉLIAS E OS TRÊS MOSQUETEIROS.\"\n\nA pergunta: o que visa a combinação de elementos verbais e não verbais?",
        "A empresa corta árvores para fazer papel. O cartaz mostra uma floresta plantada, bonita e em pé, e liga essa madeira aos livros clássicos. Assim, ela **constrói uma imagem positiva de si mesma, associando a exploração (que se apresenta como sustentável) à produção de livros**. Resposta **E**.",
        {"A": "O cartaz não admite prejuízos ao meio ambiente; ao contrário, mostra a floresta em pé.",
         "B": "Os títulos de livros são usados para valorizar o papel da empresa, não para incentivar a leitura.",
         "C": "A empresa se associa às histórias, mas o objetivo não é vender um produto ao consumidor; é melhorar a imagem dela.",
         "D": "O cartaz não fala de desmatamento nem convida à reflexão ambiental."},
        "Quem paga esse anúncio e o que essa empresa faz com as árvores? Por que ela escolheria falar de livros e não de papel higiênico ou embalagens?",
        recs(41, ("eucalipto_br", "analise")),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Publicidade institucional: construção de imagem positiva da empresa"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Imagem de floresta plantada e títulos literários")],
        "**Objetivo:** perceber a intenção de uma publicidade institucional.\n\n**O que facilita:** a palavra \"floresta\" junto de livros famosos.\n\n**O que dificulta:** C e B parecem razoáveis; o aluno precisa notar que o anunciante não vende livros e quer melhorar a própria imagem. A palavra \"alegadamente\" (que se diz, sem comprovar) também confunde. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(41),
        "Peça que a turma procure anúncios atuais de empresas que se dizem \"sustentáveis\" e discuta o que é comprovado e o que é só imagem (o chamado *greenwashing*).",
        "O *greenwashing* (propaganda ambiental enganosa) é alvo de regras de órgãos de autorregulação publicitária e de órgãos de defesa do consumidor.",
        recsp(41, "eucalipto_br"),
        fontes(41)),
    "42": mc(
        "Letra de \"Fim de semana no parque\", dos Racionais MC's: o eu lírico, da favela, vê \"uma caranga do ano / toda equipada\" levando os filhos ao parque, a brinquedos eletrônicos; imagina \"a molecada lá da área [...] jogando bola descalços nas ruas de terra / É, brincam do jeito que dá\". Vê \"aquele clube [...] quadra [...] campo [...] sorveteria, cinema, piscina quente\". E conclui: \"Aqui não vejo nenhum clube poliesportivo / Pra molecada frequentar nenhum incentivo / **O investimento no lazer é muito escasso** / O centro comunitário é um fracasso\".\n\nA pergunta: que realidade social a letra apresenta quanto à distribuição dos espaços de lazer?",
        "A letra compara dois mundos: clubes, piscinas e cinema de um lado; rua de terra e nenhum clube do outro. E aponta a causa: falta investimento e equipamento. Isso **implica condições desiguais de acesso ao lazer, pela falta de infraestrutura e investimentos**. Resposta **D**.",
        {"A": "As crianças da favela brincam \"do jeito que dá\"; o problema não é ausência total de lazer, mas a desigualdade de estrutura entre os bairros.",
         "B": "O lazer é tratado como importante; a letra reclama da falta dele.",
         "C": "Não há desinteresse: a molecada brinca e falta \"incentivo\" público.",
         "E": "Os dois lados fazem atividades práticas (parque, brincadeira de rua); não há oposição entre lazer contemplativo e prático."},
        "A letra compara dois lugares. O que um tem e o outro não tem? E a quem ela atribui a falta?",
        recs(42),
        [cl(EF, PC, "possibilidades de vivência crítica e emancipada do lazer", "Desigualdade de acesso ao lazer nas periferias"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Rap como denúncia social")],
        "**Objetivo:** interpretar a crítica social de um rap sobre lazer.\n\n**O que facilita:** os versos finais nomeiam a falta de investimento.\n\n**O que dificulta:** A também parece certa; a diferença está em \"ausência\" (A) x \"desigualdade\" e \"infraestrutura\" (D)."
        + inep(42),
        "Peça que a turma faça um mapa dos espaços de lazer do bairro (praças, quadras, clubes) e compare com um bairro de renda mais alta da cidade.",
        "O álbum *Sobrevivendo no Inferno*, dos Racionais MC's, entrou na lista de leitura obrigatória do vestibular da Unicamp em 2020.",
        recsp(42),
        fontes(42)),
    "43": mc(
        "Texto I: grafite de Speto no Museu Afro Brasil (2009): figuras em preto e branco, com contornos fortes e recortados: uma mulher com cesto na cabeça, um homem com facão e corrente, um galo, uma igreja, cactos, um rosto de criança. Texto II: Speto é um grafiteiro paulista ligado ao skate e à música; sua arte se fortaleceu em 1999, quando viu de perto, numa turnê com a banda O Rappa por cidades do Norte do Brasil, as referências que trazia havia tempos.\n\nA pergunta: em que se reconhecem os elementos da cultura brasileira no grafite?",
        "O preto e branco chapado, os contornos grossos e as figuras do sertão (cangaço, galo, igreja, cactos) lembram as gravuras dos folhetos de cordel. São **traços marcados pela xilogravura nordestina**. Resposta **D**.",
        {"A": "O grafite é figurativo (pessoas, galo, igreja); não é arte abstrata.",
         "B": "As figuras são tipos do sertão e do cotidiano, não personagens de lendas.",
         "C": "Speto gosta de música, mas o grafite não se inspira em composições; a música só aparece na biografia.",
         "E": "O skate faz parte da vida dele, mas os grafismos do grafite remetem ao cordel, não ao skate."},
        "Você já viu capas de folhetos de cordel? Compare o jeito de desenhar com o grafite.",
        recs(43),
        [cl(ART, ARV, "Artes Visuais", "Grafite de Speto e a xilogravura de cordel"),
         cl(ART, ARV, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte urbana e cultura popular nordestina")],
        "**Objetivo:** reconhecer referências da cultura popular numa obra de arte urbana.\n\n**O que facilita:** o estilo em preto e branco é bem característico. Foi uma das mais fáceis da prova, segundo os dados do INEP.\n\n**O que dificulta:** C e E usam informações do Texto II (música, skate) que não aparecem na obra."
        + inep(43),
        "Leve folhetos de cordel para a sala e peça que a turma faça uma \"xilogravura\" com isopor e tinta, inspirada em figuras do lugar onde vive.",
        "A literatura de cordel foi reconhecida como Patrimônio Cultural Imaterial do Brasil pelo Iphan em 2018.",
        recsp(43),
        fontes(43)),
    "44": mc(
        "Trecho de *Ensaio sobre a cegueira*, de José Saramago: um diálogo sem travessões, sem aspas e sem pontos de interrogação, com as falas separadas só por vírgulas e iniciadas por maiúsculas: \"O homem disse, Está a chover, e depois, Quem é você, Não sou daqui, Anda à procura de comida, Sim, há quatro dias que não comemos [...] Os vossos soldados devem ter sido dos últimos a cegar, toda a gente está cega, Toda a gente, a cidade toda, o país,\".\n\nA pergunta: numa cena de um país atingido por uma epidemia de cegueira, o que faz a violação de certas regras de pontuação?",
        "A pontuação diferente é uma marca conhecida de Saramago: as falas se atropelam, sem marcas visuais, como numa cidade em que ninguém vê ninguém. Ela **singulariza o estilo do autor e auxilia na representação do ambiente caótico**. Resposta **C**.",
        {"A": "Não há incompatibilidade: o romance usa essa pontuação do começo ao fim e funciona.",
         "B": "As maiúsculas marcam o início das falas, e o leitor entende as perguntas pelo contexto; a verossimilhança não é prejudicada.",
         "D": "Não é uma exceção pontual; é uma escolha de estilo que atravessa toda a obra.",
         "E": "O narrador não é pouco escolarizado; a escolha é consciente e literária."},
        "Leia o diálogo em voz alta. Como você descobre quem está falando e quando é pergunta? Que efeito isso cria?",
        recs(44),
        [cl(LP, GRA, "Sintaxe e pontuação", "Pontuação não convencional em Saramago"),
         cl(LP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Estilo e efeito de caos em Ensaio sobre a cegueira")],
        "**Objetivo:** perceber a pontuação como recurso de estilo e de sentido.\n\n**O que facilita:** a pontuação estranha salta aos olhos.\n\n**O que dificulta:** D também diz que é \"exceção às regras\", o que é verdade em parte; mas a alternativa não explica o efeito, que é o que a pergunta pede."
        + inep(44),
        "Peça que a turma reescreva o diálogo com travessões e pontos de interrogação e compare o ritmo das duas versões.",
        "Durante a pandemia de covid-19, *Ensaio sobre a cegueira* voltou às listas de livros mais vendidos por tratar de uma epidemia e do colapso social.",
        recsp(44),
        fontes(44)),
    "45": mc(
        "Texto I: *Cama*, de Robert Rauschenberg (MoMA): um travesseiro, uma colcha de retalhos e um lençol de verdade, pintados com tinta escorrida e pendurados na vertical, como quadro. Texto II: em 1954, Rauschenberg criou o termo *combine* para obras entre a pintura e a escultura; em 1958, os organizadores de um festival em Spoleto (Itália) se recusaram a expor *Cama* e a mandaram para um depósito; o artista dizia temer que alguém quisesse \"se enfiar nela\".\n\nA pergunta: a obra recebeu forte influência de um movimento que se caracterizava por quê?",
        "Pendurar na parede uma cama de verdade é usar um objeto do cotidiano como arte, em lugar inesperado, a mesma ideia dos *ready-mades* de Marcel Duchamp (como o urinol exposto como obra). Isso é próprio do **Dadaísmo**: a **exploração insólita de elementos do cotidiano, dialogando com os ready-mades**. Resposta **B**.",
        {"A": "Dissolução das cores e dos contornos e pintura rápida são marcas do Impressionismo.",
         "C": "Repetição e simplificação máxima são marcas do Minimalismo, posterior e oposto ao excesso de *Cama*.",
         "D": "Tecnologia e dinamismo da vida moderna são marcas do Futurismo.",
         "E": "Geometrização das formas é marca do Cubismo."},
        "O que há de estranho em pendurar uma cama numa parede de museu? Que artista do início do século XX ficou famoso por expor objetos prontos?",
        recs(45),
        [cl(ART, ARV, "Artes Visuais", "Rauschenberg, combines e a herança dadaísta dos ready-mades"),
         cl(ART, ARV, "Conteúdos estruturantes das linguagens artísticas", "Vanguardas: Impressionismo, Futurismo, Cubismo, Dadaísmo, Minimalismo")],
        "**Objetivo:** associar uma obra a características de um movimento de vanguarda.\n\n**O que facilita:** a alternativa B traz a palavra *ready-mades*.\n\n**O que dificulta:** é preciso conhecer as características de cada vanguarda para eliminar as outras alternativas."
        + inep(45),
        "Peça que cada aluno escolha um objeto do dia a dia e o apresente como \"obra\", com título e justificativa, como fariam os dadaístas.",
        "Em 2019, a banana presa com fita adesiva na parede (*Comedian*, de Maurizio Cattelan) reacendeu o debate sobre objetos comuns transformados em arte.",
        recsp(45),
        fontes(45)),
}

salvar(PROVA, F)

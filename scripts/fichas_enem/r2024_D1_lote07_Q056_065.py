#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 56 a 65 (Ciências Humanas).

URLs: Poliedro Resolve (lista de links lida no lote 1) e resultados do WebSearch desta sessão.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D1_CD1"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-1-03-11-2024-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2024"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/primeiro-dia/{s}/"
PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D1_CD1.pdf"
SLUG = {
    56: "o-ritual-brasileiro-apresentado-no-texto-representa-para-seus-adeptos",
    57: "caracteristicas-descritas-no-texto-exibem-importancia-dos-espacos-publicos-para",
    58: "os-textos-indicam-que-pratica-de-acoes-virtuosas-sempre-efetivada-na-polis-ocorre-por-meio-doa",
    59: "de-acordo-com-o-texto-o-legado-das-universidades-medievais-torna-se-um-relevante-patrimonio-histori",
    60: "o-texto-expoe-possibilidade-de-uma-nova-racionalidade-produtiva-por-meio-de-uma-gestao-territorial",
    61: "o-texto-apresenta-uma-reflexao-da-personagem-acerca-de-um-problema-caracteristico-da-filosofia-conte",
    62: "ao-comparar-os-textos-conclui-se-que-eles-apresentam-posicionamentos-filosoficos",
    63: "ao-analisar-consequencias-da-dinamica-apresentada-no-texto-autoras-destacam",
    64: "os-textos-indicam-participacao-de-artistas-e-intelectuais-brasileiros-em-defesa-doa",
    65: "de-acordo-com-o-texto-o-processo-apresentado-contribuiu-para",
}
FIL = "Filosofia: períodos e temas (complemento)"
SOC = "Sociologia: conceitos e temas (complemento)"
HIST = "História: períodos e historiografia (complemento)"

for n in range(56, 66):
    novo(f"pol{n}", f"Resolução comentada da questão {n} (caderno azul) - Poliedro Resolve", POL.format(n=n), "comentario")
    novo(f"desc{n}", f"Questão {n} da prova azul do 1º dia do ENEM 2024 - Descomplica", DESC.format(s=SLUG[n]), "comentario")
novo("prova24_d1", "Caderno azul do 1º dia do ENEM 2024 (PDF oficial do INEP)", PDF, "dados")
novo("two_dogmas", "Two Dogmas of Empiricism, ensaio de Quine (Wikipédia em inglês)", "https://en.wikipedia.org/wiki/Two_Dogmas_of_Empiricism", "wikipedia")
novo("ass62", "Questão 62 do caderno azul do ENEM 2024 - Plataforma Assaad", "https://plataformaassaad.com.br/questao-62-caderno-azul-do-enem-2024/", "comentario")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {nivel} (nota equivalente {nota}).{extra}"


def pol(n):
    return POL.format(n=n)


def desc(n):
    return DESC.format(s=SLUG[n])


F = {
    "56": mc(
        "Texto etnográfico sobre o **axexê**, ritual fúnebre do candomblé, descrito como \"rito de passagem\". No 1º dia, uma panela de barro no centro do barracão representa o **espírito do morto**; quem dança deposita moedas e, ao redor, há milho branco, mel, água, acaçás, cachaça. No 2º dia, os ogãs batem com varas de bambu nos beirais das casas até o portão. No 3º dia, as quatro pessoas mais influentes do culto carregam um lençol que parece conter um corpo, mas são **folhas verdes**, derramadas sobre uma pessoa.\n\nA pergunta: o que esse ritual representa para seus adeptos?",
        "O axexê é o rito com que a comunidade se despede de um de seus membros mortos. Os gestos são repetidos segundo a tradição e envolvem todo o grupo (os que dançam, os ogãs, os mais influentes). Ao realizá-lo, o grupo **lembra o morto e reafirma suas tradições**. Para os adeptos, o ritual representa a **manutenção de uma memória coletiva**. Resposta **A**.",
        {"B": "O ritual **afirma** a identidade do grupo; não a contesta.",
         "C": "O que se homenageia é o espírito de uma **pessoa morta**, não uma divindade; e não há sacrifício (imolação) de divindade.",
         "D": "\"Pagão\" é um rótulo externo, de origem cristã, para religiões não cristãs; não é assim que os adeptos veem o próprio ritual.",
         "E": "Não há nada sobre revolta ou conflito social no texto."},
        "Rituais religiosos e funerários costumam servir para **unir o grupo e preservar a memória**. Desconfie de alternativas com termos de fora da religião (\"pagão\") ou que inventam conflitos.",
        [rec("desc56", "correta", "Descomplica"), rec("pol56", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", "Diversidade cultural, conflitos e vida em sociedade", "História cultural dos povos africanos", "Axexê: rito fúnebre do candomblé"),
         cl("Sociologia", "Diversidade cultural, conflitos e vida em sociedade", "Cultura Material e imaterial", "Ritual religioso e memória coletiva")],
        "**Objetivo:** reconhecer a função social de um ritual religioso de matriz africana (H2).\n\n**O que facilita:** a descrição mostra a participação de toda a comunidade.\n\n**O que dificulta:** o vocabulário (ogãs, acaçás, axexê) pode intimidar; C e D usam termos religiosos para confundir.\n\n" + inep("H2", "mediana", 638),
        "Compare o axexê com outros rituais fúnebres (velório cristão, Dia de Finados, rituais indígenas): o que há em comum na função de lembrar e despedir? Trabalhe o respeito às religiões de matriz africana.",
        "A intolerância religiosa contra o candomblé e a umbanda é tema de denúncias e de políticas públicas no Brasil; o reconhecimento de terreiros como patrimônio cultural vem crescendo.",
        recp("desc56", "pol56"),
        (desc(56), pol(56), PDF)),
    "57": mc(
        "Trecho do geógrafo Paulo Cesar da Costa Gomes. Espaços públicos não são produtos acabados que trariam consenso e igualdade perfeita. São **lugares onde os problemas aparecem e viram debate**, diálogo, possibilidade de ajuste e compromissos. Por isso, não anulam os conflitos; são **canais de comunicação e de visibilidade de oposições**.\n\nA pergunta: as características descritas mostram a importância dos espaços públicos para quê?",
        "Debate, diálogo, visibilidade dos conflitos e possibilidade de acordo são o coração da **democracia**: ela não elimina as divergências, mas cria lugar para que apareçam e sejam negociadas. Os espaços públicos são importantes para a **construção da democracia**. Resposta **D**.",
        {"A": "Praças e parques servem ao lazer, mas o texto fala de **debate e conflito**, não de diversão.",
         "B": "O texto não fala de vigiar a sociedade; fala de dar visibilidade a opiniões opostas.",
         "C": "O texto diz que os espaços públicos **não anulam** os conflitos.",
         "E": "Não há menção a trabalho."},
        "Palavras como **debate, diálogo, conflito, visibilidade de oposições** formam o vocabulário da democracia. Quando aparecem juntas, a resposta costuma estar aí.",
        [rec("desc57", "correta", "Descomplica"), rec("pol57", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Geografia", "Formas de organização social, movimentos sociais, pensamento político e ação do Estado", "Vida urbana", "Espaço público como lugar do debate democrático"),
         cl("Sociologia", SOC, "Poder, Estado e cidadania", "Democracia e visibilidade dos conflitos")],
        "**Objetivo:** relacionar o espaço público à vida democrática (H15).\n\n**O que facilita:** o vocabulário do texto.\n\n**O que dificulta:** quase nada; A atrai quem pensa só em praças e parques.\n\n" + inep("H15", "facílima", 516),
        "Peça que a turma mapeie os espaços públicos da cidade usados para manifestações, assembleias e eventos. Discuta o que acontece com a democracia quando esses espaços são cercados ou privatizados.",
        "Manifestações em praças e avenidas, assim como debates sobre a privatização de parques, mostram a disputa pelos espaços públicos nas cidades brasileiras.",
        recp("desc57", "pol57"),
        (desc(57), pol(57), PDF)),
    "58": mc(
        "**Texto I** (Monja Coen e Clóvis de Barros Filho): para Aristóteles, a felicidade estava ligada ao respeito pela própria natureza; daí o conceito de **excelência**: tirar de si, ao longo da vida, em forma de conduta, comportamento e disposição, o melhor que a natureza permite.\n**Texto II** (Marco Zingano): a **eudaimonia** (felicidade) é uma **atividade**, não um estado psicológico: uma atividade da alma com base na **virtude moral**, que é uma disposição ligada à deliberação e à **prudência**. A ética de Aristóteles busca explicar o que é **agir bem**.\n\nA pergunta: segundo os textos, como se dá a prática de ações virtuosas na pólis?",
        "Para Aristóteles, virtude não é teoria: é **disposição adquirida pela prática**, que se aperfeiçoa ao longo da vida com a ajuda da prudência. Os textos falam em \"performance, conduta, comportamento\" e em \"agir bem\". A prática virtuosa acontece por meio do **aperfeiçoamento das condutas humanas**. Resposta **D**.",
        {"A": "A teoria das formas (ou ideias) é de **Platão**, não de Aristóteles, e não aparece nos textos.",
         "B": "A razão participa (deliberação, prudência), mas o foco dos textos é a **ação**, não identificar princípios racionais.",
         "C": "Retórica não é mencionada; a virtude não depende de técnicas de discurso.",
         "E": "A eudaimonia é definida como atividade, não como conhecimento de verdades; conhecer não basta para ser virtuoso."},
        "Para Aristóteles, **virtude = hábito + prática + prudência**. Alternativas que reduzem a ética ao conhecimento teórico costumam ser armadilhas (e lembram Platão ou Sócrates).",
        [rec("desc58", "correta", "Descomplica"), rec("pol58", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Filosofia", FIL, "Ética e moral", "Eudaimonia e virtude como prática em Aristóteles"),
         cl("Filosofia", FIL, "Filosofia antiga", "Excelência (areté) e prudência (phronesis)")],
        "**Objetivo:** reconhecer a concepção aristotélica de virtude (H23).\n\n**O que facilita:** os dois textos falam em conduta e ação.\n\n**O que dificulta:** A, B e E usam termos filosóficos que parecem sofisticados; é preciso saber que a ética de Aristóteles é prática.\n\n" + inep("H23", "mediana", 604),
        "Compare Sócrates (\"virtude é conhecimento\") e Aristóteles (\"virtude se adquire pelo hábito\"). Peça que os alunos deem exemplos de virtudes que se aprendem praticando (coragem, generosidade).",
        "O debate sobre formar o caráter pela prática (e não só por regras) aparece em discussões sobre educação socioemocional nas escolas.",
        recp("desc58", "pol58"),
        (desc(58), pol(58), PDF)),
    "59": mc(
        "Trecho do historiador Hastings Rashdall: as instituições que a Idade Média nos deixou valem mais que suas catedrais. A **universidade** é uma instituição medieval, assim como a monarquia constitucional, os parlamentos e o júri. As universidades e o que produziram são \"a grande realização da Idade Média na esfera **intelectual**\".\n\nA pergunta: por que o legado das universidades medievais é um patrimônio histórico-cultural relevante?",
        "A universidade nasce da **tradição** medieval (é uma instituição herdada, que dura até hoje) e é o lugar da produção do **conhecimento**, \"a grande realização na esfera intelectual\". Seu legado vale por **agregar tradição e conhecimento científico**. Resposta **E**.",
        {"A": "O texto não fala de currículo ou método padronizados.",
         "B": "O texto não fala de rejeitar o Oriente; na verdade, as universidades medievais estudaram textos transmitidos por sábios árabes.",
         "C": "A universidade não tinha função comercial; seu valor é intelectual.",
         "D": "O texto não fala em valores ecumênicos (união entre religiões)."},
        "Quando o texto compara a universidade a outras **instituições** que chegaram até hoje, ele está falando de tradição. Junte isso à \"esfera intelectual\".",
        [rec("desc59", "correta", "Descomplica"), rec("pol59", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", HIST, "Idade Média", "Universidades medievais como legado intelectual"),
         cl("História", "Diversidade cultural, conflitos e vida em sociedade", "Cultura Material e imaterial", "Instituições como patrimônio histórico-cultural")],
        "**Objetivo:** reconhecer o legado de uma instituição medieval como patrimônio (H3).\n\n**O que facilita:** o texto valoriza a dimensão intelectual.\n\n**O que dificulta:** quem tem a imagem da Idade Média como \"idade das trevas\" pode estranhar o elogio.\n\n" + inep("H3", "fácil", 530),
        "Mostre a lista das primeiras universidades (Bolonha, Paris, Oxford) e discuta a ideia de \"Idade das Trevas\": que heranças medievais usamos até hoje?",
        "Universidades fundadas na Idade Média continuam funcionando, como as de Bolonha, Paris e Oxford, e o debate sobre o papel da universidade na produção de ciência segue atual.",
        recp("desc59", "pol59"),
        (desc(59), pol(59), PDF)),
    "60": mc(
        "Trecho de **Enrique Leff** (*Discursos sustentáveis*). Há lutas sociais de \"reapropriação cultural da natureza\", como a dos **seringueiros** no Brasil: da luta sindical pela comercialização da borracha, eles **inventaram o conceito de reserva extrativista** e avançam para uma nova racionalidade produtiva, mostrando que é possível viver bem em harmonia com a natureza. O novo planeta seria feito desses **territórios produtivos**, que potencializam a produtividade ecológica.\n\nA pergunta: em que se baseia essa gestão territorial?",
        "A ideia central é que **os próprios moradores** (os seringueiros) criaram a solução, a partir de seus valores e de seu território. É uma gestão que nasce do lugar, não imposta de fora. Ela se baseia na **conexão de valores fundamentados por decisões locais**. Resposta **B**.",
        {"A": "O texto não fala de integrar mercados regionais; ao contrário, propõe uma racionalidade diferente da do mercado.",
         "C": "Não há unificação de preços nacionais; a proposta é territorial e local.",
         "D": "A reserva extrativista foi criada pelos seringueiros, não por regras de instituições mundiais.",
         "E": "As tradições são valorizadas, mas **não** orientadas por determinações globais; o texto destaca a origem local."},
        "Repare quem **inventou** a solução no texto: os seringueiros. Alternativas que colocam a decisão em instâncias externas (nacionais, mundiais, globais) contrariam essa ideia.",
        [rec("desc60", "correta", "Descomplica"), rec("pol60", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Geografia", "Os domínios naturais e a relação do ser humano com o ambiente", "Origem e evolução do conceito de sustentabilidade", "Reservas extrativistas e racionalidade ambiental (Leff)"),
         cl("Geografia", "Características e transformações das estruturas produtivas", "Produção e transformação dos espaços agrários", "Seringueiros e gestão territorial local")],
        "**Objetivo:** reconhecer propostas de gestão territorial sustentável (H30).\n\n**O que facilita:** a ênfase na invenção feita pelos seringueiros.\n\n**O que dificulta:** as alternativas são abstratas e parecidas; é preciso focar na escala (local × global).\n\n" + inep("H30", "mediana", 631),
        "Apresente a história de Chico Mendes e da criação das reservas extrativistas no Acre. Discuta como uma luta sindical virou uma proposta ambiental.",
        "As reservas extrativistas seguem como unidades de conservação na Amazônia; o tema do desenvolvimento sustentável com populações tradicionais esteve em evidência com a COP30, realizada em Belém.",
        recp("desc60", "pol60"),
        (desc(60), pol(60), PDF)),
    "61": mc(
        "Trecho de *A culpa é das estrelas*, de **John Green**. A narradora, uma jovem com câncer, diz: \"Eu sentia falta do futuro\". Sabia que nunca envelheceria e que provavelmente nunca mais veria o oceano do alto de um avião; poderia imaginá-lo e lembrar dele, mas não vê-lo de novo. Conclui que a ambição humana nunca se sacia, porque sempre parece que tudo poderia ser feito melhor e de novo.\n\nA pergunta: que problema da filosofia contemporânea a personagem reflete?",
        "O centro do trecho é a consciência de que **a vida acaba**: ela não vai envelhecer, não vai repetir experiências, o futuro lhe falta. Esse é o tema da **finitude humana**, central para pensadores contemporâneos como os existencialistas (Heidegger, Sartre). Resposta **B**.",
        {"A": "A personagem não discute certo e errado; fala do fim da vida.",
         "C": "Ela consegue expressar o que sente; o texto não trata dos limites da linguagem.",
         "D": "\"Pressuposição existencial\" é um termo da lógica; o trecho não trata disso, embora a palavra \"existencial\" possa confundir.",
         "E": "O texto não discute se o conhecimento é objetivo; trata da experiência pessoal diante da morte."},
        "\"Nunca envelheceria\", \"nunca mais\", \"sentia falta do futuro\": quando o texto gira em torno de **limite de tempo e morte**, o tema filosófico é a finitude.",
        [rec("desc61", "correta", "Descomplica"), rec("pol61", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Filosofia", FIL, "Filosofia contemporânea", "Finitude humana em A culpa é das estrelas"),
         cl("Filosofia", FIL, "Ética e moral", "Sentido da vida diante da morte")],
        "**Objetivo:** reconhecer um tema filosófico num texto literário (H11).\n\n**O que facilita:** a ideia de morte próxima é clara.\n\n**O que dificulta:** D usa a palavra \"existencial\" e pode atrair quem associa o tema ao existencialismo.\n\n" + inep("H11", "mediana", 616),
        "Relacione o trecho com a ideia de \"ser-para-a-morte\" de Heidegger e com o *carpe diem*. Peça que os alunos escrevam o que fariam se soubessem que o tempo é curto.",
        "O livro de John Green virou filme e é muito lido por adolescentes; a doença e a morte na juventude são temas recorrentes na literatura jovem.",
        recp("desc61", "pol61"),
        (desc(61), pol(61), PDF)),
    "62": mc(
        "**Texto I** (W. V. O. **Quine**, *Dois dogmas do empirismo*): o empirismo moderno foi condicionado por dois \"dogmas\": (1) a divisão entre verdades **analíticas** (fundadas em significados) e **sintéticas** (fundadas em fatos); (2) o **reducionismo**: todo enunciado significativo equivaleria a uma construção lógica sobre termos da experiência imediata.\n**Texto II** (Rudolf **Carnap**): (1) só enunciados com **conteúdo factual** são teoricamente significativos; enunciados que não podem ser fundamentados pela experiência carecem de significado; (2) as ciências empíricas usam só o conteúdo empírico; (3) a filosofia usa um conceito não empírico da realidade.\n\nA pergunta: em relação a quê os textos divergem?",
        "Carnap defende um critério para decidir quando um enunciado **tem significado** (ser verificável pela experiência). Quine chama exatamente essas ideias de \"dogmas\" e as critica. A discussão é sobre **o que faz uma frase ter sentido e valor de conhecimento**: o **estatuto epistemológico da linguagem**. Resposta **A**.",
        {"B": "Nenhum dos textos fala de moral.",
         "C": "Carnap tem críticas conhecidas à metafísica, e por isso C atrai; mas os textos não discutem o **conteúdo** da metafísica. Discutem o critério de significado dos enunciados.",
         "D": "Os textos não discutem o que existe (ontologia), e sim quando enunciados têm significado.",
         "E": "Não há nada sobre arte ou estética."},
        "Palavras como **enunciado**, **significado**, **analítico/sintético** apontam para a **filosofia da linguagem** ligada ao conhecimento. Fique nelas antes de pensar em metafísica.",
        [rec("desc62", "correta", "Descomplica"), rec("ass62", "C", "Plataforma Assaad"), rec("two_dogmas", "analise")],
        [cl("Filosofia", FIL, "Filosofia da linguagem", "Quine × Carnap: critério de significado e distinção analítico/sintético"),
         cl("Filosofia", FIL, "Teoria do conhecimento", "Empirismo lógico e sua crítica")],
        "**Objetivo:** comparar posições filosóficas sobre linguagem e conhecimento (H4).\n\n**O que facilita:** os dois textos usam o mesmo vocabulário (enunciado, significado, experiência).\n\n**O que dificulta:** tema técnico, pouco trabalhado no ensino médio, e uma alternativa muito atraente (C). O INEP classificou a questão como \"impossível\", com nota equivalente 1753, valor muito acima das demais; isso indica que quase ninguém acertou acima do acaso.\n\n**Armadilha principal:** marcar C por lembrar que os positivistas lógicos atacavam a metafísica.\n\n" + inep("H4", "impossível", 1753),
        "Explique com exemplos a diferença entre \"todo solteiro é não casado\" (analítico) e \"está chovendo\" (sintético). Depois mostre como o critério de Carnap descartaria frases como \"o nada nadifica\".",
        "Discussões sobre o que conta como afirmação verificável voltam no debate sobre desinformação e checagem de fatos.",
        recp("desc62", "ass62", "two_dogmas"),
        (desc(62), "https://plataformaassaad.com.br/questao-62-caderno-azul-do-enem-2024/", PDF)),
    "63": mc(
        "Texto de sociologia sobre a **indústria cultural**: ela abandona a reflexão, uma das principais atividades provocadas pela arte. Seria \"uma **isca** que ilude os indivíduos\", com o sonho de que são livres, originais e únicos, quando na verdade os trata \"como **servos** e partes de uma **massa homogênea**\".\n\nA pergunta: que importância as autoras destacam para o conceito?",
        "Se a indústria cultural ilude as pessoas, as torna homogêneas e as trata como servos, ela funciona para **manter as pessoas sob controle**, sem reflexão crítica. O conceito (dos frankfurtianos Adorno e Horkheimer) serve para analisar a indústria cultural como **mecanismo de controle social**. Resposta **B**.",
        {"A": "A indústria cultural impede a reflexão; não serve à luta coletiva.",
         "C": "Não é uma instituição de interesse público; é uma indústria que visa ao lucro.",
         "D": "Ela é feita por empresas privadas, mas o texto destaca o **efeito** sobre as pessoas, não a forma de organização das empresas.",
         "E": "O controle descrito vem da produção cultural em massa, de caráter comercial, e não do Estado."},
        "Ilusão de liberdade + massa homogênea + servidão = **controle**. Cuidado com alternativas que atribuem esse controle ao Estado: na teoria da indústria cultural, ele vem do mercado.",
        [rec("desc63", "correta", "Descomplica"), rec("pol63", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Sociologia", SOC, "Indústria cultural e meios de comunicação", "Indústria cultural como controle social (Escola de Frankfurt)"),
         cl("Filosofia", FIL, "Filosofia contemporânea", "Adorno e Horkheimer: crítica à cultura de massa")],
        "**Objetivo:** reconhecer o conceito de indústria cultural e seus efeitos (H21).\n\n**O que facilita:** palavras fortes (isca, ilude, servos).\n\n**O que dificulta:** E atrai quem associa controle ao Estado.\n\n" + inep("H21", "fácil", 578),
        "Peça que os alunos analisem um produto cultural de sucesso (série, música, reality) e discutam se ele estimula reflexão ou reforça padrões. Leve o debate também para os algoritmos das plataformas.",
        "Plataformas de *streaming* e redes sociais que recomendam conteúdo por algoritmo renovaram o debate sobre padronização do gosto e cultura de massa.",
        recp("desc63", "pol63"),
        (desc(63), pol(63), PDF)),
    "64": mc(
        "**Texto I**: **Chiquinha Gonzaga**, neta de uma escravizada alforriada, foi uma das primeiras mulheres de destaque na música popular brasileira (*Ó abre alas*, o tango *Gaúcho*) e atuou em defesa dos direitos das mulheres e **pelo fim da escravatura**.\n**Texto II**: **Castro Alves** escreveu a peça *Gonzaga* (1867), com dois escravizados como núcleo dramático, e talvez o maior conjunto de **poemas antiescravistas** do Romantismo (*Os escravos*, com *Vozes d'África* e *Navio negreiro*).\n\nA pergunta: os textos indicam a participação de artistas em defesa de quê?",
        "Os dois artistas atuaram **contra a escravidão**: Chiquinha pelo fim da escravatura; Castro Alves com poemas antiescravistas. Os textos indicam a participação de artistas e intelectuais no **movimento abolicionista**. Resposta **C**.",
        {"A": "O integralismo é um movimento de extrema direita dos anos 1930, muito depois da abolição (1888).",
         "B": "Castro Alves é romântico, não realista; e o ponto comum não é uma escola literária.",
         "D": "Os textos falam de pessoas escravizadas de origem africana, não de políticas para indígenas.",
         "E": "O nacional-desenvolvimentismo é do século XX (anos 1950)."},
        "Situe as datas: Castro Alves (anos 1860-70), Chiquinha (fim do século XIX). Nesse período, a grande causa social no Brasil era a **abolição**.",
        [rec("desc64", "correta", "Descomplica"), rec("pol64", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", "Formas de organização social, movimentos sociais, pensamento político e ação do Estado", "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Abolicionismo: Chiquinha Gonzaga e Castro Alves"),
         cl("História", HIST, "Brasil Império", "Arte e literatura na campanha abolicionista")],
        "**Objetivo:** reconhecer a participação de artistas em movimentos sociais (H15).\n\n**O que facilita:** os textos dizem \"fim da escravatura\" e \"antiescravistas\".\n\n**O que dificulta:** quase nada; as outras alternativas são de outras épocas.\n\n" + inep("H15", "fácil", 538),
        "Leia *Navio negreiro* em voz alta e ouça *Ó abre alas*. Discuta o papel da arte em campanhas políticas, ontem e hoje.",
        "Chiquinha Gonzaga é homenageada no Dia Nacional da Música Popular Brasileira (data de seu nascimento, 17 de outubro).",
        recp("desc64", "pol64"),
        (desc(64), pol(64), PDF)),
    "65": mc(
        "Trecho de **Stuart Hall** (*A identidade cultural na pós-modernidade*): a **globalização** contesta e desloca as identidades centradas e \"fechadas\" de uma cultura nacional. Ela tem um **efeito pluralizante**, produzindo novas posições de identificação e tornando as identidades \"mais posicionais, **mais políticas**, mais plurais e diversas; menos fixas\".\n\nA pergunta: para que esse processo contribuiu?",
        "Se as identidades ficam mais plurais e mais **políticas**, grupos antes escondidos sob uma identidade nacional única (mulheres, negros, LGBTQIA+, povos indígenas, imigrantes) ganham espaço para afirmar suas diferenças e reivindicações. O processo contribuiu para **fortalecer as pautas das minorias**. Resposta **D**.",
        {"A": "O texto não fala de renda.",
         "B": "As identidades mudam, mas o texto não diz que os valores morais foram abandonados.",
         "C": "Mais pluralidade não significa que a igualdade racial já foi **estabelecida**; isso seria uma conclusão exagerada.",
         "E": "O texto não trata de migrações."},
        "Identidades \"mais políticas e plurais\" = mais grupos reivindicando reconhecimento. Cuidado com alternativas que tratam um processo em andamento como resultado concluído (\"estabelecer a igualdade\").",
        [rec("desc65", "correta", "Descomplica"), rec("pol65", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Sociologia", SOC, "Cultura, identidade e alteridade", "Stuart Hall: globalização e pluralização das identidades"),
         cl("Geografia", "Características e transformações das estruturas produtivas", "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Efeitos culturais da globalização")],
        "**Objetivo:** reconhecer efeitos da globalização sobre identidades (H10).\n\n**O que facilita:** a palavra \"políticas\" no texto.\n\n**O que dificulta:** C parece positiva, mas exagera o efeito.\n\n" + inep("H10", "fácil", 565),
        "Peça que os alunos listem identidades com as quais se identificam (regional, religiosa, de gênero, musical, de torcida) e discutam como a internet e a globalização ampliaram essas possibilidades.",
        "Debates sobre representatividade em filmes, novelas, empresas e na política mostram a força das pautas de grupos antes invisibilizados.",
        recp("desc65", "pol65"),
        (desc(65), pol(65), PDF)),
}

if __name__ == "__main__":
    salvar(PROVA, F)

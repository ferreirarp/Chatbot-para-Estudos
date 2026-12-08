#!/usr/bin/env python3
"""ENEM 2020, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 66 a 77."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_regular_D1_CD1"
GEO, HIS, SOC, FIL = "Geografia", "História", "Sociologia", "Filosofia"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2020/primeiro-dia/{s}/"

SLUG = {
    66: "caracteristica-apresentada-dessa-manifestacao-popular-resulta-seguinte-processo-socio-historico",
    68: "de-acordo-com-o-texto-novos-estudos-tem-valorizado-historia-individuo-por-se-construir",
    67: "os-aspectos-fisicos-apresentados-originam-se-da-atuacao-da-forca-natural-de",
    69: "no-contexto-pensamento-politico-ideia-apresentada-mostra-se-consoante-oa",
    70: "o-acontecimento-historico-mencionado-no-texto-de-salustio-datado-de-c-manteve-correspondencia",
    71: "no-contexto-das-distintas-formas-de-apropriacao-da-terra-o-poema-de-cora-coralina-valoriza",
    72: "o-genero-de-escrita-aludido-no-texto-e-o",
    73: "como-signatario-da-declaracao-citada-o-brasil-comprometeu-se-com-elaboracao-de-politicas",
    74: "os-textos-mostram-se-alinhados-um-entretenimento-acerca-da-ideia-de-conhecimento",
    75: "na-analise-contida-no-texto-representacao-cartografica-da-america-foi-marcada-por",
    76: "o-texto-tematiza-o-papel-desempenhado-por-uma-norma-na-criacao-de-um-ambiente-propicio-aoa",
    77: "no-fragmento-aristoteles-promove-uma-reflexao-que-associa-dois-elementos-essenciais-discussao",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
# páginas da Plataforma Assaad que a busca associou a cada questão
ASS = {66: "https://plataformaassaad.com.br/?p=11594", 68: "https://plataformaassaad.com.br/?p=11693",
       69: "https://plataformaassaad.com.br/?p=11695", 70: "https://plataformaassaad.com.br/?p=11698",
       73: "https://plataformaassaad.com.br/?p=11838", 75: "https://plataformaassaad.com.br/?p=11880",
       76: "https://plataformaassaad.com.br/?p=11882", 77: "https://plataformaassaad.com.br/?p=11885"}
for k, u in ASS.items():
    novo(f"ass{k}", f"Questão {k}: resolução comentada (Plataforma Assaad)", u, "comentario")
AG70 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/historia/antiga/03-enem-2020-com-efeito-ate-a-destruicao-de-cartago-o-povo-e-o-senado-romano-governavam-a-republica-e.php"
novo("agatha70", "Questão 70: resolução comentada (Projeto Agatha Edu)", AG70, "comentario")
RAWLS = "https://descomplica.com.br/d/vs/aula/john-rawls-e-a-justica/"
novo("rawls", "Aula: John Rawls e a justiça (Descomplica, exclusiva para alunos)", RAWLS, "video")


def fontes(k, *extra):
    base = ((DESC.format(s=SLUG[k]),) if k in SLUG else ()) + ((ASS[k],) if k in ASS else ())
    return base + tuple(extra)


F = {
    "66": mc(
        "O texto (da EBC) conta que um dos resquícios franceses na **quadrilha** junina são os comandos do marcador, que anuncia os passos. Termos franceses foram abrasileirados: **saruê** (de *soirée*, reunião social noturna: todos ao centro), **anarriê** (*en arrière*, para trás) e **anavã** (*en avant*, para frente).\n\nA pergunta: essa característica da manifestação popular resulta de qual processo sócio-histórico?",
        "A quadrilha veio das danças de salão europeias (a *quadrille* francesa) e foi adotada e transformada no Brasil, inclusive nas palavras, que ganharam pronúncia e grafia brasileiras. É a **apropriação de práticas estrangeiras**. Resposta **E**.",
        {"A": "A quadrilha não é arte erudita que foi massificada; é uma dança de salão que virou festa popular. O texto destaca a origem estrangeira, não a passagem do erudito ao popular.",
         "B": "Os termos franceses foram mantidos e adaptados, não rejeitados.",
         "C": "Nada no texto fala de rituais religiosos que perderam esse caráter.",
         "D": "Não há restauração de costumes antigos; há adaptação de algo vindo de fora."},
        "Repare nos pares de palavras (soirée → saruê): algo **de fora** foi **adaptado** aqui. Isso é apropriação cultural.",
        [rec("desc66", "correta", "Descomplica"), rec("ass66", "analise", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Quadrilha junina: termos franceses abrasileirados"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Festas juninas e circulação cultural entre Europa e Brasil")],
        "**Objetivo:** reconhecer um processo de apropriação cultural numa manifestação popular.\n\n**O que facilita:** o texto mostra a origem francesa de cada termo.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n**Fontes:** a resolução da Descomplica indica a letra E, a mesma do gabarito oficial; também consultamos a análise da Plataforma Assaad. Conferimos por dois caminhos: (1) pelo texto, que só fala de origem estrangeira e adaptação dos termos; (2) por eliminação, já que A, B, C e D descrevem processos que o texto não menciona. Os dois também levam à letra E.\n\n**Dados do INEP:** habilidade H3 de Ciências Humanas; dificuldade facílima (nota equivalente 497).",
        "Peça que a turma brinque de marcador de quadrilha e, depois, pesquise a origem de outros comandos (\"balancê\", \"tour\").",
        "As festas juninas, especialmente no Nordeste (Campina Grande, Caruaru), movimentam o turismo; o forró foi reconhecido como Patrimônio Cultural do Brasil pelo IPHAN em 2021.",
        recp("desc66", "ass66"),
        fontes(66)),
    "67": mc(
        "O mapa mostra o leste da África com o **Vale da Grande Fenda** (linhas tracejadas que descem da região do Mar Vermelho até o sul) e vários **vulcões** ao longo dele.\n\nA pergunta: esses aspectos físicos se originam da atuação de qual força natural?",
        "O Vale da Grande Fenda se forma onde a crosta está sendo **esticada e rasgada**: placas se afastam, o terreno afunda em vales e o magma sobe, formando vulcões. Esse processo é o **rifteamento da crosta terrestre** (*rift* = fenda). Resposta **B**.",
        {"A": "A colisão de placas forma montanhas dobradas (como o Himalaia), não fendas.",
         "C": "Subducção acontece quando uma placa oceânica mergulha sob outra; o Vale da Grande Fenda fica no interior do continente.",
         "D": "O mapa mostra um vale (afundamento), não cadeias de montanhas.",
         "E": "Metamorfismo é a transformação de rochas por calor e pressão; não forma vales nem explica os vulcões."},
        "Vale + vulcões no meio de um continente = placas **se afastando** (rifte). Colisão = montanhas.",
        [rec("desc67", "correta", "Descomplica")],
        [cl(GEO, NAT, "Estrutura interna da terra", "Rifteamento no leste africano: Vale da Grande Fenda e vulcanismo")],
        "**Objetivo:** relacionar formas de relevo a processos tectônicos.\n\n**O que facilita:** a legenda indica fenda e vulcões.\n\n**O que dificulta:** o termo \"rifteamento\" é pouco usado; muitos alunos marcam A ou C por associar vulcões a choque de placas. Pela nota do INEP, foi uma das questões mais difíceis do 1º dia.\n\n**Dados do INEP:** habilidade H30 de Ciências Humanas; dificuldade classificada como impossível (nota equivalente 864).\n\n**Fontes:** só encontramos a resolução da Descomplica; o gabarito oficial confirma a letra B.",
        "Use duas folhas de papel sobre a mesa e afaste-as devagar para mostrar o rifte; depois empurre uma contra a outra para mostrar a colisão. Compare o resultado.",
        "Geólogos estimam que, em milhões de anos, o leste africano poderá se separar do resto do continente; uma grande rachadura aberta no Quênia em 2018 chamou atenção para o tema.",
        recp("desc67"),
        fontes(67)),
    "68": mc(
        "Mary Del Priore diz que a **biografia histórica** voltou a ser valorizada, incorporando as conquistas da história social e cultural. Mas não se trata mais de contar a vida dos grandes nomes como \"vida de santo\", sem problemas; trata-se de examinar os atores, **célebres ou não**, como \"testemunhas\", \"reflexos\" e \"reveladores de uma época\".\n\nA pergunta: por que novos estudos valorizam a história do indivíduo?",
        "Se pessoas comuns também são \"reveladoras de uma época\", a vida delas mostra como se vivia: trabalho, família, crenças, costumes. A biografia permite **acesso ao cotidiano das comunidades**. Resposta **D**.",
        {"A": "O positivismo privilegiava grandes fatos e grandes nomes, documentos oficiais; o texto se afasta disso.",
         "B": "O texto inclui atores \"célebres ou não\"; não se limita às elites.",
         "C": "O texto rejeita a biografia heroica (\"hagiográfica\").",
         "E": "\"Vida de santo\" é usado como crítica a um tipo de biografia, não como objetivo de estudar o divino."},
        "Atenção à expressão \"célebres **ou não**\" e a \"reveladores de uma época\": o indivíduo comum ajuda a ver o dia a dia de um tempo.",
        [rec("desc68", "correta", "Descomplica"), rec("ass68", "analise", "Plataforma Assaad")],
        [cl(HIS, HISC, "Historiografia e fontes históricas", "Nova biografia histórica e história do cotidiano")],
        "**Objetivo:** compreender uma mudança na forma de escrever a história (a nova biografia).\n\n**O que facilita:** o texto nega claramente a biografia heroica.\n\n**O que dificulta:** o vocabulário (\"hagiográfico\", \"aquisições da história social\").\n\n**Fontes:** a resolução da Descomplica indica a letra D, a mesma do gabarito oficial; também consultamos a análise da Plataforma Assaad. Conferimos por dois caminhos: (1) pela frase final do texto (atores comuns como \"reveladores de uma época\"); (2) por eliminação, já que A, B e C descrevem justamente a biografia tradicional que o texto critica e E confunde a metáfora da \"vida de santo\". Os dois também levam à letra D.\n\n**Dados do INEP:** habilidade H2 de Ciências Humanas; dificuldade fácil (nota equivalente 609).",
        "Apresente *O queijo e os vermes* (questão 52 desta prova) como exemplo: a vida de um moleiro revela as ideias de toda uma época.",
        "Biografias de pessoas comuns e de mulheres e negros antes apagados da história (como as da série \"Enciclopédia Negra\", 2021) seguem essa linha.",
        recp("desc68", "ass68"),
        fontes(68)),
    "69": mc(
        "O texto apresenta a ideia de **sociedade como sistema justo de cooperação social**, base da **justiça como equidade** (de John Rawls). A cooperação segue regras publicamente reconhecidas e aceitas pelos que cooperam; ela é justa porque todos os participantes podem razoavelmente aceitar seus termos, desde que os outros também aceitem.\n\nA pergunta: no pensamento político, essa ideia está de acordo com o quê?",
        "Uma sociedade baseada em regras que todos aceitariam de comum acordo é a ideia central do **contratualismo**: a ordem política nasce de um pacto entre os indivíduos (Hobbes, Locke, Rousseau). Rawls retoma essa tradição no século XX. Resposta **E**.",
        {"A": "O ideal republicano valoriza o bem comum e as virtudes cívicas, mas o texto destaca o acordo aceito por todos, que é o núcleo do contrato.",
         "B": "A tripartição dos poderes (Montesquieu) trata da divisão do Estado, não do acordo que funda a sociedade.",
         "C": "O socialismo critica a sociedade de classes; o texto não faz essa crítica.",
         "D": "O absolutismo legitima o poder do rei, não regras aceitas por todos os cidadãos."},
        "\"Regras aceitas por todos os que cooperam\" = **pacto, contrato social**.",
        [rec("desc69", "correta", "Descomplica"), rec("ass69", "analise", "Plataforma Assaad"), rec("rawls", "analise")],
        [cl(FIL, FILC, "Filosofia política", "Contratualismo e a justiça como equidade de Rawls"),
         cl(FIL, FILC, "Filosofia contemporânea", "John Rawls e a retomada do contrato social")],
        "**Objetivo:** identificar a tradição filosófica de um conceito de justiça.\n\n**O que facilita:** as expressões \"aceitar\" e \"cooperação\" remetem ao pacto.\n\n**O que dificulta:** o texto não cita Rawls nem o contrato explicitamente.\n\n**Dados do INEP:** habilidade H12 de Ciências Humanas; dificuldade mediana (nota equivalente 680).",
        "Apresente o \"véu da ignorância\" de Rawls: que regras a turma criaria para a escola sem saber qual seria seu lugar nela?",
        "Debates sobre políticas de cotas e renda básica costumam usar argumentos rawlsianos de justiça como equidade.",
        recp("desc69", "ass69"),
        fontes(69)),
    "70": mc(
        "O historiador romano Salústio (século I a.C.) diz que, **até a destruição de Cartago**, o povo e o Senado governavam em harmonia, porque o medo do inimigo mantinha todos no cumprimento do dever. Quando o medo desapareceu, vieram os males da prosperidade: a libertinagem e o orgulho.\n\nA pergunta: o acontecimento histórico citado (a destruição de Cartago) correspondeu a qual processo?",
        "Cartago foi destruída por Roma em 146 a.C., no fim das **Guerras Púnicas**. Com a vitória, Roma dominou o Mediterrâneo ocidental e o norte da África, expandindo-se para fora da Península Itálica. O processo foi a **expansão das fronteiras extrapeninsulares**. Resposta **E**.",
        {"A": "A questão das terras públicas (reforma dos Graco) é consequência posterior da expansão, não o processo ligado à destruição de Cartago.",
         "B": "A escravidão por dívidas foi abolida em Roma bem antes (século IV a.C.).",
         "C": "A cidadania romana foi ampliada, não restringida, nesse período.",
         "D": "Salústio lamenta a perda dos antigos costumes, mas o acontecimento não restaurou instituições."},
        "Cartago = Guerras Púnicas = Roma conquistando o Mediterrâneo. Lembre a palavra **extrapeninsular** (fora da península).",
        [rec("desc70", "correta", "Descomplica"), rec("agatha70", "correta", "Projeto Agatha Edu"), rec("ass70", "analise", "Plataforma Assaad")],
        [cl(HIS, HISC, "Grécia e Roma antigas", "Guerras Púnicas e expansão romana no Mediterrâneo"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Salústio como fonte: a crise moral da República")],
        "**Objetivo:** relacionar um acontecimento citado numa fonte antiga ao processo histórico correspondente.\n\n**O que facilita:** a destruição de Cartago é um marco conhecido.\n\n**O que dificulta:** A e D trazem temas da República romana que confundem quem não sabe a cronologia.\n\n**Dados do INEP:** habilidade H7 de Ciências Humanas; dificuldade mediana (nota equivalente 670).",
        "Mostre mapas de Roma antes e depois das Guerras Púnicas e peça que a turma explique por que Salústio liga a vitória ao início da crise.",
        "O sítio arqueológico de Cartago, na Tunísia, é Patrimônio Mundial da UNESCO.",
        recp("desc70", "agatha70"),
        fontes(70, AG70)),
    "71": mc(
        "No poema \"O cântico da terra\", de Cora Coralina, a terra fala: \"Eu sou a terra, eu sou a vida\". Ela oferece ao **lavrador** tudo o que tem (o arado, a foice, o berço do filho, o algodão da roupa, o pão) e diz que um dia ele voltará a ela e dormirá tranquilo no seu \"canteiro materno\". E termina: \"Plantemos a roça. Lavremos a gleba\".\n\nA pergunta: no contexto das formas de apropriação da terra, o poema valoriza a relação entre quem e o quê?",
        "O poema exalta o **lavrador** que vive do trabalho na terra e a relação quase de mãe e filho entre ele e a natureza, que dá sustento e abrigo. Valoriza a relação entre **camponeses e uso da natureza**. Resposta **C**.",
        {"A": "Grileiros se apropriam ilegalmente de terras; o poema fala de um lavrador que trabalha, não de controle territorial.",
         "B": "Meeiros dividem a produção com o dono da terra; o poema não fala de divisão do trabalho.",
         "D": "O poema não menciona indígenas.",
         "E": "Latifundiários não aparecem; o poema fala de roça e gleba (pequena terra)."},
        "Identifique **quem** o poema chama (\"ó lavrador\") e **como** a terra se relaciona com ele (dá tudo, acolhe).",
        [rec("desc71", "correta", "Descomplica")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Campesinato e relação com a terra no poema de Cora Coralina"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "A terra como mãe e sustento do lavrador")],
        "**Objetivo:** relacionar um poema às formas de apropriação da terra.\n\n**O que facilita:** o vocativo \"ó lavrador\" e as palavras roça e gleba.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n**Dados do INEP:** habilidade H26 de Ciências Humanas; dificuldade facílima (nota equivalente 527).\n\n**Fontes:** só encontramos a resolução da Descomplica; o gabarito oficial confirma a letra C.",
        "Compare o poema com a ideia de terra como mercadoria (agronegócio, especulação) e discuta as diferentes formas de se relacionar com a terra.",
        "A agricultura familiar responde por boa parte dos alimentos consumidos no país, segundo o Censo Agropecuário do IBGE.",
        recp("desc71"),
        fontes(71)),
    "72": mc(
        "O texto diz que **Montaigne** deu nome a um novo gênero literário: foi dos primeiros a criar na literatura moderna um espaço privado, o espaço do \"**eu**\", do texto íntimo. Ele cria um novo modo de escrita filosófica, em que hesitações, autocríticas e correções entram no próprio texto.\n\nA pergunta: que gênero é esse?",
        "Montaigne escreveu os *Essais* (*Ensaios*, 1580): textos em que ele \"experimenta\" pensar sobre um tema a partir da própria experiência, com dúvidas e mudanças de opinião. O gênero é o **ensaio**, que expõe concepções subjetivas sobre um tema. Resposta **B**.",
        {"A": "A confissão (como as *Confissões* de Santo Agostinho) é anterior e relata uma transformação espiritual.",
         "C": "A carta é dirigida a um destinatário; o texto não fala disso.",
         "D": "A meditação está associada a Descartes (*Meditações*), que é posterior e busca certezas, não hesitações.",
         "E": "O diálogo (como os de Platão) é muito anterior e tem vários interlocutores."},
        "A pista está em \"deu o **nome** para um novo gênero\": os livros de Montaigne se chamam *Ensaios*.",
        [rec("desc72", "correta", "Descomplica")],
        [cl(FIL, FILC, "Filosofia moderna", "Montaigne e a criação do ensaio")],
        "**Objetivo:** identificar o gênero criado por Montaigne.\n\n**O que facilita:** quem conhece os *Ensaios* responde de imediato.\n\n**O que dificulta:** sem esse conhecimento, A (confissão) e D (meditação) parecem combinar com \"texto íntimo\". Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H3 de Ciências Humanas; dificuldade dificílima (nota equivalente 758).\n\n**Fontes:** só encontramos a resolução da Descomplica; o gabarito oficial confirma a letra B.",
        "Leia um trecho curto de um ensaio de Montaigne (por exemplo, \"Dos canibais\") e peça que a turma marque onde ele hesita ou muda de ideia.",
        "O ensaio pessoal segue vivo em crônicas, newsletters e textos de opinião, que misturam experiência própria e reflexão.",
        recp("desc72"),
        fontes(72)),
    "73": mc(
        "A **Declaração de Salamanca** (1994) proclama que toda criança tem direito fundamental à educação, que cada uma tem características, interesses, habilidades e necessidades **únicas**, e que os sistemas educacionais devem levar em conta essa **vasta diversidade**.\n\nA pergunta: como signatário, com que o Brasil se comprometeu nas suas políticas educacionais?",
        "Se cada criança é única e a escola deve considerar a diversidade, as políticas precisam incluir todos, com suas diferenças (é a base da **educação inclusiva**). O compromisso é com a **pluralidade dos sujeitos**. Resposta **C**.",
        {"A": "Inclusão não é privilégio; é garantia de direito igual com apoio às diferenças.",
         "B": "A declaração não trata de cortar gastos; inclusão costuma exigir mais investimento.",
         "D": "Padronizar o currículo vai contra levar em conta a diversidade.",
         "E": "Meritocracia premia quem já se destaca; a declaração defende atender a todos conforme suas necessidades."},
        "Palavras-chave do texto: \"únicas\" e \"vasta diversidade\". A alternativa certa repete essa ideia.",
        [rec("desc73", "correta", "Descomplica"), rec("ass73", "D", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Poder, Estado e cidadania", "Declaração de Salamanca e educação inclusiva"),
         cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Direito à educação das pessoas com deficiência")],
        "**Objetivo:** relacionar um documento internacional ao compromisso com políticas públicas.\n\n**O que facilita:** o texto repete a ideia de diversidade.\n\n**O que dificulta:** pouco; E e D podem atrair quem pensa em \"qualidade\" como padronização.\n\n**Dados do INEP:** habilidade H25 de Ciências Humanas; dificuldade mediana (nota equivalente 617).",
        "Pergunte à turma que adaptações a escola tem (ou deveria ter) para estudantes com deficiência e relacione com a declaração.",
        "A Lei Brasileira de Inclusão (Lei 13.146/2015) garante educação inclusiva; o debate sobre escolas especiais e inclusão segue em pauta.",
        recp("desc73", "ass73"),
        fontes(73)),
    "74": mc(
        "O Texto I é de Fernando Pessoa (Alberto Caeiro): \"Os meus pensamentos são todos sensações. / Penso com os olhos e com os ouvidos / E com as mãos e os pés / E com o nariz e a boca.\" O Texto II é de Merleau-Ponty: tudo o que sei do mundo, mesmo pela ciência, sei a partir de uma visão minha ou de uma **experiência do mundo**, sem a qual os símbolos da ciência não diriam nada.\n\nA pergunta: os textos defendem uma ideia de conhecimento que ampara o quê?",
        "Os dois põem o **corpo** e a experiência sensível no centro do conhecimento: Caeiro pensa com os sentidos; Merleau-Ponty diz que até a ciência depende da experiência vivida. A perspectiva ampara a **valorização do corpo na apreensão da realidade**. Resposta **C**.",
        {"A": "Os textos dizem o contrário: a experiência vem antes; a razão sozinha não basta.",
         "B": "Saberes inatos (que já nascem conosco) não aparecem; o conhecimento vem da experiência.",
         "D": "A verificação lógica de proposições não é o tema; o foco é a percepção.",
         "E": "Verdades atemporais e contemplativas são ideia platônica, oposta à valorização dos sentidos."},
        "Os dois textos falam de **olhos, ouvidos, mãos, experiência**: o conhecimento passa pelo corpo.",
        [rec("desc74", "correta", "Descomplica")],
        [cl(FIL, FILC, "Teoria do conhecimento", "Fenomenologia de Merleau-Ponty: corpo e percepção"),
         cl(FIL, FILC, "Filosofia contemporânea", "Pessoa/Caeiro e Merleau-Ponty: pensar com os sentidos")],
        "**Objetivo:** reconhecer uma concepção de conhecimento comum a dois textos.\n\n**O que facilita:** o poema de Caeiro é muito direto.\n\n**O que dificulta:** o vocabulário filosófico das alternativas.\n\n**Dados do INEP:** habilidade H4 de Ciências Humanas; dificuldade mediana (nota equivalente 637).\n\n**Fontes:** só encontramos a resolução da Descomplica; o gabarito oficial confirma a letra C.",
        "Faça uma atividade de olhos vendados: a turma identifica objetos pelo tato e pelo cheiro. Depois discuta o que o corpo \"sabe\" antes da explicação.",
        "Pesquisas sobre aprendizagem e movimento (aprender fazendo, cognição incorporada) dialogam com essa ideia.",
        recp("desc74"),
        fontes(74)),
    "75": mc(
        "O texto afirma que a **cartografia** europeia da época moderna fez parte da \"invenção da América\": os conhecimentos dos **ameríndios** sobre o território foram ignorados, ou eles foram privados da sua representação territorial e da autoridade que seus saberes tinham sobre o espaço.\n\nA pergunta: segundo essa análise, a representação cartográfica da América foi marcada por quê?",
        "Desenhar o mapa é decidir quem nomeia e quem controla o território. Ignorar os saberes indígenas e impor a visão europeia serviu para justificar a posse e a exploração. A cartografia foi marcada pela **afirmação das formas de dominação**. Resposta **C**.",
        {"A": "É o oposto: a cultura nativa foi ignorada.",
         "B": "O texto não fala de estudos ambientais.",
         "D": "O texto não discute precisão; discute quem tinha autoridade para representar o espaço.",
         "E": "O conceito de fronteira não é o tema; o tema é a exclusão dos saberes indígenas."},
        "Quando um texto diz que um grupo foi \"privado\" de algo por outro, pense em **dominação**.",
        [rec("desc75", "correta", "Descomplica"), rec("ass75", "D", "Plataforma Assaad")],
        [cl(HIS, DIV, "A Conquista da América", "Cartografia europeia e apagamento dos saberes indígenas"),
         cl(GEO, "Representação espacial", "Projeções cartográficas", "Mapas como instrumento de poder")],
        "**Objetivo:** reconhecer a dimensão política da cartografia colonial.\n\n**O que facilita:** o texto é explícito sobre a exclusão dos ameríndios.\n\n**O que dificulta:** D e E parecem \"técnicas\" e podem atrair quem pensa no mapa como algo neutro.\n\n**Dados do INEP:** habilidade H11 de Ciências Humanas; dificuldade mediana (nota equivalente 623).",
        "Compare um mapa colonial com nomes europeus e um mapa com nomes indígenas da mesma região. Pergunte: quem nomeia o lugar?",
        "Projetos de cartografia social com povos indígenas e quilombolas usam mapas para defender territórios; a demarcação de terras indígenas segue em debate (marco temporal).",
        recp("desc75", "ass75"),
        fontes(75)),
    "76": mc(
        "Alexis de Tocqueville, em *A democracia na América*, diz que a principal característica dos anglo-americanos é o caráter **democrático** e que havia grande **igualdade** entre os emigrantes da Nova Inglaterra. Para isso contribuíram as **leis de sucessão** (herança): conforme o princípio, elas concentram a propriedade e o poder em um só, ou dividem, partilham e disseminam os bens e o poder.\n\nA pergunta: o texto mostra o papel de uma norma na criação de um ambiente propício a quê?",
        "Leis de herança que dividem os bens entre os filhos espalham a propriedade, criando muitos pequenos e médios proprietários iguais entre si, e não uma aristocracia hereditária. Esse ambiente favorece valores como propriedade privada, trabalho, iniciativa individual e igualdade jurídica: a **consolidação dos valores burgueses**. Resposta **B**.",
        {"A": "O texto fala da Nova Inglaterra (norte), não da escravidão do sul.",
         "C": "O texto não trata de religião.",
         "D": "O texto não fala de nacionalismo.",
         "E": "A lei descrita faz o contrário: divide e iguala, em vez de hierarquizar."},
        "Herança dividida → muitos proprietários → fim da aristocracia → sociedade de **iguais proprietários** (valores burgueses).",
        [rec("desc76", "correta", "Descomplica"), rec("ass76", "C", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia política", "Tocqueville: leis de sucessão e igualdade democrática"),
         cl(HIS, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Propriedade dividida e valores burgueses nos EUA")],
        "**Objetivo:** relacionar uma norma jurídica à formação de valores sociais.\n\n**O que facilita:** o texto explica o efeito das leis de sucessão.\n\n**O que dificulta:** o aluno pode achar que \"burguês\" significa concentração de riqueza; aqui ele se opõe à aristocracia hereditária.\n\n**Dados do INEP:** habilidade H24 de Ciências Humanas; dificuldade difícil (nota equivalente 712).",
        "Compare o morgadio (herança só para o primogênito, comum na nobreza europeia) com a partilha igual e pergunte que tipo de sociedade cada regra cria.",
        "A concentração de riqueza e o debate sobre imposto sobre heranças e grandes fortunas seguem em pauta no Brasil.",
        recp("desc76", "ass76"),
        fontes(76)),
    "77": mc(
        "No trecho da *Política*, Aristóteles diz que toda cidade é uma comunidade, e toda comunidade se forma em vista de algum **bem**, porque todas as ações humanas visam ao que parece um bem. A cidade, que é a mais importante e inclui todas as outras comunidades, visa ao **mais importante de todos os bens**.\n\nA pergunta: que dois elementos essenciais o trecho associa?",
        "Para Aristóteles, a **ética** trata do bem que cada pessoa busca (a felicidade, *eudaimonia*), e a **política** trata do bem da cidade, que é o maior de todos e inclui o bem dos indivíduos. As duas se completam e levam à vida feliz. Resposta **A**.",
        {"B": "Retórica e linguagem não são o assunto do trecho.",
         "C": "Metafísica e ontologia tratam do ser enquanto ser, não da vida em comunidade.",
         "D": "Aristóteles fala da cidade e do bem, não de democracia; ele inclusive a via com reservas.",
         "E": "Geração e corrupção são temas da física (natureza), não da vida em comunidade."},
        "Aristóteles: **ação humana visa ao bem** (ética) + **cidade visa ao bem maior** (política) = felicidade (eudaimonia).",
        [rec("desc77", "correta", "Descomplica"), rec("ass77", "analise", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia antiga", "Aristóteles: a cidade e o bem supremo"),
         cl(FIL, FILC, "Ética e moral", "Ética e política unidas na busca da eudaimonia")],
        "**Objetivo:** reconhecer a relação entre ética e política em Aristóteles.\n\n**O que facilita:** a repetição da palavra \"bem\".\n\n**O que dificulta:** o termo eudaimonia pode ser desconhecido.\n\n**Dados do INEP:** habilidade H23 de Ciências Humanas; dificuldade mediana (nota equivalente 679).",
        "Pergunte à turma: uma pessoa pode ser plenamente feliz numa cidade injusta? Use a resposta para explicar por que Aristóteles une ética e política.",
        "Discussões sobre bem-estar e felicidade nas políticas públicas (índices de felicidade, bem-estar social) retomam a pergunta aristotélica.",
        recp("desc77", "ass77"),
        fontes(77)),
}

salvar(PROVA, F)

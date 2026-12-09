#!/usr/bin/env python3
"""ENEM 2016, 3ª aplicação (PPL), 1º dia (caderno 9, branco): fichas das questões 21 a 30 (Ciências Humanas)."""
from base import cl, salvar
from r2016rea_D1_comum import (DIV, EST, FIL, FILC, GEO, HIS, HISC, NAT, ORG, PROVA, SOC, SOCC, ficha)

F = {
    "21": ficha(
        21, "desastre ambiental do Mar de Aral",
        "Texto do InfoEscola: o **Mar de Aral**, entre Cazaquistão e Uzbequistão, era até 1960 o quarto maior lago do "
        "mundo (66 mil km²). Tornou-se uma das maiores degradações ambientais do século XX, a \"**Chernobyl "
        "Calada**\": o **nível da água declina**, o ecossistema se degrada e as condições de vida e saúde das "
        "populações das margens pioram.\n\n"
        "A pergunta: de que resultam diretamente esses impactos?",
        "A partir dos anos 1960 a União Soviética **desviou as águas dos rios Amu Darya e Syr Darya**, que alimentavam "
        "o Aral, para **irrigar plantações de algodão** na Ásia Central. Sem os afluentes, o lago secou. "
        "Resposta **E**.",
        {"A": "A exploração de petróleo não explica a queda do nível da água.",
         "B": "Os pesticidas agravaram a contaminação do solo e da poeira, mas não secaram o lago.",
         "C": "Turismo e construções nas margens não existiam em escala capaz de secar o lago.",
         "D": "A pesca era uma atividade do lago e foi destruída pela seca; não retirava água."},
        "O texto destaca que \"o nível de água declina\". O que faria um lago perder tanta água?",
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Mar de Aral e irrigação do algodão")],
        "relacionar a desaparição do Mar de Aral ao desvio de rios para irrigação.",
        "a ênfase na queda do nível da água.",
        "B atrai porque os agrotóxicos também fazem parte do desastre; mas a causa direta da seca é a irrigação.",
        "Mostre imagens de satélite do Aral (1960 e hoje) e discuta o uso da água no agronegócio brasileiro.",
        "O Cazaquistão construiu uma barragem (Kok-Aral) que recuperou parte do Aral Norte, caso raro de recuperação."),
    "22": ficha(
        22, "jongo e a resistência cultural dos escravizados",
        "Versos de um **jongo**, gênero poético-musical cantado por escravizados e seus descendentes no século XIX: "
        "\"Com tanto pau no mato / **Embaúba é coroné**\". Nota: embaúba é uma árvore comum e inútil, **podre por "
        "dentro**, segundo o historiador Stanley Stein.\n\n"
        "A pergunta: o que esses versos procuram expressar?",
        "O jongo usa metáforas que o senhor não entendia: chamar o coronel (o senhor) de **embaúba**, árvore podre "
        "por dentro, é uma **crítica escondida** ao senhor. Cantar em código, mantendo a tradição africana, é "
        "**resistência cultural**. Resposta **C**.",
        {"A": "Os versos não descrevem o trabalho rural; zombam do senhor.",
         "B": "Comparar o senhor a uma árvore podre é o oposto de exaltar sua bravura.",
         "D": "A violência existia, mas o verso fala do caráter do senhor, de forma irônica, não da violência.",
         "E": "O paternalismo é a visão do senhor como \"pai\" protetor; os versos o ridicularizam."},
        "Leia a nota sobre a embaúba e substitua na frase: o coronel é ...",
        [cl(HIS, DIV, "História cultural dos povos africanos", "Jongo e resistência escrava"),
         cl(HIS, HISC, "Brasil Império", "Escravidão no Vale do Paraíba cafeeiro")],
        "reconhecer formas de resistência cultural dos escravizados.",
        "a nota de rodapé explica o sentido da metáfora.",
        "D pode atrair quem associa escravidão só à violência física; a questão pede a forma de expressão.",
        "Ouça um jongo com a turma (o jongo do Sudeste é patrimônio imaterial do Brasil desde 2005).",
        "Comunidades jongueiras do Vale do Paraíba e do Rio de Janeiro mantêm a tradição viva.",
        ),
    "23": ficha(
        23, "Peter Berger e o peso da tradição",
        "Texto de Peter Berger: nossas vidas são dominadas pelas \"inutilidades\" de contemporâneos e de **homens que "
        "morreram há várias gerações**; cada uma ganha credibilidade com o passar das décadas. Cada situação social é "
        "**predefinida por nossos predecessores**: \"**os mortos são mais poderosos que os vivos**\".\n\n"
        "A pergunta: as tradições com que convivem indivíduos de diferentes gerações são o quê?",
        "Normas, costumes e instituições criados por quem já morreu continuam valendo: chegam até nós como **heranças "
        "sociais**, transmitidas de geração a geração. Resposta **D**.",
        {"A": "\"Determinações\" sugere que as tradições fixam a organização social de forma rígida e automática; o "
              "texto fala de algo herdado e reverenciado, que ganha credibilidade com o tempo.",
         "B": "É o contrário: as tradições mantêm os costumes vivos.",
         "C": "As tradições conservam valores antigos; não os superam.",
         "E": "Tradição é aprendida (social), não instintiva (biológica)."},
        "O que recebemos de quem viveu antes de nós, sem ter escolhido?",
        [cl(SOC, SOCC, "Teoria sociológica clássica", "Tradição e socialização"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Herança social")],
        "reconhecer a tradição como herança social transmitida entre gerações.",
        "a ideia de \"predecessores\" e de \"mortos\" que ainda influenciam.",
        "A é a mais próxima: exige perceber que o texto fala de herança, não de determinação mecânica.",
        "Peça aos alunos que listem três regras que seguem sem saber quem as criou nem por quê.",
        "Debates sobre mudar tradições (trotes, festas, uniformes) mostram como os \"mortos\" ainda pesam."),
    "24": ficha(
        24, "Anita Malfatti entre Monteiro Lobato e Oswald de Andrade",
        "Três documentos: **Texto I**, Monteiro Lobato (1917), em \"Paranoia ou mistificação\": a arte moderna de "
        "Anita Malfatti seria \"arte anormal\", como os desenhos dos manicômios; futurismo e cubismo seriam "
        "caricatura. **Texto II**, Oswald de Andrade (1918): Anita, com alta consciência do que faz, choca o "
        "\"preconceito fotográfico\" do público. **Texto III**: a tela **O homem amarelo** (1915-1916), com cores "
        "fortes e formas deformadas.\n\n"
        "A pergunta: o que esses documentos mostram sobre o cenário artístico brasileiro no início do século XX?",
        "A exposição de Anita provocou reação violenta (Lobato) e defesa (Oswald): eram **novas linguagens "
        "estéticas** que **alteravam o conceito de arte** (não mais imitar a fotografia) e alimentaram a busca de uma "
        "**arte nacional**, que culminou na Semana de 1922. Resposta **D**.",
        {"A": "A obra de Anita não é realista; é expressionista. O academicismo rejeitava justamente o não realista.",
         "B": "A divergência não era sobre seguir ou não a Europa; Lobato atacava as vanguardas, não o modelo europeu "
              "em si.",
         "C": "As vanguardas rompem com a beleza e a forma rígida; O homem amarelo deforma a figura.",
         "E": "Os modernistas reelaboraram as vanguardas para criar uma arte brasileira; não copiavam."},
        "Olhe O homem amarelo: ele parece uma fotografia? Agora releia o que Oswald diz sobre o \"preconceito fotográfico\".",
        [cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social",
            "Modernismo brasileiro e a exposição de 1917")],
        "analisar documentos sobre a recepção do modernismo no Brasil.",
        "a pintura deixa claro que não se trata de arte realista.",
        "A usa a palavra \"realista\" para quem não observa a imagem; E exagera a influência europeia.",
        "Compare O homem amarelo com um retrato acadêmico da mesma época e leia os dois textos em voz alta.",
        "O centenário da Semana de Arte Moderna (2022) reabriu o debate sobre quem ficou de fora do modernismo."),
    "25": ficha(
        25, "Henfil e a campanha das Diretas Já",
        "Charge de **Henfil** (1984): uma multidão enorme, como torcida em estádio, com faixas \"Quero votar!\", "
        "\"O voto é nosso!\", \"Diretas Já!\", \"Queremos votar!\". No canto, um policial com megafone grita: "
        "\"Voltem para suas casas! **O povo é ilegal**...\"\n\n"
        "A pergunta: a que mobilização popular a imagem se refere?",
        "Em 1984, comícios gigantes pediram a aprovação da **emenda Dante de Oliveira**, que restabeleceria a "
        "**eleição direta para presidente**. A campanha **Diretas Já** contestava a legitimidade das eleições "
        "indiretas pelo Colégio Eleitoral. Resposta **A**.",
        {"B": "A eleição direta para o Senado já havia voltado em 1982; a campanha era pela eleição presidencial.",
         "C": "A charge trata do Brasil; a Argentina já tinha redemocratizado em 1983.",
         "D": "\"Lenta, gradual e segura\" era o projeto do governo militar; a multidão exigia eleição já.",
         "E": "As mulheres votavam desde 1932; a questão era a eleição direta para presidente."},
        "Leia as faixas: o que a multidão quer fazer? Para qual cargo isso era proibido em 1984?",
        [cl(HIS, HISC, "Ditadura militar (1964-1985)", "Diretas Já"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Campanha pelas eleições diretas")],
        "reconhecer a campanha das Diretas Já numa charge.",
        "as faixas escritas \"Diretas Já\".",
        "D confunde o projeto de abertura do governo com a reivindicação popular.",
        "Mostre fotos do comício da Candelária e da Sé (1984) e discuta por que a emenda foi derrotada.",
        "O voto direto para presidente voltou em 1989; a ironia \"o povo é ilegal\" aparece em debates sobre o direito de protesto."),
    "26": ficha(
        26, "Nagel e o caráter crítico da ciência",
        "Texto de Ernest Nagel: a ciência foi importante para a civilização liberal porque ajudou a **eliminar crenças "
        "e práticas supersticiosas**, afastar temores nascidos da ignorância e dar base intelectual para **avaliar "
        "costumes herdados** e normas tradicionais.\n\n"
        "A pergunta: que características permitem conceber a ciência com esses aspectos críticos?",
        "A ciência pode criticar a superstição porque **testa** suas explicações: confronta os **princípios "
        "explicativos com os fatos observados**. O que não se confirma é abandonado. Resposta **D**.",
        {"A": "A ciência erra e se corrige; não tem linguagem \"isenta de erros\".",
         "B": "Proposições \"inquestionáveis\" são dogmas, o oposto do espírito crítico.",
         "C": "Conhecimento \"autoevidente\" dispensa teste; a ciência exige prova.",
         "E": "Classificar e organizar não basta para criticar crenças; é preciso testar com fatos."},
        "Como a ciência derruba uma superstição? Ela compara a crença com o quê?",
        [cl(FIL, FILC, "Filosofia da ciência", "Método científico e crítica da superstição")],
        "identificar a verificação empírica como base do caráter crítico da ciência.",
        "B e C descrevem dogmas, fáceis de descartar.",
        "E parece científico (\"saber organizado\"), mas não explica o poder crítico.",
        "Teste com a turma uma crença popular (por exemplo, \"manga com leite faz mal\") com a lógica de um experimento.",
        "O combate à desinformação em saúde (vacinas, curas milagrosas) é um uso atual do papel crítico da ciência."),
    "27": ficha(
        27, "eugenia e suas consequências",
        "Texto de Michael Rose: a **eugenia**, tal como concebida, era a aplicação de \"boas práticas de "
        "melhoramento\" à espécie humana. **Francis Galton** foi o primeiro a defender a **reprodução humana "
        "controlada** para aperfeiçoar a espécie.\n\n"
        "A pergunta: que resultado teve a aplicação dessa teoria, difundida a partir da segunda metade do século XIX?",
        "Controlar a reprodução significou, na prática, impedir que pessoas consideradas \"inferiores\" (pobres, "
        "deficientes, minorias étnicas) tivessem filhos: houve **esterilizações forçadas** (EUA, Suécia) e, no "
        "nazismo, **prisão e extermínio**. Resposta **D**.",
        {"A": "A eugenia é excludente: separa \"aptos\" e \"inaptos\".",
         "B": "A eugenia buscava uniformizar características, não acolher a diversidade.",
         "C": "Leis eugênicas reforçaram divisões sociais e raciais.",
         "E": "Reabilitação de deficientes contraria a lógica eugênica, que os via como \"inferiores\"."},
        "Se o objetivo é \"melhorar a espécie\" controlando quem se reproduz, o que se faz com quem é considerado "
        "\"inferior\"?",
        [cl(HIS, ORG, "Os sistemas totalitários na Europa do século XX", "Eugenia e esterilização forçada"),
         cl(SOC, SOCC, "Ciência, tecnologia e sociedade", "Uso político de teorias científicas")],
        "relacionar a eugenia às políticas de esterilização e perseguição.",
        "a expressão \"reprodução humana controlada\".",
        "as alternativas falsas descrevem políticas inclusivas, o oposto da eugenia; a dificuldade é só conhecer o termo.",
        "Discuta o artigo da Constituição de 1934 que previa \"educação eugênica\" e como a ciência pode ser usada para discriminar.",
        "O debate sobre edição genética de embriões (CRISPR) reacende o receio de uma nova eugenia.",
        extra_prof=("etica_crispr",)),
    "28": ficha(
        28, "Kant e o imposto para suprir as necessidades do povo",
        "Texto de Kant (\"A metafísica dos costumes\"): os **ricos** têm uma obrigação com a coisa pública, porque "
        "devem sua existência à proteção do Estado. Por isso o Estado pode exigir deles contribuição, por **imposto "
        "sobre a propriedade** ou o comércio, ou por fundos, \"não para suprir as necessidades do Estado (uma vez que "
        "este é rico), mas para **suprir as necessidades do povo**\".\n\n"
        "A pergunta: segundo o texto, o que pode o Estado?",
        "O Estado tem o direito de **cobrar impostos dos ricos** para atender às **necessidades dos pobres** "
        "(\"manutenção de seus concidadãos\"). Resposta **B**.",
        {"A": "O texto não fala em sustentar todos nem em distribuição igual; fala em suprir quem precisa.",
         "C": "O texto diz o contrário: o Estado \"é rico\"; e a cobrança recai sobre os ricos.",
         "D": "O imposto não é para o Estado, \"mas para suprir as necessidades do povo\".",
         "E": "É o contrário: os ricos são cobrados em favor dos pobres."},
        "Leia de novo o final: o imposto serve para suprir as necessidades de quem?",
        [cl(FIL, FILC, "Filosofia política", "Kant: Estado e redistribuição"),
         cl(FIL, FILC, "Filosofia moderna", "A metafísica dos costumes")],
        "interpretar um texto de Kant sobre a função redistributiva do Estado.",
        "o texto diz explicitamente para quem vai o imposto.",
        "D usa palavras do texto (necessidades do Estado) invertendo o sentido.",
        "Compare com o debate atual sobre impostos progressivos (quem ganha mais paga proporcionalmente mais).",
        "A taxação de grandes fortunas e de altas rendas é tema recorrente no Brasil e no G20."),
    "29": ficha(
        29, "a exaltação dos bandeirantes pelas elites paulistas",
        "Texto de Kátia Abud (Revista de História da Biblioteca Nacional): na **segunda metade do século XIX**, as camadas "
        "dirigentes paulistas recorriam à figura dos **bandeirantes**, vistos como responsáveis pela ampliação do "
        "território, pelo ouro que enriqueceu a metrópole e pela **unidade nacional**; representavam a lealdade a São "
        "Paulo e ao Brasil.\n\n"
        "A pergunta: qual o objetivo dessa estratégia naquele período?",
        "Na segunda metade do século XIX São Paulo enriquecia com o **café**, mas tinha pouco peso político no "
        "Império. Exaltar os bandeirantes como \"fundadores da nação\" justificava a reivindicação dos paulistas por "
        "**mais participação política**, à altura de sua força econômica. Resposta **D**.",
        {"A": "A substituição de importações é do século XX (sobretudo após 1930).",
         "B": "O período regencial (1831-1840) é anterior à segunda metade do século XIX.",
         "C": "A política do café com leite é da República (1894-1930) e terminou em 1930, depois do período.",
         "E": "Os bandeirantes caçaram e escravizaram indígenas; não serviriam para legitimar o abolicionismo."},
        "Que produto enriquecia São Paulo na segunda metade do século XIX? O que uma elite rica quer a mais?",
        [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação",
            "Mito bandeirante e elite cafeeira paulista"),
         cl(HIS, HISC, "Brasil Império", "Expansão cafeeira no Oeste paulista")],
        "relacionar a construção do mito bandeirante às pretensões políticas da elite cafeeira.",
        "o recorte temporal (segunda metade do século XIX).",
        "A, B e C são distratores cronológicos; C confunde Império com República.",
        "Discuta com a turma as estátuas de bandeirantes em São Paulo (Borba Gato, Monumento às Bandeiras).",
        "A estátua de Borba Gato foi incendiada em 2021, reabrindo o debate sobre monumentos e memória."),
    "30": ficha(
        30, "relógios e o tempo padronizado na cidade",
        "Texto sobre Fortaleza: os **relógios**, objetos banalizados, apontam para um modo historicamente construído "
        "de lidar com o tempo. Sua **produção massificada** (em praças, casas, no bolso e depois no pulso) mostra o "
        "uso rigoroso de instrumentos que **padronizam** a sucessão dos instantes em **unidades fixas**: horas, "
        "minutos, segundos.\n\n"
        "A pergunta: no século XX, essa forma de conceber o tempo indica uma cultura marcada pelo quê?",
        "Dividir o dia em unidades fixas e medi-las o tempo todo é **matematizar o tempo**: a vida urbana e o "
        "trabalho industrial passam a seguir o relógio (hora de entrar, de almoçar, de sair). Resposta **D**.",
        {"A": "O tempo do relógio é mecânico e coletivo, o oposto de \"orgânico e pessoal\".",
         "B": "O texto mostra a difusão do relógio, não sua recusa.",
         "C": "Todos têm relógio, mas o tempo passa a ser controlado (pelo patrão, pela fábrica), não \"democratizado\".",
         "E": "O texto diz que esse modo de lidar com o tempo é \"historicamente construído\", não natural."},
        "O texto diz que o tempo é dividido em \"unidades fixas\". Que tipo de linguagem usa unidades fixas?",
        [cl(HIS, EST, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas",
            "O tempo do relógio na cidade moderna"),
         cl(HIS, ORG, "Vida urbana", "Disciplina do tempo")],
        "reconhecer a construção histórica do tempo cronometrado nas cidades.",
        "a expressão \"unidades fixas: horas, minutos, segundos\".",
        "E contradiz o texto (\"historicamente construído\"); C confunde acesso com controle.",
        "Compare o tempo da roça (sol, estações) com o da cidade (relógio de ponto) a partir das memórias dos avós dos alunos.",
        "Aplicativos que medem produtividade e entregas por minuto levam a matematização do tempo ao extremo."),
}

salvar(PROVA, F)

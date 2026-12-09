#!/usr/bin/env python3
"""ENEM 2016, 3ª aplicação (PPL), 1º dia (caderno 9, branco): fichas das questões 1 a 10 (Ciências Humanas)."""
from base import cl, rec, salvar
from r2016rea_D1_comum import (DIV, EST, FIL, FILC, GEO, HIS, HISC, NAT, ORG, PROVA, SOC, SOCC, ficha)

F = {
    "1": ficha(
        1, "sucateamento das ferrovias e priorização das rodovias",
        "Reportagem de 2010: os **gargalos rodoviários** e o trânsito caótico das metrópoles forçam os governos a "
        "retomar os planos de **trens regionais**. Nas últimas quatro décadas a malha ferroviária foi **esquecida e "
        "sucateada**: hoje só duas linhas de passageiros funcionam no país (Vitória-Minas e Carajás, ambas da Vale), "
        "enquanto nos anos 1960 mais de 100 milhões de passageiros usavam trens interurbanos.\n\n"
        "A pergunta: o que provocou o sucateamento das ferrovias?",
        "A partir dos anos 1950 (Plano de Metas de JK e a chegada da indústria automobilística), o Estado brasileiro "
        "passou a investir sobretudo em **rodovias**. Sem investimento nem manutenção, as ferrovias de passageiros "
        "foram abandonadas. É a **priorização da malha rodoviária no período de modernização do espaço**. Resposta **D**.",
        {"A": "O próprio texto mostra que a demanda existia (100 milhões de passageiros nos anos 1960); a oferta é que "
              "foi cortada.",
         "B": "Países de grande extensão, como Rússia, Canadá e EUA, usam muito o trem; o tamanho do país favorece a "
              "ferrovia em longas distâncias.",
         "C": "A defasagem tecnológica foi consequência da falta de investimento, não a causa original.",
         "E": "O texto não fala de problemas ambientais; ferrovias, aliás, emitem menos por passageiro que ônibus e carros."},
        "Pergunte-se qual meio de transporte recebeu os investimentos do Estado a partir dos anos 1950.",
        [cl(GEO, EST, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas",
            "Rodoviarismo e abandono das ferrovias no Brasil")],
        "relacionar o abandono das ferrovias à opção do Estado pelo transporte rodoviário.",
        "o próprio texto cita os \"gargalos rodoviários\", sugerindo que tudo foi apostado na rodovia.",
        "A atrai quem confunde causa com consequência (a demanda caiu porque o serviço acabou).",
        "Compare num mapa a malha ferroviária brasileira de 1960 e a atual e discuta quem ganhou com a troca.",
        "Planos de trens intercidades (como o projeto São Paulo-Campinas) voltaram à pauta como alternativa às rodovias congestionadas."),
    "2": ficha(
        2, "tirinha dos Malvados sobre coleção de discos e arquivos digitais",
        "Tirinha **Malvados**, de André Dahmer: um homem mostra uma estante enorme e diz \"Vinte anos de coleção: são "
        "mais de quatro mil discos\". Uma criança estende a mão com um objeto pequeno (um pen drive ou cartão de "
        "memória) e responde: \"Toma, aqui tem mais dez mil\".\n\n"
        "A pergunta: o que a tirinha indica sobre a circulação e o armazenamento de bens culturais hoje?",
        "A graça está no contraste: uma estante inteira contra um objeto que cabe na mão. Com as **mídias digitais e a "
        "internet**, músicas e textos circulam muito mais, porque o acúmulo **não depende mais de grandes bases "
        "materiais** (prateleiras, discos, papel). Resposta **D**.",
        {"A": "A tirinha mostra justamente a acumulação (dez mil músicas); o digital facilita acumular, não a torna "
              "\"inadmissível\".",
         "B": "O direito autoral continua valendo na internet; a tirinha nem trata desse tema.",
         "C": "O comércio on-line existe e é enorme; não há \"impossibilidade\".",
         "E": "Generaliza demais: há venda legal de arquivos digitais (lojas e streaming)."},
        "Compare o tamanho da estante com o tamanho do objeto que a criança oferece.",
        [cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, "
            "políticas e sociais", "Digitalização dos bens culturais"),
         cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Desmaterialização da música e do livro")],
        "interpretar uma tirinha sobre a desmaterialização dos bens culturais.",
        "o contraste visual entre a estante e o pen drive.",
        "as alternativas erradas usam palavras absolutas (\"inadmissível\", \"acaba\", \"impossibilidade\", "
        "\"impedidos\"); é bom desconfiar delas.",
        "Peça aos alunos que estimem quantos livros caberiam num celular e discutam o que se perde e o que se ganha.",
        "O streaming de música e vídeo substituiu, para muita gente, até o próprio arquivo: ouve-se sem possuir."),
    "3": ficha(
        3, "lixo flutuante na Baía de Guanabara",
        "Reportagem de 2013: a velejadora Isabel Swan precisa desviar de sacos plásticos, tampinhas, latas e palitos "
        "de sorvete na **Baía de Guanabara**, que recebe cerca de **cem toneladas de lixo flutuante por dia**, "
        "**carregado pelos rios** que cortam a região metropolitana do Rio de Janeiro.\n\n"
        "A pergunta: a que causa se associa esse problema?",
        "O lixo chega à baía **pelos rios**, ou seja, é jogado nas margens e nos córregos das cidades. Isso acontece "
        "onde a **coleta de lixo domiciliar é inadequada** (bairros sem coleta regular, sobretudo em áreas pobres e "
        "favelas), e o morador descarta o lixo no rio. Resposta **C**.",
        {"A": "Ecobarreiras retêm o lixo nos rios; são uma tentativa de remediar, não a causa do lixo.",
         "B": "O lixo descrito vem dos rios da região metropolitana, não dos turistas.",
         "D": "Os portos podem poluir com óleo, mas o texto aponta os rios como fonte do lixo flutuante.",
         "E": "É o contrário: a região metropolitana é densamente ocupada."},
        "De onde vem o lixo, segundo o texto? E por que ele vai parar nos rios?",
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Resíduos sólidos urbanos e poluição hídrica")],
        "relacionar a poluição de um corpo d'água à falta de saneamento nas cidades.",
        "o texto diz que o lixo é \"carregado pelos rios\".",
        "A pode confundir: ecobarreiras aparecem no noticiário sobre a baía, mas são solução, não causa.",
        "Mapeie com a turma o caminho do lixo: da casa ao córrego, do córrego ao rio, do rio ao mar.",
        "A despoluição da Baía de Guanabara foi promessa para a Olimpíada de 2016 e não foi cumprida.",
        extra_prof=("microplastico",)),
    "4": ficha(
        4, "candomblé e a raiz africana da prática religiosa",
        "Foto (site da Secretaria de Cultura da Bahia): pessoas vestidas de branco, com saias rodadas e turbantes, "
        "dançam em roda num barracão decorado, em torno de um mastro central; é uma cerimônia de **candomblé**.\n\n"
        "A pergunta: a raiz histórica dessa prática cultural está associada a quê?",
        "O candomblé é uma religião de matriz **africana** (iorubá, jeje, banto) recriada no Brasil pelos africanos "
        "trazidos à força como escravizados. A raiz histórica é a **migração forçada** do tráfico negreiro. "
        "Resposta **B**.",
        {"A": "Não havia liberdade religiosa: o candomblé foi perseguido pela polícia até o século XX.",
         "C": "\"Ecumênico\" é o diálogo entre religiões; a raiz do candomblé é a tradição africana, não esse diálogo.",
         "D": "A atividade missionária foi católica, de jesuítas e outras ordens, e tentou converter, não originar o "
              "candomblé.",
         "E": "A origem não é um movimento político, mas a diáspora africana."},
        "Identifique a religião da foto e pergunte-se como seus fiéis originais chegaram ao Brasil.",
        [cl(HIS, DIV, "História cultural dos povos africanos", "Candomblé e diáspora africana"),
         cl(SOC, SOCC, "Relações étnico-raciais", "Religiões de matriz africana")],
        "reconhecer a origem africana de uma prática religiosa brasileira.",
        "as roupas brancas e a roda de dança são marcas conhecidas do candomblé.",
        "A pode atrair quem pensa no Brasil atual, que garante a liberdade de culto; a pergunta é sobre a raiz histórica.",
        "Leia com a turma a Lei 10.639/2003 (ensino de história e cultura afro-brasileira) e discuta a intolerância religiosa.",
        "Ataques a terreiros continuam sendo registrados e motivaram leis e delegacias especializadas em intolerância religiosa."),
    "5": ficha(
        5, "MST e democratização",
        "Texto de José Murilo de Carvalho (\"Cidadania no Brasil\"): o **MST** representa a **incorporação à vida "
        "política** de uma parcela da população tradicionalmente **excluída** pelo latifúndio. Seus métodos (ocupação "
        "de terras públicas ou não cultivadas) tangenciam a ilegalidade, mas, diante da opressão secular e da lentidão "
        "do governo na questão agrária, podem ser considerados **legítimos**.\n\n"
        "A pergunta: as reivindicações desses movimentos sociais pretendem contribuir para qual processo?",
        "Se o movimento traz para a vida política quem estava excluído, ele amplia a participação e o acesso a "
        "direitos: é a **democratização do sistema**. Resposta **E**.",
        {"A": "O texto não fala em criar novas instituições; fala em incluir pessoas excluídas.",
         "B": "O MST é um movimento social, não um partido; seu objetivo não é organizar partidos.",
         "C": "Não se trata de trocar parlamentares, mas de pressionar o governo pela reforma agrária.",
         "D": "O MST reivindica terra para cultivar (reforma agrária), não que o Estado se torne dono das terras."},
        "Procure no texto a ideia de \"incorporação à vida política\" de quem estava excluído.",
        [cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Movimentos sociais e ampliação da cidadania"),
         cl(SOC, SOCC, "Movimentos sociais", "MST e reforma agrária")],
        "reconhecer o papel dos movimentos sociais na ampliação da democracia.",
        "a palavra \"excluída\" e a expressão \"incorporação à vida política\".",
        "D atrai quem associa reforma agrária a estatização; são coisas diferentes.",
        "Debata com a turma: quais direitos que temos hoje foram conquistados por pressão de movimentos sociais?",
        "A questão agrária e os conflitos no campo continuam presentes nos relatórios anuais da Comissão Pastoral da Terra."),
    "6": ficha(
        6, "Bauman, modernidade líquida e o capital que viaja leve",
        "Texto de Zygmunt Bauman (\"Modernidade líquida\"): livre do **maquinário volumoso** e das **enormes equipes "
        "de fábrica**, o capital \"viaja leve\", só com pasta, computador e celular. A **volatilidade** tornou todo "
        "compromisso estável algo \"redundante e pouco inteligente\", porque prenderia o movimento e a competitividade.\n\n"
        "A pergunta: qual a consequência dessa transformação do mundo produtivo?",
        "Se o capital se livrou das \"enormes equipes de fábrica\", as empresas passam a funcionar com **menos "
        "empregados** (automação, terceirização, enxugamento). É o **decréscimo do número de funcionários das "
        "empresas**. Resposta **C**.",
        {"A": "É o contrário: o texto descreve a fuga de compromissos estáveis, o que combina com flexibilização, não "
              "com leis mais rígidas.",
         "B": "O texto fala da instabilidade do vínculo, não do enfraquecimento da hierarquia (chefe e subordinado).",
         "D": "Planos de carreira longos são o \"compromisso estável\" que o texto diz ter se tornado pouco inteligente.",
         "E": "O texto não trata de gerentes; quem \"viaja leve\" é o próprio capital."},
        "Que pedaço do texto fala diretamente das pessoas que trabalham na fábrica?",
        [cl(SOC, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, "
            "políticas e sociais", "Acumulação flexível e enxugamento das empresas"),
         cl(SOC, SOCC, "Trabalho e sociedade", "Bauman e a modernidade líquida")],
        "relacionar o conceito de modernidade líquida às mudanças no mundo do trabalho.",
        "a expressão \"livrado ... das enormes equipes de fábrica\".",
        "B parece razoável para quem associa flexibilidade a menos chefia; o texto não fala disso.",
        "Compare uma fábrica fordista (muitos operários, estoques) com uma empresa de aplicativo (poucos funcionários, "
        "trabalhadores sem vínculo).",
        "O trabalho por aplicativo e a \"pejotização\" são exemplos atuais da fuga do compromisso estável descrita por Bauman."),
    "7": ficha(
        7, "escravidão em Roma segundo Marciano",
        "Trecho das **Institutas** do jurista romano Aelius Marcianus (século III d.C.): os escravos se tornam nossa "
        "propriedade pela **lei civil** (quem tem mais de 20 anos e permite a própria venda para lucrar com parte do "
        "preço) ou pela **lei comum dos povos** (os **capturados na guerra** e os **filhos de nossas escravas**).\n\n"
        "A pergunta: no direito romano desse período, os escravos compunham o quê?",
        "As três vias (venda de si mesmo, guerra, nascimento de mãe escrava) podem atingir **qualquer pessoa**, romana "
        "ou estrangeira, de qualquer povo. A escravidão era uma **condição jurídica**, que **não dependia da origem "
        "étnica**. Resposta **D**.",
        {"A": "O escravo era propriedade, não um trabalhador protegido; e havia escravos em todo tipo de função.",
         "B": "O próprio texto mostra que um cidadão que se vende pode virar escravo, ou seja, havia ex-cidadãos.",
         "C": "Prisioneiros de guerra vinham de muitos povos diferentes.",
         "E": "A escravidão é anterior às leis escritas; a lei só a regulava."},
        "Liste as três maneiras de alguém virar escravo segundo o texto. Alguma delas depende da \"raça\"?",
        [cl(HIS, HISC, "Grécia e Roma antigas", "Escravidão no direito romano"),
         cl(HIS, EST, "Diferentes formas de organização da produção", "Escravidão antiga e escravidão moderna")],
        "caracterizar a escravidão antiga como condição jurídica, distinta da escravidão moderna racializada.",
        "o texto lista as formas de escravização, e nenhuma fala de origem étnica.",
        "B exige perceber que o primeiro caso (pessoa que se vende) envolve alguém livre, possivelmente cidadão.",
        "Compare com a escravidão atlântica (séculos XVI-XIX), em que a condição de escravo foi associada à cor da pele.",
        "O conceito de \"trabalho análogo à escravidão\" do Código Penal brasileiro também é jurídico, não étnico."),
    "8": ficha(
        8, "Platão, Fédon e a teoria das Ideias",
        "Trecho do **Fédon**, de Platão: ao ver um objeto, dizemos que ele \"tem tendência para assemelhar-se a um "
        "outro ser, mas, por ter defeitos, não consegue ser tal como o ser em questão\" e lhe é inferior. Para fazer "
        "essa reflexão, é preciso ter conhecido **antes** esse ser de que o objeto se aproxima.\n\n"
        "A pergunta: na epistemologia platônica, conhecer um objeto implica o quê?",
        "Para Platão, as coisas sensíveis são **cópias imperfeitas** das **Ideias** (Formas), que a alma já conheceu "
        "antes (reminiscência). Conhecer é **fazer a correspondência entre o objeto observado e seu ser** (a Ideia "
        "de que ele participa). Resposta **D**.",
        {"A": "Platão não compara observações em momentos diferentes; compara o sensível com a Ideia.",
         "B": "Uma descrição é feita de palavras e é também imperfeita; o modelo é o próprio ser (Ideia).",
         "C": "Descrever as características sensíveis fica no nível da opinião (doxa), não do conhecimento.",
         "E": "Outro exemplar sensível teria os mesmos defeitos; não serve de modelo."},
        "Com o que o objeto é comparado no texto: com outro objeto ou com um \"ser\" perfeito?",
        [cl(FIL, FILC, "Teoria do conhecimento", "Platão: Ideias e reminiscência"),
         cl(FIL, FILC, "Filosofia antiga", "Fédon")],
        "reconhecer a teoria das Ideias e a reminiscência na teoria do conhecimento de Platão.",
        "o texto fala de um \"ser\" que o objeto tenta imitar.",
        "A e E falam em comparar coisas sensíveis entre si, o que é o oposto do que Platão propõe.",
        "Use a alegoria da caverna para mostrar a diferença entre sombra (sensível) e realidade (Ideia).",
        "O debate sobre a fidelidade das imagens geradas por inteligência artificial retoma a velha pergunta platônica sobre "
        "cópia e original."),
    "9": ficha(
        9, "movimento de mulheres e o voto feminino",
        "Texto de Fanny Tabak: o movimento organizado de mulheres no Brasil usou a lei para melhorar seu status "
        "jurídico, sua condição social e sua presença na decisão política; ao longo do século XX, obteve vitórias, "
        "ora **abolindo leis discriminatórias**, ora **aprovando novas leis**.\n\n"
        "A pergunta: na **década de 1930**, a atuação desse movimento resultou em quê?",
        "O **Código Eleitoral de 1932**, no governo Vargas, garantiu o **voto feminino**, confirmado na Constituição "
        "de 1934. Foi a grande conquista do movimento sufragista liderado por Bertha Lutz. Resposta **A**.",
        {"B": "Cotas de candidaturas femininas só vieram na década de 1990 (Lei 9.504/1997, por exemplo).",
         "C": "As mulheres já trabalhavam (nas fábricas, no comércio, no serviço doméstico) antes de 1930.",
         "D": "O voto foi a conquista central; partidos não eram o foco do movimento naquela década.",
         "E": "A igualdade de direitos entre homens e mulheres só foi afirmada plenamente na Constituição de 1988."},
        "Que direito político as mulheres conquistaram no começo da Era Vargas?",
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Voto feminino (1932)"),
         cl(HIS, HISC, "Era Vargas", "Código Eleitoral de 1932")],
        "relacionar o movimento de mulheres à conquista do voto em 1932.",
        "a data (década de 1930) aponta direto para o Código Eleitoral de 1932.",
        "B e E descrevem conquistas reais, mas de outras décadas; o aluno precisa da cronologia.",
        "Monte com a turma uma linha do tempo dos direitos das mulheres no Brasil (1932, 1962, 1988, 2006).",
        "A sub-representação feminina no Congresso continua em debate, com propostas de reserva de cadeiras."),
    "10": ficha(
        10, "Mussolini e o uso da Roma antiga pelo fascismo",
        "Texto de Glaydson J. da Silva: no décimo aniversário da Marcha sobre Roma (1932), **Mussolini** inaugura a "
        "**Via dell'Impero**, \"nova Via Sacra do Fascismo\", com estátuas de César, Augusto e Trajano, para o culto "
        "do antigo e a glória do Império Romano. \"Às sombras do passado recriado ergue-se a nova Roma\".\n\n"
        "A pergunta: com que objetivo a Antiguidade clássica foi retomada como patrimônio?",
        "O fascismo apresentava Mussolini como herdeiro dos imperadores romanos. Restaurar ruínas e erguer estátuas "
        "servia para **legitimar o regime**, usando os **vestígios restaurados** como propaganda. Resposta **B**.",
        {"A": "O fascismo exaltava o Império Romano (César, Augusto, Trajano), não o ideário cristão.",
         "C": "O objetivo era político (exaltar o regime), não difundir saberes antigos.",
         "D": "O fascismo era uma ditadura: suprimia a participação política.",
         "E": "Os modelos escolhidos são imperadores, não a República romana; e o regime era antidemocrático."},
        "Por que um ditador iria querer associar sua imagem à de César e Augusto?",
        [cl(HIS, ORG, "Os sistemas totalitários na Europa do século XX", "Fascismo italiano e usos do passado"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Patrimônio a serviço da propaganda política")],
        "reconhecer o uso político do passado e do patrimônio por regimes totalitários.",
        "a referência à \"Via Sacra do Fascismo\" e ao \"ufanismo italiano\".",
        "E pode confundir quem associa Roma antiga à República; o texto cita só imperadores.",
        "Compare com outros usos do passado pelo poder (o nazismo e a Antiguidade germânica, o Estado Novo e Tiradentes).",
        "Grupos de extrema direita ainda usam símbolos romanos, o que reacende o debate sobre usos políticos do passado."),
}

salvar(PROVA, F)

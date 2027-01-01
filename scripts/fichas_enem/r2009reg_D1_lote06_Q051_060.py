#!/usr/bin/env python3
"""ENEM 2009, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 51 a 60 (Ciências Humanas).
Modelo de Humanas do lote 5 (tópicos com topico("CH", ...)); 2009 não tem habilidade do INEP no banco."""
from base import cl, mc, salvar
from r2009reg_D1_comum import FIL, GEO, HIS, PROVA, SOC, fontes, prof, recs, recsp, registrar, topico

# Endereços tirados do índice da prova no Descomplica (aberto por curl em 01/01/2027) e páginas abertas uma a uma: a
# frase "A resposta correta da questão N ... é a alternativa X" confere com o gabarito do banco nas 10 questões.
for _k, _f in (("51", "os-regimes-totalitarios-da-primeira-metade-seculo-xx-apoiaram-se-fortemente-na-mobilizacao-da-juv/"),
               ("52", "do-ponto-de-vista-geopolitico-a-guerra-fria-dividiu-a-europa-em-dois-blocos-essa-divisao-propiciou-a-formacao-de-aliancas-antagonicas-de-carater-militar/"),
               ("53", "o-ano-de-1968-ficou-conhecido-pela-efervescencia-social-tal-como-se-pode-comprovar-pelo-seguinte-tr/"),
               ("54", "os-yanomami-constituem-uma-sociedade-indigena-do-norte-da-amazonia-e-formam-um-amplo-conjunto/"),
               ("55", "o-fim-da-guerra-fria-e-da-bipolaridade-entre-as-decadas-de-1980-e-1990-gerou-expectativas/"),
               ("56", "na-democracia-estado-unidense-os-cidadaos-sao-incluidos-na-sociedade-pelo-exercicio-pleno/"),
               ("57", "na-decada-de-30-do-seculo-xix-tocqueville-escreveu-as-seguintes-linhas-a-respeito-da-moralidade-n/"),
               ("58", "segundo-aristoteles-na-cidade-com-o-melhor-conjunto-de-normas-e-naquela-dotada-de-homens-absolutam/"),
               ("59", "para-caio-prado-jr-a-formacao-brasileira-se-completaria-no-momento-em-que-fosse-superada-a-nossa/"),
               ("60", "definicao-de-eleitor-foi-tema-de-artigos-nas-constituicoes-brasileiras-de-1891-e-de-1934-diz/")):
    registrar(_k, _f)

# Conteúdos de Ciências Humanas (exatamente como em data/enem/taxonomia.json)
CHIS = "História: períodos e historiografia (complemento)"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
FILO = "Filosofia: períodos e temas (complemento)"
SOCIO = "Sociologia: conceitos e temas (complemento)"

# Fontes das atualidades com data, número ou nome de lei (vistas em resultado de busca, 01/01/2027)
F_OTAN = "https://www.brasildefato.com.br/2022/05/18/finlandia-e-suecia-solicitam-formalmente-adesao-a-otan"
# Entrada efetiva dos dois países (conferida em busca em 01/01/2027)
F_OTAN_FIN = "https://www.brasildefato.com.br/2023/04/04/finlandia-oficializa-adesao-a-otan-russia-diz-que-respondera-proporcionalmente/"
F_OTAN_SUE = "https://www.brasildefato.com.br/2024/03/08/suecia-entra-oficialmente-na-otan-russia-ve-expansao-da-alianca-como-ameaca/"
F_OTAN_HQ = "https://www.nato.int/cps/fr/natohq/topics_49594.htm"
F_PASSEATA = "https://www.politize.com.br/passeata-dos-cem-mil/"
F_AI5 = "https://www.infoescola.com/ditadura-militar/ai-5/"
F_VOTO = "https://www.tse.jus.br/comunicacao/noticias/2026/Setembro/faltam-19-dias-saiba-para-quem-o-voto-e-obrigatorio-ou-facultativo"
F_ZWEIG = "https://www.scielo.br/j/sant/a/VFMSdYbHVZPJ5VVBKvY4yDt/?lang=en"
F_VOTOFEM = "https://www.camara.leg.br/internet/agencia/infograficos-html5/a-conquista-do-voto-feminino/index.html"
F_ELEIT = "https://www.tse.jus.br/comunicacao/noticias/2024/Julho/brasil-tem-mais-de-155-milhoes-de-eleitoras-e-eleitores-aptos-a-votar-em-2024"


def TH(prefixo):
    return topico("CH", prefixo)


F = {
    "51": mc(
        "Os regimes totalitários da primeira metade do século XX se apoiaram na mobilização da juventude em defesa de ideias grandiosas para o futuro da nação. Os jovens deveriam entender que só havia uma pessoa digna de ser amada e obedecida: o líder. Esses movimentos juvenis ajudaram a implantar e sustentar o nazismo, na Alemanha, e o fascismo, na Itália, na Espanha e em Portugal.\n\nA pergunta: como se caracterizava a atuação desses movimentos juvenis?",
        "Organizações como a **Juventude Hitlerista**, na Alemanha, e os grupos juvenis fascistas, na Itália, educavam os jovens para a **obediência cega ao líder** e para ver os opositores como inimigos da nação. Não havia espaço para o debate: quem pensava diferente era perseguido, muitas vezes com **violência**. Essa postura fechada, que rejeita qualquer outra ideia, é o **sectarismo**. Resposta **A**.",
        {"B": "Os regimes totalitários não conscientizavam a população de seus direitos: suprimiam direitos e liberdades.",
         "C": "Esses regimes valorizavam o esporte e o corpo forte, mas como preparação para a disciplina e a guerra; a marca dos movimentos juvenis era a obediência ao líder e o ataque aos opositores, e não um exemplo de vida saudável.",
         "D": "Não havia diálogo nem debate: o texto diz que só o líder devia ser amado e obedecido.",
         "E": "O termo \"populismo\" costuma ser usado para líderes latino-americanos como Vargas e Perón; os grandes comícios existiram, mas a alternativa não descreve a atuação dos grupos de jovens contra os opositores."},
        "O texto diz que só o líder devia ser obedecido. O que acontecia com quem discordava?",
        recs("51"),
        [cl(HIS, ORG, TH("Os sistemas totalitários"), "Juventude e propaganda no nazismo e no fascismo")],
        prof("51",
             "caracterizar a atuação dos movimentos juvenis dos regimes totalitários pela intolerância e pela violência contra opositores.",
             "o texto já informa a obediência absoluta ao líder, o que aponta para a intolerância.",
             "C e E descrevem aspectos que esses regimes de fato exploraram (o culto ao corpo e as grandes concentrações públicas), o que exige escolher a característica central dos grupos juvenis."),
        "Mostre cartazes de propaganda da Juventude Hitlerista e peça que os alunos identifiquem os valores que eles transmitiam e o que ficava de fora.",
        "Pesquisadores e escolas discutem como grupos extremistas ainda recrutam jovens, hoje também pelas redes sociais, e como a educação pode prevenir essa radicalização.",
        recsp("51"),
        fontes("51")),
    "52": mc(
        "Na Guerra Fria, a Europa foi dividida em dois blocos, com alianças militares opostas: a OTAN, no bloco ocidental (com os Estados Unidos e o Canadá), e o Pacto de Varsóvia, no bloco oriental. A divisão também foi política e econômica: capitalismo de um lado, socialismo do outro.\n\nA pergunta: como ficou conhecida essa divisão da Europa?",
        "A fronteira que separava a Europa ocidental, capitalista, da Europa oriental, sob influência da União Soviética, ficou conhecida como **Cortina de Ferro**. A expressão indica uma barreira quase intransponível de informações, pessoas e mercadorias entre os dois blocos. Resposta **A**.",
        {"B": "O Muro de Berlim dividia apenas a cidade de Berlim; era um símbolo da Cortina de Ferro, e não a divisão de toda a Europa.",
         "C": "A União Europeia é um bloco econômico e político de integração, formado depois do fim da Guerra Fria, e não uma divisão entre blocos.",
         "D": "A Convenção de Ramsar é um tratado internacional para a proteção das zonas úmidas; não tem relação com a Guerra Fria.",
         "E": "A Conferência de Estocolmo foi uma conferência da ONU sobre o meio ambiente; não tem relação com a divisão da Europa."},
        "Qual expressão descreve uma barreira que atravessava toda a Europa, e não só uma cidade?",
        recs("52"),
        [cl(HIS, ORG, TH("Geopolítica e conflitos"), "Guerra Fria: a divisão da Europa em blocos")],
        prof("52",
             "identificar a expressão \"Cortina de Ferro\" como nome da divisão da Europa na Guerra Fria.",
             "D e E tratam de meio ambiente e C de integração, o que deixa logo duas opções.",
             "o Muro de Berlim (B) é o símbolo mais conhecido da Guerra Fria, e o aluno precisa perceber que ele dividia só uma cidade."),
        "Mostre um mapa da Europa em 1955 com os países da OTAN e do Pacto de Varsóvia e peça que os alunos tracem a linha da Cortina de Ferro.",
        "Depois da invasão da Ucrânia pela Rússia, Finlândia e Suécia, países que por décadas ficaram fora das alianças militares, pediram para entrar na OTAN em 2022. As duas já são membros: a Finlândia entrou em 4 de abril de 2023 e a Suécia em 7 de março de 2024, e a aliança passou a ter 32 países.",
        recsp("52"),
        fontes("52") + (F_OTAN, F_OTAN_FIN, F_OTAN_SUE, F_OTAN_HQ)),
    "53": mc(
        "O ano de 1968 ficou conhecido pela efervescência social, como mostra um trecho de um jornal estudantil de Paris com propostas para uma revolução cultural: é preciso discutir em todos os lugares e com todos; pensar politicamente não é privilégio de uma minoria; autonomia supõe a partilha do poder; que ninguém tente rotular o movimento.\n\nA pergunta: o que é correto afirmar sobre os movimentos sociais de 1968?",
        "Os movimentos de 1968 (estudantes na França, protestos contra a Guerra do Vietnã, luta pelos direitos civis nos Estados Unidos, manifestações contra ditaduras) questionaram a autoridade e defenderam a participação de todos nas decisões. Essas ideias **inspiraram movimentos das décadas seguintes**, como o **pacifismo**, o **ambientalismo**, o **feminismo** e a defesa dos **direitos das minorias**. Resposta **E**.",
        {"A": "Os movimentos tinham forte conotação política: o próprio texto fala em pensar politicamente e em partilhar o poder.",
         "B": "Houve movimentos também fora dos países desenvolvidos, como no Brasil e no México, e em países socialistas, como a Tchecoslováquia.",
         "C": "O conservadorismo ganhou força em alguns países nas décadas de 1970 e 1980, mas não como resultado desses movimentos, cujo legado foi a ampliação de direitos.",
         "D": "A repercussão política foi grande: na França, os protestos e as greves abalaram o governo, e no Brasil as manifestações enfrentaram a ditadura."},
        "Pense em movimentos que você conhece hoje, como o ambientalista e o feminista. Eles têm alguma raiz nas ideias de 1968?",
        recs("53"),
        [cl(HIS, DIV, TH("Movimentos culturais no mundo ocidental"), "Os movimentos de 1968 e a contracultura"),
         cl(HIS, ORG, TH("A luta pela conquista de direitos"), "Legado de 1968: pacifismo, feminismo, ambientalismo, minorias")],
        prof("53",
             "reconhecer os movimentos de 1968 como inspiração para mobilizações posteriores por direitos.",
             "o trecho do jornal estudantil deixa claro o caráter político e participativo do movimento, o que elimina A e D.",
             "B e C trazem informações parcialmente plausíveis (força dos meios de comunicação nos países ricos, avanço conservador depois), e o aluno precisa conhecer a abrangência e o legado dos movimentos."),
        "Divida a turma em grupos para pesquisar 1968 em diferentes lugares (Paris, Estados Unidos, Praga, Rio de Janeiro) e comparar as reivindicações.",
        "No Brasil, 1968 foi o ano da Passeata dos Cem Mil, no Rio de Janeiro, em junho, e do AI-5, em 13 de dezembro, que endureceu a ditadura militar.",
        recsp("53"),
        fontes("53") + (F_PASSEATA, F_AI5)),
    "54": mc(
        "Texto sobre os Yanomami, povo indígena do norte da Amazônia. Para eles, *urihi*, a \"terra-floresta\", não é um cenário inerte nem objeto de exploração econômica, mas uma entidade viva. A floresta tem um sopro vital, *wixia*, muito longo: se não for desmatada, não morrerá; é graças a esse sopro úmido que as plantas crescem. Se os brancos fizerem os Yanomami desaparecer para desmatar a floresta, ficarão pobres e terão fome e sede.\n\nA pergunta: de acordo com o texto, em que os Yanomami acreditam?",
        "O texto diz que *wixia* é o **sopro vital** da floresta: é graças a ele que as plantas crescem e a floresta não morre nem se desfaz. Ou seja, *wixia* é a **capacidade da floresta de se manter viva** por seus próprios processos. Resposta **E**.",
        {"A": "O texto diz que a floresta \"não se decompõe\" no sentido de que não morre enquanto não for desmatada; não fala de organismos decompositores.",
         "B": "É o contrário: o texto diz que, para os Yanomami, a floresta não é objeto de exploração econômica.",
         "C": "O texto mostra o homem branco como ameaça: se desmatar a floresta, ficará pobre e terá fome e sede.",
         "D": "O texto não compara a importância das folhas e da água com a do sopro vital; cita as folhas e a água como sinais de que a floresta está viva."},
        "Releia a frase sobre *wixia*. O que acontece com as plantas graças a esse sopro?",
        recs("54"),
        [cl(HIS, DIV, TH("História dos povos indígenas"), "A visão yanomami da floresta"),
         cl(GEO, NAT, TH("Relação homem-natureza"), "Natureza como entidade viva e como recurso econômico")],
        prof("54",
             "interpretar o conceito yanomami de *wixia* a partir do texto.",
             "a resposta está quase literal no texto, e B e C contradizem frases explícitas.",
             "A usa a palavra \"decompõe\" fora do sentido do texto, o que pode confundir quem associa o termo à biologia."),
        "Compare com a turma a visão yanomami da floresta e a visão da floresta como recurso econômico, e discuta que consequências cada uma traz para o uso da terra.",
        "A Terra Indígena Yanomami, em Roraima e no Amazonas, tem sofrido com o garimpo ilegal, que contamina os rios com mercúrio e leva doenças às aldeias.",
        recsp("54"),
        fontes("54")),
    "55": mc(
        "O fim da Guerra Fria e da bipolaridade, entre as décadas de 1980 e 1990, gerou a expectativa de uma ordem internacional com menos conflitos e com vários polos de poder (multipolaridade).\n\nA pergunta: o que o panorama estratégico do mundo pós-Guerra Fria apresenta?",
        "A expectativa de paz não se confirmou. Com o fim da disputa entre os dois blocos, ganharam força **conflitos internos**, ligados ao **nacionalismo**, às **disputas étnicas** (como nas guerras da antiga Iugoslávia e no genocídio de Ruanda, nos anos 1990) e ao **extremismo religioso**, e cresceram ameaças que atravessam fronteiras, como o **terrorismo**, o **tráfico de drogas** e o **crime organizado**. Resposta **A**.",
        {"B": "A corrida armamentista não acabou: as grandes potências continuaram com gastos militares altos, e a Europa viveu guerras nos Bálcãs.",
         "C": "As grandes potências continuaram intervindo militarmente, muitas vezes sem a ONU, como na invasão do Iraque pelos Estados Unidos.",
         "D": "A ameaça nuclear não desapareceu: outros países desenvolveram armas nucleares depois do fim da Guerra Fria.",
         "E": "Os Estados Unidos ficaram como superpotência militar, mas nem sempre se submeteram às decisões da ONU, como na invasão do Iraque."},
        "A expectativa de paz se confirmou? Que tipo de conflito ganhou força nos anos 1990?",
        recs("55"),
        [cl(GEO, ORG, TH("Conflitos político-culturais pós-Guerra Fria"), "Conflitos étnicos, nacionalismo e terrorismo")],
        prof("55",
             "identificar as características dos conflitos no mundo depois da Guerra Fria.",
             "as alternativas B, C e D descrevem um mundo mais pacífico, o que o enunciado já põe em dúvida ao falar em \"expectativas\".",
             "E mistura uma parte verdadeira (os EUA como única superpotência) com uma falsa (a submissão à ONU)."),
        "Peça que os alunos localizem num mapa conflitos dos anos 1990 e 2000 e classifiquem cada um (étnico, religioso, nacionalista, ligado ao terrorismo).",
        "As guerras civis e os conflitos internos, como os da Síria e do Sudão, continuam a provocar grandes ondas de refugiados.",
        recsp("55"),
        fontes("55")),
    "56": mc(
        "Na democracia dos Estados Unidos, os cidadãos são incluídos na sociedade pelo exercício pleno dos direitos políticos e também pela ideia de direito de propriedade, que o governo deve garantir. Por isso, até quem tem uma pequena propriedade se sente cidadão de pleno direito.\n\nA pergunta: na tradição política dos EUA, qual é uma forma de incluir socialmente os cidadãos?",
        "O texto liga a cidadania a dois elementos: os **direitos políticos** (a democracia) e o **direito de propriedade**, que permite a cada pessoa buscar seu próprio sucesso econômico. Mesmo o pequeno proprietário se sente cidadão pleno. Ou seja, a tradição norte-americana **vincula a democracia às possibilidades econômicas de cada indivíduo**. Resposta **D**.",
        {"A": "O governo deve garantir o direito de propriedade, mas a ideia é a autonomia do indivíduo, e não submetê-lo à proteção do governo.",
         "B": "O texto diz o contrário: até quem tem pouca propriedade se sente cidadão pleno, sem hierarquia pelas posses.",
         "C": "A tradição descrita é a da propriedade individual, e não a da propriedade comunal.",
         "E": "O texto não fala em obrigação de ter propriedade, e sim no direito de propriedade garantido pelo governo."},
        "O texto fala de dois elementos que fazem alguém se sentir cidadão nos EUA. Quais são?",
        recs("56"),
        [cl(HIS, ORG, TH("O desenvolvimento do pensamento liberal"), "Liberalismo, democracia e direito de propriedade nos EUA")],
        prof("56",
             "relacionar a cidadania nos EUA à combinação de direitos políticos e direito de propriedade individual.",
             "o texto apresenta claramente os dois elementos (direitos políticos e propriedade).",
             "as alternativas usam palavras do texto (governo, propriedade, posses) em afirmações que ele não faz, o que exige leitura atenta."),
        "Discuta com a turma o que significa \"sonho americano\" e compare com a ideia de cidadania ligada a direitos sociais garantidos pelo Estado.",
        "No Brasil, a casa própria também é vista como sinal de estabilidade, e programas habitacionais do governo financiam moradias para famílias de baixa renda.",
        recsp("56"),
        fontes("56")),
    "57": mc(
        "Na década de 1830, Tocqueville escreveu sobre a moralidade nos Estados Unidos: a opinião pública norte-americana é dura com a falta de moral, porque ela desvia a atenção da busca do bem-estar e prejudica a harmonia doméstica, tão essencial ao sucesso dos negócios; por isso, ser casto é uma questão de honra.\n\nA pergunta: o que se infere do trecho sobre os norte-americanos daquele tempo, segundo Tocqueville?",
        "O trecho explica **por que** a falta de moral era condenada: ela atrapalhava a **busca do bem-estar** e a **harmonia doméstica**, essencial ao **sucesso dos negócios**. A conduta moral era valorizada porque estava ligada ao **progresso econômico**. Resposta **D**.",
        {"A": "O trecho mostra o contrário: a moral era valorizada, e não deixada de lado em nome do êxito.",
         "B": "O texto liga a moral ao sucesso dos negócios, mas não diz que ela garantia enriquecimento rápido.",
         "C": "A honra aparece ligada ao comportamento moral (ser casto), e não separada dele.",
         "E": "É o inverso: a falta de moral prejudicava a harmonia doméstica; a castidade a protegia."},
        "Segundo o trecho, por que a falta de moral era tão condenada? O que ela prejudicava?",
        recs("57"),
        [cl(SOC, SOCIO, TH("Teoria sociológica clássica"), "Tocqueville e a sociedade norte-americana"),
         cl(HIS, ORG, TH("O desenvolvimento do pensamento liberal"), "Moral e vida econômica nos EUA do século XIX")],
        prof("57",
             "inferir do trecho de Tocqueville a relação entre conduta moral e progresso econômico.",
             "o trecho explicita a ligação entre moral, harmonia doméstica e sucesso dos negócios.",
             "B também liga moral e dinheiro, e o aluno precisa notar que o texto não fala em enriquecimento rápido."),
        "Peça que os alunos comparem o trecho com a ideia de que o trabalho disciplinado e a poupança são virtudes, e discutam se essa visão ainda aparece hoje.",
        "Muitas empresas adotam códigos de ética e programas de integridade, o que mostra que a conduta moral ainda é apresentada como parte do sucesso nos negócios.",
        recsp("57"),
        fontes("57")),
    "58": mc(
        "Trecho da *Política*, de Aristóteles: na cidade com as melhores normas e com homens justos, os cidadãos não devem viver uma vida de trabalho trivial ou de negócios, considerada desprezível e incompatível com as qualidades morais; nem devem ser agricultores os que aspiram à cidadania, pois o lazer é indispensável para desenvolver as qualidades morais e para a prática política.\n\nA pergunta: o que o trecho permite compreender sobre a cidadania?",
        "Para Aristóteles, a cidadania exige **tempo livre** (lazer) para as atividades políticas. Por isso, quem trabalha com as mãos, no comércio ou na agricultura, não deveria ser cidadão. A cidadania aparece como privilégio dos **grupos sociais superiores**, que não precisam trabalhar, numa visão **hierarquizada** da sociedade. Resposta **B**.",
        {"A": "A alternativa faz um julgamento moral de hoje sobre o texto; a questão pede o que o trecho permite compreender sobre a cidadania na visão de Aristóteles.",
         "C": "O trecho exclui trabalhadores e agricultores; mesmo na democracia de Atenas, mulheres, estrangeiros e escravizados não eram cidadãos.",
         "D": "O tempo livre serve às qualidades morais e à prática política em geral; o trecho não fala em tribunais.",
         "E": "O trecho descreve a cidade ideal de Aristóteles, e não a prática de Atenas, onde artesãos e pequenos agricultores também participavam da assembleia como cidadãos."},
        "Quem, segundo o trecho, não deveria ser cidadão? O que isso revela sobre a sociedade?",
        recs("58"),
        [cl(FIL, FILO, TH("Filosofia política"), "Aristóteles e a cidadania"),
         cl(HIS, ORG, TH("Cidadania e democracia na Antiguidade"), "Cidadania na Grécia antiga")],
        prof("58",
             "compreender a concepção aristotélica de cidadania como privilégio de quem dispõe de tempo livre.",
             "o trecho diz com clareza quem fica de fora (trabalhadores, comerciantes, agricultores).",
             "E parece próxima do texto, mas confunde a cidade ideal de Aristóteles com a prática ateniense; C atrai quem associa automaticamente Grécia e democracia."),
        "Compare com a turma quem podia ser cidadão em Atenas, quem podia votar no Brasil em 1891 e quem pode votar hoje.",
        "Hoje, no Brasil, o voto é obrigatório para os alfabetizados de 18 a 70 anos e facultativo para quem tem 16 ou 17 anos, para os maiores de 70 e para os analfabetos.",
        recsp("58"),
        fontes("58") + (F_VOTO,)),
    "59": mc(
        "Texto do crítico Roberto Schwarz sobre três intérpretes do Brasil. Para Caio Prado Jr., a formação do país se completaria quando fosse superada a herança colonial de desorganização social. Para Sérgio Buarque de Holanda, o país será moderno quando superar a herança portuguesa, rural e autoritária. Para Celso Furtado, a nação não se completa enquanto o comando econômico não passar para dentro do país. Nos três, a conclusão do processo está no futuro, \"que agora parece remoto\".\n\nA pergunta: que sentença sintetiza esses pontos de vista sobre a formação do Brasil?",
        "Nos três autores, a formação do Brasil é um processo **inacabado**, sempre adiado para um **futuro** que parece cada vez mais distante. A sentença que expressa isso é **\"Brasil, a eterna esperança\"**: um país que espera sempre se completar, sem chegar lá. Resposta **B**.",
        {"A": "A frase é otimista e sugere progresso em curso, enquanto o texto diz que a conclusão parece remota.",
         "C": "A frase fala em glória no passado e grandeza no presente, mas os três autores apontam problemas herdados do passado e um presente ainda incompleto.",
         "D": "A frase é um elogio ufanista à beleza e ao tamanho do país, sem relação com a ideia de formação inacabada.",
         "E": "É um verso do Hino Nacional que exalta a grandeza natural do país; não trata da formação social e econômica."},
        "O que os três autores têm em comum sobre quando a formação do Brasil se completaria?",
        recs("59"),
        [cl(HIS, CHIS, TH("Historiografia"), "Intérpretes do Brasil: Caio Prado Jr., Sérgio Buarque de Holanda e Celso Furtado"),
         cl(SOC, SOCIO, TH("Cultura, identidade"), "A formação nacional como projeto inacabado")],
        prof("59",
             "sintetizar a ideia comum a três intérpretes do Brasil: a formação nacional como processo inacabado, adiado para o futuro.",
             "o texto repete em cada autor que a conclusão está no futuro, e a última frase diz que esse futuro parece remoto.",
             "as alternativas são frases ufanistas conhecidas, e o aluno precisa perceber que só uma expressa a espera sem fim."),
        "Peça que os alunos pesquisem slogans e frases sobre o Brasil usados em diferentes épocas e discutam que visão de país cada um transmite.",
        "A ideia do Brasil como país que vive à espera do futuro aparece no título do livro *Brasil, país do futuro*, publicado por Stefan Zweig em 1941.",
        recsp("59"),
        fontes("59") + (F_ZWEIG,)),
    "60": mc(
        "As Constituições de 1891 e de 1934 definiram quem era eleitor. A de 1891 (art. 70): são eleitores os cidadãos maiores de 21 anos que se alistarem na forma da lei. A de 1934 (art. 180): são eleitores os brasileiros de um e de outro sexo, maiores de 18 anos, que se alistarem na forma da lei.\n\nA pergunta: comparando os dois artigos quanto ao gênero dos eleitores, o que se conclui?",
        "A Constituição de 1934 diz expressamente **\"de um e de outro sexo\"**, o que mostra que antes as mulheres não estavam incluídas. Na Primeira República, a palavra \"cidadãos\" do artigo de 1891 foi entendida como referente **só aos homens**, e as mulheres não votavam. O voto feminino só veio com o **Código Eleitoral de 1932**, e a Constituição de 1934 o incorporou. Resposta **E**.",
        {"A": "A Constituição de 1934 de fato reduziu a idade mínima, mas a pergunta é sobre o gênero dos eleitores.",
         "B": "Na prática, a palavra \"cidadãos\" de 1891 não incluía as mulheres, que só conquistaram o voto em 1932.",
         "C": "A Carta de 1891 não permitia o voto das mulheres, e as duas Cartas exigiam idade mínima e alistamento: nem qualquer cidadão podia ser eleitor.",
         "D": "O voto feminino não era permitido em 1891; só foi conquistado com o Código Eleitoral de 1932."},
        "Por que a Constituição de 1934 precisou escrever \"de um e de outro sexo\"?",
        recs("60"),
        [cl(HIS, ORG, TH("A luta pela conquista de direitos"), "A conquista do voto feminino"),
         cl(HIS, CHIS, TH("Era Vargas"), "Código Eleitoral de 1932 e Constituição de 1934")],
        prof("60",
             "comparar os artigos das Constituições de 1891 e 1934 e reconhecer a exclusão das mulheres do voto na Primeira República.",
             "a expressão \"de um e de outro sexo\" em 1934 chama a atenção para a diferença.",
             "A traz uma informação verdadeira (a redução da idade), mas fora do foco da pergunta; B explora a ambiguidade da palavra \"cidadãos\"."),
        "Peça que os alunos montem uma linha do tempo do direito de voto no Brasil (quem podia votar em 1824, 1891, 1932, 1934 e 1988).",
        "As mulheres são hoje a maioria do eleitorado brasileiro: nas eleições de 2024, eram cerca de 52% dos eleitores aptos a votar, segundo o TSE.",
        recsp("60"),
        fontes("60") + (F_VOTOFEM, F_ELEIT)),
}

if __name__ == "__main__":
    salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 36 a 45."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D1_CD1"
LP, ART, EF, HIS = "Língua Portuguesa", "Artes", "Educação Física", "História"
ARTE = "Produção e recepção de textos artísticos"
PRAT = "Estudo das práticas corporais"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2023/enem-dia-1-prova-azul-05-11-2023-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2023"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/1dia/enem2023_1dia.pdf"
ASS45 = "https://plataformaassaad.com.br/questao-45-caderno-azul-do-enem-2023-dia-1/"

novo("obj", "Resolução comentada do 1º dia do ENEM 2023 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    36: "manifestacao-marabaixo-se-constituiu-em-expressao-de-arte-e-cultura-exercendo-funcao-de",
    37: "o-artista-goiano-wolney-fernandes-busca-expor-seu-trabalho-por-meio-de-plataformas-virtuais",
    38: "o-movimento-rap-dos-povos-originarios-brasil-revela-oa",
    39: "noticia-trata-da-mudanca-ocorrida-em-um-dicionario-da-lingua-portuguesa",
    40: "no-texto-os-limites-potencial-inclusivo-esporte-sao-dados-pela",
    41: "o-fato-relatado-na-noticia-chama-atencao-acerca-da-necessidade-de-reflexao-sobre-relacao-entre-o",
    42: "o-fator-central-que-impacta-realizacao-de-praticas-corporais-atividades-fisicas-no-tempo-de-lazer",
    43: "esse-e-um-trecho-discurso-de-rui-barbosa-na-academia-brasileira-de-letras-em-homenagem-machado",
    44: "essa-campanha-publicitaria-ministerio-da-saude-visa",
    45: "o-objetivo-desse-texto-e",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in range(36, 46):
    novo(f"pol{n}", f"Questão {n}, caderno azul: gabarito e resolução (Poliedro)", POL.format(n=n), "comentario")
novo("ass45", "Questão 45: resolução comentada (Plataforma Assaad)", ASS45, "comentario")
novo("bro", "Brô Mc's, grupo de rap indígena", "https://pt.wikipedia.org/wiki/Br%C3%B4_Mc's", "wikipedia")
novo("kunumi", "Kunumi MC", "https://pt.wikipedia.org/wiki/Kunumi_MC", "wikipedia")
novo("rap_br", "Rap no Brasil", "https://pt.wikipedia.org/wiki/Rap_no_Brasil", "wikipedia")
novo("direitos_lgbt", "Direitos LGBT no Brasil", "https://pt.wikipedia.org/wiki/Direitos_LGBT_no_Brasil", "wikipedia")
novo("trans_esporte", "Pessoas transgênero nos esportes", "https://pt.wikipedia.org/wiki/Pessoas_transg%C3%AAnero_nos_esportes", "wikipedia")
novo("halter2020", "Halterofilismo nos Jogos de 2020, mais de 87 kg feminino (prova de Laurel Hubbard)", "https://pt.wikipedia.org/wiki/Halterofilismo_nos_Jogos_Ol%C3%ADmpicos_de_Ver%C3%A3o_de_2020_-_Mais_de_87_kg_feminino", "wikipedia")
novo("toquio", "Jogos Olímpicos de Verão de 2020 (Tóquio)", "https://pt.wikipedia.org/wiki/T%C3%B3quio_2021", "wikipedia")
novo("crono_toquio", "Cronologia dos Jogos Olímpicos de 2020 (inclui a desistência de Simone Biles)", "https://pt.wikipedia.org/wiki/Cronologia_dos_Jogos_Ol%C3%ADmpicos_de_Ver%C3%A3o_de_2020", "wikipedia")
novo("sedentarismo", "Sedentarismo", "https://pt.wikipedia.org/wiki/Sedentarismo", "wikipedia")
novo("a_carolina", "A Carolina, soneto de Machado de Assis", "https://pt.wikipedia.org/wiki/A_Carolina", "wikipedia")
novo("ruy", "Ruy Barbosa", "https://pt.wikipedia.org/wiki/Ruy_Barbosa_de_Oliveira", "wikipedia")
novo("amamentacao", "Amamentação", "https://pt.wikipedia.org/wiki/Amamenta%C3%A7%C3%A3o", "wikipedia")
novo("carta_aberta", "Carta aberta", "https://pt.wikipedia.org/wiki/Carta_aberta", "wikipedia")
novo("genero_textual", "Gênero textual", "https://pt.wikipedia.org/wiki/G%C3%AAnero_textual", "wikipedia")


def fontes(n, *extra):
    return (DESC.format(s=SLUG[n]),) + tuple(extra) + (POL.format(n=n), OBJ)


F = {
    "36": mc(
        "O texto do IPHAN explica que o **Marabaixo** é uma expressão das comunidades negras do **Amapá**. O nome remete às **mortes de escravizados nos navios negreiros**, que eram jogados na água: em sua homenagem, cantavam-se **hinos de lamento** \"mar abaixo, mar acima\". **Depois**, o Marabaixo passou a fazer parte da vida das comunidades num ciclo de **danças, cantorias com tambores e festas religiosas**, e em 2018 virou Patrimônio Cultural do Brasil.\n\nA pergunta: que função o Marabaixo passou a exercer?",
        "O texto mostra uma transformação: o que nasceu como **lamento** por uma tragédia (as mortes nos navios) virou **dança, música e festa** das comunidades negras. Um episódio dramático ganhou **novo sentido** em práticas culturais vivas. É **ressignificar episódios dramáticos em novas práticas culturais**. Resposta **A**.",
        {"B": "O \"mar\" está no nome, mas o texto não diz que a dança imita os movimentos do mar.",
         "C": "É a armadilha: o lamento pelos mortos é a **origem**, mas o texto diz que \"posteriormente\" o Marabaixo se tornou dança, canto e festa. Ficar só no lamento ignora a transformação.",
         "D": "É o contrário: o Marabaixo **mantém viva** a memória da escravidão, não a apaga.",
         "E": "O texto não diz que atos fúnebres são encenados com alegria. Diz que o lamento deu origem a um ciclo de festas religiosas e danças."},
        "Palavras de tempo como **\"posteriormente\"** marcam mudança. Quando o texto conta uma origem e depois uma transformação, a resposta costuma estar na transformação.",
        [rec("desc36", "correta", "Descomplica"), rec("obj", "C", "Curso Objetivo"), rec("pol36", "analise", "Poliedro")],
        [cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Marabaixo: da memória da escravidão à festa"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Marabaixo como patrimônio imaterial afro-amapaense")],
        "**Objetivo:** reconhecer a ressignificação de experiências históricas em manifestações culturais.\n\n**O que facilita:** a palavra \"posteriormente\" marca a mudança.\n\n**O que dificulta:** C repete a origem descrita no texto e atrai quem não lê até o fim; o verbo \"ressignificar\" pode ser pouco familiar.\n\n**Dados do INEP:** habilidade H12 de Linguagens; dificuldade mediana (nota equivalente 583).",
        "Mostre vídeos do Marabaixo e de outras manifestações afro-brasileiras registradas pelo IPHAN (jongo, tambor de crioula, maracatu). Peça que a turma pesquise a origem de cada uma e identifique o que se transformou ao longo do tempo.",
        "O Marabaixo foi registrado pelo IPHAN em 2018 no Livro das Formas de Expressão. O registro de manifestações afro-brasileiras como patrimônio imaterial é parte das políticas de valorização da cultura negra.",
        recp("desc36", "obj"),
        fontes(36)),
    "37": mc(
        "O texto conta que o artista goiano **Wolney Fernandes** descobriu há pouco o uso das **redes sociais \"como forma de ampliar universos\"**. Ele começou a criar quando o ambiente em Goiás era \"árido\" para as artes visuais e diz: \"Hoje, ser diferente é uma potência\". Suas **colagens aparecem em capas de livros pelo Brasil e exterior**.\n\nA pergunta: com que objetivo ele expõe o trabalho em plataformas virtuais?",
        "**Gabarito oficial: C.** As redes servem para \"ampliar universos\": levar a obra para além do ambiente limitado de onde ele começou, alcançando públicos **no Brasil e no exterior**. É usar as redes como **vitrine internacional, para dar mais visibilidade** às obras. Resposta **C**.",
        {"A": "A colagem não depende das redes para existir. O texto fala de alcance de público, não de dificuldades técnicas.",
         "B": "As capas de livros são uma **consequência** da visibilidade, não o motivo de usar as redes.",
         "D": "É a alternativa que atrai pela frase \"ser diferente é uma potência\". Mas a frase fala do ambiente atual para quem é diferente, não do objetivo de usar as redes. O texto liga as redes a \"ampliar universos\", ou seja, a alcançar mais gente. (O Poliedro marcou D em seu gabarito, mas o oficial é C.)",
         "E": "O texto não fala em dar sentido tecnológico às colagens."},
        "Quando o texto diz **para que** algo é usado (\"como forma de ampliar universos\"), procure a alternativa que traduz essa finalidade. Frases de efeito do entrevistado podem ser armadilhas.",
        [rec("desc37", "correta", "Descomplica"), rec("obj", "D", "Curso Objetivo"), rec("pol37", "analise", "Poliedro")],
        [cl(ART, ARTE, "Artes Visuais", "Colagem e circulação da obra nas redes sociais"),
         cl(LP, DIG, "a função social das novas tecnologias", "Redes sociais como vitrine para artistas")],
        "**Objetivo:** reconhecer o papel das redes sociais na circulação da produção artística.\n\n**O que facilita:** a expressão \"ampliar universos\" e a menção a \"Brasil e exterior\".\n\n**O que dificulta:** a frase \"ser diferente é uma potência\" puxa para D.\n\n**Divergência:** o Poliedro indicou **D** no gabarito de sua resolução; o gabarito oficial do INEP é **C**, que também é a resposta do Curso Objetivo. Seguimos o gabarito oficial.\n\n**Dados do INEP:** habilidade H12 de Linguagens; dificuldade difícil (nota equivalente 633).",
        "Peça que cada aluno escolha um artista que conheceu pelas redes sociais e pesquise: onde ele vive, onde expõe, como ficou conhecido. Discuta as vantagens e os riscos (dependência de algoritmos) de usar as redes como vitrine.",
        "Redes sociais tornaram-se o principal meio de divulgação de muitos artistas visuais, ilustradores e designers, que encontram ali clientes e editoras de vários países.",
        recp("desc37", "obj"),
        fontes(37)),
    "38": mc(
        "O texto apresenta o **Brô MCs**, o mais antigo grupo de **rap indígena** do Brasil, criado em 2009 na aldeia Jaguapiru, em Dourados (MS). Os integrantes conheceram o rap **pelo rádio**. O grupo influenciou outros, como **Kunumí MC**, jovem da aldeia Krukutu (SP), que vê o rap como \"cultura da defesa\" e faz letras inspiradas **tanto pelo rap quanto pelos ritmos indígenas**, falando sobretudo da **demarcação de terras**.\n\nA pergunta: o que esse movimento revela?",
        "O rap nasceu como manifestação **urbana** contemporânea. Os indígenas o adotaram e o **misturaram** com seus ritmos, sua língua e suas lutas (demarcação de terras). É a **fusão de manifestações artísticas urbanas contemporâneas com a cultura indígena**. Resposta **A**.",
        {"B": "Não há oposição entre temas indígenas e urbanos. O rap urbano é usado para falar das causas indígenas.",
         "C": "Foi justamente pelo **rádio** que eles conheceram o rap. O texto não fala de rejeição.",
         "D": "É o contrário: as letras falam da realidade indígena, como a demarcação de terras.",
         "E": "Kunumí gosta de poesia, mas o movimento não tem como foco estimular o estudo da poesia indígena."},
        "Quando o texto descreve algo que mistura duas origens (\"inspiradas tanto pelo rap quanto pelos ritmos indígenas\"), procure a alternativa que fala em **fusão** ou **diálogo**.",
        [rec("bro", "correta"), rec("kunumi", "analise"), rec("desc38", "B", "Descomplica")],
        [cl(ART, ARTE, "Música", "Rap indígena: Brô MCs e Kunumi MC"),
         cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Rap como ferramenta de luta pela demarcação de terras")],
        "**Objetivo:** reconhecer o diálogo entre manifestações culturais diferentes.\n\n**O que facilita:** o texto diz que as letras são inspiradas \"tanto pelo rap quanto pelos ritmos indígenas\".\n\n**O que dificulta:** pouco; os distratores contradizem o texto.\n\n**Dados do INEP:** habilidade H13 de Linguagens; dificuldade fácil (nota equivalente 501).",
        "Ouça com a turma uma música do Brô MCs (que mistura português e guarani) e uma de Kunumi MC. Peça que identifiquem elementos do rap e elementos indígenas. Discuta o mito de que indígenas que usam tecnologia ou música urbana \"deixam de ser indígenas\".",
        "A demarcação de terras indígenas segue no centro do debate político brasileiro, com a discussão sobre o marco temporal no STF e no Congresso. Artistas indígenas usam a música e as redes sociais para levar essa pauta a novos públicos.",
        recp("bro", "kunumi", "rap_br"),
        fontes(38)),
    "39": mc(
        "A notícia da BBC conta que uma **petição on-line**, criada por um cidadão paulista casado com outro homem, levou o dicionário **Michaelis** a mudar a definição de **\"casamento\"**: antes era \"união entre homem e mulher\"; agora se refere a \"**pessoas**\". Para o diretor do site da petição, isso mostra a \"eficiência da mobilização\": \"Em dois dias, mudou-se uma definição que permanecia a mesma há décadas\".\n\nA pergunta: segundo o texto, o que impulsionou a mudança?",
        "A mudança aconteceu porque um cidadão **criou uma petição pública** e outras pessoas a apoiaram: é a \"mobilização\" elogiada no texto. Foi a **utilização pública da petição pelos cidadãos**. Resposta **C**.",
        {"A": "A mudança no verbete foi o **resultado**. E ela não incluiu informações: trocou \"homem e mulher\" por \"pessoas\".",
         "B": "O casamento sempre foi socialmente importante; isso não explica por que a definição mudou **naquele momento**.",
         "D": "Os \"dois dias\" se referem à rapidez da mudança depois da petição, não à disseminação do verbete na internet.",
         "E": "O diretor da plataforma faz propaganda dela, mas não foi a divulgação da plataforma que provocou a mudança, e sim o uso que um cidadão fez dela."},
        "Separe **causa** e **resultado**. A pergunta quer a causa (o que impulsionou); alternativas que descrevem o resultado (o verbete novo) estão erradas.",
        [rec("direitos_lgbt", "correta"), rec("desc39", "analise", "Descomplica"), rec("pol39", "D", "Poliedro")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Petição on-line como mobilização cidadã"),
         cl(LP, ASP, CTX, "Mudança na definição de casamento num dicionário")],
        "**Objetivo:** identificar a causa de uma mudança relatada numa notícia.\n\n**O que facilita:** a primeira frase (\"A petição on-line [...] surtiu efeito\").\n\n**O que dificulta:** confundir causa e efeito (A) e a fala do diretor da plataforma (E).\n\n**Dados do INEP:** habilidade H4 de Linguagens; dificuldade mediana (nota equivalente 599).",
        "Compare definições de uma mesma palavra em dicionários de épocas diferentes (casamento, família). Discuta: dicionários registram o uso da língua ou ditam como ela deve ser? Por que eles mudam?",
        "O casamento civil entre pessoas do mesmo sexo é garantido no Brasil desde a Resolução nº 175/2013 do Conselho Nacional de Justiça, depois de o STF reconhecer a união estável homoafetiva em 2011.",
        recp("direitos_lgbt"),
        fontes(39)),
    "40": mc(
        "O texto conta a história da levantadora de peso neozelandesa **Laurel Hubbard**, primeira mulher abertamente transgênero a disputar uma Olimpíada (Tóquio). Ela competia na categoria masculina nos anos 1990, se afastou, fez a transição de gênero e se declarou mulher trans em 2013. Para o **COI**, mulheres trans podem competir se o nível de **testosterona** estiver **abaixo de 10 nanomols por litro por pelo menos 12 meses**.\n\nA pergunta: o que limita o potencial inclusivo do esporte, segundo o texto?",
        "A participação de Laurel só é permitida se o corpo dela atender a um **critério biológico padronizado**: um nível máximo de testosterona por um tempo mínimo. A inclusão depende de **características biológicas padronizadas**. Resposta **B**.",
        {"A": "Ela não ganhou medalha, mas isso não limita a inclusão. Participar já foi o marco.",
         "C": "O texto não discute a criação de uma categoria só para pessoas trans.",
         "D": "Os 12 meses são de nível hormonal controlado, não de afastamento das competições.",
         "E": "A terapia hormonal é permitida e citada no texto. A regra controla o nível de testosterona, não proíbe o uso de hormônios."},
        "Quando o texto traz um **número de regra** (\"abaixo de 10 nanomols por litro\"), pergunte: o que essa regra está medindo? Aqui, uma característica do corpo.",
        [rec("trans_esporte", "correta"), rec("halter2020", "analise"), rec("desc40", "E", "Descomplica")],
        [cl(EF, PRAT, "o esporte", "Inclusão de atletas trans e critérios hormonais do COI"),
         cl(EF, PRAT, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Testosterona e categorias esportivas por sexo")],
        "**Objetivo:** reconhecer os limites de políticas de inclusão no esporte.\n\n**O que facilita:** a regra do COI é citada literalmente.\n\n**O que dificulta:** E usa vocabulário técnico (\"substâncias exógenas\") que lembra a terapia hormonal; D confunde os 12 meses com afastamento.\n\n**Dados do INEP:** habilidade H11 de Linguagens; dificuldade mediana (nota equivalente 558).",
        "Promova um debate orientado: quais critérios o esporte deve usar para dividir categorias (sexo, peso, idade, nível hormonal)? Que valores estão em jogo (justiça competitiva, inclusão)? Cuide para que o debate seja respeitoso com pessoas trans.",
        "As regras para participação de atletas trans mudaram desde Tóquio: o COI passou a deixar a decisão para cada federação internacional, e várias federações adotaram regras próprias. O tema segue em discussão.",
        recp("trans_esporte", "halter2020"),
        fontes(40)),
    "41": mc(
        "A notícia relata o depoimento da ginasta **Simone Biles** ao Senado dos EUA: \"Ganhei 25 medalhas em mundiais, sete em Jogos Olímpicos, e **sou uma sobrevivente de abuso sexual**.\" Ela culpa o ex-médico Larry Nassar e \"todo o sistema que o permitiu\". O texto lembra que, em Tóquio, uma **lesão psicológica** a impediu de competir como previa, e que ela virou líder na luta contra o **preconceito com problemas de saúde mental**.\n\nA pergunta: o fato chama a atenção para a relação entre o esporte e o quê?",
        "Abuso sexual, trauma, lesão psicológica, saúde mental: tudo no texto mostra que o atleta não é só desempenho físico. O fato pede reflexão sobre a **dimensão emocional dos atletas**. Resposta **B**.",
        {"A": "As medalhas aparecem, mas o texto mostra que o desempenho não é tudo; o foco é o sofrimento da atleta.",
         "C": "O Comitê Olímpico dos EUA é acusado, mas é um dos atores do caso, não o tema da reflexão.",
         "D": "O FBI é investigado, mas o texto não propõe refletir sobre esporte e serviços de inteligência.",
         "E": "A federação também é acusada, mas, de novo, é parte do caso. O centro é a saúde emocional das atletas."},
        "Quando várias instituições aparecem num texto (FBI, federação, comitê), elas costumam ser **personagens**. O **tema** é o que liga todas: aqui, o sofrimento das atletas.",
        [rec("crono_toquio", "correta"), rec("toquio", "analise"), rec("desc41", "E", "Descomplica")],
        [cl(EF, PRAT, "o esporte", "Saúde mental e abuso no esporte de alto rendimento"),
         cl(EF, PRAT, "exercício físico e saúde", "Dimensão emocional e psicológica dos atletas")],
        "**Objetivo:** reconhecer a dimensão emocional como parte da prática esportiva.\n\n**O que facilita:** o texto fala explicitamente de saúde mental.\n\n**O que dificulta:** quase nada; as erradas pegam instituições citadas no caso.\n\n**Dados do INEP:** habilidade H10 de Linguagens; dificuldade facílima (nota equivalente 490).",
        "Discuta com a turma: que pressões sofrem atletas de alto rendimento? Que apoio deveriam receber? Relacione com a própria experiência dos alunos em provas e competições escolares.",
        "A saída de Simone Biles de provas em Tóquio por motivos de saúde mental, em 2021, levou o tema a ser debatido em vários esportes. Muitas confederações passaram a incluir psicólogos nas equipes.",
        recp("crono_toquio", "toquio"),
        fontes(41)),
    "42": mc(
        "O texto, de uma revista científica, afirma que o acesso às **práticas corporais e atividades físicas** é **desigual** no Brasil. As atividades **prazerosas e de lazer** se concentram nas **populações mais ricas**; já as atividades de **deslocamento** (ir a pé ou de bicicleta para o trabalho) são mais comuns na classe menos favorecida. Há \"uma **relação inversa e perversa** entre variáveis **socioeconômicas**\". A inatividade é maior entre mulheres, idosos, negros, pessoas de menor renda e quem vive sem locais públicos para a prática.\n\nA pergunta: qual o fator central que afeta a atividade física **no tempo de lazer**?",
        "O texto contrasta ricos (que têm atividade física de lazer) e pobres (que se exercitam por necessidade, no deslocamento). A ideia central é a **desigualdade socioeconômica**: renda, acesso a programas e a espaços públicos. Resposta **E**.",
        {"A": "Ser mulher aparece entre os grupos mais inativos, mas é um dos recortes. O texto organiza a explicação em torno das condições socioeconômicas.",
         "B": "O texto cita pessoas que **desconhecem** programas públicos, o que indica que eles existem. Não fala em inexistência de políticas.",
         "C": "Idade (60 anos ou mais) também é só um dos recortes citados.",
         "D": "Ser negro também aparece na lista, mas, de novo, o eixo central do texto é o socioeconômico."},
        "Quando o texto lista muitos grupos, procure a **frase-síntese** que explica todos (aqui: \"relação inversa e perversa entre variáveis socioeconômicas\").",
        [rec("sedentarismo", "correta"), rec("desc42", "analise", "Descomplica"), rec("pol42", "A", "Poliedro")],
        [cl(EF, PRAT, "possibilidades de vivência crítica e emancipada do lazer", "Desigualdade de acesso ao lazer ativo"),
         cl(EF, PRAT, "exercício físico e saúde", "Inatividade física e condições socioeconômicas")],
        "**Objetivo:** identificar o fator central de um fenômeno social descrito num texto científico.\n\n**O que facilita:** o primeiro parágrafo é todo sobre desigualdade social.\n\n**O que dificulta:** A, C e D trazem grupos de fato citados no texto.\n\n**Dados do INEP:** habilidade H10 de Linguagens; dificuldade facílima (nota equivalente 497).",
        "Peça que a turma mapeie os espaços públicos de lazer e esporte do bairro (praças, quadras, ciclovias) e compare com bairros de renda maior. Discuta o que o poder público poderia fazer.",
        "O Vigitel, pesquisa do Ministério da Saúde, acompanha anualmente a prática de atividade física da população adulta nas capitais. Os dados costumam mostrar mais atividade de lazer entre os mais escolarizados.",
        recp("sedentarismo"),
        fontes(42)),
    "43": mc(
        "O trecho é do discurso de **Rui Barbosa** na Academia Brasileira de Letras na despedida de **Machado de Assis** (1908). Rui diz que a morte \"não extingue: transforma; não aniquila: renova\". Lembra que Machado supôs \"morta e separada\" a esposa (Carolina), mas ela nunca lhe esteve tão presente. Os \"**catorze versos inimitáveis**\" que ele escreveu para ela eram \"**a aliança de ouro do teu segundo noivado, um anel de outras núpcias**\", e fala da \"**florescência e frutificação de tua alma**\".\n\nA pergunta: que característica desse discurso de homenagem aparece no trecho?",
        "Rui Barbosa fala da vida e da obra de Machado por meio de **metáforas**: o soneto à esposa é uma **aliança de ouro**, um **anel de outras núpcias**; a alma do escritor **floresce e frutifica**; a morte é uma **passagem**. São **metáforas relacionadas à trajetória pessoal e criadora do homenageado**. Resposta **A**.",
        {"B": "Há algum ritmo na prosa, mas o recurso que caracteriza o trecho são as imagens (metáforas), não efeitos de som.",
         "C": "As frases são longas e cheias de orações, típicas da oratória de Rui Barbosa. Nada de frases curtas e diretas.",
         "D": "As antíteses (\"não extingue: transforma\") são do próprio Rui, sobre a morte. Não são ideias tiradas da obra de Machado.",
         "E": "O tom não é de nostalgia: Rui fala de renascimento, renovação, glorificação."},
        "Metáfora = falar de uma coisa usando a imagem de outra. Procure no texto onde o autor chama algo de **outra coisa** (\"os versos eram a aliança de ouro\").",
        [rec("a_carolina", "correta"), rec("ruy", "analise"), rec("desc43", "D", "Descomplica")],
        [cl(LP, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Metáforas num discurso de homenagem"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Discurso fúnebre de Rui Barbosa a Machado de Assis")],
        "**Objetivo:** reconhecer recursos expressivos (metáforas) num gênero oratório.\n\n**O que facilita:** a imagem da \"aliança de ouro\" é bem visível.\n\n**O que dificulta:** a linguagem rebuscada; quem não sabe que os \"catorze versos\" são o soneto \"A Carolina\" tem mais dificuldade de entender as metáforas do casamento. D atrai pelas antíteses.\n\n**Dados do INEP:** habilidade H1 de Linguagens; dificuldade mediana (nota equivalente 598).",
        "Leia com a turma o soneto \"A Carolina\", de Machado de Assis, e depois o trecho de Rui Barbosa. Peça que identifiquem as expressões do discurso que retomam o soneto (\"morta e separada\", \"um mundo inteiro no recanto\").",
        "Rui Barbosa sucedeu Machado na presidência da Academia Brasileira de Letras. O soneto \"A Carolina\", escrito após a morte da esposa de Machado, é considerado por muitos críticos o seu melhor poema.",
        recp("a_carolina", "ruy"),
        fontes(43)),
    "44": mc(
        "A campanha do **Ministério da Saúde** pergunta: \"**Por que é tão importante amamentar?**\" e lista: o bebê recebe **anticorpos da mãe** contra diarreia e infecções respiratórias; diminui o risco de **asma, diabetes e obesidade**; é um ótimo exercício para o **desenvolvimento da face** e dos dentes do bebê; desenvolve a **fala** e a **respiração**. Ao lado, a foto de uma mãe amamentando.\n\nA pergunta: o que a campanha visa?",
        "A campanha responde à pergunta do título com uma **lista de vantagens** da amamentação para o bebê. Ela visa **divulgar um conjunto de benefícios** proporcionados pela amamentação. Resposta **A**.",
        {"B": "A campanha fala de **proteção** contra infecções (prevenção), não de tratamentos.",
         "C": "Amamentar em público não é mencionado.",
         "D": "O \"exercício\" citado é o que a **face do bebê** faz ao mamar, não exercícios para a mãe.",
         "E": "Os anticorpos passam **da mãe para o bebê**; a campanha não fala em aumento de anticorpos nas mães."},
        "Em campanhas com **pergunta no título**, a finalidade costuma ser responder a essa pergunta. Aqui: por que amamentar? Porque traz benefícios.",
        [rec("amamentacao", "correta"), rec("desc44", "D", "Descomplica"), rec("obj", "analise", "Curso Objetivo")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Campanha de saúde pública sobre amamentação"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Pergunta-título, lista de benefícios e imagem")],
        "**Objetivo:** identificar a finalidade de uma campanha publicitária de saúde.\n\n**O que facilita:** a pergunta do título e a lista de tópicos.\n\n**O que dificulta:** quase nada; as erradas distorcem detalhes da lista (exercício, anticorpos, infecções).\n\n**Dados do INEP:** habilidade H22 de Linguagens; dificuldade \"para não zerar\" (nota equivalente 388), a mais fácil da prova.",
        "Peça que a turma crie uma campanha no mesmo formato (pergunta + lista + imagem) sobre outro tema de saúde (vacinação, sono, hidratação). Discuta como escolher as informações mais convincentes.",
        "A OMS recomenda aleitamento materno exclusivo até os seis meses e complementado até os dois anos ou mais. O Agosto Dourado é o mês de incentivo à amamentação no Brasil.",
        recp("amamentacao"),
        fontes(44)),
    "45": mc(
        "A **carta aberta** da Sociedade Brasileira de Geriatria e Gerontologia (SBGG), de 2014, começa com \"**Prezados Cidadãos e Cidadãs**\". Diz que o envelhecimento é mundial e que o Brasil **não está preparado**: há deficiências e falta de integração em todos os níveis da saúde pública (atenção básica, especialistas, hospitais), ou seja, \"não há, na prática, uma rede de atenção à saúde do idoso\". A entidade manifesta preocupação e espera que governantes reflitam sobre investir na saúde. Fecha com \"**Dignidade à saúde do idoso!**\".\n\nA pergunta: qual o objetivo do texto?",
        "A carta é dirigida à **população** (\"Prezados Cidadãos e Cidadãs\", \"à população brasileira\") e descreve a **má qualidade** dos serviços de saúde para idosos. O objetivo é **chamar a atenção da população** para esse quadro. Resposta **E**.",
        {"A": "A carta não orienta idosos sobre cuidados pessoais com a saúde; critica os serviços públicos.",
         "B": "É a armadilha: governantes são citados, mas como quem deve **refletir** depois. A carta é endereçada aos cidadãos, e o tema é a qualidade dos serviços, não os cuidados que o idoso requer.",
         "C": "A SBGG assina a carta, mas não fala do próprio trabalho.",
         "D": "Não há menção a retrocesso na legislação. O problema apontado é a falta de estrutura no atendimento."},
        "Em cartas, olhe o **vocativo** (a quem se dirige) e o **título**. Aqui, \"Carta aberta à população brasileira\" e \"Prezados Cidadãos e Cidadãs\" mostram o destinatário principal.",
        [rec("carta_aberta", "correta"), rec("ass45", "B", "Plataforma Assaad"), rec("desc45", "analise", "Descomplica")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Carta aberta de entidade médica sobre a saúde do idoso"),
         cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Destinatário da carta aberta: a população")],
        "**Objetivo:** identificar o objetivo de uma carta aberta considerando o destinatário e o conteúdo.\n\n**O que facilita:** o vocativo e o título.\n\n**O que dificulta:** a menção aos governantes no fim puxa para B.\n\n**Dados do INEP:** habilidade H3 de Linguagens; dificuldade mediana (nota equivalente 573).",
        "Peça que a turma escreva uma carta aberta à comunidade escolar sobre um problema real da escola, prestando atenção ao vocativo, à descrição do problema e ao apelo final. Compare com outros gêneros de reivindicação (abaixo-assinado, petição on-line).",
        "O Brasil envelhece rapidamente: o Censo 2022 mostrou aumento expressivo da proporção de idosos na população. O tema do cuidado com os idosos aparece cada vez mais em debates sobre saúde pública e previdência.",
        recp("carta_aberta", "genero_textual"),
        fontes(45, ASS45)),
}

salvar(PROVA, F)

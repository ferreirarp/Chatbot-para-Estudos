#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_reaplicacao_D1_CD1"
POR, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
PRA = "Estudo das práticas corporais"
ARTE = "Produção e recepção de textos artísticos"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2023-ppl/dia-1-questao-{n}"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2023_PV_reaplicacao_PPL_D1_CD1.pdf"

for n in range(6, 16):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2023 PPL)", MEM.format(n=n), "comentario")
novo("ng6", "Questão 6 do ENEM 2023 PPL, com resolução (No Gabarito)", "https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-006", "comentario")
novo("gil", "Gilberto Gil", "https://pt.wikipedia.org/wiki/Gilberto_Gil", "wikipedia")
novo("jon_lord", "Jon Lord", "https://pt.wikipedia.org/wiki/Jon_Lord", "wikipedia")
novo("deep_purple", "Deep Purple", "https://pt.wikipedia.org/wiki/Deep_Purple", "wikipedia")
novo("sbernardo", "S. Bernardo (romance de Graciliano Ramos)", "https://pt.wikipedia.org/wiki/S._Bernardo_(romance)", "wikipedia")
novo("sbernardo_filme", "S. Bernardo (filme baseado no romance)", "https://pt.wikipedia.org/wiki/S._Bernardo_(filme)", "wikipedia")
novo("bras_cubas", "Memórias Póstumas de Brás Cubas", "https://pt.wikipedia.org/wiki/Mem%C3%B3rias_P%C3%B3stumas_de_Br%C3%A1s_Cubas", "wikipedia")
novo("machado", "Machado de Assis", "https://pt.wikipedia.org/wiki/Machado_de_Assis", "wikipedia")
novo("paradesporto", "Desporto para pessoas com deficiência", "https://pt.wikipedia.org/wiki/Desporto_para_pessoas_com_defici%C3%AAncia", "wikipedia")
novo("paralimpicos", "Desportos paralímpicos", "https://pt.wikipedia.org/wiki/Desportos_paral%C3%ADmpicos", "wikipedia")
novo("bumba", "Bumba meu boi", "https://pt.wikipedia.org/wiki/Bumba_meu_boi", "wikipedia")
novo("cavalo_marinho", "Cavalo-Marinho (folguedo com Mateus e Bastião)", "https://pt.wikipedia.org/wiki/Cavalo-Marinho_(folguedo)", "wikipedia")
novo("cplp", "Comunidade dos Países de Língua Portuguesa", "https://pt.wikipedia.org/wiki/Comunidade_dos_Pa%C3%ADses_de_L%C3%ADngua_Portuguesa", "wikipedia")
novo("lusofonia", "Lusofonia", "https://pt.wikipedia.org/wiki/Lusofonia", "wikipedia")
novo("obsolescencia", "Obsolescência", "https://pt.wikipedia.org/wiki/Obsolesc%C3%AAncia", "wikipedia")
novo("obs_programada", "Obsolescência programada", "https://pt.wikipedia.org/wiki/Obsolesc%C3%AAncia_programada", "wikipedia")

F = {
    "6": mc(
        "Letra de \"O fim da história\", de Gilberto Gil. O eu lírico não acredita que a História possa \"acabar\": basta ver que um povo **derruba um czar** e depois **derruba de novo quem pôs no lugar**. Ele compara a História a um livro que pode ser lido **de trás pra frente e de frente pra trás**: um capítulo se chama **\"Nunca Mais\"**, o seguinte **\"Nunca É Demais\"**, e assim por diante, \"tanto faz\".\n\nA pergunta: considerando o jogo de oposições, o que se infere sobre a narrativa histórica?",
        "As oposições se **alternam e se repetem**: derrubar / derrubar de novo; \"Nunca Mais\" / \"Nunca É Demais\" / \"Nunca Mais\"... Como o padrão volta sempre, tanto faz ler o livro num sentido ou no outro. A canção apresenta a História como uma sucessão de **ciclos**, e não como uma linha que chega a um fim. Resposta **C**.",
        {"A": "A imagem do livro lido \"de trás pra frente\" pode sugerir leituras diferentes, mas a canção diz o contrário: **tanto faz** o sentido, porque o padrão de alternância é o mesmo.",
         "B": "Não há relação de causa e efeito explicada; há repetição de movimentos opostos.",
         "D": "O exemplo do czar fala de \"um povo\", mas a canção trata da História em geral, não de fatos de um único grupo.",
         "E": "Os capítulos têm títulos **opostos** (\"Nunca Mais\" × \"Nunca É Demais\"); o que se repete é a alternância, não um mesmo tema."},
        "Quando o enunciado fala em **jogo de oposições**, liste os pares opostos do texto e veja o que acontece com eles: aqui, eles voltam sempre, em ciclo.",
        [rec("ng6", "correta", "No Gabarito"), rec("mem6", "analise", "Memorize Vestibular"), rec("gil", "enunciado")],
        [cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Canção de Gilberto Gil: a História como alternância cíclica"),
         cl(POR, LIT, GEN, "Jogo de oposições entre Nunca Mais e Nunca É Demais")],
        "**Objetivo:** inferir uma concepção de história a partir das oposições de uma letra de canção.\n\n**O que facilita:** o refrão repete os dois títulos em alternância.\n\n**O que dificulta:** o título \"O fim da história\" e a imagem do livro lido nos dois sentidos levam a A. Exige relacionar música, literatura e uma ideia de História.\n\n**Dados do INEP:** habilidade H23 (inferir os objetivos do produtor do texto pela análise dos procedimentos argumentativos); dificuldade mediana (cerca de 597 pontos). Segundo dados divulgados pela Memorize e pelo No Gabarito, só cerca de 29% acertaram.",
        "Ouça a canção com a turma e peça exemplos históricos de \"derrubar quem pôs no lugar\" (Revolução Russa, golpes e redemocratizações no Brasil). Em parceria com História, discuta a diferença entre tempo **linear** e tempo **cíclico**.",
        "O título dialoga com a tese do \"fim da história\", muito debatida depois do fim da Guerra Fria. Gilberto Gil, autor da canção, tornou-se membro da Academia Brasileira de Letras em 2021.",
        recp("gil", "mem6"),
        ("https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-006", MEM.format(n=6), INEP)),
    "7": mc(
        "Texto sobre Jon Lord, tecladista e fundador do Deep Purple. Ele aprendeu os clássicos no piano, se apaixonou pelo rock, tocou jazz, rhythm'n'blues e rock. Em 1969 compôs um **Concerto para grupo e orquestra**, misturando a estrutura erudita com a \"eletricidade\" do rock. Em 2002, **aposentou-se da banda** para compor peças eruditas. Para ele, clássico e popular eram **aspectos de uma mesma coisa: a boa música**.\n\nA pergunta: o que tornou possível essa circulação entre rock e música erudita?",
        "O texto mostra um músico que **não via fronteiras** entre os gêneros e se abriu a todos eles ao longo da vida: clássico, jazz, rhythm'n'blues, rock e de volta ao erudito. Foi essa abertura que permitiu a mistura. Resposta **B**.",
        {"A": "O texto não fala de viagens nem de turnês como origem da mistura.",
         "C": "O Concerto para grupo e orquestra é de 1969, quando ele estava **na banda**. E quem se aposentou em 2002 foi ele, não a banda.",
         "D": "É o contrário: ele via o popular e o clássico como partes da mesma \"boa música\", sem considerar o popular limitado.",
         "E": "O texto não liga a mistura ao sucesso do Deep Purple; ela vem da formação e da curiosidade do músico desde a juventude."},
        "Em questões sobre artistas, procure a frase que resume a **visão de mundo** dele. Aqui: \"clássico e popular eram apenas aspectos de uma mesma entidade\".",
        [rec("mem7", "correta", "Memorize Vestibular"), rec("jon_lord", "enunciado"), rec("deep_purple", "C")],
        [cl(ART, ARTE, "Música", "Fusão entre rock e música erudita: Jon Lord e o Deep Purple"),
         cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Circulação entre gêneros musicais")],
        "**Objetivo:** reconhecer o valor das inter-relações entre manifestações artísticas diferentes.\n\n**O que facilita:** o texto explicita a visão do músico (\"a boa música\").\n\n**O que dificulta:** C mistura dados verdadeiros (aposentadoria, novas estéticas) com uma cronologia errada; exige atenção às datas.\n\n**Dados do INEP:** habilidade H14 (reconhecer o valor da diversidade artística e das inter-relações entre manifestações de vários grupos); dificuldade mediana (cerca de 589 pontos). Segundo dados divulgados pela Memorize, cerca de 38% acertaram.",
        "Toque um trecho de *Smoke on the Water* e um trecho do *Concerto for Group and Orchestra*. Peça que a turma identifique o que vem do rock (guitarra, bateria, volume) e o que vem do erudito (orquestra, movimentos). Depois, busquem exemplos brasileiros de mistura (orquestras que tocam funk ou rock).",
        "Concertos de orquestras sinfônicas com repertório de rock, pop e trilhas de games lotam teatros e atraem um público jovem para a música de concerto.",
        recp("jon_lord", "deep_purple", "mem7"),
        (MEM.format(n=7), INEP)),
    "8": mc(
        "Trecho de *São Bernardo*, de Graciliano Ramos. Quem fala é **Paulo Honório**, fazendeiro, em **primeira pessoa**. Ele diz que admite Deus como \"pagador celeste dos meus trabalhadores, mal remunerados cá na terra\" e o diabo como \"futuro carrasco do ladrão que me furtou uma vaca\": tem **\"um pouco de religião\"**, mas acha que ela é em parte dispensável **a um homem**. Em seguida: **\"Mas mulher sem religião é horrível\"**; \"mulher sem religião é capaz de tudo\". Ele desconfia da esposa, a quem chama de \"comunista, materialista\".\n\nA pergunta: o que o texto revela?",
        "O narrador é o **próprio personagem** (\"me\", \"meus\", \"sei lá\"): discurso em **primeira pessoa**. Sua religiosidade é **ambígua**: usa Deus e o diabo para resolver seus interesses (pagar os empregados, punir o ladrão) e acha a religião dispensável para ele. Mas tem uma **convicção** firme sobre a mulher: ela **precisa** ter religião, senão \"é capaz de tudo\". Resposta **D**.",
        {"A": "O narrador é personagem, mas ele **não defende** o livre-arbítrio feminino: condena a \"mulher sem religião\".",
         "B": "Não há narrador onisciente de fora da história: quem fala é o próprio Paulo Honório.",
         "C": "A narração não é em terceira pessoa; as marcas de primeira pessoa (\"me\", \"meus\") estão em todo o trecho.",
         "E": "O narrador é um proprietário que despreza o comunismo (\"Comunista, materialista. Bonito casamento!\"); ele não defende a divisão dos bens."},
        "Antes de olhar as alternativas, responda: **quem narra?** Procure pronomes e verbos em primeira pessoa. Isso já elimina B, C e E.",
        [rec("mem8", "correta", "Memorize Vestibular"), rec("sbernardo", "enunciado")],
        [cl(POR, LIT, GEN, "Narrador em primeira pessoa em São Bernardo: Paulo Honório"),
         cl(POR, LIT, "produção literária e processo social", "Romance de 30: patrão, empregados e relação conjugal")],
        "**Objetivo:** identificar o foco narrativo e a caracterização do narrador-personagem.\n\n**O que facilita:** as marcas de primeira pessoa eliminam três alternativas de saída.\n\n**O que dificulta:** A exige perceber que o narrador condena, e não defende, a liberdade religiosa da mulher.\n\n**Dados do INEP:** habilidade H16 (relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário); facílima (cerca de 492 pontos). Segundo dados divulgados pela Memorize, cerca de 69% acertaram.",
        "Peça que os alunos reescrevam o trecho em terceira pessoa (\"Paulo Honório não se preocupava...\") e comparem o efeito: o que se perde quando o leitor não ouve a voz do próprio personagem? Use o exercício para introduzir a ideia de narrador não confiável.",
        "*São Bernardo* foi adaptado para o cinema em 1972. Os temas do romance (a desconfiança sobre a mulher, o controle do marido) continuam presentes em debates atuais sobre violência psicológica nas relações.",
        recp("sbernardo", "sbernardo_filme", "mem8"),
        (MEM.format(n=8), INEP)),
    "9": mc(
        "Texto sobre o ensino de programação para crianças. Ele diz que a computação ajuda a desenvolver o raciocínio e que **a programação é feita com linguagens próprias, que funcionam como uma espécie de \"idioma\"** pelo qual o programador se comunica com a máquina. Além disso, o programador precisa de lógica: expressar **condições** como \"se acontecer A, faça B, a não ser que haja X...\", com palavras do tipo **\"se\", \"então\", \"senão\", \"ou\", \"até que\", \"enquanto\"**. E conclui que, para as crianças, isso é fácil, porque elas aprendem coisas novas com facilidade.\n\nA pergunta: em que característica da programação se apoia a defesa da proposta?",
        "O texto descreve a programação como algo **parecido com uma língua**: tem \"linguagens próprias\", funciona como um \"idioma\" e é organizada por conectivos (\"se\", \"então\", \"senão\"). E crianças são conhecidas por aprender línguas com facilidade. A defesa está ancorada na **semelhança da programação com o funcionamento das línguas**. Resposta **D**.",
        {"A": "O texto cita a \"curiosidade infantil\" como impulso, mas não liga a programação a brincadeiras ou jogos.",
         "B": "É o contrário: o texto diz que programar **exige** raciocínio lógico.",
         "C": "A presença da **tecnologia** no cotidiano aparece no início, mas como motivo geral. A caracterização da **programação** em si é a de uma linguagem com regras, e é nela que o argumento se apoia.",
         "E": "Resolver problemas é citado como benefício da computação, mas inovação não é a característica usada para descrever a programação."},
        "Atenção ao que o enunciado pede: não o **motivo** para ensinar programação, mas a **caracterização** da programação. Procure as palavras que descrevem o que ela é: \"linguagens\", \"idioma\", \"se\", \"então\".",
        [rec("mem9", "correta", "Memorize Vestibular")],
        [cl(POR, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Ensino de programação na infância"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Analogia entre linguagem de programação e idioma")],
        "**Objetivo:** identificar a base de uma argumentação (a analogia programação-idioma).\n\n**O que facilita:** as aspas em \"idioma\" e a lista de conectivos.\n\n**O que dificulta:** C se apoia numa frase verdadeira do texto (tecnologia no cotidiano), e o candidato precisa distinguir o motivo da proposta da caracterização da programação.\n\n**Dados do INEP:** habilidade H29 (identificar, pela análise de suas linguagens, as tecnologias da comunicação e informação); nível \"impossível\" na escala divulgada (cerca de 782 pontos). Segundo dados divulgados pela Memorize, só cerca de 14% acertaram.",
        "Escreva no quadro um \"algoritmo\" em português para atravessar a rua (\"se o sinal estiver vermelho, espere; senão...\"). Peça que os alunos identifiquem os conectivos e comparem com uma linguagem de programação simples. A analogia do texto fica concreta.",
        "A Política Nacional de Educação Digital (Lei nº 14.533/2023) incluiu a computação e o pensamento computacional entre os objetivos da educação básica no Brasil.",
        recp("mem9"),
        (MEM.format(n=9), INEP)),
    "10": mc(
        "Trecho do \"Ao leitor\", que abre *Memórias póstumas de Brás Cubas*, de Machado de Assis. Quem fala é **Brás Cubas, um defunto**. Ele compara seu livro ao de Stendhal, que teria escrito para cem leitores, e diz que o dele talvez não tenha nem cinquenta, nem vinte... \"Dez? **Talvez cinco**.\" Diz que escreveu \"com a **pena da galhofa** e a **tinta da melancolia**\" e que o livro não vai agradar nem aos leitores sérios nem aos frívolos.\n\nA pergunta: para que o autor usa o narrador-defunto?",
        "O narrador **conversa diretamente com o leitor**, interrompe o relato para comentar o próprio livro e faz isso com ironia (\"Dez? Talvez cinco\") e provocação (os leitores \"graves\" e os \"frívolos\" não vão gostar). Como já está morto, ele pode falar com total liberdade. O narrador-defunto serve para **fazer intromissões na narrativa e dialogar com o leitor em tom sarcástico e provocativo**. Resposta **E**.",
        {"A": "Machado escreveu vários romances (*Dom Casmurro*, *Quincas Borba*...). E o trecho não desqualifica o gênero; brinca com as expectativas do leitor.",
         "B": "O trecho não discute se os fatos são verossímeis; discute como o livro será recebido.",
         "C": "A narração é em **primeira pessoa** (\"eu, Brás Cubas\"), não em terceira pessoa distanciada.",
         "D": "Brás Cubas junta a melancolia **com** a galhofa (o humor); não as separa. E o livro foge justamente do \"romance usual\"."},
        "Em Machado, sempre que o narrador fala \"leitor\", pense em **intromissão** e **ironia**. Desconfie de alternativas que falam em \"terceira pessoa\" ou \"tom sóbrio\".",
        [rec("mem10", "correta", "Memorize Vestibular"), rec("bras_cubas", "enunciado"), rec("machado", "A")],
        [cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Narrador-defunto e intromissões dirigidas ao leitor"),
         cl(POR, LIT, GEN, "Realismo machadiano: ironia e metalinguagem")],
        "**Objetivo:** reconhecer a função do narrador-defunto e o diálogo irônico com o leitor.\n\n**O que facilita:** o fragmento é muito conhecido e as marcas de ironia são claras.\n\n**O que dificulta:** D usa uma expressão do próprio texto (\"tinta da melancolia\") com sentido trocado; C troca o foco narrativo.\n\n**Dados do INEP:** habilidade H15 (relacionar o texto literário ao momento de sua produção); difícil (cerca de 631 pontos). Segundo dados divulgados pela Memorize, cerca de 34% acertaram.",
        "Peça que os alunos escrevam um \"Ao leitor\" para um livro imaginário da própria vida, no estilo de Brás Cubas: prevendo poucos leitores, brincando com quem vai gostar ou não. A atividade mostra como a ironia aproxima o narrador do leitor.",
        "As obras de Machado de Assis estão em domínio público e podem ser lidas gratuitamente em portais como o Domínio Público, de onde o enunciado retirou o texto.",
        recp("bras_cubas", "machado", "mem10"),
        (MEM.format(n=10), INEP)),
    "11": mc(
        "Texto de Marcia Tiburi. Ela diz que a **solidão nas cidades grandes** é mais um problema **sociocultural** do que uma escolha individual. A casa virou a \"caverna moderna\" para onde se foge. A solidão expressa a tentativa de preservar a intimidade num mundo em que as relações viraram \"mercadorias baratas\". E conclui que a sociedade trata a solidão como um mal-estar quando não consegue ver **\"a miséria da vez: o fetiche da hiperconectividade, que ilude que não somos sozinhos\"**.\n\nA pergunta: por que o texto é um artigo de opinião?",
        "O artigo de opinião é o gênero em que o autor **defende um ponto de vista**. Tiburi não só descreve a solidão: ela **interpreta** e **critica**, dizendo que o mal-estar tem a ver com a hiperconectividade, que dá a ilusão de que não estamos sós. É a expressão de um ponto de vista sobre a origem do mal-estar. Resposta **D**.",
        {"A": "O texto não propõe solução; analisa e critica.",
         "B": "A palavra \"epidemia\" não aparece, e a solidão não é comparada a doenças.",
         "C": "A \"caverna\" é uma metáfora para a casa de cada um; o texto não usa o homem das cavernas como padrão de comparação.",
         "E": "A \"sociedade da antipolítica\" é criticada, mas o texto não fala de \"antipolíticos\" que destroem a intimidade; é a solidão que tenta preservar a subjetividade."},
        "Para reconhecer artigo de opinião, procure **avaliações** do autor (\"miséria da vez\", \"fetiche\", \"ilude\"). Elas mostram que há uma tese, não só informação.",
        [rec("mem11", "correta", "Memorize Vestibular")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Artigo de opinião sobre solidão e hiperconectividade"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Tese: a hiperconectividade ilude contra a solidão")],
        "**Objetivo:** relacionar o gênero artigo de opinião à presença de um ponto de vista defendido.\n\n**O que facilita:** o enunciado já informa o gênero; basta achar a justificativa.\n\n**O que dificulta:** o texto é filosófico e denso; C e E distorcem metáforas e expressões do próprio texto.\n\n**Dados do INEP:** habilidade H3 (relacionar informações dos sistemas de comunicação considerando sua função social); dificuldade mediana (cerca de 559 pontos). Segundo dados divulgados pela Memorize, cerca de 50% acertaram.",
        "Divida a turma: um grupo escreve uma notícia sobre solidão nas cidades (só fatos), outro um artigo de opinião (com tese). Compare os textos e marque as palavras que revelam opinião.",
        "A Lei nº 15.100/2025 restringiu o uso de celulares nas escolas brasileiras. O debate sobre hiperconectividade e saúde mental dos jovens ganhou espaço nas escolas e na imprensa.",
        recp("mem11"),
        (MEM.format(n=11), INEP)),
    "12": mc(
        "Texto científico sobre o **esporte adaptado** (paradesporto). Ele é definido como prática que dá às pessoas com deficiência **\"o alcance de novos horizontes e perspectivas de vida por meio de vivências motoras, psicológicas e sociais diversificadas\"**. Pode haver **modificações nas regras** ou na forma de jogar. O esporte é **dividido por grupos de deficiência**, com histórias e organizações próprias. Há modalidades adaptadas e outras criadas só para pessoas com deficiência.\n\nA pergunta: de acordo com o texto, o que caracteriza essas práticas?",
        "A primeira frase dá a definição: o paradesporto **amplia perspectivas de vida** ao envolver dimensões **motoras, psicológicas e sociais**, ou seja, o desenvolvimento **integral** da pessoa. Resposta **B**.",
        {"A": "O texto fala em modificações das regras **da modalidade**, para que pessoas com deficiência possam praticar, e não em regras que mudam conforme o desempenho dos atletas.",
         "C": "Competição existe, mas o texto não diz que o foco é estimular a competitividade.",
         "D": "Público e apoio financeiro não são mencionados.",
         "E": "É o contrário: o texto diz que o esporte é **dividido por grupos** de deficiência, com organização própria."},
        "Em texto informativo, a **definição** costuma estar na primeira frase. Compare cada alternativa com o que o texto diz literalmente; desconfie de palavras novas (\"desempenho\", \"público\").",
        [rec("mem12", "correta", "Memorize Vestibular"), rec("paradesporto", "enunciado"), rec("paralimpicos", "E")],
        [cl(EF, PRA, "o esporte", "Esporte adaptado (paradesporto) e desenvolvimento integral"),
         cl(EF, PRA, "práticas corporais e autonomia", "Ampliação de perspectivas de vida para pessoas com deficiência")],
        "**Objetivo:** reconhecer a caracterização do esporte adaptado como meio de interação e desenvolvimento.\n\n**O que facilita:** a definição está na primeira frase.\n\n**O que dificulta:** A distorce uma informação verdadeira (as regras são modificadas) acrescentando \"em função do desempenho\"; E inverte outra.\n\n**Dados do INEP:** habilidade H11 (reconhecer a linguagem corporal como meio de interação social, considerando limites de desempenho e alternativas de adaptação); dificílima (cerca de 675 pontos). Segundo dados divulgados pela Memorize, só cerca de 27% acertaram.",
        "Organize uma aula prática de golbol ou de vôlei sentado. Depois, peça que os alunos listem o que mudou nas regras e o que eles sentiram (dimensões motora, psicológica e social), ligando a vivência ao texto.",
        "O Brasil teve nos Jogos Paralímpicos de Paris 2024 um dos melhores desempenhos de sua história, o que aumentou a visibilidade de modalidades como bocha, golbol e futebol de cegos.",
        recp("paradesporto", "paralimpicos", "mem12"),
        (MEM.format(n=12), INEP)),
    "13": mc(
        "Letra de \"Leão do Norte\", de Lenine e Paulo César Pinheiro. O eu lírico se identifica com Pernambuco por meio de várias manifestações culturais: **Mateus e Bastião do boi-bumbá**, o boneco do Mestre Vitalino, a ciranda de Itamaracá, o frevo de Capiba, o maracatu, um auto de Ariano Suassuna, Luiz Gonzaga, o mangue...\n\nA pergunta: qual trecho mostra uma das **danças**?",
        "**Mateus e Bastião** são personagens do **boi-bumbá** (bumba meu boi) e de folguedos parecidos, como o cavalo-marinho. Esses folguedos são festas populares encenadas com **música e dança**. Por isso o trecho com \"boi-bumbá\" mostra uma dança. Resposta **E**.",
        {"A": "\"Mameluco\" se refere à mistura de origens (indígena e europeia) e Casa Forte é um bairro do Recife. Não há dança.",
         "B": "\"Leão do Norte\" é um apelido de Pernambuco. O verso fala de identidade, não de dança.",
         "C": "Luiz Gonzaga é um músico e \"mangue\" remete ao movimento musical manguebeat. O trecho fala de música e de um movimento cultural, não nomeia uma dança.",
         "D": "Um auto de Ariano Suassuna é uma peça de **teatro**, e a Feira de Caruaru é um lugar."},
        "Separe as referências da canção por linguagem: **dança** (boi-bumbá, ciranda, frevo, maracatu), **música** (Luiz Gonzaga, Orquestra Armorial), **teatro** (auto), **artes visuais** (Mestre Vitalino), **literatura** (João Cabral). Depois procure o trecho que tem uma dança.",
        [rec("mem13", "correta", "Memorize Vestibular"), rec("bumba", "correta"), rec("cavalo_marinho", "dica")],
        [cl(ART, ARTE, "Dança", "Boi-bumbá e outros folguedos pernambucanos na canção Leão do Norte"),
         cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Diversidade cultural de Pernambuco em letra de canção")],
        "**Objetivo:** reconhecer uma manifestação de dança entre várias referências culturais.\n\n**O que facilita:** boi-bumbá é um folguedo muito conhecido.\n\n**O que dificulta:** quem não conhece as referências pode confundir ciranda/frevo (que não estão nas alternativas) com outros versos; C (Luiz Gonzaga, mangue) pode parecer ligado à dança.\n\n**Dados do INEP:** habilidade H9 (reconhecer as manifestações corporais de movimento como originárias de necessidades de um grupo social); facílima (cerca de 495 pontos). Segundo dados divulgados pela Memorize, cerca de 64% acertaram.",
        "Divida a letra entre grupos e peça que cada um pesquise uma referência (quem é Capiba, o que é maracatu, quem foi Mestre Vitalino) e a classifique por linguagem artística. Monte um mural \"Pernambuco em uma canção\".",
        "O frevo foi reconhecido pela UNESCO como Patrimônio Cultural Imaterial da Humanidade em 2012, e o bumba meu boi do Maranhão, em 2019. Os folguedos citados na canção continuam vivos nas festas juninas e no carnaval.",
        recp("bumba", "cavalo_marinho", "mem13"),
        (MEM.format(n=13), INEP)),
    "14": mc(
        "Trecho de José Eduardo Agualusa. Ele diz que hoje é quase consenso que **a língua portuguesa pertence a todos os seus falantes**; só \"meia dúzia de ultranacionalistas portugueses\" acha que é dona exclusiva do idioma. **\"Aliás\"**, ao contrário da Commonwealth e da francofonia, a irmandade da língua portuguesa **não tem um único centro**, e essa é uma das suas maiores virtudes.\n\nA pergunta: que ideia o termo \"Aliás\" constrói para o segundo enunciado?",
        "\"Aliás\" introduz uma informação **a mais** que **reforça** o que foi dito: se a língua é de todos, um fato que comprova isso é que a comunidade lusófona **não tem centro dominante**. É o **acréscimo de um fato comprobatório**. Resposta **C**.",
        {"A": "O texto não discute de onde veio a língua portuguesa; discute a quem ela pertence hoje.",
         "B": "As condições sociais dos falantes não são comparadas.",
         "D": "Não há comparação entre o português do Brasil e o de Portugal; a Commonwealth e a francofonia é que aparecem como contraste.",
         "E": "A Commonwealth e a francofonia são citadas para mostrar uma **diferença de organização** (elas têm um centro), não para dizer que o português é mais relevante que o inglês ou o francês."},
        "\"Aliás\" quase sempre significa \"além disso, e isso confirma...\". Teste trocando por **\"além disso\"**: se o sentido se mantém, é acréscimo.",
        [rec("mem14", "correta", "Memorize Vestibular"), rec("cplp", "enunciado"), rec("lusofonia", "E")],
        [cl(POR, "Estudo dos aspectos linguísticos da língua portuguesa", "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto", "Aliás como conector de acréscimo argumentativo"),
         cl(POR, "Estudo dos aspectos linguísticos em diferentes textos", "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)", "Fato comprobatório que reforça a tese da língua sem dono")],
        "**Objetivo:** identificar a relação argumentativa estabelecida por um conector.\n\n**O que facilita:** o texto é curto e a substituição por \"além disso\" funciona.\n\n**O que dificulta:** E se apoia na menção a outras línguas e pode atrair quem lê a comparação como hierarquia.\n\n**Dados do INEP:** habilidade H18 (identificar elementos que concorrem para a progressão temática e a organização de textos); fácil (cerca de 508 pontos). Segundo dados divulgados pela Memorize, cerca de 58% acertaram.",
        "Dê frases para os alunos completarem depois de \"aliás\", \"além disso\", \"inclusive\" e \"mas\". Discuta quais conectores somam argumentos e quais criam oposição.",
        "Desde 2019, o 5 de maio é celebrado pela UNESCO como Dia Mundial da Língua Portuguesa. Agualusa, autor do texto, é um escritor angolano, o que reforça a ideia de que a língua não tem um único centro.",
        recp("cplp", "lusofonia", "mem14"),
        (MEM.format(n=14), INEP)),
    "15": mc(
        "Dois textos sobre **obsolescência** (as coisas ficarem ultrapassadas).\n\n**Texto I:** as coisas ficam obsoletas cada vez mais rápido; a internet levou só 7 anos para chegar a 25% da população dos EUA, contra 46 da eletricidade. A saída é **sair da zona de conforto**, perder o medo do novo e **\"deixar-se dominar pelo entusiasmo, pela curiosidade\"**.\n\n**Texto II:** uma cronista lembra a máquina de escrever, o xerox, as apostilas. Tudo some rápido. Mas conclui: **\"Isso torna a vida fascinante. A realidade é deliciosamente instável\"**.\n\nA pergunta: o que os dois textos têm em comum?",
        "Os dois reconhecem que tudo muda muito rápido, mas **nenhum lamenta**: o Texto I pede entusiasmo diante do novo; o Texto II acha a instabilidade \"deliciosa\" e \"fascinante\". O ponto comum é a **perspectiva otimista diante da impermanência**. Resposta **E**.",
        {"A": "O Texto II tem lembranças (\"eu sou do tempo da máquina de escrever\"), mas diz que isso \"não assusta mais\"; e o Texto I não tem nostalgia nenhuma.",
         "B": "Os dois **descrevem** a velocidade das inovações, mas nenhum a critica.",
         "C": "Ninguém fala em se sentir inútil; o Texto II diz que a mudança torna a vida fascinante.",
         "D": "É o contrário: os dois são favoráveis a se adaptar às mudanças."},
        "Em questões de **dois textos**, a alternativa certa tem que valer para os **dois**. Leia com atenção o **final** de cada um: é ali que os autores mostram sua posição.",
        [rec("mem15", "correta", "Memorize Vestibular"), rec("obsolescencia", "enunciado"), rec("obs_programada", "B")],
        [cl(POR, "Funções da linguagem e comunicação (complemento)", "Intertextualidade", "Dois textos sobre obsolescência com a mesma visão otimista"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Ponto de vista diante da impermanência tecnológica")],
        "**Objetivo:** comparar dois textos de gêneros diferentes quanto ao posicionamento sobre o mesmo tema.\n\n**O que facilita:** as conclusões dos dois textos são explicitamente positivas.\n\n**O que dificulta:** o tema \"obsolescência\" costuma vir associado a crítica (consumismo, lixo eletrônico), o que leva a B; as lembranças do Texto II levam a A.\n\n**Dados do INEP:** habilidade H22 (relacionar, em diferentes textos, opiniões, temas e recursos linguísticos); dificuldade mediana (cerca de 601 pontos). Segundo dados divulgados pela Memorize, cerca de 37% acertaram.",
        "Peça que os alunos tragam (ou fotografem) objetos que os avós usavam e que hoje são obsoletos. Depois, escrevam dois parágrafos sobre o mesmo objeto: um otimista e um crítico. Compare com os textos da questão.",
        "O lado crítico da obsolescência aparece no debate sobre lixo eletrônico e \"direito ao reparo\", com regras aprovadas na União Europeia para obrigar fabricantes a facilitar o conserto de aparelhos.",
        recp("obsolescencia", "obs_programada", "mem15"),
        (MEM.format(n=15), INEP)),
}

salvar(PROVA, F)

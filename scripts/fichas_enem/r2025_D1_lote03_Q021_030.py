#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 21 a 30."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D1_CD1"
POR, EF, ART = "Língua Portuguesa", "Educação Física", "Artes"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
LIT = "Estudo do texto literário"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
PRAT = "Estudo das práticas corporais"
PRTA = "Produção e recepção de textos artísticos"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
ASS = "https://plataformaassaad.com.br/questao-{n:02d}-caderno-azul-enem-2025-dia-1/"
TM = "https://www.todamateria.com.br/prova-de-linguagens-e-ciencias-humanas-enem-2025-com-gabarito-explicado/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2025/1dia/enem2025_1dia.pdf"
AT = "https://aprovatotal.com.br/?p={p}"

for n in (21, 23, 24, 25, 26, 29):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (caderno azul)", ASS.format(n=n), "comentario")
for n, p in ((22, 60731), (27, 60728), (28, 60729), (30, 60720)):
    novo(f"at{n}", f"Resolução da questão {n} (prova azul; numeração da prova amarela no título)", AT.format(p=p), "comentario")
novo("tm_d1", "Prova de Linguagens e Ciências Humanas do ENEM 2025 com gabarito explicado (Toda Matéria)", TM, "comentario")
novo("obj_d1", "Resolução comentada do 1º dia do ENEM 2025 (Curso Objetivo, PDF)", OBJ, "comentario")
novo("tnh1_ilha", "Questão do ENEM destacou a cultura da Ilha do Ferro, em Alagoas (TNH1)", "https://www.tnh1.com.br/noticia/nid/colunista-do-tnh1-no-enem-questao-destacou-a-cultura-da-ilha-do-ferro-em-alagoas/", "artigo")
novo("jabuti", "Lista de ganhadores do Prêmio Jabuti (inclui Contos negreiros)", "https://pt.wikipedia.org/wiki/Lista_de_ganhadores_do_Pr%C3%AAmio_Jabuti", "wikipedia")
novo("tiradentes_esq", "Tiradentes Esquartejado (inclui a obra de Adriana Varejão sobre o quadro)", "https://pt.wikipedia.org/wiki/Tiradentes_Esquartejado", "wikipedia")
novo("vicente", "Vicente de Carvalho", "https://pt.wikipedia.org/wiki/Vicente_de_Carvalho", "wikipedia")
novo("parnasianismo", "Parnasianismo", "https://pt.wikipedia.org/wiki/Parnasiana", "wikipedia")
novo("oiampis", "Wajãpi (Oiampis)", "https://pt.wikipedia.org/wiki/Oiampis", "wikipedia")
novo("grafismos", "Grafismos indígenas", "https://pt.wikipedia.org/wiki/Grafismos_ind%C3%ADgenas", "wikipedia")
novo("var_diatopica", "Variação diatópica", "https://pt.wikipedia.org/wiki/Varia%C3%A7%C3%A3o_diat%C3%B3pica", "wikipedia")
novo("var_ling", "Variação linguística", "https://pt.wikipedia.org/wiki/Varia%C3%A7%C3%A3o_lingu%C3%ADstica", "wikipedia")
novo("alib", "Projeto Atlas Linguístico do Brasil", "https://pt.wikipedia.org/wiki/Projeto_Atlas_Lingu%C3%ADstico_do_Brasil", "wikipedia")
novo("valongo", "O Crime do Cais do Valongo (romance de Eliana Alves Cruz)", "https://pt.wikipedia.org/wiki/O_Crime_do_Cais_do_Valongo", "wikipedia")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {nivel} (nota equivalente {nota}).{extra}"


F = {
    "21": mc(
        "O trecho é de um conto do livro **Contos negreiros**, de Marcelino Freire. O narrador é um jovem que conversa com a mãe e repete, parágrafo após parágrafo, \"**O meu medo é...**\": tirar zero na faculdade, não arranjar emprego nem de faxineiro ou porteiro, ouvir que \"o governo já fez o que pôde\", e, mesmo com diploma, ser olhado \"de cara feia\" pelo policial e acabar preso. Não há pontuação: as frases correm como um desabafo. Cada parágrafo termina com \"hein mãe não sei\".\n\nA pergunta: o que expressa a repetição dos medos?",
        "Os medos vão crescendo: da escola ao emprego, do emprego à polícia e à prisão. Eles não falam só de nota ou de profissão; falam de um jovem que sabe que, pela **posição social** (e, no contexto do livro, pela cor da pele), as portas se fecham mesmo quando ele se esforça. São **incertezas centradas em sua condição social**. Resposta **C**.",
        {"A": "O futuro que preocupa é o **dele**, não o da família.",
         "B": "O fracasso escolar é só o primeiro medo; o texto vai muito além (emprego, polícia, prisão). E ele nem fracassou ainda: tem medo de fracassar.",
         "D": "A formação aparece, mas o último parágrafo mostra que nem o diploma o protege. O problema é social, não de escolha profissional.",
         "E": "O governo é citado de passagem; as políticas assistenciais não são o centro dos medos."},
        "Quando um texto repete uma estrutura, olhe a **progressão**: o último item costuma ser o mais grave e revela o verdadeiro tema.",
        [rec("ass21", "analise", "Plataforma Assaad"), rec("jabuti", "enunciado"), rec("tm_d1", "B", "Toda Matéria")],
        [cl(POR, LIT, "produção literária e processo social", "Contos negreiros: medo, desigualdade e racismo na voz de um jovem"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Repetição e ausência de pontuação como fluxo de consciência")],
        "**Objetivo:** interpretar o efeito da repetição num texto literário contemporâneo (H17, ligada à relação entre texto literário e contexto social).\n\n**O que facilita:** a escalada dos medos é clara.\n\n**O que dificulta:** B e D descrevem bem o **primeiro** parágrafo, e quem para ali erra.\n\n" + inep("H17", "mediana", 587),
        "Leia o conto em voz alta, sem pausas, como o texto pede. Depois discuta: o que o \"policial de cara feia\" tem a ver com a cor da pele, considerando o título do livro?",
        "Dados de órgãos públicos mostram que jovens negros são a maioria entre as vítimas de violência letal e da população presa no Brasil. O conto, de 2005, segue atual.",
        recp("ass21", "jabuti"),
        (ASS.format(n=21), TM, OBJ)),
    "22": mc(
        "O Texto I fala da **Ilha do Ferro**, povoado de Alagoas, às margens do Rio São Francisco, onde dezenas de artistas populares trabalham com **entalhe em madeira**. Onde outras pessoas veem só troncos e galhos retorcidos, eles enxergam bancos, bonecos, pássaros e bailarinas. O Texto II mostra uma dessas peças: um **bailarino feito de gravetos**.\n\nA pergunta: de onde vem a originalidade desse trabalho?",
        "O artista olha um galho torto e vê nele outra coisa: um bailarino, um pássaro, um banco. A madeira deixa de ser um pedaço de árvore e ganha **novo sentido e nova função**. É a **ressignificação da matéria-prima**. Resposta **B**.",
        {"A": "O texto não fala de reciclagem nem de impacto ambiental; o foco é o **olhar** do artista.",
         "C": "Não há cópia de modelos famosos; as formas nascem do próprio galho.",
         "D": "O bailarino não representa uma dança da comunidade.",
         "E": "É trabalho artesanal, peça por peça, não produção em série."},
        "A fala do artista no texto (\"na décima vez, você consegue enxergar alguma forma\") é a chave. Procure a alternativa que traduz essa ideia de **ver algo novo no material**.",
        [rec("tnh1_ilha", "enunciado"), rec("at22", "correta", "Aprova Total"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(ART, PRTA, "Artes Visuais", "Entalhe em madeira da Ilha do Ferro (AL)"),
         cl(ART, PRTA, "Conteúdos estruturantes das linguagens artísticas", "Ressignificação de material na arte popular")],
        "**Objetivo:** reconhecer o que torna original uma produção de arte popular (H12, ligada ao valor das manifestações artísticas).\n\n**O que facilita:** a fala do artista explica o processo.\n\n**O que dificulta:** A atrai quem associa \"galhos\" a reaproveitamento ecológico.\n\n" + inep("H12", "fácil", 531),
        "Leve galhos, pedras ou sucata e peça que cada aluno encontre uma forma escondida e a destaque com o mínimo de intervenção. Depois compare com as peças da Ilha do Ferro.",
        "A Ilha do Ferro virou destino de turismo cultural, e a arte dos entalhadores circula em feiras e lojas de design. Isso gera renda, mas também debates sobre preço justo para os artesãos.",
        recp("tnh1_ilha"),
        (AT.format(p=60731), "https://www.tnh1.com.br/noticia/nid/colunista-do-tnh1-no-enem-questao-destacou-a-cultura-da-ilha-do-ferro-em-alagoas/", TM)),
    "23": mc(
        "O Texto I, da Pinacoteca de São Paulo, diz que as obras de **Adriana Varejão** discutem a história visual e as tradições artísticas europeias, usando **cortes, rachaduras, talhos e fissuras**. O Texto II mostra **Azulejaria em carne viva** (1999): uma parede de **azulejos azuis e brancos** (do tipo português, comum em igrejas e casarões coloniais) que se rasga e deixa aparecer, por dentro, uma massa de **carne vermelha**.\n\nA pergunta: a que remetem as suturas, cortes e ruínas nessa obra?",
        "O azulejo é um símbolo da presença **portuguesa** no Brasil. Por trás dessa superfície bonita e organizada, a artista mostra **carne viva**, ferida aberta. É uma forma de lembrar que a colonização foi feita com **violência** (contra povos indígenas e africanos escravizados) que a decoração escondia. Resposta **C**.",
        {"A": "A obra não mostra a cultura brasileira \"por cima\" da portuguesa; mostra o que estava **por baixo** do azulejo.",
         "B": "A obra não é realista; é uma pintura tridimensional, com volume e matéria.",
         "D": "Financiamento à arte não tem relação com a obra.",
         "E": "A ruína não é sobre descuido com prédios antigos; é uma metáfora da história."},
        "Em arte contemporânea, pergunte: **o que o material representa?** Azulejo português = colônia. Carne rasgada = violência. Junte os dois.",
        [rec("ass23", "analise", "Plataforma Assaad"), rec("tiradentes_esq", "dica"), rec("tm_d1", "E", "Toda Matéria")],
        [cl(ART, PRTA, "Artes Visuais", "Adriana Varejão: azulejo e carne como metáfora da colonização"),
         cl(ART, PRTA, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte contemporânea e memória da violência colonial")],
        "**Objetivo:** interpretar o sentido histórico de uma obra de arte contemporânea (H14, ligada à relação entre arte e contexto histórico).\n\n**O que facilita:** a imagem é forte e o contraste azulejo × carne é visível.\n\n**O que dificulta:** é preciso saber que o azulejo azul e branco remete a Portugal; sem isso, E (patrimônio arquitetônico) pode atrair.\n\n" + inep("H14", "mediana", 609),
        "Mostre fotos de igrejas e casarões com azulejos portugueses (Salvador, São Luís, Rio). Depois mostre a obra de Varejão e pergunte: o que essas paredes não contam?",
        "A discussão sobre como contar a história da escravidão em museus, monumentos e escolas está muito presente no Brasil e em outros países. A arte contemporânea tem participado desse debate.",
        recp("ass23", "tiradentes_esq"),
        (ASS.format(n=23), TM, OBJ)),
    "24": mc(
        "O cartaz é de uma campanha do **UNICEF** contra o racismo. Mostra duas crianças, uma indígena e uma negra, com frases sobre o **futuro** delas: \"Carlos Pataxicoré, aos 36 anos, médico e o futuro todo pela frente\"; \"Quézia Silva, aos 29 anos, advogada e o futuro todo pela frente\". Embaixo: \"**Em um mundo de diferenças, enxergue a igualdade**\". O texto diz que o Brasil tem 31 milhões de crianças negras e indígenas, que a maioria sofre discriminação e pede: \"contribua para uma infância sem racismo\".\n\nA pergunta: qual é o objetivo das frases que projetam a vida profissional das crianças?",
        "As frases mostram o que essas crianças **podem ser** se tiverem acesso a educação, saúde e desenvolvimento sem discriminação. É uma forma de **sensibilizar** quem lê: combater o racismo hoje traz **benefícios** concretos amanhã. Resposta **B**.",
        {"A": "A campanha pede participação, mas não arrecadação de dinheiro para o sustento dos povos.",
         "C": "As profissões não são uma orientação vocacional; são exemplos de futuro possível sem racismo.",
         "D": "A campanha fala de educação, saúde e desenvolvimento; não é só sobre educação infantil.",
         "E": "O UNICEF assina a campanha, mas o cartaz não elogia o trabalho de agências."},
        "Em campanhas, procure o **pedido final** (\"contribua para uma infância sem racismo\"). As imagens e frases servem a ele.",
        [rec("ass24", "correta", "Plataforma Assaad"), rec("tm_d1", "D", "Toda Matéria"), rec("obj_d1", "analise", "Curso Objetivo")],
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Campanha publicitária contra o racismo: projeção de futuro"),
         cl(POR, "Funções da linguagem e comunicação (complemento)", "Linguagem verbal e não verbal", "Fotografia e frase no cartaz social")],
        "**Objetivo:** identificar a estratégia argumentativa de uma campanha (H2, ligada à função de textos de diferentes gêneros).\n\n**O que facilita:** o pedido final é explícito.\n\n**O que dificulta:** C atrai quem fica só nas profissões citadas.\n\n" + inep("H2", "mediana", 568),
        "Peça que grupos criem um cartaz de campanha social usando a mesma estratégia (projetar o futuro). Discuta por que mostrar consequências positivas pode convencer mais do que só denunciar.",
        "Indicadores oficiais mostram que crianças negras e indígenas ainda têm menos acesso a saneamento, escola e saúde no Brasil. O dado de 31 milhões citado no cartaz é do próprio UNICEF.",
        recp("ass24"),
        (ASS.format(n=24), TM)),
    "25": mc(
        "O texto é uma crônica de **Ruy Castro** na *Folha de S.Paulo*. Ele diz que vai lembrar as palavras e expressões que \"nos infernizaram\" em 2023. Só que o próprio texto é **escrito com essas expressões**: \"novo normal\", \"zona de conforto\", \"ressignificar\", \"empatia\", \"lugar de fala\", \"fora da caixinha\", \"cringe\", \"resiliência\". No último parágrafo, ele explica: frases feitas \"entram por um ouvido e saem pelo outro\"; a boca fala sozinha.\n\nA pergunta: qual estratégia o autor usa para criticar essas expressões automáticas?",
        "O autor **usa exageradamente** as expressões que está criticando, uma atrás da outra, até que o texto fica quase sem sentido. O efeito é **cômico** e mostra, na prática, como essas frases são vazias. A crítica é feita **pelo humor**, usando o próprio objeto da crítica. Resposta **E**.",
        {"A": "O texto diz que as frases \"morrem e nascem outras\", mas isso aparece só no fim; não é a estratégia principal da crítica.",
         "B": "Há primeira pessoa, mas ela não é o que torna a crítica eficaz.",
         "C": "\"Simples assim\" é mais uma frase feita, uma piada final, não a estratégia do texto todo.",
         "D": "\"Você\" aparece uma vez; não é um texto de sedução do leitor."},
        "Quando um texto parece \"estranho\" de propósito, pergunte: **o autor está imitando o que critica?** Isso é ironia ou paródia.",
        [rec("ass25", "correta", "Plataforma Assaad"), rec("tm_d1", "A", "Toda Matéria"), rec("obj_d1", "analise", "Curso Objetivo")],
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica por meio do humor e da ironia"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Clichês e frases feitas do português contemporâneo")],
        "**Objetivo:** reconhecer a estratégia de humor e metalinguagem num texto opinativo (H24, ligada a recursos expressivos e efeitos de sentido).\n\n**O que facilita:** o leitor reconhece muitas expressões e percebe o exagero.\n\n**O que dificulta:** A é a armadilha principal, por usar uma ideia que de fato aparece no fim do texto.\n\n" + inep("H24", "mediana", 593),
        "Peça que os alunos listem as expressões \"da moda\" na escola hoje e escrevam um parágrafo usando todas, à maneira de Ruy Castro. Depois discutam: por que fica engraçado?",
        "Expressões de redes sociais e do mundo corporativo mudam rápido: algumas viram parte da língua, outras somem em poucos meses. O próprio Ruy Castro termina o texto dizendo que \"a língua é assim\".",
        recp("ass25"),
        (ASS.format(n=25), TM)),
    "26": mc(
        "O texto, da Revista Língua Portuguesa, mostra um doce de milho (creme amarelo com canela) e os **vários nomes** que ele recebe pelo Brasil: **curau** (MG, SP, MT, GO), **corá, piruruca, pururuca ou jimbelê** (MG), **canjiquinha** (RJ), **coral e papa de milho** (RJ, MG), **canjica de milho verde** (BA). O texto ainda diz que \"canjica\" e \"curau\" trocam de sentido entre o norte e o sul.\n\nA pergunta: o que o texto evidencia?",
        "É o **mesmo doce** com **nomes diferentes** em cada região. Isso é **variação linguística regional** (ou diatópica): o vocabulário muda de lugar para lugar. Resposta **B**.",
        {"A": "Não há nomes carinhosos ou afetivos; são nomes regionais.",
         "C": "Não há disputa sobre qual prato é melhor.",
         "D": "O texto fala de um **mesmo** doce (com uma pequena diferença de preparo); o foco são os nomes.",
         "E": "Paladar não é mencionado."},
        "Mesma coisa + nomes diferentes em lugares diferentes = **variação regional**. Lembre de mandioca/aipim/macaxeira.",
        [rec("var_diatopica", "correta"), rec("ass26", "analise", "Plataforma Assaad"), rec("alib", "dica")],
        [cl(POR, ASP, CTX, "Variação lexical regional: curau, canjica, pamonha"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Variação diatópica do léxico")],
        "**Objetivo:** reconhecer a variação linguística regional (H26).\n\n**O que facilita:** o mapa de nomes por estado.\n\n**O que dificulta:** praticamente nada. Pela escala do INEP, é uma questão \"para não zerar\", a mais fácil da prova.\n\n" + inep("H26", "\"para não zerar\"", 436),
        "Faça um levantamento na turma: como cada família chama tangerina, mandioca, pipa, sinal de trânsito? Monte um pequeno \"atlas linguístico\" da sala.",
        "O Projeto Atlas Linguístico do Brasil (ALiB) mapeia como se fala em cada região do país. É uma boa fonte para mostrar que variação não é erro.",
        recp("var_diatopica", "var_ling", "alib"),
        (ASS.format(n=26), TM)),
    "27": mc(
        "O texto pergunta se a diferença entre **briga** e **luta** é só ter juízes e medalhas. E responde: a briga **desumaniza** o outro e pode matar; na luta, o adversário é respeitado, e quem luta lida com agressividade, raiva, frustração e orgulho. Por isso, a luta é também **consigo mesmo**, \"num combate contra as próprias limitações\".\n\nA pergunta: que diferença entre briga e luta o texto aponta?",
        "A última frase resume: na luta, o combate é também **interno**, contra os próprios limites e o próprio orgulho. Isso é **superação pessoal**. Resposta **A**.",
        {"B": "É a briga que é violenta e desumaniza; a luta é apresentada como prática que humaniza.",
         "C": "Regras (juízes, medalhas) estão na **luta**, não na briga.",
         "D": "O texto destaca o desafio **interno** da luta, não só o externo.",
         "E": "O texto liga habilidades e desenvolvimento à **luta**."},
        "Em questões de comparação, monte uma tabelinha: o que o texto diz da **briga** × o que diz da **luta**. As alternativas erradas costumam trocar os lados.",
        [rec("at27", "correta", "Aprova Total"), rec("tm_d1", "D", "Toda Matéria"), rec("obj_d1", "analise", "Curso Objetivo")],
        [cl(EF, PRAT, "as lutas", "Diferença entre briga e luta"),
         cl(EF, PRAT, "práticas corporais e autonomia", "Luta como superação pessoal e autocontrole")],
        "**Objetivo:** distinguir luta (prática corporal) de briga (violência) (H9).\n\n**O que facilita:** o texto é curto e a conclusão está no fim.\n\n**O que dificulta:** quase nada; é uma das mais fáceis da prova pela escala do INEP.\n\n" + inep("H9", "facílima", 496),
        "Organize uma vivência de jogos de oposição (cabo de guerra, empurra-empurra com regras) e depois discuta: o que fez disso uma luta e não uma briga? Regras, respeito, cuidado com o colega.",
        "Projetos sociais com judô, jiu-jítsu e capoeira em comunidades usam justamente essa ideia: a luta como escola de autocontrole e respeito.",
        recp("at27"),
        (AT.format(p=60728), TM)),
    "28": mc(
        "O poema \"Pequenino morto\" é de **Vicente de Carvalho**. Um sino toca \"numa voz de choro\" enquanto uma criança é levada num \"caixão dourado, como em berço de ouro\". O eu lírico repete: \"**Pequenino, acorda!**\", \"Recupera o alento\", \"Foge da cobiça dessas fundas valas\" (as covas do cemitério, descritas como bocas famintas).\n\nA pergunta: o que intensifica o sentimento de luto?",
        "O eu lírico fala com a criança como se ela estivesse **dormindo** e pudesse acordar e fugir. É um pedido impossível: ele **se recusa a aceitar que a morte não tem volta**. Essa recusa, repetida em apelos (\"Pequenino, acorda!\"), torna a dor ainda maior. Resposta **B**.",
        {"A": "O cemitério aparece (ciprestes, valas), mas a descrição serve ao apelo; não é ela que intensifica o luto.",
         "C": "As reticências e exclamações dão ritmo, mas a pergunta pede o **sentido** que intensifica o luto.",
         "D": "Não há religiosidade como consolo; o sino é só o som do enterro.",
         "E": "O \"dormindo\" não cria atmosfera de sonho; é o desejo desesperado de que a criança só esteja dormindo."},
        "Repare nos **verbos no imperativo** (acorda, recupera, foge). Falar com alguém que morreu como se pudesse ouvir mostra **negação** da perda.",
        [rec("vicente", "enunciado"), rec("at28", "correta", "Aprova Total"), rec("parnasianismo", "dica"), rec("tm_d1", "E", "Toda Matéria")],
        [cl(POR, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Apóstrofe e imperativo: recusa da morte no poema"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Luto e lirismo em Vicente de Carvalho")],
        "**Objetivo:** reconhecer o recurso que intensifica o sentimento num poema (H16, ligada à leitura do texto literário).\n\n**O que facilita:** o refrão \"Pequenino, acorda!\".\n\n**O que dificulta:** A e C apontam elementos reais do poema, mas secundários.\n\n" + inep("H16", "mediana", 558),
        "Leia o poema em voz alta, enfatizando os apelos. Peça que os alunos identifiquem as fases do luto (negação, revolta...) e onde o poema se encaixa.",
        "A mortalidade infantil caiu muito no Brasil desde o início do século XX, época do poema, mas ainda é um indicador importante de desigualdade entre regiões.",
        recp("vicente", "parnasianismo"),
        (AT.format(p=60729), TM)),
    "29": mc(
        "O trecho é do romance **Água de barrela**, de Eliana Alves Cruz. O narrador fala da \"**corte do massapé**\" (massapé é o solo escuro e fértil das áreas de cana): enumera o que a terra produzia (vários tipos de cana, açúcar, melado, rapadura, aguardente, fumo, mandioca) e os lugares (sobrados, senzalas, casa de purgar). Compara essa sociedade a um reino, com reis, cortesãos e \"escravos, muitos escravos\". Diz que essa corte fazia de tudo para não deixar \"nenhum mísero grão\" sair do seu círculo, e que os nomes se repetiam de pai para filho.\n\nA pergunta: o que a enumeração da produção da terra mostra nesse contexto?",
        "A lista mostra **riqueza** enorme, mas o texto deixa claro de quem ela era: de poucas famílias, que a guardavam só para si e a passavam aos descendentes (\"farinhas todas num mesmo saco brasonado\"). Do outro lado, \"muitos escravos\" faziam o trabalho. A fartura **espelha a permanência dos privilégios de classe**. Resposta **A**.",
        {"B": "A lista é de produtos e lugares, não da população do campo.",
         "C": "A fartura não aparece como benefício para todos; ela fica com a elite.",
         "D": "O texto não defende o trabalho coletivo; critica a concentração.",
         "E": "O que passa de geração em geração são os **nomes e os privilégios**, não a valorização do trabalho."},
        "Uma enumeração sozinha descreve; **no contexto**, ela argumenta. Leia o parágrafo seguinte para saber o que a lista quer dizer.",
        [rec("ass29", "analise", "Plataforma Assaad"), rec("valongo", "dica"), rec("tm_d1", "C", "Toda Matéria")],
        [cl(POR, LIT, "produção literária e processo social", "Água de barrela: aristocracia açucareira e privilégios hereditários"),
         cl(POR, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Enumeração como crítica social")],
        "**Objetivo:** relacionar um recurso expressivo (enumeração) ao sentido crítico do texto (H17).\n\n**O que facilita:** a palavra \"escravos\" e a imagem do \"saco brasonado\".\n\n**O que dificulta:** C e E atraem quem lê a lista como elogio à produção.\n\n" + inep("H17", "difícil", 616),
        "Relacione o trecho com a aula de História sobre a economia açucareira colonial. Peça que os alunos expliquem a metáfora \"corte do massapé\".",
        "Eliana Alves Cruz já recebeu o Prêmio Jabuti e escreve obras que recontam a história do país a partir de personagens negros.",
        recp("ass29", "valongo"),
        (ASS.format(n=29), TM)),
    "30": mc(
        "O texto é um **verbete** sobre o **urucum** (em outras línguas, *uruku*, *rocou*; nome científico *Bixa orellana*), de um livro sobre medicinas indígenas. Ele explica o uso pelo povo **Wajãpi** (Amapá): Moju, \"dono da água\", e os donos das plantas cultivadas não suportam o cheiro de urucum; os seres agressores gostam do cheiro de sangue e suor, e o urucum os disfarça. Por isso os Wajãpi se pintam de vermelho para caçar, andar na floresta ou quando estão doentes.\n\nA pergunta: por que o verbete contribui para preservar o patrimônio linguístico?",
        "Um verbete comum definiria o urucum pela botânica. Este define a palavra **a partir da visão de mundo Wajãpi**: os \"donos\" (*jarã*), os espíritos, a proteção. Ele registra o **sentido que a palavra tem para um povo indígena**, preservando esse saber na língua. Resposta **B**.",
        {"A": "O texto não descreve um ritual medicinal específico; explica o uso cotidiano e o significado do urucum.",
         "C": "Os nomes do topo (uruku, urucum, rocou) aparecem, mas o verbete não é sobre equivalência entre línguas indígenas.",
         "D": "O texto **registra** saberes tradicionais; não os \"atualiza\".",
         "E": "Não há propriedades científicas; o nome científico aparece só no título."},
        "Pergunte: **de que ponto de vista** a palavra está sendo definida? Se é o de um povo indígena, a contribuição é preservar esse olhar.",
        [rec("oiampis", "enunciado"), rec("at30", "correta", "Aprova Total"), rec("grafismos", "dica"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(POR, ASP, CTX, "Verbete: definição na perspectiva indígena Wajãpi"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Verbete e patrimônio linguístico")],
        "**Objetivo:** reconhecer a contribuição de um verbete para o patrimônio linguístico (H20).\n\n**O que facilita:** as palavras *jarã*, *Moju* e *Mani'ojarã* mostram o ponto de vista indígena.\n\n**O que dificulta:** A e D parecem razoáveis e usam termos do texto (\"medicinas\", \"saberes\"). É uma das questões mais difíceis da prova pela escala do INEP.\n\n" + inep("H20", "dificílima", 686),
        "Compare a definição de urucum num dicionário comum com a do verbete. Peça que os alunos escrevam um verbete de uma planta da região do ponto de vista de alguém da família (avó, agricultor).",
        "A arte gráfica Kusiwa, dos Wajãpi, foi reconhecida como patrimônio imaterial pelo Brasil e pela UNESCO. As pinturas com urucum e jenipapo fazem parte dela.",
        recp("oiampis", "grafismos"),
        (AT.format(p=60720), TM)),
}

salvar(PROVA, F)

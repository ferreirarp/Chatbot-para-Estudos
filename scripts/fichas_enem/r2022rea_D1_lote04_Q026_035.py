#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 26 a 35."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D1_CD1"
POR = "Língua Portuguesa"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
AS = "https://plataformaassaad.com.br/"
CAT15 = AS + "category/questoes/enem-2022-ppl/page/15/"
GAB = "https://www.educamaisbrasil.com.br/educacao/enem/estao-disponiveis-os-gabaritos-do-enem-ppl-e-da-reaplicacao-2022"

# URLs que apareceram nas buscas desta sessão (Plataforma Assaad, caderno azul do PPL 2022, dia 1)
for n in (26, 27, 28, 29, 30, 31, 32, 33, 35):
    novo(f"as{n}", f"Questão {n} do caderno azul do ENEM 2022 PPL (dia 1), resolução comentada (Plataforma Assaad)",
         AS + f"questao-{n}-caderno-azul-do-enem-2022-ppl-dia-1/", "comentario")
novo("cat15", "Lista de resoluções do ENEM 2022 PPL, página 15 (Plataforma Assaad)", CAT15, "comentario")


def fx(n):
    return (AS + f"questao-{n}-caderno-azul-do-enem-2022-ppl-dia-1/", GAB)


F = {
    "26": mc(
        "Texto de divulgação científica **\"O lobo que não é mau\"**, sobre o lobo-guará. O guará não é um lobo de verdade; é onívoro, come muitas frutas (como a lobeira), **nunca atacou uma pessoa** em toda a história, mas é visto como \"maléfico\" porque, em áreas degradadas, ataca galinheiros. Por isso é morto por pessoas \"com baixo nível de consciência ecológica\", além de morrer atropelado. Conclusão: o guará precisa de nós.\n\nA pergunta: qual é a principal estratégia argumentativa?",
        "O título conversa com uma história infantil famosa, a do **Lobo Mau** de *Chapeuzinho Vermelho*. O texto usa essa imagem conhecida como contraponto e a desmonta com **dados concretos** (dieta de frutas, nenhum ataque registrado na história). É a **intertextualidade** confrontada com fatos. Resposta **C**.",
        {"A": "O texto nega que o guará seja lobo, mas não o pinta como \"delicado e afetuoso\"; ele usa informações científicas, não sedução.",
         "B": "A perseguição aparece, mas como **um** dos dados, e o texto não fala em fazendeiros com baixa instrução; fala em pessoas com baixa consciência ecológica.",
         "D": "Não há chantagem; o texto defende o animal com informações.",
         "E": "As palavras fortes (\"matança\", \"atacando\") aparecem, mas para mostrar o perigo que o **animal** corre, não para intimidar o leitor."},
        "Quando o **título** brinca com uma história conhecida (\"o lobo que não é mau\"), pense em intertextualidade: o texto vai confirmar ou desmentir a história original.",
        [rec("as26", "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Divulgação científica sobre o lobo-guará: desmontando o Lobo Mau"),
         cl(POR, FUN, "Intertextualidade", "Diálogo com Chapeuzinho Vermelho no título")],
        "**Objetivo:** reconhecer a estratégia argumentativa de um texto de divulgação científica.\n\n**O que facilita:** o título remete diretamente ao Lobo Mau.\n\n**O que dificulta:** cada distrator descreve um traço real do texto (negação do nome, perseguição, palavras fortes) com um rótulo errado (sedução, comoção, intimidação).\n\n**Dados do INEP:** habilidade H24 (reconhecer no texto estratégias argumentativas empregadas para o convencimento do público); difícil (cerca de 652 pontos).",
        "Em parceria com Biologia, mostre fotos do lobo-guará e da lobeira e peça que os alunos listem os \"mitos\" e os \"fatos\" do texto. Depois, escrevam um título que brinque com outra história infantil sobre um animal mal falado (cobra, morcego, urubu).",
        "O lobo-guará estampa a nota de R$ 200 e é considerado ameaçado; atropelamentos em rodovias do Cerrado seguem como uma das principais causas de morte da espécie.",
        recp("as26"), fx(26)),
    "27": mc(
        "Verbete de dicionário sobre **preconceito**: vem do latim *prae* (antes) e *conceptus* (conceito); é o conjunto de crenças e valores aprendidos que leva alguém a ter opinião a favor ou contra membros de um grupo **antes de uma experiência efetiva** com eles. Tecnicamente há preconceito positivo e negativo, mas nas relações raciais o termo se refere ao aspecto negativo, baseado em generalizações vindas de informação incorreta ou incompleta.\n\nA pergunta: em que o uso padrão da língua ajuda nesse verbete?",
        "Um verbete precisa **definir** com exatidão: dá a origem da palavra, o conceito, as variações (positivo e negativo) e o uso mais comum. A linguagem formal, objetiva e denotativa garante a **precisão das informações**. Resposta **A**.",
        {"B": "Verbete usa linguagem **denotativa** (sentido literal), não conotativa.",
         "C": "O texto é impessoal; não há marcas de \"eu\" ou \"você\".",
         "D": "Não há narração; o verbete é expositivo (define e explica).",
         "E": "O verbete não quer convencer o leitor; quer informar."},
        "Associe cada gênero à sua finalidade: verbete de dicionário = **definir com precisão**. Linguagem objetiva, impessoal e denotativa.",
        [rec("as27", "correta", "Plataforma Assaad")],
        [cl(POR, ASP, CTX, "Verbete de dicionário: norma-padrão e precisão conceitual"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Verbete como texto expositivo")],
        "**Objetivo:** relacionar o uso da norma-padrão às exigências de um gênero.\n\n**O que facilita:** o gênero verbete é bem conhecido.\n\n**O que dificulta:** E atrai porque o tema (preconceito) é polêmico, mas o texto não argumenta.\n\n**Dados do INEP:** habilidade H27 (reconhecer os usos da norma-padrão da língua portuguesa nas diferentes situações de comunicação); dificuldade mediana (cerca de 591 pontos).",
        "Peça que os alunos escrevam o verbete de uma palavra do cotidiano deles (por exemplo, \"rolê\"), seguindo o modelo: origem, definição, usos. Compare a linguagem do verbete com a de uma postagem sobre o mesmo termo.",
        "O debate sobre preconceito racial ganhou força com casos de racismo no futebol e com a lei que equiparou a injúria racial ao crime de racismo, sancionada em 2023.",
        recp("as27"), fx(27)),
    "28": mc(
        "Notícia: **\"Cuidadora humilhada por erros de português ao enviar currículo para asilo recebe ofertas de emprego\"**. No print da conversa por aplicativo, a atendente diz que a candidata devia ter perguntado antes se havia vaga (\"fica feio\"). A candidata se desculpa e escreve \"Porque **agente** nunca sabe dia de amanhã\". A atendente corrige: **\"não existe AGENTE é A GENTE\"** e diz que ela devia fazer um curso de português, \"pode ser que seja por isso que você não consegue uma vaga de trabalho\".\n\nA pergunta: por qual critério a atendente avaliou a candidata?",
        "A atendente julga a candidata pelo **desvio da norma escrita** (\"agente\" em vez de \"a gente\") e liga isso à dificuldade de conseguir emprego. Ela a avaliou pelo **descuido com os padrões linguísticos no contexto de busca por emprego**. A notícia mostra que essa atitude é uma forma de **preconceito linguístico**. Resposta **D**.",
        {"A": "A atendente não cobra que a candidata se corrija durante a conversa; ela aponta o erro e faz um julgamento.",
         "B": "O comentário é sobre a grafia \"agente\", não sobre pontuação.",
         "C": "Não era uma entrevista; e a candidata não despreza a linguagem, ela até pede desculpas.",
         "E": "Ninguém fala em corretor automático do celular."},
        "Em questões sobre preconceito linguístico, identifique **qual marca** da fala ou da escrita foi usada para julgar a pessoa e **em que situação**.",
        [rec("as28", "correta", "Plataforma Assaad")],
        [cl(POR, ASP, CTX, "Preconceito linguístico numa conversa por aplicativo"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Ortografia e acentuação", "Grafia de a gente (pronome) e agente (substantivo)")],
        "**Objetivo:** reconhecer o julgamento de pessoas pelo uso da língua como forma de preconceito.\n\n**O que facilita:** o diálogo deixa claro o critério da atendente.\n\n**O que dificulta:** B e E usam aspectos da escrita digital (pontuação, corretor) que não estão em jogo.\n\n**Dados do INEP:** habilidade H26 (relacionar as variedades linguísticas a situações específicas de uso social); fácil (cerca de 548 pontos).",
        "Discuta a diferença entre \"a gente\" (pronome) e \"agente\" (substantivo: agente de saúde). Depois, debata: um erro de grafia numa mensagem informal diz algo sobre a competência de uma cuidadora de idosos? Use o conceito de preconceito linguístico (Marcos Bagno).",
        "O caso viralizou em 2021 e a cuidadora recebeu várias propostas de emprego; episódios de humilhação por \"erros de português\" nas redes reacendem o debate sobre preconceito linguístico.",
        recp("as28"), fx(28)),
    "29": mc(
        "Cartaz: **\"EXCURÇÃO RAPOSO - RJ\"**, com data, valor (230,00), passagem e hotel e telefone para contato. Alguém escreveu à mão embaixo: **\"Excurção c/ Ç não vai a lugar nenhum. O correto é: EXCURSÃO\"**.\n\nA pergunta: o que o comentário sugere sobre a grafia incorreta?",
        "O comentário faz um jogo: a excursão escrita errado \"não vai a lugar nenhum\". Ou seja, um anúncio com erro em destaque passa uma imagem de descuido, e o cliente pode desconfiar do serviço. A grafia errada **diminui a confiabilidade nos serviços oferecidos**. Resposta **D**.",
        {"A": "\"Excurção\" e \"excursão\" se pronunciam igual; o erro não muda a pronúncia.",
         "B": "Pode até haver confusão entre letras de mesmo som, mas o comentário não fala disso; fala do efeito sobre a excursão.",
         "C": "Nada indica erro proposital; o comentário trata o erro como falha.",
         "E": "A mensagem continua compreensível: todos entendem que se trata de uma excursão."},
        "Leia o comentário como **trocadilho**: \"não vai a lugar nenhum\" = a excursão (e o negócio) não dá certo. O erro afeta a credibilidade, não a compreensão.",
        [rec("as29", "correta", "Plataforma Assaad")],
        [cl(POR, ASP, CTX, "Norma-padrão em cartaz comercial e credibilidade do anunciante"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Ortografia e acentuação", "Grafia de excursão (s, não ç)")],
        "**Objetivo:** reconhecer a importância da norma-padrão em textos de função comercial.\n\n**O que facilita:** o enunciado já indica que o cartaz deveria seguir a norma-padrão.\n\n**O que dificulta:** E atrai quem acha que todo erro atrapalha a compreensão; aqui o sentido continua claro.\n\n**Dados do INEP:** habilidade H27 (reconhecer os usos da norma-padrão da língua portuguesa nas diferentes situações de comunicação); fácil (cerca de 518 pontos).",
        "Peça que os alunos tragam fotos de placas e anúncios do bairro com desvios de grafia. Discutam em quais casos o desvio prejudica a imagem do anunciante e em quais é usado de propósito (marcas, humor).",
        "Pequenos empreendedores que vendem pelas redes sociais recebem orientações de entidades de apoio, como o Sebrae, sobre como a revisão de textos e a apresentação dos anúncios influenciam a confiança dos clientes.",
        recp("as29"), fx(29)),
    "30": mc(
        "Artigo \"A busca do 'texto oculto' na leitura de notícias\", do Observatório da Imprensa. O autor diz que, com a avalanche de informação na internet, a notícia de jornal deixou de ser \"verdade definitiva\" e virou **ponto de partida**; o leitor precisa ser crítico e buscar o contexto. Os jornalistas dependem cada vez mais de blogs, páginas e redes sociais como fonte, e a **dependência de fontes governamentais e corporativas está sendo substituída** por notícias vindas de comunidades e influenciadores; busca-se um **novo modelo de formatação de notícias**.\n\nA pergunta: o que esse processo implicará?",
        "O texto fala em mudança na **produção** da notícia: novo modelo de formatação, novas fontes, agenda do público substituindo a das elites. Isso é uma **adaptação na forma como a imprensa e o jornalismo abordam a informação**. Resposta **A**.",
        {"B": "O texto fala do jornalismo e do leitor de notícias, não da interação entre usuários de redes sociais.",
         "C": "A grande quantidade de informação é o **ponto de partida** do texto, não a consequência do \"texto oculto\".",
         "D": "O texto diz que a dependência de fontes oficiais **está diminuindo**.",
         "E": "O texto diz o oposto: a notícia **não** é mais \"verdade definitiva\" nem produto acabado."},
        "Separe a **causa** apresentada no texto (excesso de informação) da **consequência** pedida na pergunta (mudança no jornalismo).",
        [rec("as30", "correta", "Plataforma Assaad")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Internet e mudança no modo de produzir e ler notícias"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Artigo sobre leitura crítica e o texto oculto")],
        "**Objetivo:** reconhecer o impacto das tecnologias de comunicação sobre o jornalismo.\n\n**O que facilita:** a expressão \"novo modelo de formatação de notícias\".\n\n**O que dificulta:** o texto é longo e o título fala em \"modos de ler\", o que leva a pensar só no leitor; C e D usam informações do texto em sentido trocado.\n\n**Dados do INEP:** habilidade H28 (reconhecer a função e o impacto social das diferentes tecnologias da comunicação e informação); difícil (cerca de 616 pontos).",
        "Escolha uma notícia do dia e peça que grupos procurem o \"texto oculto\": quem é a fonte, que dados faltam, como outros veículos e redes trataram o mesmo fato.",
        "Jornais passaram a citar postagens de redes sociais e influenciadores como fonte, e a inteligência artificial generativa trouxe novos desafios para a checagem de informações.",
        recp("as30"), fx(30)),
    "31": mc(
        "**Texto I** (\"De casa para a escola\"): ter educação financeira é saber esperar, planejar, lidar com frustrações; **o exemplo vem de casa**, mas só funciona se os próprios pais usarem o dinheiro com consciência. Boa parte do consumismo do adulto vem da educação recebida na infância.\n\n**Texto II** (\"Educação financeira para crianças\"): a especialista Cássia D'Aquino diz que o momento de começar é o primeiro pedido de compra da criança (cerca de 2 anos e meio); os filhos convivem com a forma como os pais lidam com dinheiro, e a melhor base são **atitudes simples na rotina entre pais e filhos**.\n\nA pergunta: que opinião os dois textos sustentam?",
        "Nos dois textos, o comportamento dos pais com o dinheiro serve de **exemplo** para os filhos: \"o exemplo vem de casa\" (I) e \"os filhos vão convivendo com a forma com que seus pais trabalham com o dinheiro\" (II). Os modelos familiares são **espelhos**. Resposta **A**.",
        {"B": "O título do Texto I cita a escola, mas nenhum dos textos atribui o sucesso ao trabalho da escola.",
         "C": "Limites aparecem só no Texto I, e não como a tarefa mais difícil.",
         "D": "Os dois textos valorizam a educação de **casa**; nenhum diz que a sociedade a substitui.",
         "E": "Poupar e investir aparecem no Texto I como atitudes dos pais, não como regra para os filhos."},
        "Procure a ideia que aparece **com palavras diferentes nos dois textos**: \"exemplo\" (I) e \"convivem com a forma dos pais\" (II).",
        [rec("as31", "correta", "Plataforma Assaad")],
        [cl(POR, FUN, "Intertextualidade", "Educação financeira: o exemplo dos pais nos dois textos"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Ponto de vista comum em textos sobre o mesmo tema")],
        "**Objetivo:** identificar a opinião comum a dois textos.\n\n**O que facilita:** a ideia do exemplo dos pais é explícita nos dois.\n\n**O que dificulta:** quase nada; B atrai pelo título do Texto I.\n\n**Dados do INEP:** habilidade H22 (relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos); facílima (cerca de 472 pontos).",
        "Peça que os alunos listem uma atitude com dinheiro que aprenderam observando alguém da família. Em parceria com Matemática, montem um orçamento simples de uma semana.",
        "A educação financeira faz parte da BNCC como tema transversal, e o endividamento das famílias brasileiras segue em níveis altos, segundo pesquisas da CNC.",
        recp("as31"), fx(31)),
    "32": mc(
        "Texto \"A criança e a lógica\", da revista *Crescer*. Uma menina vê a foto da mãe grávida, ouve \"você estava na minha barriga\" e pergunta: \"Mamãe, então você é o lobo mau?\". O texto explica que, a partir dos 2 anos, a criança domina palavras, mas tem uma lógica diferente. Segundo **uma psicóloga infantil**, a lógica nos primeiros anos é \"primitiva e rígida\" e não admite várias possibilidades; com o tempo, por volta dos 5 ou 6 anos, ela se aproxima da do adulto.\n\nA pergunta: com que estratégia argumentativa o texto cita a opinião da psicóloga?",
        "A psicóloga é uma **especialista**. Citar a fala dela é usar um **argumento de autoridade**: as explicações passam a ter o respaldo de quem estuda o assunto. O objetivo é **gerar credibilidade** às informações. Resposta **C**.",
        {"A": "As explicações sobre as associações estão no texto, mas a pergunta é sobre **por que** se cita a psicóloga, não sobre o que ela explica.",
         "B": "Não há dados científicos (números, pesquisas); há a opinião de uma especialista. E o texto não fala em \"falta\" de lógica, e sim em uma lógica diferente.",
         "D": "Descreve o **conteúdo** da explicação, não a função argumentativa de citar a especialista.",
         "E": "Há um conselho no fim (\"falar a verdade e ter paciência\"), mas ele é parte do conteúdo, não a razão de se citar uma autoridade."},
        "Quando a pergunta é sobre a **estratégia** de citar alguém, pense em **quem** é essa pessoa. Especialista citado = argumento de autoridade = credibilidade.",
        [rec("as32", "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "Argumento de autoridade: fala de uma psicóloga infantil"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Função da citação em texto de revista")],
        "**Objetivo:** reconhecer o argumento de autoridade como estratégia de credibilidade.\n\n**O que facilita:** a especialista é apresentada como tal.\n\n**O que dificulta:** A e D descrevem corretamente **o que** a psicóloga diz, e por isso atraem muito; é preciso separar o conteúdo da citação da **função** de citá-la. Foi uma questão muito difícil.\n\n**Dados do INEP:** habilidade H23 (inferir em um texto quais são os objetivos de seu produtor e quem é seu público-alvo, pela análise dos procedimentos argumentativos utilizados); dificílima (cerca de 722 pontos).",
        "Leia o texto duas vezes: uma com a fala da psicóloga e outra sem ela. Pergunte qual versão parece mais confiável e por quê. Depois, peça exemplos de argumentos de autoridade em propagandas (\"dentistas recomendam\").",
        "Influenciadores que se apresentam como especialistas em saúde e educação infantil nas redes levantam discussões sobre o uso (e o abuso) do argumento de autoridade.",
        recp("as32"), fx(32)),
    "33": mc(
        "Texto do Ipea sobre a língua portuguesa no Brasil. Foi preciso **esforço do colonizador** para impor o português num território tão grande; a imposição da língua foi **estratégia de dominação**, ocupação e demarcação de fronteiras, da Colônia ao Estado Novo. Exemplo: o **nheengatu**, língua de base tupi nascida do encontro \"muitas vezes belicoso e violento\" entre colonizadores e indígenas, foi língua geral até ser **banida por Pombal em 1758**. Hoje é falado no Alto Rio Negro e serve de afirmação étnica para povos que perderam sua língua original.\n\nA pergunta: o que se depreende sobre o patrimônio linguístico brasileiro?",
        "O texto mostra que a situação linguística atual (português em todo o país, nheengatu restrito a uma região) resulta de **imposição, proibição e violência** ao longo da história. O patrimônio linguístico é **constituído por processos históricos e sociais de dominação e violência**. Resposta **A**.",
        {"B": "O nheengatu tem base no tupi antigo e surgiu do contato com o colonizador; o texto não fala em fusão de várias línguas indígenas.",
         "C": "O texto fala de imposição e conflito, não de mistura harmoniosa de povos.",
         "D": "Os sotaques aparecem de passagem; o foco é a imposição do português.",
         "E": "A expansão territorial é **um** dos objetivos da imposição da língua, mas o texto destaca a dominação e a violência, não só a expansão."},
        "Procure no texto as palavras que se repetem: **impor, dominação, banida, belicoso, violento**. Elas indicam a ideia central.",
        [rec("as33", "correta", "Plataforma Assaad")],
        [cl(POR, ASP, CTX, "Patrimônio linguístico: imposição do português e o nheengatu"),
         cl("História", "Diversidade cultural, conflitos e vida em sociedade", "História dos povos indígenas e a formação sócio-cultural brasileira", "Proibição da língua geral por Pombal em 1758")],
        "**Objetivo:** reconhecer o patrimônio linguístico como resultado de processos históricos.\n\n**O que facilita:** o texto usa repetidamente o vocabulário da imposição.\n\n**O que dificulta:** E é parcialmente verdadeira (ocupação e fronteiras), e D cita algo que aparece no texto.\n\n**Dados do INEP:** habilidade H20 (reconhecer a importância do patrimônio linguístico para a preservação da memória e da identidade nacional); dificuldade mediana (cerca de 577 pontos).",
        "Peça que os alunos pesquisem nomes de lugares de origem tupi ou nheengatu na própria região (Ipiranga, Itaquera, Paraná...). Em parceria com História, explique o Diretório dos Índios de Pombal.",
        "A Constituição Federal foi traduzida para o nheengatu em 2023, e a ONU declarou 2022-2032 a Década Internacional das Línguas Indígenas.",
        recp("as33"), fx(33)),
    "34": mc(
        "Cartaz **\"O SILÊNCIO APRISIONA\"**: foto de uma mulher encolhida, presa por cordas, com o rosto escondido. Textos: a violência doméstica não acontece só nas classes baixas; começa com insultos e segue com empurrões e pancadas; 60% das vítimas sofrem em silêncio por vergonha, dependência ou culpa; apenas 40% das agressões são denunciadas; frase de Sartre. No fim: **\"NÃO SOFRA CALADA. Vá até uma das Delegacias de Defesa da Mulher (DDM) e denuncie\"**, ao lado de uma mulher com o dedo nos lábios pedindo silêncio.\n\nA pergunta: para que o cartaz conjuga linguagem verbal e não verbal?",
        "A imagem (mulher amarrada) mostra que o silêncio **prende** a vítima; os dados explicam por que muitas não denunciam; e o fecho dá a ordem: **\"Não sofra calada. [...] denuncie\"**, indicando onde ir. O objetivo é **mobilizar a vítima a denunciar as agressões**. Resposta **B**.",
        {"A": "O cartaz cita as DDMs, mas não apresenta políticas públicas de combate à discriminação.",
         "C": "Não há reação da sociedade; o cartaz fala com a vítima.",
         "D": "O cartaz não analisa as consequências do sofrimento; mostra o ciclo da violência e pede ação.",
         "E": "O agressor não é analisado; o foco é a vítima."},
        "Em campanha, o **imperativo final** (\"Não sofra calada\", \"denuncie\") revela o comportamento que o cartaz quer provocar.",
        [rec("cat15", "correta", "Plataforma Assaad")],
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Cartaz contra a violência doméstica: o silêncio aprisiona"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Campanha que incentiva a denúncia")],
        "**Objetivo:** reconhecer recursos verbais e não verbais usados para mudar comportamentos.\n\n**O que facilita:** o imperativo \"denuncie\" e a indicação da delegacia.\n\n**O que dificulta:** praticamente nada; foi a questão mais fácil da prova (faixa \"para não zerar\").\n\n**Fonte:** a busca mostrou a indicação do gabarito B na lista de resoluções da Plataforma Assaad (página de arquivo), mas não a página própria da questão.\n\n**Dados do INEP:** habilidade H21 (reconhecer em textos de diferentes gêneros recursos verbais e não verbais utilizados com a finalidade de criar e mudar comportamentos e hábitos); cerca de 430 pontos.",
        "Peça que os alunos analisem a relação entre o título (\"o silêncio aprisiona\") e as cordas da foto. Depois, apresente o Ligue 180 e a Lei Maria da Penha, e peça que criem um cartaz com a mesma estrutura: imagem forte, dados e imperativo.",
        "O Ligue 180 e as Delegacias da Mulher seguem como canais de denúncia; o Brasil registra altos índices de feminicídio segundo o Fórum Brasileiro de Segurança Pública.",
        recp("cat15"), (CAT15, GAB)),
    "35": mc(
        "Resenha \"Tiranos de nós mesmos\", sobre o livro *Sociedade do cansaço*, de Byung-Chul Han. 1º parágrafo: Han diz que a sociedade disciplinar de Foucault foi **substituída pela sociedade do desempenho**, movida pelo imperativo de produzir mais. 2º: a crença por trás dela é que **nada é impossível**, um \"excesso de positividade\" que vira violência. 3º: por isso **produzimos até a exaustão**, e o resultado é uma sociedade de **fracassados e depressivos** que recorrem a remédios.\n\nA pergunta: como o resenhista apresenta o modelo da sociedade do desempenho?",
        "A ordem é: **conceito** (o que é a sociedade do desempenho), **fundamento** (a crença de que tudo é possível) e **consequências** (exaustão, depressão, medicamentos). Resposta **A**.",
        {"B": "O texto não começa com argumentos nem termina com exemplos; termina com consequências.",
         "C": "A conceituação está no **início**, não no fim.",
         "D": "Não começa por exemplos; começa definindo o conceito.",
         "E": "\"Discute\" e \"promove uma discussão\" é vago e não descreve a progressão (conceito → fundamento → consequência)."},
        "Para questões de **organização textual**, dê um nome curto à função de cada parágrafo e compare a sequência com as alternativas.",
        [rec("as35", "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "organização e progressão textual", "Resenha de Sociedade do cansaço: conceito, fundamento e consequência"),
         cl("Filosofia", "Filosofia: períodos e temas (complemento)", "Filosofia contemporânea", "Byung-Chul Han e a sociedade do desempenho")],
        "**Objetivo:** identificar a progressão temática de uma resenha.\n\n**O que facilita:** os parágrafos são curtos e cada um tem uma função clara.\n\n**O que dificulta:** as alternativas usam termos parecidos em ordens diferentes; é preciso atenção à sequência.\n\n**Dados do INEP:** habilidade H18 (identificar os elementos que concorrem para a progressão temática e para a organização e estruturação de textos de diferentes gêneros e tipos); dificuldade mediana (cerca de 592 pontos).",
        "Peça que os alunos escrevam, ao lado de cada parágrafo, uma palavra que resuma sua função. Depois, discutam o tema com Filosofia e Sociologia: metas, produtividade, *burnout* entre estudantes.",
        "A síndrome de *burnout* passou a ser reconhecida pela OMS como fenômeno ocupacional, e o debate sobre jornada de trabalho (como o fim da escala 6x1) entrou na pauta no Brasil.",
        recp("as35"), fx(35)),
}

salvar(PROVA, F)

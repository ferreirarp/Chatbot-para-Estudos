#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 26 a 35."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_reaplicacao_D1_CD1"
POR = "Língua Portuguesa"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2023-ppl/dia-1-questao-{n}"
NG = "https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-0{n}"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2023_PV_reaplicacao_PPL_D1_CD1.pdf"

for n in range(26, 36):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2023 PPL)", MEM.format(n=n), "comentario")
for n in (27, 29, 31):
    novo(f"ng{n}", f"Questão {n} do ENEM 2023 PPL, com resolução (No Gabarito)", NG.format(n=n), "comentario")
novo("laerte", "Laerte (cartunista)", "https://pt.wikipedia.org/wiki/Laerte", "wikipedia")
novo("funcoes", "Funções da linguagem", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%B5es_da_linguagem", "wikipedia")
novo("saudade", "Saudade (origem da palavra)", "https://pt.wikipedia.org/?title=Saudade", "wikipedia")
novo("lima_barreto", "Lima Barreto (escritor)", "https://pt.wikipedia.org/wiki/Lima_Barreto_(escritor)", "wikipedia")
novo("policarpo", "Policarpo Quaresma (personagem)", "https://pt.wikipedia.org/wiki/Policarpo_Quaresma", "wikipedia")
novo("etica_ia", "Ética na inteligência artificial (inclui viés algorítmico)", "https://pt.wikipedia.org/wiki/%C3%89tica_na_intelig%C3%AAncia_artificial", "wikipedia")
novo("lei13441", "Lei nº 13.441/2017: infiltração de agentes de polícia na internet (Planalto)", "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2017/Lei/L13441.htm", "dados")
novo("concentracao_midia", "Concentração de propriedade da mídia", "https://pt.wikipedia.org/wiki/Concentra%C3%A7%C3%A3o_de_propriedade_da_m%C3%ADdia", "wikipedia")
novo("democ_com", "Democratização da comunicação", "https://pt.wikipedia.org/wiki/Democratiza%C3%A7%C3%A3o_da_Comunica%C3%A7%C3%A3o", "wikipedia")
novo("opiniao_publica", "Opinião pública", "https://pt.wikipedia.org/wiki/Opini%C3%A3o_p%C3%BAblica", "wikipedia")
novo("midias_sociais", "Mídias sociais e mobilização social", "https://pt.wikipedia.org/wiki/M%C3%ADdias_sociais_e_mobiliza%C3%A7%C3%A3o_social", "wikipedia")
novo("imprensa_br", "Imprensa no Brasil", "https://pt.wikipedia.org/wiki/Imprensa_no_Brasil", "wikipedia")

F = {
    "26": mc(
        "Cartum de Laerte. Duas cabeças estão de perfil, frente a frente; os **rostos são mapas** dobrados, seguros por mãos, com olhos, boca e nariz aparecendo pelos recortes. Entre elas há uma **rosa dos ventos**. O texto diz: **\"Quando tudo se confunde / qualquer mapa é múndi\"**.\n\nA pergunta: como a função poética se manifesta no cartum?",
        "A função poética aparece quando a mensagem chama a atenção para a **própria forma**. Aqui, o jogo está na ligação entre palavra e imagem: a expressão **\"mapa-múndi\"** é quebrada e reaproveitada (\"qualquer mapa é múndi\"), e o desenho **mostra** a confusão: rostos que viram mapas, mapas que viram rostos. O sentido só se completa com a **articulação entre a expressão verbal e as imagens**. Resposta **B**.",
        {"A": "Não há ninguém com dificuldade para ler um atlas; o \"confundir\" é poético, não prático.",
         "C": "O cartum não traz a opinião da autora sobre a disciplina de Geografia.",
         "D": "Os mapas não formam uma nova cartografia; eles viram rostos. O foco é a fusão de imagem e palavra, não um novo modo de representar o mundo.",
         "E": "Não há informações organizadas como num mapa-múndi; o mapa é usado como imagem simbólica."},
        "Função poética = a mensagem **brincando com a própria forma** (som, quebra de palavra, imagem). Em cartum, pergunte: o efeito depende de juntar texto e desenho?",
        [rec("mem26", "correta", "Memorize Vestibular"), rec("funcoes", "dica"), rec("laerte", "enunciado")],
        [cl(POR, FUN, "Funções da linguagem", "Função poética em cartum de Laerte"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Jogo entre a expressão mapa-múndi e a imagem de rostos-mapas")],
        "**Objetivo:** identificar a função poética numa composição verbo-visual.\n\n**O que facilita:** o próprio enunciado já diz que a função é a poética; basta ver onde ela aparece.\n\n**O que dificulta:** o cartum é abstrato; D e E levam a sério a ideia de mapa e perdem o jogo de linguagem.\n\n**Dados do INEP:** habilidade H19 (analisar a função da linguagem predominante nos textos em situações específicas de interlocução); fácil (cerca de 525 pontos). Segundo dados divulgados pela Memorize, cerca de 53% acertaram.",
        "Peça que os alunos criem um cartum que \"quebre\" uma expressão conhecida (como \"mapa-múndi\" vira \"qualquer mapa é múndi\") e ilustrem a nova leitura. Depois, comparem com as outras funções da linguagem em anúncios e notícias.",
        "Laerte Coutinho é uma das cartunistas mais premiadas do país, vencedora várias vezes do Prêmio Angelo Agostini. Seus cartuns publicados em jornal circulam muito nas redes sociais.",
        recp("funcoes", "laerte", "mem26"),
        (MEM.format(n=26), INEP)),
    "27": mc(
        "Texto sobre uma campanha publicitária em São Paulo pelo **Dia da Igualdade Feminina**. Painéis espalhados pela cidade traziam frases como **\"O cara que inventou a cerveja foi uma mulher\"** (perto de bares), **\"O melhor artilheiro da seleção é uma mulher nordestina\"** (em frente a estádios), \"O pai do wi-fi foi uma mulher\", \"O arquiteto que projetou o MASP foi uma mulher imigrante\".\n\nA pergunta: em que se fundamenta a campanha para provocar reflexão?",
        "Todas as frases começam com uma **referência masculina** (\"o cara\", \"o pai\", \"o arquiteto\", \"o melhor artilheiro\") e terminam revelando que **era uma mulher**. Essa **oposição proposital** quebra a expectativa do leitor, que imagina um homem, e mostra como nossa linguagem e nossa memória apagam as mulheres. Resposta **A**.",
        {"B": "A escolha dos locais existe (\"dialogando com a cidade\") e reforça a mensagem, mas a reflexão nasce da **quebra de expectativa** de gênero, que aparece em todas as frases, inclusive nas que não dependem de um local específico.",
         "C": "Os **feitos** são conhecidos, mas o fato de terem sido realizados por mulheres **não** é; é justamente esse desconhecimento que a campanha explora.",
         "D": "O padrão repetido ajuda a memorizar, mas o que provoca a reflexão é o contraste entre o masculino e o feminino dentro de cada frase.",
         "E": "Os temas variam (cerveja, futebol, GPS, cinema); a campanha não se apoia no cotidiano, e sim na surpresa de gênero."},
        "Leia as frases **devagar**: onde acontece a surpresa? Quando a surpresa vem sempre da mesma troca (masculino → mulher), é esse o recurso central.",
        [rec("ng27", "correta", "No Gabarito"), rec("mem27", "B", "Memorize Vestibular")],
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Campanha do Dia da Igualdade Feminina: quebra de expectativa de gênero"),
         cl(POR, ALP, CTX, "Masculino genérico (o cara, o pai, o arquiteto) contraposto a uma mulher")],
        "**Objetivo:** reconhecer a estratégia argumentativa de uma campanha.\n\n**O que facilita:** o contraste se repete em todas as frases.\n\n**O que dificulta:** B descreve uma característica real da campanha, destacada pelo próprio texto (\"em sintonia com o ambiente\"); é preciso perceber que ela é secundária.\n\n**Dados do INEP:** habilidade H24 (reconhecer estratégias argumentativas empregadas para o convencimento do público); fácil (cerca de 545 pontos). Segundo dados divulgados pela Memorize e pelo No Gabarito, cerca de 57% acertaram.",
        "Distribua as frases e peça que os grupos descubram quem são as mulheres citadas (por exemplo, Hedy Lamarr, Lina Bo Bardi, Marta, Murasaki Shikibu). Depois, discutam por que a gente imagina um homem ao ler \"o arquiteto\" ou \"o cientista\".",
        "O Dia da Igualdade Feminina (26 de agosto) lembra a conquista do voto pelas mulheres nos Estados Unidos, em 1920. No Brasil, o debate sobre linguagem e gênero aparece em discussões sobre profissões no feminino (presidenta, chefa) e sobre a presença de mulheres na ciência.",
        recp("ng27", "mem27"),
        (NG.format(n=27), MEM.format(n=27), INEP)),
    "28": mc(
        "Texto da revista *National Geographic* (Portugal) sobre a palavra **saudade**. Pergunta-se: \"qual é a sua verdadeira origem?\". O texto diz que **\"existem algumas especulações\"**: há quem defenda que vem do **árabe** (*saudah*, \"sangue pisado\", melancolia) e há quem diga que vem do **latim** *solitas* (solidão), que deu *soledad* em espanhol e *solitude* em francês. Em português, o sentido mudou com o tempo e teria ganhado força nas Grandes Navegações.\n\nA pergunta: qual é o objetivo do texto?",
        "O texto apresenta **hipóteses** sobre de onde vem a palavra (árabe ou latim), sem escolher uma como certa, e mostra como o sentido mudou. O próprio texto usa a palavra \"especulações\". O objetivo é **especular sobre as origens etimológicas** de saudade. Resposta **B**.",
        {"A": "O texto descreve a evolução da palavra; não a questiona.",
         "C": "\"Dicionário dos portugueses\" está em sentido figurado (\"passou a fazer parte do vocabulário\"); o texto não explica como a palavra entrou nos dicionários.",
         "D": "O texto não discute sentidos diferentes na sociedade de hoje; o foco é a origem.",
         "E": "O texto não defende que a origem é desconhecida; apresenta duas hipóteses possíveis."},
        "Quando o próprio texto nomeia o que faz (\"existem algumas especulações\"), use essa palavra como pista.",
        [rec("mem28", "correta", "Memorize Vestibular"), rec("saudade", "enunciado")],
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Texto de divulgação sobre a etimologia de saudade"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Hipóteses árabe e latina para a origem de saudade")],
        "**Objetivo:** identificar o objetivo de um texto de divulgação.\n\n**O que facilita:** a palavra \"especulações\" aparece no primeiro parágrafo.\n\n**O que dificulta:** o enunciado fala de \"acepção em vários idiomas\", o que pode levar a D; a menção a \"dicionário\" atrai para C.\n\n**Dados do INEP:** habilidade H23 (inferir os objetivos do produtor do texto); dificuldade mediana (cerca de 601 pontos). Segundo dados divulgados pela Memorize, cerca de 41% acertaram.",
        "Peça que cada aluno escolha uma palavra do cotidiano e pesquise sua etimologia em dicionários diferentes. Compare os resultados: quando há mais de uma hipótese, como o texto da questão apresenta isso?",
        "A Wikipédia em português registra a hipótese latina (de *solitas*, passando por *soidade*) como a mais aceita, com possível influência de \"saúde\" e \"saudar\" na forma atual. A palavra costuma aparecer em listas de termos considerados difíceis de traduzir.",
        recp("saudade", "mem28"),
        (MEM.format(n=28), INEP)),
    "29": mc(
        "Trecho de *Triste fim de Policarpo Quaresma*, de Lima Barreto. Quaresma chega em casa, troca de roupa e senta-se na biblioteca. O narrador descreve a coleção: na ficção, só autores nacionais, **\"o Bento Teixeira, da Prosopopeia; o Gregório de Matos, o Basílio da Gama, o Santa Rita Durão, o José de Alencar (todo), o Macedo, o Gonçalves Dias (todo)\"**.\n\nA pergunta: que efeito tem o artigo definido (\"o\") antes dos nomes dos escritores?",
        "Usar o artigo antes de nome de pessoa (\"o José de Alencar\") é uma marca de **intimidade**: falamos assim de quem conhecemos bem. Junto com o \"(todo)\", que mostra que Quaresma tem **todas** as obras de Alencar e de Gonçalves Dias, o recurso revela a **familiaridade e o conhecimento** do personagem em relação aos autores nacionais. Resposta **A**.",
        {"B": "Não é fala do personagem: é a voz do narrador descrevendo a biblioteca. E o uso do artigo antes de nomes próprios não é um regionalismo pitoresco.",
         "C": "O artigo antes de nome próprio é marca de proximidade e de fala familiar, não de linguagem culta.",
         "D": "Nada no trecho indica a classe social do personagem; ele tem uma grande biblioteca.",
         "E": "\"Tidos como tais\" diz respeito a autores considerados brasileiros, mesmo que não tenham nascido aqui. Não é desprezo; o tom geral é de apreço pela coleção."},
        "Pense em como você fala: \"a Ana chegou\" (alguém próximo) × \"Ana chegou\". O artigo antes do nome indica **intimidade**.",
        [rec("ng29", "correta", "No Gabarito"), rec("mem29", "analise", "Memorize Vestibular"), rec("policarpo", "enunciado")],
        [cl(POR, ALP, CTX, "Artigo definido antes de nome próprio como marca de familiaridade"),
         cl(POR, LIT, "produção literária e processo social", "Nacionalismo de Policarpo Quaresma e sua biblioteca")],
        "**Objetivo:** interpretar o efeito expressivo de um recurso gramatical num texto literário.\n\n**O que facilita:** o \"(todo)\" reforça a ideia de conhecimento.\n\n**O que dificulta:** é preciso pensar sobre o artigo, uma palavra pequena que costuma passar despercebida; C (linguagem culta) e E (\"tidos como tais\") parecem plausíveis.\n\n**Dados do INEP:** habilidade H25 (identificar as marcas linguísticas que singularizam variedades sociais, regionais e de registro); difícil (cerca de 614 pontos). Segundo dados divulgados pela Memorize e pelo No Gabarito, cerca de 42% acertaram.",
        "Escreva no quadro duas versões: \"Li o Machado inteiro\" e \"Li Machado de Assis inteiro\". Peça que os alunos digam qual soa mais próxima e em que situações usariam cada uma. Depois, apresente o nacionalismo de Quaresma e seu \"triste fim\".",
        "Lima Barreto foi o autor homenageado da FLIP em 2017. Sua obra, que critica o racismo e o nacionalismo ingênuo da Primeira República, voltou a ser muito lida e adaptada.",
        recp("lima_barreto", "policarpo", "mem29"),
        (NG.format(n=29), MEM.format(n=29), INEP)),
    "30": mc(
        "Reportagem sobre um estudo que analisou **11 bilhões de palavras** em mais de 3 milhões de livros em inglês (1900-2008) com **inteligência artificial**. Conclusão: as mulheres recebem qualificativos ligados ao **físico** e os homens, à **força e personalidade**; atributos negativos de aparência aparecem até cinco vezes mais para mulheres. O texto alerta que algoritmos aprendem com textos já escritos e podem **reproduzir** esses padrões.\n\nA pergunta: nesse texto, o que revela o uso desses recursos tecnológicos?",
        "A tecnologia permitiu ver, **nas próprias palavras** usadas nos livros, um padrão de tratamento desigual entre homens e mulheres. Ou seja, mostrou como os **estereótipos de gênero aparecem concretamente na linguagem** (a \"materialidade linguística\"). Resposta **B**.",
        {"A": "O estudo compara o tratamento de homens **e** mulheres; não avalia só as qualidades positivas dos homens.",
         "C": "É o contrário: a aprendizagem de máquina foi eficaz para analisar o volume enorme de textos.",
         "D": "O estudo encontrou um padrão que se repete; não questiona se os padrões são lineares.",
         "E": "O estudo mostra como os **livros descrevem** homens e mulheres, ou seja, estereótipos na linguagem; não prova diferenças reais entre os gêneros."},
        "Separe o que o estudo **mediu** (palavras nos livros) do que ele **não mediu** (como as pessoas realmente são). A conclusão é sobre a linguagem.",
        [rec("mem30", "correta", "Memorize Vestibular"), rec("etica_ia", "analise")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Inteligência artificial revela estereótipos de gênero em livros"),
         cl(POR, ALP, CTX, "Seleção lexical: qualificativos atribuídos a homens e mulheres")],
        "**Objetivo:** reconhecer a contribuição de uma tecnologia para a análise da linguagem.\n\n**O que facilita:** o texto descreve claramente o que o estudo encontrou.\n\n**O que dificulta:** E parece correta para quem confunde \"estereótipo na linguagem\" com \"diferença comprovada\".\n\n**Dados do INEP:** habilidade H29 (identificar, pela análise de suas linguagens, as tecnologias da comunicação e informação); fácil (cerca de 514 pontos). Segundo dados divulgados pela Memorize, cerca de 67% acertaram.",
        "Peça que os alunos escolham um livro ou uma série e anotem os adjetivos usados para personagens homens e mulheres. Comparem as listas e discutam o alerta final do texto: o que acontece quando um sistema de IA aprende com esses textos?",
        "O viés algorítmico é um tema central na ética da inteligência artificial: um caso muito citado é o de uma ferramenta de recrutamento de uma grande empresa de tecnologia que, segundo reportagem de 2018, desfavorecia candidaturas de mulheres.",
        recp("etica_ia", "mem30"),
        (MEM.format(n=30), INEP)),
    "31": mc(
        "Postagem do Senado Federal numa rede social: **\"AGORA É LEI! Novas regras facilitam operações policiais contra pedofilia\"**. Abaixo: \"Lei já em vigor define normas para **agentes policiais se infiltrarem anonimamente em redes sociais e salas de bate-papo** para obter informações sobre ação de pedófilos\".\n\nA pergunta: o que o enunciador busca com essa postagem?",
        "O Senado **informa** que existe uma nova lei (\"Agora é lei!\", \"já em vigor\") com regras que ajudam a polícia a investigar **crimes contra crianças** na internet. O objetivo é **divulgar dispositivos legais criados para ajudar no combate a um crime**. Resposta **A**.",
        {"B": "O Senado não está \"aderindo\" a uma lei como apoiador externo; ele divulga uma lei aprovada.",
         "C": "Não há incentivo a buscar informação por vias informais; a postagem é um canal oficial.",
         "D": "A lei não trata da criação de perfis em geral; ela regula a **infiltração policial** em redes e salas de bate-papo.",
         "E": "Não se trata de mudança numa lei que afeta os usuários; é uma regra nova para a atuação da polícia."},
        "Em postagem institucional, olhe a **manchete** e o **verbo principal**: \"Agora é lei\" + \"define normas\" = divulgar uma lei.",
        [rec("ng31", "correta", "No Gabarito"), rec("mem31", "analise", "Memorize Vestibular"), rec("lei13441", "D")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Postagem institucional do Senado sobre nova lei"),
         cl(POR, DIG, "a função social das novas tecnologias", "Infiltração policial em redes sociais contra crimes sexuais")],
        "**Objetivo:** identificar a finalidade de uma postagem institucional em rede social.\n\n**O que facilita:** \"Agora é lei!\" deixa claro o caráter de divulgação.\n\n**O que dificulta:** D e E reaproveitam palavras da postagem (\"salas de bate-papo\", \"lei vigente\") com sentido distorcido.\n\n**Dados do INEP:** habilidade H2 (recorrer aos conhecimentos sobre as linguagens dos sistemas de comunicação para resolver problemas sociais); dificuldade mediana (cerca de 608 pontos). Segundo dados divulgados pela Memorize, cerca de 39% acertaram.",
        "Peça que os alunos comparem a postagem com o texto oficial de uma lei no site do Planalto. Que diferenças de linguagem aparecem? Por que órgãos públicos usam linguagem de rede social para divulgar leis?",
        "Uma lei com esse conteúdo é a Lei nº 13.441/2017, que alterou o Estatuto da Criança e do Adolescente para permitir a infiltração de policiais na internet na investigação de crimes sexuais contra crianças e adolescentes.",
        recp("lei13441", "mem31"),
        (NG.format(n=31), MEM.format(n=31), "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2017/Lei/L13441.htm", INEP)),
    "32": mc(
        "Artigo de opinião \"No tempo em que assistíamos televisão no meio da praça\". O autor lembra quando poucos tinham TV e as pessoas assistiam juntas na praça, e reconhece o **papel de sociabilização** da televisão. Mas critica a **concentração dos veículos nas mãos de poucas famílias e grupos econômicos**, que leva a um modelo \"antidemocrático\" e à **limitação da participação da população nas instâncias públicas de decisão**. Termina: que a televisão continue, mas que seu modelo atual \"tenha seus dias contados\", para que um dia voltemos à praça \"para fazermos valer uma cultura de participação política realmente ativa\".\n\nA pergunta: que mudanças o texto defende?",
        "O autor quer um modelo de televisão menos concentrado, que deixe de limitar a participação popular. O objetivo final está no último parágrafo: uma **cultura de participação política ativa**. Ou seja, mudanças que **fomentem maior participação da população nas esferas públicas**. Resposta **D**.",
        {"A": "O acesso a aparelhos já não é o problema; o texto critica o **modelo** de televisão, não a falta de TVs.",
         "B": "A praça aparece como símbolo; o autor quer voltar a ela para participar politicamente, não transformá-la num lugar de convívio por si só.",
         "C": "O texto cita pesquisas sobre a TV, mas não defende divulgar seus resultados como objetivo.",
         "E": "O autor deseja que a TV permaneça, mas não em oposição à internet; ele inclusive critica a falsa sensação de democracia que a internet dá."},
        "Em artigo de opinião, a **tese** costuma estar repetida na conclusão. Leia o último parágrafo com atenção.",
        [rec("mem32", "correta", "Memorize Vestibular"), rec("concentracao_midia", "enunciado"), rec("democ_com", "analise")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Televisão, concentração da mídia e participação política"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Artigo de opinião: tese na conclusão")],
        "**Objetivo:** identificar a tese de um artigo de opinião sobre o papel social da televisão.\n\n**O que facilita:** a conclusão é explícita.\n\n**O que dificulta:** o texto é longo e as imagens da praça levam a B; a menção à internet leva a E.\n\n**Dados do INEP:** habilidade H28 (reconhecer a função e o impacto social das diferentes tecnologias da comunicação e informação); fácil (cerca de 549 pontos). Segundo dados divulgados pela Memorize, cerca de 45% acertaram.",
        "Peça que os alunos pesquisem quem são os donos das principais emissoras de TV e rádio da região. Depois, discutam: por que o autor diz que a televisão é uma \"concessionária de serviço público\"? O que isso significa na prática?",
        "A concentração da propriedade da mídia no Brasil (inclusive a propriedade cruzada de TV, rádio e jornais por um mesmo grupo) é tema recorrente no debate sobre democratização da comunicação.",
        recp("concentracao_midia", "democ_com", "mem32"),
        (MEM.format(n=32), INEP)),
    "33": mc(
        "Dois textos sobre a \"nova opinião pública\" nas redes.\n\n**Texto I** (S. Amadeu): a produção da multidão nas redes, feita sem cuidado técnico, ético e estético, **não contribui para uma conversação democrática**; essa nova opinião pública é rápida em **linchamentos simbólicos** e preconceitos.\n\n**Texto II** (P. Nassar): a rede articula causas diversas, até opostas; mas, por ser uma **arquitetura distribuída**, sua natureza é **mais propícia às ações democratizadoras** e livres do que à dominação.\n\nA pergunta: sobre o que os textos divergem?",
        "O ponto de choque é se a internet favorece a **democracia**: o Texto I diz que **não** (falta respeito ao contraditório, sobram linchamentos); o Texto II diz que **sim**, pela própria arquitetura da rede. Divergem sobre a **compreensão da internet como espaço de construção democrática**. Resposta **A**.",
        {"B": "Os dois reconhecem que há usos ruins (manipulação no Texto I; redes de opinião opostas no Texto II). Não é aí que discordam.",
         "C": "Os dois concordam que a internet é um meio de expressar pensamentos (\"as multidões estão opinando\"; \"o difícil não é falar\").",
         "D": "Nenhum dos textos discute o impacto das postagens para defensores de causas minoritárias.",
         "E": "A falta de cuidado com o conteúdo aparece só no Texto I; não é um ponto de divergência discutido pelos dois."},
        "Para achar a **divergência**, leia a conclusão de cada texto e procure a ideia em que eles dizem **coisas opostas** sobre o **mesmo** assunto.",
        [rec("mem33", "correta", "Memorize Vestibular"), rec("opiniao_publica", "enunciado"), rec("midias_sociais", "analise")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Internet e opinião pública: democracia ou linchamento"),
         cl(POR, FUN, "Intertextualidade", "Dois textos com posições opostas sobre o mesmo tema")],
        "**Objetivo:** comparar posicionamentos de dois textos sobre o mesmo tema.\n\n**O que facilita:** os títulos já indicam o debate (\"A nova opinião pública\" × \"Uma nova opinião pública. Será?\").\n\n**O que dificulta:** curiosamente, o Texto II (\"Será?\") é o mais otimista e o Texto I, o mais crítico; quem se guia pelo título pode inverter. B e E se apoiam em ideias que aparecem só num dos textos.\n\n**Dados do INEP:** habilidade H22 (relacionar, em diferentes textos, opiniões, temas e recursos linguísticos); dificuldade mediana (cerca de 595 pontos). Segundo dados divulgados pela Memorize, cerca de 33% acertaram.",
        "Organize um debate com dois grupos, cada um defendendo a posição de um dos textos com exemplos recentes (campanhas de solidariedade, cancelamentos, notícias falsas). Ao final, peça que cada aluno escreva um parágrafo com a própria posição.",
        "A regulação das plataformas digitais e o combate à desinformação estão no centro do debate político brasileiro, com discussões no Congresso e no STF sobre a responsabilidade das redes pelos conteúdos publicados.",
        recp("opiniao_publica", "midias_sociais", "mem33"),
        (MEM.format(n=33), INEP)),
    "34": mc(
        "Campanha (de uma faculdade de comunicação) com a foto de um **homem negro, descalço, sentado num lugar pobre**, segurando um papelão com a frase **\"Atriz é vista atravessando a rua\"**. Embaixo: **\"O problema não é o que vira notícia, mas o que deixa de ser\"**.\n\nA pergunta: ao combinar anúncio e manchete de notícia, o que o autor pretende?",
        "A manchete no papelão imita as notícias de celebridade, que transformam algo banal (atravessar a rua) em notícia. Ela aparece nas mãos de alguém cuja realidade de pobreza **não vira notícia**. O contraste e a frase final **criticam a superficialidade** das notícias nos veículos de comunicação. Resposta **C**.",
        {"A": "O anúncio não celebra a variedade de informações; critica a escolha do que é noticiado.",
         "B": "É o contrário: o anúncio mostra a distância entre o mundo das celebridades e a realidade de quem é ignorado.",
         "D": "O homem na foto é parte do recado, mas o objetivo não é mostrar a inclusão de pessoas pobres em campanhas publicitárias; é criticar o jornalismo.",
         "E": "A crítica é às **notícias**, não à responsabilidade social dos anúncios."},
        "Em textos que juntam imagem e frase, busque o **contraste**: aqui, notícia banal × realidade ignorada. A frase final explica o contraste.",
        [rec("mem34", "correta", "Memorize Vestibular"), rec("imprensa_br", "analise")],
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Anúncio que imita manchete para criticar o jornalismo de celebridades"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Contraste entre a foto e a manchete no papelão")],
        "**Objetivo:** reconhecer posições críticas aos usos sociais dos meios de comunicação.\n\n**O que facilita:** a frase final explica o anúncio.\n\n**O que dificulta:** quase nada; D é uma leitura literal da foto.\n\n**Dados do INEP:** habilidade H4 (reconhecer posições críticas aos usos sociais das linguagens e dos sistemas de comunicação); facílima (cerca de 450 pontos). Segundo dados divulgados pela Memorize, cerca de 67% acertaram.",
        "Peça que os alunos tragam as manchetes mais lidas de um portal de notícias num dia e classifiquem: quantas são sobre celebridades? Quantas sobre problemas da comunidade? Depois, cada grupo cria um cartaz no mesmo estilo do anúncio.",
        "Pesquisas sobre consumo de notícias mostram que muitos brasileiros se informam pelas redes sociais, onde algoritmos tendem a priorizar conteúdos que geram cliques, como fofocas e escândalos.",
        recp("imprensa_br", "mem34"),
        (MEM.format(n=34), INEP)),
    "35": mc(
        "Soneto \"O corrupião\", de Augusto dos Anjos. O eu lírico fala com um pássaro **preso numa gaiola**: lá fora há \"atmosfera livre\", mas o corrupião **não tem mais \"a ânsia de alto voar\"**; põe-se a assobiar \"a gargalhada da última derrota\". \"A gaiola aboliu tua vontade.\" E conclui: **\"Tu somente ainda és igual a mim. / Continua a comer teu milho alpiste. / Foi este mundo que me fez tão triste, / Foi a gaiola que te pôs assim!\"**.\n\nA pergunta: o que a imagem e o comportamento do pássaro metaforizam?",
        "O pássaro **desistiu de voar**: perdeu a vontade, aceita a gaiola e \"continua a comer\" o que lhe dão. O eu lírico se vê nele (\"és igual a mim\"): o mundo o deixou triste como a gaiola deixou o pássaro. O comportamento do corrupião metaforiza a **resignação diante das privações do dia a dia**. Resposta **E**.",
        {"A": "O eu lírico está triste, mas a causa apontada é o mundo que o aprisiona, não a solidão.",
         "B": "É o contrário: o pássaro não se revolta; assobia \"a gargalhada da última derrota\" e aceita a gaiola.",
         "C": "O poema opõe a gaiola à natureza livre, mas a pergunta é sobre o que o **comportamento** do pássaro representa: a aceitação da prisão.",
         "D": "\"Escaveirado\" descreve a magreza do pássaro, não a velhice; o poema não fala de envelhecimento."},
        "Pergunte: o que o pássaro **faz**? Não voa, assobia a derrota, come o alpiste. Depois veja com quem o eu lírico se compara (\"igual a mim\").",
        [rec("mem35", "correta", "Memorize Vestibular"), rec("augusto_anjos", "enunciado")],
        [cl(POR, LIT, GEN, "Soneto O corrupião: o pássaro na gaiola como metáfora da resignação"),
         cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Augusto dos Anjos: vocabulário científico e pessimismo no Pré-Modernismo")],
        "**Objetivo:** interpretar a metáfora central de um soneto.\n\n**O que facilita:** o eu lírico explicita a comparação (\"és igual a mim\").\n\n**O que dificulta:** o vocabulário é difícil (criptógama, úsnea, cerebelo, éter) e C usa uma oposição real do poema (gaiola × liberdade).\n\n**Dados do INEP:** habilidade H17 (reconhecer valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional); dificílima (cerca de 670 pontos). Segundo dados divulgados pela Memorize, só cerca de 28% acertaram.",
        "Leia o soneto em voz alta e peça que os alunos sublinhem os verbos ligados ao pássaro (\"não tens mais\", \"pões-te a assobiar\", \"continua a comer\"). Depois discutam: quais são as \"gaiolas\" que levam as pessoas à resignação hoje?",
        "Augusto dos Anjos publicou um único livro em vida, *Eu* (1912), e continua sendo um dos poetas mais lidos e estranhos da literatura brasileira, pelo vocabulário científico e pelo pessimismo.",
        recp("augusto_anjos", "mem35"),
        (MEM.format(n=35), INEP)),
}

salvar(PROVA, F)

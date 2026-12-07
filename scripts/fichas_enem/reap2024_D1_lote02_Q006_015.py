#!/usr/bin/env python3
"""ENEM 2024, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_reaplicacao_D1_CD1"
LP, EF, ART = "Língua Portuguesa", "Educação Física", "Artes"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ET = "Estudo do texto"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
COES = "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto"
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-1-questao-{n}"

for n in range(6, 16):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2024 PPL)", MEM.format(n=n), "comentario")
novo("assaad6", "Questão 6 Enem 2024 PPL: resolução comentada (caderno azul)", "https://plataformaassaad.com.br/questao-06-caderno-azul-do-enem-2024-ppl-dia-1/", "comentario")
novo("igual_desigual", "Análise do poema \"Igual-Desigual\" (blog Só Língua e Literatura)", "http://solinguaeliteratura.blogspot.com/2013/12/analise-do-poema-igual-desigual.html", "artigo")
novo("murilo", "Murilo Mendes", "https://pt.wikipedia.org/wiki/Murilo_Mendes", "wikipedia")
novo("idade_serrote", "A Idade do Serrote: encaminhamento de uma leitura (Revista Criação & Crítica, USP)", "https://revistas.usp.br/criacaoecritica/article/view/46785/50549", "artigo")
novo("podcast", "Podcast", "https://pt.wikipedia.org/wiki/Podcast", "wikipedia")
novo("funcoes_be", "Funções da linguagem (Brasil Escola)", "https://brasilescola.uol.com.br/gramatica/funcoes-linguagem.htm", "artigo")
novo("conativa_be", "Função conativa (Brasil Escola)", "https://brasilescola.uol.com.br/gramatica/funcao-conativa-linguagem.htm", "artigo")
novo("joao_rio", "João do Rio", "https://pt.wikipedia.org/wiki/Jo%C3%A3o_do_Rio", "wikipedia")
novo("alma_ruas", "A alma encantadora das ruas (texto integral, Wikisource)", "https://pt.wikisource.org/wiki/A_Alma_Encantadora_das_Ruas", "apostila")
novo("nogueira_bosi", "Saúde Coletiva e Educação Física: distanciamentos e interfaces (Ciência & Saúde Coletiva, SciELO)", "https://www.scielo.br/j/csc/a/8c6KXJxMmyd4g7qHgjvbyBQ/?lang=pt", "artigo")
novo("por_do_sol", "Conto \"Venha ver o pôr do sol\", de Lygia Fagundes Telles: resumo e análise (Cultura Genial)", "https://www.culturagenial.com/conto-venha-ver-o-por-do-sol-de-lygia-fagundes-telles/", "artigo")
novo("g1_licenca", "Licença-paternidade: entenda o que diz a lei e por que o assunto voltou à tona (g1)", "https://g1.globo.com/trabalho-e-carreira/noticia/2023/12/15/licenca-paternidade-entenda-o-que-diz-a-lei-e-por-que-o-assunto-voltou-a-tona.ghtml", "artigo")
novo("perto_coracao", "Perto do Coração Selvagem", "https://pt.wikipedia.org/wiki/Perto_do_Cora%C3%A7%C3%A3o_Selvagem", "wikipedia")
novo("clarice", "Clarice Lispector", "https://pt.wikipedia.org/wiki/Clarice_Lispector", "wikipedia")

F = {
    "6": mc(
        "Poema \"Igual-Desigual\", de Carlos Drummond de Andrade. Quase todo o poema é uma longa lista de versos com o mesmo molde: \"Todos os [X] são iguais\" (quadrinhos, filmes, best-sellers, campeonatos, partidos, guerras, fomes, amores...). No fim, vem a quebra: \"Contudo, o homem não é igual a nenhum outro homem [...] Todo ser humano é um estranho ímpar.\"\n\nA pergunta: que recurso coesivo, usado com intenção estilística, faz o poema avançar?",
        "O poema progride pela **repetição da mesma estrutura sintática**: quantificador (\"todos os\", \"todas as\") + substantivo + \"são iguais\". Esse paralelismo vai acumulando exemplos e cria uma expectativa de que **tudo** é igual. Por isso o fecho tem tanta força: o \"Contudo\" quebra o molde justamente para dizer que o ser humano é único. Resposta **D**.",
        {"A": "Só há um marcador de contraste no poema, o \"Contudo\" do final. Ele é importante, mas aparece uma vez; não é o que faz o poema avançar verso a verso.",
         "B": "Os itens da lista vêm de áreas muito diferentes (arte, política, guerra, amor). O que os une não é o sentido, e sim a **forma** igual da frase.",
         "C": "A oposição igual/desigual está no título e no fecho, mas é pontual. O corpo do poema repete \"iguais\", sem palavras de sentido oposto lado a lado.",
         "E": "O que se repete é o predicativo \"iguais\", não qualificadores diferentes. A variedade está nos substantivos, e a estrutura fica a mesma."},
        "Quando um poema repete **o mesmo molde de frase**, pense em paralelismo (ou anáfora). Depois, procure **onde o molde se quebra**: ali costuma estar a ideia principal.",
        [rec("mem6", "analise", "Memorize Vestibular"), rec("assaad6", "correta", "Plataforma Assaad")],
        [cl(LP, ALP, COES, "Paralelismo sintático como recurso de progressão em \"Igual-Desigual\" (Drummond)"),
         cl(LP, LIT, GEN, "Enumeração e quebra final no poema de Drummond")],
        "**Objetivo:** identificar o paralelismo sintático como recurso de coesão e de progressão temática.\n\n**O que facilita:** a repetição é muito visível.\n\n**O que dificulta:** separar coesão **sintática** (a forma) de relação **semântica** (B) ou de qualificação (E).\n\n**Dados do INEP:** habilidade H18; fácil (nota 525).",
        "Peça que cada aluno escreva cinco versos no molde \"Todos os ___ são iguais\" sobre o próprio cotidiano e termine com um verso que quebre o padrão. Depois, leiam em voz alta e discutam o efeito da quebra.",
        "Algoritmos de redes sociais tendem a mostrar conteúdos parecidos, o que alimenta a sensação de que \"tudo é igual\". O poema pode abrir uma conversa sobre bolhas de informação e sobre o que nos torna únicos.",
        recp("mem6", "assaad6"),
        (MEM.format(n=6), "https://plataformaassaad.com.br/questao-06-caderno-azul-do-enem-2024-ppl-dia-1/", "http://solinguaeliteratura.blogspot.com/2013/12/analise-do-poema-igual-desigual.html")),
    "7": mc(
        "Trecho de \"Prima Julieta\", de Murilo Mendes, do livro de memórias *A idade do serrote*. O narrador lembra a prima: o andar lento, os braços brancos, o cabelo louro com reflexos metálicos, as ancas, os olhos verde-azulados que \"borboleteavam\", a voz rouca.\n\nO comando explica que os textos se organizam conforme o objetivo (narrar, descrever, argumentar, explicar, instruir) e pergunta: que sequência textual predomina no trecho?",
        "O trecho não conta uma sucessão de fatos; ele **constrói a imagem** de Julieta. Os verbos são de estado ou de hábito (\"irradiava\", \"caminhava\"), e há muitos **atributos percebidos pelos sentidos**: o que se vê (cabelo, olhos, braços), o que se ouve (a voz). É uma **sequência descritiva**, feita a partir das impressões do narrador. Resposta **D**.",
        {"A": "Não há informação objetiva: as impressões são subjetivas (\"deusa\", \"fascínio singular\").",
         "B": "Não há instruções, imperativos nem ensinamento de comportamento.",
         "C": "É a mais tentadora, porque o livro é de memórias e o texto diz \"quando a conheci\". Mas não há fatos encadeados no tempo; o trecho para para mostrar como ela era.",
         "E": "Há admiração, mas não há tese nem tentativa de convencer o leitor."},
        "Para descobrir a sequência, pergunte **o que os verbos fazem**: verbos de ação em sequência = narração; estado e características = descrição; tese e razões = argumentação.",
        [rec("murilo", "enunciado"), rec("idade_serrote", "C"), rec("mem7", "analise", "Memorize Vestibular")],
        [cl(LP, ET, "modos de organização da composição textual", "Sequência descritiva em texto memorialístico de Murilo Mendes"),
         cl(LP, LIT, REP, "Retrato sensorial de personagem em A idade do serrote")],
        "**Objetivo:** reconhecer a sequência textual predominante.\n\n**O que facilita:** o próprio enunciado explica os tipos de sequência.\n\n**O que dificulta:** o gênero memorialístico puxa para \"narrativa\" (C).\n\n**Dados do INEP:** habilidade H1; facílima (nota 475).",
        "Peça que os alunos descrevam uma pessoa marcante da infância usando só o que viam e ouviam, sem contar acontecimentos. Depois, troquem os textos e identifiquem verbos de estado e adjetivos.",
        "Livros de memórias e autobiografias seguem entre os gêneros mais lidos; muitos misturam narração e descrição, como o de Murilo Mendes.",
        recp("murilo", "idade_serrote"),
        (MEM.format(n=7), "https://pt.wikipedia.org/wiki/Murilo_Mendes", "https://revistas.usp.br/criacaoecritica/article/view/46785/50549")),
    "8": mc(
        "Ilustração a lápis de Al Margen, artista argentino que questiona padrões da sociedade, intitulada *Os defeitos da sociedade* (2016). Na imagem: uma figura humana careca **sai de dentro de uma flor** (como um botão que se abre) e olha para cima. Acima dela voa um **olho com asas**. Bolhas flutuam entre o olho e o rosto. Sobre a cabeça da figura há uma fatia de pão atravessada por um espeto com objetos (uma bola, um dado).\n\nA pergunta: que práticas sociais a ilustração sintetiza?",
        "Leia os símbolos:\n- o **olho alado**, que paira sobre a figura, representa o **olhar dos outros**, a **visibilidade**;\n- a figura que **brota de uma flor** e se oferece a esse olhar expressa o **desejo** de ser vista;\n- o conjunto onírico, com objetos de consumo e de jogo (pão, dado), remete ao **imaginário social**, ao que a sociedade valoriza.\n\nSó a alternativa D junta as três ideias: **visibilidade, imaginário social e desejo**. Resposta **D**.",
        {"A": "É a leitura mais imediata, mas não há celular, tela ou rede social na imagem. A alternativa restringe a cena a um meio que não aparece.",
         "B": "Não há corpo idealizado sendo comparado a um padrão de beleza; a figura é estilizada e não há modelo a imitar.",
         "C": "Gênero não é tema da imagem: a figura não tem marcas de gênero destacadas, e não há linguagem verbal.",
         "E": "A figura está **saindo** da flor, exposta ao olhar, e não presa. A imagem não fala de clausura como proteção."},
        "Em imagem simbólica, liste **cada elemento** (olho, asas, flor, objetos) e o que ele costuma representar. Depois, escolha a alternativa que dá conta do **conjunto**, não de um elemento só.",
        [rec("mem8", "analise", "Memorize Vestibular")],
        [cl(ART, "Produção e recepção de textos artísticos", "Artes Visuais", "Ilustração surrealista de Al Margen sobre visibilidade e desejo"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Leitura de símbolos em ilustração")],
        "**Objetivo:** interpretar uma obra visual simbólica em relação a práticas sociais.\n\n**O que facilita:** o olho alado é um símbolo forte de \"ser visto\".\n\n**O que dificulta:** muito. A alternativa certa é abstrata, e A (redes sociais) é mais concreta e atraente. A imagem é ambígua e exige ler vários símbolos juntos.\n\n**Dados do INEP:** habilidade H13; classificada como \"impossível\" (nota 743), a mais difícil desta área na prova.\n\n**Fontes:** não achamos página de referência sobre o artista; a ficha se apoia na leitura da imagem e na resolução da Memorize.",
        "Projete a imagem sem o enunciado e peça que cada aluno escreva três palavras que ela sugere. Agrupem as palavras na lousa: quantas falam de olhar, de desejo, de sociedade? Depois apresentem as alternativas e discutam por que a mais concreta (A) é tentadora mas incompleta.",
        "O debate sobre a busca por visibilidade (curtidas, visualizações, fama instantânea) é atual e aparece em pesquisas sobre saúde mental de jovens. A obra permite discutir o tema sem reduzi-lo às redes sociais.",
        recp("mem8"),
        (MEM.format(n=8),)),
    "9": mc(
        "Trecho da *Revista Arco* (UFSM) sobre o **podcast**: arquivo de áudio que pode ser inserido em **várias plataformas**, com temas diversos (política, ciência...). Tem marcas do rádio (entrevistas, mesa-redonda, reportagens, documentários), mas **não tem estrutura fixa**: cada episódio pode ser feito de um jeito. O texto chama o podcast de produto **híbrido** e **flexível**.\n\nA pergunta: qual o diferencial do podcast em relação a outras mídias?",
        "Junte as pistas: no **acesso**, ele está em várias plataformas e traz conteúdos de todo tipo; na **produção**, não tem formato fixo e pode ser contado de diferentes maneiras. O texto resume: híbrido e flexível. Isso é **versatilidade na produção e no acesso a diferentes conteúdos**. Resposta **A**.",
        {"B": "O texto diz o contrário: o podcast tem marcas do rádio, mas **não segue** a estrutura fixa dos formatos tradicionais.",
         "C": "Política e ciência são só exemplos de temas, e o aprofundamento é chamado de \"outro benefício\", não de diferencial.",
         "D": "O texto não fala do tamanho do público. \"Diversificado\" qualifica as **opções** de conteúdo, não a audiência.",
         "E": "Registro coloquial não é mencionado."},
        "Quando o texto resume tudo em um adjetivo (\"flexível\", \"híbrido\"), procure a alternativa que diz **a mesma coisa com outras palavras**.",
        [rec("podcast", "enunciado"), rec("mem9", "analise", "Memorize Vestibular")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Podcast como mídia híbrida e flexível"),
         cl(LP, ET, "modos de organização da composição textual", "Texto expositivo de divulgação sobre mídia")],
        "**Objetivo:** identificar a característica central de um gênero digital apresentada em texto expositivo.\n\n**O que facilita:** o texto termina com \"híbrido\" e \"flexível\".\n\n**O que dificulta:** C usa trechos reais do texto (temas, aprofundamento).\n\n**Dados do INEP:** habilidade H30; fácil (nota 513).",
        "Divida a turma em grupos para gravar um episódio curto de podcast sobre um tema da escola, cada grupo num formato diferente (entrevista, debate, reportagem). Depois comparem: o que muda e o que permanece igual?",
        "O Brasil está entre os países com mais ouvintes de podcast, e o formato virou ferramenta comum em jornalismo, divulgação científica e educação.",
        recp("podcast"),
        (MEM.format(n=9), "https://pt.wikipedia.org/wiki/Podcast")),
    "10": mc(
        "Anúncio publicitário (*Folha de S. Paulo*, 2021). Na imagem, uma mulher com óculos de realidade aumentada toca uma interface holográfica. Frase em destaque: \"Vamos criar juntos o próximo nível?\". Texto abaixo: \"Somos únicos, somos muitos, somos diferentes do que éramos ontem. [...] Juntos, estamos desenhando soluções que estão transformando o amanhã. Fale com nossos especialistas ou conheça as soluções para sua empresa.\"\n\nA pergunta: qual trecho reúne **ao mesmo tempo** marcas das funções **conativa** e **emotiva**?",
        "Relembre:\n- **função emotiva**: centrada no emissor (marcas de 1ª pessoa, opinião, sentimento);\n- **função conativa**: centrada no receptor (perguntas, convites, imperativos dirigidos ao leitor).\n\nEm \"**Vamos** criar juntos o próximo nível**?**\", o \"vamos\" (1ª pessoa do plural) inclui a empresa que fala (emotiva), e a **pergunta-convite** se dirige ao leitor, chamando-o a participar (conativa). É o único trecho com as duas marcas. Resposta **A**.",
        {"B": "\"Somos diferentes...\" tem marca da 1ª pessoa (emotiva), mas não se dirige ao leitor.",
         "C": "\"Juntos, estamos desenhando\" também está na 1ª pessoa e é afirmação, sem apelo ao leitor.",
         "D": "\"que estão transformando o amanhã\" está na 3ª pessoa e fala das soluções; não tem nem o emissor nem o leitor em destaque.",
         "E": "É a armadilha: \"conheça\" é imperativo, claramente conativo. Mas falta a marca do emissor; não há 1ª pessoa no trecho."},
        "Palavra-chave no comando: **\"concomitantemente\"**. Quando a questão pede duas funções juntas, elimine os trechos que só têm uma.",
        [rec("funcoes_be", "correta"), rec("conativa_be", "E"), rec("mem10", "analise", "Memorize Vestibular")],
        [cl(LP, FUN, "Funções da linguagem", "Funções conativa e emotiva no mesmo trecho de anúncio"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Linguagem publicitária: convite inclusivo com \"vamos\"")],
        "**Objetivo:** reconhecer a coexistência de duas funções da linguagem num mesmo enunciado.\n\n**O que facilita:** o conceito de função conativa é muito estudado.\n\n**O que dificulta:** E é conativa \"de livro\", e quem não presta atenção ao \"concomitantemente\" para nela. Também é preciso perceber que o \"vamos\" carrega a voz do emissor.\n\n**Dados do INEP:** habilidade H19; dificílima (nota 683).",
        "Leve anúncios de revistas e peça que os alunos marquem de uma cor as marcas de 1ª pessoa e de outra os apelos ao leitor (2ª pessoa, imperativo, pergunta). Quais trechos têm as duas cores?",
        "Tecnologias como realidade aumentada e inteligência artificial são frequentes em campanhas publicitárias que vendem a ideia de \"futuro construído junto\" com o cliente.",
        recp("funcoes_be", "conativa_be"),
        (MEM.format(n=10), "https://brasilescola.uol.com.br/gramatica/funcoes-linguagem.htm")),
    "11": mc(
        "Trecho de \"A rua\", de João do Rio (*A alma encantadora das ruas*). O narrador diz que a rua **nasce como o homem**, \"do soluço, do espasmo\"; que há **suor humano na argamassa** do calçamento; que cada casa é fruto do **esforço exaustivo** de muitos; que pedreiros e canteiros cantam, suados, uma melodia triste. Por sentir essa \"miséria da criação\", a rua seria a mais igualitária e niveladora das obras humanas.\n\nA pergunta: que imagem de rua as metáforas constroem?",
        "Todas as metáforas apontam para o mesmo lugar: o **trabalho físico** de quem constrói. Suor na argamassa, esforço exaustivo, pedreiros cantando cansados. A rua é apresentada como **produto do trabalho humano coletivo**, que forma a cidade. Resposta **E**: a dinâmica do trabalho na constituição do espaço urbano.",
        {"A": "O texto fala da rua como igualitária e niveladora, não como lugar de disputa por posição social.",
         "B": "Não há mudança cultural ao longo do tempo; o texto fala da origem da rua.",
         "C": "Há dor e cansaço, mas não um conflito entre emoções diferentes.",
         "D": "O canto dos pedreiros é um detalhe que ilustra o cansaço do trabalho; não é tema de tradição musical."},
        "Diante de várias metáforas, pergunte: **o que elas têm em comum?** A resposta é o fio que liga todas, não um detalhe chamativo.",
        [rec("joao_rio", "enunciado"), rec("alma_ruas", "correta"), rec("mem11", "analise", "Memorize Vestibular")],
        [cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Metáforas do trabalho na crônica \"A rua\", de João do Rio"),
         cl(LP, LIT, REP, "Crônica urbana do Rio de Janeiro no início do século XX")],
        "**Objetivo:** interpretar metáforas e relacioná-las ao sentido global do texto.\n\n**O que facilita:** as imagens de suor e esforço se repetem.\n\n**O que dificulta:** a linguagem é rebuscada (\"melopeia\", \"frontarias\", \"canteiros\" no sentido de quem trabalha a pedra), e D se apoia num detalhe real.\n\n**Dados do INEP:** habilidade H16; difícil (nota 652).",
        "Peça que os alunos fotografem uma rua do bairro e escrevam, à moda de João do Rio, quem a construiu e quem a mantém. Discuta a palavra \"canteiro\" (quem lavra a pedra) e outras profissões invisíveis da cidade.",
        "O livro de João do Rio, de 1908, é considerado um marco da crônica urbana brasileira. A discussão sobre quem constrói a cidade e quem tem direito a ela segue atual nos debates sobre moradia e trabalho.",
        recp("joao_rio", "alma_ruas"),
        (MEM.format(n=11), "https://pt.wikipedia.org/wiki/Jo%C3%A3o_do_Rio", "https://pt.wikisource.org/wiki/A_Alma_Encantadora_das_Ruas")),
    "12": mc(
        "Trecho de artigo de Nogueira e Bosi (*Ciência & Saúde Coletiva*, 2017). A partir de 1980, as academias passaram a ser divulgadas como essenciais à saúde, numa visão **médica, individual e de consumo**. Os autores chamam de **limitado** o modelo que liga atividade física a saúde só pelo controle de riscos e pelo ajuste do indivíduo à sociedade capitalista. Defendem pensar a saúde de forma **complexa e multidimensional**, relacionando educação, trabalho, lazer e práticas corporais, em favor da **população toda**.\n\nA pergunta: segundo o texto, a relação entre exercício e saúde deve resultar em quê?",
        "O texto critica a visão estreita (exercício = prevenção de doenças, aptidão física, academia) e propõe um olhar **amplo**: saúde depende de educação, trabalho, lazer e condições de vida de **toda a população**. A alternativa que expressa isso é a **reflexão sobre os múltiplos fatores necessários para condições sociais mais justas**. Resposta **E**.",
        {"A": "Ligar exercício à prevenção de doenças é a visão médica de controle de riscos que o texto chama de limitada.",
         "B": "É a armadilha mais forte: usa palavras do texto (estilo de vida, capitalismo), mas descreve justamente o modelo **criticado**, não a proposta dos autores.",
         "C": "A causalidade simples \"mais aptidão física = mais saúde\" é a ideia que o texto questiona.",
         "D": "As academias são o ponto de partida da crítica, não algo a ser valorizado."},
        "Em texto crítico, separe **o que o autor critica** do **que ele propõe**. Alternativas com palavras do texto podem estar descrevendo o lado criticado.",
        [rec("nogueira_bosi", "enunciado"), rec("mem12", "analise", "Memorize Vestibular")],
        [cl(EF, "Estudo das práticas corporais", "exercício físico e saúde", "Crítica à visão biomédica e individual de saúde nas academias"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Texto acadêmico: crítica a um modelo e proposta alternativa")],
        "**Objetivo:** compreender a crítica a uma concepção individualizante de saúde e a proposta de saúde coletiva.\n\n**O que facilita:** o texto diz claramente que o modelo é \"limitado\".\n\n**O que dificulta:** muito. B, A e C são formulações do senso comum sobre exercício e saúde e usam vocabulário do texto; o aluno precisa perceber que elas descrevem o lado criticado. A linguagem acadêmica também pesa.\n\n**Dados do INEP:** habilidade H10; dificílima (nota 705).",
        "Faça um mapa com a turma: o que, além do exercício, influencia a saúde de uma pessoa? (moradia, saneamento, tempo livre, renda, transporte). Depois discuta: uma academia barata resolve? Ligue ao conceito de determinantes sociais da saúde.",
        "A Organização Mundial da Saúde trabalha com o conceito de determinantes sociais da saúde, e políticas públicas como academias ao ar livre e programas de lazer comunitário tentam ampliar o acesso à atividade física para além das academias pagas.",
        recp("nogueira_bosi"),
        (MEM.format(n=12), "https://www.scielo.br/j/csc/a/8c6KXJxMmyd4g7qHgjvbyBQ/?lang=pt")),
    "13": mc(
        "Trecho do conto \"Venha ver o pôr do sol\", de Lygia Fagundes Telles (livro *Antes do baile verde*). Um casal caminha por um cemitério abandonado. O **mato** \"dominava tudo\", \"subira pelas sepulturas\", \"infiltrara-se ávido\" pelos mármores, como se quisesse cobrir os vestígios da morte. Os passos soam como \"uma estranha música\" de folhas secas trituradas. Ela, \"amuada, mas obediente\", olha os medalhões de retratos.\n\nA pergunta: de onde vem a expressividade do trecho?",
        "O trecho constrói o ambiente pelas **sensações**: o mato é **personificado** (dominava, ávido, furioso), o som dos passos vira **música** (imagem sonora), as cores são marcadas (pedregulhos \"esverdinhados\", medalhões \"pálidos\"). É uma **descrição impressionista**, feita de impressões sensoriais, e não um inventário objetivo do cemitério. Resposta **C**.",
        {"A": "Há uma comparação (\"como uma estranha música\"), mas é um recurso pontual dentro da descrição. Não é o procedimento que organiza o trecho.",
         "B": "A personagem não muda: está \"amuada, mas obediente\" o tempo todo.",
         "D": "O ambiente sugere morte, mas o narrador não faz reflexão explícita sobre a finitude humana.",
         "E": "A natureza aqui é **violenta** e invasora (\"violenta força de vida\"), não tranquila e bucólica."},
        "\"Impressionista\" em literatura = descrição feita de **impressões dos sentidos** (cores, sons, luz). Procure adjetivos sensoriais e personificações.",
        [rec("por_do_sol", "enunciado"), rec("mem13", "analise", "Memorize Vestibular")],
        [cl(LP, LIT, GEN, "Descrição impressionista do cemitério em conto de Lygia Fagundes Telles"),
         cl(LP, LIT, REP, "Personificação e imagem sonora na construção do espaço narrativo")],
        "**Objetivo:** reconhecer o procedimento descritivo que dá expressividade ao trecho.\n\n**O que facilita:** o trecho é quase todo descrição do espaço.\n\n**O que dificulta:** o termo \"impressionista\" pode ser desconhecido, e A aponta um recurso que existe no texto.\n\n**Dados do INEP:** habilidade H16; difícil (nota 661).",
        "Leia o conto inteiro com a turma (é curto) e, depois, volte a este trecho: como a descrição do cemitério prepara o desfecho? Peça que os alunos sublinhem palavras ligadas a sons, cores e movimento.",
        "Lygia Fagundes Telles (1918-2022) foi uma das contistas mais importantes da literatura brasileira; \"Venha ver o pôr do sol\" é um de seus contos mais lidos nas escolas.",
        recp("por_do_sol"),
        (MEM.format(n=13), "https://www.culturagenial.com/conto-venha-ver-o-por-do-sol-de-lygia-fagundes-telles/")),
    "14": mc(
        "Reportagem \"Dá licença!\" (revista *Pais e Filhos*, 2024). A licença-paternidade de **cinco dias** foi criada pela Constituição de 1988 e ainda dependia de lei do Congresso para ser regulamentada. Um jornalista de um coletivo a favor da licença estendida pergunta: se ela é \"menor do que o Carnaval\", qual a mensagem? Especialistas dizem que uma licença maior traz **pais mais participativos**, **crianças com melhor desempenho escolar**, **mães com mais chance na carreira** e **empresas com mais retenção e produtividade**.\n\nA pergunta: que estratégia o texto usa para convencer o leitor?",
        "O peso do argumento está no último parágrafo: uma **lista de consequências positivas** de uma licença maior, para a família (pais, filhos, mães) e para o trabalho (carreira das mães, empresas). Convencer mostrando vantagens é o **argumento por consequência**. Resposta **E**.",
        {"A": "Quem fala no texto é um **jornalista** de um coletivo, não um especialista jurídico.",
         "B": "O texto diz que a lei ainda precisava ser feita, mas não sugere mudanças específicas na legislação.",
         "C": "O texto só cita o artigo da Constituição; não descreve regulamentações de empresas.",
         "D": "O coletivo aparece só como origem de uma fala; o argumento central não é a ação dele."},
        "Para achar a estratégia argumentativa, pergunte: **que tipo de razão** o texto dá? Dados? Autoridade? Exemplos? Consequências?",
        [rec("g1_licenca", "enunciado"), rec("mem14", "analise", "Memorize Vestibular")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Argumento por consequência: benefícios da licença-paternidade"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Reportagem de revista com finalidade persuasiva")],
        "**Objetivo:** identificar a estratégia argumentativa principal.\n\n**O que facilita:** o último parágrafo é uma lista clara de benefícios.\n\n**O que dificulta:** quase nada; A e D se apoiam em elementos presentes (a fala, o coletivo), mas não são o argumento.\n\n**Dados do INEP:** habilidade H24; facílima (nota 470).",
        "Peça que os alunos pesquisem a licença-paternidade em outros países e montem uma tabela. Depois, escrevam um parágrafo argumentativo usando outra estratégia (dados comparativos, por exemplo) e comparem com a do texto.",
        "A regulamentação da licença-paternidade foi discutida no STF e no Congresso depois desta reportagem; a reportagem do g1 indicada nos recursos explica por que o tema voltou ao debate. Vale pesquisar a situação legal atual antes de usar a questão em aula.",
        recp("g1_licenca"),
        (MEM.format(n=14), "https://g1.globo.com/trabalho-e-carreira/noticia/2023/12/15/licenca-paternidade-entenda-o-que-diz-a-lei-e-por-que-o-assunto-voltou-a-tona.ghtml")),
    "15": mc(
        "Trecho do romance *Perto do coração selvagem*, de Clarice Lispector. A personagem sente dentro de si \"um animal perfeito\" que tem receio de soltar. Percebe que ainda quer agradar e ser amada por alguém poderoso, como a tia morta, para depois \"pisá-la\". Lembra uma frase: \"a bondade me dá ânsias de vomitar\". E compara a **bondade** a **carne crua guardada há muito tempo**, que não apodrece de vez porque é **refrescada e temperada** de vez em quando, para se conservar \"morna e quieta\".\n\nA pergunta: de que a personagem toma consciência?",
        "A chave é a imagem da carne. Uma bondade que só se mantém porque é **refrescada e temperada** de tempos em tempos é uma bondade **artificial**, mantida por aparência. A personagem percebe que muitas vezes se é \"bom\" para agradar e conviver, escondendo o \"animal\" verdadeiro que se tem dentro. É a **dissimulação praticada em nome da convivência**. Resposta **C**.",
        {"A": "A personagem não fala de agir só em benefício próprio; ela percebe que a bondade é fingida para agradar aos outros, o que é diferente de egoísmo.",
         "B": "Não há violência sofrida por membros da família; \"pisá-la\" é um desejo da personagem, não um fato narrado.",
         "D": "A tia aparece, mas não há conflito entre gerações desenvolvido.",
         "E": "Ela queria o amor da tia; o texto não mostra desdém pela memória dela."},
        "Em Clarice, as imagens concretas (animal, carne) traduzem ideias abstratas. Pergunte: **o que essa imagem diz sobre o sentimento?**",
        [rec("perto_coracao", "enunciado"), rec("clarice", "dica"), rec("mem15", "analise", "Memorize Vestibular")],
        [cl(LP, LIT, GEN, "Fluxo de consciência e imagem da bondade como carne conservada em Clarice Lispector"),
         cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Romance introspectivo de estreia de Clarice (1943)")],
        "**Objetivo:** interpretar uma imagem metafórica num texto introspectivo.\n\n**O que facilita:** a imagem da carne \"temperada\" é marcante.\n\n**O que dificulta:** o texto é denso e não linear, típico de Clarice; o aluno precisa sair da imagem para a ideia (fingimento social).\n\n**Dados do INEP:** habilidade H17; dificílima (nota 672).",
        "Leia o trecho em voz alta e peça que os alunos desenhem as duas imagens (o animal e a carne). Depois, discutam: em que situações fingimos ser bons para conviver? É sempre ruim?",
        "*Perto do coração selvagem* foi publicado em 1943, quando Clarice tinha 23 anos, e é considerado um marco do romance introspectivo no Brasil.",
        recp("perto_coracao", "clarice"),
        (MEM.format(n=15), "https://pt.wikipedia.org/wiki/Perto_do_Cora%C3%A7%C3%A3o_Selvagem")),
}

salvar(PROVA, F)

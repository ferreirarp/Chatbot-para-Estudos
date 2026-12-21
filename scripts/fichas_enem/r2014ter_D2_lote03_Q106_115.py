#!/usr/bin/env python3
"""ENEM 2014, 3ª aplicação, 2º dia (caderno 6): fichas das questões 106 a 115 (Linguagens)."""
from base import cl, mc, salvar
from r2014ter_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 21/12/2026). Chaves em texto.
# Letra vista nos resumos da Assaad: 106 E, 108 B, 109 D, 110 B, 112 D, 113 D, 115 B (todas = gabarito oficial).
registrar("106", AS + "questao-106-caderno-cinza-enem-2014-terceira-aplicacao-2-dia/")
registrar("108", AS + "?p=41526")
registrar("109", AS + "?p=41527")
registrar("110", AS + "questao-110-caderno-cinza-enem-2014-terceira-aplicacao-2-dia/")
registrar("112", AS + "?p=41773")
registrar("113", AS + "questao-113-caderno-cinza-enem-2014-terceira-aplicacao-2-dia/")
registrar("115", AS + "?p=41776")
# Letra não vista nos resumos das páginas da Assaad.
for k, p in [("107", "41525"), ("111", "41529"), ("114", "41775")]:
    registrar(k, AS + "?p=" + p, sem_letra=True)

EF, ARTES = "Educação Física", "Artes"
TXT = "Estudo do texto"
ESFERAS = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
COR = "Estudo das práticas corporais"
ART = "Produção e recepção de textos artísticos"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
       "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"

F = {
    "106": mc(
        "Peça publicitária: uma **tesoura** cujas lâminas são duas **folhas** de árvore. Abaixo, o endereço \"meiaamazônianão.org.br\" e a pergunta \"**SERÁ?**\". O texto da questão lembra que anúncios unem imagem e texto e querem mudar comportamentos e hábitos.\n\nA pergunta: com o objetivo de persuadir, a que o autor da peça busca levar o leitor?",
        "A tesoura feita de folhas sugere a **floresta sendo cortada**; o nome do site (\"meia Amazônia, não\") recusa a perda de metade da floresta; e o \"Será?\" provoca o leitor a pensar. O objetivo é que o leitor **se conscientize da importância de preservar a Floresta Amazônica**, que interessa a todos. Resposta **E**.",
        {"A": "A peça não fornece argumentos para enfrentar desmatadores; ela quer despertar a consciência do leitor.",
         "B": "A peça é contra o desmatamento, não contra o reflorestamento.",
         "C": "O anúncio não incentiva o leitor a procurar desmatadores.",
         "D": "A peça trata da Amazônia, não de um desmatamento mundial, nem pede que o leitor se defenda."},
        "O que a tesoura feita de folhas está fazendo? E o que o nome do site recusa?",
        recs("106"),
        [cl(POR, TXT, ESFERAS, "Anúncio publicitário de campanha ambiental"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Imagem e texto na persuasão")],
        prof("106",
             "reconhecer o objetivo persuasivo de uma peça publicitária que une imagem e texto.",
             "a imagem da tesoura de folhas é fácil de interpretar.",
             "A e C falam em agir contra os desmatadores, o que pode parecer coerente com uma campanha ambiental."),
        "Peça que a turma crie uma peça curta (imagem e uma frase) sobre um problema ambiental da cidade e explique a estratégia escolhida.",
        "O desmatamento da Amazônia é medido por satélite pelo INPE, nos sistemas Prodes e Deter, e seus números aparecem com frequência no noticiário.",
        recsp("106"),
        fontes("106")),
    "107": mc(
        "Texto de Hass e Garcia (\"Ritmo e Dança\"): a **dança folclórica** desenvolveu-se como parte dos **costumes e tradições de um povo**, é transmitida de geração a geração e tem como principais características a integração, a socialização, o prazer, o divertimento e o respeito às tradições.\n\nA pergunta: como são as danças folclóricas, sendo uma expressão das diferentes manifestações da dança?",
        "Se a dança folclórica nasce dos costumes de um povo e passa de geração a geração, seus gestos e coreografias estão ligados ao **contexto** de quem dança: lembram situações do cotidiano (trabalho, colheita, festas, religiosidade) e expressam a **visão de mundo de uma comunidade**. Resposta **C**.",
        {"A": "Refinamento técnico e coreografias complexas caracterizam danças como o balé; a dança folclórica valoriza a participação da comunidade.",
         "B": "Maracatu, catira, boi-bumbá e baião são danças populares tradicionais, mas funk e hip hop são danças urbanas recentes, de outra origem.",
         "D": "O ritmo e a expressão não são secundários; é por meio deles que a dança carrega seus significados sociais.",
         "E": "O texto diz o contrário: a dança folclórica reforça a integração e as tradições da comunidade, não a massificação."},
        "Segundo o texto, de onde vem a dança folclórica e quem a transmite? Isso aproxima ou afasta a dança da vida da comunidade?",
        recs("107"),
        [cl(EF, COR, "a dança", "Dança folclórica e tradição"),
         cl(ARTES, ART, "Dança", "Dança como expressão cultural de uma comunidade")],
        prof("107",
             "relacionar a dança folclórica ao contexto cultural da comunidade que a pratica.",
             "o texto destaca costumes, tradições e integração social.",
             "B mistura exemplos corretos (maracatu, catira) com danças urbanas (funk, hip hop); o aluno precisa notar a diferença."),
        "Peça que cada grupo pesquise uma dança folclórica da região e apresente que situação da vida cotidiana seus gestos representam.",
        "O frevo e o Complexo Cultural do Bumba meu boi do Maranhão estão registrados pelo Iphan como patrimônio cultural imaterial do Brasil.",
        recsp("107"),
        fontes("107")),
    "108": mc(
        "Trecho de conto de Carlos Drummond de Andrade: o telefone toca. \"— Alô? Quem fala?\" / \"— Como? Com quem deseja falar?\" / \"— Quero falar com o sr. Samuel Cardoso.\" / \"— É ele mesmo. Quem fala, por obséquio?\" / \"— Não se lembra mais da minha voz, seu Samuel? Faça um esforço.\" / \"— Lamento muito, minha senhora, mas não me lembro.\"\n\nA pergunta: pela insistência em manter o contato entre emissor e receptor, que função da linguagem predomina no texto?",
        "A **função fática** é a que se concentra no **canal**: serve para abrir, testar e manter o contato (\"Alô?\", \"Quem fala?\", \"Com quem deseja falar?\"). O diálogo quase não traz informação; os dois só tentam estabelecer a conversa. Resposta **B**.",
        {"A": "A função metalinguística aparece quando a linguagem fala de si mesma (por exemplo, explicar o sentido de uma palavra); não é o caso.",
         "C": "A função referencial transmite informações sobre um assunto; aqui quase nada é informado.",
         "D": "A função emotiva expressa os sentimentos do emissor, o que não predomina no diálogo.",
         "E": "Há um imperativo (\"Faça um esforço\"), típico da função conativa, mas ele aparece uma vez; o que domina é a tentativa de manter o contato."},
        "O que os personagens realmente dizem um ao outro? Eles trocam informações ou só tentam começar a conversa?",
        recs("108"),
        [cl(POR, FUN, "Funções da linguagem", "Função fática"),
         cl(POR, FUN, "Elementos da comunicação", "Canal: diálogo ao telefone")],
        prof("108",
             "identificar a função fática num diálogo centrado no contato.",
             "o próprio enunciado fala em \"manter o contato entre o emissor e o receptor\", definição da função fática.",
             "E pode atrair por causa do imperativo \"Faça um esforço\"."),
        "Peça que a turma reúna exemplos de função fática do dia a dia (\"oi, tudo bem?\", \"tá me ouvindo?\", \"alô\") e discuta por que quase não carregam informação.",
        "Em aplicativos de mensagem, \"oi, sumido\" e \"tá aí?\" cumprem a mesma função fática do \"alô\" ao telefone.",
        recsp("108"),
        fontes("108")),
    "109": mc(
        "Texto de T. Pelegrini: as origens da **capoeira** estão no Brasil escravocrata e no tráfico negreiro. O negro escravizado nunca se submeteu totalmente à violência do branco e criou suas próprias **estratégias de resistência**. A capoeira enfrentou **preconceitos e rejeições** até seu recente reconhecimento como patrimônio pelo Iphan.\n\nA pergunta: até esse reconhecimento, como foi marcada a trajetória social da capoeira?",
        "O texto fala em \"preconceitos e rejeições\". Historicamente, a capoeira foi vista como **vadiagem e desordem**: o Código Penal de 1890 chegou a tratá-la como crime. Essa visão levou à sua **marginalização**, especialmente até a década de 1930, quando começou a ser aceita e ensinada em academias. Resposta **D**.",
        {"A": "O texto fala em preconceito e rejeição, não em apoio do Estado; o reconhecimento oficial é recente.",
         "B": "O texto não diz que o improviso reduziu o impacto da capoeira como resistência.",
         "C": "Durante a maior parte de sua trajetória, a capoeira não teve apoio de instituições oficiais; ao contrário, foi perseguida.",
         "E": "O texto não trata de uma estrutura normativa de regras; trata da resistência e do preconceito."},
        "O texto diz que a capoeira enfrentou o quê antes de ser reconhecida? Como a sociedade via quem jogava capoeira?",
        recs("109"),
        [cl(EF, COR, "as lutas", "Capoeira: resistência e marginalização"),
         cl(EF, COR, "o corpo no mundo dos símbolos e como produção da cultura", "Capoeira como patrimônio cultural")],
        prof("109",
             "reconhecer a marginalização histórica da capoeira, associada à vadiagem e à desordem.",
             "o texto menciona \"preconceitos e rejeições\".",
             "a alternativa correta exige conhecimento histórico (a associação com vadiagem e o marco da década de 1930) que o texto não traz."),
        "Peça que a turma pesquise a trajetória de um mestre de capoeira (por exemplo, Mestre Bimba ou Mestre Pastinha) e o papel das academias no reconhecimento da prática.",
        "O Iphan registrou a roda de capoeira e o ofício dos mestres de capoeira como patrimônio imaterial do Brasil em 2008, e a Unesco inscreveu a roda de capoeira como patrimônio imaterial da humanidade em 2014.",
        recsp("109"),
        fontes("109")),
    "110": mc(
        "Coluna \"Finíssima\" (Ana Maria): uma leitora pergunta \"Quais as regras de etiqueta para o uso de elevadores?\". A colunista responde: \"Adorei a pergunta, darling! **Tem muita gente** que não sabe se comportar no elevador...\" e dá dicas: cumprimentar os presentes, encerrar a conversa no celular antes de entrar, esperar quem está saindo, usar as escadas se estiver com o pet ou com objetos grandes.\n\nA pergunta: qual recurso coloquial do texto constitui um desvio à variedade padrão da língua?",
        "Na norma-padrão, o verbo que indica existência é **haver** (\"Há muita gente que não sabe...\"). O texto usa \"**Tem** muita gente\", forma comum na fala, mas que **desvia da norma-padrão**. Resposta **B**.",
        {"A": "Palavras estrangeiras como \"darling\" e \"pet\" dão tom descontraído, mas não \"afrontam a identidade nacional\"; o empréstimo de palavras é normal nas línguas.",
         "C": "\"Adorei\" é uma forma verbal correta na norma-padrão; expressar emoção não é desvio.",
         "D": "O imperativo (\"anote\", \"cumprimente\") é correto na norma-padrão e comum em textos de instruções, inclusive formais.",
         "E": "\"Bate-papo\" é palavra informal, mas a alternativa julga a gíria como \"inadequada\"; a questão pede um desvio gramatical da norma-padrão."},
        "Como ficaria a frase \"Tem muita gente que não sabe se comportar\" num texto formal?",
        recs("110"),
        [cl(POR, ALP, CTX, "Registro coloquial: \"ter\" no lugar de \"haver\""),
         cl(POR, GRA, "Semântica e sentido das palavras", "Verbo \"haver\" com sentido de existir")],
        prof("110",
             "identificar o uso de \"ter\" por \"haver\" (existir) como desvio da norma-padrão.",
             "o trecho \"Tem muita gente\" está logo no início do texto.",
             "A, C e E apontam marcas de informalidade reais, mas que não são desvios gramaticais ou trazem julgamentos errados.",
             "Observação: o texto da prova traz \"entre a saia rapidamente\" (provavelmente \"entre e saia\"); a ficha não usa esse trecho."),
        "Peça que a turma reescreva a resposta da colunista em registro formal e compare as duas versões.",
        "Colunas de comportamento em revistas e perfis de redes sociais continuam usando linguagem coloquial e palavras em inglês para se aproximar do público.",
        recsp("110"),
        fontes("110")),
    "111": mc(
        "Charge: um **vendedor ambulante**, ao lado de uma banca de CDs e DVDs, ergue um disco e grita: \"**PROGRAMA ANTIPIRATARIA!! 1 É TREI REÁU! 2 É CINCO!**\".\n\nA pergunta: ao analisar as informações visuais e linguísticas da charge, que função ela cumpre?",
        "O humor está na contradição: um \"programa antipirataria\" sendo vendido **pirateado**, num camelô, a preço baixo. A charge sugere que o combate à pirataria **não funciona**, pois até a solução virou produto pirata. Ela **ironiza, com humor, o fracasso** dos esforços do governo contra a pirataria. Resposta **A**.",
        {"B": "A fala do vendedor imita o jeito de falar popular, mas a crítica da charge é ao combate ineficaz à pirataria, não um ataque preconceituoso ao vendedor.",
         "C": "A charge não divulga projetos do governo; ela critica sua falta de resultado.",
         "D": "Não há movimentos populares de apoio ao combate à pirataria na charge.",
         "E": "A charge usa ironia para criticar, não para incentivar o comércio de programas."},
        "O que está sendo vendido pelo camelô? Faz sentido um programa contra pirataria ser vendido assim?",
        recs("111"),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Charge: humor e ironia"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica ao combate à pirataria")],
        prof("111",
             "reconhecer a ironia da charge e sua crítica ao combate à pirataria.",
             "a contradição (programa antipirataria pirateado) é visível.",
             "B pode atrair pela grafia da fala do vendedor (\"trei reáu\"), que alguns leem como preconceito."),
        "Peça que a turma explique, em uma frase, a contradição da charge e depois crie outra charge com a mesma estrutura sobre outro tema.",
        "A pirataria hoje também acontece em sites e aplicativos de transmissão ilegal de filmes, séries e jogos de futebol.",
        recsp("111"),
        fontes("111")),
    "112": mc(
        "Texto da Folha sobre inclusão digital: \"Um programa de inclusão digital com foco na redução de preços favorece mais a indústria do que os usuários. [...] é como afirmar que um indivíduo estará alfabetizado quando ganhar uma caneta.\" Quem fala é **Roberto Aparici**, professor visitante da UFBA, que defende a inclusão com foco na **alfabetização digital**: as pessoas precisam aprender processos mais complexos do que usar teclado e mouse.\n\nA pergunta: para convencer o leitor sobre a inclusão digital, o que o autor faz?",
        "O autor do texto constrói a argumentação com as falas de um **especialista**, apresentado como professor visitante de uma universidade federal. Esse recurso é o **argumento de autoridade**: apoiar-se no **posicionamento de um pesquisador** da área. Resposta **D**.",
        {"A": "A inclusão digital interessa sobretudo a quem não tem acesso à tecnologia, não à população economicamente favorecida.",
         "B": "O texto não ensina a usar recursos de programas de computador.",
         "C": "O texto critica a ideia de que a redução de preços resolve o problema; não informa sobre uma redução recente.",
         "E": "O texto diz o contrário: é preciso ir além do uso do teclado e do mouse."},
        "Quem está falando nas frases entre aspas? Por que o autor do texto escolheu dar voz a essa pessoa?",
        recs("112"),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Argumento de autoridade"),
         cl(POR, DIG, "a função social das novas tecnologias", "Inclusão e alfabetização digital")],
        prof("112",
             "identificar o argumento de autoridade como estratégia de persuasão.",
             "o texto apresenta o professor e sua instituição.",
             "C e E retomam palavras do texto (preços, teclado e mouse) com sentido invertido."),
        "Peça que a turma encontre, numa reportagem recente, uma fala de especialista e discuta como ela reforça (ou não) a tese do texto.",
        "O debate continua: ter celular não garante saber checar informações ou usar serviços públicos on-line, o que hoje se chama letramento digital.",
        recsp("112"),
        fontes("112")),
    "113": mc(
        "Texto de Gilberto Sudré, \"Wiki: liberdade e colaboração\": a internet trouxe ferramentas que permitem não só o **acesso livre** às informações, mas também a **colaboração** entre pessoas no desenvolvimento de um projeto, mesmo distantes. São os **wikis**. \"Entre, leia e participe\": o trabalho colaborativo mostra que \"dois mais dois pode ser cinco ou muito mais\".\n\nA pergunta: para que a ferramenta wiki seria mais adequada?",
        "O wiki serve para que **muitas pessoas escrevam e editem juntas** um mesmo conteúdo on-line. Das opções, a única que é **coletiva e on-line** é a **produção coletiva de um dicionário on-line**. Resposta **D**.",
        {"A": "Trabalho individual é o contrário da colaboração que define o wiki.",
         "B": "Imprimir textos não depende de colaboração nem de um wiki.",
         "C": "Formatar revistas para impressão não envolve escrita coletiva on-line.",
         "E": "Publicar livros de autores clássicos não exige que vários usuários criem o conteúdo juntos."},
        "Quais são as duas palavras do título do texto? Qual alternativa exige as duas ao mesmo tempo?",
        recs("113"),
        [cl(POR, DIG, "a função social das novas tecnologias", "Wiki e trabalho colaborativo"),
         cl(POR, TXT, ESFERAS, "Artigo de opinião sobre tecnologia")],
        prof("113",
             "relacionar a ferramenta wiki à produção colaborativa on-line.",
             "o título e o texto insistem em \"colaboração\".",
             "praticamente nenhuma; as alternativas erradas não envolvem trabalho coletivo."),
        "Peça que a turma escreva um glossário coletivo da disciplina num documento compartilhado, com cada aluno criando e revisando verbetes.",
        "A Wikipédia, o wiki mais conhecido, é escrita e revisada por voluntários do mundo todo.",
        recsp("113"),
        fontes("113")),
    "114": mc(
        "Texto da revista Nova Escola: **dietas radicais são perigosas**. As pessoas se dispõem a correr riscos para perder alguns quilos; distúrbios como **anorexia** e **bulimia** aparecem sobretudo entre as adolescentes. Por causa da **pressão estética** e por desconhecerem os benefícios de uma dieta equilibrada com exercícios, muitos jovens \"fecham a boca\" e se arriscam.\n\nA pergunta: considerando hábitos saudáveis e a reflexão crítica sobre os modelos de corpo da sociedade, o que os jovens devem considerar importante?",
        "O texto mostra que o problema nasce da **pressão estética**. A reflexão crítica pedida é entender que o \"corpo ideal\" não é natural: a **imagem corporal é construída por influências sociais, culturais, políticas e econômicas** (mídia, moda, mercado). Resposta **C**.",
        {"A": "Seguir os corpos difundidos socialmente como modelo é justamente o que o texto critica.",
         "B": "\"Fechar a boca\" é o comportamento que o texto aponta como perigoso.",
         "D": "Uma dieta padronizada para alcançar o \"corpo ideal\" repete a pressão estética; o texto defende dieta equilibrada, não padronizada.",
         "E": "Adequar-se ao padrão exigido pela sociedade é o oposto da reflexão crítica pedida."},
        "Segundo o texto, por que os jovens arriscam a saúde com dietas? De onde vem a ideia de \"corpo ideal\"?",
        recs("114"),
        [cl(EF, COR, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Pressão estética e construção social do corpo"),
         cl(EF, COR, "exercício físico e saúde", "Distúrbios alimentares e dietas radicais")],
        prof("114",
             "reconhecer a imagem corporal como construção social e cultural.",
             "A, B, D e E repetem o padrão que o texto critica, o que permite eliminá-las.",
             "B usa palavras do próprio texto (\"fechar a boca\", \"quilinhos\") e pode atrair quem lê rápido."),
        "Peça que a turma compare imagens de corpos considerados ideais em épocas diferentes e discuta o que mudou e por quê.",
        "Dietas da moda e desafios de emagrecimento circulam nas redes sociais, e profissionais de saúde alertam para seus riscos.",
        recsp("114"),
        fontes("114")),
    "115": mc(
        "Texto da Proposta Curricular de Educação Física de São Paulo: de um lado, as **doenças do sedentarismo** (hipertensão, diabetes, obesidade); de outro, o **chamamento insistente para padrões de beleza**, ligados a produtos, dietas e exercícios. Isso coloca os jovens na \"linha de frente\" dos cuidados com o corpo e a saúde.\n\nA pergunta: atualmente, as discussões sobre saúde, beleza e alimentação saudável têm feito o quê?",
        "As discussões sobre esses dois riscos (sedentarismo e obsessão estética) apontam um caminho de equilíbrio: **estimular ações para adquirir e manter um corpo saudável**, nem sedentário nem escravo de padrões. Resposta **B**.",
        {"A": "O texto não fala em queda na venda de suplementos; ao contrário, cita produtos ligados aos padrões de beleza.",
         "C": "O texto não menciona aumento de esportes coletivos nem o futebol.",
         "D": "O texto não afirma que o número de pessoas com diabetes diminuiu no mundo.",
         "E": "Atividade física é parte de uma vida saudável; as discussões não questionam o exercício em si."},
        "Quais são os dois \"lados\" apresentados pelo texto? Que atitude fica no meio deles?",
        recs("115"),
        [cl(EF, COR, "exercício físico e saúde", "Sedentarismo e cuidados com a saúde"),
         cl(EF, COR, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Padrões de beleza e consumo")],
        prof("115",
             "reconhecer o objetivo das discussões sobre saúde: estimular a busca por um corpo saudável.",
             "A, C e D trazem dados que o texto não apresenta.",
             "E atrai porque critica padrões de beleza, mas inclui a atividade física entre os itens questionados."),
        "Peça que a turma registre por uma semana o tempo diário de atividade física e o compare com a recomendação de saúde.",
        "O Ministério da Saúde publica o Guia Alimentar para a População Brasileira (edição de 2014), que orienta uma alimentação baseada em comida de verdade.",
        recsp("115"),
        fontes("115")),
}

salvar(PROVA, F)

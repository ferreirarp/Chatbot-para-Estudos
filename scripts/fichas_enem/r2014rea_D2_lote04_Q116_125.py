#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 2º dia (caderno 6): fichas das questões 116 a 125 (Linguagens)."""
from base import cl, mc, salvar
from r2014rea_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("116", "sem-flecha-na-rima-o-grupo-de-rap-bro-mcs-criado-no-final-de-2009-e-formado-pelos-pares/", AS + "28076")
registrar("117", "entrevista-tony-bellotto-lingua-e-rock-guitarrista-titas-e-escritor-completa-dez-anos/", AS + "28081",
          AG + "artes/musica/24-enem-ppl-2014-os-generos-textuais-sao-definidos-por-meio-de-sua-estrutura-funcao-e-contexto-de-uso.php")
registrar("118", "fogo-frio-o-poeta-nevoa-que-sobe-dos-campos-das-grotas-fundo-dos-vales-e-o-halito-quente/", AS + "28092")
# 119: o resumo da página do Descomplica visto na busca não deixou clara a letra; a leitura de crítica social coincide com E.
registrar("119", "na-tirinha-o-autor-utiliza-estrategias-para-atingir-sua-finalidade-comunicativa-considerando/", AS + "28100",
          sem_letra=True)
registrar("120", "voce-se-preocupa-com-sua-familia-com-seu-trabalho-e-com-sua-casa-e-com-voce/", AS + "28106")
registrar("121", "hipertextualidade-o-papel-hipertexto-e-exatamente-o-de-reunir-nao-apenas-os-textos-mas-tambem/", AS + "27715")
registrar("122", "maos-dadas-nao-serei-o-poeta-de-um-mundo-caduco-tambem-nao-cantarei-o-mundo-futuro-estou-preso/", AS + "27727")
# 123: a página do Descomplica aparece na busca sem número ("Questão da prova azul"), com este texto e a letra A.
registrar("123", "sermao-da-sexagesima-nunca-na-igreja-de-deus-houve-tantas-pregacoes-nem-tantos-pregadores-como/", AS + "27729")
registrar("124", "escrita-e-uma-tecnologia-intelectual-que-vem-auxiliar-o-trabalho-biologico-e-como-uma-nova/", AS + "27731")
registrar("125", "o-mulato-ana-rosa-cresceu-aprendera-de-cor-gramatica-sotero-dos-reis-lera-alguma-coisa-sa/", AS + "27733",
          AG + "literatura/realismo-e-o-naturalismo/08-enem-ppl-2014-o-texto-de-aluisio-azevedo-e-representativo-do-naturalismo-vigente-no-final-do-seculo-xix.php")

LP, ART = POR, "Artes"
TXT = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
ARTE = "Produção e recepção de textos artísticos"
FUN = "Funções da linguagem e comunicação (complemento)"
ESFERAS = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"

F = {
    "116": mc(
        "Reportagem \"Sem flecha, na rima\": o grupo de rap **Brô MCs**, formado por dois pares de irmãos da aldeia Jaguapiru Bororo, em Dourados (MS), canta em **língua indígena**. Os jovens cresceram ouvindo hip hop nas rádios da aldeia. A maior dificuldade vem dos críticos, \"que não aceitam o fato de que a cultura indígena é dinâmica e sempre incorpora novidades\". A vocalista Dani responde: \"'Mas índio cantando rap?', tem gente que questiona. O rap é de quem canta, é de quem gosta, não é só dos americanos.\"\n\nA pergunta: a indagação \"Mas índio cantando rap?\" traduz que ponto de vista?",
        "A pergunta mostra **estranhamento**: quem a faz não imagina que indígenas conheçam o rap, e menos ainda que o cantem. Isso parte da ideia de que a cultura indígena seria parada no tempo, que o texto chama de engano (\"a cultura indígena é dinâmica\"). É um **preconceito**. Resposta **C**.",
        {"A": "A pergunta não duvida da capacidade musical dos indígenas; estranha o gênero que eles escolheram.",
         "B": "Quem pergunta não desvaloriza o rap; acha que ele não \"combina\" com indígenas.",
         "D": "O texto não discute as origens urbanas do rap.",
         "E": "Ninguém no texto diz que o rap é ultrapassado."},
        "O que a pessoa que pergunta \"Mas índio cantando rap?\" imagina sobre os indígenas? O texto concorda com essa ideia?",
        recs("116"),
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Preconceito e cultura indígena dinâmica"),
         cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Rap em língua indígena: Brô MCs")],
        prof("116",
             "identificar o preconceito contido na pergunta citada na reportagem.",
             "o próprio texto chama os críticos de quem \"não aceita\" que a cultura indígena é dinâmica.",
             "A atrai porque também fala em desmerecer os indígenas, mas o foco da pergunta é o gênero musical."),
        "Ouça com a turma uma música dos Brô MCs e discuta como o grupo mistura rap e língua guarani-kaiowá.",
        "Artistas indígenas brasileiros têm ganhado espaço no rap, no funk e na música eletrônica, cantando em línguas indígenas e em português.",
        recsp("116"),
        fontes("116")),
    "117": mc(
        "Entrevista com **Tony Bellotto** (\"A língua é rock\"): após o título e um parágrafo de apresentação (guitarrista dos Titãs e escritor, dez anos à frente do programa *Afinando a Língua*), vêm **perguntas em negrito** e as **respostas** do entrevistado. Ele conta como o programa usa a música para falar de língua portuguesa e diz: \"Não sou pedagogo ou educador\".\n\nA pergunta: considerando a estrutura da entrevista, o que se observa?",
        "A entrevista é montada em **perguntas e respostas alternadas**: o entrevistador pergunta, o entrevistado responde. Essa organização em **turnos de fala** reproduz no papel o **diálogo** que ocorreu entre os dois. Resposta **A**.",
        {"B": "Há traços de linguagem informal (\"não sou um cara de TV\").",
         "C": "O parágrafo de apresentação traz informações sobre o entrevistado.",
         "D": "O destaque gráfico (negrito) serve para separar perguntas e respostas, não para mostrar a importância do tema.",
         "E": "O próprio entrevistado diz: \"Não sou pedagogo ou educador\"."},
        "Como o texto está dividido? Quem fala em cada parte?",
        recs("117"),
        [cl(LP, TXT, "modos de organização da composição textual", "Entrevista: turnos de fala"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Gênero entrevista em revista")],
        prof("117",
             "reconhecer a estrutura da entrevista em turnos de fala.",
             "o formato pergunta e resposta é facilmente visível.",
             "D atrai quem nota o negrito das perguntas sem saber qual é sua função."),
        "Peça que a turma faça uma entrevista curta com alguém da escola e a publique no mesmo formato, com título, apresentação e turnos de fala.",
        "Entrevistas em vídeo e podcasts seguem a mesma estrutura de turnos de fala, só que oral.",
        recsp("117"),
        fontes("117")),
    "118": mc(
        "Poema \"Fogo frio\", de E. Fornari, em forma de diálogo. **O Poeta**: \"A névoa que sobe [...] é o hálito quente da terra friorenta.\" **O Lavrador**: \"Engana-se, amigo. / Aquilo é fumaça que sai da geada.\" O Poeta: \"Fumaça, que eu saiba, / somente de chama e brasa é que sai!\" O Lavrador: \"E, acaso, a geada não é / **fogo branco caído do céu**, / tostando tudinho, crestando tudinho, queimando tudinho, / sem pena, sem dó?\"\n\nA pergunta: nesse embate de ideias entre o Poeta e o Lavrador, o que acontece?",
        "O Poeta usa uma imagem esperada (\"hálito quente da terra\"). O Lavrador, com a experiência de quem vê a geada queimar a plantação, cria uma imagem **nova e mais forte**: a geada é \"fogo branco\", que \"queima\" como fogo. Ele fica com a última palavra e **vence simbolicamente** a discussão, **renovando a linguagem poética** que estava gasta. Resposta **A**.",
        {"B": "As visões não ficam equivalentes: a fala do Lavrador encerra o poema e convence.",
         "C": "O poema valoriza a fala do Lavrador; a repetição de \"tudinho\" dá força à imagem, não é caricatura.",
         "D": "O paradoxo do \"fogo frio\" é resolvido pela imagem do \"fogo branco\" que queima as plantas.",
         "E": "Quem personifica a natureza (\"hálito\", \"terra friorenta\") é o Poeta, não o Lavrador."},
        "Quem fica com a última palavra? Qual das duas imagens da geada é mais nova e surpreendente?",
        recs("118"),
        [cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Poema dialogado: Poeta e Lavrador"),
         cl(LP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Paradoxo do fogo frio e renovação da imagem poética")],
        prof("118",
             "perceber que a fala do Lavrador vence o embate e renova a linguagem poética.",
             "o título \"Fogo frio\" antecipa a imagem do Lavrador.",
             "E atrai porque há personificação no poema, mas ela está na fala do Poeta."),
        "Peça que a turma escreva um pequeno diálogo poético entre um poeta e alguém de outra profissão sobre um fenômeno do dia a dia.",
        "Geadas fortes ainda causam perdas grandes nas lavouras de café e de hortaliças no Sul e no Sudeste do Brasil.",
        recsp("118"),
        fontes("118")),
    "119": mc(
        "Tirinha de André Dahmer (\"Quadrinhos dos anos 10\"): três pessoas na calçada se comovem com um gatinho numa caixa: \"Um gatinho abandonado\", \"Precisamos arrumar casa para ele\", \"Vamos nos mobilizar pela internet!\". Logo atrás deles, no chão da mesma calçada, um **morador de rua** dorme coberto por jornais, e ninguém o nota.\n\nA pergunta: considerando os elementos verbais e não verbais, qual é o objetivo da tirinha?",
        "As falas mostram mobilização pelo gato, mas a imagem mostra uma **pessoa** abandonada logo ao lado, ignorada. O contraste entre o que se diz e o que se vê é uma **crítica à situação social contemporânea**: a indiferença diante da miséria humana. Resposta **E**.",
        {"A": "A mobilização pela internet é ironizada, não incentivada.",
         "B": "As personagens não se empenham em resolver o problema social da pessoa na calçada.",
         "C": "A generosidade com o gato é usada para mostrar a indiferença com a pessoa.",
         "D": "O abandono do gato é o pretexto; o alvo da crítica é o abandono do morador de rua."},
        "Olhe o canto direito da tirinha. Quem está ali? As personagens o veem?",
        recs("119"),
        [cl(LP, FUN, "Linguagem verbal e não verbal", "Tirinha: contraste entre fala e imagem"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica social pela ironia")],
        prof("119",
             "integrar texto e imagem para identificar a crítica social da tirinha.",
             "o morador de rua ocupa uma parte grande do quadro.",
             "D atrai quem lê só as falas, sem olhar a imagem inteira."),
        "Peça que a turma descreva a tirinha sem as falas e depois só com as falas, e compare o sentido de cada versão.",
        "O número de pessoas em situação de rua no Brasil cresceu nos últimos anos, segundo levantamentos do Ipea e do Cadastro Único.",
        recsp("119"),
        fontes("119")),
    "120": mc(
        "Texto da revista *Cláudia*: \"Você se preocupa com sua família, com seu trabalho e com sua casa. E com você?\" A mulher ganhou espaço no trabalho, além de cuidar da casa e da família, e com isso vieram hábitos antes \"tipicamente masculinos\": estresse, falta de tempo, tabagismo, obesidade e depressão. Isso aumentou os casos de infarto e doenças cardiovasculares, que \"matam seis vezes mais do que o câncer de mama\". \"Cuide-se. [...] Visite e incentive quem você gosta a visitar um cardiologista.\"\n\nA pergunta: depois de apontar mudanças na sociedade, o que o texto faz?",
        "Depois de descrever a nova rotina das mulheres, o texto mostra a consequência (mais infarto e doenças do coração) e termina com conselhos no imperativo (\"Cuide-se\", \"visite um cardiologista\"). Ele **alerta as mulheres para o risco de problemas cardíacos**. Resposta **C**.",
        {"A": "As atividades das mulheres são citadas só no começo, como contexto.",
         "B": "O texto não incentiva a realização profissional; mostra o custo dela para a saúde.",
         "D": "O câncer de mama é citado só para comparação; o foco é o infarto.",
         "E": "O texto pede justamente que a mulher se preocupe consigo mesma, além da família."},
        "O que dizem as últimas frases do texto? Para que servem os verbos \"cuide-se\" e \"visite\"?",
        recs("120"),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Texto de alerta sobre saúde da mulher"),
         cl(LP, FUN, "Funções da linguagem", "Função apelativa: imperativo e pergunta ao leitor")],
        prof("120",
             "identificar a progressão do texto, do contexto social ao alerta sobre a saúde do coração.",
             "o imperativo do final deixa clara a intenção de alertar.",
             "D atrai pelo dado sobre o câncer de mama, que é só termo de comparação."),
        "Peça que a turma sublinhe no texto o contexto, a consequência e o conselho, com três cores diferentes.",
        "As doenças cardiovasculares estão entre as principais causas de morte de mulheres no Brasil, segundo a Sociedade Brasileira de Cardiologia.",
        recsp("120"),
        fontes("120")),
    "121": mc(
        "Texto de Pierre Lévy, \"Hipertextualidade\": o hipertexto reúne não só os textos, mas também as \"redes de associações, anotações e comentários\" que as pessoas ligam a eles. A construção do senso comum aparece materializada como \"a **elaboração coletiva** de um hipertexto\". Conviver com os outros significa construir \"uma rede hipertextual unificada, **um texto compartilhado**\".\n\nA pergunta: que relação o texto mostra entre o hipertexto e a sociedade?",
        "Expressões como \"elaboração coletiva\", \"rede hipertextual unificada\" e \"texto compartilhado\" mostram que o hipertexto é construído **por muitas pessoas juntas**, com suas associações e comentários. É uma **forma de construção colaborativa de conhecimento**. Resposta **D**.",
        {"A": "O texto diz que o senso comum fica exposto no hipertexto, não que o hipertexto serve para mantê-lo.",
         "B": "Diminuir a incompreensão é consequência do texto compartilhado, não a prioridade.",
         "C": "O texto não fala em publicidade das informações.",
         "E": "O diálogo entre as pessoas aparece, mas o texto não fala em urgência."},
        "Que palavras do texto indicam que o hipertexto é feito por várias pessoas?",
        recs("121"),
        [cl(LP, DIG, "a função social das novas tecnologias", "Hipertexto e construção coletiva do conhecimento"),
         cl(LP, TXT, "modos de organização da composição textual", "Texto expositivo-argumentativo de Pierre Lévy")],
        prof("121",
             "reconhecer no texto de Lévy a ideia de construção colaborativa do conhecimento pelo hipertexto.",
             "\"elaboração coletiva\" e \"texto compartilhado\" apontam para a resposta.",
             "B e E pegam efeitos citados no texto e os tratam como finalidade principal."),
        "Mostre o histórico de edições de um verbete da Wikipédia e discuta como o conhecimento é construído por várias pessoas.",
        "Enciclopédias colaborativas, fóruns e repositórios de código são exemplos atuais de construção colaborativa de conhecimento.",
        recsp("121"),
        fontes("121")),
    "122": mc(
        "Poema \"Mãos dadas\", de **Carlos Drummond de Andrade** (*Sentimento do mundo*, 1940): \"Não serei o poeta de um mundo caduco. / Também não cantarei o mundo futuro. / Estou preso à vida e olho meus companheiros. [...] O presente é tão grande, não nos afastemos. / [...] Não serei o cantor de uma mulher, de uma história. / [...] Não fugirei para ilhas nem serei raptado por serafins. / **O tempo é a minha matéria, o tempo presente, os homens presentes, / a vida presente.**\"\n\nA pergunta: diante da opressão política no Brasil e da Segunda Guerra, o que faz o eu lírico?",
        "O eu lírico recusa o passado (\"mundo caduco\"), o futuro, os temas românticos (a mulher amada, os suspiros) e a fuga (\"ilhas\", \"serafins\"). Ele escolhe **o presente, os homens presentes, a vida presente** como \"matéria\" da poesia. Escolhe a **realidade social** e a sua participação nela (\"olho meus companheiros\", \"vamos de mãos dadas\") como **matéria poética**. Resposta **D**.",
        {"A": "O título e o verso \"vamos de mãos dadas\" defendem a união, não a independência individual.",
         "B": "O poema não fala de planos pessoais; fala de temas da poesia.",
         "C": "Os \"entorpecentes ou cartas de suicida\" são temas que o poeta recusa, não uma tendência que ele reconhece.",
         "E": "O poeta recusa temas românticos, mas o foco é a escolha do presente, não uma crítica ao individualismo."},
        "Leia os dois últimos versos. O que o poeta diz que é \"a minha matéria\"?",
        recs("122"),
        [cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Drummond e a poesia social de *Sentimento do mundo*"),
         cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Segunda fase do Modernismo")],
        prof("122",
             "reconhecer a escolha do presente e da realidade social como matéria poética em Drummond.",
             "os versos finais dizem a escolha de forma explícita.",
             "E atrai porque o poema recusa temas românticos, mas isso é meio para afirmar a escolha do presente."),
        "Peça que a turma liste tudo o que o poeta diz que \"não\" fará e depois o que ele escolhe, e compare as duas listas.",
        "*Sentimento do mundo* foi publicado em 1940, durante o Estado Novo e a Segunda Guerra Mundial.",
        recsp("122"),
        fontes("122")),
    "123": mc(
        "Trecho do **Sermão da Sexagésima**, de padre Antônio Vieira: \"Nunca na Igreja de Deus houve tantas pregações [...] Pois se tanto se semeia a palavra de Deus, como é tão pouco o fruto? [...] Que é isto? [...] por que não vemos hoje nenhum fruto da palavra de Deus? **Esta, tão grande e tão importante dúvida, será a matéria do sermão.**\"\n\nA pergunta: as sucessivas interrogações têm qual objetivo principal?",
        "Vieira faz várias perguntas seguidas e, em seguida, anuncia que **essa dúvida será a matéria do sermão**. As perguntas servem para **despertar a necessidade e o interesse dos fiéis** pelo tema que ele vai desenvolver. Resposta **A**.",
        {"B": "As perguntas anunciam o tema do próprio sermão, não a reflexão do ouvinte sobre outras pregações.",
         "C": "Vieira promete responder à dúvida no sermão; não diz que a Igreja não tem respostas.",
         "D": "As perguntas apresentam o problema, ainda sem argumentos que o resolvam.",
         "E": "Vieira não questiona a importância das pregações; questiona por que elas dão pouco fruto."},
        "Logo depois das perguntas, Vieira diz o que será \"a matéria do sermão\". Para que serviram as perguntas?",
        recs("123"),
        [cl(LP, LIT, "processos de formação literária e de formação nacional", "Barroco: os sermões de Vieira"),
         cl(LP, ARG, "organização e progressão textual", "Perguntas retóricas na introdução do sermão")],
        prof("123",
             "identificar a função das interrogações na introdução do sermão.",
             "a frase \"Esta [...] dúvida será a matéria do sermão\" mostra a função das perguntas.",
             "B e E também falam de reflexão e de questionamento, e exigem atenção ao que Vieira realmente questiona."),
        "Peça que a turma escreva a introdução de uma apresentação oral começando com duas ou três perguntas que despertem a curiosidade da plateia.",
        "O Sermão da Sexagésima, de 1655, é um sermão sobre a arte de pregar e é lido até hoje como texto sobre oratória.",
        recsp("123"),
        fontes("123")),
    "124": mc(
        "Texto de A. C. Ramal: a escrita é uma **tecnologia intelectual**, \"uma nova memória, situada fora do sujeito, e ilimitada\". Ela deu impulso ao discurso científico: \"O distanciamento possibilitado pela grafia no papel traz o **registro das experiências e das hipóteses**, o conhecimento especulativo, o **documentário de comprovações**, a compilação de teorias e de paradigmas\".\n\nA pergunta: na elaboração do discurso científico, o que a escrita fez?",
        "O segundo parágrafo diz que a escrita permitiu **registrar experiências e hipóteses** e **documentar comprovações** e teorias. Ou seja, ela **permitiu que fossem documentados conceitos e saberes vindos de experiências realizadas**. Resposta **C**.",
        {"A": "O texto diz que as comunidades se agrupam em torno das teorias, não que a escrita determinou como deveriam se organizar.",
         "B": "O \"distanciamento\" é do texto em relação a quem o escreve, não dos pesquisadores em relação à memória.",
         "D": "A escrita é uma memória fora do sujeito; o texto não diz que a informação fica igualmente nos dois lugares.",
         "E": "O texto diz que a atenção se volta para outras faculdades, não para saberes \"inalcançáveis\"."},
        "Leia o segundo parágrafo. Que verbos e substantivos ligados a \"registrar\" aparecem?",
        recs("124"),
        [cl(LP, TXT, "modos de organização da composição textual", "Texto expositivo sobre escrita e ciência"),
         cl(LP, DIG, "a função social das novas tecnologias", "Escrita como tecnologia intelectual")],
        prof("124",
             "identificar no texto o papel da escrita no registro do conhecimento científico.",
             "o segundo parágrafo lista os registros que a escrita permitiu.",
             "B e D usam palavras do texto (distanciamento, memória) em relações que ele não faz."),
        "Peça que a turma compare um caderno de laboratório e uma conversa: o que só pode ser verificado depois se estiver escrito?",
        "A publicação de dados e métodos de pesquisa, para que outros cientistas possam conferi-los, é uma exigência cada vez maior das revistas científicas.",
        recsp("124"),
        fontes("124")),
    "125": mc(
        "Trecho de *O mulato*, de **Aluísio Azevedo** (Naturalismo): Ana Rosa cresceu, aprendeu a gramática, um pouco de francês, tocava modinhas, bordava. Depois, o narrador passa ao pensamento do protagonista: \"Uma só palavra boiava à superfície dos seus pensamentos: '**Mulato**'.\" Essa palavra explicava \"todos os mesquinhos escrúpulos que a sociedade do Maranhão usara para com ele\": a frieza de certas famílias, as reticências sobre seus antepassados, a cautela de quem discutia \"questões de **raça e de sangue**\" na sua presença.\n\nA pergunta: por que o narrador expressa fidelidade ao discurso naturalista?",
        "O Naturalismo explicava o comportamento das pessoas por fatores como **raça, meio e hereditariedade**. No trecho, a palavra \"mulato\" explica **como a sociedade trata o personagem**: a frieza das famílias e a cautela nas conversas sobre \"raça e sangue\". O narrador **relaciona a posição social a padrões de comportamento e à condição de raça**. Resposta **A**.",
        {"B": "O Naturalismo mostra as pessoas como são, com seus defeitos, não melhores do que eram.",
         "C": "A educação de Ana Rosa é descrita, mas não é o centro do trecho.",
         "D": "O trecho não fala de ascensão social, mas da exclusão causada pelo preconceito racial.",
         "E": "O narrador não critica a educação das mulheres, e o trecho trata de preconceito, não de maus-tratos físicos."},
        "Que palavra domina o pensamento do protagonista? O que ela \"explica\" sobre como a sociedade o trata?",
        recs("125"),
        [cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Naturalismo: raça e posição social em *O mulato*"),
         cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Realismo e Naturalismo no Brasil")],
        prof("125",
             "relacionar o trecho de *O mulato* aos princípios do Naturalismo.",
             "a expressão \"questões de raça e de sangue\" aponta para o determinismo naturalista.",
             "C e E atraem pelo primeiro parágrafo, sobre a educação de Ana Rosa."),
        "Peça que a turma liste as atitudes da sociedade maranhense descritas no trecho e discuta o que elas revelam sobre o racismo da época.",
        "*O mulato*, de 1881, é considerado o marco inicial do Naturalismo no Brasil.",
        recsp("125"),
        fontes("125")),
}

salvar(PROVA, F)

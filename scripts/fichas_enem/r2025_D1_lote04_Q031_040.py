#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 31 a 40."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D1_CD1"
POR = "Língua Portuguesa"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
LIT = "Estudo do texto literário"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
COES = "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto"
ASS = "https://plataformaassaad.com.br/questao-{n:02d}-caderno-azul-enem-2025-dia-1/"
TM = "https://www.todamateria.com.br/prova-de-linguagens-e-ciencias-humanas-enem-2025-com-gabarito-explicado/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2025/1dia/enem2025_1dia.pdf"
AT = "https://aprovatotal.com.br/?p={p}"
AT37 = "https://aprovatotal.com.br/questao-42-prova-amarela-primeiro-dia-enem-2025/"
AT40 = "https://aprovatotal.com.br/questao-41-prova-amarela-primeiro-dia-enem-2025/"

for n in (31, 32, 33, 34, 36, 38, 39, 40):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (caderno azul)", ASS.format(n=n), "comentario")
novo("at35", "Resolução da questão 35 (prova azul; numeração da prova amarela no título)", AT.format(p=60725), "comentario")
novo("at37", "Resolução da questão 37 da prova azul (42 da amarela)", AT37, "comentario")
novo("at40", "Resolução da questão 40 da prova azul (41 da amarela)", AT40, "comentario")
novo("tm_d1", "Prova de Linguagens e Ciências Humanas do ENEM 2025 com gabarito explicado (Toda Matéria)", TM, "comentario")
novo("obj_d1", "Resolução comentada do 1º dia do ENEM 2025 (Curso Objetivo, PDF)", OBJ, "comentario")
novo("cronica", "Crônica (gênero)", "https://pt.wikipedia.org/wiki/Cr%C3%B4nica_(g%C3%AAnero)", "wikipedia")
novo("funcoes", "Funções da linguagem", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%B5es_da_linguagem", "wikipedia")
novo("hercules12", "Doze trabalhos de Hércules", "https://pt.wikipedia.org/wiki/Doze_trabalhos_de_H%C3%A9rcules", "wikipedia")
novo("coesao", "Coesão textual", "https://pt.wikipedia.org/wiki/Coes%C3%A3o_textual", "wikipedia")
novo("catafora", "Catáfora", "https://pt.wikipedia.org/wiki/Cat%C3%A1fora", "wikipedia")
novo("analise_disc", "Análise do discurso (inclui intertextualidade)", "https://pt.wikipedia.org/wiki/An%C3%A1lise_do_Discurso", "wikipedia")
novo("maria_penha", "Maria da Penha", "https://pt.wikipedia.org/wiki/Maria_da_Penha_Maia_Fernandes", "wikipedia")
novo("violencia_mulher", "Violência contra a mulher no Brasil", "https://pt.wikipedia.org/wiki/Viol%C3%AAncia_contra_a_mulher_no_Brasil", "wikipedia")
novo("radio_br", "Rádio no Brasil", "https://pt.wikipedia.org/wiki/R%C3%A1dio_no_Brasil", "wikipedia")
novo("era_radio", "Era do Rádio", "https://pt.wikipedia.org/wiki/Era_do_R%C3%A1dio", "wikipedia")
novo("mito_beleza", "O Mito da Beleza (Naomi Wolf)", "https://pt.wikipedia.org/wiki/O_Mito_da_Beleza", "wikipedia")
novo("var_ling", "Variação linguística", "https://pt.wikipedia.org/wiki/Varia%C3%A7%C3%A3o_lingu%C3%ADstica", "wikipedia")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {nivel} (nota equivalente {nota}).{extra}"


F = {
    "31": mc(
        "O texto é de um livro de Roseana Murray (\"Teias de afeto e poesia\"). Ele brinca com a palavra **rede**: somos cada vez mais chamados \"para dentro das Redes\" (a internet, as redes sociais), mas não levamos a **nossa rede** (a de dormir) para pendurar no alpendre de um amigo, não sentimos o cheiro do café nem ouvimos a chuva. E pergunta: o que somos lá dentro é o que somos do lado de fora? Há um intervalo entre \"este eu dentro da tela\" e o outro que somos?\n\nA pergunta: o que o jogo com os sentidos de \"rede\" evidencia?",
        "Os dois sentidos de \"rede\" representam dois jeitos de se relacionar: a **rede social**, na tela, e a **rede de dormir** na casa do amigo, com cheiro, som e presença. A autora mostra que a vida nas redes digitais está **mudando nossas relações** e afastando a convivência real. É o **impacto das tecnologias nas interações humanas**. Resposta **D**.",
        {"A": "O texto não descreve formas de comunicação digital; ele reflete sobre o que se perde com elas.",
         "B": "Não há qualquer menção a atualizar mídias sociais.",
         "C": "As perguntas sobre o \"eu dentro da tela\" tocam na identidade, mas o foco é a relação com os outros e com o mundo, não conflitos de identidade dos usuários.",
         "E": "O desejo de estar com os amigos aparece, mas como algo que as Redes **estão substituindo**."},
        "Quando o texto joga com **dois sentidos** de uma palavra, compare os dois: o que cada um representa? A resposta costuma estar no contraste.",
        [rec("ass31", "correta", "Plataforma Assaad"), rec("tm_d1", "C", "Toda Matéria"), rec("obj_d1", "analise", "Curso Objetivo")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Polissemia de \"rede\": redes sociais × convivência presencial"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Polissemia como recurso expressivo")],
        "**Objetivo:** relacionar o jogo de sentidos de uma palavra à reflexão sobre tecnologia (H28, ligada ao impacto das tecnologias na vida social).\n\n**O que facilita:** o contraste entre os dois tipos de rede é claro.\n\n**O que dificulta:** C e E retomam partes reais do texto, mas não o sentido geral.\n\n" + inep("H28", "fácil", 512),
        "Peça que os alunos listem outras palavras com sentido antigo e sentido digital (nuvem, perfil, seguir, curtir, janela). Depois escrevam um pequeno poema usando o duplo sentido.",
        "Pesquisas sobre solidão e uso de redes sociais entre jovens são frequentes. A questão 34 desta mesma prova trata de solidão e se conecta a esta.",
        recp("ass31"),
        (ASS.format(n=31), TM, OBJ)),
    "32": mc(
        "O texto, de Jorge de Sá, compara **conto** e **crônica**. A crônica, diz ele, é uma mistura de jornalismo e literatura, feita por um \"narrador-repórter\" para o público do jornal. Ele cita duas limitações: a **ideologia do jornal** e o **limite de espaço**, porque a página tem várias matérias e cada uma tem poucas laudas. Daí o redator precisa ser econômico, \"e é dessa economia que nasce sua riqueza estrutural\".\n\nA pergunta: que aspecto **tecnológico** influencia a composição da crônica?",
        "\"Tecnológico\" aqui se refere ao **suporte**: o jornal impresso, com páginas de tamanho fixo divididas entre várias matérias. Esse limite físico obriga a crônica a ser curta e econômica. É a **restrição espacial do suporte**. Resposta **E**.",
        {"A": "A ideologia do jornal é uma limitação, mas é **social/política**, não tecnológica.",
         "B": "A densidade é característica do **conto**, segundo o texto.",
         "C": "O público influencia, mas também não é um aspecto tecnológico.",
         "D": "O texto diz que nem o conto depende de \"valoração moral\"; a crônica muito menos."},
        "Leia a palavra-chave da pergunta (**tecnológico**) e procure no texto o que é físico/material: página, laudas, espaço.",
        [rec("cronica", "enunciado"), rec("ass32", "correta", "Plataforma Assaad"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Crônica: gênero moldado pelo suporte jornal"),
         cl(POR, ARG, "aspectos da dimensão espaçotemporal em que se produz o texto", "Limite de espaço na página impressa")],
        "**Objetivo:** relacionar características de um gênero ao seu suporte (H29).\n\n**O que facilita:** o trecho sobre o limite de espaço é longo e explícito.\n\n**O que dificulta:** A é muito atraente, porque a \"conexão ideológica\" também é descrita como limitação. A palavra \"tecnológico\" é que decide.\n\n" + inep("H29", "difícil", 663),
        "Leve uma página de jornal impresso e mostre a crônica ao lado de anúncios e notícias. Depois compare com uma crônica publicada num blog: o que muda quando o espaço deixa de ser limitado?",
        "Com a migração dos jornais para o digital, o limite de espaço mudou, mas o leitor apressado de celular criou outro limite: o tempo de atenção.",
        recp("cronica", "ass32"),
        (ASS.format(n=32), TM)),
    "33": mc(
        "O texto é de uma página do **Tribunal de Justiça do Distrito Federal (TJDFT)**, ligada ao projeto \"**Maria da Penha vai à Escola**\". Pergunta: \"Por que falar sobre violência contra mulheres na escola?\" e responde que a **violência de gênero** afeta meninas e meninos e é um dos grandes obstáculos para que vivam com segurança e qualidade de vida. Ao lado, links como \"Dossiê violência contra as mulheres\", \"#Desafio... igualdade\" e \"Anuário Brasileiro de Segurança Pública 2019\".\n\nA pergunta: com que propósito o texto trata desse problema social?",
        "O título do projeto (\"vai à escola\") e a pergunta (\"por que falar... na escola?\") mostram o objetivo: levar o tema para dentro das escolas e **envolver professores e estudantes** no combate à violência. Resposta **B**.",
        {"A": "Não é uma campanha virtual; e o tema é a violência de gênero de forma ampla, não só o feminicídio.",
         "C": "O texto diz que a violência afeta meninas **e** meninos, mas não compara os impactos.",
         "D": "A segurança dentro da escola não é o foco; a escola é o **lugar da discussão**.",
         "E": "O Anuário aparece só como um link; o objetivo não é divulgar pesquisas."},
        "O **nome do projeto** e a **pergunta em destaque** costumam revelar o propósito do texto.",
        [rec("ass33", "correta", "Plataforma Assaad"), rec("maria_penha", "enunciado"), rec("violencia_mulher", "C")],
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Texto institucional: engajar a escola contra a violência de gênero"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Página web com links e imagem")],
        "**Objetivo:** identificar o propósito de um texto institucional (H2).\n\n**O que facilita:** o nome do projeto.\n\n**O que dificulta:** A atrai quem associa o tema a campanhas de redes sociais.\n\n" + inep("H2", "fácil", 522),
        "Proponha que a turma crie um material curto (cartaz ou vídeo) sobre igualdade de gênero para outra turma da escola, pesquisando antes o que diz a Lei Maria da Penha.",
        "A Lei Maria da Penha, de 2006, é considerada um marco no combate à violência doméstica no Brasil. Leis posteriores tornaram obrigatório tratar da prevenção à violência contra a mulher nas escolas.",
        recp("maria_penha", "violencia_mulher"),
        (ASS.format(n=33), TM)),
    "34": mc(
        "A capa da revista **Galileu** mostra várias pessoas, cada uma dentro de um **buraco** separado, quase todas olhando o celular. A frase é \"**VOCÊ (NÃO) ESTÁ SOZINHO**\", com o \"não\" entre parênteses. Embaixo: \"No Brasil, metade da população se sente solitária\". (Atenção: no banco, as alternativas A e B aparecem com o texto desalinhado; o sentido delas é: A, \"a frase informa sobre os riscos de um comportamento social\"; B, \"o conteúdo expressa a atitude do enunciador sobre o tema\"; C, \"a construção da frase possibilita mais de uma interpretação\".)\n\nA pergunta: por que a **função poética** fica evidente?",
        "A função poética aparece quando a **forma da mensagem** chama atenção. Os parênteses permitem **duas leituras**: \"você **não** está sozinho\" (muita gente sente o mesmo) e \"você **está** sozinho\" (cada um no seu buraco, como mostra a imagem). A construção da frase gera esse duplo sentido. Resposta **C**.",
        {"A": "Informar sobre riscos seria a função **referencial**; não é o que o jogo dos parênteses faz.",
         "B": "Expressar a atitude do enunciador é a função **emotiva**.",
         "D": "O diálogo direto com o leitor (\"você\") é a função **conativa** ou apelativa. Existe na capa, mas não explica a função poética.",
         "E": "Linguagem voltada para si mesma é a função **metalinguística** (falar da própria língua)."},
        "Função **poética** = atenção à **forma** (ritmo, rima, jogo de palavras, duplo sentido). Se a alternativa fala de forma criando sentidos, é ela.",
        [rec("funcoes", "correta"), rec("ass34", "analise", "Plataforma Assaad"), rec("tm_d1", "D", "Toda Matéria")],
        [cl(POR, FUN, "Funções da linguagem", "Função poética: ambiguidade criada pelos parênteses"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Capa de revista: imagem e frase")],
        "**Objetivo:** reconhecer a função poética num texto não literário (H19, ligada às funções da linguagem).\n\n**O que facilita:** a imagem (pessoas isoladas) ajuda a perceber a segunda leitura.\n\n**O que dificulta:** D é muito atraente pelo \"você\" em destaque.\n\n**Observação:** no banco de questões, o texto das alternativas A e B está desalinhado (um pedaço da A aparece na B); o gabarito oficial não é afetado.\n\n" + inep("H19", "mediana", 604),
        "Peça que a turma crie frases com parênteses que permitam duas leituras (\"(Des)conectados\", \"(In)visíveis\"). Depois discuta qual função da linguagem predomina em cada uma.",
        "A Organização Mundial da Saúde passou a tratar a solidão como um problema de saúde pública. O tema da capa, de 2023, continua atual.",
        recp("funcoes", "ass34"),
        (ASS.format(n=34), AT.format(p=60724), TM)),
    "35": mc(
        "O texto, publicado na *Folha de S.Paulo*, começa lembrando que **Margot Robbie** foi criticada por \"não ser bonita o suficiente\" para viver a Barbie e que **Paolla Oliveira** foi chamada de gorda. A autora pensa: e eu, com mais de 50 anos e aparência comum? Diz que o corpo da mulher vive \"um reality show permanente\", sempre vigiado, e cita Naomi Wolf: \"A dieta é o sedativo político mais potente na história das mulheres\".\n\nA pergunta: que estratégia a autora usa para **introduzir** a ideia de que a fiscalização atinge **todas** as mulheres?",
        "Ela começa com **duas mulheres que são consideradas padrão de beleza** (uma atriz de Hollywood e uma atriz brasileira famosa) e que **mesmo assim** foram criticadas. O raciocínio é: se até elas são cobradas, nenhuma mulher escapa. Resposta **E**.",
        {"A": "O comentário sobre a própria imagem vem **depois** das atrizes, e é consequência do argumento, não a introdução.",
         "B": "O parêntese \"(também no peso)\" é um detalhe, não a estratégia.",
         "C": "\"Reality show\" é uma comparação, não a citação de um programa do segmento de beleza.",
         "D": "Naomi Wolf é escritora, e a citação aparece no meio do texto, como reforço, não para introduzir a ideia."},
        "A palavra **introduzir** na pergunta manda olhar o **começo** do texto.",
        [rec("at35", "correta", "Aprova Total"), rec("mito_beleza", "D"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Argumento por exemplos: atrizes criticadas pela aparência"),
         cl(POR, ARG, "organização e progressão textual", "Estratégia de introdução do argumento")],
        "**Objetivo:** reconhecer a estratégia argumentativa que abre um texto opinativo (H23, ligada a estratégias argumentativas).\n\n**O que facilita:** os exemplos estão na primeira frase.\n\n**O que dificulta:** A, B e D descrevem recursos que **existem** no texto, mas não na introdução.\n\n" + inep("H23", "difícil", 642),
        "Debata com a turma o \"argumento a fortiori\" (se vale para o mais forte, vale para todos) e peça exemplos em outros temas.",
        "A questão foi notícia: Paolla Oliveira comentou nas redes sociais que gostou de ser citada no ENEM. Pressão estética e redes sociais seguem em debate, sobretudo entre adolescentes.",
        recp("mito_beleza"),
        (AT.format(p=60725), TM)),
    "36": mc(
        "O texto é a **transcrição de uma fala real**, de uma pesquisa sobre a língua falada em Natal (RN). Uma pessoa conta o filme \"Roupa suja\": as bolsas foram trocadas, o homem levou uma mala cheia de dinheiro sem saber, encontrou uma moça tentando entrar para fazer uma entrevista... A fala tem pausas (reticências), correções (\"colocaram... trocaram\") e muitos \"**daí**\".\n\nA pergunta: o que revela a repetição de \"daí\"?",
        "Na fala espontânea, a gente não planeja o texto antes. Palavras como \"daí\", \"aí\", \"então\" servem para **ligar as partes da história** e ganhar tempo para pensar no que vem depois. É uma **estratégia típica da linguagem oral**. Resposta **D**.",
        {"A": "Não há sinal de que o falante esteja adaptando a fala a um ouvinte específico.",
         "B": "\"Daí\" é usado em todo o Brasil; não indica origem regional.",
         "C": "Esse uso aparece na fala de pessoas de qualquer escolaridade. Associar a repetição a pouco estudo é **preconceito linguístico**.",
         "E": "\"Daí\" não destaca partes do discurso; só encadeia os fatos."},
        "Transcrição de fala + repetição de palavras como \"aí\", \"daí\", \"né\" → pense em **marcas da oralidade**, não em erro.",
        [rec("ass36", "correta", "Plataforma Assaad"), rec("var_ling", "C"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(POR, ASP, CTX, "Marcadores conversacionais na fala espontânea"),
         cl(POR, ASP, COES, "\"Daí\" como conector de sequência na oralidade")],
        "**Objetivo:** reconhecer uma característica da língua falada (H26).\n\n**O que facilita:** o texto tem cara de fala.\n\n**O que dificulta:** B e C trazem estereótipos sobre quem fala assim, e o candidato precisa recusá-los.\n\n" + inep("H26", "mediana", 609),
        "Grave (com autorização) um colega contando o último filme que viu e transcreva com a turma. Contem os \"aí\" e \"daí\". Depois reescrevam o relato em linguagem escrita.",
        "Pesquisas como a citada no texto documentam como os brasileiros realmente falam em diferentes cidades, e mostram que a fala tem regras próprias, diferentes das da escrita.",
        recp("ass36", "var_ling"),
        (ASS.format(n=36), AT.format(p=60726), TM)),
    "37": mc(
        "O Texto I resume o mito dos **Doze Trabalhos de Hércules**: o herói, filho de Zeus, teve de cumprir doze tarefas impossíveis como forma de pagar pelos crimes cometidos num acesso de loucura. O Texto II é um miniconto chamado \"Os Doze Trabalhos\": João Antonio da Silva é bombeiro hidráulico, eletricista, entregador de panfletos, lavador de carros, vendedor de cerveja e cocada, pedreiro, jardineiro, caseiro e motorista. Última frase: \"Mas pode chamar de **Hércules**.\"\n\nA pergunta: o que a comparação mostra?",
        "O Texto II **conversa com o mito**: usa o título, o número de trabalhos e o nome do herói para mostrar que o trabalhador brasileiro que faz \"mil bicos\" é um herói do dia a dia. Isso é **intertextualidade**. Resposta **A**.",
        {"B": "O Texto II não resume o mito; ele cria outra história, sobre outro personagem.",
         "C": "O vocabulário do Texto II é do cotidiano (bombeiro, pedreiro, cocada), não literário.",
         "D": "No mito, os trabalhos são uma **reparação** (expiação de crimes). João não está pagando por nada: trabalha para sobreviver.",
         "E": "O Texto I usa sobretudo o presente (\"é retratado\", \"são impostos\")."},
        "Um texto que retoma título, nome ou ideia de outro famoso está fazendo **intertextualidade**. Depois pergunte: o que mudou do original?",
        [rec("hercules12", "enunciado"), rec("at37", "correta", "Aprova Total"), rec("analise_disc", "dica"), rec("tm_d1", "D", "Toda Matéria")],
        [cl(POR, FUN, "Intertextualidade", "Miniconto que retoma o mito dos doze trabalhos"),
         cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Mito grego e trabalhador brasileiro")],
        "**Objetivo:** reconhecer a intertextualidade entre textos (H22).\n\n**O que facilita:** a frase final (\"pode chamar de Hércules\").\n\n**O que dificulta:** D é a armadilha: os dois textos falam de trabalho, mas só o mito trata de reparação.\n\n" + inep("H22", "mediana", 598),
        "Peça que os alunos escrevam um miniconto que retome outro mito ou história conhecida (Sísifo, Penélope, Cinderela) para falar de um personagem do Brasil de hoje.",
        "A informalidade (trabalhar sem carteira, com vários bicos) atinge parcela grande dos trabalhadores brasileiros, segundo o IBGE. O \"Hércules\" do miniconto representa muita gente.",
        recp("hercules12", "analise_disc"),
        (AT37, TM)),
    "38": mc(
        "O texto é uma crônica de **Luis Fernando Verissimo** sobre o meteoro que explodiu no céu da Sibéria (Rússia) em 2013, no mesmo período em que todos acompanhavam outro asteroide que passaria perto da Terra. Ele brinca que o meteoro \"entrou pela porta dos fundos\" sem ser detectado.\n\nA pergunta: qual afirmação sobre a **coesão** do texto está correta?",
        "Em \"qualquer detrito espacial que se aproximasse de nós seria identificado e rotulado, e **sua trajetória** calculada\", a trajetória é **do detrito espacial**. O pronome possessivo \"sua\" retoma \"qualquer detrito espacial\". Resposta **B**.",
        {"A": "\"Que passou de raspão\" se refere ao **outro asteroide**, não ao meteoro da Sibéria.",
         "C": "\"Isso\" retoma o que veio **antes**: \"era pequeno demais para chamar a atenção\". Ele aponta para trás, não para frente.",
         "D": "\"O que nos daria tempo\" retoma a ideia anterior inteira (a trajetória calculada com antecedência), não o trecho dos cartões de crédito, que vem depois.",
         "E": "\"O asteroide da Sibéria\" **retoma** o meteoro já citado na linha 1; não é elemento novo."},
        "Para testar uma retomada, **substitua** o pronome pelo termo sugerido e veja se a frase faz sentido: \"a trajetória do detrito espacial\" funciona.",
        [rec("coesao", "correta"), rec("catafora", "C"), rec("ass38", "analise", "Plataforma Assaad")],
        [cl(POR, ASP, COES, "Referenciação: possessivo, demonstrativo e retomadas"),
         cl(POR, "Estudo dos aspectos linguísticos em diferentes textos", "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)", "Anáfora e catáfora em crônica")],
        "**Objetivo:** identificar mecanismos de referência num texto (H18).\n\n**O que facilita:** B pode ser testada por substituição.\n\n**O que dificulta:** exige voltar ao texto para cada alternativa; C é sedutora porque \"isso\" está bem perto de \"os alarmes não funcionaram\".\n\n" + inep("H18", "mediana", 605),
        "Distribua o texto e peça que os alunos liguem com setas cada pronome ao termo que ele retoma. É um exercício visual que fixa anáfora e catáfora.",
        "Agências espaciais mantêm programas de vigilância de asteroides e já testaram desviar um deles com uma nave (missão DART, da NASA, em 2022). O medo do texto de Verissimo virou área de pesquisa.",
        recp("coesao", "catafora"),
        (ASS.format(n=38), TM)),
    "39": mc(
        "O texto, da Universidade Federal de Uberlândia, conta a história do **rádio no Brasil**: a difusão a partir das décadas de 1920 e 1930, o radiojornalismo, a chegada da TV (quando se esperava que o rádio acabasse, mas ele se manteve) e, por fim, a internet, a web rádio e o **podcast**. Um pesquisador diz que o rádio \"não se tornou obsoleto\" e que o podcast é \"uma evolução natural do rádio\".\n\nA pergunta: que reflexão o texto propõe?",
        "O texto mostra que o rádio **resistiu** à TV e se **adaptou** à internet, ganhando novas formas (web rádio, podcast). É a **permanência do rádio e sua evolução pela tecnologia digital**. Resposta **C**.",
        {"A": "O desenvolvimento da televisão não é o tema.",
         "B": "O texto não diz que o podcast predomina sobre o rádio; diz que ele **continua** o rádio.",
         "D": "A TV aparece como possível ameaça, não como influência sobre o radiojornalismo.",
         "E": "As interações humanas não são discutidas."},
        "O título \"Do rádio ao podcast\" e a fala final (\"não se tornou obsoleto\") resumem a ideia: **continuidade com transformação**.",
        [rec("radio_br", "enunciado"), rec("ass39", "correta", "Plataforma Assaad"), rec("era_radio", "dica")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Do rádio ao podcast: permanência e adaptação"),
         cl(POR, "Estudo do texto", "modos de organização da composição textual", "Texto de divulgação com fala de especialista")],
        "**Objetivo:** reconhecer a ideia central de um texto sobre meios de comunicação (H30).\n\n**O que facilita:** a fala final do pesquisador.\n\n**O que dificulta:** B atrai quem acha que o novo sempre substitui o velho.\n\n" + inep("H30", "fácil", 540),
        "Conecte com a questão 9 (\"o punho e o pixel\"): os dois textos defendem que tecnologias antigas convivem com as novas. Peça que a turma produza um episódio curto de podcast sobre um tema da escola.",
        "Pesquisas de mercado apontam um grande público de podcasts no Brasil, e emissoras de rádio tradicionais hoje distribuem seus programas também em plataformas de áudio.",
        recp("radio_br", "era_radio"),
        (ASS.format(n=39), TM)),
    "40": mc(
        "O trecho é do romance **A luta**, de C. Dolores. Numa casa de pensão no Rio, Celina, de 17 anos, filha da viúva D. Adozinda, namora Gilberto, \"ele cândido, ela dúbia\". A mãe pensa que o rapaz \"não valia nada\", mas talvez não apareça outro. Enquanto isso, o **Coronel Juvenato**, que deixou a mulher no Ceará, recebe todas as manhãs o café levado pela viúva, e todo sábado pede que ela leve \"cedo\" o café no domingo, porque \"tem de ir à missa\". Ela responde muito atenciosa, tirando-lhe a caspa do paletó. \"Os outros hóspedes riam-se à socapa.\"\n\nA pergunta: que ambiente a descrição do narrador sugere?",
        "O narrador descreve tudo com **ironia**: a \"virgem\" que é \"dúbia\", o coronel casado com \"tremor lúbrico\" que usa a missa como desculpa, a viúva \"atenciosa\", os hóspedes rindo escondido. O que se sugere é um caso amoroso disfarçado e a **hipocrisia** de todos. É um ambiente de **escárnio diante da degradação moral** das pessoas. Resposta **A**.",
        {"B": "O cenário é uma pensão urbana, mas nada é dito sobre sujeira ou condições insalubres.",
         "C": "Celina lê folhetins, mas o narrador **zomba** do sentimentalismo em vez de reproduzi-lo.",
         "D": "O coronel trata de uma \"concessão rendosa\", mas o foco do trecho é moral, não o enriquecimento ilícito.",
         "E": "Escolaridade não é discutida."},
        "Detalhes como \"tremor lúbrico\", \"riam-se à socapa\" e a desculpa da missa mostram o **tom** do narrador. Em questões sobre ambiência, procure o tom: aqui ele é de **deboche**.",
        [rec("ass40", "correta", "Plataforma Assaad"), rec("at40", "analise", "Aprova Total"), rec("tm_d1", "C", "Toda Matéria")],
        [cl(POR, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Descrição irônica e degradação moral numa casa de pensão"),
         cl(POR, LIT, "produção literária e processo social", "Crítica de costumes na ficção urbana")],
        "**Objetivo:** reconhecer o efeito de sentido da descrição e do ponto de vista do narrador (H16).\n\n**O que facilita:** a última frase (\"riam-se à socapa\").\n\n**O que dificulta:** o texto é longo e cheio de sugestões indiretas; quem não percebe a ironia do pedido do café pode marcar C ou D.\n\n" + inep("H16", "difícil", 666),
        "Peça que os alunos sublinhem todas as palavras do trecho que revelam a opinião do narrador sobre as personagens (\"não valia nada\", \"dúbia\", \"lúbrico\", \"repolhuda\"). Depois reescrevam o trecho com um narrador neutro e comparem.",
        "Romances de escritoras do início do século XX, como este, vêm sendo reeditados e estudados. O ENEM tem incluído autoras pouco lidas na escola.",
        recp("ass40"),
        (ASS.format(n=40), AT40, TM)),
}

salvar(PROVA, F)

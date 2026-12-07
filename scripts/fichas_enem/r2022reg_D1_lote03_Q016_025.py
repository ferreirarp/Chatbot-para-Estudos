#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D1_CD1"
LP, EF = "Língua Portuguesa", "Educação Física"
TXT = "Estudo do texto"
MOD = "modos de organização da composição textual"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
PSOC = "produção literária e processo social"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
PC = "Estudo das práticas corporais"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/1dia/enem2022_1dia.pdf"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2022-linguagens/"

novo("obj", "Resolução comentada do 1º dia do ENEM 2022 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    16: "o-texto-e-exemplar-de-um-genero-discursivo-que-cumpre-funcao-social-de",
    17: "palavra-gramaticas-classificam-palavras-em-substantivo-adjetivo-verbo-adverbio",
    18: "o-recurso-que-caracteriza-organizacao-estrutural-desse-texto-e-oa",
    19: "nesse-texto-violencia-no-futebol-esta-caracterizada-como-uma",
    20: "com-base-na-pesquisa-e-em-uma-visao-ampliada-de-saude-para-pratica-regular-de-exercicios",
    21: "inscrito-na-estetica-romantica-da-literatura-brasileira-o-conto-descortina-aspectos-da-realidade-na",
    22: "considerando-se-o-tema-tecnologias-e-acessibilidade-os-textos-e-ii-aproximam-se-porque-apresentam",
    23: "ao-descrever-os-olhos-de-maria-santa-o-narrador-estabelece-correlacoes-que-refletem",
    24: "nesse-artigo-de-opiniao-ao-fazer-uso-de-uma-fala-rebuscada-no-exemplo-da-compra-pao-o-autor",
    25: "o-discurso-da-jornalista-traz-questionamentos-sobre-relacao-da-conquista-da-skatista-com",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in (17, 20):
    novo(f"ass{n}", f"Questão {n} de Linguagens: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("elena_en", "Elena (documentário de Petra Costa, 2012), em inglês", "https://en.wikipedia.org/wiki/Elena_(2012_film)", "wikipedia")
novo("a_escrava", "A Escrava (conto de Maria Firmina dos Reis)", "https://pt.wikipedia.org/wiki/A_Escrava", "wikipedia")
novo("ursula", "Úrsula (romance de Maria Firmina dos Reis, 1859)", "https://pt.wikipedia.org/wiki/%C3%9Arsula_(romance)", "wikipedia")
novo("nico_horta", "Dois romances de Nico Horta (outro romance de Cornélio Penna)", "https://pt.wikipedia.org/wiki/Dois_romances_de_Nico_Horta", "wikipedia")
novo("rayssa_en", "Rayssa Leal (skatista), em inglês", "https://en.wikipedia.org/wiki/Rayssa_Leal", "wikipedia")
novo("istoe_enem", "Enem traz questões sobre mulheres, skatista Rayssa e Carolina Maria de Jesus (IstoÉ)", "https://istoe.com.br/enem-traz-questoes-sobre-mulheres-skatista-rayssa-e-carolina-maria-de-jesus", "artigo")
novo("preconceito_ling", "Preconceito linguístico", "https://pt.wikipedia.org/wiki/Preconceito_lingu%C3%ADstico", "wikipedia")


def fontes(n, *extra):
    return (DESC.format(s=SLUG[n]),) + tuple(extra) + (OBJ,)


F = {
    "16": mc(
        "O texto da revista *Época* conta a história de Elena, jovem atriz que sonhava com Hollywood, filmava a irmã caçula Petra, mudou-se para Nova York, sofreu com depressão e tirou a própria vida quando Petra tinha 7 anos. Vinte anos depois, Petra volta a Nova York para refazer os passos da irmã e transformar as memórias \"em imagem e poesia\". O último parágrafo diz: ***Elena* é um filme** sobre a irmã que parte e a que fica, sobre a busca, a perda, a memória e, \"essencialmente, um filme sobre a **delicadeza**\".\n\nA pergunta: a que gênero o texto pertence e qual a função social dele?",
        "O texto apresenta um filme (o documentário *Elena*, de Petra Costa), resume a história e, no fim, **dá a opinião do autor**: é um filme sobre a delicadeza. Isso é uma **resenha crítica**, cuja função social é **avaliar, por meio de análise crítica, o filme em referência**. Resposta **E**.",
        {"A": "Narrar cenas \"por meio de imagem e poesia\" é o que o **filme** faz. O texto é verbal, escrito por um jornalista, e fala do filme.",
         "B": "As memórias de Petra são o material do filme, não do texto; e o texto não se limita a descrever a separação.",
         "C": "Sintetizar a história seria função de uma sinopse. A resenha resume, mas vai além: no último parágrafo, avalia.",
         "D": "O autor do texto (Vanuchi) não é Petra; ele não conta a própria vida nem lança o filme."},
        "Para descobrir o gênero, olhe o **último parágrafo**: ali costuma aparecer o juízo de valor que separa a resenha (avalia) da sinopse (só resume).",
        [rec("elena_en", "enunciado"), rec("desc16", "correta", "Descomplica")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Resenha crítica de filme"),
         cl(LP, TXT, LEIT, "Resenha × sinopse: resumir e avaliar")],
        "**Objetivo:** reconhecer o gênero resenha e sua função social.\n\n**O que facilita:** o último parágrafo traz claramente a avaliação.\n\n**O que dificulta:** foi uma das questões mais difíceis da prova. A maior parte do texto resume a história, e as alternativas A, B e C descrevem o **filme** com palavras do próprio texto; é preciso separar o texto (resenha) da obra que ele comenta.\n\n**Dados do INEP:** habilidade H3 de Linguagens; dificuldade \"impossível\", a faixa mais alta da escala (nota equivalente 747).",
        "Mostre o trailer de *Elena* e peça uma sinopse (só a história) e uma resenha (história + avaliação) de um filme que os alunos viram. Compare os dois textos para fixar a diferença.\n\n*Atenção:* o filme trata de suicídio; prepare a turma e indique o CVV (188) como canal de apoio.",
        "Petra Costa também dirigiu *Democracia em Vertigem*, indicado ao Oscar de documentário em 2020. Campanhas como o Setembro Amarelo tratam da prevenção do suicídio, tema central do filme.",
        recp("elena_en", "obj"),
        fontes(16)),
    "17": mc(
        "O texto imita um verbete de dicionário para a palavra \"palavra\". Começa com a classificação das gramáticas (substantivo, adjetivo, verbo...) e diz que os poetas classificam as palavras **pela alma**. Depois vem uma série: \"A palavra nuvem **chove**. A palavra triste **chora**. A palavra sono **dorme**. A palavra tempo **passa**. A palavra fogo **queima**.\" E conclui: \"As palavras têm **corpo e alma**\".\n\nA pergunta: por que esse texto, que imita um verbete, é um poema?",
        "Um verbete comum define a palavra de forma objetiva. Aqui, as palavras ganham vida: têm **corpo e alma**, choram, dormem, queimam. É a **metáfora**, linguagem figurada que dá às palavras qualidades de seres e coisas, que transforma o verbete em poema. Resposta **B**.",
        {"A": "O texto fala dos poetas, mas falar **sobre** poesia não faz de um texto um poema (um livro de teoria literária também fala de poetas). O que faz o poema é **como** o texto é escrito.",
         "C": "A gramática aparece para ser contrastada: o texto valoriza o olhar do poeta, que classifica \"pela alma\".",
         "D": "A comparação com as pessoas aparece num trecho, mas o recurso que domina o texto inteiro é a metáfora (\"nuvem chove\", \"triste chora\", \"corpo e alma\").",
         "E": "Dar informações sobre um conceito é o que faz um verbete comum, não um poema."},
        "Separe **tema** (do que o texto fala) de **recurso** (como ele é escrito). A pergunta \"por que é poema?\" pede um recurso de linguagem.",
        [rec("ass17", "A", "Plataforma Assaad"), rec("desc17", "correta", "Descomplica")],
        [cl(LP, LIT, GEN, "Verbete poético: metáforas que dão vida às palavras"),
         cl(LP, FUN, "Funções da linguagem", "Função poética e metalinguagem num falso verbete")],
        "**Objetivo:** identificar o recurso que confere caráter poético a um texto que imita outro gênero.\n\n**O que facilita:** as metáforas são muitas e evidentes.\n\n**O que dificulta:** A é muito atraente: o texto fala de poetas, e quem confunde tema com recurso escolhe A.\n\n**Dados do INEP:** habilidade H4 de Linguagens; dificuldade difícil (nota equivalente 635).",
        "Peça que cada aluno escolha uma palavra e escreva um verbete poético no estilo de Adriana Falcão (\"A palavra ___ ___\"). Depois compare com o verbete do dicionário da mesma palavra.",
        "O texto é do *Pequeno dicionário de palavras ao vento*, de Adriana Falcão, roteirista de cinema e TV. Dicionários poéticos e \"verbetes inventados\" são comuns em perfis de poesia nas redes sociais.",
        recp("obj"),
        fontes(17, ASS.format(n=17))),
    "18": mc(
        "No trecho do romance *Fim*, de Fernanda Torres, um idoso amaldiçoa a calçada portuguesa: \"Morte lenta ao luso infame que inventou a calçada portuguesa.\" \"Quadrados de pedregulho irregular socados à mão. À mão!\" \"Mosaico estúpido. Mania de mosaico.\" \"Buraco, cratera, pedra solta, bueiro-bomba.\" Depois dos setenta, diz ele, a vida vira uma corrida de obstáculos, e a queda é a maior ameaça. Em casa, vai \"de corrimão em corrimão\". Termina: \"Um dia eu caio, hoje não.\"\n\nA pergunta: que recurso caracteriza a organização estrutural do texto?",
        "O texto é feito de frases curtas colocadas **uma ao lado da outra**, sem conectivos: algumas têm verbo (\"Joga concreto em cima e aplaina\"), outras não têm (\"Mosaico estúpido.\", \"Buraco, cratera, pedra solta, bueiro-bomba.\"). Isso é a **justaposição de sequências verbais e nominais**, que imita o pensamento irritado do personagem. Resposta **A**.\n\n*Frase nominal* é a frase sem verbo; *justapor* é pôr lado a lado, sem palavra de ligação.",
        {"B": "Não há jogo com o tempo (voltas ao passado, saltos). O personagem fala do presente e do dia a dia.",
         "C": "Há alguns adjetivos (\"estúpido\", \"traiçoeira\"), mas eles não organizam o texto; o que marca a estrutura são as frases curtas e soltas.",
         "D": "\"Buraco, cratera\" são uma enumeração de obstáculos, não sinônimos usados para ligar as frases.",
         "E": "É o contrário: quase não há conectivos lógicos (porque, portanto, mas). As frases estão soltas."},
        "Quando a pergunta fala em **organização estrutural**, observe o tamanho e a ligação das frases, não o assunto. Frases curtas e sem \"e/mas/porque\" = justaposição.",
        [rec("desc18", "correta", "Descomplica")],
        [cl(LP, TXT, MOD, "Justaposição de frases verbais e nominais"),
         cl(LP, LIT, GEN, "Monólogo interior de um idoso no romance Fim, de Fernanda Torres")],
        "**Objetivo:** reconhecer a organização sintática de um trecho narrativo.\n\n**O que facilita:** as frases nominais são muitas e chamam a atenção.\n\n**O que dificulta:** exige conhecer os termos \"justaposição\" e \"frase nominal\"; E (elementos lógicos) parece técnica e atrai quem não percebe a falta de conectivos.\n\n**Dados do INEP:** habilidade H18 de Linguagens; dificuldade dificílima (nota equivalente 691).",
        "Peça que os alunos marquem de uma cor as frases com verbo e de outra as sem verbo. Depois reescrevam um trecho ligando tudo com conectivos (\"porque\", \"então\") e comparem o efeito: o texto perde a raiva e o ritmo.",
        "Quedas são a principal causa de internação de idosos no Brasil; calçadas irregulares fazem parte das discussões sobre acessibilidade urbana.",
        recp("obj"),
        fontes(18)),
    "19": mc(
        "A reportagem começa com as cenas de violência no Maracanã (pisoteamento, arrastão, agressões, furto a um torcedor atropelado) depois da invasão de torcedores sem ingresso. Diz que isso é reflexo da insegurança do Rio e de como a **violência social se embrenha pelo esporte**. Cita 104 episódios e 11 mortes em 2017, critica a postura **só repressiva** contra torcidas organizadas \"numa sociedade que registra mais de 61 mil homicídios por ano\" e termina com um sociólogo: é impossível separar a violência no futebol \"do panorama de **desordem pública, social, econômica e política** vivida pelo país\".\n\nA pergunta: como a violência no futebol é caracterizada?",
        "O texto liga a violência nos estádios aos problemas do país inteiro: insegurança, homicídios, desordem social e política. A violência do futebol é um **reflexo da precariedade da organização social no país**. Resposta **C**.",
        {"A": "O caso do Maracanã é do Rio, mas os números são do Brasil todo e a conclusão fala \"do país\".",
         "B": "O texto diz que focar só nas torcidas organizadas é **ineficaz**; o problema é maior que elas.",
         "D": "A superlotação aconteceu por invasão, não por falta de espaço no estádio.",
         "E": "Os clubes não são citados como causa."},
        "Procure a **conclusão** do texto e a voz do especialista citada no fim. Em reportagens, a citação final costuma resumir a tese.",
        [rec("desc19", "correta", "Descomplica")],
        [cl(EF, PC, "o esporte", "Violência no futebol como reflexo da desordem social"),
         cl(LP, TXT, LEIT, "Reportagem com dados e voz de especialista")],
        "**Objetivo:** identificar como um fenômeno esportivo é caracterizado numa reportagem.\n\n**O que facilita:** a citação final é explícita.\n\n**O que dificulta:** A e B usam elementos reais do texto (o Rio, as torcidas organizadas).\n\n**Dados do INEP:** habilidade H9 de Linguagens; dificuldade fácil (nota equivalente 504).",
        "Peça que a turma pesquise uma notícia recente de violência no futebol e identifique as causas apontadas. Discuta a diferença entre medidas repressivas (proibir torcidas) e medidas sociais.",
        "Casos de violência entre torcidas e ataques a ônibus de times continuam no noticiário; o Estatuto do Torcedor foi incorporado à Lei Geral do Esporte (Lei nº 14.597/2023).",
        recp("obj"),
        fontes(19)),
    "20": mc(
        "O texto apresenta dados da Pnad 2015 (IBGE): seis em cada dez brasileiros com 15 anos ou mais **não praticam esporte ou atividade física**; os motivos mais citados são **falta de tempo** e de interesse. A prática **aumenta com a escolaridade** (de 17,3% entre os sem instrução a 56,7% entre os com superior completo) e **com a renda** (de 31,1% na classe sem rendimento a 65,2% na de cinco salários mínimos ou mais). A falta de instalações perto de casa foi **pouco citada**.\n\nA pergunta: com base na pesquisa e numa visão ampliada de saúde, que estratégias são necessárias para que o exercício influencie de fato a saúde dos brasileiros?",
        "Os números mostram que quem tem **mais estudo e mais renda** pratica mais. Então, para mudar o quadro, é preciso agir sobre essas condições sociais. A estratégia deve **facilitar a adoção da prática de exercícios com ações ligadas à educação e à distribuição de renda**. Resposta **C**.\n\nUma *visão ampliada de saúde* considera não só o corpo, mas as condições de vida (renda, educação, trabalho, tempo livre).",
        {"A": "Pensa só no corpo (aptidão física) e ignora por que as pessoas não praticam: falta de tempo, renda e estudo.",
         "B": "Combater o sedentarismo é o **objetivo**, não a estratégia. A pergunta pede **como** fazer isso.",
         "D": "O texto diz que a falta de instalações foi pouco citada: \"a não prática estaria menos associada à infraestrutura\".",
         "E": "Incentivo fiscal à iniciativa privada não aparece nos dados nem responde às causas apontadas."},
        "Quando a pergunta diz \"com base na pesquisa\", use os **dados** do texto: aqui eles ligam a prática à escolaridade e à renda.",
        [rec("ass20", "correta", "Plataforma Assaad"), rec("desc20", "B", "Descomplica")],
        [cl(EF, PC, "exercício físico e saúde", "Sedentarismo, renda e escolaridade (Pnad 2015)"),
         cl(EF, PC, "possibilidades de vivência crítica e emancipada do lazer", "Acesso desigual às práticas corporais")],
        "**Objetivo:** relacionar dados estatísticos a uma concepção ampliada de saúde.\n\n**O que facilita:** os percentuais por renda e escolaridade são muito diferentes.\n\n**O que dificulta:** B é verdadeira, mas descreve o objetivo, não a estratégia; D atrai quem não leu a frase final sobre infraestrutura.\n\n**Dados do INEP:** habilidade H10 de Linguagens; dificuldade mediana (nota equivalente 613).",
        "Monte com a turma um gráfico de barras com os percentuais por escolaridade e renda. Depois discuta: se a escola tivesse mais aulas de Educação Física, isso resolveria? O que mais seria preciso?",
        "A Organização Mundial da Saúde recomenda pelo menos 150 minutos semanais de atividade moderada para adultos; o Brasil segue entre os países com alto índice de inatividade física, segundo levantamentos do Ministério da Saúde (Vigitel).",
        recp("ass20", "obj"),
        fontes(20, ASS.format(n=20))),
    "21": mc(
        "No conto \"A escrava\", de Maria Firmina dos Reis, uma senhora abolicionista diz que se espanta de alguém ainda defender a escravidão \"no século dezenove\". Ela lembra a moral religiosa: \"Para que se deu em sacrifício o Homem Deus?\" Se o sangue de Cristo comprou a liberdade do homem, como aceitar a escravidão? Diz que a escravidão é um mal que corrói a sociedade e que prejudica até o comércio e a lavoura, porque o trabalho escravo é forçado.\n\nA pergunta: que aspecto da realidade do século XIX o conto revela?",
        "A personagem usa os valores que os próprios escravocratas diziam defender (a fé cristã, a moral, a família) para mostrar que eles são **contraditórios**: quem se diz cristão não pode aceitar a escravidão. O conto **aponta a hipocrisia do discurso conservador na defesa da escravidão**. Resposta **B**.",
        {"A": "A religião aparece como **argumento contra** a escravidão, não como algo imposto às pessoas escravizadas.",
         "C": "O texto diz o contrário: a escravidão **prejudica** o comércio e a lavoura; não há defesa de violência em nome do progresso.",
         "D": "O declínio agrícola é ligado ao **trabalho forçado**, não a questões raciais.",
         "E": "A personagem fala de forma direta e indignada, não irônica; e não descreve o comportamento de proprietários."},
        "Repare **quais argumentos** a personagem usa: religião e moral. Eram os valores que os escravocratas diziam ter. Quando alguém usa os valores do adversário contra ele, está mostrando uma contradição.",
        [rec("a_escrava", "enunciado"), rec("ursula", "analise"), rec("desc21", "correta", "Descomplica")],
        [cl(LP, LIT, PSOC, "Abolicionismo no conto A escrava, de Maria Firmina dos Reis"),
         cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Romantismo e crítica à escravidão")],
        "**Objetivo:** relacionar um texto literário romântico ao contexto social do século XIX.\n\n**O que facilita:** o tom abolicionista é explícito desde a primeira frase.\n\n**O que dificulta:** a linguagem do século XIX (\"hidra\", \"Gólgota\", \"cancro\") e o fato de a religião aparecer, o que atrai para A.\n\n**Dados do INEP:** habilidade H15 de Linguagens; dificuldade mediana (nota equivalente 573).",
        "Apresente Maria Firmina dos Reis: mulher negra, professora no Maranhão, autora de *Úrsula* (1859), considerado o primeiro romance escrito por uma mulher no Brasil. Compare \"A escrava\" com \"O navio negreiro\", de Castro Alves, e discuta por que ela ficou tanto tempo esquecida.",
        "A obra de Maria Firmina dos Reis foi redescoberta e passou a figurar em listas de vestibulares; o centenário de sua morte, em 2017, trouxe novas edições.",
        recp("a_escrava", "ursula", "obj"),
        fontes(21)),
    "22": mc(
        "**Texto I:** o Mural Eletrônico, do Instituto Nacional de Tecnologia, é um equipamento parecido com um totem, criado para promover a inclusão nas **escolas**: oferece vídeos em Libras, leitura sonora de textos e braille dinâmico, para que \"o acesso à informação\" fique disponível para todos.\n\n**Texto II:** o Surdonews, criado na UFRJ pela jornalista **surda** Roberta Schiaffino durante o **mestrado**, é uma página no Facebook com **notícias apresentadas por surdos em Libras**. Ela explica que 90% do saber vem do conhecimento informal e que a falta de informação isola a comunidade surda.\n\nA pergunta: considerando o tema tecnologias e acessibilidade, em que os dois projetos se aproximam?",
        "Os dois projetos usam tecnologia para fazer a **informação** chegar a pessoas com deficiência: um com totem multimídia, outro com vídeos de notícias em Libras. Em comum, eles têm o objetivo de **disseminar o conhecimento**. Resposta **E**.",
        {"A": "\"Garantir a igualdade\" é forte demais. O Texto I diz que o projeto \"**promete**\" tornar a informação acessível; nenhum dos dois garante igualdade entre as pessoas.",
         "B": "Só o Surdonews foi criado por uma pesquisadora surda. O Mural foi feito por engenheiros e tecnólogos do INT.",
         "C": "Só o Surdonews nasceu num curso de pós-graduação (o mestrado de Roberta).",
         "D": "Só o Mural Eletrônico nasceu para as escolas. O Surdonews está no Facebook, aberto a qualquer pessoa."},
        "Em questões \"os textos se aproximam porque...\", teste cada alternativa nos **dois** textos. Se só vale para um, está errada.",
        [rec("desc22", "correta", "Descomplica")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Tecnologias assistivas e acesso à informação"),
         cl(LP, TXT, LEIT, "Comparação entre duas reportagens de divulgação científica")],
        "**Objetivo:** identificar o ponto comum entre dois textos de divulgação.\n\n**O que facilita:** a palavra \"informação\" aparece nos dois títulos.\n\n**O que dificulta:** B, C e D trazem detalhes verdadeiros, mas de **um** texto só; quem lê com pressa cai nelas. A exagera o que os projetos fazem.\n\n**Dados do INEP:** habilidade H22 de Linguagens; dificuldade difícil (nota equivalente 629).",
        "Faça uma tabela com as alternativas nas linhas e \"Texto I / Texto II\" nas colunas; a turma marca onde cada uma vale. Aproveite para apresentar a Libras, reconhecida como meio legal de comunicação pela Lei nº 10.436/2002.",
        "O tema da redação do ENEM 2017 foi \"Desafios para a formação educacional de surdos no Brasil\". Recursos de acessibilidade como janela de Libras e audiodescrição são exigidos em parte da programação de TV e em sites públicos.",
        recp("obj"),
        fontes(22)),
    "23": mc(
        "No trecho do romance *Fronteira*, de Cornélio Penna, o narrador descreve o **olhar verde** de Maria Santa. Esse olhar \"dizia logo a sua **origem** cruzada e decantada através das **misérias** e dos orgulhos de homens de aventura\" e \"de **mulheres caladas e sofredoras**\" que seguiam maridos e amantes pelas matas, \"expostas às febres, às feras, às cobras do sertão\", sonhando com um pouso onde viver por alguns dias \"a vida ilusória de família\", enquanto os homens procuravam ouro e diamante.\n\nA pergunta: ao descrever os olhos de Maria Santa, que correlações o narrador estabelece?",
        "A descrição começa nos olhos e, num único período longo, vai puxando lembranças: os antepassados aventureiros, as mulheres que sofriam nas matas, as febres, as feras. É como se o pensamento fosse associando uma imagem à outra, num **fluxo de consciência**, e o que aparece nos olhos dela é a **marca de antigos sofrimentos** das gerações anteriores. Resposta **E**.\n\n*Fluxo de consciência* é a técnica que imita o fluir dos pensamentos, com associações livres e frases longas.",
        {"A": "É a armadilha da questão. \"Origem cruzada\" pode sugerir mistura de etnias, mas o texto não fala de raça nem de traços mestiços: o que ele desenvolve é a história de **sofrimentos e aventuras** dos antepassados.",
         "B": "Não há enredo de conquistas da família. Os homens procuravam ouro, mas o texto destaca as misérias, não as vitórias.",
         "C": "As mulheres acompanhavam os maridos \"sempre no encalço dos homens\"; o texto mostra sofrimento e submissão, não conflito com eles.",
         "D": "A vida dos antepassados é descrita como dura e ilusória; não há desejo de vivê-la de novo."},
        "Em descrições longas de romances introspectivos, siga o caminho do pensamento: de onde parte (os olhos) e aonde chega (os sofrimentos do passado). A resposta costuma estar no ponto de chegada.",
        [rec("nico_horta", "enunciado"), rec("desc23", "correta", "Descomplica")],
        [cl(LP, LIT, REPR, "Fluxo de consciência e memória ancestral em Fronteira, de Cornélio Penna"),
         cl(LP, LIT, GEN, "Romance introspectivo: descrição que vira evocação do passado")],
        "**Objetivo:** interpretar uma descrição literária e o procedimento narrativo que a organiza.\n\n**O que facilita:** o campo semântico do sofrimento (misérias, sofredoras, febres, feras).\n\n**O que dificulta:** o período é longo e o vocabulário é difícil (\"decantada\", \"arcadas superciliares\"); A é muito atraente por causa de \"origem cruzada\".\n\n**Dados do INEP:** habilidade H16 de Linguagens; dificuldade difícil (nota equivalente 660).",
        "Leia o trecho em voz alta sem pausas, para a turma sentir o fôlego do período único. Depois peça que desenhem o caminho do pensamento do narrador (olhos → antepassados → mulheres → sertão → ouro).",
        "Cornélio Penna é um autor menos lido do romance introspectivo de 1930; a exploração do ouro em Minas Gerais, pano de fundo do trecho, segue tema de debates sobre garimpo ilegal hoje, como na Terra Yanomami.",
        recp("nico_horta", "obj"),
        fontes(23)),
    "24": mc(
        "No artigo \"O complexo de falar difícil\", o autor imagina alguém entrando na padaria às 7 da manhã e pedindo: \"Por obséquio, Vossa Senhoria teria a hipotética possibilidade de estabelecer com minha pessoa uma relação de compra e venda, mediante as imposições dos códigos Civil e do Consumidor, para que seja possível a obtenção de 10 pãezinhos...?\" em vez de \"Bom dia! O senhor poderia me vender cinco reais de pão francês?\". Ele critica a cultura que valoriza quem **parece** inteligente, diz que \"falar difícil\" de verdade é usar o simples com coerência e coesão, e admite que o português rebuscado tem lugar em **documentos jurídicos**.\n\nA pergunta: ao usar a fala rebuscada no exemplo do pão, o que o autor evidencia?",
        "O exemplo é engraçado justamente porque aquela linguagem está **fora de lugar**: na padaria, pede-se pão de forma simples. O próprio autor diz que o juridiquês tem seu lugar, nos documentos jurídicos. Ele evidencia a importância da **adequação da linguagem à situação de comunicação**. Resposta **E**.",
        {"A": "O \"notável saber jurídico\" é citado com ironia; o autor diz que quem o tem precisa saber **quando** usá-lo.",
         "B": "O autor critica a valorização de quem **demonstra** ser inteligente em vez de quem é.",
         "C": "É a armadilha: falar difícil para parecer inteligente é exatamente o que o texto **critica**.",
         "D": "Coesão, coerência e documentos jurídicos aparecem no texto, mas o exemplo do pão mostra outra coisa: uma fala inadequada ao lugar."},
        "Exemplo exagerado num artigo de opinião serve para **ridicularizar** uma atitude. Pergunte: o que o autor está criticando com ele?",
        [rec("preconceito_ling", "analise"), rec("desc24", "correta", "Descomplica")],
        [cl(LP, ASP, CTX, "Adequação da linguagem: juridiquês na padaria"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Exemplo hiperbólico como argumento")],
        "**Objetivo:** reconhecer o efeito de um exemplo exagerado num artigo de opinião.\n\n**O que facilita:** o humor do exemplo e a frase sobre quando usar o português rebuscado.\n\n**O que dificulta:** C e B repetem ideias do texto com o sinal trocado.\n\n**Dados do INEP:** habilidade H26 de Linguagens; dificuldade fácil (nota equivalente 514).",
        "Proponha o desafio inverso: reescrever um trecho de contrato ou de bula em linguagem simples. Apresente o movimento da linguagem simples, adotado por órgãos públicos para tornar documentos compreensíveis.",
        "Tribunais e órgãos públicos brasileiros vêm adotando programas de linguagem simples; o Conselho Nacional de Justiça lançou em 2023 um pacto pela linguagem simples no Judiciário.",
        recp("preconceito_ling", "obj"),
        fontes(24)),
    "25": mc(
        "A notícia da CNN Brasil conta que a âncora do jornal, que também anda de skate, comemorou a **prata de Rayssa Leal** no skate street em Tóquio, a atleta mais nova a subir ao pódio pelo Brasil. Ela disse: \"Temos que parar de ficar enquadrando as pessoas dentro de regras. A gente vive num padrão no qual **a menina ganha boneca**, mas por que também não fazer um esporte de aventura? Por que **o homem pode se machucar**, cair de joelhos, e **a menina tem que estar sempre lindinha**?\"\n\nA pergunta: que relação a jornalista questiona entre a conquista da skatista e o quê?",
        "As perguntas da jornalista atacam o padrão de que esporte de aventura, com tombos e machucados, é coisa de menino. A vitória de Rayssa mostra que esse padrão não faz sentido. Ela promove a **desconstrução da noção do skate como modalidade masculina**. Resposta **C**.",
        {"A": "Ela cita o próprio exemplo (gosta de dar notícia e de andar de skate), mas como ilustração; o questionamento é sobre os padrões de gênero.",
         "B": "A presença de mulheres no skate street é um fato (Rayssa competiu). A jornalista não discute a entrada delas na modalidade, e sim o **estereótipo** que diz que o skate é masculino.",
         "D": "Ser a mais jovem no pódio é uma informação da notícia; a jornalista não questiona isso.",
         "E": "A medalha é o ponto de partida; o discurso usa a conquista para questionar estereótipos, não fala da conquista em si."},
        "A pergunta fala em \"questionamentos\": procure as **perguntas** da fala citada. Elas mostram o que está sendo posto em xeque.",
        [rec("rayssa_en", "enunciado"), rec("istoe_enem", "analise", "IstoÉ"), rec("desc25", "correta", "Descomplica")],
        [cl(EF, PC, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Skate e estereótipos de gênero"),
         cl(EF, PC, "o esporte", "Representatividade feminina: Rayssa Leal em Tóquio")],
        "**Objetivo:** identificar o questionamento central de uma fala citada numa notícia esportiva.\n\n**O que facilita:** as perguntas da jornalista são diretas (boneca × esporte de aventura).\n\n**O que dificulta:** B é próxima, mas trata de participação, não de estereótipo.\n\n**Dados do INEP:** habilidade H9 de Linguagens; dificuldade facílima (nota equivalente 484).",
        "Faça uma enquete: quais esportes a turma acha \"de menino\" e \"de menina\"? Depois mostre atletas que quebram esses padrões (Rayssa no skate, Marta no futebol) e discuta de onde vêm essas ideias.",
        "Rayssa Leal ganhou o bronze em Paris 2024, tornando-se a mais jovem brasileira com duas medalhas olímpicas. O skate entrou no programa olímpico em Tóquio 2020.",
        recp("rayssa_en", "istoe_enem", "obj"),
        fontes(25)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2020, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_regular_D1_CD1"
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
PSOC = "produção literária e processo social"
EXPR = "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
ARV = "Produção e recepção de textos artísticos"
PC = "Estudo das práticas corporais"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2020/primeiro-dia/{s}/"

SLUG = {
    16: "reinvencoes-dos-operarios-quanto-condicoes-aviltantes",
    17: "com-base-no-texto-relacao-entre-saude-e-estilos-de-vida",
    18: "no-poema-descricao-lirica-objeto-representado-e-orientada-por-um-olhar-que",
    19: "essa-peticao-de-habeas-corpus-ao-transgredir-o-rigor-da-linguagem-juridica",
    20: "de-acordo-com-o-tecto-e-possivel-identificar-o-empreendedor-de-palco-por",
    21: "o-fragmento-faz-parte-da-cancao-brasileira-contemporanea-e-celebra-cultura",
    22: "esse-anuncio-publicitario-propoe-solucoes-para-um-problema-social-recorrente",
    23: "repeticoes-e-frases-curtas-constituem-procedimentos-linguisticos-importantes",
    24: "esse-decreto-pauta-se-na-ideia-de-que-o-uso-gerundio-como-desculpa-de-ineficiencia",
    25: "obra-de-joseph-kosuth-data-de-1965-e-se-constitui-por-uma-fotografia",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
# páginas da Plataforma Assaad que a busca associou a cada questão
ASS = {16: "https://plataformaassaad.com.br/?p=12002", 17: "https://plataformaassaad.com.br/?p=12006",
       19: "https://plataformaassaad.com.br/?p=12011", 20: "https://plataformaassaad.com.br/?p=12014",
       22: "https://plataformaassaad.com.br/questao-22-caderno-azul-do-enem-2020/",
       24: "https://plataformaassaad.com.br/?p=12026", 25: "https://plataformaassaad.com.br/?p=12029"}
for k, u in ASS.items():
    novo(f"ass{k}", f"Questão {k}: resolução comentada (Plataforma Assaad)", u, "comentario")
AG17 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/educacao-fisica/13-enem-2020-uma-das-mais-contundentes-criticas-ao-discurso-da-aptidao-fisica-relacionada-a-saude-esta-no-carater.php"
AG21 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/musica/07-enem-2020-o-fragmento-faz-parte-da-cancao-brasileira-contemporanea-e-celebra-a-cultura-popular-nordestina.php"
AG25 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/arte-contemporanea/04-enem-2020-trata-se-de-um-exemplo-de-arte-conceitual-que-revela-o-paradoxo-entre-verdade-e-imitacao-ja-que-a.php"
novo("agatha17", "Questão 17: resolução comentada (Projeto Agatha Edu)", AG17, "comentario")
novo("agatha21", "Questão 21: resolução comentada (Projeto Agatha Edu)", AG21, "comentario")
novo("agatha25", "Questão 25: resolução comentada (Projeto Agatha Edu)", AG25, "comentario")
MIG = "https://www.migalhas.com.br/quentes/339040/site-migalhas-e-citado-na-prova-do-enem-deste-domingo"
novo("migalhas", "Site Migalhas é citado na prova do Enem: a história do \"habeas pinho\" (Migalhas)", MIG, "artigo")
novo("kosuth_wiki", "One and Three Chairs (Wikipédia, em inglês)", "https://en.wikipedia.org/wiki/One_and_Three_Chairs", "wikipedia")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + ((ASS[k],) if k in ASS else ()) + tuple(extra)


F = {
    "16": mc(
        "No conto \"A maior ponte do mundo\", de Domingos Pellegrini, o narrador e outros operários (entre eles, 50 Volts) vão pedir a conta porque o trabalho na obra é desumano. Passam por encarregado, engenheiro e supervisor. O engenheiro diz que a companhia está empenhada na ponte e que eles não podem sair \"sem mais nem menos\"; o supervisor diz que, \"se era falta de mulher\", eles davam um jeito. Por fim, o engenheiro diz que muitas companhias trabalham na ponte com prejuízo, \"por uma questão de **honra**\", e que a ponte é \"um **orgulho nacional**\".\n\nA pergunta: das tentativas dos representantes do empregador de neutralizar a reivindicação, qual é a mais forte?",
        "As primeiras tentativas falham (o empurra-empurra entre chefes, a oferta grosseira do supervisor). O argumento final é o mais pesado: o engenheiro tenta fazer os operários se sentirem parte da empresa (\"a nossa companhia nunca ia esquecer\") e da nação (\"orgulho nacional\"). É o **apelo pela identificação com a empresa, estendido ao amor patriótico**. Resposta **E**.",
        {"A": "O vaivém entre encarregado, engenheiro e supervisor mostra a burocracia, mas não é um argumento para convencer os operários a ficar.",
         "B": "O engenheiro cita prejuízo, mas das companhias; ele não pede que os operários fiquem por causa do prejuízo, e sim por honra.",
         "C": "O sujeito de paletó apenas \"encosta\"; o texto não diz que é segurança nem que intimida alguém.",
         "D": "A oferta do supervisor é ofensiva e rebaixa os operários (\"não era bicho\"); não é a tentativa mais forte, e sim a mais grosseira."},
        "Quando a questão pede o argumento \"mais forte\", procure o **último** e o mais amplo: aqui, a passagem da empresa para a nação.",
        [rec("desc16", "correta", "Descomplica"), rec("ass16", "D", "Plataforma Assaad")],
        [cl(LP, LIT, PSOC, "Conto de Pellegrini: condições de trabalho e discurso patriótico do patrão"),
         cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Estratégias de persuasão dos chefes diante da reivindicação operária")],
        "**Objetivo:** reconhecer, numa narrativa, as estratégias argumentativas de personagens em conflito.\n\n**O que facilita:** as palavras \"honra\" e \"orgulho nacional\" fecham o trecho.\n\n**O que dificulta:** o discurso indireto livre mistura as falas sem aspas, e a fala do supervisor (D) choca e chama a atenção.\n\n**Dados do INEP:** habilidade H17 de Linguagens; dificuldade mediana (nota equivalente 619).",
        "Peça que a turma marque no texto quem fala cada frase (narrador, engenheiro, supervisor, 50 Volts), já que não há aspas. Depois ordene os argumentos do mais fraco ao mais forte.",
        "Grandes obras públicas (estádios, hidrelétricas) já foram alvo de greves e denúncias de trabalho degradante; o discurso de \"orgulho nacional\" costuma acompanhar essas obras.",
        recp("desc16", "ass16"),
        fontes(16)),
    "17": mc(
        "O texto critica o discurso da **aptidão física relacionada à saúde**: ele é individualista, apresenta \"o indivíduo como o problema e a mudança do estilo de vida como a solução\" e supõe que todos são livres para escolher seus hábitos. Mas vivemos numa sociedade dividida em **classes sociais**, em que nem todos têm condições econômicas de levar uma vida ativa e saudável; há **desigualdades estruturais** que dificultam isso.\n\nA pergunta: com base no texto, como fica a relação entre saúde e estilos de vida?",
        "O autor desloca o foco do indivíduo para a sociedade: hábitos saudáveis dependem de condições econômicas, políticas e sociais. A relação **problematiza a organização social e seu impacto na mudança de hábitos dos indivíduos**. Resposta **D**.",
        {"A": "É a ideia que o texto **critica**: a de que basta mudar hábitos individuais.",
         "B": "O texto nega a homogeneidade: diz que não existe uma cultura homogênea em que todos escolhem livremente.",
         "C": "O texto não defende resolver a saúde só com exercícios; diz que isso ignora outros determinantes.",
         "E": "É de novo a visão criticada (aptidão física = saúde)."},
        "Cuidado com textos que **descrevem uma ideia para criticá-la**: as alternativas A, B, C e E repetem o discurso que o autor rejeita.",
        [rec("desc17", "correta", "Descomplica"), rec("agatha17", "A", "Projeto Agatha Edu")],
        [cl(EF, PC, "exercício físico e saúde", "Crítica ao discurso individualista da aptidão física"),
         cl(EF, PC, "práticas corporais e autonomia", "Determinantes sociais da saúde e desigualdade de acesso")],
        "**Objetivo:** reconhecer a crítica a um discurso sobre saúde e exercício físico.\n\n**O que facilita:** o último período do texto parafraseia a alternativa D.\n\n**O que dificulta:** quem lê rápido associa \"saúde\" e \"exercício\" às alternativas A e E.\n\n**Dados do INEP:** habilidade H10 de Linguagens; dificuldade fácil (nota equivalente 533).",
        "Pergunte à turma o que é preciso, além de vontade, para praticar atividade física (tempo livre, segurança, praça, dinheiro). Ligue as respostas à ideia de desigualdade estrutural.",
        "Pesquisas do IBGE (PNS) mostram que a prática de atividade física no lazer cresce com a renda e a escolaridade.",
        recp("desc17", "agatha17", "ass17"),
        fontes(17, AG17)),
    "18": mc(
        "O poema \"Retrato de homem\", de Laís Corrêa de Araújo, descreve um homem com imagens duras e fechadas: um muro \"feito vértebra a vértebra e escuro\", rostos em \"diques de sombra\", poços com \"lodo de ira e de tensão\", entre o cimento e a testa \"um vão\", \"compassos de evasão\" que sondam \"a solitude nua\". No fim: \"na armadura de coisa salobra, um só segredo: a polpa toda é fruição de medo\".\n\nA pergunta: a descrição lírica é orientada por um olhar que faz o quê?",
        "Por fora, o homem é muro, casca, armadura (austeridade, dureza). Por dentro, o poema revela \"um vão\", solidão, ira, tensão e, no fim, a polpa feita de **medo**. O olhar **desvela sentimentos de vazio e angústia sob a aparente austeridade**. Resposta **A**.",
        {"B": "O poema não fala em superar o sofrimento nem em desilusão com essa possibilidade; ele mostra o que está escondido.",
         "C": "Não há uso de força física no poema; a \"armadura\" é imagem de proteção, não de violência.",
         "D": "O poema não relaciona a solidão a determinações culturais.",
         "E": "Imagens urbanas (cimento, rua) aparecem, mas para mostrar o fechamento do homem, não o dinamismo da cidade."},
        "Observe o contraste entre **casca e polpa**: o poema vai de fora (muro, armadura) para dentro (vão, medo).",
        [rec("desc18", "correta", "Descomplica")],
        [cl(LP, LIT, GEN, "Poema lírico: a dureza externa e o medo interior de um homem"),
         cl(LP, GRA, "Semântica e sentido das palavras", "Metáforas de contenção (muro, armadura) e de vazio (vão, poço)")],
        "**Objetivo:** interpretar o olhar que organiza a descrição num poema de imagens densas.\n\n**O que facilita:** o último dístico (\"a polpa toda é fruição de medo\").\n\n**O que dificulta:** as imagens são herméticas e o vocabulário é raro (*salobra*, *falange*, *solitude*).\n\n**Dados do INEP:** habilidade H16 de Linguagens; dificuldade difícil (nota equivalente 656).\n\n**Fontes:** a Descomplica indica A, como o gabarito oficial. O resumo de busca da página da Plataforma Assaad pareceu marcar A como incorreta; não foi possível ler a resolução completa, e seguimos o gabarito.",
        "Divida a lousa em \"por fora\" e \"por dentro\" e peça que a turma distribua as imagens do poema nas duas colunas.",
        "O tema da solidão e da dificuldade de expressar sentimentos aparece em campanhas sobre saúde mental masculina (como o Novembro Azul, que também trata do cuidado com a saúde do homem).",
        recp("desc18"),
        fontes(18)),
    "19": mc(
        "O texto é uma **petição de habeas corpus em versos**, no formato de cordel, dirigida a um juiz. O \"instrumento do crime\" não é faca nem revólver, \"é um violão\". O autor pergunta se é crime um desgraçado perambular pela rua cantando suas dores, pede que o juiz \"não sufoque o cantar que vem da rua\" e termina com a fórmula jurídica: \"pedimos, enfim, deferimento\".\n\nA pergunta: ao transgredir o rigor da linguagem jurídica, a petição faz o quê?",
        "Escrita em versos, com humor e lirismo, a petição troca o tom frio do processo por um tom de simpatia: o \"crime\" (entre aspas) vira um violão, e o réu, um cantor de rua. Esse **jogo de linguagem atenua a gravidade do delito**. Resposta **C**.",
        {"A": "O texto é poético e cheio de sentidos figurados; não é objetivo nem só denotativo.",
         "B": "Os termos jurídicos (processo, autos, deferimento) estão ali, mas o objetivo não é mostrar que o cordel explora o direito; é aliviar a acusação.",
         "D": "A forma de cordel não compromete o pedido; ao contrário, torna-o mais simpático.",
         "E": "\"Crime\" e \"contravenção\" não são apresentados como sinônimos; as aspas em \"crime\" ironizam a palavra."},
        "Pergunte: **qual efeito** o autor quer causar no juiz ao escrever em versos? A resposta está no efeito sobre o leitor.",
        [rec("desc19", "correta", "Descomplica"), rec("migalhas", "enunciado", "Migalhas"), rec("ass19", "D", "Plataforma Assaad")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Petição jurídica escrita em cordel"),
         cl(LP, ASP, REG, "Quebra do registro formal jurídico e efeito de sentido")],
        "**Objetivo:** reconhecer o efeito da mistura de gêneros (petição jurídica e cordel).\n\n**O que facilita:** o contraste entre faca/revólver e violão.\n\n**O que dificulta:** B parece verdadeira porque há termos jurídicos no texto.\n\n**Contexto:** segundo o site Migalhas, os versos são atribuídos a Ronaldo Cunha Lima (ex-governador da Paraíba), escritos em Campina Grande em 1955 depois da apreensão do violão de um grupo de boêmios; a petição ficou conhecida como \"habeas pinho\".\n\n**Dados do INEP:** habilidade H4 de Linguagens; dificuldade difícil (nota equivalente 657).",
        "Peça que os alunos reescrevam a petição em linguagem jurídica \"normal\" e comparem o efeito das duas versões sobre o juiz.",
        "Iniciativas de linguagem simples no Judiciário (como o Pacto Nacional pela Linguagem Simples, lançado pelo CNJ em 2023) discutem como tornar a linguagem jurídica mais acessível.",
        recp("desc19", "migalhas"),
        fontes(19, MIG)),
    "20": mc(
        "O texto \"Por que a indústria do empreendedorismo de palco irá destruir você\" ironiza os livros e palestras de autoajuda para empreendedores: antes os livros ensinavam fluxo de caixa; hoje dizem \"Acredite, você irá vencer!\". O vocabulário é cheio de termos em inglês (*mindset*, *networking*, *coworking*, *deadline*...) e frases feitas (\"você está a um único centímetro da vitória\", \"seu mindset não está ajustado\", \"seja mais proativo\").\n\nA pergunta: como se pode identificar o \"empreendedor de palco\"?",
        "O texto quase inteiro é uma imitação do jeito de falar desse personagem: jargões em inglês, frases motivacionais, clichês repetidos. O que o identifica são os **padrões de linguagem por ele utilizados**. Resposta **D**.",
        {"A": "Há um livro citado (\"a estratégia do oceano azul\"), mas o texto diz que \"o pacote de livros é sempre idêntico\"; os livros não são o traço que o define.",
         "B": "As palavras em inglês fazem parte do jargão, não provam habilidade na língua inglesa.",
         "C": "As experiências são \"passadas da mesma forma\"; o que se destaca é o modo de falar delas.",
         "E": "O \"precinho bacana\" é ironia sobre a venda constante; o texto não diz que os treinamentos são baratos."},
        "Quando um texto **imita o jeito de falar** de alguém (com repetições e jargões), a questão costuma tratar de padrões de linguagem.",
        [rec("desc20", "correta", "Descomplica"), rec("ass20", "B", "Plataforma Assaad")],
        [cl(LP, ASP, REG, "Jargão e estrangeirismos do discurso de coaching e empreendedorismo"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica irônica ao 'empreendedorismo de palco'")],
        "**Objetivo:** reconhecer marcas de linguagem que caracterizam um grupo social.\n\n**O que facilita:** a lista de jargões é longa e explícita.\n\n**O que dificulta:** pouco; B é o desvio de quem vê só os estrangeirismos.\n\n**Dados do INEP:** habilidade H29 de Linguagens; dificuldade fácil (nota equivalente 559).",
        "Peça que a turma traga frases de vídeos motivacionais das redes sociais e monte um \"dicionário do empreendedor de palco\".",
        "Influenciadores que vendem cursos de enriquecimento rápido e \"mentorias\" seguem em alta nas redes, e órgãos de defesa do consumidor alertam para promessas enganosas.",
        recp("desc20", "ass20"),
        fontes(20)),
    "21": mc(
        "Na canção \"Leão do Norte\", de Lenine e Paulo César Pinheiro, o eu lírico se identifica com dezenas de elementos de **Pernambuco**: Mateus e Bastião do boi-bumbá, os bonecos de Mestre Vitalino, a ciranda de Itamaracá, versos de Carlos Pena Filho, o frevo de Capiba, a Orquestra Armorial, o rio Capibaribe num livro de João Cabral, o mamulengo de São Bento do Una, o maracatu, um auto de Ariano Suassuna, a Feira de Caruaru, Frei Caneca, Nova Jerusalém, Luiz Gonzaga, o mangue, Casa Forte. E termina: \"Sou de Pernambuco, sou o Leão do Norte\".\n\nA pergunta: o artista exalta as diferentes manifestações culturais de que modo?",
        "A letra é um mapa afetivo de Pernambuco: **lugares** (Itamaracá, Caruaru, São Bento do Una, Nova Jerusalém, Casa Forte, Capibaribe), **manifestações** (boi-bumbá, ciranda, mamulengo, maracatu) e **heróis locais** (Frei Caneca). É a **identificação dos lugares pernambucanos, das manifestações culturais e dos heróis locais**, que fazem da canção uma referência à cultura popular nordestina. Resposta **B**.",
        {"A": "É a grande armadilha. A lista de linguagens é longa e parece completa, mas a alternativa fala em \"artistas populares\" e em patrimônio \"nacional\", enquanto a canção mistura nomes eruditos (João Cabral, Orquestra Armorial, Ariano) e se ancora num lugar específico: Pernambuco.",
         "C": "A canção não transforma o popular em erudito; ela põe os dois lado a lado.",
         "D": "A letra não fala só de festas; inclui escritores, músicos, artesãos, rios e bairros.",
         "E": "Cita só parte das manifestações e as reduz a teatro religioso; a canção vai muito além disso."},
        "Repare no **último verso** (\"Sou de Pernambuco\"): a canção é sobre um lugar. A alternativa que nomeia esse lugar tem vantagem.",
        [rec("desc21", "correta", "Descomplica"), rec("agatha21", "correta", "Projeto Agatha Edu")],
        [cl(ART, ARV, "Música", "Leão do Norte: canção que mapeia a cultura de Pernambuco"),
         cl(ART, ARV, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Cultura popular e erudita nordestina (maracatu, mamulengo, Armorial)")],
        "**Objetivo:** reconhecer como uma canção constrói a identidade cultural de uma região.\n\n**O que facilita:** o refrão final localiza tudo em Pernambuco.\n\n**O que dificulta:** as alternativas são longas e quase todas descrevem algo que está na letra; a diferença está em detalhes (\"nacional\", \"artistas populares\", \"transforma o popular em erudito\"). Pela nota do INEP, é uma das questões mais difíceis de todo o ENEM 2020.\n\n**Dados do INEP:** habilidade H13 de Linguagens; dificuldade classificada como impossível (nota equivalente 1089).",
        "Projete um mapa de Pernambuco e peça que os alunos localizem os lugares citados na canção. Depois separe, na lousa, nomes eruditos e populares.",
        "O frevo é Patrimônio Cultural Imaterial da Humanidade (UNESCO, 2012) e o maracatu é patrimônio cultural do Brasil registrado pelo IPHAN.",
        recp("desc21", "agatha21"),
        fontes(21, AG21)),
    "22": mc(
        "O anúncio do Ministério do Esporte tem o título \"**Respeita as torcedoras!**\" sobre a foto de mulheres torcendo. Ele lista: \"Conversar?\" ✔, \"Torcer juntos?\" ✔, \"Tocar sem permissão?\" ✘, \"Empurrar?\" ✘. Embaixo: \"Se sentiu desrespeitada? Denuncie: disque 180\", e as hashtags #respeitaasminas e #geralnapaz.\n\nA pergunta: o anúncio propõe soluções para um problema social recorrente ao fazer o quê?",
        "O anúncio **educa** (mostra o que pode e o que não pode) e oferece um **canal de denúncia**. São ações de **conscientização para reduzir a violência de gênero em eventos esportivos**. Resposta **A**.",
        {"B": "O anúncio não divulga políticas públicas para serem compartilhadas; ele orienta comportamentos e indica onde denunciar.",
         "C": "Não há regras novas para torcidas; há orientações de respeito.",
         "D": "O anúncio não fala de consequências (punições) das condutas ofensivas.",
         "E": "Um anúncio publicitário não regulamenta normas; ele conscientiza."},
        "Em campanhas, identifique **o problema** (assédio às torcedoras) e **o que a peça faz** (orienta e indica a denúncia).",
        [rec("desc22", "correta", "Descomplica"), rec("ass22", "B", "Plataforma Assaad")],
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Campanha contra o assédio a torcedoras"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Símbolos de certo e errado no anúncio")],
        "**Objetivo:** identificar a finalidade de um anúncio de utilidade pública.\n\n**O que facilita:** os símbolos de certo e errado e o número de denúncia.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n**Dados do INEP:** habilidade H2 de Linguagens; dificuldade facílima (nota equivalente 452).",
        "Peça que os alunos criem um anúncio no mesmo formato (pode/não pode) para outro espaço: escola, transporte público, festas.",
        "O Ligue 180 (Central de Atendimento à Mulher) segue ativo; clubes e federações têm feito campanhas contra assédio nos estádios.",
        recp("desc22", "ass22"),
        fontes(22)),
    "23": mc(
        "No conto \"O importado vermelho de Noé\", de André Sant'Anna, o narrador diz que tem empresas, é digno do visto americano e vai a Nova York porque \"está chovendo dinheiro\" lá (\"Deu no rádio\"). Repete que o dinheiro é para quem tem poder de compra e visto do consulado. Reclama de pedestres e **carros nacionais** na via onde trafega \"o meu carro vermelho, importado da Alemanha\" (frase repetida). E ameaça: \"Ao chegar em Nova York, tomarei providências\".\n\nA pergunta: por que as repetições e as frases curtas são importantes para entender o tema?",
        "As frases curtas e repetidas imitam o pensamento do narrador, que gira em torno de poucas ideias: dinheiro, visto, carro importado. Ele se acha superior aos pedestres e aos carros nacionais e crê numa notícia absurda. O recurso **expressa a futilidade do discurso de poder e de distinção do narrador**. Resposta **A**.",
        {"B": "O narrador não tem angústias existenciais; ele é vaidoso e superficial.",
         "C": "Nova York aparece como símbolo de dinheiro, mas a crítica é ao narrador, não aos brasileiros em geral.",
         "D": "O dinheiro está presente, mas a repetição revela a vaidade e a pobreza do pensamento do narrador; a crítica ao capitalismo em geral é ampla demais.",
         "E": "O texto não critica estereótipos sociais; ele expõe o discurso de um narrador elitista por dentro."},
        "Quando um narrador **repete** as mesmas frases, pergunte: o que isso mostra sobre o jeito de pensar dele?",
        [rec("desc23", "correta", "Descomplica")],
        [cl(LP, LIT, EXPR, "Repetição e frases curtas para caricaturar um narrador elitista"),
         cl(LP, LIT, PSOC, "Ostentação e distinção social na ficção contemporânea")],
        "**Objetivo:** relacionar recursos linguísticos (repetição, frases curtas) à construção do tema de um conto.\n\n**O que facilita:** o absurdo de \"chover dinheiro em Nova York\" e a insistência no carro importado.\n\n**O que dificulta:** C, D e E também soam como críticas sociais plausíveis; é preciso notar que o alvo é o próprio narrador. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H22 de Linguagens; dificuldade dificílima (nota equivalente 689).\n\n**Fontes:** só encontramos a resolução da Descomplica; o gabarito oficial confirma a letra A.",
        "Leia o trecho em voz alta, com tom de vaidade. Pergunte à turma o que o narrador acha importante e o que isso diz sobre ele.",
        "A ostentação nas redes sociais (carros, viagens, marcas) é um tema próximo do conto.",
        recp("desc23"),
        fontes(23)),
    "24": mc(
        "O texto é um decreto real do governo do Distrito Federal (2007) que \"**Demite o Gerúndio**\" de todos os órgãos do governo e proíbe \"o uso do gerúndio para desculpa de INEFICIÊNCIA\".\n\nA pergunta: o decreto se baseia na ideia de que o gerúndio, como desculpa de ineficiência, indica o quê?",
        "O decreto mira o chamado **gerundismo**: \"vou estar enviando\", \"estamos verificando\". O gerúndio expressa uma ação **em andamento**, que nunca termina. Usado como desculpa, ele indica a **continuidade de um processo** que não se conclui. Resposta **D**.",
        {"A": "É o oposto: o gerúndio indica ação em curso, não concluída.",
         "B": "O gerúndio não marca a realização de um evento pontual.",
         "C": "Repetição seria \"ficar fazendo de novo\"; o gerúndio aqui marca duração, algo que não termina.",
         "E": "O gerundismo pode até servir para enrolar, mas o valor gramatical que o decreto explora é o de ação contínua, não de passar a responsabilidade a outro."},
        "Lembre o valor básico do gerúndio (-ndo): **ação em andamento**. O decreto brinca exatamente com isso.",
        [rec("desc24", "correta", "Descomplica"), rec("ass24", "E", "Plataforma Assaad")],
        [cl(LP, GRA, "Morfologia (classes de palavras)", "Valor aspectual do gerúndio: ação em curso (gerundismo)"),
         cl(LP, ASP, REG, "Tempos e modos verbais: crítica ao gerundismo no serviço público")],
        "**Objetivo:** reconhecer o valor de sentido de uma forma verbal explorado num texto humorístico.\n\n**O que facilita:** a expressão \"desculpa de ineficiência\".\n\n**O que dificulta:** E parece razoável para quem pensa no atendimento que \"empurra\" o problema.\n\n**Dados do INEP:** habilidade H27 de Linguagens; dificuldade difícil (nota equivalente 661).",
        "Liste frases de telemarketing (\"vou estar transferindo\") e peça que os alunos as reescrevam sem gerúndio. Discuta o que muda no compromisso de quem fala.",
        "O debate sobre o gerundismo voltou com o atendimento por robôs e chatbots, que também costumam usar fórmulas como \"estamos verificando\".",
        recp("desc24", "ass24"),
        fontes(24)),
    "25": mc(
        "A obra *One and Three Chairs* (Uma e três cadeiras), de Joseph Kosuth (1965), reúne três coisas lado a lado: uma **cadeira real**, uma **fotografia** dessa cadeira e um quadro com o **verbete \"cadeira\"** de dicionário. É um exemplo de **arte conceitual** que revela o paradoxo entre verdade e imitação.\n\nA pergunta: o paradoxo existe porque a arte faz o quê?",
        "A cadeira real é a coisa; a foto e o verbete são formas de **representá-la** (pela imagem e pela palavra). A obra faz pensar que a arte não é a realidade, mas uma forma de representá-la. Resposta **A**.",
        {"B": "Há três versões da cadeira, mas a obra não trata de repetição e variação; trata da relação entre coisa e representação.",
         "C": "É a armadilha. A obra não diz que a arte é indefinível; ela propõe uma reflexão precisa sobre arte como representação.",
         "D": "A obra não fala de durabilidade nem de registro para resistir ao tempo.",
         "E": "O verbete é só uma das três formas; a arte não se aproxima da definição de dicionário para \"redesenhar a verdade\"."},
        "Em arte conceitual, a **ideia** vale mais que o objeto. Pergunte: que ideia nasce de ver a coisa, a foto e a palavra juntas?",
        [rec("desc25", "correta", "Descomplica"), rec("agatha25", "A", "Projeto Agatha Edu"), rec("ass25", "C", "Plataforma Assaad"), rec("kosuth_wiki", "enunciado")],
        [cl(ART, ARV, "Artes Visuais", "Arte conceitual: One and Three Chairs, de Kosuth"),
         cl(ART, ARV, "Conteúdos estruturantes das linguagens artísticas", "Realidade e representação (mimese) na arte")],
        "**Objetivo:** compreender a proposta de uma obra de arte conceitual.\n\n**O que facilita:** o enunciado explica a obra e já fala em \"verdade e imitação\".\n\n**O que dificulta:** C usa uma ideia comum sobre arte contemporânea (\"depende de quem vê\"). Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H12 de Linguagens; dificuldade dificílima (nota equivalente 699).",
        "Faça a obra na sala: um objeto real, uma foto dele e a palavra escrita num papel. Pergunte qual dos três \"é\" o objeto e por quê.",
        "Imagens geradas por inteligência artificial reacendem a pergunta da obra: o que é real e o que é representação?",
        recp("desc25", "agatha25", "kosuth_wiki"),
        fontes(25, AG25)),
}

salvar(PROVA, F)

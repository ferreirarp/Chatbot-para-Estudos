#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D1_CD1"
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
PROC = "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção"
REC_LING = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
OT = "https://www.otempo.com.br/enem/2026/questao-{n}-dia-1"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2026/primeiro-dia/{s}/"
ASS = "https://plataformaassaad.com.br/?p={p}"
TM = "https://www.todamateria.com.br/linguagens-enem-2026-as-questoes-resolvidas-comentadas/"

novo("tm_lc", "ENEM 2026: questões de Linguagens resolvidas e comentadas (Toda Matéria)", TM, "comentario")
SLUG = {
    6: "os-textos-1-e-2-tratam-das-novas-possibilidades-esteticas-da-danca-contemporanea-ao-expressarem-a",
    7: "ao-estampar-fotografias-de-cidades-sobre-cartelas-de-remedio-a-artista-iris-helena-estabelece-um-modo-de-fazer-arte-contemporanea-em-que-a-ideia-de-transformacao-revela",
    8: "pesquisas-como-as-divulgadas-no-livro-sobre-as-linguas-da-amazonia-sao-importantes-para",
    10: "o-texto-reproduz-aspectos-do-romance-de-30-na-literatura-brasileira-ao-destacar-oa",
    11: "ao-apresentar-elementos-humanos-e-sociais-na-ficcao-o-texto-emprega-marcas-linguisticas-regionais-como-em",
    12: "na-organizacao-do-texto-a-predominancia-do-tempo-verbal-preterito-imperfeito-exemplificado-em-levava-l-1-gostava-l-2-e-acudia-l-5-con",
    14: "o-texto-indica-que-na-contemporaneidade-o-futebol-e-uma-modalidade",
    15: "ao-apresentar-um-problema-social-esse-texto-objetiva",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in (6, 9, 13, 14, 15):
    novo(f"ot{n}", f"Questão {n}: enunciado e resolução (O Tempo)", OT.format(n=n), "comentario")
for n, p in ((6, 85509), (7, 85510), (8, 85511), (14, 85517), (15, 85518)):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (Plataforma Assaad)", ASS.format(p=p), "comentario")
novo("ass_menino", "Menino de Engenho no ENEM 2026: resumo do livro e as 5 questões comentadas (Plataforma Assaad)", ASS.format(p=85758), "comentario")
novo("vw8", "Línguas amazônicas e diversidade linguística (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/enem-2026-1o-dia-linguas-amazonicas-e-diversidade-linguistica/amp/", "comentario")

MENINO = ("O trecho é do romance *Menino de Engenho* (1932), de José Lins do Rego. O narrador lembra a infância: o avô, o coronel **José Paulino**, dono do engenho, o levava nas visitas às casas dos moradores. O avô bate nas janelas com uma vara, cobra quem faltou ao trabalho no eito, ameaça expulsar e \"tocar fogo na casa\". Quem atende são as **mulheres**, magras, com muitos filhos, que respondem pelos maridos e dão desculpas (\"Está doente\", \"Levantou-se hoje do reumatismo\"). Logo adiante, o próprio Zé Ursulino aparece \"com a sua saúde bem rija\".")
OBS_TEXTO = "\n\n**Observação para o banco:** o texto-base desta questão está cortado no fim (\"Tinha parido há oito di...\"); não interfere na resolução."

F = {
    "6": mc(
        "Dois textos. O **Texto 1** é uma foto do espetáculo *Diploos*, da Pulsar Cia. de Dança: em cena, uma bailarina em **cadeira de rodas**, um bailarino de pé e outro no chão. O **Texto 2** diz que a dança contemporânea trouxe movimentos do cotidiano, rompeu com os padrões tradicionais e passou a **valorizar corpos não treinados**, ampliando o conceito de corpo na dança.\n\nA pergunta: que nova possibilidade estética os dois textos mostram?",
        "A foto mostra, na prática, o que o texto diz: no palco estão corpos **diferentes entre si**, inclusive uma bailarina cadeirante. A dança contemporânea deixa de exigir um único tipo de corpo \"ideal\" e passa a acolher a **diversidade de corpos dançantes**. Resposta **D**.",
        {"A": "É o contrário: o texto fala em **ruptura** com os padrões tradicionais, e a dança clássica (o balé) é o exemplo mais conhecido desses padrões.",
         "B": "Nenhum dos textos fala em adaptar o palco. O foco é quem dança, não o espaço.",
         "C": "O texto diz que a dança contemporânea incorporou movimentos do **cotidiano**; não diz que ela se opõe às danças populares.",
         "E": "Os figurinos da foto são parecidos, mas isso não é uma \"nova possibilidade estética\". O que os textos destacam são os corpos."},
        "Quando a questão junta **imagem e texto**, procure a ideia que aparece nos dois. Aqui: corpos diferentes na foto + \"visão mais plural e inclusiva\" no texto.",
        [rec("ot6", "correta", "O Tempo"), rec("ass6", "analise", "Plataforma Assaad"), rec("desc6", "A", "Descomplica")],
        [cl(ART, "Produção e recepção de textos artísticos", "Dança", "Dança contemporânea e diversidade de corpos"),
         cl(ART, "Produção e recepção de textos artísticos", "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Bailarina cadeirante em companhia de dança")],
        "**Objetivo:** relacionar uma imagem de espetáculo a um texto teórico sobre a dança contemporânea.\n\n**O que facilita:** a cadeira de rodas na foto e a expressão \"corpos não treinados\" no texto apontam a mesma ideia.\n\n**O que dificulta:** pouco; E pode atrair quem olha só a foto e repara nas roupas iguais.",
        "Mostre a foto sem o texto e pergunte o que surpreende numa cena de dança. Depois, compare com uma imagem de balé clássico e liste as diferenças (corpo, figurino, movimento). Discuta: quem \"pode\" dançar?",
        "Companhias de dança inclusiva, com artistas com e sem deficiência, ganharam espaço em festivais no Brasil. O tema se liga à Lei Brasileira de Inclusão e ao debate sobre acessibilidade na cultura.",
        recp("ot6", "ass6"),
        (OT.format(n=6), ASS.format(p=85509), DESC.format(s=SLUG[6]))),
    "7": mc(
        "O **Texto 1** apresenta Iris Helena, artista paraibana que usa **objetos comuns** como matéria-prima das suas fotos. Ela diz que pensa a ideia de **ruína** como transformação: algo que \"vai deixar de ser o que era\". O **Texto 2** é a obra *Skylines*: fotos de prédios de cidades impressas sobre **cartelas metálicas de comprimidos** (as embalagens de remédio já vazias).\n\nA pergunta: o que a ideia de transformação revela nesse modo de fazer arte?",
        "A cartela de remédio foi feita para guardar comprimidos. Na obra, ela **perde essa função** e passa a ser o suporte de uma imagem, exposta como arte. O objeto \"deixa de ser o que era\", como diz a artista. É o procedimento de **tirar um objeto do cotidiano da sua função original e recolocá-lo como obra de arte**. Resposta **B**.",
        {"A": "Dá para associar remédio a \"cidade doente\", mas a questão pergunta sobre a **transformação** do objeto, e a artista não fala em alerta social.",
         "C": "Não há nada sobre turismo nem ocupação desordenada nos textos.",
         "D": "O suporte é incomum, mas a alternativa é vaga: a transformação está no objeto que muda de função, não numa \"inovação dos referenciais da arte\".",
         "E": "A obra não mostra cidades em desordem nem projetos de prédios novos; mostra horizontes urbanos comuns."},
        "Em arte contemporânea, quando aparece um **objeto do dia a dia** virando obra, pense em **ressignificação**: o objeto ganha um sentido novo fora da sua função.",
        [rec("ass7", "correta", "Plataforma Assaad"), rec("desc7", "analise", "Descomplica"), rec("tm_lc", "D", "Toda Matéria")],
        [cl(ART, "Produção e recepção de textos artísticos", "Artes Visuais", "Ressignificação de objetos cotidianos na arte contemporânea"),
         cl(ART, "Produção e recepção de textos artísticos", "Conteúdos estruturantes das linguagens artísticas", "Suporte não convencional: fotografia impressa em cartela de remédio")],
        "**Objetivo:** reconhecer um procedimento da arte contemporânea (deslocar objetos do cotidiano para o campo da arte).\n\n**O que facilita:** a fala da artista sobre algo que \"deixa de ser o que era\".\n\n**O que dificulta:** A e D são leituras possíveis da obra, mas não respondem ao que o comando pede (a ideia de transformação). A atrai quem interpreta o remédio como metáfora.",
        "Mostre a *Fonte* (o mictório) de Marcel Duchamp e a obra de Iris Helena lado a lado. Pergunte o que as duas têm em comum. Depois, peça que cada aluno escolha um objeto da mochila e proponha como transformá-lo em obra, explicando o novo sentido.",
        "Artistas contemporâneos brasileiros usam cada vez mais materiais descartados (embalagens, lixo eletrônico), unindo crítica ao consumo e reaproveitamento. É um bom gancho para falar de arte e sustentabilidade.",
        recp("ass7", "desc7"),
        (ASS.format(p=85510), DESC.format(s=SLUG[7]), TM)),
    "8": mc(
        "O texto, da BBC, fala de um livro de um linguista que estudou muitas línguas da Amazônia. Ele mostra que **culturas diferentes pensam de modo diferente** o tempo, o espaço e os números: algumas línguas têm muitas palavras para \"tempo\"; outras, como a Tupi Kawahib, nem têm essa definição. Segundo ele, essas diferenças afetam **como cada pessoa percebe o mundo**. E há pressa: a modernidade está \"matando\" línguas, porque os povos indígenas precisam cada vez mais aprender outros idiomas para se sustentar.\n\nA pergunta: para que pesquisas como essa são importantes?",
        "Estudar e registrar essas línguas mostra que cada uma tem **características próprias** e um jeito único de organizar o pensamento. Num cenário em que muitas estão desaparecendo, a pesquisa serve para **valorizar essa diversidade**. Resposta **C**.",
        {"A": "A pesquisa é feita por linguistas, não ensina nada novo aos falantes. Não amplia o repertório deles.",
         "B": "O texto **valoriza** as diferenças; não quer diminuí-las.",
         "D": "Pesquisar não impede o contato com outras culturas. O texto só constata que esse contato ameaça as línguas.",
         "E": "Ensinar outros idiomas é justamente o que, segundo o texto, está levando ao desaparecimento das línguas indígenas."},
        "Desconfie de alternativas que pedem **mais do que o texto diz** (\"dificultar a interferência\") ou que contradizem o texto (\"diminuir diferenças\"). A resposta costuma repetir o espírito do texto: aqui, valorizar.",
        [rec("vw8", "correta", "Vestibulando Web"), rec("ass8", "analise", "Plataforma Assaad"), rec("desc8", "E", "Descomplica")],
        [cl(LP, "Estudo do texto", "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Texto de divulgação sobre línguas indígenas da Amazônia"),
         cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", REC_LING, "Diversidade linguística e risco de extinção de línguas")],
        "**Objetivo:** reconhecer a importância da pesquisa linguística para a valorização da diversidade de línguas.\n\n**O que facilita:** o texto destaca que as diferenças entre as línguas são profundas e que muitas estão sumindo.\n\n**O que dificulta:** E pode atrair quem acha que aprender outros idiomas é sempre positivo, sem perceber que o texto apresenta isso como ameaça.",
        "Pergunte quantas línguas a turma acha que são faladas no Brasil e depois mostre a estimativa do IBGE (Censo 2010: 274 línguas indígenas). Discuta o que se perde quando uma língua desaparece: histórias, nomes de plantas, formas de contar o tempo.",
        "A ONU declarou 2022-2032 a Década Internacional das Línguas Indígenas. No Brasil, há projetos de documentação de línguas ameaçadas, como os do Museu do Índio e do Museu Paraense Emílio Goeldi.",
        recp("vw8", "ass8"),
        ("https://www.vestibulandoweb.com.br/questoes/enem-2026-1o-dia-linguas-amazonicas-e-diversidade-linguistica/amp/", ASS.format(p=85511), DESC.format(s=SLUG[8]))),
    "9": mc(
        MENINO + "\n\nA pergunta: que marcadores sociais aparecem na condição das personagens **femininas**?",
        "Repare no que o texto mostra das mulheres: elas **respondem pelos maridos**, enfrentam as ameaças do coronel, inventam desculpas para proteger a família, \"parem os seus muitos filhos em cama de vara\", aparecem magras, pálidas, com filhos no colo e no chão. Estão submetidas duas vezes: ao dono da terra e a uma vida de reprodução e cuidado, sem voz própria. É a **persistência da sujeição em função do gênero**. Resposta **A**.",
        {"B": "As mulheres não aparecem trabalhando para gerar renda; o trabalho no eito é cobrado dos homens.",
         "C": "O texto não descreve como as tarefas de casa são divididas. Mostra a situação de miséria e submissão.",
         "D": "\"Santa Luzia me cegue\" é um juramento para dar credibilidade à desculpa, não uma estratégia religiosa de fortalecimento.",
         "E": "Falar em \"políticas de saúde\" é anacrônico para o contexto do romance, e o texto não aponta isso como marcador."},
        "\"Marcador social\" é uma característica que define o lugar de alguém na sociedade (classe, gênero, raça). A pergunta destaca **personagens femininas**: procure o que acontece com elas **por serem mulheres**.",
        [rec("ot9", "correta", "O Tempo"), rec("ass_menino", "analise", "Plataforma Assaad")],
        [cl(LP, LIT, PROC, "Menino de Engenho: a condição das mulheres no engenho"),
         cl(LP, LIT, "produção literária e processo social", "Patriarcado e sujeição feminina no romance de 30")],
        "**Objetivo:** identificar marcadores sociais de gênero na representação literária.\n\n**O que facilita:** as mulheres aparecem sempre em posição de submissão, respondendo pelos maridos.\n\n**O que dificulta:** é preciso ler o texto com o olhar de hoje sobre gênero; B e C trazem temas ligados a mulher e trabalho que o texto não desenvolve." + OBS_TEXTO,
        "Divida a turma em grupos e peça que cada um faça uma lista: o que o texto diz sobre os homens, sobre as mulheres, sobre as crianças e sobre o avô. Comparando as listas, as relações de poder (de classe e de gênero) ficam visíveis.",
        "Pesquisas recentes sobre trabalho rural mostram que muitas mulheres do campo ainda acumulam trabalho na roça e cuidado da casa e dos filhos sem remuneração. O tema se liga a debates atuais sobre trabalho doméstico não pago.",
        recp("ot9", "ass_menino"),
        (OT.format(n=9), ASS.format(p=85758))),
    "10": mc(
        MENINO + "\n\nA pergunta: que aspecto do \"romance de 30\" o texto reproduz?",
        "O **romance de 30** (segunda fase do Modernismo) retratou com olhar crítico a realidade social do Nordeste: seca, miséria, coronelismo, engenhos. No trecho, o avô é o coronel que manda, ameaça e controla; os moradores dependem dele, tiram o chapéu, \"pedem as suas ordens\" e vivem presos à obrigação de trabalhar no eito. É um **cenário marcado pela subserviência no latifúndio**. Resposta **B**.",
        {"A": "O texto não mostra afeto do trabalhador pela natureza. As matas e nascentes aparecem como **propriedade** do avô.",
         "C": "As famílias aparecem, mas a crítica do texto é às relações de poder no engenho, não ao formato das famílias.",
         "D": "O texto não explica como surgiram os engenhos; mostra o funcionamento de um engenho já estabelecido.",
         "E": "A densidade psicológica marca outra vertente dos anos 1930 (a do romance intimista). Aqui, as personagens são tipos sociais pouco aprofundados."},
        "Romance de 30, vertente regionalista: **Nordeste + denúncia social** (coronel, miséria, retirantes). Autores para lembrar: José Lins do Rego, Graciliano Ramos, Rachel de Queiroz, Jorge Amado.",
        [rec("desc10", "correta", "Descomplica"), rec("ass_menino", "dica", "Plataforma Assaad")],
        [cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Romance de 30: regionalismo e denúncia social"),
         cl(LP, LIT, PROC, "Coronelismo e dependência dos moradores no latifúndio canavieiro")],
        "**Objetivo:** reconhecer características do romance regionalista de 1930 num fragmento.\n\n**O que facilita:** as ameaças do coronel e a obediência dos moradores são explícitas.\n\n**O que dificulta:** E pode atrair quem lembra que os anos 1930 também tiveram romances psicológicos; é preciso saber que esta obra pertence à vertente regionalista." + OBS_TEXTO,
        "Monte um quadro comparando trechos curtos de *Menino de Engenho*, *Vidas Secas* e *O Quinze*. Peça que a turma marque em cada um: espaço, problema social e relação de poder. As características do romance de 30 surgem da comparação.",
        "José Lins do Rego (1901-1957), paraibano, cresceu num engenho e transformou essa experiência no chamado \"ciclo da cana-de-açúcar\". A concentração de terras no Brasil continua sendo tema de debate sobre reforma agrária.",
        recp("desc10", "ass_menino"),
        (DESC.format(s=SLUG[10]), ASS.format(p=85758))),
    "11": mc(
        MENINO + "\n\nA pergunta: em qual trecho aparece uma **marca linguística regional**?",
        "Em \"Não quero **cabra** safado no meu engenho\", a palavra *cabra* não é o animal: no falar nordestino, significa **sujeito, homem** (muitas vezes de condição humilde, ou valente). É um uso típico da região onde se passa o romance. Resposta **D**.",
        {"A": "\"Andávamos muito nessas suas visitas de patriarca\" é uma frase do narrador, em português comum, sem marca regional.",
         "B": "\"Boto pra fora\" tem marca de **oralidade** (\"pra\"), mas é uma expressão usada em várias regiões do Brasil, não típica do Nordeste.",
         "C": "\"Estamos morrendo de fome\" é uma expressão comum em todo o país.",
         "E": "Também é fala do narrador, em linguagem padrão."},
        "Diferencie **marca de oralidade** (\"pra\", \"tá\") de **marca regional** (palavra ou sentido típico de uma região). \"Cabra\" com sentido de \"homem\" é clássico do Nordeste.",
        [rec("desc11", "correta", "Descomplica"), rec("ass_menino", "B", "Plataforma Assaad")],
        [cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", REC_LING, "Variação regional: cabra no sentido de homem, sujeito"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Sentido regional de uma palavra comum")],
        "**Objetivo:** identificar variação linguística regional (diatópica) num texto literário.\n\n**O que facilita:** \"cabra\" com sentido de pessoa salta aos olhos para quem conhece o falar nordestino.\n\n**O que dificulta:** B atrai quem confunde oralidade com regionalismo." + OBS_TEXTO,
        "Peça que a turma liste palavras que só se usam (ou têm outro sentido) na sua cidade ou estado. Depois, compare com listas de outras regiões (\"mangar\", \"oxe\", \"guri\", \"trem\"). Diferencie o que é regional do que é só informal.",
        "O Brasil tem um Atlas Linguístico (projeto ALiB) que mapeia como se fala em cada região. A valorização das variedades regionais combate o preconceito linguístico, tema frequente no ENEM.",
        recp("desc11", "ass_menino"),
        (DESC.format(s=SLUG[11]), ASS.format(p=85758))),
    "12": mc(
        MENINO + "\n\nA pergunta: o predomínio do **pretérito imperfeito** (\"levava\", \"gostava\", \"acudia\") ajuda a construir o quê?",
        "O pretérito imperfeito indica ações do passado que **se repetiam** ou **duravam** (\"meu avô me **levava sempre**\"). O narrador adulto está **lembrando** a infância e as visitas que aconteciam muitas vezes. O tempo verbal cria a sensação de memória, de um passado que volta aos poucos. É uma **imagem memorialista**. Resposta **B**.",
        {"A": "O verbo no imperfeito não diz se um comportamento é desejável. E o texto nem aprova o que o avô faz.",
         "C": "Os diálogos são marcados por travessões e falas curtas no presente (\"Anda no roçado\"), não pelo imperfeito da narração.",
         "D": "O texto não apresenta lição de moral; mostra uma realidade social.",
         "E": "O ponto de vista (narrador em 1ª pessoa) é dado pelo \"meu avô\", \"me levava\", não pelo tempo verbal."},
        "**Pretérito perfeito** = ação concluída, pontual (\"levou\"). **Pretérito imperfeito** = ação habitual ou em andamento no passado (\"levava\"). Em narrativas de memória, o imperfeito domina.",
        [rec("desc12", "correta", "Descomplica"), rec("ass_menino", "analise", "Plataforma Assaad")],
        [cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", REC_LING, "Pretérito imperfeito e narrativa memorialista"),
         cl(LP, LIT, GEN, "Romance de memória narrado em 1ª pessoa")],
        "**Objetivo:** relacionar um tempo verbal ao efeito de sentido que ele produz na narrativa.\n\n**O que facilita:** o texto começa com \"Meu avô me levava sempre\", que já indica hábito lembrado.\n\n**O que dificulta:** E pode atrair porque o texto tem um ponto de vista marcado (o menino), mas esse efeito não vem do tempo verbal." + OBS_TEXTO,
        "Peça que os alunos reescrevam o primeiro parágrafo trocando o imperfeito pelo perfeito (\"Meu avô me levou...\") e comparem: o que muda? A turma percebe que o texto deixa de soar como lembrança de algo repetido e vira o relato de um dia só.",
        "Narrativas de memória continuam populares, de livros de autoficção a vídeos em que pessoas contam a infância. O mesmo recurso verbal (\"a gente ia\", \"minha avó fazia\") aparece em todas elas.",
        recp("desc12", "ass_menino"),
        (DESC.format(s=SLUG[12]), ASS.format(p=85758))),
    "13": mc(
        MENINO + "\n\nA pergunta: em que se materializa a **sensibilidade estética** do narrador?",
        "O narrador reproduz o jeito de falar dos moradores: \"Anda no roçado\", \"Foi pra rua comprar gás\", \"Tomou até purga de batata\", \"Santa Luzia me cegue\". Até quando resume a desculpa de Zé Ursulino em discurso indireto, mantém a fala dele: \"Que pra semana ia na certa\". A beleza do texto está em dar espaço à **linguagem usada pelo grupo retratado**. Resposta **D**.",
        {"A": "A ordem dos fatos segue o passeio do avô, de porta em porta; não há nela um trabalho estético especial.",
         "B": "O trabalho no engenho é citado (eito, corte da cana), mas pouco descrito.",
         "C": "Quase não há descrição de paisagem no trecho; o foco são as pessoas e as conversas.",
         "E": "O avô não é idealizado: aparece gritando, ameaçando e controlando os moradores."},
        "Quando a pergunta fala em \"sensibilidade estética\" num texto regionalista, pense em **como o autor escreve**: aqui, a escolha de manter a fala popular nos diálogos.",
        [rec("ot13", "correta", "O Tempo"), rec("ass_menino", "analise", "Plataforma Assaad")],
        [cl(LP, LIT, GEN, "Reprodução da fala popular nordestina no romance regionalista"),
         cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", REC_LING, "Registro oral e regional nas falas das personagens")],
        "**Objetivo:** reconhecer a incorporação da linguagem popular como recurso estético.\n\n**O que facilita:** as falas dos moradores são muitas e marcadas pela oralidade.\n\n**O que dificulta:** E pode atrair quem lê o texto como homenagem ao avô; C atrai quem associa romance regionalista a descrição de paisagem." + OBS_TEXTO,
        "Peça que a turma separe, em duas colunas, as falas do avô e as falas dos moradores. Compare vocabulário e construções. Depois discuta: por que o autor não \"corrigiu\" a fala dos moradores?",
        "*Menino de Engenho* ganhou adaptação para o cinema em 1965, dirigida por Walter Lima Júnior. Hoje, a representação da fala popular na literatura e no audiovisual nordestino é valorizada como marca de identidade.",
        recp("ot13", "ass_menino"),
        (OT.format(n=13), ASS.format(p=85758))),
    "14": mc(
        "O texto, publicado no site Ludopédio, faz uma reflexão a partir de Eduardo Galeano. Pergunta quem decide o que é aceito no futebol e diz que **tudo se relaciona aos números**: avaliação de atletas, contratações, tempo de cada técnico, retorno financeiro. Afirma que, \"se quem comanda o futebol é o **dinheiro**\", as grandes empresas decidem como o esporte será praticado, o futebol \"vira um negócio\" e quem não rende é dispensado.\n\nA pergunta: que tipo de modalidade o futebol se tornou hoje, segundo o texto?",
        "O texto repete a ideia de que o futebol é controlado pelo **dinheiro**: investidores, empresas, retorno financeiro. Os outros agentes (técnicos, jogadores, imprensa, clubes) aparecem submetidos a essa lógica. O futebol é uma modalidade **regida pelo capital**. Resposta **A**.",
        {"B": "O texto cita mudanças no modo de torcer, mas o torcedor não aparece como quem orienta o futebol.",
         "C": "A imprensa é um dos agentes da lista, não quem pauta o esporte.",
         "D": "O jogador é cobrado e dispensado se não render. O futebol não é direcionado a ele.",
         "E": "O clube \"tem que fazer valer o investimento\": ele obedece aos investidores, não organiza o futebol por conta própria."},
        "Procure no texto a **palavra que manda**: \"quem comanda o futebol é o dinheiro\". As outras figuras aparecem obedecendo a ela.",
        [rec("ot14", "correta", "O Tempo"), rec("ass14", "analise", "Plataforma Assaad"), rec("desc14", "E", "Descomplica")],
        [cl(EF, "Estudo das práticas corporais", "o esporte", "Mercantilização do futebol"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica ao futebol como negócio")],
        "**Objetivo:** identificar a tese de um texto crítico sobre o esporte contemporâneo.\n\n**O que facilita:** a frase \"quem comanda o futebol é o dinheiro\" está explícita.\n\n**O que dificulta:** a lista de agentes (imprensa, jogadores, diretoria) pode distrair; é preciso ver que todos aparecem subordinados ao capital.",
        "Peça que a turma pesquise o valor de uma transferência recente de jogador brasileiro para a Europa e o preço médio de um ingresso de estádio. Use os números para discutir quem ganha e quem perde com o futebol-negócio.",
        "A criação das SAFs (Sociedades Anônimas do Futebol), permitida por lei desde 2021, fez vários clubes brasileiros passarem para o controle de investidores. É um exemplo direto do que o texto descreve.",
        recp("ot14", "ass14"),
        (OT.format(n=14), ASS.format(p=85517), DESC.format(s=SLUG[14]))),
    "15": mc(
        "O texto é da WWF Brasil. Começa dizendo que a poluição plástica está em níveis alarmantes e que resolvê-la exige mais do que ações individuais: é preciso **mudança sistêmica**, com governos e apoio dos consumidores. Depois vem o apelo: \"**JUNTOS É POSSÍVEL!**\", explica que a campanha quer influenciar líderes globais e termina com \"**ASSINE A PETIÇÃO!**\".\n\nA pergunta: ao apresentar um problema social, o que o texto busca?",
        "O problema da poluição é apresentado para **mobilizar** o leitor. O texto fala diretamente com ele (\"você ainda pode fazer parte\") e termina com um verbo no imperativo: \"Assine a petição!\". O objetivo é **promover a adesão a uma campanha contra a poluição**. Resposta **B**.",
        {"A": "O texto não discute propostas; defende uma ação concreta (a petição).",
         "C": "O texto diz que o problema vai **além** das ações individuais; o foco não é o uso de plástico de cada pessoa.",
         "D": "A campanha já existe. O leitor é chamado a **participar dela**, não a criar novos movimentos.",
         "E": "Não há dados sobre a eficácia de ações coletivas. \"Juntos é possível\" é um slogan, não uma informação."},
        "Em textos de campanha, olhe o **final**: o verbo no imperativo (\"assine\", \"doe\", \"participe\") mostra o que o texto quer que o leitor faça.",
        [rec("ot15", "correta", "O Tempo"), rec("ass15", "analise", "Plataforma Assaad"), rec("desc15", "C", "Descomplica")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Texto de campanha com chamada à assinatura de petição"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Imperativo e apelo ao leitor")],
        "**Objetivo:** reconhecer a finalidade de um texto de campanha.\n\n**O que facilita:** o imperativo final (\"Assine a petição!\").\n\n**O que dificulta:** C e E trazem temas presentes no texto (plástico, ação coletiva), mas não a finalidade.",
        "Leve dois ou três textos de campanha reais (de ONGs, do Ministério da Saúde) e peça que a turma identifique em cada um: o problema, o pedido ao leitor e as marcas de apelo (imperativo, \"você\", slogan).",
        "Desde 2022, países da ONU negociam um tratado global contra a poluição plástica. As rodadas de negociação têm sido difíceis, com divergências sobre limitar ou não a produção de plástico.",
        recp("ot15", "ass15"),
        (OT.format(n=15), ASS.format(p=85518), DESC.format(s=SLUG[15]))),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 26 a 35."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D1_CD1"
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
PROC = "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção"
REC_LING = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
OT = "https://www.otempo.com.br/enem/2026/questao-{n}-dia-1"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2026/primeiro-dia/{s}/"
ASS = "https://plataformaassaad.com.br/?p={p}"
TM = "https://www.todamateria.com.br/linguagens-enem-2026-as-questoes-resolvidas-comentadas/"

novo("tm_lc", "ENEM 2026: questões de Linguagens resolvidas e comentadas (Toda Matéria)", TM, "comentario")
SLUG = {
    26: "entre-as-capacidades-fisicas-importantes-para-um-bom-desempenho-no-salto-com-vara-a-que-tem-maior-relacao-com-a-necessidade-dessa-atleta-e-oa",
    27: "a-presenca-da-obra-dos-artistas-do-povo-huni-kuin-na-bienal-de-arte-de-veneza-de-2024-e-relevante-por",
    28: "nesse-fragmento-ao-resgatar-a-imagem-mitica-de-eva-o-eu-lirico-apresenta-se-como-simbolo-do-feminino-que-reflete-a",
    29: "passagem-do-drama-calabar-ambientado-no-seculo-xvii-o-soneto-ecoa-tambem-sinais-do-contexto-politico-da-decada-de-1970-simbolicamente-representado-pelo-eu-lirico-ao",
    31: "para-sustentar-a-ideia-de-que-no-brasil-o-racismo-e-historicamente-estrutural-esse-texto",
    32: "de-acordo-com-esse-texto-o-uso-do-feminino-no-nome-de-um-evento-academico-poderia-causar-estranhamento-em-funcao-da",
    33: "ao-abordar-as-atividades-cotidianas-dos-usuarios-da-internet-esse-texto",
    34: "ao-apresentar-o-contexto-de-desenvolvimento-do-aplicativo-esse-texto-destaca-como-caracteristica-inovadora-oa",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in (26, 29, 30, 33, 35):
    novo(f"ot{n}", f"Questão {n}: enunciado e resolução (O Tempo)", OT.format(n=n), "comentario")
for n, p in ((26, 85529), (27, 85530), (28, 85531), (29, 85532)):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (Plataforma Assaad)", ASS.format(p=p), "comentario")
novo("ass_calabar", "Chico Buarque no ENEM 2026: o soneto que esconde uma crítica à ditadura (Plataforma Assaad)", ASS.format(p=85742), "artigo")
novo("fapesp_curadores", "Curadores indígenas (Revista Pesquisa FAPESP, PDF)", "https://revistapesquisa.fapesp.br/wp-content/uploads/2026/01/084-088_curadores-indigenas_359Novo.pdf", "artigo")

F = {
    "26": mc(
        "A atleta Fabiana Murer, do salto com vara, queria chegar aos Jogos de Londres com uma marca perto de 5 metros; para isso, precisava melhorar seu recorde em 15 cm. Os treinadores avaliaram que a **técnica estava correta**, mas que ela precisava **aumentar a velocidade máxima da corrida** antes de saltar.\n\nA pergunta: entre as capacidades físicas, qual tem mais relação com essa necessidade?",
        "Correr mais rápido numa arrancada curta exige que os músculos das pernas empurrem o chão com mais intensidade em pouco tempo: é **força** (no caso, força explosiva, ou potência). Treinar força aumenta a velocidade da corrida e, com ela, a energia levada para o salto. Resposta **E**.",
        {"A": "A coordenação está ligada à técnica, e o texto diz que a técnica **já estava correta**.",
         "B": "Resistência aeróbia serve para esforços longos. A corrida do salto com vara é curta e intensa.",
         "C": "Flexibilidade ajuda em alguns movimentos do salto, mas não é o que faz correr mais rápido.",
         "D": "Equilíbrio também não aumenta a velocidade máxima da corrida."},
        "Leia o que o texto **elimina** (\"a técnica estava correta\") e o que ele **pede** (\"aumentar a velocidade\"). Velocidade numa arrancada curta depende de força explosiva.",
        [rec("ass26", "correta", "Plataforma Assaad"), rec("ot26", "analise", "O Tempo"), rec("desc26", "A", "Descomplica")],
        [cl(EF, "Estudo das práticas corporais", "condicionamentos e esforços físicos", "Força e velocidade na corrida de aproximação do salto com vara"),
         cl(EF, "Estudo das práticas corporais", "o esporte", "Capacidades físicas no atletismo")],
        "**Objetivo:** relacionar uma necessidade de desempenho a uma capacidade física.\n\n**O que facilita:** o texto descarta a técnica (o que elimina coordenação).\n\n**O que dificulta:** \"velocidade\" não está entre as alternativas; o aluno precisa saber que, numa arrancada curta, a velocidade depende da força muscular.",
        "Faça com a turma um teste simples: tempo de corrida de 20 m e salto horizontal parado. Compare os resultados e discuta por que quem salta mais longe costuma correr mais rápido: os dois dependem de força explosiva.",
        "Fabiana Murer foi campeã mundial do salto com vara em 2011, em Daegu, um marco para o atletismo brasileiro. Hoje, o treinamento de atletas usa medições de velocidade e potência para ajustar a preparação.",
        recp("ass26", "ot26"),
        (ASS.format(p=85529), OT.format(n=26), DESC.format(s=SLUG[26]))),
    "27": mc(
        "O **Texto 1** conta que a 60ª Bienal de Veneza (2024), com curadoria do brasileiro Adriano Pedrosa, teve o tema \"**Estrangeiros por toda a parte**\". Na fachada do pavilhão central, estava uma pintura do coletivo **Mahku**, de artistas do povo **Huni Kuin**, da Amazônia: \"um povo que já foi tratado como estrangeiro no próprio território\". O **Texto 2** mostra essa pintura colorida cobrindo a fachada de um prédio europeu.\n\nA pergunta: por que a presença dessa obra na Bienal é relevante?",
        "A Bienal de Veneza é uma das exposições de arte mais tradicionais do mundo, historicamente centrada na arte europeia. Colocar uma pintura indígena brasileira **na fachada do pavilhão principal** dá destaque a uma arte que costumava ficar à margem. A obra serve para **visibilizar a arte indígena num contexto tradicionalmente eurocêntrico**. Resposta **C**.",
        {"A": "O texto não fala de campanha ambiental. A pintura vem da Amazônia, mas a questão trata do lugar da arte indígena.",
         "B": "Não há influência italiana: é uma pintura indígena cobrindo um prédio europeu. Mahku é o nome do coletivo, não de uma cultura.",
         "D": "O tamanho (mais de 700 m²) é um dado, mas não é o que dá relevância à obra.",
         "E": "A pintura está num pavilhão de exposição; não se trata de intervenção na paisagem de uma cidade."},
        "Junte as pistas: **tema** da Bienal (estrangeiros), **quem** pintou (indígenas \"estrangeiros na própria terra\") e **onde** (fachada principal, na Europa). A relevância está no **lugar de destaque**.",
        [rec("ass27", "correta", "Plataforma Assaad"), rec("desc27", "B", "Descomplica"), rec("fapesp_curadores", "dica", "Revista Pesquisa FAPESP")],
        [cl(ART, "Produção e recepção de textos artísticos", "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte indígena Huni Kuin (Mahku) na Bienal de Veneza"),
         cl(ART, "Produção e recepção de textos artísticos", "Artes Visuais", "Pintura em grande escala em fachada de pavilhão")],
        "**Objetivo:** reconhecer o significado da presença da arte indígena num espaço tradicional da arte ocidental.\n\n**O que facilita:** o tema da Bienal e a fala da artista explicitam a questão do \"estrangeiro\".\n\n**O que dificulta:** A pode atrair quem associa Amazônia a meio ambiente; D atrai pela informação sobre o tamanho da obra.",
        "Mostre imagens de edições antigas da Bienal de Veneza e a fachada pintada pelo Mahku. Pergunte o que mudou. Depois, discuta quem decide o que é \"arte\" e o que vai para os museus.",
        "Adriano Pedrosa foi o primeiro curador latino-americano da Bienal de Veneza. Nos últimos anos, artistas e curadores indígenas ganharam espaço em museus brasileiros e internacionais.",
        recp("ass27", "fapesp_curadores"),
        (ASS.format(p=85530), DESC.format(s=SLUG[27]))),
    "28": mc(
        "No poema \"Esboço de Eva\", de Lenilde Freitas, o eu lírico feminino retoma a figura bíblica de **Eva**. Começa deitada sob o sol, falando da vaidade (\"Ó vaidade! Causa primeira!\"). Depois afirma o que exige da mulher: \"**Ser dona de seu destino / e cantar o próprio hino**\". Diz que se escreve \"nos dias que nascem\", é mãe e filhos, semente e fim, útero e embrião. Termina: \"Meu nome grito bem alto, para que eu mesma não o negue: / Sou EVA\".\n\nA pergunta: que símbolo do feminino o eu lírico apresenta?",
        "Na tradição, Eva é a culpada pela queda. Aqui, ela é reescrita como mulher que **comanda a própria vida**: dona do destino, autora do próprio hino, que grita o próprio nome. Ela abarca todos os papéis (mãe, filha, origem e fim) sem se reduzir a nenhum. É a **conquista da soberania** sobre si mesma. Resposta **C**.",
        {"A": "O amor aparece como \"prumo\" (orientação), não como algo esperado ou que falte.",
         "B": "A maternidade é um entre muitos papéis listados; não é idealizada como destino da mulher.",
         "D": "O poema afirma o presente (\"Sou EVA\"), não uma esperança no futuro.",
         "E": "A vaidade aparece no início, mas o poema vai além dela até a afirmação da autonomia."},
        "Repare nos **verbos de comando e afirmação** do fim do poema: \"exijo\", \"grito bem alto\", \"Sou\". Eles mostram para onde o poema caminha.",
        [rec("ass28", "correta", "Plataforma Assaad"), rec("desc28", "B", "Descomplica")],
        [cl(LP, LIT, GEN, "Poema que reescreve o mito de Eva como afirmação feminina"),
         cl(LP, LIT, "produção literária e processo social", "Autonomia feminina na poesia brasileira dos anos 1980")],
        "**Objetivo:** interpretar a ressignificação de uma figura mítica num poema.\n\n**O que facilita:** os versos \"Ser dona de seu destino / e cantar o próprio hino\" e o grito final.\n\n**O que dificulta:** o poema é longo e cheio de imagens; B e E aproveitam trechos reais (maternidade, vaidade) que não são o sentido central.",
        "Leia o relato bíblico de Eva e o poema. Peça que a turma compare: como Eva é vista em cada texto? Depois, pesquise outros textos que reescrevem figuras femininas tradicionais (Penélope, Capitu).",
        "O poema foi publicado numa antologia da poesia brasileira dos anos 1980. A reescrita de mitos a partir do ponto de vista feminino é um tema forte na literatura contemporânea.",
        recp("ass28", "desc28"),
        (ASS.format(p=85531), DESC.format(s=SLUG[28]))),
    "29": mc(
        "O soneto é dito pelo personagem Mathias na peça *Calabar: o elogio da traição*, de Chico Buarque e Ruy Guerra, ambientada no século XVII (invasão holandesa no Nordeste). O eu lírico diz que tem o coração de \"sereno jeito\" e as mãos de \"golpe duro e presto\"; que há \"distância entre intenção e gesto\"; e que, quando a sentença é dura, \"a mão cega executa / pois que senão o coração perdoa\".\n\nA pergunta: como o eu lírico representa, simbolicamente, o contexto político dos anos 1970?",
        "Quem fala é alguém que **pune**: suas mãos executam a sentença enquanto o coração parece calmo e capaz de perdoar. Ele separa a aparência serena da violência que pratica. Nos anos 1970, durante a ditadura militar, o regime também escondia tortura e perseguição atrás de um discurso de ordem. O eu lírico simboliza a capacidade de **dissimular práticas de repressão**. Resposta **E**.",
        {"A": "O eu lírico não resiste: é ele quem executa a sentença. Incentivar a resistência seria a posição dos autores, não do personagem.",
         "B": "Não há inimigos imaginados no soneto; o tema é a execução da punição.",
         "C": "Nada no poema busca a paz social; ele fala de golpe e execução.",
         "D": "A soberania nacional não é mencionada."},
        "Pergunte **quem fala** no poema. Aqui é um carrasco de coração \"sereno\". A contradição entre aparência e ação é a chave.",
        [rec("ass29", "correta", "Plataforma Assaad"), rec("ass_calabar", "analise", "Plataforma Assaad"), rec("desc29", "A", "Descomplica")],
        [cl(LP, LIT, PROC, "Calabar: soneto como alegoria da repressão na ditadura"),
         cl(LP, LIT, "relações entre literatura, outras artes e outros saberes", "Teatro e música de Chico Buarque nos anos 1970")],
        "**Objetivo:** relacionar um texto dramático ambientado no passado ao contexto político da época em que foi escrito.\n\n**O que facilita:** o próprio enunciado avisa que o soneto \"ecoa\" o contexto dos anos 1970.\n\n**O que dificulta:** A atrai quem conhece Chico Buarque como artista de resistência e atribui ao personagem a posição dos autores.",
        "Explique a censura na ditadura e o uso de alegorias (falar do passado para criticar o presente). Depois, leia o soneto em voz alta e peça que a turma identifique as oposições (coração × mão, intenção × gesto).",
        "*Calabar* foi proibida pela censura em 1973 e só foi encenada anos depois. A peça discute a ideia de traição a partir de Domingos Fernandes Calabar, que se aliou aos holandeses no século XVII.",
        recp("ass29", "ass_calabar"),
        (ASS.format(p=85532), ASS.format(p=85742), DESC.format(s=SLUG[29]))),
    "30": mc(
        "No texto \"A internet vai nos enlouquecer?\", a autora lembra que, por volta de 2004, uma amiga voltou do Japão espantada porque lá todos viviam olhando o celular. Ela sentiu choque e até pena, mas logo o mesmo aconteceu aqui (\"ok, já entendi, chegamos lá\"). Depois diz que os efeitos da conexão o tempo todo **ainda são um mistério**, e que, embora haja quem preveja que isso vai parecer tão absurdo quanto fumar em avião, \"já estamos em uma emergência, **sem máscaras de oxigênio caindo sobre nós**\".\n\nA pergunta: para que a autora usa essa metáfora?",
        "Num avião, quando há emergência, as máscaras caem: existe um procedimento conhecido de proteção. A autora diz que estamos numa emergência, **mas sem as máscaras**, ou seja, sem saber como nos proteger, porque não conhecemos bem os efeitos da vida conectada. A metáfora **revela a incerteza sobre as consequências da vida conectada**. Resposta **A**.",
        {"B": "A mudança de percepção (do espanto à aceitação) aparece antes, na história da amiga; não é o papel da metáfora final.",
         "C": "O isolamento aparece no relato sobre o Japão, mas a metáfora fala de falta de proteção diante de algo desconhecido.",
         "D": "Os japoneses são só o ponto de partida; a autora mostra que o mesmo aconteceu com todos.",
         "E": "O afastamento da realidade é citado no começo, mas a metáfora final trata de uma crise sem resposta."},
        "Para interpretar uma metáfora, \"traduza\" cada parte: emergência = situação grave; máscaras que não caem = falta de proteção/resposta. Depois, ligue isso à frase anterior (\"ainda são um mistério\").",
        [rec("ot30", "correta", "O Tempo"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(LP, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Metáfora da emergência sem máscaras de oxigênio"),
         cl(LP, DIG, "a função social das novas tecnologias", "Efeitos incertos da conexão permanente")],
        "**Objetivo:** interpretar o sentido de uma metáfora no contexto do argumento.\n\n**O que facilita:** a frase anterior (\"os efeitos [...] ainda são um mistério\").\n\n**O que dificulta:** B, C, D e E retomam partes reais do texto; é preciso focar na função da metáfora, que fecha o raciocínio.",
        "Peça que os alunos criem outras metáforas para a relação com o celular (\"o celular é um ...\") e expliquem o que cada uma revela. Compare com a da autora.",
        "Desde 2025, uma lei federal restringe o uso de celulares nas escolas brasileiras. Pesquisas sobre os efeitos das redes na saúde mental de adolescentes seguem em andamento, com resultados ainda debatidos.",
        recp("ot30", "tm_lc"),
        (OT.format(n=30), TM)),
    "31": mc(
        "O texto, de um documento do governo federal (Política Nacional de Promoção da Igualdade Racial), diz que o Brasil foi o **último país a abolir** a escravidão e tem a segunda maior população negra do mundo. Afirma que o passado escravista e a omissão do Estado produziram desigualdades; que a cor funciona como diferencial na distribuição de direitos; que as **mulheres negras** ficaram em desvantagem no trabalho e na renda; que negros que sobem socialmente continuam sofrendo discriminação; e que **todos os indicadores sociais** mostram violência e violação de direitos sobre a população negra.\n\nA pergunta: que estratégia o texto usa para sustentar que o racismo é historicamente estrutural?",
        "O texto mostra o racismo **em várias áreas ao mesmo tempo**: trabalho, renda, mobilidade social, violência, direitos. E liga tudo ao passado escravista. Montar esse quadro amplo é **apresentar um panorama social da população negra**. Resposta **A**.",
        {"B": "O texto não cita especialistas nem autoridades para apoiar a ideia.",
         "C": "Não há comparação entre épocas; o passado aparece como origem das desigualdades de hoje.",
         "D": "A Nigéria aparece só como referência de tamanho de população, não como comparação de condições de vida.",
         "E": "O texto cita a \"omissão histórica do Estado\", mas não diz que faltam políticas; o próprio texto faz parte de uma política oficial."},
        "Para descobrir a **estratégia argumentativa**, veja como o texto é montado: aqui, uma sequência de situações (trabalho, renda, ascensão, violência) que formam um retrato geral.",
        [rec("desc31", "correta", "Descomplica"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Racismo estrutural: argumentação por panorama de indicadores"),
         cl(LP, ARG, "organização e progressão textual", "Do passado escravista às desigualdades atuais")],
        "**Objetivo:** identificar a estratégia argumentativa que sustenta uma tese.\n\n**O que facilita:** a sequência de dados sobre trabalho, renda e violência.\n\n**O que dificulta:** D atrai pela menção à Nigéria; E atrai pela expressão \"omissão histórica do Estado\".",
        "Peça que a turma consulte dados do IBGE (Desigualdades Sociais por Cor ou Raça) e monte um painel com três indicadores. Discuta: por que um panorama convence mais que um dado isolado?",
        "O Brasil adota políticas de ação afirmativa, como as cotas raciais nas universidades federais (Lei 12.711/2012, revisada em 2023). O conceito de racismo estrutural se popularizou no debate público nos últimos anos.",
        recp("desc31", "tm_lc"),
        (DESC.format(s=SLUG[31]), TM)),
    "32": mc(
        "Na crônica, a autora conta que ajudou a organizar um \"Fórum Nacional para **Revisores** de Texto\". O nome no **masculino plural** a incomodava, porque **82%** das inscritas eram mulheres, numa profissão muito feminina. Ela brinca: \"O neutro que me desculpe\". E pergunta: se o evento tivesse nome no feminino, os revisores se sentiriam excluídos?\n\nA pergunta: por que o uso do feminino no nome do evento poderia causar estranhamento?",
        "Pela **norma-padrão** do português, um grupo com homens e mulheres é nomeado no **masculino plural**, que funciona como forma \"genérica\" (o que a autora chama de \"neutro\"). Usar o feminino para um grupo misto **foge dessa regra**, por isso causaria estranhamento, mesmo sendo as mulheres a grande maioria. Resposta **A**.",
        {"B": "Não haveria imprecisão: o feminino marcaria claramente o gênero da maioria.",
         "C": "A autora levanta a pergunta sobre exclusão, mas deixa em aberto (\"É de se ver\"). O estranhamento viria da quebra da convenção gramatical.",
         "D": "Usar o feminino seria um posicionamento político e linguístico, não técnico.",
         "E": "\"O neutro que me desculpe\" é um comentário bem-humorado, não a causa do estranhamento."},
        "No português, o **masculino plural** é a forma padrão para grupos mistos (\"os alunos\" inclui alunas). Por isso, usar o feminino para um grupo misto soa \"fora da norma\".",
        [rec("desc32", "correta", "Descomplica"), rec("tm_lc", "C", "Toda Matéria")],
        [cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", REC_LING, "Masculino genérico e norma-padrão"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Concordância, regência e colocação", "Flexão de gênero em substantivos que nomeiam grupos mistos")],
        "**Objetivo:** reconhecer a convenção gramatical do masculino genérico e o efeito de rompê-la.\n\n**O que facilita:** a autora contrasta o \"plural masculino\" com o \"feminino\".\n\n**O que dificulta:** C é muito atraente porque a própria autora pergunta se os homens se sentiriam excluídos; mas o comando pede a causa do estranhamento, que é a quebra da norma.",
        "Proponha um debate: \"Bom dia a todos\", \"Bom dia a todas e todos\", \"Bom dia a todes\". O que cada forma indica? Qual é a norma-padrão e quais são propostas de mudança? Use a crônica como ponto de partida.",
        "O uso de linguagem inclusiva de gênero é tema de debates e até de projetos de lei no Brasil. Linguistas discutem o masculino genérico como convenção da língua e as propostas de alternativa.",
        recp("desc32", "tm_lc"),
        (DESC.format(s=SLUG[32]), TM)),
    "33": mc(
        "O texto, da Agência Brasil, começa listando atividades comuns: redes sociais, videochamadas, filmes em plataformas, fotos para amigos, uso de inteligência artificial. Depois mostra o que \"nem todo mundo vê\": essa infraestrutura consome cerca de **7% da eletricidade do mundo**; uma pergunta simples à IA gasta **dez vezes mais energia** que uma busca comum; e os data centers usam muita **água** para resfriar as máquinas (um chatbot gastou meio litro de água a cada 10 a 15 respostas médias).\n\nA pergunta: ao tratar dessas atividades cotidianas, o que o texto faz?",
        "O texto parte do que fazemos todo dia para revelar um custo escondido: **consumo de energia e de água**, ou seja, impacto sobre os recursos naturais. Ele **alerta para os riscos associados à exploração ambiental**. Resposta **A**.",
        {"B": "O texto fala em máquinas mais **eficientes**, não mais potentes.",
         "C": "O texto mostra o gasto de energia por pergunta, mas não critica quem faz perguntas.",
         "D": "Priorizar energia renovável aparece como **proposta**, não como algo que as empresas já preferem.",
         "E": "O crescimento das tecnologias é o ponto de partida; o foco é o impacto ambiental desse crescimento."},
        "Repare na virada do texto: \"**O que nem todo mundo vê** é que...\". O que vem depois dessa expressão costuma ser o objetivo principal.",
        [rec("ot33", "correta", "O Tempo"), rec("desc33", "analise", "Descomplica")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Impacto ambiental de data centers e inteligência artificial"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Texto jornalístico de alerta com dados")],
        "**Objetivo:** identificar o propósito de um texto informativo sobre tecnologia e meio ambiente.\n\n**O que facilita:** a expressão \"o que nem todo mundo vê\" e os dados de energia e água.\n\n**O que dificulta:** E descreve a introdução do texto; D distorce uma proposta como se fosse fato.",
        "Peça que a turma calcule, com os dados do texto, quanta água seria gasta se toda a sala fizesse 30 perguntas a um chatbot. Discuta o uso consciente da IA e o que governos e empresas podem fazer.",
        "A expansão de data centers no Brasil, inclusive com projetos anunciados no Nordeste, levanta debates sobre o uso de energia e de água. O tema se liga à transição energética.",
        recp("ot33", "desc33"),
        (OT.format(n=33), DESC.format(s=SLUG[33]))),
    "34": mc(
        "A reportagem conta que quatro estudantes, de 13 a 16 anos, criaram o aplicativo **HelpAlz**, que ajuda **familiares** a cuidar de pessoas com Alzheimer e reúne informações para um diagnóstico precoce. A ideia veio da experiência de uma delas, cuja bisavó tem a doença: \"**Não havia nada voltado para as famílias, só para os pacientes**\", e estes acabam perdendo a habilidade de usar o app com o tempo.\n\nA pergunta: que característica inovadora do aplicativo o texto destaca?",
        "A novidade está em **para quem** o app foi feito: as famílias, que acompanham o paciente no dia a dia. Os aplicativos que existiam eram voltados para o próprio paciente, que com a doença deixa de conseguir usá-los. O HelpAlz oferece **suporte para o acompanhamento de pacientes com Alzheimer**. Resposta **D**.",
        {"A": "O app reúne informações, mas o texto não destaca a divulgação de dados científicos como inovação.",
         "B": "Resolver um problema de saúde pública é exagero: o app ajuda famílias, não resolve a doença.",
         "C": "O app ajuda a chegar a um diagnóstico precoce, mas o que o texto aponta como lacuna é a falta de algo voltado para as famílias.",
         "E": "É o contrário: o texto diz que os pacientes **perdem** a habilidade de usar aplicativos."},
        "Quando o texto fala em **lacuna** (\"não havia nada voltado para...\"), a inovação é preencher essa lacuna.",
        [rec("desc34", "correta", "Descomplica"), rec("tm_lc", "C", "Toda Matéria")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Aplicativo de apoio a familiares de pessoas com Alzheimer"),
         cl(LP, "Estudo do texto", "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Reportagem sobre inovação estudantil")],
        "**Objetivo:** identificar a informação principal (a inovação) numa reportagem.\n\n**O que facilita:** a fala da estudante explica a lacuna que o app preenche.\n\n**O que dificulta:** C é atraente porque o texto cita o diagnóstico precoce; a diferença está no foco do app (as famílias).",
        "Proponha um mini-projeto: em grupos, a turma identifica um problema da escola ou do bairro e descreve um app ou solução para ele, explicando **para quem** é e **qual lacuna** preenche.",
        "O envelhecimento da população brasileira aumenta o número de pessoas com demências como o Alzheimer. Projetos de estudantes em feiras de ciências têm proposto soluções tecnológicas para problemas de saúde.",
        recp("desc34", "tm_lc"),
        (DESC.format(s=SLUG[34]), TM)),
    "35": mc(
        "O texto, da CNN Brasil, apresenta uma pesquisa australiana com jovens de 18 a 25 anos: **assistir à TV e jogar videogame** estiveram ligados a **mais foco**, enquanto **redes sociais** levaram a **queda de atenção** e mudanças negativas de humor, até com exposições de três minutos. No fim, a equipe diz que o tempo de tela não deve ser visto só como negativo: \"**As telas não são o problema em si**, mas precisamos fazer escolhas que realmente funcionem para cada jovem\".\n\nA pergunta: o que o texto defende sobre o uso de telas pelos jovens?",
        "O texto não condena as telas nem recomenda uma atividade específica. A conclusão é ter **consciência** de como cada tipo de uso afeta o cérebro e **escolher bem**. Isso é defender o **equilíbrio no uso das tecnologias digitais**. Resposta **C**.",
        {"A": "A TV aparece como um dos resultados da pesquisa, não como hábito recomendado.",
         "B": "A pesquisa fala de foco e esforço cognitivo nos jogos, não de socialização.",
         "D": "Os resultados educacionais aparecem como um benefício possível, não como o centro da reflexão.",
         "E": "Os jogos exigiram mais esforço cognitivo, mas a conclusão é fazer escolhas adequadas a cada jovem, não priorizar um tipo de atividade."},
        "Em textos de divulgação científica, a **posição defendida** costuma estar no fim, na fala do pesquisador. Aqui: \"As telas não são o problema em si\".",
        [rec("ot35", "correta", "O Tempo"), rec("tm_lc", "analise", "Toda Matéria")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Uso equilibrado de telas por jovens"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Divulgação científica: resultados e conclusão do pesquisador")],
        "**Objetivo:** identificar a tese defendida num texto de divulgação científica.\n\n**O que facilita:** a fala final da neurocientista resume a posição.\n\n**O que dificulta:** A e E pegam resultados parciais da pesquisa como se fossem a recomendação.",
        "Peça que cada aluno registre, por um dia, quanto tempo passa em cada tipo de tela (redes, vídeos, jogos, estudo) e como se sentiu depois. Compare com os resultados da pesquisa.",
        "O debate sobre telas e jovens está forte no Brasil: em 2025, entrou em vigor a lei que restringe celulares nas escolas, e o governo federal publicou um guia sobre o uso de telas por crianças e adolescentes.",
        recp("ot35", "tm_lc"),
        (OT.format(n=35), TM)),
}

salvar(PROVA, F)

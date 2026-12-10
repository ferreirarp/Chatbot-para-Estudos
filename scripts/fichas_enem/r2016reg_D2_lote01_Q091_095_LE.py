#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 91 a 95 (inglês e espanhol)."""
from base import cl, mc, salvar
from r2016reg_D2_comum import ESP, ING, PROVA, fontes, inep, nota, recs, recsp, sem_fonte

LE = "Língua estrangeira: leitura e gramática (complemento)"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"

F = {
    "91-ingles": mc(
        "Trecho da revista *Discover* (2012) chamado *Frankentissue*: pesquisadores australianos criaram uma **bio-tinta** (*bio-ink*) que é um passo para imprimir tecido humano vivo numa impressora jato de tinta, ponto a ponto (cada gota tem de 10 mil a 30 mil células). O objetivo é produzir tecidos sob medida para cirurgias, como \"curativos vivos\". Mas ainda é quase impossível copiar estruturas complexas, como os glóbulos do fígado ou as pirâmides do rim, que exigem impressoras 3D. **No momento, pele e outros tecidos planos são os mais promissores** para a impressora jato de tinta.\n\nA pergunta: qual é a perspectiva mais promissora no momento?",
        "A última frase responde: *At the moment, skin and other flat tissues are most promising for the inkjet* (no momento, pele e outros tecidos planos são os mais promissores). E a tecnologia descrita é a bio-tinta. Juntando: **desenvolvimento de uma tinta para produzir pele e tecidos humanos finos**. Resposta **C**.",
        {"A": "A bio-tinta é produzida em laboratório, não é um \"produto natural\"; e o texto não fala em reparar tecidos com ela diretamente.",
         "B": "Não há impressora para traçar mapas cirúrgicos; a impressora imprime tecido.",
         "D": "O texto diz que estruturas como o rim **ainda** são quase impossíveis de reproduzir; é o oposto do mais promissor.",
         "E": "Os glóbulos do fígado aparecem só como exemplo de estrutura difícil de copiar; ninguém fala em extraí-los."},
        "A pergunta pede o que é mais promissor **para este momento**. Procure no texto a expressão *At the moment*.",
        recs("91i"),
        [cl(ING, LE, "Compreensão global do texto", "Notícia científica: bio-tinta para imprimir pele e tecidos finos"),
         cl(ING, LE, "Vocabulário e expressões em contexto", "Expressões-chave: bio-ink, flat tissues, at the moment")],
        "**Objetivo:** localizar uma informação específica num texto de divulgação científica.\n\n**O que facilita:** a resposta está na última frase, com marcador de tempo claro (*At the moment*).\n\n**O que dificulta:** D e E reaproveitam palavras do texto (*kidney*, *liver*, *globules*) que aparecem justamente como exemplos do que **ainda não** é possível."
        + nota("91i") + inep("91i"),
        "Mostre um vídeo curto sobre bioimpressão 3D e peça que a turma liste, em inglês, os tecidos fáceis e difíceis de imprimir.",
        "A bioimpressão de pele já é testada para tratar queimaduras e para substituir testes de cosméticos em animais.",
        recsp("91i"),
        fontes("91i")),
    "92-ingles": mc(
        "Cartaz do governo do estado de Connecticut (EUA). No alto, uma lista de catástrofes famosas: pandemia de gripe, 11 de setembro, terremoto no Haiti, furacão Katrina, acidente nuclear de Chernobyl. Embaixo: **Connecticut? Would you know what to do if disaster struck here? Learn to live prepared** (Você saberia o que fazer se um desastre acontecesse aqui? Aprenda a viver preparado). Ao lado, a capa de um *Guide to Emergency Preparedness* (guia de preparação para emergências) e o endereço do site oficial.\n\nA pergunta: ao clicar no endereço do cartaz, o leitor tem acesso a quê?",
        "O cartaz convida o leitor a \"aprender a viver preparado\" e mostra o *Guide to Emergency Preparedness*: o site traz **medidas de emergência a serem tomadas em catástrofes**. Resposta **E**.",
        {"A": "O site orienta o cidadão sobre o que **ele** deve fazer; não é um relatório das ações do governo local.",
         "B": "Não há menção a relatos de sobreviventes; as tragédias citadas servem só para chamar a atenção.",
         "C": "A lista de desastres é um recurso de impacto; o site não é um catálogo de tipos de desastre.",
         "D": "As catástrofes listadas aconteceram em outros lugares (Haiti, Chernobyl...); a pergunta é justamente se Connecticut estaria preparado."},
        "Leia a frase *Learn to live prepared* e o título do guia na imagem: *emergency preparedness*.",
        recs("92i"),
        [cl(ING, LE, "Compreensão global do texto", "Cartaz de campanha: preparação para emergências"),
         cl(ING, ARG, "relação entre usos e propósitos comunicativos", "Elementos verbais e não verbais em cartaz de utilidade pública")],
        "**Objetivo:** reconhecer a finalidade de um cartaz de utilidade pública em inglês.\n\n**O que facilita:** a palavra *prepared* e o título do guia deixam clara a função do site.\n\n**O que dificulta:** a lista de desastres famosos no topo pode levar o aluno a C ou D."
        + sem_fonte("o cartaz diz *Learn to live prepared* e mostra o guia *Emergency Preparedness*, então o site traz orientações de preparação",
                    "eliminamos as alternativas que falam de relatos, catálogos ou acidentes locais, que não aparecem no cartaz", "E")
        + inep("92i"),
        "Peça que a turma monte, em inglês, um cartaz parecido sobre o risco mais comum na cidade (enchente, deslizamento, calor extremo).",
        "A Defesa Civil brasileira também publica guias e envia alertas por SMS sobre chuvas fortes e deslizamentos.",
        recsp("92i"),
        fontes("92i")),
    "93-ingles": mc(
        "Notícia da BBC (2012): o Politecnico di Milano, uma das principais universidades da Itália, anunciou que a partir de 2014 a maior parte dos cursos de graduação (e todos os de pós-graduação) seria **ensinada e avaliada inteiramente em inglês**, e não em italiano. A universidade acredita que, se continuar falando só italiano, corre o risco de ficar isolada e não conseguir competir como instituição internacional.\n\nA pergunta: o que a universidade decidiu?",
        "O texto diz que os cursos serão *taught and assessed entirely in English rather than Italian* (ensinados e avaliados inteiramente em inglês, e não em italiano) e explica o motivo: a globalização do ensino superior. Ou seja, a universidade vai **substituir a língua nacional para se inserir no contexto da globalização**. Resposta **D**.",
        {"A": "A mudança vale para as aulas e avaliações dos cursos, não para um exame de ingresso.",
         "B": "O texto não fala em ampliar vagas para estrangeiros.",
         "C": "Divulgação no mercado internacional não é mencionada; a medida é trocar a língua do ensino.",
         "E": "É o contrário: o italiano deixa de ser a língua da maioria dos cursos."},
        "O título já resume a decisão: *Italian university switches to English* (troca para o inglês).",
        recs("93i"),
        [cl(ING, LE, "Compreensão global do texto", "Notícia: universidade italiana adota o inglês no ensino"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Inglês como língua da internacionalização acadêmica")],
        "**Objetivo:** identificar a informação principal de uma notícia.\n\n**O que facilita:** título e primeiro parágrafo dizem a mesma coisa.\n\n**O que dificulta:** A e B parecem consequências plausíveis da internacionalização, mas não estão no texto."
        + nota("93i") + inep("93i"),
        "Debata com a turma: quais as vantagens e as perdas de uma universidade brasileira dar aulas só em inglês?",
        "Universidades brasileiras vêm ampliando disciplinas ministradas em inglês para atrair estudantes estrangeiros.",
        recsp("93i"),
        fontes("93i")),
    "94-ingles": mc(
        "Trecho da canção *Ebony and ivory*, de Paul McCartney: o ébano (madeira escura) e o marfim (claro) vivem em perfeita harmonia, lado a lado no teclado do piano; *why don't we?* (por que nós não?). As pessoas são iguais em todo lugar, há bem e mal em todos, e aprendemos a dar uns aos outros o que precisamos para sobreviver juntos.\n\nA pergunta: o que a canção defende?",
        "As teclas pretas (ébano) e brancas (marfim) do piano são uma **metáfora** de pessoas de cores de pele diferentes. Se as teclas convivem em harmonia, por que as pessoas não? A canção defende o **respeito étnico**. Resposta **E**.",
        {"A": "*We learn to live, we learn to give* fala de aprender a conviver, mas o tema central é a harmonia entre pessoas de cores diferentes, não o aprendizado compartilhado.",
         "B": "*Give each other what we need* não se refere a doações materiais.",
         "C": "A canção não trata de manifestações culturais.",
         "D": "O verso diz que há bem e mal **em todos** (*in ev'ryone*); não defende o bem contra o mal."},
        "Pense nas cores do ébano e do marfim. Que relação entre pessoas elas podem representar?",
        recs("94i"),
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Metáfora ebony and ivory: harmonia racial"),
         cl(ING, LIT, "produção literária e processo social", "Canção engajada contra o racismo")],
        "**Objetivo:** interpretar uma metáfora numa letra de canção.\n\n**O que facilita:** a pergunta *why don't we?* liga o piano às pessoas.\n\n**O que dificulta:** é preciso saber (ou deduzir) que ébano é escuro e marfim é claro; sem isso, A e D parecem razoáveis."
        + nota("94i") + inep("94i"),
        "Ouça a canção com a turma e peça que identifiquem outras metáforas de convivência entre diferentes.",
        "O debate sobre racismo e convivência étnica segue atual, com campanhas antirracismo no esporte e nas redes sociais.",
        recsp("94i"),
        fontes("94i")),
    "95-ingles": mc(
        "Texto da BBC sobre a palavra **BOGOF**, usada como substantivo (*There are some great bogofs on at the supermarket*) ou adjetivo (*bogof offers*). É um **acrônimo** (palavra formada pelas iniciais de uma expressão) e, falado em voz alta, soa engraçado para o nativo porque lembra o insulto *Bog off!* (\"vá embora\"). O BOGOF é a estratégia de marketing de supermercado mais conhecida: chegou dos EUA na recessão dos anos 1970 e voltou à moda nos anos 1990; o consumidor se atrai pela ideia de ganhar algo de graça.\n\nA pergunta: para que se usa a expressão bogof?",
        "BOGOF vem de *Buy One, Get One Free* (compre um, leve outro grátis); o texto não traz essa expansão, mas ela ajuda a entender a sigla. O texto diz que é a estratégia de marketing de supermercado mais conhecida e que atrai os consumidores pela ideia de *get something for nothing*. Ela serve para **anunciar mercadorias em promoção**. Resposta **A**.",
        {"B": "*Bog off!* (vá embora) é só a palavra com som parecido, que torna o acrônimo engraçado; não é o uso de *bogof*.",
         "C": "O que é \"um pouco antiquado\" é o insulto *Bog off*, não os produtos.",
         "D": "A recessão dos anos 1970 é só o momento em que a estratégia foi importada dos EUA (*first imported from the USA*); não é o uso da palavra.",
         "E": "Falar \"em voz alta\" aparece para explicar a pronúncia do acrônimo."},
        "Os exemplos do primeiro parágrafo (*great bogofs at the supermarket*, *bogof offers*) mostram onde e como a palavra é usada.",
        recs("95i"),
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Acrônimo BOGOF: promoção de supermercado"),
         cl(ING, LE, "Gramática em contexto", "Formação de palavras: acrônimos")],
        "**Objetivo:** deduzir o sentido de uma palavra pelo contexto.\n\n**O que facilita:** o texto dá exemplos de uso e explica que é uma estratégia de supermercado.\n\n**O que dificulta:** o trecho sobre *Bog off!* (ir embora) e sobre a recessão pode levar a B ou D."
        + sem_fonte("os exemplos de uso (*bogof offers* no supermercado) indicam uma oferta",
                    "o terceiro parágrafo define BOGOF como estratégia de marketing que dá \"algo de graça\"; B, D e E usam detalhes laterais", "A")
        + inep("95i"),
        "Peça que a turma traga folhetos de supermercado e traduza para o inglês as promoções encontradas (\"leve 3, pague 2\" etc.).",
        "Promoções do tipo \"leve 2, pague 1\" são comuns no varejo brasileiro, e o Código de Defesa do Consumidor exige clareza nessas ofertas.",
        recsp("95i"),
        fontes("95i")),
    "91-espanhol": mc(
        "Notícia do jornal argentino *Página 12*: um tribunal mandou que os filhos adotivos da dona do jornal *Clarín* fornecessem material genético (mesmo sem consentimento) para saber se são filhos de desaparecidos da ditadura, atendendo a pedido das *Abuelas de Plaza de Mayo*. Mas o tribunal limitou a comparação apenas às famílias de pessoas desaparecidas até certas datas de 1976. A presidente das Abuelas, Estela Carlotto, disse: *Es una de cal y otra de arena, es querer quedar bien con Dios y con el diablo*. Achou um passo importante, mas criticou a limitação: *Seguimos con la historia de que acá hay de primera y de segunda* (continua a história de que aqui há gente de primeira e de segunda).\n\nA pergunta: para que Carlotto usa a expressão *una de cal y otra de arena*?",
        "A expressão quer dizer \"uma boa e outra ruim\": o tribunal agradou um lado (mandou fazer a coleta) e o outro (limitou a comparação). Carlotto completa com *quedar bien con Dios y con el diablo* (ficar bem com Deus e com o diabo) e reclama que, neste caso, há tratamento diferente (*de primera y de segunda*). É uma forma de **ironizar a parcialidade da Justiça** nessa ação. Resposta **C**.",
        {"A": "O texto diz que a coleta não será imediata, mas isso é dito pelo jornalista, não é o sentido da expressão de Carlotto.",
         "B": "Ela até reconhece que a extração vai acontecer (*sí o sí*), mas a expressão aponta a mistura de decisão boa e ruim, não a certeza da execução.",
         "D": "Carlotto **apoia** a coleta compulsória (chama de *un paso importante*); o que ela critica é a limitação.",
         "E": "A expressão sugere justamente que a decisão é ambígua, não algo consolidado."},
        "Leia a frase seguinte à expressão: *querer quedar bien con Dios y con el diablo*. O que ela sugere sobre o tribunal?",
        recs("91e"),
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Expressão idiomática: una de cal y otra de arena"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Abuelas de Plaza de Mayo e os filhos de desaparecidos na Argentina")],
        "**Objetivo:** interpretar uma expressão idiomática pelo contexto.\n\n**O que facilita:** Carlotto explica a expressão logo depois (Deus e o diabo; primeira e segunda).\n\n**O que dificulta:** o texto é longo e cheio de detalhes jurídicos; A e B reaproveitam informações verdadeiras do texto que não explicam a expressão."
        + nota("91e") + inep("91e"),
        "Explique o contexto histórico das Abuelas de Plaza de Mayo e peça expressões equivalentes em português (\"uma no cravo, outra na ferradura\").",
        "As Abuelas seguem identificando netos sequestrados durante a ditadura argentina por meio de exames de DNA.",
        recsp("91e"),
        fontes("91e")),
    "92-espanhol": mc(
        "Trecho de *Preámbulo a las instrucciones para dar cuerda al reloj*, de Julio Cortázar: quando te dão um relógio de presente, te dão também \"um pequeno inferno florido\", a obrigação de dar corda todos os dias, a obsessão pela hora exata, o medo de perdê-lo ou de que o roubem, a mania de comparar com outros relógios. E termina: *No te regalan un reloj, tú eres el regalado, a ti te ofrecen para el cumpleaños del reloj* (não te dão um relógio: o presente és tu, tu és oferecido no aniversário do relógio).\n\nA pergunta: o que Cortázar faz ao transformar essa ação cotidiana em literatura?",
        "O texto inverte a relação: quem ganha o relógio passa a servir a ele (dar corda, vigiar a hora, temer perdê-lo). No final, a pessoa é que vira o \"presente\". Cortázar **convida o leitor a refletir sobre a coisificação do ser humano**, que vira objeto do próprio objeto. Resposta **C**.",
        {"A": "O texto não compara relógios modernos e antigos; até elogia a marca \"suíça\" de forma irônica.",
         "B": "A situação do presente é só o ponto de partida, não o assunto.",
         "D": "O tempo aparece, mas o foco é a pessoa dominada pelo objeto, não a passagem do tempo.",
         "E": "O narrador não critica o leitor; diz que quem dá o presente \"não sabe\" o que está dando."},
        "Releia a última frase: quem é o presente de quem?",
        recs("92e"),
        [cl(ESP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Cortázar: inversão sujeito/objeto e coisificação"),
         cl(ESP, LE, "Compreensão global do texto", "Texto literário: o relógio que domina a pessoa")],
        "**Objetivo:** interpretar o sentido crítico de um texto literário.\n\n**O que facilita:** a frase final é muito clara (*tú eres el regalado*).\n\n**O que dificulta:** D é tentadora, pois o relógio lembra o tempo; mas o texto fala da obrigação e da posse, não da efemeridade."
        + nota("92e") + inep("92e"),
        "Peça que os alunos escrevam um parágrafo no mesmo estilo sobre o celular: \"quando te dão um celular, te dão...\"",
        "A dependência do celular e das notificações é tema frequente de pesquisas sobre saúde mental.",
        recsp("92e"),
        fontes("92e")),
    "93-espanhol": mc(
        "Poema *Agua*, do livro *Sueños mexicanos* (sonhos mexicanos): sonhar que carrega um cântaro (jarra) na cabeça significa sucesso e triunfo; banhar-se num rio de água fervendo é sinal (*augurio*) de inimigos e de faca nas costas; banhar-se em rio de água suja é perder alguém próximo.\n\nA pergunta: que aspecto da cultura popular mexicana o poema retoma?",
        "Cada estrofe diz o que **significa sonhar** com algo: *al soñar...será éxito*, *es augurio de enemigos*, *es perder a alguien*. O poema retoma a **crença na relevância dos sonhos como premonições ou conselhos**. Resposta **B**.",
        {"A": "O rio de \"água suja\" aparece num sonho e anuncia uma perda; o poema não trata de poluição.",
         "C": "O cântaro é imagem de sonho, não um chamado para resgatar uma tradição.",
         "D": "Não há defesa da preservação da água.",
         "E": "Inimigos e traição aparecem como **previsão** do sonho, não como conselho de cautela."},
        "Observe o título do livro (*Sueños mexicanos*) e a palavra *augurio* (presságio).",
        recs("93e"),
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Cultura popular mexicana: interpretação de sonhos"),
         cl(ESP, LIT, "produção literária e processo social", "Poema de tradição popular")],
        "**Objetivo:** reconhecer um traço cultural num poema.\n\n**O que facilita:** a estrutura se repete (\"sonhar com X = Y\").\n\n**O que dificulta:** A, D e E pegam elementos concretos (água suja, inimigos) e ignoram que tudo acontece em sonho."
        + sem_fonte("as três estrofes seguem o modelo \"sonhar com X anuncia Y\", que é crença em sonhos premonitórios",
                    "o título do livro e a palavra *augurio* confirmam; as outras alternativas tomam imagens do sonho ao pé da letra", "B")
        + inep("93e"),
        "Peça que a turma pesquise crenças brasileiras sobre sonhos (\"sonhar com dente caindo...\") e compare com o poema.",
        "Livros de interpretação de sonhos continuam populares em vários países, inclusive no Brasil.",
        recsp("93e"),
        fontes("93e")),
    "94-espanhol": mc(
        "Texto de opinião *Inestabilidad estable* (instabilidade estável), de jornal espanhol: os avós, pais, professores, bancos e seguradoras que nos aconselhavam a buscar estabilidade e um trabalho fixo \"nos davam gato por lebre\" (nos enganavam). O mundo atual, que achamos que transformamos com um toque na tela, é que está nos moldando segundo um coeficiente de lucro, nos \"liquefazendo\".\n\nA pergunta: o que o título, com dois termos contraditórios, antecipa?",
        "\"Instabilidade estável\" é um **paradoxo** (junção de ideias opostas): a única coisa estável hoje é a própria instabilidade. O texto diz que a estabilidade prometida era uma ilusão e que o mundo nos \"liquefaz\" o tempo todo. O título expressa a **permanência da inconstância numa sociedade de mudanças contínuas**. Resposta **E**.",
        {"A": "O texto cita a rentabilidade, mas o título não fala de competitividade; fala de instabilidade.",
         "B": "A busca de estabilidade é justamente o que o autor diz ser um engano.",
         "C": "O autor critica os conselhos das gerações anteriores, mas o título não expressa essa negação; expressa um paradoxo sobre o presente.",
         "D": "Realização pessoal e profissional não é o assunto do título."},
        "Junte as duas palavras do título: o que é que \"fica estável\" no mundo descrito?",
        recs("94e"),
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Paradoxo no título: inestabilidad estable"),
         cl(ESP, ARG, "formas de apresentação de diferentes pontos de vista", "Artigo de opinião sobre a sociedade líquida")],
        "**Objetivo:** interpretar uma figura de linguagem (paradoxo) no título.\n\n**O que facilita:** o enunciado já avisa que os termos são contraditórios.\n\n**O que dificulta:** vocabulário difícil (*gato por liebre*, *licuando*) e alternativas que repetem temas do texto (lucro, trabalho fixo, gerações anteriores)."
        + sem_fonte("\"instabilidade estável\" = a instabilidade é o que permanece, ideia de E",
                    "o texto afirma que a estabilidade prometida era enganosa e que o mundo nos \"liquefaz\"; A, B, C e D não juntam os dois termos do título", "E")
        + inep("94e"),
        "Apresente outros paradoxos (\"silêncio ensurdecedor\") e peça que os alunos criem títulos paradoxais para notícias.",
        "O trabalho por aplicativo e os contratos temporários alimentam o debate sobre a falta de estabilidade no emprego.",
        recsp("94e"),
        fontes("94e")),
    "95-espanhol": mc(
        "Grafite do grupo *Acción Poética Lima*, num muro de Lima (Peru): **NO SUPE QUÉ PONERME Y ME PUSE FELIZ** (não soube o que vestir e fiquei feliz).\n\nA pergunta: na primeira ocorrência, *poner(se)* = vestir uma roupa. O que indica na segunda?",
        "Em *ponerme* (\"que roupa pôr\"), o verbo tem sentido de vestir. Em *me puse feliz*, *ponerse* + adjetivo indica que a pessoa **passou a ficar** feliz: é uma **mudança de estado**. O humor vem do jogo: em vez de vestir uma roupa, a pessoa \"vestiu\" a felicidade. Resposta **B**.",
        {"A": "Início de ação seria *ponerse a* + infinitivo (*se puso a cantar*, começou a cantar); aqui vem um adjetivo.",
         "C": "Não há ideia de concluir algo.",
         "D": "Não há dois fatos ao mesmo tempo.",
         "E": "Continuidade seria expressa por *seguir* ou *estar* + gerúndio."},
        "Compare: *ponerse una camisa* (vestir uma camisa) e *ponerse feliz/triste/rojo* (ficar feliz/triste/vermelho).",
        recs("95e"),
        [cl(ESP, LE, "Gramática em contexto", "Verbo ponerse + adjetivo: mudança de estado"),
         cl(ESP, LE, "Vocabulário e expressões em contexto", "Jogo de palavras com poner em grafite")],
        "**Objetivo:** reconhecer o valor de um verbo de mudança em espanhol.\n\n**O que facilita:** o enunciado já explica a primeira ocorrência.\n\n**O que dificulta:** A é a confusão mais comum, porque *ponerse a* + infinitivo indica início de ação."
        + sem_fonte("*ponerse* + adjetivo é a construção do espanhol para \"ficar\" (mudança de estado)",
                    "trocando por português, \"me pus feliz\" = \"fiquei feliz\", que é passar de um estado para outro", "B")
        + inep("95e"),
        "Monte uma lista de verbos de mudança em espanhol (*ponerse*, *volverse*, *hacerse*, *quedarse*) com exemplos da turma.",
        "Intervenções poéticas em muros, como as da Acción Poética, se espalharam por várias cidades da América Latina.",
        recsp("95e"),
        fontes("95e")),
}

salvar(PROVA, F)

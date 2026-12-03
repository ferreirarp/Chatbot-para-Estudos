#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém, 1º dia (caderno 1, azul): questões 56 a 65 (Ciências Humanas)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D1_CD1"
FIL, HIS, GEO, SOC = "Filosofia", "História", "Geografia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2025_PV_impresso_D3_CD1.pdf"
MEMO = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-1-questao-{n}"
HPM = "https://hplusmed.com.br/resolve/enem/2025/belem/questao-{n}/"
HPM_IDX = "https://hplusmed.com.br/resolve/enem/2025/belem/"
PFN_CAT = "https://profinho.com.br/blog/category/resolucao-de-questoes-enem/"

novo("hpm_idx", "Aplicação de Belém resolvida: gabarito e lista de questões", HPM_IDX, "comentario")
novo("pfn_cat", "Questões do ENEM resolvidas: Linguagens e Humanas (índice)", PFN_CAT, "comentario")
for n in (58, 60, 61, 63):
    novo(f"memo{n}", f"Questão {n}: resolução passo a passo", MEMO.format(n=n), "comentario")
for n in (56, 57, 60, 61, 62, 64):
    novo(f"hpm{n}", f"Questão {n} resolvida e comentada", HPM.format(n=n), "comentario")
novo("imig_esp", "Imigração espanhola no Brasil", "https://pt.wikipedia.org/wiki/Imigra%C3%A7%C3%A3o_espanhola_no_Brasil", "wikipedia")
novo("colonato", "Colonato (trabalho nas fazendas de café)", "https://pt.wikipedia.org/wiki/Colonato", "wikipedia")
novo("imig_br", "Imigração no Brasil", "https://pt.wikipedia.org/wiki/Imigra%C3%A7%C3%A3o_no_Brasil", "wikipedia")
novo("historiografia", "Historiografia", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_da_Hist%C3%B3ria", "wikipedia")
novo("hist_baixo", "História vista de baixo", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_vista_de_baixo", "wikipedia")
novo("memoria_col", "Memória coletiva", "https://pt.wikipedia.org/wiki/Mem%C3%B3ria_coletiva", "wikipedia")
novo("olimp2016", "Controvérsias sobre os Jogos Olímpicos de 2016 (remoções e mercado imobiliário)", "https://pt.wikipedia.org/wiki/Controv%C3%A9rsias_sobre_os_Jogos_Ol%C3%ADmpicos_de_Ver%C3%A3o_de_2016", "wikipedia")
novo("vila_autodromo", "Vila Autódromo", "https://pt.wikipedia.org/wiki/Vila_Aut%C3%B3dromo", "wikipedia")
novo("protestos_copa", "Protestos no Brasil contra a Copa do Mundo de 2014", "https://pt.wikipedia.org/wiki/Protestos_no_Brasil_contra_a_Copa_do_Mundo_FIFA_de_2014", "wikipedia")
novo("sincretismo", "Sincretismo", "https://pt.wikipedia.org/wiki/Sincretismo_religioso", "wikipedia")
novo("sao_jorge", "São Jorge", "https://pt.wikipedia.org/wiki/S%C3%A3o_Jorge", "wikipedia")
novo("ogum", "Ogum", "https://pt.wikipedia.org/wiki/Ogum_na_Umbanda", "wikipedia")
novo("canudos", "Guerra de Canudos", "https://pt.wikipedia.org/wiki/Guerra_de_Canudos", "wikipedia")
novo("grupo_estado", "Grupo Estado (O Estado de S. Paulo e as reportagens de Canudos)", "https://pt.wikipedia.org/wiki/Grupo_Estado", "wikipedia")
novo("mov_negro", "Movimento negro no Brasil", "https://pt.wikipedia.org/wiki/Movimento_negro_no_Brasil", "wikipedia")
novo("mov_negro_pe", "Movimento negro em Pernambuco", "https://pt.wikipedia.org/wiki/Movimento_negro_em_Pernambuco", "wikipedia")
novo("intolerancia", "Intolerância religiosa (inclui o conceito de racismo religioso)", "https://pt.wikipedia.org/wiki/Discrimina%C3%A7%C3%A3o_religiosa", "wikipedia")
novo("post_img", "Frans Post, Paisagem com plantação (1660), imagem na Wikimedia", "https://pt.wikipedia.org/wiki/Ficheiro:Frans_Post_-_Paisagem_com_planta%C3%A7%C3%A3o,_1660.JPG", "imagem")
novo("mata_atlantica", "Mata Atlântica", "https://pt.wikipedia.org/wiki/Mata_Atl%C3%A2ntica", "wikipedia")
novo("cruzadas", "Cruzadas", "https://pt.wikipedia.org/wiki/Cruzada", "wikipedia")
novo("mediterraneo", "História da região do Mediterrâneo", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_da_regi%C3%A3o_do_Mediterr%C3%A2neo", "wikipedia")
novo("economia_pe", "Economia de Pernambuco (polo de confecções do Agreste)", "https://pt.wikipedia.org/wiki/Economia_de_Pernambuco", "wikipedia")
novo("carnaval_doc", "Estou Me Guardando para Quando o Carnaval Chegar (documentário sobre Toritama)", "https://pt.wikipedia.org/wiki/Estou_Me_Guardando_para_Quando_o_Carnaval_Chegar", "wikipedia")
novo("esperanca_vida", "Esperança de vida", "https://pt.wikipedia.org/wiki/Esperan%C3%A7a_de_vida", "wikipedia")
novo("idh", "Índice de Desenvolvimento Humano", "https://pt.wikipedia.org/wiki/%C3%8Dndice_de_Desenvolvimento_Humano", "wikipedia")
novo("demografia_br", "Demografia do Brasil", "https://pt.wikipedia.org/wiki/Demografia_do_Brasil", "wikipedia")

F = {
    "56": mc(
        "O texto, do sociólogo José de Souza Martins, conta que a **imigração espanhola** para São Paulo cresceu quando a vinda de italianos com passagem paga ficou mais difícil e quando **muitos italianos começaram a deixar São Paulo** (voltando para a Itália ou indo para outros países), entre o fim do século XIX e o começo do XX. Os espanhóis eram, na maioria, camponeses pobres que vinham com a família, **com viagem paga pelo governo brasileiro**, direto para as fazendas.\n\nA pergunta: que problema a ação do Estado buscava resolver?",
        "O governo pagava a viagem de famílias inteiras para trabalhar nas fazendas de café. Isso só faz sentido se faltava gente para trabalhar: com a saída dos italianos, as fazendas perdiam braços. A ação do Estado buscava resolver a **diminuição da mão de obra disponível**. Resposta **E**.",
        {"A": "O texto não fala de impostos ou arrecadação.",
         "B": "A produção de café não estava parada; o problema era garantir trabalhadores para ela.",
         "C": "O fim do tráfico de escravizados (1850) e a Abolição (1888) explicam a origem da busca por imigrantes, mas o texto liga a vinda dos espanhóis à **saída dos italianos**.",
         "D": "O trabalho assalariado (ou o colonato) era o modelo adotado com os imigrantes; não era o problema a ser resolvido."},
        "Quando o governo **paga passagem** de trabalhadores, pergunte: o que estava faltando? Normalmente, braços.",
        [rec("hpm56", "correta", "Hplusmed"), rec("imig_esp", "enunciado"), rec("colonato", "D"), rec("imig_br", "C")],
        [cl(HIS, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Imigração espanhola subvencionada para as fazendas de café"),
         cl(HIS, HISC, "Brasil República (1889-1930)", "Escassez de mão de obra na economia cafeeira paulista")],
        "**Objetivo:** relacionar a política de imigração subvencionada à necessidade de mão de obra no café.\n\n**O que facilita:** o texto dá a causa (saída dos italianos) e a ação (viagem paga).\n\n**O que dificulta:** C é historicamente verdadeira como contexto geral, o que atrai quem responde pelo conteúdo decorado e não pelo texto.\n\n**Dados do INEP:** habilidade H8; nível difícil.",
        "Faça uma linha do tempo: fim do tráfico (1850), Abolição (1888), auge da imigração italiana, saída de italianos, chegada dos espanhóis (auge após 1905). Peça que os alunos expliquem a lógica de cada etapa.",
        "Políticas migratórias ligadas à falta de trabalhadores seguem atuais: vários países abrem vistos para setores com escassez de mão de obra, enquanto o Brasil recebe hoje migrantes venezuelanos, haitianos e outros.",
        recp("imig_esp", "colonato"),
        (HPM.format(n=56), INEP)),
    "57": mc(
        "O trecho, de uma entrevista do historiador Kenneth Maxwell à Folha (2000, ano dos 500 anos do Brasil), diz que as pessoas veem a história de modo diferente porque têm vidas diferentes: quem descende de pessoas trazidas em **navio negreiro** vê a história de um jeito; quem descende dos que chegaram em **caravelas**, de outro.\n\nA pergunta: em que se apoia a compreensão dos acontecimentos do passado, segundo o texto?",
        "O mesmo acontecimento (a colonização) é lembrado de forma oposta por quem descende dos colonizadores e por quem descende dos escravizados. A forma de compreender o passado depende de **quem olha**: sua origem, sua experiência, seu lugar na sociedade. Resposta **D**: perspectiva do sujeito.",
        {"A": "O texto não fala do Iluminismo nem de uma tradição filosófica.",
         "B": "A pesquisa científica não é o foco; o texto destaca a experiência de vida de quem interpreta.",
         "C": "Escolástica é a filosofia cristã medieval; não tem relação com o trecho.",
         "E": "As caravelas aparecem como símbolo da colonização, não da expansão do catolicismo."},
        "Se o texto diz que \"as pessoas veem a história de maneira diferente\", a resposta está no **ponto de vista de quem vê**.",
        [rec("hpm57", "correta", "Hplusmed"), rec("historiografia", "analise"), rec("hist_baixo", "dica"), rec("memoria_col", "B")],
        [cl(HIS, HISC, "Historiografia e fontes históricas", "Perspectiva do sujeito na interpretação do passado"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Memórias diferentes da colonização")],
        "**Objetivo:** reconhecer que a interpretação histórica depende do lugar social de quem a faz.\n\n**O que facilita:** a oposição navio negreiro × caravela é muito clara.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H2; nível \"facílima\".",
        "Peça que os alunos contem a chegada dos portugueses em 1500 do ponto de vista de um tupinambá, de um navegador e de uma pessoa escravizada trazida depois. Compare as versões.",
        "Debates sobre estátuas, nomes de ruas e datas comemorativas mostram que a disputa sobre como lembrar o passado continua viva.",
        recp("historiografia", "hist_baixo"),
        (HPM.format(n=57), HPM_IDX, INEP)),
    "58": mc(
        "O texto, de um livro do Ipea, critica a \"**cidade-mercadoria**\": projetos de cenografia urbana, revitalização de orlas e de antigas áreas industriais e intervenções espetaculares para **jogos e eventos mundiais**. Nesses espaços de investimento, as pessoas vivem em competição por status, consumo e paisagem.\n\nA pergunta: considerando os eventos esportivos internacionais no Brasil (como a Copa de 2014 e as Olimpíadas de 2016), que processo espacial esses projetos promoveram?",
        "Obras de revitalização e novas arenas deixam as áreas mais caras e atraentes para investidores. O preço dos imóveis e dos aluguéis sobe, e moradores mais pobres acabam saindo ou sendo removidos. O resultado foi a **valorização do mercado imobiliário**. Resposta **A**.",
        {"B": "Os projetos seguem padrões internacionais de \"cidade espetáculo\", não a valorização da cultura regional.",
         "C": "Houve o contrário: remoções de comunidades, como a Vila Autódromo, no Rio.",
         "D": "As intervenções visam investimento, não a conservação ambiental.",
         "E": "Esses projetos costumam ser decididos de cima para baixo, com pouca participação popular."},
        "\"Cidade-mercadoria\" = cidade tratada como **produto para investidores**. Pense em quem ganha com a valorização do solo.",
        [rec("memo58", "correta", "Memorize Vestibular"), rec("olimp2016", "C"), rec("vila_autodromo", "dica"), rec("protestos_copa", "E")],
        [cl(GEO, ORG, "Vida urbana", "Cidade-mercadoria, megaeventos e valorização imobiliária"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Produção do espaço urbano e segregação")],
        "**Objetivo:** relacionar intervenções urbanas para megaeventos à valorização do solo e à segregação.\n\n**O que facilita:** os termos \"cidade-mercadoria\" e \"espaços de investimento\".\n\n**O que dificulta:** C e E atraem quem confunde o discurso oficial dos projetos com seus efeitos reais.\n\n**Dados do INEP:** habilidade H18; nível fácil.",
        "Use o caso da Vila Autódromo (Rio, Olimpíadas de 2016) como estudo: quem morava lá, o que foi construído, para onde foram os moradores. Debata quem se beneficiou.",
        "A aplicação desta prova em Belém coincidiu com a COP30, evento que também gerou obras e debates sobre o que fica para os moradores depois que o grande evento termina.",
        recp("memo58", "olimp2016", "vila_autodromo"),
        (MEMO.format(n=58), HPM_IDX, INEP)),
    "59": mc(
        "O texto diz que o catolicismo no Brasil seguiu um caminho próprio: convivendo com mitos indígenas, deuses africanos e crenças de degredados portugueses, houve migração de **costumes, símbolos e mitos de uma religião para outra**. O culto aos santos, em especial a **São Jorge**, abriu espaço para identificações, associações e inversões.\n\nA pergunta: essa reinterpretação de elementos católicos representa o quê?",
        "Quando símbolos de religiões diferentes se misturam e passam a ser associados entre si (por exemplo, São Jorge identificado com o orixá **Ogum** em várias regiões do Brasil), temos o **sincretismo religioso**. Resposta **B**.",
        {"A": "As práticas devocionais não foram interrompidas; foram reinterpretadas e continuaram vivas.",
         "C": "Culturas agnósticas são as que não afirmam a existência de divindades; o texto fala de mitos e deuses.",
         "D": "Não houve incorporação de **dogmas**; houve mistura de símbolos e práticas.",
         "E": "O texto fala de várias crenças convivendo, não de unificação da divindade."},
        "Mistura de elementos de religiões diferentes = **sincretismo**. Exemplos clássicos: São Jorge e Ogum, Iemanjá e Nossa Senhora.",
        [rec("sincretismo", "correta"), rec("sao_jorge", "enunciado"), rec("ogum", "dica"), rec("pfn_cat", "analise", "Profinho")],
        [cl(HIS, DIV, "História cultural dos povos africanos", "Sincretismo religioso: São Jorge e Ogum"),
         cl(HIS, HISC, "Brasil Colônia", "Catolicismo popular e encontro de culturas")],
        "**Objetivo:** reconhecer o sincretismo religioso na formação cultural brasileira.\n\n**O que facilita:** o texto descreve a mistura de símbolos.\n\n**O que dificulta:** D usa um termo técnico (\"animistas\") que pode parecer adequado para religiões africanas e indígenas.\n\n**Dados do INEP:** habilidade H3; nível mediano. Não foram encontradas resoluções comentadas desta questão; um índice do Profinho a descreve como \"encontros culturais e sincretismo religioso\" e o gabarito B aparece no índice da aplicação publicado pela Hplusmed.",
        "Mostre imagens da festa de São Jorge no Rio de Janeiro (23 de abril), com missa, feijoada e roda de samba. Discuta: sincretismo é só mistura ou também estratégia de resistência das religiões perseguidas?",
        "A festa de São Jorge é uma das mais populares do Rio de Janeiro e reúne católicos e praticantes de religiões de matriz africana.",
        recp("sincretismo", "sao_jorge", "ogum"),
        (PFN_CAT, HPM_IDX, INEP)),
    "60": mc(
        "O texto conta que um jornal pioneiro no uso de correspondentes manteve os leitores informados, dia a dia, sobre a última campanha militar contra **Canudos** (1897), publicando os **telegramas** enviados do sertão baiano pelo correspondente **Euclides da Cunha**.\n\nA pergunta: por que essa novidade tecnológica favoreceu a cobertura da guerra?",
        "Antes do telégrafo, uma notícia do sertão levaria semanas para chegar a São Paulo. Com ele, as mensagens chegavam em pouco tempo, e o jornal podia publicar o \"dia a dia\" das operações. A tecnologia permitiu a **celeridade (rapidez) da circulação de notícias**. Resposta **E**.",
        {"A": "O telégrafo transmite textos curtos; não torna as narrativas mais eruditas.",
         "B": "Testemunhas continuaram importantes; o correspondente era, ele próprio, uma testemunha.",
         "C": "A tecnologia ajudou a informar, não a controlar os conflitos.",
         "D": "O texto não fala de fechamento de jornais monarquistas."},
        "Telégrafo = mensagens que viajam por fio, quase instantaneamente. Pense em **velocidade**.",
        [rec("memo60", "correta", "Memorize Vestibular"), rec("hpm60", "analise", "Hplusmed"), rec("canudos", "enunciado"), rec("grupo_estado", "dica")],
        [cl(HIS, HISC, "Brasil República (1889-1930)", "Guerra de Canudos e cobertura jornalística por telégrafo"),
         cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Tecnologia e circulação de notícias no fim do século XIX")],
        "**Objetivo:** relacionar uma inovação técnica (telégrafo) à transformação da imprensa.\n\n**O que facilita:** o texto destaca o acompanhamento \"dia a dia\".\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H21; nível fácil.",
        "Compare: quanto tempo levava uma notícia de Canudos a São Paulo de navio, por telégrafo e hoje pela internet? Discuta como a velocidade muda a forma de fazer jornalismo (e os erros que ela pode provocar).",
        "As reportagens de Euclides da Cunha deram origem ao livro Os Sertões (1902). Hoje, coberturas de guerra são acompanhadas em tempo real pelas redes sociais.",
        recp("canudos", "grupo_estado"),
        (MEMO.format(n=60), HPM.format(n=60), INEP)),
    "61": mc(
        "O texto, de um livro sobre história e religiões, conta que, em 2021, **lideranças negras do Recife** reivindicaram uma pasta (secretaria) dedicada à **cultura negra**. O termo se espalhou por fóruns, terreiros, agremiações, ONGs e escolas, onde ativistas discutiam sua história, religiosidade, o despertar de uma **consciência crítica** e, principalmente, como **fazer política pública**.\n\nA pergunta: o que essas reivindicações buscavam?",
        "Os ativistas queriam deixar de ser apenas objeto de políticas feitas por outros e passar a **definir as próprias pautas**: sua história, sua cultura, sua religiosidade, com voz dentro do governo. Isso é buscar autonomia e protagonismo, ou seja, **emancipar os sujeitos históricos**. Resposta **A**.",
        {"B": "A crítica ao pensamento colonizador está no horizonte do movimento, mas o texto destaca a construção de consciência crítica e de políticas públicas, não a \"neutralização\" de um pensamento.",
         "C": "Sindicatos não são citados entre os espaços de mobilização.",
         "D": "Não se busca padronizar tradições; o texto fala de diversidade de espaços e práticas.",
         "E": "O objetivo era político (políticas públicas), não divulgar pesquisas científicas."},
        "Quando um grupo luta para **decidir sobre si mesmo** e influenciar políticas, pense em **emancipação** e protagonismo.",
        [rec("memo61", "correta", "Memorize Vestibular"), rec("hpm61", "B", "Hplusmed"), rec("mov_negro_pe", "enunciado"), rec("intolerancia", "dica")],
        [cl(SOC, SOCC, "Movimentos sociais", "Militância negra no Recife e reivindicação de políticas de cultura"),
         cl(SOC, SOCC, "Relações étnico-raciais", "Protagonismo e consciência crítica no movimento negro")],
        "**Objetivo:** reconhecer o sentido emancipatório das reivindicações de um movimento social.\n\n**O que facilita:** o texto enfatiza consciência crítica e políticas públicas.\n\n**O que dificulta:** B é plausível e próxima do vocabulário de movimentos antirracistas; a distinção exige atenção ao que o texto realmente destaca.\n\n**Dados do INEP:** habilidade H22; nível \"dificílima\".",
        "Peça que os alunos pesquisem se a sua cidade tem secretaria ou conselho de igualdade racial e o que ele faz. Discuta a diferença entre políticas \"para\" um grupo e políticas construídas \"com\" ele.",
        "O racismo religioso contra terreiros de candomblé e umbanda segue como pauta importante do movimento negro; o Recife tem forte tradição de religiões de matriz africana.",
        recp("mov_negro", "mov_negro_pe", "intolerancia"),
        (MEMO.format(n=61), HPM.format(n=61), INEP)),
    "62": mc(
        "Dois textos:\n- **Texto I:** a pintura *Paisagem com plantação: o engenho* (1660), de Frans Post, pintor holandês que veio com Maurício de Nassau. Mostra um engenho, canaviais e trabalhadores, com a mata ao fundo.\n- **Texto II:** um historiador diz que a expansão do açúcar estimulou a **monocultura** em Pernambuco e que a pintura de Post é talvez a melhor imagem dessa **imposição da cana sobre o bioma local**.\n\nA pergunta: qual foi o impacto desse processo no período colonial?",
        "Para plantar cana, era preciso **derrubar a mata**; e os engenhos consumiam enormes quantidades de **lenha** nas fornalhas. Como a produção se concentrava no litoral nordestino, a Mata Atlântica dessa faixa foi sendo destruída. Resposta **D**: redução da vegetação nativa em áreas litorâneas.",
        {"A": "A colônia era proibida de ter manufaturas em larga escala; a agricultura de exportação continuou dominante.",
         "B": "A pecuária se expandiu pelo interior justamente como atividade complementar ao açúcar.",
         "C": "Os portos coloniais se movimentaram mais com a exportação do açúcar, não menos.",
         "E": "Os textos não falam de poluição de rios, e muito menos causada pelos indígenas."},
        "\"Monocultura imposta sobre o bioma\" → pense no que foi **retirado** para dar lugar à plantação.",
        [rec("hpm62", "correta", "Hplusmed"), rec("post_img", "enunciado", "Frans Post, 1660 (domínio público, Wikimedia Commons)"), rec("mata_atlantica", "dica")],
        [cl(HIS, HISC, "Brasil Colônia", "Economia açucareira em Pernambuco e a pintura de Frans Post"),
         cl(GEO, AMB, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Desmatamento da Mata Atlântica litorânea pela monocultura canavieira")],
        "**Objetivo:** relacionar a monocultura colonial à degradação ambiental, usando fonte iconográfica.\n\n**O que facilita:** o texto II fala em \"imposição da monocultura sobre o bioma\".\n\n**O que dificulta:** a pintura, sozinha, parece apenas uma paisagem agradável; é preciso lê-la com o texto II.\n\n**Dados do INEP:** habilidade H28; nível mediano.",
        "Projete a pintura e peça que os alunos identifiquem o que é natural e o que é construído. Depois compare com mapas atuais de remanescentes da Mata Atlântica no Nordeste.",
        "A Mata Atlântica é hoje um dos biomas mais devastados do Brasil; o desmatamento começou no período colonial, com o pau-brasil e a cana-de-açúcar.",
        recp("post_img", "mata_atlantica"),
        (HPM.format(n=62), HPM_IDX, INEP)),
    "63": mc(
        "O historiador Steven Runciman diz que os cruzados, ao voltarem do Oriente, provavelmente **exageravam** as dificuldades da viagem, o esplendor da terra conquistada e os milagres. Mas todos insistiam que era preciso mandar **guerreiros e colonos** para o Oriente e falavam das **riquezas e terras** à espera de aventureiros. E pediam uma nova Cruzada, com as bênçãos da Igreja.\n\nA pergunta: qual foi uma das consequências da chegada dessas notícias ao Ocidente?",
        "As notícias funcionavam como propaganda: terras, riquezas, missão religiosa. Isso estimulou **novas levas** de guerreiros, colonos, peregrinos e mercadores a partir para o Oriente. A consequência direta foi o **aumento da circulação de pessoas**. Resposta **D**.",
        {"A": "As ordens mendicantes (franciscanos, dominicanos) surgiram no século XIII e cresceram; não entraram em decadência por causa das Cruzadas.",
         "B": "Trocas comerciais já existiam antes das Cruzadas; elas se intensificaram, mas não \"surgiram\" aí.",
         "C": "O enfraquecimento do feudalismo é um processo longo e com várias causas; não é a consequência imediata das notícias descritas.",
         "E": "As notícias reforçavam o entusiasmo religioso, com as bênçãos da Igreja, e não a desestruturação religiosa."},
        "Pergunte o que as notícias **pediam** (\"guerreiros e colonos\"). A consequência imediata é a resposta a esse pedido.",
        [rec("memo63", "correta", "Memorize Vestibular"), rec("cruzadas", "dica"), rec("mediterraneo", "B")],
        [cl(HIS, HISC, "Idade Média", "Cruzadas: propaganda, colonização e deslocamento de pessoas"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Relatos exagerados de cruzados como fonte histórica")],
        "**Objetivo:** identificar a consequência imediata de um processo histórico descrito em texto historiográfico.\n\n**O que facilita:** o texto menciona a necessidade de guerreiros e colonos.\n\n**O que dificulta:** B e C são \"consequências das Cruzadas\" muito citadas em livros didáticos; quem responde pela memória, sem ler o texto, cai nelas.\n\n**Dados do INEP:** habilidade H1; nível difícil.",
        "Peça que os alunos escrevam um \"cartaz de recrutamento\" para uma nova Cruzada usando os argumentos do texto (riquezas, terras, milagres). Depois discutam como a propaganda move pessoas, ontem e hoje.",
        "Propagandas de oportunidades em terras distantes moveram migrações em várias épocas, das Cruzadas à corrida do ouro e às migrações atuais.",
        recp("cruzadas", "mediterraneo"),
        (MEMO.format(n=63), INEP)),
    "64": mc(
        "O texto, de um estudo do Sebrae, descreve **Toritama (PE)**, a \"cidade do jeans\": milhares de pequenos negócios, muitos familiares, funcionando dentro das casas; quase toda a população trabalha direta ou indiretamente para as confecções. Com o **Parque das Feiras** (2001), o polo atraiu compradores de todo o país.\n\nA pergunta: que componente marca esse processo de reterritorialização?",
        "Reterritorialização é quando um território ganha **novas funções e novos usos**. Em Toritama, a produção de jeans gera **riqueza** e muda o próprio espaço da cidade: casas viram oficinas, surge um parque de feiras, chegam compradores de fora. Resposta **B**: geração de riqueza e suas interferências espaciais.",
        {"A": "O texto não fala de moda regional ou símbolos; fala de produção e comércio.",
         "C": "Não há menção a mudanças nos tecidos ou ao artesanato.",
         "D": "O modelo descrito é de pequenas oficinas familiares, o contrário de automação em grande escala.",
         "E": "A informalidade não foi interrompida: o texto descreve produção em espaços domésticos e empresas familiares."},
        "Território = espaço + relações de poder e uso. **Reterritorializar** é dar novos usos a esse espaço. Procure o que mudou no uso da cidade.",
        [rec("hpm64", "correta", "Hplusmed"), rec("economia_pe", "enunciado"), rec("carnaval_doc", "dica")],
        [cl(GEO, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Polo de confecções de Toritama e reorganização do espaço"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Reterritorialização produtiva no Agreste pernambucano")],
        "**Objetivo:** aplicar o conceito de território à transformação econômica de uma cidade.\n\n**O que facilita:** a descrição das casas que viram oficinas e do Parque das Feiras.\n\n**O que dificulta:** o termo \"reterritorialização\" pode assustar; D e E atraem quem não lê com atenção o modelo de produção descrito.\n\n**Dados do INEP:** habilidade H17; nível difícil.",
        "Exiba trechos do documentário Estou me guardando para quando o carnaval chegar (2019), sobre Toritama. Discuta o lado da renda e o lado das longas jornadas e da informalidade.",
        "O polo de confecções do Agreste pernambucano (Caruaru, Santa Cruz do Capibaribe e Toritama) é um dos maiores do país e é exemplo de desenvolvimento econômico baseado em pequenos negócios.",
        recp("economia_pe", "carnaval_doc"),
        (HPM.format(n=64), HPM_IDX, INEP)),
    "65": mc(
        "O gráfico, de uma reportagem da BBC, compara o **crescimento relativo da expectativa de vida** entre 1960 e 2020 nas dez maiores economias do mundo. O título destaca: **Brasil, China e Índia** tiveram os maiores saltos.\n\nA pergunta: que fator explica esse desempenho dos países emergentes?",
        "A expectativa de vida sobe quando melhoram **saneamento, vacinação, acesso à saúde, alimentação, educação e renda**. Esses países partiam de níveis baixos em 1960 e tiveram grandes avanços nessas áreas, ou seja, **melhoria do desenvolvimento humano**. Resposta **C**.\n\nPaíses ricos cresceram menos em termos relativos porque já tinham expectativa de vida alta em 1960.",
        {"A": "Cultura nacional não explica quanto tempo as pessoas vivem.",
         "B": "Migração muda o tamanho da população, não a expectativa de vida de quem nasce no país.",
         "D": "Fronteiras não têm relação com longevidade.",
         "E": "Os padrões familiares mudaram muito nesses países (menos filhos), não se mantiveram; e isso não explica sozinho a longevidade."},
        "Expectativa de vida é um dos três pilares do **IDH** (com educação e renda). Ganhos grandes indicam melhoria de condições de vida.",
        [rec("esperanca_vida", "correta"), rec("idh", "dica"), rec("demografia_br", "analise"), rec("hpm_idx", "enunciado", "Hplusmed")],
        [cl(GEO, GEOC, "População e demografia", "Aumento da expectativa de vida em países emergentes (1960-2020)"),
         cl(SOC, SOCC, "Desigualdade e estratificação social", "Desenvolvimento humano e condições de vida")],
        "**Objetivo:** interpretar um gráfico demográfico e relacioná-lo ao desenvolvimento humano.\n\n**O que facilita:** os distratores são claramente desconectados de longevidade.\n\n**O que dificulta:** ler \"crescimento relativo\" (e não valor absoluto) no gráfico.\n\n**Dados do INEP:** habilidade H6; nível fácil. Não foram encontradas resoluções comentadas desta questão; o gabarito C aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Peça que os alunos perguntem a avós ou idosos da família quantos irmãos tiveram, quantos sobreviveram à infância e que vacinas existiam. Compare com hoje e ligue às mudanças na expectativa de vida.",
        "Segundo o IBGE, a expectativa de vida no Brasil voltou a subir depois da queda causada pela pandemia de covid-19, mas ainda há grandes diferenças entre estados e entre homens e mulheres.",
        recp("esperanca_vida", "idh"),
        (HPM_IDX, INEP)),
}

salvar(PROVA, F)

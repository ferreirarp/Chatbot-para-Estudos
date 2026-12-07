#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 86 a 90."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_reaplicacao_D1_CD1"
FIL, GEO, HIS = "Filosofia", "Geografia", "História"
FILC = "Filosofia: períodos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2023-ppl/dia-1-questao-{n}"
NG = "https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-0{n}"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2023_PV_reaplicacao_PPL_D1_CD1.pdf"

for n in range(86, 91):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2023 PPL)", MEM.format(n=n), "comentario")
for n in (87, 89):
    novo(f"ng{n}", f"Questão {n} do ENEM 2023 PPL, com resolução (No Gabarito)", NG.format(n=n), "comentario")
novo("teotonio", "Teotônio Vilela (inclui a canção Menestrel das Alagoas e as Diretas Já)", "https://pt.wikipedia.org/wiki/Teot%C3%B4nio_Vilela", "wikipedia")
novo("estado_novo", "Estado Novo (Brasil)", "https://pt.wikipedia.org/wiki/Ditadura_Vargas", "wikipedia")
novo("dip", "Departamento de Imprensa e Propaganda (DIP)", "https://pt.wikipedia.org/wiki/Departamento_de_Imprensa_e_Propaganda", "wikipedia")
novo("ad_hominem", "Argumentum ad hominem", "https://pt.wikipedia.org/wiki/Argumentum_ad_hominem", "wikipedia")
novo("falacias", "Lista de falácias", "https://pt.wikipedia.org/wiki/Lista_de_fal%C3%A1cias", "wikipedia")
novo("tradicao_oral", "Tradição oral (inclui os griôs da África Ocidental)", "https://pt.wikipedia.org/wiki/Tradi%C3%A7%C3%A3o_oral", "wikipedia")
novo("sundiata", "Épico de Sundiata", "https://pt.wikipedia.org/wiki/%C3%89pico_de_Sundiata", "wikipedia")
novo("micro_historia", "Micro-história", "https://pt.wikipedia.org/wiki/Micro-hist%C3%B3ria", "wikipedia")
novo("historia_baixo", "História vista de baixo", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_vista_de_baixo", "wikipedia")
novo("rel_br_china", "Relações entre Brasil e China", "https://pt.wikipedia.org/wiki/Rela%C3%A7%C3%B5es_entre_Brasil_e_China", "wikipedia")
novo("armadilha_divida", "Diplomacia da armadilha da dívida (debate sobre os empréstimos chineses)", "https://pt.wikipedia.org/wiki/Diplomacia_da_armadilha_da_d%C3%ADvida", "wikipedia")

F = {
    "86": mc(
        "Dois trechos de canções.\n\n**Texto I:** \"Aquarela do Brasil\", de Ary Barroso (**1939**): \"Brasil! / Meu Brasil brasileiro / Meu mulato inzoneiro / Vou cantar-te nos meus versos\"... um elogio entusiasmado ao país.\n\n**Texto II:** \"Menestrel das Alagoas\", de Milton Nascimento e Fernando Brant (gravação de **1983**): \"Quem é esse [...] / De quem é essa ira santa / Essa saúde civil [...] / Quem é esse meu poeta / Que ninguém pode calar?\".\n\nA pergunta: essas canções ficaram emblemáticas de quais fatos históricos, respectivamente?",
        "**Texto I:** de 1939, em pleno **Estado Novo**, é o maior exemplo do **samba-exaltação**, que celebrava o Brasil com orgulho e combinava com a propaganda nacionalista de Vargas: a \"euforia\" da **Era Vargas**.\n\n**Texto II:** homenageia o senador Teotônio Vilela, que percorreu o país defendendo a redemocratização (\"poeta que ninguém pode calar\"). A canção virou um dos hinos da campanha das **Diretas Já** (1983-1984).\n\nResposta **C**.",
        {"A": "Os anos JK (1956-1961) são posteriores a \"Aquarela do Brasil\" (1939); e \"Menestrel das Alagoas\" (1983) é anterior à Nova República (1985).",
         "B": "O \"milagre econômico\" é de 1968-1973, muito depois de 1939; e o confisco da poupança é de 1990, depois da canção de 1983.",
         "D": "O alinhamento na Guerra Fria começa depois de 1945; e a canção de 1983 trata da luta política pela redemocratização, não de reformas econômicas.",
         "E": "A política dos governadores é da Primeira República (antes de 1930); e a luta armada contra o regime militar foi no fim dos anos 1960 e início dos 1970, antes de 1983."},
        "Use as **datas** que o enunciado dá (1939 e 1983) para eliminar alternativas cujos fatos são anteriores ou posteriores às canções.",
        [rec("mem86", "correta", "Memorize Vestibular"), rec("teotonio", "correta"), rec("dip", "analise")],
        [cl(HIS, HISC, "Era Vargas", "Aquarela do Brasil e o samba-exaltação no Estado Novo"),
         cl(HIS, HISC, "Ditadura militar (1964-1985)", "Menestrel das Alagoas e a campanha das Diretas Já")],
        "**Objetivo:** relacionar canções populares aos contextos históricos de que se tornaram símbolos.\n\n**O que facilita:** as datas no enunciado permitem eliminar alternativas pela cronologia.\n\n**O que dificulta:** é preciso saber quem foi o \"Menestrel das Alagoas\" (Teotônio Vilela); sem isso, o Texto II fica vago, e E (\"luta armada\") pode atrair pela ideia de resistência.\n\n**Dados do INEP:** habilidade H4 (comparar pontos de vista expressos em diferentes fontes sobre determinado aspecto da cultura); dificuldade mediana (cerca de 594 pontos). Segundo dados divulgados pela Memorize, cerca de 46% acertaram.",
        "Toque as duas canções e peça que os alunos montem uma linha do tempo de 1930 a 1985 marcando quando cada uma foi gravada. Depois, discutam como a música popular acompanhou momentos de propaganda oficial e de oposição política.",
        "A emenda Dante de Oliveira, que restabeleceria as eleições diretas para presidente, foi rejeitada pela Câmara em 1984, apesar da campanha das Diretas Já. O voto direto para presidente só voltou em 1989.",
        recp("teotonio", "estado_novo", "dip", "mem86"),
        (MEM.format(n=86), INEP)),
    "87": mc(
        "Frase de um texto sobre falácias nas eleições: **\"As propostas dele não devem ser levadas a sério, pois foi visto bêbado num restaurante.\"**\n\nA pergunta: por que essa afirmação, que pode convencer eleitores, é uma falácia?",
        "A frase não discute **as propostas**; ela desqualifica **a pessoa** (foi visto bêbado). Ter bebido num restaurante não torna as propostas certas ou erradas. É a falácia ***ad hominem***: **ataca a pessoa e desconsidera as suas ideias**. Resposta **B**.",
        {"A": "Circularidade é quando a conclusão já está na premissa (\"é verdade porque é verdade\"); não é o caso.",
         "C": "A frase não aceita a conclusão do adversário; ela o desqualifica.",
         "D": "Apelo à maioria (\"todo mundo acha\") não aparece na frase.",
         "E": "Apelo à autoridade seria usar a opinião de alguém importante como prova; a frase faz o contrário, ataca a reputação de alguém."},
        "Pergunte: a frase fala **do que a pessoa propõe** ou **de quem a pessoa é**? Se fala só da pessoa, é *ad hominem*.",
        [rec("ng87", "correta", "No Gabarito"), rec("mem87", "analise", "Memorize Vestibular"), rec("ad_hominem", "dica")],
        [cl(FIL, FILC, "Lógica e argumentação", "Falácia ad hominem em contexto eleitoral")],
        "**Objetivo:** identificar uma falácia em discurso político.\n\n**O que facilita:** o exemplo é clássico.\n\n**O que dificulta:** os nomes técnicos das outras falácias (circularidade, apelo à maioria, à autoridade) podem confundir quem não os conhece.\n\n**Dados do INEP:** habilidade H1 (interpretar historicamente e/ou geograficamente fontes documentais acerca de aspectos da cultura); facílima (cerca de 524 pontos). Segundo dados divulgados pela Memorize, cerca de 70% acertaram.",
        "Distribua trechos de debates eleitorais e peça que os alunos identifiquem falácias (*ad hominem*, espantalho, apelo à emoção, falsa dicotomia). Depois, reescrevam os trechos com argumentos sobre as propostas.",
        "Ataques pessoais e desinformação são comuns em campanhas eleitorais; a Justiça Eleitoral e agências de checagem fazem campanhas para que os eleitores avaliem propostas, e não apenas a reputação dos candidatos.",
        recp("ad_hominem", "falacias", "mem87"),
        (NG.format(n=87), MEM.format(n=87), INEP)),
    "88": mc(
        "Texto de historiador sobre as **antigas civilizações africanas**. Com o avanço das pesquisas, **muitos mitos caíram**: há documentação e vestígios arqueológicos variados, além da **importância da oralidade** na recuperação da memória dos reinos, das linhagens e dos fundadores. Aquelas foram **sociedades eminentemente orais**.\n\nA pergunta: o texto reforça a importância de quê para conhecer a história africana?",
        "O texto destaca que as sociedades africanas eram **orais** e que a **oralidade** é central para recuperar sua memória (reinos, linhagens, fundadores). Ou seja, **registros da comunicação verbal**: narrativas, genealogias e cantos transmitidos de geração em geração, como os dos griôs. Resposta **C**.",
        {"A": "Doutrinas bíblicas não são fontes da história africana citadas no texto.",
         "B": "Os relatos de viajantes europeus foram muito usados no passado, mas o texto valoriza as fontes **produzidas pelos próprios africanos**, sobretudo as orais.",
         "D": "Narrativas de missionários também são fontes externas, com o olhar europeu.",
         "E": "Manuscritos de povos muçulmanos existem e são fontes importantes para parte da África, mas o texto destaca a **oralidade**."},
        "O texto repete \"oralidade\" e \"sociedades orais\". Procure a alternativa que traduz isso: **comunicação verbal** (falada).",
        [rec("mem88", "correta", "Memorize Vestibular"), rec("tradicao_oral", "correta"), rec("sundiata", "dica")],
        [cl(HIS, DIV, "História cultural dos povos africanos", "Oralidade como fonte para a história da África"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Fontes orais e o fim dos mitos sobre a África sem história")],
        "**Objetivo:** reconhecer a importância das fontes orais na produção da memória histórica.\n\n**O que facilita:** a palavra \"oralidade\" aparece no texto.\n\n**O que dificulta:** \"comunicação verbal\" pode ser confundida com escrita por quem não sabe que \"verbal\" inclui a fala; E cita fontes reais e conhecidas.\n\n**Dados do INEP:** habilidade H2 (analisar a produção da memória pelas sociedades humanas); fácil (cerca de 533 pontos). Segundo dados divulgados pela Memorize, cerca de 63% acertaram.",
        "Apresente o *Épico de Sundiata*, transmitido por griôs do antigo Mali. Depois, peça que os alunos registrem uma história da família contada por um parente mais velho e discutam: como a memória oral se transforma ao ser recontada?",
        "A Lei 10.639/2003 tornou obrigatório o ensino de história e cultura afro-brasileira e africana nas escolas, o que ampliou o uso de fontes orais e de estudos africanos na educação básica.",
        recp("tradicao_oral", "sundiata", "mem88"),
        (MEM.format(n=88), INEP)),
    "89": mc(
        "**Texto I:** versos de Kaê Guajajara, artista indígena: \"Num apagamento histórico / Me perguntam como eu cheguei aqui / **A verdade é que eu sempre estive** / O lugar onde vivo **me apaga** e me incrimina / Me cala e me torna **invisível**\".\n\n**Texto II:** texto acadêmico: a historiografia ocidental estudou a colonização da América **apenas do ponto de vista dos europeus**, com base em documentos escritos e crônicas de viagem. A visão baseada na **oralidade**, em línguas desconhecidas pelo europeu, não foi incorporada, e os indígenas foram tratados como **\"povos sem história\"**.\n\nA pergunta: que crítica os dois textos fazem à historiografia ocidental?",
        "Os dois denunciam que a história foi contada **só pelo olhar europeu**, que apagou os indígenas (\"me torna invisível\", \"povos sem história\"). Julgar e narrar outros povos a partir dos valores da própria cultura, considerada superior, é **etnocentrismo**. Resposta **B**.",
        {"A": "Os textos não criticam a ciência em geral; criticam **quem** contou a história e **de que ponto de vista**.",
         "C": "Conceitos socialistas não aparecem.",
         "D": "O Texto II critica o uso exclusivo de documentos escritos europeus, o que lembra a historiografia de tipo positivista; mas o Texto I não fala de arquivos. O que os **dois** têm em comum é a crítica ao olhar europeu que apagou os indígenas.",
         "E": "A religião cristã não é o foco da crítica."},
        "Em questões com **dois textos**, a resposta tem que valer para **ambos**. O ponto comum aqui é o **apagamento** do indígena pelo olhar europeu.",
        [rec("ng89", "correta", "No Gabarito"), rec("mem89", "analise", "Memorize Vestibular"), rec("historia_baixo", "dica")],
        [cl(HIS, HISC, "Historiografia e fontes históricas", "Crítica ao etnocentrismo na historiografia da colonização"),
         cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Apagamento indígena em canção de Kaê Guajajara")],
        "**Objetivo:** analisar como a memória e a historiografia foram produzidas a partir de um único ponto de vista.\n\n**O que facilita:** os dois textos falam claramente de apagamento.\n\n**O que dificulta:** D é uma leitura possível do Texto II sozinho; exige verificar se a ideia vale também para o Texto I.\n\n**Dados do INEP:** habilidade H2 (analisar a produção da memória pelas sociedades humanas); facílima (cerca de 524 pontos). Segundo dados divulgados pela Memorize e pelo No Gabarito, cerca de 56% acertaram.",
        "Compare a Carta de Caminha com relatos indígenas contemporâneos sobre a chegada dos europeus (como os de Ailton Krenak ou Daniel Munduruku). Peça que os alunos listem o que cada lado vê e o que cada um ignora.",
        "Em 2023 foi criado o Ministério dos Povos Indígenas, e cresce a presença de autores, artistas e pesquisadores indígenas contando a própria história em livros, músicas e universidades.",
        recp("micro_historia", "historia_baixo", "mem89"),
        (NG.format(n=89), MEM.format(n=89), INEP)),
    "90": mc(
        "Reportagem \"A luta da Águia contra o Dragão na América Latina\". Depois da crise de 2008, bancos estatais **chineses** ofereceram **crédito** a países latino-americanos com dificuldade de conseguir empréstimos (Venezuela, Argentina, Equador). Mais flexível que os EUA, a China aceitou ser **paga em commodities**, o que garantiu a ela recursos naturais para atender a sua classe média em crescimento.\n\nA pergunta: para os países latino-americanos, o que essa estratégia resultou?",
        "Pagando empréstimos com petróleo, minérios e alimentos, esses países passaram a **vender mais para a China** e a depender dela como cliente e credora, em vez de se voltarem principalmente aos EUA. A estratégia resultou no **redirecionamento do comércio externo**. Resposta **E**.",
        {"A": "O texto trata de crédito e comércio, não de cooperação militar.",
         "B": "Não houve aumento de tarifas; ao contrário, o comércio com a China cresceu.",
         "C": "Exportar commodities não reduz a dependência tecnológica; pode até reforçar o papel de fornecedor de matérias-primas.",
         "D": "O texto não fala de leis ambientais."},
        "Siga o dinheiro: **crédito chinês → pagamento em commodities → mais exportações para a China**. O que mudou foi o **destino** do comércio.",
        [rec("mem90", "correta", "Memorize Vestibular"), rec("rel_br_china", "analise"), rec("armadilha_divida", "C")],
        [cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Crédito chinês pago em commodities na América Latina"),
         cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Disputa entre EUA e China por influência na América Latina")],
        "**Objetivo:** identificar os significados das relações de poder entre nações (EUA × China) na América Latina.\n\n**O que facilita:** o texto descreve claramente o mecanismo de pagamento em commodities.\n\n**O que dificulta:** C pode atrair quem associa a China a tecnologia.\n\n**Dados do INEP:** habilidade H7 (identificar os significados histórico-geográficos das relações de poder entre as nações); fácil (cerca de 527 pontos). Segundo dados divulgados pela Memorize, cerca de 62% acertaram.",
        "Peça que os alunos pesquisem os principais destinos das exportações do Brasil em 2000 e no ano mais recente disponível e montem um gráfico. Discutam: o que significa depender de exportar matérias-primas para um único grande parceiro?",
        "A China é o maior parceiro comercial do Brasil desde 2009, e as exportações brasileiras para lá são dominadas por soja, minério de ferro e carnes. Os empréstimos chineses a países em desenvolvimento são objeto de debate internacional.",
        recp("rel_br_china", "armadilha_divida", "mem90"),
        (MEM.format(n=90), INEP)),
}

salvar(PROVA, F)

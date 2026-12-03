#!/usr/bin/env python3
"""ENEM 2025, reaplicação (2ª aplicação/PPL), 1º dia (caderno 1, azul): fichas das questões 51 a 60."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D1_CD1"
SOC, HIS, FIL, GEO = "Sociologia", "História", "Filosofia", "Geografia"
FORM = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
HP = "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-{n}/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-ppl/dia-1-questao-{n}"

for n in range(51, 61):
    novo(f"hp{n}", f"Resolução comentada da questão {n} (2ª aplicação)", HP.format(n=n), "comentario")
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2025 PPL)", MEM.format(n=n), "comentario")
novo("guarana", "Guaraná", "https://pt.wikipedia.org/wiki/Guaran%C3%A1", "wikipedia")
novo("guaranazeiro", "Guaranazeiro (produção em Maués e na Bahia)", "https://pt.wikipedia.org/wiki/Guaranazeiro", "wikipedia")
novo("vigiar", "Vigiar e Punir (Michel Foucault)", "https://pt.wikipedia.org/wiki/Vigiar_e_Punir", "wikipedia")
novo("poder_disc", "Poder disciplinar", "https://pt.wikipedia.org/wiki/Poder_disciplinar", "wikipedia")
novo("panoptico", "Pan-óptico", "https://pt.wikipedia.org/wiki/Pan-%C3%B3ptico", "wikipedia")
novo("mov_social", "Movimento social", "https://pt.wikipedia.org/wiki/Movimentos_sociais", "wikipedia")
novo("novo_mov", "Novo movimento social", "https://pt.wikipedia.org/wiki/Novo_movimento_social", "wikipedia")
novo("imprensa_br", "Imprensa no Brasil", "https://pt.wikipedia.org/wiki/Imprensa_no_Brasil", "wikipedia")
novo("arrocho", "Arrocho salarial", "https://pt.wikipedia.org/wiki/Arrocho_salarial", "wikipedia")
novo("milagre", "Milagre econômico brasileiro", "https://pt.wikipedia.org/wiki/Milagre_econ%C3%B4mico_brasileiro", "wikipedia")
novo("fome", "Fome (inclui as dimensões da segurança alimentar)", "https://pt.wikipedia.org/wiki/Fome", "wikipedia")
novo("inseg_alim", "Insegurança alimentar", "https://pt.wikipedia.org/wiki/Inseguran%C3%A7a_alimentar", "wikipedia")
novo("clt", "Consolidação das Leis do Trabalho (CLT)", "https://pt.wikipedia.org/wiki/Consolida%C3%A7%C3%A3o_das_Leis_do_Trabalho", "wikipedia")
novo("era_vargas", "Era Vargas", "https://pt.wikipedia.org/wiki/Governo_Vargas", "wikipedia")
novo("patagonia", "Patagônia argentina", "https://pt.wikipedia.org/wiki/Patag%C3%B4nia_argentina", "wikipedia")
novo("congada", "Congada", "https://pt.wikipedia.org/wiki/Congada", "wikipedia")
novo("durban", "Conferência de Durban (2001)", "https://pt.wikipedia.org/wiki/Confer%C3%AAncia_de_Durban", "wikipedia")
novo("cotas", "Cotas raciais no Brasil", "https://pt.wikipedia.org/wiki/Sistema_de_cotas", "wikipedia")


def ft(n):
    return (HP.format(n=n), MEM.format(n=n))


F = {
    "51": mc(
        "Texto de um pesquisador da Embrapa sobre o **guaraná**. Ele espera que as novas regras mundiais sobre o uso de recursos genéticos garantam que o guaranazeiro **permaneça só no Brasil**. Lembra que o refrigerante de guaraná existe desde 1907 e que a bebida pode virar universal, como o café e o chocolate. E deseja que o nome **Amazônia** vire também um produto associado, passando ideia de pureza e força da natureza.\n\nA pergunta: qual é o objetivo da preocupação apresentada?",
        "O autor quer que o guaraná **não seja levado para outros países** e que sua imagem fique ligada à Amazônia. Assim, se a bebida ganhar o mundo, quem lucra são os **produtores e a economia da região**, e não outros países que passem a plantar a espécie. O objetivo é **proteger a economia regional**. Resposta **C**.",
        {"A": "O texto não fala em divulgar conhecimento científico; fala em manter a planta no Brasil.",
         "B": "A pecuária não aparece no texto.",
         "D": "A borracha não é mencionada. (Ela é, porém, um bom exemplo histórico do medo do autor: sementes de seringueira levadas da Amazônia permitiram a produção na Ásia, o que derrubou a economia amazônica da borracha.)",
         "E": "O autor quer **ampliar** o consumo, tornando o guaraná universal, e não apenas manter o mercado atual."},
        "Quando um texto fala em garantir que um recurso fique **só** num lugar, pense em **proteção econômica** contra a perda de exclusividade (biopirataria).",
        [rec("guarana", "correta"), rec("guaranazeiro", "enunciado"), rec("mem51", "analise", "Memorize Vestibular"), rec("hp51", "E", "Hplus Medicina")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Guaraná, recursos genéticos e proteção da economia amazônica"),
         cl(GEO, "Os domínios naturais e a relação do ser humano com o ambiente", "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Biopirataria e exclusividade de recursos da biodiversidade")],
        "**Objetivo:** reconhecer o interesse econômico regional por trás da proteção de um recurso genético.\n\n**O que facilita:** a frase sobre a permanência do guaranazeiro \"apenas no Brasil\".\n\n**O que dificulta:** E parece próxima, porque o texto fala de mercado; a diferença é que o autor quer expandi-lo.\n\n**Dados do INEP:** habilidade H27 (analisar de maneira crítica as interações da sociedade com o meio físico, levando em consideração aspectos históricos e/ou geográficos); fácil (cerca de 549 pontos).",
        "Conte o caso da borracha: em 1876, sementes de seringueira foram levadas para a Inglaterra e depois para a Ásia, cujas plantações superaram a produção amazônica. Peça que os alunos pesquisem outros produtos da biodiversidade brasileira com risco de biopirataria (cupuaçu, açaí, jambu).",
        "O Brasil tem uma lei de acesso ao patrimônio genético (Lei 13.123/2015) que exige repartição de benefícios com comunidades tradicionais. Indicações geográficas (selos de origem) são outro instrumento para proteger produtos regionais.",
        recp("guarana", "guaranazeiro"),
        ft(51)),
    "52": mc(
        "Trecho de *Vigiar e punir*, de Michel Foucault. Mesmo quando as instituições não usam castigos violentos, e sim métodos \"suaves\" de trancar ou corrigir, **é sempre do corpo que se trata**: das suas forças, da sua **utilidade e docilidade**, da sua **repartição** e da sua **submissão**.\n\nA pergunta: como se caracteriza essa forma de exercício de poder?",
        "Foucault chama de **poder disciplinar** o poder que atua sobre os corpos não pela violência, mas pelo **controle minucioso**: distribuir as pessoas no espaço (filas, celas, carteiras), controlar o tempo (horários, rotinas), vigiar sempre. Esse poder não fica concentrado num rei ou num castigo exemplar; ele se **espalha** pelas instituições (escola, quartel, fábrica, prisão) e pelo dia a dia, no espaço e no tempo. Resposta **C**.",
        {"A": "Poder ideológico age sobre as **ideias** e a consciência. O texto insiste que o alvo é o **corpo**.",
         "B": "Não há referência a mídia nem a manipulação de sentimentos.",
         "D": "O texto fala justamente de métodos \"suaves\", sem castigos violentos. A disciplina não depende da coerção aberta.",
         "E": "Dominação carismática é um conceito de Max Weber, baseado no fascínio por um líder. Não tem relação com o texto."},
        "Foucault + **corpo** + **docilidade** + **utilidade** = **poder disciplinar**. Guarde também as instituições disciplinares: escola, prisão, quartel, hospital, fábrica.",
        [rec("poder_disc", "correta"), rec("vigiar", "enunciado"), rec("panoptico", "dica"), rec("mem52", "analise", "Memorize Vestibular"), rec("hp52", "D", "Hplus Medicina")],
        [cl(FIL, "Filosofia: períodos e temas (complemento)", "Filosofia contemporânea", "Foucault: poder disciplinar e corpos dóceis"),
         cl(FIL, "Filosofia: períodos e temas (complemento)", "Filosofia política", "Microfísica do poder: controle do espaço e do tempo")],
        "**Objetivo:** reconhecer o conceito foucaultiano de poder disciplinar.\n\n**O que facilita:** conhecer as palavras-chave de Foucault (corpo, docilidade, utilidade).\n\n**O que dificulta:** muito. A alternativa correta usa uma formulação pouco comum (\"diluição espaço-temporal\") para dizer que o poder disciplinar se distribui pelo espaço e pelo tempo, de forma difusa. Quem não conhece o conceito tende a marcar D (autoritário), pela ideia de \"trancar\" e \"submissão\". Foi a questão mais difícil da prova.\n\n**Dados do INEP:** habilidade H24 (relacionar cidadania e democracia na organização das sociedades); faixa \"Impossível\" (cerca de 812 pontos), a mais alta desta prova.",
        "Peça que os alunos observem a escola com \"olhos de Foucault\": onde estão a fila, o sinal, a chamada, a prova, a carteira enfileirada, a câmera? Que comportamentos essas técnicas produzem? Compare com o projeto do pan-óptico de Bentham.",
        "Câmeras, catracas e monitoramento digital em escolas e empresas renovaram o debate sobre vigilância. Alguns autores falam em \"pan-óptico digital\" para descrever o controle por dados e algoritmos.",
        recp("poder_disc", "vigiar", "panoptico"),
        ft(52)),
    "53": mc(
        "Texto da socióloga Ilse Scherer-Warren sobre a sociedade civil no novo milênio: ela se organiza em **redes** de organizações e de movimentos, com parcerias entre o público, o privado e o Estado. Essas redes **atravessam fronteiras**: territoriais (ligam o local ao global), temporais (lutam por direitos de várias gerações) e sociais (respeitam o **pluralismo** e as diferenças e aprofundam a democracia).\n\nA pergunta: o que essas novas formas de organização buscam?",
        "A ideia central é **rede**: ligar movimentos, organizações e lutas diferentes, em vários níveis (local, nacional, transnacional), respeitando as diferenças. O objetivo é **articular as demandas coletivas**, somando forças. Resposta **E**.",
        {"A": "O texto fala em indivisibilidade dos direitos, o contrário de fragmentar conquistas.",
         "B": "As redes **transpõem** fronteiras; não as demarcam.",
         "C": "O texto defende o **pluralismo** e o respeito às diferenças, não a homogeneidade.",
         "D": "O texto fala em respeitar **diferenças**, não em integrar **desigualdades**; são conceitos diferentes."},
        "Diferença ≠ desigualdade: diferença é diversidade (cultura, religião, identidade); desigualdade é hierarquia (renda, poder). O ENEM gosta de trocar uma pela outra.",
        [rec("mov_social", "correta"), rec("novo_mov", "dica"), rec("mem53", "analise", "Memorize Vestibular"), rec("hp53", "D", "Hplus Medicina")],
        [cl(SOC, SOCC, "Movimentos sociais", "Redes de movimentos sociais e articulação de demandas"),
         cl(SOC, FORM, "A luta pela conquista de direitos pelos cidadãos", "Sociedade civil organizada e participação cidadã")],
        "**Objetivo:** identificar o objetivo das redes de movimentos sociais.\n\n**O que facilita:** a palavra \"redes\" se repete e aponta para articulação.\n\n**O que dificulta:** o texto é denso e longo, com vocabulário acadêmico. D mistura termos do texto de forma enganosa.\n\n**Dados do INEP:** habilidade H25 (identificar estratégias que promovam formas de inclusão social); dificuldade mediana (cerca de 608 pontos).",
        "Peça que os alunos escolham uma causa (clima, moradia, direitos das mulheres) e mapeiem as organizações locais, nacionais e internacionais que atuam nela e como se conectam. Desenhe a rede no quadro.",
        "Movimentos climáticos de jovens, que articulam protestos locais em dezenas de países pelas redes sociais, são um exemplo atual do que o texto descreve. Na COP30, em Belém (2025), redes de movimentos indígenas e sociais tiveram grande presença.",
        recp("mov_social", "novo_mov"),
        ft(53)),
    "54": mc(
        "Trecho de Machado de Assis, de 1859, sobre o **jornal**: \"a verdadeira forma de república do pensamento\", uma \"locomotiva intelectual\" rumo a mundos desconhecidos, uma literatura \"universal, altamente **democrática**\", publicada todos os dias com \"a frescura das ideias e o fogo das convicções\".\n\nA pergunta: que função social Machado atribuía ao jornal?",
        "Para Machado, o jornal é uma \"república do pensamento\": um espaço **aberto**, em que as ideias circulam todos os dias, chegam a muita gente e se confrontam (\"fogo das convicções\"). Isso estimula as pessoas a **pensar e debater**. A função é **fomentar a reflexão crítica**. Resposta **A**.",
        {"B": "\"Fogo das convicções\" indica debate intenso; o texto não fala em diminuir conflitos políticos.",
         "C": "Um espaço \"democrático\" não serve para restringir a oposição.",
         "D": "Machado fala de ideias, não de crescimento econômico.",
         "E": "\"República do pensamento\" sugere **pluralidade**, e não pensamento único."},
        "Atenção às **metáforas**: \"república\" e \"democrática\" remetem a participação e pluralidade de ideias.",
        [rec("imprensa_br", "correta"), rec("mem54", "analise", "Memorize Vestibular"), rec("hp54", "E", "Hplus Medicina")],
        [cl(HIS, HISC, "Brasil Império", "A imprensa no Segundo Reinado como espaço de debate (Machado de Assis, 1859)"),
         cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Função social do jornal")],
        "**Objetivo:** interpretar uma fonte histórica sobre o papel da imprensa.\n\n**O que facilita:** palavras como \"pensamento\", \"democrática\" e \"ideias\".\n\n**O que dificulta:** E (\"unificação do pensamento\") pode atrair quem lê \"literatura comum, universal\" como uniformidade.\n\n**Dados do INEP:** habilidade H21 (identificar o papel dos meios de comunicação na construção da vida social); fácil (cerca de 551 pontos).",
        "Compare a visão otimista de Machado com o debate atual sobre redes sociais: elas são uma \"república do pensamento\" ou bolhas que reforçam opiniões? Organize um debate com argumentos dos dois lados.",
        "A imprensa só passou a existir legalmente no Brasil em 1808, com a chegada da corte portuguesa. Hoje, a discussão sobre desinformação e checagem de fatos retoma a pergunta sobre a função social do jornalismo.",
        recp("imprensa_br"),
        ft(54)),
    "55": mc(
        "Texto do Arquivo Nacional sobre 1968: mesmo com a ditadura e o **AI-5** (perseguições, prisões, cassações), surgiu o **Movimento Intersindical Antiarrocho (MIA)**, frente de sindicalistas de várias tendências **contra as políticas que impunham perdas salariais** aos trabalhadores. O texto diz que o modelo de desenvolvimento \"**dependente e excludente**\" dos militares e das elites precisava que esses movimentos ficassem em silêncio.\n\nA pergunta: o que o movimento criticava?",
        "\"Arrocho\" é a perda do poder de compra dos salários. Enquanto a economia crescia, os salários dos trabalhadores eram contidos, e a renda se concentrava nas mãos de poucos. Ao combater o arrocho, o MIA criticava a **desigualdade na estrutura social** produzida por esse modelo \"excludente\". Resposta **C**.",
        {"A": "O arrocho **reduz** o consumo dos trabalhadores; o movimento não criticava a expansão do consumo.",
         "B": "A população urbana crescia nesse período; não há crítica à sua diminuição.",
         "D": "O período foi de crescimento econômico (o \"milagre\"), não de estagnação.",
         "E": "A dependência da atividade primária não é tema do texto."},
        "\"Antiarrocho\" no nome do movimento já diz o alvo: **perdas salariais**, que aumentam a distância entre ricos e pobres.",
        [rec("arrocho", "correta"), rec("milagre", "dica"), rec("mem55", "analise", "Memorize Vestibular"), rec("hp55", "D", "Hplus Medicina")],
        [cl(HIS, HISC, "Ditadura militar (1964-1985)", "Arrocho salarial e resistência sindical em 1968"),
         cl(HIS, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Modelo de desenvolvimento concentrador de renda")],
        "**Objetivo:** relacionar a luta contra o arrocho salarial à crítica à desigualdade social na ditadura.\n\n**O que facilita:** o nome do movimento e a expressão \"desenvolvimento dependente e excludente\".\n\n**O que dificulta:** quase nada; D pode atrair quem não sabe que o período foi de crescimento.\n\n**Dados do INEP:** habilidade H10; facílima (cerca de 495 pontos).",
        "Mostre a frase atribuída ao ministro Delfim Netto, de \"fazer o bolo crescer para depois dividir\", e discuta com dados: quem ganhou com o \"milagre econômico\"? Ligue com a concentração de renda e o arrocho.",
        "O Brasil continua entre os países mais desiguais do mundo em distribuição de renda. A política de valorização do salário mínimo é um dos temas centrais do debate econômico atual.",
        recp("arrocho", "milagre"),
        ft(55)),
    "56": mc(
        "Trecho do geógrafo Carlos Walter Porto-Gonçalves: **a fome convive com as condições materiais para resolvê-la**. Mesmo com queda de preços, a área plantada cresce; a produção de alimentos se concentra **em menos produtores**; e a fome aumenta. O autor diz que se costuma achar que é problema técnico ou **de distribuição** (de renda ou de alimentos).\n\nA pergunta: o paradoxo resulta de quê?",
        "O paradoxo é: **há comida suficiente, e mesmo assim há fome**. Então a falta não está na produção, e sim em **quem tem acesso** a ela. A concentração da produção e da renda faz com que o alimento não chegue a todos. O problema está na **desorganização dos sistemas de repartição** (distribuição). Resposta **D**.",
        {"A": "A área plantada **cresce**; o texto não fala de degradação das áreas de cultivo.",
         "B": "Hábitos de consumo não são mencionados.",
         "C": "A produção aumenta; não há estagnação da produtividade.",
         "E": "Agroecologia não é citada; o modelo descrito é o de concentração."},
        "Se o texto diz que **sobra produção** e **falta comida**, o problema não é produzir: é **distribuir** (renda, terra, acesso).",
        [rec("fome", "correta"), rec("inseg_alim", "dica"), rec("mem56", "analise", "Memorize Vestibular"), rec("hp56", "C", "Hplus Medicina")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Paradoxo da fome com produção crescente: concentração e distribuição"),
         cl(GEO, "Geografia: conceitos e população (complemento)", "População e demografia", "Fome e segurança alimentar")],
        "**Objetivo:** identificar a causa estrutural da fome num cenário de produção abundante.\n\n**O que facilita:** o próprio texto menciona \"distribuição\".\n\n**O que dificulta:** a palavra \"desorganização\" na alternativa correta pode parecer estranha; C atrai quem associa fome a falta de produção.\n\n**Dados do INEP:** habilidade H18 (analisar diferentes processos de produção ou circulação de riquezas e suas implicações socioespaciais); fácil (cerca de 553 pontos).",
        "Mostre dados da FAO sobre produção mundial de alimentos e número de pessoas com fome. Peça que os alunos expliquem a diferença entre **disponibilidade** e **acesso** a alimentos, as dimensões da segurança alimentar.",
        "O Brasil saiu novamente do Mapa da Fome da ONU em 2025, segundo a FAO. Mesmo assim, a insegurança alimentar ainda atinge milhões de pessoas no país, enquanto a produção agrícola bate recordes.",
        recp("fome", "inseg_alim"),
        ft(56)),
    "57": mc(
        "Trecho de José Murilo de Carvalho (*Cidadania no Brasil*): depois de 1930, os **direitos políticos** avançaram pouco e sofreram recuos (como a ditadura do Estado Novo), mas os **direitos sociais** avançaram muito: o governo deu grande atenção à questão trabalhista, com vasta legislação, até a **CLT** (1943).\n\nA pergunta: o paradoxo político-social apresentado resulta de quê?",
        "O paradoxo: os trabalhadores ganharam **direitos sociais** (férias, salário mínimo, jornada), mas **sem poder político** de verdade (voto, liberdade sindical, oposição). Os direitos vieram \"de cima\", concedidos pelo governo, enquanto a **participação ativa da população** era limitada. Resposta **B**.",
        {"A": "A legislação trabalhista de Vargas atingiu sobretudo os trabalhadores **urbanos**; o campo ficou em grande parte de fora.",
         "C": "O paradoxo não se explica por desunião dos operários, e sim pela forma como o Estado concedeu direitos e controlou a política.",
         "D": "O período foi marcado pelo fortalecimento do Estado, em oposição ao liberalismo.",
         "E": "O anarquismo perdeu força no sindicalismo justamente nesse período, com os sindicatos atrelados ao Estado."},
        "Na Era Vargas, guarde a ideia de **direitos concedidos de cima para baixo**: avanço social com controle político.",
        [rec("clt", "correta"), rec("era_vargas", "dica"), rec("mem57", "analise", "Memorize Vestibular"), rec("hp57", "C", "Hplus Medicina")],
        [cl(HIS, HISC, "Era Vargas", "Direitos sociais sem direitos políticos: CLT e Estado Novo"),
         cl(HIS, FORM, "A luta pela conquista de direitos pelos cidadãos", "Cidadania no Brasil segundo José Murilo de Carvalho")],
        "**Objetivo:** explicar o descompasso entre direitos sociais e políticos na Era Vargas.\n\n**O que facilita:** o texto expõe os dois lados do paradoxo.\n\n**O que dificulta:** a resposta não está no texto; exige saber que o avanço social veio acompanhado de autoritarismo. As alternativas usam termos de história do trabalho (operariado, liberalismo, anarquia) que confundem.\n\n**Dados do INEP:** habilidade H22 (analisar as lutas sociais e conquistas obtidas no que se refere às mudanças nas legislações ou nas políticas públicas); difícil (cerca de 661 pontos).",
        "Apresente a ordem dos direitos segundo T. H. Marshall (civis, políticos, sociais) e a inversão brasileira descrita por José Murilo de Carvalho. Peça que os alunos montem uma tabela com os direitos de cada tipo e quando foram conquistados no Brasil.",
        "A CLT, de 1943, continua em vigor, com muitas mudanças, como a reforma trabalhista de 2017. O debate sobre direitos de trabalhadores de aplicativos retoma a pergunta sobre como a lei acompanha novas formas de trabalho.",
        recp("clt", "era_vargas"),
        ft(57)),
    "58": mc(
        "Texto comparando os planos de desenvolvimento do governo argentino para a **Patagônia** (anos 1960) com os do governo brasileiro para a **Amazônia** (anos 1970): em ambos, o Estado central subsidiou o desenvolvimento industrial dessas regiões.\n\nA pergunta: que características comuns às duas regiões justificam políticas semelhantes?",
        "Patagônia e Amazônia são regiões **enormes**, **pouco povoadas** e distantes dos centros econômicos, mas com muitos **recursos naturais** (na Patagônia, petróleo, gás e minérios; na Amazônia, minérios, madeira, água). Os governos queriam explorar esses recursos e ocupar o território, inclusive por questões de soberania. Resposta **E**.",
        {"A": "Os climas são opostos: a Amazônia é equatorial, quente e úmida; a Patagônia é fria e seca, em altas latitudes.",
         "B": "A Patagônia recebe pouca radiação solar e é atingida por massas de ar frias.",
         "C": "A Amazônia tem enorme biodiversidade, mas a Patagônia é semiárida e tem potencial agrícola limitado.",
         "D": "A Amazônia brasileira não é marcada por correntes marítimas frias."},
        "Em comparações entre regiões muito diferentes (clima, vegetação), procure o que é **comum**: muitas vezes é o **tamanho** e os **recursos**, não a natureza.",
        [rec("patagonia", "correta"), rec("mem58", "analise", "Memorize Vestibular"), rec("hp58", "A", "Hplus Medicina")],
        [cl(GEO, FORM, "Formação territorial brasileira", "Planos de ocupação da Amazônia e da Patagônia: recursos e extensão territorial"),
         cl(GEO, "Geografia: conceitos e população (complemento)", "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Regiões periféricas, soberania e integração nacional")],
        "**Objetivo:** identificar fatores comuns que justificam políticas de ocupação e desenvolvimento regional.\n\n**O que facilita:** saber que as duas regiões têm climas muito diferentes elimina A, B e D.\n\n**O que dificulta:** C parece razoável para a Amazônia; é preciso pensar na Patagônia também.\n\n**Dados do INEP:** habilidade H29 (reconhecer a função dos recursos naturais na produção do espaço geográfico, relacionando-os com as mudanças provocadas pelas ações humanas); dificuldade mediana (cerca de 592 pontos).",
        "Coloque lado a lado dois mapas (Patagônia e Amazônia) e compare clima, densidade populacional e recursos. Discuta o lema da ditadura brasileira \"integrar para não entregar\" e projetos como a Transamazônica e a Zona Franca de Manaus.",
        "A Patagônia argentina é hoje importante na produção de petróleo e gás não convencionais (Vaca Muerta) e tem enorme potencial de energia eólica. A Amazônia segue no centro do debate entre exploração de recursos e preservação.",
        recp("patagonia"),
        ft(58)),
    "59": mc(
        "Texto sobre a **congada**: auto popular representado por afro-brasileiros em festas **católicas** (Natal, Dia de Reis). É uma manifestação **híbrida**: tem traços da herança **africana** (o nome vem de Congo) e da **ibérica**, sobretudo portuguesa. O tema é a luta, encenada com dança, como uma espécie de ópera em que cada participante tem um papel.\n\nA pergunta: com base nas origens do ritual, que característica se identifica?",
        "O texto diz com todas as letras que a congada é **híbrida**: junta tradições africanas e portuguesas, dentro de festas católicas. Essa mistura é uma **associação de tradições** (sincretismo cultural). Resposta **C**.",
        {"A": "A congada é uma manifestação **popular**, de comunidades afro-brasileiras, não de elites.",
         "B": "Nada indica padronização de ritmos; o texto fala de mistura.",
         "D": "O texto não fala de marginalização dos participantes.",
         "E": "A congada acontece em festas católicas, mas o texto destaca a **mistura** de heranças, não a catequização dos participantes."},
        "Palavras como **híbrido**, **sincretismo** e **mistura** apontam para associação de tradições culturais.",
        [rec("congada", "correta"), rec("mem59", "analise", "Memorize Vestibular"), rec("hp59", "E", "Hplus Medicina")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Congada: hibridismo de tradições africanas e ibéricas"),
         cl(HIS, DIV, "História cultural dos povos africanos", "Coroação de reis do Congo e catolicismo popular")],
        "**Objetivo:** reconhecer o hibridismo cultural numa manifestação popular afro-brasileira.\n\n**O que facilita:** a palavra \"híbrida\" no próprio texto.\n\n**O que dificulta:** quase nada; E atrai por causa da menção às festas católicas.\n\n**Dados do INEP:** habilidade H10; facílima (cerca de 501 pontos).",
        "Mostre vídeos de congadas de Minas Gerais ou Goiás e peça que os alunos identifiquem elementos africanos (tambores, reis do Congo) e portugueses/católicos (santos, procissão). Pergunte se há congadas, reisados ou manifestações parecidas na sua região.",
        "Em 2024, Minas Gerais reconheceu a congada como patrimônio cultural imaterial do estado. Manifestações como essa recebem apoio de políticas de proteção do patrimônio imaterial.",
        recp("congada"),
        ft(59)),
    "60": mc(
        "Texto sobre a **3ª Conferência Mundial de Combate ao Racismo**, em Durban (2001). Ela tratou da necessidade de \"medidas especiais\" para garantir **representação adequada** (em escolas, moradia, partidos, parlamentos, emprego, Justiça, polícia, Exército), depois chamadas de **ações afirmativas**.\n\nA pergunta: a implementação desse tipo de política é consequência da atuação de quem?",
        "Ações afirmativas, como as cotas, são resposta a **reivindicações históricas** de grupos que sofrem discriminação. No Brasil, o **movimento negro** teve papel central: participou da preparação para Durban e depois pressionou por políticas como as cotas nas universidades. Resposta **D**.",
        {"A": "A conferência foi da ONU, mas o objetivo era combater o racismo, não defender a soberania dos Estados.",
         "B": "Não há relação com divulgação de produção artística.",
         "C": "Fundações de pesquisa não são responsáveis por essas políticas.",
         "E": "O texto não fala de intelectuais contra a burocracia."},
        "Políticas de inclusão costumam nascer da **pressão de movimentos sociais**. Quando a pergunta é \"consequência da atuação de quem\", pense em quem reivindicou.",
        [rec("durban", "correta"), rec("cotas", "dica"), rec("mem60", "analise", "Memorize Vestibular"), rec("hp60", "A", "Hplus Medicina")],
        [cl(SOC, SOCC, "Relações étnico-raciais", "Conferência de Durban e ações afirmativas"),
         cl(SOC, SOCC, "Movimentos sociais", "Movimento negro e conquista de políticas públicas")],
        "**Objetivo:** relacionar políticas de ação afirmativa à atuação de movimentos sociais.\n\n**O que facilita:** o tema (racismo, representação) aponta para movimentos antidiscriminação.\n\n**O que dificulta:** A pode atrair porque Durban foi um evento de organismo internacional; a palavra \"soberania\" é o que a torna errada.\n\n**Dados do INEP:** habilidade H13 (analisar a atuação dos movimentos sociais que contribuíram para mudanças ou rupturas em processos de disputa pelo poder); facílima (cerca de 508 pontos).",
        "Monte uma linha do tempo: Durban (2001), primeiras cotas em universidades estaduais, Estatuto da Igualdade Racial (2010), Lei de Cotas (2012), revisão da lei em 2023. Discuta o papel do movimento negro em cada etapa.",
        "A Lei de Cotas (Lei 12.711/2012) foi atualizada em 2023 e prevê revisão periódica. Vários estudos sobre o desempenho de estudantes cotistas aparecem com frequência no debate público sobre a política.",
        recp("durban", "cotas"),
        ft(60)),
}

salvar(PROVA, F)

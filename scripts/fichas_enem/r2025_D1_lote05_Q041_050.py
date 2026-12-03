#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 41 a 50."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D1_CD1"
POR, ART = "Língua Portuguesa", "Artes"
GEO, HIS, FIL = "Geografia", "História", "Filosofia"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
FUN = "Funções da linguagem e comunicação (complemento)"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
FILC = "Filosofia: períodos e temas (complemento)"
ASS = "https://plataformaassaad.com.br/questao-{n:02d}-caderno-azul-enem-2025-dia-1/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2025/primeiro-dia/{s}/"
TM = "https://www.todamateria.com.br/prova-de-linguagens-e-ciencias-humanas-enem-2025-com-gabarito-explicado/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2025/1dia/enem2025_1dia.pdf"
AT = "https://aprovatotal.com.br/?p={p}"
D47 = "dispersao-espacial-problema-ambiental-representado-na-imagem-de-satelite-e-explicada-pela-segui"
D49 = "qual-elemento-da-condicao-cosmopolita-de-veneza-na-idade-moderna-esta-explicitado-nos-textos"
D50 = "de-acordo-com-o-texto-ainda-que-estejam-em-desconformidade-com-o-ordenamento-juridico-sao-exemplos"

for n in (41, 43, 45, 46, 47, 48):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (caderno azul)", ASS.format(n=n), "comentario")
for n, s in ((47, D47), (49, D49), (50, D50)):
    novo(f"desc{n}", f"Comentário da questão {n} (prova azul)", DESC.format(s=s), "comentario")
novo("at42", "Resolução da questão 42 (prova azul; numeração da prova amarela no título)", AT.format(p=60741), "comentario")
novo("at44", "Resolução da questão 44 da prova azul (38 da amarela)", "https://aprovatotal.com.br/questao-38-prova-amarela-primeiro-dia-enem-2025/", "comentario")
novo("tm_d1", "Prova de Linguagens e Ciências Humanas do ENEM 2025 com gabarito explicado (Toda Matéria)", TM, "comentario")
novo("obj_d1", "Resolução comentada do 1º dia do ENEM 2025 (Curso Objetivo, PDF)", OBJ, "comentario")
novo("dn_pequena", "Cacique Pequena, Paolla Oliveira e Margot Robbie são citadas no ENEM 2025 (Diário do Nordeste)", "https://diariodonordeste.verdesmares.com.br/ceara/cacique-pequena-paolla-oliveira-e-margot-robbie-sao-citadas-no-enem-2025-1.3708000", "artigo")
novo("jenipapo", "Jenipapos-canindés", "https://pt.wikipedia.org/wiki/Jenipapos-canind%C3%A9s", "wikipedia")
novo("indigenas_ce", "Povos indígenas no Ceará", "https://pt.wikipedia.org/wiki/Povos_ind%C3%ADgenas_no_Cear%C3%A1", "wikipedia")
novo("grafismos", "Grafismos indígenas", "https://pt.wikipedia.org/wiki/Grafismos_ind%C3%ADgenas", "wikipedia")
novo("var_ling", "Variação linguística", "https://pt.wikipedia.org/wiki/Varia%C3%A7%C3%A3o_lingu%C3%ADstica", "wikipedia")
novo("funcoes", "Funções da linguagem", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%B5es_da_linguagem", "wikipedia")
novo("verbete", "Verbete", "https://pt.wikipedia.org/wiki/Verbete", "wikipedia")
novo("disputa_macedonia", "Disputa sobre o nome da Macedônia", "https://pt.wikipedia.org/wiki/Disputa_sobre_o_nome_da_Maced%C3%B4nia", "wikipedia")
novo("prespa", "Acordo de Prespa", "https://pt.wikipedia.org/wiki/Acordo_de_Prespa", "wikipedia")
novo("adesao_mk", "Adesão da Macedônia do Norte à União Europeia", "https://pt.wikipedia.org/wiki/Ades%C3%A3o_da_Maced%C3%B3nia_do_Norte_%C3%A0_Uni%C3%A3o_Europeia", "wikipedia")
novo("circulacao", "Circulação atmosférica", "https://pt.wikipedia.org/wiki/Circula%C3%A7%C3%A3o_atmosf%C3%A9rica", "wikipedia")
novo("tratado_hume", "Tratado da Natureza Humana (Hume)", "https://pt.wikipedia.org/wiki/Tratado_da_Natureza_Humana", "wikipedia")
novo("gorgias", "Górgias (diálogo de Platão sobre a retórica)", "https://pt.wikipedia.org/wiki/G%C3%B3rgias_(di%C3%A1logo)", "wikipedia")
novo("sofisma", "Sofisma", "https://pt.wikipedia.org/wiki/Sofisma", "wikipedia")
novo("veneza", "República de Veneza", "https://pt.wikipedia.org/wiki/Rep%C3%BAblica_de_Veneza", "wikipedia")
novo("rota_especiarias", "Rota das especiarias", "https://pt.wikipedia.org/wiki/Rota_das_especiarias", "wikipedia")
novo("desobediencia", "Desobediência civil", "https://pt.wikipedia.org/wiki/Desobedi%C3%AAncia_civil", "wikipedia")
novo("desconstrucao", "Desconstrução (Derrida)", "https://pt.wikipedia.org/wiki/Desconstru%C3%A7%C3%A3o", "wikipedia")
novo("nao_violenta", "Resistência não violenta", "https://pt.wikipedia.org/wiki/Resist%C3%AAncia_n%C3%A3o_violenta", "wikipedia")


def inep(h, nivel, nota, area="Linguagens"):
    return f"**Dados do INEP:** habilidade {h} de {area}; dificuldade {nivel} (nota equivalente {nota})."


def inepch(h, nivel, nota):
    return inep(h, nivel, nota, "Ciências Humanas")


F = {
    "41": mc(
        "O Texto I conta um mito do povo **Tukano** (noroeste da Amazônia): sentada num banco de quartzo, a avó do universo criou os homens, os animais, a terra e as águas. O banco foi entregue aos antepassados dos Tukano, que passaram a fazê-lo em madeira. Por isso os **bancos são objetos sagrados**, e a arte de talhá-los tem pelo menos 4 mil anos nas Américas. O Texto II mostra um banco do povo Kamayurá (Xingu) com **forma de tatu**: cabeça, cauda, carapaça pintada e o assento nas costas do animal.\n\nA pergunta: como os textos mostram a relação sagrada entre ser humano e natureza?",
        "Os povos indígenas **mantêm** uma tradição antiquíssima (fazer bancos, objetos ligados ao sagrado) e, ao esculpir o tatu, dão ao animal uma **nova função**: ele vira assento. A fauna entra na vida cotidiana e ritual sem perder seu valor. É a **manutenção da herança cultural, atribuindo nova função aos elementos da fauna**. Resposta **B**.",
        {"A": "O banco não é realista (é estilizado), e a ideia de \"domínio do homem sobre a natureza\" contraria a relação de sacralidade.",
         "C": "O tatu é perfeitamente reconhecível: focinho, cauda e carapaça.",
         "D": "Há pintura na carapaça, mas isso sozinho não explica a relação com o sagrado descrita no Texto I.",
         "E": "O animal representado é real (um tatu), não uma criatura fantástica."},
        "Junte os dois textos: o **Texto I** dá o sentido (tradição sagrada) e o **Texto II** mostra a prática (animal que vira banco). A alternativa certa precisa conter os dois.",
        [rec("ass41", "correta", "Plataforma Assaad"), rec("grafismos", "D"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(ART, "Produção e recepção de textos artísticos", "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Bancos zoomorfos indígenas: tradição e sacralidade"),
         cl(ART, "Produção e recepção de textos artísticos", "Artes Visuais", "Escultura em madeira do Xingu")],
        "**Objetivo:** relacionar um mito e um objeto artístico indígena (H12).\n\n**O que facilita:** o Texto I explica a sacralidade dos bancos.\n\n**O que dificulta:** D descreve algo visível na imagem e atrai quem não volta ao Texto I.\n\n" + inep("H12", "mediana", 606),
        "Mostre imagens de bancos zoomorfos de diferentes povos e peça que os alunos identifiquem o animal e pesquisem o que ele representa para aquele povo.",
        "Coleções de arte indígena vêm ganhando espaço em museus brasileiros, com curadoria feita por pessoas indígenas em várias exposições recentes.",
        recp("ass41", "grafismos"),
        (ASS.format(n=41), TM)),
    "42": mc(
        "O texto, da revista *Superinteressante*, se chama \"**Traduzindo o juridiquês**\". Ele traz dois trechos escritos na linguagem difícil de juízes e leis (\"Denego a liminar pleiteada na exordial, inobstante após a oitiva da parte adversa...\") e, embaixo, a \"**tradução**\" em português simples (\"Não atendo, por ora, a liminar requerida na petição inicial...\").\n\nA pergunta: a tradução do juridiquês para que variedade contribui para a **ironia**?",
        "A graça está em tratar o juridiquês como se fosse **uma língua estrangeira**, que precisa de tradução. E a tradução é feita para a **norma-padrão** clara e acessível, que **qualquer pessoa** entende. A ironia mostra que aquela linguagem rebuscada era desnecessária: dava para dizer a mesma coisa de forma simples. Resposta **A**.",
        {"B": "A tradução não é histórica; é o português de hoje.",
         "C": "A tradução não é coloquial (não há gíria nem marcas de conversa); ela continua formal, só que clara.",
         "D": "É o contrário: o juridiquês é que é erudito e cheio de latim (*quaestio sub examine*).",
         "E": "A variedade técnica é a que está **sendo traduzida**, não a da tradução."},
        "Ironia aqui = tratar como \"língua estrangeira\" algo que deveria ser português. Pergunte: **para quem** a tradução foi feita?",
        [rec("at42", "correta", "Aprova Total"), rec("var_ling", "C"), rec("tm_d1", "D", "Toda Matéria")],
        [cl(POR, ASP, CTX, "Juridiquês × norma-padrão acessível"),
         cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "Linguagem jurídica e acesso do cidadão")],
        "**Objetivo:** reconhecer variedades linguísticas e o efeito irônico da \"tradução\" (H25, ligada à variação linguística e seus usos sociais).\n\n**O que facilita:** os exemplos são claros.\n\n**O que dificulta:** confundir norma-padrão com linguagem coloquial (C); a tradução é simples, mas não informal.\n\n" + inep("H25", "mediana", 579),
        "Leve trechos reais de contratos ou termos de uso de aplicativos e peça que os alunos façam a \"tradução\" para a norma-padrão clara.",
        "O movimento pela linguagem simples cresceu no serviço público brasileiro: tribunais e órgãos de governo têm lançado guias para escrever documentos que o cidadão entenda.",
        recp("var_ling"),
        (AT.format(p=60741), TM)),
    "43": mc(
        "A reportagem, do Sesc Ceará, conta a história de **Maria de Lourdes da Conceição Alves, a Cacique Pequena**, do povo **Jenipapo-Kanindé** (Aquiraz, CE). Em 1995, o povo **quebrou a tradição de sucessão masculina** e a escolheu como líder. Ela lutou pelo reconhecimento do povo pela Funai (\"Nós era índio sim!\"). Quando adoeceu, a família decidiu que **duas filhas** a sucederiam, porque ela foi \"a primeira cacique mulher do Ceará\".\n\nA pergunta: que função social a reportagem cumpre ao destacar o quê?",
        "O fio da reportagem é a **liderança de mulheres**: a primeira cacique mulher, que rompeu a sucessão masculina, e que agora prepara duas filhas para sucedê-la. A reportagem dá visibilidade ao **protagonismo feminino na linha sucessória** desse povo. Resposta **D**.",
        {"A": "O número de famílias (129) é um dado, não o foco da reportagem.",
         "B": "A reportagem mostra justamente a **quebra** de uma tradição (a sucessão masculina).",
         "C": "O estudo dos antropólogos é citado, mas a reportagem não trata de demarcação de terras.",
         "E": "O reconhecimento pela Funai foi uma luta da cacique, mas o destaque é a liderança feminina."},
        "Note onde a reportagem **começa** e onde **termina**: começa com a primeira cacique mulher e termina com as duas filhas sucessoras. O tema está aí.",
        [rec("dn_pequena", "enunciado"), rec("ass43", "correta", "Plataforma Assaad"), rec("jenipapo", "dica"), rec("indigenas_ce", "E")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Reportagem: visibilidade ao protagonismo feminino indígena"),
         cl(POR, "Estudo do texto", "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Leitura de reportagem sobre povo indígena do Ceará")],
        "**Objetivo:** reconhecer a função social de uma reportagem (H3, ligada ao papel social dos textos).\n\n**O que facilita:** o tema da liderança feminina aparece no começo e no fim.\n\n**O que dificulta:** E e A trazem fatos reais do texto.\n\n" + inep("H3", "mediana", 572),
        "Peça que os alunos pesquisem lideranças femininas indígenas do Brasil e produzam uma reportagem curta sobre uma delas.",
        "A questão ganhou destaque na imprensa cearense. A participação de mulheres indígenas na política e na liderança de aldeias tem crescido no país.",
        recp("jenipapo", "indigenas_ce", "dn_pequena"),
        (ASS.format(n=43), "https://diariodonordeste.verdesmares.com.br/ceara/cacique-pequena-paolla-oliveira-e-margot-robbie-sao-citadas-no-enem-2025-1.3708000", TM)),
    "44": mc(
        "O texto, do *HuffPost Brasil*, se chama \"Porque ler para crianças é um ato de amor\". Diz que os livros enfrentam concorrência da tecnologia, que ler para crianças cria \"um laço de amorosidade\" e, no final, lista **motivos** numerados: 1) cria um laço emocional; 2) ajuda no desenvolvimento cognitivo; 3) ensina sobre o mundo; 4) incentiva a imaginação.\n\nA pergunta: qual estratégia o texto usa para **persuadir**?",
        "O texto quer convencer o leitor a ler para as crianças e, para isso, **apresenta razões concretas**, numeradas, uma depois da outra. Enumerar motivos é uma estratégia argumentativa clássica. Resposta **D**.",
        {"A": "\"Se você precisa de uma motivação extra\" introduz a lista; não é uma condição imposta aos pais.",
         "B": "\"Parece que\" atenua uma observação sobre a tecnologia, não a opinião principal do texto.",
         "C": "\"Laço de amorosidade\" é uma metáfora, mas aparece uma vez; a força do texto está na lista.",
         "E": "\"É nossa função\" envolve o autor, mas não é a estratégia que sustenta a persuasão."},
        "Em textos que querem convencer, procure as **provas** que o autor oferece. Listas numeradas de motivos são um sinal claro.",
        [rec("at44", "correta", "Aprova Total"), rec("tm_d1", "C", "Toda Matéria"), rec("obj_d1", "analise", "Curso Objetivo")],
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Enumeração de razões como estratégia persuasiva"),
         cl(POR, ARG, "organização e progressão textual", "Lista numerada em texto de opinião")],
        "**Objetivo:** reconhecer estratégia argumentativa num texto persuasivo (H24).\n\n**O que facilita:** a lista está em destaque.\n\n**O que dificulta:** todas as alternativas citam trechos reais do texto; é preciso escolher o recurso **central**.\n\n" + inep("H24", "mediana", 572),
        "Peça que cada aluno escreva um pequeno texto persuasivo (\"Por que dormir bem antes da prova\") usando a mesma estrutura: tese + lista de motivos.",
        "Programas de incentivo à leitura na primeira infância, como a distribuição de livros a famílias, têm sido adotados por estados e municípios brasileiros.",
        recp("at44"),
        ("https://aprovatotal.com.br/questao-38-prova-amarela-primeiro-dia-enem-2025/", TM)),
    "45": mc(
        "A artista Marija Tiurina fez uma série de ilustrações chamada **Palavras intraduzíveis**: palavras de outras línguas que nenhuma palavra única do português consegue traduzir. Na ilustração, duas mãos em concha seguram água, e dentro dela há uma menininha e um barquinho de papel. O texto diz: \"**Gufra** (árabe) – A quantidade de água que pode ser segurada com as mãos\".\n\nA pergunta: que função o texto verbal tem no desenho?",
        "Como a palavra não tem equivalente em português, o texto verbal **explica o que ela significa**, e o desenho ilustra esse significado. Resposta **C**.",
        {"A": "O texto não descreve a ilustração (não fala de mãos, menina ou barco); ele define a palavra.",
         "B": "Só um sentido é apresentado.",
         "D": "A palavra é \"intraduzível\": justamente não há equivalente em outras línguas.",
         "E": "O texto torna o termo **compreensível**; não aponta dificuldade."},
        "Palavra estrangeira + frase explicativa logo abaixo = **definição**. É a mesma função de um verbete de dicionário.",
        [rec("ass45", "correta", "Plataforma Assaad"), rec("verbete", "dica"), rec("funcoes", "analise")],
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Texto verbal que define palavra ilustrada"),
         cl(POR, FUN, "Funções da linguagem", "Função metalinguística: explicar o sentido de uma palavra")],
        "**Objetivo:** reconhecer a função do texto verbal num texto multimodal (H4).\n\n**O que facilita:** a frase é claramente uma definição.\n\n**O que dificulta:** D atrai quem não lê o texto de apresentação (\"palavras intraduzíveis\").\n\n" + inep("H4", "mediana", 564),
        "Peça que os alunos criem ilustrações para palavras do português difíceis de traduzir (saudade, cafuné, xodó) com uma frase explicativa, no estilo da série.",
        "Palavras \"intraduzíveis\" viralizam com frequência nas redes. Elas mostram como cada língua recorta a experiência humana de um jeito.",
        recp("verbete", "funcoes"),
        (ASS.format(n=45), TM)),
    "46": mc(
        "A notícia, do g1, diz que, em 2019, entrou em vigor o acordo que mudou o nome da **Macedônia** para **Macedônia do Norte**. Esse país surgiu da antiga Iugoslávia. A **Grécia** era contra o nome \"Macedônia\" porque tem uma província com o mesmo nome e, por isso, **bloqueava as negociações** para o vizinho entrar na **União Europeia**. Depois de negociar, os dois chegaram a um acordo.\n\nA pergunta: para o país vizinho da Grécia, a mudança de nome é uma estratégia para quê?",
        "Com a mudança, a Grécia deixou de bloquear o vizinho. O objetivo foi abrir caminho para a **entrada na União Europeia** (e também na OTAN), ou seja, **intensificar a integração regional** com a Europa. Resposta **E**.",
        {"A": "A moeda não é mencionada. Aliás, quem entra na UE costuma, com o tempo, adotar o euro, não criar moeda própria.",
         "B": "Mudar o nome por exigência do vizinho não é uma forma de proteger a cultura local; muitos no país viram isso como concessão.",
         "C": "Não há relação com minorias étnicas no texto.",
         "D": "O acordo não muda fronteiras; o nome \"do Norte\" até reforça que o país não reivindica a região grega."},
        "Procure no texto o **obstáculo** que a mudança removeu: aqui, o bloqueio grego à adesão à União Europeia.",
        [rec("disputa_macedonia", "enunciado"), rec("ass46", "correta", "Plataforma Assaad"), rec("adesao_mk", "dica"), rec("prespa", "B")],
        [cl(GEO, "Formas de organização social, movimentos sociais, pensamento político e ação do Estado", "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Macedônia do Norte: mudança de nome e adesão à União Europeia"),
         cl(GEO, "Formas de organização social, movimentos sociais, pensamento político e ação do Estado", "Geopolítica e conflitos entre os séculos XIX e XX", "Fragmentação da Iugoslávia e disputas nos Bálcãs")],
        "**Objetivo:** interpretar uma decisão de política externa no contexto dos blocos regionais.\n\n**O que facilita:** o texto diz explicitamente que a Grécia bloqueava a adesão à UE.\n\n**O que dificulta:** B pode atrair quem pensa no nome como questão de identidade.\n\n" + inepch("H7", "mediana", 614),
        "Use um mapa dos Bálcãs para mostrar os países que surgiram da Iugoslávia e quais já estão na União Europeia. Discuta por que a adesão é desejada.",
        "A Macedônia do Norte entrou na OTAN em 2020 e segue em negociação para entrar na União Europeia. O processo de adesão ainda enfrenta obstáculos políticos com outros vizinhos.",
        recp("disputa_macedonia", "prespa", "adesao_mk"),
        (ASS.format(n=46), TM, OBJ)),
    "47": mc(
        "A imagem de satélite mostra a concentração de **CO₂ produzido por queimadas** em 30 de agosto de 2019. As manchas aparecem sobre o Brasil e sobre a África e se **espalham pelo oceano Atlântico** entre os dois continentes.\n\nA pergunta: que característica geográfica explica essa dispersão?",
        "Gases e fumaça não ficam parados onde são produzidos: são **levados pelo vento**. As **massas de ar** e a circulação atmosférica (como os ventos alísios na faixa tropical) transportam os poluentes por milhares de quilômetros, inclusive de um continente a outro. Resposta **D**.",
        {"A": "A amplitude térmica (diferença entre temperaturas) não transporta poluentes.",
         "B": "A insolação influencia o clima, mas não explica o deslocamento do CO₂.",
         "C": "Chuvas de relevo acontecem em encostas e tendem a **limpar** o ar, não a espalhar poluentes.",
         "E": "A falta de frentes frias não explica o transporte; o mapa mostra o ar em movimento."},
        "Viu um poluente \"viajando\" num mapa? Pense em **vento e massas de ar**.",
        [rec("circulacao", "correta"), rec("desc47", "analise", "Descomplica"), rec("ass47", "E", "Plataforma Assaad")],
        [cl(GEO, "Os domínios naturais e a relação do ser humano com o ambiente", "Situação geral da atmosfera e classificação climática", "Massas de ar e transporte de poluentes das queimadas"),
         cl(GEO, "Os domínios naturais e a relação do ser humano com o ambiente", "As questões ambientais contemporâneas", "Queimadas na América do Sul e na África")],
        "**Objetivo:** relacionar um fenômeno ambiental à dinâmica atmosférica.\n\n**O que facilita:** o mapa mostra claramente a mancha sobre o oceano.\n\n**O que dificulta:** E pode confundir quem associa frentes frias a qualquer movimento do ar.\n\n" + inepch("H29", "mediana", 612),
        "Mostre imagens de satélite de fumaça das queimadas chegando a cidades distantes (como episódios em que o céu escureceu em São Paulo). Peça que os alunos tracem num mapa o caminho provável dos ventos.",
        "Em anos de seca forte, a fumaça das queimadas na Amazônia e no Pantanal chega a cidades do Sudeste e do Sul. O tema liga Geografia física e saúde pública.",
        recp("circulacao", "desc47"),
        (DESC.format(s=D47), ASS.format(n=47), AT.format(p=60746))),
    "48": mc(
        "O trecho é do filósofo escocês **David Hume** (século XVIII). Ele diz que a **credulidade** de quem ouve aumenta o **descaramento** de quem fala, e vice-versa. E que a **eloquência**, levada ao máximo, deixa pouco espaço para a razão: ela se dirige à **imaginação e aos afetos**, cativa os ouvintes e \"subjuga-lhes o entendimento\".\n\nA pergunta: a que campo Hume restringe a arte da eloquência?",
        "Para Hume, a eloquência não serve para chegar à verdade: ela **convence pela emoção**, não pela razão. Ou seja, pertence ao campo da **persuasão**. Essa crítica lembra a de **Platão aos sofistas**, que ensinavam a vencer debates sem compromisso com a verdade. Resposta **E**.",
        {"A": "Kant é posterior e trata das condições do conhecimento objetivo, não da eloquência.",
         "B": "Os Universais medievais são uma discussão metafísica, sem relação com o trecho.",
         "C": "Hume diz justamente que a eloquência **foge** da razão e da lógica.",
         "D": "O modelo cartesiano de método busca a certeza racional, o oposto do que a eloquência faz segundo Hume."},
        "Palavras do texto como \"imaginação\", \"afetos\", \"cativa\" e \"subjuga o entendimento\" apontam para **persuasão**, e não para razão ou lógica.",
        [rec("tratado_hume", "enunciado"), rec("gorgias", "correta"), rec("ass48", "analise", "Plataforma Assaad"), rec("sofisma", "dica")],
        [cl(FIL, FILC, "Filosofia moderna", "Hume: eloquência como persuasão pelos afetos"),
         cl(FIL, FILC, "Filosofia antiga", "Crítica de Platão aos sofistas"),
         cl(FIL, FILC, "Lógica e argumentação", "Retórica × razão")],
        "**Objetivo:** situar a crítica de Hume à eloquência e compará-la à tradição filosófica.\n\n**O que facilita:** o texto opõe claramente eloquência e razão.\n\n**O que dificulta:** exige conhecer, mesmo por alto, Kant, os Universais, Aristóteles e Descartes para eliminar as outras.\n\n" + inepch("H2", "mediana", 631),
        "Mostre trechos de discursos ou propagandas que apelam à emoção e peça que os alunos separem: o que é argumento racional e o que é apelo afetivo?",
        "Desinformação nas redes costuma funcionar exatamente como Hume descreve: mensagens que mexem com medo e raiva se espalham mais do que explicações racionais.",
        recp("gorgias", "sofisma", "tratado_hume"),
        (ASS.format(n=48), TM)),
    "49": mc(
        "O Texto I é uma pintura de Luca Carlevaris (1729) que mostra a **Piazzetta de Veneza**, com pessoas de **trajes orientais** (turbantes, roupas longas) conversando com europeus. O Texto II, do historiador **Fernand Braudel**, diz que Veneza, antigo centro da economia europeia no século XV, ainda era no fim do século XVII e início do XVIII \"uma cidade **cosmopolita** onde orientais podiam sentir-se em casa\".\n\nA pergunta: qual elemento da condição cosmopolita de Veneza os textos mostram?",
        "Veneza ficou rica como **ponte comercial** entre a Europa e o Oriente pelo Mediterrâneo. Os mercadores orientais na praça da pintura são sinal dessa **integração do comércio mediterrâneo**, que trazia pessoas de várias origens para a cidade. Resposta **C**.",
        {"A": "Ensino laico não aparece nos textos.",
         "B": "Veneza não conquistou terras na América; quem fez isso foram Espanha e Portugal.",
         "D": "O humanismo é do Renascimento, mas não é o que a pintura ou Braudel mostram.",
         "E": "Corporações de ofício existiam, mas não explicam a presença de orientais."},
        "Cosmopolita = gente do mundo todo. Pergunte: **o que trazia** essas pessoas a Veneza? No caso dela, o comércio marítimo.",
        [rec("veneza", "enunciado"), rec("desc49", "correta", "Descomplica"), rec("rota_especiarias", "dica")],
        [cl(HIS, "História: períodos e historiografia (complemento)", "Idade Moderna", "Veneza cosmopolita e o comércio com o Oriente"),
         cl(HIS, "Características e transformações das estruturas produtivas", "Diferentes formas de organização da produção", "Comércio mediterrâneo e cidades mercantis")],
        "**Objetivo:** relacionar fonte iconográfica e texto historiográfico.\n\n**O que facilita:** os turbantes na pintura e a palavra \"orientais\" no texto.\n\n**O que dificulta:** D (humanismo) atrai quem associa Itália a Renascimento.\n\n" + inepch("H18", "mediana", 607),
        "Projete a pintura e peça que os alunos identifiquem as pessoas pelas roupas. Depois localizem Veneza num mapa e tracem as rotas comerciais até o Oriente.",
        "Veneza hoje enfrenta o turismo de massa: a cidade passou a cobrar uma taxa de entrada de visitantes de um dia. O cosmopolitismo mudou de forma.",
        recp("veneza", "rota_especiarias"),
        (DESC.format(s=D49), TM)),
    "50": mc(
        "O trecho é do filósofo francês **Jacques Derrida**. Ele separa **direito** e **justiça**: o direito é \"calculável\" (regras, leis); a justiça é \"incalculável\". Há momentos em que a decisão entre justo e injusto **não é garantida por nenhuma regra**.\n\nA pergunta: que ações, mesmo **contrárias ao ordenamento jurídico**, seriam exemplos de ação justa?",
        "Se justiça e lei não são a mesma coisa, pode haver ações **ilegais e justas**. O exemplo clássico é a **desobediência civil**: descumprir de forma pública e pacífica uma lei considerada injusta (como fizeram Thoreau, Gandhi e Martin Luther King). Resposta **A**.",
        {"B": "A repressão do Estado é a aplicação da força **a favor** do ordenamento, não contra ele.",
         "C": "Conflitos entre continentes não têm relação com a distinção entre lei e justiça.",
         "D": "Manifestações sindicais costumam ser **legais** (o direito de greve e de manifestação é garantido); não são, em si, exemplo de ação fora da lei.",
         "E": "O mesmo vale para mobilizações estudantis, que em geral estão dentro da lei."},
        "A pergunta pede ação **justa** e **fora da lei**. Procure a alternativa que, por definição, descumpre uma lei em nome da justiça.",
        [rec("desobediencia", "correta"), rec("desconstrucao", "enunciado"), rec("desc50", "analise", "Descomplica"), rec("nao_violenta", "dica")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Derrida: direito calculável × justiça incalculável"),
         cl(FIL, FILC, "Filosofia política", "Desobediência civil como ação justa e ilegal")],
        "**Objetivo:** aplicar uma distinção filosófica abstrata (direito × justiça) a um exemplo concreto.\n\n**O que facilita:** quem conhece o conceito de desobediência civil chega rápido.\n\n**O que dificulta:** o texto é muito abstrato (\"aporéticas\", \"incalculável\"), e D e E parecem \"ações justas\", mas não estão fora da lei. É uma das questões **mais difíceis** da prova pela escala do INEP.\n\n" + inepch("H12", "dificílima", 747),
        "Apresente casos históricos (Rosa Parks no ônibus, a Marcha do Sal de Gandhi) e discuta: era lei? Era justo? A atividade torna Derrida concreto.",
        "Debates sobre desobediência civil reaparecem em protestos climáticos e em movimentos por direitos civis. Discutir seus limites (não violência, publicidade, aceitação da punição) ajuda a formar senso crítico.",
        recp("desobediencia", "nao_violenta", "desconstrucao"),
        (DESC.format(s=D50), TM)),
}

salvar(PROVA, F)

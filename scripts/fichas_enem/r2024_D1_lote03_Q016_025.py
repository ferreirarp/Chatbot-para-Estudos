#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 16 a 25.

Fontes: os créditos do Firecrawl acabaram depois do lote 2; as URLs deste lote apareceram em
resultados do WebSearch desta sessão (Descomplica, Plataforma Assaad, reportagens) ou na lista de
links do Poliedro Resolve lida no lote 1.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D1_CD1"
POR = "Língua Portuguesa"
ART = "Produção e recepção de textos artísticos"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
COES = "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto"
LIT = "Estudo do texto literário"
GRAM = "Gramática da língua portuguesa (complemento)"
DIG = "Estudo dos gêneros digitais"
EF = "Estudo das práticas corporais"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-1-03-11-2024-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2024"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/primeiro-dia/{s}/"
PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D1_CD1.pdf"
SLUG = {
    16: "sob-perspectiva-da-multiculturalidade-e-de-acordo-com-o-texto-producao-artistica",
    17: "apresentacao-dado-estatistico-ao-final-desse-texto-revela-intencao-de",
    18: "o-texto-evidencia-perspectiva-ampliada-de-saude-ao-abordar-criticamente-pandemia-da-covid-19",
    19: "nesse-fragmento-romance-de-julia-lopes-de-almeida-escrito-no-cenario-brasileiro-pos-abolicao",
    20: "o-recurso-utilizado-na-progressao-textual-para-garantir-unidade-tematica-dessa-cronica-e",
    21: "pela-leitura-desses-textos-infere-se-que-compreensao-da-arte-plumaria-indigena-requer",
    22: "na-letra-da-cancao-tematizacao-da-violencia-mencionada-no-texto-ii-manifesta-se",
    23: "ainda-que-faca-uma-avaliacao-positiva-da-serie-nessa-resenha-o-autor-aponta-aspectos-negativos-da",
    24: "nesse-fragmento-discussao-dos-personagens-traz-cena-um-debate-acerca-da-escrita-que",
    25: "eliseu-dangelo-visconti-1866-1944-desenvolveu-diversas-obras-no-brasil-com-grande-influencia-das",
}
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024/"
CNN20 = "https://www.cnnbrasil.com.br/educacao/enem-2024-questao-que-cita-caetano-pode-ter-duas-respostas-entenda/"
OPOVO20 = "https://www.opovo.com.br/vidaearte/2024/11/05/caetano-veloso-corrige-questao-do-enem-e-gera-debate-sobre-resposta.html"
EST_DIF = "https://vestibulares.estrategia.com/portal/enem-e-vestibulares/enem/quais-as-questoes-mais-faceis-e-as-mais-dificeis-do-1o-dia-do-enem-2024"

for n in range(16, 26):
    novo(f"pol{n}", f"Resolução comentada da questão {n} (caderno azul) - Poliedro Resolve", POL.format(n=n), "comentario")
    novo(f"desc{n}", f"Questão {n} da prova azul do 1º dia do ENEM 2024 - Descomplica", DESC.format(s=SLUG[n]), "comentario")
for n in (17, 18, 19, 20, 21):
    novo(f"ass{n}", f"Questão {n} do caderno azul do ENEM 2024 - Plataforma Assaad", ASS.format(n=n), "comentario")
novo("prova24_d1", "Caderno azul do 1º dia do ENEM 2024 (PDF oficial do INEP)", PDF, "dados")
novo("cnn20", "Enem 2024: questão que cita Caetano pode ter duas respostas; entenda (CNN Brasil)", CNN20, "artigo")
novo("opovo20", "Caetano Veloso corrige questão do Enem e gera debate sobre resposta (O Povo)", OPOVO20, "artigo")
novo("est_dif", "Quais as questões mais fáceis e as mais difíceis do 1º dia do Enem 2024? (Estratégia Vestibulares)", EST_DIF, "artigo")
novo("didi", "Deoscóredes Maximiliano dos Santos, o Mestre Didi (Wikipédia em inglês)", "https://en.wikipedia.org/wiki/Deosc%C3%B3redes_Maximiliano_dos_Santos", "wikipedia")
novo("plumaria", "Arte plumária (Toda Matéria)", "https://www.todamateria.com.br/arte-plumaria/", "artigo")
novo("falencia_gut", "A fallencia, de Júlia Lopes de Almeida (texto integral, Projeto Gutenberg)", "https://gutenberg.org/ebooks/69229", "apostila")
novo("sobrevivendo", "Sobrevivendo no Inferno, álbum dos Racionais MC's (Wikipédia em inglês)", "https://en.wikipedia.org/wiki/Sobrevivendo_no_Inferno", "wikipedia")
novo("sao_bernardo", "São Bernardo, de Graciliano Ramos (InfoEscola)", "https://www.infoescola.com/livros/sao-bernardo", "artigo")
novo("visconti", "Eliseu Visconti (Wikipédia em inglês)", "https://en.wikipedia.org/wiki/Eliseu_Visconti", "wikipedia")
novo("visconti_ufg", "Para além do termo impressionista: o debate crítico e o caso viscontiano no Brasil (revista Visualidades, UFG)", "https://revistas.ufg.br/VISUAL/article/view/61583", "artigo")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {nivel} (nota equivalente {nota}).{extra}"


def pol(n):
    return POL.format(n=n)


def desc(n):
    return DESC.format(s=SLUG[n])


F = {
    "16": mc(
        "O texto, do site do Prêmio PIPA, propõe uma definição de **arte afro-brasileira**: produção plástica feita por negros, mestiços ou brancos **a partir de suas experiências sociais com a cultura negra** do país. Exemplos: **Carybé**, **Mestre Didi** e **Djanira**, cujas obras nascem do ambiente social em que viveram. Mestre Didi era representante da cultura religiosa nagô baiana, iniciado no candomblé desde o ventre; Carybé era argentino, naturalizado brasileiro, e se envolveu tanto com o candomblé que algumas imagens dos orixás que conhecemos são criações dele.\n\nA pergunta: sob a perspectiva da multiculturalidade, o que caracteriza essa produção?",
        "A definição não depende da cor ou da origem do artista: depende da **vivência** de cada um com a cultura negra. Didi nasceu dentro do candomblé; Carybé, estrangeiro, entrou nele adulto; ambos criaram a partir dessa experiência. A arte afro-brasileira se caracteriza pela **relação complexa entre as vivências pessoais dos artistas e os referenciais estéticos de matriz africana**. Resposta **D**.",
        {"A": "O texto não fala em estranhamento. Carybé se envolveu \"de tal modo\" com o candomblé que criou imagens dos orixás: há **aproximação**, não estranhamento.",
         "B": "É o contrário: a definição junta artistas de origens diferentes (até um argentino) em torno da matriz africana; há **encontro**, não distanciamento.",
         "C": "O texto não diz que as obras têm uma visão única das religiões; cada artista parte de uma vivência diferente.",
         "E": "Não há padronização: os artistas são de origens e trajetórias diferentes, e o texto valoriza justamente o ambiente social de cada um."},
        "Em textos que trazem uma **definição**, leia-a com atenção: aqui, a chave é \"a partir de suas experiências sociais\". A alternativa certa costuma reformular a definição.",
        [rec("pol16", "analise", "Poliedro Resolve"), rec("desc16", "correta", "Descomplica"), rec("didi", "enunciado")],
        [cl("Artes", ART, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte afro-brasileira: Carybé, Mestre Didi e Djanira"),
         cl("Artes", ART, "Artes Visuais", "Iconografia dos orixás criada por Carybé")],
        "**Objetivo:** reconhecer a diversidade cultural na produção artística brasileira (H13).\n\n**O que facilita:** a definição está no início do texto.\n\n**O que dificulta:** termos como \"complexa\" e \"multiculturalidade\" exigem abstração; quem não percebe que o critério é a vivência pode ir para C ou E.\n\n" + inep("H13", "mediana", 566),
        "Mostre obras de Carybé (painéis dos orixás), esculturas de Mestre Didi e pinturas de Djanira. Peça que a turma descreva o que há de comum e de diferente entre elas, relacionando com a trajetória de cada artista.",
        "Exposições recentes em museus brasileiros têm revisto a presença de artistas negros e da cultura afro-brasileira nos acervos, tema ligado à lei que obriga o ensino de história e cultura afro-brasileira nas escolas.",
        recp("pol16", "desc16", "didi"),
        (pol(16), desc(16), PDF)),
    "17": mc(
        "O texto (*Le Monde Diplomatique Brasil*) diz que **influenciadores negros** observam que suas postagens têm muito menos alcance que as de influenciadores brancos, mesmo com fotos, contextos e anúncios muito parecidos. Conta o experimento da criadora do projeto **Preta Pariu**: depois de notar queda no alcance, ela publicou fotos de **modelos brancas** no seu perfil e analisou as métricas. Resultado: aumento de **6.000%** no alcance.\n\nA pergunta: que intenção revela a apresentação desse dado no final?",
        "O dado funciona como **prova**: a mesma influenciadora, no mesmo perfil, mudou só a cor da pele das pessoas nas fotos, e o alcance explodiu. O número sustenta a denúncia do início do texto. A intenção é **comprovar a relação entre o alcance de conteúdos digitais e o viés racial**. Resposta **E**.",
        {"A": "O dado não mede o sucesso do projeto Preta Pariu; mede a **diferença de alcance** quando as fotos mostram pessoas brancas.",
         "B": "O texto não informa quantas postagens a comunidade negra faz.",
         "C": "O site Negrê é citado como fonte da informação; o dado não serve para divulgar o site.",
         "D": "O texto não avalia a qualidade das publicações; ao contrário, diz que os conteúdos eram semelhantes e mesmo assim tinham alcance diferente."},
        "Dados numéricos em textos argumentativos costumam servir de **prova** para a tese. Pergunte: o número confirma qual afirmação feita antes?",
        [rec("pol17", "analise", "Poliedro Resolve"), rec("desc17", "correta", "Descomplica"), rec("ass17", "A", "Plataforma Assaad")],
        [cl(POR, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Viés racial no alcance de influenciadores"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Dado estatístico como prova da tese"),
         cl("Sociologia", "Sociologia: conceitos e temas (complemento)", "Relações étnico-raciais", "Racismo algorítmico nas redes sociais")],
        "**Objetivo:** reconhecer a função de um dado estatístico na argumentação (H23).\n\n**O que facilita:** o texto deixa clara a denúncia antes de trazer o número.\n\n**O que dificulta:** A pode atrair quem acha que o texto quer divulgar o projeto.\n\n" + inep("H23", "facílima", 497),
        "Discuta com a turma o que são algoritmos de recomendação e como eles podem reproduzir preconceitos. Peça que os alunos pesquisem outro caso de viés em tecnologia (reconhecimento facial, filtros de imagem).",
        "O chamado racismo algorítmico é tema de pesquisas e reportagens: sistemas de reconhecimento facial e de recomendação já foram criticados por tratar pessoas negras de forma desigual.",
        recp("pol17", "desc17", "ass17"),
        (pol(17), desc(17), ASS.format(n=17), PDF)),
    "18": mc(
        "O texto (*Galileu*) relata um estudo dos EUA sobre a pandemia de covid-19: saúde mental e atividade física estão ligadas, e **famílias de baixa renda** foram mais atingidas pelo ciclo de falta de motivação e sedentarismo. Com o isolamento, diminuíram os espaços seguros para se exercitar. Pessoas mais ativas tinham melhor saúde mental. As de **menor renda** tiveram cerca de duas vezes menos chance de manter o ritmo de exercícios; moradores de **áreas urbanas** tiveram mais dificuldade que os de zonas rurais, onde há mais espaço aberto.\n\nA pergunta: a partir de que o texto mostra uma visão ampliada de saúde?",
        "Visão **ampliada** de saúde é aquela que não olha só para o corpo ou a vontade da pessoa, mas para as **condições sociais** em que ela vive. O texto mostra que renda e local de moradia influenciaram quem conseguiu se exercitar. Ou seja, a **relação entre os determinantes socioeconômicos e a prática de exercícios**. Resposta **D**.",
        {"A": "A busca por espaços aparece, mas é um efeito; a visão ampliada está em mostrar **quem** teve menos acesso a esses espaços (os mais pobres).",
         "B": "A ligação entre atividade física e saúde mental está no texto, mas é uma visão **individual** (\"mantenha-se ativo\"); não é o que torna a perspectiva ampliada.",
         "C": "O distanciamento é o contexto da pandemia; sozinho, ele não explica as diferenças entre grupos sociais.",
         "E": "O texto diz que a zona rural ajudou a manter a atividade física, mas não recomenda morar no campo nem fala em estabilidade psicológica como benefício direto."},
        "\"Perspectiva ampliada de saúde\" é uma expressão comum no ENEM: ela pede que você ligue a saúde a fatores **sociais, econômicos e ambientais**, e não só a escolhas pessoais.",
        [rec("pol18", "analise", "Poliedro Resolve"), rec("desc18", "correta", "Descomplica"), rec("ass18", "B", "Plataforma Assaad")],
        [cl("Educação Física", EF, "exercício físico e saúde", "Determinantes socioeconômicos da atividade física na pandemia"),
         cl("Educação Física", EF, "possibilidades de vivência crítica e emancipada do lazer", "Acesso desigual a espaços para exercício")],
        "**Objetivo:** relacionar prática de exercícios a condições sociais (H10).\n\n**O que facilita:** o texto repete \"baixa renda\" e \"menor renda\".\n\n**O que dificulta:** B é verdadeira segundo o texto, mas não responde ao que a pergunta pede (a visão **ampliada**).\n\n**Armadilha principal:** escolher B por ser uma afirmação correta do texto, sem notar que ela fala de comportamento individual.\n\n" + inep("H10", "mediana", 610),
        "Peça que a turma mapeie os espaços públicos para atividade física do bairro (praças, quadras, ciclovias) e discuta quem tem acesso a eles. Relacione com a ideia de determinantes sociais da saúde.",
        "Pesquisas brasileiras sobre atividade física costumam mostrar que renda, escolaridade e oferta de espaços públicos influenciam quanto as pessoas se exercitam.",
        recp("pol18", "desc18", "ass18"),
        (pol(18), desc(18), ASS.format(n=18), PDF)),
    "19": mc(
        "Fragmento do romance *A falência*, de **Júlia Lopes de Almeida**, escrito no Brasil pós-abolição. A personagem (uma menina rica, criada \"entre beijos\", com cama macia e mesa farta) descobre numa noite que existem miséria e dor no mundo. Ela compara sua própria mágoa à vida de **Sancha**, da mesma idade, **negra**, \"levada a pontapés\", dormindo em esteira, comendo em pé os restos de duas velhas, vestindo trapos, \"curvada para um trabalho **sem descanso nem paga**\". E pergunta: \"Que direito teriam uns a todas as primícias e regalos da vida, se havia outros que nem por uma nesga viam a felicidade?\"\n\nA pergunta: sobre o que a narradora exprime um olhar crítico?",
        "O ponto central do trecho é o contraste entre a menina rica e Sancha, uma menina negra que trabalha **sem descanso e sem pagamento** e é maltratada, mesmo depois da abolição. A pergunta final denuncia essa injustiça. É uma crítica à **exploração da força de trabalho da população negra**. Resposta **D**.",
        {"A": "A personagem tem uma \"aspiração de artista\", mas o trecho não fala de desvalorização da arte feita por mulheres.",
         "B": "A esteira e a falta de lençóis aparecem, mas o texto não fala de **mudança** nas condições de moradia; mostra uma situação de exploração que continua.",
         "C": "Não há menção a um projeto político de emancipação feminina.",
         "E": "Não há disputa de poder: Sancha não tem como disputar nada. O texto mostra **dominação e exploração**, não conflito entre forças."},
        "Em fragmentos literários com personagens contrastantes, observe **o que cada uma tem e o que falta à outra**. Aqui: trabalho \"sem paga\" depois da abolição é a pista mais forte.",
        [rec("pol19", "analise", "Poliedro Resolve"), rec("desc19", "correta", "Descomplica"), rec("falencia_gut", "enunciado")],
        [cl(POR, LIT, "produção literária e processo social", "Trabalho negro não pago no pós-abolição em A falência"),
         cl("História", "História: períodos e historiografia (complemento)", "Brasil República (1889-1930)", "Permanência da exploração do trabalho negro após 1888")],
        "**Objetivo:** relacionar o texto literário ao contexto social de sua produção (H15).\n\n**O que facilita:** a descrição de Sancha é muito concreta.\n\n**O que dificulta:** é preciso perceber que \"sem paga\" mostra trabalho análogo à escravidão **depois** da abolição.\n\n" + inep("H15", "mediana", 578),
        "Leia o trecho junto com dados históricos sobre o pós-abolição (falta de terra, de escola e de salário para os libertos). Discuta a pergunta final da narradora e se ela continua atual.",
        "Júlia Lopes de Almeida foi uma autora muito lida em seu tempo e hoje é redescoberta por pesquisadores; o trabalho infantil e o trabalho análogo à escravidão ainda são denunciados no Brasil.",
        recp("pol19", "desc19", "falencia_gut"),
        (pol(19), desc(19), PDF)),
    "20": mc(
        "Crônica de **Tati Bernardi** (*Folha de S.Paulo*) sobre a palavra **\"coisa\"**. A autora fica nervosa quando percebe que escreveu \"coisa\" numa crônica, mas diz que \"coisa\" está entre as coisas mais deliciosas do mundo. Exemplos: \"ela ainda é uma coisinha tão pequena\", \"nunca vi coisa assim\", o amor que não se explica é \"a coisa\", versos de Caetano Veloso (\"Alguma coisa acontece no meu coração\", \"coisa linda\"), o verbo \"coisar\", \"qualquer coisa\". Termina: \"esse papo já tá qualquer coisa\".\n\nA pergunta: que recurso garante a unidade temática da crônica?",
        "O texto inteiro gira em torno de **uma palavra**, repetida o tempo todo, em várias formas: coisa, coisinha, coisar, qualquer coisa. Cada parágrafo traz um novo uso dela. É isso que dá unidade ao tema: a **reiteração**, marcada pela repetição de uma palavra e de seus cognatos (palavras da mesma família). Resposta **C**.",
        {"A": "Há, sim, citações de canções de Caetano Veloso, e por isso muita gente marcou A. Mas as citações aparecem **porque contêm a palavra \"coisa\"**: são exemplos a serviço da repetição. Elas aparecem em parte do texto, enquanto a palavra \"coisa\" percorre a crônica toda.",
         "B": "A autora menciona a escrita da crônica só no começo (\"quando leio minha crônica\"); isso não sustenta o tema ao longo do texto.",
         "D": "\"Quando\" e \"porque\" aparecem, mas ligam orações pontuais; não são eles que mantêm o tema.",
         "E": "No texto reproduzido na prova (como registrado no banco de questões e segundo a Plataforma Assaad), não há \"um namorado ruim\" nem o pronome \"lo\". A alternativa cita elementos que não estão no texto, e a retomada por pronomes não é o recurso que organiza a crônica."},
        "Para \"unidade temática\", pergunte: o que aparece do **começo ao fim** do texto? Um recurso que só aparece num trecho (como as citações) não garante a unidade sozinho.",
        [rec("ass20", "correta", "Plataforma Assaad"), rec("cnn20", "A", "CNN Brasil"), rec("desc20", "analise", "Descomplica")],
        [cl(POR, ASP, COES, "Coesão por reiteração lexical: a palavra \"coisa\" e cognatos"),
         cl(POR, ARG, "organização e progressão textual", "Unidade temática de uma crônica")],
        "**Objetivo:** identificar o recurso de coesão que garante a progressão e a unidade do texto (H18).\n\n**O que facilita:** a repetição de \"coisa\" é evidente.\n\n**O que dificulta:** A também descreve algo presente no texto (citações de Caetano).\n\n**Polêmica:** a questão gerou debate público. Reportagens da CNN Brasil e do jornal O Povo relataram que Caetano Veloso, citado no texto, comentou a questão escolhendo a intertextualidade, e que professores divergiram. O **gabarito oficial do INEP é C**, e é ele que vale. Um argumento a favor de C: a pergunta fala em **unidade temática**, e o tema é a própria palavra; as citações são um dos modos de repeti-la.\n\n" + inep("H18", "fácil", 536),
        "Use a polêmica a favor da aula: divida a turma em dois grupos, um defendendo A e outro C, com base no texto. Depois mostre que um texto pode ter vários recursos, mas a pergunta pede o que garante a **unidade**.",
        "O episódio mostra como questões do ENEM circulam nas redes logo após a prova, inclusive com comentários dos próprios autores citados.",
        recp("ass20", "cnn20", "opovo20", "desc20"),
        (ASS.format(n=20), CNN20, OPOVO20, desc(20), PDF)),
    "21": mc(
        "**Texto I** (catálogo da *Mostra do Redescobrimento*): a linguagem visual dos **adornos** indígenas transmite informações sobre **prestígio e transgressão, direito e dever**, pois cada pessoa só pode usar os adornos de sua **linhagem**. Ligadas à cosmologia, as artes indígenas refletem concepções sobre o universo.\n**Texto II**: foto de um **diadema** de penas da etnia **Kayapó** (MT e PA), colorido, com longas franjas de fio.\n\nA pergunta: o que é preciso considerar para compreender a arte plumária indígena?",
        "Pelo Texto I, o adorno não é só enfeite: ele mostra **quem a pessoa é** no grupo (linhagem, prestígio, deveres) e tem sentido ritual e cosmológico. Para entender um diadema como o Kayapó, é preciso considerar a **indissociabilidade entre objetos ritualísticos e os papéis dos indivíduos na comunidade**. Resposta **E**.",
        {"A": "É o contrário: os adornos marcam **diferenças** (prestígio, linhagem). Há distinção hierárquica, não indistinção.",
         "B": "O texto não diz que a natureza vale mais que as relações humanas; os adornos tratam justamente de relações sociais (direito, dever, prestígio).",
         "C": "O texto fala em refletir concepções do universo, não em mudá-las o tempo todo.",
         "D": "O texto liga o adorno à linhagem do indivíduo de modo bem **definido**; não há indeterminação entre identidade individual e cultural."},
        "Quando há texto e imagem, use o texto para **interpretar** a imagem. Aqui, a frase \"só é permitido ao indivíduo o uso de adornos de sua linhagem\" diz como ler o diadema.",
        [rec("ass21", "analise", "Plataforma Assaad"), rec("desc21", "correta", "Descomplica"), rec("plumaria", "enunciado")],
        [cl("Artes", ART, "Artes Visuais", "Arte plumária Kayapó: diadema e linguagem visual"),
         cl("Artes", ART, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Adorno indígena como marca de papel social e cosmologia"),
         cl("História", "Diversidade cultural, conflitos e vida em sociedade", "História dos povos indígenas e a formação sócio-cultural brasileira", "Arte e organização social dos Kayapó")],
        "**Objetivo:** reconhecer a função social e simbólica de uma manifestação artística indígena (H14).\n\n**O que facilita:** o Texto I diz a função dos adornos.\n\n**O que dificulta:** as alternativas usam palavras abstratas e parecidas (indistinção, indeterminação, indissociabilidade); A é uma armadilha para quem não lê \"prestígio\" e \"linhagem\".\n\n" + inep("H14", "difícil", 646),
        "Mostre peças de arte plumária de diferentes povos e explique que, para muitos deles, quem usa cada peça e em que ocasião faz parte do sentido. Compare com objetos da nossa sociedade que indicam função (toga, farda, faixa presidencial).",
        "A devolução de mantos e objetos indígenas guardados em museus europeus, como o manto tupinambá que voltou ao Brasil, trouxe o tema da arte plumária ao noticiário.",
        recp("ass21", "desc21", "plumaria"),
        (ASS.format(n=21), desc(21), PDF)),
    "22": mc(
        "**Texto I**: trecho de *Capítulo 4, versículo 3*, dos **Racionais MC's** (1997): \"Minha palavra vale um tiro, eu tenho muita munição\"; o enunciador se define de modos opostos (\"um sádico ou um anjo\", \"juiz, ou réu\", \"malandro ou otário\", \"revolucionário, insano, ou marginal\") e fala em \"ataque cardíaco do verso\".\n**Texto II**: o crítico Walter Garcia diz que os discos dos Racionais tratam de um só tema, **a violência que estrutura a sociedade** (nas relações familiares, no crime, entre as classes sociais).\n\nA pergunta: como a violência aparece tematizada na letra?",
        "O primeiro verso compara **a palavra a uma arma**: ela \"vale um tiro\" e o rapper tem \"muita munição\"; o verso pode ser um \"ataque cardíaco\". A letra fala da própria linguagem (metalinguagem) e a trata como **instrumento de combate e de enfrentamento**. Resposta **C**.",
        {"A": "Não há metáfora que associe a justiça a valores históricos negativos; \"juiz\" aparece só como uma das identidades possíveis do enunciador.",
         "B": "Os termos bélicos (tiro, munição, atirador) estão lá, mas se referem à **palavra do rapper**, não descrevem a opressão sofrida pela periferia. É a armadilha mais forte da questão.",
         "D": "As definições ambíguas existem (anjo ou sádico, juiz ou réu), mas elas tratam da identidade do enunciador; não é por elas que a **violência** se manifesta na letra.",
         "E": "\"Imortal\" aparece numa lista de autodefinições; o trecho não desenvolve a ideia de resistência para além da vida e da morte."},
        "Quando uma letra fala de \"palavra\", \"verso\" ou \"rima\", desconfie de **metalinguagem**: o texto pode estar falando de si mesmo. Aqui, as armas são metáforas da palavra.",
        [rec("desc22", "correta", "Descomplica"), rec("pol22", "analise", "Poliedro Resolve"), rec("sobrevivendo", "enunciado")],
        [cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Rap dos Racionais MC's e metalinguagem: a palavra como arma"),
         cl(POR, LIT, "produção literária e processo social", "Violência estrutural tematizada no rap")],
        "**Objetivo:** analisar como um tema (violência) se manifesta nos recursos de uma letra de canção (H22).\n\n**O que facilita:** o primeiro verso é muito marcante.\n\n**O que dificulta:** B e D descrevem elementos reais da letra; é preciso ver qual deles responde a **como** a violência aparece. Questão dificílima segundo o INEP.\n\n**Armadilha principal:** escolher B por reconhecer os termos bélicos sem notar que eles se referem à própria palavra do rapper.\n\n" + inep("H22", "dificílima", 696),
        "Leia a letra completa (o álbum foi lançado também em livro) e peça que os alunos marquem os versos em que a palavra, a rima ou o verso aparecem como arma. Compare com outros raps que falam do próprio rap.",
        "O álbum *Sobrevivendo no Inferno* passou a ser leitura obrigatória de vestibular (Unicamp) e foi publicado em livro, sinal da entrada do rap no debate literário.",
        recp("desc22", "pol22", "sobrevivendo", "est_dif"),
        (desc(22), pol(22), PDF)),
    "23": mc(
        "Resenha (site *Observatório do Cinema*) sobre a 7ª temporada de **Game of Thrones**. O autor diz que a série não é perfeita, **mas** os defeitos sempre existiram; os roteiristas foram brilhantes ao adaptar personagens complexos, **mas** nunca souberam fazer jus a eles (especialmente às mulheres); com tudo isso e a trilha sonora \"magistral\", a série não conseguiria ser ruim, **mas continua sendo uma pena** que, apressados para chegar ao fim, os roteiristas tenham tirado sua maior qualidade: o fôlego, a paciência e o detalhismo.\n\nA pergunta: que recurso o autor usa para apontar aspectos negativos, mesmo avaliando a série positivamente?",
        "O texto segue um padrão: **elogio + \"mas\" + crítica**. O conectivo adversativo \"mas\" aparece várias vezes, sempre introduzindo uma **ressalva** ao que acabou de ser elogiado. O autor usa **expressões adversativas para fazer ressalvas às afirmações elogiosas**. Resposta **B**.",
        {"A": "O autor fala de si mesmo (\"este que vos fala\") e dá opiniões abertas; não há impessoalidade que disfarce a opinião.",
         "C": "Não há diálogo com o leitor nem apoio a opiniões contrárias à adaptação; o autor dá a **própria** avaliação.",
         "D": "As críticas são diretas (\"nunca souberam fazer jus\", \"uma pena\"); não há eufemismos suavizando-as.",
         "E": "A trilha sonora é elogiada, mas o texto não a opõe ao roteiro numa antítese; o contraste está marcado pelo \"mas\" em várias frases."},
        "Em resenhas, o conectivo **\"mas\"** costuma marcar a passagem do elogio para a crítica. Circule todos os \"mas\" do texto e veja o que vem antes e depois.",
        [rec("desc23", "correta", "Descomplica"), rec("pol23", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Resenha crítica: elogio seguido de ressalva"),
         cl(POR, GRAM, "Morfologia (classes de palavras)", "Conjunção adversativa \"mas\" como marcador de ressalva")],
        "**Objetivo:** reconhecer recursos linguísticos que expressam o ponto de vista do autor (H1, na formulação do INEP).\n\n**O que facilita:** o \"mas\" aparece três vezes.\n\n**O que dificulta:** E atrai quem vê a trilha sonora elogiada e o roteiro criticado e pensa em antítese.\n\n" + inep("H1", "mediana", 595),
        "Peça que cada aluno escreva uma resenha curta de uma série ou filme usando a estrutura elogio + \"mas\" + ressalva, e depois troque \"mas\" por outros adversativos (porém, contudo, no entanto).",
        "A última temporada de *Game of Thrones* foi muito criticada por fãs, e o debate sobre finais apressados de séries continua comum nas redes.",
        recp("desc23", "pol23"),
        (desc(23), pol(23), PDF)),
    "24": mc(
        "Trecho de *São Bernardo*, de **Graciliano Ramos**. O narrador, Paulo Honório, reage ao texto que Azevedo Gondim escreveu: \"Você acanalhou o troço. Está **pernóstico** [pretensioso], está safado, está idiota. Há lá ninguém que fale dessa forma!\". Gondim responde que **um artista não pode escrever como fala**: \"A gente discute, briga, trata de negócios naturalmente, mas arranjar palavras com tinta é outra coisa. Se eu fosse escrever como falo, ninguém me lia.\"\n\nA pergunta: que debate sobre a escrita a discussão traz?",
        "Gondim defende uma escrita **rebuscada, diferente da fala**; Paulo Honório acha isso artificial, porque ninguém fala assim. O debate opõe o **preciosismo** (linguagem enfeitada, \"pernóstica\") à **coloquialidade** (como as pessoas falam ao discutir e fazer negócios). A discussão **contrapõe o preciosismo linguístico a situações de coloquialidade**. Resposta **D**.",
        {"A": "Gondim não separa a arte da norma padrão; ele separa a arte da **fala do dia a dia** e quer que ela seja ainda mais elaborada.",
         "B": "Ninguém propõe aproximar a literatura de dialetos sem prestígio; Paulo Honório só reclama que o texto está artificial.",
         "C": "Essa é só a posição de Paulo Honório, e ele nem a formula como defesa do estilo de um autor. O trecho apresenta o **choque** entre duas posições, não a defesa de uma só.",
         "E": "Os personagens se desentendem por causa do texto, mas o trecho não associa a norma culta a brigas pessoais."},
        "Quando a questão fala em \"debate\", procure as **duas posições** em conflito. A alternativa certa costuma nomear os dois lados (aqui: preciosismo × coloquialidade).",
        [rec("desc24", "correta", "Descomplica"), rec("pol24", "analise", "Poliedro Resolve"), rec("sao_bernardo", "enunciado")],
        [cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Metalinguagem em São Bernardo: como se deve escrever literatura"),
         cl(POR, ASP, CTX, "Registro rebuscado × fala coloquial")],
        "**Objetivo:** reconhecer, num texto literário, a discussão sobre registros e norma (H25).\n\n**O que facilita:** as falas dos dois personagens são claras.\n\n**O que dificulta:** A e C usam ideias próximas do debate; é preciso perceber que a questão pede o **conflito** entre as posições. Difícil segundo o INEP.\n\n" + inep("H25", "difícil", 646),
        "Relacione o trecho com o projeto modernista de aproximar a escrita da fala brasileira. Peça que a turma reescreva uma fala de Paulo Honório no estilo \"pernóstico\" de Gondim e compare os efeitos.",
        "O debate sobre escrever \"como se fala\" continua, por exemplo, nas discussões sobre linguagem simples em documentos públicos e sobre a escrita nas redes sociais.",
        recp("desc24", "pol24", "sao_bernardo"),
        (desc(24), pol(24), PDF)),
    "25": mc(
        "A imagem é a pintura *Três meninas no jardim* (1935), de **Eliseu Visconti** (1866-1944), óleo sobre tela do Museu Nacional de Belas Artes. Mostra três meninas entre flores vermelhas e folhagens, com árvores e montanhas ao fundo, sob luz clara. As pinceladas são **soltas e visíveis**, as formas não têm contornos nítidos e as cores parecem vibrar com a luz.\n\nA pergunta: o que há nessa pintura, considerando a influência das escolas europeias?",
        "Pinceladas rápidas e soltas, cores claras, ausência de contornos firmes e interesse pela **luz natural** num momento passageiro do dia são marcas do **impressionismo**. Visconti é considerado um dos introdutores dessa linguagem no Brasil. Na obra há **efeitos fugazes de luz e movimento, que remetem à estética impressionista**. Resposta **C**.",
        {"A": "O futurismo exalta máquinas, velocidade e cidade; a cena é um jardim tranquilo, sem nada disso.",
         "B": "O cubismo decompõe as figuras em formas geométricas e vários ângulos ao mesmo tempo; as meninas aparecem inteiras e reconhecíveis.",
         "D": "O surrealismo pinta sonhos e imagens absurdas; a cena é cotidiana e verossímil.",
         "E": "O tema é cotidiano, mas o realismo busca contornos precisos e acabamento detalhado; aqui as pinceladas são soltas e a luz é o centro da obra."},
        "Para identificar vanguardas, guarde uma marca de cada: **impressionismo** = luz e pincelada solta; **cubismo** = formas geométricas; **futurismo** = velocidade e máquinas; **surrealismo** = sonho; **realismo** = precisão.",
        [rec("desc25", "correta", "Descomplica"), rec("visconti", "enunciado"), rec("visconti_ufg", "analise")],
        [cl("Artes", ART, "Artes Visuais", "Impressionismo em Eliseu Visconti: Três meninas no jardim"),
         cl("Artes", ART, "Conteúdos estruturantes das linguagens artísticas", "Luz, cor e pincelada como marcas de estilo")],
        "**Objetivo:** reconhecer características de um estilo artístico numa obra (H13 no código do INEP).\n\n**O que facilita:** a pintura tem marcas impressionistas claras.\n\n**O que dificulta:** exige conhecer as vanguardas europeias; E atrai quem só olha o tema cotidiano. Questão difícil segundo o INEP.\n\n" + inep("H13", "difícil", 626),
        "Mostre lado a lado uma obra de Monet, uma de Picasso (fase cubista), uma de Dalí e esta de Visconti. Peça que os alunos descrevam pincelada, cor e forma em cada uma antes de nomear os estilos.",
        "A classificação de Visconti como \"o primeiro impressionista brasileiro\" é discutida por críticos e pesquisadores, como mostra o artigo da revista *Visualidades* listado nos recursos.",
        recp("desc25", "visconti", "visconti_ufg", "est_dif"),
        (desc(25), PDF)),
}

if __name__ == "__main__":
    salvar(PROVA, F)

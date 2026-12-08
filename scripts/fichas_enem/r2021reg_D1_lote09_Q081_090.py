#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 81 a 90 (Ciências Humanas)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D1_CD1"
FIL, GEO, HIS, SOC = "Filosofia", "Geografia", "História", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
IND = "História dos povos indígenas e a formação sócio-cultural brasileira"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/enem2021_1dia.aspx"
PROVA_PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2021_PV_impresso_D1_CD1.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2021 (Curso Objetivo)", OBJ, "comentario")
SLUG = {
    81: "os-autores-manifesto-citado-procuravam-contrapor-se-ao-carater-oligarquico-da-sociedade-brasileir",
    82: "atitude-apresentada-na-interlocucao-filosofo-com-menon-e-um-exemplo-da-utilizacao-doa",
    83: "para-o-povo-woyo-os-artefatos-culturais-mencionados-no-texto-cumprem-funcao-de-uma",
    84: "o-ritual-mencionado-no-texto-atribui-manifestacao-cultural-de-grupos-indigenas-nordeste-brasile",
    85: "no-anuncio-publicado-na-segunda-metade-seculo-xix-qual-estrategia-de-resistencia-escrava-apres",
    86: "essa-construcao-alegorica-de-descartes-acerca-da-condicao-epistemologica-da-filosofia-tem-como-o",
    87: "essa-formula-indicada-por-nietzsche-consiste-em-uma-critica-tradicao-crista-que",
    88: "qual-caracteristica-ascetismo-medieval-e-destacada-no-texto",
    89: "considerando-informacoes-apresentadas-o-predio-congresso-nacional-em-brasilia-no-dia-21-de",
    90: "acao-representada-na-imagem-e-descrita-no-texto-evidencia-uma-pratica-cotidiano-nas-cidades-no",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
ASS89 = "https://plataformaassaad.com.br/?p=10851"
novo("ass89", "Questão 89: resolução comentada (Plataforma Assaad)", ASS89, "comentario")
novo("pioneiros", "Manifesto dos Pioneiros da Educação Nova (1932)", "https://pt.wikipedia.org/wiki/Manifesto_dos_Pioneiros_da_Educa%C3%A7%C3%A3o_Nova", "wikipedia")
novo("anisio", "Anísio Teixeira", "https://pt.wikipedia.org/wiki/Anisio_Teixeira", "wikipedia")
novo("menon", "Mênon (diálogo de Platão)", "https://pt.wikipedia.org/wiki/M%C3%AAnon", "wikipedia")
novo("escravo_menon", "Escravo de Mênon (o método de perguntas de Sócrates)", "https://pt.wikipedia.org/wiki/Escravo_de_M%C3%A9non", "wikipedia")
novo("tore", "Toré (ritual dos povos indígenas do Nordeste)", "https://pt.wikipedia.org/wiki/Tor%C3%A9", "wikipedia")
novo("indigenas_ne", "Povos indígenas no Nordeste do Brasil", "https://pt.wikipedia.org/wiki/Povos_ind%C3%ADgenas_no_Nordeste_do_Brasil", "wikipedia")
novo("principios_desc", "Princípios de Filosofia (Descartes, 1644)", "https://pt.wikipedia.org/wiki/Princ%C3%ADpios_de_Filosofia", "wikipedia")
novo("descartes", "René Descartes", "https://pt.wikipedia.org/wiki/Rene_Descartes", "wikipedia")
novo("filosofia_nietzsche", "Filosofia de Friedrich Nietzsche (inclui amor fati e eterno retorno)", "https://pt.wikipedia.org/wiki/Filosofia_de_Friedrich_Nietzsche", "wikipedia")
novo("eterno_retorno", "Eterno retorno", "https://pt.wikipedia.org/wiki/Eterno_retorno", "wikipedia")
novo("imitacao_cristo", "A Imitação de Cristo (Tomás de Kempis)", "https://pt.wikipedia.org/wiki/A_Imita%C3%A7%C3%A3o_de_Cristo", "wikipedia")
novo("solsticio", "Solstício", "https://pt.wikipedia.org/wiki/Solst%C3%ADcio", "wikipedia")
novo("translacao", "Translação da Terra", "https://pt.wikipedia.org/wiki/Transla%C3%A7%C3%A3o_da_Terra", "wikipedia")
novo("santos_ynae", "Além da senzala: arranjos escravos de moradia no Rio de Janeiro, 1808-1850 (tese de Ynaê Lopes dos Santos, USP, PDF)", "https://teses.usp.br/teses/disponiveis/8/8138/tde-10072007-113154/publico/TESE_YNAE_LOPES_SANTOS.pdf", "artigo")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + tuple(extra) + (OBJ, PROVA_PDF)


INEP = "\n\n**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {d} (nota equivalente {n})."

F = {
    "81": mc(
        "O trecho do **Manifesto dos Pioneiros da Educação Nova** (1932) diz que a nova educação, indo além dos limites das classes, assume sua verdadeira função social: formar \"a **hierarquia democrática**\" pela \"**hierarquia das capacidades**\", recrutadas em **todos os grupos sociais**, aos quais se abrem **as mesmas oportunidades de educação**.\n\nA pergunta: contra o caráter oligárquico da sociedade, que relação necessária o trecho propõe?",
        "Numa sociedade oligárquica, quem manda é quem nasce numa família poderosa. O Manifesto propõe outra lógica: dar a todos as mesmas oportunidades de escola, para que as posições sejam ocupadas pelos mais capazes, de qualquer origem. É a relação entre **acesso à escola e valorização do mérito**. Resposta **B**.",
        {"A": "O trecho não fala de ensino técnico nem de mercado de trabalho.",
         "C": "A ideia é recrutar capacidades em todos os grupos, não formar gestores.",
         "D": "Não se fala de financiamento nem de pesquisa.",
         "E": "Professores e analfabetismo não aparecem no trecho."},
        "\"Mesmas oportunidades\" = acesso; \"hierarquia das capacidades\" = mérito. Junte as duas.",
        [rec("pioneiros", "enunciado"), rec("anisio", "analise"), rec("desc81", "correta", "Descomplica")],
        [cl(HIS, HISC, "Era Vargas", "Manifesto dos Pioneiros da Educação Nova (1932)"),
         cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Escola pública e igualdade de oportunidades")],
        "**Objetivo:** reconhecer a proposta educacional do Manifesto em oposição à sociedade oligárquica.\n\n**O que facilita:** as expressões \"mesmas oportunidades\" e \"hierarquia das capacidades\".\n\n**O que dificulta:** o texto é de 1932 e tem linguagem rebuscada." + INEP.format(h="H25", d="fácil", n=566),
        "Discuta com a turma: a escola pública brasileira hoje garante \"as mesmas oportunidades\" a todos? Use dados de acesso ao ensino superior por renda.",
        "A Lei de Cotas (2012), revista em 2023, é um dos debates atuais sobre acesso à educação e mérito.",
        recp("pioneiros", "anisio", "obj"),
        fontes(81)),
    "82": mc(
        "No diálogo *Mênon*, de Platão, Sócrates pergunta: \"Quem não sabe **o que** uma coisa é, como poderia saber de que tipo de coisa ela é?\" E dá um exemplo: quem não conhece Mênon não pode saber se ele é belo, rico ou nobre. Então insiste: \"Assim, Mênon, que coisa afirmas ser a virtude?\"\n\nA pergunta: essa atitude é exemplo do uso de quê?",
        "Sócrates conversa, faz perguntas e leva o interlocutor a definir um conceito (\"o que é a virtude?\") antes de discutir suas qualidades. Esse procedimento de perguntas e respostas para chegar à definição é o **método dialético** socrático. Resposta **B**.",
        {"A": "O texto é um diálogo, não uma carta (gênero epistolar).",
         "C": "Não há linguagem de tragédia (heróis, destino, catarse).",
         "D": "Explicações fisicalistas (a natureza feita de água, ar, átomos) são dos pré-socráticos; Sócrates discute um conceito moral.",
         "E": "Suspender o juízo (não afirmar nem negar) é atitude dos céticos; Sócrates, ao contrário, cobra uma definição."},
        "Perguntas encadeadas que buscam a **definição** de um conceito = método socrático, chamado de dialético.",
        [rec("menon", "enunciado"), rec("escravo_menon", "analise"), rec("desc82", "correta", "Descomplica")],
        [cl(FIL, FILC, "Filosofia antiga", "Sócrates e o método dialético no Mênon"),
         cl(FIL, FILC, "Lógica e argumentação", "Definição antes de qualificação: o que é a virtude?")],
        "**Objetivo:** reconhecer o método socrático num diálogo de Platão.\n\n**O que facilita:** a forma de pergunta e resposta.\n\n**O que dificulta:** o termo \"dialético\" pode ser confundido com a dialética de Hegel ou de Marx." + INEP.format(h="H1", d="fácil", n=597),
        "Faça um \"diálogo socrático\" em sala: pergunte \"o que é justiça?\" e, a cada definição dada, faça uma pergunta que mostre seus limites.",
        "Escolas e universidades usam o \"método socrático\" em aulas de Direito e em debates; aplicativos de IA educacional também têm sido configurados para responder com perguntas.",
        recp("menon", "escravo_menon", "obj"),
        fontes(82)),
    "83": mc(
        "O texto diz que, entre povos africanos como os do antigo Reino do Congo, a escrita tinha várias formas: tampas de panela esculpidas pelo povo **Woyo** (Cabinda) com cenas e provérbios, desenhos na areia, imagens em bastões de chefe e pedras sagradas, gestos do corpo. Os pais Woyo davam aos filhos **tampas de panela entalhadas** com signos que traziam **orientações para uma boa relação conjugal**, para escolher bem o cônjuge e para estar atento às dificuldades do casamento.\n\nA pergunta: qual a função desses artefatos?",
        "As tampas eram \"recados\" dos pais aos filhos para ensinar como viver o casamento. Eles ensinam regras e valores da comunidade: cumprem a função de uma **pedagogia dos costumes sociais**. Resposta **A**.",
        {"B": "Os objetos são uma forma de comunicação entre outras; não há imposição.",
         "C": "Os pais orientam os jovens; não desvalorizam seus comportamentos.",
         "D": "É o contrário: as tampas valorizam e orientam o matrimônio.",
         "E": "As tampas tratam do casamento e da vida cotidiana, não de celebrações religiosas."},
        "Pais que dão objetos com conselhos aos filhos estão **ensinando**. Procure a alternativa que fala de educação.",
        [rec("desc83", "correta", "Descomplica")],
        [cl(HIS, DIV, "História cultural dos povos africanos", "Tampas de panela Woyo: escrita e ensino de costumes"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Objetos do cotidiano como suporte de mensagens")],
        "**Objetivo:** reconhecer a função social de artefatos culturais africanos.\n\n**O que facilita:** o texto diz que as tampas traziam \"orientações\".\n\n**O que dificulta:** quase nada; é preciso aceitar que objetos podem ser \"escrita\"." + INEP.format(h="H5", d="fácil", n=596),
        "Peça que os alunos pensem num objeto da família que \"ensina\" algo (um quadro com ditado, uma receita passada de geração em geração) e comparem com as tampas Woyo.",
        "A Lei 10.639/2003 tornou obrigatório o ensino de história e cultura africana e afro-brasileira, e museus brasileiros têm ampliado acervos sobre culturas africanas.",
        recp("obj"),
        fontes(83)),
    "84": mc(
        "O texto conta que o **torém** (dos Tremembé, no Ceará) dependia da organização familiar: era \"brincado\" por pessoas com **laços de parentesco e afinidade** que viviam no lugar, como um entretenimento para os próprios participantes e conhecidos. O tempo do caju era o pretexto, e muitas pessoas da região eram chamadas para tomar **mocororó**, bebida fermentada de caju.\n\nA pergunta: que função o ritual atribui à manifestação cultural?",
        "O torém reunia parentes, vizinhos e conhecidos em torno de uma festa comum. Isso fortalece os laços do grupo: a função é **estimular a coesão social**. Resposta **B**.",
        {"A": "O ritual não celebra a história oficial (dos governos); é uma festa da comunidade.",
         "C": "Não há relação com atividade artesanal.",
         "D": "Não se fala de memória individual nem de manipulação.",
         "E": "O mocororó é bebido na festa, não vendido; não há comércio."},
        "Parentes + vizinhos + festa = **união do grupo**.",
        [rec("tore", "enunciado"), rec("indigenas_ne", "analise"), rec("desc84", "correta", "Descomplica")],
        [cl(HIS, DIV, IND, "Torém dos Tremembé e coesão comunitária"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Ritual e laços de parentesco")],
        "**Objetivo:** identificar a função social de um ritual indígena.\n\n**O que facilita:** a ênfase nos vínculos de parentesco.\n\n**O que dificulta:** termos regionais (torém, mocororó)." + INEP.format(h="H5", d="mediana", n=631),
        "Mostre vídeos do toré/torém e discuta como rituais coletivos (festas juninas, rodas de samba) também fortalecem laços em outras comunidades.",
        "O toré tornou-se símbolo da afirmação étnica dos povos indígenas do Nordeste nas lutas pelo reconhecimento e pela demarcação de terras.",
        recp("tore", "indigenas_ne", "obj"),
        fontes(84)),
    "85": mc(
        "O anúncio \"Escravo fugido\", do *Correio Paulistano* (1879), descreve José, \"pardo claro\", 22 anos, que fugiu de uma fazenda em Amparo (SP). Informa: \"**Intitula-se forro**, e quando fugiu a primeira vez **esteve contratado como camarada** em uma fazenda em Capivari\". Promete gratificação a quem o capturar.\n\nA pergunta: que estratégia de resistência escrava o anúncio apresenta?",
        "José fugia e se apresentava como **forro** (liberto). Assim conseguia ser contratado como **camarada** (trabalhador livre e pago) em outra fazenda. A estratégia era se passar por livre e estabelecer uma relação de trabalho assalariado: **criação de relações de trabalho**. Resposta **A**.",
        {"B": "O anúncio não fala de quilombo; José foi trabalhar em outra fazenda.",
         "C": "Não há suavização de normas; o anúncio ameaça \"com todo o rigor da lei\" quem o acolher.",
         "D": "O trabalho de José como camarada não era \"regularizado\": ele se dizia forro sem ser. Não houve regularização, e sim uma relação de trabalho criada por ele.",
         "E": "José não vivia de subsistência; vendia seu trabalho como camarada."},
        "Leia o anúncio procurando **o que o escravizado fez depois de fugir**: \"esteve contratado como camarada\".",
        [rec("desc85", "correta", "Descomplica")],
        [cl(HIS, HISC, "Brasil Império", "Anúncio de fuga: escravizado que se passava por forro"),
         cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Formas de resistência à escravidão")],
        "**Objetivo:** identificar uma estratégia de resistência a partir de uma fonte primária.\n\n**O que facilita:** a frase sobre o trabalho como camarada.\n\n**O que dificulta:** a grafia antiga e os termos \"forro\" e \"camarada\"; B atrai quem associa fuga a quilombo." + INEP.format(h="H1", d="difícil", n=705),
        "Leve outros anúncios de fuga da Hemeroteca Digital e peça que a turma identifique, em cada um, estratégias de resistência e detalhes que revelam violência (marcas no corpo).",
        "A Biblioteca Nacional disponibiliza jornais do século XIX na Hemeroteca Digital, fonte usada por pesquisas sobre resistência escrava.",
        recp("obj"),
        fontes(85)),
    "86": mc(
        "Descartes, em *Princípios da filosofia*, compara a filosofia a uma **árvore**: as **raízes** são a metafísica, o **tronco** é a física, e os **ramos** são as outras ciências, que se reduzem a três (medicina, mecânica e moral). A moral é a mais elevada, porque pressupõe o saber de todas as outras.\n\nA pergunta: qual o objetivo dessa alegoria?",
        "Numa árvore, raízes, tronco e galhos formam um único ser vivo; cada parte depende das outras. Descartes quer mostrar que todos os saberes formam um só conjunto, com base na metafísica. O objetivo é **sustentar a unidade essencial do conhecimento**. Resposta **A**.",
        {"B": "A alegoria organiza o conhecimento; não refuta crenças (a dúvida metódica é outra parte da obra de Descartes).",
         "C": "Não se trata de estimular especulação, e sim de mostrar a ligação entre as ciências.",
         "D": "O método experimental é associado aos empiristas (como Bacon); a alegoria não trata disso.",
         "E": "Suspender o juízo é atitude cética; Descartes duvida para chegar a certezas, e a alegoria trata de outro tema."},
        "Pense no que uma **árvore** tem de especial: é um ser só, com partes ligadas. Isso é unidade.",
        [rec("principios_desc", "enunciado"), rec("descartes", "analise"), rec("desc86", "correta", "Descomplica")],
        [cl(FIL, FILC, "Filosofia moderna", "A árvore do conhecimento de Descartes"),
         cl(FIL, FILC, "Teoria do conhecimento", "Unidade do saber: metafísica, física e ciências aplicadas")],
        "**Objetivo:** interpretar uma alegoria sobre a organização do conhecimento.\n\n**O que facilita:** a imagem da árvore.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis de Humanas." + INEP.format(h="H1", d="facílima", n=506),
        "Peça que a turma desenhe a árvore de Descartes e depois uma árvore com as disciplinas da escola. O que seria a raiz? E os galhos?",
        "O debate sobre interdisciplinaridade, presente nos itinerários formativos do novo ensino médio, retoma a ideia de que os saberes estão ligados.",
        recp("principios_desc", "descartes", "obj"),
        fontes(86)),
    "87": mc(
        "Nietzsche escreve: \"Minha fórmula para o que há de grande no indivíduo é **amor fati**: nada desejar além daquilo que é, nem diante de si, nem atrás de si, nem nos séculos dos séculos. Não se contentar em suportar o inelutável, e ainda menos dissimulá-lo, mas **amá-lo**.\"\n\nA pergunta: essa fórmula é uma crítica à tradição cristã em que sentido?",
        "*Amor fati* é amar o destino, a vida como ela é, **aqui**. Nietzsche critica o cristianismo por ensinar a desprezar esta vida e esperar a realização num além (\"nos séculos dos séculos\", o céu). A tradição criticada **consagra a realização humana ao campo transcendental**. Resposta **E**.",
        {"A": "Nietzsche não acusa o cristianismo de combater afetos; a crítica aqui é sobre onde se coloca a realização humana.",
         "B": "A ciência não aparece no trecho.",
         "C": "O texto não fala de cultos pagãos.",
         "D": "O trecho não discute a filosofia antiga."},
        "\"Nada desejar além daquilo que é\" se opõe a desejar algo **além** desta vida. O que o cristianismo promete além da vida?",
        [rec("filosofia_nietzsche", "enunciado"), rec("eterno_retorno", "analise"), rec("desc87", "correta", "Descomplica")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Amor fati e a crítica de Nietzsche ao cristianismo"),
         cl(FIL, FILC, "Ética e moral", "Afirmação da vida terrena contra a transcendência")],
        "**Objetivo:** relacionar um conceito de Nietzsche à sua crítica ao cristianismo.\n\n**O que facilita:** a expressão \"nada desejar além daquilo que é\".\n\n**O que dificulta:** o texto não cita o cristianismo; o aluno precisa saber que Nietzsche o critica por desvalorizar esta vida em nome de outra." + INEP.format(h="H3", d="difícil", n=679),
        "Compare *amor fati* com a frase popular \"Deus quis assim\". Discuta com a turma: aceitar o destino por amor à vida é o mesmo que aceitar por esperar recompensa no céu?",
        "A expressão *amor fati* virou tatuagem e frase de redes sociais; vale discutir com a turma se o uso popular corresponde ao conceito de Nietzsche.",
        recp("filosofia_nietzsche", "eterno_retorno", "obj"),
        fontes(87)),
    "88": mc(
        "No livro *Imitação de Cristo*, de Tomás de Kempis, lê-se: é preciso \"usar de violência e rebater varonilmente os **apetites dos sentidos**\", sem atender ao que a **carne** quer, mas **sujeitá-la ao espírito**, ainda que ela se revolte. \"Cumpre **castigá-la** e curvá-la à sujeição\", até que esteja disposta a tudo, contente com pouco e com a simplicidade.\n\nA pergunta: que característica do ascetismo medieval o texto destaca?",
        "O texto manda castigar e dominar a carne (o corpo e seus desejos) para que o espírito comande. O corpo é visto como inferior e perigoso: é a **desvalorização da materialidade corpórea**. Resposta **E**.",
        {"A": "O texto não fala de missas nem de rituais.",
         "B": "A ênfase é espiritual, não racional.",
         "C": "O trabalho não é mencionado.",
         "D": "\"Contentar-se com pouco\" fala de simplicidade em geral, não de alimentos impuros."},
        "Ache os pares: **carne** × **espírito**. Quem deve mandar em quem? O texto rebaixa o corpo.",
        [rec("imitacao_cristo", "enunciado"), rec("desc88", "correta", "Descomplica")],
        [cl(FIL, FILC, "Filosofia medieval", "Ascetismo: sujeição da carne ao espírito"),
         cl(HIS, HISC, "Idade Média", "Religiosidade medieval e controle do corpo")],
        "**Objetivo:** reconhecer a visão ascética do corpo.\n\n**O que facilita:** as palavras \"carne\", \"castigá-la\" e \"sujeição\".\n\n**O que dificulta:** quase nada." + INEP.format(h="H11", d="mediana", n=635),
        "Compare o texto de Kempis com a visão do corpo no Renascimento (esculturas que celebram o corpo humano). O que mudou?",
        "O debate sobre a relação entre corpo, saúde e espiritualidade aparece hoje em práticas como o jejum religioso, estudadas também pela medicina.",
        recp("imitacao_cristo", "obj"),
        fontes(88)),
    "89": mc(
        "A figura mostra o **movimento de translação da Terra**, com os equinócios (21 de março e 23 de setembro) e os solstícios (21 de junho e 21 de dezembro), e a inclinação do eixo terrestre.\n\nA pergunta: considerando as informações, para que direção o prédio do Congresso Nacional, em Brasília, projetará sua sombra no dia **21 de junho, às 12 horas**?",
        "Em 21 de junho (solstício), o Sol fica a pino sobre o **Trópico de Câncer**, no Hemisfério Norte (cerca de 23,4° N). Brasília está no Hemisfério Sul (cerca de 15,8° S). Ao meio-dia, o Sol aparece no céu **ao norte** de Brasília, inclinado cerca de 39° em relação à vertical. A sombra vai para o lado oposto ao Sol: para o **sul**. Resposta **B**.",
        {"A": "Seria o caso em **21 de dezembro**: o Sol fica sobre o Trópico de Capricórnio (23,4° S), ao sul de Brasília, e a sombra do meio-dia aponta para o norte. Quem troca os solstícios cai aqui.",
         "C": "Sombra para o leste acontece no fim da tarde, quando o Sol está a oeste, não ao meio-dia.",
         "D": "Sombra para o oeste acontece de manhã, quando o Sol está a leste.",
         "E": "Ao meio-dia solar, o Sol está no plano norte-sul; a sombra não aponta para direções intermediárias como nordeste."},
        "Regra: a sombra aponta para o lado **oposto** ao Sol. Descubra primeiro em que trópico o Sol está naquele dia e se ele fica ao norte ou ao sul da cidade.",
        [rec("solsticio", "correta"), rec("translacao", "enunciado"), rec("ass89", "A", "Plataforma Assaad"), rec("desc89", "dica", "Descomplica")],
        [cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Solstício de junho e posição do Sol em Brasília"),
         cl(GEO, "Representação espacial", "Projeções cartográficas", "Orientação pela sombra e pelos pontos cardeais")],
        "**Objetivo:** aplicar o movimento de translação para determinar a direção da sombra ao meio-dia.\n\n**O que facilita:** a figura mostra as datas dos solstícios.\n\n**O que dificulta:** é preciso saber que em junho o Sol está sobre o Trópico de Câncer e raciocinar sobre a posição relativa de Brasília. A conta (latitude de Brasília cerca de 15,8° S; Sol a 23,4° N; diferença de cerca de 39°) foi conferida em Python: o Sol fica a cerca de 51° de altura, voltado para o norte, e a sombra aponta para o sul. Em dezembro, a mesma conta põe o Sol ao sul (sombra para o norte), o que explica a armadilha A.\n\n**Divergência:** nenhuma; as resoluções da Descomplica e da Plataforma Assaad concordam com o gabarito B." + INEP.format(h="H6", d="dificílima", n=789),
        "Faça com a turma um gnomon (uma vareta fincada no pátio) e marque a sombra ao meio-dia em datas diferentes do ano. Para que lado ela aponta em junho? E em dezembro?",
        "Edifícios em cidades do Hemisfério Sul recebem mais sol na fachada norte durante o inverno, o que é levado em conta na arquitetura bioclimática e na instalação de painéis solares (voltados para o norte).",
        recp("solsticio", "translacao", "ass89", "obj"),
        fontes(89, ASS89)),
    "90": mc(
        "O Texto I é uma imagem do século XIX: homens negros escravizados carregam **barris na cabeça** pelas ruas, ao lado de um homem branco de cartola. O Texto II, da historiadora Mary Karasch, explica que a \"**repugnante tarefa**\" de levar o lixo e os dejetos das casas para as praças e praias cabia ao único escravo da família ou ao de **menor status ou valor**. Todas as noites, os escravos chamados de \"**tigres**\" levavam barris de excremento e lixo pelas ruas do Rio.\n\nA pergunta: a ação representada evidencia uma prática do cotidiano urbano caracterizada pelo quê?",
        "O trabalho mais sujo e humilhante era dado ao escravizado de menor valor, dentro de uma sociedade já dividida entre senhores e escravos. A prática **reiterava as hierarquias sociais**. Resposta **B**.",
        {"A": "A tarefa é chamada de \"repugnante\" e dada ao de menor status: o trabalho braçal era desvalorizado.",
         "C": "Não há nada de sagrado na tarefa.",
         "D": "É o contrário: a prática reforça a exclusão.",
         "E": "O texto não trata de heranças religiosas."},
        "Observe quem faz a tarefa (o escravo \"de menor status\") e como ela é descrita (\"repugnante\"). Isso mostra hierarquia.",
        [rec("santos_ynae", "analise"), rec("desc90", "correta", "Descomplica")],
        [cl(HIS, HISC, "Brasil Império", "Os \"tigres\": escravizados que carregavam dejetos no Rio de Janeiro"),
         cl(HIS, ORG, "Vida urbana", "Escravidão urbana e saneamento no século XIX")],
        "**Objetivo:** relacionar uma prática do cotidiano à estrutura social escravista.\n\n**O que facilita:** as expressões \"repugnante\" e \"menor status ou valor\".\n\n**O que dificulta:** quase nada." + INEP.format(h="H4", d="fácil", n=576),
        "Discuta com a turma quem faz hoje os trabalhos de limpeza urbana e coleta de lixo e como esses trabalhadores são vistos e pagos. Há continuidade com o passado?",
        "O Marco Legal do Saneamento (2020) prevê universalizar água e esgoto até 2033; milhões de brasileiros ainda vivem sem coleta de esgoto.",
        recp("santos_ynae", "obj"),
        fontes(90)),
}

salvar(PROVA, F)

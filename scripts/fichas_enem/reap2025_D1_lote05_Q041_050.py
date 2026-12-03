#!/usr/bin/env python3
"""ENEM 2025, reaplicação (2ª aplicação/PPL), 1º dia (caderno 1, azul): fichas das questões 41 a 50."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D1_CD1"
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
SOC, HIS, FIL = "Sociologia", "História", "Filosofia"
LIT = "Estudo do texto literário"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
FORM = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
SOCC = "Sociologia: conceitos e temas (complemento)"
HP = "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-{n}/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-ppl/dia-1-questao-{n}"

for n in range(41, 51):
    novo(f"hp{n}", f"Resolução comentada da questão {n} (2ª aplicação)", HP.format(n=n), "comentario")
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2025 PPL)", MEM.format(n=n), "comentario")
novo("preconceito_ling", "Preconceito linguístico", "https://pt.wikipedia.org/wiki/Preconceito_lingu%C3%ADstico", "wikipedia")
novo("var_ling", "Variação linguística", "https://pt.wikipedia.org/wiki/Varia%C3%A7%C3%A3o_lingu%C3%ADstica", "wikipedia")
novo("zabe", "Zabé da Loca", "https://pt.wikipedia.org/wiki/Zab%C3%A9_da_Loca", "wikipedia")
novo("pifano", "Pífano", "https://pt.wikipedia.org/wiki/P%C3%ADfaro", "wikipedia")
novo("manual_pr", "Manual de Redação da Presidência da República", "https://pt.wikipedia.org/wiki/Manual_de_Reda%C3%A7%C3%A3o_da_Presid%C3%AAncia_da_Rep%C3%BAblica", "wikipedia")
novo("norma", "Norma-padrão", "https://pt.wikipedia.org/wiki/Norma-padr%C3%A3o", "wikipedia")
novo("baiana", "Baiana de acarajé", "https://pt.wikipedia.org/wiki/Baiana_do_acaraj%C3%A9", "wikipedia")
novo("quebradeiras", "Quebradeiras de coco babaçu", "https://pt.wikipedia.org/wiki/Quebradeiras_de_coco_baba%C3%A7u", "wikipedia")
novo("babacu", "Babaçu", "https://pt.wikipedia.org/wiki/Baba%C3%A7u", "wikipedia")
novo("pop_trad", "Populações tradicionais", "https://pt.wikipedia.org/wiki/Popula%C3%A7%C3%B5es_tradicionais", "wikipedia")
novo("chile19", "Protestos no Chile em 2019–2020", "https://pt.wikipedia.org/wiki/Protestos_no_Chile_em_2019%E2%80%932020", "wikipedia")
novo("plebiscito_cl", "Plebiscito nacional do Chile de 2020", "https://pt.wikipedia.org/wiki/Plebiscito_nacional_do_Chile_de_2020", "wikipedia")
novo("guerra_politica", "Guerra política (inclui o lawfare)", "https://pt.wikipedia.org/wiki/Guerra_pol%C3%ADtica", "wikipedia")
novo("totalitarismo", "Totalitarismo (inclui a tese de Agamben sobre o estado de exceção)", "https://pt.wikipedia.org/wiki/Estado_totalit%C3%A1rio", "wikipedia")
novo("perdao", "Perdão", "https://pt.wikipedia.org/wiki/Perd%C3%A3o", "wikipedia")
novo("desconstrucao", "Desconstrução (Jacques Derrida)", "https://pt.wikipedia.org/wiki/Desconstru%C3%A7%C3%A3o", "wikipedia")
novo("aberdeen", "Bill Aberdeen", "https://pt.wikipedia.org/wiki/Bill_Aberdeen", "wikipedia")
novo("escravidao_br", "Escravidão no Brasil", "https://pt.wikipedia.org/wiki/Escravid%C3%A3o_no_Brasil", "wikipedia")


def ft(n):
    return (HP.format(n=n), MEM.format(n=n))


F = {
    "41": mc(
        "Gilberto Gil comenta o verso \"Que a fé não costuma faiá\", da sua canção \"Andar com fé\". Ele explica que usou **\"faiá\"** de propósito, para **legitimar uma forma popular** de falar \"falhar\", contra a ideia de que só o \"bem falar\" das elites vale. Diz que a frase quase não seria verdadeira se o verbo fosse dito \"corretamente\". E conta que uma campanha de cinto de segurança na Bahia escreveu \"A fé não costuma **falhar**\": ele permitiu, mas achou a correção **desnecessária**.\n\nA pergunta: o que Gil faz nesse comentário?",
        "Gil explica por que a forma não padrão **combina com a canção**: ela traz o jeito de falar do interior, dá autenticidade ao verso e homenageia o linguajar popular. Para ele, corrigir para \"falhar\" tiraria algo da música. Ele **defende a adequação da variedade não padrão na letra**. Resposta **E**.",
        {"A": "Gil menciona a \"hegemonia do bem falar das elites\", mas o foco do comentário é **valorizar** a forma popular, não atacar o modo de falar das elites.",
         "B": "Ele não problematiza a linguagem popular; ele a **valoriza**.",
         "C": "A peça publicitária fez o contrário: trocou a forma popular pela padrão. Gil não aponta desvio nela; acha a correção desnecessária.",
         "D": "Gil autorizou o uso da frase na campanha (\"Eu deixei\"). Ele não contesta o uso da letra fora da música."},
        "Variação linguística no ENEM: a palavra-chave costuma ser **adequação**. Uma forma não é \"certa\" ou \"errada\" em si; ela é adequada ou não ao contexto.",
        [rec("preconceito_ling", "correta"), rec("var_ling", "dica"), rec("mem41", "analise", "Memorize Vestibular"), rec("hp41", "A", "Hplus Medicina")],
        [cl(LP, ASP, CTX, "Variedade não padrão (\"faiá\") adequada à letra de canção"),
         cl(LP, "Estudo do texto argumentativo, seus gêneros e recursos linguísticos", "formas de apresentação de diferentes pontos de vista", "Comentário do autor sobre a própria obra")],
        "**Objetivo:** reconhecer a defesa da adequação de uma variedade não padrão a um contexto artístico.\n\n**O que facilita:** Gil explica sua intenção com clareza.\n\n**O que dificulta:** A usa uma expressão do texto (\"elites\"); C confunde quem fez a correção.\n\n**Dados do INEP:** habilidade H26 (relacionar as variedades linguísticas a situações específicas de uso social); facílima (cerca de 489 pontos).",
        "Ouça \"Andar com fé\" e cante o refrão com \"falhar\" no lugar de \"faiá\". Discuta o que muda no ritmo e no sentido. Depois, procure outras canções com formas populares (\"nóis\", \"pra mode\") e debata a ideia de preconceito linguístico.",
        "Debates sobre \"erros\" de português nas redes sociais costumam ignorar a variação linguística. O livro *Preconceito linguístico*, de Marcos Bagno, é uma referência sobre o tema.",
        recp("preconceito_ling", "var_ling"),
        ft(41)),
    "42": mc(
        "O texto I conta a história de **Zabé da Loca**, da Paraíba: pela pobreza, viveu mais de 20 anos numa gruta (\"loca\"); tocava **pífano** desde os 6 anos; gravou disco, ganhou prêmios e, em Monteiro, criou um projeto em que **ensinou 80 crianças do sertão** a tocar a pequena flauta. O texto II é uma foto dela, já idosa, tocando o pífano.\n\nA pergunta: o que mostra que Zabé se tornou referência artística **e educacional**?",
        "Zabé aprendeu música **fora da escola**, na vida, e transformou esse saber em **ensino**: passou o que sabia para 80 crianças. É a **transferência de um conhecimento musical autodidata** (não formal) para o ensino de um instrumento de sopro. Resposta **A**.",
        {"B": "O saber de Zabé é **popular e tradicional**, não formal (acadêmico).",
         "C": "O pífano é um instrumento da música **popular** nordestina; não se trata de preservar repertório de música formal (erudita).",
         "D": "O texto não fala de método ou proposta pedagógica sistematizada; fala de um projeto em que ela ensinou crianças.",
         "E": "Ela ganhou uma casa na cidade **depois** de ser reconhecida; a mudança não foi a causa da visibilidade."},
        "\"Referência educacional\" pede uma prova de **ensino**. Procure no texto quem ela ensinou e como aprendeu.",
        [rec("zabe", "correta"), rec("pifano", "enunciado"), rec("mem42", "analise", "Memorize Vestibular"), rec("hp42", "D", "Hplus Medicina")],
        [cl(ART, "Produção e recepção de textos artísticos", "Música", "Zabé da Loca: saber musical popular transmitido a crianças"),
         cl(ART, "Produção e recepção de textos artísticos", "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Pífano e cultura popular nordestina")],
        "**Objetivo:** reconhecer a transmissão de saberes populares como valor artístico e educacional.\n\n**O que facilita:** a frase final do texto I (ensinou 80 crianças).\n\n**O que dificulta:** D usa vocabulário pedagógico (\"sistematização\") que parece adequado; B e C trocam popular por formal.\n\n**Dados do INEP:** habilidade H13 (analisar as diversas produções artísticas como meio de explicar diferentes culturas, padrões de beleza e preconceitos); dificuldade mediana (cerca de 567 pontos).\n\n**Observação:** o texto diz que ela tocava \"desde os 6 anos\"; segundo a Wikipédia, aprendeu com o irmão. \"Autodidata\" na alternativa deve ser entendido como aprendizado fora do ensino formal.",
        "Mostre vídeos de bandas de pífanos (como a Banda de Pífanos de Caruaru) e, se possível, construa pífanos com canos de PVC. Discuta mestres e mestras da cultura popular da região dos alunos que ensinam fora da escola.",
        "Zabé da Loca recebeu a Ordem do Mérito Cultural em 2008 e morreu em 2017, em Monteiro (PB). Programas estaduais de reconhecimento de mestres da cultura popular valorizam pessoas como ela.",
        recp("zabe", "pifano"),
        ft(42)),
    "43": mc(
        "Trecho do **Manual de redação da Presidência da República**. Ele diz que o e-mail pode ser **gênero textual**, endereço ou sistema; que, como gênero, **pode ser considerado um documento oficial, assim como o ofício**; por isso, deve-se evitar linguagem incompatível. Fechos como \"Att.\", \"Abraços\" e \"Saudações\" não são oficiais; o padrão é \"Atenciosamente\". A saudação pode ser menos formal, mas o texto deve ser formal.\n\nA pergunta: o texto defende o registro formal no e-mail profissional considerando o quê?",
        "O argumento central é: o e-mail **é um documento oficial**, como o ofício. **\"Portanto\"**, deve seguir a linguagem de documentos oficiais. A formalidade decorre da **institucionalização do e-mail como documento**. Resposta **E**.",
        {"A": "O uso no dia a dia é citado (\"prática comum\"), mas é justamente o que **popularizou** fechos informais; não é a razão da formalidade.",
         "B": "Os três sentidos da palavra são explicados, mas não justificam a formalidade.",
         "C": "O texto fala de fechos e saudações, mas não usa a estrutura do e-mail como argumento.",
         "D": "O texto não discute se o e-mail é aceito nos órgãos públicos; ele parte disso."},
        "Procure o **conectivo de conclusão** (\"portanto\"). O que vem antes dele é a justificativa.",
        [rec("manual_pr", "correta"), rec("norma", "dica"), rec("mem43", "analise", "Memorize Vestibular"), rec("hp43", "A", "Hplus Medicina")],
        [cl(LP, ASP, CTX, "Registro formal em e-mail oficial"),
         cl(LP, "Estudo do texto argumentativo, seus gêneros e recursos linguísticos", "função sociocomunicativa do gênero", "E-mail como documento oficial (Manual de Redação da Presidência)")],
        "**Objetivo:** identificar a justificativa para o uso do registro formal num gênero digital.\n\n**O que facilita:** o \"Portanto\" logo após a comparação com o ofício.\n\n**O que dificulta:** A e D se apoiam em informações reais do texto.\n\n**Dados do INEP:** habilidade H27 (reconhecer os usos da norma-padrão da língua portuguesa nas diferentes situações de comunicação); dificuldade mediana (cerca de 571 pontos).",
        "Peça que os alunos escrevam dois e-mails: um para um amigo e outro para a direção da escola pedindo algo. Compare saudação, fecho e vocabulário. Mostre os fechos recomendados pelo Manual.",
        "A 3ª edição do Manual de redação da Presidência é de 2018. No mercado de trabalho, saber ajustar o registro de e-mails e mensagens profissionais é uma habilidade muito cobrada.",
        recp("manual_pr", "norma"),
        ft(43)),
    "44": mc(
        "Charge de Amarildo com o título **\"Nós, humanos...\"**. Num pódio, o 1º colocado pensa: \"Putz! Não quebrei o recorde!\"; o 2º: \"Eu é que deveria estar ali!\"; o 3º: \"Como eu queria aquela prata!\"; e o 4º, fora do pódio: \"Pô, eu ficaria feliz com um bronzinho!\".\n\nA pergunta: que representação recorrente no esporte de alto rendimento aparece na charge?",
        "**Ninguém está satisfeito**, nem o campeão: cada atleta quer sempre o degrau de cima, e o primeiro quer superar até o recorde. A charge mostra o **desejo de superação constante**, típico do esporte de alto rendimento (e, pelo título, do ser humano). Resposta **B**.",
        {"A": "Os atletas pensam cada um em si; não há esforço coletivo.",
         "C": "Eles **se comparam** com os adversários o tempo todo; não são indiferentes a eles.",
         "D": "Há pensamentos sobre os resultados, mas não uma reflexão equilibrada: todos querem mais.",
         "E": "A charge não fala de condições de treinamento."},
        "Em charges com vários personagens, procure o **padrão comum** entre eles. Aqui: todos querem algo além do que conquistaram.",
        [rec("mem44", "analise", "Memorize Vestibular"), rec("hp44", "D", "Hplus Medicina")],
        [cl(EF, "Estudo das práticas corporais", "o esporte", "Esporte de alto rendimento e busca incessante de superação"),
         cl(EF, "Estudo das práticas corporais", "performance corporal e identidades juvenis", "Pressão por resultados e insatisfação")],
        "**Objetivo:** interpretar a representação do esporte de alto rendimento numa charge.\n\n**O que facilita:** as falas são curtas e seguem o mesmo padrão.\n\n**O que dificulta:** quase nada; D pode atrair por mencionar \"resultados\".\n\n**Dados do INEP:** habilidade H11; facílima (cerca de 474 pontos).",
        "Use a charge para discutir saúde mental de atletas: a pressão por vencer, o caso de atletas olímpicos que falaram publicamente sobre ansiedade. Compare esporte de alto rendimento e esporte de participação (lazer, saúde).",
        "Nos últimos Jogos Olímpicos, atletas de destaque falaram abertamente sobre ansiedade e a pressão por resultados, o que colocou a saúde mental no centro do debate esportivo.",
        [],
        ft(44)),
    "45": mc(
        "Trecho do romance de Nei Lopes. Depois de **iniciada no culto de Aziri Tobôci** (uma divindade de tradição africana), Honorata muda: deixa o \"torpor\", cuida da aparência, veste branco, usa joias e ojá (turbante). A \"quase mendiga\" vira uma bela **baiana de tabuleiro** vendendo acarajé e outros quitutes, e depois quituteira de famílias ricas. A comida baiana chega às mesas dos brancos e ao teatro, e as atrizes vão buscar com Honorata roupas e adornos de baiana.\n\nA pergunta: a mudança de perfil da personagem reflete o quê?",
        "A virada começa com a iniciação religiosa: ao **se ligar às raízes africanas**, Honorata ganha iniciativa, passa a cuidar de si e a se valorizar, e conquista reconhecimento. A **ancestralidade** funciona como caminho para ela **recuperar a autoestima**. Resposta **B**.",
        {"A": "A religião é o ponto de partida da mudança, mas o fragmento descreve a transformação **pessoal** de Honorata, não uma valorização das religiões de matriz africana pela sociedade.",
         "C": "A chegada da Bahia ao teatro aparece no fim, mas é consequência; a pergunta é sobre a mudança da personagem.",
         "D": "A roupa tradicional é um dos sinais da mudança, não o que ela reflete.",
         "E": "A sociedade passa a aceitar a comida baiana, mas isso não explica a mudança de perfil da personagem."},
        "Quando o comando fala de **mudança de um personagem**, procure o **gatilho** dela no texto (aqui, a iniciação no culto) e o que muda **nele**.",
        [rec("baiana", "enunciado"), rec("mem45", "analise", "Memorize Vestibular"), rec("hp45", "A", "Hplus Medicina")],
        [cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Ancestralidade africana e resgate da autoestima da personagem"),
         cl(LP, LIT, "produção literária e processo social", "Baianas de tabuleiro e cultura afro-brasileira no Rio antigo")],
        "**Objetivo:** interpretar a transformação de uma personagem e relacioná-la à ancestralidade.\n\n**O que facilita:** o contraste \"quase mendiga\" × \"bela e perfumada baiana\".\n\n**O que dificulta:** muito vocabulário específico (*ojá*, *abarás*, *camisus*, *balangandãs*) e alternativas que descrevem fatos reais do texto (A, C, D, E). A distinção entre mudança pessoal e mudanças sociais é sutil.\n\n**Dados do INEP:** habilidade H17; difícil (cerca de 664 pontos).",
        "Pesquise com a turma o ofício das baianas de acarajé, reconhecido como patrimônio imaterial. Discuta a relação entre roupa, religião, trabalho e identidade nas baianas.",
        "O ofício das baianas de acarajé é reconhecido como patrimônio imaterial pelo Iphan. Nei Lopes, compositor e escritor, é um dos maiores pesquisadores da cultura afro-brasileira.",
        recp("baiana"),
        ft(45)),
    "46": mc(
        "Texto I: a **\"Ave Maria das quebradeiras\"**, oração adaptada pelas quebradeiras de coco babaçu. A palmeira é tratada como mãe: \"bendito é teu fruto que serve de alimento\", \"santa mãe brasileira\"; e há uma denúncia: \"malditos derruba, queima, devasta\". Texto II: a autora, líder do movimento das quebradeiras, compôs a oração depois de ver uma **palmeira derrubada com motosserra** que, mesmo caída, deixou seu cacho desabrochar.\n\nA pergunta: a cosmovisão ecológica dos textos simboliza a preocupação com o quê?",
        "Para as quebradeiras, o babaçu é **sagrado**: dá alimento, sustento e faz parte do seu modo de vida tradicional. A oração denuncia quem derruba as palmeiras. Proteger o babaçu é proteger a **cultura das comunidades tradicionais** que vivem dele. Resposta **D**.",
        {"A": "Não há menção a indústrias; o sustento vem do extrativismo das quebradeiras.",
         "B": "Rios e contaminação da água não aparecem nos textos.",
         "C": "As quebradeiras vivem do **extrativismo**; o texto não trata de agricultura familiar em extinção.",
         "E": "Pelo contrário: a derrubada das palmeiras (o vaqueiro é quem a encontra) costuma abrir espaço para pasto. A preocupação é contra a devastação, não pela pecuária."},
        "\"Cosmovisão\" é o modo como um grupo vê o mundo. Pergunte: **o que esse grupo considera sagrado** e por quê?",
        [rec("quebradeiras", "correta"), rec("babacu", "enunciado"), rec("pop_trad", "dica"), rec("mem46", "analise", "Memorize Vestibular"), rec("hp46", "E", "Hplus Medicina")],
        [cl(SOC, "Os domínios naturais e a relação do ser humano com o ambiente", "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Quebradeiras de coco babaçu: palmeira sagrada e modo de vida tradicional"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Cosmovisão de comunidades tradicionais extrativistas")],
        "**Objetivo:** relacionar a cosmovisão de um grupo tradicional à preservação de seu modo de vida e do ambiente.\n\n**O que facilita:** a oração e o relato tornam o babaçu claramente sagrado.\n\n**O que dificulta:** a alternativa D usa \"cultura nativa\", termo amplo; o estudante precisa entender que ela inclui o modo de vida das quebradeiras e a vegetação nativa.\n\n**Dados do INEP:** habilidade H1 (interpretar historicamente e/ou geograficamente fontes documentais acerca de aspectos da cultura); fácil (cerca de 573 pontos).",
        "Mostre um mapa da Mata dos Cocais (MA, PI, TO) e apresente as leis do Babaçu Livre, que garantem às quebradeiras o acesso às palmeiras mesmo em terras privadas. Discuta conflitos entre extrativismo e pecuária.",
        "As quebradeiras de coco babaçu foram reconhecidas pelo governo federal como povo tradicional em 2007. Vários municípios têm leis do Babaçu Livre, a primeira delas em Lago do Junco (MA), em 1997.",
        recp("quebradeiras", "babacu", "pop_trad"),
        ft(46)),
    "47": mc(
        "Texto sobre os protestos no **Chile em outubro de 2019**. Começaram com estudantes secundaristas contra o aumento da tarifa do metrô e cresceram até virar um movimento enorme, com mortes e toque de recolher. A principal reivindicação: o fim da **Constituição feita na ditadura de Pinochet**. A questão informa que o resultado foi a convocação de uma **assembleia constituinte**.\n\nA pergunta: o acontecimento mostra a relação entre o quê?",
        "Uma mobilização que começou nas ruas, sem liderança partidária, levou o governo a abrir um processo para **escrever uma nova Constituição**, com plebiscito. O povo nas ruas pressionou e conseguiu mudar a regra mais importante do país por meios democráticos. Isso mostra a relação entre **participação popular e democracia**. Resposta **E**.",
        {"A": "Houve repressão, mas o resultado (constituinte) não se explica pelo liberalismo.",
         "B": "O movimento começou com **estudantes** e virou uma mobilização ampla, não um movimento operário ou sindical.",
         "C": "Os protestos não foram organizados por partidos nem por corporações.",
         "D": "Não há referência a socialismo ou anarquia; a demanda foi institucional (nova Constituição)."},
        "Quando um movimento de rua termina em **mudança institucional** (nova lei, nova Constituição, plebiscito), pense em participação popular e democracia.",
        [rec("chile19", "correta"), rec("plebiscito_cl", "dica"), rec("mem47", "analise", "Memorize Vestibular"), rec("hp47", "A", "Hplus Medicina")],
        [cl(HIS, FORM, "A luta pela conquista de direitos pelos cidadãos", "Protestos no Chile em 2019 e o processo constituinte"),
         cl(HIS, FORM, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Herança institucional da ditadura de Pinochet")],
        "**Objetivo:** relacionar mobilização social e mudança institucional em democracia.\n\n**O que facilita:** o comando já informa o desfecho (assembleia constituinte).\n\n**O que dificulta:** quase nada; as demais alternativas trazem pares de conceitos sem relação com o texto.\n\n**Dados do INEP:** habilidade H10 (reconhecer a dinâmica da organização dos movimentos sociais e a importância da participação da coletividade na transformação da realidade histórico-geográfica); fácil (cerca de 549 pontos).",
        "Monte uma linha do tempo: 1980 (Constituição de Pinochet), 2019 (protestos), 2020 (plebiscito aprova nova Constituição), 2022 e 2023 (as propostas de nova Constituição foram rejeitadas em plebiscito). Discuta o que isso mostra sobre democracia: o povo pode convocar e também recusar.",
        "No plebiscito de 2020, cerca de 78% dos chilenos votaram a favor de uma nova Constituição. Depois, as duas propostas elaboradas foram rejeitadas nas urnas, e a Constituição de 1980, com muitas reformas, segue em vigor.",
        recp("chile19", "plebiscito_cl"),
        ft(47)),
    "48": mc(
        "Dois textos sobre usos do poder:\n- **Texto I**: o **lawfare** é o uso das leis e processos judiciais como **arma** para intimidar ou calar um adversário, com aparência de legalidade, muitas vezes com ajuda da imprensa.\n- **Texto II**: o **estado de exceção** virou forma permanente de governo; a vigilância por algoritmos permite censurar e perseguir quem denuncia, o que acontece também nas **democracias**, não só nos regimes totalitários.\n\nA pergunta: nessas situações, os mecanismos de persuasão são usados para quê?",
        "Nos dois casos, instrumentos que deveriam ser neutros (a lei, a segurança, a informação) são usados para **atingir adversários, calar críticos e manter poder**. Ou seja, servem para **favorecer interesses políticos**. Resposta **C**.",
        {"A": "Os textos não tratam de julgar condutas morais; tratam de perseguição a adversários.",
         "B": "Não há correção de distorções sociais; o texto I diz que os direitos do perseguido são desrespeitados.",
         "D": "Não se busca pacificar divergências, e sim eliminar o adversário.",
         "E": "Não há referência a mudar entendimentos científicos."},
        "Repare nas palavras que mostram **finalidade**: \"calar o adversário\", \"minar a sua credibilidade\", \"perseguição\". Elas apontam para disputa de poder.",
        [rec("guerra_politica", "correta"), rec("totalitarismo", "enunciado"), rec("mem48", "analise", "Memorize Vestibular"), rec("hp48", "B", "Hplus Medicina")],
        [cl(SOC, SOCC, "Poder, Estado e cidadania", "Lawfare e estado de exceção como instrumentos de interesses políticos"),
         cl(SOC, SOCC, "Ciência, tecnologia e sociedade", "Vigilância digital e censura nas democracias")],
        "**Objetivo:** identificar a finalidade política comum a dois mecanismos (lawfare e estado de exceção).\n\n**O que facilita:** o texto I explica claramente o objetivo do lawfare.\n\n**O que dificulta:** o texto II cita autores e conceitos (Hannah Arendt, Snowden, Assange) que podem intimidar, embora não sejam necessários para a resposta.\n\n**Dados do INEP:** habilidade H12 (analisar o papel da justiça como instituição na organização das sociedades); fácil (cerca de 573 pontos).",
        "Apresente os conceitos de lawfare e de estado de exceção com exemplos históricos variados, de diferentes países e espectros políticos. Peça que os alunos identifiquem, em notícias, quando a lei é usada para garantir direitos e quando é usada como arma.",
        "O termo lawfare entrou no vocabulário político brasileiro na última década. Revelações sobre vigilância digital em massa, como as de Edward Snowden em 2013, levaram vários países a discutir leis de proteção de dados, como a LGPD no Brasil.",
        recp("guerra_politica", "totalitarismo"),
        ft(48)),
    "49": mc(
        "Trecho de Jacques Derrida sobre o **perdão**. Ele diz que perdoar **não é esquecer**: exige lembrar o mal sem atenuá-lo. Se só perdoo o que é perdoável, não faço nada que mereça o nome de perdão, porque o perdoável já está perdoado. Daí o paradoxo (aporia): **só se perdoa o imperdoável**. O único perdão possível é o \"perdão impossível\".\n\nA pergunta: esse conceito de perdão pressupõe a necessidade de quê?",
        "Para Derrida, perdão verdadeiro é perdoar o que **não deveria** ser perdoado, lembrando inteiramente o mal sofrido. Quem pode fazer isso é **quem sofreu o mal**. Ou seja, o perdão coloca uma **exigência ética sobre a vítima**: perdoar sem esquecer e sem diminuir o que aconteceu. Resposta **A**.",
        {"B": "O perdão não apaga a culpa: o texto exige lembrar o malfeito \"sem atenuar\".",
         "C": "O texto diz que o perdão vai além do trabalho de reconciliação; não fala em reaproximação imediata.",
         "D": "O perdão de Derrida não depende de reparação; ele vai além de qualquer troca ou compensação.",
         "E": "A palavra \"pecado\" aparece, mas o argumento é filosófico, não religioso."},
        "Diante de um **paradoxo** filosófico, pergunte: **quem** precisa fazer o quê para que o conceito funcione? Aqui, a vítima precisa perdoar o imperdoável.",
        [rec("perdao", "correta"), rec("desconstrucao", "dica"), rec("mem49", "analise", "Memorize Vestibular"), rec("hp49", "D", "Hplus Medicina")],
        [cl(FIL, "Filosofia: períodos e temas (complemento)", "Ética e moral", "Perdão do imperdoável e exigência ética à vítima (Derrida)"),
         cl(FIL, "Filosofia: períodos e temas (complemento)", "Filosofia contemporânea", "Aporia e desconstrução")],
        "**Objetivo:** interpretar um conceito filosófico construído como paradoxo.\n\n**O que facilita:** o texto é curto.\n\n**O que dificulta:** o raciocínio por aporia é contraintuitivo. As alternativas B, C e D descrevem ideias comuns sobre perdão (desculpar, reconciliar, reparar), que o texto justamente afasta. A resposta não está escrita no texto: exige inferir quem é o sujeito do perdão.\n\n**Dados do INEP:** habilidade H23 (analisar a importância dos valores éticos na estruturação política das sociedades); difícil (cerca de 669 pontos).",
        "Proponha um debate: é possível perdoar sem esquecer? Use exemplos históricos de comissões da verdade (África do Sul, Brasil) para discutir a diferença entre perdão, anistia e esquecimento.",
        "Comissões da verdade, como a Comissão Nacional da Verdade no Brasil (2012-2014), trabalham com a ideia de que lembrar o passado é necessário para a reconciliação, tema próximo da reflexão de Derrida.",
        recp("perdao", "desconstrucao"),
        ft(49)),
    "50": mc(
        "Trecho de Emília Viotti da Costa sobre a pressão inglesa contra a escravidão no Brasil: a Inglaterra **financiava publicações abolicionistas**, intensificou a campanha **contra os navios negreiros** e chegou a **invadir águas brasileiras** para perseguir contrabandistas de escravizados.\n\nA pergunta: na segunda metade do século XIX, o que o governo inglês buscava proibir?",
        "A perseguição aos **navios negreiros** mostra o alvo: o **tráfico de africanos escravizados** pelo Atlântico. Em 1845, o Parlamento britânico aprovou o **Bill Aberdeen**, que autorizava a Marinha inglesa a apreender navios negreiros, inclusive em águas brasileiras. Em 1850, o Brasil aprovou a **Lei Eusébio de Queirós**, que reforçou a proibição do tráfico. Resposta **E**.",
        {"A": "A região platina não aparece no texto.",
         "B": "A ação inglesa desrespeitava a soberania brasileira, mas o **objetivo** era acabar com o tráfico, não com a autonomia do Império.",
         "C": "A Inglaterra queria, ao contrário, ampliar seus mercados e capitais; o texto não fala disso.",
         "D": "Exploração de recursos naturais não é mencionada."},
        "Leia com atenção os **alvos** das ações descritas: \"negreiros\" e \"contrabandistas de escravos\" apontam para o **tráfico**.",
        [rec("aberdeen", "correta"), rec("escravidao_br", "dica"), rec("mem50", "analise", "Memorize Vestibular"), rec("hp50", "B", "Hplus Medicina")],
        [cl(HIS, FORM, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Pressão britânica contra o tráfico negreiro (Bill Aberdeen)"),
         cl(HIS, "História: períodos e historiografia (complemento)", "Brasil Império", "Do Bill Aberdeen (1845) à Lei Eusébio de Queirós (1850)")],
        "**Objetivo:** identificar o objetivo da política britânica em relação ao Brasil imperial.\n\n**O que facilita:** as palavras \"negreiros\" e \"contrabandistas de escravos\".\n\n**O que dificulta:** B atrai quem lê \"desrespeito à soberania\" como objetivo, e não como meio.\n\n**Dados do INEP:** habilidade H8 (analisar a ação dos estados nacionais no que se refere à dinâmica dos fluxos populacionais e no enfrentamento de problemas de ordem econômico-social); facílima (cerca de 511 pontos).",
        "Faça uma linha do tempo do fim da escravidão no Brasil: 1831 (Lei Feijó, \"para inglês ver\"), 1845 (Bill Aberdeen), 1850 (Eusébio de Queirós), 1871 (Ventre Livre), 1885 (Sexagenários), 1888 (Lei Áurea). Discuta os interesses econômicos britânicos e a resistência dos escravizados.",
        "Pesquisas recentes sobre o tráfico ilegal após 1831 mostram que centenas de milhares de africanos foram trazidos ao Brasil mesmo com a proibição. O tema aparece em debates sobre reparação histórica.",
        recp("aberdeen", "escravidao_br"),
        ft(50)),
}

salvar(PROVA, F)

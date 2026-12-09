#!/usr/bin/env python3
"""ENEM 2018, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 46 a 55."""
from base import cl, mc, salvar
from r2018reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
PROD = "Características e transformações das estruturas produtivas"
HPER = "História: períodos e historiografia (complemento)"
FPER = "Filosofia: períodos e temas (complemento)"
SCON = "Sociologia: conceitos e temas (complemento)"
GCON = "Geografia: conceitos e população (complemento)"

F = {
    "46": mc(
        "Trecho de Edward Said (*Cultura e política*): no Segundo Congresso Internacional de Ciências Geográficas (Paris, 1875), com a presença do presidente da República, o almirante que fez o discurso inaugural declarou: \"a Providência nos ditou a obrigação de **conhecer e conquistar a terra** [...] A geografia [...] tornou-se a filosofia da terra\".\n\nA pergunta: no contexto histórico apresentado, por que a ciência geográfica era exaltada?",
        "Em 1875 as potências europeias avançavam sobre a África e a Ásia (o neocolonialismo). \"Conhecer e conquistar\" andam juntos: a geografia fazia mapas, levantava recursos, rotas e populações, informações que serviam à dominação. Ela era exaltada pela **catalogação de dados úteis aos propósitos colonialistas**. Resposta **C**.",
        {"A": "Os colonizadores não buscavam preservar a cultura dos povos dominados.",
         "B": "O discurso fala em conquista, não em formação humanitária; a ideia de \"missão civilizadora\" era justificativa da dominação.",
         "D": "A cartografia matemática existia havia séculos; o que o discurso exalta é o uso da geografia para conquistar.",
         "E": "A geografia virava disciplina acadêmica no período, mas o discurso liga sua importância à conquista, não à academia."},
        "Procure no discurso os dois verbos lado a lado: \"conhecer e conquistar\". Para que servia conhecer?",
        recs(46, "A"),
        [cl(GEO, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Geografia a serviço do imperialismo no século XIX"),
         cl(HIS, HPER, "Historiografia e fontes históricas", "Discurso de 1875 como fonte sobre o neocolonialismo")],
        "**Objetivo:** relacionar o desenvolvimento de uma ciência a interesses políticos de seu tempo.\n\n**O que facilita:** a frase \"conhecer e conquistar a terra\".\n\n**O que dificulta:** D e E falam de aspectos reais da história da geografia, mas não do que o texto destaca."
        + inep(46),
        "Mostre um mapa da partilha da África (Conferência de Berlim, 1884-1885) e discuta como as fronteiras foram traçadas por quem conhecia mapas, não os povos.",
        "Fronteiras traçadas na época colonial ainda estão na origem de conflitos na África; o debate sobre devolução de acervos coloniais a países africanos segue em museus europeus.",
        recsp(46),
        fontes(46)),
    "47": mc(
        "Trecho de Alain Demurger (*Os cavaleiros de Cristo*): em Jerusalém havia um hospital para alojar e cuidar de peregrinos cansados ou doentes. Em 1113, o papa Pascoal II fez do **Hospital de Jerusalém** o centro da ordem. \"A **militarização** do Hospital de Jerusalém não diminuiu a vocação caritativa primitiva, mas a fortaleceu.\"\n\nA pergunta: a que fenômeno ocidental o acontecimento se vincula?",
        "Os Hospitalários (Ordem de São João de Jerusalém) eram religiosos que cuidavam de doentes e passaram também a pegar em armas para defender peregrinos e territórios na Terra Santa, como os Templários. São as ordens militares: o **surgimento do monasticismo guerreiro, ocasionado pelas cruzadas**. Resposta **A**.",
        {"B": "A ordem foi centralizada pelo papa em Jerusalém; não houve descentralização do poder da Igreja.",
         "C": "A peste bubônica atingiu a Europa no século XIV, mais de 200 anos depois de 1113.",
         "D": "As ordens mendicantes (franciscanos, dominicanos) surgiram no século XIII e não eram militares.",
         "E": "O texto fala de hospital para peregrinos, não de faculdades de medicina."},
        "Junte duas palavras do texto: \"Hospital\" (vocação religiosa e caridade) + \"militarização\". Monge + guerreiro = ?",
        recs(47, "C"),
        [cl(HIS, HPER, "Idade Média", "Cruzadas e ordens militares (Hospitalários)"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Igreja medieval e monasticismo guerreiro")],
        "**Objetivo:** associar um fato descrito ao contexto das Cruzadas.\n\n**O que facilita:** a data (1113), Jerusalém e a palavra \"militarização\".\n\n**O que dificulta:** é preciso saber o que são as ordens militares; \"hospital\" pode atrair para E. Foi uma questão difícil, segundo os dados do INEP."
        + inep(47),
        "Monte com a turma uma linha do tempo da Idade Média com Cruzadas, ordens militares, ordens mendicantes e peste negra, para evitar confundir os períodos.",
        "A Ordem de Malta, herdeira dos Hospitalários, existe até hoje e atua em ajuda humanitária em vários países.",
        recsp(47),
        fontes(47)),
    "48": mc(
        "Trecho de Pierre Clastres (*A sociedade contra o Estado*): \"A tribo não possui um rei, mas um chefe que não é chefe de Estado\". O chefe não tem autoridade, nem poder de coerção, nem meio de dar ordens; ninguém tem dever de obediência. Sua tarefa é eliminar conflitos, e para isso só dispõe do **prestígio** que a sociedade lhe reconhece e do **uso da palavra**.\n\nA pergunta: o modelo político dessas sociedades contrasta com o do Estado liberal burguês porque se baseia em quê?",
        "Sem poder de mandar, o chefe resolve conflitos convencendo, pela palavra; e a decisão é da própria comunidade, que não obedece a uma autoridade separada. É a **intervenção consensual e a autonomia comunitária**. Resposta **C**.",
        {"A": "Não há imposição nem hierarquia: o chefe não manda.",
         "B": "Não há rei nem soberania monárquica (\"a tribo não possui um rei\").",
         "D": "Mediação jurídica e contrato são marcas do Estado liberal, que o texto contrapõe às tribos.",
         "E": "Impostos são obrigações típicas do Estado; não aparecem no texto."},
        "Liste o que o chefe **não** tem (autoridade, coerção, ordens) e o que ele tem (prestígio, palavra). Qual alternativa combina?",
        recs(48, "E"),
        [cl(SOC, SCON, "Poder, Estado e cidadania", "Sociedades indígenas sem Estado (Pierre Clastres)"),
         cl(SOC, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Chefia indígena baseada em prestígio e palavra")],
        "**Objetivo:** comparar formas de organização política.\n\n**O que facilita:** o texto nega todos os traços de poder coercitivo.\n\n**O que dificulta:** é preciso saber o que caracteriza o Estado liberal (lei, contrato, impostos) para descartar D e E."
        + inep(48),
        "Simule em sala uma decisão sem líder com poder de mando: a turma precisa chegar a um acordo só pela conversa. Depois compare com uma votação com presidente.",
        "Povos indígenas no Brasil mantêm formas próprias de organização e decisão coletiva, reconhecidas pela Constituição de 1988 (art. 231).",
        recsp(48),
        fontes(48)),
    "49": mc(
        "Trecho de Merleau-Ponty (*Elogio da filosofia*): \"O filósofo reconhece-se pela posse inseparável do **gosto da evidência** e do **sentido da ambiguidade**.\" Mesmo os que quiseram construir uma filosofia absolutamente positiva só foram filósofos porque se recusaram \"o direito de se instalar no saber absoluto\". O que caracteriza o filósofo é \"o **movimento** que leva incessantemente do saber à ignorância, da ignorância ao saber\".\n\nA pergunta: como se caracteriza a atividade do filósofo, segundo o texto?",
        "O filósofo busca clareza e rigor (\"gosto da evidência\"), mas não se acomoda: aceita a ambiguidade e continua questionando, num movimento sem fim entre saber e ignorância. A atividade filosófica é **conciliar o rigor da investigação à inquietude do questionamento**. Resposta **D**.",
        {"A": "O texto não fala de método dialético nem de juntar opiniões opostas.",
         "B": "Inatismo (ideias nascidas com a pessoa) não aparece; e o filósofo não se instala na clareza.",
         "C": "O texto nega a verdade imutável e o \"saber absoluto\".",
         "E": "Não se fala de \"princípios fundamentais\" a que o pensamento se ajusta."},
        "O texto fala de duas coisas inseparáveis: \"evidência\" e \"ambiguidade\". Qual alternativa junta uma busca de clareza com uma inquietação?",
        recs(49, "A"),
        [cl(FIL, FPER, "Filosofia contemporânea", "Merleau-Ponty: o filósofo entre evidência e ambiguidade"),
         cl(FIL, FPER, "Teoria do conhecimento", "Recusa do saber absoluto")],
        "**Objetivo:** compreender a concepção de atividade filosófica num texto.\n\n**O que facilita:** a ideia de movimento entre saber e ignorância.\n\n**O que dificulta:** o vocabulário (inatismo, dialético, imutabilidade) das outras alternativas exige algum conhecimento de filosofia para descartar."
        + inep(49),
        "Retome a frase de Sócrates \"só sei que nada sei\" e peça que a turma compare com o movimento \"do saber à ignorância\" do texto.",
        "Em tempos de respostas instantâneas na internet e em ferramentas de inteligência artificial, a atitude filosófica de duvidar e investigar ganha relevância.",
        recsp(49),
        fontes(49)),
    "50": mc(
        "Figura 1: o ônibus da linha \"Cleveland Ave\" exposto num museu (The Henry Ford, nos EUA). Figura 2: foto de Rosa Parks ao lado de Martin Luther King. O ônibus está ligado ao ato de Rosa Parks em 1955: em Montgomery (Alabama), ela se recusou a ceder seu lugar a um passageiro branco, como mandava a lei de segregação.\n\nA pergunta: o veículo virou peça de museu por simbolizar o quê?",
        "A prisão de Rosa Parks levou ao boicote aos ônibus de Montgomery, liderado por Martin Luther King, marco inicial do movimento pelos direitos civis dos negros nos EUA. O ônibus simboliza a **deflagração (início) do movimento por igualdade civil**. Resposta **D**.",
        {"A": "A corrida armamentista é da Guerra Fria, sem ligação com o ato de Rosa Parks.",
         "B": "A dessegregação das escolas foi outra frente da luta, mas o ônibus simboliza o boicote aos transportes.",
         "C": "A questão era racial, não de gênero.",
         "E": "Rosa Parks tinha 42 anos; não se trata de rebeldia juvenil."},
        "Lembre por que Rosa Parks foi presa: o motivo era a cor da pele. Que movimento a prisão dela ajudou a iniciar?",
        recs(50, "C"),
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Rosa Parks e o movimento pelos direitos civis nos EUA"),
         cl(SOC, SCON, "Relações étnico-raciais", "Segregação racial e desobediência civil")],
        "**Objetivo:** reconhecer o valor simbólico de um objeto histórico.\n\n**O que facilita:** Martin Luther King é muito conhecido.\n\n**O que dificulta:** C atrai porque Rosa Parks é mulher; é preciso lembrar que a lei era de segregação racial."
        + inep(50),
        "Discuta outros objetos que viraram símbolo de luta (a cadeira, a bandeira, a camiseta) e peça que a turma escolha um objeto que representaria uma luta atual no Brasil.",
        "O Dia Nacional de Zumbi e da Consciência Negra (20 de novembro) virou feriado nacional em 2024; a luta contra o racismo segue com leis como a de cotas.",
        recsp(50),
        fontes(50)),
    "51": mc(
        "Trecho da *Suma teológica*, de Tomás de Aquino, apresentando o argumento de que a existência de Deus é evidente: a palavra \"Deus\" designa algo tal que não se pode conceber nada maior; o que existe na realidade e no pensamento é maior do que o que existe só no pensamento; logo, Deus, que existe no pensamento, também existe na realidade.\n\nA pergunta: como se caracteriza essa elaboração teórica?",
        "O texto usa um raciocínio lógico, com premissas e conclusão (\"Ora...\", \"Donde se segue...\", \"Por conseguinte...\"), para chegar a uma verdade da fé: a existência de Deus. Isso é **sustentar racionalmente uma doutrina alicerçada na fé**, marca da escolástica, que buscava conciliar fé e razão. Resposta **B**.",
        {"A": "Não há menção a hereges nem defesa contra eles.",
         "C": "As virtudes teologais (fé, esperança e caridade) não são o tema; o tema é a existência de Deus.",
         "D": "Não se interpretam textos sagrados; o argumento é racional.",
         "E": "Não é justificativa pragmática (pela utilidade) nem crença livre de dogmas; parte justamente de um dogma."},
        "Observe as palavras de ligação: \"Ora\", \"Donde se segue\", \"Por conseguinte\". Que tipo de pensamento elas indicam? E qual é a conclusão?",
        recs(51, "E"),
        [cl(FIL, FPER, "Filosofia medieval", "Escolástica: fé e razão em Tomás de Aquino"),
         cl(FIL, FPER, "Lógica e argumentação", "Argumento para a existência de Deus")],
        "**Objetivo:** identificar a relação entre fé e razão na filosofia medieval.\n\n**O que facilita:** os conectores lógicos são evidentes.\n\n**O que dificulta:** o argumento citado é o chamado argumento ontológico, de Santo Anselmo, que na *Suma* aparece como objeção depois criticada por Tomás; a questão, porém, pede só a característica geral (razão a serviço da fé)."
        + inep(51),
        "Peça que a turma monte o argumento do texto em forma de silogismo (premissa 1, premissa 2, conclusão) e discuta se a conclusão decorre das premissas.",
        "O diálogo entre ciência, razão e religião segue em pauta, por exemplo nos encontros entre cientistas e lideranças religiosas sobre clima e ética.",
        recsp(51),
        fontes(51)),
    "52": mc(
        "Texto I, Hobbes (*Leviatã*): no tempo de guerra, \"todo homem é inimigo de todo homem\", e o mesmo vale para quando os homens vivem sem outra segurança além da própria força. Texto II, Rousseau (*Discurso sobre a desigualdade*): não se deve concluir, com Hobbes, que o homem seja naturalmente mau; o estado de natureza era \"o mais próprio à paz\".\n\nA pergunta: os autores divergem, mas sustentam que a igualdade entre os homens se dá em razão de quê?",
        "Os dois são contratualistas: pensam como seria a vida humana antes da sociedade política, no **estado de natureza**. Para Hobbes ele é guerra; para Rousseau, paz. Mas, para ambos, nesse estado original todos são iguais. A igualdade decorre de uma **condição original**. Resposta **D**.",
        {"A": "Nenhum dos dois funda a igualdade no conhecimento.",
         "B": "Não há referência a Deus ou ao transcendente nos trechos.",
         "C": "A igualdade não vem de uma tradição de conhecimento.",
         "E": "Para os contratualistas a política é criação posterior (o contrato), não a origem da igualdade."},
        "Os dois textos falam de um mesmo momento hipotético: antes da sociedade. Como os filósofos chamam esse momento?",
        recs(52, "D"),
        [cl(FIL, FPER, "Filosofia moderna", "Estado de natureza em Hobbes e Rousseau"),
         cl(FIL, ORG, "Revoluções sociais e políticas na Europa Moderna", "Contratualismo")],
        "**Objetivo:** identificar o ponto comum entre dois autores que divergem.\n\n**O que facilita:** os dois trechos falam do estado de natureza.\n\n**O que dificulta:** o enunciado pede a convergência, quando os textos destacam a divergência; o aluno precisa saber o que é estado de natureza."
        + inep(52),
        "Divida a turma em \"hobbesianos\" e \"rousseaunianos\" e peça que imaginem uma ilha sem regras: o que aconteceria? Depois mostre que os dois partem da mesma ideia de igualdade inicial.",
        "Séries e filmes de sobrevivência (sociedades sem Estado depois de catástrofes) retomam a pergunta de Hobbes e Rousseau sobre a natureza humana.",
        recsp(52),
        fontes(52)),
    "53": mc(
        "Trecho de Neil Brenner (\"A globalização como reterritorialização\"): \"Foi-se o tempo\" em que se podia mostrar um mundo econômico organizado em **camadas bem definidas**, com grandes centros ligados a economias vizinhas \"lentas\". Hoje as camadas estão \"mescladas e interpermeadas\": \"**interdependências de curto e longo alcance** não podem mais ser separadas\".\n\nA pergunta: como se explica a maior complexidade dos espaços urbanos contemporâneos?",
        "Na globalização, uma cidade está ligada ao mesmo tempo ao bairro, à região, ao país e ao mundo, e essas escalas se misturam. É a **articulação de redes multiescalares** (que atuam em várias escalas ao mesmo tempo). Resposta **D**.",
        {"A": "A expansão das metrópoles é crescimento em área; o texto fala de ligações entre escalas.",
         "B": "Criar municípios é uma mudança administrativa, sem relação com o texto.",
         "C": "O texto não trata de domínios jurídicos.",
         "E": "Redefinir regiões administrativas não explica a mistura de escalas descrita."},
        "\"Curto e longo alcance\" = local e global. Qual alternativa fala de várias escalas ao mesmo tempo?",
        recs(53, "E"),
        [cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Redes urbanas multiescalares na globalização"),
         cl(GEO, GCON, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Escala geográfica")],
        "**Objetivo:** relacionar globalização e organização das redes urbanas.\n\n**O que facilita:** a ideia de camadas misturadas.\n\n**O que dificulta:** o vocabulário acadêmico do texto e da alternativa correta (\"multiescalares\"). Foi uma questão difícil, segundo os dados do INEP."
        + inep(53),
        "Peça que cada aluno liste de onde vêm cinco objetos que usa no dia e mostre num mapa as escalas (bairro, estado, país, mundo) ligadas a sua rotina.",
        "Cadeias globais de suprimentos mostraram sua interdependência na pandemia e em crises recentes, quando a falta de um componente parou fábricas em vários países.",
        recsp(53),
        fontes(53)),
    "54": mc(
        "Texto I, João de Barros (século XVI): pede que se dê à terra o nome solene que lhe foi posto (Terra de Santa Cruz), sob pena de a cruz acusar os portugueses de serem \"**mais devotos do pau-brasil** que dela\". Texto II, Frei Vicente do Salvador (século XVII): os povoadores, por mais ricos e arraigados que estejam, \"**tudo pretendem levar a Portugal**\"; até os papagaios aprendem a dizer \"papagaio real para Portugal, porque tudo querem para lá\".\n\nA pergunta: a que se relacionavam as críticas desses cronistas à colonização?",
        "Os dois criticam a mesma coisa: os colonos só pensavam em extrair o que a terra dava (pau-brasil, lucros) e mandar para Portugal, sem investir na colônia. A crítica é à **expropriação de riquezas locais**. Resposta **E**.",
        {"A": "Nenhum dos textos fala de trabalho escravo.",
         "B": "Frei Vicente critica justamente a falta de investimento na colônia, não a criação de cidades.",
         "C": "O pau-brasil aparece como símbolo da ganância, não como crítica ao desmatamento.",
         "D": "Os textos não mencionam os indígenas nem suas terras."},
        "O que os portugueses levam, segundo os dois textos? E para onde?",
        recs(54, "C"),
        [cl(HIS, HPER, "Brasil Colônia", "Crítica de cronistas ao caráter exploratório da colonização"),
         cl(HIS, PROD, "Economia agro-exportadora brasileira", "Colônia de exploração e metrópole")],
        "**Objetivo:** identificar a crítica comum em duas fontes coloniais.\n\n**O que facilita:** \"tudo querem para lá\".\n\n**O que dificulta:** A, C e D são temas verdadeiros da colonização, mas não aparecem nos textos."
        + inep(54),
        "Peça que a turma reescreva a frase do papagaio para criticar algo atual (ex.: lucros de mineradoras enviados ao exterior) e discuta a comparação.",
        "O debate sobre o retorno à população local das riquezas extraídas (royalties do petróleo e da mineração) continua presente no Brasil.",
        recsp(54),
        fontes(54)),
    "55": mc(
        "Trecho de Leonardo Padura (*Folha de S.Paulo*, 2014): os soviéticos chegaram a Cuba no início dos anos 1960, aproveitando a hostilidade dos EUA à revolução. Por três décadas mantiveram bases, ajuda militar e sobretudo **apoio econômico que mantinha o país à tona**, mas deixou Cuba com dívida de até US$ 32 bilhões. \"O que era oferecido em nome da solidariedade socialista **tinha um preço definido**.\"\n\nA pergunta: segundo o texto, como eram as relações internas num mesmo bloco durante a Guerra Fria?",
        "Cuba dependia da URSS para sobreviver economicamente e ficou endividada com ela: a \"solidariedade\" tinha preço. Dentro do bloco socialista, os aliados ficavam sob a dependência da superpotência, marcados pela **subordinação à potência hegemônica**. Resposta **C**.",
        {"A": "Cuba não foi neutra; alinhou-se à URSS.",
         "B": "Não há competição comercial entre os dois; há dependência.",
         "D": "O texto não fala de fronteiras.",
         "E": "Não há menção a pesquisas científicas compartilhadas."},
        "Repare na frase final: a ajuda \"tinha um preço definido\". Quem dependia de quem?",
        recs(55, "C"),
        [cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Guerra Fria: Cuba e a dependência da URSS"),
         cl(HIS, ORG, "A atuação dos grupos sociais e os grandes processos revolucionários do século XX", "Revolução Cubana e o bloco socialista")],
        "**Objetivo:** caracterizar as relações entre superpotência e aliados na Guerra Fria.\n\n**O que facilita:** a ideia de dívida e de preço.\n\n**O que dificulta:** pouco; as outras alternativas não têm apoio no texto."
        + inep(55),
        "Compare a relação Cuba-URSS com a de países latino-americanos com os EUA no mesmo período e discuta: havia subordinação nos dois blocos?",
        "Com o fim da URSS, Cuba viveu o \"Período Especial\" de crise nos anos 1990; o país enfrenta hoje grave crise econômica e energética.",
        recsp(55),
        fontes(55)),
}

salvar(PROVA, F)

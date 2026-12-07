#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 56 a 65 (Ciências Humanas).

Q61, Q62, Q63 e Q65: o limite de buscas da sessão acabou antes delas; foram resolvidas duas vezes
por caminhos diferentes (regra 8) e só citam fontes vistas nesta sessão.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D1_CD1"
GEO, HIS, FIL, SOC_D = "Geografia", "História", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
EST = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
GLOB = "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/1dia/enem2022_1dia.pdf"
SEM = ("\n\n**Pesquisa:** não foi possível consultar resoluções publicadas desta questão (limite de buscas da sessão); "
       "a resposta foi conferida duas vezes, pela leitura do texto e pela eliminação das demais alternativas, e bate com o gabarito oficial.")

novo("obj", "Resolução comentada do 1º dia do ENEM 2022 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    56: "critica-contida-no-texto-e-na-figura-evidencia-o-seguinte-aspecto-da-sociedade-contemporarea",
    57: "os-modelos-autoritarios-descritos-no-texto-apontam-para-um-sistema-de-controle-que-se-baseia-noa",
    58: "praticas-religiosas-mencionadas-nos-textos-estao-associadas-respectivamente",
    59: "acao-governamental-descrita-constitui-se-uma-importante-conquista-para-os-pequenos-produtores",
    60: "contrariando-visao-prevalente-sobre-o-impacto-tecnologico-nas-relacoes-humanas-o-texto-revela-que",
    64: "interacao-dinamica-entre-forcas-naturais-citadas-favorece-ocupacao-espaco-geografico-na-m",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
novo("exclusao_digital", "Exclusão digital", "https://pt.wikipedia.org/wiki/Exclus%C3%A3o_digital", "wikipedia")
novo("ufrgs_paa", "Governo federal retoma políticas de segurança alimentar: entenda (UFRGS)", "https://www.ufrgs.br/humanista/2023/03/27/governo-federal-retoma-politicas-de-seguranca-alimentar-entenda/", "artigo")
novo("cedeplar_paa", "Estudo sobre o PAA e a comercialização da agricultura familiar (Cedeplar-UFMG, PDF)", "https://diamantina.cedeplar.ufmg.br/portal/download/diamantina-2024/D20_329.pdf", "artigo")
novo("midia_saude", "Uso de mídia digital e saúde mental", "https://pt.wikipedia.org/wiki/Uso_de_m%C3%ADdia_digital_e_sa%C3%BAde_mental", "wikipedia")


def fontes(n, *extra):
    f = [DESC.format(s=SLUG[n])] if n in SLUG else []
    return tuple(f) + tuple(extra) + (OBJ,)


F = {
    "56": mc(
        "**Texto I:** charge de Cazo. Numa favela de casas amontoadas, alguém pergunta: \"Tá estudando, Júnior?\". E o menino, que segura o celular pendurado numa vara de pescar para fora da janela, responde: \"Calma, tô tentando achar um sinal de wi-fi!\"\n\n**Texto II:** diz que a pandemia não criou os problemas da educação, apenas os mostrou: muitos estudantes não têm internet em casa nem computador; têm celulares com pacotes baratos que não dão para assistir a todas as aulas. E pergunta: dá para escrever um texto ou interagir numa aula pelo celular?\n\nA pergunta: que aspecto da sociedade a crítica evidencia?",
        "Os dois textos mostram estudantes pobres sem condições de acompanhar o ensino remoto: sem internet, sem computador, com sinal precário. A desigualdade que já existia ficou visível. É a **exclusão social**. Resposta **A**.",
        {"B": "É o contrário: a crítica é sobre quem **ficou de fora** do mundo digital.",
         "C": "Não há manifestação cultural em jogo; o tema é acesso ao estudo.",
         "D": "A favela aparece na charge, mas a crítica não é sobre a organização do espaço, e sim sobre a falta de acesso.",
         "E": "Nenhum dos textos fala de valorização do conhecimento; falam das barreiras para estudar."},
        "Quando charge e texto se juntam para criticar algo, procure o **problema comum** aos dois: aqui, estudantes sem acesso.",
        [rec("exclusao_digital", "correta"), rec("desc56", "analise", "Descomplica")],
        [cl(SOC_D, SOCC, "Desigualdade e estratificação social", "Exclusão digital no ensino remoto da pandemia"),
         cl(GEO, EST, GLOB, "Acesso desigual à internet")],
        "**Objetivo:** reconhecer a crítica social comum a uma charge e a um texto acadêmico.\n\n**O que facilita:** o humor da charge é direto e o Texto II explica o problema.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n**Dados do INEP:** habilidade H20 de Ciências Humanas; dificuldade facílima (nota equivalente 482).",
        "Faça um levantamento anônimo na turma sobre como cada um acompanhou as aulas na pandemia (aparelho, internet, espaço em casa). Compare com dados da pesquisa TIC Educação.",
        "Programas de conectividade nas escolas e de distribuição de chips para estudantes foram criados depois da pandemia; a falta de internet de qualidade ainda atinge escolas rurais e periféricas.",
        recp("exclusao_digital", "obj"),
        fontes(56)),
    "57": mc(
        "Em *Vigiar e punir*, Michel Foucault compara dois modelos de controle. O **leproso** era **excluído**: mandado para longe, cercado, misturado numa massa sem diferenças. Já a cidade da **peste** era controlada por um \"policiamento tático meticuloso\", que separava, analisava e vigiava cada indivíduo. \"O grande fechamento por um lado; **o bom treinamento** por outro.\" \"Uma é marcada; a outra, analisada e repartida.\"\n\nA pergunta: em que se baseia o sistema de controle apontado por esses modelos?",
        "O modelo da peste não expulsa: ele **vigia, divide, registra e treina** cada pessoa. Para Foucault, é esse modelo que inspira as instituições modernas (prisão, escola, quartel, fábrica), que controlam pelo **treinamento e pela vigilância**. É a **formação da sociedade disciplinar**. Resposta **A**.\n\n*Sociedade disciplinar* é a sociedade em que o poder atua vigiando e moldando os corpos e comportamentos de cada indivíduo.",
        {"B": "Os dois modelos são de controle rígido; não há flexibilização.",
         "C": "A autoridade não é banida; ao contrário, o poder \"se multiplica, se articula e se subdivide\".",
         "D": "O texto não condena a degradação humana; descreve técnicas de poder.",
         "E": "O poder descrito se espalha em pequenos controles do dia a dia, não numa hierarquia burocrática do Estado."},
        "Repare nas palavras do modelo da peste: \"analisada\", \"repartida\", \"bom treinamento\". Elas descrevem **disciplina**.",
        [rec("desc57", "correta", "Descomplica")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Foucault: da exclusão do leproso à disciplina da peste"),
         cl(SOC_D, SOCC, "Poder, Estado e cidadania", "Vigilância e sociedade disciplinar")],
        "**Objetivo:** reconhecer o conceito de sociedade disciplinar em Foucault.\n\n**O que facilita:** a expressão \"bom treinamento\".\n\n**O que dificulta:** o texto é abstrato; E atrai quem associa poder a Estado e burocracia.\n\n**Dados do INEP:** habilidade H23 de Ciências Humanas; dificuldade difícil (nota equivalente 710).",
        "Peça que a turma liste as formas de vigilância e disciplina da própria escola (chamada, uniforme, horários, câmeras, notas). Discuta: elas excluem ou treinam?",
        "Câmeras de reconhecimento facial em cidades e escolas e o monitoramento de dados pelas plataformas digitais são frequentemente analisados a partir das ideias de Foucault sobre vigilância.",
        recp("obj"),
        fontes(57)),
    "58": mc(
        "**Texto I:** em 1889, as primeiras romarias atraídas pelos milagres da beata Maria de Araújo fizeram de **Juazeiro** um novo **centro religioso**, como Aparecida, Canindé ou Lourdes.\n\n**Texto II:** conta o \"milagre\": a hóstia **sangrou na boca** da beata na capela; o fenômeno se repetiu às quartas e sextas; os paninhos com sangue foram expostos à visitação, e o sangramento foi proclamado milagre **sem a autorização do bispo**.\n\nA pergunta: a que estão associadas, respectivamente, as práticas religiosas dos dois textos?",
        "O Texto I fala da **criação de um lugar sagrado** (Juazeiro vira destino de romarias). O Texto II mostra uma religiosidade vivida pelo povo e pelo padre local, com milagre, relíquias e devoção, **fora do controle da hierarquia** da Igreja (o bispo não autorizou). Isso é o **catolicismo popular**. Resposta **E**.",
        {"A": "Não houve abandono do espiritual; ao contrário, o lugar ganhou força religiosa.",
         "B": "Não há elementos judaicos: hóstia, capela e beata são católicos.",
         "C": "O fenômeno é do fim do século XIX no Ceará; não é cristianismo medieval, nem expansão de fronteiras.",
         "D": "Não há cerimônias ecumênicas (de várias religiões); tudo acontece no catolicismo."},
        "\"Respectivamente\" exige que a primeira parte combine com o Texto I e a segunda com o Texto II. Teste as duas metades separadamente.",
        [rec("desc58", "correta", "Descomplica")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Juazeiro do Norte e o milagre da beata Maria de Araújo"),
         cl(SOC_D, SOCC, "Cultura, identidade e alteridade", "Catolicismo popular e lugares sagrados no Nordeste")],
        "**Objetivo:** relacionar práticas religiosas à criação de espaços sagrados e ao catolicismo popular.\n\n**O que facilita:** os distratores trazem elementos estranhos aos textos (judaizantes, ecumênicas).\n\n**O que dificulta:** o vocabulário das alternativas é rebuscado.\n\n**Dados do INEP:** habilidade H14 de Ciências Humanas; dificuldade fácil (nota equivalente 555).",
        "Mostre fotos da romaria a Juazeiro do Norte e da estátua do Padre Cícero. Discuta a diferença entre religião oficial (hierarquia, dogmas) e religiosidade popular (promessas, romarias, ex-votos).",
        "As romarias a Juazeiro do Norte reúnem centenas de milhares de fiéis por ano; em 2022 o Vaticano abriu caminho para a reconciliação da Igreja com o Padre Cícero.",
        recp("obj"),
        fontes(58)),
    "59": mc(
        "O texto apresenta o **Programa de Aquisição de Alimentos (PAA)**, criado em 2003: o primeiro programa de **compras públicas** voltado só para a **agricultura familiar**, ligado à segurança alimentar. Ele compra produtos de agricultores do Pronaf, incluindo assentados da reforma agrária, sem-terra, quilombolas, extrativistas, atingidos por barragens e indígenas.\n\nA pergunta: por que o programa é uma conquista para os pequenos produtores?",
        "O maior problema do pequeno produtor costuma ser **vender** a produção a um preço justo. Com o PAA, o próprio governo compra os alimentos. O pequeno agricultor passa a ter **comercialização garantida**. Resposta **C**.",
        {"A": "O programa compra alimentos; não trata de tecnologia.",
         "B": "Assentados podem participar, mas o PAA não redistribui terras; compra o que é produzido.",
         "D": "O texto não fala de frete.",
         "E": "Pequenos agricultores não negociam na bolsa de valores; o programa é justamente uma compra direta do governo."},
        "Programa de \"aquisição\" = governo **comprando**. Pergunte: qual é a vantagem de ter um comprador certo?",
        [rec("cedeplar_paa", "correta", "Cedeplar-UFMG"), rec("ufrgs_paa", "analise", "UFRGS"), rec("desc59", "B", "Descomplica")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "PAA: compras públicas da agricultura familiar"),
         cl(GEO, EST, "Diferentes formas de organização da produção", "Agricultura familiar e segurança alimentar")],
        "**Objetivo:** reconhecer o benefício de uma política pública para a agricultura familiar.\n\n**O que facilita:** a expressão \"compras públicas\".\n\n**O que dificulta:** B atrai por causa dos assentados citados no texto.\n\n**Dados do INEP:** habilidade H19 de Ciências Humanas; dificuldade fácil (nota equivalente 579).",
        "Ligue o PAA ao Programa Nacional de Alimentação Escolar, que também compra da agricultura familiar. Peça que os alunos investiguem se a merenda da escola tem produtos de agricultores locais.",
        "Em 2021 o PAA foi substituído pelo programa Alimenta Brasil; em 2023 voltou a se chamar Programa de Aquisição de Alimentos (Lei nº 14.628/2023), dentro das políticas de combate à fome.",
        recp("cedeplar_paa", "ufrgs_paa", "obj"),
        fontes(59)),
    "60": mc(
        "Evgeny Morozov descreve o experimento **FunFit**: cada participante foi ligado a **dois outros membros da comunidade**. Se o participante andasse mais do que o normal (medido pelo celular), **os conhecidos dele** recebiam um pequeno incentivo em dinheiro. O resultado: o esquema foi de **quatro a oito vezes mais eficaz** do que dar o incentivo à própria pessoa.\n\nA pergunta: contrariando a visão de que a tecnologia afasta as pessoas, que função dos celulares o texto revela?",
        "O que funcionou foi a ligação entre as pessoas: cada um se exercitava mais porque o esforço beneficiava os outros. O celular serviu para criar **compromisso mútuo**. É uma função **social, que estimula a reciprocidade por meios digitais**. Resposta **B**.\n\n*Reciprocidade* é a troca mútua: eu faço algo por você, você faz algo por mim.",
        {"A": "O nome \"FunFit\" sugere diversão, mas o efeito descrito vem do vínculo entre as pessoas, não do lazer.",
         "C": "Ninguém virou desenvolvedor; os participantes só usaram o celular para medir a atividade.",
         "D": "Não há venda de produtos no experimento.",
         "E": "Os participantes não aprenderam conteúdos; mudaram um comportamento por causa dos outros."},
        "A pergunta diz \"contrariando a visão prevalente\" (de que o celular isola). A resposta é o oposto disso: o celular **aproximando** pessoas.",
        [rec("midia_saude", "analise"), rec("desc60", "correta", "Descomplica")],
        [cl(SOC_D, SOCC, "Ciência, tecnologia e sociedade", "Tecnologia e reciprocidade: o experimento FunFit"),
         cl(GEO, EST, GLOB, "Usos sociais do celular")],
        "**Objetivo:** reconhecer um uso social da tecnologia que contraria a ideia de isolamento.\n\n**O que facilita:** o desenho do experimento (o prêmio vai para os outros).\n\n**O que dificulta:** A é atraente pelo nome do aplicativo.\n\n**Dados do INEP:** habilidade H20 de Ciências Humanas; dificuldade fácil (nota equivalente 586).",
        "Proponha um desafio de turma: grupos de três em que cada um ganha pontos quando os colegas cumprem uma meta (ler, beber água, caminhar). Depois discutam se a cooperação funcionou melhor que a competição individual.",
        "Morozov é crítico das grandes empresas de tecnologia; o exemplo mostra que o mesmo celular que coleta dados pode também ser usado para fortalecer laços comunitários.",
        recp("obj"),
        fontes(60)),
    "61": mc(
        "A reportagem do *Nexo* diz que a **dublagem** é o novo campo da **inteligência artificial**: há empresas que transpõem as vozes originais dos atores para outros idiomas. A novidade \"reforça a tendência da **automação de postos de trabalho**\", pode facilitar a vida de estúdios e produtoras e, ao mesmo tempo, \"tornar mais **escassas as oportunidades** para dubladores e atores\".\n\nA pergunta: qual é a consequência da mudança tecnológica apresentada?",
        "Quando uma máquina passa a fazer o trabalho de pessoas, essas vagas deixam de existir, não por uma crise passageira, mas por uma mudança na forma de produzir. Isso é o **desemprego estrutural**. Resposta **E**.\n\n*Desemprego estrutural* é o que nasce de mudanças na estrutura da produção (como a automação), e não de uma crise econômica temporária.",
        {"A": "O texto não fala de proteger a economia do país; fala de empregos que somem.",
         "B": "Não há valorização de cultura tradicional; a dublagem humana é que perde espaço.",
         "C": "O texto não trata de formação acadêmica.",
         "D": "Os filmes continuam sendo dublados (pela IA); o que diminui são as vagas para os profissionais, não a arte em si."},
        "Procure no texto a palavra \"automação\": ela quase sempre leva a desemprego estrutural nas questões do ENEM.",
        [],
        [cl(SOC_D, SOCC, "Trabalho e sociedade", "Inteligência artificial na dublagem e automação"),
         cl(GEO, EST, GLOB, "Desemprego estrutural causado por novas tecnologias")],
        "**Objetivo:** relacionar uma inovação tecnológica a uma consequência no mundo do trabalho.\n\n**O que facilita:** o texto cita \"automação de postos de trabalho\" e \"oportunidades mais escassas\".\n\n**O que dificulta:** D pode atrair quem acha que a arte vai acabar.\n\n**Dados do INEP:** habilidade H16 de Ciências Humanas; dificuldade fácil (nota equivalente 536)." + SEM,
        "Peça que os alunos listem profissões que já foram muito afetadas pela automação (cobrador de ônibus, caixa de banco, telefonista) e outras que podem ser afetadas pela inteligência artificial. Discuta que habilidades ficam mais valorizadas.",
        "Em 2023, atores e roteiristas de Hollywood fizeram greve em parte contra o uso de inteligência artificial para reproduzir vozes e imagens; dubladores brasileiros também lançaram campanhas pela regulação da IA.",
        recp("obj"),
        fontes(61)),
    "62": mc(
        "A notícia de outubro de 2021 conta que **Brasil e Argentina** fecharam acordo para reduzir em 10% a **Tarifa Externa Comum (TEC)** do Mercosul. O Brasil queria abrir a economia e controlar a inflação; a Argentina temia prejuízo à sua indústria. O acordo ainda seria apresentado ao **Paraguai e ao Uruguai** para ser formalizado.\n\nA pergunta: que característica do Mercosul explica a necessidade de negociação diplomática para mudar essa tarifa?",
        "A TEC é a tarifa de importação que **todos os membros cobram igual** de produtos vindos de fora do bloco. Ter uma tarifa externa comum é o que define uma **união aduaneira**. Como a tarifa é de todos, nenhum país pode mudá-la sozinho: é preciso negociar e obter o acordo dos demais. Resposta **C**.\n\n*União aduaneira* é a etapa de integração em que, além do livre comércio entre os membros, há uma tarifa comum para o resto do mundo.",
        {"A": "O acordo trata de tarifa de importação de mercadorias, não de circulação de dinheiro.",
         "B": "O Mercosul não tem moeda nem política monetária comum; cada país tem a sua.",
         "D": "A exportação agrícola não explica a necessidade de negociar a tarifa comum.",
         "E": "As leis trabalhistas não são iguais entre os membros e não têm relação com a TEC."},
        "Palavra \"comum\" em \"Tarifa Externa Comum\" = união aduaneira. Tarifa comum só muda com acordo de todos.",
        [],
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Mercosul como união aduaneira e a Tarifa Externa Comum"),
         cl(GEO, EST, GLOB, "Blocos econômicos e negociação de tarifas")],
        "**Objetivo:** relacionar a Tarifa Externa Comum ao estágio de integração do Mercosul.\n\n**O que facilita:** o próprio nome da tarifa (\"comum\").\n\n**O que dificulta:** exige conhecer as etapas de integração (zona de livre comércio, união aduaneira, mercado comum, união econômica); B confunde com a União Europeia.\n\n**Dados do INEP:** habilidade H9 de Ciências Humanas; dificuldade difícil (nota equivalente 682)." + SEM,
        "Monte com a turma uma escada das etapas de integração econômica e localize nela o Nafta/USMCA, o Mercosul e a União Europeia. Simule uma negociação da TEC com quatro grupos representando os países.",
        "O acordo comercial entre Mercosul e União Europeia, negociado por mais de 20 anos, voltou ao centro do debate em 2024-2025; como envolve a tarifa comum, precisa da concordância de todos os membros do bloco.",
        recp("obj"),
        fontes(62)),
    "63": mc(
        "O texto, de uma historiadora, diz que a fome na Itália em 536 teve origem em eventos climáticos, mas teve implicações políticas e econômicas. Nos primeiros séculos da Idade Média, **o auxílio aos famintos fazia parte da gestão pública**, mesmo quando as ações dos governantes eram apresentadas como **piedade e caridade individuais**, como na Gália dos reis merovíngios. Essa aparência de caridade pessoal, diz o texto, vem da **natureza das fontes** do século VI.\n\nA pergunta: a quem cabia o dever de agir diante da fome nessa conjuntura?",
        "O texto afirma que ajudar os famintos era **gestão pública**. No reino merovíngio, quem governava era o **rei**, numa monarquia cristã em que governar incluía proteger o povo; as fontes, escritas por religiosos, apresentavam isso como caridade pessoal do soberano. O dever cabia à **realeza**, pelo conceito de governo da monarquia cristã. Resposta **B**.\n\n*Merovíngios* foram a primeira dinastia de reis francos, na Gália (atual França), entre os séculos V e VIII.",
        {"A": "O texto não fala de nobres protegendo camponeses livres; isso lembra o feudalismo mais tardio.",
         "C": "Os mosteiros praticavam caridade, mas o texto insiste que o auxílio era **gestão pública**, não obra de regras monásticas.",
         "D": "É a alternativa mais tentadora, porque bispos atuavam na vida das cidades. Mas o texto diz que a aparência de caridade individual vem das fontes; o dever era do governo, isto é, do rei.",
         "E": "Corporações de ofício surgem na Baixa Idade Média (séculos XII-XIII); no século VI seriam anacrônicas."},
        "A frase-chave é \"se inscreve no domínio da **gestão pública**\". Pergunte: quem fazia a gestão pública num reino do século VI? O rei.",
        [],
        [cl(HIS, HISC, "Idade Média", "Fome de 536 e ação dos reis merovíngios"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Fontes religiosas que apresentam a ação pública como caridade")],
        "**Objetivo:** identificar, num texto historiográfico, a quem cabia a gestão de uma crise no início da Idade Média.\n\n**O que facilita:** a expressão \"gestão pública\".\n\n**O que dificulta:** foi uma das questões mais difíceis da prova. O texto é denso, mistura caridade e gestão pública, e D (bispos) é muito plausível.\n\n**Dados do INEP:** habilidade H11 de Ciências Humanas; dificuldade dificílima (nota equivalente 754)." + SEM,
        "Discuta com a turma como as fontes moldam o que sabemos do passado: se só monges escreviam, como eles descreveriam as ações de um rei? Compare com a forma como governos de hoje divulgam programas sociais.",
        "Pesquisas sobre o \"ano de 536\", marcado por erupções vulcânicas que escureceram o céu e causaram frio e fome, ganharam destaque como exemplo de como mudanças climáticas afetaram sociedades do passado.",
        recp("obj"),
        fontes(63)),
    "64": mc(
        "O texto, de um livro de geologia, explica que as **forças tectônicas**, movidas pelo calor interno da Terra, geram terremotos, **erupções** e soerguimento de montanhas; e as **forças meteorológicas**, movidas pelo calor do Sol, produzem tempestades, inundações, geleiras e **agentes de erosão**.\n\nA pergunta: a interação entre essas forças favorece a ocupação humana porque forma o quê?",
        "Uma força interna (o vulcanismo) deposita lava e cinzas; as forças externas (chuva, calor, vento) **decompõem** esse material. O resultado são **solos vulcânicos**, em geral muito férteis, que atraem a agricultura e a ocupação humana. No Brasil, a terra roxa vem da decomposição de rochas vulcânicas (basalto). Resposta **A**.",
        {"B": "Dorsais oceânicas são cadeias de montanhas no fundo do mar; não há ocupação humana ali.",
         "C": "Relevos escarpados (encostas muito inclinadas) **dificultam** a ocupação e têm risco de deslizamento.",
         "D": "Superfícies lateríticas (crostas endurecidas de ferro e alumínio) são pouco férteis e ruins para a agricultura.",
         "E": "Dobramentos modernos formam cordilheiras altas (Andes, Himalaia), de difícil ocupação."},
        "A pergunta pede algo que **favorece** a ocupação e que dependa das **duas** forças. Elimine o que é ruim para morar ou plantar (escarpas, montanhas, crostas) e o que fica no fundo do mar.",
        [rec("desc64", "correta", "Descomplica")],
        [cl(GEO, DOM, "Estrutura interna da terra", "Agentes internos e externos e a formação de solos vulcânicos"),
         cl(GEO, DOM, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Solos férteis e ocupação humana")],
        "**Objetivo:** relacionar processos endógenos e exógenos à formação de solos e à ocupação do espaço.\n\n**O que facilita:** a única alternativa que remete a algo bom para a agricultura é A.\n\n**O que dificulta:** E e B também resultam de forças tectônicas e confundem quem não pensa na ocupação humana.\n\n**Dados do INEP:** habilidade H29 de Ciências Humanas; o banco não traz nível de dificuldade nem nota para este item.",
        "Mostre fotos de terra roxa no Paraná e de plantações nas encostas do Vesúvio ou de vulcões da Indonésia. Pergunte por que pessoas vivem perto de vulcões apesar do risco.",
        "Regiões vulcânicas como as da Indonésia e das Filipinas concentram população e agricultura apesar das erupções; o monitoramento vulcânico ajuda a reduzir mortes.",
        recp("obj"),
        fontes(64)),
    "65": mc(
        "A ilustração mostra uma **espiral** que se repete: **lua de mel** (carinho, presentes, promessas, reconciliação) → **tensão** (insultos, humilhação, ameaças, controle, isolamento) → **agressão** (empurrão, tapa, chute, espancamento) → nova lua de mel... A cada volta a espiral sobe e, no **ápice**, aparece uma **cruz** com a palavra **MORTE**.\n\nA pergunta: o ápice da ilustração corresponde a que conduta social?",
        "A espiral representa o **ciclo da violência doméstica** contra a mulher: as fases se repetem e se agravam até o ponto final, a morte. O assassinato de mulheres no contexto da violência doméstica ou por razões de gênero é o **feminicídio**. Resposta **B**.\n\n*Feminicídio* é o homicídio de uma mulher por razões da condição de sexo feminino, como violência doméstica ou menosprezo à mulher; no Brasil, é crime previsto em lei desde 2015.",
        {"A": "\"Cultura do cancelamento\" é a rejeição pública de alguém nas redes sociais; nada a ver com a espiral.",
         "C": "Negacionismo é negar fatos científicos ou históricos; não é o que a ilustração mostra.",
         "D": "A espiral mostra violência que se repete e cresce, não um ato involuntário.",
         "E": "É a armadilha. A antiga tese da \"legítima defesa da honra\" foi usada para justificar assassinatos de mulheres, mas ela é uma **desculpa** do agressor, não a conduta mostrada; o STF a declarou inconstitucional."},
        "Olhe o **topo** da espiral: cruz + \"morte\". Depois leia as fases: é violência de um parceiro contra uma mulher.",
        [],
        [cl(SOC_D, SOCC, "Gênero e sexualidade", "Ciclo da violência doméstica e feminicídio"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Lei Maria da Penha e Lei do Feminicídio")],
        "**Objetivo:** interpretar um infográfico sobre o ciclo da violência contra a mulher.\n\n**O que facilita:** a cruz e a palavra \"morte\" no topo.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova. E pode confundir quem conhece a tese da \"defesa da honra\".\n\n**Dados do INEP:** habilidade H22 de Ciências Humanas; dificuldade na faixa \"para não zerar\" (nota equivalente 420)." + SEM,
        "Use o infográfico para explicar por que muitas vítimas demoram a sair da relação (a fase de lua de mel renova a esperança). Apresente os canais de ajuda: Ligue 180 e Lei Maria da Penha (Lei nº 11.340/2006).",
        "O Brasil registra centenas de feminicídios por ano, segundo o Anuário Brasileiro de Segurança Pública; em 2024, a Lei nº 14.994 aumentou a pena do feminicídio e o tornou crime autônomo.",
        recp("obj"),
        fontes(65)),
}

salvar(PROVA, F)

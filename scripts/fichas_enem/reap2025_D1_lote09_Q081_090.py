#!/usr/bin/env python3
"""ENEM 2025, reaplicação (2ª aplicação/PPL), 1º dia (caderno 1, azul): fichas das questões 81 a 90."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D1_CD1"
SOC, HIS, FIL, GEO = "Sociologia", "História", "Filosofia", "Geografia"
FORM = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
GLOB = "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
HP = "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-{n}/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-ppl/dia-1-questao-{n}"

for n in range(81, 91):
    novo(f"hp{n}", f"Resolução comentada da questão {n} (2ª aplicação)", HP.format(n=n), "comentario")
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2025 PPL)", MEM.format(n=n), "comentario")
novo("mead_livro", "Sexo e Temperamento em Três Sociedades Primitivas (Margaret Mead)", "https://pt.wikipedia.org/wiki/Sexo_e_Temperamento_em_Tr%C3%AAs_Sociedades_Primitivas", "wikipedia")
novo("tchambuli", "Tchambuli", "https://pt.wikipedia.org/wiki/Tchambuli", "wikipedia")
novo("genero", "Gênero (conceito)", "https://pt.wikipedia.org/wiki/G%C3%AAnero", "wikipedia")
novo("oniciencia", "Onisciência (inclui a posição de Agostinho)", "https://pt.wikipedia.org/wiki/Onisci%C3%AAncia", "wikipedia")
novo("agostinho", "Agostinho de Hipona", "https://pt.wikipedia.org/wiki/Agostinho_de_Hipona", "wikipedia")
novo("geopolitica", "Geopolítica", "https://pt.wikipedia.org/wiki/Geopol%C3%ADtica", "wikipedia")
novo("ditadura", "Ditadura militar brasileira", "https://pt.wikipedia.org/wiki/Ditadura_Militar_no_Brasil", "wikipedia")
novo("policarpo", "Policarpo Quaresma (personagem e romance de Lima Barreto)", "https://pt.wikipedia.org/wiki/Policarpo_Quaresma", "wikipedia")
novo("lima_barreto", "Lima Barreto (escritor)", "https://pt.wikipedia.org/wiki/Lima_Barreto_(escritor)", "wikipedia")
novo("encantado", "Encantado (entidade)", "https://pt.wikipedia.org/wiki/Encantado_(entidade)", "wikipedia")
novo("mito_tupi", "Mitologia tupi-guarani (inclui o Curupira)", "https://pt.wikipedia.org/wiki/Mitologia_tupi-guarani", "wikipedia")
novo("lei_feijo", "Lei Feijó (1831) e os \"africanos livres\"", "https://pt.wikipedia.org/wiki/Lei_Feij%C3%B3", "wikipedia")
novo("noticia_falsa", "Notícia falsa", "https://pt.wikipedia.org/wiki/Not%C3%ADcia_falsa", "wikipedia")
novo("desinformacao", "Desinformação", "https://pt.wikipedia.org/wiki/Desinforma%C3%A7%C3%A3o", "wikipedia")
novo("ndb", "Novo Banco de Desenvolvimento (Banco do BRICS)", "https://pt.wikipedia.org/wiki/Novo_Banco_de_Desenvolvimento", "wikipedia")
novo("cupula6", "Sexta cúpula do BRICS (Fortaleza, 2014)", "https://pt.wikipedia.org/wiki/Sexta_c%C3%BApula_do_BRICS", "wikipedia")
novo("exclusao_digital", "Exclusão digital", "https://pt.wikipedia.org/wiki/Exclus%C3%A3o_digital", "wikipedia")
novo("internet_br", "Internet no Brasil", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_da_Internet_no_Brasil", "wikipedia")
novo("latinos", "Latinos e hispânicos (Estados Unidos)", "https://pt.wikipedia.org/wiki/Latinos_e_hisp%C3%A2nicos_(Estados_Unidos)", "wikipedia")
novo("espanhol_eua", "Língua espanhola nos Estados Unidos", "https://pt.wikipedia.org/wiki/Espanhol_nos_estados_Unidos", "wikipedia")


def ft(n):
    return (HP.format(n=n), MEM.format(n=n))


F = {
    "81": mc(
        "Texto sobre a pesquisa de Margaret Mead com os **Tchambuli** (Nova Guiné), nos anos 1930. Lá, as **mulheres** tinham poder nas aldeias, forneciam alimento, pescavam, negociavam e produziam riqueza; os **homens** se dedicavam à arte e à aparência e eram emocionalmente frágeis. Esse padrão era o **inverso** do que se atribuía a homens e mulheres nos Estados Unidos da época.\n\nA pergunta: esses padrões servem de base para qual argumento?",
        "Se o comportamento \"de homem\" e \"de mulher\" muda completamente de uma sociedade para outra, ele **não é determinado pela biologia**. É **aprendido** e definido por cada sociedade. Ou seja, há **práticas estabelecidas pela cultura**. É a base do conceito de **gênero** nas ciências sociais. Resposta **B**.",
        {"A": "Se fosse genética, o padrão seria igual em todas as sociedades humanas.",
         "C": "Mesma lógica: a biologia de homens e mulheres é a mesma nos dois lugares, mas os papéis são opostos.",
         "D": "O texto compara papéis de gênero, não de classe social.",
         "E": "\"Natureza\" é o argumento que a pesquisa justamente contesta."},
        "Quando o mesmo grupo biológico se comporta de modos opostos em sociedades diferentes, a explicação é **cultural**, não natural.",
        [rec("mead_livro", "correta"), rec("tchambuli", "enunciado"), rec("genero", "dica"), rec("mem81", "analise", "Memorize Vestibular"), rec("hp81", "C", "Hplus Medicina")],
        [cl(SOC, SOCC, "Gênero e sexualidade", "Margaret Mead: papéis de gênero como construção cultural"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Relativismo cultural e comparação entre sociedades")],
        "**Objetivo:** reconhecer o argumento antropológico de que papéis de gênero são culturais.\n\n**O que facilita:** a palavra \"inverso\" no texto.\n\n**O que dificulta:** quase nada; A, C e E dizem a mesma coisa (determinação natural) e caem juntas.\n\n**Dados do INEP:** habilidade H11; facílima (cerca de 495 pontos).",
        "Peça que os alunos listem comportamentos considerados \"de menino\" e \"de menina\" na sua infância e discutam de onde vieram essas ideias. Compare com exemplos de outras culturas e épocas (como o uso de saias por homens em algumas sociedades).",
        "A distinção entre sexo e gênero é base de políticas de igualdade e de debates atuais sobre educação. A pesquisa de Mead, de 1935, continua citada, embora também tenha recebido críticas metodológicas de outros antropólogos.",
        recp("mead_livro", "tchambuli", "genero"),
        ft(81)),
    "82": mc(
        "Trecho de Santo Agostinho, *O livre-arbítrio*. Ele não nega que **Deus prevê todos os acontecimentos futuros**, mas afirma que **queremos livremente** o que queremos. Se o que Deus prevê é a nossa vontade, é essa mesma vontade, prevista, que vai se realizar. Logo, há um ato livre, que **Deus vê com antecedência**.\n\nA pergunta: refletindo sobre Deus onisciente e as criaturas, o que o autor sustenta?",
        "Agostinho mantém as duas coisas: Deus **sabe antes** (presciência) e o ser humano **age livremente**. O conhecimento divino vem **antes** do ato no tempo (Deus \"vê esse ato livre com antecedência\"), mas não o força: o que Deus conhece é justamente uma escolha livre. A alternativa que expressa essa relação é a **precedência do conhecimento divino (transcendental) sobre o agir humano**, sem anular a liberdade. Resposta **C**.",
        {"A": "Agostinho não fala de cooperação entre saber divino e conhecimento humano; fala da relação entre saber divino e vontade humana.",
         "B": "O texto não diz que a liberdade **prevalece** sobre os fatos; diz que liberdade e presciência convivem. \"Facticidade\" é um termo da filosofia contemporânea, estranho ao trecho.",
         "D": "\"Conformação\" sugere aceitar passivamente os acontecimentos; o texto afirma a vontade livre.",
         "E": "O texto não trata de \"necessidades inerentes à condição humana\"; trata da relação com o saber de Deus."},
        "No problema \"presciência × liberdade\", a solução de Agostinho é: **saber antes não é causar**. Deus prevê o que você vai escolher livremente.",
        [rec("oniciencia", "correta"), rec("agostinho", "dica"), rec("mem82", "analise", "Memorize Vestibular"), rec("hp82", "B", "Hplus Medicina")],
        [cl(FIL, FILC, "Filosofia medieval", "Agostinho: presciência divina e livre-arbítrio"),
         cl(FIL, FILC, "Ética e moral", "Liberdade da vontade e responsabilidade")],
        "**Objetivo:** compreender a conciliação agostiniana entre a presciência divina e o livre-arbítrio.\n\n**O que facilita:** a última frase (\"Deus vê esse ato livre com antecedência\").\n\n**O que dificulta:** muito. As alternativas usam vocabulário técnico (\"cognição transcendental\", \"facticidade\") e B parece mais \"amigável\" à liberdade, que o texto defende. A correta descreve a relação entre o saber de Deus e o agir humano de modo abstrato.\n\n**Dados do INEP:** habilidade H2 (analisar a produção da memória pelas sociedades humanas); dificílima (cerca de 715 pontos).",
        "Use uma analogia: um professor experiente pode prever que um aluno vai escolher determinada carreira, mas isso não obriga o aluno a escolhê-la. Depois mostre os limites da analogia (Deus, para Agostinho, sabe com certeza) e discuta o problema com a turma.",
        "O debate sobre liberdade e determinação volta hoje em outras formas: algoritmos que \"preveem\" nossas escolhas de consumo, ou a neurociência discutindo o livre-arbítrio.",
        recp("oniciencia", "agostinho"),
        ft(82)),
    "83": mc(
        "Texto de Bertha Becker e Claudio Egler sobre o **projeto geopolítico para a Amazônia nos anos 1970** (ditadura militar). As autoras dizem que ele não foi determinado pela geografia nem se resumiu a ocupar fisicamente o espaço. O marco foi o comando do **vetor científico moderno** para o **controle do tempo e do espaço** pelas Forças Armadas, como condição para construir o Estado-Nação e **modernizar** rapidamente o país.\n\nA pergunta: qual era o objetivo estratégico do projeto?",
        "O texto destaca o uso da **ciência e da tecnologia** (\"vetor científico moderno\") para **controlar o território** (\"controle do tempo e do espaço\"). Na prática: estradas, telecomunicações, mapeamento por radar (projeto RADAM), hidrelétricas, polos de mineração. O objetivo era a **inovação técnica para o domínio territorial**. Resposta **D**.",
        {"A": "O projeto **incentivou** a migração para a Amazônia (\"integrar para não entregar\"); não buscava reduzi-la.",
         "B": "As Forças Armadas comandavam, mas o foco era técnico-científico e territorial, não a modernização bélica para ganhar reconhecimento.",
         "C": "O texto diz que o projeto **não se resumiu** à apropriação física; e o vetor principal era o controle do território, não a produção industrial.",
         "E": "A Amazônia é interior; defesa do litoral não é o tema."},
        "Destaque no texto as palavras que se repetem em sentido: \"vetor **científico**\", \"**controle** do tempo e do espaço\". Elas formam a resposta: técnica + território.",
        [rec("geopolitica", "dica"), rec("ditadura", "correta"), rec("mem83", "analise", "Memorize Vestibular"), rec("hp83", "C", "Hplus Medicina")],
        [cl(GEO, FORM, "Formação territorial brasileira", "Projeto geopolítico militar para a Amazônia: técnica e controle do território"),
         cl(HIS, HISC, "Ditadura militar (1964-1985)", "\"Integrar para não entregar\": ocupação da Amazônia nos anos 1970")],
        "**Objetivo:** identificar o objetivo estratégico do projeto geopolítico militar para a Amazônia.\n\n**O que facilita:** as expressões \"vetor científico\" e \"controle do espaço\".\n\n**O que dificulta:** muito. O texto é denso e acadêmico; B (Forças Armadas → \"bélica\") e C (Amazônia → recursos naturais) são associações automáticas. Foi a questão com a nota mais alta da prova.\n\n**Dados do INEP:** habilidade H28; faixa \"Impossível\" (cerca de 822 pontos).",
        "Apresente obras do período: Transamazônica, projeto RADAM (mapeamento por radar), Zona Franca de Manaus, hidrelétrica de Tucuruí. Peça que os alunos classifiquem cada uma pelo tipo de controle territorial que proporcionava.",
        "O debate sobre soberania e desenvolvimento na Amazônia continua, agora com temas como monitoramento por satélite do desmatamento e exploração de petróleo na foz do Amazonas.",
        recp("geopolitica", "ditadura"),
        ft(83)),
    "84": mc(
        "Trecho de *Triste fim de Policarpo Quaresma*, de Lima Barreto. Policarpo estuda os costumes **tupinambás**. Quando a família e os amigos chegam, ele **não aperta a mão**: começa a **chorar e berrar**. Depois explica que apertar a mão \"não é nosso\": o cumprimento \"nosso\" é chorar ao encontrar os amigos, **como faziam os tupinambás**.\n\nA pergunta: o diálogo remete aos costumes de quem?",
        "Policarpo adota um costume **indígena tupinambá** (chorar como saudação) por acreditar que ele é o verdadeiramente brasileiro. O diálogo remete, portanto, à **cultura indígena**, aqui chamada de \"racionalidade indígena\" (o modo de pensar e agir próprio desses povos). Resposta **E**.",
        {"A": "Não há referência a judaísmo.",
         "B": "O choro não é apresentado como arte, e sim como costume social.",
         "C": "Era domingo, mas o costume não tem relação com a religião católica.",
         "D": "Os amigos estranham, mas o costume não é apresentado como vulgar; é uma prática de outra cultura."},
        "A pista está na fala do personagem: \"era assim que faziam os **tupinambás**\".",
        [rec("policarpo", "correta"), rec("lima_barreto", "dica"), rec("mem84", "analise", "Memorize Vestibular"), rec("hp84", "B", "Hplus Medicina")],
        [cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Policarpo Quaresma e a idealização de costumes tupinambás"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Nacionalismo e busca de uma cultura \"autenticamente brasileira\"")],
        "**Objetivo:** identificar a referência cultural indígena num trecho literário.\n\n**O que facilita:** a palavra \"tupinambás\" aparece duas vezes.\n\n**O que dificulta:** quase nada; a expressão \"racionalidade indígena\" pode estranhar, mas as demais alternativas não têm apoio no texto.\n\n**Dados do INEP:** habilidade H3; facílima (cerca de 479 pontos).",
        "Discuta o nacionalismo de Policarpo: ele quer o tupi como língua oficial e adota costumes tupinambás. Lima Barreto o admira ou ironiza? Ligue com o debate sobre identidade nacional na Primeira República.",
        "A ideia de buscar a identidade brasileira nas culturas indígenas aparece em vários momentos, do Romantismo ao Modernismo (\"Tupi or not tupi\"). Hoje, os próprios povos indígenas reivindicam falar por si sobre suas culturas.",
        recp("policarpo", "lima_barreto"),
        ft(84)),
    "85": mc(
        "Texto sobre a cineasta indígena **Priscila Tapajowara**, de Santarém (PA). Ela lançou a série documental *Ãgawaraitá* (\"encantados\", em **nheengatu**), em que anciãos, curandeiras e rezadeiras falam dos **encantados** (Curupira, Mãe d'Água, Boto), seres que vivem na mata e nos rios e **protegem esses lugares**. Ela aprendeu sobre eles com os avós, e diz que esses espíritos, demonizados pelo cristianismo, são sagrados \"para a gente que é da floresta\".\n\nA pergunta: qual é a origem dos encantados, segundo o texto?",
        "Os encantados vêm das **crenças dos povos da floresta**, transmitidas pelos mais velhos e nomeadas numa língua indígena (nheengatu). São parte da forma como esses povos explicam o mundo e a natureza: a **cosmogonia indígena**. Resposta **C**.",
        {"A": "A tradição iorubá é africana; o texto fala de povos da floresta amazônica.",
         "B": "Não há relação com filosofias orientais.",
         "D": "Os encantados protegem a natureza, mas não nasceram de uma ideologia ambiental moderna; são crenças tradicionais.",
         "E": "O texto opõe essas crenças ao pensamento cristão e \"dos brancos\"; não são cosmologia moderna."},
        "Língua indígena (nheengatu) + anciãos + \"gente da floresta\" → origem **indígena**.",
        [rec("encantado", "correta"), rec("mito_tupi", "dica"), rec("mem85", "analise", "Memorize Vestibular"), rec("hp85", "D", "Hplus Medicina")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Encantados: cosmogonia indígena amazônica"),
         cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Saberes tradicionais e proteção da natureza")],
        "**Objetivo:** identificar a origem indígena de crenças amazônicas.\n\n**O que facilita:** as pistas (nheengatu, \"gente da floresta\").\n\n**O que dificulta:** D atrai porque os encantados protegem a natureza; é preciso separar origem tradicional de ideologia moderna.\n\n**Dados do INEP:** habilidade H30 (avaliar as relações entre preservação e degradação da vida no planeta nas diferentes escalas); facílima (cerca de 497 pontos).",
        "Peça que os alunos coletem, com familiares mais velhos, histórias de seres protetores da mata ou dos rios (Curupira, Caipora, Mãe d'Água, Boto) e comparem as versões. Discuta o papel dessas narrativas na preservação ambiental.",
        "Cineastas e comunicadores indígenas ganharam espaço nos últimos anos, produzindo documentários e conteúdos digitais sobre suas próprias culturas, em vez de serem retratados por outros.",
        recp("encantado", "mito_tupi"),
        ft(85)),
    "86": mc(
        "Texto da historiadora Henrique Espada Lima sobre os **\"africanos livres\"**: uma categoria legal brasileira, inspirada nas experiências britânicas com o trabalho \"livre\" no início do século XIX. Era uma resposta ao **desgosto crescente com a escravidão** e, ao mesmo tempo, à **demanda por trabalho barato e disponível** num mundo capitalista em expansão.\n\nA pergunta: a condição de \"africano livre\" mostra que estava em curso o quê?",
        "Os \"africanos livres\" eram africanos apreendidos do tráfico ilegal (proibido em 1831). Não podiam ser escravizados, mas também não eram livres de verdade: ficavam sob tutela do Estado e eram obrigados a trabalhar por anos, cedidos a particulares ou a obras públicas. Era uma **forma nova** de organizar o trabalho, entre a escravidão e o trabalho livre. Isso mostra uma **reorganização nas relações de produção**. Resposta **A**.",
        {"B": "A categoria era **nova**; não se tratava de manter obrigações já existentes.",
         "C": "A dominação não foi superada: os africanos livres viviam em trabalho compulsório.",
         "D": "O texto não fala de regras empresariais.",
         "E": "Normas sindicais não existiam no período."},
        "Uma **categoria jurídica nova** de trabalhador indica **mudança** na forma de organizar o trabalho, mesmo quando a exploração continua.",
        [rec("lei_feijo", "correta"), rec("mem86", "analise", "Memorize Vestibular"), rec("hp86", "C", "Hplus Medicina")],
        [cl(HIS, FORM, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Africanos livres: nova categoria de trabalho no Império"),
         cl(HIS, PROD, "Diferentes formas de organização da produção", "Transição entre trabalho escravo e trabalho livre")],
        "**Objetivo:** interpretar a categoria \"africano livre\" como sinal de reorganização das relações de trabalho.\n\n**O que facilita:** o texto fala de uma \"invenção\" legal ligada à demanda por trabalho.\n\n**O que dificulta:** o termo \"livre\" pode levar a C; o estudante precisa saber que esses africanos viviam em trabalho forçado.\n\n**Dados do INEP:** habilidade H4 (comparar pontos de vista expressos em diferentes fontes sobre determinado aspecto da cultura); dificuldade mediana (cerca de 648 pontos).",
        "Conte a história de um africano livre documentada em arquivos (o artigo citado parte do baú de um deles, Augusto Mina). Discuta a expressão \"lei para inglês ver\" e o uso posterior da Lei de 1831 por advogados como Luiz Gama.",
        "Pesquisas em arquivos sobre os africanos livres e sobre o tráfico ilegal após 1831 alimentam o debate atual sobre memória e reparação da escravidão no Brasil.",
        recp("lei_feijo"),
        ft(86)),
    "87": mc(
        "Texto do CNJ (Conselho Nacional de Justiça): o Poder Judiciário tem combatido as **fake news**, para que o cidadão saiba que meios de comunicação são confiáveis e para **impedir ou minimizar as consequências nefastas** das notícias falsas. Todos os setores devem criar mecanismos de controle.\n\nA pergunta: essa ação da Justiça representa uma forma de quê?",
        "Notícias falsas podem provocar pânico, violência, ataques a pessoas e instituições e desconfiança nas eleições. Ao combatê-las, a Justiça busca proteger os cidadãos e o funcionamento da sociedade: é uma forma de **garantir a ordem social**. Resposta **A**.",
        {"B": "Não há mudança de regime político; a ação ocorre dentro das instituições existentes.",
         "C": "Não se trata de manter um consenso de opiniões, e sim de combater informações falsas.",
         "D": "O orçamento público não é mencionado.",
         "E": "O texto não trata de economia."},
        "Quando uma instituição age para **evitar consequências nefastas** e proteger a confiança pública, pense em **ordem social**.",
        [rec("noticia_falsa", "correta"), rec("desinformacao", "dica"), rec("mem87", "analise", "Memorize Vestibular"), rec("hp87", "C", "Hplus Medicina")],
        [cl(SOC, SOCC, "Poder, Estado e cidadania", "Judiciário e combate às fake news como garantia da ordem social"),
         cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Desinformação e credibilidade das fontes")],
        "**Objetivo:** reconhecer o papel do Judiciário na proteção da ordem social diante da desinformação.\n\n**O que facilita:** a expressão \"consequências nefastas\".\n\n**O que dificulta:** C pode atrair; é importante distinguir combater mentiras de impor opiniões.\n\n**Dados do INEP:** habilidade H22; facílima (cerca de 513 pontos).",
        "Faça uma oficina de checagem: os alunos recebem três notícias (uma verdadeira, uma falsa, uma enganosa) e verificam fonte, data, autor e outras reportagens. Discuta os limites entre combate à desinformação e liberdade de expressão.",
        "O Tribunal Superior Eleitoral mantém ações de combate à desinformação nas eleições, e o debate sobre responsabilidade das plataformas digitais segue no Congresso e no STF.",
        recp("noticia_falsa", "desinformacao"),
        ft(87)),
    "88": mc(
        "Notícia de 2014 sobre o **Novo Banco de Desenvolvimento do BRICS** (Brasil, Rússia, Índia, China e África do Sul), com capital inicial de US$ 50 bilhões para financiar infraestrutura em **países pobres e emergentes**. Ele é visto como **alternativa ao Banco Mundial e ao FMI** e deve **reduzir a influência dos EUA e da União Europeia**.\n\nA pergunta: como a instituição busca mudar a geopolítica?",
        "Os países do BRICS são economias emergentes do chamado **Sul Global**. Ao criar um banco próprio para financiar outros países emergentes e pobres, sem depender das instituições controladas pelos países ricos do Norte, eles **reforçam a cooperação entre os países do Sul**: a **relação Sul-Sul**. Resposta **B**.",
        {"A": "Um dos objetivos do BRICS é justamente **diminuir** a dependência do dólar.",
         "C": "A ideia é um mundo **multipolar**, com mais centros de poder, e não bipolar.",
         "D": "O banco financia obras; não trata de impostos sobre importados.",
         "E": "Não há objetivo de padronizar a matriz energética dos países."},
        "Relação **Norte-Sul** = países ricos × países em desenvolvimento. Relação **Sul-Sul** = cooperação entre países em desenvolvimento.",
        [rec("ndb", "correta"), rec("cupula6", "enunciado"), rec("mem88", "analise", "Memorize Vestibular"), rec("hp88", "C", "Hplus Medicina")],
        [cl(GEO, FORM, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Banco do BRICS e cooperação Sul-Sul"),
         cl(GEO, PROD, GLOB, "Multipolaridade e alternativas ao FMI e ao Banco Mundial")],
        "**Objetivo:** relacionar a criação do Banco do BRICS à cooperação Sul-Sul.\n\n**O que facilita:** o texto diz que o banco financia países pobres e emergentes.\n\n**O que dificulta:** a expressão \"relação Sul-Sul\" não aparece no texto; quem não conhece o conceito pode marcar C, por pensar em dois blocos (BRICS × EUA/UE).\n\n**Dados do INEP:** habilidade H7; difícil (cerca de 687 pontos).",
        "Mostre um mapa com os membros do BRICS e do Novo Banco de Desenvolvimento e compare com o G7. Discuta: que vantagens um país emergente tem ao buscar financiamento fora do FMI?",
        "O acordo de criação do banco foi assinado em Fortaleza, em 2014. Desde 2023, o banco é presidido pela ex-presidente Dilma Rousseff, e novos países aderiram à instituição.",
        recp("ndb", "cupula6"),
        ft(88)),
    "89": mc(
        "Texto sobre a infraestrutura da internet. Muitas regiões (países africanos, periferias brasileiras) ainda **não têm fibra ótica nem internet fixa**. A oferta segue **desigualdades históricas**: regiões de maior renda são mais bem atendidas. E os **cabos submarinos** se concentram nos EUA, na Europa e no Sudeste Asiático, o que mostra o predomínio econômico desses lugares.\n\nA pergunta: como a internet se insere no mundo globalizado, segundo o texto?",
        "O texto mostra que a internet **não chega a todos da mesma forma**: há regiões muito conectadas e outras quase sem acesso, e isso acompanha a riqueza. A rede funciona como um **sistema de fluxos** (de dados, de informação, de dinheiro) **desiguais**, isto é, **assimétricos**. Resposta **C**.",
        {"A": "O texto não fala de práticas culturais.",
         "B": "A interação cotidiana existe, mas o texto destaca a **desigualdade** de acesso, não o uso diário.",
         "D": "Formação profissional não é mencionada.",
         "E": "Transações comerciais passam pela internet, mas o foco do texto é a distribuição desigual da infraestrutura."},
        "Palavras como \"desigualdades\", \"mais bem atendidas\" e \"predominância\" apontam para **assimetria**.",
        [rec("exclusao_digital", "correta"), rec("internet_br", "dica"), rec("mem89", "analise", "Memorize Vestibular"), rec("hp89", "B", "Hplus Medicina")],
        [cl(GEO, PROD, GLOB, "Internet como rede de fluxos assimétricos: exclusão digital"),
         cl(GEO, "Geografia: conceitos e população (complemento)", "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Redes técnicas e desigualdade socioespacial")],
        "**Objetivo:** reconhecer a desigualdade espacial dos fluxos da globalização na infraestrutura da internet.\n\n**O que facilita:** o texto repete a ideia de desigualdade.\n\n**O que dificulta:** o termo \"assimétricos\" pode ser desconhecido.\n\n**Dados do INEP:** habilidade H19 (reconhecer as transformações técnicas e tecnológicas que determinam as várias formas de uso e apropriação dos espaços rural e urbano); dificuldade mediana (cerca de 592 pontos).",
        "Mostre um mapa de cabos submarinos de internet (há mapas interativos disponíveis na rede) e peça que os alunos identifiquem onde eles se concentram e por onde chegam ao Brasil (Fortaleza é um dos principais pontos). Discuta o acesso à internet na própria comunidade.",
        "A pandemia de covid-19, com aulas remotas, expôs a exclusão digital de milhões de estudantes brasileiros. Políticas de conectividade nas escolas passaram a ser discutidas como direito à educação.",
        recp("exclusao_digital", "internet_br"),
        ft(89)),
    "90": mc(
        "Texto do *El País* sobre um livro que propõe ver os **Estados Unidos como um país latino-americano**. Os estadunidenses aprenderam sua história como se tivesse acontecido só de **leste a oeste** (dos colonos ingleses do Atlântico rumo ao Pacífico). Mas há também um **eixo norte-sul**, que cruza o primeiro. Dar visibilidade a ele é \"inclinar o mapa\" e ver o país de outro ponto de vista.\n\nA pergunta: que inovação na memória estadunidense o texto apresenta?",
        "O eixo \"de baixo para cima\" é a presença que veio **do sul**: a colonização **espanhola** (Flórida, Texas, Califórnia, Novo México), os territórios tomados do México e a imigração latino-americana. A proposta é reconhecer a **influência hispânica** na formação dos EUA, ao lado da tradicional história anglo-saxã. Resposta **C**.",
        {"A": "O texto não fala de arte.",
         "B": "A tradição econômica não é o foco; o foco é a origem cultural e histórica.",
         "D": "A visão anglo-saxã é a **tradicional** (leste-oeste); a inovação é justamente sair dela.",
         "E": "O \"mapa inclinado\" é uma metáfora; o texto não trata de relevo."},
        "Se a história \"oficial\" vai de leste a oeste (colonos ingleses), o eixo **sul-norte** só pode ser a contribuição **latina/hispânica**.",
        [rec("latinos", "correta"), rec("espanhol_eua", "dica"), rec("mem90", "analise", "Memorize Vestibular"), rec("hp90", "D", "Hplus Medicina")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Memória histórica dos EUA e a influência hispânica"),
         cl(HIS, "História: períodos e historiografia (complemento)", "Historiografia e fontes históricas", "Revisão de narrativas históricas nacionais")],
        "**Objetivo:** reconhecer a revisão da memória histórica dos EUA a partir da presença hispânica.\n\n**O que facilita:** o título da reportagem (\"EUA, um país latino-americano\").\n\n**O que dificulta:** a metáfora dos eixos e dos \"fios\" é abstrata; E atrai quem lê \"mapa\" ao pé da letra.\n\n**Dados do INEP:** habilidade H2; difícil (cerca de 664 pontos).",
        "Mostre um mapa dos EUA com nomes de cidades e estados de origem espanhola (Los Angeles, San Francisco, Flórida, Nevada, Colorado) e um mapa do México antes de 1848. Peça que os alunos expliquem por que esses nomes estão ali.",
        "Os hispânicos são o maior grupo minoritário dos Estados Unidos, e o espanhol é a segunda língua mais falada no país. Debates sobre imigração estão no centro da política estadunidense.",
        recp("latinos", "espanhol_eua"),
        ft(90)),
}

salvar(PROVA, F)

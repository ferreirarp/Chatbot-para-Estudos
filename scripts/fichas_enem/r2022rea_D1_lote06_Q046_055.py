#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 46 a 55."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D1_CD1"
SOC, GEO, HIS = "Sociologia", "Geografia", "História"
SOCC = "Sociologia: conceitos e temas (complemento)"
FORM = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
EST = "Características e transformações das estruturas produtivas"
GLOB = "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais"
HISC = "História: períodos e historiografia (complemento)"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
AS = "https://plataformaassaad.com.br/"
GAB = "https://www.educamaisbrasil.com.br/educacao/enem/estao-disponiveis-os-gabaritos-do-enem-ppl-e-da-reaplicacao-2022"

# URLs que apareceram nas buscas desta sessão (Plataforma Assaad, caderno azul do PPL 2022, dia 1)
for n in range(46, 56):
    novo(f"as{n}", f"Questão {n} do caderno azul do ENEM 2022 PPL (dia 1), resolução comentada (Plataforma Assaad)",
         AS + f"questao-{n}-caderno-azul-do-enem-2022-ppl-dia-1/", "comentario")


def fx(n):
    return (AS + f"questao-{n}-caderno-azul-do-enem-2022-ppl-dia-1/", GAB)


F = {
    "46": mc(
        "Trecho de Manuel Castells (*Redes de indignação e esperança*): os movimentos sociais produzem **novos valores e objetivos** e criam novas normas para a vida social. Eles exercem o **contrapoder** por meio de uma **comunicação autônoma, livre do controle de quem detém o poder institucional**.\n\nA pergunta: como se expressa esse contrapoder?",
        "Se os movimentos se organizam **fora** do controle das instituições (Estado, partidos, grandes mídias) e criam suas próprias normas, eles funcionam por redes de iguais, sem hierarquia de cima para baixo. Isso é a adoção de **éticas horizontais**. Resposta **A**.",
        {"B": "Movimentos sociais costumam acolher dissidências, não rejeitá-las; o texto fala em criar novos valores.",
         "C": "Movimentos sociais são, por definição, **estratégias coletivas**.",
         "D": "\"Descrença axiológica\" seria descrer de valores; o texto diz que os movimentos **produzem** novos valores.",
         "E": "O contrapoder se faz **livre** do poder institucional, e não incorporando as convenções do Estado."},
        "Contrapoder em Castells = **redes autônomas** (como as redes sociais nas manifestações de 2011-2013), sem líderes formais: horizontalidade.",
        [rec("as46", "correta", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Movimentos sociais", "Castells: contrapoder e comunicação autônoma em rede"),
         cl(SOC, FORM, "A luta pela conquista de direitos pelos cidadãos", "Horizontalidade dos novos movimentos sociais")],
        "**Objetivo:** interpretar o conceito de contrapoder dos movimentos sociais em rede.\n\n**O que facilita:** a expressão \"livre do controle dos que detêm o poder institucional\".\n\n**O que dificulta:** o vocabulário abstrato das alternativas (axiológicas, dissidências, éticas horizontais) exige conhecer termos de Filosofia e Sociologia. Foi uma questão muito difícil.\n\n**Dados do INEP:** habilidade H13 (analisar a atuação dos movimentos sociais que contribuíram para mudanças ou rupturas em processos de disputa pelo poder); dificílima (cerca de 727 pontos).",
        "Explique o termo \"horizontal\" com um desenho: organograma de empresa (vertical) × rede de pessoas conectadas (horizontal). Depois, discuta exemplos: Primavera Árabe, Occupy, Jornadas de Junho de 2013 no Brasil.",
        "Movimentos convocados por redes sociais, sem líderes formais, seguem aparecendo em protestos pelo mundo, e o papel das plataformas na organização deles é tema de pesquisa e de regulação.",
        recp("as46"), fx(46)),
    "47": mc(
        "Texto sobre o corte de cana: há 15 anos, a média era de 6 toneladas por trabalhador por dia; hoje é de **10 toneladas**. O ritmo foi intensificado para o trabalhador \"ser competitivo\", e **a referência dele passou a ser a máquina**. Para ter esse perfil de trabalhador, as usinas melhoraram a **alimentação** e os **alojamentos**.\n\nA pergunta: como o texto explica as melhorias nas condições de vida do trabalhador?",
        "As melhorias não vêm de bondade nem de lei: o trabalhador precisa comer e descansar melhor **para conseguir cortar mais cana**. As melhorias são explicadas pela **exigência crescente de produtividade**. É o \"paradoxo\" do título. Resposta **D**.",
        {"A": "O texto não fala em distribuição de terras.",
         "B": "Não se fala em mais empregos; ao contrário, cada trabalhador produz mais.",
         "C": "Cortar cana não exige alta qualificação; exige mais esforço físico e rapidez.",
         "E": "Não há menção a leis ou normas trabalhistas novas."},
        "Leia o conector \"**para** terem um trabalhador com esse perfil\": ele mostra a **finalidade** das melhorias.",
        [rec("as47", "correta", "Plataforma Assaad")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Corte de cana: produtividade e condições de trabalho"),
         cl(SOC, SOCC, "Trabalho e sociedade", "Intensificação do trabalho no agronegócio")],
        "**Objetivo:** relacionar mudanças nas condições de trabalho às exigências de produtividade.\n\n**O que facilita:** os números (6 → 10 toneladas) e a frase \"para que o trabalhador seja competitivo\".\n\n**O que dificulta:** C atrai quem associa melhorias de vida a qualificação profissional.\n\n**Dados do INEP:** habilidade H20 (selecionar argumentos favoráveis ou contrários às modificações impostas pelas novas tecnologias à vida social e ao mundo do trabalho); fácil (cerca de 541 pontos).",
        "Calcule com a turma o aumento de produtividade (de 6 para 10 toneladas por dia, cerca de 67% a mais). Depois, discutam o \"paradoxo\": melhorar as condições para exigir mais do corpo do trabalhador.",
        "A mecanização da colheita de cana avançou muito em São Paulo depois da proibição gradual da queima da palha, e órgãos de fiscalização seguem resgatando trabalhadores em condições análogas à escravidão em lavouras.",
        recp("as47"), fx(47)),
    "48": mc(
        "Texto de Luís Carlos Fridman: o mundo do trabalho hoje é marcado pela **especialização flexível**, isto é, a tecnologia da informação é incorporada à produção e a força de trabalho se **adapta** a essas novas circunstâncias. A flexibilidade **possibilita satisfazer** grupos de consumidores cada vez mais diferenciados; a reorganização do capitalismo **permite diversificar produtos** para nichos.\n\nA pergunta: qual é o fundamento do ponto de vista do texto sobre a flexibilidade?",
        "O texto descreve a flexibilidade pelo seu **papel no funcionamento** do sistema: a tecnologia e os trabalhadores se **adaptam** para atender a uma necessidade (consumidores diversificados). Cada parte cumpre uma função para o todo funcionar, sem falar em conflito ou exploração. Essa é uma leitura **funcionalista** do desenvolvimento tecnológico no trabalho. Resposta **B**.",
        {"A": "O texto não explica as mudanças pela cultura (valores, costumes), e sim pela organização produtiva e tecnológica.",
         "C": "Não há ideia de inevitabilidade: o texto usa \"possibilita\" e \"permite\", e não \"obriga\" ou \"determina\".",
         "D": "Uma leitura marxista destacaria conflito de classes e exploração, o que o texto não faz. Além disso, ele fala em flexibilidade, não em transformar o trabalhador em especialista.",
         "E": "O consumo em nichos aparece, mas o texto não segue o método positivista (leis gerais da sociedade, ordem e progresso); o foco é a função da flexibilidade."},
        "Para identificar a **corrente teórica**, observe o vocabulário: \"adaptação\", \"satisfação de demandas\", \"permite\" = funcionamento do sistema (funcionalismo). \"Exploração\", \"classe\" = marxismo.",
        [rec("as48", "correta", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Teoria sociológica clássica", "Leitura funcionalista da especialização flexível"),
         cl(SOC, EST, "Diferentes formas de organização da produção", "Acumulação flexível e produção para nichos de mercado")],
        "**Objetivo:** reconhecer o fundamento teórico de um ponto de vista sobre o trabalho contemporâneo.\n\n**O que facilita:** o texto não tem tom crítico, o que afasta D.\n\n**O que dificulta:** exige conhecer as grandes correntes da Sociologia e notar sutilezas de vocabulário; foi a questão mais difícil da prova (faixa \"impossível\").\n\n**Fonte:** a resolução da Plataforma Assaad indica B e trata a questão como relacionada ao modelo toyotista; a ficha segue o gabarito oficial (B), com explicação própria.\n\n**Dados do INEP:** habilidade H16 (identificar registros sobre o papel das técnicas e tecnologias na organização do trabalho e/ou da vida social); impossível (cerca de 826 pontos).",
        "Monte um quadro com as três correntes clássicas (Durkheim/funcionalismo, Marx/conflito, Weber/ação social) e peça que os alunos reescrevam o texto de Fridman sob a ótica de cada uma.",
        "Aplicativos de entrega e transporte radicalizaram a flexibilidade do trabalho, e o debate sobre a regulação do trabalho por plataformas segue no Congresso e no STF.",
        recp("as48"), fx(48)),
    "49": mc(
        "Charge **\"Uma limpeza indispensável\"**, da revista *O Malho* (1907). Oswaldo Cruz, de uniforme com uma cruz no braço, **penteia** com um pente escrito **\"Delegacia de Higiene\"** a cabeça gigante de um homem rotulada **\"Favella\"**; os moradores caem como **piolhos**. Legenda: \"A Hygiene vai limpar morro da Favella, ao lado da Estrada de Ferro Central. Para isso intimou os moradores a se mudarem em dez dias.\"\n\nA pergunta: como a charge, preconceituosamente, considera a ocupação do morro?",
        "Os moradores são desenhados como **piolhos** a serem tirados com um pente de \"higiene\". A charge apoia a remoção e trata a favela como **risco à saúde e à moral públicas**, típico do discurso higienista do início do século XX. Resposta **A**.",
        {"B": "A charge não associa a favela a revoltas ou agitação política; o foco é a higiene.",
         "C": "Não há menção a segurança nacional ou unidade do país.",
         "D": "Em 1907 a escravidão já tinha sido abolida; a charge não fala em escravos foragidos.",
         "E": "Não há referência a religião."},
        "Em charges do início da República, **higiene**, **limpeza** e **Oswaldo Cruz** remetem à política sanitária e às remoções de cortiços e morros no Rio de Janeiro.",
        [rec("as49", "correta", "Plataforma Assaad")],
        [cl(HIS, HISC, "Brasil República (1889-1930)", "Higienismo e remoção de moradores do morro da Favella (1907)"),
         cl(HIS, FORM, "Vida urbana", "Reformas urbanas e sanitárias no Rio de Janeiro")],
        "**Objetivo:** interpretar uma charge histórica sobre a ação do Estado no espaço urbano.\n\n**O que facilita:** a palavra \"Hygiene\" e a imagem do pente.\n\n**O que dificulta:** pouca coisa; é preciso perceber o preconceito da metáfora dos piolhos.\n\n**Dados do INEP:** habilidade H8 (analisar a ação dos estados nacionais no que se refere à dinâmica dos fluxos populacionais e no enfrentamento de problemas de ordem econômico-social); fácil (cerca de 574 pontos).",
        "Relacione a charge à reforma de Pereira Passos e à Revolta da Vacina (1904). Pergunte: para onde foram os moradores removidos? Ligue a história do morro da Favella (hoje Providência) ao surgimento da palavra \"favela\".",
        "Remoções de comunidades para obras urbanas e megaeventos continuam em debate, assim como o uso de termos que estigmatizam moradores de favelas.",
        recp("as49"), fx(49)),
    "50": mc(
        "Texto: na década de 1960, o governo **João Goulart** tentou fazer de uma vez um conjunto de \"ajustes\" políticos e sociais para **incluir na Nação oficial e na Constituição grupos que a política e a história haviam deixado para trás**, e que a nova conjuntura fazia emergir.\n\nA pergunta: que grupo social surgiu como protagonista político nesse contexto?",
        "As **reformas de base** de Goulart incluíam a **reforma agrária** e a extensão de direitos trabalhistas ao campo (Estatuto do Trabalhador Rural, de 1963). Nessa época, as **Ligas Camponesas** e os sindicatos rurais ganharam força. O grupo \"deixado para trás\" que emergiu foi o dos **trabalhadores rurais**. Resposta **B**.",
        {"A": "Os industriais já tinham peso político desde a Era Vargas; não eram um grupo \"deixado para trás\".",
         "C": "As oligarquias regionais eram grupos tradicionais de poder, não excluídos que emergiam.",
         "D": "Profissionais liberais já participavam da política; não foram o grupo incluído pelas reformas.",
         "E": "Setores católicos atuaram nos dois lados (como nas Marchas da Família contra Goulart), mas não foram o grupo a ser incluído."},
        "Para o governo Goulart (1961-1964), lembre: **reformas de base**, **reforma agrária**, **Ligas Camponesas**. Grupo \"deixado para trás\" = trabalhadores do campo.",
        [rec("as50", "correta", "Plataforma Assaad")],
        [cl(HIS, HISC, "República populista (1945-1964)", "Reformas de base de Goulart e os trabalhadores rurais"),
         cl(HIS, FORM, "A luta pela conquista de direitos pelos cidadãos", "Ligas Camponesas e sindicalização rural")],
        "**Objetivo:** identificar estratégias de inclusão social e o grupo protagonista no governo Goulart.\n\n**O que facilita:** a ideia de grupos \"deixados para trás\".\n\n**O que dificulta:** o texto não cita a reforma agrária; exige conhecimento prévio do período.\n\n**Dados do INEP:** habilidade H25 (identificar estratégias que promovam formas de inclusão social); difícil (cerca de 689 pontos).",
        "Mostre trechos do comício da Central do Brasil (13 de março de 1964) e peça que os alunos listem as reformas anunciadas e os grupos beneficiados. Depois, discuta a reação dos setores conservadores e o golpe de 1964.",
        "A reforma agrária e a CLT só chegaram de forma ampla aos trabalhadores rurais com a Constituição de 1988; conflitos no campo continuam registrados pela Comissão Pastoral da Terra.",
        recp("as50"), fx(50)),
    "51": mc(
        "Texto da CNN Brasil sobre **créditos de carbono**. O Protocolo de Kyoto (1997) criou a possibilidade de um país **compensar suas emissões comprando créditos** de outros. Os créditos vêm de ações que tiram gases do efeito estufa da atmosfera, como recuperar florestas. Uma empresa ou ONG que recupera uma área calcula o CO₂ retirado e **vende esse crédito** a um pecuarista que precisa compensar emissões.\n\nA pergunta: que processo econômico esse sistema representa?",
        "O serviço que uma floresta presta à natureza (absorver carbono) vira um **título que se compra e se vende**. Isso é transformar a natureza em mercadoria: **mercantilização da natureza**. Resposta **E**.",
        {"A": "Cartel é acordo entre empresas para controlar preços; o texto não fala disso.",
         "B": "Monopólio é uma única empresa dominando um mercado; o sistema descrito tem muitos compradores e vendedores.",
         "C": "A compensação **não suprime** a poluição: o pecuarista continua emitindo e apenas paga por uma captura feita em outro lugar.",
         "D": "O texto não trata de legalizar a posse de terras."},
        "Quando algo da natureza (carbono, água, floresta) ganha **preço** e passa a ser **negociado**, a palavra-chave é **mercantilização**.",
        [rec("as51", "correta", "Plataforma Assaad")],
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Mercado de créditos de carbono do Protocolo de Kyoto"),
         cl(GEO, AMB, "Origem e evolução do conceito de sustentabilidade", "Compensação de emissões e mercantilização da natureza")],
        "**Objetivo:** avaliar o significado econômico do mercado de créditos de carbono.\n\n**O que facilita:** o texto descreve compra e venda de créditos.\n\n**O que dificulta:** C atrai quem pensa que o sistema elimina a poluição; é preciso perceber que ele só **compensa**.\n\n**Dados do INEP:** habilidade H30 (avaliar as relações entre preservação e degradação da vida no planeta nas diferentes escalas); difícil (cerca de 671 pontos).",
        "Simule em sala um mercado de carbono: alguns grupos \"emitem\" e outros \"plantam\". Discuta quem ganha e se a poluição realmente diminui.",
        "O Brasil aprovou em 2024 a lei que cria o mercado regulado de carbono (SBCE), e a COP30 foi realizada em Belém em 2025, com o financiamento climático no centro das negociações.",
        recp("as51"), fx(51)),
    "52": mc(
        "Notícia do G1 sobre a morte de **George Floyd**, homem negro de 40 anos, em Minnesota (EUA), depois que um policial branco se ajoelhou em seu pescoço. Nas imagens, Floyd repete: **\"Não consigo respirar\"**. O vídeo causou onda de indignação.\n\nA pergunta: contra o quê os movimentos organizados a partir desse caso pressionaram por ações governamentais?",
        "A violência de um policial branco contra um homem negro, num país com longa história de racismo, motivou protestos do movimento **Black Lives Matter** contra a violência policial e o racismo. O alvo das pressões foi a **discriminação racial**. Resposta **D**.",
        {"A": "A pobreza não é o tema do caso; o foco é a violência racial.",
         "B": "Xenofobia é aversão a estrangeiros; Floyd era cidadão americano.",
         "C": "O caso não envolve divergência política.",
         "E": "Não há elemento religioso no caso."},
        "Leia os marcadores do texto: **homem negro** + **policial branco** → racismo.",
        [rec("as52", "correta", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Relações étnico-raciais", "Caso George Floyd e o movimento Black Lives Matter"),
         cl(SOC, SOCC, "Movimentos sociais", "Mobilizações contra a violência policial e o racismo")],
        "**Objetivo:** relacionar um acontecimento a movimentos sociais de combate ao racismo.\n\n**O que facilita:** o caso teve repercussão mundial e o texto destaca a cor dos envolvidos.\n\n**O que dificulta:** praticamente nada; foi uma das questões mais fáceis da prova (faixa \"para não zerar\").\n\n**Dados do INEP:** habilidade H13 (analisar a atuação dos movimentos sociais que contribuíram para mudanças ou rupturas em processos de disputa pelo poder); cerca de 397 pontos.",
        "Compare o caso George Floyd com dados do Brasil sobre mortes em ações policiais por cor da pele (Anuário Brasileiro de Segurança Pública). Discuta o conceito de racismo estrutural.",
        "O policial Derek Chauvin foi condenado em 2021; no Brasil, o Anuário Brasileiro de Segurança Pública mostra que a maioria das vítimas de intervenções policiais é negra.",
        recp("as52"), fx(52)),
    "53": mc(
        "**Texto I**: um banco central independente isola a política monetária da política; ele é apolítico, com **alvo único de manter a estabilidade de preços**, e tem mais aversão à inflação que a média da sociedade. **Texto II**: discute a votação da autonomia do Banco Central; para os defensores, ela \"blinda\" o banco dos interesses do governo e **pode ajudar a controlar a inflação**; mas o autor questiona: o que é bom para o mercado financeiro não é necessariamente bom para os trabalhadores, o emprego e o crédito.\n\nA pergunta: em que característica do Banco Central autônomo os dois textos se fundamentam?",
        "Mesmo com opiniões diferentes, os dois textos partem da mesma ideia: o objetivo do Banco Central autônomo é **controlar a inflação** (estabilidade de preços). O Texto I elogia isso; o Texto II critica que esse foco esqueça o emprego e a renda. A base comum é o **objetivo das decisões**. Resposta **B**.",
        {"A": "Nenhum dos textos discute de onde vem o dinheiro do banco.",
         "C": "Mandatos dos diretores não são discutidos.",
         "D": "A legitimidade é discutida só de forma indireta no Texto II; não é a base comum.",
         "E": "Quem ocupa os cargos não é discutido."},
        "Em dois textos com **opiniões opostas**, procure o que ambos **aceitam como fato** antes de divergir. Aqui: o banco existe para segurar a inflação.",
        [rec("as53", "correta", "Plataforma Assaad")],
        [cl(SOC, FORM, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Autonomia do Banco Central: controle da inflação × emprego e renda"),
         cl(SOC, SOCC, "Poder, Estado e cidadania", "Instituições econômicas e pontos de vista divergentes")],
        "**Objetivo:** comparar pontos de vista sobre uma instituição econômica.\n\n**O que facilita:** a palavra \"inflação\" aparece nos dois textos.\n\n**O que dificulta:** o vocabulário econômico; e D atrai quem lê o Texto II como questionamento da legitimidade do banco.\n\n**Dados do INEP:** habilidade H14 (comparar diferentes pontos de vista, presentes em textos analíticos e interpretativos, sobre situação ou fatos de natureza histórico-geográfica acerca das instituições sociais, políticas e econômicas); difícil (cerca de 707 pontos).",
        "Explique a taxa Selic e por que juros altos seguram a inflação, mas encarecem o crédito. Divida a turma em dois grupos para defender e criticar a autonomia do Banco Central.",
        "A autonomia do Banco Central foi aprovada pela Lei Complementar 179/2021, e o nível da taxa Selic segue no centro de debates entre governo, mercado e sindicatos.",
        recp("as53"), fx(53)),
    "54": mc(
        "Texto de Ruy Braga (*A rebeldia do precariado*): \"de Seattle a Porto Alegre\", contramovimentos surgem diante da nova onda de mercantilização trazida pela globalização. O aumento da **feminização**, as diferentes formas de **flexibilização** e o aumento da **informalidade** aproximariam os interesses dos trabalhadores do norte e do sul, retomando a **solidariedade internacional**.\n\nA pergunta: qual é o principal objetivo da pauta unificada?",
        "Flexibilização, informalidade e feminização (mulheres em empregos mais mal pagos e instáveis) são formas de **precarização do trabalho**. O que une os trabalhadores do norte e do sul é **combater a precarização do emprego**. Resposta **E**.",
        {"A": "Tráfico de pessoas não é mencionado.",
         "B": "Corrida armamentista não é mencionada.",
         "C": "Movimentos como o Fórum Social Mundial também falam de ambiente, mas o texto trata de trabalho.",
         "D": "Os movimentos de Seattle criticavam a OMC, mas o texto destaca a pauta trabalhista (informalidade, flexibilização), não a rejeição ao comércio em si."},
        "Reconheça o vocabulário do mundo do trabalho: **flexibilização + informalidade + \"precariado\"** = precarização.",
        [rec("as54", "correta", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Trabalho e sociedade", "Precariado e movimentos antiglobalização"),
         cl(SOC, EST, GLOB, "Seattle (1999) e Fórum Social Mundial de Porto Alegre")],
        "**Objetivo:** reconhecer a pauta comum de movimentos sociais internacionais.\n\n**O que facilita:** o título do livro (\"precariado\") e as palavras do texto.\n\n**O que dificulta:** D atrai quem conhece os protestos de Seattle contra a OMC.\n\n**Dados do INEP:** habilidade H10 (reconhecer a dinâmica da organização dos movimentos sociais e a importância da participação da coletividade na transformação da realidade histórico-geográfica); fácil (cerca de 565 pontos).",
        "Explique as referências: protestos contra a OMC em Seattle (1999) e o Fórum Social Mundial em Porto Alegre (2001). Peça que os alunos pesquisem a taxa de informalidade no Brasil (PNAD Contínua) e discutam o que ela significa para quem trabalha.",
        "A informalidade atinge cerca de 4 em cada 10 trabalhadores no Brasil, segundo o IBGE, e o trabalho por aplicativos virou símbolo do \"precariado\" no mundo.",
        recp("as54"), fx(54)),
    "55": mc(
        "Texto sobre a estrutura etária brasileira: o número anual de pessoas que chegam aos **65 anos ou mais** vai aumentar continuamente, com acréscimo médio de mais de 550 mil idosos por ano no primeiro quartel do século XXI e **mais de um milhão por ano entre 2025 e 2050**.\n\nA pergunta: essa dinâmica resulta na expansão do quê?",
        "Na pirâmide etária, os idosos ficam no **topo**. Se a quantidade de idosos cresce ano a ano, o topo da pirâmide se alarga: é o **envelhecimento da população**. Resposta **A**.",
        {"B": "O envelhecimento vem acompanhado de **queda** da fecundidade, não de aumento.",
         "C": "A mortalidade infantil vem **caindo**; e ela não tem a ver diretamente com o número de idosos.",
         "D": "O texto não trata de emprego.",
         "E": "O Brasil não adota política oficial de controle de natalidade; e o texto não fala disso."},
        "Pirâmide etária: **base** = jovens (natalidade); **topo** = idosos (expectativa de vida). Mais idosos → topo mais largo.",
        [rec("as55", "correta", "Plataforma Assaad")],
        [cl(GEO, "Geografia: conceitos e população (complemento)", "População e demografia", "Envelhecimento da população e alargamento do topo da pirâmide"),
         cl(GEO, "Geografia: conceitos e população (complemento)", "População e demografia", "Transição demográfica no Brasil")],
        "**Objetivo:** relacionar dados de crescimento de idosos à forma da pirâmide etária.\n\n**O que facilita:** a ligação direta entre \"65 anos ou mais\" e o topo da pirâmide.\n\n**O que dificulta:** B e C confundem quem não domina a transição demográfica.\n\n**Dados do INEP:** habilidade H8 (analisar a ação dos estados nacionais no que se refere à dinâmica dos fluxos populacionais e no enfrentamento de problemas de ordem econômico-social); fácil (cerca de 545 pontos).",
        "Mostre as pirâmides etárias do Brasil de 1980, 2010 e 2022 (IBGE) lado a lado e peça que os alunos descrevam a mudança na base e no topo. Discuta consequências para a previdência e a saúde.",
        "O Censo 2022 mostrou que a população brasileira está envelhecendo mais rápido do que se previa, com aumento do índice de envelhecimento e queda no número de crianças.",
        recp("as55"), fx(55)),
}

salvar(PROVA, F)

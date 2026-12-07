#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 76 a 85 (Ciências Humanas).

URLs: Poliedro Resolve (lista de links lida no lote 1) e resultados do WebSearch desta sessão.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D1_CD1"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-1-03-11-2024-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2024"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/primeiro-dia/{s}/"
PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D1_CD1.pdf"
SLUG = {
    76: "qual-elemento-da-cultura-contemporanea-se-relaciona-caracteristicas-conceito-de-rizoma",
    77: "o-que-capas-da-revista-travel-brazil-publicadas-entre-1941-e-1944-pelo-departamento-de",
    78: "o-principio-etico-apresentado-no-texto-como-elemento-estruturante-da-vida-em-sociedade-se-traduz",
    79: "eliminacao-para-os-refugiados-tipo-de-fronteira-descrita-no-texto-necessita-de-politicas",
    80: "embora-situados-em-continentes-diferentes-com-praticas-sociais-distintas-russia-e-angola-se",
    81: "na-esfera-de-acao-estado-com-constituicao-de-1988-os-espacos-mencionados-tornaram-se-objeto",
    82: "qual-tipo-de-raciocinio-corresponde-ao-padrao-de-pensamento-exibido-pelo-personagem-texto",
    83: "no-texto-cartografia-e-apresentada-como-um-instrumento-usado-essencialmente-para",
    84: "como-parte-patrimonio-cultural-da-amazonia-o-regatao-foi-fundamental-no-seculo-xix-para",
    85: "qual-problema-de-ambito-nacional-argentino-o-movimento-social-mencionado-expos-ao-mundo",
}
FIL = "Filosofia: períodos e temas (complemento)"
SOC = "Sociologia: conceitos e temas (complemento)"
HIST = "História: períodos e historiografia (complemento)"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"

for n in range(76, 86):
    novo(f"pol{n}", f"Resolução comentada da questão {n} (caderno azul) - Poliedro Resolve", POL.format(n=n), "comentario")
    novo(f"desc{n}", f"Questão {n} da prova azul do 1º dia do ENEM 2024 - Descomplica", DESC.format(s=SLUG[n]), "comentario")
novo("prova24_d1", "Caderno azul do 1º dia do ENEM 2024 (PDF oficial do INEP)", PDF, "dados")
novo("cnn_dif", "Enem 2024: veja as 10 questões mais difíceis do primeiro dia (CNN Brasil)", "https://www.cnnbrasil.com.br/educacao/enem-2024-veja-as-10-questoes-mais-dificeis-do-primeiro-dia/", "artigo")
novo("est_caiu", "Caiu no Enem 2024: confira assuntos que foram temas das questões do exame (Estratégia Vestibulares)", "https://vestibulares.estrategia.com/portal/noticias/caiu-no-enem-2024-confira-assuntos-que-foram-temas-das-questoes-do-exame/", "artigo")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {nivel} (nota equivalente {nota}).{extra}"


def pol(n):
    return POL.format(n=n)


def desc(n):
    return DESC.format(s=SLUG[n])


F = {
    "76": mc(
        "Trecho de **Deleuze e Guattari** (*Mil platôs*) sobre o **rizoma**. Diferente das árvores e raízes, o rizoma **conecta um ponto qualquer a outro ponto qualquer**. Contra os sistemas centrados, de comunicação **hierárquica** e ligações preestabelecidas, o rizoma é um sistema **a-centrado, não hierárquico**, \"sem general\", sem memória organizadora ou autômato central, definido só por uma circulação de estados.\n\nA pergunta: que elemento da cultura contemporânea se relaciona ao rizoma?",
        "Um sistema sem centro, em que qualquer ponto se liga a qualquer outro, lembra as **redes** da cultura contemporânea (como a internet e as redes sociais), onde as conexões se multiplicam em todas as direções. O rizoma se relaciona à **pluralidade de interações**. Resposta **E**.",
        {"A": "O rizoma é o oposto de estrutura fixa: não tem ligações preestabelecidas.",
         "B": "Lógica binária (sim/não, isto/aquilo) lembra a árvore que se divide em dois; o rizoma conecta \"qualquer ponto a qualquer ponto\".",
         "C": "O rizoma não tem \"general\" nem centro de controle.",
         "D": "Cada traço do rizoma \"não remete a traços de mesma natureza\": ele é heterogêneo, não uniforme."},
        "Quando o texto descreve algo **pela negação** (\"sem centro\", \"não hierárquico\", \"sem general\"), as alternativas que afirmam centro, controle ou uniformidade estão erradas. Sobra a que fala de multiplicidade.",
        [rec("desc76", "correta", "Descomplica"), rec("pol76", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Filosofia", FIL, "Filosofia contemporânea", "Rizoma em Deleuze e Guattari"),
         cl("Sociologia", SOC, "Ciência, tecnologia e sociedade", "Redes descentralizadas na cultura contemporânea")],
        "**Objetivo:** relacionar um conceito filosófico contemporâneo a fenômenos culturais (H20).\n\n**O que facilita:** as negações do texto eliminam A, B, C e D.\n\n**O que dificulta:** o texto é abstrato e o termo \"rizoma\" é pouco conhecido.\n\n" + inep("H20", "fácil", 569),
        "Mostre a imagem de uma árvore genealógica (hierárquica) e a de um mapa de conexões de uma rede social. Peça que os alunos digam qual se parece com o rizoma e por quê.",
        "A organização em rede de movimentos sociais e comunidades *online*, sem liderança central, é frequentemente descrita com a imagem do rizoma.",
        recp("desc76", "pol76"),
        (desc(76), pol(76), PDF)),
    "77": mc(
        "Três capas da revista ***Travel in Brazil***, publicada em inglês entre 1941 e 1944 pelo **DIP** (Departamento de Imprensa e Propaganda do Estado Novo):\n- uma mulher sorridente com turbante, colares e pulseiras, com figuras de carnaval ao fundo;\n- um **gaúcho** a cavalo, de chapéu e poncho;\n- três figuras com roupas regionais de couro e chapéus, estilizadas, num cenário rural.\n\nA pergunta: o que essas capas evidenciam?",
        "Uma revista oficial, em inglês, feita para mostrar o Brasil a estrangeiros, escolhe como capa **tipos regionais simplificados** (a baiana do carnaval, o gaúcho, o vaqueiro). Isso cria uma imagem padronizada e exótica do país: são **estereótipos da cultura nacional**, usados como propaganda do Estado Novo. Resposta **A**.",
        {"B": "As capas não mostram trabalho explorado nem pobreza; mostram figuras festivas e idealizadas.",
         "C": "O que as capas mostram são tipos regionais idealizados; não há uma mensagem de preconceito racial explícito nas imagens.",
         "D": "O DIP também fazia censura, mas as **capas** são peças de propaganda, não mostram censura.",
         "E": "Não há fábricas, máquinas ou cidades industriais nas capas; o Brasil aparece rural e festivo."},
        "Em questões com imagens de propaganda oficial, pergunte: **que Brasil** a imagem quer vender, e para quem? Aqui: um Brasil de tipos regionais, para turistas estrangeiros.",
        [rec("desc77", "correta", "Descomplica"), rec("pol77", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", HIST, "Era Vargas", "Propaganda do DIP e a revista Travel in Brazil"),
         cl("Sociologia", SOC, "Cultura, identidade e alteridade", "Estereótipos regionais na construção da identidade nacional")],
        "**Objetivo:** analisar imagens de propaganda estatal (H21).\n\n**O que facilita:** as figuras são claramente tipos regionais.\n\n**O que dificulta:** D atrai quem lembra que o DIP fazia censura; mas a pergunta é sobre o que as capas mostram.\n\n" + inep("H21", "para não zerar", 398),
        "Compare as capas com propagandas turísticas atuais do Brasil no exterior. Quais estereótipos persistem? Discuta o papel do DIP na construção de símbolos nacionais (samba, futebol, mestiçagem).",
        "Campanhas de turismo e a imagem do Brasil no exterior ainda são debatidas por reforçarem estereótipos ligados ao carnaval e à sensualidade.",
        recp("desc77", "pol77"),
        (desc(77), pol(77), PDF)),
    "78": mc(
        "Texto sobre a **regra de ouro**, \"trate os outros como gostaria de ser tratado\": um dos princípios morais mais presentes, expresso em quase todas as tradições religiosas e comentado por quase todos os filósofos morais.\n\nA pergunta: que formulação teórica traduz esse princípio como estruturante da vida em sociedade?",
        "A regra de ouro pede que eu avalie minha ação **como se ela valesse para todos**, inclusive para mim. A formulação filosófica mais próxima é o **imperativo categórico** de Kant: \"age apenas segundo uma máxima tal que possas ao mesmo tempo querer que ela se torne lei universal\". Os dois princípios têm em comum a **universalização** e a reciprocidade, sem depender das consequências. Resposta **B**.",
        {"A": "A ética teleológica (como a de Aristóteles) parte de um fim, a felicidade; a regra de ouro não fala de fim a atingir.",
         "C": "O utilitarismo julga ações pelas **consequências** (maior felicidade para o maior número); a regra de ouro não calcula resultados.",
         "D": "\"Secularização inautêntica\" não é uma teoria ética conhecida que traduza a regra de ouro.",
         "E": "Consequencialismo é o mesmo grupo do utilitarismo: julga pelos resultados, não pela reciprocidade da regra."},
        "Para separar teorias éticas: **deontológica/Kant** = dever e universalização; **utilitarista/consequencialista** = resultados; **teleológica/Aristóteles** = finalidade (felicidade). A regra de ouro fala de reciprocidade universal.",
        [rec("desc78", "correta", "Descomplica"), rec("pol78", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Filosofia", FIL, "Ética e moral", "Regra de ouro e imperativo categórico"),
         cl("Filosofia", FIL, "Filosofia moderna", "Ética deontológica de Kant")],
        "**Objetivo:** relacionar um princípio moral popular a uma teoria ética (H23).\n\n**O que facilita:** quem conhece a fórmula da lei universal de Kant percebe a semelhança.\n\n**O que dificulta:** exige conhecer várias teorias éticas pelo nome; C e E atraem quem associa \"vida em sociedade\" a bem-estar coletivo. Uma das mais difíceis da prova segundo o INEP.\n\n**Observação para o professor:** o próprio Kant, numa nota da *Fundamentação da metafísica dos costumes*, diferenciou seu imperativo da regra de ouro, que considerava insuficiente como princípio. A questão aproxima os dois pelo traço comum da universalização; vale discutir essa nuance com turmas avançadas.\n\n" + inep("H23", "dificílima", 724),
        "Monte um quadro comparando Kant, utilitarismo e Aristóteles diante de um mesmo dilema (mentir para salvar alguém). Depois, aplique a regra de ouro ao caso e veja com qual teoria ela se parece.",
        "Debates sobre ética em inteligência artificial e em políticas públicas costumam opor raciocínios baseados em regras universais e em consequências.",
        recp("desc78", "pol78", "cnn_dif"),
        (desc(78), pol(78), PDF)),
    "79": mc(
        "Trecho sobre **refugiados no Brasil**: o acolhimento de refugiados pelos Estados se apoia numa **fronteira entre inclusão e exclusão**, admissão e rejeição, desejáveis e indesejáveis; ao mesmo tempo, isso gera **vulnerabilidade, indefinição e incerteza** a esses migrantes forçados.\n\nA pergunta: para eliminar esse tipo de fronteira, que políticas públicas são necessárias?",
        "A \"fronteira\" do texto não é só física: é a separação entre quem é aceito e quem fica à margem. Para superá-la, o refugiado precisa ter acesso a documentos, trabalho, moradia, escola, saúde, ou seja, ser **incluído na vida econômica e social** do país. São necessárias políticas de **integração socioeconômica**. Resposta **E**.",
        {"A": "Planejamento familiar não tem relação com a situação de exclusão descrita.",
         "B": "Segregar territorialmente reforçaria a fronteira entre incluídos e excluídos.",
         "C": "Homogeneizar culturas apagaria a identidade dos refugiados; integração não exige que eles deixem de ser quem são.",
         "D": "Diferenciar por etnia ou raça aprofundaria a divisão entre \"desejáveis e indesejáveis\"."},
        "A pergunta pede como **eliminar** uma fronteira de exclusão. Só uma alternativa fala em incluir; as outras separam, uniformizam ou não têm relação.",
        [rec("desc79", "correta", "Descomplica"), rec("pol79", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Geografia", ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Refugiados no Brasil e integração socioeconômica"),
         cl("Sociologia", SOC, "Poder, Estado e cidadania", "Inclusão e exclusão de migrantes forçados")],
        "**Objetivo:** propor políticas para superar a exclusão de refugiados (H8).\n\n**O que facilita:** só uma alternativa fala em inclusão.\n\n**O que dificulta:** é preciso entender \"fronteira\" no sentido figurado.\n\n**Observação sobre o banco:** no texto registrado no banco de questões, a última linha do trecho aparece duplicada; é erro de extração e não altera a questão.\n\n" + inep("H8", "mediana", 599),
        "Pesquise com a turma a chegada de venezuelanos, haitianos, sírios e afegãos ao Brasil. Que dificuldades enfrentam (língua, diploma, emprego)? Que políticas existem, como a interiorização?",
        "O Brasil recebeu grande número de refugiados e migrantes venezuelanos na última década, com programas de acolhimento e interiorização em várias cidades.",
        recp("desc79", "pol79"),
        (desc(79), pol(79), PDF)),
    "80": mc(
        "**Texto I** (BBC): as novelas brasileiras foram as primeiras a aparecer na TV russa nos anos 1980; causaram sensação, a ponto de o Parlamento encerrar a sessão mais cedo para ver o último capítulo de *Escrava Isaura*.\n**Texto II** (TV Brasil): em Angola, as novelas de maior impacto foram as brasileiras; um mercado popular, o maior a céu aberto da África na época, recebeu o nome de **Roque Santeiro**; os folhetins até hoje **ditam a moda**, e figurinos e acessórios de personagens viram febre e influenciam o comportamento.\n\nA pergunta: em que aspecto Rússia e Angola se aproximam?",
        "Nos dois países, as novelas brasileiras entraram no **cotidiano**: pararam o Parlamento, deram nome a um mercado, mudaram a moda e o comportamento. Isso é influência **cultural**: as pessoas **incorporaram (subjetivaram) costumes** vindos da teledramaturgia estrangeira. Resposta **A**.",
        {"B": "A moda angolana se inspira nas novelas, mas o texto não fala de importar roupas de estilistas famosos; e a Rússia não tem esse dado.",
         "C": "A distância entre os países e o Brasil continua; o texto não fala de encurtar distâncias ideológicas.",
         "D": "As novelas não trazem valores de povos tradicionais; são produtos da indústria cultural.",
         "E": "Os textos não tratam dos sistemas de governo."},
        "Quando a influência aparece em **hábitos, moda e comportamento**, o aspecto é cultural. Procure a alternativa que vale para os **dois** países.",
        [rec("desc80", "correta", "Descomplica"), rec("est_caiu", "enunciado", "Estratégia Vestibulares"), rec("pol80", "analise", "Poliedro Resolve")],
        [cl("Sociologia", SOC, "Indústria cultural e meios de comunicação", "Novelas brasileiras na Rússia e em Angola"),
         cl("Geografia", "Características e transformações das estruturas produtivas", "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Circulação mundial de produtos culturais")],
        "**Objetivo:** reconhecer a influência cultural de produtos de mídia em outros países (H4).\n\n**O que facilita:** os exemplos são bem concretos.\n\n**O que dificulta:** o verbo \"subjetivarem\" pode estranhar; significa \"tornar parte de si\".\n\n" + inep("H4", "para não zerar", 449),
        "Pergunte quais séries, músicas ou novelas estrangeiras influenciam a moda e o jeito de falar dos alunos (séries coreanas, *k-pop*). Compare com o efeito das novelas brasileiras em Angola.",
        "Novelas brasileiras continuam sendo exportadas e exibidas em dezenas de países, e plataformas de *streaming* ampliaram a circulação de produções de vários países.",
        recp("desc80", "est_caiu", "pol80"),
        (desc(80), pol(80), PDF)),
    "81": mc(
        "Trecho do geógrafo Rafael Sanzio dos Anjos: no Brasil, remanescentes de quilombos, \"mocambos\", \"comunidades negras rurais\", \"terras de preto\" referem-se a um mesmo **patrimônio territorial e cultural** inestimável, que só recentemente passou a ter **atenção do Estado** e de autoridades e órgãos oficiais.\n\nA pergunta: com a Constituição de 1988, esses espaços se tornaram objeto de quê, na ação do Estado?",
        "A Constituição de 1988 reconheceu aos remanescentes das comunidades dos quilombos a **propriedade definitiva de suas terras** (art. 68 do Ato das Disposições Constitucionais Transitórias), abrindo caminho para titulação de terras e políticas públicas para essas comunidades. Os quilombos passaram a ser objeto de **políticas de inserção social**. Resposta **D**.",
        {"A": "O Estado não tratou os quilombos com políticas de planejamento familiar.",
         "B": "Reorientar a religião dessas comunidades contrariaria a proteção do patrimônio cultural.",
         "C": "Moradia pode fazer parte das políticas, mas o centro da mudança foi o reconhecimento territorial e social, não programas habitacionais \"sustentáveis\".",
         "E": "Homogeneizar a educação apagaria a cultura; a tendência foi o contrário, com educação escolar quilombola específica."},
        "Constituição de 1988 + quilombos = **reconhecimento de direitos** (terra, cultura, políticas públicas). Alternativas que falam em homogeneizar ou reorientar culturas vão na direção oposta.",
        [rec("desc81", "correta", "Descomplica"), rec("pol81", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", ORG, "A luta pela conquista de direitos pelos cidadãos", "Quilombos e a Constituição de 1988"),
         cl("Sociologia", SOC, "Relações étnico-raciais", "Comunidades quilombolas e políticas públicas")],
        "**Objetivo:** reconhecer a ação do Estado na garantia de direitos de comunidades tradicionais (H2).\n\n**O que facilita:** as outras alternativas destoam.\n\n**O que dificulta:** é preciso lembrar o reconhecimento constitucional das terras quilombolas.\n\n" + inep("H2", "fácil", 527),
        "Mostre num mapa as comunidades quilombolas certificadas no seu estado. Discuta o processo de titulação de terras e por que ele é lento.",
        "O Censo 2022 do IBGE contou pela primeira vez a população quilombola do Brasil, um marco para as políticas públicas voltadas a essas comunidades.",
        recp("desc81", "pol81"),
        (desc(81), pol(81), PDF)),
    "82": mc(
        "Trecho de Alan Chalmers (*O que é ciência, afinal?*) sobre o **peru de Bertrand Russell**. O peru percebe que é alimentado às 9 da manhã. Sem pressa, junta muitas observações, em várias circunstâncias (quartas e quintas, dias quentes e frios, chuvosos e secos), e só então conclui: \"Eu sou alimentado **sempre** às 9 da manhã\".\n\nA pergunta: que tipo de raciocínio o peru usa?",
        "O peru parte de **muitos casos particulares** observados e tira uma **regra geral** (\"sempre\"). Isso é **raciocínio indutivo**: observa eventos particulares e infere leis universais. A história de Russell serve justamente para mostrar o problema da indução: por mais casos que se observem, a conclusão pode falhar (o peru acaba abatido). Resposta **C**.",
        {"A": "O peru não recomenda nenhuma ação; ele tira uma conclusão geral.",
         "B": "O peru acumula confirmações, mas não \"bloqueia refutações\" nem trata a conclusão como absoluta por princípio; o que o texto descreve é o passo dos casos para a regra.",
         "D": "Raciocínio demonstrativo (dedutivo) parte de premissas gerais para conclusões necessárias; o peru faz o caminho inverso, e a conclusão dele não é indubitável.",
         "E": "Variar as circunstâncias amplia a base de observação **do mesmo fato**; não é comparação entre situações diferentes (analogia)."},
        "**Indução** = do particular para o geral (muitos casos → regra). **Dedução** = do geral para o particular (regra → caso). Se o texto mostra acúmulo de observações levando a \"sempre\", é indução.",
        [rec("desc82", "correta", "Descomplica"), rec("pol82", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Filosofia", FIL, "Filosofia da ciência", "O peru indutivista de Russell e o problema da indução"),
         cl("Filosofia", FIL, "Lógica e argumentação", "Indução × dedução")],
        "**Objetivo:** identificar o raciocínio indutivo (H1).\n\n**O que facilita:** o texto descreve passo a passo a indução.\n\n**O que dificulta:** B e D usam termos de lógica que confundem; a questão está entre as mais difíceis da prova segundo o INEP.\n\n" + inep("H1", "dificílima", 745),
        "Conte o fim da história (o peru é abatido na véspera do Natal) e discuta: então não devemos confiar na indução? Apresente a crítica de Hume e a proposta de falseabilidade de Popper.",
        "O problema da indução aparece em debates sobre previsões em economia, clima e saúde: padrões do passado nem sempre garantem o futuro.",
        recp("desc82", "pol82", "cnn_dif"),
        (desc(82), pol(82), PDF)),
    "83": mc(
        "Trecho do geógrafo Marcello Martinelli: a finalidade mais marcante na história dos **mapas** foi servir à prática, principalmente **a serviço da dominação, do poder**. Eles sempre registraram o que mais interessava a **uma minoria**, o que estimulou seu aperfeiçoamento.\n\nA pergunta: como a cartografia é apresentada no texto?",
        "Se os mapas sempre serviram à dominação e aos interesses de uma minoria, eles são um instrumento para **manter e reforçar quem detém o poder sobre o território**. Isso é a **sustentação de hegemonias territoriais**. Resposta **E**.",
        {"A": "O texto não fala de preservar a natureza.",
         "B": "É o contrário: os mapas serviram aos poderosos, não à emancipação dos marginalizados.",
         "C": "O texto não fala de culturas reprimidas.",
         "D": "Os mapas, segundo o texto, **mantêm** as hierarquias; não as invertem."},
        "Traduza as palavras do texto: \"dominação\" + \"poder\" + \"minoria\" = **hegemonia**.",
        [rec("desc83", "correta", "Descomplica"), rec("pol83", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Geografia", "Representação espacial", "Projeções cartográficas", "Mapas como instrumentos de poder"),
         cl("Geografia", "Geografia: conceitos e população (complemento)", "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Território e hegemonia")],
        "**Objetivo:** reconhecer a dimensão política da cartografia (H7).\n\n**O que facilita:** o vocabulário do texto aponta para poder.\n\n**O que dificulta:** quase nada.\n\n" + inep("H7", "fácil", 576),
        "Compare a projeção de Mercator (que aumenta a Europa) com a de Peters e com mapas \"de cabeça para baixo\". Discuta quem escolhe o centro do mapa e por quê.",
        "A cartografia social, em que comunidades tradicionais mapeiam seus próprios territórios, surgiu como contraponto ao uso dos mapas pelo poder.",
        recp("desc83", "pol83"),
        (desc(83), pol(83), PDF)),
    "84": mc(
        "**Texto I** (Raimundo Moraes, 1936): o **regatão** é o mascate da Amazônia. Em vez de levar miudezas nas costas, leva-as numa embarcação (\"gaiola\") de várias toneladas, cortando comunidades e matas pelos rios, com tudo à venda, \"da agulha à espingarda\".\n**Texto II**: no século XIX, o comércio dos regatões se fazia com base em **relações tecidas com quilombolas, pequenos produtores, comerciantes locais e indígenas**, uma relação comercial alternativa ao abastecimento da população.\n\nA pergunta: para que o regatão foi fundamental no século XIX?",
        "O regatão percorria os rios ligando grupos muito diferentes (indígenas, quilombolas, pequenos produtores, comerciantes) por meio do comércio. Com isso, criava **laços e contatos** entre comunidades isoladas do interior. Ele foi fundamental para a **construção de redes de sociabilidade no interior brasileiro**. Resposta **D**.",
        {"A": "Quilombolas aparecem entre os parceiros comerciais, mas o texto não diz que os regatões organizavam rotas de fuga.",
         "B": "O texto não fala de emprego nos seringais.",
         "C": "Não há menção a receitas de remédios.",
         "E": "O regatão era comércio, não lazer."},
        "O Texto II é a chave: \"relações tecidas com\" vários grupos. **Relações** entre pessoas = sociabilidade.",
        [rec("desc84", "correta", "Descomplica"), rec("pol84", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", HIST, "Brasil Império", "Regatões e comércio fluvial na Amazônia do século XIX"),
         cl("História", "Características e transformações das estruturas produtivas", "Diferentes formas de organização da produção", "Comércio fluvial e redes sociais na Amazônia")],
        "**Objetivo:** reconhecer o papel de uma prática comercial na formação de redes sociais (H5).\n\n**O que facilita:** a expressão \"relações tecidas\".\n\n**O que dificulta:** A atrai quem associa quilombolas a fuga.\n\n" + inep("H5", "mediana", 622),
        "Compare o regatão com os mascates e caixeiros-viajantes de outras regiões e com os barcos-feira que ainda circulam em rios amazônicos.",
        "Na Amazônia, os rios continuam sendo as principais \"estradas\" para muitas comunidades, e o abastecimento por barcos é afetado pelas secas recentes.",
        recp("desc84", "pol84"),
        (desc(84), pol(84), PDF)),
    "85": mc(
        "Texto sobre as **Mães da Praça de Maio** (*Madres de Plaza de Mayo*), na Argentina. Silenciosas, com lenços brancos na cabeça, caminhavam em volta da praça por dias, meses, anos. Foram chamadas de loucas. Em silêncio, criaram um fato político, \"escancararam as entranhas da **repressão**, desafiaram o aparato **militar**\", e suas dores ecoaram pelo mundo.\n\nA pergunta: que problema nacional argentino o movimento expôs ao mundo?",
        "As Mães protestavam pelos filhos **desaparecidos** durante a ditadura militar argentina (1976-1983): presos, torturados e mortos pelo Estado. Ao expor a repressão, elas mostraram ao mundo a **violação dos direitos humanos** no país. Resposta **A**.",
        {"B": "A questão não é a violência contra jovens da periferia em geral, e sim a repressão política da ditadura.",
         "C": "O problema denunciado foi a violência **do Estado**, não a violência doméstica.",
         "D": "Desigualdade social não é o foco do movimento descrito.",
         "E": "Na ditadura não houve \"relativização\" da democracia, mas sua supressão; e o que as Mães denunciaram foram crimes concretos (desaparecimentos, tortura)."},
        "\"Repressão\" + \"aparato militar\" + mães buscando filhos = **desaparecidos políticos** da ditadura. O nome desse problema é violação de direitos humanos.",
        [rec("desc85", "correta", "Descomplica"), rec("pol85", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", ORG, "A luta pela conquista de direitos pelos cidadãos", "Mães da Praça de Maio e a ditadura argentina"),
         cl("Sociologia", SOC, "Movimentos sociais", "Resistência pacífica contra o desaparecimento forçado")],
        "**Objetivo:** reconhecer movimentos sociais de denúncia de violações de direitos (H13).\n\n**O que facilita:** as palavras \"repressão\" e \"aparato militar\".\n\n**O que dificulta:** E pode atrair quem pensa só em \"ditadura\" como ataque à democracia.\n\n" + inep("H13", "mediana", 635),
        "Compare as Mães da Praça de Maio com as Mães de Maio brasileiras (que denunciam a violência policial em São Paulo) e com familiares de desaparecidos da ditadura brasileira.",
        "O filme *Argentina, 1985*, sobre o julgamento das juntas militares, e o filme *Ainda estou aqui*, sobre um desaparecido da ditadura brasileira, trouxeram o tema de volta ao debate.",
        recp("desc85", "pol85"),
        (desc(85), pol(85), PDF)),
}

if __name__ == "__main__":
    salvar(PROVA, F)

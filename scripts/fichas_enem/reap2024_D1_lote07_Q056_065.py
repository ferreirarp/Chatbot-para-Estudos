#!/usr/bin/env python3
"""ENEM 2024, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 56 a 65."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_reaplicacao_D1_CD1"
HIS, GEO, SOC = "História", "Geografia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
CSOC = "Sociologia: conceitos e temas (complemento)"
CGEO = "Geografia: conceitos e população (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-1-questao-{n}"

for n in range(56, 66):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2024 PPL)", MEM.format(n=n), "comentario")
novo("oim", "Organização Internacional para as Migrações", "https://pt.wikipedia.org/wiki/Organiza%C3%A7%C3%A3o_Internacional_para_as_Migra%C3%A7%C3%B5es", "wikipedia")
novo("oim_onu", "A Organização Internacional para as Migrações (OIM) no Brasil (ONU Brasil)", "https://brasil.un.org/pt-br/136220-organiza%C3%A7%C3%A3o-internacional-para-migra%C3%A7%C3%B5es-oim-no-brasil", "artigo")
novo("reclus_scielo", "Élisée Reclus: anarchist movement, education, and Geography teaching (SciELO)", "https://educa.fcc.org.br/scielo.php?script=sci_abstract&pid=S1519-39932021000100107&lng=pt&nrm=iso&tlng=en", "artigo")
novo("mariana", "Rompimento de barragem em Mariana", "https://pt.wikipedia.org/wiki/Rompimento_de_barragem_em_Mariana", "wikipedia")
novo("bento", "Bento Rodrigues", "https://pt.wikipedia.org/wiki/Bento_Rodrigues", "wikipedia")
novo("mpf_samarco", "O desastre (Ministério Público Federal, caso Samarco)", "https://www.mpf.mp.br/atuacao/como-e-a-atuacao-do-mpf/casos-de-destaque/caso-samarco/o-desastre", "artigo")
novo("plano_abc", "Entenda o Plano ABC, política brasileira para a agricultura de baixo carbono (WRI Brasil)", "https://www.wribrasil.org.br/noticias/entenda-o-plano-abc-uma-das-principais-politicas-brasileiras-para-agricultura-de-baixo", "artigo")
novo("medicalizacao", "Saúde e estética: a medicalização da beleza (RECIIS/Fiocruz)", "https://www.reciis.icict.fiocruz.br/index.php/reciis/article/view/765/0?articlesBySameAuthorPage=26", "artigo")
novo("sementes_aspta", "Sementes da Paixão: ação coletiva na defesa da agrobiodiversidade na Paraíba (AS-PTA)", "https://aspta.org.br/2021/03/30/sementes-da-paixao-acao-coletiva-na-defesa-da-agrobiodiversidade-no-territorio-da-borborema-na-paraiba/", "artigo")
novo("sementes_bdf", "Bancos de sementes crioulas impulsionam produção sem transgênicos (Brasil de Fato)", "https://www.brasildefato.com.br/2022/03/12/bancos-de-sementes-crioulas-impulsionam-producao-sem-transgenicos/", "artigo")
novo("sobrecarga", "Dia da Sobrecarga da Terra", "https://pt.wikipedia.org/wiki/Dia_da_Sobrecarga_da_Terra", "wikipedia")
novo("sobrecarga_wwf", "Dia de Sobrecarga da Terra (WWF-Brasil)", "https://www.wwf.org.br/?47082/Dia-de-Sobrecarga-da-Terra", "artigo")
novo("ic_funarte", "Indústria cultural e ideologia (Funarte)", "https://funartemaisdigital.funarte.gov.br/periodicos/industria-cultural-e-ideologia/", "artigo")
novo("perrot", "Michelle Perrot", "https://pt.wikipedia.org/wiki/Michelle_Perrot", "wikipedia")
novo("perrot_scielo", "Michelle Perrot: a grande mestra da História das Mulheres (Revista Estudos Feministas, SciELO)", "https://www.scielo.br/j/ref/a/8Hb5vYmHRy4fkxyxkSsqgxh/?lang=pt", "artigo")
novo("primeira_rep", "Primeira República Brasileira", "https://pt.wikipedia.org/wiki/Primeira_Rep%C3%BAblica_Brasileira", "wikipedia")
novo("pereira_passos", "Pereira Passos", "https://pt.wikipedia.org/wiki/Pereira_Passos", "wikipedia")

F = {
    "56": mc(
        "Texto institucional da **Organização Internacional para as Migrações (OIM)**: criada em **1951**, tem 173 Estados-membros e, **desde 2019**, coordena a Rede da ONU para migração. Defende que a migração ordenada beneficia todos e tem como objetivos promover a migração regular, reduzir a migração forçada e irregular e proteger os direitos dos migrantes.\n\nA pergunta: a ligação da OIM com uma organização mais ampla (a ONU) resulta de quê?",
        "A OIM já existia havia décadas; o que mudou foi o tamanho do problema. Com o aumento de refugiados, deslocados por guerras, crises econômicas e desastres, a migração passou a ser vista como **desafio populacional global**, que exige coordenação entre países. Por isso a OIM passou a integrar o sistema da ONU e a coordenar sua rede sobre migração. Resposta **B**: reconhecimento de novos desafios populacionais.",
        {"A": "Não havia ausência de agências: a própria OIM existe desde 1951.",
         "C": "Combate à fome é tarefa de outras agências da ONU (como a FAO); a OIM trata de migração.",
         "D": "Alfabetização é tema da UNESCO, não da OIM.",
         "E": "Conflitos podem causar migrações, mas o texto não cita guerras iminentes como motivo da integração."},
        "Organismos internacionais: associe cada um ao seu tema (OIM = migração; ACNUR = refugiados; FAO = alimentação; UNESCO = educação e cultura).",
        [rec("oim", "enunciado"), rec("oim_onu", "correta"), rec("mem56", "analise", "Memorize Vestibular")],
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "OIM e a governança global das migrações"),
         cl(GEO, CGEO, "População e demografia", "Migrações internacionais como desafio populacional")],
        "**Objetivo:** relacionar a atuação de um organismo multilateral a um problema global.\n\n**O que facilita:** os objetivos da OIM falam só de migração.\n\n**O que dificulta:** a alternativa certa é genérica (\"novos desafios populacionais\"); o aluno precisa ligá-la ao aumento dos fluxos migratórios.\n\n**Dados do INEP:** habilidade H9; dificuldade mediana (nota 634).",
        "Peça que os alunos pesquisem os principais fluxos migratórios recentes que chegam ao Brasil (venezuelanos, haitianos, afegãos) e como a OIM atua aqui. Discuta a diferença entre migrante e refugiado.",
        "O Brasil recebeu centenas de milhares de venezuelanos desde 2018, com apoio da OIM e do ACNUR na interiorização dos migrantes (Operação Acolhida).",
        recp("oim", "oim_onu"),
        (MEM.format(n=56), "https://pt.wikipedia.org/wiki/Organiza%C3%A7%C3%A3o_Internacional_para_as_Migra%C3%A7%C3%B5es")),
    "57": mc(
        "Trecho do geógrafo Élisée Reclus (*O homem e a terra*, fim do século XIX). Ele reconhece que grandes proprietários modernizaram a agricultura: métodos científicos, química, novas espécies de plantas e animais, invenções. **Contudo**, lembra que o **latifúndio**, em essência, priva a maioria da terra: \"se alguns têm muito é porque a maioria não tem mais nada\".\n\nA pergunta: o autor critica a modernização por manter o quê?",
        "O texto é construído em duas partes: primeiro **reconhece** os avanços técnicos; depois, com o \"contudo\", faz a **crítica**: a terra continua concentrada nas mãos de poucos. A modernização mudou as técnicas, mas **manteve a estrutura fundiária** (a forma como a terra é distribuída). Resposta **A**.",
        {"B": "A produtividade aparece como mérito da modernização, não como algo criticado.",
         "C": "As técnicas foram **renovadas**; não é o que a modernização manteve.",
         "D": "O ganho econômico não é o alvo da crítica; o foco é o acesso à terra.",
         "E": "Novas espécies aparecem como avanço, não como problema."},
        "Depois de **\"contudo\"**, **\"mas\"** ou **\"porém\"** costuma vir a ideia principal do autor. Leia com atenção o que vem depois da conjunção.",
        [rec("reclus_scielo", "enunciado"), rec("mem57", "analise", "Memorize Vestibular")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Modernização agrícola e concentração fundiária (Reclus)"),
         cl(GEO, DOM, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Latifúndio e privação da terra")],
        "**Objetivo:** identificar a crítica à modernização sem reforma da estrutura fundiária.\n\n**O que facilita:** a frase final é muito clara.\n\n**O que dificulta:** as alternativas B, C e E usam palavras do próprio texto, mas do lado elogiado.\n\n**Dados do INEP:** habilidade H19; fácil (nota 582).",
        "Mostre dados sobre concentração de terras no Brasil (índice de Gini fundiário) e discuta o conceito de \"modernização conservadora\": a técnica muda, a estrutura de poder fica.",
        "A concentração fundiária continua alta no Brasil, e conflitos no campo e a reforma agrária seguem na pauta política.",
        recp("reclus_scielo"),
        (MEM.format(n=57), "https://educa.fcc.org.br/scielo.php?script=sci_abstract&pid=S1519-39932021000100107&lng=pt&nrm=iso&tlng=en")),
    "58": mc(
        "Duas imagens de satélite (Google Earth) do mesmo lugar, o distrito de **Bento Rodrigues**, em Mariana (MG), na mesma escala:\n- **Texto I** (antes do desastre): ruas, casas e vegetação;\n- **Texto II** (depois): uma grande mancha de lama de rejeitos, sem as construções.\n\nA pergunta: o rompimento da barragem de rejeitos, em 2015, provocou o quê?",
        "A comparação mostra que o povoado **desapareceu** sob a lama: ruas e casas que estavam na primeira imagem não estão na segunda. O desastre provocou a **destruição de lugares habitados**. Resposta **C**.",
        {"A": "Dragagem é a retirada planejada de sedimentos de rios; o desastre fez o contrário, despejando lama nos cursos d'água.",
         "B": "A lama destruiu a vegetação das margens; não houve adensamento de matas.",
         "D": "O povoado foi desocupado, e não houve concentração urbana.",
         "E": "Depois do desastre, as operações da mineradora foram paralisadas; não houve fortalecimento da produção."},
        "Em comparação de imagens \"antes e depois\", descreva o que **sumiu** e o que **apareceu**. A resposta é a consequência visível.",
        [rec("mariana", "enunciado"), rec("bento", "correta"), rec("mpf_samarco", "analise"), rec("mem58", "analise", "Memorize Vestibular")],
        [cl(GEO, DOM, "As questões ambientais contemporâneas", "Rompimento da barragem de Fundão (Mariana, 2015) e destruição de Bento Rodrigues"),
         cl(GEO, "Representação espacial", "Projeções cartográficas", "Leitura comparativa de imagens de satélite")],
        "**Objetivo:** interpretar imagens de satélite para identificar os efeitos de um desastre socioambiental.\n\n**O que facilita:** a diferença entre as imagens é evidente e o tema é conhecido.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H6; facílima (nota 493).",
        "Use o Google Earth em sala para comparar imagens históricas de Bento Rodrigues. Depois discuta responsabilidade das empresas e o caso de Brumadinho (2019).",
        "Em 2024 foi assinado um novo acordo de reparação dos danos do desastre de Mariana entre governos, Samarco, Vale e BHP; moradores de Bento Rodrigues passaram a ser reassentados num novo distrito construído para isso.",
        recp("mariana", "bento", "mpf_samarco"),
        (MEM.format(n=58), "https://pt.wikipedia.org/wiki/Rompimento_de_barragem_em_Mariana", "https://www.mpf.mp.br/atuacao/como-e-a-atuacao-do-mpf/casos-de-destaque/caso-samarco/o-desastre")),
    "59": mc(
        "Trecho de estudo do Ipea/IBGE (2020). Um dos desafios contra o desmatamento é **intensificar** a agropecuária: produzir mais **por hectare**, para não precisar abrir **novas áreas**. Assim se conciliaria a expansão da produção com a preservação ambiental.\n\nA pergunta: que prática atende a essa conciliação entre economia e ambiente?",
        "A prática certa precisa fazer duas coisas ao mesmo tempo: **aumentar a produção** e **dispensar novo desmatamento**. Recuperar solos degradados (como pastagens abandonadas) devolve à produção terras **já abertas**, sem derrubar floresta. Resposta **E**.",
        {"A": "Fiscalizar parques protege a floresta, mas não aumenta a produção agrícola.",
         "B": "Monitorar rios é controle ambiental, sem efeito direto na produtividade.",
         "C": "Mineração está fora da agropecuária tratada no texto.",
         "D": "É a mais tentadora, porque envolve produção. Mas \"expansão\" de cultivos é o oposto de intensificar: significa ocupar mais área."},
        "Intensificar = **mais produção na mesma área**. Expandir = **mais área**. O texto defende a primeira.",
        [rec("plano_abc", "correta"), rec("mem59", "analise", "Memorize Vestibular")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Intensificação agropecuária e recuperação de pastagens degradadas"),
         cl(GEO, DOM, "Origem e evolução do conceito de sustentabilidade", "Conciliação entre produção agrícola e combate ao desmatamento")],
        "**Objetivo:** identificar a prática que concilia produção agrícola e preservação.\n\n**O que facilita:** o texto define bem a intensificação.\n\n**O que dificulta:** D usa a ideia de produção, mas com expansão de área.\n\n**Dados do INEP:** habilidade H28; dificuldade mediana (nota 609).",
        "Mostre dados da Embrapa ou do MapBiomas sobre área de pastagens degradadas no Brasil e peça que os alunos calculem quanto se poderia produzir sem desmatar. Apresente a integração lavoura-pecuária-floresta.",
        "O Plano ABC (agricultura de baixo carbono) tem como uma das metas a recuperação de pastagens degradadas, tema que ganhou destaque com a COP30, em Belém.",
        recp("plano_abc"),
        (MEM.format(n=59), "https://www.wribrasil.org.br/noticias/entenda-o-plano-abc-uma-das-principais-politicas-brasileiras-para-agricultura-de-baixo")),
    "60": mc(
        "Trecho do artigo \"A medicalização da beleza\" (Poli Neto e Caponi, 2007). A sociedade assiste **deslumbrada** aos \"corpos perfeitos\", que invadem todos os espaços. A **expectativa** das pessoas de alcançar esses padrões liga fenômenos como **bulimia, anorexia**, malhação e cirurgias estéticas. A **cirurgia plástica estética** merece destaque pelo impacto na **imagem corporal** e porque a medicina é vista como divulgadora de **verdades científicas**.\n\nA pergunta: a medicalização da beleza se relaciona com quê?",
        "O texto mostra um ciclo: a medicina, com sua autoridade científica, legitima um **padrão de corpo** difícil de alcançar; as pessoas passam a se ver como \"defeituosas\" e buscam corrigir o corpo, às vezes adoecendo (bulimia, anorexia). Isso produz pessoas **inseguras e fragilizadas** em relação a si mesmas: **subjetividades vulneráveis**. Resposta **B**.",
        {"A": "Bulimia e anorexia não são doenças desconhecidas; o texto fala em **maior incidência** de doenças já conhecidas.",
         "C": "O padrão valorizado é o do corpo jovem e \"perfeito\", não a aceitação do envelhecimento.",
         "D": "O texto não fala de rejeição a tecnologias antigas.",
         "E": "O texto reforça o peso da medicina oficial; não fala de métodos alternativos."},
        "\"Subjetividade\" = o modo como a pessoa se percebe e se sente. Quando um texto fala de padrões que afetam a autoimagem, pense nesse conceito.",
        [rec("medicalizacao", "correta"), rec("mem60", "analise", "Memorize Vestibular")],
        [cl(SOC, CSOC, "Ciência, tecnologia e sociedade", "Medicalização da beleza e produção de subjetividades vulneráveis"),
         cl(SOC, CSOC, "Cultura, identidade e alteridade", "Padrões de beleza e imagem corporal")],
        "**Objetivo:** relacionar a medicalização da beleza à fragilização da autoimagem.\n\n**O que facilita:** o texto cita transtornos alimentares e a pressão por padrões.\n\n**O que dificulta:** a expressão \"subjetividades vulneráveis\" é abstrata; A atrai quem lê rápido as doenças citadas.\n\n**Dados do INEP:** habilidade H20; dificuldade mediana (nota 638).",
        "Peça que os alunos analisem anúncios de procedimentos estéticos e filtros de redes sociais: que corpo eles vendem? Discuta como isso afeta a autoestima, com cuidado para não expor ninguém.",
        "O Brasil está entre os países com mais cirurgias plásticas estéticas no mundo, e filtros de redes sociais são apontados por pesquisadores como fator de pressão sobre a autoimagem de jovens.",
        recp("medicalizacao"),
        (MEM.format(n=60), "https://www.reciis.icict.fiocruz.br/index.php/reciis/article/view/765/0?articlesBySameAuthorPage=26")),
    "61": mc(
        "Trecho de publicação da AS-PTA sobre as **sementes da paixão** na Paraíba. Agricultores desenvolveram estratégias, baseadas no conhecimento das **variedades locais**, para manter sementes adaptadas ao seu cultivo. Os **bancos de sementes familiares** guardam sementes que, **ano após ano, são selecionadas e melhoradas**, e o conhecimento sobre elas passa **de geração para geração**.\n\nA pergunta: esse conhecimento milenar é fundamental para quê?",
        "Guardar, selecionar e replantar variedades locais significa **manter viva uma diversidade de plantas** adaptadas à região, que poderia se perder. Isso é **conservar o patrimônio biogenético** (a agrobiodiversidade). Essas sementes são chamadas de crioulas. Resposta **D**.",
        {"A": "A prática é artesanal e familiar, sem ligação com indústria.",
         "B": "É a armadilha: a tradição é cultural, mas o que se conserva aqui é material **biológico** (sementes), não festas ou lendas.",
         "C": "O objetivo é o plantio e a alimentação da própria comunidade, não a exportação.",
         "E": "Sementes crioulas são o oposto de transgênicas: são variedades tradicionais, sem modificação genética em laboratório."},
        "\"Biogenético\" = genes de seres vivos. Guardar sementes variadas é guardar **diversidade genética**.",
        [rec("sementes_aspta", "enunciado"), rec("sementes_bdf", "E"), rec("mem61", "analise", "Memorize Vestibular")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Sementes crioulas e bancos comunitários de sementes no Semiárido"),
         cl(GEO, DOM, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Conhecimento tradicional e agrobiodiversidade")],
        "**Objetivo:** reconhecer o papel dos saberes tradicionais na conservação da biodiversidade agrícola.\n\n**O que facilita:** o texto descreve bem a prática.\n\n**O que dificulta:** B, pela ideia de tradição passada entre gerações.\n\n**Dados do INEP:** habilidade H26; fácil (nota 570).",
        "Se possível, monte com a turma um pequeno banco de sementes (feijão, milho, abóbora) de famílias dos alunos e registre a origem de cada variedade. Discuta o que se perde quando só se planta uma variedade comercial.",
        "Os bancos de sementes crioulas no Semiárido são apoiados por redes de agricultores e por políticas de convivência com a seca; o debate sobre sementes transgênicas e patentes continua.",
        recp("sementes_aspta", "sementes_bdf"),
        (MEM.format(n=61), "https://aspta.org.br/2021/03/30/sementes-da-paixao-acao-coletiva-na-defesa-da-agrobiodiversidade-no-territorio-da-borborema-na-paraiba/")),
    "62": mc(
        "Reportagem da *Veja* sobre o **Dia de Sobrecarga da Terra**: a data em que a humanidade já consumiu tudo o que o planeta consegue regenerar no ano e absorver de resíduos. Em 1970, a sobrecarga chegou em **29 de dezembro**; em 2019, em **29 de julho**, um recorde. As consequências: falta de água potável, erosão, perda de biodiversidade e acúmulo de CO₂.\n\nA pergunta: que medida ajuda a aumentar a capacidade de suporte do planeta?",
        "Para \"empurrar\" a data da sobrecarga para mais tarde, é preciso **consumir menos recursos que não se renovam** e **emitir menos CO₂**. Investir em **fontes renováveis** de energia (solar, eólica) faz as duas coisas. Resposta **E**.",
        {"A": "Produzir mais resíduos aumenta a pressão sobre o planeta.",
         "B": "Cortar apoio à agricultura orgânica enfraquece uma prática menos agressiva ao ambiente.",
         "C": "Privatizar órgãos de controle ambiental pode criar conflito de interesses e enfraquecer a fiscalização.",
         "D": "Mineração em terras indígenas aumenta desmatamento, poluição e perda de biodiversidade."},
        "Nas questões ambientais, várias alternativas **falam de meio ambiente** mas vão na **direção contrária** da solução. Pergunte: isso reduz ou aumenta a pressão sobre os recursos?",
        [rec("sobrecarga", "enunciado"), rec("sobrecarga_wwf", "correta"), rec("mem62", "analise", "Memorize Vestibular")],
        [cl(GEO, DOM, "Origem e evolução do conceito de sustentabilidade", "Dia de Sobrecarga da Terra e capacidade de suporte do planeta"),
         cl(GEO, CGEO, "Fontes de energia e matriz energética", "Energias renováveis e redução de emissões")],
        "**Objetivo:** propor medida coerente com o diagnóstico de sobrecarga ambiental.\n\n**O que facilita:** as alternativas erradas são claramente prejudiciais.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H30; facílima (nota 511).",
        "Peça que os alunos calculem a própria pegada ecológica em uma calculadora on-line e discutam quais hábitos mais pesam. Compare a data da sobrecarga de vários anos.",
        "O Dia de Sobrecarga da Terra continua caindo no fim de julho ou início de agosto; a expansão das energias solar e eólica no Brasil é uma das políticas que reduzem emissões.",
        recp("sobrecarga", "sobrecarga_wwf"),
        (MEM.format(n=62), "https://pt.wikipedia.org/wiki/Dia_da_Sobrecarga_da_Terra")),
    "63": mc(
        "Trecho de Carneiro (2010) sobre a **televisão**. Nela, \"predomina o visível sobre o inteligível\": a visão do mundo fica fragmentada, o real não é construído pelo sujeito, **não somos autônomos**, deixamos de ser protagonistas. Há uma **manipulação ideológica** imposta pela mídia, e a TV gera **alienação** e desumanização.\n\nA pergunta: que características da realidade o texto critica?",
        "O texto aponta duas coisas: as pessoas perdem autonomia e passam a receber ideias prontas (**massificação cultural**); e a mídia manipula a percepção, a serviço de interesses dominantes, como o mercado (**submissão à indústria do consumo**). É a crítica da **indústria cultural**, da Escola de Frankfurt. Resposta **A**.",
        {"B": "O texto não trata de produção artística.",
         "C": "O texto não fala de resistência às regras do mercado; fala de submissão.",
         "D": "É o oposto: o texto diz que \"não somos autônomos\".",
         "E": "Não há referência a conhecimento estratificado nem a democratização de valores."},
        "Crítica à mídia com as palavras **alienação**, **manipulação** e **perda de autonomia** = indústria cultural (Adorno e Horkheimer).",
        [rec("ic_funarte", "correta"), rec("mem63", "analise", "Memorize Vestibular")],
        [cl(SOC, CSOC, "Indústria cultural e meios de comunicação", "Televisão, alienação e massificação cultural"),
         cl(SOC, CSOC, "Teoria sociológica clássica", "Crítica da Escola de Frankfurt aos meios de comunicação")],
        "**Objetivo:** reconhecer a crítica à indústria cultural num texto sobre a televisão.\n\n**O que facilita:** os termos \"manipulação\" e \"alienação\".\n\n**O que dificulta:** as alternativas são formadas por pares de ideias; é preciso que as duas metades estejam certas.\n\n**Dados do INEP:** habilidade H20; fácil (nota 578).",
        "Peça que os alunos atualizem o texto trocando \"televisão\" por \"redes sociais\": a crítica continua válida? O que muda com o algoritmo e a participação do usuário?",
        "Pesquisas sobre algoritmos de recomendação discutem se as redes sociais aprofundam a fragmentação da percepção do real que o texto atribui à TV.",
        recp("ic_funarte"),
        (MEM.format(n=63), "https://funartemaisdigital.funarte.gov.br/periodicos/industria-cultural-e-ideologia/")),
    "64": mc(
        "Trecho da historiadora Michelle Perrot (*Os excluídos da história*). A dona de casa do século XIX acumulava funções: **gerar e criar os filhos** e cuidar da **manutenção da família** (alimentação, educação, limpeza). A autora conclui que a sociedade do século XIX **não poderia crescer nem se reproduzir** sem o trabalho dessas mulheres.\n\nA pergunta: que pressuposto da ordem burguesa a condição descrita revela?",
        "A sociedade burguesa separou o mundo em dois: o **homem** no espaço público, no trabalho remunerado; a **mulher** no espaço doméstico, cuidando da casa e dos filhos, sem salário. Esse trabalho invisível sustentava todo o resto. Isso é a **divisão sexual do trabalho**. Resposta **C**.",
        {"A": "A religião não aparece no texto, e a moral burguesa reforçava valores cristãos sobre família.",
         "B": "O texto mostra o contrário: as tarefas do lar eram muitas e se ampliavam.",
         "D": "É a armadilha: o trabalho era essencial, mas **não era pago**. Essencial não quer dizer remunerado.",
         "E": "Lazer e recreação não são tema do texto."},
        "\"Divisão sexual do trabalho\" = distribuição de tarefas conforme o gênero (homem fora, mulher em casa). É conceito central em questões sobre mulheres na história.",
        [rec("perrot", "enunciado"), rec("perrot_scielo", "correta"), rec("mem64", "analise", "Memorize Vestibular")],
        [cl(SOC, CSOC, "Gênero e sexualidade", "Divisão sexual do trabalho na ordem burguesa do século XIX"),
         cl(HIS, CHIS, "Historiografia e fontes históricas", "História das mulheres e trabalho doméstico (Michelle Perrot)")],
        "**Objetivo:** reconhecer a divisão sexual do trabalho como base da ordem burguesa.\n\n**O que facilita:** o texto descreve bem o papel da dona de casa.\n\n**O que dificulta:** D confunde importância com remuneração.\n\n**Dados do INEP:** habilidade H15; dificuldade mediana (nota 593).",
        "Peça que os alunos façam um levantamento das tarefas domésticas em casa: quem faz o quê e quanto tempo leva. Compare os resultados com dados do IBGE sobre horas dedicadas a afazeres domésticos por homens e mulheres.",
        "Pesquisas do IBGE mostram que as mulheres brasileiras ainda dedicam quase o dobro de horas que os homens aos afazeres domésticos e cuidados; o tema foi também assunto da redação do ENEM 2023.",
        recp("perrot", "perrot_scielo"),
        (MEM.format(n=64), "https://pt.wikipedia.org/wiki/Michelle_Perrot")),
    "65": mc(
        "Trecho de M. S. Neves (*Brasil republicano*). Na virada do século XIX para o XX, quem circulava pelas ruas do Rio de Janeiro e das grandes cidades sentia **vertigem** e aceleração: imigrantes chegando, progresso em corrida desenfreada. Já nas fazendas, vilas e sertões, a mesma época era sentida como **marasmo**: uma rotina secular, apoiada no privilégio e na vontade dos **coronéis**.\n\nA pergunta: o que esses cenários da Primeira República evidenciam?",
        "O texto monta uma **oposição**: cidade (vertigem, progresso, imigração) × interior (marasmo, rotina, coronelismo). No mesmo país e no mesmo tempo conviviam **ritmos de vida muito diferentes**. Resposta **A**: diferenças entre dinâmicas socioculturais.",
        {"B": "É a armadilha de ler \"progresso\" e achar que todo o país caminhava junto. O texto mostra justamente o contrário: distância entre cidade e interior.",
         "C": "Incentivos do governo não são mencionados.",
         "D": "O texto não diz que a agropecuária predominava; ele compara ritmos de vida, não setores da economia.",
         "E": "Políticas públicas não são tratadas no texto; o marasmo é atribuído ao poder dos coronéis."},
        "Texto construído com **antítese** (vertigem × marasmo) quase sempre quer mostrar **contraste**, não semelhança.",
        [rec("primeira_rep", "enunciado"), rec("pereira_passos", "dica"), rec("mem65", "analise", "Memorize Vestibular")],
        [cl(HIS, CHIS, "Brasil República (1889-1930)", "Contraste entre modernização urbana e coronelismo rural na Primeira República"),
         cl(HIS, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Belle Époque carioca e imigração")],
        "**Objetivo:** reconhecer o contraste entre ritmos sociais na Primeira República.\n\n**O que facilita:** as palavras \"vertigem\" e \"marasmo\" marcam a oposição.\n\n**O que dificulta:** B atrai quem associa a República apenas ao progresso.\n\n**Dados do INEP:** habilidade H27; dificuldade mediana (nota 639).",
        "Mostre fotos do Rio de Janeiro da reforma de Pereira Passos (Avenida Central) e fotos do sertão da mesma época (Canudos, por exemplo). Peça que os alunos escrevam dois parágrafos, um com \"vertigem\" e outro com \"marasmo\".",
        "As desigualdades entre grandes cidades e interior, e o peso de oligarquias locais na política, continuam sendo tema de debate no Brasil.",
        recp("primeira_rep", "pereira_passos"),
        (MEM.format(n=65), "https://pt.wikipedia.org/wiki/Primeira_Rep%C3%BAblica_Brasileira")),
}

salvar(PROVA, F)

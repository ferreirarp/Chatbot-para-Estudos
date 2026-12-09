#!/usr/bin/env python3
"""ENEM 2017, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 46 a 55 (Ciências Humanas).

Todas as questões deste lote têm resolução publicada do Descomplica (endereços vistos em busca, em
r2017rea_D1_comum.py). As que antes não tinham link mantêm a conferência por dois caminhos (regra 8)
registrada na análise do professor.
"""
from base import cl, mc, rec, recp, salvar
from r2017rea_D1_comum import (DIV, EST, FIL, FILC, GEO, GEOC, HIS, HISC, NAT, ORG, PROVA, SOC, SOCC, dc, inep)

IND = "dc17r_indice"
R8D = ("\n\n**Resolução publicada localizada** (Descomplica, nos recursos); conferência por dois caminhos (regra 8): ")
d49, v49 = dc("49", "Hobsbawm e a ideia moderna de nação")
d50, v50 = dc("50", "segurança alimentar e concentração em poucas espécies")
d52, v52 = dc("52", "desmatamento na Amazônia e seca no Sudeste")
d46, v46 = dc("46", "direitos civis e a luta contra o Absolutismo")
d47, v47 = dc("47", "SPHAN e a política de patrimônio dos anos 1930")
d48, v48 = dc("48", "queda do preço da borracha em 1914")
d51, v51 = dc("51", "estrutura etária do Brasil (1991-2010)")
d53, v53 = dc("53", "transporte e deposição de fragmentos rochosos")
d54, v54 = dc("54", "fábrica de tecidos no início do século XX")
d55, v55 = dc("55", "Peter Berger e a socialização")

F = {
    "46": mc(
        "Texto de Quirino e Montes (*Constituições*): \"Os **direitos civis**, surgidos na luta contra o **Absolutismo** real, ao se inscreverem nas primeiras constituições modernas, aparecem como se fossem conquistas definitivas de toda a humanidade. Por isso, ainda hoje invocamos esses velhos **'direitos naturais'** nas batalhas contra os regimes autoritários.\"\n\nA pergunta: que direitos fazem parte desse conjunto?",
        "Os direitos civis, conquistados contra o rei absoluto (Revoluções Inglesa, Americana e Francesa), são as **liberdades individuais diante do Estado**: igualdade perante a lei, liberdade de expressão, de crença, de ir e vir, propriedade. Resposta **D**: **igualdade jurídica e liberdade de expressão**.",
        {"A": "Votar e ser votado são **direitos políticos**, ampliados sobretudo nos séculos XIX e XX.",
         "B": "Moradia e educação superior são **direitos sociais**, típicos do século XX.",
         "C": "Previdência e saúde também são **direitos sociais**, ligados ao Estado de bem-estar.",
         "E": "Filiação a partidos e sindicatos está ligada aos direitos políticos e sociais da era industrial."},
        "Pense no que os revolucionários queriam contra o rei absoluto: ser iguais perante a lei e poder falar livremente.",
        [rec(d46, "correta", "Descomplica")],
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Direitos civis e a luta contra o Absolutismo"),
         cl(FIL, FILC, "Filosofia política", "Direitos naturais no liberalismo")],
        "**Objetivo:** distinguir direitos civis, políticos e sociais.\n\n**O que facilita:** a pista \"luta contra o Absolutismo\".\n\n**O que dificulta:** é preciso conhecer a classificação clássica (civis, políticos, sociais) de T. H. Marshall.\n\n" + inep("H24") + R8D + "(1) pela definição: direitos civis são as liberdades individuais e a igualdade perante a lei, o que corresponde a D; (2) pela cronologia: as \"primeiras constituições modernas\" (fim do século XVIII) garantiram igualdade jurídica e liberdades, enquanto voto amplo, sindicatos e direitos sociais (A, B, C, E) vieram depois. Os dois caminhos dão D.",
        "Peça aos alunos que classifiquem os direitos do artigo 5º e do artigo 6º da Constituição de 1988 em civis, políticos e sociais.",
        "Debates sobre os limites da liberdade de expressão nas redes sociais mostram como esse direito civil continua em disputa.",
        recp(d46, IND),
        (v46,)),
    "47": mc(
        "Texto de G. Santos: as primeiras ações sobre patrimônio histórico no Brasil datam dos anos 1930, com a criação do **SPHAN** (1937). O conceito de patrimônio se limitava aos **monumentos arquitetônicos ligados ao passado brasileiro** e se vinculava aos **ideais modernistas de conhecer, compreender e recriar o Brasil** pela valorização da tradição.\n\nA pergunta: considerando o contexto, qual foi o objetivo dessa política patrimonial?",
        "Em pleno governo Vargas, com o nacionalismo em alta e os modernistas (como Mário de Andrade) ajudando a pensar o SPHAN, preservar monumentos do passado servia para construir uma imagem do Brasil. O objetivo foi a **afirmação da identidade nacional**. Resposta **C**.",
        {"A": "O texto não fala de historiografia (escrita da história); fala de preservar monumentos.",
         "B": "Não há relação com mercado cultural.",
         "D": "O foco eram monumentos arquitetônicos, não sítios arqueológicos.",
         "E": "Saberes museológicos universais não são o tema; o foco é o Brasil."},
        "Releia: \"conhecer, compreender e recriar o Brasil\". O que o governo queria fortalecer?",
        [rec(d47, "correta", "Descomplica")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "SPHAN e a política de patrimônio dos anos 1930"),
         cl(HIS, HISC, "Era Vargas", "Nacionalismo e patrimônio no Estado Novo")],
        "**Objetivo:** relacionar a política de patrimônio ao nacionalismo da Era Vargas.\n\n**O que facilita:** a frase sobre \"recriar o Brasil\".\n\n**O que dificulta:** A (historiografia oficial) é próxima do nacionalismo, mas o texto trata de patrimônio, não da escrita da história.\n\n" + inep("H5") + R8D + "(1) pelo texto: valorizar a tradição para \"conhecer, compreender e recriar o Brasil\" é construir identidade nacional; (2) pelo contexto: 1937 é o início do Estado Novo, marcado pelo nacionalismo cultural, e os modernistas buscavam uma brasilidade. Os dois caminhos dão C.",
        "Peça aos alunos que pesquisem um bem tombado pelo Iphan na sua cidade ou estado e expliquem por que ele foi escolhido.",
        "Hoje o Iphan também registra bens imateriais (festas, saberes, ofícios), o que ampliou o conceito de patrimônio dos anos 1930.",
        recp(d47, IND),
        (v47,)),
    "48": mc(
        "Texto da *National Geographic*: \"Em 1914, o **preço da borracha despencou** no mercado internacional; dois anos depois, 200 firmas foram à falência em **Manaus**. E assim acabou o sonho de quem acendia charutos com notas de 1 000 réis.\"\n\nA pergunta: o que provocou o súbito declínio dessa atividade econômica?",
        "Os ingleses levaram sementes de seringueira da Amazônia e criaram **plantações racionais no Sudeste Asiático** (Malásia, Ceilão), com produtividade muito maior. A oferta mundial cresceu e o preço caiu, arruinando a borracha extrativista da Amazônia. Resposta **B**.",
        {"A": "A falta de transporte era um problema antigo e não explica a queda súbita do preço internacional.",
         "C": "O Encilhamento foi uma crise especulativa de 1890-1891, mais de 20 anos antes.",
         "D": "A migração nordestina para os seringais continuou; a crise veio do preço, não da falta de mão de obra.",
         "E": "A Primeira Guerra começou em 1914, mas a queda do preço da borracha se devia à concorrência asiática, que já vinha crescendo."},
        "Se o preço despencou no mercado mundial, o que aconteceu com a oferta de borracha?",
        [rec(d48, "correta", "Descomplica")],
        [cl(HIS, EST, "Economia agro-exportadora brasileira", "Ciclo da borracha e a concorrência asiática"),
         cl(HIS, HISC, "Brasil República (1889-1930)", "Belle Époque amazônica e a crise de 1910-1914")],
        "**Objetivo:** explicar a decadência do ciclo da borracha.\n\n**O que facilita:** a pista \"preço despencou no mercado internacional\".\n\n**O que dificulta:** E coincide com a data (1914) e pode atrair quem associa só pelo ano.\n\n" + inep("H18") + R8D + "(1) pela lógica econômica: queda de preço internacional indica excesso de oferta, que veio das plantações asiáticas; (2) pela cronologia: o Encilhamento (C) é de 1890-91, e a migração nordestina (D) não cessou; a guerra (E) não explica uma queda de preço causada por superprodução. Os dois caminhos dão B.",
        "Mostre fotos do Teatro Amazonas e discuta como a riqueza da borracha se concentrou nas cidades enquanto os seringueiros viviam endividados.",
        "A exploração de recursos da Amazônia continua marcada por ciclos de alta e queda, como os do ouro e da madeira.",
        recp(d48, IND),
        (v48,)),
    "49": mc(
        "Texto de **Eric Hobsbawm** (*Nações e nacionalismo*): o dicionário da Real Academia Espanhola, antes de 1884, definia *nación* como \"o agregado de habitantes de uma província, de um país ou de um reino\" e também \"um estrangeiro\"; a partir de 1884, passou a defini-la como \"**um Estado ou corpo político que reconhece um centro supremo de governo comum**\".\n\nA pergunta: a ideia de nação como lugar de pertencimento, construída na Europa do fim do século XIX, resultou em quê?",
        "Para formar \"uma\" nação ligada a um governo central, os Estados passaram a **impor uma única língua, cultura e tradição** às diferentes comunidades dentro de suas fronteiras (por meio da escola, do exército, da imprensa). Resposta **C**.",
        {"A": "O nacionalismo não anulou as diferenças sociais nem garantiu governos populares; muitas vezes serviu a regimes autoritários.",
         "B": "A identidade comum não incorporou as diferenças \"equilibradamente\"; ela privilegiou uma cultura sobre as outras.",
         "D": "A homogeneização foi muitas vezes violenta, não pacífica.",
         "E": "As populações autóctones (minorias locais) foram, em geral, reprimidas, não protagonistas."},
        "Uma nação com \"um centro supremo de governo comum\" precisa de uma língua comum. O que acontece com as outras línguas?",
        [rec(d49, "correta", "Descomplica")],
        [cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Nacionalismo e homogeneização cultural"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Construção da identidade nacional")],
        "**Objetivo:** compreender a construção dos Estados nacionais.\n\n**O que facilita:** o contraste entre as duas definições do dicionário.\n\n**O que dificulta:** B e D descrevem o ideal declarado do nacionalismo, não o que ocorreu.\n\n" + inep("H9")
        + "\n\n**Observação:** a referência impressa na prova traz \"(desde 1870)\"; o título do livro de Hobsbawm é *Nações e nacionalismo desde 1780*. A ficha cita só o título curto.",
        "Discuta com a turma exemplos de línguas reprimidas por Estados nacionais (catalão, basco, línguas indígenas no Brasil).",
        "Movimentos separatistas, como o da Catalunha, mostram que as tensões entre Estado nacional e identidades regionais seguem vivas.",
        recp(d49, IND),
        (v49,)),
    "50": mc(
        "Texto de Carlos Walter Porto-Gonçalves: a segurança alimentar passa a depender de **poucas corporações multinacionais**; em 2001, isso valia para os quatro principais grãos (trigo, arroz, milho e soja), e **cerca de 90% da alimentação mundial vem de só 15 espécies de plantas e 8 de animais**.\n\nA pergunta: que medida de segurança alimentar contesta esse modelo?",
        "O modelo descrito é concentrado (poucas empresas) e pouco diverso (poucas espécies), típico do agronegócio de monocultura. O **incentivo à produção orgânica**, em geral feita por pequenos produtores e com mais diversidade de cultivos, vai na direção oposta. Resposta **C**.",
        {"A": "A mecanização reforça o modelo empresarial em grande escala.",
         "B": "Ampliar áreas de plantio, sem mudar o modelo, aumenta a monocultura.",
         "D": "Manter a estrutura fundiária (concentrada) preserva o modelo.",
         "E": "Formalizar o trabalhador é importante, mas não muda a concentração nem a pouca diversidade da produção."},
        "O modelo criticado concentra poder em poucas empresas e reduz a variedade de alimentos. Qual alternativa faz o contrário?",
        [rec(d50, "correta", "Descomplica")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Segurança alimentar e concentração do agronegócio"),
         cl(GEO, NAT, "As questões ambientais contemporâneas", "Agricultura orgânica e biodiversidade")],
        "**Objetivo:** identificar alternativa ao modelo agrícola concentrado.\n\n**O que facilita:** as outras alternativas reforçam o modelo.\n\n**O que dificulta:** E parece socialmente positiva, mas não contesta o modelo descrito.\n\n" + inep("H18"),
        "Pesquise com a turma a origem dos alimentos da merenda escolar; o PNAE exige compra mínima da agricultura familiar.",
        "A Lei do PNAE determina que pelo menos 30% da merenda venha da agricultura familiar.",
        recp(d50, IND),
        (v50,)),
    "51": mc(
        "Gráfico do IBGE (Censo 2010): **composição da população por sexo e grupos de idade, Brasil, 1991, 2000 e 2010**. De 1991 para 2010, a base (0 a 14 anos) **estreita** bastante (de quase 6% por faixa para cerca de 3,5% a 4,5%), e as faixas de adultos e idosos (acima de 40 anos) **alargam**.\n\nA pergunta: a evolução da estrutura etária levou o Estado a formular ações para quê?",
        "Menos crianças e mais adultos e idosos significam **envelhecimento da população**: mais aposentados e, no futuro, proporcionalmente menos trabalhadores contribuindo. Isso pressiona o sistema de aposentadorias e levou a **reestruturar o sistema previdenciário** (reformas da Previdência). Resposta **C**.",
        {"A": "O gráfico mostra homens e mulheres com estruturas parecidas; não aponta para políticas de gênero.",
         "B": "A proporção de crianças **diminuiu**; não há pressão por mais escolas.",
         "D": "A natalidade já está em queda (base mais estreita); não há por que controlá-la.",
         "E": "O gráfico não traz dados sobre imigração."},
        "Compare a linha de 1991 com a de 2010: onde ela ficou mais estreita e onde ficou mais larga?",
        [rec(d51, "correta", "Descomplica")],
        [cl(GEO, GEOC, "População e demografia", "Envelhecimento da população brasileira e Previdência"),
         cl(GEO, ORG, "A luta pela conquista de direitos pelos cidadãos", "Políticas públicas diante da transição demográfica")],
        "**Objetivo:** ler a pirâmide etária e relacionar a transição demográfica a políticas públicas.\n\n**O que facilita:** a mudança na base e no meio do gráfico é visível.\n\n**O que dificulta:** o gráfico em linhas é menos comum que a pirâmide de barras; D pode atrair quem não percebe que a natalidade já caiu.\n\n" + inep("H8") + R8D + "(1) pela leitura do gráfico: a base encolhe e as faixas acima de 40 anos crescem de 1991 a 2010, ou seja, a população envelhece; (2) pela consequência: mais idosos por trabalhador ativo pressionam a Previdência, enquanto escolas (B) e controle da natalidade (D) iriam na direção contrária dos dados. Os dois caminhos dão C.",
        "Peça aos alunos que comparem a pirâmide de 2010 com a do Censo 2022 no site do IBGE e prevejam como será em 2050.",
        "O Censo 2022 confirmou a aceleração do envelhecimento; a reforma da Previdência de 2019 elevou a idade mínima de aposentadoria.",
        recp(d51, IND),
        (v51,)),
    "52": mc(
        "Texto da *Folha de S.Paulo* (2014): o pesquisador **Philip Fearnside** já alertava em 2004 que, com o **desmatamento em grande escala**, **menos água da Amazônia seria transportada pelos ventos para o Sudeste** na temporada de chuvas, o que reduziria a água das chuvas de verão nos reservatórios de São Paulo.\n\nA pergunta: qual fator do agravamento da seca no Sudeste o texto apresenta?",
        "A floresta lança umidade no ar pela transpiração das árvores; os ventos levam essa umidade para o Centro-Sul, formando os chamados **rios voadores**. Com menos floresta, há menos umidade transportada: **redução do volume dos rios voadores**. Resposta **B**.",
        {"A": "Os alísios trazem umidade do Atlântico para a Amazônia; o texto não fala de mudança na direção deles.",
         "C": "Massas polares não têm relação com o transporte de umidade amazônica.",
         "D": "Os Andes desviam a umidade para o Sul e Sudeste; não a retêm. E o texto aponta o desmatamento como causa.",
         "E": "O texto não fala de gradiente de pressão."},
        "O que \"água transportada pelos ventos\" da Amazônia para o Sudeste tem a ver com o nome \"rios voadores\"?",
        [rec(d52, "correta", "Descomplica")],
        [cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Rios voadores e desmatamento da Amazônia"),
         cl(GEO, NAT, "As questões ambientais contemporâneas", "Crise hídrica no Sudeste (2014-2015)")],
        "**Objetivo:** relacionar desmatamento e regime de chuvas no Sudeste.\n\n**O que facilita:** o texto descreve o fenômeno sem dar o nome.\n\n**O que dificulta:** é preciso conhecer a expressão \"rios voadores\"; A e D usam outros elementos reais da circulação atmosférica.\n\n**Observação:** o texto da Folha chama Fearnside de \"ganhador do Prêmio Nobel\" porque ele integrou o IPCC, que recebeu o Nobel da Paz de 2007 como instituição.\n\n" + inep("H29"),
        "Mostre um mapa do transporte de umidade da Amazônia para o Centro-Sul e discuta como o desmatamento afeta a agricultura do país.",
        "As secas extremas na Amazônia em 2023 e 2024 e as queimadas reforçaram os alertas sobre o enfraquecimento dos rios voadores.",
        recp(d52, IND),
        (v52,)),
    "53": mc(
        "Texto de Leinz e Amaral (*Geologia geral*): a destruição, o transporte e a deposição de pequenos fragmentos rochosos **dependem da direção e intensidade** com que \"este agente\" atua, sobretudo em **regiões áridas e semiáridas, com pouca vegetação**. Nesse ambiente há a formação, destruição e reconstrução constante de **dunas**.\n\nA pergunta: a modelagem do relevo descrita se deve à erosão por qual agente?",
        "O agente que tem **direção e intensidade**, age forte em regiões secas sem vegetação e forma **dunas** é o **vento**: erosão **eólica**. Resposta **C**.",
        {"A": "O gelo (glacial) atua em regiões frias, formando vales em U e morainas, não dunas.",
         "B": "Os rios (fluvial) escavam vales; em áreas áridas a água corrente é rara.",
         "D": "A chuva (pluvial) é escassa em regiões áridas, onde o texto diz que o agente atua mais.",
         "E": "O mar forma dunas costeiras com ajuda do vento, mas o texto fala de regiões áridas e semiáridas, e quem move a areia é o vento."},
        "Qual agente tem \"direção e intensidade\" e é mais forte onde não há vegetação nem chuva?",
        [rec(d53, "correta", "Descomplica")],
        [cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Clima árido e erosão eólica: formação de dunas")],
        "**Objetivo:** identificar o agente exógeno de modelagem do relevo.\n\n**O que facilita:** a palavra \"dunas\".\n\n**O que dificulta:** E pode atrair quem associa dunas só ao litoral.\n\n" + inep("H29") + R8D + "(1) pela forma de relevo: dunas são acumulações de areia moldadas pelo vento; (2) pelo ambiente: regiões áridas e semiáridas, sem vegetação, têm pouca água corrente e nenhum gelo, o que elimina A, B e D; e \"direção e intensidade\" descrevem o vento. Os dois caminhos dão C.",
        "Faça uma experiência com areia numa bandeja e um secador de cabelo para mostrar a formação de dunas e marcas de ondulação.",
        "O avanço da desertificação em núcleos do semiárido brasileiro aumenta a ação do vento sobre solos expostos.",
        recp(d53, IND),
        (v53,)),
    "54": mc(
        "Relato sobre uma fábrica de tecidos no início do século XX (Edgard Carone, *Movimento operário no Brasil*): a tecelagem tem 150 operários numa sala com quatro janelas; o salário é **por obra**. No começo, os tecelões ganhavam em média **170 mil-réis** por mês; depois, não passavam de **90 mil**, e com o último rebaixamento a média era de **75 mil**. As **casas que a fábrica aluga** custam 20 a 30 mil-réis, e os gêneros de primeira necessidade custam mais do que em São Paulo.\n\nA pergunta: o que essas condições de trabalho indicam?",
        "Os salários caem para menos da metade, o trabalho é pago por peça, a sala é apertada e o operário ainda paga aluguel à própria fábrica. Isso mostra a **exploração burguesa** do trabalho operário. Resposta **A**.",
        {"B": "O texto não menciona sindicatos; descreve as condições que, mais tarde, motivariam a organização operária.",
         "C": "Tecelagem exige habilidade; o problema descrito é o salário, não a falta de especialização.",
         "D": "A industrialização brasileira do início do século era ainda limitada; e o texto fala de condições de trabalho, não de ritmo de industrialização.",
         "E": "O custo de vida alto aparece, mas é só parte do quadro; o centro é o rebaixamento salarial imposto pelo patrão."},
        "Siga os números do salário: 170, 90, 75. Quem decide esses rebaixamentos?",
        [rec(d54, "correta", "Descomplica")],
        [cl(HIS, EST, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Condições de trabalho nas fábricas da Primeira República"),
         cl(SOC, SOCC, "Trabalho e sociedade", "Exploração do trabalho operário")],
        "**Objetivo:** interpretar uma fonte sobre as condições operárias.\n\n**O que facilita:** a queda dos salários é explícita.\n\n**O que dificulta:** E tem apoio em uma frase do texto, mas é secundária.\n\n" + inep("H16") + R8D + "(1) pelos dados: salário reduzido a menos da metade (170 para 75), pago por peça, e aluguel cobrado pela própria fábrica configuram exploração do trabalho pelo patrão; (2) por eliminação: o texto não fala de sindicatos (B), de qualificação (C) nem de ritmo da industrialização (D), e a carestia (E) é detalhe. Os dois caminhos dão A.",
        "Leia com a turma notícias da greve geral de 1917 e relacione as reivindicações ao relato da fábrica.",
        "Debates sobre trabalho por aplicativo, pago por tarefa, retomam a discussão sobre remuneração por produção e direitos.",
        recp(d54, IND),
        (v54,)),
    "55": mc(
        "Texto de Peter Berger (*Perspectivas sociológicas*): \"O rapaz que pretende se casar **não nasceu com esse imperativo**. Ele foi **insuflado pela sociedade**, reforçado pelas incontáveis pressões de histórias de família, educação, moral, religião, dos meios de comunicação e da publicidade. Em outras palavras, **o casamento não é um instinto, e sim uma instituição**.\"\n\nA pergunta: que característica o texto atribui ao casamento?",
        "Para Berger, o casamento é uma **instituição social**: um conjunto de regras e expectativas criado pela sociedade e transmitido pela família, escola, religião e mídia, que organiza a vida das pessoas. Sua característica é o **ordenamento das relações sociais**. Resposta **B**.",
        {"A": "O texto não fala de igualdade entre os sexos.",
         "C": "É o oposto: o casamento **não** é natural (\"não é um instinto\").",
         "D": "A instituição reproduz as tradições (família, moral, religião); não as supera.",
         "E": "A religião é citada como uma das pressões que reforçam o casamento, não como algo questionado."},
        "Se o casamento não é instinto, mas é ensinado pela família, religião e mídia, para que serve uma instituição?",
        [rec(d55, "correta", "Descomplica")],
        [cl(SOC, SOCC, "Teoria sociológica clássica", "Instituições sociais: o casamento segundo Peter Berger"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Socialização e controle social")],
        "**Objetivo:** reconhecer o conceito sociológico de instituição.\n\n**O que facilita:** a última frase do texto.\n\n**O que dificulta:** C confunde \"natural\" com o que o texto nega.\n\n" + inep("H2") + R8D + "(1) pelo conceito: instituição social é um padrão de comportamento que a sociedade cria e impõe para organizar as relações, o que é B; (2) por eliminação: o texto nega o caráter natural (C), não fala de igualdade sexual (A) nem de superação ou questionamento das tradições (D, E), que aparecem como reforço. Os dois caminhos dão B.",
        "Peça aos alunos que listem outras instituições (escola, Estado, igreja) e as normas que cada uma impõe.",
        "Mudanças recentes, como o reconhecimento do casamento homoafetivo pelo STF em 2011, mostram que as instituições também se transformam.",
        recp(d55, IND),
        (v55,)),
}

salvar(PROVA, F)

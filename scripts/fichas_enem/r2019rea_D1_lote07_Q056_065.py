#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 56 a 65 (Ciências Humanas).

Cada resposta foi conferida por dois caminhos (regra 8) e bate com o gabarito oficial. As resoluções
publicadas (Plataforma Assaad e, quando houver, Projeto Agatha) foram localizadas depois, em resultados de
busca, e estão registradas em r2019rea_D1_comum.py.
"""
from base import cl, mc, rec, recp, salvar
from r2019rea_D1_comum import (EST, FIL, FILC, GEO, GEOC, HIS, HISC, ORG, PROVA, REP, SOC, SOCC, ag, inep, pa)

COM = ("\n\n**Resolução publicada:** há resolução comentada desta questão nos recursos; "
       "a resposta desta ficha foi conferida aqui por dois caminhos (eliminação das alternativas e leitura direta do texto) e coincide com o gabarito oficial.")

k56, u56 = pa("56", "ciência ativa e método experimental")
k57, u57 = pa("57", "mapas da partilha da Palestina")
k58, u58 = pa("58", "fusos horários e a final da Copa")
k59, u59 = pa("59", "a crise de 1929 e o Brasil")
k60, u60 = pa("60", "Convenção sobre a Proibição das Armas Químicas")
k61, u61 = pa("61", "bolsas para estudar fora e fuga de cérebros")
k62, u62 = pa("62", "Lei de Terras de 1850")
k63, u63 = pa("63", "a Alemanha Ocidental na Otan")
k64, u64 = pa("64", "\"Paratodos\", de Chico Buarque, e a migração interna")
k65, u65 = pa("65", "regras de civilidade para crianças (1914)")
a56, v56 = ag("56", "ciência ativa e método experimental")
a59, v59 = ag("59", "a crise de 1929 e o Brasil")
a60, v60 = ag("60", "Convenção sobre a Proibição das Armas Químicas")
a65, v65 = ag("65", "regras de civilidade para crianças (1914)")

F = {
    "56": mc(
        "Texto de Danilo Marcondes: a **ciência ativa** (moderna) rompe a separação antiga entre ciência (*episteme*, saber teórico) e técnica (*techne*, saber aplicado), integrando as duas. Ela valoriza a **observação e o método experimental**, opondo-se à ciência contemplativa dos antigos, e usa a matemática como linguagem da física, como propôs Galileu, contra a concepção aristotélica.\n\nA pergunta: nesse contexto, em que a ciência encontra seu novo fundamento?",
        "Se a ciência moderna valoriza a observação e o experimento, o conhecimento passa a ser aceito quando é **testado na experiência**: o fundamento é a **utilização da prova para confirmação empírica**. Resposta **A**.",
        {"B": "A ciência moderna desconfia do senso comum; ela o corrige com método e experimento.",
         "C": "O texto mostra uma ruptura com a ciência antiga (aristotélica), não um retorno à metafísica clássica.",
         "D": "O método experimental se faz justamente **sobre** os fenômenos, observando-os e testando-os.",
         "E": "É o contrário: a ciência ativa **integra** conhecimento (episteme) e prática (techne)."},
        "Grife as palavras **observação** e **método experimental**. O que elas exigem para aceitar uma teoria?",
        [rec(k56, "correta", "Plataforma Assaad"), rec(a56, "analise", "Projeto Agatha")],
        [cl(FIL, FILC, "Filosofia da ciência", "Revolução Científica: ciência ativa e método experimental"),
         cl(FIL, FILC, "Filosofia moderna", "Galileu e a matematização da natureza")],
        "**Objetivo:** reconhecer o fundamento empírico-experimental da ciência moderna.\n\n**O que facilita:** o texto cita explicitamente observação e método experimental.\n\n**O que dificulta:** E inverte a tese central do texto (integração de teoria e prática); D usa a palavra \"método\" em sentido errado.\n\n" + inep("H1", "mediana", 619) + COM,
        "Compare a física de Aristóteles (corpos pesados caem mais rápido) com os experimentos de Galileu no plano inclinado; discuta o papel da prova experimental.",
        "A importância da comprovação empírica apareceu em debates recentes sobre tratamentos sem eficácia comprovada e sobre a confiança na ciência.",
        recp(k56, a56),
        (u56, v56,)),
    "57": mc(
        "Dois mapas da Palestina/Israel (Opera Mundi): **Partilha da ONU (1947)**, com o território dividido entre um Estado judeu, uma Palestina (áreas extensas, inclusive em Gaza, Cisjordânia e Galileia) e Jerusalém sob controle internacional; e **2013**, em que as áreas de controle palestino total ou parcial aparecem reduzidas e fragmentadas na Cisjordânia e em Gaza, com o muro e os assentamentos judaicos.\n\nA pergunta: as imagens representam fases de um conflito no qual as forças envolvidas buscam o quê?",
        "A comparação dos mapas mostra a mudança das áreas controladas por cada lado: o território palestino diminui e se fragmenta, com muro e assentamentos. O que está em disputa é o **território**: as forças buscam **garantir a posse territorial**. Resposta **A**.",
        {"B": "O conflito tem dimensão religiosa, mas ninguém busca converter o outro; os mapas mostram território.",
         "C": "A região não é grande produtora de petróleo, e os mapas não mostram reservas.",
         "D": "Sítios arqueológicos não aparecem nos mapas nem explicam a disputa.",
         "E": "Os mapas não tratam de comércio marítimo; a disputa é por terras."},
        "Quando a questão compara **dois mapas de datas diferentes**, pergunte-se: o que mudou de um para o outro?",
        [rec(k57, "correta", "Plataforma Assaad")],
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Conflito israelo-palestino e disputa territorial"),
         cl(GEO, REP, "Projeções cartográficas", "Leitura comparativa de mapas históricos")],
        "**Objetivo:** interpretar mapas para identificar o objeto central de um conflito.\n\n**O que facilita:** a legenda e a mudança visual das áreas.\n\n**O que dificulta:** B e C trazem estereótipos sobre o Oriente Médio (religião, petróleo) que não se aplicam aqui.\n\n" + inep("H7", "fácil", 561) + COM,
        "Use os mapas para uma linha do tempo do conflito: 1947, 1948, 1967, Acordos de Oslo, muro e assentamentos.",
        "A guerra em Gaza iniciada em 2023 recolocou o conflito israelo-palestino e a questão territorial no centro da política internacional.",
        recp(k57),
        (u57,)),
    "58": mc(
        "Mapa de **fusos horários civis** (IBGE): Brasília/Rio de Janeiro no fuso **−3** e Berlim no fuso **+1** em relação a Greenwich. A final da Copa de 2014 começou em 13 de julho, **às 16 horas no Rio de Janeiro**. Considerando o **horário de verão de 1 hora** em Berlim, a que horas os alemães assistiram ao apito inicial?",
        "Do fuso −3 ao fuso +1 há **4 horas** de diferença, e Berlim está a leste (mais adiantada): 16 h + 4 h = 20 h. Com o horário de verão, Berlim adianta mais 1 hora: 20 h + 1 h = **21 horas**. Conferindo por Greenwich: 16 h no Rio = 19 h em Greenwich; Berlim (+1) = 20 h; com verão, 21 h. Resposta **E**.",
        {"A": "11 h sai de fazer a conta no sentido errado (16 − 4 = 12) e ainda subtrair o horário de verão (12 − 1 = 11).",
         "B": "12 h sai de subtrair as 4 horas de diferença, como se Berlim estivesse a oeste do Rio.",
         "C": "19 h é o horário de Greenwich (16 + 3); quem para aí esquece que Berlim está no fuso +1 e o horário de verão.",
         "D": "20 h é o horário de Berlim sem o horário de verão; faltou somar a 1 hora indicada no enunciado."},
        "Para leste, **soma**; para oeste, **subtrai**. E o horário de verão adianta o relógio em 1 hora.",
        [rec(k58, "correta", "Plataforma Assaad")],
        [cl(GEO, REP, "Projeções cartográficas", "Cálculo de fusos horários com horário de verão"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Movimento de rotação e hora legal")],
        "**Objetivo:** calcular diferença de fusos horários a partir de um mapa.\n\n**O que facilita:** o mapa traz a escala numérica dos fusos.\n\n**O que dificulta:** são duas etapas (diferença de fusos e horário de verão) e o sentido da conta; cada erro de etapa leva a um distrator (19 h, 20 h, 12 h, 11 h), o que explica o nível difícil.\n\n" + inep("H6", "difícil", 703) + COM,
        "Peça que os alunos calculem a hora de jogos de uma Copa em diferentes cidades do mundo usando o mapa de fusos.",
        "O Brasil deixou de adotar o horário de verão em 2019; na Europa, a mudança de horário continua, embora a União Europeia discuta acabar com ela.",
        recp(k58),
        (u58,)),
    "59": mc(
        "Texto do CPDOC/FGV: a depressão que afetou a economia mundial entre 1929 e 1934 anunciou-se, ainda em 1928, pela queda dos preços agrícolas internacionais, mas o fator mais marcante foi a **quebra da Bolsa de Nova Iorque**.\n\nA pergunta: diante desse cenário, que política o Estado brasileiro passa a incentivar a partir de 1930?",
        "Com a crise, o preço do café despencou e o Brasil perdeu dinheiro para importar produtos industrializados. O governo Vargas passou a incentivar a produção nacional do que antes se importava: a **industrialização para substituir importações**. Resposta **A**.",
        {"B": "Não houve nacionalização em massa de empresas estrangeiras como resposta à crise.",
         "C": "A Era Vargas não fez reforma agrária nem venda de terras baratas a pequenos produtores.",
         "D": "A partir de 1930 a imigração foi **restringida** (cotas de 1934); as indústrias de base vieram depois (CSN, anos 1940).",
         "E": "O incentivo foi à indústria, não especificamente ao setor terciário."},
        "Se o país não consegue mais **comprar** produtos de fora (porque o café não vende), o que ele passa a fazer?",
        [rec(k59, "correta", "Plataforma Assaad"), rec(a59, "analise", "Projeto Agatha")],
        [cl(HIS, EST, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Crise de 1929 e industrialização por substituição de importações"),
         cl(HIS, HISC, "Era Vargas", "Política econômica a partir de 1930")],
        "**Objetivo:** relacionar a crise de 1929 à mudança de política econômica no Brasil.\n\n**O que facilita:** o conceito de substituição de importações é clássico.\n\n**O que dificulta:** D mistura fatos reais (indústria de base) com uma afirmação falsa (incentivo à imigração).\n\n" + inep("H8", "mediana", 618) + COM,
        "Monte com a turma um fluxograma: quebra da Bolsa → queda do café → falta de divisas → substituição de importações.",
        "Discussões atuais sobre reindustrialização e \"neoindustrialização\" retomam a ideia de produzir no país o que se importa.",
        recp(k59, a59),
        (u59, v59,)),
    "60": mc(
        "Texto de J. M. Bustani: produto do fim da Guerra Fria, a **Convenção sobre a Proibição das Armas Químicas** (CPAQ), aberta para assinaturas em 1993 e em vigor desde 1997, marcou um momento novo na segurança internacional. Kofi Annan, secretário-geral da ONU, chamou-a de \"momentoso ato de paz\": as armas químicas são instrumentos que nenhum Estado com respeito por si mesmo usaria.\n\nA pergunta: o que a Convenção representou para o cenário geopolítico mundial?",
        "Ao proibir o desenvolvimento, a produção, o armazenamento e o uso de armas químicas, a Convenção limita o que a indústria bélica dos países pode fabricar: é uma **restrição aos complexos industriais militares**. Resposta **B**.",
        {"A": "A própria Convenção é um pacto multilateral; ela não marca o esgotamento desses acordos.",
         "C": "O tratado é global; não enfraquece blocos regionais.",
         "D": "O texto não trata de agências de inteligência.",
         "E": "O tratado trata de armas químicas, não de munições convencionais em geral."},
        "Proibir um tipo de arma afeta quem a **produz**. Quem produz armas químicas?",
        [rec(k60, "correta", "Plataforma Assaad"), rec(a60, "analise", "Projeto Agatha")],
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Convenção sobre a Proibição das Armas Químicas"),
         cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Desarmamento no fim da Guerra Fria")],
        "**Objetivo:** compreender o impacto de um tratado de desarmamento.\n\n**O que facilita:** o texto deixa claro o caráter de proibição.\n\n**O que dificulta:** E parece próxima, mas generaliza para munições; A contradiz o caráter multilateral do próprio tratado.\n\n" + inep("H7", "mediana", 641) + COM,
        "Relacione o tema ao uso de gases na Primeira Guerra Mundial e a casos recentes investigados pela Organização para a Proibição de Armas Químicas (OPAQ).",
        "A OPAQ, que fiscaliza a Convenção, ganhou o Nobel da Paz em 2013 e anunciou em 2023 a destruição de todos os estoques declarados de armas químicas.",
        recp(k60, a60),
        (u60, v60,)),
    "61": mc(
        "Texto de T. Mali: uma medida de alguns países é oferecer **bolsas e empréstimos para estudar fora**, com a contrapartida de que, depois da faculdade, a pessoa **volte e trabalhe no país de origem**. Desburocratizar o exercício de certas profissões e incentivar centros de excelência também pode ajudar.\n\nA pergunta: que processo demográfico essas medidas buscam conter?",
        "As medidas tentam fazer com que pessoas qualificadas **voltem** e **permaneçam** no país, criando boas condições de trabalho e pesquisa. O processo que se quer conter é a emigração de profissionais altamente qualificados, a **fuga de cérebros**. Resposta **D**.",
        {"A": "O texto não trata de refugiados.",
         "B": "Deslocamento sazonal é migração temporária ligada a safras ou estações.",
         "C": "Movimento pendular é o ir e vir diário entre cidades (casa-trabalho).",
         "E": "O fluxo de retorno é o que as medidas querem **estimular**, não conter."},
        "Quem estuda fora e não volta leva junto o quê? A expressão popular para isso é a resposta.",
        [rec(k61, "correta", "Plataforma Assaad")],
        [cl(GEO, GEOC, "População e demografia", "Fuga de cérebros e políticas de retenção de talentos"),
         cl(GEO, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Emigração qualificada")],
        "**Objetivo:** identificar o fenômeno migratório que as políticas descritas querem evitar.\n\n**O que facilita:** a ideia de \"voltar e trabalhar no país\".\n\n**O que dificulta:** E pode confundir quem lê \"voltar\" e não percebe que o retorno é o objetivo, não o problema.\n\n" + inep("H8", "mediana", 638) + COM,
        "Discuta com a turma programas de bolsas no exterior e os motivos que levam pesquisadores brasileiros a não voltar.",
        "Cortes em bolsas de pesquisa no Brasil têm sido associados ao aumento da emigração de cientistas, tema frequente em reportagens.",
        recp(k61),
        (u61,)),
    "62": mc(
        "Trecho da **Lei nº 601, de 18 de setembro de 1850** (Lei de Terras), de D. Pedro II: \"Art. 1º Ficam proibidas as aquisições de terras devolutas por outro título que não seja o de **compra**.\"\n\nA pergunta: considerando a conjuntura histórica, o que essa lei provocou?",
        "A partir de 1850, terras públicas só podiam ser obtidas por **compra**. Quem não tinha dinheiro (ex-escravizados, imigrantes pobres, posseiros) ficou sem acesso à terra, enquanto os grandes proprietários podiam comprá-la e regularizá-la. O resultado foi a **concentração da propriedade fundiária**. Resposta **D**.",
        {"A": "A lei trata da terra, não do trabalho; ela ajudou a manter o trabalhador sem terra, mas não \"mercantilizou o trabalho livre\".",
         "B": "A fronteira agrícola continuou se expandindo (por exemplo, com o café no oeste paulista).",
         "C": "A lei não demarcou terras indígenas; ao contrário, facilitou sua apropriação.",
         "E": "Os quilombos podiam ser afetados, mas a consequência geral e direta da lei foi a concentração da terra."},
        "Se a terra só pode ser obtida por **compra**, quem consegue tê-la?",
        [rec(k62, "correta", "Plataforma Assaad")],
        [cl(HIS, EST, "Produção e transformação dos espaços agrários", "Lei de Terras de 1850 e concentração fundiária"),
         cl(HIS, HISC, "Brasil Império", "Lei de Terras e transição para o trabalho livre")],
        "**Objetivo:** relacionar a Lei de Terras à concentração fundiária.\n\n**O que facilita:** a palavra \"compra\" no artigo.\n\n**O que dificulta:** A e E citam processos históricos reais da época, mas não são consequência direta da lei.\n\n" + inep("H9", "mediana", 620) + COM,
        "Relacione a Lei de Terras (1850) à Lei Eusébio de Queirós (mesmo ano) e discuta como as duas prepararam a transição para o trabalho livre sem distribuir terras.",
        "A concentração fundiária brasileira, uma das maiores do mundo segundo o Censo Agropecuário, mantém a atualidade do tema.",
        recp(k62),
        (u62,)),
    "63": mc(
        "**Texto I** (*NATO*): a adesão da Alemanha Ocidental à **Otan**, há 50 anos, teve como pano de fundo o **conflito entre Ocidente e Leste** e a integração europeia; foi passo importante para a reconstrução do país e deu à Alemanha papel relevante na defesa da Europa Ocidental durante a **Guerra Fria**. **Texto II** (*El País*, 2014): a Otan discute medidas para deter os **jihadistas do Estado Islâmico** no Iraque e na Síria, que a alarmam tanto ou mais que a Rússia.\n\nA pergunta: as diferentes estratégias da Otan resultam de transformações em quê?",
        "No Texto I, a ameaça era o bloco soviético (Guerra Fria); no Texto II, é o terrorismo jihadista no Oriente Médio. A Otan mudou de foco porque **o cenário geopolítico mudou** (fim da Guerra Fria, novas ameaças). Resposta **C**.",
        {"A": "A entrada de novos membros existiu, mas os textos atribuem a mudança de estratégia às novas ameaças, não à composição.",
         "B": "Os textos não falam da localização de bases militares.",
         "D": "Recursos naturais não aparecem como motivo nos textos.",
         "E": "Investimentos financeiros não são mencionados."},
        "Compare **quem era o inimigo** no Texto I e no Texto II. O que mudou no mundo entre um e outro?",
        [rec(k63, "correta", "Plataforma Assaad")],
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Otan: da Guerra Fria ao combate ao terrorismo"),
         cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Alemanha Ocidental na Otan durante a Guerra Fria")],
        "**Objetivo:** relacionar as mudanças da Otan às mudanças do cenário internacional.\n\n**O que facilita:** os dois textos explicitam ameaças diferentes.\n\n**O que dificulta:** A é tentadora porque a Otan de fato se expandiu após 1991, mas os textos não falam disso.\n\n" + inep("H8", "mediana", 614) + COM,
        "Monte uma linha do tempo da Otan: criação (1949), entrada da Alemanha Ocidental (1955), fim da URSS, expansão para o Leste, guerra na Ucrânia.",
        "A guerra na Ucrânia levou Finlândia (2023) e Suécia (2024) a entrar na Otan, mostrando de novo como o cenário geopolítico molda a aliança.",
        recp(k63),
        (u63,)),
    "64": mc(
        "Trecho da canção **\"Paratodos\"**, de Chico Buarque (1993): \"O meu pai era **paulista** / Meu avô, **pernambucano** / O meu bisavô, **mineiro** / Meu tataravô, **baiano** / [...] Sou um artista brasileiro\".\n\nA pergunta: de que aspecto demográfico deriva a característica familiar descrita?",
        "Cada geração da família nasceu num estado diferente do Brasil: a família foi se deslocando pelo território (Bahia, Minas, Pernambuco, São Paulo). Isso é **migração interna**. Resposta **A**.",
        {"B": "População relativa é a densidade demográfica (habitantes por km²).",
         "C": "A letra não fala de quanto tempo as pessoas vivem.",
         "D": "A letra não fala de mortes.",
         "E": "A letra não trata do número de filhos por mulher."},
        "Cada geração nasceu **num estado diferente**. Que movimento da população explica isso?",
        [rec(k64, "correta", "Plataforma Assaad")],
        [cl(GEO, GEOC, "População e demografia", "Migração interna em letra de Chico Buarque"),
         cl(GEO, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Deslocamentos de população entre regiões brasileiras")],
        "**Objetivo:** relacionar uma informação da canção a um conceito demográfico.\n\n**O que facilita:** os gentílicos de estados diferentes.\n\n**O que dificulta:** quase nada; questão facílima.\n\n" + inep("H11", "facílima", 470) + COM,
        "Peça que os alunos montem a \"árvore migratória\" da própria família, indicando onde nasceu cada geração.",
        "Os dados do Censo 2022 mostram novos padrões de migração interna no Brasil, como a migração de retorno ao Nordeste e o crescimento de cidades médias.",
        recp(k64),
        (u64,)),
    "65": mc(
        "Texto do jornal *A Imprensa* (1914): as crianças **devem saudar** as pessoas distintas, os professores e as senhoras conhecidas; **não devem** empurrar ninguém nem cortar o passo dos transeuntes; não escrever nas paredes; nunca atirar pedras; não jogar cascas de frutas no chão; nunca fitar de propósito pessoas com deficiência nem rir de defeito físico do próximo.\n\nA pergunta: o que esse discurso sobre a infância visava promover?",
        "O texto lista regras de comportamento em público: cumprimentar, não empurrar, não sujar, não zombar dos outros. São **normas sociomorais de civilidade**, isto é, de boa convivência na cidade. Resposta **C**.",
        {"A": "Não há orientações religiosas ou litúrgicas.",
         "B": "As regras são concretas (não atirar pedras, saudar professores), não valores abstratos.",
         "D": "Não se fala em castigos ou disciplina arcaica; são regras de convivência.",
         "E": "Não há referência a teorias pedagógicas estrangeiras."},
        "Os verbos do texto (**saudar, não empurrar, não escrever nas paredes, não rir**) tratam de quê?",
        [rec(k65, "correta", "Plataforma Assaad"), rec(a65, "analise", "Projeto Agatha")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Civilidade e normas de conduta infantil no início do século XX"),
         cl(HIS, HISC, "Brasil República (1889-1930)", "Imprensa e projeto civilizador urbano")],
        "**Objetivo:** identificar a finalidade de um discurso normativo da imprensa.\n\n**O que facilita:** o texto é uma lista de regras de convivência.\n\n**O que dificulta:** B pode atrair por associar civilidade a cidadania; mas as normas são concretas.\n\n" + inep("H11", "fácil", 565) + COM,
        "Compare as regras de 1914 com um regimento escolar atual: o que mudou e o que permanece?",
        "Campanhas de convivência no transporte público e nas escolas continuam a promover normas de civilidade.",
        recp(k65, a65),
        (u65, v65,)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém, 1º dia (caderno 1, azul): questões 66 a 75 (Ciências Humanas)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D1_CD1"
FIL, HIS, GEO, SOC = "Filosofia", "História", "Geografia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2025_PV_impresso_D3_CD1.pdf"
MEMO = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-1-questao-{n}"
HPM = "https://hplusmed.com.br/resolve/enem/2025/belem/questao-{n}/"
HPM_IDX = "https://hplusmed.com.br/resolve/enem/2025/belem/"
PFN_CAT = "https://profinho.com.br/blog/category/resolucao-de-questoes-enem/"
PFN69 = "https://profinho.com.br/blog/questao/humanas/enem-2025-para/dia-1-questao-69"
HUB69 = "https://enemhub.com.br/questao/enem-2025-para-geografia-013"

novo("hpm_idx", "Aplicação de Belém resolvida: gabarito e lista de questões", HPM_IDX, "comentario")
novo("pfn_cat", "Questões do ENEM resolvidas: Linguagens e Humanas (índice)", PFN_CAT, "comentario")
for n in (66, 67, 69, 70, 72, 73, 74):
    novo(f"memo{n}", f"Questão {n}: resolução passo a passo", MEMO.format(n=n), "comentario")
for n in (73, 74):
    novo(f"hpm{n}", f"Questão {n} resolvida e comentada", HPM.format(n=n), "comentario")
novo("pfn69", "Questão 69: a fome na região demarcada (comentário)", PFN69, "comentario")
novo("hub69", "Questão 69 (climatologia): enunciado e gabarito", HUB69, "comentario")
novo("intol_br", "Intolerância religiosa no Brasil (inclui o Código Penal de 1890)", "https://pt.wikipedia.org/wiki/Intoler%C3%A2ncia_religiosa_no_Brasil", "wikipedia")
novo("espiritismo_br", "História do espiritismo no Brasil (o artigo 157 do Código de 1890)", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_do_espiritismo_no_Brasil", "wikipedia")
novo("filo_lib", "Filosofia da libertação (Enrique Dussel)", "https://pt.wikipedia.org/wiki/Filosofia_da_liberta%C3%A7%C3%A3o", "wikipedia")
novo("colonialidade", "Colonialidade do poder", "https://pt.wikipedia.org/wiki/Colonialidade_do_poder", "wikipedia")
novo("descobrimento", "Descobrimento da América", "https://pt.wikipedia.org/wiki/Descobrimento_da_Am%C3%A9rica", "wikipedia")
novo("jevons", "Paradoxo de Jevons", "https://pt.wikipedia.org/wiki/Paradoxo_de_Jevons", "wikipedia")
novo("decrescimento", "Decrescimento", "https://pt.wikipedia.org/wiki/Decrescimento_sustent%C3%A1vel", "wikipedia")
novo("carestia", "Carestia (fome)", "https://pt.wikipedia.org/wiki/Carestia", "wikipedia")
novo("agua_sahel", "Captação de água da chuva no Sahel", "https://pt.wikipedia.org/wiki/Capta%C3%A7%C3%A3o_de_%C3%A1gua_da_chuva_no_Sahel", "wikipedia")
novo("agostinho", "Agostinho de Hipona", "https://pt.wikipedia.org/wiki/Agostinho_de_Hipona", "wikipedia")
novo("confissoes", "Confissões (Agostinho)", "https://pt.wikipedia.org/wiki/Confiss%C3%B5es", "wikipedia")
novo("filo_medieval", "Filosofia medieval", "https://pt.wikipedia.org/wiki/Filosofia_medieval", "wikipedia")
novo("agric_sust", "Agricultura sustentável", "https://pt.wikipedia.org/wiki/Agricultura_sustent%C3%A1vel", "wikipedia")
novo("plantio_direto", "Plantio direto", "https://pt.wikipedia.org/wiki/Plantio_direto", "wikipedia")
novo("liberalismo_cl", "Liberalismo clássico", "https://pt.wikipedia.org/wiki/Liberalismo_cl%C3%A1ssico", "wikipedia")
novo("montesquieu", "Montesquieu (O Espírito das Leis)", "https://pt.wikipedia.org/wiki/O_Esp%C3%ADrito_das_Leis", "wikipedia")
novo("identidade_cult", "Identidade cultural (inclui Stuart Hall)", "https://pt.wikipedia.org/wiki/Identidade_cultural", "wikipedia")
novo("politica_ident", "Política identitária", "https://pt.wikipedia.org/wiki/Pol%C3%ADtica_identit%C3%A1ria", "wikipedia")
novo("hist_democracia", "História da democracia", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_da_democracia", "wikipedia")
novo("clistenes", "Clístenes", "https://pt.wikipedia.org/wiki/Cl%C3%ADstenes", "wikipedia")
novo("diversidade_cult", "Diversidade cultural", "https://pt.wikipedia.org/wiki/Diversidade_cultural", "wikipedia")
novo("hist_urbanistica", "História da urbanística", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_da_urban%C3%ADstica", "wikipedia")

F = {
    "66": mc(
        "O texto explica que o **Código Penal da República** (de 1890, um ano antes da Constituição de 1891) separou médicos de **curandeiros**, e estes passaram a ser reprimidos pela polícia. Embora a Constituição garantisse a **liberdade de culto** para todas as religiões, o Código permitia perseguir as **religiões negras** e outras religiosidades populares.\n\nA pergunta: como se explica esse paradoxo?",
        "Na teoria, a lei maior garantia liberdade religiosa a todos. Na prática, o Código Penal criou crimes (curandeirismo, espiritismo, magia) que eram aplicados justamente contra terreiros e práticas populares. A contradição revela **valores preconceituosos dentro da própria legislação**. Resposta **D**.",
        {"A": "Um Estado realmente laico não perseguiria religiões específicas; a laicidade não explica o paradoxo, ela é o que foi desrespeitado.",
         "B": "O texto não fala de sistema prisional, e o higienismo foi usado **a favor** da repressão, não refutado.",
         "C": "O ensino jurídico não é mencionado.",
         "E": "A ciência médica foi usada para deslegitimar saberes populares, mas isso é parte do preconceito, não uma valorização neutra que explique o paradoxo."},
        "Quando a lei diz uma coisa e outra lei permite o contrário contra um grupo específico, pense em **preconceito institucionalizado**.",
        [rec("memo66", "correta", "Memorize Vestibular"), rec("intol_br", "analise"), rec("espiritismo_br", "dica")],
        [cl(HIS, HISC, "Brasil República (1889-1930)", "Código Penal de 1890 e perseguição às religiões afro-brasileiras"),
         cl(SOC, SOCC, "Relações étnico-raciais", "Racismo religioso na legislação")],
        "**Objetivo:** identificar a contradição entre a liberdade de culto e a repressão a religiões negras na Primeira República.\n\n**O que facilita:** o texto aponta o paradoxo de forma explícita.\n\n**O que dificulta:** A e E usam termos positivos (laico, científico) que podem parecer adequados a uma república moderna.\n\n**Dados do INEP:** habilidade H12; nível fácil.",
        "Leia com a turma o artigo da Constituição de 1891 sobre liberdade de culto e o artigo do Código Penal de 1890 sobre curandeirismo. Peça que identifiquem quem era atingido na prática.",
        "Ataques a terreiros ainda são registrados no Brasil. A Lei nº 14.532/2023 tornou mais grave a pena de racismo praticado no contexto de atividades religiosas.",
        recp("intol_br", "espiritismo_br"),
        (MEMO.format(n=66), INEP)),
    "67": mc(
        "O filósofo **Enrique Dussel** defende que **1492** marca o \"nascimento da Modernidade\". Ela teria sido \"gestada\" nas cidades medievais europeias, mas só \"nasceu\" quando a Europa pôde se confrontar com o seu \"outro\" e **controlá-lo, vencê-lo, violentá-lo**: quando se definiu como um \"eu\" descobridor e colonizador.\n\nA pergunta: a que evento histórico se refere a tese?",
        "1492 é o ano da chegada de Colombo à América. O \"outro\" vencido e colonizado são os povos americanos. Para Dussel, a Europa se afirmou como centro do mundo moderno a partir da **Conquista da América**. Resposta **C**.",
        {"A": "O Iluminismo é do século XVIII, muito depois de 1492.",
         "B": "A Reforma Protestante começou em 1517 e foi um conflito dentro da Europa cristã, sem um \"outro\" colonizado.",
         "D": "A expansão muçulmana ocorreu a partir do século VII e não colocou a Europa como colonizadora.",
         "E": "As universidades surgiram nas cidades medievais (séculos XI-XIII): são parte da \"gestação\", não do \"nascimento\"."},
        "Datas são pistas fortes: **1492** = chegada de Colombo à América.",
        [rec("memo67", "correta", "Memorize Vestibular"), rec("filo_lib", "enunciado"), rec("colonialidade", "analise"), rec("descobrimento", "dica")],
        [cl(HIS, DIV, "A Conquista da América", "Dussel: 1492 e o nascimento da Modernidade"),
         cl(FIL, FILC, "Filosofia contemporânea", "Filosofia da libertação e crítica eurocêntrica")],
        "**Objetivo:** relacionar uma tese filosófica a um evento histórico.\n\n**O que facilita:** a data 1492.\n\n**O que dificulta:** a linguagem do texto (\"ego descobridor\", \"alteridade constitutiva\") é abstrata; E (universidades) atrai por citar as cidades medievais.\n\n**Dados do INEP:** habilidade H3; nível difícil.",
        "Discuta com a turma a diferença entre \"descobrimento\" e \"conquista\" da América. Quem descobriu quem? Peça que escrevam um parágrafo sobre 1492 do ponto de vista de um povo indígena.",
        "O debate sobre os termos \"descobrimento\" e \"invasão\" aparece todo ano em torno de 12 de outubro e de 22 de abril.",
        recp("colonialidade", "filo_lib"),
        (MEMO.format(n=67), HPM_IDX, INEP)),
    "68": mc(
        "O texto critica as \"tecnologias verdes\" usadas para manter o padrão de vida dos países ricos. Cita o **Paradoxo de Jevons**: quando uma tecnologia torna o uso de um recurso mais eficiente, o **consumo total desse recurso tende a aumentar**. E lembra que, para equipar lojas na Europa com tecnologias \"sustentáveis\", é preciso minerar lítio nos países do Sul, e mineração não é nada verde.\n\nA pergunta: em que contradição se fundamenta o paradoxo?",
        "Tecnologias mais eficientes deveriam ajudar a **preservar** recursos. Mas, como ficam mais baratas de usar, estimulam **mais consumo**, e a economia acaba gastando ainda mais. O paradoxo está na contradição entre **preservação e consumo**. Resposta **D**.",
        {"A": "O texto não opõe empresas a ambientalistas.",
         "B": "Governo e sociedade não aparecem em conflito.",
         "C": "O texto cita Norte e Sul (mineração de lítio), mas o **paradoxo de Jevons** em si trata de eficiência e aumento do consumo, não da relação entre países.",
         "E": "Não há menção a saberes populares."},
        "Paradoxo de Jevons em uma frase: **eficiência barateia, barateamento aumenta o uso**.",
        [rec("jevons", "correta"), rec("decrescimento", "dica"), rec("pfn_cat", "analise", "Profinho")],
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Paradoxo de Jevons: eficiência tecnológica e aumento do consumo"),
         cl(GEO, AMB, "Origem e evolução do conceito de sustentabilidade", "Crítica às tecnologias verdes e à mineração no Sul global")],
        "**Objetivo:** compreender o Paradoxo de Jevons como contradição entre preservação e consumo.\n\n**O que facilita:** o texto define o paradoxo.\n\n**O que dificulta:** C atrai porque o texto fala de Norte e Sul; é preciso perceber que a pergunta é sobre o **paradoxo**.\n\n**Dados do INEP:** habilidade H28; nível fácil. Não foram encontradas resoluções comentadas desta questão; um índice do Profinho a descreve como \"consumo e paradoxo de Jevons\" e o gabarito D aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Exemplo do dia a dia: lâmpadas de LED gastam menos, mas hoje deixamos mais luzes acesas e temos telas por toda parte. Peça que os alunos encontrem outros exemplos de efeito rebote.",
        "O lítio, usado em baterias de carros elétricos e celulares, é minerado em países como Chile, Argentina, Bolívia e também no Brasil (Vale do Jequitinhonha), com impactos ambientais e sociais.",
        recp("jevons", "decrescimento"),
        (PFN_CAT, HPM_IDX, INEP)),
    "69": mc(
        "O mapa (OCHA/ONU, 2012) mostra a faixa do **Sahel**, ao sul do Saara, com milhões de pessoas em insegurança alimentar e crianças com desnutrição em Níger, Mali, Burkina Faso, Chade e vizinhos. O texto, de Médicos Sem Fronteiras, diz que a desnutrição infantil ali costuma ficar perto do limite de alerta, e qualquer fator que reduza o acesso a alimentos gera crise.\n\nA pergunta: além dos fatores socioeconômicos, qual é a causa da fome na região?",
        "O Sahel é uma faixa **semiárida**, com chuvas concentradas em poucos meses e muito irregulares. Quando as chuvas falham, vêm **estiagens prolongadas**: as lavouras se perdem, os rebanhos morrem e falta água. É a principal causa natural das crises de fome na região. Resposta **E**.",
        {"A": "A erosão do solo existe, mas é consequência da seca e do uso do solo, não a causa principal das crises.",
         "B": "Poluição da água não é o problema central do Sahel; o problema é a **falta** de água.",
         "C": "O calor é constante na região; o que define as crises é a falta de chuva por longos períodos.",
         "D": "Pragas de gafanhotos já atingiram a região, mas são episódicas; a causa estrutural é a seca."},
        "Sahel = transição entre o deserto e a savana. Pense em **clima semiárido e secas**.",
        [rec("memo69", "correta", "Memorize Vestibular"), rec("pfn69", "C", "Profinho"), rec("hub69", "analise", "EnemHub"), rec("carestia", "dica"), rec("agua_sahel", "A")],
        [cl(GEO, AMB, "Situação geral da atmosfera e classificação climática", "Clima semiárido do Sahel e estiagens prolongadas"),
         cl(GEO, AMB, "As questões ambientais contemporâneas", "Seca, insegurança alimentar e desnutrição na África")],
        "**Objetivo:** relacionar a fome no Sahel a um fator climático, usando um mapa temático.\n\n**O que facilita:** a localização do Sahel é conhecida em Geografia.\n\n**O que dificulta:** C (ondas de calor) e D (gafanhotos) são fenômenos reais da região, mas não a causa estrutural.\n\n**Dados do INEP:** habilidade H27; nível mediano.",
        "Compare o Sahel com o Semiárido brasileiro: chuvas irregulares, secas longas, técnicas de convivência (cisternas, barragens subterrâneas, meias-luas). Discuta por que a mesma seca vira crise de fome em um lugar e não em outro.",
        "As secas na África subsaariana se tornaram mais frequentes nas últimas décadas, e as mudanças climáticas agravam a insegurança alimentar no Sahel, tema presente nas negociações da COP.",
        recp("carestia", "agua_sahel"),
        (MEMO.format(n=69), PFN69, HUB69, INEP)),
    "70": mc(
        "No trecho das **Confissões**, Agostinho diz a Deus que, com certeza e sem dúvida, O ama: Deus tocou seu coração com Sua palavra, e o céu, a terra e tudo o que existe o chamam a amá-Lo.\n\nA pergunta: na visão do autor, que característica tem o ser humano?",
        "Para Agostinho, o ser humano foi criado por Deus e só encontra a **felicidade plena** quando se volta para Ele. Tudo na criação aponta para o Criador. O ser humano **depende da ordem divina** para se realizar. Resposta **C**.",
        {"A": "O texto não fala de política; Agostinho, aliás, escreveu sobre a cidade terrena e a cidade de Deus, sem pregar abstenção política.",
         "B": "A ideia de autonomia como libertação é moderna (Iluminismo, Kant). Em Agostinho, a liberdade verdadeira vem de Deus.",
         "D": "Prosperidade pelo trabalho lembra a ética protestante analisada por Weber, muitos séculos depois.",
         "E": "Imperativo categórico é conceito de Kant (século XVIII); é anacrônico para Agostinho (séculos IV-V)."},
        "Elimine os **anacronismos**: conceitos de autores muito posteriores (Kant, Weber) não servem para explicar um pensador do século IV.",
        [rec("memo70", "correta", "Memorize Vestibular"), rec("agostinho", "enunciado"), rec("confissoes", "dica"), rec("filo_medieval", "E")],
        [cl(FIL, FILC, "Filosofia medieval", "Agostinho: dependência de Deus para a felicidade plena"),
         cl(FIL, FILC, "Ética e moral", "Felicidade e amor a Deus na patrística")],
        "**Objetivo:** reconhecer a concepção agostiniana de ser humano.\n\n**O que facilita:** o tom de devoção do trecho.\n\n**O que dificulta:** B e E usam conceitos filosóficos conhecidos, mas de outros autores e épocas.\n\n**Dados do INEP:** habilidade H2; nível mediano.",
        "Monte uma linha do tempo da Filosofia (Agostinho, Tomás de Aquino, Descartes, Kant, Weber) e peça que os alunos posicionem as ideias de cada alternativa. O exercício mostra como eliminar anacronismos.",
        "As Confissões, escritas por volta do ano 400, são consideradas uma das primeiras autobiografias da tradição ocidental.",
        recp("agostinho", "confissoes"),
        (MEMO.format(n=70), HPM_IDX, INEP)),
    "71": mc(
        "O texto, da revista Estudos Avançados, diz que a alimentação envolve uma longa **cadeia de produção** que começa no campo (sementes, mudas, insumos, plantio, colheita), na qual os elementos da natureza têm papel crucial, mas cada vez mais envolvidos por questões tecnológicas, financeiras e sociais. Nas etapas do campo, a relação com a sustentabilidade é clara; o próprio termo nasceu com forte influência da agricultura.\n\nA pergunta: que medida contribui para a sustentabilidade da alimentação?",
        "Se a sustentabilidade da alimentação começa no **campo**, a medida mais direta é cuidar de como se planta: conservar o solo, usar a água com cuidado, fazer rotação de culturas, usar menos insumos que degradam o ambiente. Isso é o **manejo das técnicas no cultivo**. Resposta **B**.",
        {"A": "Renda maior pode melhorar o acesso à comida, mas não torna a produção sustentável.",
         "C": "Manter os padrões de consumo atuais não resolve os impactos ambientais da produção.",
         "D": "Rodovias ajudam a escoar a produção, mas o texto destaca as etapas no campo.",
         "E": "O uso intensivo de adubo químico pode contaminar solo e água; não é uma medida de sustentabilidade."},
        "Releia onde o texto diz que a relação com a sustentabilidade é \"clara\": nas **etapas produtivas, no campo**.",
        [rec("agric_sust", "correta"), rec("plantio_direto", "dica"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Manejo sustentável no cultivo de alimentos"),
         cl(GEO, AMB, "Origem e evolução do conceito de sustentabilidade", "Sustentabilidade na cadeia alimentar")],
        "**Objetivo:** relacionar sustentabilidade alimentar a práticas de manejo agrícola.\n\n**O que facilita:** os distratores fogem do campo (renda, rodovias) ou são insustentáveis (adubo químico).\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H28; nível fácil. Não foram encontradas resoluções comentadas desta questão; o gabarito B aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Peça que os alunos pesquisem uma técnica de manejo sustentável (plantio direto, rotação de culturas, adubação verde, controle biológico) e expliquem como ela protege o solo ou a água.",
        "A agricultura familiar e os sistemas agroecológicos ganharam espaço em programas públicos como o PAA e a alimentação escolar (PNAE), que compram alimentos de pequenos produtores.",
        recp("agric_sust", "plantio_direto"),
        (HPM_IDX, INEP)),
    "72": mc(
        "No trecho de **O Espírito das Leis**, Montesquieu diz que o \"espírito de comércio\" traz consigo frugalidade, economia, moderação, trabalho, sabedoria, tranquilidade, ordem e regra; e que, enquanto esse espírito existir, as riquezas que ele produz não têm mau efeito.\n\nA pergunta: que doutrina econômica se articula com essas ideias?",
        "Montesquieu elogia o **comércio** como fonte de virtudes e de riqueza benéfica. A valorização da liberdade de comércio, do trabalho e da riqueza produzida pela iniciativa privada é um traço fundador do **liberalismo**. Resposta **B**.",
        {"A": "O socialismo critica a acumulação de riqueza privada; o texto a elogia.",
         "C": "O fisiocratismo via a **agricultura** como única fonte de riqueza, não o comércio.",
         "D": "O keynesianismo é do século XX e defende a intervenção do Estado na economia.",
         "E": "\"Regulacionismo\" sugere controle estatal do mercado, oposto ao elogio do espírito comercial."},
        "Comércio livre + virtudes do trabalho + riqueza vista como positiva = **liberalismo**.",
        [rec("memo72", "correta", "Memorize Vestibular"), rec("liberalismo_cl", "analise"), rec("montesquieu", "enunciado")],
        [cl(FIL, FILC, "Filosofia moderna", "Montesquieu e o elogio do espírito de comércio"),
         cl(HIS, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Raízes do liberalismo econômico")],
        "**Objetivo:** associar um texto do século XVIII a uma doutrina econômica.\n\n**O que facilita:** o elogio do comércio é explícito.\n\n**O que dificulta:** C (fisiocracia) é da mesma época, o que confunde quem só pensa na data.\n\n**Dados do INEP:** habilidade H7; nível mediano.",
        "Monte um quadro comparando mercantilismo, fisiocracia, liberalismo e keynesianismo: época, fonte de riqueza, papel do Estado. Depois peça que os alunos classifiquem frases de pensadores.",
        "O debate sobre quanto o Estado deve intervir na economia, herdeiro das discussões entre liberais e seus críticos, segue presente em toda eleição.",
        recp("liberalismo_cl", "montesquieu"),
        (MEMO.format(n=72), INEP)),
    "73": mc(
        "O sociólogo **Stuart Hall** diz que o sujeito, antes visto como tendo uma identidade única e estável, está se tornando **fragmentado**, com várias identidades, às vezes contraditórias. Há multiplicidade de estilos, ênfase no efêmero e **pluralismo cultural**.\n\nA pergunta: que efeito sociopolítico está ligado a esse fenômeno?",
        "Quando as pessoas deixam de se ver só por uma identidade nacional única e passam a se reconhecer também como mulheres, negras, indígenas, LGBTQIA+, imigrantes, jovens etc., esses grupos se organizam e cobram **direitos e reconhecimento**. Um efeito político importante é a **reivindicação de direitos civis**. Resposta **A**.",
        {"B": "A fragmentação e o pluralismo enfraquecem imposições únicas, inclusive religiosas.",
         "C": "Pactos regionais (como Mercosul) são acordos entre Estados, não efeito da fragmentação das identidades.",
         "D": "A fragmentação vai na direção contrária à unificação.",
         "E": "Pluralismo e efemeridade se opõem à manutenção de valores tradicionais."},
        "Identidades plurais → grupos que se reconhecem → **demandas por direitos e visibilidade**.",
        [rec("memo73", "correta", "Memorize Vestibular"), rec("hpm73", "C", "Hplusmed"), rec("identidade_cult", "enunciado"), rec("politica_ident", "analise")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Stuart Hall: identidades fragmentadas na pós-modernidade"),
         cl(SOC, SOCC, "Movimentos sociais", "Política de identidade e reivindicação de direitos")],
        "**Objetivo:** relacionar a fragmentação das identidades a seus efeitos políticos.\n\n**O que facilita:** os distratores B, D e E vão na direção oposta à do texto.\n\n**O que dificulta:** o texto não fala de política; o aluno precisa fazer a ponte entre identidade e reivindicação.\n\n**Dados do INEP:** habilidade H3; nível difícil.",
        "Peça que cada aluno liste cinco identidades que tem (estudante, torcedor, filha, evangélico, nordestina...). Discuta quais delas geram demandas coletivas e movimentos sociais.",
        "Movimentos por direitos de grupos específicos (indígenas, negros, mulheres, pessoas com deficiência, LGBTQIA+) são exemplos atuais da política de identidade discutida por Hall.",
        recp("identidade_cult", "politica_ident"),
        (MEMO.format(n=73), HPM.format(n=73), INEP)),
    "74": mc(
        "O filósofo Francis Wolff explica que, na **pólis**, ao contrário da tribo, das monarquias e da família, **ninguém possui o poder de antemão**: ele não é algo que alguém \"tem\" por nascimento, mas o lugar de uma **disputa pelo reconhecimento público**, sobretudo na democracia ateniense.\n\nA pergunta: que traço das democracias atuais corresponde a esse modelo?",
        "Se o poder não pertence a ninguém por herança e precisa ser conquistado publicamente, o equivalente atual é a **eleição**: os governantes precisam ser escolhidos e são **legitimados pela vontade popular**. Resposta **C**.",
        {"A": "Patriarcas no poder lembram a família e a tribo, justamente o modelo oposto à pólis.",
         "B": "Interesses setoriais existem, mas não correspondem à ideia de poder conquistado pelo reconhecimento público.",
         "D": "Aristocracia é poder por nascimento, o que a pólis democrática rejeita.",
         "E": "Governo hereditário dispensa a disputa pública, o contrário do que o texto descreve."},
        "\"Ninguém possui o poder a priori\" = o poder não é herdado; precisa ser **conquistado e legitimado** publicamente.",
        [rec("memo74", "correta", "Memorize Vestibular"), rec("hpm74", "D", "Hplusmed"), rec("hist_democracia", "dica"), rec("clistenes", "analise")],
        [cl(FIL, FILC, "Filosofia antiga", "Pólis grega: o poder como disputa pública"),
         cl(FIL, "Formas de organização social, movimentos sociais, pensamento político e ação do Estado", "Cidadania e democracia na Antiguidade", "Da democracia ateniense à representação eleitoral")],
        "**Objetivo:** relacionar a concepção grega de pólis à legitimidade democrática atual.\n\n**O que facilita:** A, D e E descrevem formas de poder herdado, claramente opostas ao texto.\n\n**O que dificulta:** B é a única plausível como distrator; é preciso notar que não trata de legitimidade.\n\n**Dados do INEP:** habilidade H24; nível fácil.",
        "Compare democracia ateniense (direta, com sorteio e restrita a homens livres) e democracia atual (representativa, com sufrágio universal). Peça que os alunos apontem avanços e limites de cada uma.",
        "A legitimidade das eleições e a confiança no sistema eleitoral estiveram no centro do debate político brasileiro nos últimos anos.",
        recp("hist_democracia", "clistenes"),
        (MEMO.format(n=74), HPM.format(n=74), INEP)),
    "75": mc(
        "O arquiteto Joseph Rykwert diz que a cidade atual é uma **cidade de contradições**: abriga muitas etnias, classes e religiões; é fragmentada, cheia de contrastes e conflitos e tem **muitas faces**. Para ele, essa abertura é o que torna a cidade atraente, e a falta de uma imagem única pode ser uma **virtude**.\n\nA pergunta: a complexidade das cidades contemporâneas é apresentada como consequência de quê?",
        "A cidade é complexa porque reúne **muitos grupos e culturas diferentes**, que se encontram, se misturam e às vezes entram em conflito. É a **multiplicidade de conexões culturais**. Resposta **C**.",
        {"A": "O texto fala de diversidade, não de valores morais imutáveis.",
         "B": "As diferenças sociais existem e convivem na cidade; não são \"inviáveis\".",
         "D": "O texto diz o contrário: a cidade é fragmentada, não homogênea.",
         "E": "Também é o contrário: não há unidade, há muitas faces."},
        "Quando o texto repete \"muitas\" (etnias, classes, religiões, faces), a resposta está em **multiplicidade**.",
        [rec("diversidade_cult", "correta"), rec("hist_urbanistica", "dica"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(GEO, ORG, "Vida urbana", "Diversidade cultural e complexidade da cidade contemporânea"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Convivência de grupos diferentes no espaço urbano")],
        "**Objetivo:** identificar a causa da complexidade urbana segundo o texto.\n\n**O que facilita:** os distratores contradizem o texto de forma direta.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H11; nível fácil. Não foram encontradas resoluções comentadas desta questão; o gabarito C aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Peça que os alunos façam um \"mapa da diversidade\" do bairro ou da cidade: templos de diferentes religiões, comércios de imigrantes, festas, sotaques. Discuta onde a convivência é tranquila e onde há conflito.",
        "Grandes cidades brasileiras recebem migrantes de outros estados e de outros países, como venezuelanos e haitianos, ampliando sua diversidade cultural.",
        recp("diversidade_cult", "hist_urbanistica"),
        (HPM_IDX, INEP)),
}

salvar(PROVA, F)

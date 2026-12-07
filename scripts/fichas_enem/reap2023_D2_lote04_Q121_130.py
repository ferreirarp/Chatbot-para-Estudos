#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar
from reap2023_D2_comum import BIO, FIS, MEM, PROVA, QUI

novo("nitrificacao", "Nitrificação", "https://pt.wikipedia.org/wiki/Nitrifica%C3%A7%C3%A3o", "wikipedia")
novo("ciclo_n", "Ciclo do nitrogênio", "https://pt.wikipedia.org/wiki/Ciclo_do_nitrog%C3%AAnio", "wikipedia")
novo("bact_nitrif", "Bactérias nitrificantes", "https://pt.wikipedia.org/wiki/Bact%C3%A9rias_nitrificantes", "wikipedia")
novo("reflexao_satelite", "Reflexão de satélite", "https://pt.wikipedia.org/wiki/Reflex%C3%A3o_de_sat%C3%A9lite", "wikipedia")
novo("starlink", "Starlink", "https://pt.wikipedia.org/wiki/Starlink_(sat%C3%A9lite)", "wikipedia")
novo("ceu_noturno", "Céu noturno", "https://pt.wikipedia.org/wiki/C%C3%A9u_noturno", "wikipedia")
novo("fotolise", "Fotólise (da água, no fotossistema II)", "https://pt.wikipedia.org/wiki/Fot%C3%B3lise", "wikipedia")
novo("fotossistema2", "Fotossistema 2", "https://pt.wikipedia.org/wiki/Fotossistema_2", "wikipedia")
novo("fotossintese", "Fotossíntese", "https://pt.wikipedia.org/wiki/Fotoss%C3%ADntese", "wikipedia")
novo("saco_plastico", "Saco de plástico", "https://pt.wikipedia.org/wiki/Saco_de_pl%C3%A1stico", "wikipedia")
novo("poluicao_plastico", "Poluição por plástico", "https://pt.wikipedia.org/wiki/Polui%C3%A7%C3%A3o_por_pl%C3%A1stico", "wikipedia")
novo("sacola_reutil", "Sacola reutilizável", "https://pt.wikipedia.org/wiki/Sacola_reutiliz%C3%A1vel", "wikipedia")
novo("circuito_serie", "Circuito em série (inclui pilhas em série)", "https://pt.wikipedia.org/wiki/Circuito_em_s%C3%A9rie", "wikipedia")
novo("bateria_elet", "Bateria (eletricidade)", "https://pt.wikipedia.org/wiki/Bateria_(eletricidade)", "wikipedia")
novo("lampada_inc", "Lâmpada incandescente", "https://pt.wikipedia.org/wiki/L%C3%A2mpada_incandescente", "wikipedia")
novo("resistividade", "Resistividade", "https://pt.wikipedia.org/wiki/Resistividade", "wikipedia")
novo("resistencia", "Resistência e condutância elétricas", "https://pt.wikipedia.org/wiki/Resist%C3%AAncia_e_condut%C3%A2ncia_el%C3%A9tricas", "wikipedia")
novo("metilamina", "Metilamina", "https://pt.wikipedia.org/wiki/Metilamina", "wikipedia")
novo("trimetilamina", "Trimetilamina (odor de peixe)", "https://pt.wikipedia.org/wiki/Trimetilamina", "wikipedia")
novo("amina", "Amina", "https://pt.wikipedia.org/wiki/Grupo_amino", "wikipedia")
novo("adrenalina", "Adrenalina", "https://pt.wikipedia.org/wiki/Epinefrina", "wikipedia")
novo("glicemia", "Regulagem da glicemia", "https://pt.wikipedia.org/wiki/Regulagem_da_glicemia", "wikipedia")
novo("simpatico", "Sistema nervoso simpático", "https://pt.wikipedia.org/wiki/Sistema_nervoso_simp%C3%A1tico", "wikipedia")
novo("fragmentacao", "Fragmentação de habitat", "https://pt.wikipedia.org/wiki/Fragmenta%C3%A7%C3%A3o_de_habitat", "wikipedia")
novo("corredor_eco", "Corredor ecológico", "https://pt.wikipedia.org/wiki/Corredor_ecol%C3%B3gico", "wikipedia")
novo("conectividade", "Conectividade ecológica", "https://pt.wikipedia.org/wiki/Conectividade_ecol%C3%B3gica", "wikipedia")

F = {
    "121": mc(
        "Um reator para tratar esgoto usa bactérias presas numa espuma. As que ficam **do lado de fora** da espuma fazem **nitrificação**; as de **dentro**, **desnitrificação**.\n\nA pergunta: o que fazem as bactérias da primeira etapa, no exterior da espuma?",
        "A **nitrificação** é feita por bactérias **aeróbicas** (precisam de O₂) e acontece em duas fases:\n- amônia (NH₃/NH₄⁺) → **nitrito** (NO₂⁻);\n- nitrito → **nitrato** (NO₃⁻).\n\nO lado de fora da espuma tem contato com o oxigênio; o lado de dentro, com pouco O₂, favorece a desnitrificação (nitrato → N₂). Resposta **E**.",
        {"A": "Transformar N₂ em fertilizante é uma ideia de fixação do nitrogênio (natural ou industrial), não nitrificação.",
         "B": "Converter nitrato em N₂ é a **desnitrificação**, que o texto coloca no **interior** da espuma (segunda etapa).",
         "C": "Transformar matéria orgânica em amônio é a **amonificação**, feita por decompositores; não é a nitrificação citada.",
         "D": "Capturar N₂ e transformá-lo em amônia é a **fixação biológica** do nitrogênio."},
        "Associe nomes e etapas: **fixação** (N₂ → NH₃), **amonificação** (orgânico → NH₄⁺), **nitrificação** (NH₃ → NO₂⁻ → NO₃⁻, com O₂), **desnitrificação** (NO₃⁻ → N₂, sem O₂).",
        [rec("nitrificacao", "correta"), rec("ciclo_n", "dica"), rec("bact_nitrif", "correta"), rec("mem121", "analise", "Memorize Vestibular")],
        [cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Nitrificação aeróbica: amônia → nitrito → nitrato"),
         cl(BIO, "Ecologia e ciências ambientais", "Noções de saneamento básico", "Reator biológico para remover nitrogênio do esgoto")],
        "**Objetivo:** identificar a etapa do ciclo do nitrogênio chamada nitrificação.\n\n**O que facilita:** o texto diz o nome da etapa (nitrificação).\n\n**O que dificulta:** confundir as etapas do ciclo, principalmente nitrificação com desnitrificação (B) e amonificação (C).\n\n**Dados do INEP:** H9; difícil.",
        "Monte o ciclo do nitrogênio como um \"jogo de cartas\": cada carta tem uma substância (N₂, NH₃, NO₂⁻, NO₃⁻, proteína) e os alunos ligam as cartas com o nome do processo. Depois localize no reator da questão onde cada processo acontece.",
        "Remover nitrogênio do esgoto evita a eutrofização de rios e lagos. No Brasil, o Marco Legal do Saneamento prevê a ampliação do tratamento de esgoto nas próximas décadas.",
        recp("nitrificacao", "ciclo_n", "bact_nitrif", "marco_saneamento"),
        (MEM.format(n=121),)),
    "122": mc(
        "O texto conta que a SpaceX lançou 60 satélites **altamente refletores** e planeja milhares. Astrônomos temem que, no futuro, se veja **mais satélites do que estrelas** em boa parte da noite.\n\nA pergunta: em que se baseia essa preocupação?",
        "Satélites não têm luz própria visível: eles **refletem a luz do Sol**. Logo depois do pôr do sol e antes do amanhecer, o observador na Terra já está no escuro, mas os satélites, lá no alto, ainda são iluminados pelo Sol. Aparecem então como pontos brilhantes **à noite**, atrapalhando a observação das estrelas, que são fontes muito mais fracas para nós. Resposta **A**.",
        {"B": "Os satélites não **emitem** luz visível significativa; o brilho vem da luz solar refletida.",
         "C": "Satélites não funcionam como lentes; não desviam (refratam) a luz das estrelas.",
         "D": "Durante o dia, as estrelas já não são vistas por causa da luz do Sol espalhada pelo céu. O problema dos astrônomos é a noite.",
         "E": "Os satélites ocupam uma parte minúscula do céu; não \"devolvem para o espaço\" a luz das estrelas. O problema é o brilho que eles acrescentam ao céu noturno."},
        "Satélite e Lua brilham pelo mesmo motivo: **refletem a luz do Sol**. E astronomia óptica se faz à **noite**.",
        [rec("reflexao_satelite", "correta"), rec("starlink", "dica"), rec("ceu_noturno", "D"), rec("mem122", "analise", "Memorize Vestibular")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Reflexão e refração", "Satélites refletem luz solar e brilham no céu noturno"),
         cl(FIS, "A Mecânica e o funcionamento do Universo", "Movimentos de corpos celestes", "Satélites em órbita baixa iluminados pelo Sol após o anoitecer")],
        "**Objetivo:** reconhecer que satélites são vistos por reflexão da luz solar e entender o impacto na astronomia.\n\n**O que facilita:** o texto diz que os satélites são \"altamente refletores\".\n\n**O que dificulta:** perceber como um objeto pode refletir luz do Sol durante a noite (precisa pensar na geometria: o satélite está alto e ainda iluminado). D atrai quem para no \"refletir a luz do Sol\" sem ver o período.\n\n**Dados do INEP:** H10; difícil.",
        "Use uma lanterna (Sol), uma bola (Terra) e uma bolinha presa num arame acima dela (satélite). Mostre que a bolinha continua iluminada mesmo quando o ponto da bola embaixo dela já está na sombra.",
        "A constelação Starlink já tem milhares de satélites em órbita, e o tema da poluição do céu por satélites é discutido por astrônomos do mundo todo, incluindo efeitos sobre radiotelescópios.",
        recp("reflexao_satelite", "starlink", "ceu_noturno"),
        (MEM.format(n=122),)),
    "123": mc(
        "O esquema mostra a **etapa fotoquímica** da fotossíntese: a luz excita as clorofilas dos fotossistemas II (P₆₈₀) e I (P₇₀₀), que **perdem elétrons**. Esses elétrons passam por uma cadeia, ajudam a formar ATP e reduzem NADP⁺ a NADPH.\n\nA pergunta: quem repõe os elétrons perdidos pelo **fotossistema II**?",
        "Os elétrons do fotossistema II vêm da **quebra da água** (fotólise):\n\n2 H₂O → O₂ + 4 H⁺ + 4 e⁻\n\nA água doa elétrons (é o **agente redutor**), e por isso o O₂ que as plantas liberam vem da água. Resposta **C**.",
        {"A": "O fotossistema I **recebe** os elétrons que vêm do fotossistema II (pela cadeia); não os devolve ao II.",
         "B": "O complexo de citocromo é parte da **cadeia** que transporta os elétrons do II para o I. Ele passa os elétrons adiante, não repõe os do II.",
         "D": "O ADP recebe fosfato e vira ATP; não doa elétrons.",
         "E": "A luz fornece **energia** para excitar a clorofila, mas não é uma substância e não fornece elétrons."},
        "Na fase clara: **luz dá energia**, **água dá elétrons** (e libera O₂), **NADP⁺ recebe elétrons** no final.",
        [rec("fotolise", "correta"), rec("fotossistema2", "dica"), rec("fotossintese", "dica"), rec("mem123", "analise", "Memorize Vestibular")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Fotólise da água repõe os elétrons do fotossistema II"),
         cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Água como agente redutor na fotossíntese")],
        "**Objetivo:** identificar a origem dos elétrons do fotossistema II.\n\n**O que facilita:** a ideia de que o O₂ da fotossíntese vem da água é conhecida.\n\n**O que dificulta:** o esquema é carregado e A e B estão no caminho dos elétrons, o que confunde quem não sabe a direção do fluxo. A expressão \"agente redutor\" exige ligar a biologia à química.\n\n**Dados do INEP:** H9; dificílima.",
        "Desenhe o \"esquema Z\" da fotossíntese em etapas, com setas mostrando os elétrons: água → PSII → citocromo → PSI → NADP⁺. Pergunte em cada seta quem doa e quem recebe.",
        "Pesquisas de \"fotossíntese artificial\" tentam imitar a quebra da água pela luz para produzir hidrogênio como combustível.",
        recp("fotolise", "fotossistema2", "fotossintese"),
        (MEM.format(n=123),)),
    "124": mc(
        "O texto informa que o Brasil consome cerca de **1,5 bilhão de sacolas plásticas por mês**, muitas vezes com um ou dois produtos dentro, e que o uso exagerado virou alvo dos ambientalistas.\n\nA pergunta: por que o uso excessivo é um risco ambiental?",
        "As sacolas comuns são feitas de plástico (polietileno) que os decompositores praticamente não conseguem degradar: levam **muito tempo para se decompor** e se acumulam em lixões, rios e mares, onde se quebram em pedaços menores (microplásticos). Bilhões de sacolas por ano viram uma enorme quantidade de **lixo persistente**. Resposta **C**.",
        {"A": "O consumo de descartáveis pode crescer, mas isso é uma questão de hábito de consumo; o **risco ambiental** que os ambientalistas apontam está no lixo gerado.",
         "B": "O petróleo é um recurso não renovável, mas a fração usada para sacolas é pequena; esse não é o principal argumento contra elas.",
         "D": "Sacolas não liberam gases tóxicos no solo por si mesmas. O problema é a persistência do material.",
         "E": "A comparação entre industrializados e artesanais não tem relação com o risco ambiental das sacolas."},
        "Pense no destino do material: o que acontece com a sacola **depois** de usada? Material que dura séculos vira problema de lixo.",
        [rec("saco_plastico", "correta"), rec("poluicao_plastico", "dica"), rec("microplastico", "dica"), rec("mem124", "analise", "Memorize Vestibular")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Sacolas plásticas: lixo de difícil decomposição"),
         cl(QUI, "Compostos de Carbono", "Polietileno, poliestireno, PVC, Teflon, náilon", "Polietileno resistente à biodegradação")],
        "**Objetivo:** reconhecer o principal impacto ambiental do plástico descartável.\n\n**O que facilita:** é um tema muito presente no cotidiano.\n\n**O que dificulta:** A e B também são verdadeiras em algum grau; é preciso escolher a que descreve o **risco ambiental** direto.\n\n**Dados do INEP:** H8; classificada como \"para não zerar\" (nota 388), a mais fácil da prova.",
        "Proponha que os alunos contem as sacolas que entram em casa numa semana e estimem o total da turma num ano. Depois discuta alternativas: sacolas retornáveis, cobrança de sacolas, plásticos biodegradáveis e seus limites.",
        "Várias cidades brasileiras passaram a restringir ou cobrar sacolas plásticas em supermercados. Microplásticos já foram encontrados em água, peixes e até no corpo humano.",
        recp("saco_plastico", "poluicao_plastico", "sacola_reutil", "microplastico"),
        (MEM.format(n=124),)),
    "125": mc(
        "Um controle remoto precisa de **3 V**. Há duas pilhas de **1,5 V**. O texto lembra: em **série**, a tensão do conjunto aumenta (e a energia também); em **paralelo**, só a energia aumenta.\n\nOs cinco esquemas: (A) as duas pilhas com os **+ ligados entre si** e os **− ligados entre si**; (B) o **+ de uma ligado ao − da outra**, com os terminais livres indo ao aparelho; (C) as duas pilhas ligadas aos mesmos terminais com **polaridades opostas**; (D) uma pilha invertida em ligação lado a lado (+ de uma com − da outra nos dois fios); (E) ligação em sequência com uma pilha invertida (− de uma ligado ao − da outra).\n\nA pergunta: qual esquema é o correto?",
        "Para somar as tensões (1,5 + 1,5 = **3 V**), as pilhas devem ficar em **série com a mesma orientação**: o **polo positivo de uma ligado ao negativo da outra**, e os dois polos que sobram (um + e um −) vão para o aparelho. É o esquema **B**. Resposta **B**.",
        {"A": "Ligar + com + e − com − é ligação em **paralelo**: a tensão continua 1,5 V (só aumenta a energia disponível).",
         "C": "As duas pilhas estão ligadas entre os mesmos pontos, mas com polaridades opostas: uma tenta descarregar na outra (curto-circuito entre elas), e o aparelho não recebe 3 V.",
         "D": "Também liga as pilhas em paralelo com uma delas invertida: o + de uma encosta no − da outra pelos fios, provocando curto-circuito entre as pilhas.",
         "E": "Está em série, mas com uma pilha **invertida** (− ligado a −): as tensões se opõem e o resultado é 1,5 − 1,5 = 0 V."},
        "Série que soma tensão = **+ com −** em fila, como pilhas enfileiradas dentro de uma lanterna. + com + e − com − é paralelo.",
        [rec("circuito_serie", "correta"), rec("bateria_elet", "dica"), rec("mem125", "analise", "Memorize Vestibular")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Associação de pilhas em série para somar tensões"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Representação gráfica de circuitos", "Leitura de esquemas de ligação de pilhas")],
        "**Objetivo:** reconhecer a associação de geradores em série num esquema.\n\n**O que facilita:** o texto já diz que a série aumenta a tensão.\n\n**O que dificulta:** ler os esquemas (os fios se cruzam) e perceber as pilhas invertidas em C, D e E.\n\n**Dados do INEP:** H6; difícil.\n\n**Observação:** as alternativas são figuras; a descrição dos esquemas nesta ficha foi feita a partir das imagens da prova.",
        "Com pilhas, fios e um LED (ou um multímetro), monte as ligações das cinco alternativas e meça a tensão. Os alunos veem 3 V só em B, 1,5 V em A e 0 V em E.",
        "Baterias de carros elétricos e de celulares são feitas de muitas células ligadas em série (para aumentar a tensão) e em paralelo (para aumentar a capacidade).",
        recp("circuito_serie", "bateria_elet"),
        (MEM.format(n=125),)),
    "126": mc(
        "Lâmpadas incandescentes têm um **filamento de tungstênio**. Ligadas na **mesma tensão**, podem ter potências diferentes.\n\nA pergunta: para ter o **maior brilho**, o filamento deve ser mais curto ou mais comprido, e por quê?",
        "Maior brilho = **maior potência**. Com a tensão fixa, P = U²/R: a potência é maior quando a **resistência é menor**.\n\nPela 2ª lei de Ohm, R = ρ·L/A. Como o material é o mesmo (tungstênio, mesma resistividade ρ), um filamento **mais curto** (L menor) tem **menor resistência**. Resposta **A**.",
        {"B": "Filamento comprido tem resistência maior e, com a mesma tensão, **menor** potência: brilharia menos.",
         "C": "A resistividade é uma propriedade do **material**. Todos os filamentos são de tungstênio; o comprimento não muda a resistividade.",
         "D": "Com resistência menor, a corrente é **maior** (i = U/R), não menor.",
         "E": "Erra duas vezes: filamento comprido dá menos potência, e o comprimento não altera a resistividade."},
        "Com **tensão fixa**, use P = U²/R: menos resistência, mais potência. E não confunda **resistência** (depende do formato) com **resistividade** (depende só do material e da temperatura).",
        [rec("lampada_inc", "correta"), rec("resistividade", "C"), rec("resistencia", "dica"), rec("mem126", "analise", "Memorize Vestibular")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Resistência elétrica e resistividade", "Resistência proporcional ao comprimento do filamento"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "P = U²/R com tensão fixa")],
        "**Objetivo:** relacionar comprimento do filamento, resistência e potência sob tensão constante.\n\n**O que facilita:** a fórmula R = ρL/A é conhecida.\n\n**O que dificulta:** a intuição de que \"mais resistência = mais calor = mais brilho\" (válida com corrente fixa, não com tensão fixa) leva a B. Também a troca entre resistência e resistividade (C, E).\n\n**Dados do INEP:** H5; dificílima.",
        "Pergunte: \"Um chuveiro na posição inverno tem resistência maior ou menor?\". Mostre que, como a tensão da casa é fixa, a posição mais quente usa a resistência menor. A questão das lâmpadas é o mesmo raciocínio.",
        "As lâmpadas incandescentes deixaram de ser vendidas no Brasil por causa da baixa eficiência: a maior parte da energia vira calor. As de LED gastam bem menos para o mesmo brilho.",
        recp("lampada_inc", "resistividade", "resistencia"),
        (MEM.format(n=126),)),
    "127": mc(
        "O cheiro de peixe vem de **aminas** (R–NH₂); suponha que seja a metilamina (CH₃NH₂, uma **base**, K_b = 5,5 × 10⁻⁴). O chefe quer **neutralizar** o grupo amino. O quadro traz:\n- ClO⁻: K_b = 2,5 × 10⁻⁷ (base);\n- HCO₃⁻: K_b = 2,8 × 10⁻⁸ (base);\n- ácido etanoico (acético): **K_a = 1,8 × 10⁻⁵**;\n- Na⁺: K_a = 1,6 × 10⁻¹⁵;\n- etanol: K_a = 1,3 × 10⁻¹⁶.\n\nA pergunta: qual substância usar?",
        "Para neutralizar uma **base**, é preciso um **ácido**. Entre as opções, só o **ácido acético** tem K_a apreciável (1,8 × 10⁻⁵); Na⁺ e etanol têm K_a tão pequenos que praticamente não liberam H⁺. A reação:\n\nCH₃NH₂ + CH₃COOH → CH₃NH₃⁺ + CH₃COO⁻\n\nO íon formado não é volátil e o cheiro some. É por isso que se usa **limão ou vinagre** no peixe. Resposta **C**.",
        {"A": "O hipoclorito (ClO⁻) é uma **base** (o quadro dá K_b). Base não neutraliza base.",
         "B": "O hidrogenocarbonato também aparece como **base** no quadro (K_b). Não reage com a amina para neutralizá-la.",
         "D": "O Na⁺ tem K_a = 1,6 × 10⁻¹⁵: acidez desprezível. O NaCl não neutraliza a amina.",
         "E": "O etanol tem K_a = 1,3 × 10⁻¹⁶: é ainda menos ácido. Não neutraliza a amina."},
        "Amina = **base** (cheiro de peixe). Para neutralizar, use **ácido** (limão, vinagre). No quadro, procure o maior **K_a**.",
        [rec("metilamina", "correta"), rec("trimetilamina", "dica"), rec("amina", "dica"), rec("mem127", "analise", "Memorize Vestibular")],
        [cl(QUI, "Água", "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Neutralização da metilamina por ácido acético"),
         cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Comparação de forças de ácidos e bases por K_a e K_b")],
        "**Objetivo:** escolher um reagente de neutralização com base em constantes de acidez e basicidade.\n\n**O que facilita:** a ligação com o cotidiano (limão no peixe).\n\n**O que dificulta:** o quadro mistura K_a e K_b; quem compara só os números sem olhar se é ácido ou base pode marcar A (maior valor de K_b).\n\n**Dados do INEP:** H7; difícil.",
        "Teste com indicador natural (repolho roxo): água de lavar peixe, vinagre e a mistura dos dois. Depois explique por que o cheiro diminui: a amina vira um íon que não evapora.",
        "O odor de peixe estragado vem principalmente da trimetilamina, formada pela decomposição de substâncias do peixe; quanto mais cheiro, menos fresco o peixe.",
        recp("metilamina", "trimetilamina", "amina"),
        (MEM.format(n=127),)),
    "128": mc(
        "As **anfetaminas** são usadas como moderadores de apetite. Elas estimulam a produção de **adrenalina**, um hormônio **catabólico** (que quebra reservas para liberar energia). O excesso pode causar alterações perigosas.\n\nA pergunta: qual alteração aparece com o uso indevido?",
        "A adrenalina prepara o corpo para \"luta ou fuga\": aumenta o coração, a pressão e a disponibilidade de energia. Um efeito catabólico típico é estimular o fígado a **quebrar glicogênio** em glicose e soltá-la no sangue. Resultado: **aumento da glicose sanguínea** (glicemia). Resposta **E**.",
        {"A": "A adrenalina contrai vasos e acelera o coração: a pressão arterial **aumenta**.",
         "B": "A frequência cardíaca **aumenta** com a adrenalina.",
         "C": "A adrenalina **dilata** os brônquios (por isso é usada em crises alérgicas graves); não os contrai.",
         "D": "Na reação de \"luta ou fuga\", a digestão fica em segundo plano: as secreções gastrointestinais **diminuem**."},
        "Imagine a situação de susto: coração dispara, pressão sobe, brônquios abrem, digestão para e o corpo **libera glicose** para os músculos. Tudo isso é adrenalina.",
        [rec("adrenalina", "correta"), rec("glicemia", "correta"), rec("simpatico", "dica"), rec("mem128", "analise", "Memorize Vestibular")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Efeitos da adrenalina: hiperglicemia e resposta de luta ou fuga"),
         cl(BIO, "Qualidade de vida das populações humanas", "Aspectos sociais da biologia: uso indevido de drogas; gravidez na adolescência; obesidade", "Uso indevido de anfetaminas como moderadores de apetite")],
        "**Objetivo:** prever efeitos fisiológicos do excesso de adrenalina.\n\n**O que facilita:** a palavra \"catabólico\" no texto aponta para liberação de energia (glicose).\n\n**O que dificulta:** as alternativas erradas trazem os efeitos com o sentido invertido; exige conhecer cada efeito da adrenalina.\n\n**Dados do INEP:** H30; dificílima.",
        "Monte com a turma uma tabela \"simpático × parassimpático\" com coração, pressão, brônquios, pupila, digestão e glicemia. Use a questão para discutir os riscos dos remédios para emagrecer sem acompanhamento médico.",
        "A venda de inibidores de apetite à base de anfetaminas é controlada pela Anvisa, e o tema volta ao debate a cada nova onda de remédios para emagrecer.",
        recp("adrenalina", "glicemia", "simpatico"),
        (MEM.format(n=128),)),
    "129": mc(
        "O texto lista causas da **perda de biodiversidade**: espécies exóticas, destruição de hábitats e caça predatória. Essa perda reduz o potencial de gerar alimentos e medicamentos.\n\nA pergunta: que medida efetiva reduz esse impacto?",
        "Se a principal causa é a perda e a degradação dos hábitats, a medida que ataca a raiz é **recuperar os ambientes**: o **plantio de espécies nativas** recompõe a vegetação, devolve alimento e abrigo à fauna e ainda ocupa espaço que poderia ser tomado por exóticas. Resposta **A**.",
        {"B": "Endocruzamento (cruzamento entre parentes) **reduz** a variabilidade genética e aumenta doenças hereditárias: piora a situação.",
         "C": "A criação em cativeiro pode salvar espécies à beira da extinção, mas não recupera os hábitats nem a variedade de espécies no ambiente; é uma medida complementar.",
         "D": "**Isolar** fragmentos impede a troca de indivíduos e genes entre eles e aumenta o risco de extinção local. O que ajuda é **conectar** fragmentos (corredores).",
         "E": "Espécies com o mesmo nicho **competem** pelos mesmos recursos; mantê-las juntas não aumenta a biodiversidade e pode levar à exclusão de uma delas."},
        "Ataque a **causa**: se o problema é perder hábitat, a solução é **restaurar o hábitat** com espécies do próprio lugar.",
        [rec("restauracao", "correta"), rec("decada_restauracao", "dica"), rec("fragmentacao", "D"), rec("mem129", "analise", "Memorize Vestibular")],
        [cl(BIO, "Ecologia e ciências ambientais", "Conservação e recuperação de ecossistemas", "Plantio de espécies nativas na recuperação de hábitats"),
         cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Causas da perda de biodiversidade e medidas de conservação")],
        "**Objetivo:** escolher uma medida eficaz de conservação da biodiversidade.\n\n**O que facilita:** A é a única que recompõe o ambiente.\n\n**O que dificulta:** C e D parecem medidas de proteção (\"cativeiro\", \"isolar para proteger\"), e o aluno precisa saber que isolar fragmentos é prejudicial. Foi classificada como uma das mais difíceis da prova, provavelmente por esses atrativos.\n\n**Dados do INEP:** H4; classificada como \"impossível\" (nota 798).",
        "Discuta com a turma \"isolar\" × \"conectar\": mostre imagens de corredores ecológicos e de fragmentos de mata cercados por plantações. Ligue com a questão 130 desta prova, que trata do mesmo assunto com dados genéticos.",
        "A ONU declarou 2021-2030 a Década da Restauração de Ecossistemas. No Brasil, projetos de restauração da Mata Atlântica plantam espécies nativas para reconectar fragmentos.",
        recp("restauracao", "decada_restauracao", "fragmentacao", "corredor_eco"),
        (MEM.format(n=129),)),
    "130": mc(
        "Pesquisadores compararam a variabilidade genética de um marsupial (*Caluromys philander*) em duas paisagens: **contínua** (Pontos 1 e 2) e **fragmentada** pela soja (Fragmentos 1 e 2). O quadro mostra o genótipo de 10 indivíduos em cada área:\n- **Ponto 1**: alelos A1, A2 e A3; 6 heterozigotos;\n- **Ponto 2**: alelos A2, A3 e A4; 5 heterozigotos;\n- **Fragmento 1**: 8 indivíduos A1A1, 1 A2A2 e 1 A2A1;\n- **Fragmento 2**: 9 indivíduos A3A3 e 1 A2A2.\n\nA pergunta: qual estratégia é eficiente para conservar a espécie?",
        "Nos **fragmentos**, quase todos os indivíduos são **homozigotos** e há poucos alelos: a variabilidade genética caiu. Isso acontece porque as populações ficaram pequenas e **isoladas**: há cruzamento entre parentes e deriva genética, e não chegam genes de fora. Na paisagem contínua, onde os animais circulam, há mais alelos e mais heterozigotos.\n\nA estratégia é, então, **manter (ou restaurar) a conectividade** entre os fragmentos, por exemplo com corredores de vegetação, para que os animais e seus genes circulem. Resposta **C**.",
        {"A": "Fragmentar o hábitat é a causa da perda de variabilidade mostrada nos dados.",
         "B": "Barreiras **reduzem** o fluxo gênico, o contrário do que os dados indicam como necessário.",
         "D": "Diminuir a dispersão isola ainda mais as populações e reduz a troca de genes.",
         "E": "Acasalamento entre aparentados (endocruzamento) aumenta a homozigose, que já é o problema dos fragmentos."},
        "Muito homozigoto e poucos alelos = população **isolada**. Remédio: **fluxo gênico**, ou seja, conectar.",
        [rec("corredor_eco", "correta"), rec("fragmentacao", "dica"), rec("conectividade", "dica"), rec("deriva", "E"), rec("mem130", "analise", "Memorize Vestibular")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Aspectos genéticos da formação e manutenção da diversidade biológica", "Perda de variabilidade genética em fragmentos isolados"),
         cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Conectividade entre fragmentos e fluxo gênico")],
        "**Objetivo:** interpretar dados genotípicos e propor uma estratégia de conservação.\n\n**O que facilita:** as alternativas A, B, D e E apontam todas no sentido de isolar; só C conecta.\n\n**O que dificulta:** ler o quadro e perceber a homozigose nos fragmentos. Quem não lê o quadro pode achar que isolar \"protege\".\n\n**Dados do INEP:** H4; difícil.",
        "Peça que os alunos contem, para cada coluna do quadro, quantos alelos diferentes aparecem e quantos heterozigotos há. Os números falam por si. Depois relacione com a questão 129 (isolar fragmentos é ruim).",
        "Corredores ecológicos e passagens de fauna sobre e sob rodovias são cada vez mais usados no Brasil para reconectar populações separadas por estradas e plantações.",
        recp("corredor_eco", "fragmentacao", "conectividade", "deriva", "corredor_serra_mar"),
        (MEM.format(n=130),)),
}

salvar(PROVA, F)

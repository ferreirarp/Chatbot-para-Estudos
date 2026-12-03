#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém (COP 30), 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-2-questao-{n}"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2025-cop30/2dia/enem2025-cop30_2dia.pdf"

novo("obj_belem", "Resolução comentada do 2º dia do ENEM 2025 – COP 30/Belém (Curso Objetivo, PDF)", OBJ, "comentario")
for n in range(101, 111):
    novo(f"mem{n}", f"Resolução da questão {n} do ENEM 2025 Belém (caderno azul)", MEM.format(n=n), "comentario")
W = "https://pt.wikipedia.org/wiki/"
novo("energia_fv", "Energia solar fotovoltaica", W + "Energia_solar_fotovoltaica", "wikipedia")
novo("celula_solar", "Célula solar", W + "C%C3%A9lula_solar", "wikipedia")
novo("rumen", "Rúmen", W + "R%C3%BAmen", "wikipedia")
novo("dioxido_enxofre", "Dióxido de enxofre", W + "Di%C3%B3xido_de_enxofre", "wikipedia")
novo("acido_sulfurico", "Ácido sulfúrico", W + "H2SO4", "wikipedia")
novo("halogenio", "Halogênio", W + "Halog%C3%AAnio", "wikipedia")
novo("fuso_mitotico", "Fuso mitótico", W + "Fuso_mit%C3%B3tico", "wikipedia")
novo("placa_equatorial", "Placa equatorial", W + "Placa_equatorial", "wikipedia")
novo("estequiometria", "Estequiometria", W + "Estequiometria", "wikipedia")
novo("hidroxido_calcio", "Hidróxido de cálcio", W + "Hidr%C3%B3xido_de_c%C3%A1lcio", "wikipedia")
novo("sulfato_chumbo", "Sulfato de chumbo(II)", W + "Sulfato_de_chumbo(II)", "wikipedia")
novo("dupla_troca", "Reação de dupla troca", W + "Rea%C3%A7%C3%A3o_de_dupla_troca", "wikipedia")
novo("leis_newton", "Leis de Newton", W + "Leis_de_Newton", "wikipedia")
novo("forca_normal", "Força normal", W + "For%C3%A7a_normal", "wikipedia")
novo("entalpia", "Entalpia", W + "Entalpia", "wikipedia")
novo("calor_combustao", "Calor de combustão", W + "Calor_de_combust%C3%A3o", "wikipedia")
novo("gnv", "Gás natural veicular", W + "G%C3%A1s_natural_veicular", "wikipedia")

F = {
    "101": mc(
        "O texto apresenta o **RNA de interferência (RNAi)**, descoberta que ganhou o Nobel de 2006: pequenas moléculas de RNA atrapalham a expressão de um gene, normalmente **destruindo o RNA mensageiro (RNAm)** daquele gene **no citoplasma**.\n\nA pergunta: que etapa da expressão gênica é bloqueada?",
        "Relembre o caminho: **DNA → (transcrição, no núcleo) → RNAm → (tradução, no citoplasma, nos ribossomos) → proteína**.\n\nO RNAi age **depois** que o RNAm já foi feito e já saiu do núcleo: ele destrói o RNAm no citoplasma. Sem RNAm, o ribossomo não tem a \"receita\" e a proteína não é produzida. O que fica inibido é a **tradução**. Resposta **C**.",
        {"A": "A síntese do RNAm (transcrição) acontece normalmente; o RNAi destrói o RNAm **depois** de pronto.",
         "B": "O texto diz que a destruição ocorre **no citoplasma**, ou seja, o RNAm já saiu do núcleo.",
         "D": "O RNAm não fabrica ribossomos; os ribossomos são feitos de RNA ribossômico e proteínas.",
         "E": "Quem carrega os aminoácidos é o RNA **transportador**, não o mensageiro."},
        "Localize **onde** o mecanismo age (núcleo ou citoplasma) e **o que** ele destrói. RNAm destruído no citoplasma = tradução bloqueada.",
        [rec("rnai", "correta"), rec("mem101", "analise", "Memorize Vestibular")],
        [cl(BIO, "Moléculas, células e tecidos", "Síntese proteica", "RNA de interferência: degradação do RNAm e bloqueio da tradução"),
         cl(BIO, "Moléculas, células e tecidos", "Codificação da informação genética", "Regulação da expressão gênica")],
        "**Objetivo:** localizar a etapa da expressão gênica afetada por um mecanismo descrito no texto.\n\n**O que facilita:** o texto informa que o RNAm é destruído no citoplasma.\n\n**O que dificulta:** confundir os papéis dos três tipos de RNA (D e E) e achar que \"interferir na expressão\" é impedir a transcrição (A).\n\n**Dados do INEP:** habilidade H14; difícil.",
        "Use a analogia da receita: o DNA é o livro de receitas guardado na biblioteca (núcleo); o RNAm é a cópia levada para a cozinha (citoplasma); o RNAi é alguém que rasga a cópia antes de o cozinheiro (ribossomo) usá-la. Peça que os alunos digam o que acontece com o prato.",
        "Já existem remédios aprovados que usam o RNA de interferência para \"silenciar\" genes ligados a doenças raras, e a técnica é estudada no controle de pragas agrícolas.",
        recp("rnai")),
    "102": mc(
        "Uma placa solar tem **potência nominal de 250 W a 25 °C**. Quando esquenta, a potência cai **0,4% da potência nominal para cada grau Celsius** acima disso. A placa chega a **65 °C**.\n\nA pergunta: qual é a menor potência real que ela gera?",
        "**1. Quanto a temperatura subiu:** 65 − 25 = **40 °C**.\n\n**2. Quanto a potência caiu (em %):** 40 × 0,4% = **16%** da potência nominal.\n\n**3. Em watts:** 16% de 250 W = 0,16 × 250 = **40 W**.\n\n**4. Potência real:** 250 − 40 = **210 W**. Resposta **B**.",
        {"A": "230 W corresponde a uma queda de só 20 W (8%), como se a variação de temperatura fosse 20 °C.",
         "C": "190 W corresponde a uma queda de 60 W (24%); não bate com 40 °C × 0,4%.",
         "D": "150 W seria uma queda de 100 W (40%), como se a taxa fosse de 1% por grau em vez de 0,4%.",
         "E": "100 W é 40% de 250 W: resultado de quem calcula a perda (de forma errada) e esquece de subtrair da potência nominal."},
        "Em taxa \"por grau\", primeiro calcule a **variação de temperatura**, depois a **porcentagem total** e só então aplique sobre o valor de referência.",
        [rec("energia_fv", "correta"), rec("celula_solar", "dica"), rec("mem102", "analise", "Memorize Vestibular")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Queda de potência de placa fotovoltaica com o aquecimento"),
         cl("Matemática", "Conhecimentos numéricos", "porcentagem e juros", "Variação percentual proporcional à temperatura")],
        "**Objetivo:** aplicar uma taxa de variação percentual por grau para obter a potência de um dispositivo.\n\n**O que facilita:** os números são redondos e a conta é curta.\n\n**O que dificulta:** o sinal negativo da taxa e a palavra \"menor\" exigem perceber que a maior temperatura dá a menor potência; e é fácil errar a ordem das operações com porcentagem.\n\n**Dados do INEP:** habilidade H6; difícil.",
        "Leve a etiqueta técnica de um painel solar (ou uma foto dela) e mostre o \"coeficiente de temperatura da potência\". Peça que os alunos calculem a potência num dia de 35 °C e num de 15 °C de temperatura da placa.",
        "Em regiões muito quentes, como o Norte e o Nordeste, os projetos de energia solar precisam considerar a perda por aquecimento; ventilar bem a parte de baixo das placas ajuda a reduzir esse efeito.",
        recp("energia_fv", "celula_solar")),
    "103": mc(
        "Para fazer **etanol de segunda geração (2G)**, aproveita-se o **bagaço da cana**. O esquema mostra o processo: extrai-se a **celulose**, que passa por **hidrólise enzimática** e vira **glicose**; a glicose é então fermentada em etanol.\n\nA pergunta: de onde viriam enzimas úteis para a etapa de hidrólise?",
        "A celulose é um polímero de glicose. Para quebrá-la é preciso a enzima **celulase**. Quase nenhum animal produz essa enzima sozinho. Os **bois** conseguem digerir capim porque no **rúmen** (uma parte do estômago) vivem **bactérias** (e outros micro-organismos) que produzem celulase. Essas bactérias são, portanto, uma ótima fonte de enzimas para quebrar a celulose do bagaço. Resposta **C**.",
        {"A": "Gaviões são carnívoros; suas células do intestino não estão adaptadas a digerir celulose.",
         "B": "O suco pancreático humano tem amilase (que quebra amido), mas **não** tem celulase. Por isso as fibras passam pelo nosso intestino sem ser digeridas.",
         "D": "A saliva tem amilase, que age sobre o amido, não sobre a celulose.",
         "E": "O estômago de mamíferos como os macacos produz enzimas que digerem proteínas (pepsina), não celulose."},
        "Celulose = **fibra**. Quem digere fibra? Herbívoros, graças a **micro-organismos** que vivem no seu sistema digestório (rúmen do boi, intestino do cupim).",
        [rec("rumen", "correta"), rec("etanol_br", "enunciado"), rec("mem103", "analise", "Memorize Vestibular")],
        [cl(QUI, "Compostos de Carbono", "Amido, glicogênio e celulose", "Hidrólise enzimática da celulose para etanol 2G"),
         cl(QUI, "Compostos de Carbono", "Proteínas e enzimas", "Celulases de bactérias do rúmen"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Mutualismo entre ruminantes e micro-organismos celulolíticos")],
        "**Objetivo:** escolher uma fonte de enzimas capazes de hidrolisar a celulose.\n\n**O que facilita:** o esquema mostra que a etapa é a quebra da celulose.\n\n**O que dificulta:** é preciso saber que animais, inclusive humanos, não produzem celulase; quem pensa só em \"enzimas digestivas\" pode marcar B ou D (amilases).\n\n**Dados do INEP:** habilidade H29; difícil.",
        "Compare amido e celulose: ambos são polímeros de glicose, mas com ligações diferentes, por isso precisam de enzimas diferentes. Discuta por que o etanol 2G aproveita um resíduo (bagaço) e não compete com a produção de alimentos.",
        "O Brasil tem usinas que produzem etanol de segunda geração a partir do bagaço e da palha da cana; o custo das enzimas é um dos principais desafios para tornar o processo mais barato.",
        recp("rumen", "etanol_br", "fermentacao")),
    "104": mc(
        "O texto explica que **poluentes primários** são lançados direto no ar e que muitos deles **reagem com componentes da atmosfera** (oxigênio, vapor d'água) formando **poluentes secundários**.\n\nA pergunta: qual poluente primário origina um poluente secundário **altamente corrosivo**?",
        "O **dióxido de enxofre (SO₂)**, liberado na queima de combustíveis com enxofre (carvão, diesel), reage com o oxigênio do ar e forma SO₃; o SO₃ reage com a água e forma **ácido sulfúrico (H₂SO₄)**:\n\n2 SO₂ + O₂ → 2 SO₃\nSO₃ + H₂O → H₂SO₄\n\nO ácido sulfúrico é muito corrosivo e é um dos principais componentes da **chuva ácida**, que corrói metais, mármore e monumentos. Resposta **C**.",
        {"A": "O metano é um gás de efeito estufa; sua oxidação no ar não forma um ácido corrosivo.",
         "B": "Os CFCs destroem a camada de ozônio, mas o problema não é a corrosão.",
         "D": "O CO₂ com água forma ácido carbônico, que é **fraco**; ele deixa a chuva levemente ácida mesmo sem poluição, mas não é \"altamente corrosivo\".",
         "E": "O monóxido de carbono é tóxico porque se liga à hemoglobina; ao reagir com o oxigênio, vira CO₂, que não é corrosivo."},
        "Chuva ácida \"forte\" = óxidos de **enxofre** (→ H₂SO₄) e de **nitrogênio** (→ HNO₃). CO₂ dá só ácido fraco.",
        [rec("dioxido_enxofre", "correta"), rec("acido_sulfurico", "dica"), rec("poluicao_atm", "enunciado"), rec("mem104", "analise", "Memorize Vestibular")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "Poluentes primários e secundários: SO₂ e ácido sulfúrico"),
         cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Óxidos ácidos e chuva ácida")],
        "**Objetivo:** identificar a formação de um poluente secundário corrosivo (chuva ácida) a partir de um poluente primário.\n\n**O que facilita:** chuva ácida é tema frequente no ENEM.\n\n**O que dificulta:** o CO₂ (D) também forma ácido com a água e atrai quem não distingue ácido forte de ácido fraco.\n\n**Dados do INEP:** habilidade H18; difícil.",
        "Mostre a reação de um pedaço de giz ou de mármore com vinagre e depois com um ácido mais forte (sob supervisão), e ligue ao desgaste de estátuas e monumentos. Discuta por que a redução do enxofre no diesel diminui a chuva ácida.",
        "A redução do teor de enxofre do diesel vendido no Brasil (diesel S10) diminuiu as emissões de SO₂ dos veículos; a queima de carvão em usinas ainda é uma grande fonte desse gás no mundo.",
        recp("dioxido_enxofre", "acido_sulfurico", "poluicao_atm")),
    "105": mc(
        "Pesquisadores estudaram moléculas que poderiam inibir uma enzima do vírus da covid-19. O texto dá a regra: a **maior atividade** aparece quando o anel aromático tem **substituintes pouco volumosos e moderadamente eletronegativos**. A figura mostra cinco compostos com a mesma estrutura principal, mudando só os grupos no anel:\n- I: **F**\n- II: **Br**\n- III: **CF₃ e Cl**\n- IV: **CF₃ e I**\n- V: **CF₃ e dois Cl**\n\nA pergunta: qual deve ter a maior atividade antiviral?",
        "Aplique as duas condições:\n\n**1. Pouco volumoso:** III, IV e V têm o grupo **CF₃** mais um ou dois halogênios: são os mais volumosos. Sobram I e II, com um único átomo no anel.\n\n**2. Moderadamente eletronegativo:** o **flúor** (I) é o elemento **mais eletronegativo** da tabela, não \"moderado\". O **bromo** (II) é menos eletronegativo que F e Cl, mas ainda bem eletronegativo: é o \"moderado\".\n\nO composto que atende às duas condições é o **II**. Resposta **B**.",
        {"A": "O flúor é pequeno, mas é o **mais** eletronegativo de todos os elementos, e o texto pede eletronegatividade moderada.",
         "C": "Tem CF₃ e Cl juntos: substituintes volumosos, e o CF₃ é muito eletronegativo.",
         "D": "CF₃ e iodo, que é um átomo grande: o conjunto é volumoso.",
         "E": "É o composto com mais substituintes (CF₃ e dois Cl): o mais volumoso de todos."},
        "Questão de **aplicar critérios** dados no texto: elimine primeiro pelo critério mais fácil de ver (tamanho/quantidade de grupos) e depois decida pelo outro (eletronegatividade: F > Cl > Br > I).",
        [rec("halogenio", "correta"), rec("mem105", "analise", "Memorize Vestibular")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Relação entre estruturas, propriedade e aplicação das substâncias", "Relação estrutura-atividade: volume e eletronegatividade de substituintes"),
         cl(QUI, "Transformações Químicas", "Elementos químicos e Tabela Periódica", "Eletronegatividade dos halogênios")],
        "**Objetivo:** aplicar critérios de estrutura (volume e eletronegatividade dos substituintes) para prever a atividade de um composto.\n\n**O que facilita:** a regra está no texto, e a estrutura principal é igual em todos os compostos; só muda o anel.\n\n**O que dificulta:** as estruturas assustam, e é preciso lembrar a ordem de eletronegatividade dos halogênios e interpretar \"moderadamente\". Quem associa \"pequeno\" a \"melhor\" marca o flúor (A).\n\n**Dados do INEP:** habilidade H2; dificílima.",
        "Peça que os alunos circulem, em cada estrutura, só o que muda entre os compostos. Depois façam uma tabela: substituinte, tamanho, eletronegatividade. A lição é que, em estruturas grandes, o ENEM quase sempre pede para olhar só a parte que varia.",
        "Estudos de relação estrutura-atividade são usados no desenvolvimento de remédios; na pandemia, a principal protease do vírus da covid-19 foi um dos alvos mais estudados para criar antivirais.",
        recp("halogenio")),
    "106": mc(
        "Raízes de cebola foram tratadas com **água de esgoto**. Depois, ao microscópio, apareceram muitas células em **metáfase** com os **cromossomos fora do alinhamento** no plano do meio da célula (plano equatorial).\n\nA pergunta: em que processo a água de esgoto interferiu?",
        "Na **metáfase** da mitose, os cromossomos se alinham no meio da célula (placa equatorial). Quem os puxa e organiza nessa posição são as fibras do **fuso mitótico**, feitas de microtúbulos, presas aos centrômeros.\n\nSe os cromossomos estão em metáfase mas **não alinhados**, o fuso não está funcionando direito. Resposta **C**.",
        {"A": "A replicação do DNA acontece antes, na interfase. O problema observado é a posição dos cromossomos, não a cópia do DNA.",
         "B": "A citocinese (divisão do citoplasma) vem no fim, depois da anáfase e da telófase.",
         "D": "Os cromossomos foram vistos **condensados** (metafásicos); então a condensação ocorreu.",
         "E": "Para os cromossomos chegarem à metáfase, o envoltório nuclear já se desfez. O defeito está no alinhamento."},
        "Associe cada etapa da mitose à estrutura responsável: **alinhamento e separação dos cromossomos = fuso mitótico**.",
        [rec("fuso_mitotico", "correta"), rec("placa_equatorial", "enunciado"), rec("mem106", "analise", "Memorize Vestibular")],
        [cl(BIO, "Moléculas, células e tecidos", "Divisão celular", "Fuso mitótico e alinhamento dos cromossomos na metáfase"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Teste de toxicidade com raiz de cebola (Allium cepa)")],
        "**Objetivo:** relacionar uma alteração observada na metáfase à estrutura celular afetada.\n\n**O que facilita:** a palavra \"alinhados\" remete diretamente ao fuso.\n\n**O que dificulta:** todas as alternativas são etapas reais do ciclo celular; é preciso saber a ordem e a função de cada uma.\n\n**Dados do INEP:** habilidade H15; difícil.",
        "Se houver microscópio, monte lâminas de ponta de raiz de cebola (esmagamento com corante) e procure as fases da mitose. Explique que esse mesmo teste é usado para avaliar a toxicidade de águas e substâncias.",
        "O teste com *Allium cepa* é barato e muito usado em pesquisas brasileiras para avaliar a qualidade de águas de rios e efluentes; substâncias que atrapalham o fuso também são a base de alguns remédios contra o câncer.",
        recp("fuso_mitotico", "placa_equatorial")),
    "107": mc(
        "Vazaram **365 kg de ácido clorídrico (HCl)**. Para neutralizar, usou-se **cal hidratada, Ca(OH)₂**, com **50% a mais** do que o necessário, por segurança. A reação é:\n\n2 HCl + Ca(OH)₂ → CaCl₂ + 2 H₂O\n\nMassas molares: HCl = 36,5 g/mol; Ca(OH)₂ = 74 g/mol.\n\nA pergunta: qual massa de Ca(OH)₂ foi usada?",
        "**1. Mols de HCl:** 365 kg = 365.000 g → 365.000 ÷ 36,5 = **10.000 mol**.\n\n**2. Proporção da equação:** 2 HCl para 1 Ca(OH)₂ → 10.000 ÷ 2 = **5.000 mol** de Ca(OH)₂.\n\n**3. Massa necessária:** 5.000 × 74 = 370.000 g = **370 kg**.\n\n**4. Com 50% a mais:** 370 × 1,5 = **555 kg**. Resposta **B**.",
        {"A": "370 kg é a quantidade exata para neutralizar; faltou somar a margem de 50%.",
         "C": "740 kg sai de quem ignora a proporção 2:1 e usa 10.000 mol de Ca(OH)₂ (sem a margem).",
         "D": "1.110 kg é o erro da proporção (740 kg) somado à margem de 50%.",
         "E": "1.480 kg dobra o valor errado de 740 kg, como se a margem fosse de 100%."},
        "Roteiro de estequiometria: **massa → mol → proporção da equação → massa**. Depois aplique o que o enunciado pede a mais (excesso, pureza, rendimento).",
        [rec("estequiometria", "correta"), rec("hidroxido_calcio", "enunciado"), rec("mem107", "analise", "Memorize Vestibular")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Massa de base para neutralizar ácido com excesso de 50%"),
         cl(QUI, "Água", "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Neutralização de HCl com cal hidratada")],
        "**Objetivo:** fazer um cálculo estequiométrico com proporção diferente de 1:1 e um excesso percentual.\n\n**O que facilita:** os números foram escolhidos para dar contas exatas (365 ÷ 36,5 = 10).\n\n**O que dificulta:** cada distrator corresponde a um erro previsível: esquecer a margem (A), esquecer a proporção 2:1 (C) ou as duas coisas combinadas de outro jeito (D, E).\n\n**Dados do INEP:** habilidade H27; difícil.",
        "Proponha que os alunos montem a resolução e, ao lado, escrevam o erro que levaria a cada alternativa. Isso treina conferir o próprio raciocínio.",
        "Vazamentos de produtos químicos em estradas e indústrias são atendidos por equipes especializadas (como as da Defesa Civil e dos bombeiros), que usam neutralizantes como cal e calcário para reduzir os danos ao ambiente.",
        recp("estequiometria", "hidroxido_calcio")),
    "108": mc(
        "O amarelo de um quadro de Van Gogh perdeu a cor: o pigmento (sulfeto de cádmio) reagiu com o ar e virou **sulfato de cádmio (CdSO₄)**, um sólido esbranquiçado e **solúvel em água**. Para frear isso, passaram um verniz com **íons chumbo (Pb²⁺)**, e se formou uma **camada acinzentada**.\n\nA pergunta: que equação representa a formação dessa camada?",
        "O verniz traz **Pb²⁺ dissolvido**. Ao encontrar o sulfato (SO₄²⁻) do CdSO₄, forma-se **sulfato de chumbo (PbSO₄)**, um dos poucos sulfatos **pouco solúveis**: ele **precipita** e forma a camada sólida. O cádmio fica como **Cd²⁺ em solução**:\n\nCdSO₄ (s) + Pb²⁺ (aq) → PbSO₄ (s) + Cd²⁺ (aq)\n\nRepare que **ninguém muda de carga** (Pb continua +2, Cd continua +2): é uma troca de íons com precipitação, não uma oxirredução. Resposta **C**.",
        {"A": "O verniz tem **íons** Pb²⁺, não chumbo metálico (Pb sólido).",
         "B": "Formar Cd metálico exigiria o cádmio ganhar elétrons (redução), e nada na reação forneceria esses elétrons; a carga não fecha.",
         "D": "O PbSO₄ é pouco solúvel, então não estaria \"em solução\"; e a equação forma CdSO₄, o contrário do que aconteceu.",
         "E": "É a reação no sentido inverso: consome PbSO₄ em vez de formá-lo."},
        "Confira três coisas numa equação: **o estado físico** de cada espécie (o texto diz quem é sólido e quem é íon), **a conservação das cargas** e **o sentido** (o que se forma no fim).",
        [rec("sulfato_chumbo", "correta"), rec("dupla_troca", "dica"), rec("mem108", "analise", "Memorize Vestibular")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Precipitação de sulfato de chumbo (sal pouco solúvel)"),
         cl(QUI, "Representação das transformações químicas", "Balanceamento de equações químicas", "Equação iônica com estados físicos e conservação de carga")],
        "**Objetivo:** representar uma reação de precipitação com os estados físicos corretos.\n\n**O que facilita:** o texto informa que o verniz tem íons Pb²⁺ e que o CdSO₄ é sólido.\n\n**O que dificulta:** a menção a cores e a metais leva a pensar em oxirredução (A, B), e as alternativas diferem só em detalhes de estado físico.\n\n**Dados do INEP:** habilidade H18; difícil.",
        "Faça a precipitação em sala (com material adequado e descarte correto) ou mostre um vídeo de dupla troca com formação de precipitado. Depois peça que os alunos escrevam a equação iônica, indicando (s) e (aq).",
        "A química ajuda a conservar obras de arte: análises de pigmentos explicam por que quadros mudam de cor com o tempo e orientam a restauração.",
        recp("sulfato_chumbo", "dupla_troca")),
    "109": mc(
        "Um atleta treina puxando um pneu com uma fita elástica presa à cintura. A questão considera a situação em que ele está **acelerando** e pergunta sobre a **força de atrito** que o chão faz nele.\n\nA pergunta: o que é essa força de atrito?",
        "Para andar para a frente, o atleta **empurra o chão para trás** com os pés. Pela **3ª lei de Newton (ação e reação)**, o chão empurra os pés do atleta **para a frente** com a mesma intensidade. Essa força do chão sobre o pé é justamente o **atrito** que o impulsiona.\n\nOu seja, o atrito no atleta é a **reação** à força para trás que os pés fazem no solo. Resposta **E**.",
        {"A": "Se o atleta está **acelerando** para a frente, o atrito (para a frente) é **maior** que a força elástica (para trás); se fossem iguais, a velocidade seria constante.",
         "B": "A reação à força normal é a força que o atleta faz **sobre o chão**, para baixo; é outra força, perpendicular ao chão.",
         "C": "O peso do pneu age no pneu, não no atleta; não há relação entre as duas forças.",
         "D": "A reação à força da fita sobre o atleta é a força que o **atleta faz na fita**, não o atrito com o chão."},
        "Par ação-reação: **mesmos dois corpos, trocados** (A em B ↔ B em A). Atrito do chão no pé ↔ força do pé no chão.",
        [rec("leis_newton", "correta"), rec("forca_normal", "B"), rec("mem109", "analise", "Memorize Vestibular")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Leis de Newton", "Terceira lei: atrito no pé como reação à força do pé no chão"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Atrito estático como força motriz na caminhada e na corrida")],
        "**Objetivo:** identificar pares de ação e reação e comparar forças num corpo acelerado.\n\n**O que facilita:** E descreve o par de forma completa.\n\n**O que dificulta:** muitos alunos pensam no atrito como algo que sempre \"atrapalha\" o movimento, e não como a força que empurra o corredor; e confundem \"forças iguais\" (A) com \"par ação-reação\".\n\n**Dados do INEP:** habilidade H3; difícil.",
        "Peça que os alunos andem sobre um skate parado ou sobre um tapete solto: ao \"empurrar o chão\" para trás, o tapete escorrega para trás. Depois desenhem o diagrama de forças do atleta nas três situações (repouso, velocidade constante, acelerado).",
        "Treinos de corrida com resistência (pneus, trenós, elásticos) são comuns na preparação de velocistas e jogadores de futebol para melhorar a força de arrancada.",
        recp("leis_newton", "forca_normal")),
    "110": mc(
        "Um cilindro de **GNV** explodiu liberando **15 m³** de gás, que queimou. Dados: densidade **0,8 kg/m³**; o gás tem **90% de metano (CH₄)**, massa molar **16 g/mol**. O quadro traz as energias de ligação (kJ/mol): **C–H = 414; O=O = 498; C=O = 799; H–O = 460**.\n\nA pergunta: qual é, aproximadamente, a energia liberada?",
        "**1. Quantidade de metano**\n- massa de gás: 15 × 0,8 = **12 kg**;\n- 90% é metano: 0,9 × 12 = **10,8 kg** = 10.800 g;\n- mols: 10.800 ÷ 16 = **675 mol**.\n\n**2. Energia por mol (energias de ligação)**\nCH₄ + 2 O₂ → CO₂ + 2 H₂O\n- ligações quebradas (absorvem): 4 C–H + 2 O=O = 4·414 + 2·498 = 1.656 + 996 = **2.652 kJ**;\n- ligações formadas (liberam): 2 C=O + 4 H–O = 2·799 + 4·460 = 1.598 + 1.840 = **3.438 kJ**;\n- saldo: 2.652 − 3.438 = **−786 kJ/mol** (libera 786 kJ por mol).\n\n**3. Total:** 675 × 786 ≈ **530.550 kJ ≈ 5,3 × 10⁵ kJ**. Resposta **D**.",
        {"A": "Valor bem abaixo do correto. Confira as etapas: 675 mol de metano × 786 kJ/mol dá cerca de 5,3 × 10⁵ kJ.",
         "B": "Corresponde a cerca de metade da energia correta. Um erro de contagem (de mols ou de ligações) leva a valores desse tipo.",
         "C": "Fica abaixo do valor correto; não corresponde à combinação dos dados (675 mol e 786 kJ/mol).",
         "E": "5,9 × 10⁵ kJ é o resultado de quem esquece os **90%** e considera que todo o gás é metano (750 mol × 786 kJ)."},
        "Com energias de ligação: **quebrar absorve, formar libera**. ΔH = (quebradas) − (formadas). Conte as ligações com cuidado: o CO₂ tem **duas** C=O e cada H₂O tem **duas** H–O.",
        [rec("entalpia", "correta"), rec("calor_combustao", "dica"), rec("gnv", "enunciado"), rec("mem110", "analise", "Memorize Vestibular")],
        [cl(QUI, "Transformações Químicas e Energia", "Entalpia", "Entalpia de combustão do metano por energias de ligação"),
         cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Volume, densidade, porcentagem e mol de metano no GNV")],
        "**Objetivo:** combinar estequiometria (volume → massa → mol) e termoquímica (energias de ligação) num só cálculo.\n\n**O que facilita:** os dados estão todos no enunciado e no quadro.\n\n**O que dificulta:** é uma questão longa, com várias etapas e armadilhas: esquecer os 90% (leva a E), contar errado as ligações ou trocar o sinal. Os valores dos distratores A, B e C não correspondem a um erro único evidente.\n\n**Dados do INEP:** habilidade H26; \"impossível\" (a categoria mais difícil da escala).",
        "Faça a resolução em três blocos separados no quadro (quantidade, energia por mol, total) e peça que os alunos confiram as unidades em cada passagem. Use modelos de bolinhas e varetas para contar as ligações do CH₄, O₂, CO₂ e H₂O.",
        "O GNV é usado por táxis e frotas por ser mais barato por quilômetro; os cilindros precisam de inspeção periódica obrigatória justamente por causa do risco de vazamento e explosão.",
        recp("entalpia", "calor_combustao", "gnv")),
}

salvar(PROVA, F)

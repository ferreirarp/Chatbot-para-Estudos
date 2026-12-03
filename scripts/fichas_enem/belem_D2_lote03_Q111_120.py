#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém (COP 30), 2º dia (caderno 7, azul): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-2-questao-{n}"

for n in range(111, 121):
    novo(f"mem{n}", f"Resolução da questão {n} do ENEM 2025 Belém (caderno azul)", MEM.format(n=n), "comentario")
W = "https://pt.wikipedia.org/wiki/"
novo("manganes", "Manganês", W + "Mangan%C3%AAs", "wikipedia")
novo("dioxido_mn", "Dióxido de manganês", W + "Di%C3%B3xido_de_mangan%C3%AAs", "wikipedia")
novo("estequiometria", "Estequiometria", W + "Estequiometria", "wikipedia")
novo("xilema", "Xilema", W + "Lenho", "wikipedia")
novo("madeira", "Madeira", W + "Madeira", "wikipedia")
novo("hcg", "Gonadotrofina coriônica humana", W + "Gonadotrofina_cori%C3%B4nica_humana", "wikipedia")
novo("alteracoes_gravidez", "Alterações fisiológicas na gravidez", W + "Altera%C3%A7%C3%B5es_fisiol%C3%B3gicas_na_gravidez", "wikipedia")
novo("fagocitose", "Fagocitose", W + "Fagocitose", "wikipedia")
novo("endocitose", "Endocitose", W + "Endocitose", "wikipedia")
novo("oxid_alcool", "Oxidação de álcool", W + "Oxida%C3%A7%C3%A3o_de_%C3%A1lcool", "wikipedia")
novo("aldeido", "Aldeído", W + "Alde%C3%ADdo", "wikipedia")
novo("flor_sal", "Flor de sal", W + "Flor_de_sal", "wikipedia")
novo("salina", "Salina", W + "Salina", "wikipedia")
novo("ciclo_n", "Ciclo do nitrogênio", W + "Ciclo_do_nitrog%C3%AAnio", "wikipedia")
novo("lodo_ativado", "Processo de lodo ativado", W + "Processo_de_lodo_ativado", "wikipedia")
novo("oxido_cromo", "Óxido de cromo(III)", W + "%C3%93xido_de_cromo(III)", "wikipedia")
novo("mov_parabolico", "Movimento parabólico", W + "Movimento_parab%C3%B3lico", "wikipedia")
novo("geoestacionario", "Satélite geoestacionário", W + "Sat%C3%A9lite_geoestacion%C3%A1rio", "wikipedia")
novo("orbita_geo", "Órbita geoestacionária", W + "%C3%93rbita_geoestacion%C3%A1ria", "wikipedia")

F = {
    "111": mc(
        "Uma indústria processa **18 t de pirolusita** por dia. O minério tem **40% de MnO₂** (87 g/mol), e a reação que produz manganês (55 g/mol) tem **rendimento de 80%**:\n\n2 MnO₂ + 2 Fe₂O₃ + 5 C → 2 Mn + 4 Fe + 5 CO₂\n\nA pergunta: quantas toneladas de manganês são produzidas por dia?",
        "**1. MnO₂ no minério:** 40% de 18 t = **7,2 t**.\n\n**2. Proporção:** 2 MnO₂ → 2 Mn, ou seja, **1 mol de MnO₂ dá 1 mol de Mn**. Em massa: 87 t de MnO₂ dariam 55 t de Mn.\n\n**3. Manganês teórico:** 7,2 × 55 ÷ 87 ≈ **4,55 t**.\n\n**4. Com rendimento de 80%:** 0,8 × 4,55 ≈ **3,6 t**. Resposta **A**.",
        {"B": "4,6 t é o valor teórico (100% de rendimento); faltou aplicar os 80%.",
         "C": "5,7 t sai de aplicar 80% sobre a massa de MnO₂ (7,2 t), sem converter MnO₂ em Mn.",
         "D": "9,1 t é o dobro do valor teórico; aparece quando se lê errado a proporção 2 MnO₂ : 2 Mn.",
         "E": "11,4 t é o resultado de converter as 18 t inteiras de minério em Mn, ignorando os 40% de pureza e o rendimento."},
        "Ordem segura: **pureza → proporção da equação (em mol ou massa) → rendimento**. Cada \"porcentagem\" do enunciado entra uma vez.",
        [rec("estequiometria", "correta"), rec("dioxido_mn", "enunciado"), rec("manganes", "dica"), rec("mem111", "analise", "Memorize Vestibular")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Pureza do minério e rendimento na obtenção de manganês"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Mineração e Metalurgia", "Metalurgia do manganês a partir da pirolusita")],
        "**Objetivo:** fazer um cálculo estequiométrico com pureza e rendimento.\n\n**O que facilita:** a proporção entre MnO₂ e Mn é 1:1.\n\n**O que dificulta:** há duas porcentagens diferentes (pureza e rendimento) e uma equação grande com espécies que não interessam ao cálculo (Fe₂O₃, C, Fe, CO₂). Cada distrator corresponde a esquecer ou trocar uma etapa.\n\n**Dados do INEP:** habilidade H25; dificílima.",
        "Peça que os alunos sublinhem, na equação, só as duas substâncias que importam (MnO₂ e Mn) e escrevam a relação entre elas antes de fazer contas. Depois discuta a diferença entre pureza (do reagente) e rendimento (da reação).",
        "O Pará, estado que sediou a COP 30, está entre as principais regiões produtoras de manganês do Brasil, segundo a Wikipédia; a mineração traz renda, mas também desafios ambientais.",
        recp("estequiometria", "manganes", "dioxido_mn")),
    "112": mc(
        "O texto fala do **sequestro de carbono**: florestas em crescimento retiram muito gás carbônico (CO₂) da atmosfera.\n\nA pergunta: em que parte da planta fica a maior parte desse carbono?",
        "O CO₂ absorvido na fotossíntese vira açúcares, e boa parte deles é usada para construir **paredes celulares** (celulose, lignina). Numa árvore, a maior massa está no **tronco**, formado principalmente pela **madeira**, que é o **xilema secundário**: células com paredes grossas, cheias de celulose e lignina, que se acumulam ano após ano. É ali que o carbono fica guardado por décadas ou séculos. Resposta **E**.",
        {"A": "Antocianinas são pigmentos das flores; existem em pouca quantidade e as flores duram pouco.",
         "B": "Frutos acumulam açúcares, taninos e pectinas, mas representam uma parte pequena da massa da árvore e caem.",
         "C": "Sementes guardam reservas (amido, lipídios), mas também são uma fração pequena da biomassa.",
         "D": "As membranas plasmáticas são finíssimas; o grosso da massa das folhas e da planta está nas paredes celulares, não nas membranas. E as folhas caem e se renovam."},
        "Para saber onde a planta guarda carbono, pense **onde está a maior parte da massa seca** que dura muito: o **tronco** (madeira).",
        [rec("xilema", "correta"), rec("madeira", "dica"), rec("sequestro_c", "enunciado"), rec("mem112", "analise", "Memorize Vestibular")],
        [cl(BIO, "Moléculas, células e tecidos", "Principais tecidos animais e vegetais", "Xilema secundário (madeira) como reservatório de carbono"),
         cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Sequestro de carbono por florestas em crescimento")],
        "**Objetivo:** relacionar o sequestro de carbono ao acúmulo de biomassa nas paredes celulares do lenho.\n\n**O que facilita:** é intuitivo que o tronco é a maior parte de uma árvore.\n\n**O que dificulta:** a alternativa correta exige vocabulário de botânica (xilema secundário, elementos do xilema), e as demais citam substâncias reais das plantas, o que confunde quem não pensa em quantidade.\n\n**Dados do INEP:** habilidade H9; \"impossível\" (a categoria mais difícil da escala).",
        "Mostre um corte transversal de tronco com anéis de crescimento e explique que cada anel é xilema secundário produzido num ano. Depois compare a massa de um tronco com a de todas as folhas, flores e frutos de uma árvore pequena.",
        "Projetos de restauração florestal e créditos de carbono, tema central da COP 30 em Belém, partem justamente da ideia de que árvores em crescimento estocam carbono na madeira.",
        recp("xilema", "madeira", "sequestro_c", "ciclo_carbono")),
    "113": mc(
        "Fora da gravidez, os hormônios sexuais femininos sobem e descem a cada ciclo menstrual. Na **gravidez**, eles variam pouco, porque um **hormônio da placenta** se mantém alto.\n\nA pergunta: que hormônio é esse e qual é seu efeito?",
        "Logo depois da implantação do embrião, a placenta produz a **gonadotrofina coriônica (hCG)** (a mesma que o teste de gravidez detecta). A hCG **mantém o corpo lúteo** funcionando, e ele continua produzindo **progesterona e estrógeno** em níveis altos.\n\nEsses níveis altos fazem um **feedback negativo** sobre a hipófise, que **reduz o FSH e o LH**. Sem esses picos, não há novo ciclo, nem ovulação, nem menstruação. Resposta **D**.",
        {"A": "A progesterona realmente fica alta na gravidez, mas ela **não reduz** os hormônios ovarianos; ela própria é um deles.",
         "B": "O estrógeno em nível alto **inibe** (e não estimula) a produção de FSH e LH pela hipófise.",
         "C": "O hormônio luteinizante (LH) é produzido pela **hipófise**, não pela placenta.",
         "E": "O FSH também é **hipofisário**, e seus níveis ficam baixos durante a gravidez."},
        "Separe quem produz cada hormônio: **hipófise** (FSH, LH), **ovário/corpo lúteo** (estrógeno, progesterona), **placenta** (hCG, e depois também progesterona e estrógeno).",
        [rec("hcg", "correta"), rec("alteracoes_gravidez", "dica"), rec("mem113", "analise", "Memorize Vestibular")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "hCG, corpo lúteo e feedback hormonal na gravidez"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Regulação hormonal do ciclo menstrual")],
        "**Objetivo:** relacionar a hCG à estabilidade hormonal da gravidez.\n\n**O que facilita:** C e E citam hormônios hipofisários como se fossem placentários.\n\n**O que dificulta:** a progesterona (A) é de fato importante na gravidez e atrai muitos alunos. Além disso, o efeito descrito em D é **indireto**: a hCG mantém o corpo lúteo, e são o estrógeno e a progesterona dele que inibem a hipófise. A questão resume isso em uma frase.\n\n**Dados do INEP:** habilidade H14; dificílima.",
        "Monte um esquema com setas entre hipófise, ovário, útero e placenta, marcando com \"+\" e \"−\" os estímulos e inibições. Peça que os alunos mostrem o que muda no esquema quando há gravidez.",
        "O teste de gravidez de farmácia detecta a hCG na urina; o mesmo princípio de anticorpos que reconhecem uma molécula específica é usado em testes rápidos de outras doenças.",
        recp("hcg", "alteracoes_gravidez")),
    "114": mc(
        "Cientistas criaram **partículas sólidas** para ativar o sistema de defesa. Elas foram **englobadas** pelas células por meio de **projeções da membrana plasmática**.\n\nA pergunta: que processo de transporte é esse?",
        "Quando a célula emite **projeções da membrana (pseudópodes)** que envolvem uma **partícula sólida** e a trazem para dentro numa vesícula, o processo é a **fagocitose** (\"célula que come\"). É o que fazem os glóbulos brancos ao englobar bactérias. Resposta **B**.",
        {"A": "Clasmocitose é a eliminação de restos da digestão celular para fora da célula; vai no sentido contrário.",
         "C": "Pinocitose também é entrada por vesículas, mas de **líquidos** e pequenas moléculas dissolvidas, sem os pseudópodes que envolvem sólidos.",
         "D": "Exocitose é a **saída** de substâncias da célula.",
         "E": "Apoptose é a morte celular programada, não um tipo de transporte."},
        "Fagocitose = **sólido** + **pseudópodes**; pinocitose = **líquido**; exocitose = **saída**.",
        [rec("fagocitose", "correta"), rec("endocitose", "C"), rec("mem114", "analise", "Memorize Vestibular")],
        [cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Fagocitose: englobamento de partículas sólidas por pseudópodes"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Antígenos e anticorpos", "Fagocitose por células de defesa")],
        "**Objetivo:** reconhecer a fagocitose pela descrição.\n\n**O que facilita:** \"partículas sólidas\" e \"projeções da membrana\" são as duas pistas clássicas.\n\n**O que dificulta:** pouco; pinocitose é o distrator mais próximo.\n\n**Dados do INEP:** habilidade H14; fácil.",
        "Mostre um vídeo de microscopia de um neutrófilo perseguindo e englobando uma bactéria. Depois peça que os alunos montem um quadro com os tipos de transporte em massa (fagocitose, pinocitose, exocitose).",
        "Vacinas e remédios com nanopartículas aproveitam a fagocitose: partículas são desenhadas para serem englobadas por células de defesa e apresentar antígenos ao sistema imune.",
        recp("fagocitose", "endocitose")),
    "115": mc(
        "O **3-metil-butanal** é um aldeído que contribui para o aroma do café torrado.\n\nA pergunta: que substância, ao ser **oxidada**, pode produzir esse aldeído em laboratório?",
        "Aldeídos são obtidos pela **oxidação parcial de álcoois primários** (OH no carbono da ponta da cadeia): o carbono com OH vira C=O na ponta.\n\nO 3-metil-butanal tem 4 carbonos na cadeia principal, um metil no carbono 3 e o grupo CHO no carbono 1. O álcool correspondente é o **3-metil-butan-1-ol**: mesma cadeia, com OH no carbono 1. Resposta **C**.",
        {"A": "O ácido 3-metil-butanoico já está **mais oxidado** que o aldeído; oxidá-lo não volta ao aldeído.",
         "B": "Esse composto tem OH num carbono de dupla ligação (enol), no carbono 2; não leva a um aldeído com a carbonila no carbono 1.",
         "D": "O 3-metil-butan-2-ol é um álcool **secundário** (OH no carbono 2); sua oxidação dá uma **cetona**, não um aldeído.",
         "E": "Uma cetona não se oxida facilmente a aldeído; além disso, o nome \"3-metil-butanona\" corresponde a uma cetona, outra função."},
        "Oxidação de álcoois: **primário → aldeído → ácido carboxílico**; **secundário → cetona**; terciário não oxida facilmente. Ache a posição do OH.",
        [rec("oxid_alcool", "correta"), rec("aldeido", "dica"), rec("mem115", "analise", "Memorize Vestibular")],
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos oxigenados", "Oxidação de álcool primário a aldeído (3-metil-butan-1-ol → 3-metil-butanal)"),
         cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Nomenclatura de álcoois, aldeídos, cetonas e ácidos")],
        "**Objetivo:** identificar o reagente de uma oxidação orgânica a partir do produto e da nomenclatura.\n\n**O que facilita:** todas as alternativas têm o mesmo esqueleto (3-metil-butano), e só muda a função e a posição.\n\n**O que dificulta:** é preciso dominar a nomenclatura e saber o que cada classe de álcool produz ao oxidar; D (álcool secundário) é o distrator mais atrativo.\n\n**Dados do INEP:** habilidade H24; dificílima.",
        "Desenhe as cinco estruturas no quadro e peça que os alunos marquem o carbono funcional em cada uma. Depois façam a \"escada da oxidação\": álcool primário → aldeído → ácido.",
        "Muitos aromas de alimentos (café, frutas, pão) vêm de aldeídos e ésteres; a indústria de aromas usa reações como essa para produzir versões sintéticas.",
        recp("oxid_alcool", "aldeido")),
    "116": mc(
        "A **flor de sal** é produzida de forma artesanal no Rio Grande do Norte: a água do mar passa por tanques e vai ficando **cada vez mais concentrada**; o sal começa a se cristalizar e, com **sol forte, clima seco e vento**, forma-se uma fina camada de cristais na superfície.\n\nA pergunta: que método de separação é esse?",
        "O sol e o vento fazem a **água evaporar**. Como a quantidade de sal continua a mesma e a de água diminui, a solução fica saturada e o **sal cristaliza**. Separar um sólido dissolvido deixando o líquido evaporar é a **evaporação**. Resposta **D**.",
        {"A": "Filtração separa um sólido **não dissolvido** de um líquido, passando por um filtro. O sal está dissolvido na água do mar.",
         "B": "Destilação também envolve evaporar, mas **recolhe o vapor** e o condensa. Nas salinas, o vapor vai embora e o que interessa é o sólido.",
         "C": "Decantação separa por diferença de densidade algo que já está separado (sólido no fundo ou líquidos que não se misturam). O sal só se separa porque a água evaporou.",
         "E": "Sublimação é a passagem direta de sólido para gás; não ocorre com o sal nas salinas."},
        "Quer o **sólido dissolvido** e não se importa com a água? **Evaporação**. Quer **recuperar a água**? **Destilação**.",
        [rec("flor_sal", "correta"), rec("salina", "dica"), rec("mem116", "analise", "Memorize Vestibular")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Evaporação e cristalização do sal marinho (flor de sal)"),
         cl(QUI, "Água", "Solubilidade", "Saturação da solução e cristalização")],
        "**Objetivo:** identificar o método de separação usado nas salinas.\n\n**O que facilita:** o texto menciona sol, clima seco e vento.\n\n**O que dificulta:** o texto diz que o sal \"se precipita no fundo\", o que puxa para a **decantação** (C), e a cristalização é próxima da destilação (B) para quem confunde os dois. O índice de acerto foi baixo (dificílima na escala do INEP).\n\n**Dados do INEP:** habilidade H8; dificílima.",
        "Deixe um prato com água salgada ao sol por alguns dias e observe os cristais. Compare com uma destilação simples (ou vídeo) e peça que os alunos expliquem a diferença no que se recolhe.",
        "O Rio Grande do Norte produz a maior parte do sal marinho do Brasil, nas salinas do litoral de Mossoró, Macau e Areia Branca, onde o clima quente, seco e com vento favorece a evaporação.",
        recp("flor_sal", "salina")),
    "117": mc(
        "Um biorreator com micro-organismos trata **dejetos de porcos**. A tabela mostra, ao longo de 40 horas, as formas de nitrogênio no líquido:\n- **N orgânico:** cai de 80% para 15%;\n- **NH₃ (amônia):** sobe de 20% para 37%;\n- **NO₂⁻ (nitrito):** sobe de 0% para 23%;\n- **NO₃⁻ (nitrato):** sobe de 0% para 25%;\n- **N₂:** fica em 0%.\n\nA pergunta: por qual processo se forma a amônia a partir dos dejetos?",
        "Os dejetos têm nitrogênio em **moléculas orgânicas** (proteínas, ureia etc.). Micro-organismos **decompositores** quebram essas moléculas e liberam o nitrogênio na forma de **amônia**. Essa etapa do ciclo do nitrogênio se chama **amonificação**, e é parte da **decomposição** da matéria orgânica. A tabela confirma: o N orgânico cai enquanto a amônia sobe. Resposta **E**.",
        {"A": "Fixação transforma o **N₂ do ar** em amônia. A tabela mostra N₂ = 0% o tempo todo, e a amônia vem do N orgânico dos dejetos.",
         "B": "Nitratação transforma **nitrito em nitrato**; explica o aumento do NO₃⁻, não a formação de amônia.",
         "C": "Nitrosação transforma **amônia em nitrito**: ela **consome** amônia em vez de formá-la.",
         "D": "Desnitrificação transforma nitrato em **N₂**, que continua zero na tabela."},
        "Monte a sequência do ciclo: **N orgânico → (decomposição/amonificação) → NH₃ → (nitrosação) → NO₂⁻ → (nitratação) → NO₃⁻ → (desnitrificação) → N₂**. Depois veja na tabela o que diminui e o que aumenta.",
        [rec("ciclo_n", "correta"), rec("lodo_ativado", "enunciado"), rec("mem117", "analise", "Memorize Vestibular")],
        [cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Amonificação: decomposição do nitrogênio orgânico em amônia"),
         cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Biorreator para tratamento de dejetos suínos")],
        "**Objetivo:** identificar uma etapa do ciclo do nitrogênio a partir de dados de uma tabela.\n\n**O que facilita:** a tabela mostra claramente o N orgânico virando amônia.\n\n**O que dificulta:** muitos nomes parecidos (nitrosação, nitratação, nitrificação) e a ausência do termo \"amonificação\" nas alternativas: o aluno precisa reconhecer que ela é uma forma de **decomposição**. A fixação (A) atrai quem decorou \"fixação produz amônia\".\n\n**Dados do INEP:** habilidade H9; \"impossível\" (a categoria mais difícil da escala).",
        "Dê a tabela aos alunos sem as alternativas e peça que eles escrevam, com setas, o caminho do nitrogênio dentro do biorreator. Depois compare com o ciclo do nitrogênio no solo de uma floresta.",
        "A suinocultura é forte no Sul do Brasil, e o tratamento dos dejetos é um desafio ambiental; sem tratamento, o excesso de nitrogênio e fósforo causa eutrofização de rios.",
        recp("ciclo_n", "lodo_ativado", "eutrofizacao")),
    "118": mc(
        "Um reservatório tem **5.000 L** de água com íons **cromo(III)**. Para medir a quantidade, pegou-se **1,0 L**, precipitou-se todo o cromo como hidróxido e, depois de secar e aquecer, obteve-se **3,8 g de Cr₂O₃** (152 g/mol; Cr = 52 g/mol).\n\nA pergunta: quantos quilogramas de íons cromo(III) há no reservatório?",
        "**1. Mols de Cr₂O₃ em 1 L:** 3,8 ÷ 152 = **0,025 mol**.\n\n**2. Mols de cromo:** cada Cr₂O₃ tem **2** átomos de Cr → 2 × 0,025 = **0,05 mol** de Cr.\n\n**3. Massa de cromo em 1 L:** 0,05 × 52 = **2,6 g**.\n\n**4. No reservatório:** 2,6 g/L × 5.000 L = 13.000 g = **13 kg**. Resposta **C**.",
        {"A": "6,5 kg é a metade do correto: esquece que cada Cr₂O₃ tem **dois** átomos de cromo.",
         "B": "9,0 kg não corresponde a nenhuma etapa correta do cálculo; confira a proporção de Cr no Cr₂O₃.",
         "D": "19 kg é a massa de **Cr₂O₃** (3,8 g × 5.000), não a de cromo.",
         "E": "38 kg é o dobro da massa de óxido; não corresponde à massa de cromo."},
        "Em análise gravimétrica, o elemento passa **inteiro** de uma forma para outra. Conte quantos átomos dele há na fórmula final (no Cr₂O₃, são **2**).",
        [rec("oxido_cromo", "correta"), rec("estequiometria", "dica"), rec("mem118", "analise", "Memorize Vestibular")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Análise gravimétrica: massa de Cr a partir de Cr₂O₃"),
         cl(QUI, "Água", "Concentração das soluções", "Concentração em g/L e extrapolação para o volume total")],
        "**Objetivo:** usar a composição de um composto e a amostragem para calcular a quantidade de um íon num volume grande.\n\n**O que facilita:** a amostra de 1 L simplifica a concentração.\n\n**O que dificulta:** o processo químico descrito (alcalinização, precipitação, aquecimento) parece complicado, mas só importa o resultado final; e é fácil esquecer o índice 2 do Cr₂O₃ (leva a A) ou usar a massa do óxido (D).\n\n**Dados do INEP:** habilidade H25; dificílima.",
        "Mostre que a análise gravimétrica \"rastreia\" o elemento: o cromo que estava dissolvido termina todo no Cr₂O₃. Peça que os alunos calculem a porcentagem de cromo no Cr₂O₃ (104/152 ≈ 68%) e refaçam a conta por esse caminho.",
        "O cromo(III) aparece em efluentes de curtumes e de galvanoplastia; a legislação ambiental limita a quantidade de cromo que pode ser lançada em rios.",
        recp("oxido_cromo", "estequiometria")),
    "119": mc(
        "A água da chuva escorre pelo telhado inclinado a **30°** e sai da borda com velocidade **V = 4 m/s**, na direção do telhado (para baixo e para fora). A borda está a **3 m** do chão, e a água leva **0,6 s** para cair. A calha está no chão, a uma distância horizontal **D** da base do telhado. Dados: sen 30° = 0,50; cos 30° = 0,87.\n\nA pergunta: quanto vale D?",
        "Depois de sair do telhado, a água faz um **lançamento oblíquo**: na horizontal, não há aceleração (velocidade constante); na vertical, age a gravidade.\n\n**1. Velocidade horizontal:** Vx = V · cos 30° = 4 × 0,87 = **3,48 m/s**.\n\n**2. Distância horizontal no tempo de queda:** D = Vx · t = 3,48 × 0,6 ≈ **2,1 m**. Resposta **D**.\n\n**Conferindo a altura:** Vy = 4 × 0,5 = 2 m/s para baixo; y = 2·0,6 + 5·0,6² = 1,2 + 1,8 = **3,0 m**. Bate com a altura do telhado.",
        {"A": "0,8 m é pequeno demais para uma velocidade horizontal de quase 3,5 m/s durante 0,6 s.",
         "B": "1,2 m sai de usar a componente **vertical** (4 × 0,5 = 2 m/s) no lugar da horizontal.",
         "C": "1,8 m é a distância vertical percorrida só pela aceleração da gravidade (5 × 0,6²); não é a distância horizontal.",
         "E": "2,4 m sai de usar a velocidade inteira (4 × 0,6), sem decompor; parte da velocidade é vertical."},
        "Lançamento oblíquo: **decomponha a velocidade**. Horizontal → cos (no ângulo com a horizontal), movimento uniforme; vertical → sen, com gravidade.",
        [rec("mov_parabolico", "correta"), rec("mem119", "analise", "Memorize Vestibular")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Lançamento oblíquo para baixo: alcance horizontal"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Operações básicas com vetores", "Decomposição da velocidade em componentes")],
        "**Objetivo:** calcular o alcance horizontal de um lançamento oblíquo, decompondo a velocidade.\n\n**O que facilita:** o tempo de queda já é dado, então basta a componente horizontal.\n\n**O que dificulta:** escolher entre seno e cosseno e lembrar que a componente horizontal é constante; o enunciado é longo e dá dados que não são necessários para a resposta (a altura serve só para conferência).\n\n**Dados do INEP:** habilidade H20; dificílima.",
        "Use uma mangueira ou garrafa inclinada para mostrar o jato de água saindo em ângulo. Peça que os alunos desenhem o vetor velocidade e suas componentes, e prevejam onde a água cai.",
        "Calhas e sistemas de captação de água de chuva ajudam a economizar água e a reduzir enchentes urbanas; o dimensionamento correto depende de onde a água realmente cai.",
        recp("mov_parabolico")),
    "120": mc(
        "Um **satélite geoestacionário** gira em torno da Terra acompanhando a rotação dela. Seus painéis solares precisam ficar **sempre virados para o Sol**, e para isso um sistema gira os painéis com velocidade angular constante.\n\nA pergunta: comparada à velocidade de rotação da Terra (R_T), qual é a velocidade de rotação dos painéis?",
        "Um satélite **geoestacionário** fica sempre sobre o mesmo ponto do equador: ele dá **uma volta em torno da Terra por dia**, junto com a rotação do planeta. Visto do satélite, o Sol \"dá uma volta\" ao seu redor a cada 24 h (como um dia para quem está na superfície).\n\nPara os painéis ficarem sempre perpendiculares aos raios do Sol, eles precisam girar **uma volta por dia** em relação ao satélite, compensando exatamente esse movimento. Uma volta por dia é a mesma velocidade angular da rotação da Terra. Resposta **C** (R_T).",
        {"A": "0,25 R_T seria uma volta a cada 4 dias; os painéis ficariam fora de posição em poucas horas.",
         "B": "0,5 R_T seria uma volta a cada 2 dias; também não acompanha o Sol.",
         "D": "2 R_T seria duas voltas por dia, girando mais rápido que o necessário.",
         "E": "4 R_T seria quatro voltas por dia, muito mais rápido do que o Sol \"se move\" para o satélite."},
        "Geoestacionário = **mesmo período da rotação da Terra (24 h)**. Tudo o que precisa acompanhar o Sol a partir dele gira uma vez por dia.",
        [rec("geoestacionario", "correta"), rec("orbita_geo", "dica"), rec("mem120", "analise", "Memorize Vestibular")],
        [cl(FIS, "A Mecânica e o funcionamento do Universo", "Movimentos de corpos celestes", "Satélite geoestacionário: período igual ao da rotação da Terra"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Descrições do movimento e sua interpretação: quantificação do movimento e sua descrição matemática e gráfica", "Velocidade angular e período de rotação")],
        "**Objetivo:** relacionar o período de um satélite geoestacionário à rotação necessária para manter os painéis voltados para o Sol.\n\n**O que facilita:** as alternativas são múltiplos simples de R_T.\n\n**O que dificulta:** é preciso imaginar o movimento do Sol visto do satélite, o que exige mudar de referencial. Também pode surgir a dúvida sobre o movimento da Terra em torno do Sol, que é muito mais lento e não altera a resposta de forma relevante.\n\n**Dados do INEP:** habilidade H23; difícil.",
        "Faça a simulação com os alunos: um aluno no centro (Terra), outro girando ao redor (satélite) segurando uma folha (painel), e uma lanterna fixa (Sol). Peça que o \"satélite\" mantenha a folha sempre virada para a lanterna e conte quantas vezes ela gira a cada volta.",
        "Satélites geoestacionários são usados para TV, internet e meteorologia, inclusive no monitoramento de queimadas e do desmatamento na Amazônia.",
        recp("geoestacionario", "orbita_geo")),
}

salvar(PROVA, F)

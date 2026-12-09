#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 91 a 100."""
from base import cl, mc, rec, recp, salvar
from r2017reg_D2_comum import BIO, FIS, QUI, PROVA, ass, chaves, desc, fontes, inep, link

AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
BV = "https://www.blogdovestibular.com/"
PZ = "https://profez.com.br/questoes-enem/2017/biologia/"

# Resoluções vistas nas buscas desta sessão (endereços copiados dos resultados)
desc(91, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/toxicidade-de-algumas-substancias-e-normalmente-representada-por-um-indice-conhecido-como-dl50/")
link(91, "pz91", "ENEM 2017: DL50 e toxicidade de pesticidas (Profez)",
     PZ + "a-toxicidade-de-algumas-substancias-e-normalmente-representada-por-um-indice-conhecido-como-dl50-dose")
desc(92, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/os-medicamentos-sao-rotineiramente-utilizados-pelo-ser-humano-com-o-intuito-de-diminuir/")
ass(92, "https://plataformaassaad.com.br/?p=15928")
link(92, "bv92", "ENEM 2017: questão sobre antibióticos, resolução (Blog do Vestibular)",
     BV + "questoes/enem-2017-questao-antibioticos-resolucao.html")
desc(93, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/dispositivos-eletronicos-que-utilizam-materiais-de-baixo-custo-como-polimeros-semicondutores/")
ass(93, "https://plataformaassaad.com.br/?p=15930")
link(93, "ag93", "ENEM 2017: polianilina, amônia e resistência elétrica (Projeto Agatha)",
     AG + "fisica/eletrodinamica/12-enem-2017-dispositivos-eletronicos-que-utilizam-materiais-de-baixo-custo-como-polimeros-semicondutores-tem.php")
desc(94, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/pesquisadores-conseguiram-estimular-absorcao-de-energia-luminosa-em-plantas-gracas-ao-uso-de-nano/")
ass(94, "https://plataformaassaad.com.br/?p=15932")
link(94, "ag94", "ENEM 2017: nanotubos de carbono e fotossíntese (Projeto Agatha)",
     AG + "biologia/fotossintese/07-enem-2017-pesquisadores-conseguiram-estimular-a-absorcao-de-energia-luminosa-em-plantas-gracas-ao-uso-de.php")
desc(95, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/eletrolise-e-um-processo-nao-espontaneo-de-grande-importancia-para-industria-quimica/")
ass(95, "https://plataformaassaad.com.br/?p=15934")
desc(96, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/uma-grande-virada-na-moderna-historia-da-agricultura-ocorreu-depois-da-segunda-guerra-mundial/")
ass(96, "https://plataformaassaad.com.br/?p=15936")
link(96, "ag96", "ENEM 2017: fertilizantes nitrogenados e ciclo do nitrogênio (Projeto Agatha)",
     AG + "biologia/ecologia-3/02-enem-2017-uma-grande-virada-na-moderna-historia-da-agricultura-ocorreu-depois-da-segunda-guerra-mundial-apos-a.php")
desc(97, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/um-fato-corriqueiro-ao-se-cozinhar-arroz-e-o-derramamento-de-parte-da-agua-de-cozimento/")
ass(97, "https://plataformaassaad.com.br/?p=15938")
link(97, "bv97", "ENEM 2017: questão cobra teste de chama (Blog do Vestibular)",
     BV + "questoes/enem-2017-questao-cobra-teste-de-chama.html")
link(97, "ag97", "ENEM 2017: chama amarela da água do arroz (Projeto Agatha)",
     AG + "quimica/atomistica/01-enem-2017-um-fato-corriqueiro-ao-se-cozinhar-arroz-e-o-derramamento-de-parte-da-agua-de.php")
desc(98, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/classificacao-biologica-proposta-por-whittaker-permite-distinguir-cinco-grandes-linhas-evolutivas/")
ass(98, "https://plataformaassaad.com.br/?p=15940")
link(98, "pz98", "ENEM 2017: classificação de Whittaker e de Woese (Profez)",
     PZ + "a-classificacao-biologica-proposta-por-whittaker-permite-distinguir-cinco-grandes-linhas-evolutivas-utilizando-como-criterios-2")
desc(99, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/em-uma-colisao-frontal-entre-dois-automoveis-forca-que-o-cinto-de-seguranca-exerce-sobre-o-torax/")
ass(99, "https://plataformaassaad.com.br/?p=15942")
link(99, "ag99", "ENEM 2017: cinto de segurança e impulso (Projeto Agatha)",
     AG + "fisica/impulso-e-quantidade/02-enem-2017-em-uma-colisao-frontal-entre-dois-automoveis-a-forca-que-o-cinto-de-seguranca-exerce-sobre-o-torax-e.php")
desc(100, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/pesquisadores-criaram-um-tipo-de-plaqueta-artificial-feita-com-um-polimero-gelatinoso-coberto-de/")
ass(100, "https://plataformaassaad.com.br/?p=15943")
link(100, "ag100", "ENEM 2017: plaqueta artificial e coagulação (Projeto Agatha)",
     AG + "biologia/fisiologia/11-enem-2017-pesquisadores-criaram-um-tipo-de-plaqueta-artificial-feita-com-um-polimero-gelatinoso-coberto-de.php")

FONTE = "**Fonte:** resoluções publicadas desta questão (ver recursos) concordam com o gabarito oficial; a resposta foi refeita aqui antes de gravar."

F = {
    "91": mc(
        "A **DL₅₀** (dose letal mediana) é a dose, em mg de substância por kg de animal, que mata **metade** da população testada. O quadro dá: diazinon 70 mg/kg, malation 1 000 mg/kg, atrazina 3 100 mg/kg.\n\nTrês grupos de **20 ratos** de **200 g** comeram, cada rato, **100 g de ração** com **3 mg de pesticida por grama** (um pesticida por grupo).\n\nA pergunta: em qual(is) grupo(s) morrerão **pelo menos 10 ratos** (metade do grupo)?",
        "1. Pesticida ingerido por rato: 100 g × 3 mg/g = **300 mg**.\n2. Dose por massa do rato: 300 mg ÷ 0,2 kg = **1 500 mg/kg**.\n3. Compare com a DL₅₀: se a dose **passa** da DL₅₀, morre **metade ou mais** do grupo.\n   - Diazinon: 1 500 > 70 → mortalidade de pelo menos 10 ratos;\n   - Malation: 1 500 > 1 000 → também;\n   - Atrazina: 1 500 < 3 100 → menos da metade.\n\nResposta **D**: os grupos do diazinon e do malation.",
        {"A": "A atrazina é a **menos tóxica** do quadro: sua DL₅₀ (3 100 mg/kg) é maior que a dose ingerida (1 500 mg/kg), então morre menos da metade. Quem marca A lê a tabela ao contrário (DL₅₀ maior = mais tóxico).",
         "B": "Esquece o malation. É o que acontece se o aluno não divide pela massa do rato e compara 300 \"mg/kg\" com a tabela: 300 > 70 (diazinon), mas 300 < 1 000 (malation). A dose correta é 1 500 mg/kg.",
         "C": "Troca a atrazina pelo diazinon: também lê a DL₅₀ ao contrário. O diazinon, com a menor DL₅₀, é o **mais** tóxico.",
         "E": "Diria que nenhum grupo atinge a DL₅₀. Isso só sairia de uma dose muito pequena, por exemplo dividindo 300 mg por 200 g e escrevendo o resultado (1,5) como se fosse mg/kg; 1,5 é menor que 70. A conversão certa (200 g = 0,2 kg) dá 1 500 mg/kg."},
        "Calcule a dose em **mg por kg do rato** e compare com a DL₅₀: quanto **menor** a DL₅₀, **mais tóxica** é a substância.",
        [rec("d17_91", "correta", "Descomplica"), rec("obj17", "analise", "Curso Objetivo"), rec("pz91", "B", "Profez")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Toxicidade de pesticidas pela DL50"),
         cl(QUI, "Água", "Concentração das soluções", "Dose em mg/kg a partir de concentração em mg/g")],
        "**Objetivo:** transformar dados de consumo em dose (mg/kg) e interpretar a DL₅₀.\n\n**O que facilita:** as contas são curtas (300 mg; 1 500 mg/kg).\n\n**O que dificulta:** converter 200 g em 0,2 kg e entender que DL₅₀ **menor** significa substância **mais** tóxica. Os valores dos distratores B (300 mg/kg sem a conversão) e E (1,5) foram conferidos em Python.\n\n" + FONTE + "\n\n" + inep(91),
        "Dê à turma uma tabela de DL₅₀ de substâncias do dia a dia (cafeína, sal, etanol) e peça para calcular a dose letal para uma pessoa de 60 kg.",
        "A DL₅₀ aparece nos rótulos e fichas de segurança de agrotóxicos e é usada na classificação toxicológica feita pela Anvisa.",
        recp(*chaves(91), "obj17"),
        fontes(91)),
    "92": mc(
        "Os **antibióticos** são remédios usados contra doenças causadas por **bactérias**.\n\nA pergunta: como alguns desses remédios agem?",
        "Antibióticos agem **sobre a própria bactéria**, atingindo estruturas que só ela tem ou que são diferentes nas células humanas:\n- a **parede celular** de peptidoglicano (ex.: penicilina impede sua formação);\n- os **ribossomos** bacterianos (70S), diferentes dos humanos (ex.: tetraciclinas bloqueiam a síntese de proteínas);\n- a membrana plasmática ou enzimas de replicação do DNA.\n\nPor isso matam a bactéria ou param seu crescimento sem destruir as células do paciente. Resposta **E**.",
        {"A": "Ativar o sistema imunológico é o papel das **vacinas** (e de imunoestimulantes), não dos antibióticos.",
         "B": "Interferir na cascata da inflamação é o modo de ação dos **anti-inflamatórios** (como o ibuprofeno), que aliviam sintomas mas não eliminam a bactéria.",
         "C": "Neutralizar toxinas bacterianas é o papel dos **soros** (anticorpos prontos, como o antitetânico), não dos antibióticos.",
         "D": "Combater as células do **hospedeiro** (o próprio paciente) seria prejudicial; o antibiótico é útil justamente por atingir a bactéria e não as células humanas."},
        "Pense no alvo: o antibiótico mira **a bactéria**, em estruturas que as células humanas não têm (parede celular) ou têm diferentes (ribossomos).",
        [rec("d17_92", "correta", "Descomplica"), rec("ass17_92", "analise", "Plataforma Assaad"), rec("bv92", "A", "Blog do Vestibular")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Modo de ação dos antibióticos"),
         cl(BIO, "Identidade dos seres vivos", "Vírus, procariontes e eucariontes", "Estruturas exclusivas da célula bacteriana")],
        "**Objetivo:** distinguir antibióticos de outros recursos terapêuticos (vacinas, soros, anti-inflamatórios).\n\n**O que facilita:** o enunciado já diz que as doenças são causadas por bactérias.\n\n**O que dificulta:** cada distrator descreve um tratamento real (vacina, anti-inflamatório, soro), o que exige saber o que cada um faz.\n\n" + FONTE + "\n\n" + inep(92),
        "Monte com a turma um quadro \"remédio × alvo\": antibiótico (bactéria), antiviral (vírus), vacina (sistema imune), soro (toxina), anti-inflamatório (inflamação).",
        "A resistência bacteriana a antibióticos é tratada pela OMS como uma das maiores ameaças à saúde pública; por isso a venda desses remédios no Brasil exige retenção da receita.",
        recp(*chaves(92), "obj17"),
        fontes(92)),
    "93": mc(
        "A **polianilina** é um polímero cuja resistência elétrica **quadruplica** em presença de muita **amônia**. Sem amônia, ela se comporta como resistor ôhmico; o gráfico mostra corrente (em 10⁻⁶ A) × tensão (V): por exemplo, 0,5 V → 1,0 × 10⁻⁶ A e 2,5 V → 5,0 × 10⁻⁶ A.\n\nA pergunta: qual a resistência, em ohm, **na presença** de muita amônia?",
        "1. Resistência sem amônia (Lei de Ohm, R = U/i), com um ponto do gráfico: R = 0,5 V ÷ (1,0 × 10⁻⁶ A) = **5,0 × 10⁵ Ω** (qualquer outro ponto dá o mesmo, porque a reta passa pela origem).\n2. Com amônia, a resistência quadruplica: 4 × 5,0 × 10⁵ = **2,0 × 10⁶ Ω**.\n\nResposta **E**.",
        {"A": "0,5 × 10⁰ Ω é a conta U/i **sem o fator 10⁻⁶** da corrente (0,5 ÷ 1,0) e ainda sem quadruplicar.",
         "B": "2,0 × 10⁰ Ω quadruplica corretamente, mas **esquece o 10⁻⁶** da escala de corrente: 4 × 0,5 = 2,0.",
         "C": "2,5 × 10⁵ Ω é a **metade** da resistência sem amônia. Não identificamos um erro físico comum que leve a esse valor; ele seria obtido, por exemplo, dividindo por 2 em vez de multiplicar por 4.",
         "D": "5,0 × 10⁵ Ω é a resistência **sem amônia**: o aluno lê o gráfico corretamente, mas esquece de quadruplicar."},
        "Leia um ponto do gráfico, **não esqueça o 10⁻⁶** do eixo da corrente, aplique R = U/i e só então multiplique por 4.",
        [rec("d17_93", "correta", "Descomplica"), rec("ass17_93", "D", "Plataforma Assaad"), rec("ag93", "analise", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Resistência a partir do gráfico i × U"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Notação Científica", "Prefixo 10⁻⁶ no eixo do gráfico")],
        "**Objetivo:** obter a resistência de um resistor ôhmico pelo gráfico e aplicar uma mudança proporcional.\n\n**O que facilita:** os pontos do gráfico caem em valores redondos.\n\n**O que dificulta:** o fator 10⁻⁶ escrito só no rótulo do eixo e a etapa final de quadruplicar. Os valores de A, B e D foram reproduzidos em Python a partir desses esquecimentos; para C não há erro comum evidente.\n\n" + FONTE + "\n\n" + inep(93),
        "Com um multímetro, meça a resistência de um LDR (resistor que varia com a luz) no claro e no escuro: é o mesmo princípio de sensor da questão.",
        "Sensores baratos de gás feitos de polímeros condutores são estudados para granjas, agricultura e monitoramento ambiental.",
        recp(*chaves(93), "obj17"),
        fontes(93)),
    "94": mc(
        "Pesquisadores colocaram **nanotubos de carbono** dentro dos **cloroplastos**. Os nanotubos absorvem comprimentos de onda de luz que os cloroplastos normalmente não aproveitam e funcionam como **antenas**, aumentando o transporte de elétrons.\n\nA pergunta: o aumento da eficiência da fotossíntese veio de os nanotubos promoverem **diretamente** o quê?",
        "Na **fase clara** da fotossíntese, pigmentos absorvem **fótons** (partículas de luz), seus elétrons ficam excitados e passam por uma cadeia de transporte.\n\nO texto diz que os nanotubos **absorvem comprimentos de onda** que os pigmentos não usam, ou seja, captam **mais fótons**. Esse é o efeito direto; os demais (uso de água, liberação de O₂, fixação de CO₂) podem até aumentar depois, mas como consequência. Resposta **B**.",
        {"A": "A água é quebrada na fase clara para repor elétrons, mas o texto não diz que os nanotubos agem sobre ela; uso maior de água seria consequência, não efeito direto.",
         "C": "O O₂ sai da quebra da água; pode aumentar como **consequência** de mais luz absorvida, mas não é o que os nanotubos fazem diretamente.",
         "D": "Os nanotubos entram nos cloroplastos já existentes; o texto não fala em aumentar o número de cloroplastos.",
         "E": "O CO₂ é captado na **fase escura** (ciclo de Calvin); o texto trata da absorção de luz e do transporte de elétrons, na fase clara."},
        "Procure no texto o que os nanotubos **fazem**: \"absorver comprimentos de onda\". Absorver luz = absorver **fótons**.",
        [rec("d17_94", "correta", "Descomplica"), rec("obj17", "analise", "Curso Objetivo"), rec("ag94", "E", "Projeto Agatha")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Fase clara: absorção de luz pelos pigmentos")],
        "**Objetivo:** relacionar a informação do texto com a etapa fotoquímica da fotossíntese.\n\n**O que facilita:** o próprio texto diz que os nanotubos absorvem comprimentos de onda e funcionam como antenas.\n\n**O que dificulta:** a palavra **diretamente**: C e E descrevem efeitos indiretos que também podem aumentar.\n\n" + FONTE + "\n\n" + inep(94),
        "Mostre o espectro de absorção da clorofila (picos no azul e no vermelho, vale no verde) e discuta por que as folhas são verdes.",
        "Pesquisas de \"nanobiônica vegetal\" usam nanomateriais para ampliar funções das plantas, como absorver mais luz ou detectar poluentes.",
        recp(*chaves(94), "obj17"),
        fontes(94)),
    "95": mc(
        "Na **eletrólise** de uma solução aquosa de **NaCl**, com ânodo (+) e cátodo (−) de carbono separados por um diafragma, sai **Cl₂** no ânodo e uma solução alcalina (NaOH) pelo dreno. A figura indica um **produto secundário** saindo do lado do **cátodo**.\n\nA pergunta: que produto secundário é esse?",
        "No **cátodo** (polo −) ocorre **redução**. Os cátions disponíveis são Na⁺ e os H⁺ da água; a água se reduz com mais facilidade que o Na⁺:\n\n2 H₂O + 2 e⁻ → **H₂(g)** + 2 OH⁻\n\nNo ânodo: 2 Cl⁻ → Cl₂(g) + 2 e⁻. Os OH⁻ formados ficam com o Na⁺ na solução (NaOH, que sai pelo dreno). O gás que sobe do cátodo é o **hidrogênio molecular**. Resposta **D**.",
        {"A": "Vapor de água não é produto de reação de eletrodo; a água é **consumida** no cátodo.",
         "B": "O₂ se formaria no **ânodo** se a água fosse oxidada; aqui quem se oxida no ânodo é o Cl⁻ (sai Cl₂), e o produto pedido está no **cátodo**, onde há redução.",
         "C": "Hipoclorito de sódio (NaClO) se forma quando Cl₂ e NaOH se **misturam**; o diafragma serve justamente para impedir essa mistura.",
         "E": "HCl não se forma: o meio do lado do cátodo fica **básico** (OH⁻), e o cloro já sai como Cl₂ no ânodo."},
        "Polo negativo = **cátodo** = redução. Entre Na⁺ e água, quem se reduz em solução aquosa é a água, liberando H₂.",
        [rec("d17_95", "correta", "Descomplica"), rec("ass17_95", "E", "Plataforma Assaad"), rec("obj17", "analise", "Curso Objetivo")],
        [cl(QUI, "Transformações Químicas e Energia", "Eletrólise", "Eletrólise aquosa do NaCl: produtos em cada eletrodo"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Indústria Química: obtenção e utilização do cloro, hidróxido de sódio, ácido sulfúrico, amônia e ácido nítrico", "Processo cloro-soda")],
        "**Objetivo:** identificar o produto do cátodo na eletrólise aquosa do NaCl (processo cloro-soda).\n\n**O que facilita:** a figura já mostra Cl₂ no ânodo e a solução alcalina no dreno; sobra o gás do cátodo.\n\n**O que dificulta:** lembrar a prioridade de descarga (água antes de Na⁺) e não confundir com o O₂ do ânodo.\n\n" + FONTE + "\n\n" + inep(95),
        "Faça a eletrólise de água com sal usando uma bateria de 9 V e dois grafites de lápis, com gotas de fenolftaleína: o lado do cátodo fica rosa (OH⁻) e solta bolhas de H₂.",
        "O processo cloro-soda produz cloro (para tratamento de água e PVC) e soda cáustica; o hidrogênio liberado vem sendo estudado como combustível.",
        recp(*chaves(95), "obj17"),
        fontes(95)),
    "96": mc(
        "Depois da Segunda Guerra, o excedente de **nitrato de amônio** (usado em explosivos) passou a ser usado em **fertilizantes**, cujo componente principal são os **nitratos**.\n\nA pergunta: no ciclo natural do nitrogênio, em que etapa se produz o equivalente a esse componente (o **nitrato**)?",
        "Etapas do ciclo do nitrogênio:\n- **fixação**: N₂ → amônia (NH₃);\n- **amonificação**: matéria orgânica → amônia;\n- **nitrosação**: amônia → **nitrito** (NO₂⁻), por bactérias como *Nitrosomonas*;\n- **nitratação**: nitrito → **nitrato** (NO₃⁻), por bactérias como *Nitrobacter*;\n- **desnitrificação**: nitrato → N₂, que volta à atmosfera.\n\nO nitrato é produzido na **nitratação**. Resposta **A**.",
        {"B": "A nitrosação produz **nitrito** (NO₂⁻), não nitrato; é a etapa anterior.",
         "C": "A amonificação produz **amônia** a partir de restos orgânicos.",
         "D": "A desnitrificação **consome** nitrato, devolvendo N₂ ao ar: é o oposto do que se pede.",
         "E": "A fixação biológica transforma N₂ em **amônia**; não produz nitrato diretamente."},
        "Siga o caminho: N₂ → NH₃ (fixação) → NO₂⁻ (nitro**s**ação) → NO₃⁻ (nitr**at**ação, a que termina em **nitrato**).",
        [rec("d17_96", "correta", "Descomplica"), rec("ass17_96", "D", "Plataforma Assaad"), rec("ag96", "analise", "Projeto Agatha")],
        [cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Etapas do ciclo do nitrogênio"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Fertilizantes nitrogenados")],
        "**Objetivo:** associar o nitrato dos fertilizantes à etapa do ciclo do nitrogênio que o produz.\n\n**O que facilita:** o nome da etapa (nitr**at**ação) lembra o produto (nitr**at**o).\n\n**O que dificulta:** a semelhança entre nitrosação e nitratação e o contexto histórico, que pode distrair.\n\n" + FONTE + "\n\n" + inep(96),
        "Peça um esquema do ciclo do nitrogênio com os nomes das bactérias de cada etapa e uma seta indicando onde entram os fertilizantes industriais.",
        "O excesso de fertilizantes nitrogenados escoa para rios e lagos e causa eutrofização; a fixação biológica (com bactérias em leguminosas) é uma alternativa usada na soja brasileira.",
        recp(*chaves(96), "obj17"),
        fontes(96)),
    "97": mc(
        "Quando a água do cozimento do arroz derrama sobre a **chama azul** do fogão, a chama fica **amarela**. A água contém **sal de cozinha (NaCl)**, carboidratos, proteínas e sais minerais.\n\nA pergunta: por que a cor muda?",
        "É o **teste de chama**: o calor **excita** os elétrons dos átomos de **sódio** (vindos do NaCl), que saltam para níveis de energia mais altos. Ao voltarem, liberam a energia como **luz (fótons)** de cor característica; no sódio, **amarela** (perto de 589 nm). É o modelo de **Bohr**.\n\nResposta **B**.",
        {"A": "Não há reação do gás com o sal liberando cloro; o cloro fica como íon Cl⁻, e gás cloro seria esverdeado, não daria chama amarela.",
         "C": "Os carboidratos podem queimar ou caramelizar, mas a cor amarela intensa e característica vem do sódio, não de um \"derivado amarelo\".",
         "D": "O gás de cozinha não reage com a água formando hidrogênio; e o H₂ queima com chama quase incolor.",
         "E": "Proteínas não emitem a luz amarela característica; a emissão é de **átomos** de sódio excitados."},
        "Sal na chama = **teste de chama**. O amarelo forte é a \"assinatura\" do **sódio** (elétrons excitados que voltam ao nível original emitindo luz).",
        [rec("d17_97", "correta", "Descomplica"), rec("obj17", "analise", "Curso Objetivo"), rec("bv97", "dica", "Blog do Vestibular")],
        [cl(QUI, "Transformações Químicas", "Natureza elétrica da matéria: Modelo Atômico de Thomson, Rutherford, Rutherford-Bohr", "Teste de chama: emissão de luz pelo sódio")],
        "**Objetivo:** explicar um fenômeno cotidiano pelo modelo atômico de Bohr.\n\n**O que facilita:** o NaCl é citado no texto.\n\n**O que dificulta:** os distratores citam outras substâncias da água (carboidratos, proteínas) e reações que parecem plausíveis.\n\n" + FONTE + "\n\n" + inep(97),
        "Mostre (com segurança) o teste de chama com sais de sódio, cobre e estrôncio, ou use um vídeo; ligue cada cor ao elemento.",
        "Fogos de artifício usam o mesmo princípio: sais de estrôncio (vermelho), bário (verde), cobre (azul) e sódio (amarelo). As antigas lâmpadas de vapor de sódio da iluminação pública davam a luz amarela das ruas.",
        recp(*chaves(97), "obj17"),
        fontes(97)),
    "98": mc(
        "A classificação de **Whittaker** (1969) separa os seres vivos em **cinco reinos** usando a **organização celular** e o **modo de nutrição**. A de **Woese** (1990), em **três domínios** (Archaea, Eubacteria/Bacteria, Eukarya), comparou sequências do **RNA ribossômico** e estabeleceu **relações de ancestralidade**, concluindo que o reino Monera não era um grupo evolutivo coeso.\n\nA pergunta: em que se baseia fundamentalmente a classificação mais recente?",
        "A proposta de Woese compara **sequências genéticas** (do RNA ribossômico) para saber **quem descende de quem**: os grupos são montados por **ancestralidade comum**, isto é, por **relações filogenéticas**. Foi isso que separou as arqueias das bactérias, embora as duas tenham o mesmo tipo de célula (procarionte).\n\nResposta **C**.",
        {"A": "O tipo de célula (procarionte × eucarionte) é critério de Whittaker. Woese mostrou justamente que dois grupos com o **mesmo** tipo de célula (arqueias e bactérias) não são parentes próximos.",
         "B": "Nenhuma das duas classificações se baseia em aspectos ecológicos (habitat, nicho).",
         "D": "O modo de nutrição (uma propriedade fisiológica) é critério de Whittaker, não de Woese.",
         "E": "Características morfológicas foram a base de classificações antigas; Woese usou **sequências de RNA**."},
        "Woese comparou **sequências** de RNA ribossômico para estabelecer **ancestralidade**: isso é filogenia.",
        [rec("d17_98", "correta", "Descomplica"), rec("ass17_98", "analise", "Plataforma Assaad"), rec("pz98", "A", "Profez")],
        [cl(BIO, "Identidade dos seres vivos", "Sistemática e as grandes linhas da evolução dos seres vivos", "Cinco reinos × três domínios")],
        "**Objetivo:** distinguir o critério da classificação de Whittaker (célula e nutrição) do critério de Woese (filogenia molecular).\n\n**O que facilita:** o próprio texto fala em \"relações de ancestralidade\".\n\n**O que dificulta:** a alternativa A, porque o quadro parece separar grupos por tipo de célula.\n\n" + FONTE + "\n\n" + inep(98),
        "Construa com a turma uma árvore filogenética simples a partir de sequências curtas inventadas, contando as diferenças entre elas.",
        "O sequenciamento de DNA continua a mudar a classificação dos seres vivos; arqueias recém-descobertas (como as de Asgard) reforçam a discussão sobre a origem dos eucariontes.",
        recp(*chaves(98), "obj17"),
        fontes(98)),
    "99": mc(
        "Cinco modelos de **cinto de segurança** foram testados numa colisão de **0,30 s**, com bonecos iguais e mesmas velocidades antes e depois do impacto. O gráfico mostra a **desaceleração** de cada boneco ao longo do tempo: o cinto 3 chega a cerca de 190 m/s², o 5 a ~170, o 1 a ~150, o 4 a ~85 e o 2 a ~65 m/s², com a curva mais larga.\n\nA pergunta: qual cinto oferece **menor risco** de lesão interna?",
        "A lesão depende da **força** do cinto sobre o corpo, e pela 2ª lei de Newton F = m·a: com a mesma massa, menor aceleração = menor força.\n\nComo a variação de velocidade é a mesma em todos os testes, o **impulso** (área sob a curva a × t, vezes a massa) é igual para todos. O cinto que \"espalha\" essa variação por **mais tempo** tem **pico de desaceleração menor**.\n\nO **cinto 2** tem a curva mais longa e o menor pico (~65 m/s²). Resposta **B**.",
        {"A": "O cinto 1 freia o boneco rápido (curva estreita), com pico de ~150 m/s²: força alta.",
         "C": "O cinto 3 tem o **maior** pico (~190 m/s²): é o de maior risco.",
         "D": "O cinto 4 tem pico de ~85 m/s², menor que o de 1, 3 e 5, mas ainda maior que o do cinto 2.",
         "E": "O cinto 5 tem pico de ~170 m/s²; ele \"segura\" o boneco só no fim, com desaceleração brusca."},
        "Mesma variação de velocidade para todos: ganha quem **demora mais** para frear, porque assim a **aceleração máxima** (e a força) fica menor.",
        [rec("d17_99", "correta", "Descomplica"), rec("ass17_99", "analise", "Plataforma Assaad"), rec("ag99", "D", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Lei da conservação da quantidade de movimento (momento linear) e teorema do impulso", "Impulso e tempo de colisão"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Leis de Newton", "Força proporcional à desaceleração")],
        "**Objetivo:** usar F = m·a e o teorema do impulso para comparar cintos a partir de um gráfico.\n\n**O que facilita:** basta comparar os picos das curvas.\n\n**O que dificulta:** ler cinco curvas sobrepostas e entender que todas têm a mesma área (mesmo Δv).\n\n" + FONTE + "\n\n" + inep(99),
        "Deixe cair um ovo sobre uma almofada e sobre a mesa (dentro de um saco plástico): mesma variação de velocidade, tempos de parada diferentes.",
        "Cintos com pré-tensionador e limitador de força, airbags e zonas de deformação dos carros funcionam pelo mesmo princípio: aumentar o tempo de frenagem do corpo.",
        recp(*chaves(99), "obj17"),
        fontes(99)),
    "100": mc(
        "Pesquisadores criaram uma **plaqueta artificial** (polímero coberto de anticorpos) que, num sangramento, vira uma **rede** que gruda nas lesões dos vasos e acelera a **coagulação**.\n\nA pergunta: pacientes de qual doença seriam beneficiados?",
        "O material ajuda a **coagulação**, então serve a quem tem dificuldade de coagular.\n\nA **hemofilia** é uma doença genética (ligada ao cromossomo X) em que falta um fator de coagulação; o sangue demora a coagular e há sangramentos prolongados. Resposta **B**.",
        {"A": "A filariose (elefantíase) é causada por um verme que obstrui os vasos linfáticos; não tem relação com coagulação.",
         "C": "Na aterosclerose há placas de gordura nas artérias; acelerar a coagulação poderia até **piorar** o risco de trombose.",
         "D": "A doença de Chagas é causada pelo protozoário *Trypanosoma cruzi* e afeta principalmente o coração; não é um distúrbio de coagulação.",
         "E": "A aids enfraquece o sistema imunológico (destrói linfócitos T CD4); não é uma doença da coagulação."},
        "Pergunte-se: qual doença tem como sintoma principal o **sangramento** que demora a parar?",
        [rec("d17_100", "correta", "Descomplica"), rec("ass17_100", "analise", "Plataforma Assaad"), rec("ag100", "C", "Projeto Agatha")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Hemofilia e coagulação"),
         cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Plaquetas e coagulação do sangue")],
        "**Objetivo:** relacionar a função das plaquetas e da coagulação a uma doença.\n\n**O que facilita:** só uma alternativa é distúrbio de coagulação.\n\n**O que dificulta:** quem lê \"anticorpos\" pode pensar em doenças do sistema imune (aids).\n\n" + FONTE + "\n\n" + inep(100),
        "Faça um esquema da cascata de coagulação (plaquetas → fatores → fibrina) e marque onde falha na hemofilia.",
        "O SUS distribui fatores de coagulação para pessoas com hemofilia; novas terapias, inclusive gênicas, vêm sendo aprovadas no mundo.",
        recp(*chaves(100), "obj17"),
        fontes(100)),
}

salvar(PROVA, F)

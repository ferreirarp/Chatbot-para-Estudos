#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 91 a 100."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2026/dia-2-questao-{n}"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2026-dia-2/"
MTX = "https://matrix.chapeudomago.com.br/enem/2026/regular/ciencias-natureza/questao-{n}"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2026/enem-dia-2-15-11-2026-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2026"
TM = "https://www.todamateria.com.br/gabarito-enem-2026-prova-ciencias-da-natureza-correcao-extraoficial/"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2026/segundo-dia/"

novo("tm_cn", "Resolução comentada de Ciências da Natureza do ENEM 2026 (Toda Matéria)", TM, "comentario")
for n in (91, 92, 94, 95, 97, 98, 100):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (caderno azul)", MEM.format(n=n), "comentario")
for n in (91, 94, 95, 96, 97, 98, 100):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASS.format(n=n), "comentario")
for n in (91, 94, 96):
    novo(f"mtx{n}", f"Resolução comentada da questão {n} (MaTRIx)", MTX.format(n=n), "comentario")
for n in (91, 94, 96, 100):
    novo(f"pol{n}", f"Resolução da questão {n} (caderno azul, Poliedro)", POL.format(n=n), "comentario")
novo("ot93", "Questão 93: fixação biológica de nitrogênio (O Tempo)", "https://www.otempo.com.br/enem/2026/questao-93-dia-2", "comentario")
novo("ot99", "Questão 99: biogás e energia elétrica (O Tempo)", "https://www.otempo.com.br/enem/2026/questao-99-dia-2", "comentario")
novo("des99", "Questão 99 do caderno azul (Descomplica)", DES + "se-todos-os-residuos-organicos-coletados-fossem-utilizados-p/", "comentario")
novo("des93", "Questão 93 do caderno azul (Descomplica)", DES + "essa-economia-acontece-porque-os-microrganismos-citados/", "comentario")
novo("salinha97", "Questão 97: elétron em espiral (explicação)", "https://salinhadobreno.com.br/questoes-enem-fisica/2026/questao-97-eletron-em-espiral/", "comentario")
novo("band_hungria", "Mariangela Hungria receberá o Prêmio Mundial da Alimentação (Band)", "https://www.band.com.br/agro/mariangela-hungria-recebera-o-premio-mundial-da-alimentacao", "artigo")
novo("mandioca", "Mandioca", "https://pt.wikipedia.org/wiki/Mandioca", "wikipedia")
novo("cianeto", "Cianeto", "https://pt.wikipedia.org/wiki/Cianeto", "wikipedia")
novo("mare_negra", "Maré negra (derramamento de petróleo)", "https://pt.wikipedia.org/wiki/Mar%C3%A9_negra", "wikipedia")
novo("reacao", "Reação química", "https://pt.wikipedia.org/wiki/Rea%C3%A7%C3%A3o_qu%C3%ADmica", "wikipedia")
novo("fixacao_n", "Fixação de nitrogênio", "https://pt.wikipedia.org/wiki/Fixa%C3%A7%C3%A3o_de_nitrog%C3%AAnio", "wikipedia")
novo("rhizobium", "Rhizobium", "https://pt.wikipedia.org/wiki/Rhizobium", "wikipedia")
novo("separacao", "Separação de misturas", "https://pt.wikipedia.org/wiki/Separa%C3%A7%C3%A3o_de_misturas", "wikipedia")
novo("centrifuga", "Centrífuga", "https://pt.wikipedia.org/wiki/Centr%C3%ADfuga", "wikipedia")
novo("amperimetro", "Amperímetro", "https://pt.wikipedia.org/wiki/Amper%C3%ADmetro", "wikipedia")
novo("serie", "Circuito em série", "https://pt.wikipedia.org/wiki/Circuito_em_s%C3%A9rie", "wikipedia")
novo("rutherford", "Modelo atômico de Rutherford", "https://pt.wikipedia.org/wiki/Modelo_at%C3%B4mico_de_Rutherford", "wikipedia")
novo("modelo_atomico", "Modelo atômico", "https://pt.wikipedia.org/wiki/Modelo_at%C3%B4mico", "wikipedia")
novo("btu", "BTU (unidade térmica britânica)", "https://pt.wikipedia.org/wiki/BTU", "wikipedia")
novo("aterro", "Aterro sanitário", "https://pt.wikipedia.org/wiki/Aterro_sanit%C3%A1rio", "wikipedia")
novo("residuo", "Resíduo sólido", "https://pt.wikipedia.org/wiki/Res%C3%ADduo_s%C3%B3lido", "wikipedia")
novo("molaridade", "Molaridade (concentração em mol/L)", "https://pt.wikipedia.org/wiki/Molaridade", "wikipedia")
novo("mol", "Mol", "https://pt.wikipedia.org/wiki/Mol", "wikipedia")

F = {
    "91": mc(
        "A mandioca-brava tem **linamarina**, uma substância que guarda o veneno **ácido cianídrico (HCN)**. Os povos indígenas a tornam segura **fervendo a mandioca em água**. O esquema mostra duas etapas:\n1. a linamarina reage com a água (com a ajuda das enzimas **linamarases**, aquecimento e pH 5,5) e vira **glicose + acetona cianidrina**;\n2. a acetona cianidrina se decompõe em **HCN + acetona** (seta dupla: equilíbrio).\n\nA pergunta: por que o processo **como um todo** deixa a mandioca segura?",
        "Siga o veneno até o fim do esquema. A etapa 1 não elimina o cianeto: o grupo C≡N continua na acetona cianidrina. A etapa 2 **libera o HCN**. Então a segurança depende do que acontece com o HCN depois de liberado.\n\nO HCN é uma molécula pequena que ferve por volta de 26 °C. Na panela, a 100 °C, ele **escapa como gás**; o que se dissolve **sai com a água do cozimento**, que é jogada fora. Como o HCN vai saindo, o equilíbrio da etapa 2 continua produzindo mais HCN até a acetona cianidrina acabar. Resposta **C**.",
        {"A": "Um dos produtos finais é justamente o HCN, que é muito tóxico. Quem marca A olha só para a glicose da etapa 1.",
         "B": "O esquema não mostra o HCN atrapalhando a enzima. E, se atrapalhasse, sobraria mais linamarina na mandioca, o que a deixaria menos segura.",
         "D": "A linamarina tem uma glicose cheia de grupos OH na estrutura: ela não evapora. Ela é **quebrada** na etapa 1. Quem evapora é o HCN.",
         "E": "A linamarina é hidrolisada, sim, mas o catalisador é a **enzima** (linamarase). Aquecimento é uma condição que acelera a reação, não um catalisador. E a hidrólise sozinha não resolve: ela libera o veneno, que ainda precisa sair."},
        "Quando a pergunta diz **\"o processo como um todo\"**, siga a substância perigosa até a última etapa e pergunte: **como ela sai** do alimento?",
        [rec("mandioca", "enunciado"), rec("cianeto", "correta"), rec("mem91", "E", "Memorize Vestibular"), rec("ass91", "analise", "Plataforma Assaad")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química nos alimentos", "Fervura da mandioca-brava: liberação e remoção do HCN"),
         cl(QUI, "Transformação Química e Equilíbrio", "Fatores que alteram o sistema em equilíbrio", "Retirada de produto volátil desloca o equilíbrio (acetona cianidrina ⇌ HCN + acetona)"),
         cl(QUI, "Dinâmica das Transformações Químicas", "Fatores que alteram a velocidade de reação: concentração, pressão, temperatura e catalisador", "Enzima como catalisador × aquecimento como condição")],
        "**Objetivo:** interpretar um esquema reacional e identificar a propriedade (volatilidade e solubilidade do HCN) que explica uma prática tradicional.\n\n**O que facilita:** o texto já diz que a fervura é feita com água.\n\n**O que dificulta:** a alternativa E é uma frase quase verdadeira (a linamarina é hidrolisada), com um erro conceitual no fim (aquecimento como catalisador). Segundo dados divulgados pela Memorize, só cerca de 15% dos seus usuários acertaram, e a E atraiu cerca de 38%.\n\n**Contexto:** o texto valoriza um saber indígena com explicação química, o que é recorrente no ENEM.",
        "Mostre o esquema e peça que os alunos circulem, em cada etapa, onde está o grupo C≡N. Depois discuta: por que a farinha de mandioca passa por prensagem e torra? Termine separando, num quadro, catalisador (substância que se regenera) e condições de reação (temperatura, pH).",
        "A mandioca é base da alimentação em muitas regiões do Brasil e da África. Casos de intoxicação por mandioca-brava mal processada ainda acontecem, por isso o conhecimento tradicional de preparo (ralar, prensar, ferver, torrar) é uma questão de saúde pública.",
        recp("mandioca", "cianeto"),
        (MEM.format(n=91), ASS.format(n=91), TM, DES + "esse-processo-como-um-todo-garante-o-consumo-seguro-porque/")),
    "92": mc(
        "Quando o petróleo vaza no mar, ele passa por vários processos ao mesmo tempo (o \"intemperismo\" do óleo). A figura mostra: espalhamento (I), evaporação (II), oxidação (III), dispersão (IV) e sedimentação (V), além de outros não numerados.\n\nA pergunta: qual dos processos numerados é uma **transformação química**?",
        "Transformação química é quando **surgem substâncias novas**. Veja cada processo:\n- **I, espalhamento:** a mancha só aumenta de área;\n- **II, evaporação:** parte do óleo muda de estado físico (líquido → gás);\n- **III, oxidação:** componentes do petróleo **reagem com o oxigênio** (com ajuda da luz do Sol) e formam **outras substâncias**;\n- **IV, dispersão:** o óleo se quebra em gotinhas que se espalham na água;\n- **V, sedimentação:** partículas mais densas descem para o fundo.\n\nSó a oxidação muda a composição das substâncias. Resposta **C**.",
        {"A": "Espalhamento só muda a área da mancha; as substâncias continuam as mesmas.",
         "B": "Evaporação é mudança de estado físico. A substância que vira vapor é a mesma que estava no líquido.",
         "D": "Na dispersão o óleo é dividido em gotas pequenas, mas continua sendo o mesmo óleo.",
         "E": "Sedimentação é o depósito de partículas no fundo por causa da densidade. Não forma nada novo."},
        "Pergunte sempre: **apareceu substância nova?** Se sim, é química (oxidação, combustão, biodegradação). Se só mudou forma, tamanho, lugar ou estado físico, é física.",
        [rec("reacao", "correta"), rec("mare_negra", "enunciado"), rec("mem92", "analise", "Memorize Vestibular")],
        [cl(QUI, "Transformações Químicas", "Evidências de transformações químicas", "Fenômeno químico × físico no intemperismo do petróleo"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Comportamento de manchas de óleo no mar")],
        "**Objetivo:** distinguir transformação química de física num contexto ambiental.\n\n**O que facilita:** o nome \"oxidação\" já indica reação.\n\n**O que dificulta:** a figura também mostra processos não numerados, como **biodegradação** (que também é química, feita por microrganismos). Como ela não tem número, não aparece nas alternativas; quem tenta \"achar a biodegradação\" pode se confundir.\n\n**Contexto:** a figura é atribuída à Marinha do Brasil.",
        "Projete a figura e peça que cada grupo classifique **todos** os processos, inclusive os sem número (emulsificação, dissolução, biodegradação), como físico ou químico, com uma justificativa de uma linha.",
        "Em 2019, manchas de óleo atingiram centenas de praias do Nordeste e do Sudeste. Entender o intemperismo do petróleo ajuda a explicar por que o óleo chegou às praias em pelotas e placas, e por que a limpeza é demorada.",
        recp("mare_negra", "reacao"),
        (MEM.format(n=92),)),
    "93": mc(
        "A pesquisadora da Embrapa **Mariangela Hungria** ganhou o Prêmio Mundial de Alimentação de 2025. Ela estuda plantas como a **soja** associadas a **bactérias que formam nódulos nas raízes**. Por causa dessa parceria, os agricultores gastam menos com **adubos nitrogenados**.\n\nA pergunta: por que essas bactérias geram essa economia?",
        "O ar tem cerca de 78% de **gás nitrogênio (N₂)**, mas as plantas não conseguem usar o N₂ diretamente. As bactérias dos nódulos (como as do grupo dos rizóbios) têm uma enzima que **transforma o N₂ do ar em amônia**, uma forma que a planta consegue **assimilar** e usar para fazer proteínas e DNA. Em troca, a planta dá açúcares às bactérias. Com nitrogênio \"de graça\" vindo do ar, precisa-se de menos adubo. Resposta **C**.",
        {"A": "As bactérias dos nódulos não \"ajudam a absorver\" nitrito do solo; elas produzem nitrogênio utilizável a partir do ar.",
         "B": "Elas não capturam íons já presentes no solo. A fonte é o **N₂ atmosférico**, um gás.",
         "D": "Decompor matéria orgânica é papel dos decompositores do solo, não das bactérias simbióticas dos nódulos.",
         "E": "Transformar compostos orgânicos em inorgânicos (amonificação) é outra etapa do ciclo do nitrogênio, feita por decompositores."},
        "**Nódulo na raiz de leguminosa** = bactéria **fixadora de nitrogênio** = N₂ do ar virando amônia. Essa associação aparece muito no ENEM.",
        [rec("fixacao_n", "correta"), rec("rhizobium", "dica"), rec("band_hungria", "enunciado"), rec("ot93", "analise", "O Tempo")],
        [cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Fixação biológica de nitrogênio por bactérias dos nódulos"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Mutualismo entre soja e bactérias fixadoras"),
         cl(BIO, "Moléculas, células e tecidos", "Biotecnologia e sustentabilidade", "Inoculantes biológicos que substituem adubo nitrogenado")],
        "**Objetivo:** reconhecer a fixação biológica de nitrogênio e sua importância econômica.\n\n**O que facilita:** \"nódulos nas raízes\" é uma pista clássica.\n\n**O que dificulta:** as alternativas citam outras etapas reais do ciclo do nitrogênio (decomposição, amonificação); quem não sabe a ordem do ciclo pode trocar as etapas.\n\n**Contexto:** a questão valoriza ciência brasileira atual (prêmio de 2025).",
        "Desenhe o ciclo do nitrogênio no quadro e peça que os alunos coloquem cada alternativa da questão na etapa certa do ciclo. Se possível, mostre raízes de feijão ou soja com nódulos.",
        "O uso de bactérias fixadoras na soja (inoculantes) reduz a importação de adubos nitrogenados e as emissões de gases ligadas à fabricação desses adubos. Foi esse trabalho que rendeu o prêmio a Mariangela Hungria.",
        recp("fixacao_n", "rhizobium", "band_hungria"),
        ("https://www.otempo.com.br/enem/2026/questao-93-dia-2", DES + "essa-economia-acontece-porque-os-microrganismos-citados/")),
    "94": mc(
        "Um pesquisador queria obter o princípio ativo de folhas de uma planta medicinal. Ele fez três coisas, nesta ordem:\n1. colocou as folhas em água e **aqueceu a 100 °C** por dez minutos;\n2. separou a mistura com **funil e algodão**;\n3. levou o líquido, que ainda tinha partículas pequenas, a um aparelho de **rotação intensa** e recolheu a parte de cima (o sobrenadante).\n\nA pergunta: qual é o nome de cada etapa?",
        "1. Aquecer folhas em água faz as substâncias da planta **passarem para a água** (como num chá): é uma **extração**.\n2. Funil com algodão segura os pedaços sólidos e deixa o líquido passar: **filtração**.\n3. Girar muito rápido faz as partículas pequenas irem para o fundo do tubo: **centrifugação** (é uma decantação acelerada).\n\nSequência: extração, filtração e centrifugação. Resposta **B**.",
        {"A": "A ordem está errada: a extração vem primeiro (é ela que tira o princípio ativo das folhas). E a etapa de rotação não é decantação simples.",
         "C": "Destilação exige evaporar e condensar o líquido; o pesquisador só aqueceu as folhas na água. Também não houve formação de precipitado.",
         "D": "Centrifugação é a última etapa, não a primeira.",
         "E": "Não houve precipitação (formação de sólido a partir de uma solução), e a filtração com funil e algodão não aparece."},
        "Traduza cada ação para o nome do processo: **chá = extração**; **funil + papel/algodão = filtração**; **girar rápido = centrifugação**.",
        [rec("separacao", "correta"), rec("centrifuga", "dica"), rec("mem94", "analise", "Memorize Vestibular"), rec("mtx94", "A", "MaTRIx")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Extração, filtração e centrifugação de um extrato vegetal")],
        "**Objetivo:** associar procedimentos de laboratório aos nomes dos métodos de separação.\n\n**O que facilita:** o texto descreve cada etapa com o equipamento usado.\n\n**O que dificulta:** confundir centrifugação com decantação (o centrifugador acelera a decantação) e esquecer que \"fazer um chá\" é uma extração.",
        "Faça a sequência em sala com chá de folhas (ou capim-santo): aquecer, coar com filtro de papel e, se houver centrífuga, centrifugar. Sem centrífuga, deixe o líquido em repouso e compare com a decantação.",
        "A busca de princípios ativos em plantas medicinais brasileiras é uma área ativa de pesquisa, e esses métodos simples são o primeiro passo antes de testes de atividade biológica.",
        recp("separacao", "centrifuga"),
        (MEM.format(n=94), ASS.format(n=94), MTX.format(n=94), POL.format(n=94))),
    "95": mc(
        "Numa maquete, quatro lâmpadas iguais (A, B, C e D) estão ligadas a duas baterias em série. Dois amperímetros medem correntes: **i₁** e **i₂**. A pergunta: em que situação as duas correntes ficam **iguais e diferentes de zero**?\n\nPrimeiro, leia o circuito na figura:\n- **A e B estão em paralelo** (as pontas de cima se unem; as de baixo também);\n- o amperímetro de **i₁** está só no fio da lâmpada **A**;\n- esse conjunto A‖B está **em série com C e D**, e o amperímetro de **i₂** está no fio de D, por onde passa **toda** a corrente.",
        "- **i₂** é a corrente total do circuito.\n- **i₁** é só a parte que passa por A.\n\nCom todas acesas, a corrente total se divide entre A e B, então i₁ é metade de i₂. Para i₁ = i₂, **toda** a corrente precisa passar por A, ou seja, o ramo de B precisa estar aberto: **lâmpada B queimada**. O circuito continua fechado (A, C e D em série), então as correntes não são nulas. Resposta **C**.",
        {"A": "Com todas ligadas, a corrente total se divide entre A e B: i₁ fica com cerca de metade de i₂.",
         "B": "Se A queimar, nenhuma corrente passa pelo amperímetro de i₁: i₁ = 0, enquanto i₂ continua passando por B.",
         "D": "C está em série com tudo. Se ela queimar, o circuito inteiro abre e as duas correntes ficam **nulas**. A questão pede correntes não nulas.",
         "E": "Mesmo caso de C: D em série com tudo, queimou, abriu o circuito, as duas correntes ficam zero."},
        "Antes de calcular, **redesenhe o circuito** de forma simples e marque onde está cada amperímetro. Lâmpada em série queimada apaga tudo; em paralelo, desvia a corrente para o outro ramo.",
        [rec("serie", "correta"), rec("amperimetro", "dica"), rec("mem95", "analise", "Memorize Vestibular"), rec("ass95", "D", "Plataforma Assaad")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Lâmpadas em série e em paralelo; efeito de uma lâmpada queimada"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Medidores elétricos", "Posição do amperímetro e corrente medida")],
        "**Objetivo:** interpretar um circuito misto desenhado de forma realista e prever correntes quando um elemento se abre.\n\n**O que facilita:** não há contas; basta raciocinar sobre caminhos da corrente.\n\n**O que dificulta:** o desenho em perspectiva (lâmpadas na parede e no teto) esconde que A e B estão em paralelo, e o amperímetro de i₁ está só no ramo de A. Quem não redesenha o circuito tende a chutar.",
        "Peça que os alunos transformem o desenho da maquete em um esquema com símbolos. Depois monte o circuito com pilhas e lâmpadas pequenas e tire uma lâmpada de cada vez, observando quais apagam.",
        "Instalações elétricas de casas usam ligação em paralelo justamente para que uma lâmpada queimada não apague as outras, ao contrário de pisca-piscas antigos ligados em série.",
        recp("serie", "amperimetro"),
        (MEM.format(n=95), ASS.format(n=95), DES + "as-correntes-medidas-nos-amperimetros-serao-iguais-e-nao-nul/")),
    "96": mc(
        "Os répteis foram os primeiros vertebrados tipicamente **terrestres**. Uma das características que permitiu isso foi a **pele grossa e rica em queratina**.\n\nA pergunta: para que serviu essa adaptação?",
        "Fora da água, o grande risco para um animal é **perder água** pela pele. A queratina é uma proteína resistente e pouco permeável; uma pele grossa e queratinizada funciona como uma **barreira contra a evaporação**. Os anfíbios, que têm pele fina e úmida, dependem de ambientes úmidos; os répteis puderam ocupar lugares secos. Resposta **C**.",
        {"A": "A pele não está ligada à eficiência da locomoção; isso depende de esqueleto, músculos e membros.",
         "B": "Os répteis são **ectotérmicos**: a temperatura do corpo depende do ambiente. A pele queratinizada não mantém a temperatura.",
         "D": "É o contrário: pele grossa e queratinizada **reduz** as trocas gasosas pela pele. Os répteis respiram por pulmões.",
         "E": "Excreção de compostos menos tóxicos (como ácido úrico) é outra adaptação ao ambiente terrestre, mas é feita pelos rins, não pela pele."},
        "Adaptações ao ambiente terrestre têm quase sempre a ver com **não perder água**: pele queratinizada, ovo com casca, excreção de ácido úrico.",
        [rec("queratina", "correta"), rec("ass96", "analise", "Plataforma Assaad"), rec("mtx96", "E", "MaTRIx")],
        [cl(BIO, "Identidade dos seres vivos", "Evolução e padrões anatômicos e fisiológicos observados nos seres vivos", "Pele queratinizada dos répteis e conquista do ambiente terrestre"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Proteção contra a desidratação")],
        "**Objetivo:** relacionar uma estrutura (pele queratinizada) à sua função adaptativa.\n\n**O que facilita:** é um conteúdo clássico de zoologia dos vertebrados.\n\n**O que dificulta:** a alternativa E é uma adaptação real dos répteis ao ambiente terrestre, mas não da pele. É preciso ligar a estrutura citada à função certa.",
        "Monte um quadro comparando anfíbios e répteis: pele, respiração, ovo, excreção, dependência de água. Peça que os alunos marquem quais características ajudam a evitar a desidratação.",
        "A queratina também forma unhas, cabelos, penas e escamas. Cremes e produtos de cabelo exploram essa proteína, o que é um gancho para conversar sobre propaganda e ciência.",
        recp("queratina"),
        (ASS.format(n=96), MTX.format(n=96), POL.format(n=96), DES + "evolutivamente-essa-adaptacao-do-grupo-contribuiu-para-a/")),
    "97": mc(
        "No modelo de Rutherford, o elétron gira ao redor do núcleo, preso por uma força elétrica (lei de Coulomb): ela é **inversamente proporcional ao quadrado da distância** (F ∝ 1/d²). O texto lembra que, pela teoria clássica, o elétron perderia energia e **cairia em espiral** no núcleo.\n\nA pergunta: que gráfico mostra a força elétrica ao longo do tempo nessa queda?",
        "Na espiral, a distância **d diminui** com o tempo. Como F ∝ 1/d², a força **aumenta**. E não aumenta de forma uniforme: quando d fica pequeno, 1/d² cresce muito rápido (se d cai pela metade, F fica 4 vezes maior). O gráfico certo é uma curva que **sobe cada vez mais rápido** no fim. Resposta **D**.",
        {"A": "Força constante seria uma órbita estável (distância fixa), justamente o que a teoria clássica diz que **não** acontece.",
         "B": "Força diminuindo indicaria o elétron se afastando do núcleo; na espiral ele se aproxima.",
         "C": "A força aumenta, mas não em linha reta: como depende de 1/d², o crescimento fica cada vez mais rápido.",
         "E": "Mostra a força caindo; o comportamento é o oposto, porque a distância diminui."},
        "Em **F ∝ 1/d²**, pense em números: d pela metade → F × 4; d a um terço → F × 9. Quando a distância vai a zero, a força \"explode\".",
        [rec("rutherford", "enunciado"), rec("modelo_atomico", "dica"), rec("salinha97", "correta", "Salinha do Breno"), rec("ass97", "analise", "Plataforma Assaad")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Coulomb", "Força elétrica em função da distância no átomo de hidrogênio"),
         cl(QUI, "Transformações Químicas", "Natureza elétrica da matéria: Modelo Atômico de Thomson, Rutherford, Rutherford-Bohr", "Instabilidade do modelo planetário pela teoria clássica"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura de gráfico de grandeza inversamente proporcional ao quadrado")],
        "**Objetivo:** aplicar a lei de Coulomb qualitativamente e escolher o gráfico que representa F ∝ 1/d² com d diminuindo.\n\n**O que facilita:** o próprio enunciado descreve a lei de Coulomb e a espiral.\n\n**O que dificulta:** a alternativa C (reta crescente) acerta o sentido, mas erra a forma; é preciso perceber que a dependência é quadrática inversa.\n\n**Contexto:** é uma questão que liga Física e Química (modelos atômicos) e mostra por que o modelo de Bohr foi necessário.",
        "Faça uma tabela com d = 4, 2, 1, 0,5 (unidades arbitrárias) e calcule 1/d². Peça que os alunos marquem os pontos num gráfico e vejam a curva aparecer. Depois conte a história: o problema da espiral levou ao modelo de Bohr.",
        "A física quântica, que resolveu a instabilidade do átomo de Rutherford, está na base de tecnologias como lasers, LEDs e chips de computador.",
        recp("rutherford", "modelo_atomico"),
        ("https://salinhadobreno.com.br/questoes-enem-fisica/2026/questao-97-eletron-em-espiral/", ASS.format(n=97), DES + "qual-grafico-apresenta-a-forca-de-atracao-entre-o-nucleo-e-o/")),
    "98": mc(
        "Uma engenheira precisa escolher o ar-condicionado de um escritório. O quadro lista o calor liberado:\n- 10 lâmpadas de 100 W;\n- 20 computadores de 150 W;\n- 2 geladeiras de 500 W;\n- 20 pessoas de 200 W.\n\nAs paredes são isolantes e **1 Btu/h = 0,3 W**. A pergunta: qual a capacidade, em Btu/h, do aparelho mais econômico que dá conta?",
        "**1. Calor total (em W):**\n- lâmpadas: 10 × 100 = 1.000 W\n- computadores: 20 × 150 = 3.000 W\n- geladeiras: 2 × 500 = 1.000 W\n- pessoas: 20 × 200 = 4.000 W\n- total: **9.000 W**\n\n**2. Converter para Btu/h:** cada 0,3 W vale 1 Btu/h, então divida: 9.000 ÷ 0,3 = **30.000 Btu/h**.\n\nO aparelho precisa retirar exatamente esse calor para manter a temperatura constante. Resposta **E**.",
        {"A": "7.000 Btu/h equivale a só 2.100 W, bem menos que os 9.000 W produzidos.",
         "B": "10.000 Btu/h = 3.000 W. Pode sair de quem contou só os computadores.",
         "C": "12.000 Btu/h = 3.600 W. Não dá conta do calor total.",
         "D": "24.000 Btu/h = 7.200 W. É quem esqueceu uma parcela (por exemplo, as geladeiras e as lâmpadas). Ainda falta potência."},
        "Cuidado com a conversão: se **1 Btu/h = 0,3 W**, para passar de W para Btu/h você **divide** por 0,3 (o número em Btu/h fica maior).",
        [rec("btu", "correta"), rec("mem98", "analise", "Memorize Vestibular"), rec("ass98", "dica", "Plataforma Assaad")],
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Soma de potências térmicas dissipadas num ambiente"),
         cl(FIS, "O calor e os fenômenos térmicos", "Aplicações e fenômenos térmicos de uso cotidiano", "Dimensionamento de ar-condicionado em Btu/h"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Sistema Internacional de Unidades", "Conversão entre W e Btu/h")],
        "**Objetivo:** somar potências e converter unidades para dimensionar um equipamento.\n\n**O que facilita:** números redondos e um quadro organizado.\n\n**O que dificulta:** a conversão no sentido certo (dividir por 0,3) e lembrar que **pessoas** também liberam calor.",
        "Peça que os alunos calculem a carga térmica da própria sala de aula (alunos, lâmpadas, computadores) e comparem com a capacidade do ar-condicionado da escola, se houver.",
        "A escolha do ar-condicionado pela capacidade certa evita desperdício de energia: aparelho pequeno demais funciona sem parar; grande demais liga e desliga muito. O selo Procel ajuda a comparar o consumo.",
        recp("btu"),
        (MEM.format(n=98), ASS.format(n=98))),
    "99": mc(
        "O texto traz dados sobre o lixo urbano no Brasil em 2022:\n- **196 mil toneladas** de resíduos coletados por dia;\n- **45%** do coletado é orgânico;\n- **20 kg** de resíduo orgânico produzem **1 m³ de biogás**;\n- **1 m³ de biogás** gera **1,2 kWh** de energia elétrica.\n\nA pergunta: se todo o orgânico coletado virasse biogás, quanta energia seria gerada por dia?",
        "**1. Massa de orgânicos:** 45% de 196.000 t = 88.200 t = **88.200.000 kg** por dia.\n\n**2. Volume de biogás:** 88.200.000 ÷ 20 = **4.410.000 m³**.\n\n**3. Energia:** 4.410.000 × 1,2 ≈ **5.292.000 kWh ≈ 5,3 × 10⁶ kWh**. Resposta **C**.\n\nO texto tem muitos números (211 mil t geradas, 93% coletados, 34% recicláveis, 40% em lixões, 60% em aterros) que **não entram** na conta: a pergunta fala de **todo o orgânico coletado**.",
        {"A": "1,2 × 10⁷ kWh sai de quem usa o total coletado (196 mil t), esquecendo os 45%.",
         "B": "7,1 × 10⁶ kWh não corresponde a uma leitura correta dos dados; pode vir de misturar porcentagens que não pertencem à pergunta.",
         "D": "3,2 × 10⁶ kWh é o resultado de quem aplica também os 60% que vão para aterros. A pergunta supõe que **todo** o orgânico coletado seja usado.",
         "E": "2,1 × 10⁶ kWh vem de quem usa os 40% dispostos irregularmente, que não têm relação com o cálculo pedido."},
        "Em questões com muitos dados, **sublinhe o que a pergunta pede** e só depois escolha os números. Converta toneladas em quilogramas antes de dividir por 20 kg.",
        [rec("aterro", "dica"), rec("residuo", "enunciado"), rec("ot99", "correta", "O Tempo"), rec("des99", "analise", "Descomplica")],
        [cl(QUI, "Energias Químicas no Cotidiano", "Biomassa", "Biogás de resíduos orgânicos e geração de eletricidade"),
         cl(QUI, "Representação das transformações químicas", "Aspectos quantitativos das transformações químicas", "Cálculo com porcentagens e proporções em cadeia"),
         cl(BIO, "Ecologia e ciências ambientais", "Noções de saneamento básico", "Destinação dos resíduos sólidos urbanos")],
        "**Objetivo:** fazer uma cadeia de proporções com dados reais, selecionando as informações relevantes.\n\n**O que facilita:** os fatores de conversão estão prontos no texto.\n\n**O que dificulta:** o excesso de porcentagens. As alternativas D e E parecem sair de quem aplica os 60% ou os 40% sem necessidade.\n\n**Observação:** as explicações para os distratores B, D e E são reconstruções prováveis; não há como saber exatamente o raciocínio de quem as marcou.",
        "Peça que os alunos montem a conta em forma de \"trilho\" (t → kg → m³ → kWh), escrevendo a unidade em cada passo. Depois discuta: quantas casas essa energia abasteceria por dia, usando o consumo da conta de luz da família?",
        "O Brasil ainda tem muitos lixões, embora a Política Nacional de Resíduos Sólidos preveja sua eliminação. Aproveitar o biogás de aterros reduz a emissão de metano, um gás de efeito estufa potente.",
        recp("aterro", "residuo"),
        ("https://www.otempo.com.br/enem/2026/questao-99-dia-2", DES + "se-todos-os-residuos-organicos-coletados-fossem-utilizados-p/")),
    "100": mc(
        "Um professor diz que a **concentração** é uma propriedade **intensiva**: não depende da quantidade de amostra. Por isso, a concentração de água em mol/L é a mesma em 25 mL ou em 500 mL de água pura. Dados: densidade da água 1,0 g/mL; massas molares H = 1 e O = 16.\n\nA pergunta: qual é a concentração da água pura, em mol/L?",
        "Use **1 litro** de água (qualquer volume dá o mesmo resultado):\n\n**1. Massa:** 1 L = 1.000 mL; com densidade 1,0 g/mL, a massa é **1.000 g**.\n\n**2. Massa molar da água:** H₂O = 2 × 1 + 16 = **18 g/mol**.\n\n**3. Quantidade de matéria:** 1.000 ÷ 18 ≈ **55,6 mol**.\n\nEm 1 L: cerca de **56 mol/L**. Resposta **E**.",
        {"A": "0,055 mol/L sai de quem usa 1 g em vez de 1.000 g (esquece de converter mL em L) ou inverte a divisão.",
         "B": "1,4 mol/L é a quantidade de água em 25 mL (25 ÷ 18), sem dividir pelo volume. Isso é quantidade de mol, não concentração.",
         "C": "18 é a massa molar da água (g/mol), não a concentração.",
         "D": "28 mol/L não sai de um raciocínio correto com os dados; pode vir de usar a massa molar errada (por exemplo, H₂O = 36 g/mol) ou de dividir o resultado por dois."},
        "Para concentração de um **líquido puro**, imagine 1 L: massa = densidade × volume; depois divida pela massa molar.",
        [rec("molaridade", "correta"), rec("mol", "dica"), rec("mem100", "analise", "Memorize Vestibular"), rec("pol100", "B", "Poliedro")],
        [cl(QUI, "Água", "Concentração das soluções", "Concentração em mol/L da água pura"),
         cl(QUI, "Representação das transformações químicas", "Grandezas Químicas: massa, volume, mol, massa molar, constante de Avogadro", "Massa molar da água e quantidade de matéria"),
         cl(QUI, "Materiais, suas propriedades e usos", "Propriedades de materiais", "Propriedades intensivas × extensivas")],
        "**Objetivo:** usar densidade e massa molar para calcular a concentração molar de uma substância pura e reconhecer que ela é intensiva.\n\n**O que facilita:** os dados são poucos e diretos.\n\n**O que dificulta:** o conceito de \"concentração de água na água\" parece estranho. A alternativa B é a armadilha de quem calcula a quantidade de mol em 25 mL e para.",
        "Peça que metade da turma faça a conta com 25 mL e a outra metade com 500 mL. Quando todos chegarem a ~56 mol/L, discuta a diferença entre propriedades intensivas (densidade, concentração, temperatura) e extensivas (massa, volume).",
        "O valor de ~55,5 mol/L para a água aparece no cálculo do produto iônico da água e do pH, conteúdo que o aluno verá em equilíbrio químico.",
        recp("molaridade", "mol"),
        (MEM.format(n=100), ASS.format(n=100), POL.format(n=100))),
}

salvar(PROVA, F)

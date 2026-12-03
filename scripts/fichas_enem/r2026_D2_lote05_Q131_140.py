#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 131 a 140."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2026/dia-2-questao-{n}"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2026-dia-2/"
ASSP = "https://plataformaassaad.com.br/?p={p}"
MTX = "https://matrix.chapeudomago.com.br/enem/2026/regular/matematica/questao-{n}"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2026/enem-dia-2-15-11-2026-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2026"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2026/segundo-dia/"
TM = "https://www.todamateria.com.br/gabarito-enem-2026-prova-ciencias-da-natureza-correcao-extraoficial/"
WP = "https://pt.wikipedia.org/wiki/"

novo("tm_cn", "Resolução comentada de Ciências da Natureza do ENEM 2026 (Toda Matéria)", TM, "comentario")
for n in (131, 132, 136, 137, 140):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (caderno azul)", MEM.format(n=n), "comentario")
for n in (134, 135, 137, 138):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASS.format(n=n), "comentario")
for n, p in ((132, 86364), (133, 86365), (139, 86371)):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASSP.format(p=p), "comentario")
for n in (136, 137, 139, 140):
    novo(f"mtx{n}", f"Resolução comentada da questão {n} (MaTRIx)", MTX.format(n=n), "comentario")
for n in (136, 140):
    novo(f"pol{n}", f"Resolução da questão {n} (caderno azul, Poliedro)", POL.format(n=n), "comentario")
novo("des132", "Questão 132 do caderno azul (Descomplica)", DES + "nessa-situacao-a-visibilidade-reduzida-deve-se-a/", "comentario")
novo("des133", "Questão 133 do caderno azul (Descomplica)", DES + "os-grupos-funcionais-1-2-e-3-sao-respectivamente/", "comentario")
novo("des138", "Questão 138 do caderno azul (Descomplica)", DES + "essa-pessoa-escolhera-o-trajeto/", "comentario")
novo("des139", "Questão 139 do caderno azul (Descomplica)", DES + "a-parte-do-lucro-em-real-destinada-ao-socio-que-saiu-da-soci/", "comentario")
novo("vw132", "Questão resolvida: por que a neblina reduz a visão à noite (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/questao-resolvida-do-enem-2026-por-que-a-neblina-reduz-a-visao-a-noite/", "comentario")
novo("bv134", "ENEM 2026 cobra faróis na neblina e mangueira de jardim (Blog do Vestibular)", "https://www.blogdovestibular.com/enem/enem-2026-cobra-farois-na-neblina-e-mangueira-de-jardim-em-questoes-de-fisica.html", "artigo")
novo("linf_b", "Linfócito B (e plasmócitos)", WP + "Linf%C3%B3cito_B", "wikipedia")
novo("anticorpo", "Anticorpo (imunoglobulina)", WP + "Anticorpo", "wikipedia")
novo("linf_mem", "Linfócito B de memória", WP + "Linf%C3%B3cito_B_de_mem%C3%B3ria", "wikipedia")
novo("tyndall", "Efeito Tyndall", WP + "Efeito_Tyndall", "wikipedia")
novo("nevoeiro", "Nevoeiro", WP + "Nevoeiro", "wikipedia")
novo("baunilha", "Baunilha (vanilina)", WP + "Baunilha", "wikipedia")
novo("veratraldeido", "Veratraldeído (derivado da vanilina)", WP + "Veratralde%C3%ADdo", "wikipedia")
novo("venturi", "Tubo de Venturi (equação da continuidade)", WP + "Tubo_de_Venturi", "wikipedia")
novo("celula_comb", "Célula de combustível", WP + "C%C3%A9lula_de_combust%C3%ADvel", "wikipedia")
novo("prob_geom", "Probabilidade geométrica", WP + "Probabilidade_geom%C3%A9trica", "wikipedia")
novo("rapidez", "Rapidez (velocidade escalar média)", WP + "Rapidez", "wikipedia")
novo("prop_direta", "Proporção direta", WP + "Propor%C3%A7%C3%A3o_direta", "wikipedia")
novo("mediana", "Mediana (estatística)", WP + "Mediana_(estat%C3%ADstica)", "wikipedia")

F = {
    "131": mc(
        "A figura mostra uma **resposta imune secundária** (um segundo contato com a mesma bactéria). A **célula 1** tem anticorpos presos na superfície e reconhece a bactéria; ela é **ativada** e dá origem à **célula 2**, que aparece **liberando muitos anticorpos** (os \"Y\") que atingem as bactérias.\n\nA pergunta: que célula é a célula 2?",
        "A célula 1 é um **linfócito B** (de memória): tem anticorpos na membrana funcionando como receptores. Ao reconhecer o antígeno, ela se diferencia em **plasmócito**, uma célula especializada em **produzir e liberar grandes quantidades de anticorpos**. É exatamente o que a figura mostra na célula 2 (note também o citoplasma cheio de membranas, o retículo onde os anticorpos são fabricados). Resposta **E**.",
        {"A": "Basófilos liberam histamina e heparina em reações alérgicas e inflamatórias. Na figura, a célula 2 libera **anticorpos**.",
         "B": "O linfócito T auxiliar coordena a resposta, mas **não produz anticorpos**.",
         "C": "O macrófago **engole** (fagocita) as bactérias. A figura não mostra fagocitose, e sim liberação de anticorpos.",
         "D": "O linfócito T citotóxico destrói células do corpo infectadas por vírus, por contato. Não libera anticorpos."},
        "Na figura, procure **o que a célula faz**. Liberar \"Y\" (anticorpos) em grande quantidade = **plasmócito**, que vem do linfócito B.",
        [rec("linf_b", "correta"), rec("anticorpo", "dica"), rec("linf_mem", "enunciado"), rec("mem131", "analise", "Memorize Vestibular")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Antígenos e anticorpos", "Plasmócito: produção de anticorpos na resposta secundária"),
         cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Células do sistema imunológico e suas funções")],
        "**Objetivo:** identificar células do sistema imune pela função representada numa ilustração.\n\n**O que facilita:** a figura mostra claramente a célula 2 liberando anticorpos.\n\n**O que dificulta:** todas as alternativas descrevem funções verdadeiras de células reais; é preciso ligar a função à figura. A alternativa B (\"reconhece o invasor\") descreve melhor a célula 1.",
        "Faça um \"quem sou eu?\" com as células de defesa: cada aluno recebe uma célula e descreve sua função para a turma adivinhar. Depois relacione resposta secundária com o princípio das vacinas e das doses de reforço.",
        "A resposta secundária, mais rápida e intensa graças às células de memória, é a base das doses de reforço das vacinas.",
        recp("linf_b", "anticorpo", "vacina"),
        (MEM.format(n=131), TM)),
    "132": mc(
        "À noite, com o ar seco, os faróis iluminam bem a pista. Com **neblina**, a visibilidade cai.\n\nA pergunta: por quê?",
        "Neblina é ar cheio de **gotículas de água em suspensão**. Quando a luz do farol encontra essas gotículas, ela é **desviada em todas as direções** (espalhada). Parte da luz volta para os olhos do motorista, formando uma \"parede\" clara, e menos luz chega à pista e volta dela. É o mesmo efeito que faz o feixe de luz ficar visível num ambiente com poeira ou fumaça (**efeito Tyndall**). Resposta **A**.\n\nNa questão, \"dispersão\" está usada no sentido de **espalhamento**, não no da separação das cores num prisma.",
        {"B": "Polarização é a seleção da direção de vibração da luz; as gotículas não fazem isso de forma a reduzir a visibilidade.",
         "C": "Água condensada no farol pode atrapalhar um pouco, mas o problema da neblina está no **ar** entre o carro e a pista.",
         "D": "\"Solubilização das gotículas\" não tem sentido físico aqui: as gotículas já são água.",
         "E": "A potência do farol não muda com a neblina; o que muda é o caminho da luz."},
        "Partículas suspensas no ar (neblina, fumaça, poeira) **espalham a luz** em várias direções. Por isso se usa farol baixo na neblina: o alto devolve mais luz para o motorista.",
        [rec("tyndall", "correta"), rec("nevoeiro", "enunciado"), rec("ass132", "analise", "Plataforma Assaad"), rec("vw132", "B", "Vestibulando Web")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Espalhamento da luz por gotículas na neblina"),
         cl(QUI, "Água", "Sistemas em Solução Aquosa: Soluções verdadeiras, soluções coloidais e suspensões", "Neblina como dispersão coloidal (efeito Tyndall)")],
        "**Objetivo:** explicar a redução de visibilidade pelo espalhamento da luz.\n\n**O que facilita:** o contexto é cotidiano.\n\n**O que dificulta:** a palavra \"dispersão\" costuma ser associada ao prisma (separação de cores). Aqui ela significa espalhamento; vale esclarecer isso com a turma.",
        "Aponte uma lanterna para um copo de água com algumas gotas de leite: o feixe aparece. Compare com água pura. Depois explique por que se recomenda farol baixo e de neblina em dias de cerração.",
        "Acidentes em rodovias com neblina são frequentes no inverno. A legislação de trânsito orienta o uso de farol baixo e redução de velocidade nessas condições.",
        recp("tyndall", "nevoeiro"),
        (ASSP.format(p=86364), DES + "nessa-situacao-a-visibilidade-reduzida-deve-se-a/", "https://www.vestibulandoweb.com.br/questoes/questao-resolvida-do-enem-2026-por-que-a-neblina-reduz-a-visao-a-noite/")),
    "133": mc(
        "A **vanilina** (C₈H₈O₃) dá o cheiro da baunilha. A figura mostra a molécula com esferas e destaca três grupos ligados ao anel aromático:\n- **grupo 1:** carbono ligado a um O por ligação dupla e a um H (–CHO);\n- **grupo 2:** um O ligado ao anel e a um CH₃ (–O–CH₃);\n- **grupo 3:** um OH ligado diretamente ao anel.\n\nA pergunta: que funções orgânicas são os grupos 1, 2 e 3?",
        "- **Grupo 1, –CHO:** carbonila (C=O) na **ponta** da cadeia, com um H no carbono → **aldeído**. (Se o C=O estivesse entre dois carbonos, seria cetona.)\n- **Grupo 2, –O–CH₃:** um oxigênio **entre dois carbonos**, sem C=O → **éter**. (Éster teria C=O junto do O.)\n- **Grupo 3, –OH no anel:** hidroxila ligada **diretamente ao anel aromático** → **fenol**. (Se o OH estivesse num carbono comum, seria álcool.)\n\nResposta **A**.",
        {"B": "Cetona exige C=O entre dois carbonos; o grupo 1 tem H no carbono. Éster exige C=O vizinho ao O; o grupo 2 não tem. Enol é OH em carbono de ligação dupla fora de anel aromático.",
         "C": "Erra o grupo 1 (é aldeído, não cetona) e o grupo 2 (é éter, não éster). Acerta o fenol.",
         "D": "Acerta aldeído e éter, mas o OH está no anel aromático: é **fenol**, não álcool.",
         "E": "Não há nitrogênio na vanilina, então não pode haver amina."},
        "Três perguntas rápidas: C=O tem **H** do lado? (aldeído). O entre dois C **sem** C=O? (éter). OH **no anel**? (fenol).",
        [rec("baunilha", "enunciado"), rec("veratraldeido", "dica"), rec("ass133", "analise", "Plataforma Assaad"), rec("des133", "D", "Descomplica")],
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Aldeído, éter e fenol na vanilina"),
         cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos oxigenados", "Distinção entre aldeído e cetona, éter e éster, fenol e álcool")],
        "**Objetivo:** reconhecer funções orgânicas oxigenadas num modelo de bolas e varetas.\n\n**O que facilita:** os grupos estão destacados.\n\n**O que dificulta:** o modelo 3D, que exige contar ligações; e os pares parecidos (aldeído × cetona, éter × éster, fenol × álcool), que formam os distratores.",
        "Monte um quadro de pares parecidos com a estrutura de cada um e peça que os alunos classifiquem outras moléculas de aroma (eugenol do cravo, cinamaldeído da canela).",
        "Grande parte da vanilina usada em alimentos é sintética, por ser muito mais barata que a extraída da baunilha. Rótulos com \"aroma idêntico ao natural\" indicam esse tipo de produto.",
        recp("baunilha"),
        (ASSP.format(p=86365), DES + "os-grupos-funcionais-1-2-e-3-sao-respectivamente/")),
    "134": mc(
        "Um jardineiro não consegue alcançar umas flores com o jato da mangueira. Ele **tampa parte da saída com o polegar**, e o jato passa a ir **mais longe**.\n\nA pergunta: o que aumentou para o jato alcançar maior distância?",
        "A água que chega pela mangueira é praticamente a mesma a cada segundo. Ao tampar parte da saída, a **área** por onde ela sai **diminui**. Para passar quase a mesma quantidade de água por um buraco menor, ela precisa sair **mais rápido** (equação da continuidade: vazão = área × velocidade). Com **velocidade maior**, o jato vai mais longe, como uma bola lançada com mais força. Resposta **A**.",
        {"B": "A densidade da água não muda; continua sendo água.",
         "C": "O volume de água que sai não aumenta; se mudar algo, ele até diminui um pouco.",
         "D": "A massa de água lançada também não aumenta.",
         "E": "A vazão (volume por tempo) fica aproximadamente igual ou diminui um pouco; o que aumenta é a velocidade."},
        "**Vazão = área × velocidade.** Se a área diminui e a vazão se mantém, a velocidade aumenta.",
        [rec("venturi", "correta"), rec("ass134", "analise", "Plataforma Assaad"), rec("bv134", "E", "Blog do Vestibular")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "A hidrostática: aspectos históricos e variáveis relevantes", "Equação da continuidade: área menor, velocidade maior"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Alcance de um jato lançado com maior velocidade")],
        "**Objetivo:** aplicar a ideia da equação da continuidade a uma situação cotidiana.\n\n**O que facilita:** quase todo mundo já fez isso com uma mangueira.\n\n**O que dificulta:** confundir vazão com velocidade (alternativa E). Vale reforçar a diferença: vazão é volume por tempo; velocidade é distância por tempo.",
        "Experimento no pátio: meça o alcance do jato com a saída livre e parcialmente tampada; depois encha um balde nos dois casos e cronometre. Os alunos veem que o alcance aumenta, mas o balde não enche mais rápido.",
        "O mesmo princípio aparece em bicos de lava-jato, esguichos de bombeiros e no estreitamento de rios, onde a correnteza fica mais forte.",
        recp("venturi"),
        (ASS.format(n=134), "https://www.blogdovestibular.com/enem/enem-2026-cobra-farois-na-neblina-e-mangueira-de-jardim-em-questoes-de-fisica.html")),
    "135": mc(
        "A figura mostra uma **célula a combustível**: um cilindro de **H₂** à esquerda, um de **O₂** à direita, uma **membrana** no meio que deixa passar íons **H⁺**, elétrons passando por um fio que acende uma lâmpada e **água** saindo do lado do oxigênio.\n\nA pergunta: qual é a equação global do processo?",
        "Leia a figura em etapas:\n- **lado do H₂:** o hidrogênio perde elétrons: H₂ → 2 H⁺ + 2 e⁻. Os elétrons vão pelo fio (acendem a lâmpada) e os H⁺ atravessam a membrana;\n- **lado do O₂:** o oxigênio recebe os elétrons e se junta aos H⁺: O₂ + 4 H⁺ + 4 e⁻ → 2 H₂O.\n\nSomando as duas (com a primeira multiplicada por 2, para igualar os elétrons): **2 H₂ + O₂ → 2 H₂O**. Os íons e elétrons se cancelam. Resposta **E**.",
        {"A": "É a autoionização da água. Na célula, a água é **produto**, não reagente.",
         "B": "Não se formam íons O²⁻ livres; o oxigênio termina dentro da molécula de água. A equação também está desbalanceada.",
         "C": "Descreve a **eletrólise** da água (quebrar a água), o processo inverso: consome energia em vez de produzir.",
         "D": "Não há H₂ como produto; o hidrogênio é consumido. A equação não está balanceada em cargas."},
        "Na equação **global**, íons e elétrons intermediários se cancelam. Olhe só para o que **entra** (cilindros) e o que **sai** (água).",
        [rec("celula_comb", "correta"), rec("ass135", "analise", "Plataforma Assaad"), rec("tm_cn", "C", "Toda Matéria")],
        [cl(QUI, "Transformações Químicas e Energia", "Transformações químicas e energia elétrica", "Célula a combustível de hidrogênio"),
         cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Semirreações no ânodo e no cátodo e equação global")],
        "**Objetivo:** obter a equação global de uma célula a combustível a partir de um esquema.\n\n**O que facilita:** a figura mostra os reagentes (cilindros) e o produto (água saindo).\n\n**O que dificulta:** o desenho tem muitos H⁺ e e⁻, que podem levar o aluno a incluir íons na equação global (alternativas B e C).",
        "Compare célula a combustível e eletrólise da água: mesmas substâncias, sentidos opostos. Peça que os alunos escrevam as duas semirreações e somem, cancelando elétrons.",
        "Ônibus e carros movidos a hidrogênio usam células a combustível e emitem apenas vapor de água pelo escapamento. O desafio é produzir hidrogênio de forma limpa e barata.",
        recp("celula_comb"),
        (ASS.format(n=135), TM)),
    "136": mc(
        "Um tabuleiro é formado por **4 círculos de raio 10 cm** que se tocam, com centros nos vértices de um quadrado, mais a **região verde** entre eles. Joga-se um disco de raio **r**:\n- a jogada é **válida** se o **centro** do disco cair no tabuleiro;\n- o jogador **vence** se o disco cair **inteiro** dentro de um dos círculos.\n\nO criador quer a probabilidade de vitória **abaixo de 60%**, com r inteiro e π = 3. A pergunta: qual o **menor** r possível?",
        "**1. Área do tabuleiro** (onde o centro pode cair):\n- 4 círculos: 4 × 3 × 10² = **1.200 cm²**;\n- região verde: o quadrado formado pelos centros tem lado 20 cm (400 cm²); dentro dele há 4 quartos de círculo (= 1 círculo = 300 cm²). Verde = 400 − 300 = **100 cm²**;\n- total: **1.300 cm²**.\n\n**2. Área de vitória:** para o disco ficar inteiro dentro de um círculo, o centro dele tem de estar a no máximo **10 − r** do centro desse círculo. Área: 4 × 3 × (10 − r)² = 12(10 − r)².\n\n**3. Condição:** 12(10 − r)² ÷ 1.300 < 0,6 → (10 − r)² < 65 → 10 − r < 8,06... → **r > 1,93...**\n\nMenor inteiro: **r = 2**. Conferindo: com r = 1, (9)² = 81 > 65 (probabilidade ≈ 75%); com r = 2, 8² = 64 < 65 (≈ 59%). Resposta **A**.",
        {"B": "r = 4 cumpre a condição, mas não é o **menor** valor; r = 2 já dá probabilidade abaixo de 60%.",
         "C": "r = 5 também funciona, mas não é o mínimo. Pode sair de quem usa só a área dos 4 círculos (1.200) e erra a desigualdade.",
         "D": "r = 6 não é o mínimo; vem de contas com áreas trocadas.",
         "E": "r = 8 deixaria a chance de vitória muito baixa; não é o menor valor que atende à condição."},
        "Em probabilidade com áreas, pense **no centro do disco**: \"disco inteiro dentro do círculo\" equivale a \"centro dentro de um círculo menor, de raio 10 − r\".",
        [rec("prob_geom", "correta"), rec("mem136", "analise", "Memorize Vestibular"), rec("mtx136", "C", "MaTRIx"), rec("pol136", "dica", "Poliedro")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade geométrica com razão de áreas"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área de círculos e da região entre círculos tangentes"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação do 2º grau com raiz não exata")],
        "**Objetivo:** modelar uma probabilidade geométrica e resolver uma inequação.\n\n**O que facilita:** π = 3 simplifica as áreas.\n\n**O que dificulta:** três ideias não óbvias: incluir a região verde no espaço amostral, trocar \"disco inteiro no círculo\" por \"centro num círculo de raio 10 − r\" e lembrar que se pede o **mínimo** r. Como √65 não é exato, é preciso testar valores inteiros.",
        "Monte o jogo com papel e uma moeda: os alunos jogam várias vezes, contam as vitórias e comparam com a probabilidade calculada. Depois discutem como o tamanho da moeda muda as chances.",
        "Jogos de quermesse e de parques de diversão são planejados com esse tipo de cálculo, para que o jogador tenha a impressão de que é fácil ganhar, mas a casa ganhe na maioria das vezes.",
        recp("prob_geom"),
        (MEM.format(n=136), MTX.format(n=136), POL.format(n=136))),
    "137": mc(
        "Uma pessoa vai escolher entre dois carros elétricos:\n- **carro I:** 20 MJ para 48 km na cidade **ou** 32 km na estrada;\n- **carro II:** 25 MJ para 50 km na cidade **ou** 45 km na estrada.\n\nEla vai rodar **1.200 km na cidade** e **1.800 km na estrada** e quer o carro que **gaste menos energia** no total.",
        "Calcule cidade e estrada separadamente.\n\n**Carro I:**\n- cidade: 1.200 ÷ 48 = 25 \"pacotes\" de 20 MJ → 25 × 20 = **500 MJ**;\n- estrada: 1.800 ÷ 32 = 56,25 × 20 = **1.125 MJ**;\n- total: **1.625 MJ**.\n\n**Carro II:**\n- cidade: 1.200 ÷ 50 = 24 × 25 = **600 MJ**;\n- estrada: 1.800 ÷ 45 = 40 × 25 = **1.000 MJ**;\n- total: **1.600 MJ**.\n\nO carro II gasta menos: **1.600 MJ**. Resposta **E**.",
        {"A": "81,25 MJ soma \"pacotes\" (25 + 56,25) sem multiplicar pela energia de cada pacote, e ainda escolhe o carro errado.",
         "B": "600 MJ é só o gasto do carro **II** na cidade, atribuído ao carro I.",
         "C": "1.625 MJ é o consumo correto do carro I, mas ele gasta **mais** que o II.",
         "D": "64 MJ soma 24 + 40 pacotes do carro II sem multiplicar por 25 MJ."},
        "Em consumo com trechos diferentes, calcule **cada trecho separado** e some. Não dá para usar uma média simples dos rendimentos.",
        [rec("mem137", "analise", "Memorize Vestibular"), rec("ass137", "A", "Plataforma Assaad"), rec("mtx137", "C", "MaTRIx")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Consumo de energia por distância em dois tipos de trecho"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de totais com divisões não exatas")],
        "**Objetivo:** aplicar razões (energia por distância) em dois cenários e comparar totais.\n\n**O que facilita:** as divisões do carro II são exatas.\n\n**O que dificulta:** a divisão 1.800 ÷ 32 não é exata, e a diferença entre os carros é pequena (25 MJ). As alternativas A e D mostram valores intermediários (número de \"pacotes\") como se fossem a resposta.",
        "Peça que os alunos refaçam a escolha para quem roda mais na cidade (por exemplo, 2.500 km na cidade e 500 km na estrada). O carro escolhido muda? Discuta como o perfil de uso define a melhor compra.",
        "Fabricantes informam consumo de carros elétricos em kWh/100 km ou MJ/km, separados por cidade e estrada, em selos de eficiência energética como os do Inmetro.",
        [],
        (MEM.format(n=137), ASS.format(n=137), MTX.format(n=137))),
    "138": mc(
        "Dois trajetos ligam duas cidades:\n- **I:** 100 km, velocidade média de 50 km/h;\n- **II:** 120 km, velocidade média de 80 km/h.\n\nA pessoa escolhe o trajeto de **menor tempo**. Qual ela escolhe, e por quê?",
        "Tempo = distância ÷ velocidade.\n- **I:** 100 ÷ 50 = **2 h** = 120 min;\n- **II:** 120 ÷ 80 = **1,5 h** = **90 min**.\n\nO trajeto II é mais longo, mas é mais rápido. Resposta **E**.",
        {"A": "Menor comprimento não garante menor tempo; a velocidade também conta.",
         "B": "O trajeto I leva 2 horas (120 minutos), não 30 minutos.",
         "C": "Somar comprimento e velocidade não tem significado físico (as unidades são diferentes).",
         "D": "Subtrair comprimento e velocidade também não tem significado; a escolha está certa, mas a justificativa está errada."},
        "Em alternativas com \"escolha + justificativa\", confira **as duas partes**. A D escolhe o trajeto certo com um motivo sem sentido.",
        [rec("rapidez", "correta"), rec("ass138", "analise", "Plataforma Assaad"), rec("des138", "D", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Tempo de viagem a partir de distância e velocidade média"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Velocidade média")],
        "**Objetivo:** calcular tempos de viagem e justificar uma escolha.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** quase nada; as armadilhas estão nas justificativas sem sentido (somar ou subtrair grandezas de unidades diferentes).",
        "Use aplicativos de mapa: peça que os alunos comparem duas rotas reais entre dois bairros (distância e tempo) e calculem a velocidade média de cada uma.",
        "Aplicativos de navegação escolhem rotas pelo tempo estimado, não pela distância, usando dados de velocidade do trânsito em tempo real.",
        recp("rapidez"),
        (ASS.format(n=138), DES + "essa-pessoa-escolhera-o-trajeto/")),
    "139": mc(
        "Três sócios vão dividir o lucro de **R$ 21.000,00** em partes **proporcionais ao investimento e ao tempo** de cada um na sociedade:\n- sócio que investiu **R$ 5.000** e saiu depois de **6 meses**;\n- sócio que investiu **R$ 4.000** e ficou **18 meses**;\n- sócio que investiu **R$ 6.000** e ficou **18 meses**.\n\nA pergunta: quanto recebe o sócio que saiu?",
        "Proporcional ao investimento **e** ao tempo: o \"peso\" de cada sócio é **investimento × tempo**.\n- sócio que saiu: 5.000 × 6 = **30.000**;\n- sócio 2: 4.000 × 18 = **72.000**;\n- sócio 3: 6.000 × 18 = **108.000**;\n- soma: **210.000**.\n\nParte do sócio que saiu: 21.000 × 30.000 ÷ 210.000 = 21.000 × 1/7 = **R$ 3.000,00**. Resposta **C**.",
        {"A": "R$ 1.000,00 não corresponde à divisão proporcional correta.",
         "B": "R$ 2.333,33 aparece se o tempo for considerado de outra forma (por exemplo, dividindo o lucro por 9 partes).",
         "D": "R$ 3.620,70 não sai de uma conta coerente com os dados.",
         "E": "R$ 7.000,00 é dividir o lucro **igualmente** entre os três (21.000 ÷ 3), ignorando investimento e tempo."},
        "\"Proporcional a A **e** a B\" = proporcional ao **produto** A × B. Calcule o peso de cada um, some e divida.",
        [rec("prop_direta", "correta"), rec("ass139", "analise", "Plataforma Assaad"), rec("des139", "E", "Descomplica"), rec("mtx139", "dica", "MaTRIx")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Divisão proporcional a duas grandezas (regra de sociedade)")],
        "**Objetivo:** fazer uma divisão proporcional composta (capital × tempo).\n\n**O que facilita:** os números dão uma fração simples (1/7).\n\n**O que dificulta:** lembrar de multiplicar investimento por tempo. Quem usa só o investimento chega a 21.000 × 5/15 = R$ 7.000, que coincide com a divisão igualitária (alternativa E).\n\n**Observação:** as justificativas para A, B e D são reconstruções prováveis.",
        "Proponha uma variação: e se o sócio tivesse saído aos 12 meses? E se tivesse investido R$ 10.000? Os alunos percebem como cada grandeza pesa na divisão.",
        "Regras de divisão de lucros entre sócios aparecem em contratos sociais de empresas e cooperativas; entender proporcionalidade ajuda a ler esses acordos.",
        recp("prop_direta"),
        (ASSP.format(p=86371), DES + "a-parte-do-lucro-em-real-destinada-ao-socio-que-saiu-da-soci/", MTX.format(n=139))),
    "140": mc(
        "Uma loja vendeu, de janeiro a junho, estas quantidades de tablets: **44, 56, 44, 48, 62 e 52**.\n\nA pergunta: qual é a **mediana** dessas quantidades?",
        "**1. Coloque em ordem crescente:** 44, 44, 48, 52, 56, 62.\n\n**2. Número de dados:** 6 (par). A mediana é a **média dos dois valores do meio** (3º e 4º): 48 e 52.\n\n**3. Mediana:** (48 + 52) ÷ 2 = **50**. Resposta **C**.",
        {"A": "44 é a **moda** (o valor que mais se repete), não a mediana.",
         "B": "46 é a média dos dois valores do meio **sem ordenar** (março, 44, e abril, 48). É o erro de quem esquece de colocar os dados em ordem.",
         "D": "51 é aproximadamente a **média aritmética** (306 ÷ 6 = 51).",
         "E": "52 é só o 4º valor da lista ordenada; com quantidade par de dados, é preciso fazer a média do 3º e do 4º."},
        "Mediana: **primeiro ordene**. Com quantidade par de dados, faça a média dos **dois centrais**.",
        [rec("mediana", "correta"), rec("mem140", "analise", "Memorize Vestibular"), rec("mtx140", "D", "MaTRIx"), rec("pol140", "A", "Poliedro")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Mediana de quantidade par de dados")],
        "**Objetivo:** calcular a mediana de um conjunto com número par de dados.\n\n**O que facilita:** poucos dados, números simples.\n\n**O que dificulta:** esquecer de ordenar os dados. As alternativas incluem moda (A) e média (D), testando se o aluno diferencia as três medidas.",
        "Peça que os alunos calculem média, moda e mediana das idades ou alturas da turma e discutam qual medida representa melhor o grupo quando há um valor muito diferente dos outros.",
        "Em notícias sobre renda, a mediana costuma ser mais informativa que a média, porque poucas rendas muito altas \"puxam\" a média para cima.",
        recp("mediana"),
        (MEM.format(n=140), MTX.format(n=140), POL.format(n=140))),
}

salvar(PROVA, F)

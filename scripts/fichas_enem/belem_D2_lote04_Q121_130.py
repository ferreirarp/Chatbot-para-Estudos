#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém (COP 30), 2º dia (caderno 7, azul): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-2-questao-{n}"

for n in range(121, 131):
    novo(f"mem{n}", f"Resolução da questão {n} do ENEM 2025 Belém (caderno azul)", MEM.format(n=n), "comentario")
W = "https://pt.wikipedia.org/wiki/"
novo("sulfato_amonio", "Sulfato de amônio", W + "Sulfato_de_am%C3%B3nio", "wikipedia")
novo("fertilizante_n", "Fertilizante nitrogenado", W + "Fertilizante_nitrogenado", "wikipedia")
novo("led", "Diodo emissor de luz", W + "Diodo_emissor_de_luz", "wikipedia")
novo("leis_newton", "Leis de Newton", W + "Leis_de_Newton", "wikipedia")
novo("vacuo", "Vácuo", W + "V%C3%A1cuo", "wikipedia")
novo("gradiente_pressao", "Força de gradiente de pressão", W + "For%C3%A7a_de_gradiente_de_press%C3%A3o", "wikipedia")
novo("selecao_estab", "Seleção estabilizadora", W + "Sele%C3%A7%C3%A3o_estabilizadora", "wikipedia")
novo("rnat", "ARN transportador", W + "ARN_transportador", "wikipedia")
novo("anticodon", "Anticódon", W + "Antic%C3%B3don", "wikipedia")
novo("eluotropica", "Série eluotrópica", W + "S%C3%A9rie_eluotr%C3%B3pica", "wikipedia")
novo("solvatacao", "Solvatação", W + "Solvata%C3%A7%C3%A3o", "wikipedia")
novo("pineal", "Glândula pineal", W + "Gl%C3%A2ndula_pineal", "wikipedia")
novo("supraquiasmatico", "Núcleo supraquiasmático", W + "N%C3%BAcleo_supraquiasm%C3%A1tico", "wikipedia")
novo("oxido_zinco", "Óxido de zinco", W + "%C3%93xido_de_zinco", "wikipedia")
novo("interferencia", "Interferência", W + "Interfer%C3%AAncia", "wikipedia")
novo("rppn", "Reserva particular do patrimônio natural", W + "Reserva_particular_do_patrim%C3%B4nio_natural", "wikipedia")

F = {
    "121": mc(
        "O feijão precisa de solo com **pH entre 5,8 e 6,2** (levemente ácido), rico em nutrientes e com **pouco alumínio**. A lavoura do agricultor tem **solo alcalino** (pH alto). O quadro mostra cinco produtos:\n- I: Al₂(SO₄)₃, sulfato de alumínio;\n- II: (NH₄)₂SO₄, sulfato de amônio, fertilizante;\n- III: HNO₃, solução de ácido nítrico a 63,5%;\n- IV: CaCO₃, calcário (calagem);\n- V: NaNO₃, salitre do Chile.\n\nA pergunta: qual produto corrige o pH para o plantio do feijão?",
        "O solo é **alcalino**, então é preciso **baixar o pH** (acidificar) sem prejudicar a planta.\n\nO **sulfato de amônio** é um sal que **acidifica** o solo: o íon amônio (NH₄⁺) libera H⁺ no solo. De quebra, fornece **nitrogênio** e **enxofre**, que o feijão precisa. E pode ser aplicado direto no solo. Resposta **B**.",
        {"A": "O sulfato de alumínio também acidifica, mas adiciona **alumínio**, e o texto diz que o feijão precisa de **baixa** concentração de alumínio.",
         "C": "Ácido nítrico concentrado (63,5%) é corrosivo e perigoso; não é um produto para aplicar diretamente no solo. A tabela mesmo diz que ele serve para **produzir** fertilizantes.",
         "D": "O calcário (calagem) **aumenta** o pH: é usado em solos **ácidos**. Num solo alcalino, pioraria o problema.",
         "E": "O nitrato de sódio é um sal praticamente neutro: não corrige o pH, e ainda adiciona sódio ao solo."},
        "Primeiro decida a **direção** (subir ou baixar o pH). Depois elimine o que fere **outras condições do texto** (alumínio, segurança, \"aplicar diretamente\").",
        [rec("sulfato_amonio", "correta"), rec("fertilizante_n", "dica"), rec("mem121", "analise", "Memorize Vestibular")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Hidrólise do íon amônio e acidificação do solo"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Correção do pH do solo: calagem × sulfato de amônio")],
        "**Objetivo:** escolher um produto para corrigir o pH de um solo alcalino considerando caráter ácido-base de sais e restrições do enunciado.\n\n**O que facilita:** o calcário (D) é conhecido como corretivo, e quem lê \"alcalino\" percebe que ele piora o problema.\n\n**O que dificulta:** é preciso saber que o sulfato de amônio é um sal de caráter ácido; e há duas outras opções ácidas (A e C), que só são eliminadas por informações do texto (alumínio; aplicação direta).\n\n**Dados do INEP:** habilidade H10; dificílima.",
        "Teste com indicador (repolho-roxo ou papel indicador) soluções de sulfato de amônio, nitrato de sódio e calcário em água. Peça que os alunos expliquem os resultados pela origem de cada sal (ácido forte/fraco, base forte/fraca).",
        "No Brasil, a maior parte dos solos agrícolas é ácida e precisa de calagem; solos alcalinos são mais comuns em regiões semiáridas, onde o manejo do pH também é um desafio.",
        recp("sulfato_amonio", "fertilizante_n")),
    "122": mc(
        "O circuito tem quatro LEDs (1 a 4) em sequência na linha de cima e, depois de cada um, um **resistor de 1 kΩ** ligado à linha de baixo. Os LEDs têm **resistência desprezível** e **acendem com corrente de 25 mA ou mais**. O estudante usou uma bateria de **9 V** (situação A) e depois uma de **12 V** (situação B).\n\nA pergunta: quais LEDs acendem em cada situação?",
        "Como os LEDs não têm resistência, todos os pontos da linha de cima ficam com a **mesma tensão V**. Cada resistor está ligado entre V e a linha de baixo, então cada um tem corrente **i = V / 1 kΩ**.\n\nAgora veja quantos resistores \"puxam\" corrente por cada LED:\n- LED 4: só o último resistor → 1 × i;\n- LED 3: os dois últimos → 2 × i;\n- LED 2: três resistores → 3 × i;\n- LED 1: todos os quatro → 4 × i.\n\n**Situação A (9 V):** i = 9 mA → LEDs com 9, 18, 27 e 36 mA (4, 3, 2, 1). Acima de 25 mA: **1 e 2**.\n\n**Situação B (12 V):** i = 12 mA → 12, 24, 36 e 48 mA. Acima de 25 mA: **1 e 2** (o LED 3 fica em 24 mA, logo abaixo do limiar).\n\nResposta **A**.",
        {"B": "Inverte a lógica: os LEDs 3 e 4, mais perto do fim, são os que têm **menos** corrente.",
         "C": "Para todos acenderem, o LED 4 (corrente de um só resistor) precisaria de 25 mA, o que exigiria 25 V.",
         "D": "Com 12 V, o LED 3 recebe 24 mA, **logo abaixo** de 25 mA; ele não acende. É a armadilha da questão.",
         "E": "Aumentar a tensão não pode apagar um LED que estava aceso; a corrente em todos aumenta."},
        "Em circuitos com ramificações, siga a corrente: cada ramo \"devolve\" sua parte, e o trecho perto da bateria carrega a **soma** de todas.",
        [rec("led", "correta"), rec("mem122", "analise", "Memorize Vestibular")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Resistores em paralelo e soma de correntes em LEDs em série"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Corrente em cada resistor: i = V/R")],
        "**Objetivo:** analisar um circuito com ramos em paralelo e identificar a corrente em cada trecho.\n\n**O que facilita:** os números dão contas exatas (9 e 12 mA por resistor).\n\n**O que dificulta:** o desenho não é o padrão \"série ou paralelo\" dos livros; é preciso perceber que a corrente em cada LED é a soma das correntes dos resistores à frente dele. O valor de 24 mA no LED 3 (situação B) foi escolhido para pegar quem arredonda ou não confere o limiar (alternativa D).\n\n**Dados do INEP:** habilidade H5; dificílima.",
        "Monte o circuito com LEDs comuns e resistores em uma placa de ensaio (protoboard), com pilhas de tensões diferentes, e peça que os alunos prevejam quais LEDs acendem antes de ligar. Discuta por que LEDs reais têm uma tensão mínima de funcionamento, simplificada na questão.",
        "Indicadores de carga de bateria (as \"barrinhas\" de LEDs em carregadores portáteis e ferramentas) usam a mesma ideia: quanto maior a tensão, mais LEDs acendem.",
        recp("led")),
    "123": mc(
        "O **Hyperloop** é uma cápsula que levita magneticamente dentro de um tubo com pressão reduzida. O ar é retirado do túnel, e a **diferença de pressão entre a parte de trás e a da frente** da cápsula a coloca em movimento.\n\nA pergunta: que outro movimento é explicado pelo mesmo princípio?",
        "O princípio é: **um fluido em região de pressão maior empurra em direção à região de pressão menor**. A cápsula é empurrada por trás (pressão maior) para a frente (pressão menor).\n\nNo **canudo**, quando você suga, diminui a pressão dentro da boca e do canudo. A **pressão atmosférica**, maior, empurra o líquido do copo para cima. É a mesma ideia: diferença de pressão produzindo movimento. Resposta **B**.",
        {"A": "O foguete sobe por **ação e reação** (3ª lei de Newton): ele empurra os gases para baixo e os gases o empurram para cima.",
         "C": "Um elétron entre as placas de um capacitor se move por causa do **campo elétrico**, não de diferença de pressão.",
         "D": "No acelerador de partículas, o próton ganha velocidade por **forças elétricas e magnéticas**.",
         "E": "O submarino emerge porque, tirando água dos tanques, seu peso fica menor que o **empuxo**. É flutuação, não um fluxo provocado por diferença de pressão entre a frente e a traseira."},
        "Identifique **a causa da força** em cada situação: pressão, ação e reação, campo elétrico/magnético ou empuxo. Só uma bate com a do texto.",
        [rec("vacuo", "correta"), rec("gradiente_pressao", "dica"), rec("leis_newton", "A"), rec("mem123", "analise", "Memorize Vestibular")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "A hidrostática: aspectos históricos e variáveis relevantes", "Diferença de pressão como causa de movimento (canudo, Hyperloop)"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Leis de Newton", "Comparação de causas de movimento: pressão, ação e reação, empuxo")],
        "**Objetivo:** reconhecer o mesmo princípio físico (diferença de pressão) em situações diferentes.\n\n**O que facilita:** o texto diz claramente que o movimento vem da diferença de pressão.\n\n**O que dificulta:** o foguete (A) é a associação mais comum com \"veículo rápido\", e o submarino (E) também envolve retirar fluido; só a leitura atenta separa os princípios.\n\n**Dados do INEP:** habilidade H2; difícil.",
        "Experimento: coloque um canudo num copo, tampe a outra ponta com o dedo e tire o canudo; depois tente beber com um canudo furado. Discuta por que no espaço (sem ar) não seria possível beber com canudo.",
        "Projetos de Hyperloop foram anunciados em vários países, mas até agora não saíram da fase de testes; é um bom exemplo para discutir a diferença entre uma ideia promissora e uma tecnologia em uso.",
        recp("vacuo", "gradiente_pressao")),
    "124": mc(
        "O texto descreve um tipo de seleção natural que **elimina os fenótipos extremos** e **preserva os intermediários**, num caso de herança que ele chama de **dominância completa**.\n\nA pergunta: qual é o efeito dessa seleção na população?",
        "A seleção descrita é a **seleção estabilizadora**: o ambiente favorece o \"meio-termo\". Pensando num gene com dois alelos, os extremos correspondem aos **homozigotos** (AA e aa) e o intermediário ao **heterozigoto** (Aa). Se os extremos são eliminados e o intermediário é preservado, a população passa a ter **predominância de heterozigotos**. Resposta **C**.",
        {"A": "Os fenótipos recessivos (aa) são um dos extremos; a seleção estabilizadora os **reduz**.",
         "B": "Seleção natural não é aleatória: o ambiente favorece fenótipos específicos.",
         "D": "Homozigotos dominantes (AA) são o outro extremo; também são reduzidos.",
         "E": "Homozigotos recessivos são eliminados, não aumentam."},
        "Seleção **estabilizadora** = favorece o **meio**; **direcional** = favorece um extremo; **disruptiva** = favorece os dois extremos.",
        [rec("selecao_estab", "correta"), rec("selecao_natural", "dica"), rec("mem124", "analise", "Memorize Vestibular")],
        [cl(BIO, "Origem e evolução da vida", "Teoria sintética da evolução", "Seleção estabilizadora e manutenção de fenótipos intermediários"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Fundamentos genéticos da evolução", "Frequência de genótipos homozigotos e heterozigotos sob seleção")],
        "**Objetivo:** prever o efeito da seleção estabilizadora sobre as frequências genotípicas.\n\n**O que facilita:** a descrição \"reduz os extremos, preserva os intermediários\" define a seleção estabilizadora.\n\n**O que dificulta:** o enunciado tem uma inconsistência conceitual: com **dominância completa**, o heterozigoto (Aa) tem o **mesmo fenótipo** do homozigoto dominante (AA), então não existe fenótipo intermediário para um único gene. O raciocínio esperado só funciona se o \"intermediário\" for associado ao heterozigoto, como na dominância incompleta. Vale comentar isso com a turma; o gabarito oficial é C.\n\n**Dados do INEP:** habilidade H16; difícil.",
        "Desenhe três curvas de distribuição (antes e depois) para os três tipos de seleção e peça exemplos: peso de bebês ao nascer (estabilizadora), resistência a antibióticos (direcional), bicos de aves com dois tipos de semente (disruptiva).",
        "O peso ao nascer em humanos é um exemplo clássico de seleção estabilizadora: bebês muito pequenos ou muito grandes tinham, historicamente, menor sobrevivência.",
        recp("selecao_estab", "selecao_natural")),
    "125": mc(
        "Na produção de **insulina recombinante**, uma bactéria recebe o gene da insulina e fabrica a proteína. O texto imagina um erro: um **RNAt que deveria carregar serina** passa a carregar **valina**.\n\nA pergunta: o que acontece na insulina produzida?",
        "O ribossomo \"lê\" o RNAm e confere só o **anticódon** do RNAt com o **códon** do RNAm; ele **não confere** qual aminoácido está preso ao RNAt.\n\n- Nos **códons de serina**, entra o RNAt com anticódon de serina, que agora está carregando **valina** → entra valina.\n- Nos **códons de valina**, os RNAt normais de valina continuam funcionando → entra valina.\n\nResultado: **valina nos códons de serina e nos de valina**. Resposta **D**.",
        {"A": "A serina não entra nesse RNAt alterado, e o RNAt só pareia com os códons complementares ao seu anticódon, não com \"qualquer\" códon.",
         "B": "O pareamento depende do anticódon; o RNAt alterado não é lido em resposta a \"qualquer\" códon.",
         "C": "Esquece que os códons de valina continuam recebendo valina pelos RNAt normais; a valina entra nos dois tipos de códon.",
         "E": "A serina deixa de ser colocada nesse RNAt; ela não entraria nos códons de valina de jeito nenhum."},
        "O ribossomo é \"cego\" para o aminoácido: ele só lê o **par códon-anticódon**. Quem garante o aminoácido certo é a etapa em que ele é preso ao RNAt.",
        [rec("rnat", "correta"), rec("anticodon", "dica"), rec("mem125", "analise", "Memorize Vestibular")],
        [cl(BIO, "Moléculas, células e tecidos", "Síntese proteica", "Pareamento códon-anticódon e aminoácido ligado ao RNAt"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Produção de insulina recombinante")],
        "**Objetivo:** entender o papel do RNAt e do anticódon na tradução.\n\n**O que facilita:** o erro é descrito com precisão (RNAt de serina com valina).\n\n**O que dificulta:** é preciso perceber dois efeitos ao mesmo tempo: valina entrando no lugar da serina **e** os códons de valina continuando normais. A alternativa C, que só considera o primeiro efeito, atrai muitos alunos.\n\n**Dados do INEP:** habilidade H11; dificílima.",
        "Faça uma dramatização: alunos como RNAt com um cartão de anticódon na frente e um aminoácido nas costas; o \"ribossomo\" só olha a frente. Troque o aminoácido de um RNAt e veja o resultado na \"proteína\".",
        "A insulina humana é produzida por bactérias e leveduras geneticamente modificadas desde a década de 1980; o controle de qualidade verifica a sequência da proteína justamente para detectar erros como esse.",
        recp("rnat", "anticodon")),
    "126": mc(
        "Na extração por solventes em sequência, usa-se a **ordem eluotrópica**: dos solventes **menos polares** para os **mais polares**. Os solventes usados são: **água, clorofórmio, etanol, n-hexano e metanol** (estruturas na figura).\n\nA pergunta: qual é a sequência correta?",
        "Ordene pela polaridade:\n- **n-hexano**: só C e H, cadeia longa → **apolar** (o primeiro);\n- **clorofórmio (CHCl₃)**: tem ligações C–Cl polares, mas sem O–H → pouco polar;\n- **etanol**: tem O–H, mas a parte de carbono (2 C) reduz a polaridade;\n- **metanol**: O–H com só 1 carbono → mais polar que o etanol;\n- **água**: a mais polar.\n\nSequência: **n-hexano, clorofórmio, etanol, metanol e água**. Resposta **D**.",
        {"A": "Está na ordem **decrescente** de polaridade (e ainda troca hexano e clorofórmio no fim).",
         "B": "Começa pelos álcoois e termina no hexano: ordem embaralhada e invertida.",
         "C": "Coloca o clorofórmio antes do n-hexano e o metanol antes do etanol; as duas trocas estão erradas.",
         "E": "Põe o clorofórmio por último, como se fosse mais polar que a água."},
        "Polaridade em orgânicos: **O–H** aumenta; **cadeia de carbono maior** diminui. Entre álcoois, o de **menos carbonos** é o mais polar.",
        [rec("eluotropica", "correta"), rec("solvatacao", "dica"), rec("mem126", "analise", "Memorize Vestibular")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Ordem de polaridade de solventes: hexano < clorofórmio < etanol < metanol < água"),
         cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Extração sequencial por solventes")],
        "**Objetivo:** ordenar solventes por polaridade a partir das estruturas.\n\n**O que facilita:** os extremos (hexano apolar, água muito polar) são conhecidos.\n\n**O que dificulta:** decidir o lugar do clorofórmio e a ordem entre etanol e metanol, que exigem raciocinar sobre a estrutura.\n\n**Dados do INEP:** habilidade H8; difícil.",
        "Pingue gotas de óleo, álcool e água num papel e compare; depois faça uma cromatografia em papel com tinta de canetinha usando água e álcool como solventes, para mostrar como a polaridade do solvente muda a separação.",
        "A extração sequencial com solventes de polaridade crescente é usada para estudar plantas medicinais: cada solvente retira um grupo diferente de substâncias, que depois são testadas.",
        recp("eluotropica", "solvatacao")),
    "127": mc(
        "O esquema mostra duas vias que saem da **retina** pelo **nervo óptico**:\n- **retina → nervo óptico → tálamo → córtex visual**: forma a imagem (enxergar);\n- **retina → nervo óptico → hipotálamo → glândula pineal**: não forma imagem, mas controla a **melatonina** (a luz **inibe** a secreção).\n\nDois pacientes com perda visual tiveram a retina iluminada. No **paciente 1**, a melatonina **foi inibida**; no **paciente 2**, **não foi**.\n\nA pergunta: onde está o problema de cada um?",
        "**Paciente 1:** a luz inibiu a melatonina, então o caminho **retina → nervo óptico → hipotálamo → pineal** funciona. Se ele não enxerga, o problema está na parte **exclusiva** da via da visão: **tálamo ou córtex visual**.\n\n**Paciente 2:** a luz não inibiu a melatonina **e** ele não enxerga. As duas vias falharam, então o problema está na parte **comum** às duas: **retina ou nervo óptico**.\n\nA única alternativa que combina \"tálamo ou córtex\" para o 1 com \"retina ou nervo\" para o 2 é **córtex visual e retina**. Resposta **B**.",
        {"A": "Com problema na retina, o paciente 1 não teria a melatonina inibida, e ela foi.",
         "C": "Com problema no nervo óptico, o paciente 1 também não teria a melatonina inibida.",
         "D": "Para o paciente 2, um problema no córtex visual deixaria a via da melatonina intacta, e a inibição teria acontecido.",
         "E": "Hipotálamo e pineal não participam da formação da imagem; um problema neles não explicaria a perda visual do paciente 1."},
        "Em esquemas com vias que se separam, pergunte: o problema está **antes** da bifurcação (afeta tudo) ou **depois** (afeta só um ramo)?",
        [rec("pineal", "correta"), rec("supraquiasmatico", "dica"), rec("mem127", "analise", "Memorize Vestibular")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Vias visuais: formação da imagem e controle da melatonina"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Luz, melatonina e ritmo circadiano")],
        "**Objetivo:** usar um esquema de vias neurais para localizar lesões a partir de resultados de um teste.\n\n**O que facilita:** o esquema é simples e o texto explica as duas vias.\n\n**O que dificulta:** é um raciocínio lógico em duas etapas, com conclusões do tipo \"o problema está em X **ou** Y\"; é preciso conferir alternativa por alternativa.\n\n**Dados do INEP:** habilidade H17; difícil.",
        "Proponha o mesmo raciocínio com um circuito de luzes de Natal com bifurcação: se só um ramo apaga, onde está o defeito? Depois volte ao esquema da visão.",
        "A luz de telas à noite pode atrasar a liberação de melatonina e prejudicar o sono; por isso se recomenda reduzir o uso de celular antes de dormir.",
        recp("pineal", "supraquiasmatico", "sono")),
    "128": mc(
        "Procura-se um óxido para **inibir fungos** em tintas e pomadas antissépticas, que **não altere o pH da água**. O quadro dá, para cada óxido, o comportamento na água e a toxicidade:\n- PbO: não reage; **tóxico**;\n- Cr₂O₃: não reage; **tóxico**;\n- ZnO: não reage; não tóxico;\n- P₄O₁₀: **reage como ácido**; não tóxico;\n- MgO: **reage como base**; não tóxico.\n\nA pergunta: qual óxido é adequado?",
        "Duas condições:\n- **não alterar o pH** → o óxido **não pode reagir** com a água (elimina P₄O₁₀ e MgO);\n- **ser usado em pomadas** → **não pode ser tóxico** (elimina PbO e Cr₂O₃).\n\nSó o **ZnO** atende às duas. O óxido de zinco é, de fato, usado em pomadas para assaduras. Resposta **C**.",
        {"A": "Não altera o pH, mas o chumbo é **tóxico**; não pode ir em pomada.",
         "B": "Também não reage com a água, mas é classificado como **tóxico** no quadro.",
         "D": "P₄O₁₀ é um óxido **ácido**: reage com a água formando ácido fosfórico e baixa o pH.",
         "E": "MgO é um óxido **básico**: reage com a água formando Mg(OH)₂ e aumenta o pH."},
        "Use a tabela como um **filtro**: aplique uma condição de cada vez e risque o que não passa.",
        [rec("oxido_zinco", "correta"), rec("mem128", "analise", "Memorize Vestibular")],
        [cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Óxidos ácidos, básicos e que não reagem com água"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Óxido de zinco em pomadas e tintas")],
        "**Objetivo:** selecionar um material a partir de critérios dados numa tabela.\n\n**O que facilita:** a tabela já informa o comportamento e a toxicidade de cada óxido.\n\n**O que dificulta:** pouco; é preciso traduzir \"manter o pH inalterado\" em \"não reagir com a água\".\n\n**Dados do INEP:** habilidade H7; dificuldade mediana.",
        "Mostre a classificação dos óxidos (ácidos, básicos, neutros, anfóteros) com exemplos do cotidiano: cal virgem (CaO), gás carbônico, óxido de zinco das pomadas. Peça que os alunos montem a sua própria tabela-filtro.",
        "Tintas antigas com pigmentos de chumbo foram proibidas em muitos países por causa da intoxicação, principalmente de crianças; o óxido de zinco é uma das alternativas usadas.",
        recp("oxido_zinco")),
    "129": mc(
        "Uma reportagem diz que os **motores dos carros elétricos** geram ondas eletromagnéticas com o **mesmo comprimento de onda** dos sinais de **rádio AM**. Um especialista explica: os dois sinais \"**colidem** um com o outro e se **cancelam**\".\n\nA pergunta: que fenômeno ondulatório é esse?",
        "Quando duas ondas se encontram no mesmo lugar, elas se **somam**. Dependendo da fase, podem se reforçar (**interferência construtiva**) ou se anular (**interferência destrutiva**). O \"cancelamento\" do sinal de rádio pelo ruído do motor é **interferência**. Resposta **E**.",
        {"A": "Difração é a onda contornando obstáculos ou passando por fendas; não envolve duas ondas se cancelando.",
         "B": "Reflexão é a onda voltando ao bater numa superfície.",
         "C": "Refração é a mudança de direção e velocidade ao passar de um meio para outro.",
         "D": "Ressonância é um corpo vibrando com amplitude máxima quando recebe energia na sua frequência natural; aqui ocorre o contrário, um sinal anulando o outro."},
        "\"Duas ondas se encontram e se **somam** ou se **cancelam**\" = **interferência**.",
        [rec("interferencia", "correta"), rec("mem129", "analise", "Memorize Vestibular")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Interferência destrutiva entre ondas de mesmo comprimento de onda")],
        "**Objetivo:** identificar a interferência a partir da descrição de um fenômeno cotidiano.\n\n**O que facilita:** a palavra \"cancelam\" é a pista direta.\n\n**O que dificulta:** ressonância (D) costuma atrair quem associa \"mesma frequência\" a ressonância.\n\n**Dados do INEP:** habilidade H1; fácil.",
        "Mostre fones com cancelamento de ruído: eles produzem uma onda \"invertida\" que interfere destrutivamente com o ruído. Se possível, use dois alto-falantes tocando o mesmo tom e caminhe entre eles para perceber pontos de som forte e fraco.",
        "Montadoras chegaram a retirar o rádio AM de carros elétricos por causa dessa interferência; no Brasil, muitas emissoras AM migraram para a faixa FM nos últimos anos.",
        recp("interferencia")),
    "130": mc(
        "Em **Bonito (MS)**, destino de ecoturismo, muitos passeios ficam dentro de fazendas. Os donos criaram **Reservas Particulares do Patrimônio Natural (RPPNs)**, onde estão **recuperando matas ciliares** e instalando **ninhos artificiais para araras nativas**.\n\nA pergunta: por que as RPPNs foram criadas?",
        "A RPPN é uma área **privada** que o dono transforma, por vontade própria e de forma perpétua, em **unidade de conservação**. Nela é permitido pesquisa, educação ambiental e **turismo**. Em Bonito, isso une **conservação** (matas ciliares, araras) e **renda** (ecoturismo): é a ideia de **desenvolvimento sustentável**. Resposta **C**.",
        {"A": "O ecoturismo é justamente a fonte de renda; as RPPNs permitem a visitação.",
         "B": "As medidas descritas protegem as espécies nativas; não as reduzem.",
         "D": "Introduzir espécies exóticas prejudica a fauna e a flora nativas; o texto fala de araras **nativas**.",
         "E": "Áreas de conservação não são destinadas à extração de madeira; e o texto fala em **recompor** matas."},
        "Conservação + atividade econômica que não destrói o ambiente = **desenvolvimento sustentável**.",
        [rec("rppn", "correta"), rec("snuc", "dica"), rec("des_sust", "C"), rec("mem130", "analise", "Memorize Vestibular")],
        [cl(BIO, "Ecologia e ciências ambientais", "Noções de legislação ambiental: água, florestas, unidades de conservação; biodiversidade", "RPPN: unidade de conservação privada e ecoturismo"),
         cl(BIO, "Qualidade de vida das populações humanas", "Aspectos biológicos do desenvolvimento sustentável", "Ecoturismo e conservação em Bonito (MS)")],
        "**Objetivo:** reconhecer a relação entre unidades de conservação privadas e desenvolvimento sustentável.\n\n**O que facilita:** os distratores contrariam diretamente o texto.\n\n**O que dificulta:** quase nada; é uma das questões mais acessíveis da prova.\n\n**Dados do INEP:** habilidade H4; fácil.",
        "Peça que os alunos pesquisem se há RPPNs ou outras unidades de conservação no seu município e que tipo de uso é permitido em cada categoria do SNUC.",
        "As RPPNs são numerosas no Brasil; a Wikipédia registra mais de mil delas no cadastro nacional de unidades de conservação. Elas ajudam a formar corredores ecológicos entre áreas públicas protegidas.",
        recp("rppn", "snuc", "des_sust")),
}

salvar(PROVA, F)

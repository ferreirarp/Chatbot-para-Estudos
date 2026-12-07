#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 131 a 140."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"
NUM, GEO, EST, ALG, AG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                          "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos",
                          "Conhecimentos algébricos/geométricos")
ASS = "https://plataformaassaad.com.br/?p={p}"
AGQ = "https://projetoagathaedu.com.br/questoes-enem/resolucao-quimica/por-ano/2022-2.php"
A140 = "https://plataformaassaad.com.br/questao-140-caderno-azul-do-enem-2022-ppl-dia-2/"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão (questão -> id do post)
PID = {131: 20106, 132: 20097, 133: 20098, 134: 20105, 135: 20104, 136: 20103, 137: 20099, 138: 20100, 139: 20101}
for n, p in PID.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2022 PPL, dia 2: resolução comentada (Plataforma Assaad)", ASS.format(p=p), "comentario")
novo("ass140", "Questão 140 do ENEM 2022 PPL, dia 2: resolução comentada (Plataforma Assaad)", A140, "comentario")
novo("agq22", "Química no ENEM PPL 2022: questões resolvidas (Projeto Agatha Edu)", AGQ, "comentario")
novo("ag_bio22", "Biologia no ENEM PPL 2022: questões resolvidas (Projeto Agatha Edu)", "https://www.projetoagathaedu.com.br/questoes-enem/resolucao-biologia/por-ano/2022-2.php", "comentario")
novo("ag_eletrost", "Eletrostática: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/eletricidade/eletrostatica.php", "comentario")
novo("ag_desconto", "Desconto: questões do ENEM (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/matematica-3/matematica-financeira/desconto.php", "comentario")
novo("desc10_140", "Questão do ENEM 2010 sobre classificação no quadro de medalhas (Descomplica)", "https://descomplica.com.br/gabarito-enem/questoes/2010/segundo-dia/classificacao-de-um-pais-no-quadro-de-medalhas-nos-jogos-olimpicos-depende-numero-de-medalhas/", "comentario")
novo("tm_enem_mat", "Exercícios de Matemática do ENEM (Toda Matéria, inclui a questão da balança)", "https://www.todamateria.com.br/exercicios-enem/matematica/?page=133", "comentario")
# leitura de apoio
novo("esa_fireball", "Fireball over Russia (Agência Espacial Europeia, em inglês)", "https://neo.ssa.esa.int/-/fireball-over-russia", "artigo")
novo("megacurioso_met", "Explosão de meteorito na Rússia foi equivalente a 30 bombas de Hiroshima (Mega Curioso)", "https://www.megacurioso.com.br/astronomia/35664-explosao-de-meteorito-na-russia-foi-equivalente-a-30-bombas-de-hiroshima-.htm", "artigo")
novo("fapesp_jucara", "O futuro incerto do palmito-juçara (Agência FAPESP)", "https://agencia.fapesp.br/o-futuro-incerto-do-palmito-jucara/25258", "artigo")
novo("cnn_mamute", "Cientistas avançam no plano de ressuscitar espécie de mamute extinta (CNN Brasil)", "https://www.cnnbrasil.com.br/tecnologia/cientistas-avancam-no-plano-de-ressuscitar-especie-de-mamute-extinta/", "artigo")


def fontes(n, *extra):
    return ((ASS.format(p=PID[n]) if n in PID else A140),) + extra


F = {
    "131": mc(
        "Em 2013, um meteorito entrou na atmosfera sobre a Rússia a cerca de **19 km/s** e liberou energia equivalente a **500 quilotoneladas de TNT** (cerca de 30 bombas de Hiroshima).\n\nA pergunta: de onde vem, principalmente, essa energia?",
        "Um corpo de muitas toneladas a 19 km por **segundo** (quase 70.000 km/h) tem uma **energia cinética** enorme, pois ela cresce com o **quadrado da velocidade** (Ec = m·v²/2). Ao entrar na atmosfera, o atrito e a compressão do ar freiam o meteorito, e essa energia cinética vira **calor, luz e onda de choque**: é a \"explosão\" no céu. Resposta **C**.",
        {"A": "Meteoritos são feitos de rocha e metal; não carregam combustível. O brilho vem do aquecimento pelo atrito com o ar.",
         "B": "Reações nucleares de fusão, como as do Sol, exigem temperaturas e pressões que não existem num meteorito.",
         "D": "Não há fissão nuclear num meteorito; a comparação com bombas atômicas é só de quantidade de energia.",
         "E": "\"500 quilotoneladas de TNT\" é uma **unidade de comparação** de energia, não quer dizer que havia TNT no meteorito."},
        "Quando o texto destaca uma **velocidade enorme**, pense em **energia cinética** (Ec = mv²/2). \"Equivalente a TNT\" é só uma forma de medir energia.",
        [rec("ass131", "correta", "Plataforma Assaad"), rec("esa_fireball", "enunciado"), rec("megacurioso_met", "E")],
        [cl(FIS, "Energia, trabalho e potência", "Conceito de energia potencial e de energia cinética", "Energia cinética de um meteorito convertida em calor e luz"),
         cl(FIS, "Energia, trabalho e potência", "Conservação de energia mecânica e dissipação de energia", "Dissipação de energia na entrada na atmosfera")],
        "**Objetivo:** identificar a origem da energia liberada por um meteorito.\n\n**O que facilita:** o texto dá a velocidade, pista para a energia cinética.\n\n**O que dificulta:** as comparações com TNT e bomba atômica levam a E e D.\n\n**Dados do INEP:** H20 (caracterizar causas ou efeitos dos movimentos de partículas, substâncias, objetos ou corpos celestes); dificuldade mediana.",
        "Peça que os alunos estimem a massa do meteorito a partir da energia: 500 kt ≈ 2 × 10¹⁵ J e v = 19.000 m/s. (Dá cerca de 10⁷ kg, ou 10 mil toneladas.) Compare com a massa de um prédio.",
        "O evento de Cheliábinsk feriu cerca de mil pessoas, principalmente por vidros quebrados pela onda de choque. Agências espaciais mantêm programas de monitoramento de asteroides próximos da Terra.",
        recp("esa_fireball", "megacurioso_met"),
        fontes(131)),
    "132": mc(
        "Dois experimentos com volumes iguais de **mel, água, óleo e álcool**:\n1. agitando com colher → o sistema fica com **duas fases**;\n2. colocando devagar, sem agitar → o sistema fica com **quatro fases** (dependendo da ordem).\n\nA pergunta: que propriedades explicam os resultados 1 e 2?",
        "**Experimento 1:** com agitação, o que se dissolve se mistura. Mel, água e álcool são **solúveis** entre si (formam uma fase só); o óleo é apolar e **não se dissolve** neles (segunda fase). Propriedade: **solubilidade**.\n\n**Experimento 2:** sem agitar, os líquidos ficam em camadas por ordem de **densidade** (o mel, mais denso, no fundo; o óleo e o álcool, menos densos, em cima), e não dá tempo de se misturarem. Propriedade: **densidade**.\n\nResposta **A**.",
        {"B": "Densidade explica o 2, mas o 1 (duas fases após agitar) é questão de dissolver ou não, ou seja, de solubilidade.",
         "C": "A viscosidade (resistência a escoar) não explica a separação em fases; e o 2 depende da densidade.",
         "D": "Miscibilidade explicaria o 1, mas a viscosidade não explica as camadas do 2.",
         "E": "Solubilidade e miscibilidade são praticamente a mesma ideia e não explicam a ordem das camadas do 2, que é dada pela densidade."},
        "Agitou e misturou → **solubilidade**. Ficou em camadas empilhadas → **densidade**.",
        [rec("ass132", "correta", "Plataforma Assaad"), rec("agq22", "analise", "Projeto Agatha Edu")],
        [cl(QUI, "Água", "Solubilidade", "Mel, água e álcool miscíveis; óleo imiscível"),
         cl(QUI, "Materiais, suas propriedades e usos", "Propriedades de materiais", "Densidade e ordem das camadas de líquidos")],
        "**Objetivo:** distinguir solubilidade e densidade a partir de experimentos.\n\n**O que facilita:** os dois experimentos isolam uma propriedade cada.\n\n**O que dificulta:** o mel é muito viscoso, o que atrai alternativas com viscosidade.\n\n**Dados do INEP:** H18 (relacionar propriedades físicas, químicas ou biológicas de produtos, sistemas ou procedimentos tecnológicos às finalidades a que se destinam); fácil.",
        "Faça a \"torre de líquidos\" com mel, detergente, água com corante, óleo e álcool, adicionando devagar com uma colher encostada no copo. Depois mexa e observe quantas fases sobram.",
        "A separação por densidade é usada em estações de tratamento (caixas separadoras de água e óleo) e em postos de combustível, para reter óleo antes que vá para o esgoto.",
        recp("agq22"),
        fontes(132, AGQ)),
    "133": mc(
        "Pesquisadores procuram, em mamutes congelados na Sibéria, **células somáticas com núcleo viável**, para colocar esse núcleo em **zigotos de elefante sem núcleo**. O texto chama o método de **clonagem embrionária**.\n\nA pergunta: por que se chama assim?",
        "É uma **transferência nuclear**: o núcleo (com todo o DNA cromossômico) vem do mamute; o zigoto de elefante fornece só o citoplasma. O embrião formado terá os **mesmos cromossomos do mamute doador**, ou seja, será um **clone** dele. Por isso é clonagem: gera embriões **cromossomicamente idênticos ao parental**. Resposta **D**.",
        {"A": "Híbrido seria a mistura de genes de duas espécies por cruzamento; aqui o DNA nuclear é todo do mamute.",
         "B": "A técnica usa procedimentos de laboratório, mas \"depender de reprodução assistida\" não é o que define a clonagem.",
         "C": "Não se forma espécie nova: a ideia é recriar o próprio mamute.",
         "E": "Transferência de genes entre espécies é **transgenia**; aqui se transfere o núcleo inteiro, não genes isolados."},
        "Clonagem = cópia do **DNA nuclear** de um indivíduo. Transgênico = recebeu **alguns genes** de outra espécie. Híbrido = **cruzamento** de duas espécies.",
        [rec("ass133", "correta", "Plataforma Assaad"), rec("ag_bio22", "analise", "Projeto Agatha Edu"), rec("cnn_mamute", "enunciado")],
        [cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Clonagem por transferência nuclear para recriar o mamute"),
         cl(BIO, "Moléculas, células e tecidos", "Aspectos éticos relacionados ao desenvolvimento biotecnológico", "Desextinção de espécies")],
        "**Objetivo:** diferenciar clonagem de hibridização e transgenia.\n\n**O que facilita:** a definição de clone é muito conhecida (caso da ovelha Dolly).\n\n**O que dificulta:** quase nada; A e E atraem quem vê \"duas espécies\" no processo.\n\n**Dados do INEP:** H11 (reconhecer benefícios, limitações e aspectos éticos da biotecnologia, considerando estruturas e processos biológicos envolvidos em produtos biotecnológicos); fácil.",
        "Debata a desextinção: quais seriam os benefícios e os riscos de recriar mamutes? Onde eles viveriam? Ligue à clonagem da ovelha Dolly e ao fato de o DNA mitocondrial do clone vir do elefante.",
        "Uma empresa de biotecnologia dos Estados Unidos anunciou planos de recriar características do mamute em elefantes asiáticos com edição genética; cientistas discutem a viabilidade e a ética do projeto.",
        recp("cnn_mamute"),
        fontes(133)),
    "134": mc(
        "O **palmito-juçara** produz frutos de vários tamanhos. Onde as **aves grandes** (que comem os frutos) foram extintas, as novas plantas só produzem **frutos pequenos**.\n\nA pergunta: por que essa mudança é vantajosa?",
        "As sementes da juçara são espalhadas por aves que **engolem os frutos inteiros** e depois os eliminam longe da planta-mãe. Frutos grandes só cabem no bico de aves grandes (tucanos, jacutingas). Sem essas aves, frutos grandes caem perto da mãe e não são dispersos; já os **pequenos** continuam sendo **comidos por aves menores** (como sabiás) e dispersos. Por **seleção natural**, plantas de frutos pequenos deixam mais descendentes. Resposta **A**.",
        {"B": "Os frutos da juçara são carnosos e dispersos por animais; diminuir o tamanho não os transforma em frutos levados pelo vento.",
         "C": "Sementes pequenas tendem a **perder água mais facilmente**, o que é desvantagem, não vantagem.",
         "D": "O texto não fala de germinação mais rápida; a vantagem está em ser comido e dispersado.",
         "E": "Economizar reservas não explica por que a mudança surgiu justamente onde as aves grandes sumiram."},
        "Quando uma característica muda **depois que um animal sumiu**, pense na **interação** entre eles: aqui, ave que come fruto e dispersa semente.",
        [rec("fapesp_jucara", "correta"), rec("selecao_natural", "dica"), rec("ass134", "analise", "Plataforma Assaad")],
        [cl(BIO, "Origem e evolução da vida", "Teoria sintética da evolução", "Seleção de frutos menores após extinção de aves dispersoras"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Dispersão de sementes por aves frugívoras")],
        "**Objetivo:** explicar uma mudança evolutiva por uma interação ecológica (dispersão de sementes).\n\n**O que facilita:** o texto associa a mudança à extinção das aves grandes.\n\n**O que dificulta:** é preciso perceber que as aves são **dispersoras**; quem não faz essa ligação tenta explicações fisiológicas (C, D, E). Foi das mais difíceis do bloco.\n\n**Observação:** os estudos citados pela Agência FAPESP indicam que sementes menores também têm desvantagens (secam mais), o que torna o tema bom para discutir que adaptação depende do contexto.\n\n**Dados do INEP:** H28 (associar características adaptativas dos organismos com seu modo de vida ou com seus limites de distribuição em diferentes ambientes); dificílima.",
        "Mostre fotos de tucano, jacutinga e sabiá e compare a abertura do bico com o tamanho de frutos. Discuta como a caça e a fragmentação de florestas afetam plantas que dependem dessas aves.",
        "O palmito-juçara é ameaçado pela extração ilegal; o manejo dos frutos para polpa (parecida com o açaí) tem sido incentivado como alternativa que mantém a palmeira em pé.",
        recp("fapesp_jucara", "selecao_natural", "mata_atlantica"),
        fontes(134)),
    "135": mc(
        "Um **precipitador eletrostático** tem um **fio de cobre carregado** dentro de um tubo. Os gases com fumaça entram por baixo e saem limpos por cima. O texto diz que o fio carregado **polariza** as partículas poluentes.\n\nA pergunta: o que acontece com as partículas?",
        "Uma partícula neutra perto de um corpo carregado fica **polarizada**: as cargas dela se separam, e o lado de sinal oposto fica mais perto do fio. Como a força elétrica é mais forte a distâncias menores, a atração vence a repulsão: a partícula é **atraída pelo fio** e fica grudada nele (indução eletrostática). Os gases saem sem ela. Resposta **A**.",
        {"B": "O precipitador não faz reações químicas; só separa as partículas fisicamente.",
         "C": "Se as partículas fossem lançadas na atmosfera, o aparelho não serviria para nada.",
         "D": "Partícula polarizada é **atraída**, não repelida, pelo corpo carregado (como papel picado atraído por um pente eletrizado).",
         "E": "Não se formam ligações iônicas; o efeito é eletrostático, de atração."},
        "Corpo carregado + objeto neutro → **polarização** → **atração**. É o pente que atrai papel picado.",
        [rec("ass135", "correta", "Plataforma Assaad"), rec("ag_eletrost", "analise", "Projeto Agatha Edu"), rec("poluicao_atm", "enunciado")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Campo elétrico e potencial elétrico", "Indução e atração de partículas neutras polarizadas"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "Precipitador eletrostático em chaminés industriais")],
        "**Objetivo:** aplicar a ideia de polarização e atração eletrostática a um dispositivo antipoluição.\n\n**O que facilita:** a analogia com o pente e o papel.\n\n**O que dificulta:** muitos alunos acham que objeto neutro não é atraído, ou que \"polarizar\" faria repelir (D). Teve baixo índice de acerto.\n\n**Dados do INEP:** H10 (analisar perturbações ambientais, identificando fontes, transporte e/ou destino dos poluentes ou prevendo efeitos em sistemas naturais, produtivos ou sociais); dificílima.",
        "Eletrize um pente ou canudo e aproxime de papel picado ou de um filete de água da torneira. Depois mostre o esquema do precipitador e peça que os alunos expliquem a semelhança.",
        "Precipitadores eletrostáticos são usados em siderúrgicas, cimenteiras e termelétricas para reter material particulado, um dos poluentes que mais afetam a saúde respiratória nas cidades.",
        recp("ag_eletrost", "poluicao_atm"),
        fontes(135)),
    "136": mc(
        "Num vestibular, a nota final é: **objetivas** com peso 1 nos dois cursos; **redação** com peso **2 no curso I** e **3 no curso II**. O candidato tirou **X** nas objetivas e **Y** na redação. Ele quer escrever as notas como um produto de matrizes **A·B**, com A = pesos e B = notas, e o resultado com a nota do curso I na primeira linha e a do curso II na segunda.\n\nA pergunta: qual produto de matrizes representa isso?",
        "**1. Notas esperadas:** curso I = 1·X + 2·Y = **X + 2Y**; curso II = 1·X + 3·Y = **X + 3Y**.\n\n**2. Montando o produto:** cada **linha** de A tem os pesos de um curso, na mesma ordem das notas em B:\n\nA = [1 2; 1 3] e B = [X; Y] → A·B = [X + 2Y; X + 3Y]. ✔\n\nResposta **B**.",
        {"A": "[1 1; 2 3]·[X; Y] = [X + Y; 2X + 3Y]: os pesos foram arrumados por **coluna** em vez de por linha.",
         "C": "[2 1; 3 1]·[X; Y] = [2X + Y; 3X + Y]: os pesos da redação foram aplicados à nota das objetivas.",
         "D": "[2 3; 1 1]·[Y; X] = [3X + 2Y; X + Y]: a primeira linha não corresponde a nenhum dos cursos.",
         "E": "[1 1; 2 3]·[Y; X] = [X + Y; 3X + 2Y]: também mistura os pesos entre as notas."},
        "No produto linha × coluna, **cada linha de A** multiplica a coluna B. Escreva a nota de cada curso por extenso e confira se cada linha bate.",
        [rec("ass136", "correta", "Plataforma Assaad")],
        [cl(MAT, AG, "paralelismo e perpendicularidade, sistemas de equações", "Produto de matrizes representando médias ponderadas"),
         cl(MAT, ALG, "equações e inequações", "Expressões algébricas de notas com pesos")],
        "**Objetivo:** traduzir uma situação com pesos em produto de matrizes.\n\n**O que facilita:** basta testar cada alternativa multiplicando.\n\n**O que dificulta:** a regra linha × coluna; A é a matriz \"transposta\" da correta e atrai quem monta a tabela de pesos por coluna. Todas as multiplicações foram conferidas. Teve baixo índice de acerto.\n\n**Observação de classificação:** matrizes não aparecem nominalmente na matriz de referência; a questão foi classificada em sistemas de equações.\n\n**Dados do INEP:** H19 (identificar representações algébricas que expressem a relação entre grandezas); difícil.",
        "Peça que os alunos montem a tabela de pesos do vestibular da universidade da região e escrevam a matriz correspondente. Depois calculem as notas de colegas fictícios com o produto.",
        "Universidades que usam o ENEM pelo Sisu definem pesos diferentes para cada área conforme o curso; a nota final é exatamente uma média ponderada como a da questão.",
        recp("ass136"),
        fontes(136)),
    "137": mc(
        "A bagagem pode ter até **23 kg**. A balança de casa tem **erro máximo de 8% a mais** que a massa real.\n\nA pergunta: qual é o valor máximo que a balança pode mostrar para a mala estar dentro do limite?",
        "O gabarito interpreta o erro como fixo: a balança marca **8% a mais** que a massa real (leitura = 1,08 × massa real). Para a massa real não passar de 23 kg, a leitura pode chegar a:\n\n23 × 1,08 = **24,84 kg**.\n\nSe a balança mostrar mais que isso, a massa real passa de 23 kg. Resposta **D**.",
        {"A": "21,16 = 23 × 0,92: desconta 8% em vez de acrescentar.",
         "B": "22,08 = 23 × 0,96: corresponde a descontar 4%, sem relação com o erro de 8% a mais.",
         "C": "23,92 = 23 × 1,04: usa metade do erro (4% em vez de 8%).",
         "E": "25,00 ≈ 23 ÷ 0,92: divide por (1 − 0,08) em vez de multiplicar por 1,08."},
        "Erro \"a mais\" de 8% → leitura = real × **1,08**.",
        [rec("ass137", "correta", "Plataforma Assaad"), rec("tm_enem_mat", "analise", "Toda Matéria")],
        [cl(MAT, NUM, "porcentagem e juros", "Acréscimo percentual de 8% numa medição"),
         cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Erro de medição de uma balança")],
        "**Objetivo:** aplicar um acréscimo percentual a uma medição.\n\n**O que facilita:** a conta é uma multiplicação.\n\n**O que dificulta:** decidir se o erro soma ou subtrai; A e E saem de usar 0,92 (contas conferidas).\n\n**Observação:** a resposta oficial considera que a balança indica 8% a mais que a massa real. Se o erro puder ser **qualquer valor entre 0% e 8%**, uma leitura de 24,84 kg não garante que a mala tenha no máximo 23 kg; vale discutir essa sutileza com alunos mais avançados.\n\n**Dados do INEP:** H13 (avaliar o resultado de uma medição na construção de um argumento consistente); dificuldade mediana.",
        "Pese o mesmo objeto em duas ou três balanças diferentes (de cozinha, de banheiro) e calcule o erro percentual entre elas. Discuta o que significa \"erro máximo\".",
        "As regras de bagagem mudaram depois de 2017, quando as companhias aéreas passaram a cobrar pela mala despachada em voos nacionais; os limites de peso continuam valendo.",
        recp("tm_enem_mat"),
        fontes(137, "https://www.todamateria.com.br/exercicios-enem/matematica/?page=133")),
    "138": mc(
        "A tabela traz o número de portadores de diabetes tipo 2 em **13 macrorregiões** de saúde de Minas Gerais: 714, 186, 448, 36, 460, 255, 110, 45, 86, 47, 39, 153 e 128.\n\nA pergunta: qual é a **mediana**?",
        "**1. Ordenar:** 36, 39, 45, 47, 86, 110, **128**, 153, 186, 255, 448, 460, 714.\n\n**2. Posição central:** com 13 valores, a mediana é o **7º**: (13 + 1) ÷ 2 = 7.\n\n**3. Mediana = 128.** Resposta **C**.",
        {"A": "110 é o 7º valor **na ordem da tabela**, sem ordenar. A mediana exige ordenar antes.",
         "B": "119 = (110 + 128) ÷ 2: média do 6º e do 7º valores ordenados, como se houvesse uma quantidade par de dados.",
         "D": "182,5 = (255 + 110) ÷ 2: média do 6º e do 7º valores **na ordem da tabela**, sem ordenar e como se fossem 12 dados.",
         "E": "208,23 é a **média aritmética** dos 13 valores (2.707 ÷ 13), não a mediana."},
        "Mediana: **ordene primeiro**, depois pegue o do meio. Com n ímpar, posição (n + 1)/2.",
        [rec("ass138", "correta", "Plataforma Assaad")],
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Mediana de 13 valores de uma tabela"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de tabela de dados de saúde")],
        "**Objetivo:** calcular a mediana de dados não ordenados.\n\n**O que facilita:** são só 13 números.\n\n**O que dificulta:** lembrar de ordenar (A e D) e não confundir com a média (E). Todas as alternativas foram conferidas em Python.\n\n**Observação:** o enunciado diz que o tipo 2 é \"a forma mais grave da doença\"; na verdade é a forma mais **comum**. Não interfere na resolução.\n\n**Dados do INEP:** H27 (calcular medidas de tendência central ou de dispersão de um conjunto de dados); dificuldade mediana.",
        "Peça que os alunos calculem média e mediana e discutam qual representa melhor a \"região típica\": a região Sul (714) puxa a média para cima, mas não mexe na mediana.",
        "O diabetes tipo 2 está ligado a sedentarismo e obesidade; o SUS oferece medicamentos e acompanhamento na atenção básica, e a prevalência no Brasil tem crescido.",
        recp("diabetes2"),
        fontes(138)),
    "139": mc(
        "No quadro de medalhas, o critério é: mais ouros; empate → mais pratas; empate → mais bronzes. Em Londres 2012: **9º Hungria** (8 ouros, 4 pratas, 5 bronzes); **10º Austrália** (7, 16, 12); **11º Japão** (7, 14, 17). O Brasil teve 3 ouros, 5 pratas e 9 bronzes.\n\nA pergunta: quantas medalhas a mais, no mínimo, o Brasil precisaria para ficar **exatamente em 10º**?",
        "Para ser 10º, o Brasil tem de ficar **acima da Austrália** e **abaixo da Hungria**.\n\n**Ouros:** com 8 ouros, o Brasil empataria com a Hungria e, tendo já 5 pratas (> 4), passaria dela (ficaria em 9º). Então o máximo é **7 ouros**: +4.\n\n**Pratas:** com 7 ouros, empata com a Austrália; para passar, precisa de **mais pratas**: 17 (> 16) → +12. (Outra opção: 16 pratas e 13 bronzes = +11 pratas +4 bronzes = 15 + 4 ouros = 19, que é mais.)\n\n**Mínimo:** 4 + 12 = **16 medalhas**. Resposta **D**.",
        {"A": "22 = 38 − 17 + 1: é o que faltaria para o Brasil passar o Japão no **total** de medalhas. Mas o critério não é o total.",
         "B": "19 é o caminho que empata em pratas com a Austrália e desempata no bronze (4 ouros + 11 pratas + 4 bronzes); funciona, mas não é o mínimo. Também coincide com o necessário para passar a Austrália no total de medalhas (35 − 17 + 1).",
         "C": "17 é o número **total** de pratas que o Brasil precisaria ter, não o número de medalhas a mais.",
         "E": "14 (4 ouros + 10 pratas) faz o Brasil passar só o Japão: ficaria em **11º**, atrás da Austrália."},
        "Teste os critérios **em ordem**: primeiro ouro, depois prata, depois bronze. E confira para não passar também quem está acima.",
        [rec("ass139", "correta", "Plataforma Assaad"), rec("desc10_140", "analise", "Descomplica")],
        [cl(MAT, NUM, "desigualdades", "Ordem lexicográfica do quadro de medalhas e contagem mínima"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Diferenças entre quantidades de medalhas")],
        "**Objetivo:** aplicar critérios sucessivos de desempate para encontrar um valor mínimo.\n\n**O que facilita:** os números são pequenos.\n\n**O que dificulta:** perceber que 8 ouros jogaria o Brasil para 9º e comparar os dois caminhos (16 e 19). Todas as alternativas foram conferidas; resolvemos por dois caminhos (critério a critério e por teste das opções).\n\n**Dados do INEP:** H3 (resolver situação-problema envolvendo conhecimentos numéricos); difícil.",
        "Pegue o quadro de medalhas da última Olimpíada e peça que os alunos calculem quantas medalhas o Brasil precisaria para subir 5 posições. Discuta o critério alternativo pelo total de medalhas, usado por alguns veículos.",
        "Em Paris 2024, o Brasil ficou na 20ª posição, com 3 ouros, 7 pratas e 10 bronzes; a discussão sobre ouro × total de medalhas volta a cada Olimpíada.",
        recp("desc10_140"),
        fontes(139)),
    "140": mc(
        "Um celular custava **R$ 300,00**, foi reajustado para **R$ 315,00** e depois, na promoção, teve **20% de desconto**.\n\nA pergunta: em relação aos **R$ 300,00 originais**, qual foi o desconto, em porcentagem?",
        "**1. Preço na promoção:** 20% de 315 = 63 → 315 − 63 = **R$ 252,00**.\n\n**2. Comparando com o preço original:** 300 − 252 = **R$ 48,00** de diferença.\n\n**3. Porcentagem:** 48 ÷ 300 = 0,16 = **16%**. Resposta **B**.\n\n(Atalho: 1,05 × 0,80 = 0,84 → o preço final é 84% do original, desconto de 16%.)",
        {"A": "15,24% ≈ 48 ÷ 315: calcula a diferença de R$ 48 em relação ao preço reajustado, e não ao original.",
         "C": "19,04 vem de 20% ÷ 1,05 ≈ 19,05% (truncado), ou 60 ÷ 315: mistura os dois preços na conta.",
         "D": "21% = 63 ÷ 300: usa o valor do desconto (R$ 63) sobre o preço original, sem considerar que o preço tinha subido antes.",
         "E": "25% = 0,20 ÷ 0,80: inverte a relação entre desconto e preço final."},
        "Porcentagens em sequência se **multiplicam**: aumento de 5% e desconto de 20% → 1,05 × 0,80 = 0,84.",
        [rec("ass140", "correta", "Plataforma Assaad"), rec("ag_desconto", "analise", "Projeto Agatha Edu")],
        [cl(MAT, NUM, "porcentagem e juros", "Aumento seguido de desconto: fatores multiplicativos")],
        "**Objetivo:** calcular o efeito combinado de aumento e desconto sobre o preço original.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** a tentação de subtrair porcentagens (20 − 5 = 15, que nem está nas alternativas) ou de usar a base errada (A e D). Contas conferidas em Python.\n\n**Dados do INEP:** H4 (avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas); dificuldade mediana.",
        "Traga anúncios reais de \"Black Friday\" e peça que os alunos comparem o preço promocional com o preço de semanas antes. Discuta a prática de aumentar o preço antes de dar desconto.",
        "O Procon e órgãos de defesa do consumidor monitoram preços antes de grandes promoções justamente para identificar a \"metade do dobro\": aumentos feitos antes do desconto.",
        recp("ag_desconto"),
        fontes(140)),
}

salvar(PROVA, F)

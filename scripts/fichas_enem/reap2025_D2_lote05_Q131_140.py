#!/usr/bin/env python3
"""ENEM 2025, reaplicação, 2º dia (caderno 7): fichas das questões 131 a 140."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D2_CD7"
BIO, QUI, MAT = "Biologia", "Química", "Matemática"
SEM_RES = ("**Resoluções publicadas:** não foram encontradas resoluções publicadas desta questão da reaplicação "
           "nas buscas desta sessão; a resolução acima foi feita e conferida aqui.")

novo("origem_aves", "Origem das aves", "https://pt.wikipedia.org/wiki/Origem_das_aves", "wikipedia")
novo("aves", "Aves", "https://pt.wikipedia.org/wiki/Aves", "wikipedia")
novo("fungos_humanos", "Interações humanas com fungos (inclui micotoxinas)", "https://pt.wikipedia.org/wiki/Intera%C3%A7%C3%B5es_humanas_com_fungos", "wikipedia")
novo("uva", "Uva", "https://pt.wikipedia.org/wiki/Uvas", "wikipedia")
novo("regeneracao", "Regeneração (biologia)", "https://pt.wikipedia.org/wiki/Regenera%C3%A7%C3%A3o_(biologia)", "wikipedia")
novo("engrama", "Engrama (registro físico da memória)", "https://pt.wikipedia.org/wiki/Engrama", "wikipedia")
novo("esfera", "Esfera", "https://pt.wikipedia.org/wiki/Esfera_(geometria)", "wikipedia")
novo("paralelepipedo", "Paralelepípedo", "https://pt.wikipedia.org/wiki/Paralelep%C3%ADpedo", "wikipedia")
novo("numero_decimal", "Número decimal", "https://pt.wikipedia.org/wiki/N%C3%BAmero_decimal", "wikipedia")
novo("dif_absoluta", "Diferença absoluta", "https://pt.wikipedia.org/wiki/Diferen%C3%A7a_absoluta", "wikipedia")
novo("funcao_afim", "Função afim (taxa de variação)", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_afim", "wikipedia")
novo("notacao_cient", "Notação científica", "https://pt.wikipedia.org/wiki/Nota%C3%A7%C3%A3o_cient%C3%ADfica", "wikipedia")
novo("escalas", "Escalas curta e longa (bilhão, trilhão)", "https://pt.wikipedia.org/wiki/Escalas_curta_e_longa", "wikipedia")
novo("num_egipcios", "Numerais egípcios", "https://pt.wikipedia.org/wiki/Numerais_eg%C3%ADpcios", "wikipedia")

F = {
    "131": mc(
        "O cladograma mostra a ordem em que os grupos se separaram ao longo da evolução: anfíbios, mamíferos, tartarugas, aves, outros dinossauros, lagartos e cobras. As **aves** e os **outros dinossauros** saem de um **mesmo ramo**, que se divide bem perto das pontas.\n\nA pergunta: com qual grupo as aves são mais aparentadas?",
        "Num cladograma, os grupos mais aparentados são os que compartilham o **ancestral comum mais recente**, ou seja, os que se separam **mais perto das pontas**. Aves e \"outros dinossauros\" saem do mesmo ponto de ramificação, separado de todos os outros grupos. Por isso, as aves são parentes mais próximos dos **dinossauros**; na verdade, são consideradas **dinossauros que sobreviveram**. Resposta **D**.",
        {"A": "Os anfíbios se separaram primeiro, na base do cladograma: são os **menos** aparentados com as aves entre os grupos mostrados.",
         "B": "Os mamíferos se separaram logo depois dos anfíbios. Ter sangue quente, como as aves, é semelhança, não parentesco próximo.",
         "C": "As tartarugas se separaram antes do ramo que une aves, dinossauros, lagartos e cobras.",
         "E": "Lagartos e cobras ficam num ramo vizinho, mas o ponto em que se juntam às aves é **mais antigo** do que o ponto que une aves e dinossauros."},
        "No cladograma, **não** olhe quem está desenhado mais perto na fileira de cima. Siga os ramos até o **nó comum mais próximo das pontas**.",
        [rec("origem_aves", "correta"), rec("aves", "dica")],
        [cl(BIO, "Identidade dos seres vivos", "Sistemática e as grandes linhas da evolução dos seres vivos", "Leitura de cladograma: aves e dinossauros como grupos-irmãos"),
         cl(BIO, "Origem e evolução da vida", "Teorias de evolução", "Ancestralidade comum e parentesco evolutivo")],
        "**Objetivo:** ler um cladograma e identificar o grupo-irmão.\n\n**O que facilita:** o desenho deixa claro o ramo comum entre aves e dinossauros.\n\n**O que dificulta:** quase nada; pelos dados do INEP, é a questão mais fácil desta parte da prova.\n\n**Dados do INEP:** habilidade H16; faixa \"para não zerar\" (a mais fácil da escala).\n\n" + SEM_RES,
        "Monte um cladograma com a turma usando objetos do dia a dia (talheres, ferramentas) e características compartilhadas. Depois, mostre o cladograma dos vertebrados e peça que os alunos expliquem por que \"réptil\" deixou de ser um grupo natural na classificação moderna.",
        "Descobertas de dinossauros com penas, inclusive no Brasil, reforçaram a ideia de que as aves descendem de dinossauros terópodes. Galinhas e pombos são, nesse sentido, dinossauros vivos.",
        recp("origem_aves", "aves")),
    "132": mc(
        "Em 2008, o governo criou o **Programa Nacional de Plantas Medicinais e Fitoterápicos**, para apoiar o cultivo e o processamento de plantas medicinais e ampliar a oferta desses produtos no **SUS**.\n\nA pergunta: esse programa tende a **reduzir** o quê?",
        "Se o SUS passa a oferecer remédios feitos de plantas cultivadas e processadas no próprio país, ele compra menos medicamentos de **grandes indústrias farmacêuticas**, muitas delas estrangeiras. O programa diminui essa **dependência**. Resposta **E**.",
        {"A": "O programa tende a **aumentar** a participação popular, valorizando conhecimentos tradicionais sobre plantas.",
         "B": "Cultivar e beneficiar plantas **gera** emprego e renda, especialmente para pequenos produtores.",
         "C": "O programa **amplia** as opções de tratamento, não reduz.",
         "D": "A ideia é usar a biodiversidade de forma **sustentável**; o programa estimula esse uso, não o reduz."},
        "Atenção ao verbo da pergunta: **reduzir**. Quatro alternativas descrevem coisas que o programa **aumenta**; sobra a que ele diminui.",
        [rec("fitoterapia", "correta")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Aspectos biológicos do desenvolvimento sustentável", "Fitoterápicos no SUS e uso sustentável da biodiversidade"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Produção nacional de medicamentos de origem vegetal")],
        "**Objetivo:** avaliar os efeitos de uma política pública ligada à biodiversidade e à saúde.\n\n**O que facilita:** o texto deixa claro o caráter positivo do programa.\n\n**O que dificulta:** só a leitura apressada do verbo \"reduzir\".\n\n**Observação:** na base de dados, a referência bibliográfica do texto aparece colada ao fim da alternativa E; não faz parte da alternativa.\n\n**Dados do INEP:** H4; facílima.\n\n" + SEM_RES,
        "Peça que os alunos levantem, com a família, plantas medicinais usadas em casa. Depois, pesquisem quais têm uso reconhecido no SUS e discutam por que é importante a validação científica (dose, efeitos colaterais, interações).",
        "O SUS oferece fitoterápicos em várias cidades, e a Anvisa regulamenta seu registro. O Brasil tem uma das maiores biodiversidades do mundo, o que torna a bioprospecção de plantas um tema estratégico.",
        recp("fitoterapia")),
    "133": mc(
        "Os cupins comem madeira, mas **não produzem** a enzima que digere a celulose. Quem faz isso são **microrganismos** que vivem no intestino deles e fabricam a **celulase**.\n\nA pergunta: que relação ecológica é essa?",
        "Os dois ganham:\n- o **cupim** consegue aproveitar a celulose da madeira, que sozinho não digeriria;\n- os **microrganismos** recebem abrigo e alimento constante dentro do intestino.\n\nRelação em que **ambos se beneficiam** (e, nesse caso, dependem um do outro) é o **mutualismo**. Resposta **A**.",
        {"B": "Na cooperação (protocooperação), os dois ganham, mas podem viver separados. Cupim e esses microrganismos dependem um do outro: a associação **não** é facultativa.",
         "C": "Não há disputa: os microrganismos digerem a celulose e isso **beneficia** o cupim.",
         "D": "Os microrganismos também ganham (abrigo e alimento); não é só o cupim que se beneficia.",
         "E": "Os microrganismos não prejudicam o cupim; ao contrário, sem eles o cupim não sobreviveria comendo madeira."},
        "Os dois ganham **e** não vivem um sem o outro? **Mutualismo**. Os dois ganham, mas podem viver separados? **Protocooperação**.",
        [rec("mutualismo", "correta")],
        [cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Mutualismo entre cupins e microrganismos produtores de celulase")],
        "**Objetivo:** classificar uma relação ecológica interespecífica harmônica.\n\n**O que facilita:** cada alternativa já traz a justificativa, e só a A está correta.\n\n**O que dificulta:** a distinção entre mutualismo e protocooperação (B).\n\n**Dados do INEP:** H9; dificuldade mediana.\n\n" + SEM_RES,
        "Faça um jogo de classificação com cartões de exemplos (cupim e protozoários, boi e bactérias do rúmen, líquen, pássaro-palito e jacaré, rêmora e tubarão). Os grupos justificam cada classificação em uma frase.",
        "Enzimas de microrganismos de cupins e de ruminantes são estudadas para produzir etanol de segunda geração, feito a partir de bagaço e palha de cana, que são ricos em celulose.",
        recp("mutualismo")),
    "134": mc(
        "Fungos do gênero *Aspergillus* podem crescer principalmente em **uvas danificadas** durante o amadurecimento. Eles produzem a **ocratoxina A**, uma substância tóxica que pode passar para o vinho.\n\nA pergunta: que procedimento reduz o risco de ocratoxina no vinho?",
        "O texto diz onde o fungo se desenvolve: nas **bagas danificadas**. Então, a medida mais direta é **selecionar os cachos**, separando as uvas machucadas, podres ou mofadas antes da produção do vinho. Sem a uva contaminada, não há fungo nem toxina passando para a bebida. Resposta **A**.",
        {"B": "Inseticidas matam insetos, não fungos. Até podem reduzir danos causados por insetos, mas não resolvem a contaminação que já ocorreu.",
         "C": "Macerar (amassar) as uvas faz parte da produção e **ajuda** a toxina a passar para o mosto, se as uvas estiverem contaminadas.",
         "D": "Medir o cacho não remove as uvas contaminadas.",
         "E": "Escolher a variedade não garante nada: o texto liga o fungo às bagas **danificadas**, de qualquer variedade."},
        "Procure no texto **onde** o problema nasce (aqui, nas bagas danificadas) e escolha a medida que age **naquele ponto**.",
        [rec("fungos_humanos", "correta"), rec("uva", "dica")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Micotoxinas em alimentos: ocratoxina A no vinho"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Controle de qualidade na vinificação")],
        "**Objetivo:** propor uma medida preventiva a partir da informação sobre onde o fungo se desenvolve.\n\n**O que facilita:** o texto aponta as bagas danificadas.\n\n**O que dificulta:** B atrai quem associa \"praga\" a \"inseticida\".\n\n**Dados do INEP:** H29; fácil.\n\n" + SEM_RES,
        "Discuta outros casos de micotoxinas em alimentos (aflatoxina no amendoim e no milho mal armazenados). Peça que os alunos listem cuidados de armazenamento em casa: local seco, descartar alimentos mofados.",
        "Agências sanitárias de vários países, incluindo a Anvisa, definem limites máximos de micotoxinas em alimentos e bebidas, e o controle começa no campo, com colheita e seleção cuidadosas.",
        recp("fungos_humanos", "uva")),
    "135": mc(
        "Planárias de quatro linhagens foram treinadas por 7 dias para achar comida. O tempo caiu de cerca de **90 s** (dia 1) para cerca de **27 s** (dia 7). Depois, as **cabeças foram retiradas** e regeneraram em 14 dias. No **dia 21**, o teste foi repetido:\n- linhagem 1: 27 s\n- linhagem 2: 29 s\n- linhagem 3: 91 s\n- linhagem 4: 90 s\n\nA pergunta: quais linhagens guardaram a informação em outras partes do corpo, além da cabeça?",
        "Se a planária **lembrou** o caminho mesmo com uma cabeça **nova**, a memória ficou guardada em outra parte do corpo. Compare o dia 21 com o dia 1 e o dia 7:\n- **Linhagens 1 e 2:** no dia 21, tempo **baixo** (27 s e 29 s), igual ao do fim do treino → **lembraram**.\n- **Linhagens 3 e 4:** voltaram a cerca de 90 s, como no primeiro dia → **esqueceram**.\n\nResposta **A**.",
        {"B": "As linhagens 3 e 4 voltaram ao tempo do primeiro dia (≈ 90 s): perderam o aprendizado junto com a cabeça.",
         "C": "A linhagem 4 voltou a 90 s no dia 21; não guardou a memória.",
         "D": "A linhagem 3 voltou a 91 s no dia 21; não guardou a memória.",
         "E": "Inclui as linhagens 3 e 4, que esqueceram o caminho."},
        "Em tabelas de experimento, compare o **depois** com o **antes** e com o **final do treino**. Voltou ao valor inicial = perdeu o efeito.",
        [rec("regeneracao", "correta"), rec("engrama", "dica")],
        [cl(BIO, "Origem e evolução da vida", "A biologia como ciência: história, métodos, técnicas e experimentação", "Interpretação de experimento com planárias: memória após regeneração"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Regeneração em platelmintos")],
        "**Objetivo:** interpretar dados experimentais em tabela e tirar uma conclusão.\n\n**O que facilita:** a diferença entre 27 s e 90 s é grande e fácil de ver.\n\n**O que dificulta:** a tabela tem muitos números; quem não sabe qual coluna comparar perde tempo.\n\n**Dados do INEP:** H16; fácil. (A habilidade e a classificação provisória falam de evolução e hereditariedade; a resolução exige, na prática, leitura de dados experimentais.)\n\n" + SEM_RES,
        "Peça que os alunos façam um gráfico de linhas com os dados da tabela (uma linha por linhagem). A queda nos dias 1 a 7 e o \"salto\" das linhagens 3 e 4 no dia 21 ficam evidentes. Discuta o que seria o grupo controle desse experimento.",
        "Pesquisas com planárias, que regeneram o corpo inteiro a partir de fragmentos, ajudam a estudar células-tronco e regeneração de tecidos. Experimentos sobre memória nesses animais existem desde os anos 1960 e ainda geram debate.",
        recp("regeneracao", "engrama")),
    "136": mc(
        "Uma escultura tem uma **esfera de raio 5 cm** apoiada em cima de um **pedestal** (paralelepípedo) com base quadrada de **8 cm × 8 cm** e **altura 15 cm**. A caixa deve ficar **perfeitamente ajustada** à escultura. Opções:\n- caixa 1: 8 × 8 × 25\n- caixa 2: 13 × 13 × 20\n- caixa 3: 10 × 10 × 20\n- caixa 4: 10 × 10 × 25\n- caixa 5: 13 × 13 × 25\n\nA pergunta: qual caixa escolher?",
        "**Largura e profundidade:** a parte mais larga é a esfera, com **diâmetro 10 cm** (2 × 5). O pedestal tem 8 cm, que cabe. A base da caixa precisa de **10 cm × 10 cm**.\n\n**Altura:** a esfera fica em cima do pedestal: 15 + 10 = **25 cm**.\n\nCaixa ajustada: **10 × 10 × 25** = caixa 4. Resposta **D**.",
        {"A": "Base de 8 cm não comporta a esfera, que tem 10 cm de diâmetro.",
         "B": "13 × 13 cabe, mas sobra espaço (não fica ajustada) e 20 cm de altura é pouco: a escultura tem 25 cm.",
         "C": "A base está certa, mas 20 cm de altura não comporta 15 + 10 = 25 cm.",
         "E": "Cabe, mas a base de 13 cm é maior que o necessário: a caixa não fica \"perfeitamente ajustada\"."},
        "Em problemas de \"caber numa caixa\", calcule a **maior medida em cada direção**. E cuidado: **raio** não é **diâmetro**.",
        [rec("esfera", "correta"), rec("paralelepipedo", "dica")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Dimensões externas de um sólido composto (esfera sobre paralelepípedo)"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Diâmetro da esfera e altura total")],
        "**Objetivo:** determinar as dimensões mínimas de uma caixa que contém um sólido composto.\n\n**O que facilita:** não há cálculo de volume, só de comprimentos.\n\n**O que dificulta:** usar o raio no lugar do diâmetro e esquecer de somar as alturas. A expressão \"perfeitamente ajustada\" elimina as caixas grandes demais.\n\n**Dados do INEP:** habilidade H13; difícil.\n\n" + SEM_RES,
        "Use uma bola e uma caixa de sapatos: peça que os alunos meçam e descubram a menor caixa possível para a bola sobre um suporte. Depois, comparem o volume da caixa com o da bola e calculem o espaço vazio.",
        "Empresas de logística usam programas que escolhem a menor caixa possível para cada produto, para reduzir o desperdício de papelão e o custo de frete.",
        recp("esfera", "paralelepipedo")),
    "137": mc(
        "Um laboratório quer lâminas de **2 mm** de espessura, mas só encontra:\n- tipo I: 1,97 mm\n- tipo II: 2,10 mm\n- tipo III: 1,098 mm\n- tipo IV: 2,06 mm\n- tipo V: 2,025 mm\n\nA pergunta: qual tipo tem a espessura **mais próxima** de 2 mm?",
        "Calcule a **distância** de cada valor até 2 (sem sinal):\n- I: 2 − 1,97 = **0,030**\n- II: 2,10 − 2 = **0,100**\n- III: 2 − 1,098 = **0,902**\n- IV: 2,06 − 2 = **0,060**\n- V: 2,025 − 2 = **0,025**\n\nA menor distância é a do tipo **V** (0,025 mm). Resposta **E**.",
        {"A": "O tipo I erra por 0,030 mm, um pouco mais que o tipo V (0,025 mm). É a alternativa mais tentadora.",
         "B": "2,10 erra por 0,10 mm.",
         "C": "1,098 mm está quase 1 mm abaixo; quem compara só a quantidade de casas decimais pode se confundir.",
         "D": "2,06 erra por 0,06 mm."},
        "Para comparar decimais, **iguale as casas**: 1,970; 2,100; 1,098; 2,060; 2,025. Depois faça as diferenças com 2,000.",
        [rec("dif_absoluta", "correta"), rec("numero_decimal", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de números decimais por diferença absoluta"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Ordenação de decimais com quantidades diferentes de casas")],
        "**Objetivo:** comparar números decimais e identificar o mais próximo de um valor de referência.\n\n**O que facilita:** as contas são subtrações simples.\n\n**O que dificulta:** a disputa entre I (0,030) e V (0,025) exige atenção às casas decimais.\n\n**Dados do INEP:** H4; fácil.\n\n" + SEM_RES,
        "Use uma reta numérica entre 1,9 e 2,1 com marcações de centésimos e peça que os alunos localizem os cinco valores. A proximidade com o 2 fica visível.",
        "Em laboratórios e na indústria, a diferença entre o valor especificado e o real se chama tolerância. Peças de carro, remédios e componentes eletrônicos precisam ficar dentro de tolerâncias definidas em normas.",
        recp("dif_absoluta", "numero_decimal")),
    "138": mc(
        "Dois produtores começaram com **100 bovinos** cada. Os rebanhos crescem de forma **linear**. O gráfico mostra:\n- produtor 1 (inseminação artificial): passa por **(5; 125)**;\n- produtor 2: passa por **(12; 103)**.\n\nA pergunta: qual é a razão entre a **taxa de variação** do rebanho 1 e a do rebanho 2?",
        "A taxa de variação de uma função linear (afim) é o quanto ela aumenta por unidade de tempo:\n- **Rebanho 1:** (125 − 100) / 5 = 25 / 5 = **5 animais por semana**.\n- **Rebanho 2:** (103 − 100) / 12 = 3 / 12 = **0,25 animal por semana**.\n\n**Razão:** 5 / 0,25 = **20**. Resposta **A**.",
        {"B": "15 não sai da razão das taxas; parece vir de uma divisão com os números errados do gráfico.",
         "C": "25/3 é a razão entre os **aumentos** (25 e 3), sem dividir pelos tempos (5 e 12 semanas).",
         "D": "22/7 não corresponde às taxas calculadas.",
         "E": "5/4 não corresponde à razão; mistura a taxa 5 com um denominador errado."},
        "Taxa de variação = **Δy / Δx**. Calcule a de cada reta **separadamente**, cada uma com o seu intervalo de tempo, e só depois divida.",
        [rec("funcao_afim", "correta")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Taxa de variação de funções afins lida no gráfico"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Razão entre taxas de crescimento")],
        "**Objetivo:** obter a taxa de variação de duas funções afins pelo gráfico e compará-las por razão.\n\n**O que facilita:** os pontos estão marcados com coordenadas.\n\n**O que dificulta:** os dois pontos estão em tempos diferentes (5 e 12 semanas); quem divide só os aumentos (25/3) cai em C.\n\n**Dados do INEP:** H20; difícil.\n\n" + SEM_RES,
        "Peça que os alunos escrevam as duas funções (p₁(t) = 100 + 5t e p₂(t) = 100 + 0,25t) e calculem quando cada rebanho chega a 200 animais. A diferença de 20 semanas para 400 semanas mostra o significado prático da razão 20.",
        "A inseminação artificial é muito usada na pecuária brasileira para melhorar a genética e a produtividade dos rebanhos; o Brasil tem um dos maiores rebanhos bovinos do mundo.",
        recp("funcao_afim")),
    "139": mc(
        "Uma colônia tem **dois trilhões e quatrocentos e cinquenta bilhões** de bactérias.\n\nA pergunta: como escrever esse número em notação científica?",
        "Escreva o número por extenso em algarismos:\n- 1 trilhão = 10¹² = 1 000 000 000 000\n- 2 trilhões e 450 bilhões = 2 450 000 000 000\n\nEm notação científica, o primeiro número fica entre 1 e 10: **2,45**. Contando as casas que a vírgula andou (12 casas): **2,45 × 10¹²**. Resposta **D**.",
        {"A": "10⁶ é milhão: 2,45 × 10⁶ seriam 2 milhões e 450 mil.",
         "B": "2,45 × 10⁷ são 24,5 milhões.",
         "C": "10⁹ é bilhão: 2,45 × 10⁹ seriam 2 bilhões e 450 milhões.",
         "E": "10¹⁵ é quatrilhão (mil trilhões); passou três casas do valor certo."},
        "Decore: **mil = 10³, milhão = 10⁶, bilhão = 10⁹, trilhão = 10¹²**. Cada degrau soma 3 no expoente.",
        [rec("notacao_cient", "correta"), rec("escalas", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Notação científica: trilhões e bilhões em potências de 10")],
        "**Objetivo:** escrever um número grande, dado por extenso, em notação científica.\n\n**O que facilita:** é um procedimento direto.\n\n**O que dificulta:** lembrar quantos zeros tem um trilhão; C atrai quem confunde bilhão e trilhão.\n\n**Dados do INEP:** H1; dificuldade mediana.\n\n" + SEM_RES,
        "Jogo rápido: cada aluno recebe um número escrito por extenso tirado de notícias (população mundial, dívida pública, distância Terra-Sol) e precisa convertê-lo para notação científica.",
        "Números enormes aparecem em notícias sobre orçamento público e microbiologia. Estima-se, por exemplo, que o corpo humano abrigue dezenas de trilhões de bactérias, número da mesma ordem que o de células humanas.",
        recp("notacao_cient", "escalas")),
    "140": mc(
        "Os egípcios usavam um sistema de numeração **não posicional** com símbolos para 1 (traço), 10 (arco), 100 (espiral), 1 000 (flor de lótus) e 10 000 (dedo). O número 12 023, por exemplo, é escrito com 1 dedo, 2 flores, 2 arcos e 3 traços.\n\nA pergunta: como representar **2 030**?",
        "Separe 2 030 por ordens:\n- 2 000 = **2 flores de lótus** (2 × 1 000);\n- 0 centena = **nenhuma** espiral;\n- 30 = **3 arcos** (3 × 10);\n- 0 unidade = **nenhum** traço.\n\nA representação é: 2 flores + 3 arcos. Resposta **A**.",
        {"B": "2 flores + 3 espirais = 2 000 + 300 = **2 300**. Trocou o símbolo de 10 pelo de 100.",
         "C": "2 espirais + 3 traços = 200 + 3 = **203**.",
         "D": "2 dedos + 3 espirais = 20 000 + 300 = **20 300**.",
         "E": "2 dedos + 3 flores = 20 000 + 3 000 = **23 000**."},
        "Num sistema **não posicional**, o zero não precisa de símbolo: basta **não desenhar** aquela ordem. Some o valor de cada símbolo.",
        [rec("num_egipcios", "correta")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Sistema de numeração egípcio: aditivo e não posicional")],
        "**Objetivo:** usar as regras de um sistema de numeração aditivo para representar um número.\n\n**O que facilita:** o exemplo com 12 023 mostra como fazer.\n\n**O que dificulta:** quase nada; pelos dados do INEP, uma das questões mais fáceis da prova.\n\n**Dados do INEP:** H1; faixa \"para não zerar\" (a mais fácil da escala).\n\n" + SEM_RES,
        "Compare o sistema egípcio com o romano e com o nosso (posicional). Peça que os alunos escrevam o ano atual nos três sistemas e discutam por que o zero e a posição tornaram as contas muito mais fáceis.",
        "O nosso sistema decimal posicional, com o zero, chegou à Europa pelos árabes, vindo da Índia. Sistemas sem zero, como o egípcio e o romano, tornavam a multiplicação muito trabalhosa.",
        recp("num_egipcios")),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 131 a 140."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão
ASS = {n: f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-ppl-2021/" for n in (131, 132, 135, 136, 137, 138, 139, 140)}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2021 PPL, caderno azul: resolução comentada (Plataforma Assaad)", u, "comentario")
AGF = "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2021-2.php"
novo("agf21", "Física no ENEM PPL 2021: questões com resolução (Projeto Agatha Edu)", AGF, "comentario")

SEM = ("\n\n**Resolução publicada:** não encontrei resolução específica desta questão da reaplicação nas buscas; "
       "a resposta foi conferida por dois caminhos (descritos acima) e bate com o gabarito oficial.")


def fontes(n, *extra):
    return ((ASS[n],) if n in ASS else ()) + extra


F = {
    "131": mc(
        "Em algumas anemias, o sangue tem **esferócitos** (hemácias esféricas) que se rompem mais facilmente em **soluções hipotônicas**; a fragilidade é proporcional ao número de esferócitos. Uma tabela mostra o percentual de **hemólise** (rompimento) de cinco amostras em soluções de NaCl de 1,00% a 0,00%.\n\nA pergunta: qual amostra tem **mais esferócitos**?",
        "Quanto mais esferócitos, mais **frágeis** as hemácias: elas começam a se romper em soluções **pouco** hipotônicas (concentração de NaCl ainda alta).\n\nNa tabela, a **amostra 3** já tem 4% de hemólise em **0,85%** de NaCl (quase isotônica) e 88% em 0,65%, enquanto as outras só começam a romper em 0,65% (amostra 2), 0,60% (amostra 5), 0,55% (amostra 4) ou 0,40% (amostra 1). Resposta **C**.",
        {"A": "A amostra 1 é a **mais resistente**: só começa a romper em 0,40%. Tem menos esferócitos.",
         "B": "A amostra 2 começa a romper em 0,65%, depois da amostra 3.",
         "D": "A amostra 4 só começa a romper em 0,55%.",
         "E": "A amostra 5 começa a romper em 0,60%, ainda depois da amostra 3."},
        "Procure a linha em que a hemólise **começa primeiro** (na concentração de sal mais alta).",
        [rec("ass131", "correta", "Plataforma Assaad")],
        [cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Osmose e fragilidade osmótica de hemácias (esferócitos)")],
        "**Objetivo:** ler uma tabela de experimento e relacionar fragilidade osmótica à hemólise em soluções hipotônicas.\n\n**O que facilita:** a tabela é direta.\n\n**O que dificulta:** entender que a escala vai do mais concentrado para o menos concentrado e que \"romper cedo\" é romper em concentração alta. O aluno que olha onde chega a 100% primeiro também acha a amostra 3.\n\n**Dados do INEP:** H15; o INEP a classifica como \"para não zerar\" (nota 341), a mais fácil da prova.",
        "Mostre o que acontece com uma hemácia em solução isotônica (0,9%), hipotônica e hipertônica. Depois peça que a turma desenhe um gráfico com as cinco amostras da tabela.",
        "O teste de fragilidade osmótica é usado no diagnóstico da esferocitose hereditária, uma anemia genética.",
        recp("ass131"),
        fontes(131)),
    "132": mc(
        "A figura mostra três **componentes harmônicas** (A, B e C) de uma nota musical e a onda resultante, todas na mesma escala. A combinação dá o **timbre** do instrumento.\n\nA pergunta: o que essas componentes têm de **igual**?",
        "Olhando o desenho:\n\n- as três ondas têm a **mesma altura** (mesma **amplitude**);\n- elas têm números diferentes de oscilações no mesmo intervalo: **frequências** e **comprimentos de onda** diferentes;\n- como todas viajam no **mesmo meio** (o ar), têm a mesma **velocidade** de propagação.\n\nResposta **A**: amplitude e velocidade.",
        {"B": "A amplitude é igual, mas as frequências são diferentes: a C oscila muito mais vezes que a A.",
         "C": "A velocidade é igual, mas a frequência não.",
         "D": "A amplitude é igual, mas os comprimentos de onda são diferentes (as ondas \"apertadas\" têm comprimento menor).",
         "E": "Frequência e comprimento de onda são justamente o que **muda** de uma harmônica para outra."},
        "Compare a **altura** das ondas e o **número de oscilações**. E lembre: no mesmo meio, todo som tem a mesma velocidade.",
        [rec("ass132", "correta", "Plataforma Assaad"), rec("agf21", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e comprimento de onda", "Harmônicos de mesma amplitude e velocidade com frequências diferentes"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Superposição de ondas e timbre")],
        "**Objetivo:** ler gráficos de ondas e aplicar v = λ·f.\n\n**O que facilita:** as amplitudes iguais saltam aos olhos.\n\n**O que dificulta:** a velocidade não aparece no desenho; o aluno precisa saber que ela depende do meio.\n\n**Dados do INEP:** H1 (reconhecer características ou propriedades de fenômenos ondulatórios); mediana (nota 671).",
        "Use um aplicativo de afinador ou analisador de espectro no celular: toque a mesma nota em instrumentos diferentes e mostre os harmônicos que mudam o timbre.",
        "Sintetizadores e softwares de música criam timbres somando ondas senoidais, exatamente como a figura da questão.",
        recp("ass132", "agf21"),
        fontes(132, AGF)),
    "133": mc(
        "Um agricultor passou a vender vegetais em **embalagens a vácuo**, o que impede a proliferação dos principais microrganismos que decompõem os alimentos.\n\nA pergunta: por que a embalagem a vácuo impede essa proliferação?",
        "Fazer vácuo é **retirar o ar** da embalagem, e com ele o **oxigênio**. Os principais decompositores de alimentos (muitas bactérias e fungos) são **aeróbios**: precisam de O₂ para respirar e se multiplicar. Sem oxigênio, eles não crescem. Resposta **E**.",
        {"A": "O vácuo retira o ar, não a água; o alimento continua com sua umidade.",
         "B": "A embalagem não altera o pH do alimento.",
         "C": "Evitar perda de nutrientes não impede microrganismos de crescer.",
         "D": "A temperatura depende de onde o alimento é guardado (geladeira ou não), não da embalagem."},
        "Vácuo = sem **ar**. O que há no ar que os decompositores precisam?",
        [rec("decomposicao", "correta"), rec("fungi", "dica")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Embalagem a vácuo e microrganismos aeróbios"),
         cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Respiração aeróbia dos decompositores")],
        "**Objetivo:** relacionar uma técnica de conservação à fisiologia dos microrganismos.\n\n**O que facilita:** \"vácuo\" lembra \"sem ar\".\n\n**O que dificulta:** quase nada. Conferi por dois caminhos: pelo efeito direto (sem O₂, sem respiração aeróbia) e pela eliminação (nenhuma outra alternativa é efeito do vácuo).\n\n**Dados do INEP:** H2 (associar a solução de problemas a desenvolvimentos científicos e tecnológicos); facílima (nota 485)." + SEM,
        "Faça um quadro de métodos de conservação (geladeira, sal, açúcar, vácuo, desidratação, pasteurização) e, para cada um, qual condição do microrganismo é atacada.",
        "Embalagens a vácuo não eliminam todos os riscos: bactérias anaeróbias, como a do botulismo, crescem sem oxigênio, por isso muitos produtos a vácuo precisam de refrigeração.",
        recp("decomposicao", "fungi"),
        fontes(133)),
    "134": mc(
        "Uma rede de hotéis, para reduzir os impactos da lavagem de toalhas, incentivou o reúso e trocou os **surfactantes sintéticos** (detergentes) por **biossurfactantes** (produzidos por microrganismos).\n\nA pergunta: qual a vantagem dos biossurfactantes?",
        "Biossurfactantes são substâncias de origem biológica, em geral **biodegradáveis** e menos tóxicas. Ao chegar ao ambiente com a água da lavagem, são decompostos mais facilmente que muitos detergentes sintéticos, **reduzindo a contaminação por resíduos de limpeza**. Resposta **E**.",
        {"A": "Maciez e durabilidade não são o objetivo ambiental citado no texto.",
         "B": "Quem reduz o consumo de água é o reúso das toalhas, não o tipo de surfactante.",
         "C": "O texto não fala de economia; biossurfactantes nem sempre são mais baratos.",
         "D": "Desinfetar é matar microrganismos; surfactante serve para remover gordura e sujeira."},
        "O texto fala em **impactos ambientais** dos detergentes. Qual alternativa trata disso?",
        [rec("poluicao_nutriente", "analise")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Biossurfactantes biodegradáveis no lugar de detergentes sintéticos"),
         cl(QUI, "Compostos de Carbono", "Óleos e gorduras, sabões e detergentes sintéticos", "Surfactantes e biodegradabilidade")],
        "**Objetivo:** avaliar a vantagem ambiental de um produto de origem biológica.\n\n**O que facilita:** o próprio texto fala dos detergentes \"lançados na natureza\".\n\n**O que dificulta:** B (água) mistura o efeito do reúso com o do produto. Conferi por dois caminhos: pela leitura do objetivo do projeto (reduzir impactos ambientais) e pela propriedade dos biossurfactantes (biodegradáveis).\n\n**Dados do INEP:** H4 (avaliar propostas de intervenção no ambiente); facílima (nota 453)." + SEM,
        "Mostre a espuma em rios poluídos (como o Tietê em Pirapora do Bom Jesus) e discuta a diferença entre detergentes biodegradáveis e não biodegradáveis.",
        "A legislação brasileira exige que os tensoativos aniônicos de detergentes sejam biodegradáveis desde a década de 1990, mas a espuma em rios urbanos mostra que o problema persiste.",
        recp("poluicao_nutriente", "eutrofizacao"),
        fontes(134)),
    "135": mc(
        "Recifes destruídos por poluição e pesca predatória estão sendo recompostos com **cópias feitas em impressoras 3D**, que logo são povoadas por peixes, **algas** e outras espécies.\n\nA pergunta: por que a proliferação das algas é ecologicamente importante?",
        "As algas fazem **fotossíntese**: são **autótrofas**, produzem matéria orgânica a partir de luz, CO₂ e água. Elas são **produtoras**, a **base da cadeia alimentar** marinha, e sustentam os herbívoros, que sustentam os carnívoros. Resposta **A**.",
        {"B": "Algas não são consumidoras; são produtoras.",
         "C": "A variedade de cores existe, mas não é a razão ecológica de sua importância.",
         "D": "Algumas algas produzem mucilagens, mas o papel ecológico central é ser produtor.",
         "E": "Algas não são decompositoras; quem decompõe são bactérias e fungos."},
        "Algas fazem fotossíntese. Que nível trófico isso define?",
        [rec("ass135", "correta", "Plataforma Assaad"), rec("plancton", "dica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Fluxo de energia no ecossistema", "Algas como produtoras na base da cadeia alimentar dos recifes"),
         cl(BIO, "Ecologia e ciências ambientais", "Conservação e recuperação de ecossistemas", "Recifes artificiais impressos em 3D")],
        "**Objetivo:** reconhecer o papel trófico dos produtores.\n\n**O que facilita:** \"autótrofos\" e \"base da cadeia\" são termos clássicos.\n\n**O que dificulta:** E pode atrair quem acha que algas \"comem\" o recife.\n\n**Dados do INEP:** H4; fácil (nota 520).",
        "Monte com a turma uma cadeia alimentar de recife (alga → peixe herbívoro → peixe carnívoro → tubarão) e pergunte o que aconteceria se as algas sumissem.",
        "Os recifes de coral do Brasil, como os de Abrolhos, sofreram branqueamento recorde em ondas de calor marinho recentes.",
        recp("ass135", "plancton", "zona_fotica"),
        fontes(135)),
    "136": mc(
        "Um inseto caminha sobre a superfície de um **prisma reto** ABCDEFGH (base ABCD embaixo, EFGH em cima), passando pelos pontos A – X – Y – G – F – E – X – G – E. O ponto **X** fica na aresta **BF** e o ponto **Y** na aresta **CG**.\n\nA pergunta: qual é a **projeção ortogonal** desse trajeto sobre o plano da base?",
        "Projetar ortogonalmente na base é \"achatar\" o prisma de cima para baixo: cada ponto cai na vertical. Assim: **E → A**, **F e X → B**, **G e Y → C**.\n\nO trajeto vira: A – B – C – C – B – A – B – C – A. Os segmentos que aparecem são **AB**, **BC** e **CA** (este vem do trecho G → E, que é a diagonal do topo). Nenhum trecho cai sobre **CD** ou **DA**.\n\nO desenho certo é o triângulo ABC: lados AB, BC e a diagonal AC. Resposta **D**.\n\n*Observação:* no banco desta prova, a imagem da alternativa D está cortada; a descrição segue a projeção calculada e a resolução da Plataforma Assaad.",
        {"A": "Desenha o retângulo inteiro com a diagonal: inclui os lados CD e DA, por onde o inseto nunca passou (nem na projeção).",
         "B": "Inclui o lado CD, que não faz parte do trajeto projetado.",
         "C": "Retângulo inteiro **sem** a diagonal: esquece o trecho G → E, que se projeta como C → A.",
         "E": "Só AB e BC: também esquece a diagonal vinda de G → E."},
        "Descubra onde **cada ponto** cai na base (E→A, F→B, G→C, X→B, Y→C) e só depois ligue na ordem do trajeto.",
        [rec("ass136", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Projeção ortogonal de trajeto sobre a base de um prisma")],
        "**Objetivo:** visualizar a projeção ortogonal de uma poligonal espacial.\n\n**O que facilita:** prisma reto: cada vértice de cima cai exatamente sobre o de baixo.\n\n**O que dificulta:** acompanhar a sequência de nove pontos e não esquecer o trecho G → E (diagonal), nem inventar o lado CD.\n\n**Dados do INEP:** H6 (interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no plano); mediana (nota 737).\n\n**Problema nos dados:** a figura da alternativa D (Q136_f5) está cortada no banco; ficha feita pela projeção calculada.",
        "Use uma caixa de sapato e um barbante para marcar o trajeto; depois ilumine de cima com a lanterna do celular e observe a sombra no chão.",
        "Projeções ortogonais são a base do desenho técnico (vistas de frente, de cima e de lado) usado em arquitetura e engenharia.",
        recp("ass136"),
        fontes(136)),
    "137": mc(
        "Num mapa com plano cartesiano, o eixo x é a **Avenida A** e o eixo y é a **Rua 1**; o carro está na origem. A Avenida B fica **abaixo** da Avenida A (y negativo) e os quarteirões têm 100 m. O hotel está na **Rua 3**, a **40 m da Avenida A, em direção à Avenida B**.\n\nA pergunta: qual a **ordenada** (coordenada y) do hotel?",
        "A ordenada mede a distância até o eixo x (Avenida A), com sinal: **para cima, positivo; para baixo, negativo**. Como a Avenida B está abaixo, andar 40 m em direção a ela dá **y = −40**. (A abscissa seria 200, pois a Rua 3 está a dois quarteirões da Rua 1, mas a pergunta só pede a ordenada.) Resposta **B**.",
        {"A": "−60 é a distância até a Avenida B contada a partir dela (100 − 40), não a ordenada.",
         "C": "0 seria se o hotel estivesse sobre a Avenida A.",
         "D": "40 esquece o **sinal**: o hotel está do lado da Avenida B, abaixo do eixo x.",
         "E": "60 é a distância até a Avenida B (100 − 40), e ainda sem o sinal."},
        "Ordenada = **y**. Pergunte: o hotel está acima ou abaixo da Avenida A (o eixo x)?",
        [rec("ass137", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Ordenada negativa de um ponto num mapa com eixos")],
        "**Objetivo:** localizar um ponto no plano cartesiano a partir de uma descrição.\n\n**O que facilita:** a figura mostra claramente onde estão as avenidas.\n\n**O que dificulta:** o sinal (D) e a confusão com a distância à Avenida B (A, E).\n\n**Dados do INEP:** H6; fácil (nota 688).",
        "Desenhe a planta do bairro da escola num quadriculado, com a escola na origem, e peça as coordenadas de pontos conhecidos (padaria, praça).",
        "Coordenadas de GPS funcionam com a mesma lógica: latitude negativa ao sul do Equador e longitude negativa a oeste de Greenwich.",
        recp("ass137"),
        fontes(137)),
    "138": mc(
        "Um ciclista dá **20 voltas** num circuito de **800 m**, em três etapas: 5 voltas a **4 m/s**; mais 5 voltas com velocidade **25% maior**; as 10 voltas restantes de novo a **4 m/s**.\n\nA pergunta: quanto o cronômetro marca no final, em segundos?",
        "**Etapa 1:** 5 × 800 = 4.000 m a 4 m/s → **1.000 s**.\n\n**Etapa 2:** 4 m/s + 25% = **5 m/s**; 4.000 m ÷ 5 = **800 s**.\n\n**Etapa 3:** as voltas que faltam: 20 − 10 = **10 voltas** = 8.000 m a 4 m/s → **2.000 s**.\n\n**Total:** 1.000 + 800 + 2.000 = **3.800 s**. Resposta **D**.",
        {"A": "2.600 s = 1.000 + 8.000 ÷ 5: usa 5 m/s também na etapa 3 (conta conferida).",
         "B": "2.800 s = 1.000 + 800 + 1.000: considera só 5 voltas na etapa 3, mas faltam 10 (conferido).",
         "C": "3.000 s = 1.000 + 2.000: esquece a etapa 2 (conferido).",
         "E": "4.000 s = 16.000 ÷ 4: todas as 20 voltas a 4 m/s, ignorando o trecho mais rápido (conferido)."},
        "Calcule o tempo de **cada etapa** (t = d/v) e some. Atenção: a última etapa tem **10** voltas.",
        [rec("ass138", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Aumento de 25% na velocidade"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Tempo por etapa a partir de distância e velocidade média")],
        "**Objetivo:** aplicar porcentagem e a relação distância = velocidade × tempo em etapas.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** perceber que a última etapa tem 10 voltas. Distratores conferidos em Python (2.600; 2.800; 3.000; 4.000).\n\n**Dados do INEP:** H12 (resolver situação-problema que envolva medidas de grandezas); fácil (nota 683).",
        "Organize os dados numa tabela (etapa, voltas, distância, velocidade, tempo) antes de calcular. A tabela evita o erro das 5 voltas na etapa 3.",
        "Ciclocomputadores e relógios esportivos calculam exatamente isso: tempo, distância e velocidade média por trecho (\"parciais\").",
        recp("ass138"),
        fontes(138)),
    "139": mc(
        "O desgaste **D** de um pneu é **proporcional ao número de voltas** que ele dá no chão, com constante **k**. O diâmetro do pneu é **L metros** e a viagem tem **x km**.\n\nA pergunta: qual expressão dá D?",
        "**1. Distância de uma volta:** é o perímetro do pneu: C = π·L (diâmetro × π), em metros.\n\n**2. Distância da viagem em metros:** x km = **1.000·x** m.\n\n**3. Número de voltas:** 1.000x ÷ (πL).\n\n**4. Desgaste:** D = k × voltas = **1.000·k·x / (π·L)**. Resposta **B**.",
        {"A": "500·k·x/(π·L) sai de usar o perímetro 2πL, ou seja, tratar L como **raio** (conta conferida).",
         "C": "1.000·k·x/L esquece o π do perímetro.",
         "D": "1.000·k·x/(π·L²) usa L² no lugar de L: mistura perímetro com área.",
         "E": "4.000·k·x/(π·L²) divide pela **área** do círculo, π(L/2)² = πL²/4, em vez do perímetro (conferido)."},
        "Uma volta do pneu = **perímetro** = π × diâmetro. E converta km para m.",
        [rec("ass139", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Número de voltas de um pneu pelo perímetro da circunferência"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Desgaste proporcional ao número de voltas")],
        "**Objetivo:** montar uma expressão algébrica com perímetro e conversão de unidades.\n\n**O que facilita:** a ideia de \"voltas = distância ÷ perímetro\".\n\n**O que dificulta:** diâmetro versus raio (A) e perímetro versus área (D, E). A e E conferidos algebricamente em Python; D e C são erros de fórmula.\n\n**Dados do INEP:** H12; mediana (nota 771).",
        "Meça com a turma o diâmetro de uma roda de bicicleta e conte quantas voltas ela dá em 10 m. Compare com 10 ÷ (π × diâmetro).",
        "O hodômetro dos carros calcula a distância contando voltas das rodas; trocar o tamanho do pneu altera a leitura.",
        recp("ass139"),
        fontes(139)),
    "140": mc(
        "Um agricultor usava um terreno de **50 m × 240 m** para mudas; cada muda ocupa um retângulo de **10 cm × 20 cm**. Ele passou para um terreno de **100 m × 200 m**, com a mesma regra.\n\nA pergunta: quantas mudas a **mais** ele pode plantar?",
        "**1. Área de cada muda:** 0,10 m × 0,20 m = **0,02 m²**.\n\n**2. Terreno antigo:** 50 × 240 = 12.000 m² → 12.000 ÷ 0,02 = **600.000 mudas**.\n\n**3. Terreno novo:** 100 × 200 = 20.000 m² → 20.000 ÷ 0,02 = **1.000.000 mudas**.\n\n**4. A mais:** 1.000.000 − 600.000 = **400.000**. Resposta **B**.\n\n(As medidas são múltiplos exatos de 10 cm e 20 cm, então a divisão por área vale.)",
        {"A": "100.000 não corresponde à diferença correta; não reproduzi um erro natural que leve a esse valor.",
         "C": "600.000 é o número de mudas do terreno **antigo** (conferido).",
         "D": "1.000.000 é o total do terreno **novo**, não o acréscimo (conferido).",
         "E": "1.600.000 é a **soma** dos dois terrenos (conferido)."},
        "Calcule as mudas de **cada** terreno e faça a **diferença**. Passe 10 cm e 20 cm para metros antes.",
        [rec("ass140", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Quantidade de mudas pela razão entre áreas"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de cm para m")],
        "**Objetivo:** usar área e conversão de unidades para contar objetos.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** a conversão de cm² para m² e o \"a mais\". C, D e E conferidos em Python; A (100.000) sem origem reproduzida.\n\n**Dados do INEP:** H13 (avaliar o resultado de uma medição na construção de um argumento consistente); mediana (nota 754).",
        "Peça que a turma calcule quantos azulejos de 20 cm × 20 cm cabem no piso da sala, medindo-a com trena. A lógica é a mesma.",
        "Viveiros de mudas para reflorestamento planejam a área exatamente assim, com espaçamento fixo por muda.",
        recp("ass140"),
        fontes(140)),
}

salvar(PROVA, F)

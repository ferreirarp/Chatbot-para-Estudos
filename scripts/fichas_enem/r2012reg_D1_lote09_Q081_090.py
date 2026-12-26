#!/usr/bin/env python3
"""ENEM 2012, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 81 a 90
(Ciências da Natureza)."""
from base import cl, mc, salvar
from r2012reg_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (endereços da lista docs/status/listas/descomplica_2012_D1.txt).
# Em todas as 10, a frase "A resposta correta da questão N do primeiro dia do Enem 2012 (caderno azul) é a alternativa X"
# traz o número certo da questão e a letra do gabarito oficial.
registrar("81", "paleontologos-estudam-fosseis-e-esqueletos-de-dinossauros/")
registrar("82", "o-boato-de-que-os-lacres-das-latas-de-aluminio-teriam-um-alto-valor-comercial/")
registrar("83", "aumentar-a-eficiencia-na-queima-de-combustivel-dos-motores-a-combustao-e-reduzir-suas-emissoes/")
registrar("84", "falta-de-conhecimento-em-relacao-ao-que-vem-ser-um-material-radioativo/")
registrar("85", "a-imagem-representa-o-processo-de-evolucao-das-plantas-e-algumas-de-suas-estruturas/")
registrar("86", "osmose-e-um-processo-espontaneo-que-ocorre-em-todos-os-organismos-vivos/")
registrar("87", "a-doenca-de-chagas-afeta-mais-de-oito-milhoes-de-brasileiros-sendo-comum-em-areas-rurais/")
registrar("88", "nossa-pele-possui-celulas-que-reagem-a-incidencia-de-luz-ultravioleta-e-produzem-uma-substancia/")
registrar("89", "quando-colocados-em-agua-os-fosfolipideos-tendem-a-formar-lipossomos/")
registrar("90", "aspartame-e-um-edulcorante-artificial-adocante-dietetico-que-apresenta-potencial-adocante/")

ECO = "Ecologia e ciências ambientais"
ORIG = "Origem e evolução da vida"
IDENT = "Identidade dos seres vivos"
MOL = "Moléculas, células e tecidos"
SAUDE = "Qualidade de vida das populações humanas"
QEN = "Transformações Químicas e Energia"
QAMB = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
QREP = "Representação das transformações químicas"
AGUA = "Água"
MAT = "Materiais, suas propriedades e usos"
TERM = "O calor e os fenômenos térmicos"
ONDAS = "Oscilações, ondas, óptica e radiação"
PROB_AMB = "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar"

F = {
    "81": mc(
        "O texto diz que os estudos de fósseis indicam que os dinossauros foram extintos há cerca de 65 milhões de anos. Uma teoria aceita hoje é a de que um asteroide colidiu com a Terra e formou uma densa nuvem de poeira na atmosfera.\n\nA pergunta: segundo essa teoria, a extinção ocorreu por causa de que modificações no planeta?",
        "A nuvem de poeira **bloqueou a luz do Sol**. Com pouca luz, as plantas e as algas fizeram menos **fotossíntese** e morreram em grande quantidade. Como elas são a base das **cadeias alimentares**, faltou alimento para os herbívoros e, em seguida, para os carnívoros que comiam os herbívoros. A interrupção do **fluxo de energia** nas teias alimentares levou à extinção de muitas espécies, entre elas os dinossauros. Resposta **B**.",
        {"A": "A poeira não altera o código genético dos animais; o problema foi a falta de luz e de alimento.",
         "C": "Bioacumulação é o acúmulo de substâncias tóxicas ao longo da cadeia alimentar; a poeira do impacto não age dessa forma.",
         "D": "A poeira que caiu não secou rios e lagos do planeta inteiro.",
         "E": "A nuvem de poeira não impediu as chuvas no mundo todo; a teoria aponta o bloqueio da luz como causa principal."},
        "O que uma nuvem de poeira bloqueia? Quem depende diretamente disso para produzir alimento?",
        recs("81"),
        [cl(BIO, ECO, "Fluxo de energia no ecossistema", "Fotossíntese como base das teias alimentares"),
         cl(BIO, ORIG, "Teorias de evolução", "Extinção em massa dos dinossauros")],
        prof("81",
             "relacionar o bloqueio da luz solar pela poeira à queda da fotossíntese e ao colapso das teias alimentares.",
             "a ligação entre poeira, menos luz e menos fotossíntese é direta.",
             "C e E usam termos de ecologia (bioacumulação, ciclo hidrológico) que parecem adequados; o aluno precisa ver que a causa principal é a interrupção do fluxo de energia.",
             "A H9 pede compreender a importância do fluxo de energia para a vida, ou da ação de fenômenos que podem alterar esse processo; aqui o passo decisivo é seguir o efeito da falta de luz desde os produtores até os grandes animais."),
        "Desenhe uma teia alimentar do período dos dinossauros e peça que os alunos \"apaguem\" o Sol: o que acontece com cada nível? Quais seres poderiam sobreviver por mais tempo?",
        "A cratera de Chicxulub, no México, é apontada como o local do impacto do asteroide ligado à extinção dos dinossauros.",
        recsp("81"),
        fontes("81")),
    "82": mc(
        "O texto diz que é boato que os lacres das latas de alumínio têm alto valor comercial. Segundo os fabricantes, tirar o anel atrapalha a reciclagem: como a liga do anel tem muito **magnésio**, sem ele o alumínio se oxida mais facilmente no forno. A tabela dá os potenciais padrão de redução: Li⁺/Li −3,05 V; K⁺/K −2,93 V; Mg²⁺/Mg −2,36 V; Al³⁺/Al −1,66 V; Zn²⁺/Zn −0,76 V; Cu²⁺/Cu +0,34 V.\n\nA pergunta: que metais poderiam substituir o magnésio no anel, protegendo o alumínio da oxidação no forno?",
        "O magnésio funciona como **metal de sacrifício**: ele **se oxida no lugar** do alumínio. Para isso, precisa ter **mais tendência a se oxidar** que o alumínio, ou seja, **potencial de redução menor** que o do alumínio (−1,66 V). Na tabela, os metais com potencial menor que −1,66 V são **lítio** (−3,05 V), **potássio** (−2,93 V) e o próprio magnésio (−2,36 V). Zinco e cobre têm potencial maior e não protegeriam o alumínio. Resposta **E**.",
        {"A": "O lítio serve, mas não é o único: o potássio também tem potencial de redução menor que o do alumínio.",
         "B": "O cobre tem o maior potencial de redução: ele se oxida menos que o alumínio e não o protege.",
         "C": "O potássio serve, mas não é o único; e o critério não é estar perto do magnésio, e sim abaixo do alumínio.",
         "D": "Cobre e zinco têm potencial maior que o alumínio; eles se oxidam com menos facilidade, e não com mais."},
        "Para proteger o alumínio, o outro metal deve se oxidar antes dele. Isso corresponde a potencial de redução maior ou menor que −1,66 V?",
        recs("82"),
        [cl(QUI, QEN, "Reação de oxirredução", "Metal de sacrifício e potencial de redução"),
         cl(QUI, QAMB, "Mineração e Metalurgia", "Reciclagem do alumínio")],
        prof("82",
             "usar os potenciais padrão de redução para identificar metais que se oxidam antes do alumínio e podem protegê-lo.",
             "a tabela já está em ordem, e basta comparar com o valor do alumínio.",
             "o aluno precisa entender que menor potencial de redução significa maior tendência a se oxidar; D inverte essa relação.",
             "A H8 pede identificar etapas em processos de reciclagem de recursos naturais, considerando os processos químicos envolvidos; aqui o passo decisivo é explicar, pela oxirredução, por que o anel de magnésio deve ir junto com a lata."),
        "Monte com a turma uma \"escada\" dos potenciais e peça que marquem o alumínio. Pergunte: quem fica abaixo dele (se oxida antes) e quem fica acima?",
        "Campanhas que trocam lacres de latas por cadeiras de rodas ainda circulam em escolas e redes sociais, ligadas a esse mesmo boato.",
        recsp("82"),
        fontes("82")),
    "83": mc(
        "O texto diz que todo fabricante de motores busca aumentar a eficiência da queima de combustível e reduzir a poluição. Uma pesquisa brasileira estuda o plasma, o quarto estado da matéria, que se forma quando a faísca da vela de ignição interage com o combustível e provoca a explosão que faz o motor funcionar.\n\nA pergunta: qual é o fator que limita essa busca por eficiência?",
        "Um motor a combustão é uma **máquina térmica**: transforma parte do calor da queima em trabalho (movimento). A **segunda lei da termodinâmica** diz que nenhuma máquina térmica transforma **todo** o calor em trabalho; parte sempre é perdida para o ambiente (por exemplo, pelo escapamento e pelo radiador). Por isso, o **rendimento nunca chega a 100%**, por melhor que seja a tecnologia. Resposta **B**.",
        {"A": "O esgotamento do combustível fóssil é um problema de recursos, e não um limite à eficiência do motor.",
         "C": "A energia não é \"transferida ao próximo ciclo\"; o limite vem da perda obrigatória de calor em cada ciclo.",
         "D": "O atrito causa perdas e desgaste, mas, mesmo sem atrito, o rendimento continuaria abaixo de 100%.",
         "E": "O plasma da faísca dura um instante e não exige que o motor inteiro passe da temperatura de fusão do aço."},
        "Existe alguma máquina que transforme todo o calor recebido em trabalho? Que lei da física trata disso?",
        recs("83"),
        [cl(FIS, TERM, "Leis da Termodinâmica", "Segunda lei: rendimento menor que 100%"),
         cl(FIS, TERM, "Máquinas térmicas", "Motores a combustão")],
        prof("83",
             "reconhecer que a segunda lei da termodinâmica limita o rendimento de qualquer máquina térmica.",
             "a palavra \"termodinâmica\" na alternativa B combina com motor a combustão e calor.",
             "D atrai porque o atrito realmente causa perdas; o aluno precisa entender que o limite fundamental existe mesmo sem atrito.",
             "A H21 pede utilizar leis físicas para interpretar processos tecnológicos no contexto da termodinâmica; aqui o passo decisivo é aplicar a segunda lei a um motor real e separar o limite teórico das perdas práticas."),
        "Peça que os alunos toquem (com cuidado) o capô de um carro que acabou de rodar ou observem o radiador: o calor que sai ali é energia do combustível que não virou movimento.",
        "Motores elétricos têm rendimento muito maior que motores a combustão, um dos argumentos a favor dos carros elétricos.",
        recsp("83"),
        fontes("83")),
    "84": mc(
        "O texto (revista *Física na Escola*) diz que a falta de conhecimento sobre materiais radioativos e sobre irradiação pode gerar medo e decisões equivocadas. Exemplo: uma companhia aérea se recusou a transportar material médico porque ele tinha certificado de esterilização por irradiação.\n\nA pergunta: por que a decisão da companhia está equivocada?",
        "**Irradiar** um material é expor esse material a uma radiação (por exemplo, raios gama), que mata os microrganismos. Isso é diferente de **contaminar** com material radioativo. A radiação atravessa o objeto e vai embora; o objeto **não guarda a radiação** e **não se torna radioativo**. É como um objeto que passou pelo raio X do aeroporto: depois, não emite raio X. Resposta **A**.",
        {"B": "A alternativa supõe que o material emite radiação e precisa de bloqueio; mas o material irradiado não emite radiação.",
         "C": "Não há contaminação radioativa no material irradiado; a comparação com infecções não se aplica.",
         "D": "O material irradiado não emite radiação nenhuma, nem em baixa intensidade.",
         "E": "Não é preciso esperar: o material deixa de ser atingido pela radiação no momento em que sai da fonte e nunca passou a emiti-la."},
        "Uma mala que passa pelo raio X do aeroporto fica emitindo raio X depois? O que muda entre ser irradiado e ser radioativo?",
        recs("84"),
        [cl(QUI, QEN, "Conceitos fundamentais da radioatividade", "Irradiação não torna o material radioativo"),
         cl(QUI, QEN, "Desintegração radioativa e radioisótopos", "Esterilização por radiação gama")],
        prof("84",
             "diferenciar irradiação (exposição à radiação) de contaminação radioativa.",
             "a comparação com o raio X do aeroporto torna o conceito intuitivo.",
             "B, D e E partem da ideia errada de que o material emite alguma radiação; o aluno precisa ter claro que ele não passa a emitir nada.",
             "A H3 pede confrontar interpretações científicas com interpretações baseadas no senso comum; aqui o passo decisivo é desfazer a confusão popular entre \"irradiado\" e \"radioativo\"."),
        "Faça uma enquete na turma: \"comer um alimento irradiado deixa a pessoa radioativa?\". Depois explique a diferença e refaça a enquete.",
        "A irradiação é usada para esterilizar seringas, luvas e outros materiais médicos descartáveis, e também na conservação de alguns alimentos.",
        recsp("84"),
        fontes("84")),
    "85": mc(
        "A imagem mostra a evolução das plantas a partir de uma alga verde ancestral, com as novidades de cada grupo: briófitas (gametófito dominante, arquegônio); pteridófitas (esporófito dominante, vasos condutores); gimnospermas (sementes aladas, grãos de pólen); angiospermas (flores, frutos).\n\nA pergunta: qual dessas estruturas contribuiu para uma maior diversidade genética?",
        "Diversidade genética aumenta quando há **mistura de genes de indivíduos diferentes**. O **grão de pólen** leva o gameta masculino de uma planta até outra, pelo vento ou por animais, sem precisar de água. Isso permite a **polinização cruzada**: o gameta de uma planta fecunda o de outra, e os descendentes recebem combinações novas de genes. Resposta **C**.",
        {"A": "As sementes aladas espalham os descendentes para longe, mas não misturam genes de indivíduos diferentes.",
         "B": "O arquegônio protege o gameta feminino e o embrião, mas não promove troca de genes entre plantas.",
         "D": "Os frutos protegem e ajudam a dispersar as sementes; a mistura de genes já aconteceu antes, na polinização.",
         "E": "Os vasos condutores transportam água e nutrientes, sem relação com a reprodução."},
        "Qual estrutura leva material genético de uma planta para outra?",
        recs("85"),
        [cl(BIO, IDENT, "Sistemática e as grandes linhas da evolução dos seres vivos", "Evolução das plantas e grão de pólen"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Aspectos genéticos da formação e manutenção da diversidade biológica", "Polinização cruzada e variabilidade genética")],
        prof("85",
             "associar o grão de pólen à polinização cruzada e ao aumento da diversidade genética.",
             "a própria alternativa C menciona \"polinização cruzada\", ideia ligada à troca de genes.",
             "A e D atraem porque sementes e frutos também foram vantagens evolutivas; o aluno precisa separar dispersão de mistura de genes.",
             "A H16 pede compreender o papel da evolução na produção de padrões e na organização taxonômica dos seres vivos; aqui o passo decisivo é relacionar uma novidade evolutiva (o pólen) à variabilidade que alimenta a evolução."),
        "Leve flores e mostre o pólen com uma lupa. Peça que os alunos listem como o pólen chega a outra flor (vento, abelhas, aves) e por que isso mistura genes.",
        "A diminuição das populações de abelhas preocupa cientistas e agricultores, porque elas são responsáveis pela polinização de grande parte das culturas agrícolas.",
        recsp("85"),
        fontes("85")),
    "86": mc(
        "O texto diz que a osmose ocorre em todos os seres vivos e que uma solução de NaCl 0,15 mol/L tem a mesma pressão osmótica que as soluções das células humanas.\n\nA pergunta: o que acontece se uma célula humana for colocada numa solução de NaCl 0,20 mol/L?",
        "Na **osmose**, a **água** atravessa a membrana da célula, indo do meio **menos concentrado** para o **mais concentrado**. A solução de 0,20 mol/L é **mais concentrada** (hipertônica) que o interior da célula (equivalente a 0,15 mol/L). Então a água **sai da célula** para a solução, e a célula murcha. Resposta **E**.",
        {"A": "A osmose é passagem de água pela membrana; não envolve íons grudando na superfície da célula.",
         "B": "Na osmose quem se move é a água; e a membrana não deixa os íons Na⁺ entrarem rapidamente.",
         "C": "Como a água sai, as soluções dentro da célula ficam mais concentradas, e não menos.",
         "D": "Não há saída de Na⁺ da célula; o que sai é água."},
        "Quem passa pela membrana na osmose: a água ou o sal? Ela vai do meio mais concentrado para o menos concentrado ou o contrário?",
        recs("86"),
        [cl(BIO, MOL, "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Osmose em solução hipertônica"),
         cl(QUI, AGUA, "Aspectos qualitativos das propriedades coligativas das soluções", "Pressão osmótica")],
        prof("86",
             "prever o efeito de uma solução hipertônica sobre a célula: saída de água por osmose.",
             "a ideia de que a água vai para onde há mais sal é bastante trabalhada em sala.",
             "B e D atraem quem pensa que o sal é que se move; C exige perceber que, saindo água, a concentração interna aumenta.",
             "A H15 pede interpretar modelos e experimentos para explicar processos biológicos; aqui o passo decisivo é comparar as concentrações dentro e fora da célula e prever o sentido do movimento da água."),
        "Coloque fatias de batata em água pura e em água muito salgada por 30 minutos. Peça que os alunos comparem a firmeza das fatias e expliquem pelo movimento da água.",
        "O soro fisiológico usado em hospitais tem 0,9% de NaCl, concentração próxima de 0,15 mol/L, igual à das células, para não fazê-las murchar nem inchar.",
        recsp("86"),
        fontes("86")),
    "87": mc(
        "O texto diz que a doença de Chagas, comum em áreas rurais, é causada pelo protozoário *Trypanosoma cruzi* e transmitida por insetos chamados barbeiros.\n\nA pergunta: que ação humana sobre o ambiente tem contribuído para o aumento dessa doença?",
        "O barbeiro se alimenta de sangue de animais silvestres (como gambás e roedores) na mata. Com o **desmatamento**, esses animais morrem ou fogem, e o barbeiro perde sua fonte de alimento e seu abrigo. Ele então **migra para perto das casas**, sobretudo as de pau a pique com frestas nas paredes, e passa a picar pessoas e animais domésticos, transmitindo o protozoário. Resposta **E**.",
        {"A": "A doença é transmitida pelo barbeiro (e, mais raramente, por alimentos contaminados com o inseto), e não pelo consumo de carne de animais silvestres.",
         "B": "Não há relação entre adubos químicos e o ciclo reprodutivo do barbeiro.",
         "C": "O protozoário vive no barbeiro e no sangue dos hospedeiros, e não no esgoto; a falta de saneamento está ligada a outras doenças.",
         "D": "O barbeiro não tem larvas aquáticas; ele vive em frestas de paredes e em ninhos de animais."},
        "Onde o barbeiro vivia e de quem se alimentava antes da chegada das pessoas? O que acontece quando a mata é derrubada?",
        recs("87"),
        [cl(BIO, SAUDE, "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Doença de Chagas"),
         cl(BIO, ECO, PROB_AMB, "Desmatamento e doenças transmitidas por vetores")],
        prof("87",
             "relacionar o desmatamento à migração do barbeiro para as moradias humanas e ao aumento da doença de Chagas.",
             "o desmatamento é uma ação humana bem conhecida e a alternativa E explica o mecanismo.",
             "C atrai porque saneamento está ligado a muitas doenças; o aluno precisa saber como a doença de Chagas é transmitida para descartá-la.",
             "A H10 pede analisar perturbações ambientais, prevendo efeitos em sistemas naturais e sociais; aqui o passo decisivo é seguir a cadeia de efeitos do desmatamento até a saúde humana."),
        "Mostre fotos de casas de pau a pique e de alvenaria rebocada. Peça que os alunos expliquem por que a troca da moradia é uma medida de prevenção da doença de Chagas.",
        "Surtos de doença de Chagas por via oral, ligados ao consumo de açaí e caldo de cana contaminados com o barbeiro, foram registrados no Brasil, sobretudo na região Norte.",
        recsp("87"),
        fontes("87")),
    "88": mc(
        "O texto diz que a pele tem células que reagem à luz ultravioleta e produzem melanina, o pigmento do bronzeado. Uma garota tentou se bronzear deitada sob a lâmpada incandescente do quarto por várias horas, sem resultado.\n\nA pergunta: o bronzeamento não ocorreu porque a luz da lâmpada incandescente é de quê?",
        "A melanina é produzida em resposta à luz **ultravioleta**, que tem **alta frequência** (e comprimento de onda curto). A lâmpada incandescente emite principalmente **luz visível e infravermelho** (o calor que ela solta), que têm **frequência mais baixa** que o ultravioleta e não estimulam a produção de melanina. Por isso, a garota não se bronzeou. Resposta **B**.",
        {"A": "Mesmo com intensidade alta, a luz da lâmpada não bronzearia, porque o que importa é a frequência da radiação.",
         "C": "Ter espectro contínuo não impede o bronzeamento; o problema é a faixa de frequências emitida.",
         "D": "A amplitude se relaciona com a intensidade, e não com o tipo de radiação.",
         "E": "É o contrário: o ultravioleta tem comprimento de onda curto, e a lâmpada emite sobretudo radiação de comprimento de onda mais longo."},
        "O bronzeamento depende de qual tipo de radiação? Ela tem frequência maior ou menor que a luz visível e o infravermelho?",
        recs("88"),
        [cl(FIS, ONDAS, "Período, frequência, ciclo", "Espectro eletromagnético: ultravioleta, visível e infravermelho"),
         cl(FIS, ONDAS, "Propagação: relação entre velocidade, frequência e comprimento de onda", "Frequência e efeitos biológicos da radiação")],
        prof("88",
             "relacionar o bronzeamento à radiação ultravioleta, de alta frequência, e reconhecer que a lâmpada incandescente emite radiação de frequência mais baixa.",
             "saber que o bronzeamento vem do ultravioleta já orienta a resposta.",
             "A atrai pelo senso comum (\"a lâmpada é fraca\"); E inverte a relação entre comprimento de onda e frequência.",
             "A H22 pede compreender fenômenos decorrentes da interação entre a radiação e a matéria, com implicações biológicas; aqui o passo decisivo é ligar o efeito biológico (melanina) à faixa de frequência da radiação."),
        "Mostre o espectro eletromagnético e peça que os alunos localizem a radiação do Sol que bronzeia, a luz da lâmpada e o calor que ela emite, ordenando por frequência.",
        "A Anvisa proibiu as câmaras de bronzeamento artificial no Brasil por causa do risco de câncer de pele causado pela radiação ultravioleta.",
        recsp("88"),
        fontes("88")),
    "89": mc(
        "O texto diz que, em água, os fosfolipídios formam lipossomos: estruturas com uma bicamada lipídica que, quando rompidas, se reorganizam em um novo lipossomo. A figura mostra uma esfera formada por duas camadas de fosfolipídios: as \"cabeças\" (bolinhas) ficam voltadas para o meio aquoso de fora e para o meio aquoso de dentro, e as \"caudas\" (traços) ficam escondidas no meio da bicamada.\n\nA pergunta: esse arranjo se deve a que característica dos fosfolipídios?",
        "Cada fosfolipídio tem uma **cabeça polar** (com o grupo fosfato), que se mistura com a água (**hidrofílica**), e duas **caudas apolares** (cadeias de ácidos graxos), que fogem da água (**hidrofóbicas**). Moléculas com essas duas partes são chamadas **anfifílicas**. Na água, elas se arrumam de modo que as cabeças fiquem em contato com a água e as caudas fiquem protegidas no meio da bicamada. Resposta **E**.",
        {"A": "Se fossem inteiramente polares, os fosfolipídios se dissolveriam na água e não formariam a bicamada.",
         "B": "Se fossem inteiramente apolares, não se organizariam com uma face voltada para a água.",
         "C": "Ser anfótero (comportar-se como ácido e como base) é outra propriedade, sem relação com esse arranjo.",
         "D": "As ligações duplas existem em algumas caudas, mas não explicam por que as cabeças ficam voltadas para a água."},
        "Na figura, para onde estão voltadas as \"cabeças\" e onde ficam as \"caudas\"? O que isso diz sobre cada parte da molécula?",
        recs("89"),
        [cl(BIO, MOL, "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Bicamada de fosfolipídios"),
         cl(QUI, MAT, "Polaridade de moléculas", "Moléculas anfifílicas")],
        prof("89",
             "explicar a formação da bicamada de fosfolipídios pela natureza anfifílica da molécula.",
             "a figura mostra claramente duas partes da molécula com posições diferentes em relação à água.",
             "C usa \"anfotérica\", palavra parecida com \"anfifílica\", e pode confundir; o aluno precisa conhecer o significado de cada termo.",
             "A H15 pede interpretar modelos para explicar processos biológicos em qualquer nível de organização; aqui o passo decisivo é ler o modelo do lipossomo e relacioná-lo à estrutura da membrana das células."),
        "Relacione com o detergente: as duas moléculas têm parte polar e parte apolar. Peça que os alunos desenhem uma micela de detergente e um lipossomo e comparem.",
        "As vacinas de RNA mensageiro usam nanopartículas de lipídios, parentes dos lipossomos, para levar o RNA para dentro das células.",
        recsp("89"),
        fontes("89")),
    "90": mc(
        "O texto diz que o aspartame é um adoçante 200 vezes mais doce que o açúcar, com 4 calorias por grama, contraindicado para quem tem fenilcetonúria (doença genética que acumula fenilalanina no organismo). Sua ingestão diária aceitável (IDA) é de 40 mg por kg de massa corporal. Dado: massa molar do aspartame = 294 g/mol.\n\nA pergunta: qual é a quantidade máxima diária recomendada de aspartame, em mol, para uma pessoa de 70 kg?",
        "1) Massa máxima: 40 mg/kg × 70 kg = **2 800 mg = 2,8 g**. 2) Quantidade em mol: 2,8 g ÷ 294 g/mol ≈ **0,0095 mol = 9,5 × 10⁻³ mol**. Resposta **B**.",
        {"A": "1,3 × 10⁻⁴ mol é a quantidade para 1 kg de massa corporal (0,04 g ÷ 294); faltou multiplicar por 70.",
         "C": "4 × 10⁻² é o valor da IDA em gramas por kg (0,04 g/kg), e não a quantidade em mol.",
         "D": "2,6 não corresponde à conta: a massa máxima é 2,8 g, e não 2,6 mol.",
         "E": "823 vem de multiplicar 2,8 g por 294 g/mol, em vez de dividir."},
        "Primeiro, quantos gramas a pessoa de 70 kg pode ingerir? Depois, como transformar gramas em mol usando a massa molar?",
        recs("90"),
        [cl(QUI, QREP, "Grandezas Químicas: massa, volume, mol, massa molar, constante de Avogadro", "Conversão de massa em quantidade de matéria"),
         cl(QUI, QAMB, "Química nos alimentos", "Adoçantes e ingestão diária aceitável")],
        prof("90",
             "calcular a quantidade máxima diária de aspartame, em mol, a partir da IDA e da massa molar.",
             "a conta tem só duas etapas (multiplicar pela massa corporal e dividir pela massa molar).",
             "o aluno precisa converter miligramas em gramas e lidar com notação científica; A e E correspondem a erros comuns nessas etapas.",
             "A H25 pede caracterizar substâncias, identificando implicações biológicas de seu uso; aqui o passo decisivo é transformar o limite de consumo em quantidade de matéria."),
        "Leve rótulos de refrigerantes diet com a quantidade de aspartame por lata. Peça que os alunos calculem quantas latas por dia uma pessoa de 70 kg poderia tomar sem passar da IDA.",
        "Produtos com aspartame trazem no rótulo o aviso \"contém fenilalanina\", por causa das pessoas com fenilcetonúria.",
        recsp("90"),
        fontes("90")),
}

salvar(PROVA, F)

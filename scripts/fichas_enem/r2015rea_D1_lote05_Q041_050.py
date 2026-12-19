#!/usr/bin/env python3
"""ENEM 2015, 2ª aplicação, 1º dia (caderno 9): fichas das questões 41 a 50
(Q41-45 Ciências Humanas; Q46-50 Ciências da Natureza)."""
from base import cl, mc, salvar
from r2015rea_D1_comum import BIO, FIL, FIS, GEO, HIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 19/12/2026).
registrar(41, "de-itabira-trouxe-prendas-diversas-que-ora-te-ofereco-esta-pedra-de-ferro-futuro-aco-brasil/")
registrar(42, "utilidade-escravo-e-semelhante-animal-ambos-prestam-servicos-corporais-para-atender/", AS + "25756")
registrar(43, "autoridades-de-kiribati-arquipelago-oceano-pacifico-formado-por-33-atois-e-uma-ilha-de-coral/", AS + "25769")
registrar(44, "energia-de-fernando-de-noronha-vira-mar-ar-sol-e-ate-lixo-produzido/", AS + "25772")
registrar(45, "falava-se-antes-de-autonomia-da-producao-para-significar-que-uma-empresa/", AS + "25774")
registrar(46, "em-uma-flauta-notas-musicais-possuem-frequencia-e-comprimento-de-onda-lambda-muito-bem-definidos/", AS + "25838",
          AG + "fisica/ondulatoria-2/05-enem-ppl-2015-em-uma-flauta-as-notas-musicais-possuem-frequencias-e-comprimentos-de-onda-l-muito-bem.php")
registrar(47, "durante-aula-um-professor-apresentou-uma-pesquisa-nacional-que-mostrava-que-o-consumo-de-sodio/", AS + "25842")
registrar(48, "o-cladograma-representa-de-forma-simplificada-o-processo-evolutivo-de-diferentes-grupos/", AS + "25844")
registrar(49, "um-eletricista-projeta-um-circuito-com-tres-lampadas-incandescentes-identicas-conectadas/", AS + "25846",
          AG + "fisica/eletricidade-2/09-enem-2015-ppl-um-eletricista-projeta-um-circuito-com-tres-lampadas-incandescentes.php")
registrar(50, "o-uranio-e-um-elemento-cujos-atomos-contem-92-protons-92-eletrons-e-entre-135-e-148-neutrons/", AS + "25848",
          AG + "quimica/estequiometria/09-enem-ppl-2015-o-uranio-e-um-elemento-cujos-atomos-contem-92-protons-92-eletrons-e-entre-135-e-148-neutrons.php")

PROD = "Características e transformações das estruturas produtivas"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
CFIL = "Filosofia: períodos e temas (complemento)"
CGEO = "Geografia: conceitos e população (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
OND = "Oscilações, ondas, óptica e radiação"
ELE = "Fenômenos Elétricos e Magnéticos"
QV = "Qualidade de vida das populações humanas"
IDS = "Identidade dos seres vivos"
EVO = "Origem e evolução da vida"
TQE = "Transformações Químicas e Energia"
REPQ = "Representação das transformações químicas"
ENQ = "Energias Químicas no Cotidiano"

F = {
    "41": mc(
        "Poema \"Confidência do itabirano\", de Carlos Drummond de Andrade: o poeta oferece prendas trazidas de Itabira (uma pedra de ferro, \"futuro aço do Brasil\", um São Benedito de um velho santeiro, um couro de anta) e diz: \"Tive ouro, tive gado, tive fazendas. / Hoje sou funcionário público. / Itabira é apenas uma fotografia na parede. / Mas como dói.\"\n\nA pergunta: o poeta pensa a região como lugar, cheio de afetos. Nesse sentido, o que a evocação poética indica?",
        "O poeta está longe de Itabira e guarda dela objetos e uma \"fotografia na parede\". A cidade aparece como lembrança que ainda dói: é a cidade vivida, carregada de afeto, guardada na memória. A evocação indica a **percepção da cidade como paisagem da memória**. Resposta **D**.",
        {"A": "O poema não fala de natureza resistindo; a pedra de ferro lembra a mineração, que transforma a paisagem.",
         "B": "O poeta fala de perdas (\"tive ouro, tive gado, tive fazendas\"), não de progresso contínuo.",
         "C": "A imagem não é simplesmente positiva: há \"cabeça baixa\" e dor.",
         "E": "O poema não valoriza a ocupação econômica da região; lamenta o que ficou para trás."},
        "Releia os dois últimos versos. Itabira está presente na vida do poeta ou só na lembrança? E essa lembrança é neutra?",
        recs(41),
        [cl(GEO, CGEO, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Lugar e memória afetiva em Drummond"),
         cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Mineração e decadência das elites rurais mineiras")],
        prof(41,
             "reconhecer no poema o conceito geográfico de lugar como espaço de memória e afeto.",
             "o próprio enunciado diz que o poeta pensa a região \"como lugar, pleno de afetos\".",
             "C parece próxima, mas ignora a dor e a perda expressas nos versos; o aluno precisa ler o tom do poema."),
        "Peça que cada aluno traga uma foto ou objeto de um lugar importante da própria vida e escreva um parágrafo sobre ele, ligando ao conceito de lugar.",
        "Itabira continua ligada à mineração de ferro, e o rompimento de barragens de rejeitos em Minas Gerais (Mariana, 2015; Brumadinho, 2019) mostrou como a atividade mineradora marca as cidades e a memória de seus moradores.",
        recsp(41),
        fontes(41)),
    "42": mc(
        "Trecho da *Política* de Aristóteles: a utilidade do escravo é semelhante à do animal; ambos prestam serviços corporais. A natureza faz o corpo do escravo forte e adaptado ao trabalho servil, e o do homem livre ereto, inadequado ao trabalho braçal, mas apto à vida de cidadão.\n\nA pergunta: como o trabalho braçal é considerado na filosofia aristotélica?",
        "Aristóteles compara o escravo ao animal: ambos servem com o corpo. O homem livre, ao contrário, deve dedicar-se à vida de cidadão, que exige o uso pleno da razão (participar da política, deliberar). O trabalho braçal é visto como **atividade que exige força física e uso limitado da racionalidade**. Resposta **C**.",
        {"A": "\"Estado de natureza\" é um conceito dos filósofos modernos (Hobbes, Locke, Rousseau), não de Aristóteles.",
         "B": "Para Aristóteles, a virtude se realiza na vida do cidadão, longe do trabalho braçal.",
         "D": "A vida ativa que Aristóteles valoriza é a política, não o trabalho manual.",
         "E": "O texto não fala de aperfeiçoar o trabalho pela experiência; fala da natureza do corpo do escravo."},
        "O texto compara o escravo a quê? Se o trabalho braçal é coisa de \"corpo forte\", o que fica de fora dele, segundo Aristóteles?",
        recs(42),
        [cl(FIL, CFIL, "Filosofia antiga", "Aristóteles: escravidão natural e trabalho braçal"),
         cl(HIS, CHIS, "Grécia e Roma antigas", "Trabalho e cidadania na Grécia antiga")],
        prof(42,
             "identificar a desvalorização do trabalho braçal na filosofia de Aristóteles.",
             "o texto compara o escravo ao animal e opõe o trabalho braçal à vida de cidadão.",
             "D usa \"vida ativa\", expressão que pode confundir; o aluno precisa saber que, para os gregos, a vida ativa digna é a política."),
        "Discuta com a turma: hoje o trabalho manual ainda é menos valorizado que o intelectual? Compare salários e prestígio de profissões, e relacione com a herança grega.",
        "Debates sobre a valorização do ensino técnico e das profissões manuais no Brasil retomam a velha separação entre trabalho \"do corpo\" e trabalho \"da mente\".",
        recsp(42),
        fontes(42)),
    "43": mc(
        "Notícia do portal Terra (2012): as autoridades de Kiribati, arquipélago do oceano Pacífico formado por 33 atóis e uma ilha de coral, preparam a população para a ideia de ter de deixar o país nas próximas décadas, porque as ilhas podem desaparecer em 50 anos. O governo já fez convênios com a Austrália e a Nova Zelândia para receber seus cidadãos.\n\nA pergunta: a preocupação dos moradores de Kiribati se fundamenta na previsão de quê?",
        "Atóis são ilhas de coral muito baixas, poucos metros acima do mar. Com o aquecimento global, o gelo continental derrete e a água do oceano se dilata, e o nível do mar sobe. Para um país quase todo ao nível do mar, isso significa perder o território. A previsão é a **submersão de terras habitadas, decorrente da elevação do nível do mar**. Resposta **A**.",
        {"B": "Tsunamis são causados por terremotos submarinos, não por mudança no eixo de rotação; e não fariam as ilhas desaparecerem de forma permanente.",
         "C": "Atóis de coral não são vulcões ativos, e o texto fala de desaparecimento gradual, em décadas.",
         "D": "Terremotos não fariam as ilhas sumirem em 50 anos de forma previsível.",
         "E": "Furacões se formam sobre águas quentes; uma redução da temperatura do oceano os enfraqueceria."},
        "O texto diz que as ilhas podem \"desaparecer\" em 50 anos, aos poucos. Que fenômeno global, ligado às mudanças climáticas, faria isso com ilhas muito baixas?",
        recs(43),
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Elevação do nível do mar e países insulares"),
         cl(GEO, CGEO, "População e demografia", "Refugiados climáticos")],
        prof(43,
             "relacionar a ameaça a Kiribati à elevação do nível do mar causada pelo aquecimento global.",
             "o tema é conhecido e o texto fala em desaparecimento gradual das ilhas.",
             "B, C e D usam fenômenos naturais reais do Pacífico (o Círculo de Fogo) e podem atrair quem lembra da região, mas não explicam um desaparecimento lento."),
        "Use um mapa topográfico para mostrar a altitude média de Kiribati e de cidades litorâneas brasileiras, e discuta o conceito de refugiado climático.",
        "Países insulares do Pacífico, como Kiribati e Tuvalu, levam a ameaça da elevação do mar às conferências do clima da ONU, e Tuvalu assinou com a Austrália, em 2023, um acordo que inclui a migração de seus cidadãos.",
        recsp(43),
        fontes(43)),
    "44": mc(
        "Texto da *Folha de S.Paulo* (2012): a energia de Fernando de Noronha virá do mar, do ar, do sol e até do lixo produzido por moradores e visitantes. O projeto de substituição da matriz energética da ilha prevê a troca dos geradores atuais, que consomem 310 mil litros de diesel por mês.\n\nA pergunta: a nova matriz energética do Parque Nacional Marinho de Fernando de Noronha prioriza o quê?",
        "A ilha é um parque nacional marinho, área de proteção ambiental. Os geradores a diesel queimam combustível fóssil, poluem o ar e dependem de transporte de combustível por navio, com risco de vazamentos. Trocar por energia das ondas, do vento, do sol e do lixo prioriza o **uso de fontes limpas, para manter as condições ecológicas da região**. Resposta **B**.",
        {"A": "O objetivo não é aumentar o turismo; o turismo em Noronha é controlado justamente para proteger o ambiente.",
         "C": "Estimular a ocupação permanente seria contrário à proteção do parque, que limita o número de moradores.",
         "D": "O texto fala em trocar a fonte, não em resolver falta de energia.",
         "E": "Reduzir o transporte de diesel é um efeito possível, mas o texto destaca a troca por fontes renováveis num parque nacional."},
        "Noronha é um parque nacional marinho. Por que trocar o diesel por mar, vento e sol seria importante num lugar assim?",
        recs(44),
        [cl(GEO, CGEO, "Fontes de energia e matriz energética", "Fontes renováveis em Fernando de Noronha"),
         cl(GEO, AMB, "Origem e evolução do conceito de sustentabilidade", "Energia limpa em unidades de conservação")],
        prof(44,
             "relacionar a troca da matriz energética de Noronha à conservação ambiental.",
             "o texto cita fontes renováveis e a ilha é parque nacional, o que leva direto a B.",
             "E é verdadeira como consequência secundária e pode atrair quem pensa na logística da ilha."),
        "Peça que a turma pesquise quanto custa e como chega o diesel a uma ilha e compare com as fontes renováveis disponíveis no local.",
        "Fernando de Noronha tem usinas solares e metas de reduzir o uso de combustíveis fósseis, além de regras como a cobrança de taxa de preservação ambiental dos visitantes.",
        recsp(44),
        fontes(44)),
    "45": mc(
        "Texto de Milton Santos (*Por uma outra globalização*): antes se falava em autonomia da produção: a empresa produzia e depois buscava manipular a opinião pela publicidade. Hoje, as empresas hegemônicas produzem o consumidor antes mesmo de produzirem os produtos; a produção do consumidor precede a produção dos bens e serviços.\n\nA pergunta: esse tipo de relação entre produção e consumo pressupõe o quê?",
        "\"Produzir o consumidor\" significa fazer as pessoas desejarem algo antes de o produto existir: pela publicidade, pelo marketing e pela moda, as empresas criam vontades e as transformam em \"necessidades\". Assim, a relação pressupõe a **criação de novas necessidades**. Resposta **C**.",
        {"A": "O texto não fala de renda; mesmo sem mais dinheiro, as pessoas podem ser levadas a desejar novos produtos.",
         "B": "O texto fala de empresas \"hegemônicas\", ou seja, dominantes, não de livre concorrência.",
         "D": "Formar estoques seria produzir antes e vender depois, o contrário do que o texto descreve.",
         "E": "A linha de montagem é uma forma de produzir em massa; o texto trata de criar o consumidor."},
        "Como uma empresa pode \"produzir o consumidor\" antes de produzir o produto? O que ela precisa despertar nas pessoas?",
        recs(45),
        [cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Milton Santos: produção do consumidor e publicidade"),
         cl(GEO, PROD, "Diferentes formas de organização da produção", "Consumismo e criação de necessidades")],
        prof(45,
             "interpretar a ideia de Milton Santos sobre a produção do consumidor como criação de necessidades.",
             "o texto diz claramente que o consumidor é produzido antes do produto.",
             "E e D falam de produção e podem confundir quem não percebe que o texto trata do desejo, não da fábrica."),
        "Analise com a turma o lançamento de um produto (celular, tênis): o que a propaganda dizia antes de ele chegar às lojas? Que \"necessidade\" foi criada?",
        "Influenciadores digitais e anúncios segmentados nas redes sociais são exemplos atuais de como as empresas criam desejos antes de lançar produtos.",
        recsp(45),
        fontes(45)),
    "46": mc(
        "Figura: um tubo de comprimento L, que representa uma flauta, com três padrões de onda estacionária: A, o 1º harmônico (um ventre em cada extremidade e um nó no meio); B, o 2º harmônico (dois nós); C, o 3º harmônico (três nós), com λA > λB > λC.\n\nA pergunta: em função de L, qual é o comprimento de onda do próximo harmônico?",
        "Os desenhos mostram ventres (partes largas) nas duas pontas: é um **tubo aberto**. Entre dois nós (ou dois ventres) vizinhos cabe meio comprimento de onda. Em A há meio λ no tubo: λA = 2L. Em B, um λ inteiro: λB = L. Em C, um λ e meio: λC = 2L/3. A regra é λ = 2L/n. O próximo é o 4º harmônico: λ = 2L/4 = **L/2**. Resposta **C**.",
        {"A": "L/4 sai de achar que o 1º harmônico já tem um comprimento de onda inteiro no tubo (λ = L/n, com n = 4); mas em A cabe só meio comprimento de onda.",
         "B": "L/5 não sai de um erro simples nesse tubo: pela regra λ = 2L/n, corresponderia ao 10º harmônico; nem a regra do tubo fechado (λ = 4L/n, com n ímpar) dá L/5.",
         "D": "L/8 sai de supor que o comprimento de onda cai pela metade a cada harmônico, começando de L (L, L/2, L/4, L/8); mas ele cai como 2L/n (2L, L, 2L/3, L/2).",
         "E": "6L/8 = 3L/4 é maior que λC = 2L/3; o próximo harmônico precisa ter comprimento de onda menor que o anterior, então esse valor não pode estar certo."},
        "Conte quantos \"meios comprimentos de onda\" (fusos) cabem no tubo em A, B e C. Quantos caberão no próximo?",
        recs(46),
        [cl(FIS, OND, "Fenômenos ondulatórios", "Ondas estacionárias e harmônicos em tubo aberto"),
         cl(FIS, OND, "Propagação: relação entre velocidade, frequência e comprimento de onda", "Comprimento de onda dos harmônicos de uma flauta")],
        prof(46,
             "aplicar a relação λ = 2L/n para os harmônicos de um tubo aberto.",
             "a figura mostra os três primeiros harmônicos, e basta continuar o padrão.",
             "o aluno precisa saber que entre dois nós cabe meio comprimento de onda; quem conta um λ inteiro por fuso marca A (L/4), e quem supõe que λ cai pela metade marca D."),
        "Use canudos de comprimentos diferentes ou garrafas com água para mostrar como o comprimento do tubo muda a nota. Desenhe os fusos de 1 a 4 no quadro.",
        "Afinadores digitais em aplicativos de celular medem a frequência das notas e são usados por músicos para afinar instrumentos de sopro e de corda.",
        recsp(46),
        fontes(46)),
    "47": mc(
        "Um professor apresentou uma pesquisa nacional que mostrava que o consumo de sódio pelos adolescentes brasileiros é maior que o recomendado pela Organização Mundial da Saúde e destacou que esse hábito deve ser evitado.\n\nA pergunta: qual doença está associada a esse hábito?",
        "O sódio (presente sobretudo no sal de cozinha e em alimentos industrializados) faz o corpo reter água. Com mais líquido circulando nos vasos, a pressão do sangue nas artérias aumenta. O excesso de sódio é um dos principais fatores de risco para a **hipertensão arterial**. Resposta **D**.",
        {"A": "A obesidade está ligada ao excesso de calorias (açúcares e gorduras) e ao sedentarismo, não ao sódio em si.",
         "B": "A osteoporose é a perda de massa óssea, ligada à falta de cálcio, de vitamina D e ao envelhecimento.",
         "C": "O diabetes tipo II está ligado à resistência à insulina, associada a excesso de peso e de açúcares.",
         "E": "A hipercolesterolemia é o excesso de colesterol no sangue, ligado a gorduras e a fatores genéticos."},
        "O sal faz o corpo reter água. Se há mais líquido dentro dos vasos sanguíneos, o que acontece com a pressão?",
        recs(47),
        [cl(BIO, QV, "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Consumo de sódio e hipertensão arterial"),
         cl(BIO, IDS, "Embriologia, anatomia e fisiologia humana", "Retenção de líquidos e pressão arterial")],
        prof(47,
             "associar o consumo excessivo de sódio à hipertensão arterial.",
             "a relação entre sal e pressão alta é muito divulgada.",
             "as outras alternativas também são doenças ligadas à alimentação; o aluno precisa saber qual nutriente está ligado a cada uma."),
        "Peça que os alunos leiam o rótulo de alimentos industrializados (macarrão instantâneo, salgadinho, embutidos) e calculem quanto do limite diário de sódio cada porção representa.",
        "A rotulagem nutricional frontal, obrigatória no Brasil desde 2022, usa uma lupa para avisar quando o alimento tem alto teor de sódio, açúcar adicionado ou gordura saturada.",
        recsp(47),
        fontes(47)),
    "48": mc(
        "Cladograma de vertebrados com cinco pontos numerados no eixo principal e nos ramos: 1 (antes dos peixes ósseos), 2 (entre peixes ósseos e anfíbios), 3 (entre anfíbios e o ramo de répteis e aves), 4 (no ramo das aves) e 5 (no ramo dos mamíferos). O texto diz que os ovos protegidos por casca rígida permitiram a conquista do ambiente terrestre.\n\nA pergunta: em qual número o cladograma representa o surgimento dessa característica?",
        "O ovo com casca (ovo amniótico) aparece nos répteis, nas aves e nos mamíferos primitivos (os amniotas), mas não nos peixes nem nos anfíbios, cujos ovos sem casca precisam de água. Portanto, ele surgiu depois da separação dos anfíbios e antes da divisão entre répteis, aves e mamíferos: no ponto **3**. Resposta **C**.",
        {"A": "O ponto 1 é anterior aos peixes ósseos; se o ovo com casca surgisse ali, os peixes também o teriam.",
         "B": "O ponto 2 é compartilhado por anfíbios, cujos ovos não têm casca e são postos na água.",
         "D": "O ponto 4 está só no ramo das aves (por exemplo, penas); os répteis também têm ovo com casca, então ele surgiu antes.",
         "E": "O ponto 5 está só no ramo dos mamíferos (por exemplo, pelos e glândulas mamárias)."},
        "Quais grupos do cladograma põem ovos com casca fora da água? O ponto procurado precisa estar antes de todos eles e depois dos anfíbios.",
        recs(48),
        [cl(BIO, IDS, "Sistemática e as grandes linhas da evolução dos seres vivos", "Cladograma de vertebrados e ovo amniótico"),
         cl(BIO, IDS, "Evolução e padrões anatômicos e fisiológicos observados nos seres vivos", "Conquista do ambiente terrestre pelos amniotas")],
        prof(48,
             "localizar no cladograma o surgimento do ovo amniótico.",
             "o enunciado explica a característica; basta saber quais grupos a têm.",
             "B atrai quem lembra que os anfíbios foram os primeiros vertebrados terrestres, sem perceber que eles ainda dependem da água para a reprodução."),
        "Mostre um ovo de galinha aberto com cuidado e identifique casca, membranas, gema e clara; compare com a desova de um sapo.",
        "Descobertas de fósseis de transição entre peixes e tetrápodes, como o *Tiktaalik*, ajudam a entender a passagem dos vertebrados da água para a terra.",
        recsp(48),
        fontes(48)),
    "49": mc(
        "Figura: três lâmpadas idênticas ligadas a uma bateria de tensão constante. A lâmpada 1 fica ligada diretamente aos polos da bateria. As lâmpadas 2 e 3 estão em série, num fio separado, com uma chave. Com a chave aberta, a bateria fornece uma potência X.\n\nA pergunta: com a chave fechada, qual é a potência fornecida pela bateria em função de X?",
        "Seja R a resistência de cada lâmpada e U a tensão da bateria. Chave aberta: só a lâmpada 1 funciona, X = U²/R. Chave fechada: o ramo das lâmpadas 2 e 3 (em série, resistência 2R) fica em paralelo com a lâmpada 1 e recebe a mesma tensão U. A potência desse ramo é U²/(2R) = X/2. Total: X + X/2 = **(3/2)X**. Resposta **C**.",
        {"A": "(2/3)X sai de calcular a resistência equivalente certa (R em paralelo com 2R = 2R/3) e depois achar que a potência é proporcional à resistência; com tensão fixa, a potência é U²/R, inversamente proporcional.",
         "B": "X seria a resposta se o novo ramo não consumisse energia; mas, com a chave fechada, as lâmpadas 2 e 3 acendem.",
         "D": "2X sai de tratar o ramo 2-3 como se fosse uma única lâmpada (resistência R) em paralelo com a lâmpada 1.",
         "E": "3X sai de ligar as lâmpadas 2 e 3 cada uma diretamente na bateria (três lâmpadas em paralelo); na figura elas estão em série."},
        "Com tensão fixa, quem consome mais potência: um ramo de resistência R ou um de resistência 2R? Some as potências dos dois ramos.",
        recs(49),
        [cl(FIS, ELE, "Circuitos elétricos simples", "Associação mista de lâmpadas e potência total"),
         cl(FIS, ELE, "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Potência P = U²/R com tensão constante")],
        prof(49,
             "calcular a potência total de um circuito com ramos em paralelo sob tensão constante.",
             "a lâmpada 1 continua com a mesma potência X; basta somar a do novo ramo.",
             "o erro mais provável é tratar as lâmpadas 2 e 3 como paralelas (E) ou como uma só (D); outro é achar que a potência cresce com a resistência, o que leva a A."),
        "Monte o circuito com pilhas e lâmpadas de lanterna (ou num simulador) e compare o brilho da lâmpada 1 com o das lâmpadas 2 e 3, antes e depois de fechar a chave.",
        "As instalações residenciais são feitas em paralelo para que cada aparelho receba a mesma tensão, e ligar muitos aparelhos ao mesmo tempo aumenta a potência total puxada da rede.",
        recsp(49),
        fontes(49)),
    "50": mc(
        "O ²³⁵U libera 2,35×10¹⁰ kJ/mol na fissão; as pastilhas de urânio enriquecido têm cerca de 3% de ²³⁵U (no minério natural, 0,7%). A queima do carvão é C(s) + O₂(g) → CO₂(g), ΔH = −400 kJ/mol; a massa molar do CO₂ é 44 g/mol.\n\nA pergunta: quantas toneladas de CO₂ deixam de ir para a atmosfera para cada 100 g de pastilhas usadas no lugar do carvão?",
        "1) ²³⁵U em 100 g de pastilhas: 3% de 100 g = 3 g. 2) Quantidade: 3 ÷ 235 mol. 3) Energia: (3 ÷ 235) × 2,35×10¹⁰ = 3×10⁸ kJ. 4) Carvão para a mesma energia: 3×10⁸ ÷ 400 = 7,5×10⁵ mol de C, que formam 7,5×10⁵ mol de CO₂. 5) Massa: 7,5×10⁵ × 44 g = 3,3×10⁷ g = **33 toneladas**. Resposta **D**.",
        {"A": "2,10 t sai de usar 0,7% (o teor do minério natural) e a massa molar do carbono (12 g/mol) em vez da do CO₂: 0,7 g → 1,75×10⁵ mol × 12 g.",
         "B": "7,70 t sai de usar 0,7% de ²³⁵U em vez dos 3% das pastilhas enriquecidas (com 44 g/mol, a conta segue certa a partir daí).",
         "C": "9,00 t sai de usar os 3% corretamente, mas multiplicar pela massa molar do carbono (12 g/mol) em vez da do CO₂ (44 g/mol).",
         "E": "300 t sai de considerar que os 100 g de pastilha são todos ²³⁵U e multiplicar pela massa molar do carbono (12 g/mol)."},
        "Quantos gramas de ²³⁵U há em 100 g de pastilhas com 3%? Siga a cadeia: gramas → mol de U → energia → mol de CO₂ → gramas de CO₂.",
        recs(50),
        [cl(QUI, REPQ, "Cálculos estequiométricos", "Energia da fissão do urânio e CO₂ evitado"),
         cl(QUI, TQE, "Reações de fissão e fusão nuclear", "Comparação entre energia nuclear e queima de carvão"),
         cl(QUI, ENQ, "Vantagens e desvantagens do uso de energia nuclear", "Enriquecimento de urânio e emissões de CO₂")],
        prof(50,
             "encadear porcentagem, mol, energia e estequiometria para comparar a energia nuclear com a do carvão.",
             "o enunciado dá todos os dados e a equação do carvão.",
             "a conta tem muitas etapas e dados que distraem (0,7% e 3%; massa do C e do CO₂). Cada distrator é um desses deslizes: 0,7% leva a B; 12 g/mol leva a C; os dois juntos levam a A."),
        "Proponha que os alunos montem a conta em forma de tabela (grandeza, valor, unidade) e marquem em cada linha qual dado do enunciado foi usado.",
        "A geração nuclear voltou ao debate climático porque não emite CO₂ na operação, mas a destinação do lixo radioativo e o custo das usinas, como Angra 3, seguem em discussão no Brasil.",
        recsp(50),
        fontes(50)),
}

salvar(PROVA, F)

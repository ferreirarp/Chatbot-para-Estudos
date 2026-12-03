#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém (COP 30), 2º dia (caderno 7, azul): fichas das questões 91 a 100."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-2-questao-{n}"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2025-cop30/2dia/enem2025-cop30_2dia.pdf"

novo("obj_belem", "Resolução comentada do 2º dia do ENEM 2025 – COP 30/Belém (Curso Objetivo, PDF)", OBJ, "comentario")
for n in range(91, 101):
    novo(f"mem{n}", f"Resolução da questão {n} do ENEM 2025 Belém (caderno azul)", MEM.format(n=n), "comentario")
W = "https://pt.wikipedia.org/wiki/"
novo("ilha_calor", "Ilha de calor", W + "Ilha_de_calor", "wikipedia")
novo("albedo_bond", "Albedo de Bond", W + "Albedo_de_Bond", "wikipedia")
novo("inundacao_urbana", "Inundação urbana", W + "Inunda%C3%A7%C3%A3o_urbana", "wikipedia")
novo("drenagem_alt", "Sistemas alternativos de drenagem", W + "Sistemas_alternativos_de_drenagem", "wikipedia")
novo("painel_fv", "Painel solar fotovoltaico", W + "Painel_solar_fotovoltaico", "wikipedia")
novo("energia_fv", "Energia solar fotovoltaica", W + "Energia_solar_fotovoltaica", "wikipedia")
novo("dimorfismo", "Dimorfismo sexual", W + "Dimorfismo_sexual", "wikipedia")
novo("selecao_sexual", "Seleção sexual", W + "Selec%C3%A7%C3%A3o_sexual", "wikipedia")
novo("febre_maculosa", "Febre maculosa", W + "Febre_maculosa", "wikipedia")
novo("carrapato_estrela", "Carrapato-estrela (Amblyomma cajennense)", W + "Carrapato-estrela", "wikipedia")
novo("comigo", "Comigo-ninguém-pode", W + "Comigo-ningu%C3%A9m-pode", "wikipedia")
novo("rafide", "Ráfide", W + "R%C3%A1fide", "wikipedia")
novo("leptospira", "Leptospira (bactéria)", W + "Leptospira_(bact%C3%A9ria)", "wikipedia")
novo("musculo_cardiaco", "Músculo cardíaco", W + "M%C3%BAsculo_card%C3%ADaco", "wikipedia")
novo("cardiomiocito", "Cardiomiócito", W + "Cardiomi%C3%B3cito", "wikipedia")
novo("absorbancia", "Absorbância", W + "Absorb%C3%A2ncia", "wikipedia")
novo("espectrofotometria", "Espectrofotometria", W + "Espectrofotometria", "wikipedia")

F = {
    "91": mc(
        "Na cidade, faz mais calor que no campo, e o texto liga isso à **irradiação térmica**: telhados, asfalto e concreto recebem muita radiação do Sol e esquentam. Uma solução proposta é **pintar o telhado de branco**.\n\nA pergunta: por que isso ajuda a deixar a casa mais fresca?",
        "Quando a radiação do Sol chega a uma superfície, parte é **refletida** e parte é **absorvida** (e vira aquecimento). Superfícies **claras refletem muito e absorvem pouco**; superfícies escuras fazem o contrário.\n\nPintando o telhado de branco, a **reflexão aumenta** e a **absorção diminui**. Com menos energia absorvida, o telhado esquenta menos e passa menos calor para dentro da casa. Resposta **D**.",
        {"A": "Capacidade térmica depende da massa e do material (C = m·c). Uma camada fina de tinta não muda isso de forma importante.",
         "B": "A convecção do ar sob o telhado até pode diminuir, mas como **consequência** de o telhado esquentar menos. A causa é a menor absorção.",
         "C": "É a armadilha da questão: a tinta branca **aumenta** a reflexão. Se a reflexão diminuísse, o telhado esquentaria mais.",
         "E": "A condução depende do material e da espessura do telhado, que a pintura praticamente não altera."},
        "Cor clara = **reflete mais e absorve menos**. Cuidado com o verbo da pergunta: aqui ela pede o que a tinta **reduz**.",
        [rec("ilha_calor", "enunciado"), rec("albedo_bond", "C"), rec("mem91", "analise", "Memorize Vestibular"), rec("obj_belem", "correta", "Curso Objetivo")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Transferência de calor e equilíbrio térmico", "Absorção e reflexão da radiação solar por superfícies claras"),
         cl(FIS, "O calor e os fenômenos térmicos", "Aplicações e fenômenos térmicos de uso cotidiano", "Telhado branco e conforto térmico em ilhas de calor")],
        "**Objetivo:** relacionar a cor de uma superfície à absorção de radiação e ao aquecimento.\n\n**O que facilita:** a ideia de que roupa clara esquenta menos no sol é do dia a dia.\n\n**O que dificulta:** a alternativa C usa a palavra certa (reflexão) com o sentido trocado; quem lê rápido marca C. O texto também não deixa claro a que se refere o \"percentual de 95%\", o que pode confundir, mas não é necessário para resolver.\n\n**Dados do INEP:** habilidade H19; dificuldade mediana. Segundo dados divulgados pela Memorize, cerca de 42% acertaram.",
        "Coloque dois termômetros ao sol, um sob papel preto e outro sob papel branco, e anote a temperatura a cada 5 minutos. Depois discuta a relação absorção + reflexão para superfícies opacas.",
        "Telhados frios (pintados de branco ou com materiais refletores) aparecem em planos de adaptação de cidades ao calor extremo. Belém, sede da COP 30, é um bom exemplo de cidade quente onde o tema faz sentido.",
        recp("ilha_calor", "albedo_bond", "obj_belem"),
        (MEM.format(n=91),)),
    "92": mc(
        "O texto conta que a vazão do Rio Tietê, em São Paulo, aumentou muito ao longo do século XX e que, mesmo depois de o rio ser alargado e aprofundado, a cidade **continua tendo enchentes**.\n\nA pergunta: qual causa é comum a esse problema em vários centros urbanos?",
        "Num terreno natural, boa parte da chuva **infiltra no solo**. Na cidade, asfalto, concreto e telhados **impermeabilizam** o chão: a água não infiltra e escorre toda de uma vez para os rios e bueiros. O volume que chega ao rio fica maior e mais rápido do que ele consegue escoar, e ele transborda. Resposta **C**.",
        {"A": "Indústrias podem poluir rios, mas industrialização não é a causa comum das enchentes urbanas.",
         "B": "Transposição desvia água de uma bacia para outra; não é o que acontece nas grandes cidades com enchentes.",
         "D": "Resíduos químicos poluem a água, mas não aumentam o volume que chega ao rio.",
         "E": "Eutrofização é o excesso de nutrientes que causa proliferação de algas; é um problema de qualidade da água, não de enchente."},
        "Enchente urbana: pense no **caminho da chuva**. Se ela não infiltra (solo impermeável), escorre toda para o rio.",
        [rec("inundacao_urbana", "correta"), rec("drenagem_alt", "dica"), rec("mem92", "analise", "Memorize Vestibular")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Impermeabilização do solo urbano e enchentes"),
         cl(BIO, "Ecologia e ciências ambientais", "Exploração e uso de recursos naturais", "Ocupação urbana e ciclo da água")],
        "**Objetivo:** relacionar a urbanização (impermeabilização) ao aumento do escoamento superficial e às enchentes.\n\n**O que facilita:** o tema é muito conhecido e aparece em Geografia também.\n\n**O que dificulta:** os distratores tratam de problemas ambientais reais (poluição, eutrofização), que atraem quem não pensa no volume de água.\n\n**Dados do INEP:** habilidade H10; dificuldade mediana.",
        "Regue dois vasos inclinados, um com terra e outro coberto com plástico, e meça quanta água escorre de cada um. Depois, peça que os alunos mapeiem áreas impermeáveis perto da escola e proponham soluções (jardins de chuva, calçadas permeáveis).",
        "Cidades brasileiras têm investido em \"cidades-esponja\": parques alagáveis, piscinões e pavimentos permeáveis para reduzir enchentes, que ficam mais frequentes com chuvas intensas.",
        recp("inundacao_urbana", "drenagem_alt")),
    "93": mc(
        "O texto explica como funciona a energia solar fotovoltaica: placas com **células de material semicondutor** (como o silício) absorvem luz e liberam elétrons, gerando corrente elétrica.\n\nA pergunta: qual é o principal impacto ambiental quando essas placas são **descartadas**?",
        "Uma placa solar não é só silício: tem vidro, moldura metálica, fios, soldas e, dependendo do tipo, metais como **chumbo** e **cádmio**. Se for jogada no lixo comum, com o tempo essas substâncias podem se soltar e **contaminar o solo** (e a água subterrânea). Por isso as placas precisam ser recicladas. Resposta **A**.",
        {"B": "Silício e os outros materiais das placas não são radioativos.",
         "C": "A placa **absorve** luz; ela não emite radiação ultravioleta, nem em uso nem descartada.",
         "D": "Uma placa jogada fora não aquece o solo de forma relevante.",
         "E": "A fabricação gasta energia, mas o **descarte** da placa não produz gases de efeito estufa de modo importante: seus materiais não são combustíveis orgânicos."},
        "Descarte de eletrônicos (placas, pilhas, celulares) → pense em **metais tóxicos** e **contaminação do solo e da água**.",
        [rec("painel_fv", "correta"), rec("energia_fv", "enunciado"), rec("mem93", "analise", "Memorize Vestibular")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Descarte de painéis fotovoltaicos e contaminação do solo"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química e ambiente", "Resíduos eletrônicos e reciclagem")],
        "**Objetivo:** reconhecer que uma tecnologia \"limpa\" também gera resíduos com impacto ambiental.\n\n**O que facilita:** quatro alternativas descrevem efeitos que uma placa descartada não produz.\n\n**O que dificulta:** o texto só fala do funcionamento, não da composição; o aluno precisa saber que há metais nas placas. A palavra \"radiação\" do texto também atrai para B e C.\n\n**Dados do INEP:** habilidade H12; difícil.",
        "Discuta o ciclo de vida de uma placa solar (extração, fabricação, uso, descarte) e peça que os alunos comparem com o ciclo de vida de uma usina a carvão. A ideia é mostrar que \"renovável\" não quer dizer \"sem impacto\".",
        "Com a expansão rápida da energia solar no Brasil, cresce a preocupação com o destino das placas no fim da vida útil; a reciclagem permite recuperar vidro, alumínio, silício e prata.",
        recp("painel_fv", "energia_fv")),
    "94": mc(
        "Pesquisadores fizeram uma vacina contra o HIV usando **DNA e proteínas recombinantes**. Eles analisaram o **genoma do vírus** no computador (bioinformática) e escolheram uma proteína capaz de induzir anticorpos. A técnica se chama **vacinologia reversa**.\n\nA pergunta: que vantagem ela tem sobre os métodos tradicionais?",
        "Nas vacinas tradicionais, é preciso **cultivar o micro-organismo** em laboratório e depois **enfraquecê-lo ou inativá-lo** (ou inativar sua toxina). Na vacinologia reversa, os cientistas partem do **genoma**: identificam no computador as proteínas que podem servir de antígeno e as produzem por engenharia genética. Assim, não é preciso cultivar nem modificar o agente infeccioso. Resposta **B**.",
        {"A": "Descreve a vacina **atenuada** tradicional (agente vivo e enfraquecido), justamente o que a técnica nova dispensa.",
         "C": "Também é uma vacina tradicional, com micro-organismos modificados. A vacinologia reversa usa proteínas produzidas a partir do genoma.",
         "D": "É o contrário: a vacina nova **usa** proteínas do vírus (produzidas de forma recombinante) como antígeno.",
         "E": "Toxina inativada (toxoide) é o método de vacinas como a antitetânica; não é o caso."},
        "Vacinologia **reversa** = começa pelo **genoma** (no computador) em vez de começar pelo micro-organismo cultivado.",
        [rec("vacina", "correta"), rec("sistema_imune", "dica"), rec("mem94", "analise", "Memorize Vestibular")],
        [cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Vacinologia reversa e proteínas recombinantes"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Antígenos e anticorpos", "Tipos de vacina: atenuada, inativada, toxoide, recombinante")],
        "**Objetivo:** comparar métodos de produção de vacinas e identificar a vantagem de uma técnica baseada em genoma.\n\n**O que facilita:** A, C e E descrevem métodos tradicionais conhecidos.\n\n**O que dificulta:** o termo \"vacinologia reversa\" é pouco conhecido, e o aluno precisa inferir a vantagem a partir da descrição do texto.\n\n**Dados do INEP:** habilidade H11; difícil.",
        "Monte com a turma uma linha do tempo dos tipos de vacina (atenuada, inativada, toxoide, subunidade/recombinante, RNA) com um exemplo de cada. Pergunte, em cada caso, se foi preciso cultivar o micro-organismo.",
        "A vacinologia reversa foi usada para criar a vacina contra o meningococo B. Técnicas baseadas em genoma, como as vacinas de RNA, aceleraram muito a produção de vacinas na pandemia de covid-19.",
        recp("vacina", "vacina_rna", "sistema_imune")),
    "95": mc(
        "O texto observa que, em muitas espécies, **machos e fêmeas são bem diferentes**: em algumas aves, os machos são maiores, têm penas mais coloridas e até \"acessórios\" no corpo.\n\nA pergunta: que conceito biológico é esse?",
        "Diferenças de aparência entre machos e fêmeas da **mesma espécie** (tamanho, cor, ornamentos) recebem o nome de **dimorfismo sexual** (\"duas formas\" ligadas ao sexo). Nas aves, ele costuma surgir por **seleção sexual**: as fêmeas escolhem machos mais vistosos. Resposta **C**.",
        {"A": "Camuflagem é se confundir com o ambiente. Penas chamativas fazem o oposto.",
         "B": "Metamorfose é a mudança de forma durante o desenvolvimento (girino → sapo). Não compara machos e fêmeas.",
         "D": "Divergência evolutiva é a separação de populações em linhagens diferentes ao longo do tempo; o texto fala de uma mesma espécie.",
         "E": "Isolamento reprodutivo impede o cruzamento entre espécies diferentes; machos e fêmeas do texto cruzam entre si."},
        "**Mesma espécie** + diferença entre **macho e fêmea** = dimorfismo sexual.",
        [rec("dimorfismo", "correta"), rec("selecao_sexual", "dica"), rec("mem95", "analise", "Memorize Vestibular")],
        [cl(BIO, "Origem e evolução da vida", "A teoria evolutiva de Charles Darwin", "Seleção sexual e dimorfismo sexual em aves"),
         cl(BIO, "Identidade dos seres vivos", "Evolução e padrões anatômicos e fisiológicos observados nos seres vivos", "Diferenças morfológicas entre machos e fêmeas")],
        "**Objetivo:** reconhecer o conceito de dimorfismo sexual a partir de uma descrição.\n\n**O que facilita:** é uma questão de definição, e os distratores são conceitos bem diferentes.\n\n**O que dificulta:** quase nada; termos evolutivos (divergência, isolamento) podem atrair quem não leu que se trata da mesma espécie.\n\n**Dados do INEP:** habilidade H16; fácil.",
        "Mostre fotos de pares macho/fêmea (pavão, galo-da-serra, leão, besouro-rinoceronte) e peça que os alunos expliquem por que um traço que chama predadores pode se manter: é a hora de apresentar a seleção sexual.",
        "O galo-da-serra, ave da Amazônia, tem machos alaranjados muito vistosos e fêmeas marrons; é um exemplo brasileiro de dimorfismo sexual.",
        recp("dimorfismo", "selecao_sexual")),
    "96": mc(
        "A **febre maculosa** é causada pela bactéria *Rickettsia rickettsii* e transmitida pela **picada do carrapato** *Amblyomma* infectado. Capivaras e cavalos são importantes porque **hospedam os carrapatos**.\n\nA pergunta: que medida ajuda a prevenir a transmissão?",
        "Se a doença chega às pessoas pela picada do carrapato, a prevenção passa por **controlar o carrapato (o vetor)**: reduzir sua população nos animais e nos ambientes, por exemplo com manejo das áreas e controle nos cavalos. Entre as alternativas, só a **D** atua sobre o carrapato. Resposta **D**.",
        {"A": "Tratar os doentes salva vidas, mas não interrompe a transmissão: o carrapato continua no ambiente e o ser humano não é a fonte da infecção.",
         "B": "Telas protegem contra insetos voadores, como mosquitos; carrapatos sobem pelo corpo a partir da vegetação.",
         "C": "Retirar sobras de alimento previne doenças ligadas a ratos e baratas, não ao carrapato.",
         "E": "Fechar reservatórios de água evita criadouros do *Aedes aegypti* (dengue), não de carrapatos."},
        "Em doenças transmitidas por **vetor**, procure a medida que atinge **aquele** vetor. Cada distrator aqui serve para outro bicho (mosquito, rato, *Aedes*).",
        [rec("febre_maculosa", "correta"), rec("carrapato_estrela", "enunciado"), rec("aedes", "E"), rec("mem96", "analise", "Memorize Vestibular")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Febre maculosa: carrapato vetor e prevenção"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Parasitismo e reservatórios animais (capivara, cavalo)")],
        "**Objetivo:** escolher a medida de prevenção adequada a uma doença transmitida por vetor.\n\n**O que facilita:** os distratores são medidas típicas de outras doenças, fáceis de descartar.\n\n**O que dificulta:** muito pouco. A expressão \"controle biológico\" na alternativa correta pode estranhar, porque no dia a dia o controle de carrapatos é feito também com produtos químicos; o ponto central é controlar o vetor.\n\n**Dados do INEP:** habilidade H30; \"para não zerar\" (a categoria mais fácil).",
        "Faça uma tabela com doenças, agente causador, vetor (ou forma de transmissão) e prevenção: febre maculosa, dengue, leptospirose, doença de Chagas, malária. Peça que os alunos achem o padrão \"prevenção = interromper o caminho\".",
        "Casos de febre maculosa aparecem com frequência no noticiário do Sudeste, principalmente em áreas com capivaras perto de rios e parques urbanos.",
        recp("febre_maculosa", "carrapato_estrela")),
    "97": mc(
        "A planta comigo-ninguém-pode surgiu há cerca de **40 milhões de anos** e tem células com \"pequenas agulhas\" de oxalato de cálcio (**ráfides**), liberadas quando os tecidos são danificados. Elas causam intoxicação em pessoas e animais.\n\nA pergunta: que pressão seletiva teria levado ao surgimento dessas estruturas?",
        "As ráfides só agem quando a planta é **machucada**, por exemplo ao ser **mordida ou mastigada**: as agulhas ferem a boca de quem come. Isso é uma **defesa contra herbívoros**. Plantas com ráfides eram menos comidas, sobreviviam mais e deixavam mais descendentes.\n\nE quem eram os herbívoros há 40 milhões de anos? Não podiam ser seres humanos nem animais domésticos, que surgiram muito depois. Os **insetos herbívoros** já existiam e se alimentavam de plantas. Resposta **C**.",
        {"A": "Agulhas que ferem quem morde a planta não ajudam a enfrentar mudanças de temperatura.",
         "B": "Animais domésticos surgiram há poucos milhares de anos, muito depois da origem do grupo da planta.",
         "D": "Mudanças no solo não explicam uma estrutura que só funciona quando a planta é danificada.",
         "E": "O ser humano moderno surgiu há cerca de 300 mil anos; não poderia ter selecionado uma característica de 40 milhões de anos atrás."},
        "Pergunte **para que** serve a estrutura (defesa contra quem come a planta) e **quando** ela surgiu (quem já existia naquela época).",
        [rec("rafide", "correta"), rec("comigo", "enunciado"), rec("selecao_natural", "dica"), rec("mem97", "analise", "Memorize Vestibular")],
        [cl(BIO, "Origem e evolução da vida", "Teoria sintética da evolução", "Pressão seletiva da herbivoria e defesas químicas e mecânicas das plantas"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Herbivoria: insetos e plantas")],
        "**Objetivo:** identificar o agente de seleção natural a partir da função da estrutura e da escala de tempo.\n\n**O que facilita:** o dado \"40 milhões de anos\" elimina B e E.\n\n**O que dificulta:** o texto fala da intoxicação de pessoas e animais domésticos, o que puxa para B e E quem ignora a escala de tempo.\n\n**Dados do INEP:** habilidade H16; dificuldade mediana.",
        "Use a questão para discutir o erro comum de achar que uma característica surgiu \"para\" afetar os seres humanos. Peça exemplos de outras defesas de plantas (espinhos, látex, cafeína, tricomas) e de que herbívoros elas protegem.",
        "A comigo-ninguém-pode é uma das plantas que mais causam intoxicação doméstica em crianças e animais de estimação no Brasil; vale a orientação de mantê-la longe do alcance deles.",
        recp("rafide", "comigo", "selecao_natural")),
    "98": mc(
        "A **leptospirose** é causada por uma bactéria (*Leptospira*) que **entra pela pele e mucosas** quando a pessoa tem contato com água, solo ou alimentos contaminados com **urina de animais infectados**, principalmente **ratos** nas cidades.\n\nA pergunta: que medidas previnem a doença em áreas urbanas?",
        "Duas frentes:\n- **evitar o contato** com água de enchentes e esgoto, onde a urina de rato se espalha;\n- **reduzir os ratos**, dando destino correto ao lixo, que é abrigo e comida para eles.\n\nA alternativa **C** traz exatamente as duas. Resposta **C**.",
        {"A": "Máscara protege contra doenças transmitidas pelo ar; a leptospirose não é respiratória.",
         "B": "Lavar as mãos é bom hábito, mas a bactéria entra pela pele ao contato com água contaminada; e terrenos capinados não são o foco principal.",
         "D": "Água tratada e alimentos protegidos ajudam, mas a alternativa deixa de fora o principal: o contato com água de enchente.",
         "E": "Repelentes são para insetos vetores (mosquitos); a leptospirose não tem vetor que pica."},
        "Leptospirose = **rato + enchente**. A prevenção mexe nos dois: evitar a água contaminada e controlar os ratos (lixo).",
        [rec("leptospira", "correta"), rec("marco_saneamento", "dica"), rec("mem98", "analise", "Memorize Vestibular")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Leptospirose: transmissão pela urina de roedores e prevenção"),
         cl(BIO, "Ecologia e ciências ambientais", "Noções de saneamento básico", "Destino do lixo, enchentes e controle de roedores")],
        "**Objetivo:** associar a forma de transmissão da leptospirose às medidas de prevenção.\n\n**O que facilita:** o texto descreve bem a transmissão (urina de rato, água, pele).\n\n**O que dificulta:** B e D trazem medidas de higiene corretas em geral, mas que não atacam o principal; é preciso escolher a mais completa.\n\n**Dados do INEP:** habilidade H30; facílima.",
        "Relacione a questão à anterior (Q092, enchentes urbanas): impermeabilização → enchente → contato com água contaminada → leptospirose. Peça que os alunos montem esse encadeamento num cartaz.",
        "Depois de grandes enchentes, como as do Rio Grande do Sul em 2024, os casos de leptospirose costumam aumentar, e as autoridades de saúde alertam para o contato com a água e a lama.",
        recp("leptospira", "marco_saneamento")),
    "99": mc(
        "Um pesquisador quer obter **células do músculo cardíaco** (cardiomiócitos) a partir de células-tronco. Ele testou cinco fatores de diferenciação; o quadro mostra, para cada um, o **número de núcleos** e os **componentes mais abundantes** das células obtidas.\n\n(REG = retículo endoplasmático rugoso; REL = retículo endoplasmático liso; FA = filamentos de actina.)\n\nA pergunta: com qual fator ele deve continuar?",
        "Características do cardiomiócito:\n- tem **um ou dois núcleos** (mono ou binucleado);\n- tem **muitas mitocôndrias**, porque o coração trabalha sem parar e gasta muita energia;\n- tem **muitos filamentos de actina** (e miosina), responsáveis pela contração.\n\nO fator **IV** produziu exatamente isso: mono ou binucleada, com mitocôndrias e FA. Resposta **D**.",
        {"A": "O fator I dá células mononucleadas com REG e FA, mas sem mitocôndrias abundantes, essenciais ao trabalho contínuo do coração.",
         "B": "REG e REL abundantes indicam célula que fabrica e secreta substâncias (como as de glândulas), não célula contrátil.",
         "C": "Mitocôndrias e REL, com um ou dois núcleos, lembram células como as do fígado. Falta o que define o músculo: os filamentos contráteis.",
         "E": "Células **multinucleadas** com filamentos contráteis são típicas do músculo **esquelético**, não do cardíaco."},
        "Ligue estrutura e função: **contrai** → filamentos de actina e miosina; **trabalha sem parar** → muitas mitocôndrias. Número de núcleos separa os músculos: esquelético (muitos), cardíaco (1 ou 2), liso (1).",
        [rec("cardiomiocito", "correta"), rec("musculo_cardiaco", "E"), rec("mem99", "analise", "Memorize Vestibular")],
        [cl(BIO, "Moléculas, células e tecidos", "Principais tecidos animais e vegetais", "Tecido muscular estriado cardíaco: núcleos, mitocôndrias e miofilamentos"),
         cl(BIO, "Moléculas, células e tecidos", "Diferenciação celular", "Organelas abundantes conforme a função da célula"),
         cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Diferenciação de células-tronco em cardiomiócitos")],
        "**Objetivo:** reconhecer um tipo celular pelas suas organelas e número de núcleos.\n\n**O que facilita:** o quadro organiza bem as informações.\n\n**O que dificulta:** é preciso saber duas coisas ao mesmo tempo: que o cardiomiócito pode ser binucleado e que tem muitas mitocôndrias. O fator V (multinucleado com FA) atrai quem pensa só em \"músculo\" e esquece de diferenciar o esquelético do cardíaco.\n\n**Dados do INEP:** habilidade H15; difícil.",
        "Monte um quadro comparativo dos três tecidos musculares (esquelético, cardíaco, liso): forma da célula, número e posição dos núcleos, estrias, controle voluntário. Depois peça que os alunos \"identifiquem a célula\" a partir de descrições, como na questão.",
        "Cardiomiócitos obtidos de células-tronco são usados em pesquisas para testar remédios e estudar doenças do coração, e há estudos tentando usá-los para regenerar o músculo após um infarto.",
        recp("cardiomiocito", "musculo_cardiaco")),
    "100": mc(
        "Um perito mediu quanto de radiação uma substância **absorve** em cada comprimento de onda, em três amostras de **mesma concentração** e pH diferentes (5, 9 e 13). O gráfico mostra a **absorbância** (eixo vertical) de 520 nm a 900 nm. O texto lembra que o visível vai de 400 a 700 nm e o infravermelho começa acima de 700 nm.\n\nA pergunta: o que o aumento do pH provoca?",
        "Compare as curvas:\n- **pH 5**: a curva fica sempre baixa (perto de 0,02 a 0,07);\n- **pH 9**: bem mais alta (pico perto de 0,19);\n- **pH 13**: a mais alta no visível (pico perto de 0,26).\n\nNo conjunto, quanto maior o pH, **maior a área sob a curva**, ou seja, mais radiação absorvida. Como radiação carrega energia, a amostra passa a **absorver mais energia**. Resposta **B**.",
        {"A": "O gráfico mostra absorção de luz, não reatividade. Nada ali indica se a substância reage mais ou menos.",
         "C": "Aumentar o pH significa **diminuir** a concentração de H₃O⁺.",
         "D": "No infravermelho (acima de 700 nm), a curva de pH 13 fica **abaixo** da de pH 9 em quase toda a faixa. Então subir o pH de 9 para 13 não aumenta a absorbância ali.",
         "E": "O texto diz que as três amostras têm a **mesma concentração**; a quantidade de moléculas não mudou."},
        "Em gráfico de absorção, compare as curvas **inteiras**, não um ponto só. E confira cada alternativa no gráfico: D parece certa olhando só o trecho do pH 5, mas falha entre pH 9 e 13.",
        [rec("absorbancia", "correta"), rec("espectrofotometria", "enunciado"), rec("mem100", "analise", "Memorize Vestibular")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "pH e mudança no espectro de absorção de uma substância"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura de espectro de absorção (absorbância × comprimento de onda)")],
        "**Objetivo:** interpretar um espectro de absorção e relacionar pH, concentração de H₃O⁺ e absorção de radiação.\n\n**O que facilita:** C e E são eliminadas por conceitos básicos (pH e dado do enunciado).\n\n**O que dificulta:** a alternativa D exige olhar com cuidado o trecho acima de 700 nm, onde as curvas de pH 9 e 13 se cruzam; e a palavra \"energia\" na alternativa correta exige ligar absorbância a energia absorvida.\n\n**Dados do INEP:** habilidade H17; difícil.",
        "Use repolho-roxo como indicador natural: prepare soluções de pH diferentes e mostre que a cor muda. Explique que a cor que vemos é a luz **não absorvida** e que o espectrofotômetro mede justamente quanto de cada cor é absorvido.",
        "A espectrofotometria é usada na perícia criminal, no controle de qualidade de remédios e alimentos e em exames de sangue de rotina, que medem a concentração de substâncias pela cor da amostra.",
        recp("absorbancia", "espectrofotometria")),
}

salvar(PROVA, F)

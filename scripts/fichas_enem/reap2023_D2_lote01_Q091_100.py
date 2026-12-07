#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 91 a 100."""
from base import cl, mc, novo, rec, recp, salvar
from reap2023_D2_comum import BIO, FIS, MEM, PROVA, QUI

novo("planta_carnivora", "Planta carnívora", "https://pt.wikipedia.org/wiki/Planta_carn%C3%ADvora", "wikipedia")
novo("assaad91", "Questão 91 do ENEM 2023 PPL: resolução comentada (Plataforma Assaad)", "https://plataformaassaad.com.br/questao-91-caderno-azul-enem-2023-ppl/", "comentario")
novo("hemacia", "Hemácia", "https://pt.wikipedia.org/wiki/Hem%C3%A1cia", "wikipedia")
novo("transfusao", "Transfusão de sangue", "https://pt.wikipedia.org/wiki/Transfus%C3%A3o_de_sangue", "wikipedia")
novo("alt_sangue", "Alternativas médicas ao sangue (inclui células-tronco)", "https://pt.wikipedia.org/wiki/Alternativas_m%C3%A9dicas_ao_sangue", "wikipedia")
novo("agric_organica", "Agricultura orgânica", "https://pt.wikipedia.org/wiki/Agricultura_org%C3%A2nica", "wikipedia")
novo("adubacao_verde", "Adubação verde", "https://pt.wikipedia.org/wiki/Aduba%C3%A7%C3%A3o_verde", "wikipedia")
novo("tensoativo", "Tensioativo (tensoativo, surfactante)", "https://pt.wikipedia.org/wiki/Tensioativo", "wikipedia")
novo("sds", "Dodecil sulfato de sódio (outro tensoativo aniônico)", "https://pt.wikipedia.org/wiki/Dodecil_sulfato_de_s%C3%B3dio", "wikipedia")
novo("bauxita", "Bauxita", "https://pt.wikipedia.org/wiki/Bauxita", "wikipedia")
novo("bayer", "Processo Bayer", "https://pt.wikipedia.org/wiki/Processo_Bayer", "wikipedia")
novo("hall_heroult", "Processo Hall-Héroult", "https://pt.wikipedia.org/wiki/Processo_Hall-H%C3%A9roult", "wikipedia")
novo("serra_navio", "Serra do Navio (Amapá)", "https://pt.wikipedia.org/wiki/Serra_do_Navio", "wikipedia")
novo("ef_amapa", "Estrada de Ferro Amapá (transporte do manganês da ICOMI)", "https://pt.wikipedia.org/wiki/Estrada_de_Ferro_Amap%C3%A1", "wikipedia")
novo("chuva_acida", "Chuva ácida", "https://pt.wikipedia.org/wiki/Chuva_%C3%A1cida", "wikipedia")
novo("ciclo_enxofre", "Ciclo do enxofre", "https://pt.wikipedia.org/wiki/Ciclo_do_enxofre", "wikipedia")
novo("so2", "Dióxido de enxofre", "https://pt.wikipedia.org/wiki/Di%C3%B3xido_de_enxofre", "wikipedia")
novo("sulfato_amonio", "Sulfato de amônio", "https://pt.wikipedia.org/wiki/Sulfato_de_am%C3%B3nio", "wikipedia")
novo("acidez_solo", "Acidez do solo", "https://pt.wikipedia.org/wiki/Acidez_do_solo", "wikipedia")
novo("irrad_alim", "Irradiação de alimentos", "https://pt.wikipedia.org/wiki/Irradia%C3%A7%C3%A3o_de_alimentos", "wikipedia")
novo("conserv_alim", "Conservação de alimentos", "https://pt.wikipedia.org/wiki/Conserva%C3%A7%C3%A3o_de_alimentos", "wikipedia")
novo("ger_distrib", "Geração distribuída", "https://pt.wikipedia.org/wiki/Gera%C3%A7%C3%A3o_distribu%C3%ADda", "wikipedia")
novo("microgeracao", "Microgeração", "https://pt.wikipedia.org/wiki/Microgera%C3%A7%C3%A3o", "wikipedia")

F = {
    "91": mc(
        "A *Philcoxia minensis* é uma planta de Minas Gerais que vive num **solo pobre**. Ela faz fotossíntese normalmente, mas também **atrai vermes** e os digere com enzimas chamadas **fosfatases**.\n\nA pergunta: que tipo de substância, liberada pelos vermes digeridos, a planta absorve?",
        "A pista está no nome da enzima: **fosfatase** é a enzima que solta o grupo **fosfato** das moléculas orgânicas. O fosfato liberado é um **íon mineral** (sal mineral), justamente o que falta num solo pobre. Plantas carnívoras não \"comem\" para obter energia: a energia vem da fotossíntese. Elas capturam animais para conseguir **nutrientes minerais** (fósforo, nitrogênio). Resposta **C**.",
        {"A": "Glicose é fonte de energia, e a planta já produz a sua pela fotossíntese (o texto diz que a luz chega suficiente às folhas). Além disso, fosfatase não libera glicose.",
         "B": "Aminoácidos saem da digestão de proteínas por **proteases**. O texto cita só fosfatases.",
         "D": "Fosfolipídeos são moléculas da membrana dos vermes; a fosfatase **quebra** essas moléculas e solta o fosfato, não as absorve inteiras.",
         "E": "Ácidos nucleicos (DNA, RNA) são moléculas grandes; a fosfatase atua retirando o fosfato delas. O que a planta aproveita é o fosfato mineral."},
        "Nome de enzima costuma dizer o que ela faz: **fosfat**-ase → mexe com **fosfato**. E lembre: planta carnívora busca **minerais**, não energia.",
        [rec("planta_carnivora", "correta"), rec("mem91", "analise", "Memorize Vestibular"), rec("assaad91", "dica", "Plataforma Assaad")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Planta carnívora obtém fosfato de vermes em solo pobre"),
         cl(BIO, "Moléculas, células e tecidos", "Aspectos gerais do metabolismo celular", "Fosfatases liberam fosfato inorgânico (nutriente mineral)")],
        "**Objetivo:** relacionar a ação de uma enzima (fosfatase) ao nutriente obtido e entender por que plantas carnívoras capturam animais.\n\n**O que facilita:** a palavra \"fosfatases\" no fim do texto.\n\n**O que dificulta:** a ideia de que \"digerir um animal\" serve para obter energia ou proteína, que puxa para glicose e aminoácidos.\n\n**Dados do INEP:** habilidade H28; dificuldade mediana.",
        "Pergunte: \"Por que uma planta que faz fotossíntese precisaria comer?\". Deixe os alunos levantarem hipóteses e depois mostre que as plantas carnívoras vivem em solos pobres em nitrogênio e fósforo. Compare com a adubação: o agricultor faz pelo solo o que a planta carnívora faz pelas presas.",
        "A *Philcoxia minensis* foi descrita como carnívora por pesquisadores brasileiros e ganhou destaque por ser uma das poucas plantas conhecidas que capturam presas **debaixo da terra**. É um exemplo da biodiversidade pouco conhecida dos campos rupestres do Cerrado.",
        recp("planta_carnivora"),
        (MEM.format(n=91), "https://plataformaassaad.com.br/questao-91-caderno-azul-enem-2023-ppl/", "https://quantaaulas.com/enem/questoes/2023-ppl-q091/")),
    "92": mc(
        "A notícia diz que pesquisadores conseguiram **produzir glóbulos vermelhos a partir de células-tronco** e injetá-los com sucesso numa pessoa. Ela \"traz esperança a pessoas com certos tipos sanguíneos\".\n\nA pergunta: por que esse avanço é importante?",
        "Células-tronco podem se transformar em vários tipos de célula. Se forem do **próprio paciente**, é possível fabricar em laboratório (*in vitro*) **hemácias dele mesmo**. Quem tem um tipo sanguíneo raro, que é difícil achar doador compatível, deixaria de **depender de transfusão** de outra pessoa. Resposta **B**.",
        {"A": "Hemorragia interna precisa ser estancada (cirurgia, coagulação). Hemácias repõem o sangue perdido, mas não fecham o vaso que está sangrando.",
         "C": "A alternativa ainda fala em transfusão **entre doador e receptor**. O ganho do avanço é justamente poder dispensar o doador, usando células do próprio paciente.",
         "D": "As células-tronco **dão origem** às hemácias; não ficam no sangue no lugar delas. Quem transporta oxigênio continua sendo a hemácia.",
         "E": "O avanço permite repor hemácias; ele não impede que doenças do sangue se manifestem. A alternativa promete mais do que o texto mostra."},
        "Desconfie de alternativas que prometem demais (\"não manifestação de doenças\"). Fique com a que decorre diretamente do texto.",
        [rec("alt_sangue", "correta"), rec("transfusao", "C"), rec("hemacia", "D"), rec("mem92", "analise", "Memorize Vestibular")],
        [cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Produção de hemácias in vitro a partir de células-tronco"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Grupos sanguíneos, transplantes e doenças autoimunes", "Transfusão e compatibilidade sanguínea")],
        "**Objetivo:** avaliar a aplicação de uma técnica com células-tronco na medicina.\n\n**O que facilita:** B e C são as únicas ligadas à transfusão.\n\n**O que dificulta:** C parece certa (\"menor risco de incompatibilidade\"); o aluno precisa perceber que o maior ganho é **dispensar o doador**. A alternativa E também atrai por soar positiva.\n\n**Dados do INEP:** H29; difícil.",
        "Proponha um debate curto: \"Quais as vantagens de produzir sangue em laboratório?\". Liste com a turma: estoques em bancos de sangue, tipos raros, risco de infecções transmitidas por transfusão. Depois discuta os limites (custo, escala de produção).",
        "Bancos de sangue no Brasil fazem campanhas frequentes porque os estoques caem em feriados e férias. A produção de hemácias em laboratório segue em pesquisa e ainda não substitui a doação.",
        recp("alt_sangue", "transfusao", "hemacia"),
        (MEM.format(n=92),)),
    "93": mc(
        "O texto fala do **café orgânico**: a conversão da lavoura pode levar até três anos, há risco de contaminação no beneficiamento e na venda, e o produtor economiza ao **aproveitar resíduos orgânicos** como adubo. O texto termina dizendo que o sistema tem alta eficiência ligada à **fertilidade do solo**.\n\nA pergunta: qual é uma vantagem do café orgânico?",
        "Na agricultura orgânica, o solo é adubado com **matéria orgânica** (restos de cultura, esterco, compostagem) e protegido com cobertura vegetal, em vez de adubos e agrotóxicos sintéticos. Isso **conserva o solo**: mantém a fertilidade e a vida dele. É o que o texto chama de \"fertilidade do solo das lavouras\". Resposta **A**.",
        {"B": "O texto diz o contrário: os resíduos orgânicos são **aproveitados** (viram adubo), não eliminados.",
         "C": "O texto diz que a conversão pode levar **até três anos**. Isso é uma dificuldade, não um período curto.",
         "D": "O texto liga a produção ao **bom estado nutricional** do produto; nada indica perda de valor nutricional.",
         "E": "O texto cita o **risco** de contaminação durante beneficiamento e comercialização como um ponto de atenção."},
        "Em questões com texto longo, confira cada alternativa contra o texto: várias aqui **contradizem** o que está escrito.",
        [rec("agric_organica", "correta"), rec("adubacao_verde", "B"), rec("mem93", "analise", "Memorize Vestibular")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Aspectos biológicos do desenvolvimento sustentável", "Cafeicultura orgânica e conservação do solo"),
         cl(BIO, "Ecologia e ciências ambientais", "Exploração e uso de recursos naturais", "Aproveitamento de resíduos orgânicos como adubo")],
        "**Objetivo:** identificar, num texto, a vantagem ambiental de uma técnica agrícola.\n\n**O que facilita:** B, C, D e E contradizem diretamente o texto.\n\n**O que dificulta:** quase nada; exige só leitura atenta.\n\n**Dados do INEP:** H30; fácil.",
        "Peça que os alunos montem uma tabela \"agricultura convencional × orgânica\": adubo, controle de pragas, efeitos no solo, custo, tempo. Use rótulos de produtos orgânicos (selo) para discutir certificação.",
        "O Brasil tem selo oficial para produtos orgânicos e a procura por eles cresce, mas o preço ainda é mais alto, como o próprio texto reconhece.",
        recp("agric_organica", "adubacao_verde"),
        (MEM.format(n=93),)),
    "94": mc(
        "O dodecilbenzenossulfonato de sódio é o tensoativo mais comum em detergentes de cozinha. Ele tem três partes: uma **cadeia longa de 12 carbonos** (dodecil) ligada a um **anel benzênico**, um grupo **sulfonato** (–SO₃⁻) e o **íon sódio** (Na⁺).\n\nA pergunta: por que essa substância é um tensoativo?",
        "Um tensoativo precisa ter **duas \"pontas\" com afinidades opostas**:\n- o **sulfonato** (–SO₃⁻) tem carga; é **polar**, interage com a água → parte **hidrofílica**;\n- o **dodecilbenzeno** (cadeia de carbono e anel) é **apolar**, interage com gordura → parte **lipofílica**.\n\nA ponta apolar entra na gordura, a ponta polar fica voltada para a água e a gordura sai em gotinhas (micelas). Resposta **B**.",
        {"A": "Inverte a parte do sulfonato: ele tem carga e é **hidrofílico**, não lipofílico. Além disso, o Na⁺ é só o contraíon; não é ele que dá ação de tensoativo.",
         "C": "O anel benzênico é apolar, mas o grupo sulfonato preso a ele é polar. E uma molécula só lipofílica não seria tensoativo: faltaria a parte que interage com a água.",
         "D": "O Na⁺ é um íon pequeno, só hidrofílico (dissolve-se na água). Não tem parte que interage com gordura.",
         "E": "O dodecilbenzeno é só lipofílico (cadeia de hidrocarboneto). A parte hidrofílica é o sulfonato."},
        "Detergente e sabão = **cabeça polar** (com carga, gosta de água) + **cauda apolar** (cadeia longa de carbono, gosta de gordura). Procure as duas partes na molécula.",
        [rec("tensoativo", "correta"), rec("sds", "dica"), rec("mem94", "analise", "Memorize Vestibular")],
        [cl(QUI, "Compostos de Carbono", "Óleos e gorduras, sabões e detergentes sintéticos", "Estrutura anfifílica do dodecilbenzenossulfonato de sódio"),
         cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Parte polar (sulfonato) e parte apolar (dodecilbenzeno)")],
        "**Objetivo:** reconhecer as partes hidrofílica e lipofílica de um tensoativo.\n\n**O que facilita:** é só aplicar o modelo de sabão/detergente.\n\n**O que dificulta:** o nome longo assusta, e o aluno precisa \"desmontar\" o nome em partes. Muitos atribuem a ação ao Na⁺ (A e D).\n\n**Dados do INEP:** H24; dificílima.",
        "Experimento clássico: água + óleo num frasco transparente, agite e espere separar; depois adicione detergente e agite de novo. Desenhe a micela no quadro com as \"cabeças\" para fora e as \"caudas\" no óleo.",
        "Os detergentes com cadeia linear (como o dodecilbenzenossulfonato linear) substituíram os de cadeia ramificada porque são mais **biodegradáveis**; os antigos formavam espuma persistente em rios.",
        recp("tensoativo", "sds"),
        (MEM.format(n=94),)),
    "95": mc(
        "Um carro tem **200 kg de alumínio**. A bauxita, minério do alumínio, tem **50% em massa de Al₂O₃**. Massas molares: Al = 27 g/mol; O = 16 g/mol.\n\nA pergunta: quanta bauxita é necessária para obter esse alumínio?",
        "**1. Massa molar do Al₂O₃:** 2·27 + 3·16 = 54 + 48 = **102 g/mol**. Em cada 102 g de Al₂O₃ há **54 g de Al**.\n\n**2. Al₂O₃ necessário:** 200 kg × 102/54 ≈ **377,8 kg**.\n\n**3. Bauxita (50% de Al₂O₃):** 377,8 ÷ 0,5 ≈ **755,6 kg ≈ 756 kg**. Resposta **D**.\n\n**Conferindo por outro caminho:** 756 kg de bauxita têm 378 kg de Al₂O₃; 378 × 54/102 ≈ 200 kg de Al. Confere.",
        {"A": "378 kg é a massa de **Al₂O₃ puro** (passo 2). Faltou considerar que a bauxita tem só 50% de óxido.",
         "B": "400 kg = 200 ÷ 0,5: aplica os 50% como se a bauxita tivesse 50% de **alumínio**, esquecendo que o alumínio está combinado com oxigênio no Al₂O₃.",
         "C": "Não encontramos um erro comum que dê 637 kg. O valor é incompatível com a conta: dá 637/200 ≈ 3,2 kg de bauxita por kg de Al, mas o fator correto é (102/54) × 2 ≈ 3,78.",
         "E": "≈1.511 kg sai de usar **27** (um só Al) no lugar de **54** (dois Al) por fórmula: 200 × 102/27 ÷ 0,5 ≈ 1.511 kg. Também é o dobro da resposta certa."},
        "Minério com teor: faça em **duas etapas**. Primeiro, metal → composto (pela fórmula); depois, composto → minério (pela porcentagem).",
        [rec("bauxita", "correta"), rec("mem95", "analise", "Memorize Vestibular"), rec("bayer", "dica"), rec("hall_heroult", "dica")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Massa de minério com teor de 50% de Al₂O₃ para obter alumínio"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Mineração e Metalurgia", "Bauxita como fonte de alumínio")],
        "**Objetivo:** encadear proporção em massa pela fórmula e teor (pureza) do minério.\n\n**O que facilita:** os dados são poucos e diretos.\n\n**O que dificulta:** parar no Al₂O₃ (cai em A, 378 kg) ou esquecer que há **dois** Al por fórmula (cai em E, ≈1.511 kg).\n\n**Dados do INEP:** H25; dificílima. Segundo dados divulgados pelo Memorize (microdados do INEP), cerca de 20% acertaram.",
        "Use a \"regra das duas etapas\" com outros minérios: hematita (Fe₂O₃) → ferro; cassiterita (SnO₂) → estanho. Peça aos alunos que inventem a alternativa-pegadinha de cada etapa esquecida.",
        "O Brasil está entre os grandes produtores de bauxita, com minas no Pará. A reciclagem de latas de alumínio economiza a maior parte da energia gasta para produzir o metal a partir do minério.",
        recp("bauxita", "bayer", "hall_heroult"),
        (MEM.format(n=95),)),
    "96": mc(
        "O texto conta a história da mineração de **manganês na Serra do Navio** (Amapá), de 1945 a 1998: o minério de alto teor foi explorado até se esgotar, só metade da área foi recuperada e a população ficou sem emprego alternativo.\n\nA pergunta: quais impactos socioambientais a extração e o processamento de minérios costumam causar?",
        "A mineração **altera a paisagem**: abre cavas, remove vegetação e solo, deixa pilhas de rejeito (o texto fala da área que precisou ser recuperada). E o **processamento** do minério (britagem, transporte, metalurgia em fornos) **consome muita energia**. Resposta **B**.",
        {"A": "Minério **não é renovável**: o próprio texto conta que a jazida se esgotou. A mineração não renova recursos.",
         "C": "Afetar a água subterrânea pode acontecer, mas \"baixos lucros\" não é impacto socioambiental, e o texto mostra uma exploração que atendeu ao mercado por décadas.",
         "D": "Mercúrio é típico do **garimpo de ouro**, não da mineração de manganês descrita no texto.",
         "E": "O texto diz o oposto: o minério foi lavrado \"para atender às exigências do mercado consumidor\", ou seja, havia demanda."},
        "A alternativa certa precisa ter **as duas partes** verdadeiras. Basta uma parte errada para eliminar.",
        [rec("serra_navio", "correta"), rec("ef_amapa", "E"), rec("mercurio", "D"), rec("mem96", "analise", "Memorize Vestibular")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Mineração e Metalurgia", "Impactos socioambientais da mineração de manganês na Serra do Navio"),
         cl(BIO, "Ecologia e ciências ambientais", "Exploração e uso de recursos naturais", "Recurso não renovável e esgotamento de jazidas")],
        "**Objetivo:** reconhecer impactos ambientais e sociais da mineração.\n\n**O que facilita:** o texto descreve o caso em detalhe.\n\n**O que dificulta:** alternativas com uma parte verdadeira e outra falsa (C, D, E). D atrai porque mercúrio é associado a mineração na Amazônia.\n\n**Dados do INEP:** H26; dificílima.",
        "Mostre imagens de satélite de uma área de mineração antes e depois. Peça que os alunos listem os impactos em três colunas: ambiente, sociedade, economia. Termine discutindo o que é \"recuperação de área degradada\".",
        "Rompimentos de barragens de rejeito, como os de Mariana (2015) e Brumadinho (2019), mostraram o impacto socioambiental extremo da mineração no Brasil.",
        recp("serra_navio", "ef_amapa", "mercurio"),
        (MEM.format(n=96),)),
    "97": mc(
        "A figura mostra o **ciclo do enxofre**: vulcões, oceanos e plantas emitem compostos de enxofre; a queima de **combustíveis fósseis** nas fábricas libera **SO₂**. Esses gases sobem, viram **SO₂/SO₄²⁻** nas nuvens e voltam ao chão com a **chuva**.\n\nA pergunta: qual impacto ambiental vem dessas emissões?",
        "O **SO₂** reage com oxigênio e água na atmosfera e forma **ácido sulfúrico** (H₂SO₄); o sulfato (SO₄²⁻) da figura é a marca disso. A chuva traz esse ácido para o solo, rios e construções: é a **chuva ácida**. A figura mostra exatamente o SO₂/SO₄²⁻ caindo com a chuva. Resposta **C**.",
        {"A": "O efeito estufa é intensificado sobretudo por CO₂, metano e óxido nitroso. Os compostos de enxofre da figura não são os gases relevantes para esse efeito.",
         "B": "Ilhas de calor vêm do asfalto, do concreto e da falta de vegetação nas cidades; não dependem das emissões de enxofre.",
         "D": "O smog fotoquímico se forma pela ação da luz sobre óxidos de nitrogênio e compostos orgânicos voláteis, gerando ozônio no ar baixo. O enxofre não é o protagonista.",
         "E": "A camada de ozônio é destruída principalmente por CFCs (compostos com cloro e flúor), não por compostos de enxofre."},
        "Associe cada poluente a seu impacto: **SO₂ e NOₓ → chuva ácida**; **CO₂ e CH₄ → efeito estufa**; **CFC → camada de ozônio**; **NOₓ + luz → smog fotoquímico**.",
        [rec("chuva_acida", "correta"), rec("ciclo_enxofre", "dica"), rec("so2", "correta"), rec("cfc", "E"), rec("mem97", "analise", "Memorize Vestibular")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "SO₂ e formação de chuva ácida"),
         cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Ciclo do enxofre: fontes naturais e antrópicas")],
        "**Objetivo:** ligar as emissões de enxofre ao impacto ambiental correspondente.\n\n**O que facilita:** a figura mostra SO₂/SO₄²⁻ descendo com a chuva.\n\n**O que dificulta:** confundir os impactos atmosféricos entre si (efeito estufa, ozônio, smog).\n\n**Dados do INEP:** H26; mediana.",
        "Monte com a turma o quadro \"poluente → impacto → solução\" para os quatro problemas atmosféricos das alternativas. Mostre fotos de estátuas de mármore corroídas como evidência de chuva ácida.",
        "A redução do teor de enxofre no diesel brasileiro (o diesel S10) diminuiu as emissões de SO₂ dos veículos, uma medida contra a chuva ácida e contra doenças respiratórias.",
        recp("chuva_acida", "ciclo_enxofre", "so2", "poluicao_atm"),
        (MEM.format(n=97),)),
    "98": mc(
        "O texto explica que a maioria das plantas cresce bem em solo com **pH próximo de 6** (levemente ácido) e que o manejo deve evitar os efeitos ruins do **alumínio**, do manganês e do excesso de ferro. O caso é de um **solo alcalino** (pH acima de 7) que precisa ser corrigido.\n\nA pergunta: que composto pode ser adicionado para baixar o pH?",
        "Para **baixar o pH**, é preciso um sal de **caráter ácido**. O **sulfato de amônio**, (NH₄)₂SO₄, vem de ácido forte (H₂SO₄) e base fraca (NH₃). O íon amônio sofre hidrólise e libera H⁺:\n\nNH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺\n\nAlém de acidificar, ainda fornece **nitrogênio**, um nutriente. Resposta **E**.",
        {"A": "KNO₃ vem de ácido forte (HNO₃) e base forte (KOH): é um sal **neutro**, não muda o pH.",
         "B": "CaCO₃ é o **calcário**: o carbonato reage com H⁺ e **aumenta** o pH. Serve para corrigir solo ácido (calagem), o contrário do que se quer aqui.",
         "C": "Na₃PO₄ vem de base forte e ácido fraco: o fosfato capta H⁺ e o sal é **básico**. Pioraria o solo alcalino.",
         "D": "O Al₂(SO₄)₃ até acidifica (o Al³⁺ sofre hidrólise), mas o texto pede para **minimizar** os efeitos tóxicos do **alumínio**. Adicionar alumínio contraria o manejo descrito."},
        "Sal de ácido forte + base fraca → **ácido**; sal de base forte + ácido fraco → **básico**; forte + forte → **neutro**. E sempre releia as restrições do texto (aqui: nada de alumínio).",
        [rec("sulfato_amonio", "correta"), rec("acidez_solo", "B"), rec("mem98", "analise", "Memorize Vestibular")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Hidrólise do íon amônio acidifica o solo alcalino"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Correção do pH do solo e fertilidade")],
        "**Objetivo:** prever o caráter ácido ou básico de sais por hidrólise e aplicar à correção do solo.\n\n**O que facilita:** o aluno que conhece calagem já descarta o CaCO₃.\n\n**O que dificulta:** dois sais acidificam (D e E); só a leitura da restrição sobre o alumínio decide. Quem associa \"solo\" automaticamente a calcário cai em B.\n\n**Dados do INEP:** H27; dificílima.",
        "Com indicador de repolho roxo, teste soluções de sulfato de amônio, bicarbonato e sal de cozinha. Depois discuta: por que o agricultor do Cerrado usa calcário e o deste texto usaria sulfato de amônio?",
        "A maioria dos solos brasileiros, como os do Cerrado, é **ácida** e recebe calcário. Solos alcalinos são menos comuns no país e aparecem, por exemplo, em áreas do semiárido.",
        recp("sulfato_amonio", "acidez_solo"),
        (MEM.format(n=98),)),
    "99": mc(
        "O texto explica a **irradiação de alimentos**: expor alimentos a uma dose controlada de **radiação ionizante**. Ele afirma que isso **não aumenta a radioatividade** do alimento, **mata insetos, bactérias, fungos e leveduras** e pode **retardar o amadurecimento** de frutas.\n\nA pergunta: o que se pode concluir do texto?",
        "Se a radiação elimina os microrganismos e insetos que estragam o alimento, ele **dura mais**. É a conclusão direta do texto: a irradiação contribui para a **melhor conservação**. Resposta **E**.",
        {"A": "O texto diz que a irradiação **retarda** a maturação; as frutas demoram mais, não menos, para apodrecer.",
         "B": "O texto afirma que o processo **não aumenta** a radioatividade normal do alimento. O alimento é exposto à radiação, mas não passa a emiti-la.",
         "C": "O texto diz que o alimento pode estar **embalado ou a granel**.",
         "D": "O texto diz que a radiação **mata** esses organismos; o alimento não fica mais sensível a eles."},
        "Ser **irradiado** não é o mesmo que ficar **radioativo**: a radiação atravessa o alimento e vai embora, como a luz que bate numa parede.",
        [rec("irrad_alim", "correta"), rec("conserv_alim", "dica"), rec("mem99", "analise", "Memorize Vestibular")],
        [cl(QUI, "Transformações Químicas e Energia", "Conceitos fundamentais da radioatividade", "Radiação ionizante na conservação de alimentos"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química nos alimentos", "Irradiação elimina microrganismos e retarda a maturação")],
        "**Objetivo:** interpretar um texto sobre aplicação tecnológica da radiação.\n\n**O que facilita:** todas as erradas contradizem o texto.\n\n**O que dificulta:** o mito de que alimento irradiado fica radioativo (B).\n\n**Dados do INEP:** H22; facílima.",
        "Discuta o mito \"irradiado = radioativo\" com a analogia do raio X: quem faz radiografia não sai emitindo radiação. Mostre o símbolo usado em embalagens de alimentos irradiados.",
        "A irradiação de alimentos é regulamentada no Brasil pela Anvisa; especiarias estão entre os produtos em que a técnica costuma ser usada para controlar microrganismos e pragas.",
        recp("irrad_alim", "conserv_alim"),
        (MEM.format(n=99),)),
    "100": mc(
        "Casas e empresas instalam **aerogeradores** e **painéis solares** (microgeração) ligados à rede pública. O fluxograma mostra a energia saindo da microgeradora, passando pelo medidor e indo para a unidade consumidora; o excedente vai para a rede, e a rede supre o que faltar.\n\nA pergunta: qual vantagem **técnica** isso traz para a concessionária?",
        "Usinas grandes ficam longe dos consumidores, e a energia percorre **linhas de transmissão** longas. Nos fios, parte da energia vira calor (efeito Joule: P = R·i²), e quanto maior a distância, maior a resistência e a **perda**. A microgeração produz energia **perto de onde é consumida**, e menos energia precisa viajar longas distâncias. Resposta **A**.",
        {"B": "Painéis solares produzem mais ao meio-dia, e a demanda costuma ter pico no início da noite. Não há sincronização garantida.",
         "C": "Mesmo com microgeração em todas as casas, a rede continua necessária (à noite, sem vento, para receber excedentes). E \"precisar menos da rede\" não é vantagem técnica para quem opera a rede.",
         "D": "O texto trata de microgeração **eólica ou fotovoltaica**, não de termoelétricas.",
         "E": "Diminuir a dependência de grandes parques eólicos não é o ganho técnico descrito; o benefício está na distância entre geração e consumo."},
        "Geração **perto do consumo** = menos fio = menos perda por efeito Joule. Essa é a ideia central da geração distribuída.",
        [rec("ger_distrib", "correta"), rec("microgeracao", "dica"), rec("mem100", "analise", "Memorize Vestibular")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Efeito Joule", "Perdas na transmissão de energia a longa distância"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Microgeração distribuída integrada à rede pública")],
        "**Objetivo:** reconhecer a vantagem técnica da geração distribuída.\n\n**O que facilita:** o fluxograma mostra a geração dentro da própria unidade consumidora.\n\n**O que dificulta:** é preciso ligar a ideia de distância às perdas na transmissão, o que o texto não diz explicitamente; as outras alternativas parecem vantagens econômicas ou ambientais.\n\n**Dados do INEP:** H23; classificada como \"impossível\" (nota 789), a mais difícil deste início de prova.",
        "Mostre um mapa do sistema interligado nacional, com usinas longe dos centros consumidores. Calcule com os alunos a perda P = R·i² num fio e discuta por que a transmissão usa alta tensão (menor corrente, menor perda).",
        "A geração distribuída solar cresceu muito no Brasil nos últimos anos, e o Marco Legal da Geração Distribuída (Lei 14.300/2022) mudou as regras de compensação de créditos.",
        recp("ger_distrib", "microgeracao"),
        (MEM.format(n=100),)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2026/dia-2-questao-{n}"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2026-dia-2/"
ASSP = "https://plataformaassaad.com.br/?p={p}"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2026/segundo-dia/"
TM = "https://www.todamateria.com.br/gabarito-enem-2026-prova-ciencias-da-natureza-correcao-extraoficial/"
WP = "https://pt.wikipedia.org/wiki/"

novo("tm_cn", "Resolução comentada de Ciências da Natureza do ENEM 2026 (Toda Matéria)", TM, "comentario")
for n in (101, 103, 105, 106, 107, 108):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (caderno azul)", MEM.format(n=n), "comentario")
for n in (101, 103, 107):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASS.format(n=n), "comentario")
novo("ass102", "Questão 102 resolvida e comentada (caderno azul)", ASSP.format(p=86334), "comentario")
novo("ass104", "Questão 104 resolvida e comentada (caderno azul)", ASSP.format(p=86336), "comentario")
novo("ass109", "Questão 109 resolvida e comentada (caderno azul)", ASSP.format(p=86341), "comentario")
novo("ass110", "Questão 110 resolvida e comentada (caderno azul)", ASSP.format(p=86342), "comentario")
novo("des102", "Questão 102 do caderno azul (Descomplica)", DES + "do-ponto-de-vista-ambiental-qual-aspecto-pode-ser-considerad/", "comentario")
novo("des104", "Questão 104 do caderno azul (Descomplica)", DES + "ao-pressionar-a-primeira-corda-de-forma-que-a-sua-parte-osci/", "comentario")
novo("des109", "Questão 109 do caderno azul (Descomplica)", DES + "o-trecho-possibilidades-trazidas-a-sua-presenca-na-citacao-r/", "comentario")
novo("des110", "Questão 110 do caderno azul (Descomplica)", DES + "em-quais-especies-presentes-na-atmosfera-e-na-litosfera-resp/", "comentario")
novo("vw102", "ENEM 2026: vantagem ambiental da cana e do etanol (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/enem-2026-2o-dia-biologia-vantagem-ambiental-da-cana-e-do-etanol/amp/", "comentario")
novo("vw110", "ENEM 2026: questão sobre o ciclo do nitrogênio (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/enem-2026-cobra-questao-sobre-ciclo-do-nitrogenio-confira/amp/", "comentario")
novo("vdw", "Forças de van der Waals", WP + "For%C3%A7as_de_Van_der_Waals", "wikipedia")
novo("interacao_mol", "Interação molecular", WP + "Intera%C3%A7%C3%A3o_molecular", "wikipedia")
novo("supramolecular", "Química supramolecular", WP + "Qu%C3%ADmica_supramolecular", "wikipedia")
novo("milho_gm", "Milho geneticamente modificado (milho Bt)", WP + "Milho_geneticamente_modificado", "wikipedia")
novo("escala_diat", "Escala diatônica (frequência e comprimento da corda)", WP + "Escala_diat%C3%B4nica", "wikipedia")
novo("harmonico", "Harmônico", WP + "Harm%C3%B4nico", "wikipedia")
novo("transester", "Transesterificação", WP + "Transesterifica%C3%A7%C3%A3o", "wikipedia")
novo("glicerol", "Glicerol", WP + "Glicerina", "wikipedia")
novo("en_nuclear", "Energia nuclear", WP + "Energia_nuclear", "wikipedia")
novo("esp_indicadora", "Espécie indicadora (bioindicador)", WP + "Esp%C3%A9cie_indicadora", "wikipedia")
novo("diag_fase", "Diagrama de fase", WP + "Diagrama_de_fase", "wikipedia")
novo("ponto_triplo", "Ponto triplo", WP + "Ponto_triplo", "wikipedia")
novo("sublimacao", "Sublimação", WP + "Sublima%C3%A7%C3%A3o", "wikipedia")
novo("fixacao_n", "Fixação de nitrogênio", WP + "Fixa%C3%A7%C3%A3o_de_nitrog%C3%AAnio", "wikipedia")
novo("nox", "Estado de oxidação (Nox)", WP + "Estado_de_oxida%C3%A7%C3%A3o", "wikipedia")

F = {
    "101": mc(
        "Cientistas criaram uma molécula que imita o colágeno no crescimento dos ossos. A figura divide a molécula em três regiões:\n- **I:** uma longa cadeia de carbono e hidrogênio (parte **alquílica, apolar**);\n- **II:** um trecho de aminoácidos com grupos polares, inclusive um fosfato;\n- **III:** a ponta, com grupos que têm carga ou fazem ligações de hidrogênio (guanidina, ácido carboxílico, OH).\n\nO texto diz que, **primeiro**, as moléculas se juntam por **interações apolares**, formando um tubo. Só depois outros grupos interagem com o cálcio e as células.\n\nA pergunta: que interação acontece no **início** do processo?",
        "A pista está no próprio texto: \"inicialmente, essas moléculas se autoagrupam por **interações apolares**\". A única parte apolar da molécula é a **cadeia alquílica da região I**, que é hidrofóbica (foge da água). As caudas de várias moléculas se juntam umas às outras por **interações de van der Waals** (dipolo instantâneo–dipolo induzido), e as partes polares ficam voltadas para fora, formando o tubo. Resposta **C**.",
        {"A": "Dipolo instantâneo–dipolo induzido é de fato uma interação apolar, mas a região II é polar (tem grupos amida e fosfato). A interação apolar acontece na região I.",
         "B": "Interações íon-dipolo envolvem grupos com carga, que ficam nas regiões II e III e participam da **segunda** etapa (ligação ao cálcio e às células), não do início.",
         "D": "O agrupamento é por interações intermoleculares, que são mais fracas e reversíveis. Não se formam ligações covalentes entre as moléculas.",
         "E": "A parte alquílica (C e H) não faz ligações de hidrogênio: ela não tem H ligado a N, O ou F."},
        "\"Interação **apolar**\" + cadeia longa de **CH₂** = **van der Waals** (dispersão de London). É o mesmo princípio que faz sabão formar micelas.",
        [rec("vdw", "correta"), rec("interacao_mol", "E"), rec("mem101", "analise", "Memorize Vestibular"), rec("ass101", "A", "Plataforma Assaad")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Autoagrupamento por interações de van der Waals entre cadeias alquílicas"),
         cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Regiões polares e apolares numa mesma molécula (anfifílica)"),
         cl(QUI, "Compostos de Carbono", "Proteínas e enzimas", "Peptídeo sintético que imita o colágeno")],
        "**Objetivo:** identificar o tipo de interação intermolecular a partir da estrutura e da descrição do texto.\n\n**O que facilita:** o texto diz explicitamente \"interações apolares\".\n\n**O que dificulta:** a molécula grande assusta, e a alternativa A usa o nome correto da interação apolar (dipolo instantâneo–dipolo induzido) aplicado à região errada. É preciso olhar a figura para ver qual região é apolar.",
        "Compare com micelas de sabão: desenhe as caudas apolares juntas no centro e as cabeças polares para fora. Depois peça que os alunos circulem, na molécula da questão, os grupos polares e a parte apolar.",
        "Materiais \"biomiméticos\", que imitam estruturas naturais, são estudados na medicina regenerativa, por exemplo em implantes que ajudam a recuperar fraturas.",
        recp("vdw", "supramolecular"),
        (MEM.format(n=101), ASS.format(n=101))),
    "102": mc(
        "O texto apresenta o **etanol brasileiro** como alternativa aos combustíveis fósseis na **descarbonização** (redução das emissões de carbono).\n\nA pergunta: do ponto de vista ambiental, qual aspecto da produção do etanol é vantajoso?",
        "Queimar etanol **libera CO₂**, como qualquer combustão. A diferença está na origem do carbono: a cana-de-açúcar, enquanto cresce, **retira CO₂ do ar** pela fotossíntese. O CO₂ liberado na queima volta a ser absorvido na próxima safra. O carbono **circula** entre a atmosfera e as plantas, dentro do ciclo do carbono.\n\nNos combustíveis fósseis, o carbono estava guardado no subsolo havia milhões de anos; queimá-los **acrescenta** carbono novo à atmosfera. Resposta **E**.\n\nAtenção: o balanço não é zero na prática, porque a produção usa máquinas, adubos e transporte, que também emitem gases.",
        {"A": "A cana é uma cultura exigente em nutrientes, e o seu ciclo não é curto (a primeira colheita leva cerca de um ano ou mais).",
         "B": "A queima da palha da cana **prejudica** o solo e os microrganismos, além de poluir o ar. Por isso ela vem sendo substituída pela colheita mecanizada.",
         "C": "A combustão do etanol **gera CO₂**, um gás de efeito estufa. A vantagem não é \"não emitir\", e sim que o carbono é reabsorvido.",
         "D": "A cana não é endêmica do Brasil (veio da Ásia), e monoculturas extensas afetam, sim, a fauna e a flora."},
        "Combustível renovável **emite CO₂**, mas esse carbono **já estava no ciclo** (veio do ar pela fotossíntese). Desconfie de alternativas que dizem \"não há emissão\".",
        [rec("ciclo_carbono", "correta"), rec("etanol_br", "enunciado"), rec("cana", "A"), rec("ass102", "analise", "Plataforma Assaad"), rec("vw102", "C", "Vestibulando Web")],
        [cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Ciclo do carbono e balanço de CO₂ do etanol"),
         cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Etanol de cana como alternativa aos combustíveis fósseis"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Descarbonização da matriz de transportes")],
        "**Objetivo:** explicar a vantagem ambiental do biocombustível pelo ciclo do carbono.\n\n**O que facilita:** as alternativas erradas têm erros grosseiros (cana endêmica, queimada que fertiliza).\n\n**O que dificulta:** a alternativa C atrai quem acha que combustível \"verde\" não emite nada.\n\n**Para discutir:** a alternativa E apresenta o ciclo de forma idealizada; vale lembrar que a cadeia produtiva também emite gases.",
        "Desenhe dois ciclos lado a lado: o do etanol (ar → cana → etanol → ar) e o da gasolina (subsolo → ar). Peça que os alunos expliquem por que só o segundo aumenta o estoque de CO₂ na atmosfera. Depois, liste as emissões \"escondidas\" do etanol (tratores, adubos, caminhões).",
        "O Brasil mistura etanol anidro à gasolina vendida nos postos e tem frota grande de carros flex. O debate sobre biocombustíveis aparece em políticas de transição energética e no mercado de créditos de carbono.",
        recp("ciclo_carbono", "etanol_br", "cana"),
        (ASSP.format(p=86334), DES + "do-ponto-de-vista-ambiental-qual-aspecto-pode-ser-considerad/", "https://www.vestibulandoweb.com.br/questoes/enem-2026-2o-dia-biologia-vantagem-ambiental-da-cana-e-do-etanol/amp/")),
    "103": mc(
        "A figura mostra o **gene Bt**, retirado da bactéria *Bacillus thuringiensis*, sendo colocado no milho. Lado a lado: no milho **sem** o gene, a lagarta come a planta feliz; no milho **com** o gene, a lagarta morre.\n\nA pergunta: qual é a vantagem dessa técnica **para a população humana**?",
        "O gene Bt faz a própria planta produzir uma **proteína tóxica para certas lagartas**. As lagartas que comem o milho morrem, e a lavoura perde menos plantas e espigas para a praga. Com menos perdas, colhe-se **mais milho por área**: a **produtividade aumenta**, o que significa mais alimento disponível. Resposta **B**.",
        {"A": "O milho transgênico não diminui o custo de replantio; as sementes Bt costumam até ser mais caras, e precisam ser compradas a cada safra.",
         "C": "As lagartas **não** são transgênicas: quem recebeu o gene foi o milho. As lagartas apenas morrem ao comer a planta.",
         "D": "É o contrário: como a planta já se defende, a ideia é **reduzir** o uso de inseticidas contra essas lagartas.",
         "E": "O gene Bt protege contra insetos; não muda a necessidade de nutrientes. A adubação continua a mesma."},
        "Pergunte **quem recebeu o gene** (o milho) e **o que ele passou a fazer** (produzir uma toxina contra lagartas). A vantagem vem daí: menos perdas.",
        [rec("milho_gm", "correta"), rec("resist_pest", "dica"), rec("mem103", "analise", "Memorize Vestibular"), rec("ass103", "D", "Plataforma Assaad")],
        [cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Milho Bt: resistência a lagartas e produtividade"),
         cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Transferência de gene de bactéria para planta")],
        "**Objetivo:** interpretar uma ilustração sobre transgenia e reconhecer o benefício agrícola.\n\n**O que facilita:** a figura é bem explícita.\n\n**O que dificulta:** a alternativa C usa o termo \"transgênicas\" para as lagartas, confundindo quem leu rápido.\n\n**Para discutir:** a questão mostra só o benefício. O uso contínuo do milho Bt seleciona lagartas resistentes, e por isso se recomendam as \"áreas de refúgio\" com milho não transgênico.",
        "Debate em sala: divida a turma em grupos (agricultor, consumidor, ambientalista, pesquisador) e peça que cada um liste uma vantagem e um risco do milho Bt. Use o caso da resistência das lagartas para revisar seleção natural.",
        "A maior parte do milho plantado no Brasil é transgênica. A evolução de lagartas resistentes às proteínas Bt já foi registrada no país, o que mostra que a biotecnologia também precisa de manejo.",
        recp("milho_gm", "resist_pest"),
        (MEM.format(n=103), ASS.format(n=103))),
    "104": mc(
        "A primeira corda de um violão tem **60 cm** de parte oscilante e, solta, toca **mi (660 Hz)**. Pressionando a corda num traste, a parte que vibra fica menor. O texto avisa: a frequência é **inversamente proporcional ao comprimento** da parte que vibra. Um quadro dá as frequências das notas.\n\nA pergunta: que nota sai quando a parte oscilante fica com **45 cm**?",
        "Inversamente proporcional significa: **f × L = constante**.\n\n660 × 60 = f × 45 → f = 660 × 60 ÷ 45 = 660 × 4/3 = **880 Hz**.\n\nNo quadro, 880 Hz é a nota **lá** da 5ª oitava. Resposta **D**.\n\nFaz sentido: corda menor vibra mais rápido, então o som fica **mais agudo** (frequência maior que 660 Hz).",
        {"A": "Dó aparece com 520 Hz ou 1.040 Hz no quadro; nenhuma conta correta chega a esses valores.",
         "B": "Mi (660 Hz) é a nota da corda **solta**. Ao pressionar, a frequência muda.",
         "C": "Sol (784 Hz) é uma nota mais aguda que mi, mas não corresponde a 45 cm.",
         "E": "É a armadilha da proporção **direta**: 660 × 45 ÷ 60 = 495 Hz, que é o si da 4ª oitava. Mas encurtar a corda **aumenta** a frequência, não diminui."},
        "Antes de fazer a conta, preveja o sentido: corda **mais curta** → som **mais agudo** → frequência **maior**. Se o resultado deu menor, a proporção está invertida.",
        [rec("escala_diat", "correta"), rec("harmonico", "dica"), rec("ass104", "E", "Plataforma Assaad"), rec("des104", "analise", "Descomplica")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Frequência de corda vibrante inversamente proporcional ao comprimento"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Notas musicais e modo fundamental de vibração")],
        "**Objetivo:** aplicar uma relação de proporcionalidade inversa e ler uma tabela.\n\n**O que facilita:** o texto informa a relação de proporcionalidade, e os números dão conta exata (880 Hz está no quadro).\n\n**O que dificulta:** a alternativa E é o resultado exato de quem usa proporção direta, e 495 Hz também está no quadro, o que reforça o erro.",
        "Leve um violão (ou um elástico esticado numa caixa) e mostre que, pressionando a corda, o som fica mais agudo. Depois peça que os alunos calculem onde pressionar a corda para tocar o mi uma oitava acima (L = 30 cm, metade da corda).",
        "A relação entre comprimento da corda e altura do som é conhecida desde a Grécia Antiga e explica o desenho de instrumentos de corda, do berimbau ao piano.",
        recp("escala_diat", "harmonico"),
        (ASSP.format(p=86336), DES + "ao-pressionar-a-primeira-corda-de-forma-que-a-sua-parte-osci/")),
    "105": mc(
        "O biodiesel é feito a partir de óleo vegetal, e o produto bruto sai misturado com outras substâncias. Para purificá-lo, ele é **lavado com água** três ou quatro vezes: o que se dissolve em água vai embora; o que não se dissolve fica. A figura mostra cinco componentes:\n- **I:** etanol;\n- **II:** um monoglicerídeo (cadeia longa + glicerol com dois OH);\n- **III:** glicerol (três OH);\n- **IV:** um sal de ácido graxo (sabão);\n- **V:** um éster etílico de cadeia longa.\n\nA pergunta: qual composto **sobra** depois das lavagens?",
        "Na lavagem, saem os compostos que **se dissolvem em água**:\n- **etanol (I)** e **glicerol (III)**: pequenos e cheios de OH, fazem ligações de hidrogênio com a água;\n- **sabão (IV)**: tem uma ponta iônica que se dissolve (forma espuma);\n- **monoglicerídeo (II)**: tem dois OH e é parcialmente removido, por isso a lavagem é repetida.\n\nSobra o **éster etílico de cadeia longa (V)**, praticamente apolar e insolúvel em água. Ele é justamente o **biodiesel**. Resposta **E**.",
        {"A": "O etanol é o reagente em excesso e se mistura com água em qualquer proporção; sai na lavagem.",
         "B": "O monoglicerídeo tem dois grupos OH e uma parte polar; é uma impureza que as lavagens repetidas removem.",
         "C": "O glicerol é o subproduto da reação e é muito solúvel em água, por causa dos três grupos OH.",
         "D": "O sal de sódio do ácido graxo é um sabão: a ponta iônica o deixa solúvel (ou dispersável) em água."},
        "Na lavagem com água, **fica** o que é **apolar** (cadeia longa sem OH nem carga). E lembre: o produto que se quer purificar é o **biodiesel**, um éster.",
        [rec("transester", "correta"), rec("glicerol", "C"), rec("mem105", "analise", "Memorize Vestibular")],
        [cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Purificação do biodiesel por lavagem com água"),
         cl(QUI, "Água", "Solubilidade", "Solubilidade em água de álcoois, glicerol, sabão e ésteres"),
         cl(QUI, "Compostos de Carbono", "Óleos e gorduras, sabões e detergentes sintéticos", "Transesterificação e subprodutos")],
        "**Objetivo:** prever solubilidade em água a partir da estrutura (polaridade, grupos OH, carga).\n\n**O que facilita:** reconhecer que o produto desejado (biodiesel) é o éster.\n\n**O que dificulta:** o monoglicerídeo (II) tem cadeia longa e pode parecer insolúvel; é preciso pesar os dois grupos OH e entender que ele é uma impureza a ser removida.",
        "Faça a demonstração: misture óleo de cozinha, álcool e um pouco de sabão em água num frasco transparente, agite e deixe separar. Peça que os alunos digam o que ficou em cada fase e por quê.",
        "O biodiesel é misturado ao diesel vendido no Brasil por lei, e a mistura obrigatória vem aumentando. O glicerol que sobra da produção é aproveitado nas indústrias de cosméticos e de alimentos.",
        recp("transester", "glicerol"),
        (MEM.format(n=105), TM)),
    "106": mc(
        "O texto lista cinco fontes de energia: hidrelétrica, nuclear, solar, termelétrica a biomassa e eólica.\n\nA pergunta pede uma fonte que cumpra **duas condições ao mesmo tempo**:\n1. ser **não renovável**;\n2. **não depender do clima** para funcionar.",
        "Teste cada fonte nas duas condições:\n- **nuclear:** usa urânio, um minério que não se repõe na escala de tempo humana → **não renovável**; a usina funciona com sol ou chuva, de dia ou de noite → **independe do clima**. Cumpre as duas;\n- hidrelétrica, solar, eólica e biomassa são **renováveis**, e as três primeiras dependem diretamente de chuva, sol ou vento.\n\nResposta **A**.",
        {"B": "A hidrelétrica é renovável e depende das chuvas: em secas, os reservatórios baixam e a geração cai.",
         "C": "A solar é renovável e depende da luz do Sol: não gera à noite e gera menos em dias nublados.",
         "D": "A biomassa é renovável (a plantação pode ser refeita). É a que menos depende do clima no dia a dia, mas falha na primeira condição.",
         "E": "A eólica é renovável e depende do vento."},
        "Quando a pergunta tem **duas condições**, teste cada alternativa nas duas. Muitas alternativas cumprem uma só.",
        [rec("en_nuclear", "correta"), rec("usina_hidro", "B"), rec("mem106", "analise", "Memorize Vestibular")],
        [cl(QUI, "Energias Químicas no Cotidiano", "Energia nuclear", "Fonte não renovável e independente do clima"),
         cl(QUI, "Energias Químicas no Cotidiano", "Vantagens e desvantagens do uso de energia nuclear", "Comparação com hidrelétrica, solar, eólica e biomassa")],
        "**Objetivo:** classificar fontes de energia quanto à renovabilidade e à dependência de condições climáticas.\n\n**O que facilita:** só uma das fontes citadas é não renovável.\n\n**O que dificulta:** quase nada; a dificuldade é ler a pergunta inteira e não parar na primeira condição.",
        "Monte uma tabela com as fontes nas linhas e colunas como: renovável?, depende do clima?, emite CO₂ na operação?, gera resíduo perigoso?. A discussão sobre o lixo nuclear aparece naturalmente.",
        "O Brasil tem duas usinas nucleares em operação em Angra dos Reis (RJ), e a conclusão de Angra 3 segue em debate. Em anos de seca, termelétricas e outras fontes estáveis são acionadas para compensar a queda das hidrelétricas.",
        recp("en_nuclear", "usina_hidro"),
        (MEM.format(n=106),)),
    "107": mc(
        "Manguezais acumulam poluentes como **metais pesados**. São também fonte de pescado, então é importante avaliar a qualidade do ambiente para proteger quem consome esse alimento e a renda dos pescadores.\n\nA pergunta: que organismo um pesquisador deve escolher como **indicador ambiental**?",
        "Um bom bioindicador de poluição da água deve (1) ficar **sempre no mesmo lugar**, (2) **acumular** o poluente no corpo e (3) ser fácil de coletar. O **sururu** é um molusco que vive fixo no lodo e se alimenta **filtrando a água**: passa grandes volumes de água pelo corpo e retém as partículas, junto com os metais pesados. Analisando o sururu, o pesquisador \"lê\" a contaminação daquele local. Além disso, ele é muito consumido por comunidades de pescadores. Resposta **C**.",
        {"A": "O robalo nada por grandes áreas, entra e sai do mangue; a contaminação dele não indica com precisão a qualidade de um ponto.",
         "B": "Aves voam e se alimentam em vários ambientes; é difícil saber de onde veio o poluente.",
         "D": "O aratu se alimenta de folhas e insetos; não filtra a água, que é onde os metais circulam.",
         "E": "O jacaré é grande, se desloca e é difícil de amostrar; além disso, é uma espécie protegida."},
        "Bioindicador de água: procure um organismo **fixo** e **filtrador** (mexilhões, ostras, sururu). Ele \"resume\" o que passou pela água daquele lugar.",
        [rec("esp_indicadora", "correta"), rec("bioacumulacao", "dica"), rec("manguezal", "enunciado"), rec("mem107", "analise", "Memorize Vestibular"), rec("ass107", "A", "Plataforma Assaad")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Bioindicadores de metais pesados em manguezais"),
         cl(BIO, "Ecologia e ciências ambientais", "Habitat e nicho ecológico", "Moluscos filtradores sésseis como monitores da água")],
        "**Objetivo:** escolher um bioindicador adequado a partir do hábito alimentar e do modo de vida.\n\n**O que facilita:** só uma alternativa descreve um filtrador.\n\n**O que dificulta:** quem lembra de **biomagnificação** pode escolher um predador do topo da cadeia (robalo, jacaré), porque eles acumulam mais metal. Mas um bom indicador local precisa ser fixo e fácil de amostrar; predadores móveis misturam a contaminação de vários lugares.",
        "Apresente as alternativas como \"candidatos\" e peça que os alunos deem notas de 0 a 2 para três critérios: fica no lugar?, acumula o poluente?, é fácil de coletar?. O sururu ganha. Depois diferencie bioacumulação de biomagnificação.",
        "O sururu é alimento tradicional em Alagoas, ligado à cultura da Lagoa Mundaú. Monitorar a contaminação dos mariscos protege tanto a saúde dos consumidores quanto a renda das marisqueiras.",
        recp("esp_indicadora", "bioacumulacao", "manguezal"),
        (MEM.format(n=107), ASS.format(n=107))),
    "108": mc(
        "O diagrama de fases da água mostra, para cada pressão (p) e temperatura (T), qual é o estado físico. As curvas vermelhas separam as regiões e se encontram num ponto (o **ponto triplo**). Os pontos A e B estão numa linha horizontal tracejada (**pressão constante**) que passa **abaixo** do ponto triplo, cruzando só a curva inferior.\n\nA pergunta: que mudança de estado acontece de A para B?",
        "Identifique as regiões: à esquerda e em cima fica o **sólido**; à direita e embaixo, o **gás**; entre as duas curvas de cima, o **líquido**. A curva de baixo, à esquerda do ponto triplo, separa **sólido de gás**.\n\nO ponto **A** está na região do sólido (temperatura baixa). Aumentando a temperatura até **B**, a linha cruza **apenas** a curva sólido–gás, sem passar pela região do líquido. A água passa **direto de sólido para gás**: **sublimação**. Resposta **C**.\n\nIsso só acontece porque a pressão é **menor** que a do ponto triplo.",
        {"A": "Para haver fusão, o trajeto teria de cruzar a curva sólido–líquido (a quase vertical, acima do ponto triplo).",
         "B": "Ebulição seria cruzar a curva líquido–gás (à direita, acima do ponto triplo). Nessa pressão a água nem chega a ser líquida.",
         "D": "Solidificação vai do líquido para o sólido; o trajeto parte do sólido e a temperatura aumenta.",
         "E": "Condensação vai do gás para o líquido, o caminho contrário e em outra região do diagrama."},
        "No diagrama de fases, siga a linha e **conte quantas curvas ela cruza**. Abaixo do ponto triplo só existe uma curva: sólido ↔ gás.",
        [rec("ponto_triplo", "correta"), rec("diag_fase", "enunciado"), rec("sublimacao", "dica"), rec("mem108", "analise", "Memorize Vestibular")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Mudanças de estado", "Sublimação da água abaixo da pressão do ponto triplo"),
         cl(FIS, "O calor e os fenômenos térmicos", "Mudanças de estado físico e calor latente de transformação", "Leitura de diagrama de fases")],
        "**Objetivo:** ler um diagrama de fases e identificar a transformação ao longo de um trajeto isobárico.\n\n**O que facilita:** o trajeto cruza uma única curva.\n\n**O que dificulta:** o diagrama não traz os nomes das regiões; o aluno precisa saber onde ficam sólido, líquido e gás. Quem imagina a água sempre passando pelo líquido tende a marcar fusão.",
        "Desenhe o diagrama e peça que os alunos tracem três linhas horizontais: uma abaixo do ponto triplo, uma acima e uma na pressão de 1 atm. Em cada uma, que mudanças ocorrem ao aquecer? Use o gelo-seco (CO₂) e a liofilização como exemplos de sublimação.",
        "A liofilização, usada em café solúvel, leite em pó de alta qualidade e vacinas, congela o produto e reduz a pressão para que o gelo sublime, preservando sabor e estrutura.",
        recp("diag_fase", "ponto_triplo", "sublimacao"),
        (MEM.format(n=108),)),
    "109": mc(
        "Um livro de zoologia compara a seleção natural a um **júri**: ela \"atua nas possibilidades trazidas à sua presença\".\n\nA pergunta: o que são essas \"possibilidades\"?",
        "Um júri não cria os casos que julga: ele apenas decide sobre o que é apresentado. A seleção natural também **não cria** características; ela **escolhe entre as que já existem**. Quem gera essas \"possibilidades\" são as mutações e a recombinação genética, que produzem **diferenças entre os indivíduos** de uma população. Os mais adaptados sobrevivem e se reproduzem mais. Resposta **D**.",
        {"A": "Fluxo gênico (migração de indivíduos entre populações) pode trazer genes novos, mas não é o sentido da metáfora: as possibilidades são as **diferenças** entre os indivíduos, venham de onde vierem.",
         "B": "\"Caracteres adquiridos\" é a ideia de Lamarck, de que mudanças feitas em vida passariam aos filhos. Isso não é aceito pela teoria da evolução atual.",
         "C": "O hábitat é o ambiente que \"julga\" (seleciona). Ele faz o papel do júri, não das possibilidades.",
         "E": "Viver em grupo pode ser uma característica selecionada, mas não é o que a citação descreve."},
        "Lembre a frase: **a seleção natural não cria variação, ela seleciona entre as variações existentes.** A variação vem de mutação e recombinação.",
        [rec("selecao_natural", "correta"), rec("lamarckismo", "B"), rec("des109", "enunciado", "Descomplica"), rec("ass109", "analise", "Plataforma Assaad")],
        [cl(BIO, "Origem e evolução da vida", "Teoria sintética da evolução", "Variação individual como matéria-prima da seleção natural"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Fundamentos genéticos da evolução", "Mutação e recombinação geram variabilidade")],
        "**Objetivo:** interpretar uma metáfora sobre seleção natural e identificar a variação como matéria-prima da evolução.\n\n**O que facilita:** a analogia com o júri é clara.\n\n**O que dificulta:** \"caracteres adquiridos\" e \"diferenças nos hábitats\" usam vocabulário de evolução e atraem quem não separa o papel do ambiente (selecionar) do papel da variação (ser selecionada).",
        "Use a analogia de um concurso de talentos: o júri (ambiente) só escolhe entre os candidatos inscritos (variações). Pergunte: e se nenhum candidato cantasse bem? É o caso de espécies que se extinguem por falta de variação adequada.",
        "A resistência de bactérias a antibióticos e de insetos a inseticidas mostra a seleção natural em tempo real: o remédio ou o veneno \"julga\", e as variantes resistentes que já existiam sobrevivem.",
        recp("selecao_natural", "darwinismo", "lamarckismo"),
        (ASSP.format(p=86341), DES + "o-trecho-possibilidades-trazidas-a-sua-presenca-na-citacao-r/")),
    "110": mc(
        "A figura mostra espécies de nitrogênio encontradas em dois ambientes:\n- **atmosfera:** N₂O, NO₂, N₂ e NH₃;\n- **litosfera** (solo): NH₄⁺, NO₂⁻ e NO₃⁻.\n\nA pergunta: em qual espécie de cada ambiente (atmosfera e litosfera, nessa ordem) o nitrogênio tem o **menor número de oxidação** (Nox)?",
        "Regras: H vale **+1**, O vale **−2**, substância simples vale **0**, e a soma dos Nox é igual à carga da espécie.\n\n**Atmosfera:**\n- N₂: **0**\n- N₂O: 2x − 2 = 0 → x = **+1**\n- NO₂: x − 4 = 0 → x = **+4**\n- NH₃: x + 3 = 0 → x = **−3**\n\n**Litosfera:**\n- NH₄⁺: x + 4 = +1 → x = **−3**\n- NO₂⁻: x − 4 = −1 → x = **+3**\n- NO₃⁻: x − 6 = −1 → x = **+5**\n\nMenores: **NH₃** (atmosfera) e **NH₄⁺** (litosfera), ambos com −3. Resposta **A**.",
        {"B": "NO₂ (+4) e NO₂⁻ (+3) são estados intermediários, não os menores.",
         "C": "N₂O (+1) não é o menor da atmosfera, e NO₃⁻ (+5) é o **maior** da litosfera.",
         "D": "NH₃ está certo, mas NO₃⁻ tem o **maior** Nox da litosfera (+5). Quem marca D pode ter confundido \"menor\" com \"maior\" na segunda parte.",
         "E": "NH₄⁺ está certo, mas NO₂ tem Nox +4, um dos maiores da atmosfera."},
        "Atalho: nitrogênio ligado a **hidrogênio** fica **negativo**; ligado a **oxigênio** fica **positivo**. O menor Nox estará nas espécies com H.",
        [rec("nox", "correta"), rec("fixacao_n", "dica"), rec("ass110", "analise", "Plataforma Assaad"), rec("vw110", "D", "Vestibulando Web")],
        [cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Número de oxidação do nitrogênio em espécies do ciclo do N"),
         cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Formas do nitrogênio na atmosfera e no solo")],
        "**Objetivo:** calcular o número de oxidação do nitrogênio em moléculas e íons.\n\n**O que facilita:** as regras de Nox são diretas, e as contas são curtas.\n\n**O que dificulta:** não esquecer a **carga** dos íons (NH₄⁺, NO₂⁻, NO₃⁻) e responder na ordem pedida (atmosfera, depois litosfera).",
        "Coloque as sete espécies numa \"régua\" de Nox de −3 a +5 e ligue-as às etapas do ciclo do nitrogênio: fixação (N₂ → NH₃), nitrificação (NH₄⁺ → NO₂⁻ → NO₃⁻) e desnitrificação (NO₃⁻ → N₂). Os alunos veem que nitrificar é oxidar.",
        "O excesso de adubos nitrogenados aumenta a emissão de N₂O, um gás de efeito estufa potente, e a lixiviação de nitrato para rios e lençóis freáticos.",
        recp("nox", "fixacao_n"),
        (ASSP.format(p=86342), DES + "em-quais-especies-presentes-na-atmosfera-e-na-litosfera-resp/", "https://www.vestibulandoweb.com.br/questoes/enem-2026-cobra-questao-sobre-ciclo-do-nitrogenio-confira/amp/")),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2012, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 61 a 70
(Ciências da Natureza)."""
from base import cl, mc, salvar
from r2012reg_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 25/12/2026 (endereços da lista docs/status/listas/descomplica_2012_D1.txt).
# Em todas as 10, a frase "A resposta correta da questão N do primeiro dia do Enem 2012 (caderno azul) é a alternativa X"
# traz o número certo da questão e a letra do gabarito oficial.
registrar("61", "a-eficiencia-das-lampadas-pode-ser-comparada-utilizando-a-razao-considerada-linear/")
registrar("62", "nao-e-de-hoje-que-o-homem-cria-artificialmente-variedades-de-peixes-por-meio-da-hibridacao/")
registrar("63", "ha-milhares-de-anos-o-homem-faz-uso-da-biotecnologia-para-a-producao-de-alimentos-como-paes/")
registrar("64", "alguns-povos-indigenas-ainda-preservam-suas-tradicoes-realizando-a-pesca-com-lancas-demonstrando/")
registrar("65", "os-vegetais-biossintetizam-determinadas-substancias-por-exemplo-alcaloides-e-flavonoides/")
registrar("66", "o-benzeno-e-um-hidrocarboneto-aromatico-presente-no-petroleo/")
registrar("67", "o-manual-que-acompanha-uma-ducha-higienica-informa-que-a-pressao-minima-da-agua/")
registrar("68", "o-menor-tamandua-do-mundo-e-solitario-e-tem-habitos-noturnos-passa-o-dia-repousando/")
registrar("69", "uma-dona-de-casa-acidentalmente-deixou-cair-na-geladeira/")
registrar("70", "em-uma-planicie-ocorreu-um-acidente-ambiental-em-decorrencia-do-derramamento/")

ECO = "Ecologia e ciências ambientais"
HERED = "Hereditariedade e diversidade da vida"
MOL = "Moléculas, células e tecidos"
QAMB = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
QCAR = "Compostos de Carbono"
QTRANS = "Transformações Químicas"
AGUA = "Água"
QEQ = "Transformação Química e Equilíbrio"
MAT = "Materiais, suas propriedades e usos"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
ONDAS = "Oscilações, ondas, óptica e radiação"
ELET = "Fenômenos Elétricos e Magnéticos"
ENER = "Energia, trabalho e potência"

F = {
    "61": mc(
        "O texto diz que a eficiência de uma lâmpada pode ser comparada pela razão (considerada linear) entre a luz produzida, medida em lúmens (lm), e o consumo, ligado à potência em watts (W). Por exemplo: uma lâmpada incandescente de 40 W emite cerca de 600 lm; uma fluorescente de 40 W emite cerca de 3 000 lm.\n\nA pergunta: como é a eficiência de uma lâmpada incandescente de 40 W em comparação com outras lâmpadas?",
        "Eficiência = luz produzida ÷ potência. Incandescente: 600 lm ÷ 40 W = **15 lm/W**. Fluorescente: 3 000 lm ÷ 40 W = **75 lm/W**, cinco vezes mais. Como a relação é linear, uma fluorescente de **8 W** produz 75 × 8 = **600 lm**, a mesma luz da incandescente de 40 W, gastando cinco vezes menos. Então a incandescente de 40 W é **menos eficiente que a fluorescente de 8 W, que produz a mesma quantidade de luz**. Resposta **C**.",
        {"A": "A fluorescente de 8 W é mais eficiente (75 lm/W contra 15 lm/W) e produz a mesma luz, e não menos.",
         "B": "A fluorescente de 40 W produz mais luz (3 000 lm), e não menos, e é mais eficiente.",
         "D": "A incandescente é menos eficiente, mas não porque consome mais: as duas lâmpadas de 40 W consomem a mesma energia; a diferença está na luz produzida.",
         "E": "As duas consomem a mesma energia, mas produzem quantidades diferentes de luz; por isso as eficiências são diferentes."},
        "Quantos lúmens cada lâmpada produz por watt? Quantos watts uma fluorescente precisa para dar os mesmos 600 lm?",
        recs("61"),
        [cl(FIS, ELET, "Potência e consumo de energia em dispositivos elétricos", "Eficiência luminosa de lâmpadas (lm/W)"),
         cl(FIS, ENER, "Conceituação de trabalho, energia e potência", "Rendimento e eficiência energética")],
        prof("61",
             "calcular a eficiência luminosa (lm/W) e comparar uma lâmpada incandescente com fluorescentes de potências diferentes.",
             "as contas são simples (divisões por 40) e os dados estão no texto.",
             "o aluno precisa usar a proporcionalidade para descobrir a luz da fluorescente de 8 W, que não aparece no texto; D atrai porque a conclusão está certa, mas a justificativa não.",
             "A H23 pede avaliar possibilidades de geração, uso ou transformação de energia, considerando implicações econômicas e ambientais; aqui o passo decisivo é comparar quanto de luz cada lâmpada entrega pela mesma energia gasta."),
        "Leve embalagens de lâmpadas (incandescente, fluorescente e LED) e peça que os alunos calculem lm/W de cada uma com os dados impressos. Depois, discutam qual vale mais a pena comprar.",
        "No Brasil, as lâmpadas incandescentes comuns foram retiradas do mercado aos poucos por exigências de eficiência energética, e hoje as lâmpadas de LED são as mais vendidas.",
        recsp("61"),
        fontes("61")),
    "62": mc(
        "O texto (revista *Terra da Gente*) diz que há muito tempo se criam artificialmente variedades de peixes por hibridação (cruzamento de espécies diferentes). Os híbridos costumam ter maior valor comercial que as espécies parentais, e a criação reduz a pesca excessiva na natureza.\n\nA pergunta: sem controle, esses animais podem invadir rios e lagos naturais, se reproduzir e fazer o quê?",
        "Se os híbridos escapam dos tanques e conseguem se reproduzir, eles podem **cruzar com os peixes nativos** e **competir** com eles por alimento e espaço. Com o tempo, os genes dos híbridos se espalham na população natural, e a espécie original, com suas características próprias, pode desaparecer: os híbridos **substituem geneticamente a espécie natural**. Resposta **B**.",
        {"A": "Poliploidia é a duplicação de conjuntos de cromossomos; o texto não indica que isso aconteça com os híbridos.",
         "C": "O primeiro nível trófico é o dos produtores (algas e plantas); peixes são consumidores.",
         "D": "Os híbridos não impedem que as espécies parentais interajam; o risco é o contrário, eles se misturarem com elas.",
         "E": "Os híbridos têm combinações de genes das duas espécies, mas o código genético (a regra que traduz o DNA em proteína) é o mesmo para todos os seres vivos."},
        "O que acontece com os peixes nativos se os híbridos começarem a cruzar e a competir com eles nos rios?",
        recs("62"),
        [cl(BIO, ECO, "Conservação da biodiversidade", "Espécies introduzidas e híbridos na natureza"),
         cl(BIO, HERED, "Aspectos genéticos da formação e manutenção da diversidade biológica", "Hibridação e perda de diversidade genética")],
        prof("62",
             "avaliar o risco de híbridos criados em cativeiro escaparem e substituírem geneticamente espécies nativas.",
             "a ideia de que espécies vindas de fora podem tomar o lugar das nativas é comum em discussões ambientais.",
             "A e E usam termos genéticos que parecem adequados; o aluno precisa saber o que são poliploidia e código genético para descartá-las.",
             "A H12 pede avaliar impactos em ambientes naturais decorrentes de atividades econômicas, considerando interesses contraditórios; aqui o passo decisivo é ver que a piscicultura traz benefício econômico, mas pode ameaçar a diversidade genética dos rios."),
        "Organize um debate rápido: um grupo defende a criação de peixes híbridos (renda, menos pesca na natureza) e outro aponta os riscos para os rios. No fim, peçam medidas que conciliem os dois lados.",
        "O tambacu, cruzamento do tambaqui com o pacu, é um dos peixes híbridos mais criados na piscicultura brasileira.",
        recsp("62"),
        fontes("62")),
    "63": mc(
        "O texto diz que o ser humano usa a biotecnologia há milhares de anos para fazer pães, cervejas e vinhos. No pão, usam-se leveduras (fungos unicelulares), vendidas como fermento biológico, que fazem a massa crescer e ficar leve e macia.\n\nA pergunta: o crescimento da massa do pão por esse processo resulta de quê?",
        "As leveduras fazem **fermentação alcoólica**: consomem o açúcar da massa e produzem **etanol** e **gás carbônico** (CO₂). O gás fica preso na massa elástica, formando bolhas, e a massa cresce. No forno, o álcool evapora e as bolhas deixam o pão fofo. Resposta **A**.",
        {"B": "Ácido lático é produzido na fermentação lática (por bactérias, como no iogurte), e não forma gás.",
         "C": "A fermentação alcoólica não produz água; e água não faria a massa crescer.",
         "D": "A fermentação produz ATP para a levedura, mas o ATP fica dentro da célula e não estufa a massa.",
         "E": "A fermentação libera um pouco de calor, mas não é o calor que faz a massa crescer, e sim o gás."},
        "O que forma as bolhas dentro do pão? Que gás as leveduras soltam quando comem o açúcar?",
        recs("63"),
        [cl(QUI, QCAR, "Fermentação", "Fermentação alcoólica no pão"),
         cl(BIO, MOL, "Metabolismo energético: fotossíntese e respiração", "Fermentação feita por leveduras")],
        prof("63",
             "reconhecer que o crescimento da massa do pão se deve ao gás carbônico liberado na fermentação alcoólica das leveduras.",
             "as bolhas do pão remetem a um gás, e só A fala de gás.",
             "D e E citam produtos reais da fermentação; o aluno precisa ligar o crescimento da massa ao produto que ocupa espaço.",
             "A H29 pede interpretar técnicas que utilizam seres vivos, analisando implicações para a produção de alimentos; aqui o passo decisivo é explicar o efeito do fermento biológico pela fermentação alcoólica."),
        "Faça o experimento da bexiga: em uma garrafa, misture água morna, açúcar e fermento biológico e prenda uma bexiga no gargalo. Depois de alguns minutos, a bexiga enche com o CO₂ produzido.",
        "Pães de fermentação natural, feitos com leveduras e bactérias selvagens em vez de fermento comprado, ficaram populares em padarias e na produção caseira.",
        recsp("63"),
        fontes("63")),
    "64": mc(
        "O texto diz que alguns povos indígenas ainda pescam com lanças, com grande habilidade. Para acertar um peixe num lago de águas calmas, o pescador deve mirar abaixo da posição em que vê o peixe.\n\nA pergunta: ele deve fazer isso porque os raios de luz fazem o quê?",
        "Para enxergar o peixe, a luz precisa sair dele e chegar aos olhos do pescador. Ao passar da **água para o ar**, a luz muda de velocidade e **desvia sua trajetória**: é a **refração**. O cérebro interpreta a luz como se ela viesse em linha reta, então o pescador vê o peixe numa posição mais alta (mais rasa) do que a real. Por isso deve mirar abaixo. Os raios que fazem isso são os **refletidos pelo peixe**, que desviam ao passar da água para o ar. Resposta **E**.",
        {"A": "Dentro da água, que é um meio uniforme, a luz anda em linha reta; o desvio acontece na superfície, ao mudar de meio.",
         "B": "Os olhos não emitem luz; eles recebem a luz que vem do peixe.",
         "C": "Se a luz do peixe fosse refletida pela superfície, ela voltaria para o fundo e o pescador não veria o peixe.",
         "D": "Os olhos não emitem luz; e o fenômeno não é espalhamento, e sim refração."},
        "Para você ver alguma coisa, a luz sai dos seus olhos ou chega até eles? O que acontece com a luz quando ela passa da água para o ar?",
        recs("64"),
        [cl(FIS, ONDAS, "Reflexão e refração", "Refração da luz na passagem da água para o ar"),
         cl(FIS, ONDAS, "Formação de imagens", "Imagem aparente de objetos dentro da água")],
        prof("64",
             "explicar pela refração por que um objeto dentro da água parece mais raso do que está.",
             "a experiência de ver uma colher \"quebrada\" num copo d'água é conhecida.",
             "B e D atraem quem ainda pensa que os olhos emitem luz; o aluno precisa saber o sentido da luz (do objeto para o olho) e onde ocorre o desvio (na superfície).",
             "A H18 pede relacionar propriedades físicas a procedimentos às finalidades a que se destinam; aqui o passo decisivo é usar a refração para justificar a técnica de mirar abaixo do peixe."),
        "Coloque uma moeda no fundo de uma caneca e afaste-se até não a ver mais. Peça que um colega encha a caneca de água devagar: a moeda \"aparece\". Use o efeito para explicar o desvio da luz.",
        "O mesmo efeito faz uma piscina parecer mais rasa do que realmente é, o que é causa de acidentes em mergulhos.",
        recsp("64"),
        fontes("64")),
    "65": mc(
        "O texto diz que os vegetais produzem substâncias (como alcaloides e flavonoides) cuja estrutura e concentração variam num mesmo organismo ao longo do ano e nas fases de desenvolvimento. Muitas delas servem para adaptar a planta a variações do ambiente (radiação UV, temperatura, parasitas, herbívoros, polinizadores) ou do próprio corpo (crescimento, envelhecimento).\n\nA pergunta: essas variações na produção das substâncias durante o ano são possíveis porque o material genético do indivíduo faz o quê?",
        "O DNA de uma planta é o **mesmo** em toda a sua vida. O que muda é **quais genes estão sendo usados** em cada momento. Um gene só produz efeito quando é **transcrito** (copiado em RNA) e depois traduzido em proteína, por exemplo, uma enzima que fabrica um flavonoide. A célula liga ou desliga a transcrição de cada gene conforme a época, o ambiente e a fase de vida. O material genético **possui genes transcritos diferentemente de acordo com cada necessidade**. Resposta **E**.",
        {"A": "A recombinação genética acontece na formação dos gametas, e não continuamente nas células da planta para adaptá-la.",
         "B": "O material genético não muda ao longo do ano; a planta tem o mesmo DNA a vida toda.",
         "C": "A planta não cria genes novos conforme a necessidade; ela usa os genes que já possui.",
         "D": "A sequência de bases do DNA não é alterada de propósito para produzir substâncias; mudanças na sequência são mutações, que ocorrem ao acaso."},
        "O DNA da planta muda de uma estação para outra? Se não muda, o que pode mudar para ela produzir substâncias diferentes?",
        recs("65"),
        [cl(BIO, MOL, "Síntese proteica", "Regulação da expressão gênica"),
         cl(BIO, MOL, "Codificação da informação genética", "Transcrição de genes conforme o ambiente")],
        prof("65",
             "reconhecer que as variações na produção de substâncias se devem à regulação da transcrição dos genes, e não a mudanças no DNA.",
             "a frase \"transcritos diferentemente\" é a única que não diz que o DNA muda.",
             "A, B, C e D expressam a ideia comum, mas errada, de que o ambiente altera o DNA para adaptar o organismo; o aluno precisa separar a expressão do gene da mudança no gene.",
             "A H13 pede reconhecer mecanismos de transmissão da vida, explicando a manifestação de características dos seres vivos; aqui o passo decisivo é explicar como o mesmo DNA pode produzir características diferentes em momentos diferentes."),
        "Compare o DNA a um livro de receitas: a cozinha usa receitas diferentes no inverno e no verão, mas o livro é o mesmo. Peça que os alunos expliquem a questão usando essa comparação.",
        "O teor de princípio ativo das plantas medicinais varia com a época da colheita, e por isso a produção de fitoterápicos controla o momento de colher.",
        recsp("65"),
        fontes("65")),
    "66": mc(
        "O texto diz que o benzeno é um hidrocarboneto aromático presente no petróleo, no carvão e no gás natural, e que seus metabólitos são muito tóxicos (podem causar anemia, leucemia e distúrbios do comportamento). Quando um eletrófilo se liga ao benzeno, forma-se um intermediário, o carbocátion, e depois ocorre adição ou substituição eletrofílica. O gráfico mostra a energia ao longo da reação do benzeno com Br₂ e catalisador: depois de um primeiro pico, a curva desce até o **carbocátion (I)**; depois de um segundo pico, ela se divide em dois caminhos, um que termina no **produto (II)**, de energia mais alta, e outro que termina no **produto (III)**, de energia mais baixa.\n\nA pergunta: quais são as estruturas I, II e III? As alternativas mostram trios de fórmulas; na alternativa A: (I) um anel de seis carbonos com carga positiva, em que o carbono vizinho à carga está ligado a um H e a um Br; (II) um anel com dois Br em carbonos vizinhos e só duas ligações duplas (produto de adição); (III) o bromobenzeno, um anel aromático com um Br.",
        "Siga o mecanismo. O Br⁺ (eletrófilo) se liga a um carbono do anel; esse carbono fica com H e Br, e a carga positiva passa para o **carbono vizinho**: é o **carbocátion (I)**. A partir dele há dois caminhos. Se o íon brometo se liga ao carbono positivo, os dois Br ficam no anel e ele perde uma ligação dupla: é a **adição**, que destrói o anel aromático e gera um produto **menos estável**, de energia mais alta, o **produto (II)**. Se o carbono perde o H⁺, a ligação dupla volta e o anel continua aromático: é a **substituição**, que dá o **bromobenzeno**, mais estável, de energia mais baixa, o **produto (III)**. Isso corresponde à alternativa **A**.",
        {"B": "A alternativa troca os produtos: põe como (II) um anel aromático com dois Br e como (III) um anel não aromático com um Br, o que não sai do carbocátion mostrado.",
         "C": "No carbocátion, a carga positiva aparece longe do carbono ligado ao Br; ela precisa estar no carbono vizinho, onde a ligação dupla foi desfeita.",
         "D": "O carbocátion está desenhado com a carga longe do carbono com Br, e o produto (III) é um anel não aromático, que teria energia mais alta que o bromobenzeno.",
         "E": "O carbocátion está com a carga no lugar errado, e os produtos não são os de adição e de substituição do mesmo intermediário."},
        "Qual produto mantém o anel aromático (mais estável, energia mais baixa)? E onde fica a carga positiva logo depois que o Br se liga a um carbono?",
        recs("66"),
        [cl(QUI, QCAR, "Estrutura e propriedades de Hidrocarbonetos", "Reações de adição e de substituição no benzeno"),
         cl(QUI, QTRANS, "Reações químicas", "Diagrama de energia e intermediário carbocátion")],
        prof("66",
             "identificar o carbocátion intermediário e os produtos de adição e de substituição na reação do benzeno com bromo, usando o diagrama de energia.",
             "o bromobenzeno, produto mais conhecido, aparece como produto de menor energia em A e C.",
             "o aluno precisa reconhecer a posição da carga no carbocátion e entender que a substituição mantém a aromaticidade e, por isso, gera o produto mais estável; as fórmulas são parecidas e exigem leitura atenta.",
             "A H25 pede caracterizar substâncias, identificando etapas de sua obtenção ou produção; aqui o passo decisivo é ligar cada ponto do gráfico de energia a uma etapa do mecanismo e à estabilidade de cada estrutura."),
        "Projete o gráfico e desenhe as estruturas ao lado de cada ponto, passo a passo. Peça que os alunos expliquem por que o produto de substituição fica mais embaixo no gráfico.",
        "O benzeno está presente na gasolina, e os frentistas de postos de combustível estão entre os trabalhadores mais expostos a ele.",
        recsp("66"),
        fontes("66")),
    "67": mc(
        "O manual de uma ducha higiênica informa que ela precisa de pressão mínima da água de 20 kPa. A figura mostra a caixa d'água com água, o cano que desce pela parede e faz uma curva em U, e o ponto onde a ducha é ligada. Estão marcadas cinco alturas: h1 (do fundo da caixa até a saída da ducha), h2 (de um ponto dentro da água até a saída da ducha), h3 (da superfície da água até a saída da ducha), h4 (do fundo da caixa até a parte mais baixa do cano) e h5 (da superfície da água até a parte mais baixa do cano).\n\nA pergunta: a que altura está associado o valor da pressão da água na ducha?",
        "Pela **lei de Stevin**, a pressão da água num ponto (além da pressão do ar) depende da **altura da coluna de água acima desse ponto**: p = d · g · h. Essa altura é medida da **superfície livre da água** (no alto da caixa) até o **ponto em questão**, que é a saída onde a ducha é ligada. Essa é a altura **h3**. O formato do cano e a curva em U não importam: só conta o desnível entre a superfície e a ducha. Resposta **C**.",
        {"A": "h1 começa no fundo da caixa, mas acima dele ainda há água, que também pesa e contribui para a pressão.",
         "B": "h2 começa no meio da água, deixando de fora a parte da coluna acima desse ponto.",
         "D": "h4 começa no fundo da caixa e vai até a parte mais baixa do cano, e não até a ducha.",
         "E": "h5 vai da superfície até a parte mais baixa do cano; a pressão nesse ponto é maior, mas a ducha está ligada mais acima."},
        "A pressão no fundo de uma piscina depende de quanta água tem acima de você. Onde começa essa coluna de água e onde fica a ducha?",
        recs("67"),
        [cl(FIS, MOV, "Princípios de Pascal, Arquimedes e Stevin: condições de flutuação, relação entre diferença de nível e pressão hidrostática", "Pressão hidrostática em instalações hidráulicas"),
         cl(FIS, MOV, "Princípios de Pascal, Arquimedes e Stevin: condições de flutuação, relação entre diferença de nível e pressão hidrostática", "Lei de Stevin")],
        prof("67",
             "aplicar a lei de Stevin e identificar a altura que determina a pressão da água na ducha.",
             "quem sabe que a pressão depende da profundidade procura a altura que começa na superfície da água.",
             "a figura tem cinco alturas parecidas; o aluno precisa conferir as duas pontas de cada uma (superfície da água e ponto da ducha), e E atrai por começar também na superfície.",
             "A H18 pede relacionar propriedades físicas a produtos e sistemas tecnológicos e às finalidades a que se destinam; aqui o passo decisivo é usar a pressão hidrostática para saber se a instalação atende ao manual da ducha."),
        "Peça que os alunos calculem a altura mínima da caixa d'água acima da ducha para atingir 20 kPa (d = 1 000 kg/m³, g = 10 m/s²). Resposta: 2 m.",
        "É por causa da lei de Stevin que as caixas d'água ficam no alto das casas e que prédios usam bombas e reservatórios elevados para levar água aos andares mais altos.",
        recsp("67"),
        fontes("67")),
    "68": mc(
        "Texto da revista *Ciência Hoje das Crianças* sobre o menor tamanduá do mundo: é solitário e noturno, passa o dia descansando enrolado como uma bola em cipós, anda devagar e emite um som parecido com um assobio. Gera um filhote por gestação, que fica numa árvore à noite e é amamentado pela mãe até poder buscar alimento. As fêmeas têm territórios grandes, e o território de um macho inclui o de várias fêmeas.\n\nA pergunta: essa descrição diz respeito a quê, no tamanduá?",
        "O texto não fala do lugar onde o tamanduá vive, mas do **modo como ele vive**: horários de atividade, forma de descanso, locomoção, comunicação, reprodução, cuidado com o filhote e uso do território. Esse conjunto de hábitos e relações com o ambiente e com outros seres vivos é o **nicho ecológico** (a \"profissão\" da espécie). Resposta **D**.",
        {"A": "Hábitat é o lugar onde a espécie vive (o \"endereço\"); o texto cita cipós e árvores, mas descreve sobretudo comportamentos.",
         "B": "Biótopo é a parte física (sem seres vivos) de um ecossistema, como solo, água e clima.",
         "C": "Nível trófico é a posição na cadeia alimentar; o texto nem diz do que o tamanduá se alimenta.",
         "E": "Potencial biótico é a capacidade máxima de reprodução de uma população; o texto cita o número de filhotes, mas descreve muito mais que isso."},
        "O texto fala mais de onde o tamanduá mora ou de como ele vive (horários, filhotes, território)?",
        recs("68"),
        [cl(BIO, ECO, "Habitat e nicho ecológico", "Nicho ecológico: o modo de vida de uma espécie"),
         cl(BIO, ECO, "Interações entre os seres vivos", "Comportamento reprodutivo e territorialidade")],
        prof("68",
             "diferenciar nicho ecológico (modo de vida) de hábitat (lugar onde vive) e de outros conceitos de ecologia.",
             "a comparação \"hábitat é o endereço, nicho é a profissão\" resolve a questão.",
             "A atrai porque o texto cita cipós e árvores; E atrai pela menção ao único filhote; o aluno precisa ver que a descrição, no conjunto, é de comportamento.",
             "A H14 pede identificar padrões em processos vitais dos organismos, como relações com o ambiente e sexualidade; aqui o passo decisivo é reconhecer que todos esses hábitos juntos formam o nicho ecológico da espécie."),
        "Peça que cada aluno escreva o hábitat e o nicho de um animal que conhece (por exemplo, o pombo da cidade). Depois compare as respostas e corrija as confusões entre os dois conceitos.",
        "O menor tamanduá do mundo, o tamanduaí, vive em florestas tropicais e é pouco visto por causa dos hábitos noturnos.",
        recsp("68"),
        fontes("68")),
    "69": mc(
        "Uma dona de casa deixou cair na geladeira a água do degelo de um peixe, e ficou um cheiro forte. O odor de peixe vem de **aminas**, que se comportam como bases. A tabela dá a concentração de H₃O⁺ (em mol/L) de materiais da cozinha: suco de limão 10⁻², leite 10⁻⁶, vinagre 10⁻³, álcool 10⁻⁸, sabão 10⁻¹² e carbonato de sódio/barrilha 10⁻¹².\n\nA pergunta: quais materiais são apropriados para amenizar o odor?",
        "Para neutralizar uma **base** (as aminas), é preciso um **ácido**. Em água pura, a concentração de H₃O⁺ é 10⁻⁷ mol/L (pH 7). Um material é ácido quando tem **mais** H₃O⁺ que isso: concentração maior que 10⁻⁷, ou seja, pH menor que 7. Os mais ácidos da tabela são o **suco de limão** (10⁻², pH 2) e o **vinagre** (10⁻³, pH 3). O ácido reage com a amina e forma um sal sem cheiro. Resposta **C**.",
        {"A": "O álcool é levemente básico (10⁻⁸) e o sabão é básico (10⁻¹²); nenhum neutraliza a amina.",
         "B": "O suco de limão serve, mas o álcool não é ácido.",
         "D": "O sabão é básico e não neutraliza a amina; o leite é só levemente ácido (10⁻⁶) e quase não ajudaria.",
         "E": "Sabão e barrilha são bases fortes (10⁻¹²); somariam mais base à amina, em vez de neutralizá-la."},
        "O cheiro vem de uma base. Que tipo de substância neutraliza uma base? Na tabela, quais materiais têm mais H₃O⁺ que a água pura (10⁻⁷)?",
        recs("69"),
        [cl(QUI, AGUA, "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Neutralização das aminas (bases) com ácidos"),
         cl(QUI, QEQ, "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Leitura de [H₃O⁺] e pH")],
        prof("69",
             "usar a concentração de H₃O⁺ para identificar materiais ácidos e escolher os que neutralizam as aminas do cheiro de peixe.",
             "limão e vinagre são ácidos conhecidos da cozinha.",
             "o aluno precisa ler potências negativas de 10 (10⁻² é maior que 10⁻⁷) e lembrar que a neutralização exige substância de caráter oposto; o leite, levemente ácido, pode confundir.",
             "A H19 pede avaliar procedimentos das ciências naturais que contribuam para solucionar problemas do cotidiano; aqui o passo decisivo é aplicar a reação de neutralização para escolher o produto de limpeza certo."),
        "Use repolho roxo como indicador: os alunos testam limão, vinagre, leite, álcool, sabão e bicarbonato e ordenam os materiais do mais ácido ao mais básico pela cor.",
        "Na culinária, é comum usar limão para tirar o cheiro de peixe das mãos e dos utensílios, pelo mesmo motivo químico da questão.",
        recsp("69"),
        fontes("69")),
    "70": mc(
        "Numa planície, houve um acidente com derramamento de muito hidrocarboneto pastoso. Um químico ambiental usou uma solução de para-dodecil-benzenossulfonato de sódio, um agente tensoativo sintético (detergente), para diminuir os impactos.\n\nA pergunta: por que essa intervenção é positiva para o ambiente?",
        "O para-dodecil-benzenossulfonato de sódio é um **detergente**. Sua molécula tem duas partes: uma longa cadeia de carbonos, **apolar**, que se mistura com o hidrocarboneto (também apolar), e uma ponta com o grupo sulfonato, **polar**, que se mistura com a água. Assim, o detergente envolve pequenas porções de hidrocarboneto e as deixa dispersas na água, formando **micelas**. Isso **possibilita a solubilização do hidrocarboneto**, que pode então ser removido ou degradado com mais facilidade. Resposta **D**.",
        {"A": "O detergente não reage quimicamente com o hidrocarboneto; ele só o envolve e o dispersa.",
         "B": "A hidrólise do detergente não libera calor suficiente para vaporizar o hidrocarboneto.",
         "C": "Detergente não provoca combustão; queimar o hidrocarboneto, aliás, poluiria o ar.",
         "E": "O detergente não solidifica o hidrocarboneto; ele faz o contrário, dispersa-o na água."},
        "Como o detergente tira a gordura de um prato? Que parte da molécula se mistura com a gordura e que parte se mistura com a água?",
        recs("70"),
        [cl(QUI, QCAR, "Óleos e gorduras, sabões e detergentes sintéticos", "Tensoativos: parte polar e parte apolar"),
         cl(QUI, QAMB, "Contaminação e proteção do ambiente", "Uso de detergentes em derramamentos de hidrocarbonetos")],
        prof("70",
             "explicar a ação de um tensoativo sintético sobre um hidrocarboneto pela estrutura com parte polar e parte apolar.",
             "a comparação com o detergente que tira gordura da louça leva a D.",
             "o nome químico longo do tensoativo assusta; A, B, C e E usam termos químicos (substituição, hidrólise, combustão) que parecem técnicos, mas descrevem processos que não ocorrem.",
             "A H27 pede avaliar propostas de intervenção no meio ambiente aplicando conhecimentos químicos, observando riscos ou benefícios; aqui o passo decisivo é reconhecer que o tensoativo dispersa o hidrocarboneto na água, o que facilita sua remoção."),
        "Num copo com água e óleo, adicione gotas de detergente e mexa. Peça que os alunos descrevam o que acontece e desenhem a molécula do detergente envolvendo o óleo.",
        "Dispersantes químicos foram usados em grande escala no vazamento de petróleo da plataforma Deepwater Horizon, no Golfo do México, em 2010, e seu uso gerou debates sobre os efeitos na vida marinha.",
        recsp("70"),
        fontes("70")),
}

salvar(PROVA, F)

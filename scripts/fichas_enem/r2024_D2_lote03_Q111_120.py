#!/usr/bin/env python3
"""ENEM 2024, reaplicação (PPL), 2º dia (caderno 7, azul): fichas das questões 111 a 120."""
import base
from base import cl, mc, novo, rec, recp, salvar

base.DATA = "2026-12-07"
PROVA = "2024_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024-ppl-dia-2/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-2-questao-{n}"
BRENO = "https://salinhadobreno.com.br/questoes-enem-fisica/2024-ppl/"
AGB = "https://www.projetoagathaedu.com.br/questoes-enem/resolucao-biologia/por-ano/2024-2.php"
AGQ = "https://projetoagathaedu.com.br/questoes-enem/resolucao-quimica/por-ano/2024-2.php"
WP = "https://pt.wikipedia.org/wiki/"

for n in (113, 114, 115, 116, 117):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (Plataforma Assaad)", ASS.format(n=n), "comentario")
for n in (111, 114, 118):
    novo(f"mem{n}", f"Questão {n} resolvida passo a passo (Memorize Vestibular)", MEM.format(n=n), "comentario")
novo("breno115", "Questão 115: satélite geoestacionário e órbitas (Salinha do Breno)", BRENO + "questao-115-satelite-geoestacionario-orbitas/", "comentario")
novo("breno117", "Questão 117: aquecedor em 250 V e resistor (Salinha do Breno)", BRENO + "questao-117-aquecedor-250-v-resistor/", "comentario")
novo("agatha_bio", "Biologia do ENEM PPL 2024 resolvida (Projeto Agatha)", AGB, "comentario")
novo("agatha_qui", "Química do ENEM PPL 2024 resolvida (Projeto Agatha)", AGQ, "comentario")
novo("afya_dtn", "Doenças negligenciadas: principais temas cobrados no Enem (Afya Educação Médica)", "https://educacaomedica.afya.com.br/blog/doencas-negligenciadas-enem-vestibular", "artigo")
novo("ms_dtn", "Boletim epidemiológico de doenças tropicais negligenciadas, jan. 2025 (Ministério da Saúde, PDF)", "https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/boletins/epidemiologicos/especiais/2025/boletim-epidemiologico-de-doencas-tropicais-negligenciadas-numero-especial-jan-2025.pdf", "dados")
novo("hemoglobina", "Hemoglobina", WP + "Oxiemoglobina", "wikipedia")
novo("bpg", "Bifosfoglicerato (adaptação à altitude)", WP + "Bifosfoglicerato", "wikipedia")
novo("mascaras_covid", "Máscaras faciais durante a pandemia da COVID-19", WP + "M%C3%A1scaras_faciais_durante_a_pandemia_da_COVID-19", "wikipedia")
novo("transm_aerea", "Transmissão aérea", WP + "Transmiss%C3%A3o_a%C3%A9rea", "wikipedia")
novo("selecao_artificial", "Seleção artificial", WP + "Sele%C3%A7%C3%A3o_artificial", "wikipedia")
novo("cao", "Cão (origem das raças)", WP + "C%C3%A3o", "wikipedia")
novo("fix_n", "Fixação de nitrogênio", WP + "Fixa%C3%A7%C3%A3o_de_nitrog%C3%AAnio", "wikipedia")
novo("rizobio", "Rhizobium", WP + "Riz%C3%B3bio", "wikipedia")
novo("hohmann", "Órbita de transferência de Hohmann", WP + "%C3%93rbita_de_transfer%C3%AAncia_de_Hohmann", "wikipedia")
novo("gto", "Órbita de transferência geoestacionária", WP + "%C3%93rbita_de_transfer%C3%AAncia_geoestacion%C3%A1ria", "wikipedia")
novo("circ_serie", "Circuito em série", WP + "Circuito_em_s%C3%A9rie", "wikipedia")
novo("circ_paralelo", "Circuito paralelo", WP + "Circuito_paralelo", "wikipedia")
novo("ticl4", "Tetracloreto de titânio", WP + "Tetracloreto_de_tit%C3%A2nio", "wikipedia")
novo("titanio", "Titânio", WP + "Tit%C3%A2nio", "wikipedia")
novo("dtn", "Doença tropical negligenciada", WP + "Doen%C3%A7a_tropical_negligenciada", "wikipedia")
novo("leishmaniose", "Leishmaniose", WP + "Leishmaniose", "wikipedia")

F = {
    "111": mc(
        "As lhamas vivem nos Andes, onde o **ar é rarefeito**: em cada inspiração entra menos oxigênio. O texto diz que a hemoglobina delas é geneticamente diferente da de mamíferos do nível do mar, como adaptação à altitude.\n\nA pergunta: o que essa adaptação garante?",
        "A hemoglobina é a proteína das hemácias que **captura o O₂ nos pulmões**. Se há pouco oxigênio no ar, uma hemoglobina com **maior afinidade pelo O₂** consegue se carregar de oxigênio mesmo com baixa pressão desse gás. Assim a lhama **maximiza a captação** de O₂. Resposta **A**.",
        {"B": "O tamponamento do sangue (controle do pH) é feito principalmente pelo sistema bicarbonato. O problema da altitude é a falta de O₂, não o pH.",
         "C": "O desafio no ar rarefeito é **conseguir oxigênio**. Afinidade maior pelo CO₂ não resolve a falta de O₂.",
         "D": "\"Velocidade no transporte\" depende do fluxo de sangue (coração), não de uma mudança na hemoglobina.",
         "E": "A solubilidade de um gás no plasma depende do próprio gás e da temperatura, não da hemoglobina. E a maior parte do O₂ viaja **ligada** à hemoglobina, não dissolvida."},
        "Ambiente com **pouco O₂** → vantagem para quem **segura melhor** o O₂: hemoglobina de maior afinidade.",
        [rec("hemoglobina", "correta"), rec("bpg", "dica"), rec("mem111", "analise", "Memorize Vestibular")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Hemoglobina de alta afinidade pelo O₂ em animais de altitude"),
         cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Transporte de oxigênio pela hemoglobina")],
        "**Objetivo:** relacionar uma característica molecular (afinidade da hemoglobina) a uma adaptação ambiental.\n\n**O que facilita:** o texto deixa claro que o problema é o ar rarefeito.\n\n**O que dificulta:** as outras alternativas usam vocabulário correto de fisiologia (tamponamento, CO₂, solubilidade) que soa plausível.\n\n**Dados do INEP:** habilidade H28; dificuldade classificada como difícil.",
        "Compare três estratégias de adaptação à altitude: mais hemácias (humanos que sobem a montanha), hemoglobina de maior afinidade (lhamas, gansos que cruzam o Himalaia) e hemoglobina fetal (o feto \"rouba\" O₂ da mãe pelo mesmo princípio).",
        "Atletas fazem treinamento em altitude para estimular a produção de hemácias. Cidades como La Paz (cerca de 3.600 m) mostram como populações humanas convivem com o ar rarefeito.",
        recp("hemoglobina", "bpg"),
        (MEM.format(n=111),)),
    "112": mc(
        "Quem está com covid-19 libera gotículas e aerossóis com vírus ao falar, tossir ou espirrar. A figura mostra que o uso de máscara pela população reduz a transmissão.\n\nA pergunta: por que as máscaras ajudam a controlar a doença?",
        "A máscara é uma **barreira física**. Na pessoa infectada, ela segura parte das gotículas e aerossóis na saída; na pessoa saudável, filtra parte do ar que entra. Com isso, menos partículas virais passam de uma pessoa para outra. Resposta **B**.",
        {"A": "Máscaras comuns **não inativam** o vírus; só o retêm. Neutralizar seria papel de desinfetantes ou de anticorpos.",
         "C": "A máscara não muda a quantidade de vírus **dentro** de cada gotícula produzida; ela impede parte dessas gotículas de chegar ao ar.",
         "D": "A pessoa infectada continua produzindo os mesmos vírus. O que muda é quanto deles **escapa** para o ambiente.",
         "E": "Manter pessoas afastadas é o papel do **distanciamento** e do isolamento, não da máscara."},
        "Desconfie de alternativas que dão a um objeto uma ação que ele não tem (\"neutralizar\", \"afastar pessoas\"). Máscara = **barreira**.",
        [rec("mascaras_covid", "correta"), rec("transm_aerea", "dica"), rec("agatha_bio", "analise", "Projeto Agatha")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Máscaras como barreira contra transmissão respiratória da covid-19"),
         cl(BIO, "Identidade dos seres vivos", "Vírus, procariontes e eucariontes", "Transmissão de vírus por gotículas e aerossóis")],
        "**Objetivo:** explicar o mecanismo de uma medida de prevenção.\n\n**O que facilita:** o tema é muito próximo da experiência dos alunos durante a pandemia.\n\n**O que dificulta:** quase nada; os distratores atribuem à máscara funções que ela não tem.\n\n**Dados do INEP:** habilidade H30; dificuldade muito fácil (facílima).",
        "Experimento com borrifador: borrife água colorida contra uma folha de papel a 30 cm, com e sem um pano (ou máscara) na frente. Compare as manchas. Discuta também o ajuste da máscara no rosto.",
        "Durante a pandemia, a eficácia de máscaras de pano, cirúrgicas e PFF2/N95 foi comparada em vários estudos. As do tipo PFF2 retêm melhor os aerossóis finos.",
        recp("mascaras_covid", "transm_aerea"),
        (AGB, "https://aprovatotal.com.br/?p=54486")),
    "113": mc(
        "A figura mostra um **lobo-cinzento** como ancestral comum e, abaixo dele, várias **raças de cães** surgidas em diferentes regiões (Europa, América do Norte, China, Índia). O texto fala em \"reprodução diferencial de genótipos\" e formação de raças com fenótipos diferentes.\n\nA pergunta: que processo formou essas raças?",
        "As raças de cães foram formadas por **seres humanos**, que escolheram quais animais iriam se reproduzir, de acordo com características desejadas (tamanho, pelagem, comportamento, aptidão para caça ou guarda). Quando quem escolhe os reprodutores é o ser humano, o processo é **seleção artificial**. Resposta **B**.",
        {"A": "Deriva genética é a mudança **ao acaso** das frequências gênicas, mais forte em populações pequenas. As raças foram formadas por escolhas dirigidas, não pelo acaso.",
         "C": "Híbridos vêm do cruzamento entre **espécies** diferentes. Todos os cães são da mesma espécie.",
         "D": "Especiação alopátrica forma **novas espécies** por isolamento geográfico. As raças continuam sendo uma só espécie (cruzam entre si e têm filhotes férteis); a separação por regiões na figura não é a causa das diferenças.",
         "E": "Divergência adaptativa vem da seleção **natural** em ambientes diferentes. As características das raças foram escolhidas pelo criador, não pelo ambiente."},
        "Raças de animais domésticos e variedades de plantas cultivadas: pense em **seleção artificial** (o ser humano escolhe quem se reproduz).",
        [rec("selecao_artificial", "correta"), rec("cao", "D"), rec("ass113", "analise", "Plataforma Assaad")],
        [cl(BIO, "Origem e evolução da vida", "Seleção artificial e seu impacto sobre ambientes naturais e sobre populações humanas", "Formação de raças de cães a partir do lobo-cinzento"),
         cl(BIO, "Origem e evolução da vida", "Teoria sintética da evolução", "Seleção artificial × deriva × especiação")],
        "**Objetivo:** distinguir seleção artificial de outros mecanismos evolutivos.\n\n**O que facilita:** cães e lobo são um exemplo clássico.\n\n**O que dificulta:** o texto fala em \"moderna teoria evolucionista\" e a figura separa as raças por continentes, o que atrai especiação alopátrica (D) e divergência adaptativa (E). A palavra \"raças\" e a ação humana implícita são a chave. Uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H16; dificuldade classificada como \"impossível\" (a faixa mais alta).",
        "Mostre o caso do repolho, brócolis, couve-flor e couve, todos derivados de uma mesma mostarda selvagem por seleção artificial. Peça que os alunos expliquem por que um chihuahua e um são-bernardo são da mesma espécie.",
        "A seleção artificial extrema trouxe problemas de saúde a algumas raças, como cães de focinho muito curto com dificuldade de respirar. Alguns países já discutem limites para essa criação.",
        recp("selecao_artificial", "cao"),
        (ASS.format(n=113),)),
    "114": mc(
        "Pesquisadores plantaram ervilhas em solo rico em nutrientes (nitrogênio **orgânico**, fosfato, cálcio, potássio). Um lote de solo foi **esterilizado pelo calor**; o outro, não. Luz e umidade foram ideais nos dois. As plantas do solo esterilizado cresceram menos.\n\nA pergunta: a esterilização reduziu a disponibilidade de quê?",
        "Esterilizar o solo **mata os microrganismos**. O nitrogênio do solo estava na forma **orgânica**, que a planta não absorve diretamente: são bactérias e fungos decompositores que o transformam em amônio e nitrato. Além disso, a ervilha é uma **leguminosa**, que depende das bactérias **rizóbios** nas raízes para fixar o N₂ do ar. Sem micróbios, falta **nitrogênio** utilizável. Resposta **E**.",
        {"A": "O texto diz que a umidade foi ideal nos dois lotes. A água não depende de microrganismos para estar disponível.",
         "B": "O cálcio está na forma mineral e continua disponível depois do aquecimento; não depende de micróbios.",
         "C": "O fosfato também é mineral e já está numa forma que a planta absorve.",
         "D": "O potássio é mineral e não precisa de microrganismos para ser absorvido."},
        "Viu **solo esterilizado** (sem micróbios) + **nitrogênio orgânico** + **leguminosa**? Pense em ciclo do nitrogênio: decompositores e rizóbios.",
        [rec("fix_n", "correta"), rec("rizobio", "dica"), rec("ass114", "analise", "Plataforma Assaad"), rec("mem114", "B", "Memorize Vestibular")],
        [cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Ciclo do nitrogênio: decompositores e rizóbios no solo"),
         cl(BIO, "Origem e evolução da vida", "A biologia como ciência: história, métodos, técnicas e experimentação", "Experimento com solo esterilizado × não esterilizado")],
        "**Objetivo:** interpretar um experimento e relacionar a esterilização do solo ao ciclo do nitrogênio.\n\n**O que facilita:** só uma alternativa é um nutriente que depende de microrganismos.\n\n**O que dificulta:** o aluno precisa perceber o que a esterilização elimina (os micróbios), pois todos os nutrientes citados estão no solo nos dois lotes.\n\n**Dados do INEP:** habilidade H9; dificuldade classificada como difícil.",
        "Arranque um pé de feijão ou amendoim com cuidado e mostre os nódulos das raízes. Desenhe o ciclo do nitrogênio e marque em vermelho todas as etapas que dependem de bactérias.",
        "O Brasil é referência mundial na inoculação de sementes de soja com bactérias fixadoras de nitrogênio, técnica ligada às pesquisas de Johanna Döbereiner, que reduz o uso de adubo nitrogenado.",
        recp("fix_n", "rizobio"),
        (ASS.format(n=114), MEM.format(n=114))),
    "115": mc(
        "Para colocar um satélite em órbita geoestacionária, ele vai primeiro para uma órbita circular baixa (**R₁**), recebe um impulso no ponto A e passa para uma **órbita elíptica (E)** até o ponto B; ali recebe outro impulso e fica na órbita circular alta (**R₂**). As energias mecânicas são E₁, E_E e E₂.\n\nA pergunta: como elas se comparam?",
        "Os dois impulsos são dados **no sentido do movimento**, aumentando a velocidade e, portanto, a energia do satélite:\n- em A, ele passa de R₁ para E: **E_E > E₁**;\n- em B, passa de E para R₂: **E₂ > E_E**.\n\nOutra forma de ver: a energia mecânica de uma órbita é E = −GMm/(2a), em que **a** é o semieixo maior. Quanto maior a órbita, maior (menos negativa) a energia. Como a de R₁ < a da elipse < a de R₂, temos **E₂ > E_E > E₁**. Resposta **A**.",
        {"B": "Inverte a ordem. Seria verdade se os impulsos freassem o satélite, mas eles o aceleram para levá-lo a uma órbita mais alta.",
         "C": "E₁ = E_E ignoraria o impulso em A. Sem ganho de energia, o satélite continuaria na órbita circular R₁.",
         "D": "E_E = E₂ ignoraria o impulso em B. Sem ele, o satélite continuaria na elipse e voltaria a passar por A.",
         "E": "Diz que a órbita baixa tem a maior energia, o contrário do que acontece: subir de órbita exige fornecer energia."},
        "Em órbitas, **mais alto = mais energia mecânica** (ela é negativa e fica \"menos negativa\"). Cada impulso para frente sobe a órbita.",
        [rec("hohmann", "correta"), rec("gto", "dica"), rec("breno115", "analise", "Salinha do Breno"), rec("ass115", "B", "Plataforma Assaad")],
        [cl(FIS, "A Mecânica e o funcionamento do Universo", "Movimentos de corpos celestes", "Energia mecânica em órbitas: transferência de Hohmann"),
         cl(FIS, "Energia, trabalho e potência", "Conservação de energia mecânica e dissipação de energia", "Impulso tangencial aumenta a energia do satélite")],
        "**Objetivo:** comparar energias mecânicas de órbitas a partir da ideia de que impulsos fornecem energia.\n\n**O que facilita:** o texto diz que há impulso em A e em B.\n\n**O que dificulta:** a energia orbital ser negativa confunde (quem pensa só em \"mais longe = mais lento\" acha que a energia cai, e marca B ou E). Uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H20; dificuldade classificada como \"impossível\" (a faixa mais alta).",
        "Use a analogia do poço: a Terra está no fundo de um \"poço de energia\". Subir de órbita é subir as paredes do poço; cada degrau custa energia. Depois, mostre a fórmula E = −GMm/2a para os alunos de aprofundamento.",
        "A órbita geoestacionária fica a cerca de 36 mil km de altitude, e o espaço disponível nela é regulado internacionalmente, como diz o texto. O Brasil opera satélites geoestacionários de comunicação e defesa.",
        recp("hohmann", "gto", "breno115"),
        (ASS.format(n=115), BRENO + "questao-115-satelite-geoestacionario-orbitas/")),
    "116": mc(
        "O zigoto recebe mitocôndrias **só do óvulo**, então o DNA mitocondrial passa **de mãe para filhos**, pela linhagem feminina. O heredograma mostra quatro gerações de uma família; W é um menino na última geração.\n\nA pergunta: o DNA mitocondrial de W é igual ao de qual indivíduo numerado?",
        "Siga a linha **materna** de W para cima e depois desça só por mulheres:\n- a mãe de W é filha do casal formado pelo indivíduo 2 e sua esposa;\n- a avó de W (esposa de 2) é filha da mulher da 2ª geração (casada com um homem de fora);\n- essa mulher da 2ª geração tem outra filha (à direita, na 3ª geração), que é a **mãe do indivíduo 3**.\n\nComo 3 descende, só por mulheres, da mesma bisavó de W, ele tem o **mesmo DNA mitocondrial**. Resposta **C**.",
        {"A": "A mãe de 1 é uma mulher que entrou na família pelo casamento (esposa do filho do primeiro casal). Ela traz outro DNA mitocondrial.",
         "B": "O indivíduo 2 é homem e entrou na família pelo casamento. Seu DNA mitocondrial veio da mãe dele, de fora da família.",
         "D": "4 é filha do tio de W com uma mulher de fora. Homens não passam mitocôndrias; 4 tem o DNA mitocondrial da mãe dela.",
         "E": "5 é filho de um homem da família com uma mulher de fora: recebe o DNA mitocondrial da mãe, que não é da linhagem de W."},
        "DNA mitocondrial: **só as mulheres passam adiante**. No heredograma, suba e desça apenas por \"círculos\".",
        [rec("dna_mito", "correta"), rec("ass116", "analise", "Plataforma Assaad")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Herança mitocondrial (materna) em heredograma"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de tecnologias relacionadas ao DNA a investigações científicas, determinação da paternidade, investigação criminal e identificação de indivíduos", "DNA mitocondrial para investigar parentesco")],
        "**Objetivo:** aplicar a herança materna do DNA mitocondrial a um heredograma.\n\n**O que facilita:** a regra (só do gameta feminino) está no enunciado.\n\n**O que dificulta:** o heredograma é grande e o indivíduo correto (3) é um homem de outro ramo; é preciso percorrer quatro gerações sem se perder. Quem marca 4 ou 5 seguiu um homem da família.\n\n**Dados do INEP:** habilidade H13; dificuldade classificada como difícil.",
        "Entregue o heredograma impresso e peça que os alunos pintem de uma cor todos os indivíduos com o DNA mitocondrial da bisavó de W. Depois, discuta por que esse DNA é usado para estudar ancestralidade e migrações humanas (a \"Eva mitocondrial\").",
        "O DNA mitocondrial é usado na identificação de restos humanos antigos e de vítimas de desastres, porque existe em muitas cópias por célula e resiste melhor à degradação.",
        recp("dna_mito"),
        (ASS.format(n=116),)),
    "117": mc(
        "O circuito original de um aquecedor tem uma resistência de **40 Ω** percorrida por **4 A**. Quer-se ligá-lo em **250 V**, mantendo a **mesma corrente** (para aquecer a mesma água no mesmo tempo).\n\nA pergunta: que resistor deve ser acrescentado, e como?",
        "**1. Tensão original:** U = R·i = 40 × 4 = **160 V**.\n\n**2. Resistência total necessária em 250 V com 4 A:** R = 250/4 = **62,5 Ω**.\n\n**3. O que falta:** 62,5 − 40 = **22,5 Ω**, que só se soma ao circuito se for ligado **em série** (em série as resistências se somam). Resposta **B**.\n\nConferindo: em série, a corrente é 250/62,5 = 4 A, e o aquecedor (40 Ω) continua recebendo 40 × 4 = 160 V, como antes.",
        {"A": "O valor está certo, mas **em paralelo** a resistência equivalente **diminui** e a corrente total aumenta. Além disso, o aquecedor ficaria sob 250 V e a corrente nele subiria para 250/40 ≈ 6,25 A, acima do previsto.",
         "C": "Em paralelo a resistência total cai, e o aquecedor receberia os 250 V inteiros, com corrente maior que 4 A. Não encontramos uma conta natural do problema que leve a 71,1 Ω.",
         "D": "Em série com 71,1 Ω, a resistência total seria 111,1 Ω e a corrente cairia para 250/111,1 ≈ 2,25 A, longe dos 4 A exigidos.",
         "E": "Qualquer resistor em paralelo deixa o aquecedor diretamente nos 250 V, com corrente de cerca de 6,25 A nele. A ligação não atende à exigência de manter a corrente."},
        "Para **manter a corrente** com tensão maior, é preciso **aumentar** a resistência total: resistor extra **em série**.",
        [rec("circ_serie", "correta"), rec("circ_paralelo", "A"), rec("breno117", "analise", "Salinha do Breno"), rec("ass117", "D", "Plataforma Assaad")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Resistor em série para manter a corrente com tensão maior"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "U = R·i no redimensionamento de um aquecedor")],
        "**Objetivo:** aplicar a lei de Ohm e as regras de associação de resistores.\n\n**O que facilita:** as contas são simples (160 V; 62,5 Ω; 22,5 Ω).\n\n**O que dificulta:** decidir entre série e paralelo; quem acerta a conta mas não pensa na associação marca A.\n\n**Dados do INEP:** habilidade H5; dificuldade classificada como difícil.",
        "Com um simulador de circuitos (ou pilhas e lâmpadas), mostre o que acontece com o brilho de uma lâmpada quando se acrescenta outra em série e em paralelo. Relacione com chuveiros elétricos e a chave \"verão/inverno\".",
        "Aparelhos elétricos vendidos no Brasil precisam ser compatíveis com 127 V ou 220 V. Ligar um aparelho na tensão errada sem redimensionar o circuito pode queimá-lo ou causar incêndio.",
        recp("circ_serie", "circ_paralelo", "breno117"),
        (ASS.format(n=117), BRENO + "questao-117-aquecedor-250-v-resistor/")),
    "118": mc(
        "Alunos montaram uma coleção com musgo, cogumelo, samambaia, alga, pinheiro e goiabeira. O professor explicou que nem todos são vegetais.\n\nA pergunta: o que diferencia os **cogumelos** de todos os outros organismos da coleção?",
        "Cogumelos são **fungos**. Diferentemente de musgo, samambaia, alga, pinheiro e goiabeira, eles **não fazem fotossíntese**: não têm clorofila e obtêm alimento absorvendo matéria orgânica do ambiente (muitos são decompositores). São **heterótrofos**. Resposta **C**.",
        {"A": "Talófitos (corpo sem raiz, caule e folha verdadeiros) também incluem as **algas**. Não é uma característica exclusiva dos cogumelos.",
         "B": "Criptógamos (sem flores e sementes) incluem também **musgos, samambaias e algas**. Não separa o cogumelo dos outros.",
         "D": "Fungos têm fases haploides, mas **se reproduzem sexuadamente**, e o próprio cogumelo é uma estrutura ligada à reprodução sexuada (produz esporos).",
         "E": "Musgos e algas também são **avasculares**. A característica não é exclusiva dos cogumelos."},
        "Quando a pergunta é \"o que diferencia X de **todos** os outros\", teste cada alternativa: se outro organismo da lista também tem a característica, ela está errada.",
        [rec("fungi", "correta"), rec("mem118", "analise", "Memorize Vestibular")],
        [cl(BIO, "Identidade dos seres vivos", "Autótrofos e heterótrofos", "Fungos heterótrofos × plantas e algas fotossintetizantes"),
         cl(BIO, "Identidade dos seres vivos", "Sistemática e as grandes linhas da evolução dos seres vivos", "Reino Fungi separado do reino Plantae")],
        "**Objetivo:** reconhecer a característica que separa os fungos das plantas e algas.\n\n**O que facilita:** a ideia de \"fungo não faz fotossíntese\" é bem conhecida.\n\n**O que dificulta:** os termos de botânica (talófito, criptógamo, avascular) estão corretos para o cogumelo, mas valem também para outros itens da lista; o aluno precisa testar a exclusividade.\n\n**Dados do INEP:** habilidade H16; dificuldade classificada como difícil.",
        "Monte uma tabela com os seis organismos nas linhas e as características das alternativas nas colunas (talófito, criptógamo, heterótrofo, avascular). Os alunos marcam X e veem que só \"heterótrofo\" tem um X sozinho.",
        "Fungos são cada vez mais estudados como fonte de alimentos (proteína de micélio), materiais (couro de cogumelo) e remédios (antibióticos como a penicilina).",
        recp("fungi"),
        (MEM.format(n=118),)),
    "119": mc(
        "Para obter titânio, o TiO₂ passa por duas etapas:\n1. **TiO₂ + 2 Cl₂ + 2 CO → TiCl₄ + 2 CO₂**\n2. **2 Mg + TiCl₄ → 2 MgCl₂ + Ti**\n\nMassas molares: Cl = 35,5 g/mol; Ti = 48 g/mol. A pergunta: que massa de **gás cloro** é necessária para produzir **480 kg de titânio**?",
        "**1. Proporção global:** cada TiCl₄ gera 1 Ti, e cada TiCl₄ consome **2 Cl₂**. Então: **2 mol de Cl₂ → 1 mol de Ti**.\n\n**2. Em massa:** Cl₂ = 2 × 35,5 = 71 g/mol. Logo, 2 × 71 = **142 g de Cl₂ → 48 g de Ti**.\n\n**3. Regra de três:** 480 kg de Ti é 10 vezes 48 → cloro = 10 × 142 = **1.420 kg**. Resposta **E**.",
        {"A": "≈ 179 kg sai de 480 × 71/190: usa 480 kg como se fosse massa de **TiCl₄** (190 g/mol) e conta só um Cl₂. Os 480 kg são de titânio.",
         "B": "≈ 359 kg sai de 480 × 142/190: é a massa de cloro contida em 480 kg de **TiCl₄**. O erro é tratar os 480 kg como TiCl₄ em vez de Ti.",
         "C": "480 kg seria supor massa de cloro igual à de titânio, sem usar a estequiometria.",
         "D": "710 kg é metade da resposta: corresponde a usar **1 mol de Cl₂** por mol de Ti (ou 2 mol de átomos de Cl com 35,5 g/mol). A equação pede 2 Cl₂ (71 g/mol cada)."},
        "Em processos com várias etapas, monte a **proporção global** ligando a substância dada à pedida (aqui, 2 Cl₂ : 1 Ti) e lembre que Cl₂ tem **71 g/mol**.",
        [rec("ticl4", "correta"), rec("titanio", "dica"), rec("agatha_qui", "analise", "Projeto Agatha")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Estequiometria em etapas: 2 Cl₂ por Ti no processo Kroll"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Mineração e Metalurgia", "Obtenção do titânio a partir do rutilo")],
        "**Objetivo:** fazer cálculo estequiométrico envolvendo duas reações sucessivas.\n\n**O que facilita:** os números dão uma relação exata (480 = 10 × 48).\n\n**O que dificulta:** lembrar que o gás cloro é Cl₂ (71 g/mol) e usar o coeficiente 2; quem esquece um dos dois marca D.\n\n**Dados do INEP:** habilidade H25; dificuldade classificada como difícil.",
        "Peça que os alunos \"somem\" as duas equações (cancelando o TiCl₄) para obter a equação global. Depois discuta por que o titânio é caro: o processo usa cloro e magnésio e ocorre em alta temperatura.",
        "O titânio é usado em próteses e implantes dentários por ser leve, resistente e bem tolerado pelo organismo. O Brasil tem reservas de minerais de titânio, mas importa boa parte do metal.",
        recp("ticl4", "titanio"),
        (AGQ,)),
    "120": mc(
        "**Doenças negligenciadas** são doenças tropicais endêmicas, comuns em regiões pobres, que recebem pouco investimento em pesquisa porque a população atingida não tem como pagar por tratamentos caros. Parte do investimento vem de filantropia.\n\nA pergunta: qual doença se beneficiaria desses investimentos?",
        "Das opções, a única **doença tropical ligada à pobreza** é a **leishmaniose**: causada por protozoários do gênero *Leishmania*, transmitida pela picada de mosquitos flebotomíneos (mosquito-palha), comum em áreas pobres de regiões tropicais, inclusive no Brasil. Ela faz parte da lista de doenças tropicais negligenciadas. Resposta **E**.",
        {"A": "Infarto é doença cardiovascular comum no mundo todo e muito estudada pela indústria. Não é tropical nem negligenciada.",
         "B": "O câncer recebe grandes investimentos de pesquisa em todo o mundo, inclusive da indústria farmacêutica.",
         "C": "Alzheimer é doença neurodegenerativa ligada ao envelhecimento, sem relação com o clima tropical, e recebe muito investimento.",
         "D": "A influenza (gripe) ocorre no mundo todo e tem vacinas atualizadas todos os anos. Não é doença tropical negligenciada."},
        "Doença negligenciada = **tropical + infecciosa + ligada à pobreza** (leishmaniose, doença de Chagas, esquistossomose, hanseníase...).",
        [rec("dtn", "correta"), rec("leishmaniose", "dica"), rec("afya_dtn", "analise", "Afya Educação Médica"), rec("agatha_bio", "A", "Projeto Agatha")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Doenças tropicais negligenciadas: leishmaniose"),
         cl(BIO, "Qualidade de vida das populações humanas", "Aspectos biológicos da pobreza e do desenvolvimento humano", "Pobreza e falta de investimento em pesquisa")],
        "**Objetivo:** reconhecer o conceito de doença negligenciada e identificar um exemplo.\n\n**O que facilita:** o texto define bem o conceito (tropical, endêmica, pobreza).\n\n**O que dificulta:** pouco; câncer e Alzheimer atraem quem associa \"doença grave\" com \"falta de tratamento\".\n\n**Dados do INEP:** habilidade H30; dificuldade mediana.",
        "Peça que os alunos pesquisem no boletim do Ministério da Saúde quais doenças negligenciadas ocorrem no seu estado. Discuta por que a lógica de mercado deixa essas doenças sem remédios novos e o papel de instituições públicas como a Fiocruz.",
        "Iniciativas como a DNDi (Iniciativa Medicamentos para Doenças Negligenciadas), da qual a Fiocruz participa, desenvolvem remédios sem fins lucrativos para doenças como leishmaniose e doença de Chagas.",
        recp("dtn", "leishmaniose", "ms_dtn"),
        (AGB, "https://educacaomedica.afya.com.br/blog/doencas-negligenciadas-enem-vestibular")),
}

salvar(PROVA, F)

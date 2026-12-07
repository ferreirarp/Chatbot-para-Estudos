#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
PE = "https://www.preparaenem.com/enem/enem-2022-questao-{n}-prova-azul.htm"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2022-d2/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/segundo-dia/{s}/"
OBJ = "https://curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/2dia/enem2022_2dia.pdf"

SLUG = {
    121: "qual-dos-antimicrobianos-deve-ser-utilizado-para-curar-uma-infeccao-causada-por-um-fungo-sem-afetar",
    122: "esse-novo-medicamento-apresenta-potencial-aplicacao-para",
    124: "o-grande-risco-envolvido-no-emprego-indiscriminado-dessa-substancia-deve-se-sua-acao-quimica-como",
    125: "entre-mulheres-heterozigotas-para-doencas-determinadas-por-genes-recessivos-ligados-ao-sexo-essa",
    127: "em-qual-etapa-metabolismo-energetico-celular-termogenina-interfere",
    128: "nesse-teste-ordenacao-das-rotas-indicadas-pelo-aplicativo-sera",
    129: "em-um-solo-de-menor-ph-sera-favorecida-formacao-de",
}
PEN = (121,)
ASN = (121, 125, 127, 128, 129)
for n in PEN:
    novo(f"pe{n}", f"Questão {n} do ENEM 2022, prova azul: resolução (Prepara Enem / Sistema Poliedro)", PE.format(n=n), "comentario")
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
for n in ASN:
    novo(f"ass{n}", f"Questão {n}, caderno azul do ENEM 2022 (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("obj22", "Resolução comentada do 2º dia do ENEM 2022 (Curso Objetivo, PDF; confira a numeração do caderno)", OBJ, "comentario")
novo("agatha_fis22", "Física no ENEM 2022: questões resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2022.php", "comentario")
novo("agatha_eletrodin", "Eletrodinâmica: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/eletricidade/eletrodinamica.php", "comentario")
novo("agatha_qui22", "Química no ENEM 2022: questões (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2022.php", "comentario")
novo("agatha_bio22", "Biologia no ENEM 2022: questões resolvidas (Projeto Agatha)", "https://www.projetoagathaedu.com.br/questoes-enem/resolucao-biologia/por-ano/2022.php", "comentario")
novo("agatha_cito", "Citologia: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/simulado/citologia.php", "comentario")
novo("agatha_hls", "Herança ligada ao sexo: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/genetica/heranca-ligada-ao-sexo.php", "comentario")
novo("profez121", "Questão sobre antimicrobianos, ENEM 2022 (Profez)", "https://profez.com.br/questoes-enem/2022/biologia/antimicrobianos-sao-substancias-naturais-ou-sinteticas-que-tem-capacidade-de-matar-ou-inibir-o-crescimento", "comentario")
novo("profez125", "Questão sobre inativação do cromossomo X, ENEM 2022 (Profez)", "https://profez.com.br/questoes-enem/2022/biologia/na-figura-esta-representado-o-mosaicismo-em-funcao-da-inativacao-aleatoria-de-um-dos-cromossomos", "comentario")
novo("profez127", "Questão sobre termogenina, ENEM 2022 (Profez)", "https://profez.com.br/questoes-enem/2022/biologia/os-ursos-por-nao-apresentarem-uma-hibernacao-verdadeira-acordam-por-causa-da-presenca-de-termogenina-2", "comentario")
novo("x_inativacao", "X-inactivation (Wikipédia, em inglês)", "https://en.wikipedia.org/wiki/X-inactivation", "wikipedia")
novo("usp_inativx", "Aula sobre inativação do cromossomo X (USP, PDF)", "https://edisciplinas.usp.br/pluginfile.php/7872725/mod_resource/content/1/Aula_11_InativacaoX_2022.pdf", "apostila")
novo("querobolsa_chuva", "Chuva ácida (Quero Bolsa)", "https://querobolsa.com.br/enem/quimica/chuva-acida", "artigo")


def fontes(n, *extra):
    f = []
    if n in PEN:
        f.append(PE.format(n=n))
    if n in SLUG:
        f.append(DESC.format(s=SLUG[n]))
    if n in ASN:
        f.append(ASS.format(n=n))
    return tuple(f) + extra


F = {
    "121": mc(
        "Uma tabela lista cinco antimicrobianos hipotéticos:\n1. liga-se aos **ribossomos** → impede a síntese de proteínas;\n2. liga-se aos **microtúbulos** → impede a separação das cromátides;\n3. liga-se aos **fosfolipídios da membrana** → reduz sua permeabilidade;\n4. interfere na síntese de **timina** → inibe a síntese de DNA;\n5. interfere na síntese de **uracila** → impede a síntese de RNA.\n\nA pergunta: qual usar contra um **fungo** sem afetar as **bactérias** da microbiota normal?",
        "O remédio tem de atingir algo que o fungo tem e a bactéria **não tem**. Fungos são **eucariontes**: dividem o núcleo por mitose, usando o **fuso de microtúbulos** para separar as cromátides. Bactérias são **procariontes**: não têm microtúbulos nem fazem mitose. Então só o antimicrobiano **2** age no fungo e poupa as bactérias. Resposta **B**.",
        {"A": "Bactérias também têm ribossomos e fazem síntese de proteínas: o antimicrobiano 1 também as atingiria.",
         "C": "Toda célula, inclusive a bacteriana, tem membrana plasmática de fosfolipídios.",
         "D": "Bactérias também têm DNA com timina e precisam sintetizá-lo para se dividir.",
         "E": "Bactérias também produzem RNA com uracila; o antimicrobiano 5 as afetaria."},
        "Para atingir só um grupo, procure uma estrutura **exclusiva** dele. Eucarionte × procarionte: núcleo, organelas membranosas e **microtúbulos do fuso**.",
        [rec("desc121", "correta", "Descomplica"), rec("ass121", "analise", "Plataforma Assaad"), rec("profez121", "A", "Profez"), rec("agatha_cito", "dica", "Projeto Agatha")],
        [cl(BIO, "Identidade dos seres vivos", "Vírus, procariontes e eucariontes", "Diferenças entre fungos e bactérias como alvo de antimicrobianos"),
         cl(BIO, "Moléculas, células e tecidos", "Divisão celular", "Microtúbulos do fuso na segregação das cromátides")],
        "**Objetivo:** escolher um alvo terapêutico exclusivo de eucariontes.\n\n**O que facilita:** a tabela descreve o efeito de cada substância.\n\n**O que dificulta:** é preciso lembrar que bactérias também têm ribossomos, membrana, DNA e RNA; muitos alunos acham que \"ribossomo\" serve (A), pois antibióticos reais agem nos ribossomos bacterianos. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H14 (identificar padrões em fenômenos e processos vitais dos organismos); dificílima.",
        "Faça uma tabela de dupla entrada: estruturas (parede, membrana, ribossomo, núcleo, mitocôndria, microtúbulos) × grupos (bactéria, fungo, célula humana). Depois peça que os alunos escolham alvos para remédios contra cada grupo e discutam por que antifúngicos costumam ter mais efeitos colaterais que antibióticos.",
        "Infecções por fungos resistentes, como a causada por *Candida auris*, preocupam hospitais no mundo todo; há poucas classes de antifúngicos porque fungos e humanos são eucariontes e compartilham muitos alvos.",
        recp("desc121", "agatha_cito", "antibiotico"),
        fontes(121)),
    "122": mc(
        "Pesquisadores do Brasil e da Bélgica criaram a molécula **PEG-collineína-1** a partir de uma proteína do **veneno da cascavel**. O veneno pode causar **hemorragia**; a nova molécula, produzida por um fungo modificado, consegue **modular a coagulação do sangue**.\n\nA pergunta: para que esse medicamento poderia servir?",
        "Se a proteína do veneno provoca hemorragia, ela **atrapalha a coagulação**. Usada de forma controlada, essa ação vira remédio **anticoagulante**: serve para **impedir a formação de trombos** (coágulos dentro dos vasos), que causam derrames (AVC isquêmico), infarto e trombose. Resposta **A**.",
        {"B": "Na anemia por perda de sangue, o problema é falta de hemácias; um remédio que dificulta a coagulação pioraria o sangramento.",
         "C": "Urticária é reação alérgica, tratada com anti-histamínicos; não depende da coagulação.",
         "D": "Linfonodos inchados fazem parte da resposta imune; um modulador da coagulação não atua nisso.",
         "E": "A pressão arterial depende de vasos, coração e rins; o texto fala em coagulação, não em pressão (alguns venenos de serpente inspiraram remédios para pressão, o que pode atrair para esta alternativa, mas não é o caso aqui)."},
        "Veneno que **causa hemorragia** → em dose controlada, remédio que **evita coágulos**.",
        [rec("desc122", "correta", "Descomplica"), rec("agatha_bio22", "analise", "Projeto Agatha")],
        [cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Proteína recombinante de veneno de cascavel como anticoagulante"),
         cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Coagulação sanguínea e trombose")],
        "**Objetivo:** deduzir a aplicação de um fármaco a partir do efeito da toxina original.\n\n**O que facilita:** o texto liga o veneno a hemorragia e a molécula à coagulação.\n\n**O que dificulta:** E atrai quem lembra do captopril (remédio para pressão derivado do veneno da jararaca).\n\n**Dados do INEP:** H11 (reconhecer benefícios, limitações e aspectos éticos da biotecnologia); mediana.",
        "Conte a história do captopril, criado a partir do veneno da jararaca por pesquisadores brasileiros, e compare com a collineína. Peça aos alunos que expliquem por que o mesmo veneno pode matar ou curar dependendo da dose e da forma.",
        "Venenos de animais brasileiros (serpentes, aranhas, escorpiões) são estudados em instituições como o Instituto Butantan como fonte de novos medicamentos.",
        recp("desc122", "soro_antiofidico"),
        fontes(122)),
    "123": mc(
        "Um **buraco negro** concentra tanta massa num espaço tão pequeno que nem a luz escapa do seu **horizonte de eventos**. Imagine que o Sol fosse trocado, de repente, por um buraco negro com **a mesma massa** (horizonte de cerca de 3 km).\n\nA pergunta: o que aconteceria com as órbitas dos planetas?",
        "Pela **lei da gravitação**, a força sobre um planeta depende da **massa** do Sol e da **distância** até o centro dele: F = G·M·m ÷ d². Nenhum desses valores muda: a massa é a mesma e os planetas continuam à mesma distância. Fora do corpo, a gravidade de uma massa concentrada é igual à de uma massa espalhada. Então **as órbitas não mudam**. Resposta **E**.\n\n(Os planetas ficariam escuros e gelados, porque o buraco negro não emite luz, mas isso não altera a gravidade.)",
        {"A": "Órbitas em espiral exigiriam perda de energia ou aumento de massa; nada disso acontece só porque a massa ficou mais concentrada.",
         "B": "A força gravitacional continua a mesma e bem definida; não há motivo para oscilações aleatórias.",
         "C": "Um buraco negro não \"suga\" o que está longe. Só quem chega muito perto (nas proximidades do horizonte, a poucos km) é capturado.",
         "D": "A precessão das órbitas depende da massa central e de perturbações dos outros planetas, que continuam iguais."},
        "Gravidade fora de um corpo depende **só da massa e da distância**, não do tamanho do corpo. Mesma massa → mesmas órbitas.",
        [rec("obj22", "correta", "Curso Objetivo"), rec("agatha_fis22", "analise", "Projeto Agatha")],
        [cl(FIS, "A Mecânica e o funcionamento do Universo", "Lei da Gravitação Universal", "Força gravitacional depende da massa, não do tamanho: Sol trocado por buraco negro"),
         cl(FIS, "A Mecânica e o funcionamento do Universo", "Movimentos de corpos celestes", "Órbitas planetárias")],
        "**Objetivo:** aplicar a lei da gravitação a uma situação contraintuitiva.\n\n**O que facilita:** o enunciado repete \"mesma massa\".\n\n**O que dificulta:** o senso comum (e o cinema) apresenta buracos negros como aspiradores cósmicos, o que leva a A e C.\n\n**Dados do INEP:** H3 (confrontar interpretações científicas com as baseadas no senso comum); difícil.",
        "Pergunte primeiro \"o que aconteceria?\" e anote os palpites. Depois escreva F = G·M·m/d² e pergunte o que mudou. Use a ocasião para falar da primeira imagem de um buraco negro (2019) e do que realmente acontece perto do horizonte de eventos.",
        "Em 2019 e 2022, o projeto Event Horizon Telescope divulgou as primeiras imagens de buracos negros (no centro da galáxia M87 e no centro da Via Láctea).",
        recp("obj22", "agatha_fis22"),
        fontes(123, OBJ)),
    "124": mc(
        "Na pandemia de covid-19, o **ozônio (O₃)** em água passou a ser pulverizado em pessoas, roupas, carros e ambientes fechados para desinfecção. O texto alerta que pouco se considerou sua toxicidade.\n\nA pergunta: o grande risco do ozônio vem de sua ação química como o quê?",
        "O ozônio é um **oxidante muito forte**: ele retira elétrons de outras moléculas. É exatamente isso que mata vírus e bactérias (oxida proteínas, lipídios e material genético). Mas ele **não distingue** micróbio de pessoa: também oxida as células das vias respiratórias, dos olhos e da pele. Por isso pulverizá-lo em humanos é perigoso. Resposta **B**.",
        {"A": "O ozônio reage e é consumido; não atua como catalisador, que sairia inalterado.",
         "C": "Um redutor doa elétrons. O ozônio faz o contrário: **recebe** elétrons.",
         "D": "O ozônio não libera H⁺; não é ácido.",
         "E": "O ozônio também não é base; seu perigo está no poder oxidante."},
        "Desinfetantes como ozônio, cloro e água oxigenada matam micróbios por **oxidação**, e é por isso também que irritam e lesam os tecidos.",
        [rec("desc124", "correta", "Descomplica"), rec("agatha_qui22", "analise", "Projeto Agatha")],
        [cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Ozônio como agente oxidante desinfetante e tóxico"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Riscos de sanitizantes oxidantes usados na pandemia")],
        "**Objetivo:** reconhecer o ozônio como oxidante e associar isso ao risco à saúde.\n\n**O que facilita:** o ozônio é exemplo clássico de oxidante.\n\n**O que dificulta:** o texto não cita a palavra \"oxidação\"; quem não lembra das propriedades do O₃ fica sem pista.\n\n**Dados do INEP:** H10 (analisar perturbações ambientais, identificando fontes, transporte e destino dos poluentes); difícil.",
        "Compare o ozônio \"bom\" da estratosfera (filtra ultravioleta) com o ozônio \"ruim\" do ar que respiramos (poluente irritante). Discuta por que os túneis de desinfecção foram desaconselhados pela Anvisa.",
        "Em 2020, órgãos de saúde desaconselharam os túneis e cabines de desinfecção de pessoas com ozônio ou outros oxidantes, por causa do risco às vias respiratórias, olhos e pele.",
        recp("desc124", "agatha_qui22"),
        fontes(124)),
    "125": mc(
        "Em toda mulher, em cada célula do embrião, **um dos dois cromossomos X é inativado ao acaso** (o paterno ou o materno). Depois, as células-filhas herdam a mesma escolha. O corpo vira um **mosaico**: há regiões com o X paterno ativo e regiões com o X materno ativo.\n\nA pergunta: em mulheres **heterozigotas** para uma doença recessiva ligada ao X, qual é a consequência disso?",
        "A mulher heterozigota tem um X com o alelo normal e outro com o alelo da doença. Em cada célula, só um deles funciona. Se, por acaso, a maioria das células desligou o X **normal**, ela pode ter sintomas; se desligou o X com o alelo da doença, não terá quase nada. Assim, mulheres com o **mesmo genótipo** apresentam **graus diferentes** de manifestação: é a **expressividade variável**. Resposta **E**.",
        {"A": "Pleiotropia é **um gene** afetando **várias características** ao mesmo tempo. A inativação do X não cria isso.",
         "B": "A inativação não altera a sequência do DNA; ela só desliga um cromossomo inteiro. Não é mutação.",
         "C": "Interação gênica é quando **genes diferentes** atuam juntos numa característica. Aqui é o mesmo gene, com um dos alelos desligado em cada célula.",
         "D": "Penetrância incompleta é quando parte das pessoas com o genótipo **não manifesta** a característica. A questão destaca a **intensidade variável** da manifestação, que é expressividade. (Uma resolução lembra que, em casos extremos, o mosaicismo pode até parecer penetrância incompleta, mas o termo que descreve a gradação é expressividade.)"},
        "**Penetrância**: aparece ou não? **Expressividade**: aparece com que **intensidade**?",
        [rec("desc125", "correta", "Descomplica"), rec("ass125", "D", "Plataforma Assaad"), rec("profez125", "analise", "Profez"), rec("x_inativacao", "dica")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Aspectos genéticos do funcionamento do corpo humano", "Inativação aleatória do X e mosaicismo em mulheres"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Herança ligada ao X e expressividade variável em heterozigotas")],
        "**Objetivo:** relacionar a inativação do X à variação fenotípica em mulheres heterozigotas.\n\n**O que facilita:** a figura mostra o corpo em mosaico.\n\n**O que dificulta:** os termos de genética (penetrância × expressividade) são confundidos com frequência.\n\n**Dados do INEP:** H13 (reconhecer mecanismos de transmissão da vida, prevendo ou explicando a manifestação de características dos seres vivos); difícil.",
        "Mostre fotos de gatas cálico (tricolores): a pelagem em manchas é o mosaico da inativação do X. Pergunte por que gatos machos quase nunca são tricolores. Depois aplique à distrofia muscular de Duchenne e à hemofilia em mulheres portadoras.",
        "Estudos sobre mulheres portadoras de doenças ligadas ao X (como hemofilia e distrofia de Duchenne) mostram que parte delas tem sintomas, o que mudou recomendações de acompanhamento médico dessas portadoras.",
        recp("x_inativacao", "usp_inativx", "agatha_hls"),
        fontes(125)),
    "126": mc(
        "A água dos rios e represas chega turva, cheia de **sólidos em suspensão**. Na estação de tratamento, as etapas, em ordem, são: **coagulação, decantação, filtração, desinfecção e fluoretação**.\n\nA pergunta: em qual etapa sai a **maior parte** desses sólidos?",
        "Na **coagulação** (e floculação), adiciona-se sulfato de alumínio, e as partículas pequenas se juntam em **flocos** maiores. Mas elas ainda estão na água. Na **decantação**, a água fica parada em grandes tanques e esses flocos, mais pesados, **descem para o fundo**: é aí que sai a **maior parte** dos sólidos. A filtração vem depois e retira o que sobrou. Resposta **B**.",
        {"A": "A coagulação **agrupa** as partículas em flocos, mas não as retira da água; isso acontece na etapa seguinte.",
         "C": "A filtração retira as partículas **restantes**, mais finas, depois que a maior parte já se depositou na decantação.",
         "D": "A desinfecção (com cloro) mata microrganismos; não remove sólidos.",
         "E": "A fluoretação acrescenta flúor para prevenir cáries; não remove nada."},
        "Coagulação **junta**; decantação **separa a maior parte**; filtração **dá o acabamento**.",
        [rec("obj22", "correta", "Curso Objetivo"), rec("agatha_qui22", "analise", "Projeto Agatha"), rec("marco_saneamento", "dica")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição e tratamento de água", "Etapas de uma estação de tratamento de água"),
         cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Decantação de flocos após a coagulação")],
        "**Objetivo:** identificar a função de cada etapa do tratamento de água.\n\n**O que facilita:** as etapas estão listadas em ordem.\n\n**O que dificulta:** muitos alunos associam \"tirar sujeira\" à filtração (C) ou acham que a coagulação já remove os sólidos (A). Foi uma das questões mais difíceis da prova, apesar do conteúdo básico.\n\n**Dados do INEP:** H8 (identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais); dificílima.",
        "Monte uma minicompanhia de tratamento: água barrenta + uma colher de sulfato de alumínio (ou pedra-ume) + cal; mexa, deixe decantar 20 minutos e depois passe por um filtro de areia e algodão numa garrafa PET cortada. Os alunos veem cada etapa.",
        "O Marco Legal do Saneamento estabelece metas de acesso à água tratada para 99% da população brasileira até 2033.",
        recp("obj22", "marco_saneamento"),
        fontes(126, OBJ)),
    "127": mc(
        "Os ursos não hibernam de verdade: acordam graças à **termogenina**, uma proteína da mitocôndria que **impede os prótons (H⁺) de chegarem à ATP sintase**, e a energia vira **calor**.\n\nA pergunta: em que etapa do metabolismo energético a termogenina interfere?",
        "Na mitocôndria, a cadeia respiratória bombeia prótons para o espaço entre as membranas. Esses prótons voltam pela **ATP sintase**, que usa esse fluxo para produzir ATP. Esse acoplamento é a **fosforilação oxidativa**. A termogenina abre um \"atalho\" para os prótons voltarem **sem passar pela ATP sintase**: a energia se perde como calor em vez de virar ATP. Resposta **E**.",
        {"A": "A glicólise acontece no **citoplasma** e não envolve ATP sintase nem gradiente de prótons.",
         "B": "A fermentação láctica é anaeróbica e citoplasmática; não usa ATP sintase nem a cadeia respiratória.",
         "C": "O ciclo do ácido cítrico (ciclo de Krebs) ocorre na matriz mitocondrial e produz NADH e FADH₂, mas não depende diretamente do fluxo de prótons pela ATP sintase.",
         "D": "A oxidação do piruvato (que forma acetil-CoA) também não depende do gradiente de prótons."},
        "ATP sintase + gradiente de prótons = **fosforilação oxidativa** (última etapa da respiração, na membrana interna da mitocôndria).",
        [rec("desc127", "correta", "Descomplica"), rec("ass127", "B", "Plataforma Assaad"), rec("profez127", "analise", "Profez")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Termogenina e desacoplamento da fosforilação oxidativa"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Produção de calor no despertar de ursos (gordura marrom)")],
        "**Objetivo:** localizar no metabolismo a etapa que depende da ATP sintase.\n\n**O que facilita:** o texto cita ATP sintase e prótons.\n\n**O que dificulta:** quem decorou as etapas sem saber onde ocorrem e o que cada uma usa não liga ATP sintase à fosforilação oxidativa.\n\n**Dados do INEP:** H9 (compreender a importância dos ciclos biogeoquímicos ou do fluxo de energia para a vida); difícil.",
        "Use a analogia da usina hidrelétrica: a água represada (prótons) passa pela turbina (ATP sintase) e gera energia (ATP). A termogenina é uma comporta lateral: a água passa sem girar a turbina, e a energia vira calor. Ligue isso à gordura marrom de recém-nascidos.",
        "A gordura marrom, rica em termogenina, existe em bebês e em adultos em menor quantidade; ela é estudada como alvo para tratamentos contra obesidade.",
        recp("desc127", "profez127"),
        fontes(127)),
    "128": mc(
        "Um aplicativo de trânsito usa a lei de Ohm como modelo: **corrente** = carros que passam por segundo; **d.d.p.** = energia por carro para andar 1 m; **resistência** = congestionamento. As rotas aparecem da **menor para a maior** resistência.\n\n| rota | d.d.p. | corrente |\n|---|---|---|\n| 1 | 510 | 4 |\n| 2 | 608 | 4 |\n| 3 | 575 | 3 |\n\nA pergunta: em que ordem o aplicativo mostra as rotas?",
        "Pela lei de Ohm, R = U ÷ i:\n- Rota 1: 510 ÷ 4 = **127,5**\n- Rota 2: 608 ÷ 4 = **152**\n- Rota 3: 575 ÷ 3 ≈ **191,7**\n\nEm ordem crescente: **1, 2, 3**. Resposta **A**.",
        {"B": "1, 3, 2 é a ordem crescente da **d.d.p.** (510, 575, 608): esquece de dividir pela corrente.",
         "C": "2, 1, 3 não corresponde à ordem de nenhuma grandeza da tabela nem a um erro de conta comum que identificamos.",
         "D": "3, 1, 2 sai de **multiplicar** d.d.p. por corrente em vez de dividir (1 725; 2 040; 2 432).",
         "E": "3, 2, 1 é a ordem **decrescente** da resistência: da rota mais congestionada para a menos."},
        "Lei de Ohm: **R = U ÷ i**. Calcule para cada rota antes de ordenar.",
        [rec("desc128", "correta", "Descomplica"), rec("ass128", "analise", "Plataforma Assaad"), rec("agatha_eletrodin", "dica", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Analogia entre resistência elétrica e congestionamento"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Resistência elétrica e resistividade", "Ordenação por R = U/i")],
        "**Objetivo:** aplicar a lei de Ohm num modelo análogo.\n\n**O que facilita:** a conta é direta.\n\n**O que dificulta:** o contexto incomum (carros, rotas) e a tentação de ordenar direto pela d.d.p. (B, conferido).\n\n**Dados do INEP:** H2 (associar a solução de problemas de comunicação, transporte, saúde ou outro com o correspondente desenvolvimento científico e tecnológico); mediana.",
        "Discuta os limites da analogia: no trânsito, \"resistência\" poderia ser buracos, semáforos e faixas estreitas. Peça aos alunos que criem outra analogia com a lei de Ohm (por exemplo, água num cano).",
        "Aplicativos de navegação usam modelos matemáticos com dados de velocidade de milhões de celulares para estimar congestionamentos em tempo real.",
        recp("desc128", "agatha_eletrodin"),
        fontes(128)),
    "129": mc(
        "O esquema mostra o **ciclo do nitrogênio**: N₂ do ar, amônia (NH₃), íon amônio (NH₄⁺), nitrito (NO₂⁻) e nitrato (NO₃⁻). A **chuva ácida** baixa o pH do solo, mudando as concentrações dessas espécies.\n\nA pergunta: num solo de **pH menor**, a formação de qual espécie é favorecida?",
        "pH menor = **mais íons H⁺**. A amônia é uma **base**: ela recebe H⁺ e vira íon amônio:\n\nNH₃ + H⁺ ⇌ **NH₄⁺**\n\nCom mais H⁺, o equilíbrio se desloca para a direita (princípio de Le Chatelier), favorecendo o **NH₄⁺**. Resposta **C**.",
        {"A": "O N₂ é muito estável (ligação tripla) e não reage com os H⁺ do solo; a acidez não favorece sua formação.",
         "B": "Em meio ácido, o NH₃ é **consumido**, virando NH₄⁺. A amônia é favorecida em meio **básico**.",
         "D": "O nitrito vem da oxidação da amônia por bactérias, não do aumento de H⁺; além disso, em meio ácido o nitrito tende a ser protonado (HNO₂).",
         "E": "O nitrato também é produto de bactérias nitrificantes (oxidação), processo que a acidez não favorece."},
        "Mais H⁺ favorece a forma **protonada** das bases: NH₃ + H⁺ → NH₄⁺.",
        [rec("desc129", "correta", "Descomplica"), rec("ass129", "A", "Plataforma Assaad"), rec("querobolsa_chuva", "analise")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Fatores que alteram o sistema em equilíbrio", "Equilíbrio NH₃/NH₄⁺ deslocado pela acidez do solo"),
         cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Ciclo do nitrogênio e chuva ácida")],
        "**Objetivo:** aplicar o deslocamento de equilíbrio ácido-base a uma espécie do ciclo do nitrogênio.\n\n**O que facilita:** NH₄⁺ é a única espécie com H⁺ \"a mais\".\n\n**O que dificulta:** o esquema do ciclo traz muita informação biológica (bactérias, plantas) que não é necessária e desvia a atenção.\n\n**Dados do INEP:** H9 (compreender a importância dos ciclos biogeoquímicos); difícil.",
        "Use água com amônia (amoníaco de limpeza, com cuidado) e um indicador como extrato de repolho roxo: ao pingar vinagre, a cor muda, mostrando a amônia virando amônio. Ligue isso ao uso de calcário (calagem) para corrigir solos ácidos.",
        "A calagem é uma prática comum na agricultura brasileira, porque grande parte dos solos tropicais, como os do Cerrado, é naturalmente ácida.",
        recp("desc129", "querobolsa_chuva"),
        fontes(129)),
    "130": mc(
        "No olho, **cones** respondem à **energia** dos fótons (ligada à frequência, isto é, à cor) e **bastonetes** respondem à **quantidade** de fótons (intensidade da luz).\n\nA pergunta: o que acontece com um animal que tem **bastonetes mais sensíveis**?",
        "Bastonetes detectam a quantidade de luz. Se são **mais sensíveis**, percebem até **poucos fótons**, ou seja, funcionam com **pouca luz**. O animal **enxerga bem em ambientes mal iluminados**, como corujas e gatos à noite. Resposta **C**.",
        {"A": "Daltonismo é defeito nos **cones** (percepção das cores), não nos bastonetes.",
         "B": "Perceber cores fora do visível (como o ultravioleta, em abelhas) depende dos **cones** e de seus pigmentos, não da sensibilidade dos bastonetes.",
         "D": "É o contrário: bastonetes mais sensíveis precisam de **menos** luz.",
         "E": "A distinção de cores depende dos cones; bastonetes mais sensíveis não mudam a percepção de cores em ambientes claros."},
        "**Cones** = **cores** (energia/frequência). **Bastonetes** = **pouca luz** (quantidade de fótons).",
        [rec("obj22", "correta", "Curso Objetivo"), rec("agatha_fis22", "analise", "Projeto Agatha"), rec("rad_em", "dica")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Olho: cones (frequência dos fótons) e bastonetes (quantidade de fótons)"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Visão noturna em animais")],
        "**Objetivo:** relacionar a função dos bastonetes à quantidade de fótons e à visão com pouca luz.\n\n**O que facilita:** o texto define a função de cada célula.\n\n**O que dificulta:** D inverte a relação e pega quem lê \"mais sensível\" como \"mais exigente\".\n\n**Dados do INEP:** H22 (compreender fenômenos decorrentes da interação entre a radiação e a matéria); mediana.",
        "Apague a luz da sala por alguns minutos e peça que os alunos descrevam o que veem: formas sim, cores quase nada. Explique que no escuro só os bastonetes funcionam. Depois compare olhos de animais noturnos e diurnos.",
        "Câmeras de visão noturna e sensores de celulares com \"modo noturno\" tentam fazer o que os bastonetes fazem: captar o máximo de fótons em pouca luz, à custa da informação de cor.",
        recp("obj22", "rad_em"),
        fontes(130, OBJ)),
}

salvar(PROVA, F)

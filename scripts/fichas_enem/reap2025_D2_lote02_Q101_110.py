#!/usr/bin/env python3
"""ENEM 2025, reaplicação, 2º dia (caderno 7): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
HP = "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-{n}/"
# Correspondência conferida pelo conteúdo da página (caderno de referência do Hplus -> caderno 7).
MAPA = {101: 94, 102: 95, 103: 96, 104: 97}
for nosso, ref in MAPA.items():
    novo(f"hp{nosso}", f"Resolução comentada (Hplus Medicina; questão {ref} no caderno de referência)", HP.format(n=ref), "comentario")
SEM_RES = ("**Resoluções publicadas:** não foram encontradas resoluções publicadas desta questão da reaplicação "
           "nas buscas desta sessão; a resolução acima foi feita e conferida aqui.")

novo("acidificacao", "Acidificação oceânica", "https://pt.wikipedia.org/wiki/Acidifica%C3%A7%C3%A3o_oce%C3%A2nica", "wikipedia")
novo("co2_atm", "Dióxido de carbono na atmosfera da Terra", "https://pt.wikipedia.org/wiki/Di%C3%B3xido_de_carbono_na_atmosfera_da_Terra", "wikipedia")
novo("tc99m", "Tecnécio-99m", "https://pt.wikipedia.org/wiki/Tecn%C3%A9cio-99m", "wikipedia")
novo("cintilografia", "Cintilografia", "https://pt.wikipedia.org/wiki/Cintilografia", "wikipedia")
novo("producao_primaria", "Produção primária (bruta e líquida)", "https://pt.wikipedia.org/wiki/Produ%C3%A7%C3%A3o_prim%C3%A1ria", "wikipedia")
novo("respiracao_cel", "Respiração celular", "https://pt.wikipedia.org/wiki/Respira%C3%A7%C3%A3o_celular", "wikipedia")
novo("ressonancia", "Ressonância", "https://pt.wikipedia.org/wiki/Resson%C3%A2ncia", "wikipedia")
novo("oscilador", "Oscilador harmônico", "https://pt.wikipedia.org/wiki/Oscilador_harm%C3%B4nico", "wikipedia")
novo("alfa_amilase", "Alfa-amilase", "https://pt.wikipedia.org/wiki/Alfa-amilase", "wikipedia")
novo("amido", "Amido", "https://pt.wikipedia.org/wiki/Amido", "wikipedia")
novo("bomba_calor", "Bomba de calor (coeficiente de performance)", "https://pt.wikipedia.org/wiki/Bomba_de_calor", "wikipedia")
novo("refrigeracao", "Refrigeração", "https://pt.wikipedia.org/wiki/Refrigera%C3%A7%C3%A3o", "wikipedia")
novo("rotacao_terra", "Rotação da Terra (velocidade por latitude)", "https://pt.wikipedia.org/wiki/Rota%C3%A7%C3%A3o_da_Terra", "wikipedia")
novo("vinhaca", "Vinhoto (vinhaça)", "https://pt.wikipedia.org/wiki/Vinha%C3%A7a", "wikipedia")
novo("biocombustivel", "Biocombustível", "https://pt.wikipedia.org/wiki/Biocombust%C3%ADvel", "wikipedia")
novo("imunossupressao", "Imunossupressão", "https://pt.wikipedia.org/wiki/Imunossupress%C3%A3o", "wikipedia")
novo("imunodeficiencia", "Imunodeficiência (infecções oportunistas)", "https://pt.wikipedia.org/wiki/Imunodefici%C3%AAncia", "wikipedia")
novo("ph", "pH (potencial hidrogeniônico)", "https://pt.wikipedia.org/wiki/Potencial_hidrogeni%C3%B4nico", "wikipedia")

F = {
    "101": mc(
        "Dois textos curtos:\n- **Texto I:** as florestas do Hemisfério Norte estão **crescendo mais rápido** do que nos últimos 200 anos.\n- **Texto II:** recifes de corais **não conseguem se fixar** no Pacífico porque a água está **mais ácida**.\n\nA pergunta: que agente está ligado **aos dois** fenômenos?",
        "O **dióxido de carbono (CO₂)** explica os dois:\n- **Florestas:** CO₂ é matéria-prima da fotossíntese. Com mais CO₂ no ar, as plantas podem fixar mais carbono e crescer mais depressa.\n- **Corais:** parte do CO₂ se dissolve no mar e forma ácido carbônico (CO₂ + H₂O ⇌ H₂CO₃). A água fica mais ácida, e os corais têm dificuldade de montar seu esqueleto de carbonato de cálcio.\n\nResposta **E**.",
        {"A": "Derramamentos de petróleo prejudicam o mar, mas não aceleram o crescimento de florestas. (A queima do petróleo libera CO₂; o agente direto é o gás.)",
         "B": "Agrotóxicos não fazem árvores crescerem mais nem acidificam o oceano aberto.",
         "C": "Fertilizantes podem acelerar o crescimento de plantas, mas a acidez do oceano aberto se explica pelo CO₂ dissolvido, não por adubos.",
         "D": "O carbonato de cálcio é o **material** do esqueleto dos corais, que a acidez dissolve. Ele é a vítima, não a causa."},
        "Quando a questão junta **planta crescendo** + **mar ficando ácido**, pense em **CO₂**: ele entra na fotossíntese e forma ácido carbônico na água.",
        [rec("acidificacao", "correta"), rec("co2_atm", "dica"), rec("hp101", "analise", "Hplus Medicina")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química e ambiente", "CO₂: fertilização das florestas e acidificação dos oceanos"),
         cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Ciclo do carbono: fotossíntese e dissolução de CO₂ no mar")],
        "**Objetivo:** identificar um agente comum a dois efeitos ambientais aparentemente sem relação.\n\n**O que facilita:** CO₂ é o tema ambiental mais cobrado.\n\n**O que dificulta:** é preciso ligar o CO₂ a dois processos diferentes (fotossíntese e formação de ácido). D atrai quem associa coral a carbonato de cálcio e para por aí.\n\n**Dados do INEP:** habilidade H12; dificuldade mediana.",
        "Experimento clássico: assopre com um canudo numa água com indicador de repolho roxo e veja a cor mudar (o CO₂ do ar expirado acidifica a água). Depois mergulhe um pedaço de giz ou casca de ovo em vinagre e discuta o que acontece com corais e conchas.",
        "A acidificação dos oceanos é chamada de \"o outro problema do CO₂\". Corais também sofrem branqueamento com o aquecimento da água; no litoral brasileiro, há registros de branqueamento em recifes do Nordeste nos últimos anos.",
        recp("acidificacao", "co2_atm", "ciclo_carbono"),
        (HP.format(n=94), "https://pt.wikipedia.org/wiki/Acidifica%C3%A7%C3%A3o_oce%C3%A2nica")),
    "102": mc(
        "Exames de imagem usam **radionuclídeos**. A regra do texto: o tempo de desintegração deve ser cerca de **1,5 vez a duração do exame**. O exame dura **4 horas**. A tabela traz a meia-vida de cinco opções:\n- ¹³N: 10 min\n- ¹⁸F: 110 min\n- ⁶⁴Cu: 13 h\n- ⁹⁹Tc: 6,0 h\n- ¹²⁴I: 4,2 dias\n\nQual escolher?",
        "Faça a conta da regra: 1,5 × 4 h = **6 h**. Na tabela, o único com meia-vida de **6,0 h** é o **tecnécio-99** (na prática, o tecnécio-99m, o radionuclídeo mais usado em medicina nuclear). Resposta **D**.",
        {"A": "10 minutos é curto demais: o material decairia antes de se acumular no órgão e de o exame terminar.",
         "B": "110 min (menos de 2 h) também é curto para um exame de 4 h.",
         "C": "13 h é mais do que o dobro do necessário: o paciente ficaria exposto à radiação por mais tempo sem necessidade.",
         "E": "4,2 dias é longo demais; a radiação continuaria no corpo por muitos dias depois do exame."},
        "Leia a **regra do texto** e transforme em número antes de olhar a tabela: 1,5 × 4 h = 6 h. Atenção às unidades (min, h, dias).",
        [rec("tc99m", "correta"), rec("cintilografia", "dica"), rec("hp102", "analise", "Hplus Medicina")],
        [cl(QUI, "Transformações Químicas e Energia", "Desintegração radioativa e radioisótopos", "Escolha de radionuclídeo pela meia-vida (tecnécio-99m)"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Radiofármacos em exames de imagem")],
        "**Objetivo:** aplicar um critério dado no texto para escolher um radionuclídeo pela meia-vida.\n\n**O que facilita:** a conta é direta (1,5 × 4 = 6) e o valor aparece igual na tabela.\n\n**O que dificulta:** misturar unidades (minutos, horas e dias). O texto chama de \"tempo de desintegração\" o que a tabela chama de meia-vida.\n\n**Dados do INEP:** H22; fácil.",
        "Mostre um laudo ou imagem de cintilografia (óssea, de tireoide ou do coração) e discuta por que o paciente recebe orientações como \"beber bastante água\" depois do exame: ajuda a eliminar o radiofármaco enquanto ele decai.",
        "O Brasil depende da importação de molibdênio-99, que gera o tecnécio-99m usado nos exames. O Reator Multipropósito Brasileiro, em construção, foi planejado para reduzir essa dependência.",
        recp("tc99m", "cintilografia"),
        (HP.format(n=95), "https://pt.wikipedia.org/wiki/Tecn%C3%A9cio-99m")),
    "103": mc(
        "As plantas transformam luz em energia química, guardada na matéria orgânica. **Parte** dessa energia fica disponível para os herbívoros; **outra parte** é gasta pela própria planta num processo do seu metabolismo e **não chega** aos herbívoros.\n\nA pergunta: que processo é esse?",
        "A planta também precisa de energia para viver: crescer raízes, transportar substâncias, fabricar proteínas. Ela obtém essa energia **quebrando parte da matéria orgânica que produziu**, pela **respiração celular**, que gera ATP e libera CO₂. O que é \"queimado\" na respiração não fica no corpo da planta e não pode ser comido.\n\nPor isso, a **produtividade líquida** (o que sobra para os herbívoros) é igual à **bruta** menos a respiração. Resposta **D**.",
        {"A": "Transpiração é a perda de **água** pelas folhas. Não consome a matéria orgânica produzida.",
         "B": "Fermentação acontece em poucas situações nas plantas (falta de oxigênio, como em raízes encharcadas). O gasto normal, de todo dia, é feito pela respiração aeróbica.",
         "C": "Quimiossíntese é feita por certas bactérias, que usam energia de reações químicas no lugar da luz. Plantas não fazem isso.",
         "E": "Fixação do carbono é a etapa que **produz** matéria orgânica (ciclo de Calvin). Ela cria energia disponível, não gasta."},
        "Lembre a conta da ecologia: **PPL = PPB − respiração**. A planta \"come\" parte do que fabrica.",
        [rec("producao_primaria", "correta"), rec("respiracao_cel", "dica"), rec("hp103", "analise", "Hplus Medicina")],
        [cl(BIO, "Ecologia e ciências ambientais", "Fluxo de energia no ecossistema", "Produtividade primária bruta e líquida: gasto na respiração da planta"),
         cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Plantas também respiram")],
        "**Objetivo:** reconhecer que os produtores gastam parte da energia fixada na própria respiração.\n\n**O que facilita:** o texto descreve com clareza a divisão da energia.\n\n**O que dificulta:** a ideia errada, muito comum, de que \"planta faz fotossíntese e animal faz respiração\". E (fixação do carbono) e B (fermentação) atraem quem pensa só em \"processos de planta\".\n\n**Dados do INEP:** H9; difícil.",
        "Desenhe uma pirâmide de energia e peça que os alunos marquem, em cada nível, para onde vai a energia que não passa adiante (respiração, calor, fezes, partes não comidas). Comece pelo produtor: muitos não imaginam que a planta respira o tempo todo.",
        "Medir a produtividade líquida de florestas é central para saber se elas estão retirando ou devolvendo CO₂ à atmosfera. Estudos indicam que partes da Amazônia degradadas pelo desmatamento e pelo fogo podem emitir mais carbono do que absorvem.",
        recp("producao_primaria", "respiracao_cel"),
        (HP.format(n=96), "https://pt.wikipedia.org/wiki/Produ%C3%A7%C3%A3o_prim%C3%A1ria")),
    "104": mc(
        "Uma **nanoantena** de ouro, bem menor que um fio de cabelo, transforma luz em corrente elétrica. A luz faz as cargas elétricas da antena **oscilarem**. O texto compara: é como um **sistema massa-mola** que absorve o **máximo de energia** quando é empurrado com uma **frequência igual à sua frequência natural**.\n\nA pergunta: que fenômeno ondulatório explica o funcionamento?",
        "Quando uma força externa oscila **na mesma frequência natural** de um sistema, cada empurrão chega no momento certo e a energia transferida é máxima. Esse fenômeno é a **ressonância**: é o mesmo que acontece quando você empurra um balanço no ritmo certo, ou quando um rádio \"sintoniza\" uma estação. Resposta **D**.",
        {"A": "Reflexão é a onda voltando ao bater numa superfície. Uma antena que reflete a luz não absorveria a energia dela.",
         "B": "Refração é a mudança de velocidade e direção da onda ao passar de um meio para outro. Não envolve frequência natural.",
         "C": "Difração é a onda contornando obstáculos ou passando por fendas. O texto fala em absorção máxima, não em contorno.",
         "E": "Interferência é a soma de duas ondas que se encontram. A frase-chave do texto (\"frequência igual à sua frequência natural\") descreve outro fenômeno."},
        "Frase \"**frequência igual à frequência natural**\" = **ressonância**. Decore como palavra-chave.",
        [rec("ressonancia", "correta"), rec("oscilador", "dica"), rec("hp104", "analise", "Hplus Medicina")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Ressonância: absorção máxima na frequência natural (nanoantenas)"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Sistema massa-mola e frequência natural")],
        "**Objetivo:** reconhecer a ressonância a partir de uma descrição em contexto tecnológico.\n\n**O que facilita:** o segundo texto praticamente define ressonância.\n\n**O que dificulta:** o primeiro texto, longo e técnico (nanômetros, diodo, ouro), assusta e distrai da frase-chave.\n\n**Dados do INEP:** H18; difícil.",
        "Demonstre com dois diapasões iguais (um faz o outro vibrar) ou com pêndulos de tamanhos diferentes pendurados num barbante: só o pêndulo do mesmo comprimento do que foi balançado entra em oscilação forte.",
        "Nanoantenas são pesquisadas para coletar energia da luz e do calor (infravermelho) e para sensores. A ressonância também está no cotidiano: no forno de micro-ondas, na sintonia do rádio e no cuidado de engenheiros para que pontes não oscilem com o vento.",
        recp("ressonancia", "oscilador"),
        (HP.format(n=97), "https://pt.wikipedia.org/wiki/Resson%C3%A2ncia")),
    "105": mc(
        "Na fabricação de cerveja, **enzimas do malte** quebram o amido antes da fermentação. O texto diz:\n- **alfa-amilase** (67 °C a 72 °C) → carboidratos de **cadeia curta**;\n- **beta-amilase** (55 °C a 65 °C) → carboidratos de **cadeia longa**;\n- as **leveduras** fermentam, de preferência, carboidratos de cadeia **curta** (até três unidades).\n\nA pergunta: uma mosturação a **68 °C** dá um produto final com maior o quê?",
        "Siga o texto passo a passo:\n1. A 68 °C, quem atua é a **alfa-amilase** (faixa de 67 °C a 72 °C).\n2. Ela produz carboidratos de **cadeia curta**.\n3. São justamente esses que as **leveduras fermentam**, transformando açúcar em **álcool** e CO₂.\n\nMais açúcar fermentável → mais álcool. Resposta **D**.",
        {"A": "O amargor da cerveja vem do lúpulo, não da quebra do amido pelas amilases.",
         "B": "Os açúcares curtos são consumidos pelas leveduras; sobra menos açúcar dissolvido, e o líquido tende a ficar **menos** denso, não mais.",
         "C": "Viscosidade maior viria de carboidratos de cadeia longa sobrando na bebida, o que acontece com a beta-amilase, segundo o texto.",
         "E": "Os açúcares produzidos a 68 °C são exatamente os que a levedura come. Eles viram álcool; não sobram como açúcar."},
        "Em questões com várias etapas, monte uma **cadeia de causas**: temperatura → enzima ativa → tipo de açúcar → o que a levedura faz com ele.",
        [rec("cerveja", "correta"), rec("alfa_amilase", "dica"), rec("amido", "C")],
        [cl(QUI, "Compostos de Carbono", "Proteínas e enzimas", "Faixa de temperatura de atuação das amilases"),
         cl(QUI, "Compostos de Carbono", "Fermentação", "Açúcares de cadeia curta e teor alcoólico da cerveja"),
         cl(QUI, "Compostos de Carbono", "Amido, glicogênio e celulose", "Hidrólise do amido na mosturação")],
        "**Objetivo:** usar dados de um texto técnico para prever o efeito da temperatura na atividade enzimática e no produto da fermentação.\n\n**O que facilita:** todas as informações necessárias estão no texto.\n\n**O que dificulta:** é preciso encadear três informações; E (teor de açúcares) atrai quem para na etapa 2 e não lembra que a levedura consome o açúcar.\n\n**Atenção, professor:** na prática cervejeira costuma-se descrever a beta-amilase como a enzima que libera mais açúcar fermentável (maltose) e a alfa-amilase como a que deixa mais dextrinas. A questão define as enzimas de outro jeito; para respondê-la, vale o que o texto diz.\n\n**Dados do INEP:** H25; dificílima.\n\n" + SEM_RES,
        "Proponha um mapa de fluxo da fabricação da cerveja (ou do pão): moagem → mosturação (enzimas) → fervura → fermentação (leveduras). Em cada etapa, os alunos indicam se o processo é químico, biológico ou físico.",
        "Cervejarias artesanais se multiplicaram no Brasil, e o controle da temperatura da mosturação é uma das ferramentas que mudam o corpo, a doçura e o teor alcoólico da bebida.",
        recp("cerveja", "alfa_amilase", "fermentacao")),
    "106": mc(
        "Um refrigerador usa trabalho do compressor para levar calor do lado **frio** para o lado **quente**. Sua qualidade é medida pelo coeficiente de performance:\n\nCOP = T₁ / (T₂ − T₁)\n\nT₁ é a temperatura do lado frio e T₂ a do lado quente (dissipador), **em kelvin**. Um freezer tem **COP = 5,0** e **T₁ = −10 °C**.\n\nA pergunta: qual é, aproximadamente, a temperatura T₂ no dissipador?",
        "**1. Passe T₁ para kelvin:** T₁ = −10 + 273 = **263 K**.\n\n**2. Use a fórmula:** 5 = 263 / (T₂ − 263) → T₂ − 263 = 263 / 5 = **52,6 K**.\n\n**3. Some:** T₂ = 263 + 52,6 = **315,6 K ≈ 316 K** (cerca de 43 °C, compatível com a grade quente atrás de uma geladeira).\n\nResposta **B**.",
        {"A": "658 K seria quase 385 °C: absurdo para a parte de trás de um freezer. Não sai da fórmula com os dados dados.",
         "C": "261 K é **mais frio** que o próprio lado frio (263 K). O dissipador precisa estar mais quente para liberar calor ao ambiente.",
         "D": "53 K é só a **diferença** T₂ − T₁. Faltou somar T₁ de volta.",
         "E": "Temperatura negativa em kelvin não existe: 0 K é o zero absoluto."},
        "Em termodinâmica, **toda temperatura em fórmula vai em kelvin** (some 273). E faça o teste de realidade: o resultado faz sentido?",
        [rec("bomba_calor", "correta"), rec("refrigeracao", "dica")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Máquinas térmicas", "Refrigerador: coeficiente de performance COP = T₁/(T₂ − T₁)"),
         cl(FIS, "O calor e os fenômenos térmicos", "Escalas termométricas", "Conversão de Celsius para kelvin")],
        "**Objetivo:** aplicar uma fórmula dada ao funcionamento de um refrigerador, com conversão de escala.\n\n**O que facilita:** a fórmula é dada; a conta é curta.\n\n**O que dificulta:** isolar T₂ numa fração e lembrar de converter −10 °C para kelvin. Quem usa −10 direto chega a números sem sentido; D pega quem esquece de somar T₁ no fim.\n\n**Dados do INEP:** H23; dificílima.\n\n" + SEM_RES,
        "Peça que os alunos toquem (com cuidado) a grade traseira ou as laterais de uma geladeira em funcionamento e expliquem por que ela esquenta. Depois, discuta por que não se deve encostar a geladeira na parede nem cobrir a grade.",
        "Bombas de calor, que usam o mesmo princípio do refrigerador ao contrário, vêm substituindo aquecedores elétricos e a gás em vários países por gastarem menos energia para aquecer água e ambientes.",
        recp("bomba_calor", "refrigeracao")),
    "107": mc(
        "Um estudante em Brasília (**latitude 16° Sul**) quer calcular a **velocidade linear** de rotação da Terra no lugar onde mora. Dados: raio da Terra = 6 400 km, π = 3 e cos 16° = 0,9. A figura mostra que, na latitude de 16°, o ponto gira num **círculo menor** que o do equador.\n\nA pergunta: qual é essa velocidade, em km/h?",
        "**1. Raio do círculo em Brasília:** r = 6 400 × cos 16° = 6 400 × 0,9 = **5 760 km**.\n\n**2. Distância percorrida numa volta (24 h):** C = 2πr = 2 × 3 × 5 760 = **34 560 km**.\n\n**3. Velocidade:** v = 34 560 / 24 = **1 440 km/h**.\n\nResposta **C**.",
        {"A": "720 km/h é a metade do valor certo: sai de usar só π·r em vez de 2π·r.",
         "B": "800 km/h é a metade de 1 600: combina o erro de A com o esquecimento do cosseno.",
         "D": "1 600 km/h seria a velocidade no **equador** (2 × 3 × 6 400 / 24). Faltou usar o cos 16°, que reduz o raio.",
         "E": "2 880 km/h é o dobro do valor correto; não corresponde a um dia de 24 horas."},
        "Fora do equador, o raio da volta encolhe: **r = R · cos(latitude)**. Depois é só v = 2πr / 24 h.",
        [rec("rotacao_terra", "correta")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Movimento circular uniforme: v = 2πr/T na rotação da Terra"),
         cl("Matemática", "Conhecimentos geométricos", "trigonometria do ângulo agudo", "Raio do paralelo: R·cos(latitude)")],
        "**Objetivo:** calcular a velocidade linear de um ponto da Terra usando trigonometria e movimento circular.\n\n**O que facilita:** os valores de π e do cosseno são dados e deixam as contas inteiras.\n\n**O que dificulta:** perceber na figura que o raio útil é o do paralelo (segmento verde), não o raio da Terra; quem usa 6 400 km chega a D.\n\n**Dados do INEP:** H20; dificílima.\n\n" + SEM_RES,
        "Use um globo e um alfinete preso em Brasília e outro no equador: gire o globo e mostre que os dois completam a volta no mesmo tempo, mas o do equador percorre um círculo maior. Isso separa velocidade angular (igual) de velocidade linear (diferente).",
        "Bases de lançamento de foguetes ficam perto do equador para aproveitar a maior velocidade de rotação. A base de Alcântara, no Maranhão, a cerca de 2° de latitude, é considerada bem localizada por esse motivo.",
        recp("rotacao_terra")),
    "108": mc(
        "O Brasil produz cerca de **30 bilhões de litros de etanol** por ano. Cada litro de etanol gera **10 L de vinhaça**. A cada **1 000 L de vinhaça**, obtêm-se **2,8 L de óleo** de microalgas. A massa de óleo vira praticamente a **mesma massa de biodiesel** (1 : 1). Densidade do óleo: **0,9 kg/L**.\n\nA pergunta: se toda a vinhaça fosse usada, qual seria a massa de biodiesel?",
        "**1. Vinhaça:** 30 × 10⁹ L × 10 = **3 × 10¹¹ L**.\n\n**2. Óleo:** 3 × 10¹¹ L × (2,8 / 1 000) = **8,4 × 10⁸ L**.\n\n**3. Massa de óleo:** 8,4 × 10⁸ L × 0,9 kg/L = **7,56 × 10⁸ kg**.\n\n**4. Biodiesel (1 : 1 em massa):** ≈ **7,6 × 10⁸ kg**.\n\nResposta **C**.",
        {"A": "3,0 × 10¹¹ é o **volume de vinhaça** em litros, a primeira etapa da conta.",
         "B": "8,4 × 10⁸ é o **volume de óleo** em litros. Faltou multiplicar pela densidade para obter massa.",
         "D": "8,4 × 10⁷ esquece o fator 10 da vinhaça **e** a densidade.",
         "E": "7,6 × 10⁷ faz a conta certa, mas esquece que cada litro de etanol gera **10 L** de vinhaça."},
        "Em contas de cadeia, escreva **as unidades em cada etapa** (L de etanol → L de vinhaça → L de óleo → kg de óleo → kg de biodiesel). As alternativas erradas são etapas intermediárias.",
        [rec("vinhaca", "correta"), rec("biocombustivel", "dica"), rec("etanol_br", "analise")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Proporções em cadeia e densidade: vinhaça → óleo → biodiesel"),
         cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Aproveitamento da vinhaça para biodiesel de microalgas")],
        "**Objetivo:** encadear proporções e densidade para estimar uma produção em escala nacional.\n\n**O que facilita:** os números são redondos e a proporção óleo:biodiesel é 1 : 1.\n\n**O que dificulta:** são quatro etapas com potências de 10; cada alternativa errada é um resultado parcial ou um fator esquecido.\n\n**Dados do INEP:** H27; difícil.\n\n" + SEM_RES,
        "Peça que os alunos montem a conta como uma \"linha de produção\", com uma caixa para cada etapa e a unidade escrita embaixo. Depois, troque um dado (por exemplo, 12 L de vinhaça por litro de etanol) e veja como a resposta muda.",
        "A vinhaça é um resíduo produzido em enorme volume pelas usinas de etanol; jogada em rios, polui. Hoje boa parte é usada como fertilizante (fertirrigação) e cresce o uso para produzir biogás e biometano.",
        recp("vinhaca", "biocombustivel", "etanol_br")),
    "109": mc(
        "Uma terapia experimental contra o **diabetes** em jovens usa **células-tronco do próprio paciente**. O procedimento: coletar as células, fazer **imunossupressão com quimioterapia** (\"desligar\" boa parte do sistema imune) e transplantar as células de volta.\n\nA pergunta: qual é o risco dessa biotecnologia?",
        "Nesse tipo de diabetes, o próprio sistema imune ataca as células que produzem insulina. Por isso o tratamento **suprime a imunidade** com quimioterapia. O efeito colateral: com as defesas baixas, o paciente fica muito mais **vulnerável a infecções**, inclusive por micróbios que normalmente não causam doença (infecções **oportunistas**). Resposta **D**.",
        {"A": "As células são **do próprio paciente** (células-tronco adultas). Isso evita o principal debate ético, que envolve células de embriões. E conflito ético não é um risco à saúde do paciente.",
         "B": "Não há rejeição: as células transplantadas são do próprio paciente, e o sistema imune as reconhece como \"próprias\".",
         "C": "Resistência dos receptores à insulina é característica do diabetes **tipo 2**. O texto fala de jovens com **baixa produção** de insulina.",
         "E": "Teste de compatibilidade é para transplante entre pessoas diferentes. Com células do próprio paciente, a compatibilidade é total."},
        "Viu **\"imunossupressão\"** num tratamento? O risco clássico é **infecção**. Viu **\"células do próprio paciente\"**? Elimine rejeição e compatibilidade.",
        [rec("imunossupressao", "correta"), rec("imunodeficiencia", "dica"), rec("diabetes2", "C")],
        [cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Transplante autólogo de células-tronco no diabetes"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Grupos sanguíneos, transplantes e doenças autoimunes", "Imunossupressão e infecções oportunistas")],
        "**Objetivo:** avaliar o risco de uma terapia a partir das etapas descritas.\n\n**O que facilita:** a palavra \"imunossupressão\" está no texto.\n\n**O que dificulta:** B e E são \"riscos clássicos de transplante\" e atraem quem não percebe que as células são do próprio paciente; A atrai pela associação comum entre células-tronco e ética.\n\n**Dados do INEP:** H11; difícil.\n\n" + SEM_RES,
        "Monte com a turma um quadro comparativo: transplante **autólogo** (do próprio paciente) × **alogênico** (de outra pessoa). Para cada um: precisa de compatibilidade? há rejeição? que riscos existem? Use o transplante de medula óssea como exemplo.",
        "Pesquisas brasileiras com células-tronco no diabetes tipo 1, como as feitas em Ribeirão Preto (USP), mostraram que parte dos pacientes ficou anos sem precisar de insulina, mas também registraram os riscos da imunossupressão.",
        recp("imunossupressao", "imunodeficiencia")),
    "110": mc(
        "Água do Aquífero Guarani numa região tem **pH = 4**. Para o consumo, a concentração de H⁺ precisa chegar a **10⁻⁶ mol/L**.\n\nA pergunta: o que deve acontecer com a concentração de H⁺?",
        "**1. Situação atual:** pH 4 → [H⁺] = **10⁻⁴ mol/L**.\n\n**2. Meta:** [H⁺] = **10⁻⁶ mol/L** (pH 6).\n\n**3. Compare:** 10⁻⁴ / 10⁻⁶ = 10² = **100**. A concentração precisa ficar **100 vezes menor**.\n\nResposta **C**.",
        {"A": "\"Duas vezes\" vem de subtrair os pH (6 − 4 = 2). Mas cada unidade de pH vale um fator **10**: duas unidades = 10 × 10 = 100.",
         "B": "Vinte vezes não corresponde a nenhuma potência de 10; parece vir de multiplicar 2 × 10.",
         "D": "A água está ácida demais; a concentração de H⁺ precisa **diminuir**, não aumentar.",
         "E": "Errado duas vezes: o sentido (aumentar) e o fator (duzentas)."},
        "Escala de pH é **logarítmica**: subir 1 unidade de pH = dividir [H⁺] por **10**. Subir 2 unidades = dividir por **100**.",
        [rec("ph", "correta")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Relação logarítmica entre pH e [H⁺]"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição e tratamento de água", "Correção do pH da água para consumo")],
        "**Objetivo:** relacionar variação de pH com variação da concentração de H⁺.\n\n**O que facilita:** os valores são potências de 10 exatas.\n\n**O que dificulta:** a armadilha de tratar o pH como escala linear (A) e de confundir o sentido da correção (D, E).\n\n**Dados do INEP:** H7; difícil.\n\n" + SEM_RES,
        "Faça uma diluição em série com vinagre e indicador (repolho roxo ou papel de pH): 1 mL de vinagre + 9 mL de água, e assim por diante. A cada diluição de 10 vezes, o pH sobe cerca de 1 unidade. Os alunos \"veem\" a escala logarítmica.",
        "O Aquífero Guarani se estende por Brasil, Argentina, Paraguai e Uruguai e abastece muitas cidades. A qualidade da água subterrânea varia com a rocha e com a contaminação da superfície, por isso ela é analisada antes da distribuição.",
        recp("ph")),
}

salvar(PROVA, F)

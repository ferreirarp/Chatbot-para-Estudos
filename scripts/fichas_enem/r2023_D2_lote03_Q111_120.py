#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/2dia/enem2023_2dia.pdf"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/segundo-dia/{s}/"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2023-dia-2/"

novo("obj23", "Resolução comentada do 2º dia do ENEM 2023 (Curso Objetivo, PDF; numeração de outro caderno)", OBJ, "comentario")
SLUG = {
    111: "na-pratica-medida-que-se-aumenta-o-comprimento-barbante-ocorre-reducao-de-qual",
    112: "em-qual-regiao-espectral-se-situa-o-comprimento-de-onda-laser-que-otimiza-o-armazenamento",
    113: "para-que-sinal-bluetooh-seja-detectado-pelas-antenas",
    114: "nas-situacoes-de-aceleracao-e-frenagem-caminhao-tensoes-nas-cordas-1-e-2-em-newton-serao",
    115: "dentro-corpo-vegetal-esses-contaminantes-serao",
    116: "se-o-grupo-dos-microrganismos-decompositores-fosse-exterminado-qual-etapa-nao-ocorreria",
    117: "quantas-radiografias-toracicas-corresponde-dose-de-radiacao-ionizante-qual-um-tripulante-que",
    118: "entre-esses-compostos-aquele-que-conferira-maior-desempenho-como-combustivel-e-o",
    119: "pressao-em-atm-dentro-frasco-no-momento-da-explosao-e-mais-proxima-de",
    120: "em-relacao-situacao-em-que-todas-lampadas-funcionam-apos-queima-de-l2-os-brilhos-das",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
    novo(f"ass{n}", f"Questão {n} do ENEM 2023: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("blog112", "Questão resolvida: leitura de discos ópticos, ENEM 2023 (Blog do Vestibular)", "https://www.blogdovestibular.com/questoes/questao-resolvida-leitura-discos-opticos-enem-2023.html", "comentario")
novo("blog119", "Questão resolvida envolvendo gases, ENEM 2023 (Blog do Vestibular)", "https://www.blogdovestibular.com/questoes/questao-resolvida-envolvendo-gases-do-enem-2023.html", "comentario")
novo("blog120", "Questão resolvida sobre circuitos elétricos, ENEM 2023 (Blog do Vestibular)", "https://www.blogdovestibular.com/questoes/questao-resolvida-sobre-circuitos-eletricos-do-enem-2023.html", "comentario")
# leitura de apoio
novo("atenuacao", "Atenuação", "https://pt.wikipedia.org/wiki/Atenua%C3%A7%C3%A3o", "wikipedia")
novo("intens_acustica", "Intensidade (acústica)", "https://pt.wikipedia.org/wiki/Intensidade_(ac%C3%BAstica)", "wikipedia")
novo("bluray", "Disco Blu-ray", "https://pt.wikipedia.org/wiki/Disco_Blu-ray", "wikipedia")
novo("comp_onda", "Comprimento de onda", "https://pt.wikipedia.org/wiki/Comprimento_de_onda", "wikipedia")
novo("espectro_visivel", "Espectro visível", "https://pt.wikipedia.org/wiki/Espectro_vis%C3%ADvel", "wikipedia")
novo("inverso_quadrado", "Lei do Inverso do Quadrado", "https://pt.wikipedia.org/wiki/Lei_do_Inverso_do_Quadrado", "wikipedia")
novo("atrito", "Atrito", "https://pt.wikipedia.org/wiki/Atrito", "wikipedia")
novo("fitorremediacao", "Fitorremediação", "https://pt.wikipedia.org/wiki/Fitorremedia%C3%A7%C3%A3o", "wikipedia")
novo("aguape", "Jacinto-de-água (aguapé)", "https://pt.wikipedia.org/wiki/Jacinto-de-%C3%A1gua", "wikipedia")
novo("ciclo_n", "Ciclo do nitrogênio", "https://pt.wikipedia.org/wiki/Ciclo_do_nitrog%C3%AAnio", "wikipedia")
novo("dose_equiv", "Dose equivalente (sievert)", "https://pt.wikipedia.org/wiki/Dose_equivalente", "wikipedia")
novo("radiacao_ionizante", "Radiação ionizante", "https://pt.wikipedia.org/wiki/Radia%C3%A7%C3%A3o_ionizante", "wikipedia")
novo("octanagem", "Octanagem", "https://pt.wikipedia.org/wiki/Octanagem", "wikipedia")
novo("isooctano", "2,2,4-Trimetilpentano (isooctano)", "https://pt.wikipedia.org/wiki/2,2,4-Trimetilpentano", "wikipedia")
novo("clapeyron", "Equação de Clapeyron", "https://pt.wikipedia.org/wiki/Equa%C3%A7%C3%A3o_de_Clapeyron", "wikipedia")
novo("circ_serie", "Circuito em série", "https://pt.wikipedia.org/wiki/Circuito_em_s%C3%A9rie", "wikipedia")
novo("circ_paralelo", "Circuito paralelo", "https://pt.wikipedia.org/wiki/Circuito_paralelo", "wikipedia")


def fontes(n, *extra):
    return (ASS.format(n=n), DESC.format(s=SLUG[n])) + extra + (OBJ,)


F = {
    "111": mc(
        "Na tirinha, Cebolinha e Cascão brincam de \"telefone\" com duas latas e um barbante. Eles vão aumentando o comprimento do barbante; todo o resto fica igual.\n\nA pergunta: com o barbante mais longo, qual característica da onda sonora diminui?",
        "O som viaja pelo barbante como vibração. No caminho, parte da energia **se perde** (atrito interno do fio, ar ao redor). Quanto mais longo o barbante, mais energia se perde até chegar à outra lata. A característica ligada à **energia** da onda é a **amplitude** (quanto o meio \"balança\"). Menos energia → amplitude menor → som mais fraco. Resposta **C**.",
        {"A": "Altura (grave ou agudo) depende da **frequência**, que é definida pela fonte (a voz). O barbante longo não deixa a voz mais grave.",
         "B": "O período é o inverso da frequência; como a frequência não muda, o período também não.",
         "D": "A velocidade depende do **meio** (o barbante, sua tensão e material). O enunciado diz que as demais condições não mudaram.",
         "E": "Comprimento de onda = velocidade ÷ frequência. Se as duas não mudam, ele também não."},
        "Separe: **fonte** define frequência (altura, período); **meio** define velocidade; **energia** define amplitude (intensidade, volume).",
        [rec("atenuacao", "correta"), rec("intens_acustica", "dica"), rec("ass111", "analise", "Plataforma Assaad"), rec("desc111", "analise", "Descomplica")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Pulsos e ondas", "Amplitude e energia: atenuação do som num barbante longo"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e comprimento de onda", "Frequência definida pela fonte e velocidade pelo meio")],
        "**Objetivo:** distinguir as grandezas de uma onda e saber quais dependem da fonte, do meio e da energia.\n\n**O que facilita:** a experiência é familiar (telefone de lata).\n\n**O que dificulta:** \"altura\" é confundida com \"volume\" no uso cotidiano; quem pensa \"som mais baixo\" marca A.\n\n**Dados do INEP:** H1 (reconhecer características ou propriedades de fenômenos ondulatórios); classificada como \"dificílima\".",
        "Faça o telefone de lata em sala com barbantes de 2 m, 5 m e 10 m. Os alunos notam que o som fica mais fraco, mas não mais grave. Aproveite para corrigir o uso popular de \"som alto\" (volume) × \"som alto\" (agudo) na Física.",
        "A perda de amplitude com a distância é o que limita cabos de rede e de som; por isso existem repetidores e amplificadores ao longo de linhas longas.",
        recp("atenuacao", "intens_acustica"),
        fontes(111)),
    "112": mc(
        "CDs e DVDs guardam dados em **cavidades microscópicas** lidas por um laser. Cavidades menores = mais dados na mesma área. O limite é a **difração**: a luz se espalha quando encontra obstáculos do tamanho do seu comprimento de onda. Por isso, buscaram-se lasers de **menor comprimento de onda**.\n\nA pergunta: em que região do espectro está o laser que otimiza o armazenamento?",
        "Para ler cavidades pequenas sem que a difração \"borre\" a leitura, o comprimento de onda deve ser o **menor possível**. Entre as opções, ordenando do maior para o menor comprimento de onda: infravermelho > vermelho > verde > azul > **violeta**. O violeta é o de menor comprimento de onda. Resposta **A**.",
        {"B": "O azul tem comprimento de onda menor que verde e vermelho, mas **maior** que o violeta. (O laser do Blu-ray, de 405 nm, é chamado \"azul-violeta\" e confunde muita gente.)",
         "C": "O verde fica no meio do espectro visível; há opções com comprimento de onda menor.",
         "D": "O vermelho é o laser do DVD: comprimento de onda maior, cavidades maiores, menos dados.",
         "E": "O infravermelho (usado no CD) tem o **maior** comprimento de onda das opções: é o pior caso."},
        "Decore a ordem do arco-íris: **vermelho** (maior λ, menor frequência) → laranja → amarelo → verde → azul → anil → **violeta** (menor λ, maior frequência).",
        [rec("comp_onda", "correta"), rec("bluray", "B"), rec("espectro_visivel", "dica"), rec("blog112", "analise", "Blog do Vestibular")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Difração e comprimento de onda na leitura de discos ópticos"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e comprimento de onda", "Ordem das cores no espectro visível")],
        "**Objetivo:** relacionar difração e comprimento de onda e ordenar regiões do espectro.\n\n**O que facilita:** o texto diz explicitamente que se buscam comprimentos de onda menores.\n\n**O que dificulta:** saber a ordem das cores; e o Blu-ray (\"azul\") leva muita gente a marcar B.\n\n**Dados do INEP:** H1 (reconhecer características de fenômenos ondulatórios); classificada como \"dificílima\".",
        "Mostre um CD, um DVD e (se tiver) um Blu-ray e compare capacidades (cerca de 0,7 GB, 4,7 GB e 25 GB por camada) com os lasers usados (infravermelho, vermelho, azul-violeta). Os alunos veem a relação \"menor λ, mais dados\".",
        "A mesma lógica vale na fabricação de chips: a litografia usa luz ultravioleta extrema, de comprimento de onda muito curto, para desenhar circuitos cada vez menores.",
        recp("comp_onda", "bluray", "espectro_visivel"),
        fontes(112, "https://www.blogdovestibular.com/questoes/questao-resolvida-leitura-discos-opticos-enem-2023.html")),
    "113": mc(
        "No bluetooth Classe 2, a antena transmite com **potência 2,4 mW** e conecta aparelhos a até **10 m**. Considere a antena uma fonte pontual que emite ondas **esféricas**, e intensidade = potência ÷ área. Use π = 3.\n\nA pergunta: qual a intensidade mínima (em W/m²) para o sinal ser detectado?",
        "A intensidade mínima é a que chega no limite, a **10 m**. A potência se espalha pela superfície de uma esfera de raio 10 m.\n\n**1. Área:** A = 4πr² = 4 × 3 × 10² = **1.200 m²**.\n\n**2. Potência em watts:** 2,4 mW = **2,4 × 10⁻³ W**.\n\n**3. Intensidade:** I = 2,4 × 10⁻³ ÷ 1.200 = **2,0 × 10⁻⁶ W/m²**. Resposta **A**.",
        {"B": "2,0 × 10⁻⁵ sai de usar 4πr (sem elevar o raio ao quadrado): 2,4 × 10⁻³ ÷ 120.",
         "C": "2,4 × 10⁻⁵ sai de dividir só por r² = 100, esquecendo o fator 4π da área da esfera.",
         "D": "2,4 × 10⁻³ é a própria potência em watts: esquece de dividir pela área.",
         "E": "2,4 × 10⁻¹ não corresponde a nenhum erro que tenhamos conseguido conferir com segurança (um caminho possível é dividir o número 2,4, sem converter mW, pelos 10 m). É cerca de 100 mil vezes maior que o valor correto."},
        "Fonte pontual → a energia se espalha por uma **esfera**: I = P ÷ (4πr²). E converta mW → W antes.",
        [rec("inverso_quadrado", "correta"), rec("ass113", "analise", "Plataforma Assaad"), rec("desc113", "analise", "Descomplica")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação", "Intensidade de onda esférica: I = P/(4πr²) no bluetooth"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Notação Científica", "Conversão mW → W e operações com potências de 10")],
        "**Objetivo:** calcular intensidade de uma onda esférica e trabalhar com notação científica.\n\n**O que facilita:** o enunciado dá a definição de intensidade e o valor de π.\n\n**O que dificulta:** lembrar a área da esfera (4πr²) e converter mW. Cada esquecimento leva a uma alternativa: B (sem o quadrado), C (sem 4π) e D (sem dividir), todas conferidas.\n\n**Dados do INEP:** H23 (avaliar possibilidades de geração, uso ou transformação de energia); classificada como \"impossível\", o nível mais difícil da escala.",
        "Use uma lanterna apontada para a parede a 1 m e a 2 m: a mancha de luz fica 4 vezes maior em área, e o brilho cai. Isso dá sentido ao r² da fórmula. Depois treine conversões de prefixos (m, µ, n).",
        "O alcance curto do bluetooth é uma escolha de projeto: baixa potência economiza bateria e reduz interferência com outros aparelhos.",
        recp("inverso_quadrado"),
        fontes(113)),
    "114": mc(
        "Uma caixa de **200 kg** está presa na carroceria por duas cordas: a **corda 1** fica atrás da caixa (lado da traseira) e a **corda 2** na frente (lado da cabine). O caminhão anda para a direita (cabine na frente). Na **partida**, acelera a 3 m/s²; na **freada**, desacelera a 5 m/s². Atrito estático: μ = 0,2; g = 10 m/s². Em ambos os casos a caixa está na iminência de escorregar.\n\nA pergunta: quais as tensões nas cordas em cada caso?",
        "**Atrito máximo:** μ·M·g = 0,2 × 200 × 10 = **400 N**.\n\n**Partida (a = 3 m/s², para a frente):** a caixa precisa de M·a = 200 × 3 = **600 N** para frente. Ela tende a escorregar para trás, então o atrito aponta para a frente (400 N) e a **corda 2** (da frente) completa: T₂ = 600 − 400 = **200 N**. A corda 1 fica frouxa: T₁ = 0.\n\n**Freada (5 m/s², para trás):** precisa de 200 × 5 = **1.000 N** para trás. A caixa tende a ir para a frente, o atrito aponta para trás (400 N) e a **corda 1** (de trás) completa: T₁ = 1.000 − 400 = **600 N**; T₂ = 0.\n\nResposta **A**.",
        {"B": "1.400 N na freada sai de **somar** o atrito em vez de subtrair (1.000 + 400): atrito no sentido errado.",
         "C": "600 N na partida é M·a sem descontar o atrito; quem faz isso só na partida chega a C.",
         "D": "560 e 960 saem de calcular o atrito como μ·M = 0,2 × 200 = 40 N (esquecendo o g) e ainda trocar as cordas.",
         "E": "640 e 1.040 saem do mesmo atrito de 40 N (sem g), somado em vez de subtraído, e com as cordas trocadas."},
        "Pergunte: **para onde a caixa tende a escorregar** em relação ao caminhão? O atrito aponta ao contrário, e a corda que segura é a do lado oposto ao escorregamento.",
        [rec("atrito", "correta"), rec("ass114", "analise", "Plataforma Assaad"), rec("desc114", "analise", "Descomplica"), rec("obj23", "analise", "Curso Objetivo")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Leis de Newton", "Segunda lei aplicada a carga em caminhão acelerando e freando"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Atrito estático máximo e tração complementar nas cordas")],
        "**Objetivo:** aplicar a 2ª lei de Newton com atrito estático e identificar qual corda trabalha.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** decidir o sentido do atrito e qual corda fica tensa. Cada distrator corresponde a um erro identificável, conferido em Python: atrito somado (B), atrito ignorado na partida (C), atrito sem g (D e E).\n\n**Dados do INEP:** H17 (relacionar informações em diferentes linguagens, como texto e figura); difícil.",
        "Coloque um estojo em cima de um caderno e puxe o caderno de repente para a frente, depois pare de repente. Os alunos veem para onde o estojo \"quer ir\" em cada caso (inércia). Depois desenhem o diagrama de forças da caixa nas duas situações.",
        "Normas de transporte de cargas exigem amarração adequada justamente porque frenagens bruscas exigem forças grandes para segurar a carga; o atrito sozinho raramente basta.",
        recp("atrito"),
        fontes(114)),
    "115": mc(
        "**Biorremediação** é usar seres vivos para reduzir ou neutralizar substâncias tóxicas no ambiente. O **aguapé**, planta aquática, é usado em águas contaminadas por **metais tóxicos**, que são absorvidos para dentro da planta.\n\nA pergunta: o que acontece com esses metais dentro da planta?",
        "Metais (como chumbo, cádmio, mercúrio) são **elementos químicos**: não se \"quebram\" nem viram outra coisa por digestão. A planta os absorve pelas raízes e os **guarda nos tecidos** (vacúolos, paredes celulares). É isso que limpa a água: o metal sai da água e fica **acumulado** na planta, que depois precisa ser retirada e descartada com cuidado. Resposta **B**.",
        {"A": "Enzimas digerem moléculas orgânicas (proteínas, açúcares). Um metal é um elemento; não há o que digerir.",
         "C": "Estômatos trocam gases e vapor de água; metais dissolvidos não saem da planta por eles.",
         "D": "Plantas não têm \"glândulas\" que metabolizem metais, e metal não é transformado em substância não tóxica pelo metabolismo.",
         "E": "Metais não fornecem energia; a fonte de energia da planta é a luz (fotossíntese)."},
        "Metal pesado **não se degrada**: só muda de lugar. Na fitorremediação, ele vai da água para os **tecidos** da planta (bioacumulação).",
        [rec("fitorremediacao", "correta"), rec("aguape", "dica"), rec("bioacumulacao", "A"), rec("ass115", "analise", "Plataforma Assaad")],
        [cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Fitorremediação: aguapé acumula metais tóxicos nos tecidos"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Poluição da água por metais e bioacumulação")],
        "**Objetivo:** entender o destino de um poluente não degradável numa técnica de biorremediação.\n\n**O que facilita:** é a única alternativa coerente com \"metal não se degrada\".\n\n**O que dificulta:** a definição de biorremediação no texto fala em \"degradar\" substâncias, o que puxa para A, D e E.\n\n**Dados do INEP:** H10 (analisar perturbações ambientais, identificando fontes, transporte e destino dos poluentes); classificada como \"dificílima\".",
        "Discuta o \"depois\": o que fazer com o aguapé carregado de metal? Se for comido por animais ou apodrecer na água, o metal volta ao ambiente. Ligue à magnificação trófica e ao descarte de resíduos perigosos.",
        "O aguapé é estudado em pesquisas brasileiras de tratamento de efluentes; ao mesmo tempo, fora de controle, ele vira praga em represas por crescer muito rápido.",
        recp("fitorremediacao", "aguape", "bioacumulacao"),
        fontes(115)),
    "116": mc(
        "A figura mostra o ciclo do nitrogênio em etapas numeradas: **1** gás nitrogênio → amônia; **2** detritos → amônia; **3** amônia → nitrito; **4** nitrito → nitrato; **5** nitrato → gás nitrogênio. Cada etapa é feita por um grupo de microrganismos.\n\nA pergunta: se os **decompositores** fossem exterminados, qual etapa não ocorreria?",
        "Decompositores (bactérias e fungos) quebram a matéria orgânica morta, os **detritos** (restos de seres vivos, fezes, urina), e liberam o nitrogênio deles na forma de **amônia**. Essa etapa se chama **amonificação**: é a seta **2**. Resposta **B**.",
        {"A": "A etapa 1 é a **fixação biológica**: bactérias fixadoras (como as que vivem nas raízes de leguminosas) transformam N₂ do ar em amônia. Não são decompositoras.",
         "C": "A etapa 3 é a primeira parte da **nitrificação** (amônia → nitrito), feita por bactérias nitrificantes quimiossintetizantes.",
         "D": "A etapa 4 é a segunda parte da nitrificação (nitrito → nitrato), também feita por bactérias nitrificantes.",
         "E": "A etapa 5 é a **desnitrificação**: bactérias desnitrificantes devolvem o nitrogênio à atmosfera."},
        "Associe cada grupo à sua etapa: **fixadoras** (N₂ → NH₃), **decompositores** (detritos → NH₃), **nitrificantes** (NH₃ → NO₂⁻ → NO₃⁻), **desnitrificantes** (NO₃⁻ → N₂).",
        [rec("ciclo_n", "correta"), rec("ass116", "analise", "Plataforma Assaad"), rec("desc116", "analise", "Descomplica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Ciclo do nitrogênio: amonificação pelos decompositores"),
         cl(BIO, "Ecologia e ciências ambientais", "Fluxo de energia no ecossistema", "Papel dos decompositores na reciclagem de nutrientes")],
        "**Objetivo:** identificar a etapa do ciclo do nitrogênio realizada pelos decompositores.\n\n**O que facilita:** a palavra \"detritos\" ao lado da seta 2.\n\n**O que dificulta:** quem decorou o ciclo como \"fixação → nitrificação → desnitrificação\" sem a amonificação fica sem saber o papel dos decompositores e chuta 1 (\"produz amônia\").\n\n**Dados do INEP:** H9 (compreender a importância dos ciclos biogeoquímicos); classificada como \"dificílima\".",
        "Peça que os alunos redesenhem a figura e escrevam, ao lado de cada seta, o nome da etapa e o grupo de microrganismos. Depois faça a pergunta inversa: \"e se as bactérias fixadoras sumissem?\".",
        "A compostagem doméstica é um exemplo prático de amonificação: os decompositores devolvem nutrientes ao solo, e o cheiro de amônia indica excesso de nitrogênio na mistura.",
        recp("ciclo_n"),
        fontes(116)),
    "117": mc(
        "Raios cósmicos expõem tripulações de avião à radiação. No trecho Rio–Roma, a dose média na **fase de cruzeiro** é **2 µSv/h**, e o cruzeiro ocupa **80%** do tempo de voo. As tripulações podem voar até **1.000 h por ano**. Uma radiografia de tórax dá **0,2 mSv**.\n\nA pergunta: a dose anual do tripulante equivale a quantas radiografias de tórax?",
        "**1. Horas de cruzeiro no ano:** 80% de 1.000 h = **800 h**.\n\n**2. Dose anual:** 800 h × 2 µSv/h = **1.600 µSv = 1,6 mSv**.\n\n**3. Em radiografias:** 1,6 mSv ÷ 0,2 mSv = **8**. Resposta **A**.",
        {"B": "10 sai de usar as 1.000 h inteiras, esquecendo os 80%: 2.000 µSv = 2 mSv ÷ 0,2 = 10.",
         "C": "80 sai de converter mal a unidade (tratar 0,2 mSv como 20 µSv, como se 1 mSv fosse 100 µSv): 1.600 ÷ 20 = 80. O certo é 1 mSv = 1.000 µSv.",
         "D": "100 combina os dois erros: 1.000 h (sem os 80%) e a conversão errada: 2.000 ÷ 20 = 100.",
         "E": "1.000 é o número de horas de voo por ano, não um número de radiografias; não achamos uma conta de dose que leve a ele."},
        "Converta tudo para a **mesma unidade** antes de dividir: 1 mSv = 1.000 µSv. E não esqueça a porcentagem do tempo de cruzeiro.",
        [rec("dose_equiv", "correta"), rec("radiacao_ionizante", "dica"), rec("ass117", "analise", "Plataforma Assaad"), rec("desc117", "analise", "Descomplica")],
        [cl(FIS, "Conhecimentos básicos e fundamentais", "Sistema Internacional de Unidades", "Prefixos micro e mili: dose de radiação em µSv e mSv"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação", "Radiação ionizante cósmica em voos de alta altitude")],
        "**Objetivo:** calcular uma dose acumulada e comparar com uma referência, convertendo unidades.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** a porcentagem de 80% e a conversão µSv ↔ mSv. Cada erro leva a uma alternativa (B, C, D), todas conferidas.\n\n**Dados do INEP:** H22 (compreender fenômenos da interação entre radiação e matéria e suas implicações); classificada como \"dificílima\".",
        "Monte uma tabela de doses típicas (radiografia de tórax, tomografia, um voo longo, radiação natural anual) e peça que os alunos comparem em uma única unidade. É um bom treino de prefixos e desmonta exageros sobre o perigo de exames.",
        "A exposição de tripulações à radiação cósmica é monitorada em vários países; quanto mais alta a altitude e mais próximo dos polos, maior a dose.",
        recp("dose_equiv", "radiacao_ionizante"),
        fontes(117)),
    "118": mc(
        "A gasolina é uma mistura de hidrocarbonetos **saturados** com **8 a 12 carbonos**. A de alto desempenho precisa de muitos hidrocarbonetos de **cadeia ramificada**, que resistem à compressão e só pegam fogo com a faísca da vela. O quadro lista: I n-decano; II n-heptano; III 2,2,4-trimetilpentano; IV 3-etil-4-metilex-1-eno; V 3-etil-2-metilpentan-1-ol.\n\nA pergunta: qual composto dá maior desempenho?",
        "Aplique os três critérios do texto:\n- **hidrocarboneto saturado**: elimina IV (tem dupla, \"-eno\") e V (é álcool, \"-ol\");\n- **8 a 12 carbonos**: elimina II (heptano tem 7);\n- **ramificado**: entre I (decano, cadeia reta) e III (pentano com três metilas = 8 carbonos, bem ramificado), fica o **III**.\n\nO 2,2,4-trimetilpentano é o **isooctano**, que é justamente a referência 100 da escala de octanagem. Resposta **C**.",
        {"A": "O n-decano é saturado e tem 10 carbonos, mas é de cadeia **normal** (sem ramificação), o que o torna menos resistente à compressão.",
         "B": "O n-heptano tem 7 carbonos (fora da faixa) e cadeia reta; é a referência **zero** da escala de octanagem.",
         "D": "O \"-eno\" indica ligação dupla: não é saturado, como o texto exige.",
         "E": "O \"-ol\" indica álcool: não é hidrocarboneto."},
        "Use o texto como lista de filtros: saturado → 8 a 12 C → ramificado. Leia os sufixos: **-ano** (saturado), **-eno** (dupla), **-ol** (álcool).",
        [rec("isooctano", "correta"), rec("octanagem", "B"), rec("ass118", "analise", "Plataforma Assaad"), rec("desc118", "analise", "Descomplica")],
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de Hidrocarbonetos", "Cadeias ramificadas e octanagem: isooctano na gasolina"),
         cl(QUI, "Energias Químicas no Cotidiano", "Petróleo, gás natural e carvão", "Qualidade da gasolina e resistência à detonação")],
        "**Objetivo:** aplicar critérios de estrutura (saturação, número de carbonos, ramificação) usando nomenclatura.\n\n**O que facilita:** o texto dá todos os critérios.\n\n**O que dificulta:** contar os carbonos de \"2,2,4-trimetilpentano\" (5 + 3 = 8) e reconhecer sufixos. O n-decano (A) atrai quem só verifica o número de carbonos.\n\n**Dados do INEP:** H18 (relacionar propriedades de produtos às finalidades a que se destinam); difícil.",
        "Desenhe a estrutura do 2,2,4-trimetilpentano e do n-octano e peça que os alunos contem os carbonos. Depois explique a escala de octanagem: isooctano = 100, n-heptano = 0.",
        "A octanagem aparece na bomba de combustível (gasolina comum × aditivada/premium). No Brasil, a mistura de etanol à gasolina também ajuda a elevar a octanagem.",
        recp("isooctano", "octanagem"),
        fontes(118)),
    "119": mc(
        "Frascos de aerossol explodem quando incinerados: o calor vaporiza o conteúdo e a pressão sobe. Suponha um frasco de **100 mL** com **0,1 mol** de gás a **650 °C**. R = 0,082 L·atm/(mol·K).\n\nA pergunta: qual a pressão no momento da explosão?",
        "Use a equação dos gases ideais, **PV = nRT**, com as unidades de R (litro, atm, kelvin).\n\n**1. Volume:** 100 mL = **0,1 L**.\n\n**2. Temperatura:** 650 + 273 = **923 K**.\n\n**3. Pressão:** P = (0,1 × 0,082 × 923) ÷ 0,1 ≈ **75,7 atm ≈ 76 atm**. Resposta **C**.",
        {"A": "756 sai de errar o volume por um fator 10 (usar 0,01 L) ou de usar n = 1 mol: ambos dão ≈ 757 atm.",
         "B": "533 sai de usar 650 em vez de 923 K (temperatura em °C) e, além disso, o volume como 0,01 L.",
         "D": "53 sai de usar a temperatura em **°C** (650) em vez de kelvin: 0,1 × 0,082 × 650 ÷ 0,1 ≈ 53.",
         "E": "13 não corresponde a nenhum erro que tenhamos conferido; está muito abaixo do valor obtido com os dados (≈ 76 atm)."},
        "Em PV = nRT, temperatura **sempre em kelvin** e volume nas unidades de R (aqui, litros).",
        [rec("clapeyron", "correta"), rec("ass119", "analise", "Plataforma Assaad"), rec("blog119", "analise", "Blog do Vestibular"), rec("desc119", "analise", "Descomplica")],
        [cl(QUI, "Transformações Químicas", "Equação geral dos gases ideais, Princípio de Avogadro, conceito de molécula; massa molar, volume molar dos gases", "PV = nRT: pressão num aerossol aquecido a 650 °C"),
         cl(FIS, "O calor e os fenômenos térmicos", "Comportamento de Gases ideais", "Conversão de °C para K em cálculos com gases")],
        "**Objetivo:** aplicar a equação de Clapeyron com conversões de unidade.\n\n**O que facilita:** os valores se simplificam (0,1 no numerador e no denominador).\n\n**O que dificulta:** esquecer de converter °C → K leva a 53 (D), e errar o volume leva a 756 (A). Ambos conferidos.\n\n**Dados do INEP:** H21 (utilizar leis físicas ou químicas para interpretar processos no contexto da termodinâmica); difícil.",
        "Leia com a turma o aviso \"não incinerar\" dos rótulos de aerossol e peça que calculem a pressão do frasco a 25 °C e a 650 °C com a mesma quantidade de gás. A razão entre as duas mostra o efeito da temperatura absoluta.",
        "O texto-base é uma cartilha de limpeza urbana: queimar lixo a céu aberto, além de poluir o ar, causa acidentes com embalagens pressurizadas.",
        recp("clapeyron"),
        fontes(119, "https://www.blogdovestibular.com/questoes/questao-resolvida-envolvendo-gases-do-enem-2023.html")),
    "120": mc(
        "Três lâmpadas idênticas (L₁, L₂, L₃). Cada uma está **em paralelo com um resistor R**, formando um conjunto. Os três conjuntos estão **em série** com a fonte. Todas brilham igual. Depois, **L₂ queima** (vira um fio aberto) e as outras continuam acesas.\n\nA pergunta: comparado a antes, como fica o brilho das lâmpadas?",
        "**Antes:** cada conjunto tem resistência menor que R (lâmpada e resistor em paralelo dividem a corrente).\n\n**Depois:** no conjunto 2 sobra só o resistor R → a resistência desse conjunto **aumenta**. Como os conjuntos estão em série, a **resistência total aumenta** e a **corrente total diminui**.\n\nL₁ e L₃ recebem uma fração fixa da corrente total (seus conjuntos não mudaram); com menos corrente, elas brilham **menos**. (Teste com números: lâmpada = R = 1 Ω e fonte de 3 V → antes, cada lâmpada dissipa 1 W; depois, ≈ 0,56 W.) E L₂, queimada, não brilha. Todas ficam **menos intensas**. Resposta **C**.",
        {"A": "Seria verdade se cada lâmpada estivesse ligada direto na fonte (em paralelo). Aqui os conjuntos estão em série, e mudar um afeta a corrente de todos.",
         "B": "É a intuição de quem pensa que \"sobra mais corrente\" para as outras. Mas a resistência total aumentou, então a corrente total **caiu**.",
         "D": "L₁ e L₃ estão em conjuntos idênticos, na mesma linha em série: recebem a mesma corrente e mudam igualmente. Não há motivo para L₃ ficar igual.",
         "E": "Pelo mesmo motivo de D: L₁ e L₃ são simétricas no circuito; não podem variar em sentidos opostos."},
        "Componente que queima vira **circuito aberto**: no trecho em paralelo, a resistência sobe. Em série, resistência total maior = corrente menor para todos.",
        [rec("circ_serie", "correta"), rec("circ_paralelo", "A"), rec("blog120", "analise", "Blog do Vestibular"), rec("ass120", "analise", "Plataforma Assaad")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Associação mista: lâmpada em paralelo com resistor, conjuntos em série"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Brilho da lâmpada e potência dissipada após queima de L₂")],
        "**Objetivo:** prever o efeito de um componente aberto numa associação mista.\n\n**O que facilita:** o circuito é simétrico.\n\n**O que dificulta:** a intuição de que \"as outras recebem mais\" (B) e a falta de prática com associação mista. Segundo os resultados de busca desta pesquisa, um gabarito extraoficial chegou a listar D; o gabarito oficial é C.\n\n**Dados do INEP:** H5 (dimensionar circuitos ou dispositivos elétricos de uso cotidiano); classificada como \"impossível\", o nível mais difícil da escala.",
        "Monte o circuito num simulador (como o PhET \"Kit de construção de circuitos\") e queime L₂ ao vivo. Antes, peça que cada aluno escreva sua previsão; a surpresa ajuda a fixar o conceito.",
        "Pisca-piscas antigos de Natal tinham lâmpadas em série, e uma queimada apagava tudo; versões posteriores incluíram desvios em paralelo para que o restante continuasse aceso, ideia parecida com a do circuito da questão.",
        recp("circ_serie", "circ_paralelo"),
        fontes(120, "https://www.blogdovestibular.com/questoes/questao-resolvida-sobre-circuitos-eletricos-do-enem-2023.html")),
}

salvar(PROVA, F)

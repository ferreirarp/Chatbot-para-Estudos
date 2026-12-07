#!/usr/bin/env python3
"""ENEM 2024, reaplicação (PPL), 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
import base
from base import cl, mc, novo, rec, recp, salvar

base.DATA = "2026-12-07"
PROVA = "2024_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024-ppl-dia-2/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-2-questao-{n}"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2024-2/2dia/enem2024-2_2dia.pdf"
BRENO = "https://salinhadobreno.com.br/questoes-enem-fisica/2024-ppl/"
WP = "https://pt.wikipedia.org/wiki/"

novo("objetivo", "Resolução comentada da 2ª aplicação do ENEM 2024, 2º dia (Curso Objetivo, PDF)", OBJ, "comentario")
for n in (101, 102, 103, 106, 107, 110):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (Plataforma Assaad)", ASS.format(n=n), "comentario")
for n in (105, 108, 109):
    novo(f"mem{n}", f"Questão {n} resolvida passo a passo (Memorize Vestibular)", MEM.format(n=n), "comentario")
novo("breno103", "Questão 103: cronômetro e frequência da rede (Salinha do Breno)", BRENO + "questao-103-cronometro-frequencia-rede/", "comentario")
novo("breno104", "Questão 104: suspensão com molas cortadas (Salinha do Breno)", BRENO + "questao-104-suspensao-molas-cortadas/", "comentario")
novo("breno105", "Questão 105: balão meteorológico e ozônio (Salinha do Breno)", BRENO + "questao-105-balao-meteorologico-ozonio/", "comentario")
novo("breno107", "Questão 107: melancia, melão e maçã em queda (Salinha do Breno)", BRENO + "questao-107-melancia-melao-maca-queda/", "comentario")
novo("percloro", "Percloroetileno", WP + "Percloroetileno", "wikipedia")
novo("lavagem_seco", "Lavagem a seco", WP + "Lavagem_a_seco", "wikipedia")
novo("hooke", "Lei de Hooke", WP + "Lei_de_Hooke", "wikipedia")
novo("oscilador", "Oscilador harmônico", WP + "Oscilador_harm%C3%B4nico", "wikipedia")
novo("vibracao", "Vibração (inclui regimes de amortecimento)", WP + "Vibra%C3%A7%C3%A3o", "wikipedia")
novo("leis_gases", "Leis dos gases", WP + "Leis_dos_gases", "wikipedia")
novo("lei_geral_gases", "Lei geral dos gases", WP + "Lei_geral_dos_gases", "wikipedia")
novo("queda_livre", "Queda livre", WP + "Queda_livre", "wikipedia")
novo("eletrolise", "Eletrólise", WP + "Eletr%C3%B3lise", "wikipedia")
novo("acido_sulfurico", "Ácido sulfúrico", WP + "%C3%81cido_sulf%C3%BArico", "wikipedia")
novo("nox", "Estado de oxidação", WP + "N%C3%BAmero_de_oxida%C3%A7%C3%A3o", "wikipedia")
novo("oxibio", "Plástico oxibiodegradável", WP + "Pl%C3%A1stico_oxibiodegrad%C3%A1vel", "wikipedia")
novo("bioplastico", "Bioplástico", WP + "Biopl%C3%A1stico", "wikipedia")
novo("sal_light", "Sal light", WP + "Sal_light", "wikipedia")
novo("sal_cozinha", "Sal de cozinha", WP + "Sal_de_cozinha", "wikipedia")

F = {
    "101": mc(
        "Um carro emite **3.000 kg de CO₂ por ano** (massa molar 44 g/mol). O dono quer compensar plantando angico-branco. Dados da árvore: cada **1.000 m²** de plantio tem **3.520 kg** de massa arbórea, e essa massa tem **50% de carbono** (massa molar do C: 12 g/mol).\n\nA pergunta: qual a menor área de plantio que compensa as emissões?",
        "A árvore fixa **carbono**, então primeiro descubra quanto carbono há nos 3.000 kg de CO₂.\n\n**1. Carbono emitido:** em 44 g de CO₂ há 12 g de C. Logo, 3.000 × 12/44 ≈ **818 kg de C**.\n\n**2. Carbono por 1.000 m²:** 50% de 3.520 kg = **1.760 kg de C**.\n\n**3. Área (regra de três):** 1.760 kg → 1.000 m²; 818 kg → x. x = 818 × 1.000 / 1.760 ≈ **465 m²**. Resposta **B**.",
        {"A": "≈ 232 m² sai de converter o CO₂ em carbono, mas esquecer que só **metade** da massa da árvore é carbono (818 ÷ 3.520 × 1.000).",
         "C": "≈ 852 m² sai de comparar os 3.000 kg de **CO₂** direto com os 3.520 kg de **massa arbórea**, sem converter CO₂ em carbono e sem os 50% (3.000 ÷ 3.520 × 1.000).",
         "D": "≈ 1.705 m² sai de usar os 50% corretamente, mas comparar com 3.000 kg de **CO₂** em vez do carbono contido nele (3.000 ÷ 1.760 × 1.000).",
         "E": "Não encontramos uma conta natural com os dados que dê 2.000 m². É mais de quatro vezes o valor correto e maior até que os erros de D; nenhuma etapa do problema leva a esse número."},
        "Em compensação de carbono, compare **carbono com carbono**: converta CO₂ em C (× 12/44) e a massa da árvore em C (× % de carbono).",
        [rec("sequestro_c", "correta"), rec("ass101", "analise", "Plataforma Assaad")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Massa de carbono contida no CO₂ (12/44)"),
         cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Fixação de carbono por plantio de árvores")],
        "**Objetivo:** fazer uma estequiometria em etapas (CO₂ → C) e uma proporção com porcentagem.\n\n**O que facilita:** os números são dados prontos; não há equação química para balancear.\n\n**O que dificulta:** são duas conversões e cada alternativa errada corresponde a esquecer uma delas (A, C e D, conferido nas contas). Por isso a questão ficou entre as mais difíceis da prova.\n\n**Dados do INEP:** habilidade H12; dificuldade muito difícil (dificílima).",
        "Peça que cada aluno estime as emissões de CO₂ de um trajeto (ônibus, carro, moto) e calcule a área de árvores para compensar, usando os dados da questão. Discuta o que a compensação **não** resolve (as árvores levam anos para crescer).",
        "Programas de \"neutralização de carbono\" vendidos por empresas e eventos usam esse tipo de cálculo. A qualidade dos créditos de carbono florestais é hoje muito debatida, porque nem todo plantio permanece de pé.",
        recp("sequestro_c", "ciclo_carbono"),
        (ASS.format(n=101),)),
    "102": mc(
        "Na **lavagem a seco**, o solvente precisa dissolver manchas **lipofílicas** (óleos, ceras, gorduras), que são **apolares**. O texto diz que ele faz isso \"por apresentar polaridade similar\".\n\nAs alternativas mostram cinco moléculas: (A) 1,2-dicloroeteno com os dois Cl do mesmo lado; (B) tetracloroeteno, com quatro Cl; (C) clorofórmio, CHCl₃; (D) tricloroeteno, com três Cl e um H; (E) etanol.\n\nA pergunta: qual é o solvente mais efetivo?",
        "\"Semelhante dissolve semelhante\": gordura é apolar, então o solvente deve ser **apolar**. No **tetracloroeteno (B)**, os quatro átomos de Cl estão distribuídos de forma **simétrica** em volta da ligação dupla. Cada ligação C–Cl é polar, mas os efeitos se cancelam e a molécula fica **apolar**. Resposta **B**. (É o percloroetileno, o solvente mais usado nas lavanderias a seco.)",
        {"A": "Com os dois Cl do mesmo lado, os efeitos das ligações C–Cl se somam: a molécula é **polar**.",
         "C": "No clorofórmio, três Cl e um H em volta do carbono não se compensam: a molécula é **polar**.",
         "D": "Três Cl e um H tornam a molécula assimétrica e levemente polar. Ela até já foi usada em lavagem a seco, mas é menos apolar que a de B, que é perfeitamente simétrica.",
         "E": "O etanol tem o grupo –OH, faz ligações de hidrogênio e é **polar**: mistura-se bem com água, não com gordura."},
        "Para saber se uma molécula é polar, olhe a **simetria**: átomos iguais distribuídos por igual em volta do centro = apolar.",
        [rec("percloro", "correta"), rec("lavagem_seco", "D"), rec("ass102", "analise", "Plataforma Assaad")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Simetria molecular e polaridade de solventes clorados"),
         cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Semelhante dissolve semelhante: solvente apolar para gorduras")],
        "**Objetivo:** prever a polaridade de moléculas pela geometria e relacioná-la à solubilidade.\n\n**O que facilita:** o texto dá a regra (polaridade similar à das gorduras).\n\n**O que dificulta:** todas as moléculas cloradas têm ligações polares; é preciso olhar a simetria da molécula inteira, não as ligações isoladas. D é a mais traiçoeira, porque também é um solvente de lavagem a seco historicamente usado.\n\n**Dados do INEP:** habilidade H24; dificuldade muito difícil (dificílima).",
        "Use modelos moleculares (ou bolinhas e palitos) para montar as moléculas A, B e D e desenhar as setas de polaridade de cada ligação. Os alunos veem as setas se cancelarem só em B.",
        "O percloroetileno é eficiente, mas é tóxico e classificado como provável cancerígeno; vários países restringem o uso e incentivam a \"lavagem úmida\" profissional e solventes alternativos.",
        recp("percloro", "lavagem_seco"),
        (ASS.format(n=102),)),
    "103": mc(
        "Um cronômetro importado mede o tempo **contando os ciclos da tensão da rede**. Ele foi calibrado para uma rede de **50 Hz**, mas no laboratório a rede é de **60 Hz**. O técnico mede um evento que dura **60 s**.\n\nA pergunta: que tempo o cronômetro mostra?",
        "O aparelho \"pensa\" que cada segundo tem **50 ciclos**.\n\n**1. Ciclos reais em 60 s:** a rede de 60 Hz dá 60 ciclos por segundo → 60 × 60 = **3.600 ciclos**.\n\n**2. Tempo que o aparelho mostra:** ele divide os ciclos contados por 50 → 3.600 ÷ 50 = **72 s**.\n\nO cronômetro **adianta**, porque recebe ciclos mais depressa do que espera. Resposta **D**.",
        {"A": "10 é a **diferença** entre 60 Hz e 50 Hz. Não é um tempo medido.",
         "B": "50 s sai de inverter a proporção (60 × 50/60). Mas o aparelho conta **mais** ciclos do que espera, então deve mostrar **mais** tempo, não menos.",
         "C": "60 s seria a leitura de um cronômetro bem calibrado. O enunciado diz que o valor mostrado é diferente.",
         "E": "132 s sai de multiplicar 60 por 110/50, misturando a **tensão** (110 V) com a frequência. A tensão não entra na contagem de ciclos."},
        "Se o aparelho conta \"eventos\", pense: **quantos eventos aconteceram de verdade** e **quantos ele acha que formam 1 segundo**.",
        [rec("breno103", "correta", "Salinha do Breno"), rec("ass103", "analise", "Plataforma Assaad")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Contagem de ciclos da rede de 50 Hz × 60 Hz"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Correntes contínua e alternada", "Frequência da tensão alternada da rede elétrica")],
        "**Objetivo:** usar o conceito de frequência (ciclos por segundo) para corrigir uma medida.\n\n**O que facilita:** a conta é curta.\n\n**O que dificulta:** decidir o sentido da proporção (o aparelho adianta ou atrasa?). Quem inverte marca B. A tensão 110 V/220 V é informação que distrai (E).\n\n**Dados do INEP:** habilidade H6; dificuldade muito difícil (dificílima).",
        "Simule com palmas: um aluno bate 60 palmas por \"minuto\" e outro conta \"um segundo\" a cada 50 palmas. Depois, pergunte por que aparelhos importados de países com rede de 50 Hz (como boa parte da Europa) podem dar problema no Brasil, que usa 60 Hz.",
        "Relógios de parede e de fornos que usam a rede elétrica como referência dependem da frequência estável fornecida pelo sistema elétrico. Por isso os operadores de rede controlam a frequência com precisão.",
        recp("breno103"),
        (ASS.format(n=103), BRENO + "questao-103-cronometro-frequencia-rede/")),
    "104": mc(
        "A suspensão do carro é um sistema massa-mola com amortecedor. A frequência natural é **w₀ = √(k/m)**. O texto define três comportamentos em relação a um parâmetro fixo **b**:\n- w₀ = b: volta rápido, sem oscilar (projeto original);\n- **w₀ > b: oscila algumas vezes até parar**;\n- w₀ < b: não oscila e volta devagar.\n\nO dono **corta as molas pela metade** e mantém a massa total. A pergunta: o que muda?",
        "**1. A mola fica mais dura:** uma mola com metade do comprimento se deforma metade para a mesma força. Pela lei de Hooke (F = k·x), se x cai pela metade com a mesma F, **k dobra**.\n\n**2. A frequência sobe:** com m igual, w₀ = √(2k/m) = √2 × w₀ original ≈ 1,41 vez maior.\n\n**3. Comparação com b:** antes w₀ = b; agora **w₀ > b**, e o sistema **passa a oscilar** algumas vezes antes de parar. Resposta **B**.",
        {"A": "A constante **aumenta** com o corte, não diminui. E com k maior o sistema passa a oscilar.",
         "C": "Erra o sentido de k (que aumenta) e o comportamento: voltar devagar seria o caso w₀ < b.",
         "D": "Voltar rapidamente sem oscilar é o caso original (w₀ = b). Como k mudou, w₀ também mudou.",
         "E": "Acerta que k aumenta, mas k maior dá w₀ **maior** que b, e o caso \"volta lentamente\" corresponde a w₀ **menor** que b."},
        "Mola mais **curta** = mola mais **dura** (k maior). E k maior → frequência w₀ = √(k/m) maior.",
        [rec("hooke", "correta"), rec("vibracao", "E"), rec("breno104", "analise", "Salinha do Breno")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Leis de Newton", "Lei de Hooke: constante elástica de mola cortada pela metade (k dobra)"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Frequência natural w₀ = √(k/m) e regimes de amortecimento")],
        "**Objetivo:** relacionar o comprimento da mola com a constante elástica e prever o regime de amortecimento.\n\n**O que facilita:** o texto define os três regimes com desigualdades simples.\n\n**O que dificulta:** a intuição de que mola menor seria \"mais fraca\" (leva a A, C e D) e o fato de a relação k ∝ 1/comprimento raramente ser trabalhada no ensino médio. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H1; dificuldade classificada como \"impossível\" (a faixa mais alta).",
        "Com duas molas iguais de caneta (ou elásticos), pendure o mesmo peso numa mola inteira e na metade de outra; meça as deformações. Depois discuta por que carros \"rebaixados\" com molas cortadas ficam mais duros e quicam.",
        "Rebaixar a suspensão cortando molas é proibido sem autorização técnica em muitos casos, porque altera a dirigibilidade e a frenagem do carro.",
        recp("hooke", "oscilador", "vibracao"),
        (BRENO + "questao-104-suspensao-molas-cortadas/",)),
    "105": mc(
        "Um balão meteorológico deve estourar a **20 km de altitude**. Os gráficos dão a temperatura e a pressão da atmosfera em função da altitude. Considere os gases ideais e a pressão interna igual à externa.\n\nA pergunta: quantas vezes o **raio** do balão deve aumentar até essa altitude?",
        "**1. Leitura dos gráficos:** no nível do mar, T ≈ 300 K e P ≈ 100 kPa. A 20 km, T ≈ 240 K e P ≈ 10 kPa.\n\n**2. Volume (lei geral dos gases, mesma quantidade de gás):** V₂/V₁ = (P₁/P₂) × (T₂/T₁) = (100/10) × (240/300) = 10 × 0,8 = **8**.\n\n**3. Raio:** o volume de uma esfera é proporcional a r³. Se o volume fica 8 vezes maior, o raio aumenta ∛8 = **2 vezes**. Resposta **D**.",
        {"A": "10 é só a razão das **pressões** (100/10), sem a correção da temperatura e sem passar de volume para raio.",
         "B": "8 é a razão dos **volumes**. A pergunta é sobre o **raio**: falta tirar a raiz cúbica.",
         "C": "2,83 = √8: tirou a raiz **quadrada** do aumento de volume, como se fosse área. Volume varia com o cubo do raio.",
         "E": "1,25 = 300/240 é só a razão das **temperaturas**, e ainda invertida: o resfriamento diminui o volume, não aumenta."},
        "Gás que muda P e T: use **P·V/T = constante**. E lembre: em esfera, **V ∝ r³** (raio = raiz cúbica do fator de volume).",
        [rec("lei_geral_gases", "correta"), rec("leis_gases", "dica"), rec("breno105", "C", "Salinha do Breno"), rec("mem105", "analise", "Memorize Vestibular")],
        [cl(QUI, "Transformações Químicas", "Sistemas Gasosos: Lei dos gases", "Expansão de balão meteorológico: P·V/T constante"),
         cl(FIS, "O calor e os fenômenos térmicos", "Comportamento de Gases ideais", "Variação de pressão e temperatura com a altitude")],
        "**Objetivo:** aplicar a lei geral dos gases com dados lidos em gráficos e relacionar volume e raio.\n\n**O que facilita:** os valores a 20 km caem em números redondos nos gráficos.\n\n**O que dificulta:** são três passos (leitura de dois gráficos, lei dos gases, raiz cúbica) e cada alternativa errada corresponde a parar ou errar num deles (conferido nas contas). Uma das mais difíceis da prova.\n\n**Dados do INEP:** habilidade H21; dificuldade classificada como \"impossível\" (a faixa mais alta).",
        "Encha um balão de festa, meça a circunferência e coloque-o no congelador por alguns minutos; meça de novo. Depois, mostre vídeos de balões meteorológicos estourando na estratosfera e peça uma estimativa do tamanho final.",
        "Balões meteorológicos são lançados todos os dias, inclusive no Brasil, para medir temperatura, umidade e vento em altitude. Os dados alimentam as previsões do tempo.",
        recp("lei_geral_gases", "leis_gases", "breno105"),
        (MEM.format(n=105), BRENO + "questao-105-balao-meteorologico-ozonio/")),
    "106": mc(
        "O máximo recomendado é cerca de **5 g de NaCl por dia**, mas o brasileiro consome **12 g de sal**. O **sal light** tem **50% de NaCl e 50% de KCl** em massa. Massas molares: Na = 23; Cl = 35,5 g/mol.\n\nA pergunta: mesmo consumindo só sal light, qual será a massa de **sódio** ingerida em excesso?",
        "**1. NaCl ingerido:** 12 g de sal light × 50% = **6 g de NaCl**.\n\n**2. Fração de sódio no NaCl:** 23/(23 + 35,5) = 23/58,5 ≈ 0,393.\n\n**3. Sódio ingerido:** 6 × 0,393 ≈ **2,36 g**. Sódio no limite recomendado: 5 × 0,393 ≈ **1,97 g**.\n\n**4. Excesso:** 2,36 − 1,97 ≈ **0,39 g ≈ 0,4 g**. Resposta **A**.\n\n(Atalho: excesso de NaCl = 6 − 5 = 1 g; sódio nesse 1 g ≈ 0,39 g.)",
        {"B": "1,0 g é o excesso de **NaCl** (6 − 5). A pergunta pede o excesso de **sódio**: falta multiplicar por 23/58,5.",
         "C": "≈ 1,4 g sai de calcular o excesso de sal light (12 − 5 = 7 g), pegar 50% (3,5 g de NaCl) e converter em sódio. O erro é tratar o limite de 5 g como se fosse de sal light, e não de NaCl.",
         "D": "≈ 2,8 g é o excesso de sódio se a pessoa usasse **sal comum** (12 g de NaCl): (12 − 5) × 0,393. Ignora o sal light.",
         "E": "3,5 g é a massa de NaCl em 7 g de sal light (o mesmo raciocínio de C), sem converter para sódio."},
        "Ao ler \"massa de **sódio**\", lembre que o NaCl não é só sódio: multiplique por **23/58,5 (≈ 40%)**.",
        [rec("sal_light", "correta"), rec("sal_cozinha", "dica"), rec("hipertensao", "analise"), rec("ass106", "C", "Plataforma Assaad")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Massa de sódio em NaCl (fração 23/58,5)"),
         cl(BIO, "Qualidade de vida das populações humanas", "Aspectos sociais da biologia: uso indevido de drogas; gravidez na adolescência; obesidade", "Consumo excessivo de sódio e hipertensão")],
        "**Objetivo:** calcular a massa de um elemento numa substância e comparar com um limite.\n\n**O que facilita:** as massas molares são dadas.\n\n**O que dificulta:** cada etapa tem um erro tentador (não converter em sódio, ignorar o sal light, aplicar os 50% no limite), e cada um leva a uma alternativa (conferido nas contas).\n\n**Dados do INEP:** habilidade H7; dificuldade muito difícil (dificílima).",
        "Leve rótulos de alimentos industrializados e peça que os alunos convertam o sódio informado em \"gramas de sal\" (÷ 0,39). Compare com o limite diário.",
        "A OMS recomenda menos de 2 g de sódio por dia (cerca de 5 g de sal). Substitutos com cloreto de potássio são estimulados, mas pessoas com doença renal precisam de orientação médica antes de usá-los.",
        recp("sal_light", "hipertensao"),
        (ASS.format(n=106),)),
    "107": mc(
        "Uma melancia, um melão e uma maçã estão numa prateleira a 50 cm do chão. A prateleira é retirada e as três frutas caem **ao mesmo tempo**. Despreze a resistência do ar.\n\nA pergunta: como se comparam os tempos de queda t₁ (melancia), t₂ (melão) e t₃ (maçã)?",
        "Sem resistência do ar, todos os corpos caem com a **mesma aceleração** (g), não importa a massa ou o tamanho. Partindo do repouso e da mesma altura, o tempo é t = √(2h/g), que **não depende da massa**. Então **t₁ = t₂ = t₃**. Resposta **A**.\n\n(Se as frutas estiverem com as bases na mesma altura, como na prateleira, elas percorrem a mesma distância até o chão.)",
        {"B": "Coloca a melancia como a **mais lenta**, como se ser maior atrasasse a queda (o que só aconteceria pela resistência do ar, que o enunciado manda desprezar). Sem ar, os tempos são iguais.",
         "C": "É a intuição \"mais pesado cai mais rápido\" (t₁ menor). Galileu mostrou que, sem resistência do ar, isso não acontece.",
         "D": "Não há motivo físico para o melão (de massa intermediária) cair mais depressa que as duas outras frutas.",
         "E": "Também não há razão para o melão ser o mais lento. Sem ar, massa e tamanho não mudam o tempo de queda."},
        "**Desprezando o ar, tudo cai junto.** A massa aparece no peso e na inércia e se cancela.",
        [rec("queda_livre", "correta"), rec("breno107", "C", "Salinha do Breno"), rec("ass107", "analise", "Plataforma Assaad")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Queda livre: tempo independe da massa"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Relação histórica entre força e movimento", "Aristóteles × Galileu na queda dos corpos")],
        "**Objetivo:** aplicar o resultado de Galileu (aceleração da gravidade igual para todos os corpos).\n\n**O que facilita:** o enunciado manda desprezar forças dissipativas.\n\n**O que dificulta:** a concepção espontânea de que corpos mais pesados caem mais rápido (C), muito resistente mesmo depois do ensino médio.\n\n**Dados do INEP:** habilidade H3; dificuldade mediana.",
        "Solte ao mesmo tempo um livro e uma folha de papel; depois, coloque a folha **sobre** o livro e solte de novo. Mostre o vídeo do astronauta David Scott soltando um martelo e uma pena na Lua (1971).",
        "Torres de queda livre e voos parabólicos são usados por agências espaciais para simular a microgravidade, justamente porque, em queda livre, tudo cai junto.",
        recp("queda_livre", "breno107"),
        (ASS.format(n=107), BRENO + "questao-107-melancia-melao-maca-queda/")),
    "108": mc(
        "Um \"dessalinizador-pilha\" retira o sal da água por **eletrólise**. Na figura, uma fonte liga dois eletrodos: o de **bismuto (Bi)** no polo **(+)** e o de **NaTi₂(PO₄)₃** no polo **(−)**. Os íons Cl⁻ vão para o Bi e os íons Na⁺ vão para o outro eletrodo. No fim, sobra água dessalinizada e os eletrodos viram **BiOCl** e **Na₃Ti₂(PO₄)₃**.\n\nA pergunta: o que se forma durante a dessalinização?",
        "Na eletrólise, o **polo positivo é o ânodo**, onde ocorre **oxidação**. O bismuto (Bi, nox 0) captura o Cl⁻ e se oxida, formando **BiOCl** (bismuto com nox +3). Ou seja, o BiOCl se forma **no ânodo**. Resposta **A**.\n\nNo polo negativo (cátodo) ocorre redução: o NaTi₂(PO₄)₃ recebe elétrons e incorpora Na⁺, virando Na₃Ti₂(PO₄)₃.",
        {"B": "No cátodo, quem recebe os elétrons é o eletrodo de titanato, que incorpora o Na⁺. A figura não mostra liberação de gás hidrogênio.",
         "C": "O bismuto do polo positivo é **consumido** (vira BiOCl), não formado.",
         "D": "O polo negativo é o cátodo, onde ocorre **redução**. Gás oxigênio só se formaria por **oxidação** da água, o que aconteceria no ânodo, e a figura não mostra gás.",
         "E": "O Na₃Ti₂(PO₄)₃ se forma de fato, mas no **cátodo** (polo negativo), não no ânodo."},
        "Eletrólise: **ânodo = polo positivo = oxidação**; cátodo = polo negativo = redução. (Na pilha, os sinais se invertem.)",
        [rec("eletrolise", "correta"), rec("mem108", "analise", "Memorize Vestibular")],
        [cl(QUI, "Transformações Químicas e Energia", "Eletrólise", "Ânodo (+) e cátodo (−) num dessalinizador eletroquímico"),
         cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Oxidação do bismuto a BiOCl")],
        "**Objetivo:** identificar ânodo e cátodo numa eletrólise e associar cada um ao produto formado.\n\n**O que facilita:** a figura mostra os sinais dos polos e os produtos finais.\n\n**O que dificulta:** a confusão entre as convenções de pilha e de eletrólise e o contexto pouco familiar (eletrodos de bismuto e titanato). Uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H23; dificuldade classificada como \"impossível\" (a faixa mais alta).",
        "Monte uma tabela comparando pilha e eletrólise: espontânea?, sinal do ânodo, sinal do cátodo, onde ocorre oxidação. Use a questão para mostrar um dispositivo que funciona como os dois (carrega por eletrólise, descarrega como pilha).",
        "A dessalinização é uma alternativa para regiões com falta de água doce. Os métodos mais usados (osmose reversa e destilação) gastam muita energia, e baterias dessalinizadoras como a da questão são pesquisadas para reduzir esse gasto.",
        recp("eletrolise"),
        (MEM.format(n=108),)),
    "109": mc(
        "O esquema mostra a produção de ácido sulfúrico:\n1. queima do enxofre S → **SO₂**;\n2. SO₂ → **SO₃** (com O₂ e catalisador);\n3. SO₃ + água → parte do **H₂SO₄**;\n4. SO₃ absorvido em H₂SO₄ → **H₂S₂O₇**;\n5. diluição do H₂S₂O₇ → H₂SO₄ concentrado.\n\nA pergunta: em qual etapa o enxofre chega ao seu **maior estado de oxidação**?",
        "Calcule o nox do enxofre (O = −2; H = +1) em cada substância:\n- S: **0**\n- SO₂: x − 4 = 0 → **+4**\n- SO₃: x − 6 = 0 → **+6**\n- H₂SO₄: 2 + x − 8 = 0 → **+6**\n- H₂S₂O₇: 2 + 2x − 14 = 0 → **+6**\n\nO enxofre passa de +4 para **+6** na **etapa 2**, e depois não muda mais (as etapas 3, 4 e 5 só combinam o SO₃ com água ou ácido). Resposta **B**.",
        {"A": "Na etapa 1 o enxofre vai de 0 a **+4**. Ainda não é o máximo.",
         "C": "Na etapa 3 o enxofre já chega com +6 (vindo do SO₃) e continua +6 no H₂SO₄. Não há conversão de nox aqui.",
         "D": "Na etapa 4 o enxofre continua +6 (no H₂S₂O₇). É só uma combinação ácido-óxido, sem oxirredução.",
         "E": "Na etapa 5 há só diluição/decomposição do H₂S₂O₇ em H₂SO₄: o nox segue +6."},
        "\"Em qual etapa **ocorre a conversão**\": procure onde o nox **muda** para o valor máximo, não onde ele simplesmente aparece.",
        [rec("nox", "correta"), rec("acido_sulfurico", "analise"), rec("mem109", "C", "Memorize Vestibular")],
        [cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Nox do enxofre: S → SO₂ → SO₃ → H₂SO₄"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Indústria Química: obtenção e utilização do cloro, hidróxido de sódio, ácido sulfúrico, amônia e ácido nítrico", "Processo de contato para o ácido sulfúrico")],
        "**Objetivo:** calcular números de oxidação e localizar a etapa de oxidação num processo industrial.\n\n**O que facilita:** os cálculos de nox são diretos.\n\n**O que dificulta:** quem vê o H₂SO₄ ou o H₂S₂O₇ (com +6) pode marcar as etapas 3, 4 ou 5 sem perceber que o +6 já tinha sido atingido na etapa 2.\n\n**Dados do INEP:** habilidade H18; dificuldade muito difícil (dificílima).",
        "Faça a \"linha do tempo do enxofre\": os alunos escrevem o nox embaixo de cada substância do esquema e pintam de cor diferente as etapas em que ele muda. Depois, ligue a etapa 1 à chuva ácida (o SO₂ liberado por combustíveis).",
        "O consumo de ácido sulfúrico de um país já foi usado como indicador de atividade industrial, porque ele entra na produção de fertilizantes, papel, baterias e muitos outros produtos.",
        recp("nox", "acido_sulfurico"),
        (MEM.format(n=109),)),
    "110": mc(
        "O acúmulo de plástico no ambiente pode ser enfrentado de várias formas: incineração, reciclagem, aterros sanitários, plásticos biodegradáveis e plásticos oxibiodegradáveis.\n\nA pergunta: do ponto de vista ambiental, qual procedimento é adequado para resolver o **acúmulo**, e por quê?",
        "A **reciclagem** transforma o plástico descartado em novos objetos. Assim, o resíduo sai do ambiente e volta à produção, e **menos matéria-prima nova** (petróleo) precisa ser usada. Das justificativas apresentadas, é a única inteiramente correta. Resposta **B**.",
        {"A": "A incineração reduz o volume de lixo, mas a justificativa é falsa: a queima de plástico libera gases poluentes (CO₂ e, dependendo do plástico, substâncias tóxicas).",
         "C": "Plásticos biodegradáveis podem ajudar, mas a justificativa erra: a produção deles não é simples nem de baixo custo, e muitos só se degradam em condições controladas.",
         "D": "Aterros têm capacidade limitada e se esgotam; o plástico continua acumulado lá dentro por muito tempo.",
         "E": "Plásticos oxibiodegradáveis se **fragmentam** em pedaços pequenos (microplásticos), que continuam no ambiente. Não são rapidamente assimilados por microrganismos."},
        "Leia a **justificativa** de cada alternativa, não só a ação. Uma ação razoável com justificativa falsa torna a alternativa errada.",
        [rec("oxibio", "E"), rec("bioplastico", "C"), rec("microplastico", "dica"), rec("ass110", "correta", "Plataforma Assaad")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Destinação de resíduos plásticos: reciclagem × alternativas"),
         cl(QUI, "Compostos de Carbono", "Noções básicas sobre polímeros", "Plásticos biodegradáveis e oxibiodegradáveis")],
        "**Objetivo:** avaliar formas de destinação de resíduos plásticos com base em argumentos ambientais.\n\n**O que facilita:** reciclagem é a resposta mais conhecida.\n\n**O que dificulta:** E parece moderna e \"verde\"; só quem sabe que oxibiodegradáveis viram microplástico a descarta com segurança.\n\n**Dados do INEP:** habilidade H27; dificuldade fácil.",
        "Peça que os alunos tragam embalagens de casa e identifiquem o símbolo de reciclagem (o número dentro do triângulo). Discuta por que nem todo plástico com o símbolo é de fato reciclado na cidade.",
        "A poluição por plásticos é tema de negociações internacionais para um tratado global. Microplásticos já foram encontrados em água potável, no sal e no corpo humano.",
        recp("oxibio", "microplastico", "bioplastico"),
        (ASS.format(n=110),)),
}

salvar(PROVA, F)

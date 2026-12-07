#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar
from reap2023_D2_comum import BIO, FIS, MEM, PROVA, QUI

novo("calor_especifico", "Calor específico", "https://pt.wikipedia.org/wiki/Calor_espec%C3%ADfico", "wikipedia")
novo("capac_termica", "Capacidade térmica", "https://pt.wikipedia.org/wiki/Capacidade_t%C3%A9rmica", "wikipedia")
novo("calor", "Calor (Q = m·c·ΔT)", "https://pt.wikipedia.org/wiki/Calor", "wikipedia")
novo("lente_fotocromatica", "Lente fotocromática", "https://pt.wikipedia.org/wiki/Lente_fotocrom%C3%A1tica", "wikipedia")
novo("fotocromismo", "Fotocromismo", "https://pt.wikipedia.org/wiki/Fotocromismo", "wikipedia")
novo("leis_termo", "Leis da termodinâmica (inclui transformação adiabática)", "https://pt.wikipedia.org/wiki/Leis_da_termodin%C3%A2mica", "wikipedia")
novo("turbina_gas", "Turbina a gás (compressão adiabática no compressor)", "https://pt.wikipedia.org/wiki/Turbina_a_g%C3%A1s", "wikipedia")
novo("carro_eletrico", "Carro elétrico", "https://pt.wikipedia.org/wiki/Carro_el%C3%A9trico", "wikipedia")
novo("vei_bateria", "Veículo elétrico a bateria", "https://pt.wikipedia.org/wiki/Ve%C3%ADculo_el%C3%A9trico_a_bateria", "wikipedia")
novo("mru", "Movimento retilíneo uniforme", "https://pt.wikipedia.org/wiki/Movimento_retil%C3%ADneo_uniforme", "wikipedia")
novo("atrito", "Atrito", "https://pt.wikipedia.org/wiki/Atrito", "wikipedia")
novo("plano_inclinado", "Plano inclinado", "https://pt.wikipedia.org/wiki/Plano_inclinado", "wikipedia")
novo("leis_newton", "Leis de Newton", "https://pt.wikipedia.org/wiki/Leis_de_Newton", "wikipedia")
novo("bicarbonato", "Bicarbonato de sódio", "https://pt.wikipedia.org/wiki/Bicarbonato_de_s%C3%B3dio", "wikipedia")
novo("cloroacetofenona", "Cloroacetofenona", "https://pt.wikipedia.org/wiki/Cloroacetofenona", "wikipedia")
novo("gas_lacrimogeneo", "Gás lacrimogêneo", "https://pt.wikipedia.org/wiki/G%C3%A1s_lacrimog%C3%AAneo", "wikipedia")
novo("bioetanol", "Bioetanol (inclui hidrólise da celulose)", "https://pt.wikipedia.org/wiki/Bioetanol", "wikipedia")
novo("ferm_alcoolica", "Fermentação alcoólica", "https://pt.wikipedia.org/wiki/Fermenta%C3%A7%C3%A3o_alco%C3%B3lica", "wikipedia")
novo("oitava", "Oitava", "https://pt.wikipedia.org/wiki/Oitavas", "wikipedia")
novo("freq_piano", "Lista de frequências das teclas de piano", "https://pt.wikipedia.org/wiki/Lista_de_frequ%C3%AAncias_das_teclas_de_piano", "wikipedia")
novo("musica_mat", "Música e matemática", "https://pt.wikipedia.org/wiki/M%C3%BAsica_e_matem%C3%A1tica", "wikipedia")

F = {
    "101": mc(
        "Um estudante queimou **0,5 g** de um alimento desconhecido embaixo de um tubo com **4 mL de água** (4 g, pois a densidade é 1 g/mL). A água foi de **20 °C para 50 °C**. Não há perda de calor; c da água = 1 cal/(g·°C). O quadro dá o calor de combustão (cal/g) de cinco alimentos: I = 15, II = 120, III = 160, IV = 240, V = 400.\n\nA pergunta: qual alimento ele recebeu?",
        "**1. Calor recebido pela água:** Q = m·c·ΔT = 4 × 1 × (50 − 20) = **120 cal**.\n\n**2. Esse calor veio de 0,5 g de alimento.** Por grama: 120 ÷ 0,5 = **240 cal/g**.\n\nNo quadro, 240 cal/g é o alimento **IV**. Resposta **D**.\n\n**Conferindo ao contrário:** 0,5 g de IV liberam 0,5 × 240 = 120 cal, que aquecem 4 g de água em 120 ÷ 4 = 30 °C. Confere.",
        {"A": "15 cal/g sai de usar a massa do **alimento** no lugar da massa da água: 0,5 × 1 × 30 = 15.",
         "B": "120 é o calor **total** (em cal) recebido pela água. Faltou dividir pela massa do alimento (0,5 g) para ter o valor por grama.",
         "C": "160 cal/g sai de usar ΔT = 20 °C (a temperatura inicial) no lugar da variação: 4 × 1 × 20 = 80 cal; 80 ÷ 0,5 = 160.",
         "E": "400 cal/g sai de usar ΔT = 50 °C (a temperatura final) no lugar da variação: 4 × 1 × 50 = 200 cal; 200 ÷ 0,5 = 400."},
        "Separe as duas massas: a **da água** entra em Q = m·c·ΔT; a **do alimento** entra só no final, para passar para \"por grama\". E ΔT é sempre **final − inicial**.",
        [rec("calor", "correta"), rec("calor_especifico", "dica"), rec("mem101", "analise", "Memorize Vestibular")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Capacidade calorífica e calor específico", "Calorimetria: calor de combustão de alimento a partir do aquecimento da água"),
         cl(QUI, "Transformações Químicas e Energia", "Calor de reação", "Calor de combustão por grama de alimento")],
        "**Objetivo:** aplicar Q = m·c·ΔT e converter o resultado para calor por grama de alimento.\n\n**O que facilita:** números pequenos e um quadro com respostas prontas.\n\n**O que dificulta:** cada distrator corresponde a um erro previsível (conferido acima): massa trocada (I), esquecer de dividir por 0,5 g (II) e usar temperatura no lugar de variação (III e V).\n\n**Dados do INEP:** H21; difícil.",
        "Faça o experimento com um amendoim ou castanha queimado sob uma lata com água (com cuidado). Compare o valor obtido com o do rótulo e discuta por que o experimento escolar dá menos: muito calor se perde para o ar, condição que a questão manda desprezar.",
        "A caloria dos rótulos de alimentos é, na verdade, a quilocaloria (kcal). O conceito de calor de combustão é a base das tabelas nutricionais.",
        recp("calor", "calor_especifico", "capac_termica"),
        (MEM.format(n=101),)),
    "102": mc(
        "Um refrigerador resfria **duas latas de 350 mL** (700 g de refrigerante) em **15 °C** em **7 minutos**. Só **21%** da potência do aparelho vai para resfriar o líquido. Dados: c = 1,0 cal/(g·°C); 1 cal = 4,2 J.\n\nA pergunta: qual a potência total do aparelho, em watts?",
        "**1. Calor retirado:** Q = m·c·ΔT = 700 × 1 × 15 = **10.500 cal** = 10.500 × 4,2 = **44.100 J**.\n\n**2. Tempo em segundos:** 7 min = **420 s**.\n\n**3. Potência útil:** 44.100 ÷ 420 = **105 W**.\n\n**4. Potência total:** 105 W são 21% do total → 105 ÷ 0,21 = **500 W**. Resposta **D**.",
        {"A": "105 W é só a potência **útil** (passo 3). Faltou lembrar que ela é apenas 21% da potência total.",
         "B": "≈120 W (119 W) sai de esquecer a conversão de caloria para joule: 10.500 cal ÷ 420 s ÷ 0,21 ≈ 119. Mas cal/s não é watt; watt é J/s.",
         "C": "Não encontramos um erro comum que dê 315 W. O valor não fecha: 21% de 315 W são cerca de 66 W, que levariam 44.100 ÷ 66 ≈ 670 s (mais de 11 min) para resfriar as latas, e não 7 min.",
         "E": "1.500 sai de dividir 10.500 cal por 7 **minutos**, sem converter para joules e segundos e sem usar os 21%. O resultado está em cal/min, não em watts."},
        "Potência em watt = **joule por segundo**. Converta caloria → joule e minuto → segundo antes de dividir. E se só uma parte da potência é útil, divida pela porcentagem para achar o total.",
        [rec("calor", "correta"), rec("calor_especifico", "dica"), rec("mem102", "analise", "Memorize Vestibular")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Capacidade calorífica e calor específico", "Calor retirado no resfriamento de latas de refrigerante"),
         cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Potência útil, potência total e rendimento de 21%")],
        "**Objetivo:** combinar calorimetria, potência e rendimento com conversões de unidade.\n\n**O que facilita:** os números são escolhidos para dar contas exatas (105 e 500).\n\n**O que dificulta:** são quatro etapas encadeadas, e cada esquecimento leva a um distrator (A, B e E têm origem conferida).\n\n**Dados do INEP:** H21; dificílima.",
        "Monte com a turma um \"checklist de unidades\" para problemas de potência térmica: massa em g, calor em cal → J, tempo em s, rendimento por último. Peça que cada aluno resolva e confira em que etapa erraria para cair em cada alternativa.",
        "Geladeiras e freezers no Brasil têm o Selo Procel/Inmetro de eficiência energética, que compara o consumo de energia entre modelos.",
        recp("calor", "calor_especifico"),
        (MEM.format(n=102),)),
    "103": mc(
        "Lentes fotocrômicas de plástico têm um corante orgânico (indenonaftopirano). Sob luz **UVA**, uma ligação da **Estrutura 1** se quebra e a molécula se rearranja na **Estrutura 2**, que absorve luz de comprimento de onda maior e escurece a lente. Comparando as estruturas: na 1, o oxigênio está **dentro de um anel, ligado a dois carbonos** (grupo **éter**); na 2, o anel se abriu e o oxigênio está ligado por **dupla ligação** a um carbono (**carbonila**, C=O).\n\nA pergunta: por que a lente escurece?",
        "A ligação C–O do anel se rompe. O carbono que continua ligado ao oxigênio passa de **uma** ligação com O (éter) para **duas** (C=O, carbonila). Ganhar ligações com oxigênio é **oxidação** desse carbono. A nova molécula tem uma sequência longa de ligações duplas alternadas (conjugação), e por isso absorve luz visível e a lente escurece. Resposta **D** (gabarito oficial).\n\n**Observação:** a molécula inteira tem a mesma fórmula antes e depois (é uma isomerização: o anel se abre). A oxidação descrita na alternativa é a do carbono ligado ao oxigênio; ao mesmo tempo, o carbono que perdeu a ligação com o O se reduz.",
        {"A": "Não há união de várias moléculas numa cadeia (polímero). Cada molécula de corante se transforma sozinha.",
         "B": "Tautomeria envolve um grupo **enol** (OH ligado a carbono de dupla). A Estrutura 1 não tem enol; ela tem um éter.",
         "C": "Polarizar a luz é filtrar uma direção de vibração (como nos óculos polarizados). O escurecimento aqui vem de a molécula passar a **absorver** luz.",
         "E": "A lente escurece porque **absorve** mais luz, não porque espalha (dispersa) a luz. E a molécula não aumenta de tamanho: só se rearranja."},
        "Compare **grupo por grupo** as duas estruturas: o que sumiu (éter) e o que apareceu (carbonila). A alternativa certa descreve essa troca.",
        [rec("lente_fotocromatica", "correta"), rec("fotocromismo", "dica"), rec("mem103", "analise", "Memorize Vestibular")],
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Éter cíclico do indenonaftopirano convertido em carbonila"),
         cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Oxidação do carbono ligado ao oxigênio na abertura do anel")],
        "**Objetivo:** reconhecer funções orgânicas em duas estruturas e interpretar a transformação.\n\n**O que facilita:** comparar as estruturas mostra o éter sumindo e a carbonila aparecendo.\n\n**O que dificulta:** o nome do corante e as estruturas grandes; além disso, chamar a mudança de \"oxidação\" estranha quem vê que a fórmula molecular não muda (a reação é uma fotoisomerização com oxidação de um carbono e redução de outro). Vale discutir isso em sala.\n\n**Dados do INEP:** H22; dificílima.",
        "Mostre as duas estruturas e peça que os alunos calculem o número de oxidação do carbono ligado ao oxigênio antes (+1) e depois (+2), e do carbono que perde a ligação com o O (+1 → 0). Assim fica claro que há uma oxidação e uma redução dentro da mesma molécula.",
        "Lentes fotocrômicas não escurecem bem dentro do carro porque o para-brisa bloqueia quase toda a radiação UV que dispara a reação.",
        recp("lente_fotocromatica", "fotocromismo"),
        (MEM.format(n=103),)),
    "104": mc(
        "O turbocompressor usa os gases de escape para girar um rotor que, pelo mesmo eixo, gira outro rotor que **comprime o ar** que entra no motor. O **intercooler** resfria esse ar antes de ele entrar no motor, porque o ar sai do turbo **quente**.\n\nA pergunta: por que o ar sai do turbo em alta temperatura?",
        "O ar é comprimido **muito rápido**, sem tempo para trocar calor com o ambiente: é uma compressão **adiabática** (Q ≈ 0). Pela 1ª lei da termodinâmica, ΔU = Q − W. Na compressão o trabalho é feito **sobre** o gás (W < 0), então ΔU = −W > 0: a energia interna aumenta e a **temperatura sobe**. Resposta **B**.",
        {"A": "Isocórica é a volume constante. Comprimir é justamente **diminuir** o volume, então não pode ser isocórica.",
         "C": "Numa transformação isotérmica a temperatura não muda; o texto diz que o ar sai aquecido.",
         "D": "O texto descreve a caixa quente e a caixa fria como **câmaras distintas**; o ar admitido não se mistura com os gases de escape. Os gases só giram o rotor.",
         "E": "O ar é aquecido no turbo, antes de chegar ao motor. A causa principal é a compressão, não o contato com o motor."},
        "Compressão rápida (bomba de bicicleta, turbo) = **adiabática** = esquenta. Expansão rápida (spray) = esfria.",
        [rec("leis_termo", "correta"), rec("turbina_gas", "dica"), rec("mem104", "analise", "Memorize Vestibular")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Leis da Termodinâmica", "Compressão adiabática do ar no turbocompressor"),
         cl(FIS, "O calor e os fenômenos térmicos", "Comportamento de Gases ideais", "Transformações isocórica, isotérmica e adiabática")],
        "**Objetivo:** identificar o tipo de transformação gasosa que aquece o ar comprimido.\n\n**O que facilita:** A e C se eliminam pela definição.\n\n**O que dificulta:** D e E parecem intuitivas (\"perto do motor quente, o ar esquenta\") e atraem quem não aplica a 1ª lei.\n\n**Dados do INEP:** H18; dificílima.",
        "Peça que os alunos tampem a saída de uma bomba de encher pneu de bicicleta e bombeiem rápido: o cilindro esquenta. Depois borrife um spray de desodorante na mão: esfria. Ligue os dois à 1ª lei.",
        "Motores turbo menores (downsizing) se tornaram comuns em carros vendidos no Brasil, porque entregam potência semelhante com menor consumo.",
        recp("leis_termo", "turbina_gas"),
        (MEM.format(n=104),)),
    "105": mc(
        "Dados do texto:\n- bateria de lítio: **700 Wh por litro**;\n- etanol: **6.300 Wh por litro** queimado;\n- motor a combustão: **30%** de eficiência;\n- motor elétrico: eficiência **três vezes maior** (90%);\n- tanque do carro a álcool: **40 L**.\n\nA pergunta: que volume de bateria dá ao carro elétrico a mesma energia útil do carro a álcool?",
        "**1. Energia do tanque:** 40 × 6.300 = 252.000 Wh.\n\n**2. Energia útil no carro a álcool (30%):** 252.000 × 0,30 = **75.600 Wh**.\n\n**3. Energia que a bateria precisa guardar (motor com 90%):** 75.600 ÷ 0,90 = **84.000 Wh**.\n\n**4. Volume da bateria:** 84.000 ÷ 700 = **120 L**. Resposta **B**.\n\n**Atalho para conferir:** a eficiência elétrica é o triplo, então a bateria precisa de 1/3 da energia do tanque: 252.000 ÷ 3 ÷ 700 = 120 L.",
        {"A": "36 L sai de aplicar duas vezes a redução: multiplicar por 0,30 **e** ainda dividir por 3 (40 × 6.300 × 0,3 ÷ 3 ÷ 700 = 36).",
         "C": "360 L = 252.000 ÷ 700: compara as energias armazenadas e ignora as duas eficiências.",
         "D": "400 L sai de dividir pela eficiência do motor elétrico (0,9) sem aplicar os 30% do motor a combustão: 252.000 ÷ 0,9 ÷ 700 = 400.",
         "E": "1.080 L sai de **multiplicar** por 3 em vez de dividir: 360 × 3. Com o motor elétrico mais eficiente, a bateria precisa de **menos** energia, não de mais."},
        "Compare **energia útil** (a que vira movimento) dos dois carros. Motor mais eficiente precisa de **menos** energia armazenada para fazer o mesmo trabalho.",
        [rec("carro_eletrico", "correta"), rec("vei_bateria", "dica"), rec("mem105", "analise", "Memorize Vestibular")],
        [cl(FIS, "Energia, trabalho e potência", "Conservação de energia mecânica e dissipação de energia", "Rendimento de motor a combustão (30%) e elétrico (90%)"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Noções de ordem de grandeza", "Volume de bateria equivalente a um tanque de etanol")],
        "**Objetivo:** comparar fontes de energia levando em conta a eficiência de cada motor.\n\n**O que facilita:** os números são redondos e o fator final é exatamente 1/3.\n\n**O que dificulta:** saber onde aplicar cada eficiência; cada aplicação errada leva a um distrator (origens conferidas acima).\n\n**Dados do INEP:** H19; difícil.",
        "Proponha a comparação inversa: \"quantos litros de etanol equivalem a uma bateria de 60 kWh?\". Depois discuta por que, apesar da baixa densidade de energia, o carro elétrico compensa pela eficiência.",
        "A venda de carros elétricos e híbridos cresceu no Brasil nos últimos anos. O peso e o volume das baterias continuam sendo o principal desafio de projeto, exatamente o que a questão calcula.",
        recp("carro_eletrico", "vei_bateria"),
        (MEM.format(n=105),)),
    "106": mc(
        "Uma pista reta tem comprimento **D**. Duas pessoas saem juntas do mesmo ponto: uma caminha com velocidade **v**, a outra corre com **2v**. Cada uma vai até o fim da pista e volta pelo mesmo caminho.\n\nA pergunta: que distância a corredora percorreu até as duas se encontrarem pela primeira vez?",
        "A corredora chega ao fim primeiro e volta; o encontro acontece com ela **voltando** e a caminhante **indo**.\n\n**Ideia-chave:** até o encontro, as duas juntas percorreram **2D** (a corredora fez D na ida e mais um trecho na volta; a caminhante fez exatamente o que falta para completar 2D).\n\nv·t + 2v·t = 2D → t = 2D/(3v).\n\nCorredora: 2v · 2D/(3v) = **4D/3**. Resposta **C**.\n\n**Conferindo pelas posições:** a caminhante está em 2D/3; a corredora foi até D e voltou D/3, ficando também em D − D/3 = 2D/3. Confere.",
        {"A": "2D/3 é a distância percorrida pela **caminhante**, não pela corredora.",
         "B": "Não encontramos um erro comum que dê 5D/4. Nesse momento a corredora estaria em D − D/4 = 3D/4 e a caminhante em 5D/8: ainda separadas.",
         "D": "Não encontramos um erro comum que dê 5D/3. Nesse momento a corredora estaria em D/3 e a caminhante em 5D/6: elas já teriam se cruzado antes.",
         "E": "Não encontramos um erro comum que dê 7D/4. A corredora estaria em D/4 e a caminhante em 7D/8: o encontro já teria passado."},
        "Em problemas de \"ida e volta\" até o encontro, some as distâncias: os dois juntos percorrem **duas vezes a pista**. Depois use a razão das velocidades.",
        [rec("mru", "correta"), rec("mem106", "analise", "Memorize Vestibular")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Descrições do movimento e sua interpretação: quantificação do movimento e sua descrição matemática e gráfica", "Encontro de dois móveis em ida e volta numa pista"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Movimento uniforme com velocidades v e 2v")],
        "**Objetivo:** modelar o encontro de dois móveis em movimento uniforme com retorno.\n\n**O que facilita:** com a ideia de \"soma = 2D\" a conta é curta.\n\n**O que dificulta:** é preciso perceber que o encontro ocorre com a corredora já voltando; quem aplica a fórmula de encontro comum (móveis em sentidos opostos desde o início) se perde. Para B, D e E não achamos erro típico que produza esses valores; a verificação pelas posições mostra que nenhum deles é instante de encontro.\n\n**Dados do INEP:** H20; classificada como \"impossível\" (nota 760).",
        "Faça um gráfico posição × tempo das duas pessoas no quadro: a caminhante é uma reta subindo; a corredora sobe com inclinação dobrada até D e desce. O encontro é o cruzamento das linhas. O gráfico resolve sem fórmula.",
        "Aplicativos de corrida e caminhada medem distância e ritmo com GPS, usando as mesmas grandezas da questão: distância, tempo e velocidade média.",
        recp("mru"),
        (MEM.format(n=106),)),
    "107": mc(
        "Dois operários sobem uma pedra numa rampa com **velocidade constante**: o de baixo (posição **A**) **empurra**; o de cima (posição **C**) **puxa por uma corda**. A pedra desliza na posição **B**. Os pés dos operários **não escorregam**.\n\nA pergunta: qual diagrama mostra o sentido das forças de atrito da rampa em A, B e C?",
        "O atrito sempre se **opõe** ao deslizamento (ou à tendência de deslizar) de cada corpo.\n- **B (pedra):** a pedra desliza **para cima**; o atrito sobre ela aponta **para baixo** da rampa.\n- **A (operário que empurra):** ao empurrar a pedra para cima, ele recebe da pedra uma força para **baixo** (ação e reação). Seus pés tendem a escorregar para baixo, então o atrito aponta **para cima**.\n- **C (operário que puxa):** a corda o puxa **para baixo** (em direção à pedra). Seus pés tendem a escorregar para baixo, então o atrito aponta **para cima**.\n\nResultado: A para cima, B para baixo, C para cima. Resposta **C**.",
        {"A": "Inverte os três sentidos: atrito para baixo nos pés e para cima na pedra.",
         "B": "Põe o atrito da pedra para cima, no mesmo sentido do movimento. O atrito na pedra que sobe aponta para baixo.",
         "D": "Põe atrito para baixo nos pés. Se fosse assim, nada impediria os pés de escorregar para baixo, que é para onde a pedra e a corda empurram os operários.",
         "E": "Erra o operário de baixo (atrito para baixo) e a pedra (atrito para cima); só C está certo."},
        "Para cada corpo, pergunte: **para onde ele escorregaria** sem atrito? O atrito aponta para o lado oposto. Quem anda empurrando ou puxando algo pesado depende do atrito **a favor** do seu esforço.",
        [rec("atrito", "correta"), rec("plano_inclinado", "dica"), rec("leis_newton", "A"), rec("mem107", "analise", "Memorize Vestibular")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Sentido do atrito estático nos pés e do atrito cinético na pedra"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Leis de Newton", "Ação e reação entre operários, pedra e corda")],
        "**Objetivo:** determinar o sentido das forças de atrito em corpos diferentes do mesmo sistema.\n\n**O que facilita:** o enunciado já indica que os pés não deslizam (atrito estático) e a pedra desliza.\n\n**O que dificulta:** a ideia errada de que o atrito é sempre contrário ao movimento \"do sistema\"; nos pés, o atrito aponta no sentido em que o operário avança.\n\n**Dados do INEP:** H20; dificílima.",
        "Pergunte por que é difícil empurrar um carro com chinelo num piso molhado. Daí, mostre que o atrito nos pés é o que nos faz andar para frente. Depois resolva a questão desenhando cada corpo separado.",
        "Pisos antiderrapantes e solados de calçados de segurança são projetados para aumentar o atrito estático, prevenindo quedas no trabalho.",
        recp("atrito", "plano_inclinado", "leis_newton"),
        (MEM.format(n=107),)),
    "108": mc(
        "A cloroacetofenona (CA) é um gás lacrimogêneo. Para descontaminar a pele, lava-se com a solução de um **sal** que reage com a CA. A reação mostrada: o **Cl** da CA sai como **NaCl**, e no lugar dele entra um grupo **–O–C(=O)–OH**.\n\nA pergunta: qual sal é usado?",
        "O grupo que entrou, **–O–C(=O)–OH**, é o **hidrogenocarbonato** (HCO₃⁻, bicarbonato) ligado pelo oxigênio. E o sódio saiu junto com o cloro como NaCl. Então o sal é Na⁺ + HCO₃⁻ = **NaHCO₃**, o bicarbonato de sódio. Resposta **B**.",
        {"A": "O acetato (CH₃COO⁻) entraria como –O–C(=O)–CH₃, com um CH₃ no lugar do OH do produto.",
         "C": "O bissulfito (HSO₃⁻) colocaria um átomo de **enxofre** no produto; o grupo mostrado tem só C, O e H.",
         "D": "O sulfato também levaria enxofre ao produto, e o grupo que entrou não tem S.",
         "E": "O OH⁻ do NaOH entraria como –OH, sem o carbono e o oxigênio extras do grupo mostrado."},
        "Em reação de substituição, olhe **o que saiu** e **o que entrou**: o pedaço novo na molécula conta quem é o ânion do sal.",
        [rec("bicarbonato", "correta"), rec("cloroacetofenona", "dica"), rec("gas_lacrimogeneo", "dica"), rec("mem108", "analise", "Memorize Vestibular")],
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Substituição do cloro da cloroacetofenona pelo grupo hidrogenocarbonato"),
         cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Identificação do ânion bicarbonato (HCO₃⁻)")],
        "**Objetivo:** identificar um reagente a partir do produto de uma reação de substituição.\n\n**O que facilita:** basta comparar o grupo que entrou com os ânions das alternativas.\n\n**O que dificulta:** reconhecer –O–C(=O)–OH como o bicarbonato ligado pelo oxigênio. NaOH atrai quem pensa em \"neutralizar\" sem olhar o produto.\n\n**Dados do INEP:** H17; difícil.",
        "Liste no quadro os ânions das alternativas com suas fórmulas estruturais (acetato, bicarbonato, bissulfito, sulfato, hidróxido) e peça que os alunos encaixem cada um no lugar do Cl. Só um bate com o produto.",
        "O uso de gás lacrimogêneo em manifestações é tema recorrente de debate. O próprio texto informa que a cloroacetofenona foi a mais usada até o fim dos anos 1960; hoje outros agentes, como o CS, estão entre os mais empregados.",
        recp("bicarbonato", "cloroacetofenona", "gas_lacrimogeneo"),
        (MEM.format(n=108),)),
    "109": mc(
        "O etanol de segunda geração é feito do **bagaço da cana**: a celulose é quebrada em **glicose** (hidrólise enzimática) e a glicose vai para a **dorna de fermentação**, um sistema **fechado**. A figura lista o que há na dorna: CO₂, etanol, ácido lático, ácido pirúvico e bactérias contaminantes.\n\nA pergunta: além do combustível, que substância precisa ser retirada continuamente para a dorna não estourar por pressão?",
        "Na fermentação alcoólica, a levedura transforma glicose em etanol e **gás carbônico**:\n\nC₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂\n\nNum recipiente fechado, o **gás** se acumula e a pressão sobe. Das substâncias listadas, a única que é gás é o **CO₂**. Resposta **E**.",
        {"A": "Etanol é o próprio combustível, que o enunciado já manda excluir (\"além do combustível\").",
         "B": "Glicose é o **reagente** consumido pela levedura e fica dissolvida; não gera pressão.",
         "C": "Ácido lático vem de bactérias contaminantes e fica dissolvido no líquido; não é gás.",
         "D": "Ácido pirúvico é um intermediário da quebra da glicose, dissolvido no meio; não aumenta a pressão."},
        "Pressão em recipiente fechado = **gás** se acumulando. Procure, entre os produtos, o que é gás.",
        [rec("ferm_alcoolica", "correta"), rec("bioetanol", "dica"), rec("mem109", "analise", "Memorize Vestibular")],
        [cl(QUI, "Compostos de Carbono", "Fermentação", "CO₂ produzido na fermentação alcoólica aumenta a pressão da dorna"),
         cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Fermentação alcoólica por leveduras")],
        "**Objetivo:** reconhecer os produtos da fermentação alcoólica e a relação entre gás e pressão.\n\n**O que facilita:** a figura lista o CO₂ e só ele é gás.\n\n**O que dificulta:** a lista de substâncias da dorna pode confundir quem não sabe quais são produtos da levedura e quais vêm de contaminantes.\n\n**Dados do INEP:** H19; mediana.",
        "Experimento: fermento biológico + açúcar + água morna numa garrafa com uma bexiga na boca. A bexiga enche com CO₂. Pergunte o que aconteceria se a garrafa estivesse tampada.",
        "O Brasil tem usinas de etanol de segunda geração (celulósico), que aproveitam bagaço e palha da cana; a primeira entrou em operação em Alagoas em 2014.",
        recp("ferm_alcoolica", "bioetanol", "fermentacao"),
        (MEM.format(n=109),)),
    "110": mc(
        "A tabela mostra a frequência da nota Lá em função do número **n de oitavas** em relação ao Lá de 440 Hz: n = −2 → 110 Hz; −1 → 220; 0 → 440; 1 → 880; 2 → 1.760; 3 → 3.520. O gráfico liga esses pontos com uma curva contínua.\n\nA pergunta: o que se conclui?",
        "A cada oitava acima, a frequência **dobra**; a cada oitava abaixo, cai pela **metade**. Isso é f(n) = 440 · 2ⁿ, uma função **exponencial** crescente. Resposta **B**.",
        {"A": "O que é constante e igual a 2 é a **razão** entre frequências vizinhas, não a variação (diferença). As diferenças mudam: 110, 220, 440, 880...",
         "C": "A variação de 110 Hz só acontece entre n = −2 e n = −1. Acima do Lá de referência, as diferenças são 440, 880, 1.760 Hz...",
         "D": "A função é crescente em todo o intervalo, inclusive entre −2 e 0 (110 → 220 → 440).",
         "E": "Também é crescente para as oitavas abaixo: de n = −2 para n = 0 a frequência sobe de 110 para 440 Hz."},
        "Multiplicar sempre pelo mesmo número a cada passo = **exponencial**. Somar sempre o mesmo número = linear (afim).",
        [rec("oitava", "correta"), rec("freq_piano", "dica"), rec("musica_mat", "dica"), rec("mem110", "analise", "Memorize Vestibular")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Frequência das notas Lá: dobra a cada oitava"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura de tabela e gráfico de crescimento exponencial")],
        "**Objetivo:** reconhecer um crescimento exponencial em dados de frequência sonora.\n\n**O que facilita:** a tabela deixa clara a duplicação.\n\n**O que dificulta:** confundir razão constante com diferença constante (A e C). A questão é interdisciplinar com Matemática (função exponencial).\n\n**Dados do INEP:** H17; difícil.",
        "Use um aplicativo de afinador no celular e toque as notas Lá de um teclado (ou de vídeos) para ver 220, 440, 880 Hz. Depois peça que os alunos façam o gráfico em papel milimetrado e comparem com uma reta.",
        "O Lá de 440 Hz é o padrão internacional de afinação; orquestras afinam por ele antes dos concertos.",
        recp("oitava", "freq_piano", "musica_mat"),
        (MEM.format(n=110),)),
}

salvar(PROVA, F)

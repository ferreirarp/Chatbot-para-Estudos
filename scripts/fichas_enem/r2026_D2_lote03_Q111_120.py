#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2026/dia-2-questao-{n}"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2026-dia-2/"
ASSP = "https://plataformaassaad.com.br/?p={p}"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2026/enem-dia-2-15-11-2026-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2026"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2026/segundo-dia/"
TM = "https://www.todamateria.com.br/gabarito-enem-2026-prova-ciencias-da-natureza-correcao-extraoficial/"
WP = "https://pt.wikipedia.org/wiki/"

novo("tm_cn", "Resolução comentada de Ciências da Natureza do ENEM 2026 (Toda Matéria)", TM, "comentario")
for n in (111, 115, 116, 118, 119):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (caderno azul)", MEM.format(n=n), "comentario")
novo("ass114", "Questão 114 resolvida e comentada (caderno azul)", ASS.format(n=114), "comentario")
novo("pol114", "Resolução da questão 114 (caderno azul, Poliedro)", POL.format(n=114), "comentario")
for n, p in ((112, 86344), (113, 86345), (117, 86349), (120, 86352)):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASSP.format(p=p), "comentario")
novo("des112", "Questão 112 do caderno azul (Descomplica)", DES + "a-tensao-eletrica-em-volt-entre-os-pontos-a-e-b-da-figura-qu/", "comentario")
novo("des113", "Questão 113 do caderno azul (Descomplica)", DES + "o-tempo-em-segundo-medido-foi-de/", "comentario")
novo("des117", "Questão 117 do caderno azul (Descomplica)", DES + "esse-processo-biotecnologico-difere-da-producao-de-algodao-t/", "comentario")
novo("des120", "Questão 120 do caderno azul (Descomplica)", DES + "o-sucesso-desse-condicionamento-pode-ser-avaliado-com-o-moni/", "comentario")
novo("vw120", "Questão resolvida: respiração aeróbica e lactato no sangue (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/questao-resolvida-do-enem-2026-respiracao-aerobica-e-lactato-no-sangue/", "comentario")
novo("fusao", "Fusão nuclear", WP + "Fus%C3%A3o_nuclear", "wikipedia")
novo("isot_h", "Isótopos do hidrogênio", WP + "Is%C3%B3topos_do_hidrog%C3%A9nio", "wikipedia")
novo("wheatstone", "Ponte de Wheatstone", WP + "Ponte_de_Wheatstone", "wikipedia")
novo("radar", "Radar", WP + "Radar_m%C3%B3vel", "wikipedia")
novo("recicl_bat", "Reciclagem de baterias", WP + "Reciclagem_de_baterias", "wikipedia")
novo("rsu", "Resíduos sólidos urbanos", WP + "Res%C3%ADduos_s%C3%B3lidos_urbanos", "wikipedia")
novo("rendimento", "Rendimento químico", WP + "Rendimento_qu%C3%ADmico", "wikipedia")
novo("vasos", "Vasos comunicantes", WP + "Vasos_comunicantes", "wikipedia")
novo("bacterias", "Bactéria (nutrição e fontes de carbono)", WP + "Bact%C3%A9rias", "wikipedia")
novo("fotossintese", "Fotossíntese", WP + "Fotoss%C3%ADntese", "wikipedia")
novo("gemeos", "Gêmeos", WP + "G%C3%AAmeos", "wikipedia")
novo("standby", "Stand by (modo de espera)", WP + "Stand_by", "wikipedia")
novo("ferm_lactica", "Fermentação láctica", WP + "Fermenta%C3%A7%C3%A3o_l%C3%A1ctica", "wikipedia")
novo("cori", "Ciclo de Cori", WP + "Ciclo_de_Cori", "wikipedia")
novo("resp_celular", "Respiração celular", WP + "Respira%C3%A7%C3%A3o_celular", "wikipedia")

F = {
    "111": mc(
        "Num reator de fusão, um núcleo de **deutério** (1 próton + 1 nêutron) e um de **trítio** (1 próton + 2 nêutrons) se juntam e formam uma **partícula α** (2 prótons + 2 nêutrons) e um **nêutron** livre. Dados do texto:\n- próton e nêutron têm a mesma massa (chame de m);\n- o **momento linear total** antes da reação é **zero**;\n- os produtos saem com **20 MeV** de energia cinética no total.\n\nA pergunta: quanto dessa energia fica com o nêutron?",
        "**1. Conservação do momento:** antes era zero, então depois também é. A partícula α e o nêutron saem em sentidos opostos com **momentos de mesmo módulo**: p_α = p_n.\n\n**2. Energia cinética em função do momento:** E = p²/(2M). Com o mesmo p, a energia é **inversamente proporcional à massa**.\n\n**3. Massas:** α tem 4m; o nêutron tem m. Então o nêutron leva **4 vezes mais** energia que a α.\n\n**4. Dividir os 20 MeV em 5 partes:** α fica com 1 parte (4 MeV), nêutron com 4 partes = **16 MeV**. Resposta **E**.",
        {"A": "4 MeV é a energia da **partícula α**, não do nêutron. Quem marca A inverteu as massas.",
         "B": "10 MeV seria dividir a energia ao meio, como se as duas partículas tivessem a mesma massa.",
         "C": "13 MeV não corresponde a nenhuma divisão coerente com as massas 4 : 1.",
         "D": "15 MeV aparece se alguém dividir na proporção 3 : 1 (usando massas erradas para a α)."},
        "Quando um sistema parado se divide em dois pedaços, os **momentos são iguais e opostos**, e o pedaço **mais leve fica com mais energia cinética** (proporção inversa às massas).",
        [rec("fusao", "enunciado"), rec("isot_h", "dica"), rec("mem111", "analise", "Memorize Vestibular"), rec("tm_cn", "A", "Toda Matéria")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Lei da conservação da quantidade de movimento (momento linear) e teorema do impulso", "Divisão da energia cinética entre produtos de fusão"),
         cl(FIS, "Energia, trabalho e potência", "Conceito de energia potencial e de energia cinética", "E = p²/2m: energia inversamente proporcional à massa com mesmo momento"),
         cl(QUI, "Transformações Químicas e Energia", "Reações de fissão e fusão nuclear", "Fusão deutério-trítio")],
        "**Objetivo:** combinar conservação do momento linear e energia cinética numa reação nuclear.\n\n**O que facilita:** o texto dá todas as condições (momento total nulo, massas iguais de próton e nêutron).\n\n**O que dificulta:** a relação E = p²/2m é pouco usada no ensino médio; sem ela, o aluno precisa montar duas equações (momento e energia). A alternativa A (energia da α) é a troca mais comum.",
        "Analogia com o canhão que recua: o canhão (pesado) e a bala (leve) saem com o mesmo momento, mas a bala leva quase toda a energia. Peça que os alunos refaçam o cálculo com massas 3 : 1 e 1 : 1 para ver como a divisão muda.",
        "Reatores experimentais de fusão, como o ITER, usam justamente a reação deutério-trítio. A energia levada pelos nêutrons é o que se pretende aproveitar para aquecer as paredes do reator e gerar eletricidade.",
        recp("fusao", "isot_h"),
        (MEM.format(n=111), TM)),
    "112": mc(
        "Um sensor de temperatura tem resistência que muda com o calor: **Rₛ = 20[1 + 0,002(T − 300)]**, com T em kelvin. Ele faz parte de um circuito em forma de losango (uma **ponte**) ligado a uma bateria de **12 V**:\n- ramo da esquerda: 40 Ω em cima e **Rₛ** embaixo, com o ponto **A** no meio;\n- ramo da direita: 40 Ω em cima e 20 Ω embaixo, com o ponto **B** no meio.\n\nA pergunta: qual é a tensão entre A e B quando o sensor está a **800 K**?",
        "**1. Resistência do sensor:** Rₛ = 20[1 + 0,002 × (800 − 300)] = 20 × (1 + 1) = **40 Ω**.\n\n**2. Cada ramo é um divisor de tensão** ligado aos 12 V (o ponto de baixo é o 0 V):\n- ramo de A: 40 Ω + 40 Ω → a tensão se divide ao meio → V_A = **6 V**;\n- ramo de B: 40 Ω + 20 Ω = 60 Ω → corrente 12/60 = 0,2 A → tensão no resistor de 20 Ω = 0,2 × 20 = 4 V → V_B = **4 V**.\n\n**3. Diferença:** V_A − V_B = 6 − 4 = **2,0 V**. Resposta **D**.",
        {"A": "5,0 V não sai dos divisores; pode vir de usar Rₛ errado (por exemplo, esquecer o \"1 +\" da expressão).",
         "B": "4,0 V é a tensão do ponto B em relação ao terra, não a diferença entre A e B.",
         "C": "3,0 V não corresponde a uma leitura correta; pode sair de misturar resistores de ramos diferentes.",
         "E": "1,0 V aparece com valores errados de Rₛ; a 800 K o sensor vale exatamente 40 Ω."},
        "Numa ponte, trate **cada lado como um divisor de tensão** separado, calcule o potencial de cada ponto do meio e subtraia.",
        [rec("wheatstone", "correta"), rec("ass112", "analise", "Plataforma Assaad"), rec("des112", "B", "Descomplica")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Ponte de resistores com sensor: divisores de tensão"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Resistência elétrica e resistividade", "Resistência que varia linearmente com a temperatura"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Cálculo de corrente e tensão em ramos em série")],
        "**Objetivo:** calcular a resistência do sensor por uma expressão dada e a tensão entre dois pontos de uma ponte.\n\n**O que facilita:** a conta da expressão dá um número redondo (40 Ω).\n\n**O que dificulta:** reconhecer que os dois ramos são independentes (divisores em paralelo com a bateria) e calcular a **diferença** de potencial, não o potencial de um ponto só.\n\n**Observação:** as explicações para os distratores A, C e E são reconstruções prováveis do raciocínio de quem errou.",
        "Monte a ponte no simulador de circuitos (ou com resistores reais) e varie o valor do sensor. Peça que os alunos descubram para qual temperatura a tensão entre A e B fica zero (ponte equilibrada: Rₛ = 80 Ω, T = 1.800 K).",
        "Sensores resistivos de temperatura (termistores e termorresistências) estão em ar-condicionados, geladeiras, carros e termômetros digitais. A ponte transforma a pequena mudança de resistência em uma tensão fácil de medir.",
        recp("wheatstone"),
        (ASSP.format(p=86344), DES + "a-tensao-eletrica-em-volt-entre-os-pontos-a-e-b-da-figura-qu/")),
    "113": mc(
        "Um radar emite ondas eletromagnéticas a **300 mil km/s**. Um avião estava a **75 km** do radar. O operador mediu o tempo entre **enviar** o sinal e **receber** o eco.\n\nA pergunta: que tempo foi medido?",
        "O sinal **vai** até o avião e **volta** ao radar. A distância percorrida é **2 × 75 = 150 km**.\n\nt = distância ÷ velocidade = 150 ÷ 300.000 = **0,0005 s = 5,0 × 10⁻⁴ s**. Resposta **E**.",
        {"A": "2,0 × 10³ s inverte a divisão (300.000 ÷ 150).",
         "B": "4,0 s não tem relação com os dados; ondas eletromagnéticas percorrem 75 km em uma fração minúscula de segundo.",
         "C": "5,0 × 10⁻¹ s erra a potência de 10 (por exemplo, usando a velocidade em m/s e a distância em km).",
         "D": "1,5 × 10⁻³ s é três vezes o valor correto; vem de erros na distância ou na conversão de unidades."},
        "Radar, sonar e eco: o sinal **vai e volta**. Use **o dobro da distância** (ou divida o tempo por 2 se for calcular a distância).",
        [rec("radar", "correta"), rec("ass113", "analise", "Plataforma Assaad"), rec("des113", "D", "Descomplica")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e comprimento de onda", "Tempo de ida e volta de onda de radar"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Notação Científica", "Cálculo com potências de 10")],
        "**Objetivo:** aplicar v = d/t num contexto de eco eletromagnético.\n\n**O que facilita:** a conta é simples.\n\n**O que dificulta:** lembrar que o sinal faz ida e volta e acertar a notação científica. Quem usa só 75 km encontra 2,5 × 10⁻⁴ s, que nem está nas alternativas, e pode ficar confuso.",
        "Compare radar (ondas eletromagnéticas) com sonar de golfinhos e morcegos (ondas sonoras). Peça que os alunos calculem o tempo de eco do som (340 m/s) para os mesmos 75 km e vejam a diferença enorme.",
        "Radares de controle de tráfego aéreo, radares meteorológicos e até os sensores de estacionamento de carros usam o mesmo princípio de medir o tempo do eco.",
        recp("radar"),
        (ASSP.format(p=86345), DES + "o-tempo-em-segundo-medido-foi-de/")),
    "114": mc(
        "O texto lista atividades humanas que alteram o ambiente: uso de combustíveis fósseis, descarte incorreto de resíduos, compostos de enxofre, pesticidas, agricultura rudimentar.\n\nA pergunta: qual delas resulta na **contaminação do lençol freático** (a água subterrânea)?",
        "O lençol freático é contaminado por substâncias que estão **no solo** e **descem com a água da chuva** (infiltração). Pilhas e baterias jogadas no lixo comum vão para lixões e aterros; com o tempo, o invólucro se rompe e libera **metais pesados** (mercúrio, cádmio, chumbo), que escorrem pelo solo até a água subterrânea. Resposta **C**.",
        {"A": "A queima de combustíveis fósseis polui principalmente o **ar** (CO₂, fuligem, óxidos).",
         "B": "Derivados de enxofre na atmosfera causam chuva ácida, que afeta solos e lagos, mas o foco é poluição atmosférica; não é a via direta de contaminação do lençol.",
         "D": "Derramamento de petróleo em alto-mar contamina o **oceano**, longe dos lençóis freáticos do continente.",
         "E": "Queimadas poluem o ar e empobrecem o solo, mas não são a principal causa de contaminação de água subterrânea."},
        "Lençol freático = água **debaixo da terra**. Procure a fonte de poluição que fica **no solo** e pode **infiltrar**.",
        [rec("recicl_bat", "correta"), rec("rsu", "dica"), rec("ass114", "analise", "Plataforma Assaad"), rec("pol114", "B", "Poliedro")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Metais pesados de pilhas e baterias no lençol freático"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Contaminação de águas subterrâneas")],
        "**Objetivo:** relacionar cada atividade poluidora ao compartimento ambiental que ela afeta.\n\n**O que facilita:** só a alternativa C envolve um resíduo sólido no solo.\n\n**O que dificulta:** a chuva ácida (B) também chega ao solo; é preciso escolher a relação mais direta com a água subterrânea.",
        "Peça que os alunos montem um quadro \"atividade × ar × água superficial × solo/lençol\". Depois localizem pontos de coleta de pilhas no bairro ou na escola.",
        "A legislação brasileira prevê que fabricantes e comerciantes recebam pilhas e baterias usadas (logística reversa). Muitos supermercados e lojas de eletrônicos têm coletores.",
        recp("recicl_bat", "rsu"),
        (ASS.format(n=114), POL.format(n=114))),
    "115": mc(
        "Um laboratório recupera cromo de um resíduo em duas etapas:\n1. **Cr³⁺ + 3 NaOH → Cr(OH)₃** (sólido);\n2. **2 Cr(OH)₃ → Cr₂O₃ + 3 H₂O** (aquecimento).\n\nPartiu-se de **5,2 g de Cr³⁺**; o rendimento foi **90%**. Massas molares: Cr = 52; O = 16.\n\nA pergunta: que massa de Cr₂O₃ foi obtida?",
        "**1. Mols de cromo:** 5,2 ÷ 52 = **0,1 mol** de Cr³⁺.\n\n**2. Proporção:** 1 Cr³⁺ → 1 Cr(OH)₃; e 2 Cr(OH)₃ → 1 Cr₂O₃. Então 0,1 mol de Cr dá **0,05 mol** de Cr₂O₃ (cada Cr₂O₃ tem 2 Cr).\n\n**3. Massa molar do Cr₂O₃:** 2 × 52 + 3 × 16 = **152 g/mol**. Massa teórica: 0,05 × 152 = **7,6 g**.\n\n**4. Rendimento de 90%:** 7,6 × 0,9 ≈ **6,8 g**. Resposta **B**.",
        {"A": "3,2 g não sai da proporção correta; pode vir de calcular só a massa de oxigênio ou de dividir por 2 duas vezes.",
         "C": "7,6 g é a massa **teórica** (100%). Faltou aplicar o rendimento de 90%.",
         "D": "8,4 g aparece se alguém dividir pelo rendimento (7,6 ÷ 0,9) em vez de multiplicar.",
         "E": "13,7 g esquece que 2 Cr formam **um** Cr₂O₃ (usa 0,1 mol de Cr₂O₃ e depois aplica 90%)."},
        "Siga o **átomo de cromo**: cada Cr₂O₃ guarda 2 Cr. E o rendimento sempre **diminui** a massa: multiplique por 0,9.",
        [rec("rendimento", "correta"), rec("mem115", "analise", "Memorize Vestibular"), rec("tm_cn", "C", "Toda Matéria")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Estequiometria em duas etapas com rendimento"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Recuperação de cromo de resíduos de laboratório")],
        "**Objetivo:** fazer estequiometria com reações sucessivas e aplicar rendimento.\n\n**O que facilita:** os números são redondos (0,1 mol de Cr).\n\n**O que dificulta:** a proporção 2 : 1 na segunda reação e não esquecer o rendimento. As alternativas C, D e E correspondem a erros típicos dessas duas etapas.",
        "Use a estratégia de \"seguir o átomo\": o cromo entra como Cr³⁺ e termina no Cr₂O₃, sem se perder. Peça que os alunos resolvam sem montar as duas regras de três, só pelo balanço do Cr.",
        "O cromo(VI) é tóxico e cancerígeno; laboratórios e indústrias de galvanoplastia e curtumes precisam tratar seus efluentes. Recuperar o metal reduz poluição e custo.",
        recp("rendimento"),
        (MEM.format(n=115), TM)),
    "116": mc(
        "Dois líquidos que não se misturam, **A** e **B**, estão num tubo em **U**. Medem-se as alturas de cada líquido **acima da linha de separação** entre eles: h_A1 (esquerda) e h_B1 (direita). Depois, **acrescenta-se mais líquido A** pela esquerda. Medem-se as novas alturas h_A2 e h_B2, do mesmo jeito.\n\nA pergunta: como as novas alturas se comparam com as antigas?",
        "No equilíbrio, os pontos no **mesmo nível dentro do mesmo líquido** têm a mesma pressão. Na altura da linha de separação: **ρ_A · h_A = ρ_B · h_B**.\n\nO volume de **B não mudou**, e o tubo tem a mesma largura; então a coluna de B **acima da separação** continua com a mesma altura: **h_B2 = h_B1**.\n\nComo ρ_A, ρ_B e h_B não mudaram, h_A também não muda: **h_A2 = h_A1**. O líquido A acrescentado só **empurra tudo**: a linha de separação e o líquido B sobem juntos, mas as alturas medidas a partir da separação ficam iguais. Resposta **A**.",
        {"B": "Parece intuitivo que h_A aumente, porque se colocou mais A. Mas o excesso de A se acomoda **abaixo** do nível de referência; a coluna de A acima da separação continua equilibrando a mesma coluna de B.",
         "C": "A quantidade de B não mudou, então h_B não pode aumentar.",
         "D": "Para h_A diminuir com h_B aumentando, as densidades teriam de mudar. Nada disso acontece.",
         "E": "h_B não muda (a quantidade de B é a mesma), e por isso h_A também não."},
        "No tubo em U, a regra é **ρ_A·h_A = ρ_B·h_B**, com as alturas medidas **a partir da separação**. Se nem as densidades nem a quantidade do líquido \"preso\" mudam, as alturas também não mudam.",
        [rec("vasos", "correta"), rec("mem116", "analise", "Memorize Vestibular"), rec("tm_cn", "B", "Toda Matéria")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Princípios de Pascal, Arquimedes e Stevin: condições de flutuação, relação entre diferença de nível e pressão hidrostática", "Líquidos imiscíveis em tubo em U (Stevin)")],
        "**Objetivo:** aplicar o teorema de Stevin a líquidos imiscíveis em vasos comunicantes.\n\n**O que facilita:** não há contas.\n\n**O que dificulta:** a intuição de que \"mais líquido A = coluna de A maior\". É preciso perceber que as alturas são medidas a partir da linha de separação, que se desloca junto.",
        "Faça o experimento com água e óleo numa mangueira transparente em U. Marque com fita as alturas, acrescente água e meça de novo a partir da nova separação. A turma vê que as alturas relativas se mantêm.",
        "O tubo em U com líquidos é a base do manômetro, usado para medir pressão de gases em laboratórios e em equipamentos médicos antigos.",
        recp("vasos"),
        (MEM.format(n=116), TM)),
    "117": mc(
        "O algodão é celulose feita por uma **planta**. Uma alternativa é usar a bactéria *Gluconacetobacter xylinus*, que produz celulose **ligando moléculas de glicose em cadeia**. O processo bacteriano precisa de condições de laboratório (temperatura, **nutrientes**, energia) e ainda é caro.\n\nA pergunta: em que esse processo é diferente da produção de algodão?",
        "A planta de algodão é **autótrofa**: faz fotossíntese e fabrica a glicose a partir do **CO₂ do ar**. A bactéria é **heterótrofa**: não faz fotossíntese, então precisa **receber açúcares** (carboidratos) no meio de cultura e usa esse carbono para montar a celulose. A diferença está na **fonte de carbono**. Resposta **D**.",
        {"A": "É o contrário: quem retira carbono da atmosfera é a planta (fotossíntese), não a bactéria.",
         "B": "Fotólise da água e liberação de O₂ são etapas da fotossíntese, feita pela planta.",
         "C": "Polissacarídeos se formam por **condensação** (desidratação): cada ligação entre glicoses libera água. Hidratação seria o inverso (quebra).",
         "E": "Síntese de macromoléculas é **anabolismo**. Reações catabólicas quebram moléculas. A alternativa mistura os dois termos."},
        "Compare **de onde vem o carbono**: autótrofo usa CO₂; heterótrofo usa matéria orgânica pronta (açúcares).",
        [rec("bacterias", "correta"), rec("fotossintese", "A"), rec("ass117", "analise", "Plataforma Assaad"), rec("des117", "C", "Descomplica")],
        [cl(BIO, "Identidade dos seres vivos", "Autótrofos e heterótrofos", "Bactéria heterótrofa × planta autótrofa na produção de celulose"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Celulose bacteriana"),
         cl(BIO, "Moléculas, células e tecidos", "Aspectos gerais do metabolismo celular", "Anabolismo: polimerização por condensação")],
        "**Objetivo:** distinguir autotrofia e heterotrofia e aplicar conceitos de metabolismo (anabolismo, condensação).\n\n**O que facilita:** o texto cita \"nutrientes\" nas condições de cultivo da bactéria.\n\n**O que dificulta:** as alternativas C e E usam termos corretos de bioquímica de forma trocada (hidratação × condensação; catabólica × anabólica).",
        "Faça um quadro de duas colunas (algodão × bactéria) com: fonte de energia, fonte de carbono, produto, condições de cultivo. Depois revise anabolismo e catabolismo com exemplos (síntese de glicogênio × respiração).",
        "A celulose bacteriana é pura e muito resistente; é estudada para curativos de queimaduras, membranas médicas e tecidos sustentáveis. A kombucha forma uma película de celulose produzida por bactérias semelhantes.",
        recp("bacterias", "fotossintese"),
        (ASSP.format(p=86349), DES + "esse-processo-biotecnologico-difere-da-producao-de-algodao-t/")),
    "118": mc(
        "Um casal fez **fertilização in vitro**. Num primeiro procedimento, formou-se **um embrião**, que foi congelado. Num segundo, formou-se **outro embrião**. Os dois foram implantados juntos no útero e nasceram gêmeos.\n\nA pergunta: que tipo de gêmeos são e qual pode ser o sexo deles?",
        "Cada embrião veio de **um óvulo diferente fecundado por um espermatozoide diferente**, em momentos diferentes. São dois zigotos: gêmeos **dizigóticos** (fraternos). Eles são geneticamente tão diferentes quanto dois irmãos comuns. O sexo de cada um depende do espermatozoide (X ou Y) que fecundou o óvulo, então podem ser **do mesmo sexo ou de sexos diferentes**. Resposta **D**.",
        {"A": "São dizigóticos, mas nada obriga o mesmo sexo: cada fecundação é independente.",
         "B": "Monozigóticos surgem de **um** zigoto que se divide. Aqui houve dois zigotos, formados em procedimentos separados.",
         "C": "Dizigóticos podem, sim, ser do mesmo sexo. \"Obrigatoriamente de sexos diferentes\" está errado.",
         "E": "Não são monozigóticos; e monozigóticos, por terem o mesmo DNA, seriam sempre do mesmo sexo."},
        "**Quantos zigotos?** Um zigoto que se divide = monozigóticos (mesmo DNA, mesmo sexo). Dois zigotos = dizigóticos (como irmãos comuns, sexo pode variar).",
        [rec("gemeos", "correta"), rec("mem118", "analise", "Memorize Vestibular"), rec("tm_cn", "A", "Toda Matéria")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Gêmeos dizigóticos por fertilização in vitro"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Determinação do sexo pelo espermatozoide (X ou Y)")],
        "**Objetivo:** classificar gêmeos pela origem (número de zigotos) e prever a possibilidade de sexos.\n\n**O que facilita:** o texto descreve claramente dois embriões formados separadamente.\n\n**O que dificulta:** o contexto de reprodução assistida e o congelamento podem confundir quem associa \"gêmeos\" a \"idênticos\". A palavra \"obrigatoriamente\" nas alternativas exige atenção.",
        "Peça que os alunos expliquem por que gêmeos de sexos diferentes nunca são idênticos. Depois discuta: se dois embriões fossem formados a partir de um único zigoto dividido no laboratório, que tipo de gêmeos seriam?",
        "A fertilização in vitro aumentou a frequência de gestações gemelares, por isso as regras médicas atuais limitam o número de embriões transferidos por procedimento, conforme a idade da mulher.",
        recp("gemeos"),
        (MEM.format(n=118), TM)),
    "119": mc(
        "O manual de uma TV informa: **158 W** em uso e **1 W** em espera (standby). A TV foi usada por **4 horas** e ficou em espera o **resto do dia**.\n\nA pergunta: que porcentagem da energia total do dia foi gasta **em espera**?",
        "Energia = potência × tempo.\n\n**Em uso:** 158 W × 4 h = **632 Wh**.\n\n**Em espera:** o resto do dia são 24 − 4 = 20 h → 1 W × 20 h = **20 Wh**.\n\n**Total:** 632 + 20 = **652 Wh**.\n\n**Porcentagem:** 20 ÷ 652 ≈ 0,031 ≈ **3%**. Resposta **D**.",
        {"A": "0,2% não corresponde à conta correta; pode vir de comparar só as potências de outra forma ou errar a casa decimal.",
         "B": "0,6% é aproximadamente 1 W ÷ 158 W: compara as potências e esquece que os tempos são diferentes.",
         "C": "1,0% não sai de nenhum cálculo coerente com os tempos de 4 h e 20 h.",
         "E": "20% confunde 20 Wh com 20%: usa o valor da energia em espera como se fosse a porcentagem."},
        "Porcentagem de **energia** exige **potência × tempo** de cada parte. Não compare só as potências.",
        [rec("standby", "correta"), rec("mem119", "analise", "Memorize Vestibular"), rec("tm_cn", "B", "Toda Matéria")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Consumo em uso e em modo de espera (standby)"),
         cl("Matemática", "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem de uma parte no total")],
        "**Objetivo:** calcular energia elétrica (P × t) e expressar uma parcela em porcentagem.\n\n**O que facilita:** números e unidades simples.\n\n**O que dificulta:** lembrar que o \"resto do dia\" são 20 h e comparar energias, não potências.\n\n**Observação:** as justificativas para os distratores A, C e E são reconstruções prováveis.",
        "Peça que cada aluno liste os aparelhos que ficam em standby em casa (TV, micro-ondas, carregadores) e estime o consumo mensal. Compare com o valor da conta de luz.",
        "Programas de eficiência energética recomendam desligar aparelhos da tomada ou usar réguas com interruptor; somados, os consumos em espera de muitos aparelhos podem pesar na conta de luz.",
        recp("standby"),
        (MEM.format(n=119), TM)),
    "120": mc(
        "As células musculares fazem ATP a partir de glicose ou glicogênio. Nos dois casos se forma **piruvato**:\n- sem oxigênio suficiente (anaeróbica), o piruvato vira **lactato**;\n- com oxigênio (aeróbica), o piruvato vai para a **mitocôndria**, com rendimento energético muito maior.\n\nMaratonistas treinam em altitude para que, no esforço, o músculo use **mais a via aeróbica**.\n\nA pergunta: que resultado no exame de sangue mostraria que o treino deu certo?",
        "O **lactato** só aparece na via **anaeróbica**. Se o músculo passou a usar mais a respiração aeróbica, menos piruvato é desviado para lactato, e o lactato no sangue **diminui** durante o esforço. Resposta **C**.",
        {"A": "A glicemia (glicose no sangue) não indica qual via o músculo está usando; ela é regulada por hormônios.",
         "B": "O teor de proteínas no sangue não tem relação direta com a via de produção de ATP.",
         "D": "O treino em altitude tende a **aumentar** o número de hemácias, para transportar mais oxigênio. Redução seria o oposto.",
         "E": "O piruvato é formado nas duas vias; se a via aeróbica funciona bem, ele é consumido na mitocôndria e não se acumula."},
        "Procure no texto o produto que aparece **em uma via só**. É ele que serve de marcador: aqui, o **lactato** = sinal de metabolismo anaeróbico.",
        [rec("ferm_lactica", "correta"), rec("resp_celular", "dica"), rec("cori", "analise"), rec("vw120", "E", "Vestibulando Web"), rec("ass120", "D", "Plataforma Assaad")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Via aeróbica × fermentação láctica no músculo"),
         cl(BIO, "Qualidade de vida das populações humanas", "Exercícios físicos e vida saudável", "Treino em altitude e lactato sanguíneo")],
        "**Objetivo:** usar a relação entre vias metabólicas e seus produtos para escolher um marcador sanguíneo.\n\n**O que facilita:** o texto descreve as duas vias e seus produtos.\n\n**O que dificulta:** a alternativa D atrai quem sabe que a altitude muda as hemácias, mas erra o sentido (elas aumentam).",
        "Use dados de um teste de lactato de atletas (lactato × velocidade). Peça que os alunos expliquem por que a curva de um atleta treinado fica deslocada para a direita.",
        "Medir lactato no sangue é comum no esporte de alto rendimento para ajustar a intensidade dos treinos. Cidades em grande altitude, como La Paz, são usadas por atletas para esse tipo de preparação.",
        recp("ferm_lactica", "resp_celular", "cori"),
        (ASSP.format(p=86352), DES + "o-sucesso-desse-condicionamento-pode-ser-avaliado-com-o-moni/", "https://www.vestibulandoweb.com.br/questoes/questao-resolvida-do-enem-2026-respiracao-aerobica-e-lactato-no-sangue/")),
}

salvar(PROVA, F)

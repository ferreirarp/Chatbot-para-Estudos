#!/usr/bin/env python3
"""ENEM 2025, reaplicação, 2º dia (caderno 7): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
HP = "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-{n}/"
# Correspondência conferida pelo conteúdo da página (caderno de referência do Hplus -> caderno 7).
MAPA = {113: 105, 114: 106}
for nosso, ref in MAPA.items():
    novo(f"hp{nosso}", f"Resolução comentada (Hplus Medicina; questão {ref} no caderno de referência)", HP.format(n=ref), "comentario")
SEM_RES = ("**Resoluções publicadas:** não foram encontradas resoluções publicadas desta questão da reaplicação "
           "nas buscas desta sessão; a resolução acima foi feita e conferida aqui.")

novo("cadeia_resp", "Cadeia respiratória", "https://pt.wikipedia.org/wiki/Cadeia_respirat%C3%B3ria", "wikipedia")
novo("cadmio", "Cádmio", "https://pt.wikipedia.org/wiki/C%C3%A1dmio", "wikipedia")
novo("respiracao_cel", "Respiração celular", "https://pt.wikipedia.org/wiki/Respira%C3%A7%C3%A3o_celular", "wikipedia")
novo("sirius", "Sirius (acelerador de partículas)", "https://pt.wikipedia.org/wiki/Sirius_(acelerador_de_part%C3%ADculas)", "wikipedia")
novo("sincrotron", "Síncrotron", "https://pt.wikipedia.org/wiki/S%C3%ADncrotron", "wikipedia")
novo("exame_hiv", "Exame de HIV", "https://pt.wikipedia.org/wiki/Exame_de_HIV", "wikipedia")
novo("hiv", "Vírus da imunodeficiência humana", "https://pt.wikipedia.org/wiki/V%C3%ADrus_da_imunodefici%C3%AAncia_humana", "wikipedia")
novo("leclanche", "Pilha de Leclanché (pilha seca)", "https://pt.wikipedia.org/wiki/Pilha_de_Leclanch%C3%A9", "wikipedia")
novo("pilha_alcalina", "Pilha alcalina", "https://pt.wikipedia.org/wiki/Pilha_alcalina", "wikipedia")
novo("calor_especifico", "Calor específico", "https://pt.wikipedia.org/wiki/Calor_espec%C3%ADfico", "wikipedia")
novo("equiv_mec", "Equivalente mecânico do calor", "https://pt.wikipedia.org/wiki/Equivalente_mec%C3%A2nico_do_calor", "wikipedia")
novo("chuva_acida", "Chuva ácida", "https://pt.wikipedia.org/wiki/Chuva_%C3%A1cida", "wikipedia")
novo("so2", "Dióxido de enxofre", "https://pt.wikipedia.org/wiki/Di%C3%B3xido_de_enxofre", "wikipedia")
novo("dbo", "Demanda bioquímica de oxigênio", "https://pt.wikipedia.org/wiki/Demanda_bioqu%C3%ADmica_de_oxig%C3%AAnio", "wikipedia")
novo("trat_esgoto", "Tratamento de esgoto", "https://pt.wikipedia.org/wiki/Tratamento_de_esgoto", "wikipedia")
novo("retinilideno", "Proteína retinilideno (retinal e isomerização cis-trans)", "https://pt.wikipedia.org/wiki/Prote%C3%ADna_retinilideno", "wikipedia")
novo("fotoquimica", "Fotoquímica", "https://pt.wikipedia.org/wiki/Fotoqu%C3%ADmica", "wikipedia")
novo("teniase", "Teníase", "https://pt.wikipedia.org/wiki/Ten%C3%ADase", "wikipedia")
novo("ph", "pH (potencial hidrogeniônico)", "https://pt.wikipedia.org/wiki/Potencial_hidrogeni%C3%B4nico", "wikipedia")
novo("cisticercose", "Cisticercose", "https://pt.wikipedia.org/wiki/Cisticercose", "wikipedia")

F = {
    "111": mc(
        "Camundongos inalaram **cádmio** (metal presente na fumaça do cigarro) e ficaram bem menos férteis. A causa encontrada: a **cadeia respiratória das mitocôndrias** dos espermatozoides passou a funcionar mal.\n\nA pergunta: que consequência isso tem dentro da célula?",
        "A **cadeia respiratória** fica na mitocôndria e é a etapa da respiração celular que produz **a maior parte do ATP**. Se ela falha, a célula fica com **pouco ATP**, isto é, pouca energia. O espermatozoide precisa de muita energia para mover o flagelo e nadar até o óvulo; sem ATP, ele perde mobilidade e a fertilidade cai. Resposta **A**.",
        {"B": "O CO₂ é liberado no ciclo de Krebs, antes da cadeia. Com a respiração prejudicada, a tendência é produzir **menos** CO₂, não mais.",
         "C": "O oxigênio é consumido justamente **na** cadeia respiratória (é o aceptor final de elétrons). Se ela falha, o consumo de O₂ **cai**.",
         "D": "A glicólise acontece no citoplasma, fora da mitocôndria. Com pouco ATP, a célula tende até a acelerar a glicólise para compensar.",
         "E": "Acúmulo de glicogênio não é a consequência direta. O problema central é a falta de energia (ATP)."},
        "Mitocôndria = **usina de ATP**. Problema na mitocôndria → **menos ATP** → o que gasta mais energia (músculo, neurônio, espermatozoide) sofre primeiro.",
        [rec("cadeia_resp", "correta"), rec("respiracao_cel", "C"), rec("cadmio", "dica")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Cadeia respiratória mitocondrial e produção de ATP"),
         cl(BIO, "Qualidade de vida das populações humanas", "Aspectos sociais da biologia: uso indevido de drogas; gravidez na adolescência; obesidade", "Cádmio do cigarro e fertilidade masculina")],
        "**Objetivo:** relacionar uma falha da mitocôndria à queda na produção de energia celular.\n\n**O que facilita:** a ligação mitocôndria → ATP é uma das mais conhecidas da Biologia.\n\n**O que dificulta:** C e B usam substâncias que participam da respiração (O₂ e CO₂) e confundem quem não lembra o sentido do efeito.\n\n**Dados do INEP:** habilidade H15; dificuldade mediana.\n\n" + SEM_RES,
        "Desenhe a respiração celular em três \"estações\" (glicólise no citoplasma; Krebs e cadeia respiratória na mitocôndria) e marque onde entra O₂, onde sai CO₂ e onde se forma mais ATP. Depois, pergunte o que acontece se cada estação \"quebrar\".",
        "O cigarro tem centenas de substâncias tóxicas, entre elas metais como o cádmio. Estudos associam o tabagismo à redução da qualidade do sêmen; é um argumento a mais em campanhas antitabagismo voltadas aos jovens.",
        recp("cadeia_resp", "respiracao_cel", "tabagismo")),
    "112": mc(
        "O **Sirius**, acelerador de partículas brasileiro, tem um feixe de elétrons com energia cinética de **3,0 GeV** (3,0 × 10⁹ eV). O feixe percorre **520 m em 1,7 × 10⁻⁶ s**. Para comparar, imagine um **carro de 960 kg** com a **mesma energia cinética**. Dado: 1 eV = 1,6 × 10⁻¹⁹ J.\n\nA pergunta: qual é a razão entre a velocidade do feixe e a do carro?",
        "**1. Velocidade do feixe:** v = 520 / (1,7 × 10⁻⁶) ≈ **3 × 10⁸ m/s** (praticamente a velocidade da luz).\n\n**2. Energia em joules:** E = 3,0 × 10⁹ × 1,6 × 10⁻¹⁹ = **4,8 × 10⁻¹⁰ J**.\n\n**3. Velocidade do carro:** E = m·v²/2 → v² = 2E/m = (9,6 × 10⁻¹⁰) / 960 = **10⁻¹²** → v = **10⁻⁶ m/s** (um milionésimo de metro por segundo!).\n\n**4. Razão:** (3 × 10⁸) / (10⁻⁶) = **3 × 10¹⁴**.\n\nResposta **C**.",
        {"A": "6 × 10²⁰ não sai das contas certas; é um valor muito maior que a razão entre as velocidades.",
         "B": "3√2 × 10¹⁴ aparece quando se esquece o fator 2 da energia cinética (usando v² = E/m em vez de 2E/m).",
         "D": "12 × 10¹⁴ é quatro vezes o valor certo; não corresponde às velocidades calculadas.",
         "E": "3√1,6 × 10³ não corresponde às contas; o resultado precisa comparar ~10⁸ m/s com ~10⁻⁶ m/s, o que dá uma potência perto de 10¹⁴."},
        "Converta **eV em joules** antes de usar a fórmula da energia cinética. E lembre: E = m·v²/2, então **v = √(2E/m)**.",
        [rec("sirius", "correta"), rec("sincrotron", "dica")],
        [cl(FIS, "Energia, trabalho e potência", "Conceito de energia potencial e de energia cinética", "Energia cinética do carro e conversão de elétron-volt para joule"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Notação Científica", "Razão entre velocidades com potências de 10"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Velocidade do feixe: distância/tempo")],
        "**Objetivo:** comparar ordens de grandeza usando velocidade média, energia cinética e conversão de unidades.\n\n**O que facilita:** os números foram escolhidos para dar potências de 10 exatas (v² = 10⁻¹²).\n\n**O que dificulta:** muitas etapas, conversão de eV para J e notação científica. Para o elétron, a energia é relativística (não vale ½mv²), mas a questão só pede ½mv² para o **carro**; para o feixe, a velocidade sai de distância/tempo. Quem tenta usar ½mv² no elétron se perde.\n\n**Dados do INEP:** H19; dificílima.\n\n" + SEM_RES,
        "Discuta o resultado com a turma: a energia de um elétron do Sirius moveria um carro a apenas um milionésimo de metro por segundo. Isso mostra como a energia de uma única partícula é minúscula em escala humana, mesmo sendo enorme para a partícula.",
        "O Sirius, em Campinas, é uma das fontes de luz síncrotron de 4ª geração do mundo e foi usado, por exemplo, em estudos de proteínas do coronavírus. Pesquisadores de todo o país podem submeter projetos para usar suas linhas de luz.",
        recp("sirius", "sincrotron")),
    "113": mc(
        "Um paciente tem febre, suor noturno, perda de peso e infecções frequentes. O médico suspeita de **HIV** e pede um teste. O esquema mostra o teste (ELISA):\n1. o fundo da placa tem **antígenos do HIV** grudados;\n2. coloca-se o **plasma** do paciente;\n3. depois entra um **anticorpo secundário ligado a uma enzima**;\n4. a enzima produz uma **cor**: teste positivo.\n\nA pergunta: que elemento do sangue do paciente é responsável pelo resultado positivo?",
        "O teste já traz o **antígeno** do HIV pronto na placa. O que ele procura no sangue é algo que **se prenda a esse antígeno**: os **anticorpos anti-HIV** que o paciente produziu, e que ficam no **plasma**. Se esses anticorpos existem, eles grudam no antígeno; o anticorpo secundário com enzima gruda neles e a cor aparece. Resposta **D**.",
        {"A": "O antígeno do vírus é colocado **pelo teste**, no fundo da placa. Não é o que se procura na amostra.",
         "B": "O teste usa o plasma; os leucócitos ficam separados no tubo e não participam da reação mostrada.",
         "C": "A enzima está no **anticorpo secundário**, que é um reagente do teste. Não vem do sangue do paciente.",
         "E": "As hemácias ficam no fundo do tubo, separadas. O HIV infecta células de defesa, não hemácias."},
        "No ELISA \"indireto\", pergunte: **o que o teste já traz pronto** e **o que vem do paciente?** Se o teste traz o antígeno, ele procura **anticorpo**.",
        [rec("exame_hiv", "correta"), rec("hiv", "dica"), rec("hp113", "analise", "Hplus Medicina")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Antígenos e anticorpos", "Teste ELISA: anticorpos anti-HIV no plasma"),
         cl(BIO, "Qualidade de vida das populações humanas", "Doenças sexualmente transmissíveis", "Diagnóstico laboratorial do HIV")],
        "**Objetivo:** interpretar o esquema de um teste imunológico e identificar o que ele detecta.\n\n**O que facilita:** a legenda mostra todos os elementos.\n\n**O que dificulta:** o esquema é longo e cheio de símbolos; quem pensa \"o teste procura o vírus\" marca A. Pelos dados do INEP, foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H29; impossível (a faixa mais alta da escala de dificuldade).",
        "Represente o ELISA com peças de encaixe (Lego ou recortes de papel): a placa com o \"antígeno\", o \"anticorpo do paciente\" que encaixa, e o \"anticorpo com enzima\" que só encaixa se o segundo estiver lá. Depois mostre o caso negativo: sem anticorpo do paciente, nada encaixa e não há cor.",
        "Testes rápidos de HIV, oferecidos de graça no SUS, também detectam anticorpos. Por isso existe a \"janela imunológica\": logo após a infecção, o corpo ainda não produziu anticorpos suficientes, e o teste pode dar negativo.",
        recp("exame_hiv", "hiv", "sistema_imune"),
        (HP.format(n=105), "https://pt.wikipedia.org/wiki/Exame_de_HIV")),
    "114": mc(
        "Na **pilha seca ácida** (a pilha comum), o zinco é o polo negativo e o MnO₂ reage no polo positivo, produzindo **gás amônia (NH₃)**. Esse gás vai se acumulando e **atrapalha a passagem de corrente**. Diz a sabedoria popular que, colocando a pilha no **congelador**, ela funciona mais alguns minutos.\n\nA pergunta: por que isso acontece?",
        "A **solubilidade de gases em líquidos aumenta quando a temperatura diminui** (é por isso que refrigerante gelado guarda mais gás). No congelador, parte do NH₃ que formava uma barreira gasosa **se dissolve** na pasta úmida da pilha. Sem a barreira, a corrente volta a passar por um tempo. Resposta **A**.",
        {"B": "Esfriar não inverte a reação nem recarrega a pilha. Para recarregar seria preciso fornecer energia elétrica, e a pilha seca nem é recarregável.",
         "C": "Gases **contraem** ao ser resfriados, não expandem. E a explicação principal é a dissolução do gás, não a variação de volume.",
         "D": "Esfriar deixa as reações mais lentas, mas não \"cessa\" a produção do gás; e isso não eliminaria o gás que já estava acumulado.",
         "E": "Mais bolhas atrapalhariam ainda mais a corrente. É o contrário: o frio diminui a quantidade de gás livre."},
        "Regra de ouro: **gás dissolve melhor no frio** (refrigerante gelado, peixes em água fria). Sólidos, em geral, ao contrário.",
        [rec("leclanche", "correta"), rec("pilha_alcalina", "B"), rec("hp114", "analise", "Hplus Medicina")],
        [cl(QUI, "Água", "Solubilidade", "Solubilidade de gases aumenta com a diminuição da temperatura"),
         cl(QUI, "Transformações Químicas e Energia", "Pilha", "Pilha seca de Leclanché e acúmulo de NH₃ no cátodo")],
        "**Objetivo:** explicar um fato do cotidiano pela relação entre temperatura e solubilidade de gases.\n\n**O que facilita:** o texto diz que o problema é o gás acumulado.\n\n**O que dificulta:** o contexto de pilhas faz pensar em eletroquímica (B, D, E), quando a resposta é sobre solubilidade. Pelos dados do INEP, foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H3; dificílima.",
        "Abra duas garrafas de refrigerante, uma gelada e uma em temperatura ambiente, e compare a quantidade de gás que escapa. Depois, peça que os alunos usem a mesma ideia para explicar a pilha no congelador e a morte de peixes em rios aquecidos.",
        "Pilhas comuns e alcalinas devem ser descartadas em pontos de coleta, nunca no lixo comum, por conterem metais. A Resolução Conama 401, de 2008, trata do recolhimento de pilhas e baterias no Brasil.",
        recp("leclanche", "pilha_alcalina"),
        (HP.format(n=106), "https://pt.wikipedia.org/wiki/Pilha_de_Leclanch%C3%A9")),
    "115": mc(
        "Um aquecedor solar tem reservatório de **400 L** e um resistor de apoio de 2 000 W, que aquece a água em dias nublados. O resistor liga quando a água está a **25 °C** e desliga a **35 °C**. Dados: c = 1 000 cal/(kg·°C), 1 cal = 4,2 J, densidade da água 1 kg/L.\n\nA pergunta: com o reservatório cheio, quanta energia o resistor dissipa, em **watt-hora**?",
        "**1. Massa:** 400 L → **400 kg**.\n\n**2. Calor:** Q = m·c·ΔT = 400 × 1 000 × 10 = **4 × 10⁶ cal**.\n\n**3. Em joules:** 4 × 10⁶ × 4,2 = **1,68 × 10⁷ J**.\n\n**4. Em watt-hora:** 1 Wh = 3 600 J → 1,68 × 10⁷ / 3 600 ≈ **4 667 Wh ≈ 4,7 × 10³ Wh**.\n\nResposta **C**.",
        {"A": "1,1 × 10³ Wh sai de dividir as **calorias** por 3 600, sem multiplicar por 4,2. Faltou converter cal em J.",
         "B": "2,0 × 10³ Wh seria a energia do resistor funcionando só **1 hora**. O tempo real depende de quanto calor a água precisa.",
         "D": "4,2 × 10⁴ Wh não corresponde à conversão correta de joules para watt-hora.",
         "E": "1,7 × 10⁷ é a energia em **joules**. A questão pede watt-hora: falta dividir por 3 600."},
        "Guarde as conversões: **1 cal = 4,2 J** (dado) e **1 Wh = 3 600 J** (1 W durante 3 600 s). Escreva a unidade em cada passo.",
        [rec("calor_especifico", "correta"), rec("equiv_mec", "A")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Capacidade calorífica e calor específico", "Q = m·c·ΔT no reservatório do aquecedor solar"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Conversão de joule para watt-hora")],
        "**Objetivo:** calcular a energia para aquecer a água e convertê-la entre caloria, joule e watt-hora.\n\n**O que facilita:** a fórmula Q = m·c·ΔT é bem conhecida.\n\n**O que dificulta:** duas conversões de unidade em sequência; a tabela traz dados que não são usados (tensão, corrente, disjuntor) e distraem. Pelos dados do INEP, foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H6; impossível (a faixa mais alta da escala de dificuldade).\n\n" + SEM_RES,
        "Peça que os alunos calculem, com a tarifa de energia da conta de luz da casa deles, quanto custaria aquecer os 400 L com o resistor (4,7 kWh × preço do kWh). Depois, compare com um chuveiro elétrico ligado por 10 minutos.",
        "Aquecedores solares são incentivados em programas habitacionais porque reduzem o consumo do chuveiro elétrico, um dos aparelhos que mais gastam energia nas casas brasileiras.",
        recp("calor_especifico", "equiv_mec")),
    "116": mc(
        "O etanol é obtido pela **fermentação da sacarose**:\n\nC₁₂H₂₂O₁₁ + H₂O → **4** C₂H₅OH + 4 CO₂\n\nDados: etanol 46 g/mol e densidade 0,8 g/mL; sacarose 342 g/mol. Uma biomassa de 85 kg contém **45 kg de sacarose**. O rendimento foi de **85%**.\n\nA pergunta: quantos litros de etanol foram obtidos, aproximadamente?",
        "**1. Mols de sacarose:** 45 000 g / 342 g/mol ≈ **131,6 mol**.\n\n**2. Mols de etanol (1 : 4):** 131,6 × 4 ≈ **526 mol**.\n\n**3. Massa de etanol:** 526 × 46 ≈ **24 200 g** (100% de rendimento).\n\n**4. Rendimento de 85%:** 24 200 × 0,85 ≈ **20 600 g**.\n\n**5. Volume:** 20 600 g / 0,8 g/mL ≈ 25 700 mL ≈ **26 L**.\n\nResposta **D**.",
        {"A": "16 L não sai da proporção correta 1 sacarose : 4 etanol com os dados dados.",
         "B": "20 L é perto da **massa** de etanol em kg (≈ 20,6 kg) com rendimento. Faltou dividir pela densidade.",
         "C": "24 L é perto da massa (≈ 24,2 kg) **sem** o rendimento e sem a densidade.",
         "E": "30 L é o volume **sem** aplicar o rendimento de 85%."},
        "Use só a **sacarose** (45 kg), não a biomassa toda (85 kg). Depois siga a ordem: **massa → mol → proporção → massa → rendimento → volume**.",
        [rec("fermentacao", "correta"), rec("etanol_br", "dica")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Estequiometria com rendimento e densidade: sacarose → etanol"),
         cl(QUI, "Compostos de Carbono", "Fermentação", "Fermentação alcoólica da sacarose")],
        "**Objetivo:** fazer um cálculo estequiométrico completo com rendimento e conversão para volume.\n\n**O que facilita:** a equação já está balanceada.\n\n**O que dificulta:** são cinco etapas, e cada alternativa errada corresponde a parar no meio (B, C, E). O dado de 85 kg de biomassa é um distrator. Pelos dados do INEP, uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H25; impossível (a faixa mais alta da escala de dificuldade).\n\n" + SEM_RES,
        "Monte uma \"trilha\" na lousa com uma caixa por etapa e a unidade embaixo (g → mol → mol → g → g → mL → L). Os alunos preenchem em duplas, e cada dupla confere com outra antes de ver o resultado.",
        "O Brasil é um dos maiores produtores de etanol do mundo, quase todo de cana-de-açúcar. O etanol de milho, que usa amido no lugar da sacarose, cresce rapidamente no Centro-Oeste.",
        recp("fermentacao", "etanol_br")),
    "117": mc(
        "Uma usina a carvão emite **SO₂**. Uma nuvem com **1 000 toneladas de água** absorveu todo o SO₂, que virou **H₂SO₄** totalmente ionizado:\n- 2 SO₂ + O₂ → 2 SO₃\n- SO₃ + H₂O → H₂SO₄\n- H₂SO₄ → **2 H⁺** + SO₄²⁻\n\nA chuva teve **pH 4,0**. Massas molares: H = 1, S = 32, O = 16.\n\nA pergunta: quanto SO₂ a usina emitiu?",
        "**1. Concentração de H⁺:** pH 4 → [H⁺] = **10⁻⁴ mol/L**.\n\n**2. Volume de água:** 1 000 t = 10⁶ kg → **10⁶ L**.\n\n**3. Mols de H⁺:** 10⁻⁴ × 10⁶ = **100 mol**.\n\n**4. Mols de H₂SO₄:** cada H₂SO₄ libera **2 H⁺** → 100 / 2 = **50 mol**.\n\n**5. SO₂:** pelas equações, 1 SO₂ → 1 SO₃ → 1 H₂SO₄ → **50 mol de SO₂**. Massa: 50 × 64 g/mol = **3 200 g = 3,2 kg**.\n\nResposta **B**.",
        {"A": "1,6 kg é a metade do valor certo: dividiu-se por 2 uma vez a mais.",
         "C": "4,0 kg não corresponde à proporção das equações com os dados dados.",
         "D": "4,9 kg é próximo da massa de **H₂SO₄** (50 × 98 g = 4,9 kg), não de SO₂.",
         "E": "6,4 kg esquece que cada H₂SO₄ libera **dois** H⁺ (usa 100 mol de SO₂)."},
        "Nos problemas de pH com ácido sulfúrico, lembre o **\"2\"**: H₂SO₄ → **2 H⁺**. E confira se a pergunta é sobre o ácido ou sobre o gás de origem.",
        [rec("chuva_acida", "correta"), rec("so2", "dica"), rec("ph", "analise")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Do pH da chuva à massa de SO₂ emitida"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "Chuva ácida por óxidos de enxofre de termelétricas"),
         cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "pH = 4 → [H⁺] = 10⁻⁴ mol/L")],
        "**Objetivo:** ligar o pH de uma chuva ácida à massa do poluente emitido, passando por várias equações.\n\n**O que facilita:** os números dão potências de 10 exatas.\n\n**O que dificulta:** cinco etapas, a proporção 1 H₂SO₄ : 2 H⁺ (que leva a E) e a confusão entre massa de ácido e de SO₂ (D). Pelos dados do INEP, uma das questões mais difíceis da prova.\n\n**Observação:** o enunciado traz \"densidade da água: 1 g/mol\"; a unidade correta seria g/mL (ou kg/L). O erro de digitação não muda a resolução.\n\n**Dados do INEP:** H25; impossível (a faixa mais alta da escala de dificuldade).\n\n" + SEM_RES,
        "Use o pH de amostras reais (água da torneira, água com gás, vinagre diluído) medido com fita indicadora e discuta o que significa uma chuva com pH 4: cem vezes mais H⁺ que uma água com pH 6.",
        "Termelétricas a carvão concentram-se no Sul do Brasil. Filtros dessulfurizadores e carvão com menos enxofre reduzem as emissões de SO₂; a chuva ácida danifica plantações, florestas e monumentos.",
        recp("chuva_acida", "so2", "poluicao_atm")),
    "118": mc(
        "A charge mostra um cano despejando **esgoto doméstico** (uma mancha escura) num rio, e peixes assustados fugindo da mancha.\n\nA pergunta: com o tempo, por que esse despejo mata peixes e outros seres aquáticos?",
        "O esgoto doméstico tem muita **matéria orgânica**. Bactérias **aeróbicas** decompõem essa matéria e, para isso, **consomem o oxigênio dissolvido** na água. Quanto mais esgoto, mais bactérias e mais consumo de O₂. O oxigênio cai a ponto de **peixes morrerem asfixiados**. Resposta **B**.",
        {"A": "O esgoto **aumenta** a quantidade de nutrientes na água (como fósforo e nitrogênio). É o contrário.",
         "C": "O esgoto **acrescenta** matéria orgânica ao rio; ela não diminui.",
         "D": "Mais \"alimento\" (matéria orgânica) alimenta as **bactérias**, não os peixes, e é justamente isso que consome o oxigênio.",
         "E": "O volume de esgoto é pequeno perto do rio; aumento de volume de água não mata peixes."},
        "Esgoto no rio → **muita matéria orgânica** → **bactérias se multiplicam** → **oxigênio acaba** → peixes morrem. Guarde essa sequência; ela cai muito.",
        [rec("dbo", "correta"), rec("eutrofizacao", "A"), rec("trat_esgoto", "dica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Esgoto doméstico e queda do oxigênio dissolvido"),
         cl(BIO, "Ecologia e ciências ambientais", "Noções de saneamento básico", "Tratamento de esgoto e qualidade dos rios")],
        "**Objetivo:** explicar a mortalidade de peixes causada pelo despejo de esgoto.\n\n**O que facilita:** tema muito conhecido e charge clara.\n\n**O que dificulta:** D pode atrair quem pensa que \"mais matéria orgânica = mais comida para os peixes\". Foi a questão mais fácil deste trecho da prova.\n\n**Dados do INEP:** H12; facílima.\n\n" + SEM_RES,
        "Mostre dados de oxigênio dissolvido e de DBO de um rio da sua cidade (agências estaduais de ambiente publicam esses boletins) e compare trechos antes e depois de uma área urbana.",
        "Segundo o Marco Legal do Saneamento (2020), o Brasil tem como meta universalizar a coleta e o tratamento de esgoto até 2033; ainda hoje boa parte do esgoto do país é lançada sem tratamento em rios e no mar.",
        recp("dbo", "trat_esgoto", "eutrofizacao")),
    "119": mc(
        "A visão depende de uma molécula chamada **retinal**, ligada à proteína opsina. O esquema mostra o que a **luz** faz com ela: a cadeia, que estava **dobrada** num ponto (forma **cis**), fica **estendida** (forma **trans**). A fórmula molecular não muda; muda só a posição dos grupos em torno de uma **ligação dupla**.\n\nA pergunta: que tipo de isomeria é essa?",
        "Ligações duplas C=C **não giram**. Por isso, os grupos presos a cada carbono da dupla podem ficar **do mesmo lado** (cis) ou **em lados opostos** (trans). Esses dois arranjos são isômeros **geométricos** (cis-trans). No olho, a luz converte o 11-cis-retinal em todo-trans-retinal; essa mudança de forma altera a proteína e gera o sinal nervoso. Resposta **D**.",
        {"A": "Isomeria **óptica** exige um carbono quiral (com quatro grupos diferentes) e envolve desvio da luz polarizada. Não é a mudança mostrada.",
         "B": "Isomeria **de cadeia** muda o esqueleto (cadeia reta × ramificada). O esqueleto do retinal continua o mesmo.",
         "C": "Isomeria **de posição** muda o lugar de um grupo ou de uma dupla na cadeia. Aqui a dupla continua no mesmo lugar; muda só o arranjo em volta dela.",
         "E": "Isomeria **de compensação** (metameria) troca a posição de um heteroátomo na cadeia (por exemplo, num éter). Não é o caso."},
        "Mesma molécula, mesma dupla, grupos **\"do mesmo lado\" × \"em lados opostos\"** = isomeria **geométrica (cis-trans)**.",
        [rec("retinilideno", "correta"), rec("fotoquimica", "dica")],
        [cl(QUI, "Compostos de Carbono", "Características gerais dos compostos orgânicos", "Isomeria geométrica cis-trans do retinal"),
         cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Química da visão: fotoisomerização na retina")],
        "**Objetivo:** reconhecer isomeria geométrica numa estrutura real e grande.\n\n**O que facilita:** o tema cis-trans é clássico.\n\n**O que dificulta:** a estrutura é longa, e é preciso achar a única dupla que mudou de arranjo; quem não encontra tende a chutar óptica (A). Pelos dados do INEP, uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H22; dificílima.\n\n" + SEM_RES,
        "Use modelos moleculares (ou bolinhas de isopor e palitos) para montar o but-2-eno cis e trans. Mostre que não é possível passar de um para o outro sem \"quebrar\" a dupla. Depois, relacione com a energia da luz que faz isso no olho.",
        "A vitamina A é a fonte do retinal. A falta dela causa cegueira noturna e ainda é um problema de saúde pública em regiões pobres do mundo; no Brasil, há suplementação de vitamina A para crianças em áreas de risco.",
        recp("retinilideno", "fotoquimica")),
    "120": mc(
        "As verminoses intestinais refletem as condições de vida de uma comunidade. Em regiões de **criação de gado**, uma parasitose comum é a **teníase**, causada pela *Taenia saginata* (a tênia do boi).\n\nA pergunta: que ação é eficiente para diminuir essa verminose?",
        "Entenda o ciclo:\n1. A pessoa com teníase elimina **ovos da tênia nas fezes**.\n2. Sem esgoto adequado, essas fezes contaminam o **pasto e a água** do gado.\n3. O boi come os ovos, e formam-se **cisticercos** na carne dele.\n4. A pessoa come carne crua ou malpassada com cisticercos e desenvolve a tênia no intestino.\n\nCom **saneamento básico**, as fezes humanas não chegam ao pasto, e o ciclo é interrompido. Resposta **D**.",
        {"A": "Não existe vacinação de rotina do gado contra a tênia; a forma usual de quebrar o ciclo é impedir que o boi tenha contato com fezes humanas.",
         "B": "A teníase não tem **vetor** (inseto transmissor). A transmissão é pela carne contaminada.",
         "C": "Clorar a água ajuda contra muitas doenças, mas a pessoa pega teníase **comendo carne** com cisticercos, não bebendo água.",
         "E": "Contato com solo contaminado é a via de entrada de vermes como o ancilóstomo (amarelão), cuja larva atravessa a pele. Não é o caso da tênia."},
        "Para cortar uma verminose, identifique **onde o ciclo passa pelo ambiente**. Na teníase, são as **fezes humanas no pasto**: saneamento resolve. Cozinhar bem a carne também.",
        [rec("teniase", "correta"), rec("cisticercose", "dica")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Teníase (Taenia saginata): ciclo e prevenção por saneamento"),
         cl(BIO, "Ecologia e ciências ambientais", "Noções de saneamento básico", "Saneamento interrompe ciclos de verminoses")],
        "**Objetivo:** propor uma medida de prevenção com base no ciclo de vida do parasita.\n\n**O que facilita:** saneamento básico é a resposta \"clássica\" para verminoses.\n\n**O que dificulta:** é preciso conhecer o ciclo da tênia; B e E são medidas certas para **outras** doenças (dengue, amarelão) e confundem.\n\n**Dados do INEP:** H30; dificílima.\n\n" + SEM_RES,
        "Monte com os alunos um quadro das verminoses mais cobradas (teníase, cisticercose, ascaridíase, ancilostomíase, esquistossomose): como se pega, qual o ciclo e qual a prevenção mais eficiente. Destaque a diferença entre teníase (come carne com cisticerco) e cisticercose (ingere ovo).",
        "A inspeção sanitária em frigoríficos descarta carcaças com cisticercos, mas o abate clandestino ainda é comum em várias regiões. Comprar carne com selo de inspeção e cozinhá-la bem são medidas individuais de prevenção.",
        recp("teniase", "cisticercose", "esquistossomose")),
}

salvar(PROVA, F)

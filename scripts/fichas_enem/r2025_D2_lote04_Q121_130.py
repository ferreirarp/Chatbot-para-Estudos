#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2025/enem-dia-2-16-11-2025-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2025"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2025/segundo-dia/{s}/"
APR = "https://aprovatotal.com.br/?p={p}"
W = "https://pt.wikipedia.org/wiki/"

for n in (123, 125, 128, 129):
    novo(f"pol{n}", f"Resolução da questão {n} (caderno azul, Poliedro)", POL.format(n=n), "comentario")
D = {
    121: "dentre-opcoes-apresentadas-o-tratamento-correto-para-minimizar-esse-problema-e-usar",
    123: "na-fotossintese-oxigenica-qual-composto-desempenha-funcao-analoga-h2s",
    124: "os-valores-das-diferencas-de-potencial-padrao-das-reacoes-que-representam-o-escurecimento",
    125: "massa-em-grama-de-bicarbonato-de-amonio-que-ela-deve-utilizar-e-mais-proxima-de",
    127: "o-grafico-que-representa-situacao-descrita-e",
    129: "o-acido-usnico-mostrou-se-mais-indicado-para-o-controle-da",
}
for n, s in D.items():
    novo(f"des{n}", f"Questão {n} comentada (Descomplica)", DES.format(s=s), "comentario")
A = {121: 61125, 122: 61369, 124: 61294, 125: 61295, 126: 61372, 127: 61296, 128: 61373, 130: 61292}
for n, p in A.items():
    novo(f"apr{n}", f"Questão {n} resolvida, com correspondência entre cadernos (Aprova Total)", APR.format(p=p), "comentario")
novo("cnn_anuladas", "Saiba quais são as três questões anuladas no Enem 2025 (CNN Brasil)", "https://www.cnnbrasil.com.br/educacao/saiba-quais-sao-as-tres-questoes-anuladas-no-enem-2025/", "artigo")
novo("opovo_anuladas", "Veja quais questões foram anuladas no Enem 2025 (O Povo)", "https://www.opovo.com.br/noticias/fortaleza/2025/11/19/veja-quais-questoes-foram-anuladas-no-enem-2025-e-impacto-na-nota.html", "artigo")
novo("assaad129q", "Questão de cinética química resolvida (Plataforma Assaad; nº 129 no caderno amarelo)", "https://plataformaassaad.com.br/questao-129-caderno-amarelo-enem-2025-dia-2/", "comentario")
novo("assaad124", "Questão da prata escurecida resolvida (Plataforma Assaad; nº 126 no caderno amarelo)", "https://plataformaassaad.com.br/questao-126-caderno-amarelo-enem-2025-dia-2/", "comentario")
novo("tm_galileu", "Composição de movimentos: princípio de Galileu (Toda Matéria)", "https://www.todamateria.com.br/composicao-de-movimentos-principio-de-galileu-formulas-e-exercicios/", "artigo")
novo("amina", "Amina", W + "Grupo_amino", "wikipedia")
novo("salificacao", "Salificação (reação de neutralização)", W + "Salifica%C3%A7%C3%A3o", "wikipedia")
novo("fogao_inducao", "Fogão por indução", W + "Fog%C3%A3o_por_indu%C3%A7%C3%A3o", "wikipedia")
novo("foucault", "Corrente de Foucault", W + "Corrente_de_Foucault", "wikipedia")
novo("fotossintese", "Fotossíntese", W + "Fotoss%C3%ADntese", "wikipedia")
novo("fotossintese_anox", "Fotossíntese anoxigênica", W + "Fotoss%C3%ADntese_anoxig%C3%AAnica", "wikipedia")
novo("bact_purpura", "Bactéria púrpura sulfurosa", W + "Bact%C3%A9ria_p%C3%BArpura_sulfurosa", "wikipedia")
novo("potencial_padrao", "Potencial padrão de eletrodo", W + "Potencial_padr%C3%A3o_de_eletrodo", "wikipedia")
novo("sulfeto_prata", "Sulfeto de prata", W + "Sulfeto_de_prata", "wikipedia")
novo("gas_ideal", "Gás ideal", W + "G%C3%A1s_ideal", "wikipedia")
novo("energia_ativacao", "Energia de ativação", W + "Energia_de_ativa%C3%A7%C3%A3o", "wikipedia")
novo("catalise_enz", "Catálise enzimática", W + "Cat%C3%A1lise_enzim%C3%A1tica", "wikipedia")
novo("termorresistencia", "Termorresistência (sensores de platina, Pt100)", W + "Termorresist%C3%AAncia", "wikipedia")
novo("circuito_serie", "Circuito em série", W + "Liga%C3%A7%C3%A3o_s%C3%A9rie", "wikipedia")
novo("divisor_tensao", "Divisor de tensão", W + "Divisor_de_tens%C3%A3o", "wikipedia")

ANUL = ("**Questão anulada.** O INEP anulou este item. Segundo reportagens da CNN Brasil e do jornal O Povo, as questões anuladas "
        "no caderno azul do 2º dia foram a 123, a 132 e a 174; a imprensa relacionou as anulações a semelhanças com itens "
        "divulgados antes da prova, e o INEP não detalhou o motivo de cada item. Questão anulada não conta na nota de ninguém. "
        "Ainda assim, o conteúdo é bom para estudo.")

F = {
    "121": mc(
        "Um caminhão derramou **dimetilamina** numa rodovia, de madrugada, num dia frio. A substância é **muito tóxica** e ferve a **7 °C**: quando o dia esquentar, ela vai **evaporar** e contaminar o ar. O químico pensa em usar água, vinagre, óleo de soja, sal de cozinha ou bicarbonato de sódio.\n\nA pergunta: qual é o tratamento correto?",
        "A dimetilamina, (CH₃)₂NH, é uma **amina**: tem caráter **básico**, como a amônia. O jeito de \"segurá-la\" é **neutralizá-la com um ácido**, formando um **sal**. Sais são sólidos iônicos e **não evaporam** a temperatura ambiente. Das opções, o único ácido é o **vinagre** (ácido acético):\n\n(CH₃)₂NH + CH₃COOH → acetato de dimetilamônio (sal)\n\nResposta **B**.",
        {"A": "A água dilui, mas não transforma a dimetilamina em algo não volátil; e ainda espalharia o produto para o solo e os rios.",
         "C": "Óleo não reage com aminas; no máximo cobriria parte do líquido, sem eliminar a toxidez nem impedir a evaporação.",
         "D": "Sal de cozinha (NaCl) é neutro; não reage com a amina.",
         "E": "Bicarbonato de sódio é levemente **básico**. Base com base não se neutraliza."},
        "Para \"prender\" uma substância volátil e tóxica, transforme-a em **sal**: base se neutraliza com **ácido**, ácido com **base**. Aminas = bases.",
        [rec("amina", "correta"), rec("salificacao", "dica"), rec("des121", "analise", "Descomplica"), rec("apr121", "E", "Aprova Total")],
        [cl(QUI, "Água", "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Neutralização de amina com ácido acético"),
         cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos nitrogenados", "Caráter básico das aminas"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Contenção de derramamento de produto químico volátil")],
        "**Objetivo:** reconhecer o caráter básico das aminas e escolher um tratamento que forme um sal não volátil.\n\n**O que facilita:** as opções são substâncias do dia a dia, com caráter ácido-base conhecido.\n\n**O que dificulta:** o texto **não diz** que a dimetilamina é uma base; o aluno precisa saber isso. A água (diluição) e o bicarbonato (\"neutralizador\" famoso) atraem quem não identifica a função. Foi uma das mais difíceis da prova.\n\n**Dados do INEP:** habilidade H7; dificílima.",
        "Faça a pergunta inversa: e se o derramamento fosse de ácido? (Resposta: bicarbonato.) Depois classifique com a turma vinagre, bicarbonato, sal, sabão, limão e amônia de limpeza como ácido, base ou neutro, usando indicador de repolho roxo.",
        "Acidentes com cargas perigosas em rodovias são atendidos por equipes de emergência ambiental que seguem fichas de segurança de cada produto. O cheiro de peixe estragado, aliás, vem de aminas parecidas com a dimetilamina; por isso se usa limão (ácido) no preparo de peixes.",
        recp("amina", "salificacao"),
        (DES.format(s=D[121]), APR.format(p=61125))),
    "122": mc(
        "O **fogão de indução** tem uma **bobina** embaixo do vidro, que produz um **campo magnético variável**. Só a panela que está sobre a zona de cozimento esquenta; o vidro em si não é a fonte de calor.\n\nA pergunta: para que serve o campo magnético variável?",
        "Pela **lei de Faraday**, um campo magnético **variável** atravessando um condutor **induz corrente elétrica** nele. O fundo metálico da panela é esse condutor: surgem nele correntes circulares (**correntes de Foucault**). Como o metal tem resistência, essas correntes **dissipam energia em forma de calor** (**efeito Joule**). Quem esquenta é a própria panela. Resposta **D**.",
        {"A": "Imantar a panela não a aqueceria; um ímã de geladeira não esquenta a porta. O aquecimento vem da **corrente** induzida.",
         "B": "O campo não \"empurra\" átomos de ferro de um lugar para outro; ele induz corrente nos elétrons do metal.",
         "C": "O fogão não aquece por radiação que atravessa o vidro (como um forno elétrico comum). O vidro fica morno só porque recebe calor da panela.",
         "E": "Não há aquecimento do ar por convecção; esse seria o mecanismo de um fogão a gás ou de resistência, justamente o que o texto contrapõe."},
        "Campo magnético **variável** → corrente **induzida** (Faraday) → **calor** (Joule). Guarde essa sequência: ela explica fogão de indução, transformador e freio magnético.",
        [rec("fogao_inducao", "correta"), rec("foucault", "dica"), rec("apr122", "analise", "Aprova Total")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Campo magnético", "Indução eletromagnética: campo variável induz corrente na panela"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Efeito Joule", "Correntes de Foucault aquecem o fundo da panela")],
        "**Objetivo:** explicar o funcionamento do fogão de indução pela indução eletromagnética e pelo efeito Joule.\n\n**O que facilita:** a alternativa correta usa os dois conceitos esperados (\"induzir\" e \"efeito Joule\").\n\n**O que dificulta:** a palavra \"indução\" aparece também na alternativa A (imantação por indução), que atrai quem decorou o termo sem o significado.\n\n**Dados do INEP:** H23; difícil.",
        "Mostre o anel de Thomson ou, mais simples, um ímã caindo dentro de um tubo de cobre (ele cai devagar por causa das correntes induzidas). Depois explique por que panelas de alumínio comuns não funcionam em muitos fogões de indução.",
        "Fogões de indução são mais eficientes que os a gás porque o calor é gerado na própria panela. Com a busca por cozinhas sem combustíveis fósseis, eles são incentivados em vários países.",
        recp("fogao_inducao", "foucault"),
        (APR.format(p=61369),)),
    "123": mc(
        "Plantas e algas fazem **fotossíntese oxigênica** (liberam O₂). Algumas bactérias, sem cloroplasto, usam **bacterioclorofila** e fazem **fotossíntese anoxigênica** (não liberam O₂): produzem matéria orgânica com **CO₂** e **H₂S** (gás sulfídrico).\n\nA pergunta: na fotossíntese oxigênica, qual composto tem papel equivalente ao do H₂S?",
        ANUL + "\n\n**Raciocínio esperado:** na fotossíntese, é preciso uma substância que **doe elétrons e hidrogênios** para reduzir o CO₂ a matéria orgânica. Nas bactérias sulfurosas, esse doador é o **H₂S**, e sobra enxofre. Nas plantas, o doador é a **água**: ela é quebrada pela luz (fotólise) e sobra **oxigênio**, que é liberado. Por isso uma se chama oxigênica e a outra, anoxigênica. Sites de resolução indicaram a alternativa **E (água)**.",
        {"A": "O ATP fornece **energia** para a síntese de açúcares; não é o doador de elétrons e hidrogênios.",
         "B": "O NADPH **recebe** os elétrons vindos da água e os leva até o CO₂; é um transportador, não a fonte original.",
         "C": "O oxigênio é o **resíduo** da quebra da água, comparável ao enxofre que sobra do H₂S, e não ao H₂S.",
         "D": "A clorofila **capta a luz**; seu papel corresponde ao da bacterioclorofila, não ao do H₂S.",
         "E": "Esta é a resposta esperada: a água é o doador de elétrons da fotossíntese oxigênica, como o H₂S na anoxigênica."},
        "Compare as equações: CO₂ + **H₂O** → matéria orgânica + **O₂**; CO₂ + **H₂S** → matéria orgânica + **S**. O que está na mesma posição tem a mesma função.",
        [rec("fotossintese_anox", "correta"), rec("fotossintese", "dica"), rec("bact_purpura", "C"), rec("des123", "analise", "Descomplica"), rec("cnn_anuladas", "enunciado", "CNN Brasil")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Doador de elétrons: água (oxigênica) × H₂S (anoxigênica)"),
         cl(BIO, "Identidade dos seres vivos", "Autótrofos e heterótrofos", "Bactérias fotossintetizantes sulfurosas")],
        ANUL + "\n\n**Objetivo do item:** reconhecer a água como doadora de elétrons na fotossíntese oxigênica, por analogia com o H₂S.\n\n**O que dificultaria:** NADPH e ATP aparecem no próprio texto e atraem quem não distingue fonte de elétrons de transportador.\n\n**Dados do INEP:** habilidade H9 informada; sem nível de dificuldade (item anulado).",
        "Use a questão mesmo anulada: escreva lado a lado as duas equações gerais e peça que os alunos pintem com a mesma cor o que tem a mesma função. Ligue ao experimento histórico de van Niel, que usou essa comparação para propor que o O₂ das plantas vem da água.",
        "A fotossíntese anoxigênica é anterior à oxigênica na história da Terra; o oxigênio da atmosfera só se acumulou depois que organismos passaram a quebrar a água. Bactérias sulfurosas ainda vivem em lagos, fontes termais e sedimentos sem oxigênio.",
        recp("fotossintese", "fotossintese_anox", "bact_purpura"),
        (POL.format(n=123), DES.format(s=D[123]), "https://www.cnnbrasil.com.br/educacao/saiba-quais-sao-as-tres-questoes-anuladas-no-enem-2025/", "https://www.opovo.com.br/noticias/fortaleza/2025/11/19/veja-quais-questoes-foram-anuladas-no-enem-2025-e-impacto-na-nota.html")),
    "124": mc(
        "A prata **escurece** porque forma uma camada de **sulfeto de prata (Ag₂S)**. Para limpar, coloca-se o objeto numa vasilha forrada com **papel alumínio** e solução de sal: em minutos a prata volta a brilhar. São dados três potenciais-padrão de redução:\n- Ag₂S + 2 e⁻ → 2 Ag + S²⁻   **−0,69 V**\n- O₂ + 4 H⁺ + 4 e⁻ → 2 H₂O   **+1,23 V**\n- Al³⁺ + 3 e⁻ → Al   **−1,68 V**\n\nA pergunta: qual a diferença de potencial (ΔE°) do escurecimento e do clareamento?",
        "Use ΔE° = E°(quem **reduz**) − E°(quem **oxida**).\n\n**Escurecimento:** a prata **oxida** (vira Ag₂S) e o **oxigênio do ar reduz**. ΔE° = +1,23 − (−0,69) = **+1,92 V**.\n\n**Clareamento:** o **alumínio oxida** e o **Ag₂S reduz** de volta a prata. ΔE° = −0,69 − (−1,68) = **+0,99 V**.\n\nOs dois valores são positivos: as duas reações são espontâneas. Resposta **B**.",
        {"A": "+0,54 V e +2,37 V vêm de errar os sinais: 1,23 + (−0,69) = 0,54 e 0,69 + 1,68 = 2,37. O certo é E°(redução) − E°(oxidação).",
         "C": "−0,15 V e +5,43 V aparecem quando se **multiplica** os potenciais pelos coeficientes (1,23 − 2 × 0,69; 3 × 0,69 + 2 × 1,68) e se erra o sinal. Potencial não depende da quantidade.",
         "D": "+2,61 V e +1,29 V também vêm de multiplicar potenciais pelos coeficientes: 1,23 + 2 × 0,69 = 2,61 e 3 × (−0,69) − 2 × (−1,68) = 1,29.",
         "E": "Um ΔE° negativo indicaria reação **não espontânea**, mas a prata escurece e clareia sozinha."},
        "ΔE° = E°(redução) − E°(oxidação), sempre com os valores **tabelados**, sem multiplicar pelos coeficientes. Reação espontânea → ΔE° positivo.",
        [rec("potencial_padrao", "correta"), rec("sulfeto_prata", "dica"), rec("des124", "analise", "Descomplica"), rec("apr124", "D", "Aprova Total"), rec("assaad124", "C", "Plataforma Assaad")],
        [cl(QUI, "Transformações Químicas e Energia", "Potenciais padrão de redução", "ΔE° do escurecimento (Ag + O₂) e da limpeza com alumínio"),
         cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Alumínio como redutor do sulfeto de prata")],
        "**Objetivo:** identificar oxidante e redutor em duas situações e calcular ΔE°.\n\n**O que facilita:** os três potenciais estão dados.\n\n**O que dificulta:** montar as duas reações sozinho (o texto não as escreve) e resistir à tentação de multiplicar os potenciais pelos coeficientes; C e D foram construídas com esse erro. Foi uma das mais difíceis da prova.\n\n**Dados do INEP:** H24; dificílima.",
        "Faça a limpeza em sala: vasilha com papel alumínio, água quente com sal e uma colher de prata escurecida. Peça que os alunos expliquem, com as semirreações, quem perde e quem ganha elétrons. O cheiro de ovo podre que às vezes aparece é do H₂S formado.",
        "Esse método é vendido como \"truque caseiro\" de limpeza. Ele é melhor que pastas abrasivas porque devolve a prata ao objeto em vez de raspá-la. O artigo citado no enunciado é da revista Química Nova na Escola, que publica experimentos para sala de aula.",
        recp("potencial_padrao", "sulfeto_prata"),
        (DES.format(s=D[124]), APR.format(p=61294), "https://plataformaassaad.com.br/questao-126-caderno-amarelo-enem-2025-dia-2/")),
    "125": mc(
        "Uma chefe de cozinha precisa de **4,00 L de gás** a **453 K** (180 °C) e **1,00 atm** para o bolo crescer. Ela usa **bicarbonato de amônio**, que se decompõe com o calor:\n\nNH₄HCO₃ (s) → NH₃ (g) + CO₂ (g) + H₂O (g)\n\nO rendimento é de **80%**. Dados: massa molar 79 g/mol; R = 0,082 atm·L/(mol·K).\n\nA pergunta: que massa de bicarbonato de amônio ela deve usar?",
        "**1. Mols de gás necessários** (PV = nRT):\nn = (1,00 × 4,00) ÷ (0,082 × 453) ≈ 4,00 ÷ 37,1 ≈ **0,108 mol de gás**.\n\n**2. Mols de NH₄HCO₃:** cada mol do sal gera **3 mols de gás** (NH₃ + CO₂ + H₂O): 0,108 ÷ 3 ≈ **0,036 mol** (se o rendimento fosse 100%).\n\n**3. Corrigindo o rendimento:** só 80% reage, então é preciso mais: 0,036 ÷ 0,80 ≈ **0,045 mol**.\n\n**4. Massa:** 0,045 × 79 ≈ **3,5 g**. Resposta **B**.",
        {"A": "Cerca de 2,3 g sai de multiplicar por 0,80 em vez de dividir: o rendimento menor exige **mais** reagente, não menos.",
         "C": "Valor maior que o necessário; aparece quando se erra a proporção de gás por mol de sal. Lembre que a 180 °C a água também é gás: são **três** mols de gás por mol de sal.",
         "D": "Cerca de 6,8 g aparece quando se considera **um** só gás por mol de sal e se multiplica por 0,80 em vez de dividir.",
         "E": "Cerca de 8,9 g aparece quando se usa a temperatura em **°C** (180) em vez de kelvin (453) na equação dos gases."},
        "Em problemas com rendimento: rendimento **menor que 100%** → você precisa de **mais** reagente. Divida pela porcentagem, não multiplique.",
        [rec("gas_ideal", "correta"), rec("des125", "analise", "Descomplica"), rec("apr125", "A", "Aprova Total"), rec("pol125", "dica", "Poliedro")],
        [cl(QUI, "Transformações Químicas", "Sistemas Gasosos: Lei dos gases", "PV = nRT para mistura de gases no cozimento"),
         cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Estequiometria com rendimento de 80%")],
        "**Objetivo:** combinar equação dos gases, proporção estequiométrica e rendimento.\n\n**O que facilita:** todos os dados estão no enunciado.\n\n**O que dificulta:** são três etapas encadeadas, e cada uma tem uma armadilha: contar os três gases (incluindo a água, que está em vapor a 180 °C) e corrigir o rendimento no sentido certo.\n\n**Dados do INEP:** H25; o cartão do INEP não traz nível de dificuldade para este item.",
        "Monte o cálculo em \"blocos\" na lousa: volume → mols de gás → mols de sal → corrige rendimento → massa. Depois compare fermento químico (bicarbonato) e biológico (levedura): os dois produzem CO₂, mas por caminhos diferentes.",
        "O bicarbonato de amônio (o \"sal amoníaco\" de receitas antigas) ainda é usado em biscoitos secos e finos. Em bolos fofos ele é evitado porque a amônia pode deixar cheiro quando a massa não seca bem.",
        recp("gas_ideal"),
        (DES.format(s=D[125]), APR.format(p=61295), POL.format(n=125))),
    "126": mc(
        "Pelo **princípio da independência dos movimentos** (Galileu), cada componente perpendicular de um movimento pode ser analisada separadamente.\n\nUm avião deve chegar, em **6 minutos**, a um ponto **20 km a Leste, 20 km a Norte e 1 km acima** da decolagem. Mas começa a soprar um **vento** de **30 km/h para Leste, 20 km/h para Sul e 1 km/h para baixo**.\n\nA pergunta: que velocidade (em relação ao ar) o piloto deve ter em cada direção?",
        "**1. Velocidade necessária em relação ao solo** (6 min = 0,1 h):\n- Leste: 20 ÷ 0,1 = **200 km/h**;\n- Norte: 20 ÷ 0,1 = **200 km/h**;\n- para cima: 1 ÷ 0,1 = **10 km/h**.\n\n**2. Velocidade em relação ao ar** = velocidade em relação ao solo − velocidade do vento:\n- Leste: 200 − 30 = **170 km/h** (o vento ajuda);\n- Norte: 200 − (−20) = **220 km/h** (o vento atrapalha, empurra para o Sul);\n- vertical: 10 − (−1) = **11 km/h para cima** (o vento empurra para baixo).\n\nResposta **D**.",
        {"A": "Soma o vento em vez de descontá-lo e ainda erra os sentidos (Sul e para baixo levariam o avião para o lado errado).",
         "B": "230 km/h para Leste soma o vento a favor, quando ele deveria ser descontado; 180 para Norte desconta o vento contrário, quando ele deveria ser compensado.",
         "C": "Ignora o vento (200, 200, 10) e ainda troca Leste por Oeste.",
         "E": "Acerta Leste e vertical, mas no Norte desconta o vento como se ele ajudasse. Vento para o Sul **atrapalha** quem vai para o Norte."},
        "Velocidade do piloto (em relação ao ar) = **o que precisa** − **o que o vento já dá**. Vento a favor: o piloto faz menos; vento contra: faz mais.",
        [rec("tm_galileu", "correta"), rec("apr126", "analise", "Aprova Total")],
        [cl(FIS, "Conhecimentos básicos e fundamentais", "Operações básicas com vetores", "Composição de velocidades em três direções (avião e vento)"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Descrições do movimento e sua interpretação: quantificação do movimento e sua descrição matemática e gráfica", "Princípio da independência dos movimentos de Galileu")],
        "**Objetivo:** usar a composição de velocidades, componente por componente.\n\n**O que facilita:** as direções são perpendiculares e os números são redondos.\n\n**O que dificulta:** o sinal do vento em cada eixo (a favor no Leste, contra no Norte e na vertical) e a conversão de 6 minutos para 0,1 hora. A alternativa E, que erra só um sinal, é muito tentadora.\n\n**Dados do INEP:** H20; difícil.",
        "Analogia da esteira rolante no aeroporto: andando no sentido da esteira, você precisa caminhar menos; contra a esteira, mais. Depois peça que os alunos resolvam o problema eixo por eixo numa tabela com colunas \"precisa\", \"vento\" e \"piloto\".",
        "Pilotos e sistemas de navegação calculam o tempo todo a correção de rumo por causa do vento. Em voos longos, aproveitar correntes de jato a favor economiza combustível e encurta viagens.",
        recp("tm_galileu"),
        (APR.format(p=61372), "https://www.todamateria.com.br/composicao-de-movimentos-principio-de-galileu-formulas-e-exercicios/")),
    "127": mc(
        "Uma reação **A → B** é feita **com** e **sem** uma **enzima**, nas mesmas condições. No gráfico de energia ao longo da reação, a linha **contínua** é sem enzima e a **pontilhada** é com enzima.\n\nA pergunta: qual gráfico representa isso?",
        "Enzimas são **catalisadores**: aceleram a reação **diminuindo a energia de ativação** (a \"montanha\" que precisa ser vencida). Elas **não mudam** a energia dos reagentes (A) nem a dos produtos (B), então o ΔH da reação é o mesmo.\n\nNo gráfico certo, as duas linhas começam no mesmo A, terminam no mesmo B, e a pontilhada tem um **pico mais baixo**. É o gráfico da alternativa **C**.",
        {"A": "Mostra a enzima elevando a energia do **reagente** e mantendo o pico. A enzima não altera a energia de A.",
         "B": "Mostra a enzima mudando a energia do **produto** (e, portanto, o ΔH). Catalisador não muda o ΔH.",
         "D": "Mostra o pico **mais alto** com enzima: seria uma reação mais lenta, o contrário do papel da enzima.",
         "E": "Mostra a enzima alterando reagente e produto ao mesmo tempo. A enzima só muda o caminho, não o começo nem o fim."},
        "Catalisador (ou enzima) = **mesmo começo, mesmo fim, montanha mais baixa**.",
        [rec("energia_ativacao", "correta"), rec("catalise_enz", "dica"), rec("des127", "analise", "Descomplica"), rec("assaad129q", "B", "Plataforma Assaad")],
        [cl(QUI, "Dinâmica das Transformações Químicas", "Energia de ativação", "Enzima reduz a energia de ativação sem alterar ΔH"),
         cl(BIO, "Moléculas, células e tecidos", "Aspectos bioquímicos das estruturas celulares", "Enzimas como catalisadores biológicos")],
        "**Objetivo:** representar graficamente o efeito de um catalisador.\n\n**O que facilita:** é um gráfico clássico de livro didático.\n\n**O que dificulta:** as alternativas A, B e E mexem nas energias de A e B, e quem não lembra que o catalisador não altera o ΔH pode escolhê-las.\n\n**Dados do INEP:** H8; difícil.",
        "Use a analogia do túnel na montanha: o túnel (enzima) não muda a altura das cidades de partida e chegada, só o esforço do caminho. Depois coloque água oxigenada sobre batata crua (catalase) e compare com água oxigenada pura.",
        "Enzimas são usadas na indústria de detergentes, sucos, laticínios e biocombustíveis. O texto do enunciado lembra que a cinética química é estudada nos processos de reciclagem, nos quais enzimas ajudam a degradar plásticos como o PET.",
        recp("energia_ativacao", "catalise_enz"),
        (DES.format(s=D[127]), APR.format(p=61296), "https://plataformaassaad.com.br/questao-129-caderno-amarelo-enem-2025-dia-2/")),
    "128": mc(
        "Fios de **platina** são usados como sensores de temperatura: a resistência varia com a temperatura segundo **R(T) = A + B·T** (uma reta). O gráfico mostra as retas de **cinco sensores**.\n\nA pergunta: quais sensores têm **maior sensibilidade**?",
        "Um sensor é mais **sensível** quando a resistência **muda mais** para a mesma variação de temperatura. Na equação, isso é o coeficiente **B**, a **inclinação** da reta. O valor da resistência em si não importa.\n\nLendo o gráfico (de −50 °C a cerca de 320 °C):\n- sensor 2: de ~75 Ω a ~225 Ω → variação de ~150 Ω (a mais inclinada);\n- sensor 5: de ~65 Ω a ~145 Ω → ~80 Ω;\n- sensor 4: de ~90 Ω a ~148 Ω → ~58 Ω;\n- sensor 3: ~20 Ω; sensor 1: quase horizontal.\n\nOs mais sensíveis são **2 e 5**. Resposta **E**.",
        {"A": "O sensor 1 tem a **maior resistência**, mas é quase horizontal: praticamente não reage à temperatura.",
         "B": "Sensores 1 e 3 estão no alto do gráfico, mas são os **menos** inclinados.",
         "C": "O 2 está certo, mas o 3 varia pouco (cerca de 20 Ω em toda a faixa).",
         "D": "O 2 está certo, mas o 4 é menos inclinado que o 5: os dois terminam perto de 145–150 Ω, porém o 5 começa mais baixo."},
        "Sensibilidade = **inclinação** (quanto a grandeza muda por unidade de variação). Não confunda \"valor alto\" com \"variação grande\".",
        [rec("termorresistencia", "correta"), rec("apr128", "analise", "Aprova Total"), rec("pol128", "D", "Poliedro")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Resistência elétrica e resistividade", "Variação da resistência com a temperatura em sensores de platina"),
         cl("Matemática", "Conhecimentos algébricos", "gráficos e funções", "Inclinação da reta como taxa de variação")],
        "**Objetivo:** interpretar a sensibilidade de um sensor como a inclinação do gráfico R × T.\n\n**O que facilita:** o gráfico é limpo, com retas bem separadas.\n\n**O que dificulta:** o sensor 1, no topo do gráfico, atrai quem confunde valor com variação; e comparar 4 e 5 exige ler início e fim das retas.\n\n**Dados do INEP:** H17; dificuldade mediana.",
        "Use o gráfico para revisar função afim: peça que os alunos estimem o coeficiente angular de cada reta e ordenem os sensores. Relacione com outros \"sensores\": termômetro de mercúrio fino é mais sensível que um grosso, pela mesma ideia.",
        "Sensores de platina do tipo Pt100 (100 Ω a 0 °C) são padrão em indústrias, laboratórios e hospitais, pela estabilidade e precisão. A platina foi usada como referência da escala internacional de temperatura, como lembra o texto.",
        recp("termorresistencia"),
        (APR.format(p=61373), POL.format(n=128))),
    "129": mc(
        "O **ácido úsnico**, extraído de liquens, foi testado contra vários organismos:\n- larvas de *Aedes aegypti*: baixa eficiência;\n- bacilo de Koch: média;\n- **moluscos aquáticos (adultos): alta**;\n- larvas de pernilongo: média;\n- vermes platelmintos: ineficiente.\n\nA pergunta: o ácido úsnico é mais indicado para controlar qual doença?",
        "A maior eficiência foi contra **moluscos aquáticos**. Que doença depende de um molusco aquático? A **esquistossomose**: o verme *Schistosoma mansoni* passa parte do ciclo dentro de **caramujos** (do gênero *Biomphalaria*), que liberam as larvas (cercárias) na água. Eliminando o caramujo, quebra-se o ciclo. Resposta **A**.\n\nRepare: o ácido é **ineficiente** contra platelmintos, o próprio verme. A ação é no **hospedeiro intermediário**.",
        {"B": "Febre amarela é transmitida por mosquitos (como o *Aedes*), contra cujas larvas a eficiência foi **baixa**.",
         "C": "Coqueluche é causada por uma bactéria (*Bordetella pertussis*) que não foi testada.",
         "D": "O bacilo de Koch causa tuberculose, mas a eficiência foi só **média**; o enunciado pede o uso **mais** indicado.",
         "E": "A dengue é transmitida pelo *Aedes aegypti*, e o ácido teve **baixa** eficiência contra suas larvas."},
        "Ligue cada organismo do quadro à doença em que ele participa e procure a **maior eficiência**. Caramujo de água doce = esquistossomose.",
        [rec("esquistossomose", "correta"), rec("des129", "analise", "Descomplica"), rec("pol129", "D", "Poliedro")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Controle do caramujo hospedeiro da esquistossomose"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Parasitismo e hospedeiro intermediário")],
        "**Objetivo:** associar organismos-alvo a doenças e escolher a melhor indicação a partir de dados.\n\n**O que facilita:** o quadro é curto e há só uma \"alta eficiência\".\n\n**O que dificulta:** é preciso saber que o caramujo é hospedeiro intermediário da esquistossomose; e a linha \"vermes platelmintos: ineficiente\" pode fazer o aluno descartar a esquistossomose por engano.\n\n**Dados do INEP:** H15; dificuldade mediana.",
        "Monte com a turma o ciclo da esquistossomose (ser humano → ovos nas fezes → água → caramujo → cercárias → pele) e marque os pontos onde dá para interromper: saneamento, controle do caramujo, tratamento dos doentes, evitar contato com água contaminada.",
        "A esquistossomose ainda é endêmica em áreas do Nordeste e de Minas Gerais, ligada à falta de saneamento. Pesquisas brasileiras (como as citadas sobre o ácido úsnico) buscam moluscicidas de origem natural, menos agressivos ao ambiente.",
        recp("esquistossomose"),
        (DES.format(s=D[129]), POL.format(n=129))),
    "130": mc(
        "Um equipamento de resistência **R_C** funciona certo com uma tensão **V**. A única fonte disponível fornece **20% a mais** (1,2 V). Para proteger o aparelho, é preciso associar um **resistor de proteção R_P**.\n\nA pergunta: qual a ligação correta e qual o valor de R_P em relação a R_C?",
        "**1. Série ou paralelo?** Em **paralelo**, o aparelho ficaria ligado direto na fonte e continuaria recebendo 1,2 V. Para \"roubar\" tensão, o resistor tem de estar em **série**.\n\n**2. Quanto vale R_P?** Em série, a corrente é a mesma nos dois, e a tensão se divide **na proporção das resistências**. O resistor precisa ficar com o excesso (0,2 V) e o aparelho com V:\n\nV_P ÷ V_C = R_P ÷ R_C → 0,2 V ÷ V = R_P ÷ R_C → **R_P = 0,2 R_C**.\n\nResposta **E**.",
        {"A": "Em paralelo, o aparelho recebe a tensão inteira da fonte (1,2 V); o resistor não o protege.",
         "B": "Também em paralelo: não reduz a tensão no aparelho, qualquer que seja R_P.",
         "C": "A ligação em série está certa, mas com R_P = 1,2 R_C o aparelho ficaria com 1,2V × 1 ÷ 2,2 ≈ 0,55 V, pouco mais da metade do necessário.",
         "D": "Em série com 2,2 R_C, o aparelho receberia só 1,2V ÷ 3,2 ≈ 0,38 V, muito menos que o necessário."},
        "Resistor para **reduzir tensão** vai em **série**. Em série, a tensão se divide **proporcionalmente às resistências**.",
        [rec("divisor_tensao", "correta"), rec("circuito_serie", "A"), rec("apr130", "analise", "Aprova Total")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Resistor em série como divisor de tensão"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Tensão proporcional à resistência com corrente igual")],
        "**Objetivo:** escolher a associação adequada e dimensionar um resistor para reduzir a tensão em 20%.\n\n**O que facilita:** as alternativas mostram as duas ligações possíveis.\n\n**O que dificulta:** o número 1,2 do enunciado atrai para R_P = 1,2 R_C (B e C); e é preciso perceber que o excesso é 0,2 em relação à tensão do aparelho. Foi uma das mais difíceis da prova.\n\n**Dados do INEP:** H5; dificílima.",
        "Com duas pilhas, um LED e resistores, mostre a diferença entre ligar o resistor em série e em paralelo com o LED. Peça que os alunos expliquem por que carregadores \"genéricos\" com tensão errada podem danificar aparelhos.",
        "Usar o carregador ou a fonte errada é uma das causas comuns de defeito em eletrônicos. Fontes modernas (como as de USB-C) \"conversam\" com o aparelho para combinar a tensão certa antes de alimentá-lo.",
        recp("divisor_tensao", "circuito_serie"),
        (APR.format(p=61292), "https://plataformaassaad.com.br/questao-113-caderno-amarelo-enem-2025-dia-2/")),
}

salvar(PROVA, F)

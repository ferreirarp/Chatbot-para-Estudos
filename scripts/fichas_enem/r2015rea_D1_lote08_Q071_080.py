#!/usr/bin/env python3
"""ENEM 2015, 2ª aplicação, 1º dia (caderno 9): fichas das questões 71 a 80 (Ciências da Natureza)."""
from base import cl, mc, salvar
from r2015rea_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 19/12/2026).
registrar(71, "o-quadro-apresenta-composicao-petroleo-para-separacao-dos-constituintes-com-o-objetivo/", AS + "26033")
registrar(72, "um-gel-vaginal-podera-ser-um-recurso-para-mulheres-na-prevencao-contra-aids-esse-produto-tem/", AS + "26037")
registrar(73, "o-nylon-e-um-polimero-uma-poliamida-obtido-pela-reacao-acido-adipico-com-hexametilenodiamina/", AS + "26039")
registrar(74, "o-vinagre-vem-sendo-usado-desde-antiguidade-como-conservante-de-alimentos-bem-como-agente/", AS + "26043",
          AG + "quimica/solucoes-quimicas/06-enem-ppl-2015-o-vinagre-vem-sendo-usado-desde-a-antiguidade-como-conservante-de-alimentos-bem-como-agente-de.php")
registrar(75, "os-parasitoides-sao-insetos-diminutos-que-tem-habitos-bastante-peculiares-suas-larvas/", AS + "26047")
registrar(76, "figura-representa-uma-embalagem-cartonada-e-sua-constituicao-em-multicamadas-de-acordo-com/", AS + "26049",
          AG + "quimica/propriedades-da-materia/06-enem-ppl-2015-a-figura-representa-uma-embalagem-carbonada-e-sua-constituicao-em-multicamadas-de-acordo-com.php")
registrar(77, "no-manual-de-uma-torneira-eletrica-sao-fornecidas-instrucoes-basicas-de-instalacao-para-que/", AS + "26056",
          AG + "fisica/hidrostatica/07-enem-2015-ppl-no-manual-de-uma-torneira-eletrica-sao-fornecidas-instrucoes-basicas-de-instalacao-para-que-o.php")
registrar(78, "de-acordo-com-estatisticas-ministerio-da-saude-cerca-de-5-das-pessoas-com-dengue-hemorragica/", AS + "26061")
registrar(79, "o-caramujo-gigante-africano-achatina-fulica-e-uma-especie-exotica-que-tem-despertado-o-interesse-d/", AS + "26063")
registrar(80, "o-alcool-utilizado-como-combustivel-automotivo-etanol-hidratado-deve-apresentar-uma-taxa-maxima/", AS + "26066")

MAT = "Materiais, suas propriedades e usos"
ENQ = "Energias Químicas no Cotidiano"
CARB = "Compostos de Carbono"
AGUA = "Água"
REPQ = "Representação das transformações químicas"
MCT = "Moléculas, células e tecidos"
QV = "Qualidade de vida das populações humanas"
ECO = "Ecologia e ciências ambientais"
IDS = "Identidade dos seres vivos"
HER = "Hereditariedade e diversidade da vida"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
OND = "Oscilações, ondas, óptica e radiação"
ELE = "Fenômenos Elétricos e Magnéticos"
BAS = "Conhecimentos básicos e fundamentais"

F = {
    "71": mc(
        "Quadro da composição do petróleo, com as frações, o tamanho das moléculas e a faixa de ponto de ebulição: gás (C₁ a C₅; −160 a 30 °C), gasolina (C₅ a C₁₂; 30 a 200 °C), querosene (C₁₂ a C₁₈; 180 a 400 °C), lubrificantes (acima de C₁₆; acima de 350 °C), parafinas e asfalto.\n\nA pergunta: que método se usa para separar os constituintes do petróleo e obter a gasolina?",
        "O petróleo é uma mistura homogênea de líquidos (hidrocarbonetos) com **pontos de ebulição diferentes**, como mostra o quadro. Aquecendo a mistura numa torre, cada fração vaporiza e condensa numa faixa de temperatura e é recolhida separadamente. Esse método é a **destilação** (fracionada). Resposta **B**.",
        {"A": "Filtração separa sólidos de líquidos; os componentes do petróleo estão todos misturados numa só fase.",
         "C": "Decantação separa líquidos que não se misturam ou sólidos que se depositam; as frações do petróleo estão dissolvidas umas nas outras.",
         "D": "Precipitação forma um sólido por reação ou mudança de solubilidade; não é o processo usado nas refinarias.",
         "E": "Centrifugação acelera a separação de fases de densidades diferentes; não separa líquidos misturados homogeneamente."},
        "O quadro dá uma informação diferente para cada fração: a faixa de ponto de ebulição. Que método usa essa diferença?",
        recs(71),
        [cl(QUI, MAT, "Misturas: tipos e métodos de separação", "Destilação fracionada do petróleo"),
         cl(QUI, ENQ, "Petróleo, gás natural e carvão", "Frações do petróleo e seus usos")],
        prof(71,
             "relacionar a separação das frações do petróleo à diferença de ponto de ebulição.",
             "o quadro destaca as faixas de ebulição de cada fração.",
             "C pode atrair quem associa petróleo a \"óleo e água\"; o aluno precisa perceber que as frações formam uma mistura homogênea."),
        "Mostre o esquema de uma torre de destilação e peça que os alunos posicionem nela as frações do quadro, da mais leve (no alto) à mais pesada (embaixo).",
        "As refinarias da Petrobras usam torres de destilação como primeira etapa do refino, e a capacidade de refino do país volta e meia aparece no debate sobre o preço dos combustíveis.",
        recsp(71),
        fontes(71)),
    "72": mc(
        "Um gel vaginal poderá ajudar as mulheres a prevenir a aids. Seu princípio ativo inibe a transcriptase reversa do vírus.\n\nA pergunta: por que essa inibição é importante? O que faz essa enzima?",
        "O HIV é um retrovírus: seu material genético é RNA. Para se integrar ao DNA da célula humana, ele precisa primeiro fazer uma cópia de DNA a partir do seu RNA. Quem faz isso é a **transcriptase reversa**, que **polimeriza uma molécula de DNA usando o RNA viral como molde**. Sem ela, o vírus não se multiplica. Resposta **C**.",
        {"A": "A enzima não corta DNA; o vírus começa com RNA, e é o DNA que é feito a partir dele, não o contrário.",
         "B": "O DNA produzido não sai para infectar outras células; ele se integra ao DNA da célula infectada.",
         "D": "A entrada do vírus no linfócito depende de proteínas do envelope viral que se ligam a receptores da célula, não da transcriptase reversa.",
         "E": "A enzima não fabrica nucleotídeos; ela usa nucleotídeos da célula para montar a cadeia de DNA."},
        "\"Transcrição\" normal é DNA → RNA. A transcrição \"reversa\" faz o caminho ao contrário. O que ela produz e a partir de quê?",
        recs(72),
        [cl(BIO, MCT, "Codificação da informação genética", "Retrovírus e transcriptase reversa"),
         cl(BIO, QV, "Doenças sexualmente transmissíveis", "HIV/aids e prevenção")],
        prof(72,
             "identificar a função da transcriptase reversa no ciclo do HIV.",
             "o nome da enzima (\"reversa\") dá a pista de que ela inverte o sentido da transcrição.",
             "B e E descrevem papéis parecidos (produzir DNA, sintetizar nucleotídeos) e confundem quem não sabe que a enzima monta o DNA sobre um molde de RNA."),
        "Desenhe no quadro o fluxo da informação genética (DNA → RNA → proteína) e acrescente a seta \"reversa\" (RNA → DNA) dos retrovírus. Explique como funcionam os antirretrovirais que bloqueiam essa etapa.",
        "A profilaxia pré-exposição (PrEP), oferecida pelo SUS, usa medicamentos que incluem inibidores da transcriptase reversa para prevenir a infecção pelo HIV.",
        recsp(72),
        fontes(72)),
    "73": mc(
        "O Nylon® (uma poliamida) é obtido do ácido adípico (ácido hexanodioico, 6 carbonos) com a hexametilenodiamina (1,6-diamino-hexano, 6 carbonos), formando o Nylon 6,6. O nome comercial usa o número de carbonos do diácido seguido do número de carbonos da diamina.\n\nA pergunta: qual é o nome comercial da poliamida feita de ácido butanodioico e 1,2-diamino-etano?",
        "Conte os carbonos pelos nomes: \"**but**anodioico\" tem **4** carbonos (o prefixo but- indica 4); \"1,2-diamino-**et**ano\" tem **2** carbonos (et- indica 2). Primeiro o diácido, depois a diamina: **Nylon 4,2**. Resposta **D**.",
        {"A": "Nylon 4,3 acerta o diácido, mas conta 3 carbonos na diamina; o etano tem 2.",
         "B": "Nylon 6,2 usa os 6 carbonos do ácido adípico do exemplo, não os 4 do ácido butanodioico.",
         "C": "Nylon 3,4 erra os dois números e inverte a ordem.",
         "E": "Nylon 2,6 inverte a ordem (diamina primeiro) e usa os 6 carbonos da diamina do exemplo."},
        "Que número de carbonos indicam os prefixos \"but-\" e \"et-\"? E qual vem primeiro no nome: o diácido ou a diamina?",
        recs(73),
        [cl(QUI, CARB, "Polietileno, poliestireno, PVC, Teflon, náilon", "Nomenclatura comercial das poliamidas (náilon x,y)"),
         cl(QUI, CARB, "Características gerais dos compostos orgânicos", "Prefixos de número de carbonos na nomenclatura")],
        prof(73,
             "aplicar a regra de nomenclatura do náilon contando carbonos pelos prefixos.",
             "o enunciado explica a regra com o exemplo do Nylon 6,6.",
             "o aluno precisa saber os prefixos (but = 4, et = 2) e manter a ordem diácido-diamina; B e E reaproveitam o 6 do exemplo."),
        "Peça que a turma liste os prefixos de 1 a 10 carbonos (met, et, prop, but...) e crie nomes de náilons a partir de pares de reagentes inventados.",
        "O náilon continua presente em roupas, cordas, escovas de dente e peças de carro, e a reciclagem de redes de pesca de náilon é uma iniciativa usada para reduzir o lixo nos oceanos.",
        recsp(73),
        fontes(73)),
    "74": mc(
        "O vinagre deve ter de 4% a 6% (m/v) de ácido acético (massa molar 60 g/mol). Num controle de qualidade, cinco marcas tinham estas concentrações de ácido acético: 1) 0,007 mol/L; 2) 0,070 mol/L; 3) 0,150 mol/L; 4) 0,400 mol/L; 5) 0,700 mol/L.\n\nA pergunta: qual amostra está dentro do limite?",
        "Passe a faixa para mol/L. 4% (m/v) = 4 g em 100 mL = 40 g/L; 40 ÷ 60 ≈ 0,67 mol/L. 6% = 60 g/L; 60 ÷ 60 = 1,0 mol/L. A faixa aceita vai de cerca de 0,67 a 1,0 mol/L. Só a **amostra 5** (0,700 mol/L) está nela. Resposta **E**.",
        {"A": "A amostra 1 (0,007 mol/L) equivale a só 0,42 g/L (0,042%); ela só pareceria correta para quem tomasse 4% como 0,4 g/L.",
         "B": "A amostra 2 (0,070 mol/L) cairia na faixa se alguém tomasse 4% como 4 g/L (esquecendo que a porcentagem m/v é por 100 mL): 4 ÷ 60 ≈ 0,067 mol/L. Na verdade, ela tem 4,2 g/L (0,42%).",
         "C": "A amostra 3 (0,150 mol/L) tem 9 g/L, ou 0,9%: abaixo de 4%.",
         "D": "A amostra 4 (0,400 mol/L) tem 24 g/L, ou 2,4%: ainda abaixo de 4%."},
        "4% (m/v) quer dizer 4 g em quantos mililitros? Converta para gramas por litro e depois divida pela massa molar.",
        recs(74),
        [cl(QUI, AGUA, "Concentração das soluções", "Conversão de % (m/v) para mol/L no vinagre"),
         cl(QUI, REPQ, "Grandezas Químicas: massa, volume, mol, massa molar, constante de Avogadro", "Massa molar do ácido acético")],
        prof(74,
             "converter concentração em % (m/v) para mol/L e comparar com dados experimentais.",
             "a massa molar é dada e as contas são curtas.",
             "o erro mais provável é tomar 4% como 4 g/L, esquecendo o fator 10; quem faz isso acha a faixa 0,067 a 0,1 mol/L e marca B (0,070)."),
        "Leve rótulos de vinagre (que costumam informar a acidez em %) e peça que os alunos convertam para mol/L.",
        "O rótulo do vinagre vendido no Brasil informa a acidez em ácido acético, e a legislação fixa um teor mínimo para o produto.",
        recsp(74),
        fontes(74)),
    "75": mc(
        "Texto da *Ciência Hoje*: parasitoides são insetos muito pequenos cujas larvas se desenvolvem dentro do corpo de outros animais. Em geral, cada parasitoide ataca hospedeiros de uma espécie, e por isso eles são usados no controle biológico de pragas agrícolas.\n\nA pergunta: que benefício ambiental o uso desses insetos traz?",
        "O parasitoide mata a praga de forma específica, sem atingir outras espécies. Com isso, o agricultor precisa de menos produtos químicos para combater a praga. O benefício ambiental é **diminuir a aplicação de inseticidas tóxicos**, que contaminam solo, água e alimentos e matam também insetos úteis. Resposta **C**.",
        {"A": "Controlar pragas não muda o tempo de crescimento das plantas.",
         "B": "O parasitoide ataca uma espécie de praga específica; ele reduz a população dessa praga, não a diversidade de pragas.",
         "D": "Fertilizantes servem para nutrir as plantas; o controle de pragas não muda essa necessidade.",
         "E": "Parasitoides atacam animais (insetos), não plantas daninhas."},
        "Se um inseto controla a praga, que outro produto o agricultor deixa de precisar usar?",
        recs(75),
        [cl(BIO, ECO, "Interações entre os seres vivos", "Parasitoides e controle biológico de pragas"),
         cl(BIO, ECO, "Tecnologias ambientais", "Redução do uso de agrotóxicos")],
        prof(75,
             "reconhecer o controle biológico como alternativa ao uso de inseticidas.",
             "o texto já fala em controle biológico de pragas.",
             "B confunde quem acha que \"diminuir a diversidade\" de pragas é desejável; o aluno precisa ler o que exatamente o parasitoide controla."),
        "Peça que os alunos pesquisem um caso de controle biológico usado no Brasil (vespinhas *Trichogramma*, fungos contra a cigarrinha da cana) e apresentem vantagens e limites.",
        "O uso de bioinsumos no Brasil vem crescendo, e o governo criou o Programa Nacional de Bioinsumos para incentivar o controle biológico na agricultura.",
        recsp(75),
        fontes(75)),
    "76": mc(
        "Figura de uma embalagem cartonada \"longa vida\" e suas camadas: polietileno, alumínio, polietileno, papel e polietileno. O fabricante orienta não usar essa embalagem no forno de micro-ondas.\n\nA pergunta: por que existe essa restrição?",
        "Metais conduzem eletricidade. As micro-ondas induzem correntes na fina camada de **alumínio**, que podem produzir **centelhas** (faíscas). Essas faíscas podem queimar o papel e o polietileno da embalagem e até danificar o forno. Resposta **E**.",
        {"A": "A pressão de vapor seria um problema numa embalagem fechada; o texto não fala em embalagem aberta ou fechada, e o risco citado pelo fabricante vem do metal.",
         "B": "O polietileno pode amolecer, mas o risco principal é o alumínio gerar faíscas, não o contato com o alimento.",
         "C": "O alumínio reflete parte das micro-ondas, mas o problema de segurança é a formação de centelhas, não só a falta de aquecimento.",
         "D": "O papel seco absorve pouca radiação de micro-ondas; o aquecimento perigoso vem do alumínio."},
        "O que acontece quando se coloca um objeto de metal, como um garfo ou papel-alumínio, no micro-ondas?",
        recs(76),
        [cl(QUI, MAT, "Metais e Ligas metálicas", "Camada de alumínio em embalagens cartonadas"),
         cl(FIS, OND, "Fenômenos ondulatórios", "Micro-ondas e faíscas em superfícies metálicas")],
        prof(76,
             "explicar o risco do alumínio de embalagens cartonadas no micro-ondas.",
             "a figura mostra a camada de alumínio, e muitos alunos sabem que metal não vai ao micro-ondas.",
             "C tem uma parte verdadeira (o metal reflete micro-ondas) e pode atrair; o aluno precisa escolher a consequência que explica a proibição."),
        "Mostre uma embalagem longa vida aberta e separe as camadas com cuidado. Discuta também a reciclagem desse material.",
        "As embalagens cartonadas podem ser recicladas: o papel é separado num processo com água, e o plástico e o alumínio são reaproveitados em outros produtos.",
        recsp(76),
        fontes(76)),
    "77": mc(
        "O manual de uma torneira elétrica diz: ligada à caixa-d'água, a pressão na entrada deve ser de no mínimo 18 kPa e no máximo 38 kPa; entre 38 kPa e 75 kPa, ou com água direto da rede, é preciso usar o redutor de pressão. Use massa específica da água 1 000 kg/m³ e g = 10 m/s². A figura mostra a altura h entre a caixa-d'água e a torneira.\n\nA pergunta: sem o redutor, quais devem ser a altura mínima e a máxima entre a torneira e a caixa?",
        "A pressão de uma coluna de água é p = ρ·g·h, então h = p/(ρ·g). Com ρ·g = 1 000 × 10 = 10 000 Pa por metro: altura mínima = 18 000 ÷ 10 000 = **1,8 m**; altura máxima = 38 000 ÷ 10 000 = **3,8 m**. Resposta **A**.",
        {"B": "7,5 m corresponde a 75 kPa, o limite com o redutor; sem ele, o máximo é 38 kPa.",
         "C": "3,8 m a 7,5 m é justamente a faixa em que o redutor é necessário.",
         "D": "18 m e 38 m saem de dividir a pressão só por 1 000 (esquecendo o g = 10): 18 000 ÷ 1 000 = 18 e 38 000 ÷ 1 000 = 38.",
         "E": "18 m e 75 m juntam o erro de D com o limite de 75 kPa, que exige redutor."},
        "Cada metro de coluna de água corresponde a quantos pascals? Use p = ρ·g·h e depois divida a pressão do manual por esse valor.",
        recs(77),
        [cl(FIS, MOV, "Princípios de Pascal, Arquimedes e Stevin: condições de flutuação, relação entre diferença de nível e pressão hidrostática", "Pressão de coluna de água e altura da caixa-d'água"),
         cl(FIS, BAS, "Sistema Internacional de Unidades", "Conversão de kPa para Pa")],
        prof(77,
             "aplicar a lei de Stevin para relacionar pressão e altura de uma coluna de água.",
             "os dados são diretos e as contas são divisões simples.",
             "o aluno precisa escolher os limites certos (18 e 38 kPa, sem redutor) e converter kPa em Pa; quem erra a conversão cai em D ou E."),
        "Pergunte quanto vale a pressão na torneira do térreo e na do último andar de um prédio com caixa-d'água no telhado. Relacione com a pressão fraca nos andares altos.",
        "Normas técnicas de instalações prediais de água fria estabelecem pressões mínimas e máximas nos pontos de uso, e prédios altos usam válvulas redutoras de pressão nos andares de baixo.",
        recsp(77),
        fontes(77)),
    "78": mc(
        "Segundo o Ministério da Saúde, cerca de 5% das pessoas com dengue hemorrágica morrem. A doença envolve resposta imune anômala, aumento da permeabilidade dos vasos, queda da pressão e hemorragias (manchas vermelhas na pele, sangramento pelo nariz, boca e gengivas). O hemograma pode mostrar leucopenia (menos glóbulos brancos), linfocitose (mais linfócitos), aumento do hematócrito e trombocitopenia (plaquetas abaixo de 100 000/mm³).\n\nA pergunta: relacionando sintomas e hemograma, o que se constata?",
        "As **plaquetas** participam da coagulação do sangue: formam o tampão que fecha pequenas lesões e ajudam a ativar a cascata de coagulação. Com poucas plaquetas (**trombocitopenia**), o sangue coagula mal, e aparecem sangramentos no nariz, na boca, nas gengivas e manchas na pele. Resposta **D**.",
        {"A": "Os glóbulos brancos não controlam a temperatura do corpo; a febre é parte da resposta imune à infecção.",
         "B": "A queda da pressão vem do aumento da permeabilidade dos vasos (o líquido sai do sangue); a produção de anticorpos é dos plasmócitos, derivados de linfócitos B.",
         "C": "A ligação com o sangramento está certa, mas quem transporta oxigênio são as hemácias, não as plaquetas.",
         "E": "Linfócitos são células de defesa; eles não mantêm a integridade dos vasos."},
        "Qual componente do sangue ajuda a estancar um sangramento? O hemograma mostra que ele está aumentado ou diminuído?",
        recs(78),
        [cl(BIO, QV, "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Dengue grave: plaquetas e hemorragias"),
         cl(BIO, IDS, "Embriologia, anatomia e fisiologia humana", "Componentes do sangue e coagulação")],
        prof(78,
             "relacionar a trombocitopenia às manifestações hemorrágicas da dengue grave.",
             "a função das plaquetas na coagulação é conteúdo conhecido.",
             "C atrai porque liga corretamente plaquetas e sangramento, mas erra a função delas; o aluno precisa ler a alternativa inteira."),
        "Peça que os alunos tragam um hemograma (pode ser fictício) e identifiquem hemácias, leucócitos e plaquetas, com a função de cada um.",
        "O Brasil enfrentou em 2024 o maior número de casos de dengue já registrado, e a vacina contra a dengue foi incorporada ao SUS para grupos prioritários.",
        recsp(78),
        fontes(78)),
    "79": mc(
        "O caramujo gigante africano (*Achatina fulica*) foi trazido clandestinamente ao Brasil para servir de alimento, teve pouca aceitação e foi abandonado ou solto por produtores. Herbívoro generalista (come mais de 500 espécies de plantas), com grande capacidade reprodutiva e sem predadores naturais aqui, virou uma praga agrícola de difícil erradicação.\n\nA pergunta: o desequilíbrio na cadeia alimentar foi causado pelo aumento da densidade populacional de quem, e por quê?",
        "O caramujo come plantas, então é **consumidor primário**. Sua população cresceu sem controle porque aqui **faltam predadores naturais**, isto é, os **consumidores secundários** que se alimentariam dele. Resposta **B**.",
        {"A": "O caramujo é herbívoro, não consumidor terciário.",
         "C": "Ele não é consumidor secundário (não come outros animais); e o problema é a falta de quem o coma, não de presas.",
         "D": "Ele não é consumidor terciário; os produtores (plantas) sempre estiveram disponíveis, não são a causa do desequilíbrio.",
         "E": "Ele é consumidor primário, mas o texto não fala de aumento das plantas; a causa citada é a ausência de predadores."},
        "O caramujo come o quê? E o que o texto diz que falta no Brasil para controlar a população dele?",
        recs(79),
        [cl(BIO, ECO, "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Níveis tróficos: consumidor primário sem predadores"),
         cl(BIO, ECO, "Conservação da biodiversidade", "Espécies exóticas invasoras: caramujo-africano")],
        prof(79,
             "classificar o caramujo-africano na cadeia alimentar e explicar sua explosão populacional pela falta de predadores.",
             "o texto diz que ele é herbívoro e que faltam predadores naturais.",
             "E começa certo (consumidores primários) e confunde quem não lê a causa; o aluno precisa ligar \"predadores\" a consumidores secundários."),
        "Monte uma cadeia alimentar com o caramujo, as plantas e possíveis predadores, e discuta por que espécies exóticas sem predadores viram pragas. Oriente a turma a não tocar no caramujo sem proteção.",
        "O caramujo-africano é considerado espécie exótica invasora no Brasil, e campanhas municipais orientam a recolher e descartar os animais com luvas, porque eles podem transmitir parasitas.",
        recsp(79),
        fontes(79)),
    "80": mc(
        "O etanol combustível (hidratado) deve ter um limite de água. A quantidade de etanol pode ser estimada pela densidade da mistura. Um gráfico mostra a densidade (g/cm³) em função da fração percentual em massa de etanol, fₑ = 100 × mₑ/(mₑ + mₐ), a 20 °C: a curva cai de cerca de 1,0 (fₑ = 0) a cerca de 0,79 (fₑ = 100), passando por 0,90 em fₑ ≈ 55. Numa inspeção, 50,0 cm³ de álcool combustível tinham massa de 45,0 g.\n\nA pergunta: qual é a fração percentual de etanol nessa mistura?",
        "1) Densidade da amostra: d = m/V = 45,0 ÷ 50,0 = **0,90 g/cm³**. 2) No gráfico, a densidade 0,90 g/cm³ corresponde a fₑ ≈ **55%**. Resposta **C**. (Essa amostra tem muita água e estaria fora do padrão do álcool combustível.)",
        {"A": "7% não sai da medida feita: no gráfico, fₑ = 7 corresponde a uma densidade perto de 0,99 g/cm³, muito maior que 0,90.",
         "B": "10% pode sair de fazer 1 − 0,90 = 0,10, conta sem significado; no gráfico, fₑ = 10 corresponde a cerca de 0,98 g/cm³.",
         "D": "90% sai de ler a densidade 0,90 g/cm³ como se fosse a porcentagem de etanol, sem usar o gráfico.",
         "E": "93% não sai da medida: no gráfico, fₑ = 93 corresponde a uma densidade perto de 0,81 g/cm³. O valor pode atrair quem lembra que o álcool combustível deveria ter muito etanol, mas a pergunta é sobre esta amostra."},
        "Calcule primeiro a densidade da amostra (massa ÷ volume). Depois procure esse valor no eixo vertical do gráfico e desça até o eixo horizontal.",
        recs(80),
        [cl(QUI, MAT, "Propriedades de materiais", "Densidade de misturas etanol-água"),
         cl(QUI, ENQ, "Biocombustíveis", "Controle de qualidade do etanol combustível")],
        prof(80,
             "calcular a densidade de uma amostra e usar um gráfico para obter sua composição.",
             "a conta da densidade é simples e o gráfico é bem marcado.",
             "D atrai quem confunde o número da densidade (0,90) com a porcentagem (90%); o aluno precisa usar o gráfico."),
        "Meça com a turma a massa de 50 mL de água e de 50 mL de álcool 70% (de farmácia) e compare as densidades com o gráfico.",
        "Os postos de combustível precisam ter um densímetro na bomba de etanol para que o consumidor confira a qualidade do produto.",
        recsp(80),
        fontes(80)),
}

salvar(PROVA, F)

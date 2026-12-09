#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 121 a 130.

Resoluções publicadas de cada questão vistas em buscas (WebSearch, dez. 2026); a resposta foi refeita antes de gravar.
"""
from base import cl, mc, recp, salvar
from r2017reg_D2_comum import BIO, FIS, QUI, PROVA, DESC_IDX, fontes, inep, FONTE, recs_pub, chaves, desc, ass, link

# Resoluções publicadas vistas nas buscas (WebSearch, dez. 2026; endereços copiados dos resultados)
desc(121, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/invencao-led-azul-que-permite-geracao-de-outras-cores-para-compor-luz-branca-permitiu-c/")
desc(122, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/o-acido-acetilsalicilico-aas-massa-molar-igual-180-gmol-e-sintetizado-partir-da-reacao/")
link(122, "ag122", "ENEM 2017: síntese do AAS com rendimento de 50% (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/quimica/estequiometria/04-enem-2017-o-acido-acetilsalicilico-aas-massa-molar-igual-a-180-g-mol-e-sintetizado-a-partir-da-reacao-do.php")
desc(123, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/mata-atlantica-caracteriza-se-por-uma-grande-diversidade-de-epifitas-como-bromelias-essas-pla/")
link(123, "ag123", "ENEM 2017: bromélias epífitas e captação de água (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-biologia/plantas-epifitas/03-enem-2017-a-mata-atlantica-caracteriza-se-por-uma-grande-diversidade-de-epifitas-como-as-bromelias-essas-plantas.php")
link(123, "pz123", "ENEM 2017: epífitas da Mata Atlântica (Profez)",
     "https://profez.com.br/questoes-enem/2017/biologia/a-mata-atlantica-caracterizase-por-uma-grande-diversidade-de-epifitas-como-as-bromelias-essas-plantas-2")
desc(124, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/o-ferro-e-encontrado-na-natureza-na-forma-de-seus-minerios-tais-como-hematita/")
link(124, "ag124", "ENEM 2017: lei de Hess na redução do FeO (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/quimica/termoquimica/02-enem-2017-o-ferro-e-encontrado-na-natureza-na-forma-de-seus-minerios-tais-como-a-hematita.php")
desc(125, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/reacao-em-cadeia-de-polimerase-pcr-na-sigla-em-ingles-e-uma-tecnica-de-biologia-molecular-que-p/")
link(125, "ag125", "ENEM 2017: PCR e desnaturação do DNA (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/acido-nucleico/03-enem-2017-a-reacao-em-cadeia-da-polimerase-pcr-na-sigla-em-ingles-e-uma-tecnica-de-biologia-molecular-que.php")
desc(126, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/no-ar-que-respiramos-existem-os-chamados-gases-inertes-trazem-curiosos-nomes-gregos-que-signific/")
ass(126, "https://plataformaassaad.com.br/questao-126-caderno-azul-do-enem-2017-dia-2/")
link(126, "ag126", "ENEM 2017: gases nobres e eletronegatividade do flúor (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/quimica/tabela-periodica/02-enem-2017-no-ar-que-respiramos-existem-os-chamados-gases-inertes-trazem-curiosos-nomes.php")
desc(127, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/no-manual-fornecido-pelo-fabricante-de-uma-ducha-eletrica-de-220v-e-apresentado-um-grafico/")
link(127, "ag127", "ENEM 2017: ducha elétrica e razão entre potências (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/termologia/12-enem-2017-no-manual-fornecido-pelo-fabricante-de-uma-ducha-eletrica-de-220-v-e-apresentado-um-grafico-com-a.php")
desc(128, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/retina-e-um-tecido-sensivel-luz-localizado-na-parte-posterior-olho-onde-ocorre-o-processo-d/")
link(128, "ag128", "ENEM 2017: cones da retina e visão de cores (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/optica/09-enem-2017-a-retina-e-um-tecido-sensivel-a-luz-localizado-na-parte-posterior-do-olho-onde-ocorre-o-processo-de.php")
desc(129, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/em-algumas-residencias-cercas-eletrificadas-sao-utilizadas-com-o-objetivo-de-afastar-possiveis/")
link(129, "ag129", "ENEM 2017: cerca eletrificada e resistência interna do gerador (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletrodinamica/10-enem-2017-em-algumas-residencias-cercas-eletrificadas-sao-utilizadas-com-o-objetivo-de-afastar-possiveis.php")
desc(130, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/cromatografia-em-papel-e-um-metodo-de-separacao-que-se-baseia-na-migracao-diferencial-dos-componen/")
link(130, "ag130", "ENEM 2017: cromatografia em papel e polaridade (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/quimica/compostos-organicos/03-enem-2017-a-cromatografia-em-papel-e-um-metodo-de-separacao-que-se-baseia-na-migracao-diferencial-dos.php")



F = {
    "121": mc(
        "Um **LED azul** precisa de **3,6 V**. Quer-se ligar **duas pilhas em série**. Potenciais-padrão de redução: Ce⁴⁺/Ce³⁺ **+1,61 V**; Cr₂O₇²⁻/Cr³⁺ **+1,33 V**; Ni²⁺/Ni **−0,25 V**; Zn²⁺/Zn **−0,76 V**. Cada alternativa mostra quatro béqueres: os dois primeiros formam uma pilha (unidos por ponte salina de KCl), os dois últimos outra, e um fio liga um eletrodo da 1ª pilha a um da 2ª.\n\nA pergunta: qual montagem acende o LED?",
        "1. ddp de cada pilha = E(cátodo) − E(ânodo):\n   - Ce/Zn: 1,61 − (−0,76) = **2,37 V**; Cr₂O₇²⁻/Ni: 1,33 − (−0,25) = **1,58 V**; Cr₂O₇²⁻/Zn: 2,09 V; Ce/Ni: 1,86 V; Ce/Cr₂O₇²⁻: 0,28 V; Ni/Zn: 0,51 V.\n2. Em série, as ddp **somam** só se o polo **negativo** de uma pilha estiver ligado ao polo **positivo** da outra.\n3. Na alternativa **C**: pilha 1 = Ce (+) e Zn (−); pilha 2 = Cr₂O₇²⁻ (+) e Ni (−). O fio liga o **Zn (−)** ao **grafite do dicromato (+)**: as tensões se somam: 2,37 + 1,58 = **3,95 V** ≥ 3,6 V.\n\nConferência pelas outras montagens (abaixo): nenhuma passa de 0,8 V. Resposta **C**.",
        {"A": "As pilhas são Ce/Ni (1,86 V) e Zn/Cr₂O₇²⁻ (2,09 V), mas o fio liga **Ni a Zn**, dois polos negativos: as pilhas ficam em oposição e a ddp é 2,09 − 1,86 = **0,23 V**.",
         "B": "As pilhas são Ce/Zn (2,37 V) e Ni/Cr₂O₇²⁻ (1,58 V), mas o fio liga **Zn a Ni**, dois polos negativos: 2,37 − 1,58 = **0,79 V**.",
         "D": "Junta Ce com dicromato (0,28 V) e Ni com Zn (0,51 V): mesmo somando, dá só **0,79 V**.",
         "E": "Usa os mesmos pares fracos da D (0,28 V e 0,51 V) e ainda liga dois polos negativos (grafite do dicromato e Zn): **0,23 V**."},
        "Calcule a ddp de cada pilha (maior E° menos menor E°) e verifique no fio se o **negativo** de uma está ligado ao **positivo** da outra.",
        recs_pub(121),
        [cl(QUI, "Transformações Químicas e Energia", "Pilha", "Associação de pilhas em série"),
         cl(QUI, "Transformações Químicas e Energia", "Potenciais padrão de redução", "ddp de uma pilha a partir dos potenciais")],
        "**Objetivo:** calcular ddp de pilhas e reconhecer a associação em série correta.\n\n**O que facilita:** a tabela traz os quatro potenciais.\n\n**O que dificulta:** não basta escolher os melhores pares; é preciso conferir a **polaridade** da ligação entre as pilhas (A e B usam pares bons, mas ligados ao contrário). As ddp de todas as montagens foram calculadas em Python.\n\n" + FONTE + "\n\n" + inep(121),
        "Com limões, placas de zinco e de cobre, monte pilhas e ligue duas em série com um LED; depois inverta uma delas e veja o LED apagar.",
        "Baterias de celular e de carro elétrico são conjuntos de células em série (para somar tensão) e em paralelo (para aumentar a capacidade).",
        recp(*chaves(121), "obj17"),
        fontes(121, DESC_IDX)),
    "122": mc(
        "O **AAS** (180 g/mol) é sintetizado a partir do **ácido salicílico** (138 g/mol), na proporção de **1 mol para 1 mol**. O rendimento final é de **50%**. Cada comprimido tem **500 mg** de AAS.\n\nA pergunta: quantos kg de ácido salicílico são necessários para **900 mil comprimidos**?",
        "1. AAS necessário: 900 000 × 0,5 g = 450 000 g = **450 kg**.\n2. Em mol: 450 000 ÷ 180 = **2 500 mol** de AAS.\n3. Com 1 : 1 e rendimento de 50%, é preciso o **dobro** de reagente: 5 000 mol de ácido salicílico.\n4. Massa: 5 000 × 138 = 690 000 g = **690 kg**.\n\nConferência por proporção: 138 g de ácido dão 180 × 0,5 = 90 g de AAS; 450 kg × 138/90 = 690 kg. Resposta **D**.",
        {"A": "293 kg sai de inverter as massas molares (450 × 180/138 ≈ 587) e ainda aplicar o rendimento ao contrário (× 0,5).",
         "B": "345 kg = 450 × 138/180: é o cálculo com rendimento de **100%** (esquece os 50%).",
         "C": "414 kg é 1,2 × 345; não identificamos um erro comum que leve a esse fator.",
         "E": "828 kg é 1,2 × 690; também não identificamos a origem do fator 1,2."},
        "Calcule o AAS total, passe para mol, use a proporção 1 : 1 e lembre: rendimento de 50% obriga a usar o **dobro** do reagente.",
        recs_pub(122),
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Estequiometria com rendimento"),
         cl(QUI, "Representação das transformações químicas", "Grandezas Químicas: massa, volume, mol, massa molar, constante de Avogadro", "Conversão massa ↔ mol")],
        "**Objetivo:** estequiometria com rendimento e mudança de escala (mg → kg).\n\n**O que facilita:** proporção 1 : 1 na equação.\n\n**O que dificulta:** o sentido do rendimento (dividir por 0,5, não multiplicar) e as conversões de unidade. Valores dos distratores conferidos em Python; para C e E não achamos erro típico.\n\n" + FONTE + "\n\n" + inep(122),
        "Peça aos alunos que calculem quanto ácido salicílico seria necessário com rendimentos de 100%, 80% e 50% e discutam o custo de um rendimento baixo.",
        "O AAS é um dos medicamentos mais consumidos do mundo; em doses baixas é usado para prevenir infarto e AVC por seu efeito antitrombótico.",
        recp(*chaves(122), "obj17"),
        fontes(122, DESC_IDX)),
    "123": mc(
        "A Mata Atlântica tem muitas **epífitas**, como as **bromélias**: plantas que vivem **sobre** as árvores e mesmo assim captam luz, água e nutrientes.\n\nA pergunta: de onde as bromélias captam água?",
        "Epífitas usam a árvore só como **apoio**; não tiram nada dela e suas raízes não chegam ao solo.\n\nAs folhas das bromélias formam uma **roseta** em forma de copo (o tanque), que **acumula água da chuva**; escamas especiais nas folhas absorvem essa água e os nutrientes dissolvidos. Resposta **C**.\n\nConferência pela exclusão: tirar água da árvore (A, D) seria parasitismo, e epífitas não são parasitas.",
        {"A": "Retirar água de outra planta seria **parasitismo**; epífitas apenas se apoiam na árvore.",
         "B": "As bromélias epífitas vivem no alto das árvores; suas raízes servem para fixação e não alcançam o solo.",
         "D": "Tirar seiva bruta da hospedeira é o que fazem plantas **parasitas** (como a erva-de-passarinho), não as epífitas.",
         "E": "Pequenos animais vivem na água acumulada da bromélia, mas não são a fonte dessa água; a fonte é a chuva."},
        "Epífita **não é parasita**. Lembre do \"copinho\" de folhas da bromélia.",
        recs_pub(123),
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Adaptações das bromélias epífitas"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Epifitismo × parasitismo")],
        "**Objetivo:** reconhecer a adaptação das bromélias para obter água.\n\n**O que facilita:** muitos alunos já viram bromélias acumulando água (e o alerta sobre focos do mosquito da dengue).\n\n**O que dificulta:** confundir epífitas com parasitas (A e D).\n\n" + FONTE + "\n\n" + inep(123),
        "Leve uma bromélia para a sala e mostre o tanque central; discuta por que é preciso cuidar dela para não virar criadouro do *Aedes aegypti*.",
        "As bromélias aparecem nas campanhas contra a dengue, porque a água parada entre as folhas pode servir de criadouro do mosquito.",
        recp(*chaves(123), "obj17"),
        fontes(123, DESC_IDX)),
    "124": mc(
        "No alto-forno, o CO reduz o FeO: **FeO(s) + CO(g) → Fe(s) + CO₂(g)**. São dadas três equações:\n1. Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂, ΔH = **−25 kJ**\n2. 3 FeO + CO₂ → Fe₃O₄ + CO, ΔH = **−36 kJ**\n3. 2 Fe₃O₄ + CO₂ → 3 Fe₂O₃ + CO, ΔH = **+47 kJ**\n\nA pergunta: qual o ΔH mais próximo, em kJ por mol de FeO?",
        "**Lei de Hess**: combinar as equações até obter a desejada.\n1. O FeO precisa estar nos reagentes com coeficiente 1: use a eq. 2 **÷ 3** → FeO + ⅓ CO₂ → ⅓ Fe₃O₄ + ⅓ CO (−12 kJ).\n2. Para eliminar o ⅓ Fe₃O₄, use a eq. 3 **÷ 6** → ⅓ Fe₃O₄ + ⅙ CO₂ → ½ Fe₂O₃ + ⅙ CO (+7,83 kJ).\n3. Para eliminar o ½ Fe₂O₃, use a eq. 1 **÷ 2** → ½ Fe₂O₃ + 1,5 CO → Fe + 1,5 CO₂ (−12,5 kJ).\n\nSomando, sobra FeO + CO → Fe + CO₂ e ΔH = −12 + 7,83 − 12,5 ≈ **−16,7 kJ ≈ −17 kJ/mol**.\n\nConferência: resolvendo o sistema de coeficientes em Python, os fatores são ½, ⅓ e ⅙, e o resultado é −16,67 kJ. Resposta **B**.",
        {"A": "−14 kJ é a soma das três entalpias **sem ajustar os coeficientes** (−25 − 36 + 47).",
         "C": "−50 kJ é o dobro do ΔH da 1ª equação; não identificamos uma combinação das equações que leve a esse valor.",
         "D": "−64 kJ = 3 × (−25) + (−36) + 47: é a combinação de E sem multiplicar a 2ª equação por 2 (e também sem dividir por 6).",
         "E": "−100 kJ é o ΔH da combinação com números inteiros 3 × (1ª) + 2 × (2ª) + (3ª) = −75 − 72 + 47, que dá **6 FeO + 6 CO → 6 Fe + 6 CO₂**. A conta está certa para 6 mol de FeO; faltou dividir por 6 para ter o valor por mol de FeO."},
        "Ajuste cada equação para que, somadas, sobre só FeO + CO → Fe + CO₂. Multiplique (ou divida) o ΔH pelo mesmo fator da equação.",
        recs_pub(124),
        [cl(QUI, "Transformações Químicas e Energia", "Lei de Hess", "Combinação de equações com coeficientes fracionários"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Mineração e Metalurgia", "Redução de óxidos de ferro no alto-forno")],
        "**Objetivo:** aplicar a Lei de Hess com coeficientes fracionários.\n\n**O que facilita:** as equações já estão no sentido certo (nenhuma precisa ser invertida).\n\n**O que dificulta:** achar os fatores ½, ⅓ e ⅙; quem só soma as entalpias cai em A (−14). Cálculo conferido em Python. E (−100) é o ΔH da equação multiplicada por 6 (combinação 3, 2, 1 conferida em Python: sobra exatamente 6 FeO + 6 CO → 6 Fe + 6 CO₂); D (−64) é essa combinação sem o fator 2 na 2ª equação; para C (−50) não identificamos o erro de origem.\n\n" + FONTE + "\n\n" + inep(124),
        "Mostre a resolução como um sistema: chame de a, b, c os fatores das equações e monte uma equação para cada substância intermediária (Fe₂O₃, Fe₃O₄).",
        "A siderurgia responde por uma parte importante das emissões de CO₂ do mundo; o \"aço verde\" usa hidrogênio no lugar do CO para reduzir o minério.",
        recp(*chaves(124), "obj17"),
        fontes(124, DESC_IDX)),
    "125": mc(
        "Na **PCR**, o DNA é aquecido até as duas fitas se separarem (**desnaturação**). As fitas são unidas por ligações de hidrogênio: **2** entre A e T e **3** entre G e C. As alternativas mostram cinco segmentos de 8 pares de bases.\n\nA pergunta: qual segmento desnatura primeiro com o aumento da temperatura?",
        "Desnatura primeiro o segmento com **menos ligações de hidrogênio**, ou seja, com **menos pares G–C**.\n\nContando os pares G–C (fita de cima): A GGCCTTCG = 6; B CCTCGACT = 5; **C AATTCCTA = 2**; D TTACGGCG = 5; E CCTAGGAA = 4.\n\nTotal de ligações (2 por A–T, 3 por G–C): A 22; B 21; **C 18**; D 21; E 20. O segmento C é o mais fraco. Resposta **C**.",
        {"A": "Tem 6 pares G–C (22 ligações de hidrogênio): é o **mais estável**, o último a desnaturar.",
         "B": "Tem 5 pares G–C (21 ligações).",
         "D": "Tem 5 pares G–C (21 ligações).",
         "E": "Tem 4 pares G–C (20 ligações): mais fraco que A, B e D, mas ainda mais forte que C."},
        "Conte os pares **G–C** (3 ligações cada). Menos G–C = menos ligações = separa com menos calor.",
        recs_pub(125),
        [cl(BIO, "Moléculas, células e tecidos", "Aspectos bioquímicos das estruturas celulares", "Pareamento de bases e estabilidade do DNA"),
         cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Desnaturação na PCR")],
        "**Objetivo:** relacionar a composição de bases com a estabilidade térmica do DNA.\n\n**O que facilita:** o texto dá o número de ligações de cada par.\n\n**O que dificulta:** contar com cuidado as bases de cinco segmentos. Contagens conferidas em Python.\n\n" + FONTE + "\n\n" + inep(125),
        "Dê sequências de DNA impressas e peça que os alunos calculem a porcentagem de G–C e ordenem as temperaturas de desnaturação.",
        "A PCR ficou conhecida do público na pandemia de covid-19, como o exame RT-PCR, que detecta o material genético do vírus.",
        recp(*chaves(125), "obj17"),
        fontes(125, DESC_IDX)),
    "126": mc(
        "Num trecho de **Primo Levi**, os gases nobres são descritos como tão inertes que só em 1962 um químico conseguiu fazer o **xenônio** se combinar com o **flúor**.\n\nA pergunta: que propriedade do flúor justifica sua escolha para essa reação?",
        "Gases nobres têm a camada de valência completa e quase não reagem. Para \"arrancar\" elétrons do xenônio é preciso um elemento com enorme tendência a **atrair elétrons**: o flúor é o elemento de **maior eletronegatividade** da tabela periódica.\n\nConferência pela tabela: entre os gases nobres não radioativos, o xenônio tem os elétrons externos mais afastados do núcleo (menor energia de ionização); por isso foi o primeiro a reagir, justamente com o átomo mais eletronegativo, formando fluoretos como o XeF₄. Resposta **C**.",
        {"A": "A densidade não interfere na capacidade de formar ligações químicas.",
         "B": "Condutância (condução de eletricidade) é propriedade de metais e soluções, não o que faz o flúor reagir.",
         "D": "Estabilidade nuclear trata do núcleo (radioatividade); reações químicas envolvem a **eletrosfera**.",
         "E": "A temperatura de ebulição é uma propriedade física; não explica a reatividade."},
        "Reação química = troca ou compartilhamento de **elétrons**. Qual propriedade mede a força com que um átomo atrai elétrons?",
        recs_pub(126),
        [cl(QUI, "Transformações Químicas", "Elementos químicos e Tabela Periódica", "Eletronegatividade do flúor e compostos de gases nobres")],
        "**Objetivo:** relacionar reatividade a uma propriedade periódica.\n\n**O que facilita:** o texto qualifica o flúor como \"ávido\".\n\n**O que dificulta:** o texto literário longo e as alternativas de propriedades físicas.\n\n" + FONTE + "\n\n" + inep(126),
        "Leia com a turma outros capítulos de *A tabela periódica*, de Primo Levi, e relacione cada elemento a uma propriedade.",
        "O primeiro composto de gás nobre foi obtido em 1962 (por Neil Bartlett); no mesmo ano foram preparados fluoretos de xenônio, hoje usados, por exemplo, na gravação de microchips de silício.",
        recp(*chaves(126), "obj17"),
        fontes(126, DESC_IDX)),
    "127": mc(
        "Uma ducha de 220 V tem três posições: morno (1), quente (2) e superquente (3). O gráfico mostra a **elevação de temperatura (ΔT)** em função da **vazão** para cada posição. No superquente a potência é **6 500 W**. Dados: c = 4 200 J/(kg·°C) e 1 L de água = 1 kg.\n\nA pergunta: a potência no morno é que fração da potência no superquente?",
        "A potência que aquece a água é P = (massa por segundo) × c × ΔT. Para a **mesma vazão**, P é **proporcional a ΔT**.\n\nCaminho 1 (leitura do gráfico): em 3 L/min, o superquente dá ΔT ≈ 32 °C e o morno ≈ 12 °C → 12/32 = **3/8**.\n\nCaminho 2 (cálculo com a potência): em 3 L/min = 0,05 kg/s, o superquente dá ΔT = 6 500 ÷ (0,05 × 4 200) ≈ 31 °C, o que confirma a leitura. Com 3/8 da potência (≈ 2 440 W), o morno daria ≈ 11,6 °C, que bate com a curva 1. Resposta **D**.",
        {"A": "1/3 corresponderia a um ΔT do morno de ~10 °C em 3 L/min; a curva 1 está acima disso.",
         "B": "1/5 corresponderia a ΔT de ~6 °C em 3 L/min, bem abaixo da curva 1.",
         "C": "3/5 daria ΔT ≈ 19 °C em 3 L/min, valor entre as curvas do morno (≈ 12 °C) e do quente (≈ 21 °C) e longe da curva do morno; não identificamos uma leitura que leve a essa fração.",
         "E": "5/8 é o **complemento** de 3/8 (1 − 3/8): é a fração da potência que o morno **deixa de usar**, não a que ele usa."},
        "Para a **mesma vazão**, a potência é proporcional ao ΔT. Escolha uma vazão e divida o ΔT do morno pelo do superquente.",
        recs_pub(127),
        [cl(FIS, "O calor e os fenômenos térmicos", "Capacidade calorífica e calor específico", "Potência de aquecimento P = (m/t)·c·ΔT"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Potências de um chuveiro elétrico")],
        "**Objetivo:** usar a relação entre potência, vazão e ΔT para comparar posições de um chuveiro.\n\n**O que facilita:** basta comparar as curvas numa mesma vazão.\n\n**O que dificulta:** perceber que a potência dada (6 500 W) só serve para conferir; a razão sai direto do gráfico. As leituras do gráfico são aproximadas; os valores esperados de ΔT para cada fração foram calculados em Python.\n\n" + FONTE + "\n\n" + inep(127),
        "Com a conta de luz e o tempo de banho de cada aluno, calcule o custo mensal do chuveiro nas posições verão e inverno.",
        "O chuveiro elétrico é um dos maiores consumidores de energia das casas brasileiras e pesa no horário de pico da rede.",
        recp(*chaves(127), "obj17"),
        fontes(127, DESC_IDX)),
    "128": mc(
        "Na **retina** há os **cones**, células que convertem os diferentes **comprimentos de onda** da luz visível em sinais elétricos enviados ao cérebro.\n\nA pergunta: o que acontece com a visão se os cones degenerarem?",
        "Há três tipos de cones, sensíveis a faixas diferentes de comprimento de onda (azul, verde e vermelho); o cérebro compara os sinais deles para formar as **cores**. Os **bastonetes**, que restam, funcionam com pouca luz, mas não distinguem cores.\n\nSem cones, perde-se a **visão em cores**. Resposta **A**.",
        {"B": "A projeção da luz na retina depende das partes transparentes do olho (córnea, cristalino), não dos cones.",
         "C": "A imagem na retina é **sempre** invertida, por causa da lente do olho; isso é normal e não depende dos cones.",
         "D": "Dificuldade de ver de perto (hipermetropia, presbiopia) é problema de focalização (cristalino, forma do olho).",
         "E": "O diâmetro da pupila é controlado pela **íris** (reflexo pupilar), não pelos cones."},
        "Cones: **cores** e detalhes com luz forte. Bastonetes: visão em pouca luz, sem cores.",
        recs_pub(128),
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Cones, bastonetes e visão em cores"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Instrumentos ópticos simples", "O olho humano")],
        "**Objetivo:** relacionar a função dos cones à percepção de cores.\n\n**O que facilita:** o texto diz que os cones convertem os diferentes comprimentos de onda.\n\n**O que dificulta:** os distratores descrevem funções reais de outras partes do olho.\n\n" + FONTE + "\n\n" + inep(128),
        "Faça um teste de Ishihara (pranchas para daltonismo, disponíveis em material didático) e discuta qual tipo de cone falha em cada caso.",
        "Doenças como a degeneração macular afetam a região da retina rica em cones e são uma causa importante de perda de visão em idosos.",
        recp(*chaves(128), "obj17"),
        fontes(128, DESC_IDX)),
    "129": mc(
        "Uma **cerca elétrica** funciona com cerca de **10 000 V**. Para não ser letal, a corrente numa pessoa não pode passar de **0,01 A**, e a resistência do corpo (mãos aos pés) é da ordem de **1 000 Ω**.\n\nA pergunta: comparada à resistência do corpo, como deve ser a **resistência interna** do gerador?",
        "O corpo e a resistência interna r ficam **em série**: i = U/(r + R).\n\nPara i ≤ 0,01 A: r + R ≥ 10 000/0,01 = **1 000 000 Ω**. Como R = 1 000 Ω, r ≥ 999 000 Ω ≈ **1 000 vezes** a resistência do corpo.\n\nConferência: com r = 999 000 Ω, i = 10 000/1 000 000 = 0,01 A. Se r fosse da ordem do corpo (1 000 Ω), a corrente seria ~5 A, letal. Resposta **C** (milhares de vezes maior).",
        {"A": "Com r ≈ 0, a corrente seria 10 000/1 000 = **10 A**: mil vezes acima do limite.",
         "B": "Com r ≈ 1 000 Ω, i = 10 000/2 000 = **5 A**: letal.",
         "D": "Com r ≈ 10 000 Ω, i ≈ 10 000/11 000 ≈ **0,9 A**: ainda 90 vezes acima do limite.",
         "E": "Com r ≈ 100 Ω, i ≈ 9 A: praticamente o mesmo que sem resistência interna."},
        "Calcule a resistência **total** que limita a corrente a 0,01 A (U/i) e desconte a do corpo.",
        recs_pub(129),
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Resistência interna de gerador"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Gerador e corpo humano em série")],
        "**Objetivo:** usar a Lei de Ohm-Pouillet (gerador com resistência interna) para garantir segurança.\n\n**O que facilita:** contas com potências de 10.\n\n**O que dificulta:** lembrar que a resistência interna do gerador fica em série com o corpo. Correntes de cada alternativa calculadas em Python.\n\n" + FONTE + "\n\n" + inep(129),
        "Discuta por que um choque de 10 000 V na cerca pode não ser letal enquanto 220 V da tomada pode: o que importa é a corrente.",
        "Cercas elétricas residenciais são reguladas por norma técnica e leis municipais, que exigem placas de aviso e equipamentos com limitação de energia.",
        recp(*chaves(129), "obj17"),
        fontes(129, DESC_IDX)),
    "130": mc(
        "Na **cromatografia em papel**, a **fase estacionária** é a **água** retida na celulose (polar), e a **fase móvel** é **hexano com 5% de acetona** (pouco polar). Componentes que interagem mais com a fase estacionária migram **mais devagar**. O extrato de pimentão contém: licopeno, α-caroteno, γ-caroteno (só carbono e hidrogênio), α-criptoxantina (1 grupo –OH) e **capsorubina** (2 grupos –OH e 2 C=O).\n\nA pergunta: qual substância migra mais lentamente?",
        "Quem migra mais devagar é quem interage mais com a **água** (fase estacionária polar): a substância **mais polar**.\n\n- Licopeno, α-caroteno e γ-caroteno são **hidrocarbonetos**: apolares, correm com o hexano.\n- α-criptoxantina tem **um** –OH.\n- **Capsorubina** tem **dois –OH** (fazem ligações de hidrogênio com a água) e **duas carbonilas**: é a mais polar.\n\nResposta **D**.\n\nConferência pelo outro lado: na fase móvel quase apolar, os hidrocarbonetos são os que se dissolvem melhor e sobem mais rápido.",
        {"A": "O licopeno é um hidrocarboneto (só C e H): apolar, interage pouco com a água e migra **rápido**.",
         "B": "O α-caroteno também é hidrocarboneto: apolar, migra rápido.",
         "C": "O γ-caroteno também é hidrocarboneto: apolar, migra rápido.",
         "E": "A α-criptoxantina tem um –OH: migra mais devagar que os carotenos, mas mais rápido que a capsorubina, que tem dois –OH e duas carbonilas."},
        "Fase estacionária = água (polar). Quem tem **mais grupos polares** (–OH, C=O) fica mais \"preso\" e anda menos.",
        recs_pub(130),
        [cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Cromatografia em papel"),
         cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Polaridade e ligações de hidrogênio com a fase estacionária")],
        "**Objetivo:** prever a ordem de migração na cromatografia pela polaridade das moléculas.\n\n**O que facilita:** as estruturas mostram claramente quais têm grupos oxigenados.\n\n**O que dificulta:** entender que a fase estacionária é a **água** (polar) e não o papel em si; E é a armadilha para quem só procura \"a que tem OH\".\n\n" + FONTE + "\n\n" + inep(130),
        "Faça cromatografia de tinta de canetas hidrocor ou de pigmentos de folhas (com álcool) em papel de filtro e discuta a ordem das manchas.",
        "Os pigmentos de pimentões e tomates (carotenoides) são usados como corantes naturais em alimentos, no lugar de corantes artificiais.",
        recp(*chaves(130), "obj17"),
        fontes(130, DESC_IDX)),
}

salvar(PROVA, F)

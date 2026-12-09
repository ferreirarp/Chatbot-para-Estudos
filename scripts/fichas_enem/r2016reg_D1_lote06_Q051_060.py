#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 51 a 60 (Ciências da Natureza).

Resoluções publicadas registradas em r2016reg_D1_comum.py. Q51, Q53, Q56 e Q60 ficaram sem resolução
específica nas buscas: resolvidas por dois caminhos (regra 8). Contas da Q54, Q58 e Q59 conferidas em Python
(frações exatas na Q59).
"""
from base import cl, mc, salvar
from r2016reg_D1_comum import BIO, FIS, QUI, PROVA, fontes, inep, nota, recs, recsp

F = {
    "51": mc(
        "Em 2003, mais de 20 pessoas morreram no Brasil após ingerir uma suspensão de **sulfato de bário** (contraste de raio X), que é pouquíssimo solúvel em água, mesmo com ácidos. O produto estava contaminado com **carbonato de bário**, solúvel em meio ácido. Um teste simples evitaria a tragédia: tratar a amostra com **HCl**, filtrar os compostos insolúveis de bário e adicionar **H₂SO₄** ao filtrado, observando por 30 minutos.\n\nA pergunta: o que indica a presença de íons bário solúveis?",
        "1) O HCl dissolve o carbonato de bário: BaCO₃ + 2 HCl → BaCl₂ + H₂O + CO₂. Os íons **Ba²⁺** ficam no líquido; o BaSO₄ puro fica retido no filtro.\n\n2) No filtrado, o H₂SO₄ fornece íons sulfato: Ba²⁺ + SO₄²⁻ → **BaSO₄**, que é insolúvel e branco.\n\nSe aparecer um **sólido branco** (precipitado), havia bário solúvel. Resposta **C**.",
        {"A": "A reação de precipitação não é identificada pelo calor; o sinal visível é o sólido.",
         "B": "Cor rosa é típica da fenolftaleína em meio básico; não há indicador no teste.",
         "D": "Gás hidrogênio sairia de ácido com metal, não com íons bário.",
         "E": "Não há como formar gás cloro nessas condições; o cloreto fica em solução."},
        "O sulfato de bário é insolúvel. O que acontece se juntarmos íons bário dissolvidos com íons sulfato?",
        recs(51),
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Precipitação de BaSO₄ como teste de íons bário"),
         cl(QUI, "Transformações Químicas", "Evidências de transformações químicas", "Formação de precipitado"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Caso Celobar: contraste contaminado")],
        "**Objetivo:** reconhecer uma reação de precipitação como teste analítico.\n\n**O que facilita:** o texto diz que o sulfato de bário é insolúvel.\n\n**O que dificulta:** é preciso perceber que o H₂SO₄ adicionado forma de novo o sulfato insolúvel."
        + nota(51, "pela reação: Ba²⁺ (do BaCO₃ dissolvido em HCl) + SO₄²⁻ (do H₂SO₄) forma BaSO₄, sólido branco e insolúvel",
               "eliminação: o teste não usa indicador (B), não envolve metal com ácido (D) nem oxidação de cloreto (E), e o calor (A) não é o sinal observado durante 30 minutos; sobra C")
        + inep(51),
        "Faça a demonstração com cloreto de bário e sulfato de sódio (em pequena escala e com cuidado) e mostre o precipitado branco.",
        "O caso Celobar é estudado até hoje como exemplo da importância do controle de qualidade de medicamentos.",
        recsp(51),
        fontes(51)),
    "52": mc(
        "O **bombicol**, feromônio da mariposa do bicho-da-seda, é um álcool de cadeia longa com **duas ligações duplas C=C** no meio da cadeia (uma desenhada em cis e outra em trans). Quadro de feromônios: *Sitophilus* (cetona com dois carbonos com quatro ligantes diferentes, sem dupla C=C); *Migdolus* (amida com dois carbonos com quatro ligantes diferentes); *Anthonomus rubi* (álcool com duplas em carbonos terminais com dois ligantes iguais); *Grapholita molesta* (álcool saturado de cadeia linear); *Scrobipalpuloides absoluta* (acetato de cadeia longa com **três duplas C=C** no meio da cadeia).\n\nA pergunta: que feromônio tem o mesmo tipo de estereoisomeria do bombicol?",
        "Cada carbono das duplas do bombicol está ligado a um H e a um pedaço da cadeia: ligantes **diferentes** em cada carbono da dupla. Isso permite **isomeria geométrica (cis-trans)**.\n\nNo quadro, só o feromônio de ***Scrobipalpuloides absoluta*** tem duplas no meio da cadeia com H e cadeia em cada carbono, desenhadas em cis e trans: também tem isomeria geométrica. Resposta **E**.",
        {"A": "O feromônio do *Sitophilus* tem carbonos quirais (isomeria **óptica**), não duplas C=C com isomeria cis-trans.",
         "B": "O de *Migdolus* também tem carbonos quirais (isomeria óptica); a dupla é C=O, que não dá cis-trans.",
         "C": "As duplas do *Anthonomus* estão em carbonos com dois ligantes iguais (dois CH₃ ou dois H), o que impede a isomeria cis-trans.",
         "D": "O de *Grapholita* é um álcool saturado, sem dupla nem carbono quiral: não tem estereoisomeria."},
        "Olhe para as duplas do bombicol: cada carbono da dupla tem dois ligantes iguais ou diferentes? Procure a mesma situação no quadro.",
        recs(52),
        [cl(QUI, "Compostos de Carbono", "Características gerais dos compostos orgânicos", "Isomeria geométrica (cis-trans) em feromônios"),
         cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Feromônios no controle biológico de pragas")],
        "**Objetivo:** reconhecer a condição para isomeria geométrica.\n\n**O que facilita:** o bombicol e a alternativa E têm o mesmo \"desenho\" de cadeia longa com duplas.\n\n**O que dificulta:** A e B têm estereoisomeria (óptica), o que pode confundir quem não distingue os tipos."
        + nota(52) + inep(52),
        "Use modelos moleculares (ou palitos e massinha) para montar o but-2-eno cis e trans e mostrar que não se convertem sem quebrar a ligação.",
        "Armadilhas com feromônios são usadas no Brasil para monitorar pragas como a traça-do-tomateiro, reduzindo o uso de inseticidas.",
        recsp(52),
        fontes(52)),
    "53": mc(
        "Esquema da produção de etanol de milho: o milho entra num tanque de **hidrólise**; o produto vai para a **fermentação**, onde se adiciona **levedura**; saem CO₂, etanol e água.\n\nA pergunta: por que a etapa de hidrólise é fundamental?",
        "O milho guarda energia como **amido**, um polímero grande que a levedura não consegue fermentar diretamente. A hidrólise quebra o amido em **glicose** (açúcar simples), que a levedura transforma em etanol e CO₂. Resposta **D**: **o amido é transformado em substratos utilizáveis pela levedura**.",
        {"A": "A hidrólise quebra moléculas; não junta glicose em sacarose (que, aliás, não vem do amido).",
         "B": "As enzimas do processo vêm de fora (ou de malte); a planta colhida não tem enzimas a \"ativar\" para isso.",
         "C": "Maceração não aparece no esquema, e a hidrólise não é para solubilizar, e sim para quebrar o amido.",
         "E": "A hidrólise não padroniza grãos; ela transforma o amido."},
        "A levedura come açúcar simples. O milho tem açúcar simples ou amido?",
        recs(53),
        [cl(QUI, "Compostos de Carbono", "Amido, glicogênio e celulose", "Hidrólise do amido em glicose"),
         cl(QUI, "Compostos de Carbono", "Fermentação", "Fermentação alcoólica para etanol de milho")],
        "**Objetivo:** entender por que o amido precisa ser hidrolisado antes da fermentação.\n\n**O que facilita:** a etapa de fermentação com levedura logo depois.\n\n**O que dificulta:** A cita glicose e sacarose e confunde quem não lembra o que é o amido."
        + nota(53, "pela bioquímica: amido é polímero de glicose; hidrólise o quebra em glicose, que a levedura fermenta",
               "pelo esquema: a hidrólise vem antes da fermentação e a levedura só entra depois, logo a hidrólise prepara o substrato para ela; nenhuma outra alternativa descreve essa preparação")
        + inep(53),
        "Mostre o teste do iodo: solução de amido fica azul; depois de adicionar saliva (amilase) e esperar, a cor some porque o amido foi quebrado.",
        "A produção de etanol de milho cresceu muito no Centro-Oeste brasileiro na última década, ao lado do etanol de cana.",
        recsp(53),
        fontes(53)),
    "54": mc(
        "Usina à beira de um rio (água a 25 °C), usando a água só para refrigeração. Opera com **1,0 MW** de potência elétrica e dissipa **o dobro** disso (2,0 MW) como calor no arrefecimento. A água só pode voltar ao rio com aumento de no máximo **3 °C**. Calor específico da água: 4 kJ/(kg·°C).\n\nA pergunta: qual o fluxo mínimo de água, em kg/s?",
        "O calor dissipado por segundo é **2,0 MW = 2 000 000 J/s**. Cada kg de água que esquenta 3 °C absorve Q = m·c·ΔT = 1 × 4 000 × 3 = 12 000 J.\n\nFluxo = 2 000 000 ÷ 12 000 ≈ **167 kg/s**. Resposta **C**.",
        {"A": "41,7 kg/s sai de 1 000 000 ÷ (4 000 × 6): usa a potência elétrica (1 MW) e dobra o ΔT; não é um engano natural, e o valor é 4 vezes menor que o correto.",
         "B": "83,3 kg/s = 1 000 000 ÷ (4 000 × 3): usa a potência elétrica (1 MW) em vez da dissipada (2 MW).",
         "D": "250 kg/s = 3 000 000 ÷ (4 000 × 3): soma 1 MW + 2 MW, como se toda a potência virasse calor na água.",
         "E": "500 kg/s = 2 000 000 ÷ (4 000 × 1): esquece de multiplicar pelo ΔT de 3 °C."},
        "Quanto calor por segundo vai para a água? Quanto calor 1 kg de água absorve ao esquentar 3 °C?",
        recs(54),
        [cl(FIS, "O calor e os fenômenos térmicos", "Capacidade calorífica e calor específico", "Fluxo de água de refrigeração: P = (m/t)·c·ΔT"),
         cl(FIS, "O calor e os fenômenos térmicos", "Máquinas térmicas", "Calor rejeitado por usina e poluição térmica")],
        "**Objetivo:** aplicar Q = m·c·ΔT a um fluxo contínuo (potência).\n\n**O que facilita:** os dados estão prontos.\n\n**O que dificulta:** usar a potência certa (a **dissipada**, 2 MW). Quem usa a elétrica (1 MW) cai em **B**; quem soma as duas cai em **D**."
        + nota(54) + inep(54),
        "Discuta a poluição térmica: por que água mais quente tem menos oxigênio dissolvido e o que isso faz com os peixes.",
        "A Resolução Conama 430/2011, citada na questão, continua sendo a norma que fixa os limites de lançamento de efluentes, inclusive de temperatura.",
        recsp(54),
        fontes(54)),
    "55": mc(
        "Figura 1: intensidade sonora (dB) de um alto-falante medida por um microfone a 3, 25, 51 e 60 mm, em função da frequência (20 Hz a 20 kHz). Nas frequências baixas, a curva de 3 mm está mais alta (cerca de +14 dB) e a de 60 mm mais baixa (cerca de −5 a −9 dB); a partir de uns 2 kHz as curvas se juntam. Figura 2: faixas do espectro: subgrave 20-63 Hz, **grave 63-250 Hz**, média baixa 250-640 Hz, média 640 Hz-2,5 kHz, média alta 2,5-5 kHz, aguda 5-20 kHz.\n\nA pergunta: como a intensidade percebida é afetada pelo aumento da distância?",
        "Leia a Figura 1 entre 63 e 250 Hz (graves): a curva de 3 mm está no alto e as de 25, 51 e 60 mm vão ficando cada vez mais baixas. Logo, ao afastar o microfone, a intensidade **diminui nas frequências graves**. Nas altas frequências as curvas coincidem (quase não muda). Resposta **C**.",
        {"A": "Nas médias as curvas se aproximam ou diminuem; não aumentam com a distância.",
         "B": "Nas agudas (acima de 5 kHz) as quatro curvas são praticamente a mesma: a distância quase não altera.",
         "D": "Na média alta (2,5-5 kHz) as curvas também se sobrepõem.",
         "E": "Na média baixa (250-640 Hz) a curva de 3 mm continua acima das outras: a intensidade diminui com a distância, não aumenta."},
        "Ache no gráfico a faixa de 63 a 250 Hz. A curva de 3 mm está acima ou abaixo da de 60 mm?",
        recs(55),
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Pulsos e ondas", "Intensidade sonora (dB) e distância da fonte"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura de gráfico em escala logarítmica")],
        "**Objetivo:** cruzar dois gráficos para tirar uma conclusão.\n\n**O que facilita:** a separação clara das curvas à esquerda do gráfico.\n\n**O que dificulta:** o eixo de frequência é logarítmico e é preciso localizar cada faixa da Figura 2 na Figura 1."
        + nota(55) + inep(55),
        "Use um aplicativo de decibelímetro e uma caixa de som tocando um tom grave e um agudo; meça a 5 cm e a 50 cm e compare.",
        "Fones de ouvido e caixas de som portáteis anunciam \"reforço de graves\" justamente porque os graves perdem intensidade com mais facilidade.",
        recsp(55),
        fontes(55)),
    "56": mc(
        "As proteínas de uma célula eucariótica têm **peptídeos sinais**, sequências que as endereçam para a organela certa. Um pesquisador quer usar uma nanopartícula para levar a uma célula cancerosa uma proteína que **bloqueia o ciclo de Krebs**, cortando a energia da célula.\n\nA pergunta: a proteína deve ter peptídeo sinal para qual organela?",
        "O **ciclo de Krebs** ocorre na matriz da **mitocôndria**. Para bloqueá-lo, a proteína precisa chegar lá: deve ter o endereço da mitocôndria. Resposta **B**.",
        {"A": "No núcleo ficam o DNA e a transcrição; não há ciclo de Krebs.",
         "C": "O peroxissomo faz oxidação de ácidos graxos e degrada H₂O₂, mas não realiza o ciclo de Krebs.",
         "D": "O complexo golgiense modifica e empacota proteínas; não produz energia.",
         "E": "O retículo endoplasmático sintetiza proteínas e lipídios; não faz o ciclo de Krebs."},
        "Em que organela acontece a respiração celular (e o ciclo de Krebs)?",
        recs(56),
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Ciclo de Krebs na matriz mitocondrial"),
         cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Endereçamento de proteínas por peptídeo sinal")],
        "**Objetivo:** localizar uma etapa do metabolismo na célula.\n\n**O que facilita:** saber que mitocôndria = respiração.\n\n**O que dificulta:** o texto fala de \"peptídeo sinal\" e \"nanopartícula\", termos que assustam, mas a questão pede só onde ocorre o ciclo de Krebs."
        + nota(56, "pela localização: o ciclo de Krebs ocorre na matriz mitocondrial, então a proteína deve ser endereçada à mitocôndria",
               "pelo objetivo do pesquisador: \"cortar o aporte energético\" da célula exige atingir a organela da respiração aeróbica, a mitocôndria; nenhuma das outras organelas produz a maior parte do ATP")
        + inep(56),
        "Monte com a turma um \"mapa da célula\" com o endereço de cada processo (glicólise, Krebs, cadeia respiratória, síntese de proteínas).",
        "Pesquisas sobre o metabolismo de células tumorais (efeito Warburg) buscam justamente alvos energéticos para novos tratamentos.",
        recsp(56),
        fontes(56)),
    "57": mc(
        "O morcego emite pulsos curtos de ultrassom e detecta os ecos: pelo tempo de retorno e pelas pequenas variações de frequência e intensidade, sabe o tamanho, a posição e o movimento das presas. Situação: uma **mariposa se afasta** em movimento retilíneo uniforme de um morcego parado.\n\nA pergunta: que alterações nos pulsos indicam a distância e a velocidade da mariposa?",
        "Com a mariposa se afastando: (1) o som percorre caminho maior e se espalha mais: **intensidade diminuída**; (2) o eco leva mais tempo para voltar: **tempo de retorno aumentado**; (3) efeito Doppler com fonte (o eco refletido) se afastando: **frequência percebida diminuída**. Resposta **A**.",
        {"B": "Intensidade aumentada e tempo diminuído valeriam para uma mariposa se aproximando.",
         "C": "Tempo diminuído e frequência aumentada também são de aproximação.",
         "D": "A frequência aumentada contraria o efeito Doppler no afastamento.",
         "E": "Intensidade aumentada e frequência aumentada contrariam o afastamento."},
        "Pense nos três efeitos separadamente: quanto mais longe, o eco chega mais forte ou mais fraco? Mais cedo ou mais tarde? E a frequência, num afastamento?",
        recs(57),
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Ecolocalização e efeito Doppler no afastamento"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e comprimento de onda", "Tempo de eco e distância")],
        "**Objetivo:** aplicar eco e efeito Doppler a um caso de afastamento.\n\n**O que facilita:** cada um dos três efeitos é intuitivo.\n\n**O que dificulta:** combinar os três sem trocar nenhum; D atrai quem acerta intensidade e tempo mas inverte o Doppler."
        + nota(57) + inep(57),
        "Relacione com o sonar dos navios e o sensor de estacionamento dos carros, que medem distância pelo tempo do eco.",
        "Pesquisadores estudam a ecolocalização de morcegos para melhorar sensores de robôs e de carros autônomos.",
        recsp(57),
        fontes(57)),
    "58": mc(
        "Rendimento molar: R = (n produto ÷ n reagente limitante) × 100. Reação: CH₃Br + NaOH → CH₃OH + NaBr (1:1:1:1). Massas molares: H = 1, C = 12, O = 16, Na = 23, Br = 80. Foram obtidos **32 g de metanol** a partir de **142,5 g de CH₃Br** e **80 g de NaOH**.\n\nA pergunta: qual o rendimento molar, aproximadamente?",
        "**1) Mols:** CH₃Br = 12 + 3 + 80 = 95 g/mol → 142,5 ÷ 95 = **1,5 mol**. NaOH = 40 g/mol → 80 ÷ 40 = **2 mol**. CH₃OH = 32 g/mol → 32 ÷ 32 = **1 mol**.\n\n**2) Limitante:** a proporção é 1:1, e há menos CH₃Br (1,5 mol). Ele limita: no máximo 1,5 mol de metanol.\n\n**3) Rendimento:** 1 ÷ 1,5 × 100 ≈ **67%**. Resposta **D**.",
        {"A": "22% ≈ 32 ÷ 142,5: divide **massas** (metanol ÷ brometo), sem passar para mols.",
         "B": "40% = 32 ÷ 80: divide a massa de metanol pela massa de NaOH.",
         "C": "50% = 1 ÷ 2: usa o NaOH como limitante, mas ele está em excesso.",
         "E": "75% = 1,5 ÷ 2: compara os mols dos dois reagentes entre si, sem usar o produto."},
        "Converta tudo para mol primeiro. Qual reagente acaba antes?",
        recs(58),
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Reagente limitante e rendimento molar"),
         cl(QUI, "Representação das transformações químicas", "Grandezas Químicas: massa, volume, mol, massa molar, constante de Avogadro", "Conversão de massa em mol")],
        "**Objetivo:** identificar o reagente limitante e calcular o rendimento.\n\n**O que facilita:** a fórmula do rendimento é dada.\n\n**O que dificulta:** escolher o limitante. Quem usa o NaOH (o maior número de mols) cai em **C** (50%)."
        + nota(58) + inep(58),
        "Use uma analogia de sanduíches (pães e fatias de queijo) para mostrar o reagente limitante antes de fazer a conta química.",
        "A química verde busca reações com rendimento alto e pouco resíduo, reduzindo custo e impacto ambiental na indústria.",
        recsp(58),
        fontes(58)),
    "59": mc(
        "Resistores desenhados a lápis (grafite) obedecem à Lei de Ohm. Um estudante desenhou um sorvete de casquinha: entre os pontos **A** e **B** há dois traços, um arco de **5 kΩ** (a bola do sorvete) e uma linha de **20 kΩ**; da casquinha, A–C vale **10 kΩ** e B–C vale **10 kΩ**. Ele mediu R_AB (entre A e B) e depois R_BC (entre B e C).\n\nA pergunta: quanto vale R_AB/R_BC?",
        "**R_AB:** entre A e B há três caminhos em paralelo: 5 kΩ, 20 kΩ e A→C→B (10 + 10 = 20 kΩ).\n1/R = 1/5 + 1/20 + 1/20 = 6/20 → **R_AB = 10/3 kΩ**.\n\n**R_BC:** entre B e C há dois caminhos: o direto, 10 kΩ, e B→A→C. De B até A, 5 kΩ e 20 kΩ em paralelo = 4 kΩ; mais 10 kΩ até C = 14 kΩ. Em paralelo: R = 10·14/(10 + 14) = 140/24 → **R_BC = 35/6 kΩ**.\n\n**Razão:** (10/3) ÷ (35/6) = 60/105 = **4/7**. Resposta **B**.",
        {"A": "Razão 1 exigiria R_AB = R_BC, mas o caminho entre A e B tem mais ramos em paralelo, logo R_AB é menor.",
         "C": "Conferimos as simplificações mais comuns (ignorar o ramo da casquinha, ligar tudo em série) e nenhuma dá 10/27; o valor é menor que a razão correta, mas não identificamos a origem.",
         "D": "Também não identificamos erro comum que dê 14/81 (conferimos as mesmas simplificações da alternativa C).",
         "E": "4/81 é muito menor que qualquer combinação plausível dos resistores; não identificamos a origem."},
        "Para R_AB, desenhe só os caminhos que ligam A a B (são três). Para R_BC, faça o mesmo de B até C (são dois).",
        recs(59),
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Resistência equivalente em associações mistas"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Resistência elétrica e resistividade", "Resistores de grafite desenhados a lápis")],
        "**Objetivo:** calcular resistências equivalentes entre pares diferentes de pontos do mesmo circuito.\n\n**O que facilita:** os valores são simples (5, 10, 20).\n\n**O que dificulta:** perceber que, entre A e B, o caminho pela casquinha (A–C–B) também está em paralelo. Quem esquece esse ramo obtém R_AB = 4 kΩ e razão 24/35, que não está entre as alternativas."
        + nota(59) + inep(59),
        "Faça o experimento: desenhe traços com lápis 6B num papel e meça com multímetro; compare traços curtos e longos, finos e grossos.",
        "Circuitos desenhados com tinta condutiva e grafite são usados em oficinas de robótica e eletrônica nas escolas.",
        recsp(59),
        fontes(59)),
    "60": mc(
        "O **carvão ativado** tem alto teor de carbono e é usado para remover compostos orgânicos voláteis, como o **benzeno**, por **adsorção**: interações intermoleculares entre a superfície do carvão e o benzeno.\n\nA pergunta: que interação se forma entre o carvão e o benzeno?",
        "O carvão (carbono) e o benzeno (C₆H₆, simétrico) são **apolares**. Entre moléculas apolares só há as forças de **dipolo induzido – dipolo induzido** (forças de London). Resposta **D**.",
        {"A": "Ligações dissulfeto (S–S) são covalentes, aparecem em proteínas e exigem enxofre.",
         "B": "O texto diz que são interações **intermoleculares**, não ligações covalentes (químicas).",
         "C": "Ligação de hidrogênio exige H ligado a F, O ou N; o benzeno não tem isso.",
         "E": "Dipolo permanente exige moléculas polares; carvão e benzeno são apolares."},
        "O benzeno é polar ou apolar? E o carbono do carvão? Que força existe entre duas moléculas apolares?",
        recs(60),
        [cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Adsorção de benzeno em carvão ativado: forças de London"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "Remoção de compostos orgânicos voláteis")],
        "**Objetivo:** identificar o tipo de força intermolecular entre espécies apolares.\n\n**O que facilita:** o texto já diz que são interações intermoleculares, o que elimina A e B.\n\n**O que dificulta:** C atrai quem associa \"interação forte\" a ligação de hidrogênio."
        + nota(60, "pela polaridade: carbono e benzeno são apolares, e entre espécies apolares a única força intermolecular é dipolo induzido – dipolo induzido",
               "eliminação: A e B são ligações covalentes (o texto fala em intermoleculares); C exige H ligado a F, O ou N; E exige dipolo permanente; sobra D")
        + inep(60),
        "Mostre um filtro de água com carvão ativado e discuta por que a área superficial enorme do carvão importa para a adsorção.",
        "Máscaras e filtros com carvão ativado são usados para reduzir odores e vapores orgânicos em ambientes de trabalho.",
        recsp(60),
        fontes(60)),
}

salvar(PROVA, F)

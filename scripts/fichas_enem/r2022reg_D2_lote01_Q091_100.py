#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 91 a 100."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
PE = "https://www.preparaenem.com/enem/enem-2022-questao-{n}-prova-azul.htm"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2022-d2/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/segundo-dia/{s}/"
PROVA_PDF = "https://fisica.net/enem/provas/2022/ENEM-2022-PROVA-DIA-02-azul.pdf"

SLUG = {
    91: "esse-procedimento-de-remediacao-de-aguas-subterraneas-baseia-se-em-reacoes-de",
    92: "uma-medida-profilatica-comum-essas-duas-doencas-e-oa",
    94: "o-descarte-dos-conjuntos-1-e-2-resultara-respectivamente-em",
    97: "considerando-diferenca-de-massa-mencionada-entre-os-dois-isotopos-que-tipo-de-procedimento-altern",
    100: "o-resultado-que-eles-obtiveram-foi-de",
}
for n in range(91, 101):
    novo(f"pe{n}", f"Questão {n} do ENEM 2022, prova azul: resolução (Prepara Enem / Sistema Poliedro)", PE.format(n=n), "comentario")
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
for n in (91, 92, 97, 100):
    novo(f"ass{n}", f"Questão {n}, caderno azul do ENEM 2022 (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("prova22", "Caderno azul do 2º dia do ENEM 2022 (PDF da prova)", PROVA_PDF, "dados")
novo("agatha_fis22", "Física no ENEM 2022: questões resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2022.php", "comentario")
novo("agatha_qui22", "Química no ENEM 2022: questões (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2022.php", "comentario")
novo("profez92", "Questão sobre filariose e leishmaniose, ENEM 2022 (Profez)", "https://profez.com.br/questoes-enem/2022/biologia/de-acordo-com-a-organizacao-mundial-da-saude-a-filariose-e-a-leishmaniose-sao-consideradas", "comentario")
novo("infoescola_uranio", "Enriquecimento de urânio (InfoEscola)", "https://www.infoescola.com/quimica/enriquecimento-de-uranio/", "artigo")
novo("terapia_genica", "Terapia genética (espelho da Wikipédia em português)", "https://classicistranieri.com/pt/t/e/r/Terapia_gen%C3%A9tica.html", "wikipedia")
novo("scielo_tg", "Terapia gênica: o que é, o que não é e o que será (Estudos Avançados, SciELO)", "https://www.scielo.br/j/ea/a/nmhVC8mrYSr9v68gRYRsPBS/", "artigo")
novo("ufrgs_tg", "Terapia gênica avança no Brasil e traz novas possibilidades para pacientes com doenças raras (Jornal da UFRGS)", "https://www.ufrgs.br/jornal/terapia-genica-avanca-no-brasil-e-traz-novas-possibilidades-de-tratamento-para-pacientes-com-doencas-raras/", "artigo")


def fontes(n, *extra):
    f = [PE.format(n=n)]
    if n in SLUG:
        f.append(DESC.format(s=SLUG[n]))
    if n in (91, 92, 97, 100):
        f.append(ASS.format(n=n))
    return tuple(f) + extra


F = {
    "91": mc(
        "O texto descreve a limpeza de águas subterrâneas contaminadas com **tricloroeteno (TCE)**, um solvente que forma uma camada densa no fundo do aquífero. Injeta-se **persulfato (S₂O₈²⁻)**, que, em contato com minerais de Fe(III), vira o **radical sulfato (•SO₄⁻)**. O esquema mostra o TCE sendo transformado, passo a passo, em ácido dicloroacético, ácido oxálico, ácido fórmico e, no fim, **H₂O, CO₂ e Cl⁻**.\n\nA pergunta: em que tipo de reação esse processo se baseia?",
        "Compare o carbono no começo e no fim. No TCE (C₂HCl₃), o carbono está ligado a cloros, mas ainda pode perder elétrons; no fim, vira **CO₂**, a forma mais oxidada do carbono. Ao mesmo tempo, os cloros saem como **Cl⁻** e o radical •SO₄⁻ (forte oxidante) **recebe elétrons** e vira sulfato.\n\nUma espécie perde elétrons (o poluente, que se **oxida**) e outra ganha (o radical sulfato, que se **reduz**): é **oxirredução**. Resposta **A**.\n\nEsse tipo de tratamento é chamado de **processo oxidativo avançado**: radicais muito reativos \"queimam\" a molécula orgânica até CO₂ e água.",
        {"B": "Em substituição, um átomo ou grupo troca de lugar com outro e o esqueleto da molécula fica. Aqui o esqueleto do TCE é **destruído** até CO₂, e há transferência de elétrons para o oxidante.",
         "C": "Precipitação seria a formação de um sólido insolúvel. Os produtos finais (H₂O, CO₂, Cl⁻) são solúveis ou gasosos; o poluente não é retirado como sólido.",
         "D": "Desidratação é a perda de água de uma molécula. No esquema, a água aparece como **produto final** da oxidação, não como algo retirado do TCE.",
         "E": "Neutralização é ácido + base formando sal e água. O persulfato não é base, e os ácidos que aparecem no esquema (dicloroacético, oxálico, fórmico) são intermediários que continuam sendo oxidados."},
        "Quando um composto orgânico termina como **CO₂ e H₂O**, o carbono foi **oxidado**: procure oxirredução.",
        [rec("ass91", "correta", "Plataforma Assaad"), rec("desc91", "analise", "Descomplica"), rec("pe91", "dica", "Prepara Enem / Sistema Poliedro")],
        [cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Oxidação do tricloroeteno por radical sulfato (processo oxidativo avançado)"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Remediação de águas subterrâneas contaminadas por solvente clorado")],
        "**Objetivo:** reconhecer uma oxirredução num esquema de degradação de poluente.\n\n**O que facilita:** o produto final CO₂ é pista forte de oxidação, e o persulfato é um oxidante conhecido.\n\n**O que dificulta:** o esquema é carregado (radicais, várias estruturas). Quem se prende à troca de Cl por O nas estruturas pode marcar substituição (B).\n\n**Dados do INEP:** H27 (avaliar propostas de intervenção no ambiente); difícil.",
        "Mostre o esquema e peça que os alunos calculem o número de oxidação médio do carbono no TCE (+1) e no CO₂ (+4). A conta deixa claro quem perdeu elétrons. Depois compare com outros processos oxidativos: água oxigenada, ozônio, reagente de Fenton.",
        "Áreas industriais contaminadas por solventes clorados existem em várias cidades brasileiras; a remediação química no próprio local (sem escavar o solo) é uma das técnicas usadas pelas agências ambientais.",
        recp("ass91", "desc91", "agatha_qui22"),
        fontes(91)),
    "92": mc(
        "A Organização Mundial da Saúde considera a **filariose** e a **leishmaniose** doenças tropicais importantes.\n\nA pergunta: que medida de prevenção serve para **as duas**?",
        "Veja como cada uma é transmitida:\n- **Filariose** (elefantíase): verme *Wuchereria bancrofti*, transmitido pela picada do mosquito **Culex** (pernilongo).\n- **Leishmaniose**: protozoário *Leishmania*, transmitido pela picada do **mosquito-palha** (flebotomíneo).\n\nO ponto em comum é a transmissão por **inseto vetor**. Combater esses insetos (eliminar criadouros, telas, repelentes, inseticidas) previne as duas. Resposta **D**.",
        {"A": "Incinerar lixo orgânico pode reduzir criadouros do mosquito-palha, mas não atinge o Culex, que se cria em água parada e suja. Não é a medida comum às duas.",
         "B": "Rede de esgoto reduz criadouros do Culex (filariose), mas o mosquito-palha se cria em matéria orgânica no solo, não no esgoto. Serve para uma só.",
         "C": "Vermífugo age contra vermes intestinais. A leishmaniose é causada por protozoário, e a filária vive no sistema linfático; vermífugo não previne a transmissão.",
         "E": "Carne bem cozida previne teníase e cisticercose. Nenhuma das duas doenças é transmitida pela carne."},
        "Ao comparar duas doenças, pergunte: **como cada uma chega ao corpo?** O que for igual nas duas indica a prevenção comum.",
        [rec("desc92", "correta", "Descomplica"), rec("ass92", "B", "Plataforma Assaad"), rec("profez92", "analise", "Profez")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Filariose e leishmaniose: transmissão por insetos vetores"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Parasitismo e vetores")],
        "**Objetivo:** identificar a profilaxia comum a duas doenças com agentes diferentes.\n\n**O que facilita:** as duas são clássicas \"doenças de mosquito\".\n\n**O que dificulta:** a leishmaniose é menos lembrada como doença transmitida por inseto, e B (esgoto) atrai quem só pensa na filariose.\n\n**Dados do INEP:** H30 (avaliar propostas para preservar a saúde individual ou coletiva); difícil.",
        "Monte com a turma um quadro: doença, agente, vetor, criadouro do vetor, prevenção. Inclua dengue, malária, doença de Chagas, filariose e leishmaniose. As colunas \"vetor\" e \"criadouro\" mostram por que esgoto ajuda numas e não noutras.",
        "A leishmaniose visceral se espalhou para áreas urbanas no Brasil, e o cão é o principal reservatório na cidade; as campanhas incluem coleiras repelentes e controle do mosquito-palha.",
        recp("desc92", "profez92"),
        fontes(92)),
    "93": mc(
        "O Parque Solar Lapa (BA) tem potência instalada de **150 MW**. Dados: a luz do Sol chega com **1 500 W por metro quadrado** (irradiância) e os painéis convertem **20%** dessa energia em eletricidade.\n\nA pergunta: qual é, aproximadamente, a área total de painéis?",
        "Cada m² recebe 1 500 W, mas só 20% vira eletricidade:\n\npotência útil por m² = 0,20 × 1 500 = **300 W/m²**\n\nPara 150 MW = 150 000 000 W:\n\nárea = 150 000 000 ÷ 300 = **500 000 m²**. Resposta **B**.",
        {"A": "1 000 000 m² sai de usar o número **300** (da energia anual, 300 GWh) como se fosse a potência em MW: 300 000 000 ÷ 300 = 1 000 000. A potência do parque é 150 MW.",
         "C": "250 000 m² é a área de **uma** usina (75 MW ÷ 300 W/m²). O parque tem duas.",
         "D": "100 000 m² é o que se obtém **esquecendo a eficiência**: 150 000 000 ÷ 1 500. Isso valeria para painéis que aproveitassem 100% da luz.",
         "E": "20 000 m² sai de **multiplicar** pela eficiência em vez de dividir: 150 000 000 × 0,20 ÷ 1 500. Painel menos eficiente precisa de **mais** área, não de menos."},
        "Irradiância é potência **por área** (W/m²). Multiplique pela eficiência para saber quanto vira eletricidade em cada m²; depois divida a potência total por esse valor.",
        [rec("pe93", "correta", "Prepara Enem / Sistema Poliedro"), rec("agatha_fis22", "analise", "Projeto Agatha")],
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Potência solar: irradiância, eficiência e área de painéis"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Noções de ordem de grandeza", "Conversão de MW para W e estimativa de área")],
        "**Objetivo:** relacionar potência, irradiância (potência por área) e rendimento.\n\n**O que facilita:** a conta é curta.\n\n**O que dificulta:** o texto traz dados que não são usados (300 GWh por ano) e a potência de cada usina (75 MW), que levam a A e C. O papel da eficiência também confunde (D e E, contas conferidas).\n\n**Dados do INEP:** H23 (avaliar métodos de geração de energia); difícil.",
        "Peça aos alunos que estimem a área de painéis necessária para abastecer a escola: consumo mensal na conta de luz ÷ (horas de sol por mês) dá a potência média; depois use irradiância e eficiência. Compare com a área do telhado.",
        "A energia solar é a fonte que mais cresce na matriz elétrica brasileira; grandes parques no Nordeste e painéis em telhados (geração distribuída) já somam dezenas de gigawatts.",
        recp("pe93", "agatha_fis22"),
        fontes(93, PROVA_PDF)),
    "94": mc(
        "Um quadro lista substâncias que **não podem ser misturadas**:\n- ácidos minerais fortes concentrados × bases fortes, **cianetos**, hipoclorito → reação energética, explosão, oxidante forte e **produto tóxico**;\n- **ácido nítrico concentrado** × **matéria orgânica** → reação energética, explosão e produto tóxico.\n\nForam descartados juntos: (1) **ácido clorídrico + cianeto de potássio**; (2) **ácido nítrico + sacarose** (açúcar).\n\nA pergunta: o que acontece em (1) e em (2)?",
        "**(1)** Ácido forte + sal de ácido fraco libera o ácido fraco:\n\nHCl + KCN → KCl + **HCN**\n\nO HCN (gás cianídrico) é volátil e **muito tóxico**: há **liberação de gás tóxico**.\n\n**(2)** O ácido nítrico concentrado é um **oxidante forte**, e a sacarose é matéria orgânica, que se oxida com facilidade. O resultado é uma **reação oxidativa forte**, que pode ser violenta.\n\nResposta **A**.",
        {"B": "Inverte a ordem: a reação oxidativa é a do ácido nítrico com a sacarose (2), e o gás tóxico vem do cianeto (1).",
         "C": "O sal formado em (1) é o KCl, que não é tóxico. O perigo está no HCN, um gás.",
         "D": "Acerta (1), mas em (2) o destaque é a **reação de oxidação** da matéria orgânica pelo ácido nítrico; \"liberação de gás oxidante\" não descreve o que o quadro aponta para esse par (reação energética, explosão).",
         "E": "Erra as duas: em (1) o produto perigoso é gás (HCN), não sal; em (2) o que ocorre é a reação oxidativa forte."},
        "Ácido forte + sal de ácido **fraco e volátil** (cianeto, sulfeto, carbonato) → libera o ácido fraco como **gás**. HCN, H₂S e CO₂ são os exemplos clássicos.",
        [rec("desc94", "correta", "Descomplica"), rec("pe94", "analise", "Prepara Enem / Sistema Poliedro"), rec("agatha_qui22", "dica", "Projeto Agatha")],
        [cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Ácido forte deslocando ácido fraco volátil (HCN) de seu sal"),
         cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Ácido nítrico concentrado como oxidante de matéria orgânica"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química no cotidiano", "Incompatibilidade química no armazenamento e descarte")],
        "**Objetivo:** prever o produto de misturas incompatíveis a partir de propriedades de ácidos e sais.\n\n**O que facilita:** o quadro já sugere \"produto tóxico\" e \"oxidante\".\n\n**O que dificulta:** os riscos do quadro são genéricos e servem para várias alternativas; é preciso saber **qual** produto se forma em cada caso. A questão foi uma das mais difíceis da prova.\n\n**Dados do INEP:** H27 (avaliar propostas de intervenção no ambiente / riscos); dificílima.",
        "Use a regra \"ácido forte desloca ácido fraco\" com uma demonstração segura: vinagre ou ácido diluído + bicarbonato libera CO₂. Explique que com cianeto o mesmo princípio libera HCN, por isso a mistura é proibida no laboratório.",
        "Normas de segurança de laboratórios e hospitais exigem separar ácidos de cianetos e oxidantes de matéria orgânica; acidentes com descarte inadequado de produtos químicos ainda são registrados em indústrias.",
        recp("desc94", "agatha_qui22"),
        fontes(94)),
    "95": mc(
        "Um fio vertical leva corrente **i para cima**. Em três pontos (A, B e C), à mesma distância do fio, num plano horizontal, foram colocadas bússolas. As alternativas mostram as agulhas em cinco arranjos.\n\nA pergunta: considerando só o campo magnético da corrente, como ficam as bússolas?",
        "O campo de um fio reto forma **círculos em volta do fio**. O sentido sai da **regra da mão direita**: polegar no sentido da corrente (para cima), os dedos dobrados mostram o campo. Visto **de cima**, o campo gira no **sentido anti-horário**.\n\nA agulha da bússola se alinha **tangente** a esses círculos, com o polo norte no sentido do campo. No ponto de trás (A) o norte aponta para a esquerda; nos pontos da frente (B e C), para a direita. É o arranjo da alternativa **D**.",
        {"A": "As agulhas apontam **para longe do fio** (radialmente), como se o campo saísse do fio. Isso parece o campo elétrico de uma carga, não o campo magnético de uma corrente.",
         "B": "As agulhas apontam **para o fio** (radialmente). O campo magnético de um fio não aponta para ele nem para fora dele; ele **circula** em volta.",
         "C": "As três agulhas estão paralelas, apontando para o mesmo lado, como sob um campo uniforme (o da Terra, por exemplo). O enunciado manda considerar só o campo da corrente, que muda de direção em volta do fio.",
         "E": "As agulhas estão tangentes, mas no sentido **horário** visto de cima: é o que sai ao usar a mão esquerda ou ao pôr o polegar contra o sentido da corrente."},
        "**Mão direita:** polegar = corrente; dedos dobrados = campo. Para fio vertical com corrente para cima, o campo gira anti-horário visto de cima.",
        [rec("pe95", "correta", "Prepara Enem / Sistema Poliedro"), rec("agatha_fis22", "analise", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Campo magnético", "Campo magnético de fio retilíneo: regra da mão direita e experimento de Oersted"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Linhas de campo magnético", "Bússola alinhada tangente às linhas circulares")],
        "**Objetivo:** aplicar a regra da mão direita e saber que a bússola se alinha ao campo.\n\n**O que facilita:** é um experimento clássico (Oersted).\n\n**O que dificulta:** a figura em perspectiva: é preciso imaginar a vista de cima para decidir o sentido em cada ponto. A e B pegam quem pensa em campo radial; E pega quem erra a mão.\n\n**Dados do INEP:** H21 (utilizar leis físicas para interpretar processos naturais ou tecnológicos); difícil.",
        "Refaça o experimento de Oersted: uma pilha, um fio e uma bússola. Ao ligar a corrente, a agulha gira; ao inverter a pilha, gira para o outro lado. Depois espalhe várias bússolas (ou limalha de ferro numa folha atravessada pelo fio) para ver os círculos.",
        "Bússolas de celular (magnetômetros) sofrem interferência de fios com corrente e de ímãs próximos; por isso os aplicativos pedem calibração longe de aparelhos elétricos.",
        recp("pe95", "agatha_fis22"),
        fontes(95)),
    "96": mc(
        "Um quadro mostra o efeito da corrente no corpo: até 10 mA, dor; 10 a 20 mA, contrações maiores; **20 a 100 mA, parada respiratória**; 100 mA a 3 A, fibrilação; acima de 3 A, parada cardíaca. Com a pele **molhada**, a resistência do corpo cai para cerca de **1 kΩ**. Uma pessoa tocou nos pontos A e B de uma associação de **duas baterias de 12 V** e teve parada respiratória.\n\nA pergunta: qual das cinco ligações causou o acidente?",
        "Pela lei de Ohm, i = U ÷ R. Com R = 1 000 Ω, a parada respiratória (20 a 100 mA) exige tensão entre **20 V e 100 V**.\n\nUma bateria só (12 V) dá 12 mA: não basta. É preciso **somar** as duas: 24 V → 24 mA, dentro da faixa.\n\nAs baterias só somam tensões em **série, com o − de uma ligado ao + da outra** (sequência + − + −). É a ligação da alternativa **A**.",
        {"B": "As baterias estão em série mas **em oposição** (+ − − +): uma tensão anula a outra, e a tensão entre A e B fica praticamente zero.",
         "C": "Os dois polos negativos estão ligados a A e os dois positivos a B: é uma associação **em paralelo**. A tensão continua 12 V, e a corrente (12 mA) só causaria dor e contrações.",
         "D": "Também é série **em oposição** (− + + −): as tensões se cancelam.",
         "E": "Paralelo com polos invertidos: o + de uma bateria está ligado ao − da outra nos dois lados, então elas se descarregam uma na outra (curto) em vez de somar tensão entre A e B."},
        "Série a favor (+ − + −) **soma** tensões; série contra **subtrai**; paralelo de baterias iguais **mantém** a tensão de uma.",
        [rec("pe96", "correta", "Prepara Enem / Sistema Poliedro"), rec("agatha_fis22", "analise", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Corrente no corpo humano com pele molhada (1 kΩ)"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Associação de baterias em série e em paralelo"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Representação gráfica de circuitos", "Leitura de polaridade em esquemas de ligação")],
        "**Objetivo:** combinar lei de Ohm, faixa de corrente perigosa e associação de geradores.\n\n**O que facilita:** a conta é simples (24 V ÷ 1 kΩ = 24 mA).\n\n**O que dificulta:** ler a polaridade em cada desenho, especialmente o C, com fios cruzados, e o E, em paralelo invertido.\n\n**Dados do INEP:** H21; difícil.",
        "Com pilhas e um multímetro, mostre na prática: duas pilhas em série a favor (3 V), em oposição (0 V) e em paralelo (1,5 V). Discuta por que tomar choque com a pele molhada é mais perigoso.",
        "Acidentes elétricos com fios partidos após chuvas e com aparelhos usados perto da água (banheiro, piscina) são frequentes; a pele molhada derruba a resistência do corpo e aumenta muito a corrente.",
        recp("pe96", "agatha_fis22"),
        fontes(96)),
    "97": mc(
        "Para usar urânio em reatores é preciso **enriquecê-lo**: aumentar a proporção de urânio-235 (de 0,7% para 3%). Um método usa a **pequena diferença de massa** entre o hexafluoreto de U-235 e o de U-238: o gás passa milhares de vezes por barreiras porosas (efusão).\n\nA pergunta: que outro procedimento aproveita essa diferença de massa?",
        "Se a única diferença entre as moléculas é a **massa**, o método tem de separar por massa. A **centrifugação** faz isso: girando o gás em altíssima velocidade, as moléculas **mais pesadas** (U-238) se concentram na parede e as mais leves (U-235) ficam mais perto do centro. Repetindo em várias centrífugas em sequência (cascata), o U-235 vai sendo concentrado. Resposta **B**.\n\nHoje as ultracentrífugas são o método industrial principal, inclusive no Brasil.",
        {"A": "Peneiração separa sólidos por **tamanho** de grão. Os dois isótopos estão na mesma molécula gasosa (UF₆), de tamanho praticamente igual.",
         "C": "Extração por solvente separa por **solubilidade**, que depende da química da substância. Isótopos do mesmo elemento têm propriedades químicas quase idênticas.",
         "D": "Destilação fracionada separa por **temperatura de ebulição**. A diferença entre os dois hexafluoretos é pequena demais para ser útil.",
         "E": "Separação magnética exige material atraído por ímã. O UF₆ não tem esse comportamento, e os dois isótopos não diferem nisso."},
        "Isótopos têm a **mesma química** e massas diferentes: só métodos que dependem da **massa** (centrifugação, difusão/efusão) conseguem separá-los.",
        [rec("desc97", "correta", "Descomplica"), rec("ass97", "E", "Plataforma Assaad"), rec("infoescola_uranio", "analise")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Centrifugação para enriquecer urânio"),
         cl(QUI, "Transformações Químicas", "Número atômico, número de massa, isótopos, massa atômica", "Isótopos U-235 e U-238: mesma química, massas diferentes"),
         cl(QUI, "Energias Químicas no Cotidiano", "Energia nuclear", "Enriquecimento de combustível nuclear")],
        "**Objetivo:** escolher um método de separação pela propriedade que difere entre os componentes.\n\n**O que facilita:** o texto repete \"diferença de massa\".\n\n**O que dificulta:** destilação fracionada (D) é lembrada como método de \"separar coisas parecidas\".\n\n**Dados do INEP:** H26 (avaliar impactos de tecnologias/processos de produção); difícil.",
        "Faça a tabela \"método × propriedade usada\": filtração/peneiração (tamanho), decantação/centrifugação (densidade/massa), destilação (ebulição), extração (solubilidade), separação magnética (magnetismo). Depois pergunte qual propriedade difere entre isótopos.",
        "O Brasil domina o ciclo do combustível nuclear e enriquece urânio com ultracentrífugas de tecnologia nacional na fábrica da INB, em Resende (RJ), para as usinas de Angra.",
        recp("infoescola_uranio", "desc97"),
        fontes(97)),
    "98": mc(
        "A Anvisa aprovou uma **terapia gênica** para uma doença hereditária da retina causada por **mutação no gene RPE65**. O produto é um **vírus** modificado que carrega uma **cópia normal** desse gene e a entrega às células da retina.\n\nA pergunta: por que a terapia funciona?",
        "A célula doente tem o gene RPE65 com defeito, e por isso não produz a proteína (uma **enzima**) funcional. O vírus leva para dentro da célula uma **cópia correta do gene**. A célula passa a **transcrever e traduzir** essa cópia e a fabricar a **enzima normal**. Ou seja, o produto favorece a **expressão do gene** responsável pela enzima normal. Resposta **E**.",
        {"A": "O **código genético** (a correspondência entre trincas e aminoácidos) é universal e não tem defeito. O problema está num gene específico, e a terapia acrescenta uma cópia boa, não \"corrige o código\".",
         "B": "O RNA ribossômico faz parte da maquinaria de síntese de qualquer proteína e não é alterado pela terapia.",
         "C": "A terapia não **produz mutações**; ela leva uma cópia **normal** do gene, sem o erro.",
         "D": "O produto não traz a proteína pronta para ser liberada; traz o **gene**, e a própria célula passa a fabricar a proteína."},
        "Terapia gênica entrega **gene**, não proteína. O efeito vem depois: gene → RNA mensageiro → proteína.",
        [rec("pe98", "correta", "Prepara Enem / Sistema Poliedro"), rec("terapia_genica", "analise"), rec("scielo_tg", "dica")],
        [cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Terapia gênica com vetor viral (gene RPE65)"),
         cl(BIO, "Moléculas, células e tecidos", "Síntese proteica", "Expressão gênica: do gene inserido à enzima funcional")],
        "**Objetivo:** entender o mecanismo da terapia gênica pelo dogma central (gene → RNA → proteína).\n\n**O que facilita:** o texto diz que foi inserida uma cópia do gene normal.\n\n**O que dificulta:** A usa \"código genético\" de forma errada, e muitos alunos confundem código genético com gene; D atrai quem pensa que o produto já é o remédio pronto.\n\n**Dados do INEP:** H29 (interpretar experimentos ou técnicas que envolvem seres vivos); dificílima.",
        "Use a analogia da receita: o vírus entrega uma **receita** (gene) certa à cozinha (célula), que passa a preparar o prato (enzima). Peça aos alunos que diferenciem gene, código genético, RNA e proteína com exemplos.",
        "Terapias gênicas para doenças raras já são aprovadas no Brasil (retina, atrofia muscular espinhal) e custam milhões de reais por paciente, o que levanta debate sobre acesso pelo SUS.",
        recp("terapia_genica", "scielo_tg", "ufrgs_tg"),
        fontes(98)),
    "99": mc(
        "A **jaqueira**, árvore da Índia e do Sudeste Asiático, foi trazida ao Brasil no período colonial e se adaptou muito bem. O texto diz que a introdução de espécies **exóticas** aumenta o risco de extinção.\n\nA pergunta: por que casos como o da jaqueira reduzem a biodiversidade?",
        "Uma espécie exótica que se adapta bem cresce e se espalha **em áreas de vegetação nativa**, ocupando o espaço, a luz e os nutrientes que seriam das plantas originais. Com o tempo, **substitui parte da flora nativa**, e as espécies que dependiam dela também sofrem. Resposta **A**.\n\nNa Mata Atlântica, a jaqueira forma manchas densas em que quase nenhuma muda nativa consegue crescer.",
        {"B": "A competição pelos frutos não elimina espécies animais; na verdade, muitos animais nativos comem jaca. O problema principal está na **flora** deslocada.",
         "C": "A exótica tende a **reduzir** as relações ecológicas (menos espécies), e não a aumentar as possibilidades de interação.",
         "D": "Nenhuma população se mantém por muito tempo **acima** da capacidade de suporte; ela pode, isso sim, ocupar a capacidade que seria das nativas.",
         "E": "A jaqueira não diminui competição nem facilita a dispersão de nativas; ao atrair os dispersores para seus frutos, pode até reduzir a dispersão das sementes nativas."},
        "Espécie exótica invasora reduz a biodiversidade porque **compete e ocupa o lugar** das nativas.",
        [rec("pe99", "correta", "Prepara Enem / Sistema Poliedro"), rec("planta_exotica", "analise"), rec("din_pop", "D")],
        [cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Espécie exótica invasora: jaqueira na Mata Atlântica"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Competição entre espécie exótica e flora nativa")],
        "**Objetivo:** explicar como espécies exóticas invasoras reduzem a biodiversidade.\n\n**O que facilita:** A é a explicação mais direta.\n\n**O que dificulta:** alternativas com termos técnicos (nicho, capacidade de suporte) parecem mais \"científicas\" e atraem quem não lê com atenção.\n\n**Dados do INEP:** H28 (associar características adaptativas dos organismos ao modo de vida); mediana.",
        "Peça aos alunos que listem espécies exóticas que conhecem (jaqueira, eucalipto, pínus, mexilhão-dourado, javali, caramujo-africano) e pesquisem o impacto de cada uma. Discuta a diferença entre exótica e **invasora**.",
        "Parques como a Floresta da Tijuca (RJ) fazem manejo de jaqueiras para permitir a regeneração da mata nativa; o tema aparece no debate sobre restauração da Mata Atlântica.",
        recp("planta_exotica", "mata_atlantica"),
        fontes(99)),
    "100": mc(
        "Dois amigos querem saber **até que altura** sobe o jato de uma mangueira apontada para cima. Fazem um teste: seguram a mangueira **na horizontal, a 1 m do chão**, e medem onde a água cai: **3 m** adiante. Use g = 10 m/s².\n\nA pergunta: que altura eles calcularam?",
        "A ideia: a velocidade de saída da água é a mesma nos dois casos. Basta medi-la com o jato horizontal.\n\n**1. Tempo de queda (1 m):** h = g·t²/2 → 1 = 5·t² → t² = 0,2 → t ≈ 0,447 s.\n\n**2. Velocidade de saída:** na horizontal, v = 3 ÷ 0,447 ≈ 6,7 m/s, ou seja, **v² = 45** (m/s)².\n\n**3. Jato vertical:** a água sobe até a velocidade zerar: H = v²/(2g) = 45/20 = **2,25 m**. Resposta **B**.\n\n(Atalho: juntando as contas, H = x²/(4h) = 9/4 = 2,25 m.)",
        {"A": "1,50 m é metade do alcance (3 m). Uma forma de chegar a ele é supor que a subida dura o mesmo tempo da queda de 1 m (0,447 s) e usar a velocidade média v/2: 3,35 × 0,447 ≈ 1,5. Mas o tempo de subida não é o da queda; ele depende da própria velocidade.",
         "C": "4,00 m é a soma 3 m + 1 m (alcance + altura da mangueira), conta sem sentido físico. Não identificamos outro erro comum que leve a esse valor.",
         "D": "4,50 m sai de esquecer o 2 em v²/(2g): 45/10 = 4,5.",
         "E": "5,00 m corresponderia a uma velocidade de saída de 10 m/s, bem acima dos 6,7 m/s obtidos. Não identificamos um erro comum que leve exatamente a esse valor."},
        "Lançamento horizontal: **o tempo vem da altura** (h = g·t²/2) e a **velocidade vem do alcance** (x = v·t). Subida vertical: H = v²/(2g).",
        [rec("ass100", "correta", "Plataforma Assaad"), rec("desc100", "analise", "Descomplica"), rec("agatha_fis22", "dica", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Lançamento horizontal e lançamento vertical com a mesma velocidade de saída"),
         cl(FIS, "Energia, trabalho e potência", "Conservação de energia mecânica e dissipação de energia", "Altura máxima: H = v²/(2g)")],
        "**Objetivo:** usar um lançamento horizontal para medir a velocidade e aplicá-la num lançamento vertical.\n\n**O que facilita:** os números são redondos (v² = 45).\n\n**O que dificulta:** a questão exige dois movimentos encadeados e a percepção de que a velocidade de saída é a mesma. Esquecer o fator 2 leva a D (conferido).\n\n**Dados do INEP:** H20 (caracterizar causas ou efeitos dos movimentos); dificílima.",
        "Faça o experimento no pátio: mangueira horizontal a 1 m, meça o alcance, calcule a altura prevista e depois aponte a mangueira para cima e compare (com uma trena presa num poste). A diferença abre a conversa sobre resistência do ar.",
        "O mesmo raciocínio é usado por bombeiros para estimar o alcance de jatos d'água, e por quem projeta chafarizes e sistemas de irrigação por aspersão.",
        recp("ass100", "agatha_fis22"),
        fontes(100)),
}

salvar(PROVA, F)

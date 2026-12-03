#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 91 a 100."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2025/enem-dia-2-16-11-2025-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2025"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025/dia-2-questao-{n}"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2025/2dia/enem2025_2dia.pdf?vs4"

novo("objetivo_d2", "Resolução comentada do 2º dia do ENEM 2025 (Curso Objetivo, PDF)", OBJ, "comentario")
for n in (91, 92, 93, 94, 95, 96, 98, 100):
    novo(f"pol{n}", f"Resolução da questão {n} (caderno azul)", POL.format(n=n), "comentario")
for n in (91, 93, 94, 96, 98, 100):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (caderno azul)", MEM.format(n=n), "comentario")
novo("ncs91", "Questão 91 resolvida e comentada", "https://ncs.org.br/enem/questoes/2025/ciencias-da-natureza/91", "comentario")
novo("ncs98", "Questão 98 resolvida e comentada", "https://ncs.org.br/enem/questoes/2025/ciencias-da-natureza/98", "comentario")
novo("salinha95", "Questão 95: mariposas na lâmpada (explicação)", "https://salinhadobreno.com.br/questoes-enem-fisica/2025/questao-95-mariposa-lampada-calor/", "comentario")
novo("g1_100", "Água destilada: correção da questão de química do ENEM 2025 (g1)", "https://g1.globo.com/educacao/enem/2025/noticia/2025/11/16/agua-destilada-veja-correcao-da-questao-de-quimica-do-enem-2025.ghtml", "artigo")
novo("terra_gila", "Conheça o lagarto que inspirou um remédio e caiu no ENEM (Terra)", "https://www.terra.com.br/noticias/educacao/enem/caiu-ozempic-no-enem-conheca-o-lagarto-que-inspirou-medicamento-e-foi-tema-de-questao,55850c45fdd7197e75c0f288fedbc0adr4zhfuhq.html", "artigo")
novo("carvao_ativado", "Carvão ativado", "https://pt.wikipedia.org/wiki/Carv%C3%A3o_ativado", "wikipedia")
novo("adsorvente", "Agente adsorvente", "https://pt.wikipedia.org/wiki/Agente_adsorvente", "wikipedia")
novo("ogm", "Organismos geneticamente modificados", "https://pt.wikipedia.org/wiki/Organismos_geneticamente_modificados", "wikipedia")
novo("transgenese", "Transgênese", "https://pt.wikipedia.org/wiki/Transg%C3%AAnese", "wikipedia")
novo("uropigiana", "Glândula uropigiana", "https://pt.wikipedia.org/wiki/Gl%C3%A2ndula_uropigiana", "wikipedia")
novo("pena", "Pena (das aves)", "https://pt.wikipedia.org/wiki/Pena", "wikipedia")
novo("fusivel", "Fusível", "https://pt.wikipedia.org/wiki/Fus%C3%ADvel", "wikipedia")
novo("irradiacao", "Irradiação térmica", "https://pt.wikipedia.org/wiki/Irradia%C3%A7%C3%A3o_t%C3%A9rmica", "wikipedia")
novo("propagacao_termica", "Propagação térmica (condução, convecção e radiação)", "https://pt.wikipedia.org/wiki/Propaga%C3%A7%C3%A3o_t%C3%A9rmica", "wikipedia")
novo("agua_destilada", "Água destilada", "https://pt.wikipedia.org/wiki/%C3%81gua_destilada", "wikipedia")
novo("destilacao", "Destilação", "https://pt.wikipedia.org/wiki/Destila%C3%A7%C3%A3o", "wikipedia")

F = {
    "91": mc(
        "O texto compara dois carvões. Os dois retiram impurezas da água por **adsorção**: as impurezas **grudam na superfície** do carvão. A figura mostra a diferença: o carvão comum tem poucos poros; o **ativado** é cheio de poros de vários tamanhos (macro, meso e microporos), e as impurezas aparecem presas nas paredes deles.\n\nA pergunta: qual característica explica a eficiência maior do carvão ativado?",
        "Na adsorção, a impureza fica presa na **superfície** do material. Cada poro é mais \"parede\" onde ela pode grudar. Muitos poros = **superfície de contato enorme** = mais lugar para as impurezas ficarem retidas. Resposta **D**.\n\nPara ter ideia: um grama de carvão ativado pode ter centenas de metros quadrados de superfície interna.",
        {"A": "A massa não aumenta a capacidade de reter impurezas. Dois pedaços com a mesma massa podem ter superfícies muito diferentes, como mostra a figura.",
         "B": "Dureza é resistência a riscos. Não tem relação com a capacidade de prender moléculas na superfície.",
         "C": "Os poros até deixam o carvão ativado **menos** denso, mas o que importa para a adsorção é a área das paredes dos poros, não a densidade.",
         "E": "Condutividade (elétrica ou térmica) não participa da adsorção."},
        "**Adsorção** (com D) acontece na **superfície**; absorção (com B) é \"para dentro\", como uma esponja. Viu adsorção, pense em **área de contato**.",
        [rec("carvao_ativado", "correta"), rec("adsorvente", "C"), rec("mem91", "analise", "Memorize Vestibular"), rec("ncs91", "analise", "NCS")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Relação entre estruturas, propriedade e aplicação das substâncias", "Porosidade e área superficial do carvão ativado na adsorção"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição e tratamento de água", "Filtros de carvão ativado na purificação da água")],
        "**Objetivo:** relacionar a estrutura de um material (porosidade) à sua propriedade (capacidade de adsorção).\n\n**O que facilita:** a figura mostra as impurezas presas nas paredes dos poros.\n\n**O que dificulta:** confundir adsorção com absorção e escolher densidade, que também muda com os poros.\n\n**Dados do INEP:** habilidade H7 (selecionar parâmetros para comparar materiais e produtos); dificuldade mediana. A habilidade combina com a resolução.",
        "Traga um filtro de barro com vela ou um sachê de carvão ativado de geladeira. Peça que os alunos comparem com um pedaço de carvão de churrasco e expliquem, desenhando, por que um retira cheiro e o outro não. A diferença adsorção × absorção aparece sozinha.",
        "Filtros de carvão ativado estão em purificadores de água domésticos, máscaras contra gases e no tratamento de água de cidades que enfrentam florações de algas, que deixam gosto e cheiro na água.",
        recp("carvao_ativado", "adsorvente"),
        (POL.format(n=91), MEM.format(n=91), "https://ncs.org.br/enem/questoes/2025/ciencias-da-natureza/91")),
    "92": mc(
        "Os cientistas pegaram os **genes do relógio biológico** de uma cianobactéria (*Synechococcus elongatus*) e colocaram no DNA da bactéria *E. coli*. Detalhe importante do texto: a *E. coli* é um organismo **não circadiano**, ou seja, ela **não tem** relógio biológico próprio.\n\nA pergunta: que genes a *E. coli* modificada vai ter?",
        "A bactéria modificada continua sendo uma *E. coli*: ela mantém **todos os seus genes**, inclusive os do seu **metabolismo**. Além deles, recebeu **só os genes do relógio** da cianobactéria. Resultado: genes do **ciclo circadiano de *S. elongatus*** + genes do **metabolismo de *E. coli***. Resposta **D**.",
        {"A": "Esquece justamente o que foi acrescentado: os genes do relógio que vieram da cianobactéria.",
         "B": "A *E. coli* não tem ciclo circadiano próprio (o texto diz que ela é \"não circadiana\"), e a alternativa ainda ignora os genes recebidos.",
         "C": "Inverte as origens: os genes de metabolismo transferidos não vieram da cianobactéria, e a *E. coli* não tem genes de relógio próprios.",
         "E": "Erra por imaginar um \"relógio da *E. coli*\". O texto deixa claro que ela é um organismo não circadiano."},
        "Num organismo transgênico, pense em **soma**: tudo o que ele já tinha + **só** o que foi transferido.",
        [rec("transgenese", "correta"), rec("ogm", "dica"), rec("pol92", "analise", "Poliedro")],
        [cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Transferência de genes do relógio circadiano para E. coli"),
         cl(BIO, "Moléculas, células e tecidos", "Codificação da informação genética", "Organismo transgênico mantém o próprio genoma")],
        "**Objetivo:** entender o que um organismo transgênico passa a ter.\n\n**O que facilita:** o texto informa que a *E. coli* não tem relógio.\n\n**O que dificulta:** ler rápido e não perceber o detalhe \"organismo não circadiano\" (que elimina B e E).\n\n**Observação:** o nome da revista aparece como \"Science Advantage\" no enunciado; a revista científica se chama *Science Advances*. Não interfere na resolução.",
        "Use a analogia do \"aplicativo instalado\": o celular (a *E. coli*) continua com todos os seus programas e ganha um novo (o relógio). Depois peça exemplos reais de transgênicos: bactérias que produzem insulina, milho Bt.",
        "Bactérias modificadas são usadas para produzir insulina humana desde a década de 1980. Pesquisas com relógios biológicos sintéticos buscam, por exemplo, liberar remédios em horários certos do dia.",
        recp("transgenese", "ogm"),
        (POL.format(n=92), "https://descomplica.com.br/gabarito-enem/questoes/2025/segundo-dia/estarao-presentes-no-organismo-geneticamente-modificado-os-genes/")),
    "93": mc(
        "Num zoológico, aves aquáticas estavam morrendo **afogadas**. Os biólogos viram a causa: as **penas ficavam encharcadas** e as aves não conseguiam flutuar.\n\nA pergunta: a mortalidade aumentou por causa da redução em quê?",
        "Na base da cauda das aves há a **glândula uropigial**, que produz uma **secreção oleosa**. A ave espalha esse óleo nas penas com o bico, e ele as deixa **impermeáveis**. Penas impermeáveis seguram uma camada de ar, e isso ajuda a ave a **boiar**. Com menos secreção, a água entra nas penas, a ave fica pesada e afunda. Resposta **C**.",
        {"A": "O papo guarda e amolece alimento. Não tem relação com as penas nem com a flutuação.",
         "B": "A troca de penas das asas afeta o voo, mas não explica o encharcamento das penas do corpo.",
         "D": "A membrana entre os dedos ajuda a nadar (impulso), mas o problema descrito é a flutuação por penas molhadas.",
         "E": "Ossos ocos deixam a ave mais leve, mas o texto liga as mortes às penas encharcadas, não aos ossos."},
        "Comece pela **pista do texto**: penas encharcadas. Procure a alternativa que **explica essa pista**, não uma que só fale de algo da ave.",
        [rec("uropigiana", "correta"), rec("pena", "B"), rec("mem93", "analise", "Memorize Vestibular")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Glândula uropigial e impermeabilização das penas de aves aquáticas"),
         cl(BIO, "Identidade dos seres vivos", "Evolução e padrões anatômicos e fisiológicos observados nos seres vivos", "Estruturas das aves: papo, penas, membrana natatória, ossos pneumáticos")],
        "**Objetivo:** associar uma estrutura anatômica à sua função adaptativa.\n\n**O que facilita:** o texto dá a pista (\"encharcamento das penas\").\n\n**O que dificulta:** a glândula uropigial é pouco estudada no ensino médio; os outros itens (ossos pneumáticos, membrana natatória) são mais conhecidos e atraem quem não liga a pista à função.\n\n**Dados do INEP:** H28 (características adaptativas e modo de vida); dificuldade mediana. Segundo dados divulgados pela Memorize, cerca de 27% acertaram.",
        "Demonstração rápida: duas penas (ou dois pedaços de papel), uma passada em óleo de cozinha, mergulhadas na água. A com óleo repele a água. Depois, ligue ao impacto de **derramamentos de petróleo**: o óleo cru gruda e desarruma as penas, e as aves perdem a impermeabilização e o isolamento térmico.",
        "Em derramamentos de óleo, como o que atingiu o litoral do Nordeste em 2019, aves cobertas de petróleo precisam ser lavadas e mantidas em recuperação até refazerem a impermeabilização natural das penas.",
        recp("uropigiana", "pena"),
        (MEM.format(n=93), POL.format(n=93), OBJ)),
    "94": mc(
        "Uma régua de tomadas aguenta no máximo **20 A**; passou disso, o **fusível queima** e a régua para de funcionar. A tensão é **110 V**. O computador (250 W) e o ar-condicionado (1.100 W) ficam ligados o tempo todo. A estudante tenta, **uma de cada vez e nessa ordem**: impressora (660 W), cafeteira (900 W), luminária (5 W) e secador (750 W).\n\nA pergunta: quantas atividades ela consegue fazer antes de o fusível queimar?",
        "**1. Limite da régua em potência:** P = U·i = 110 × 20 = **2.200 W**.\n\n**2. O que já está ligado:** 250 + 1.100 = **1.350 W**. Sobram 2.200 − 1.350 = **850 W**.\n\n**3. Testando na ordem:**\n- Impressora (660 W): 660 ≤ 850 → **funciona**.\n- Cafeteira (900 W): 900 > 850 → o fusível **queima**.\n\nCom o fusível queimado, a régua fica inutilizada e as outras tentativas não acontecem. Só **1** atividade foi realizada. Resposta **D**.",
        {"A": "Seria possível só se todos os aparelhos coubessem nos 850 W livres. A cafeteira sozinha já passa do limite.",
         "B": "Quem chega a 3 costuma **pular** a cafeteira e seguir com a luminária e o secador. Mas o fusível queima na 2ª tentativa e a régua para.",
         "C": "Quem marca 2 conta a cafeteira como realizada. Ela até começa a ligar, mas é justamente ela que queima o fusível.",
         "E": "A impressora cabe nos 850 W que sobravam; então pelo menos uma atividade funciona."},
        "Transforme o limite de corrente em **potência** (P = U·i) e trabalhe em watts, somando. Depois, leia a ordem com atenção: **fusível queimado encerra tudo**.",
        [rec("fusivel", "correta"), rec("mem94", "analise", "Memorize Vestibular"), rec("pol94", "B", "Poliedro")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "P = U·i: limite de corrente convertido em potência máxima"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Soma de potências de aparelhos em paralelo numa régua com fusível")],
        "**Objetivo:** usar P = U·i para decidir se um conjunto de aparelhos ultrapassa a corrente máxima.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** a armadilha da **ordem** e do fusível que inutiliza a régua (leva a B e C). Também há quem calcule a corrente de cada aparelho separadamente e se perca nas contas.\n\n**Dados do INEP:** ver o cartão da questão.",
        "Peça que os alunos olhem a etiqueta de potência de aparelhos de casa e montem a \"régua da família\": quais aparelhos podem ficar juntos numa régua de 10 A? Discuta por que ligar muitos aparelhos num \"T\" ou benjamim é perigoso.",
        "Sobrecarga em extensões e benjamins é uma causa conhecida de incêndios residenciais. O fusível (ou o disjuntor) existe justamente para cortar a corrente antes que os fios esquentem demais.",
        recp("fusivel"),
        (MEM.format(n=94), POL.format(n=94), "https://ncs.org.br/enem/questoes/2025/ciencias-da-natureza/94")),
    "95": mc(
        "Dois textos: um samba de Adoniran Barbosa diz que as mariposas rodeiam a lâmpada \"pra se esquentá\"; um texto científico explica que elas são atraídas pela **luz**, mas que o **calor** da lâmpada pode, sim, aquecê-las.\n\nA pergunta: qual processo de transferência de calor **não precisa de um fluido** (ar ou água) para acontecer?",
        "Há três formas de o calor passar de um lugar para outro:\n- **condução**: de partícula em partícula, por contato;\n- **convecção**: o fluido (ar, água) se movimenta e leva o calor;\n- **irradiação**: o calor viaja como **onda eletromagnética** (radiação infravermelha), que se propaga **até no vácuo**.\n\nSó a irradiação **independe de fluido**. É assim que o calor do Sol chega à Terra pelo espaço vazio. Resposta **C**.",
        {"A": "Reflexão é a luz (ou outra onda) \"batendo e voltando\". É um fenômeno óptico, não uma forma de transferir calor.",
         "B": "Refração é a mudança de direção de uma onda ao passar de um meio para outro. Também é óptica, não transferência de calor.",
         "D": "Dispersão é a separação da luz branca em cores (como num prisma). Não é processo de transferência de calor.",
         "E": "Convecção **depende** de fluido: é o próprio movimento do ar ou da água que carrega o calor."},
        "Decore as três formas de propagação do calor: **condução** (contato), **convecção** (fluido em movimento) e **irradiação** (onda, até no vácuo). As outras palavras da questão são de óptica.",
        [rec("irradiacao", "correta"), rec("propagacao_termica", "E"), rec("salinha95", "analise", "Salinha do Breno")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Transferência de calor e equilíbrio térmico", "Irradiação térmica: transferência de calor sem meio material")],
        "**Objetivo:** identificar a forma de propagação de calor que não depende de meio material.\n\n**O que facilita:** três alternativas (reflexão, refração, dispersão) são fenômenos ópticos e saem rápido.\n\n**O que dificulta:** quase nada; foi apontada por professores como uma das mais fáceis de Física da prova.\n\n**Observação:** o texto do samba é transcrito com a grafia popular (\"lâmpida\", \"esquentá\"), indicada com [sic].",
        "Aproxime a mão (sem encostar) de uma lâmpada incandescente ou de um ferro de passar: o calor chega sem contato. Compare com a mão em cima de uma panela fervendo (convecção) e no cabo de uma colher quente (condução).",
        "Lâmpadas de LED esquentam bem menos que as incandescentes porque convertem mais energia em luz e menos em radiação infravermelha. A troca por LEDs reduziu o consumo de energia nas casas.",
        recp("irradiacao", "propagacao_termica"),
        (POL.format(n=95), "https://salinhadobreno.com.br/questoes-enem-fisica/2025/questao-95-mariposa-lampada-calor/", "https://sisq.elitecampinas.com.br/GabaritoVestibulares/VisualizarQuestao?id_questao_tipo=15852")),
    "96": mc(
        "Os sapinhos-ponta-de-flecha são venenosos, mas o veneno **não é fabricado por eles**: vem das **formigas e cupins** que eles comem, que por sua vez comem plantas com essas substâncias. Os sapinhos nascidos ou criados em cativeiro **não são tóxicos**.\n\nA pergunta: por que os de cativeiro perdem a toxina?",
        "O texto dá a cadeia: **planta → formiga/cupim → sapinho**. A toxina passa pela **alimentação**. Em cativeiro, os sapinhos recebem outra comida, sem esses insetos. Sem a fonte, não há toxina. Resposta **B**.",
        {"A": "A umidade pode afetar a saúde do anfíbio, mas o texto mostra que a toxina vem da comida, não do clima.",
         "C": "\"Adaptação ao novo ambiente\" sugere uma mudança no animal. Mas nada mudou nele: só faltou o alimento que traz a toxina.",
         "D": "Comportamento não é citado. Mesmo nascidos em cativeiro, sem nenhum contato com a natureza, eles não são tóxicos por causa da dieta.",
         "E": "Os sapinhos de cativeiro são da **mesma espécie** e têm os mesmos genes. A perda da toxina não é genética."},
        "Quando o texto explica **de onde vem** alguma coisa, a resposta costuma estar nessa origem. Aqui: veneno vem da **comida**.",
        [rec("mem96", "correta", "Memorize Vestibular"), rec("pol96", "analise", "Poliedro")],
        [cl(BIO, "Ecologia e ciências ambientais", "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Toxina obtida pela dieta: planta → formiga/cupim → sapo"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Defesa química adquirida pela alimentação")],
        "**Objetivo:** interpretar a origem alimentar de uma defesa química.\n\n**O que facilita:** o próprio texto explica a origem do veneno.\n\n**O que dificulta:** \"adaptação\" e \"variabilidade genética\" soam científicas e atraem quem não volta ao texto.\n\n**Dados do INEP:** H16; fácil. Segundo dados divulgados pela Memorize, cerca de 67% acertaram.",
        "Compare com outros casos de toxina vinda da dieta: a borboleta-monarca acumula substâncias da planta que come na fase de lagarta. Depois, contraste com animais que **produzem** o próprio veneno (serpentes). Peça que os alunos classifiquem exemplos.",
        "Substâncias da pele desses anfíbios são estudadas como base para remédios; o artigo citado no enunciado trata da epibatidina, estudada como analgésico. É um exemplo de como a biodiversidade pode gerar medicamentos.",
        recp("mem96"),
        (MEM.format(n=96), POL.format(n=96), "https://descomplica.com.br/gabarito-enem/questoes/2025/segundo-dia/perda-da-capacidade-de-se-obter-toxina-nos-nascidos-em-cativeiro-e-causada-pela/")),
    "97": mc(
        "O esquema mostra a fabricação de uma vacina tradicional:\n1. o vírus é cultivado em células;\n2. é isolado e **inativado** (\"morto\") pelo calor ou por produtos químicos;\n3. a vacina é aplicada;\n4. o organismo passa a ter **anticorpos** (desenhados em verde, em forma de Y) que se ligam aos vírus.\n\nA pergunta: por que esse antígeno protege contra o vírus?",
        "O vírus inativado não causa a doença, mas o sistema imune **reconhece** suas partes (os antígenos). Em resposta, o organismo **produz anticorpos**, que são **proteínas** capazes de se ligar ao vírus e **neutralizá-lo**. E fica com **células de memória**, prontas para agir rápido numa infecção real. Resposta **D**.",
        {"A": "Quem se liga ao vírus é o **anticorpo**, não o antígeno da vacina. O antígeno é o \"retrato\" do vírus que ensina o corpo a se defender.",
         "B": "A aglutinação é feita pelos anticorpos. A vacina em si não aglutina vírus.",
         "C": "Imunoglobulinas são os próprios anticorpos. A vacina tradicional traz o **antígeno**; quem fabrica as imunoglobulinas é o corpo. (Soros, como o antiofídico, é que já trazem anticorpos prontos.)",
         "E": "A vacina **estimula a produção de novos** anticorpos; não se limita a manter os que já existiam."},
        "Vacina = **antígeno** (o \"retrato\" do invasor) → o corpo **produz** anticorpos e memória. Soro = **anticorpos prontos**. Essa diferença cai muito.",
        [rec("vacina", "correta"), rec("sistema_imune", "C"), rec("objetivo_d2", "analise", "Curso Objetivo")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Antígenos e anticorpos", "Vacina de vírus inativado induz anticorpos neutralizantes"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Vacinação como imunização ativa")],
        "**Objetivo:** distinguir antígeno e anticorpo e explicar a imunização ativa.\n\n**O que facilita:** o esquema mostra os anticorpos surgindo depois da vacina.\n\n**O que dificulta:** A, B e C descrevem ações dos anticorpos atribuídas ao antígeno; quem confunde os dois termos erra.\n\n**Dados do INEP:** H11; dificuldade mediana.",
        "Faça um quadro com duas colunas, \"vacina\" e \"soro\": o que traz, quem produz os anticorpos, quanto tempo dura a proteção, quando se usa. Use exemplos que os alunos conhecem: vacina contra a gripe × soro antiofídico.",
        "A cobertura vacinal no Brasil caiu nos últimos anos e voltou a crescer com campanhas recentes. O tema da desinformação sobre vacinas é ótimo para trabalhar leitura crítica de fontes.",
        recp("vacina", "sistema_imune", "imunidade_grupo"),
        (OBJ,)),
    "98": mc(
        "O Cerrado tem grande diversidade de plantas. O ser humano introduziu o **capim-gordura**, uma planta **africana** usada como pasto. O texto destaca que ela é **agressiva e competitiva** e se espalha por grandes áreas.\n\nA pergunta: que consequência isso pode ter a longo prazo?",
        "Uma espécie **exótica invasora** compete com as nativas por **luz, água, nutrientes e espaço**. Como cresce rápido e muitas vezes não tem inimigos naturais no novo ambiente, ela ocupa o lugar das plantas do Cerrado. Com o tempo, **as espécies nativas diminuem**. Resposta **D**.",
        {"A": "Espécies invasoras costumam **reduzir** a variedade de nichos, porque uma só espécie passa a dominar a área.",
         "B": "Assoreamento está ligado à erosão causada por desmatamento. O texto não relaciona o capim a isso.",
         "C": "Uma cobertura de capim não impede a água de infiltrar no solo; o texto não fala disso.",
         "E": "É o contrário: o capim-gordura seca e acumula muita biomassa inflamável, o que **favorece** queimadas mais intensas."},
        "Viu **\"espécie exótica\" + \"agressiva/competitiva\"**? A consequência esperada é **perda de espécies nativas**.",
        [rec("planta_exotica", "correta"), rec("cerrado", "dica"), rec("mem98", "E", "Memorize Vestibular"), rec("ncs98", "analise", "NCS")],
        [cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Espécie exótica invasora (capim-gordura) e perda de espécies nativas"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Competição interespecífica"),
         cl(BIO, "Ecologia e ciências ambientais", "Biomas brasileiros", "Cerrado")],
        "**Objetivo:** prever o efeito de uma espécie invasora sobre a comunidade nativa.\n\n**O que facilita:** o texto já descreve a espécie como \"agressiva\" e \"competitiva\".\n\n**O que dificulta:** E pode atrair quem acha que capim \"protege\" o solo.\n\n**Dados do INEP:** H10; fácil. Segundo dados divulgados pela Memorize, cerca de 71% acertaram.",
        "Peça que os alunos pesquisem uma espécie invasora da sua região (no Nordeste: algaroba, coral-sol, caramujo-africano). Cada grupo apresenta: de onde veio, por que se espalhou e que estragos faz.",
        "Espécies exóticas invasoras são uma das principais causas de perda de biodiversidade no mundo. No Cerrado, gramíneas africanas como o capim-gordura dificultam a restauração de áreas e aumentam o risco de incêndios.",
        recp("planta_exotica", "cerrado"),
        (MEM.format(n=98), POL.format(n=98), "https://ncs.org.br/enem/questoes/2025/ciencias-da-natureza/98", OBJ)),
    "99": mc(
        "O monstro-de-gila é um lagarto de um **deserto** dos Estados Unidos, adaptado à **falta de alimento**. Uma substância que ele produz controla o açúcar no sangue e serviu de inspiração para remédios contra o diabetes. A questão dá uma regra: animais parecidos tendem a ter adaptações semelhantes em **ambientes parecidos**.\n\nA pergunta: em que bioma brasileiro seria mais provável encontrar lagartos com essas características?",
        "Procure o bioma brasileiro **mais parecido com um deserto**: clima **semiárido**, chuvas escassas e irregulares, longos períodos de seca e pouca oferta de alimento. É a **Caatinga**. Resposta **C**.",
        {"A": "O Cerrado tem estação seca, mas chove bem mais que na Caatinga; não é o ambiente mais parecido com um deserto.",
         "B": "O Pampa tem clima temperado, com chuvas bem distribuídas e campos.",
         "D": "A restinga fica no litoral, com vegetação sobre areia e influência do mar; não é um ambiente semiárido.",
         "E": "O Pantanal é uma planície **alagável**, com muita água e alimento em boa parte do ano: o oposto de um deserto."},
        "Use a regra do enunciado: **ambiente parecido → adaptação parecida**. Deserto no Brasil? Pense em **semiárido = Caatinga**.",
        [rec("caatinga", "correta"), rec("biomas_br", "A"), rec("terra_gila", "dica"), rec("objetivo_d2", "analise", "Curso Objetivo")],
        [cl(BIO, "Ecologia e ciências ambientais", "Biomas brasileiros", "Caatinga: clima semiárido comparável ao de desertos"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Adaptação de répteis à escassez de alimento")],
        "**Objetivo:** associar adaptações a condições ambientais e reconhecer o bioma brasileiro com clima mais próximo do desértico.\n\n**O que facilita:** a regra (\"ambientes similares\") está no enunciado.\n\n**O que dificulta:** o Cerrado, com estação seca marcada, pode atrair.\n\n**Dados do INEP:** H28; fácil.\n\n**Para não confundir:** o texto chama a substância do lagarto de \"hormônio\"; ela inspirou remédios de uma classe usada no diabetes tipo 2. Não é preciso saber isso para resolver.",
        "Mostre um mapa de chuvas do Brasil e peça que os alunos localizem os biomas. Depois, liste adaptações de animais da Caatinga à seca (hábitos noturnos, armazenar água ou gordura, ficar inativo na estiagem).",
        "A questão viralizou como \"a questão do Ozempic\". É uma boa porta para falar de **bioprospecção**: muitos remédios vêm de substâncias de animais e plantas, o que reforça a importância de conservar a biodiversidade, inclusive a da Caatinga.",
        recp("caatinga", "biomas_br", "diabetes2"),
        ("https://www.terra.com.br/noticias/educacao/enem/caiu-ozempic-no-enem-conheca-o-lagarto-que-inspirou-medicamento-e-foi-tema-de-questao,55850c45fdd7197e75c0f288fedbc0adr4zhfuhq.html", OBJ)),
    "100": mc(
        "O texto descreve uma água da qual foram **removidos os sais dissolvidos**. Ela é usada em laboratórios, como solvente na indústria e em baterias de carro, mas **não é boa para beber**: pode causar carência de íons e diarreia.\n\nA pergunta: como se chama essa água?",
        "Na **destilação**, a água é aquecida até virar vapor; o vapor é resfriado e volta a ser líquido em outro recipiente. Os **sais ficam para trás**, porque não evaporam junto. O resultado é a **água destilada**, quase sem sais minerais. Resposta **D**.",
        {"A": "Água **dura** é o oposto: tem **muitos** sais de cálcio e magnésio dissolvidos.",
         "B": "Água **pesada** tem um isótopo do hidrogênio (deutério) no lugar do hidrogênio comum. Não tem a ver com tirar sais.",
         "C": "Água **sanitária** é uma solução de hipoclorito de sódio usada para limpeza e desinfecção. Ela **tem** substâncias dissolvidas.",
         "E": "Água **oxigenada** é o peróxido de hidrogênio (H₂O₂), usado como antisséptico e alvejante. Não é água purificada."},
        "Destilação separa **o que evapora** (a água) **do que não evapora** (os sais). Por isso a água destilada é \"vazia\" de sais minerais.",
        [rec("agua_destilada", "correta"), rec("destilacao", "dica"), rec("g1_100", "analise", "g1"), rec("mem100", "A", "Memorize Vestibular")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Destilação simples e água destilada"),
         cl(QUI, "Água", "Sistemas em Solução Aquosa: Soluções verdadeiras, soluções coloidais e suspensões", "Água com e sem sais dissolvidos: dura, destilada, sanitária, oxigenada")],
        "**Objetivo:** reconhecer a água destilada pela descrição de suas características e usos.\n\n**O que facilita:** \"removidos os sais dissolvidos\" aponta direto para a destilação.\n\n**O que dificulta:** muito pouco; é a questão mais fácil desse início de prova (\"facílima\" na escala do INEP).\n\n**Dados do INEP:** H25; facílima.",
        "Monte um destilador simples (ou mostre um vídeo) com água e sal; prove que o sal ficou para trás evaporando uma gota do destilado. Depois peça que os alunos expliquem por que água destilada não é recomendada para beber todo dia.",
        "A dessalinização da água do mar, que usa destilação ou membranas, é uma solução para regiões com pouca água doce. No Nordeste, há projetos de dessalinizadores que tratam a água salobra de poços.",
        recp("agua_destilada", "destilacao"),
        (POL.format(n=100), MEM.format(n=100), "https://g1.globo.com/educacao/enem/2025/noticia/2025/11/16/agua-destilada-veja-correcao-da-questao-de-quimica-do-enem-2025.ghtml", OBJ)),
}

salvar(PROVA, F)

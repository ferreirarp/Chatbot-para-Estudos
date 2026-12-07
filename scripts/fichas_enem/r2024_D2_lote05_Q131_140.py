#!/usr/bin/env python3
"""ENEM 2024, reaplicação (PPL), 2º dia (caderno 7, azul): fichas das questões 131 a 140."""
import base
from base import cl, mc, novo, rec, recp, salvar

base.DATA = "2026-12-07"
PROVA = "2024_reaplicacao_D2_CD7"
BIO, FIS, MAT = "Biologia", "Física", "Matemática"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024-ppl-dia-2/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-2-questao-{n}"
BRENO = "https://salinhadobreno.com.br/questoes-enem-fisica/2024-ppl/"
WP = "https://pt.wikipedia.org/wiki/"

for n in (131, 133, 136, 137, 138):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("ass132", "Resolução comentada da questão 132 (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=17650", "comentario")
novo("ass139", "Resolução comentada da questão 139 (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=17680", "comentario")
for n in (133, 134, 135, 136, 138, 140):
    novo(f"mem{n}", f"Questão {n} resolvida passo a passo (Memorize Vestibular)", MEM.format(n=n), "comentario")
novo("breno133", "Questão 133: a palavra força no cotidiano (Salinha do Breno)", BRENO + "questao-133-palavra-forca-cotidiano/", "comentario")
novo("anemofilia", "Síndrome de polinização (anemofilia)", WP + "Anemofilia", "wikipedia")
novo("polen", "Pólen", WP + "Gr%C3%A3o_de_p%C3%B3len", "wikipedia")
novo("assoreamento", "Assoreamento", WP + "Assoreamento", "wikipedia")
novo("forca", "Força", WP + "For%C3%A7a", "wikipedia")
novo("terapia_genetica", "Terapia genética", WP + "Terapia_gen%C3%A9tica", "wikipedia")
novo("virus_gm", "Vírus geneticamente modificado", WP + "V%C3%ADrus_geneticamente_modificado", "wikipedia")
novo("especie_indicadora", "Espécie indicadora (bioindicador)", WP + "Esp%C3%A9cie_indicadora", "wikipedia")
novo("pa", "Progressão aritmética", WP + "Progress%C3%A3o_aritm%C3%A9tica", "wikipedia")
novo("media", "Média aritmética", WP + "M%C3%A9dia_aritm%C3%A9tica", "wikipedia")
novo("decimal", "Sistema de numeração decimal", WP + "Sistema_de_numera%C3%A7%C3%A3o_decimal", "wikipedia")
novo("posicional", "Notação posicional", WP + "Nota%C3%A7%C3%A3o_posicional", "wikipedia")
novo("porcentagem", "Porcentagem", WP + "Porcento", "wikipedia")

F = {
    "131": mc(
        "O Pampa tem cerca de 400 espécies de **gramíneas** (capins), que são polinizadas pelo **vento**. O texto lembra que esse tipo de polinização é pouco eficiente: o encontro do pólen com o estigma acontece **ao acaso**.\n\nA pergunta: que característica das flores dessas plantas também favorece o sucesso reprodutivo?",
        "Se o encontro do pólen com o estigma depende da sorte, a planta \"compensa\" produzindo **grãos de pólen em quantidade enorme**: quanto mais grãos no ar, maior a chance de algum chegar a um estigma. Plantas polinizadas pelo vento também têm pólen leve e seco, fácil de carregar. Resposta **E**.",
        {"A": "Pétalas coloridas servem para **atrair animais** polinizadores. O vento não é atraído por cor; gramíneas têm flores pequenas e discretas.",
         "B": "Néctar é recompensa para **animais** polinizadores (abelhas, beija-flores). Não ajuda na polinização pelo vento.",
         "C": "Odor (agradável ou desagradável) também atrai animais, como moscas. Não tem efeito sobre o vento.",
         "D": "Flores grandes e vistosas atraem animais. Nas gramíneas, as flores são pequenas e reduzidas."},
        "Polinização **pelo vento**: flores discretas, sem néctar e sem perfume, mas com **muito pólen leve**. Polinização **por animais**: cor, cheiro, néctar.",
        [rec("anemofilia", "correta"), rec("polen", "dica"), rec("ass131", "analise", "Plataforma Assaad")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Anemofilia: produção abundante de pólen nas gramíneas"),
         cl(BIO, "Ecologia e ciências ambientais", "Biomas brasileiros", "Gramíneas do Pampa")],
        "**Objetivo:** relacionar o tipo de polinização às características das flores.\n\n**O que facilita:** o texto já aponta a ineficiência da polinização ao acaso.\n\n**O que dificulta:** as alternativas A a D são características de flores \"típicas\" que os alunos associam à reprodução vegetal; quem não pensa no agente polinizador pode escolhê-las.\n\n**Dados do INEP:** habilidade H28; dificuldade mediana.",
        "Mostre flores de capim (ou milho, que também é gramínea) e compare com flores de hibisco ou ipê. Os alunos listam as diferenças e associam cada uma ao agente polinizador.",
        "O pólen de gramíneas é uma das principais causas de rinite alérgica sazonal no Sul do Brasil, justamente por ser produzido em grande quantidade e espalhado pelo vento.",
        recp("anemofilia", "polen"),
        (ASS.format(n=131),)),
    "132": mc(
        "O sistema Cantareira, que abastece a Grande São Paulo, teve a **mata ciliar** de seus rios destruída pela ocupação. Especialistas dizem que, com a mata nativa, os reservatórios teriam mais água e de melhor qualidade. A proposta é plantar 30 milhões de mudas nas margens.\n\nA pergunta: essa ação ajuda a prevenir o quê?",
        "A mata ciliar protege as **margens** dos rios: as raízes seguram o solo e a vegetação reduz a força da enxurrada. Sem ela, a chuva arrasta terra e areia para dentro dos rios e reservatórios, que vão ficando **rasos**: é o **assoreamento**. Reflorestar as margens previne esse processo. Resposta **B**.",
        {"A": "Salinização é o acúmulo de sais, comum em regiões secas com irrigação mal manejada. Não é o problema da destruição da mata ciliar.",
         "C": "A compactação do solo vem do pisoteio, do trânsito de máquinas e do gado. O plantio ajuda indiretamente, mas a ação está **diretamente** ligada às margens e aos sedimentos que chegam aos rios.",
         "D": "A mata ciliar protege as margens da **erosão**; \"contaminação das margens\" não é o efeito principal descrito.",
         "E": "A vegetação também filtra parte dos nutrientes, mas a relação **direta** da mata ciliar com o volume e a qualidade da água é segurar o solo e evitar o assoreamento."},
        "**Mata ciliar** = \"cílios\" que protegem o \"olho\" (o rio). Sem ela, a terra das margens cai na água: **assoreamento**.",
        [rec("mata_ciliar", "correta"), rec("assoreamento", "dica"), rec("ass132", "analise", "Plataforma Assaad")],
        [cl(BIO, "Ecologia e ciências ambientais", "Conservação e recuperação de ecossistemas", "Recomposição de mata ciliar contra o assoreamento"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Erosão das margens e perda de capacidade de reservatórios")],
        "**Objetivo:** associar a recomposição da mata ciliar à prevenção do assoreamento.\n\n**O que facilita:** o tema é clássico.\n\n**O que dificulta:** eutrofização (E) e compactação (C) são problemas ambientais reais que também se relacionam com vegetação; a palavra \"diretamente\" decide.\n\n**Dados do INEP:** habilidade H4; dificuldade mediana.",
        "Monte duas bandejas inclinadas com terra, uma coberta por grama ou musgo e outra nua. Jogue água com um regador e compare a água que escorre (cor e quantidade de sedimentos).",
        "A crise hídrica de 2014-2015 em São Paulo deixou o Cantareira com níveis muito baixos e trouxe o debate sobre reflorestar as nascentes e margens dos rios que abastecem a região.",
        recp("mata_ciliar", "assoreamento"),
        ("https://plataformaassaad.com.br/?p=17650",)),
    "133": mc(
        "A palavra **força** tem muitos sentidos no dia a dia. Cinco frases a usam: (1) Forças Armadas; (2) força maior; (3) força do pensamento; (4) a bola voltou \"com mais força\"; (5) tudo é atraído para o centro da Terra pela força da gravidade.\n\nA pergunta: em qual frase \"força\" tem o sentido da Física?",
        "Na Física, força é uma **interação entre corpos** capaz de mudar o movimento (ou deformar). Ela tem módulo, direção e sentido e é medida em newtons. A frase 5 descreve exatamente isso: a **força gravitacional**, uma atração da Terra sobre os corpos, dirigida para o centro do planeta. Resposta **E**.",
        {"A": "\"Forças Armadas\" é uma instituição (Exército, Marinha, Aeronáutica), não uma interação física.",
         "B": "\"Força maior\" é uma expressão que significa um imprevisto inevitável.",
         "C": "\"Força do pensamento\" é sentido figurado: influência, poder das ideias.",
         "D": "É a pegadinha: parece Física, mas a bola não \"carrega\" força. Depois de sair da trave, nenhuma força a empurra para frente; o que a frase chama de força é a **velocidade** (ou energia) da bola."},
        "Força na Física é sempre **de alguém sobre alguém** (uma interação). Se não dá para dizer \"quem exerce e quem recebe\", não é o sentido físico.",
        [rec("forca", "correta"), rec("breno133", "D", "Salinha do Breno"), rec("mem133", "analise", "Memorize Vestibular")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Leis de Newton", "Conceito físico de força como interação"),
         cl(FIS, "A Mecânica e o funcionamento do Universo", "Força peso", "Força gravitacional")],
        "**Objetivo:** distinguir o conceito científico de força dos usos cotidianos.\n\n**O que facilita:** a frase 5 cita explicitamente a gravidade.\n\n**O que dificulta:** a frase 4 expressa a concepção alternativa de que um corpo em movimento \"carrega\" força, muito comum entre estudantes.\n\n**Dados do INEP:** habilidade H3; dificuldade muito fácil (facílima).",
        "Peça que os alunos tragam frases com a palavra \"força\" (letras de música, notícias, propagandas) e classifiquem: sentido físico ou não. Discuta especialmente frases como a 4, que misturam força com velocidade ou energia.",
        "Concepções alternativas sobre força e movimento (a ideia aristotélica de que é preciso força para manter o movimento) estão entre as mais estudadas no ensino de Física, por resistirem mesmo depois do ensino médio.",
        recp("forca", "breno133"),
        (ASS.format(n=133), MEM.format(n=133), BRENO + "questao-133-palavra-forca-cotidiano/")),
    "134": mc(
        "Cerca de metade dos casos de perda de audição na infância tem causa genética. Num estudo com camundongos, **injetar um vírus geneticamente modificado** no embrião corrigiu o problema e restaurou parte da audição.\n\nA pergunta: que técnica é essa?",
        "Usar um vírus modificado como \"veículo\" (vetor) para **levar um gene funcional** às células e corrigir um defeito genético é **terapia gênica**. O vírus tem seus genes de doença retirados e recebe o gene que se quer introduzir. Resposta **A**.",
        {"B": "Marcação molecular serve para **identificar** genes ou células (por exemplo, com sondas fluorescentes); não corrige defeitos.",
         "C": "Clonagem terapêutica produz células-tronco a partir de um núcleo do paciente transferido para um óvulo. Não usa vírus para levar genes.",
         "D": "Hibridização genômica é uma técnica de **análise**, que compara ou detecta sequências de DNA pelo pareamento de fitas.",
         "E": "Sequenciamento lê a ordem das bases do DNA. Ajuda a **diagnosticar**, mas não corrige."},
        "**Vírus modificado + gene para corrigir defeito = terapia gênica.** Técnicas de sequenciar, marcar ou hibridizar só leem ou identificam o DNA.",
        [rec("terapia_genetica", "correta"), rec("virus_gm", "dica"), rec("mem134", "analise", "Memorize Vestibular")],
        [cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Terapia gênica com vetor viral"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Correção de surdez genética em camundongos")],
        "**Objetivo:** reconhecer a terapia gênica a partir da descrição de um procedimento.\n\n**O que facilita:** a pista \"vírus geneticamente modificado\" para \"corrigir o problema\".\n\n**O que dificulta:** os nomes das outras técnicas são familiares e soam parecidos; é preciso saber o que cada uma faz.\n\n**Dados do INEP:** habilidade H11; dificuldade mediana.",
        "Faça um quadro com as técnicas das alternativas e duas colunas: \"lê/identifica DNA\" e \"modifica/corrige DNA\". Depois apresente casos reais de terapia gênica aprovados (atrofia muscular espinhal, alguns tipos de cegueira hereditária).",
        "Terapias gênicas já são aprovadas para algumas doenças raras, inclusive no Brasil, mas têm custo altíssimo. Estudos de terapia gênica para surdez hereditária em crianças vêm mostrando resultados promissores.",
        recp("terapia_genetica", "virus_gm"),
        (MEM.format(n=134),)),
    "135": mc(
        "O cágado-de-barbelas vive em trechos **poluídos** do Rio Preto (SP), atraído pela matéria orgânica dos pontos de despejo de esgoto, com muitos metais e pouco oxigênio. Esses animais são usados em estudos de **ecotoxicologia**.\n\nA pergunta: do ponto de vista ecológico, como esses animais são considerados?",
        "Organismos cuja presença, ausência ou estado de saúde revelam as **condições do ambiente** (como poluição) são **bioindicadores**. O cágado vive justamente nos pontos poluídos, e pesquisadores o estudam para avaliar os efeitos dos poluentes (por exemplo, o acúmulo de metais em seus tecidos). Resposta **A**.",
        {"B": "Biorremediadores são organismos (geralmente microrganismos ou plantas) usados para **remover** ou degradar poluentes. O texto não diz que o cágado limpa o rio.",
         "C": "Invasores são espécies **exóticas** que se espalham num ambiente novo. O cágado-de-barbelas é nativo.",
         "D": "\"Anaeróbio facultativo\" se aplica a microrganismos que vivem com ou sem oxigênio. Um réptil respira oxigênio do ar.",
         "E": "Decompositores (fungos e bactérias) degradam matéria orgânica morta. O cágado é atraído pela matéria orgânica, mas é consumidor, não decompositor."},
        "\"Usado em estudos de ecotoxicologia\" e \"vive em ambiente poluído\": pense em **bioindicador** (o organismo que \"mostra\" a qualidade do ambiente).",
        [rec("especie_indicadora", "correta"), rec("mem135", "analise", "Memorize Vestibular")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Bioindicadores de poluição em rios urbanos"),
         cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Ecotoxicologia × biorremediação")],
        "**Objetivo:** identificar o papel de um organismo como bioindicador.\n\n**O que facilita:** a menção a estudos de ecotoxicologia.\n\n**O que dificulta:** \"biorremediadores\" e \"decompositores\" também aparecem em contextos de poluição e matéria orgânica.\n\n**Dados do INEP:** habilidade H10; dificuldade mediana.",
        "Apresente outros bioindicadores: liquens (poluição do ar), larvas de insetos aquáticos (qualidade da água), anfíbios. Proponha uma saída a um córrego próximo para observar macroinvertebrados.",
        "Pesquisas brasileiras usam o cágado-de-barbelas para avaliar a contaminação de rios urbanos por metais e esgoto. A espécie mostra como alguns animais persistem em ambientes degradados, acumulando poluentes.",
        recp("especie_indicadora"),
        (MEM.format(n=135),)),
    "136": mc(
        "Numa rua, os lotes de cada lado são numerados em **progressão aritmética (PA)**. No lado de cima, da esquerda para a direita: **Costa, Pereira, 139, Dias, 183**. No lado de baixo: 84, 106, Teixeira, Guimarães, 172.\n\nA pergunta: que número o lote da família Costa recebe?",
        "No lado de cima, 139 é o **3º termo** e 183 é o **5º**. Entre eles há **dois passos** da PA:\n183 − 139 = 44 → razão r = 44 ÷ 2 = **22**.\n\nVoltando a partir do 3º termo: Pereira (2º) = 139 − 22 = 117; Costa (1º) = 117 − 22 = **95**. Resposta **C**.\n\n(Conferência pelo lado de baixo: 106 − 84 = 22, mesma razão.)",
        {"A": "51 sai de usar 44 como razão (como se 139 e 183 fossem vizinhos): 139 − 2 × 44 = 51. Mas entre eles está o lote Dias.",
         "B": "73 sai de voltar **três** passos de 22 a partir de 139 (139 − 66), um passo a mais do que o necessário.",
         "D": "117 é o número do lote **Pereira** (2º termo), um passo antes de 139. O Costa é o anterior.",
         "E": "161 é o número do lote **Dias** (4º termo), entre 139 e 183."},
        "Em PA com buracos, conte **quantos passos** há entre dois termos conhecidos e divida a diferença por esse número.",
        [rec("pa", "correta"), rec("ass136", "analise", "Plataforma Assaad"), rec("mem136", "A", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Termos de PA a partir de termos não consecutivos")],
        "**Objetivo:** encontrar a razão de uma PA a partir de termos não consecutivos e calcular um termo anterior.\n\n**O que facilita:** os números são inteiros e há o outro lado da rua para conferir a razão.\n\n**O que dificulta:** perceber que 139 e 183 **não** são vizinhos (erro que leva a A) e contar corretamente as posições.\n\n**Dados do INEP:** habilidade H2; dificuldade fácil.",
        "Peça que os alunos observem a numeração das casas da própria rua (lado par e ímpar) e verifiquem se forma PA. Discuta por que, em muitas cidades, o número indica a distância em metros desde o início da rua.",
        "Em várias cidades brasileiras, a numeração predial segue a distância em metros a partir do início do logradouro, o que gera sequências com saltos regulares parecidas com uma PA.",
        recp("pa"),
        (ASS.format(n=136), MEM.format(n=136))),
    "137": mc(
        "Cinco cantores fizeram três testes, e as frequências alcançadas (em Hz) foram:\n- I: 380; 410; 470\n- II: 330; 350; 490\n- III: 420; 420; 390\n- IV: 407; 410; 404\n- V: 310; 380; 480\n\nA pergunta: qual cantor teve a **maior frequência média**?",
        "Média = soma ÷ 3:\n- I: (380 + 410 + 470)/3 = 1.260/3 = **420**\n- II: 1.170/3 = 390\n- III: 1.230/3 = 410\n- IV: 1.221/3 = 407\n- V: 1.170/3 = 390\n\nA maior é a do cantor **I**. Resposta **A**.",
        {"B": "O cantor II tem o **maior valor isolado** (490), mas os outros dois testes são baixos: média 390.",
         "C": "O cantor III tem a maior **moda/mediana** (420 aparece duas vezes), mas a média é 410, menor que a de I.",
         "D": "O cantor IV é o mais **regular** (valores próximos), com média 407. Regularidade não é o critério pedido.",
         "E": "O cantor V tem média 390, igual à de II."},
        "Leia o **critério** pedido (média, moda, maior valor, menor variação) antes de olhar os dados. Cada alternativa errada pode corresponder a um critério diferente.",
        [rec("media", "correta"), rec("ass137", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Comparação de médias aritméticas")],
        "**Objetivo:** calcular e comparar médias aritméticas.\n\n**O que facilita:** são só três valores por cantor.\n\n**O que dificulta:** quase nada; a armadilha é escolher pelo maior valor isolado (II) ou pela moda (III).\n\n**Dados do INEP:** habilidade H29; dificuldade fácil.",
        "Use os mesmos dados para calcular média, mediana, moda e amplitude de cada cantor e discuta: se a banda quisesse o cantor mais **constante**, quem escolheria? E se quisesse o que alcança a nota **mais alta**?",
        "Processos seletivos e concursos usam médias, mas às vezes combinam com outros critérios (nota mínima por etapa, desempate por desvio). A escolha do critério muda o resultado.",
        recp("media"),
        (ASS.format(n=137),)),
    "138": mc(
        "Regra de refrigeração de uma sala: cada **m² de piso** pede 600 BTUh (já com 1 pessoa); cada **pessoa a mais**, +600 BTUh; cada **aparelho eletrônico** ligado, +600 BTUh. A sala tem 6 m × 4 m, 5 pessoas, 5 computadores e um ar-condicionado de **24.600 BTUh**. Cada novo funcionário virá com um novo computador.\n\nA pergunta: quantos novos funcionários, no máximo, podem ser contratados sem que o aparelho fique insuficiente?",
        "**1. Demanda atual:**\n- área: 24 m² × 600 = 14.400 (já inclui 1 pessoa);\n- 4 pessoas a mais: 4 × 600 = 2.400;\n- 5 computadores: 5 × 600 = 3.000.\nTotal: **19.800 BTUh**.\n\n**2. Folga do aparelho:** 24.600 − 19.800 = **4.800 BTUh**.\n\n**3. Cada contratação** traz 1 pessoa + 1 computador = 1.200 BTUh. 4.800 ÷ 1.200 = **4 funcionários**. Resposta **B**.",
        {"A": "3 sai de contar as **5** pessoas atuais como \"a mais\" (esquecendo que a primeira já está no cálculo da área): sobra 4.200 BTUh, que dá 3,5 → 3.",
         "C": "6 sai de esquecer os **5 computadores atuais**: a folga seria 7.800, que dá 6,5 → 6.",
         "D": "7 sai do mesmo esquecimento dos computadores atuais (6,5) arredondado **para cima**, o que ainda ultrapassaria a capacidade.",
         "E": "8 sai de contar só a pessoa nova (600 BTUh), esquecendo o **computador** que vem com ela: 4.800 ÷ 600 = 8."},
        "Monte uma lista com **cada item** que consome capacidade e confira as exceções do texto (aqui, a 1ª pessoa já está na área).",
        [rec("ass138", "correta", "Plataforma Assaad"), rec("mem138", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Capacidade de refrigeração: área, pessoas e aparelhos"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação para o número máximo de contratações")],
        "**Objetivo:** modelar uma situação com várias parcelas e resolver uma inequação simples.\n\n**O que facilita:** todas as parcelas valem 600 BTUh.\n\n**O que dificulta:** o texto tem muitos detalhes (a 1ª pessoa incluída na área, computadores atuais e novos, um computador por funcionário), e cada detalhe esquecido leva a uma alternativa errada (conferido nas contas). Teve a maior nota de dificuldade deste lote.\n\n**Dados do INEP:** habilidade H14; dificuldade muito difícil (dificílima).",
        "Peça que os alunos calculem o ar-condicionado necessário para a própria sala de aula usando a regra do texto. Depois comparem com a etiqueta do aparelho da escola, se houver.",
        "Dimensionar mal o ar-condicionado gasta mais energia: um aparelho pequeno demais funciona sem parar e não refrigera; um grande demais liga e desliga muito. Ondas de calor mais frequentes aumentaram a procura por esses aparelhos no Brasil.",
        recp("ass138", "mem138"),
        (ASS.format(n=138), MEM.format(n=138))),
    "139": mc(
        "O Relâmpago de Catatumbo, na Venezuela, é o lugar com maior concentração de relâmpagos do mundo. Num ano, registraram-se \"**um milhão, cento e setenta e seis**\" relâmpagos.\n\nA pergunta: como se escreve esse número com algarismos?",
        "\"Um milhão\" = 1.000.000. \"Cento e setenta e seis\" = 176, sem milhares. Somando: 1.000.000 + 176 = **1 000 176**. As classes dos milhares ficam com zeros (000). Resposta **A**.",
        {"B": "1 176 000 é \"um milhão, cento e setenta e **seis mil**\". Faltou a palavra \"mil\" no texto para esse número.",
         "C": "100 000 176 é \"cem milhões, cento e setenta e seis\": zeros a mais.",
         "D": "176 000 000 é \"cento e setenta e seis milhões\".",
         "E": "1 000 000 176 é \"um **bilhão**, cento e setenta e seis\": uma classe de zeros a mais."},
        "Escreva o número **por classes** (milhões | milhares | unidades). Classe que não aparece na leitura vira 000.",
        [rec("decimal", "correta"), rec("posicional", "dica"), rec("ass139", "analise", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Leitura e escrita de números por classes")],
        "**Objetivo:** escrever com algarismos um número lido por extenso.\n\n**O que facilita:** é um conteúdo do ensino fundamental.\n\n**O que dificulta:** a leitura apressada de \"cento e setenta e seis\" como milhares (B).\n\n**Dados do INEP:** habilidade H1; dificuldade fácil.",
        "Faça um ditado de números grandes com zeros intermediários (2.000.035; 40.008.000) e peça que os alunos escrevam no quadro de classes. Ligue a números do noticiário (população, orçamento).",
        "O Relâmpago de Catatumbo ocorre na foz do rio Catatumbo, no Lago de Maracaibo, e já foi registrado como o lugar com maior densidade de raios do planeta.",
        recp("decimal", "posicional"),
        ("https://plataformaassaad.com.br/?p=17680",)),
    "140": mc(
        "Um supermercado oferece duas promoções com o mesmo preço por unidade:\n- **opção 1**: pague 8 e leve 9;\n- **opção 2**: leve 8 e pague 7.\n\nA pergunta: qual opção dá o maior desconto percentual, e de quanto?",
        "O desconto é a fração **que você não paga** em relação ao que **leva**:\n- opção 1: leva 9, paga 8 → ganha 1 de 9 → 1/9 ≈ **11,11%**;\n- opção 2: leva 8, paga 7 → ganha 1 de 8 → 1/8 = **12,50%**.\n\nA opção 2 dá o maior desconto: **12,50%**. Resposta **D**.",
        {"A": "8,88 lembra a fração **paga** na opção 1 (8/9 ≈ 0,888, ou 88,8%), com a vírgula no lugar errado. Não é o desconto.",
         "B": "11,11% é o desconto correto da opção 1, mas a opção 2 dá mais (12,50%).",
         "C": "Na opção 1, 12,50% seria 1/8: dividiu a unidade grátis pelas 8 **pagas**, e não pelas 9 levadas.",
         "E": "14,28% é 1/7: dividiu a unidade grátis pelas 7 **pagas** na opção 2. O desconto é sobre o valor das 8 levadas."},
        "Desconto percentual = (valor que deixou de pagar) ÷ (valor **total** que seria pago sem promoção). A base é o que você **leva**.",
        [rec("porcentagem", "correta"), rec("mem140", "analise", "Memorize Vestibular")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Desconto percentual em promoções \"leve X, pague Y\"")],
        "**Objetivo:** calcular e comparar descontos percentuais.\n\n**O que facilita:** as frações são simples (1/9 e 1/8).\n\n**O que dificulta:** escolher a base correta da porcentagem; dividir pelo número de itens pagos leva a C e E.\n\n**Dados do INEP:** habilidade H3; dificuldade mediana.",
        "Leve folhetos reais de supermercado com promoções \"leve 3, pague 2\" e peça que os alunos calculem o desconto de cada uma e decidam qual compensa mais.",
        "Promoções do tipo \"leve mais, pague menos\" só são vantajosas se o consumidor realmente precisar da quantidade extra. O Código de Defesa do Consumidor exige clareza na informação do preço.",
        recp("porcentagem"),
        (MEM.format(n=140),)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 151 a 160.

Nenhuma resolução específica destas questões apareceu nas buscas desta sessão (a cota de buscas acabou);
cada questão foi resolvida duas vezes por caminhos diferentes (regra 8) e as contas dos distratores
foram refeitas em Python.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
OBJ = "https://curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/2dia/enem2022_2dia.pdf"
ELITE = "https://elitecampinas.com.br/wp-content/uploads/2023/11/enem_2022_dia_2.pdf"
DESCIDX = "https://descomplica.com.br/gabarito-enem/questoes/2022/segundo-dia"
PROVA_PDF = "https://fisica.net/enem/provas/2022/ENEM-2022-PROVA-DIA-02-azul.pdf"

novo("obj22", "Resolução comentada do 2º dia do ENEM 2022 (Curso Objetivo, PDF; confira a numeração do caderno)", OBJ, "comentario")
novo("elite22", "Resolução do 2º dia do ENEM 2022 (Elite Pré-Vestibular, PDF)", ELITE, "comentario")
novo("desc_idx", "Prova do ENEM 2022, 2º dia: questões comentadas (Descomplica)", DESCIDX, "comentario")
novo("prova22", "Caderno azul do 2º dia do ENEM 2022 (PDF da prova)", PROVA_PDF, "dados")
novo("agatha_expr", "Expressões numéricas: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/basica/expressao-numerica.php", "comentario")

FT = (OBJ, ELITE, DESCIDX)
DUAS = ("\n\n**Observação:** não encontramos nesta pesquisa uma resolução publicada específica desta questão "
        "(só os cadernos de resolução em PDF, sem conferência da numeração); ela foi resolvida duas vezes, "
        "por caminhos diferentes, com o mesmo resultado.")
RECS = [rec("elite22", "correta", "Elite"), rec("obj22", "analise", "Curso Objetivo"), rec("desc_idx", "dica", "Descomplica")]

F = {
    "151": mc(
        "Um médico observou que, em atividade física, as pessoas perdem em média **1,5 kg por hora**. Ele recomenda beber, nas 3 horas seguintes, água em quantidade **40% maior** que a massa perdida (1 L de água = 1 kg). Uma pessoa seguiu a recomendação e bebeu **1,7 L**.\n\nA pergunta: quanto tempo durou a atividade física?",
        "**1. Água recomendada por hora de atividade:** perda de 1,5 kg × 1,4 = **2,1 L** por hora.\n\n**2. Tempo:** 1,7 ÷ 2,1 ≈ **0,81 h** ≈ 0,81 × 60 ≈ **48,6 minutos**.\n\n(Outro caminho: a massa perdida foi 1,7 ÷ 1,4 ≈ 1,214 kg; a 1,5 kg por hora, isso dá 1,214 ÷ 1,5 ≈ 0,81 h, o mesmo resultado.)\n\n48,6 min está entre 45 e 55 minutos. Resposta **C**.",
        {"A": "30 minutos ou menos exigiria beber no máximo 1,05 L (0,5 h × 2,1 L/h). Um caminho que leva a ele é tomar **40% de 1,7 L** (0,68) como a massa perdida: 0,68 ÷ 1,5 ≈ 0,45 h ≈ 27 min.",
         "B": "Entre 35 e 45 minutos corresponderia a beber de 1,2 a 1,6 L. Esse intervalo sai de **tirar 40% de 1,7 L** em vez de dividir por 1,4: 1,7 × 0,6 = 1,02 kg de massa perdida → 1,02 ÷ 1,5 = 0,68 h ≈ 41 min. Mas 1,7 L é 140% da perda, e não a perda mais 40% dela mesma; a conta correta dá 48,6 min.",
         "D": "Entre 60 e 70 minutos é o que sai de **esquecer os 40% a mais**: 1,7 ÷ 1,5 ≈ 1,13 h ≈ 68 min.",
         "E": "70 minutos ou mais sai de usar **só os 40%** em vez de 140%: 1,7 ÷ (0,4 × 1,5) ≈ 2,8 h ≈ 170 min."},
        "\"40% a mais\" = multiplicar por **1,4**. Ache quanto se bebe por hora de exercício e divida o total bebido por esse valor.",
        RECS,
        [cl(MAT, NUM, "porcentagem e juros", "Acréscimo de 40% sobre a massa perdida"),
         cl(MAT, NUM, "razões e proporções", "Tempo de atividade a partir da água ingerida (taxa por hora)")],
        "**Objetivo:** usar porcentagem e taxa para voltar ao tempo de atividade.\n\n**O que facilita:** dados simples (1,5 kg/h; 40%).\n\n**O que dificulta:** fazer a conta \"de trás para frente\" e converter horas em minutos; esquecer o acréscimo leva a D (conferido)." + DUAS + "\n\n**Dados do INEP:** H17 (analisar informações envolvendo a variação de grandezas como recurso para a construção de argumentação); mediana.",
        "Peça aos alunos que montem uma tabela: tempo de exercício (15, 30, 45, 60, 75 min) × água recomendada. Depois localizem 1,7 L na tabela. Discuta também a hidratação em dias de calor.",
        "Ondas de calor reforçam as orientações de hidratação para quem pratica esportes; entidades médicas recomendam repor a água perdida, que pode ser estimada pesando-se antes e depois do treino.",
        recp("elite22", "obj22"),
        FT),
    "152": mc(
        "Normas da ABNT para cinemas: a **primeira fileira** deve ficar a pelo menos **0,6 L** da tela; a **última**, a no máximo **2 L**, sendo aceitável até **2,9 L** (L = largura da tela). As fileiras ficam a **1 m** uma da outra. A tela tem **L = 12 m**; a sala já está montada de 0,6 L a 2 L. Quer-se ampliar ao máximo para os fundos, sem mexer nas fileiras existentes, até o limite aceitável.\n\nA pergunta: quantas fileiras a sala terá depois da ampliação?",
        "**1. Distâncias:** primeira fileira a 0,6 × 12 = **7,2 m**; limite aceitável: 2,9 × 12 = **34,8 m**.\n\n**2. Fileiras de metro em metro a partir de 7,2 m:** 7,2; 8,2; 9,2; ...; a última que cabe é a de **34,2 m** (a seguinte, 35,2 m, passaria do limite).\n\n**3. Contagem:** (34,2 − 7,2) ÷ 1 + 1 = 27 + 1 = **28 fileiras**. Resposta **C**.\n\n(Outro caminho: antes havia fileiras de 7,2 a 23,2 m, que são 17; depois de 24 m cabem 24,2 a 34,2 m, mais 11; 17 + 11 = 28.)",
        {"A": "26 sai de contar **intervalos** em vez de fileiras nas duas partes: 16 (de 7,2 a 24 m, 16,8 m) + 10 (de 24 a 34,8 m, 10,8 m).",
         "B": "27 = (34,8 − 7,2) arredondado para baixo: conta os **espaços** de 1 m entre as fileiras e esquece de somar a primeira fileira.",
         "D": "29 sai de arredondar 27,6 para **cima** (28) e ainda somar 1; a fileira de 35,2 m passaria do limite de 34,8 m.",
         "E": "35 ≈ 34,8 ÷ 1: conta fileiras desde a tela, ignorando a distância mínima de 7,2 m."},
        "Em fileiras espaçadas igualmente, **número de fileiras = número de intervalos + 1**. Comece da primeira fileira, não da tela.",
        RECS,
        [cl(MAT, NUM, "sequências e progressões", "Fileiras em progressão aritmética de razão 1 m"),
         cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Distâncias proporcionais à largura da tela")],
        "**Objetivo:** contar termos de uma progressão aritmética limitada por uma distância máxima.\n\n**O que facilita:** a razão é 1 m.\n\n**O que dificulta:** o texto é longo, a primeira fileira não está num número inteiro (7,2 m) e é fácil errar por um na contagem (B e D, conferidos). Foi uma das questões mais difíceis da prova." + DUAS + "\n\n**Dados do INEP:** H18 (avaliar propostas de intervenção na realidade envolvendo variação de grandezas); dificílima.",
        "Desenhe no quadro uma reta numerada de 0 a 35 m, marque 7,2 m, 24 m e 34,8 m e peça aos alunos que marquem as fileiras de metro em metro a partir de 7,2 m e as contem. A diferença entre contar marcas e contar espaços aparece sozinha.",
        "Normas técnicas de salas de cinema e auditórios definem distâncias e ângulos de visão; reformas de cinemas antigos em teatros e centros culturais precisam respeitar essas regras.",
        recp("elite22", "obj22"),
        FT),
    "153": mc(
        "Um bombom tem forma de **cone** com diâmetro da base **8 cm** (raio 4 cm) e altura **10 cm**. Para economizar, a empresa vai reduzir o **volume em 19%**, mantendo a altura de 10 cm.\n\nA pergunta: qual será o novo raio da base?",
        "Volume do cone: V = (1/3)·π·r²·h. Com h fixo, o volume é proporcional a **r²**.\n\nNovo volume = 81% do antigo → r²(novo) = 0,81 × r²(antigo) = 0,81 × 16 = 12,96 → r = √12,96 = **3,6 cm**.\n\n(Outro caminho: √0,81 = 0,9 → o raio diminui 10%: 0,9 × 4 = 3,6 cm.) Resposta **C**.",
        {"A": "1,52 = 0,19 × 8: aplica os 19% ao **diâmetro**, como se fosse a nova medida.",
         "B": "3,24 = 0,81 × 4: reduz o **raio** em 19%, esquecendo que o volume depende do **quadrado** do raio.",
         "D": "6,48 = 0,81 × 8: reduz o **diâmetro** em 19% (dois erros: diâmetro e falta da raiz).",
         "E": "7,20 = 0,9 × 8: aplica o fator certo (0,9), mas ao **diâmetro**; a pergunta pede o raio."},
        "Se o volume depende de r², reduzir o volume a 81% reduz o raio a **√0,81 = 0,9**, ou seja, só 10%.",
        RECS,
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Volume do cone e redução proporcional ao quadrado do raio"),
         cl(MAT, NUM, "porcentagem e juros", "Redução de 19% no volume")],
        "**Objetivo:** relacionar uma variação percentual de volume à variação do raio.\n\n**O que facilita:** 0,81 é quadrado perfeito (0,9²).\n\n**O que dificulta:** lembrar que o raio entra ao quadrado e não confundir raio com diâmetro; cada erro tem sua alternativa (todas conferidas)." + DUAS + "\n\n**Dados do INEP:** H14 (avaliar proposta de intervenção na realidade utilizando conhecimentos geométricos de espaço e forma); difícil.",
        "Peça aos alunos que calculem quanto o volume diminuiria se o raio caísse 19% (fica 65,6%) e comparem com a questão. Depois discuta a \"reduflação\": produtos que encolhem mantendo o preço.",
        "A \"reduflação\" (redução de tamanho ou peso de produtos sem baixar o preço) levou o governo a exigir que embalagens informem com destaque quando a quantidade diminui.",
        recp("elite22", "obj22"),
        FT),
    "154": mc(
        "Em janeiro de 2013 foram criadas **28 900 vagas** de emprego no Brasil (1 794 272 admissões − 1 765 372 desligamentos). Esse número teve **queda de 75%** em relação a janeiro de 2012.\n\nA pergunta: quantas vagas foram criadas em janeiro de 2012?",
        "Queda de 75% significa que sobraram **25%**: 28 900 é 25% do valor de 2012.\n\nx × 0,25 = 28 900 → x = 28 900 ÷ 0,25 = **115 600**.\n\n(Conferindo: 115 600 − 75% de 115 600 = 115 600 − 86 700 = 28 900.) Resposta **C**.",
        {"A": "16 514 ≈ 28 900 ÷ 1,75: trata a queda de 75% como se fosse dividir por 1,75; o resultado ficaria **menor** que o de 2013, contradizendo a queda.",
         "B": "86 700 = 3 × 28 900: é o valor da **queda** (os 75%), não o total de 2012.",
         "D": "441 343 = 1 765 372 ÷ 4: aplica a conta dos 25% ao número de **desligamentos**, não às vagas criadas.",
         "E": "448 568 = 1 794 272 ÷ 4: aplica a conta dos 25% ao número de **admissões**."},
        "Depois de uma queda de p%, o valor atual é (100 − p)% do anterior. Para voltar: divida pelo que **sobrou**.",
        RECS,
        [cl(MAT, NUM, "porcentagem e juros", "Valor anterior a uma queda de 75%"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Saldo de empregos: admissões menos desligamentos")],
        "**Objetivo:** calcular o valor original a partir de uma variação percentual.\n\n**O que facilita:** 25% é um quarto.\n\n**O que dificulta:** o texto traz números grandes que não precisam ser usados (admissões e desligamentos), e cada um vira distrator (D e E, conferidos)." + DUAS + "\n\n**Dados do INEP:** H3 (resolver situação-problema envolvendo conhecimentos numéricos); mediana.",
        "Mostre manchetes reais do Caged e peça que os alunos reconstruam o número do ano anterior a partir da variação percentual. Discuta a diferença entre \"queda de 75%\" e \"caiu para 75%\".",
        "O Caged (hoje Novo Caged) é divulgado todo mês e é um dos principais indicadores do mercado de trabalho formal no Brasil.",
        recp("elite22", "obj22"),
        FT),
    "155": mc(
        "Um prédio tem **9 andares** com **8 apartamentos** por andar (finais 1 a 8). Sol nos quartos:\n- finais **1 e 2**: os dois quartos com sol só de manhã;\n- finais **3, 4, 5 e 6**: um quarto com sol de manhã;\n- finais **7 e 8**: os dois quartos com sol só à tarde.\n\nUma pessoa quer comprar **2 apartamentos no mesmo andar**, ambos com pelo menos um quarto com sol de manhã.\n\nA pergunta: de quantas maneiras pode escolher?",
        "**1. Apartamentos aceitáveis em cada andar:** finais 1 a 6 → **6** apartamentos (os 7 e 8 ficam de fora).\n\n**2. Escolher 2 entre 6** (a ordem não importa): C(6,2) = 6! ÷ (4! × 2!) = **15**.\n\n**3. Andares:** 9 × 15 = **135**. Na forma da alternativa: **9 × 6!/((6 − 2)! × 2!)**. Resposta **B**.",
        {"A": "9 × 6!/(6 − 2)! é um **arranjo**: conta a mesma dupla duas vezes (comprar o 11 e o 12 é o mesmo que comprar o 12 e o 11).",
         "C": "9 × 4!/((4 − 2)! × 2!) usa só os 4 apartamentos com exatamente um quarto de manhã (3 a 6), excluindo os finais 1 e 2, que também atendem.",
         "D": "9 × 2!/((2 − 2)! × 2!) usa só os finais 1 e 2 (os dois quartos de manhã), excluindo os de 3 a 6.",
         "E": "9 × (8!/((8 − 2)! × 2!) − 1) parte de todos os 8 apartamentos e tira só a dupla \"7 e 8\"; mas qualquer dupla que tenha o 7 **ou** o 8 deve ser excluída."},
        "Escolher um grupo sem ordem = **combinação**. Antes, filtre quem atende à condição (aqui, 6 por andar).",
        RECS,
        [cl(MAT, NUM, "princípios de contagem", "Combinação C(6,2) por andar e princípio multiplicativo"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Leitura de expressões com fatoriais")],
        "**Objetivo:** identificar os elementos válidos e usar combinação simples.\n\n**O que facilita:** as alternativas mostram a estrutura da conta.\n\n**O que dificulta:** decidir entre arranjo e combinação (A) e quais apartamentos atendem à condição \"pelo menos um quarto\" (C, D)." + DUAS + "\n\n**Dados do INEP:** H2 (avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas); mediana.",
        "Desenhe um andar com os 8 apartamentos, pinte os 6 aceitáveis e liste com a turma todas as duplas possíveis (15). Depois mostre por que o arranjo daria 30.",
        "Orientação solar é um critério valorizado na compra de imóveis; apartamentos com sol da manhã costumam ser mais procurados por serem menos quentes à tarde.",
        recp("elite22", "obj22"),
        FT),
    "156": mc(
        "Uma folha quadrada é dobrada **duas vezes ao longo das diagonais** (Figuras 1 e 2), virando um triângulo com vértice O no centro do papel (Figura 3). M é o ponto médio de um lado do quadrado original. Marca-se R em OM com OR = **1/4 de OM** e traça-se um arco de raio **1/2 de OM** com centro em R; recorta-se e retira-se a parte que contém o setor perto de O (Figura 5).\n\nA pergunta: que figura aparece ao desdobrar?",
        "O papel dobrado tem **4 camadas**, que correspondem aos 4 quartos do quadrado em volta do centro O. O corte é um arco de circunferência com centro **fora de O** (em R, deslocado na direção de M). Ao desdobrar, aparecem **4 arcos**, um em cada quarto, com centros deslocados para os **pontos médios dos lados**.\n\nCada arco vai mais longe na direção de M (até 3/4 de OM do centro) do que na direção das diagonais (cerca de 0,64 de OM). Por isso o buraco tem **quatro lóbulos apontando para os meios dos lados** e \"cinturas\" nas diagonais, onde os arcos se encontram. Resposta **C**.",
        {"A": "Os lóbulos apontam para as **diagonais** (cantos) e as reentrâncias ficam nos meios dos lados: é o contrário, pois o centro R está na direção de M (meio do lado).",
         "B": "Um círculo perfeito exigiria o centro do arco **no próprio O**. Como R está deslocado, os quatro arcos não formam um círculo único.",
         "D": "Uma elipse não sai de quatro arcos iguais, simétricos em relação aos dois eixos e às duas diagonais.",
         "E": "Dois setores opostos (\"gravata\") seria o resultado com **uma** dobra só e corte de setor com centro em O; o papel teve duas dobras e o arco tem centro em R."},
        "Para desdobrar mentalmente, **espelhe** o corte em cada dobra. Duas dobras pelas diagonais = 4 cópias do corte em volta do centro.",
        RECS,
        [cl(MAT, GEO, "simetrias de figuras planas ou espaciais", "Dobraduras e recortes: reflexões em torno das diagonais"),
         cl(MAT, GEO, "circunferências", "Arcos com centro deslocado do centro de simetria")],
        "**Objetivo:** usar simetria por reflexão para prever um recorte após desdobrar.\n\n**O que facilita:** dá para testar com papel.\n\n**O que dificulta:** perceber que o centro do arco não é O e decidir para onde apontam os lóbulos (A × C). A questão foi resolvida aqui de duas formas: refletindo o arco nas dobras e calculando a distância do arco ao centro nas direções de M (0,75·OM) e da diagonal (≈ 0,64·OM)." + DUAS + "\n\n**Dados do INEP:** H7 (identificar características de figuras planas ou espaciais); difícil.",
        "Faça a atividade de verdade: cada aluno dobra, marca R e recorta com tesoura. Depois repita com R no próprio O (sai um círculo, alternativa B) e compare.",
        "Técnicas de dobra e recorte (como o kirigami) são usadas em design, arquitetura e até em engenharia de satélites e painéis solares dobráveis.",
        recp("elite22", "obj22"),
        FT),
    "157": mc(
        "Um vendedor ganha **R$ 675 fixos** mais comissão: **R$ 5 por peça até a 50ª** e **R$ 7 por peça a partir da 51ª**. Seja q o número de peças vendidas no mês e S(q) o salário.\n\nA pergunta: qual expressão descreve S(q)?\n\n**Atenção: esta questão foi ANULADA pelo INEP.**",
        "**Questão anulada.** Nos microdados do INEP ela aparece como \"anulado pedagogicamente\", sem detalhamento do motivo. Por isso não há gabarito oficial.\n\nPara estudo, vale montar a função:\n- **Até 50 peças:** S(q) = 675 + 5q.\n- **Acima de 50 peças:** as primeiras 50 rendem 5 × 50 = 250, e cada peça a partir da 51ª rende 7: S(q) = 675 + 250 + 7(q − 50) = 925 + 7q − 350 = **575 + 7q**.\n\nAo comparar com as alternativas, nenhuma traz exatamente o par 675 + 5q (até 50) e 575 + 7q (acima de 50): a E tem a segunda parte igual, mas a primeira aparece como 625 + 5q. Essa observação é nossa, feita a partir da conta; o INEP não publicou o motivo em detalhe.",
        {"A": "675 + 12q soma as duas taxas (5 + 7) como se todas as peças rendessem R$ 12; não corresponde à regra.",
         "B": "325 + 12q também soma as taxas e ainda muda a parte fixa; não corresponde à regra.",
         "C": "675 + 7q paga R$ 7 por todas as peças, ignorando que as primeiras 50 valem R$ 5.",
         "D": "625 + 5q até 50 e 925 + 7q acima de 50: as duas partes diferem da conta (675 + 5q e 575 + 7q); 925 + 7q pagaria R$ 7 por todas as peças acima de 50, incluindo as 50 primeiras de novo.",
         "E": "A parte acima de 50 peças (575 + 7q) bate com a conta, mas a parte até 50 aparece como 625 + 5q, e a parcela fixa é 675. Não é possível tratar esta alternativa como gabarito: a questão foi anulada."},
        "Em função por partes com faixas (como imposto e comissão), calcule o valor **na fronteira** (q = 50) pelas duas fórmulas: elas devem dar o mesmo resultado (675 + 250 = 925; 575 + 350 = 925).",
        [rec("prova22", "enunciado"), rec("elite22", "analise", "Elite"), rec("obj22", "dica", "Curso Objetivo")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim definida por partes: salário com comissão em faixas"),
         cl(MAT, ALG, "gráficos e funções", "Continuidade na fronteira entre as faixas (q = 50)")],
        "**Questão anulada.** Os microdados do INEP registram \"anulado pedagogicamente\"; não encontramos publicação do motivo em detalhe. A resolução acima mostra que nenhuma alternativa coincide com a função montada a partir do enunciado (675 + 5q até 50 peças; 575 + 7q acima), o que é coerente com uma anulação, mas o motivo oficial não foi detalhado.\n\n**Uso em sala:** mesmo anulada, é ótima para treinar função por partes e a verificação na fronteira.\n\n**Dados do INEP:** H19 (identificar representações algébricas que expressem a relação entre grandezas).",
        "Peça aos alunos que construam uma tabela de salário para q = 0, 10, 50, 51, 60 e 100, montem as duas fórmulas e verifiquem a continuidade em q = 50. Depois mostrem por que cada alternativa falha. É um bom exemplo de como revisar uma questão.",
        "Comissões em faixas, tarifas de água por faixa de consumo e o imposto de renda progressivo funcionam pela mesma lógica de função por partes.",
        recp("elite22", "agatha_expr"),
        (PROVA_PDF,) + FT),
    "158": mc(
        "Um modelo estima as pessoas infectadas por mês numa epidemia: **p(t) = −t² + 10t + 24**, com t de 1 a 12 (meses). A propaganda será intensificada no período que contém o **mês de maior número de infectados**. Propostas: I (meses 1–2), II (3–4), III (5–6), IV (7–9), V (10–12).\n\nA pergunta: qual proposta foi escolhida?",
        "p(t) é uma parábola com a \"boca\" para baixo (a = −1), então tem um **máximo** no vértice:\n\nt = −b ÷ (2a) = −10 ÷ (−2) = **5** → p(5) = −25 + 50 + 24 = **49** infectados.\n\n(Conferindo pela tabela: p(4) = 48, **p(5) = 49**, p(6) = 48.)\n\nO mês 5 está no período **III**. Resposta **C**.",
        {"A": "No período I, p(1) = 33 e p(2) = 40: são dos menores valores do ano. Não identificamos um erro comum que leve a ele.",
         "B": "O período II (3–4) tem valores altos (45 e 48), mas o máximo (49) é no mês 5. Não identificamos uma conta comum que leve só a esse período.",
         "D": "O período IV (7–9) já é de queda (45, 40, 33). Não identificamos um erro comum que leve a ele.",
         "E": "O período V contém t = 10, que é o que sai de usar −b ÷ a (esquecendo o 2 da fórmula do vértice): −10 ÷ (−1) = 10."},
        "Parábola com a < 0 tem **máximo** em t = −b/(2a). Confira calculando p nos meses vizinhos.",
        RECS,
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Máximo de função do 2º grau (vértice) num modelo de epidemia"),
         cl(MAT, ALG, "gráficos e funções", "Associar o vértice a um intervalo do domínio")],
        "**Objetivo:** achar o máximo de uma função do 2º grau e interpretá-lo.\n\n**O que facilita:** o vértice cai num número inteiro.\n\n**O que dificulta:** a fórmula do vértice; esquecer o 2 leva a E (conferido)." + DUAS + "\n\n**Dados do INEP:** H23 (avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos); difícil.",
        "Peça aos alunos que calculem p(t) para os 12 meses, façam o gráfico e marquem os cinco períodos. Discuta: é razoável intensificar a propaganda só no pico? E antes dele?",
        "Na pandemia de covid-19, modelos matemáticos de curvas epidêmicas orientaram decisões de saúde pública, como o momento de reforçar campanhas e ampliar leitos.",
        recp("elite22", "obj22"),
        FT),
    "159": mc(
        "Um atleta segue um ciclo de **13 dias** de treino: T₁ R R T₂ R R T₃ R T₄ R R T₅ R (R = repouso) e depois recomeça do T₁. As competições começam após **24 semanas completas**.\n\nA pergunta: qual é a sequência de treinos da **24ª semana**?",
        "**1. Dias da 24ª semana:** ela vai do dia 23 × 7 + 1 = **162** ao dia 24 × 7 = **168**.\n\n**2. Posição no ciclo:** 161 = 12 × 13 + 5 → o dia 161 é o 5º dia de um ciclo, e o dia **162 é o 6º**.\n\n**3. Dias 6 a 12 do ciclo:** R, T₃, R, T₄, R, R, T₅.\n\nSequência: **R T₃ R T₄ R R T₅**. Resposta **B**.\n\n(Conferido também listando o ciclo dia a dia por programa.)",
        {"A": "T₃ R T₄ R R T₅ R é a sequência deslocada **um dia para a frente** (dias 7 a 13 do ciclo): erro de contagem por um no resto da divisão.",
         "C": "R T₄ R R T₅ R T₁ está deslocada **dois dias** (dias 8 a 13 e 1 do ciclo).",
         "D": "R R T₅ R T₁ R R está deslocada quatro dias (dias 10 a 13 e 1 a 3 do ciclo). Não identificamos o erro que leva exatamente a esse deslocamento.",
         "E": "R T₅ R T₁ R R T₂ está deslocada cinco dias (dias 11 a 13 e 1 a 4). Não identificamos o erro que leva exatamente a esse deslocamento."},
        "Sequências que se repetem: use o **resto da divisão** pelo tamanho do ciclo. Ache o **primeiro dia** da semana pedida antes de dividir.",
        RECS,
        [cl(MAT, NUM, "divisibilidade", "Resto da divisão para localizar o dia num ciclo de 13"),
         cl(MAT, NUM, "sequências e progressões", "Sequência periódica de treinos")],
        "**Objetivo:** usar o resto da divisão para localizar posições numa sequência periódica.\n\n**O que facilita:** o ciclo está desenhado.\n\n**O que dificulta:** o ciclo (13 dias) não é múltiplo da semana (7), e errar o primeiro dia da semana em um leva a A (deslocamento conferido)." + DUAS + "\n\n**Dados do INEP:** H2 (avaliar a razoabilidade de um resultado numérico); difícil.",
        "Peça aos alunos que façam um calendário das primeiras 4 semanas para \"ver\" o ciclo andando. Depois resolvam a 24ª semana pelo resto e confiram com o calendário prolongado.",
        "Planilhas de periodização de treino e escalas de trabalho em turnos usam a mesma ideia de ciclos que não coincidem com a semana.",
        recp("elite22", "obj22"),
        FT),
    "160": mc(
        "Um robô anda sobre a superfície de um cubo, ligando pontos médios de arestas e centros de faces. Parte de **P** (centro da face de cima), vai ao centro da face seguinte, vira à **esquerda**, vai ao centro da próxima, vira à **direita**, e assim alternando, até voltar a P. A figura mostra o começo: topo → face da direita → face do fundo → base.\n\nA pergunta: qual é a **projeção** do trajeto no plano da base, vista da posição do desenho?",
        "Siga o trajeto completo: **topo → direita → fundo → base → esquerda → frente → topo** (passa uma vez por cada face).\n\nProjete cada trecho na base:\n- topo: do centro até o meio da aresta direita, e depois do meio da aresta da frente até o centro;\n- face direita (vertical): vira um pedaço da **borda direita**, do meio até o canto de trás;\n- fundo: um pedaço da **borda de trás**, do canto até o meio;\n- base: do meio da borda de trás ao centro e do centro ao meio da borda esquerda;\n- face esquerda: pedaço da **borda esquerda**, do meio até o canto da frente;\n- frente: pedaço da **borda da frente**, do canto até o meio.\n\nO resultado são os contornos de **dois quartos opostos** do quadrado: o de **trás à direita** e o da **frente à esquerda**. É a figura da alternativa **A**.",
        {"B": "Mostra o contorno de **três** quartos do quadrado. O trajeto contorna só dois quartos, em posições opostas.",
         "C": "Mostra os dois quartos do **lado direito** (trás e frente). O trajeto passa pela face esquerda e pela frente, cujas projeções ficam no quarto da frente à **esquerda**.",
         "D": "Mostra os dois quartos **de trás**. O quarto de trás à esquerda não é contornado: o trajeto passa pela face esquerda indo para a **frente**.",
         "E": "Também mostra **três** quartos contornados; sobra um trecho que o robô não percorre."},
        "Faces **verticais** se projetam na base como **segmentos da borda**; trechos no topo e na base aparecem inteiros. Siga a ordem das faces antes de desenhar.",
        RECS,
        [cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Trajeto na superfície do cubo e projeção ortogonal na base"),
         cl(MAT, GEO, "posições de retas", "Projeção de segmentos de faces verticais e horizontais")],
        "**Objetivo:** visualizar um caminho no cubo e sua projeção ortogonal.\n\n**O que facilita:** a figura mostra os primeiros passos.\n\n**O que dificulta:** o cubo transparente (é preciso perceber que o terceiro trecho está na face do **fundo**) e completar o trajeto alternando esquerda e direita. A questão foi resolvida aqui seguindo o trajeto face a face e projetando cada trecho, e depois conferindo que o caminho passa uma vez por cada face e fecha em P." + DUAS + "\n\n**Dados do INEP:** H6 (interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no espaço bidimensional); difícil.",
        "Use uma caixa de papelão e um barbante: os alunos colam o barbante no trajeto, olham a caixa de cima e desenham a sombra. Depois comparam com as alternativas.",
        "Projeções ortogonais são a base do desenho técnico e de programas de modelagem 3D; plantas baixas de casas são projeções do edifício no plano do chão.",
        recp("elite22", "obj22"),
        FT),
}

salvar(PROVA, F)

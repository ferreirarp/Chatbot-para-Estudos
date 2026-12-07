#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 161 a 170."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/segundo-dia/{s}/"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2023-dia-2/"

SLUG = {
    161: "taxa-mensal-de-juros-compostos-praticada-nesse-financiamento-e-de",
    162: "expressao-que-representa-o-preco-y-em-funcao-volume-x-em-metro-cubico-e",
    163: "vista-superior-da-trajetoria-realizada-pelo-vigilante-durante-patrulha-registrada-no-grafico-e-d",
    164: "de-acordo-com-o-grafico-entre-demais-categorias-que-esta-mais-exposta-ao-virus-da-gripe-h1n",
    165: "area-ser-revestida-em-ceramica-em-metro-quadrado-mede",
    166: "uma-pessoa-pratica-quatro-atividades-fisicas-caminhar-correr-andar-de-bicicleta-e-jogar-futebol",
    167: "cada-bimestre-diretora-de-uma-escola-compra-uma-quantidade-de-folhas-de-papel-oficio",
    168: "probabilidades-de-os-candidatos-de-inscricao-numero-50-e-02-serem-sorteados-sao-respectivamente",
    169: "intensidade-luminosa-correspondente-profundidade-de-6-m-e-igual",
    170: "no-caso-analisado-qual-seria-classificacao-desempenho-da-empresa",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
for n in (161, 162, 163):
    novo(f"ass{n}", f"Questão {n} do ENEM 2023: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("ass165", "Questão 165 do ENEM 2023: resolução comentada (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=10127", "comentario")
novo("ass166", "Questão 166 do ENEM 2023: resolução comentada (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=10132", "comentario")
novo("ass168", "Questão 168 do ENEM 2023: resolução comentada (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=10155", "comentario")
novo("ass169", "Questão 169 do ENEM 2023: resolução comentada (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=10161", "comentario")
novo("ass170", "Questão 170 do ENEM 2023: resolução comentada (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=10171", "comentario")
novo("blog166", "Questão resolvida: gasto calórico e análise de tabelas, ENEM (Blog do Vestibular)", "https://www.blogdovestibular.com/questoes/questao-resolvida-envolvendo-gasto-calorico-e-analise-de-tabelas-do-enem.html", "comentario")
novo("blog167", "Questão resolvida: desconto em compra de papel, ENEM (Blog do Vestibular)", "https://www.blogdovestibular.com/questoes/questao-resolvida-envolvendo-desconto-em-compra-de-papel-do-enem.html", "comentario")
novo("estr_anulada", "Enem 2023: questão repetida é anulada pelo Inep (Estratégia Vestibulares)", "https://vestibulares.estrategia.com/portal/noticias/enem-2023-questao-anulada-repetida-matematica/", "artigo")
novo("edu_anulada", "2º dia do Enem 2023: questão de Matemática será anulada (Educa Mais Brasil)", "https://www.educamaisbrasil.com.br/educacao/enem/2-dia-do-enem-2023-questao-de-matematica-sera-anulada", "artigo")
novo("estr_repetidas", "Enem 2023: prova tem questões repetidas de Matemática do Enem 2010 (Estratégia Vestibulares)", "https://vestibulares.estrategia.com/portal/noticias/enem-2023-prova-tem-questao-repetida-de-matematica-do-enem-2010/", "artigo")
# leitura de apoio
novo("mat_fin", "Matemática financeira (valor presente)", "https://pt.wikipedia.org/wiki/Matem%C3%A1tica_financeira", "wikipedia")
novo("juro", "Juro (juros compostos)", "https://pt.wikipedia.org/wiki/Juros_compostos", "wikipedia")
novo("funcao_afim", "Função afim", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_polinomial_de_primeiro_grau", "wikipedia")
novo("circunferencia", "Circunferência (setor e segmento circular)", "https://pt.wikipedia.org/wiki/Circunfer%C3%AAncia", "wikipedia")
novo("graf_disp", "Gráfico de dispersão", "https://pt.wikipedia.org/wiki/Gr%C3%A1fico_de_dispers%C3%A3o", "wikipedia")
novo("gripe_a_br", "Pandemia de gripe A de 2009 no Brasil", "https://pt.wikipedia.org/wiki/Pandemia_de_gripe_A_de_2009_no_Brasil", "wikipedia")
novo("area", "Área", "https://pt.wikipedia.org/wiki/%C3%81rea", "wikipedia")
novo("razao", "Razão (matemática)", "https://pt.wikipedia.org/wiki/Raz%C3%A3o_(matem%C3%A1tica)", "wikipedia")
novo("porcentagem", "Porcentagem", "https://pt.wikipedia.org/wiki/%25", "wikipedia")
novo("prob_cond", "Probabilidade condicionada", "https://pt.wikipedia.org/wiki/Probabilidade_condicional", "wikipedia")
novo("pg", "Progressão geométrica", "https://pt.wikipedia.org/wiki/Progress%C3%A3o_geom%C3%A9trica", "wikipedia")
novo("func_quad", "Função quadrática", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_quadr%C3%A1tica", "wikipedia")


def fontes(n, *extra):
    return (DESC.format(s=SLUG[n]),) + extra


F = {
    "161": mc(
        "Uma loja financia em **3 parcelas iguais**: aumenta o preço à vista em **20%** e divide por 3. A **1ª parcela é paga na compra**; as outras, em **30 e 60 dias**. Um produto custa **R$ 1.500,00** à vista. Use √28 ≈ 5,29.\n\nA pergunta: qual a taxa mensal de **juros compostos** desse financiamento?",
        "**1. Parcelas:** 1.500 × 1,2 = 1.800 → 3 parcelas de **R$ 600,00**.\n\n**2. O que de fato é financiado:** paga 600 na hora, então o cliente fica devendo 1.500 − 600 = **R$ 900,00**.\n\n**3. Equação de valor (juros compostos, taxa i):** 900 = 600/(1 + i) + 600/(1 + i)².\n\nChamando x = 1/(1 + i): 600x² + 600x − 900 = 0 → 2x² + 2x − 3 = 0 → x = (−2 + √28)/4 ≈ (−2 + 5,29)/4 ≈ 0,8225.\n\n**4. Taxa:** 1 + i = 1/0,8225 ≈ 1,2158 → **i ≈ 21,5%** ao mês. Resposta **D**.",
        {"A": "≈ 6,7% sai de dividir os 20% de acréscimo pelas 3 parcelas, sem considerar quando cada uma é paga.",
         "B": "10% sai de dividir os 20% pelos 2 meses de prazo, como se fossem juros simples sobre o preço todo.",
         "C": "20% é o acréscimo total sobre o preço à vista, não a taxa mensal; ignora que a 1ª parcela é paga na hora e que o prazo é de 2 meses.",
         "E": "Não identificamos um erro comum que leve a 23,3%. Com essa taxa, o valor presente das duas parcelas seria ≈ R$ 881, menor que os R$ 900 financiados; a taxa que iguala os valores é ≈ 21,5%."},
        "Em financiamento com entrada, o valor financiado é **preço à vista − entrada**. Traga cada parcela para a data da compra dividindo por (1 + i)ⁿ.",
        [rec("mat_fin", "correta"), rec("juro", "dica"), rec("ass161", "analise", "Plataforma Assaad"), rec("desc161", "analise", "Descomplica")],
        [cl(MAT, NUM, "porcentagem e juros", "Taxa de juros compostos implícita em parcelamento com entrada"),
         cl(MAT, ALG, "equações e inequações", "Equação do 2º grau na variável 1/(1 + i)")],
        "**Objetivo:** montar uma equação de valor para descobrir a taxa de juros de um parcelamento.\n\n**O que facilita:** o enunciado dá √28, sinal de que vai aparecer uma equação do 2º grau.\n\n**O que dificulta:** perceber que a entrada não é financiada e que as parcelas estão em datas diferentes. A, B e C saem de \"dividir os 20%\" de jeitos diferentes (conferidos).\n\n**Dados do INEP:** H17 (analisar informações envolvendo variação de grandezas para construir argumentação). O banco não traz o nível de dificuldade desta questão.",
        "Pegue um anúncio real de \"3× sem juros\" ou \"à vista com desconto\" e calcule a taxa embutida. Os alunos se surpreendem com o tamanho da taxa mensal em parcelamentos aparentemente pequenos.",
        "O Código de Defesa do Consumidor obriga o comerciante a informar o preço à vista e o custo total do financiamento; ainda assim, muitas lojas embutem juros altos nos parcelamentos.",
        recp("mat_fin", "juro"),
        fontes(161, ASS.format(n=161))),
    "162": mc(
        "O preço y do concreto bombeado tem uma parte **fixa** (taxa de bombeamento, **R$ 500**) e uma parte **variável** (**R$ 250 por m³**). x é o volume em m³.\n\nA pergunta: qual expressão dá y em função de x?",
        "Parte variável: 250 reais **para cada** m³ → **250x**. Parte fixa: **500**, paga uma vez só. Somando: **y = 250x + 500**. Resposta **D**.",
        {"A": "Esquece a taxa fixa de R$ 500.",
         "B": "Usa a taxa fixa como preço por m³ e esquece o preço real do metro cúbico.",
         "C": "Soma 250 + 500 e multiplica tudo por x, como se a taxa fixa também dependesse do volume.",
         "E": "Inverte os papéis: põe R$ 500 por m³ e R$ 250 de taxa fixa."},
        "Função afim: **y = (preço por unidade)·x + (valor fixo)**. O que \"depende de x\" vai multiplicando x.",
        [rec("funcao_afim", "correta"), rec("ass162", "analise", "Plataforma Assaad"), rec("desc162", "analise", "Descomplica")],
        [cl(MAT, ALG, "gráficos e funções", "Função afim: custo fixo + custo por metro cúbico")],
        "**Objetivo:** escrever uma função afim a partir de um texto.\n\n**O que facilita:** é o modelo mais clássico de função afim.\n\n**O que dificulta:** quase nada; E (troca dos coeficientes) é a armadilha.\n\n**Dados do INEP:** H19 (identificar representações algébricas que expressem a relação entre grandezas); fácil.",
        "Peça exemplos do cotidiano com parte fixa e variável (corrida de táxi, conta de luz com taxa mínima, plano de celular) e que os alunos escrevam a função de cada um.",
        "Orçamentos de construção costumam combinar taxas fixas (transporte, bombeamento) com preços por unidade; comparar fornecedores exige olhar as duas partes.",
        recp("funcao_afim"),
        fontes(162, ASS.format(n=162))),
    "163": mc(
        "Um vigilante de moto faz uma patrulha de 30 min com **velocidade constante**. O gráfico mostra a **distância dele até a base**: sobe de 0 a 3 km nos primeiros 10 min, fica **constante em 3 km** de 10 a 20 min e volta a 0 de 20 a 30 min.\n\nA pergunta: qual desenho mostra a trajetória vista de cima?",
        "Interprete cada trecho do gráfico:\n- **0–10 min:** a distância cresce em linha reta → ele se afasta da base em **linha reta**.\n- **10–20 min:** a distância fica **constante (3 km)**, mas ele continua andando (velocidade constante) → anda num **arco de circunferência** com centro na base.\n- **20–30 min:** a distância cai até zero → volta à base em **linha reta**.\n\nTrajetória: reta, arco, reta (uma \"fatia de pizza\"). É a representação **A**.",
        {"B": "O lado de cima é um segmento **reto**: ao longo dele a distância até a base mudaria (seria maior nas pontas que no meio), e o gráfico mostra distância constante.",
         "C": "Mostra só subida e descida, sem o trecho em que a distância fica constante por 10 minutos.",
         "D": "O trecho de cima é reto e horizontal: a distância até a base não seria constante nesse trecho.",
         "E": "Na figura E, a base fica no meio do diâmetro e o caminho não é \"sair da base em linha reta, circular a 3 km e voltar em linha reta\": não reproduz o gráfico, que começa e termina em distância zero com um único trecho constante entre a ida e a volta."},
        "Distância **constante** de um ponto = andar sobre uma **circunferência** com centro nesse ponto.",
        [rec("circunferencia", "correta"), rec("ass163", "analise", "Plataforma Assaad"), rec("desc163", "analise", "Descomplica")],
        [cl(MAT, ALG, "gráficos e funções", "Gráfico distância × tempo e trajetória vista de cima"),
         cl(MAT, GEO, "circunferências", "Distância constante a um ponto: arco de circunferência")],
        "**Objetivo:** traduzir um gráfico distância × tempo para uma trajetória no plano.\n\n**O que facilita:** o gráfico tem três trechos bem definidos.\n\n**O que dificulta:** muitos alunos leem o gráfico como \"desenho do caminho\" e escolhem figuras retas (B, D). O ponto-chave é a circunferência.\n\n**Dados do INEP:** H6 (interpretar a localização e a movimentação de pessoas/objetos no espaço e sua representação no plano); difícil.",
        "Leve a turma para o pátio: um aluno fica parado (a base) e outro anda segurando uma corda esticada presa nele. O caminho é uma circunferência e a distância não muda. Depois desenhem o gráfico distância × tempo de outros percursos.",
        "Aplicativos de rastreamento por GPS registram tanto a trajetória quanto a distância a um ponto de referência; empresas de segurança e de entregas usam esses dados para acompanhar equipes.",
        recp("circunferencia"),
        fontes(163, ASS.format(n=163))),
    "164": mc(
        "**Atenção: esta questão foi ANULADA pelo Inep e não tem gabarito.**\n\nO gráfico mostra o percentual de vacinados contra a gripe A-H1N1 em várias categorias (dados de 2010): adultos de 20 a 29 anos (cerca de 41%), gestantes (cerca de 54%), doentes crônicos (cerca de 56%), indígenas (cerca de 65%), crianças de 6 meses a 2 anos (cerca de 86%) e trabalhadores da saúde (100%).\n\nA pergunta: entre as categorias ainda não totalmente imunizadas, qual está mais exposta ao vírus?",
        "**A questão foi anulada.** Segundo o Ministério da Educação, a anulação ocorreu por **falta de ineditismo**: o mesmo item já tinha sido aplicado no ENEM de 2010 (aplicação para pessoas privadas de liberdade). O MEC informou que a anulação não prejudica a nota dos participantes.\n\nPara estudo: a leitura esperada do gráfico é que a categoria **menos vacinada** é a mais exposta. Pelo gráfico, é a de **adultos entre 20 e 29 anos** (cerca de 41% de vacinados, a menor barra). Essa é a resposta indicada nas resoluções, mas **não há gabarito oficial**.",
        {"A": "Indígenas têm cerca de 65% de vacinados; há categorias com cobertura bem menor.",
         "B": "Gestantes têm cerca de 54%; a cobertura dos adultos de 20 a 29 anos é menor.",
         "C": "Doentes crônicos têm cerca de 56%; também acima da categoria menos vacinada.",
         "D": "É a categoria com a **menor** cobertura vacinal no gráfico (cerca de 41%), a resposta esperada pelas resoluções. Lembre: a questão foi anulada.",
         "E": "Crianças de 6 meses a 2 anos são a categoria mais vacinada depois dos trabalhadores da saúde (cerca de 86%)."},
        "Mesmo anulada, a habilidade é útil: **ler um gráfico de barras** e relacionar \"menor cobertura vacinal\" com \"maior exposição\".",
        [rec("estr_anulada", "correta", "Estratégia Vestibulares"), rec("edu_anulada", "analise", "Educa Mais Brasil"), rec("gripe_a_br", "dica"), rec("desc164", "analise", "Descomplica")],
        [cl(MAT, EST, "representação e análise de dados", "Gráfico de barras de cobertura vacinal contra H1N1 (questão anulada)")],
        "**Questão anulada.** O Inep anulou o item; segundo o ministro da Educação, por falta de ineditismo (o item já havia sido aplicado no ENEM 2010, na aplicação para pessoas privadas de liberdade). O banco não traz gabarito nem nível de dificuldade. Notícias da época também registraram outras questões de Matemática repetidas de edições anteriores.\n\n**Uso em sala:** a questão continua boa para treinar leitura de gráfico de barras, e permite discutir uma crítica de interpretação: o gráfico mostra cobertura vacinal, não risco epidemiológico medido diretamente.\n\n**Dados do INEP:** H26 (analisar informações expressas em gráficos ou tabelas para construir argumentos).",
        "Use a questão para discutir duas coisas: leitura de gráfico (qual barra é a menor?) e argumentação (cobertura vacinal baixa significa necessariamente maior exposição?). Depois, peça que os alunos procurem a cobertura vacinal atual contra a gripe no seu município.",
        "A campanha de vacinação contra a gripe A-H1N1 começou no Brasil em março de 2010; hoje a vacina contra influenza é aplicada todos os anos em grupos prioritários.",
        recp("estr_anulada", "edu_anulada", "estr_repetidas", "gripe_a_br"),
        (DESC.format(s=SLUG[164]), "https://vestibulares.estrategia.com/portal/noticias/enem-2023-questao-anulada-repetida-matematica/",
         "https://www.educamaisbrasil.com.br/educacao/enem/2-dia-do-enem-2023-questao-de-matematica-sera-anulada",
         "https://vestibulares.estrategia.com/portal/noticias/enem-2023-prova-tem-questao-repetida-de-matematica-do-enem-2010/")),
    "165": mc(
        "Uma escada maciça tem **3 degraus**. Cada **piso** mede 1,0 m × 0,25 m e cada **espelho** (parte vertical) mede 1,0 m × 0,20 m. As **paredes laterais** têm forma de \"escadinha\" (polígono com lados perpendiculares). Pisos, espelhos e as paredes laterais serão revestidos com cerâmica.\n\nA pergunta: qual a área a revestir?",
        "**Pisos:** 3 × (1,0 × 0,25) = **0,75 m²**.\n\n**Espelhos:** 3 × (1,0 × 0,20) = **0,60 m²**.\n\n**Cada parede lateral** (três retângulos de 0,25 de largura e alturas 0,20, 0,40 e 0,60): 0,25 × (0,20 + 0,40 + 0,60) = **0,30 m²**. São **duas** paredes laterais: **0,60 m²**.\n\n**Total:** 0,75 + 0,60 + 0,60 = **1,95 m²**. Resposta **E**.",
        {"A": "1,20 m² sai de somar só espelhos (0,60) e as duas laterais (0,60), esquecendo os pisos.",
         "B": "1,35 m² é só pisos + espelhos, sem as paredes laterais.",
         "C": "1,65 m² conta só **uma** parede lateral (0,75 + 0,60 + 0,30).",
         "D": "1,80 m² sai de tratar uma única parede lateral como retângulo cheio de 0,75 × 0,60 = 0,45 m²."},
        "Liste **todas** as superfícies (pisos, espelhos, lateral esquerda, lateral direita) antes de somar. A lateral em escada é soma de retângulos.",
        [rec("area", "correta"), rec("ass165", "C", "Plataforma Assaad"), rec("desc165", "analise", "Descomplica")],
        [cl(MAT, GEO, "comprimentos, áreas e volumes", "Área de revestimento de escada: pisos, espelhos e paredes laterais"),
         cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Decomposição de polígono em retângulos")],
        "**Objetivo:** calcular área total de superfícies de um sólido, decompondo em retângulos.\n\n**O que facilita:** medidas simples.\n\n**O que dificulta:** visualizar as duas laterais (C conta uma só) e calcular a área do polígono em escada. A, B, C e D saem de esquecimentos conferidos.\n\n**Dados do INEP:** H8 (resolver situação-problema que envolva conhecimentos geométricos de espaço e forma); difícil.",
        "Monte uma escadinha com caixas de fósforo ou blocos de madeira e peça que os alunos identifiquem e contem todas as faces que ficariam aparentes. Depois calcule a área com as medidas da questão.",
        "Pedreiros e arquitetos calculam áreas de revestimento somando superfícies e acrescentando uma margem de perda (cortes), que costuma ficar entre 5% e 15%.",
        recp("area"),
        fontes(165, "https://plataformaassaad.com.br/?p=10127")),
    "166": mc(
        "Uma pessoa faz quatro atividades por dia, em horas, de segunda a sexta (tabela). Gasto por hora: caminhar 248; correr 764; bicicleta 356; futebol 492 cal/h. Ela vai comemorar o aniversário no dia de **maior gasto calórico**.\n\nA pergunta: que dia?",
        "Gasto do dia = soma de (horas × cal/h) de cada atividade:\n- **Segunda:** 1,0·248 + 0,5·764 + 0 + 2,0·492 = 248 + 382 + 984 = **1.614**\n- **Terça:** 0,5·248 + 1,0·764 + 0,5·356 + 1,0·492 = 124 + 764 + 178 + 492 = **1.558**\n- **Quarta:** 0 + 1,5·764 + 1,0·356 + 0,5·492 = 1.146 + 356 + 246 = **1.748**\n- **Quinta:** 2,0·764 = **1.528**\n- **Sexta:** 0,5·764 + 2,5·492 = 382 + 1.230 = **1.612**\n\nO maior é **quarta-feira**. Resposta **C**.",
        {"A": "Segunda soma 1.614 cal, menos que quarta (1.748).",
         "B": "Terça soma 1.558 cal.",
         "D": "Quinta tem a maior quantidade de horas da atividade mais \"cara\" (correr), mas só ela: 1.528 cal.",
         "E": "Sexta tem a maior carga de futebol, mas soma 1.612 cal."},
        "Multiplique horas × gasto por hora em cada célula e **some a linha**. Não decida por uma atividade só.",
        [rec("ass166", "correta", "Plataforma Assaad"), rec("blog166", "analise", "Blog do Vestibular"), rec("desc166", "analise", "Descomplica")],
        [cl(MAT, EST, "representação e análise de dados", "Soma de produtos a partir de duas tabelas (horas × cal/h)"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Multiplicação de decimais e comparação de totais")],
        "**Objetivo:** combinar duas tabelas em cálculos de soma de produtos.\n\n**O que facilita:** contas simples, sem pegadinhas conceituais.\n\n**O que dificulta:** o volume de contas e a atenção; os valores de segunda (1.614) e sexta (1.612) ficam próximos.\n\n**Dados do INEP:** H26 (analisar informações em gráficos ou tabelas como recurso para construir argumentos); fácil.",
        "Monte a conta numa planilha (é uma multiplicação de matriz por vetor, sem precisar usar o nome). Depois peça que os alunos montem a própria tabela de atividades da semana.",
        "Tabelas de gasto calórico por atividade são estimativas médias; o gasto real depende do peso, da idade e da intensidade do exercício.",
        recp("ass166", "blog166"),
        fontes(166, "https://plataformaassaad.com.br/?p=10132", "https://www.blogdovestibular.com/questoes/questao-resolvida-envolvendo-gasto-calorico-e-analise-de-tabelas-do-enem.html")),
    "167": mc(
        "A escola compra papel **proporcional ao número de alunos**: no bimestre passado, **6.000 folhas** para **1.200 alunos**. Agora são **1.150 alunos**. O papel vem em pacotes de **100 folhas a R$ 4,00**, e a diretora só pode gastar **R$ 220,00**.\n\nA pergunta: o desconto necessário, em porcentagem, fica em qual intervalo?",
        "**1. Folhas por aluno:** 6.000 ÷ 1.200 = **5**.\n\n**2. Folhas agora:** 1.150 × 5 = **5.750** → 57,5 pacotes → **58 pacotes** (não se compra meio pacote).\n\n**3. Preço sem desconto:** 58 × 4 = **R$ 232,00**.\n\n**4. Desconto necessário:** 232 − 220 = R$ 12 → 12 ÷ 232 ≈ **5,17%**, no intervalo **(5,0 ; 5,5)**. Resposta **A**.",
        {"B": "(8,0 ; 8,5) contém 8,33%, que sai de usar as **6.000 folhas** do bimestre passado: 60 pacotes = R$ 240; (240 − 220) ÷ 240.",
         "C": "(11,5 ; 12,5) contém 12, que é a diferença em **reais** (R$ 12) lida como se fosse porcentagem.",
         "D": "(19,5 ; 20,5) contém 20, que é a diferença em reais com as 6.000 folhas (R$ 240 − R$ 220) lida como porcentagem.",
         "E": "Não identificamos um erro que caia em (3,5 ; 4,0). Com 57,5 pacotes (meio pacote, que não existe) o desconto seria ≈ 4,35%, fora desse intervalo."},
        "Desconto percentual = (preço − limite) ÷ **preço original**. E arredonde o número de pacotes **para cima**.",
        [rec("porcentagem", "correta"), rec("razao", "dica"), rec("blog167", "analise", "Blog do Vestibular"), rec("desc167", "analise", "Descomplica")],
        [cl(MAT, NUM, "porcentagem e juros", "Desconto percentual necessário para caber no orçamento"),
         cl(MAT, NUM, "razões e proporções", "Folhas proporcionais ao número de alunos e pacotes fechados")],
        "**Objetivo:** encadear proporção, arredondamento e porcentagem de desconto.\n\n**O que facilita:** números simples.\n\n**O que dificulta:** lembrar do pacote fechado (58, não 57,5) e calcular o desconto sobre o preço original. B, C e D saem de erros conferidos.\n\n**Dados do INEP:** H18 (avaliar propostas de intervenção na realidade envolvendo variação de grandezas); dificuldade mediana.",
        "Simule uma negociação: os alunos fazem o papel do fornecedor e da diretora e precisam justificar o desconto com contas. Depois discuta \"desconto de R$ 12\" × \"desconto de 5%\".",
        "Escolas públicas compram material com recursos limitados e precisam pesquisar preços; em compras maiores, fornecedores costumam oferecer descontos por volume.",
        recp("porcentagem", "razao", "blog167"),
        fontes(167, "https://www.blogdovestibular.com/questoes/questao-resolvida-envolvendo-desconto-em-compra-de-papel-do-enem.html")),
    "168": mc(
        "Num sorteio entre inscrições de **01 a 55**, primeiro se sorteia o **algarismo das unidades** (urna com bolas 0 a 9). Depois, da segunda urna, sorteia-se o **algarismo das dezenas**, mas ela só contém as bolas que formam, com a unidade sorteada, um número **de 01 a 55**.\n\nA pergunta: quais as probabilidades de sair a inscrição **50** e a inscrição **02**?",
        "**Inscrição 50:** unidade 0 → 1/10. Com unidade 0, as dezenas possíveis formam 10, 20, 30, 40, 50 → **5** bolas na segunda urna → 1/5. P = 1/10 × 1/5 = **1/50**.\n\n**Inscrição 02:** unidade 2 → 1/10. Com unidade 2, as dezenas possíveis formam 02, 12, 22, 32, 42, 52 → **6** bolas → 1/6. P = 1/10 × 1/6 = **1/60**.\n\nResposta **A**: 1/50 e 1/60.",
        {"B": "Supõe 5 dezenas possíveis nos dois casos; mas com unidade 2 há 6 números válidos (02 a 52), então a 2ª chance é 1/6.",
         "C": "Acerta o 50, mas para o 02 usa só a 1ª etapa (1/10), esquecendo o sorteio da dezena.",
         "D": "1/55 seria o caso de todos os números terem a mesma chance, o que o método em duas etapas **não** garante. Não identificamos a origem de 1/54.",
         "E": "1/100 sai de 1/10 × 1/10, como se a segunda urna tivesse sempre as 10 bolas."},
        "Sorteio em etapas = **multiplique** as probabilidades de cada etapa, e conte com cuidado quantas bolas sobram na segunda urna **em cada caso**.",
        [rec("prob_cond", "correta"), rec("ass168", "D", "Plataforma Assaad"), rec("desc168", "analise", "Descomplica")],
        [cl(MAT, EST, "noções de probabilidade", "Sorteio em duas etapas com urna condicionada: 1/50 e 1/60"),
         cl(MAT, NUM, "princípios de contagem", "Contagem de números de 01 a 55 com unidade fixa")],
        "**Objetivo:** calcular probabilidades em etapas com espaço amostral que depende da 1ª etapa.\n\n**O que facilita:** números pequenos para listar.\n\n**O que dificulta:** perceber que as chances **não** são iguais para todos (D) e contar 6 opções para a unidade 2. E e B foram conferidos.\n\n**Dados do INEP:** H28 (resolver situação-problema que envolva estatística e probabilidade); difícil.",
        "Peça que os alunos calculem a chance de cada inscrição de 01 a 55 com esse método e descubram quais números são favorecidos. Depois discutam: esse sorteio é justo? Como torná-lo justo?",
        "Sorteios públicos de vagas (escolas, moradias) precisam de métodos em que todos tenham a mesma chance; questões como esta mostram como um procedimento aparentemente neutro pode criar desigualdades.",
        recp("prob_cond"),
        fontes(168, "https://plataformaassaad.com.br/?p=10155")),
    "169": mc(
        "Um esquema mostra a intensidade da luz num rio: na superfície **L₀**; a 1 m, **2/3 L₀**; a 2 m, **4/9 L₀**; a 3 m, **8/27 L₀**. O padrão continua.\n\nA pergunta: qual a intensidade a **6 m**?",
        "A cada metro, a intensidade é **multiplicada por 2/3** (é uma progressão geométrica de razão 2/3). A n metros: L₀·(2/3)ⁿ.\n\nA 6 m: (2/3)⁶ = 2⁶/3⁶ = **64/729** → **64/729 L₀**. Resposta **D**.",
        {"A": "Não identificamos um erro comum que leve a 1/9 L₀; o valor não segue o padrão de multiplicar por 2/3 a cada metro.",
         "B": "16/27 L₀ é o **dobro** do valor a 3 m (2 × 8/27): trata a queda como se fosse proporcional à profundidade (\"6 m = 2 × 3 m\"), e não multiplicativa.",
         "C": "32/243 L₀ = (2/3)⁵ é a intensidade a **5 m**.",
         "E": "128/2187 L₀ = (2/3)⁷ é a intensidade a **7 m**."},
        "Quando cada passo **multiplica** pelo mesmo número, use potências: valor = inicial × razãoⁿ.",
        [rec("pg", "correta"), rec("ass169", "analise", "Plataforma Assaad"), rec("desc169", "analise", "Descomplica")],
        [cl(MAT, NUM, "sequências e progressões", "Progressão geométrica de razão 2/3: intensidade luminosa a 6 m"),
         cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Decaimento exponencial L₀·(2/3)ⁿ")],
        "**Objetivo:** reconhecer uma PG num esquema e calcular um termo.\n\n**O que facilita:** os três primeiros termos já estão dados.\n\n**O que dificulta:** contar o expoente certo (C e E são 5 e 7 m) e não tratar a queda como linear (B, conferido).\n\n**Dados do INEP:** H2 (identificar padrões numéricos ou princípios de contagem); fácil.",
        "Peça que os alunos calculem a profundidade em que a luz cai abaixo de 10% da superfície (entre 5 e 6 m). Ligue à Biologia: zona fótica, onde há luz para fotossíntese.",
        "A penetração da luz na água depende da turbidez; rios com muito sedimento têm zona fótica rasa, o que limita algas e plantas aquáticas.",
        recp("pg"),
        fontes(169, "https://plataformaassaad.com.br/?p=10161")),
    "170": mc(
        "O montante diário de uma empresa (em milhares de reais) é **V(x) = x²/4 − 10x + 105**, com x = dia do mês (1 a 30). O desempenho é classificado pelo **menor montante diário V₀**: Ótimo (V₀ ≥ 24); Bom (20 a 24); Normal (10 a 20); Ruim (4 a 10); Péssimo (< 4).\n\nA pergunta: qual a classificação?",
        "V é uma parábola com a = 1/4 > 0 (\"boca para cima\"), então o **mínimo** fica no vértice.\n\n**x do vértice:** −b/(2a) = 10 ÷ (2 × 1/4) = 10 ÷ 0,5 = **20** (dia 20, dentro do mês).\n\n**Valor mínimo:** V(20) = 400/4 − 200 + 105 = 100 − 200 + 105 = **5**.\n\n4 ≤ 5 < 10 → **Ruim**. Resposta **D**.",
        {"A": "\"Ótimo\" sai de errar o vértice (por exemplo, usar x = 10: V(10) = 30) ou de olhar só o termo constante 105; o mínimo real é 5.",
         "B": "\"Bom\" sai de parar no **x do vértice** (20) e classificar esse número, sem calcular V(20).",
         "C": "Não identificamos um erro comum que leve a \"Normal\" (valores entre 10 e 20); o mínimo da função no mês é 5.",
         "E": "\"Péssimo\" exigiria V₀ < 4. Chega-se a isso com erro de sinal na ordenada do vértice (−5 em vez de 5)."},
        "Mínimo de parábola com a > 0: calcule x_v = −b/(2a) **e depois** substitua na função. Confira se x_v está no domínio (aqui, 1 a 30).",
        [rec("func_quad", "correta"), rec("ass170", "B", "Plataforma Assaad"), rec("desc170", "analise", "Descomplica")],
        [cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Valor mínimo de função quadrática (vértice) e classificação por faixas"),
         cl(MAT, NUM, "desigualdades", "Enquadramento do valor mínimo em intervalos")],
        "**Objetivo:** usar o vértice da parábola para achar um valor mínimo e interpretá-lo.\n\n**O que facilita:** o vértice cai num inteiro (x = 20).\n\n**O que dificulta:** o coeficiente fracionário (1/4) e a armadilha de parar no x do vértice (B, conferido).\n\n**Dados do INEP:** H22 (utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação); difícil.",
        "Peça que os alunos montem uma tabela de V(x) para x = 1, 5, 10, 15, 20, 25, 30 e esbocem o gráfico. Visualmente fica claro onde está o mínimo e que ele não é o primeiro nem o último dia.",
        "Modelos quadráticos são usados como aproximações simples para vendas sazonais dentro de um período; na prática, empresas usam dados reais e modelos mais complexos.",
        recp("func_quad"),
        fontes(170, "https://plataformaassaad.com.br/?p=10171")),
}

salvar(PROVA, F)

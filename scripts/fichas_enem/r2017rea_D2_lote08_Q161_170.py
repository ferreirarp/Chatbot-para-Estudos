#!/usr/bin/env python3
"""ENEM 2017, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 161 a 170.

Todas as fichas têm página de resolução publicada. As que ficaram sem link na sessão original
ganharam o link numa rodada posterior de buscas só para links (DES_L, ASS_L, AG_L); as análises
mantêm a conferência por dois caminhos feita antes."""
from base import cl, mc, novo, rec, recp, salvar
from r2017rea_D2_comum import PROVA, inep, registrar

MAT = "Matemática"

D = "https://descomplica.com.br/gabarito-enem/questoes/2017-segunda-aplicacao/segundo-dia/"
# Links da rodada de buscas só de links: páginas cujo título ou resumo identifica a questão
# do ENEM 2017 2ª aplicação/PPL, caderno azul, vistas em resultados de busca.
DES_L = {
    161: D + "no-primeiro-ano-ensino-medio-de-uma-escola-e-habito-os-alunos-dancarem-quadrilha-na-festa-junina/",
    163: D + "para-olimpiada-de-2012-piscina-principal-centro-aquatico-de-londres-medindo-50-metros/",
    164: D + "um-dos-principais-indicadores-de-inflacao-e-o-indice-nacional-de-precos-ao-consumidor-amplo-ipca/",
    165: D + "uma-equipe-de-ambientalistas-apresentou-um-mapa-de-uma-reserva-ambiental-em-que-faltava-especifica/",
    166: D + "no-proximo-fim-de-semana-uma-pessoa-recebera-visitas-em-sua-casa-precisando/",
    167: D + "em-uma-embalagem-de-farinha-encontra-se-receita-de-um-bolo-sendo-parte-dela-reproduzida-seguir/",
    168: D + "numa-tarefa-escolar-um-lu-no-precisava-fazer-planta-baixa-de-sua-casa-em-uma-escala-de-1-40/",
    169: D + "uma-pessoa-pede-informacao-na-recepcao-de-um-predio-comercial-de-como-chegar-uma-sala-e-recebe/",
    170: D + "chegando-ao-destino-de-uma-mesma-viagem-os-turistas-x-e-y-alugarao-cada-um-deles-um-carro/",
}
ASS_L = {
}
AG_L = {
}
fontes = registrar({162: D + "um-funcionario-da-secretaria-de-meio-ambiente-de-um-municipio-resolve-apresentar-ao-prefeito-um-pla/"} | DES_L, ASS_L, AG_L)


def sem(caminhos, letra):
    """Frase da análise: há resolução publicada (ver recursos) e a conferência por dois caminhos."""
    return ("**Resolução publicada:** há resolução desta questão (ver recursos); além disso, "
            f"resolvi por dois caminhos ({caminhos}), e ambos levam a {letra}, "
            "igual ao gabarito oficial.\n\n")


F = {
    "161": mc(
        "Numa turma há **12 meninas** (conjunto A) e **13 meninos** (conjunto B). Para a quadrilha foram formados **12 pares distintos**, cada um com uma menina e um menino. Os pares formam uma função f de A em B.\n\nA pergunta: como se classifica essa função?",
        "- Cada menina tem **um** par, e meninas diferentes dançam com meninos **diferentes** (os pares são distintos). Isso é ser **injetora**: elementos diferentes de A vão para elementos diferentes de B.\n- Como B tem 13 meninos e só 12 são usados, **sobra um menino**: a imagem não é todo o B, então f **não é sobrejetora** (nem bijetora).\n\nResposta **A**.",
        {"B": "Sobrar um menino é justamente o que impede a função de ser **sobrejetora** (todo elemento de B deveria ser imagem).",
         "C": "Duas meninas com o mesmo menino tornaria a função **não** injetora; e nem acontece, os pares são distintos.",
         "D": "Uma menina com dois meninos nem seria função (cada elemento de A deve ter uma única imagem); e não há bijeção com 12 e 13 elementos.",
         "E": "Uma menina com dois meninos viola a definição de função."},
        "Meninas diferentes dançam com meninos diferentes? Todo menino tem par?",
        [rec("des161", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Função injetora, sobrejetora e bijetora")],
        "**Objetivo:** classificar uma função a partir de uma situação concreta.\n\n**O que facilita:** o contexto dos pares torna a ideia de injetora intuitiva.\n\n**O que dificulta:** as alternativas misturam definições corretas com justificativas erradas; é preciso avaliar as duas partes.\n\n" + sem("verificação das definições de injetora e sobrejetora e contagem: 12 elementos não cobrem 13", "A") + inep(161),
        "Represente os pares com diagramas de flechas e peça que os alunos alterem o número de meninos para obter uma função bijetora.",
        "As quadrilhas juninas de escolas e as competições de quadrilhas no Nordeste reúnem centenas de dançarinos; formar pares é, literalmente, montar uma função.",
        recp("des161"),
        fontes(161)),
    "162": mc(
        "O prefeito vai limpar primeiro a lagoa com o maior **coeficiente de impacto** = contaminação média por mercúrio em peixes × população ribeirinha. Dados: Antiga (2,1 mg; 1 522 hab.), Bela (3,4; 2 508), Delícia (42,9; 2 476), Salgada (53,9; 2 455), Vermelha (61,4; 145).\n\nA pergunta: qual lagoa será a primeira?",
        "Calculando os produtos:\n\n| Lagoa | Coeficiente |\n|---|---|\n| Antiga | 2,1 × 1 522 ≈ 3 196 |\n| Bela | 3,4 × 2 508 ≈ 8 527 |\n| Delícia | 42,9 × 2 476 ≈ 106 220 |\n| **Salgada** | 53,9 × 2 455 ≈ **132 325** |\n| Vermelha | 61,4 × 145 ≈ 8 903 |\n\nA maior é a **Salgada**. Resposta **D**. (Conferido em Python.)",
        {"A": "Antiga tem os menores valores de contaminação: coeficiente ≈ 3 196 (conferido).",
         "B": "Bela tem a maior população, mas contaminação baixíssima: coeficiente ≈ 8 527 (conferido).",
         "C": "Delícia fica em segundo lugar (≈ 106 220), atrás da Salgada (conferido).",
         "E": "Vermelha tem a maior contaminação, mas população muito pequena: coeficiente ≈ 8 903 (conferido)."},
        "Multiplique as duas colunas para cada lagoa. Não basta olhar só uma delas.",
        [rec("des162", "correta", "Descomplica"), rec("mercurio", "dica", "Wikipédia")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de produtos para priorização"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela")],
        "**Objetivo:** calcular e comparar um indicador definido como produto.\n\n**O que facilita:** Delícia e Salgada se destacam logo numa estimativa.\n\n**O que dificulta:** olhar só a maior contaminação leva à Vermelha (E); comparar Delícia e Salgada exige conta (ou estimativa cuidadosa).\n\n" + inep(162),
        "Peça que os alunos estimem os produtos arredondando (50 × 2 500, 40 × 2 500) antes de calcular, e discutam se o índice é justo.",
        "A contaminação por mercúrio do garimpo ilegal em rios da Amazônia afeta populações ribeirinhas e indígenas que dependem do peixe, como os Yanomami e os Munduruku.",
        recp("des162", "mercurio"),
        fontes(162)),
    "163": mc(
        "A piscina olímpica de Londres 2012 tem **50 m de comprimento**, **10 raias de 2,5 m** cada e **3 m de profundidade**.\n\nA pergunta: qual é a capacidade da piscina, em m³?",
        "**Caminho 1 (dimensões):** largura = 10 × 2,5 = 25 m. Volume = 50 × 25 × 3 = **3 750 m³**.\n\n**Caminho 2 (por raia):** cada raia tem 50 × 2,5 × 3 = 375 m³; dez raias = **3 750 m³**.\n\nResposta **A**. (As raias 1 e 10 ficam vazias de atletas, mas cheias de água: a capacidade da piscina inclui todas.)",
        {"B": "1 500 = 50 × 10 × 3: usou o número de raias (10) como se fosse a largura em metros (conferido).",
         "C": "1 250 = 50 × 25: é a área da superfície, sem multiplicar pela profundidade (conferido).",
         "D": "375 = 50 × 2,5 × 3: é o volume de **uma** raia só (conferido).",
         "E": "150 = 50 × 3: multiplicou comprimento e profundidade, esquecendo a largura (conferido)."},
        "Ache a largura total somando as raias e multiplique as três dimensões.",
        [rec("des163", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume de paralelepípedo: piscina olímpica")],
        "**Objetivo:** calcular volume de paralelepípedo com dados espalhados no texto.\n\n**O que facilita:** são números redondos.\n\n**O que dificulta:** a largura não é dada diretamente; e a informação de que as raias 1 e 10 ficam vazias pode levar a descontá-las (daria 3 000 m³, que nem está nas alternativas).\n\n" + sem("multiplicação das três dimensões e soma do volume de cada raia", "A") + inep(163),
        "Compare a capacidade da piscina olímpica com o volume de uma caixa d'água de 1 000 L e com o consumo diário de água de uma família.",
        "Uma piscina olímpica com 3 750 m³ de água equivale a cerca de 3,75 milhões de litros; o termo \"piscinas olímpicas\" virou unidade informal para comparar volumes de água em reportagens.",
        recp("des163"),
        fontes(163)),
    "164": mc(
        "O gráfico mostra o IPCA de 1994 a 2011 (18 valores): 18,57; 22,41; 9,56; 5,22; 1,65; 8,94; 5,97; 7,67; 12,53; 9,30; 7,60; 5,69; 3,14; 4,46; 5,90; 4,31; 5,91; 6,50.\n\nA pergunta: qual valor está mais próximo da **mediana**?",
        "**Ordenando:** 1,65; 3,14; 4,31; 4,46; 5,22; 5,69; 5,90; 5,91; **5,97**; **6,50**; 7,60; 7,67; 8,94; 9,30; 9,56; 12,53; 18,57; 22,41.\n\nCom 18 valores (número par), a mediana é a média dos dois centrais (9º e 10º):\n\n(5,97 + 6,50) ÷ 2 = **6,235 ≈ 6,24**.\n\n**Conferência:** há 9 valores abaixo de 6,24 e 9 acima. Resposta **B**. (Conferido em Python.)",
        {"A": "5,97 é só o 9º valor; com quantidade par de dados, a mediana é a média dos dois centrais.",
         "C": "6,50 é só o 10º valor (e também o último do gráfico, de 2011).",
         "D": "8,07 ≈ 8,074 é a **média** aritmética dos 18 valores, não a mediana (conferido).",
         "E": "10,10 não foi reproduzido por nenhum erro comum que eu tenha testado; nem os valores centrais da série fora de ordem (12,53 e 9,30) dão esse número."},
        "Coloque os 18 valores em ordem. Quais são os dois do meio?",
        [rec("des164", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Mediana de quantidade par de dados lidos em gráfico"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de linhas")],
        "**Objetivo:** calcular a mediana de uma série com quantidade par de dados.\n\n**O que facilita:** os valores estão escritos no gráfico.\n\n**O que dificulta:** é preciso ordenar 18 números; e confundir mediana com média leva a 8,07 (D), conferido.\n\n" + sem("ordenação e média dos dois centrais; e contagem de 9 valores de cada lado de 6,24", "B") + inep(164),
        "Peça que os alunos calculem média e mediana da série e discutam por que os anos de inflação alta (1994-1995) puxam a média para cima, mas não a mediana.",
        "A meta de inflação do Banco Central é definida em torno do IPCA; desde 2025 vale o regime de meta contínua, com centro de 3%.",
        recp("des164"),
        fontes(164)),
    "165": mc(
        "Num mapa sem escala, uma distância real de **72 km** corresponde a **3,6 cm**.\n\nA pergunta: qual é a escala do mapa?",
        "**Caminho 1:** 72 km = 72 000 m = 7 200 000 cm. Escala = 3,6 : 7 200 000 → dividindo por 3,6: **1 : 2 000 000**.\n\n**Caminho 2:** 1 cm no mapa = 72 ÷ 3,6 = 20 km = 2 000 000 cm → **1 : 2 000 000**.\n\nResposta **E**. (Conferido em Python.)",
        {"A": "1 : 20 usa o número de \"1 cm = 20 km\" sem converter km em cm (fator 100 000).",
         "B": "1 : 2 000 corresponderia a 1 cm = 20 m; faltam conversões (o certo é 1 cm = 20 km).",
         "C": "1 : 20 000 corresponderia a 1 cm = 200 m; faltam conversões.",
         "D": "1 : 200 000 corresponderia a 1 cm = 2 km; errou uma potência de 10 na conversão."},
        "Quantos quilômetros vale 1 cm do mapa? Agora escreva isso em centímetros.",
        [rec("des165", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala cartográfica e conversão km → cm")],
        "**Objetivo:** determinar escala com conversão de unidades.\n\n**O que facilita:** 72 ÷ 3,6 = 20 é conta exata.\n\n**O que dificulta:** as alternativas diferem só em potências de 10; qualquer erro de conversão leva a uma delas.\n\n" + sem("conversão total para cm e conversão de 1 cm do mapa em km e depois em cm", "E") + inep(165),
        "Dê um mapa do estado com escala e peça que os alunos meçam a distância entre duas cidades e comparem com a distância rodoviária.",
        "Mapas digitais trocaram a escala numérica por uma barra que muda com o zoom; a escala 1 : 2 000 000 equivale à visão de um estado inteiro.",
        recp("des165"),
        fontes(165)),
    "166": mc(
        "Preços de refrigerante em dois supermercados:\n\n| Garrafa | A | B |\n|---|---|---|\n| 0,5 L | 2,10 | 2,00 |\n| 1,5 L | 2,70 | 3,00 |\n| 2,0 L | 4,20 | 3,20 |\n| 2,5 L | 6,00 | 4,70 |\n| 3,0 L | 6,90 | 5,00 |\n\nA pessoa só vai comprar garrafas de mesma capacidade.\n\nA pergunta: \"independentemente do supermercado\", que capacidade dá o menor custo?",
        "Compare o **preço por litro**:\n\n| Garrafa | A (R$/L) | B (R$/L) | soma A + B |\n|---|---|---|---|\n| 0,5 L | 4,20 | 4,00 | 8,20 |\n| 1,5 L | 1,80 | 2,00 | 3,80 |\n| **2,0 L** | 2,10 | **1,60** | **3,70** |\n| 2,5 L | 2,40 | 1,88 | 4,28 |\n| 3,0 L | 2,30 | 1,67 | 3,97 |\n\nA garrafa de **2,0 L** tem o menor preço por litro da tabela (R$ 1,60 no B) e também o menor custo considerando os dois mercados juntos (soma ou média dos preços por litro). Resposta **C**.\n\n**Como ler \"independentemente de em qual supermercado\":** a pessoa ainda não escolheu o mercado, então a comparação é feita com os **dois mercados juntos**. Nessa leitura, a de 2,0 L ganha: tem o menor preço por litro de toda a tabela e a menor média entre os mercados (R$ 1,85/L contra R$ 1,90/L da de 1,5 L). Atenção: se o mercado A fosse olhado sozinho, a de 1,5 L sairia mais barata (R$ 1,80/L contra R$ 2,10/L); por isso a pergunta só tem resposta única na leitura conjunta, que é a do gabarito oficial (C).",
        {"A": "A de 0,5 L é a mais cara por litro nos dois mercados (R$ 4,20 e R$ 4,00).",
         "B": "A de 1,5 L é a melhor **só** no supermercado A; no B, custa R$ 2,00/L, contra R$ 1,60/L da de 2,0 L. Considerando os dois mercados juntos, fica atrás (média de R$ 1,90/L contra R$ 1,85/L).",
         "D": "A de 2,5 L custa R$ 2,40/L no A e R$ 1,88/L no B: perde para a de 2,0 L nos dois.",
         "E": "A garrafa maior não é a mais barata por litro: R$ 2,30 no A e R$ 1,67 no B, acima da de 2,0 L no B."},
        "Divida cada preço pelo volume da garrafa e compare o custo por litro.",
        [rec("des166", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Preço por litro para comparar embalagens"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela com duas colunas de preços")],
        "**Objetivo:** comparar embalagens pelo preço por unidade de volume.\n\n**O que facilita:** as divisões são simples.\n\n**O que dificulta:** a expressão \"independentemente de em qual supermercado\" é ambígua: no supermercado A isolado a melhor opção é 1,5 L (B). A leitura que leva ao gabarito é considerar os dois mercados juntos (menor soma ou média do preço por litro) ou o menor preço por litro da tabela inteira; as duas leituras dão 2,0 L. Registro aqui essa ambiguidade do enunciado; a ficha segue o gabarito oficial.\n\n" + sem("menor preço por litro da tabela inteira e menor soma dos preços por litro dos dois mercados", "C") + inep(166),
        "Peça que os alunos tragam folhetos de supermercado e calculem o preço por litro ou por quilo de produtos em embalagens de tamanhos diferentes.",
        "Desde 2014 uma norma de defesa do consumidor obriga supermercados a exibir o preço por unidade de medida (por litro, por quilo) nas etiquetas, para facilitar essa comparação.",
        recp("des166"),
        fontes(166)),
    "167": mc(
        "Receita: **640 g de farinha = 4 xícaras**; **16 g de fermento = 2 colheres medidas**. Farinha e fermento têm a mesma densidade.\n\nA pergunta: cada xícara equivale a quantas colheres medidas?",
        "**Caminho 1:** 1 xícara = 640 ÷ 4 = **160 g**. 1 colher = 16 ÷ 2 = **8 g**. Então 1 xícara = 160 ÷ 8 = **20 colheres**.\n\n**Caminho 2:** 640 g de farinha = 640 ÷ 8 = 80 colheres, distribuídas em 4 xícaras → 80 ÷ 4 = **20**.\n\nResposta **B**. (Como as densidades são iguais, comparar massas equivale a comparar volumes.)",
        {"A": "10 = 160 ÷ 16: usou 16 g (as duas colheres) como se fosse uma colher só (conferido).",
         "C": "40 = 640 ÷ 16: comparou a farinha toda com as duas colheres de fermento (conferido).",
         "D": "80 = 640 ÷ 8: é o número de colheres para as **4** xícaras, não para uma (conferido).",
         "E": "320 = 640 ÷ 2: dividiu a massa de farinha pelo número de colheres (conferido)."},
        "Quantos gramas cabem em uma xícara? E em uma colher?",
        [rec("des167", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Conversão entre medidas caseiras usando massa"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Medidas de capacidade e massa")],
        "**Objetivo:** usar razões para converter medidas.\n\n**O que facilita:** as divisões são exatas.\n\n**O que dificulta:** lembrar que 16 g correspondem a **duas** colheres; quem esquece chega a 10 (A), conferido.\n\n" + sem("gramas por xícara ÷ gramas por colher e total de colheres dividido por 4 xícaras", "B") + inep(167),
        "Leve uma xícara e uma colher medidora e peça que os alunos confiram, com farinha e balança de cozinha, a equivalência da questão.",
        "Receitas profissionais usam gramas em vez de xícaras porque a farinha compactada pode variar muito de massa no mesmo volume.",
        recp("des167"),
        fontes(167)),
    "168": mc(
        "Um aluno vai desenhar a planta de uma casa retangular de **12 m × 8 m** na escala **1 : 40**, deixando **2 cm de margem** em cada um dos quatro lados. As folhas disponíveis (comprimento × largura, em cm): I 16 × 12; II 30 × 20; III 32 × 22; IV 34 × 24; V 48 × 32.\n\nA pergunta: qual folha tem as dimensões mínimas necessárias?",
        "**Desenho:** 12 m = 1 200 cm → 1 200 ÷ 40 = **30 cm**; 8 m = 800 cm → 800 ÷ 40 = **20 cm**.\n\n**Margens:** 2 cm de cada lado somam 4 cm em cada direção: 30 + 4 = **34 cm** e 20 + 4 = **24 cm**.\n\nFolha de **34 × 24**: tipo **IV**. Resposta **D**.\n\n**Conferência:** na folha IV sobram exatamente (34 − 30) ÷ 2 = 2 cm e (24 − 20) ÷ 2 = 2 cm de cada lado.",
        {"A": "16 × 12 não comporta nem o desenho (30 × 20 cm).",
         "B": "30 × 20 cabe o desenho exato, mas sem nenhuma margem.",
         "C": "32 × 22 dá só 1 cm de margem de cada lado: somou os 2 cm uma vez só em cada direção.",
         "E": "48 × 32 cabe, mas sobra mais que 2 cm; não é a folha de dimensões mínimas."},
        "Converta a casa para o tamanho do desenho e some a margem dos **dois** lados.",
        [rec("des168", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala 1 : 40 em planta baixa com margens")],
        "**Objetivo:** aplicar escala e considerar margens.\n\n**O que facilita:** a escala gera números inteiros (30 e 20).\n\n**O que dificulta:** lembrar que a margem aparece nos **dois** lados de cada dimensão; quem soma só 2 cm escolhe III.\n\n" + sem("medidas do desenho mais margens e conferência das sobras na folha IV", "D") + inep(168),
        "Peça que os alunos desenhem a planta da sala de aula numa folha A4 e escolham a escala que deixa 2 cm de margem.",
        "Os formatos de papel da série A (A4 = 29,7 × 21 cm) seguem a proporção 1 : √2, que permite dobrar a folha e manter a mesma forma; plantas de arquitetura usam A1 e A0.",
        recp("des168"),
        fontes(168)),
    "169": mc(
        "Instruções: suba a **escada em U** à frente; no fim dela, **vire à esquerda**; siga um pouco e **vire à direita**; siga pelo corredor e, no fim, **vire à direita**.\n\nA pergunta: qual figura mostra uma projeção dessa trajetória no plano da base do prédio?",
        "Vamos seguir a direção para onde a pessoa está **olhando** (vista de cima, começando para \"cima\" do papel):\n\n1. Sobe a escada em U: ela começa indo para cima e, depois da curva, termina indo para **baixo**.\n2. Indo para baixo, **virar à esquerda** significa ir para a **direita** do papel.\n3. Indo para a direita, **virar à direita** significa ir para **baixo**.\n4. Indo para baixo, **virar à direita** significa ir para a **esquerda** do papel, até a sala.\n\nA figura com escada em U, depois direita, baixo e esquerda é a **B**.",
        {"A": "Acerta os dois primeiros trechos, mas o último vai para a direita do papel: para quem desce, isso é virar à **esquerda**.",
         "C": "Depois da escada, a trajetória vai para a esquerda do papel; para quem desce o U, isso é virar à **direita**, não à esquerda.",
         "D": "Também vira para a esquerda do papel logo após a escada (virar à direita, para quem desce) e termina indo para a direita.",
         "E": "Acerta a primeira virada (para a direita do papel), mas depois sobe e vai para a esquerda: para quem anda, essas duas são viradas à **esquerda**, e as instruções pedem duas viradas à direita."},
        "Imagine-se andando: depois de dar a volta no U, você está indo para baixo no papel. Para que lado do papel fica a sua esquerda?",
        [rec("des169", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "posições de retas", "Orientação espacial: esquerda e direita relativas ao observador"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Projeção ortogonal de trajetória")],
        "**Objetivo:** interpretar direções relativas e projeção de trajetória.\n\n**O que facilita:** as instruções são poucas.\n\n**O que dificulta:** \"esquerda\" e \"direita\" mudam no papel conforme o sentido em que a pessoa anda; depois do U, ela está indo para baixo, e a esquerda dela fica à direita do papel.\n\n" + sem("seguir as viradas a partir do sentido de caminhada e conferir cada alternativa de trás para frente a partir da sala", "B") + inep(169),
        "Faça os alunos andarem o trajeto no pátio, com uma \"escada em U\" marcada no chão, e depois desenharem a vista de cima.",
        "Aplicativos de navegação dizem \"vire à esquerda\" em relação ao sentido do movimento, mas mostram o mapa com o norte para cima ou girado: a mesma confusão da questão.",
        recp("des169"),
        fontes(169)),
    "170": mc(
        "Três locadoras cobram: **I: 100N + 0,8K**; **II: 70N + 1,2K**; **III: 120N + 0,6K** (N = diárias, K = km). O turista X vai usar **3 dias e 250 km**; o turista Y, **1 dia e 120 km**.\n\nA pergunta: em que locadoras X e Y devem alugar, respectivamente, para gastar menos?",
        "**Turista X (N = 3, K = 250):**\n\n- I: 300 + 200 = **R$ 500**;\n- II: 210 + 300 = R$ 510;\n- III: 360 + 150 = R$ 510. → **I**.\n\n**Turista Y (N = 1, K = 120):**\n\n- I: 100 + 96 = R$ 196;\n- II: 70 + 144 = R$ 214;\n- III: 120 + 72 = **R$ 192**. → **III**.\n\nResposta **B** (I e III). (Conferido em Python.)",
        {"A": "Para Y, a II custa R$ 214, a mais cara das três (conferido).",
         "C": "A II não é a mais barata para nenhum dos dois: R$ 510 para X e R$ 214 para Y (conferido).",
         "D": "Para X, a II custa R$ 510, mais que a I (R$ 500) (conferido).",
         "E": "Inverte os turistas: para X a III custa R$ 510 e para Y a I custa R$ 196, ambas acima das melhores opções (conferido)."},
        "Substitua N e K em cada expressão, para cada turista, e compare.",
        [rec("des170", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Valor numérico de expressões com duas variáveis"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de orçamentos")],
        "**Objetivo:** avaliar expressões algébricas e comparar resultados.\n\n**O que facilita:** as contas são simples.\n\n**O que dificulta:** as diferenças são pequenas (500 × 510; 192 × 196); um erro de conta muda a escolha.\n\n" + sem("substituição direta e comparação das diferenças entre empresas (por exemplo, I − III = −20N + 0,2K)", "B") + inep(170),
        "Peça que os alunos descubram, para 1 diária, a partir de quantos km a locadora III deixa de ser a mais barata, e representem as três retas num gráfico.",
        "Locadoras hoje oferecem quilometragem livre em muitas tarifas; a comparação passa a depender só das diárias e de taxas extras, como seguro e proteção.",
        recp("des170"),
        fontes(170)),
}

salvar(PROVA, F)

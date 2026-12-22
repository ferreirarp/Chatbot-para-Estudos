#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 2º dia (caderno 6 cinza): fichas das questões 131 a 140 (Linguagens 131-135,
Matemática 136-140).

Figuras conferidas nos blocos do banco: anúncio da ABP "Com ideias ruins a indústria da propaganda também polui"
(133); gráficos "Quanto Brasil produz de sujeira" (136); tabela de notas dos 5 alunos (138); gráfico de acessos
à internet 64,8 / 73,7 / 77,8 milhões (140). Contas dos distratores refeitas nesta sessão.
"""
from base import cl, mc, salvar
from r2013rea_D2_comum import MAT, POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas nesta sessão (job do firecrawl, 22/12/2026): em todas a letra publicada ("caderno
# cinza") aparece e coincide com o gabarito oficial do banco. Endereços de docs/status/listas/descomplica_2013rea_D2.txt.
registrar("131", "o-uso-significativo-dos-recursos-ligados-tecnologias-da-informacao-e-da-comunicacao/")
registrar("132", "identificar-o-genero-texto-e-um-passo-importante-na-caminhada-interpretativa-leitor/")
registrar("133", "os-anuncios-publicitarios-em-geral-utilizam-linguagens-verbal-e-nao-verbal-com-intencao/")
registrar("134", "os-resultados-da-pesquisa-realizada-respeito-consumo-de-alcool-por-adolescentes-chamam/")
registrar("135", "o-texto-meu-povo-meu-poema-de-ferreira-gullar-foi-escrito-na-decada-de-1970/")
registrar("136", "observe-no-grafico-alguns-dados-respeito-da-producao-e-destino-lixo-no-brasil-no-ano-de-2010/")
registrar("137", "medicos-alertam-sobre-importancia-de-educar-criancas-para-terem-habitos-alimentares-saudaveis/")
registrar("138", "uma-escola-da-periferia-de-sao-paulo-esta-com-um-projeto-em-parceria-com-universidades-publicas/")
registrar("139", "o-cometa-halley-orbita-o-sol-numa-trajetoria-eliptica-periodica-ele-foi-observado-da-terra-nos-anos/")
registrar("140", "o-grafico-mostra-o-numero-de-pessoas-que-acessaram-internet-no-brasil-em-qualquer-ambiente/")

TXT = "Estudo do texto"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
LIT = "Estudo do texto literário"
PLS = "produção literária e processo social"
ART_LIT = ("articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado "
           "ao momento de sua produção")
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
NUM = "Conhecimentos numéricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
SEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "131": mc(
        "Trecho de M. Warschauer (Tecnologia e inclusão social): não basta dar acesso ao computador com programas instalados; é preciso oferecer recursos físicos, digitais, humanos e sociais, e considerar conteúdo, linguagem, educação e comunidade. \"Acesso significativo\" é não só saber usar o computador e a internet, mas \"sobretudo, a capacidade de utilizar esses conhecimentos\" para chegar a conteúdos que melhorem a qualidade de vida da pessoa, do seu grupo e da sua comunidade.\n\nA pergunta: em qual situação o uso das tecnologias é significativo, nesse sentido?",
        "Na **rádio web escolar**, alunos e professores **produzem** conteúdo (gravam, editam, organizam) e o fazem circular para a **comunidade**. Eles não só manejam as ferramentas: usam o que sabem para criar algo que tem efeito no seu grupo. É o \"acesso significativo\" do texto. Resposta **B**.",
        {"A": "O laptop só troca o papel pelo meio digital; a atividade continua a mesma.",
         "C": "Ensinar a usar aplicativos é o \"manejo do computador\", que o texto diz não ser suficiente.",
         "D": "Liberar o laboratório dá acesso ao equipamento, mas sem objetivo nem projeto ligado à comunidade.",
         "E": "Pesquisar na internet é consumir conteúdo; o texto pede usar o conhecimento para melhorar a vida do grupo."},
        "Para o autor, saber usar o computador basta? O que mais é preciso, segundo a última frase do texto?",
        recs("131"),
        [cl(POR, DIG, "a função social das novas tecnologias", "Inclusão digital e acesso significativo"),
         cl(POR, TXT, LEIT, "Aplicação de um conceito a uma situação")],
        prof("131",
             "aplicar o conceito de \"acesso significativo\" às tecnologias a situações escolares.",
             "a definição está explícita no texto, e só a alternativa B envolve produção coletiva voltada à comunidade.",
             "todas as alternativas descrevem usos positivos da tecnologia; o aluno precisa testar cada uma contra a definição, sobretudo C, que parece formação completa."),
        "Peça que os alunos planejem um projeto de mídia da escola (rádio, podcast, jornal digital) e expliquem como ele atende à comunidade.",
        "Programas públicos de conectividade buscam levar internet às escolas, e o debate sobre o uso pedagógico desse acesso continua.",
        recsp("131"),
        fontes("131")),
    "132": mc(
        "Texto de H. Schwartsman (Folha de S.Paulo, 13 out. 2012): uma pesquisa da Faculdade de Educação da USP mostrou que quase metade dos alunos que entram nas licenciaturas em Física e Matemática não pretende ser professor, embora esses cursos existam para formar docentes. O autor diz que, se os estudantes não querem dar aula, faltam bons profissionais; que \"resolver essa encrenca é o desafio\"; e que salário, estabilidade e prestígio social influem.\n\nA pergunta: o texto é um artigo de opinião por causa de quê?",
        "O que define o **artigo de opinião** é a sua **função**: o autor toma um problema (a falta de futuros professores) e **reflete** sobre ele, com avaliação própria (\"detalhe inquietante\", \"essa encrenca\", \"salários são por certo uma parte importante\"). Resposta **D**.",
        {"A": "O jornal publica notícias, reportagens, crônicas e outros gêneros; o suporte não define o gênero.",
         "B": "O texto se dirige ao leitor do jornal em geral, não só a quem se interessa pelo magistério.",
         "C": "O mesmo tema poderia estar numa notícia ou numa reportagem; o tema não define o gênero.",
         "E": "A linguagem formal aparece em muitos gêneros, e o texto tem marcas de opinião e até de informalidade (\"encrenca\")."},
        "O autor só informa os dados da pesquisa ou também diz o que pensa deles? Procure as palavras que mostram a avaliação dele.",
        recs("132"),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Artigo de opinião"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Marcas de avaliação do autor")],
        prof("132",
             "reconhecer que um gênero se define pela sua função social, e não só por suporte, tema ou linguagem.",
             "o texto tem marcas claras de opinião, e a alternativa D usa o verbo \"refletir\".",
             "todas as alternativas descrevem aspectos reais do texto; o aluno precisa saber qual deles distingue o artigo de opinião de outros gêneros do jornal."),
        "Leve uma notícia e um artigo de opinião sobre o mesmo tema e peça que os alunos comparem função, linguagem e marcas de opinião.",
        "A atratividade da carreira docente continua em debate nas políticas de educação do país.",
        recsp("132"),
        fontes("132")),
    "133": mc(
        "Anúncio da ABP numa revista (Época, 2011). Sobre a foto de uma praia com lâmpadas jogadas na areia, o título: \"Com ideias ruins a indústria da propaganda também polui.\" Abaixo: agências, fotógrafos, produtoras, fornecedores e clientes se mobilizam para acabar com esse problema; \"Participe desse movimento: Festival da ABP. De 17 a 19 de outubro. Inscreva boas ideias\". No fim, um símbolo de lâmpada e \"Preserve nosso meio. Inscreva-se: Festival Brasileiro de Publicidade 2011. Manifeste-se: abp.com.br\".\n\nA pergunta: para onde convergem os recursos verbais e visuais do anúncio?",
        "O anúncio compara ideias ruins a lixo (as lâmpadas, símbolo de ideia, jogadas na praia) e usa o jogo \"Preserve nosso meio\" (o meio ambiente e o meio publicitário). Tudo leva aos verbos no imperativo: **\"Participe\"**, **\"Inscreva boas ideias\"**, **\"Inscreva-se\"**. O objetivo é **estimular os publicitários a se inscreverem no festival**. Resposta **E**.",
        {"A": "O anúncio traz datas e site, mas o foco não é informar sobre o evento: é convencer a participar.",
         "B": "A ideia de que propaganda ruim \"polui\" é o recurso usado, não o objetivo final do anúncio.",
         "C": "O anúncio não apresenta regras nem critérios de participação.",
         "D": "A comparação entre ideias ruins e poluição é o meio de persuasão; o anúncio não quer comparar os dois problemas."},
        "Quais verbos aparecem no imperativo no anúncio? O que eles pedem ao leitor?",
        recs("133"),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Imagem e texto em anúncio publicitário"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Persuasão e imperativo na publicidade")],
        prof("133",
             "identificar o propósito de um anúncio a partir da convergência entre imagem, metáfora e verbos no imperativo.",
             "os verbos \"Inscreva-se\" e \"Participe\" aparecem em destaque.",
             "B e D descrevem a metáfora central do anúncio (ideias ruins = poluição) e atraem quem confunde o recurso com o objetivo."),
        "Peça que os alunos separem, num anúncio, o recurso de persuasão (imagem, metáfora) e a ação que ele pede ao leitor.",
        "Festivais e prêmios de publicidade continuam a escolher campanhas pela criatividade das ideias.",
        recsp("133"),
        fontes("133")),
    "134": mc(
        "Infográfico \"A dose do perigo\" (Veja, 2011), com resultados de pesquisa do Ibope com adolescentes, pais e adultos do estado de São Paulo: hoje os adolescentes começam a beber com **13 anos**; na década de 90, isso ocorria por volta dos 18. Aos **14 anos**, o consumo vira hábito; na década de 90, só por volta dos 21.\n\nA pergunta: para que esses resultados chamam a atenção?",
        "O infográfico compara as idades de hoje com as da década de 90: o início do consumo caiu de cerca de 18 para 13 anos, e o hábito, de cerca de 21 para 14. O título fala em \"perigo\". A pesquisa alerta para o **risco do consumo de álcool cada vez mais precoce** (mais cedo). Resposta **C**.",
        {"A": "O texto não descreve efeitos do álcool no corpo; só apresenta idades.",
         "B": "O infográfico não fala em quantidade consumida; fala de quando o consumo começa.",
         "D": "A década de 90 aparece só como comparação; o foco é a situação atual.",
         "E": "A pesquisa ouviu adultos, mas os dados mostrados comparam adolescentes de épocas diferentes, não adolescentes e adultos."},
        "Compare os números de hoje com os da década de 90. A idade aumentou ou diminuiu?",
        recs("134"),
        [cl(POR, TXT, LEIT, "Leitura de infográfico"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Dados numéricos e título em infográfico")],
        prof("134",
             "inferir a ideia central de um infográfico a partir da comparação entre dados.",
             "os números mostram uma queda clara de idade, e o título fala em perigo.",
             "B fala de consumo exagerado, que parece combinar com o título, mas o infográfico só apresenta idades."),
        "Peça que os alunos transformem os dados em um gráfico de barras (anos 90 × hoje) e escrevam um título para ele.",
        "Campanhas de saúde continuam alertando para os riscos do consumo de álcool na adolescência.",
        recsp("134"),
        fontes("134")),
    "135": mc(
        "Poema \"Meu povo, meu poema\", de Ferreira Gullar, escrito na década de 1970: \"Meu povo e meu poema crescem juntos / Como cresce no fruto / A árvore nova (...) Meu povo em meu poema / Se reflete / Como espiga se funde em terra fértil / Ao povo seu poema aqui devolvo / Menos como quem canta / Do que planta\".\n\nA pergunta: no diálogo com o contexto sociopolítico da época, o que a voz poética expressa?",
        "O poema mostra **povo e poesia crescendo juntos**: o povo se reflete no poema, e o poema volta ao povo \"como quem planta\". A poesia é semente que ajuda o povo a crescer. O eu lírico reconhece, nessa **identidade entre povo e poesia, uma etapa do fortalecimento humano e social**. Resposta **E**.",
        {"A": "O poeta não se esquiva: ele devolve o poema ao povo \"como quem planta\", isto é, para fazê-lo crescer.",
         "B": "O povo é o centro do poema; a dimensão social não é diluída.",
         "C": "O poema não fala do povo como alienado nem coloca o poeta acima dele; os dois crescem juntos.",
         "D": "O poema não diz que o povo deixa de ver a importância da poesia; a relação é de reciprocidade."},
        "Releia o título e o primeiro verso. Povo e poema estão separados ou juntos? Que verbo os une?",
        recs("135"),
        [cl(POR, LIT, ART_LIT, "Poesia engajada de Ferreira Gullar"),
         cl(POR, LIT, PLS, "Poesia e povo")],
        prof("135",
             "interpretar a relação entre poesia e povo num poema engajado, ligado ao contexto dos anos 1970.",
             "o título e o primeiro verso (\"crescem juntos\") já trazem a ideia de identidade.",
             "C também fala de engajamento e atrai quem conhece a poesia política do período; é preciso notar que o poema não trata o povo como alienado."),
        "Peça que os alunos listem as comparações do poema (fruto, canavial, espiga) e expliquem o que elas dizem sobre a relação entre poeta e povo.",
        "Poemas de Ferreira Gullar continuam presentes em livros didáticos e vestibulares.",
        recsp("135"),
        fontes("135")),
    "136": mc(
        "Gráficos da Veja: \"Quanto Brasil produz de sujeira\". Em 2010, a população urbana produziu **61 milhões de toneladas** de lixo. Composição: 54% matéria orgânica, 30% recicláveis, 16% outros rejeitos. Destino dos detritos: 58% aterro sanitário, 24% aterro sem controle, **18% lixão**.\n\nA pergunta: supondo que todo o lixo, exceto os recicláveis, vai para aterros ou lixões, quantos milhões de toneladas vão para os lixões?",
        "1. Tirar os recicláveis: se 30% são recicláveis, sobram **70%**. 61 × 0,7 = **42,7** milhões de toneladas.\n2. Desse lixo, **18%** vai para lixões: 42,7 × 0,18 = **7,686** milhões de toneladas.\n3. A alternativa que corresponde a esse valor é **7,6**. Resposta **B**.",
        {"A": "5,9 é 18% só da matéria orgânica (61 × 0,54 × 0,18 ≈ 5,9); os outros rejeitos também vão para aterros e lixões.",
         "C": "10,9 é 18% do total de 61 milhões (≈ 10,98), sem tirar os recicláveis.",
         "D": "42,7 é todo o lixo não reciclável; falta aplicar os 18% dos lixões.",
         "E": "76,8 sai de 42,7 × 1,8, usando 18% como 1,8 em vez de 0,18."},
        "Primeiro descubra quanto lixo não é reciclável. Depois, que porcentagem disso vai para os lixões?",
        recs("136"),
        [cl(MAT, NUM, "porcentagem e juros", "Porcentagem de porcentagem"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráficos de setores")],
        prof("136",
             "aplicar porcentagens sucessivas a partir de dados de dois gráficos de setores.",
             "os percentuais estão escritos nos gráficos, e as contas são multiplicações simples.",
             "é preciso usar os dois gráficos em sequência; C (18% do total) atrai quem esquece de tirar os recicláveis."),
        "Peça que os alunos calculem quanto lixo vai para cada destino e confiram se a soma dá o total não reciclável.",
        "A destinação do lixo e o fechamento de lixões continuam em discussão nas políticas ambientais do país.",
        recsp("136"),
        fontes("136")),
    "137": mc(
        "Uma bolacha recheada de chocolate (25 g) e um pé de alface (25 g) têm, respectivamente: carboidratos, **15 g** e **0,5 g**; proteínas, 1,9 g e 0,5 g.\n\nA pergunta: quantos pés de alface é preciso comer para obter a mesma quantidade de carboidratos de uma bolacha?",
        "1. Cada pé de alface tem **0,5 g** de carboidratos; a bolacha tem **15 g**.\n2. Número de pés: 15 ÷ 0,5 = **30**.\n3. São necessários 30 pés de alface. Resposta **B**.",
        {"A": "50 é 25 ÷ 0,5: usa a massa da bolacha (25 g) no lugar dos carboidratos (15 g).",
         "C": SEM,
         "D": "8 vem de 15 ÷ 1,9 ≈ 7,9: divide os carboidratos da bolacha pelas proteínas dela.",
         "E": SEM},
        "Quantos gramas de carboidrato tem um pé de alface? Quantas vezes 0,5 cabe em 15?",
        recs("137"),
        [cl(MAT, NUM, "razões e proporções", "Comparação de quantidades por divisão"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão por número decimal")],
        prof("137",
             "comparar quantidades usando divisão, escolhendo os dados certos entre vários.",
             "a conta é uma única divisão (15 ÷ 0,5).",
             "o enunciado traz dados que não serão usados (massa e proteínas), o que leva a erros como A e D."),
        "Leve rótulos de alimentos e peça que os alunos calculem quantas porções de um alimento equivalem a outro em carboidratos.",
        "Os rótulos de alimentos trazem a tabela nutricional, com a quantidade de carboidratos e proteínas por porção.",
        recsp("137"),
        fontes("137")),
    "138": mc(
        "Uma escola vai encaminhar para acompanhamento especializado o aluno de cada turma que precisa de mais apoio na aprendizagem: o de **menor média** em 7 avaliações. Notas: Aluno 1: 4,2; 4,2; 3,2; 3,2; 3,5; 4,2; 3,2. Aluno 2: 8; 2,5; 1; 4; 3; 4; 8. Aluno 3: 8; 5; 0,5; 3; 2,5; 4,6; 8,6. Aluno 4: 9; 3,5; 5; 8,5; 3,5; 7; 6. Aluno 5: 6; 8; 4; 7; 9; 7; 6.\n\nA pergunta: qual aluno deve ser encaminhado?",
        "1. Somar as notas de cada aluno: Aluno 1 = **25,7**; Aluno 2 = 30,5; Aluno 3 = 32,2; Aluno 4 = 42,5; Aluno 5 = 47.\n2. Como todos têm 7 notas, a menor soma dá a menor média: Aluno 1, com 25,7 ÷ 7 ≈ **3,67**.\n3. O Aluno 1 nunca tirou nota baixíssima, mas todas as notas dele são baixas. Resposta **A**.",
        {"B": "O Aluno 2 tem uma nota 1, mas também dois 8; sua média é 30,5 ÷ 7 ≈ 4,36.",
         "C": "O Aluno 3 tem a menor nota da tabela (0,5), mas sua média é 32,2 ÷ 7 = 4,6.",
         "D": "O Aluno 4 tem média 42,5 ÷ 7 ≈ 6,07.",
         "E": "O Aluno 5 tem a maior média: 47 ÷ 7 ≈ 6,71."},
        "Quem tem a menor nota da tabela tem também a menor média? Some as notas de cada aluno para conferir.",
        recs("138"),
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média aritmética"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de tabela")],
        prof("138",
             "calcular e comparar médias aritméticas a partir de uma tabela.",
             "como todos têm o mesmo número de notas, basta comparar as somas.",
             "o aluno tende a escolher quem tem a nota mais baixa (Aluno 3, com 0,5) sem fazer a conta; somar 7 decimais por aluno exige atenção."),
        "Discuta com a turma por que a menor nota isolada não indica a menor média, usando os Alunos 1 e 3 como exemplo.",
        "Escolas e redes de ensino usam avaliações diagnósticas para planejar ações de reforço e recuperação.",
        recsp("138"),
        fontes("138")),
    "139": mc(
        "O cometa Halley foi observado da Terra em 1836 e 1911; sua última aparição foi em **1986** e a próxima será em 2061.\n\nA pergunta: qual é o ano da **segunda** aparição do cometa antes de 2012?",
        "1. O intervalo entre as aparições: 1911 − 1836 = **75** anos (e 2061 − 1986 = 75).\n2. Antes de 2012, a aparição mais próxima é a de **1986** (a primeira, contando para trás).\n3. A segunda é 1986 − 75 = **1911**. Resposta **C**.",
        {"A": "1836 é a terceira aparição antes de 2012 (1911 − 75).",
         "B": "1862 é 2012 − 75 − 75: subtrai o período a partir de 2012, que não é ano de aparição.",
         "D": "1937 é 2012 − 75: subtrai o período a partir de 2012, que não é ano de aparição.",
         "E": "1986 é a primeira aparição antes de 2012, não a segunda."},
        "Conte para trás a partir de 2012: qual foi a última aparição? E a anterior a ela?",
        recs("139"),
        [cl(MAT, NUM, "sequências e progressões", "Sequência periódica (progressão aritmética)"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Interpretação de enunciado com datas")],
        prof("139",
             "reconhecer uma sequência periódica de anos e localizar um termo pedido.",
             "o período de 75 anos sai de uma subtração, e os anos 1911 e 1986 já estão no enunciado.",
             "a expressão \"segunda aparição anterior a 2012\" pede atenção: E é a primeira, e B e D subtraem o período a partir de 2012."),
        "Peça que os alunos montem a lista de aparições do Halley de 75 em 75 anos e localizem cada uma numa linha do tempo.",
        "Pelos dados da própria questão, a próxima passagem do cometa Halley está prevista para 2061.",
        recsp("139"),
        fontes("139")),
    "140": mc(
        "Gráfico do número de pessoas que acessaram a internet no Brasil nos segundos trimestres: 2009, **64,8** milhões; 2010, **73,7** milhões; 2011, **77,8** milhões.\n\nA pergunta: se a taxa de crescimento de 2011 para 2012 for igual à de 2010 para 2011, quantos milhões de pessoas acessarão a internet no segundo trimestre de 2012?",
        "1. Taxa de 2010 para 2011: (77,8 − 73,7) ÷ 73,7 = 4,1 ÷ 73,7 ≈ **0,0556** (cerca de 5,6%).\n2. Aplicar a mesma taxa sobre 2011: 77,8 × 1,0556 ≈ **82,1** milhões.\n3. Resposta **A**.",
        {"B": "83,3 é 77,8 + 5,5: soma a taxa (cerca de 5,5%) como se fosse 5,5 milhões de pessoas.",
         "C": "86,7 é 77,8 + 8,9: usa o aumento de 2009 para 2010 (73,7 − 64,8 = 8,9) em vez do de 2010 para 2011.",
         "D": "93,4 aplica sobre 2011 a taxa de 2009 para 2011 (77,8 ÷ 64,8 ≈ 1,20), que é de dois anos.",
         "E": SEM},
        "A taxa de crescimento é um aumento em porcentagem. Quanto 77,8 é maior que 73,7, em porcentagem?",
        recs("140"),
        [cl(MAT, NUM, "porcentagem e juros", "Taxa de crescimento percentual"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráfico de colunas")],
        prof("140",
             "calcular uma taxa de crescimento percentual e aplicá-la para fazer uma projeção.",
             "os valores estão escritos sobre as colunas do gráfico.",
             "é preciso usar o par certo de anos (2010 e 2011) e aplicar a taxa como porcentagem; C repete o aumento absoluto, e B soma a taxa como se fosse um número de pessoas."),
        "Peça que os alunos comparem duas projeções: somando o mesmo aumento absoluto e aplicando a mesma taxa percentual. Qual faz mais sentido?",
        "O acesso à internet no Brasil cresceu muito desde então, sobretudo pelo celular.",
        recsp("140"),
        fontes("140")),
}

salvar(PROVA, F)

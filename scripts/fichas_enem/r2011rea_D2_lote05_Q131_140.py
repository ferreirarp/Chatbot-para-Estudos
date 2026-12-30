#!/usr/bin/env python3
"""ENEM 2011, 2ª aplicação, 2º dia (caderno 6): fichas das questões 131 a 140
(131-135 de Linguagens; 136-140 de Matemática)."""
from base import cl, mc, salvar
from r2011rea_D2_comum import MAT, POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 30/12/2026 (finais da lista docs/status/listas/descomplica_2011rea_D2.txt).
# Nas 10, a frase "A resposta correta da questão N ... é a alternativa X" traz o mesmo número e a mesma letra do banco.
registrar("131", "relacao-entre-texto-e-imagem-potencializa-forca-de-persuasao-desse-anuncio/")
registrar("132", "situacao-social-em-que-o-falante-esta-inserido-e-determinante-para-o-uso-da-lingua/")
registrar("133", "arvore-da-lingua-ao-longo-dos-tres-andares-uma-instalacao-de-16-metros-de-altura-mostra-palavras/")
registrar("134", "o-exemplo-de-genero-textual-citado-e-largamente-utilizado-em-bibliotecas-suas-caracteristicas/")
registrar("135", "nesse-cartum-o-artista-lanca-mao-recurso-da-intertextualidade-para-construir-o-texto/")
registrar("136", "considere-que-o-esquema-represente-uma-trilha-poligonal-que-carlos-deve-percorrer-partindo-ponto/")
registrar("137", "uma-campanha-de-vacinacao-contra-um-tipo-especifico-de-virus-que-causa-uma-gripe-com-alto-indice-de/")
registrar("138", "o-sr-jose-compra-agua-vizinho-para-irrigar-sua-plantacao-situada-em-um-terreno-na-forma/")
registrar("139", "durante-o-seculo-xx-principal-fonte-primaria-de-geracao-de-energia-isto-e-principal-fonte-de/")
registrar("140", "um-aventureiro-chama-atencao-para-o-impacto-plastico-no-meio-ambiente-atravessando-maior/")

ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
FUN = "Funções da linguagem e comunicação (complemento)"
GRA = "Gramática da língua portuguesa (complemento)"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
RAZ = "razões e proporções"
PORC = "porcentagem e juros"
DADOS = "representação e análise de dados"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
AREAS = "comprimentos, áreas e volumes"
SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "131": mc(
        "Anúncio do WWF: sobre um fundo de gotas d'água, o texto \"Para ter ideia do que é um mundo sem água, imagine você sem 70% do seu corpo.\" Ao lado, a foto de uma criança carregando um balde na cabeça, num chão seco e rachado.\n\nA pergunta: qual é o principal objetivo do anúncio?",
        "O anúncio compara o planeta ao corpo do leitor: assim como ficaríamos sem 70% do corpo, o mundo pode ficar sem água. A foto mostra o que é viver na falta dela. O objetivo é **conscientizar de que o consumo exagerado de água agride o planeta** e levar o leitor a cuidar dela. Resposta **D**.",
        {"A": "Os 70% do corpo são uma comparação; o anúncio não informa que alguém pode perder parte do corpo.",
         "B": "Não há confronto de opiniões; há uma só mensagem.",
         "C": "O anúncio não enumera fatos; usa uma comparação de impacto.",
         "E": "A foto mostra quem sofre com a falta de água, mas não diz que essas pessoas vivem sem água \"em sacrifício pelo planeta\"."},
        "Por que o anúncio fala de \"70% do seu corpo\"? Que relação ele quer que você faça entre o seu corpo e o planeta?",
        recs("131"),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Campanha ambiental sobre água"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Comparação entre texto e imagem")],
        prof("131",
             "reconhecer o objetivo de conscientização do anúncio sobre o consumo de água.",
             "a frase do anúncio e a foto apontam para a falta de água.",
             "A atrai quem lê a comparação ao pé da letra; E atrai quem se prende só à foto.",
             "A H23 pede inferir em um texto quais são os objetivos de seu produtor e quem é seu público alvo, pela análise dos procedimentos argumentativos utilizados; aqui o passo decisivo é ver a comparação com o corpo como estratégia para conscientizar o leitor.",
             extra="O número de 70% de água no corpo é o usado pelo anúncio; as estimativas variam conforme a idade e a composição corporal, em geral entre cerca de 50% e 70%."),
        "Peça que os alunos calculem quanta água a família usa num dia (banho, louça, descarga) e proponham três formas de reduzir esse consumo.",
        "Desde 2010, a ONU reconhece o acesso à água potável e ao saneamento como um direito humano.",
        recsp("131"),
        fontes("131")),
    "132": mc(
        "Charge (em livro de Marcos Bagno): num casamento, um homem de terno pergunta: \"Já chegou todos os convidados?\". O outro responde: \"Não, só chegaram os familiares da noiva.\" As formas \"chegou\" e \"chegaram\" estão sublinhadas.\n\nA pergunta: considerando a situação comunicativa, o que há na charge?",
        "O primeiro usa \"chegou\" no singular com o sujeito \"todos os convidados\", no plural: concordância fora da norma padrão, comum na fala. O segundo usa \"chegaram\" no plural, com \"os familiares\", seguindo a norma padrão. Há uma **dualidade de registros: os dois usam regras distintas de concordância**. Resposta **B**.",
        {"A": "Só um dos falantes foge da norma padrão; o outro a segue. E a situação é uma conversa, em que variações são comuns.",
         "C": "O homem de terno é justamente quem usa a forma não padrão; não há registro \"bastante formal\" na fala dele.",
         "D": "A fala do segundo está de acordo com a norma padrão (\"chegaram os familiares\").",
         "E": "Não há consenso: os dois fazem a concordância de modos diferentes. E o ponto é a concordância, e não a regência."},
        "Compare as formas sublinhadas \"chegou\" e \"chegaram\". Os sujeitos estão no singular ou no plural?",
        recs("132"),
        [cl(POR, GRA, "Concordância, regência e colocação", "Concordância verbal com sujeito posposto"),
         cl(POR, ALP, CONTEXTO, "Registro e norma padrão")],
        prof("132",
             "reconhecer os dois registros da charge pela diferença na concordância verbal.",
             "os verbos estão sublinhados na charge.",
             "C atrai quem associa o terno à fala formal; E troca concordância por regência.",
             "A H27 pede reconhecer os usos da norma padrão da língua portuguesa nas diferentes situações de comunicação; aqui o passo decisivo é ver que, com o sujeito depois do verbo, um falante concorda e o outro não."),
        "Peça que os alunos procurem, em conversas ou na TV, frases com o sujeito depois do verbo e verifiquem se a concordância segue a norma padrão.",
        "Marcos Bagno é autor de *Preconceito linguístico*, livro muito usado nas escolas para discutir a variação linguística.",
        recsp("132"),
        fontes("132")),
    "133": mc(
        "Texto da *Revista Língua Portuguesa* (2006), \"Árvore da Língua\": ao longo de três andares, uma instalação de 16 metros mostra palavras com mais de 6 mil anos, projetadas em folhas; ela fala da evolução do indo-europeu ao latim e ao português. Foi criada pelo designer Rafic Farah, com um mantra de Arnaldo Antunes que canta \"língua\" e \"palavra\" em vários idiomas.\n\nA pergunta: pela finalidade e pela estrutura, o texto, do domínio jornalístico, é caracterizado como quê?",
        "O texto é curto e reúne dados objetivos sobre um único objeto: altura, número de andares, idade das palavras, autor, trilha sonora. Não conta um fato novo nem traz entrevista. É um **quadro informativo, que apresenta dados sobre um objeto**. Resposta **A**.",
        {"B": "O texto não relata um acontecimento recente (como uma inauguração); descreve a instalação.",
         "C": "Uma reportagem trata do assunto de forma ampla, com várias fontes; o texto é curto e focado num objeto.",
         "D": "Uma legenda acompanha uma imagem; o texto funciona sozinho e não retoma uma informação dada antes.",
         "E": "Não há perguntas e respostas nem opinião de um entrevistado."},
        "O texto conta um fato, entrevista alguém ou apresenta dados sobre uma coisa? Quantas informações sobre a instalação ele traz?",
        recs("133"),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Quadro informativo"),
         cl(POR, ARG, "organização e progressão textual", "Gêneros jornalísticos")],
        prof("133",
             "identificar o gênero quadro informativo pela finalidade e pela estrutura do texto.",
             "o texto é curto e só traz dados sobre a instalação.",
             "B e C atraem porque são gêneros jornalísticos mais conhecidos; o aluno precisa notar que o texto não relata um fato nem aprofunda um assunto.",
             "A H1 pede identificar as diferentes linguagens e seus recursos expressivos como elementos de caracterização dos sistemas de comunicação; aqui o passo decisivo é reconhecer o gênero pela sua forma: dados reunidos sobre um objeto."),
        "Peça que os alunos escrevam um quadro informativo sobre um lugar da cidade, com cinco dados objetivos, à maneira de uma revista.",
        "O Museu da Língua Portuguesa, onde fica a Árvore da Língua, foi inaugurado em 2006 na Estação da Luz, em São Paulo.",
        recsp("133"),
        fontes("133")),
    "134": mc(
        "Texto da Biblioteca Goiandira Ayres do Couto, \"Dados Internacionais de Catalogação na Publicação\": \"Departamento Estadual de Trânsito de Goiás. Manual de primeiros socorros no trânsito / DETRAN-GO; (org.) Clives Pereira Sanches. Goiânia: DETRAN-GO, 2005. 25 p.; il. 1. Primeiros Socorros. 2. Trânsito. 3. Acidentes. 4. Emergências. I. Sanches, Clives Pereira. II. Título. CDU: 351.88:656.11(81)\".\n\nA pergunta: pelas características, a que gênero pertence esse texto, muito usado em bibliotecas?",
        "O texto traz, em formato padronizado, os dados que identificam um livro: autor, título, organizador, cidade, editora, ano, páginas, assuntos e o código de classificação (CDU). É a **ficha catalográfica**, que serve para **identificar uma obra**. Resposta **B**.",
        {"A": "O texto não dá instruções ao leitor; registra dados.",
         "C": "Um formulário tem campos a preencher; e a ficha traz dados da obra, não só do autor.",
         "D": "Os assuntos numerados são só uma parte da ficha.",
         "E": "O texto não ensina passos de busca."},
        "Para que serve um texto que traz título, autor, ano, número de páginas e um código? Onde você já viu um texto assim?",
        recs("134"),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Ficha catalográfica"),
         cl(POR, FUN, "Elementos da comunicação", "Texto padronizado de biblioteca")],
        prof("134",
             "reconhecer a ficha catalográfica pela função de identificar uma obra.",
             "o próprio título do texto fala em \"catalogação\".",
             "D atrai quem vê os assuntos numerados e os toma pelo texto todo.",
             "A H1 pede identificar as diferentes linguagens e seus recursos expressivos como elementos de caracterização dos sistemas de comunicação; aqui o passo decisivo é ligar a forma padronizada do texto à sua função nas bibliotecas."),
        "Peça que os alunos procurem a ficha catalográfica no verso da folha de rosto de um livro didático e identifiquem cada informação.",
        "Muitas bibliotecas oferecem hoje catálogos on-line, que reúnem as mesmas informações da ficha catalográfica.",
        recsp("134"),
        fontes("134")),
    "135": mc(
        "Cartum de Luscar: um apresentador, com uma vareta, aponta um mapa do Brasil todo escuro, como na previsão do tempo da TV, e diz: \"E vamos à previsão de mortos e feridos para esta semana...\".\n\nA pergunta: o cartum usa a intertextualidade, remetendo a outro texto. Que crítica esse recurso revela?",
        "O cartum imita a previsão do tempo do telejornal, mas troca chuva e sol por \"mortos e feridos\". A violência aparece como algo tão certo e frequente quanto o tempo. A crítica é **aos altos níveis de violência no país, veiculados pela mídia**. Resposta **B**.",
        {"A": "O cartum não critica a qualidade da informação; a previsão em si é uma imitação.",
         "C": "Não há crítica à imparcialidade dos telejornais.",
         "D": "O cartum não fala dos critérios para escolher as notícias.",
         "E": "O cartum não diz que a mídia incentiva a violência; diz que a violência é tão comum que poderia ser \"prevista\"."},
        "A que quadro da TV o cartum se refere? O que ele coloca no lugar da chuva e do sol?",
        recs("135"),
        [cl(POR, FUN, "Intertextualidade", "Paródia da previsão do tempo"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Crítica à violência em cartum")],
        prof("135",
             "reconhecer a paródia da previsão do tempo como crítica aos altos níveis de violência.",
             "o mapa e a vareta lembram de imediato a previsão do tempo.",
             "E atrai quem acha que toda crítica envolvendo a mídia acusa a própria mídia.",
             "A H4 pede reconhecer posições críticas aos usos sociais que são feitos das linguagens e dos sistemas de comunicação e informação; aqui o passo decisivo é ver que a imitação da linguagem do telejornal serve para criticar a banalização da violência."),
        "Peça que os alunos criem um cartum que imite outro quadro da TV (como a cotação do dólar) para criticar um problema social.",
        "O Atlas da Violência, do Ipea e do Fórum Brasileiro de Segurança Pública, reúne a cada ano os dados de homicídios do país.",
        recsp("135"),
        fontes("135")),
    "136": mc(
        "Uma trilha poligonal vai do ponto A ao ponto M, passando por B, C, D, E, F, G, H, I, J e L (a figura mostra uma espiral de segmentos retos, de fora para dentro). O segmento AB tem 11 m, e cada segmento seguinte tem 1 m a menos que o anterior.\n\nA pergunta: quantos metros Carlos terá caminhado ao percorrer toda a trilha?",
        "De A a M há 11 segmentos (AB, BC, CD, DE, EF, FG, GH, HI, IJ, JL, LM). Os comprimentos formam uma progressão aritmética: 11, 10, 9, ..., 1.\n\nSoma = (primeiro + último) × número de termos ÷ 2 = (11 + 1) × 11 ÷ 2 = **66 m**. Resposta **D**.",
        {"A": SEM_CONTA,
         "B": "É 11 × 11 = 121: como se os 11 segmentos tivessem todos 11 m.",
         "C": SEM_CONTA,
         "E": "É a soma 11 + 10 + ... + 2 = 65: esquece o último segmento, LM, de 1 m."},
        "Conte quantos segmentos há de A até M. Se o primeiro tem 11 m e cada um tem 1 m a menos, quanto mede o último?",
        recs("136"),
        [cl(MAT, NUM, "sequências e progressões", "Soma de progressão aritmética"),
         cl(MAT, GEO, AREAS, "Comprimento de trilha poligonal")],
        prof("136",
             "somar os termos de uma progressão aritmética decrescente.",
             "os números são pequenos e podem ser somados um a um.",
             "o aluno precisa contar os segmentos na figura; esquecer o último leva a E.",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos; aqui o passo decisivo é reconhecer a sequência 11, 10, ..., 1 e somá-la."),
        "Peça que os alunos desenhem uma espiral como a da figura em papel quadriculado e meçam os segmentos para conferir a soma.",
        "Aplicativos de corrida e caminhada calculam a distância percorrida somando os pequenos trechos retos do trajeto registrado pelo GPS.",
        recsp("136"),
        fontes("136")),
    "137": mc(
        "Uma cidade de 186 000 habitantes vai vacinar contra um vírus de gripe com alta mortalidade. O critério de prioridade é a porcentagem de mortes em cada grupo, em ordem decrescente. A tabela traz contaminadas, curadas e mortas:\n\n| Grupo | Contaminadas | Curadas | Mortas |\n|---|---|---|---|\n| Recém-nascidos | 280 | 140 | 140 |\n| Mulheres gestantes | 1 020 | 765 | 255 |\n| Crianças de 3 a 10 anos | 2 340 | 819 | 1 521 |\n| Idosos de 60 a 80 anos | 3 500 | 2 520 | 980 |\n| Pessoas com alto nível de obesidade | 800 | 560 | 240 |\n\nA pergunta: qual grupo tem maior prioridade de vacinação?",
        "Porcentagem de mortos = mortas ÷ contaminadas:\n- recém-nascidos: 140 ÷ 280 = 50%;\n- gestantes: 255 ÷ 1 020 = 25%;\n- **crianças de 3 a 10 anos: 1 521 ÷ 2 340 = 65%**;\n- idosos: 980 ÷ 3 500 = 28%;\n- obesidade: 240 ÷ 800 = 30%.\n\nO maior valor é o das **crianças entre 3 e 10 anos**. Resposta **A**.",
        {"B": "Os idosos têm o maior número de contaminados, mas o critério é a porcentagem de mortes (28%), e não o número de casos.",
         "C": "O critério é a porcentagem de mortes, e não de curas; e a das gestantes é a menor (25%).",
         "D": "Os recém-nascidos têm 50% de mortes, menos que as crianças (65%); expectativa de vida não é o critério.",
         "E": "O critério não é o risco de outras doenças; e o grupo tem 30% de mortes, menos que as crianças."},
        "Para cada grupo, divida o número de mortos pelo número de contaminados. Qual porcentagem é a maior?",
        recs("137"),
        [cl(MAT, NUM, PORC, "Porcentagem de mortalidade por grupo"),
         cl(MAT, EST, DADOS, "Leitura de tabela")],
        prof("137",
             "calcular a porcentagem de mortes em cada grupo e compará-las.",
             "as divisões dão porcentagens redondas.",
             "B atrai quem compara números absolutos em vez de porcentagens.",
             "A H26 pede analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos; aqui o passo decisivo é transformar os números da tabela em porcentagens antes de comparar os grupos."),
        "Peça que os alunos montem uma tabela com dados de vacinação da sua cidade e calculem a porcentagem de vacinados por faixa etária.",
        "Nas campanhas de vacinação contra a gripe, o Ministério da Saúde define grupos prioritários, como crianças, idosos e gestantes.",
        recsp("137"),
        fontes("137")),
    "138": mc(
        "O Sr. José irriga uma plantação num terreno quadrado de 30 m de lado e paga R$ 100,00 por mês pela água, levada por tubos de ½ polegada de diâmetro. Ele compra outro terreno igual e passa a ter um terreno retangular de 30 m por 60 m.\n\nA pergunta: quanto ele deve pagar por mês pela água que passará a consumir?",
        "A água consumida é proporcional à área irrigada:\n- área antiga: 30 × 30 = 900 m²;\n- área nova: 30 × 60 = 1 800 m², o dobro.\n\nSe a área dobra, o consumo e o valor também dobram: 2 × R$ 100,00 = **R$ 200,00**. Resposta **C**.",
        {"A": "Mantém o mesmo valor, como se a área não tivesse mudado.",
         "B": SEM_CONTA,
         "D": SEM_CONTA,
         "E": SEM_CONTA},
        "Compare as duas áreas: quantas vezes a nova é maior que a antiga? O que acontece com o valor da água?",
        recs("138"),
        [cl(MAT, GEO, AREAS, "Área de quadrado e de retângulo"),
         cl(MAT, NUM, RAZ, "Proporcionalidade entre área e consumo")],
        prof("138",
             "relacionar o aumento da área ao aumento proporcional do consumo de água.",
             "a área nova é exatamente o dobro da antiga.",
             "o diâmetro do tubo é um dado que não entra na conta; quem tenta usá-lo se perde.",
             "A H14 pede avaliar proposta de intervenção na realidade utilizando conhecimentos geométricos relacionados a grandezas e medidas; aqui o passo decisivo é comparar as áreas para avaliar o novo gasto."),
        "Peça que os alunos calculem a área de um canteiro da escola e estimem quanta água seria gasta se ele dobrasse de tamanho.",
        "Segundo a Agência Nacional de Águas, a irrigação é o uso que mais retira água no Brasil.",
        recsp("138"),
        fontes("138")),
    "139": mc(
        "Gráfico de barras \"Matriz energética brasileira de 1940 a 2000\" (*Almanaque Abril 2010*): para cada década, a porcentagem de energia de cada fonte primária (lenha, biomassa, hidráulica, petróleo, carvão mineral, gás natural, nuclear). Em 1940, a lenha ocupa mais de 80% da barra; ela diminui a cada década, e o petróleo cresce, passando a ocupar a maior parte a partir de 1980.\n\nA pergunta: entre quais fontes ocorreu a troca da principal fonte primária de energia no Brasil?",
        "Em 1940, a maior parte da barra é **lenha** (mais de 80%). Ao longo das décadas, a lenha cai e o **petróleo** cresce, até se tornar a maior fatia, perto de 50% em 1980 e 2000. A troca foi **da lenha para o petróleo**. Resposta **D**.",
        {"A": "O carvão nunca foi a principal fonte; e a energia nuclear é uma fatia muito pequena em 2000.",
         "B": "O carvão mineral é uma fatia pequena em todas as décadas; a principal fonte em 1940 era a lenha.",
         "C": "A energia nuclear aparece só no fim, com uma fatia muito pequena.",
         "E": "O carvão nunca passou a ser a principal fonte."},
        "Qual fonte ocupa a maior parte da barra de 1940? E qual ocupa a maior parte da barra de 2000?",
        recs("139"),
        [cl(MAT, EST, DADOS, "Gráfico de barras empilhadas"),
         cl(MAT, NUM, PORC, "Comparação de porcentagens")],
        prof("139",
             "ler um gráfico de barras empilhadas e identificar a troca da principal fonte de energia.",
             "a diferença de tamanho entre as fatias de lenha e petróleo é muito visível.",
             "o aluno precisa associar cada textura da legenda à fonte certa; confundir as texturas leva a B ou E.",
             "A H26 pede analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos; aqui o passo decisivo é comparar as maiores fatias do começo e do fim do período."),
        "Peça que os alunos pesquisem a matriz energética brasileira atual e montem um gráfico comparando com o de 2000.",
        "Hoje, as usinas hidrelétricas são a principal fonte de geração de eletricidade no Brasil.",
        recsp("139"),
        fontes("139")),
    "140": mc(
        "Um aventureiro atravessou a maior concentração de lixo do mundo num veleiro feito de recipientes recicláveis, que flutua graças a 12 mil garrafas plásticas. No Brasil, a produção mensal de garrafas plásticas é de 9 bilhões de unidades; 47% são reaproveitadas, e o restante vai para o lixo (*Época*, 2010).\n\nA pergunta: quantos barcos como esse daria para construir com as garrafas que vão para o lixo no Brasil?",
        "Vão para o lixo 100% − 47% = 53% das garrafas:\n\n0,53 × 9 000 000 000 = 4 770 000 000 garrafas.\n\nNúmero de barcos = 4 770 000 000 ÷ 12 000 = **397 500**. Resposta **B**.",
        {"A": "É 4 230 000 000 ÷ 12 000 = 352 500: usa os 47% reaproveitados, e não os 53% que vão para o lixo.",
         "C": "É 9 000 000 000 ÷ 12 000 = 750 000: usa todas as garrafas produzidas.",
         "D": "É 4 230 000 000 ÷ 120 = 35 250 000: usa os 47% e ainda divide por 120 em vez de 12 000.",
         "E": "É 4 770 000 000 ÷ 120 = 39 750 000: a porcentagem está certa, mas divide por 120 em vez de 12 000."},
        "Primeiro descubra a porcentagem que vai para o lixo. Depois calcule quantas garrafas são e divida pelo número de garrafas de um barco.",
        recs("140"),
        [cl(MAT, NUM, PORC, "Porcentagem do restante"),
         cl(MAT, NUM, OPER, "Divisão com números grandes")],
        prof("140",
             "calcular a porcentagem que vai para o lixo e dividir pelo número de garrafas de cada barco.",
             "as operações são diretas.",
             "usar os 47% no lugar dos 53% leva a A; errar os zeros dos números grandes leva a D ou E.",
             "A H3 pede resolver situação-problema envolvendo conhecimentos numéricos; aqui o passo decisivo é usar o complemento (53%) e controlar a ordem de grandeza dos números."),
        "Peça que os alunos contem as garrafas plásticas usadas pela turma numa semana e calculem quantas semanas levariam para juntar 12 mil.",
        "O barco Plastiki, do aventureiro David de Rothschild, feito de garrafas plásticas, cruzou o oceano Pacífico em 2010.",
        recsp("140"),
        fontes("140")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

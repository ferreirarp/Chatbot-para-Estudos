#!/usr/bin/env python3
"""ENEM 2015, 2ª aplicação, 1º dia (caderno 9): fichas das questões 11 a 20 (Ciências Humanas)."""
from base import cl, mc, salvar
from r2015rea_D1_comum import FIL, GEO, HIS, PROVA, SOC, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 18/12/2026).
# sem_letra: o endereço apareceu, mas a letra da resolução não estava visível no resultado.
registrar(11, "mudanca-apresentada-na-tabela-e-reflexo-da-lei-eusebio-de-queioz-que-em-1850/", sem_letra=True)
registrar(12, "o-acumulo-gradual-de-sais-nas-camadas-superiores-solo-um-processo-chamado-salinizacao/", AS + "25808")
registrar(13, "o-processo-indicado-no-grafico-demonstra-um-aumento-significativo-da-populacao-urbana/", AS + "25809")
registrar(14, "os-nossos-ancestrais-dedicavam-se-caca-pesca-e-coleta-de-frutas-e-vegetais/", AS + "25816",
          AG + "historia/pre-historia/03-enem-ppl-2015-os-nossos-ancestrais-dedicavam-se-a-caca-a-pesca-e-a-coleta-de-frutas-e-vegetais.php")
registrar(15, "figuras-representam-distancia-real-d-entre-duas-residencias-e-distancia-proporcional-d/", AS + "25817")
registrar(16, "dubai-e-uma-cidade-estado-planejada-para-estarrecer-os-visitantes-sao-tamanhos-e-formatos-grandioso/", AS + "25825")
registrar(17, "sabe-se-o-que-era-mata-nordeste-antes-da-monocultura-da-cana-um-arvoredo-tanto-e-tamanho/", AS + "25826")
registrar(18, "na-sociedade-democratica-opinioes-de-cada-um-nao-sao-fortalezas-ou-castelos/", AS + "25827", sem_letra=True)
registrar(19, "colonizar-afirmava-em-1912-um-eminente-jurista-e-relacionar-se-com-os-paises-novos-para-tirar/", AS + "25831",
          AG + "historia/contemporanea-3/01-enem-2015-ppl-colonizar-afirmava-em-1912-um-eminente-jurista-e-relacionar-se-com-os-paises.php")
registrar(20, "nao-e-possivel-passar-das-trevas-da-ignorancia-para-luz-da-ciencia-nao-ser-lendo-com-um-amor/", AS + "25832",
          AG + "filosofia/moderna-2/03-enem-ppl-2015-nos-textos-sao-apresentados-pontos-de-vista-distintos-sobre-as-mudancas-culturais.php",
          sem_letra=True)

ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
REP = "Representação espacial"
CFIL = "Filosofia: períodos e temas (complemento)"
CSOC = "Sociologia: conceitos e temas (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
CGEO = "Geografia: conceitos e população (complemento)"

F = {
    "11": mc(
        "Tabela com a estimativa de escravos africanos desembarcados no Brasil: 64 262 (1846), 75 893 (1847), 76 338 (1848), 70 827 (1849), 37 672 (1850), 7 058 (1851) e 1 234 (1852).\n\nA pergunta: a mudança mostrada na tabela é reflexo da Lei Eusébio de Queirós, que, em 1850, fez o quê?",
        "A tabela mostra uma queda brusca a partir de 1850: de mais de 70 mil africanos por ano para pouco mais de mil em 1852. Isso indica que a entrada de novos escravos foi interrompida. A Lei Eusébio de Queirós (1850), aprovada sob forte pressão da Inglaterra, proibiu o tráfico negreiro e passou a tratá-lo como **pirataria**, com repressão efetiva no mar. Resposta **B**.",
        {"A": "A escravidão só foi abolida em 1888, pela Lei Áurea; a lei de 1850 atingiu o tráfico, não a escravidão de quem já estava no Brasil.",
         "C": "Aumentar taxas apenas encareceria a importação; não explicaria a queda para quase zero em dois anos.",
         "D": "A libertação dos escravos com mais de 60 anos foi a Lei dos Sexagenários (Saraiva-Cotegipe), de 1885.",
         "E": "A alforria já existia antes; a lei que garantiu ao escravo o direito de comprar a liberdade com seu pecúlio foi a do Ventre Livre (1871)."},
        "A tabela mede quantos africanos **chegavam** ao Brasil. Uma lei que faz esse número cair quase a zero mexe com a escravidão ou com o comércio de escravos pelo oceano?",
        recs(11),
        [cl(HIS, CHIS, "Brasil Império", "Lei Eusébio de Queirós (1850) e o fim do tráfico negreiro"),
         cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Pressão inglesa e repressão ao tráfico como pirataria")],
        prof(11,
             "relacionar a queda do desembarque de africanos à proibição do tráfico pela Lei Eusébio de Queirós.",
             "a tabela mostra claramente a queda a partir de 1850.",
             "as alternativas trazem outras leis abolicionistas (Lei Áurea, Sexagenários, Ventre Livre); o aluno precisa distinguir o fim do tráfico do fim da escravidão."),
        "Monte uma linha do tempo das leis abolicionistas (1831, 1850, 1871, 1885, 1888) e peça que a turma explique, para cada uma, quem foi atingido e o que continuou igual.",
        "O banco de dados Slave Voyages, citado como fonte da tabela, é usado por pesquisadores para estimar o tráfico atlântico; o Brasil foi o país que mais recebeu africanos escravizados nas Américas.",
        recsp(11),
        fontes(11)),
    "12": mc(
        "Texto de G. Miller (*Ciência ambiental*): o acúmulo gradual de sais nas camadas superiores do solo, a salinização, retarda o crescimento das safras, diminui a produção, mata as plantas e arruína o solo. A salinização mais grave ocorre na Ásia, em especial na China, na Índia e no Paquistão.\n\nA pergunta: qual é a causa direta desse impacto em áreas agrícolas?",
        "Toda água de irrigação traz um pouco de sais dissolvidos. Em regiões quentes e secas, a água evapora rapidamente da superfície, mas os sais ficam. Com a irrigação repetida e sem drenagem adequada, esses sais se acumulam na camada superior do solo. A causa direta é a **instalação de sistemas de irrigação**. Resposta **E**.",
        {"A": "A rotação de cultivos (alternar plantas no mesmo terreno) é uma prática de conservação que ajuda o solo; não acrescenta sais.",
         "B": "Associar culturas (plantar espécies diferentes juntas) também protege o solo; não tem relação com sais.",
         "C": "O plantio em curvas de nível reduz a erosão em terrenos inclinados; não traz sais para o solo.",
         "D": "Manipular os genes das plantas não muda a quantidade de sais no solo; ao contrário, há pesquisas de plantas mais tolerantes ao sal."},
        "De onde vêm os sais que se acumulam no solo? Pense no que a agricultura coloca no terreno em grande quantidade nas regiões secas da Ásia.",
        recs(12),
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Irrigação e salinização dos solos"),
         cl(GEO, AMB, "As questões ambientais contemporâneas", "Degradação de solos agrícolas")],
        prof(12,
             "identificar a irrigação mal manejada como causa da salinização dos solos.",
             "as alternativas A, B e C são práticas conhecidas de conservação do solo, fáceis de eliminar.",
             "o texto não dá pista sobre a causa; o aluno precisa saber que a água de irrigação traz sais e que a evaporação os deixa no solo. D atrai quem associa qualquer técnica moderna a dano ambiental."),
        "Faça o experimento simples de evaporar água com um pouco de sal num prato: o que sobra? Relacione com a irrigação no semiárido nordestino.",
        "A salinização é um problema conhecido em perímetros irrigados do semiárido brasileiro, como os do vale do São Francisco, e a Embrapa pesquisa técnicas de drenagem e plantas tolerantes ao sal.",
        recsp(12),
        fontes(12)),
    "13": mc(
        "Gráfico do IBGE \"População residente, por situação do domicílio, Brasil, 1940/2000\" (milhões de habitantes, urbana / rural): 1940: 12,9 / 28,3; 1950: 18,8 / 33,2; 1960: 31,3 / 38,8; 1970: 52,1 / 41,1; 1980: 80,4 / 38,6; 1991: 111 / 35,8; 2000: 138 / 31,8.\n\nA pergunta: o aumento da população urbana em relação à rural pode ser explicado por quê?",
        "A população urbana passa a ser maior que a rural entre 1960 e 1970 e depois cresce muito, enquanto a rural diminui. Nesse período o Brasil se industrializou: as fábricas, o comércio e os serviços se concentraram nas cidades e ofereciam empregos. Ao mesmo tempo, a mecanização e a concentração de terras expulsavam trabalhadores do campo. A explicação é a **atração de mão de obra pelo setor produtivo concentrado nas áreas urbanas**. Resposta **A**.",
        {"B": "O clima pode expulsar população em algumas regiões (como nas secas do Nordeste), mas não explica um processo nacional; e \"instabilidade climática\" não aumentou nesse período.",
         "C": "As escolas estavam mais nas cidades, mas isso é consequência e fator secundário; o grande motor da migração foi o emprego.",
         "D": "Os programas assistenciais de grande porte são posteriores à maior parte do êxodo rural mostrado no gráfico.",
         "E": "Não houve redução de subsídios ao campo; a política agrícola do período financiou a modernização, que mecanizou e dispensou trabalhadores."},
        "Em que década a coluna urbana passa a coluna rural? O que estava acontecendo com a economia brasileira nessa época?",
        recs(13),
        [cl(GEO, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Êxodo rural e urbanização (1940-2000)"),
         cl(GEO, CGEO, "População e demografia", "Leitura de gráfico de população urbana e rural")],
        prof(13,
             "relacionar a urbanização brasileira à industrialização e à atração de mão de obra pelas cidades.",
             "o gráfico mostra a inversão de forma clara, e só A fala do mercado de trabalho.",
             "C é verdadeira como fato isolado e pode atrair; o aluno precisa escolher a causa principal."),
        "Peça que a turma calcule a porcentagem de população urbana em 1940 e em 2000 a partir do gráfico e compare com o dado mais recente do IBGE.",
        "O Censo 2022 do IBGE confirmou que a grande maioria dos brasileiros vive em áreas urbanas.",
        recsp(13),
        fontes(13)),
    "14": mc(
        "Texto de P. P. Hall: nossos ancestrais viviam da caça, da pesca e da coleta de frutas e vegetais, porque ainda não conheciam a agricultura e a pecuária. Quando os alimentos acabavam, mudavam o acampamento para outro lugar.\n\nA pergunta: o texto se refere a que movimento migratório?",
        "Grupos que não plantam nem criam animais dependem do que a natureza oferece. Quando o alimento de um lugar acaba, o grupo se desloca. Esse modo de vida, sem moradia fixa, chama-se **nomadismo**. Ele mudou com a Revolução Neolítica, quando a agricultura permitiu que os grupos se fixassem. Resposta **D**.",
        {"A": "Sedentarismo é o contrário: viver num lugar fixo, o que só ficou possível com a agricultura.",
         "B": "Transumância é o deslocamento sazonal de pastores com o rebanho; o texto diz que esses grupos ainda não criavam animais.",
         "C": "Êxodo rural é a saída do campo para a cidade, um fenômeno muito posterior.",
         "E": "Pendularismo é o vaivém diário entre a cidade onde se mora e a cidade onde se trabalha ou estuda."},
        "Esses grupos tinham casa fixa? Qual palavra designa quem vive mudando de lugar?",
        recs(14),
        [cl(HIS, CHIS, "Pré-história e Antiguidade oriental", "Caçadores-coletores e nomadismo"),
         cl(GEO, CGEO, "População e demografia", "Tipos de movimento populacional (nomadismo, transumância, pendularismo)")],
        prof(14,
             "reconhecer o nomadismo dos caçadores-coletores e distingui-lo de outros movimentos populacionais.",
             "o texto descreve com clareza a mudança de acampamento quando o alimento acaba.",
             "B (transumância) é o distrator mais próximo; o aluno precisa saber que ela envolve rebanhos."),
        "Peça um quadro com os cinco termos das alternativas, uma definição e um exemplo atual ou histórico de cada um.",
        "O pendularismo é comum nas regiões metropolitanas brasileiras, onde muita gente gasta horas por dia no deslocamento entre casa e trabalho.",
        recsp(14),
        fontes(14)),
    "15": mc(
        "Figura: no desenho do terreno, a distância real entre duas casas é D = 2 000 m; na carta (mapa), a distância entre elas é d = 40 mm.\n\nA pergunta: qual é a escala numérica correta?",
        "A escala diz quantas vezes o terreno foi reduzido no mapa: E = d/D, com as duas distâncias **na mesma unidade**. Passando 2 000 m para milímetros: 2 000 × 1 000 = 2 000 000 mm. Então 2 000 000 ÷ 40 = 50 000. Cada milímetro do mapa vale 50 000 mm no terreno: escala **1/50 000**. Resposta **C**.",
        {"A": "1/50 sai de dividir 2 000 por 40 sem converter metros em milímetros (2 000 ÷ 40 = 50).",
         "B": "1/5 000 sai de converter metros em centímetros (200 000 cm) e dividir pelos 40, que estão em milímetros (200 000 ÷ 40 = 5 000).",
         "D": "1/80 000 sai de multiplicar 2 000 por 40 em vez de dividir.",
         "E": "1/80 000 000 sai de converter para milímetros e multiplicar por 40 (2 000 000 × 40) em vez de dividir."},
        "Antes de dividir, coloque as duas distâncias na mesma unidade. Quantos milímetros há em 1 metro?",
        recs(15),
        [cl(GEO, REP, "Projeções cartográficas", "Escala numérica: conversão de unidades e cálculo"),
         cl(GEO, CGEO, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Relação entre mapa e terreno")],
        prof(15,
             "calcular a escala numérica a partir da distância real e da distância no mapa.",
             "a conta é curta e os dados estão na figura.",
             "o erro principal é esquecer de converter as unidades: quem divide 2 000 por 40 marca A (1/50); quem converte para centímetros marca B; quem multiplica cai em D ou E."),
        "Dê aos alunos um mapa do bairro com escala e peça que meçam com régua a distância da escola a um ponto conhecido e a convertam em metros.",
        "Aplicativos de mapas mostram uma barra de escala que muda com o zoom, um bom exemplo de escala gráfica no dia a dia.",
        recsp(15),
        fontes(15)),
    "16": mc(
        "Texto do UOL Viagem: Dubai é uma cidade-estado planejada para impressionar os visitantes, com hotéis e centros comerciais gigantes, um shopping com pista de esqui no deserto quente, ilhas artificiais milionárias no golfo Pérsico, a torre mais alta do mundo (Burj Dubai) e o projeto de um campo de golfe coberto e refrigerado.\n\nA pergunta: essas características da paisagem resultam do quê?",
        "Pista de esqui no deserto, ilhas construídas no mar, o prédio mais alto do mundo, golfe refrigerado: tudo isso exige engenharia e tecnologia avançadas para criar um espaço que a natureza local não oferece. A paisagem de Dubai resulta da **utilização de tecnologia para transformar o espaço**. Resposta **C**.",
        {"A": "Os exemplos são de turismo e lazer, não de controle territorial ou militar.",
         "B": "Refrigerar um campo de golfe e uma pista de esqui no deserto gasta muita energia; não há preocupação ambiental nisso.",
         "D": "O petróleo ajudou a enriquecer a região, mas a pergunta é sobre a paisagem descrita, que é produto da engenharia; e Dubai hoje depende mais de turismo, comércio e finanças do que do petróleo.",
         "E": "Os empreendimentos são de luxo e não visam reduzir desigualdades."},
        "O que é preciso para ter neve num shopping e ilhas onde antes era mar? Que recurso humano torna isso possível?",
        recs(16),
        [cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Dubai: tecnologia, turismo e produção do espaço"),
         cl(GEO, CGEO, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Paisagem artificial e transformação do espaço")],
        prof(16,
             "reconhecer a tecnologia como agente de transformação do espaço geográfico.",
             "todos os exemplos do texto são obras de engenharia.",
             "D atrai quem lembra que o Oriente Médio é rico em petróleo; o aluno precisa ver que a pergunta é sobre a paisagem, não sobre a origem do dinheiro."),
        "Mostre imagens de satélite das ilhas artificiais de Dubai (Palm Jumeirah) em datas diferentes e peça que a turma descreva a transformação.",
        "A Burj Khalifa, inaugurada em 2010 com o nome que substituiu \"Burj Dubai\", segue entre os edifícios mais altos do mundo.",
        recsp(16),
        fontes(16)),
    "17": mc(
        "Texto de Gilberto Freyre (*Nordeste*): antes da monocultura da cana, a mata do Nordeste era um arvoredo imenso e fechado. O canavial abriu clareiras pelo modo mais cru, a queimada, e se estendeu como \"canavial civilizador, mas ao mesmo tempo devastador\".\n\nA pergunta: analisando os efeitos da atividade canavieira sobre o meio físico, o autor aponta um paradoxo. Qual?",
        "Paradoxo é a união de duas ideias que parecem se opor. Freyre chama o canavial de \"civilizador\" (trouxe a economia, os engenhos e a sociedade colonial) e, na mesma frase, de \"devastador\" (destruiu a mata pelo fogo). O paradoxo é um **modelo civilizatório que causou danos ambientais**. Resposta **B**.",
        {"A": "A escravidão foi central na economia canavieira, mas o texto não fala de trabalho; fala do meio físico.",
         "C": "O autor não discute a eficiência das técnicas; a queimada é citada como forma de destruir a mata.",
         "D": "A concentração de riqueza é verdadeira, mas não é o paradoxo descrito no texto.",
         "E": "A monocultura exportadora é uma característica da atividade, não uma contradição entre ideias opostas."},
        "Procure no texto as duas palavras opostas usadas para descrever o canavial. Qual alternativa junta essas duas ideias?",
        recs(17),
        [cl(HIS, PROD, "Economia agro-exportadora brasileira", "Economia açucareira e destruição da Mata Atlântica"),
         cl(GEO, AMB, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Queimadas e desmatamento no Nordeste colonial")],
        prof(17,
             "identificar no texto de Freyre o paradoxo entre o caráter civilizador e o devastador da lavoura canavieira.",
             "o texto traz as duas palavras-chave lado a lado (\"civilizador, mas ao mesmo tempo devastador\").",
             "A, D e E são fatos verdadeiros sobre a economia açucareira; o aluno precisa responder ao que o texto diz sobre o meio físico."),
        "Peça que a turma pesquise quanto resta hoje da Mata Atlântica e relacione com os ciclos econômicos (açúcar, café, expansão urbana).",
        "A Mata Atlântica, onde ficavam os canaviais do Nordeste colonial, é um dos biomas brasileiros mais devastados, e organizações como a SOS Mata Atlântica monitoram seus remanescentes.",
        recsp(17),
        fontes(17)),
    "18": mc(
        "Texto de Fernando Savater: na sociedade democrática, as opiniões não são fortalezas em que nos fechamos. Devemos argumentar com razões e também estar dispostos a ser convencidos pelas melhores razões. A verdade buscada é sempre um resultado, não um ponto de partida, e a busca inclui a conversa entre iguais, a polêmica e o debate.\n\nA pergunta: com base na concepção de Habermas sobre o discurso, a verdade é o quê?",
        "Para Jürgen Habermas, a verdade e as normas válidas surgem do diálogo racional entre pessoas em condições de igualdade, em que vence o melhor argumento. O texto diz isso: a verdade é \"um resultado\" da conversa entre iguais. Ela é uma **construção da atividade racional de comunicação entre os indivíduos, cujo resultado é um consenso**. Resposta **C**.",
        {"A": "Para Habermas, ninguém chega sozinho à verdade; ela depende do diálogo, não de cada pessoa isolada.",
         "B": "Um critério acima dos homens seria um ponto de partida; o texto diz que a verdade é resultado.",
         "D": "Ideias inatas, latentes desde o nascimento, lembram o racionalismo de Descartes, não a razão comunicativa.",
         "E": "O texto fala de \"conversação entre iguais\"; não há \"espíritos elevados\" encarregados de convencer os outros."},
        "O texto diz que a verdade é \"resultado, não ponto de partida\". Resultado de quê? Qual alternativa fala de comunicação entre as pessoas?",
        recs(18),
        [cl(FIL, CFIL, "Filosofia contemporânea", "Habermas e a razão comunicativa"),
         cl(FIL, CFIL, "Filosofia política", "Democracia deliberativa e consenso")],
        prof(18,
             "reconhecer a concepção habermasiana de verdade como consenso produzido pelo diálogo racional.",
             "o texto entrega a ideia central (\"a verdade buscada é sempre um resultado\" da \"conversação entre iguais\").",
             "A e D usam a palavra \"razão\" e podem atrair quem não percebe que, em Habermas, a razão é comunicativa, coletiva."),
        "Faça um debate em que a turma precisa chegar a um acordo sobre uma regra da sala, com a condição de que só valem argumentos. Depois discuta: o acordo é \"verdadeiro\" por quê?",
        "As consultas públicas e audiências do Congresso e dos conselhos de políticas públicas são exemplos de tentativas de decidir por meio do debate entre cidadãos.",
        recsp(18),
        fontes(18)),
    "19": mc(
        "Texto de 1912 do jurista francês Mérignhac: colonizar é relacionar-se com países novos para tirar benefício de seus recursos, aproveitá-los no interesse nacional e, ao mesmo tempo, levar às \"populações primitivas\" as vantagens da cultura das \"raças superiores\". A colonização seria um estabelecimento fundado por uma raça de civilização avançada para realizar esse duplo fim.\n\nA pergunta: que função ideológica tinha essa definição de colonização?",
        "A definição junta duas coisas: explorar os recursos da colônia em benefício da metrópole e \"levar a civilização\" aos povos colonizados. A segunda parte apresenta a dominação como um favor, apoiada na ideia racista de \"raças superiores\". Assim o discurso **dissimula a exploração por meio da ideia de civilização** (a chamada \"missão civilizadora\" do imperialismo). Resposta **A**.",
        {"B": "O texto não fala de educação formal dos colonos; e a \"cultura\" oferecida não compensava a exploração, apenas a justificava.",
         "C": "O colonizador desprezava a cultura local (\"populações primitivas\"); não buscava recuperar a ancestralidade dos povos.",
         "D": "O texto não trata do Brasil colonial nem de uma colônia que imita a metrópole; trata do imperialismo do século XX na Ásia e na África.",
         "E": "\"Elevação cultural\" é exatamente o que o discurso afirma; a pergunta pede a função ideológica, que é esconder a exploração por trás dessa promessa."},
        "O texto fala em \"tirar benefícios\" dos recursos e em \"levar vantagens\" aos povos. Qual dessas partes é a real e qual é a justificativa?",
        recs(19),
        [cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Imperialismo e a ideologia da missão civilizadora"),
         cl(SOC, CSOC, "Cultura, identidade e alteridade", "Etnocentrismo e racismo científico no discurso colonial")],
        prof(19,
             "identificar a função ideológica do discurso da \"missão civilizadora\" no imperialismo.",
             "as expressões \"raças superiores\" e \"populações primitivas\" denunciam o caráter do discurso.",
             "E repete o que o texto afirma e pode atrair quem não separa o que o discurso diz da função que ele cumpre."),
        "Leia com a turma o poema \"O fardo do homem branco\", de Rudyard Kipling (1899), e compare com o texto da questão: que palavras justificam a dominação?",
        "O debate sobre a devolução de obras e objetos levados de antigas colônias por museus europeus mostra que as consequências do imperialismo continuam em discussão.",
        recsp(19),
        fontes(19)),
    "20": mc(
        "Texto I, de Pedro de Blois (século XII): só se passa das trevas da ignorância à luz da ciência lendo as obras dos Antigos; que os cães ladrem e os porcos grunham, ele continuará seguidor dos Antigos. Texto II, de Adelardo de Bath (século XII): sua geração se recusa a aceitar o que vem dos modernos; por isso, quando tem uma ideia própria, ele a atribui a outra pessoa para ser acreditado.\n\nA pergunta: comparando os textos, o que os autores discutem?",
        "Os dois textos tratam de como se produz conhecimento. Para o primeiro, o saber vem da leitura dos autores antigos, aceitos como autoridade. O segundo critica essa dependência: uma ideia nova só é aceita se for atribuída a uma autoridade. Ambos discutem a **produção do conhecimento diante da força dos argumentos de autoridade** que a Igreja mantinha no ensino medieval. Resposta **A**.",
        {"B": "Os textos não falam de pensamento laico contra estudos religiosos; os dois autores eram homens da cultura cristã medieval.",
         "C": "O pensamento científico moderno só se forma séculos depois; os textos tratam de autoridade e novidade dentro da tradição medieval.",
         "D": "A oposição entre fé e razão não aparece; a discussão é sobre antigos e modernos, autoridade e ideias novas.",
         "E": "Nenhum dos textos propõe um saber teológico científico; o tema é de onde vem a autoridade do conhecimento."},
        "O autor do texto II diz que atribui suas ideias a outros para que acreditem nelas. O que isso revela sobre o valor dado à autoridade na época?",
        recs(20),
        [cl(HIS, CHIS, "Idade Média", "Renascimento do século XII: antigos e modernos"),
         cl(FIL, CFIL, "Filosofia medieval", "Argumento de autoridade na produção do conhecimento")],
        prof(20,
             "comparar duas posições do século XII sobre a produção do conhecimento e o peso da autoridade.",
             "o texto II explicita a crítica ao argumento de autoridade.",
             "C e D usam oposições conhecidas (ciência e religião, fé e razão) que parecem caber na Idade Média, mas não estão nos textos; os autores são pouco conhecidos."),
        "Peça que os alunos encontrem hoje exemplos de \"argumento de autoridade\" (\"um especialista disse que...\") e discutam quando ele é aceitável e quando substitui a prova.",
        "A circulação de informações falsas atribuídas a cientistas ou instituições famosas mostra que o argumento de autoridade continua sendo usado para dar credibilidade a ideias.",
        recsp(20),
        fontes(20)),
}

salvar(PROVA, F)

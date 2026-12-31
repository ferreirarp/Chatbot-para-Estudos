#!/usr/bin/env python3
"""ENEM 2009, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 41 a 50.
Q41-45: Ciências da Natureza; Q46-50: Ciências Humanas (tópicos com topico("CH", ...))."""
from base import cl, mc, salvar
from r2009reg_D1_comum import BIO, FIS, HIS, PROVA, QUI, fontes, prof, recs, recsp, registrar, topico

# Firecrawl sem créditos em 31/12/2026: endereços das páginas do Descomplica vistos no WebSearch (31/12; 6 buscas deste
# lote; Q43, Q45 e Q50 vindos da lista do lote 1 e Q44 da busca do lote 4). A letra apareceu só em resumo automático
# (Q41 "alternativa 1", Q42 e, Q46 A, Q47 A, Q48 C, Q49 A), não no texto da página aberta; por isso todas ficam com
# sem_letra=True e a resposta foi refeita por dois caminhos.
for _k, _f in (("41", "uma-vitima-de-acidente-de-carro-foi-encontrada-carbonizada-devido-uma-explosao/"),
               ("42", "o-cultivo-de-camaroes-de-agua-salgada-vem-se-desenvolvendo-muito-nos-ultimos-anos/"),
               ("43", "nas-ultimas-decadas-o-efeito-estufa-tem-se-intensificado-de-maneira/"),
               ("44", "o-alcool-hidratado-utilizado-como-combustivel-veicular-e-obtido-por-meio-da/"),
               ("45", "considere-seguinte-situacao-hipotetica-ao-preparar-o-palco-para-apresentacao-de-uma-peca-de/"),
               ("46", "o-egito-e-visitado-anualmente-por-milhoes-de-turistas-de-todos-os-quadrantes-planeta-desejosos/"),
               ("47", "o-que-se-entende-por-corte-antigo-regime-e-em-primeiro-lugar-casa-de-habitacao-dos-reis-de/"),
               ("48", "hoje-em-dia-nas-grandes-cidades-enterrar-os-mortos-e-uma-pratica-quase-intima-que-diz-respeito/"),
               ("49", "idade-media-e-um-extenso-periodo-da-historia-ocidente-cuja-memoria-e-construida-e-recons/"),
               ("50", "primeira-metade-seculo-xx-foi-marcada-por-conflitos-e-processos-que-inscreveram-como-um-dos/")):
    registrar(_k, _f, sem_letra=True)

# Ciências da Natureza
MOL = "Moléculas, células e tecidos"
HERED = "Hereditariedade e diversidade da vida"
ECO = "Ecologia e ciências ambientais"
QENER = "Transformações Químicas e Energia"
QCOT = "Energias Químicas no Cotidiano"
AGUA = "Água"
MAT = "Materiais, suas propriedades e usos"
ELE = "Fenômenos Elétricos e Magnéticos"
# Ciências Humanas
CHIS = "História: períodos e historiografia (complemento)"
PROD = "Características e transformações das estruturas produtivas"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"

SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."


def T(prefixo):
    return topico("CN", prefixo)


def TH(prefixo):
    return topico("CH", prefixo)


F = {
    "41": mc(
        "A vítima de um acidente de carro foi encontrada carbonizada depois de uma explosão; adereços de metal sugerem que ela seja filha de um certo casal. Do corpo restaram praticamente fragmentos de ossos, dos quais é possível tirar DNA. Os peritos precisam escolher entre cromossomos autossômicos, cromossomos sexuais (X e Y) e DNA mitocondrial (DNAmt). Quanto mais cópias de uma mesma molécula houver em cada célula, maior a chance de achar moléculas não destruídas pelo calor.\n\nA pergunta: considerando também o padrão de herança de cada tipo de DNA, qual é a melhor opção para a perícia?",
        "Dois critérios decidem:\n- **número de cópias:** cada célula tem centenas de mitocôndrias, e cada uma tem várias cópias do DNAmt; já cada cromossomo do núcleo existe em, no máximo, duas cópias;\n- **herança:** o DNAmt passa **da mãe para todos os filhos** (filhos e filhas), sem mistura com o do pai. Assim, o DNAmt da vítima pode ser comparado com o da suposta mãe, qualquer que seja o sexo da vítima.\n\nResposta **A**.",
        {"B": "A vítima pode ser homem (com um só X); e, mesmo numa mulher, as duas cópias do X são poucas perto das muitas cópias do DNAmt.",
         "C": "O DNAmt não é nuclear: ele fica nas mitocôndrias. E o critério do enunciado é o número de cópias por célula, e não a quantidade de material genético.",
         "D": "O cromossomo Y passa do pai só para os filhos homens, e as mulheres não o têm.",
         "E": "Os 44 autossomos são 22 pares diferentes: cada autossomo existe em apenas duas cópias. Além disso, a mulher tem dois cromossomos X, e não apenas uma cópia."},
        "Qual tipo de DNA existe em muitas cópias em cada célula? E de quem a vítima o herdou?",
        recs("41"),
        [cl(BIO, MOL, T("Aplicações de tecnologias relacionadas ao DNA"), "Identificação de pessoas pelo DNA mitocondrial"),
         cl(BIO, HERED, T("Princípios básicos"), "Herança materna do DNA mitocondrial")],
        prof("41",
             "escolher a fonte de DNA mais adequada para uma perícia, considerando o número de cópias por célula e o padrão de herança.",
             "o enunciado destaca o critério do número de cópias, que só o DNAmt atende bem.",
             "o aluno precisa saber que há muitas mitocôndrias por célula e que o DNAmt é herdado só da mãe; E confunde 44 autossomos com 44 cópias do mesmo cromossomo."),
        "Monte com a turma um quadro comparando autossomos, X, Y e DNAmt: quantas cópias há por célula, de quem vêm e quem os recebe.",
        "Na identificação das vítimas do rompimento da barragem de Brumadinho (2019), o exame de DNA comparado com amostras de parentes foi usado quando as digitais e a arcada dentária não bastavam.",
        recsp("41"),
        fontes("41")),
    "42": mc(
        "A criação de camarões de água salgada (carcinicultura) cresceu muito no Nordeste. Uma das preocupações é o despejo, sem tratamento, dos efluentes dos viveiros no mar, em estuários ou em manguezais. Esses efluentes têm matéria orgânica, amônia, nitrito, nitrato, fosfatos e partículas sólidas em suspensão.\n\nA pergunta: que perturbação ambiental se espera de uma fazenda de camarão construída perto de um manguezal?",
        "As **partículas em suspensão** deixam a água turva e **impedem a entrada da luz**. Sem luz, o **fitoplâncton** (algas microscópicas) faz menos fotossíntese. Como o fitoplâncton é a base da produção de matéria orgânica no mar (produtividade primária), toda a cadeia alimentar é prejudicada. Resposta **E**.",
        {"A": "A reciclagem do fósforo pelos microrganismos é um processo natural do ambiente; ela não é uma perturbação causada pela fazenda.",
         "B": "As condições do mar são relativamente estáveis, e por isso mudanças físico-químicas são críticas para a vida marinha; a alternativa diz o contrário.",
         "C": "Na nitrificação, a amônia vira nitrito e depois nitrato: o nitrato é o produto final, e não um produto intermediário.",
         "D": "O excesso de nutrientes pode, sim, provocar crescimento exagerado de algas (eutrofização), mas não por causa de uma \"alta diversidade de espécies vegetais\": o manguezal tem poucas espécies de plantas."},
        "Entre os componentes do efluente, qual deixa a água turva? O que acontece com as algas quando falta luz?",
        recs("42"),
        [cl(BIO, ECO, T("Problemas ambientais"), "Poluição por efluentes da carcinicultura"),
         cl(BIO, ECO, T("Fluxo de energia"), "Produtividade primária do fitoplâncton")],
        prof("42",
             "relacionar a turbidez causada pelos efluentes à queda da fotossíntese do fitoplâncton e da produtividade primária.",
             "o texto lista os componentes do efluente, entre eles as partículas em suspensão.",
             "C e D misturam informações corretas com erros pontuais (o nitrato como intermediário; a diversidade de plantas do manguezal), o que exige leitura atenta de cada parte."),
        "Peça que os alunos montem a cadeia alimentar de um manguezal e marquem em que ponto a turbidez da água a afeta primeiro.",
        "Os manguezais são áreas de preservação permanente pelo Código Florestal (Lei 12.651/2012), o que limita a instalação de viveiros nessas áreas.",
        recsp("42"),
        fontes("42")),
    "43": mc(
        "O efeito estufa é muitas vezes atribuído ao CO₂ liberado na queima de combustíveis fósseis. Um quadro dá as entalpias-padrão de combustão a 25 °C: metano (CH₄, 16 g/mol), −890 kJ/mol; butano (C₄H₁₀, 58 g/mol), −2 878 kJ/mol; octano (C₈H₁₈, 114 g/mol), −5 471 kJ/mol. Eles representam o gás natural, o GLP e a gasolina.\n\nA pergunta: considerando a quantidade de calor obtida por mol de CO₂ gerado, qual é a ordem crescente dos três combustíveis?",
        "Cada carbono do combustível vira uma molécula de CO₂ na combustão completa. Calor por mol de CO₂:\n- metano (1 C): 890 ÷ 1 = **890 kJ**;\n- butano (4 C): 2 878 ÷ 4 ≈ **720 kJ**;\n- octano (8 C): 5 471 ÷ 8 ≈ **684 kJ**.\n\nEm ordem crescente: **gasolina (684), GLP (720) e gás natural (890)**. Resposta **A**.",
        {"B": "Não corresponde aos valores por mol de CO₂: o gás natural é o que dá mais calor por mol de CO₂, e não o que dá menos.",
         "C": "Não corresponde aos valores por mol de CO₂: o GLP (720 kJ) fica entre a gasolina (684 kJ) e o gás natural (890 kJ).",
         "D": "É a ordem do calor por mol de combustível (890, 2 878 e 5 471 kJ), sem dividir pelo número de mols de CO₂ formados.",
         "E": "Não corresponde aos valores por mol de CO₂: a gasolina é a que dá menos calor por mol de CO₂."},
        "Quantos mols de CO₂ cada combustível forma por mol queimado? Divida o calor de combustão por esse número.",
        recs("43"),
        [cl(QUI, QENER, T("Entalpia"), "Entalpia de combustão por mol de CO₂"),
         cl(QUI, QCOT, T("Impactos ambientais"), "Emissão de CO₂ pelos combustíveis fósseis")],
        prof("43",
             "comparar combustíveis pelo calor liberado por mol de CO₂ emitido, usando a proporção entre átomos de carbono e moléculas de CO₂.",
             "os dados estão todos no quadro e as divisões são simples.",
             "o aluno precisa perceber que o critério é por mol de CO₂, e não por mol de combustível (D); as massas molares do quadro não entram na conta."),
        "Peça que os alunos escrevam as equações de combustão balanceadas dos três combustíveis e confiram quantos mols de CO₂ cada um forma.",
        "Na transição energética, o gás natural é apontado como combustível de transição por emitir menos CO₂ por energia gerada que o carvão e os derivados de petróleo.",
        recsp("43"),
        fontes("43")),
    "44": mc(
        "O álcool hidratado combustível é obtido pela destilação fracionada de misturas de etanol e água vindas da fermentação, até o limite de 96% de etanol em massa. Numa usina, 800 kg de uma mistura com 20% de etanol em massa foram destilados, e se obtiveram 100 kg de álcool hidratado com 96% de etanol.\n\nA pergunta: qual é a concentração de etanol em massa no resíduo da destilação?",
        "**Etanol no início:** 20% de 800 kg = **160 kg**.\n\n**Etanol no álcool hidratado:** 96% de 100 kg = **96 kg**.\n\n**Resíduo:** massa = 800 − 100 = **700 kg**; etanol = 160 − 96 = **64 kg**.\n\n**Concentração:** 64 ÷ 700 ≈ 0,0914 = **9,14%**, entre 9,0% e 9,2%. Resposta **D**.",
        {"A": "Supõe que todo o etanol saiu no álcool hidratado; mas só 96 dos 160 kg de etanol foram recolhidos.",
         "B": "Divide os 64 kg de etanol do resíduo pela massa inicial (800 kg), e não pela massa do resíduo (700 kg).",
         "C": SEM_CONTA,
         "E": "Divide os 96 kg de etanol do álcool hidratado pela massa do resíduo; o etanol do resíduo é 64 kg."},
        "Faça o balanço: quanto etanol havia no começo, quanto saiu no álcool hidratado e quanto sobrou. Qual é a massa do resíduo?",
        recs("44"),
        [cl(QUI, AGUA, T("Concentração das soluções"), "Porcentagem em massa"),
         cl(QUI, MAT, T("Misturas: tipos"), "Destilação fracionada da mistura etanol e água")],
        prof("44",
             "fazer o balanço de massa de uma destilação e calcular a porcentagem em massa do resíduo.",
             "os dados são diretos e as porcentagens são simples.",
             "o aluno precisa descontar a massa do álcool hidratado para achar a massa do resíduo; B atrai quem divide pela massa inicial."),
        "Peça que os alunos montem uma tabela de entrada e saída (massa total e massa de etanol) para a destilação e confiram que as duas colunas fecham.",
        "No Brasil, o álcool hidratado é vendido nos postos como etanol, e o álcool anidro (quase sem água) é misturado à gasolina.",
        recsp("44"),
        fontes("44")),
    "45": mc(
        "Num teatro, três atores devem ficar sob luzes de mesmo brilho, e os outros sob luzes mais fracas. Foram instaladas oito lâmpadas incandescentes iguais (L1 a L8), ligadas a uma bateria. No circuito, L1 está em série com a bateria; depois dela, o circuito se divide em dois ramos em paralelo: um com L2 e L3 em série, e outro com L4 em série com um conjunto de dois ramos em paralelo (L5 e L6 em série; L7 e L8 em série).\n\nA pergunta: quais três lâmpadas têm a mesma corrente e, portanto, o mesmo brilho?",
        "Chame de R a resistência de cada lâmpada e de I a corrente que passa por L1.\n- Ramo L5 + L6: 2R; ramo L7 + L8: 2R. Em paralelo, equivalem a **R**.\n- Ramo de L4: R (L4) + R = **2R**.\n- Ramo L2 + L3: **2R**.\n\nOs dois ramos depois de L1 têm a mesma resistência (2R), então a corrente I se divide ao meio: **I/2 em L2 e L3**, e **I/2 em L4**. Depois de L4, a corrente se divide de novo: I/4 em L5, L6, L7 e L8.\n\nL2, L3 e L4 têm a mesma corrente (I/2) e o mesmo brilho. Resposta **B**.",
        {"A": "L1 recebe a corrente total I, o dobro da de L2 e L3; ela brilha mais.",
         "C": "L2 tem corrente I/2, mas L5 e L7 têm I/4.",
         "D": "L4 tem corrente I/2, mas L5 e L6 têm I/4.",
         "E": "L4 tem corrente I/2, mas L7 e L8 têm I/4."},
        "Calcule a resistência equivalente de cada ramo, começando pelo fim do circuito (L5 a L8). Como a corrente se divide entre ramos de mesma resistência?",
        recs("45"),
        [cl(FIS, ELE, T("Circuitos elétricos simples"), "Associação de resistores em série e em paralelo"),
         cl(FIS, ELE, T("Relações entre grandezas"), "Corrente e brilho de lâmpadas")],
        prof("45",
             "analisar um circuito misto de lâmpadas iguais e identificar as que têm a mesma corrente.",
             "as lâmpadas são iguais, o que simplifica as resistências equivalentes.",
             "o aluno precisa resolver o circuito por partes, de trás para a frente, e perceber que os dois ramos depois de L1 têm a mesma resistência."),
        "Monte o circuito com pilhas e lâmpadas pequenas (ou num simulador de circuitos on-line) e peça que os alunos comparem o brilho das lâmpadas com as correntes calculadas.",
        "Nos palcos, as lâmpadas incandescentes vêm sendo trocadas por refletores de LED, que gastam menos energia e esquentam menos.",
        recsp("45"),
        fontes("45")),
    "46": mc(
        "O Egito recebe todo ano milhões de turistas que querem ver de perto \"a grandiosidade do poder esculpida em pedra há milênios\": as pirâmides de Gizé, as tumbas do Vale dos Reis e os templos ao longo do rio Nilo.\n\nA pergunta: o que hoje é atração turística era interpretado de forma muito diferente no passado. Por quê?",
        "No Egito antigo, o faraó era visto como um deus vivo e concentrava o poder político, religioso e econômico. As pirâmides e os templos eram obras enormes que exigiam o trabalho de grandes contingentes de pessoas, mobilizadas pelo Estado faraônico. Assim, esses monumentos mostravam, entre outros aspectos, o **poder do faraó de obrigar muitas pessoas a trabalhar** nessas construções. Resposta **A**.",
        {"B": "O alto Egito fica ao sul (o Nilo corre do sul para o norte); a alternativa inverte a geografia e não tem base no que se sabe sobre os canteiros de obras.",
         "C": "Os templos tinham função religiosa e política; não eram uma \"solução para problemas econômicos\" por meio do sacrifício de riquezas.",
         "D": "Apresenta o trabalho obrigatório como uma forma de \"ordenar a sociedade\" e ocupar \"desocupados\", visão que engrandece o faraó; o gabarito destaca o poder do faraó sobre a população.",
         "E": "É anacrônica: atribui aos egípcios antigos uma crítica ao luxo e à religião que não corresponde à mentalidade da época, na qual o faraó era visto como divino."},
        "O texto fala em \"grandiosidade do poder\". Que poder era preciso ter para construir obras desse tamanho?",
        recs("46"),
        [cl(HIS, CHIS, TH("Pré-história e Antiguidade"), "Egito antigo: o poder do faraó"),
         cl(HIS, PROD, TH("Diferentes formas de organização"), "Trabalho compulsório nas obras faraônicas")],
        prof("46",
             "relacionar os monumentos do Egito antigo ao poder do faraó de mobilizar grandes contingentes de trabalhadores.",
             "a expressão \"grandiosidade do poder\" no texto aponta para o poder do faraó.",
             "D também fala de trabalho obrigatório e pode atrair quem não percebe a diferença de enfoque; o aluno precisa notar a visão elogiosa de D (\"engrandeceram o próprio Egito\").",
             extra="**Atenção ao gabarito:** a alternativa A usa o verbo \"escravizar\". Pesquisas arqueológicas das últimas décadas (como as do povoado dos trabalhadores de Gizé) indicam que boa parte dos construtores das pirâmides eram trabalhadores pagos em alimentos ou camponeses convocados para o trabalho obrigatório na época das cheias, e não escravos no sentido clássico (informação de conhecimento geral). Vale discutir com a turma a diferença entre escravidão e trabalho compulsório (corveia) e como a historiografia sobre o tema mudou."),
        "Peça que os alunos comparem duas explicações sobre quem construiu as pirâmides (escravos ou trabalhadores convocados e pagos em alimentos) e discutam que evidências sustentam cada uma.",
        "A necrópole de Mênfis, com as pirâmides de Gizé, é Patrimônio Mundial da Unesco desde 1979, e o turismo é uma das principais fontes de renda do Egito.",
        recsp("46"),
        fontes("46")),
    "47": mc(
        "Texto do sociólogo Norbert Elias (*A sociedade de corte*): a Corte do Antigo Regime era, antes de tudo, a casa de habitação dos reis da França, de suas famílias e de todas as pessoas ligadas a ela; as despesas da Corte apareciam nas contas do reino como \"Casas Reais\".\n\nA pergunta: algumas casas de habitação dos reis tiveram grande importância política e viraram patrimônio artístico e cultural. Qual é um exemplo?",
        "O **palácio de Versalhes**, construído por Luís XIV no século XVII, foi a residência dos reis da França e o centro da vida da Corte. Ali o rei reunia a nobreza e exercia o poder absolutista. Hoje o palácio é museu e patrimônio histórico e artístico. Resposta **A**.",
        {"B": "O Museu Britânico, em Londres, foi criado como museu público; não foi residência de reis.",
         "C": "A catedral de Colônia é uma igreja, e não a casa de habitação de um rei.",
         "D": "A Casa Branca é a residência do presidente dos Estados Unidos, uma república; não é casa de rei.",
         "E": "A pirâmide de Quéops foi construída como túmulo de um faraó, e não como residência."},
        "O texto fala da Corte dos reis da França. Qual das alternativas foi a casa desses reis?",
        recs("47"),
        [cl(HIS, CHIS, TH("Idade Moderna"), "Absolutismo e a corte de Versalhes"),
         cl(HIS, DIV, TH("Cultura Material"), "Palácios como patrimônio histórico e artístico")],
        prof("47",
             "identificar o palácio de Versalhes como sede da Corte francesa do Antigo Regime e hoje patrimônio cultural.",
             "o texto cita os reis da França, e só uma alternativa é um palácio francês.",
             "o aluno precisa saber o que foi Versalhes; a Casa Branca (D) atrai quem lê só \"casa de habitação\" de um governante."),
        "Mostre imagens do palácio de Versalhes e peça que os alunos relacionem a arquitetura e os jardins à ideia de poder absoluto do rei.",
        "O palácio de Versalhes é Patrimônio Mundial da Unesco desde 1979 e um dos monumentos mais visitados da França.",
        recsp("47"),
        fontes("47")),
    "48": mc(
        "Hoje, nas grandes cidades, enterrar os mortos é uma prática quase íntima, que diz respeito só à família, a não ser no caso de pessoas conhecidas. Mas nem sempre foi assim: para o historiador, os sepultamentos são uma fonte importante para entender, por exemplo, a vida política das sociedades.\n\nA pergunta: o que é correto afirmar sobre as práticas sociais ligadas aos sepultamentos?",
        "No **Brasil colônia**, os mortos eram enterrados **dentro das igrejas** ou ao redor delas. O lugar do túmulo seguia a **hierarquia social**: os mais ricos e importantes ficavam mais perto do altar; os pobres, nos fundos ou no adro; e os escravizados, muitas vezes, em cemitérios à parte. O enterro mostrava a posição de cada pessoa na sociedade. Resposta **C**.",
        {"A": "Os gregos davam grande importância às cerimônias fúnebres; em Atenas, os funerais dos mortos na guerra eram eventos públicos, como o da famosa oração fúnebre de Péricles.",
         "B": "Na Idade Média, a Igreja controlava os rituais fúnebres e os enterros, feitos em terreno religioso.",
         "D": "Na Reforma, foram os protestantes que criticaram práticas católicas ligadas à morte, como a venda de indulgências; o catolicismo não condenou gastos com sepultamentos.",
         "E": "O luto não foi abandonado depois da Revolução Francesa; ele continuou sendo praticado no século XIX."},
        "Pense nas igrejas antigas do Brasil, como as de Ouro Preto ou Salvador. Quem era enterrado perto do altar?",
        recs("48"),
        [cl(HIS, CHIS, TH("Brasil Colônia"), "Sepultamento nas igrejas e hierarquia social"),
         cl(HIS, CHIS, TH("Historiografia"), "Os sepultamentos como fonte histórica")],
        prof("48",
             "reconhecer os sepultamentos nas igrejas do Brasil colônia como expressão da hierarquia social.",
             "o texto já sugere que o enterro revela a organização da sociedade.",
             "as alternativas tratam de períodos diferentes (Grécia, Idade Média, Reforma, Revolução Francesa), e o aluno precisa ter noções sobre cada um para descartá-las."),
        "Peça que os alunos pesquisem a história do cemitério mais antigo da cidade e discutam quando e por que os enterros deixaram de ser feitos dentro das igrejas.",
        "Vários cemitérios antigos, como o da Consolação, em São Paulo, oferecem visitas guiadas pela arte e pela história dos túmulos.",
        recsp("48"),
        fontes("48")),
    "49": mc(
        "A Idade Média é um longo período da história do Ocidente cuja memória é construída e reconstruída de acordo com as circunstâncias das épocas seguintes. Desde o Renascimento, ela recebe interpretações que dizem mais sobre o contexto em que foram produzidas do que sobre a própria Idade Média.\n\nA pergunta: qual é um exemplo disso?",
        "**Hitler** chamou o seu regime de **III Reich** (Terceiro Império), apresentando-o como herdeiro do **Sacro Império Romano-Germânico** medieval (o primeiro Reich) e do Império Alemão de 1871 (o segundo). A Idade Média foi usada para legitimar o nazismo e o seu projeto de expansão: a interpretação dizia mais sobre a Alemanha dos anos 1930 do que sobre o período medieval. Resposta **A**.",
        {"B": "O Concílio Vaticano II (1962-1965) modernizou a Igreja (por exemplo, com a missa nas línguas de cada país), em vez de fazer voltar valores medievais.",
         "C": "A luta contra o apartheid se inspirou em ideias de direitos civis e igualdade do século XX, e não numa leitura da Idade Média.",
         "D": "Napoleão chegou a usar Carlos Magno como símbolo, mas o seu poder se apoiava nas vitórias militares e nos plebiscitos, e não se justificava pelos poderes de Carlos Magno.",
         "E": "O cinema de Hollywood mais exaltou do que prejudicou a imagem heroica da cavalaria medieval."},
        "Procure a alternativa em que alguém de uma época posterior usa a Idade Média a favor dos seus próprios interesses políticos.",
        recs("49"),
        [cl(HIS, CHIS, TH("Historiografia"), "Usos políticos da memória da Idade Média"),
         cl(HIS, ORG, TH("Os sistemas totalitários"), "Nazismo e o mito do III Reich")],
        prof("49",
             "reconhecer um uso político da memória da Idade Média em época posterior.",
             "a expressão \"III Reich\" deixa clara a ligação com impérios anteriores.",
             "D também cita uma figura medieval usada por um governante posterior, e o aluno precisa saber que o poder de Napoleão não se apoiava nessa referência; E exige saber que o cinema exaltou a cavalaria."),
        "Peça que os alunos levantem filmes, séries e jogos ambientados na Idade Média e discutam o que eles mostram da época em que foram feitos.",
        "Séries e jogos de fantasia inspirados na Idade Média continuam populares e recriam o período de acordo com os interesses do público atual.",
        recsp("49"),
        fontes("49")),
    "50": mc(
        "A primeira metade do século XX foi marcada por conflitos e processos que a tornaram um dos períodos mais violentos da história humana.\n\nA pergunta: quais estão entre os principais fatores que deram origem aos conflitos desse período?",
        "Os grandes conflitos da primeira metade do século XX (as duas guerras mundiais) tiveram entre as suas causas:\n- a disputa entre as potências pelas colônias (a **crise do colonialismo** e do imperialismo);\n- o **nacionalismo** exaltado;\n- a ascensão de regimes **totalitários** (fascismo e nazismo) depois da Primeira Guerra.\n\nResposta **A**.",
        {"B": "A corrida nuclear começou depois de 1945, na Guerra Fria, ou seja, na segunda metade do século.",
         "C": "A Revolução Cubana foi em 1959, na segunda metade do século.",
         "D": "O terceiro-mundismo e o expansionismo soviético são da Guerra Fria, depois de 1945.",
         "E": "A unificação da Alemanha foi em 1871, no século XIX; a alternativa mistura fatores de épocas diferentes."},
        "Confira as datas: quais fatores de cada alternativa aconteceram antes de 1945?",
        recs("50"),
        [cl(HIS, ORG, TH("Geopolítica e conflitos"), "Causas das guerras mundiais"),
         cl(HIS, ORG, TH("Os sistemas totalitários"), "Nacionalismo e totalitarismo")],
        prof("50",
             "identificar fatores de origem dos conflitos da primeira metade do século XX.",
             "a maioria das alternativas erradas inclui fatos da segunda metade do século, que se descartam pela data.",
             "E mistura fatores certos (imperialismo, Revolução Bolchevique) com um fato do século XIX, o que exige atenção à cronologia."),
        "Peça que os alunos montem uma linha do tempo de 1870 a 1960 e posicionem nela todos os fatos citados nas alternativas.",
        "Entre 2014 e 2018 foi lembrado o centenário da Primeira Guerra Mundial, com cerimônias em vários países da Europa.",
        recsp("50"),
        fontes("50")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

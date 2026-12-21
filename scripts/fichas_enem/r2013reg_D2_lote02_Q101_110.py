#!/usr/bin/env python3
"""ENEM 2013, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 101 a 110 (Linguagens)."""
from base import cl, mc, salvar
from r2013reg_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas nesta sessão (firecrawl, 21/12/2026): em todas a letra publicada aparece
# e coincide com o gabarito oficial do banco. Endereços copiados de docs/status/listas/descomplica_2013_D2.txt.
registrar("101", "manta-que-costura-causos-e-historias-no-seio-de-uma-familia-serve-de-metafora/")
registrar("102", "o-hipertexto-permite-ou-de-certo-modo-em-alguns-casos-ate-mesmo-exige-participacao/")
registrar("103", "o-cartaz-aborda-questao-aquecimento-global-relacao-entre-os-recursos-verbais/")
registrar("104", "lusofonia-escrevo-um-poema-sobre-rapariga-que-esta-sentada-no-cafe/")
registrar("105", "art-2o-considera-se-crianca-para-os-efeitos-desta-lei-pessoa-ate-doze-anos-de-idade-incompletos/")
registrar("106", "o-sociologo-espanhol-manuel-castells-sustenta-que-comunicacao-de-valores-e-mobilizacao/")
registrar("107", "um-leitor-interessado-nas-decisoes-governamentais-escreve-uma-carta-para-o-jornal/")
registrar("108", "adolescentes-mais-altos-gordos-e-preguicosos-oferta-de-produtos-industrializados-e-falta-de/")
registrar("109", "o-artista-grafico-polones-pawla-kuczynskiego-nasceu-em-1976-e-recebeu-diversos-premios/")
registrar("110", "o-cartum-faz-uma-critica-social-figura-destacada-esta-em-oposicao-outras-e-representa/")

EF = "Educação Física"
ARTES = "Artes"
TXT = "Estudo do texto"
ORG = "modos de organização da composição textual"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
LIT = "Estudo do texto literário"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
FSOC = "a função social das novas tecnologias"
COR = "Estudo das práticas corporais"
PRT = "Produção e recepção de textos artísticos"

F = {
    "101": mc(
        "Texto de A. Lasevicius (revista Língua Portuguesa, 2012), com o subtítulo \"Manta que costura causos e histórias no seio de uma família serve de metáfora da memória em obra escrita por autora portuguesa\". Uma manta feita de centenas de retalhos de roupas velhas aquecia os pés das crianças e a memória da avó: a cada quadrado apontado pelos netos, ela contava uma história (o vestido com um bolso onde morava um gnomo, o calção rasgado no dia em que o menino quebrou o braço, o avental que carregou uma carta). Quando a avó morreu, as tias disputaram a manta mais do que quadros, joias e palácios; a manta passou a ficar um mês na casa de cada uma, e os retalhos gastos eram trocados por outros, com \"novas e antigas histórias\" incorporadas \"à manta mais valiosa do mundo\".\n\nA pergunta: a valorização da manta, expressa nesse trecho final, evidencia-se por quê?",
        "Cada retalho da manta corresponde a uma história da família, contada pela avó aos netos. Por isso, quando o texto diz que \"novas e antigas histórias foram sendo incorporadas\", ele mostra que o valor da manta vem dessa **correlação entre os retalhos e as histórias de tradição oral** que eles guardam. Resposta **E**.",
        {"A": "O texto compara a manta a quadros, joias e palácios, mas essa oposição só diz que ela vale mais; o motivo do valor são as histórias ligadas aos retalhos.",
         "B": "O texto não descreve cor nem tamanho dos retalhos.",
         "C": "A disputa entre as tias é consequência do valor da manta, não aquilo que o explica.",
         "D": "Não há duas mantas no texto; a única manta aquecia os pés das crianças e a memória da avó."},
        "O que a avó fazia a cada quadrado que os netos apontavam? O que, então, cada retalho representa?",
        recs("101"),
        [cl(POR, TXT, ORG, "Metáfora da memória e progressão do texto"),
         cl(POR, LIT, REPR, "Objeto como símbolo da memória familiar")],
        prof("101",
             "reconhecer a relação entre um objeto (a manta) e a memória oral de uma família, construída ao longo do texto.",
             "o subtítulo já anuncia a manta como \"metáfora da memória\", e o texto dá vários exemplos de retalho ligado a história.",
             "as alternativas A e C usam informações verdadeiras do texto (a comparação com joias e a disputa), o que exige separar o fato citado do motivo do valor.",
             "A H22 pede relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos: o aluno liga o tema (memória familiar) ao recurso da metáfora da manta de retalhos."),
        "Peça que cada aluno escolha um objeto de casa ligado a uma história da família e escreva um parágrafo contando essa história, como a avó fazia com os retalhos.",
        "Registrar histórias contadas por pessoas mais velhas é um método de pesquisa conhecido como história oral, usado por historiadores e museus.",
        recsp("101"),
        fontes("101")),
    "102": mc(
        "Texto de A. C. Ramal (Educação na cibercultura, 2002). Diz que o hipertexto permite, e às vezes exige, a participação de vários autores, redefine os papéis de autor e leitor e leva à revisão dos modelos tradicionais de leitura e de escrita. Embora haja quem o ligue só aos textos eletrônicos, ele \"não deve ser limitado a isso\", pois é uma forma de organização que pode existir no papel e nos ambientes digitais. O texto virtual permite, porém, coisas quase inviáveis no papel: a conexão imediata, a comparação de trechos na mesma tela, o \"mergulho\" em aprofundamentos, como se o texto tivesse camadas.\n\nA pergunta: considerando a linguagem de cada sistema de comunicação (rádio, jornal, TV, internet), segundo o texto, a hipertextualidade configura-se como o quê?",
        "O texto diz que o hipertexto redefine os papéis de autor e leitor e leva à revisão dos modelos tradicionais de leitura e de escrita, e que ele é uma **forma de organização** que vale para o papel e para o meio digital. Logo, é um **novo modo de leitura e de organização da escrita**. Resposta **C**.",
        {"A": "O texto afirma justamente que o hipertexto não deve ser limitado aos textos eletrônicos.",
         "B": "A conexão imediata é uma vantagem do meio digital, mas o hipertexto não se reduz a ele.",
         "D": "O texto fala em redefinição dos papéis de autor e leitor, não em manter o papel do leitor.",
         "E": "O texto fala em \"mergulho\" em camadas e aprofundamentos, o contrário de uma leitura só da superfície."},
        "Releia a frase \"ele não deve ser limitado a isso, já que consiste numa forma organizacional\". O hipertexto é uma tecnologia ou um jeito de organizar o texto?",
        recs("102"),
        [cl(POR, DIG, FSOC, "Hipertexto e novos modos de leitura"),
         cl(POR, TXT, ORG, "Hipertexto como forma de organização textual")],
        prof("102",
             "compreender o conceito de hipertexto como forma de organização da leitura e da escrita, e não só como recurso eletrônico.",
             "a alternativa correta retoma de perto a ideia de \"revisão dos modelos tradicionais de leitura e de escrita\".",
             "o senso comum associa hipertexto apenas à internet, o que atrai o aluno para A e B; o texto nega isso de forma explícita.",
             "A H29 pede identificar, pela análise de suas linguagens, as tecnologias da comunicação e informação: o aluno reconhece no hipertexto um modo de organizar a linguagem que atravessa diferentes meios."),
        "Mostre exemplos de hipertexto no papel (notas de rodapé, remissões de dicionário, \"ver também\" de enciclopédia) e compare com links de uma página da internet.",
        "A leitura em telas, com links e várias abas abertas, faz parte da rotina de estudo de muitos estudantes.",
        recsp("102"),
        fontes("102")),
    "103": mc(
        "Cartaz (blog, 2012) sobre o aquecimento global. A imagem mostra uma gota d'água pingando de um pingente de gelo que derrete; dentro da gota aparece o planeta Terra. O texto diz: \"Eu derreto. Tu derretes. Você derrete... você tem certeza que quer conjugar este verbo?\"\n\nA pergunta: o que revela a relação entre os recursos verbais e não verbais nessa propaganda?",
        "A imagem mostra o planeta derretendo como gelo, e o texto conjuga o verbo \"derreter\" até chegar em \"você\", perguntando se o leitor \"quer conjugar este verbo\". A pergunta põe a decisão nas mãos do leitor: o derretimento depende das escolhas humanas. Assim, **a agressão ao planeta depende da posição assumida pelo homem** diante dos problemas ambientais. Resposta **E**.",
        {"A": "O cartaz faz uma pergunta ao leitor; não propõe nenhuma solução, radical ou não.",
         "B": "Não há nada no cartaz sobre dessalinização da água do mar.",
         "C": "O cartaz não atribui o degelo a causas naturais; ao contrário, sugere a responsabilidade humana.",
         "D": "O cartaz não fala da quantidade de água potável; a gota representa o planeta derretendo."},
        "A quem é dirigida a pergunta do cartaz? O que significa, para essa pessoa, \"conjugar este verbo\"?",
        recs("103"),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Imagem e texto em cartaz de campanha"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Interpelação do leitor para mudar comportamento")],
        prof("103",
             "relacionar texto e imagem num cartaz de conscientização ambiental.",
             "a imagem do planeta dentro de uma gota é direta, e a pergunta final se dirige ao leitor (\"você\").",
             "é preciso perceber o duplo sentido de \"conjugar o verbo\" (flexionar o verbo e assumir a ação), e as alternativas B, C e D trazem temas ligados ao gelo e à água que não estão no cartaz.",
             "A H21 pede reconhecer, em textos de diferentes gêneros, recursos verbais e não verbais usados para criar e mudar comportamentos e hábitos: o cartaz une a imagem do planeta derretendo à conjugação do verbo para levar o leitor a mudar de atitude."),
        "Peça que os alunos criem um cartaz com a mesma estratégia, conjugando outro verbo (\"poluir\", \"desmatar\") e terminando com uma pergunta ao leitor.",
        "O Acordo de Paris tem como meta manter o aquecimento global bem abaixo de 2 °C, com esforços para limitá-lo a 1,5 °C, em relação aos níveis pré-industriais.",
        recsp("103"),
        fontes("103")),
    "104": mc(
        "Poema \"Lusofonia\", de Nuno Júdice (Matéria do Poema, 2008). Começa com a definição de dicionário: \"rapariga: s.f., fem. de rapaz: mulher nova; moça; menina; (Brasil), meretriz.\" O eu lírico quer escrever um poema sobre a rapariga sentada num café de Lisboa, mas diz que não pode, porque no Brasil a palavra não quer dizer o que diz em Portugal. Pensa em trocar por \"a mulher nova do café\", \"a jovem do café\", \"a menina do café\", e, pensando na África, por \"a moça do café\". Por fim, decide mudar de café e escrever sobre um café onde só servem ao balcão, sem mesas.\n\nA pergunta: o texto destaca as funções metalinguística e poética. O caráter metalinguístico justifica-se por quê?",
        "Metalinguagem é usar a linguagem para falar da própria linguagem. O poema fala do próprio ato de escrever o poema: o eu lírico discute que palavra usar, por que não pode usar \"rapariga\" e como resolver o problema. É a **tematização do fazer artístico, pela discussão do ato de construção da própria obra**. Resposta **D**.",
        {"A": "O problema do eu lírico não é inovar na arte, mas escolher uma palavra que seja entendida do mesmo jeito em todos os países de língua portuguesa.",
         "B": "O poema não defende nenhum movimento artístico.",
         "C": "O café é um tema do dia a dia, mas falar do cotidiano não torna um texto metalinguístico.",
         "E": "O poema não trata do estranhamento do público como meio de reconhecimento da obra."},
        "Sobre o que o eu lírico fala o tempo todo: sobre a moça do café ou sobre como escrever o poema sobre ela?",
        recs("104"),
        [cl(POR, FUN, "Funções da linguagem", "Função metalinguística no poema"),
         cl(POR, LIT, REPR, "Poema sobre o próprio fazer poético")],
        prof("104",
             "reconhecer a função metalinguística num poema que discute a própria escrita.",
             "o eu lírico diz claramente \"escrevo um poema\" e \"não posso escrever este poema\", explicitando o tema do fazer poético.",
             "o aluno pode se prender ao tema da variação de sentido entre países (lusofonia) e não perceber que a pergunta é sobre a metalinguagem.",
             "A H19 pede analisar a função da linguagem predominante nos textos em situações específicas de interlocução: o aluno identifica a metalinguagem no fato de o poema tratar da escolha das próprias palavras."),
        "Peça que os alunos pesquisem palavras que têm sentidos diferentes no Brasil e em Portugal e expliquem, com esses exemplos, por que o poeta desiste da palavra \"rapariga\".",
        "O Acordo Ortográfico da Língua Portuguesa passou a ser obrigatório no Brasil em 2016; ele unifica a grafia das palavras, mas não os sentidos, que continuam variando entre os países.",
        recsp("104"),
        fontes("104")),
    "105": mc(
        "Fragmento do Estatuto da Criança e do Adolescente (Lei nº 8.069/1990). O art. 2º define criança (até doze anos incompletos) e adolescente (entre doze e dezoito anos). O art. 3º diz que ambos gozam de todos os direitos fundamentais da pessoa humana, com proteção integral, para seu desenvolvimento físico, mental, moral, espiritual e social. O art. 4º diz que é dever da família, da comunidade, da sociedade e do poder público assegurar, com absoluta prioridade, os direitos à vida, à saúde, à alimentação, à educação e outros.\n\nA pergunta: para cumprir sua função social, o Estatuto tem características próprias do gênero quanto ao uso da língua e à composição. Qual delas se destaca?",
        "Uma lei precisa ser entendida e aplicada do mesmo jeito por todos. Por isso usa **palavras e construções que evitam ambiguidade** (duplo sentido): define com precisão quem é criança e quem é adolescente pela idade, lista os direitos um a um e diz exatamente de quem é o dever. Resposta **B**.",
        {"A": "Os artigos não repetem palavras para simplificar a leitura; as repetições (\"criança e adolescente\") servem à precisão.",
         "C": "A linguagem da lei é formal, não informal.",
         "D": "A ordem direta não é a marca do texto: há construções como \"assegurando-se-lhes\" e o art. 4º começa pelo predicado (\"É dever da família...\").",
         "E": "A lei não dá exemplos; ela define e enumera."},
        "Por que o art. 2º define criança e adolescente pela idade exata? O que aconteceria se a lei usasse palavras vagas?",
        recs("105"),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Texto legal e precisão"),
         cl(POR, ALP, CONTEXTO, "Seleção lexical e grau de formalidade no texto jurídico")],
        prof("105",
             "relacionar a função social do texto de lei às suas escolhas de linguagem.",
             "a definição de criança e adolescente por faixa de idade mostra na prática a busca de precisão.",
             "as alternativas A, D e E descrevem recursos que ajudam a leitura em geral e parecem plausíveis; o aluno precisa pensar no que é próprio do gênero lei.",
             "A H27 pede reconhecer os usos da norma padrão da língua portuguesa nas diferentes situações de comunicação: na lei, a norma padrão é usada com vocabulário preciso para evitar duplo sentido."),
        "Dê aos alunos uma regra vaga (\"os alunos maiores podem sair mais cedo\") e peça que a reescrevam como um artigo de lei, sem ambiguidade.",
        "O Estatuto da Criança e do Adolescente, de 1990, é a lei que reúne os direitos de crianças e adolescentes no Brasil.",
        recsp("105"),
        fontes("105")),
    "106": mc(
        "O sociólogo Manuel Castells afirma que a comunicação de valores e a mobilização em torno do sentido são fundamentais: os movimentos culturais se constroem em torno de sistemas de comunicação, essencialmente a internet e os meios de comunicação, porque essa é a principal via para chegar a quem pode partilhar seus valores e, a partir daí, atuar na consciência da sociedade. Em 2011, após forte mobilização popular pelas redes sociais, caiu o governo de Hosni Mubarak, no Egito.\n\nA pergunta: esse evento ratifica (confirma) qual argumento?",
        "Castells diz que os movimentos usam os sistemas de comunicação para chegar às pessoas que podem partilhar seus valores. A queda de Mubarak, após mobilização pelas redes sociais, confirma que **os sistemas de comunicação são mecanismos importantes de adesão e compartilhamento de valores sociais**. Resposta **E**.",
        {"A": "Para Castells, os valores vêm dos movimentos; a internet é o meio de comunicá-los, não a fonte deles.",
         "B": "O texto fala em atuar na consciência da sociedade, não em dizer que ela nasceu com a internet.",
         "C": "A internet foi meio da mobilização, mas a revolução tecnológica não tem como objetivo derrubar governos.",
         "D": "O exemplo mostra o contrário: a tecnologia serviu à mobilização contra o governo."},
        "Segundo Castells, para que os movimentos culturais usam a internet? O que aconteceu no Egito confirma isso?",
        recs("106"),
        [cl(POR, DIG, FSOC, "Redes sociais e mobilização"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Fato que confirma um argumento")],
        prof("106",
             "relacionar uma tese sobre comunicação e movimentos sociais a um fato histórico que a confirma.",
             "a alternativa E retoma quase as mesmas palavras do texto (\"comunicação de valores\", \"partilhar os seus valores\").",
             "as alternativas A, B e C exageram o papel da internet, e quem não lê com atenção pode achar que ela cria valores ou consciência.",
             "A H28 pede reconhecer a função e o impacto social das diferentes tecnologias da comunicação e informação: o caso do Egito mostra o impacto das redes sociais na mobilização de pessoas em torno de valores comuns."),
        "Peça que os alunos pesquisem outro movimento social que se organizou pelas redes e identifiquem que valores ele buscava compartilhar.",
        "Redes sociais são usadas para organizar campanhas, protestos e mobilizações em vários países.",
        recsp("106"),
        fontes("106")),
    "107": mc(
        "Edital da Secretaria de Cultura (resumo publicado na Folha de S.Paulo, 2011): a Resolução nº 08/2011 determina o TOMBAMENTO dos imóveis da Rua Augusta, nº 349 e 353, esquina com a Rua Marquês de Paranaguá, nº 315, 327 e 329, no bairro da Consolação, em São Paulo.\n\nA pergunta: um leitor escreve ao jornal concordando com a resolução. Que frase é adequada para expressar essa concordância?",
        "Tombar um imóvel é protegê-lo por lei como patrimônio histórico ou cultural, para que seja preservado. Quem concorda com o tombamento, portanto, defende a preservação: \"Congratulações! **O patrimônio histórico da cidade merece todo empenho para ser preservado**.\" Resposta **E**.",
        {"A": "Derrubar os prédios é o oposto de tombá-los.",
         "B": "Dizer que os edifícios descaracterizam a rua é argumento contra sua preservação, não a favor.",
         "C": "O tombamento protege um bem de valor histórico e cultural para a cidade; a frase fala em mostrar força e em tradições dos moradores, o que não é o motivo do ato.",
         "D": "O tombamento não tem relação com moradias populares."},
        "O que significa \"tombar\" um imóvel? Quem concorda com isso quer que o prédio seja derrubado ou preservado?",
        recs("107"),
        [cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "Carta do leitor e tomada de posição"),
         cl(POR, TXT, LEIT, "Edital e documento público")],
        prof("107",
             "compreender um edital público e produzir uma posição coerente com seu conteúdo.",
             "todas as alternativas começam com uma expressão de concordância, e só é preciso conferir o argumento que vem depois.",
             "o aluno precisa conhecer o sentido de \"tombamento\"; quem associa a palavra a \"cair\" escolhe A.",
             "A H2 pede recorrer aos conhecimentos sobre as linguagens dos sistemas de comunicação e informação para resolver problemas sociais: entender o edital permite ao leitor participar do debate público com um argumento adequado."),
        "Mostre aos alunos um bem tombado da sua cidade e peça que escrevam uma carta de leitor curta a favor ou contra a preservação dele.",
        "O tombamento pode ser feito pelo governo federal, por meio do Iphan, e também por órgãos estaduais e municipais.",
        recsp("107"),
        fontes("107")),
    "108": mc(
        "Reportagem \"Adolescentes: mais altos, gordos e preguiçosos\" (Revista Saúde, 2012). A oferta de produtos industrializados e a falta de tempo ajudam a explicar o aumento de peso dos jovens; pesquisas mostram que no Brasil se exagera no sal e no açúcar e se toma pouco leite e come menos frutas e feijão. Outro problema é a preguiça: \"Cem por cento das meninas que participam do Programa não praticavam nenhum esporte\". Os obesos têm sobrevida menor, e doenças antes esperadas na velhice já aparecem: \"Os adolescentes já estão sofrendo com hipertensão e diabete\".\n\nA pergunta: sobre a relação entre os hábitos dos adolescentes e sua saúde, o que as informações do texto indicam?",
        "O texto junta dois hábitos: a **alimentação desequilibrada** (muito sal e açúcar, pouco leite, frutas e feijão) e a **falta de atividade física** (meninas que não praticavam esporte). E diz que doenças crônicas, como hipertensão e diabetes, já aparecem entre os adolescentes. Resposta **A**.",
        {"B": "O texto não fala em menos carboidratos e mais proteínas.",
         "C": "O texto diz o contrário: há excesso de sal e açúcar, não falta.",
         "D": "O texto não compara com adultos nem fala de fatores hereditários.",
         "E": "Atividade física não causa aumento constante da pressão arterial; o texto liga a falta dela às doenças."},
        "Quais são os dois hábitos que o texto critica? E que doenças ele diz que já aparecem nos adolescentes?",
        recs("108"),
        [cl(EF, COR, "exercício físico e saúde", "Sedentarismo, alimentação e doenças crônicas"),
         cl(EF, COR, "condicionamentos e esforços físicos", "Hábitos corporais na adolescência")],
        prof("108",
             "relacionar hábitos de alimentação e de atividade física ao surgimento de doenças crônicas na adolescência.",
             "o texto cita os dois hábitos e as doenças de forma explícita.",
             "as alternativas B, C e E usam termos de nutrição e de fisiologia que parecem técnicos e corretos, mas contradizem o texto.",
             "A H10 pede reconhecer a necessidade de transformação de hábitos corporais em função das necessidades cinestésicas: o texto mostra que o sedentarismo e a má alimentação precisam mudar para evitar doenças."),
        "Peça que os alunos registrem por uma semana o tempo de atividade física e o que comem, e comparem com o que o texto descreve.",
        "A Pesquisa Nacional de Saúde do Escolar (PeNSE), do IBGE, investiga hábitos de alimentação e de atividade física de estudantes brasileiros.",
        recsp("108"),
        fontes("108")),
    "109": mc(
        "Ilustração do artista gráfico polonês Pawla Kuczynskiego (2008), nascido em 1976 e premiado por suas ilustrações. Um menino magro, descalço e com roupa gasta, curvado pelo esforço, puxa com uma corda um vagão de trem de verdade, pesado. Ao lado, outro menino, de boné e tênis, segura a cordinha de um trenzinho de brinquedo e olha para o primeiro.\n\nA pergunta: nessa obra, ao abordar o trabalho infantil, Kuczynskiego usa sua arte para quê?",
        "A ilustração põe lado a lado duas crianças com a mesma ação (puxar um trem): uma brinca, a outra trabalha. O contraste não explica causas nem propõe soluções; ele leva quem olha a **refletir sobre a realidade do trabalho infantil**. Resposta **C**.",
        {"A": "A imagem mostra a diferença entre as duas crianças, mas não a origem dessa diferença.",
         "B": "A obra provoca reflexão, mas não estabelece nenhuma ação a ser tomada pela sociedade.",
         "D": "Não há nenhuma proposta de solução na imagem.",
         "E": "A imagem mostra uma única cena, sem indicar países nem formas de enfrentar o problema."},
        "O que os dois meninos fazem de parecido? E o que muda entre eles? O que o artista quer que o observador faça diante desse contraste?",
        recs("109"),
        [cl(ARTES, PRT, "Artes Visuais", "Ilustração e crítica social"),
         cl(ARTES, PRT, "Conteúdos estruturantes das linguagens artísticas", "Contraste como recurso visual")],
        prof("109",
             "reconhecer a função crítica e reflexiva de uma ilustração sobre trabalho infantil.",
             "o contraste entre as duas crianças é evidente e não exige texto verbal.",
             "as alternativas B e D atribuem à arte um papel de ação ou solução, o que pode parecer nobre e atrair o aluno.",
             "A H12 pede reconhecer diferentes funções da arte e do trabalho dos artistas em seus meios culturais: aqui a função da obra é provocar reflexão sobre um problema social."),
        "Peça que os alunos descrevam a imagem sem interpretá-la e, depois, digam que sentimento ela provoca; compare as respostas para discutir como o contraste funciona.",
        "O dia 12 de junho é o Dia Mundial contra o Trabalho Infantil, data criada pela Organização Internacional do Trabalho (OIT).",
        recsp("109"),
        fontes("109")),
    "110": mc(
        "Cartum de Caulos. Várias figuras brancas, iguais, andam na mesma direção, cada uma com uma chave de dar corda nas costas, como brinquedos de corda. No canto, uma única figura preta, sem a chave nas costas, anda na direção contrária.\n\nA pergunta: o cartum faz uma crítica social. A figura destacada está em oposição às outras e representa o quê?",
        "As figuras brancas são todas iguais, vão para o mesmo lado e só andam porque alguém lhes deu corda: representam pessoas controladas, que pensam e agem em massa. A figura preta não tem corda e segue outro caminho: representa a **reação ao controle do pensamento coletivo**. Resposta **E**.",
        {"A": "A figura destacada não aparece oprimida; ela é a única livre da corda.",
         "B": "A chave de corda é símbolo de controle, não de recursos tecnológicos.",
         "C": "Não há fala nem cena de censura; o tema é agir por conta própria ou seguir a massa.",
         "D": "Nada no cartum fala de trabalho ou qualificação profissional."},
        "O que a chave nas costas faz com um brinquedo? O que muda na figura que não tem essa chave?",
        recs("110"),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Cartum e crítica social"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Contraste visual como argumento")],
        prof("110",
             "interpretar a crítica social de um cartum sem texto verbal.",
             "o contraste de cor e de direção destaca a figura diferente.",
             "o aluno precisa reconhecer a chave de corda como símbolo de controle; quem não a identifica pode escolher A ou C.",
             "A H4 pede reconhecer posições críticas aos usos sociais que são feitos das linguagens e dos sistemas de comunicação e informação: o cartum critica a massificação do pensamento e valoriza quem age de forma independente."),
        "Peça que os alunos criem legendas para o cartum e discutam em que situações do dia a dia as pessoas \"andam com corda\".",
        "O debate sobre bolhas de informação nas redes sociais retoma a preocupação com a massificação das opiniões.",
        recsp("110"),
        fontes("110")),
}

salvar(PROVA, F)

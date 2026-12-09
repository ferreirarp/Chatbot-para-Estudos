#!/usr/bin/env python3
"""ENEM 2017, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 66 a 75 (Ciências Humanas).

Todas as questões deste lote têm resolução publicada do Descomplica (endereços vistos em busca, em
r2017rea_D1_comum.py). As que antes não tinham link mantêm a conferência por dois caminhos (regra 8)
registrada na análise do professor.
"""
from base import cl, mc, rec, recp, salvar
from r2017rea_D1_comum import (DIV, EST, FIL, FILC, GEO, GEOC, HIS, HISC, NAT, ORG, PROVA, REP, SOC, SOCC, dc, inep)

IND = "dc17r_indice"
R8D = ("\n\n**Resolução publicada localizada** (Descomplica, nos recursos); conferência por dois caminhos (regra 8): ")
d66, v66 = dc("66", "John Stuart Mill e a tirania da maioria")
d67, v67 = dc("67", "Aristóteles e os hábitos que captam a verdade")
d68, v68 = dc("68", "o cacique xavante Aniceto e o batismo")
d69, v69 = dc("69", "Epicteto e o estoicismo")
d70, v70 = dc("70", "Hobsbawm e a Grande Depressão")
d71, v71 = dc("71", "pacificação das favelas cariocas")
d72, v72 = dc("72", "o movimento abolicionista")
d73, v73 = dc("73", "intemperismo e erosão")
d74, v74 = dc("74", "crises Brasil-Argentina no Mercosul")
d75, v75 = dc("75", "projeções cartográficas")

F = {
    "66": mc(
        "Texto de **John Stuart Mill** (*Sobre a liberdade*, 1859): \"O povo que exerce o poder não é sempre o mesmo povo sobre quem o poder é exercido, e o falado *self-government* [autogoverno] não é o governo de cada qual por si mesmo, mas o de cada qual por todo o resto. Ademais, **a vontade do povo significa praticamente a vontade da mais numerosa e ativa parte do povo — a maioria**, ou aqueles que logram êxito em se fazerem aceitar como a maioria.\"\n\nA pergunta: quanto à participação popular no governo, onde está a origem da preocupação de Mill?",
        "Mill escreve quando governos eleitos e parlamentos se firmavam na Europa e nos EUA. Ele alerta que, nesse sistema, \"o povo\" que governa é na prática a **maioria** (ou quem se passa por ela), que pode oprimir as minorias: a chamada **tirania da maioria**. A preocupação nasce da **consolidação da democracia representativa**. Resposta **E**.",
        {"A": "Em 1859 o sufrágio universal ainda não existia na Inglaterra (o voto era censitário); Mill discute o governo da maioria, não a extensão do voto.",
         "B": "O parlamentarismo inglês já existia havia muito tempo; o texto não discute a forma de governo, mas o poder da maioria.",
         "C": "O voto feminino só viria no século XX (embora Mill o defendesse); não é o tema do trecho.",
         "D": "O texto não fala de monarquias hereditárias, e sim do \"povo que exerce o poder\"."},
        "De quem é a \"vontade do povo\", segundo Mill? Em que tipo de regime esse problema aparece?",
        [rec(d66, "correta", "Descomplica")],
        [cl(FIL, FILC, "Filosofia política", "Mill e a tirania da maioria"),
         cl(FIL, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Liberalismo e democracia representativa")],
        "**Objetivo:** contextualizar a crítica liberal ao poder da maioria.\n\n**O que facilita:** o texto descreve o governo da maioria.\n\n**O que dificulta:** A (sufrágio universal) parece ligada à \"vontade do povo\", mas é anacrônica para 1859.\n\n" + inep("H24") + R8D + "(1) pelo conteúdo: o problema descrito (o povo que governa não é o mesmo governado; a maioria impõe sua vontade) só surge onde o poder vem de eleições, isto é, na democracia representativa; (2) pela cronologia: em 1859 não havia sufrágio universal (A) nem voto feminino (C), o parlamentarismo (B) já era antigo e o texto não trata de monarquias (D). Os dois caminhos dão E.",
        "Proponha um debate: uma decisão da maioria pode ser injusta? Use exemplos de direitos de minorias.",
        "A discussão sobre o papel das cortes constitucionais em proteger minorias contra maiorias eleitorais segue presente em vários países.",
        recp(d66, IND),
        (v66,)),
    "67": mc(
        "Texto de **Aristóteles** (*Segundos analíticos*): dos hábitos racionais que captam a verdade, alguns admitem o falso (**opinião e cálculo**), outros são sempre verdadeiros (**conhecimento científico e intuição**). Nada é mais exato que o conhecimento científico, **exceto a intuição**. Os princípios são mais conhecidos que as demonstrações; como todo conhecimento científico é **argumentativo** (demonstrativo), **não pode haver conhecimento científico dos princípios**; logo, \"**a intuição deve ter por objeto os princípios**\".\n\nA pergunta: a que domínio pertencem os princípios, base da epistemologia aristotélica?",
        "A ciência demonstra a partir de princípios; os princípios, por isso, não podem ser demonstrados (senão haveria regressão infinita). Eles são captados pela **intuição**, que é ainda mais exata que a ciência. Resposta **D**.",
        {"A": "A opinião admite o falso; os princípios precisam ser sempre verdadeiros.",
         "B": "O cálculo também admite o falso, e os princípios **não** são demonstrados por argumentos.",
         "C": "O texto diz que não pode haver conhecimento científico dos princípios; e Aristóteles não fala aqui de provas empíricas.",
         "E": "Todos os quatro são \"hábitos racionais\"; a alternativa não diz qual deles capta os princípios."},
        "Siga o raciocínio: a ciência demonstra; os princípios não se demonstram. Qual é a única coisa mais exata que a ciência?",
        [rec(d67, "correta", "Descomplica")],
        [cl(FIL, FILC, "Filosofia antiga", "Aristóteles: intuição e princípios do conhecimento"),
         cl(FIL, FILC, "Teoria do conhecimento", "Ciência demonstrativa e princípios indemonstráveis")],
        "**Objetivo:** acompanhar um argumento filosófico até a conclusão.\n\n**O que facilita:** a conclusão está na última linha do texto.\n\n**O que dificulta:** o texto é uma longa cadeia de \"dado que\"; C atrai quem associa \"princípio\" a ciência.\n\n" + inep("H1") + R8D + "(1) pela conclusão explícita: \"a intuição deve ter por objeto os princípios\"; (2) pela reconstrução do argumento: opinião e cálculo admitem o falso (eliminam A e B), a ciência é demonstrativa e não alcança os princípios (elimina C), e entre os hábitos sempre verdadeiros só resta a intuição, mais exata que a ciência. Os dois caminhos dão D.",
        "Mostre aos alunos como a geometria parte de axiomas não demonstrados e relacione com a ideia de princípios em Aristóteles.",
        "A discussão sobre os fundamentos do conhecimento científico reaparece no debate sobre o papel da intuição e da evidência na ciência atual.",
        recp(d67, IND),
        (v67,)),
    "68": mc(
        "Texto de José de Souza Martins (*A chegada do estranho*): o **cacique xavante Aniceto**, numa assembleia de bispos, padres e missionários, **exigia que os índios fossem batizados**. Contestava a pastoral da Igreja de **não interferir nos costumes tribais**, evitando missas e batizados. Para ele, o batismo era **sinal do branco, que dava reconhecimento de cristão, isto é, de humano, ao índio**.\n\nA pergunta: qual era o objetivo do cacique em relação ao sistema religioso externo?",
        "Aniceto quer o batismo não por fé, mas porque, aos olhos dos brancos, o batizado é reconhecido como \"humano\". Ele quer **incorporar a religiosidade dominante e seus sacramentos como estratégia de aceitação social**. Resposta **C**.",
        {"A": "Ele não quer flexibilizar a crença católica; quer o sacramento como ele é.",
         "B": "O texto não diz que ele adere à cosmologia cristã; o batismo é visto como \"sinal do branco\".",
         "D": "Os missionários **não** queriam batizar; não havia retaliação a prevenir.",
         "E": "Ele não propõe reorganizar comportamentos tribais; quer um reconhecimento externo."},
        "Leia a última frase: o batismo dá reconhecimento de \"humano\" ao índio. Para quem?",
        [rec(d68, "correta", "Descomplica")],
        [cl(SOC, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Batismo como estratégia de reconhecimento entre os xavantes"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Contato interétnico e religião")],
        "**Objetivo:** interpretar uma estratégia indígena diante da sociedade dominante.\n\n**O que facilita:** o texto explica o motivo do cacique.\n\n**O que dificulta:** B e E parecem respeitosas com a fé ou com a resistência, mas não correspondem à lógica descrita.\n\n" + inep("H15") + R8D + "(1) pelo motivo explícito: o batismo é \"sinal do branco\" que dá reconhecimento de humano, isto é, aceitação social; (2) por eliminação: não há adesão de fé (B), flexibilização da doutrina (A), ameaça de missionários (D) nem reforma de costumes tribais (E). Os dois caminhos dão C.",
        "Discuta com a turma o conceito de alteridade e como grupos minoritários usam símbolos do grupo dominante para obter reconhecimento.",
        "Hoje lideranças indígenas usam a Constituição, as redes sociais e os tribunais como estratégias de reconhecimento de direitos.",
        recp(d68, IND),
        (v68,)),
    "69": mc(
        "Trecho do *Manual* (Encheirídion) de **Epicteto**, filósofo estoico: \"Jamais, a respeito de coisa alguma, digas: 'Eu a perdi', mas sim: '**Eu a restituí**'. O filho morreu? Foi restituído. A mulher morreu? Foi restituída. 'A propriedade me foi subtraída', então também foi restituída. [...] O que te importa por meio de quem aquele que te dá a pede de volta?\" Devemos usar as coisas como quem se hospeda numa hospedaria.\n\nA pergunta: qual característica do estoicismo está presente na citação?",
        "Para os estoicos, as coisas externas (bens, pessoas queridas) não nos pertencem: são emprestadas e podem ser pedidas de volta. O sábio não se desespera com a perda; **aceita os sofrimentos com serenidade**. Resposta **C**.",
        {"A": "Explicar o mundo com números é marca dos pitagóricos.",
         "B": "Identificar felicidade com prazer é marca do epicurismo (e dos hedonistas).",
         "D": "Epicteto não questiona o saber científico; trata da atitude diante da vida.",
         "E": "O desprezo pelas convenções sociais é marca dos cínicos (como Diógenes)."},
        "Diante da morte de um filho, Epicteto manda dizer \"foi restituído\". Que atitude ele ensina?",
        [rec(d69, "correta", "Descomplica")],
        [cl(FIL, FILC, "Filosofia antiga", "Estoicismo: Epicteto e a aceitação serena"),
         cl(FIL, FILC, "Ética e moral", "Ética estoica: o que depende e o que não depende de nós")],
        "**Objetivo:** reconhecer a ética estoica.\n\n**O que facilita:** a mensagem do texto é clara.\n\n**O que dificulta:** é preciso distinguir as escolas helenísticas (estoicos, epicuristas, cínicos).\n\n" + inep("H1") + R8D + "(1) pelo texto: trocar \"perdi\" por \"restituí\" é aceitar a perda sem revolta; (2) pela história da filosofia: números (A) são pitagóricos, prazer (B) é epicurista, desprezo às convenções (E) é cínico, e o estoicismo não ataca a ciência (D). Os dois caminhos dão C.",
        "Peça aos alunos que escrevam uma situação de frustração recente e como um estoico a encararia (\"o que depende de mim?\").",
        "O estoicismo voltou à moda em livros de autoajuda e nas redes sociais; vale discutir o que é fiel a Epicteto e o que é simplificação.",
        recp(d69, IND),
        (v69,)),
    "70": mc(
        "Texto de **Eric Hobsbawm** (*Era dos extremos*): a Primeira Guerra Mundial foi seguida por um colapso verdadeiramente mundial; **mesmo os orgulhosos EUA**, longe de serem um porto seguro, **se tornaram o epicentro** do maior terremoto da história econômica: **a Grande Depressão do entreguerras**.\n\nA pergunta: a que se deveu a Grande Depressão que atingiu os EUA e o mundo capitalista?",
        "Depois da Primeira Guerra, os EUA viveram uma euforia: produziram muito, emprestaram à Europa e especularam na Bolsa. Quando a Europa se recuperou e passou a comprar menos, sobraram mercadorias (**superprodução**) e as ações despencaram em 1929. A crise se deveu à **produção industrial norte-americana, ocasionada por uma falsa perspectiva de crescimento pós-guerra**. Resposta **A**.",
        {"B": "A Alemanha **perdeu** a Primeira Guerra.",
         "C": "A URSS se isolou do mercado mundial e não causou a crise do capitalismo.",
         "D": "A Guerra Fria começou depois da Segunda Guerra (1947), não no entreguerras.",
         "E": "O New Deal foi a **resposta** à crise (a partir de 1933), não sua causa."},
        "O que os EUA fizeram nos \"loucos anos 20\": produziram de menos ou demais?",
        [rec(d70, "correta", "Descomplica")],
        [cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Crise de 1929 e a superprodução norte-americana"),
         cl(HIS, EST, "Diferentes formas de organização da produção", "Superprodução e especulação no capitalismo do entreguerras")],
        "**Objetivo:** explicar as causas da crise de 1929.\n\n**O que facilita:** B, D e E têm erros factuais claros.\n\n**O que dificulta:** é preciso saber que o New Deal veio depois da crise.\n\n" + inep("H7") + R8D + "(1) pela explicação histórica: superprodução e especulação nos EUA, apoiadas na euforia do pós-guerra, levaram ao crash de 1929; (2) pela cronologia: a Alemanha perdeu a guerra (B), a URSS estava isolada (C), a Guerra Fria é posterior (D) e o New Deal é consequência (E). Os dois caminhos dão A.",
        "Mostre aos alunos fotos de filas de desempregados de 1930 e compare com crises econômicas recentes.",
        "A crise financeira de 2008 foi comparada à de 1929, reacendendo o debate sobre regulação dos mercados.",
        recp(d70, IND),
        (v70,)),
    "71": mc(
        "Texto de Cacá Diegues (*O Globo*, 2012): a pacificação não resolve todos os problemas da favela carioca; é só um primeiro passo para que os moradores **sejam tratados como cidadãos**. As UPPs recuperaram territórios ocupados por bandidos armados. \"[Mas] **se a UPP não for seguida por escola, hospital, saneamento, defensoria pública, emprego**, daqui a pouco a polícia de ocupação terá que ir embora das favelas por inútil.\"\n\nA pergunta: para o autor, a cidadania nas comunidades carentes depende de quê?",
        "Escola, hospital, saneamento, defensoria e emprego são **direitos sociais**. Sem eles, diz o autor, a ocupação policial fracassa. A cidadania depende da **efetivação de direitos sociais**. Resposta **A**.",
        {"B": "O autor diz que a ação policial sozinha se torna inútil ou opressora.",
         "C": "Superar conflitos de classe é uma meta ampla que o texto não menciona.",
         "D": "Entidades religiosas não aparecem no texto.",
         "E": "A integração das forças de segurança não é o que o autor pede; ele pede serviços públicos."},
        "Releia a lista que vem depois de \"se a UPP não for seguida por...\". O que esses itens têm em comum?",
        [rec(d71, "correta", "Descomplica")],
        [cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "UPPs e direitos sociais nas favelas"),
         cl(SOC, ORG, "Vida urbana", "Segurança pública e cidadania na cidade")],
        "**Objetivo:** reconhecer o conceito de direitos sociais na argumentação.\n\n**O que facilita:** a lista de serviços no texto.\n\n**O que dificulta:** quase nada.\n\n" + inep("H25") + R8D + "(1) pela lista do texto: escola, hospital, saneamento, defensoria e emprego são direitos sociais previstos na Constituição; (2) por eliminação: o autor critica a ação só policial (B, E) e não fala de classes (C) nem de religião (D). Os dois caminhos dão A.",
        "Peça aos alunos que leiam o artigo 6º da Constituição e comparem a lista de direitos sociais com a do texto.",
        "Anos depois, o programa das UPPs perdeu força no Rio, o que muitos analistas ligam à falta das políticas sociais citadas no texto.",
        recp(d71, IND),
        (v71,)),
    "72": mc(
        "Texto de Laurentino Gomes (*1889*): o **movimento abolicionista**, que levou à Lei Áurea (13 de maio de 1888), foi a **primeira campanha de dimensões nacionais com participação popular**; envolveu todas as regiões e classes sociais, levou multidões a comícios e manifestações públicas.\n\nA pergunta: qual foi o principal veículo de propagação desse movimento?",
        "O abolicionismo se espalhou por **jornais, panfletos e revistas** (como a *Gazeta da Tarde*, de José do Patrocínio, e *O Abolicionista*, de Joaquim Nabuco), além de conferências e comícios. O principal veículo foi a **imprensa escrita**. Resposta **A**.",
        {"B": "Oficiais do Exército recusaram-se a caçar escravos fugidos nos anos finais, mas não foram o veículo de propaganda do movimento.",
         "C": "A corte imperial assinou a lei no fim do processo; não propagou a campanha.",
         "D": "A Igreja católica, no Brasil, não liderou a campanha abolicionista.",
         "E": "A Câmara votou a lei, mas a propaganda que mobilizou multidões veio de fora do parlamento."},
        "Como uma campanha alcançava todas as regiões do país no século XIX, sem rádio nem TV?",
        [rec(d72, "correta", "Descomplica")],
        [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Abolicionismo e imprensa"),
         cl(HIS, HISC, "Brasil Império", "Campanha abolicionista (1880-1888)")],
        "**Objetivo:** reconhecer os meios de mobilização do abolicionismo.\n\n**O que facilita:** o contexto do século XIX elimina meios modernos.\n\n**O que dificulta:** B tem fundamento histórico (a recusa do Exército em capturar fugitivos), mas não como veículo de propaganda.\n\n" + inep("H13") + R8D + "(1) pela história: os principais abolicionistas (Patrocínio, Nabuco, Rebouças, Luiz Gama) atuaram por jornais e conferências; (2) pela lógica do enunciado: uma campanha nacional e popular precisava de um meio de alcance amplo, e corte, clero, Exército e Câmara (B a E) eram instituições, não meios de comunicação. Os dois caminhos dão A.",
        "Mostre aos alunos capas da *Revista Illustrada*, de Angelo Agostini, e analise as charges abolicionistas.",
        "O debate sobre reparação histórica e a valorização de abolicionistas negros, como Luiz Gama e André Rebouças, ganhou espaço nos últimos anos.",
        recp(d72, IND),
        (v72,)),
    "73": mc(
        "Texto de H. R. Bellomo e outros (*Rio Grande do Sul: aspectos da geografia*): \"As rochas são **desagregadas e decompostas** e os materiais resultantes de sua ação, tais como seixos, cascalhos, areias, siltes e argilas, são **carregados e depois depositados** e, também, substâncias dissolvidas na água podem precipitar. Em virtude de sua atuação, quaisquer rochas [...] podem ficar destacadas no relevo.\"\n\nA pergunta: a que processos naturais de modelagem do relevo o texto se refere?",
        "Desagregar e decompor as rochas é o **intemperismo** (físico e químico); carregar e depositar o material é a **erosão** (com transporte e sedimentação). Resposta **C**.",
        {"A": "Magmatismo e fusão são processos internos, de formação de rochas a partir do magma.",
         "B": "Vulcanismo e erupção são processos internos que constroem relevo, não o desgastam.",
         "D": "Tectonismo e subducção são movimentos das placas, processos internos.",
         "E": "Metamorfismo e recristalização transformam rochas por calor e pressão, no interior da Terra."},
        "Os verbos do texto (desagregar, decompor, carregar, depositar) descrevem forças que constroem ou que desgastam o relevo?",
        [rec(d73, "correta", "Descomplica")],
        [cl(GEO, NAT, "Estrutura interna da terra", "Agentes internos e externos: intemperismo e erosão"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Formação de sedimentos")],
        "**Objetivo:** distinguir processos externos e internos do relevo.\n\n**O que facilita:** todas as outras alternativas são processos internos.\n\n**O que dificulta:** exige vocabulário de geologia.\n\n" + inep("H26") + R8D + "(1) pela definição: desagregação e decomposição = intemperismo; transporte e deposição = erosão; (2) por eliminação: A, B, D e E são processos endógenos, ligados ao calor interno e às placas, enquanto o texto descreve desgaste superficial. Os dois caminhos dão C.",
        "Leve para a sala amostras de rocha inteira, cascalho, areia e argila e peça aos alunos que as organizem na ordem do intemperismo.",
        "Deslizamentos em encostas após chuvas fortes, comuns no Sudeste, mostram intemperismo e erosão agindo junto com a ocupação urbana.",
        recp(d73, IND),
        (v73,)),
    "74": mc(
        "Texto da *Exame* (2012): segundo o diretor do Ibri, as crises entre Brasil e Argentina mostram o **esgotamento do modelo mercantilista no Mercosul**. A **imposição argentina de cotas para produtos brasileiros**, como os de linha branca, e a ameaça de **salvaguardas comerciais** indicam que o bloco foi construído sobre bases equivocadas; exportar \"sem limites\" a um parceiro é uma mentalidade \"fenícia\", de curto prazo.\n\nA pergunta: como se caracteriza a relação analisada?",
        "Cotas e salvaguardas são **barreiras comerciais**: a Argentina limita a entrada de produtos brasileiros para **proteger sua própria indústria** da concorrência. Resposta **B**.",
        {"A": "O problema não é o mercado argentino estar saturado; é a Argentina proteger sua indústria.",
         "C": "O texto fala em crises, não em equilíbrio.",
         "D": "O texto não diz que a Argentina procura outros parceiros.",
         "E": "A crítica é à postura brasileira de exportar \"sem limites\"; não há estratégia de acompanhar a demanda argentina."},
        "O que são \"cotas\" e \"salvaguardas comerciais\"? A quem elas protegem?",
        [rec(d74, "correta", "Descomplica")],
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Mercosul e protecionismo argentino"),
         cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Blocos econômicos e barreiras comerciais")],
        "**Objetivo:** interpretar um conflito comercial dentro de um bloco econômico.\n\n**O que facilita:** as palavras \"cotas\" e \"salvaguardas\".\n\n**O que dificulta:** A pode atrair quem não conhece o conceito de protecionismo.\n\n" + inep("H18") + R8D + "(1) pelo conceito: cotas e salvaguardas são instrumentos de protecionismo, usados para defender a indústria nacional; (2) por eliminação: o texto fala em crise, não em equilíbrio (C), não menciona outros parceiros (D) nem saturação de mercado (A), e critica a postura exportadora do Brasil (E). Os dois caminhos dão B.",
        "Simule em sala uma negociação entre Brasil e Argentina sobre cotas de geladeiras e automóveis.",
        "O acordo Mercosul-União Europeia e as tarifas comerciais impostas pelos EUA reacenderam o debate sobre protecionismo e livre comércio.",
        recp(d74, IND),
        (v74,)),
    "75": mc(
        "\"Projeção cartográfica é uma transformação que faz corresponder, a cada ponto da superfície terrestre, um ponto no plano\" (J. A. Gaspar). Três planisférios: **1** com os meridianos e paralelos curvos e um polo deslocado para a parte de baixo do mapa, perto do centro; **2** com a rede de meridianos e paralelos em linhas retas que se cruzam em ângulo reto (retângulos); **3** com círculos concêntricos em torno de um ponto no centro do mapa e de pontos nas bordas laterais. As alternativas mostram a posição do cilindro (ou cone, ou plano) em relação ao globo.\n\nA pergunta: quais relações entre o plano de projeção e o globo correspondem às figuras 1, 2 e 3, respectivamente?",
        "As três são projeções **cilíndricas**, com o cilindro em posições diferentes: **1 = cilindro inclinado (oblíquo)**, por isso o polo aparece fora do lugar habitual; **2 = cilindro vertical, tocando o equador (normal ou equatorial)**, que gera a rede retangular; **3 = cilindro deitado (transverso)**, tocando um meridiano, por isso a rede se organiza em círculos em torno de pontos do equador. A alternativa que mostra cilindro oblíquo, vertical e horizontal, nessa ordem, é a **A**.",
        {"B": "Começa com o cilindro deitado (transverso) e põe um cone na posição 2; o mapa 2 é cilíndrico normal, não cônico.",
         "C": "Põe um cone na posição 1, mas o mapa 1 é retangular nas bordas (cilíndrico); a ordem dos cilindros também não confere.",
         "D": "Inverte a ordem (transverso, oblíquo) e termina com um cone.",
         "E": "Começa com um plano tangente ao polo (projeção azimutal), que gera mapa circular, não retangular."},
        "Os três mapas são retângulos: que superfície de projeção gera mapas retangulares? Depois, veja em qual deles a rede fica \"normal\".",
        [rec(d75, "correta", "Descomplica")],
        [cl(GEO, REP, "Projeções cartográficas", "Projeções cilíndricas normal, transversa e oblíqua")],
        "**Objetivo:** relacionar o aspecto do mapa à posição da superfície de projeção.\n\n**O que facilita:** o mapa 2 (rede retangular) só pode ser o cilindro normal, o que já elimina B, D e C.\n\n**O que dificulta:** a questão é toda visual e exige imaginar a rotação do cilindro.\n\n" + inep("H6") + R8D + "(1) pelo mapa 2: a rede de retângulos é a do cilindro normal (vertical), que só está na posição 2 nas alternativas A e E; E começa com um plano (azimutal), que gera mapa circular, então resta A; (2) pelos mapas 1 e 3: o polo deslocado do mapa 1 indica eixo inclinado (oblíquo), e os círculos concêntricos do mapa 3 indicam cilindro deitado (transverso), exatamente a sequência de A. Os dois caminhos dão A.",
        "Enrole uma folha de papel em volta de um globo em três posições (vertical, deitada, inclinada) e discuta o que mudaria no mapa.",
        "Serviços de mapas na internet usam uma variante da projeção de Mercator (cilíndrica normal), o que explica por que a Groenlândia parece tão grande.",
        recp(d75, IND),
        (v75,)),
}

salvar(PROVA, F)

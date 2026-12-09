#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 31 a 40 (Ciências Humanas).

Resoluções publicadas registradas em r2016reg_D1_comum.py. Q32, Q33, Q34, Q36, Q38, Q39 e Q40 ficaram sem
resolução específica nas buscas: resolvidas por dois caminhos (regra 8).
"""
from base import cl, mc, salvar
from r2016reg_D1_comum import FIL, GEO, HIS, SOC, PROVA, fontes, inep, nota, recs, recsp

FC = "Filosofia: períodos e temas (complemento)"
HC = "História: períodos e historiografia (complemento)"
SC = "Sociologia: conceitos e temas (complemento)"
GC = "Geografia: conceitos e população (complemento)"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"

F = {
    "31": mc(
        "Texto I (2015): mais de 50 mil refugiados entraram na Hungria só no primeiro semestre; o governo anunciou um **muro** de 4 m de altura e 175 km na fronteira com a Sérvia, dizendo que a resposta da União Europeia era muito demorada. Texto II: o ACNUR (agência da ONU para refugiados) critica a **xenofobia** do governo húngaro, que espalhou cartazes pedindo que imigrantes não \"roubassem\" os empregos dos húngaros; para o ACNUR, surpreende que a xenofobia venha do próprio governo.\n\nA pergunta: o ACNUR critica essa posição por considerá-la um caminho para o quê?",
        "Quando o próprio governo trata imigrantes como ladrões de emprego e ergue muros, ele legitima o preconceito contra estrangeiros na sociedade. O risco apontado é o **fortalecimento das práticas de discriminação**. Resposta **E**.",
        {"A": "Não se discute mudança de regime político.",
         "B": "O governo quer reforçar o controle nacional, não enfraquecê-lo.",
         "C": "O muro fecha a fronteira; não amplia território.",
         "D": "A crítica do ACNUR é à xenofobia, não a restrições à imprensa ou à fala."},
        "O que significa \"xenofobia\"? O que acontece quando quem a promove é o governo?",
        recs(31),
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Crise dos refugiados na Europa (2015) e o muro húngaro"),
         cl(SOC, SC, "Cultura, identidade e alteridade", "Xenofobia e discriminação de imigrantes")],
        "**Objetivo:** reconhecer as consequências de um discurso xenófobo oficial.\n\n**O que facilita:** a palavra \"xenofobia\" no texto.\n\n**O que dificulta:** quase nada."
        + nota(31) + inep(31),
        "Peça que a turma compare a crise de 2015 na Europa com a chegada de venezuelanos a Roraima a partir de 2017 e com a Operação Acolhida.",
        "A Hungria manteve a cerca na fronteira e continua em atrito com a União Europeia sobre a política de asilo.",
        recsp(31),
        fontes(31)),
    "32": mc(
        "Durkheim, *O suicídio*: a sociologia ainda não saiu da era das grandes sínteses filosóficas; prefere generalidades brilhantes a estudar uma parte restrita do social. Não é com exames sumários e intuições rápidas que se descobrem as leis de uma realidade complexa; generalizações apressadas não admitem nenhuma prova.\n\nA pergunta: Durkheim quer construir uma sociologia baseada em quê?",
        "Durkheim critica a filosofia especulativa e as intuições; quer recortar um objeto (o suicídio), coletar dados, buscar **leis** e **provas**. É o modelo das **ciências naturais** aplicado ao social (tratar \"fatos sociais como coisas\"). Resposta **D**.",
        {"A": "Ele quer justamente **separar** a sociologia da filosofia.",
         "B": "Ele rejeita as \"intuições rápidas\".",
         "C": "Hipóteses subjetivas não podem ser provadas, o que ele critica.",
         "E": "Durkheim defende a neutralidade e a objetividade, não o engajamento político como base do conhecimento."},
        "Que palavras do texto lembram um laboratório de ciência? (\"leis\", \"prova\"...)",
        recs(32),
        [cl(SOC, SC, "Teoria sociológica clássica", "Durkheim e o método sociológico"),
         cl(FIL, FC, "Filosofia da ciência", "Ciências sociais e modelo das ciências naturais")],
        "**Objetivo:** reconhecer o positivismo metodológico de Durkheim.\n\n**O que facilita:** as palavras \"leis\" e \"prova\".\n\n**O que dificulta:** o texto não cita as ciências naturais; é preciso conhecer o autor ou inferir pelo vocabulário."
        + nota(32, "pelo vocabulário do texto: \"descobrir as leis\" e \"suscetíveis de prova\" são critérios das ciências naturais",
               "eliminação: A, B e C defendem exatamente o que o texto critica (filosofia, intuição, subjetividade); E não tem apoio no texto; sobra D")
        + inep(32),
        "Mostre como Durkheim usou estatísticas de suicídio de vários países para chegar a tipos sociais; peça que a turma leia uma tabela simples e tire conclusões.",
        "O Setembro Amarelo usa dados de saúde pública sobre suicídio, mostrando que o fenômeno continua sendo estudado também como questão social.",
        recsp(32),
        fontes(32)),
    "33": mc(
        "Foto da agência AFP: um homem negro de bicicleta é parado por soldados brancos armados (um deles aponta uma baioneta) numa estrada. Texto: o **apartheid** (1948-1994) na África do Sul baseava-se em segregação racial; na imagem, soldados fazem valer a \"**lei do passe**\".\n\nA pergunta: essa lei regulamentava o quê?",
        "A \"lei do passe\" obrigava os negros a carregar um documento (o passe) para circular fora das áreas reservadas a eles; sem o passe, podiam ser presos. Era o **controle sobre a movimentação**, que impedia os negros de transitar por certas áreas das cidades. Resposta **D**.",
        {"A": "A terra também era segregada, mas por outras leis (Natives Land Act); o \"passe\" é sobre circular.",
         "B": "Boicote econômico foi estratégia **contra** o apartheid, vinda de fora.",
         "C": "A lei não tratava de religião.",
         "E": "Os negros eram mão de obra barata, inclusive nas cidades brancas; o passe controlava quando e onde podiam estar."},
        "A foto mostra alguém sendo parado numa estrada. O que um \"passe\" costuma autorizar?",
        recs(33),
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Apartheid e a lei do passe"),
         cl(SOC, SC, "Relações étnico-raciais", "Segregação racial institucionalizada")],
        "**Objetivo:** reconhecer um mecanismo de segregação do apartheid.\n\n**O que facilita:** a palavra \"passe\" e a cena da foto. Foi das mais fáceis da prova, segundo os dados do INEP.\n\n**O que dificulta:** quase nada."
        + nota(33, "pelo nome e pela foto: um \"passe\" é autorização para circular, e a foto mostra um homem parado no caminho",
               "pelo conhecimento histórico: o massacre de Sharpeville (1960) ocorreu num protesto contra a obrigação de portar o passe, que limitava a circulação dos negros")
        + inep(33),
        "Conte a história do massacre de Sharpeville (21 de março de 1960), origem do Dia Internacional contra a Discriminação Racial.",
        "O 21 de março é lembrado pela ONU como Dia Internacional pela Eliminação da Discriminação Racial, em memória de Sharpeville.",
        recsp(33),
        fontes(33)),
    "34": mc(
        "José Augusto Pádua: a linhagem dos primeiros críticos ambientais brasileiros (1786-1888) não fez o elogio da beleza da natureza. O meio natural foi elogiado por sua **riqueza e potencial econômico**, e sua destruição era vista como **sinal de atraso, ignorância e descuido**.\n\nA pergunta: como esses críticos viam o meio natural?",
        "Se a natureza é valiosa pelo seu **potencial econômico** e destruí-la é **atraso**, então ela é vista como base para o progresso do país. Resposta **A**: **ferramenta essencial para o avanço da nação**.",
        {"B": "Não havia desenvolvimento industrial relevante no Brasil escravista; e o texto não fala de dádiva divina.",
         "C": "O valor não estava na paisagem nem na valorização das terras, e o texto diz que não se elogiava a beleza.",
         "D": "O texto não fala de relevo nem de urbanização.",
         "E": "É o contrário: a natureza é riqueza, não obstáculo."},
        "Destruir a natureza era sinal de \"atraso\". Então preservá-la seria sinal de quê?",
        recs(34),
        [cl(GEO, AMB, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Crítica ambiental no Brasil escravista (José Bonifácio e outros)"),
         cl(HIS, HC, "Brasil Império", "Pensamento político e recursos naturais no século XIX")],
        "**Objetivo:** reconhecer a visão utilitária da natureza nos primeiros críticos ambientais.\n\n**O que facilita:** as palavras \"riqueza\" e \"atraso\".\n\n**O que dificulta:** B e C também falam de economia e podem confundir."
        + nota(34, "pelo texto: natureza valorizada pelo \"potencial econômico\" e destruição como \"atraso\" significam natureza como base do progresso nacional",
               "eliminação: E contradiz o texto; D não tem relação; B e C trazem elementos ausentes (indústria, beleza da paisagem); sobra A")
        + inep(34),
        "Leia com a turma um trecho de José Bonifácio sobre a destruição das florestas e compare com argumentos ambientais atuais.",
        "O argumento econômico da preservação reaparece hoje na ideia de bioeconomia e no valor da floresta em pé.",
        recsp(34),
        fontes(34)),
    "35": mc(
        "José Murilo de Carvalho: o **coronelismo** resultou de uma mudança na relação de forças entre proprietários rurais e governo; era um sistema político nacional baseado em **barganhas**. O coronel controla os cargos públicos, do delegado à professora primária, e em troca hipoteca seu apoio ao governo, sobretudo na forma de **voto**.\n\nA pergunta: na Primeira República, essas relações se baseavam em quê?",
        "Troca de favores: o governo dá ao coronel o controle de cargos; o coronel entrega os votos do seu \"curral eleitoral\". Essa relação de troca pessoal de favores por apoio é o **clientelismo**. Resposta **D**: **disseminação de práticas clientelistas**.",
        {"A": "A coação existia (voto de cabresto), mas o texto destaca a barganha com o governo, não milícias.",
         "B": "A urbanização não é o tema.",
         "C": "Não havia proselitismo partidário (convencer eleitores por ideias); o voto era trocado por favores.",
         "E": "O sistema era descentralizado: os estados e os coronéis tinham grande poder (política dos governadores)."},
        "O que o coronel dava ao governo e o que recebia em troca? Como se chama essa troca?",
        recs(35),
        [cl(HIS, HC, "Brasil República (1889-1930)", "Coronelismo e clientelismo"),
         cl(SOC, SC, "Poder, Estado e cidadania", "Clientelismo e voto")],
        "**Objetivo:** reconhecer o clientelismo como base do coronelismo.\n\n**O que facilita:** a palavra \"barganhas\".\n\n**O que dificulta:** A atrai quem conhece a violência do coronelismo, mas a questão pede a base das **relações políticas** descritas."
        + nota(35) + inep(35),
        "Leia com a turma trechos de *Coronelismo, enxada e voto*, de Victor Nunes Leal, e discuta se ainda há práticas parecidas hoje.",
        "A compra de votos e o uso eleitoral de cargos públicos continuam sendo crimes investigados pela Justiça Eleitoral.",
        recsp(35),
        fontes(35)),
    "36": mc(
        "Mapa \"Dessalinização das águas\": capacidade instalada por país (m³/dia). Os maiores quadrados estão na Arábia Saudita (6 879 869), Emirados Árabes Unidos (6 228 017), Estados Unidos (5 653 941), Espanha (2 588 658), Kuwait (2 111 558) e Japão (1 054 274); há forte concentração no **Oriente Médio** e no norte da África.\n\nA pergunta: o que explica a área de concentração das usinas?",
        "A maior concentração está na Península Arábica e no norte da África, regiões **desérticas**, com poucos rios e chuvas. Sem água doce suficiente, esses países (ricos em petróleo, que paga a energia cara do processo) tiram água do mar. A causa é a **escassez de água potável**. Resposta **C**.",
        {"A": "Os países do Golfo não são pioneiros em tecnologia; compram a tecnologia de outros.",
         "B": "\"Hidropedológica\" se refere a água e solo; a explicação central é o clima árido e a falta de água doce, não o solo.",
         "D": "As usinas existem há décadas; não são resposta principal às mudanças climáticas.",
         "E": "A dessalinização gasta muita energia (em geral de petróleo) e gera salmoura; não é escolhida por sustentabilidade."},
        "Onde estão os maiores quadrados do mapa? Que tipo de clima essas regiões têm?",
        recs(36),
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Escassez hídrica e dessalinização no Oriente Médio"),
         cl(GEO, "Representação espacial", "Projeções cartográficas", "Leitura de mapa de símbolos proporcionais")],
        "**Objetivo:** relacionar um fenômeno espacial (usinas) a uma condição natural (aridez).\n\n**O que facilita:** reconhecer o Oriente Médio como região desértica.\n\n**O que dificulta:** os EUA e o Japão no mapa podem levar a A (tecnologia)."
        + nota(36, "pelo mapa: as maiores capacidades (Arábia Saudita, Emirados, Kuwait) estão em desertos sem rios perenes, onde falta água doce",
               "eliminação: A não explica a concentração em países que importam tecnologia; B usa conceito de solo; D e E não explicam a localização e contrariam o alto custo energético; sobra C")
        + inep(36),
        "Calcule com a turma quantos litros por pessoa por dia a capacidade da Arábia Saudita representa (dividindo pela população) e compare com o consumo brasileiro.",
        "Usinas de dessalinização foram instaladas também no semiárido brasileiro, em pequena escala, pelo Programa Água Doce.",
        recsp(36),
        fontes(36)),
    "37": mc(
        "Nietzsche, *Assim falou Zaratustra*: \"Vi os homens sumirem-se numa grande tristeza. Os melhores cansaram-se das suas obras. Proclamou-se uma doutrina: **Tudo é oco, tudo é igual, tudo passou!** O nosso trabalho foi inútil; o nosso vinho tornou-se veneno [...]. Todas as fontes secaram para nós.\"\n\nA pergunta: o texto traduz um entendimento do niilismo, uma vez que faz o quê?",
        "\"Tudo é oco, tudo é igual\": os valores da cultura perderam o sentido, nada mais vale. Para Nietzsche, o niilismo é a **decadência** dos valores da cultura ocidental. A alegoria (fontes secas, vinho envenenado, cansaço) mostra essa decadência. Resposta **D**.",
        {"A": "Não se fala de liberdade do cidadão.",
         "B": "O texto não revela valores; mostra que eles se esvaziaram.",
         "C": "Não há relações de produção (vocabulário marxista).",
         "E": "Há tristeza e cansaço, não ansiedade; e o foco é a perda de sentido da cultura."},
        "\"Tudo é oco, tudo é igual, tudo passou\". O que aconteceu com os valores, segundo essa frase?",
        recs(37),
        [cl(FIL, FC, "Filosofia contemporânea", "Nietzsche e o niilismo"),
         cl(FIL, FC, "Ética e moral", "Crise dos valores na cultura ocidental")],
        "**Objetivo:** reconhecer o niilismo como esvaziamento dos valores.\n\n**O que facilita:** as imagens de secura e inutilidade.\n\n**O que dificulta:** E parece próxima pelo tom emocional do texto."
        + nota(37) + inep(37),
        "Discuta com a turma a frase \"Deus está morto\" de Nietzsche e o que ele queria dizer sobre a perda de fundamentos dos valores.",
        "Pesquisas sobre saúde mental de jovens discutem a falta de sentido e de perspectiva, tema próximo do diagnóstico de Nietzsche.",
        recsp(37),
        fontes(37)),
    "38": mc(
        "Anúncio da revista *O Cruzeiro* (década de 1960): um carro **Simca Chambord** estacionado diante de um palácio moderno de Brasília (colunas do Palácio da Alvorada), com duas mulheres elegantes. Texto: \"Novo toque de elegância na moderna paisagem brasileira\".\n\nA pergunta: o anúncio refere-se a transformações dos anos 1950-60, mas omite outras que afetaram parte da população. Qual?",
        "O anúncio mostra o Brasil moderno de JK: **indústria automobilística** e **Brasília**. Ele omite que esse crescimento concentrou indústrias e renda no **Sudeste** (sobretudo São Paulo), aumentando a distância em relação a Norte e Nordeste e estimulando a migração. Resposta **D**: **intensificação da desigualdade regional**.",
        {"A": "O anúncio exalta o moderno, não o colonial; e isso não é uma transformação omitida.",
         "B": "A influência estrangeira **aumentou**: as montadoras eram estrangeiras (a Simca era francesa).",
         "C": "Nos anos 1950-60 a grande migração foi **interna** (do Nordeste para o Sudeste), não internacional.",
         "E": "A indústria se **concentrou** no Sudeste, não se desconcentrou."},
        "Onde ficavam as fábricas de carros nos anos 1950? Todo o Brasil ganhou com elas igualmente?",
        recs(38),
        [cl(HIS, HC, "República populista (1945-1964)", "Plano de Metas de JK: indústria automobilística e Brasília"),
         cl(HIS, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Concentração industrial no Sudeste e desigualdade regional")],
        "**Objetivo:** ler criticamente uma propaganda e perceber o que ela não mostra.\n\n**O que facilita:** saber que a indústria se concentrou em São Paulo.\n\n**O que dificulta:** é preciso pensar no que está **fora** da imagem."
        + nota(38, "pelo contexto: o desenvolvimentismo de JK concentrou indústria e renda no Sudeste, o que o anúncio de luxo não mostra",
               "eliminação: B e E afirmam o contrário do que ocorreu (mais capital estrangeiro, mais concentração industrial); A e C não são transformações do período; sobra D")
        + inep(38),
        "Analise com a turma outros anúncios dos anos 1950-60 e peça que listem quem aparece e quem não aparece neles.",
        "A Sudene foi criada em 1959, no governo JK, justamente para enfrentar a desigualdade entre o Nordeste e o Centro-Sul.",
        recsp(38),
        fontes(38)),
    "39": mc(
        "Le Monde Diplomatique, \"Pesca industrial provoca destruição na África\": o súbito desaparecimento do **bacalhau** da Terra Nova no fim do século XX foi um eletrochoque. Iniciada pelos bascos no século XV, a pesca e depois a **sobrepesca** levaram ao impensável: o bacalhau nunca mais voltou ao Canadá. O mesmo ocorre em outros mares, e os maiores navios seguem para o sul, até a Antártida, competindo pelos estoques restantes.\n\nA pergunta: o problema relaciona-se a quê?",
        "Pescar mais do que a espécie consegue repor esgota o recurso; quando acaba num lugar, os navios vão para outro. É um modelo que consome sem respeitar o tempo da natureza: **insustentabilidade do modelo de produção e consumo**. Resposta **A**.",
        {"B": "O problema não é a fragilidade natural dos ecossistemas, e sim a pesca excessiva.",
         "C": "Os produtos são lucrativos, tanto que os navios disputam os estoques restantes.",
         "D": "O texto atribui o desaparecimento à sobrepesca humana, não a mudanças naturais.",
         "E": "A pobreza das regiões não é a causa descrita."},
        "O bacalhau sumiu por causa da natureza ou por causa da forma como foi pescado?",
        recs(39),
        [cl(GEO, AMB, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Sobrepesca e colapso do bacalhau da Terra Nova"),
         cl(GEO, AMB, "Origem e evolução do conceito de sustentabilidade", "Esgotamento de recursos renováveis")],
        "**Objetivo:** relacionar esgotamento de recursos ao modelo econômico.\n\n**O que facilita:** a palavra \"sobrepesca\".\n\n**O que dificulta:** B pode atrair quem pensa em ecossistemas frágeis."
        + nota(39, "pelo texto: a causa é a sobrepesca (pescar acima da reposição), ou seja, o modo de produzir e consumir",
               "eliminação: C contradiz a disputa pelos estoques; D contradiz a causa humana; B e E não aparecem no texto; sobra A")
        + inep(39),
        "Simule a pesca com a turma: um pote com grãos que \"se reproduzem\" a cada rodada; mostre o que acontece quando se retira mais do que a reposição.",
        "Acordos internacionais, como o da OMC de 2022 sobre subsídios à pesca, tentam conter a sobrepesca nos oceanos.",
        recsp(39),
        fontes(39)),
    "40": mc(
        "Francisco de Oliveira: a mundialização aumenta a produtividade do trabalho sem acumulação de capital, pelo caráter da técnica \"molecular-digital\", e mantém a má distribuição de renda. Exemplo: os vendedores de refrigerante na porta dos estádios têm a produtividade aumentada pelo *just in time* dos fabricantes, mas trabalham da forma mais primitiva. Combinam-se acumulação digital e puro uso da força de trabalho.\n\nA pergunta: essas transformações, que afetam emprego e renda, são explicadas pelo quê?",
        "O texto mostra a **tecnologia** (técnica digital, *just in time*) mudando a **estrutura produtiva**: a indústria se moderniza e, ao mesmo tempo, empurra trabalhadores para atividades informais e precárias, como o vendedor ambulante. Resposta **C**: **impacto da tecnologia e as modificações na estrutura produtiva**.",
        {"A": "O texto não fala de crise bancária.",
         "B": "O vendedor ambulante é trabalho **informal**; não há regularização.",
         "D": "A mundialização aparece, mas o que cresce é o trabalho informal no comércio e serviços, não o setor secundário (indústria).",
         "E": "Não se fala de jornada nem de diploma."},
        "O vendedor de refrigerante na porta do estádio tem carteira assinada? E a fábrica de refrigerante, é moderna ou atrasada?",
        recs(40),
        [cl(SOC, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Tecnologia, reestruturação produtiva e informalidade"),
         cl(SOC, SC, "Trabalho e sociedade", "Trabalho informal e precarização")],
        "**Objetivo:** relacionar inovação tecnológica a mudanças no mundo do trabalho.\n\n**O que facilita:** o exemplo concreto do vendedor.\n\n**O que dificulta:** o texto é denso, e D tem a palavra \"globalização\", que atrai."
        + nota(40, "pelo exemplo do texto: a técnica moderna (just in time) convive com trabalho primitivo e informal, o que é mudança na estrutura produtiva causada pela tecnologia",
               "eliminação: B contradiz a informalidade; D contradiz o crescimento do trabalho fora da indústria; A e E não aparecem no texto; sobra C")
        + inep(40),
        "Peça que a turma observe trabalhadores de aplicativo e ambulantes no bairro e discuta como a tecnologia convive com o trabalho precário.",
        "Entregadores e motoristas de aplicativo são o exemplo atual dessa combinação entre plataforma digital e trabalho sem vínculo formal.",
        recsp(40),
        fontes(40)),
}

salvar(PROVA, F)

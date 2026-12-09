#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 76 a 85."""
from base import cl, mc, salvar
from r2017reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar, sem_fonte

registrar()
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
FOR = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
EST = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
HC = "História: períodos e historiografia (complemento)"
FC = "Filosofia: períodos e temas (complemento)"
SC = "Sociologia: conceitos e temas (complemento)"

F = {
    "76": mc(
        "Trecho das memórias de Luiz Gama: \"Sou filho natural de uma negra, africana livre, da Costa da Mina (Nagô de Nação), de nome **Luiza Mahin, pagã, que sempre recusou o batismo e a doutrina cristã**. [...] Dava-se ao comércio, era quitandeira, muito laboriosa e, mais de uma vez, na Bahia, **foi presa como suspeita de envolver-se em planos de insurreição de escravos**.\"\n\nA pergunta: nesse trecho, Luiz Gama ressalta a importância de quê?",
        "Luiz Gama destaca três atitudes da mãe: manter a religião africana e recusar o batismo, sustentar-se pelo comércio e envolver-se com revoltas de escravizados (como a Revolta dos Malês, em 1835, na Bahia). São **estratégias de resistência cultural**. Resposta **B**.",
        {"A": "Ele fala da mãe, mas o que ressalta não é a solidariedade familiar; são as atitudes de resistência dela.",
         "C": "\"Nagô de Nação\" indica a origem étnica, não uma hierarquia tribal.",
         "D": "A mãe **recusou** a religião imposta; o texto mostra resistência, não dominação.",
         "E": "Luiza Mahin era livre; o trecho não discute alforria."},
        "O que Luiza Mahin recusou? Em que ela se envolveu? O que essas atitudes têm em comum?",
        recs(76),
        [cl(HIS, DIV, "História cultural dos povos africanos", "Luiza Mahin e a resistência africana na Bahia"),
         cl(HIS, HC, "Brasil Império", "Luiz Gama, abolicionismo e resistência negra")],
        "**Objetivo:** reconhecer formas de resistência cultural de africanos no Brasil escravista.\n\n**O que facilita:** a recusa do batismo e a suspeita de insurreição.\n\n**O que dificulta:** A atrai porque o texto é um relato sobre a mãe."
        + inep(76),
        "Peça que a turma pesquise a Revolta dos Malês (1835) e a trajetória de Luiz Gama, advogado que libertou centenas de escravizados nos tribunais.",
        "Luiz Gama foi reconhecido como advogado pela OAB em 2015, mais de um século após sua morte, e é tema de livros e filmes recentes.",
        recsp(76),
        fontes(76)),
    "77": mc(
        "Duas figuras (*História ecológica da Terra*). Figura 1, **brisa marinha**: a terra está quente e o mar morno; sobre a terra há baixa pressão, sobre o mar alta pressão, e o vento sopra do mar para a terra. Figura 2, **terral**: a terra está fria e o mar morno; alta pressão sobre a terra, baixa sobre o mar, e o vento sopra da terra para o mar.\n\nA pergunta: o processo de formação das brisas litorâneas resulta de quê?",
        "A terra esquenta e esfria mais rápido que a água. De dia, a terra fica mais quente (ar sobe, baixa pressão) e o vento vem do mar; à noite, a terra fica mais fria e o vento vai para o mar. Tudo começa no **aquecimento diferencial da superfície**. Resposta **B**.",
        {"A": "Se a pressão fosse uniforme, não haveria vento; as figuras mostram justamente diferença de pressão.",
         "C": "As brisas ocorrem todos os dias, sem quedas acentuadas das médias térmicas.",
         "D": "As figuras não falam de umidade; falam de temperatura e pressão.",
         "E": "As brisas dependem do contraste terra x mar, não de variações de altitude."},
        "Compare as palavras \"quente\", \"frio\" e \"morno\" nas duas figuras. O que muda entre o dia e a noite?",
        recs(77),
        [cl(GEO, DOM, "Situação geral da atmosfera e classificação climática", "Brisa marinha e terral: aquecimento diferencial"),
         cl(GEO, DOM, "Situação geral da atmosfera e classificação climática", "Pressão atmosférica e ventos")],
        "**Objetivo:** explicar a formação das brisas a partir de diferenças de temperatura e pressão.\n\n**O que facilita:** as figuras mostram quente x frio e alta x baixa pressão.\n\n**O que dificulta:** o aluno precisa saber que a terra e a água aquecem de modos diferentes (calor específico)."
        + inep(77),
        "Faça o experimento: coloque um pote de areia e um de água ao sol e meça a temperatura de cada um a cada 10 minutos; depois, na sombra.",
        "As brisas marinhas favorecem esportes como o kitesurf no litoral do Nordeste e são aproveitadas na geração de energia eólica.",
        recsp(77),
        fontes(77)),
    "78": mc(
        "Texto de Maria Helena Capelato: durante o Estado Novo, os encarregados da propaganda tentaram se aperfeiçoar na arte de empolgar e envolver as \"multidões\" com mensagens políticas. Nesse discurso, **o significado das palavras importa pouco**, pois, como disse Goebbels, \"não falamos para dizer alguma coisa, mas para obter determinado efeito\".\n\nA pergunta: o controle dos meios de comunicação foi fundamental à propaganda política do Estado Novo porque visava o quê?",
        "Pelo Departamento de Imprensa e Propaganda (DIP), Vargas censurava jornais e rádios e divulgava sua imagem de \"pai dos pobres\". O objetivo era o \"efeito\" citado no texto: **conquistar o apoio popular na legitimação do novo governo**, que chegou ao poder por golpe em 1937. Resposta **A**.",
        {"B": "O Estado Novo era uma ditadura: o povo era envolvido emocionalmente, não chamado a decidir.",
         "C": "O controle da imprensa reduzia a informação, por meio da censura.",
         "D": "Não havia participação democrática dos meios; eles eram controlados pelo governo.",
         "E": "O texto diz que o significado das palavras \"importa pouco\": a meta era o efeito emocional, não o entendimento."},
        "Para que serve a propaganda de um governo que chegou ao poder por um golpe e não faz eleições?",
        recs(78),
        [cl(HIS, HC, "Era Vargas", "Estado Novo: DIP, censura e propaganda"),
         cl(SOC, SC, "Indústria cultural e meios de comunicação", "Propaganda política e legitimação do poder")],
        "**Objetivo:** compreender a função da propaganda no Estado Novo.\n\n**O que facilita:** a citação de Goebbels (\"obter determinado efeito\").\n\n**O que dificulta:** B usa as palavras \"envolvimento das multidões\" do próprio texto, mas com sentido de participação política, que não existia."
        + inep(78),
        "Mostre cartazes e cartilhas do DIP e peça que a turma identifique as imagens e slogans usados para construir a figura de Vargas.",
        "A circulação de propaganda e desinformação nas redes digitais retoma o debate sobre o uso dos meios de comunicação para produzir efeito, e não informação.",
        recsp(78),
        fontes(78)),
    "79": mc(
        "Texto I (Moses Finley): Sólon foi designado \"legislador\" em Atenas, logo após 600 a.C., com poderes sem precedentes, porque a **exigência de redistribuição de terras e de cancelamento das dívidas** não podia mais ser bloqueada pela oligarquia. Texto II (Pedro Paulo Funari): a **Lei das Doze Tábuas** (c. 450 a.C.) tornou-se texto fundamental do direito romano; conhecer as \"regras do jogo\" favorece o homem comum e limita \"a hegemonia e o arbítrio dos poderosos\".\n\nA pergunta: qual é o ponto de convergência entre as duas realidades?",
        "Em Atenas e em Roma, a pressão dos mais pobres levou à criação de leis escritas e públicas, que limitaram o poder dos grandes proprietários e protegeram o homem comum. Nos dois casos, a **criação de normas coletivas diminuiu as desigualdades de tratamento**. Resposta **E**.",
        {"A": "As reformas de Sólon não instituíram a democracia (que veio depois, com Clístenes), e Roma não se tornou uma democracia.",
         "B": "As leis limitaram os poderosos, mas as aristocracias continuaram existindo e governando.",
         "C": "As sociedades ateniense e romana já existiam antes dessas leis.",
         "D": "Os conflitos entre ricos e pobres continuaram depois das leis."},
        "Nos dois textos, quem ganha com as leis escritas? E quem perde parte do poder?",
        recs(79),
        [cl(HIS, FOR, "Cidadania e democracia na Antiguidade", "Sólon e a Lei das Doze Tábuas"),
         cl(HIS, HC, "Grécia e Roma antigas", "Leis escritas e conflitos entre ricos e pobres")],
        "**Objetivo:** comparar processos históricos de Atenas e Roma.\n\n**O que facilita:** o Texto II diz explicitamente que as leis limitam o arbítrio dos poderosos.\n\n**O que dificulta:** A é muito atraente porque associa Grécia a democracia; B exagera o efeito das leis."
        + inep(79),
        "Peça que a turma reflita: por que é importante que as leis sejam escritas e públicas? Relacione com o princípio da publicidade das leis no Brasil (Diário Oficial).",
        "O acesso público às leis e às decisões do governo é garantido no Brasil pela Lei de Acesso à Informação (Lei 12.527/2011).",
        recsp(79),
        fontes(79)),
    "80": mc(
        "Texto de Ariovaldo Umbelino de Oliveira: \"Com a **Lei de Terras de 1850**, o acesso à terra só passou a ser possível **por meio da compra com pagamento em dinheiro**. Isso limitava, ou mesmo praticamente impedia, o acesso à terra para os trabalhadores escravos que conquistavam a liberdade.\"\n\nA pergunta: que processo esse fato legal acentuou?",
        "Se só quem tinha dinheiro podia comprar terra, ela ficou nas mãos dos que já eram ricos (fazendeiros), e ex-escravizados, imigrantes pobres e posseiros ficaram de fora. A lei acentuou a **concentração fundiária**. Resposta **C**.",
        {"A": "Reforma agrária é distribuir terras; a lei fez o contrário, dificultando o acesso.",
         "B": "A lei transformou a terra em mercadoria, mas o efeito destacado no texto é quem ficou sem terra, não a expansão do comércio.",
         "D": "A elite continuou rural e se fortaleceu como proprietária de terras.",
         "E": "A lei não trata de máquinas nem de técnicas de produção."},
        "Quem tinha dinheiro para comprar terra no Brasil de 1850? Quem não tinha?",
        recs(80),
        [cl(HIS, HC, "Brasil Império", "Lei de Terras de 1850 e concentração fundiária"),
         cl(GEO, EST, "Produção e transformação dos espaços agrários", "Origem histórica da estrutura fundiária brasileira")],
        "**Objetivo:** relacionar a Lei de Terras à concentração de terras no Brasil.\n\n**O que facilita:** o texto deixa claro que a lei excluía os pobres.\n\n**O que dificulta:** quase nada; B pode atrair quem pensa na terra como mercadoria."
        + inep(80),
        "Mostre dados recentes do Censo Agropecuário sobre a distribuição das terras e discuta a ligação com a Lei de Terras.",
        "Segundo o Censo Agropecuário do IBGE, cerca de 1% dos estabelecimentos rurais concentra quase metade da área ocupada pela agropecuária no país (Censo 2017).",
        recsp(80),
        fontes(80)),
    "81": mc(
        "Jornal *A Democracia* (16 set. 1945): há dois candidatos à presidência, Eduardo Gomes e Eurico Dutra, \"e um terceiro, o senhor Getúlio Vargas, que deve ser candidato de algum grupo político oculto, mas é também o candidato popular\". \"Porque há dois 'queremos': o 'queremos' dos que querem ver se continuam nas posições e o 'queremos' popular\". O povo parece gostar de Vargas \"porque ele é 'à moda da casa'\".\n\nA pergunta: como se caracterizou o movimento político mencionado?",
        "O \"queremos\" é o **Queremismo** (\"Queremos Getúlio\"), movimento de 1945 que pedia que Vargas continuasse no poder e conduzisse a Assembleia Constituinte (\"Constituinte com Getúlio\"). Ele buscava **a transição constitucional sob influência do governante**. Resposta **D**.",
        {"A": "O movimento girava em torno da figura de Vargas, não da participação dos partidos.",
         "B": "Os queremistas não defendiam manter a ditadura como estava, e sim uma nova Constituinte com Vargas à frente.",
         "C": "Os direitos trabalhistas eram bandeira do getulismo, mas o centro do Queremismo era a permanência de Vargas na transição.",
         "E": "Os sindicatos, sob o Estado Novo, eram controlados pelo governo; o movimento não buscava controle social sobre eles."},
        "\"Queremos\" o quê? Lembre o slogan de 1945: \"Queremos Getúlio\" e \"Constituinte com Getúlio\".",
        recs(81),
        [cl(HIS, HC, "Era Vargas", "Queremismo e o fim do Estado Novo (1945)"),
         cl(HIS, FOR, "A atuação dos grupos sociais e os grandes processos revolucionários do século XX", "Redemocratização de 1945")],
        "**Objetivo:** identificar o Queremismo e seu objetivo.\n\n**O que facilita:** a palavra \"queremos\" entre aspas.\n\n**O que dificulta:** B é tentadora, porque o movimento queria Vargas no poder; mas a proposta era uma Constituinte com ele, não a ditadura."
        + inep(81),
        "Peça que a turma compare os três candidatos de 1945 (Gomes, Dutra e o \"candidato\" Vargas) e pesquise quem venceu e com apoio de quem.",
        "O culto a lideranças personalistas e a disputa entre continuidade e alternância de poder seguem presentes na política latino-americana.",
        recsp(81),
        fontes(81)),
    "82": mc(
        "Crônica de Machado de Assis na *Gazeta de Notícias* (1892): \"O instituto popular [...] fez da figura do alferes Xavier o principal dos inconfidentes\". Os outros merecem estima, \"mas o que **se ofereceu a carregar com os pecadores de Israel**, o que chorou de alegria quando viu comutada a pena de morte dos seus companheiros [...], o enforcado, o esquartejado, o decapitado, esse tem de receber o prêmio na proporção do **martírio**, e ganhar por todos, visto que **pagou por todos**.\"\n\nA pergunta: na transição para a República, o que a narrativa machadiana associa?",
        "Machado descreve Tiradentes como Cristo: carrega os pecados dos outros, morre por todos, é mártir. Ao mesmo tempo, explica por que ele virou o grande herói nacional que a República estava construindo. A crônica associa **redenção cristã e cultura cívica**. Resposta **A**.",
        {"B": "Tiradentes não é tratado como santo de devoção, e não há radicalismo militar no texto.",
         "C": "\"Pecadores de Israel\" é imagem bíblica cristã, não apologia aos protestantes; e o tom não é ufanista.",
         "D": "Há ideia de sacrifício, mas não de tradição messiânica popular nem de regionalismo.",
         "E": "Não há representação da Igreja nem dogmatismo ideológico."},
        "Quem, na tradição cristã, \"pagou por todos\" e carregou os pecados da humanidade? Por que comparar Tiradentes a ele em 1892?",
        recs(82),
        [cl(HIS, HC, "Brasil República (1889-1930)", "Construção de Tiradentes como herói republicano"),
         cl(HIS, HC, "Historiografia e fontes históricas", "Crônica de Machado de Assis como fonte")],
        "**Objetivo:** reconhecer a construção do mito de Tiradentes na República.\n\n**O que facilita:** as imagens cristãs (\"pecadores\", \"martírio\", \"pagou por todos\").\n\n**O que dificulta:** \"cultura cívica\" é termo abstrato; o aluno precisa ligar o texto à criação de heróis nacionais."
        + inep(82),
        "Mostre a pintura *Tiradentes esquartejado*, de Pedro Américo (1893), e compare com imagens de Cristo crucificado.",
        "O 21 de abril, feriado nacional dedicado a Tiradentes, foi instituído no início da República, quando ele virou símbolo do novo regime.",
        recsp(82),
        fontes(82)),
    "83": mc(
        "Texto de José de Souza Martins: antes do golpe de 1964, documentos dos bispos indicavam que o desenvolvimento econômico capitalista, com justa distribuição da riqueza, **resolveria a miséria rural e, consequentemente, suprimiria a possibilidade do proselitismo e da expansão comunista entre os camponeses**. Por isso o golpe foi acolhido pela Igreja.\n\nA pergunta: em que entendimento da hierarquia católica se fundamentou esse posicionamento?",
        "Para os bispos, os camponeses pobres eram mais vulneráveis à pregação comunista: a miséria abria espaço para a doutrinação. Combater a pobreza era, então, também combater o comunismo. O entendimento é que **a manipulação ideológica é favorecida pela privação material**. Resposta **E**.",
        {"A": "Os bispos defendiam o desenvolvimento capitalista; não viam o livre mercado como causa da luta de classes.",
         "B": "O texto não fala de oligarquias limitadas pelo Exército.",
         "C": "Os bispos queriam acabar com a miséria rural; não viam o atraso como benefício.",
         "D": "O texto não trata do domínio do empresariado sobre a política."},
        "Segundo os bispos, por que os camponeses pobres poderiam aderir ao comunismo? O que tiraria essa possibilidade?",
        recs(83),
        [cl(HIS, HC, "Ditadura militar (1964-1985)", "Igreja Católica e o golpe de 1964"),
         cl(HIS, HC, "República populista (1945-1964)", "Anticomunismo e questão agrária antes de 1964")],
        "**Objetivo:** compreender os argumentos da Igreja ao apoiar o golpe de 1964.\n\n**O que facilita:** o texto liga miséria e comunismo.\n\n**O que dificulta:** \"proselitismo\" (esforço para converter pessoas a uma ideia) é palavra difícil, e o enunciado lembra que houve divergências no clero."
        + inep(83),
        "Peça que a turma pesquise as Marchas da Família com Deus pela Liberdade (1964) e, depois, a atuação de setores da Igreja contra a tortura nos anos 1970.",
        "A Comissão Nacional da Verdade (2012-2014) teve um grupo de trabalho dedicado ao papel das igrejas durante a ditadura, que tratou tanto do apoio quanto da resistência de religiosos.",
        recsp(83),
        fontes(83)),
    "84": mc(
        "Texto de Denilson Vitale sobre Jürgen Habermas: a democracia, para ele, tem uma dimensão **procedimental, calcada no discurso e na deliberação**. A legitimidade exige que as decisões políticas ocorram **a partir de uma ampla discussão pública**, para só então decidir. O caráter deliberativo é um processo coletivo de ponderação e análise, permeado pelo discurso, que antecede a decisão.\n\nA pergunta: segundo o texto, que condição permite que a democracia de Habermas favoreça a inclusão social?",
        "Para Habermas, uma decisão só é legítima se antes houver discussão pública, em que todos possam apresentar argumentos e ser ouvidos. A condição é o **debate livre e racional entre cidadãos e Estado**. Resposta **B**.",
        {"A": "Votar diretamente de tempos em tempos (como em plebiscitos) não garante a discussão prévia que Habermas exige.",
         "C": "Diálogo só entre os poderes deixa de fora os cidadãos, que são o centro da deliberação.",
         "D": "Eleições com mandatos são parte da democracia representativa, mas o texto destaca o debate antes da decisão, não a escolha de líderes.",
         "E": "Dar o controle só aos \"mais esclarecidos\" exclui os demais, o contrário de inclusão."},
        "Procure no texto as palavras \"discurso\", \"discussão pública\" e \"deliberação\". Qual alternativa fala disso?",
        recs(84),
        [cl(FIL, FC, "Filosofia contemporânea", "Habermas e a democracia deliberativa"),
         cl(FIL, FC, "Filosofia política", "Legitimidade democrática pelo debate público")],
        "**Objetivo:** identificar o núcleo da democracia deliberativa de Habermas.\n\n**O que facilita:** o texto repete a ideia de discussão antes da decisão.\n\n**O que dificulta:** A e D descrevem mecanismos democráticos reais, mas que não são o que o texto destaca."
        + inep(84)
        + sem_fonte("pelo texto: a legitimidade vem de \"ampla discussão pública\" e de um processo \"permeado pelo discurso\" antes da decisão, o que corresponde a debate livre e racional",
                    "pela inclusão: C exclui os cidadãos, E exclui os menos instruídos, e A e D tratam de voto, não de deliberação; só B inclui todos na discussão",
                    "B", abre="há resolução publicada desta questão (Descomplica, nos recursos), que aponta a mesma letra."),
        "Organize uma assembleia na sala sobre um problema real da escola, com regras de fala iguais para todos, e só depois uma votação. Discuta como o debate mudou as opiniões.",
        "Audiências e consultas públicas, orçamentos participativos e conselhos de políticas públicas são exemplos de práticas deliberativas no Brasil.",
        recsp(84),
        fontes(84)),
    "85": mc(
        "Texto de Kant (*Fundamentação da metafísica dos costumes*): uma pessoa precisa de dinheiro emprestado, sabe que não poderá pagar, mas sabe também que ninguém lhe emprestará se não prometer pagar. Sente a tentação, mas pergunta a si mesma se isso não é contrário ao dever. Se decidir fazê-lo, a **máxima** da ação seria: \"quando julgo estar em apuros de dinheiro, vou pedi-lo emprestado e prometo pagá-lo, embora saiba que tal nunca sucederá\".\n\nA pergunta: de acordo com a moral kantiana, o que representa a \"falsa promessa\"?",
        "Kant pede que se teste a regra da ação: e se todos agissem assim? Se todos fizessem falsas promessas, ninguém mais acreditaria em promessas, e a própria regra perderia o sentido. Logo, ela não pode valer para todos (imperativo categórico). A falsa promessa **opõe-se ao princípio de que toda ação possa valer como norma universal**. Resposta **C**.",
        {"A": "Aceitação por todos a partir de discussão participativa é a ética do discurso de Habermas, não de Kant.",
         "B": "Preservar a vida futura na Terra é o princípio da responsabilidade de Hans Jonas.",
         "D": "\"Os fins justificam os meios\" é a ideia associada a Maquiavel; Kant a rejeita.",
         "E": "Buscar a maior felicidade dos envolvidos é o utilitarismo (Bentham, Mill), que Kant não adota."},
        "Imagine que todo mundo passasse a fazer promessas falsas. O que aconteceria com as promessas?",
        recs(85),
        [cl(FIL, FC, "Ética e moral", "Imperativo categórico de Kant: universalização da máxima"),
         cl(FIL, FC, "Filosofia moderna", "Ética do dever (deontologia) x consequencialismo")],
        "**Objetivo:** aplicar o imperativo categórico a um exemplo.\n\n**O que facilita:** o exemplo é o mais famoso de Kant.\n\n**O que dificulta:** as alternativas trazem princípios de outros filósofos; é preciso reconhecer cada um."
        + inep(85)
        + sem_fonte("aplicando o teste kantiano: universalizada, a máxima da falsa promessa destrói a própria prática de prometer, logo não pode valer como lei universal",
                    "por eliminação de autores: A é Habermas, B é Hans Jonas, D é a máxima atribuída a Maquiavel e E é o utilitarismo; só C é Kant",
                    "C", abre="há resolução publicada desta questão (Descomplica, nos recursos), que aponta a mesma letra."),
        "Peça que a turma escreva máximas de ações do dia a dia (\"furar a fila quando estou com pressa\") e aplique o teste da universalização.",
        "Debates sobre honestidade em contratos e sobre \"pequenas mentiras\" no ambiente digital (avaliações falsas, perfis falsos) retomam o problema kantiano da falsa promessa.",
        recsp(85),
        fontes(85)),
}

salvar(PROVA, F)

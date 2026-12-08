#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D1_CD1"
POR, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
TX = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
PA = "Produção e recepção de textos artísticos"
PC = "Estudo das práticas corporais"
DIG = "Estudo dos gêneros digitais"
GRA = "Gramática da língua portuguesa (complemento)"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
K = "https://old.kuadro.com.br/gabarito/enem%20ppl/2021/portugues/"


def kq(chave, caminho, desc):
    novo(chave, f"ENEM PPL 2021: {desc}, resolução comentada (Kuadro)", K + caminho, "comentario")
    return K + caminho


u16 = kq("k16", "enem-ppl-2021-texto-i-artista-efignia-ramos-rolim-/72309", "a artista Efigênia Ramos Rolim")
u17 = kq("k17", "enem-ppl-2021-texto-i-tohaku-h-floresta-de-pinheir/72310", "Floresta de pinheiros, de Hasegawa Tohaku")
u18 = kq("k18", "enem-ppl-2021-harpa-construda-entre-os-sculos-xix-/72311", "harpa congolesa Mangbetu")
u19 = kq("k19", "enem-ppl-2021-texto-i-para-que-seja-caracterizada-/72312", "bullying nas aulas de educação física")
u20 = kq("k20", "enem-ppl-2021-o-esporte-moderno-como-o-futebol-des/72331", "o esporte moderno e o futebol")
u21 = kq("k21", "enem-2021-a-prtica-de-jogos-esportes-lutas-danas-e/72332", "práticas corporais e saúde (PCN)")
u22 = kq("k22", "enem-2021-texto-i-o-usufruto-de-jogos-eletrnicos-v/72333", "jogos eletrônicos e exergames")
u23 = kq("k23", "enem-ppl-2021-descobrimento-abancado-escrivaninha-/72334", "poema Descobrimento, de Mário de Andrade")
u24 = kq("k24", "enem-ppl-2021-letramento-entra-em-cena-houve-uma-s/72335", "Letramento entra em cena")
u25 = kq("k25", "enem-ppl-2021-na-tarefa-diria-de-fazer-jornalismo-/72336", "coluna do ombudsman do jornal O Povo")
SHO = "https://en.wikipedia.org/wiki/Sh%C5%8Drin-zu_by%C5%8Dbu"
novo("shorin", "Shōrin-zu byōbu (Floresta de pinheiros), de Hasegawa Tōhaku (Wikipédia, em inglês)", SHO, "wikipedia")
CG = "https://www.culturagenial.com/poemas-de-mario-de-andrade/"
novo("cgmario", "12 poemas de Mário de Andrade (com explicação) (Cultura Genial)", CG, "artigo")

F = {
    "16": mc(
        "**Texto I:** foto da artista **Efigênia Ramos Rolim** vestindo uma de suas criações: coroa de flores, óculos enfeitados, colares, tudo feito de materiais reaproveitados. **Texto II:** conhecida como a **\"Rainha do Papel de Bala\"**, ela usa o **lixo como matéria-prima** para criar roupas, carrinhos e personagens fantásticos de material reciclado; já expôs ao lado de Arthur Bispo do Rosário e recebeu a Ordem do Mérito Cultural.\n\nA pergunta: as peças da artista, ao serem vestidas, se destacam por quê?",
        "O Texto II diz que ela faz arte \"usando o lixo como matéria-prima\", e a foto mostra o resultado: papel de bala e outros restos viram coroa, óculos e colares. As peças **dão sentido estético a materiais do cotidiano descartados** pela sociedade de consumo. Resposta **E**.",
        {"A": "Nada indica ironia com desfiles ou roupas de grife; o texto fala de um \"olhar fantástico do cotidiano\".",
         "B": "O texto não fala de admiração pela moda nem de limites financeiros da artista.",
         "C": "A idade da artista aparece na foto, mas a obra não trata da condição financeira dos idosos.",
         "D": "O lixo é matéria-prima da obra, não tema de crítica às comunidades vizinhas de aterros."},
        "Em questões de arte, ligue **o material** usado ao **sentido** da obra: lixo transformado em beleza.",
        [rec("k16", "correta", "Kuadro")],
        [cl(ART, PA, "Artes Visuais", "Arte com materiais reciclados: Efigênia Ramos Rolim"),
         cl(ART, PA, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte popular e reaproveitamento de resíduos")],
        "**Objetivo:** reconhecer o sentido estético da arte feita com materiais descartados.\n\n**O que facilita:** o Texto II diz explicitamente \"usando o lixo como matéria-prima\".\n\n**O que dificulta:** quase nada; questão facílima.\n\n**Dados do INEP:** habilidade H13 (analisar as diversas produções artísticas como meio de explicar diferentes culturas, padrões de beleza e preconceitos); facílima (cerca de 490 pontos).",
        "Mostre também obras de Arthur Bispo do Rosário e de Vik Muniz (*Lixo extraordinário*). Proponha que os alunos criem um adereço com embalagens descartadas e escrevam uma legenda explicando a escolha dos materiais.",
        "A arte com resíduos dialoga com o debate sobre consumo e economia circular, presente nas conferências do clima e nas políticas de coleta seletiva.",
        recp("k16"),
        (u16,)),
    "17": mc(
        "**Texto I:** *Floresta de pinheiros* (1595), de Hasegawa Tohaku: pintura a **nanquim** sobre papel, com pinheiros que surgem e somem na **névoa**, deixando grandes **espaços vazios**. **Texto II:** o **zen** valoriza a **autoconfiança e a meditação**, rejeitando estudos das escrituras e rituais complicados; sua simplicidade e autodisciplina atraíram os samurais.\n\nA pergunta: como a obra expressa influências do zen-budismo?",
        "O zen valoriza a **meditação** e a **simplicidade**. A pintura usa poucos elementos (tinta preta, árvores esfumaçadas, muito espaço em branco), o que convida o espectador a **contemplar** em silêncio. A obra cria **uma atmosfera propícia à contemplação**. Resposta **B**.",
        {"A": "A obra é o oposto de uma cena completa: as árvores aparecem e somem na névoa, e o vazio domina.",
         "C": "Os samurais aparecem no Texto II como público atraído pelo zen, mas a pintura mostra uma floresta, não valores guerreiros.",
         "D": "Nada no texto diz que a obra rompeu com padrões estéticos da época.",
         "E": "A obra representa uma floresta, não templos ou espaços de culto."},
        "Relacione a **palavra-chave do Texto II** (meditação, simplicidade) com o **que se vê na imagem** (vazio, névoa).",
        [rec("k17", "correta", "Kuadro"), rec("shorin", "analise", "Wikipédia")],
        [cl(ART, PA, "Artes Visuais", "Pintura japonesa a nanquim e estética zen"),
         cl(ART, PA, "Conteúdos estruturantes das linguagens artísticas", "Espaço vazio e névoa como recurso de composição")],
        "**Objetivo:** relacionar procedimentos de uma obra visual a uma concepção filosófico-religiosa.\n\n**O que facilita:** o Texto II menciona meditação.\n\n**O que dificulta:** a imagem é pouco nítida na prova, e a menção aos samurais leva alguns alunos a C.\n\n**Dados do INEP:** habilidade H13 (analisar as diversas produções artísticas como meio de explicar diferentes culturas); difícil (cerca de 623 pontos).",
        "Projete a obra em tamanho grande e peça um minuto de observação em silêncio. Depois, discuta o conceito japonês de *ma* (o espaço vazio que tem sentido) e compare com uma pintura ocidental cheia de detalhes.",
        "A estética japonesa do vazio e da simplicidade influencia hoje o design, a arquitetura e até a moda do minimalismo.",
        recp("k17", "shorin"),
        (u17, SHO)),
    "18": mc(
        "Fotografia de uma **harpa** feita entre os séculos XIX e XX pelo povo **Mangbetu**, na atual República Democrática do Congo. O corpo do instrumento é de madeira esculpida e dele saem **cordas** presas a um braço.\n\nA pergunta: com qual instrumento a classificação acústica da harpa tem correspondência?",
        "A classificação acústica agrupa os instrumentos pela **forma como produzem som**. A harpa produz som por **cordas vibrantes**: é um **cordofone**. O berimbau também é cordofone: o som vem do arame (corda) esticado e percutido. Resposta **A**.",
        {"B": "A matriz africana é comum, mas isso é origem cultural, não classificação acústica; o agogô é um idiofone (o próprio metal vibra).",
         "C": "O atabaque é membranofone (pele esticada); a harpa não tem pele como fonte sonora.",
         "D": "O material (madeira) não define a classificação; o reco-reco é idiofone raspado.",
         "E": "O xilofone é idiofone (lâminas percutidas), e estar em várias culturas não é critério acústico."},
        "Classificação acústica: **cordofones** (cordas), **membranofones** (pele), **idiofones** (o próprio corpo vibra), **aerofones** (ar).",
        [rec("k18", "correta", "Kuadro")],
        [cl(ART, PA, "Música", "Classificação dos instrumentos: cordofones (harpa e berimbau)"),
         cl(ART, PA, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Instrumentos de matriz africana")],
        "**Objetivo:** aplicar a classificação acústica dos instrumentos musicais.\n\n**O que facilita:** as cordas são visíveis na foto e o berimbau é familiar.\n\n**O que dificulta:** os distratores usam critérios que não são acústicos (origem, material, presença cultural).\n\n**Dados do INEP:** habilidade H12 (reconhecer diferentes funções da arte, do trabalho da produção dos artistas em seus meios culturais); facílima (cerca de 478 pontos).",
        "Leve (ou mostre em vídeo) berimbau, atabaque, agogô e um violão, e peça que os alunos classifiquem cada um pela fonte sonora. Depois, incluam a harpa Mangbetu.",
        "O berimbau, central na capoeira (reconhecida pela UNESCO como patrimônio cultural imaterial da humanidade), mostra a presença viva de instrumentos de matriz africana no Brasil.",
        recp("k18"),
        (u18,)),
    "19": mc(
        "**Texto I:** para ser **bullying**, e não agressão ocasional, a ação precisa ser **agressiva e intencional**, **repetitiva** e marcada por **desigualdade de poder** (física ou social) entre agressor e vítima. **Texto II:** charge com várias bolas (futebol, vôlei, tênis, golfe) rindo de uma **bola oval** de futebol americano, que chora: \"Hihihi! Olha só. Uma bola oval!!!\".\n\nA pergunta: de que resulta o bullying nas aulas de educação física, segundo os textos?",
        "A charge mostra o grupo zombando de quem é **diferente** (a bola oval). Junto com o Texto I (agressão repetida e intencional), entende-se que o bullying nas aulas de educação física vem de **atitudes constantes de desrespeito à diversidade** nas práticas corporais: quem tem corpo, jeito ou habilidade diferente vira alvo. Resposta **A**.",
        {"B": "Lesões em jogos de contato podem ser acidentais; o Texto I exige intenção e repetição, e a charge mostra zombaria, não lesão.",
         "C": "A charge não mostra disputa por posições no time.",
         "D": "Não há referência a meninos e meninas; a diferença mostrada é de forma.",
         "E": "Incluir alunos menos habilidosos é uma prática **contra** o bullying, não sua causa."},
        "Na charge, pergunte: **quem ri de quem, e por quê?** A bola oval é alvo por ser diferente.",
        [rec("k19", "correta", "Kuadro")],
        [cl(EF, PC, "práticas corporais e autonomia", "Bullying e respeito à diversidade nas aulas de educação física"),
         cl(POR, TX, LEIT, "Relação entre texto informativo e charge")],
        "**Objetivo:** relacionar o conceito de bullying a uma charge sobre a diversidade nas práticas corporais.\n\n**O que facilita:** a charge é clara (todos riem da única bola diferente).\n\n**O que dificulta:** B usa a palavra \"agressivos\", que lembra o Texto I.\n\n**Dados do INEP:** habilidade H9 (reconhecer as manifestações corporais de movimento como originárias de necessidades cotidianas de um grupo social); fácil (cerca de 548 pontos).",
        "Discuta com a turma situações das aulas de educação física (escolha de times, apelidos) que podem virar bullying, e combine regras coletivas para evitá-las.",
        "A Lei 14.811/2024 incluiu o bullying e o cyberbullying no Código Penal, e a Lei 13.185/2015 já instituía o programa de combate à intimidação sistemática nas escolas.",
        recp("k19"),
        (u19,)),
    "20": mc(
        "Texto de H. E. Paula: o **esporte moderno**, como o futebol, se desenvolve com base nos princípios da sociedade capitalista industrializada; é instância do **poder econômico e político**, instrumento de **manutenção da ordem** e de comunicação com as massas.\n\nA pergunta: como jogadores e jogadoras podem transformar as ordens esportiva e social, exercendo sua criatividade?",
        "Se o esporte serve para **manter a ordem vigente**, transformá-lo exige o contrário: usar a visibilidade do esporte para **questionar**. Jogadores que **expressam criticamente suas opiniões** sobre o futebol (e a sociedade) deixam de ser só peças da engrenagem. Resposta **E**.",
        {"A": "Competir é justamente a lógica do esporte moderno descrita no texto; não transforma nada.",
         "B": "O futebol já é visto como \"esporte do povo\"; e o texto mostra que essa popularidade pode servir à \"manobra das massas\".",
         "C": "Profissionalizar o desempenho reforça o modelo capitalista do esporte, não o transforma.",
         "D": "Produzir materiais esportivos não tem relação com transformar as ordens esportiva e social."},
        "Se o texto diz que algo **mantém a ordem**, a transformação virá do **pensamento crítico**, não de mais do mesmo.",
        [rec("k20", "correta", "Kuadro")],
        [cl(EF, PC, "o esporte", "Esporte moderno, poder econômico e atuação crítica de atletas"),
         cl(EF, PC, "possibilidades de vivência crítica e emancipada do lazer", "O atleta como agente de transformação social")],
        "**Objetivo:** compreender o esporte como fenômeno social e político.\n\n**O que facilita:** a palavra \"transformadores\" no enunciado contrasta com \"manutenção da ordem\" no texto.\n\n**O que dificulta:** B soa positiva e popular.\n\n**Dados do INEP:** habilidade H9 (reconhecer as manifestações corporais de movimento como originárias de necessidades cotidianas de um grupo social); fácil (cerca de 556 pontos).",
        "Apresente casos como a Democracia Corinthiana (Sócrates, anos 1980) e atletas que se posicionaram contra o racismo. Peça que os alunos debatam se atletas devem se manifestar politicamente.",
        "Manifestações de jogadores contra o racismo, por igualdade salarial no futebol feminino e sobre direitos humanos em sedes de Copas continuam frequentes.",
        recp("k20"),
        (u20,)),
    "21": mc(
        "Trecho dos **Parâmetros Curriculares Nacionais**: no senso comum, praticar jogos, esportes, lutas, danças e ginásticas é **sinônimo de saúde**. Essa relação de **causa e efeito linear e incondicional** é explorada pela indústria cultural, do lazer e da saúde, que reforça valores \"no mínimo contestáveis\" de dieta, forma física e corpos ideais.\n\nA pergunta: que compreensão de saúde o texto demonstra?",
        "O texto **critica** a ideia de que \"exercício = saúde\" de forma automática. Se essa relação linear é contestável, a saúde depende de **muitos fatores** (sociais, emocionais, alimentares, de acesso, além do exercício). É a **complexidade dos diversos fatores para sua manutenção**. Resposta **B**.",
        {"A": "É exatamente a visão do senso comum que o texto critica.",
         "C": "Ginástica como sinônimo de sucesso e bem-estar é outra forma da relação linear criticada.",
         "D": "O texto não fala de superação de limites.",
         "E": "Dieta e padrão corporal hegemônico são valores que o texto chama de \"contestáveis\"."},
        "Quando o texto chama uma ideia de **senso comum** e de **contestável**, a resposta é a visão oposta: aqui, a saúde como algo complexo.",
        [rec("k21", "correta", "Kuadro")],
        [cl(EF, PC, "exercício físico e saúde", "Crítica à relação linear entre exercício e saúde"),
         cl(EF, PC, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Indústria cultural e modelos de corpo ideal")],
        "**Objetivo:** reconhecer uma concepção ampliada de saúde.\n\n**O que facilita:** o texto é curto e o tom crítico é claro.\n\n**O que dificulta:** quatro das cinco alternativas repetem o senso comum; quem não percebe a crítica marca A.\n\n**Dados do INEP:** habilidade H10 (reconhecer a necessidade de transformação de hábitos corporais em função das necessidades cinestésicas); difícil (cerca de 663 pontos).",
        "Peça que os alunos listem tudo o que influencia a saúde de uma pessoa (sono, alimentação, renda, saneamento, lazer, estresse) e comparem com o que as propagandas de academia prometem.",
        "A Organização Mundial da Saúde define saúde como bem-estar físico, mental e social, e o debate sobre padrões corporais nas redes sociais segue intenso.",
        recp("k21"),
        (u21,)),
    "22": mc(
        "**Texto I:** o uso de jogos eletrônicos pode virar **comportamento desadaptativo** quando há excesso e o sujeito perde o controle da frequência e do tempo. **Texto II:** a literatura sobre **exergames** (jogos com movimento) e educação destaca seu potencial para a saúde física, a participação social, o desempenho escolar e as habilidades motoras.\n\nA pergunta: apesar de verem os jogos de forma diferente, o que os dois textos abordam?",
        "O Texto I mostra um efeito **negativo** do jogo sobre a pessoa (vício); o Texto II mostra efeitos **positivos** (saúde, habilidades). Em ambos, o tema é **o que o jogo faz com o indivíduo**: a **relação do jogo com o indivíduo**. Resposta **B**.",
        {"A": "A doença só aparece no Texto I.",
         "C": "O controle do tempo de uso só aparece no Texto I.",
         "D": "Treinamento de práticas esportivas só aparece no Texto II.",
         "E": "Envolvimento em atividades sociais só aparece no Texto II."},
        "\"Ponto comum\" entre textos com visões **opostas** costuma ser algo **amplo**: o tema, não a opinião.",
        [rec("k22", "correta", "Kuadro")],
        [cl(EF, PC, "os jogos", "Jogos eletrônicos: dependência e exergames"),
         cl(POR, DIG, "a função social das novas tecnologias", "Visões contrastantes sobre jogos eletrônicos")],
        "**Objetivo:** identificar o tema comum a textos com posições diferentes.\n\n**O que facilita:** cada distrator vale só para um dos textos, o que permite eliminá-los.\n\n**O que dificulta:** quase nada; questão facílima.\n\n**Dados do INEP:** habilidade H11 (reconhecer a linguagem corporal como meio de interação social); facílima (cerca de 494 pontos).",
        "Monte um debate: metade da turma defende os jogos eletrônicos, metade aponta riscos. No fim, peçam juntos uma regra de uso equilibrado.",
        "A OMS incluiu o \"distúrbio de jogo\" na Classificação Internacional de Doenças (CID-11), e os e-sports cresceram como competição profissional, o que mantém o tema em debate.",
        recp("k22"),
        (u22,)),
    "23": mc(
        "Poema **\"Descobrimento\"**, de Mário de Andrade. Sentado à escrivaninha em sua casa de São Paulo, na rua Lopes Chaves, o eu lírico sente de repente um **\"friúme por dentro\"**: lembra que lá no **norte**, muito longe, um homem pálido e magro, que passou o dia \"fazendo uma pele com a borracha\" (um **seringueiro**), acabou de se deitar. E conclui: **\"Esse homem é brasileiro que nem eu...\"**.\n\nA pergunta: como o poema revisita de forma irônica o tema do nacionalismo?",
        "O título lembra o \"descobrimento\" do Brasil, mas aqui quem descobre o país é um paulistano que percebe, comovido, que um seringueiro **a milhares de quilômetros** é tão brasileiro quanto ele. O poema **problematiza a relação entre distância geográfica e construção da nacionalidade**: o que une pessoas tão distantes e diferentes numa mesma nação? Resposta **C**.",
        {"A": "O seringueiro é descrito com empatia (pálido, magro, cansado do trabalho), não por estereótipos depreciativos.",
         "B": "A vida do seringueiro não é idealizada: ele é pálido, magro e exausto da \"borracha do dia\".",
         "D": "O poema não questiona a participação da cultura local na identidade nacional; ao contrário, afirma o vínculo (\"brasileiro que nem eu\").",
         "E": "A inquietação (\"friúme\", \"trêmulo\") leva ao reconhecimento do outro como igual, não a uma rejeição das diferenças."},
        "Releia o título e o último verso juntos: **\"Descobrimento\"** + \"brasileiro que nem eu\". O que o eu lírico descobre?",
        [rec("k23", "correta", "Kuadro"), rec("cgmario", "analise", "Cultura Genial")],
        [cl(POR, LIT, "processos de formação literária e de formação nacional", "Modernismo e nacionalismo crítico em Descobrimento, de Mário de Andrade"),
         cl(POR, LIT, "relações entre a dialética cosmopolitismo/localismo e a produção literária nacional", "O paulistano e o seringueiro do Norte")],
        "**Objetivo:** interpretar a releitura modernista do nacionalismo.\n\n**O que facilita:** o último verso explicita o tema.\n\n**O que dificulta:** foi uma das questões mais difíceis da prova. A palavra \"irônica\" no enunciado leva o aluno a procurar uma crítica negativa (A, D, E). A ironia está no título: o \"descobrimento\" do Brasil é feito de dentro, por um brasileiro que \"descobre\" outro brasileiro.\n\n**Dados do INEP:** habilidade H17 (reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional); dificílima (cerca de 685 pontos).",
        "Mostre num mapa a distância entre São Paulo e o Acre e conte a história do ciclo da borracha (com o professor de História). Depois, peça que os alunos escrevam um \"Descobrimento\" sobre um trabalhador de outra região do país.",
        "A distância entre centros urbanos e a Amazônia segue no debate sobre desmatamento, populações extrativistas e povos da floresta; Chico Mendes, seringueiro do Acre, tornou-se símbolo dessa luta.",
        recp("k23", "cgmario"),
        (u23, CG)),
    "24": mc(
        "Texto da revista *Educação*: **\"Letramento entra em cena\"**. A partir dos anos 1980, deixou-se de lado a divisão simples entre alfabetizados (que codificam e decodificam) e analfabetos. O **letramento** associa escrita e leitura a **práticas sociais que tenham sentido** para quem as usa, com vários níveis de domínio.\n\nA pergunta: para que o cidadão entre de fato no mundo da escrita, o que a escola deve possibilitar?",
        "Pelo texto, não basta codificar e decodificar: o letramento exige usar a leitura e a escrita em práticas sociais **com sentido**. A escola deve dar condições para o aluno **dar sentido ao que é lido**. Resposta **A**.",
        {"B": "Decodificar é a definição antiga de alfabetizado, justamente a que o letramento supera.",
         "C": "A expressão oral não é o foco do conceito de letramento apresentado.",
         "D": "Assinar o nome é o nível mínimo de alfabetização, longe da ideia de letramento.",
         "E": "Soletrar é habilidade de decodificação, não de uso social da escrita."},
        "**Alfabetização** = decifrar o código. **Letramento** = usar a leitura e a escrita com sentido, na vida social.",
        [rec("k24", "correta", "Kuadro")],
        [cl(POR, TX, LEIT, "Conceito de letramento e práticas sociais de leitura"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Diferença entre alfabetização e letramento")],
        "**Objetivo:** compreender o conceito de letramento.\n\n**O que facilita:** o texto define o termo com clareza.\n\n**O que dificulta:** quase nada; questão facílima. Os distratores são todos habilidades de decodificação.\n\n**Dados do INEP:** habilidade H2 (recorrer aos conhecimentos sobre as linguagens dos sistemas de comunicação e informação para resolver problemas sociais); facílima (cerca de 489 pontos).",
        "Peça que os alunos listem textos que leem numa semana (bula, boleto, mensagem, contrato) e discutam o que é preciso, além de saber ler, para entender cada um.",
        "Pesquisas como o Indicador de Alfabetismo Funcional (Inaf) mostram que uma parcela grande da população brasileira lê mas tem dificuldade de compreender textos do dia a dia.",
        recp("k24"),
        (u24,)),
    "25": mc(
        "Coluna do **ombudsman** do jornal *O Povo* (profissional que, de forma independente, critica o próprio jornal e responde aos leitores). Um leitor tem apontado **títulos ambíguos**, como \"Justiça suspende processo por homicídio de acidente em Mariana\" (o acidente matou ou morreu?), e sugeriu outra redação. O colunista escreve: **\"Entendo que a insistência do leitor... é uma maneira de cobrar mais atenção\"** e **\"É nossa obrigação, como jornalistas, oferecer títulos precisos\"**.\n\nA pergunta: que trechos ratificam o papel do ombudsman?",
        "O papel do ombudsman é **avaliar criticamente** o jornal e **dar resposta** ao leitor. Em \"Entendo que a insistência...\", ele dá **sua avaliação** da queixa e a acolhe; em \"É nossa obrigação, como jornalistas...\", ele **critica o próprio jornal** e assume a responsabilidade. Resposta **B**.",
        {"A": "O primeiro trecho é a fala do **leitor**; o segundo só localiza a publicação.",
         "C": "O primeiro é uma frase genérica sobre jornalismo; o segundo é a sugestão do **leitor**.",
         "D": "Os dois trechos relatam o que o leitor fez, sem mostrar a avaliação do ombudsman.",
         "E": "As duas perguntas são do **leitor**, não do ombudsman."},
        "Separe as **vozes** do texto: o que é do leitor (entre aspas) e o que é do colunista (\"Entendo\", \"nossa obrigação\").",
        [rec("k25", "correta", "Kuadro")],
        [cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "O ombudsman: crítica independente e resposta ao leitor"),
         cl(POR, GRA, "Semântica e sentido das palavras", "Ambiguidade em títulos de jornal")],
        "**Objetivo:** reconhecer marcas linguísticas do papel social de quem escreve.\n\n**O que facilita:** os trechos em 1ª pessoa (\"Entendo\", \"nossa\") são do colunista.\n\n**O que dificulta:** A, C e E citam trechos do leitor, e quem não separa as vozes se confunde.\n\n**Dados do INEP:** habilidade H3 (relacionar informações geradas nos sistemas de comunicação e informação, considerando a função social desses sistemas); difícil (cerca de 636 pontos).",
        "Traga manchetes ambíguas reais e peça que os alunos as reescrevam sem ambiguidade. Depois, que escrevam uma resposta como se fossem o ombudsman do jornal da escola.",
        "A desconfiança no jornalismo e a desinformação aumentaram a cobrança por transparência; alguns veículos mantêm ombudsman ou ouvidoria para responder aos leitores.",
        recp("k25"),
        (u25,)),
}

salvar(PROVA, F)

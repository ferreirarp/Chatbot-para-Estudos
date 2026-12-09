#!/usr/bin/env python3
"""ENEM 2018, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, salvar
from r2018reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
FUN = "Funções da linguagem e comunicação (complemento)"
PC = "Estudo das práticas corporais"
ARV = "Produção e recepção de textos artísticos"
TXT = "Estudo do texto"

F = {
    "6": mc(
        "Notícia do site da ONU: nos 70 anos da Declaração Universal dos Direitos Humanos, a diretora-geral da Unesco, Audrey Azoulay, lembra que \"o ódio, a discriminação e a violência permanecem vivos\", cita a Agenda 2030 e afirma que \"os direitos humanos devem ser o alicerce para todo o progresso\". O último parágrafo diz que, segundo ela, **esse processo precisa começar o quanto antes nas carteiras das escolas**, e que a Unesco lidera a educação em direitos humanos para que meninas e meninos conheçam seus direitos e os dos outros.\n\nA pergunta: que estratégia ela aponta para atingir esse fim?",
        "A estratégia está no fim do texto: começar \"nas carteiras das escolas\", com educação em direitos humanos para crianças. Isso é a **discussão desse tema desde a educação básica**. Resposta **C**.",
        {"A": "A Agenda 2030 é citada como promessa (\"não deixar ninguém para trás\"), não como a estratégia proposta pela diretora.",
         "B": "Extinguir a intolerância é um objetivo desejável, não o meio para alcançá-lo.",
         "D": "\"Conquistas para todos os povos\" é uma expressão da própria Declaração de 1948, citada como histórico.",
         "E": "Promover a dignidade em todos os lugares foi o propósito da humanidade ao fim da Segunda Guerra, não a estratégia atual."},
        "A pergunta pede o **meio** (estratégia), não a finalidade. Procure no texto onde aparece \"esse processo precisa começar...\".",
        recs(6, "A"),
        [cl(LP, ARG, "organização e progressão textual", "Identificação da estratégia proposta num texto jornalístico"),
         cl(LP, TXT, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Educação em direitos humanos")],
        "**Objetivo:** distinguir, num texto informativo, a finalidade defendida e o meio proposto para alcançá-la.\n\n**O que facilita:** o último parágrafo traz a resposta com clareza.\n\n**O que dificulta:** todas as alternativas usam expressões do próprio texto; é preciso ver qual delas é a estratégia."
        + inep(6),
        "Leia com a turma alguns artigos da Declaração Universal dos Direitos Humanos e peça que cada grupo crie um cartaz explicando um deles para crianças.",
        "Em 2023 a Declaração completou 75 anos; a ONU segue apontando a educação em direitos humanos como prioridade.",
        recsp(6),
        fontes(6)),
    "7": mc(
        "Peça do Ministério da Saúde no Facebook: foto de uma xícara de café e um açucareiro, com as frases \"Seu organismo já está acostumado com o açúcar e **está difícil largar?**\" e \"O ideal é **ir se acostumando** aos poucos com cada vez menos açúcar.\"\n\nA pergunta: campanhas educativas usam certas variedades linguísticas para atingir o público de forma direta. Como essa estratégia aparece no texto?",
        "A peça conversa com o leitor como numa fala do dia a dia: pergunta direta (\"está difícil largar?\"), o verbo \"largar\" no sentido de abandonar um hábito e a locução \"ir se acostumando\". São **marcas linguísticas típicas da oralidade**. Resposta **E**.",
        {"A": "O tom é informal e próximo, não formal.",
         "B": "As expressões são da língua falada, não do registro padrão escrito.",
         "C": "Não há termos médicos; \"organismo\" é palavra comum.",
         "D": "Não há jargão publicitário (palavras técnicas da propaganda); há linguagem do cotidiano."},
        "Leia a peça em voz alta: parece alguém conversando com você? Quais palavras dão essa impressão?",
        recs(7, "D"),
        [cl(LP, ASP, REG, "Marcas de oralidade em campanha de saúde pública"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Variedade linguística adequada ao público-alvo")],
        "**Objetivo:** reconhecer marcas de oralidade e sua função numa campanha.\n\n**O que facilita:** a pergunta direta ao leitor.\n\n**O que dificulta:** D (\"linguagem publicitária\") parece certa porque o texto é uma campanha; mas a pergunta é sobre a variedade linguística usada."
        + inep(7),
        "Peça que a turma reescreva a peça em linguagem formal e compare: qual versão convenceria mais o público do Facebook?",
        "O Guia Alimentar para a População Brasileira recomenda reduzir açúcar e ultraprocessados; a OMS sugere limitar o açúcar livre a menos de 10% das calorias diárias.",
        recsp(7),
        fontes(7)),
    "8": mc(
        "Trecho do conto \"Famigerado\", de Guimarães Rosa. Um sertanejo pergunta ao narrador (um médico) o que quer dizer \"famigerado\". O narrador responde com palavras difíceis (\"inóxio\", \"célebre\", \"notório\"). O sertanejo insiste: \"e o que é que é, **em fala de pobre, linguagem de em dia de semana**?\" O narrador então simplifica: \"importante\", que merece louvor, respeito.\n\nA pergunta: a que remete a associação de vocábulos a dias da semana?",
        "\"Linguagem de dia de semana\" é a fala comum, do cotidiano, em oposição à fala \"de domingo\", enfeitada e formal. O sertanejo pede uma palavra mais simples, mais coloquial. A associação remete ao **grau de coloquialidade da comunicação**. Resposta **C**.",
        {"A": "A expressão não indica de onde os personagens vêm.",
         "B": "O sertanejo está tenso no conto, mas a expressão fala do nível da linguagem, não da emoção.",
         "D": "Não se trata de intimidade entre eles; o sertanejo quer entender a palavra.",
         "E": "É justamente a falta de conhecimento compartilhado da palavra que gera o pedido; a expressão em si fala de registro."},
        "Pense na expressão \"roupa de domingo\" e \"roupa de dia de semana\". O que muda entre elas? O mesmo vale para a linguagem.",
        recs(8, "E"),
        [cl(LP, ASP, REG, "Registro formal e coloquial: linguagem de dia de semana"),
         cl(LP, LIT, REP, "Famigerado, de Guimarães Rosa: variação linguística no conto")],
        "**Objetivo:** reconhecer a variação de registro (formal x coloquial) num texto literário.\n\n**O que facilita:** o contraste entre \"inóxio, célebre, notório\" e \"importante\".\n\n**O que dificulta:** a linguagem rosiana (\"vosmecê\", \"caçoável\", \"vilta\", \"doesto\") assusta; é preciso se apoiar no sentido geral."
        + inep(8),
        "Peça que a turma faça um dicionário \"de domingo\" e \"de dia de semana\" com palavras do próprio bairro.",
        "O debate sobre linguagem simples em documentos públicos ganhou força no Brasil, com leis estaduais e municipais exigindo comunicação clara ao cidadão.",
        recsp(8),
        fontes(8)),
    "9": mc(
        "Reportagem de *O Globo*: \"Na sociologia e na literatura, o brasileiro foi por vezes tratado como cordial e hospitaleiro, **mas** não é isso o que acontece nas redes sociais\". Um levantamento do projeto Comunica que Muda vasculhou plataformas digitais entre abril e junho e encontrou 393.284 menções sobre racismo, política e homofobia, **84% delas negativas**.\n\nA pergunta: ao abordar a postura do internauta brasileiro, o que o texto faz?",
        "O texto parte da imagem tradicional (brasileiro cordial, democracia racial de Gilberto Freyre) e usa os números da pesquisa para mostrar que ela não se confirma na internet. Ele **refuta ideias preconcebidas sobre o brasileiro**. Resposta **B**.",
        {"A": "O texto mostra o grande alcance das redes (quase 400 mil menções); não o minimiza.",
         "C": "Não há relativização da responsabilidade; os dados expõem o preconceito.",
         "D": "É o contrário: os dados contradizem (não exemplificam) a visão da literatura e da sociologia.",
         "E": "O texto não fala da eficácia de estudos para mudar comportamentos."},
        "Repare no \"mas\" da primeira frase: ele opõe a imagem antiga do brasileiro à realidade das redes.",
        recs(9, "D"),
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Dados de pesquisa que contrariam a imagem do brasileiro cordial"),
         cl(LP, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Intolerância e discurso de ódio nas redes sociais")],
        "**Objetivo:** reconhecer a estratégia argumentativa de contrapor dados a um senso comum.\n\n**O que facilita:** o conectivo \"mas\" e o dado de 84%.\n\n**O que dificulta:** D cita a literatura e a sociologia, como o texto, mas inverte a relação."
        + inep(9),
        "Discuta com a turma o conceito de \"homem cordial\" (Sérgio Buarque de Holanda), que não quer dizer \"gentil\", e compare com o uso comum da palavra.",
        "Leis e decisões judiciais sobre discurso de ódio nas redes e a responsabilidade das plataformas seguem em debate no Brasil.",
        recsp(9),
        fontes(9)),
    "10": mc(
        "Poema \"Quebranto\", de Cuti: \"às vezes sou o policial que me suspeito / me peço documentos / e mesmo de posse deles / me prendo e me dou porrada / às vezes sou o porteiro / não me deixando entrar em mim mesmo / a não ser / pela porta de serviço [...] o dedo que me aponto / e denuncio / o ponto em que me entrego\".\n\nA pergunta: na literatura de temática negra, que vivência do preconceito o poema revela no eu lírico?",
        "O eu lírico faz consigo mesmo o que a sociedade racista faz com ele: a suspeita do policial, a porta de serviço imposta pelo porteiro, o dedo que aponta. Ele **incorpora seletivamente o discurso do seu opressor**, voltando contra si a violência que vem de fora (\"às vezes\"). Resposta **A**.",
        {"B": "Ele não se submete para se fortalecer; o poema mostra dor e autoagressão (\"me dou porrada\").",
         "C": "O poema não narra o passado de opressão; fala de uma vivência presente e interior.",
         "D": "Ele não perde a identidade; ele a vê agredida por si mesmo, e sabe disso. O \"às vezes\" mostra que não é permanente.",
         "E": "Não há utopia de sociedade igualitária no poema."},
        "Quem normalmente suspeita, pede documentos e manda entrar pela porta de serviço? No poema, quem faz isso?",
        recs(10, "D"),
        [cl(LP, LIT, "produção literária e processo social", "Literatura negra brasileira: racismo internalizado em Cuti"),
         cl(LP, LIT, REP, "Eu lírico que assume o papel do opressor")],
        "**Objetivo:** interpretar a representação do racismo num poema contemporâneo.\n\n**O que facilita:** as imagens são concretas (policial, porteiro, porta de serviço).\n\n**O que dificulta:** o advérbio \"seletivamente\" em A soa estranho; o aluno precisa ligá-lo ao \"às vezes\" do poema. D e C atraem quem lê só o tema geral."
        + inep(10),
        "Leia o poema em voz alta e peça que a turma identifique as situações cotidianas de racismo a que cada imagem se refere.",
        "Abordagens policiais e a \"porta de serviço\" (elevador social x de serviço) aparecem em notícias e debates sobre racismo estrutural no Brasil.",
        recsp(10),
        fontes(10)),
    "11": mc(
        "Texto I: fotografia *Dentro de mim* (2000), da artista portuguesa Helena Almeida: duas pernas estendidas no chão, cada pé segurando um pequeno espelho. Texto II: \"A *body art* põe o corpo tão em evidência e o submete a experimentações tão variadas que sua influência estende-se aos dias de hoje\"; na arte atual pode-se representar, apresentar ou evocar o corpo.\n\nA pergunta: nos textos, a concepção de *body art* está relacionada a que intenção?",
        "Na *body art*, o corpo do artista deixa de ser só tema e vira o próprio material da obra: na foto, os pés com espelhos são a obra. O texto II fala em pôr o corpo \"em evidência\" e submetê-lo a experimentações. A intenção é **fazer do corpo um suporte privilegiado de expressão**. Resposta **B**.",
        {"A": "A *body art* faz o oposto: junta corpo e obra, sem limites entre eles.",
         "C": "Os textos não falam de políticas nem ideologias sobre o corpo.",
         "D": "O corpo não é autônomo em relação à obra; ele é a obra.",
         "E": "Não há contato com o espectador na foto nem no texto II."},
        "Na pintura, o suporte é a tela. Na *body art*, qual é o suporte?",
        recs(11, "D"),
        [cl(ART, ARV, "Artes Visuais", "Body art: o corpo como suporte da obra (Helena Almeida)"),
         cl(ART, ARV, "Conteúdos estruturantes das linguagens artísticas", "Suporte e linguagem na arte contemporânea")],
        "**Objetivo:** reconhecer a proposta da *body art*.\n\n**O que facilita:** o texto II define o movimento.\n\n**O que dificulta:** quase nada; foi uma das mais fáceis da prova."
        + inep(11),
        "Peça que cada aluno faça uma foto em que uma parte do próprio corpo seja o \"suporte\" de uma ideia, como Helena Almeida.",
        "Performances com o corpo continuam provocando debates em museus e bienais, inclusive sobre limites do que é exposto.",
        recsp(11),
        fontes(11)),
    "12": mc(
        "Texto da revista *Veja* sobre o aplicativo **Whatscine**: conectado à rede wi-fi de cinemas e teatros, ele sincroniza um áudio que descreve o que ocorre na tela ou no palco, para pessoas com deficiência visual. Foi criado na Universidade Carlos III, em Madri; 200 salas na Espanha já oferecem o recurso. No fim, o responsável pelo app no Brasil diz: \"Isso já é um avanço. Concorda?\"\n\nA pergunta: o fragmento tem predomínio da função referencial porque há elementos que fazem o quê?",
        "A função referencial (ou informativa) é a que foca no assunto, transmitindo informações com objetividade. O texto informa o que o app faz, como funciona, onde foi criado e quantas salas o usam, em linguagem denotativa (sentido literal). Ele **expõe dados sobre o aplicativo, usando linguagem denotativa**. Resposta **D**.",
        {"A": "Convencer o leitor seria função conativa (apelativa); o texto não manda usar o app.",
         "B": "Não aparece o ponto de vista da autora; a única opinião é a de Luis Mauch, entre aspas.",
         "C": "Subjetividade e emoção seriam função emotiva, que não predomina.",
         "E": "A pergunta \"Concorda?\" é do entrevistado e aparece só no fim; não domina o texto."},
        "Função referencial = foco na informação. Procure números, nomes e explicações de como algo funciona.",
        recs(12, "E"),
        [cl(LP, FUN, "Funções da linguagem", "Função referencial em notícia de tecnologia"),
         cl(LP, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Acessibilidade: audiodescrição por aplicativo")],
        "**Objetivo:** reconhecer a função referencial pelas marcas do texto.\n\n**O que facilita:** o próprio enunciado diz qual função predomina; só falta a justificativa.\n\n**O que dificulta:** a pergunta \"Concorda?\" no fim pode puxar para E (função fática ou conativa)."
        + inep(12),
        "Mostre um trecho de filme com audiodescrição e peça que a turma descreva uma cena para um colega de olhos fechados.",
        "A Lei Brasileira de Inclusão (Lei 13.146/2015) prevê recursos de acessibilidade, como audiodescrição, em cinemas.",
        recsp(12),
        fontes(12)),
    "13": mc(
        "Texto I: cartaz com uma mulher de corpo atlético e a frase \"Aqueles que pensam que não têm tempo para fazer exercício, mais cedo ou mais tarde serão obrigados a ter tempo para as doenças\". Texto II: um trabalhador da periferia acorda às 5h, passa 2 horas no transporte lotado, trabalha até 17h, chega em casa às 19h e ainda cuida da casa e dos filhos. \"Como dizer a essa pessoa que ela deve praticar exercícios?\" A abordagem individual tende a fazê-la sentir-se impotente e **culpada** por ser sedentária.\n\nA pergunta: que visão o segundo texto apresenta?",
        "O texto I põe toda a responsabilidade no indivíduo (\"quem não tem tempo vai adoecer\"). O texto II mostra que fatores como jornada de trabalho, transporte e classe social interferem na prática de exercícios. É uma visão **ampliada, que considera aspectos sociais intervenientes na prática de exercícios**. Resposta **B**.",
        {"A": "Visão medicalizada (exercício = saúde para qualquer um) é a do texto I, que o texto II critica.",
         "C": "As tarefas domésticas são só um dos fatores; o texto fala também de transporte, jornada e classe social.",
         "D": "Responsabilizar o indivíduo é justamente o que o texto II critica.",
         "E": "O culto ao corpo jovem e atlético aparece na imagem do texto I, não é a visão do texto II."},
        "Compare: o texto I fala com \"você\"; o texto II fala das condições de vida de um trabalhador. Qual olha além do indivíduo?",
        recs(13, "C"),
        [cl(EF, PC, "exercício físico e saúde", "Determinantes sociais da prática de atividade física"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Diálogo crítico entre cartaz motivacional e texto acadêmico")],
        "**Objetivo:** comparar duas visões sobre exercício e saúde.\n\n**O que facilita:** o texto II é explícito sobre a periferia e a culpa.\n\n**O que dificulta:** C usa um elemento verdadeiro do texto (afazeres domésticos), mas reduz a explicação a ele."
        + inep(13),
        "Peça que a turma calcule quanto tempo livre sobra para um trabalhador com a rotina do texto II e discuta políticas públicas que ajudariam (academias ao ar livre, ciclovias).",
        "Pesquisas como a Vigitel, do Ministério da Saúde, mostram que a prática de atividade física no lazer é menor entre pessoas de menor renda e escolaridade.",
        recsp(13),
        fontes(13)),
    "14": mc(
        "Notícia da *CartaCapital*: no concurso Miss Peru 2017, as 23 candidatas, em vez de dizer suas medidas de altura, peso, busto, cintura e quadril, apresentaram **dados da violência contra as mulheres no Peru** (feminicídio, abuso sexual, estupro). Logo na apresentação, uma a uma, denunciaram abusos morais e físicos, exploração sexual e assédio.\n\nA pergunta: quanto à materialização da linguagem, o que faz a apresentação desses dados?",
        "No desfile tradicional, a fala da candidata serve para expor o próprio corpo (\"minhas medidas são...\"). Ao trocar as medidas por estatísticas de violência, elas usam esse mesmo espaço e esse mesmo formato de fala para denunciar. A apresentação **subverte a função social da fala das candidatas a miss**. Resposta **E**.",
        {"A": "Os dados são apresentados, mas não há discussão sobre eles; o efeito está na troca de função da fala.",
         "B": "Não se propõe um novo formato de enredo para os concursos; foi um protesto pontual.",
         "C": "O protesto não é contra o rigor estético, e sim contra a violência; elas continuaram desfilando.",
         "D": "Os dados são reais e oficiais, não sensacionalistas."},
        "O que a miss costuma dizer quando se apresenta? O que disseram em 2017? Essa troca é a chave.",
        recs(14),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Subversão de um gênero oral: apresentação de miss vira denúncia"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Protesto contra o feminicídio no Miss Peru 2017")],
        "**Objetivo:** perceber como uma prática de linguagem conhecida é deslocada para outro fim.\n\n**O que facilita:** a primeira frase do texto já mostra a troca.\n\n**O que dificulta:** o enunciado é abstrato (\"materialização da linguagem\"), e A parece óbvia porque fala de dados de violência. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(14),
        "Proponha que a turma pense em outros gêneros que podem ser \"subvertidos\" para denúncia (cardápio, boletim, horóscopo) e crie um exemplo.",
        "O Brasil tem a Lei do Feminicídio (Lei 13.104/2015) e registra centenas de feminicídios por ano, segundo o Fórum Brasileiro de Segurança Pública.",
        recsp(14),
        fontes(14)),
    "15": mc(
        "Texto de diário de Torquato Neto (\"Dia 20/10\"): \"É preciso não beber mais. Não é preciso sentir vontade de beber e não beber: é preciso não sentir vontade de beber. É preciso não dar de comer aos urubus. [...] É preciso não morrer por enquanto. É preciso sobreviver para verificar. [...] É preciso enquanto é tempo não morrer na via pública.\"\n\nA pergunta: de que modo o processo de construção do texto formata a mensagem?",
        "A repetição obsessiva de \"É preciso\" soa como ordens que o autor dá a si mesmo para continuar vivo. Os urubus rondam (imagem da morte), e ele pede \"não morrer por enquanto\", \"sobreviver\". A forma insistente mostra alguém que sente a morte próxima e luta contra ela: o texto **repercute a consciência da agonia antecipada**. Resposta **D**.",
        {"A": "A linguagem não fica mais estreita ou pobre; a repetição é escolha expressiva.",
         "B": "O texto é lúcido: ele sabe exatamente o que precisa fazer; não mostra lacunas de lucidez.",
         "C": "Ele não reprime emoções; ao contrário, as expõe diretamente.",
         "E": "Rogério é citado uma vez; as relações humanas não são o centro do texto."},
        "Leia só as frases com \"morrer\", \"sobreviver\" e \"urubus\". Que sentimento elas mostram?",
        recs(15, "C"),
        [cl(LP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Repetição (anáfora) e prenúncio da morte em Torquato Neto"),
         cl(LP, LIT, REP, "Texto de diário com dimensão poética")],
        "**Objetivo:** relacionar a forma do texto (repetição) ao sentido (angústia diante da morte).\n\n**O que facilita:** a imagem dos urubus e as frases sobre morrer.\n\n**O que dificulta:** as alternativas são abstratas e o texto não tem contexto. Torquato Neto morreu em 1972, aos 28 anos, mas a questão não dá essa informação. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(15)
        + "\n\n**Divergência:** o trecho da resolução da Descomplica exibido na busca indicava a letra C (não conseguimos abrir a página para conferir). Seguimos o gabarito oficial, D; por isso essa resolução fica só nas fontes consultadas, fora dos recursos. Sem outra resolução conferida, resolvemos também por dois caminhos: (1) pelas imagens de morte (urubus, \"não morrer por enquanto\", \"via pública\"), que apontam para uma morte sentida como próxima; (2) por eliminação, já que o texto é lúcido (contra B), expõe as emoções (contra C) e não trata de relações humanas (contra E). Os dois levam a D.",
        "Apresente Torquato Neto como letrista da Tropicália (\"Geleia geral\", \"Let's play that\") e leia o texto ao lado de uma de suas letras.",
        "A Tropicália segue como referência da música brasileira; o tema da saúde mental e da dependência química aparece cada vez mais em campanhas públicas.",
        recsp(15),
        fontes(15)),
}

salvar(PROVA, F)

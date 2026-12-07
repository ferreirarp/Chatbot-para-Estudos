#!/usr/bin/env python3
"""ENEM 2023, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 36 a 45."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_reaplicacao_D1_CD1"
POR, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
ARTE = "Produção e recepção de textos artísticos"
PRA = "Estudo das práticas corporais"
LOG = "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2023-ppl/dia-1-questao-{n}"
NG45 = "https://nogabarito.com.br/questao/enem-2023-d1-ppl-azul-045"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2023_PV_reaplicacao_PPL_D1_CD1.pdf"

for n in range(36, 46):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2023 PPL)", MEM.format(n=n), "comentario")
novo("ng45", "Questão 45 do ENEM 2023 PPL, com resolução (No Gabarito)", NG45, "comentario")
novo("cine_ceara", "Lista de premiados no Cine Ceará (Vida Maria, melhor curta em 2007)", "https://pt.wikipedia.org/wiki/Lista_de_premiados_no_Cine_Cear%C3%A1", "wikipedia")
novo("kandinsky8", "Composição VIII, de Kandinsky", "https://pt.wikipedia.org/wiki/Composi%C3%A7%C3%A3o_VIII_(Kandinsky)", "wikipedia")
novo("noticia_falsa", "Notícia falsa", "https://pt.wikipedia.org/wiki/Not%C3%ADcia_falsa", "wikipedia")
novo("verdade_ilusoria", "Efeito de verdade ilusória", "https://pt.wikipedia.org/wiki/Efeito_de_verdade_ilus%C3%B3ria", "wikipedia")
novo("ginastica_fem", "Seleção Brasileira de Ginástica Artística Feminina", "https://pt.wikipedia.org/wiki/Sele%C3%A7%C3%A3o_Brasileira_de_Gin%C3%A1stica_Art%C3%ADstica_Feminina", "wikipedia")
novo("medalhas_br", "Lista de medalhas brasileiras nos Jogos Olímpicos", "https://pt.wikipedia.org/wiki/Lista_de_medalhas_brasileiras_nos_Jogos_Ol%C3%ADmpicos", "wikipedia")
novo("se_todos", "Se Todos Fossem Igual a Você (canção de Tom Jobim e Vinicius de Moraes)", "https://pt.wikipedia.org/wiki/Se_Todos_Fossem_Igual_a_Voc%C3%AA", "wikipedia")
novo("guerra_paraguai", "Guerra do Paraguai", "https://pt.wikipedia.org/wiki/Guerra_do_Paraguai", "wikipedia")
novo("tributo_sangue", "Tributo de sangue (recrutamento forçado)", "https://pt.wikipedia.org/wiki/Tributo_de_sangue", "wikipedia")
novo("lingua_pomerana", "Língua pomerana", "https://pt.wikipedia.org/wiki/L%C3%ADngua_pomerana", "wikipedia")
novo("imig_pomerana", "Imigração pomerana no Brasil", "https://pt.wikipedia.org/wiki/Imigra%C3%A7%C3%A3o_pomerana_no_Brasil", "wikipedia")
novo("lingua_minoritaria", "Língua minoritária", "https://pt.wikipedia.org/wiki/L%C3%ADngua_minorit%C3%A1ria", "wikipedia")
novo("ponciav", "Ponciá Vicêncio, romance de Conceição Evaristo", "https://pt.wikipedia.org/wiki/Ponci%C3%A1_Vic%C3%AAncio", "wikipedia")
novo("escritoras", "Lista de escritoras brasileiras (inclui Conceição Evaristo)", "https://pt.wikipedia.org/wiki/Lista_de_escritoras_brasileiras", "wikipedia")

F = {
    "36": mc(
        "Texto sobre a animação ***Vida Maria***. Ele diz como o curta foi feito (computação gráfica 3D, texturas e cores pesquisadas no sertão cearense) e conta a história: **Maria José**, de cinco anos, se diverte aprendendo a escrever o nome, mas a mãe a obriga a largar os estudos para cuidar da casa e da roça. Ela cresce, casa, tem filhos, envelhece, e **o ciclo se repete** com as filhas, netas e bisnetas.\n\nA pergunta: por que o fragmento é uma sinopse?",
        "Sinopse é o **resumo da história** de um filme, livro ou série, feito para apresentar a obra. O texto faz exatamente isso: **relata a história abordada no curta-metragem**, do começo ao fim, em poucas linhas. Resposta **B**.",
        {"A": "O texto não opina sobre o filme (não diz se é bom ou ruim); por isso não é crítica.",
         "C": "O texto conta o cotidiano de uma família, sim, mas isso é o **conteúdo**, não o que define o gênero. Um conto também poderia narrar o cotidiano.",
         "D": "Ser curta e ter poucos personagens não define a sinopse; o que a define é resumir a história **de uma obra**.",
         "E": "Também descreve o conteúdo. O que faz do texto uma sinopse é estar resumindo um filme."},
        "Para identificar gênero, pergunte **para que serve** o texto e **de onde ele fala**. Sinopse = resumo **de uma obra** (filme, livro), feito para apresentá-la.",
        [rec("mem36", "correta", "Memorize Vestibular"), rec("cine_ceara", "enunciado")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Sinopse do curta-metragem Vida Maria"),
         cl(POR, "Estudo do texto", "modos de organização da composição textual", "Sequência narrativa resumida")],
        "**Objetivo:** reconhecer as características do gênero sinopse.\n\n**O que facilita:** o texto apresenta claramente a obra e resume seu enredo.\n\n**O que dificulta:** C, D e E descrevem o **conteúdo** do texto e parecem corretas para quem não separa conteúdo de função do gênero.\n\n**Dados do INEP:** habilidade H1 (identificar as diferentes linguagens e seus recursos expressivos como elementos de caracterização dos sistemas de comunicação); facílima (cerca de 499 pontos). Segundo dados divulgados pela Memorize, cerca de 66% acertaram.",
        "Exiba o curta e peça que os alunos escrevam três textos sobre ele: uma sinopse, uma crítica e uma notícia sobre um prêmio que ele ganhou. Comparem o que muda em cada gênero.",
        "*Vida Maria* foi premiado como melhor curta no Cine Ceará e em outros festivais. O tema (meninas que deixam a escola para cuidar da casa) continua atual em debates sobre trabalho infantil doméstico e evasão escolar.",
        recp("cine_ceara", "mem36"),
        (MEM.format(n=36), INEP)),
    "37": mc(
        "Desenho de Wassily Kandinsky (1925), em nanquim. Há **pontos**, **linhas retas**, **curvas**, **ziguezagues** e um pequeno círculo espalhados pelo papel. O enunciado diz que Kandinsky trabalha com os **elementos fundamentais da linguagem visual**.\n\nA pergunta: segundo essa produção, a linha é criada a partir do quê?",
        "Para Kandinsky, o **ponto** é o elemento mais simples. Quando o ponto **se move**, ele deixa um rastro: a **linha**. No desenho, vemos pontos isolados e linhas que parecem pontos \"em movimento\" (retas, curvas, quebradas). Resposta **A**.",
        {"B": "A textura é outro elemento visual; a linha não nasce dela.",
         "C": "O desenho é em nanquim preto; a cor não é o ponto de partida da linha.",
         "D": "A mancha é uma área preenchida; a linha nasce de um ponto em movimento, não de uma mancha.",
         "E": "A relação plano/volume trata de espaço e profundidade; não explica a origem da linha."},
        "Pense na ponta de um lápis: encoste no papel e você tem um **ponto**; arraste e você tem uma **linha**.",
        [rec("mem37", "correta", "Memorize Vestibular"), rec("kandinsky8", "enunciado")],
        [cl(ART, ARTE, "Conteúdos estruturantes das linguagens artísticas", "Ponto e linha como elementos da linguagem visual em Kandinsky"),
         cl(ART, ARTE, "Artes Visuais", "Abstração geométrica de Kandinsky na Bauhaus")],
        "**Objetivo:** reconhecer elementos básicos da linguagem visual a partir de uma obra abstrata.\n\n**O que facilita:** o desenho tem pontos e linhas bem visíveis.\n\n**O que dificulta:** exige conhecer a ideia de Kandinsky (o ponto em movimento gera a linha), tratada no livro *Ponto e linha sobre plano*.\n\n**Dados do INEP:** habilidade H12 (reconhecer diferentes funções da arte e do trabalho dos artistas); fácil (cerca de 542 pontos). Segundo dados divulgados pela Memorize, cerca de 53% acertaram.",
        "Proponha uma atividade prática: cada aluno coloca um ponto no papel e depois o \"faz andar\" em direções diferentes (devagar, rápido, mudando de rumo). Compare os resultados com o desenho de Kandinsky e discuta a sensação que cada tipo de linha transmite.",
        "Kandinsky foi professor da Bauhaus, escola alemã que influenciou o design moderno. Elementos como pontos, linhas e formas geométricas aparecem hoje em logotipos, cartazes e interfaces de aplicativos.",
        recp("kandinsky8", "mem37"),
        (MEM.format(n=37), INEP)),
    "38": mc(
        "Cartaz de campanha do Conselho Nacional de Justiça (CNJ): **\"Fake news NÃO\"**, com a foto de uma mão segurando um celular com uma notícia aberta. Abaixo: **\"O título é impactante? Cuidado! Antes de compartilhar uma notícia, leia todo o seu teor\"**.\n\nA pergunta: qual é o objetivo da articulação entre texto e imagem?",
        "A imagem mostra o gesto comum de ler notícia no celular; o texto dá uma orientação direta (\"Cuidado!\", \"leia todo o seu teor\") sobre **o que fazer antes de compartilhar**. O objetivo é **incentivar comportamentos adequados na disseminação de informações**. Resposta **E**.",
        {"A": "O cartaz não explica quais são os efeitos das notícias falsas; ele diz como agir.",
         "B": "Não há crítica à tecnologia; o problema está no comportamento de quem compartilha.",
         "C": "O cartaz não incentiva a troca de conhecimentos; pede cuidado antes de repassar.",
         "D": "A pista do título impactante ajuda a desconfiar, mas o foco do cartaz é o ato de **compartilhar**, não o reconhecimento de mensagens perigosas (como golpes ou vírus)."},
        "Em campanhas, o **verbo no imperativo** mostra o comportamento esperado: aqui, \"leia\" **antes de compartilhar**.",
        [rec("mem38", "correta", "Memorize Vestibular"), rec("noticia_falsa", "enunciado"), rec("verdade_ilusoria", "D")],
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Campanha do CNJ contra fake news"),
         cl(POR, DIG, "a função social das novas tecnologias", "Comportamento responsável no compartilhamento de notícias")],
        "**Objetivo:** reconhecer o objetivo de uma campanha que combina recursos verbais e não verbais.\n\n**O que facilita:** o texto é curto e o imperativo é claro.\n\n**O que dificulta:** D está muito próxima: \"título impactante\" é mesmo uma pista para reconhecer notícias falsas, mas a orientação final é sobre o ato de compartilhar.\n\n**Dados do INEP:** habilidade H21 (reconhecer, em textos de diferentes gêneros, recursos verbais e não verbais usados para criar e mudar comportamentos e hábitos); dificuldade mediana (cerca de 576 pontos). Segundo dados divulgados pela Memorize, cerca de 39% acertaram.",
        "Traga três manchetes (uma verdadeira, uma falsa, uma sensacionalista) e peça que os alunos sigam a orientação do cartaz: ler o texto completo, verificar a fonte e a data. Depois, criem um cartaz com uma nova dica de checagem.",
        "O combate à desinformação ganhou força no Brasil com campanhas da Justiça Eleitoral e de agências de checagem. Estudos mostram que repetir uma informação falsa aumenta a sensação de que ela é verdadeira (o efeito de verdade ilusória).",
        recp("noticia_falsa", "verdade_ilusoria", "mem38"),
        (MEM.format(n=38), INEP)),
    "39": mc(
        "Cartaz com uma mão segurando um **ursinho de pelúcia pela perna**, de cabeça para baixo. Texto: **\"NÃO SE CALE. Violência contra criança é covardia, é crime! DISQUE 100. Denuncie, a ligação é gratuita e anônima\"**. Assinam um tribunal de justiça e um setor de atendimento a vítimas.\n\nA pergunta: qual é o propósito do cartaz?",
        "O cartaz pede uma **ação** do leitor: **\"Não se cale\"**, **\"Denuncie\"**, com o número do Disque 100. O ursinho pendurado representa a criança indefesa. O propósito é **incentivar denúncias de violência contra crianças**. Resposta **C**.",
        {"A": "As instituições aparecem como assinatura, mas o cartaz não divulga o trabalho delas; pede denúncias.",
         "B": "O cartaz não apresenta políticas públicas; apresenta um canal para denunciar.",
         "D": "O canal de denúncia já existe (Disque 100); o cartaz não pede que se criem novos canais.",
         "E": "O anonimato é citado como garantia para encorajar a denúncia; é um detalhe a serviço do objetivo principal."},
        "Procure o **verbo de comando** do cartaz (\"Denuncie\", \"Não se cale\"): ele mostra o propósito. Detalhes como \"anônima\" servem para convencer, mas não são o objetivo.",
        [rec("mem39", "correta", "Memorize Vestibular")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Cartaz de incentivo à denúncia de violência contra crianças"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Ursinho pendurado como símbolo da criança vulnerável")],
        "**Objetivo:** identificar o propósito de um cartaz de campanha.\n\n**O que facilita:** o imperativo \"Denuncie\" e o número de telefone.\n\n**O que dificulta:** quase nada; E destaca um detalhe verdadeiro do cartaz.\n\n**Dados do INEP:** habilidade H3 (relacionar informações dos sistemas de comunicação considerando sua função social); facílima (cerca de 454 pontos). Segundo dados divulgados pela Memorize, cerca de 87% acertaram, um dos maiores índices da prova.",
        "Analise com a turma a imagem do ursinho: por que o publicitário não usou a foto de uma criança? Depois, apresente os canais de proteção (Disque 100, Conselho Tutelar) e discuta como agir se alguém souber de um caso.",
        "O Disque 100 é o canal nacional para denúncias de violações de direitos humanos, inclusive contra crianças e adolescentes. Maio é o mês de campanhas contra o abuso e a exploração sexual infantil (18 de maio).",
        recp("mem39"),
        (MEM.format(n=39), INEP)),
    "40": mc(
        "Reportagem sobre **Rebeca Andrade**, que aos 22 anos ganhou **prata no individual geral** e **ouro no salto** nos Jogos Olímpicos (Tóquio). Ela continua o legado de Daniele Hypólito e Daiane dos Santos e é a **primeira medalhista e campeã olímpica do Brasil** na ginástica. Daiane comenta: **\"Durante muito tempo disseram que as pessoas negras não podiam fazer alguns esportes, e a gente vê hoje a primeira medalha, de uma menina negra. Tem uma representatividade muito grande\"**.\n\nA pergunta: em que se traduz a **relevância social** da conquista?",
        "Relevância **social** é o impacto para a sociedade, além do esporte. A fala de Daiane explica: uma menina negra conquistando a primeira medalha olímpica numa modalidade da qual pessoas negras foram afastadas. Isso dá **visibilidade étnico-racial no esporte** e inspira outras pessoas. Resposta **D**.",
        {"A": "A continuidade do legado é real, mas é um dado da história esportiva; o texto liga o impacto **social** à representatividade.",
         "B": "O parabéns de Nadia Comaneci é um reconhecimento esportivo, não a relevância social da conquista.",
         "C": "A tia que a apresentou à ginástica faz parte da biografia, não do impacto social.",
         "E": "A medalha de ouro é a conquista esportiva em si; a pergunta é sobre o que ela significa para a sociedade."},
        "Quando a pergunta fala em **relevância social**, procure no texto o trecho que fala de **grupos sociais** (gênero, raça, classe), e não só de resultados esportivos.",
        [rec("mem40", "correta", "Memorize Vestibular"), rec("ginastica_fem", "enunciado"), rec("medalhas_br", "E")],
        [cl(EF, PRA, "o esporte", "Rebeca Andrade e a representatividade negra na ginástica"),
         cl(EF, PRA, "o corpo no mundo dos símbolos e como produção da cultura", "Quebra de estereótipos raciais no esporte")],
        "**Objetivo:** reconhecer a dimensão social de uma conquista esportiva.\n\n**O que facilita:** a fala de Daiane dos Santos explicita a representatividade.\n\n**O que dificulta:** todas as alternativas trazem fatos verdadeiros do texto; é preciso escolher o que é **social**, e não esportivo ou biográfico.\n\n**Dados do INEP:** habilidade H9 (reconhecer as manifestações corporais de movimento como originárias de necessidades de um grupo social); facílima (cerca de 474 pontos). Segundo dados divulgados pela Memorize, cerca de 69% acertaram.",
        "Peça que os alunos pesquisem outros atletas negros que foram \"primeiros\" em suas modalidades no Brasil e no mundo. Discutam: por que a representatividade importa para crianças que estão começando no esporte?",
        "Rebeca Andrade ganhou mais quatro medalhas nos Jogos de Paris 2024, entre elas o ouro no solo, e tornou-se a maior medalhista olímpica do Brasil, com seis medalhas.",
        recp("ginastica_fem", "medalhas_br", "mem40"),
        (MEM.format(n=40), INEP)),
    "41": mc(
        "Texto de um artigo sobre estágio de Educação Física em **serviços de saúde mental**. As práticas corporais promovem educação, lazer e saúde; identificar as preferências dos usuários ajuda na adesão. **\"A interação social por meio delas contribui para o desenvolvimento da identidade dos usuários\"**, pois envolvem as dimensões cognitiva, emocional, social e comportamental. Com viés lúdico, viram cuidado com o corpo.\n\nA pergunta: o que essas práticas estimulam?",
        "O texto diz com todas as letras que a interação nas práticas corporais **contribui para o desenvolvimento da identidade** dos usuários. Estimulam o **fortalecimento da identidade**. Resposta **D**.",
        {"A": "A dimensão cognitiva é citada como uma entre várias, mas o texto não fala em melhorar o desempenho em tarefas.",
         "B": "O texto fala de interação social, mas não de aprender a falar ou adquirir linguagem.",
         "C": "Mercado de trabalho não é mencionado.",
         "E": "Expressão corporal parece combinar com o tema, mas o texto não diz que ela se expande; diz que a identidade se desenvolve."},
        "Quando o texto afirma algo de forma direta (\"contribui para o desenvolvimento da identidade\"), a alternativa certa costuma ser uma paráfrase dessa frase.",
        [rec("mem41", "correta", "Memorize Vestibular")],
        [cl(EF, PRA, "exercício físico e saúde", "Práticas corporais em serviços de saúde mental"),
         cl(EF, PRA, "práticas corporais e autonomia", "Interação social e fortalecimento da identidade")],
        "**Objetivo:** reconhecer os efeitos das práticas corporais em contextos de saúde.\n\n**O que facilita:** a resposta está quase literal no texto.\n\n**O que dificulta:** E (\"expressão corporal\") atrai por ser um termo típico da Educação Física.\n\n**Dados do INEP:** habilidade H10 (reconhecer a necessidade de transformação de hábitos corporais em função das necessidades cinestésicas); dificuldade mediana (cerca de 588 pontos). Segundo dados divulgados pela Memorize, cerca de 42% acertaram.",
        "Peça que os alunos listem práticas corporais de que gostam e como se sentem depois delas. Relacione com as quatro dimensões citadas no texto (cognitiva, emocional, social, comportamental) e discuta o papel do lazer na saúde mental.",
        "Os Centros de Atenção Psicossocial (CAPS), parte da rede pública de saúde mental, usam oficinas de atividades corporais, artísticas e de convivência como parte do cuidado.",
        recp("mem41"),
        (MEM.format(n=41), INEP)),
    "42": mc(
        "Trecho da canção \"Se todos fossem iguais a você\", de Tom Jobim e Vinicius de Moraes: **\"Se todos fossem iguais a você / Que maravilha viver / Uma canção pelo ar / Uma mulher a cantar / Uma cidade a cantar\"**...\n\nA pergunta: o que a palavra \"se\" introduz na canção?",
        "O \"se\" é uma **conjunção condicional**: cria uma **hipótese** (\"se todos fossem iguais a você\"), seguida do que aconteceria (\"que maravilha viver\", a cidade cantando, a beleza de amar). Imagina-se um mundo bom que **não existe**, mas existiria se todos fossem como a pessoa amada. É a **hipótese para a existência de um mundo prazeroso**. Resposta **E**.",
        {"A": "Não há dois perfis femininos sendo juntados; \"uma mulher a cantar\" é parte do mundo imaginado.",
         "B": "O \"se\" não explica a causa de um romance; ele imagina um mundo.",
         "C": "O que vem depois do \"se\" (o mundo maravilhoso) é a consequência, mas o \"se\" introduz a **condição** (a hipótese), não a consequência.",
         "D": "A canção não compara a amada com outras mulheres para dizer que ela as supera; imagina todos sendo iguais a ela."},
        "O \"se\" condicional cria um mundo **imaginado**. Note o verbo no subjuntivo (\"fossem\"): ele indica algo que não é real, só possível.",
        [rec("mem42", "correta", "Memorize Vestibular"), rec("se_todos", "enunciado")],
        [cl(POR, "Estudo dos aspectos linguísticos em diferentes textos", LOG, "Conjunção se: condição hipotética e idealização"),
         cl(POR, LIT, GEN, "Canção de Tom Jobim e Vinicius de Moraes")],
        "**Objetivo:** reconhecer a relação lógico-semântica criada por uma conjunção.\n\n**O que facilita:** a construção \"se todos fossem\" é muito conhecida.\n\n**O que dificulta:** C confunde condição com consequência.\n\n**Dados do INEP:** habilidade H18 (identificar elementos que concorrem para a progressão temática e para a organização de textos); fácil (cerca de 521 pontos). Segundo dados divulgados pela Memorize, cerca de 74% acertaram.",
        "Peça que os alunos completem frases com \"se\" no subjuntivo (\"Se a escola fosse...\", \"Se todos fossem...\") e identifiquem condição e consequência. Depois, ouçam a canção e discutam como a hipótese constrói a idealização da pessoa amada.",
        "A canção é um clássico da bossa nova e já recebeu muitas regravações, inclusive em outras línguas.",
        recp("se_todos", "mem42"),
        (MEM.format(n=42), INEP)),
    "43": mc(
        "Trecho do conto \"O voluntário\", de Inglês de Souza, escritor paraense. Quando estourou a guerra entre Brasil e Paraguai, as classes ricas das cidades ficaram entusiasmadas, mas **\"entre o povo miúdo o medo do recrutamento\"** foi tanto que muitos tapuios **fugiram para as matas**. O narrador diz que o recrutamento era **\"posto em prática com barbaridade e tirania\"** e que havia **\"suplícios tremendos\"** para quem preferia \"a paz do trabalho e o sossego do lar\".\n\nA pergunta: como o texto descreve o recrutamento dos \"voluntários da Pátria\"?",
        "As palavras não deixam dúvida: \"coisa terrível\", \"meio violento\", \"barbaridade e tirania\", \"suplícios tremendos\". E os \"voluntários\" não tinham escolha: eram caçados e punidos se fugissem. O texto **põe em evidência a brutalidade do alistamento compulsório**. Resposta **B**.",
        {"A": "Os tapuios fugiram e viveram em privação, mas o texto não destaca a capacidade de resistir; destaca a violência que os obrigou a fugir.",
         "C": "O entusiasmo das elites é citado para contrastar com o medo do povo, mas o centro do texto é a violência do recrutamento, não uma ironia sobre as elites.",
         "D": "O texto não relativiza a guerra; condena o modo de recrutar.",
         "E": "\"Obrigação não compreendida\" aparece, mas a crítica do narrador é dirigida à **violência** do recrutamento, não à falta de compreensão do povo."},
        "Repare nas **aspas** do enunciado em \"voluntários da Pátria\": elas indicam ironia. Se as pessoas eram caçadas, de \"voluntário\" não tinham nada.",
        [rec("mem43", "correta", "Memorize Vestibular"), rec("guerra_paraguai", "enunciado"), rec("tributo_sangue", "analise")],
        [cl(POR, LIT, "produção literária e processo social", "Recrutamento forçado na Guerra do Paraguai em conto amazônico"),
         cl(POR, LIT, GEN, "Conto de Inglês de Souza: narrador que denuncia a violência")],
        "**Objetivo:** reconhecer a crítica social num texto literário ligado a um fato histórico.\n\n**O que facilita:** o vocabulário de violência é abundante.\n\n**O que dificulta:** C e E se apoiam em frases reais do texto (o entusiasmo das elites; a \"obrigação não compreendida\").\n\n**Dados do INEP:** habilidade H17 (reconhecer valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional); fácil (cerca de 530 pontos). Segundo dados divulgados pela Memorize, cerca de 66% acertaram.",
        "Em parceria com História, apresente os corpos de Voluntários da Pátria (criados em 1865) e como, com o tempo, o recrutamento passou a ser forçado. Peça que os alunos comparem a visão oficial (\"voluntários\") com a do conto.",
        "O conto ajuda a discutir a participação de indígenas, ribeirinhos e pessoas escravizadas na Guerra do Paraguai, tema que a historiografia brasileira tem revisto nas últimas décadas.",
        recp("guerra_paraguai", "tributo_sangue", "mem43"),
        (MEM.format(n=43), INEP)),
    "44": mc(
        "Texto sobre a **língua dos pomeranos**, mantida viva em pequenas comunidades do Rio Grande do Sul e do Espírito Santo. Segundo o texto, ela **não é mais falada na Europa Central**, sua região de origem: depois da guerra, a região foi incorporada à Polônia, a etnia foi praticamente extinta e os sobreviventes se dispersaram. **\"Mas a língua permanece viva no Brasil.\"**\n\nA pergunta: de acordo com o texto, o que acontece com a língua pomerana?",
        "O texto diz duas vezes que a língua está \"em pleno uso e transmissão no Brasil\" e \"permanece viva no Brasil\", em comunidades do RS e do ES. Ou seja, ela **permanece preservada em algumas regiões do Brasil**. Resposta **B**.",
        {"A": "O texto diz o contrário: a língua **não** é mais falada na região de origem, que foi incorporada à Polônia.",
         "C": "O texto não compara a língua falada no Brasil com a da Europa; diz apenas que ela se mantém aqui.",
         "D": "Não há relação entre a língua e um suposto isolamento da Polônia.",
         "E": "Quem foi dispersada foi a população (\"os sobreviventes dispersados pela Polônia\"), não a língua."},
        "Em questões \"de acordo com o texto\", procure a frase que **repete** a ideia central. Aqui: \"a língua permanece viva no Brasil\".",
        [rec("mem44", "correta", "Memorize Vestibular"), rec("lingua_pomerana", "enunciado"), rec("imig_pomerana", "analise")],
        [cl(POR, "Estudo do texto", "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Língua pomerana preservada em comunidades brasileiras"),
         cl(POR, FUN, "Elementos da comunicação", "Patrimônio linguístico de imigrantes no Brasil")],
        "**Objetivo:** localizar informação explícita sobre o patrimônio linguístico de imigrantes.\n\n**O que facilita:** a ideia central aparece duas vezes.\n\n**O que dificulta:** quase nada; A e E trocam o que acontece com a região e com o povo.\n\n**Observação sobre o texto:** o fragmento adaptado tem imprecisões históricas que não afetam a resposta. Segundo a Wikipédia, a imigração pomerana para o Brasil começou no **século XIX** (não por causa da Segunda Guerra), e a região de origem é a **Pomerânia**; Pomerode é uma cidade de Santa Catarina. Vale comentar com os alunos.\n\n**Dados do INEP:** habilidade H20 (reconhecer a importância do patrimônio linguístico para a preservação da memória e da identidade nacional); facílima (cerca de 480 pontos). Segundo dados divulgados pela Memorize, cerca de 84% acertaram.",
        "Pergunte quais línguas além do português são faladas no Brasil (indígenas, de imigrantes, Libras) e localize-as num mapa. Depois, apresente a cooficialização de línguas em municípios, como o pomerano em cidades do Espírito Santo.",
        "O pomerano é língua cooficial em alguns municípios do Espírito Santo e é ensinado em escolas por meio de um programa de educação pomerana. O Brasil reconhece cada vez mais as línguas minoritárias como patrimônio cultural.",
        recp("lingua_pomerana", "imig_pomerana", "lingua_minoritaria", "mem44"),
        (MEM.format(n=44), INEP)),
    "45": mc(
        "Poema \"Da calma e do silêncio\", de Conceição Evaristo. O eu lírico pede: **\"Quando eu morder / a palavra, / por favor, / não me apressem, / quero mascar, / rasgar entre os dentes, / a pele, os ossos, o tutano / do verbo\"**. E também: quando os pés \"abrandarem na marcha\", **\"não me forcem\"**, \"deixem-me quieta\"; há \"mundos submersos / que só o silêncio / da poesia penetra\".\n\nA pergunta: o que o eu lírico defende sobre a poesia?",
        "O eu lírico pede **calma** e **tempo**: quer \"mascar\" a palavra devagar até chegar ao \"âmago das coisas\" e não aceita ser apressado. A poesia, para ele, **requer um tempo próprio** para amadurecer e alcançar sua **plenitude** (\"o âmago\", \"os mundos submersos\"). Resposta **D**.",
        {"A": "O poema não fala em limites da palavra; ao contrário, diz que a palavra trabalhada com calma chega ao \"âmago das coisas\".",
         "B": "Não há angústia: o eu lírico pede calma e silêncio, num tom sereno.",
         "C": "O poema não fala de engajamento social; fala do tempo interior da criação.",
         "E": "\"Mundos submersos\" e \"âmago das coisas\" até sugerem uma dimensão profunda; o poema não pede que a poesia se afaste disso."},
        "O **título** do poema já é a pista: \"Da calma e do silêncio\". Procure a alternativa que combina com ele.",
        [rec("ng45", "correta", "No Gabarito"), rec("mem45", "analise", "Memorize Vestibular"), rec("escritoras", "enunciado")],
        [cl(POR, LIT, GEN, "Metapoesia de Conceição Evaristo: o tempo próprio da palavra"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Reflexão sobre o fazer poético")],
        "**Objetivo:** interpretar a concepção de poesia expressa num poema metalinguístico.\n\n**O que facilita:** o título e os pedidos repetidos (\"não me apressem\", \"não me forcem\").\n\n**O que dificulta:** quem conhece a obra engajada de Conceição Evaristo pode marcar C por associação com a autora, e não pelo poema.\n\n**Dados do INEP:** habilidade H16 (relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário); fácil (cerca de 541 pontos). Segundo dados divulgados pela Memorize e pelo No Gabarito, cerca de 58% a 59% acertaram.",
        "Leia o poema devagar, em voz alta, respeitando as quebras de verso. Depois, peça que os alunos escolham uma palavra e a \"mastiguem\" por escrito: sons, sentidos, memórias ligadas a ela. O exercício mostra o que o poema descreve.",
        "Conceição Evaristo, autora de *Ponciá Vicêncio*, criou o conceito de \"escrevivência\" (a escrita a partir da vivência de mulheres negras) e recebeu a Ordem do Mérito Cultural em 2025.",
        recp("ponciav", "escritoras", "mem45"),
        (NG45, MEM.format(n=45), INEP)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém, 1º dia (caderno 1, azul): questões 1 a 5 de inglês e de espanhol."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D1_CD1"
ING, ESP = "Língua Inglesa", "Língua Espanhola"
LE = "Língua estrangeira: leitura e gramática (complemento)"
LIT = "Estudo do texto literário"
GEN = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2025_PV_impresso_D3_CD1.pdf"
MEMO = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-1-questao-{s}"

novo("inep_prova", "Caderno de questões do 1º dia, aplicação de Belém (INEP, PDF)", INEP, "apostila")
novo("memo3i", "Questão 3 (inglês): resolução passo a passo", MEMO.format(s="3-ingles"), "comentario")
novo("memo4i", "Questão 4 (inglês): resolução passo a passo", MEMO.format(s="4-ingles"), "comentario")
novo("memo1e", "Questão 1 (espanhol): resolução passo a passo", MEMO.format(s="1-espanhol"), "comentario")
novo("memo3e", "Questão 3 (espanhol): resolução passo a passo", MEMO.format(s="3-espanhol"), "comentario")
novo("hpm1e", "Questão 1 (espanhol) resolvida e comentada", "https://hplusmed.com.br/resolve/enem/2025/belem/questao-1-espanhol/", "comentario")
novo("hpm3e", "Questão 3 (espanhol) resolvida e comentada", "https://hplusmed.com.br/resolve/enem/2025/belem/questao-3-espanhol/", "comentario")
novo("pfn3i", "Questão 3 (inglês): comentário", "https://profinho.com.br/blog/questao/linguagens/enem-2025-para/dia-1-questao-3-ingles", "comentario")
novo("pfn4i", "Questão 4 (inglês): comentário", "https://profinho.com.br/blog/questao/linguagens/enem-2025-para/dia-1-questao-4-ingles", "comentario")
novo("pfn1e", "Questão 1 (espanhol): comentário", "https://profinho.com.br/blog/questao/linguagens/enem-2025-para/dia-1-questao-1-espanhol", "comentario")
novo("enb4i", "Comentário da questão da poção do amor (myself)", "https://enembulando.com.br/questoes/nessa-historia-em-quadrinhos-o-vocabulo", "comentario")
novo("rafa3e", "Questão 3 de espanhol (aplicação COP30) comentada", "https://profrafaelteixeira.com.br/banco-de-questoes/enem-cop30-espanhol/2025/questao-3/", "comentario")
novo("yt5e", "Videoaula: Las tinieblas de tu memoria negra (aplicação COP 30, caderno azul)", "https://www.youtube.com/watch?v=g7XQwmU-kf0", "video")
novo("estuda1i", "Banco de questões de inglês com o item de Still I Rise", "https://app.estuda.com/questoes/?cat=7&subcat=5700&subcat2=1287", "comentario")
novo("warles_ing", "Língua Inglesa V (blog com o item do casal mexicano-esloveno, 2017)", "https://profwarles.blogspot.com/2017/08/lingua-inglesa-v.html", "comentario")
novo("angelou", "Maya Angelou", "https://pt.wikipedia.org/wiki/Maya_Angelou", "wikipedia")
novo("anafora", "Anáfora (figura de linguagem)", "https://pt.wikipedia.org/wiki/An%C3%A1fora", "wikipedia")
novo("figura_ling", "Figura de linguagem", "https://pt.wikipedia.org/wiki/Figura_de_linguagem", "wikipedia")
novo("multiling", "Multilinguismo (inclui bilinguismo)", "https://pt.wikipedia.org/wiki/Multilinguismo", "wikipedia")
novo("chicano", "Chicano (cultura mexicano-americana; cita The House on Mango Street)", "https://pt.wikipedia.org/wiki/Chicano", "wikipedia")
novo("esp_eua", "Língua espanhola nos Estados Unidos", "https://pt.wikipedia.org/wiki/L%C3%ADngua_espanhola_nos_Estados_Unidos", "wikipedia")
novo("nauatle", "Língua náuatle", "https://pt.wikipedia.org/wiki/L%C3%ADngua_n%C3%A1uatle", "wikipedia")
novo("amerindios", "Povos ameríndios", "https://pt.wikipedia.org/wiki/Povos_amer%C3%ADndios", "wikipedia")
novo("povos_lista", "Lista de povos indígenas na América por país e população", "https://pt.wikipedia.org/wiki/Lista_de_povos_ind%C3%ADgenas_na_Am%C3%A9rica_por_pa%C3%ADs_e_popula%C3%A7%C3%A3o", "wikipedia")
novo("guine_eq", "Guiné Equatorial", "https://pt.wikipedia.org/wiki/Guin%C3%A9_Equatorial", "wikipedia")
novo("guine_esp", "Guiné Espanhola (período colonial)", "https://pt.wikipedia.org/wiki/Guin%C3%A9_Espanhola", "wikipedia")
novo("bullying", "Bullying", "https://pt.wikipedia.org/wiki/Bullying", "wikipedia")
novo("violencia_escolar", "Violência escolar no Brasil", "https://pt.wikipedia.org/wiki/Viol%C3%AAncia_escolar_no_Brasil", "wikipedia")

F = {
    "1-ingles": mc(
        "O poema é um trecho de **Still I Rise** (\"Ainda assim eu me levanto\"), de Maya Angelou, poeta afro-americana. A voz do poema fala de um passado de vergonha, dor, terror e medo ligado à escravidão, e a cada estrofe responde com a mesma frase: **\"I rise\"** (\"eu me levanto\").\n\nA pergunta: que recurso a autora usa para sugerir a **superação** da opressão racial?",
        "\"I rise\" aparece **várias vezes**, sempre depois de uma imagem de sofrimento, e o poema termina com a frase repetida três vezes seguidas. A repetição funciona como um refrão de resistência: cada dor citada é respondida com um \"eu me levanto\". O efeito é de **insistência e força**, que é exatamente a ideia de superação. Resposta **B**.\n\nEsse tipo de repetição no começo ou no fim de versos tem nome: **anáfora** (ou repetição enfática).",
        {"A": "A rima entre \"wide\" e \"tide\" dá sonoridade a dois versos, mas é pontual; não é ela que constrói a ideia de superação ao longo do poema.",
         "C": "\"I'm a black ocean\" é uma metáfora de força e grandeza, mas aparece uma vez só. O recurso que atravessa o poema inteiro e marca a superação é a repetição de \"I rise\".",
         "D": "\"Nights of terror and fear\" descreve o passado de opressão, aquilo que está sendo deixado para trás. E não há exagero aí: é uma descrição da violência sofrida.",
         "E": "Não há ironia em \"the gifts that my ancestors gave\". A voz do poema valoriza de verdade a herança dos antepassados."},
        "Quando uma palavra ou frase se repete muito num poema, pergunte: **o que essa repetição reforça?** Aqui, cada \"I rise\" responde a uma dor.",
        [rec("anafora", "correta"), rec("angelou", "enunciado"), rec("figura_ling", "C"), rec("estuda1i", "analise", "Estuda.com")],
        [cl(ING, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Repetição enfática (anáfora) em Still I Rise, de Maya Angelou"),
         cl(ING, LE, "Compreensão global do texto", "Poema de resistência à opressão racial")],
        "**Objetivo:** reconhecer o recurso expressivo que sustenta o sentido central de um poema em língua inglesa.\n\n**O que facilita:** a frase \"I rise\" é curta, fácil de traduzir e salta aos olhos no texto.\n\n**O que dificulta:** as outras alternativas citam recursos que **existem** no poema (rima, metáfora); o aluno precisa escolher o que constrói a ideia pedida (superação), não só um recurso presente.\n\n**Dados do INEP:** habilidade H7; nível fácil. Não foram encontradas resoluções específicas desta aplicação; o mesmo item aparece em bancos de questões on-line (Estuda.com).",
        "Leia o poema completo em voz alta com a turma, pedindo que todos falem juntos só o \"I rise\". Depois discuta: que efeito a repetição cria? Compare com refrões de raps e sambas de protesto que os alunos conhecem.",
        "Maya Angelou (1928-2014) é uma das vozes mais conhecidas da literatura afro-americana. Still I Rise continua sendo recitado em atos contra o racismo e em celebrações do movimento negro.",
        recp("angelou", "anafora"),
        ("https://app.estuda.com/questoes/?cat=7&subcat=5700&subcat2=1287", INEP)),
    "2-ingles": mc(
        "O autor é esloveno e mora no México com a companheira, que é mexicana. Quando a filha nasceu, o casal decidiu que ela cresceria **com as duas culturas e as duas línguas**. Como moram no México, é o pai quem se esforça mais: ele **só fala esloveno** com a filha, mesmo perto de outras pessoas. Ele admite que ela ainda responde em espanhol, mas entende tudo e mostra cada vez mais interesse pela língua.\n\nA pergunta: o que o texto destaca?",
        "Todo o esforço do pai é para que a filha **não perca a herança eslovena**, ao mesmo tempo em que cresce mexicana. Expressões como \"embrace both cultures with the same respect\" (abraçar as duas culturas com o mesmo respeito) mostram o objetivo: transmitir às novas gerações as **duas heranças culturais** da família. Resposta **E**.",
        {"A": "O texto não valoriza só os costumes locais (mexicanos). Ao contrário: o esforço do pai é justamente para manter viva a cultura que **não** é a local.",
         "B": "A menina convive com outras pessoas, mas o foco não é a necessidade de interação social; é a transmissão de língua e cultura dentro da família.",
         "C": "\"Legitimar valores nacionais\" sugeriria defender uma nação acima da outra. O casal quer o contrário: as duas culturas com **o mesmo** respeito.",
         "D": "Não há menção a trabalho ou carreira. O bilinguismo aparece como herança familiar, não como qualificação profissional."},
        "Procure no texto **o objetivo** de quem escreve. Aqui ele aparece logo no começo: \"embrace both cultures\".",
        [rec("multiling", "correta"), rec("warles_ing", "analise", "Blog do Prof. Warles")],
        [cl(ING, LE, "Aspectos culturais e interculturalidade", "Família bicultural e transmissão de herança linguística"),
         cl(ING, LE, "Compreensão global do texto", "Identificação do tema central de um relato pessoal")],
        "**Objetivo:** identificar o tema central de um relato pessoal sobre bilinguismo em família.\n\n**O que facilita:** o tema é anunciado na primeira frase.\n\n**O que dificulta:** o texto é longo para o padrão da prova de inglês, e C (valores nacionais) parece próximo de E para quem lê rápido.\n\n**Dados do INEP:** habilidade H8; nível mediano. Não foram encontradas resoluções desta aplicação; o mesmo texto e as mesmas alternativas aparecem num blog de questões de 2017 (Prof. Warles), o que indica um item reaproveitado.",
        "Pergunte quem na turma tem avós ou pais de outra região ou país, ou que falem uma língua indígena, e que palavras ou costumes da família eles conhecem. Ligue ao texto: o que se perde quando uma língua deixa de ser passada adiante?",
        "Muitas famílias de imigrantes no Brasil (japoneses, italianos, alemães, sírio-libaneses, venezuelanos) vivem a mesma questão. Línguas de imigração e línguas indígenas correm risco quando deixam de ser faladas em casa.",
        recp("multiling"),
        ("https://profwarles.blogspot.com/2017/08/lingua-inglesa-v.html", "https://app.estuda.com/questoes/?inicio=21&cat=7&subcat=6275", INEP)),
    "3-ingles": mc(
        "O cartum mostra o primeiro dia de uma criança no jardim de infância (\"Welcome to kindergarten!\"). Ela reclama com a professora: \"Você está dizendo que vai levar **13 anos para instalar minha educação**? Que **software ultrapassado** essa escola usa?\"\n\nA pergunta: o que o cartum busca criticar?",
        "A graça está no **olhar da criança**: ela trata a educação como se fosse um programa de computador, que deveria \"instalar\" em minutos. Quem parece estranho não é a escola, é a **expectativa de rapidez** dela, típica de quem cresceu com tudo instantâneo. O cartum usa essa fala para criticar o **imediatismo da sociedade atual**, que espera resultados rápidos até para algo que exige tempo, como aprender. Resposta **B**.",
        {"A": "A criança não mostra descontrole emocional; ela faz uma reclamação lógica dentro da visão de mundo dela. O alvo é a mentalidade, não a maturidade emocional.",
         "C": "A professora não aparece mandando ou impondo nada. O cartum não trata de hierarquia entre professor e aluno.",
         "D": "Não há computadores quebrados ou velhos na cena. \"Outdated software\" é uma metáfora da criança, não uma denúncia sobre equipamentos.",
         "E": "É a armadilha da questão: levar \"outdated software\" ao pé da letra. O humor vem da **expectativa exagerada** da criança, não de um defeito real da escola."},
        "Em cartuns, pergunte **de quem é o ponto de vista** e se ele deve ser levado a sério. Aqui, a fala da criança é o que está sendo satirizado.",
        [rec("memo3i", "correta", "Memorize Vestibular"), rec("pfn3i", "E", "Profinho")],
        [cl(ING, GEN, "função sociocomunicativa do gênero", "Cartum: crítica ao imediatismo pela fala de uma criança"),
         cl(ING, LE, "Vocabulário e expressões em contexto", "Metáfora tecnológica: install, outdated software")],
        "**Objetivo:** perceber a crítica de um cartum que usa a ironia.\n\n**O que facilita:** o vocabulário é simples e conhecido (install, software).\n\n**O que dificulta:** a leitura literal leva a E (\"desatualização dos métodos\"), que parece concordar com a fala da criança. É preciso perceber que a fala é o alvo da crítica.\n\n**Dados do INEP:** habilidade H7; nível difícil, o que confirma a força da armadilha.",
        "Mostre o cartum sem a legenda e peça hipóteses sobre a fala. Depois revele a legenda e pergunte: quem o cartunista está criticando, a escola ou a criança? Peça exemplos de \"imediatismo\" no cotidiano (vídeos acelerados, respostas instantâneas).",
        "O debate sobre atenção curta e consumo rápido de conteúdo (vídeos curtos, notificações) ganhou força nos últimos anos, inclusive com a restrição ao uso de celulares nas escolas brasileiras a partir de 2025.",
        recp("memo3i"),
        (MEMO.format(s="3-ingles"), "https://profinho.com.br/blog/questao/linguagens/enem-2025-para/dia-1-questao-3-ingles", "https://enembulando.com.br/questoes/esse-cartum-que-ilustra-uma-situacao-escolar", INEP)),
    "4-ingles": mc(
        "Na tirinha, uma bruxinha anuncia, feliz: \"Terminei minha **poção do amor**!\". A outra personagem pergunta: \"Quem você vai fazer te amar?\". A bruxinha responde: **\"Myself!!!\"** (\"Eu mesma!\") e, no último quadro, bebe a poção com entusiasmo.\n\nA pergunta: a que ideia a palavra \"myself\" remete?",
        "A pergunta esperava o nome de outra pessoa. A surpresa é que a bruxinha quer **amar a si mesma**. Ela não prejudica ninguém e não se acha superior: só quer gostar de si. Isso é **autoestima**. Resposta **B**.",
        {"A": "Egoísmo é pensar só em si **à custa dos outros**. A bruxinha não tira nada de ninguém.",
         "C": "Autoridade é poder de mandar. Nada na tirinha fala de comando.",
         "D": "Narcisismo é admiração exagerada por si mesmo, quase doentia. O tom da tirinha é leve e positivo; a ideia é de amor-próprio, não de vaidade excessiva.",
         "E": "Autopreservação é se proteger de perigos. A poção não tem a ver com sobrevivência."},
        "Entre alternativas parecidas (autoestima × narcisismo × egoísmo), observe o **tom do texto**: positivo e leve aponta para o sentido saudável.",
        [rec("memo4i", "correta", "Memorize Vestibular"), rec("enb4i", "D", "Enembulando"), rec("pfn4i", "analise", "Profinho")],
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Pronome reflexivo myself e a ideia de amor-próprio"),
         cl(ING, "Estudo do texto", "modos de organização da composição textual", "Quebra de expectativa no desfecho da tirinha")],
        "**Objetivo:** atribuir sentido a uma palavra a partir do contexto e do humor da tirinha.\n\n**O que facilita:** a palavra é conhecida e a imagem final ajuda.\n\n**O que dificulta:** egoísmo e narcisismo também falam de \"si mesmo\"; o aluno precisa avaliar o tom (positivo) para escolher.\n\n**Dados do INEP:** habilidade H5; nível mediano.",
        "Faça uma escala no quadro: autoestima → vaidade → narcisismo → egoísmo. Peça que os alunos posicionem frases e situações. Aproveite para revisar os pronomes reflexivos (myself, yourself, herself).",
        "Campanhas de saúde mental para jovens (como o Setembro Amarelo) costumam tratar de autoestima e autocuidado. A tirinha brinca com o tema de forma leve.",
        recp("memo4i", "enb4i"),
        (MEMO.format(s="4-ingles"), "https://profinho.com.br/blog/questao/linguagens/enem-2025-para/dia-1-questao-4-ingles", "https://enembulando.com.br/questoes/nessa-historia-em-quadrinhos-o-vocabulo", INEP)),
    "5-ingles": mc(
        "O trecho é do livro **The House on Mango Street**, de Sandra Cisneros. A narradora, uma menina de família mexicana nos Estados Unidos, fala do próprio nome: em inglês ele significa \"esperança\"; em espanhol, \"letras demais\", tristeza, espera. Ela o associa a uma cor, a um número, às músicas mexicanas do pai e, principalmente, à **bisavó**, de quem herdou o nome.\n\nA pergunta: o que a reflexão da narradora destaca?",
        "Ao pensar no nome, a narradora pensa em **quem ela é**: filha de duas línguas, neta de uma tradição familiar, herdeira de uma bisavó \"selvagem\" que não quis se casar. O nome reúne língua, família, cultura e destino. Ela está construindo a própria **identidade**. Resposta **E**.",
        {"A": "Ela compara o nome em inglês e em espanhol, mas não defende o valor de falar várias línguas. As duas línguas são um caminho para falar de si.",
         "B": "O pai fazendo a barba aparece, mas é um detalhe. O foco não é a rotina da família.",
         "C": "\"Letras demais\" é uma impressão da menina sobre o nome, não uma reflexão sobre a dificuldade da língua espanhola.",
         "D": "Ela fala de som (músicas \"like sobbing\"), mas para descrever sentimentos, não para elogiar a sonoridade do nome."},
        "Texto em primeira pessoa que fala de nome, família e origem? A resposta costuma girar em torno de **identidade**.",
        [rec("chicano", "correta"), rec("esp_eua", "A"), rec("warles_ing", "analise", "Blog do Prof. Warles")],
        [cl(ING, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Narrativa em primeira pessoa e construção da identidade (Sandra Cisneros)"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Identidade de uma menina mexicano-americana")],
        "**Objetivo:** interpretar uma reflexão literária sobre nome e identidade.\n\n**O que facilita:** o texto é curto e o tema (o próprio nome) é concreto.\n\n**O que dificulta:** A e C usam elementos reais do texto (as duas línguas), atraindo quem não sintetiza a ideia geral.\n\n**Dados do INEP:** habilidade H6; nível mediano. Não foram encontradas resoluções desta aplicação; o mesmo item aparece num blog de questões de 2017 (Prof. Warles).",
        "Peça que cada aluno escreva um parágrafo curto \"Meu nome\", imitando Cisneros: o que o nome significa, de quem veio, que cor ou som teria. É uma boa atividade de escrita criativa e de leitura literária ao mesmo tempo.",
        "The House on Mango Street é leitura escolar comum nos Estados Unidos e um clássico da literatura chicana, que trata da experiência de mexicanos e descendentes no país.",
        recp("chicano", "esp_eua"),
        ("https://profwarles.blogspot.com/2017/08/lingua-inglesa-v.html", INEP)),
    "1-espanhol": mc(
        "A tirinha tem dois quadros com a **mesma ligação** da escola: \"Sr. Lorente, temos que falar sobre o seu filho\".\n- **ANTES:** o pai responde \"Saio agora do escritório. Chego em 20 minutos\".\n- **AGORA:** ele responde \"Ei, eu estou trabalhando! A gente conversa na festa de fim de ano\".\n\nA pergunta: que crítica a tirinha faz?",
        "A comparação \"antes × agora\" mostra uma mudança de atitude: antes, um problema do filho na escola fazia o pai largar o trabalho na hora; agora, ele adia a conversa para uma festa. A tirinha critica o fato de a **vida escolar dos filhos ter deixado de ser prioridade** para os responsáveis. Resposta **B**.",
        {"A": "O pai ainda pretende ir à festa de fim de ano. O problema não é faltar a eventos, é não dar atenção quando a escola chama.",
         "C": "A cena atual tem computador, mas a tecnologia não decide nada. O que muda é a prioridade do pai.",
         "D": "Não há briga entre escola e família. A escola faz o mesmo pedido nas duas cenas; quem muda é o pai.",
         "E": "Nas duas cenas o contato é por telefone. A tirinha não fala de resolver problemas pela internet."},
        "Em tirinhas \"antes × agora\", descubra **o que mudou** entre os quadros. A crítica está nessa diferença.",
        [rec("memo1e", "correta", "Memorize Vestibular"), rec("hpm1e", "analise", "Hplusmed"), rec("pfn1e", "C", "Profinho")],
        [cl(ESP, GEN, "função sociocomunicativa do gênero", "Tirinha comparativa (antes × agora) com crítica social"),
         cl(ESP, LE, "Compreensão global do texto", "Relação família-escola e prioridade dos responsáveis")],
        "**Objetivo:** identificar a crítica social construída pela comparação entre dois quadros.\n\n**O que facilita:** as falas são curtas e o recurso \"antes/agora\" está escrito na tirinha.\n\n**O que dificulta:** C e E exploram detalhes visuais (computador) que mudaram entre os quadros, mas não são o centro da crítica.\n\n**Dados do INEP:** habilidade H6; nível mediano.",
        "Peça que os alunos criem um terceiro quadro: \"E no futuro?\". Discuta como a participação das famílias na escola mudou e o que a escola pode fazer para aproximá-las (reuniões em horários alternativos, grupos de mensagem).",
        "A participação da família na vida escolar aparece em pesquisas como fator associado ao desempenho dos estudantes. Escolas brasileiras têm testado reuniões on-line e à noite para alcançar responsáveis que trabalham.",
        recp("memo1e", "hpm1e"),
        (MEMO.format(s="1-espanhol"), "https://hplusmed.com.br/resolve/enem/2025/belem/questao-1-espanhol/", "https://profinho.com.br/blog/questao/linguagens/enem-2025-para/dia-1-questao-1-espanhol", INEP)),
    "2-espanhol": mc(
        "O autor de um artigo sobre **bullying** (\"acoso escolar\") conta que conversou com um especialista. Segundo esse especialista, por trás do comportamento da criança que agride costuma haver **lares expostos à violência** e pais que **não colocam limites** nos filhos. Depois o autor pede que as famílias deem o exemplo e que ninguém grave agressões só para ganhar \"likes\".\n\nA pergunta: ao dizer que a conversa \"me dio luces\" (me deu luzes, me esclareceu), a que momento o autor se refere?",
        "A expressão aparece logo no começo: a conversa \"me deu luzes sobre o que fazer se, **na família**, encontramos alguém que pratica essa agressão\". E o que ele aprendeu foi que o agressor costuma vir de um **contexto familiar** de violência e falta de limites. O esclarecimento foi perceber a importância de **olhar para a família do agressor**. Resposta **A**.",
        {"B": "O texto cita a depressão das vítimas, mas como consequência do bullying. O \"esclarecimento\" do autor não foi sobre tratamento.",
         "C": "Repudiar a violência aparece no fim do texto como atitude geral, não como aquilo que a conversa lhe ensinou.",
         "D": "O autor consultou um especialista, mas a expressão não se refere ao valor de consultá-lo; refere-se ao que aprendeu na conversa.",
         "E": "Gravar agressões para ganhar likes é criticado no segundo parágrafo, mas não é o assunto da conversa que \"lhe deu luzes\"."},
        "Para expressões idiomáticas, leia **a frase inteira** em que ela aparece. Aqui, o complemento (\"sobre qué hacer si en la familia...\") já entrega o assunto.",
        [rec("bullying", "correta"), rec("violencia_escolar", "E"), rec("inep_prova", "enunciado")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Expressão idiomática \"dar luces\" (esclarecer)"),
         cl(ESP, "Estudo dos aspectos linguísticos em diferentes textos", "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)", "Retomada da expressão pelo conteúdo que ela introduz")],
        "**Objetivo:** atribuir sentido a uma expressão idiomática a partir do contexto.\n\n**O que facilita:** o próprio texto explica o que o autor aprendeu logo depois da expressão.\n\n**O que dificulta:** todas as alternativas citam assuntos que aparecem no texto (depressão, vídeos, especialista); só uma corresponde ao que a conversa esclareceu.\n\n**Dados do INEP:** habilidade H5; nível fácil. Não foram encontradas resoluções publicadas desta questão; a resolução acima é própria.\n\n**Atenção ao banco:** as alternativas foram extraídas com as quebras de linha deslocadas (o fim de cada alternativa aparece no começo da seguinte). O sentido foi conferido no caderno oficial do INEP.",
        "Liste no quadro expressões com luz em português e espanhol (\"dar uma luz\", \"dar a luz\", \"dar luces\", \"sacar a la luz\") e peça que os alunos descubram os sentidos. Depois, debata o papel de quem grava e compartilha vídeos de agressão.",
        "A Lei nº 14.811/2024 incluiu o bullying e o cyberbullying no Código Penal brasileiro. O debate sobre vídeos de brigas escolares divulgados nas redes sociais continua atual.",
        recp("bullying", "violencia_escolar"),
        ("https://app.estuda.com/questoes/?inicio=8&cat=9&subcat=5704", INEP)),
    "3-espanhol": mc(
        "O cartaz \"Literatura universal em línguas indígenas\" lista clássicos (O Patinho Feio, O Pequeno Príncipe, Dom Quixote, El Llano en llamas, poesias de William Blake, Sor Juana Inés de la Cruz) e as **línguas originárias do México** para as quais foram traduzidos: otomi, náuatle, maia, mazahua, purépecha e outras. O texto do alto diz que essa tradução é fundamental para **dar acesso** às comunidades que falam essas línguas.\n\nA pergunta: qual é a função social do cartaz?",
        "O próprio cartaz explica: traduzir obras literárias para línguas originárias **dá acesso** à literatura a comunidades que falam essas línguas. Ele mostra exemplos desse esforço. A função é **democratizar os clássicos** por meio da tradução. Resposta **E**.",
        {"A": "As obras são clássicas, mas o cartaz não é uma lista de recomendação para crianças e jovens. O foco está nas traduções.",
         "B": "É o contrário: as obras não são indígenas; são clássicos universais **traduzidos** para línguas indígenas.",
         "C": "O cartaz cita várias línguas, mas enumerá-las não é o objetivo; elas aparecem para mostrar o alcance das traduções.",
         "D": "O cartaz não fala de mercado editorial nem de políticas públicas de leitura."},
        "Quando o próprio texto diz para que serve (\"es fundamental para dar acceso...\"), use essa frase como ponto de partida.",
        [rec("memo3e", "correta", "Memorize Vestibular"), rec("hpm3e", "analise", "Hplusmed"), rec("nauatle", "B"), rec("rafa3e", "dica", "Prof. Rafael Teixeira")],
        [cl(ESP, GEN, "função sociocomunicativa do gênero", "Cartaz de divulgação: traduções de clássicos para línguas originárias"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Diversidade linguística do México e acesso à literatura")],
        "**Objetivo:** identificar a função social de um cartaz informativo.\n\n**O que facilita:** o texto do cartaz diz explicitamente seu propósito.\n\n**O que dificulta:** B inverte a relação (obras indígenas × obras traduzidas para línguas indígenas).\n\n**Dados do INEP:** habilidade H7; nível fácil.",
        "Pergunte quais línguas indígenas são faladas no Brasil e se os alunos conhecem livros traduzidos para elas. Proponha uma pesquisa rápida sobre materiais didáticos bilíngues em escolas indígenas.",
        "A ONU declarou 2022-2032 a Década Internacional das Línguas Indígenas. No Brasil, a Constituição garante às comunidades indígenas o uso de suas línguas maternas no ensino.",
        recp("nauatle", "memo3e"),
        (MEMO.format(s="3-espanhol"), "https://hplusmed.com.br/resolve/enem/2025/belem/questao-3-espanhol/", "https://profrafaelteixeira.com.br/banco-de-questoes/enem-cop30-espanhol/2025/questao-3/", "https://profinho.com.br/blog/questao/linguagens/enem-2025-para/dia-1-questao-3-espanhol", INEP)),
    "4-espanhol": mc(
        "No poema \"América morena\", o eu lírico diz: \"Sou guarani no Paraguai e aimará na minha Bolívia, sou guajiro na Venezuela e no Uruguai sou charrua...\". Ele percorre vários países e, em cada um, se identifica com um **povo**: kuna, xingu, cholo, mapuche, inca, pampas. Depois se compara a elementos da natureza.\n\nA pergunta: ao assumir várias identidades, o que o eu lírico ressalta?",
        "Guarani, aimará, guajiro, charrua, mapuche, inca: todos são **povos originários** (indígenas) da América do Sul. Ao dizer \"sou\" cada um deles, o eu lírico mostra que a identidade do continente é formada por esses povos. Resposta **E**.",
        {"A": "A natureza aparece nos últimos versos (monte, Amazonas, condor), mas a maior parte do poema é dedicada aos povos, e não só aos Andes.",
         "B": "Alguns nomes também designam línguas (guarani, aimará), mas o poema fala das **pessoas** e povos, não das línguas.",
         "C": "Os países são citados para situar cada povo. A geografia é o pano de fundo, não o que está sendo ressaltado.",
         "D": "Animais aparecem só no final (hornero, colibri, condor). Não é o foco das \"várias identidades\"."},
        "Repare **com o que** o eu lírico se identifica em cada verso (\"soy Guaraní\", \"soy Mapuche\"). O que essas palavras têm em comum?",
        [rec("amerindios", "correta"), rec("povos_lista", "B"), rec("inep_prova", "enunciado")],
        [cl(ESP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Enumeração de povos originários e identidade latino-americana"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Povos indígenas da América do Sul")],
        "**Objetivo:** reconhecer o efeito da enumeração de povos num poema.\n\n**O que facilita:** muitos nomes são conhecidos (guarani, inca, mapuche), e o verso em português (\"Sou Xingu no meu Brasil\") ajuda.\n\n**O que dificulta:** quem não reconhece os nomes como povos pode pensar em línguas (B) ou em geografia (C).\n\n**Dados do INEP:** habilidade H8; nível fácil. Não foram encontradas resoluções publicadas desta questão; a resolução acima é própria.",
        "Distribua um mapa da América do Sul e peça que os alunos localizem os povos citados no poema. Depois, peça que escrevam uma estrofe no mesmo modelo com povos indígenas do próprio estado.",
        "A questão foi aplicada em Belém, sede da COP30 em 2025, conferência em que a participação de povos indígenas da Amazônia e de toda a América do Sul foi um dos temas centrais.",
        recp("amerindios", "povos_lista"),
        ("https://app.estuda.com/questoes/?inicio=189&subcat=5704", INEP)),
    "5-espanhol": mc(
        "O texto é um trecho do romance **Las tinieblas de tu memoria negra**, do escritor da Guiné Equatorial Donato Ndongo-Bidyogo. O enunciado explica que o livro retrata o país na época da **dominação espanhola** e a atuação dos missionários, que impuseram novos valores e outra religião.\n\nNo diálogo, um padre reitor pressiona um jovem a seguir a vida religiosa. O jovem hesita, fala em orgulho, duvida; o padre insiste que Deus o chama. No fim, o narrador percebe que \"estava escapando para sempre\" daquele caminho.\n\nA pergunta: o que o diálogo evidencia?",
        "O diálogo mostra a **pressão** do missionário estrangeiro sobre o jovem africano: o padre conduz a conversa, transforma as dúvidas do rapaz em \"fraqueza\" e insiste que ele tem uma missão. O jovem fica dividido, turvado, triste, e acaba se afastando. É o **conflito** de um jovem equato-guineano diante de **costumes religiosos impostos de fora**, exatamente o tema que o enunciado anuncia. Resposta **E**.",
        {"A": "A \"dura etapa\" de que o padre fala é a vocação religiosa, não a escolha de uma carreira universitária.",
         "B": "Não há diversidade religiosa no diálogo: só uma religião (a cristã, trazida pelos missionários) está em jogo, e ela é imposta.",
         "C": "O padre até mostra \"simpatia\", mas o que domina é a insistência e a pressão, não um cuidado exagerado com os sentimentos do jovem.",
         "D": "O texto não elogia os estrangeiros. O enunciado fala em imposição de valores, e o diálogo mostra essa imposição."},
        "Leia com atenção o **texto que o ENEM escreve antes da pergunta**: ele já dá o contexto (dominação espanhola, imposição de valores) que guia a resposta.",
        [rec("guine_esp", "correta"), rec("guine_eq", "enunciado"), rec("yt5e", "analise", "YouTube")],
        [cl(ESP, LIT, "produção literária e processo social", "Romance da Guiné Equatorial: colonização espanhola e imposição religiosa"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Literatura africana em língua espanhola")],
        "**Objetivo:** relacionar um diálogo literário ao contexto histórico informado no enunciado (colonização e missões religiosas).\n\n**O que facilita:** o enunciado explica o contexto e quase antecipa a resposta.\n\n**O que dificulta:** o texto é longo e o vocabulário religioso (\"rector\", \"reverencia\", \"humildad\") pode atrapalhar; C atrai quem lê a \"simpatia\" do padre de forma literal.\n\n**Dados do INEP:** habilidade H6; nível mediano. Não foram encontradas resoluções escritas desta questão; há uma videoaula sobre ela no YouTube.",
        "Mostre no mapa a Guiné Equatorial, o único país africano que tem o espanhol como língua oficial. Pergunte: como a língua do colonizador chegou lá? Compare com Angola e Moçambique (português) e discuta o papel das missões religiosas na colonização.",
        "A Guiné Equatorial é o único país da África com o espanhol como língua oficial e também faz parte da Comunidade dos Países de Língua Portuguesa (CPLP) desde 2014.",
        recp("guine_eq", "guine_esp"),
        ("https://www.youtube.com/watch?v=g7XQwmU-kf0", "https://download.inep.gov.br/enem/provas_e_gabaritos/2025_PV_impresso_D3_CD2.pdf", INEP)),
}

salvar(PROVA, F)

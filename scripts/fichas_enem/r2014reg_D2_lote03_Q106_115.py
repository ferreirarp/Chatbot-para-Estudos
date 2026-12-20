#!/usr/bin/env python3
"""ENEM 2014, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 106 a 115 (Linguagens)."""
from base import cl, mc, salvar
from r2014reg_D2_comum import PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/"
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026).
# Assaad: ?p= cujo resumo na busca descreve o conteúdo da questão; em 110 e 111 apareceu o endereço com o número no título.
registrar(106, "eu-acho-um-fato-interessante-ne/", AS + "?p=29708",
          AG + "linguagens/narracao-e-descricao/13-enem-2014-na-transcricao-de-fala-ha-um-breve-relato-de-experiencia-pessoal-no-qual-se-observa-a-frequente.php")
registrar(107, "blog-e-concebido-como-um-espaco-onde-o-blogueiro/", AS + "?p=29710")
registrar(108, "abencoado-seja-o-camelo-dos-brinquedos-de-tostao/", AS + "?p=29712",
          AG + "literatura/modernismo/20-enem-2014-uma-das-diretrizes-do-modernismo-foi-a-percepcao-de-elementos-do-cotidiano-como-materia-de.php")
registrar(109, "talvez-pareca-excessivo-o-escrupulo-do-cotrim/", AS + "?p=29713",
          AG + "literatura/realismo-e-o-naturalismo/05-enem-2014-talvez-pareca-excessivo-o-escrupulo-do-cotrim-a-quem-nao-souber-que-ele-possuia-um-carater.php")
# 110: a resolução do Projeto Agatha classifica a função como fática; não entra como recurso (ver nota do professor).
registrar(110, "escrever-prosa-e-uma-arte-ingrata/", AS + "questao-110-caderno-azul-do-enem-2014/")
registrar(111, "e-se-agua-potavel-acabar/", AS + "questao-111-caderno-azul-do-enem-2014/")
registrar(112, "o-texto-introduz-uma-reportagem-respeito-futuro/", AS + "?p=29729")
registrar(113, "pascoa-de-flores-dia-de-alegria-aquele-povo-foi-tao-afligido/", AS + "?p=29727",
          AG + "literatura/periodo-colonial/02-enem-2014-com-uma-elaboracao-de-linguagem-e-uma-visao-de-mundo-que-apresentam-principios-barrocos-o-soneto.php")
registrar(114, "o-brasil-e-sertanejo-que-tipo-de-musica-simboliza-o-brasil/", AS + "?p=29726",
          AG + "linguagens/estrategias-argumentativas/17-enem-2014-o-texto-objetiva-convencer-o-leitor-de-que-a-configuracao-da-preferencia-musical-dos-brasileiros-nao-e-mais.php")
registrar(115, "para-atingir-o-objetivo-de-recrutar-talentos-esse-texto-publicitario/", AS + "?p=29725")

LP = "Língua Portuguesa"
TXT = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
CTX = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, "
       "temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
CONC = ("associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros "
        "(épico/narrativo, lírico e dramático) e formas diversas")
ARTIC = ("articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado "
         "ao momento de sua produção")

F = {
    106: mc(
        "Transcrição de uma fala gravada para uma pesquisa sobre a língua falada em Natal. A pessoa conta como os pais se conheceram: o avô morreu num acidente, o tio foi trabalhar no Banco do Brasil e pediu transferência para perto de Parnaíba (PI), mas o escrivão entendeu \"Paraíba\", e a família foi parar em Mossoró, na rua do pai do narrador. Ao longo do relato, a palavra \"né\" aparece muitas vezes (\"foi como meu pai e minha mãe vieram se conhecer... né...\").\n\nA pergunta: o que é essa repetição de \"né\"?",
        "\"Né\" (redução de \"não é?\") não acrescenta informação ao relato. Ele serve para **checar se o ouvinte está acompanhando** e **mantê-lo envolvido** na conversa, como um \"tá me seguindo?\". Palavras desse tipo se chamam **marcadores conversacionais** e são próprias da **fala espontânea**, de qualquer região e de qualquer nível de escolaridade. A repetição é uma **estratégia típica de manutenção da interação oral**. Resposta **B**.",
        {"A": "Marcadores como \"né\" aparecem na fala de pessoas de todos os níveis de escolaridade; não indicam baixa escolaridade.",
         "C": "\"Né\" não liga ideias por causa, tempo ou oposição; quem faz isso são conectivos como \"porque\" e \"mas\".",
         "D": "O uso de \"né\" é comum no Brasil inteiro, não só no Nordeste.",
         "E": "\"Né\" aparece em pontos variados, inclusive em detalhes sem importância; não destaca a informação principal."},
        "Tente tirar todos os \"né\" do relato. A história muda? Então para que eles servem numa conversa?",
        recs(106),
        [cl(LP, FUN, "Funções da linguagem", "Função fática: marcadores conversacionais (\"né\")"),
         cl(LP, ALP, CTX, "Características da língua falada: transcrição de fala espontânea")],
        prof(106,
             "reconhecer a função do marcador conversacional \"né\" numa transcrição de fala.",
             "o enunciado já aponta a repetição, e retirar os \"né\" não muda o conteúdo do relato.",
             "A e D atraem por preconceito linguístico (escolaridade, região); C atrai quem acha que toda palavra repetida liga ideias.",
             "A H26 pede relacionar as variedades linguísticas a situações específicas de uso social; aqui o passo decisivo é ligar o \"né\" à situação de fala espontânea, em que o falante precisa manter o ouvinte na conversa, e não a uma região ou classe social."),
        "Grave (com autorização) dois minutos de conversa entre colegas, transcreva e conte os marcadores (\"né\", \"tipo\", \"aí\", \"sabe?\"). Discuta por que eles somem quando o mesmo relato vira texto escrito.",
        "Os áudios de aplicativos de mensagem trouxeram a fala espontânea, com seus marcadores, para situações antes ocupadas pela escrita, e a transcrição automática desses áudios mostra bem esses recursos.",
        recsp(106),
        fontes(106)),
    107: mc(
        "Trecho de texto sobre a linguagem dos blogs. O blog nasceu como uma espécie de diário pessoal, com a exposição da vida e da rotina de alguém, e foi isso que o popularizou. Mas passou a ser também espaço de discussão de ideias, trocas e divulgação de informações. Sua força está em permitir que qualquer pessoa, sem conhecimento técnico, publique ideias e opiniões e que milhões comentem, criando um grande debate aberto.\n\nA pergunta: segundo o texto, o blog ultrapassou a função inicial e se destaca como o quê?",
        "O texto diz que o blog **deixou de ter como única função** a de diário e passou a ser **espaço para a discussão de ideias, trocas e divulgação de informações**, em que qualquer um **publica opiniões** e outros **comentam**. Isso é ser **espaço para exposição de opiniões e circulação de ideias**. Resposta **B**.",
        {"A": "O texto fala em unir pessoas em torno de um interesse comum, mas não em estimular amizades.",
         "C": "O blog não substituiu o diário; o texto diz que essa função continua, mas deixou de ser a única.",
         "D": "O texto não fala em aperfeiçoar a escrita na comunicação virtual.",
         "E": "A divulgação da rotina é justamente a função inicial que o blog ultrapassou."},
        "Procure no texto a frase que diz o que o blog \"deixa de ter como única função\" e o que ele passou a permitir.",
        recs(107),
        [cl(LP, DIG, "a função social das novas tecnologias", "Blog: do diário pessoal ao espaço de debate"),
         cl(LP, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Blogueiro e comentadores")],
        prof(107,
             "identificar a nova função social do blog descrita no texto.",
             "o texto diz explicitamente que o blog virou espaço de discussão de ideias e de debate aberto.",
             "E retoma a função antiga (rotina diária) e C supõe substituição; o aluno precisa distinguir \"deixou de ser a única\" de \"deixou de ser\".",
             "A H29 pede identificar, pela análise de suas linguagens, as tecnologias da comunicação e informação; aqui o passo decisivo é reconhecer o blog como tecnologia que permite a qualquer pessoa publicar e debater ideias."),
        "Compare um blog pessoal, um blog de opinião e um perfil numa rede social: quem escreve, quem comenta e para que cada um serve.",
        "Muitas das funções dos blogs migraram para redes sociais e para newsletters, mas blogs especializados continuam importantes como espaço de publicação independente.",
        recsp(107),
        fontes(107)),
    108: mc(
        "Poema \"Camelôs\", de Manuel Bandeira. O poeta abençoa o camelô dos brinquedos de tostão e enumera o que ele vende: balõezinhos de cor, o macaquinho que trepa no coqueiro, o cachorrinho que bate o rabo, os homenzinhos que jogam boxe, a perereca que dá um pulo, as canetinhas-tinteiro que jamais escreverão. Diz que os camelôs são a \"alegria das calçadas\", que uns falam pelos cotovelos e outros têm a língua atada, e que dão aos homens que passam preocupados ou tristes \"uma lição de infância\".\n\nA pergunta: o Modernismo tomou o cotidiano como matéria poética. Por que o poema de Bandeira alcança expressividade?",
        "O poema pega coisas **comuns da rua** (um vendedor ambulante e brinquedos baratos) e as transforma em **poesia**: abençoa o camelô, chama-o de \"alegria das calçadas\" e vê nele uma \"lição de infância\" para os adultos. Ele **traduz em linguagem lírica um mosaico de elementos corriqueiros**: a enumeração dos brinquedos, a fala do vendedor e as pessoas que passam. Resposta **C**.",
        {"A": "O poema lista brinquedos de camelô, não faz um inventário dos brinquedos tradicionais da criança brasileira.",
         "B": "A pobreza urbana não é o tema; o tom é de encanto e bênção.",
         "D": "Há uma fala citada de um camelô, mas o poema não se constrói como diálogo com um interlocutor.",
         "E": "O poema não constata melancolia; mostra os camelôs oferecendo alegria aos que passam tristes."},
        "O que o poeta faz com os objetos simples da rua: só lista, critica ou transforma em poesia?",
        recs(108),
        [cl(LP, LIT, CONC, "Modernismo: o cotidiano como matéria poética em Manuel Bandeira"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Enumeração e lirismo em \"Camelôs\"")],
        prof(108,
             "reconhecer como Bandeira transforma elementos do cotidiano em poesia.",
             "o enunciado já dá a chave (o cotidiano como matéria poética) e o poema é todo feito de objetos e cenas da rua.",
             "A atrai pela longa enumeração de brinquedos; o aluno precisa ver que a lista serve ao lirismo, não a um inventário.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é ligar a concepção modernista (poesia do cotidiano) ao procedimento do poema: a enumeração lírica de objetos simples."),
        "Peça que cada aluno escreva um poema curto enumerando objetos de um lugar comum (feira, ponto de ônibus, cantina) e termine com um verso que dê a eles um sentido novo.",
        "Camelôs e ambulantes continuam presentes nas grandes cidades, e a convivência com o comércio formal segue em debate em várias prefeituras.",
        recsp(108),
        fontes(108)),
    109: mc(
        "Trecho de \"Memórias póstumas de Brás Cubas\", de Machado de Assis. O narrador fala do cunhado Cotrim: diz que ele tinha caráter \"ferozmente honrado\" e era um \"modelo\"; admite a fama de avarento, mas diz que a avareza é só exagero de uma virtude. Conta que Cotrim mandava escravos ao calabouço, de onde saíam \"a escorrer sangue\", mas o desculpa: só mandava os \"perversos e os fujões\" e, por ter sido contrabandista de escravos, acostumara-se ao trato duro, e \"não se pode honestamente atribuir à índole original de um homem o que é puro efeito de relações sociais\". Cita ainda o amor aos filhos e a participação em irmandades.\n\nA pergunta: como Brás Cubas refina a ironia ao descrever a moral de Cotrim?",
        "**Ironia** é dizer uma coisa para que o leitor entenda o contrário. Brás Cubas finge **defender** Cotrim, mas os fatos que conta o condenam. O ponto mais agudo é a desculpa para a tortura: o narrador diz que a crueldade com os escravos é \"puro efeito de relações sociais\", como se ser contrabandista de escravos tornasse **natural** prendê-los e fazê-los sangrar. Ao atribuir essa crueldade às relações sociais, ele expõe a violência da escravidão e a hipocrisia de quem a pratica. Resposta **B**.",
        {"A": "O narrador não acusa Cotrim para se dizer injustiçado; ao contrário, diz que ele próprio foi injusto com o cunhado.",
         "C": "O narrador usa a dor pela morte de Sara como \"prova\" de bons sentimentos, o que também soa irônico, mas a alternativa só repete essa consideração; o refinamento está na desculpa social para a tortura.",
         "D": "O narrador cita a confraria e as irmandades para elogiar (falsamente) Cotrim, não para menosprezá-lo.",
         "E": "O retrato a óleo aparece no fim como recompensa da irmandade, mas o narrador não chama Cotrim de vaidoso nem de egocêntrico."},
        "Em que frase o narrador \"desculpa\" a violência de Cotrim contra os escravos? Essa desculpa é para ser levada a sério?",
        recs(109),
        [cl(LP, LIT, ARTIC, "Ironia machadiana e crítica à sociedade escravista"),
         cl(LP, LIT, "produção literária e processo social", "Realismo: \"Memórias póstumas de Brás Cubas\" (1881)")],
        prof(109,
             "identificar o procedimento irônico de Machado de Assis na defesa aparente de Cotrim.",
             "a expressão \"efeito de relações sociais\" está citada entre aspas na alternativa e aparece no texto junto da descrição da violência.",
             "o trecho inteiro é irônico, e C também toca num ponto irônico; o aluno precisa escolher a passagem em que a ironia revela a crueldade e a sociedade escravista.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é reconhecer a ironia (procedimento central do estilo machadiano) na falsa defesa de Cotrim, que denuncia a naturalização da violência escravista."),
        "Leia o capítulo inteiro (\"O verdadeiro Cotrim\") e peça que a turma reescreva o retrato de Cotrim por um narrador sincero; depois compare os efeitos.",
        "Pesquisas e projetos de memória sobre a escravidão, como os que tratam do Cais do Valongo, no Rio de Janeiro, retomam o tema que a ironia de Machado denunciava.",
        recsp(109),
        fontes(109)),
    110: mc(
        "Crônica \"O exercício da crônica\", de Vinicius de Moraes. O autor diz que escrever prosa (a \"prosa fiada\" do cronista) é uma arte ingrata. O cronista senta-se diante da máquina, olha pela janela e busca um fato, de preferência no noticiário, em que possa \"injetar um sangue novo\". Se nada houver, espera que a crônica surja de lembranças da própria vida; em último caso, escreve sobre a falta de assunto.\n\nA pergunta: a função da linguagem que predomina no texto se constitui em quê?",
        "O texto é uma **crônica que fala de como se escreve uma crônica**. Quando a linguagem se volta para o próprio código ou para o próprio ato de produzir o texto, predomina a **função metalinguística**. Aqui ela se constitui **nas dificuldades de escrever uma crônica, por meio de uma crônica**: o texto é, ao mesmo tempo, exemplo e assunto. Resposta **E**.",
        {"A": "A diferença entre cronista e ficcionista aparece só no começo, como comparação; não é onde a metalinguagem se constrói.",
         "B": "As fontes de inspiração (noticiário, lembranças, falta de assunto) são citadas, mas fazem parte do tema maior: o próprio fazer da crônica.",
         "C": "Os assuntos possíveis aparecem, mas o foco é a dificuldade de escrever, não um catálogo de temas.",
         "D": "A vida do cronista é uma das saídas citadas, não o centro do texto."},
        "Que gênero é este texto? E sobre o que ele fala? Quando um texto fala de si mesmo, qual é a função da linguagem?",
        recs(110),
        [cl(LP, FUN, "Funções da linguagem", "Função metalinguística: a crônica sobre a crônica"),
         cl(LP, TXT, "modos de organização da composição textual", "Crônica: características do gênero")],
        prof(110,
             "reconhecer a função metalinguística numa crônica que trata do próprio fazer da crônica.",
             "o título (\"O exercício da crônica\") já anuncia o tema, e o texto descreve o trabalho do cronista.",
             "o enunciado não nomeia a função, e as alternativas A a D citam aspectos reais do texto; é preciso perceber que todos eles fazem parte do tema maior, a escrita da crônica dentro de uma crônica.",
             "A H19 pede analisar a função da linguagem predominante nos textos em situações específicas de interlocução; aqui o passo decisivo é identificar a metalinguagem: o cronista usa a própria crônica para falar das dificuldades de escrevê-la.",
             "Observação: uma resolução publicada (Projeto Agatha) classifica a função como fática; por isso ela não entra nos recursos do aluno. As demais resoluções vistas indicam a metalinguagem."),
        "Peça que a turma escreva uma crônica curta sobre \"a falta de assunto\" e depois identifique, no próprio texto, as marcas de metalinguagem.",
        "Vídeos em que criadores de conteúdo falam do próprio processo de criação (\"como eu faço meus vídeos\") são um exemplo atual de metalinguagem.",
        recsp(110),
        fontes(110)),
    111: mc(
        "Trecho de reportagem (Superinteressante, 2012): \"E se a água potável acabar?\". O texto diz que as teorias mais pessimistas afirmam que a água potável \"deve acabar logo, em 2050\" e descreve como seria esse ano: banho só duas vezes por semana, corte de abastecimento acima de 55 litros, falta de carne e de grãos, já que a agropecuária usa mais de 70% da água no país.\n\nA pergunta: no início do texto, o verbo \"dever\" expressa o quê?",
        "O verbo **\"dever\"** pode indicar **obrigação** (\"você deve estudar\") ou **probabilidade** (\"deve chover amanhã\"). Em \"a água potável **deve acabar** logo, em 2050\", não há obrigação: o verbo indica uma **previsão**, algo provável no futuro, segundo as teorias mais pessimistas. E o fim da água potável é uma previsão **trágica**. Resposta **D**.",
        {"A": "\"Deve acabar\" fala do futuro; não constata como as pessoas administram a água hoje.",
         "B": "O texto não trata da habilidade das comunidades em lidar com problemas ambientais.",
         "C": "Não há menção a substituir recursos naturais.",
         "E": "O texto imagina 2050, mas \"deve acabar\" apresenta a hipótese como provável, não como ficção."},
        "Em \"deve acabar logo, em 2050\", o verbo \"dever\" indica obrigação ou probabilidade?",
        recs(111),
        [cl(LP, ALP, CTX, "Modalização: o verbo \"dever\" indicando probabilidade"),
         cl(LP, GRA, "Semântica e sentido das palavras", "Sentidos do verbo \"dever\": obrigação e probabilidade")],
        prof(111,
             "reconhecer o valor modal de probabilidade do verbo \"dever\".",
             "o contexto (\"teorias mais pessimistas\", \"em 2050\") deixa claro que se trata de uma previsão.",
             "E atrai porque o resto do texto imagina o cenário de 2050; o aluno precisa olhar só para o sentido de \"dever\" na primeira frase.",
             "A H27 pede reconhecer os usos da norma padrão da língua portuguesa nas diferentes situações de comunicação; aqui o passo decisivo é reconhecer o uso de \"dever\" como verbo modal de probabilidade, que marca a atitude do autor diante do que afirma."),
        "Monte com a turma pares de frases com \"dever\" (obrigação × probabilidade) e com outros modalizadores (\"talvez\", \"certamente\", \"é possível que\").",
        "Crises hídricas recentes em várias regiões do Brasil e do mundo mantêm em pauta as previsões sobre falta de água e o peso da agropecuária no consumo.",
        recsp(111),
        fontes(111)),
    112: mc(
        "Abertura de reportagem com o título \"Viva a nova TV!\" e o texto: \"Diga olá para a televisão do futuro. Ela permite assistir ao que você quer, quando quer. A segunda tela é um tablet ou smartphone. E o engajamento nas redes sociais torna-se mais importante do que a audiência. Preparado para essa revolução?\"\n\nA pergunta: segundo esse texto, as tecnologias incorporadas à TV serão responsáveis por quê?",
        "A frase central é \"Ela permite assistir **ao que você quer, quando quer**\". A nova TV atende ao **gosto de cada espectador**, com recursos de ponta (segunda tela, redes sociais). Ou seja, as tecnologias vão **contemplar os desejos individuais com recursos de ponta**. Resposta **B**.",
        {"A": "O texto não fala em trocar aparelhos antigos; fala de uma nova forma de assistir.",
         "C": "As redes sociais aparecem, mas acessadas pela segunda tela (tablet, celular), e a TV não vira o principal meio de acesso a elas.",
         "D": "Não se fala de técnicas de apresentação de programas nem de captação de imagens.",
         "E": "O texto celebra a nova TV (\"Viva a nova TV!\"); não diz que ela perde importância."},
        "Qual frase do texto diz o que a nova TV \"permite\"? Isso é pensado para o público em geral ou para cada pessoa?",
        recs(112),
        [cl(LP, DIG, "a função social das novas tecnologias", "TV sob demanda, segunda tela e redes sociais"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Abertura de reportagem: título e linha fina")],
        prof(112,
             "identificar, na abertura de uma reportagem, o efeito atribuído às novas tecnologias da TV.",
             "a frase \"assistir ao que você quer, quando quer\" resume a ideia.",
             "C atrai por citar redes sociais, que aparecem no texto; o aluno precisa notar que o acesso a elas é pela segunda tela, não pela TV.",
             "A H28 pede reconhecer a função e o impacto social das diferentes tecnologias da comunicação e informação; aqui o passo decisivo é perceber que a nova TV muda o impacto social do meio: de uma programação igual para todos a uma programação escolhida por cada um."),
        "Faça uma enquete na turma: quantos assistem TV na grade de horário e quantos usam serviços sob demanda? Quantos usam o celular enquanto assistem? Relacione com o texto de 2013.",
        "Os serviços de streaming tornaram realidade o \"assistir ao que quer, quando quer\", e o uso do celular como segunda tela durante transmissões ao vivo virou hábito comum.",
        recsp(112),
        fontes(112)),
    113: mc(
        "Soneto de Gregório de Matos. Os quartetos lembram que Deus libertou o povo hebreu da tirania do Faraó e que a Páscoa ficou como dia dessa libertação. Os tercetos aplicam a imagem à Bahia: alguém, mandado pela \"alta Majestade\", livrou a cidade de \"tão triste cativeiro\" e \"tão vil calamidade\"; só pode ser um verdadeiro Deus quem veio extirpar \"o Faraó do povo brasileiro\".\n\nA pergunta: que temática o soneto barroco apresenta?",
        "O poema usa uma **comparação bíblica**: assim como o povo hebreu foi libertado do Faraó, a Bahia foi libertada de um governante tirano, chamado de \"o Faraó do povo brasileiro\". Ao celebrar a saída desse governante, o poeta **critica o governo de forma indireta**, por meio da metáfora. É uma **crítica velada à forma de governo vigente**. Resposta **C**.",
        {"A": "O poema não expressa ceticismo sobre as relações sociais; aponta um governante tirano.",
         "B": "\"Povo brasileiro\" aparece, mas o tema é a opressão de um governante, não a identidade nacional.",
         "D": "O episódio bíblico é usado como comparação, não para refletir sobre dogmas cristãos.",
         "E": "Não há práticas pagãs no poema."},
        "Quem é o \"Faraó do povo brasileiro\"? Por que o poeta usaria uma história bíblica em vez de dizer o nome dele?",
        recs(113),
        [cl(LP, LIT, "processos de formação literária e de formação nacional", "Barroco: Gregório de Matos e a sátira política na Bahia"),
         cl(LP, LIT, ARTIC, "Alegoria bíblica e crítica ao governo colonial")],
        prof(113,
             "reconhecer a crítica política escondida na alegoria bíblica do soneto.",
             "\"Faraó do povo brasileiro\" e \"triste cativeiro\" apontam claramente para um governante opressor.",
             "D atrai pela forte presença de referências religiosas; o aluno precisa ver que a Bíblia serve de comparação para falar da Bahia.",
             "A H17 pede reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional; aqui o passo decisivo é reconhecer no soneto a crítica à tirania dos governantes, valor que segue atual."),
        "Peça que a turma identifique, no soneto, as palavras que pertencem ao episódio bíblico e as que pertencem à Bahia, e monte um quadro da comparação.",
        "A sátira política continua viva em charges, memes e programas de humor, que muitas vezes usam alegorias para criticar governantes.",
        recsp(113),
        fontes(113)),
    114: mc(
        "Trecho de reportagem (Época, 2013) intitulado \"O Brasil é sertanejo\". O autor apresenta três grupos de opinião sobre qual música simboliza o Brasil (os do samba, os da MPB e os que só ouvem música internacional) e diz que a realidade nada tem a ver com esses estereótipos: uma pesquisa do Ibope (2012-2013) mostra que o sertanejo encanta mais da metade do país, seguido de longe pela MPB e pelo pagode. Conclui que o Brasil não tem mais o perfil sonoro dos anos 1970.\n\nA pergunta: em que se baseia a estratégia de argumentação do texto?",
        "O autor quer provar que o gosto musical mudou. Para isso, ele **apresenta os resultados de uma pesquisa do Ibope**: sertanejo em primeiro, MPB e pagode bem atrás, funk e gospel em ascensão. Esse é o **argumento de comprovação**, baseado em **dados**. As outras marcas do texto (estereótipos, ironias) preparam ou enfeitam a tese, mas a prova vem da pesquisa. Resposta **A**.",
        {"B": "O texto chama de estereótipo a opinião de certos grupos, mas isso não comprova a mudança; a comprovação vem da pesquisa.",
         "C": "Rock, funk e gospel são nomes de gêneros musicais, não uma estratégia de estilo para atacar nacionalistas.",
         "D": "Há ironia em \"império\" e \"baluartes\", mas ela não comprova a tese; só reforça o tom.",
         "E": "Chico Buarque e Caetano são citados para caracterizar um grupo, não para demonstrar a mudança do gosto popular."},
        "O que o autor usa como prova de que o gosto musical mudou: opiniões, nomes de artistas ou números?",
        recs(114),
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Argumento por comprovação: dados de pesquisa"),
         cl(LP, ARG, "organização e progressão textual", "Opiniões correntes, contraposição e conclusão")],
        prof(114,
             "identificar a estratégia argumentativa central de uma reportagem: o uso de dados de pesquisa.",
             "o texto cita a pesquisa do Ibope com nome, período e resultados.",
             "as alternativas B, D e E descrevem recursos que existem no texto; o aluno precisa distinguir o que comprova a tese do que apenas a acompanha.",
             "A H24 pede reconhecer no texto estratégias argumentativas empregadas para o convencimento do público; aqui o passo decisivo é identificar o argumento por comprovação, baseado nos dados da pesquisa do Ibope."),
        "Peça que a turma faça uma pesquisa de gosto musical na escola e escreva um parágrafo argumentativo usando os próprios dados, como fez o autor.",
        "Os rankings das plataformas de streaming seguem mostrando o sertanejo, o funk e o gospel entre os gêneros mais ouvidos no Brasil.",
        recsp(114),
        fontes(114)),
    115: mc(
        "Anúncio de recrutamento de uma empresa de tecnologia (Scientific American Brasil, 2013). Título: \"Queremos seu talento, exatamente como ele é\". O texto pergunta: \"Você já foi chamado de nerd? Já passou um bom tempo pensando em coisas que a maior parte de seus amigos nem sabia que existia? É louco por novas tecnologias? Está entre os melhores alunos das melhores faculdades?\" e responde: \"Você é perfeito para nós\". Depois descreve a empresa e convida: \"venha trabalhar conosco\". A imagem mostra um jovem com um tablet e ícones de tecnologia ligados por linhas.\n\nA pergunta: que estratégia o anúncio usa para recrutar talentos?",
        "O anúncio se dirige ao leitor com uma **série de perguntas**: já foi chamado de nerd? É louco por tecnologia? Está entre os melhores alunos? Cada pergunta desenha um **traço do perfil** que a empresa procura, e o leitor, ao responder mentalmente, **se reconhece** (ou não) nele. Em seguida vem \"Você é perfeito para nós\". A estratégia é **formar um perfil por meio de perguntas direcionadas**, o que **dinamiza a interação** entre texto e leitor. Resposta **B**.",
        {"A": "As perguntas mostram que não é qualquer pessoa: a empresa quer um perfil específico (fã de tecnologia, entre os melhores alunos).",
         "C": "A descrição da empresa vem depois e é curta; o argumento principal são as perguntas que definem o candidato.",
         "D": "O nerd aparece de forma positiva: ser chamado de nerd é sinal de que a pessoa é \"perfeita\" para a vaga.",
         "E": "Os ícones ligados compõem o visual, mas não são a estratégia de recrutamento."},
        "Repare na forma do texto: quantas perguntas o anúncio faz ao leitor? O que elas têm em comum?",
        recs(115),
        [cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Anúncio de recrutamento: interpelação do leitor por perguntas"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Texto e imagem em anúncio publicitário")],
        prof(115,
             "identificar a estratégia persuasiva de um anúncio de recrutamento.",
             "as perguntas ocupam boa parte do texto e são seguidas por \"Você é perfeito para nós\".",
             "A e D partem de trechos reais (o título, a palavra \"nerd\") e atraem quem lê só a superfície; é preciso perceber o perfil restrito e o valor positivo dado ao nerd.",
             "A H21 pede reconhecer, em textos de diferentes gêneros, recursos verbais e não verbais utilizados com a finalidade de criar e mudar comportamentos e hábitos; aqui o passo decisivo é reconhecer as perguntas direcionadas como recurso verbal que leva o leitor a se identificar com o perfil e se candidatar."),
        "Peça que a turma crie um anúncio de recrutamento para o grêmio estudantil usando a mesma estratégia: três ou quatro perguntas que desenhem o perfil procurado.",
        "Empresas de tecnologia seguem disputando profissionais com campanhas que valorizam a identidade \"nerd\" e \"geek\", e programas de estágio usam perguntas de perfil em seus anúncios.",
        recsp(115),
        fontes(115)),
}

salvar(PROVA, {str(k): v for k, v in F.items()})  # o JSON guarda chaves em texto

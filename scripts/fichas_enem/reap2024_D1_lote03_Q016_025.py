#!/usr/bin/env python3
"""ENEM 2024, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_reaplicacao_D1_CD1"
LP, EF, ART = "Língua Portuguesa", "Educação Física", "Artes"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ET = "Estudo do texto"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
DIG = "Estudo dos gêneros digitais"
PRT = "Produção e recepção de textos artísticos"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-1-questao-{n}"

for n in range(16, 26):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2024 PPL)", MEM.format(n=n), "comentario")
novo("ronaldo_brito", "Ronaldo Correia de Brito", "https://pt.wikipedia.org/wiki/Ronaldo_Correia_de_Brito", "wikipedia")
novo("gmt", "Gilberto Mendonça Teles", "https://pt.wikipedia.org/wiki/Gilberto_Mendon%C3%A7a_Teles", "wikipedia")
novo("saciologia", "Mito e imaginário em Saciologia goiana, de Gilberto Mendonça Teles (Revista Texto Poético)", "https://textopoetico.emnuvens.com.br/rtp/article/view/785/549", "artigo")
novo("rugby_artigo", "Mulher e esporte: o preconceito com as atletas de rugby de Maringá-PR (artigo-fonte, SciSpace)", "https://scispace.com/papers/mulher-e-esporte-o-preconceito-com-as-atletas-de-rugby-da-435s3eewpz", "artigo")
novo("jargao", "Jargão profissional", "https://pt.wikipedia.org/wiki/Jarg%C3%A3o_profissional", "wikipedia")
novo("quanta20", "Questão 20 — ENEM 2024 PPL com gabarito (Quanta Aulas)", "https://quantaaulas.com/enem/questoes/2024-ppl-q020/", "comentario")
novo("lorca_mon", "German Lorca, mestre da fotografia (Museu Oscar Niemeyer)", "https://www.museuoscarniemeyer.org.br/en-us/exposicoes/germanlorca", "artigo")
novo("assaad22", "Questão 22 Enem 2024 PPL: resolução comentada (caderno azul)", "https://plataformaassaad.com.br/questao-22-caderno-azul-do-enem-2024-ppl-dia-1/", "comentario")
novo("doping", "Doping in sport (Wikipedia em inglês)", "https://en.wikipedia.org/wiki/Doping_in_sport", "wikipedia")
novo("wada", "World Anti-Doping Agency (Wikipedia em inglês)", "https://en.wikipedia.org/wiki/World_Anti-Doping_Agency", "wikipedia")
novo("coesao_be", "Coesão e coerência (Brasil Escola)", "https://brasilescola.uol.com.br/redacao/coesao-e-coerencia.htm", "artigo")
novo("coesao_tm", "Coesão e coerência (Toda Matéria)", "https://www.todamateria.com.br/coesao-e-coerencia/", "artigo")
novo("viola", "Viola caipira", "https://pt.wikipedia.org/wiki/Viola_caipira", "wikipedia")
novo("ivan_vilela", "Ivan Vilela", "https://pt.wikipedia.org/wiki/Ivan_Vilela", "wikipedia")
novo("viola_usp", "Força da viola caipira está nas raízes populares e no saber oral (Jornal da USP)", "https://jornal.usp.br/cultura/forca-da-viola-caipira-esta-nas-raizes-populares-e-no-saber-oral/", "artigo")

F = {
    "16": mc(
        "Trecho do conto \"O valente Romano\", de Ronaldo Correia de Brito (livro *Faca*). Romano e Anselmo Dantas, inimigos, se enfrentam, mas não rolam no chão nem trocam socos: ficam num abraço em que sentem \"o calor e o cheiro\" um do outro. \"Derrotados pela certeza de que gostariam de nunca romper o abraço\", soltam-se bruscamente. Romano **suplica**: \"Vá embora!\". Anselmo ainda pensa em atacar, mas **duvida se queria matá-lo ou retê-lo junto ao peito**; vira as costas e some.\n\nA pergunta: como a tensão da luta se desdobra na consciência dos personagens?",
        "O trecho tem dois movimentos:\n1. **reconhecimento**: os dois percebem um sentimento forte (gostariam de nunca romper o abraço; Anselmo não sabe se quer matar ou abraçar);\n2. **recusa**: separam-se de repente, Romano manda o outro embora, Anselmo vai.\n\nOu seja, cada um **reconhece e renega a força de um sentimento imperioso**. Resposta **B**.",
        {"A": "Não há estratégia nem busca de fraquezas; o texto diz que eles **não** lutaram como guerreiros.",
         "C": "Não se fala de culpa por crimes, e o impulso de atacar é contido, não realizado.",
         "D": "É a armadilha mais forte: eles de fato param de lutar. Mas não há calma; há súplica, dúvida e ruptura brusca. A alternativa ignora o sentimento, que é o centro do trecho.",
         "E": "Anselmo vai embora de vez; ninguém espera um momento melhor para agir."},
        "Em texto literário, preste atenção ao que os personagens **sentem**, não só ao que **fazem**. Expressões como \"duvidou se queria matá-lo ou retê-lo junto ao peito\" revelam o conflito interno.",
        [rec("ronaldo_brito", "enunciado"), rec("mem16", "analise", "Memorize Vestibular")],
        [cl(LP, LIT, GEN, "Conflito interior e sentimento reprimido em conto de Ronaldo Correia de Brito"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Luta corporal que vira abraço no sertão de Faca")],
        "**Objetivo:** interpretar o conflito psicológico de personagens a partir de pistas sutis.\n\n**O que facilita:** frases como \"gostariam de nunca romper o abraço\" são explícitas.\n\n**O que dificulta:** o tema (afeto entre dois homens inimigos) é ambíguo e pode causar estranhamento; D descreve bem a ação e atrai quem não lê o sentimento.\n\n**Dados do INEP:** habilidade H17; difícil (nota 653).",
        "Peça que a turma divida o trecho em \"o que acontece\" e \"o que os personagens sentem\". Depois discuta: por que os dois precisam se separar? O que a cultura do sertão (e a masculinidade tradicional) permite ou proíbe aos homens?",
        "Discussões sobre masculinidade e expressão de afeto entre homens estão presentes em pesquisas e campanhas sobre saúde mental masculina.",
        recp("ronaldo_brito"),
        (MEM.format(n=16), "https://pt.wikipedia.org/wiki/Ronaldo_Correia_de_Brito")),
    "17": mc(
        "Duas cartas de agradecimento a Gilberto Mendonça Teles pelo envio do livro *Saciologia goiana*.\n\n- **Texto I (Paulo Bomfim):** linguagem figurada (\"as palavras faíscam em garimpos semânticos\"), fala de Goiás nas próprias raízes, dos antepassados e da neta.\n- **Texto II (Nelson W. Sodré):** agradece, diz que o livro trouxe \"inúmeras surpresas\" e comenta a edição recente do trabalho de Teles sobre vanguarda europeia e Modernismo brasileiro.\n\nA pergunta: o que diferencia o teor das cartas, respectivamente?",
        "Bomfim responde com **emoção e memória**: a leitura desperta nele imagens poéticas e lembranças de família. Sodré responde como **crítico**: comenta a obra e o conjunto do trabalho de Teles. Primeira carta, **impressões subjetivas, ligadas à experiência sensível**; segunda, **impressões técnicas sobre a obra**. Resposta **E**.",
        {"A": "Nada indica que Bomfim seja um admirador \"distante\" (ele diz ter convivido longamente com o livro) nem que Sodré divulgue a obra profissionalmente.",
         "B": "As cartas não dão base para rotular os autores como \"poeta barroco\" ou \"concretista\"; a alternativa inventa informação.",
         "C": "Bomfim não usa a fala goiana cotidiana; usa linguagem culta e figurada. A alternativa confunde o tema (Goiás) com variedade linguística.",
         "D": "Bomfim mostra domínio da linguagem poética, e Sodré não fala de dinheiro."},
        "Com \"respectivamente\" no comando, confira **as duas metades** da alternativa. Uma metade certa não basta.",
        [rec("gmt", "enunciado"), rec("saciologia", "correta"), rec("mem17", "analise", "Memorize Vestibular")],
        [cl(LP, ET, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Cartas pessoais de agradecimento: tom subjetivo e tom crítico"),
         cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Leitor-poeta e leitor-crítico diante da mesma obra")],
        "**Objetivo:** comparar o teor de dois textos do mesmo gênero.\n\n**O que facilita:** a diferença de tom é clara.\n\n**O que dificulta:** A, B e D trazem rótulos biográficos que o texto não sustenta; C confunde tema com variedade linguística.\n\n**Dados do INEP:** habilidade H22; dificuldade mediana (nota 604).",
        "Peça que os alunos escrevam duas mensagens de agradecimento por um mesmo livro ou filme: uma emocional e uma crítica. Depois troquem e identifiquem as marcas de cada uma.",
        "*Saciologia goiana* brinca com o saci e com a palavra \"sociologia\" para falar da cultura de Goiás; Gilberto Mendonça Teles é poeta e crítico literário goiano.",
        recp("gmt", "saciologia"),
        (MEM.format(n=17), "https://pt.wikipedia.org/wiki/Gilberto_Mendon%C3%A7a_Teles", "https://textopoetico.emnuvens.com.br/rtp/article/view/785/549")),
    "18": mc(
        "Estrofes de \"Cotidiano\", de Chico Buarque (álbum *Construção*, 1971), que retrata a rotina de um casal: às seis da tarde \"ela pega e me espera no portão\", à meia-noite \"jura eterno amor\", e \"todo dia ela faz tudo sempre igual\".\n\nA pergunta: em qual verso há marca de **uso coloquial** da língua?",
        "Em \"Ela **pega e** me espera no portão\", o verbo *pegar* não significa segurar nada. A construção **\"pegar e + verbo\"** é típica da fala informal, usada para indicar que alguém toma uma iniciativa (\"ele pegou e foi embora\"). Os outros versos estão dentro da norma-padrão. Resposta **A**.",
        {"B": "\"Me beija com a boca de paixão\" é imagem poética. A próclise (\"me beija\") é comum no português do Brasil, mas aparece em quase todos os versos; não é o que distingue este.",
         "C": "\"Jura eterno amor\" é até uma expressão solene, quase de cerimônia.",
         "D": "\"Me morde com a boca de pavor\" é imagem poética com a mesma construção de B.",
         "E": "\"Faz tudo sempre igual\" fala de rotina (o **tema** é cotidiano), mas a frase segue a norma."},
        "Não confunda **tema cotidiano** com **registro coloquial**. Procure uma construção que se use na fala e que fuja da norma escrita.",
        [rec("mem18", "analise", "Memorize Vestibular")],
        [cl(LP, ALP, CTX, "Perífrase coloquial \"pegar e + verbo\" em canção de Chico Buarque"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Verbo pegar esvaziado de sentido literal")],
        "**Objetivo:** reconhecer marca de registro coloquial num texto poético.\n\n**O que facilita:** \"pega e me espera\" soa claramente oral.\n\n**O que dificulta:** como a canção trata de cotidiano, B, D e E atraem quem confunde assunto com registro. A próclise (\"me beija\") também pode parecer coloquial, mas aparece em vários versos.\n\n**Dados do INEP:** habilidade H26; dificuldade mediana (nota 577).",
        "Ouça a canção com a turma. Peça exemplos de \"pegar e...\" e de outras construções da fala (\"chegar e falar\", \"virar e dizer\"). Discuta por que Chico usa essa expressão: o que ela acrescenta à cena?",
        "A canção, de 1971, segue sendo regravada e é muito usada em aulas sobre a rotina e a repetição na vida moderna.",
        recp("mem18"),
        (MEM.format(n=18),)),
    "19": mc(
        "Trecho de artigo de Moura e outros (revista *Motrivivência*, 2017) sobre o preconceito contra mulheres no **rugby**. Diz que se costuma achar que o rugby é prática violenta \"de/para homens\" e que mulheres não deveriam jogar. Por isso, as atletas que praticam a modalidade **são consideradas homossexuais e/ou masculinizadas**. Mesmo assim, o rugby busca a adesão de mulheres.\n\nA pergunta: o que o texto denuncia?",
        "As mulheres **já estão** no rugby, mas recebem **rótulos depreciativos** (\"masculinizadas\", \"homossexuais\") por praticarem um esporte visto como masculino. Atribuir a um grupo uma marca negativa por fugir de uma expectativa social é **estigmatizar**. Resposta **D**.",
        {"A": "O texto não diz que as mulheres não se interessam; diz que o próprio rugby busca a adesão delas.",
         "B": "\"Violenta\" qualifica o esporte na visão do senso comum; o texto não relata agressão contra as atletas.",
         "C": "Não há impedimento de acesso: o texto fala de \"atletas inseridas na modalidade\". O preconceito está nos rótulos, não numa proibição.",
         "E": "Não há comparação de resultados entre homens e mulheres."},
        "Leia com atenção **o que acontece com quem já pratica**: se o problema é ser rotulado, a palavra-chave é estigma.",
        [rec("rugby_artigo", "enunciado"), rec("mem19", "analise", "Memorize Vestibular")],
        [cl(EF, "Estudo das práticas corporais", "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Estigmatização de mulheres atletas no rugby"),
         cl(EF, "Estudo das práticas corporais", "o esporte", "Preconceito de gênero em modalidades vistas como masculinas")],
        "**Objetivo:** identificar a forma de preconceito denunciada no texto.\n\n**O que facilita:** a frase sobre as atletas \"consideradas homossexuais e/ou masculinizadas\" é direta.\n\n**O que dificulta:** C (impedimento) é uma forma conhecida de preconceito no esporte e pode atrair.\n\n**Dados do INEP:** habilidade H9; fácil (nota 541).",
        "Peça que a turma liste esportes vistos como \"de homem\" e \"de mulher\" e discuta de onde vêm esses rótulos. Ligue ao fato de que o futebol feminino foi proibido por lei no Brasil entre 1941 e 1979.",
        "O rugby feminino brasileiro (as \"Yaras\") disputa competições internacionais e participou dos Jogos Olímpicos; a visibilidade de atletas mulheres em esportes de contato tem crescido.",
        recp("rugby_artigo"),
        (MEM.format(n=19), "https://scispace.com/papers/mulher-e-esporte-o-preconceito-com-as-atletas-de-rugby-da-435s3eewpz")),
    "20": mc(
        "Notícia da *Folha* (2024) sobre o **jargão corporativo** (o \"corporativês\"). Uma pesquisa com 8 mil pessoas de oito países mostra a força desse \"código cifrado\" no trabalho, cheio de inglês (\"rapidinho\" vira \"asap\"). 57% acham que ele causa perda de tempo e mal-entendidos; 60% reclamam de falta de apoio para aprender a \"língua da casa\". O texto conclui: o jargão **une quem está dentro** do círculo e **barra os de fora**.\n\nA pergunta: segundo o texto, o que é o jargão corporativo?",
        "O texto define o jargão por duas marcas: é um **código cifrado** (só quem conhece entende) e pertence a um **ambiente específico** (o trabalho, a \"casa\"). Ele funciona como senha de grupo. Resposta **D**: expressões codificadas empregadas em um contexto social específico.",
        {"A": "O texto destaca o **inglês** no jargão; não fala de repertórios nacionais.",
         "B": "\"Asap\" é um exemplo de estrangeirismo, mas o jargão não se resume a isso, e ele não é \"adotado em pesquisas\": a pesquisa só o estudou.",
         "C": "O sentido é o contrário: o jargão fica **restrito** ao ambiente de trabalho e barra quem é de fora; não se espalha para o cotidiano.",
         "E": "Mal-entendidos são um **efeito** apontado pela pesquisa, não a definição. E o texto fala do ambiente de trabalho, não da comunicação corriqueira."},
        "Pergunta do tipo \"diz respeito a\" pede **definição**. Cuidado com alternativas que trocam a definição por um **exemplo** (B) ou por uma **consequência** (E).",
        [rec("jargao", "correta"), rec("mem20", "analise", "Memorize Vestibular"), rec("quanta20", "B", "Quanta Aulas")],
        [cl(LP, ALP, CTX, "Jargão corporativo como variação ligada a grupo profissional"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Estrangeirismos no corporativês (asap)")],
        "**Objetivo:** reconhecer o jargão como variedade linguística de grupo.\n\n**O que facilita:** a última frase do texto resume a função do jargão.\n\n**O que dificulta:** B e E usam informações reais do texto (exemplo e efeito) como se fossem a definição.\n\n**Dados do INEP:** habilidade H25; dificuldade mediana (nota 595).",
        "Peça que os alunos coletem jargões de profissões da família (médicos, mecânicos, programadores, gamers) e montem um glossário. Discuta: quando o jargão ajuda e quando exclui?",
        "O uso de termos em inglês no ambiente de trabalho (\"call\", \"feedback\", \"deadline\") é tema recorrente de debate sobre comunicação clara nas empresas.",
        recp("jargao"),
        (MEM.format(n=20), "https://pt.wikipedia.org/wiki/Jarg%C3%A3o_profissional")),
    "21": mc(
        "**Texto I:** fotografia *À procura de emprego* (1949), de German Lorca. Dois homens de terno, um deles de chapéu, estão encostados numa parede de concreto, cada um com o rosto escondido atrás de um jornal aberto (o *Diário Popular*). A luz forte cria sombras duras na parede.\n\n**Texto II:** comentário de J. R. Duran. Ele destaca as sombras, a São Paulo limpa daquela época e explica o título: os homens parecem querer \"mergulhar\" no *Diário Popular*, jornal que mais publicava anúncios de emprego.\n\nA pergunta: como o texto de Duran dá força expressiva à foto?",
        "Sem o texto, vemos só dois homens lendo jornal. O comentário de Duran revela **o que eles estão fazendo**: procurando emprego nos classificados, uma **ação comum** da São Paulo dos anos 1940. A foto vira uma **cena urbana** construída a partir de uma **prática cotidiana da época**. Resposta **B**.",
        {"A": "Duran descreve a cidade como **limpa e impecável**, o oposto de decadência.",
         "C": "Os homens não leem \"diferentes notícias\"; procuram anúncios de emprego. E o tema não é acesso à leitura.",
         "D": "Os dois homens estão isolados, cada um no seu jornal; não há socialização.",
         "E": "Procurar emprego é o contrário de ócio. Quem lê o jornal parado pode pensar em descanso, mas o título desfaz essa leitura."},
        "Quando um texto verbal acompanha uma imagem, pergunte: **que informação o texto acrescenta** que a imagem sozinha não dá?",
        [rec("lorca_mon", "enunciado"), rec("mem21", "analise", "Memorize Vestibular")],
        [cl(ART, PRT, "Artes Visuais", "Fotografia moderna de German Lorca: cotidiano urbano em 1949"),
         cl(LP, "Funções da linguagem e comunicação (complemento)", "Linguagem verbal e não verbal", "Texto crítico que orienta a leitura de uma fotografia")],
        "**Objetivo:** relacionar texto verbal e imagem na construção de sentido de uma obra.\n\n**O que facilita:** o título da foto e a explicação sobre o jornal.\n\n**O que dificulta:** pouca coisa; E atrai quem olha a foto sem ler o título.\n\n**Dados do INEP:** habilidade H13; fácil (nota 525).",
        "Mostre a foto sem título e peça que os alunos inventem um. Depois revele o título e o texto de Duran e discuta como a leitura mudou. Proponha que fotografem uma \"ação cotidiana\" de hoje (procurar emprego no celular, por exemplo).",
        "Hoje a procura por emprego migrou dos classificados de jornal para sites e aplicativos; a foto de Lorca serve para comparar épocas e discutir o desemprego como tema recorrente nas cidades.",
        recp("lorca_mon"),
        (MEM.format(n=21), "https://www.museuoscarniemeyer.org.br/en-us/exposicoes/germanlorca")),
    "22": mc(
        "Texto de um site de saúde: \"Fake news costumam ter erros de português\". Mesmo quem não domina bem o idioma encontra erros de ortografia e concordância nelas, porque **reportagens reais prezam por vocabulário rico e pelo emprego correto das normas**. Notícias falsas tendem a ter escrita de padrão duvidoso (repetição de palavras, excesso de adjetivos).\n\nA pergunta: por que conhecer a norma-padrão ajuda a identificar notícias falsas?",
        "O texto parte de uma comparação: o jornalismo **sério** segue a norma-padrão. Se a norma é uma **característica dos textos jornalísticos**, um texto cheio de erros que se apresenta como notícia levanta suspeita. Resposta **C**.",
        {"A": "O texto não diz que a norma revela quem escreveu o texto.",
         "B": "Contradiz o texto, que fala de quem \"não domina tão bem o idioma\". \"Toda a população\" é uma generalização falsa.",
         "D": "Liberdade de expressão não é tratada no texto.",
         "E": "Generaliza demais (\"todo desvio\"). O texto fala de erros como **sinal de alerta** sobre a credibilidade, não de perda de compreensão."},
        "Desconfie de alternativas com **\"todo\", \"toda\", \"sempre\", \"nunca\"**: generalizações absolutas raramente são sustentadas pelo texto.",
        [rec("assaad22", "correta", "Plataforma Assaad"), rec("mem22", "analise", "Memorize Vestibular")],
        [cl(LP, ALP, CTX, "Norma-padrão como marca do texto jornalístico e pista contra fake news"),
         cl(LP, DIG, "a função social das novas tecnologias", "Identificação de notícias falsas")],
        "**Objetivo:** relacionar o uso da norma-padrão às características do gênero notícia.\n\n**O que facilita:** o texto explicita que reportagens reais seguem as normas.\n\n**O que dificulta:** pouco; B e E atraem pelo tom de regra geral.\n\n**Dados do INEP:** habilidade H27; fácil (nota 525).\n\n**Observação para debate:** o erro de português é um sinal, não uma prova. Há fake news bem escritas e notícias verdadeiras com erros de digitação; vale discutir isso com a turma.",
        "Leve três textos (uma notícia real, uma falsa bem escrita e uma falsa com erros) e peça que os alunos classifiquem. Discuta quais outras pistas, além da norma, ajudam a checar (fonte, data, outras publicações).",
        "Ferramentas de inteligência artificial passaram a produzir textos falsos sem erros de português, o que torna ainda mais importante checar fonte e data, e não só a escrita.",
        recp("assaad22", "mem22"),
        (MEM.format(n=22), "https://plataformaassaad.com.br/questao-22-caderno-azul-do-enem-2024-ppl-dia-1/")),
    "23": mc(
        "Texto da *Nova Escola* sobre **doping**: uso de substâncias para **melhorar a performance de forma artificial**. Jornais publicam escândalos de atletas pegos no antidoping; o \"uso ilícito\" de remédios e hormônios para vencer já existia nos Jogos da Antiguidade; e os fármacos se sofisticam para escapar dos exames, enquanto os métodos de detecção também evoluem.\n\nA pergunta: que aspecto leva a uma **reflexão ética** sobre o doping?",
        "Ética trata do que é **justo ou injusto**, certo ou errado. O ponto ético do doping é que o atleta **melhora o desempenho de forma ilícita**, ganhando vantagem desleal sobre quem compete limpo. As outras alternativas são fatos (mídia, exames, história, química), não juízos morais. Resposta **C**.",
        {"A": "A mídia só divulga os casos; a visibilidade não é o problema ético.",
         "B": "O exame é o mecanismo de fiscalização. O problema ético está no que ele detecta, não no resultado em si.",
         "D": "A Grécia Antiga é contexto histórico; mostra que o problema é antigo, mas não é a reflexão ética.",
         "E": "O aprimoramento das substâncias é uma questão técnica (como a fraude evoluiu), não o fundamento moral."},
        "Pergunta sobre **ética** pede a alternativa que fala de **justiça, regra, desonestidade**, e não de dados técnicos ou históricos.",
        [rec("doping", "enunciado"), rec("wada", "B"), rec("mem23", "analise", "Memorize Vestibular")],
        [cl(EF, "Estudo das práticas corporais", "o esporte", "Doping como questão ética: vantagem ilícita e fair play"),
         cl(EF, "Estudo das práticas corporais", "exercício físico e saúde", "Uso de substâncias para melhorar o desempenho")],
        "**Objetivo:** identificar a dimensão ética de um fenômeno esportivo.\n\n**O que facilita:** a palavra \"ilícito\" está no texto.\n\n**O que dificulta:** pouco; as outras alternativas são fatos verdadeiros do texto.\n\n**Dados do INEP:** habilidade H9; fácil (nota 539).",
        "Faça um júri simulado: um atleta usou uma substância proibida que dá vantagem. Um grupo defende, outro acusa. Depois discuta: e se a substância fosse liberada para todos, ainda haveria problema ético? (Saúde, pressão sobre atletas jovens.)",
        "Casos de doping seguem afetando grandes competições, e a Agência Mundial Antidoping (WADA) atualiza todo ano a lista de substâncias proibidas.",
        recp("doping", "wada"),
        (MEM.format(n=23), "https://en.wikipedia.org/wiki/Doping_in_sport")),
    "24": mc(
        "Reportagem do *Canaltech*: \"o corretor ortográfico ajuda ou atrapalha?\". Um especialista em tecnologia explica que o corretor pode ser feito com checagem humana ou **alimentado por dicionários** com as palavras escritas corretamente. Uma professora de Letras diz que ferramentas de revisão ajudam na **ortografia** e até na sintaxe, mas **não garantem coesão e coerência**; repertório e domínio dos gêneros dependem de leitura e aprendizado.\n\nA pergunta: segundo o texto, o que faz o corretor ortográfico?",
        "A fala do especialista responde direto: o corretor é **alimentado por dicionários** e serve para conferir se as palavras estão **escritas corretamente**. Ou seja, **ajusta a grafia** a partir de uma programação abastecida por dicionários. Resposta **A**.",
        {"B": "Adequar o texto à situação de comunicação é tarefa de quem escreve; o texto não atribui isso ao corretor.",
         "C": "A professora diz que o domínio dos gêneros exige contato e aprendizado, coisa que o corretor não dá.",
         "D": "O corretor usa um vocabulário já existente nos dicionários; não amplia o repertório do usuário.",
         "E": "É o contrário do que diz a professora: o corretor **não garante** coesão e coerência, que são a construção do sentido."},
        "Quando o texto traz **duas vozes** (especialista e professora), veja o que cada uma diz que a ferramenta **faz** e **não faz**.",
        [rec("coesao_be", "E"), rec("coesao_tm", "dica"), rec("mem24", "analise", "Memorize Vestibular")],
        [cl(LP, DIG, "os recursos linguísticos e os gêneros digitais", "Corretor ortográfico: o que a ferramenta faz e não faz"),
         cl(LP, ET, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Ortografia versus coesão e coerência na escrita")],
        "**Objetivo:** localizar informação explícita sobre o funcionamento de uma tecnologia.\n\n**O que facilita:** a resposta quase repete a fala do especialista.\n\n**O que dificulta:** quase nada; E inverte a fala da professora.\n\n**Dados do INEP:** habilidade H29; facílima (nota 480).",
        "Peça que os alunos escrevam um parágrafo sem erros de ortografia mas sem sentido (\"O carro azul comeu a terça-feira\"). O corretor acusa algo? Discuta a diferença entre ortografia, coesão e coerência.",
        "Ferramentas de inteligência artificial passaram a revisar e até reescrever textos inteiros, o que renova a discussão: o que ainda depende de quem escreve?",
        recp("coesao_be", "coesao_tm"),
        (MEM.format(n=24), "https://brasilescola.uol.com.br/redacao/coesao-e-coerencia.htm")),
    "25": mc(
        "**Texto I:** trecho de moda de fandango (grupo Os Tropeiros da Mata). O violeiro conta que, no bairro onde mora, é **ofendido** e chamado de \"vagabundo\" por tocar viola; resiste rezando e dizendo que canta louvando a Deus.\n\n**Texto II:** notícia de 2005: a USP de Ribeirão Preto cria o **primeiro bacharelado em Viola Caipira** do mundo. O professor Ivan Vilela diz que o interesse pela viola cresce e que ela aparece na música de raiz, erudita, pop e até no rock.\n\nA pergunta: o que a comparação revela sobre a viola caipira?",
        "No Texto I, a viola é **desprezada**: quem toca é chamado de vagabundo. No Texto II, ela é **valorizada** a ponto de virar curso universitário e circular por vários estilos. O mesmo instrumento ocupa **papéis opostos** (marginalizado × prestigiado) na história da música brasileira. Resposta **A**.",
        {"B": "O Texto II diz que a viola **também** aparece em outros estilos; não que substitua outros instrumentos.",
         "C": "O Texto II mostra a viola **viva** e em expansão; a cultura não está extinta.",
         "D": "A pesquisa universitária mostra valorização, não risco de desaparecimento; o texto fala de interesse crescente.",
         "E": "A religião aparece só no Texto I, como forma de o violeiro se defender. O Texto II mostra a viola em vários estilos não religiosos."},
        "Questão com dois textos: a resposta certa precisa valer **para os dois**. Alternativas que se apoiam em um só costumam ser armadilhas.",
        [rec("viola", "enunciado"), rec("ivan_vilela", "correta"), rec("viola_usp", "C"), rec("mem25", "analise", "Memorize Vestibular")],
        [cl(ART, PRT, "Música", "Viola caipira: do preconceito ao curso universitário"),
         cl(ART, PRT, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Música popular tradicional (fandango) e sua valorização acadêmica")],
        "**Objetivo:** comparar dois textos e reconhecer a mudança de status social de um instrumento.\n\n**O que facilita:** o contraste \"vagabundo\" × \"curso da USP\" é forte.\n\n**O que dificulta:** C, D e E se apoiam em um texto só.\n\n**Dados do INEP:** habilidade H13; dificuldade mediana (nota 569).",
        "Ouça com a turma uma moda de viola tradicional e uma gravação de viola em outro estilo (instrumental, pop). Discuta: por que um instrumento pode ser desprezado num lugar e valorizado em outro? Ligue ao preconceito contra culturas rurais.",
        "A viola caipira ganhou espaço em festivais, programas de TV e na música sertaneja; o fandango caiçara é registrado como patrimônio cultural imaterial do Brasil pelo Iphan.",
        recp("viola", "ivan_vilela", "viola_usp"),
        (MEM.format(n=25), "https://pt.wikipedia.org/wiki/Viola_caipira", "https://jornal.usp.br/cultura/forca-da-viola-caipira-esta-nas-raizes-populares-e-no-saber-oral/")),
}

salvar(PROVA, F)

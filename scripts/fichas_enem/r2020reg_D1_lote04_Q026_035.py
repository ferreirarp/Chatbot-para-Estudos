#!/usr/bin/env python3
"""ENEM 2020, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 26 a 35."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_regular_D1_CD1"
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
TXT = "Estudo do texto"
MOD = "modos de organização da composição textual"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
ARV = "Produção e recepção de textos artísticos"
PC = "Estudo das práticas corporais"
DIG = "Estudo dos gêneros digitais"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2020/primeiro-dia/{s}/"

SLUG = {
    26: "realidade-virtual-e-uma-tecnologia-de-informacao-que-conforme-sugere",
    27: "e-comum-coexistirem-sequencias-tipologicas-em-um-mesmo-genero",
    28: "9550",
    29: "nessa-letra-da-cancao-suposicao-ultimo-verso-sinaliza",
    30: "essa-campanha-de-conscientizacao-sobre-o-assedio-sofrido-pelas-mulheres-nas-ruas",
    31: "pelas-caracteristicas-texto-lido-que-trata-das-consequencias-da-perda-de-um-animal",
    32: "os-ditados-populares-sao-frases-de-sabedoria-criadas-pelo-povo-utilizadas",
    33: "considerando-se-funcao-que-os-cartazes-colados-em-postes-normalmente-exercem",
    34: "significacoes-afetivas-engendradas-no-fragmento-pressupoem-o-reconhecimento",
    35: "os-jogos-eletronicos-presentes-na-cultura-juvenil-podem-desempenhar-uma-relevante",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
# páginas da Plataforma Assaad que a busca associou a cada questão
ASS = {27: "https://plataformaassaad.com.br/?p=12068", 28: "https://plataformaassaad.com.br/?p=12073",
       29: "https://plataformaassaad.com.br/?p=12080",
       30: "https://plataformaassaad.com.br/questao-30-caderno-azul-do-enem-2020/",
       31: "https://plataformaassaad.com.br/questao-31-caderno-azul-do-enem-2020/",
       32: "https://plataformaassaad.com.br/?p=11394", 34: "https://plataformaassaad.com.br/?p=11400"}
for k, u in ASS.items():
    novo(f"ass{k}", f"Questão {k}: resolução comentada (Plataforma Assaad)", u, "comentario")
AG28 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/musica/04-enem-2020-a-incorporacao-de-um-trecho-da-obra-para-a-flauta-solo-de-johann-sebastian-bach-na-musica-do-mc-fioti.php"
AG34 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/literatura/contemporanea/01-enem-2020-a-vida-as-vezes-e-como-um-jogo-brincado-na-rua-estamos-no-ultimo-minuto-de-uma-brincadeira-bem.php"
novo("agatha28", "Questão 28: resolução comentada (Projeto Agatha Edu)", AG28, "comentario")
novo("agatha34", "Questão 34: resolução comentada (Projeto Agatha Edu)", AG34, "comentario")
CB28 = "https://www.correiobraziliense.com.br/diversao-e-arte/2021/01/4901042-mc-fioti-emicida-e-caetano-veloso-sao-citados-no-enem.html"
novo("cb28", "MC Fioti, Emicida e Caetano Veloso são citados no Enem (Correio Braziliense)", CB28, "artigo")
CNN27 = "https://www.cnnbrasil.com.br/educacao/caetano-responde-questao-do-enem-com-suas-musicas-acertei/"
novo("cnn27", "Caetano responde questão do Enem com suas músicas: \"Acertei?\" (CNN Brasil)", CNN27, "artigo")
NSC29 = "https://www.nsctotal.com.br/noticias/questao-do-delegado-enem-2020"
novo("nsc29", "A \"questão do delegado\" do Enem 2020 vira meme (NSC Total)", NSC29, "artigo")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + ((ASS[k],) if k in ASS else ()) + tuple(extra)


F = {
    "26": mc(
        "A imagem mostra o rosto de uma mulher olhando para o alto, cercada por dezenas de telas e fotos flutuando em volta da cabeça, como se ela estivesse dentro de um mundo de imagens.\n\nA pergunta: conforme sugere a imagem, qual é uma das principais funções da realidade virtual?",
        "As imagens giram em torno da cabeça da mulher, que está parada, de olhos abertos para esse mundo novo. A realidade virtual faz a pessoa **experimentar mentalmente outras realidades sem sair do lugar**. Resposta **D**.",
        {"A": "A imagem não mostra manipulação de informações difíceis; mostra imersão em imagens.",
         "B": "Não há nada sobre profissões ou carreira em computação.",
         "C": "A imagem não fala de inteligência artificial nem de ciências exatas.",
         "E": "A realidade virtual não é exclusiva de jogos, e a imagem não mostra um jogador."},
        "Descreva a imagem com suas palavras antes de ler as alternativas: \"pessoa parada, cercada de mundos\". A alternativa que diz isso é a certa.",
        [rec("desc26", "correta", "Descomplica")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Realidade virtual: imersão sem sair do lugar"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Leitura de imagem sobre tecnologia")],
        "**Objetivo:** relacionar uma imagem a uma função social da tecnologia.\n\n**O que facilita:** a imagem é bem direta.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n**Dados do INEP:** habilidade H30 de Linguagens; dificuldade facílima (nota equivalente 482).",
        "Se a escola tiver óculos de papelão para celular, faça uma demonstração. Pergunte: o que muda entre ver um vídeo e estar \"dentro\" dele?",
        "Óculos de realidade virtual e mista (como os lançados por grandes empresas de tecnologia) e o uso de simulações em treinamentos médicos tornaram o tema cotidiano.",
        recp("desc26"),
        fontes(26)),
    "27": mc(
        "O trecho de \"Alegria, alegria\" (Caetano Veloso, 1967) diz: \"Caminhando contra o vento, sem lenço e sem documento, no sol de quase dezembro, eu vou\". Em seguida, o eu lírico enumera o que vê: o sol se reparte em crimes, espaçonaves, guerrilhas, Cardinales bonitas, caras de presidentes, beijos, bombas e Brigitte Bardot, as bancas de revista...\n\nA pergunta: quais tipos textuais se destacam na organização do fragmento?",
        "Há uma **ação** que avança (\"Caminhando... eu vou\"), típica da narração, e uma enumeração do que o eu lírico vê pelo caminho (notícias, capas de revista, imagens da cidade), típica da descrição. Os tipos são **narrativo e descritivo**. Resposta **D**.",
        {"A": "Há descrição, mas não argumentação: o eu lírico não defende tese contra a violência urbana.",
         "B": "O texto não é dissertativo; o eu lírico não expõe ponto de vista organizado sobre as notícias.",
         "C": "Não há ordens nem instruções (injuntivo), nem conversa com uma mulher amada.",
         "E": "O eu lírico não ensina ninguém a andar pela cidade; não há injunção."},
        "Tipos textuais em poucas palavras: narrar = contar ações; descrever = mostrar como algo é; injuntivo = mandar ou instruir; argumentativo = defender uma ideia.",
        [rec("desc27", "correta", "Descomplica"), rec("ass27", "E", "Plataforma Assaad"), rec("cnn27", "analise", "CNN Brasil")],
        [cl(LP, TXT, MOD, "Sequências narrativa e descritiva em letra de canção"),
         cl(LP, LIT, GEN, "Alegria, alegria: o eu lírico que caminha e observa a cidade")],
        "**Objetivo:** identificar tipos textuais (sequências) que coexistem num gênero.\n\n**O que facilita:** o verbo no gerúndio (\"caminhando\") e a enumeração de imagens.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n**Curiosidade:** depois da prova, Caetano Veloso gravou um vídeo tentando responder a questões sobre suas músicas, segundo a CNN Brasil.\n\n**Dados do INEP:** habilidade H18 de Linguagens; dificuldade facílima (nota equivalente 487).",
        "Peça que os alunos marquem de uma cor os versos de ação (narração) e de outra os de imagens (descrição).",
        "A canção é marco do Tropicalismo (festival da TV Record de 1967); a enxurrada de notícias que o eu lírico vê nas bancas lembra hoje o excesso de informação nas redes.",
        recp("desc27", "ass27", "cnn27"),
        fontes(27, CNN27)),
    "28": mc(
        "O texto conta que MC Fioti compôs em 2017 o funk \"Bum bum tam tam\", que teve 480 milhões de visualizações no YouTube em nove meses. Pesquisando flautas na internet, achou \"a flautinha do Sebastian Bach\" e fez a música sozinho numa noite. Ele não sabia quem era Bach e não toca flauta. O trecho é da **Partita em Lá menor para flauta solo**, de Johann Sebastian Bach (por volta de 1723).\n\nA pergunta: a incorporação do trecho de Bach na música de MC Fioti demonstra o quê?",
        "Um trecho de música erudita alemã do século XVIII, achado por acaso na internet, virou base de um funk brasileiro de periferia. Elementos de **realidades culturais distintas** se combinaram e criaram uma **nova proposta musical**. Resposta **E**.",
        {"A": "Um uso por acaso não mostra influência \"permanente\" da cultura europeia; e o protagonista da música é o funk.",
         "B": "Fioti não conhecia Bach; não houve intenção de homenagem.",
         "C": "O objetivo não foi divulgar música de concerto; foi fazer um funk.",
         "D": "O uso foi por acaso, mas a música fez sucesso entre os jovens; não estava \"excessivamente distante\" deles."},
        "Fique de olho nas informações do texto: Fioti **não sabia** quem era Bach. Isso derruba as alternativas que falam em homenagem ou intenção.",
        [rec("desc28", "correta", "Descomplica"), rec("agatha28", "A", "Projeto Agatha Edu"), rec("cb28", "enunciado", "Correio Braziliense")],
        [cl(ART, ARV, "Música", "Bum bum tam tam: Bach sampleado no funk"),
         cl(ART, ARV, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Mistura de erudito e popular na música brasileira")],
        "**Objetivo:** reconhecer o diálogo entre culturas diferentes numa produção musical.\n\n**O que facilita:** o texto conta toda a história da criação.\n\n**O que dificulta:** A e B usam termos (eurocêntrica, referenciais estéticos) que parecem sofisticados.\n\n**Dados do INEP:** habilidade H14 de Linguagens; dificuldade mediana (nota equivalente 609).",
        "Toque o trecho da Partita de Bach e depois o início do funk. Pergunte à turma o que mudou (ritmo, batida, contexto) e o que permaneceu (a melodia).",
        "O uso de *samples* (trechos de outras músicas) é comum no funk e no hip-hop e envolve debates sobre direitos autorais.",
        recp("desc28", "agatha28", "cb28"),
        fontes(28, AG28, CB28)),
    "29": mc(
        "Na letra \"Seu delegado\", do Trio Forrozão, o narrador conta: é viúvo com um filho; casou com uma viúva; a sogra (mãe da esposa) casou com o filho dele; do casamento nasceu um garoto. A partir daí, os parentescos se embaralham (\"ele é meu neto e eu sou cunhado dele\", \"a minha nora é minha sogra\", \"meu filho meu sogro é\") e ele conclui: \"Nessa confusão já nem sei quem sou / Acaba esse garoto sendo meu avô\".\n\nA pergunta: o que a suposição do último verso sinaliza sobre a intenção do autor?",
        "A canção é toda uma brincadeira com as relações de parentesco cruzadas. O último verso leva o absurdo ao máximo: o garoto, que é neto, acabaria sendo **avô** do narrador. A suposição serve para **reforçar o humor da situação**. Resposta **B**.",
        {"A": "A canção não critica as famílias modernas; brinca com uma situação absurda.",
         "C": "O narrador fica confuso com toda a situação, não perplexo com um parente específico.",
         "D": "O garoto não causa a confusão; a confusão vem dos casamentos cruzados.",
         "E": "A letra não questiona os papéis na família; ela se diverte com o nó de parentescos."},
        "Pergunte: o tom da canção é **sério ou cômico**? A alternativa certa tem que combinar com o tom.",
        [rec("desc29", "correta", "Descomplica"), rec("ass29", "A", "Plataforma Assaad"), rec("nsc29", "analise", "NSC Total")],
        [cl(LP, LIT, GEN, "Humor em letra de forró: o absurdo dos parentescos cruzados"),
         cl(LP, TXT, LEIT, "Efeito de humor construído pelo exagero no verso final")],
        "**Objetivo:** reconhecer o efeito de sentido do desfecho de uma letra humorística.\n\n**O que facilita:** o tom cômico é evidente.\n\n**O que dificulta:** A e E dão uma leitura \"séria\" que pode atrair quem procura crítica social em tudo.\n\n**Curiosidade:** a \"questão do delegado\" virou meme nas redes sociais logo após a prova, segundo o NSC Total.\n\n**Dados do INEP:** habilidade H23 de Linguagens; dificuldade fácil (nota equivalente 558).",
        "Desenhe com a turma a árvore genealógica da canção e verifique se o garoto pode mesmo ser \"avô\". É um bom exercício de lógica e de leitura.",
        "A letra lembra a canção americana \"I'm My Own Grandpa\", com o mesmo enredo de parentescos cruzados.",
        recp("desc29", "ass29", "nsc29"),
        fontes(29, NSC29)),
    "30": mc(
        "O cartaz da campanha \"Chega de fiu fiu!\" traz a frase \"para nós, a rua é **um campo de batalha**\" e o desenho de uma mulher com o **nariz e a boca cobertos por um lenço**, olhando de frente.\n\nA pergunta: a imagem da mulher com o lenço é a representação não verbal de quê?",
        "A frase compara a rua a um campo de batalha. O lenço no rosto lembra quem se protege numa luta ou num protesto. A imagem é a **metáfora de que as mulheres precisam defender-se do assédio masculino**. Resposta **B**.",
        {"A": "O lenço cobre a boca, o que sugere silêncio; mas a mulher encara o leitor, e a frase fala de batalha, não de proibição de denunciar.",
         "C": "O olhar firme não mostra vergonha nem tentativa de se esconder.",
         "D": "A ideia de batalha é de enfrentamento, não de passar despercebida.",
         "E": "A imagem não mostra incapacidade; mostra alguém preparada para se defender."},
        "Ligue imagem e texto: \"campo de batalha\" + lenço no rosto = **proteção numa luta**.",
        [rec("desc30", "correta", "Descomplica"), rec("ass30", "A", "Plataforma Assaad")],
        [cl(LP, FUN, "Linguagem verbal e não verbal", "Lenço no rosto e 'campo de batalha': metáfora de autodefesa"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Campanha Chega de Fiu Fiu contra o assédio nas ruas")],
        "**Objetivo:** relacionar linguagem verbal e não verbal na construção de uma metáfora.\n\n**O que facilita:** a frase \"campo de batalha\".\n\n**O que dificulta:** o lenço sobre a boca sugere silêncio, o que atrai para A. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H21 de Linguagens; dificuldade dificílima (nota equivalente 695).",
        "Peça que os alunos descrevam o que cada parte da imagem comunica (olhar, lenço, frase) antes de ver as alternativas.",
        "A campanha Chega de Fiu Fiu, da ONG Think Olga, começou em 2013; a importunação sexual virou crime no Brasil com a Lei 13.718/2018.",
        recp("desc30", "ass30"),
        fontes(30)),
    "31": mc(
        "O texto da revista Exame tem o título \"Mulher tem coração clinicamente partido após morte de cachorro\". Conta, com base numa revista médica, que Joanie Simpson teve sinais de infarto e foi diagnosticada com **cardiomiopatia de Takotsubo** (\"síndrome do coração partido\"), explica a condição, diz que ela recebeu alta em dois dias e reproduz o que ela contou ao Washington Post sobre a perda do cão.\n\nA pergunta: em qual gênero o texto se enquadra?",
        "O texto tem título que resume o fato, informa o que aconteceu, com quem, onde (Houston) e cita fontes (revista médica, jornal). É o gênero **notícia**, que **divulga fatos** sobre a síndrome do coração partido. Resposta **E**.",
        {"A": "Conto é ficção; o texto relata um caso real, com fontes.",
         "B": "Depoimento é escrito pela própria pessoa, em primeira pessoa; aqui um jornalista conta o caso.",
         "C": "Reportagem aprofunda um tema com várias fontes e análise; o texto é curto, relata um caso e só explica a doença brevemente.",
         "D": "Relato costuma ser em primeira pessoa, contado por quem viveu; aqui a voz é de um jornalista."},
        "Notícia: título que resume o fato, linguagem objetiva, terceira pessoa e fontes citadas. Reportagem vai além: investiga e aprofunda.",
        [rec("desc31", "correta", "Descomplica"), rec("ass31", "C", "Plataforma Assaad")],
        [cl(LP, TXT, LEIT, "Gênero notícia: caso da síndrome do coração partido"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Diferença entre notícia, reportagem, relato e depoimento")],
        "**Objetivo:** reconhecer o gênero de um texto jornalístico.\n\n**O que facilita:** o título no estilo jornalístico e a citação de fontes.\n\n**O que dificulta:** a diferença entre notícia e reportagem (C), já que o texto explica a doença com termos técnicos.\n\n**Dados do INEP:** habilidade H1 de Linguagens; dificuldade mediana (nota equivalente 588).",
        "Leve uma notícia e uma reportagem do mesmo jornal sobre temas de saúde e peça que a turma compare tamanho, fontes e profundidade.",
        "A cardiomiopatia de Takotsubo é reconhecida pela cardiologia como quadro ligado a estresse emocional intenso; o luto por animais de estimação vem ganhando atenção de psicólogos.",
        recp("desc31", "ass31"),
        fontes(31)),
    "32": mc(
        "No trecho de *Casos de Minas*, de Olavo Romano, Chiquito e o pai, o velho Chico Lourenço, \"de tão parecidos\" nunca se deram bem: \"cada qual mais topetudo\". Quando o marido reclamava da natureza forte do filho, dona Aparecida respondia sempre igual: \"**Quem herda, não rouba**\". E o velho se acalmava.\n\nA pergunta: com que intenção a personagem emprega o ditado?",
        "A \"herança\" do ditado não é de terras, mas de **temperamento**: Chiquito é teimoso porque puxou ao pai. Com o ditado, dona Aparecida **justifica o gênio difícil de Chiquito** (e, de quebra, lembra ao marido que ele é igual). Resposta **B**.",
        {"A": "Ela não critica o filho; ela o defende, explicando de onde vem o gênio dele.",
         "C": "O texto fala de terras repartidas, mas o ditado responde à reclamação sobre a natureza forte, não sobre herança de bens.",
         "D": "O velho de fato se acalma, mas isso é efeito da fala; a intenção é justificar o comportamento do filho. Além disso, o texto não mostra o pai violento.",
         "E": "O marido apenas reclama; não há agressividade dele contra o filho no trecho."},
        "Ditados se entendem pelo **contexto**: veja a que fala dona Aparecida está respondendo (a reclamação sobre o gênio do filho).",
        [rec("desc32", "correta", "Descomplica"), rec("ass32", "analise", "Plataforma Assaad")],
        [cl(LP, GRA, "Semântica e sentido das palavras", "Ditado popular em sentido figurado: herança de temperamento"),
         cl(LP, LIT, REP, "Causo mineiro: relação entre pai e filho")],
        "**Objetivo:** interpretar o uso de um ditado popular num contexto narrativo.\n\n**O que facilita:** o texto já diz que pai e filho eram \"tão parecidos\".\n\n**O que dificulta:** a menção às terras repartidas pode puxar para o sentido literal de herança (C).\n\n**Dados do INEP:** habilidade H23 de Linguagens; dificuldade fácil (nota equivalente 508).",
        "Peça que os alunos tragam ditados que a família usa e expliquem em que situação eles aparecem. Mostre que o sentido muda conforme o contexto.",
        "Sem gancho de atualidade direto; vale relacionar com a forma como provérbios circulam hoje em memes.",
        recp("desc32", "ass32"),
        fontes(32)),
    "33": mc(
        "O Texto I apresenta o projeto **#UmLambePorDia**, do escritor Leonardo Beltrão, em Belo Horizonte: a cada dia, um cartaz no estilo **lambe-lambe** com um poema é colado pela cidade, para que as pessoas reparem na beleza das esquinas e no poder da palavra. O Texto II é a foto de um desses cartazes num poste: \"ONTEM, FUI DORMIR COM SAUDADES DE MIM E HOJE, SUBITAMENTE, VOLTEI.\"\n\nA pergunta: considerando a função que os cartazes de poste costumam ter nas grandes cidades, o texto evidencia o quê?",
        "Cartazes de poste normalmente anunciam serviços, shows ou ofertas. O projeto usa esse mesmo suporte para espalhar **poesia**. Há a **disseminação da arte poética em um veículo não convencional**. Resposta **A**.",
        {"B": "O projeto quer surpreender e fazer as pessoas repararem na cidade, não manter expectativas.",
         "C": "O texto não diz que é **necessário** expor poemas pequenos em vários suportes; fala de um projeto específico.",
         "D": "O lambe-lambe é comum, mas o que chama a atenção é o uso incomum (poesia), não o caráter corriqueiro do suporte.",
         "E": "A beleza das esquinas é um objetivo do projeto, mas a pergunta pede a relação com a função habitual dos cartazes."},
        "A pergunta dá a pista: \"considerando a função que os cartazes **normalmente** exercem\". Compare o uso normal com o uso do projeto.",
        [rec("desc33", "correta", "Descomplica")],
        [cl(LP, DIG, "o texto literário típico da cultura de massa: o suporte textual em gêneros digitais", "Poesia em lambe-lambe: suporte não convencional"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Cartaz de rua com função poética")],
        "**Objetivo:** relacionar gênero, suporte e finalidade.\n\n**O que facilita:** o contraste entre anúncio e poema é claro.\n\n**O que dificulta:** E retoma palavras do texto (esquinas, Belo Horizonte).\n\n**Dados do INEP:** habilidade H4 de Linguagens; dificuldade mediana (nota equivalente 593).",
        "Proponha que a turma escreva poemas curtos e faça um \"lambe\" para o mural da escola. Discuta como o lugar muda a leitura do texto.",
        "Projetos de poesia urbana (lambes, grafites com versos, poemas em ônibus) seguem ativos em várias capitais.",
        recp("desc33"),
        fontes(33)),
    "34": mc(
        "No trecho de *Os da minha rua*, do angolano Ondjaki, o narrador compara a vida a uma brincadeira na rua que acaba de repente, quando um mais velho chama para jantar: \"nunca ninguém nos avisou que aquele era mesmo o último Carnaval da Vitória\". Lembra que o Carnaval chegava sempre de repente porque \"nós, **as crianças**, vivíamos num tempo fora do tempo\"; que a avó Nhé chamava a véspera de \"dia da véspera do Carnaval\"; e que os dias mágicos passam depressa e deixam marcas na memória, \"que alguns chamam também de coração\".\n\nA pergunta: as significações afetivas do fragmento pressupõem o reconhecimento de quê?",
        "O narrador adulto lembra o passado, mas a emoção do texto vem do **olhar de criança**: o tempo sem calendário, a brincadeira interrompida pelo jantar, o Carnaval que chega de repente, as fantasias \"sonhadas e inventadas\". O afeto nasce da **perspectiva infantil assumida pela voz narrativa**. Resposta **A**.",
        {"B": "A narração vai e volta entre reflexão e lembrança, mas a linearidade não é o que cria o afeto.",
         "C": "O texto não tenta \"materializar\" lembranças (torná-las objetos); ele as revive pelo olhar da criança.",
         "D": "É a armadilha mais forte: o texto é de memória, mas a memória sozinha não explica o afeto. O que o cria é ver tudo com os olhos da criança que o narrador foi.",
         "E": "Não há relatos factuais objetivos alternando com impressões; tudo é visto de forma afetiva."},
        "Procure no texto **quem vê** as coisas: \"Nós, as crianças...\". O ponto de vista explica o tom.",
        [rec("desc34", "correta", "Descomplica"), rec("ass34", "D", "Plataforma Assaad"), rec("agatha34", "analise", "Projeto Agatha Edu")],
        [cl(LP, LIT, REP, "Os da minha rua: memória contada pela perspectiva infantil"),
         cl(LP, LIT, GEN, "Narrativa memorialística da literatura angolana")],
        "**Objetivo:** reconhecer como o foco narrativo produz sentidos afetivos.\n\n**O que facilita:** a frase \"Nós, as crianças, vivíamos num tempo fora do tempo\".\n\n**O que dificulta:** D é muito atraente, porque o texto é claramente de memória. Pela nota do INEP, foi uma das questões mais difíceis do 1º dia.\n\n**Dados do INEP:** habilidade H16 de Linguagens; dificuldade classificada como impossível (nota equivalente 744).",
        "Peça que os alunos escrevam uma lembrança de infância de dois jeitos: como adulto que analisa e como criança que vive a cena. Compare o efeito.",
        "A Lei 10.639/2003 tornou obrigatório o ensino de história e cultura afro-brasileira e africana, o que inclui autores como Ondjaki.",
        recp("desc34", "ass34", "agatha34"),
        fontes(34, AG34)),
    "35": mc(
        "O texto do site Ludopédio conta que o futebol feminino só entrou no videogame *Fifa* na versão 16 (2015), depois de uma petição online com milhares de assinaturas. Vendo um nicho de mercado, a EA Sports produziu o jogo com 12 seleções femininas. Mais de 40% dos praticantes de futebol nos Estados Unidos são meninas, e para elas ver o futebol feminino no jogo é muito importante. O texto conclui que isso é \"um grande passo para a sua popularização na luta pela igualdade de gênero\".\n\nA pergunta: que função relevante os jogos eletrônicos podem ter na abordagem do futebol?",
        "A frase final do texto responde: incluir o futebol feminino no videogame ajuda a **popularizar a modalidade** e a **promover a igualdade de gênero**. Resposta **A**.",
        {"B": "O texto não fala de jogos anteriores malsucedidos no mercado.",
         "C": "A empresa apresentou o jogo como inovação, mas a função relevante destacada é social (igualdade), não comercial.",
         "D": "O nicho de mercado é a motivação da empresa, não a função relevante que o texto valoriza.",
         "E": "É o oposto: o texto diz que o jogo ajuda a combater o machismo, não a reforçar estereótipos."},
        "Veja o que o autor **valoriza** no fim do texto (\"um grande passo... na luta pela igualdade de gênero\").",
        [rec("desc35", "correta", "Descomplica")],
        [cl(EF, PC, "o esporte", "Futebol feminino nos videogames e popularização da modalidade"),
         cl(EF, PC, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Igualdade de gênero no esporte e na cultura juvenil")],
        "**Objetivo:** reconhecer a função social dos jogos eletrônicos em relação ao esporte.\n\n**O que facilita:** a conclusão explícita do texto.\n\n**O que dificulta:** C e D usam informações do texto (inovação, nicho), mas tratam do lucro, não da função social.\n\n**Dados do INEP:** habilidade H9 de Linguagens; dificuldade facílima (nota equivalente 503).",
        "Pergunte quem na turma joga games de futebol e se já jogou com times femininos. Discuta o que muda quando um grupo aparece (ou não) num jogo popular.",
        "A Copa do Mundo feminina de 2027 será no Brasil, o que deve ampliar a visibilidade da modalidade, inclusive nos games.",
        recp("desc35"),
        fontes(35)),
}

salvar(PROVA, F)

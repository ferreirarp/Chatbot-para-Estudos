#!/usr/bin/env python3
"""ENEM 2025, reaplicação (2ª aplicação/PPL), 1º dia (caderno 1, azul): fichas das questões 1 a 10
(1 a 5 nas versões inglês e espanhol)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D1_CD1"
LP, ING, ESP, EF, ART = "Língua Portuguesa", "Língua Inglesa", "Língua Espanhola", "Educação Física", "Artes"
LE = "Língua estrangeira: leitura e gramática (complemento)"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
HP = "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-{n}/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-ppl/dia-1-questao-{n}"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2025-2/1dia/enem2025-2_1dia.pdf"

novo("objetivo_d1", "Resolução comentada do 1º dia da 2ª aplicação do ENEM 2025 (Curso Objetivo, PDF)", OBJ, "comentario")
for n in range(1, 11):
    novo(f"hp{n}", f"Resolução comentada da questão {n} (2ª aplicação)", HP.format(n=n), "comentario")
novo("hp1e", "Resolução comentada da questão 1, opção espanhol (2ª aplicação)",
     "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-1-espanhol/", "comentario")
for n in range(1, 6):
    for lg, nome in (("ingles", "inglês"), ("espanhol", "espanhol")):
        novo(f"mem{n}{lg[0]}", f"Resolução passo a passo da questão {n}, {nome} (ENEM 2025 PPL)", MEM.format(n=f"{n}-{lg}"), "comentario")
for n in range(6, 11):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2025 PPL)", MEM.format(n=n), "comentario")
novo("viola", "Viola Davis", "https://pt.wikipedia.org/wiki/Viola_Davis", "wikipedia")
novo("avc", "Acidente vascular cerebral (AVC)", "https://pt.wikipedia.org/wiki/Acidente_vascular_cerebral", "wikipedia")
novo("calvin", "Calvin and Hobbes (Calvin e Haroldo)", "https://pt.wikipedia.org/wiki/Calvin_and_Hobbes", "wikipedia")
novo("duna", "Duna (romance de Frank Herbert)", "https://pt.wikipedia.org/wiki/Duna_(romance)", "wikipedia")
novo("herbert", "Frank Herbert", "https://pt.wikipedia.org/wiki/Frank_Herbert", "wikipedia")
novo("porto_rico", "Porto Rico", "https://pt.wikipedia.org/wiki/Porto_Rico", "wikipedia")
novo("residuo_eletronico", "Resíduo eletrônico (lixo eletrônico)", "https://pt.wikipedia.org/wiki/Res%C3%ADduo_eletr%C3%B4nico", "wikipedia")
novo("reciclagem", "Reciclagem", "https://pt.wikipedia.org/wiki/Reciclagem", "wikipedia")
novo("bullying", "Bullying", "https://pt.wikipedia.org/wiki/Bullying", "wikipedia")
novo("culinaria_bolivia", "Culinária da Bolívia", "https://pt.wikipedia.org/wiki/Culin%C3%A1ria_da_Bol%C3%ADvia", "wikipedia")
novo("trabalho_cuidado", "Trabalho de cuidado (inclui o trabalho não remunerado das mulheres)", "https://pt.wikipedia.org/wiki/Trabalho_de_cuidado", "wikipedia")
novo("dupla_jornada", "Dupla jornada", "https://pt.wikipedia.org/wiki/Dupla_jornada", "wikipedia")
novo("maria_lenk", "Maria Lenk", "https://pt.wikipedia.org/wiki/Maria_Lenk", "wikipedia")
novo("lusiadas", "Os Lusíadas", "https://pt.wikipedia.org/wiki/Os_Lus%C3%ADadas", "wikipedia")
novo("amelia", "Ai! que saudade da Amélia (samba de Mário Lago e Ataulfo Alves)", "https://pt.wikipedia.org/wiki/Ai!_que_saudade_da_Am%C3%A9lia", "wikipedia")
novo("chiaroscuro", "Chiaroscuro (álbum de Pitty, com \"Desconstruindo Amélia\")", "https://pt.wikipedia.org/wiki/Chiaroscuro_(%C3%A1lbum)", "wikipedia")
novo("tomie", "Tomie Ohtake", "https://pt.wikipedia.org/wiki/Tomie_Ohtake", "wikipedia")
novo("barbie", "Barbie (filme de 2023)", "https://pt.wikipedia.org/wiki/Barbie_(filme)", "wikipedia")


def ft(*urls):
    return tuple(urls)


F = {
    "1-ingles": mc(
        "O texto é uma resenha curta do livro de memórias *Finding me*, da atriz Viola Davis. Ele conta o caminho do livro: infância com **pobreza e problemas familiares**, a descoberta da atuação e, depois, a **recusa de papéis estereotipados** oferecidos a mulheres negras, o que abriu espaço para papéis importantes.\n\nA pergunta: a expressão do título, *Finding me*, está ligada a qual questão?",
        "*Finding me* quer dizer \"encontrando a mim mesma\". Quem é procurada é **a própria autora**. O texto mostra esse percurso: ela parte de uma infância difícil, descobre a profissão e passa a **recusar o papel que os outros queriam dar a ela**. Escolher quem ser, em vez de aceitar o rótulo, é **construir a própria identidade**. Resposta **A**.",
        {"B": "Os papéis oferecidos a mulheres negras aparecem no texto, mas como uma etapa da história **dela**. O título fala de uma pessoa (\"me\"), não do desempenho de um grupo.",
         "C": "Ser um livro de memórias (*memoir*) é o **gênero** da obra. O título não diz \"memórias\"; diz o que ela foi buscar: a si mesma.",
         "D": "Os problemas familiares são citados de passagem, junto com a pobreza. Não são o centro do título.",
         "E": "Os traumas de infância são o **ponto de partida** do livro. O título aponta para a chegada: o encontro consigo mesma."},
        "Em questões sobre **título**, traduza com cuidado as palavras pequenas. Aqui, o \"me\" mostra que o assunto é a pessoa, e o verbo *finding* mostra um processo de busca.",
        [rec("mem1i", "analise", "Memorize Vestibular"), rec("hp1", "A", "Hplus Medicina"), rec("viola", "dica")],
        [cl(ING, LE, "Compreensão global do texto", "Sentido do título de uma autobiografia (Finding me) e construção de identidade"),
         cl(ING, ARG, "função sociocomunicativa do gênero", "Resenha de livro de memórias")],
        "**Objetivo:** relacionar o título de uma obra ao percurso descrito na resenha.\n\n**O que facilita:** o texto é curto e o vocabulário é comum.\n\n**O que dificulta:** todas as alternativas citam algo que **está** no texto (memórias, traumas, família, atrizes negras). O estudante precisa escolher o que explica o **título**, e não só o que aparece no texto. É uma questão de hierarquia de informações.\n\n**Dados do INEP:** habilidade H5 (associar vocábulos e expressões de um texto em língua estrangeira ao seu tema); dificuldade mediana (cerca de 603 pontos).",
        "Peça que os alunos escrevam um título em inglês para a própria história de vida, com no máximo três palavras, e expliquem a escolha. Depois compare com *Finding me* e discuta como um título resume o \"movimento\" de uma narrativa.",
        "Viola Davis é uma das poucas artistas com Oscar, Emmy e Tony de atuação, e fala com frequência sobre a falta de papéis de qualidade para atrizes negras. O tema da representatividade no cinema pode render debate em sala.",
        recp("viola"),
        ft(HP.format(n=1), MEM.format(n="1-ingles"))),
    "2-ingles": mc(
        "O cartaz usa a palavra **FAST** (\"rápido\") como sigla. Cada letra começa uma linha com uma foto e uma pergunta:\n- **F**ace: o rosto caiu de um lado? A pessoa consegue sorrir?\n- **A**rms: consegue levantar os dois braços e mantê-los?\n- **S**peech: a fala está enrolada?\n- **T**ime to call 999: hora de ligar para a emergência se aparecer **qualquer um** desses sinais.\n\nNo rodapé: *When stroke strikes, act F.A.S.T.*\n\nA pergunta: qual é o objetivo da combinação de texto e imagens?",
        "*Stroke* é **AVC** (acidente vascular cerebral). O cartaz ensina a **reconhecer os sinais** de um AVC (rosto caído, braço fraco, fala enrolada) e a agir rápido, chamando a emergência. As fotos mostram cada sinal; a sigla ajuda a memorizar. É uma orientação para **identificar um problema médico**. Resposta **E**.",
        {"A": "Quem traduz *stroke* como \"golpe\" pode pensar em agressão. Mas as fotos mostram sintomas, não violência.",
         "B": "O cartaz não ensina procedimentos de primeiros socorros (como posicionar a pessoa). Ele ensina a **reconhecer** sinais e chamar ajuda.",
         "C": "Nada no cartaz trata de apoio emocional.",
         "D": "Não há referência a acidentes de trânsito. \"Acidente\" vascular cerebral é um problema de saúde, não um acidente de carro."},
        "Siglas em cartazes são pistas fortes. Leia as palavras que cada letra forma (*Face, Arms, Speech, Time*) e pergunte: o que elas têm em comum?",
        [rec("avc", "correta"), rec("mem2i", "analise", "Memorize Vestibular"), rec("hp2", "A", "Hplus Medicina")],
        [cl(ING, ARG, "função sociocomunicativa do gênero", "Cartaz de campanha de saúde: sinais de AVC (sigla FAST)"),
         cl(ING, LE, "Vocabulário e expressões em contexto", "Stroke = AVC; relação entre texto verbal e não verbal")],
        "**Objetivo:** reconhecer a finalidade de um cartaz de saúde pública pela articulação entre palavras e imagens.\n\n**O que facilita:** as fotos (rosto, braço, boca, celular) são bem claras.\n\n**O que dificulta:** a palavra *stroke* pode ser desconhecida; quem não sabe que significa AVC ainda consegue resolver pelas fotos e pelas perguntas.\n\n**Dados do INEP:** habilidade H7 (relacionar um texto em língua estrangeira às estruturas linguísticas, à sua função e ao seu uso social); dificuldade mediana (cerca de 580 pontos).\n\n**Observação:** 999 é o número de emergência do Reino Unido; no Brasil, o equivalente é o SAMU (192).",
        "Mostre o cartaz e peça que os alunos criem uma versão em português com uma sigla que funcione. É uma boa ponte com Biologia: o que acontece no cérebro durante um AVC e por que o tempo importa.",
        "O AVC está entre as principais causas de morte e incapacidade no Brasil e no mundo. Campanhas de reconhecimento rápido dos sinais existem em vários países, porque o tratamento funciona melhor nas primeiras horas.",
        recp("avc"),
        ft(HP.format(n=2), MEM.format(n="2-ingles"))),
    "3-ingles": mc(
        "Tirinha de Calvin e Haroldo (*Calvin and Hobbes*). No primeiro quadro, a mãe pede: \"Tire o chapéu na mesa, Calvin\". Ele pensa: *Here comes the hurricane* (\"lá vem o furacão\"). No segundo, ele tira o chapéu e a mãe grita: \"Você cortou o cabelo!!\". Calvin diz que foi o Haroldo (Hobbes). A mãe continua brava, e Calvin insiste que não foi ele.\n\nA pergunta: Calvin usa \"hurricane\" para falar da reação da mãe a quê?",
        "Calvin estava de chapéu justamente para **esconder o cabelo cortado**. Quando a mãe manda tirar o chapéu, ele sabe que ela vai ver o corte e **explodir**, como um furacão. E é o que acontece no quadro seguinte. A reação prevista é ao **corte de cabelo**. Resposta **A**.",
        {"B": "O \"furacão\" é a reação **da mãe**, não uma postura agressiva de Calvin.",
         "C": "Não há atraso para o jantar; ele já está sentado à mesa.",
         "D": "É a armadilha da questão. O chapéu é o motivo do **pedido** da mãe, mas o \"furacão\" vem depois, quando ela vê o que o chapéu escondia.",
         "E": "Ninguém reclama da comida na tirinha."},
        "Em tirinhas, o humor costuma estar na **expectativa** que o personagem cria e no que o quadro seguinte revela. Leia até o fim antes de decidir a que uma fala se refere.",
        [rec("calvin", "dica"), rec("mem3i", "analise", "Memorize Vestibular"), rec("hp3", "D", "Hplus Medicina")],
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Uso figurado de \"hurricane\" para uma reação explosiva"),
         cl(ING, LE, "Compreensão global do texto", "Leitura de tirinha: antecipação e revelação")],
        "**Objetivo:** interpretar uma metáfora (\"hurricane\") a partir da sequência da tirinha.\n\n**O que facilita:** a fala \"YOU CUT YOUR HAIR!!\" é direta e fácil de entender.\n\n**O que dificulta:** a palavra *hat* aparece logo no primeiro quadro, ao lado do pensamento de Calvin, o que leva a marcar D. É preciso perceber que o chapéu escondia o cabelo.\n\n**Dados do INEP:** habilidade H5; dificuldade mediana (cerca de 600 pontos).",
        "Peça que os alunos listem outras metáforas de fenômenos naturais usadas para emoções, em inglês e em português (\"storm\", \"tempestade em copo d'água\", \"explodir\"). Depois, que desenhem um quadro extra para a tirinha.",
        "Tiras de jornal clássicas como Calvin e Haroldo continuam circulando nas redes sociais décadas depois de encerradas. Discuta com a turma por que o humor de situações familiares atravessa gerações.",
        recp("calvin"),
        ft(HP.format(n=3), MEM.format(n="3-ingles"))),
    "4-ingles": mc(
        "Texto de jornal sobre o romance *Duna* (*Dune*), de Frank Herbert. Ele mostra que o livro descreve um planeta seco e devastado, em que os ricos se protegem em bolhas com ar-condicionado. Em 1963, isso parecia estranho; hoje parece \"a história do nosso tempo\". Depois vem a pergunta: como Herbert previu isso? A resposta do texto: ele tinha contato próximo com os povos **Quileute e Hoh**, e **ambientalistas indígenas** o alertaram sobre os danos do industrialismo.\n\nA pergunta: o que o texto destaca sobre o romance?",
        "O último parágrafo responde à pergunta do próprio texto. O ambientalismo de *Duna* teve uma fonte \"perto de casa\": comunidades indígenas dos Estados Unidos que sofriam danos ambientais e que **avisaram Herbert** de que o problema poderia ficar planetário. Ele levou esse aviso para o livro. Ou seja, o romance foi **inspirado em conhecimentos de indígenas estadunidenses**. Resposta **D**.",
        {"A": "O texto diz o contrário: em 1963, a visão do livro era \"profundamente estranha\" (*deeply strange*). Não fala em aclamação pelo movimento ambientalista naquele ano.",
         "B": "O texto não compara o livro a trabalhos científicos. Ele é chamado de épico de ficção científica.",
         "C": "Os indígenas foram a **fonte do alerta**, mas o livro não é apresentado como representante da cultura deles.",
         "E": "O texto diz que a história \"não parece mais estranha\" hoje, mas não afirma que o livro foi valorizado por causa da popularização do conceito de mudança climática."},
        "Quando um texto faz uma **pergunta a si mesmo** (*How did Mr. Herbert foresee...?*), a resposta costuma vir logo depois e é o ponto central.",
        [rec("duna", "enunciado"), rec("herbert", "correta"), rec("mem4i", "analise", "Memorize Vestibular"), rec("hp4", "C", "Hplus Medicina")],
        [cl(ING, LE, "Compreensão global do texto", "Identificação da informação central: origem indígena do ambientalismo de Duna"),
         cl(ING, "Estudo do texto literário", "relações entre literatura, outras artes e outros saberes", "Ficção científica e crise climática")],
        "**Objetivo:** localizar a ideia principal de um texto jornalístico sobre literatura.\n\n**O que facilita:** a pergunta \"How did Mr. Herbert foresee our predicament?\" anuncia exatamente o que a questão cobra.\n\n**O que dificulta:** o texto é longo para o padrão das questões de inglês, e as alternativas A e E usam datas e ideias que aparecem no primeiro bloco. Vocabulário menos comum (*prescient*, *predicament*, *wrought*) também pesa.\n\n**Dados do INEP:** habilidade H6 (utilizar os conhecimentos da língua estrangeira e de seus mecanismos como meio de ampliar as possibilidades de acesso a informações, tecnologias e culturas); dificuldade alta (cerca de 625 pontos, faixa \"Difícil\").",
        "Combine com Geografia e Sociologia: peça que os alunos pesquisem como povos indígenas no Brasil também alertam sobre crises ambientais (por exemplo, as falas de lideranças indígenas sobre a Amazônia). Compare com o caso de Herbert e discuta o valor dos conhecimentos tradicionais.",
        "Os filmes recentes de *Duna* reacenderam o interesse pelo livro. O debate sobre a participação de povos indígenas nas decisões climáticas aparece com frequência nas conferências da ONU sobre o clima, incluindo a COP30, realizada em Belém em 2025.",
        recp("duna", "herbert"),
        ft(HP.format(n=4), MEM.format(n="4-ingles"))),
    "5-ingles": mc(
        "Trecho de poema em que alguém pede que o eu lírico repita o que disse e tenta adivinhar sua origem: \"Molleta? Prieta? Morena? Ohh African!\". O eu lírico responde: \"Soy Puertorriqueña / Yes, Puertorican\". Depois diz que seu inglês é \"coberto de temperos do Caribe\", temperos que o outro pode achar estranhos.\n\nA pergunta: nesse poema sobre identidade, o que o eu lírico aborda?",
        "O eu lírico **corrige** o interlocutor que tenta encaixá-lo em rótulos: afirma ser porto-riquenha, **em espanhol e em inglês**. Depois, em vez de se envergonhar do sotaque, compara seu inglês a uma comida com **temperos do Caribe**: algo que tem sabor próprio. Isso mostra **orgulho da ancestralidade porto-riquenha**. Resposta **D**.",
        {"A": "\"African\" é um palpite **do outro**, que o eu lírico corrige com \"Soy Puertorriqueña\".",
         "B": "O poema usa algumas palavras em espanhol, mas não fala da riqueza do vocabulário dessa língua.",
         "C": "Quem pede para repetir é o interlocutor. O eu lírico não mostra dificuldade; mostra que seu inglês tem marcas da sua origem.",
         "E": "Os \"temperos\" são uma **metáfora** do sotaque e da cultura. O poema não trata de culinária."},
        "Em poemas, palavras do cotidiano (temperos, comida) costumam ter **sentido figurado**. Pergunte: o que o eu lírico está comparando com o quê?",
        [rec("porto_rico", "dica"), rec("mem5i", "analise", "Memorize Vestibular"), rec("hp5", "A", "Hplus Medicina")],
        [cl(ING, "Estudo do texto literário", "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Eu lírico e afirmação de identidade porto-riquenha; metáfora dos \"temperos\""),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Bilinguismo e identidade latina nos Estados Unidos")],
        "**Objetivo:** interpretar como um poema constrói a afirmação de uma identidade cultural.\n\n**O que facilita:** o verso \"Soy Puertorriqueña / Yes, Puertorican\" é claro.\n\n**O que dificulta:** o trecho mistura inglês e espanhol, usa palavras regionais (*molleta*, *prieta*) e uma metáfora (*spices*). A palavra \"African\" e a ideia de \"repeat\" atraem para A e C.\n\n**Dados do INEP:** habilidade H8 (reconhecer a importância da produção cultural em língua estrangeira como representação da diversidade cultural e linguística); dificuldade alta (cerca de 644 pontos, a mais difícil das cinco de inglês).",
        "Use o poema para discutir sotaque e preconceito linguístico: peça que os alunos pensem em sotaques regionais do Brasil e em como eles são tratados na mídia. Depois, que escrevam dois versos comparando o próprio jeito de falar a uma comida típica da sua região.",
        "Porto Rico é um território dos Estados Unidos em que espanhol e inglês são línguas oficiais. Artistas porto-riquenhos de grande alcance mundial cantam principalmente em espanhol, o que mostra a força dessa identidade.",
        recp("porto_rico"),
        ft(HP.format(n=5), MEM.format(n="5-ingles"))),
    "1-espanhol": mc(
        "Notícia sobre o lixo eletrônico acumulado em 2021: cerca de **57,4 milhões de toneladas**, mais que o peso da Grande Muralha da China. Especialistas dizem que é **necessário** que casas, empresas e governos levem aparelhos quebrados ou sem uso para lugares onde possam ser **consertados ou reciclados**. Um pesquisador da ONU lembra que 1 milhão de celulares contém ouro, cobre, prata e paládio que poderiam voltar à produção, evitando nova mineração.\n\nA pergunta: o que o texto quer salientar?",
        "Os números impressionam, mas servem de **argumento**. O centro do texto está na frase \"es necesario que hogares, empresas y gobiernos respalden los esfuerzos\" para levar os aparelhos ao conserto ou à reciclagem. O texto quer mostrar a **necessidade de mudar a forma de descartar** os eletrônicos sem uso. Resposta **D**.",
        {"A": "O texto não aponta culpados pelo acúmulo; ele chama todos (casas, empresas, governos) a agir.",
         "B": "Os dados aparecem, mas como **meio** para convencer o leitor. Salientar os dados não é o objetivo final.",
         "C": "Os metais citados são os que **poderiam ser recuperados** de celulares descartados, não a quantidade usada na fabricação.",
         "E": "O texto fala em evitar nova extração para proteger o ambiente, mas não afirma que os recursos naturais estão escassos."},
        "Para achar o objetivo de um texto, procure expressões de **necessidade ou apelo**: *es necesario*, *hay que*, *debemos*. Os números costumam estar ali para sustentar esse apelo.",
        [rec("residuo_eletronico", "correta"), rec("reciclagem", "E"), rec("mem1e", "analise", "Memorize Vestibular"), rec("hp1e", "B", "Hplus Medicina")],
        [cl(ESP, LE, "Compreensão global do texto", "Objetivo do texto: apelo à mudança no descarte de eletrônicos"),
         cl(ESP, ARG, "relação entre usos e propósitos comunicativos", "Dados numéricos como argumento")],
        "**Objetivo:** identificar a finalidade de um texto informativo-argumentativo em espanhol.\n\n**O que facilita:** o tema é conhecido e há muitas palavras parecidas com o português.\n\n**O que dificulta:** a alternativa B descreve bem a **superfície** do texto (há muitos dados), e quem para nos números marca B. É preciso separar dado e propósito.\n\n**Dados do INEP:** habilidade H6; dificuldade mediana (cerca de 568 pontos).\n\n**Observação:** o texto usa \"deshecho\", grafia que aparece no enunciado; a forma usual em espanhol para \"resíduo\" é *desecho*.",
        "Faça um levantamento na turma: quantos celulares parados existem nas casas dos alunos? Pesquise pontos de coleta de eletrônicos na cidade e discuta a ideia de mineração urbana (recuperar metais do lixo).",
        "O volume de lixo eletrônico cresce mais rápido que a reciclagem formal no mundo, segundo relatórios da ONU. No Brasil, a Política Nacional de Resíduos Sólidos prevê a logística reversa para eletroeletrônicos.",
        recp("residuo_eletronico", "reciclagem"),
        ft("https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-1-espanhol/", MEM.format(n="1-espanhol"))),
    "2-espanhol": mc(
        "Texto do jornal *El País*, na seção \"En primera persona\", com o título \"A mim também assediaram\": histórias de superação de bullying. Yaiza, de 14 anos, conta **com as próprias palavras** e entre aspas o que viveu desde os 7: um grupo de colegas a encurralava e insultava na sala, no pátio e nos vestiários.\n\nA pergunta: que gênero textual é esse?",
        "Três pistas: o texto está **em primeira pessoa** (\"Lo mío comenzó\", \"me arrinconaban\"); está **entre aspas**, ou seja, são as palavras da própria Yaiza; e conta uma **experiência real** vivida por ela, numa série de relatos de pessoas que passaram por bullying. Isso é um **depoimento**. Resposta **C**.",
        {"A": "Editorial é o texto que expressa a **opinião do jornal**, sem assinatura de uma pessoa contando a própria vida.",
         "B": "Microconto é ficção muito curta. Aqui é um relato real, identificado com nome e idade.",
         "D": "Comunicado é um aviso oficial de uma instituição para o público.",
         "E": "Minibiografia resume a vida de alguém, em geral em terceira pessoa. Aqui há só um episódio, contado pela própria pessoa."},
        "Para identificar gênero, observe **quem fala**, **de onde** (seção do jornal) e **com que finalidade**. Primeira pessoa + experiência real + aspas = depoimento.",
        [rec("bullying", "enunciado"), rec("mem2e", "analise", "Memorize Vestibular")],
        [cl(ESP, ARG, "função sociocomunicativa do gênero", "Depoimento em primeira pessoa (seção \"En primera persona\")")],
        "**Objetivo:** reconhecer o gênero depoimento pelas marcas de primeira pessoa e pelo suporte.\n\n**O que facilita:** o nome da seção (\"En primera persona\") e as aspas já indicam o gênero.\n\n**O que dificulta:** quase nada; foi a questão mais fácil da língua estrangeira nesta prova.\n\n**Dados do INEP:** habilidade H6; facílima (cerca de 484 pontos).",
        "Monte um quadro com os gêneros das alternativas (editorial, microconto, depoimento, comunicado, minibiografia) e peça exemplos de cada um em jornais brasileiros. Pode virar produção: um depoimento curto sobre uma situação de superação, com cuidado para não expor colegas.",
        "Desde 2024, o Código Penal brasileiro prevê o crime de intimidação sistemática (bullying e cyberbullying). Escolas também têm o dever de prevenir esse tipo de violência, segundo a lei de combate ao bullying de 2015.",
        recp("bullying"),
        ft(MEM.format(n="2-espanhol"))),
    "3-espanhol": mc(
        "A escritora Rosa Montero conta que, numa entrevista, disse que lhe restava \"pouco tempo de vida\" e queria fazer o que mais lhe aquecesse o coração. Depois que a entrevista saiu, amigos e leitores mandaram mensagens preocupados com sua saúde, com medo de que ela estivesse \"a punto de **estirar la pata**\" ou, se não fosse isso, mergulhada numa grande depressão.\n\nA pergunta: a que a expressão \"estirar la pata\" se refere?",
        "\"Estirar la pata\" (literalmente, \"esticar a pata\") é uma expressão popular para **morrer**, como \"bater as botas\" em português. O contexto confirma: a frase \"pouco tempo de vida\" deixou os leitores com medo de que ela fosse morrer; e o texto ainda cita um artigo dela sobre a morte. Resposta **B**.",
        {"A": "O carinho dos leitores aparece no fim do texto, mas é a **reação** deles, não o sentido da expressão.",
         "C": "A depressão é citada como **outra** possibilidade (\"o, en su defecto\"): ou ela ia morrer, ou estava deprimida. São duas coisas diferentes.",
         "D": "Nada no trecho indica crescimento profissional.",
         "E": "Ela fala em trabalhar menos como repórter, mas a expressão não se refere a isso."},
        "Expressões idiomáticas raramente se traduzem palavra por palavra. Use o **contexto**: o que os amigos temiam ao ler \"pouco tempo de vida\"?",
        [rec("mem3e", "analise", "Memorize Vestibular")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Expressão idiomática \"estirar la pata\" (morrer)")],
        "**Objetivo:** inferir o sentido de uma expressão idiomática pelo contexto.\n\n**O que facilita:** \"me queda poco tiempo de vida\" e a menção à morte no artigo anterior.\n\n**O que dificulta:** a alternativa C usa uma palavra que está **na mesma frase** (\"depresión\"). Quem não percebe o \"o, en su defecto\" (\"ou, na falta disso\") pode juntar as duas ideias.\n\n**Dados do INEP:** habilidade H5; dificuldade mediana (cerca de 576 pontos).\n\n**Observação:** o comando chama o texto de \"entrevista ao El País\", mas o trecho é uma **coluna** em que Montero comenta a entrevista que deu. Isso não muda a resposta.",
        "Peça que os alunos montem um pequeno glossário de expressões para \"morrer\" em português e em espanhol (\"bater as botas\", \"estirar la pata\", \"irse al otro barrio\") e discutam por que usamos expressões indiretas para falar da morte (eufemismo).",
        "Rosa Montero é uma das autoras espanholas mais lidas e escreve colunas semanais no *El País*. O episódio mostra como uma frase tirada de contexto pode viralizar e gerar interpretações erradas.",
        [],
        ft(MEM.format(n="3-espanhol"))),
    "4-espanhol": mc(
        "Crônica boliviana sobre a sopa de amendoim (*maní*). A narradora descasca amendoim com Rosalba, que explica: o amendoim é um produto adaptado àquelas terras, assim como as **receitas espanholas e francesas foram adaptadas**. Nas receitas com avelãs e amêndoas, entraram o **amendoim e as amêndoas do Beni**; a lebre virou **cuí** (porquinho-da-índia); aos temperos europeus somaram-se os locais, como o **ají**. Depois vem o preparo da sopa.\n\nA pergunta: como a crônica revela a diversidade cultural da culinária boliviana?",
        "A fala de Rosalba é o centro do texto: a cozinha boliviana nasceu da **mistura** de receitas europeias com **produtos da terra**. Cada troca citada (amendoim no lugar de avelã, cuí no lugar de lebre, ají junto dos temperos europeus) mostra os **ingredientes regionais sendo valorizados** na adaptação das receitas. A própria Rosalba diz que essa mistura dá a cada lugar \"uma essência própria\". Resposta **D**.",
        {"A": "A sopa \"aquece os corações\", mas o texto não liga o prato à memória afetiva da população como forma de mostrar diversidade.",
         "B": "As etapas do preparo aparecem no fim, mas descrever o modo de fazer não revela diversidade cultural.",
         "C": "A crônica menciona o \"segundo\" prato, mas a ordem dos pratos não é o que mostra a mistura de culturas.",
         "E": "O texto diz o contrário: a sopa muda com as estações, mas é \"infaltable\" (não pode faltar) em nenhuma mesa."},
        "Quando a pergunta fala em **diversidade cultural**, procure no texto as passagens de **mistura e troca**: o que veio de fora e o que é local.",
        [rec("culinaria_bolivia", "correta"), rec("mem4e", "analise", "Memorize Vestibular")],
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Culinária boliviana: adaptação de receitas europeias com ingredientes locais"),
         cl(ESP, "Estudo do texto literário", "representação literária: natureza, função, organização e estrutura do texto literário", "Crônica gastronômica")],
        "**Objetivo:** identificar, numa crônica, os elementos que expressam diversidade cultural.\n\n**O que facilita:** a fala de Rosalba explica a ideia de mistura de forma direta.\n\n**O que dificulta:** o texto é longo e tem vocabulário específico (*maní*, *cuises*, *ají en vaina*). Todas as alternativas mencionam algo que existe no texto; só D responde ao que o comando pede.\n\n**Dados do INEP:** habilidade H8; dificuldade alta (cerca de 629 pontos, faixa \"Difícil\").",
        "Proponha uma pesquisa sobre um prato típico da região dos alunos: quais ingredientes são indígenas, quais são africanos, quais são europeus? Compare com a sopa de maní e discuta a culinária como patrimônio cultural.",
        "A culinária andina ganhou espaço em restaurantes do mundo todo, e ingredientes como a quinoa viraram produtos de exportação. Isso levanta debates sobre preço, acesso e valorização dos produtores locais.",
        recp("culinaria_bolivia"),
        ft(MEM.format(n="4-espanhol"))),
    "5-espanhol": mc(
        "Cartaz sobre o **Dia Internacional do Trabalho Doméstico** (22 de julho). Ele informa que 76,4% das tarefas domésticas são feitas por mulheres; que esse trabalho **não é remunerado, mas tem valor econômico**; e que, no México, esse valor chegou a 23,5% do PIB em 2018. A frase final diz que é preciso **reconhecer e valorizar** o trabalho das mulheres nos lares.\n\nA pergunta: qual é o propósito do cartaz?",
        "Os dados (76,4%, 23,5% do PIB) preparam o leitor para a mensagem final: \"Es necesario reconocer y valorar el trabajo que realizan las mujeres en los hogares\". O cartaz quer **estimular a valorização das mulheres** que fazem esse trabalho, mostrando que ele é essencial para a sociedade e para a economia. Resposta **B**.",
        {"A": "A data aparece, mas como gancho. O cartaz não é um convite para homenagens; ele pede reconhecimento.",
         "C": "Os dados estatísticos estão lá, mas servem de argumento. Apresentá-los não é o propósito final.",
         "D": "O cartaz informa a porcentagem feita por mulheres, mas não compara a atuação de mulheres e homens.",
         "E": "O valor econômico é citado para mostrar a importância do trabalho, não para analisar a economia."},
        "Em cartazes, a **frase de efeito** (geralmente no fim ou em destaque) costuma revelar o propósito. Os números vêm antes para convencer.",
        [rec("trabalho_cuidado", "correta"), rec("dupla_jornada", "D"), rec("mem5e", "analise", "Memorize Vestibular")],
        [cl(ESP, ARG, "função sociocomunicativa do gênero", "Cartaz de conscientização: valorização do trabalho doméstico feminino"),
         cl(ESP, ARG, "relação entre usos e propósitos comunicativos", "Dados como argumento num texto verbo-visual")],
        "**Objetivo:** reconhecer o propósito comunicativo de um cartaz que articula dados e apelo.\n\n**O que facilita:** a frase final explicita o propósito.\n\n**O que dificulta:** C e E descrevem partes reais do cartaz (dados, economia); é preciso separar o meio do fim.\n\n**Dados do INEP:** habilidade H7; fácil (cerca de 507 pontos).",
        "Peça que os alunos registrem, durante uma semana, quem faz cada tarefa doméstica em casa e quanto tempo leva. Em sala, somem os resultados e discutam: se esse trabalho fosse pago, quanto valeria?",
        "No Brasil, pesquisas do IBGE mostram que as mulheres dedicam, em média, bem mais horas por semana aos afazeres domésticos e ao cuidado de pessoas do que os homens. O tema foi cobrado na redação do ENEM 2023 (\"Desafios para o enfrentamento da invisibilidade do trabalho de cuidado realizado pela mulher no Brasil\").",
        recp("trabalho_cuidado", "dupla_jornada"),
        ft(MEM.format(n="5-espanhol"))),
    "6": mc(
        "O texto conta a história das brasileiras nos Jogos Olímpicos: o Brasil estreou em 1920 **só com homens**; a primeira mulher, Maria Lenk, competiu em 1932; até 1976, eram menos de dez atletas mulheres; foram precisos **64 anos** até a primeira medalha feminina, em 1996. Depois o quadro muda: 145 mulheres em Tóquio (45% da delegação) e mais ouros femininos que masculinos em 2012 e 2016.\n\nA pergunta: o que essa trajetória revela?",
        "A sequência de dados mostra uma **diferença de oportunidades** entre homens e mulheres no esporte olímpico: elas entraram mais tarde, foram poucas por décadas e demoraram muito para chegar ao pódio. O crescimento recente não apaga esse histórico; ao contrário, mostra que, com espaço, elas alcançaram e até superaram os homens. A trajetória revela a **desigualdade de gênero no esporte olímpico**. Resposta **C**.",
        {"A": "O texto não fala de falta de interesse das mulheres. A pouca presença indica **falta de oportunidade**, e não de vontade.",
         "B": "Gestão das federações não é mencionada.",
         "D": "As mulheres competem desde 1932; o início não é recente. O que demorou foi o aumento da participação.",
         "E": "Não há nada sobre normas esportivas ou adequação das equipes."},
        "Quando um texto compara a presença de grupos ao longo do tempo, pergunte: a diferença se explica por **escolha** individual ou por **oportunidades** desiguais?",
        [rec("maria_lenk", "enunciado"), rec("mem6", "analise", "Memorize Vestibular"), rec("hp6", "A", "Hplus Medicina")],
        [cl(EF, "Estudo das práticas corporais", "o esporte", "Participação feminina nos Jogos Olímpicos e desigualdade de gênero"),
         cl(EF, "Estudo das práticas corporais", "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Barreiras históricas à presença das mulheres no esporte")],
        "**Objetivo:** interpretar dados históricos sobre a participação feminina no esporte e reconhecer a desigualdade de gênero.\n\n**O que facilita:** os números são eloquentes (zero mulheres em 1920, 64 anos até a primeira medalha).\n\n**O que dificulta:** a alternativa A reproduz um senso comum (\"mulher não se interessa por esporte\"), que o estudante precisa reconhecer como preconceito e não como conclusão do texto.\n\n**Dados do INEP:** habilidade H9 (reconhecer as manifestações corporais de movimento como originárias de necessidades cotidianas de um grupo social); dificuldade mediana (cerca de 573 pontos).",
        "Monte com a turma uma linha do tempo com os dados do texto e acrescente fatos sobre a proibição do futebol feminino no Brasil (que vigorou entre 1941 e 1979). Discuta como leis e costumes limitaram a prática esportiva das mulheres.",
        "Os Jogos de Paris 2024 foram anunciados pelo COI como os primeiros com número igual de vagas para homens e mulheres. Na delegação brasileira, as mulheres foram maioria, e os três ouros do país vieram de atletas mulheres.",
        recp("maria_lenk"),
        ft(HP.format(n=6), MEM.format(n=6))),
    "7": mc(
        "A imagem é o **sumário** de uma adaptação em quadrinhos de *Os Lusíadas*, de Camões. Em vez de uma lista comum, ele é desenhado como um **mapa antigo**, com mar, navio, rosa dos ventos e um marinheiro apontando. Cada \"ilha\" ou faixa de terra tem o nome de uma parte do livro e o **número da página**: Introdução...5, Inês de Castro...9, Velho do Restelo...15, Gigante Adamastor...21, Ilha dos Amores...35, Epílogo...45, Posfácio e biografia...47.\n\nA pergunta: por que esse texto é um sumário?",
        "O desenho é criativo, mas o que faz dele um sumário é a **função**: indicar as **partes do livro** e **em que página cada uma começa**. Todas as regiões do mapa trazem um título e um número de página. Resposta **A**.",
        {"B": "As imagens (mar, navio, marinheiro) dialogam com a viagem marítima do poema, mas isso é um **recurso estético**. Um sumário sem desenho continuaria sendo sumário.",
         "C": "As partes estão destacadas por cores, mas destaque gráfico não é o que define o gênero.",
         "D": "Os títulos são nomes de episódios (Inês de Castro, Adamastor), não resumos dos acontecimentos.",
         "E": "Posfácio e biografia aparecem no fim, mas a posição deles não é o que caracteriza um sumário."},
        "Para dizer \"por que este texto é do gênero X\", pense no que **não pode faltar** no gênero. Sumário sem página não funciona; sumário sem desenho funciona.",
        [rec("lusiadas", "enunciado"), rec("mem7", "analise", "Memorize Vestibular"), rec("hp7", "B", "Hplus Medicina")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Sumário: listagem das partes com paginação"),
         cl(LP, "Funções da linguagem e comunicação (complemento)", "Linguagem verbal e não verbal", "Sumário ilustrado como mapa náutico")],
        "**Objetivo:** reconhecer a característica essencial de um gênero (sumário) mesmo quando apresentado de forma não convencional.\n\n**O que facilita:** os números de página estão visíveis em todas as partes.\n\n**O que dificulta:** o visual chama tanta atenção que as alternativas B e C, que falam do desenho, parecem corretas. Elas são verdadeiras sobre a imagem, mas não explicam por que ela é um sumário.\n\n**Dados do INEP:** habilidade H1 (identificar as diferentes linguagens e seus recursos expressivos como elementos de caracterização dos sistemas de comunicação); fácil (cerca de 554 pontos).",
        "Peça que os alunos refaçam o sumário do livro didático de outra disciplina em forma de mapa, cidade ou playlist, sem perder a função (partes + páginas). Depois discuta o que é essencial e o que é estilo em cada gênero.",
        "Adaptações de clássicos para quadrinhos são cada vez mais comuns em listas de leituras escolares. Elas ajudam a entrar na obra, mas vale comparar com trechos do original para perceber o que se perde e o que se ganha.",
        recp("lusiadas"),
        ft(HP.format(n=7), MEM.format(n=7))),
    "8": mc(
        "Dois textos sobre Amélia:\n- **Texto I**, o samba de 1942: um homem reclama das exigências da companheira atual e sente saudade de Amélia, que \"não tinha a menor vaidade\" e era \"mulher de verdade\".\n- **Texto II**, a canção de Pitty (2009): Amélia foi \"educada pra cuidar e servir\", mas um dia **\"vira a mesa\"**, assume o jogo, cuida de si, tem mestrado (e ganha menos que o namorado) e, depois do lar, do trabalho e dos filhos, ainda sai à noite.\n\nA pergunta: o que **só o texto II** apresenta?",
        "No texto I, Amélia é o ideal da mulher **dentro de casa**, sem vaidade e sem exigências. No texto II, a mesma Amélia começa nesse papel, mas **rompe com ele**: estuda, trabalha, cuida de si, sai para se divertir. Só o texto II mostra a mulher **ultrapassando os limites do contexto doméstico**. Resposta **C**.",
        {"A": "O enunciador que participa dos fatos está no **texto I**: é o próprio homem que fala (\"eu sou um pobre rapaz\"). O texto II é narrado em terceira pessoa.",
         "B": "Os dois textos mostram dificuldades cotidianas: a queixa do homem no I, a sobrecarga e o salário menor no II.",
         "D": "A mulher que cuida da família aparece nos dois: é o ideal elogiado no I e o ponto de partida do II.",
         "E": "Os dois são letras de canção, com recursos poéticos."},
        "Em comparação de textos com \"somente\", teste cada alternativa nos **dois** textos. Se a característica aparece nos dois, ou só no outro, ela cai.",
        [rec("amelia", "enunciado"), rec("chiaroscuro", "correta"), rec("mem8", "analise", "Memorize Vestibular"), rec("hp8", "A", "Hplus Medicina")],
        [cl(LP, "Funções da linguagem e comunicação (complemento)", "Intertextualidade", "Paródia/resposta: \"Desconstruindo Amélia\" retoma o samba de 1942"),
         cl(LP, "Estudo do texto literário", "relações entre literatura, outras artes e outros saberes", "Representação da mulher em letras de canção de épocas diferentes")],
        "**Objetivo:** comparar dois textos em relação intertextual e identificar o que é exclusivo de um deles.\n\n**O que facilita:** o verso \"Vira a mesa\" e a lista lar/trabalho/filhos/night marcam bem a ruptura.\n\n**O que dificulta:** a alternativa A inverte os textos: quem não percebe que o texto I é falado em primeira pessoa por um personagem pode achar que só o texto II tem alguém envolvido.\n\n**Dados do INEP:** habilidade H22 (relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos); dificuldade mediana (cerca de 565 pontos).",
        "Toque as duas canções em sala. Peça que os alunos montem uma tabela \"Amélia em 1942 × Amélia em 2009\" (o que faz, o que deseja, quem fala por ela). Discuta por que \"ser uma Amélia\" virou expressão popular e o que ela revela.",
        "A diferença salarial entre homens e mulheres com a mesma formação, citada na canção, ainda existe no Brasil. A Lei da Igualdade Salarial, de 2023, obriga empresas com 100 ou mais empregados a publicar relatórios de transparência salarial.",
        recp("amelia", "chiaroscuro"),
        ft(HP.format(n=8), MEM.format(n=8))),
    "9": mc(
        "A foto mostra uma grande escultura vermelha de Tomie Ohtake: uma faixa de aço que se curva no ar, como uma fita ou uma onda, instalada **ao ar livre**, num parque na **orla de Santos**. Foi feita em 2008 em homenagem aos 100 anos da imigração japonesa e tem 15 × 20 m.\n\nA pergunta: o que caracteriza essa obra?",
        "A escultura está num **parque público**, na beira da praia. Qualquer pessoa que passa pode vê-la, sem pagar ingresso ou entrar num museu. Ela passa a fazer parte da paisagem da cidade. Arte assim, no espaço urbano, **amplia o acesso** do público às obras. Resposta **E**.",
        {"A": "A obra não está num museu nem recupera um espaço museológico; o ponto é justamente estar **fora** dele.",
         "B": "A escultura se integra à orla, sem se sobrepor ou esconder os prédios da cidade, que aparecem ao fundo.",
         "C": "A forma é **abstrata**: lembra uma onda ou fita, mas não representa animais ou plantas marinhas de modo figurativo.",
         "D": "Tomie Ohtake é associada ao abstracionismo **informal**, de formas orgânicas e curvas. O concretismo usa formas geométricas rígidas, e a obra não retrata uma paisagem."},
        "Em questões de arte pública, observe **onde** a obra está. Uma escultura no parque ou na praça muda a relação entre arte e público.",
        [rec("tomie", "correta"), rec("mem9", "analise", "Memorize Vestibular"), rec("hp9", "D", "Hplus Medicina")],
        [cl(ART, "Produção e recepção de textos artísticos", "Artes Visuais", "Escultura pública monumental e democratização do acesso à arte"),
         cl(ART, "Produção e recepção de textos artísticos", "Conteúdos estruturantes das linguagens artísticas", "Abstração orgânica × figuração e concretismo")],
        "**Objetivo:** reconhecer o papel da arte pública na relação entre obra, cidade e público.\n\n**O que facilita:** a foto mostra a obra ao ar livre, com pessoas e prédios ao redor.\n\n**O que dificulta:** a alternativa D usa um termo da história da arte brasileira (concretismo) que pode parecer adequado a uma escultura moderna; é preciso saber que a obra de Tomie é abstrata, mas não concretista.\n\n**Dados do INEP:** habilidade H12 (reconhecer diferentes funções da arte, do trabalho da produção dos artistas em seus meios culturais); dificuldade mediana (cerca de 574 pontos).",
        "Faça um levantamento de obras de arte em espaços públicos da cidade (esculturas, murais, grafites). Os alunos fotografam, pesquisam autoria e discutem: quem vê essas obras? Como seria se estivessem num museu?",
        "Tomie Ohtake (1913-2015) chegou ao Brasil vinda do Japão e tem várias obras públicas em São Paulo, como o Monumento à Imigração Japonesa na Avenida 23 de Maio. Em 2025, o Brasil e o Japão celebraram 130 anos de relações diplomáticas.",
        recp("tomie"),
        ft(HP.format(n=9), MEM.format(n=9))),
    "10": mc(
        "Texto de revista sobre as indicações ao Oscar 2024. Margot Robbie (atriz e produtora de *Barbie*) e Greta Gerwig (diretora) **não foram indicadas**, o que revoltou os fãs. A única mulher indicada a melhor direção concorreu com **quatro homens**. Já Ryan Gosling, o Ken, foi indicado a melhor ator. O texto aponta a \"grande ironia\": no filme, Ken prefere o mundo real porque lá **os homens são mais valorizados**.\n\nA pergunta: ao falar das indicações, o que o texto busca?",
        "O texto reúne fatos que apontam numa mesma direção: as mulheres responsáveis pelo filme ficaram de fora; só uma mulher na direção contra quatro homens; e o ator homem foi indicado. A \"ironia\" final amarra tudo: a premiação repetiu o que o próprio filme criticava, a valorização maior dos homens. O texto quer **ressaltar o sexismo no cinema**. Resposta **D**.",
        {"A": "O texto não critica as **categorias** do Oscar, e sim quem foi (e quem não foi) indicado nelas.",
         "B": "A indústria do entretenimento em geral não é questionada; o foco é o tratamento desigual entre homens e mulheres.",
         "C": "Não há comparação de bilheteria; *Anatomia de uma queda* é citado por causa da diretora.",
         "E": "A revolta dos fãs aparece numa frase, como gancho. Descrever essas reações não é o objetivo do texto."},
        "Palavras como **\"ironia\"** costumam marcar o ponto de vista do autor. Pergunte: qual contradição ele quer que o leitor perceba?",
        [rec("barbie", "enunciado"), rec("mem10", "analise", "Memorize Vestibular"), rec("hp10", "E", "Hplus Medicina")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Seleção de fatos e ironia para denunciar o sexismo no cinema"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Propósito de texto jornalístico sobre premiação")],
        "**Objetivo:** identificar o propósito de um texto jornalístico a partir da seleção de fatos e da ironia final.\n\n**O que facilita:** a última frase explicita a contradição entre o filme e a premiação.\n\n**O que dificulta:** a alternativa E se apoia na primeira frase (a revolta dos fãs), o que atrai quem lê só o começo.\n\n**Dados do INEP:** habilidade H23 (inferir em um texto quais são os objetivos de seu produtor e quem é seu público-alvo); fácil (cerca de 508 pontos).",
        "Peça que os alunos pesquisem quantas mulheres já ganharam o Oscar de melhor direção e montem um gráfico por década. Depois, discutam se o texto teria o mesmo efeito sem a frase da \"ironia\".",
        "*Barbie* foi a maior bilheteria mundial de 2023. Em 2024, o filme ganhou o Oscar de melhor canção original, mas a ausência de Robbie e Gerwig nas principais categorias seguiu como exemplo nos debates sobre a presença de mulheres em premiações.",
        recp("barbie"),
        ft(HP.format(n=10), MEM.format(n=10))),
}

salvar(PROVA, F)

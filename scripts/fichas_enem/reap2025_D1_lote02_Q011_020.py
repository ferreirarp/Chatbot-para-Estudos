#!/usr/bin/env python3
"""ENEM 2025, reaplicação (2ª aplicação/PPL), 1º dia (caderno 1, azul): fichas das questões 11 a 20
(a 15 já estava comentada e não é regravada)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D1_CD1"
LP, ART = "Língua Portuguesa", "Artes"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
LIT = "Estudo do texto literário"
HP = "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-{n}/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-ppl/dia-1-questao-{n}"

for n in (11, 12, 13, 14, 16, 17, 18, 19, 20):
    novo(f"hp{n}", f"Resolução comentada da questão {n} (2ª aplicação)", HP.format(n=n), "comentario")
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2025 PPL)", MEM.format(n=n), "comentario")
novo("atencao", "Economia da atenção", "https://pt.wikipedia.org/wiki/Economia_da_aten%C3%A7%C3%A3o", "wikipedia")
novo("distracao", "Distração (cognição)", "https://pt.wikipedia.org/wiki/Distra%C3%A7%C3%A3o_(cogni%C3%A7%C3%A3o)", "wikipedia")
novo("pretinho", "Pretinho da Serrinha (produtor do álbum Xande canta Caetano)", "https://pt.wikipedia.org/wiki/Pretinho_da_Serrinha", "wikipedia")
novo("mimeografo", "Geração mimeógrafo (poesia marginal)", "https://pt.wikipedia.org/wiki/Gera%C3%A7%C3%A3o_mime%C3%B3grafo", "wikipedia")
novo("emojipedia", "Emojipédia (referência sobre o significado dos emojis)", "https://pt.wikipedia.org/wiki/Emojip%C3%A9dia", "wikipedia")
novo("realismo_br", "Realismo no Brasil", "https://pt.wikipedia.org/wiki/Realismo_no_Brasil", "wikipedia")
novo("obra_machado", "Obra de Machado de Assis", "https://pt.wikipedia.org/wiki/Obras_de_Machado_de_Assis", "wikipedia")
novo("linguas_ind", "Línguas indígenas do Brasil", "https://pt.wikipedia.org/wiki/L%C3%ADnguas_ind%C3%ADgenas_do_Brasil", "wikipedia")
novo("falero", "José Falero: entre o céu e o valão (Goethe-Institut)", "https://www.goethe.de/prj/hum/pt/dos/tra/22353404.html", "artigo")
novo("infancia", "Infância (livro de Graciliano Ramos)", "https://pt.wikipedia.org/wiki/Inf%C3%A2ncia_(livro)", "wikipedia")
novo("azul_branca", "Cerâmica azul e branca (exportação de porcelana chinesa para a Europa)", "https://pt.wikipedia.org/wiki/Cer%C3%A2mica_azul_e_branca", "wikipedia")
novo("pavoes", "Serviço dos Pavões (porcelana chinesa feita por encomenda para a Europa)", "https://pt.wikipedia.org/wiki/Servi%C3%A7o_dos_Pav%C3%B5es", "wikipedia")


def ft(n):
    return (HP.format(n=n), MEM.format(n=n))


F = {
    "11": mc(
        "O autor faz uma linha do tempo da comunicação: fofoca e missa, depois rádio, TV, internet e uma lista enorme de tecnologias novas. Em seguida, fala de si: estamos **grudados em telas**, a atenção é invadida por todos os sentidos e, quando ele tenta ler um artigo, aparecem janelas que atrapalham a concentração. A frase final resume: não é alguém querendo mostrar coisas úteis, é **\"a batalha econômica pelo meu tempo\"**.\n\nA pergunta: o texto critica o controle das novas tecnologias sobre o quê?",
        "A crítica está no fim do texto: as empresas disputam o **tempo** e a **atenção** das pessoas. O autor quer ler, mas não consegue decidir como usar o próprio tempo, porque as telas o puxam para outro lado. O controle é sobre a **gestão pessoal do tempo na era digital**. Resposta **C**.",
        {"A": "A leitura on-line aparece como **exemplo** do problema (ele tenta ler um artigo), não como o alvo da crítica.",
         "B": "As inovações são listadas, mas o texto não critica a existência delas; critica o uso que disputa a atenção.",
         "D": "A variedade de plataformas não é o problema apontado.",
         "E": "O texto não discute o modo de navegar em sites ou aplicativos."},
        "Em textos de opinião, a **última frase** muitas vezes resume a tese. Aqui: \"a batalha econômica pelo meu tempo\".",
        [rec("atencao", "correta"), rec("distracao", "A"), rec("mem11", "analise", "Memorize Vestibular"), rec("hp11", "B", "Hplus Medicina")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica à disputa econômica pela atenção e pelo tempo do usuário"),
         cl(LP, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Telas, notificações e concentração")],
        "**Objetivo:** identificar o alvo da crítica num texto de opinião sobre tecnologia.\n\n**O que facilita:** a frase final é explícita.\n\n**O que dificulta:** a lista longa de tecnologias pode levar o estudante a marcar B; o exemplo do artigo pode levar a A.\n\n**Dados do INEP:** habilidade H28 (reconhecer a função e o impacto social das diferentes tecnologias da comunicação e informação); fácil (cerca de 536 pontos).",
        "Peça que os alunos vejam no celular o relatório de tempo de tela da última semana e anotem quantas notificações receberam. Em sala, discutam o conceito de economia da atenção: quem ganha com o tempo que passamos nos aplicativos?",
        "Em 2025, o Brasil passou a restringir o uso de celulares nas escolas por lei federal, com o argumento de proteger a concentração e a saúde mental dos estudantes. O debate sobre o desenho viciante das redes sociais também chegou a tribunais e parlamentos de vários países.",
        recp("atencao", "distracao"),
        ft(11)),
    "12": mc(
        "O sambista Xande de Pilares escreve uma **carta aberta** aos fãs de Caetano Veloso. Diz que também é fã, que hoje pode chamar o ídolo de amigo e que gravou um álbum, *Xande canta Caetano*, com as músicas dele em ritmo de samba. Por fim, anuncia que o álbum **vira turnê** e **convida** os fãs a assistir: \"Vejo vocês Brasil afora\".\n\nA pergunta: além de carta aberta, o texto cumpre que finalidade?",
        "A carta tem tom pessoal e afetivo, mas o objetivo prático aparece no terceiro parágrafo: **divulgar o álbum e a turnê** e **convidar** o público a comprar ingresso e ir aos shows. Isso é uma finalidade **promocional**: o texto faz propaganda de um produto cultural. Resposta **D**.",
        {"A": "Não há crítica a nada nem a ninguém; o tom é de homenagem e carinho.",
         "B": "O texto não é literário (poema, conto); é uma mensagem pública de um artista.",
         "C": "Finalidade jornalística seria informar com distanciamento, como numa notícia. Aqui quem fala é o próprio interessado, e ele quer atrair público.",
         "E": "O autor não reivindica direitos nem faz exigências."},
        "Para descobrir a finalidade de um texto, pergunte: **o que o autor quer que o leitor faça** depois de ler? Aqui: ir ao show.",
        [rec("pretinho", "enunciado"), rec("mem12", "analise", "Memorize Vestibular"), rec("hp12", "C", "Hplus Medicina")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Carta aberta com finalidade promocional (divulgação de turnê)"),
         cl(LP, "Estudo dos gêneros digitais", "a caracterização dos interlocutores na comunicação tecnológica", "Artista se dirige aos fãs em rede social")],
        "**Objetivo:** perceber que um gênero (carta aberta) pode ser usado para outra finalidade (publicidade).\n\n**O que facilita:** o convite explícito para a turnê.\n\n**O que dificulta:** a carta aberta costuma ser associada a protestos e reivindicações, o que pode levar a E ou A.\n\n**Dados do INEP:** habilidade H4 (reconhecer posições críticas aos usos sociais que são feitos das linguagens e dos sistemas de comunicação e informação); fácil (cerca de 518 pontos).",
        "Traga duas cartas abertas com finalidades diferentes (uma de protesto, uma de divulgação) e peça que os alunos comparem. Depois, que escrevam uma carta aberta divulgando um evento da escola, mantendo o tom pessoal.",
        "O álbum *Xande canta Caetano*, de 2023, foi produzido por Pretinho da Serrinha e ganhou o prêmio de Álbum do Ano no Prêmio Multishow daquele ano. Artistas usam cada vez mais as redes sociais para falar diretamente com o público, sem intermediários.",
        recp("pretinho"),
        ft(12)),
    "13": mc(
        "Poema curto de Paulo Leminski, ligado à **poesia marginal** dos anos 1970. Ele é uma sequência de imagens soltas da cidade à noite: sirenes, bares em chamas, carros batendo, \"coisa escrita em sangue\" em paredes de danceterias e hospitais, poemas incompletos e \"o vermelho sempre verde dos sinais\". Os versos têm tamanhos diferentes e quase não rimam.\n\nA pergunta: em que se apoia a poética marginal nesse texto?",
        "O poema junta **flashes do cotidiano urbano** sem conectivos nem narrativa: uma cena atrás da outra, como quem olha a cidade de passagem. Os versos são **livres** (sem medida fixa) e **sem rimas regulares**. Essa forma fragmentada ajuda a criar a sensação de **caos da vida na cidade**. Resposta **A**.",
        {"B": "A liberdade temática não faz o poema perder sentido. E as cenas (sirenes, carros, danceterias) são justamente da vida moderna.",
         "C": "\"Os poemas incompletos\" é mais uma imagem da cena, não uma reclamação sobre rimas nem um ataque a poetas tradicionais.",
         "D": "O sinal de trânsito é uma imagem entre várias. Reduzir o poema a uma crítica ao trânsito é ler só um verso.",
         "E": "O poema não denuncia acidentes nem faz relação de causa entre trânsito e hospitais lotados; ele justapõe imagens."},
        "Em poesia, a alternativa certa costuma considerar o poema **inteiro** (forma + tema). Desconfie das que se apoiam em um único verso.",
        [rec("mimeografo", "correta"), rec("mem13", "analise", "Memorize Vestibular"), rec("hp13", "D", "Hplus Medicina")],
        [cl(LP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Poesia marginal: versos livres, fragmentação e cotidiano urbano"),
         cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Leminski e a geração mimeógrafo (anos 1970)")],
        "**Objetivo:** relacionar procedimentos formais (verso livre, fragmentação) à proposta da poesia marginal.\n\n**O que facilita:** A é a única alternativa que trata da forma e do tema juntos.\n\n**O que dificulta:** D e E tomam um tema parcial (trânsito) como o todo; C usa um verso fora de contexto.\n\n**Dados do INEP:** habilidade H15 (estabelecer relações entre o texto literário e o momento de sua produção); dificuldade mediana (cerca de 571 pontos).",
        "Peça que cada aluno escreva, em versos livres, cinco imagens do caminho de casa até a escola, sem verbos de ligação nem rimas. Compare com o poema de Leminski e discuta o efeito da fragmentação.",
        "A poesia curta e de impacto, herdeira da poesia marginal, circula hoje em redes sociais e em muros das cidades, em lambes e grafites. Leminski segue entre os poetas brasileiros mais compartilhados na internet.",
        recp("mimeografo"),
        ft(13)),
    "14": mc(
        "O texto explica emojis que a **geração Z** usa com sentido diferente do original:\n- **caveira**: era símbolo de morte; agora significa \"morri de rir\" (às vezes com a lápide junto);\n- **palhaço**: indica situação boba ou vergonhosa;\n- **polegar para cima**: era aprovação; agora pode soar como indiferença ou sarcasmo;\n- **mãos juntas**: era \"toca aqui\" ou oração; agora também é gratidão ou pedido.\n\nA pergunta: para que a geração Z tem usado os emojis?",
        "Em todos os exemplos, o desenho continua o mesmo, mas **o sentido muda**: a caveira passa de morte a riso; o joinha passa de aprovação a ironia. A geração Z está **dando novos sentidos** aos símbolos usados nas mensagens. Resposta **D**.",
        {"A": "O texto mostra o contrário: os novos sentidos podem **confundir** quem é de outra geração (um joinha pode parecer simpático para uns e sarcástico para outros).",
         "B": "Não há padrão universal: os sentidos dependem do grupo que usa.",
         "C": "O texto não fala de críticas aos usuários mais antigos.",
         "E": "Emojis já são informais. O que o texto destaca não é a informalidade, mas a **mudança de significado**."},
        "Quando o texto repete a estrutura \"antes era X, agora é Y\", a ideia central é **mudança de sentido**.",
        [rec("emojipedia", "correta"), rec("mem14", "analise", "Memorize Vestibular"), rec("hp14", "A", "Hplus Medicina")],
        [cl(LP, "Estudo dos gêneros digitais", "os recursos linguísticos e os gêneros digitais", "Ressignificação de emojis pela geração Z"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Mudança de sentido de um signo conforme o grupo de usuários")],
        "**Objetivo:** reconhecer a ressignificação de signos na comunicação digital.\n\n**O que facilita:** o padrão \"originalmente... agora\" se repete em todos os exemplos.\n\n**O que dificulta:** E parece razoável porque emojis são informais; é preciso escolher o que o texto **destaca**.\n\n**Dados do INEP:** habilidade H29 (identificar os elementos que concorrem para a progressão temática e para a organização e estruturação de textos de diferentes gêneros e tipos); dificuldade mediana (cerca de 613 pontos), mais alta do que a leitura simples sugere.",
        "Faça uma enquete rápida: o que significa o joinha para os alunos, para os pais e para os avós? Compare as respostas e ligue com a ideia de que a língua (inclusive a visual) muda com o uso.",
        "Mal-entendidos com emojis em mensagens de trabalho viraram tema de matérias e até de discussões judiciais em alguns países, em que se discutiu se um joinha valia como concordância.",
        recp("emojipedia"),
        ft(14)),
    "16": mc(
        "Trecho do conto \"O diplomático\", de Machado de Assis. Rangel é um escrevente de 41 anos, solteiro porque **sonhava com uma noiva acima da sua classe**. Frequenta bailes de um advogado rico em **posição subalterna**, olhando o salão pelos corredores; vai ao paço imperial ver ministros e damas. Volta de lá decidido a conquistar tudo, mas \"não era homem de saltar muros\": na **imaginação** vira ministro e até imperador; na realidade, é pacato e discreto.\n\nA pergunta: como o trecho manifesta o ideário realista?",
        "O Realismo observa o comportamento das pessoas dentro da sociedade, muitas vezes com ironia. Rangel representa um tipo social: o funcionário de classe média baixa que **deseja subir**, imita os ricos, sonha com grandezas e **nunca age**. O narrador expõe essa ambição frustrada com humor. Resposta **D**.",
        {"A": "Rangel não é ingênuo; ele é ambicioso e calculista nos sonhos, mas tímido na prática.",
         "B": "Os lugares (baile, igreja, paço) são citados rapidamente; o foco é o **interior** do personagem, não a descrição detalhada de cenários.",
         "C": "O narrador não é só observador: ele comenta, julga e entra nos pensamentos de Rangel (\"O pior é que...\"). E o tipo de narrador não é o que caracteriza o Realismo aqui.",
         "E": "O desejo de casar é por **ascensão social**, não por idealização romântica. O Realismo critica justamente o idealismo amoroso."},
        "Realismo no ENEM: procure **análise de comportamento**, crítica social e ironia. Idealização é marca do Romantismo.",
        [rec("realismo_br", "correta"), rec("obra_machado", "C"), rec("mem16", "analise", "Memorize Vestibular"), rec("hp16", "B", "Hplus Medicina")],
        [cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Realismo: ambição de ascensão social e frustração de um escrevente"),
         cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Machado de Assis e a ironia realista")],
        "**Objetivo:** reconhecer marcas do Realismo (análise psicológica e social, ironia) num conto de Machado.\n\n**O que facilita:** a oposição imaginação × realidade é bem marcada no fim do trecho.\n\n**O que dificulta:** C descreve um traço de narração que parece técnico e correto; B lembra uma característica atribuída ao Realismo em manuais. O texto é longo e tem vocabulário do século XIX (*celibato*, *talhes*, *espáduas*).\n\n**Dados do INEP:** habilidade H15; difícil (cerca de 660 pontos).",
        "Peça que os alunos comparem Rangel com um personagem romântico que também sonha com casamento. O que muda na forma como o narrador trata o sonho? Destaque frases irônicas do trecho.",
        "Personagens que vivem uma vida imaginária nas redes, bem diferente da real, são tema frequente de séries e crônicas atuais. A comparação com Rangel ajuda a mostrar que Machado continua atual.",
        recp("realismo_br", "obra_machado"),
        ft(16)),
    "17": mc(
        "Reportagem sobre as línguas indígenas no Brasil. O primeiro parágrafo diz que você provavelmente conhece só palavras soltas delas, que há iniciativas para valorizá-las e que o **Museu da Língua Portuguesa e o Museu de Arqueologia e Etnologia da USP inauguraram um centro de documentação** para pesquisa, preservação e difusão desses saberes. O segundo parágrafo traz números: hoje entre 154 e 274 línguas, conforme o critério; na chegada dos portugueses, de 1.000 a 1.500; metade das atuais tem menos de 500 falantes.\n\nA pergunta: que estratégia o texto usa para destacar a importância dessas línguas como patrimônio?",
        "O fato que motiva a reportagem é a **inauguração do centro de documentação**: um espaço dedicado à **memória e ao estudo** das línguas indígenas. Os números do segundo parágrafo mostram por que esse espaço importa (muitas línguas sumiram e outras estão ameaçadas), mas a notícia é a criação do centro. Resposta **D**.",
        {"A": "O texto diz que \"proliferam iniciativas\", mas não **descreve** ações de resgate. A única ação detalhada é a criação do centro.",
         "B": "Os quatro troncos linguísticos são apenas citados; não há percurso histórico deles.",
         "C": "O texto informa; não faz campanha pelo ensino dessas línguas.",
         "E": "Os números comparam quantas línguas havia e quantas há, com divergência entre fontes, mas o texto não informa uma quantidade de línguas extintas."},
        "Em reportagens, procure o **fato novo** que justifica a notícia (aqui, a inauguração). Os dados costumam vir depois, como contexto.",
        [rec("linguas_ind", "correta"), rec("mem17", "analise", "Memorize Vestibular"), rec("hp17", "A", "Hplus Medicina")],
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Reportagem: fato novo (centro de documentação) e dados como contexto"),
         cl(LP, "Estudo dos aspectos linguísticos em diferentes textos", "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)", "Línguas indígenas como patrimônio linguístico")],
        "**Objetivo:** identificar a estratégia central de uma reportagem para valorizar um tema.\n\n**O que facilita:** o centro de documentação é apresentado com clareza no primeiro parágrafo.\n\n**O que dificulta:** muito. As alternativas A e E se apoiam em partes reais do texto (\"iniciativas\", números de línguas), e a quantidade de dados no segundo parágrafo puxa a atenção. Foi a questão mais difícil deste início de prova.\n\n**Dados do INEP:** habilidade H20 (reconhecer na língua portuguesa e em suas variedades o patrimônio linguístico e cultural); dificílima (cerca de 725 pontos).",
        "Peça que os alunos listem palavras de origem tupi que usam no dia a dia (nomes de frutas, animais, lugares) e pesquisem a língua indígena mais próxima da sua região. Discuta o que se perde quando uma língua deixa de ser falada.",
        "A ONU declarou 2022-2032 a Década Internacional das Línguas Indígenas. No Brasil, alguns municípios adotam línguas indígenas como cooficiais, como São Gabriel da Cachoeira (AM), com o nheengatu, o tukano e o baniwa.",
        recp("linguas_ind"),
        ft(17)),
    "18": mc(
        "Crônica de José Falero. O barbeiro do bairro também joga búzios, assenta piso e canta samba: aprende coisas novas **por necessidade**. O narrador diz que o barbeiro está \"em construção\", assim como ele, que tenta terminar o ensino médio aos 32 anos. E amplia: por ali, todos e **tudo** estão em construção; as casas ficam erguidas até a metade, paredes esperam reboco, rebocos esperam pintura. \"Nada nunca está pronto. Ninguém nunca está pronto.\"\n\nA pergunta: que estratégia o autor usa para desenvolver o tema?",
        "A expressão \"em construção\" serve para **duas coisas ao mesmo tempo**: as **pessoas** (que estão aprendendo, mudando) e as **casas** da periferia (inacabadas). O texto passa de um lado para o outro e termina juntando os dois na mesma frase. É um **paralelo entre os sujeitos e o espaço urbano periférico**. Resposta **C**.",
        {"A": "O texto não compara interações sociais com o cotidiano; compara pessoas com casas.",
         "B": "A habilidade do barbeiro aparece, mas o autor não a exalta como virtude: diz que ele aprende \"não por boniteza, mas por precisão\". E o tema vai além do trabalhador.",
         "D": "Guimarães Rosa é citado de passagem, numa expressão. O texto não gira em torno dele.",
         "E": "As casas inacabadas não aparecem como \"problema de urbanização\" a ser denunciado, e sim como imagem que espelha as pessoas."},
        "Quando uma mesma expressão (\"em construção\") se aplica a coisas diferentes, procure o **paralelo** que o autor está montando.",
        [rec("falero", "enunciado"), rec("mem18", "analise", "Memorize Vestibular"), rec("hp18", "B", "Hplus Medicina")],
        [cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Crônica: paralelo entre pessoas e casas \"em construção\" na periferia"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Duplo sentido de \"em construção\"")],
        "**Objetivo:** reconhecer a estratégia de construção de sentido de uma crônica (paralelo, duplo sentido).\n\n**O que facilita:** as frases finais juntam pessoas e coisas de modo explícito.\n\n**O que dificulta:** B e E se apoiam em elementos reais (o barbeiro habilidoso, as casas inacabadas) mas isolados; o estudante precisa ver a relação entre eles.\n\n**Dados do INEP:** habilidade H18 (identificar os elementos que concorrem para a progressão temática e para a organização e estruturação de textos de diferentes gêneros e tipos); difícil (cerca de 626 pontos).",
        "Peça que os alunos escrevam um parágrafo começando com \"Tudo aqui está...\" (em obras, em reforma, em movimento) e apliquem a mesma imagem ao bairro e a si mesmos, imitando a estratégia de Falero. Vale também discutir a EJA e quem volta a estudar adulto.",
        "José Falero é escritor de Porto Alegre e publica livros sobre a vida na periferia pela editora Todavia. Autores periféricos ganharam espaço em feiras literárias e listas de vestibulares nos últimos anos.",
        recp("falero"),
        ft(18)),
    "19": mc(
        "Trecho de *Infância*, de Graciliano Ramos. O menino se acha \"bruto\" demais para entender palavras difíceis. A prima Emília responde falando dos **astrônomos**, que leem o céu: se eles enxergam tão longe, por que ele não leria a página à sua frente? Ele se esconde no quintal com o livro (lobos, lenhador, tempestade na floresta) e relê **devagar**: as partes claras iluminam as escuras, e as personagens \"crescem\" na sua mente. No fim, pensa que não será astrônomo; preso à terra, vai se **comover com histórias tristes** de gente perseguida e abandonada.\n\nA pergunta: o que as reflexões finais do narrador mostram?",
        "No começo, o menino acha que não consegue ler. No fim, ele já **entende** a história e prevê que vai se **emocionar** com narrativas sobre sofrimento humano. A leitura literária mudou o jeito como ele se vê e como vê os outros: deixou de ser \"bruto\" e passou a ser sensível às histórias. É uma **mudança de visão de mundo promovida pela literatura**. Resposta **D**.",
        {"A": "O medo aparece nas histórias (animais ferozes, escuridão), não como medo do menino a ser enfrentado.",
         "B": "O texto fala de aprender a ler, mas o desfecho trata do **efeito da literatura** sobre ele, não da complexidade da educação.",
         "C": "O quintal é só o lugar onde ele lê; a natureza não é o tema.",
         "E": "Os astrônomos são uma **comparação** usada por Emília para encorajá-lo; o menino até conclui que não vai estudar os astros."},
        "Em narrativas de memória, compare o personagem **no começo e no fim**. A mudança entre os dois momentos costuma ser o tema.",
        [rec("infancia", "correta"), rec("mem19", "analise", "Memorize Vestibular"), rec("hp19", "E", "Hplus Medicina")],
        [cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Memórias de infância: a descoberta da leitura literária"),
         cl(LP, LIT, "produção de textos literários, sua recepção e a constituição do patrimônio literário nacional", "Graciliano Ramos e o papel humanizador da literatura")],
        "**Objetivo:** interpretar o desfecho de um texto memorialístico e o papel da literatura na formação do leitor.\n\n**O que facilita:** a última frase fala explicitamente de \"sensibilizar-me\" com histórias.\n\n**O que dificulta:** a comparação com os astrônomos ocupa boa parte do texto e atrai para E; a palavra \"educacional\" em B parece adequada a uma história sobre aprender a ler.\n\n**Dados do INEP:** habilidade H17 (reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional); dificuldade mediana (cerca de 595 pontos).",
        "Peça que os alunos escrevam um parágrafo de memória sobre o primeiro livro (ou história, ou filme) que os marcou e o que mudou depois dele. Leia também um trecho de *Vidas secas* para mostrar como a sensibilidade de Graciliano às \"histórias tristes\" aparece na sua própria obra.",
        "*Infância* foi publicado em 1945. Pesquisas como a Retratos da Leitura no Brasil acompanham quantos brasileiros leem livros, e os resultados recentes mostram queda no número de leitores, o que mantém o tema da formação de leitores em debate.",
        recp("infancia"),
        ft(19)),
    "20": mc(
        "O texto I explica que, antes do século XIX, gravuras e cerâmicas europeias eram **levadas à China para ser copiadas em porcelana**. As peças eram feitas sob encomenda para o Ocidente e serviam para decorar casas europeias. O texto II mostra uma **gravura europeia** de roupas do século XVIII e, ao lado, uma **estatueta chinesa de porcelana** feita a partir dela: a roupa é europeia, mas o rosto da moça tem **traços orientais**.\n\nA pergunta: o que esses traços orientais no rosto indicam? (As alternativas falam de: A, nova referência estética europeia; B, demanda por adereços da burguesia; C, tendência do artista de incorporar seu repertório estético-cultural; D, admiração europeia por rostos chineses; E, dificuldade de passar detalhes da gravura para a escultura.)",
        "O artesão chinês copiou a roupa da gravura com bastante fidelidade, mas desenhou o rosto **como estava acostumado**, a partir das referências da sua própria cultura. Ou seja, mesmo copiando um modelo estrangeiro, o artista **incorporou seu repertório estético-cultural** à peça. Resposta **C**.",
        {"A": "Os europeus queriam peças chinesas para decorar, mas o modelo aqui era **europeu**. O rosto oriental não foi pedido pelo cliente; veio do artista.",
         "B": "A demanda decorativa explica a **encomenda** da peça, não os traços do rosto.",
         "D": "Não há indicação de que os europeus pedissem rostos chineses; o modelo enviado tinha rosto europeu.",
         "E": "A roupa, cheia de detalhes, foi reproduzida com cuidado. Se o problema fosse técnico, apareceria também ali; o rosto mostra escolha cultural, não falta de habilidade."},
        "Compare **modelo e cópia**: o que ficou igual e o que mudou. O que mudou costuma revelar a marca de quem fez.",
        [rec("pavoes", "enunciado"), rec("azul_branca", "A"), rec("mem20", "analise", "Memorize Vestibular"), rec("hp20", "E", "Hplus Medicina")],
        [cl(ART, "Produção e recepção de textos artísticos", "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Porcelana chinesa de exportação: cópia de modelo europeu com traços orientais"),
         cl(ART, "Produção e recepção de textos artísticos", "Artes Visuais", "Comparação entre gravura e escultura em porcelana")],
        "**Objetivo:** reconhecer, na comparação entre duas obras, a marca cultural do artista sobre o modelo copiado.\n\n**O que facilita:** a comparação visual direta entre a gravura e a estatueta.\n\n**O que dificulta:** A, B e D falam do gosto europeu pela China, que o texto I sugere; o estudante precisa perceber que o rosto oriental vem do **artesão**, não do cliente.\n\n**Dados do INEP:** habilidade H14 (reconhecer o valor da diversidade artística e das inter-relações de elementos que se apresentam nas manifestações de vários grupos sociais e étnicos); dificuldade mediana (cerca de 606 pontos).\n\n**Observação para o professor:** no banco de questões, o texto das alternativas desta questão está desalinhado (o fim de cada alternativa aparece no começo da seguinte). A ficha usa a leitura reconstruída a partir do caderno.",
        "Proponha que os alunos copiem um retrato famoso do jeito que conseguirem, sem decalcar, e depois comparem: que traços próprios (do jeito de desenhar, das pessoas que conhecem) entraram na cópia? Ligue com o conceito de hibridismo cultural.",
        "Objetos produzidos num país para o gosto de outro continuam existindo: muitos produtos \"made in China\" são desenhados para mercados específicos.",
        recp("pavoes", "azul_branca"),
        ft(20)),
}

salvar(PROVA, F)

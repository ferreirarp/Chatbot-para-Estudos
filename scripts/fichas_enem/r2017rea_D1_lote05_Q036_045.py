#!/usr/bin/env python3
"""ENEM 2017, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 36 a 45 (Linguagens).

Todas as questões deste lote têm resolução publicada do Descomplica (endereços vistos em busca, em
r2017rea_D1_comum.py). As que antes não tinham link mantêm a conferência por dois caminhos (regra 8)
registrada na análise do professor.
"""
from base import cl, mc, rec, recp, salvar
from r2017rea_D1_comum import (ARG, ART, ARTIC, DIG, EF, FUN, GENLIT, GRA, LEIT, LIT, PA, PC, POR, PROCLIT, PROVA, REG,
                               ASP, REPLIT, SOC, SOCC, TX, dc, inep)

IND = "dc17r_indice"
R8D = ("\n\n**Resolução publicada localizada** (Descomplica, nos recursos); conferência por dois caminhos (regra 8): ")
d36, v36 = dc("36", "cartaz \"Vamos tocar neste assunto\" sobre câncer de mama")
d37, v37 = dc("37", "Jaime Prades e a arte com sobras de madeira")
d39, v39 = dc("39", "Quadrinhos dos anos 10, de André Dahmer")
d43, v43 = dc("43", "Um conto abstrato, de Sérgio Sant'Anna")
d44, v44 = dc("44", "Dois parlamentos, de João Cabral de Melo Neto")
d45, v45 = dc("45", "Flávio de Carvalho e o traje New Look")
d38, v38 = dc("38", "anúncio do tapete vermelho de empresa aérea")
d40, v40 = dc("40", "Wisnik e o basquete como esporte mundial")
d41, v41 = dc("41", "carta \"Querido Sr. Clemens\"")
d42, v42 = dc("42", "\"Ser pai faz bem para a pressão!\"")

F = {
    "36": mc(
        "Cartaz de campanha sobre câncer de mama (*Veja*, 2010): a foto mostra **uma mão tocando o próprio seio**. Texto: \"**Câncer de mama. Vamos tocar neste assunto.** A prevenção começa com a conscientização. Use o laço rosa.\"\n\nA pergunta: pela análise dos recursos verbais e não verbais, o que se constata sobre o cartaz?",
        "\"Tocar no assunto\" significa falar sobre ele; a foto mostra o **toque** do autoexame das mamas. O cartaz **busca persuadir as mulheres valendo-se do duplo sentido da palavra \"tocar\"**. Resposta **B**.",
        {"A": "As palavras \"prevenção\" e \"conscientização\" aparecem, mas o recurso persuasivo central é o jogo entre \"tocar\" e a imagem.",
         "C": "O cartaz não se dirige especificamente a mulheres mais velhas.",
         "D": "Usar o laço rosa é um pedido secundário; o foco é falar do assunto e fazer o autoexame.",
         "E": "O cartaz mostra que o assunto precisa ser falado, mas o recurso que convence é o duplo sentido, não a seriedade."},
        "Compare a frase \"vamos tocar neste assunto\" com o que a mão está fazendo na foto.",
        [rec(d36, "correta", "Descomplica")],
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Duplo sentido de \"tocar\" em campanha de saúde"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Cartaz publicitário: imagem e texto")],
        "**Objetivo:** reconhecer o recurso persuasivo de uma peça publicitária.\n\n**O que facilita:** a imagem do toque é direta.\n\n**O que dificulta:** A destaca palavras que de fato estão no cartaz.\n\n" + inep("H21", "fácil", 549),
        "Peça aos alunos que criem cartazes de saúde usando uma palavra de duplo sentido ligada à imagem.",
        "A campanha Outubro Rosa acontece todos os anos no Brasil e reforça a importância do diagnóstico precoce do câncer de mama.",
        recp(d36, IND),
        (v36,)),
    "37": mc(
        "Texto da *National Geographic Brasil* sobre **Jaime Prades**, precursor do grafite em São Paulo: ele percebeu \"o desastre que é a **ecologia urbana**\" e, inspirado em Frans Krajcberg, decidiu construir uma **árvore gigante com sobras de madeira garimpadas em caçambas** (\"os intestinos da cidade\"). \"Percebi que cada pedaço de madeira carregava a memória da árvore de onde ela veio. [...] não estava só reciclando, e sim resgatando.\" Agora quer criar uma plataforma na internet para estimular outros artistas: \"uma floresta virtual planetária, na qual se colocariam essas questões de forma poética\".\n\nA pergunta: o que se considera no trabalho de Prades?",
        "O artista parte da crise ambiental urbana e usa o lixo da cidade para refazer uma árvore e provocar discussão. O trabalho propõe a **reflexão sobre a responsabilidade ambiental do homem**. Resposta **A**.",
        {"B": "Ele quer tratar as questões \"de forma poética\" **e** gerar discussão; não há desprezo pelo conteúdo.",
         "C": "O foco não é o belo natural, mas o desastre ambiental urbano.",
         "D": "A memória da árvore é um detalhe da percepção do artista; o sentido do trabalho é a questão ambiental.",
         "E": "Não é reutilizar o lixo para consumo; é transformá-lo em arte para provocar reflexão."},
        "Releia a primeira fala de Prades: o que ele percebeu nos anos 1980?",
        [rec(d37, "correta", "Descomplica")],
        [cl(ART, PA, "Artes Visuais", "Arte com resíduos urbanos e questão ambiental"),
         cl(ART, PA, "Conteúdos estruturantes das linguagens artísticas", "Funções da arte contemporânea")],
        "**Objetivo:** reconhecer a função de uma proposta artística contemporânea.\n\n**O que facilita:** a fala sobre ecologia urbana.\n\n**O que dificulta:** D usa uma frase do próprio artista (\"memória da árvore\").\n\n" + inep("H12", "facílima", 522),
        "Proponha que os alunos criem uma obra coletiva com resíduos da própria escola e escrevam um pequeno texto explicando a mensagem.",
        "A gestão do lixo urbano e o fechamento dos lixões, previsto no Marco do Saneamento, seguem em pauta nas cidades brasileiras.",
        recp(d37, IND),
        (v37,)),
    "38": mc(
        "Campanha publicitária de empresa aérea: \"**O tapete vermelho na porta** é para você **se sentir nas nuvens** antes mesmo de tirar os pés do chão.\"\n\nA pergunta: de que procedimento argumentativo o texto se vale para atingir seu objetivo?",
        "O tapete vermelho é o tratamento dado a celebridades; \"sentir-se nas nuvens\" é sentir-se muito bem (e brinca com o voo). O anúncio **valoriza o cliente**, prometendo, além do voo, **um atendimento que o faça se sentir especial** desde a entrada. Resposta **A**.",
        {"B": "O anúncio fala da própria empresa (\"o tapete vermelho na porta\"); não convida a escolher companhias aéreas em geral.",
         "C": "O foco não é o luxo do serviço, mas o modo como o cliente vai se sentir (\"para **você** se sentir\").",
         "D": "A frase fala do embarque (\"antes mesmo de tirar os pés do chão\"), não do que acontece dentro do avião.",
         "E": "O anúncio não define parâmetros de bom atendimento; ele seduz o cliente."},
        "Quem é o centro da frase? Repare no \"para **você** se sentir\".",
        [rec(d38, "correta", "Descomplica")],
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Publicidade: valorização do cliente"),
         cl(POR, GRA, "Semântica e sentido das palavras", "Expressões \"tapete vermelho\" e \"nas nuvens\"")],
        "**Objetivo:** reconhecer a estratégia argumentativa de um slogan.\n\n**O que facilita:** o \"você\" e a expressão \"tapete vermelho\".\n\n**O que dificulta:** C e D são próximas, mas deslocam o foco do cliente para o serviço ou para a aeronave.\n\n" + inep("H23", "fácil", 577) + R8D + "(1) pelo sentido das expressões: \"tapete vermelho\" (tratamento de pessoa importante) + \"sentir-se nas nuvens\" (bem-estar) apontam para fazer o cliente se sentir especial; (2) pelo foco da frase: o sujeito da experiência é \"você\", e a cena é o embarque, o que elimina D (dentro da aeronave), B (outras companhias) e E (parâmetros). Os dois caminhos dão A.",
        "Peça aos alunos que reescrevam o slogan para outro serviço (um restaurante, uma escola) mantendo a ideia de fazer o cliente se sentir especial.",
        "Programas de fidelidade e salas VIP em aeroportos mostram como as companhias aéreas vendem experiência, não só transporte.",
        recp(d38, IND),
        (v38,)),
    "39": mc(
        "Tirinha **\"Quadrinhos dos anos 10\"**, de André Dahmer: um homem diante do computador lê: \"'A internet está mudando as relações humanas'.\" A mulher, sentada numa poltrona, responde: \"Eu sei, Rodolfo. Você me escuta cada vez menos.\" Ele, sem se virar, lê: \"'São quase dois bilhões de pessoas conectadas'.\"\n\nA pergunta: por que os quadrinhos permitem pensar sobre o papel da tecnologia?",
        "O homem lê sobre bilhões de pessoas conectadas, mas **não escuta a mulher que fala com ele**. A tirinha **ironiza o crescimento da conexão virtual oposto à falta de vínculos reais entre as pessoas**. Resposta **D**.",
        {"A": "Não se fala de solidão dos usuários; quem está isolada é a mulher, que nem usa a rede.",
         "B": "A tirinha não fala das relações mantidas **pela** internet, e sim das relações reais prejudicadas por ela.",
         "C": "Não há pessoa mais velha com dificuldade de adaptação.",
         "E": "A tirinha não diz que as relações virtuais também enfraquecem; o contraste é entre o virtual (crescendo) e o real (falhando)."},
        "Compare o que o homem lê (bilhões conectados) com o que acontece na sala (ele não ouve a mulher que fala com ele).",
        [rec(d39, "correta", "Descomplica")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Conexão virtual e desconexão real"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Ironia em tirinha")],
        "**Objetivo:** interpretar a crítica irônica de uma tirinha.\n\n**O que facilita:** o contraste entre a fala da mulher e a leitura do homem.\n\n**O que dificulta:** B e E também criticam a internet, mas com foco diferente.\n\n" + inep("H28", "facílima", 467),
        "Proponha uma semana de observação: quantas vezes alguém deixou de ouvir outra pessoa por estar no celular?",
        "Hoje são mais de cinco bilhões de pessoas conectadas no mundo, segundo a União Internacional de Telecomunicações, o que torna a tirinha ainda mais atual.",
        recp(d39, IND),
        (v39,)),
    "40": mc(
        "Texto de José Miguel Wisnik (*Veneno remédio*): nos anos 1980, **um canal esportivo fracassou em implantar o basquete como esporte mundial**, e uma empresa de materiais esportivos teve de lidar com um esporte que lhe era estranho (o futebol). Ambas corrigiram a rota e incorporaram o futebol com sucesso. É significativo que **o mais mundial dos esportes não faça sentido para os Estados Unidos**, e que os esportes que fazem sentido para os EUA **não façam sentido para o mundo**: o futebol foi uma contraparte simbólica à hegemonia norte-americana.\n\nA pergunta: em que a dificuldade das empresas norte-americanas indica a influência de um viés cultural e econômico?",
        "As empresas tentaram impor o basquete ao mundo e fracassaram, porque a cultura mundial já estava ligada ao futebol. O viés aparece na **implantação do basquete como esporte mundial frente à força cultural do futebol**. Resposta **C**.",
        {"A": "O texto não fala de o futebol se popularizar nos EUA; diz que ele não faz sentido lá.",
         "B": "O sucesso com o futebol foi fora dos EUA (no mundo), não no cenário norte-americano.",
         "D": "As empresas tiveram de **corrigir a rota**: o futebol era estranho a elas, não tinha importância igual à do basquete.",
         "E": "O texto não trata de vender o futebol para a população norte-americana."},
        "O que o canal de TV tentou fazer nos anos 1980, e por que fracassou?",
        [rec(d40, "correta", "Descomplica")],
        [cl(EF, PC, "o esporte", "Futebol, basquete e mercado esportivo global"),
         cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Esporte, mídia e hegemonia cultural")],
        "**Objetivo:** relacionar esporte, mercado e cultura.\n\n**O que facilita:** a primeira frase diz o que fracassou.\n\n**O que dificulta:** o texto é denso; A e E invertem a direção (futebol nos EUA).\n\n" + inep("H11", "fácil", 539) + R8D + "(1) pela leitura direta: o fracasso relatado é o de \"implantar o basquete como esporte mundial\", e a explicação é cultural (o futebol faz sentido para o mundo); (2) por eliminação: o texto diz que o futebol não faz sentido nos EUA, o que derruba A, B e E, e que as empresas tiveram de corrigir a rota, o que derruba D. Os dois caminhos dão C.",
        "Discuta com a turma por que o futebol é pouco popular nos EUA e quais esportes dominam lá (futebol americano, beisebol, basquete).",
        "A Copa do Mundo de 2026, sediada por EUA, Canadá e México, testou mais uma vez a força do futebol no mercado norte-americano.",
        recp(d40, IND),
        (v40,)),
    "41": mc(
        "Fragmento de carta pessoal (Joyce Carol Oates, *Descanse em paz*): \"Querido Sr. Clemens, **Sei que o ofendi porque sua carta**, não datada de outro dia, mas que **parece ter sido escrita** em 5 de julho, **foi** muito abrupta; eu a **li e reli** com os olhos turvos de lágrimas. **Não usarei** meu maravilhoso broche de peixe-anjo se o senhor não **quiser**; **devolverei** ao senhor, se assim me **for pedido**...\"\n\nA pergunta: quanto à sequência dos eventos, o que mostra o uso da norma-padrão?",
        "A ordem dos fatos é marcada pelos tempos verbais: o presente (\"sei\"), o passado (\"ofendi\", \"foi\", \"li e reli\") e o futuro condicionado (\"não usarei [...] se o senhor não quiser\", \"devolverei [...] se assim me for pedido\"), com o futuro do subjuntivo nas condições. É o **emprego adequado dos tempos verbais**. Resposta **C**.",
        {"A": "A próclise (\"o ofendi\", \"me for pedido\") segue a norma, mas não tem relação com a sequência dos eventos.",
         "B": "As negações não marcam sequência no tempo.",
         "D": "\"Abrupta\" e \"turvo\" são palavras atuais, não arcaísmos.",
         "E": "Os adjetivos qualificam, mas não organizam a ordem dos acontecimentos."},
        "O enunciado fala em \"sequenciação dos eventos\": o que, na gramática, marca passado, presente e futuro?",
        [rec(d41, "correta", "Descomplica")],
        [cl(POR, ASP, REG, "Tempos e modos verbais na sequência dos eventos"),
         cl(POR, GRA, "Morfologia (classes de palavras)", "Correlação entre futuro do presente e futuro do subjuntivo")],
        "**Objetivo:** relacionar tempos verbais à organização temporal do texto.\n\n**O que facilita:** a expressão \"sequenciação dos eventos\" no enunciado.\n\n**O que dificulta:** A também é uso da norma-padrão, mas não responde ao critério pedido.\n\n" + inep("H27", "fácil", 543) + R8D + "(1) pelo critério do enunciado: só os tempos verbais situam os eventos (ofensa e leitura no passado, promessa no futuro, condição no futuro do subjuntivo); (2) por eliminação: próclise, negação e adjetivos não indicam ordem temporal, e \"abrupta\"/\"turvo\" não são arcaísmos. Os dois caminhos dão C.",
        "Peça aos alunos que reescrevam o trecho trocando os futuros por presente e observem como a sequência dos fatos fica confusa.",
        "Na troca de mensagens instantâneas, o uso do presente com valor de futuro (\"amanhã eu devolvo\") é cada vez mais comum, o que torna útil comparar registros.",
        recp(d41, IND),
        (v41,)),
    "42": mc(
        "Texto da revista *Vivasaúde*, \"**Ser pai faz bem para a pressão!**\": pesquisa da Brigham Young University (EUA) com **198 adultos**, monitorados por aparelhos no braço durante 24 horas, mostrou que a média dos pais foi **4,5 pontos menor** na pressão diastólica que a dos adultos sem filhos. A autora, Julianne Holt-Lunstad, diz que outros fatores também colaboram e que o objetivo é mostrar como fatores sociais ajudam a saúde: \"Isso não significa que quanto mais crianças você tiver, melhor será sua pressão\".\n\nA pergunta: qual é o objetivo do texto ao apresentar a pesquisa?",
        "É um texto de **divulgação científica** numa revista para o público geral: **informa o leitor leigo sobre os resultados**, apoiando-se nos **dados monitorados** (198 adultos, 24 horas, 4,5 pontos). Resposta **A**.",
        {"B": "Uma revista de saúde popular não se dirige ao leitor acadêmico, e o texto não busca sensibilizar sobre a paternidade.",
         "C": "Não há tentativa de convencer ninguém a ter filhos; a pesquisadora até alerta contra essa leitura.",
         "D": "O leitor não é especializado, e o texto não se apoia na reputação da universidade.",
         "E": "As declarações relativizam o resultado, mas o texto não tem caráter de instrução; seu objetivo é informar."},
        "Onde o texto foi publicado e para quem? O que predomina: dados ou conselhos?",
        [rec(d42, "correta", "Descomplica")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Divulgação científica em revista de saúde"),
         cl(POR, TX, LEIT, "Notícia sobre pesquisa: paternidade e pressão arterial")],
        "**Objetivo:** identificar a finalidade de um texto de divulgação científica.\n\n**O que facilita:** o veículo (revista popular) e os números.\n\n**O que dificulta:** E usa \"leitor leigo\" (certo) com \"instruir\" (errado).\n\n" + inep("H23", "fácil", 577) + R8D + "(1) pelo público: revista de saúde de banca fala ao leigo, o que elimina B, C e D (acadêmico/especializado); (2) pela finalidade: o texto relata método e resultado sem dar orientações, o que separa \"informar\" (A) de \"instruir\" (E). Os dois caminhos dão A.",
        "Mostre aos alunos a diferença entre o resumo do artigo científico original e a notícia sobre ele.",
        "Notícias de saúde com manchetes exageradas viralizam nas redes; checar o tamanho da amostra e as ressalvas do pesquisador é parte da educação midiática.",
        recp(d42, IND),
        (v42,)),
    "43": mc(
        "Trecho de \"Um conto abstrato\", de **Sérgio Sant'Anna**: \"Um conto de palavras que valessem mais por sua modulação que por seu significado. Um conto abstrato e concreto **como** uma composição tocada por um grupo instrumental; límpido e obscuro, **espiral azul num campo de narcisos defronte a uma torre a descortinar um lago assombrado** em que o atirar uma pedra espraia a água em lentos círculos [...]. Um conto-rastro de uma lesma [...] **qual a luz de um quasar** [...]; um conto em que os vocábulos são **como notas indeterminadas numa pauta**; que é **como bater suave e espaçado de um sino** [...].\"\n\nA pergunta: que procedimento estético o narrador usa para definir o gênero conto?",
        "O narrador define o conto empilhando comparações e imagens (composição musical, espiral azul, lago, lesma, quasar, sino), uma ligada à outra. É uma **cadeia de imagens, que enfatiza a sobreposição de sentidos**. Resposta **D**.",
        {"A": "Há cores (\"espiral azul\"), mas são só uma das imagens; o espaço não é o foco.",
         "B": "A música aparece (grupo instrumental, notas, sino), mas também ao lado de muitas imagens visuais; o procedimento geral é a cadeia de imagens.",
         "C": "\"Obscuro\" aparece ao lado de \"límpido\"; não há destaque para sombras.",
         "E": "O texto quer o contrário: palavras que valham pela modulação, não por um sentido único (\"resistir à tentação [...] do sentido\")."},
        "Conte quantas comparações (\"como\", \"qual\") o narrador usa. O que elas formam juntas?",
        [rec(d43, "correta", "Descomplica")],
        [cl(POR, LIT, GENLIT, "Metalinguagem: o conto definido por imagens"),
         cl(POR, LIT, REPLIT, "Prosa poética de Sérgio Sant'Anna")],
        "**Objetivo:** reconhecer o procedimento estético de um texto metalinguístico.\n\n**O que facilita:** o excesso de comparações salta aos olhos.\n\n**O que dificulta:** B é muito atraente, pois o texto fala de \"composição\", \"notas\" e \"sino\"; mas a música é parte de uma cadeia maior de imagens.\n\n" + inep("H16", "fácil", 537),
        "Peça aos alunos que definam a poesia ou a amizade só com uma sequência de imagens, sem nenhuma definição direta.",
        "Sérgio Sant'Anna, um dos grandes contistas brasileiros, morreu em 2020; sua obra segue sendo reeditada.",
        recp(d43, IND),
        (v43,)),
    "44": mc(
        "Trecho de \"Dois parlamentos\", de **João Cabral de Melo Neto**: \"Nestes **cemitérios gerais** / **não há morte pessoal**. / Nenhum morto se viu / com modelo seu, especial. / Vão todos com a **morte padrão, / em série fabricada**. / Morte que não se escolhe / e aqui é fornecida de graça. [...] Mas afinal tem suas vantagens / esta morte em série. / Faz **defuntos funcionais**, / próprios a uma terra sem vermes.\"\n\nA pergunta: tratando da lida do sertanejo com as adversidades, o que o fragmento ressalta?",
        "No sertão miserável, todos morrem da mesma morte (fome, seca), \"padrão, em série\", e são enterrados em cemitérios coletivos, sem identidade. O poema ressalta o **nivelamento do anonimato imposto pela miséria na morte**. Resposta **C**.",
        {"A": "A ideia de que a morte iguala ricos e pobres é um tema antigo, mas aqui a morte em série é dos **pobres**: quem iguala é a miséria, não a morte em si.",
         "B": "O aspecto desumano existe, mas o poema não fala do cemitério em si; fala da morte padronizada.",
         "D": "Há ironia (\"tem suas vantagens\"), mas ela é dirigida à morte em série, não à fragilidade dos corpos e da terra.",
         "E": "Não há indiferença do sertanejo pelos seus mortos; a crítica é social."},
        "Repare nas palavras da indústria: \"padrão\", \"em série\", \"fabricada\", \"funcionais\". O que elas dizem sobre a morte do pobre no sertão?",
        [rec(d44, "correta", "Descomplica")],
        [cl(POR, LIT, ARTIC, "João Cabral: a morte em série no sertão"),
         cl(POR, LIT, PROCLIT, "Poesia social e regionalismo")],
        "**Objetivo:** interpretar a crítica social de um poema de João Cabral.\n\n**O que facilita:** o vocabulário industrial.\n\n**O que dificulta:** questão difícil; A traz o lugar-comum \"a morte iguala a todos\", e D se apoia na ironia real do poema.\n\n" + inep("H17", "difícil", 674),
        "Leia com a turma trechos de *Morte e vida severina* e compare as duas visões da morte no sertão.",
        "A insegurança alimentar ainda atinge milhões de brasileiros, segundo os inquéritos da Rede Penssan e do IBGE.",
        recp(d44, IND),
        (v44,)),
    "45": mc(
        "Foto da *Experiência n. 3* (1956), de **Flávio de Carvalho**: o artista desfila pela **Avenida Paulista** vestindo o traje **New Look**, uma proposta tropical para o guarda-roupa masculino: **saia**, blusa de mangas largas e sandálias, entre homens de terno e gravata que o olham.\n\nA pergunta: que características dessa performance a imagem permite relacionar?",
        "O artista usa o **próprio corpo** como suporte, **provoca** o público ao sair de saia numa avenida de São Paulo nos anos 1950 e propõe uma nova **moda** masculina. Resposta **E**.",
        {"A": "A cena é pública, na rua; não há intimidade.",
         "B": "Há público e talvez ironia, mas não há dor.",
         "C": "O espaço urbano está presente, mas não há intimidade nem drama.",
         "D": "A moda está presente, mas a performance não é dramática; o humor existe, mas o centro é a provocação."},
        "O que o artista usa como suporte? Qual a reação esperada de quem o vê de saia na Paulista em 1956?",
        [rec(d45, "correta", "Descomplica")],
        [cl(ART, PA, "Artes Visuais", "Flávio de Carvalho: performance e o traje New Look"),
         cl(EF, PC, "o corpo e a expressão artística e cultural", "Corpo, moda e provocação na performance")],
        "**Objetivo:** reconhecer características da performance artística.\n\n**O que facilita:** a foto mostra corpo, roupa e o espanto ao redor.\n\n**O que dificulta:** cada alternativa errada acerta um elemento (público, espaço urbano, moda).\n\n" + inep("H14", "fácil", 589),
        "Discuta com a turma as regras de vestuário por gênero hoje e proponha um projeto de roupa adaptada ao clima da cidade.",
        "Debates sobre moda sem gênero e sobre uniformes escolares (como o uso de bermuda por meninos e saia por meninas) retomam a provocação de Flávio de Carvalho.",
        recp(d45, IND),
        (v45,)),
}

salvar(PROVA, F)

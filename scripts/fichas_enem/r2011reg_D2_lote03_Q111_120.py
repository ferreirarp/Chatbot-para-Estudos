#!/usr/bin/env python3
"""ENEM 2011, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 111 a 120 (Linguagens)."""
from base import cl, mc, salvar
from r2011reg_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 27/12/2026 (endereços da lista docs/status/listas/descomplica_2011_D2.txt).
# Em todas as 10, a frase "A resposta correta da questão N ... é a alternativa X" traz o número certo da questão
# e a letra do gabarito oficial (a página da 120 não tem comentário escrito, só a letra).
registrar("111", "no-capricho-o-adaozinho-meu-cumpade-enquanto-esperava-pelo-delegado-olhava-para-um-quadro/")
registrar("112", "o-grafite-contemporaneo-considerado-em-alguns-momentos-como-uma-arte-marginal-tem-sido-comparado/")
registrar("113", "estrada-esta-estrada-onde-moro-entre-duas-voltas-caminho-interessa-mais-que-uma-avenida-urbana/")
registrar("114", "o-pintor-espanhol-pablo-picasso-1881-1973-um-dos-mais-valorizados-no-mundo-artistico-tanto-em/")
registrar("115", "no-brasil-condicao-cidada-embora-dependa-da-leitura-e-da-escrita-nao-se-basta-pela-enunciacao/")
registrar("116", "lepida-e-leve-lingua-meu-amor-velosa-e-doce-que-convences-de-que-sou-frase-que-contornas/")
registrar("117", "abatidos-pelo-fadinho-harmonioso-e-nostalgico-dos-desterrados-iam-todos-ate-mesmo-os-brasileiros/")
registrar("118", "guardar-guardar-uma-coisa-nao-e-esconde-la-ou-tranca-la-em-cofre-nao-se-guarda-coisa-alguma-em/")
registrar("119", "quando-os-portugueses-se-instalaram-no-brasil-o-pais-era-povoado-de-indios-importaram-depois-da/")
registrar("120", "pequeno-concerto-que-virou-cancao-nao-nao-ha-por-que-mentir-ou-esconder-dor-que-foi-maior-que/")

ARTES = "Artes"
PRT = "Produção e recepção de textos artísticos"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
FUN = "Funções da linguagem e comunicação (complemento)"
PATRIM = "produção de textos literários, sua recepção e a constituição do patrimônio literário nacional"
PROC = "produção literária e processo social"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"
CONCEP = ("associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros "
          "(épico/narrativo, lírico e dramático) e formas diversas")
RUPT = "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira"
ARTIC = ("articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado "
         "ao momento de sua produção")
FORM = "processos de formação literária e de formação nacional"

F = {
    "111": mc(
        "Texto \"No capricho\", de Rolando Boldrin (Almanaque Brasil de Cultura Popular, 2004): Adãozinho, caboclo da roça, espera o delegado olhando o quadro de uma senhora. O delegado entra e pergunta se ele gosta do quadro. Adãozinho, com toda a sinceridade: \"Que muié feia! Parece fiote de cruis-credo, parente do deus-me-livre, mais horríver que briga de cego no escuro.\" O delegado responde, seco: \"É a minha mãe.\" E o caboclo, sem perder a linha: \"Mais dotô, inté que é uma feiura caprichada.\"\n\nA pergunta: por suas características formais, sua função e seu uso, a que gênero o texto pertence?",
        "O texto é uma narrativa curta, com poucos personagens, uma situação simples e um desfecho que provoca riso: a revelação de que a mulher é a mãe do delegado e a saída inesperada do caboclo (\"feiura caprichada\"). Essas são as marcas da **anedota**: enredo breve e humor. Resposta **A**.",
        {"B": "A crônica comenta fatos do cotidiano com reflexão do autor; aqui há só uma história curta construída para o riso.",
         "C": "Não é um depoimento: o narrador não apresenta experiências pessoais vividas por ele.",
         "D": "O texto não descreve fatos verídicos de forma minuciosa; a história é inventada e curta.",
         "E": "Não há registro impessoal de fatos reais, como numa reportagem."},
        "Como o texto termina? Ele quer informar, refletir ou fazer rir?",
        recs("111"),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Anedota"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Humor e desfecho inesperado")],
        prof("111",
             "reconhecer o gênero anedota por sua estrutura e pela intenção de provocar humor.",
             "o desfecho cômico é claro e o texto é curto.",
             "anedota e crônica podem ser confundidas, porque as duas partem de situações do cotidiano.",
             "A H1 pede identificar as diferentes linguagens e seus recursos expressivos como elementos de caracterização dos sistemas de comunicação; aqui o passo decisivo é ligar o enredo curto e o desfecho cômico à função da anedota."),
        "Peça que os alunos contem uma anedota conhecida e depois a reescrevam como notícia. Comparem o que muda na linguagem e na estrutura.",
        "Rolando Boldrin, ator, cantor e apresentador ligado à cultura caipira, morreu em 2022.",
        recsp("111"),
        fontes("111")),
    "112": mc(
        "**Texto I:** foto de pinturas rupestres na Toca do Salitre, no Piauí: figuras humanas e sinais pintados na rocha.\n**Texto II:** foto de um grafite urbano: duas figuras humanas desenhadas num muro, com letras e outros grafites ao redor.\n\nO enunciado diz que o grafite contemporâneo, às vezes visto como arte marginal, tem sido comparado às pinturas murais de várias épocas e às escritas pré-históricas.\n\nA pergunta: que elemento comum há entre esses tipos de pintura mural?",
        "As duas imagens são pinturas feitas em paredes (rocha e muro) que registram o modo de pensar de um grupo: as pinturas rupestres mostram figuras e símbolos ligados à vida e às crenças de povos antigos; o grafite expressa ideias e valores de grupos urbanos de hoje. O elemento comum é **o registro do pensamento e das crenças das sociedades em várias épocas**. Resposta **C**.",
        {"A": "O grafite usa tinta industrial (spray), não tinta natural.",
         "B": "A pintura rupestre não rompeu com modelos anteriores; o ponto em comum não é a inovação técnica.",
         "D": "Nenhuma das duas era restrita às classes dominantes; o grafite surge justamente como arte de rua.",
         "E": "O grafite, chamado de arte marginal no enunciado, não atende aos interesses da elite."},
        "O que uma pintura na rocha e um grafite no muro contam sobre as pessoas que os fizeram?",
        recs("112"),
        [cl(ARTES, PRT, "Artes Visuais", "Pintura rupestre e grafite"),
         cl(ARTES, PRT, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "A arte mural como registro de grupos sociais")],
        prof("112",
             "reconhecer o que há em comum entre a pintura rupestre e o grafite contemporâneo.",
             "o enunciado já aproxima o grafite das escritas pré-históricas.",
             "as alternativas D e E falam de elite e classes dominantes, o oposto do caráter marginal do grafite citado no enunciado.",
             "A H14 pede reconhecer o valor da diversidade artística e das inter-relações de elementos que se apresentam nas manifestações de vários grupos sociais; aqui o passo decisivo é ver nas duas pinturas murais o registro das ideias de grupos de épocas diferentes."),
        "Peça que os alunos fotografem um grafite do bairro e escrevam o que ele diz sobre quem o fez, comparando com uma pintura rupestre.",
        "No Piauí, o Parque Nacional da Serra da Capivara, com milhares de pinturas rupestres, é patrimônio mundial da Unesco desde 1991. Em 2011, a Lei 12.408 deixou de considerar crime o grafite feito com autorização.",
        recsp("112"),
        fontes("112")),
    "113": mc(
        "Poema \"Estrada\", de Manuel Bandeira: \"Esta estrada onde moro, entre duas voltas do caminho, / Interessa mais que uma avenida urbana. / Nas cidades todas as pessoas se parecem. / [...] Aqui, não: sente-se bem que cada um traz a sua alma. / [...] Até os cães. / Estes cães da roça parecem homens de negócios: / Andam sempre preocupados. / E quanta gente vem e vai! / E tudo tem aquele caráter impressivo que faz meditar: / Enterro a pé ou a carrocinha de leite puxada por um bodezinho manhoso. / Nem falta o murmúrio da água, para sugerir, pela voz dos símbolos, / Que a vida passa! que a vida passa! / E que a mocidade vai acabar.\"\n\nA pergunta: no poema, o contraste entre campo e cidade aponta para quê?",
        "O eu lírico prefere a estrada da roça à avenida urbana: ali cada pessoa é única, e as coisas simples (um enterro a pé, a carrocinha de leite, o murmúrio da água) \"fazem meditar\". A água sugere \"que a vida passa\" e \"que a mocidade vai acabar\". A vida aparentemente parada do campo leva à **percepção do caráter passageiro (efêmero) da vida**. Resposta **B**.",
        {"A": "O eu lírico prefere a estrada à avenida urbana; não sente saudade da cidade.",
         "C": "A meditação não é sobre a juventude do eu lírico em particular, mas sobre a passagem da vida em geral.",
         "D": "O poema constata a passagem do tempo, mas não fala de insegurança.",
         "E": "O enterro aparece como cena que faz meditar, não como fonte de medo."},
        "O que o murmúrio da água \"sugere, pela voz dos símbolos\"? É uma ideia sobre o campo ou sobre a vida?",
        recs("113"),
        [cl(POR, LIT, CONCEP, "Lirismo do cotidiano em Manuel Bandeira"),
         cl(POR, LIT, REPR, "Campo e cidade; a passagem do tempo")],
        prof("113",
             "relacionar o contraste entre campo e cidade à reflexão sobre a passagem do tempo no poema.",
             "os versos finais (\"Que a vida passa! que a vida passa!\") deixam o tema explícito.",
             "a alternativa C parece próxima, porque cita o espaço bucólico, a meditação e a mocidade, mas restringe a reflexão à juventude do eu lírico.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é ver como Bandeira tira de cenas banais do cotidiano uma reflexão sobre a vida que passa."),
        "Peça que os alunos escrevam três versos sobre uma cena comum do caminho de casa à escola que faça pensar em algo maior, imitando o procedimento de Bandeira.",
        "Segundo o Censo de 2010 do IBGE, mais de 80% dos brasileiros moram em áreas urbanas.",
        recsp("113"),
        fontes("113")),
    "114": mc(
        "Imagem: \"Guernica\" (1937), de Pablo Picasso, óleo sobre tela de 349 × 777 cm, hoje no Museu Reina Sofia, na Espanha. O quadro, em preto, branco e cinzas, mostra figuras deformadas e fragmentadas: um cavalo ferido, um touro, uma mulher com uma criança morta nos braços, uma figura com os braços para o alto, uma lâmpada no alto. O enunciado conta que Picasso pintou a obra em protesto contra o bombardeio aéreo da cidade basca de Guernica e que ela ficou no MoMA, nos Estados Unidos, até 1981.\n\nA pergunta: que elementos plásticos identificam essa obra cubista?",
        "\"Guernica\" é pintada só em preto, branco e cinzas (**monocromática**), com figuras simplificadas como sinais (**ideográfica**). Mostra vários aspectos do ataque ao mesmo tempo, sem copiar a realidade (**renunciando à realidade**), e as figuras ficam num plano achatado, de frente para quem olha. Resposta **A**.",
        {"B": "A obra não é fotográfica nem usa a perspectiva clássica; as figuras são deformadas e achatadas.",
         "C": "A obra é carregada de emoção e expressão (gritos, dor, desespero).",
         "D": "A fragmentação não minimiza a dor humana; ela a intensifica.",
         "E": "A obra não é fotográfica nem livre de sentimentalismo."},
        "Olhe as cores do quadro e a forma das figuras. Parece uma fotografia da cena ou uma composição de sinais deformados?",
        recs("114"),
        [cl(ARTES, PRT, "Artes Visuais", "Cubismo: \"Guernica\", de Picasso"),
         cl(ARTES, PRT, "Conteúdos estruturantes das linguagens artísticas", "Cor, plano e fragmentação")],
        prof("114",
             "identificar os elementos plásticos de \"Guernica\" ligados ao cubismo.",
             "a imagem mostra as cores reduzidas e as figuras fragmentadas.",
             "as alternativas usam vocabulário técnico (ideográfico, perspectiva clássica, claro-escuro, bidimensional) e várias misturam um traço certo com outro errado, como fragmentação com \"sem emoção\".",
             "A H12 pede reconhecer diferentes funções da arte, do trabalho da produção dos artistas em seus meios culturais; aqui o passo decisivo é ligar a cor reduzida e a fragmentação das figuras à função de protesto contra a guerra."),
        "Projete \"Guernica\" e peça que os alunos listem as figuras que conseguem identificar e o que cada uma expressa. Depois comparem a obra com uma foto de jornal de uma guerra recente.",
        "\"Guernica\" voltou à Espanha em 1981 e está no Museu Reina Sofia, em Madri, desde 1992.",
        recsp("114"),
        fontes("114")),
    "115": mc(
        "Texto de uma publicação da Fundação Biblioteca Nacional sobre o Proler, programa de incentivo à leitura (2008): \"No Brasil, a condição cidadã, embora dependa da leitura e da escrita, não se basta pela enunciação do direito, nem pelo domínio desses instrumentos, o que, sem dúvida, viabiliza melhor participação social. A condição cidadã depende, seguramente, da ruptura com o ciclo da pobreza, que penaliza um largo contingente populacional.\"\n\nA pergunta: ao argumentar que ler e escrever não bastam para garantir a cidadania, o que o autor faz?",
        "O autor reconhece que ler e escrever ajudam a participar da sociedade, mas diz que isso não basta: a cidadania no Brasil depende também de romper com o ciclo da pobreza que atinge muita gente. Ele **faz uma avaliação crítica da condição cidadã do brasileiro**. Resposta **D**.",
        {"A": "O autor não critica os processos de aprender a ler e escrever; diz que eles ajudam, mas não bastam.",
         "B": "O texto não descreve o nível de leitura e escrita no Brasil.",
         "C": "O texto não incentiva a participação na comunidade; analisa as condições para a cidadania.",
         "E": "O texto não define instrumentos para elevar a condição social; aponta a pobreza como obstáculo."},
        "O autor diz que ler e escrever são suficientes? Do que mais, segundo ele, depende a cidadania?",
        recs("115"),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Argumentação e crítica social"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Objetivo do autor")],
        prof("115",
             "inferir a intenção do autor a partir de sua argumentação sobre cidadania, leitura e pobreza.",
             "o texto é curto e a tese aparece na última frase.",
             "o período longo, com \"embora\" e negações (\"não se basta\", \"nem pelo\"), exige atenção para separar o que o autor concede do que ele afirma.",
             "A H23 pede inferir em um texto quais são os objetivos de seu produtor e quem é seu público alvo, pela análise dos procedimentos argumentativos utilizados; aqui o passo decisivo é ver que a concessão (\"embora dependa da leitura\") prepara uma crítica à condição de pobreza."),
        "Peça que os alunos reescrevam o texto em duas frases simples: uma com o que o autor concede e outra com o que ele afirma. Depois discutam se concordam.",
        "Segundo o IBGE, o Brasil ainda tem milhões de pessoas com 15 anos ou mais que não sabem ler e escrever.",
        recsp("115"),
        fontes("115")),
    "116": mc(
        "Trecho do poema \"Lépida e leve\", de Gilka Machado: \"Língua do meu Amor velosa e doce, / que me convences de que sou frase, / que me contornas, que me vestes quase, / como se o corpo meu de ti vindo me fosse. / Língua que me cativas, que me enleias / os surtos de ave estranha, / em linhas longas de invisíveis teias, / de que és, há tanto, habilidosa aranha... / [...] Amo-te as sugestões gloriosas e funestas, / amo-te como todas as mulheres / te amam, ó língua-lama, ó língua-resplendor, / pela carne de som que à ideia emprestas / e pelas frases mudas que proferes / nos silêncios de Amor!...\"\n\nO enunciado diz que a poesia de Gilka Machado se identifica com o simbolismo, mas que este texto incorpora referências modernistas.\n\nA pergunta: por que o texto incorpora referências modernistas?",
        "A palavra \"língua\" tem vários sentidos no poema (**polissemia**): é o órgão do corpo, ligado ao amor e ao desejo (\"me contornas, me vestes\"), e é a linguagem (\"sou frase\", \"carne de som que à ideia emprestas\"). A voz é de uma mulher que fala do próprio desejo, \"como todas as mulheres\". E a poeta cria palavras novas (\"língua-lama\", \"língua-resplendor\"). Resposta **E**: explora a construção da essência feminina a partir da polissemia de \"língua\" e inova o léxico.",
        {"A": "O poema é cheio de metáforas e mantém o cuidado com a forma (rimas, ritmo).",
         "B": "É o contrário: a mulher fala, e o poema exalta o poder da palavra.",
         "C": "O poema não questiona o trabalho intelectual da mulher, e o trecho é rimado.",
         "D": "A linguagem não é simplificada: é elaborada, com metáforas e palavras compostas."},
        "Em quantos sentidos a palavra \"língua\" aparece no poema? Que palavras novas a poeta cria a partir dela?",
        recs("116"),
        [cl(POR, LIT, RUPT, "Do simbolismo ao modernismo: Gilka Machado"),
         cl(POR, LIT, CONCEP, "Polissemia e lirismo erótico feminino")],
        prof("116",
             "reconhecer, no poema de Gilka Machado, os traços que o aproximam do modernismo.",
             "os neologismos \"língua-lama\" e \"língua-resplendor\" chamam atenção para a inovação do léxico.",
             "as alternativas misturam características do modernismo (verso livre, simplificação) que não estão no poema com afirmações que contrariam o texto.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é ligar a polissemia de \"língua\" e os neologismos à renovação modernista."),
        "Peça que os alunos marquem no poema, com cores diferentes, os versos em que \"língua\" é órgão do corpo e aqueles em que é linguagem. Discutam os versos que admitem as duas leituras.",
        "Gilka Machado é estudada como uma das pioneiras da poesia erótica escrita por mulheres no Brasil.",
        recsp("116"),
        fontes("116")),
    "117": mc(
        "Trecho de \"O Cortiço\" (1890), de Aluísio Azevedo: \"Abatidos pelo fadinho harmonioso e nostálgico dos desterrados, iam todos, até mesmo os brasileiros, se concentrando e caindo em tristeza; mas, de repente, o cavaquinho de Porfiro, acompanhado pelo violão do Firmo, romperam vibrantemente com um chorado baiano. Nada mais que os primeiros acordes da música crioula para que o sangue de toda aquela gente despertasse logo [...]. E seguiram-se outras notas, e outras, cada vez mais ardentes e mais delirantes. [...] música feita de beijos e soluços gostosos; carícia de fera, carícia de doer, fazendo estalar de gozo.\"\n\nO enunciado diz que no romance as personagens são vistas como elementos coletivos marcados por origem social, sexo e etnia.\n\nA pergunta: por que o confronto entre brasileiros e portugueses revela a prevalência do elemento brasileiro?",
        "O fado dos portugueses deixa todos tristes, mas basta o \"chorado baiano\" começar para que \"o sangue de toda aquela gente\" desperte: a música brasileira toma conta da cena, \"cada vez mais ardente\". O trecho **mostra o poder envolvente da música brasileira, que cala o fado português**. Resposta **C**.",
        {"A": "O trecho nomeia Porfiro e Firmo, mas a prevalência não vem da presença de nomes; vem do efeito da música.",
         "B": "O trecho fala de música, não de cenário natural.",
         "D": "Quem é sentimental e triste é o fado; a música brasileira é sensual e vibrante.",
         "E": "O trecho não compara a habilidade dos músicos; compara o efeito das músicas."},
        "O que acontece com as pessoas quando toca o fado? E quando começa o chorado baiano?",
        recs("117"),
        [cl(POR, LIT, ARTIC, "Naturalismo em \"O Cortiço\""),
         cl(POR, LIT, PROC, "Brasileiros e portugueses no romance naturalista")],
        prof("117",
             "reconhecer, no trecho de \"O Cortiço\", como a música brasileira se sobrepõe ao fado português.",
             "o contraste entre a tristeza do fado e o despertar com o chorado é claro.",
             "a linguagem naturalista, cheia de imagens sensuais e animalescas, e a alternativa D, que inverte quem é sentimental.",
             "A H15 pede estabelecer relações entre o texto literário e o momento de sua produção; aqui o passo decisivo é ligar a descrição da música como força física (\"sangue\", \"fera\") à visão naturalista do fim do século XIX, que explicava o comportamento pelo meio e pela raça."),
        "Toque um fado e um choro para a turma e peça que os alunos descrevam o efeito de cada um. Depois comparem com a descrição de Aluísio Azevedo e discutam os estereótipos do trecho.",
        "Em 2011, a Unesco declarou o fado Patrimônio Cultural Imaterial da Humanidade.",
        recsp("117"),
        fontes("117")),
    "118": mc(
        "Poema \"Guardar\" (a referência da prova o atribui a \"MACHADO, G.\", na antologia \"Os cem melhores poemas brasileiros do século\"): \"Guardar uma coisa não é escondê-la ou trancá-la. / Em cofre não se guarda coisa alguma. / Em cofre perde-se a coisa à vista. / Guardar uma coisa é olhá-la, fitá-la, mirá-la por admirá-la, isto é, iluminá-la ou ser por ela iluminado. / Guardar uma coisa é vigiá-la, isto é, fazer vigília por ela, isto é, velar por ela [...]. / Por isso melhor se guarda o voo de um pássaro / Do que um pássaro sem voos. / Por isso se escreve, por isso se diz, por isso se publica, por isso se declara e declama um poema: / Para guardá-lo: / Para que ele, por sua vez, guarde o que guarda [...].\"\n\nO enunciado lembra que a memória é um recurso importante do patrimônio cultural de uma nação.\n\nA pergunta: ao tratar o fazer poético como uma das maneiras de \"guardar o que se quer\", o que o texto faz?",
        "Para o poema, guardar não é trancar, mas olhar, admirar, velar: \"melhor se guarda o voo de um pássaro / do que um pássaro sem voos\". Por isso se escreve e se declama um poema: para guardar o que ele guarda, isto é, o que foi visto, sentido e valorizado. O texto **reforça a capacidade da literatura de promover a subjetividade e os valores humanos**. Resposta **C**.",
        {"A": "O poema fala do fazer poético, não de estudos históricos.",
         "B": "O poema não opõe lembranças individuais a narrativas coletivas.",
         "D": "O poema fala em publicar e declamar, isto é, partilhar o poema, não em restringi-lo a quem tem mais repertório.",
         "E": "O poema não diz que a poesia é superior às outras formas de preservar a memória; diz que é uma delas."},
        "Segundo o poema, guardar é trancar ou é admirar e cuidar? O que, então, um poema guarda?",
        recs("118"),
        [cl(POR, LIT, PATRIM, "Literatura e memória"),
         cl(POR, LIT, REPR, "Metapoesia: o sentido de \"guardar\"")],
        prof("118",
             "relacionar o sentido de \"guardar\" construído no poema à função da literatura de preservar experiências e valores.",
             "o poema explica o próprio sentido de \"guardar\" em várias definições seguidas.",
             "o sentido de \"guardar\" é inesperado (o contrário de trancar), e a alternativa E atrai por exagerar a importância da poesia.",
             "A H17 pede reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional; aqui o passo decisivo é ver o poema como forma de conservar, pela leitura e pela declamação, o que tem valor humano.",
             extra="Nota ao professor: a referência impressa na prova credita o poema a \"MACHADO, G.\". O poema \"Guardar\" é conhecido como de Antonio Cicero, que deu esse título a um livro de poemas; vale confirmar a autoria antes de comentá-la com a turma."),
        "Peça que cada aluno escolha uma lembrança que gostaria de \"guardar\" no sentido do poema e a escreva em poucos versos. Depois façam uma roda de leitura em voz alta.",
        "Batalhas de poesia falada (slams) se espalharam por escolas e periferias brasileiras e mantêm a poesia viva pela declamação.",
        recsp("118"),
        fontes("118")),
    "119": mc(
        "Trecho de \"História da língua portuguesa\", de Paul Teyssier: quando os portugueses chegaram, o Brasil era povoado de índios; depois vieram muitos escravizados da África. Português, índio e negro foram as três bases da população no período colonial, mas na cultura a contribuição portuguesa foi a mais notada. \"Durante muito tempo o português e o tupi viveram lado a lado como línguas de comunicação.\" Os bandeirantes usavam o tupi. Em 1694, o Padre Antônio Vieira dizia que, em São Paulo, nas famílias de portugueses e índios, \"a língua que nas ditas famílias se fala é a dos Índios, e a portuguesa a vão os meninos aprender à escola\".\n\nA pergunta: segundo o texto, o patrimônio linguístico brasileiro é resultado de quê?",
        "O texto diz que português e tupi \"viveram lado a lado como línguas de comunicação\" por muito tempo: os bandeirantes usavam o tupi, e em São Paulo as famílias falavam a língua dos índios em casa e aprendiam o português na escola. O patrimônio linguístico resulta da **interação, sem conflito, no uso das duas línguas**. Resposta **E**.",
        {"A": "Os meninos aprendiam português na escola; os índios não aparecem como responsáveis pela escolarização.",
         "B": "O texto mostra convivência entre as línguas, não a diferença entre elas como origem do patrimônio.",
         "C": "Vieira é citado como testemunha da época, não pela sua importância literária.",
         "D": "O texto não trata da origem das diferenças entre o português e o tupi."},
        "Que expressão o texto usa para descrever a relação entre o português e o tupi? E o que Vieira conta sobre a língua falada em casa?",
        recs("119"),
        [cl(POR, LIT, FORM, "O português e o tupi no Brasil colonial"),
         cl(POR, ARG, "aspectos da dimensão espaçotemporal em que se produz o texto", "Testemunho histórico de Vieira (1694)")],
        prof("119",
             "reconhecer no texto a convivência entre o português e o tupi como base do patrimônio linguístico brasileiro.",
             "a expressão \"viveram lado a lado\" e o testemunho de Vieira apontam a resposta.",
             "a palavra \"pacífica\" da alternativa E não está no texto; o aluno precisa inferi-la de \"lado a lado\". Vale lembrar que a convivência das línguas não apaga a violência da colonização.",
             "A H20 pede reconhecer a importância do patrimônio linguístico para a preservação da memória e da identidade nacional; aqui o passo decisivo é ligar a convivência do português com o tupi à formação da língua falada no Brasil."),
        "Peça que os alunos listem palavras de origem tupi usadas hoje (nomes de lugares, frutas, animais) e pesquisem o significado de algumas.",
        "Segundo o Censo de 2010 do IBGE, são faladas no Brasil 274 línguas indígenas.",
        recsp("119"),
        fontes("119")),
    "120": mc(
        "Letra de \"Pequeno concerto que virou canção\", de Geraldo Vandré: \"Não, não há por que mentir ou esconder / A dor que foi maior do que é capaz meu coração / Não, nem há por que seguir cantando só para explicar / Não vai nunca entender de amor quem nunca soube amar / Ah, eu vou voltar pra mim / Seguir sozinho assim / Até me consumir ou consumir toda essa dor / Até sentir de novo o coração capaz de amor.\"\n\nO enunciado diz que a canção tem a função poética, mas também a função emotiva ou expressiva.\n\nA pergunta: pela função emotiva, o que o emissor faz?",
        "A canção é toda em primeira pessoa (\"meu coração\", \"eu vou voltar pra mim\") e fala da dor do eu lírico e de seu desejo de voltar a amar. Isso é a função emotiva: o emissor **imprime na mensagem sua atitude pessoal e seus sentimentos**. Resposta **A**.",
        {"B": "Transmitir informações objetivas é a função referencial; a canção fala de sentimentos.",
         "C": "Persuadir o receptor a agir é a função conativa (apelativa).",
         "D": "Explicar a própria linguagem é a função metalinguística.",
         "E": "Verificar ou manter o contato e a eficiência do canal é a função fática."},
        "De quem são a dor e o coração de que a canção fala? Em que pessoa gramatical ela está escrita?",
        recs("120"),
        [cl(POR, FUN, "Funções da linguagem", "Função emotiva"),
         cl(POR, LIT, REPR, "Eu lírico na canção")],
        prof("120",
             "identificar a função emotiva da linguagem numa letra de canção.",
             "a primeira pessoa e o vocabulário de sentimentos estão em todos os versos.",
             "as alternativas descrevem as outras funções da linguagem, e o aluno precisa saber distingui-las.",
             "A H19 pede analisar a função da linguagem predominante nos textos em situações específicas de interlocução; aqui o passo decisivo é ligar a primeira pessoa e a expressão da dor à função emotiva."),
        "Distribua seis trechos curtos (um para cada função da linguagem) e peça que os alunos identifiquem a função predominante em cada um, justificando com uma marca do texto.",
        "Geraldo Vandré ficou conhecido pela canção \"Pra não dizer que não falei das flores\", apresentada num festival em 1968.",
        recsp("120"),
        fontes("120")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

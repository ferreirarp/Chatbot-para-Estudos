#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 116 a 125 (Linguagens)."""
from base import cl, mc, salvar
from r2016reg_D2_comum import POR, PROVA, fontes, inep, nota, recs, recsp

GRA = "Gramática da língua portuguesa (complemento)"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
TXT = "Estudo do texto"
LIT = "Estudo do texto literário"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
ASSOC = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"

DIVERG_120 = ("\n\n**Fonte:** a página desta questão no Descomplica apareceu numa busca, mas o resumo exibido parecia "
              "marcar a alternativa A; como não pudemos abrir a página para conferir, ela ficou só entre as fontes "
              "consultadas. Resolvemos por dois caminhos: (1) o eu lírico diz que a geração do meio errou ao aceitar "
              "apanhar e ao bater porque \"achava que era normal\" e \"ainda não sabia que estava errado\": imperfeições "
              "aceitas pelo senso comum da época; (2) eliminamos A, porque as convicções não são vistas como passageiras, "
              "e sim como erradas, e C, D e E, que tratam de outras gerações ou só da punição. Os dois levam à letra B, "
              "que é o gabarito oficial.")

F = {
    "116": mc(
        "Poema *Primeira lição*, de Ana Cristina Cesar: imita uma aula de teoria literária, com definições secas: \"Os gêneros de poesia são: lírico, satírico, didático, épico, ligeiro. / O gênero lírico compreende o lirismo. / Lirismo é a tradução de um sentimento subjetivo, sincero e pessoal\", e segue definindo elegia, nênia, endecha, epitáfio, epicédio.\n\nA pergunta: o que indica a relação entre as definições e o processo de construção do texto?",
        "O poema é feito **só de definições**, num tom de manual escolar, explicativo e contido: ele fala do lirismo (\"sentimento subjetivo\") sem nenhuma expressão de sentimento. Esse jeito de escrever é a própria proposta poética: o **tom explicativo e contido constitui uma forma peculiar de expressão poética**. Resposta **B**.",
        {"A": "Há um contraste curioso entre o tema (lirismo) e a forma (manual), mas o texto não ridiculariza o lirismo; não há marcas claras de ironia.",
         "C": "Nada no poema expressa pessimismo sobre a criação.",
         "D": "O tom é impessoal, mas a questão pede o que a relação entre as definições e a construção do texto **indica**: uma forma poética peculiar, não um mero efeito.",
         "E": "O poema não declara adesão à tradição; usa a forma de lição de modo inesperado."},
        "Repare: o poema parece uma página de livro didático. Isso é um defeito ou uma escolha poética?",
        recs(116),
        [cl(POR, LIT, ASSOC, "Poema em forma de lição: Ana Cristina Cesar"),
         cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Metapoesia e gêneros líricos")],
        "**Objetivo:** reconhecer um procedimento de construção poética incomum.\n\n**O que facilita:** o título já indica a forma de aula.\n\n**O que dificulta:** A e D descrevem efeitos que alguns leitores percebem; é preciso ver que o tom contido é a forma de expressão do poema."
        + nota(116) + inep(116),
        "Peça que os alunos escrevam um poema em forma de outro gênero (receita, bula, manual) e discutam o efeito.",
        "A poesia de Ana Cristina Cesar foi tema da Flip (Festa Literária de Paraty) e ganhou novas edições e leitores.",
        recsp(116),
        fontes(116)),
    "117": mc(
        "Crônica de Affonso Romano de Sant'Anna: cada parágrafo começa com \"**Você pode não acreditar: mas houve um tempo em que...**\" e lembra hábitos antigos: leiteiros e padeiros deixavam leite e pão na porta sem que ninguém roubasse; voltava-se a pé à noite \"sem temer as sombras\"; as pessoas se visitavam e contavam casos; o namoro tinha etapas. Termina: \"Houve um tempo em que havia tempo. / Houve um tempo.\"\n\nA pergunta: o que a repetição do trecho visa?",
        "A repetição cria um tom de lembrança afetiva e de contraste com o presente: era um tempo de confiança, calma e convivência (\"havia tempo\"). O cronista quer tocar o leitor, **sensibilizá-lo sobre o modo como as pessoas se relacionavam num tempo mais aprazível**. Resposta **B**.",
        {"A": "O texto fala de segurança, visitas e namoro, não só do tempo livre; e o objetivo não é surpreender, mas emocionar.",
         "C": "Não há conselho ao leitor jovem nem crítica direta ao uso do tempo hoje.",
         "D": "O texto não dá dicas de organização do tempo.",
         "E": "\"Você pode não acreditar\" é um recurso de aproximação; o autor não quer provar que os fatos são verdadeiros."},
        "Leia o fim da crônica: \"Houve um tempo em que havia tempo\". Que sentimento essa frase desperta?",
        recs(117),
        [cl(POR, ARG, "organização e progressão textual", "Repetição (anáfora) como estratégia argumentativa"),
         cl(POR, LIT, REPR, "Crônica memorialista e nostalgia")],
        "**Objetivo:** identificar o efeito de uma repetição.\n\n**O que facilita:** o tom nostálgico é claro.\n\n**O que dificulta:** E pega a expressão \"Você pode não acreditar\" ao pé da letra; A reduz o tema ao tempo livre."
        + nota(117) + inep(117),
        "Peça que os alunos entrevistem avós ou vizinhos e escrevam uma crônica com a mesma estrutura repetida.",
        "A violência urbana mudou hábitos que a crônica descreve, como andar à noite pelas ruas ou deixar compras na porta.",
        recsp(117),
        fontes(117)),
    "118": mc(
        "Texto da revista *Ciência Hoje* sobre o livro **A fórmula secreta**: conta o episódio da disputa entre os italianos Tartaglia e Cardano pela fórmula de resolução de equações do terceiro grau, com \"fórmulas misteriosas, duelos públicos, traições\". Conclui que o livro \"apresenta-se como uma ótima opção\", \"de fácil leitura\" e \"uma boa mostra de que é possível abordar temas como álgebra de forma interessante\".\n\nA pergunta: qual é a função social desse texto?",
        "O texto **resume** o conteúdo do livro (a disputa entre Tartaglia e Cardano) e **avalia** a obra (\"ótima opção\", \"fácil leitura\", \"interessante, inteligente e acessível\"). É uma resenha: **fazer a apreciação de uma obra a partir de uma síntese crítica**. Resposta **C**.",
        {"A": "O texto não interpreta a obra a partir dos acontecimentos; resume e avalia.",
         "B": "O resumo não é impessoal: há adjetivos de avaliação (\"ótima\", \"instigante\").",
         "D": "O texto não discute se os fatos são verdadeiros.",
         "E": "O autor diz que o livro é para o \"grande público\", não só para estudiosos."},
        "Procure os adjetivos que avaliam o livro. Eles mostram a intenção do texto.",
        recs(118),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Resenha: síntese e apreciação de um livro"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Marcas de avaliação na resenha")],
        "**Objetivo:** reconhecer o gênero resenha pela sua função.\n\n**O que facilita:** os adjetivos de avaliação no segundo parágrafo.\n\n**O que dificulta:** B confunde resumo (que é parte da resenha) com o gênero completo."
        + nota(118) + inep(118),
        "Peça que cada aluno escreva uma resenha curta de um filme, com um parágrafo de síntese e outro de apreciação.",
        "Resenhas em vídeo e em redes sociais (\"booktubers\") influenciam hoje a venda de livros.",
        recsp(118),
        fontes(118)),
    "119": mc(
        "Trecho do conto *A partida de trem*, de Clarice Lispector: Dona Maria Rita, velha bem-vestida e com joias, recebe \"o beijo gelado\" da filha, que vai embora antes de o trem partir. O narrador comenta: \"Chega-se a um certo ponto — e o que foi não importa. Começa uma nova raça. **Uma velha não pode comunicar-se.**\" Senta-se de costas para o caminho; quando a jovem Angela oferece trocar de lugar, ela se perturba e pergunta, ofendida: \"É por causa de mim que a senhorita deseja trocar de lugar?\"\n\nA pergunta: o que o narrador enfatiza?",
        "A velha é deixada sozinha pela filha (beijo \"gelado\"), o narrador diz que \"uma velha não pode comunicar-se\" e, quando alguém se aproxima com gentileza, ela desconfia que é rejeitada. O trecho enfatiza o **sentimento de solidão alimentado pelo processo de envelhecimento**. Resposta **E**.",
        {"A": "As joias mostram a condição social, mas o foco não é vaidade; é o isolamento.",
         "B": "Não há anulação de diferenças sociais na estação.",
         "C": "Angela é gentil; não há incompatibilidade entre as duas. O problema é a solidão da velha, que a faz desconfiar.",
         "D": "O desconforto existe, mas vem da solidão e da sensação de rejeição da velha, não da formalidade do contato."},
        "Releia a frase \"Uma velha não pode comunicar-se\" e o \"beijo gelado\" da filha. O que eles revelam?",
        recs(119),
        [cl(POR, LIT, REPR, "Clarice Lispector: epifania e solidão na velhice"),
         cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Prosa intimista do século XX")],
        "**Objetivo:** interpretar o tema central de um conto intimista.\n\n**O que facilita:** os comentários do narrador sobre a velhice.\n\n**O que dificulta:** C e D descrevem a cena do trem e podem parecer corretas; é preciso ver que a reação da velha nasce da solidão."
        + nota(119) + inep(119),
        "Leia o conto completo com a turma e discuta como a velhice é tratada hoje na família e na sociedade.",
        "O Brasil envelhece rapidamente, e a solidão de idosos é apontada como problema de saúde pública.",
        recsp(119),
        fontes(119)),
    "120": mc(
        "Poema *Esses chopes dourados*, de Joaquim Wanderley: quando a geração do pai batia na do eu lírico, \"a minha achava que era normal\"; quando a geração do eu lírico batia na seguinte, \"ainda não sabia que estava errado\", mas a nova geração já sabia e cresceu odiando a de cima. Hoje \"todas as gerações já sabem de tudo / e é péssimo / ter pertencido à geração do meio / tendo errado quando apanhou [...] e errado quando bateu [...] / e sabendo que apesar de amaldiçoados / éramos todos inocentes\".\n\nA pergunta: em que se sintetiza a angústia do eu lírico?",
        "A geração do meio aceitou apanhar e depois bateu porque isso era visto como **normal**, \"educação\". Só depois soube que era errado. A angústia vem de perceber esses erros que eram aceitos por todos: é a **consciência das imperfeições aceitas na construção do senso comum**. Resposta **B**.",
        {"A": "O poema não diz que as convicções eram passageiras; diz que eram erradas, e que só se soube disso depois.",
         "C": "A revolta é da geração seguinte (\"cresceu odiando\"); a angústia é do eu lírico, da geração do meio.",
         "D": "Não há incerteza sobre o futuro; o foco é o passado.",
         "E": "A crueldade da punição é um tema, mas a angústia está em ter errado sem saber (\"éramos todos inocentes\")."},
        "O eu lírico diz que todos eram \"inocentes\". Por que alguém que bateu se diria inocente?",
        recs(120),
        [cl(POR, LIT, "produção literária e processo social", "Violência na educação e mudança de valores entre gerações"),
         cl(POR, LIT, REPR, "Eu lírico e reflexão sobre o senso comum")],
        "**Objetivo:** interpretar a angústia expressa num poema reflexivo.\n\n**O que facilita:** o poema é narrativo e claro.\n\n**O que dificulta:** é uma das questões mais difíceis da prova (dificílima para o INEP); A e E parecem corretas porque falam de mudança de convicções e de punição."
        + DIVERG_120 + inep(120),
        "Discuta com a turma outros costumes que já foram \"normais\" e hoje são vistos como errados.",
        "A Lei Menino Bernardo (2014) proibiu castigos físicos em crianças e adolescentes no Brasil.",
        recsp(120),
        fontes(120)),
    "121": mc(
        "Trecho de *Antiode*, de João Cabral de Melo Neto (geração de 45): \"Poesia, não será esse / o sentido em que / ainda te escrevo: / flor!\" O poeta recusa a \"flor-virtude\" dos poemas tradicionais e diz: \"**Flor é a palavra / flor**; verso inscrito / no verso\"; \"Flor é o salto / da ave para o voo\"; \"é uma explosão / posta a funcionar, / como uma máquina\".\n\nA pergunta: o sujeito lírico propõe a recriação poética de quê?",
        "O poema afirma \"Flor é a palavra flor\": o objeto é a **palavra**, não a flor real. Depois a compara com várias imagens (o salto da ave, uma explosão, uma máquina, uma jarra de flores), dando-lhe novos sentidos. Ele recria **uma palavra, a partir de imagens com as quais ela pode ser comparada, a fim de assumir novos significados**. Resposta **A**.",
        {"B": "O urinol aparece de passagem (\"disfarçados urinóis\") para criticar a flor como enfeite; não é o objeto recriado.",
         "C": "A ave é uma das imagens de comparação, não o objeto.",
         "D": "A máquina também é só uma comparação.",
         "E": "O tecido é parte da imagem do sono que se rompe; não é o objeto recriado."},
        "Leia o verso \"Flor é a palavra flor\". O que o poeta está redefinindo?",
        recs(121),
        [cl(POR, LIT, ASSOC, "João Cabral: poesia sobre a palavra"),
         cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Geração de 45 e antilirismo")],
        "**Objetivo:** reconhecer o objeto da recriação poética.\n\n**O que facilita:** o verso \"Flor é a palavra flor\" é bem direto (questão facílima para o INEP).\n\n**O que dificulta:** as outras alternativas usam imagens presentes no poema."
        + nota(121) + inep(121),
        "Peça que os alunos escolham uma palavra e escrevam versos comparando-a a três imagens inesperadas.",
        "A obra de João Cabral é leitura obrigatória em vestibulares e continua sendo reeditada.",
        recsp(121),
        fontes(121)),
    "122": mc(
        "Texto da Pró-Sangue (SP): \"Qual é a segurança do sangue?\" Pede que pessoas saudáveis doem; explica que a seleção dos doadores e as normas rígidas tornaram o sangue mais seguro; só pode doar quem não é de risco para doenças transmissíveis. \"Se você acha que sua saúde ou comportamento pode colocar em risco a vida de quem for receber seu sangue, ou tem a real intenção de apenas realizar o teste para o vírus HIV, NÃO DOE SANGUE.\" Lembra a **janela imunológica** (período em que a infecção não aparece nos testes). Fecha: **DA SUA HONESTIDADE DEPENDE A VIDA DE QUEM VAI RECEBER SEU SANGUE.**\n\nA pergunta: qual o objetivo principal das informações?",
        "O texto avisa que os testes não pegam tudo (janela imunológica) e que a segurança depende de o doador ser **honesto** sobre sua saúde. O objetivo principal é **conscientizar o doador de sua corresponsabilidade pela qualidade do sangue**. Resposta **A**.",
        {"B": "Pessoas de grupos de risco são orientadas a **não doar**; a segurança buscada é a de quem recebe.",
         "C": "O texto fala do processo, mas o foco está no papel do doador, não em tranquilizar o público.",
         "D": "Não há menção a dificuldades da coleta.",
         "E": "O primeiro parágrafo incentiva a doação, mas a maior parte do texto trata da responsabilidade do doador."},
        "Leia a frase em letras maiúsculas no final. De quem depende a vida de quem recebe o sangue?",
        recs(122),
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Campanha de doação de sangue: responsabilidade do doador"),
         cl(POR, TXT, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Texto institucional de saúde pública")],
        "**Objetivo:** identificar o objetivo principal de um texto institucional.\n\n**O que facilita:** a frase final em destaque.\n\n**O que dificulta:** E é um objetivo das campanhas de doação em geral, mas não o principal deste texto."
        + nota(122) + inep(122),
        "Convide um profissional do hemocentro para falar sobre doação e sobre a janela imunológica.",
        "Hemocentros brasileiros fazem campanhas frequentes, sobretudo em feriados e nas férias, quando os estoques caem.",
        recsp(122),
        fontes(122)),
    "123": mc(
        "**Texto I**: transcrição de uma entrevista de rádio com uma professora de português, com marcas de fala: \"olha se você parte do princípio… que a língua portuguesa não é só regras gramaticais… não se você se apaixona pela língua que você… já domina\", pausas, repetições, frases cortadas.\n**Texto II**: a mesma entrevista adaptada para a escrita, sem hesitações, com frases completas e pontuação regular.\n\nA pergunta: o que esses textos têm em comum?",
        "Os dois têm a mesma falante (uma professora de português, entrevistada numa rádio) e o mesmo conteúdo. Mesmo o Texto I, falado, segue a norma culta no vocabulário e na concordância; as hesitações são próprias da fala, não erros. Os dois são **amostras do português culto urbano**, um na modalidade oral, outro na escrita. Resposta **E**.",
        {"A": "Hesitações e reformulações só aparecem no Texto I; o II foi limpo delas.",
         "B": "O Texto I não é modelo de regras gramaticais escritas, e os textos não pretendem ensinar regras.",
         "C": "O Texto II foi planejado (é uma reescrita); só o I é espontâneo.",
         "D": "Não há linguagem literária em nenhum dos dois."},
        "Pense em quem fala (uma professora) e onde (rádio, ambiente urbano). Que variedade da língua ela usa nos dois textos?",
        recs(123),
        [cl(POR, ASP, CTX, "Fala e escrita: retextualização e norma culta urbana"),
         cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "Entrevista oral e sua versão escrita")],
        "**Objetivo:** comparar modalidades oral e escrita da língua.\n\n**O que facilita:** os dois textos são curtos e paralelos.\n\n**O que dificulta:** é uma das questões mais difíceis da prova; o aluno tende a achar que a fala, com hesitações, não pode ser \"culta\"."
        + nota(123) + inep(123),
        "Grave uma fala espontânea de um aluno, transcreva-a e peça que a turma a reescreva para a escrita, como no Texto II.",
        "Legendas automáticas e transcrições de áudio por inteligência artificial mostram, na prática, as diferenças entre fala e escrita.",
        recsp(123),
        fontes(123)),
    "124": mc(
        "Crônica *De domingo*, de Luis Fernando Verissimo: duas pessoas discutem a palavra \"**outrossim**\". Uma acha engraçada, \"não é uma palavra de todos os dias\"; a outra diz que só usa no domingo. Começam a classificar palavras por dia da semana: \"Palavra de segunda-feira é 'óbice'\", \"'Ônus'\", \"'Desiderato'\", \"'Resquício' é de domingo\"... No fim: \"Não é qualquer um que usa 'outrossim'\".\n\nA pergunta: o que esse uso de palavras promove?",
        "\"Outrossim\", \"óbice\", \"ônus\", \"desiderato\" são palavras **formais**, de documentos e textos oficiais. Discutir em que dia da semana usá-las, numa conversa banal, é absurdo e engraçado. O uso promove o **tom humorístico, ocasionado pela ocorrência de palavras empregadas em contextos formais**. Resposta **B**.",
        {"A": "Os dias da semana não marcam o tempo da história; são a brincadeira com as palavras.",
         "C": "As palavras não são regionais; são formais.",
         "D": "Os interlocutores conhecem as palavras e brincam com elas; não há distanciamento.",
         "E": "Ninguém desconhece as palavras; a discussão é sobre o uso."},
        "Em que tipo de texto você encontraria \"outrossim\" e \"óbice\"? Faz sentido discuti-los numa conversa de domingo?",
        recs(124),
        [cl(POR, ASP, CTX, "Grau de formalidade e efeito de humor"),
         cl(POR, LIT, REPR, "Crônica humorística de Verissimo")],
        "**Objetivo:** reconhecer o efeito de humor gerado pela seleção lexical.\n\n**O que facilita:** é um texto conhecido pelo humor.\n\n**O que dificulta:** A pega os dias da semana ao pé da letra."
        + nota(124) + inep(124),
        "Peça que a turma faça a lista das suas próprias \"palavras de domingo\" e \"palavras de segunda-feira\" e explique a escolha.",
        "O \"juridiquês\" (linguagem difícil de documentos jurídicos) é alvo de campanhas de linguagem simples em órgãos públicos.",
        recsp(124),
        fontes(124)),
    "125": mc(
        "Poema *Receita*, de José Saramago: \"Tome-se um poeta não cansado, / Uma nuvem de sonho e uma flor, / Três gotas de tristeza, um tom dourado, / Uma veia sangrando de pavor. / Quando a massa já ferve e se retorce / Deita-se a luz dum corpo de mulher, / Duma pitada de morte se reforce, / Que um amor de poeta assim requer.\"\n\nA pergunta: por que o texto mistura gêneros?",
        "O poema usa a forma de uma receita: verbos de comando (\"Tome-se\", \"Deita-se\", \"se reforce\"), quantidades (\"três gotas\", \"uma pitada\") e etapas (\"Quando a massa já ferve\"). Isso **introduz procedimentos prescritivos (próprios de quem dá instruções) na composição do poema**. Resposta **A**.",
        {"B": "O texto não explica as etapas de uma receita real; os \"ingredientes\" são sentimentos e imagens.",
         "C": "Os temas (amor, tristeza, morte) são do poema; o que vem da receita é a **forma**, não os temas.",
         "D": "A organização em versos e rimas é do poema; sozinha, não explica a mistura.",
         "E": "Linguagem figurada é típica da poesia; não explica a mistura com a receita."},
        "Quais palavras do poema você encontraria num livro de culinária?",
        recs(125),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Intergenericidade: poema em forma de receita"),
         cl(POR, LIT, ASSOC, "Saramago poeta: forma prescritiva no lirismo")],
        "**Objetivo:** reconhecer a mistura de gêneros (intergenericidade).\n\n**O que facilita:** o título já anuncia a receita.\n\n**O que dificulta:** C troca forma por tema; D e E descrevem só o poema."
        + nota(125) + inep(125),
        "Peça que os alunos escrevam uma \"receita\" de um sentimento (amizade, saudade) em versos.",
        "José Saramago, único autor de língua portuguesa com Nobel de Literatura, escreveu também poesia antes dos romances que o consagraram.",
        recsp(125),
        fontes(125)),
}

salvar(PROVA, F)

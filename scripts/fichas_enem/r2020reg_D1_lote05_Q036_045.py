#!/usr/bin/env python3
"""ENEM 2020, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 36 a 45."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_regular_D1_CD1"
LP, EF = "Língua Portuguesa", "Educação Física"
TXT = "Estudo do texto"
MOD = "modos de organização da composição textual"
LIT = "Estudo do texto literário"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
PSOC = "produção literária e processo social"
EXPR = "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção"
NAC = "processos de formação literária e de formação nacional"
COSMO = "relações entre a dialética cosmopolitismo/localismo e a produção literária nacional"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
PDV = "formas de apresentação de diferentes pontos de vista"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
FUN = "Funções da linguagem e comunicação (complemento)"
PC = "Estudo das práticas corporais"
DIG = "Estudo dos gêneros digitais"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2020/primeiro-dia/{s}/"
AG = "https://agenciabrasil.ebc.com.br/educacao/noticia/2021-01/inep-corrige-duas-respostas-do-gabarito-oficial-do-enem"

SLUG = {
    36: "de-acordo-com-o-texto-podemos-identificar-uma-abordagem-das-lutas-nas-aulas-de-educacao-fisica",
    37: "com-base-no-conceito-apresentado-no-texto-saude-e-consequencia",
    38: "nesse-texto-busca-se-seduzir-o-leitor-por-meio-da-exploracao-de-uma-voz",
    39: "no-hino-bandeira-descricao-e-um-recurso-utilizado-para-exaltar-o-simbolo-nacional-na-medida-em",
    40: "ficcao-modernista-explorou-tipos-humanos-em-situacao-de-conflito-social",
    41: "nessa-peticao-da-pitoresca-personagem-romance-de-lima-barreto-o-uso-da-norma-padrao",
    42: "pela-sua-interatividade-os-exergames-apresentam-se-como-possibilidade-pra-estimular-oa",
    43: "o-texto-permite-o-desnudamento-da-sociedade-ao-relacionar",
    44: "nessa-campanha-publicitaria-imagem-da-familia-e-o-texto-verbal-unem-se-para-reforcar-ideia-de",
    45: "tematizacao-de-curitiba-e-frequente-na-obra-de-daltol-trevisan-no-fragmento-relacao",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
# páginas da Plataforma Assaad que a busca associou a cada questão
ASS = {36: "https://plataformaassaad.com.br/?p=11559", 38: "https://plataformaassaad.com.br/?p=11574",
       40: "https://plataformaassaad.com.br/?p=11582",
       44: "https://plataformaassaad.com.br/questao-44-caderno-azul-do-enem-2020/",
       45: "https://plataformaassaad.com.br/?p=11955"}
for k, u in ASS.items():
    novo(f"ass{k}", f"Questão {k}: resolução comentada (Plataforma Assaad)", u, "comentario")
AG36 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/educacao-fisica/14-enem-2020-luta-pratica-corporal-imprevisivel-caracterizada-por-determinado-estado-de-contato-proposital-que.php"
novo("agatha36", "Questão 36: resolução comentada (Projeto Agatha Edu)", AG36, "comentario")
novo("agbr", "Inep corrige duas respostas do gabarito oficial do Enem (Agência Brasil, jan. 2021)", AG, "artigo")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + ((ASS[k],) if k in ASS else ()) + tuple(extra)


F = {
    "36": mc(
        "O texto define **luta**: prática corporal imprevisível, com **contato proposital**, em que duas ou mais pessoas se enfrentam trocando ações de ataque e defesa, **regida por regras**, com o objetivo de atingir um alvo móvel: o oponente.\n\nA pergunta: de acordo com o texto, o professor aborda as lutas quando propõe o quê?",
        "A alternativa precisa ter os elementos da definição: enfrentamento corporal (contato), **intenção** (proposital) e **regras**. É o **combate corporal intencional com ações regulamentadas entre os oponentes**. Resposta **D**.",
        {"A": "Contato intenso sozinho não basta; faltam a intenção de enfrentar e as regras.",
         "B": "Agressão física não é luta: luta tem regras e respeito ao oponente.",
         "C": "Se o vencedor é conhecido antes, falta a imprevisibilidade da definição; seria uma coreografia.",
         "E": "Resolver conflitos com regras é uma situação social, não o enfrentamento corporal que define a luta."},
        "Faça um checklist com a definição (contato + intenção + regras + oponente) e veja qual alternativa marca tudo.",
        [rec("desc36", "correta", "Descomplica"), rec("agatha36", "C", "Projeto Agatha Edu")],
        [cl(EF, PC, "as lutas", "Definição de luta: contato intencional, imprevisível e regrado"),
         cl(EF, PC, "práticas corporais e autonomia", "Ensino das lutas na escola")],
        "**Objetivo:** aplicar uma definição conceitual a uma situação de aula.\n\n**O que facilita:** a definição está toda no texto.\n\n**O que dificulta:** A e B têm parte da definição (contato), mas não toda.\n\n**Dados do INEP:** habilidade H11 de Linguagens; dificuldade fácil (nota equivalente 539).",
        "Proponha jogos de oposição simples (tirar o prendedor do colega, empurrar para fora de um círculo) e discuta com a turma quais regras transformam a disputa em luta e não em briga.",
        "Lutas olímpicas como judô e boxe deram medalhas ao Brasil nos Jogos de Paris 2024, o que aumenta o interesse pelas modalidades.",
        recp("desc36", "agatha36"),
        fontes(36, AG36)),
    "37": mc(
        "O texto apresenta o **conceito ampliado de saúde**, formulado na VIII Conferência Nacional de Saúde (1986). A figura (semicírculos) põe no centro idade, sexo e fatores hereditários; em volta, o estilo de vida dos indivíduos; depois, as redes sociais e comunitárias; depois, as condições de vida e de trabalho (educação, ambiente de trabalho, produção de alimentos, desemprego, água e esgoto, serviços de saúde, habitação); e, por fora de tudo, as **condições socioeconômicas, culturais e ambientais gerais**.\n\nA pergunta: com base nesse conceito, a saúde é consequência direta de quê?",
        "A figura mostra que a saúde depende de muitas camadas, e todas estão dentro das condições gerais da sociedade (economia, cultura, ambiente). Ou seja, a saúde resulta da **forma de organização social**. Resposta **E**.",
        {"A": "O estilo de vida é só uma das camadas, e está cercado por todas as outras.",
         "B": "Emprego (desemprego) é um dos fatores, não o único.",
         "C": "Habitação é um dos fatores, não o único.",
         "D": "Educação é um dos fatores, não o único."},
        "Quando as alternativas listam itens que aparecem na figura um a um, a resposta costuma ser a que **engloba todos**.",
        [rec("desc37", "correta", "Descomplica")],
        [cl(EF, PC, "exercício físico e saúde", "Conceito ampliado de saúde e determinantes sociais"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Leitura de diagrama em camadas")],
        "**Objetivo:** interpretar um conceito de saúde apresentado em texto e diagrama.\n\n**O que facilita:** o diagrama deixa visível que as condições gerais envolvem tudo.\n\n**O que dificulta:** cada alternativa errada é um fator real do diagrama; quem não lê o conjunto escolhe um deles.\n\n**Dados do INEP:** habilidade H10 de Linguagens; dificuldade mediana (nota equivalente 618).",
        "Peça que os alunos localizem no diagrama fatores do próprio bairro (saneamento, posto de saúde, emprego) e discutam como cada um afeta a saúde de quem mora lá.",
        "A VIII Conferência Nacional de Saúde deu base à criação do SUS na Constituição de 1988; o saneamento básico ainda falta para parte da população brasileira.",
        recp("desc37"),
        fontes(37)),
    "38": mc(
        "O relato de viagem \"nas curvas da Nacional 222, em Portugal\" conta a chegada ao Porto: \"Que linda a '**antiga, muy nobre, sempre leal e invicta**' cidade do Porto!\". Diz que os portuenses (tripeiros) têm orgulho da cidade, \"apelidada de Invicta, nunca foi invadida\", e valorizam \"a melhor estrada para se dirigir do mundo\", a Nacional 222. Conta a viagem gelada, com paradas a cada 10 km.\n\nA pergunta: o texto seduz o leitor explorando uma voz externa sobre a **identidade histórica** do povo português. Que trecho mostra isso?",
        "O trecho entre aspas \"antiga, muy nobre, sempre leal e invicta\" é o **título histórico** da cidade do Porto: uma voz de fora do narrador (a tradição portuguesa) que resume a história da cidade (nunca invadida, leal). É a citação que traz a identidade histórica. Resposta **A**.",
        {"B": "\"Encantei-me, diriam eles\" imita o jeito português de falar, mas fala de paisagens, não de identidade histórica.",
         "C": "Aqui é o próprio narrador que comenta o orgulho dos tripeiros, sem citar voz externa.",
         "D": "A citação \"a melhor estrada para se dirigir do mundo\" é uma voz externa, mas sobre uma estrada, não sobre a história do povo.",
         "E": "A data da Revolução dos Cravos é um dado histórico, mas dita pelo narrador, sem voz externa."},
        "A pergunta tem duas condições: **voz externa** (citação, aspas) e **identidade histórica**. Só uma alternativa cumpre as duas.",
        [rec("desc38", "correta", "Descomplica"), rec("ass38", "B", "Plataforma Assaad")],
        [cl(LP, ARG, PDV, "Citação do título histórico do Porto num relato de viagem"),
         cl(LP, FUN, "Intertextualidade", "Voz externa marcada por aspas")],
        "**Objetivo:** reconhecer um procedimento argumentativo (citação de voz externa) num relato de viagem.\n\n**O que facilita:** as aspas marcam as vozes externas.\n\n**O que dificulta:** há três trechos com aspas (A, B, D); é preciso cruzar com \"identidade histórica\". Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H24 de Linguagens; dificuldade dificílima (nota equivalente 707).",
        "Peça que os alunos sublinhem todas as aspas do texto e anotem de quem é cada voz e sobre o que ela fala.",
        "Relatos de viagem em blogs e redes sociais usam o mesmo recurso: citar o que os moradores dizem do lugar para criar autoridade e encanto.",
        recp("desc38", "ass38"),
        fontes(38)),
    "39": mc(
        "O fragmento do \"Hino à Bandeira\" (Olavo Bilac e Francisco Braga) diz que a bandeira retrata \"este céu de puríssimo azul\", \"a verdura sem par destas matas\" e \"o esplendor do Cruzeiro do Sul\"; chama-a de \"vulto sagrado\" e \"pavilhão da justiça e do amor\".\n\nA pergunta: a descrição exalta o símbolo nacional na medida em que faz o quê?",
        "A descrição percorre os **elementos** da bandeira (o azul do céu, o verde das matas, as estrelas do Cruzeiro do Sul) e os qualifica com adjetivos de elogio (\"puríssimo\", \"sem par\", \"esplendor\"). Ela **valoriza os seus elementos**. Resposta **C**.",
        {"A": "Há uma menção ao futuro (\"há de ser\"), mas não é a descrição que faz isso.",
         "B": "A união dos cidadãos não é o que a descrição destaca.",
         "D": "\"Sagrado\" aparece, mas a descrição se apoia em cores, matas e estrelas, não em termos religiosos.",
         "E": "O hino não conta a história da bandeira."},
        "Ao analisar uma descrição, olhe os **adjetivos**: eles mostram se o objeto está sendo elogiado ou criticado.",
        [rec("desc39", "correta", "Descomplica")],
        [cl(LP, TXT, MOD, "Sequência descritiva que exalta os elementos da bandeira"),
         cl(LP, LIT, NAC, "Hino à Bandeira: exaltação dos símbolos nacionais")],
        "**Objetivo:** reconhecer a função da descrição num texto de exaltação.\n\n**O que facilita:** os adjetivos elogiosos estão em todos os versos.\n\n**O que dificulta:** pouco; D atrai quem nota a palavra \"sagrado\".\n\n**Dados do INEP:** habilidade H3 de Linguagens; dificuldade fácil (nota equivalente 528).",
        "Mostre a bandeira e peça que a turma ligue cada verso a uma parte dela (azul, verde, estrelas).",
        "A Lei 5.700/1971 regula o uso dos símbolos nacionais; o uso da bandeira em manifestações políticas recentes reacendeu o debate sobre seu significado.",
        recp("desc39"),
        fontes(39)),
    "40": mc(
        "No trecho de *Os ratos*, de Dyonélio Machado, o diretor responde em público a Naziazeno, que pediu dinheiro: \"O senhor pensa que eu tenho alguma fábrica de dinheiro?\", olhando para todos como quem se explica; \"Quando seu filho esteve doente, eu o ajudei como pude. Não me peça mais nada\". **Todos sorriem**, há risos. O diretor é bem barbeado, de camisa limpa e fala educada. Alguns olham para o chão. Naziazeno só espera que ele lhe dê as costas.\n\nA pergunta: o conflito social do fragmento revela o quê?",
        "Naziazeno, pobre e endividado, é humilhado diante de todos e não reage: abaixa a cabeça e espera o chefe se virar. A pobreza o coloca numa posição de submissão e vergonha. É a **sujeição moral amplificada pela pobreza**. Resposta **A**.",
        {"B": "O trecho mostra a situação de uma pessoa, não uma crise econômica que se espalha pelas cidades.",
         "C": "Há diálogo (o diretor fala, e ele mesmo já ajudou antes); o problema é a humilhação, não a falta de conversa.",
         "D": "A boa educação do diretor é descrita com ironia; o fragmento não trata de perspicácia intelectual.",
         "E": "Comunismo e integralismo são citados como assunto da conversa interrompida, não como a causa da tensão."},
        "Olhe a reação do personagem humilhado: **ele espera, calado**. A submissão dele é o centro da cena.",
        [rec("desc40", "correta", "Descomplica"), rec("ass40", "E", "Plataforma Assaad")],
        [cl(LP, LIT, PSOC, "Os ratos: pobreza e humilhação no romance de 30"),
         cl(LP, LIT, EXPR, "Cena de humilhação pública e contraste de caracterização")],
        "**Objetivo:** reconhecer o conflito social representado num romance modernista.\n\n**O que facilita:** a fala do diretor e os risos dos presentes.\n\n**O que dificulta:** a menção a comunismo e integralismo atrai para E; o vocabulário (*escanhoado*, *causeuse*, *glabro*) é difícil. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H18 de Linguagens; dificuldade dificílima (nota equivalente 682).",
        "Leia a cena em voz alta, com uma dupla fazendo diretor e Naziazeno, e peça que a turma descreva o que cada um sente.",
        "O endividamento das famílias brasileiras é tema constante de pesquisas (como a da CNC) e lembra a situação de Naziazeno, que passa o romance atrás de dinheiro para pagar o leite.",
        recp("desc40", "ass40"),
        fontes(40)),
    "41": mc(
        "No trecho de *Triste fim de Policarpo Quaresma*, de Lima Barreto, o personagem escreve um **requerimento ao Congresso Nacional**: como a língua portuguesa é \"emprestada\" ao Brasil e os gramáticos vivem em polêmicas, ele pede que o **tupi-guarani** seja decretado língua oficial do povo brasileiro. O texto é escrito em linguagem formal, com estrutura de petição (\"usando do direito que lhe confere a Constituição, vem pedir que...\").\n\nA pergunta: o uso da norma-padrão nessa petição se justifica por quê?",
        "Um pedido oficial ao Congresso exige linguagem formal. O registro escolhido combina com **quem fala, para quem e em que situação**: um cidadão que se dirige a uma instituição do Estado. A norma-padrão se justifica pela **situação social de enunciação representada**. Resposta **A**.",
        {"B": "A divergência entre gramáticos é um argumento da petição, não o motivo de ela usar a norma-padrão.",
         "C": "A pouca valorização das línguas indígenas é o tema do pedido, não a razão do registro formal.",
         "D": "Há ironia no romance (pedir o tupi em português castiço), mas o uso da norma-padrão se explica pelo gênero petição.",
         "E": "\"Tentativa de solicitação\" descreve o objetivo, mas é a situação formal (instituição, gênero oficial) que exige a norma-padrão."},
        "Registro (formal ou informal) depende da **situação**: quem fala, com quem, em que gênero. Petição a um órgão público = formal.",
        [rec("desc41", "correta", "Descomplica")],
        [cl(LP, ASP, REG, "Registro formal adequado ao gênero petição"),
         cl(LP, LIT, PSOC, "Policarpo Quaresma e o nacionalismo ingênuo do personagem")],
        "**Objetivo:** relacionar a escolha da norma-padrão à situação de comunicação.\n\n**O que facilita:** a estrutura típica de requerimento.\n\n**O que dificulta:** D é atraente para quem conhece a ironia do romance; B e C trazem temas do próprio texto. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H26 de Linguagens; dificuldade dificílima (nota equivalente 682).",
        "Peça que a turma reescreva o pedido de Policarpo como mensagem de rede social e compare: o que muda quando a situação muda?",
        "O Brasil tem leis municipais que cooficializam línguas indígenas (como em São Gabriel da Cachoeira, AM); a ONU declarou 2022-2032 a Década Internacional das Línguas Indígenas.",
        recp("desc41"),
        fontes(41)),
    "42": mc(
        "O texto explica que os **exergames** (videogames ativos, controlados pelo movimento do corpo) passaram a ser vistos como ferramenta para um estilo de vida menos sedentário, com efeitos positivos na saúde: podem contribuir para atividade física moderada e reduzir o isolamento social. Por outro lado, não substituem a prática real e não motivam a prática permanente a longo prazo.\n\nA pergunta: pela sua interatividade, os exergames podem estimular o quê?",
        "O texto diz que os exergames fazem o corpo se mexer e contribuem para atividade física moderada, com efeitos positivos na saúde. Eles estimulam a **exercitação física, promovendo a saúde**. Resposta **A**.",
        {"B": "Exercícios \"sistemáticos\" exigem regularidade; o texto diz justamente que os exergames não garantem a prática permanente.",
         "C": "\"Ao longo da vida\" contraria o texto: eles não motivam a prática a longo prazo.",
         "D": "Jogar por comandos do videogame vale para qualquer jogo; o diferencial do exergame é o movimento do corpo.",
         "E": "O texto diz que eles **reduzem** o isolamento, não que aumentam o individualismo."},
        "O texto traz prós e contras. A alternativa certa fica com o **pró** sem esquecer os contras (por isso B e C caem).",
        [rec("desc42", "correta", "Descomplica")],
        [cl(EF, PC, "exercício físico e saúde", "Exergames e atividade física moderada"),
         cl(LP, DIG, "a função social das novas tecnologias", "Videogames ativos como ferramenta contra o sedentarismo")],
        "**Objetivo:** identificar a contribuição de uma tecnologia para a prática corporal, considerando seus limites.\n\n**O que facilita:** o texto diz claramente os efeitos positivos.\n\n**O que dificulta:** B e C parecem positivas, mas contradizem a parte final do texto.\n\n**Dados do INEP:** habilidade H10 de Linguagens; dificuldade fácil (nota equivalente 559).",
        "Se possível, faça uma aula com um exergame de dança e compare, com a turma, o cansaço depois do jogo e depois de uma atividade real.",
        "Jogos de realidade aumentada que fazem as pessoas caminharem e aplicativos de exercício com pontuação seguem a mesma lógica dos exergames.",
        recp("desc42"),
        fontes(42)),
    "43": mc(
        "O texto conta que a faculdade britânica de medicina St. George usou um software para escolher quem seria entrevistado. Ao reproduzir a forma como os funcionários escolhiam, o programa eliminou 60 de 2 000 candidatos **só por causa do sexo ou da origem racial** (deduzidos pelo sobrenome e local de nascimento). Anos depois, um estudo mostrou que buscas no Google com nomes comuns entre negros nos EUA aumentavam em até 25% a chance de anúncios oferecerem **checagem de antecedentes criminais**.\n\nA pergunta: o texto desnuda a sociedade ao relacionar as tecnologias de informação e comunicação com o quê?",
        "Os dois exemplos mostram programas que **reproduzem a discriminação** humana (de gênero e de raça). A tecnologia revela o **preconceito** da sociedade. Resposta **D**.",
        {"A": "A agilidade foi o motivo de usar o software, mas o texto mostra o problema dele: a discriminação.",
         "B": "O passar dos anos aparece (1988 e 25 anos depois) para mostrar que o problema continua, não como tema.",
         "C": "O texto não discute a linguagem em si. Essa letra constou por engano no gabarito divulgado e foi corrigida pelo Inep (veja a análise).",
         "E": "A educação aparece só no cenário (faculdade); não é o que a tecnologia revela."},
        "Pergunte: **o que** os dois exemplos têm em comum? Em ambos, pessoas são prejudicadas por raça ou gênero.",
        [rec("desc43", "correta", "Descomplica"), rec("agbr", "analise", "Agência Brasil")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Algoritmos que reproduzem preconceito de raça e gênero"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Exemplos que sustentam a crítica à suposta neutralidade da tecnologia")],
        "**Objetivo:** reconhecer a crítica social feita num texto sobre tecnologia.\n\n**O que facilita:** os exemplos são explícitos (sexo, origem racial).\n\n**O que dificulta:** quase nada; pela nota do INEP, foi a questão mais fácil do 1º dia.\n\n**Polêmica do gabarito:** segundo a Agência Brasil, o gabarito divulgado em janeiro de 2021 trazia C (\"linguagem\"); o Inep corrigiu para D (\"preconceito\"), no mesmo dia em que corrigiu a questão 5 de inglês. O gabarito oficial usado aqui é **D**.\n\n**Dados do INEP:** habilidade H29 de Linguagens; dificuldade classificada como \"para não zerar\" (nota equivalente 444).",
        "Discuta com a turma o conceito de viés algorítmico: se um programa aprende com decisões humanas preconceituosas, o que ele vai reproduzir?",
        "O debate sobre vieses em inteligência artificial e reconhecimento facial (com mais erros para pessoas negras) é atual, e a regulação da IA está em discussão no Brasil e no mundo.",
        recp("desc43", "agbr"),
        fontes(43, AG)),
    "44": mc(
        "A campanha \"Adoção, lição de amor\" mostra uma família sorridente: pai, mãe e cinco filhos, com legendas como \"André, adotado aos 15 anos\", \"Rodrigo, adotado aos 13 anos\", \"Francisco, adotado aos 8 anos\", \"Bruno, ganhou novos irmãos a partir dos 3 anos\" e, para os pais, \"adotou aos 29 anos\" e \"adotou aos 27 anos\". O texto: \"Adoção. Pra encontrar a sua verdadeira família, não existe idade.\"\n\nA pergunta: imagem e texto se unem para reforçar qual ideia?",
        "As legendas mostram filhos adotados já crescidos (8, 13, 15 anos) numa família feliz, e a frase diz que \"não existe idade\". A campanha reforça que **a adoção tardia é muito positiva**. Resposta **B**.",
        {"A": "A família é feliz, mas a felicidade é a prova da tese; a campanha não compara famílias que adotam com as que não adotam.",
         "C": "A campanha combate justamente a preferência por bebês, mas não afirma que as famílias preferem bebês; ela promove o contrário.",
         "D": "Não se fala em facilidade; fala-se em valor.",
         "E": "Ser companheiro é algo que a foto sugere, mas o foco do texto é a idade."},
        "Junte as duas partes: o que as **legendas** destacam (idades) e o que a **frase** diz (\"não existe idade\").",
        [rec("desc44", "correta", "Descomplica"), rec("ass44", "A", "Plataforma Assaad")],
        [cl(LP, FUN, "Linguagem verbal e não verbal", "Legendas com idades e slogan sobre adoção tardia"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Campanha de incentivo à adoção de crianças maiores")],
        "**Objetivo:** relacionar imagem e texto numa campanha publicitária.\n\n**O que facilita:** o slogan explícito e as idades nas legendas.\n\n**O que dificulta:** A, porque a família é visivelmente feliz.\n\n**Dados do INEP:** habilidade H21 de Linguagens; dificuldade fácil (nota equivalente 522).",
        "Mostre dados do Sistema Nacional de Adoção (SNA) sobre o perfil das crianças disponíveis e o perfil procurado pelos pretendentes; discuta a diferença.",
        "O Conselho Nacional de Justiça divulga regularmente que a maioria das crianças e adolescentes aptos à adoção tem mais idade que o perfil desejado pela maioria dos pretendentes.",
        recp("desc44", "ass44"),
        fontes(44)),
    "45": mc(
        "No trecho de *Em busca de Curitiba perdida*, Dalton Trevisan \"viaja\" por uma Curitiba de detalhes estranhos e decadentes: as conferências positivistas, o tocador de realejo que parou de tocar quando o macaquinho morreu, os bombeiros atrás de \"incêndio que ninguém não viu\", o cachorro-quente no Buraco do Tatu, a Ponte Preta \"sem rio por baixo\". E diz: \"Curitiba **sem pinheiro ou céu azul**, pelo que vosmecê é (província, cárcere, lar), esta Curitiba, e não a outra **para inglês ver**, com amor eu viajo\".\n\nA pergunta: como é o olhar do narrador sobre o espaço urbano?",
        "O narrador recusa a Curitiba de cartão-postal (\"sem pinheiro ou céu azul\", \"não a outra para inglês ver\") e prefere a cidade dos pequenos fracassos e absurdos. É um olhar **marcado pela negatividade, que busca desconstruir as representações habituais da cidade**. Resposta **B**.",
        {"A": "O narrador diz que viaja \"com amor\"; o olhar não é sem afeto.",
         "C": "Não há reflexão sobre urbanização nem sobre falta de identidade cultural; a cidade tem identidade forte (província, cárcere, lar).",
         "D": "O narrador não está encantado com a simplicidade; e cita elementos de valor histórico (conferências positivistas, Ponte Preta) com ironia.",
         "E": "O \"viajo\" é afetivo, de quem conhece a cidade por dentro; não é o olhar distante de um estrangeiro."},
        "Procure o que o narrador **recusa**: \"sem pinheiro ou céu azul\", \"não a outra para inglês ver\". O olhar se define por essa recusa.",
        [rec("desc45", "correta", "Descomplica"), rec("ass45", "A", "Plataforma Assaad")],
        [cl(LP, LIT, REP, "Curitiba de Dalton Trevisan: recusa da cidade-cartão-postal"),
         cl(LP, LIT, COSMO, "O local visto pelo avesso na prosa de Trevisan")],
        "**Objetivo:** caracterizar o ponto de vista do narrador sobre o espaço urbano.\n\n**O que facilita:** a expressão \"para inglês ver\" e a negação dos símbolos da cidade.\n\n**O que dificulta:** o \"com amor\" no fim parece contradizer \"negatividade\"; o aluno precisa entender que é um amor crítico. Pela nota do INEP, foi uma das questões mais difíceis do 1º dia.\n\n**Dados do INEP:** habilidade H15 de Linguagens; dificuldade classificada como impossível (nota equivalente 740).",
        "Peça que os alunos escrevam um parágrafo sobre a própria cidade \"sem cartão-postal\": só com lugares e personagens que turista nenhum visitaria.",
        "Dalton Trevisan, o \"Vampiro de Curitiba\", morreu em dezembro de 2024, aos 99 anos.",
        recp("desc45", "ass45"),
        fontes(45)),
}

salvar(PROVA, F)

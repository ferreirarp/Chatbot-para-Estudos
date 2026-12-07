#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D1_CD1"
LP = "Língua Portuguesa"
TXT = "Estudo do texto"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
DIG = "Estudo dos gêneros digitais"
GRAM = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
SOC = "Sociologia: conceitos e temas (complemento)"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/1dia/enem2022_1dia.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2022 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    6: "nesse-texto-de-opiniao-marcas-linguisticas-revelam-uma-situacao-distensa-e-de-pouca-formalidade",
    7: "os-dois-textos-abordam-tematica-de-animais-de-rua-porem-em-relacao-ao-texto-o-texto-ii",
    8: "ao-divulgar-adaptacao-jogo-para-questoes-relativas-acoes-e-habilidades-de-mulheres-notaveis",
    9: "para-convencer-o-publico-alvo-sobre-necessidade-de-um-transito-mais-seguro-essa-peca-publicitaria",
    11: "o-texto-revela-que-quando-sociedade-promove-o-desenvolvimento-de-uma-nova-tecnica-o-que-mais-imp",
    12: "nesse-texto-o-uso-da-norma-padrao-defendido-por-um-dos-personagens-torna-se-inadequado-em-razao",
    13: "ao-analisarem-correlacao-entre-os-habitos-e-o-perfil-socioeconomico-dos-usuarios-da-internet-no-br",
    14: "o-texto-ii-exemplifica-o-que-se-afirma-no-texto-na-medida-em-que-defende-ideia-de-que-escolh",
    15: "considerando-se-funcao-social-dos-posts-essa-imagem-evidencia-apropriacao-de-outro-genero-com-o",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
ASS9 = "https://plataformaassaad.com.br/questao-09-caderno-azul-do-enem-2022-linguagens/"
novo("ass9", "Questão 9 de Linguagens: resolução comentada (Plataforma Assaad)", ASS9, "comentario")
novo("portal_transito", "ENEM 2022: trânsito é tema de questão do exame (Portal do Trânsito)", "https://www.portaldotransito.com.br/noticias/conscientizacao/comportamento/enem-2022-transito-e-tema-de-questao-do-exame/?noamp=mobile", "artigo")
novo("lei_seca", "Lei Seca (no Brasil, Lei nº 11.705/2008)", "https://pt.wikipedia.org/wiki/Lei_Seca", "wikipedia")
novo("direito_autoral", "Direito autoral", "https://pt.wikipedia.org/wiki/Direito_autoral", "wikipedia")
novo("colocacao", "Colocação pronominal (próclise, mesóclise e ênclise)", "https://pt.wikipedia.org/wiki/Coloca%C3%A7%C3%A3o_pronominal", "wikipedia")
novo("preconceito_ling", "Preconceito linguístico", "https://pt.wikipedia.org/wiki/Preconceito_lingu%C3%ADstico", "wikipedia")
novo("exclusao_digital", "Exclusão digital", "https://pt.wikipedia.org/wiki/Exclus%C3%A3o_digital", "wikipedia")
novo("desig_digital", "Desigualdade digital global", "https://pt.wikipedia.org/wiki/Desigualdade_digital_global", "wikipedia")
novo("negro_termo", "Negro (termo)", "https://pt.wikipedia.org/wiki/Negro_(termo)", "wikipedia")
novo("ling_inclusiva", "Linguagem inclusiva", "https://pt.wikipedia.org/wiki/Linguagem_inclusiva", "wikipedia")


def fontes(n, *extra):
    f = [DESC.format(s=SLUG[n])] if n in SLUG else []
    return tuple(f) + tuple(extra) + (OBJ,)


F = {
    "6": mc(
        "Na crônica \"Urgência emocional\", Martha Medeiros diz que, se tudo é para ontem, \"se a vida **engata uma primeira e sai em disparada**\", acabamos querendo que o amor também se resolva num segundo: temos pressa de ouvir \"eu te amo\" e de definir se somos namorados, ficantes, casados. Ela lembra que esquecemos a palavra \"paciência\" e fecha: o amor \"não pode ser mastigado e engolido com emergência\", é \"uma refeição que pode durar uma vida\".\n\nA pergunta: que marca linguística mostra que a situação é descontraída e pouco formal?",
        "O que dá o tom informal é a linguagem figurada tirada do **dia a dia**: a vida que \"engata uma primeira e sai em disparada\" é uma imagem de quem dirige carro, próxima da fala cotidiana. Esse **emprego de metáforas** coloquiais aproxima a autora do leitor, como numa conversa. Resposta **E**.",
        {"A": "Impessoalidade é marca de **formalidade** (textos científicos, oficiais). E o texto nem é impessoal: usa a 1ª pessoa do plural (\"caímos\", \"temos pressa\", \"esquecemos\").",
         "B": "A urgência é o **assunto** do texto, não uma marca de linguagem informal. Falar de pressa não torna o texto descontraído.",
         "C": "A repetição de \"se...\" é um recurso de construção do argumento (acumula condições), comum também em textos formais.",
         "D": "\"Uma refeição que pode durar uma vida\" é metáfora, não exagero (hipérbole). E a questão pede a marca de informalidade, que vem do jeito coloquial das imagens."},
        "Pergunte: a alternativa fala do **assunto** do texto ou do **jeito de escrever**? Questões sobre formalidade pedem o jeito de escrever (vocabulário, imagens, pessoa do discurso).",
        [rec("desc6", "correta", "Descomplica")],
        [cl(LP, ASP, CTX, "Grau de formalidade: metáforas coloquiais numa crônica"),
         cl(LP, GRAM, "Semântica e sentido das palavras", "Metáfora × hipérbole")],
        "**Objetivo:** relacionar marcas linguísticas ao grau de formalidade do texto.\n\n**O que facilita:** a metáfora do carro é bem coloquial e está citada na alternativa.\n\n**O que dificulta:** B e C citam trechos reais do texto; quem não separa tema de recurso linguístico erra. D confunde metáfora e hipérbole.\n\n**Dados do INEP:** habilidade H25 de Linguagens; dificuldade mediana (nota equivalente 574).",
        "Peça que os alunos reescrevam o primeiro período em linguagem formal, sem metáforas (\"Considerando a aceleração do ritmo de vida...\"). Comparem as duas versões e listem o que mudou: pessoa do discurso, imagens, vocabulário.",
        "Crônicas de comportamento, como as de Martha Medeiros, circulam hoje sobretudo em blogs e redes sociais, onde o tom de conversa com o leitor é a regra.",
        recp("obj"),
        fontes(6)),
    "7": mc(
        "**Texto I:** cartaz de uma feira de adoção de cães e gatos: um cachorro e um gato abraçados, a frase \"Ei... me leve para sua casa!!!\", a placa \"Adote um animal de rua\" e a lista de documentos para adotar (\"E muito amor!!\").\n\n**Texto II:** a história do Delegado, um cão de Lavras (MG) que **ninguém nunca prendeu**. Ele conhecia a cidade inteira, sabia de quem fugir e de quem se aproximar, e virou **cão comunitário**. \"Nunca se soube por que escolheu a rua, talvez lhe tenham feito mal dentro de quatro paredes.\" Velho e com câncer, desapareceu.\n\nA pergunta: em relação ao Texto I, o que faz o Texto II?\n\n*Observação: no banco de dados, o texto das alternativas A a D está deslocado (cada linha começa com o fim da alternativa anterior). As alternativas corretas são: A) problematiza a necessidade de adoção de animais sem lar; B) valida a troca afetiva entre os pets adotados e seus donos; C) reforça a importância da campanha de adoção de animais; D) exalta a natureza amigável de cães e de gatos; E) promove a campanha de adoção de animais.*",
        "O Texto I parte da ideia de que o lugar do animal de rua é **dentro de uma casa**. O Texto II mostra outro caminho: um cão que viveu bem na rua, cuidado pela comunidade, e que talvez tenha **escolhido** a rua porque sofreu \"dentro de quatro paredes\". Assim, o Texto II **problematiza** (põe em discussão) a ideia de que todo animal de rua precisa ser adotado. Resposta **A**.",
        {"B": "O Texto II não fala de animal adotado nem de dono: o Delegado nunca teve casa.",
         "C": "Quem defende a campanha de adoção é o Texto I. O Texto II não a reforça; mostra uma alternativa a ela.",
         "D": "O Delegado não é apresentado como amigável com todos: ele fugia de quem precisava fugir. E o texto fala de um cão, não de gatos.",
         "E": "Promover a adoção é o objetivo do **Texto I** (o cartaz). A pergunta pede o que o Texto II faz de diferente."},
        "Em questões que comparam dois textos (\"em relação ao Texto I, o Texto II...\"), descarte primeiro as alternativas que descrevem o **Texto I**. Depois procure o que o segundo acrescenta ou contesta.",
        [rec("desc7", "correta", "Descomplica")],
        [cl(LP, TXT, LEIT, "Comparação entre cartaz de adoção e relato sobre cão comunitário"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Adoção × cão comunitário: dois olhares sobre o animal de rua")],
        "**Objetivo:** comparar dois textos de gêneros diferentes sobre o mesmo tema e perceber a diferença de ponto de vista.\n\n**O que facilita:** o cartaz é claro e o relato tem a frase-chave \"talvez lhe tenham feito mal dentro de quatro paredes\".\n\n**O que dificulta:** quatro alternativas falam bem da adoção; o aluno tende a achar que os dois textos defendem a mesma coisa. \"Problematiza\" pode ser lido, por engano, como \"critica\".\n\n**Dados do INEP:** habilidade H22 de Linguagens; dificuldade difícil (nota equivalente 664).",
        "Explique o verbo **problematizar** (transformar algo em questão para discussão, não necessariamente ser contra). Depois divida a turma: metade defende a adoção, metade o modelo de cão comunitário, usando argumentos dos dois textos.",
        "Vários municípios brasileiros têm leis que reconhecem o cão comunitário, cuidado por moradores de um bairro, como alternativa ao recolhimento. O tema aparece em debates sobre bem-estar animal.",
        recp("obj"),
        fontes(7)),
    "8": mc(
        "A notícia conta que uma designer polonesa criou o **Who's She?** (\"Quem é ela?\"), versão do jogo Cara a Cara em que os personagens são **28 mulheres notáveis** (Frida Kahlo, Malala, a astronauta Valentina Tereshkova, a aviadora Amelia Earhart). Em vez de perguntar sobre a aparência (\"É ruivo? Usa chapéu?\"), o jogador pergunta sobre os **feitos** delas: ganhou um Nobel? Fez alguma descoberta? Cada personagem tem um cartão com fatos sobre sua vida. A campanha de financiamento, com meta de 17 mil dólares, já tinha arrecadado quase 350 mil.\n\nA pergunta: ao divulgar o jogo, o que o texto busca?",
        "O destaque da notícia é a troca de perguntas sobre aparência por perguntas sobre **conquistas de mulheres reais**, de várias profissões, países e idades. Jogando, a pessoa aprende sobre o papel das mulheres na história e na sociedade. Isso **contribui para a formação cidadã dos jogadores**. Resposta **A**.",
        {"B": "É a armadilha mais forte. O jogo deixa de lado perguntas sobre aparência, mas o texto não fala de beleza ou elegância nem combate esses modelos; o foco é fazer conhecer os **feitos** das mulheres.",
         "C": "O valor maior acelera a entrega do jogo, mas isso é detalhe da campanha, não o objetivo do texto. Não há estímulo à competição entre compradores.",
         "D": "A campanha de arrecadação aparece no fim como informação, mas a notícia fala do jogo e de sua proposta, não de técnicas de arrecadação.",
         "E": "As mulheres são da história **e** da atualidade; o conhecimento buscado é sobre a vida delas, não sobre jogos \"dos tempos atuais\"."},
        "Ao ler uma notícia sobre um produto, pergunte: **o que o produto tem de novo?** Aqui a novidade é perguntar sobre conquistas, e não sobre aparência. A finalidade sai daí.",
        [rec("desc8", "correta", "Descomplica")],
        [cl(LP, TXT, LEIT, "Notícia sobre jogo de tabuleiro com mulheres notáveis"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Finalidade de uma notícia de divulgação")],
        "**Objetivo:** reconhecer a finalidade de um texto de divulgação.\n\n**O que facilita:** o texto contrasta explicitamente perguntas sobre aparência e sobre feitos.\n\n**O que dificulta:** foi uma das questões mais difíceis da prova. B usa o contraste com a aparência de forma enganosa, e D se apoia na parte final, sobre a arrecadação.\n\n**Dados do INEP:** habilidade H23 de Linguagens; dificuldade \"impossível\", a faixa mais alta da escala (nota equivalente 734).",
        "Proponha que a turma monte cartões de um \"Quem é ela?\" brasileiro, com mulheres como Carolina Maria de Jesus, Bertha Lutz, Marta e Nise da Silveira, escrevendo perguntas só sobre conquistas.",
        "Projetos de financiamento coletivo e jogos educativos sobre mulheres na ciência e na história se multiplicaram; o Dia Internacional das Mulheres e Meninas na Ciência (11 de fevereiro) é ocasião frequente de campanhas.",
        recp("obj"),
        fontes(8)),
    "9": mc(
        "A peça do Detran do Espírito Santo mostra uma **mulher cobrindo o rosto com as mãos**, com a palavra **\"Arrependimento\"**. Ao lado, sobre o asfalto: \"Causar um acidente é algo que você **leva pro resto da vida**. Não beba se for dirigir.\"\n\nA pergunta: para convencer o público sobre um trânsito mais seguro, a peça apela para o quê?",
        "A peça fala com o motorista que pode **causar** um acidente e mostra o que ele sentiria depois: arrependimento para o resto da vida. O apelo é ao **sentimento de culpa provocado no condutor causador de acidentes**. Resposta **A**.",
        {"B": "A mulher da imagem é apresentada como quem **causou** o acidente (\"Arrependimento\", \"causar um acidente\"), não como vítima.",
         "C": "Não há menção a fiscalização ou autoridades; o pedido é dirigido ao próprio motorista.",
         "D": "A peça não fala de punição, multa ou prisão. O \"castigo\" mostrado é interior: o remorso.",
         "E": "A perda de parentes não aparece. O sofrimento mostrado é o de quem causou o acidente, não o de quem perdeu alguém."},
        "Em campanhas, veja **com quem** a peça fala (\"você\") e **que emoção** ela mostra. Aqui: fala com o motorista e mostra arrependimento.",
        [rec("ass9", "correta", "Plataforma Assaad"), rec("lei_seca", "analise"), rec("desc9", "B", "Descomplica")],
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Campanha de trânsito: apelo à culpa"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Imagem e palavra-chave reforçando o apelo emocional")],
        "**Objetivo:** identificar a estratégia persuasiva de uma campanha publicitária.\n\n**O que facilita:** a palavra \"Arrependimento\" escrita sobre a imagem.\n\n**O que dificulta:** quase nada; foi das questões mais fáceis da prova. B e E atraem quem imagina que a mulher é vítima.\n\n**Dados do INEP:** habilidade H24 de Linguagens; dificuldade na faixa \"para não zerar\" (nota equivalente 420).",
        "Mostre outras campanhas de trânsito e classifique o apelo de cada uma: medo, culpa, humor, dados, punição. Peça que a turma crie uma peça para o próprio bairro escolhendo um desses apelos.",
        "A Lei Seca (Lei nº 11.705/2008) adotou tolerância zero para álcool ao volante; o movimento Maio Amarelo faz campanhas anuais pela redução de mortes no trânsito.",
        recp("lei_seca", "portal_transito", "obj"),
        fontes(9, ASS9)),
    "10": mc(
        "O texto reúne duas opiniões sobre arte e tecnologia. **Leo Cunha** diz que as novas tecnologias ampliam a criação e, mais ainda, a **divulgação**: é imensa a capacidade de reproduzir, multiplicar e compartilhar obras. \"Ao mesmo tempo, ganham dimensão os dilemas envolvidos com a questão da **autoria**, dos **direitos autorais**, da **reprodução e intervenção não autorizadas**.\" A professora **Yacy-Ara Froner** lembra que computadores, internet, vídeo etc. são apenas **suportes** para a imaginação do artista, não um fim em si.\n\nA pergunta: segundo os autores, o que a expansão de possibilidades promovida pela internet pode pôr em risco?",
        "O risco está na fala de Leo Cunha: com tanta cópia e compartilhamento, ficam ameaçados a autoria e os direitos autorais, já que as obras podem ser reproduzidas ou alteradas sem autorização. Ou seja, fica em risco a **proteção da produção estética**. Resposta **C**.",
        {"A": "O texto não fala do sucesso dos artistas; a ampliação da divulgação até poderia favorecê-lo.",
         "B": "Froner diz que os suportes são apenas meios; ela não fala em risco à valorização deles, e sim alerta para não tratá-los como fim.",
         "D": "A distribuição é justamente o que a internet **amplia** (\"as alternativas são ainda mais evidentes\"). Não está em risco.",
         "E": "O compartilhamento é o que cresce com a internet; o problema é o que ele provoca nos direitos de autor."},
        "Procure no texto a expressão que introduz o lado negativo: \"**Ao mesmo tempo**, ganham dimensão os dilemas...\". O risco está logo depois.",
        [rec("direito_autoral", "correta")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Internet, reprodução de obras e direitos autorais"),
         cl(LP, TXT, LEIT, "Reportagem de divulgação com citação de especialistas")],
        "**Objetivo:** localizar no texto o risco apontado pelos especialistas.\n\n**O que facilita:** a lista \"autoria, direitos autorais, reprodução e intervenção não autorizadas\".\n\n**O que dificulta:** a alternativa certa usa uma expressão genérica (\"proteção da produção estética\") que precisa ser ligada a \"direitos autorais\"; D e E usam palavras do texto, mas para coisas que crescem, não que correm risco.\n\n**Dados do INEP:** habilidade H28 de Linguagens; dificuldade difícil (nota equivalente 625).\n\n**Pesquisa:** não achamos resolução comentada desta questão nas buscas; a resposta foi conferida duas vezes, pelo trecho de Leo Cunha e pela eliminação das demais alternativas, e bate com o gabarito oficial.",
        "Discuta com a turma: quando você posta um meme com a foto de outra pessoa ou uma música de fundo, está usando obra de alguém? Apresente a Lei de Direitos Autorais (Lei nº 9.610/1998) e as licenças Creative Commons.",
        "A arte gerada por inteligência artificial reacendeu o debate sobre autoria e direitos autorais: artistas processam empresas que treinaram modelos com obras sem autorização.",
        recp("direito_autoral", "obj"),
        fontes(10)),
    "11": mc(
        "No trecho de *Não contem com o fim do livro*, Umberto Eco diz que toda nova técnica se apresenta como **única** e como se fosse **varrer tudo o que veio antes**, dispensando qualquer aprendizagem e transformando em analfabetos quem a rejeitar. Mas, diz ele, \"é o contrário que acontece\": cada nova técnica **exige uma longa iniciação numa nova linguagem**, ainda mais longa porque nossa mente foi formada pelas linguagens anteriores.\n\nA pergunta: o que mais impacta os usuários de uma nova técnica?",
        "A tese do autor vem depois de \"na realidade, é o contrário que acontece\": a nova técnica pede uma **longa iniciação** numa nova linguagem, e nossos hábitos antigos tornam esse aprendizado ainda mais demorado. O que mais impacta é a **dificuldade na apropriação da nova linguagem**. Resposta **A**.",
        {"B": "A técnica se pretende \"orgulhosa e única\", mas isso é a **pretensão** dela, que o autor critica, não o impacto real sobre o usuário.",
         "C": "O autor diz que viu muitas mudanças na vida, mas o texto não trata da frequência delas, e sim do que cada uma exige do usuário.",
         "D": "É a ilusão que o texto desmonta. A técnica \"quer\" varrer o que veio antes, mas na prática os conhecimentos prévios continuam pesando (e até atrasam o aprendizado).",
         "E": "É o contrário: o autor fala em iniciação **longa**."},
        "Quando o texto apresenta uma ideia e depois diz \"na realidade, é o contrário\", a tese do autor é a segunda parte. As alternativas que repetem a primeira parte são armadilhas.",
        [rec("desc11", "correta", "Descomplica")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Contra-argumentação: a promessa da nova técnica × a realidade"),
         cl(LP, DIG, "a função social das novas tecnologias", "Aprendizagem de novas tecnologias e linguagens")],
        "**Objetivo:** identificar a tese de um texto argumentativo construído por oposição.\n\n**O que facilita:** a virada \"Ao passo que, na realidade, é o contrário que acontece\".\n\n**O que dificulta:** o primeiro parágrafo é longo e cheio de ideias que o autor vai negar; D e B aproveitam isso.\n\n**Dados do INEP:** habilidade H29 de Linguagens; dificuldade fácil (nota equivalente 516).",
        "Peça que os alunos contem como um avô ou avó aprendeu a usar o celular: o que foi difícil? Relacione com a ideia de que hábitos antigos (o espírito \"formatado\") tornam o aprendizado mais longo.",
        "A chegada de ferramentas de inteligência artificial repetiu o discurso de que \"tudo vai mudar de uma vez\"; o texto de Eco ajuda a pensar que toda tecnologia nova exige aprendizado.",
        recp("obj"),
        fontes(11)),
    "12": mc(
        "Na crônica \"Papos\", de Luis Fernando Verissimo, dois amigos conversam. Um começa: \"Me disseram...\" e o outro corrige: \"Disseram-me\". A cada frase vem nova correção da **colocação do pronome** (\"digo-te\", \"lhe digo\"). O primeiro se irrita, ameaça (\"Mato-o. Mato-lhe. Mato você. Matar-lhe-ei-te\") e encerra: \"Falo como todo mundo fala. **O importante é me entenderem.** Ou entenderem-me?\"\n\nA pergunta: por que o uso da norma-padrão defendido por um dos personagens se torna inadequado?",
        "É um **papo** entre conhecidos, uma conversa informal. Nessa situação, exigir as regras da norma-padrão é deslocado: as correções atrapalham a conversa e geram irritação. A inadequação vem do **contexto de comunicação em que a conversa se dá**. Resposta **B**.",
        {"A": "Nada no texto indica diferença de idade entre os personagens.",
         "C": "Os dois acabam sendo grosseiros, mas a grosseria é **consequência** das correções fora de hora, não a causa da inadequação.",
         "D": "O texto não diz que um estudou mais que o outro; o que corrige não é apresentado como mais escolarizado.",
         "E": "A palavra \"elitismo\" aparece na fala irritada de um personagem, mas o texto não informa nível social de ninguém."},
        "Adequação linguística depende da **situação**: quem fala, com quem, onde e para quê. O título (\"Papos\") já indica uma conversa informal.",
        [rec("colocacao", "enunciado"), rec("preconceito_ling", "correta"), rec("desc12", "analise", "Descomplica")],
        [cl(LP, ASP, CTX, "Adequação da norma-padrão a uma conversa informal"),
         cl(LP, GRAM, "Concordância, regência e colocação", "Colocação pronominal: próclise e ênclise")],
        "**Objetivo:** reconhecer que a adequação linguística depende do contexto.\n\n**O que facilita:** o humor da crônica deixa claro que as correções estão fora de lugar.\n\n**O que dificulta:** a palavra \"elitismo\" pode puxar para E; a grosseria entre os dois, para C.\n\n**Dados do INEP:** habilidade H27 de Linguagens; dificuldade fácil (nota equivalente 556).",
        "Encene a crônica com dois alunos. Depois mostre que \"Me disseram\" (próclise no início da frase) é comum no português brasileiro falado e aparece em escritores consagrados. Discuta onde a ênclise seria esperada (um texto oficial, por exemplo).",
        "O debate sobre preconceito linguístico e variedades do português segue vivo nas redes sociais, onde correções de \"erros\" alheios viram motivo de briga, como na crônica.",
        recp("colocacao", "preconceito_ling", "obj"),
        fontes(12)),
    "13": mc(
        "Um estudo do Ipea mostra que o acesso à internet depende de **escolaridade, letramento digital e renda**. Os mais escolarizados são os que mais acessam e acumulam práticas na rede. A falta de acesso **repete as exclusões** que já existem no Brasil (analfabetos, menos escolarizados, negros, indígenas, desempregados). Conclusão: \"a internet, se não produz diretamente a exclusão, **certamente a reproduz**\", já que quem mais acessa são os mais jovens, escolarizados, bem pagos, homens e brancos.\n\nA pergunta: ao analisarem a relação entre hábitos e perfil socioeconômico, o que fazem os pesquisadores?",
        "Existe a ideia de que a internet é para todos e democratiza a informação. Os dados mostram outra coisa: quem já era excluído continua excluído também na rede. Os pesquisadores **questionam a crença de que o acesso à informação é igualitário e democrático**. Resposta **B**.",
        {"A": "O texto não propõe solução, muito menos o desenvolvimento econômico.",
         "C": "O uso comercial da rede não é mencionado. A exclusão vem de desigualdades anteriores (escolaridade, renda, raça).",
         "D": "É o contrário: os pesquisadores **confirmam** a ligação entre escolaridade e acesso.",
         "E": "Não há proposta de políticas públicas no trecho; ele descreve e interpreta dados."},
        "Textos que apresentam dados costumam **descrever** e **interpretar**. Desconfie de alternativas que atribuem ao texto uma **proposta** (A, E) que ele não faz.",
        [rec("exclusao_digital", "correta"), rec("desc13", "analise", "Descomplica")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Exclusão digital como reprodução de desigualdades"),
         cl("Sociologia", SOC, "Desigualdade e estratificação social", "Acesso à internet por escolaridade, renda e raça")],
        "**Objetivo:** identificar a conclusão de um texto de divulgação de pesquisa.\n\n**O que facilita:** a frase final é explícita (\"se não produz... certamente a reproduz\").\n\n**O que dificulta:** E soa como uma boa ideia e é coerente com o tema, mas o texto não a propõe.\n\n**Dados do INEP:** habilidade H30 de Linguagens; dificuldade mediana (nota equivalente 570).",
        "Faça um levantamento na turma: quem tem internet em casa, por qual aparelho, com qual qualidade? Compare com dados da pesquisa TIC Domicílios e discuta a diferença entre \"ter acesso\" e \"saber usar\".",
        "Durante o ensino remoto da pandemia, a exclusão digital ficou evidente: milhões de estudantes não tinham internet ou equipamento adequado para acompanhar as aulas.",
        recp("exclusao_digital", "desig_digital", "obj"),
        fontes(13)),
    "14": mc(
        "**Texto I** (José Luiz Fiorin): a língua não é só uma lista de nomes para uma realidade pronta; **ela classifica a realidade**, e o vocabulário **condensa as experiências de um povo**.\n\n**Texto II** (El País): as expressões coloquiais ainda estão impregnadas de **discriminação contra os negros**, como \"dia negro\", \"lado negro\", \"ovelha negra\" e \"magia negra\".\n\nA pergunta: o Texto II exemplifica o Texto I ao mostrar que as escolhas de palavras resultam de quê?",
        "Se o vocabulário guarda a experiência de um povo (Texto I), ele guarda também **seus preconceitos**. As expressões do Texto II ligam \"negro\" a coisas ruins porque nasceram numa sociedade marcada pela escravidão e pelo racismo. As escolhas lexicais resultam de um **processo de incorporação de preconceitos recorrentes na história de uma sociedade**. Resposta **D**.",
        {"A": "Trata o vocabulário como neutro (\"diferentes possibilidades\" para dizer as coisas), o que apaga justamente a carga discriminatória que o Texto II denuncia.",
         "B": "As expressões citadas não nomeiam realidades novas; são antigas e carregam história.",
         "C": "Fala em \"acervo do idioma\" de forma genérica e não menciona o essencial: a discriminação.",
         "E": "As expressões não são objetivas; são carregadas de valor negativo."},
        "Quando a pergunta pede a ligação entre dois textos, ache a palavra que os une. Aqui: \"experiências de um povo\" (Texto I) + \"discriminação\" (Texto II) = **preconceito incorporado à língua**.",
        [rec("negro_termo", "correta"), rec("desc14", "analise", "Descomplica")],
        [cl(LP, ASP, CTX, "Seleção lexical e racismo em expressões cotidianas"),
         cl(LP, GRAM, "Semântica e sentido das palavras", "Carga negativa de expressões com a palavra negro")],
        "**Objetivo:** relacionar uma tese sobre língua (Texto I) a um exemplo concreto (Texto II).\n\n**O que facilita:** o Texto II diz explicitamente \"discriminação\"; só a alternativa D fala em preconceito.\n\n**O que dificulta:** o vocabulário técnico do Texto I.\n\n**Dados do INEP:** habilidade H22 de Linguagens; dificuldade facílima (nota equivalente 468).",
        "Peça que a turma liste expressões do dia a dia com carga racista (\"denegrir\", \"a coisa tá preta\", \"cabelo ruim\") e proponha formas alternativas. Discuta por que mudar palavras não resolve o racismo sozinho, mas ajuda a torná-lo visível.",
        "Órgãos públicos e empresas lançaram guias de linguagem antirracista nos últimos anos; a injúria racial foi equiparada ao crime de racismo pela Lei nº 14.532/2023.",
        recp("negro_termo", "ling_inclusiva", "obj"),
        fontes(14)),
    "15": mc(
        "O post do Senado Federal no Facebook imita um **outdoor** iluminado por refletores. Nele está escrito, em letras grandes, \"QUANTO CUSTOU?\" e, embaixo: \"Proposta obriga órgão público a divulgar gasto com anúncio na própria peça publicitária. Qual sua opinião?\"\n\nA pergunta: considerando a função social dos posts, a imagem se apropria de outro gênero (o outdoor) com que objetivo?",
        "O post usa a cara de um outdoor (um anúncio de rua) para **divulgar um projeto de lei** que aumenta a transparência: os anúncios de órgãos públicos teriam de informar quanto custaram. E ainda pede a opinião do leitor. O objetivo é **divulgar o projeto sobre transparência da administração pública**. Resposta **B**.",
        {"A": "O post não ensina a fazer campanhas; informa uma proposta sobre o **custo** delas.",
         "C": "O controle dos gastos caberia aos órgãos públicos, que teriam de informar os valores. O cidadão é convidado a opinar, não responsabilizado.",
         "D": "Perguntar a opinião não é entregar ao contribuinte a gestão de projetos de lei; quem vota as leis é o Congresso.",
         "E": "O post divulga uma **proposta** que ainda está em discussão; ele não garante nada."},
        "Quando um gênero imita outro (post que parece outdoor), pergunte: o que o texto **informa**? A forma emprestada serve para chamar atenção para esse conteúdo.",
        [rec("desc15", "correta", "Descomplica")],
        [cl(LP, DIG, "os recursos linguísticos e os gêneros digitais", "Post institucional que imita outdoor"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Intergenericidade: divulgação de projeto de lei")],
        "**Objetivo:** reconhecer a função social de um post que se apropria da forma de outro gênero.\n\n**O que facilita:** o texto diz \"Proposta obriga...\", ou seja, trata de um projeto.\n\n**O que dificulta:** E parece correta para quem confunde a proposta com seu efeito; C e D distorcem a pergunta \"Qual sua opinião?\".\n\n**Dados do INEP:** habilidade H4 de Linguagens; dificuldade mediana (nota equivalente 597).",
        "Peça que os alunos procurem no portal e-Cidadania do Senado um projeto em consulta pública e criem um post no mesmo formato, imitando outro gênero (cartaz, placa, embalagem).",
        "A Lei de Acesso à Informação (Lei nº 12.527/2011) e os portais da transparência permitem que qualquer cidadão consulte gastos públicos, inclusive com publicidade.",
        recp("obj"),
        fontes(15)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 56 a 65."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D1_CD1"
GEO, HIS, FIL, SOC = "Geografia", "História", "Filosofia", "Sociologia"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2023/enem-dia-1-prova-azul-05-11-2023-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2023"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/1dia/enem2023_1dia.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2023 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    56: "charge-ilustra-um-anseio-presente-na-sociedade-contemporanea-que-se-caracteriza-pela",
    57: "reflexao-sobre-o-perdao-apresentada-no-texto-encontra-fundamento-nas",
    58: "mudancas-culturais-mencionadas-no-texto-caracterizam-se-pela-presenca-de",
    59: "o-processo-social-relatado-indica-formacao-de-uma-etiqueta-que-tem-como-principio",
    60: "o-texto-apresenta-tipos-de-conduta-sujeitos-punicao-conforme-previsto-na-lei-maria-da-penha-porq",
    61: "o-texto-critica-mudanca-tecnologica-em-razao-da-seguinte-consequencia",
    62: "os-atos-de-competicao-citados-tem-suas-origens-historicas-vinculadas-um-contexto-de",
    63: "o-desenvolvimento-processo-artistico-descrito-no-texto-foi-possivel-peloa",
    64: "o-discurso-da-lider-indigena-explicita-um-problema-global-relacionado-aoa",
    65: "transformacoes-pelas-quais-passaram-sociedades-ocidentais-e-que-possibilitaram-o",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in range(56, 66):
    novo(f"pol{n}", f"Questão {n}, caderno azul: gabarito e resolução (Poliedro)", POL.format(n=n), "comentario")
novo("laerte", "Laerte (cartunista)", "https://pt.wikipedia.org/wiki/Laerte", "wikipedia")
novo("ricoeur", "Paul Ricœur", "https://pt.wikipedia.org/wiki/Paul_Ricoeur", "wikipedia")
novo("festa_santana", "Festa de Sant'Ana de Caicó", "https://pt.wikipedia.org/wiki/Festa_de_Sant'Ana_de_Caic%C3%B3", "wikipedia")
novo("proc_civ", "O processo civilizador, de Norbert Elias", "https://pt.wikipedia.org/wiki/O_Processo_Civilizat%C3%B3rio", "wikipedia")
novo("viol_mulher", "Violência contra a mulher no Brasil", "https://pt.wikipedia.org/wiki/Viol%C3%AAncia_contra_a_mulher_no_Brasil", "wikipedia")
novo("viol_dom", "Violência doméstica no Brasil", "https://pt.wikipedia.org/wiki/Viol%C3%AAncia_dom%C3%A9stica_no_Brasil", "wikipedia")
novo("ia_trabalho", "Impacto da inteligência artificial no local de trabalho", "https://pt.wikipedia.org/wiki/Impacto_da_intelig%C3%AAncia_artificial_no_local_de_trabalho", "wikipedia")
novo("etica_ia", "Ética na inteligência artificial", "https://pt.wikipedia.org/wiki/%C3%89tica_na_intelig%C3%AAncia_artificial", "wikipedia")
novo("divisao_coreia", "Divisão da Coreia", "https://pt.wikipedia.org/wiki/Divis%C3%A3o_da_Coreia", "wikipedia")
novo("dmz", "Zona Desmilitarizada da Coreia", "https://pt.wikipedia.org/wiki/Zona_Desmilitarizada_da_Coreia", "wikipedia")
novo("barroco_mineiro", "Barroco mineiro", "https://pt.wikipedia.org/wiki/Barroco_mineiro", "wikipedia")
novo("n_sra_o", "Igreja de Nossa Senhora do Ó (Sabará), exemplo de chinesices", "https://pt.wikipedia.org/wiki/Igreja_de_Nossa_Senhora_do_%C3%93_(Sabar%C3%A1)", "wikipedia")
novo("surui", "Suruí de Rondônia (povo de Txai Suruí)", "https://pt.wikipedia.org/wiki/Suru%C3%AD_de_Rond%C3%B4nia", "wikipedia")
novo("masp", "Museu de Arte de São Paulo (MASP)", "https://pt.wikipedia.org/wiki/Museu_de_Arte_de_S%C3%A3o_Paulo", "wikipedia")
novo("casa_vidro", "Casa de Vidro, de Lina Bo Bardi", "https://pt.wikipedia.org/wiki/Casa_de_Vidro_(S%C3%A3o_Paulo)", "wikipedia")


def fontes(n):
    return (DESC.format(s=SLUG[n]), POL.format(n=n), OBJ)


F = {
    "56": mc(
        "Na tirinha de **Laerte**, uma mulher segura uma lâmpada mágica e diz: \"**Eu queria poder.**\" O gênio da lâmpada oferece superpoderes: \"Força? Visão de raio X? Telecinese? Telepatia?\". Ela responde: \"**Poder político.**\"\n\nA pergunta: que anseio da sociedade contemporânea a charge ilustra?",
        "O humor está no mal-entendido: o gênio pensa em poderes fantásticos, mas ela quer algo bem real, **poder político**, isto é, poder de **decidir** sobre os rumos da sociedade. O anseio é a **participação em ações decisórias**. Resposta **C**.",
        {"A": "Não há revolta na tirinha. Ela faz um pedido calmo e claro.",
         "B": "A lâmpada mágica lembra desejos pessoais, mas ela recusa os superpoderes individuais e pede poder político, que é coletivo.",
         "D": "É o oposto: querer poder político é querer **sair** da passividade.",
         "E": "Não há partido nem interesse partidário na tirinha."},
        "Em charges, a graça costuma estar na **quebra de expectativa** (o gênio espera um pedido e recebe outro). O pedido inesperado é a mensagem.",
        [rec("laerte", "analise"), rec("desc56", "correta", "Descomplica"), rec("obj", "B", "Curso Objetivo")],
        [cl(SOC, SOCC, "Poder, Estado e cidadania", "Desejo de participação política"),
         cl(SOC, SOCC, "Gênero e sexualidade", "Mulher reivindicando poder político")],
        "**Objetivo:** interpretar uma charge sobre participação política.\n\n**O que facilita:** o último quadrinho é direto (\"Poder político\").\n\n**O que dificulta:** quase nada; B atrai quem associa lâmpada mágica a desejos pessoais.\n\n**Dados do INEP:** habilidade H24 de Ciências Humanas; dificuldade fácil (nota equivalente 565).",
        "Discuta: a personagem é uma mulher; por que isso importa? Mostre dados sobre a presença de mulheres na Câmara e no Senado e a lei de cotas de candidaturas femininas. Peça que a turma liste formas de participação política além do voto (conselhos, grêmio, audiências públicas).",
        "Apesar das cotas de candidaturas, as mulheres seguem sub-representadas no Congresso brasileiro em relação à sua parcela no eleitorado. O tema volta a cada eleição.",
        recp("laerte", "obj"),
        fontes(56)),
    "57": mc(
        "Paul Ricoeur escreve: quem pede perdão \"**deve estar pronto a escutar uma palavra de recusa**\". Entrar no perdão é aceitar a possibilidade do imperdoável. \"**Perdão pedido não é perdão a que se tem direito.**\" É por essas reservas que a grandeza do perdão aparece.\n\nA pergunta: em que se fundamenta essa reflexão sobre o perdão?",
        "O perdão, para Ricoeur, acontece **entre pessoas**: uma pede, a outra decide. Ninguém tem \"direito\" ao perdão, porque quem foi ofendido é **livre** para conceder ou recusar. A reflexão se fundamenta em **relações interpessoais mediadas pela autonomia dos indivíduos**. Resposta **E**.",
        {"A": "A recusa é possível, mas o texto não diz que ela nasce do desejo de poder.",
         "B": "Não há referência a Deus. A decisão é de quem foi ofendido.",
         "C": "Não há predestinação: a decisão é livre e pode ir para os dois lados.",
         "D": "O texto não fala de conhecimento empírico (vindo da experiência sensível) como base da decisão."},
        "Quando um texto diz que algo **não é um direito** e pode ser **recusado**, ele está falando de **liberdade** e **autonomia** de quem decide.",
        [rec("ricoeur", "analise"), rec("desc57", "correta", "Descomplica"), rec("obj", "B", "Curso Objetivo")],
        [cl(FIL, FILC, "Ética e moral", "O perdão como relação livre entre pessoas"),
         cl(FIL, FILC, "Filosofia contemporânea", "Paul Ricoeur e o imperdoável")],
        "**Objetivo:** identificar o fundamento ético de uma reflexão filosófica.\n\n**O que facilita:** a frase \"perdão pedido não é perdão a que se tem direito\".\n\n**O que dificulta:** o tema perdão pode levar quem lê rápido para B (associação religiosa).\n\n**Dados do INEP:** habilidade H23 de Ciências Humanas; dificuldade fácil (nota equivalente 576).",
        "Discuta com a turma: pedir desculpas obriga o outro a desculpar? Use situações do cotidiano escolar e depois amplie para o perdão em contextos históricos (comissões da verdade, pedidos de perdão de Estados).",
        "Pedidos públicos de desculpas de Estados e instituições, por crimes como a escravidão ou ditaduras, reabrem o debate de Ricoeur: o perdão pode ser exigido ou só concedido livremente pelas vítimas?",
        recp("ricoeur"),
        fontes(57)),
    "58": mc(
        "O texto do IPHAN conta a história da **Cavalgada de Sant'Ana**, em Caicó (RN). Entre 1950 e 1970, agricultores que vinham à cidade **a cavalo, de jegue ou mula** para as feiras se juntavam em cavalgada até a catedral para louvar a padroeira e **benzer os animais**. Por volta de 1970, com a chegada do **automóvel**, o costume acabou. Em **2002**, um grupo de caicoenses e a associação dos vaqueiros **retomaram** a cavalgada, que hoje atrai gente da zona rural, da cidade, de cidades vizinhas e amantes de vaquejada.\n\nA pergunta: o que caracteriza essas mudanças culturais?",
        "A devoção a Sant'Ana continua no centro, mas a prática mudou: antes era uma necessidade (o animal era o transporte), depois sumiu com o carro e voltou como **tradição recriada**, com público urbano e ligação com a vaquejada. Há **elementos tradicionais e modernos em torno de uma crença religiosa**. Resposta **A**.",
        {"B": "Não há ordem do papa. As mudanças vieram do transporte e de uma iniciativa da comunidade.",
         "C": "A cavalgada não foi criada por uma cerimônia do clero; nasceu dos próprios agricultores.",
         "D": "Nenhuma autoridade da Igreja impôs a prática.",
         "E": "Não há determinação da paróquia nem discursos filosóficos no texto."},
        "Quatro alternativas falam de ordem, imposição ou determinação da Igreja. Se o texto não cita nenhuma ordem, todas caem juntas.",
        [rec("festa_santana", "correta"), rec("desc58", "analise", "Descomplica"), rec("pol58", "D", "Poliedro")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Tradição e modernidade numa festa religiosa do Seridó"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Festa de Sant'Ana de Caicó como patrimônio imaterial")],
        "**Objetivo:** reconhecer a convivência entre tradição e modernidade em manifestações culturais.\n\n**O que facilita:** o texto descreve claramente o fim e a retomada da cavalgada.\n\n**O que dificulta:** quase nada; as erradas inventam ordens da Igreja.\n\n**Dados do INEP:** habilidade H2 de Ciências Humanas; dificuldade fácil (nota equivalente 529).",
        "Peça que os alunos pesquisem uma festa tradicional da sua cidade: como era antes, o que mudou, quem participa hoje. Discuta se uma tradição \"retomada\" continua sendo tradição.",
        "A Festa de Sant'Ana de Caicó é registrada pelo IPHAN como patrimônio imaterial do Brasil e é realizada há mais de dois séculos e meio.",
        recp("festa_santana"),
        fontes(58)),
    "59": mc(
        "Norbert Elias, em *O processo civilizador*, conta que, a partir do século XVI, **nas classes mais altas**, o **garfo** passou a ser usado para comer. Chegou à França com Henrique III, vindo de Veneza. Os cortesãos foram **ridicularizados** por essa maneira \"afetada\" e derrubavam metade da comida. No século XVII o garfo ainda era **artigo de luxo, de prata ou ouro**.\n\nA pergunta: que princípio orienta essa etiqueta?",
        "O garfo começou nas **cortes**, feito de **metais preciosos**, como **artigo de luxo**. Usá-lo era sinal de pertencer à elite e de se diferenciar dos outros. A etiqueta tem como princípio a **distinção das classes sociais**. Resposta **A**.",
        {"B": "Hoje associamos o garfo à higiene, mas o texto não fala disso. Destaca o luxo e o uso restrito às classes altas.",
         "C": "O garfo veio da Itália, mas o texto não diz que se queria exaltar a cultura mediterrânea.",
         "D": "O garfo era **novidade** na época moderna, não uma tradição medieval.",
         "E": "Garfos de ouro e prata eram objetos de luxo, não produtos manufaturados em massa."},
        "Para Norbert Elias, boas maneiras nascem nas **cortes** e servem para **marcar quem é da elite**. Viu \"classes altas\" + \"artigo de luxo\", pense em distinção social.",
        [rec("proc_civ", "correta"), rec("desc59", "analise", "Descomplica"), rec("obj", "B", "Curso Objetivo")],
        [cl(SOC, SOCC, "Desigualdade e estratificação social", "Etiqueta à mesa como marca de distinção social"),
         cl(HIS, HISC, "Idade Moderna", "Cortes europeias e o processo civilizador")],
        "**Objetivo:** reconhecer a função social de distinção das regras de etiqueta.\n\n**O que facilita:** o texto repete \"classes mais altas\" e \"artigo de luxo\".\n\n**O que dificulta:** B (higiene) atrai quem pensa com a cabeça de hoje.\n\n**Dados do INEP:** habilidade H3 de Ciências Humanas; dificuldade facílima (nota equivalente 514).",
        "Peça que a turma liste \"boas maneiras\" de hoje (como se vestir num casamento, como usar talheres num restaurante caro) e discuta quem as define e quem fica de fora. Relacione com o conceito de distinção social.",
        "*O processo civilizador* foi eleito pela Associação Internacional de Sociologia um dos livros de sociologia mais importantes do século XX. A ideia de que hábitos marcam classes sociais continua presente em estudos sobre consumo e moda.",
        recp("proc_civ"),
        fontes(59)),
    "60": mc(
        "O texto lista condutas: **negar dinheiro** para necessidades pessoais, **comprar bens em nome da pessoa** sem consentimento, **ameaçar cortar recursos**, **esconder documentos**, trocar senhas do banco, **proibir de trabalhar**, **destruir pertences**. Diz que são comuns, mas nem sempre reconhecidas como abuso, e que são \"uma das cinco formas de conduta contra a mulher previstas na **Lei Maria da Penha**\".\n\nA pergunta: que forma de violência essas condutas representam?",
        "Todas as condutas atingem **dinheiro, bens, documentos e recursos** da mulher. Na Lei Maria da Penha, isso é **violência patrimonial**, uma das cinco formas previstas (ao lado da física, psicológica, sexual e moral). Resposta **D**.",
        {"A": "Difamação (ofender a reputação) entra na violência **moral**, não nas condutas listadas.",
         "B": "\"Desvio comportamental\" não é uma categoria da lei.",
         "C": "Não há manifestação de preconceito nas condutas descritas.",
         "E": "Chamar de \"desentendimento\" é justamente o que esconde a violência. A lei trata essas condutas como violência, não como briga de casal."},
        "Memorize as **cinco formas** de violência da Lei Maria da Penha: **física, psicológica, sexual, patrimonial e moral**. Condutas ligadas a dinheiro, bens e documentos = patrimonial.",
        [rec("viol_dom", "correta"), rec("viol_mulher", "analise"), rec("desc60", "E", "Descomplica")],
        [cl(SOC, SOCC, "Gênero e sexualidade", "Violência patrimonial contra a mulher"),
         cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Lei Maria da Penha (Lei nº 11.340/2006)")],
        "**Objetivo:** reconhecer a violência patrimonial prevista na Lei Maria da Penha.\n\n**O que facilita:** a lista de condutas é toda ligada a dinheiro e bens.\n\n**O que dificulta:** exige conhecer o nome das formas de violência da lei.\n\n**Dados do INEP:** habilidade H22 de Ciências Humanas; dificuldade facílima (nota equivalente 511).",
        "Leia o art. 7º da Lei Maria da Penha com a turma e peça que associem exemplos a cada uma das cinco formas de violência. Reforce os canais de denúncia (Ligue 180, delegacias da mulher).",
        "A violência patrimonial é muitas vezes chamada de \"invisível\" porque não deixa marcas no corpo. Campanhas de órgãos públicos e bancos têm buscado ajudar mulheres a reconhecê-la.",
        recp("viol_dom", "viol_mulher"),
        fontes(60)),
    "61": mc(
        "O texto mostra que por trás da \"**mágica**\" do Google Assistant (que entende 26 idiomas) há uma **enorme equipe de linguistas subcontratados** no mundo todo, que **rotulam dados** de forma tediosa, com **baixos salários** e **horas extras não pagas**. \"A inteligência artificial **não funciona com um pozinho mágico**\": funciona com trabalhadores que treinam algoritmos até automatizar o próprio trabalho.\n\nA pergunta: que consequência da mudança tecnológica o texto critica?",
        "A palavra \"mágica\" esconde o trabalho humano: o usuário vê só a máquina funcionando e não sabe que há pessoas mal pagas por trás. O texto critica a **invisibilidade do profissional**. Resposta **E**.",
        {"A": "O trabalho descrito é repetitivo e tedioso (rotular dados), não diversificado.",
         "B": "Os trabalhadores estão espalhados pelo mundo, mas o texto não fala de pessoas se mudando.",
         "C": "Eles são subcontratados, mal pagos e forçados a fazer horas extras. Não têm autonomia.",
         "D": "O texto não fala de produção concentrada; fala de trabalho espalhado e escondido."},
        "Fique atento a palavras entre aspas como \"**mágica**\": muitas vezes o texto usa a aspa para mostrar que algo é uma ilusão. Pergunte: o que a \"mágica\" esconde?",
        [rec("ia_trabalho", "correta"), rec("etica_ia", "analise"), rec("desc61", "D", "Descomplica")],
        [cl(SOC, SOCC, "Trabalho e sociedade", "Trabalho invisível por trás da inteligência artificial"),
         cl(SOC, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Precarização e subcontratação na economia digital")],
        "**Objetivo:** identificar a crítica social às condições de trabalho na economia digital.\n\n**O que facilita:** a oposição entre \"mágica\" e trabalhadores reais.\n\n**O que dificulta:** pouco; as erradas não têm apoio no texto.\n\n**Dados do INEP:** habilidade H16 de Ciências Humanas; dificuldade facílima (nota equivalente 479).",
        "Pergunte à turma: quem trabalha para que um aplicativo de entrega, um assistente de voz ou um chatbot funcione? Liste trabalhadores visíveis e invisíveis. Relacione com debates sobre trabalho por plataformas e direitos trabalhistas.",
        "Com a expansão da inteligência artificial generativa, cresceram as reportagens sobre trabalhadores, muitas vezes em países pobres, que rotulam dados e moderam conteúdos para treinar esses sistemas com baixa remuneração.",
        recp("ia_trabalho", "etica_ia"),
        fontes(61)),
    "62": mc(
        "A reportagem descreve \"picuinhas\" entre as duas Coreias: **alto-falantes** na fronteira (o Sul toca K-pop e notícias críticas ao Norte; o Norte transmite discursos contra Seul) e uma **disputa de mastros** de bandeira (97 m no Sul, 160 m no Norte). Um analista diz que são uma \"válvula de escape\" para a competição fora de um conflito militar.\n\nA pergunta: a que contexto histórico se ligam esses atos de competição?",
        "A Coreia foi dividida em 1945 (zona soviética ao norte, americana ao sul), virou dois Estados em 1948 e passou pela **Guerra da Coreia** (1950-1953), que terminou em armistício, sem tratado de paz. A rivalidade vem da **Guerra Fria**: comunismo × capitalismo. São **divergências político-ideológicas entre os Estados**. Resposta **C**.",
        {"A": "O K-pop aparece como instrumento da disputa, não como sua origem. A rivalidade é política, não de identidade cultural.",
         "B": "Norte e Sul são o **mesmo povo** coreano. Não há disputa étnica.",
         "D": "Os atos são feitos por governos, não por empresas privadas.",
         "E": "Não há nada de ambiental na disputa."},
        "O texto chama o Norte de \"vizinho **comunista**\". Essa palavra já remete à Guerra Fria e à disputa ideológica.",
        [rec("divisao_coreia", "correta"), rec("dmz", "analise"), rec("desc62", "A", "Descomplica")],
        [cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Divisão da Coreia e Guerra Fria"),
         cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Tensões atuais entre as duas Coreias")],
        "**Objetivo:** relacionar disputas atuais à sua origem histórica.\n\n**O que facilita:** a palavra \"comunista\" no texto.\n\n**O que dificulta:** A pode atrair por causa do K-pop.\n\n**Dados do INEP:** habilidade H7 de Ciências Humanas; dificuldade fácil (nota equivalente 546).",
        "Mostre no mapa a Zona Desmilitarizada e o paralelo 38. Faça uma linha do tempo (1945, 1948, 1950-1953) e compare com outros países divididos pela Guerra Fria (Alemanha, Vietnã).",
        "As duas Coreias continuam tecnicamente em guerra, porque o conflito terminou só com um armistício em 1953. As tensões na fronteira, com balões, alto-falantes e testes de mísseis, voltam com frequência ao noticiário.",
        recp("divisao_coreia", "dmz"),
        fontes(62)),
    "63": mc(
        "O texto conta que nos séculos XVII e XVIII chegaram ao Brasil **seda, madeiras, obras de arte e muita porcelana chinesa**, mais presentes nas cidades do **ouro** (Ouro Preto, Mariana, Sabará). Esses objetos inspiraram as **chinesices**: pinturas com pássaros, elefantes, tigres, mandarins e pagodes nas **igrejas barrocas mineiras**.\n\nA pergunta: o que tornou possível esse processo artístico?",
        "Objetos vindos da **China** chegaram ao **Brasil** pelas rotas comerciais portuguesas, que ligavam Ásia, Europa e América. Artistas mineiros se inspiraram neles. Foi o **intercâmbio transcontinental** que tornou possível a chinesice. Resposta **B**.",
        {"A": "As chinesices são pinturas e decorações, não arquitetura. E a pergunta é sobre o que as tornou possíveis.",
         "C": "A riqueza do ouro ajudou a comprar os objetos, mas o que permitiu a influência chinesa foi a circulação entre continentes, não a dependência econômica.",
         "D": "O texto diz que as porcelanas \"circulavam livremente\". Não houve ação do Estado.",
         "E": "\"Padrão estético\" é vago e não explica como motivos chineses chegaram a Minas."},
        "Quando um elemento de uma cultura aparece em outra muito distante, pergunte: **como ele chegou lá?** Comércio, viagens e rotas são a resposta típica.",
        [rec("barroco_mineiro", "correta"), rec("n_sra_o", "analise"), rec("desc63", "C", "Descomplica")],
        [cl(HIS, HISC, "Brasil Colônia", "Chinesices no barroco mineiro do século XVIII"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Circulação de objetos asiáticos pelo império português")],
        "**Objetivo:** relacionar uma manifestação artística colonial às trocas comerciais globais.\n\n**O que facilita:** o texto menciona objetos chineses chegando ao Brasil.\n\n**O que dificulta:** C (dependência econômica) atrai quem pensa na relação colônia-metrópole.\n\n**Dados do INEP:** habilidade H11 de Ciências Humanas; dificuldade fácil (nota equivalente 581).",
        "Mostre imagens da Capela de Nossa Senhora do Ó, em Sabará, e peça que a turma identifique elementos chineses. Trace num mapa a rota Macau-Goa-Lisboa-Rio de Janeiro-Minas.",
        "Estudos recentes de historiadores da arte têm ampliado o conhecimento sobre a influência asiática no barroco brasileiro, mostrando o Brasil colonial conectado a uma rede global de comércio.",
        recp("barroco_mineiro", "n_sra_o"),
        fontes(63)),
    "64": mc(
        "**Txai Suruí**, liderança da juventude indígena, discursou na abertura da **COP-26** (Conferência do Clima da ONU, 2021): \"O clima está esquentando, os animais estão desaparecendo, os rios estão morrendo e nossas plantações não florescem como no passado. A Terra está falando: ela nos diz que **não temos mais tempo**.\"\n\nA pergunta: que problema global o discurso explicita?",
        "Aquecimento, extinção de animais, rios morrendo, plantações que não florescem: são efeitos da **exploração predatória** da natureza, que usa os recursos além do que eles conseguem se recompor. Resposta **D**.",
        {"A": "O manejo tradicional dos povos indígenas é apresentado, em geral, como **solução**, não como problema.",
         "B": "Reciclagem é uma resposta a problemas, e o discurso não fala de lixo.",
         "C": "Consumo consciente também é uma resposta, não o problema denunciado.",
         "E": "Reaproveitamento de energia não aparece no discurso."},
        "Pergunta pedindo o **problema**? Elimine as alternativas que são **soluções** (reciclagem, consumo consciente, reaproveitamento). Sobra o que causa o dano.",
        [rec("surui", "analise"), rec("desc64", "correta", "Descomplica"), rec("obj", "A", "Curso Objetivo")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Mudança climática e exploração predatória na voz indígena"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Povos indígenas nas conferências do clima")],
        "**Objetivo:** identificar o problema ambiental denunciado num discurso.\n\n**O que facilita:** os exemplos de dano ambiental são claros.\n\n**O que dificulta:** quase nada; as erradas são soluções ou práticas positivas.\n\n**Dados do INEP:** habilidade H27 de Ciências Humanas; dificuldade fácil (nota equivalente 537).",
        "Peça que os alunos assistam ao discurso de Txai Suruí e listem as consequências citadas. Depois, relacionem cada uma a uma causa (desmatamento, queimadas, garimpo, emissão de gases).",
        "Txai Suruí foi a primeira indígena a discursar na abertura de uma conferência do clima da ONU. Em 2025 o Brasil sediou a COP-30, em Belém, com forte presença de povos indígenas nos debates.",
        recp("surui"),
        fontes(64)),
    "65": mc(
        "A imagem mostra o **MASP**, na Avenida Paulista. O texto conta que, nas reportagens sobre a inauguração do museu em 1947, a arquiteta **Lina Bo Bardi**, responsável pelo projeto, **não foi mencionada nenhuma vez**: o louvor foi para o marido, o crítico Pietro Maria Bardi. **75 anos depois**, ela recebeu um **Leão de Ouro póstumo** na Bienal de Arquitetura de Veneza e ganhou duas biografias.\n\nA pergunta: que mobilizações sociais possibilitaram o reconhecimento recente da arquiteta?",
        "Lina foi apagada **por ser mulher**: o mérito foi para o marido. O reconhecimento tardio resulta das lutas que questionaram esse apagamento das mulheres na história, na ciência e na arte. São as mobilizações pela **equidade de gênero**. Resposta **A**.",
        {"B": "Liberdade de expressão não explica por que o trabalho de uma mulher foi atribuído ao marido.",
         "C": "O direito de voto feminino foi conquistado bem antes (no Brasil, em 1932) e não tem relação direta com o reconhecimento da arquiteta.",
         "D": "É a armadilha: \"igualdade de oportunidade\" é genérica. O caso é especificamente de **gênero**: ela foi ignorada por ser mulher.",
         "E": "\"Reciprocidade de tratamento\" é vago e não se liga ao caso."},
        "Quando o texto mostra uma **mulher** apagada enquanto um **homem** recebe o crédito, pense em **gênero**. Alternativas genéricas (\"igualdade de oportunidade\") perdem para a específica.",
        [rec("masp", "correta"), rec("casa_vidro", "analise"), rec("desc65", "D", "Descomplica")],
        [cl(SOC, SOCC, "Gênero e sexualidade", "Apagamento e reconhecimento tardio de Lina Bo Bardi"),
         cl(SOC, SOCC, "Movimentos sociais", "Movimentos feministas e revisão da história da arte")],
        "**Objetivo:** relacionar um caso concreto às mobilizações sociais por equidade de gênero.\n\n**O que facilita:** o contraste entre o silêncio sobre ela e o louvor ao marido.\n\n**O que dificulta:** D é genérica e plausível.\n\n**Dados do INEP:** habilidade H13 de Ciências Humanas; dificuldade fácil (nota equivalente 564).",
        "Peça que cada aluno pesquise uma mulher cuja obra foi atribuída a um homem ou ignorada em sua época (na ciência, na música, na arquitetura) e apresente sua história.",
        "Lina Bo Bardi recebeu em 2021 o Leão de Ouro especial *in memoriam* da Bienal de Arquitetura de Veneza. Obras dela, como o MASP e o Sesc Pompeia, são marcos da arquitetura brasileira.",
        recp("masp", "casa_vidro"),
        fontes(65)),
}

salvar(PROVA, F)

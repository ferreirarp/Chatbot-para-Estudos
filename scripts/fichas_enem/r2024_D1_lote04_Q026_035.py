#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 26 a 35.

URLs: Poliedro Resolve (lista de links lida no lote 1) e resultados do WebSearch desta sessão.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D1_CD1"
POR = "Língua Portuguesa"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
LIT = "Estudo do texto literário"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
EF = "Estudo das práticas corporais"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-1-03-11-2024-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2024"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/primeiro-dia/{s}/"
PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D1_CD1.pdf"
SLUG = {
    26: "segundo-o-texto-apesar-aumento-da-participacao-de-mulheres-em-lutas-realidade-na-escola-ainda",
    27: "como-estrategia-para-se-aproximar-de-seu-leitor-autora-usa-uma-postura-de-empatia-explicitada-em",
    28: "para-apresentar-apropriacao-literaria-que-faz-da-obra-de-machado-de-assis-o-autor-desse-texto",
    29: "das-reflexoes-narrador-apreende-se-uma-perspectiva-que-associa-adocao",
    30: "no-que-diz-respeito-arte-o-posicionamento-de-antonio-prata-no-texto-ii-aproxima-se",
    31: "convidada-para-o-ultimo-baile-imperio-na-ilha-fiscal-localizada-no-rio-de-janeiro",
    32: "nesse-trecho-o-drama-declinio-fisico-da-narradora-transmite",
    33: "nesse-cartaz-expressao-vou-deixar-que-voce-se-va-em-conjunto-com-os-elementos",
    34: "de-acordo-com-esse-texto-o-aplicativo-linklado-contribuiu-para",
    35: "ao-tematizar-o-casamento-esse-fragmento-reproduz-uma-concepcao-de-literatura-romantica-evidenciada",
}
OESTE = "https://revistaoeste.com/cultura/escritor-erra-questao-do-enem-sobre-seu-proprio-livro/"

for n in range(26, 36):
    novo(f"pol{n}", f"Resolução comentada da questão {n} (caderno azul) - Poliedro Resolve", POL.format(n=n), "comentario")
    novo(f"desc{n}", f"Questão {n} da prova azul do 1º dia do ENEM 2024 - Descomplica", DESC.format(s=SLUG[n]), "comentario")
novo("prova24_d1", "Caderno azul do 1º dia do ENEM 2024 (PDF oficial do INEP)", PDF, "dados")
novo("ass29", "Questão 29, caderno azul do ENEM 2024 - Plataforma Assaad", "https://plataformaassaad.com.br/?p=7487", "comentario")
novo("oeste29", "Escritor erra questão do Enem sobre seu próprio livro (Revista Oeste)", OESTE, "artigo")
novo("ilha_fiscal", "Ilha Fiscal, local do último baile do Império (Wikipédia em inglês)", "https://en.wikipedia.org/wiki/Ilha_Fiscal", "wikipedia")
novo("linklado_cb", "Linklado: pesquisadores desenvolvem teclado especial para línguas indígenas (Correio Braziliense)", "https://www.correiobraziliense.com.br/brasil/2024/02/6806163-linklado-pesquisadores-desenvolvem-teclado-especial-para-linguas-indigenas.html", "artigo")
novo("linklado_inpa", "Linklado, teclado de línguas indígenas, é finalista do Prêmio Jabuti (Inpa)", "https://www.gov.br/inpa/pt-br/linklado-teclado-de-linguas-indigenas-e-finalista-do-premio-jabuti", "artigo")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {nivel} (nota equivalente {nota}).{extra}"


def pol(n):
    return POL.format(n=n)


def desc(n):
    return DESC.format(s=SLUG[n])


F = {
    "26": mc(
        "O texto (revista *Motrivivência*) diz que é cada vez mais visível a participação de **mulheres nas lutas**: MMA feminino, transmissões de lutas de mulheres na TV, horários só para elas em academias. Mas uma pesquisa mostrou **menor participação das meninas** nas aulas de Educação Física. Entre as justificativas dos alunos: eles relacionam a luta a uma **expressão corporal masculina**, \"não adequada aos interesses femininos\". Por isso, o ensino de lutas é atravessado por tensões de gênero, o que pode até favorecer sua exclusão das aulas.\n\nA pergunta: por que a realidade na escola ainda é diferente?",
        "O texto diz que os estudantes veem a luta como **coisa de homem**. Essa visão afasta as meninas. A causa é a **masculinização dessa modalidade**. Resposta **B**.",
        {"A": "O texto não fala de transformar as lutas em esporte de competição (esportivização) como causa do problema.",
         "C": "A mídia aparece como sinal de **avanço** (transmissões de lutas femininas), não como causa da diferença na escola.",
         "D": "O texto não critica a forma de ensinar dos professores; a causa está na visão dos alunos sobre gênero.",
         "E": "A exclusão do tema da disciplina é apresentada como **possível consequência** (\"pode favorecer sua exclusão\"), não como causa."},
        "Separe **causa** e **consequência**: o texto diz que a visão masculina das lutas (causa) gera tensões que podem levar à exclusão (consequência). A pergunta pede a causa.",
        [rec("desc26", "correta", "Descomplica"), rec("pol26", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Educação Física", EF, "as lutas", "Participação de meninas nas lutas escolares"),
         cl("Educação Física", EF, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Estereótipo da luta como prática masculina")],
        "**Objetivo:** reconhecer relações de gênero nas práticas corporais (H11).\n\n**O que facilita:** a justificativa dos alunos está explícita.\n\n**O que dificulta:** E inverte causa e consequência.\n\n" + inep("H11", "facílima", 459),
        "Proponha uma vivência de lutas (judô, capoeira) com turmas mistas e, depois, uma roda de conversa sobre quem se sentiu à vontade e por quê. Mostre atletas brasileiras de lutas com medalhas internacionais.",
        "Atletas brasileiras de judô e de outras lutas têm conquistado medalhas olímpicas e mundiais, o que aumenta a visibilidade das mulheres nessas modalidades.",
        recp("desc26", "pol26"),
        (desc(26), pol(26), PDF)),
    "27": mc(
        "Trecho de *Outra autobiografia* (2023), de **Rita Lee**. Ela conta que recebe cartas de fãs jovens que dizem que suas músicas os acompanham e libertam quando não são aceitos pelos pais por serem diferentes. Diz: \"**Sinto que é mais complicado ser jovem hoje**\" (competição, culto à beleza, trabalho mal pago, excesso de informação). Queria dar \"beijinhos e carinhos\" na \"moçada\" e dizer que a barra é pesada, mas a juventude está a favor deles; que vale a pena estudar e ler; que \"não é sinal de saúde estar bem-adaptado a uma sociedade doente\". Fecha: \"sintam-se beijados pela vovó Rita\".\n\nA pergunta: em que trecho a autora mostra **empatia** para se aproximar do leitor?",
        "Empatia é **se colocar no lugar do outro** e reconhecer o que ele sente. Em \"Sinto que é mais complicado ser jovem hoje\", Rita Lee reconhece as dificuldades dos jovens a partir do ponto de vista deles, e logo depois lista essas dificuldades. Resposta **C**.",
        {"A": "O trecho informa que ela recebe cartas; é um relato, não uma demonstração de empatia.",
         "B": "\"Fico no céu\" expressa a **alegria dela** ao ler as cartas; é sobre o sentimento da autora, não sobre se pôr no lugar dos jovens.",
         "D": "\"Beijinhos e carinhos\" mostram **afeto**, mas afeto não é o mesmo que empatia. É a alternativa mais atraente.",
         "E": "É um **conselho** ou crítica à sociedade; não mostra que ela compreende o que os jovens sentem."},
        "Não confunda **empatia** (entender o que o outro sente) com **afeto** (carinho) ou **conselho**. Procure verbos como \"sinto que\", \"imagino\", \"entendo\" ligados à situação do outro.",
        [rec("desc27", "correta", "Descomplica"), rec("pol27", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "Empatia como estratégia de aproximação com o leitor jovem"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Autobiografia em tom de conversa (\"moçada\", \"vovó Rita\")")],
        "**Objetivo:** reconhecer estratégias de interação com o leitor (H24).\n\n**O que facilita:** o trecho C traz o verbo \"sinto\" ligado à vida dos jovens.\n\n**O que dificulta:** D é carinhosa e próxima, e muita gente confunde afeto com empatia.\n\n**Armadilha principal:** marcar D por associar carinho a empatia.\n\n" + inep("H24", "mediana", 580),
        "Peça que os alunos escrevam uma carta a um estudante mais novo mostrando empatia (reconhecendo dificuldades) e, em outro parágrafo, afeto e conselho. Depois, compare os três recursos.",
        "Rita Lee morreu em 2023, ano de lançamento de *Outra autobiografia*. A saúde mental dos jovens, citada no trecho, é tema frequente de pesquisas e políticas públicas.",
        recp("desc27", "pol27"),
        (desc(27), pol(27), PDF)),
    "28": mc(
        "Trecho de apresentação do livro *Capitu: memórias póstumas* (1998), de **Domício Proença Filho**. O autor conta que conheceu Bentinho e Capitu (de *Dom Casmurro*) aos 15 anos, encantou-se com Capitu e se **indignou** com o narrador Bento, que a acusa sem lhe dar direito de defesa. Diz que a crítica quase sempre condena Capitu ou a trata como enigma. Então veio a ideia: \"por que não dar voz plena àquela mulher?\". Resultado: um livro em que, \"além-túmulo, como Brás Cubas\", **Capitu assume seu discurso e sua verdade**.\n\nA pergunta: como o autor apresenta sua apropriação da obra de Machado?",
        "O autor primeiro conta o enredo e os personagens **do seu jeito**, com opiniões fortes (\"crudelíssimo e desumano\", \"flor e mistério\"): é uma contextualização **subjetiva**. No fim, diz qual será o foco do seu livro: **Capitu narra** a história, como defunta-autora. Ou seja, ele contextualiza o enredo de forma subjetiva e, na conclusão, explicita o foco narrativo a ser assumido. Resposta **E**.",
        {"A": "O autor não **reafirma** o ponto de vista do romance original; ele propõe **trocar** o narrador, de Bento para Capitu.",
         "B": "Os críticos aparecem numa frase; o texto não explica seus pontos de vista nem os discute a fundo.",
         "C": "O autor não refuta elementos da história; ele aceita o enredo e muda **quem conta**.",
         "D": "Ele reconhece que a empreitada era arriscada, mas **não volta atrás**: \"arrisquei-me\"."},
        "Questões sobre a **organização** do texto pedem que você veja o que vem primeiro e o que vem no fim. Faça um mini-roteiro: parágrafo 1 = ..., parágrafo 2 = ..., conclusão = ...",
        [rec("desc28", "correta", "Descomplica"), rec("pol28", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl(POR, LIT, "produção de textos literários, sua recepção e a constituição do patrimônio literário nacional", "Releitura de Dom Casmurro: Capitu como narradora"),
         cl(POR, ARG, "organização e progressão textual", "Apresentação que termina anunciando o foco narrativo")],
        "**Objetivo:** reconhecer a organização de um texto que apresenta uma apropriação literária (H18).\n\n**O que facilita:** a conclusão diz claramente que Capitu assumirá o discurso.\n\n**O que dificulta:** as alternativas descrevem estruturas parecidas em duas etapas; é preciso conferir cada etapa com o texto. Difícil segundo o INEP.\n\n" + inep("H18", "difícil", 650),
        "Peça que a turma escreva um parágrafo de *Dom Casmurro* do ponto de vista de Capitu. Discuta como a mudança de narrador muda a leitura do \"olhar de ressaca\" e da suposta traição.",
        "Releituras de clássicos com outro narrador (paródias, *fan fictions*, adaptações) são comuns na literatura e nas redes; o debate sobre a culpa de Capitu continua em escolas e na crítica.",
        recp("desc28", "pol28"),
        (desc(28), pol(28), PDF)),
    "29": mc(
        "Trecho do romance *A resistência* (2015), de **Julián Fuks**. O narrador diz: \"Meu irmão é filho adotivo\". Observa que o termo técnico \"filho adotivo\" ajuda na **aceitação social**, como se \"o absolvesse das mazelas do passado\" e o limpasse \"de seus sentidos indesejáveis\". Quando diz isso, as pessoas assentem com solenidade, **disfarçam o pesar**, baixam os olhos, evitam perguntar. O narrador continua inquieto: ouve só \"meu irmão é filho\" e lhe salta a pergunta: \"filho de quem?\".\n\nA pergunta: a que o narrador associa a adoção?",
        "O trecho mostra que a adoção ainda carrega **sentidos negativos** na sociedade: \"mazelas do passado\", \"sentidos indesejáveis\", pessoas que disfarçam pesar e evitam o assunto. O termo técnico só suaviza esse peso. A perspectiva associa a adoção a **representações sociais estigmatizadas da parentalidade**. Resposta **A**.",
        {"B": "As reações das pessoas aparecem, mas o narrador não busca a aprovação delas; ele observa e se inquieta.",
         "C": "Quem reage com pesar são \"as pessoas\" de fora, não membros da família.",
         "D": "O termo técnico aparece, mas ele **ajuda** na aceitação; o texto não opõe o termo ao afeto entre irmãos. O conflito é com os sentidos sociais que a palavra tenta apagar.",
         "E": "A inquietação vem da pergunta \"filho de quem?\", sobre a origem do irmão e o olhar social, não de conflitos típicos entre irmãos."},
        "Grife as palavras com carga negativa (\"mazelas\", \"indesejáveis\", \"pesar\"). Elas mostram que o assunto é o **estigma** social em torno da adoção.",
        [rec("desc29", "correta", "Descomplica"), rec("ass29", "D", "Plataforma Assaad"), rec("oeste29", "analise", "Revista Oeste")],
        [cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Narrador reflexivo em A resistência, de Julián Fuks"),
         cl("Sociologia", "Sociologia: conceitos e temas (complemento)", "Cultura, identidade e alteridade", "Estigma social em torno da adoção")],
        "**Objetivo:** reconhecer, num texto literário, representações sociais (H17).\n\n**O que facilita:** o vocabulário negativo é forte.\n\n**O que dificulta:** D usa a expressão \"termo técnico\" do próprio texto. Difícil segundo o INEP.\n\n**Curiosidade:** reportagem da Revista Oeste relatou que o próprio Julián Fuks comentou nas redes não ter certeza da resposta da questão sobre seu livro. O gabarito oficial é A.\n\n" + inep("H17", "difícil", 650),
        "Debata com a turma a diferença entre a palavra \"filho\" e a expressão \"filho adotivo\": por que acrescentar o adjetivo? Que efeitos isso tem? Relacione com outros rótulos sociais.",
        "*A resistência* venceu o Prêmio Jabuti de romance; o livro trata da adoção do irmão do narrador no contexto da ditadura argentina.",
        recp("desc29", "ass29", "oeste29"),
        (desc(29), OESTE, PDF)),
    "30": mc(
        "**Texto I**: carta de **Graciliano Ramos** a **Portinari** (1946) sobre a série *Retirantes*. Ele diz: \"Dizem que somos pessimistas e exibimos deformações; contudo, as deformações e essa miséria existem fora da arte\". O quadro que mais o comoveu foi o da mãe com a criança morta. E pensa: numa vida tranquila e feliz, que arte surgiria? \"Teríamos cromos, anjinhos cor-de-rosa, e isto me horroriza.\"\n**Texto II**: crônica de **Antonio Prata**: houve um tempo em que a arte era \"um holofote na unha encravada\", não \"um campeonato de melhores esmaltes\". Hoje, diz, a arte virou \"lacração\": o mal está sempre no outro, e o público sai com as certezas **reforçadas**, em vez de sair \"com a guarda abaixada, as certezas abaladas\".\n\nA pergunta: em que os dois se aproximam?",
        "Graciliano rejeita a arte bonitinha (\"anjinhos cor-de-rosa\") e defende a arte que mostra a miséria. Prata quer a arte que mostra \"a unha encravada\" e **abala certezas**. Os dois defendem uma arte que **incomoda e desestabiliza**, em vez de confortar. Resposta **D**.",
        {"A": "Graciliano diz que o trabalho de Portinari é digno, mas Prata não fala da dignidade do ofício. Não é o ponto comum.",
         "B": "Prata **critica** a arte que reforça crenças; ele não conclui que isso seja o papel da arte.",
         "C": "A pobreza aparece só em Graciliano. Prata fala de defeitos humanos em geral (Raskolnikov, Brás Cubas).",
         "E": "Prata vê mudança na arte (para pior), mas Graciliano não fala de mudança na produção artística."},
        "Em questões de comparação, a alternativa certa precisa valer para **os dois** textos. Teste cada alternativa em I e depois em II.",
        [rec("desc30", "correta", "Descomplica"), rec("pol30", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Graciliano, Portinari e Prata: arte que incomoda"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Teses convergentes sobre a função da arte")],
        "**Objetivo:** comparar posicionamentos sobre a função da arte (H22).\n\n**O que facilita:** as imagens são fortes (\"anjinhos cor-de-rosa\", \"unha encravada\").\n\n**O que dificulta:** A e C valem só para o Texto I.\n\n" + inep("H22", "mediana", 607),
        "Mostre telas da série *Retirantes*, de Portinari, e leia trechos de *Vidas secas*. Pergunte: uma arte que incomoda é necessária? Peça exemplos de filmes ou séries atuais que \"abalam certezas\".",
        "O termo \"lacração\", usado por Prata, é corrente nas redes sociais e nos debates sobre arte engajada e polarização.",
        recp("desc30", "pol30"),
        (desc(30), pol(30), PDF)),
    "31": mc(
        "Trecho de *Esaú e Jacó*, de **Machado de Assis**. Flora está no **baile da Ilha Fiscal**, o último do Império (a República seria proclamada dias depois). O narrador corrige o que disse antes: Flora não se aborreceu; encantou-se com a festa, o mar, os navios, os lampiões da cidade. Ela **invejava a princesa imperial, \"que viria a ser imperatriz um dia\"**, imaginando o poder de despedir ministros e ficar só, contemplando ou ouvindo música. \"Era assim que Flora definia o ofício de governar.\" Alguém lhe diz: \"Toda alma livre é imperatriz!\"\n\nA pergunta: o que o narrador ironiza nesse contexto?",
        "A ironia está no contraste entre o que os personagens imaginam e o que o leitor sabe: o Império estava a **dias do fim**, e Flora sonha com a princesa **que \"viria a ser imperatriz\"** (o que nunca aconteceu) e vê o governo como lazer e contemplação. A festa mostra uma elite que se diverte **sem perceber** a queda da monarquia. O narrador ironiza a **alienação da elite em relação ao fim da monarquia**. Resposta **B**.",
        {"A": "O texto não menciona o regime que viria (a República) nem esperanças em relação a ele.",
         "C": "Flora contempla a cidade da ilha, mas isso é descrição; a ironia não está na distância física da capital.",
         "D": "Não há conflito entre povo e nobreza no trecho; a cena é toda de festa da elite.",
         "E": "Flora tem pares de dança, mas o devaneio dela é sobre **governar**, não sobre amor ou casamento."},
        "Ironia em romance histórico muitas vezes depende do que **o leitor sabe** e o personagem não. Aqui, saber que a República veio seis dias depois do baile é a chave.",
        [rec("desc31", "correta", "Descomplica"), rec("pol31", "analise", "Poliedro Resolve"), rec("ilha_fiscal", "enunciado")],
        [cl(POR, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Ironia machadiana sobre o baile da Ilha Fiscal"),
         cl("História", "História: períodos e historiografia (complemento)", "Brasil Império", "Último baile do Império e a queda da monarquia")],
        "**Objetivo:** reconhecer a ironia do narrador e relacioná-la ao contexto histórico (H15).\n\n**O que facilita:** o enunciado informa que é o último baile do Império.\n\n**O que dificulta:** a ironia é sutil; é preciso perceber o peso de \"que viria a ser imperatriz um dia\" e da definição de governar como contemplação. Uma das questões mais difíceis da prova segundo o INEP.\n\n" + inep("H15", "dificílima", 723),
        "Mostre a pintura de Aurélio de Figueiredo sobre o baile e a data da Proclamação da República (15 de novembro de 1889). Releia o trecho e peça que a turma marque as frases que ganham ironia com essa informação.",
        "A Ilha Fiscal pode ser visitada no Rio de Janeiro, e o baile de 9 de novembro de 1889 é lembrado como símbolo do fim do Império.",
        recp("desc31", "pol31", "ilha_fiscal"),
        (desc(31), pol(31), PDF)),
    "32": mc(
        "Conto *Marília acorda*, do livro *Amora*, de **Natália Borges Polesso**. A narradora é uma mulher idosa, com o corpo frágil: toma café em golinhos, come pão em pedacinhos, usa andador, tem dificuldade com a escada, mas não aceita elevador nem rampa de cadeira de rodas. **Marília**, sua companheira, ajuda sem tirar sua autonomia (\"ela sabe que eu quero levantar sozinha\"), põe uma manta de tricô antiga nas costas dela e aperta seus ombros com força demais, porque \"não descobriu a medida certa do carinho\". A narradora conclui: \"Eu gosto. Porque entendo que naquele ato, naquela força está o **nosso carinho**.\"\n\nA pergunta: em que se centra a sensibilidade lírica do trecho?",
        "Apesar do declínio físico, o centro emocional do texto é a relação entre as duas: os gestos de cuidado, a manta \"que temos desde não sei quando\", o aperto de ombros que é o \"nosso carinho\". É uma **atmosfera de afeto fortalecido pelo convívio** de muitos anos. Resposta **B**.",
        {"A": "A narradora **recusa** adaptações (elevador, rampa); elas não são o centro lírico.",
         "C": "Ela tem limitações, mas faz questão de levantar sozinha; o texto destaca a autonomia e o afeto, não a dependência.",
         "D": "A rotina do café e do passeio aparece, mas o momento lírico está no gesto de carinho, não na regularidade.",
         "E": "Ela não aceita todas as restrições (recusa a cadeira de rodas); e o foco final é o carinho."},
        "\"Sensibilidade lírica\" aponta para **emoção**. Procure o momento do texto em que a narradora expressa o que sente; aqui, o fecho sobre \"o nosso carinho\".",
        [rec("desc32", "correta", "Descomplica"), rec("pol32", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl(POR, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Lirismo em narrativa curta: velhice e afeto em Amora"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Narradora idosa e relação amorosa entre mulheres")],
        "**Objetivo:** reconhecer a dimensão lírica de um texto narrativo (H16).\n\n**O que facilita:** a frase final resume o sentimento.\n\n**O que dificulta:** C e E falam do declínio físico, citado no próprio enunciado, e podem atrair quem não lê até o fim.\n\n" + inep("H16", "mediana", 596),
        "Leia o conto completo e discuta como a autora mostra um amor de longa data por meio de **gestos** pequenos. Peça que os alunos escrevam uma cena curta em que um gesto revele afeto sem que a palavra \"amor\" apareça.",
        "*Amora* venceu o Prêmio Jabuti e trata de relações entre mulheres; a representação da velhice com autonomia e afeto é um tema cada vez mais presente na literatura.",
        recp("desc32", "pol32"),
        (desc(32), pol(32), PDF)),
    "33": mc(
        "O cartaz é da **Campanha do Agasalho** (Defesa Civil do RS). Uma mulher sorridente segura um moletom laranja com a frase \"**Vou deixar que você se vá**\". Ao lado: \"Deixe suas roupas aquecerem quem mais precisa\" e \"Doe roupas, calçados e cobertores em bom estado. Sua doação ajuda muita gente.\"\n\nA pergunta: qual a finalidade da frase \"Vou deixar que você se vá\", junto com a imagem?",
        "A frase, que lembra uma despedida de canção romântica, é dita para a **própria roupa**: a pessoa aceita se separar dela para que aqueça outra pessoa. O sorriso e a campanha mostram que deixar ir é um ato positivo. O cartaz **relaciona o gesto de doação à ideia de desapego**. Resposta **D**.",
        {"A": "O cartaz pede roupas \"em bom estado\"; não é para descartar itens defeituosos.",
         "B": "Não se trata de reciclagem, e sim de **doação** para quem precisa.",
         "C": "O cartaz pede para doar as roupas, e não para guardá-las ou conservá-las.",
         "E": "Há um tom de despedida, mas a mulher sorri: o que se destaca não é a tristeza de se despedir, e sim o **desapego** que permite a doação."},
        "Em campanhas, junte frase e imagem: quem fala, para quem, com que expressão? Aqui, a mulher sorridente falando com a roupa muda o sentido de \"deixar ir\" para algo bom.",
        [rec("desc33", "correta", "Descomplica"), rec("pol33", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Cartaz de campanha de doação de agasalhos"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Frase de despedida aplicada à roupa doada")],
        "**Objetivo:** reconhecer a finalidade de um texto publicitário verbo-visual (H21).\n\n**O que facilita:** o cartaz é explícito sobre a doação.\n\n**O que dificulta:** quase nada; E é a única que pode atrair, pela ideia de despedida.\n\n" + inep("H21", "para não zerar", 415),
        "Peça que a turma crie um cartaz de campanha (doação de livros, sangue, alimentos) usando uma frase de canção conhecida com novo sentido, como fez a Campanha do Agasalho.",
        "Campanhas do agasalho acontecem todo inverno em vários estados. No Rio Grande do Sul, as enchentes de 2024 aumentaram a necessidade de doações de roupas e cobertores.",
        recp("desc33", "pol33"),
        (desc(33), pol(33), PDF)),
    "34": mc(
        "Reportagem da revista *piauí*, \"Teclado amazônico\". Uma professora indígena de Taracuá (AM) traduziu as regras de um jogo de tabuleiro para o **tukano** em dois dias, graças ao **Linklado**, aplicativo de teclado lançado no ano anterior. Antes, escrever línguas indígenas exigia produzir quase à mão **diacríticos** e letras que não existem nos teclados comuns. A pesquisadora do Inpa que idealizou o app diz que ele não restringe combinações de acentos, o que **poderá facilitar** representar fonemas que ainda não têm forma escrita. Uma antropóloga da equipe diz que o Linklado permite \"que o Brasil reconheça a sua diversidade linguística\" e que escrever na língua materna ajuda a preservá-la.\n\nA pergunta: para que o Linklado contribuiu?",
        "O aplicativo tornou **fácil e acessível** escrever línguas indígenas em celulares e computadores, o que antes era trabalhoso. Mais gente pode registrar sua língua por escrito. Ele contribuiu para a **democratização do registro escrito de línguas dos povos originários**. Resposta **B**.",
        {"A": "Fonemas são **sons** da língua, que já existem; o app ajuda a criar **representações gráficas** para eles, e mesmo isso aparece como possibilidade futura (\"poderá facilitar\").",
         "C": "O jogo de tabuleiro era infantil e foi **traduzido para o tukano**; não era um jogo de origem indígena adaptado.",
         "D": "O app é um teclado; não divulga técnicas de tradução.",
         "E": "O texto fala de escrever **em línguas indígenas**, não de indígenas aprendendo português."},
        "Cuidado com palavras técnicas trocadas: **fonema** (som) é diferente de **letra/grafema** (sinal escrito). O app é um teclado: ele mexe com a escrita, não com os sons.",
        [rec("desc34", "correta", "Descomplica"), rec("linklado_cb", "enunciado"), rec("linklado_inpa", "analise")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Teclado Linklado e a escrita de línguas indígenas"),
         cl(POR, "Estudo do texto", "modos de organização da composição textual", "Reportagem com relato e falas de especialistas")],
        "**Objetivo:** reconhecer o papel de uma tecnologia na preservação de línguas (H28).\n\n**O que facilita:** a fala final sobre diversidade linguística.\n\n**O que dificulta:** A usa a palavra \"fonemas\", que aparece no texto, mas distorce o que ele diz. Difícil segundo o INEP.\n\n**Armadilha principal:** marcar A por reconhecer a palavra \"fonemas\" do texto.\n\n" + inep("H28", "difícil", 633),
        "Mostre caracteres especiais de línguas indígenas (letras com til, trema ou sublinhado) e peça que os alunos tentem digitá-los num celular comum. Depois, discuta como a tecnologia pode incluir ou excluir línguas.",
        "O Linklado foi semifinalista do Prêmio Jabuti em mais de uma edição, segundo o Inpa e a imprensa da região Norte, e reúne caracteres de mais de 40 línguas indígenas amazônicas.",
        recp("desc34", "linklado_cb", "linklado_inpa"),
        (desc(34), PDF)),
    "35": mc(
        "Trecho de *Senhora*, de **José de Alencar**. Na noite de núpcias, Seixas jura a Aurélia que guardou seu primeiro beijo de amor para a esposa. Ela se afasta e revela: o casamento foi uma \"comédia\". Ela é \"uma mulher traída\"; ele, \"um homem **vendido**\". \"Sou rica, muito rica [...] precisava de um marido [...]. O senhor estava no mercado; **comprei-o**. Custou-me cem contos de réis.\"\n\nA pergunta: que concepção da literatura romântica o fragmento reproduz?",
        "O casamento aparece como **negócio**: Seixas se vendeu por um dote, e Aurélia, rica, o comprou. O dinheiro corrompeu o amor. O fragmento evidencia a **interferência da riqueza sobre o amor**, tema central do romance urbano de Alencar. Resposta **D**.",
        {"A": "Aurélia tem poder por ser rica, mas o texto não defende igualdade entre homens e mulheres; ela até chama o marido de \"traste indispensável às mulheres honestas\", reproduzindo a moral da época.",
         "B": "Seixas cita o \"primeiro beijo\", mas a castidade não é o centro do trecho; o centro é a compra do marido.",
         "C": "Há crítica ao casamento por interesse, mas não a injustiças sociais em sentido amplo (pobreza, escravidão).",
         "E": "As relações aparecem **degradadas** pelo dinheiro, não valorizadas."},
        "Palavras do vocabulário do comércio (\"mercado\", \"comprei\", \"vendido\", \"custou\") dentro de uma cena de amor são o sinal do tema: o dinheiro interferindo nos sentimentos.",
        [rec("desc35", "correta", "Descomplica"), rec("pol35", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl(POR, LIT, "produção literária e processo social", "Casamento como negócio em Senhora, de Alencar"),
         cl(POR, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Romance urbano romântico")],
        "**Objetivo:** reconhecer marcas da estética romântica e sua relação com a sociedade (H15).\n\n**O que facilita:** o vocabulário comercial é muito explícito.\n\n**O que dificulta:** quase nada; questão facílima segundo o INEP.\n\n**Observação sobre o banco:** no texto registrado no banco de questões, duas linhas aparecem repetidas (\"beijo de amor, guardei-o...\" e \"e que parecia ringir-lhe...\"); a repetição é de extração e não muda a questão.\n\n" + inep("H15", "facílima", 458),
        "Divida *Senhora* em suas quatro partes (Preço, Quitação, Posse, Resgate) e discuta com a turma por que Alencar usa termos de negócio nos títulos. Compare com casamentos por interesse em novelas atuais.",
        "O tema do casamento por interesse continua em novelas, séries e reality shows, o que facilita a ponte entre o romance do século XIX e o presente.",
        recp("desc35", "pol35"),
        (desc(35), pol(35), PDF)),
}

if __name__ == "__main__":
    salvar(PROVA, F)

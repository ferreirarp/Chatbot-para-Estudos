#!/usr/bin/env python3
"""ENEM 2024, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 1 a 5 (inglês e espanhol)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_reaplicacao_D1_CD1"
ING, ESP = "Língua Inglesa", "Língua Espanhola"
LE = "Língua estrangeira: leitura e gramática (complemento)"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-1-questao-{n}"
PROVA_PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_reaplicacao_PPL_D1_CD1.pdf"

for k in ("1-ingles", "2-ingles", "3-ingles", "4-ingles", "5-ingles", "1-espanhol", "2-espanhol", "3-espanhol", "4-espanhol", "5-espanhol"):
    n, l = k.split("-")
    lingua = "inglês" if l == "ingles" else "espanhol"
    novo(f"mem{k}", f"Resolução passo a passo da questão {n} de {lingua} (ENEM 2024 PPL)", MEM.format(n=k), "comentario")
novo("prova_pdf", "Caderno de questões do 1º dia (INEP, reaplicação/PPL 2024)", PROVA_PDF, "dados")
novo("assaad1i", "Questão 1 Enem 2024 PPL (inglês): resolução comentada", "https://plataformaassaad.com.br/questao-01-caderno-azul-do-enem-2024-ppl-dia-1-ingles/", "comentario")
novo("assaad3i", "Questão 3 Enem 2024 PPL (inglês): resolução comentada", "https://plataformaassaad.com.br/questao-03-caderno-azul-do-enem-2024-ppl-dia-1-ingles/", "comentario")
novo("assaad4i", "Questão 4 Enem 2024 PPL (inglês): resolução comentada", "https://plataformaassaad.com.br/questao-04-caderno-azul-do-enem-2024-ppl-dia-1-ingles/", "comentario")
novo("assaad2e", "Questão 2 Enem 2024 PPL (espanhol): resolução comentada", "https://plataformaassaad.com.br/questao-02-caderno-azul-do-enem-2024-ppl-dia-1-espanhol/", "comentario")
novo("nobody_dog", "On the Internet, nobody knows you're a dog (Wikipedia em inglês)", "https://en.wikipedia.org/wiki/On_the_Internet,_nobody_knows_you%27re_a_dog", "wikipedia")
novo("migritude", "Migritude (New Internationalist)", "https://newint.org/blog/majority/2011/02/10/migritude", "artigo")
novo("tupac_katari", "Túpac Katari (Wikipedia em espanhol)", "https://es.wikipedia.org/wiki/T%C3%BApac_Katari", "wikipedia")
novo("doce_cuentos", "Doce cuentos peregrinos (Wikipedia em espanhol)", "https://es.wikipedia.org/wiki/Doce_cuentos_peregrinos", "wikipedia")
novo("centrogabo", "El prólogo que Gabriel García Márquez inventó (Centro Gabo)", "https://centrogabo.org/gabo/contemos-gabo/el-prologo-que-gabriel-garcia-marquez-invento-para-enganar-sus-lectores", "artigo")
novo("cdc_unicef", "Convenção sobre os Direitos da Criança (UNICEF Brasil)", "https://www.unicef.org/brazil/convencao-sobre-os-direitos-da-crianca", "artigo")
novo("cdc_wiki", "Convenção sobre os Direitos da Criança", "https://pt.wikipedia.org/wiki/Conven%C3%A7%C3%A3o_sobre_os_Direitos_da_Crian%C3%A7a", "wikipedia")
novo("quispe_guardian", "Student in Peru makes history by writing thesis in the Incas' language (The Guardian)", "https://www.theguardian.com/world/2019/oct/27/peru-student-roxana-quispe-collantes-thesis-inca-language-quechua", "artigo")
novo("quispe_unmsm", "Roxana Quispe Collantes obtiene grado de doctor tras sustentar tesis en quechua (UNMSM)", "https://letras.unmsm.edu.pe/noticias/roxana-quispe-collantes-obtiene-grado-de-doctor-tras-sustentar-tesis-en-lengua-quechua/", "artigo")

F = {
    "1-ingles": mc(
        "Tirinha em quatro quadros, de Lynda Barry. Dois personagens estão num museu, diante de um quadro que mostra uma figura segurando outra, menor, no colo.\n\n- Quadro 1: o maior diz que não sabe bem como olhar arte (*I'm not sure how to look at art*); o menor pergunta o que deveria acontecer.\n- Quadro 2: a resposta é \"algo grande, uma revelação, de repente você entende\".\n- Quadro 3: o maior não sabe como fazer isso acontecer; o menor pede para ser levantado e ver melhor (*lift me up so I can see better*).\n- Quadro 4: **sem fala**, o maior pega o menor no colo, e os dois ficam na mesma pose das figuras do quadro.\n\nA pergunta: o que a tirinha ilustra?",
        "A tira é montada como **pergunta e resposta**. Os três primeiros quadros trazem a dúvida (\"como se olha arte?\"); o quarto, sem nenhuma palavra, traz a resposta: ao pegar o pequeno no colo, os dois **repetem a cena pintada**. A \"revelação\" prometida no quadro 2 acontece quando eles se **reconhecem na obra**. A tira defende que a arte faz sentido quando nos identificamos com ela. Resposta **D**.",
        {"A": "Ninguém ensina nem aprende arte na tira, e não há defesa de política de ensino. A dúvida se resolve por um gesto, não por uma aula.",
         "B": "Os dois personagens não discordam em nada: um pergunta, o outro sugere, e chegam juntos ao mesmo ponto. Não há \"diversidade de opiniões\".",
         "C": "É o distrator mais forte: a dificuldade aparece nos quadros 1 e 3. Mas ela é só o ponto de partida; o quadro 4 mostra que foi superada. Escolher C é parar de ler antes do final.",
         "E": "Nenhuma técnica (pincel, cor, perspectiva) aparece. \"Ver melhor\" é mudar o ponto de vista, não aprender a pintar."},
        "Em tirinha, o **último quadro** costuma trazer a conclusão, muitas vezes sem texto. Leia o desfecho e volte: ele dá sentido ao resto.",
        [rec("mem1-ingles", "analise", "Memorize Vestibular"), rec("assaad1i", "C", "Plataforma Assaad")],
        [cl(ING, LE, "Compreensão global do texto", "Tirinha com desfecho não verbal: identificação com a obra de arte"),
         cl(ING, "Estudo do texto", "modos de organização da composição textual", "Relação entre linguagem verbal e não verbal em história em quadrinhos")],
        "**Objetivo:** compreender o sentido global de uma tirinha cuja conclusão está na imagem, não nas falas.\n\n**O que facilita:** as falas são curtas e o vocabulário é simples.\n\n**O que dificulta:** a resposta está no quadro mudo. Quem lê só as falas fica com a ideia de dificuldade (C).\n\n**Dados do INEP:** habilidade H6; dificuldade mediana (nota 603).",
        "Projete só os três primeiros quadros e peça que a turma preveja o final. Depois mostre o quarto e compare as previsões. Em seguida, leve a turma a um museu virtual e peça que cada aluno escolha uma obra em que \"se reconhece\" e explique por quê.",
        "Museus de todo o mundo oferecem visitas virtuais gratuitas desde a pandemia, e programas de mediação cultural discutem justamente como aproximar o público das obras.",
        recp("mem1-ingles", "assaad1i"),
        (MEM.format(n="1-ingles"), "https://plataformaassaad.com.br/questao-01-caderno-azul-do-enem-2024-ppl-dia-1-ingles/", PROVA_PDF)),
    "2-ingles": mc(
        "Notícia da BBC (2021) sobre o Kuwait: o Oriente Médio esquenta mais rápido que boa parte do mundo, e o país caminha para temperaturas *unbearable*. Com o termômetro acima de 53 °C, três cidadãos (um influenciador, um meteorologista e um servidor aposentado) deram o alerta. O texto termina falando da COP26, a conferência do clima de Glasgow.\n\nA pergunta: o que a palavra *unbearable* enfatiza?",
        "Quebre a palavra: **un-** (negação) + **bear** (suportar) + **-able** (que pode ser) = **insuportável**. E veja o que ela qualifica: *unbearable **temperatures***. O texto mostra o tamanho do problema (mais de 53 °C) e o alerta de quem mora lá. A palavra enfatiza que viver nesse calor está ficando **impossível de aguentar**. Resposta **A**.",
        {"A": "",
         "B": "A COP26 é chamada de \"crucial\" em outro parágrafo, por outra palavra. *Unbearable* não se refere a ela.",
         "C": "A rapidez aparece em *warming faster*, na mesma frase. Mas *unbearable* fala de **limite** (o que não se aguenta), não de **velocidade**. É o distrator mais próximo.",
         "D": "O meteorologista aparece dando o alerta, não sendo desacreditado. Não há descrença na previsão do tempo.",
         "E": "\"Mudanças na vida cotidiana\" está no texto, mas ligadas às metas de corte de emissões, não ao calor insuportável."},
        "Palavra destacada no comando? Sublinhe no texto **o que ela qualifica** e decomponha prefixo e sufixo (un-, -able, -less...).",
        [rec("mem2-ingles", "analise", "Memorize Vestibular")],
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Prefixo un- e sufixo -able: sentido de unbearable"),
         cl(ING, "Estudo do texto", "modos de organização da composição textual", "Notícia sobre calor extremo no Kuwait e COP26")],
        "**Objetivo:** inferir o efeito de sentido de um vocábulo a partir da sua formação e do contexto.\n\n**O que facilita:** a palavra é decomponível e vem colada a *temperatures*.\n\n**O que dificulta:** C usa uma ideia que está na mesma frase (aquecimento rápido); quem não separa \"rapidez\" de \"limite\" cai nela.\n\n**Dados do INEP:** habilidade H5; classificada como dificílima (nota 675). Vale notar o contraste: a Memorize considera o item fácil, mas a nota do INEP indica que muitos candidatos erraram, o que reforça o peso do distrator C.\n\n**Observação:** o caderno traz \"53°° C\" (grau duplicado), erro de impressão sem efeito na resolução.",
        "Monte com a turma uma lista de palavras com *un-* e *-able* (*unbelievable, unforgettable, unavoidable*) e peça que traduzam só pela decomposição. Depois, leia a notícia e discuta: o que acontece com o corpo humano acima de 50 °C?",
        "Ondas de calor extremo têm batido recordes no Oriente Médio, na Índia e também no Brasil. As conferências do clima (COPs) continuam discutindo metas de corte de emissões; a COP30 aconteceu em Belém, em 2025.",
        recp("mem2-ingles"),
        (MEM.format(n="2-ingles"), PROVA_PDF)),
    "3-ingles": mc(
        "Cartum da revista *The New Yorker*. Duas mulheres olham um bebê num berço cercado de aparelhos: móbile eletrônico, sensores, babá eletrônica, carrinho cheio de equipamentos, fios por toda parte. Uma delas diz: *\"But after this stage, we're planning to raise him without technology\"* (\"Mas depois desta fase, estamos planejando criá-lo sem tecnologia\").\n\nA pergunta: com que intenção o cartum junta texto e imagem?",
        "O humor vem do **choque entre a fala e a imagem**. A mãe promete um futuro \"sem tecnologia\", mas o presente do bebê está **lotado de aparelhos**. O *But* do início soa como resposta a uma crítica (\"mas depois vamos tirar\"). O cartum ironiza essa contradição e **questiona o excesso de aparatos eletrônicos** na vida das crianças desde o berço. Resposta **D**.",
        {"A": "Não há escola nem método de ensino no cartum. \"Criar\" (*raise*) aqui é educar em casa, não o modelo escolar.",
         "B": "O tom é o contrário: o cartum desconfia dos pais, que dizem uma coisa e fazem outra. Não há elogio.",
         "C": "Os objetos são aparelhos eletrônicos, não brinquedos, e o cartum critica esse uso em vez de estimulá-lo.",
         "E": "É a armadilha da palavra *planning*: ela vem ligada a *to raise him* (planejar como criar o filho), não a planejamento familiar (decidir ter ou não filhos)."},
        "Em cartum, pergunte: **o que a fala diz e o que a imagem mostra?** Quando os dois se contradizem, a crítica está nessa diferença.",
        [rec("mem3-ingles", "analise", "Memorize Vestibular"), rec("assaad3i", "E", "Plataforma Assaad")],
        [cl(ING, ARG, "função sociocomunicativa do gênero", "Cartum: ironia entre fala e imagem sobre tecnologia na criação dos filhos"),
         cl(ING, DIG, "a função social das novas tecnologias", "Excesso de aparelhos eletrônicos na primeira infância")],
        "**Objetivo:** reconhecer a crítica produzida pela combinação de linguagem verbal e não verbal.\n\n**O que facilita:** a imagem é exagerada e a contradição salta aos olhos.\n\n**O que dificulta:** quase nada; E pode atrair quem traduz *planning* isoladamente.\n\n**Dados do INEP:** habilidade H7; classificada como \"para não zerar\" (nota 441), uma das mais fáceis da prova.",
        "Peça que os alunos listem os aparelhos que aparecem no desenho e, ao lado, o que um bebê realmente precisa. Depois discuta recomendações de tempo de tela para crianças pequenas e como a publicidade vende \"tecnologia para bebês\".",
        "A Sociedade Brasileira de Pediatria e a OMS recomendam evitar telas para crianças muito pequenas. O debate sobre celulares nas escolas levou o Brasil a aprovar, em 2025, lei que restringe o uso de celulares por alunos.",
        recp("mem3-ingles", "assaad3i"),
        (MEM.format(n="3-ingles"), "https://plataformaassaad.com.br/questao-03-caderno-azul-do-enem-2024-ppl-dia-1-ingles/", PROVA_PDF)),
    "4-ingles": mc(
        "Cartum de Rob Cottingham. Um cachorro digita num computador e diz a outro cão: *\"On Facebook, 273 people know I'm a dog. The rest can only see my limited profile.\"* (\"No Facebook, 273 pessoas sabem que sou um cachorro. O resto só vê meu perfil limitado.\")\n\nO cartum brinca com um desenho famoso de 1993 (Peter Steiner, *The New Yorker*) cuja legenda dizia: \"Na internet, ninguém sabe que você é um cachorro\".\n\nA pergunta: o que o cartum critica?",
        "O cachorro **esconde quem é** da maioria das pessoas: só 273 sabem a verdade; o resto vê um **perfil limitado**, montado por ele. Ou seja, nas redes cada um controla o que mostra, e quem está do outro lado pode estar interagindo com alguém bem diferente do que imagina. O cartum critica a **manipulação dos perfis**, que pode colocar os usuários em **risco**. Resposta **C**.",
        {"A": "Não aparece nenhum aplicativo de compras nem produto para animais. Os cachorros são personagens, não clientes.",
         "B": "Ninguém ganha dinheiro com imagem de pet. O cachorro é o próprio usuário da rede.",
         "D": "*Limited* qualifica o **perfil** (configuração de privacidade), não o acesso à tecnologia. O cachorro usa o computador sem problema.",
         "E": "O número 273 é de quem **conhece a identidade real** dele, não de seguidores. Não há busca por mais seguidores."},
        "Num cartum que retoma outro famoso, pense no **original** e no que mudou. Aqui, o \"ninguém sabe\" virou \"só alguns sabem\": a identidade agora é **controlada pelo próprio usuário**.",
        [rec("nobody_dog", "enunciado"), rec("mem4-ingles", "analise", "Memorize Vestibular"), rec("assaad4i", "D", "Plataforma Assaad")],
        [cl(ING, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Perfil limitado e identidade oculta em rede social"),
         cl(ING, ARG, "função sociocomunicativa do gênero", "Cartum que retoma \"On the Internet, nobody knows you're a dog\"")],
        "**Objetivo:** identificar a crítica social de um cartum sobre redes sociais.\n\n**O que facilita:** a frase é curta e o tema (privacidade, perfis) é familiar.\n\n**O que dificulta:** D e E se apoiam em palavras do texto (*limited*, 273) usadas fora do sentido. Quem não conhece o cartum de 1993 pode não perceber a ideia de identidade escondida.\n\n**Dados do INEP:** habilidade H6; difícil (nota 622).",
        "Mostre o cartum original de 1993 e o de Cottingham lado a lado. Pergunte o que mudou na internet entre os dois. Em seguida, discuta golpes com perfis falsos e como checar se um perfil é verdadeiro.",
        "Golpes com perfis falsos e clonagem de contas de mensagens estão entre as fraudes digitais mais comuns no Brasil. Plataformas oferecem ferramentas de verificação, mas a orientação básica continua sendo desconfiar de quem não se conhece pessoalmente.",
        recp("nobody_dog", "assaad4i"),
        (MEM.format(n="4-ingles"), "https://plataformaassaad.com.br/questao-04-caderno-azul-do-enem-2024-ppl-dia-1-ingles/", "https://en.wikipedia.org/wiki/On_the_Internet,_nobody_knows_you%27re_a_dog")),
    "5-ingles": mc(
        "Poema de Shailja Patel, do livro *Migritude* (2010). O eu lírico conta que o pai fala **cinco línguas**: urdu, hindi, punjabi, kiswahili e gujarati, cada uma descrita com imagens bonitas (pavões dançando, fontes de água de rosas, orgulho ancestral). Então vem a virada: *yet English / shrinks / him / down / before white men / who think their flat cold spiky words / make the only reality* (\"mas o inglês o encolhe diante de homens brancos que acham que suas palavras planas, frias e pontudas formam a única realidade\").\n\nA pergunta: que questão o poema ressalta?",
        "Até o *yet*, o pai é rico em línguas e culturas. Depois dele, uma única língua, o inglês, o **diminui** (os versos com uma palavra só imitam esse encolhimento). E quem o diminui são homens que tratam a **própria língua como a única realidade**. O poema denuncia a **hegemonia linguística**: o domínio de uma língua sobre as outras, ligado a relações de poder. Resposta **B**.",
        {"A": "Pavões e fontes são imagens para mostrar a beleza das línguas. Não há tema ambiental.",
         "C": "Não aparece trabalho, emprego nem disputa por vagas.",
         "D": "As línguas aparecem como herança familiar, não como escolarização ou trajetória escolar.",
         "E": "É a armadilha mais forte: o poema está cheio de imagens artísticas. Mas elas são o **recurso** do poema, não o **assunto** dele."},
        "Em poemas com virada (*yet, but, however*), a tese costuma estar **depois** da conjunção. Leia com atenção o que vem depois dela.",
        [rec("migritude", "enunciado"), rec("mem5-ingles", "analise", "Memorize Vestibular")],
        [cl(ING, LIT, GEN, "Poema de Shailja Patel: plurilinguismo e hegemonia do inglês"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Línguas da diáspora indiana na África e poder linguístico")],
        "**Objetivo:** reconhecer, num poema em inglês, a crítica à hierarquia entre línguas.\n\n**O que facilita:** a virada com *yet* e a disposição dos versos, que encolhem visualmente.\n\n**O que dificulta:** E, porque o poema é muito imagético.\n\n**Dados do INEP:** habilidade H8; fácil (nota 544).",
        "Peça que os alunos listem as línguas faladas na família ou na comunidade (incluindo variedades regionais, línguas indígenas ou de imigrantes). Depois discuta: alguma delas \"encolhe\" quem fala em certos lugares? Ligue ao preconceito linguístico no Brasil.",
        "A ONU declarou 2022-2032 a Década Internacional das Línguas Indígenas. No Brasil, o debate sobre preconceito linguístico e sobre a valorização de línguas indígenas e de sinais é recorrente.",
        recp("migritude", "mem5-ingles"),
        (MEM.format(n="5-ingles"), "https://newint.org/blog/majority/2011/02/10/migritude", "https://wasafiri.org/content/emmanuel-iduma-interviews-shailja-patel/")),
    "1-espanhol": mc(
        "Poema \"Gente de sangre Aymara\", do peruano S. Huanca-Velásquez. O eu lírico chama aimarás e quéchuas a nunca esquecer os antepassados, que sofreram fome, frio, castigos e desprezo. Diz que há muito tempo quiseram fazer seu povo desaparecer, mas que ele **sempre voltará a aparecer**. Cita Túpac Catari (líder de uma rebelião indígena contra os espanhóis): \"a mim só matarão; depois de mim virão milhões\". E fecha: aimarás e quéchuas **viverão para sempre**.\n\nA pergunta: como a diversidade cultural aparece no poema?",
        "O poema nomeia **grupos étnicos** (aimarás, quéchuas) e repete a ideia de que, apesar de toda a violência, eles **resistem e continuam existindo** (\"seguirá apareciendo\", \"vivirán siempre\"). O sofrimento é o ponto de partida; o centro é a **resistência**. Por isso a diversidade cultural aparece na **valorização da resiliência de grupos étnicos**. Resposta **D**.",
        {"A": "\"Perenidade das pessoas\" é genérico. O poema não fala de pessoas em geral, mas de **povos indígenas** específicos; e a permanência vem ligada à luta.",
         "B": "O sofrimento aparece, mas como contexto. Além disso, \"cidadãos\" apaga a identidade étnica, que é o centro do poema.",
         "C": "Não há ritos nem práticas religiosas no texto.",
         "E": "A homenagem aos antepassados está na primeira parte. Mas o poema vira para o **futuro** (\"vivirán para siempre\"); E fica só com o começo."},
        "Quando a pergunta é sobre **diversidade cultural**, procure no texto **quais grupos** aparecem e **o que se diz** sobre eles.",
        [rec("tupac_katari", "enunciado"), rec("mem1-espanhol", "analise", "Memorize Vestibular")],
        [cl(ESP, LIT, GEN, "Poema aimará: resistência e permanência dos povos andinos"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Aimarás, quéchuas e a memória de Túpac Katari")],
        "**Objetivo:** reconhecer a representação da diversidade étnica num poema hispano-americano.\n\n**O que facilita:** os grupos são nomeados e a ideia de permanência se repete.\n\n**O que dificulta:** B e E pegam partes reais do texto (sofrimento, antepassados); o aluno precisa ver qual ideia organiza o poema todo.\n\n**Dados do INEP:** habilidade H8; difícil (nota 640).",
        "Mostre um mapa dos Andes com as regiões de fala aimará e quéchua. Peça que a turma marque no poema os verbos no futuro e discuta o efeito deles. Compare com a resistência de povos indígenas no Brasil.",
        "Aimará e quéchua são línguas oficiais na Bolívia e no Peru e estão entre as línguas indígenas mais faladas das Américas.",
        recp("tupac_katari", "mem1-espanhol"),
        (MEM.format(n="1-espanhol"), "https://en.wikipedia.org/wiki/T%C3%BApac_Katari", "https://es.wikipedia.org/wiki/T%C3%BApac_Katari")),
    "2-espanhol": mc(
        "Poema \"Una canción\", de Ernesto e Vicente. Um migrante fala com Deus (\"Señor\"): conta a violência no caminho pelo México (mutilações, estupros, sequestros), diz que não tem visto nem passaporte e repete pedidos: \"déjame ir contigo\", \"llévame contigo al cielo\", \"ayúdame\", \"no me cobres cuota\", \"no me asaltes, no me golpees\".\n\nA pergunta: que recurso, repetido, materializa a súplica e mostra a posição subalterna do imigrante?",
        "O poema repete o tempo todo a mesma estrutura: **\"Señor\"** (um **vocativo**, o chamamento a quem se fala) seguido de **verbos no imperativo** usados como pedido (*déjame, llévame, ayúdame, no me cobres, no me preguntes*). Quem só pode pedir, e pede a Deus o que os homens negam (visto, segurança), está numa posição de fragilidade. Resposta **A**.",
        {"B": "Os possessivos (*mi visa, nuestra sangre, nuestro destino*) aparecem, mas marcam pertencimento. Não são eles que constroem o pedido.",
         "C": "Ritmo é um efeito geral do poema, não o recurso concreto que forma a súplica.",
         "D": "Os adjetivos (*sangrienta, aburrida*) descrevem a violência; não fazem pedidos.",
         "E": "Há só duas perguntas no início. Não são recorrentes, e a súplica se faz com pedidos diretos, não com perguntas."},
        "Súplica, pedido, ordem e conselho em língua estrangeira costumam vir no **imperativo**. Se houver um nome chamado repetidamente, é um **vocativo**.",
        [rec("mem2-espanhol", "analise", "Memorize Vestibular"), rec("assaad2e", "correta", "Plataforma Assaad")],
        [cl(ESP, LE, "Gramática em contexto", "Vocativo \"Señor\" e imperativo como marcas de súplica"),
         cl(ESP, LIT, GEN, "Poema-canção sobre migrantes centro-americanos no México")],
        "**Objetivo:** relacionar recursos gramaticais (vocativo, imperativo) ao efeito de sentido do poema.\n\n**O que facilita:** \"Señor\" e os imperativos se repetem muitas vezes.\n\n**O que dificulta:** exige saber o nome dos recursos (vocativo, imperativo, possessivo).\n\n**Dados do INEP:** habilidade H7; dificuldade mediana (nota 598).",
        "Peça que os alunos sublinhem de uma cor todos os \"Señor\" e de outra todos os verbos no imperativo. Depois, que reescrevam um trecho trocando os pedidos por afirmações e comparem o efeito.",
        "A travessia do México por migrantes da América Central rumo aos Estados Unidos segue marcada por sequestros, extorsões e mortes, tema frequente de relatórios de organismos internacionais.",
        recp("mem2-espanhol", "assaad2e"),
        (MEM.format(n="2-espanhol"), "https://plataformaassaad.com.br/questao-02-caderno-azul-do-enem-2024-ppl-dia-1-espanhol/")),
    "3-espanhol": mc(
        "Trecho do prólogo de *Doce cuentos peregrinos*, de Gabriel García Márquez. Ele conta que escrever um conto exige tanto esforço quanto começar um romance, que o conto \"fragua o no fragua\" (dá liga ou não) e que, se não dá, muitas vezes é melhor recomeçar ou jogar fora. Cita uma frase: \"um bom escritor se aprecia mais pelo que rasga do que pelo que publica\". E confessa: \"é certo que não rasguei os rascunhos e as notas, mas fiz algo pior: **los eché al olvido**\".\n\nA pergunta: o que ele declara com essa expressão?",
        "Comece pelo pronome: **los** retoma *los borradores y las notas* (os rascunhos e as anotações). **Echar al olvido** é \"jogar no esquecimento\", deixar de lado. Ele não rasgou, mas também não usou: **abandonou** os rascunhos. Resposta **D**.",
        {"A": "O esforço de escrever contos aparece no começo do trecho, mas não é o que a expressão \"los eché al olvido\" diz.",
         "B": "Recomeçar é o conselho geral do texto para quando o conto não funciona. A expressão fala de outra coisa: o destino dos rascunhos.",
         "C": "Não há nada no texto sobre obras perdendo valor depois de publicadas.",
         "E": "É o oposto do que ele diz: \"no rompí los borradores\". Rasgar seria a atitude do \"bom escritor\" da citação; ele confessa ter feito \"algo pior\"."},
        "Em pergunta sobre expressão, descubra primeiro **a quem o pronome se refere** (*los*, *la*, *lo*). Aqui, *los* = os rascunhos.",
        [rec("doce_cuentos", "enunciado"), rec("mem3-espanhol", "analise", "Memorize Vestibular"), rec("centrogabo", "dica")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Expressão echar al olvido e retomada pronominal de borradores"),
         cl(ESP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Prólogo metalinguístico de García Márquez sobre o ofício de escrever")],
        "**Objetivo:** interpretar uma expressão idiomática a partir da referência do pronome e do contexto.\n\n**O que facilita:** o texto contrasta \"não rasguei\" com \"fiz algo pior\".\n\n**O que dificulta:** A e B são ideias verdadeiras do trecho, mas não o sentido da expressão; E inverte o texto para quem lê rápido.\n\n**Dados do INEP:** habilidade H5; dificílima (nota 703).",
        "Faça um quadro com expressões com *echar* (*echar de menos, echar la culpa, echar al olvido*) e peça frases de exemplo. Depois, discuta com a turma: vocês guardam rascunhos? O que se perde quando um texto é esquecido numa gaveta?",
        "Em 2024 foi publicado *En agosto nos vemos*, romance póstumo de García Márquez que ele havia deixado de lado e pedido que não fosse publicado, o que reacendeu o debate sobre o destino dos manuscritos abandonados por autores.",
        recp("doce_cuentos", "centrogabo"),
        (MEM.format(n="3-espanhol"), "https://es.wikipedia.org/wiki/Doce_cuentos_peregrinos", "https://centrogabo.org/gabo/contemos-gabo/el-prologo-que-gabriel-garcia-marquez-invento-para-enganar-sus-lectores")),
    "4-espanhol": mc(
        "Charge mexicana ligada a um artigo da Convenção sobre os Direitos da Criança (ONU, 1989): \"Tienes derecho a que respeten tu origen, costumbres y creencias\". Na imagem, uma menina diz a Xóchitl, uma menina indígena: \"Tens direito a falar na tua própria língua\". Um menino brinca: \"Que bom, porque se precisasses de outra língua, eu não te emprestava a minha! Guac!\" (fazendo careta, como se a língua dele fosse nojenta).\n\nA pergunta: o que a charge reivindica?",
        "A fala principal recorta, dentro do artigo, um direito específico: **falar a própria língua**. A piada do menino joga com o duplo sentido de *lengua* (idioma e órgão da boca), e isso reforça que o tema é **língua**. Xóchitl é um nome de origem náuatle, o que identifica a menina como indígena. A charge defende o direito ao uso das **línguas originárias** pelas crianças indígenas. Resposta **C**.",
        {"A": "A palavra *creencias* está no título, mas a charge não fala de religião. A fala destaca a língua.",
         "B": "Não aparece cidade nem ambiente urbano; a questão é o direito à língua, não a inclusão na cidade.",
         "D": "Não há brincadeira ou jogo tradicional em discussão; o humor é um trocadilho, não uma prática lúdica indígena.",
         "E": "Ninguém agride Xóchitl: a menina afirma o direito dela, e a piada do menino é sobre a própria língua (órgão). Não é o tema."},
        "Em charge com título amplo, veja **o que a fala recorta** do título. A resposta costuma ser esse recorte.",
        [rec("cdc_unicef", "enunciado"), rec("cdc_wiki", "A"), rec("mem4-espanhol", "analise", "Memorize Vestibular")],
        [cl(ESP, ARG, "função sociocomunicativa do gênero", "Charge sobre direitos linguísticos de crianças indígenas"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Línguas originárias do México e Convenção sobre os Direitos da Criança")],
        "**Objetivo:** identificar a reivindicação de uma charge a partir da relação entre título e falas.\n\n**O que facilita:** a fala é direta (\"derecho a hablar en tu propia lengua\").\n\n**O que dificulta:** A puxa pela palavra *creencias* do título.\n\n**Dados do INEP:** habilidade H8; fácil (nota 544). O artigo da Convenção que trata do direito de crianças indígenas à própria cultura, religião e idioma é o 30 (texto integral na página da UNICEF).",
        "Leia com a turma o artigo 30 da Convenção e peça que cada grupo crie uma charge sobre outro direito do mesmo artigo (cultura, religião). Ligue ao Brasil: quantas línguas indígenas são faladas aqui e quais escolas ensinam nelas?",
        "O México reconhece dezenas de línguas indígenas como nacionais. No Brasil, o Censo 2022 do IBGE fez o levantamento mais amplo já realizado sobre povos e línguas indígenas.",
        recp("cdc_unicef", "cdc_wiki"),
        (MEM.format(n="4-espanhol"), "https://www.unicef.org/brazil/convencao-sobre-os-direitos-da-crianca")),
    "5-espanhol": mc(
        "Notícia da ONU: Roxana Quispe Collantes, pesquisadora peruana, escreveu e defendeu sua tese de doutorado **em quéchua**, a língua dos incas. Ela diz que sonhava ver o quéchua entrar na academia e nas pesquisas científicas, porque é sua identidade, e que \"nenhuma língua é menos que outra\". A tese analisa o livro de poemas *Yawar*, de Andrés Alencastre Gutiérrez.\n\nA pergunta: o que a conquista dela revela?",
        "O texto destaca que o idioma dos incas \"havia chegado à mais alta esfera acadêmica\" e cita o sonho da autora de ver o quéchua **na academia**. A conquista mostra a **valorização de uma língua indígena no ambiente acadêmico**, lugar onde normalmente só circulam espanhol, inglês e outras línguas de prestígio. Resposta **C**.",
        {"A": "Reduz a conquista ao plano pessoal. O texto ressalta o significado coletivo: uma língua indígena entrando na universidade.",
         "B": "A infância aparece só como contexto biográfico (ela aprendeu a valorizar a língua desde criança). Não há defesa de aprender outras línguas na infância.",
         "D": "A mídia apenas noticiou o fato; o texto não trata de espaço maior para temas indígenas na imprensa.",
         "E": "A poesia é o **objeto** da tese, não o que a conquista revela."},
        "Pergunta sobre o que um fato **revela**: procure a frase do texto que diz por que ele é importante (aqui, \"llegado a la más alta esfera académica\").",
        [rec("quispe_guardian", "enunciado"), rec("quispe_unmsm", "correta"), rec("mem5-espanhol", "analise", "Memorize Vestibular")],
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Tese de doutorado defendida em quéchua"),
         cl(ESP, LE, "Compreensão global do texto", "Valorização de língua indígena na universidade")],
        "**Objetivo:** compreender o sentido social de um fato noticiado.\n\n**O que facilita:** a resposta está quase literal no texto.\n\n**O que dificulta:** A pode atrair quem lê a notícia como história de superação individual.\n\n**Observação:** a defesa da tese foi em 2019, segundo reportagem do *The Guardian*; a prova cita a notícia da ONU acessada em 2021.\n\n**Dados do INEP:** habilidade H6; fácil (nota 507).",
        "Pergunte à turma em quais línguas se produz ciência no Brasil e por que quase não se veem trabalhos em línguas indígenas. Apresente exemplos de pesquisadores indígenas brasileiros e de escolas indígenas bilíngues.",
        "Universidades brasileiras têm ampliado vagas e programas para estudantes indígenas, e já há trabalhos acadêmicos escritos em línguas indígenas no país.",
        recp("quispe_guardian", "quispe_unmsm"),
        (MEM.format(n="5-espanhol"), "https://www.theguardian.com/world/2019/oct/27/peru-student-roxana-quispe-collantes-thesis-inca-language-quechua", "https://letras.unmsm.edu.pe/noticias/roxana-quispe-collantes-obtiene-grado-de-doctor-tras-sustentar-tesis-en-lengua-quechua/")),
}

del F["2-ingles"]["distratores"]["A"]
salvar(PROVA, F)

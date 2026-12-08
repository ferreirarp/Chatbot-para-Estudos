#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 26 a 35."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D1_CD1"
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
TXT = "Estudo do texto"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
LIT = "Estudo do texto literário"
PSOC = "produção literária e processo social"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
PDV = "formas de apresentação de diferentes pontos de vista"
USOS = "relação entre usos e propósitos comunicativos"
GENERO = "função sociocomunicativa do gênero"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
COES = "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto"
FUN = "Funções da linguagem e comunicação (complemento)"
ARV = "Produção e recepção de textos artísticos"
CORP = "Estudo das práticas corporais"
DIG = "Estudo dos gêneros digitais"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/enem2021_1dia.aspx"
ELITE = "https://sisq.elitecampinas.com.br/GabaritoVestibulares/VisualizarProvaVestibularCompleta?vestibular=enem&ano=2021&sem_layout=&pagina=1&prova_vestibular_id=385189&fase="

novo("obj", "Resolução comentada do 1º dia do ENEM 2021 (Curso Objetivo)", OBJ, "comentario")
SLUG = {
    26: "considerando-se-operacoes-de-retomada-de-informacoes-na-estruturacao-texto-ha-interdependenci",
    27: "na-reportagem-sobre-os-50-anos-de-brasilia-de-debora-chaves-com-reproducao-fotografica-de-cadeir",
    28: "o-texto-relata-que-uma-rede-social-virtual-realizara-sua-maior-mudanca-de-design-dos-ultimos-anos-e",
    29: "no-texto-os-argumentos-apresentados-permitem-inferir-que-o-objetivo-autor-e-convencer-os-leitore",
    30: "ponto-de-vista-linguistico-defesa-da-norma-padrao-pelo-personagem-caracteriza-se-por",
    31: "de-acordo-com-o-texto-diversos-fatores-ao-longo-tempo",
    32: "no-texto-ha-marcas-da-funcao-da-linguagem-que-nele-predomina-essas-marcas-sao-responsaveis-por-col",
    33: "o-que-assegura-o-reconhecimento-desse-texto-em-quadrinhos-como-prefacio-e-oa",
    34: "no-texto-os-recursos-verbais-e-nao-verbais-empregados-tem-por-objetivo",
    35: "no-dialogo-descortinam-se-aspectos-da-condicao-da-mulher-em-meados-seculo-xix-o-ponto-de-vista",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
ASS26 = "https://plataformaassaad.com.br/?p=10219"
ASS32 = "https://plataformaassaad.com.br/?p=10270"
novo("ass26", "Questão 26: resolução comentada (Plataforma Assaad)", ASS26, "comentario")
novo("ass32", "Questão 32: resolução comentada (Plataforma Assaad)", ASS32, "comentario")
novo("sergio_rodrigues", "Sérgio Rodrigues (designer de móveis)", "https://pt.wikipedia.org/wiki/S%C3%A9rgio_Rodrigues_(designer)", "wikipedia")
novo("nova_california", "A Nova Califórnia (conto de Lima Barreto)", "https://pt.wikipedia.org/wiki/A_Nova_Calif%C3%B3rnia", "wikipedia")
novo("funcoes", "Funções da linguagem", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%B5es_da_linguagem", "wikipedia")
novo("skate", "Skate (inclui a invenção das rodas de uretano)", "https://pt.wikipedia.org/wiki/Skate", "wikipedia")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + tuple(extra) + (OBJ, ELITE)


INEP = "\n\n**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {d} (nota equivalente {n})."

F = {
    "26": mc(
        "O texto conta que o pesquisador Felipe Rissato descobriu, num jornal antigo de Florianópolis, uma letra de hino escrita por **Machado de Assis** em 1867. O começo diz: \"Das florestas em que habito / Solto um canto varonil: / Em honra e glória de Pedro / **O gigante do Brasil**\". Em seguida o texto explica: \"**O Pedro mencionado** é o imperador Dom Pedro II. **O bruxo do Cosme Velho** compôs a letra para o aniversário de 42 anos do monarca\".\n\nA pergunta: considerando as retomadas de informação, entre quais expressões há interdependência?",
        "\"O Pedro mencionado\" só faz sentido se o leitor lembrar do verso \"Em honra e glória de Pedro / O gigante do Brasil\": a expressão retoma esse Pedro, chamado de \"gigante do Brasil\" no hino. As duas expressões apontam para o mesmo referente (D. Pedro II) e uma depende da outra. Resposta **D**.",
        {"A": "\"É assim\" retoma a ideia do primeiro parágrafo inteiro (os papéis velhos que \"contam notícias\"), e não especificamente a expressão \"Os velhos papéis\".",
         "B": "\"Sobre o qual\" retoma \"um nome antigo\" (Machado), não \"algo novo\".",
         "C": "\"Por exemplo\" introduz um exemplo; não é uma expressão que retoma \"um nome antigo\".",
         "E": "É a armadilha. \"O bruxo do Cosme Velho\" é o apelido de **Machado de Assis**, não de D. Pedro II. As duas expressões estão próximas, mas falam de pessoas diferentes."},
        "Para cada par, pergunte: **as duas expressões falam da mesma coisa?** Se não, não há retomada entre elas.",
        [rec("ass26", "correta", "Plataforma Assaad"), rec("desc26", "E", "Descomplica")],
        [cl(LP, ASP, COES, "Coesão referencial: retomada por expressões nominais"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Epítetos: o gigante do Brasil, o bruxo do Cosme Velho")],
        "**Objetivo:** reconhecer relações de retomada (coesão referencial) entre expressões.\n\n**O que facilita:** o texto diz \"O Pedro mencionado\", indicando que ele já foi citado antes.\n\n**O que dificulta:** é preciso saber que \"bruxo do Cosme Velho\" é Machado de Assis; quem não sabe tende a ligá-lo ao imperador citado na frase anterior (E). O INEP classificou a questão como de dificuldade \"impossível\"." + INEP.format(h="H18", d="impossível", n=760),
        "Peça que a turma sublinhe com a mesma cor todas as expressões que se referem a Machado e, com outra cor, as que se referem a D. Pedro II. Depois confira os pares das alternativas.",
        "Novos textos inéditos de autores clássicos continuam aparecendo em acervos digitalizados de jornais, como a Hemeroteca Digital da Biblioteca Nacional.",
        recp("ass26", "obj"),
        fontes(26, ASS26)),
    "27": mc(
        "A imagem mostra cadeiras e poltronas do designer **Sérgio Rodrigues**: estruturas de madeira com linhas retas, assentos simples de couro ou palhinha. A reportagem sobre os 50 anos de Brasília diz que a revolução estética da capital levou os designers dos anos 1950 e 1960 a abandonar o gosto **rebuscado** pelo colonial e a criar um mobiliário contemporâneo, com madeiras nobres, couro e palhinha, numa tendência \"feita de **linhas retas e curvas suaves**, nos moldes da capital no Cerrado\".\n\nA pergunta: como os elementos da estética brasiliense aparecem nos móveis?",
        "Os móveis trocaram os enfeites do estilo colonial por formas limpas: poucas linhas, sem ornamento, retas combinadas a curvas suaves. A estética brasiliense **surge na simplificação das informações visuais de cada composição**. Resposta **E**.",
        {"A": "As linhas retas aparecem, mas o texto fala de linhas retas **e** curvas suaves. Ficar só com as retas é incompleto.",
         "B": "O rebuscado é justamente o que os designers **abandonaram**.",
         "C": "Os móveis da imagem são simétricos; as curvas são suaves, não assimétricas.",
         "D": "Os materiais são variados (madeira, couro, palhinha); não há unidade de matéria-prima."},
        "Compare o \"antes\" (colonial, rebuscado) e o \"depois\" (moderno). A palavra-chave do moderno é **simplicidade**.",
        [rec("sergio_rodrigues", "enunciado"), rec("desc27", "correta", "Descomplica")],
        [cl(ART, ARV, "Artes Visuais", "Design moderno brasileiro e a estética de Brasília"),
         cl(ART, ARV, "Conteúdos estruturantes das linguagens artísticas", "Linha e forma: simplificação visual")],
        "**Objetivo:** relacionar uma imagem de design a características estéticas descritas no texto.\n\n**O que facilita:** a oposição rebuscado × contemporâneo no texto.\n\n**O que dificulta:** A repete uma expressão do texto (linhas retas) e parece correta; C também usa palavras do texto (curvas suaves). É preciso ver que a ideia geral é a simplificação." + INEP.format(h="H12", d="dificílima", n=685),
        "Mostre uma cadeira de estilo colonial (com entalhes) e uma de Sérgio Rodrigues. Peça que a turma liste as diferenças e relacione com fotos de prédios de Oscar Niemeyer em Brasília.",
        "Peças de design modernista brasileiro dos anos 1950 e 1960 são hoje disputadas em leilões internacionais.",
        recp("sergio_rodrigues", "obj"),
        fontes(27)),
    "28": mc(
        "A nota \"Thumbs Up\" conta que o Facebook anunciou sua maior mudança de design em cinco anos: o feed de notícias deixa de ser o protagonista e os **Grupos** passam a ser o destaque, porque **mais de 1 bilhão de usuários** já entram nessa aba todo mês. O Marketplace também vai ganhar atenção. A nota comenta que a segmentação pode ajudar a ganhar dinheiro e que Zuckerberg falou em privacidade sem dar detalhes.\n\nA pergunta: o que esse fato revela sobre as tecnologias de informação e comunicação?",
        "A rede social mudou o design porque os usuários **já estavam** usando mais os grupos. A tecnologia se adaptou ao comportamento das pessoas. Ela **assimila os comportamentos dos usuários**. Resposta **B**.",
        {"A": "A privacidade foi citada, mas \"sem muitos detalhes\". Não é o que a mudança de design revela.",
         "C": "Os grupos podem gerar interação, mas o ponto é que a mudança **seguiu** o uso que já existia.",
         "D": "A nota diz que a segmentação **pode** ser uma porta para lucrar; é uma possibilidade comentada, não o que explica a mudança.",
         "E": "\"É o Orkut fazendo escola?\" é uma brincadeira; o texto não diz que as redes estão ficando iguais."},
        "Pergunte: **por que** a empresa mudou? O texto responde com um número de usuários. A mudança vem do comportamento deles.",
        [rec("desc28", "correta", "Descomplica")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Redes sociais que se adaptam ao comportamento dos usuários"),
         cl(LP, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Grupos e segmentação na rede social")],
        "**Objetivo:** inferir o que um fato do mundo digital revela sobre as tecnologias.\n\n**O que facilita:** o dado de 1 bilhão de usuários nos grupos.\n\n**O que dificulta:** A, C e D retomam assuntos que aparecem no texto (privacidade, interação, monetização)." + INEP.format(h="H28", d="difícil", n=630),
        "Peça que os alunos listem uma mudança recente num aplicativo que usam e investiguem se ela veio de um comportamento dos usuários.",
        "Redes sociais mudam o tempo todo seus algoritmos e formatos (vídeos curtos, comunidades) conforme o uso; o Facebook passou a se chamar Meta em 2021.",
        recp("obj"),
        fontes(28)),
    "29": mc(
        "O texto \"Reaprender a ler notícias\", do Observatório da Imprensa, diz que, depois da internet, não basta ler o que está escrito para estar bem informado: é preciso conhecer as **entrelinhas** e saber que **não há objetividade nem isenção absolutas**. \"Ter um pé atrás\" virou regra. Mas só desconfiar é passivo: é preciso ser **proativo**, investigar, estudar, procurar o que está oculto na notícia e ver o maior número possível de lados de um fato.\n\nA pergunta: o autor quer convencer os leitores a fazer o quê?",
        "Desconfiar, investigar, comparar lados, buscar o que está oculto: tudo isso é ter **postura crítica**. O autor quer que os leitores **adotem uma postura crítica em relação às informações recebidas**. Resposta **C**.",
        {"A": "O texto diz que não existe isenção absoluta; o leitor não deve confiar numa fonte \"comprometida com a verdade\", e sim investigar por conta própria.",
         "B": "Não há defesa dos grandes jornais; ao contrário, a desconfiança vale para primeira página, capa de revista e telejornal.",
         "D": "O texto não critica o jornalismo de antes da internet; diz que a forma de **ler** mudou.",
         "E": "O autor diz que a imparcialidade absoluta não existe; não faz sentido pedir que o leitor a valorize."},
        "Em textos que querem convencer, procure os verbos de ação dirigidos ao leitor: aqui, *investigar*, *estudar*, *procurar*.",
        [rec("desc29", "correta", "Descomplica")],
        [cl(LP, ARG, USOS, "Leitura crítica de notícias"),
         cl(LP, ARG, PDV, "Defesa de uma postura proativa do leitor")],
        "**Objetivo:** identificar a tese de um artigo de opinião.\n\n**O que facilita:** a frase \"é necessário ser proativo, ou seja, investigar, estudar\".\n\n**O que dificulta:** A e E soam como bons conselhos, mas contradizem a ideia de que não há isenção absoluta." + INEP.format(h="H23", d="fácil", n=527),
        "Dê à turma duas manchetes diferentes sobre o mesmo fato e peça que descubram o que cada uma destaca e o que deixa de fora.",
        "A circulação de desinformação em eleições e o uso de inteligência artificial para criar notícias falsas tornaram a leitura crítica ainda mais necessária.",
        recp("obj"),
        fontes(29)),
    "30": mc(
        "No conto \"A Nova Califórnia\", de Lima Barreto, o Capitão Pelino, mestre-escola de Tubiacanga, é \"gramático\": corrige até as maiores glórias nacionais. À tarde vai à botica conversar, mas quase não fala; só intervém quando alguém comete \"a menor incorreção\". Quando o agente do Correio diz \"Eu asseguro...\", Pelino emenda: \"Não diga 'asseguro', Senhor Bernardes; em português é garanto\". A conversa é interrompida a cada correção, e muitos se afastam, mas ele continua \"o seu apostolado de vernaculismo\".\n\nA pergunta: do ponto de vista linguístico, como se caracteriza a defesa da norma-padrão pelo personagem?",
        "Pelino corrige as pessoas numa conversa informal na farmácia, como se ali valessem as mesmas regras de um texto formal. Ele **desconsidera os diferentes níveis de formalidade nas situações de comunicação**. Resposta **E**.",
        {"A": "Pelino faz o contrário: valoriza as regras acima do conteúdo, interrompendo a conversa para corrigir.",
         "B": "O texto não liga a atitude dele a valores patrióticos; mostra uma mania de correção.",
         "C": "Ele não é nada complacente: corrige \"a menor incorreção\".",
         "D": "Ele **defende** a gramática normativa, não invalida os usos baseados nela."},
        "Pense na situação: uma conversa de fim de tarde na farmácia. O problema de Pelino não é saber gramática; é exigir linguagem formal onde ela não é necessária.",
        [rec("nova_california", "enunciado"), rec("desc30", "correta", "Descomplica")],
        [cl(LP, ASP, REG, "Adequação linguística e o purismo gramatical de Pelino"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Ironia de Lima Barreto contra o gramático")],
        "**Objetivo:** reconhecer a concepção de língua de um personagem purista.\n\n**O que facilita:** a cena da correção de \"asseguro\" numa conversa informal.\n\n**O que dificulta:** é preciso conhecer o conceito de adequação (níveis de formalidade), que não aparece no texto." + INEP.format(h="H27", d="difícil", n=637),
        "Encene com a turma: um aluno conversa sobre futebol e outro, no papel de Pelino, interrompe a cada frase. Depois discutam o que acontece com a conversa.",
        "O debate sobre \"corretores\" de português nas redes sociais e sobre preconceito linguístico segue ativo, com perfis de linguistas explicando a variação.",
        recp("nova_california", "obj"),
        fontes(30)),
    "31": mc(
        "O texto conta que o skate surgiu como lazer quando não havia ondas (\"surfinho\"), feito com eixos e rodinhas de patins pregados numa madeira, com rodas de borracha ou ferro. Em 1974, o engenheiro Frank Nasworthy descobriu o **uretano**, mais flexível e aderente. Isso permitiu novas manobras e possibilitou que **mais pessoas inexperientes** começassem a praticar, o que levou a campeonatos, marcas, fábricas e lojas.\n\nA pergunta: segundo o texto, o que diversos fatores fizeram ao longo do tempo?",
        "O skate começou improvisado e, com a roda de uretano, ficou mais fácil para iniciantes; depois vieram lojas e campeonatos. Mais gente passou a ter acesso à prática. Os fatores **contribuíram para a democratização do skate**. Resposta **A**.",
        {"B": "As lojas e fábricas são **consequência** da expansão do skate, não demandas comerciais dos skatistas.",
         "C": "O texto não fala de carreira profissional.",
         "D": "O skate surgiu nos dias sem ondas; não substituiu o surfe.",
         "E": "O texto não trata da autonomia dos praticantes; fala do acesso de mais pessoas."},
        "A frase \"possibilitou a um maior número de pessoas... começar a prática\" é a definição de **democratizar**.",
        [rec("skate", "enunciado"), rec("desc31", "correta", "Descomplica")],
        [cl(EF, CORP, "o esporte", "História do skate e ampliação do acesso"),
         cl(EF, CORP, "possibilidades de vivência crítica e emancipada do lazer", "Do surfinho ao esporte organizado")],
        "**Objetivo:** reconhecer a transformação histórica de uma prática corporal.\n\n**O que facilita:** a frase sobre as pessoas inexperientes.\n\n**O que dificulta:** quase nada; B atrai quem se fixa na última frase (lojas especializadas)." + INEP.format(h="H11", d="fácil", n=507),
        "Peça que a turma pesquise pistas públicas de skate na cidade e discuta: o acesso ao skate está democratizado onde vocês moram?",
        "O skate estreou nos Jogos Olímpicos em Tóquio (2021), com medalhas de Rayssa Leal, Kelvin Hoefler e Pedro Barros, e voltou ao pódio em Paris 2024.",
        recp("skate", "obj"),
        fontes(31)),
    "32": mc(
        "Na crônica \"Estojo escolar\", Carlos Heitor Cony conta que comprou pela TV um notebook \"top do top\". Ao abrir o embrulho, teve uma lembrança: seu primeiro estojo escolar, aos 5 anos, uma caixinha envernizada com lápis coloridos, apontador, régua e \"uma borracha para apagar meus erros\", de onde vinha um **cheiro gostoso** que nunca esqueceu. Já o notebook \"cheira vilmente a telefone celular\". Conclui: \"**Acho que piorei de estojo e de vida.**\"\n\nA pergunta: as marcas da função da linguagem que predomina no texto colocam em foco o quê?",
        "O texto está cheio de marcas do **eu**: primeira pessoa, lembranças, sensações (\"me tonteava de prazer\"), julgamentos (\"abominável\", \"vilmente\") e a conclusão pessoal \"acho que piorei\". Predomina a função **emotiva** (ou expressiva), que põe em foco o **enunciador** e sua atitude diante do que conta. Resposta **D**.",
        {"A": "Essa é a função **poética**. O texto tem linguagem trabalhada, mas ela serve para expressar os sentimentos do cronista.",
         "B": "Essa é a função **metalinguística**. O texto não fala da própria linguagem.",
         "C": "Essa é a função **referencial**. As informações (como era o estojo) importam pelo afeto que despertam, não por si.",
         "E": "Essa é a função **conativa** (apelativa). O texto não se dirige ao leitor para convencê-lo."},
        "Associe cada elemento a uma função: enunciador = emotiva; interlocutor = conativa; contexto = referencial; mensagem = poética; código = metalinguística. Depois procure as marcas de primeira pessoa e de opinião.",
        [rec("funcoes", "dica"), rec("ass32", "A", "Plataforma Assaad"), rec("desc32", "correta", "Descomplica")],
        [cl(LP, FUN, "Funções da linguagem", "Função emotiva na crônica de Carlos Heitor Cony"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Crônica memorialista")],
        "**Objetivo:** identificar a função da linguagem predominante e o elemento da comunicação que ela destaca.\n\n**O que facilita:** a primeira pessoa e a frase final.\n\n**O que dificulta:** as alternativas descrevem as funções sem nomeá-las; o aluno precisa saber a qual elemento cada uma se liga. A crônica é literária, o que atrai para a função poética (A)." + INEP.format(h="H19", d="dificílima", n=677),
        "Peça que cada aluno escreva um parágrafo sobre um objeto antigo da infância e outro sobre um objeto atual, imitando Cony. Depois identifiquem as marcas do \"eu\".",
        "A nostalgia de objetos analógicos (discos de vinil, câmeras de filme) virou tendência entre jovens, assunto frequente em reportagens sobre consumo.",
        recp("funcoes", "ass32", "obj"),
        fontes(32, ASS32)),
    "33": mc(
        "A história em quadrinhos, do livro *Artistas brasileiras*, de Ana Lemos, mostra as etapas de produção do próprio livro: \"A pesquisa foi o primeiro passo na produção deste livro\", seguida da seleção de informações e do roteiro, do desenho à tinta, da edição e colorização digital. No fim: \"Depois de todo trabalho, este livro só precisa de mais uma coisa: **ser lido**\", com duas pessoas lendo o livro.\n\nA pergunta: o que garante que esses quadrinhos sejam reconhecidos como prefácio?",
        "O prefácio é o texto que abre um livro e o **apresenta** ao leitor. Os quadrinhos falam \"deste livro\", contam como ele foi feito e terminam convidando à leitura. É a **função de apresentação do livro** que faz deles um prefácio. Resposta **A**.",
        {"B": "As imagens são simpáticas, mas não há apelo emocional que defina o gênero prefácio.",
         "C": "A descrição do processo criativo é o **conteúdo** dos quadrinhos, mas um texto que descreve um processo criativo não é, por isso, um prefácio. O que define o gênero é a função de abrir e apresentar o livro.",
         "D": "A mistura de trabalho manual e digital é um detalhe do processo, não a marca do gênero.",
         "E": "Usar quadrinhos não faz de um texto um prefácio; o livro todo é em quadrinhos."},
        "Para reconhecer um gênero, pergunte **para que** ele serve. Prefácio serve para apresentar o livro.",
        [rec("desc33", "correta", "Descomplica")],
        [cl(LP, ARG, GENERO, "Prefácio em quadrinhos: função de apresentação do livro"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "História em quadrinhos metalinguística")],
        "**Objetivo:** reconhecer um gênero textual pela sua função.\n\n**O que facilita:** a expressão \"este livro\" repetida e o convite final à leitura.\n\n**O que dificulta:** C descreve corretamente o conteúdo dos quadrinhos e atrai quem confunde assunto com função do gênero." + INEP.format(h="H4", d="difícil", n=676),
        "Leve à aula três prefácios de livros diferentes e peça que a turma liste o que eles têm em comum. Depois compare com os quadrinhos.",
        "Quadrinhos biográficos sobre artistas e cientistas mulheres se multiplicaram nos últimos anos como forma de dar visibilidade a trajetórias femininas.",
        recp("obj"),
        fontes(33)),
    "34": mc(
        "O infográfico do G1 \"Os riscos para crianças do uso do celular antes de dormir\" cita um estudo do King's College: essas crianças têm maior risco de obesidade, baixa imunidade, crescimento atrofiado e depressão. Mostra que a falta de sono reduz hormônios (melatonina, leptina, GH, cortisol) e que a luz da tela confunde o relógio biológico. No fim, **\"O que fazer?\"**: ficar de 30 minutos a 2 horas sem telas antes de dormir, reduzir a luz, e não basta deixar o telefone longe no quarto.\n\nA pergunta: qual o objetivo dos recursos verbais e não verbais?",
        "O infográfico mostra os riscos com desenhos e dados e termina com recomendações práticas (\"O que fazer?\"). O objetivo é **influenciar o leitor a mudar atitudes e hábitos considerados prejudiciais às crianças**. Resposta **B**.",
        {"A": "O infográfico usa informação científica, mas como base para orientar a mudança de hábito, e trata do uso **antes de dormir**, não do uso indiscriminado em geral.",
         "C": "Não há menção a exercícios físicos; os problemas vêm da falta de sono.",
         "D": "As medidas tratam do uso antes de dormir, não de desestimular o uso do telefone pelas crianças em geral.",
         "E": "O texto não sugere trocar o celular por brincadeiras."},
        "Infográficos com uma seção \"O que fazer?\" querem **mudar comportamentos**, não só informar.",
        [rec("desc34", "correta", "Descomplica")],
        [cl(LP, FUN, "Linguagem verbal e não verbal", "Infográfico sobre celular e sono infantil"),
         cl(LP, ARG, USOS, "Informação científica usada para mudar hábitos")],
        "**Objetivo:** reconhecer a finalidade de um infográfico.\n\n**O que facilita:** a seção \"O que fazer?\".\n\n**O que dificulta:** A atrai porque o texto cita um estudo científico." + INEP.format(h="H21", d="fácil", n=545),
        "Peça que a turma faça um infográfico com o mesmo formato (riscos + o que fazer) sobre outro hábito, como o uso de fones de ouvido em volume alto.",
        "Em 2025, o Brasil passou a restringir o uso de celulares nas escolas, e a Sociedade Brasileira de Pediatria recomenda limites de tempo de tela por idade.",
        recp("obj"),
        fontes(34)),
    "35": mc(
        "No conto \"Singular ocorrência\", de Machado de Assis, dois homens veem uma senhora de preto entrar na igreja e dar uma esmola. Um deles quer saber quem ela é: \"Está viúva, naturalmente?\" — \"Não.\" — \"O marido ainda vive?\" — \"Não é casada.\" — \"Solteira?\" — \"**Assim, assim.**\" O outro conta que hoje ela se chama \"D. Maria de tal\", mas em 1860 era a \"Marocas\"; não era costureira, nem proprietária, nem professora: \"**vá excluindo as profissões e chegará lá**\".\n\nA pergunta: que conceitos sobre a mulher o ponto de vista dos personagens manifesta?",
        "Os homens tentam \"classificar\" a mulher pela relação com um homem (viúva? casada? solteira?) e por uma profissão que eles insinuam ser malvista. Eles definem quem ela é e onde está na sociedade. A mulher **tem sua identidade e seu lugar referendados pelo homem**. Resposta **D**.",
        {"A": "A esmola aparece só como gesto na cena; os personagens não a interpretam como forma de dignificação.",
         "B": "O comentário \"conservada\" é sobre a aparência, mas não há ideia de que o estilo de vida dela a mantenha jovem.",
         "C": "Ela não é casada, e os personagens não falam do bem-estar dela.",
         "E": "O diálogo não diz que ela renunciou ao trabalho; insinua que sua \"profissão\" não era respeitável."},
        "Observe as perguntas que os homens fazem: todas definem a mulher a partir de um homem (marido) ou de um julgamento deles.",
        [rec("desc35", "correta", "Descomplica")],
        [cl(LP, LIT, PSOC, "A condição da mulher no século XIX em Machado de Assis"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Diálogo e insinuação em Singular ocorrência")],
        "**Objetivo:** reconhecer a visão sobre a mulher expressa pelos personagens.\n\n**O que facilita:** a sequência de perguntas sobre estado civil.\n\n**O que dificulta:** Machado insinua mais do que diz (\"Assim, assim\", \"vá excluindo as profissões\"); o aluno precisa ler as entrelinhas." + INEP.format(h="H17", d="mediana", n=581),
        "Peça que a turma reescreva o diálogo com duas mulheres falando sobre um homem. As perguntas seriam as mesmas? O que isso revela?",
        "Formulários e cadastros que perguntam o estado civil de mulheres, mas não o dos homens, são alvo de debate sobre igualdade de gênero.",
        recp("obj"),
        fontes(35)),
}

salvar(PROVA, F)

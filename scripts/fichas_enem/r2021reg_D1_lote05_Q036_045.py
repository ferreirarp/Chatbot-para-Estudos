#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 36 a 45."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D1_CD1"
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
PSOC = "produção literária e processo social"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
PDV = "formas de apresentação de diferentes pontos de vista"
USOS = "relação entre usos e propósitos comunicativos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
FUN = "Funções da linguagem e comunicação (complemento)"
ARV = "Produção e recepção de textos artísticos"
CORP = "Estudo das práticas corporais"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/enem2021_1dia.aspx"
ELITE = "https://sisq.elitecampinas.com.br/GabaritoVestibulares/VisualizarProvaVestibularCompleta?vestibular=enem&ano=2021&sem_layout=&pagina=1&prova_vestibular_id=385189&fase="
ESTR = "https://vestibulares.estrategia.com/portal/enem-e-vestibulares/enem/enem-2021-questoes-mais-dificeis-do-primeiro-dia/"

novo("obj", "Resolução comentada do 1º dia do ENEM 2021 (Curso Objetivo)", OBJ, "comentario")
novo("estr_dificeis", "ENEM 2021: as questões mais difíceis do primeiro dia (Estratégia Vestibulares)", ESTR, "comentario")
SLUG = {
    36: "romuald-hazoume-costuma-dizer-que-sua-obra-apenas-manda-de-volta-ao-oeste-o-refugo-de-uma-sociedade",
    37: "pela-analise-tema-e-dos-procedimentos-argumentativos-utilizados-na-letra-da-cancao-composta-por-g",
    38: "falando-ao-outro-o-eu-lirico-revela-se-vocalizando-um-desejo-que-remete-ao",
    39: "letras-de-samba-normalmente-se-caracterizam-por-apresentarem-marcas-informais-uso-da-lingua-n",
    40: "ao-descrever-uma-mulher-internada-em-um-hospital-psiquiatrico-o-narrador-compoe-um-quadro-que-expre",
    41: "na-construcao-soneto-cores-representam-um-recurso-poetico-que-configura-uma-imagem-com-qual",
    42: "obra-da-decada-de-1960-pertence-ao-movimento-artistico-pop-art-explora-beleza-e-sensualidad",
    43: "sequencia-dos-quadrinhos-conjuga-lirismo-e-violencia-ao",
    44: "o-fragmento-faz-uma-referencia-ironica-formas-de-divulgacao-e-circulacao-de-informacoes-em-uma-loc",
    45: "considerando-se-o-contexto-o-genero-e-o-publico-alvo-os-argumentos-trazidos-pela-autora-texto",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
ASS = {36: "10281", 38: "10286", 42: "10297", 43: "10299"}
for k, p in ASS.items():
    novo(f"ass{k}", f"Questão {k}: resolução comentada (Plataforma Assaad)", f"https://plataformaassaad.com.br/?p={p}", "comentario")
AG36 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/arte-africana/01-enem-2021-romuald-hazoume-costuma-dizer-que-sua-obra-apenas-manda-de-volta-ao-oeste-o-refugode-uma.php"
AG42 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/arte-contemporanea/01-enem-2021-a-obra-da-decada-de-1960-pertence-ao-movimento-artistico-pop-art-explora-a-beleza-e-a.php"
novo("ag36", "Questão 36: resolução comentada (Projeto Agatha Edu)", AG36, "comentario")
novo("ag42", "Questão 42: resolução comentada (Projeto Agatha Edu)", AG42, "comentario")
novo("cumbe", "Cumbe (romance gráfico de Marcelo D'Salete)", "https://pt.wikipedia.org/wiki/Cumbe_(romance_gr%C3%A1fico)", "wikipedia")
novo("papeis_avulsos", "Papéis Avulsos (livro de Machado de Assis que reúne O Alienista)", "https://pt.wikipedia.org/wiki/Pap%C3%A9is_Avulsos", "wikipedia")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + tuple(extra) + (OBJ, ELITE)


INEP = "\n\n**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {d} (nota equivalente {n})."

F = {
    "36": mc(
        "O Texto I mostra *Nanawax* (2009), de Romuald Hazoumé, artista do Benin: uma \"máscara\" feita com um **galão de plástico** descartado (o bico vira a boca, a alça vira o nariz) e tiras de tecido estampado como cabelo. O Texto II explica que as máscaras não foram feitas para serem usadas: exploram as possibilidades \"humanas\" dos recipientes plásticos jogados fora e chamam a atenção para o lixo acumulado nas cidades africanas. O artista diz que sua obra \"manda de volta ao oeste o refugo de uma sociedade de consumo\".\n\nA pergunta: o que a obra denota?",
        "Um galão de plástico, que era lixo, ganha nova função: vira escultura, máscara, rosto. O objeto muda de lugar e de sentido. É o **reposicionamento estético de objetos por meio da mudança de função**. Resposta **B**.",
        {"A": "A mistura de materiais (plástico e tecido) é justamente o que dá valor à obra; não há empobrecimento.",
         "C": "O texto diz que as máscaras não foram feitas para serem usadas; não há convite para o público completar a obra.",
         "D": "A obra chama a atenção para o lixo, mas o texto não fala de militância ecológica nem de temas que \"marcam o continente\". O foco é a transformação do objeto.",
         "E": "Usar lixo é uma escolha artística e crítica, não sinal de falta de recursos."},
        "Quando um artista usa objetos do dia a dia (lixo, utensílios), pense em **ressignificação**: o objeto ganha outro sentido ao virar arte.",
        [rec("ass36", "dica", "Plataforma Assaad"), rec("ag36", "D", "Projeto Agatha Edu"), rec("desc36", "correta", "Descomplica")],
        [cl(ART, ARV, "Artes Visuais", "Máscaras de Romuald Hazoumé feitas com galões descartados"),
         cl(ART, ARV, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte africana contemporânea e crítica ao consumo")],
        "**Objetivo:** reconhecer a ressignificação de objetos na arte contemporânea.\n\n**O que facilita:** o Texto II explica que as máscaras usam recipientes descartados.\n\n**O que dificulta:** D parece uma boa leitura (a obra fala de lixo), e muitos alunos associam lixo a ecologia; mas a alternativa afirma uma militância que o texto não descreve. O INEP classificou a questão como de dificuldade \"impossível\"." + INEP.format(h="H13", d="impossível", n=746),
        "Mostre também *A Fonte*, de Marcel Duchamp (1917), e peça que a turma compare: o que acontece com um objeto comum quando ele é levado para o museu?",
        "Em 2019, a Convenção de Basileia passou a controlar a exportação de resíduos plásticos, depois de denúncias de que países ricos enviavam seu lixo para países mais pobres.",
        recp("ass36", "ag36", "obj"),
        fontes(36, "https://plataformaassaad.com.br/?p=10281", AG36)),
    "37": mc(
        "A canção \"Comportamento geral\", de Gonzaguinha (1973), dá \"conselhos\" ao trabalhador: estampar sempre um ar de alegria, dizer que tudo melhorou, **rezar pelo bem do patrão** e esquecer que está desempregado, contentar-se com \"cerveja, samba\", **baixar a cabeça** e dizer \"muito obrigado\", fazer tudo o que for ordenado \"pelo bem da nação\", para ganhar \"um fuscão no juízo final / e diploma de bem-comportado\".\n\nA pergunta: qual o objetivo da letra?",
        "Os conselhos são absurdos de propósito (rezar pelo patrão estando desempregado, ganhar um fusca no juízo final). O compositor finge recomendar a obediência para mostrar o quanto ela é ridícula. O objetivo é **ironizar a incorporação de ideias e atitudes conformistas**. Resposta **A**.",
        {"B": "É a leitura literal. A canção finge defender os deveres, mas o exagero mostra que é ironia.",
         "C": "\"Rezar pelo bem do patrão\" é um dos exemplos irônicos; a letra não liga religião à solução de problemas.",
         "D": "O carnaval e o samba aparecem como distração oferecida ao povo; a crítica não é ao valor das festas.",
         "E": "A letra critica a indiferença e a passividade; não as defende."},
        "Quando uma letra dá conselhos exagerados (\"você deve baixar a cabeça\"), desconfie de **ironia**: o autor quer dizer o contrário.",
        [rec("desc37", "correta", "Descomplica")],
        [cl(LP, LIT, PSOC, "Canção de protesto na ditadura: ironia contra o conformismo"),
         cl(LP, ARG, PDV, "Ironia como estratégia argumentativa")],
        "**Objetivo:** reconhecer a ironia como procedimento argumentativo.\n\n**O que facilita:** o exagero de \"fuscão no juízo final\".\n\n**O que dificulta:** quase nada; B atrai quem lê ao pé da letra." + INEP.format(h="H23", d="fácil", n=519),
        "Lembre o contexto de 1973 (ditadura, \"milagre econômico\", lema \"Brasil, ame-o ou deixe-o\") e peça que a turma reescreva a letra como conselhos sinceros. Que diferença faz?",
        "Canções que usam ironia para criticar a obediência e a desigualdade continuam no rap e no funk brasileiros atuais.",
        recp("obj"),
        fontes(37)),
    "38": mc(
        "No poema de Hilda Hilst, o eu lírico pede ao ser amado: \"Se for possível, **manda-me dizer**: / — É lua cheia. A casa está vazia —\". Se isso acontecer, \"o paraíso há de ficar mais perto\". Pede que o outro mande buscá-lo se os dias estão longos e monótonos sem ele, \"e se te lembras do brilho das marés / de alguns peixes rosados / numas águas / e dos meus pés molhados\". Então, \"revestida de luz te volto a ver\".\n\nA pergunta: o desejo que o eu lírico vocaliza remete a quê?",
        "O eu lírico sonha com o reencontro e com um \"paraíso\", e esse sonho é feito de **lembranças** (a lua, as marés, os peixes rosados, os pés molhados). O desejo é de plenitude, de voltar \"revestida de luz\". Remete ao **sonho de autorrealização desenhado pela memória**. Resposta **C**.",
        {"A": "O \"se for possível\" é um pedido, não descrença. O poema termina com a certeza: \"te volto a ver\".",
         "B": "A \"monotonia\" é do **outro** (\"sem mim só vês monotonia\"). O eu lírico não fala de tédio, e sim de desejo.",
         "D": "Não há julgamento de quem se afastou; o tom é de convite amoroso.",
         "E": "O eu lírico não questiona o sentido do amor; ele o afirma e deseja revivê-lo."},
        "Em poemas de amor, separe o **sentimento do eu lírico** do que ele atribui ao outro. Aqui, a monotonia é do outro; o eu lírico sonha.",
        [rec("ass38", "correta", "Plataforma Assaad"), rec("estr_dificeis", "analise", "Estratégia Vestibulares")],
        [cl(LP, LIT, GEN, "Lirismo amoroso e memória em Hilda Hilst"),
         cl(LP, LIT, REP, "Imagens da natureza como lembrança afetiva")],
        "**Objetivo:** interpretar o desejo expresso pelo eu lírico.\n\n**O que facilita:** o final otimista (\"revestida de luz te volto a ver\").\n\n**O que dificulta:** a palavra \"autorrealização\" não combina, à primeira vista, com um poema de amor; e B usa a palavra \"monotonia\", que está no texto. O INEP classificou a questão como de dificuldade \"impossível\", e ela aparece entre as mais difíceis do dia na lista do Estratégia Vestibulares.\n\n**Atenção:** a página da Descomplica para esta questão indica a letra A, com um comentário que parece ser de outra questão (fala de \"falação\" e \"pros\", que são da questão 39). O gabarito oficial é C, o mesmo das resoluções da Plataforma Assaad e do Estratégia." + INEP.format(h="H16", d="impossível", n=735),
        "Peça que os alunos sublinhem as imagens de memória (lua, marés, peixes, pés molhados) e as de futuro (paraíso, luz). Depois discutam como as primeiras constroem as segundas.",
        "Hilda Hilst foi a autora homenageada da Flip em 2018, o que levou a novas edições de sua obra pela Companhia das Letras.",
        recp("ass38", "estr_dificeis", "obj"),
        (DESC.format(s=SLUG[38]), "https://plataformaassaad.com.br/?p=10286", ESTR, OBJ, ELITE)),
    "39": mc(
        "No samba \"Falso moralista\", de Nelson Sargento, o eu lírico desmascara um homem que condena a juventude, o teatro de revista, a arte moderna e as vedetes, e que \"por qualquer coisa deita logo **falação**\". Mas ele é visto toda sexta no Joá, vai \"**pros bailes** se acabar\", deixa a companheira para beber com os amigos e, na segunda, pede dispensa \"para ir ao oculista\" para curar a ressaca.\n\nA pergunta: quais são exemplos de marcas informais da língua na letra?",
        "\"Falação\" é uma palavra coloquial (conversa longa, sermão) e \"pros\" é a contração informal de \"para os\". As duas são marcas da fala do dia a dia. Resposta **A**.",
        {"B": "\"Você\" é o pronome de tratamento comum em todos os registros, e \"teatro de revista\" é o nome de um gênero teatral.",
         "C": "\"Perfeito\" e \"Carnaval\" são palavras da norma-padrão, sem marca de informalidade.",
         "D": "\"Bebe bem\" e \"oculista\" são formas aceitas na norma-padrão.",
         "E": "\"Curar\" e \"falso moralista\" também pertencem ao registro formal."},
        "Procure **contrações** (pra, pros, tá) e palavras típicas da conversa (falação, se acabar). São as marcas mais claras de informalidade.",
        [rec("desc39", "correta", "Descomplica")],
        [cl(LP, ASP, REG, "Marcas de informalidade em letra de samba"),
         cl(LP, LIT, PSOC, "Samba e crítica ao falso moralismo")],
        "**Objetivo:** identificar marcas de registro informal.\n\n**O que facilita:** \"pros\" é uma contração muito evidente.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova." + INEP.format(h="H25", d="para não zerar", n=429),
        "Peça que a turma reescreva duas estrofes em linguagem formal e cante as duas versões. O samba continua com o mesmo efeito?",
        "Nelson Sargento, sambista da Mangueira, morreu em 2021, vítima da covid-19, aos 96 anos.",
        recp("obj"),
        fontes(39)),
    "40": mc(
        "No texto \"Introdução a Alda\", de Maura Lopes Cançado, o narrador fala de Alda, internada num hospital psiquiátrico: dizem que ninguém mais a ama; a filha não a visita; puseram-na numa \"cidade triste de uniformes azuis e jalecos brancos\", onde lhe gritam e batem. Mas o narrador diz: \"**Eu amo-a**\". Ama-a quando a vê \"por trás das grades de um **palácio**, onde se refugiou **princesa**\", quando brinca na areia sem medo, \"uns pés descalços, uma mulher sem intenções\".\n\nA pergunta: que percepção o narrador expressa?",
        "O narrador transforma o hospício em \"palácio\" e Alda em \"princesa\", com imagens poéticas e afeto. A percepção dele nasce de um **mergulho lírico no espaço da segregação** (o hospital). Resposta **C**.",
        {"A": "O narrador denuncia o abandono, mas com tristeza e afeto, não com ironia.",
         "B": "Ele não se resigna: mostra a violência do hospital e contradiz o \"dizem\" com \"eu amo-a\".",
         "D": "O texto não explora os mistérios da mente; fala do abandono e do afeto por Alda.",
         "E": "A linguagem é poética e cheia de metáforas, não uma linguagem de lucidez ou de análise clínica."},
        "Observe as **metáforas**: palácio, princesa, reino. Elas mostram um olhar lírico sobre um lugar de sofrimento.",
        [rec("desc40", "correta", "Descomplica")],
        [cl(LP, LIT, REP, "Prosa poética sobre uma mulher internada em hospital psiquiátrico"),
         cl(LP, LIT, PSOC, "Literatura e manicômio: Maura Lopes Cançado")],
        "**Objetivo:** reconhecer o tom e a percepção do narrador.\n\n**O que facilita:** as imagens de palácio e princesa.\n\n**O que dificulta:** o vocabulário das alternativas (\"imersão lírica\", \"espaço da segregação\") é abstrato." + INEP.format(h="H17", d="mediana", n=590),
        "Conte que Maura Lopes Cançado escreveu a partir das próprias internações. Peça que a turma liste as duas visões do hospital no texto: a do \"dizem\" e a do \"eu\".",
        "A Lei da Reforma Psiquiátrica (Lei 10.216/2001) mudou o modelo de tratamento no Brasil, substituindo internações longas por serviços como os CAPS; o tema voltou ao debate com o livro e o documentário sobre o Hospital Colônia de Barbacena.",
        recp("obj"),
        fontes(40)),
    "41": mc(
        "No soneto \"O pavão vermelho\", de Sosígenes Costa, \"a alegria, este pavão vermelho, / está morando em meu quintal agora\". Ele pousa \"como um sol\" no joelho do eu lírico; é \"clarim de lacre\", \"festa de púrpura\", supera os pavões lá de fora; \"a cor vermelha chega a ser **sonora**\". E termina: \"Pavões lilases possuí outrora. / Depois que amei este pavão vermelho, / os meus outros pavões foram-se embora.\"\n\nA pergunta: com a imagem construída pelas cores, o que faz o eu lírico?",
        "O pavão vermelho é a **alegria** que agora mora no quintal do eu lírico; os pavões lilases (tristeza, melancolia de antes) foram embora. As cores fortes (vermelho, púrpura, lacre, sol) mostram uma vida plena. O eu lírico **metaforiza a conquista de sua plena realização**. Resposta **D**.",
        {"A": "O \"quintal\" é onde a alegria chegou, não um lugar de isolamento.",
         "B": "O pavão não é a natureza; é uma metáfora da alegria (\"a alegria, este pavão vermelho\").",
         "C": "A sinestesia (\"a cor vermelha chega a ser sonora\") existe no poema, mas é um **recurso**; a pergunta quer o que a imagem significa para o eu lírico.",
         "E": "Não há visão mística; o poema fala de alegria e de mudança de estado de espírito."},
        "Leia a primeira e a última estrofe juntas: \"a alegria, este pavão vermelho\" + \"os meus outros pavões foram-se embora\". A metáfora se resolve aí.",
        [rec("desc41", "correta", "Descomplica")],
        [cl(LP, LIT, GEN, "Metáfora e cor no soneto O pavão vermelho, de Sosígenes Costa"),
         cl(LP, LIT, REP, "Sinestesia e simbolismo das cores")],
        "**Objetivo:** interpretar a metáfora central de um soneto.\n\n**O que facilita:** o primeiro verso diz o que o pavão representa.\n\n**O que dificulta:** C descreve corretamente a sinestesia do verso \"a cor vermelha chega a ser sonora\" e atrai quem reconhece a figura." + INEP.format(h="H16", d="difícil", n=669),
        "Peça que cada aluno escolha um animal e uma cor para representar um sentimento e escreva uma quadra no estilo do soneto.",
        "Sosígenes Costa (1901-1968), poeta baiano, é menos conhecido que outros modernistas; questões como esta ajudam a divulgar autores fora do eixo Rio-São Paulo.",
        recp("obj"),
        fontes(41)),
    "42": mc(
        "A pintura *Garota com bola* (1961), de Roy Lichtenstein (Pop Art), mostra uma jovem de maiô segurando uma bola sobre a cabeça, sorrindo, numa pose de propaganda. O enunciado diz que a obra explora a beleza e a sensualidade do corpo feminino num momento de diversão e que a sociedade sempre \"inventou e reinventou o corpo como objeto de intervenções sociais\", conforme os valores de cada época.\n\nA pergunta: na reprodução desses preceitos, a erotização do corpo feminino tem sido constituída pelo quê?",
        "A garota não está jogando bola de verdade: sua pose, seu sorriso e seu gesto foram ensinados para agradar ao olhar (como numa propaganda). A sociedade ensina às mulheres como se mover, o que desejar e como se comportar para parecerem sensuais. É a **educação do gesto, da vontade e do comportamento**. Resposta **C**.",
        {"A": "A obra não mostra exercício físico; a bola é um acessório de pose.",
         "B": "Medicamentos e produtos estéticos não aparecem na obra nem no texto.",
         "D": "O texto não fala da construção de espaços para práticas corporais.",
         "E": "A cena é de lazer, mas a erotização vem do gesto e da pose, não de novas experiências de movimento."},
        "Olhe a imagem e pergunte: a pose é natural ou ensaiada? Erotização construída socialmente = corpo **educado** para ser visto de certo jeito.",
        [rec("ass42", "correta", "Plataforma Assaad"), rec("ag42", "A", "Projeto Agatha Edu"), rec("desc42", "D", "Descomplica")],
        [cl(EF, CORP, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Erotização do corpo feminino e educação do gesto"),
         cl(ART, ARV, "Artes Visuais", "Pop Art de Roy Lichtenstein e a imagem publicitária da mulher")],
        "**Objetivo:** relacionar uma obra de arte à construção social do corpo.\n\n**O que facilita:** a pose evidentemente ensaiada da garota.\n\n**O que dificulta:** a resposta é abstrata (\"educação do gesto, da vontade\"), enquanto A, B e D citam coisas concretas ligadas ao corpo. O INEP classificou a questão como de dificuldade \"impossível\"." + INEP.format(h="H10", d="impossível", n=768),
        "Peça que os alunos tragam anúncios atuais com mulheres e homens e comparem as poses. Quais gestos se repetem? Quem os ensinou?",
        "O debate sobre padrões de corpo nas redes sociais (filtros, poses, edição de fotos) e seus efeitos na autoestima de meninas é tema de pesquisas e de projetos de lei sobre publicidade.",
        recp("ass42", "ag42", "obj"),
        fontes(42, "https://plataformaassaad.com.br/?p=10297", AG42)),
    "43": mc(
        "Nos quadrinhos de *Cumbe*, de Marcelo D'Salete, um casal de escravizados está deitado na mata. Um recordatório diz: \"O Tata contou sobre o **calunga**, o mar que não acaba\". Ele diz à amada: \"Nana, se a gente beber a **nsanga** e enfrentar o calunga, podemos ficar juntos lá na outra terra.\" Outros quadros mostram escravizados trabalhando num engenho (\"Longe daqui...\") e as **costas marcadas de chibatadas** de um homem (\"...longe disso tudo\").\n\nA pergunta: como a sequência conjuga lirismo e violência?",
        "A cena amorosa (lirismo) aparece ao lado das marcas da violência da escravidão. Diante dela, o casal busca, nas crenças africanas (o Tata, o calunga, a nsanga), um jeito de ficar junto \"na outra terra\". Eles preservam sua cultura e sua identidade contra a escravidão. A sequência **acentua a resistência identitária dos povos escravizados**. Resposta **D**.",
        {"A": "O casal planeja ficar junto; o afeto se mantém e motiva a resistência.",
         "B": "As costas marcadas mostram a violência, mas a pergunta é sobre como o lirismo e a violência se **combinam**; mostrar os corpos marcados é só a metade violenta.",
         "C": "O casal não está abatido: faz planos e age.",
         "E": "Os personagens usam palavras e crenças de origem africana (Tata, calunga, nsanga); eles mantêm a ancestralidade, não estão separados dela."},
        "Repare nas palavras africanas da fala (calunga, nsanga, Tata). Elas mostram que os personagens **mantêm** sua cultura, mesmo escravizados.",
        [rec("cumbe", "enunciado"), rec("ass43", "correta", "Plataforma Assaad"), rec("desc43", "B", "Descomplica")],
        [cl(ART, ARV, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Resistência dos escravizados em Cumbe, de Marcelo D'Salete"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Lirismo e violência na sequência de quadrinhos")],
        "**Objetivo:** interpretar a articulação entre texto e imagem numa narrativa gráfica.\n\n**O que facilita:** a fala do casal sobre ficar junto \"na outra terra\".\n\n**O que dificulta:** é preciso entender o calunga (o mar, a travessia, a morte, na cosmologia banto) e ver a escolha do casal como resistência. B descreve um elemento real da imagem.\n\n**Dados do INEP:** o banco não traz nível de dificuldade calculado para esta questão (habilidade H13 de Linguagens). As resoluções consultadas (Descomplica e Plataforma Assaad) concordam com o gabarito D.",
        "Explique as palavras de origem banto do quadrinho e peça que a turma pesquise outras palavras do português com a mesma origem (cafuné, quilombo, moleque, caçula).",
        "*Cumbe* ganhou o prêmio Eisner em 2018 na edição norte-americana. A Lei 10.639/2003, que tornou obrigatório o ensino de história e cultura afro-brasileira, completou 20 anos em 2023.",
        recp("cumbe", "ass43", "obj"),
        fontes(43, "https://plataformaassaad.com.br/?p=10299")),
    "44": mc(
        "Em *O alienista*, de Machado de Assis, o narrador conta que Itaguaí, sem imprensa, divulgava notícias por cartazes ou pela **matraca**: um homem contratado andava pelas ruas tocando o instrumento e anunciava remédios, terras, sonetos, \"a melhor tesoura da vila\". Um vereador tinha fama de \"perfeito educador de cobras e macacos\" sem nunca ter domesticado nenhum, mas pagava a matraca todo mês. Algumas pessoas diziam ter visto cascavéis dançando no peito dele, \"**afirmação perfeitamente falsa**, mas só devida à absoluta confiança no sistema\".\n\nA pergunta: ao destacar a confiança da população no sistema da matraca, o narrador associa esse recurso à disseminação de quê?",
        "O exemplo do vereador mostra que a matraca espalhava uma fama falsa, e o povo acreditava tanto que até \"via\" o que nunca aconteceu. O narrador associa a matraca à disseminação de **informações não fidedignas**. Resposta **D**.",
        {"A": "Um vereador usa a matraca, mas para promover uma fama pessoal falsa, não uma campanha política.",
         "B": "A matraca anunciava produtos, mas o destaque do narrador é a **confiança** cega do povo, ilustrada por uma notícia falsa.",
         "C": "As notícias eram populares, mas o ponto da ironia é que eram falsas e mesmo assim acreditadas.",
         "E": "Remédios e terras podem ser úteis, mas o exemplo central é de mentira, não de utilidade pública."},
        "Ache o **exemplo** que o narrador escolhe para ilustrar a confiança no sistema: uma \"afirmação perfeitamente falsa\".",
        [rec("papeis_avulsos", "enunciado"), rec("desc44", "correta", "Descomplica")],
        [cl(LP, LIT, REP, "Ironia machadiana em O alienista"),
         cl(LP, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Da matraca às notícias falsas: confiança e desinformação")],
        "**Objetivo:** interpretar a ironia de um narrador sobre a circulação de informações.\n\n**O que facilita:** a expressão \"afirmação perfeitamente falsa\".\n\n**O que dificulta:** a lista de anúncios atrai para B." + INEP.format(h="H29", d="mediana", n=581),
        "Compare a matraca de Itaguaí com as correntes de mensagens em aplicativos. Peça que a turma liste o que é igual (confiança no meio, repetição) e o que mudou (velocidade, alcance).",
        "A desinformação em redes sociais e aplicativos de mensagem é alvo de regras do TSE nas eleições e de debates sobre a responsabilidade das plataformas.",
        recp("papeis_avulsos", "obj"),
        fontes(44)),
    "45": mc(
        "O texto de Carta Capital lembra o centenário do clarinetista **Abel Ferreira** e diz que o **choro** \"dá mostras de vivacidade\": é quase um paradoxo que essa \"riquíssima manifestação da genuína alma brasileira\" resista à falta de incentivos, à insensibilidade da mídia e à amnésia geral. Apresenta dados do músico (autodidata, autor de *Chorando baixinho*, parceiro de Pixinguinha) e cita Leonor Bianchi, da Revista do Choro, para quem a música instrumental fica longe do público por falta de divulgação nas escolas.\n\nA pergunta: considerando contexto, gênero e público, o que buscam os argumentos da autora?",
        "A autora chama o choro de \"riquíssima manifestação da genuína alma brasileira\", lembra um grande nome do gênero e mostra que ele resiste mesmo sem apoio. Os argumentos buscam **destacar a relevância histórica e a riqueza estética do choro no cenário musical brasileiro**. Resposta **C**.",
        {"A": "A falta de divulgação nas escolas é citada por Leonor Bianchi a respeito da música instrumental em geral, não como causa do desconhecimento de Abel Ferreira.",
         "B": "A falta de incentivos é mencionada, mas o texto não faz um pedido de investimentos; a guarda do acervo é só um dado.",
         "D": "Os dados biográficos servem para valorizar o choro, não são o objetivo do texto.",
         "E": "O texto até reconhece a preferência do público por outros gêneros, mas começa dizendo que o choro \"dá mostras de vivacidade\"; o foco é valorizá-lo."},
        "Procure os **adjetivos** que a autora usa para o assunto (\"riquíssima\", \"genuína\"). Eles mostram a posição dela.",
        [rec("desc45", "correta", "Descomplica")],
        [cl(LP, ARG, USOS, "Valorização do choro em texto jornalístico"),
         cl(ART, ARV, "Música", "Choro: Abel Ferreira e Pixinguinha")],
        "**Objetivo:** identificar a finalidade dos argumentos de um texto jornalístico.\n\n**O que facilita:** os adjetivos elogiosos ao choro.\n\n**O que dificulta:** cada alternativa errada pega um trecho real do texto (escolas, incentivos, biografia, preferência do público)." + INEP.format(h="H23", d="difícil", n=670),
        "Toque *Carinhoso*, de Pixinguinha, e *Chorando baixinho*, de Abel Ferreira. Pergunte quantos alunos já conheciam as músicas e discuta por quê.",
        "O choro foi reconhecido como patrimônio cultural imaterial do Brasil pelo Iphan em 2024.",
        recp("obj"),
        fontes(45)),
}

salvar(PROVA, F)

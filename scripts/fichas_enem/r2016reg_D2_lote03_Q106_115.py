#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 106 a 115 (Linguagens)."""
from base import cl, mc, salvar
from r2016reg_D2_comum import ART, POR, PROVA, fontes, inep, nota, recs, recsp, sem_fonte

GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
DIG = "Estudo dos gêneros digitais"
LIT = "Estudo do texto literário"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
ASSOC = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"

DIVERG_112 = ("\n\n**Fonte:** a página desta questão no Descomplica apareceu numa busca, mas o resumo exibido parecia "
              "repetir a alternativa C; como não pudemos abrir a página para conferir a letra, ela ficou só entre as "
              "fontes consultadas. Resolvemos por dois caminhos: (1) o narrador passa do ponto de vista do dono para o da "
              "galinha (\"Também a galinha, coitada, não compreendia nada\"); (2) eliminamos A, B, C e E porque o texto "
              "não se apoia na descrição do sítio nem embaralha o tempo. Os dois levam à letra D, que é o gabarito oficial.")

F = {
    "106": mc(
        "Texto da *Veja* (2013): \"Até que ponto replicar conteúdo é crime?\" Para um pesquisador americano, internet e pirataria são inseparáveis: há pouca infraestrutura para controlar quem é dono dos arquivos, o que \"acabou com o controle sobre a propriedade\". Distribuir cópias sem autorização pode ser crime, mas nem sempre lesa os autores: Paulo Coelho publicou *O alquimista* para download gratuito e viu as vendas do livro em papel explodirem.\n\nA pergunta: o que o impacto da internet propicia?",
        "O texto mostra que a internet tornou difícil controlar a propriedade dos arquivos e que a cópia gratuita pode até ajudar o autor. Isso obriga a repensar a ideia de que copiar é sempre prejudicial: a internet propicia a **reavaliação do conceito de propriedade intelectual**. Resposta **D**.",
        {"A": "O texto não diz que a pirataria ficou banal; discute se replicar é sempre crime.",
         "B": "Não há medidas a favor dos editores.",
         "C": "Leis contra crimes eletrônicos não são mencionadas.",
         "E": "O caso de Paulo Coelho mostra um efeito nas vendas, não uma ampliação geral do acesso a autores conhecidos."},
        "O texto começa com uma pergunta: \"Até que ponto replicar conteúdo é crime?\". O que essa pergunta põe em discussão?",
        recs(106),
        [cl(POR, DIG, "a função social das novas tecnologias", "Internet, pirataria e direitos autorais"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Exemplo (Paulo Coelho) como argumento")],
        "**Objetivo:** identificar a tese de um texto jornalístico.\n\n**O que facilita:** a pergunta do início já indica a discussão.\n\n**O que dificulta:** A e E parecem conclusões possíveis, mas o texto não afirma nenhuma delas."
        + nota(106) + inep(106),
        "Organize um debate: músicos e escritores perdem ou ganham com a cópia gratuita na internet?",
        "Plataformas de streaming e licenças livres (como Creative Commons) mudaram a forma de remunerar autores.",
        recsp(106),
        fontes(106)),
    "107": mc(
        "Trecho de *Nihonjin*, de Oscar Nakasato: Hideo, imigrante japonês, mantém as tradições em casa. No almoço de domingo, senta-se à **cabeceira**; os filhos homens ficam à direita e à esquerda, por ordem de idade; a esposa e as filhas **aguardam de pé**. O filho Haruo reclama: as mulheres deviam sentar-se, \"porque não era o homem melhor que a mulher\". A mãe se cansa dos protestos.\n\nA pergunta: que contexto o narrador mostra?",
        "A disposição à mesa reproduz uma **hierarquia**: o pai no topo, os filhos homens por idade, as mulheres de pé. Haruo percebe e contesta essa desigualdade. O **lugar à mesa metaforiza uma estrutura de poder**. Resposta **E**.",
        {"A": "A fidelidade ao imperador aparece como tradição, não como fonte de prestígio pessoal.",
         "B": "Só Haruo reclama; a mãe e as irmãs continuam de pé. As novas gerações não abandonam os hábitos.",
         "C": "A refeição reúne a família, mas o foco do trecho é a desigualdade de lugares, não a união.",
         "D": "O conflito de gênero continua: a mãe ignora os protestos e as mulheres seguem de pé."},
        "Desenhe a mesa com o lugar de cada pessoa. O que essa organização mostra?",
        recs(107),
        [cl(POR, LIT, "produção literária e processo social", "Imigração japonesa e hierarquia familiar em Nihonjin"),
         cl(POR, LIT, REPR, "Espaço como metáfora de relações de poder")],
        "**Objetivo:** interpretar um elemento da narrativa como metáfora.\n\n**O que facilita:** o narrador descreve a mesa com detalhes.\n\n**O que dificulta:** B e D supõem uma mudança que o texto não mostra."
        + nota(107) + inep(107),
        "Peça que a turma pesquise a história da imigração japonesa no Brasil e compare com a experiência de outros grupos.",
        "O Brasil tem a maior comunidade de descendentes de japoneses fora do Japão, e a divisão de tarefas domésticas entre homens e mulheres segue em debate.",
        recsp(107),
        fontes(107)),
    "108": mc(
        "Texto de apresentação do livro *Madeira de ponta a ponta*: a Amazônia expõe dilemas, como a exploração da madeira. \"Com o olhar jornalístico, crítico e ao mesmo tempo didático, adentramos a Amazônia\"; o livro, \"guiado como uma reportagem\", revela fraudes na cadeia da madeira e iniciativas de boas práticas.\n\nA pergunta: para que os autores escreveram o texto?",
        "O texto descreve o conteúdo e a abordagem da obra (\"a obra revela\", \"adentramos a Amazônia\", \"lapidamos estatísticas\"): é uma apresentação. Os autores querem **apresentar informações e comentários sobre o livro**. Resposta **A**.",
        {"B": "O texto não noticia descobertas científicas; fala de um livro jornalístico.",
         "C": "Boas práticas são citadas como conteúdo do livro; o texto não é uma defesa delas.",
         "D": "O livro revela fraudes, mas o texto não ensina a combatê-las.",
         "E": "Parcerias não são mencionadas."},
        "Repare nas expressões \"a obra\", \"o livro\", \"adentramos\". De que o texto fala?",
        recs(108),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Texto de apresentação de livro"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Propósito comunicativo: divulgar e comentar uma obra")],
        "**Objetivo:** reconhecer a finalidade de um texto de apresentação.\n\n**O que facilita:** o nome do livro e as referências à obra.\n\n**O que dificulta:** C e D tratam de temas do livro e podem confundir quem não separa o assunto do livro do objetivo do texto."
        + nota(108) + inep(108),
        "Peça que cada aluno escreva o texto de apresentação de um livro que leu, como se fosse a orelha da capa.",
        "A rastreabilidade da madeira e o desmatamento ilegal na Amazônia continuam no centro da política ambiental brasileira.",
        recsp(108),
        fontes(108)),
    "109": mc(
        "Campanha \"Parada pela vida\": um painel de fotos alterna imagens de uma avenida vazia e imagens de um celular com mensagens. Numa das fotos da avenida, pequena, aparece **uma criança atravessando**. Embaixo: **SE VOCÊ NÃO PERCEBEU A CRIANÇA AQUI, IMAGINE NO TRÂNSITO.** \"Trânsito sem celular. Atenda a esse chamado. Seja você a mudança no trânsito.\"\n\nA pergunta: para que serve a combinação de elementos verbais e não verbais?",
        "As imagens repetidas de celulares distraem o olhar e o leitor tende a não notar a criança. A frase revela o \"truque\" e faz o leitor sentir na pele o efeito da distração. O alvo é quem dirige: \"Trânsito sem celular\". A estratégia busca **influenciar o comportamento de motoristas em relação ao uso de celular no trânsito**. Resposta **D**.",
        {"A": "Não há referência ao governo; a campanha fala diretamente com o leitor.",
         "B": "A criança é um exemplo do que pode ser atropelado; a campanha não diz que celular causa atropelamentos de crianças em geral.",
         "C": "O alvo é quem dirige (\"imagine no trânsito\"); pedestres não são orientados.",
         "E": "A campanha trata de uma distração específica (o celular), não de qualquer falta de atenção."},
        "Procure a criança na imagem. Você a viu de primeira? É isso que a campanha quer mostrar.",
        recs(109),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Campanha de trânsito: imagem que testa a atenção do leitor"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Estratégia argumentativa em campanha de conscientização")],
        "**Objetivo:** reconhecer a estratégia argumentativa de uma campanha.\n\n**O que facilita:** o slogan \"Trânsito sem celular\".\n\n**O que dificulta:** C e E são próximas; é preciso perceber que o público-alvo é o motorista e o tema é o celular."
        + sem_fonte("a frase \"imagine no trânsito\" se dirige a quem dirige, e o slogan pede trânsito sem celular",
                    "eliminamos A (governo não aparece), B (generaliza o exemplo), C (pedestres não são o alvo) e E (o tema é o celular, não qualquer distração)", "D")
        + inep(109),
        "Faça com a turma o teste: mostre a imagem por 3 segundos e pergunte quem viu a criança.",
        "O Código de Trânsito Brasileiro considera infração gravíssima segurar ou manusear o celular ao dirigir.",
        recsp(109),
        fontes(109)),
    "110": mc(
        "Crônica *Pérolas absolutas*, de Heloisa Seixas: uma partícula invade a ostra; a ostra reage e passa anos secretando o nácar, \"com uma paciência de fundo de mar\", até formar a pérola. \"As pérolas são, assim, o resultado de uma contaminação. A arte por vezes também. A arte é quase sempre a transformação da dor. [...] Escrever é preciso. É preciso continuar secretando o nácar, formar a pérola que talvez seja imperfeita, que talvez jamais seja encontrada\".\n\nA pergunta: que percepção a imagem da pérola configura?",
        "A pérola se forma aos poucos, \"por anos a fio\", como reação a algo que entra na ostra. Do mesmo modo, escrever é um trabalho contínuo (\"é preciso continuar secretando o nácar\") de transformar a própria dor em arte. A imagem **concebe a criação literária como trabalho progressivo e de autoconhecimento**. Resposta **C**.",
        {"A": "A dor é ponto de partida, mas o texto não valoriza o esquecimento; diz que a pérola pode ficar esquecida, mas ainda assim é \"absoluta\".",
         "B": "Não há conflito entre novo e exótico.",
         "D": "A pérola talvez nunca seja achada, mas o trabalho é descrito como paciente e contínuo, não como algo involuntário e sem autoria.",
         "E": "O texto fala do trabalho de transformação, não de um efeito introspectivo causado pelo desconhecido."},
        "Observe as expressões de tempo: \"por anos a fio\", \"aos poucos\", \"continuar\". O que elas dizem sobre escrever?",
        recs(110),
        [cl(POR, LIT, ASSOC, "Metáfora da pérola: criação literária como trabalho contínuo"),
         cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Crônica metalinguística sobre a escrita")],
        "**Objetivo:** interpretar uma metáfora sobre o fazer literário.\n\n**O que facilita:** a autora explicita a comparação (\"A arte por vezes também\").\n\n**O que dificulta:** A e D usam palavras do texto (dor, encerrada no fundo do mar) com sentido distorcido; a questão é das mais difíceis da prova."
        + nota(110) + inep(110),
        "Peça que os alunos criem uma metáfora própria para o ato de escrever e expliquem a comparação em um parágrafo.",
        "Escritores costumam relatar em entrevistas que transformam experiências difíceis em literatura.",
        recsp(110),
        fontes(110)),
    "111": mc(
        "Trecho da canção *Querido diário*, de Chico Buarque: \"Hoje topei com alguns conhecidos meus / Me dão bom-dia, cheios de carinho / [...] Eles têm pena de eu viver sozinho\"; \"Hoje o inimigo veio me espreitar / [...] Mas eu não quebro porque sou macio, viu\".\n\nA pergunta: que característica do gênero diário aparece na letra?",
        "O diário é um texto em que a pessoa narra o próprio dia e reflete sobre si. A canção começa com \"Hoje...\", conta o que aconteceu e comenta como o eu se vê (\"eles têm pena de eu viver sozinho\", \"eu não quebro porque sou macio\"). É uma **narrativa autorreflexiva**. Resposta **E**.",
        {"A": "O diário é escrito para si mesmo; os conhecidos aparecem como personagens, não como interlocutores com quem se dialoga.",
         "B": "Os verbos estão no presente e no pretérito (topei, veio, armou), não no infinitivo.",
         "C": "O tom poético é da canção, não uma característica do gênero diário.",
         "D": "Rimas são próprias da canção, não do diário."},
        "Pense no que alguém escreve num diário: o que aconteceu no dia e o que sente sobre isso.",
        recs(111),
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Gênero diário dentro de uma canção"),
         cl(POR, LIT, ASSOC, "Intergenericidade: canção com forma de diário")],
        "**Objetivo:** reconhecer traços de um gênero num texto de outro gênero.\n\n**O que facilita:** o título e o \"Hoje\" que abre as estrofes.\n\n**O que dificulta:** C e D são características da canção, não do diário."
        + nota(111) + inep(111),
        "Peça que a turma reescreva a letra como uma página de diário em prosa e compare o que se perdeu e o que ficou.",
        "Diários pessoais ganharam versões digitais em blogs, vlogs e stories, que também narram o dia a dia em primeira pessoa.",
        recsp(111),
        fontes(111)),
    "112": mc(
        "Conto *Galinha cega*, de João Alphonsus: o dono (um menino) examina os olhos da galinha branquinha, que bica o chão desorientada; ele joga mais milho, sem entender o que acontece, e \"nem por sombra imaginou que era a cegueira irremediável que principiava\". Depois o texto passa à galinha: \"Também a galinha, coitada, não compreendia nada [...] Por que não vinham mais os dias luminosos em que procurava a sombra das pitangueiras?\"\n\nA pergunta: que recurso o narrador explora?",
        "O narrador mostra a cena **primeiro pelo olhar do dono**, aflito e sem entender, e **depois pelo olhar da própria galinha**, que sente falta da luz. Os dois pontos de vista são apresentados com carinho (\"coitada\", \"graças a Deus\"). O recurso é a **apropriação de diferentes pontos de vista, incorporados afetivamente**. Resposta **D**.",
        {"A": "Há elementos rurais (milho, terreiro, pitangueiras), mas a expressividade do trecho vem da mudança de olhar, não da descrição do campo.",
         "B": "O quintal é só o cenário; o texto não o caracteriza como espaço de descobertas.",
         "C": "O tempo é linear; não há confusão intencional na marcação do tempo.",
         "E": "O conflito (a cegueira) não é fragmentado; vai sendo revelado aos poucos."},
        "Compare o primeiro e o segundo parágrafo: quem \"vê\" a cena em cada um?",
        recs(112),
        [cl(POR, LIT, REPR, "Foco narrativo: alternância entre o olhar do dono e o da galinha"),
         cl(POR, LIT, ASSOC, "Conto de João Alphonsus: lirismo e afetividade")],
        "**Objetivo:** identificar recursos de foco narrativo.\n\n**O que facilita:** a frase \"Também a galinha, coitada, não compreendia nada\" marca a troca de perspectiva.\n\n**O que dificulta:** A e B descrevem o cenário de forma correta, mas não explicam a expressividade do trecho."
        + DIVERG_112 + inep(112),
        "Peça que os alunos recontem uma cena curta duas vezes, cada vez pelo olhar de uma personagem diferente.",
        "Narrativas contadas do ponto de vista de animais aparecem em livros e filmes de sucesso e ajudam a discutir empatia.",
        recsp(112),
        fontes(112)),
    "113": mc(
        "Poema *Sem acessórios nem som*, de Armando Freitas Filho: \"Escrever só para me livrar / de escrever\"; \"Mas tudo desafina: / o pensamento pesa / tanto quanto o corpo / enquanto **corto os conectivos / corto as palavras rentes / com tesoura de jardim / cega e bruta** / com facão de mato\". E: \"a marca deste corte / tem que ficar / nas palavras que sobraram\".\n\nA pergunta: que concepção de atividade poética o texto põe em evidência?",
        "O título (\"sem acessórios\") e o miolo do poema mostram o poeta **cortando**: conectivos, palavras, com ferramentas \"cegas e brutas\". E o corte deve deixar marca no que sobrou. A atividade poética é um **agressivo trabalho de supressão**, presente em \"corto as palavras rentes / com tesoura de jardim / cega e bruta\". Resposta **C**.",
        {"A": "O desejo de \"se livrar de escrever\" aparece no começo, mas o centro do poema é o trabalho de corte.",
         "B": "O \"atalho aberto a talhe de foice\" também é resultado do corte, não um percurso imprevisível.",
         "D": "\"Tudo desafina\" mostra dificuldade, mas não uma frustração final com o poema.",
         "E": "O poema não trata da inspiração; trata do trabalho de lapidar o texto."},
        "Conte quantas vezes aparecem verbos e objetos de cortar (corto, tesoura, facão, foice). Esse é o centro do poema.",
        recs(113),
        [cl(POR, LIT, ASSOC, "Metapoesia: escrita como corte e supressão"),
         cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Poesia contemporânea: Armando Freitas Filho")],
        "**Objetivo:** reconhecer a concepção de poesia expressa num metapoema.\n\n**O que facilita:** o título e as imagens de corte se repetem.\n\n**O que dificulta:** todas as alternativas citam versos reais do poema; é preciso escolher o que representa a ideia central."
        + nota(113) + inep(113),
        "Dê aos alunos um parágrafo longo e peça que o transformem em poema cortando o máximo de palavras sem perder o sentido.",
        "Oficinas de escrita criativa costumam ensinar a revisão como corte, a mesma ideia defendida no poema.",
        recsp(113),
        fontes(113)),
    "114": mc(
        "Foto e texto sobre **A origem da obra de arte** (2002), de Marilá Dardot, em Inhotim (MG): 1 500 letras em forma de vasos de cerâmica ficam num gramado; o espectador encontra terra, sementes e ferramentas e é **convidado a compor palavras e frases e distribuí-las pelo campo**, plantando-as. \"Plantar palavras, semear ideias é o que nos propõe o trabalho.\"\n\nA pergunta: por que a obra mostra a arte como possibilidade de experimentação e construção?",
        "A obra só se completa quando **o público age**: escolhe letras, forma palavras, planta sementes. Quem visita deixa de ser só observador e passa a construir a obra. Por isso **o observador atua como seu criador**. Resposta **B**.",
        {"A": "Estar ao ar livre é uma característica do local, não o que torna a obra experimental.",
         "C": "A integração com o espaço botânico é real, mas não explica a função de construção pelo público.",
         "D": "O plantio é um meio; o que importa é quem planta e compõe as palavras: o público.",
         "E": "As mulheres fizeram as peças (produção), mas a experimentação proposta pela obra é feita pelo espectador."},
        "Releia: quem compõe as palavras e as distribui pelo campo?",
        recs(114),
        [cl(ART, "Produção e recepção de textos artísticos", "Artes Visuais", "Instalação participativa: Marilá Dardot em Inhotim"),
         cl(ART, "Produção e recepção de textos artísticos", "Conteúdos estruturantes das linguagens artísticas", "Arte contemporânea e participação do público")],
        "**Objetivo:** reconhecer o papel do público na arte contemporânea.\n\n**O que facilita:** o texto diz que a obra é um \"convite para a interação do espectador\".\n\n**O que dificulta:** A, C, D e E trazem informações verdadeiras do texto que não respondem ao \"porquê\"."
        + nota(114) + inep(114),
        "Proponha uma instalação na escola: um mural onde cada aluno acrescenta uma palavra para formar um texto coletivo.",
        "Instituto Inhotim, em Brumadinho (MG), é um dos maiores museus de arte contemporânea a céu aberto do mundo.",
        recsp(114),
        fontes(114)),
    "115": mc(
        "Texto sobre a origem da palavra **pirilampo**: no fim do século XVII, os poetas de Lisboa não podiam cantar o vaga-lume porque seu nome, **caga-lume**, era \"indecoroso\" e não podia ser \"usado em papéis sérios\". O dicionarista Raphael Bluteau inventou então *pirilampo*, do grego *pyr* (fogo) e *lampas* (candeia).\n\nA pergunta: a que diz respeito o tabu linguístico?",
        "**Tabu linguístico** é a proibição social de usar certas palavras (grosseiras, sagradas, ligadas a doença ou morte). \"Caga-lume\" era considerado indecoroso por lembrar algo escatológico. O tabu diz respeito à **restrição ao uso de um vocábulo pouco aceito socialmente**. Resposta **E**.",
        {"A": "A nova palavra não recupera um sentido antigo; substitui um nome considerado feio.",
         "B": "Não houve ampliação de sentido.",
         "C": "Os poetas não produziam algo impróprio; eram eles que evitavam a palavra.",
         "D": "A origem grega explica como a nova palavra foi formada, não o motivo do tabu."},
        "Por que os poetas \"não podiam\" usar a palavra antiga? Procure os adjetivos usados para ela no texto.",
        recs(115),
        [cl(POR, ASP, CTX, "Tabu linguístico: de caga-lume a pirilampo"),
         cl(POR, GRA, "Semântica e sentido das palavras", "Eufemismo e criação de palavras")],
        "**Objetivo:** reconhecer o conceito de tabu linguístico.\n\n**O que facilita:** o texto diz que o nome era \"indecoroso\".\n\n**O que dificulta:** D mistura a formação da nova palavra com o motivo da troca."
        + nota(115) + inep(115),
        "Peça que a turma liste eufemismos do dia a dia (\"faleceu\", \"ir ao banheiro\") e discuta por que são usados.",
        "Discussões sobre palavras ofensivas e linguagem inclusiva mostram que os tabus linguísticos mudam com o tempo.",
        recsp(115),
        fontes(115)),
}

salvar(PROVA, F)

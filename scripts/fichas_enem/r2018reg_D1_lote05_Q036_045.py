#!/usr/bin/env python3
"""ENEM 2018, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 36 a 45."""
from base import cl, mc, salvar
from r2018reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
SOC = "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
COES = "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto"
FUN = "Funções da linguagem e comunicação (complemento)"
GRA = "Gramática da língua portuguesa (complemento)"
DIG = "Estudo dos gêneros digitais"
PC = "Estudo das práticas corporais"
ARV = "Produção e recepção de textos artísticos"
TXT = "Estudo do texto"

F = {
    "36": mc(
        "Poema de Manoel de Barros (*O livro das ignorãças*): o rio que fazia uma volta atrás de casa \"era a imagem de um vidro mole\". Passou um homem e disse que essa volta se chama **enseada**. \"Não era mais a imagem de uma cobra de vidro que fazia uma volta atrás de casa. / Era uma enseada. / Acho que o nome empobreceu a imagem.\"\n\nA pergunta: por que o sujeito poético questiona o uso da palavra \"enseada\"?",
        "Antes, o eu poético via o rio com imaginação (\"vidro mole\", \"cobra de vidro\"). O nome técnico \"enseada\" encaixa o rio num conceito pronto e apaga essa visão pessoal: \"o nome empobreceu a imagem\". A **nomeação minimiza a percepção subjetiva**. Resposta **B**.",
        {"A": "O poema não diz que o termo está errado; diz que ele empobrece a imagem.",
         "C": "A palavra é aplicada ao próprio rio de que se fala, não a outro lugar.",
         "D": "O homem explica o sentido; o eu poético sabe o que a palavra designa.",
         "E": "O poema não fala de mudança de significado no dicionário."},
        "Releia o último verso: \"o nome empobreceu a imagem\". Que imagem foi perdida?",
        recs(36),
        [cl(LP, LIT, REP, "Manoel de Barros: palavra técnica x imagem poética"),
         cl(LP, GRA, "Semântica e sentido das palavras", "Denotação (nome) e conotação (imagem)")],
        "**Objetivo:** compreender a reflexão sobre a linguagem num poema.\n\n**O que facilita:** o último verso resume a ideia.\n\n**O que dificulta:** quase nada; foi uma das questões fáceis da prova."
        + inep(36),
        "Peça que a turma descreva um objeto comum (uma nuvem, um portão) sem usar o nome dele, só com imagens, como Manoel de Barros.",
        "Manoel de Barros (1916-2014) é um dos poetas mais lidos nas escolas; sua obra valoriza o olhar da criança e o \"desaprender\" das palavras prontas.",
        recsp(36),
        fontes(36)),
    "37": mc(
        "Reportagem sobre o **pajubá**, o \"dialeto secreto\" de gays e travestis, de origem iorubá (\"Nhaí, amapô! Não faça a loka e pague meu acué...\"). Um advogado diz que usa as expressões no escritório, com colegas, mas não em audiências; \"hoje o pessoal já entende, né? Tá na internet, **tem até dicionário**\". O dicionário é o *Aurélia, a dicionária da língua afiada* (2006), com mais de 1.300 verbetes.\n\nA pergunta: da perspectiva do usuário, o pajubá ganha status de dialeto e de patrimônio linguístico especialmente por quê?",
        "O usuário mostra que o pajubá é reconhecido porque \"tem até dicionário\": está registrado numa obra de referência, com verbetes. É o **ser consolidado por objetos formais de registro** que lhe dá status de patrimônio. Resposta **C**.",
        {"A": "O número de verbetes (mais de 1.300) é dado do texto, mas a quantidade de palavras não é o que faz de uma linguagem um patrimônio.",
         "B": "Ter palavras diferentes é traço de qualquer gíria; não lhe dá status de patrimônio.",
         "D": "O advogado diz justamente que **não** usa o pajubá em situações formais como audiências.",
         "E": "O uso no trabalho é citado, mas gírias de trabalho são comuns e não viram patrimônio por isso."},
        "Na fala do advogado, qual é o argumento para dizer que \"hoje o pessoal já entende\"? Procure a palavra \"dicionário\".",
        recs(37, "E"),
        [cl(LP, ASP, REG, "Pajubá: variação linguística e patrimônio"),
         cl(LP, FUN, "Elementos da comunicação", "Linguagem de grupo social e seu registro em dicionário")],
        "**Objetivo:** reconhecer o que confere a uma variedade linguística o status de patrimônio.\n\n**O que facilita:** o texto destaca o dicionário.\n\n**O que dificulta:** A, D e E retomam informações do texto (número de verbetes, advogado, trabalho)."
        + inep(37),
        "Peça que a turma faça um pequeno dicionário de gírias da escola, com verbete, exemplo e origem, e discuta o que muda quando uma gíria é registrada.",
        "O pajubá foi tema de debate em 2018, quando a questão do ENEM foi criticada por políticos; o Inep a manteve. Dicionários de línguas e falares minoritários seguem sendo publicados.",
        recsp(37),
        fontes(37)),
    "38": mc(
        "Trecho de *Infância*, de Graciliano Ramos: \"Certa vez minha mãe **surrou**-me com uma corda nodosa que me **pintou** as costas de manchas sangrentas. Moído, [...] eu **distinguia** nas costelas grandes lanhos vermelhos. **Deitaram**-me, **enrolaram**-me em panos molhados [...] e **houve** uma discussão na família. Minha avó [...] **condenou** o procedimento da filha e esta **afligiu**-se. Irritada, **ferira**-me à toa, sem querer. Não **guardei** ódio a minha mãe: o culpado **era** o nó.\"\n\nA pergunta: como o fragmento indica a sequência dos fatos que faz o tema progredir?",
        "Os verbos situam os fatos em tempos diferentes: pretérito perfeito para as ações principais (surrou, deitaram, condenou), imperfeito para a descrição e o estado (distinguia, era), mais-que-perfeito para o que aconteceu antes (\"ferira-me\", isto é, já tinha ferido) e de novo o perfeito para a conclusão do adulto (\"não guardei ódio\"). É a **utilização de formas verbais que marcam tempos narrativos variados**. Resposta **B**.",
        {"A": "O narrador fica sempre na primeira pessoa (\"me\", \"eu\"); as outras pessoas são personagens, não mudam o foco narrativo.",
         "C": "\"Deitaram-me\" tem sujeito indeterminado, mas é só um caso; a maioria das ações tem sujeito claro (minha mãe, minha avó).",
         "D": "As frases não estão só justapostas; e a ligação entre os fatos é feita sobretudo pelos tempos verbais.",
         "E": "Só há uma expressão adverbial de tempo (\"Certa vez\"); não há recorrência."},
        "Sublinhe os verbos e classifique o tempo de cada um. Repare em \"ferira\": quando aconteceu em relação aos outros fatos?",
        recs(38),
        [cl(LP, ASP, REG, "Tempos verbais na progressão narrativa"),
         cl(LP, GRA, "Morfologia (classes de palavras)", "Pretérito perfeito, imperfeito e mais-que-perfeito"),
         cl(LP, LIT, REP, "Infância, de Graciliano Ramos: memória e narração")],
        "**Objetivo:** reconhecer o papel dos tempos verbais na construção da sequência narrativa.\n\n**O que facilita:** os verbos são variados e bem marcados.\n\n**O que dificulta:** exige conhecimento de gramática (mais-que-perfeito \"ferira\"), e D e E parecem descrever qualquer narrativa. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(38),
        "Peça que a turma reescreva o trecho só no presente e discuta o que se perde (a diferença entre o que a criança viveu e o que o adulto concluiu).",
        "O debate sobre castigos físicos em crianças levou à Lei Menino Bernardo (Lei 13.010/2014), que proíbe a punição física como método educativo.",
        recsp(38),
        fontes(38)),
    "39": mc(
        "Imagem de uma página do Facebook: \"Reações celíacas ao ler um rótulo sem glúten\", com os ícones de reação da rede: 👍 \"Não contém glúten :) CURTI!\"; ❤️ \"Sem glúten e com sabor AMEI!\"; 😆 \"Sem glúten e barato HAHA!\"; 😮 \"Sem glúten barato e gostoso UAU!\"; 😢 \"Sem glúten mas pode conter traços TRISTE!\"; 😠 \"Rótulo tá todo errado :( GRR!\".\n\nA pergunta: o que essas reações indicam sobre os rótulos desses produtos?",
        "Cada reação corresponde a um tipo diferente de rótulo: uns são claros (\"não contém glúten\"), outros ambíguos (\"pode conter traços\"), outros errados. Ou seja, os rótulos **variam na forma de apresentação de informações relevantes para esse público**. Resposta **E**.",
        {"A": "Nem todos são explícitos: há rótulo ambíguo (\"pode conter traços\") e rótulo errado.",
         "B": "Sabor aparece em uma reação, mas o foco é a informação sobre o glúten, não a variedade de sabores.",
         "C": "Nem todos classificam o produto como adequado; \"pode conter traços\" deixa dúvida e \"tá todo errado\" é um problema.",
         "D": "A imagem não fala de influência no consumo; fala de como a informação aparece."},
        "Compare as seis reações: se os rótulos fossem todos iguais, haveria seis reações diferentes?",
        recs(39, "C"),
        [cl(LP, DIG, "os recursos linguísticos e os gêneros digitais", "Reações do Facebook como recurso expressivo"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Rótulos de alimentos e informação ao consumidor celíaco")],
        "**Objetivo:** interpretar um texto multimodal das redes sociais.\n\n**O que facilita:** os emojis são conhecidos de todos.\n\n**O que dificulta:** C atrai porque todos os rótulos dizem \"sem glúten\"; é preciso notar as variações."
        + inep(39),
        "Traga embalagens reais e peça que a turma compare como cada uma informa a presença de glúten e de alergênicos.",
        "A Lei 10.674/2003 obriga a informar \"contém glúten\" ou \"não contém glúten\"; a nova rotulagem nutricional da Anvisa (2022) mudou a frente das embalagens.",
        recsp(39),
        fontes(39)),
    "40": mc(
        "Notícia do site da Academia Brasileira de Letras (ABL): depois do sucesso do concurso de microcontos no Twitter, a ABL lançou o concurso \"Conte o conto sem aumentar um ponto\": dar outro final ao conto *A cartomante*, de Machado de Assis, **usando o mesmo número de caracteres que Machado usou, ou menos: 1.778**. Para participar, é preciso seguir o perfil da ABL no Twitter.\n\nA pergunta: por que essa rede social foi usada como suporte para o concurso literário?",
        "O Twitter era conhecido pelo limite de caracteres por mensagem, e o concurso tem justamente uma regra de limite de caracteres (1.778). O suporte combina com a proposta por causa do **limite predeterminado de extensão do texto**. Resposta **A**.",
        {"B": "O texto não fala em atrair jovens.",
         "C": "O enredo de *A cartomante* é do século XIX; não é atual.",
         "D": "O concurso pede um final ficcional, não fatos do cotidiano.",
         "E": "A dinâmica da narrativa não tem relação com a escolha do Twitter."},
        "Qual é a regra principal do concurso? E qual era a regra principal do Twitter?",
        recs(40),
        [cl(LP, DIG, "o texto literário típico da cultura de massa: o suporte textual em gêneros digitais", "Microconto e limite de caracteres no Twitter"),
         cl(LP, DIG, "a função social das novas tecnologias", "Concurso literário em rede social")],
        "**Objetivo:** relacionar as características de um suporte digital ao gênero que ele abriga.\n\n**O que facilita:** o número de caracteres aparece com destaque.\n\n**O que dificulta:** o texto não diz explicitamente que o Twitter tem limite de caracteres; é conhecimento prévio."
        + inep(40)
        + "\n\n**Fontes:** a resolução da Descomplica (nos recursos) chega à letra A, o gabarito oficial. A da Plataforma Assaad foi consultada, mas o trecho da busca não deixava claro que letra ela defende; por isso fica só nas fontes consultadas.",
        "Proponha um concurso na turma: reescrever o final de um conto lido em até 280 caracteres.",
        "O Twitter virou X em 2023 e ampliou o limite para assinantes, mas o microconto e o texto curto seguem vivos em várias redes.",
        recsp(40),
        fontes(40)),
    "41": mc(
        "Cartaz da \"Campanha permanente pelo fim da violência contra as mulheres\" (Trensurb, Porto Alegre): três mulheres, uma cobrindo os olhos, outra a boca, outra os ouvidos (como os \"três macacos\": não ver, não falar, não ouvir). Abaixo: \"Se você foi vítima de assédio, **rompa** o silêncio: **DENUNCIE**\", \"**Ligue** 180\", \"Não silencie\", Telefone Lilás e o Centro Estadual de Referência da Mulher.\n\nA pergunta: para convencer o leitor a mudar de comportamento, os verbos no imperativo são associados a quê?",
        "A imagem das três mulheres mostra o silêncio diante da violência (não ver, não falar, não ouvir). Os verbos \"rompa\", \"denuncie\", \"não silencie\" pedem exatamente o contrário do que a imagem mostra. A força da peça está na **utilização da imagem das três mulheres**. Resposta **E**.",
        {"A": "Os canais (180, Telefone Lilás) dizem **como** denunciar, mas a mudança de comportamento é provocada pelo contraste com a imagem.",
         "B": "O centro de referência é só uma informação de serviço.",
         "C": "A campanha é \"permanente\", mas a duração não é argumento.",
         "D": "Há só um apoiador (Trensurb); não é o que convence."},
        "O que as três mulheres estão fazendo com olhos, boca e ouvidos? O que os verbos pedem que você faça?",
        recs(41),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Imperativo e imagem em campanha contra a violência"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Releitura dos três macacos sábios em cartaz")],
        "**Objetivo:** reconhecer a articulação entre verbal (imperativo) e não verbal (imagem) numa campanha.\n\n**O que facilita:** a imagem é forte e conhecida.\n\n**O que dificulta:** A atrai porque os canais de atendimento acompanham os verbos (\"ligue 180\"). Foi uma questão difícil, segundo os dados do INEP."
        + inep(41),
        "Mostre a imagem dos três macacos e peça que a turma explique como o cartaz a transforma em mensagem contra o silêncio.",
        "O Ligue 180 funciona 24 horas e também por WhatsApp; a importunação sexual virou crime em 2018 (Lei 13.718), inclusive no transporte público.",
        recsp(41),
        fontes(41)),
    "42": mc(
        "Texto \"A Casa de Vidro\", de Ivan Ângelo, publicado em 1979 (ditadura militar). Cada parágrafo começa com \"Houve protestos.\" e mostra uma \"solução\" do governo: deram uma bola a cada criança (\"o problema é que [...] eram feios de noite [...] Seria melhor prender essa gente\"); aumentaram o preço da carne e abriram crédito ao agricultor (\"ora o dinheiro que sobrasse!\"); diminuíram os salários \"(infelizmente aumentou o número de assaltos) porque precisamos combater a inflação [...] de modo que.\" Por fim: \"Proibiram os protestos. E no lugar dos protestos nasceu o ódio. Então surgiu a Casa de Vidro, para acabar com aquele ódio.\"\n\nA pergunta: que marca do contexto o texto compartilha com outras obras do período?",
        "O texto critica a ditadura sem dizer isso diretamente: usa **ironia** (as falas oficiais cortadas, \"de modo que.\", o \"infelizmente\" dos assaltos) e **metáfora** (a Casa de Vidro, imagem da repressão). Usar metáforas e ironias para expressar um olhar crítico sobre a situação social e política foi uma forma de driblar a censura. Resposta **C**.",
        {"A": "A proibição dos protestos aparece, mas de forma literal; e o texto critica também a economia (salários, preços), não só a falta de liberdade de expressão.",
         "B": "As situações não atenuam a revolta; o texto termina em ódio e repressão.",
         "D": "O texto não é realista nem documental; é alegórico e irônico.",
         "E": "O discurso oficial aparece, mas é ridicularizado pela ironia; o recurso central é esse olhar crítico."},
        "Leia em voz alta \"de modo que.\" e \"infelizmente aumentou o número de assaltos\". O narrador concorda com o governo ou zomba dele?",
        recs(42),
        [cl(LP, LIT, SOC, "Literatura dos anos 1970: alegoria e ironia contra a ditadura"),
         cl(LP, LIT, "produção literária e processo social", "Ivan Ângelo, A casa de vidro (1979)")],
        "**Objetivo:** relacionar procedimentos literários (ironia, metáfora) ao contexto da ditadura militar.\n\n**O que facilita:** a data (1979) e o tema dos protestos.\n\n**O que dificulta:** A, D e E também falam da ditadura; é preciso escolher a que descreve os recursos do texto. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(42),
        "Peça que a turma encontre letras de música do período (como \"Cálice\", de Chico Buarque e Gilberto Gil) que também usam metáforas para driblar a censura.",
        "Em 2024 o Brasil marcou os 60 anos do golpe de 1964; a Comissão Nacional da Verdade (2014) documentou violações do período.",
        recsp(42),
        fontes(42)),
    "43": mc(
        "Texto acadêmico sobre preconceito no futebol feminino: \"Encontrando base em argumentos **supostamente científicos**, o mito do sexo frágil contribuiu historicamente para controlar as práticas corporais das mulheres\". Na virada do século XIX para o XX, temia-se \"masculinizar o corpo feminino pelo esforço físico\"; leis e propagandas desacreditaram o futebol feminino, considerado inadequado à \"delicadeza\".\n\nA pergunta: como se caracteriza a relação entre o futebol e as mulheres nesse contexto?",
        "O texto mostra que se usou um suposto saber sobre o corpo da mulher (frágil, delicado, que se masculiniza com esforço) para impedir que ela jogasse futebol. É um **argumento biológico para justificar desigualdades históricas e sociais**. Resposta **A**.",
        {"B": "A mídia (propagandas) ajudou a sustentar o mito, não a desconstruí-lo.",
         "C": "Não houve um apelo para preservar o futebol masculino; a exclusão vinha do mito sobre o corpo feminino.",
         "D": "O mito não vem de um olhar feminista; vem de uma visão conservadora.",
         "E": "O texto não diz que se temia que as mulheres mostrassem suas capacidades; diz que eram consideradas incapazes."},
        "Destaque \"argumentos supostamente científicos\". Que tipo de argumento é usado para dizer que mulher não pode jogar?",
        recs(43, "E"),
        [cl(EF, PC, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Mito do sexo frágil e o futebol feminino"),
         cl(EF, PC, "o esporte", "História da proibição do futebol feminino no Brasil")],
        "**Objetivo:** identificar o argumento usado historicamente para excluir mulheres do esporte.\n\n**O que facilita:** a primeira frase do texto.\n\n**O que dificulta:** E e C parecem plausíveis para quem não volta ao texto. Foi uma questão difícil, segundo os dados do INEP."
        + inep(43),
        "Conte à turma que um decreto de 1941 proibiu as mulheres de praticar esportes \"incompatíveis com sua natureza\"; o futebol feminino só foi liberado em 1979 e regulamentado em 1983.",
        "O Brasil sedia a Copa do Mundo de Futebol Feminino de 2027; a audiência e o investimento no futebol feminino cresceram muito nos últimos anos.",
        recsp(43),
        fontes(43)),
    "44": mc(
        "Texto sobre o programa **Farejador de Plágio**, criado por um professor e seus alunos. Ele detecta trechos contínuos e fragmentados, frases soltas, textos reorganizados, frases reescritas, mudanças na ordem dos períodos e erros. \"Considerando o texto como uma **sequência de palavras**, a ferramenta analisa e busca **trecho por trecho** nos sites de busca, assim como um professor desconfiado faria\", mas em vários buscadores ao mesmo tempo.\n\nA pergunta: por meio de que a ferramenta alcança seu objetivo?",
        "O programa toma sequências de palavras e procura textos com a mesma estrutura na internet, mesmo que reorganizados ou reescritos. Ele trabalha pela **comparação de padrões estruturais**. Resposta **D**.",
        {"A": "Ele detecta também cópias parciais, fragmentadas e paráfrases, não só integrais.",
         "B": "A busca é em buscadores comuns (\"sites de busca\"), não em sites especializados.",
         "C": "A comparação com o professor desconfiado é só uma analogia; o programa faz mais que isso, em vários buscadores.",
         "E": "\"Erros fonéticos\" é algo que ele detecta, mas ele trabalha com sequências de palavras, não de fonemas."},
        "Encontre a frase que começa com \"Mas como o programa realmente funciona?\". A resposta vem logo depois.",
        recs(44, "C"),
        [cl(LP, DIG, "a função social das novas tecnologias", "Ferramenta digital contra o plágio"),
         cl(LP, TXT, "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Localização de informação em texto de divulgação")],
        "**Objetivo:** identificar o funcionamento de uma tecnologia descrita num texto.\n\n**O que facilita:** o texto anuncia a explicação com uma pergunta.\n\n**O que dificulta:** C usa a comparação do texto com o professor; o aluno precisa ver que é analogia."
        + inep(44),
        "Discuta com a turma a diferença entre citar, parafrasear com crédito e plagiar; peça que reescrevam um parágrafo com as próprias palavras e indiquem a fonte.",
        "Ferramentas de inteligência artificial que geram textos trouxeram novos desafios para a detecção de plágio em escolas e universidades.",
        recsp(44),
        fontes(44)),
    "45": mc(
        "Texto I: mapa da cidade de Victoria (Canadá) com o traçado de um percurso de bicicleta, registrado por GPS, que forma a figura do Cristo Redentor (com uma foto do monumento ao lado). Texto II: o artista canadense **Stephen Lund** virou fenômeno mundial \"produzindo obras de arte virtuais pedalando sua bike\", seguindo rotas traçadas com GPS; já percorreu mais de 10 mil quilômetros.\n\nA pergunta: a partir de que os textos destacam a inovação artística de Lund?",
        "O GPS serve normalmente para navegação, e a bicicleta para se locomover. Lund usa os dois para desenhar: a rota vira traço, o mapa vira tela. A inovação está no **deslocamento das tecnologias de suas funções habituais**. Resposta **A**.",
        {"B": "O GPS funciona do jeito normal; o novo é o uso que o artista faz dele.",
         "C": "Pedalar pela cidade é o meio, não a inovação.",
         "D": "Os textos não tratam de problemas de mobilidade.",
         "E": "Não há promoção da cidade; o desenho até homenageia um monumento de outro país."},
        "Para que serve o GPS normalmente? Para que Lund o usou?",
        recs(45, "E"),
        [cl(ART, ARV, "Artes Visuais", "Arte com GPS: tecnologia deslocada de sua função"),
         cl(ART, ARV, "Conteúdos estruturantes das linguagens artísticas", "Novos suportes e meios na arte contemporânea")],
        "**Objetivo:** reconhecer a apropriação de tecnologias pela arte contemporânea.\n\n**O que facilita:** o texto II resume a proposta.\n\n**O que dificulta:** B e C descrevem o que ele usa (GPS, bicicleta), mas não o que é inovador."
        + inep(45),
        "Peça que a turma planeje, num mapa do bairro, uma rota de caminhada que forme uma figura, e registre com o GPS do celular.",
        "Aplicativos de corrida e ciclismo popularizaram a \"arte de Strava\", com desenhos feitos por percursos registrados por GPS.",
        recsp(45),
        fontes(45)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 26 a 35."""
from base import cl, mc, novo, rec, recp, salvar
from r2019rea_D1_comum import (ARG, ART, ASP, COES, DIG, EF, FUN, GENLIT, LEIT, LIT, MODOS, PA, PC, POR, PROVA,
                               REPLIT, TX, inep, pa)

k26, u26 = pa("26", "Marco Civil da Internet e neutralidade de rede")
k27, u27 = pa("27", "Anne Cauquelin e o mercado da arte contemporânea")
k28, u28 = pa("28", "O craque crespo, de Alexandra Loras")
k29, u29 = pa("29", "Canção, de Cecília Meireles")
k30, u30 = pa("30", "freios ventilados, perfurados e sólidos")
k31, u31 = pa("31", "soneto A, de Raimundo Corrêa")
k32, u32 = pa("32", "crítica ao conceito reducionista de saúde")
k33, u33 = pa("33", "crônica Menino de cidade, de Paulo Mendes Campos")
k34, u34 = pa("34", "campanha Bullying, isso não é brincadeira")
k35, u35 = pa("35", "Tênis x Frescobol, de Rubem Alves")

AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
U26A = AG + "linguagens/tecnologia-da-informacao-2/11-enem-ppl-2019-um-ponto-interessante-do-marco-civil-da-internet-segundo-marilia-maciel-pesquisadora-do.php"
U27A = AG + "artes/arte-contemporanea/06-enem-ppl-2019-para-que-a-passagem-da-producao-ininterrupta-de-novidade-a-seu-consumo-seja-feita.php"
U29A = AG + "literatura/modernismo/04-enem-ppl-2019-na-composicao-do-poema-o-tom-elegiaco-e-solene-manifesta-uma-concepcao-de-lirismo-fundada-na.php"
U31A = AG + "literatura/simbolismo-e-o-parnasianismo/01-enem-ppl-2019-composicao-de-formato-fixo-o-soneto-tornou-se-um-modelo-particularmente-ajustado-a-poesia.php"
novo("ag19r26", "ENEM PPL 2019: Marco Civil da Internet e neutralidade de rede (resolução, Projeto Agatha)", U26A, "comentario")
novo("ag19r27", "ENEM PPL 2019: Anne Cauquelin e a arte contemporânea (resolução, Projeto Agatha)", U27A, "comentario")
novo("ag19r29", "ENEM PPL 2019: Canção, de Cecília Meireles (resolução, Projeto Agatha)", U29A, "comentario")
novo("ag19r31", "ENEM PPL 2019: soneto de Raimundo Corrêa e o Parnasianismo (resolução, Projeto Agatha)", U31A, "comentario")

F = {
    "26": mc(
        "Texto da EBC (2013) sobre o **Marco Civil da Internet**: segundo a pesquisadora Marília Maciel (FGV), um ponto interessante é a garantia da **neutralidade de rede**. \"Se eu compro um pacote de um ou de cinco megas, o uso que eu vou fazer desses megas depende das minhas escolhas. **Não é o operador que vai dizer o que eu posso acessar.**\" O usuário continuará podendo contratar velocidades diferentes, mas, dentro da velocidade escolhida, **poderá acessar qualquer tipo de aplicativo**.\n\nA pergunta: que expectativa a lei cria para o usuário brasileiro?",
        "Neutralidade de rede significa que a operadora deve tratar todos os dados da mesma forma: ela não pode bloquear, privilegiar ou piorar o acesso a determinado conteúdo. Dentro do pacote contratado, o usuário acessa \"texto, vídeo ou curso a distância\" como quiser. A expectativa é a **promoção do acesso irrestrito** aos conteúdos. Resposta **D**.",
        {"A": "O texto não fala em corte por uso excessivo; fala de liberdade de escolha do conteúdo.",
         "B": "A lei não aumenta a capacidade da rede; o usuário continua contratando velocidades diferentes.",
         "C": "Não há menção a mudança no perfil do internauta.",
         "E": "O texto não trata de preço; diz que os pacotes de velocidades diferentes continuam existindo."},
        "Leia a definição dada pela própria pesquisadora: \"**não é o operador que vai dizer o que eu posso acessar**\".",
        [rec(k26, "correta", "Plataforma Assaad"), rec("ag19r26", "analise", "Projeto Agatha")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Marco Civil da Internet e neutralidade de rede"),
         cl(POR, TX, LEIT, "Reportagem sobre legislação da internet")],
        "**Objetivo:** compreender o conceito de neutralidade de rede apresentado no texto.\n\n**O que facilita:** a explicação da pesquisadora é didática e usa exemplo do cotidiano.\n\n**O que dificulta:** E pode atrair quem associa direitos do usuário a preço baixo; A, quem pensa em franquias de dados.\n\n" + inep("H28", "mediana", 612),
        "Explique os planos de celular com \"redes sociais ilimitadas\" (*zero rating*) e discuta com a turma se eles ferem ou não a ideia de neutralidade.",
        "O Marco Civil (Lei 12.965/2014) segue como referência nas discussões sobre regulação das plataformas digitais e responsabilidade por conteúdos no Brasil.",
        recp(k26, "ag19r26", "assaad19_indice"),
        (u26, U26A)),
    "27": mc(
        "Trecho de Anne Cauquelin (*Arte contemporânea: uma introdução*): para que a produção ininterrupta de novidade chegue ao consumo continuamente, são necessários mecanismos, engrenagens: \"uma espécie de grande máquina industrial, incitante, tentacular\". Logo a lei da oferta e da procura não basta: **\"é preciso excitar a demanda, excitar o acontecimento, provocá-lo, espicaçá-lo, fabricá-lo\"**, pois a modernidade se alimenta disso.\n\nA pergunta: no contexto da arte contemporânea, que ações o texto explicita?",
        "O texto descreve uma engrenagem que leva a novidade da produção ao consumo e que **fabrica a demanda** e os acontecimentos. Isso são **métodos utilizados pelo mercado de arte** (galerias, feiras, críticos, mídia) para criar interesse e vender. Resposta **A**.",
        {"B": "Mecenas financiam artistas; o texto fala de uma máquina impessoal de mercado, não de patronos.",
         "C": "O consumidor não tem interesses próprios no texto; sua demanda é provocada pelo mercado.",
         "D": "O texto não trata do trabalho cotidiano do artista, e sim da circulação e do consumo das obras.",
         "E": "Não há menção a Estado ou a fomento público."},
        "Palavras como **oferta, procura, demanda, consumo** e **máquina industrial** pertencem ao vocabulário de quê?",
        [rec(k27, "correta", "Plataforma Assaad"), rec("ag19r27", "analise", "Projeto Agatha")],
        [cl(ART, PA, "Artes Visuais", "Arte contemporânea e mercado: a fabricação da demanda"),
         cl(ART, PA, "Conteúdos estruturantes das linguagens artísticas", "Circulação e consumo da obra de arte")],
        "**Objetivo:** relacionar o texto teórico ao funcionamento do mercado de arte contemporânea.\n\n**O que facilita:** o vocabulário econômico é explícito.\n\n**O que dificulta:** C pode atrair porque o texto fala de demanda, mas a demanda é **provocada**, não espontânea.\n\n" + inep("H12", "fácil", 547),
        "Mostre notícias de obras vendidas por valores milionários (como a banana colada na parede de Maurizio Cattelan) e discuta como a mídia e as feiras \"fabricam o acontecimento\".",
        "Leilões recordes, feiras de arte e até obras digitais (NFTs) mostram como o mercado cria eventos para valorizar artistas e obras.",
        recp(k27, "ag19r27", "assaad19_indice"),
        (u27, U27A)),
    "28": mc(
        "Artigo **\"O craque crespo\"**, de Alexandra Loras (*Le Monde Diplomatique Brasil*): Neymar, conhecido por mudar de visual, apareceu com o cabelo crespo natural, \"para a alegria e a autoestima dos meninos cacheados\". A autora diz que é difícil abandonar a \"ditadura do alisamento\" num mundo em que o liso é o padrão; conta que passou 30 anos alisando o cabelo e que recuperar a textura crespa foi **\"um ato político, de aceitação, de autorreconhecimento e de redescoberta da minha negritude\"**. O cabelo crespo vem ganhando representação positiva \"sem cair no estereótipo do 'exótico'\" e \"não é uma moda passageira\".\n\nA pergunta: considerando os procedimentos argumentativos, qual é o objetivo da autora?",
        "O caso de Neymar e a experiência pessoal da autora são **argumentos** (exemplo e testemunho) a serviço de uma discussão maior: o padrão de beleza do cabelo liso, a \"ditadura do alisamento\" e a relação entre cabelo e identidade negra. O objetivo é **problematizar percepções identitárias sobre padrões de beleza**. Resposta **B**.",
        {"A": "A autora diz justamente que o cabelo crespo **não é moda**; Neymar é só o gancho do texto.",
         "C": "O texto não apresenta tendências de moda; critica a ideia de que o crespo seja moda passageira.",
         "D": "O relato pessoal é um recurso argumentativo (testemunho), não o objetivo do texto.",
         "E": "A influência sobre as crianças é mencionada de passagem, não é a tese."},
        "Separe **o que o texto conta** (exemplos, experiências) de **para que conta** (a tese que esses exemplos sustentam).",
        [rec(k28, "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Cabelo crespo, padrão de beleza e identidade negra"),
         cl(POR, ARG, "organização e progressão textual", "Exemplo e testemunho como estratégias argumentativas")],
        "**Objetivo:** identificar o objetivo de um artigo de opinião a partir de seus procedimentos argumentativos.\n\n**O que facilita:** expressões como \"ditadura do alisamento\" e \"ato político\" mostram o caráter crítico.\n\n**O que dificulta:** A e D descrevem partes reais do texto (o gancho e o testemunho), mas não seu objetivo.\n\n" + inep("H23", "mediana", 577),
        "Discuta com a turma a transição capilar e o movimento de valorização do cabelo crespo, relacionando-os ao conceito de identidade e ao racismo estrutural.",
        "Leis contra a discriminação capilar em escolas e empresas e o crescimento do mercado de produtos para cabelos crespos mostram a atualidade do tema.",
        recp(k28, "assaad19_indice"),
        (u28,)),
    "29": mc(
        "Poema **\"Canção\"**, de Cecília Meireles: \"No desequilíbrio dos mares, / as proas giram sozinhas... / Numa das naves que afundaram / é que certamente tu vinhas. / Eu te esperei todos os séculos / sem desespero e sem desgosto, / e morri de infinitas mortes / guardando sempre o mesmo rosto.\" Os olhos do eu lírico \"cegaram como os das estátuas\", as mãos \"endureceram junto ao vento\" e perderam a cor, e o sorriso que levava ao amado \"desprendeu-se e caiu de mim\" e talvez ainda viva \"dentro destas águas sem fim\".\n\nA pergunta: em que se funda a concepção de lirismo manifestada pelo tom elegíaco e solene?",
        "Elegia é poema de lamento por uma perda. O amado vinha numa nave que afundou: o encontro **nunca aconteceu**. O eu lírico esperou \"todos os séculos\" e se petrificou (olhos de estátua, mãos endurecidas, sorriso perdido no mar). O poema expressa o **desencanto diante da impossibilidade da realização amorosa**. Resposta **B**.",
        {"A": "O eu lírico espera \"sem desespero e sem desgosto\" e não deseja fugir; não há essa contradição.",
         "C": "As imagens (naufrágio, estátua, mãos endurecidas) indicam perda, não esperança no amor futuro.",
         "D": "O eu lírico aceita a perda com serenidade; não há recusa.",
         "E": "A morte aparece como metáfora da espera (\"infinitas mortes\"); o poema não diz que o amor é inútil."},
        "**Elegíaco** = tom de lamento por uma perda. O que foi perdido no poema?",
        [rec(k29, "correta", "Plataforma Assaad"), rec("ag19r29", "analise", "Projeto Agatha")],
        [cl(POR, LIT, GENLIT, "Lirismo elegíaco em Canção, de Cecília Meireles"),
         cl(POR, LIT, REPLIT, "Imagens de naufrágio e petrificação na espera amorosa")],
        "**Objetivo:** reconhecer a concepção de lirismo do poema a partir de suas imagens.\n\n**O que facilita:** o naufrágio da nave do amado deixa clara a impossibilidade do encontro.\n\n**O que dificulta:** o vocabulário do enunciado (\"elegíaco\", \"concepção de lirismo\") e alternativas que usam palavras do poema (morte, espera) com sentido distorcido.\n\n" + inep("H16", "mediana", 630),
        "Leia outros poemas de *Viagem* (1939) e discuta a presença do mar, da efemeridade e da espera na lírica de Cecília Meireles.",
        "A obra de Cecília Meireles é frequentemente lembrada em vestibulares e foi tema de reedições e exposições que renovaram o interesse por sua poesia.",
        recp(k29, "ag19r29", "assaad19_indice"),
        (u29, U29A)),
    "30": mc(
        "Texto da *Quatro Rodas*, **\"Qual a diferença entre freios ventilados, perfurados e sólidos?\"**, com foto dos três discos. Frear transforma energia cinética em calor, que desgasta discos e pastilhas. O **disco sólido** é de ferro maciço, **mais barato**, mas tem baixo rendimento em frenagens extremas por não ter estruturas que favoreçam o resfriamento; é usado em aplicações leves. O **ventilado** tem dois discos unidos por uma câmara interna por onde passa ar, **resfriando mais rápido**. Carros de alto desempenho e de luxo usam o **perfurado**, com furos para aumentar o atrito e **dispersar o calor**.\n\nA pergunta: para convencer o leitor da eficácia de um modelo sobre outro, que recurso o autor usa?",
        "O texto percorre os três tipos comparando **custo** (o sólido é mais barato), **eficiência** (o sólido rende pouco em situações extremas) e **forma de dissipar o calor** (câmara de ar no ventilado, furos no perfurado). É a **comparação** desses critérios que convence o leitor. Resposta **E**.",
        {"A": "O \"em duas linhas\" se refere ao princípio geral do freio, não ao freio dos esportivos com discos perfurados.",
         "B": "Os carros são citados só para mostrar onde cada disco é usado; o texto não divulga modelos de carro.",
         "C": "O texto não critica os discos pela forma como geram calor: todo freio gera calor; a diferença está em como o dissipam.",
         "D": "Não há destaque a riscos; há comparação de vantagens e desvantagens."},
        "Quando um texto apresenta vários tipos de algo lado a lado, com vantagens e desvantagens de cada um, o recurso principal é a **comparação**.",
        [rec(k30, "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "organização e progressão textual", "Comparação como estratégia argumentativa em texto sobre freios"),
         cl(POR, TX, MODOS, "Texto expositivo-argumentativo de revista automotiva")],
        "**Objetivo:** identificar o recurso argumentativo predominante num texto de divulgação técnica.\n\n**O que facilita:** os três parágrafos finais têm a mesma estrutura comparativa.\n\n**O que dificulta:** A copia literalmente a expressão \"em duas linhas\" do texto, mas a associa ao objeto errado.\n\n" + inep("H24", "mediana", 613),
        "Integre com Física: a energia cinética virando calor no freio e o papel da área de contato com o ar no resfriamento. Peça que os alunos montem um quadro comparativo dos três discos.",
        "Carros elétricos e híbridos usam frenagem regenerativa, que transforma parte da energia cinética em eletricidade e reduz o desgaste dos discos.",
        recp(k30, "assaad19_indice"),
        (u30,)),
    "31": mc(
        "Soneto **\"A\"**, de Raimundo Corrêa: \"Esbraseia o Ocidente na agonia / O sol... Aves em bandos destacados, / Por céus de ouro e púrpura raiados, / Fogem... Fecha-se a pálpebra do dia...\" O poema descreve o pôr do sol: os vértices da serra iluminados, \"tons suaves de melancolia\", vapores no ar, a sombra crescendo enquanto a luz recua, a natureza que esmaece e a lua que surge \"trêmula, trêmula... Anoitece.\"\n\nA pergunta: no poema, o que remete à estética parnasiana?",
        "O soneto inteiro é uma **descrição** minuciosa e visual do anoitecer (cores, formas, luz e sombra), feita com rigor formal (versos decassílabos, rimas ricas). No Parnasianismo, a descrição objetiva e plástica é o principal meio de expressividade: o sentimento (\"melancolia\") aparece projetado na paisagem, não confessado pelo eu lírico. Resposta **D**.",
        {"A": "Há metáforas (\"pálpebra do dia\"), mas elas são pontuais e não são a marca parnasiana que o enunciado pede; o eixo do poema é a descrição.",
         "B": "A emotividade não está ausente: há \"agonia\", \"melancolia\", \"trêmula\"; ela é contida e projetada na paisagem.",
         "C": "A paisagem descrita é concreta e real (o pôr do sol); a retórica não está desvinculada da realidade.",
         "E": "O poema não trata de temas da Antiguidade Clássica (mitologia, figuras gregas); trata de um anoitecer."},
        "No Parnasianismo, pense em **pintura com palavras**: descrição precisa, forma fixa, emoção contida.",
        [rec(k31, "correta", "Plataforma Assaad"), rec("ag19r31", "A", "Projeto Agatha")],
        [cl(POR, LIT, GENLIT, "Soneto parnasiano e descrição da paisagem"),
         cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Parnasianismo: Raimundo Corrêa")],
        "**Objetivo:** reconhecer traços da estética parnasiana num soneto.\n\n**O que facilita:** o poema é claramente descritivo.\n\n**O que dificulta:** B e E repetem clichês sobre o Parnasianismo (impassibilidade total, temas clássicos) que não se aplicam a este soneto; A atrai porque o poema tem metáforas. As resoluções consultadas divergem na explicação (uma fala em descrição objetiva, sem apelo emotivo; outra em descrição que expressa sensações), mas a alternativa correta é a D, conforme o gabarito oficial.\n\n" + inep("H16", "difícil", 689),
        "Compare este soneto com \"As pombas\", do mesmo autor, e com um soneto de Olavo Bilac, identificando métrica, rimas e o grau de emoção de cada um.",
        "A forma soneto continua sendo praticada por poetas contemporâneos e aparece em slams e redes sociais como desafio de técnica.",
        recp(k31, "ag19r31", "assaad19_indice"),
        (u31, U31A)),
    "32": mc(
        "Texto de Bagrichevsky e outros (*A saúde em debate na educação física*): é preciso minimizar a simplificação do senso comum sobre a saúde, que a entende de modo reducionista, apenas pelos pressupostos biológicos e pelas estatísticas epidemiológicas. Os problemas disso: a) foco na doença; b) **culpabilização do indivíduo** pela própria doença; c) crença de que o problema se resolve eliminando uma suposta causa, o que leva à **medicalização**; d) **naturalização da doença**; e) ceticismo quanto à contribuição de **diferentes saberes**.\n\nA pergunta: como a saúde deve ser entendida, segundo essa reflexão crítica?",
        "Se o texto critica a visão só biológica e estatística, a culpabilização do indivíduo, a medicalização e o desprezo por outros saberes, o que ele propõe é uma visão **ampla**: a saúde depende também de condições **sociais, políticas e econômicas** (moradia, renda, saneamento, trabalho). Resposta **E**.",
        {"A": "Os dados estatísticos são justamente parte da visão reducionista criticada.",
         "B": "Entender saúde como ausência de doença é o \"foco na doença\" que o texto critica.",
         "C": "Responsabilizar o indivíduo é a \"culpabilização\" criticada no item b.",
         "D": "A intervenção médica como solução é a \"medicalização\" criticada no item c."},
        "Quando um texto lista **problemas** de uma visão, a resposta costuma ser a alternativa que **não** repete nenhum deles.",
        [rec(k32, "correta", "Plataforma Assaad")],
        [cl(EF, PC, "exercício físico e saúde", "Conceito ampliado de saúde e crítica ao reducionismo biológico"),
         cl(POR, TX, LEIT, "Texto acadêmico de Educação Física sobre promoção da saúde")],
        "**Objetivo:** reconhecer a concepção ampliada de saúde defendida no texto.\n\n**O que facilita:** as alternativas A a D reproduzem exatamente os problemas listados.\n\n**O que dificulta:** C parece \"correta\" pelo senso comum (hábitos saudáveis), mas é a culpabilização criticada.\n\n" + inep("H10", "fácil", 526),
        "Relacione o texto ao conceito de saúde da OMS e aos determinantes sociais da saúde; peça que os alunos mapeiem fatores do bairro que afetam a saúde dos moradores.",
        "A pandemia de covid-19 mostrou como renda, moradia e acesso a serviços influenciam a saúde, reforçando a visão ampliada defendida no texto.",
        recp(k32, "assaad19_indice"),
        (u32,)),
    "33": mc(
        "Crônica de Paulo Mendes Campos, **\"Menino de cidade\"**: \"— Papai, você deixa eu ter um cachorro no meu sítio? — Deixo. — **E** um porquinho-da-índia? **E** ariranha? **E** macaco e quatro cabritos? **E** duzentos e vinte pombas? **E** um boi? **E** vaca? **E** rinoceronte? — Rinoceronte não pode. — Tá bem, mas cavalo pode, não pode?\" O sítio é só um terreno sem perspectivas, mas o garoto precisa acreditar nele \"como outras pessoas precisam acreditar no céu\"; ele nasceu no Rio e vive numa cidade sem animais.\n\nA pergunta: que sentido a repetição de estruturas sintáticas ajuda a construir?",
        "A sequência de perguntas curtas iniciadas por \"E...?\", sem esperar resposta e com bichos cada vez mais improváveis (até rinoceronte), mostra o entusiasmo e a **ansiedade do menino** em relação aos animais que poderia ter no sítio. Resposta **C**.",
        {"A": "O diálogo existe, mas a repetição está só na fala do menino; o pai quase não fala. O efeito não é demarcar o diálogo.",
         "B": "A oposição cidade x sítio aparece no comentário final do narrador, não na repetição das perguntas.",
         "D": "Os animais são objeto do desejo do menino, mas o foco da crônica é a criança e sua fantasia.",
         "E": "\"Sem maiores perspectivas\" descreve o terreno, não o ânimo do pai."},
        "Leia as perguntas em voz alta, uma atrás da outra. Que emoção esse ritmo transmite?",
        [rec(k33, "correta", "Plataforma Assaad")],
        [cl(POR, ASP, COES, "Repetição de estruturas sintáticas e efeito de sentido em crônica"),
         cl(POR, LIT, GENLIT, "Crônica de Paulo Mendes Campos sobre a imaginação infantil")],
        "**Objetivo:** relacionar um recurso sintático (paralelismo) ao sentido do texto.\n\n**O que facilita:** a enumeração crescente até o rinoceronte é engraçada e expressiva.\n\n**O que dificulta:** A e B mencionam elementos reais do texto (o diálogo, a oposição cidade/sítio), mas não ligados à repetição.\n\n" + inep("H18", "mediana", 620),
        "Peça que os alunos escrevam um diálogo em que uma criança pede algo usando a mesma estrutura repetida, e depois discutam o efeito do recurso.",
        "A pouca convivência de crianças urbanas com a natureza (o chamado \"déficit de natureza\") é tema de pesquisas e de projetos de educação ao ar livre.",
        recp(k33, "assaad19_indice"),
        (u33,)),
    "34": mc(
        "Campanha da Prefeitura de Florianópolis: num quadro-negro, um balão de fala com desenhos que imitam apelidos ofensivos (baleia, orelhas de coelho, óculos, nariz, porco, coroa de \"orelhudo\"...), tudo **riscado com um grande X**. Ao lado, a silhueta de uma criança cabisbaixa. Embaixo: **\"Bullying, isso não é brincadeira!\"**.\n\nA pergunta: que intenção as informações da campanha evidenciam?",
        "Os desenhos representam apelidos e piadas que muitos consideram \"só brincadeira\". O X sobre eles e a frase \"isso não é brincadeira\" mostram que essas zoações são bullying e machucam (a criança de cabeça baixa). A campanha quer **alertar sobre a relação entre o bullying e determinadas brincadeiras**. Resposta **E**.",
        {"A": "Os apelidos aparecem, mas o objetivo não é catalogar ofensas; é mostrar que elas não são brincadeira.",
         "B": "A campanha não lista malefícios do bullying.",
         "C": "As imagens remetem a apelidos (violência verbal), não a agressões físicas.",
         "D": "Não há denúncia de falta de atenção das escolas às vítimas."},
        "A frase da campanha responde a uma desculpa muito comum de quem pratica bullying. Qual é?",
        [rec(k34, "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Campanha contra o bullying: apelidos não são brincadeira"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Imagens riscadas e slogan em cartaz")],
        "**Objetivo:** identificar a intenção de uma campanha que combina imagem e texto.\n\n**O que facilita:** o slogan é direto.\n\n**O que dificulta:** A descreve bem a imagem, mas não a intenção da campanha.\n\n" + inep("H3", "mediana", 597),
        "Peça que os alunos listem apelidos comuns na escola e discutam quando a \"brincadeira\" vira bullying; apresente a Lei 13.185/2015 (programa de combate à intimidação sistemática).",
        "Em 2024 o bullying e o cyberbullying passaram a ser tipificados como crimes no Código Penal (Lei 14.811/2024).",
        recp(k34, "assaad19_indice"),
        (u34,)),
    "35": mc(
        "Crônica de Rubem Alves, **\"Tênis X Frescobol\"**: há casais que jogam com os sonhos como se jogassem **tênis**: esperam o momento da cortada, recebem o sonho do outro para destruí-lo; busca-se ter razão e ganha-se distanciamento; \"quem ganha, sempre perde\". No **frescobol** é diferente: o sonho do outro é um brinquedo que deve ser preservado; assim cresce o amor; \"**ninguém ganha para que os dois ganhem**\".\n\nA pergunta: como se dá a analogia entre os jogos e as formas de relacionamento afetivo?",
        "No tênis, cada jogador quer que o outro erre: é **competição**, que nos casais significa destruir o sonho do outro. No frescobol, os dois querem manter a bola no ar: é **cooperação**, que no casal significa **preservar e compartilhar os sonhos**. Resposta **C**.",
        {"A": "Inverte a analogia: o tênis representa competição, não cooperação.",
         "B": "O tênis representa a destruição do sonho do outro, não um sonho comum.",
         "D": "Inverte a analogia: no frescobol prevalece a cooperação, e é no tênis que se busca destruir o sonho do outro.",
         "E": "Inverte a ordem: tênis é competição e frescobol é cooperação, não o contrário."},
        "Pense em como cada jogo funciona: no tênis você **ganha quando o outro erra**; no frescobol, **todos ganham quando ninguém erra**.",
        [rec(k35, "correta", "Plataforma Assaad")],
        [cl(EF, PC, "os jogos", "Competição e cooperação em jogos de raquete"),
         cl(POR, LIT, GENLIT, "Analogia em crônica de Rubem Alves sobre relacionamentos")],
        "**Objetivo:** compreender a analogia entre dois jogos e dois modos de relacionamento.\n\n**O que facilita:** o texto é curto e as oposições são claras.\n\n**O que dificulta:** as alternativas erradas trocam os pares (tênis/frescobol, competição/cooperação); é preciso atenção.\n\n" + inep("H11", "fácil", 529),
        "Faça na quadra uma vivência de jogo competitivo e outra de jogo cooperativo com raquetes e discuta as sensações; depois leia a crônica.",
        "Jogos cooperativos ganharam espaço nas aulas de Educação Física e em dinâmicas de grupo como forma de trabalhar convivência e empatia.",
        recp(k35, "assaad19_indice"),
        (u35,)),
}

salvar(PROVA, F)

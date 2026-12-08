#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 46 a 55 (Ciências Humanas)."""
from base import cl, mc, rec, recp, salvar
from r2019rea_D1_comum import (DIV, FIL, FILC, HIS, HISC, ORG, PROVA, SOC, SOCC, ag, inep, pa)

k46, u46 = pa("46", "Nietzsche e o eterno retorno")
k47, u47 = pa("47", "Sapir: linguagem e socialização")
k48, u48 = pa("48", "o IHGB no Segundo Reinado")
k49, u49 = pa("49", "história oral e indígenas urbanos")
k50, u50 = pa("50", "a intimidade e os cômodos da casa (séculos XVII e XVIII)")
k51, u51 = pa("51", "crônicas como fontes sobre sociedades andinas")
k52, u52 = pa("52", "Tomás de Aquino: lei, razão e comunidade")
k53, u53 = pa("53", "Tolstói e Rousseau: ideais românticos")
k54, u54 = pa("54", "Bosi: a ladainha em latim dos caboclos")
k55, u55 = pa("55", "frevo como patrimônio imaterial")
a46, v46 = ag("46", "Nietzsche e o eterno retorno")
a47, v47 = ag("47", "a linguagem como força de socialização")
a48, v48 = ag("48", "o Instituto Histórico e Geográfico Brasileiro")
a51, v51 = ag("51", "crônicas e sociedades indígenas")
a52, v52 = ag("52", "Tomás de Aquino e a lei")
a53, v53 = ag("53", "Tolstói e Rousseau")
a54, v54 = ag("54", "cerimônia religiosa na noite de Santo Antônio")
a55, v55 = ag("55", "o frevo")

F = {
    "46": mc(
        "Trecho de Nietzsche (citado por Luc Ferry): \"Eis o ensinamento de minha doutrina: **'Viva de forma a ter de desejar reviver** — é o dever —, pois, em todo caso, você reviverá! [...] Mas que saiba para o que dirige sua preferência, e não recue diante de nenhum meio! É a eternidade que está em jogo!'\".\n\nA pergunta: a doutrina nietzschiana do eterno retorno apresenta critérios radicais de avaliação de quê?",
        "O eterno retorno funciona como um teste: imagine que você terá de viver esta mesma vida infinitas vezes. Você desejaria isso? Se não, é sinal de que não está vivendo bem. O critério é radical porque cada escolha valeria \"para a eternidade\". Ele serve para avaliar a **qualidade de nossa existência pessoal e coletiva**. Resposta **A**.",
        {"B": "O critério não é cuidar da saúde, e sim avaliar se a vida vivida merece ser desejada de novo.",
         "C": "Nietzsche não fala de transmigração da alma; o retorno é da **mesma** vida, como hipótese existencial.",
         "D": "O texto usa o retorno como imperativo de vida (\"é o dever\"), não como tese cosmológica a ser verificada.",
         "E": "O critério é individual e existencial; não avalia padrões de ação ao longo da história."},
        "Leia o \"dever\" do trecho: \"viva de forma a ter de **desejar** reviver\". Isso é um critério para avaliar o quê?",
        [rec(k46, "correta", "Plataforma Assaad"), rec(a46, "analise", "Projeto Agatha")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Nietzsche: eterno retorno como critério de avaliação da vida"),
         cl(FIL, FILC, "Ética e moral", "Afirmação da vida e responsabilidade pelas escolhas")],
        "**Objetivo:** interpretar o eterno retorno como critério ético-existencial.\n\n**O que facilita:** o trecho é um imperativo sobre como viver.\n\n**O que dificulta:** D atrai quem conhece leituras cosmológicas do eterno retorno; C, quem confunde com reencarnação.\n\n" + inep("H1", "mediana", 654),
        "Proponha o experimento mental de Nietzsche à turma: \"se você tivesse de reviver o dia de ontem infinitas vezes, o que mudaria?\"",
        "O tema aparece em filmes como *Feitiço do tempo* e em séries sobre repetição temporal, muitas vezes citadas em textos de divulgação filosófica.",
        recp(k46, a46),
        (u46, v46)),
    "47": mc(
        "Trecho de Edward Sapir (*A linguagem*): \"A linguagem é uma grande força de socialização, provavelmente a maior que existe.\" Não só porque a interação social com significado é quase impossível sem ela, mas porque **o mero fato de haver uma fala comum serve como um símbolo peculiarmente poderoso da solidariedade social** entre os que falam aquela língua.\n\nA pergunta: segundo o texto, a linguagem, como elemento da socialização, constitui-se a partir de quê?",
        "Para Sapir, a linguagem possibilita a vida social e, ao mesmo tempo, é símbolo de pertencimento a um grupo: ela é produzida pela cultura e ajuda a produzi-la. Há uma **relação de interdependência com a cultura**. Resposta **B**.",
        {"A": "O texto não fala de religião ou do transcendente; fala de solidariedade social.",
         "C": "A linguagem não é apresentada como produto da ciência.",
         "D": "Não há menção a fatores econômicos.",
         "E": "Sapir trata a língua comum como símbolo social, não como herança biológica."},
        "\"Socialização\" e \"solidariedade social\" são conceitos da **cultura**. Que relação a linguagem tem com ela no texto?",
        [rec(k47, "correta", "Plataforma Assaad"), rec(a47, "analise", "Projeto Agatha")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Sapir: linguagem, socialização e solidariedade social"),
         cl(FIL, FILC, "Filosofia da linguagem", "Linguagem como fato cultural")],
        "**Objetivo:** relacionar linguagem, socialização e cultura.\n\n**O que facilita:** os distratores são claramente estranhos ao texto.\n\n**O que dificulta:** a alternativa correta não usa nenhuma palavra do texto (\"cultura\" não aparece), o que exige abstração; daí o nível difícil.\n\n" + inep("H2", "difícil", 728),
        "Discuta gírias e sotaques como marcas de grupo: como a forma de falar une (e às vezes separa) as pessoas?",
        "Línguas indígenas ameaçadas e a revitalização de idiomas mostram como a língua é central para a identidade e a coesão de um povo.",
        recp(k47, a47),
        (u47, v47)),
    "48": mc(
        "Texto de Del Priore e Venâncio: o **Instituto Histórico e Geográfico Brasileiro (IHGB)** reuniu historiadores, romancistas, poetas, administradores e políticos em torno da **investigação a respeito do caráter brasileiro**. Sua estrutura reproduzia o modelo centralizador imperial: sede na Corte e institutos regionais nas províncias, que enviariam documentos e relatos para a capital.\n\nA pergunta: durante o reinado de D. Pedro II, o que o instituto objetivava?",
        "Investigar o \"caráter brasileiro\" e centralizar na Corte documentos de todo o país era uma forma de escrever **uma história oficial do Brasil**, que desse ao jovem Império uma identidade e um passado comuns. O IHGB queria **construir uma narrativa de nação**. Resposta **A**.",
        {"B": "O IHGB era uma instituição ligada à elite e ao Império; não debatia desigualdades sociais.",
         "C": "O instituto não tinha caráter de denúncia da colonização; buscava legitimar a ordem imperial.",
         "D": "O abolicionismo não era bandeira do IHGB, cuja elite estava ligada à ordem escravista.",
         "E": "A diversidade étnica podia aparecer, mas subordinada a uma ideia de nação unificada; não era o objetivo."},
        "Pense em por que um país recém-independente precisaria de historiadores e poetas para definir o \"caráter brasileiro\".",
        [rec(k48, "correta", "Plataforma Assaad"), rec(a48, "analise", "Projeto Agatha")],
        [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "IHGB e a construção da identidade nacional no Segundo Reinado"),
         cl(HIS, HISC, "Brasil Império", "Centralização imperial e produção de uma história oficial")],
        "**Objetivo:** reconhecer o papel do IHGB na construção da identidade nacional.\n\n**O que facilita:** a expressão \"caráter brasileiro\" aponta para a ideia de nação.\n\n**O que dificulta:** E pode atrair quem lembra do indianismo; mas o projeto era unificador.\n\n" + inep("H2", "mediana", 613),
        "Relacione o IHGB ao Romantismo indianista (Gonçalves Dias, José de Alencar) e ao concurso de 1844 vencido por Von Martius sobre \"como se deve escrever a história do Brasil\".",
        "Debates sobre quem é lembrado nos livros, estátuas e datas nacionais mostram que a disputa pela narrativa da nação continua.",
        recp(k48, a48),
        (u48, v48)),
    "49": mc(
        "Texto de P. L. V. Mussi sobre a mulher indígena terena na fronteira urbana: para entender a inserção dos povos indígenas nas cidades, **cuja memória reside na fala de seus sujeitos**, foi preciso construir um método baseado na **História Oral**, que revelasse vivências ainda não estudadas pela historiografia, as relações conflituosas de fronteira e os \"entrelugares\" construídos por esses grupos na luta contra a invisibilidade.\n\nA pergunta: por que o uso desse método se justifica?",
        "Se a memória desses povos está na **fala**, e não em documentos escritos, a História Oral é o modo de **registrar as trajetórias de sujeitos distantes das práticas de escrita**. Resposta **E**.",
        {"A": "O estudo trata de memória e inserção urbana, não de empregabilidade.",
         "B": "A História Oral não é método de recenseamento; não conta pessoas, registra trajetórias.",
         "C": "Nenhum método neutraliza totalmente o olhar do pesquisador; o texto não diz isso.",
         "D": "O método registra vivências; não promove o retorno dos grupos às aldeias."},
        "Releia: a memória dos indígenas urbanos \"**reside na fala dos seus sujeitos**\". Que fontes o historiador precisa usar?",
        [rec(k49, "correta", "Plataforma Assaad")],
        [cl(HIS, HISC, "Historiografia e fontes históricas", "História Oral como método para indígenas em contexto urbano"),
         cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Terena nas cidades e invisibilidade indígena")],
        "**Objetivo:** compreender a justificativa da História Oral como método.\n\n**O que facilita:** o texto diz que a memória está na fala.\n\n**O que dificulta:** B atrai quem associa \"invisibilidade\" à falta de dados estatísticos.\n\n" + inep("H2", "mediana", 624),
        "Proponha uma atividade de História Oral: entrevistar um morador antigo do bairro, gravar, transcrever e discutir o que esse tipo de fonte revela.",
        "O Censo 2022 mostrou que grande parte da população indígena brasileira vive fora de terras indígenas, muitas vezes em cidades.",
        recp(k49, "assaad19_indice"),
        (u49,)),
    "50": mc(
        "Texto de O. Ranum (*História da vida privada*): nos séculos XVII e XVIII, a **privatização do espaço** vai além do quarto. As *ruelles* (espaço entre a cama e a parede) e as **alcovas** são espaços além do leito, longe da porta da sala. Thomas Jefferson mandou construir uma parede em torno da cama para fechar completamente um pequeno cômodo onde só ele podia entrar.\n\nA pergunta: a partir do século XVII, o que a mudança na casa, para atender a novos hábitos, provocou?",
        "A valorização da intimidade levou à criação de espaços com **função própria**: lugares só para dormir, para ficar a sós, para receber visitas (a sala, a antecâmara). Isso é a **especialização dos aposentos**. Resposta **E**.",
        {"A": "Os novos espaços são pequenos (alcovas, cômodos além do leito); não houve ampliação dos recintos.",
         "B": "O texto não fala de iluminação.",
         "C": "A cozinha não é mencionada.",
         "D": "Os jardins não são mencionados."},
        "Repare que o texto cita vários **espaços com nomes e funções diferentes** (quarto, ruelle, alcova, sala, antecâmara).",
        [rec(k50, "correta", "Plataforma Assaad")],
        [cl(HIS, HISC, "Idade Moderna", "Vida privada e intimidade na Idade Moderna"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Transformações da casa e da noção de privacidade")],
        "**Objetivo:** relacionar novos hábitos (intimidade) à transformação dos espaços domésticos.\n\n**O que facilita:** os distratores B, C e D tratam de elementos ausentes no texto.\n\n**O que dificulta:** A pode atrair quem pensa em \"mais espaço\" como sinônimo de \"mais privacidade\".\n\n" + inep("H3", "facílima", 539),
        "Compare a planta de uma casa colonial brasileira com a de um apartamento atual e discuta como surgiram cômodos específicos (quarto individual, banheiro, escritório).",
        "O trabalho remoto fez muitas famílias adaptarem cômodos para uso específico (o \"home office\"), mostrando que a casa continua se transformando com os hábitos.",
        recp(k50, "assaad19_indice"),
        (u50,)),
    "51": mc(
        "Texto de A. R. Portugal (*O ayllu andino nas crônicas quinhentistas*): pesquisadores de sociedades indígenas se concentram em **documentos jurídico-administrativos** (visitas, testamentos, processos) e relatórios, deixando as **crônicas** em segundo plano. A autora discorda: as crônicas são **importantes fontes etnográficas**, sejam contemporâneas à conquista ou posteriores, e o fato de os autores serem humanistas ou pouco letrados não as desvaloriza.\n\nA pergunta: por que as fontes valorizadas no texto são relevantes para reconstruir a história das sociedades pré-colombianas?",
        "As crônicas oferecem uma visão diferente da que aparece nos documentos jurídico-administrativos produzidos pela administração colonial. Usá-las permite **relativizar os registros oficiais**, comparando-os com outros olhares. Resposta **D**.",
        {"A": "As crônicas não são resumos de catequese; o texto as valoriza como fontes etnográficas.",
         "B": "O texto não diz que as crônicas enfatizam a colonização; diz que trazem informações sobre os povos indígenas.",
         "C": "Crônicas são fontes escritas; não classificam sítios arqueológicos.",
         "E": "O texto propõe somar fontes, não substituir narrativas orais."},
        "O texto opõe dois tipos de fonte: **documentos oficiais** e **crônicas**. O que ganhamos ao usar as duas?",
        [rec(k51, "correta", "Plataforma Assaad"), rec(a51, "analise", "Projeto Agatha")],
        [cl(HIS, HISC, "Historiografia e fontes históricas", "Crônicas coloniais como fontes etnográficas"),
         cl(HIS, HISC, "América pré-colombiana", "Sociedades andinas e o ayllu")],
        "**Objetivo:** reconhecer o valor da diversidade de fontes na historiografia.\n\n**O que facilita:** o texto contrapõe explicitamente crônicas e documentos oficiais.\n\n**O que dificulta:** E é atraente para quem pensa que crônicas \"substituem\" relatos orais indígenas.\n\n" + inep("H4", "mediana", 646),
        "Leia com a turma trechos de crônicas (Guamán Poma de Ayala, Garcilaso de la Vega) e compare com a visão de documentos administrativos espanhóis.",
        "Pesquisas recentes com fontes indígenas e mestiças têm revisto a história da conquista da América, antes contada sobretudo pelos documentos dos conquistadores.",
        recp(k51, a51),
        (u51, v51)),
    "52": mc(
        "Texto de Gilson e Boehner: para **Tomás de Aquino** (século XIII), a lei é uma regra relativa às nossas ações; a norma suprema dos atos humanos é a **razão**; logo, a lei está submetida à razão. Porém, **é preciso que ela emane da comunidade**, ou de quem legitimamente a representa.\n\nA pergunta: no contexto do século XIII, que ideia a visão política do filósofo retoma?",
        "Tomás de Aquino recuperou Aristóteles para o pensamento cristão. Para Aristóteles, a lei e a política devem visar o **bem comum** da comunidade (a pólis). A ideia de uma lei racional que emana da comunidade retoma o **conceito de bem comum de Aristóteles**. Resposta **E**.",
        {"A": "Agostinho foi a grande influência platônica medieval; Tomás é conhecido por retomar Aristóteles.",
         "B": "O conformismo estoico não aparece; o texto trata de lei e comunidade.",
         "C": "Não há misticismo no texto; ele valoriza a razão.",
         "D": "Agostinho falava da felicidade em Deus; o trecho trata da lei e da comunidade política."},
        "Lembre: Santo Agostinho retomou **Platão**; São Tomás de Aquino retomou **Aristóteles**.",
        [rec(k52, "correta", "Plataforma Assaad"), rec(a52, "analise", "Projeto Agatha")],
        [cl(FIL, FILC, "Filosofia medieval", "Tomás de Aquino: lei, razão e bem comum"),
         cl(FIL, FILC, "Filosofia política", "Herança aristotélica na escolástica")],
        "**Objetivo:** reconhecer a influência aristotélica no pensamento político de Tomás de Aquino.\n\n**O que facilita:** quem conhece a relação Tomás-Aristóteles responde direto.\n\n**O que dificulta:** o termo \"bem comum\" não aparece no texto; é preciso relacionar \"comunidade\" e \"razão\" à política aristotélica.\n\n" + inep("H12", "difícil", 695),
        "Monte com a turma um quadro: Agostinho/Platão e Tomás/Aristóteles, com fé e razão, lei e cidade.",
        "A ideia de bem comum continua aparecendo em debates sobre leis e políticas públicas e em documentos como a Constituição.",
        recp(k52, a52),
        (u52, v52)),
    "53": mc(
        "**Texto I** (Tolstói, *Felicidade familiar*): \"Eu queria movimento e não um curso calmo da existência. Queria **excitação e perigo** e a oportunidade de **sacrificar-me por meu amor**. Sentia em mim uma superabundância de energia\". **Texto II** (Rousseau, *Os devaneios do caminhante solitário*): seu lema o obrigava a um enunciado mais exato da **verdade**; não bastava sacrificar-lhe o interesse, era preciso sacrificar também a fraqueza e a timidez: \"ter a coragem e a força de ser **sempre verdadeiro**\".\n\nA pergunta: que experiência os textos defendem?",
        "Tolstói exalta a intensidade, a energia e o impulso (vitalidade, impulsividade); Rousseau, a coragem de ser sempre verdadeiro (sinceridade). Ambos valorizam a experiência intensa e autêntica do indivíduo, típica do **ideal romântico**: uma experiência **estético-romântica**, marcada por **sinceridade, vitalidade e impulsividade**. Resposta **E**.",
        {"A": "Os textos valorizam paixão e intensidade, não a frieza lógica e a imparcialidade.",
         "B": "Não há referência ao sagrado ou à espiritualidade religiosa.",
         "C": "Os textos falam de experiências individuais, não de organização social e solidariedade coletiva.",
         "D": "Não há experimentação científica; há vivência subjetiva."},
        "Procure em cada texto as palavras de **emoção e intensidade**: \"excitação\", \"perigo\", \"energia\", \"coragem\", \"verdadeiro\".",
        [rec(k53, "correta", "Plataforma Assaad"), rec(a53, "analise", "Projeto Agatha")],
        [cl(FIL, FILC, "Filosofia moderna", "Rousseau e o ideal romântico de autenticidade"),
         cl(FIL, FILC, "Estética", "Vitalidade e sinceridade como ideais de existência")],
        "**Objetivo:** reconhecer o ideal romântico de existência em dois textos.\n\n**O que facilita:** as palavras de intensidade emocional são muitas.\n\n**O que dificulta:** é preciso perceber o ponto comum entre textos de assuntos diferentes (aventura e verdade).\n\n" + inep("H4", "mediana", 612),
        "Relacione os textos ao livro e ao filme *Na natureza selvagem* (Jon Krakauer cita Tolstói), discutindo o desejo de uma vida intensa e autêntica.",
        "A busca por \"autenticidade\" e por experiências intensas é tema recorrente na cultura contemporânea e nas redes sociais.",
        recp(k53, a53),
        (u53, v53)),
    "54": mc(
        "Trecho de Alfredo Bosi (*Dialética da colonização*): numa festa de Santo Antônio em 1975, depois do terço, o capelão começou a cantar a **Salve-Rainha em latim** (\"Salve Regina, mater misericordiae\") e foi seguido sem hesitação pelos presentes; depois rezaram, também cantada, toda a **ladainha de Nossa Senhora em latim**. \"Eu olhava e não acabava de crer: aqueles **caboclos** que eu via mourejando de serventes nas obras do bairro estavam agora ali **acaipirando lindamente a poesia medieval** do responso.\"\n\nA pergunta: o estranhamento do autor relaciona-se ao encontro de temporalidades que fazem o quê?",
        "Trabalhadores pobres, sem estudo formal de latim, cantavam de memória orações medievais trazidas na colonização, com seu jeito caipira. Tempos diferentes (a Idade Média europeia, a colônia, o presente de 1975) se encontram numa prática viva. Isso **revela permanências culturais**. Resposta **E**.",
        {"A": "Os fiéis seguem os ritos com devoção; não os questionam.",
         "B": "Não há mistura de religiões diferentes; é uma cerimônia católica.",
         "C": "É o contrário: uma tradição erudita (o latim litúrgico) foi apropriada pelo povo.",
         "D": "O latim foi aprendido pela tradição oral, não pela escola."},
        "Pergunte-se: como um servente de obra de 1975 sabia cantar uma ladainha medieval em latim? Que tipo de transmissão é essa?",
        [rec(k54, "correta", "Plataforma Assaad"), rec(a54, "enunciado", "Projeto Agatha")],
        [cl(SOC, DIV, "Cultura Material e imaterial", "Permanências culturais: latim litúrgico na religiosidade caipira"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Cultura popular e tradição colonial")],
        "**Objetivo:** reconhecer a permanência de práticas culturais através do tempo.\n\n**O que facilita:** o espanto do autor deixa claro o contraste de temporalidades.\n\n**O que dificulta:** C pode atrair quem associa latim a elite; mas o movimento é o inverso (popularização).\n\n" + inep("H5", "mediana", 681),
        "Peça que os alunos pesquisem rezas, cantos ou festas da família transmitidos oralmente há gerações e identifiquem suas origens.",
        "Festas juninas, folias de reis e rezas cantadas continuam vivas no interior do Brasil e são registradas como patrimônio imaterial por estados e pelo IPHAN.",
        recp(k54, a54),
        (u54, v54)),
    "55": mc(
        "Texto do Portal Brasil: o **frevo** é forma de expressão musical, coreográfica e poética enraizada no Recife e em Olinda; mescla gêneros musicais, danças, capoeira e artesanato; é uma das mais ricas expressões da **inventividade e capacidade de realização popular**; promove a criatividade e o respeito à diversidade cultural. Em 2012, a Unesco o proclamou **Patrimônio Imaterial da Humanidade**.\n\nA pergunta: que característica justifica sua condição de Patrimônio Imaterial?",
        "Patrimônio imaterial são práticas, saberes e expressões que uma comunidade cria, recria e transmite. O frevo é fruto da **mescla** de várias tradições e da \"capacidade de realização popular\": é a **expressão de sentidos construídos coletivamente**. Resposta **B**.",
        {"A": "O texto destaca o caráter **popular** do frevo, não sua apropriação pela elite.",
         "C": "O frevo é descrito como mistura e respeito à diversidade, não como dominação de um grupo.",
         "D": "O turismo pode existir, mas não é critério para o reconhecimento como patrimônio imaterial.",
         "E": "Patrimônio imaterial não depende de monumentos; monumentos são patrimônio material."},
        "**Imaterial** = práticas e saberes vivos, criados e transmitidos por uma coletividade (não prédios ou objetos).",
        [rec(k55, "correta", "Plataforma Assaad"), rec(a55, "correta", "Projeto Agatha")],
        [cl(SOC, DIV, "Cultura Material e imaterial", "Frevo como Patrimônio Imaterial da Humanidade"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Cultura popular e construção coletiva de sentidos")],
        "**Objetivo:** compreender o conceito de patrimônio imaterial a partir do frevo.\n\n**O que facilita:** o texto fala em \"capacidade de realização popular\" e \"mescla\".\n\n**O que dificulta:** E confunde patrimônio imaterial com material.\n\n" + inep("H5", "fácil", 575),
        "Peça que a turma liste bens imateriais registrados pelo IPHAN (samba de roda, capoeira, ofício das baianas de acarajé) e discuta o que eles têm em comum.",
        "Novos registros de patrimônio imaterial pelo IPHAN e pela Unesco ocorrem periodicamente, valorizando expressões populares brasileiras.",
        recp(k55, a55),
        (u55, v55)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 2º dia (caderno 6 cinza): fichas das questões 111 a 120 (Linguagens).

Figuras conferidas nos blocos do banco (data/enem/2013/img/blocos/): cartão "Dia do Cartão-Postal, 28 de abril"
(113); esculturas de madeira com rostos de boca aberta e dentes à mostra (117, Texto I); cartaz "Essa corrente
precisa de você. Doe sangue." do Ministério da Saúde (119).
"""
from base import cl, mc, salvar
from r2013rea_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas nesta sessão (job do firecrawl, 22/12/2026): em todas a letra publicada ("caderno
# cinza") aparece e coincide com o gabarito oficial do banco. Endereços de docs/status/listas/descomplica_2013rea_D2.txt.
# Q112: o índice lista esta página como uma segunda "Questão 100" e a página diz "questão 100"; o texto (Mar
# português) e a letra (A) são os da Q112 do caderno 6.
registrar("111", "o-rio-que-fazia-uma-volta-atras-de-nossa-casa-era-imagem-de-um-vidro-mole-que-fazia-uma-volta-atra/")
registrar("112", "nos-versos-1-e-2-hiperbole-e-metonimia-foram-utilizadas-para-subverter-realidade-qual-o-obje/")
registrar("113", "o-cartao-postal-e-um-genero-textual-geralmente-usado-por-turistas-quando-estao-viajando-para-enviar/")
registrar("114", "aptidao-fisica-em-termos-gerais-pode-ser-definida-como-capacidade-que-um-individuo-possui-para/")
registrar("115", "sonhei-com-um-general-de-ombros-largos-que-fedia-e-que-no-sonho-apontava-poesia/")
registrar("116", "informacoes-ao-paciente-nimesulida-acao-esperada-medicamento-nimesulida-possui-propriedades/")
registrar("117", "partir-dos-textos-apresentados-os-trabalhos-que-sao-pertinentes-criacao-popular-caracterizam-se/")
registrar("118", "claramente-nas-ultimas-duas-decadas-constituiu-se-uma-cultura-masculina-da-modificacao-corporal/")
registrar("119", "propagandas-fazem-uso-de-diferentes-recursos-para-garantir-o-efeito-apelativo/")
registrar("120", "no-fragmento-escolhas-lexicais-remetem-origens-geograficas-e-sociais-da-literatura-de-cordel/")

EF, ARTES = "Educação Física", "Artes"
TXT = "Estudo do texto"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
LIT = "Estudo do texto literário"
PLS = "produção literária e processo social"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
ART_LIT = ("articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado "
           "ao momento de sua produção")
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
FUN = "Funções da linguagem e comunicação (complemento)"
COR = "Estudo das práticas corporais"
PRT = "Produção e recepção de textos artísticos"

F = {
    "111": mc(
        "Poema de Manoel de Barros (O livro das ignorãças): \"O rio que fazia uma volta atrás de nossa casa era a imagem de um vidro mole que fazia uma volta atrás de casa.\" Um homem passa e diz que essa volta se chama enseada. \"Não era mais a imagem de uma cobra de vidro que fazia uma volta atrás da casa. Era uma enseada. Acho que o nome empobreceu a imagem.\"\n\nA pergunta: a poética de Manoel de Barros é marcada por \"narrativas alegóricas\", visíveis nas imagens do texto. Que recurso representa essa característica no poema?",
        "O eu lírico não vê o rio como rio: ele o transforma em **\"vidro mole\"** e em **\"cobra de vidro\"**. Isso é **transfiguração**: dar ao rio outra forma, por meio de imagens. Quando o homem dá o nome técnico (\"enseada\"), a imagem se perde. Resposta **C**.",
        {"A": "O poema fala de uma lembrança da casa, mas o recurso que cria a alegoria é transformar o rio, não lembrar a infância.",
         "B": "O olhar objetivo é o do homem que diz \"enseada\", e o poeta diz que ele empobreceu a imagem; é o contrário da poesia.",
         "D": "O poeta não rejeita o vidro e a cobra; ele lamenta a perda dessas imagens.",
         "E": "O poema não fala de subconsciente; a casa e o rio são o cenário, não um recorte."},
        "Em que coisas o rio se transforma no olhar do poeta? E o que acontece com essas imagens quando aparece a palavra \"enseada\"?",
        recs("111"),
        [cl(POR, LIT, REP, "Imagem poética e transfiguração em Manoel de Barros"),
         cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Linguagem poética e linguagem técnica")],
        prof("111",
             "reconhecer a transfiguração da realidade como recurso da poesia de Manoel de Barros.",
             "as imagens \"vidro mole\" e \"cobra de vidro\" aparecem literalmente na alternativa C.",
             "a palavra \"transfiguração\" pode ser desconhecida; e o enunciado fala em \"narrativas alegóricas\", termo abstrato que afasta o aluno do texto."),
        "Peça que os alunos escolham um elemento da paisagem da escola e escrevam duas frases: uma com o nome técnico e outra com uma imagem poética.",
        "Poemas de Manoel de Barros aparecem com frequência em vestibulares e livros didáticos, sobretudo pelo jogo entre linguagem poética e linguagem comum.",
        recsp("111"),
        fontes("111")),
    "112": mc(
        "Poema \"Mar português\", de Fernando Pessoa: \"Ó mar salgado, quanto do teu sal / São lágrimas de Portugal! / Por te cruzarmos, quantas mães choraram, / Quantos filhos em vão rezaram! (...) Valeu a pena? Tudo vale a pena / Se a alma não é pequena. / Quem quer passar além do Bojador / Tem que passar além da dor.\"\n\nA pergunta: nos versos 1 e 2, a hipérbole e a metonímia subvertem a realidade. Qual é o objetivo disso no tema do poema?",
        "Dizer que parte do sal do mar são lágrimas de Portugal é um **exagero (hipérbole)**: mostra que o sofrimento do povo foi enorme. A **metonímia** está em \"Portugal\", que chora no lugar dos portugueses, e no sal, que liga o mar às lágrimas. O poema mostra esse sofrimento para dizer que ele **\"valeu a pena\"**: a dor engrandece os **feitos das grandes navegações**. Resposta **A**.",
        {"B": "O choro é das mães e do povo português; o poema não compara esse choro ao da natureza.",
         "C": "O poema fala do custo humano das viagens (mortes, separações), não de problemas técnicos da navegação.",
         "D": "O poema não fala de batalhas perdidas nem culpa as correntes marítimas.",
         "E": "Não há sons do mar nem batalhas no Atlântico; o lamento é das famílias dos navegadores."},
        "O poema pergunta \"Valeu a pena?\" e responde \"Tudo vale a pena\". Para que, então, ele mostra tanto sofrimento no começo?",
        recs("112"),
        [cl(POR, LIT, REP, "Hipérbole e metonímia em \"Mar português\""),
         cl(POR, FUN, "Funções da linguagem", "Figuras de linguagem e construção do tema")],
        prof("112",
             "relacionar figuras de linguagem (hipérbole, metonímia) ao tema do poema: o preço e a grandeza das navegações.",
             "o poema é conhecido e a pergunta \"Valeu a pena?\" deixa clara a ideia de exaltação.",
             "o aluno precisa ver que a dor não é só lamento: ela serve para engrandecer a conquista. Quem para nos versos 3 e 4 pode achar que o tema é só o sofrimento.",
             "A página do Descomplica usada nos recursos numera esta questão como 100; o texto e a letra são os da questão 112 do caderno cinza."),
        "Peça que os alunos identifiquem no poema os versos de sofrimento e os de exaltação, e expliquem como os dois se juntam na resposta \"Tudo vale a pena\".",
        "O cabo Bojador, citado no poema, fica na costa ocidental da África e é lembrado como um marco das navegações portuguesas.",
        recsp("112"),
        fontes("112")),
    "113": mc(
        "Cartão-postal desenhado, com corações e a frase \"Dia do Cartão-Postal\" escrita em letras grandes. Do lado do endereço, a data \"28/4/1880\" e a mensagem \"O Brasil instituiu o cartão-postal por meio do decreto n. 7.695, promulgado pelo então imperador D. Pedro II\". Embaixo, \"28 de abril\".\n\nA pergunta: o cartão-postal apresentado é uma peça publicitária. Qual é a intenção dela?",
        "O destaque do cartão é a frase **\"Dia do Cartão-Postal\"**, com a data **28 de abril**, e a mensagem explica que nesse dia, em 1880, D. Pedro II criou o cartão-postal no Brasil. A peça **comemora a data da instituição do cartão-postal no Brasil, no tempo do Império**. Resposta **E**.",
        {"A": "O cartão não mostra paisagem nenhuma; tem corações, texto e um selo desenhado.",
         "B": "O cartão não pede que ninguém envie cartões; ele lembra uma data.",
         "C": "Não há nenhuma menção a cartão virtual ou a site.",
         "D": "Os corações não indicam um ponto turístico; não há lugar nenhum anunciado."},
        "Qual é a frase escrita com as letras maiores? E o que diz a mensagem do lado direito?",
        recs("113"),
        [cl(POR, TXT, LEIT, "Cartão-postal comemorativo"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Uso de um gênero com outra finalidade")],
        prof("113",
             "reconhecer a finalidade de um texto que usa a forma de um gênero (cartão-postal) para outro propósito.",
             "a frase \"Dia do Cartão-Postal\" ocupa metade do cartão, e a data aparece duas vezes.",
             "a alternativa A descreve o uso comum do cartão-postal, citado no próprio enunciado, e atrai quem não olha a imagem."),
        "Peça que os alunos criem um cartão-postal comemorativo de outra data e expliquem que elementos mostram a intenção da peça.",
        "Fotos e mensagens de viagem hoje circulam sobretudo por aplicativos e redes sociais, mas os cartões-postais ainda são vendidos em pontos turísticos.",
        recsp("113"),
        fontes("113")),
    "114": mc(
        "Trecho de M. V. Nahas sobre aptidão física. Ele diz que ter uma boa amplitude nos movimentos das diversas partes do corpo é um dos componentes da aptidão física ligada à saúde, porque dá mais disposição para as atividades do dia a dia, como alcançar os próprios pés.\n\nA pergunta: qual componente da aptidão física o texto destaca?",
        "A **amplitude de movimento** das articulações, como a de quem consegue tocar os próprios pés, é o que se chama **flexibilidade**. Resposta **E**.",
        {"A": "Força é a capacidade de vencer uma resistência, como levantar um peso; o texto não fala disso.",
         "B": "Agilidade é mudar de direção com rapidez; não é o caso de alcançar os pés.",
         "C": "Equilíbrio é manter o corpo estável; o texto não fala de postura nem de apoio.",
         "D": "Velocidade é fazer um movimento no menor tempo possível; o texto não fala de rapidez."},
        "Que movimento o texto dá como exemplo? Que palavra usamos para alguém que consegue fazer esse movimento com amplitude?",
        recs("114"),
        [cl(EF, COR, "exercício físico e saúde", "Flexibilidade como componente da aptidão física"),
         cl(EF, COR, "condicionamentos e esforços físicos", "Componentes da aptidão física")],
        prof("114",
             "associar a descrição de \"amplitude de movimento\" ao nome do componente da aptidão física (flexibilidade).",
             "o exemplo de alcançar os próprios pés é concreto e conhecido.",
             "o texto não usa a palavra \"flexibilidade\"; o aluno precisa saber o nome do componente a partir da definição."),
        "Faça com a turma testes simples de cada componente (sentar e alcançar, equilíbrio num pé só, corrida curta) e peça que os alunos nomeiem o que cada teste mede.",
        "Alongamentos e exercícios de mobilidade fazem parte das recomendações de atividade física, sobretudo para manter a autonomia com o envelhecimento.",
        recsp("114"),
        fontes("114")),
    "115": mc(
        "Poema \"Grupo escolar\", de Antônio Carlos Brito, escrito no período da ditadura militar. O eu lírico sonha com um general de ombros largos que \"fedia\" e apontava a poesia, \"enquanto um pássaro pensava suas penas / e já sem resistência resistia\". O general acorda; o eu lírico vê seus olhos que tremiam, o queixo \"modelado a esquadria\", e fixa no céu uma imagem: \"poesia, esta química perversa, / este arco que desvela e me repõe / nestes tempos de alquimia\".\n\nA pergunta: o que mostra a forma que o eu lírico encontrou para expressar esse momento?",
        "O fim do poema define a poesia como uma **\"química\"** que **\"desvela\"** (revela) e **\"repõe\"** (renova) o eu lírico em tempos difíceis. A poesia aparece como forma de **resistir** à ditadura, assim como o pássaro que, \"já sem resistência\", ainda resistia. A possibilidade de resistir está na **renovação e transformação proposta pela poesia**. Resposta **D**.",
        {"A": "O mau cheiro do general é justamente uma marca negativa que enfraquece a imagem de força dos militares.",
         "B": "O queixo \"modelado a esquadria\" descreve o general, mas o poema não o liga à racionalidade do governo; e o centro do poema é a poesia.",
         "C": "O verso sobre a dinastia mostra que o tempo vai acabar com ela, não que dinastias não fazem diferença.",
         "E": "O pássaro \"resistia\": o poema diz o contrário de que a resistência não seria possível."},
        "Leia os três últimos versos. Como o poeta define a poesia, e o que ela faz com ele?",
        recs("115"),
        [cl(POR, LIT, ART_LIT, "Poesia e ditadura militar no Brasil"),
         cl(POR, LIT, PLS, "Poesia como resistência")],
        prof("115",
             "relacionar as imagens de um poema ao contexto da ditadura militar e à ideia de poesia como resistência.",
             "o enunciado já dá o contexto histórico, e a alternativa D retoma as palavras do fim do poema (\"química\", \"desvela\", \"repõe\").",
             "o poema é cheio de imagens abertas (\"pássaro pensava suas penas\", \"tempos de alquimia\"); E usa o duplo sentido de \"penas\" e atrai quem não lê o verso seguinte (\"resistia\")."),
        "Peça que os alunos listem as imagens do general e as imagens da poesia no poema, e comparem os dois grupos.",
        "A Comissão Nacional da Verdade investigou violações de direitos humanos cometidas durante a ditadura militar no Brasil.",
        recsp("115"),
        fontes("115")),
    "116": mc(
        "Fragmento de bula do remédio nimesulida. Diz que ele tem ação anti-inflamatória, analgésica e antipirética; deve ser guardado em temperatura ambiente (entre 15 e 30 ºC), longe da luz; não é recomendado para grávidas e mulheres que amamentam. Em \"cuidados de administração\": \"Siga a orientação do seu médico, respeitando sempre os horários, as doses e a duração do tratamento\"; se os sintomas não melhorarem em 5 dias, procurar o médico; usar depois das refeições.\n\nA pergunta: pela leitura, o paciente fica sabendo que o remédio deve ser...",
        "A bula pede que o paciente respeite **\"sempre os horários\"** definidos pelo médico e tome o remédio **depois das refeições**. Ou seja, ele deve ser **administrado em horários específicos**. Resposta **C**.",
        {"A": "A bula diz temperatura ambiente, entre 15 e 30 ºC; não fala em geladeira.",
         "B": "A bula não diz de quantas em quantas horas tomar; manda seguir o médico.",
         "D": "A bula fala em procurar o médico se os sintomas não melhorarem em 5 dias, não em tomar por uma semana.",
         "E": "A bula não restringe o uso a adultos; restringe para grávidas e mulheres que amamentam."},
        "Leia o item \"Cuidados de administração\". Que palavra aparece logo depois de \"respeitando sempre\"?",
        recs("116"),
        [cl(POR, TXT, LEIT, "Leitura de bula de remédio"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Texto instrucional")],
        prof("116",
             "localizar uma informação explícita num texto instrucional (bula).",
             "o texto é dividido em itens com títulos, e a resposta está num deles.",
             "cada distrator troca um detalhe da bula (temperatura, 5 dias, grávidas); quem lê com pressa confunde os números."),
        "Leve bulas reais e peça que os alunos achem, em cada uma, as informações de guarda, dose e restrições de uso.",
        "As bulas dos remédios registrados no Brasil podem ser consultadas no site da Anvisa.",
        recsp("116"),
        fontes("116")),
    "117": mc(
        "Texto I: foto de várias esculturas de madeira iguais, com rostos de olhos arregalados, boca aberta e dentes à mostra (site da Univasf). Texto II, do Pequeno dicionário da arte do povo brasileiro, de L. C. Frota: partindo do \"chão coletivo\" da comunidade rural ou das cidades, surgem indivíduos que criam \"uma obra de feição original, autoral, única\"; o artista recorre à memória para construir sua biografia, seu projeto artístico e sua identidade social.\n\nA pergunta: segundo os textos, como se caracterizam os trabalhos de criação popular?",
        "O Texto II diz que o artista popular parte da sua comunidade, mas cria uma obra **original, autoral e única**, a partir da **própria memória e biografia**. É uma **abordagem própria da realidade e do contexto, com criação pessoal**. Resposta **D**.",
        {"A": "O texto não fala de tema nacionalista; fala de memória e identidade do artista.",
         "B": "A arte popular não segue as técnicas da arte acadêmica; o texto destaca o caminho próprio do artista.",
         "C": "O texto não liga a arte popular a museus e galerias da arte canônica.",
         "E": "O texto destaca a obra individual (\"autoral, única\"), não técnicas comuns a um grupo que formam movimentos."},
        "Que três adjetivos o Texto II usa para a obra do artista popular?",
        recs("117"),
        [cl(ARTES, PRT, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte popular e autoria"),
         cl(ARTES, PRT, "Artes Visuais", "Escultura popular em madeira")],
        prof("117",
             "compreender a arte popular como criação autoral ligada à memória e à identidade do artista.",
             "o Texto II traz as palavras-chave \"original, autoral, única\".",
             "a foto mostra várias peças parecidas, o que pode levar o aluno à alternativa E (técnicas e temas comuns a um grupo); é preciso priorizar o que o Texto II afirma."),
        "Peça que os alunos pesquisem um artista popular da sua região e descrevam o que torna a obra dele única.",
        "Museus, feiras e centros culturais de várias regiões do país expõem e vendem obras de artistas populares.",
        recsp("117"),
        fontes("117")),
    "118": mc(
        "Trecho de coluna de C. Calligaris (Folha de S.Paulo): \"Músculos impossíveis e invejáveis\". Ele diz que se formou uma cultura masculina de modificação do corpo; que ele mesmo levanta ferro há 35 anos e acha ótimo; mas que parte dos malhadores não encontra saúde: a insatisfação com o corpo vira obsessão doentia. Por mais que treinem e fiquem fortes, acham o próprio corpo feio, miúdo ou gordo, vigiam o espelho e são as primeiras vítimas do uso desregrado de substâncias que prometem aumentar os músculos.\n\nA pergunta: qual é a principal característica do corpo que essas pessoas perseguem?",
        "O texto fala de \"levantar ferro\", de músculos \"impossíveis e invejáveis\", do medo de parecer \"miúdo\" e de substâncias para o **crescimento muscular**. O modelo perseguido é o da **hipertrofia** (aumento do volume dos músculos), para ampliar o desenho da massa muscular. Resposta **C**.",
        {"A": "O texto não fala de desempenho atlético nem de agilidade.",
         "B": "O equilíbrio não aparece; a preocupação é com a aparência do corpo.",
         "D": "O texto descreve o contrário de relaxamento: angústia, obsessão e insatisfação.",
         "E": "O texto não fala de flexibilidade nem de prevenção de lesões."},
        "Procure no texto as expressões ligadas a músculos (título, \"levanto ferro\", \"crescimento muscular\"). Qual alternativa fala do tamanho dos músculos?",
        recs("118"),
        [cl(EF, COR, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Hipertrofia e padrão de corpo masculino"),
         cl(EF, COR, "exercício físico e saúde", "Distorção da imagem corporal e uso de substâncias")],
        prof("118",
             "identificar o padrão de corpo (hipertrofia) descrito num texto de opinião sobre a cultura da malhação.",
             "o título e as expressões \"levanto ferro\" e \"crescimento muscular\" apontam para a resposta.",
             "o aluno precisa conhecer o termo \"hipertrofia\"; as demais alternativas citam outras capacidades físicas que também parecem ligadas à academia."),
        "Discuta com a turma imagens de corpos em propagandas e redes sociais e o que elas mostram ou escondem sobre saúde.",
        "O uso de esteroides anabolizantes sem indicação médica traz riscos à saúde, e a venda desses remédios exige receita.",
        recsp("118"),
        fontes("118")),
    "119": mc(
        "Cartaz do Ministério da Saúde. Uma moça sorridente estende a mão para o leitor; ao fundo, uma fila de pessoas de mãos dadas e braços erguidos. O texto: \"Essa corrente precisa de você. Doe sangue. Faça disso um hábito. Seja um doador. Um grande ato incentivado e apoiado pelo SUS. Procure o hemocentro mais próximo.\"\n\nA pergunta: entre os recursos verbais e não verbais usados para persuadir, qual se destaca?",
        "A palavra **\"corrente\"** aparece na frase principal, e a imagem mostra uma **corrente de pessoas de mãos dadas**. A moça **estende a mão** para o leitor, como quem o convida a entrar na corrente. A palavra e as imagens se reforçam. Resposta **B**.",
        {"A": "\"Hábito\" e \"hemocentro\" aparecem em frases diferentes, sem a ligação que se vê entre \"corrente\" e a imagem.",
         "C": "\"Um grande ato\" está no texto, mas é só verbal; o destaque do cartaz está na junção de palavra e imagem.",
         "D": "As pessoas do cartaz parecem saudáveis, mas o público-alvo é quem pode doar; a imagem serve para formar a corrente.",
         "E": "O cartaz não informa quantas pessoas precisam de sangue."},
        "Que palavra do texto aparece também na imagem, desenhada pelas pessoas ao fundo?",
        recs("119"),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Corrente: palavra e imagem em cartaz"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Persuasão em campanha de saúde")],
        prof("119",
             "reconhecer como texto verbal e imagem se combinam para persuadir numa campanha pública.",
             "a palavra \"corrente\" e as pessoas de mãos dadas são o centro do cartaz.",
             "A, C e D citam elementos reais do cartaz; o aluno precisa escolher o que junta o verbal e o não verbal, como pede o enunciado."),
        "Peça que os alunos criem um cartaz de campanha em que uma palavra-chave e a imagem se reforcem, como no exemplo.",
        "O Ministério da Saúde faz campanhas de doação de sangue ao longo do ano, sobretudo quando os estoques dos hemocentros ficam baixos.",
        recsp("119"),
        fontes("119")),
    "120": mc(
        "Fragmento de cordel de A. F. Cruz: \"História da máquina que faz o mundo rodar\". O poema lista quem joga dinheiro esperando ganhar: \"Cego, aleijado e moleque, / Padre, doutor e soldado, (...) Matuto, senhor de engenho, / Praciano e mandioqueiro, / Do agreste ao sertão / Todos jogam seu dinheiro\". Mais adiante cita a crença de que \"quem não for no Juazeiro / Depois de morto ainda vai\".\n\nA pergunta: que palavras remetem às origens geográficas e sociais da literatura de cordel?",
        "O cordel tem sua origem mais forte no **Nordeste**. As palavras **agreste** e **sertão** são regiões nordestinas; **Juazeiro** é um lugar da região que o poema cita como destino de devoção; **matuto** e **senhor de engenho** são tipos sociais do mundo rural nordestino. Resposta **B**.",
        {"A": "Cego, soldado, juiz de direito existem em qualquer lugar; não remetem a uma região.",
         "C": "Comandante, delegado, dinheiro e resultado não são marcas regionais; só \"praciano\" se aproxima.",
         "D": "São palavras do assunto do poema (aposta, verdade), não da origem do cordel.",
         "E": "São palavras ligadas à crença e à morte, presentes em muitas regiões."},
        "Quais palavras do poema nomeiam lugares? E quais nomeiam tipos de pessoa do campo?",
        recs("120"),
        [cl(POR, LIT, PLS, "Literatura de cordel e o Nordeste"),
         cl(POR, ALP, CONTEXTO, "Seleção lexical regional")],
        prof("120",
             "reconhecer marcas regionais (lugares, tipos sociais) no vocabulário de um cordel.",
             "a alternativa B reúne nomes de lugares (agreste, sertão, Juazeiro) que o aluno nordestino ou quem estudou o cordel reconhece logo.",
             "várias alternativas misturam palavras do poema; é preciso separar o que é regional do que é geral."),
        "Peça que os alunos escrevam uma estrofe de cordel sobre a própria cidade, usando nomes de lugares e tipos de pessoa da região.",
        "Folhetos de cordel continuam sendo produzidos e vendidos em feiras, e muitos cordelistas publicam também na internet.",
        recsp("120"),
        fontes("120")),
}

salvar(PROVA, F)

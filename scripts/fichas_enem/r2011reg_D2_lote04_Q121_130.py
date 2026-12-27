#!/usr/bin/env python3
"""ENEM 2011, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 121 a 130 (Linguagens)."""
from base import cl, mc, salvar
from r2011reg_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 27/12/2026 (endereços da lista docs/status/listas/descomplica_2011_D2.txt).
# Em todas as 10, a frase "A resposta correta da questão N ... é a alternativa X" traz o número certo da questão
# e a letra do gabarito oficial (estas páginas não têm comentário escrito, só a letra).
registrar("121", "e-agua-que-nao-acaba-mais-dados-preliminares-divulgados-por-pesquisadores-da-universidade-federal/")
registrar("122", "o-recurso-grafico-utilizado-no-anuncio-publicitario-de-destacar-potencial-supressao-de-trecho/")
registrar("123", "considerando-autoria-e-selecao-lexical-desse-texto-bem-como-os-argumentos-nele-mobilizados/")
registrar("124", "o-produtor-de-anuncios-publicitarios-utiliza-se-de-estrategias-persuasivas-para-influenciar-o/")
registrar("125", "entre-ideia-e-tecnologia-o-grande-conceito-por-tras-museu-da-lingua-e-apresentar-o-idioma-como/")
registrar("126", "o-brasil-sempre-deu-respostas-rapidas-atraves-da-solidariedade-seu-povo-mas-mesma-forca-que/")
registrar("127", "o-texto-e-uma-propaganda-de-um-adocante-que-tem-o-seguinte-mote-mude-sua-embalagem-estrategia/")
registrar("128", "motivadas-ou-nao-historicamente-normas-prestigiadas-ou-estigmatizadas-pela-comunidade-sobrepoem-se/")
registrar("129", "o-humor-da-tira-decorre-da-reacao-de-uma-das-cobras-com-relacao-ao-uso-de-pronome-pessoal-reto-em/")
registrar("130", "mandioca-mais-um-presente-da-amazonia-aipim-castelinha-macaxeira-maniva-maniveira/")

ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
FUN = "Funções da linguagem e comunicação (complemento)"
GRA = "Gramática da língua portuguesa (complemento)"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")

# Texto do anúncio do Conar, comum às questões 122 e 123.
CONAR = ("Anúncio do Conar (Conselho Nacional de Autorregulamentação Publicitária) na revista Veja (2009). Título: \"O Conar "
         "existe para coibir os exageros na propaganda.\" Logo abaixo vem a frase \"E ele é 100% eficiente nesta missão.\", "
         "riscada com um traço. Ao lado, o logotipo: \"Propaganda boa é propaganda responsável.\" O texto diz: \"Nós "
         "adoraríamos dizer que somos perfeitos. [...] E só não falamos isso por um pequeno detalhe: seria uma mentira.\" "
         "Explica que não usa o eufemismo \"meia-verdade\", porque para o Conar só existem a verdade e a mentira; que o "
         "Conar \"nasceu há 29 anos (viu só? não arredondamos para 30)\" para zelar pela ética na publicidade; que faz "
         "isso porque é a única forma de a propaganda ter credibilidade (\"para que serviria a propaganda se o consumidor "
         "não acreditasse nela?\"). Termina: \"Qualquer pessoa que se sinta enganada por uma peça publicitária pode fazer "
         "uma reclamação ao Conar. Ele analisa cuidadosamente todas as denúncias e, quando é o caso, aplica a punição.\"")

F = {
    "121": mc(
        "Notícia da revista Época (2010), \"É água que não acaba mais\": dados preliminares de pesquisadores da Universidade Federal do Pará apontaram o Aquífero Alter do Chão, sob o Amazonas, o Pará e o Amapá, como o maior depósito de água potável do planeta, com cerca de 86 000 km³. \"Essa quantidade de água seria suficiente para abastecer a população mundial durante 500 anos\", diz um geólogo da universidade. O Alter do Chão tem quase o dobro do volume do Aquífero Guarani (45 000 km³), até então a maior reserva subterrânea do mundo.\n\nA pergunta: a função referencial predomina porque o autor prioriza o quê?",
        "A notícia apresenta dados de uma pesquisa: localização, volume em quilômetros cúbicos, comparação com outro aquífero, fala de um especialista. O foco está na informação, com números e fatos. Na função referencial, o autor **prioriza os aspectos objetivos e precisos**. Resposta **B**.",
        {"A": "O autor não dá opiniões próprias; relata dados e a fala de um especialista.",
         "C": "Persuadir o leitor é a função conativa (apelativa), que não predomina na notícia.",
         "D": "Os elementos estéticos caracterizam a função poética.",
         "E": "A notícia destaca dados objetivos, não aspectos subjetivos."},
        "Quantos números aparecem na notícia? Eles servem para informar ou para expressar sentimentos?",
        recs("121"),
        [cl(POR, FUN, "Funções da linguagem", "Função referencial numa notícia"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Notícia de divulgação científica")],
        prof("121",
             "identificar as marcas da função referencial numa notícia de divulgação científica.",
             "o enunciado já diz qual função predomina; basta reconhecer sua característica.",
             "o título (\"É água que não acaba mais\") tem tom expressivo e pode levar o aluno a buscar subjetividade no texto.",
             "A H19 pede analisar a função da linguagem predominante nos textos em situações específicas de interlocução; aqui o passo decisivo é ligar os dados numéricos e a fala do especialista à função referencial."),
        "Peça que os alunos reescrevam a notícia em duas versões: uma com função emotiva (como um desabafo) e outra com função conativa (como uma campanha). Comparem as marcas de cada uma.",
        "No Brasil, a Lei das Águas (Lei 9.433, de 1997) criou a Política Nacional de Recursos Hídricos, que trata a água como bem público de valor econômico.",
        recsp("121"),
        fontes("121")),
    "122": mc(
        CONAR + "\n\nA pergunta: o recurso gráfico de riscar um trecho do anúncio reforça qual estratégia?",
        "Num anúncio comum, o anunciante exalta o que oferece. Aqui o próprio Conar escreve \"E ele é 100% eficiente nesta missão\" e risca a frase, mostrando que ela seria um exagero, justamente o que o Conar existe para coibir. O anúncio usa a publicidade para falar da própria publicidade (**metalinguagem**) e **subverte o fazer publicitário**, admitindo seus limites em vez de exagerar. Resposta **D**.",
        {"A": "O título não é destacado em prejuízo do resto; o texto todo desenvolve a mesma ideia.",
         "B": "O \"nós\" do texto é o Conar, não inclui o leitor; e não é esse o efeito do trecho riscado.",
         "C": "A idade do Conar aparece como exemplo de honestidade (\"não arredondamos para 30\"), não como história usada como argumento de autoridade.",
         "E": "O efeito do trecho riscado não vem de um jogo de palavras, mas da correção de um exagero."},
        "Por que o Conar riscaria uma frase do próprio anúncio? O que essa frase teria de errado para um órgão que combate exageros?",
        recs("122"),
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Estratégia argumentativa num anúncio"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Recurso gráfico: o trecho riscado")],
        prof("122",
             "reconhecer como o trecho riscado constrói a estratégia do anúncio.",
             "o próprio texto explica a ideia: dizer que o Conar é perfeito seria mentira.",
             "é preciso relacionar o recurso gráfico à noção de metalinguagem e perceber que o anúncio rompe com a lógica comum da publicidade; as outras alternativas descrevem traços reais do texto que não explicam o trecho riscado.",
             "A H24 pede reconhecer no texto estratégias argumentativas empregadas para o convencimento do público, como a sedução; aqui o passo decisivo é ver que admitir um limite (riscar o \"100% eficiente\") ganha a confiança do leitor."),
        "Peça que os alunos criem um anúncio para a escola usando o mesmo recurso: uma frase exagerada riscada e corrigida. Discutam por que a correção torna o anúncio mais confiável.",
        "O Conar, que julga reclamações sobre propaganda enganosa ou abusiva no Brasil, foi criado em 1980.",
        recsp("122"),
        fontes("122")),
    "123": mc(
        CONAR + "\n\nA pergunta: considerando quem escreve, a escolha das palavras e os argumentos, qual é o objetivo do autor do texto?",
        "Quem fala é o próprio Conar, em primeira pessoa, numa revista de grande circulação. O texto explica para que o órgão existe e termina dizendo que \"qualquer pessoa que se sinta enganada\" pode reclamar a ele. O objetivo é **informar os consumidores em geral sobre a atuação do Conar**. Resposta **A**.",
        {"B": "O texto não se dirige aos publicitários; fala com \"qualquer pessoa\" que se sinta enganada.",
         "C": "Não há apelo a chefes de família para fiscalizarem a mídia.",
         "D": "O texto não se dirige a empresários que contratam publicitários.",
         "E": "O texto não fala com empresas sobre os efeitos nocivos de propagandas enganosas."},
        "Leia a última frase do anúncio. A quem ela se dirige e o que ela informa?",
        recs("123"),
        [cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "Quem fala e para quem num anúncio institucional"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Objetivo do autor")],
        prof("123",
             "inferir o objetivo do texto a partir de quem o escreve e de quem ele busca atingir.",
             "a frase final dirige-se diretamente a \"qualquer pessoa\" e explica o que ela pode fazer.",
             "o tema (ética na publicidade) pode levar o aluno a pensar que o texto se dirige aos publicitários.",
             "A H23 pede inferir em um texto quais são os objetivos de seu produtor e quem é seu público alvo, pela análise dos procedimentos argumentativos utilizados; aqui o passo decisivo é ligar o veículo (revista para o público em geral) e a frase final ao objetivo de informar o consumidor."),
        "Peça que os alunos listem as informações práticas que o anúncio dá ao consumidor (o que é o Conar, o que ele faz, como reclamar) e as transformem num pequeno guia.",
        "O Código de Defesa do Consumidor (Lei 8.078, de 1990) proíbe a publicidade enganosa ou abusiva no Brasil.",
        recsp("123"),
        fontes("123")),
    "124": mc(
        "Anúncio de uma campanha de doação (Veja, 1999). O título brinca com dois verbos: se no inverno já custa acordar, \"IMAGINE DORMIR\". O texto: \"Com a chegada do inverno, muitas pessoas perdem o sono. São milhões de necessitados que lutam contra a fome e o frio. Para vencer esta batalha, eles precisam de você. Deposite qualquer quantia. Você ajuda milhares de pessoas a terem uma boa noite e dorme com a consciência tranquila.\"\n\nA pergunta: que recurso argumentativo o autor usa para obter a adesão do público?",
        "O título parte de um incômodo comum do leitor (levantar da cama no frio) e o compara ao problema de quem nem consegue dormir, por fome e frio. O **jogo entre \"acordar\" e \"dormir\"** faz o leitor perceber que seu problema é pequeno perto do dos necessitados, o que **relativiza o problema do leitor**. Resposta **E**.",
        {"A": "Não há ideário populista; o anúncio pede uma doação individual.",
         "B": "O \"você\" aproxima o leitor, mas não suaviza a seriedade do problema.",
         "C": "A linguagem figurada (\"vencer esta batalha\") reforça o apelo, não o esconde.",
         "D": "Os números dão dimensão ao problema; o texto não exagera a situação dos necessitados."},
        "Para quem é penoso \"acordar\" no inverno? E para quem é penoso \"dormir\"? Qual dos dois problemas é maior?",
        recs("124"),
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Persuasão em campanha de doação"),
         cl(POR, GRA, "Semântica e sentido das palavras", "Jogo de palavras: acordar e dormir")],
        prof("124",
             "reconhecer o jogo de palavras do título como estratégia de persuasão.",
             "o título é curto e o contraste entre os dois verbos chama atenção.",
             "as alternativas descrevem recursos que existem no texto (tratamento informal, linguagem figurada, numerais), mas atribuem a eles efeitos errados.",
             "A H24 pede reconhecer no texto estratégias argumentativas empregadas para o convencimento do público, como a sedução; aqui o passo decisivo é ver que o contraste \"acordar\"/\"dormir\" leva o leitor a comparar seu desconforto com a necessidade alheia."),
        "Peça que os alunos criem títulos para uma campanha de doação de alimentos usando um par de palavras opostas, como no anúncio. Votem no mais persuasivo e expliquem por quê.",
        "Campanhas do agasalho continuam a ser organizadas todo inverno em muitas cidades brasileiras.",
        recsp("124"),
        fontes("124")),
    "125": mc(
        "Trecho da Revista Língua Portuguesa (2006), \"Entre ideia e tecnologia\": \"O grande conceito por trás do Museu da Língua é apresentar o idioma como algo vivo e fundamental para o entendimento do que é ser brasileiro. Se nada nos define com clareza, a forma como falamos o português nas mais diversas situações cotidianas é talvez a melhor expressão da brasilidade.\"\n\nA pergunta: o que o texto ressalta sobre a língua portuguesa?",
        "O texto diz que o museu apresenta o idioma como \"fundamental para o entendimento do que é ser brasileiro\" e que o modo como falamos o português é \"a melhor expressão da brasilidade\". O texto ressalta a **importância da língua para a construção da identidade nacional**. Resposta **B**.",
        {"A": "O texto não fala da inauguração do museu nem de investimentos em cultura.",
         "C": "O texto não trata da afetividade do brasileiro.",
         "D": "O texto não fala de políticas públicas.",
         "E": "O texto não trata da diversidade étnica; fala do português como expressão da brasilidade."},
        "Que palavra do texto resume \"o que é ser brasileiro\"? Qual é, segundo o texto, a melhor expressão disso?",
        recs("125"),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Língua e identidade nacional"),
         cl(POR, ALP, CONTEXTO, "O português do dia a dia como expressão da brasilidade")],
        prof("125",
             "identificar a ideia central de um texto curto sobre língua e identidade.",
             "o texto é curto e usa as palavras \"ser brasileiro\" e \"brasilidade\".",
             "a alternativa E também fala de língua no território nacional e pode atrair quem não leu com atenção.",
             "A H22 pede relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos; aqui o passo decisivo é ligar a proposta do museu à opinião do autor de que a língua expressa a brasilidade."),
        "Peça que os alunos listem cinco expressões que consideram típicas do português falado no Brasil e expliquem o que cada uma diz sobre quem as usa.",
        "O Museu da Língua Portuguesa, em São Paulo, foi inaugurado em 2006, atingido por um incêndio em 2015 e reaberto em 2021.",
        recsp("125"),
        fontes("125")),
    "126": mc(
        "Duas cartas de leitores (abril de 2010) sobre desastres causados por chuvas.\n**Texto I** (IstoÉ): o Brasil sempre responde rápido aos desastres pela solidariedade do povo, mas essa força deveria motivar também atitudes cidadãs; não se pode culpar as vítimas ou a natureza. \"Sobram desculpas esfarrapadas e falta competência da classe política.\"\n**Texto II** (CartaCapital): não se pode negar ao povo a previsão dos desastres. \"Demagogos culpam os moradores\"; governo e prefeitura pedem que as pessoas saiam das áreas de risco e falam em realocação obrigatória. O leitor propõe um serviço parecido com o SUS, com recursos garantidos e equipes de arquitetos, engenheiros e geólogos, para ações preventivas, inclusive contra a dengue.\n\nA pergunta: para que apontam os autores dos dois textos?",
        "O Texto I diz que \"falta competência da classe política\". O Texto II critica os \"demagogos\" que culpam os moradores e o governo que só pede que as pessoas saiam das áreas de risco, e propõe um serviço público de prevenção que ainda não existe. Os dois apontam a **incapacidade política para agir com diligência diante dos problemas sociais**. Resposta **C**.",
        {"A": "O Texto I cita a solidariedade, mas diz que ela não basta; nenhum dos dois propõe trabalho voluntário.",
         "B": "A prevenção aparece no Texto II, e os dois atribuem responsabilidade aos políticos, não dizem que ela é indevida.",
         "D": "Só o Texto II propõe um serviço parecido com o SUS.",
         "E": "Os dois rejeitam essa ideia: o Texto I diz que não se pode culpar a natureza, e o Texto II defende a prevenção."},
        "Procure em cada carta a quem o leitor atribui a responsabilidade pelos desastres. Há algo em comum?",
        recs("126"),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Comparação de opiniões em cartas de leitores"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Carta do leitor")],
        prof("126",
             "identificar o ponto de vista comum a duas cartas de leitores.",
             "o Texto I diz com todas as letras que falta competência política.",
             "a crítica do Texto II aos políticos é menos direta, e as alternativas B e D trazem ideias que aparecem em apenas um dos textos.",
             "A H22 pede relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos; aqui o passo decisivo é separar o que é exclusivo de cada carta do que as duas têm em comum."),
        "Peça que os alunos montem um quadro com duas colunas (Texto I e Texto II) e três linhas: o problema, os culpados e a solução proposta. Depois marquem o que se repete.",
        "As cartas são de abril de 2010, mês de chuvas fortes e deslizamentos no Rio de Janeiro e em Niterói. Em 2011, o governo federal criou o Cemaden, centro que monitora riscos e emite alertas de desastres naturais.",
        recsp("126"),
        fontes("126")),
    "127": mc(
        "Propaganda de um adoçante: a foto mostra um saco de açúcar com o formato de uma barriga humana, com umbigo e dobras, e a palavra \"AÇÚCAR\" no alto. No canto, ao lado de um sachê fino de adoçante, a frase \"Mude sua embalagem\".\n\nA pergunta: com que objetivo o autor usa os recursos verbais e não verbais?",
        "O saco de açúcar tem a forma de uma barriga saliente: a imagem associa o açúcar a um corpo fora de forma. Ao lado, o sachê fino de adoçante e a frase \"Mude sua embalagem\" sugerem trocar o açúcar pelo adoçante para \"mudar\" o corpo. O anúncio quer **associar o açúcar ao corpo fora de forma e sugerir a troca pelo adoçante**. Resposta **D**.",
        {"A": "O anúncio sugere uma mudança, mas não ridiculariza o cliente nem propõe mudanças estéticas em geral; propõe trocar um produto.",
         "B": "O anúncio não fala de hábitos saudáveis em geral; vende um produto específico.",
         "C": "O adoçante também é industrializado; o anúncio não critica o consumo de industrializados.",
         "E": "O anúncio não incentiva a prática de esportes."},
        "O que a forma do saco de açúcar lembra? E o que a frase \"Mude sua embalagem\" pede que o leitor troque?",
        recs("127"),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Imagem e slogan na publicidade"),
         cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Persuasão num anúncio de adoçante")],
        prof("127",
             "relacionar imagem e texto verbal na estratégia de persuasão de um anúncio.",
             "a imagem do saco em forma de barriga é direta.",
             "a alternativa E também relaciona o saco a um corpo, mas atribui ao anúncio um objetivo que ele não tem (incentivar esportes).",
             "A H21 pede reconhecer em textos de diferentes gêneros recursos verbais e não verbais utilizados com a finalidade de criar e mudar comportamentos e hábitos; aqui o passo decisivo é ligar a imagem da barriga e o slogan à proposta de trocar o açúcar pelo adoçante."),
        "Mostre o anúncio e pergunte que padrão de corpo ele valoriza. Peça que os alunos criem um anúncio para o mesmo produto sem associá-lo à aparência física.",
        "Desde 2022, a Anvisa exige nas embalagens de alimentos um selo frontal com uma lupa que avisa quando o produto tem muito açúcar adicionado, gordura saturada ou sódio.",
        recsp("127"),
        fontes("127")),
    "128": mc(
        "Trecho da linguista Dinah Callou (2007): normas prestigiadas ou estigmatizadas pela comunidade se sobrepõem pelo território, em oposição ou em complementaridade, \"sem, contudo, anular a interseção de usos que configuram uma norma nacional distinta da do português europeu\". A questão opõe não só o português de Portugal ao do Brasil, mas também as normas cultas locais às populares. Essas normas se consolidaram em diferentes momentos, e só a partir do século XVIII se pode pensar na separação entre as variantes do Brasil e de Portugal.\n\nA pergunta: ao mostrar que as normas podem ser aprovadas ou condenadas socialmente, para que o texto chama a atenção do leitor?",
        "O texto diz que, apesar das diferenças entre normas cultas e populares, há uma \"interseção de usos que configuram uma norma nacional distinta da do português europeu\". Ele chama a atenção para a **existência de usos que caracterizam uma norma nacional do Brasil, distinta da de Portugal**. Resposta **C**.",
        {"A": "O texto não diz que os falantes da norma culta ignoram as normas populares.",
         "B": "O século XVIII é citado como início da separação entre as variantes, não da difusão do português de Portugal no Brasil.",
         "D": "O texto afirma que existem normas cultas locais e normas populares.",
         "E": "O texto não defende rejeitar os usos frequentes da língua."},
        "Procure no texto a expressão \"norma nacional\". De que outra norma ela se distingue?",
        recs("128"),
        [cl(POR, ALP, CONTEXTO, "Variação linguística e normas"),
         cl(POR, ARG, "aspectos da dimensão espaçotemporal em que se produz o texto", "Português do Brasil e português de Portugal")],
        prof("128",
             "reconhecer, num texto teórico sobre variação, a ideia de uma norma brasileira distinta da europeia.",
             "a alternativa certa retoma quase literalmente uma expressão do texto.",
             "o texto é denso, com períodos longos e termos técnicos (\"estigmatizadas\", \"vernáculas\", \"bifurcação\").",
             "A H26 pede relacionar as variedades linguísticas a situações específicas de uso social; aqui o passo decisivo é ver que, apesar das variedades internas, há usos comuns que caracterizam o português do Brasil."),
        "Mostre frases ditas do jeito brasileiro e do jeito português (por exemplo, \"estou fazendo\" e \"estou a fazer\") e peça que os alunos identifiquem outras diferenças que conhecem.",
        "O Acordo Ortográfico de 1990 unificou parte da escrita do português nos países lusófonos e passou a ser obrigatório no Brasil em 2016, mas não muda a pronúncia nem a gramática de cada país.",
        recsp("128"),
        fontes("128")),
    "129": mc(
        "Tira \"As Cobras\", de Luis Fernando Veríssimo. Quadro 1: uma cobra diz \"Vamos massacrá-los!\" e a outra responde \"Vamos!\". Quadro 2: a primeira diz \"Vamos arrasar eles\" e a outra responde \"Vamos!\". Quadro 3: a segunda cobra para e diz: \"Mas antes, vamos acertar o pronome.\"\n\nO enunciado diz que o humor vem da reação de uma das cobras ao uso do pronome reto (\"eles\") no lugar do oblíquo.\n\nA pergunta: por que, segundo a norma padrão, esse uso é inadequado?",
        "Em \"arrasar eles\", o pronome é o **objeto** do verbo (quem é arrasado). Na norma padrão, os pronomes retos (eu, tu, ele, eles) fazem papel de sujeito, e os oblíquos (o, a, os, as, lo, los) fazem papel de objeto: o certo seria \"arrasá-los\", como no primeiro quadro (\"massacrá-los\"). O uso **contraria a marcação das funções sintáticas de sujeito e objeto**. Resposta **B**.",
        {"A": "\"Arrasar eles\" é comum na fala; o problema, para a norma padrão, não é o registro oral.",
         "C": "Não há erro de concordância: \"vamos\" concorda com o sujeito \"nós\".",
         "D": "A frase não fica ambígua; todos entendem quem será arrasado.",
         "E": "Não há dois sujeitos; \"eles\" ocupa o lugar do objeto."},
        "Compare \"massacrá-los\" (quadro 1) com \"arrasar eles\" (quadro 2). Nos dois casos, \"eles\" são quem age ou quem sofre a ação?",
        recs("129"),
        [cl(POR, GRA, "Morfologia (classes de palavras)", "Pronomes retos e oblíquos"),
         cl(POR, GRA, "Sintaxe e pontuação", "Funções de sujeito e objeto")],
        prof("129",
             "explicar, pela norma padrão, por que o pronome reto não deve ocupar a função de objeto.",
             "a tira mostra lado a lado a forma padrão (\"massacrá-los\") e a forma comum na fala (\"arrasar eles\").",
             "o aluno precisa nomear a regra em termos de função sintática; a alternativa A atrai quem sabe que a forma é comum na fala.",
             "A H27 pede reconhecer os usos da norma padrão da língua portuguesa nas diferentes situações de comunicação; aqui o passo decisivo é ligar o pronome oblíquo à função de objeto e o reto à de sujeito."),
        "Peça que os alunos transformem frases como \"vi ele\", \"encontrei ela\" e \"chama eles\" para a norma padrão e discutam em que situações cada forma é adequada.",
        "Gramáticas que descrevem o português falado no Brasil registram o uso de \"ele\" como objeto (\"vi ele\") como traço comum da fala, mesmo de pessoas escolarizadas.",
        recsp("129"),
        fontes("129")),
    "130": mc(
        "Trecho de \"O melhor do Globo Rural\" (2005), \"MANDIOCA – mais um presente da Amazônia\": \"Aipim, castelinha, macaxeira, maniva, maniveira. As designações da Manihot utilissima podem variar de região, no Brasil, mas uma delas deve ser levada em conta em todo o território nacional: pão-de-pobre – e por motivos óbvios.\" A mandioca, planta nativa da Amazônia levada ao mundo pelos colonizadores portugueses, é base do sustento de muitos brasileiros e o único alimento disponível para mais de 600 milhões de pessoas no planeta.\n\nA pergunta: o que revela a variedade de nomes da mandioca no Brasil?",
        "O texto diz que \"as designações da Manihot utilissima podem variar de região\": aipim, macaxeira, mandioca e outros nomes indicam **a mesma planta** (o nome científico é um só). O fenômeno revela que **existem variedades regionais para nomear uma mesma espécie**. Resposta **A**.",
        {"B": "\"Mandioca\" é um dos nomes da planta, não o nome exclusivo da espécie amazônica.",
         "C": "\"Pão-de-pobre\" é um nome que vale para todo o território nacional, segundo o texto.",
         "D": "Os nomes designam a mesma espécie (Manihot utilissima), não espécies diferentes.",
         "E": "O texto diz que os nomes variam conforme a região, não conforme características da planta."},
        "O texto dá um único nome científico e vários nomes populares. Eles se referem a uma planta ou a várias?",
        recs("130"),
        [cl(POR, ALP, CONTEXTO, "Variação regional do vocabulário"),
         cl(POR, GRA, "Semântica e sentido das palavras", "Nomes populares e nome científico")],
        prof("130",
             "reconhecer a variação regional do vocabulário a partir dos nomes da mandioca.",
             "o texto afirma diretamente que os nomes variam de região.",
             "a alternativa D confunde nomes diferentes com espécies diferentes.",
             "A H25 pede identificar as marcas linguísticas que singularizam as variedades sociais, regionais e de registro; aqui o passo decisivo é ver nos vários nomes da mesma planta uma marca de variação regional."),
        "Peça que os alunos perguntem em casa como se chamam mandioca, tangerina e pipa na família e comparem as respostas da turma num mapa.",
        "A mandioca é a base de alimentos presentes no dia a dia de muitos brasileiros, como a farinha, a tapioca e o polvilho usado no pão de queijo.",
        recsp("130"),
        fontes("130")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

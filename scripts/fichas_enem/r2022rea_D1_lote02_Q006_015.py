#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D1_CD1"
POR, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
PRA = "Estudo das práticas corporais"
ARTE = "Produção e recepção de textos artísticos"
AS = "https://plataformaassaad.com.br/"
GAB = "https://www.educamaisbrasil.com.br/educacao/enem/estao-disponiveis-os-gabaritos-do-enem-ppl-e-da-reaplicacao-2022"

# URLs que apareceram nas buscas desta sessão (Plataforma Assaad, caderno azul do PPL 2022, dia 1)
URL = {6: "questao-06-caderno-azul-do-enem-2022-ppl-dia-1/", 7: "questao-07-caderno-azul-do-enem-2022-ppl-dia-1/",
       8: "?p=18448", 9: "?p=18447", 10: "questao-10-caderno-azul-do-enem-2022-ppl-dia-1/",
       11: "questao-11-caderno-azul-do-enem-2022-ppl-dia-1/", 12: "questao-12-caderno-azul-do-enem-2022-ppl-dia-1/",
       13: "questao-13-caderno-azul-do-enem-2022-ppl-dia-1/", 14: "questao-14-caderno-azul-do-enem-2022-ppl-dia-1/",
       15: "questao-15-caderno-azul-do-enem-2022-ppl-dia-1/"}
for n, u in URL.items():
    novo(f"as{n}", f"Questão {n} do caderno azul do ENEM 2022 PPL (dia 1), resolução comentada (Plataforma Assaad)", AS + u, "comentario")


def fx(n):
    return (AS + URL[n], GAB)


F = {
    "6": mc(
        "Texto sobre o **Kusiwa**, arte gráfica do povo indígena **Wajãpi** (Amapá, Pará e Guiana Francesa), reconhecida como patrimônio imaterial da humanidade em 2003. São padrões gráficos que decoram o corpo e os objetos; além de enfeitar, o Kusiwa é \"arte\", \"marca\", \"pintura\" e \"desenho\", e esses grafismos **ultrapassam a noção estética e alcançam a cosmologia e as crenças religiosas**.\n\nA pergunta: que tipo de prática cultural os Wajãpi vivenciam?",
        "A última frase do texto responde: os grafismos vão **além da estética** e carregam a visão de mundo (cosmologia) e a religião do povo. A arte, para os Wajãpi, não serve só para enfeitar. Resposta **B**.",
        {"A": "O texto não fala em práticas que perdem sentido sem grafismos; fala de grafismos que têm sentidos além do enfeite.",
         "C": "Os padrões do Kusiwa são **geométricos e codificados**, não figurativos (não desenham pessoas ou objetos de forma reconhecível). O texto fala em \"repertório codificado\".",
         "D": "O Kusiwa é próprio dos Wajãpi; o texto não diz que seja comum a vários povos.",
         "E": "Os grafismos se ligam às crenças e à cosmologia, isto é, ao mundo imaginário e religioso; não se opõem a ele."},
        "Em questões sobre arte indígena, procure a frase que diz **para que serve** a arte naquele povo. Quase sempre ela vai além do enfeite: tem função ritual, social ou religiosa.",
        [rec("as6", "correta", "Plataforma Assaad")],
        [cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Arte Kusiwa dos Wajãpi: grafismo, cosmologia e religião"),
         cl(ART, ARTE, "Artes Visuais", "Funções da arte para além da estética")],
        "**Objetivo:** reconhecer funções da arte em culturas indígenas.\n\n**O que facilita:** a resposta está quase literal na última frase do texto.\n\n**O que dificulta:** C atrai quem associa \"representar o mundo\" a qualquer arte; exige saber que os grafismos são abstratos e codificados.\n\n**Dados do INEP:** habilidade H12 (reconhecer diferentes funções da arte, do trabalho da produção dos artistas em seus meios culturais); dificuldade mediana (cerca de 564 pontos).",
        "Mostre imagens de pinturas corporais de diferentes povos indígenas e peça que os alunos digam o que cada padrão pode significar. Depois, discuta com a turma a diferença entre arte **figurativa** e **geométrica/abstrata**.",
        "A arte Kusiwa está na lista do Patrimônio Cultural Imaterial da UNESCO e no registro do IPHAN; artistas indígenas vêm ocupando museus brasileiros com exposições próprias nos últimos anos.",
        recp("as6"), fx(6)),
    "7": mc(
        "**Texto I** (revista): o homem atual troca **conhecimento profundo** por informações cada vez mais reduzidas, o que dá uma **imagem incompleta do mundo**; as notícias de hoje serão esquecidas amanhã; quanto mais informação acumulada, menos memória e menos capacidade de conduzir a sociedade.\n\n**Texto II** (canção \"Esc (Caverna digital)\", da banda Scalene): cada um vê e sente o mundo à sua maneira; estamos \"digitalmente perdidos\", \"liquidamente entretidos\"; \"lá fora um vendaval\", e nós, na **caverna digital**, \"inventando histórias / uma ilusão perfeita do que era pra ser\".\n\nA pergunta: qual crítica é comum aos dois textos?",
        "O Texto I diz que o excesso de informação rasa dá uma **imagem incompleta do mundo**; o Texto II diz que vivemos numa caverna digital, numa **ilusão**, enquanto lá fora acontece um vendaval (a referência é a alegoria da caverna, de Platão). Nos dois, as pessoas se **afastam da realidade** de forma constante. Resposta **D**.",
        {"A": "Nenhum dos textos fala de evitar assuntos polêmicos.",
         "B": "O Texto II mostra desencontros (\"O que Francisco diz / Bia num entendeu\"), mas o Texto I não trata disso; não é a crítica **comum**.",
         "C": "O esvaziamento das relações aparece de leve na canção, mas o Texto I trata de conhecimento e memória, não de relações.",
         "E": "Não se critica a falta de crença nos fatos; critica-se a perda de contato com eles."},
        "Em comparação de textos, a resposta precisa valer para **os dois**. Teste cada alternativa nos dois textos separadamente.",
        [rec("as7", "correta", "Plataforma Assaad")],
        [cl(POR, "Funções da linguagem e comunicação (complemento)", "Intertextualidade", "Excesso de informação e alegoria da caverna digital"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica comum a um artigo e a uma letra de canção")],
        "**Objetivo:** relacionar dois textos de gêneros diferentes que tratam do mesmo tema.\n\n**O que facilita:** as expressões \"imagem incompleta do mundo\" e \"ilusão perfeita\" apontam para o mesmo lugar.\n\n**O que dificulta:** B e C são verdadeiras para partes da canção, mas não para o Texto I.\n\n**Dados do INEP:** habilidade H22 (relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos); dificuldade mediana (cerca de 582 pontos).",
        "Leia com a turma um resumo da alegoria da caverna de Platão e peça que identifiquem, na canção, o que seriam as \"sombras\" e o \"lado de fora\". Depois, discutam: as redes sociais são uma caverna?",
        "O debate sobre bolhas de algoritmo e desinformação nas redes sociais, e as regras para plataformas digitais, retoma a ideia de pessoas que veem só uma parte filtrada do mundo.",
        recp("as7"), fx(7)),
    "8": mc(
        "Trecho de *Bom-Crioulo*, de Adolfo Caminha (1895). Amaro, escravizado fugido, escapa da vigilância e, depois de uma noite numa espécie de jaula, vê pela primeira vez um rio largo e calmo cheio de barcos e um morro alto. A paisagem lhe dá **uma sensação tão forte de liberdade e vida** que ele tem vontade de chorar; sente-se \"verdadeiramente homem, igual aos outros homens\", \"grande como a natureza\", e tem pena dos que ficaram na fazenda.\n\nA pergunta: o que aproxima o trecho do Naturalismo?",
        "O Naturalismo defende que o ser humano é moldado pelo **meio** (ambiente) e pela biologia. No trecho, é a **paisagem** que transforma o estado de Amaro: o cenário amplo e livre o faz sentir-se forte e capaz de recomeçar. A natureza atua sobre o personagem e sobre sua capacidade de resistir. Resposta **B**.",
        {"A": "Amaro chora de emoção, mas o trecho o mostra **fortalecido** (\"grande como a natureza\", \"pujança viril\"), não frágil.",
         "C": "Ao contrário: o trecho mostra um momento de **superação**, em que ele se sente livre e igual aos outros.",
         "D": "O texto fala em força e mocidade, mas não liga força física à origem étnica nesse trecho.",
         "E": "O trecho não trata de papéis de gênero; trata da liberdade diante da paisagem."},
        "Naturalismo = **meio + raça + momento** determinando o personagem. Procure no trecho o que o ambiente provoca no indivíduo.",
        [rec("as8", "correta", "Plataforma Assaad")],
        [cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Naturalismo em Bom-Crioulo: influência do meio sobre o personagem"),
         cl(POR, LIT, "produção literária e processo social", "Escravidão e liberdade no romance de Adolfo Caminha")],
        "**Objetivo:** reconhecer marcas do Naturalismo num fragmento.\n\n**O que facilita:** a descrição da paisagem e o efeito imediato dela sobre Amaro.\n\n**O que dificulta:** quem lembra do Naturalismo só como determinismo racial vai para D; a emoção de Amaro pode levar a A. Também é preciso não confundir com a natureza idealizada do Romantismo.\n\n**Dados do INEP:** habilidade H17 (reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional); dificuldade mediana (cerca de 584 pontos).",
        "Monte com a turma um quadro com as três forças do Naturalismo (meio, raça, momento histórico) e localize no trecho qual delas age sobre Amaro. Compare com uma descrição de paisagem romântica (por exemplo, de José de Alencar).",
        "*Bom-Crioulo* é considerado um dos primeiros romances brasileiros com protagonista negro e homossexual, e tem sido relido em estudos sobre literatura e diversidade.",
        recp("as8"), fx(8)),
    "9": mc(
        "Texto de Tizuko Kishimoto: muitas brincadeiras mantêm a estrutura, outras ganham novos conteúdos; a força delas vem da **expressão oral**. A brincadeira tradicional, livre e espontânea, perpetua a cultura infantil, desenvolve a convivência e dá prazer.\n\nA pergunta: que jogos ou brincadeiras da cultura popular se perpetuam e se transformam pela tradição oral?",
        "**Pião** e **bilboquê** são brinquedos antigos, aprendidos vendo e ouvindo outras crianças, com regras que mudam de lugar para lugar e não dependem de federação. São exemplos de cultura popular transmitida pela oralidade. Resposta **A**.",
        {"B": "Queimada é brincadeira popular, mas o **voleibol** é esporte com regras oficiais definidas por federações.",
         "C": "Amarelinha é tradicional; a **esgrima** é esporte olímpico com regras codificadas.",
         "D": "Esconde-esconde é tradicional; o **balé** é dança técnica ensinada em escolas, com vocabulário fixo.",
         "E": "Taco (bets) é jogo popular; a **ginástica artística** é esporte de regras oficiais."},
        "Cada distrator junta **uma** brincadeira popular com **um** esporte ou arte institucionalizada. Basta achar o par em que **as duas** são tradicionais.",
        [rec("as9", "correta", "Plataforma Assaad")],
        [cl(EF, PRA, "as brincadeiras", "Brincadeiras tradicionais transmitidas pela oralidade: pião e bilboquê"),
         cl(EF, PRA, "os jogos", "Diferença entre jogo popular e esporte institucionalizado")],
        "**Objetivo:** distinguir práticas corporais da cultura popular de práticas institucionalizadas.\n\n**O que facilita:** a estrutura das alternativas (um par só tem dois itens populares).\n\n**O que dificulta:** quase nada; exige saber que voleibol, esgrima, balé e ginástica têm regras oficiais.\n\n**Dados do INEP:** habilidade H11 (reconhecer a linguagem corporal como meio de interação social); dificuldade mediana (cerca de 572 pontos).",
        "Peça que os alunos entrevistem familiares mais velhos sobre as brincadeiras de infância e as regras que usavam. Em aula, comparem as versões (nomes e regras mudam de região para região) e brinquem de uma delas.",
        "O Museu do Folclore e projetos de escolas resgatam brincadeiras tradicionais num momento em que o tempo de tela das crianças preocupa pediatras.",
        recp("as9"), fx(9)),
    "10": mc(
        "Notícia sobre a criação da **Liga das Nações** de vôlei pela Federação Internacional (FIVB), que substituiu a Liga Mundial (masculina) e o Grand Prix (feminino). Além de mudar o formato, a competição atende a um pedido antigo das mulheres: **igualdade na premiação**, com US$ 1 milhão para o campeão de cada gênero (antes, a campeã feminina recebia US$ 350 mil, depois US$ 600 mil). O presidente da FIVB diz que homens e mulheres devem ter os mesmos direitos.\n\nA pergunta: como se caracteriza a modalidade apresentada?",
        "A notícia destaca a mudança: a competição passou a pagar **o mesmo prêmio** para homens e mulheres, coisa que, segundo a federação, outras modalidades ainda não faziam. O vôlei aparece como **inovador, ao equiparar a premiação**. Resposta **A**.",
        {"B": "A premiação desigual era a situação **anterior**; a notícia mostra justamente o fim dela.",
         "C": "O formato **mudou** (Liga Mundial e Grand Prix deram lugar à Liga das Nações).",
         "D": "A federação **atendeu** a uma demanda (a das atletas), não a ignorou.",
         "E": "Ao contrário: a federação \"quis mudar\" o formato desgastado."},
        "Repare no tempo das informações: \"antes\" (prêmios diferentes) e \"agora\" (prêmios iguais). A pergunta é sobre o agora.",
        [rec("as10", "correta", "Plataforma Assaad")],
        [cl(EF, PRA, "o esporte", "Igualdade de premiação entre homens e mulheres no vôlei"),
         cl(EF, PRA, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Equidade de gênero no esporte de alto rendimento")],
        "**Objetivo:** reconhecer transformações no esporte ligadas à equidade de gênero.\n\n**O que facilita:** a notícia explicita a igualdade de premiação.\n\n**O que dificulta:** quase nada; B usa informação do passado.\n\n**Dados do INEP:** habilidade H9 (reconhecer as manifestações corporais de movimento como originárias de necessidades cotidianas de um grupo social); facílima (cerca de 476 pontos).",
        "Peça que os alunos pesquisem a premiação de homens e mulheres em três esportes (futebol, tênis, vôlei) e montem uma tabela. Depois, discutam por que algumas modalidades já igualaram e outras não.",
        "A diferença salarial e de premiação entre homens e mulheres continua em debate no futebol; no Brasil, a Lei 14.611/2023 trata da igualdade salarial entre gêneros no trabalho.",
        recp("as10"), fx(10)),
    "11": mc(
        "Reportagem sobre como **\"Für Elise\"**, de Beethoven, virou o som dos **caminhões de gás** no Brasil. Em 1991, uma lei de São Paulo proibiu as buzinas dos caminhões de gás para reduzir a poluição sonora; as empresas passaram a usar chips com músicas livres de direitos autorais, e a peça de Beethoven, composta em 1810, acabou se impondo como símbolo.\n\nA pergunta: o que indica a adoção dessa obra como anúncio de venda de gás?",
        "Uma peça de piano feita para ser ouvida como música de concerto passou a ter, no Brasil, outra **função**: avisar que o gás está chegando. A obra é a mesma, mas o uso mudou com o tempo e o lugar. Resposta **D**.",
        {"A": "As empresas não quiseram educar ninguém; queriam um aviso sonoro sem custo de direitos autorais.",
         "B": "O caso não mostra a \"manutenção\" da música europeia na cultura brasileira de modo geral; mostra a mudança de função de **uma** obra.",
         "C": "Quem diminuiu a buzina foi a **lei**; a música apenas a substituiu. O texto não diz que a obra reduz poluição sonora.",
         "E": "Não houve acordo entre poder público e empresas sobre direitos autorais; as empresas escolheram músicas já livres desses direitos."},
        "Quando uma obra sai do seu contexto original (concerto) e vira outra coisa (jingle, meme, aviso), a palavra-chave é **mudança de função**.",
        [rec("as11", "correta", "Plataforma Assaad")],
        [cl(ART, ARTE, "Música", "Für Elise como aviso sonoro dos caminhões de gás"),
         cl(ART, ARTE, "Conteúdos estruturantes das linguagens artísticas", "Ressignificação da obra de arte em outros contextos")],
        "**Objetivo:** reconhecer que a função de uma obra artística muda com o tempo e o lugar.\n\n**O que facilita:** o texto conta a história da mudança de uso.\n\n**O que dificulta:** C e E reaproveitam elementos verdadeiros do texto (poluição sonora, direitos autorais) e invertem a relação de causa.\n\n**Dados do INEP:** habilidade H12 (reconhecer diferentes funções da arte, do trabalho da produção dos artistas em seus meios culturais); dificuldade mediana (cerca de 563 pontos).",
        "Toque \"Für Elise\" numa gravação de piano e depois o som de um caminhão de gás. Pergunte que sensação cada um provoca. Em seguida, peça outros exemplos de músicas que mudaram de função (hinos de torcida, jingles, memes).",
        "Trechos de música clássica continuam ganhando novos usos em memes, vídeos curtos e trilhas de propaganda, o que reacende a discussão sobre obras em domínio público.",
        recp("as11"), fx(11)),
    "12": mc(
        "Conto de J. A. Carrascoza (*Aos 7 e aos 40*). O narrador, menino, acompanha o pai a um armazém de secos e molhados e se afasta enquanto os homens falam de negócios. Ouve **a voz do pai \"apertada, mais baixa que as outras\"**; o dono do armazém sorri, anota algo e põe a caneta na orelha. O pai paga e ouve que \"a mercadoria não era boa, que ele compreendesse\". Na saída, o menino vê o **pai chorando** e finge não perceber, porque sente que **o pai se envergonharia**.\n\nA pergunta: o que o narrador reconhece na relação entre os personagens?",
        "Os sinais estão espalhados: voz baixa e apertada diante dos outros, o dono que sorri e recusa a mercadoria, o choro escondido, a vergonha. O menino entende que o pai foi **humilhado na negociação**. Resposta **A**.",
        {"B": "O dono tem \"cara feia\", mas não ameaça ninguém; o menino sente raiva **e dó** dele.",
         "C": "O sentimento dominante não é compaixão pelo **comportamento** do pai; é a percepção da humilhação que ele sofreu.",
         "D": "A tensão entre os homens existe, mas o que o narrador reconhece de fato é o efeito dela sobre o pai: a humilhação.",
         "E": "O pai pede que o filho fique longe nos negócios, mas o conto não gira em torno da hierarquia adulto/criança; o menino até protege o pai ao fingir não ver."},
        "Em narrativas sutis, junte os **indícios físicos** (voz, choro, vergonha) para nomear o sentimento que o texto não diz em voz alta.",
        [rec("as12", "correta", "Plataforma Assaad")],
        [cl(POR, LIT, GEN, "Conto de Carrascoza: a humilhação do pai vista pelo filho"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Narrador-personagem criança e informações implícitas")],
        "**Objetivo:** inferir sentimentos e relações a partir de pistas do narrador-personagem.\n\n**O que facilita:** o choro e a vergonha do pai.\n\n**O que dificulta:** nenhuma frase diz \"humilhado\"; D e C descrevem aspectos reais da cena, mas não o que o menino reconhece.\n\n**Dados do INEP:** habilidade H17 (reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional); dificuldade mediana (cerca de 577 pontos).",
        "Peça que os alunos sublinhem, em cores diferentes, o que o menino **vê**, **ouve** e **sente**. Depois, escrevam a mesma cena do ponto de vista do pai.",
        "O conto toca em temas como endividamento de pequenos produtores e comerciantes, ainda frequentes em notícias sobre renegociação de dívidas.",
        recp("as12"), fx(12)),
    "13": mc(
        "Trecho de *Becos da memória*, de Conceição Evaristo. **Bondade** \"fazia jus ao apelido\": não tinha pouso certo e morava \"no coração de todos\". Dizia que o homem devia ser como passarinho, com asas para voar; já tinha vivido em favelas, debaixo de pontes, em matos e cidades. Comia na casa de um, bebia na de outro, era amigo de inimigos e **não fazia intriga**: desconversava e a fofoca morria. Vivia intensamente cada lugar e cada pessoa.\n\nA pergunta: que valores o apelido incorpora?",
        "Bondade não se prende a casa nem a bens (\"Para que ter pouso certo?\"), e é querido por todos, porque trata bem cada pessoa e desfaz intrigas. Isso é **desprendimento material** e **benevolência afetiva**. Resposta **B**.",
        {"A": "O texto não mostra Bondade atendendo a pedidos da comunidade; ao contrário, é ele quem é recebido nas casas.",
         "C": "Ele não ignora provocações de inimigos; ele é amigo de pessoas que são inimigas **entre si** e não leva fofoca.",
         "D": "Ele não vive em solidão: vive no \"coração de todos\" e tem \"tanta gente para se gostar\".",
         "E": "Ele vive \"intensamente\" cada lugar e cada pessoa; não há incapacidade de expressar emoção."},
        "Quando o enunciado pergunta pelo valor de um **apelido**, volte ao texto e veja que atitudes \"fazem jus\" a ele.",
        [rec("as13", "correta", "Plataforma Assaad")],
        [cl(POR, LIT, "produção literária e processo social", "Becos da memória: o personagem Bondade e a vida na favela"),
         cl(POR, LIT, GEN, "Caracterização de personagem pelo apelido")],
        "**Objetivo:** reconhecer valores humanos na caracterização de um personagem.\n\n**O que facilita:** o texto descreve várias atitudes coerentes com o apelido.\n\n**O que dificulta:** C (inimigos) e A (comunidade) reaproveitam elementos do texto com sentido trocado.\n\n**Dados do INEP:** habilidade H17 (reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional); fácil (cerca de 547 pontos).",
        "Apresente Conceição Evaristo e o conceito de \"escrevivência\". Peça que os alunos criem um apelido para um personagem do bairro e escrevam um parágrafo mostrando, por atitudes, por que ele merece esse apelido.",
        "Conceição Evaristo tornou-se uma das autoras mais lidas do país e foi eleita para a Academia Mineira de Letras; sua obra entra com frequência em listas de vestibulares.",
        recp("as13"), fx(13)),
    "14": mc(
        "Notícia: o Ministério da Saúde aprovou 82 **Academias da Saúde** em praças de 78 municípios da Paraíba, com aparelhos ao ar livre e orientação gratuita. A medida faz parte de um plano contra as **doenças crônicas não transmissíveis**, com meta de reduzir as mortes prematuras em 2% ao ano, melhorando indicadores ligados a tabagismo, álcool, sedentarismo, alimentação inadequada e obesidade.\n\nA pergunta: de uma perspectiva **ampliada e crítica** de saúde (resultado de múltiplos fatores), o que o texto faz?",
        "O enunciado pede uma leitura **crítica**. A notícia apresenta a instalação de academias como caminho para reduzir mortes, como se mais exercício levasse diretamente a mais saúde. Ela não fala de renda, moradia, saneamento, tempo livre, acesso a serviços de saúde, que também determinam quem adoece. Ou seja, **estabelece uma relação de causa e efeito entre atividade física e saúde, desconsiderando os condicionantes sociais**. Resposta **C**.",
        {"A": "A notícia cita orientação gratuita, mas não discute quem deve orientar nem destaca o professor de educação física.",
         "B": "É a armadilha principal. A lista (tabagismo, álcool, sedentarismo, alimentação, obesidade) parece multifatorial, mas são todos **comportamentos individuais**; o texto não considera os fatores sociais que a visão ampliada de saúde exige.",
         "D": "O texto trata a atividade física como prevenção de doença, não como lazer.",
         "E": "Aids e hepatite são doenças **transmissíveis**; o plano é sobre doenças crônicas **não** transmissíveis."},
        "Quando o enunciado diz \"perspectiva **crítica**\", a resposta costuma apontar o que o texto **deixa de fora**, e não apenas repetir o que ele diz.",
        [rec("as14", "correta", "Plataforma Assaad")],
        [cl(EF, PRA, "exercício físico e saúde", "Visão ampliada de saúde e condicionantes sociais"),
         cl(EF, PRA, "possibilidades de vivência crítica e emancipada do lazer", "Academias ao ar livre como política pública")],
        "**Objetivo:** analisar criticamente a relação entre atividade física e saúde num texto jornalístico.\n\n**O que facilita:** o próprio enunciado anuncia a perspectiva crítica.\n\n**O que dificulta:** B parece uma leitura correta da lista de fatores do texto, e muitos candidatos não percebem que o enunciado pede o que falta à notícia. Foi a questão mais difícil do bloco (classificada como \"impossível\").\n\n**Dados do INEP:** habilidade H10 (reconhecer a necessidade de transformação de hábitos corporais em função das necessidades cinestésicas); impossível (cerca de 777 pontos).",
        "Peça que os alunos listem tudo o que influencia a saúde de uma pessoa do bairro (alimentação, renda, transporte, segurança para caminhar à noite, posto de saúde). Depois, discutam: só instalar academias resolve? O que mais seria necessário?",
        "O programa Academia da Saúde continua ativo no SUS, e o conceito de determinantes sociais da saúde orienta políticas públicas e relatórios da Organização Mundial da Saúde.",
        recp("as14"), fx(14)),
    "15": mc(
        "Fragmento de poema de Joaquim Cardozo. O eu lírico fala de \"harmonia do equilíbrio\", \"linhas de força magnética\", \"dança de elétrons e prótons\", \"poeira do sol, do som, de luz\", de partículas infinitas dentro de partículas, de ondas e partículas, e termina com uma enumeração de **elementos químicos**: \"Selênio, Rubídio, Colúmbio, Germânio, Samário, Rutênio, Paládio, Lutécio\". O poema também tem uma disposição gráfica diferente no meio.\n\nA pergunta: por que o fragmento remete ao Futurismo?",
        "O Futurismo exaltava a ciência, a técnica e a velocidade do mundo moderno. Cardozo, que era engenheiro, transforma **vocabulário da física e da química** (elétrons, partículas, ondas, elementos químicos) em matéria de poesia, com ritmo e sonoridade. Ele **extrai do repertório científico uma estética expressiva**. Resposta **C**.",
        {"A": "O poema não rompe com a razão; ao contrário, usa conceitos racionais da ciência.",
         "B": "Há emoção: \"poeira da memória\", \"poeira de ausências e lembranças\".",
         "D": "O poema fala de partículas e energia, não de fábricas nem de propaganda industrial.",
         "E": "Não há guerra no fragmento; o tom é de admiração pelo universo e de reflexão sobre a memória."},
        "Em questões sobre vanguardas, associe cada uma a uma marca forte: **Futurismo** = máquina, ciência, velocidade; **Surrealismo** = sonho; **Dadaísmo** = acaso e ruptura.",
        [rec("as15", "correta", "Plataforma Assaad")],
        [cl(POR, LIT, "relações entre literatura, outras artes e outros saberes", "Poesia de Joaquim Cardozo com vocabulário da física e da química"),
         cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Marcas do Futurismo no Modernismo brasileiro")],
        "**Objetivo:** reconhecer procedimentos de vanguarda (Futurismo) num poema modernista.\n\n**O que facilita:** a enumeração de termos científicos salta aos olhos.\n\n**O que dificulta:** é preciso associar o Futurismo à ciência e à técnica; quem só lembra de \"ruptura\" vai para A, e quem lembra que o Futurismo exaltava a indústria pode ir para D.\n\n**Dados do INEP:** habilidade H15 (estabelecer relações entre o texto literário e o momento de sua produção); dificuldade mediana (cerca de 562 pontos).",
        "Em parceria com Química, peça que os alunos localizem na tabela periódica os elementos citados e reparem na sonoridade dos nomes. Depois, cada um escreve três versos usando palavras de uma ciência que estuda.",
        "Joaquim Cardozo foi engenheiro calculista de obras de Oscar Niemeyer em Brasília, como a Catedral e o Palácio da Alvorada, e é lembrado como exemplo de ponte entre ciência e poesia.",
        recp("as15"), fx(15)),
}

salvar(PROVA, F)

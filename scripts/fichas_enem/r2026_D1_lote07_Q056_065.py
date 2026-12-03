#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 56 a 65."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D1_CD1"
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
HCOMP = "História: períodos e historiografia (complemento)"
FCOMP = "Filosofia: períodos e temas (complemento)"
SCOMP = "Sociologia: conceitos e temas (complemento)"
OT = "https://www.otempo.com.br/enem/2026/questao-{n}-dia-1"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2026/primeiro-dia/{s}/"
ASS = "https://plataformaassaad.com.br/?p={p}"
TMH = "https://www.todamateria.com.br/gabarito-comentado-enem-2026-prova-de-ciencias-humanas/"

novo("tm_ch", "Gabarito comentado ENEM 2026: Ciências Humanas (Toda Matéria)", TMH, "comentario")
SLUG = {
    56: "de-acordo-com-o-texto-o-processo-de-transformacao-da-natureza-tem-como-objetivo-a",
    57: "de-acordo-com-o-texto-a-pratica-dos-povos-originarios-esta-associada-diretamente-a",
    59: "qual-caracteristica-das-teorias-morais-do-helenismo-se-apresenta-no-texto",
    64: "no-contexto-apresentado-a-mudanca-de-rota-do-navio-foi-motivada-por",
    65: "as-cancoes-gravadas-no-final-da-decada-de-1970-expressam-um-momento-da-historia-do-brasil-em-que-se",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in (58, 59, 60, 61, 62, 63, 64, 65):
    novo(f"ot{n}", f"Questão {n}: enunciado e resolução (O Tempo)", OT.format(n=n), "comentario")
for n in (56, 57):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (Plataforma Assaad)", ASS.format(p=85503 + n), "comentario")

F = {
    "56": mc(
        "O texto é do geógrafo Neil Smith (*Desenvolvimento desigual*). Ele diz que, no capitalismo, a relação com a natureza é definida pelo **processo de acumulação**: o capitalismo precisa se expandir sem parar, e a produção da vida material depende da produção de **valor excedente** (o que sobra além do custo, o lucro). Por isso, o capital busca recursos na natureza, que vira \"um meio universal de produção\" e \"um acessório para o processo de produção\".\n\nA pergunta: segundo o texto, qual é o objetivo da transformação da natureza?",
        "Se o capitalismo depende da **acumulação** e do **valor excedente**, a natureza é transformada para gerar cada vez mais valor para quem detém o capital. O objetivo é a **multiplicação do lucro privado**. Resposta **E**.",
        {"A": "O texto mostra a natureza como recurso a ser explorado, não como patrimônio a preservar.",
         "B": "Não se fala de regras para o comércio agrícola.",
         "C": "O texto fala em expansão contínua do capital, não em sustentar um mercado interno.",
         "D": "A formalização do trabalho no campo não é mencionada."},
        "Traduza os termos do texto: \"acumulação\" e \"valor excedente\" = **lucro** de quem é dono do capital.",
        [rec("ass56", "correta", "Plataforma Assaad"), rec("desc56", "A", "Descomplica")],
        [cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Natureza como meio de produção no capitalismo (Neil Smith)"),
         cl(GEO, "Características e transformações das estruturas produtivas", "Diferentes formas de organização da produção", "Acumulação de capital e valor excedente")],
        "**Objetivo:** identificar, num texto de geografia crítica, a lógica capitalista de apropriação da natureza.\n\n**O que facilita:** os termos \"acumulação\" e \"valor excedente\".\n\n**O que dificulta:** o vocabulário teórico é denso; A atrai quem associa natureza a preservação.",
        "Escolha um produto do dia a dia (celular, carne, papel) e peça que a turma desenhe o caminho da natureza até a loja, marcando em que etapas se gera lucro. Discuta quem fica com esse lucro e quem arca com os impactos.",
        "A pressão para expandir fronteiras agrícolas e de mineração sobre áreas de floresta é um exemplo atual da lógica descrita por Smith.",
        recp("ass56", "desc56"),
        (ASS.format(p=85559), DESC.format(s=SLUG[56]))),
    "57": mc(
        "A reportagem, de *O Globo*, apresenta um estudo que mapeou florestas de 14 países da América Latina, África e Ásia, comparando **territórios protegidos por povos nativos** com áreas vizinhas. Na Amazônia brasileira, entre 2000 e 2012, o desmatamento nas florestas comunitárias ficou **abaixo de 1%**; fora delas, chegou a **7%**. O estudo diz que a própria tradição qualifica essas comunidades a manejar suas florestas.\n\nA pergunta: a prática dos povos originários está associada diretamente a quê?",
        "Menos desmatamento significa floresta em pé, com suas plantas, animais e ecossistemas. O manejo tradicional dos povos nativos está ligado à **conservação da biodiversidade regional**. Resposta **A**.",
        {"B": "O texto não fala em delimitar terras para produção.",
         "C": "A pesca artesanal não é mencionada.",
         "D": "Os territórios já são ocupados e protegidos pelos povos; o texto não fala em criar reservas.",
         "E": "A caça não é mencionada."},
        "Quando o texto compara **índices de desmatamento**, a consequência direta é sobre a floresta e seus seres vivos: conservação da biodiversidade.",
        [rec("ass57", "correta", "Plataforma Assaad"), rec("desc57", "analise", "Descomplica")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Territórios indígenas e redução do desmatamento"),
         cl(SOC, SCOMP, "Cultura, identidade e alteridade", "Conhecimento tradicional no manejo florestal")],
        "**Objetivo:** relacionar dados sobre desmatamento à prática dos povos tradicionais.\n\n**O que facilita:** os números (menos de 1% contra 7%) são claros.\n\n**O que dificulta:** D pode atrair quem associa proteção da floresta à criação de reservas.",
        "Mostre imagens de satélite (como as do MapBiomas) de uma terra indígena cercada por áreas desmatadas. Peça que a turma descreva a diferença e relacione com o texto.",
        "Levantamentos do MapBiomas indicam que as terras indígenas estão entre as áreas mais preservadas do Brasil. O tema esteve presente nos debates da COP30, em Belém, em 2025.",
        recp("ass57", "desc57"),
        (ASS.format(p=85560), DESC.format(s=SLUG[57]))),
    "58": mc(
        "O texto é de Antonil, um jesuíta que escreveu em 1711 sobre o Brasil colonial. Ele critica os **senhores de escravos**: uns impedem os escravizados de casar, mas toleram que vivam juntos; outros, depois do casamento, **separam o casal** por anos; outros deixam os escravizados no canavial **sem batismo**, e muitos batizados não sabem nada da fé (quem é o Criador, o que é a hóstia, o que é a confissão, se têm alma).\n\nA pergunta: que aspecto da sociedade colonial a crônica critica?",
        "Antonil, como religioso, aponta que os senhores **descuidam da vida cristã** dos escravizados (casamento, batismo, catequese) porque o que importa para eles é o trabalho. A crítica é à **condição da cultura cristã no contexto de dominação** escravista. Resposta **E**.",
        {"A": "O texto não fala da linguagem usada na casa-grande.",
         "B": "O casamento é um dos temas, mas a crítica vai além das cerimônias: inclui batismo e ensino da fé, e o problema é a atitude dos senhores.",
         "C": "Não há menção a festas religiosas.",
         "D": "É o contrário: o texto mostra que muitos escravizados nem eram catequizados."},
        "Pergunte **quem escreve** (um jesuíta) e **quem é criticado** (os senhores). A crítica de um religioso tende a ser sobre a falta de vida cristã.",
        [rec("ot58", "correta", "O Tempo"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(HIS, HCOMP, "Brasil Colônia", "Antonil: senhores de engenho e a vida religiosa dos escravizados"),
         cl(HIS, DIV, "História cultural dos povos africanos", "Escravidão, catequese e controle senhorial")],
        "**Objetivo:** interpretar uma fonte histórica colonial e identificar o alvo da crítica.\n\n**O que facilita:** a lista de descuidos (casamento, batismo, catequese).\n\n**O que dificulta:** B atrai porque o texto começa falando de casamentos.",
        "Leia o trecho com a turma e peça que identifiquem o autor, a data e o público. Depois, discuta: a crítica de Antonil defende os escravizados ou a ordem cristã? Compare com outras fontes sobre a resistência e a religiosidade africana.",
        "Pesquisas recentes sobre registros de batismo e casamento de pessoas escravizadas ajudam historiadores a reconstruir famílias negras no período colonial.",
        recp("ot58", "tm_ch"),
        (OT.format(n=58), TMH)),
    "59": mc(
        "O texto é de Epicteto, filósofo **estoico**. Ele aconselha: quando se apegar a alguém, lembre que essa pessoa não é inseparável de você, como uma taça de cristal que pode quebrar. Lembre que quem você ama é **mortal**, não é sua posse, e sim algo \"dado no presente\", como um figo ou um cacho de uvas na estação certa.\n\nA pergunta: que característica das teorias morais do período helenístico aparece no texto?",
        "As escolas do **helenismo** (estoicos, epicuristas, céticos) se voltavam para a **vida prática**: como viver bem e com serenidade num mundo incerto. Epicteto dá um conselho concreto para lidar com a perda e o sofrimento. Isso é **orientação prática representada pela preocupação existencial**. Resposta **C**.",
        {"A": "O texto é um conselho pessoal; não há relação com o poder do Estado.",
         "B": "Não há argumento lógico formal, e sim um conselho com comparações.",
         "D": "O texto não fala de diversidade de culturas.",
         "E": "Não há dedução nem hierarquia de conceitos; o texto é exemplificado com imagens do cotidiano."},
        "Helenismo = filosofias de **como viver**. Se o texto dá conselhos para enfrentar perdas, medo ou sofrimento, pense em orientação prática.",
        [rec("desc59", "correta", "Descomplica"), rec("ot59", "analise", "O Tempo")],
        [cl(FIL, FCOMP, "Filosofia antiga", "Estoicismo: Epicteto e o desapego"),
         cl(FIL, FCOMP, "Ética e moral", "Ética helenística como arte de viver")],
        "**Objetivo:** reconhecer a característica prática das éticas helenísticas.\n\n**O que facilita:** o tom de conselho do texto.\n\n**O que dificulta:** as alternativas usam termos abstratos; é preciso associar \"preocupação existencial\" ao conselho sobre mortalidade e perda.",
        "Peça que a turma escreva um \"conselho estoico\" para uma situação atual (perder o celular, terminar um namoro, ir mal numa prova). Depois, compare com a ideia de Epicteto: distinguir o que depende de nós do que não depende.",
        "O estoicismo voltou a ficar popular em livros e redes sociais como \"filosofia de vida\". Vale discutir com a turma a diferença entre a filosofia estoica original e as versões simplificadas da internet.",
        recp("desc59", "ot59"),
        (DESC.format(s=SLUG[59]), OT.format(n=59))),
    "60": mc(
        "O **Texto 1** é um anúncio do *Jornal das Moças* (1915): \"Mrs. Francisca Reis, **parteira ginecologista**\", diplomada pela Faculdade de Medicina de Boston e do Rio de Janeiro, oferece consultas e um método \"científico\" para evitar a gravidez. O **Texto 2** diz que o *Jornal das Moças* construía as aspirações femininas da época em torno do **casamento, do amor, da higiene e da família**, ou seja, do lugar da mulher dado pela cultura patriarcal.\n\nA pergunta: que duas esferas de atuação feminina os textos contrapõem, respectivamente?",
        "No Texto 1, uma mulher diplomada exerce uma **profissão** e anuncia seus serviços: é a mulher no espaço **público**, do trabalho e da ciência. No Texto 2, a revista reforça o casamento, o amor e a família: o espaço **privado**, do lar. Resposta **B**: **pública e privada**.",
        {"A": "O anúncio não trata de espiritualidade; trata de uma profissão médica.",
         "C": "Nem o anúncio é coletivo, nem o Texto 2 fala de religião.",
         "D": "O anúncio não é político; trata de saúde e trabalho. \"Sentimental\" cobre só parte do Texto 2.",
         "E": "O diploma aparece, mas o anúncio é de atuação profissional, não acadêmica. Filantropia não aparece."},
        "Quando aparecerem **trabalho/profissão** de um lado e **casa/família/casamento** do outro, pense na oposição **público × privado**.",
        [rec("ot60", "correta", "O Tempo"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(SOC, SCOMP, "Gênero e sexualidade", "Esferas pública e privada na atuação feminina"),
         cl(HIS, HCOMP, "Brasil República (1889-1930)", "Imprensa feminina no início do século XX")],
        "**Objetivo:** identificar as esferas pública e privada na representação das mulheres no início do século XX.\n\n**O que facilita:** o anúncio mostra uma profissional; o Texto 2 cita casamento e família.\n\n**O que dificulta:** é preciso perceber que o anúncio, mesmo numa revista voltada ao lar, mostra uma mulher atuando no mercado de trabalho.",
        "Leve anúncios de revistas antigas (o acervo da Hemeroteca Digital da Biblioteca Nacional é gratuito) e peça que a turma classifique as imagens de mulheres em \"público\" ou \"privado\". Compare com anúncios atuais.",
        "As mulheres hoje são maioria entre os estudantes de Medicina no Brasil, mas a divisão desigual do trabalho doméstico continua: elas dedicam mais horas por semana às tarefas da casa do que os homens, segundo o IBGE.",
        recp("ot60", "tm_ch"),
        (OT.format(n=60), TMH)),
    "61": mc(
        "O texto explica as **tecnologias sociais**: soluções criadas por movimentos comunitários, ONGs e coletivos que perceberam que não basta inventar uma técnica; é preciso **valorizar conhecimentos locais**, os ritmos de vida e as pessoas envolvidas, unindo saberes ancestrais e acadêmicos para servir à população mais vulnerável. A foto mostra um exemplo: cisternas construídas no alto de uma favela no Rio de Janeiro para armazenar e distribuir água.\n\nA pergunta: para onde está orientada essa visão de tecnologia?",
        "A tecnologia social é feita **com** a comunidade, a partir dos seus saberes, para resolver os seus problemas, como o acesso à água. Isso fortalece a capacidade da própria população de cuidar das suas necessidades: **estimula a autonomia dos povos**. Resposta **A**.",
        {"B": "O objetivo não é lucro, e sim atender à população vulnerável.",
         "C": "É o contrário: o texto propõe **tecer** saberes ancestrais e acadêmicos, sem colocar um acima do outro.",
         "D": "O texto critica a ideia de que basta a técnica; valoriza os saberes locais, não só o método científico.",
         "E": "Não se trata de vender recursos; a água das cisternas serve à comunidade."},
        "\"Tecnologia **social**\" = solução simples, barata, feita com a participação da comunidade. Pense em **autonomia** e **participação**, não em mercado.",
        [rec("ot61", "correta", "O Tempo"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(GEO, ORG, "Vida urbana", "Tecnologia social em favelas: cisternas e acesso à água"),
         cl(SOC, SCOMP, "Ciência, tecnologia e sociedade", "Tecnologias sociais e saberes locais")],
        "**Objetivo:** compreender o conceito de tecnologia social.\n\n**O que facilita:** o texto define o conceito em detalhe.\n\n**O que dificulta:** D pode atrair quem associa tecnologia apenas a ciência e método.",
        "Peça que a turma pesquise tecnologias sociais conhecidas no Brasil (cisternas de placa no semiárido, soro caseiro, hortas comunitárias) e apresente: qual problema resolvem e como a comunidade participa.",
        "O programa de cisternas no semiárido nordestino, construídas com participação das famílias, é citado como exemplo internacional de tecnologia social para convivência com a seca.",
        recp("ot61", "tm_ch"),
        (OT.format(n=61), TMH)),
    "62": mc(
        "O historiador Jean Delumeau explica que, com as **ordens mendicantes** (franciscanos, dominicanos), no século XIII, a **pregação** ganhou enorme importância na Europa, e cresceu ainda mais com as Reformas protestante e católica. Os sermões que restaram mostram que eles espalhavam uma **misoginia com base teológica**: \"a mulher é um ser predestinado ao mal\"; por isso, era preciso vigiá-la e ocupá-la com \"sãs tarefas\".\n\nA pergunta: em que se fundamentava o discurso dessas ordens sobre a mulher?",
        "O discurso usava a **religião** (\"base teológica\") para apresentar a mulher como inclinada ao mal, ou seja, como fonte de **desordem moral** que precisava ser controlada. Resposta **A**.",
        {"B": "O discurso não divulgava a piedade da mulher; dizia que ela era predestinada ao mal.",
         "C": "Não havia incentivo à participação política das mulheres.",
         "D": "O texto sugere o contrário: manter a mulher ocupada e vigiada, não no espaço público.",
         "E": "Os cavaleiros não aparecem no texto."},
        "\"Misoginia\" = ódio ou desprezo pelas mulheres. \"Base teológica\" = justificativa religiosa. Junte as duas ideias.",
        [rec("ot62", "correta", "O Tempo"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(HIS, HCOMP, "Idade Média", "Ordens mendicantes, pregação e misoginia"),
         cl(SOC, SCOMP, "Gênero e sexualidade", "Discurso religioso e controle sobre as mulheres")],
        "**Objetivo:** identificar o fundamento religioso de um discurso misógino na Europa medieval e moderna.\n\n**O que facilita:** as expressões \"base teológica\" e \"predestinado ao mal\".\n\n**O que dificulta:** B atrai por mencionar princípios cristãos; é preciso ver que o texto descreve um discurso negativo sobre a mulher.",
        "Relacione o texto à caça às bruxas nos séculos XVI e XVII. Peça que a turma pesquise quem eram as acusadas e que motivos eram alegados. Discuta como discursos constroem medos.",
        "O livro de Delumeau (*História do medo no Ocidente*) é uma referência sobre como as sociedades constroem inimigos. A violência contra mulheres segue como tema central em políticas públicas, como a Lei Maria da Penha.",
        recp("ot62", "tm_ch"),
        (OT.format(n=62), TMH)),
    "63": mc(
        "O texto, de uma revista de história, diz que, para os **ciganos**, é fundamental sobreviver numa sociedade \"que não os deseja\". Há diferenças entre os grupos, e alguns assimilaram culturas locais para conseguir ficar em certas regiões, mas a forma de ver o mundo é bem parecida entre eles. A **proteção mútua** explica sua longevidade histórica.\n\nA pergunta: que ação ajudaria na inclusão social desse grupo?",
        "O texto mostra um grupo excluído, que mantém sua identidade pela união. Incluir não é obrigar a deixar de ser cigano, e sim garantir direitos **respeitando a identidade**. Isso exige **estratégias políticas para assegurar a identidade coletiva** (reconhecimento, políticas públicas específicas, participação). Resposta **D**.",
        {"A": "Substituir práticas ancestrais seria **assimilação forçada**, o oposto de inclusão com respeito.",
         "B": "Forçar a fixação num território desrespeita a mobilidade, parte da tradição de muitos grupos ciganos.",
         "C": "Impor uma língua para \"integrar religiosamente\" é outra forma de apagar a cultura.",
         "E": "O texto diz que **há diferenças** entre os grupos; uniformizar a tradição não respeita isso."},
        "Em questões de **inclusão de minorias**, desconfie de alternativas com \"substituir\", \"uniformizar\", \"adotar padrões\": elas descrevem assimilação, não inclusão.",
        [rec("ot63", "correta", "O Tempo"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Povos ciganos: inclusão com respeito à identidade"),
         cl(SOC, SCOMP, "Cultura, identidade e alteridade", "Assimilação × reconhecimento da diferença")],
        "**Objetivo:** distinguir inclusão social com respeito à identidade de assimilação forçada.\n\n**O que facilita:** as alternativas A, C e E têm verbos de apagamento cultural.\n\n**O que dificulta:** B pode parecer uma política de moradia positiva, mas desconsidera a mobilidade tradicional.",
        "Pergunte à turma o que sabe sobre os povos ciganos e liste os estereótipos que aparecem. Depois, apresente informações sobre os grupos ciganos no Brasil (Rom, Calon, Sinti) e discuta de onde vêm esses preconceitos.",
        "O Brasil celebra o Dia Nacional do Cigano em 24 de maio. Organizações ciganas reivindicam documentação, acesso à saúde e à educação respeitando seu modo de vida.",
        recp("ot63", "tm_ch"),
        (OT.format(n=63), TMH)),
    "64": mc(
        "O texto, da BBC, informa que, desde o início da guerra entre EUA e Israel contra o Irã, o tráfego de navios no **Estreito de Ormuz** caiu cerca de 95%. Dados de um **petroleiro paquistanês** mostram que, em 15 de março de 2026, ele passou **mais perto do litoral iraniano**, e não pela rota central, mais usada. Um pesquisador disse que o navio provavelmente estava \"respondendo a instruções do Irã\". O mapa mostra essa rota.\n\nA pergunta: o que motivou a mudança de rota?",
        "Num estreito em guerra, a passagem de um petroleiro depende de quem controla a área. Seguir as instruções do Irã indica um **entendimento** entre o navio (e o país de sua bandeira) e o governo iraniano, envolvendo segurança, comércio de petróleo e diplomacia. A mudança foi motivada por **acordos mediados por múltiplos interesses estratégicos**. Resposta **C**.",
        {"A": "A OTAN (Atlântico Norte) não aparece no texto, e o navio seguia instruções do Irã, que não faz parte dela.",
         "B": "Nenhuma corte internacional é citada.",
         "D": "Blocos econômicos regionais não regulam essa passagem no texto.",
         "E": "A ONU não é mencionada; quem dá as instruções, segundo o pesquisador, é o Irã."},
        "Use a pista do texto: o navio respondia a **instruções do Irã**. Procure a alternativa que explica uma negociação entre partes, e não a decisão de um organismo internacional.",
        [rec("ot64", "correta", "O Tempo"), rec("desc64", "analise", "Descomplica")],
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Estreito de Ormuz: rota do petróleo em contexto de guerra"),
         cl(GEO, "Características e transformações das estruturas produtivas", "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Pontos de estrangulamento no comércio marítimo")],
        "**Objetivo:** interpretar uma situação geopolítica atual a partir de texto e mapa.\n\n**O que facilita:** a fala do pesquisador sobre as \"instruções do Irã\".\n\n**O que dificulta:** E e B atraem quem pensa que conflitos são resolvidos por organismos internacionais.",
        "Mostre num mapa o Estreito de Ormuz, o Canal de Suez e o Estreito de Malaca. Peça que a turma explique por que esses pontos são estratégicos e o que acontece com o preço do petróleo quando um deles é bloqueado.",
        "O Estreito de Ormuz é uma das passagens mais importantes do mundo para o transporte de petróleo. Conflitos na região afetam o preço dos combustíveis, inclusive no Brasil.",
        recp("ot64", "desc64"),
        (OT.format(n=64), DESC.format(s=SLUG[64]))),
    "65": mc(
        "Duas canções de 1979. Em \"**O bêbado e a equilibrista**\" (João Bosco e Aldir Blanc), o Brasil \"sonha com a volta do irmão do Henfil\" e de \"tanta gente que partiu num rabo de foguete\"; choram \"Marias e Clarisses\"; e a esperança \"dança na corda bamba de sombrinha\". Em \"**Tô voltando**\" (Paulinho Tapajós e Paulo César Pinheiro), alguém anuncia: \"Pode ir armando o coreto [...] **Eu tô voltando**\".\n\nA pergunta: que momento da história do Brasil as canções expressam?",
        "Em 1979, ainda na ditadura militar, a **Lei da Anistia** permitiu a volta de muitos **exilados políticos**. O \"irmão do Henfil\" é o sociólogo Betinho, que estava exilado; \"Marias e Clarisses\" lembram viúvas de vítimas do regime. A segunda canção celebra a volta para casa. As duas expressam o momento em que se **almejava o retorno de exilados políticos**. Resposta **A**.",
        {"B": "As canções não falam de migrantes nordestinos; falam de quem \"partiu\" por motivos políticos.",
         "C": "Os povos originários não são tema das canções.",
         "D": "A Assembleia Constituinte só foi eleita em 1986; as canções são de 1979.",
         "E": "Não há referência a sindicatos."},
        "Final dos anos 1970 + \"volta\" + \"gente que partiu\" = **anistia e exílio**. Lembre a data-chave: **1979, Lei da Anistia**.",
        [rec("ot65", "correta", "O Tempo"), rec("desc65", "analise", "Descomplica")],
        [cl(HIS, HCOMP, "Ditadura militar (1964-1985)", "Lei da Anistia (1979) e volta dos exilados"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Música popular e abertura política")],
        "**Objetivo:** relacionar canções a um contexto histórico específico.\n\n**O que facilita:** a data (1979) e a ideia de \"volta\" nas duas letras.\n\n**O que dificulta:** reconhecer as referências (irmão do Henfil, Marias e Clarisses) exige repertório; D atrai quem associa redemocratização à Constituinte.",
        "Ouça as duas canções com a turma e explique as referências (Betinho, Clarice Herzog, Maria, viúva de Manoel Fiel Filho). Depois, monte uma linha do tempo da abertura: Anistia (1979), Diretas Já (1984), Constituição (1988).",
        "A Lei da Anistia continua em debate porque também beneficiou agentes do Estado acusados de tortura. A Comissão Nacional da Verdade (2012-2014) investigou crimes do período.",
        recp("ot65", "desc65"),
        (OT.format(n=65), DESC.format(s=SLUG[65]))),
}

salvar(PROVA, F)
